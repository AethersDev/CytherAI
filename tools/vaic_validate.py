#!/usr/bin/env python3
"""Validate the VAIC-0 obligation corpus without pretending to evaluate it.

The validator checks the research object: schema completeness, monotone mandatory
sources, evaluator authority, coverage scope, receipt/candidate binding, evidence
references, dependency consistency, and the DSL kill criterion. It reports the
declared projection/origin result but does not turn a FAIL or NOT_EVALUATED into a
tool error. Structural invalidity does exit nonzero.

A receipt says WHAT WAS OBSERVED. Its binding says WHERE that observation applies.
The verdict for the current candidate is derived from both, and the three are kept
apart on purpose:

    OBSERVATION                 BINDING              EFFECTIVE
    PASS | FAIL | NOT_EVALUATED CURRENT | STALE      derived
    PASS  + CURRENT  -> PASS          PASS + STALE -> NOT_EVALUATED
    FAIL  + CURRENT  -> FAIL          FAIL + STALE -> NOT_EVALUATED

A new build does not erase an observation; it expires that observation's authority
over the candidate. A historical FAIL no longer condemns a new candidate and a
historical PASS no longer certifies one: both become history until reproduced.
Stale-but-well-formed evidence is therefore VALID data reporting INCOMPLETE current
evidence, never corpus corruption. INVALID is reserved for malformed data: a bad
digest, an unresolvable evidence pointer, a dependency cycle, a schema violation, or
contradictory binding metadata such as a receipt that claims the current build while
carrying another candidate's digest.

Evidence resolves by identity and semantic anchor, never by textual coordinate:

    receipt -> build identity -> covered file identity -> symbol or EVIDENCE marker

A cited file must belong to a declared identity set, and the anchor must be defined
in it exactly once. Line numbers may drift without invalidating evidence; anchors may
not. An anchor that has been deleted or become ambiguous is INVALID, not
NOT_EVALUATED, because the historical record itself has stopped resolving.

The boundary is total. For every input the tool answers with exactly one of:

    VALID report      exit 0    the corpus is well formed
    INVALID report    exit 1    a judgment about the DATA, errors enumerated
    INTERNAL_ERROR    exit 2    a defect in THIS TOOL, traceback printed

Only the third is a validator failure. Malformed data can never escape as a Python
exception, so a hostile or merely broken corpus cannot manufacture an apparent tooling
outage in place of the judgment it has earned.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import traceback
from collections import Counter
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CORPUS = ROOT / "vaic/cytherai-obligations.v3.json"
DEFAULT_MATRIX = ROOT / "vaic/evaluator-matrix.v0.json"

RESULTS = {"PASS", "FAIL", "NOT_EVALUATED"}
# the release judges these scopes and nothing else, each at its one severity, so a row cannot leave judgment by being
# relabelled, in its scope or its severity (until the audit of 2026-10-29 a profile row's severity went unchecked)
SCOPES = {"projection": "mandatory", "origin": "release_mandatory"}
# A successor corpus (one that names what it `supersedes`) carries a transition record on
# every row: CARRIED_FORWARD — the requirement is unchanged and re-bound to the successor
# surface — or SUPERSEDED — the mechanism it governed retired. A superseded obligation is
# not owed by the candidate: its effective verdict is SUPERSEDED, neither PASS, FAIL nor
# NOT_EVALUATED; it enters no projection or release judgment; it may carry no receipt bound
# to the current build (the build does not ship its mechanism); its recorded observations
# stand exactly as history. Supersession is not satisfaction, failure, or revocation.
DISPOSITIONS = {"CARRIED_FORWARD", "SUPERSEDED"}
EFFECTIVE = ("PASS", "FAIL", "NOT_EVALUATED", "SUPERSEDED")
IDENTITY_FIELDS = ("artifact_manifest_hash", "record_hash", "grammar_hash", "policy_hash")
# Two of a receipt's identities are projections of its build: the same build cannot have carried
# other bytes, so a mismatch there is contradiction. The record and the policy are not served and
# move without moving the build; a receipt that names an older one is history, as a moved build is.
BUILD_PROJECTIONS = ("artifact_manifest_hash", "grammar_hash")
DIGEST = re.compile(r"[0-9a-f]{64}")
BUILD = re.compile(r"[0-9A-F]{16}")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")

# Identities are separated by epistemic role and never collapsed into one digest, so a
# receipt can state exactly what moved: a verifier-only change must not pretend the
# product grammar changed, and a substrate change must not inherit an old verifier.
IDENTITY_COVERAGE = {
    "record_hash": ("js/manifest.js",),
    "kernel_hash": ("js/manifest.js", "js/instrument.js"),
    "grammar_hash": ("index.html", "ar/index.html", "js/film.js", "css/film.css"),
    "policy_hash": ("vaic/evaluator-matrix.v0.json",),
    "verification_identity": (
        "verify.sh", "deploy.sh", "publish.sh", "generate-integrity.sh",
        "tools/vaic_validate.py", "tools/test-vaic.py", "tools/test-site.py", "tools/test-release.py", "tools/test-record.py", "tools/test-origin.py", "tools/vaic_restamp.py",
        "tools/test-projection.py", "tools/project-manifest.py", "tools/test-assets.py",
        "tools/test-api.py", "tools/test-boundary.js", "tools/render-mark.py", "tools/canon.py",
    ),
    "evidence_ledger": ("vaic/evidence/current-browser-observations.v0.json",),
}
# A receipt may only cite a file some identity set covers. Without this a future
# receipt could point into a new helper nobody remembered to bind.
COVERED = frozenset(path for paths in IDENTITY_COVERAGE.values() for path in paths)
# A location is not an identity, and retirement is a move, not a deletion. The world the
# instrument-v1 receipts observed left the served tree whole — its page, modules, poster
# and the verifiers that produced those receipts — into a snapshot of the last build that
# served it. A receipt observed on an earlier build cites those files by the path they had
# then and resolves through the snapshot; a receipt bound to the CURRENT build may not
# cite a retired file, because the current build does not ship it. A file that is still
# live but has lost a cited anchor to the snapshot (tools/test-site.py) resolves the same
# way: the live file first, then the snapshot, and the first file that defines the anchor
# must define it exactly once. The drawing set retired the same way on 2026-10-04, and THE
# UNHAPPENED on 2026-10-12: each one's modules and the verifiers only it needed moved whole
# into its own snapshot. The Cyther Seal's generator retired the same way on 2026-11-21, when the CytherAI mark replaced it
# (tools/render-mark.py): it and every byte it wrote are backup/seal-v1, at the paths they had.
ARCHIVES = ("backup/instrument-v1", "backup/drawing-set-v1", "backup/unhappened-v1", "backup/seal-v1")
RETIRED = frozenset((
    "js/substrate.js", "js/ledger.js", "js/site.js", "js/develop-worker.js",
    "tools/test-motion.py", "tools/test-ledger.js", "tools/test-develop.js",
    "tools/test-poster.py", "tools/test-exposure.js",
    "js/claims.js", "js/drawing-set.js", "tools/test-claims.js", "tools/test-drawing-set.js",
    "tools/test-projection.js", "tools/project-obligations.py",
    "js/trace.js", "js/unhappened.js", "tools/test-trace.js",
    "tools/render-seal.py",
))
# a verifier that is not the declared set, and a receipt issued before verifiers were
# recorded; UNRECORDED can never speak for the current candidate
EXTERNAL, UNRECORDED = "EXTERNAL", "UNRECORDED"
MANDATORY_SOURCES = {"core", "grammar", "profile", "origin"}
# Shape is declared once, as types rather than names, so the SHAPE stage can hand
# later stages objects they may index without checking.
ROW_TYPES = {
    "id": str, "version": int, "scope": str, "layer": str, "severity": str,
    "contexts": dict, "quantifier": str, "trigger": str, "subject": str,
    "relation": str, "object": str, "bound": dict, "mandatory_source": str,
    "authorized_evaluators": list, "required_coverage": dict,
    "failure_semantics": str, "depends_on": list, "incompatible_with": list,
    "relation_implementation": str, "evaluation": dict,
}
EVALUATION_TYPES = {"result": str, "receipts": list}
RECEIPT_TYPES = {
    "evaluator": str, "coverage": str, "artifact_build": str,
    "artifact_manifest_hash": str, "record_hash": str, "grammar_hash": str,
    "policy_hash": str, "verification_identity": str, "environment": dict,
    "harness_identity": str, "harness_version": str, "method": dict,
    "result": str, "evidence": list, "observed_at": str,
}


class CorpusError(ValueError):
    pass


def load_json(path: Path) -> dict[str, Any]:
    # ValueError covers malformed JSON, bytes that are not UTF-8 and an integer past Python's
    # digit limit; RecursionError, nesting deeper than the parser descends. All are the data's.
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError, RecursionError) as exc:
        raise CorpusError(f"cannot load {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise CorpusError(f"{path}: root must be an object")
    return value


def read_tree(path: Path) -> str:
    """A file of the tree under judgment, as text. Absent or not UTF-8, it is the data's defect, as a corpus that cannot be
    loaded is: until the audit of 2026-10-29 it escaped as the exception and was reported as the validator's own failure."""
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise CorpusError(f"cannot read {path.name}: {exc}") from exc


