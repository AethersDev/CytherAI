# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Development

Pure static site — no framework, package manager, bundler, or linter. The
zero-dependency verification entrypoint is `./verify.sh`; it runs the jsc module and
logic regressions, the Python projection/integration tests, and the corpus validator.
Browser-only checks (layout, service worker, reading ink over the film, the settled state)
remain in `docs/deploy.md`; the retired front doors' laws run against their snapshots,
`backup/instrument-v1/verify.sh`, `backup/drawing-set-v1/verify.sh` and
`backup/unhappened-v1/verify.sh`. Every push to `main` runs `./verify.sh` again on GitHub (`.github/workflows/verify.yml`: a clean
checkout with the whole history, on a macOS runner for jsc, Python 3.10 or later): a second observer that gates and publishes
nothing, free while the repository is public and skipped if it is private (the owner, 2026-11-24: CI within the free tier).
Serve with any static file server: `python3 -m http.server 8000` from the repo root — but
`http.server` answers no byte ranges, so the films cannot seek there (and Safari plays no video
from it); a browser observation that seeks a film needs a server that answers `Range` (GitHub
Pages does, and so does the system Ruby's: `./deploy.sh && ruby -run -e httpd dist -p 8000`).

One check at a time: a jsc regression takes the modules it needs before it, in load
order, exactly as `verify.sh` lists them (`$JSC js/manifest.js js/instrument.js
tools/test-boundary.js`). `tools/test-site.py`, `tools/test-vaic.py`, `tools/test-release.py` (the build and the publish, in sites of their own under a temporary directory), `tools/test-record.py` (the recorder), `tools/test-origin.py` (the origin check, against a server of its own) and `tools/test-probes.py` (the ink and settle probes' own verdicts, the browser tab faked) are `unittest`
(`python3 tools/test-vaic.py VaicCorpusTests.test_<name>`); the other `tools/test-*.py`
are plain scripts. All Python tooling is stdlib `python3`; `.venv` holds only
`websocket-client`, for driving Chrome over CDP: the committed browser probes
`tools/probe-ink.py` (CY-SEM-003) and `tools/probe-settle.py` (CY-TEMP-001), run as
`.venv/bin/python tools/probe-<name>.py dist <out-dir>`, and `tools/probe-origin.py` for the live origin (CY-ORIGIN-001); their receipts are `EXTERNAL` and cite the ledger. `tools/probe-arrival.py` (the same way; no obligation, run after any change to the front door, the bar, the anchors, the page's edges or the contact pages) holds the audit of 2026-11-05, its re-check of 2026-11-06 (but that nothing shows through the header, retired on 2026-12-01 when the header became glass), the front door's reading since 2026-11-25 (restated 2026-12-01 for the night under the film, with `plates`: a pointer on each system's picture opens its room) and, since 2026-11-28, that the header's rows do not wait for the identity's type (`swap`) and, since 2026-11-30, that Arabic is nowhere letter-spaced or upper-cased and an Arabic block is in the Arabic face (`arabic`) and, since the pre-freeze review of 2026-12-01, that the film can be stopped where it plays, by a keyboard and by a pointer (`stop`), and that on every page a link with words of its sentence beside it is told by a line of 3:1 (`lines`), and since the review of 2026-12-02 that a keyboard's first stop on every page skips the header and gives the focus to the page's `main` (`skip`), that each player's caption link lands on its text with its disclosure open (`texts`), and that the brief's contents land on their sections, each group's links on one line (`contents`), and since 2026-12-06 that a page on paper (a browser's print, its Save as PDF) carries no header, skip link, film or scene control, nothing fixed or sticky, and every word at 4.5:1 on white (`print`), and since 2026-12-07 that the principle opens with the first system's heading in its window and the first system's address leaves none of the principle cut above the bar (`layout`) and that no line stands over a system's row or the invitation (`edges`), and since 2026-12-07 that the opening's words stand clear of the scene at every window's shape, 320 to 2560 px wide and 256 to 1472 tall, no word's box over a pixel the scene darkens past its ink at any moment (`clear`), `tools/probe-widths.py` (the same way; no obligation, run after any change to a page or a stylesheet) holds every page at thirteen widths, 320 to 1920 px, every disclosure open, to its window and its boxes, `tools/probe-return.py` (the same way; no obligation, run after any change to `sw.js`, to how `js/film.js` registers it or to how a page names its resources) holds a returning visitor with a publish between two visits, and `tools/probe-ios.py` (the same way; no obligation, run after any change to how `js/film.js` loads or holds the film, to the header or to where an address lands) holds the same in the iOS Simulator's WebKit, where a screenshot alone can see a resting frame, and, since 2026-12-01, that nothing of a page stands under the status bar (`status`). `tools/probe-turn.py`, the regression of Both looked flat's clip on a turned phone, retired with that page on 2026-12-03 (`backup/both-looked-flat-v1/`). `tools/probe-colours.py` (the same way; no obligation, run after any change to `every-colour-counts/`, to its Arabic page, to `css/room.css` or to the header) holds Every colour counts as a visitor meets it, by its buttons and from screenshots: its story's figures, its ring against the mark, the colours that stand in a heart, ten shapes of window at each of its states, that nothing runs once nothing changes, that it is silent until asked, a finger on a grain, and a lost graphics context; `tools/test-colours.js` (jsc, in `./verify.sh`) counts its figures again over all 16,777,216 colours. `CANONICAL_REF` is local
`master`, which tracks `origin/main`; there is no local `main`. A fresh clone has no `master`, and the
guards fail rather than walk nothing: `git branch master origin/main`.

The first VAIC-0 research corpus lives under `vaic/`. `./verify.sh` validates its
schema, receipt authority/build binding, coverage scope, and negative controls.
Corpus `FAIL` or `NOT_EVALUATED` results are reported without being laundered into
structural test failures; an invalid corpus or receipt exits nonzero.

**A receipt says what was observed; its binding says where that observation applies;
the verdict for the current candidate is derived from both.** An observation is
immutable — never rewrite a recorded `PASS` into `NOT_EVALUATED` because the bytes
moved. A new build expires the observation's authority, not the observation: a
receipt naming an older build is `STALE` and derives `NOT_EVALUATED`, so a historical
`FAIL` condemns a new candidate no more than a historical `PASS` certifies one. Both
are history until reproduced. Re-running a harness therefore APPENDS a new receipt
rather than editing an admitted one, and a `FAIL` appended after a history of `PASS` is a
regression on record — a later `PASS` a fix — never corruption: a row's `result` is the verdict
of its receipts bound to the current candidate (one current `FAIL` is never outvoted by a
current `PASS`), or, with none current, its latest observation. A receipt is identified by
(build, record, policy, verifier), an `EXTERNAL` one also by the observation it cites, so two
browsers' observations of one build are two receipts. `INVALID` is reserved for malformed data (bad digest,
unresolvable evidence pointer, cycle, schema violation, or a receipt that claims the
current build AND the current verifier while carrying another candidate's served-set or grammar
digest; a moved record or policy under an unchanged build only expires it);
stale-but-well-formed
evidence keeps structure `VALID` and reports `current evidence: INCOMPLETE`. Result
distributions are derived by the validator and never written into a test.

**Admitted observations are immutable. Provisional observations may be discarded before
admission. Re-evaluation appends; it never edits an admitted observation.** A harness
runs many times while one verifier is being built, and those executions are facts but
not institutional receipts. Immutability begins at ADMISSION, not at the moment a test
process emitted `PASS`:

```
EXECUTION → PROVISIONAL OBSERVATION → candidate/verifier still moving?
                                        yes → discard or replace it
                                        no  → ADMIT → IMMUTABLE RECEIPT
```

**A commit records a state; canonical reachability admits it.** A receipt is *admitted*
iff it occurs in a corpus state reachable from the **canonical admission lineage**,
`refs/heads/master` (declared as `CANONICAL_REF` in `tools/test-vaic.py`, which is where
the guards enforce it). Three strengths, never treated as equivalent:

| state | claim |
|---|---|
| **PROVISIONAL** — working tree, or any development lineage | a reproducible development state |
| **ADMITTED** — reachable from the canonical ref | an institutional state, immutable |
| **ANCHORED** — additionally bound outside mutable git history | history cannot be silently rewritten undetected |

A commit on a development branch is therefore a **candidate** state, still replaceable:
a bogus receipt committed on a branch that is never merged creates no institutional
history, and merging is the act of admission. Git is the enforcement boundary, not the
concept — squashing or splitting commits changes nothing, but **a genesis commit must
not be squashed away on merge**, or the named admission event survives only on a
disposable branch while some other commit becomes the real first admission. CytherAI
claims the first two rows today; only a signed tag or external transparency anchor would
buy the third, and none is claimed.

**Hard boundary: a receipt that has appeared in any committed canonical corpus may never
later be reclassified as a draft.** "It was only intermediate" must be knowable at the
time, never asserted afterwards because the history became inconvenient.
`tools/test-vaic.py` enforces this against `HEAD`.

It follows that **an epoch is an admitted institutional state on the canonical lineage,
not every transient or merely committed computational state.** Three verifier edits
inside one development transaction are one epoch, not three.

**A corpus transition is a successor, never a subtraction.** Each corpus supersedes the
one before (`supersedes`: `v1` → `v0`, re-bound to the drawing set; `v2` → `v1`, re-bound
to THE UNHAPPENED; `v3` → `v2`, re-bound to the film), carries every receipt of its predecessor
verbatim, and records on every
row a `transition`: **CARRIED_FORWARD** — the requirement is unchanged, its surface and
verifier re-bound to the current front door (`successor_surface`, `rebound_fields`, and
`version` + 1 when a field moved) — or **SUPERSEDED** — the mechanism it governed retired
(`retired_mechanism`, `preserved_in`). A superseded
obligation's effective verdict is `SUPERSEDED`: neither PASS, FAIL nor NOT_EVALUATED; it
enters no projection or release judgment; a receipt bound to the current build on it is
`INVALID` (the build does not ship its mechanism); its observations stand. Supersession
is not satisfaction, failure, or revocation. The guards walk every lineage (`LINEAGE`),
so a receipt admitted into `v0` or `v1` on master must remain, unchanged, in the live `v2`.

**Admission freezes meaning, not incidental serialization.** What is immutable is the
observation — obligation, observed candidate, verdict, method, environment, evidence,
and verifier provenance as recorded. Exact equality is today's *implementation* of that
rule because the corpus has seen no schema migration; a future `v0 → v1` representation
change is permitted through a mechanically verified bijection preserving those
semantics. "Byte-identical forever" is not the law and must not become a trap.

**Three times stay distinct and are never conflated:** *observation time* (when the test
or browser observation happened), *admission time* (when the institution accepted it into
canonical history), and *applicability* (whether it licenses the candidate under
consideration). **Genesis may admit observations older than the ledger. Admission does
not rewrite their provenance, observation time, or authority.** Admitting a receipt whose
verifier is `UNRECORDED` or `EXTERNAL` claims only that the observation is part of the
record with exactly the limitations recorded — never that the current verifier produced
it. `UNRECORDED` is bounded provenance, not shameful provenance; `EXTERNAL` is evidence
from outside the recorded verification boundary, not invalid evidence. Never tidy either
into something prettier before admitting it: the limitation is part of the historical fact.

**Two guards, because they answer different questions.** The HEAD guard asks *am I about
to delete or mutate admitted history?*; the history walk asks *has admitted history ever
disappeared at any earlier transition?* — a receipt admitted in commit A and dropped in B
is invisible from C. Both live in `tools/test-vaic.py`. Their altitude is **append-only
relative to retained repository history, which is not externally anchored historical
immutability**: a force-push, rebase, or repository replacement rewrites the universe the
guards inspect. That is the same boundary the floor already draws — the page renders the
commitment; it does not notarize it. A signed tag or external transparency anchor would
buy the second property, and is not claimed today.

**A location is not an identity.** Evidence resolves as
`receipt → build identity → covered file identity → semantic anchor`, never by line
number. An anchor is a language symbol (`js/ledger.js#mailtoBody`) or, where the file
has none, an explicit `EVIDENCE: slug` comment; it must be defined exactly once in the
cited file. Line numbers may drift without invalidating evidence; a deleted, renamed,
or duplicated anchor is `INVALID`, because the historical record has stopped resolving.
A receipt may only cite a file that `IDENTITY_COVERAGE` in `tools/vaic_validate.py`
declares, so **adding a harness file means adding it there** — otherwise receipts
cannot cite it. **Retirement is a move, not a deletion:** a retired file (`RETIRED`)
lives whole in a declared snapshot (`ARCHIVES`: `backup/instrument-v1/`,
`backup/drawing-set-v1/`), a
receipt observed on an earlier build resolves it there by the path it had then, and a
receipt bound to the current build may not cite it at all — the build does not ship it.
Identities stay separated by role (record, kernel, grammar, policy, artifact,
verification) and are never collapsed into one digest, so a receipt states exactly
what moved. An observation binds both the candidate and the verifier that
produced it: editing any file in the verification set expires the receipts that set
produced, and re-running the harness re-stamps them.

**The validator boundary is total.** Every input yields exactly one of `VALID` (exit 0),
`INVALID` (exit 1, a judgment about the *data*, errors enumerated), or `INTERNAL_ERROR`
(exit 2, a defect in the validator, traceback printed). Malformed data must never escape
as a Python exception, so a broken corpus cannot manufacture an apparent tooling outage
in place of the verdict it has earned. Validation is staged — SHAPE, REFERENCE, IDENTITY,
GRAPH, admissibility, effective verdict — and **invalid objects may be described but may
not participate**: a row failing SHAPE never reaches the dependency graph, and a receipt
that cannot be typed binds nothing. A structurally invalid corpus licenses **no**
distribution; counts over parsed survivors are reported as `diagnostic_partial` under
`status: NOT_LICENSED`, never as the corpus's verdict.

**Artifact identity is a projection of tracked source, not a hash of `dist/`.** The
deployable set is declared once in `deploy.paths`, read by `deploy.sh` and by the
validator, so the shipped set and the hashed set cannot drift. Two clean checkouts of
one commit produce the same identity **without building anything**; a stray
`dist/.DS_Store` cannot change it, and deleting `dist/` leaves it computable. Paths are
hashed beside their bytes, so moving a file is a different artifact. No commit id, dirty
flag, or timestamp enters it: git says where bytes came from, artifact identity says
which bytes constitute the candidate. `./verify.sh` is therefore **read-only** — it no
longer runs `./deploy.sh`; a test builds into a temp directory instead (`./deploy.sh <dir>`; until 2026-11-24 the destination came from the environment, `DIST`, and was removed before anything was checked). `deploy.sh` replaces only what it built: a destination that is not, to the byte, what it
last built there (its record stands beside it, `<destination>.sha256`) is left whole, to be renamed aside (`mv dist dist.aside`),
and the old artifact is removed only once the new one stands in its place.

**Release policy consumes effective verdicts; the validator never reads policy.** The
validator says what a verdict *is*; `vaic/release-dispositions.v0.json` records what the
owner has *decided*, and a disposition never changes a verdict. Every obligation whose
**effective** verdict is `FAIL` needs an obligation-keyed disposition, and every `FAIL`
recorded in the evidence ledger must be named even when its binding has expired —
documentation may explain a failure differently, but may not make it disappear. A
`NOT_EVALUATED` is **not** folded into either rule: missing evidence and a tested defect
may both block release, but under different clauses.

Zero external requests, ever. The homepage CSP forbids inline `<script>` (`script-src 'self'`); all homepage JS is in external modules (its one data block, the Organization's JSON-LD, runs nothing). No node — verify JS with
`jsc`: `/System/Library/Frameworks/JavaScriptCore.framework/Versions/A/Helpers/jsc`.
`./verify.sh` parses every served script (each `.js` in `deploy.paths`) with jsc's `checkSyntax`, which parses
without running, so a browser global is no failure there; a SyntaxError is. The record and the engine
(`js/manifest.js`, `js/instrument.js`) run under jsc in the boundary and projection checks.
Chrome is installed (158 on 2026-12-01); browser observations are driven over CDP (headless, an
`Emulation.setDeviceMetricsOverride` viewport, `./generate-integrity.sh` first or SRI
blocks every module).

The interrupted-visit regression is `.venv/bin/python tools/probe-interruptions.py dist <out.json>`. It runs English and Arabic media restarts, clipboard fallbacks, history and disconnected navigation in a disposable Chrome profile, and since 2026-12-06 a phone turned between a stop and the next play, a scene that cannot be fetched, and a page opened in a tab that is not showing. The original and corrected schedules are in `docs/deploy.md` §5bb.
For a returning visitor coming from a known build, give `tools/probe-return.py` the previous artifact with `--from-network-first <dir>` for workers from `6a7d56d` onward. Use `--from <dir>` for the earlier cache-first worker. The two histories have different expected first pages.

After changing any served file (anything in `deploy.paths`, HTML included — the build
identity is the served-artifact manifest), re-run `./generate-integrity.sh` (SRI + the
`build-hash` meta + the worker cache name), then `python3 tools/vaic_restamp.py` (re-stamps
the VAIC candidate, appends the automated-set receipts; existing receipts are never edited). Once `tools/probe-ink.py` and
`tools/probe-settle.py` pass on that candidate, `python3 tools/vaic_record.py <ink.json> <settle.json> "<what changed>"` appends their
observations and receipts (the origin's follow the publish: `tools/probe-origin.py --record`). A scratchpad goes with its session, so a release tool lives in `tools/`.

The figures the pages print — CytherCAD's validation record on `pages/brief.html` and in CytherCAD's rooms
(`cythercad/`, `ar/cythercad.html`; since 2026-12-01 the front doors print its one figure and its date, in CytherCAD's row, and nothing else: they printed none from 2026-10-21) — are projections of `js/manifest.js`:
marked elements (`data-m="name"`) that `python3 tools/project-manifest.py` rewrites from `CytherManifest.project` (no page
reads them back at runtime: no page loads the record). After a manifest edit, run the projector before the integrity
step; `tools/test-projection.py` fails on a stale page, an unknown name, an identifier the brief or a CytherCAD room does
not print, or any mark on a front door but that figure and its date. **The record states what its run's own files show** (2026-10-21, at the review of
the production handover): until then it printed *0.00% invalid on an external benchmark, against 10.00% for DeepCAD* and
five more rows, but the 192 descriptions were chosen and run by CytherAI, the run's result file shows 1 invalid part in
384, DeepCAD's figure was the Text2CAD paper's own test, and no run supports the other rows as printed; the corrected
record and its evidence are `docs/deploy.md` §5ad, the six rows as first printed `backup/cold-paper-v1/pages/brief.html`.

The architecture and change-impact guide is `docs/architecture.md`; running the site day to day (the host, the domain,
the mailboxes, monitoring, restoring a build, and what only the owner can settle) is `docs/operations.md`.

## Architecture — the film

The homepage opens on its statement, *Let AI change things. Keep control of what changes.*, with **Explore our work ↓** and **Talk to us →**: they stand from the first paint (the audit of 2026-11-05; until then they waited for the film's 10.6th second, LCP 11.3 s: `docs/deploy.md` §5ad, §5ag). Behind them, on the page's own paper, STILL's scene plays once (since 2026-12-06, on a design review the owner approved the day before: `docs/deploy.md` §5bg). STILL is the owner's film of the mark (`docs/deploy.md` §5be): an instrument of eight positions rearranges itself by one rule, position n taking as many balls as there are positions holding n: the first never settles, the second comes to rest, then all 6,435 arrangements stand in a field, 1,680 of them at rest on the one arrangement, 4 2 1 0 1 0 0 0, and the balls of one at rest become the mark. The scene is its second instrument, rendered again for the page from the film's own score (`~/Desktop/cyther-studies/cytherai/still/home/`, outside the repository): a moment on its first arrangement, its two moves (the film's 19.2 s and 20.7 s), its light coming up at rest, and a hold, 11 s, silent, the camera locked. Four compositions, `film/scene-<en|ar>-<desktop|phone>`: 1920×1000 in a wide window, the instrument on the statement's trailing side and its shadow crossing towards the words; 1080×2082 upright or where a window is too short for both, the disc whole at the lower trailing edge under the statement, all eight balls in view through both moves and at rest (the owner's choice on 2026-12-05: across the two moves the balls visit every position, so the first crop, the disc entering from the corner, kept four off-screen before the first move in English and one at rest in Arabic). In a window near square the scene keeps to the room the words leave it (since 2026-12-07, the owner approving the fix proposed for 800×700 and 480×320): wide, no taller than 56vw nor reaching within 330 px of the leading edge, and lifted clear of its controls where that makes it short; upright, its box at most .82 of its height wide (.726 at most 480 px tall, where the words and the controls stand stacked) and a short stage grown to hold the words over the disc. Until then it was the stage's height whatever the window's shape and ran under the words in nearly every window near square (*Talk to us* 4.04:1 at 720×800, half of a laptop's screen), which no probe's window was (`tools/probe-arrival.py`, `clear`; `docs/deploy.md` §5bi). Each frame is the instrument and its shadows laid on #f4f1ea, so there is no frame to see: on a page of that colour Chrome and the iOS Simulator's WebKit show the eight stills' paper exactly and the four films' 1 level from it, the nearest an 8-bit film comes (245 241 235). That holds only while the paper is drawn in RGB, the stills are encoded by libjpeg and each film says its transfer is sRGB, which `tools/test-site.py` holds: left to ffmpeg's defaults the phone stills stood 5 levels off in blue, and Chrome converts a film that says BT.709 or nothing, 3 levels light with its shadows lighter still (`docs/deploy.md` §5bg). The words stay in HTML. STILL whole (1080×1350, 46 s, with sound, `film/still.mp4`, *Still · A short film*) is its room's, `pages/still.html` and `ar/still.html`, behind *Watch Still · 46 s* («شاهد «سكون» كاملًا · 46 ثانية»); from 2026-12-03 to 2026-12-06 it played whole beside the statement in a 4:5 reel, ending on the mark, which was the still state (`backup/still-reel-v1/`). Nightfall, the film before it (2026-11-23 to 2026-12-03: a rooftop room, a street, a lightning mast; a landscape and a portrait master of 15.125 s, silent, the statement over it), is `backup/nightfall-v1/`.

Under the film the page is in its own flow (2026-11-25, the owner: *when you first enter you see the new film but when you scroll it changes to the old one … treat UX as part of engineering*), and since 2026-12-01 it is one site with the film (the owner, 2026-11-30: after the film *all they see is a white pages with texts nothing special*, the film and the page *more like diffrient website*; mock-ups A, B and C were shown and A chosen: `docs/deploy.md` §5ax). Since 2026-12-03 all of it is on the identity's paper, as the film is: under the opening it is one list (since 2026-12-07, the owner: *why the website feels like pages when u scrol down rather than being one connected one*; mock-ups A and B were shown and A chosen: `docs/deploy.md` §5bh): the principle (*Our work* · *The model proposes. The system decides.*) is the list's title, the first system's heading in the window with it (from 2026-12-06 it had a screen of its own beside the scene's last frame, `backup/principle-screen-v1/`), no line stands between the rows, and each system has a headline, a description and a route. SijilOS links to the point-of-sale section of the brief. The four systems with rooms carry their own images or figure (.plate: the frame its room's film or recording stands on, in the page's language where the room has one; CytherCAD, whose room has no picture, shows its record's figure, *1 of 384*, projected, the owner's choice; on a phone ADII's shows its recording's Sign-off panel at 3.1 times, the same frame's own pixels, since its whole frame set *The AI that proposes a fix can't approve it.* about 4 px tall there (the owner, 2026-12-03, on the review of 2026-12-02; `tools/probe-arrival.py`, `plates`); a pointer on a picture goes where the route goes, and the route stays the row's one named link). The invitation, *What are you building?*, with the contact address, stands on the scene's last frame, the opening's composition again on the page's paper (until 2026-12-07 beside the film's cover frame in a box, `backup/principle-screen-v1/film/still-rest.jpg`), as Nightfall's invitation stood over the room that film left from (the owner: *we see the building from outside at the top of the page and end up inside it when we're invited to talk*), and has the last word: a line under it that named the picture, on one build, was cut on review (2026-12-01); its route to Both looked flat retired with that page on 2026-12-03. Nothing on the front door is read over a picture: from 2026-12-01 to 2026-12-03 the principle and the invitation stood on Nightfall's night, the invitation's words over its first frame by a darkness tied to them, and from 2026-11-25 to 2026-12-01 everything under the film was on paper, in words alone. The opening leaves 104 px of the page under it in the first window (`--peek`; 92 on a phone), with the principle's label in it, so a first view never looks like the whole page. No script moves, fades or holds any of it: `js/film.js` names the scene and its one control, Replay, and nothing else (`tools/test-site.py`). The systems stand under one principle, a shared principle, never a product connection.

From 2026-10-20 to 2026-11-25 a twenty-five-second scene the scroll moved through, the passage, stood there. It had been rendered to open on the last frame of the film Nightfall replaced on 2026-11-23, so from that day the page dissolved from a rooftop into a machine it had never introduced; it took 13.6 screens to say about 210 words, each shown only in its own window of the scroll. It is whole in `backup/passage-v1/`, with its render scripts and its probe; its words are the ones on the paper.

The scene plays once, muted (it has no sound to offer), and never restarts on its own; Replay plays it again. Its controls stand at the stage's foot on the trailing side, each saying what a press does: *Stop scene* («أوقف المشهد») while it plays or waits to (it starts by itself and runs 11 s: WCAG 2.2, 2.2.2; until the pre-freeze review of 2026-12-01 the control was hidden until the film had ended), a press settling it at once, the focus still on the control (`tools/probe-arrival.py`, `stop`; `docs/deploy.md` §5az); *Replay* («أعد عرض المشهد») once it has played; and *Watch Still · 46 s*. From 2026-12-03 to 2026-12-06 *Turn sound on* / *Turn sound off* stood beside them, for STILL whole; its sound is its room's now, under the browser's own controls (`tools/test-site.py`). Until it plays its own first frame stands (`film/scene-<lang>-<layout>-open.jpg`, preloaded by the page for the window's composition; until 2026-11-25 Nightfall's last, so its ending showed before its opening); a window that turns takes the other composition, a playing scene stopping and a still one standing on its last frame in the new one. Reduced motion, a request to save data, or a connection the browser calls 2G or estimates under 1 Mbit/s (these three fetch no film and no worker either, under 1 MB, against STILL whole's 7 until 2026-12-06; never "3g" by itself, which Chrome reports on a loopback server and at 50 kbit/s alike: §5ag, §5ai), a refused or failed play, a film not started within `GUARD` (6 s), or one that falls `STALL` (2 s) behind real time while the page is visible (short pauses count together) shows the final composition (`still()`); a film stopped short of its end drops its source once that final frame has decoded (until then the frame it stopped on holds), so its poster stands, nothing more downloads, and a late download cannot pull the visitor
back; Replay says *Play scene* («شغّل المشهد») until the scene has played on the page (2026-11-28; *Play the film* until 2026-12-06). The final composition is the scene's last frame, the instrument at rest and lit, not the mark (the review: the mark there gave the largest picture on the page to a second logo). It plays on while any of it shows under the header; a visitor who has scrolled past it is done with it (`IntersectionObserver`). A page that opens past the film (an anchor, a restored scroll, a return through the history even to the top: without its back-forward cache Chrome replayed the film to a visitor
back from the contact page until 2026-10-21) never plays it. A page opened where it does not show (a link opened in a background tab) waits on the frame it opens on and plays when it is first shown: Chrome starts no film without sound in a hidden tab, and until 2026-12-06 such a page stood still, on *Play scene*, before anyone had seen it. A window turned since the scene stopped plays its own composition (until that day a stop still waiting for its frame held the other one). Where scripting is off the stylesheet shows its last frame. The English social card (`assets/og/og-card.jpg`) is the identity kit's Open Graph image since 2026-11-23, copied byte for byte: the mark as STANDARD No. 001, a rendering of a design, with the kit's line *Every claim carries its check.* (IMG-031; the Nightfall card it replaced is `backup/nightfall-card-v1/`); CytherCAD's rooms preview with their language's card since 2026-11-25 (until then a still of the passage); the Arabic card (`assets/og/og-card-ar.jpg`, IMG-032) is that composition since 2026-11-24, rendered here (`tools/render-og-film.py ar`) on the kit's rendering of the part with nothing drawn on it (`tools/og-plate-standard-001.jpg`): the name, and the line handed over that day for the kit's, *مع كلّ ادّعاء طريقة للتحقّق منه.*, without the kit's descriptor, which has no Arabic wording (until then the film's last frame with its statement, `backup/nightfall-card-v1/`; the orbit plate before that is `backup/og-card-v1/`, its own PNG of 612 KB `backup/og-card-v2/`). **When nothing is changing, nothing
runs:** once the film has ended, or been scrolled past, the page requests no frame, plays nothing and fires no timer (CY-TEMP-001). Reading ink holds ≥ 4.5:1 at glyph support (CY-SEM-003): since 2026-12-06 the statement and the scene's controls stand on the scene's paper, where its shadow has faded, and since 2026-12-07 the invitation on its last frame (the principle did from 2026-12-06), and `tools/probe-ink.py` reads them over the seconds where the shadows move and in the hold (from 2026-12-03 nothing was read over the film, and over Nightfall it held by localized darkening only, along the film's lower edge, behind Replay and behind the statement). The statement is the page's `h1`, shown by its markup whatever the film or a script does; a screen-reader-only paragraph (`.sr`) is the film's text alternative.

**The mark is the CytherAI mark** (adopted 2026-11-21 from the owner's sheet *A mark that counts itself*, kept outside
the repository in `~/Desktop/cyther-studies/sheet.html`): a C of eight positions round a ring, from the top anticlockwise,
each 0 to 7 units thick, filled with the one sequence of the 8⁸ = 16,777,216 in which position n is as thick as the number
of positions n thick, 4 2 1 0 1 0 0 0 (its 840 orders hold one true one). `tools/render-mark.py` finds it by enumeration,
draws it (outer radius 46 of 100, 6.5 a unit, every end cut along a ray from the centre), stops unless that is the sheet's
drawing to the byte, and writes the logo (`assets/logo/cytherai.svg`: the mark beside the name, whose letters are the sheet's
drawing carried verbatim, the mark twice the capitals' height), `icon.svg`, `favicon.ico` and the app icons: since 2026-11-23 the identity kit's, the mark in Ink on Paper at 0.80 of the square (0.86 under 64 px), `icon.svg` the mark alone and byte-identical to the kit's `favicon.svg` (until then the sheet's, on a rounded Night square: `backup/mark-night-icons-v1/`). Every page's
header shows the logo as one image in the home link (`<img class="logo">`, 28 px high, 25 under 620 px; its URL names its
bytes, `generate-integrity.sh`): since 2026-12-01 the sheet's own, `assets/logo/cytherai.svg`, light on the header's smoked glass (from 2026-11-23 to that day `assets/logo/cytherai-ink.svg`, the same drawing in the identity kit's
Ink `#16161a`, on a header of paper; it stays in the tree, not served, for the Arabic card, which shows it at its name alone, the part beside it being the mark). A logo is its file, never another recoloured by a filter (the study the glass came from did that, and got a grey that is neither ink: `tools/test-site.py`). The logo is only
ever Ink `#f0ece2` on Night `#09090b` (the sheet's) or the kit's Ink on its Paper; amber and red are states, never its colour. Never redraw it: `tools/test-site.py`
holds the logo, the icon and the favicon to what the generator writes and every header and card to the logo file. No
trademark search or registration has been made (the owner, 2026-11-21: registration when it is needed). The retired marks
are `backup/seal-v1/` (the Cyther Seal, 2026-10-13 to 2026-11-21, with its generator, icons and cards),
`backup/icon-v1/` (the orbit filament) and `backup/og-card-v1/` (the orbit plate).

**`index.html`** — a CSP with no inline script or style; type from `adii/fonts/` (shared,
precached); `css/film.css` and one script with SRI, `js/film.js` (`defer`).
`js/film.js` reads no module and publishes nothing: the film, the still state and `sw.js` registration once the film is still (its install would take the
link from the film on a first visit; it lets a waiting worker in with `take-over`); its DOM wiring sits behind `typeof document`, so it loads under jsc. The media
live in `film/`: the scene in four compositions, each with its first frame and its last (the last precached), STILL whole with its first frame (its room's);
`tools/test-site.py` holds every file the page names to `deploy.paths`, and back.
`js/manifest.js` (`CytherManifest`: `project` and the record, for the projector, the verifiers and
the derived assets) and `js/instrument.js` (`CytherInstrument`: `biEngine`, `audit` and `judge`, for
the verifiers) are loaded by no page and not published; they stay at their paths because the
corpus binds them (`record_hash`, `kernel_hash`), and `tools/test-api.py` holds their surface.

**Arabic** (`ar/`, 2026-10-14): `ar/index.html` is the front door in Arabic and `ar/contact.html` the contact page;
each system's evidence has an Arabic room (2026-10-21): `ar/adii.html` and `ar/cythercad.html` introduce ADII's run and
CytherCAD's record, which stay in their original English, and `ar/awc-os.html` carries AWC-OS's own Arabic film and text;
the security policy stays English and the Arabic pages mark their links to it (بالإنجليزية); the brief has an Arabic overview since 2026-12-03, `ar/brief.html` (the review of 2026-12-02: every Arabic header sent «ما نبنيه (EN)» to the English brief, whose language switch led to the Arabic front door), where each Arabic header's «ما نبنيه», each Arabic footer's «الموجز» and the Arabic About page's button now go and the English brief's language switch comes: the English brief's contents in Arabic (*أنظمة CytherAI*, *أعمال المؤسس المنشورة*, *مشاريع الفرق*), each system with an Arabic room in the Arabic front door's own words and its route (`tools/test-site.py` holds them equal; with its status too until 2026-12-03), SijilOS as the English brief tells it and the founder's work drafted from the English brief, and «الموجز الكامل بالإنجليزية» to the full brief; no other Arabic page links the English brief; the privacy policy and the terms have Arabic versions, `ar/privacy.html` and `ar/terms.html` (2026-11-06, drafted from the English and not yet reviewed by a lawyer; neither says which governs, the owner's decision), held by `tools/test-site.py` to the English's blocks, numbers, addresses and named providers. Each Arabic page is `lang="ar" dir="rtl"`; each pair declares
both languages (`hreflang`) and links the other visibly. `tools/test-site.py` requires the Arabic front door to carry
exactly the English one's film, sections, routes and projected figures. The styles are logical (`inset-inline`), so one stylesheet mirrors; Arabic is never letter-spaced
or upper-cased (spacing breaks the joins), gets taller lines, and keeps a Latin name whole and in its own order
(`[lang=en]`, isolated). Its type is IBM Plex Sans Arabic 300/400 (`fonts/`, OFL, shipped unmodified: the licence
reserves the name "Plex", so it is not subset). The lockup stays left to right. The Arabic card is `assets/og/og-card-ar.jpg` (`tools/render-og-film.py ar`). The copy was drafted in Modern Standard Arabic and
published for the owner to refine. A claim is no stronger in Arabic than in English: CytherCAD *restricts* invalid geometry («يحدّ من») on the Arabic front door and About page as in its Arabic room, where until the pre-freeze review of 2026-12-01 the two said «يمنع», prevents (`tools/test-site.py`).

**One lit environment** (2026-10-20, the owner's decision): the front door is the same whatever the device's theme. Since 2026-11-23 (the owner: *Nightfall is the main* and the new identity *merged* round it, so the site reads as enterprise-grade, *not like a dark fully looking like startup*) that environment was the dark film and the identity kit's paper, and since 2026-12-03 it is that paper alone, round STILL, a film in the paper's own light: Paper `#f4f1ea` in Ink `#16161a` (`~/Desktop/cyther-studies/cyther-rod/cytherai/identity`, outside the repository; mock-ups A, B and C and a liquid-glass header were shown, B with the plain paper header chosen: `docs/deploy.md` §5ap): its footer from that day (and its header, until that became glass on 2026-12-01: below), the four systems under the film (everything under it from 2026-11-25 to 2026-12-01, when the principle and the invitation went back to the film's night), the rooms whole (Both looked flat's header and footer stayed dark for its own film until it retired on 2026-12-03). Until 2026-11-23 the front door was dark throughout. Light
mode (2026-10-14: `js/theme.js`, the header's switch `#theme`, light tokens for the sections below the film) retired to
`backup/theme-switch-v1/` on 2026-10-20, when the switch changed only the footer,
a promise of an alternate view the page did not keep. Every page starts at one edge, the header's, 5vw in (`css/room.css` `main`; the rooms were centred, 130 px in from their own header at 1440, until 2026-11-25), and a link in running text is told by a line of 3:1. On paper (a browser's print, its Save as PDF) a page is its words and its pictures, in the page's order: no header, *Skip to content*, film or scene control, a button its outline, a system's picture on the dark ground it was made on (2026-12-06, one `@media print` block in each stylesheet; until then the bar and *Skip to content* printed over the words on every sheet and a button's words were paper on white). The header (`.bar`) is one bar of smoked glass on every page since 2026-12-01 (the owner, on the reviewer's study of that day, asked where it should go: *Every page*; `docs/deploy.md` §5ay): floating 16 px clear of the window's top and at most 880 px wide (8 px and nearly edge to edge on a phone), so a film fills the first screen round it, and a dark capsule over a room's paper. This reverses, on purpose, the plain paper header chosen over glass on 2026-11-23 and the audit's rule of 2026-11-06 that nothing passing under the header shows through it (it had shown by 40 levels of 255; `tools/probe-arrival.py` held it to 1): what passes under the glass shows, blurred, and beside it plainly. What the bar keeps is its words: its body alone holds its links at 4.5:1 over white, the brightest thing that can pass under it (6.33:1; *Talk to us* 5.26:1), with nothing counted from the blur, and it casts no shadow, which took the paper's words under its edge from 4.99:1 to 4.65 on the study (`tools/test-site.py`, which also holds the rooms' bar to the films' declaration for declaration). It stays in view and scrolls away only in a window at most 480 px tall: the brand going home, *What we build* (the brief), *About*, *Talk to us*, the language. It is every page's one header since 2026-11-07 (the owner, after comparing the site with Anthropic's, OpenAI's and Apple's: the brief and About were found in the footers alone), in view on every page (fixed over the films, sticky in the rooms), its links in a second row where they do not fit beside the brand, as on a phone (taken by width where the identity's type needs it, up to 407 px in English and 396 in Arabic, so a first paint in the narrower fallback face takes the same rows: until 2026-11-28 the row came when the face arrived and moved the page 35 px). An address that names a section never leaves the words before it cut round the floating bar: in a wide window the principle stops 14 px down, the film's note off the window and its label under the bar, and a system's row 44 px down, the foot of the row before it (84 until 2026-12-07); on a phone the principle stops 24 px down, the film and its row off the window and its label clear of the bar's two rows (until 2026-12-03 52 px down, Nightfall's note wholly behind the bar: STILL's row takes two lines there in English, and its title stood cut above the bar); in one column (760 px and under) a system's row and the invitation stop 64 px down, their edge behind the bar and the row before (its foot 64 px there) just out of the window (`tools/probe-arrival.py`, `layout`: on the first build of the bar a phone kept a cut line of the row before in the 8 px above it). Each bar also reaches the window's top edge by a part of itself that paints nothing (`::before`): iOS draws a page on under the status bar unless a fixed or sticky element it can hit stands at that edge, and the first build left *Play the film* over an iPhone's Wi-Fi and battery marks at the principle's address; the status area takes the body's colour, paper, and neither the root's background nor the theme colour changes it (`tools/probe-ios.py`, `status`; `tools/test-site.py`; `docs/deploy.md` §5ay). Buttons on paper are square, in ink (on Nightfall's ground, 2026-12-01 to 2026-12-03, the front door's was of the bar's family, ivory and rounded). *Explore our work* is the opening's own link; `tools/test-site.py` holds the destinations, `tools/probe-arrival.py` (`nav`) that a pointer reaches them on every page. Before the bar, every page's first stop is *Skip to content* («انتقل إلى المحتوى»; the review of 2026-12-02 counted five stops in the header before what a page is for): off the window until it has the focus, then over everything at the top in the header's colours, one rule in both sheets; it gives the focus to the page's `main` (`id="main" tabindex="-1"`, which draws no ring: it is not a control) (`tools/test-site.py`), at its top and as it scrolls. The rooms share its paper (`css/room.css`). `tools/test-site.py` holds the front door
to one environment (no switch, no theme on the root, no colour-scheme query in `css/film.css`; one set of inks, the rooms', named once) and
every ink to 4.5:1 on the paper.

**The rooms** (2026-10-21, the owner's direction: finish the visitor's journey after the film, one route first,
homepage → ADII evidence → contact → return, in both languages; then AWC-OS and CytherCAD): the pages a visitor reaches
from the front door are rooms of it, `css/room.css` — quieter, with its type, logo, header and footer, no motion,
and on the identity's paper, in ink, in either device theme (2026-11-23; until then dark, the film's world, an art-direction
choice the owner had kept in review on 2026-10-21); the quiet layout and the stillness give the change of pace. `adii/` opens on its arrival: what
the recorded run is, whose work it is (*Built by Group 05* and its four names, under the headline: the company's identity
never hides the team's authorship), what decision it shows (from the run's own text) and what it does not claim, beside
the run itself (on a phone: the headline, the byline, the limit, the run, then what it shows); the paper follows (*Permission Is Not Justification*, in the owner's words of 2026-11-06, every figure checked against it, with what the numbers are beneath: its repository is `AethersDev/adii_team`, and until that day the site said no results were published, false since 2026-10-02: `docs/deploy.md` §5ai), then what ADII is, in its repository's own words (a complete, locally running reference implementation, not deployed into a production customer environment; never *from CytherAI*: the copyright is the four authors'), then the run as text and the
team, verbatim (their CVs withdrawn by the owner, 2026-10-30). `ar/adii.html` introduces it in Arabic, with the paper and what ADII is, the team's names in Latin, with the run (its
interface in English) and a marked link to the English text. The contact pages continue *Tell us what must never
happen.* with three plain questions (*What system are you working on?* · *What would you want AI to do?* · *What must
never happen?*), composed into one readable email draft for the visitor's own email app: the button says *Open email
draft*, never *Send*, with *Your email app will open with these answers. Review the draft and send it there.* beside it,
and if no app opens, *Copy the message* copies the draft whole, the address beside it, or a link carries the draft to Gmail, Outlook.com or Outlook for work or school, the visitor's to follow (until 2026-11-08 one Outlook link went to the work and school host alone; no link is documented by its service, and only the owner can check one signed in: `docs/deploy.md` §5f, §5am; a draft too long for Gmail, which refused 9,800 characters, drops them). A press with nothing answered opens nothing and asks again; any other says what should be happening, since where no app answers `mailto:` nothing else shows (the audit of 2026-11-05). The answers stay in the browser until the draft opens; the page sends and stores nothing and never says a message was sent, and `pages/privacy.html` describes exactly that, with the host's own logs (GitHub Pages logs every visitor's IP address) as a separate matter
(`mailto:` by design; without the script its button posts the answers to `mailto:`, the target its own `formaction`: on the form, every load over HTTPS logged Mixed Content; the page's own links, the header's *Talk to us* and the footer's *Contact*, take the visitor to the first question rather than reloading the page and its answers away, 2026-11-28). Each contact page keeps its one inline
script, admitted by its `sha256-` in the page's CSP, never `'unsafe-inline'` (edit the script and the hash must follow).
`awc-os/` (2026-10-21, at the owner's direction: *the other two destinations have not received this treatment*) opens
on *Not every answer was allowed.*, who built it (*Developed by Al-Baseera*, presented at the AMAD 2026 FinTech
Hackathon, as its film's closing card says), what the demonstration shows (the engine runs a program, refuses it with a
Sharia-compliant alternative, or blocks it; the measured failure kept), and its limit (a hackathon demonstration; until 2026-12-03 also an
evaluation machine and no deployment claimed), beside its English film; how it decides, its paths, the film as text and its
source follow, verbatim from the evaluation gateway it replaced (`backup/before-rooms/awc-os/`, whose language toggle
retired with it). Its posters are the films' frame of the engine's trace marked EXECUTED, not the refusal, whose card
names an Alinma product (IMG-015). `cythercad/` opens on CytherAI's own test (*In CytherAI's own test of April 2026, 1 of 384 parts was
invalid.*, projected) and its conditions (the 192 descriptions CytherAI chose from the Text2CAD dataset, one part from each
of CytherCAD's two ways of reading each; a valid part builds and passes the kernel's check, which is not to be the part
described; the check tightened in May 2026 and the test not run since; figures published for other systems on the dataset
are another test and not compared), beside the record; the record follows as the brief states it. The routes: *See what this is based on →* lands on ADII's arrival, *See the demonstration →* on
AWC-OS's, *Read the validation record →* on CytherCAD's, each Arabic route on its Arabic room, and *Talk to us →* on the
contact page. An evidence room's way back, *← Our work* (*← The four systems* until 2026-12-03, when SijilOS took a row; every link to the front door's rows, from the rooms and the 404 (and Both looked flat, until it retired), says what the front door calls them, `tools/test-site.py`), returns to the system that led to it (`#adii`, `#awc-os`, `#cythercad`, `#hidaa`); the contact room, reached from many places, is left by the browser's own Back or the one header (until 2026-11-07 its
header's way back returned through the history, `navigation.canGoBack`, or to `#principle`). `tools/test-site.py` holds each room to its stylesheet, its home lockup and its footer, the room's
paper and ink to the identity kit's and to the front door's footer (every ink ≥ 4.5:1 on the ground and on the lifted ground, a field's edge ≥ 3:1), and each
evidence room's way back to the system whose route leads to it. The contact pages say what is wrong at the first question, where the focus goes, tied to its field (2026-11-25: until then under the button, out of view once the focus had moved), and offer the other ways to send a draft as a row of links under the button. Each player's caption carries its text a press away (2026-12-02, the review of that day: HIDĀ's text began more than 4,200 px below its player on a phone): *Read the run ↓* on ADII, *Read the film as text ↓* on AWC-OS and HIDĀ, «اقرأ الفيلم نصًّا ↓» on their Arabic rooms and «اقرأ نصّ التشغيل بالإنجليزية ←» on Arabic ADII, to the English room's text (it had stood under the arrival as «التشغيل نصًّا، والفريق (بالإنجليزية)»). Where the text is in a disclosure its address, `#text`, names the text's first paragraph inside it, not the `details`: Chrome and WebKit open a closed `details` for a fragment inside its content and not for the `details` itself, so until then the Arabic link landed on a closed summary (`tools/test-site.py`; `tools/probe-arrival.py`, `texts`). STILL's room (`pages/still.html`, `ar/still.html`, 2026-12-06) is the film whole, with its sound, under the browser's own controls, reached by *Watch Still · 46 s*: its caption holds the file's own length, as HIDĀ's does, and its text the whole film's, the one the front door carried for it from 2026-12-03 as the owner refined it in Arabic that day (a heading that says one disc never settles, an example of the rule) (`tools/test-site.py`); its way back is *← Home*. The pages they replaced are `backup/before-rooms/` and
`backup/cold-paper-v1/`.

**The brief, the legal pages and the 404** are rooms too since 2026-10-21 (the owner: *do the brief, the legal pages
and the 404, then one review of titles and link previews*). The cold-paper design they shared (`css/cytherai.css`, its
bar of links, *LEGAL* stamps, the document register's *DOC-2026-002*, section stamps and exhibit labels, the brief's
illustrative figures and the 404's empty plate) retired whole to `backup/cold-paper-v1/` with their generators. The
legal pages kept their text word for word then (since changed: the privacy policy for the contact page's webmail links, and the terms' section 4 on 2026-11-06, since a notice on a public website is no confidentiality agreement); the front doors now lead with CytherCAD, SijilOS and HIDĀ, followed by the ADII and AWC-OS team projects. On 2026-12-03 the owner confirmed that SijilOS is an Arabic-first offline iPad POS operating in multiple Saudi restaurants and coffee shops for nearly two years. Payments, cash reconciliation, kitchen operations, resilient printing and Phase 1 QR generation are deployed. The records on the owner's Mac show none of that (the code there first written on 2026-02-26, its audit tracker of March 2026 *before pilot deployment*, the bank decks of April 2026 a 90-day pilot; on them *2 production environments* was withdrawn on 2026-10-21, `docs/deploy.md` §5ad); asked, the owner answered that an earlier version ran (§5be). No count of its tests is printed: the build of that day said 292, with no source named, and the code here holds 132 (`tools/test-site.py`). The same day the owner took every status sentence off the site, on the front doors, at the head of the rooms' limits, in the brief's Status rows and on the About pages (one sentence a system since 2026-11-06, held equal by `tools/test-site.py`), with ADII's *What this is, precisely* in its README's words, MenuMind's *not medical allergy safety* and the Barker papers' *neither closes the conjecture*: *didn't we agreed to stopbtreating the website as it has to pass a research audit rather than competing with the best tech ai companies websites.* Structured merchant events, historical replay, anomaly detection and invoice hash chaining are in development. The English and Arabic product briefs distinguish the two. Product pages describe what people can do. Benchmark definitions and technical detail belong beside the results they explain.
The 404, served at any depth (every URL absolute), says
in English and Arabic that nothing is published at the address. Each opens with the one header (2026-11-07), where until then it headed back with *← The three systems* to
`#principle`, and every page's footer names the About page, the brief, the contact page, security, privacy and terms, marking the one it is (About, `pages/about.html` and `ar/about.html`: since 2026-11-07, at the owner's direction, what CytherAI is first, in sentences the site already states, then a Team section with the founder's name, role, LinkedIn and GitHub; no photo of a person, stage, registration or careers; since 2026-12-01 beside its words the identity kit's rendering of the mark as a part, STANDARD No. 001 on its drawing, `assets/identity/standard-001.jpg`, the kit's bytes, captioned as a design study: the owner, *a natural home* for the kit). One review of titles and link previews followed: every title is *… — CytherAI*, the front
doors' *CytherAI — * and their own statement (until 2026-10-21 the film study's working name, *Everything changes. One
thing holds.*, which the page never said); every shareable page previews with the site's name, its title, a
description, its own URL and language, the large card, and an image whose declared size and type are its real ones
(`tools/test-site.py` reads them from the file), and names that URL as its canonical one. Search visibility is a decision:
`robots.txt` admits every crawler and names `sitemap.xml`, which lists every page by its canonical URL except the 404 and
a page that asks not to be indexed (AWC-OS's rooms keep the `noindex` of the evaluation gateway they replaced, pending the
owner's decision); `tools/test-site.py` holds the two to each other. Every page's CSP is least
privilege: `script-src` exactly what the page runs, nothing fetched from another origin (no page connects anywhere, `connect-src 'none'` on every page; until 2026-12-03 Both looked flat's two pages
connected to their own sequence, `connect-src 'self'` and `media-src blob:`), and everything a page or stylesheet fetches a shipped file (`tools/test-site.py` resolves references against `deploy.paths`, not the tree).
`pages/privacy.html` and `ar/privacy.html` must name exactly what the site stores (today only the worker's cache; the light-mode choice the front door remembered until 2026-10-20 is no longer read); `tools/test-site.py` holds them to the served scripts.

**Both looked flat, retired** (2026-12-03, at the owner's direction: *it was made with an earlier identity*): the demonstration in light served at `/flat/` and `/ar/flat.html` from 2026-10-25, two lapped blocks under an optical flat whose fringes `tools/render-flat.py` computed for the film and the browser computed for the instrument, is whole in `backup/both-looked-flat-v1/` with its renderer, encoder, probes and README; its laws are `tools/test-site.py` at commit `c3cbb72`, and its receipts in `docs/asset-promotion-log.md` stand, their outputs moved with the bytes. The front doors' invitation ended on its route and now ends on its ways to talk.

**The experiment, retired** (2026-10-16, at the owner's direction): THE EXCEPTION, two decisions
that look right, was published at `/exception/` on 2026-10-04 and linked from no page after
2026-10-12. *Draw* released a drawing to the real boundary engine (`CytherInstrument.judge`):
refused at operation 6 (CROSSES), then a valid alternative admitted by the kernel
(`PRG-9FD9BC52`); *Correct* was an illustration of ADII with constructed figures, which the page
said. It is preserved whole in `backup/exception-v1/` (the page, the two modules as it loaded
them, its fonts), which opens from the repository root; `/exception/` now answers 404.

**HIDĀ** (`hidaa/`, `ar/hidaa.html`; 2026-11-30, for its launch, from the owner's table, infrastructure card and caption of that day, word for word): the fourth system, CytherAI's own. Since 2026-12-06 (the owner's direction of that day; the page as HIDĀ's own session delivered it in `~/Desktop/project/HIDAA-film-kit/out/site-measured/`, its figures and its Arabic theirs and the owner's, not re-checked here; two rules were added to its stylesheet rules on the site's probes: a figure's link to its evidence is underlined, and an Arabic figure is not letter-spaced, `tools/probe-arrival.py`, `lines` and `arabic`) the room is titled for the product, opens on *Local intelligence. Independent execution authority.* and stands in five parts: what was measured (`#measured`, seven figures, laid out by `.measured` in `css/room.css`), computational independence (`#stack`), competitive performance (`#launch-results`, `#platforms`), independent execution authority (`#table`, then `#execution`, the gate under 86,989 operations) and original research (`#research`), the film as text last. Until then its room opened on the caption's sentence (*We took a local language model from 22/51 to 38/51 on authorized task completion without changing a single weight.*), what HIDĀ is in its own README's words, and its conditions (a local research application with a simulated bank; 51 typed scenarios with scripted approvals, not speech, people or real money; standalone and HIDĀ as two complete application workflows; the cloud models through their makers' APIs; no other voice product tested or compared), beside the launch film (`hidaa/media/hidaa-film.mp4`: 60 s, 4:5, since 2026-12-04 the film kit's final master `out/hidaa_receipt.final.mp4` at 720 by 900, delivered with its text in `out/release/site/` and checked against `out/release/SHA256SUMS`; the 47.7 s launch cut before it is `backup/hidaa-launch-film-v1/`; its caption holding the file's own length (`tools/test-site.py`); the kit, with the `FACTS.md` every figure comes from, is `~/Desktop/project/HIDAA-film-kit`, outside this repository). The table follows as text, then the local stack's four figures and the film as text; the Arabic room says the same, with the table as the owner's card states it. Since the pre-freeze review of 2026-12-01 its typed-transactions row names its measure as HIDĀ's scorer defines it (*Transfers paid that the scenario did not want*, `wrong` in `hidaa/scripts/reason_bench.py`; until then *Wrong payments*, in Arabic payments not asked for), the paragraph under that table is the figure's own (the repeat the measure leaves out, 300 SAR paid twice in the November run, its later correction, and what the 51 are; since 2026-12-19 the figures are HIDĀ's release's, 40 of 51 inside HIDĀ against 22 standalone, its run paying none twice, from its session's `site_update.py`, with the six-model table and the speech figures kept as November's and dated: `docs/deploy.md` §5bj), and wherever a page says what HIDĀ checks it says *the transcript of the user’s own words*, as the brief did and its README does (`tools/test-site.py`). Its figures are literals, as ADII's are: HIDĀ's benchmark and code are not published, and `js/manifest.js` stays CytherCAD's record. A portrait film takes `.tall` (`css/room.css`), whole in the window. HIDĀ's name needs Ā, which the three Latin subsets lack (the serif set it as A and a loose macron): the same faces' Latin Extended subsets (`adii/fonts/*-ext.woff2`, the same source and versions) are declared after them with their `unicode-range`, so only a page that sets such a letter fetches one. The front doors carry its row (*Hear the intent. Verify the action.* · «يفهم ما يُقال، ويتحقق قبل أن يفعل.», its README's two lines), the brief its section after SijilOS, the About pages one sentence; its status was one sentence everywhere, as the others' were, until 2026-12-03. The Arabic copy was drafted for the owner to refine.

**Every colour counts** (`every-colour-counts/`, `ar/every-colour-counts.html`; 2026-12-26, the owner, on this session's review of the study: *fix all of them and i think it should be included to this repo rather than staying there*): a piece grown from the mark, and a page of the site, not a room. The mark is one of 8⁸ = 16,777,216 rings, and that is also the number of colours from #000000 to #FFFFFF: a colour's eight bit-planes are eight digits from 0 to 7 (red 4, green 2, blue 1), so the mark's rule, a number that counts its own digits, can be asked of every colour. One grain divides until every colour is there; colours with the same answer stand together, 6,435 flowers, the largest of 40,320; they count eight times and three colours are left, two changing places for ever (#804044, #8000D8; 14,660,416 colours end there) and one at rest, #804028, the only colour that describes itself (2,116,800), whose grains draw the mark. Then the visitor presses any grain or types any colour, hears it as eight notes and follows it to its end. It came from `~/Desktop/cyther-studies/every-colour-counts`, another session's work, which stays there as it was. `gl.js` is the rule and the WebGL 2 renderer (no particle data: a grain's colour, flower and place are worked out in the vertex shader from its number; all 16,777,216 are drawn once the picture stands, as many as the device keeps up with while it moves), `main.js` the direction, `words.js` its words in both languages, `sound.js` its sound, `layout.js` where the flowers stand, written by `tools/render-colours-layout.py` (numpy, so outside `./verify.sh`: `uv run --no-project --with numpy tools/render-colours-layout.py`, the same bytes each time). It draws with `css/room.css` and its own sheet: on the identity's paper (the picture's ground is that paper; the study's was a neutral grey, in Host Grotesk), in the site's type, under the one header, its buttons square and in ink. The picture fills the window and nothing scrolls, so the footer every page ends with stands at the end of *How it works*. Its laws: the ring it draws for 4 2 1 0 1 0 0 0 is the mark, `ringPath` giving `icon.svg`'s path character for character and the grains' ring and the digits round it centred as the mark's places are (the study began each place where the mark centres it, 22.5° round); every figure it shows is worked out from the rule (`FIG` in `main.js`) and none is typed; it makes no sound until *Turn sound on* or *Hear it* is pressed (the study turned sound on at the story's first press, under a button that said *Unmute*); when nothing is changing it asks for no frame and fires no timer, CY-TEMP-001's rule kept by a page that obligation does not name (the study asked for a frame at every refresh); a colour that stands in one of the three hearts, the mark's own among 1,456, is met with its plant's stems fallen away (the study's camera stood among them, and the picture was near black); it writes no style attribute, which the page's policy would refuse without a word, stores nothing, asks nothing of any origin and publishes nothing a probe could hold. `tools/test-site.py` holds the page's shape and those of its laws a file can show, `tools/test-colours.js` its figures, its ring and its two languages, `tools/probe-colours.py` what only a browser shows. The Arabic was drafted for the owner to refine; it reads right to left, the story on the trailing side mirrored and the camera's room with it, a colour's digits and code still left to right. No page links it yet: where it is entered from is the owner's to say. Not observed: a real phone, desktop Safari, Firefox.

**Project pages** (`adii/`, `awc-os/`, `cythercad/`, `hidaa/`) ship only their reviewed publication set, pinned in
`REVIEWED_PUBLICATION` (`tools/test-site.py`): a new file is served once it is reviewed and
named there (Every colour counts' directory is held the same way). `adii/` keeps every URL its first publication served but the team's CVs, withdrawn by the owner on 2026-10-30 and
required to 404 (`tools/probe-origin.py`); the first three are rooms since 2026-10-21, HIDĀ's since 2026-11-30;
`awc-os/live/` redirects to an ephemeral tunnel and never ships. The Alinma plan was cancelled (2026-10-19):
AWC-OS's films have their closing production line masked and its competition deck is withdrawn (the originals:
`backup/awc-os-v1/`); state no Alinma deployment or pilot. They are stamped like
every page; `sw.js` sends media, documents and range requests to the network uncached, and
every page to the network first (`adii/`, `awc-os/`, `cythercad/` and the Arabic evidence rooms with no copy of their own for when it fails).

**Infra:** `sw.js` (a page from the network, past the HTTP cache, and from the cache only when the network fails, so a returning visitor reads what is
published: until 2026-11-06 pages were cache-first, and the first load after a publish was the last build, as was every reload until a front door's film
ended or every tab of the site closed, `docs/deploy.md` §5aj; everything else cache-first, each `?v=` file named by its bytes; install fetches past the HTTP cache and commits one build
or nothing, each page by its stamp and each `?v=` file by its digest, as the fetch handler does before it keeps anything, since Pages' CDN answers any `?v=` from its one copy of the path and old bytes kept under a new name failed every load until the next publish; `CACHE` carries the build hash stamped by `generate-integrity.sh`; a new build's
worker **waits**, which holds back only a visitor's offline copy, and never takes over a page that may still be loading: Safari checks for the
update at the navigation itself, and a worker that skipped waiting answered a returning
reader's previous-build page with this build's modules, which then failed SRI. A page whose
film is still lets the waiting worker in (`take-over`), so the next load is new),
`manifest.webmanifest`, `generate-integrity.sh` (SRI over the requested resources, each URL naming its bytes
(`?v=` the first 12 hex of their SHA-256) in the pages and in the worker's precache alike, so no older build's
worker can answer a newer page from its cache: it did, to the Arabic front door's first visit, and the page lost its
stylesheet to its own integrity check; + build-hash over every `deploy.paths` byte, stamped into every `.html`
`deploy.paths` declares: there is no second page list), `deploy.sh` (allowlist → `dist/`, replacing only what it built there),
`publish.sh` (`dist/` → the `gh-pages` branch GitHub Pages serves at `cytherai.com`;
admitted states only, from a tree with no uncommitted change, and only with a current PASS for the two browser observations judged before publication, which `./verify.sh` does not ask for; it builds in a directory of its own, leases its push to the `gh-pages` it fetched, so two publishers cannot replace each other unseen, and keeps the artifact it replaces as the
branch `rollback/<its build>`, here and at origin, which `./publish.sh --restore <build>` serves again from any checkout (`docs/deploy.md` §7, §5ar); headers contract in `docs/deploy.md` §1, and Pages' limits, accepted by the owner on
2026-10-04 and registered in `vaic/release-dispositions.v0.json`, in §7; HTTPS enforcement is not one of them).

**Retired front doors** live whole in `backup/`, each a verbatim snapshot with every verifier
that established its laws, its own `verify.sh` and a README; the receipts that cite their
files resolve through them. **instrument-v1** (`backup/instrument-v1/`, commit `9d6cbdb`) —
the substrate / disclosure-engine homepage. **drawing-set-v1** (`backup/drawing-set-v1/`,
commit `c921f00`) — the seven-sheet engineering drawing set, FIG. 1, the eleven standing
claims (`6 CL · 5 DS`) and Sheet 7, superseded on 2026-10-04 **as presentation, preserved as
historical record**: its claims stay attributable to it, and nothing of its design (CSS,
components, layout, terminology, badges, seal, sheet numbering) is imported into the front
door. Do not build a `/record` page from it unless asked. **unhappened-v1**
(`backup/unhappened-v1/`, commit `011ffd0`) — THE UNHAPPENED: the pane, the beads, TRACE-1,
the shadows and porcelain, the ten scenes; superseded on 2026-10-12 the same way, as
presentation, preserved as record, nothing of its design carried.

## Register rules (grep-enforced: `tools/test-site.py`, over every served text file)

`var(--brass)`/gold/warm-paper tokens and the document register (any document number, `DOC-2026-001`, and since
2026-10-21 the brief's `DOC-2026-002`) are retired.
Accent `#2036C7` marks state only. BANNED in shipped files: fake meters (`−540 M` style),
`CONDUCT RECEIPT` (the retired ledger was a `READING SELF-REPORT`), `Append-only`,
`1e-12`. A front-door claim ships only as a shipped source states it, with its condition
beside it and a link to that source (`adii/`, `awc-os/`, `cythercad/`, `pages/brief.html`); a claim no
shipped source supports is dropped, not softened, and a shipped source states only what its run's own records show
(CytherCAD's record, corrected 2026-10-21: `docs/deploy.md` §5ad). Figures are projections (`data-m`), never
literals.

## Provenance

- **The repository holds the site, its release tooling and its record, nothing else** (reorganized 2026-10-16): the
  served files at their URL paths, the release scripts, `tools/`, `vaic/`, `docs/`, and `backup/`, where everything
  retired lives; `backup/README.md` indexes it and maps every path that moved. The owner's untracked studies (the
  `cyther-*` folders, `design-ledger/`, `cyther-seal-identity.html` and four prototypes, `unhappened-3/` among them)
  live outside the repository, in `~/Desktop/cyther-studies/`; never move them back in or commit them. One has come in since, at the owner's word and
  rebuilt as a page of the site: Every colour counts (2026-12-26); its study folder stays where it was.
- **`backup/PRODUCTION_PLAN.md`** is the build spec of instrument-v1 (phases P1–P9), superseded
  by the drawing set on 2026-09-16 and kept as its record; the drawing set's design record
  is `backup/drawing-set-demo.html` (the approved demo) and `git show c921f00:CLAUDE.md`.
- **THE EXCEPTION** began as `prototype/exception/` on the `exception` branch and moved to
  `exception/` when it was published (2026-10-04); it retired whole to `backup/exception-v1/` on 2026-10-16.
- **`backup/prototype/`** holds the homepage design studies (`crossing/`, `glass/`, `section/`,
  `research/`) and THE UNHAPPENED's versions: `unhappened/` (v1, TRACE-1 and the carried
  receipt), `unhappened-2/` (v2, only what was admitted casts a
  shadow), `unhappened-4/` (v4, the solid rises from its own shadow — promoted to production
  on 2026-10-04, minus its sound, retired on 2026-10-12) and `compare/` (the side-by-side
  harness). Not served; their links to the live site resolved from `prototype/`, so open them at their last commit
  there to run them.
- **The film** was built as an untracked study (`cyther-film/`, never committed, now in the studies folder) from pasted
  directions on 2026-10-11, revised once on a reviewer's critique (the one refused slab, the
  camera holding at the refusal), then extended into the site with three systems and
  published on 2026-10-12; Nightfall replaced it on 2026-11-23, and STILL replaced Nightfall on 2026-12-03 (`backup/nightfall-v1/`). Its render sources are `backup/passage-v1/tools/`
  (`render-film.py`, and `render-passage.py` for the scene that went on under it until 2026-11-25) and
  `backup/system-sequences-v1/` (Blender 5.1, `blender -b -P <script> -- …`; usage in each header).
- **`main`'s history was rewritten once** (2026-10-13, at the owner's request): the `Co-Authored-By:` lines were
  removed from every commit message on `main` and it was force-pushed; trees, order, authors and dates are unchanged.
  The original history, trailers included, remains on the backup branch `history/before-message-rewrite` (local and
  on `origin`) and on the older development branches, which predate the rewrite. Every old → new hash is in
  `docs/history-rewrite-2026-10-13.md`; admitted records that cite old hashes resolve through it. Commit messages
  carry no attribution trailer.
- **`backup/newC3/`** is the design record (concept prototypes → synthesis rev5 → substrate-demo).
  Do not modify it — supersede, never erase.
- **`backup/`** holds the retired surfaces: `instrument-v1/` (the substrate homepage,
  whole, with its verifiers — see its README), `graphite-v2/` (old engine-backed homepage,
  with the three modules only it loaded), `dossier-v3/` (old shared CSS + the dossier IIFE
  modules), `trajectory-engine/` (the engine's `-v2.js` dev source, its prototypes, the
  v-next design map, and the engine's last source with its browser suite, `engine/` and
  `pages/runner.html`, retired 2026-10-16: no page loads it), `brand-studies/` (the identity
  and dossier drafts of July 2026), `drawing-set-v1/` (the drawing set, whole, with its verifiers — see its
  README), `unhappened-v1/` (THE UNHAPPENED, whole, with its verifiers — see its README),
  `icon-v1/` and `og-card-v1/` (the derived orbit icon family and social plate, with their
  generators, replaced on 2026-10-13 by the Cyther Seal and the film's card),
  `drawing-set-demo.html` (the demo the drawing set was approved from, loading that
  snapshot's modules), `project-pages/` (the ADII and AWC-OS pages as first published,
  before curation), `exception-v1/` (THE EXCEPTION, whole), `adii-sequence-v1/` and `system-sequences-v1/` (the three
  systems' six-second sequences, retired on 2026-10-20 for the passage), `passage-v1/` (the passage, retired on 2026-11-25) and `audit/` (the instrument-v1
  audit record, 00–08, formerly `docs/audit/`).
  Supersede, never erase: retire into `backup/`, do not delete.
