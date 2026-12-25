# Structural audit, 2026-12-25

The live project at commit `fbcca8a`, build `4181EFFB7267BFFF`: 131 tracked files outside `backup/`, of which 76 are served.
`backup/` (312 files) was searched for references, secrets and duplicates only; it is the record and nothing in it is proposed
for deletion.

| Asked for | Result |
|---|---|
| 1. Dead code | Listed below. Nothing was deleted |
| 2. Folder structure | Proposed below. Nothing was moved |
| 3. Hardcoded values | Shared values collected in [`structural-audit-2026-12-25.config.ts`](structural-audit-2026-12-25.config.ts), a reference the site does not load |
| 4. Naming | Replacements suggested below. Nothing was renamed |
| 5. Scale | Five risks, each with a fix |
| 6. Messiest file | `tools/probe-arrival.py`, rewritten |
| 7. README | Rewritten |

## What an edit costs here

This is a static site: HTML, two stylesheets, three scripts and standard-library Python and shell. It has no TypeScript, bundler,
components, hooks, API or database, so parts of the request were answered with the nearest thing the project does have.

Each release is also bound to recorded evidence, so the cost of an edit depends on the file. Every item below carries one of these:

| Cost | Files | What follows |
|---|---|---|
| **free** | `docs/`, `README.md`, `.github/`, most of `tools/probe-*.py`, `tools/pngout.py`, `tools/render-og-film.py`, `tools/vaic_record.py` | Nothing |
| **restamp** | The verification set (`IDENTITY_COVERAGE` in `tools/vaic_validate.py`): the shell scripts, `test-site.py`, `canon.py` and others | One automated receipt expires; `python3 tools/vaic_restamp.py` replaces it, on macOS |
| **release** | Anything in `deploy.paths`, and `js/manifest.js` | All four current receipts expire: new browser observations and a publish |

Everything changed by this audit is **free**.

## 1. Dead code

No file in `tools/`, `docs/` or `vaic/` is orphaned. No font, media file, custom property or precache entry goes unused.

### Delete

| File | What | Cost |
|---|---|---|
| `tools/pngout.py` | `downsample2x()`; the `alpha` parameter of `write_png()` | free |
| `tools/render-og-film.py` | The `.jpg` condition, which is always true; the join over `sys.argv`, which only ever holds one argument | free |
| `tools/probe-return.py` | `plain_next`, a parameter of `ios()` that always repeats `next_dir` | free |
| `tools/canon.py` | `warmed_orbit()`, `dsin()`, `dcos()`, `TWO_PI`, `HALF_PI`, `D_PI`, `import math`. Keep `jsc()` and `canon_from_source()` | restamp |
| `tools/test-release.py` | `import json`, the only unused import in the project | restamp |
| `tools/vaic_restamp.py` | `JSC` | restamp |
| `tools/test-site.py` | `PageParser`'s `nav_links`, `_in_nav`, `_anchor_attrs`, `_anchor_text`: written, never read | restamp |
| `generate-integrity.sh` | Three file-exists guards that an earlier check makes unreachable | restamp |
| `js/instrument.js` | The CommonJS export on its last line | restamp of the candidate; no receipt expires |
| `js/manifest.js` | `public_records`, `external_runtime_calls`, `provenance`, `patent`, `pad2()`, the `count` branch of `project()`, the CommonJS export | release; it is the record, so the owner's decision |
| `css/film.css` | `.landing`'s hidden state and `.on`, which the markup always cancels | release |
| `css/room.css` | `.error{max-width:none}`; `--warm` (equal to `--ink`) and `--hover` (equal to `--soft`); the leftover words "Append to css/room.css." | release |
| `cythercad/index.html`, `ar/cythercad.html` | `id="summary"` | release |
| `adii/index.html`, `ar/adii.html` | `id="system"` on the section | release |

**One of the dead selectors is a bug.** `:lang(ar) .no-js #film` in `css/film.css` can never match, because `no-js` is on the
root element itself. The Arabic scene therefore keeps the English anchoring until the script runs, and always where scripting is
off. Remove the space: `:lang(ar).no-js #film`.

### Unused or duplicated, and worth keeping