def current_build(root: Path) -> str:
    source = read_tree(root / "index.html")
    match = re.search(r'<meta name="build-hash" content="([0-9A-F]+)">', source)
    if not match:
        raise CorpusError("index.html: build-hash meta not found")
    return match.group(1)


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def shasum_manifest_hash(root: Path, relatives: list[str]) -> str:
    manifest = "".join(f"{sha256_file(root / relative)}  {relative}\n" for relative in relatives)
    return hashlib.sha256(manifest.encode("utf-8")).hexdigest()


# The build identity is stamped INTO two of the files it identifies, so those two
# fields are blanked before hashing; generate-integrity.sh applies the same edits.
STAMPED_FIELDS = (
    (re.compile(r"\.html$"), re.compile(rb'(<meta name="build-hash" content=")[^"]*(">)'), rb"\1\2"),
    (re.compile(r"^sw\.js$"), re.compile(rb"(var CACHE = 'cytherai-substrate-)[0-9A-F]*"), rb"\1"),
)


def build_identity(root: Path) -> str:
    """The 16-hex identity the pages print: a projection of EVERY served byte.

    The same canonical manifest as artifact_identity, over deploy.paths, with the
    two stamped fields blanked so the identity can be written into what it names.
    An HTML, worker, or asset change moves it exactly as a module change does, so
    one identity names one served candidate.
    """
    lines = []
    for relative in deploy_paths(root):
        path = root / relative
        if not path.is_file():
            continue
        data = path.read_bytes()
        for name, field, blank in STAMPED_FIELDS:
            if name.search(relative):
                data = field.sub(blank, data)
        lines.append(f"{hashlib.sha256(data).hexdigest()}  {relative}\n")
    return hashlib.sha256("".join(lines).encode("utf-8")).hexdigest()[:16].upper()


