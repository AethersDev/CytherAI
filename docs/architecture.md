# Repository architecture

This guide describes the current tree, the runtime data flow, and the files that
must move together when the site changes. The repository is a zero-dependency
static site: source HTML, CSS, and JavaScript are served directly. There is no
framework, package graph, bundle, or server application.

The homepage is **the film** (since 2026-10-12; since 2026-12-06 STILL's scene, 11 seconds of its second instrument coming to
rest, rendered for the page on its paper in a composition for each language and for wide and upright windows; from 2026-12-03 STILL
whole, 46 seconds with sound, the owner's film of the mark, `backup/still-reel-v1/`, now its room's, `pages/still.html`; Nightfall
from 2026-11-23, `backup/nightfall-v1/`, and a twelve-second film before it, `backup/front-door-film-v1/`), with its statement as
HTML over it, on the identity's paper; then, in the page's own flow (since 2026-11-25), on the same paper, one list: the principle as its
title, the systems, each with its words, one route into its evidence and a frame of that evidence, no line between them, and the
invitation on the scene's last frame (since 2026-12-07; until then the principle had a screen of its own beside that frame and the
invitation stood beside the film's cover frame, `backup/principle-screen-v1/`; from 2026-12-01 to 2026-12-03 the principle and the invitation stood on
Nightfall's night). From 2026-10-20 until then a second scene, the passage, went on under the scroll (`backup/passage-v1/`). Its
predecessors are retired whole, each a verbatim snapshot with every verifier that established its laws and its own
`verify.sh`: **THE UNHAPPENED** to `backup/unhappened-v1/` (commit `011ffd0`; this guide as
it stood for it is `git show 011ffd0:docs/architecture.md`), **the drawing set** to
`backup/drawing-set-v1/` (commit `c921f00`) and **instrument-v1** to `backup/instrument-v1/`
(commit `9d6cbdb`). Each is superseded as presentation and preserved as historical record;
nothing of their design is carried into the front door.

## System map

```mermaid
flowchart TD
  I["index.html — the statement over STILL's scene; the principle, the systems and the invitation on paper"] --> CSS2["css/film.css"]
  I --> F["js/film.js — the scene for the window and the language, the worker"]
  F --> MED["film/ — the scene's four compositions with their first and last frames, STILL whole and its first frame"]
  F --> SW["sw.js registration"]
  RF["STILL: the study, outside the repository"] -.-> MED

  RM["the rooms: adii/, awc-os/, cythercad/, their ar/ counterparts, the contact pages, pages/*.html, 404.html"] --> ROOM["css/room.css"]

  M["js/manifest.js — the record (no page loads it)"] --> B["js/instrument.js — the boundary engine (no page loads it)"]
  B --> TB["tools/test-boundary.js"]

  SRC["Tracked source"] --> SRI["generate-integrity.sh"]
  SRI --> ID["SRI attributes and build hash"]
  ID --> DEP["deploy.sh allowlist (deploy.paths)"]
  DEP --> DIST["dist/ public artifact"]
  DIST --> SW

  M --> PM["tools/project-manifest.py"] --> DM["data-m elements on the brief and CytherCAD's rooms"]
```