- `adii/favicon.svg` is referenced by nothing. It is served because ADII's first published URLs are promised.
- `icon-512.png` and `icon-512-maskable.png` are the same bytes, by design.
- The PDF and audio branch in `sw.js` matches nothing served today; it guards a later document.
- `backup/` holds ten redundant copies. Each belongs to a snapshot that must stay whole.

### Duplicates to hold equal or merge

| Duplicate | Do |
|---|---|
| The contact script, in `contact.html` and `ar/contact.html`: identical but for ten strings, and no test compares them | Compare them in a test (section 3) |
| 38 rules in both stylesheets, eight `@font-face` blocks among them, only partly tested | Compare them. A third stylesheet would add a render-blocking request to every page to save about 3 KB |
| The header and footer, in 24 pages | Leave: the price of having no build step. Tests hold the links, but not their words |
| The Chrome launcher, DevTools client and byte-range server, in `probe-ink.py` and `probe-settle.py` | One `tools/chrome_devtools.py`. `harness_version` must then hash that file too, or receipts stop naming all the code that measured |
| `check()` three times; the jsc path four times; eight readers of `deploy.paths`; six `importlib` loaders | Follow from the same module |

## 2. Folder structure

**Recommendation: do not move the served files now.** A file's path here is its URL. Moving `pages/brief.html` breaks a published
address unless `deploy.sh` first learns to map a source to a URL. The proposal needs that step first, and then a full release.
It buys tidier folders and changes nothing a visitor sees.

### Before

```text
.
├── index.html  contact.html  404.html      pages, by language and by age
├── ar/                                     all eleven Arabic pages
├── pages/                                  six English pages
├── adii/  awc-os/  cythercad/  hidaa/      the systems' English rooms and media
│   └── adii/fonts/                         every page's Latin type, not ADII's
├── css/  js/  fonts/  film/  assets/       by file type
├── sw.js  manifest.webmanifest  icon.svg  favicon.ico  robots.txt  sitemap.xml  CNAME  .nojekyll
├── deploy.paths  deploy.sh  publish.sh  generate-integrity.sh  verify.sh
├── tools/                                  28 files: tests, probes, recorder, asset generators
├── vaic/  docs/  backup/
└── README.md  CLAUDE.md  .github/
```

### After

A feature's folder holds both its languages, its media, its data and its own tools. There are no hooks or types to place.
Every one of the 131 live files has a place here; 119 would move.

```text
.
├── site/
│   ├── home/          en.html  ar.html  home.css  home.js  scene/ (12 files)
│   ├── still/         en.html  ar.html  still.mp4  still-open.jpg
│   ├── contact/       en.html  ar.html
│   ├── about/         en.html  ar.html  standard-001.jpg
│   ├── brief/         en.html  ar.html
│   ├── adii/          en.html  ar.html  replay.mp4  poster.jpg  favicon.svg
│   ├── awc-os/        en.html  ar.html  two films  two posters
│   ├── cythercad/     en.html  ar.html  record.js  boundary-engine.js
│   │   └── tools/     the figure projector, canon.py and the record's three tests
│   ├── hidaa/         en.html  ar.html  hidaa-film.mp4  poster.jpg
│   ├── legal/         privacy.{en,ar}.html  terms.{en,ar}.html  security.en.html
│   ├── brand/         logos  icons  link-preview cards
│   │   └── tools/     render-mark.py  render-og-film.py  pngout.py  test-assets.py  card sources
│   ├── offline/       sw.js  manifest.webmanifest
│   ├── host/          CNAME  .nojekyll  robots.txt  sitemap.xml
│   └── shared/        room.css  404.html  fonts/ (both scripts' type)
├── release/           deploy.paths  deploy.sh  publish.sh  generate-integrity.sh
│                      probe-origin.py  test-origin.py  test-release.py
├── evidence/          vaic_*.py  test-vaic.py  test-record.py  corpus/ (today's vaic/)
├── checks/            test-site.py  browser/ (the other probes and test-probes.py)
├── docs/  backup/     unchanged
└── verify.sh  README.md  CLAUDE.md  .github/
```

### Order, if it is done

1. **Give `deploy.paths` a second column**, the URL, defaulting to the source path. `deploy.sh`, `generate-integrity.sh`, the
   validator and the tests all read the file and change together. The artifact stays the same to the byte.
   ```text
   site/brief/en.html     pages/brief.html
   site/home/en.html      index.html
   ```