def deploy_paths(root: Path) -> list[str]:
    """The single declaration of what is deployable, shared with deploy.sh.

    Sorted rather than kept in declaration order: reordering the declaration is an
    authoring detail, while a renamed or moved path is a different artifact topology
    and does change the identity, because the path is hashed beside its bytes.
    """
    declaration = root / "deploy.paths"
    if not declaration.is_file():
        return []
    return sorted(line.strip() for line in read_tree(declaration).splitlines()
                  if line.strip())


def artifact_identity(root: Path) -> tuple[str, list[str]]:
    """A deterministic projection of TRACKED SOURCE, never a hash of build residue.

    Two clean checkouts of one commit yield the same identity without building
    anything, a stray dist/.DS_Store cannot change it, and deleting dist/ entirely
    leaves it computable. It answers "exactly what bytes constitute this candidate",
    which is a different question from the one git answers about where they came from,
    so no commit id, dirty flag, timestamp or traversal order enters the digest.
    """
    declared = deploy_paths(root)
    missing = [path for path in declared if not (root / path).is_file()]
    present = [path for path in declared if path not in set(missing)]
    return shasum_manifest_hash(root, present), missing


def anchor_sites(source: str, anchor: str) -> list[int]:
    """Line numbers where `anchor` is DEFINED, in the small vocabulary receipts use.

    Program structure where the language provides it, an explicit EVIDENCE marker
    where it does not. Uses and calls are not definitions, so an anchor names one
    semantic object rather than every mention of a word.
    """
    name = re.escape(anchor)
    pattern = re.compile(
        rf"^[ \t]*(?:function|def)[ \t]+{name}\b"          # JavaScript / Python definition
        rf"|^[ \t]*(?:const|let|var)[ \t]+{name}[ \t]*="   # JavaScript binding
        rf"|^[ \t]*{name}[ \t]*\(\)[ \t]*\{{"              # shell function
        rf"|EVIDENCE:[ \t]*{name}(?![\w-])",               # explicit marker
        re.MULTILINE)
    return [source.count("\n", 0, match.start()) + 1 for match in pattern.finditer(source)]


def evidence_defect(root: Path, reference: str, observed_build: str, historical: bool = False,
                    result: str | None = None) -> str | None:
    """Why this evidence reference does not resolve, or None when it does.

    A location is not an identity. A citation resolves through the identity that
    covers the file and then through a semantic anchor inside it, so inserting
    lines above the cited code cannot invalidate a receipt and deleting the cited
    object cannot silently keep one alive. A HISTORICAL receipt (one observed on an
    earlier build) may also resolve through the declared archive snapshots, which is
    how a retired file keeps resolving the evidence that cited it. A ledger observation
    backs only the result it recorded: a PASS cannot cite an observation of a FAIL.
    """
    path_text, separator, anchor = reference.partition("#")
    if separator and not anchor:
        return f"cites an empty anchor in {path_text}"
    if path_text in RETIRED and not historical:
        return f"cites {path_text}, which is retired and not in this build"
    if path_text not in COVERED and path_text not in RETIRED:
        return f"cites {path_text}, which no identity set covers"
    candidates = [root / path_text] + ([root / archive / path_text for archive in ARCHIVES] if historical else [])
    present = [path for path in candidates if path.is_file()]
    if not present:
        return f"cites missing file {path_text}"
    path = present[0]
    if not separator:
        return f"cites {path_text} without an anchor"   # a file is not an observation: cited whole, the ledger's own checks below never ran
    if path.suffix == ".json":
        try:
            document = json.loads(path.read_text(encoding="utf-8"))
        except (ValueError, RecursionError):
            return f"cites unparseable {path_text}"
        observations = document.get("observations") if isinstance(document, dict) else None
        observation = observations.get(anchor) if isinstance(observations, dict) else None
        if not isinstance(observation, dict):
            return f"cites absent observation {anchor!r} in {path_text}"
        if observation.get("artifact_build") != observed_build:
            return f"cites observation {anchor!r}, which was not made on build {observed_build}"
        if observation.get("result") not in (None, result):
            return f"cites observation {anchor!r}, which recorded {observation.get('result')}, not {result}"
        return None
    for path in present:
        sites = anchor_sites(path.read_text(encoding="utf-8"), anchor)
        if sites:
            return None if len(sites) == 1 else f"cites anchor {anchor!r}, which {path_text} defines {len(sites)} times"
    return f"cites anchor {anchor!r}, which {path_text} does not define"