The front door loads one stylesheet and one deferred script, both with SRI; `js/film.js` reads no module and publishes
nothing. It is the same whatever the device's theme, the identity's paper and ink throughout since 2026-12-03, round a film in that paper's own light (from 2026-11-23 a dark film at the head of a page on paper: its footer from that day, its header too until that became a bar of smoked glass on every page on 2026-12-01, the systems under the film since 2026-11-25, between the film's night under the principle and at the invitation from 2026-12-01; the rooms are on that paper whole): light mode (`js/theme.js` and the header's switch) retired on
2026-10-20 to `backup/theme-switch-v1/`. No page loads the two record modules (THE EXCEPTION, the
last that did, retired on 2026-10-16 to `backup/exception-v1/`): the projector and the verifiers
run them under jsc, the manifest first. Their public surface is an inventory
(`tools/test-api.py`): every symbol is used by a tool, and a symbol with no caller fails.

| Module | Public API | Loaded by | Responsibility |
|---|---|---|---|
| `js/film.js` | — | `index.html`, `ar/index.html` | The scene (source by language and window, its first frame until it plays, `still()`, `GUARD`, `STALL`, and stopped once out of view), `sw.js` registration and `take-over`; the films and the worker resolve against the site's root, so `ar/` shares them; DOM wiring behind `typeof document` |
| `js/manifest.js` | `CytherManifest` | no page (jsc) | The public manifest: `project` (the `data-m` facts, for the projector), `MANIFEST`, `VALIDATION`, `CANON`, `ADMISSION_NONCE`, `CHECKSUM` for the verifiers and the derived assets (`tools/canon.py`) |
| `js/instrument.js` | `CytherInstrument` | no page (jsc) | The boundary engine: `biEngine`, `audit` and `judge`, for the verifiers. Pure, DOM-free; `tools/test-boundary.js` pins the seed-02 stream |
| `every-colour-counts/words.js`, `layout.js`, `gl.js`, `sound.js`, `main.js` | — (classic scripts sharing one page's global scope; `main.js` publishes nothing) | `every-colour-counts/index.html`, `ar/every-colour-counts.html` | Every colour counts (2026-12-26): its words in both languages; where its 6,435 flowers stand; the rule and the WebGL 2 renderer (`ringPath`, the mark's outline for any eight digits); its sound, silent until asked; the direction, which asks for a frame in one place (`kick`) and for none once the picture stands. `tools/test-colours.js` loads the first three under jsc |

## Directory and ownership map

| Path | Role | Public artifact? | Change rule |
|---|---|---|---|
| `index.html` | The statement over STILL's scene and the scene's two controls; on paper, the principle as the title of the five systems, each with its route and (but SijilOS) a frame of its evidence, and the invitation on the scene's last frame | Yes | Every HTML byte moves the build identity: re-stamp after any edit; it prints the record's one figure and its date, projected, and no other (`tools/test-projection.py`) |
| `ar/index.html`, `ar/contact.html`, `ar/adii.html`, `ar/awc-os.html`, `ar/cythercad.html` | The front door, the contact page and each system's evidence, in Arabic (AWC-OS with its Arabic film and text; ADII's run and CytherCAD's record in their original English) | Yes | Every HTML byte moves the build identity; the Arabic front door keeps the English one's film, sections, routes and figures (`tools/test-site.py`) |
| `fonts/` | IBM Plex Sans Arabic 300 and 400, with its licence | Yes | Shipped unmodified (the licence reserves the name "Plex"); precached |
| `css/film.css`, `js/film.js` | The front door's style and its script | Yes | Hashed (SRI); a change requires `./generate-integrity.sh` and re-stamping; reading ink over the film is a browser observation (CY-SEM-003) |
| `film/` | The scene in four compositions (`scene-<en|ar>-<desktop|phone>.mp4`), each with its first frame (shown until it plays) and its last (shown when it will not, and under the invitation); STILL whole (`still.mp4`, 4:5, with sound) and its first frame, for its room | Yes | The scene is rendered and composed in the owner's study (IMG-035) and STILL encoded from the owner's delivery (IMG-034), both outside the repository (`docs/asset-promotion-log.md`); every file the pages and the script name ships and every shipped file is named (`tools/test-site.py`) |
| `js/manifest.js`, `js/instrument.js` | The record and the boundary engine | No | Loaded by no page; the corpus binds their paths (`record_hash`, `kernel_hash`), so a change re-stamps |
| `css/room.css` | The rooms (2026-10-21): the front door's type, tokens, lockup and footer for the pages a visitor reaches from it | Yes | Hashed (SRI) and precached; its tokens must stay the front door's and its inks hold (`tools/test-site.py`, the rooms law); its rule for *Skip to content*, every page's first stop since 2026-12-02, is `css/film.css`'s to the character (`tools/test-site.py`, `test_a_keyboard_can_pass_the_header`) |
| `contact.html` | The contact room: three plain questions composed into one email draft for the visitor's own email app, the draft copied whole when no app opens or carried to Gmail or Outlook on the web by a link the visitor follows, and a way back through the history, in the page's one inline script | Yes | Preserve the explicit `mailto:`/no-backend semantics unless hosting changes; never claim a message was sent; edit the script and its CSP hash follows |
| `pages/` | Brief, About, STILL's room and legal pages | Yes | Share navigation and CSS; the privacy policy and the terms have Arabic versions in `ar/`, held to them by `tools/test-site.py`, so a change to one is a change to both |
| `assets/` | Promoted deterministic images and icons | Selected files | Record provenance in `docs/asset-promotion-log.md`; add to `deploy.paths`; precache only if offline-critical |
| `tools/` | Generators and zero-dependency test programs | No | Generators must reproduce committed bytes; tests must fail nonzero; a new harness file is added to `IDENTITY_COVERAGE` |
| `vaic/` | The VAIC-0 obligation corpus (`v3`, superseding `v2` and through it `v1` and `v0`, all kept as history), evaluator matrix, evidence ledger, release dispositions | No | Receipts append; admitted receipts are immutable across every lineage (`tools/test-vaic.py`) |
| `docs/` | Deployment contract and release record, asset provenance, architecture, the history rewrite | No | Evidence and operational instructions, never origin content |
| `backup/` | The record: the retired front doors whole with their verifiers, the design studies (`prototype/`, `newC3/`), the trajectory engine and its runner, the build plan of instrument-v1; indexed in `backup/README.md` | No | Historical record only; retire here, never delete, never deploy, never import from |
| `adii/` | ADII project page: the replay, its poster and fonts (shared with the homepage) | The reviewed set | Every URL its first publication served stays served but the team's CVs (withdrawn by the owner, 2026-10-30); a new file ships only once named in `REVIEWED_PUBLICATION` (`tools/test-site.py`) |
| `awc-os/` | AWC-OS's evidence as a room (2026-10-21; the evaluation gateway it replaced is `backup/before-rooms/awc-os/`), its films and their posters | The reviewed set | As `adii/`; `awc-os/live/` redirects to an ephemeral tunnel, is gitignored, and never ships; no deployment is claimed (the Alinma plan, cancelled 2026-10-19) |
| `cythercad/` | CytherCAD's evidence as a room (2026-10-21): its validation record, every figure a projection of `js/manifest.js` | The reviewed set | As `adii/`; the projector writes its figures and `tools/test-projection.py` holds it to print every validation identifier |
| `every-colour-counts/` | Every colour counts (2026-12-26): a piece grown from the mark, every colour as a grain asked the mark's rule; its page, its stylesheet (over `css/room.css`) and five scripts; its Arabic page is `ar/every-colour-counts.html` | The reviewed set | As `adii/`; hashed (SRI), so a change requires `./generate-integrity.sh` and re-stamping; `tools/test-colours.js` and the page's law in `tools/test-site.py` run in `./verify.sh`; after any change run `tools/probe-colours.py`; `layout.js` is written by `tools/render-colours-layout.py` (numpy) |
| `dist/` | Generated allowlisted release artifact | Generated | Rebuilt by `deploy.sh`, which replaces only what it built there (its record is `dist.sha256`, beside it); never hand-edit: an edited one is refused, to be renamed aside |

## Homepage boot and steady state

`js/film.js` runs once the document is parsed.

1. It removes `no-js` once it has run to its end, which is what the probes read (`tools/probe-settle.py`); no rule draws on it
   but the scene's waiting frame, so an engine that throws keeps the frame the scene opens on behind the statement. The statement and its two links need no script: the markup shows them (`.landing.on`) from the first paint, beside the film, the `h1` and its links exposed to everyone from the start (until 2026-11-05 they waited for the film's 10.6th second). The film's text alternative is
   a `.sr` paragraph after the statement. The header's mark is the CytherAI logo, one image of
   `assets/logo/cytherai.svg`, the sheet's own, light on the header's smoked glass since 2026-12-01 (`tools/render-mark.py`; `cytherai-ink.svg`, the identity's ink, was the paper header's and is the Arabic card's, in the tree, not served); `tools/test-site.py` holds every header to it and it to the computed mark.
2. It plays the scene, muted, in the composition the page's language and the window take (`film/scene-<en|ar>-<desktop|phone>.mp4`,
   `(orientation: portrait), (max-height: 300px)` choosing the upright one, as `css/film.css` does; from 2026-12-03 to 2026-12-06
   STILL whole, one master for every window, with *Turn sound on*; until 2026-12-03 Nightfall, by orientation). Reduced motion, and a request to save data or a connection the browser calls 2G or estimates under 1 Mbit/s, skip straight to the still state with *Play scene* and download no film (the latter three no worker either: never "3g" by itself, `docs/deploy.md` §5ag, §5ai); a refused play, a media error, or no
   start within `GUARD` (6 s) does the same. The button says *Play scene* until the scene has played on the page and *Replay*
   after (2026-11-28; until then *Replay* for a film that had never played too; *Play the film* until 2026-12-06). While it plays, or waits to,
   the same button says *Stop scene* and a press settles it at once, the focus still on the button (2026-12-01, the
   pre-freeze review: WCAG 2.2, 2.2.2; until then the button was hidden until the film had ended; `docs/deploy.md` §5az).