2. **Move the tools**, in one commit with the restamp. `tools/probe-ink.py`, `probe-settle.py` and `probe-origin.py` are named in
   recorded observations, and `deploy.sh` and `tools/test-site.py` are cited by hundreds of receipts. Those old paths must keep
   resolving, as retired paths already do through `ARCHIVES`.
3. **Move the served files**, one feature at a time, checking each time that `dist/` is unchanged. A page can no longer be
   previewed from its source folder: the site must be built first.

One move is worth making alone with the next release: `adii/fonts/` to `fonts/`. Every page depends on a folder that looks like one
project's. Keep the old URLs for a publish, and give the two different `OFL.txt` files different names.

## 3. Hardcoded values

A script collected 1,174 distinct literals at 3,293 places. **There are no API keys, secrets or API URLs** in the live tree,
`backup/` or the 339 commits of history.

[`structural-audit-2026-12-25.config.ts`](structural-audit-2026-12-25.config.ts) holds the shared ones as named exports: colours,
glass, breakpoints, layers, letter-spacing, scene, contact, origin, offline worker, repository, toolchain and quality bounds. It
type-checks under `tsc --strict`, and each value was checked against every file it names. Two kinds were left out: visible copy, which
belongs in the HTML, and numbers used once in one rule or one test.

**It is not wired in, on purpose.** The same values are read by CSS, HTML, JSON, shell and Python. A browser does not run
TypeScript, `@media` cannot read a variable, and most pages forbid scripts altogether. Wiring it in would need a build step that
generates 24 pages and two stylesheets.

What does the job here is a test that the copies agree. These copies can drift today without any offline test noticing:

| Value | Written in |
|---|---|
| The contact address, 60-character and 8,000-character limits, webmail URLs | both contact pages' scripts |
| Phone breakpoints and `@font-face` blocks | both stylesheets |
| The 300 px height that picks the phone composition | `js/film.js`, `css/film.css`, both front doors |
| The manifest's two colours | `manifest.webmanifest`, against `--ground` |
| The host in `hreflang` links | 22 pages; tests compare only the path |
| About 60 HIDĀ figures | both HIDĀ rooms |
| The length of ADII's and AWC-OS's films | the rooms, against the files |

```python
# tools/test-shared-values.py (proposed): free if a workflow runs it; adding it to verify.sh costs a restamp
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
read = lambda path: (ROOT / path).read_text(encoding="utf-8")

def contact_logic(page: str) -> str:
    """The page's script without its comments and with every string blanked: what must be the same in both languages."""
    script = re.search(r"<script>(.*?)</script>", read(page), re.S).group(1)
    script = re.sub(r"/\*.*?\*/", "", script, flags=re.S)
    return re.sub(r"\s+", " ", re.sub(r'"(?:[^"\\]|\\.)*"', '""', script))

assert contact_logic("contact.html") == contact_logic("ar/contact.html"), "the contact scripts differ"

paper = re.search(r"--ground:(#\w+)", read("css/film.css")).group(1)
manifest = json.loads(read("manifest.webmanifest"))
assert manifest["theme_color"] == manifest["background_color"] == paper, "the manifest is not on the site's paper"

short = re.search(r"max-height: (\d+)px", read("js/film.js")).group(1)
for page in ("index.html", "ar/index.html"):
    assert f"(max-height: {short}px)" in read(page), f"{page} preloads for another height than js/film.js"
    assert f"(min-height: {int(short) + 1}px)" in read(page), f"{page} preloads for another height than js/film.js"
assert f"(max-height:{short}px)" in read("css/film.css"), "css/film.css and js/film.js pick the composition differently"
```

Values that already disagree, all small:

- `--rule` is a solid `#807a70` in `film.css` and a faint `#16161a24` in `room.css`. A rule copied from one to the other changes colour.
- `ar/hidaa.html` writes 5000 and 1000 in three places where the rest of the page uses a comma.
- The rooms are numbered 01 to 04 in an order the front door no longer follows.
- `js/film.js` says the worker's download is 0.7 MB; its files total 0.89 MB.

Numbers with no stated reason: the 80 ms check and `innerHeight / 4` in `js/film.js`, and the factors 1.39 and .244 in `css/film.css`.