def dependency_cycle(edges: dict[str, list[str]]) -> list[str] | None:
    """Walks an edge map of shape-valid rows only; an unknown node cannot participate.

    Iterative, so a long acyclic chain is a judgment and never a RecursionError."""
    visited: set[str] = set()
    for start in edges:
        if start in visited:
            continue
        path, children = [start], [iter(edges[start])]
        while path:
            child = next((c for c in children[-1] if c in edges), None)
            if child is None:
                visited.add(path.pop())
                children.pop()
            elif child in path:
                return path[path.index(child):] + [child]
            elif child not in visited:
                path.append(child)
                children.append(iter(edges[child]))
    return None


def shape_defects(value: Any, types: dict[str, type], label: str) -> list[str]:
    """Every way `value` fails to be the declared shape, described but not repaired."""
    if not isinstance(value, dict):
        return [f"{label} must be an object, not {type(value).__name__}"]
    defects = []
    for name, kind in types.items():
        if name not in value:
            defects.append(f"{label} is missing {name}")
        elif not isinstance(value[name], kind) or isinstance(value[name], bool) and kind is int:
            defects.append(f"{label} field {name} must be {kind.__name__}, "
                           f"not {type(value[name]).__name__}")
    return defects


def verifier_binding(value: Any) -> tuple[str, str | None]:
    """Provenance state first, digest second.

    EXTERNAL and UNRECORDED are states, not identities; resolving the state before
    any digest operation keeps a sentinel out of the digest namespace.
    """
    if value == EXTERNAL:
        return EXTERNAL, None
    if value == UNRECORDED:
        return UNRECORDED, None
    if isinstance(value, str) and DIGEST.fullmatch(value):
        return "DIGEST", value
    return "MALFORMED", None


def receipt_identity(receipt: dict[str, Any]) -> tuple:
    """What a receipt observed and who observed it; two receipts with one identity make history ambiguous.

    The candidate is the build, the record and the policy. A recorded verifier is one observer;
    EXTERNAL is many (Chromium and WebKit, say), told apart by the observation each cites.
    Evidence enters as text, so a malformed list still yields an identity."""
    observer = receipt.get("verification_identity")
    if observer == EXTERNAL:
        observer = (EXTERNAL, *map(str, receipt.get("evidence") or ()))
    return (receipt.get("artifact_build"), receipt.get("record_hash"), receipt.get("policy_hash"), observer)


def distribution(counts: Counter, licensed: bool) -> dict[str, Any]:
    """A distribution that a structurally invalid corpus cannot license.

    Counts taken while an obligation failed to parse describe the survivors, not the
    corpus. Publishing them as the corpus's verdict is how an eighteenth obligation
    disappears silently, so an invalid corpus reports them as diagnostic only.
    """
    tally = {name: counts.get(name, 0) for name in EFFECTIVE}
    return {"status": "LICENSED", "counts": tally} if licensed else \
           {"status": "NOT_LICENSED", "diagnostic_partial": tally}


