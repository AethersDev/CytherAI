#!/usr/bin/env python3
"""Structural and fail-closed negative controls for the VAIC-0 corpus."""

from __future__ import annotations

import copy
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CORPUS = "vaic/cytherai-obligations.v3.json"
# The admission lineage of the corpus is every file it has ever lived in. Each successor
# supersedes its predecessor and carries every receipt verbatim (v1 the instrument-v1 → drawing
# set step, v2 the drawing set → THE UNHAPPENED step, v3 THE UNHAPPENED → the film step); the
# guards walk every path, so a receipt
# admitted into any of them on the canonical ref must still be present, unchanged, in the live corpus.
LINEAGE = ("vaic/cytherai-obligations.v0.json", "vaic/cytherai-obligations.v1.json", "vaic/cytherai-obligations.v2.json", CORPUS)
# each recorded step's dispositions — the shape of the transition, not a verdict distribution
STEPS = {"vaic/cytherai-obligations.v1.json": {"CARRIED_FORWARD": 9, "SUPERSEDED": 10},
         "vaic/cytherai-obligations.v2.json": {"CARRIED_FORWARD": 5, "SUPERSEDED": 14},
         CORPUS: {"CARRIED_FORWARD": 4, "SUPERSEDED": 15}}
# A commit records a state; canonical reachability ADMITS it. Without a designated
# lineage, a receipt on any throwaway branch would become institutional history, and
# deleting that branch would make admitted history vanish. Both cannot be acceptable.
CANONICAL_REF = "refs/heads/master"
sys.dont_write_bytecode = True
SPEC = importlib.util.spec_from_file_location("vaic_validate", ROOT / "tools/vaic_validate.py")
assert SPEC and SPEC.loader
VAIC = sys.modules["vaic_validate"] = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VAIC)
RESTAMP_SPEC = importlib.util.spec_from_file_location("vaic_restamp", ROOT / "tools/vaic_restamp.py")
assert RESTAMP_SPEC and RESTAMP_SPEC.loader
RESTAMP = importlib.util.module_from_spec(RESTAMP_SPEC)
RESTAMP_SPEC.loader.exec_module(RESTAMP)


class VaicCorpusTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.corpus = VAIC.load_json(ROOT / CORPUS)
        cls.matrix = VAIC.load_json(ROOT / "vaic/evaluator-matrix.v0.json")

    def validate(self, corpus=None, matrix=None):
        # `is None`, not truthiness: an empty corpus is an input under test, not a default
        return VAIC.validate(self.corpus if corpus is None else corpus,
                             self.matrix if matrix is None else matrix, ROOT)

    @staticmethod
    def tally(distribution):
        return distribution["counts"] if distribution["status"] == "LICENSED" \
            else distribution["diagnostic_partial"]

    def counts(self, result):
        return self.tally(result["effective_distribution"])

    def observed(self, result):
        return self.tally(result["observed_distribution"])

    @staticmethod
    def is_current(receipt, candidate):
        """Fully current: every binding coordinate matches, not just the build."""
        return receipt.get("artifact_build") == candidate["build_identity"] and \
            receipt.get("verification_identity") in (candidate["verification_identity"], VAIC.EXTERNAL) and \
            all(receipt.get(k) == candidate[k] for k in ("record_hash", "policy_hash"))

    @classmethod
    def current_receipt(cls, corpus):
        for row in corpus["obligations"]:
            for receipt in row["evaluation"].get("receipts") or []:
                if cls.is_current(receipt, corpus["candidate"]):
                    return copy.deepcopy(receipt)
        raise AssertionError("corpus carries no receipt bound to the current candidate")

    @staticmethod
    def admitted_corpora(root: Path = ROOT, ref: str = CANONICAL_REF, lineage=LINEAGE):
        """The corpus files at the tip of the admission lineage (any version present).

        Admission is where immutability begins, and it is reachability from the
        canonical ref that admits — not the mere existence of a commit. A corpus on a
        development branch is a CANDIDATE state: still provisional, still replaceable.
        """
        found = []
        for path in lineage:
            run = subprocess.run(["git", "show", f"{ref}:{path}"], cwd=root, capture_output=True, text=True)
            if run.returncode == 0:
                found.append(json.loads(run.stdout))
        return found

    @staticmethod
    def receipts_by_key(corpus) -> dict[tuple, dict]:
        """A receipt is identified by what it observed and who observed it (VAIC.receipt_identity)."""
        return {(row["id"], *VAIC.receipt_identity(receipt)): receipt
                for row in corpus["obligations"]
                for receipt in row["evaluation"].get("receipts") or []}

    @classmethod
    def receipt_keys(cls, corpus) -> set[tuple]:
        return set(cls.receipts_by_key(corpus))

    @staticmethod
    def admitted_states(root: Path, ref: str = CANONICAL_REF, lineage=LINEAGE):
        """Every corpus state reachable from the admission lineage, oldest first.

        The tip guard asks "am I about to delete or mutate admitted history?". This
        asks "has admitted history ever disappeared at any earlier transition?" — a
        receipt admitted in commit A and dropped in B is invisible from C. Walking the
        canonical ref rather than HEAD also means a bogus receipt committed on a branch
        that is never merged creates no institutional history at all. A missing ref is
        an error, never an empty history: a fresh clone has origin/main and no master,
        and a walk over nothing passes every guard (git branch master origin/main). So is
        a shallow checkout: it holds the newest commits only, and until 2026-11-24 a
        depth-one clone passed both history guards on one commit of 260. Both are raised,
        never asserted: python -O drops an assert.
        """
        exists = subprocess.run(["git", "rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}"],
                                cwd=root, capture_output=True)
        if exists.returncode != 0:
            raise AssertionError(f"{ref} must exist to serve as the admission lineage")
        shallow = subprocess.run(["git", "rev-parse", "--is-shallow-repository"], cwd=root, capture_output=True, text=True)
        if shallow.stdout.strip() != "false":
            raise AssertionError(f"{root} is a shallow checkout: the admission lineage must be walked whole (git fetch --unshallow)")
        states = []
        for path in lineage:
            # --full-history: a merge that kept one parent's corpus still shows the other's
            listing = subprocess.run(["git", "log", "--full-history", "--format=%H", ref, "--", path],
                                     cwd=root, capture_output=True, text=True, check=True)
            for commit in reversed(listing.stdout.split()):
                blob = subprocess.run(["git", "show", f"{commit}:{path}"],
                                      cwd=root, capture_output=True, text=True)
                if blob.returncode == 0:
                    states.append((path, commit, json.loads(blob.stdout)))
        return states

    @classmethod
    def history_violations(cls, root: Path, current, ref: str = CANONICAL_REF, lineage=LINEAGE) -> list[str]:
        """Receipts admitted at any retained point that are now gone or rewritten.

        Admission freezes MEANING. Exact equality is today's implementation of that
        because the corpus has seen no schema migration; a future representation
        change would compare the immutable semantics through a verified bijection
        instead of comparing bytes.
        """
        live = cls.receipts_by_key(current)
        violations = []
        for _, commit, corpus in cls.admitted_states(root, ref, lineage):
            for key, receipt in cls.receipts_by_key(corpus).items():
                if key not in live:
                    violations.append(f"{key[0]} receipt admitted in {commit[:9]} has disappeared")
                elif live[key] != receipt:
                    violations.append(f"{key[0]} receipt admitted in {commit[:9]} was rewritten")
        return violations

    def test_no_admitted_receipt_has_ever_disappeared_from_retained_history(self) -> None:
        """The audit invariant across ALL admitted transitions, not just the next one.

        Its altitude is append-only relative to RETAINED repository history. It does
        not prove nobody rewrote that history: a force-push or repository replacement
        rewrites the universe being inspected. That is the same boundary the site
        already draws between a commitment and a notarization.
        """
        self.assertEqual(self.history_violations(ROOT, self.corpus), [])

    def test_no_admitted_obligation_definition_has_changed(self) -> None:
        """Admission freezes what an obligation REQUIRES, not only what was observed of it.

        Receipts certify a definition: weakening CY-TEMP-001's bound in place would leave every
        admitted PASS appearing to certify an obligation nobody tested. A definition changes only
        by succession (a new corpus file, its rows CARRIED_FORWARD with rebound_fields), so every
        admitted state of a corpus file must define each of its rows exactly as that file does now;
        only `evaluation` grows, and its receipts are the other guards' business."""
        files = {CORPUS: self.corpus}
        changed = set()
        for path, commit, corpus in self.admitted_states(ROOT):
            live = {row["id"]: row for row in files.setdefault(path, VAIC.load_json(ROOT / path))["obligations"]}
            for row in corpus["obligations"]:
                now = live.get(row["id"], {})
                fields = {k for k in row.keys() | now.keys() if k != "evaluation" and row.get(k) != now.get(k)}
                if fields:
                    changed.add(f"{path} {row['id']} {sorted(fields)} since {commit[:9]}")
        self.assertEqual(sorted(changed), [])

    def test_the_history_guard_catches_deletion_and_rewriting(self) -> None:
        def receipt(build, verifier, **overrides):
            base = {"artifact_build": build, "verification_identity": verifier,
                    "result": "PASS", "method": {"measurement": "m"},
                    "environment": {"runtime": "r"}, "evidence": ["x"]}
            return {**base, **overrides}

        def corpus(receipts):
            return {"obligations": [{"id": "CY-X-001",
                                     "evaluation": {"result": "PASS", "receipts": receipts}}]}

        r1, r2, r3 = receipt("AAAA", "V1"), receipt("BBBB", "V2"), receipt("CCCC", "V3")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "vaic").mkdir()
            def commit(state, message):
                (root / CORPUS).write_text(json.dumps(state), encoding="utf-8")
                subprocess.run(["git", "add", "-A"], cwd=root, capture_output=True, check=True)
                subprocess.run(["git", "-c", "user.email=t", "-c", "user.name=t",
                                "commit", "-qm", message], cwd=root, capture_output=True, check=True)
            subprocess.run(["git", "init", "-q", "."], cwd=root, capture_output=True, check=True)
            commit(corpus([r1]), "admit r1")

            for label, state, expect in (
                ("unchanged", corpus([r1]), []),
                ("append r2", corpus([r1, r2]), []),
                ("delete r1", corpus([r2]), ["disappeared"]),
                ("alter verdict", corpus([receipt("AAAA", "V1", result="FAIL")]), ["rewritten"]),
                ("alter method", corpus([receipt("AAAA", "V1", method={"measurement": "other"})]), ["rewritten"]),
                ("alter environment", corpus([receipt("AAAA", "V1", environment={"runtime": "other"})]), ["rewritten"]),
                ("alter evidence", corpus([receipt("AAAA", "V1", evidence=["y"])]), ["rewritten"]),
            ):
                with self.subTest(label):
                    found = self.history_violations(root, state, ref="HEAD", lineage=(CORPUS,))
                    self.assertEqual(len(found), len(expect), f"{label}: {found}")
                    for fragment, message in zip(expect, found):
                        self.assertIn(fragment, message)

            # a later transition cannot hide an earlier deletion
            commit(corpus([r1, r2]), "admit r2")
            commit(corpus([r1, r3]), "drop r2, admit r3")
            self.assertEqual(len(self.history_violations(root, corpus([r1, r3]), ref="HEAD", lineage=(CORPUS,))), 1)

            # a checkout holding only the newest commit holds no history to guard: a whole clone still sees the deletion,
            # a depth-one clone is refused by name, where it used to find nothing wrong
            with tempfile.TemporaryDirectory() as clones:
                for name, depth in (("whole", []), ("shallow", ["--depth", "1"])):
                    subprocess.run(["git", "clone", "-q", *depth, root.resolve().as_uri(), name], cwd=clones, capture_output=True, check=True)
                self.assertEqual(len(self.history_violations(Path(clones) / "whole", corpus([r1, r3]), ref="HEAD", lineage=(CORPUS,))), 1)
                with self.assertRaisesRegex(AssertionError, "shallow checkout"):
                    self.history_violations(Path(clones) / "shallow", corpus([r1, r3]), ref="HEAD", lineage=(CORPUS,))

    def test_an_admitted_receipt_can_never_be_reclassified_as_a_draft(self) -> None:
        """"It was only intermediate" must be knowable at the time, not asserted later."""
        admitted = self.admitted_corpora()
        if not admitted:
            # A stated fact rather than a silently skipped assertion: the admission
            # lineage carries no corpus yet, so nothing is admitted and every receipt
            # is provisional — including any committed on a development branch, which
            # is a CANDIDATE genesis state. Assert the ref exists so a mistyped ref
            # cannot masquerade as an empty ledger.
            exists = subprocess.run(["git", "rev-parse", "--verify", "--quiet", CANONICAL_REF],
                                    cwd=ROOT, capture_output=True)
            self.assertEqual(exists.returncode, 0,
                             f"{CANONICAL_REF} must exist to serve as the admission lineage")
            return
        for corpus in admitted:
            lost = self.receipt_keys(corpus) - self.receipt_keys(self.corpus)
            self.assertEqual(sorted(lost), [],
                             "an admitted receipt was dropped; admitted history is append-only")

    def test_every_successor_carries_its_predecessor_verbatim_and_records_every_transition(self) -> None:
        """A successor = surviving obligations + successor bindings + supersession records — never
        its predecessor minus inconvenient rows. Admission freezes meaning: for every step of the
        lineage, every receipt of the predecessor is in the successor unchanged, every row has
        exactly one transition, a superseded row is preserved as written and gains nothing, and
        only the fields a carried-forward row declares as rebound differ (the transition record
        itself is each step's own, so it is not a field the step may silently change)."""
        for older, newer in zip(LINEAGE, LINEAGE[1:]):
            prev = VAIC.load_json(ROOT / older)
            succ = self.corpus if newer == CORPUS else VAIC.load_json(ROOT / newer)
            self.assertEqual(succ.get("supersedes"), older)
            live = self.receipts_by_key(succ)
            for key, receipt in self.receipts_by_key(prev).items():
                self.assertEqual(live.get(key), receipt, f"{newer}: {key}")
            rows0 = {row["id"]: row for row in prev["obligations"]}
            dispositions = Counter()
            for row in succ["obligations"]:
                transition = row["transition"]
                dispositions[transition["disposition"]] += 1
                self.assertEqual(transition["statement"], succ["transition"][transition["disposition"]])
                before = rows0[row["id"]]
                # the predecessor's receipts are a verbatim prefix: re-evaluation appends, never edits
                old = before["evaluation"]["receipts"]
                self.assertEqual(row["evaluation"]["receipts"][:len(old)], old, row["id"])
                changed = {k for k in before.keys() | row.keys()
                           if k not in ("version", "evaluation", "transition") and before.get(k) != row.get(k)}
                if transition["disposition"] == "SUPERSEDED":
                    self.assertEqual(changed, set(), f"{newer} {row['id']}: a superseded row is preserved as written")
                    self.assertEqual(row["evaluation"], before["evaluation"], f"{newer} {row['id']}: a superseded row gains nothing")
                    self.assertTrue(transition["retired_mechanism"])
                else:
                    self.assertEqual(changed, set(transition["rebound_fields"]), f"{newer} {row['id']}")
                    self.assertEqual(row["version"], before["version"] + 1 if changed else before["version"], f"{newer} {row['id']}")
            self.assertEqual(dispositions, Counter(STEPS[newer]), newer)
            self.assertEqual(len(succ["obligations"]), len(prev["obligations"]), newer)

    def test_a_superseded_obligation_is_neither_owed_nor_forgotten(self) -> None:
        result = self.validate()
        self.assertEqual(result["structure"], "VALID")
        superseded = {row["id"] for row in self.corpus["obligations"] if row["transition"]["disposition"] == "SUPERSEDED"}
        self.assertEqual(set(result["superseded"]), superseded)
        self.assertEqual(self.counts(result)["SUPERSEDED"], len(superseded))
        # its recorded observations stand: the observed distribution still counts them
        self.assertEqual(sum(self.observed(result).values()), len(self.corpus["obligations"]))
        # it is not expired evidence — it is history that no longer binds
        self.assertTrue(superseded.isdisjoint(result["expired_bindings"]))
        # a receipt bound to the current build on a superseded row is contradictory data
        corpus = copy.deepcopy(self.corpus)
        row = next(r for r in corpus["obligations"] if r["id"] == "CY-EPI-001")
        receipt = self.current_receipt(corpus)
        receipt.update({"evaluator": row["authorized_evaluators"][0], "coverage": row["required_coverage"]["classes"][0],
                        "evidence": ["js/film.js#still"], "result": row["evaluation"]["result"]})
        row["evaluation"]["receipts"].append(receipt)
        bad = self.validate(corpus)
        self.assertEqual(bad["structure"], "INVALID")
        self.assertTrue(any("superseded obligation cannot be observed" in e for e in bad["errors"]))
        # a successor corpus without a transition on some row, or with an unknown one, is malformed
        for label, mutate in {
            "missing transition": lambda c: c["obligations"][0].pop("transition"),
            "unknown disposition": lambda c: c["obligations"][0]["transition"].update(disposition="RETIRED"),
            "superseded without its mechanism": lambda c: next(r for r in c["obligations"] if r["id"] == "CY-RES-001")["transition"].pop("retired_mechanism"),
            "carried without its surface": lambda c: next(r for r in c["obligations"] if r["transition"]["disposition"] == "CARRIED_FORWARD")["transition"].pop("successor_surface"),
        }.items():
            with self.subTest(label):
                corpus = copy.deepcopy(self.corpus)
                mutate(corpus)
                self.assertEqual(self.validate(corpus)["structure"], "INVALID", label)
        # the restamp tool appends nothing to a superseded row even when its harness is known
        with tempfile.TemporaryDirectory() as tmp:
            path, _ = self.scrambled(tmp)
            RESTAMP.stamp(ROOT, path)
            spec = next(iter(RESTAMP.HARNESS.values()))
            harness = dict(RESTAMP.HARNESS, **{name: {**spec, "command": ["true"]}
                                               for name in ("tools/test-ledger.js", "tools/test-site.py plus tools/test-motion.py")})
            added = dict(RESTAMP.append(ROOT, path, harness=harness, today="2099-01-01"))
        self.assertTrue(superseded.isdisjoint(added), added)

    def test_release_is_certified_only_when_projection_and_origin_both_hold(self) -> None:
        """Derived, not declared. Which verdicts hold is the corpus's business and moves as evidence arrives (the
        origin was NOT_CERTIFIED until 'Enforce HTTPS' was switched on, 2026-10-05); the law does not: a scope holds
        only when every binding obligation in it has PASSed on this build, and a release needs both."""
        for label, corpus in (("as recorded", self.corpus), ("a policy moved under the build", self.moved_policy())):
            with self.subTest(label):
                result = self.validate(corpus)
                self.assertEqual(result["structure"], "VALID")
                def holds(scope: str, severity: str) -> bool:
                    rows = [r for r in corpus["obligations"] if r["transition"]["disposition"] != "SUPERSEDED"
                            and r["scope"] == scope and r["severity"] == severity]
                    return bool(rows) and all(r["evaluation"]["result"] == "PASS" and
                                              any(self.is_current(x, corpus["candidate"]) for x in r["evaluation"]["receipts"]) for r in rows)
                self.assertEqual(result["projection"] == "VALID", holds("projection", "mandatory"))
                self.assertEqual(result["origin"] == "VALID", holds("origin", "release_mandatory"))
                self.assertEqual(result["release"] == "CERTIFIED", result["projection"] == "VALID" and result["origin"] == "VALID")
                # what publish.sh refuses on: the projection holds exactly when none of its obligations is left open
                self.assertEqual(result["projection_open"] == [], result["projection"] == "VALID")

    def moved_policy(self):
        """The projection observed whole on this build, with one of its observations naming an older policy: on the build
        and not current. The derivations below called it current until the audit of 2026-10-29, by the build alone, so they
        would have failed on a corpus the validator rightly calls VALID, and could not see a validator that made that mistake."""
        corpus = copy.deepcopy(self.corpus)
        self.observed_now(corpus, "CY-TEMP-001", "js/film.js#still")
        self.observed_now(corpus, "CY-SEM-003", "js/film.js#still")[1]["policy_hash"] = "0" * 64
        return corpus

    def test_effective_verdicts_are_derived_not_declared(self) -> None:
        """The validator's aggregation must equal an independent derivation.

        No distribution is written down here. A hard-coded population preserves
        yesterday's corpus shape after the corpus legitimately changes, and turns
        a corpus FAIL into a harness failure, which this project's rule forbids.
        """
        for label, corpus in (("as recorded", self.corpus), ("a policy moved under the build", self.moved_policy())):
            with self.subTest(label):
                result = self.validate(corpus)
                expected: Counter[str] = Counter()
                expired = []
                for row in corpus["obligations"]:
                    if row["transition"]["disposition"] == "SUPERSEDED":
                        expected["SUPERSEDED"] += 1
                        continue
                    receipts = row["evaluation"].get("receipts") or []
                    current = any(self.is_current(receipt, corpus["candidate"]) for receipt in receipts)
                    expected[row["evaluation"]["result"] if current else "NOT_EVALUATED"] += 1
                    if receipts and not current:
                        expired.append(row["id"])
                self.assertEqual(self.counts(result),
                                 {key: expected.get(key, 0) for key in VAIC.EFFECTIVE})
                self.assertEqual(result["expired_bindings"], sorted(expired))
                self.assertEqual(result["current_evidence"], "INCOMPLETE" if expired else "COMPLETE")

    def test_expired_binding_expires_authority_without_erasing_the_observation(self) -> None:
        before = self.validate()
        corpus = copy.deepcopy(self.corpus)
        row = next(r for r in corpus["obligations"] if r["id"] == "CY-ART-001")
        # only the CURRENT binding expires: earlier receipts already carry other
        # builds, and rebinding them all onto one fake build would collide two
        # recorded-verifier receipts into a duplicate identity, which is corruption
        for receipt in row["evaluation"]["receipts"]:
            if self.is_current(receipt, corpus["candidate"]):
                receipt["artifact_build"] = "0000000000000000"
        result = self.validate(corpus)
        # well-formed data describing evidence that has expired is not corruption
        self.assertEqual(result["structure"], "VALID")
        # the observation stands exactly as recorded
        self.assertEqual(result["observed_distribution"], before["observed_distribution"])
        # but it no longer licenses a verdict for this candidate
        self.assertIn("CY-ART-001", result["expired_bindings"])
        self.assertEqual(self.counts(result)["PASS"], self.counts(before)["PASS"] - 1)

    def observed_again(self, corpus, oid, results):
        """The append-only life of a row: its current receipt moves into history (an earlier build), then
        each result is observed in turn, every one but the last becoming history as the next build arrives.
        Nothing recorded is edited; the row's result follows its latest observation, as restamp writes it."""
        row = next(r for r in corpus["obligations"] if r["id"] == oid)
        receipts = row["evaluation"]["receipts"]
        current = copy.deepcopy(next(r for r in receipts if self.is_current(r, corpus["candidate"])))
        for n, result in enumerate(results):
            for receipt in receipts:
                if self.is_current(receipt, corpus["candidate"]):
                    receipt["artifact_build"] = "%016X" % n      # this build has gone by
            receipts.append({**current, "result": result})
            row["evaluation"]["result"] = result
        return row

    def test_a_regression_appended_after_a_history_of_pass_is_a_fail_not_corruption(self) -> None:
        """The ledger must be able to record what it exists to catch. A FAIL appended after every PASS this
        obligation ever recorded is the current verdict; the PASSes stand, unedited, as history."""
        corpus = copy.deepcopy(self.corpus)
        history = len(self.observed_again(corpus, "CY-ART-001", [])["evaluation"]["receipts"])
        row = self.observed_again(corpus, "CY-ART-001", ["FAIL"])
        result = self.validate(corpus)
        self.assertEqual(result["structure"], "VALID", result["errors"])
        self.assertEqual(result["effective"]["CY-ART-001"], "FAIL")
        self.assertEqual(self.counts(result)["FAIL"], 1)
        self.assertEqual(result["projection"], "INVALID")
        self.assertIn("CY-ART-001", result["projection_open"])
        self.assertEqual([r["result"] for r in row["evaluation"]["receipts"]], ["PASS"] * history + ["FAIL"])

    def test_a_fix_appended_after_a_failure_passes_and_the_failure_stands_as_history(self) -> None:
        corpus = copy.deepcopy(self.corpus)
        self.observed_again(corpus, "CY-ART-001", ["FAIL", "PASS"])
        result = self.validate(corpus)
        self.assertEqual(result["structure"], "VALID", result["errors"])
        self.assertEqual(result["effective"]["CY-ART-001"], "PASS")
        self.assertEqual(self.observed(result)["FAIL"], 0)     # the row's result is its latest observation

    def test_a_historical_failure_does_not_condemn_a_new_candidate(self) -> None:
        corpus = copy.deepcopy(self.corpus)
        self.observed_again(corpus, "CY-ART-001", ["FAIL"])
        for receipt in next(r for r in corpus["obligations"] if r["id"] == "CY-ART-001")["evaluation"]["receipts"]:
            if self.is_current(receipt, corpus["candidate"]):
                receipt["artifact_build"] = "FFFFFFFFFFFFFFFF"   # a new build: the FAIL is history
        result = self.validate(corpus)
        self.assertEqual(result["structure"], "VALID", result["errors"])
        self.assertEqual(self.observed(result)["FAIL"], 1)
        self.assertEqual(self.counts(result)["FAIL"], 0)
        self.assertIn("CY-ART-001", result["expired_bindings"])

    @staticmethod
    def observed_now(corpus, oid, evidence, result="PASS"):
        """A browser observation of THIS candidate on `oid`, citing a code anchor, appended to a copy: the tests below
        must hold on a build whose browser receipts have not been recorded yet, when no current one exists."""
        row = next(r for r in corpus["obligations"] if r["id"] == oid)
        cand = corpus["candidate"]
        receipt = {**copy.deepcopy(row["evaluation"]["receipts"][-1]), "artifact_build": cand["build_identity"],
                   "verification_identity": VAIC.EXTERNAL, "evidence": [evidence], "result": result,
                   **{k: cand[k] for k in VAIC.IDENTITY_FIELDS}}
        row["evaluation"]["receipts"] = [r for r in row["evaluation"]["receipts"]
                                         if r["artifact_build"] != cand["build_identity"]] + [receipt]
        row["evaluation"]["result"] = result
        return row, receipt

    def test_two_external_observations_of_one_build_are_two_receipts(self) -> None:
        """EXTERNAL is not one observer: a WebKit receipt beside the Chromium one is two observations of one
        build, told apart by what each cites; the same observation cited twice is still a duplicate."""
        corpus = copy.deepcopy(self.corpus)
        row, first = self.observed_now(corpus, "CY-SEM-003", "js/film.js#still")
        row["evaluation"]["receipts"].append({**copy.deepcopy(first), "evidence": ["js/film.js#tick"]})
        self.assertEqual(self.validate(corpus)["structure"], "VALID", self.validate(corpus)["errors"])
        row["evaluation"]["receipts"].append(copy.deepcopy(first))
        self.assertTrue(any("duplicate receipt identity" in e for e in self.validate(corpus)["errors"]))

    def test_a_current_failure_is_never_outvoted_and_the_row_may_not_say_otherwise(self) -> None:
        """Compensatory scoring is false: one current FAIL beside a current PASS is the verdict. A row whose
        result disagrees with its current receipts, or (with none current) its latest observation, is
        malformed: the summary may not lie about the observations it summarizes."""
        corpus = copy.deepcopy(self.corpus)
        row, passed = self.observed_now(corpus, "CY-SEM-003", "js/film.js#still")
        row["evaluation"]["receipts"].append({**copy.deepcopy(passed), "result": "FAIL", "evidence": ["js/film.js#tick"]})
        self.assertTrue(any("not the verdict of its current receipts (FAIL)" in e for e in self.validate(corpus)["errors"]))
        row["evaluation"]["result"] = "FAIL"
        result = self.validate(corpus)
        self.assertEqual(result["structure"], "VALID", result["errors"])
        self.assertEqual(result["effective"]["CY-SEM-003"], "FAIL")
        lie = copy.deepcopy(self.corpus)
        next(r for r in lie["obligations"] if r["id"] == "CY-EPI-001")["evaluation"]["result"] = "FAIL"
        self.assertTrue(any("latest observation" in e for e in self.validate(lie)["errors"]))

    def test_a_pass_cannot_cite_an_observation_of_a_fail(self) -> None:
        ledger = json.dumps({"observations": {"seen": {"artifact_build": "IRRELEVANT", "result": "FAIL"}}})
        reference = "vaic/evidence/current-browser-observations.v0.json#seen"
        self.assertIn("recorded FAIL", self.anchored(ledger, reference, result="PASS"))
        self.assertIsNone(self.anchored(ledger, reference, result="FAIL"))

    def test_a_citation_names_what_it_cites_inside_the_file(self) -> None:
        """A file is not an observation. Cited whole, the ledger backed a PASS on a build it holds no observation of, and
        with its anchor the same citation was INVALID: leaving the anchor out skipped the check (the audit of 2026-10-29)."""
        ledger = json.dumps({"observations": {"seen": {"artifact_build": "ANOTHER", "result": "FAIL"}}})
        for source, reference in ((ledger, "vaic/evidence/current-browser-observations.v0.json"), ("function settled() {}\n", "js/film.js")):
            with self.subTest(reference):
                defect = self.anchored(source, reference, result="PASS")
                self.assertIsNotNone(defect)
                self.assertIn("without an anchor", defect)

    def test_a_moved_record_or_policy_expires_authority_and_a_moved_build_projection_is_contradiction(self) -> None:
        """The record and the policy are not served, so they move under an unchanged build: a receipt naming
        the old one is history, and restamp must be able to append its successor. A build projection
        (the served set, the grammar) cannot differ under one build: that is contradiction."""
        for field, structure in (("record_hash", "VALID"), ("policy_hash", "VALID"), ("grammar_hash", "INVALID")):
            with self.subTest(field):
                corpus = copy.deepcopy(self.corpus)
                self.observed_now(corpus, "CY-SEM-003", "js/film.js#still")[1][field] = "0" * 64
                result = self.validate(corpus)
                self.assertEqual(result["structure"], structure, result["errors"])
                if structure == "VALID":
                    self.assertIn("CY-SEM-003", result["expired_bindings"])

    def test_a_receipt_claiming_this_build_must_carry_this_candidates_identity(self) -> None:
        corpus = copy.deepcopy(self.corpus)
        row = next(r for r in corpus["obligations"] if r["id"] == "CY-ART-001")
        current = next(receipt for receipt in row["evaluation"]["receipts"]
                       if self.is_current(receipt, corpus["candidate"]))
        current["grammar_hash"] = "0" * 64
        result = self.validate(corpus)
        self.assertEqual(result["structure"], "INVALID")
        self.assertTrue(any("another candidate" in error for error in result["errors"]))

    def anchored(self, source: str, reference: str = "js/film.js#settled", result: str | None = None):
        """Resolve a reference against a throwaway tree holding just the cited file."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / reference.partition("#")[0]
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(source, encoding="utf-8")
            return VAIC.evidence_defect(root, reference, "IRRELEVANT", result=result)

    def test_line_drift_cannot_invalidate_an_anchored_citation(self) -> None:
        body = "function settled() {\n  return intro.on === false;\n}\n"
        self.assertIsNone(self.anchored(body))
        # the headline property: 200 lines above the cited code change nothing
        self.assertIsNone(self.anchored("// pad\n" * 200 + body))
        self.assertIsNone(self.anchored("\n" * 200 + body))

    def test_a_deleted_or_renamed_anchor_is_corruption(self) -> None:
        defect = self.anchored("function quiescent() {\n  return 1;\n}\n")
        self.assertIsNotNone(defect)
        self.assertIn("does not define", defect)

    def test_a_duplicated_anchor_is_corruption(self) -> None:
        body = "function settled() {\n  return 1;\n}\n"
        defect = self.anchored(body * 2)
        self.assertIsNotNone(defect)
        self.assertIn("defines 2 times", defect)

    def test_a_call_site_is_not_a_definition(self) -> None:
        # a mention of the name must not satisfy a citation that means the object
        source = "const out = settled();\nexport { settled };\n"
        self.assertIsNotNone(self.anchored(source))

    def test_explicit_markers_anchor_files_without_language_symbols(self) -> None:
        self.assertIsNone(self.anchored(
            "# EVIDENCE: artifact-source-allowlist\nFILES=\"index.html\"\n",
            "deploy.sh#artifact-source-allowlist"))

    def test_evidence_cannot_cite_a_file_outside_every_identity_set(self) -> None:
        defect = self.anchored("function helper() {}\n", "tools/unbound-helper.js#helper")
        self.assertIsNotNone(defect)
        self.assertIn("no identity set covers", defect)

    def test_a_retired_file_keeps_resolving_the_history_that_cited_it(self) -> None:
        """Retirement is a move, not a deletion: a historical receipt resolves through the
        snapshot; a receipt on the current build may not cite a file the build does not ship;
        and a retired anchor that the snapshot no longer defines is still corruption."""
        historical = lambda ref: VAIC.evidence_defect(ROOT, ref, "0000000000000000", historical=True)
        current = lambda ref: VAIC.evidence_defect(ROOT, ref, VAIC.current_build(ROOT))
        for reference in ("js/ledger.js#mailtoBody", "tools/test-ledger.js#ledger-selfreport-prefix",
                          "tools/test-motion.py#retained-field-and-tonemap-bounds", "js/site.js#verifyAdmissions",
                          "tools/test-site.py#test_performance_and_mobile_clearance_contract"):
            with self.subTest(reference):
                self.assertIsNone(historical(reference))
                self.assertFalse((ROOT / reference.partition("#")[0]).is_file()
                                 and VAIC.anchor_sites((ROOT / reference.partition("#")[0]).read_text(encoding="utf-8"),
                                                       reference.partition("#")[2]),
                                 "the live tree must not define this anchor, or the archive is not what resolved it")
        self.assertIn("retired", current("js/ledger.js#mailtoBody"))
        self.assertIn("does not define", historical("js/ledger.js#noSuchSymbol"))
        # a live anchor is found in the live file first, whether or not the snapshot also has it
        self.assertIsNone(historical("tools/test-site.py#test_deploy_allowlist_and_service_worker_cannot_drift"))
        self.assertIsNone(current("tools/test-site.py#test_deploy_allowlist_and_service_worker_cannot_drift"))
        # every retired path is inside the snapshot, so the rule can never resolve to nothing
        for retired in VAIC.RETIRED:
            self.assertTrue(any((ROOT / archive / retired).is_file() for archive in VAIC.ARCHIVES), retired)

    def test_corpus_evidence_cannot_escape_the_identity_sets(self) -> None:
        corpus = copy.deepcopy(self.corpus)
        corpus["obligations"][0]["evaluation"]["receipts"][0]["evidence"] = ["docs/deploy.md"]
        result = self.validate(corpus)
        self.assertEqual(result["structure"], "INVALID")
        self.assertTrue(any("no identity set covers" in error for error in result["errors"]))

    def test_a_changed_verifier_expires_authority_without_erasing_the_observation(self) -> None:
        before = self.validate()
        corpus = copy.deepcopy(self.corpus)
        row = next(r for r in corpus["obligations"] if r["id"] == "CY-ART-001")
        current = next(receipt for receipt in row["evaluation"]["receipts"]
                       if self.is_current(receipt, corpus["candidate"]))
        current["verification_identity"] = "b" * 64
        result = self.validate(corpus)
        # the product did not move, the verifier did: still valid data, expired authority
        self.assertEqual(result["structure"], "VALID")
        self.assertEqual(result["observed_distribution"], before["observed_distribution"])
        self.assertIn("CY-ART-001", result["expired_bindings"])

    def test_a_new_receipt_must_record_which_verifier_produced_it(self) -> None:
        corpus = copy.deepcopy(self.corpus)
        row = next(r for r in corpus["obligations"] if r["id"] == "CY-ART-001")
        # only the current binding: a verifier-only re-stamp leaves several receipts on
        # one build, and blanking every verifier would collide their (build, verifier)
        # identities — a defect of the mutation, not of the corpus
        current = next(receipt for receipt in row["evaluation"]["receipts"]
                       if self.is_current(receipt, corpus["candidate"]))
        current["verification_identity"] = "UNRECORDED"
        result = self.validate(corpus)
        self.assertEqual(result["structure"], "VALID")
        self.assertIn("CY-ART-001", result["expired_bindings"])

    def test_no_malformed_corpus_can_crash_the_validator(self) -> None:
        """Totality: every malformed input is a judgment, never an exception.

        A corpus that could raise would let broken or hostile data manufacture an
        apparent tooling outage in place of the INVALID verdict it has earned. Each
        case also asserts that an invalid corpus licenses no verdict distribution.
        """
        def first(corpus):
            return corpus["obligations"][0]

        def receipt(corpus):
            return first(corpus)["evaluation"]["receipts"][0]

        mutations = {
            "missing required field": lambda c: first(c).pop("evaluation"),
            "null where object expected": lambda c: first(c).update(contexts=None),
            "object where list expected": lambda c: first(c).update(depends_on={}),
            "list element wrong type": lambda c: first(c).update(authorized_evaluators=[1]),
            "row is not an object": lambda c: c["obligations"].__setitem__(0, "nope"),
            "obligations is not a list": lambda c: c.update(obligations={}),
            "obligations is empty": lambda c: c.update(obligations=[]),
            "semantics is not an object": lambda c: c.update(semantics="nope"),
            "relations is not a list": lambda c: c.update(relations="nope"),
            "candidate is not an object": lambda c: c.update(candidate=None),
            "falsification is not an object": lambda c: c.update(falsification=[]),
            "kill ratio is null": lambda c: c["falsification"].update(bespoke_relation_kill_ratio=None),
            "kill ratio is NaN": lambda c: c["falsification"].update(bespoke_relation_kill_ratio=float("nan")),
            "scope no release judges": lambda c: first(c).update(scope="artifact"),
            "malformed verdict": lambda c: first(c)["evaluation"].update(result="MAYBE"),
            "receipts is not a list": lambda c: first(c)["evaluation"].update(receipts={}),
            "receipt is not an object": lambda c: first(c)["evaluation"]["receipts"].__setitem__(0, 7),
            "malformed digest": lambda c: receipt(c).update(record_hash="zz"),
            "non-string build reference": lambda c: receipt(c).update(artifact_build=123),
            "build reference is not a build": lambda c: receipt(c).update(artifact_build="not a build"),
            "observed_at is not a date": lambda c: receipt(c).update(observed_at="test"),
            "observation is neither PASS nor FAIL": lambda c: receipt(c).update(result="MAYBE"),
            "empty anchor": lambda c: receipt(c).update(evidence=["deploy.sh#"]),
            "malformed verifier sentinel": lambda c: receipt(c).update(verification_identity="unrecorded"),
            "unknown evaluator class": lambda c: receipt(c).update(evaluator="NOPE"),
            "evidence is not a list": lambda c: receipt(c).update(evidence="js/ledger.js#mailtoBody"),
            "evidence element is not a string": lambda c: receipt(c).update(evidence=[42]),
            "bad anchor syntax": lambda c: receipt(c).update(evidence=["#anchor-with-no-file"]),
            "missing anchor": lambda c: receipt(c).update(evidence=["js/ledger.js#noSuchSymbol"]),
            "uncovered file": lambda c: receipt(c).update(evidence=["docs/deploy.md"]),
            "unknown obligation reference": lambda c: first(c).update(depends_on=["CY-NOPE-999"]),
            "self cycle": lambda c: first(c).update(depends_on=[first(c)["id"]]),
            "duplicate obligation id": lambda c: c["obligations"][1].update(id=first(c)["id"]),
            "duplicate receipt identity": lambda c: first(c)["evaluation"]["receipts"]
                .append(copy.deepcopy(receipt(c))),
        }

        def multi_node_cycle(corpus):
            a, b = corpus["obligations"][0], corpus["obligations"][1]
            a["depends_on"], b["depends_on"] = [b["id"]], [a["id"]]
        mutations["multi-node cycle"] = multi_node_cycle

        for label, mutate in mutations.items():
            with self.subTest(label):
                corpus = copy.deepcopy(self.corpus)
                mutate(corpus)
                result = self.validate(corpus)          # must not raise
                self.assertEqual(result["structure"], "INVALID", label)
                self.assertTrue(result["errors"], label)
                self.assertEqual(result["effective_distribution"]["status"], "NOT_LICENSED", label)
                self.assertEqual(result["observed_distribution"]["status"], "NOT_LICENSED", label)

    def test_unreadable_input_and_deep_structure_are_judgments_not_crashes(self) -> None:
        """Malformed bytes reach the validator before any schema: each must be INVALID, never INTERNAL_ERROR."""
        with tempfile.TemporaryDirectory() as tmp:
            for label, data in (("not UTF-8", b'{"a": "\xe9"}'), ("nested past the parser", b"[" * 100000),
                                ("an integer past the digit limit", b'{"a": 1' + b"0" * 5000 + b"}"), ("not JSON", b"{")):
                with self.subTest(label):
                    path = Path(tmp) / "corpus.json"
                    path.write_bytes(data)
                    with self.assertRaises(VAIC.CorpusError):
                        VAIC.load_json(path)
            for ledger in ('{"observations": []}', "[]"):
                with self.subTest(ledger):
                    self.assertIn("absent observation", self.anchored(ledger, "vaic/evidence/current-browser-observations.v0.json#x"))
            # a tree missing the files its identities hash is INVALID data, not a FileNotFoundError
            root = Path(tmp)
            (root / "index.html").write_text(f'<meta name="build-hash" content="{VAIC.current_build(ROOT)}">', encoding="utf-8")
            result = VAIC.validate(self.corpus, self.matrix, root)
            self.assertEqual(result["structure"], "INVALID")
            self.assertTrue(any("identity file css/film.css is missing" in e for e in result["errors"]))
            # and so is a tree whose index.html or allowlist cannot be read: the build it names is the data's too
            stamped = (root / "index.html").read_bytes()
            for label, files in (("no index.html", {}), ("an index.html that is not UTF-8", {"index.html": b"\xff\xfe"}),
                                 ("an allowlist that is not UTF-8", {"index.html": stamped, "deploy.paths": b"\xff\xfe"})):
                with self.subTest(label), tempfile.TemporaryDirectory() as bare:
                    for name, data in files.items():
                        (Path(bare) / name).write_bytes(data)
                    try:
                        VAIC.validate(self.corpus, self.matrix, Path(bare))
                        raised = None
                    except Exception as exc:        # the assertion is on which exception escapes
                        raised = exc
                    self.assertIsInstance(raised, VAIC.CorpusError, label)

    def test_the_dependency_walk_is_iterative(self) -> None:
        chain = {f"N{i}": [f"N{i + 1}"] for i in range(5000)}
        chain["N5000"] = []
        self.assertIsNone(VAIC.dependency_cycle(chain))
        chain["N5000"] = ["N0"]
        self.assertEqual(len(VAIC.dependency_cycle(chain)), 5002)

    def test_a_validator_defect_reports_internal_error_not_a_verdict(self) -> None:
        """The third outcome must exist, or totality is only a claim.

        A defect in the tool is not a judgment about the corpus: it exits 2, says
        INTERNAL_ERROR, prints the traceback, and publishes no structure verdict.
        """
        driver = (
            "import importlib.util, sys\n"
            f"spec = importlib.util.spec_from_file_location('vv', {str(ROOT / 'tools/vaic_validate.py')!r})\n"
            "module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)\n"
            "def defect(*args, **kwargs): raise RuntimeError('simulated validator defect')\n"
            "module.validate = defect\n"
            "sys.argv = ['vaic_validate']\n"
            "raise SystemExit(module.main())\n"
        )
        run = subprocess.run([sys.executable, "-B", "-c", driver], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(run.returncode, 2)
        self.assertIn("INTERNAL_ERROR", run.stderr)
        self.assertIn("simulated validator defect", run.stderr)
        self.assertNotIn("structure:", run.stdout)

    def test_a_malformed_matrix_cannot_crash_the_validator(self) -> None:
        for label, matrix in {
            "matrix is not an object": "nope",
            "evaluators is not a list": {"specification": "VAIC-0", "evaluators": {}},
            "evaluator row is not an object": {"specification": "VAIC-0", "evaluators": ["x"]},
            "coverage classes are not an object": {"specification": "VAIC-0", "evaluators": [], "coverage_classes": []},
        }.items():
            with self.subTest(label):
                result = self.validate(matrix=matrix)
                self.assertEqual(result["structure"], "INVALID", label)
                self.assertTrue(result["errors"], label)

    def test_an_invalid_corpus_licenses_no_distribution(self) -> None:
        corpus = copy.deepcopy(self.corpus)
        corpus["obligations"][0].pop("evaluation")
        result = self.validate(corpus)
        distribution = result["effective_distribution"]
        self.assertEqual(distribution["status"], "NOT_LICENSED")
        # the surviving seventeen are diagnostic only; nobody may read them as the corpus
        self.assertNotIn("counts", distribution)
        self.assertIn("diagnostic_partial", distribution)
        self.assertEqual(sum(distribution["diagnostic_partial"].values()),
                         len(self.corpus["obligations"]) - 1)

    def test_an_invalid_row_never_reaches_a_later_stage(self) -> None:
        # the original crash was a malformed row skipped by one pass and indexed by
        # the next; a shape failure must remove the row from every later stage
        corpus = copy.deepcopy(self.corpus)
        corpus["obligations"][0]["depends_on"] = "not-a-list"
        result = self.validate(corpus)
        self.assertEqual(result["structure"], "INVALID")
        self.assertTrue(any("depends_on must be list" in error for error in result["errors"]))
        # no cycle walk, verdict, or binding error was reported for the dropped row
        oid = self.corpus["obligations"][0]["id"]
        self.assertEqual([error for error in result["errors"] if error.startswith(f"{oid} receipt")], [])

    def test_a_digest_that_is_not_a_digest_is_corruption(self) -> None:
        corpus = copy.deepcopy(self.corpus)
        corpus["obligations"][0]["evaluation"]["receipts"][0]["record_hash"] = "not-a-digest"
        result = self.validate(corpus)
        self.assertEqual(result["structure"], "INVALID")
        self.assertTrue(any("not a sha256 digest" in error for error in result["errors"]))

    def test_missing_pass_receipt_fails_closed(self) -> None:
        corpus = copy.deepcopy(self.corpus)
        corpus["obligations"][0]["evaluation"]["receipts"] = []
        result = self.validate(corpus)
        self.assertEqual(result["structure"], "INVALID")
        self.assertTrue(any("PASS requires" in error for error in result["errors"]))

    def test_prior_build_observation_cannot_back_current_receipt(self) -> None:
        corpus = copy.deepcopy(self.corpus)
        corpus["obligations"][0]["evaluation"]["receipts"][0]["evidence"] = [
            "vaic/evidence/current-browser-observations.v0.json#mobile_geometry"
        ]
        result = self.validate(corpus)
        self.assertEqual(result["structure"], "INVALID")
        self.assertTrue(any("was not made on build" in error for error in result["errors"]))

    def test_evaluator_cannot_exceed_relation_authority(self) -> None:
        corpus = copy.deepcopy(self.corpus)
        row = next(row for row in corpus["obligations"] if row["id"] == "CY-EPI-003")
        row["authorized_evaluators"] = ["STATIC_ANALYZER"]
        row["evaluation"]["receipts"][0]["evaluator"] = "STATIC_ANALYZER"
        result = self.validate(corpus)
        self.assertEqual(result["structure"], "INVALID")
        self.assertTrue(any("lacks authority" in error for error in result["errors"]))

    def test_bounded_receipt_cannot_satisfy_exhaustive_obligation(self) -> None:
        corpus = copy.deepcopy(self.corpus)
        row = next(row for row in corpus["obligations"] if row["id"] == "CY-ART-001")
        row["evaluation"]["receipts"][0]["coverage"] = "BOUNDED"
        result = self.validate(corpus)
        self.assertEqual(result["structure"], "INVALID")
        self.assertTrue(any("not licensed" in error for error in result["errors"]))

    def test_policy_cannot_remove_inherited_obligations(self) -> None:
        corpus = copy.deepcopy(self.corpus)
        corpus["semantics"]["policy_may_remove_core_or_grammar"] = True
        result = self.validate(corpus)
        self.assertEqual(result["structure"], "INVALID")
        self.assertTrue(any("must not remove" in error for error in result["errors"]))

    def test_a_row_cannot_leave_judgment_by_a_severity_relabel(self) -> None:
        # until the audit of 2026-10-29 only core and grammar rows had their severity checked: CY-SEM-003 relabelled
        # 'Mandatory' left the projection's judgment and the corpus stayed VALID
        for oid, severity in (("CY-SEM-003", "Mandatory"), ("CY-ORIGIN-001", "mandatory")):
            corpus = copy.deepcopy(self.corpus)
            next(row for row in corpus["obligations"] if row["id"] == oid)["severity"] = severity
            result = self.validate(corpus)
            self.assertEqual(result["structure"], "INVALID", oid)
            self.assertTrue(any(error.startswith(oid) and "severity" in error for error in result["errors"]), oid)

    def test_not_evaluated_cannot_carry_pass_receipt(self) -> None:
        corpus = copy.deepcopy(self.corpus)
        pending = next(row for row in corpus["obligations"] if row["evaluation"]["result"] == "NOT_EVALUATED")
        pending["evaluation"]["receipts"] = copy.deepcopy(corpus["obligations"][0]["evaluation"]["receipts"])
        result = self.validate(corpus)
        self.assertEqual(result["structure"], "INVALID")
        self.assertTrue(any("must not carry" in error for error in result["errors"]))

    def test_origin_pass_cannot_compensate_for_projection_failure(self) -> None:
        corpus = copy.deepcopy(self.corpus)
        # the projection failure is made here, never borrowed from the live corpus: until 2026-10-12
        # this test leaned on CY-TEMP-002 never having been evaluated, and a corpus that legitimately
        # passes its projection would have turned the law into a harness failure
        build = corpus["candidate"]["build_identity"]
        ink = next(row for row in corpus["obligations"] if row["id"] == "CY-SEM-003")
        ink["evaluation"]["receipts"] = [r for r in ink["evaluation"]["receipts"] if r["artifact_build"] != build]
        origin = next(row for row in corpus["obligations"] if row["scope"] == "origin")
        # a receipt only certifies the candidate it is bound to, so the synthetic
        # origin PASS has to be an observation of THIS build to license anything
        receipt = self.current_receipt(corpus)
        receipt.update({
            "evaluator": "ORIGIN_HARNESS", "coverage": "EXHAUSTIVE",
            "environment": {"capability_profile": "test_origin", "runtime": "test"},
            "harness_identity": "negative-control-origin-harness",
            "harness_version": "test",
            "method": {"measurement": "synthetic complete origin closure", "threshold": "all", "units": "boolean"},
            "evidence": ["deploy.sh#artifact-source-allowlist"], "observed_at": "2099-01-01",
        })
        origin["evaluation"] = {
            "result": "PASS",
            "receipts": [receipt],
        }
        result = self.validate(corpus)
        self.assertEqual(result["structure"], "VALID")
        self.assertEqual(result["origin"], "VALID")
        self.assertEqual(result["projection"], "INVALID")
        self.assertEqual(result["release"], "NOT_CERTIFIED")

    def test_escape_relation_and_bespoke_kill_criterion_are_enforced(self) -> None:
        corpus = copy.deepcopy(self.corpus)
        corpus["relations"].append("CUSTOM")
        for row in corpus["obligations"][:5]:
            row["relation_implementation"] = "bespoke"
        result = self.validate(corpus)
        self.assertEqual(result["structure"], "INVALID")
        self.assertTrue(any("escape" in error for error in result["errors"]))
        self.assertTrue(any("kill criterion" in error for error in result["errors"]))


    # ---- the re-stamp tool: rebinding the candidate must never touch a receipt ----
    def scrambled(self, tmp: str) -> tuple[Path, str]:
        """A corpus whose candidate AND current receipts are bound to a fake build.

        Rebinding every occurrence of the current build leaves the receipts expired
        (one per obligation, so no duplicate identity) and the candidate stale — the
        state a build change leaves behind before anyone re-stamps.
        """
        path = Path(tmp) / "corpus.json"
        raw = (ROOT / CORPUS).read_text(encoding="utf-8")
        text = raw.replace(self.corpus["candidate"]["build_identity"], "0" * 16)
        path.write_text(text, encoding="utf-8")
        return path, text

    def test_restamp_rebinds_the_candidate_and_never_edits_a_receipt(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path, before_text = self.scrambled(tmp)
            before = json.loads(before_text)
            self.assertEqual(RESTAMP.stamp(ROOT, path), ["build_identity"])
            added = RESTAMP.append(ROOT, path, harness=self.harness(), today="2099-01-01")
            text = path.read_text(encoding="utf-8")
        after = json.loads(text)
        self.assertEqual(after["candidate"], self.corpus["candidate"])
        self.assertTrue(added)
        for old_row, new_row in zip(before["obligations"], after["obligations"]):
            old = old_row["evaluation"].get("receipts") or []
            new = new_row["evaluation"].get("receipts") or []
            self.assertEqual(new[:len(old)], old, new_row["id"])     # history intact, in order
            self.assertLessEqual(len(new) - len(old), 1, new_row["id"])
        # a text-level insertion: every hand-formatted line survives, in order
        survivors = iter(line.rstrip(",") for line in text.splitlines())
        for line in before_text.splitlines():
            if line.strip().startswith('"build_identity"'):
                continue                                                # the one value stamp rewrites
            self.assertTrue(any(line.rstrip(",") == kept for kept in survivors), line)

    def test_restamp_appends_nothing_to_a_candidate_stale_on_any_coordinate(self) -> None:
        """A new receipt is bound to every coordinate of the candidate, so each must be the tree's before one is written.
        Until the audit of 2026-10-29 append() looked at the build alone: under an unchanged build a moved verifier's
        observation would have been recorded under the verifier before it."""
        for field in ("kernel_hash", *RESTAMP.RECEIPT_BINDING):
            with self.subTest(field), tempfile.TemporaryDirectory() as tmp:
                stale = copy.deepcopy(self.corpus)
                stale["candidate"][field] = "0" * len(stale["candidate"][field])
                path = Path(tmp) / "corpus.json"
                path.write_text(json.dumps(stale, indent=2, ensure_ascii=False), encoding="utf-8")
                with self.assertRaises(VAIC.CorpusError):
                    RESTAMP.append(ROOT, path, harness=self.harness(), today="2099-01-01")

    @staticmethod
    def harness(failing: str = "") -> dict:
        """RESTAMP.HARNESS with each command replaced by `true`, or `false` for the one named failing"""
        return {k: {**spec, "command": ["false"] if k == failing else ["true"]} for k, spec in RESTAMP.HARNESS.items()}

    def test_restamp_appends_one_current_receipt_per_automated_obligation_with_its_real_result(self) -> None:
        failing = "deploy.sh plus tools/test-site.py"
        harness = self.harness(failing)
        with tempfile.TemporaryDirectory() as tmp:
            path, before_text = self.scrambled(tmp)
            before = json.loads(before_text)
            with self.assertRaises(VAIC.CorpusError):
                RESTAMP.append(ROOT, path, harness=harness)        # stale candidate: fail closed
            RESTAMP.stamp(ROOT, path)
            added = dict(RESTAMP.append(ROOT, path, harness=harness, today="2099-01-01"))
            self.assertEqual(RESTAMP.append(ROOT, path, harness=harness), [])   # idempotent
            after = json.loads(path.read_text(encoding="utf-8"))
        cand = after["candidate"]
        automated = {row["id"]: (row["evaluation"].get("receipts") or [])[-1]["harness_identity"]
                     for row in before["obligations"]
                     if any(r.get("harness_identity") in RESTAMP.HARNESS and r.get("verification_identity") != VAIC.EXTERNAL
                            for r in row["evaluation"].get("receipts") or [])}
        self.assertEqual(set(added), set(automated))
        external = {row["id"] for row in before["obligations"]
                    if any(r.get("verification_identity") == VAIC.EXTERNAL for r in row["evaluation"].get("receipts") or [])}
        self.assertTrue(external and external.isdisjoint(added), "browser observations are never re-run here")
        for row in after["obligations"]:
            if row["id"] not in added:
                continue
            current = [r for r in row["evaluation"]["receipts"]
                       if r["artifact_build"] == cand["build_identity"] and r["verification_identity"] == cand["verification_identity"]]
            self.assertEqual(len(current), 1, row["id"])
            receipt = current[0]
            expected = "FAIL" if automated[row["id"]] == failing else "PASS"
            self.assertEqual(receipt["result"], expected, row["id"])
            self.assertEqual(row["evaluation"]["result"], expected, row["id"])
            self.assertEqual(receipt["harness_version"], cand["build_identity"])
            self.assertEqual(receipt["observed_at"], "2099-01-01")
            self.assertEqual({k: receipt[k] for k in RESTAMP.RECEIPT_BINDING}, {k: cand[k] for k in RESTAMP.RECEIPT_BINDING})
            # the receipt says what THIS command observed, never what the previous receipt said
            spec = RESTAMP.HARNESS[receipt["harness_identity"]]
            self.assertEqual(receipt["evidence"], spec["evidence"])
            self.assertIn(f"exactly the {len(VAIC.deploy_paths(ROOT))} deploy.paths files", receipt["method"]["threshold"])
            self.assertEqual(spec["command"][2:], [f"SiteContractTests.{e.partition('#')[2]}" for e in spec["evidence"] if e.startswith("tools/test-site.py#")],
                             "the evidence names exactly the tests the command runs")
        self.assertIn("FAIL", added.values())

    def test_a_failing_harness_appended_by_restamp_is_a_valid_fail(self) -> None:
        """The audit's reproduction (2026-10-18): restamp appended a FAIL after 66 PASS receipts and the validator
        called the corpus INVALID, so the first real regression would have had no honest record."""
        corpus = copy.deepcopy(self.corpus)
        for row in corpus["obligations"]:
            row["evaluation"]["receipts"] = [r for r in row["evaluation"]["receipts"]
                                             if not (row["id"] == "CY-ART-001" and self.is_current(r, corpus["candidate"]))]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "corpus.json"
            path.write_text(json.dumps(corpus, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            self.assertEqual(RESTAMP.append(ROOT, path, harness=self.harness("deploy.sh plus tools/test-site.py"), today="2099-01-01"),
                             [("CY-ART-001", "FAIL")])
            result = self.validate(VAIC.load_json(path))
        self.assertEqual(result["structure"], "VALID", result["errors"])
        self.assertEqual(result["effective"]["CY-ART-001"], "FAIL")
        self.assertEqual(result["release"], "NOT_CERTIFIED")


if __name__ == "__main__":
    unittest.main(verbosity=2)