## 4. Naming

No live file is called `utils2`, `stuff` or `thing`. The names that cost most are those that say something untrue.

### Misleading

| Now | Suggested | Why | Cost |
|---|---|---|---|
| `ROOMS`, `tools/test-site.py` | Keep the name and derive the list from `deploy.paths` | Both STILL rooms are missing, so a law about every room skips them. The language tables miss them too | restamp |
| `--rule`, `css/film.css` and `css/room.css` | `--link-line` and `--hairline` in both | One name, two colours | release |
| `INK`, `PEN`, `tools/render-mark.py` | `LIGHT_INK`, `DARK_INK` | `INK` is the cream one. The docstring also has the two logo files the wrong way round | restamp |
| `tools/render-og-film.py` | `render-og-card.py` | It renders the Arabic link-preview card, not a film | free, but for its mentions in tests and one page |
| `tools/project-manifest.py` | `write_record_figures.py` | Reads as "the project's manifest"; "project" is a verb | restamp |
| `tools/canon.py` | `manifest_js.py` | What live code uses is a jsc runner and a manifest reader | restamp |
| `cytherai-substrate-`, the cache prefix | `cytherai-build-`, with the worker still clearing the old name | Named after a retired design | release |
| `adii/fonts/` | `fonts/` | Holds every page's type | release |
| `css/film.css`, `js/film.js` | `home.css`, `home.js` | They are the front door's; most of the stylesheet is not about the film | release |
| `DISPOSITIONS`, `tools/vaic_validate.py` | `TRANSITION_KINDS` | The release dispositions are something else, which this file never reads | restamp |
| `EVIDENCE`, `tools/test-site.py` | `EVIDENCE_ROOM_RETURNS` | Everywhere else `EVIDENCE:` marks an anchor | restamp |

### Vague

| File | Now → suggested | Cost |
|---|---|---|
| `js/film.js` | `v` → `video`; `film()` → `playScene()`; `still()` → `settleOnLastFrame()`; `source(load)` → `loadScene()` and `showLastFrameAndDropVideo()`; `last` → `lastMediaSeconds`; `at` → `lastTickMs`; `behind` → `stalledMs`; `again` → `replayLabel`; `how` → `navigationType`; `GUARD` → `START_TIMEOUT_MS`; `STALL` → `STALL_LIMIT_MS` | release |
| `contact.html`, `ar/contact.html` | `live` → `outlookPersonal`; `outlook` → `outlookWork`; `empty()` → `refuseEmptyDraft()`; `say()` → `showMessages()`; `to` → `contactAddress`; `asked` → `questions` | release |
| `sw.js` | `ours()` → `matchesThisBuild()`; `good` → `isThisBuild`; `each` → `matches` | release |
| `css/film.css` | `.reel` → `.scene-controls` | release |
| `js/instrument.js` | `biRas` → `cellsBetween`; `biAdmit` → `admitToken`; `biKernel` → `verifyProgram`; `biEngine` → `createProposer`; `BI_G` → `GRID_SIZE`; `BI_O` → `ORIGIN` | restamp |
| `generate-integrity.sh` | `RESOURCES` → `SRI_FILES`; `NAMED` → `VERSIONED_ONLY_FILES` | restamp |
| `tools/vaic_validate.py` | `BUILD`, `DIGEST`, `DATE` → `BUILD_PATTERN`, `DIGEST_PATTERN`, `DATE_PATTERN`; the second `identity` in `validate()` → `identity_field` | restamp |
| `tools/test-assets.py`, `tools/test-projection.py` | `d` → `clean_defects`, `moved_checksum_defects`, `moved_canon_defects`; `mut` → `tampered_files`; `mv` → `edited_values`; `PM` → the module's name | restamp |
| `tools/vaic_record.py` | `browser()` → `record_browser_observations()`; `origin(root, o)` → `record_origin_observation(root, origin_report)`; `cand` → `candidate`; `record()` → `ledger_transaction()` | restamp, for the tests that call them |
| `tools/probe-ink.py` | `HOLD` → `STUB_PLAYBACK_JS`; `HELD` → `READ_PAGE_STATE_JS`; `held()` → `require_page_state()`; `FILL` → `SET_GLYPH_FILL_JS`; `broken()` → `exit_unmeasured()` | free |
| `tools/probe-ink.py`, `tools/probe-settle.py` | `SAID` → `RUN_PROVENANCE`; `Files`, `Ranges` → `RangeFileHandler` | free |
| `tools/probe-settle.py` | `window()` → `count_activity()`; `whole()` → `worker_serves_offline()` | free |
| `tools/probe-return.py` | `was`, `new`, `next_dir` → two `Build(directory, build_id)` values, `current` and `following`; `ROOMS` → `SAMPLE_ROOM_URLS`; `whole()` → `is_intact_build()` | free |

