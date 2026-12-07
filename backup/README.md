# backup/ — the record

Everything the site no longer uses lives here, whole: nothing is served, precached or loaded by a served page, and
`deploy.sh` refuses any of it in the artifact. Supersede, never erase: retire into this directory, do not delete.

| Path | What it is |
|---|---|
| `instrument-v1/` | The substrate front door, whole, with the verifiers that established its laws (commit `9d6cbdb`); its own README and `verify.sh` |
| `drawing-set-v1/` | The drawing set, whole (commit `c921f00`); its own README and `verify.sh` |
| `unhappened-v1/` | THE UNHAPPENED, whole (commit `011ffd0`); its own README and `verify.sh` |
| `drawing-set-demo.html` | The demo the drawing set was approved from; it loads `drawing-set-v1/`'s modules |
| `PRODUCTION_PLAN.md` | The build spec of instrument-v1 (phases P1–P9) |
| `newC3/` | The design record before instrument-v1: concept prototypes → synthesis rev5 → substrate-demo, and the epoch-04 preimage |
| `prototype/` | The homepage design studies (`crossing/`, `glass/`, `section/`, `research/`), THE UNHAPPENED v1, v2 and v4, and the comparison harness (`compare/`) |
| `graphite-v2/` | The older engine-backed homepage, with the three modules only it loaded |
| `dossier-v3/` | The old shared subpage CSS and the dossier modules |
| `brand-studies/` | The identity and dossier drafts of July 2026 (commit `517070b`) |
| `icon-v1/`, `og-card-v1/` | The orbit icon family and social plate, with their generators (replaced by the Cyther Seal and the film's card, 2026-10-13) |
| `mark-night-icons-v1/` | The CytherAI mark's first icons (2026-11-21 to 2026-11-23): the mark on a rounded Night square, `icon.svg`, `favicon.ico` and the app icons at the paths they had; replaced by the identity kit's paper icons, which `tools/render-mark.py` now writes |
| `nightfall-card-v1/` | The link-preview cards of 2026-11-23, Nightfall's last frame with the statement, and their compositions `tools/og-card.html` and `tools/og-card-ar.html`; the English replaced the same day by the identity kit's Open Graph image, the Arabic on 2026-11-24 by that card with its line in Arabic |
| `seal-v1/` | The Cyther Seal (2026-10-13 to 2026-11-21), whole: its generator `tools/render-seal.py`, the icons and favicon it wrote, and the four cards that carried its lockup, at the paths they had; replaced by the CytherAI mark (`tools/render-mark.py`); its own README |
| `og-card-v2/` | The film's two cards as PNGs, 612 KB and 607 KB (replaced by the same cards as JPEGs, 2026-11-05) |
| `project-pages/` | The ADII and AWC-OS pages as first published, before curation |
| `awc-os-v1/` | The AWC-OS page, its script, its two films and its competition deck as served until 2026-10-19, when the Alinma plan was cancelled: the films then lost their closing production line and the deck left the site; its own README |
| `adii-sequence-v1/` | ADII's six-second sequence and its poster, served from 2026-10-12 until 2026-10-20, when the passage (`passage-v1/`) took its place; its own README |
| `system-sequences-v1/` | AWC-OS's and CytherCAD's six-second sequences, their posters and their generator (`tools/render-systems.py`), served from 2026-10-12 until 2026-10-20, when the passage's extension took their place; its own README |
| `passage-v1/` | The systems passage under the front door's film (2026-10-20 to 2026-11-25): its clips and stills, the two front doors with their script and stylesheet as it moved, its two render scripts and its probe; its own README |
| `both-looked-flat-v1/` | Both looked flat (`/flat/`, `/ar/flat.html`, 2026-10-25 to 2026-12-03): its pages, script, stylesheet, sequence, stills, plates and cards, its renderer, encoder and probes; its own README |
| `nightfall-v1/` | Nightfall, the front door's film from 2026-11-23 to 2026-12-03: its two masters and four frames, and the two front doors, stylesheet and script as build `D51E73F027D28BE6` served them; its own README |
| `still-reel-v1/` | STILL whole in a 4:5 reel beside the statement, the front door's opening from 2026-12-03 to 2026-12-06: its last frame (the mark), and the two front doors, stylesheet and script as build `0846617CE7689A82` served them; its own README |
| `principle-screen-v1/` | The page under the opening from 2026-12-06 to 2026-12-07, the principle on a screen of its own beside the scene's last frame, a hairline over each row, the invitation beside STILL's cover frame: that frame, and the two front doors and stylesheet as build `363DAC68B321831F` served them; its own README |
| `hidaa-launch-film-v1/` | HIDĀ's launch film (47.7 s) and its poster, shown in its rooms from 2026-11-30 to 2026-12-04, replaced by the film kit's final 60 s master; its own README |
| `theme-switch-v1/` | The front door's light mode: `js/theme.js`, the header's switch and the light tokens, served from 2026-10-14 until 2026-10-20, when the owner retired it; its own README |
| `before-rooms/` | ADII's page, the two contact pages and AWC-OS's evaluation gateway (with its language toggle) as served until 2026-10-21, when they became rooms of the front door (`css/room.css`); its own README |
| `cold-paper-v1/` | The capability brief, the three legal pages, the 404 and their stylesheet `css/cytherai.css` (the cold-paper design and the document register), with the three figures only they showed and their generators, as served until 2026-10-21, when they became rooms of the front door; its own README |
| `exception-v1/` | THE EXCEPTION, published at `/exception/` from 2026-10-04 to 2026-10-16: the page, the two modules as it loaded them (their integrity holds), its fonts with their licence, the icon |
| `audit/` | The instrument-v1 audit record, 00–08 |
| `trajectory-engine/` | The engine's `-v2.js` dev source, its prototypes, the v-next design map, and its last source with the browser suite (`engine/`, `pages/runner.html`) |

The three retired front doors' laws run against their snapshots: `backup/<name>/verify.sh`. The engine's suite runs
in a browser from `trajectory-engine/pages/runner.html`, and THE EXCEPTION from `exception-v1/exception/`, each
served from the repository root.

## Moved here on 2026-10-16

The repository was reorganized so its root holds only the site, its release tooling and its docs. Every move was a
rename, the bytes unchanged (`git log --follow` crosses it). Older records cite the old paths, which were true when
they were written: `docs/deploy.md`, the audit record, the snapshots' READMEs and the evidence ledger. Resolve them
here.

| Was | Now |
|---|---|
| `PRODUCTION_PLAN.md` | `backup/PRODUCTION_PLAN.md` |
| `newC3/` | `backup/newC3/` |
| `prototype/<study>/` | `backup/prototype/<study>/` |
| `engine/` | `backup/trajectory-engine/engine/` |
| `pages/runner.html` | `backup/trajectory-engine/pages/runner.html` |
| `backup/<draft>.html` (seven identity and dossier drafts) | `backup/brand-studies/<draft>.html` |
| `backup/lambda-crown-brand-system 2.html` | `backup/brand-studies/lambda-crown-brand-system-2.html` |
| `docs/audit/` | `backup/audit/` |
| `exception/` (retired, with copies of `js/manifest.js` and `js/instrument.js` as it loaded them) | `backup/exception-v1/exception/` |

The studies reached the live site by relative links from `prototype/` (`../../pages/…`, `../../js/…`); to run one as
it was, check out its last commit before the move. `prototype/compare/v3.html` also loaded the owner's untracked
`prototype/unhappened-3/`, which was never committed; it lives with the owner's other studies, outside the
repository.

## Front door before Nightfall

`front-door-film-v1/` holds the two twelve-second masters, their final-frame posters and the English and Arabic link previews from build `27F82D15E3D706F0`. The systems passage went on using its scene until 2026-11-25 (`passage-v1/`).