def validate(corpus: dict[str, Any], matrix: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
    """Total over data: any input yields a VALID or INVALID report, never an exception.

    Validation is staged, and each stage consumes only what the previous one typed:
    SHAPE, then REFERENCE, then IDENTITY, then GRAPH, then admissibility, then the
    effective verdict. The governing rule is that invalid objects may be DESCRIBED
    but may not PARTICIPATE — a row that fails SHAPE never reaches the dependency
    graph, a malformed digest never reaches a binding comparison, and a receipt that
    cannot be typed binds nothing. Malformed data is a judgment about the corpus, so
    it is reported as INVALID; only a defect in this validator is a tool failure.
    """
    errors: list[str] = []

    # ---- RAW ---------------------------------------------------------------
    if not isinstance(corpus, dict):
        errors.append("corpus must be an object")
        corpus = {}
    if not isinstance(matrix, dict):
        errors.append("evaluator matrix must be an object")
        matrix = {}
    if corpus.get("specification") != "VAIC-0" or matrix.get("specification") != "VAIC-0":
        errors.append("corpus and evaluator matrix must identify VAIC-0")

    semantics = corpus.get("semantics")
    if not isinstance(semantics, dict):
        errors.append("corpus semantics must be an object")
        semantics = {}
    if semantics.get("compensatory_scoring") is not False:
        errors.append("compensatory scoring must be false")
    if semantics.get("policy_may_remove_core_or_grammar") is not False:
        errors.append("policy must not remove core or grammar obligations")

    # ---- IDENTITY (candidate) ----------------------------------------------
    candidate = corpus.get("candidate")
    if not isinstance(candidate, dict):
        errors.append("corpus candidate must be an object")
        candidate = {}
    build = current_build(root)
    served = build_identity(root)
    if build != served:
        errors.append(f"index.html build-hash {build!r} is stale: the served bytes identify as {served!r}")
    if candidate.get("build_identity") != build:
        errors.append(f"candidate build {candidate.get('build_identity')!r} "
                      f"does not match index.html {build!r}")
    artifact_digest, undeclared = artifact_identity(root)
    if not deploy_paths(root):
        errors.append("deploy.paths must declare the deployable set")
    for path in undeclared:
        errors.append(f"deploy.paths declares {path}, which is not in the tree")
    absent = sorted(path for path in COVERED if not (root / path).is_file())
    for path in absent:
        errors.append(f"identity file {path} is missing")
    expected_identities = {} if absent else {
        "record_hash": sha256_file(root / "js/manifest.js"),
        "kernel_hash": shasum_manifest_hash(root, list(IDENTITY_COVERAGE["kernel_hash"])),
        "grammar_hash": shasum_manifest_hash(root, list(IDENTITY_COVERAGE["grammar_hash"])),
        "policy_hash": sha256_file(root / "vaic/evaluator-matrix.v0.json"),
        "artifact_manifest_hash": artifact_digest,
        "verification_identity": shasum_manifest_hash(root, list(IDENTITY_COVERAGE["verification_identity"])),
    }
    for name, expected in expected_identities.items():
        if candidate.get(name) != expected:
            errors.append(f"candidate {name} is stale: {candidate.get(name)!r} != {expected!r}")

    relations = corpus.get("relations")
    if not isinstance(relations, list):
        errors.append("corpus relations must be a list")
        relations = []
    declared_relations = {name for name in relations if isinstance(name, str)}
    falsification = corpus.get("falsification")
    if not isinstance(falsification, dict):
        errors.append("corpus falsification must be an object")
        falsification = {}
    escape = falsification.get("forbidden_escape_relations")
    if not isinstance(escape, list):
        errors.append("forbidden_escape_relations must be a list")
        escape = []
    forbidden = {name for name in escape if isinstance(name, str)}
    escaped = declared_relations & forbidden
    if escaped:
        errors.append(f"forbidden escape relations declared: {sorted(escaped)}")

    evaluator_rows = matrix.get("evaluators")
    if not isinstance(evaluator_rows, list):
        errors.append("evaluator matrix evaluators must be a list")
        evaluator_rows = []
    evaluators = {row["class"]: row for row in evaluator_rows
                  if isinstance(row, dict) and isinstance(row.get("class"), str)}
    if len(evaluators) != len(evaluator_rows):
        errors.append("evaluator classes must be present and unique")
    declared_coverage = matrix.get("coverage_classes")
    if not isinstance(declared_coverage, dict):
        errors.append("evaluator matrix coverage_classes must be an object")
        declared_coverage = {}
    coverage_classes = set(declared_coverage)

    # ---- SHAPE -------------------------------------------------------------
    raw_rows = corpus.get("obligations")
    if not isinstance(raw_rows, list) or not raw_rows:
        errors.append("corpus must contain a non-empty obligations list")
        raw_rows = []
    shaped: list[dict[str, Any]] = []
    for index, row in enumerate(raw_rows):
        label = row["id"] if isinstance(row, dict) and isinstance(row.get("id"), str) \
            else f"obligation[{index}]"
        defects = shape_defects(row, ROW_TYPES, label)
        if not defects:
            defects = shape_defects(row["evaluation"], EVALUATION_TYPES, f"{label} evaluation")
        if defects:
            errors.extend(defects)
            continue                    # described, but it enters no later stage
        shaped.append(row)

    ids = [row["id"] for row in shaped]
    if len(ids) != len(set(ids)):
        errors.append("obligation ids must be unique")
    by_id = {row["id"]: row for row in shaped}

    # ---- TRANSITION ---------------------------------------------------------
    successor = isinstance(corpus.get("supersedes"), str)
    superseded: set[str] = set()
    for row in shaped:
        transition = row.get("transition")
        if transition is None:
            if successor:
                errors.append(f"{row['id']}: a successor corpus must record every row's transition")
            continue
        defects = shape_defects(transition, {"disposition": str, "statement": str, "from": str}, f"{row['id']} transition")
        if defects:
            errors.extend(defects)
            continue
        if transition["disposition"] not in DISPOSITIONS:
            errors.append(f"{row['id']}: unknown transition disposition {transition['disposition']!r}")
        elif transition["disposition"] == "SUPERSEDED":
            if not isinstance(transition.get("retired_mechanism"), str) or not transition.get("retired_mechanism"):
                errors.append(f"{row['id']}: a superseded obligation must name the mechanism that retired")
            superseded.add(row["id"])
        elif not isinstance(transition.get("successor_surface"), str) or not transition.get("successor_surface"):
            errors.append(f"{row['id']}: a carried-forward obligation must name its successor surface")

    # ---- ADMISSIBILITY, REFERENCE and BINDING ------------------------------
    effective: dict[str, str] = {}
    for row in shaped:
        oid = row["id"]
        if row["mandatory_source"] not in MANDATORY_SOURCES:
            errors.append(f"{oid}: invalid mandatory_source {row['mandatory_source']!r}")
        if row["scope"] not in SCOPES:
            errors.append(f"{oid}: scope {row['scope']!r} is none the release judges")
        else:
            if row["severity"] != SCOPES[row["scope"]]:
                errors.append(f"{oid}: severity {row['severity']!r} is not the {row['scope']} scope's {SCOPES[row['scope']]!r}")
            if row["mandatory_source"] in {"core", "grammar"} and row["scope"] != "projection":
                errors.append(f"{oid}: inherited core/grammar obligation must be judged in the projection")
        if row["relation"] not in declared_relations:
            errors.append(f"{oid}: undeclared relation {row['relation']!r}")
        if row["relation"] in forbidden:
            errors.append(f"{oid}: uses forbidden escape relation {row['relation']!r}")
        if not row["contexts"] or not row["quantifier"] or not row["trigger"]:
            errors.append(f"{oid}: encounter scope, quantifier, and trigger must be explicit")

        classes = row["required_coverage"].get("classes")
        required_classes = {name for name in classes if isinstance(name, str)} \
            if isinstance(classes, list) else set()
        if not required_classes or not required_classes <= coverage_classes:
            errors.append(f"{oid}: invalid required coverage classes {sorted(required_classes)}")
        if not row["authorized_evaluators"]:
            errors.append(f"{oid}: no authorized evaluator")
        for evaluator in row["authorized_evaluators"]:
            if not isinstance(evaluator, str) or evaluator not in evaluators:
                errors.append(f"{oid}: unknown authorized evaluator {evaluator!r}")
                continue
            authority = evaluators[evaluator].get("relations")
            if not isinstance(authority, list) or row["relation"] not in authority:
                errors.append(f"{oid}: evaluator {evaluator} lacks authority for {row['relation']}")
        for linked in row["depends_on"] + row["incompatible_with"]:
            if not isinstance(linked, str) or linked not in by_id:
                errors.append(f"{oid}: references missing obligation {linked!r}")
        if oid in row["depends_on"] or oid in row["incompatible_with"]:
            errors.append(f"{oid}: cannot depend on or conflict with itself")

        evaluation = row["evaluation"]
        result, receipts = evaluation["result"], evaluation["receipts"]
        if result not in RESULTS:
            errors.append(f"{oid}: invalid result {result!r}")
            continue                    # cannot license a verdict it does not name
        if result in {"PASS", "FAIL"} and not receipts:
            errors.append(f"{oid}: {result} requires at least one receipt")
        if result == "NOT_EVALUATED":
            if receipts:
                errors.append(f"{oid}: NOT_EVALUATED must not carry authoritative receipts")
            if not evaluation.get("reason"):
                errors.append(f"{oid}: NOT_EVALUATED requires a reason")

        current: list[str] = []         # the results of the receipts bound to this candidate
        latest: str | None = None       # the result of the latest typed receipt, of any build
        seen: set[tuple] = set()
        for position, receipt in enumerate(receipts):
            label = f"{oid} receipt[{position}]"
            defects = shape_defects(receipt, RECEIPT_TYPES, label)
            if defects:
                errors.extend(defects)
                continue                # a receipt that cannot be typed binds nothing
            if receipt["evaluator"] not in row["authorized_evaluators"]:
                errors.append(f"{label}: evaluator {receipt['evaluator']!r} is not authorized")
            if receipt["coverage"] not in required_classes:
                errors.append(f"{label}: coverage {receipt['coverage']!r} is not licensed by the obligation")
            if receipt["result"] not in {"PASS", "FAIL"}:
                errors.append(f"{label}: an observation is a PASS or a FAIL, not {receipt['result']!r}")
                continue
            latest = receipt["result"]
            if not receipt["environment"]:
                errors.append(f"{label}: environment must be explicit")
            if not receipt["method"]:
                errors.append(f"{label}: method must be explicit")
            if not BUILD.fullmatch(receipt["artifact_build"]):
                errors.append(f"{label}: artifact_build is not a build identity")
                continue                # a receipt that names no build binds nothing
            if not DATE.fullmatch(receipt["observed_at"]):
                errors.append(f"{label}: observed_at is not a date")

            # An observation binds BOTH the candidate it was made on and the verifier
            # that produced it; either moving expires its authority over the candidate
            # without touching what was observed. A receipt that claims THIS build
            # while carrying another candidate's digest is contradictory metadata,
            # which is malformed data rather than staleness.
            observed_build = receipt["artifact_build"]
            state, digest = verifier_binding(receipt["verification_identity"])
            if state == "MALFORMED":
                errors.append(f"{label}: verification_identity must be a digest, "
                              f"{EXTERNAL} or {UNRECORDED}")
                continue
            verifier_current = state == EXTERNAL or (
                state == "DIGEST" and digest == candidate.get("verification_identity"))
            identity = receipt_identity(receipt)
            if identity in seen:
                errors.append(f"{label}: duplicate receipt identity {observed_build} / "
                              f"{receipt['verification_identity'][:12]}")
            seen.add(identity)
            malformed_identity, moved = False, False
            for identity in IDENTITY_FIELDS:
                value = receipt[identity]
                if not DIGEST.fullmatch(value):
                    errors.append(f"{label}: {identity} is not a sha256 digest")
                    malformed_identity = True
                elif observed_build == build and verifier_current and value != candidate.get(identity):
                    # Contradiction requires the receipt to claim this exact candidate AND
                    # this exact verifier: the same verifier on the same build could not
                    # have recorded different served bytes. A record or policy that moved
                    # under the build is a newer candidate, and the receipt its history.
                    if identity in BUILD_PROJECTIONS:
                        errors.append(f"{label}: claims build {build} but its {identity} "
                                      f"is another candidate's")
                        malformed_identity = True
                    moved = True
            if malformed_identity:
                continue                # an unresolvable identity binds nothing

            if not receipt["evidence"]:
                errors.append(f"{label}: carries no evidence references")
            resolved = True
            for reference in receipt["evidence"]:
                if not isinstance(reference, str):
                    errors.append(f"{label}: evidence reference must be a string")
                    resolved = False
                    continue
                # evidence resolves against the build the observation names, so a
                # historical receipt keeps pointing at the record it was drawn from
                defect = evidence_defect(root, reference, observed_build, historical=observed_build != build,
                                         result=receipt["result"])
                if defect:
                    errors.append(f"{label}: {defect}")
                    resolved = False
            if not resolved:
                continue                # unresolved evidence cannot license anything
            if observed_build == build and verifier_current and not moved:
                if oid in superseded:
                    errors.append(f"{label}: a superseded obligation cannot be observed on build {build}, "
                                  f"which does not ship its mechanism")
                    continue
                current.append(receipt["result"])

        # The observations stand as recorded, every one of them: a FAIL appended after a
        # history of PASS is a regression, and a later PASS a fix, never corruption. The row's
        # result is a derived summary that may not lie: the verdict of its receipts bound to
        # this candidate, where a current FAIL is never outvoted (compensatory scoring is
        # false), or else its latest observation. Only a current receipt licenses the result to
        # speak for the candidate, and a superseded obligation is not owed by it at all.
        if current:
            verdict = "FAIL" if "FAIL" in current else "PASS"
            if result != verdict:
                errors.append(f"{oid}: result {result} is not the verdict of its current receipts ({verdict})")
        elif latest and result != latest:
            errors.append(f"{oid}: result {result} is not its latest observation's ({latest})")
        effective[oid] = "SUPERSEDED" if oid in superseded else \
            result if current else "NOT_EVALUATED"

    # ---- GRAPH -------------------------------------------------------------
    edges = {row["id"]: [link for link in row["depends_on"] if isinstance(link, str)]
             for row in shaped}
    cycle = dependency_cycle(edges)
    if cycle:
        errors.append("dependency cycle: " + " -> ".join(cycle))

    bespoke = sum(row["relation_implementation"] != "reusable" for row in shaped)
    ratio = bespoke / len(shaped) if shaped else 0.0
    kill_ratio = falsification.get("bespoke_relation_kill_ratio", 0.25)
    if isinstance(kill_ratio, bool) or not isinstance(kill_ratio, (int, float)) or not 0 <= kill_ratio <= 1:
        # NaN compares false with everything, so an unchecked one would disable the criterion
        errors.append(f"bespoke_relation_kill_ratio must be a number in [0, 1], not {kill_ratio!r}")
        kill_ratio = 0.25
    if ratio > kill_ratio:
        errors.append(f"bespoke relation ratio {ratio:.1%} exceeds kill criterion {kill_ratio:.1%}")

    # ---- EFFECTIVE VERDICT -------------------------------------------------
    licensed = not errors
    observed = Counter(row["evaluation"]["result"] for row in shaped)
    counts = Counter(effective.values())
    binding = [row for row in shaped if row["id"] not in superseded]
    projection_rows = [row for row in binding if row["scope"] == "projection"]
    origin_rows = [row for row in binding if row["scope"] == "origin"]
    projection_valid = licensed and bool(projection_rows) and \
        all(effective.get(row["id"]) == "PASS" for row in projection_rows)
    origin_valid = licensed and bool(origin_rows) and \
        all(effective.get(row["id"]) == "PASS" for row in origin_rows)
    # an obligation that recorded an observation but has no receipt bound to this
    # candidate is not missing evidence — it is holding evidence that has expired
    expired = sorted(oid for oid, verdict in effective.items()
                     if verdict == "NOT_EVALUATED" and by_id[oid]["evaluation"]["receipts"])
    return {
        "structure": "VALID" if licensed else "INVALID",
        "obligations": len(raw_rows),
        "effective_distribution": distribution(counts, licensed),
        "observed_distribution": distribution(observed, licensed),
        "current_evidence": "COMPLETE" if licensed and not expired else "INCOMPLETE",
        "expired_bindings": expired,
        "projection": "VALID" if projection_valid else "INVALID",
        # what a publisher must see observed before it pushes: the projection's obligations with no current PASS (publish.sh)
        "projection_open": sorted(row["id"] for row in projection_rows if effective.get(row["id"]) != "PASS") if licensed else [],
        "origin": "VALID" if origin_valid else "NOT_CERTIFIED",
        "release": "CERTIFIED" if projection_valid and origin_valid else "NOT_CERTIFIED",
        "superseded": sorted(superseded),
        "effective": effective if licensed else {},
        "bespoke_relation_ratio": ratio,
        "errors": errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--corpus", type=Path, default=DEFAULT_CORPUS)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        # one matrix only: the one policy_hash names, so the judgment and its binding cannot differ
        summary = validate(load_json(args.corpus), load_json(DEFAULT_MATRIX))
    except CorpusError as exc:
        # the corpus could not be read at all: still a judgment about the input
        print(f"VAIC-0 STRUCTURE INVALID: {exc}", file=sys.stderr)
        return 1
    except Exception:                     # noqa: BLE001 - the process boundary
        # Malformed data is INVALID above; reaching here means THIS TOOL failed, and a
        # corpus must never be able to manufacture an apparent outage instead of the
        # judgment it has earned. The traceback is re-raised as output, not swallowed.
        traceback.print_exc()
        print("VAIC-0 INTERNAL_ERROR: the validator failed; this is a defect in the "
              "validator, not a verdict on the corpus", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(summary, indent=2, sort_keys=True))
    else:
        effective, observed = summary["effective_distribution"], summary["observed_distribution"]
        if effective["status"] == "LICENSED":
            counts, seen = effective["counts"], observed["counts"]
            print(f"VAIC-0 corpus: {summary['obligations']} obligations · "
                  f"{counts['PASS']} PASS · {counts['FAIL']} FAIL · "
                  f"{counts['NOT_EVALUATED']} NOT_EVALUATED · {counts['SUPERSEDED']} SUPERSEDED  (verdict for this candidate)")
            print(f"VAIC-0 observed: {seen['PASS']} PASS · {seen['FAIL']} FAIL · "
                  f"{seen['NOT_EVALUATED']} NOT_EVALUATED  (as recorded, any build)")
        else:
            partial = effective["diagnostic_partial"]
            print(f"VAIC-0 corpus: {summary['obligations']} obligations · "
                  f"verdict distribution NOT LICENSED by an invalid corpus")
            print(f"VAIC-0 diagnostic only, over parsed survivors: {partial['PASS']} PASS · "
                  f"{partial['FAIL']} FAIL · {partial['NOT_EVALUATED']} NOT_EVALUATED · {partial['SUPERSEDED']} SUPERSEDED")
        print(f"VAIC-0 current evidence: {summary['current_evidence']}"
              + (" · expired bindings: " + ", ".join(summary["expired_bindings"])
                 if summary["expired_bindings"] else ""))
        print(f"VAIC-0 structure: {summary['structure']}")
        print(f"VAIC-0 projection: {summary['projection']}")
        print(f"VAIC-0 origin: {summary['origin']}")
        print(f"VAIC-0 release: {summary['release']}")
        print(f"VAIC-0 bespoke relation ratio: {summary['bespoke_relation_ratio']:.1%}")
        for error in summary["errors"]:
            print("ERROR " + error, file=sys.stderr)
    return 0 if summary["structure"] == "VALID" else 1


if __name__ == "__main__":
    raise SystemExit(main())