**Do not rename**, because receipts cite them by path or symbol: `js/manifest.js`, the evidence ledger, `probe-ink.py`,
`probe-settle.py`, `probe-origin.py`, `deploy.sh`'s `artifact-source-allowlist` anchor, and in `tools/test-site.py`
`test_deploy_allowlist_and_service_worker_cannot_drift` and `test_declared_deploy_set_is_exactly_what_deploy_ships`.

## 5. What breaks first at 10,000 visitors a day

There is no server, database or session to overload, so these are about the host, the people and the release. Traffic figures are a
model built from real file sizes and assumed behaviour; the site has no analytics to check them against.

### 5.1 GitHub Pages' bandwidth

**Failure.** Pages has a [soft limit of 100 GB a month](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits).
Past it GitHub may stop serving the site, answer 429 or write to the owner. At 10,000 visits a day the limit allows 333 KB a visit. A first visit
to a front door takes 564 to 713 KB before the reader scrolls, and 1.6 to 1.7 MB with the pictures and the offline worker.

| Case | Films watched | GB a month at 10,000 a day | Limit reached at |
|---|---|---|---|
| Low | 3% of visits, half of each | 134 | 7,490 a day |
| Base | 10%, 70% of each | 352 | 2,840 a day |
| High | 25%, whole | 718 | 1,390 a day |

**Fix.** First, stop downloading twice what the page has just loaded. This takes the base case to about 319 GB. It changes `sw.js`,
and `tools/test-site.py` pins the old word; `tools/probe-return.py` must pass afterwards.

```js
// sw.js, install: 'no-cache' still asks the host about every file, but an unchanged one answers 304 with no body
fetch(new Request(asset, { cache: "no-cache" }))   // was: cache: "reload"
```

