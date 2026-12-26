# CytherAI — cytherai.com

The public site of CytherAI: a static site with no framework, package manager or build step, published by GitHub
Pages from the `gh-pages` branch. The front door opens on STILL's scene, 11 seconds of the film's instrument coming to rest, behind the statement, which is
HTML, in English (`/`) and Arabic (`/ar/`), followed by the systems; STILL whole, 46 seconds with sound, is its room's.

## What it does

- **The front door** (`/`, and `/ar/` in Arabic) states what CytherAI is for, plays one short silent scene behind the words, and lists the systems.
- **Each system's room** shows its evidence: ADII, AWC-OS, CytherCAD and HIDĀ, in both languages.
- **The contact page** turns three answers into an email draft in the visitor's own app. The site sends and stores nothing.
- **The rest**: a product brief, About, the film STILL, privacy, terms, security and a 404.

Pages work with scripting off, and a worker keeps a copy of the main ones for when the network fails. The site loads nothing from
another origin and has no server, database, account, analytics or API.

## Run it locally

To look at the site, you need Ruby (macOS has one; Ruby 3 also needs `gem install webrick`):

```sh
./deploy.sh                          # builds dist/ from the files deploy.paths names
ruby -run -e httpd dist -p 8000      # http://localhost:8000; this server answers byte ranges, which the films need
```

`python3 -m http.server` answers no byte ranges: the films cannot seek on it, and Safari plays none.

To check it, you need macOS, whose JavaScriptCore runs the scripts' tests. Nothing else has to be installed.

```sh
git branch master origin/main        # once, in a fresh clone: master is the admission lineage the guards walk
git fetch --unshallow                # only if the clone is shallow: the history guards refuse one
./verify.sh                          # every check that needs no browser; read-only, about five minutes
```

The browser probes also need Google Chrome and one Python package. One part of `probe-arrival.py` (`clear`) needs `ffmpeg`.

```sh
python3 -m venv .venv && .venv/bin/pip install websocket-client==1.9.2    # the version the probes last ran with
.venv/bin/python tools/probe-arrival.py dist <dir>                        # the front door, the header, the contact pages, print
.venv/bin/python tools/probe-arrival.py dist <dir> --only layout,print    # some of its checks
```

## Environment variables

None are needed, and there is no `.env` file, API key or secret. `publish.sh` builds under `TMPDIR` where it is set, and `/tmp`
otherwise. Publishing uses your own git credentials for `origin`.

## Folder structure

| Path | Role |
|---|---|
| `index.html`, `ar/`, `contact.html`, `404.html`, `pages/` | The pages. A file's path is its URL |
| `adii/`, `awc-os/`, `cythercad/`, `hidaa/` | The four systems' rooms and their films. `adii/fonts/` holds the Latin type of every page |
| `css/` | `film.css` for the front doors, `room.css` for every other page |
| `js/` | `film.js`, the front doors' only script; `manifest.js` and `instrument.js`, the record and the boundary engine, which only the tools read |
| `film/`, `fonts/`, `assets/` | The scene and STILL; the Arabic type; the logo, icons and link-preview cards |
| `sw.js`, `manifest.webmanifest`, `icon.svg`, `favicon.ico` | The offline worker, the app manifest, the icons |
| `CNAME`, `.nojekyll`, `robots.txt`, `sitemap.xml` | The domain, and what the host and crawlers read |
| `deploy.paths` | The served set, one file per line: nothing else is ever published |
| `verify.sh`, `generate-integrity.sh`, `deploy.sh`, `publish.sh` | Verify, stamp, build, publish |
| `tools/` | The tests (`test-*`), the browser probes (`probe-*`), the evidence recorder (`vaic_*`), the asset generators (`render-*`) |
| `vaic/` | The verification corpus: obligations, receipts, release dispositions |
| `docs/` | The architecture, the release contract and its record, operations, audits, asset provenance |
| `every-colour-counts/` | A stand-alone 3D piece grown from the mark. Not part of the site and not published with it; its own `README.md` says how to run it |
| `backup/` | Everything retired, whole; indexed in `backup/README.md`. Not the place to look for how the site works today |

## Changing something

How the parts fit, and what else moves when one does, is `docs/architecture.md` (its last section is a recipe per kind of
change: a page, the words, a card, the mark, the film). The working rules and their reasons are `CLAUDE.md`.
Unused code, unclear names, repeated values and what would strain first under traffic are `docs/structural-audit-2026-12-25.md`.

## Releasing

```sh
./generate-integrity.sh && python3 tools/vaic_restamp.py && ./verify.sh     # after any change to a served file
./deploy.sh                                                                 # replaces only what it built: a dist/ it refuses is renamed aside (mv dist dist.aside)
.venv/bin/python tools/probe-ink.py dist <dir>                              # the two observations judged before publication
.venv/bin/python tools/probe-settle.py dist <dir>
python3 tools/vaic_record.py <dir>/ink.json <dir>/settle.json "<what changed>"
# commit, merge into master (the merge admits the record), push
./publish.sh                                                                # refuses whatever is not ready, and says what
./deploy.sh && python3 tools/probe-origin.py dist <out.json> --record       # once Pages serves it; then commit that
```

Every push to `main` also runs `./verify.sh` on GitHub (`.github/workflows/verify.yml`), on a clean checkout with the whole
history: a second observer, which gates and publishes nothing. It is free while the repository is public and does not run if
it is private. `gh run list --workflow verify` shows its runs.

The steps in full, and what each refuses, are `docs/architecture.md` (*Integrity, deployment, and offline behavior*). Whether
the stamped candidate is certified is never written down by hand: `python3 tools/vaic_validate.py` says. `docs/deploy.md`
is the contract with the host (§1 to §4, §7) and the dated record of every build (§5 onward); its older entries describe
front doors that are retired.

## Restoring, and running it

```sh
./publish.sh --restore <build>    # serve a kept artifact again; git ls-remote origin 'refs/heads/rollback/*' lists them
```

`docs/operations.md`: the host, the domain, the mailboxes, monitoring, restoring a build, and what only the owner can settle.

The site makes no external request. The repository is public on GitHub: `backup/`, the record and the history are readable
there; `deploy.paths` governs only what the origin serves.