3. While the film plays, an 80 ms interval adds up how far it has fallen behind real time since it started, while the page is
   visible (a hidden page's time does not count), so short pauses count together; past `STALL` (2 s) the film gives way to the
   still state at once: once its final frame has decoded it drops its source, so the poster, that frame, stands, and a late
   download cannot restart it. Until then the film's own frame holds: dropped at once, the poster it had, its first frame, stood
   between them on a slow link (2026-11-28).
   Until it plays, the poster is its first frame (until 2026-11-25 its last, so its ending showed before its opening).
4. At the end (`ended`) `still()` stops the interval, holds the last frame and shows Replay. The scene never restarts on its own.
   A window that turns to the other composition stops a playing scene, and a still one stands on its last frame in the new one.
   It plays on while any of it shows under the header; once none does (`IntersectionObserver`) it is done. A page that opens past
   it (an anchor, a restored scroll) never plays it.
5. Once the film is still, the service worker registers from the root and is asked to take
   over; its cache name carries the build hash. Its install fetches the precache past the HTTP
   cache (0.89 MB: 31 files, 889,890 bytes; 0.64 MB until 2026-12-06, when the scene's four last frames took the place of
   the mark's one), which on a first visit would take the link from the film as it starts.

Nothing under the film is moved by a script: the principle, the systems and the invitation are in the page's flow, whole without one.
Where scripting is off the scene's last frame is the stylesheet's (`@media(scripting:none)`), for the window and the language, and the
invitation stands on the same frame whatever runs. At steady state nothing runs: no frame is
requested, no media plays and no timer fires (CY-TEMP-001, `docs/deploy.md` §5i). Replay starts it again; a turn of the device only
changes the still frame to the other composition.

## State and evidence boundaries

- Canonical facts come from `CytherManifest`: the validation figures of the brief and CytherCAD's rooms are
  projections, written into the pages by the projector; the record states what its run's own files show (corrected
  2026-10-21, `docs/deploy.md` §5ad), and the front doors print its one figure and its date, in CytherCAD's row, and no other.
- The scene is a pre-rendered illustration, rendered from STILL's own score; no motion on the front door claims to correspond to a
  system event, and nothing on it is computed in the browser.
- Each system's sentences are ones its shipped page states, with its condition beside them
  and a route to the evidence; the film's sentences are positioning.
- The page discloses no obligation, receipt or verdict; the VAIC corpus under `vaic/` is the
  record, and a receipt for a build cannot be inside that build.

## Routes

| Route | Runtime |
|---|---|
| `/` or `/index.html` | The film: `css/film.css` and `js/film.js`, both SRI'd; media from `film/` |
| `/ar/` | The film in Arabic: the same stylesheet and script, the scene composed round the Arabic statement |
| `/pages/still.html`, `/ar/still.html` | STILL whole, with its sound, under the browser's own controls, and the film as text (since 2026-12-06); `css/room.css`, no script |
| `/every-colour-counts/`, `/ar/every-colour-counts.html` | Every colour counts (since 2026-12-26): `css/room.css` and its own stylesheet, five scripts, all SRI'd; a WebGL 2 picture that fills the window under the header; nothing fetched after load, nothing stored, no sound until asked, no frame once it stands; the footer at the end of *How it works* |
| `/ar/contact.html` | The contact room in Arabic: `css/room.css` plus its one inline script, in Arabic |
| `/contact.html` | The contact room: `css/room.css` plus one inline script that composes the draft, copies it and goes back |
| `/adii/`, `/ar/adii.html` | ADII's evidence as a room, and its Arabic introduction: its recorded run, its paper and what it is; `css/room.css`, no script; their way back is `#adii-evidence` on the front door, the words that lead to them |
| `/awc-os/`, `/ar/awc-os.html` | AWC-OS's evidence as a room, in English and in Arabic, each with its own film: `css/room.css`, no script; their way back is `#awc-os-evidence` |
| `/cythercad/`, `/ar/cythercad.html` | CytherCAD's validation record as a room, and its Arabic introduction: `css/room.css`, no script, projected figures; their way back is `#cythercad-evidence` |
| `/pages/brief.html` | The capability brief as a room, the site's one portfolio story: CytherCAD's and SijilOS's records, the founder's public repositories, the two team projects, credited, and qualified access (CytherCAD's record is also its own room) |
| `/ar/brief.html` | The brief's Arabic overview (2026-12-03): its contents in Arabic, each system with an Arabic room in the Arabic front door's own words, status and route, SijilOS and the founder's work in short, access, and the full brief in English by name; where every Arabic «ما نبنيه» and «الموجز» lead; `css/room.css`, no script |
| `/pages/about.html`, `/ar/about.html` | What CytherAI is, beside the identity kit's rendering of the mark as a part (`assets/identity/standard-001.jpg`, since 2026-12-01), then its team: the founder's name, role, LinkedIn and GitHub; `css/room.css`, no script |
| `/pages/privacy.html` | The privacy policy as a room, its text as written |
| `/pages/security.html` | The security and disclosure policy as a room, its text as written |
| `/pages/terms.html` | The terms of service as a room, its text as written |
| `/404.html` | Host-configured error body, a room in English and Arabic with absolute URLs (served at any depth); the host must still return status 404 |
| `/robots.txt`, `/sitemap.xml` | For crawlers: every crawler admitted, and the pages meant to be found, by their canonical URLs (not the 404, nor AWC-OS's `noindex` rooms) |

## Integrity, deployment, and offline behavior

The release flow is fail-closed:

1. Edit source. After a manifest edit run `python3 tools/project-manifest.py`.
2. For any change to a served file (anything in `deploy.paths`), run
   `./generate-integrity.sh` (SRI over the requested resources, each URL versioned by its bytes,
   `?v=` the first 12 hex of their SHA-256, in the pages and the worker's precache; the 16-hex build identity
   over every `deploy.paths` byte, stamped into every HTML file and the worker cache
   name), then `python3 tools/vaic_restamp.py` once per transaction.
3. Run `./verify.sh`. (Every push to `main` runs it again on GitHub, on a clean checkout with the whole history:
   `.github/workflows/verify.yml`. It observes; it gates nothing.)
4. `./deploy.sh` builds `dist/` from `deploy.paths`: a whole new artifact beside the old one, which it replaces, by two
   renames, only once the new one has passed (a precached asset missing from it, or a historical directory in it, stops the
   build with the old artifact standing). It replaces only what it built: a destination that is not, to the byte, what it
   last built there (`dist.sha256`, beside it, is its record) is left whole; rename it aside (`mv dist dist.aside`) and run
   it again (`./deploy.sh <dir>` builds elsewhere).
5. Observe the build in a browser: `.venv/bin/python tools/probe-ink.py dist <dir>` (CY-SEM-003) and
   `.venv/bin/python tools/probe-settle.py dist <dir>` (CY-TEMP-001), then record them:
   `python3 tools/vaic_record.py <dir>/ink.json <dir>/settle.json "<what changed>"` (each result carries the probe, the day and
   the machine it came from; run again, it finishes an append that was interrupted).
6. Commit, and merge into `master`: the merge admits the record. `./publish.sh` then builds the artifact in a directory of
   its own and pushes it as the single-commit `gh-pages` branch GitHub Pages serves at `cytherai.com` (`CNAME`, `.nojekyll`
   are in the artifact), keeping the artifact it replaces as the branch `rollback/<its build>`, here and at origin. It refuses
   any uncommitted change, a HEAD not on `master`, a failing `./verify.sh`, a record with no current PASS for the two browser
   observations of step 5 (`./verify.sh` passes on any well-formed record), and a `gh-pages` that moved since it fetched it
   (another publisher). Then `./deploy.sh && python3 tools/probe-origin.py dist <out.json> --record` observes the live
   origin (CY-ORIGIN-001) and records it; commit that. `./publish.sh --restore <build>` serves a kept artifact again
   (`docs/operations.md`). The origin contract and Pages' recorded limits are `docs/deploy.md` §1–§4, §7.

The service worker precaches the pages, the front door's script and stylesheet, the two
final-frame posters it stands on when the film cannot play (offline included), and the three
`adii/fonts/` files it draws its type with; films go to the network, never the cache. Every
page comes from the network, past the HTTP cache, and from its copy only when the network fails
(a navigation to a directory it precached, `/` or `/ar/`, reads its cached `index.html`), so a
returning visitor reads what is published (`docs/deploy.md` §5aj, `tools/probe-return.py`). It installs one build or
nothing (every fetch past the HTTP cache; each page's build stamp and each `?v=` file's digest checked before commit, since
Pages' CDN answers any `?v=` from its one copy of the path), caches what else it fetches
past the HTTP cache too, once its bytes are what their name says, and removes older caches on activate.
A new build's worker waits, which holds back only the offline copy: it never takes over a page that may still be loading. Safari
checks for the update at the navigation itself, so a worker that skipped waiting answered a
returning reader's previous-build page, mid-load, with this build's modules, and the page
died of its own SRI check; Safari's script requests carry no integrity a worker could read,
and the page is not reliably among the worker's clients when it activates, so no rule inside
the worker can tell such a page apart. Instead the page decides: once its own script has
run and its film is still, `js/film.js` sends `take-over` to a waiting worker, and the next load is the
new build. A page from before this rule never asks; its tab moves to the new build once no
page of the old build is open. Reproduced, and the fix verified with a negative control, in
the iOS 26.5 simulator (`docs/deploy.md` §5g).

## Verification map

```sh
./verify.sh
```

Module parsing, the public API inventory, the boundary stream, the projection laws,
page/resource integration (everything a page or stylesheet fetches is a shipped file of this
origin, every link that stays on the site lands on one, every film the front door names ships,
and back), each page's least-privilege CSP, the retired register kept out of served files, the
privacy policy naming exactly what the site stores, SRI/build/cache identity, deployment
closure, the rooms law, the footers and the link previews, Every colour counts' figures counted again over every colour with its ring held to the mark, the derived-asset receipts (the film's included), and the VAIC-0
corpus (structure, retired-evidence resolution, every lineage, frozen obligation definitions,
fail-closed controls, a regression recordable as a FAIL). The retired front doors: `backup/unhappened-v1/verify.sh`,
`backup/drawing-set-v1/verify.sh`, `backup/instrument-v1/verify.sh`.

Browser-only validation remains required for: the film as rendered at desktop and phone
widths, each sentence in its window and the still state; reading ink over the film and its
local darkening at glyph support (CY-SEM-003; seeking a film needs a server that answers byte
ranges); the settled state (no frame, media or timer once settled); reduced motion and a
refused play; zero external requests; service-worker install/update/offline; Safari/WebKit
muted inline autoplay and VoiceOver; and Every colour counts as it is drawn and used (`tools/probe-colours.py`).

## Change-impact recipes

- Add or remove a front-door script or stylesheet: `index.html`, `generate-integrity.sh`
  (RESOURCES), `deploy.paths`, `sw.js`, `tools/test-site.py` (the script list), `IDENTITY_COVERAGE`
  (`grammar_hash`), and this guide. Each page's `script-src` is exactly what it runs: `'self'` for its own
  scripts, a `sha256-` source per inline script (the contact pages' form script: edit it, and the hash
  `tools/test-site.py` computes must be the one in the page's CSP), `'none'` for none.
- Change the front door's words: change `index.html` and `ar/index.html` together. A section, a route or a
  figure in one and not the other fails `tools/test-site.py`; a figure is the projector's (`data-m`) on both. Neither
  link-preview card carries the statement since 2026-11-24: the English is the identity kit's image and the Arabic its line in Arabic.
- Add a token: give it a value in `:root` in `css/film.css`; the ink law reads it. The front door has one theme.
- Change the film: neither STILL nor its scene is rendered here. STILL, its sound and its delivery are the owner's study
  (`~/Desktop/cyther-studies/cytherai/still/`, outside the repository), and the scene is rendered from the film's own score
  in its `home/` (`home.py --cut`, then `compose.sh`, which lays each frame on the page's paper); `docs/asset-promotion-log.md`
  gives every command (IMG-034, IMG-035). Replace a composition's film and its two frames together, record their digests,
  regenerate integrity, and observe reading ink and the settle again; a composition that moves the instrument towards the words,
  or a change to how `css/film.css` sizes or places the scene, needs `tools/probe-arrival.py`'s `clear`, which reads every
  window's shape over each composition's darkest frame (since 2026-12-07; the study's `darkest.py` read one window). The films the front door showed before are
  `backup/still-reel-v1/` (STILL whole, 2026-12-03 to 2026-12-06), `backup/nightfall-v1/` (2026-11-23 to 2026-12-03) and
  `backup/front-door-film-v1/`.
- Change the mark: never by hand. `python3 tools/render-mark.py` writes the logo, the icon, the favicon and the app icons
  (and stops unless the computed mark is the drawn one); record the digests in `docs/asset-promotion-log.md` (IMG-021,
  IMG-022), re-render the three cards the site renders (`tools/render-og-film.py ar`, `flat`, `flat-ar`) and run `generate-integrity.sh`.
- Make a page a room: link `css/room.css` (with an `integrity` attribute for `generate-integrity.sh` to fill), open with
  the one header (the logo going home, What we build, About, Talk to us, the language: `tools/test-site.py`) and end with its
  footer; add it to `ROOMS` in `tools/test-site.py`, and an Arabic counterpart to the language-pair and `lang`/`dir`
  laws. Keep what the page carries (an artifact, its limits, whose work it is) verbatim, and retire the version it
  replaces to `backup/`. Its way back: an evidence room returns to the system that leads to it on its front door (link it as `../#<id>`, and add the room to
  `test_each_evidence_room_returns_to_the_words_that_led_to_it`); a room with many ways in leaves by the browser's Back
  and the one header (until 2026-11-07 the contact room's header returned through the history, `navigation.canGoBack`).
- Add a public page: navigation links/current-page state, build-hash meta, CSP, local
  icon/manifest references, its preview and canonical URL, `deploy.paths` (which is also the list
  `generate-integrity.sh` stamps and every per-page law in `tools/test-site.py` reads), `sitemap.xml` unless it asks
  not to be indexed (the sitemap law fails either way it drifts), and decide whether it belongs in `sw.js`.
- Add a claim to the front door: only as a shipped source states it, with its condition
  beside it and a link to the source, and only as the source's own run records it; a figure is a `data-m`
  projection (P3 in `tools/test-projection.py` names what each front door prints). An unsupported claim is dropped.
- Change manifest facts: review every `PROVISIONAL` marker, run the projector, regenerate
  integrity, and treat a genuine commitment as an owner-custody decision.
- Change an obligation: a new corpus version that supersedes the live one and carries every
  receipt verbatim (CARRIED_FORWARD or SUPERSEDED per row); re-stamp; never edit an
  admitted receipt.
- Retire a served file: move it whole into the declared snapshot, add it to `RETIRED`,
  remove it from `deploy.paths`; the receipts that cite it keep resolving.