Then try encoding STILL smaller: 7.0 MB, at two to three times the other films' bitrate. Neither brings the base case under the limit. Only
another host does. `docs/operations.md` already names a Cloudflare preview, not yet cleared by the owner. Its static hosting
[answers a byte-range request with the whole file](https://developers.cloudflare.com/workers/static-assets/billing-and-limitations/),
which Safari cannot play from, so the films need this in front:

```js
// worker.mjs: answers byte ranges for the films. The range logic was tried under Node with eight cases, never on Cloudflare
export default {
  async fetch(request, env) {
    const wanted = /^bytes=(\d*)-(\d*)$/.exec(request.headers.get("range") || "");
    const whole = await env.ASSETS.fetch(new Request(request.url, { method: request.method }));
    if (request.method !== "GET" || !whole.ok || !wanted || (!wanted[1] && !wanted[2])) return whole;
    const bytes = await whole.arrayBuffer(), size = bytes.byteLength;   // the largest film is 7 MB
    const start = wanted[1] ? +wanted[1] : Math.max(0, size - +wanted[2]);
    const end = wanted[1] && wanted[2] ? Math.min(+wanted[2], size - 1) : size - 1;
    const headers = new Headers(whole.headers);
    headers.set("accept-ranges", "bytes");
    if (start >= size || start > end) {
      headers.set("content-range", `bytes */${size}`);
      headers.delete("content-length");
      return new Response(null, { status: 416, headers });
    }
    headers.set("content-range", `bytes ${start}-${end}/${size}`);
    headers.set("content-length", String(end - start + 1));
    return new Response(bytes.slice(start, end + 1), { status: 206, headers });
  },
};
```

```jsonc
// wrangler.jsonc: only the films run the worker
{ "name": "cytherai-preview", "main": "worker.mjs", "compatibility_date": "2026-12-01",
  "assets": { "directory": "./dist", "binding": "ASSETS", "run_worker_first": ["/*.mp4"] } }
```

### 5.2 Nobody is told when the site fails

**Failure.** No monitor exists. An outage, a 429 or a certificate that does not renew lasts until a visitor writes in, through a
contact page on the same host. One hour unseen is about 400 visits.

**Fix.** An outside monitor that alerts a named person, as `docs/operations.md` already asks. This adds a second one, free while
the repository is public. The page checks were run against a local copy of the site; the certificate check and the schedule were not.

```sh
#!/bin/sh
# tools/watch-origin.sh: match the pages' words, not only a status. Exit 1 names every check that failed
set -u
ORIGIN=${1:-https://cytherai.com}
MIN_CERT_DAYS=21
failed=0
fail() { echo "FAIL $*"; failed=1; }
says() {   # says <path> <words the page must carry>
    page=$(mktemp)
    status=$(curl -sS --max-time 20 --retry 2 -o "$page" -w '%{http_code}' "$ORIGIN$1") || status=000
    if [ "$status" != 200 ]; then fail "$1 answers $status"
    elif grep -qF -- "$2" "$page"; then echo "ok   $1"
    else fail "$1 answers 200 without its words: $2"; fi
    rm -f "$page"
}
says /             'Keep control of'
says /ar/          'واحتفظ بزمام'
says /adii/        'Built by Group 05'
says /cythercad/   'own test of'
says /contact.html 'contact@cytherai.com'
host=${ORIGIN#https://}
echo | openssl s_client -connect "$host:443" -servername "$host" 2>/dev/null |
    openssl x509 -noout -checkend $((MIN_CERT_DAYS * 86400)) >/dev/null 2>&1 ||
    fail "the certificate has under $MIN_CERT_DAYS days left, or could not be read"
exit $failed
```

```yaml
# .github/workflows/watch.yml: a failed run emails the owner. GitHub pauses schedules after 60 days without repository activity
name: watch
on:
  schedule: [{ cron: '7,22,37,52 * * * *' }]
  workflow_dispatch:
permissions: { contents: read }
jobs:
  watch:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1   # v7.0.1
      - run: sh tools/watch-origin.sh
```

### 5.3 Contact ends in mailboxes nobody is recorded as reading

**Failure.** The page writes a draft and never learns whether it was sent, by design. `docs/operations.md` records no named reader
and no delivery test for the three addresses, while `pages/security.html` promises an answer within 48 hours. If one visitor in 200
writes, that is 50 messages a day, with a security report somewhere among them.

**Fix.** Name a reader and send one test to each address. Then sort the mail, so that a report never waits behind the rest. Untested:

```sieve
require ["fileinto", "imap4flags"];
if address :is ["to", "cc"] "security@cytherai.com" {
    addflag "\\Flagged"; fileinto "Security 48h"; stop;
}
if address :is ["to", "cc"] "nda@cytherai.com" { fileinto "NDA"; stop; }
if header :contains "subject" ["What must never happen", "ما يجب ألّا يحدث أبدًا"] { fileinto "From the site"; stop; }
```

### 5.4 Every publish can break pages for ten minutes

**Failure.** Pages lets browsers and its network keep each file for ten minutes and ignores the `?v=` in an address. For that long a visitor
can get a new page with an old stylesheet. The integrity check refuses the pair, and the page shows unstyled. At 10,000 a day up to
170 page loads meet each publish. How many break has never been measured.

**Fix now:** publish at the quietest hour, and batch changes. December had twelve publishes in nineteen days.

**Fix properly:** put the digest in the file's name rather than its query, and publish in two steps, files first and pages second.
Without the second step a new page meets a 404 instead.

```sh
# generate-integrity.sh: css/film.css is served as css/film.<12 hex>.css; the previous one stays for one more publish
VERSION=$(shasum -a 256 "$FILE" | cut -c1-12)
cp "$FILE" "${FILE%.*}.$VERSION.${FILE##*.}"

# publish.sh: push the new files beside the old site, and wait until the host serves them before pushing the pages
until curl -fsS "https://cytherai.com/css/film.$VERSION.css" | shasum -a 256 | grep -q "^$VERSION"; do sleep 10; done
```

### 5.5 A fix can leave from one Mac only

**Failure.** `verify.sh` needs macOS's JavaScriptCore, `generate-integrity.sh` its `sed`, and `publish.sh` a browser run. If a bad build
goes out while the owner is away, nobody else can publish a repair. The off-machine check is no comfort either: 5 of its 36 runs were
cancelled after 15 minutes without ever getting a macOS runner.

**Fix.** The way out exists and needs only git: `./publish.sh --restore <build>`. Give a second person push rights and this drill,
which touches nothing live. It passed here against a local mirror.

```sh
#!/bin/sh
# tools/drill-restore.sh <build>: rehearse a rollback against a private copy of origin
set -eu
BUILD=${1:?usage: sh tools/drill-restore.sh <build>}
WORK=$(mktemp -d); trap 'rm -rf "$WORK"' EXIT
git clone -q --mirror https://github.com/AethersDev/CytherAI "$WORK/origin.git"
git clone -q "$WORK/origin.git" "$WORK/checkout"
cd "$WORK/checkout"
WANTED=$(git rev-parse "origin/rollback/$BUILD")
./publish.sh --restore "$BUILD"
SERVED=$(git ls-remote origin refs/heads/gh-pages | cut -f1)
[ "$SERVED" = "$WANTED" ] && echo "PASS: the copy serves $BUILD" || { echo "FAIL: the copy serves $SERVED"; exit 1; }
```

## 6. The messiest file

`tools/test-site.py` is larger, but it is a list of separate tests, and recorded receipts cite it. **`tools/probe-arrival.py`** was
the messiest: 715 lines doing the work of twice that, 74 of them over 160 characters, 147 joining statements with `;`, a third of
its names one or two characters long, and JavaScript assembled with `%`.

The rewrite keeps every check, its name and its output, and changes this:

- **A crash no longer loses the run.** The original could fail while deleting Chrome's profile, after all its measuring, and write no
  result. It did so in two of four runs here.
- **Could not measure is no longer a failure.** Exit 0 is PASS, 1 is FAIL, and 2 means that something could not be measured.
- **`--only layout,print`** runs some of the checks.
- Types throughout, named constants with their reasons, and every changed browser setting put back even when a check fails.

**Checked** by running the old and new versions on the same two builds, in Chromium 159 on Linux:

| Build | Rows | Failed, old | Failed, new | Verdicts that differ |
|---|---|---|---|---|
| The current site | 452 | 7 | 7, the same | 0 |
| A copy broken on purpose, about fifteen faults | 452 | 314 | 315 | 1 |

The one that differs is the slow-link paint time of the Arabic front door, which a busy machine had delayed in the old run. Run twice more
each, both versions fail it.

**The seven failures on the current site are not confirmed defects.** On the English front door at 320 px wide, words stand under the
header in three windows. *Talk to us* is 23 px high where 24 is asked. The header changes height as its font arrives, on two pages.
The Arabic front door shifts over a slow link, by 0.013 to 0.017 where the bound is 0.01. This machine lacks the Mac's fonts and draws some
characters in others, which likely explains most of them. Run the probe on the Mac before acting on any.

## 7. Found on the way

- `docs/operations.md` suggests a monitor match *own test of April 2026* on CytherCAD's page. A tag splits those words in the HTML,
  so that monitor would alarm at once. Use *own test of*.
- `docs/operations.md` says the certificate ends on 2026-12-14. The origin check of 2026-12-19 recorded 2027-02-12. Its video share, 90%, is now 93%.
- `docs/architecture.md` never mentions `hidaa/`, leaves `biKernel` out of the engine's public names, and still tells a reader to render the
  retired `flat` cards.
- `vaic/README.md` names three archives; there are four.
- At 480 px tall or less, `css/room.css` lets the header scroll away but keeps its 84 px of scroll padding. `css/film.css` resets it.
- The closing invitation's background picture is fetched on every front-door visit, 59 to 80 KB, though it is at the foot of the page.

## Suggested order

1. Name who reads the mailboxes, and set up a monitor. Neither touches the code.
2. The free deletions, and the corrections to `docs/`.
3. One commit for the restamp items: the unused code, `ROOMS`, and the shared-value test in `verify.sh`.
4. With the next real release: the Arabic selector, `cache: "no-cache"`, `--rule`, `adii/fonts/`.
5. A decision on the host before traffic nears 1,400 visits a day.
