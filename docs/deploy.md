# Deployment contract

> **Front door changed 2026-10-12.** The homepage is now the film (`index.html`, `js/film.js`,
> `css/film.css`, `film/`; `docs/architecture.md`). THE UNHAPPENED it replaced is retired whole
> to `backup/unhappened-v1/`; its Chrome record is §5d and §5g and stands as written. The film's
> own Chrome observation is §5i.
>
> **Front door changed 2026-10-04.** The homepage became THE UNHAPPENED (`index.html`,
> `js/unhappened.js`, `js/trace.js`). The drawing set it replaced is
> retired whole to `backup/drawing-set-v1/`; its Chrome record is §5c and stands as written.
> Before it, the front door changed on 2026-09-16 from instrument-v1 (retired whole to
> `backup/instrument-v1/`), and every browser observation in the certification block, §5,
> §5a and §5b was made against that world. All of these are the history of the worlds they
> observed, not evidence about this one. THE UNHAPPENED's own Chrome observation is §5d;
> Safari, VoiceOver, a physical phone and the origin remain the owner's. §1–§4 and §6
> (headers, MIME, redirects, live-origin verification, the launch gate) are the contract for
> any front door and remain in force.

## Certification status

> **History, not the current status.** The block below was written in September 2026 of instrument-v1, three front doors ago;
> the build it calls current, `F1FF314DEC2C4717`, is not the one served. The current status is never written in this
> document: it is derived, by `python3 tools/vaic_validate.py` (the stamped candidate's verdict for each obligation, and
> whether the release is certified) from `vaic/cytherai-obligations.v3.json` and the observations in
> `vaic/evidence/current-browser-observations.v0.json`. The build records are §5 onward, in order; the newest is the last
> before §5e, and each is the record of its own day.

```
Engineering implementation       COMPLETE (incl. performance-audit remediation)
Current-candidate browser check  PARTIAL — in-app browser: engine 33/33,
                                 claims 10/10, responsive footer and resize pass
Chromium certification           OPEN — prior CDP record predates current bytes
WebKit differential checks       OPEN — prior record predates current bytes
Origin certification             OPEN — bytes and deployed paths changed
Epoch-04 owner decision          OPEN
Manifest owner sign-off          OPEN
Asset promotion sign-off         OPEN — docs/asset-promotion-log.md
```

The 22b2955/665739b Chromium record below remains true of those commits, but it
does not certify this tree. The performance-remediation track changed HTML and
three hashed JS modules; the current build identity is `F1FF314DEC2C4717`.
A local in-app-browser battery re-ran the current observable core with device-size
emulation — all pass: engine 33/33 (exitCode 0, mutation-verified); homepage claims
10/10 and admission verified; footer clearance with zero horizontal overflow at
320/375/390/430 px; and a same-width height change preserved canvas backings
without restarting exposure. The current non-browser battery passes claims 8/8,
ledger 9/9, site integration 7/7, 15 motion/performance checks, and the 27-file
artifact rebuild. Service-worker lifecycle, full interactive accessibility,
Chromium and WebKit matrices remain open for these bytes. Known defects and their dispositions are registered in `vaic/release-dispositions.v0.json`, which `tools/test-site.py` gates: a FAIL recorded in the evidence ledger must be named there, so this block cannot become more optimistic by omission. This local evidence is
useful but is not promoted to full browser certification for the new candidate.

### Release-candidate artifact equivalence

```
Chromium-observed source commit:      22b2955
Release-candidate repository commit:  665739b
Repository delta:     ten generated study PNGs removed from assets/; no
                      runtime, deployment, integrity, service-worker, HTML,
                      CSS, or JS file changed
Artifact equivalence: rebuilt dist/ contains 19 files; every file SHA-256
                      identical to the 22b2955 Chromium-observed baseline;
                      build hash remains C4F7059DAC405AE6; integrity
                      regeneration is idempotent
Conclusion:           Chrome certification evidence from 22b2955 remains
                      applicable to 665739b because the complete
                      browser-consumed artifact is byte-identical
```

The equivalence proof is per-file. Reproduce the manifest from inside `dist/`:

```
find . -type f -print0 | sort -z | xargs -0 shasum -a 256
```

Safari differential and origin certification run against the rebuilt `dist/`
of the release-candidate commit.

The remaining work is certification, not construction. Class A items can
invalidate a public technical claim; Class B affect experience but not the
truthfulness of the site; Class C cannot be resolved inside the repository.

Not shipped. This file states what the repository cannot express: the response
headers the origin must send, the MIME types it must serve, and the gate that
must hold before the site is public.

**Artifact:** `./deploy.sh` → `dist/`. Publish the *contents* of `dist/` as the
origin root. `dist/` is gitignored and rebuilt from scratch on every run.
Never publish the working tree: `backup/`, `docs/`, `README.md`, `CLAUDE.md`,
`generate-integrity.sh` and `deploy.sh` itself are excluded by construction
(allowlist, not denylist).

---

## 1. Response headers (all responses)

| Header | Value | Why |
|---|---|---|
| `Content-Security-Policy` | `frame-ancestors 'none'` | `frame-ancestors` is **ignored** in a `<meta>` CSP, so the per-page meta policies cannot deliver it. Without it the pages — Both looked flat's glass that takes a press-and-drag, the contact pages' ways to send — can be framed and overlaid. Header-level only; keep the meta CSP as defense in depth. |
| `X-Content-Type-Options` | `nosniff` | The site serves JS with SRI; MIME sniffing must not be able to reinterpret a response. |
| `Referrer-Policy` | `no-referrer` | The site makes zero external requests by design; referrers must not leak on outbound clicks either. |
| `Permissions-Policy` | `camera=(), microphone=(), geolocation=()` | Nothing on the site uses these. Say so at the origin. |
| `Strict-Transport-Security` | `max-age=31536000; includeSubDomains` | **Final domain only.** Effectively irreversible for the max-age — do not set on a staging host or a domain whose subdomains are not all HTTPS. |

**On GitHub Pages (accepted by the owner, 2026-10-04 — §7).** Pages sends none of these
headers and cannot be configured to. The contract on Pages is therefore: `Referrer-Policy` is
carried by every page itself (`<meta name="referrer" content="no-referrer">`); the other four
are accepted as absent, each for the reason recorded in §7 and in
`vaic/release-dispositions.v0.json`. **HTTPS is not one of them:** Pages can redirect HTTP to
HTTPS ("Enforce HTTPS"), so on Pages the contract requires it (§3, §4).

Do **not** add a header-level `Content-Security-Policy` that duplicates the page
policies. `index.html` ships the strictest one it can (`script-src 'self'`, no
inline); a coarser origin-wide header would only weaken the reading. The origin
contributes exactly the directive the meta cannot carry.

## 2. MIME types

| Extension | Type |
|---|---|
| `.webmanifest` | `application/manifest+json` |
| `.svg` | `image/svg+xml` |
| `.js` | `text/javascript` |
| `.css` | `text/css` |

`sw.js` is served from the origin root, so its scope is `/` by default — no
`Service-Worker-Allowed` header is needed. It must **not** be served with a
long `Cache-Control` max-age: the worker is the mechanism by which a new build
reaches returning readers. Serve `sw.js` and every page (each `.html` in `deploy.paths`:
both front doors and every subpage name `?v=` resources by their integrity) with
`Cache-Control: no-cache`; long caching only for the `?v=` resources and the media, whose
bytes do not change under one URL. A cached page could otherwise name integrity values for
bytes the server no longer serves, and a reader who only ever visits a subpage never
registers the worker that would protect them. A build is atomic
because the worker makes it so, not because of the headers: install fetches every
asset past the HTTP cache (`cache: 'reload'`) and commits the set only if
`index.html`'s build stamp is the cache's own — otherwise install fails and the
previous build keeps serving — and the fetch handler reads this build's cache alone.
Without that, a returning reader's browser hands the new worker the previous build's
modules as fresh, and the new `index.html`'s SRI refuses them on every load until
the HTTP cache expires (reproduced in Chrome 151 before the fix). What a returning reader reads is the
worker's as well: it fetches every page past the HTTP cache (§5aj).

## 3. Redirects and error pages

- Serve `index.html` for `/`.
- No SPA-style catch-all rewrite. A wrong path must 404, not silently render the
  homepage — the site's claims are per-page and a rewritten URL would state
  something the reader did not request.
- `404.html` exists in the artifact (closes ADV-003). Configure the origin to
  serve it **with status 404** for path misses. Its URLs are absolute, so it
  renders correctly at any depth. Local existence proves nothing about the
  origin: verify the miss behaviour with the §4 checks.

## 4. Verification against a live origin

```
curl -sI https://HOST/ | grep -iE 'frame-ancestors|strict-transport|nosniff|referrer|permissions'
curl -s -o /dev/null -w '%{http_code}\n' https://HOST/backup/newC3/epoch04-preimage.txt # expect 404
curl -s -o /dev/null -w '%{http_code}\n' https://HOST/backup/graphite-v2/index.html # expect 404
curl -s -o /dev/null -w '%{http_code}\n' https://HOST/CLAUDE.md                     # expect 404
curl -s -o /dev/null -w '%{http_code}\n' https://HOST/exception/                    # expect 404 (retired 2026-10-16)
curl -sI https://HOST/manifest.webmanifest | grep -i content-type                   # manifest+json
curl -s https://HOST/definitely-missing | grep -q "No record at this path"          # styled 404 body
curl -s -o /dev/null -w '%{http_code}\n' https://HOST/definitely-missing            # AND status 404
curl -s -o /dev/null -w '%{http_code} %{redirect_url}\n' http://HOST/                # 301 https://HOST/
```

The whole check is `tools/probe-origin.py` (committed 2026-10-18; it was a scratch script): every
`deploy.paths` file over http (301 to the same https path) and over https, byte for byte against a
`./deploy.sh` build of the admitted commit; `/` against `index.html`; the hidden paths (404, styled body);
MIME; a byte range on every film; the worker's generation; TLS; the `www` host; the headers on the root; the
referrer meta on every page as served. `./deploy.sh && python3 tools/probe-origin.py dist <out.json>`; exit 0
is PASS, and its observation is CY-ORIGIN-001's evidence. A request that fails its check leaves the very response it failed on beside
`<out.json>` (status, headers, body as received, curl's exit: `<out.json>.failure-*`), listed in the report as `failed_responses`.

## 5. Browser matrix — Chrome observed, WebKit residual

A Chrome 150 pass was executed against the **`dist/` artifact** (not the source
tree) driven over the DevTools Protocol: eight routes, service-worker lifecycle
with the origin genuinely killed, keyboard and focus, four viewport sizes,
rendered-colour contrast sampled across the whole descent, and every live
control. Each item below carries its status.

Chrome cannot certify WebKit. Items marked **WEBKIT-SPECIFIC** are the residual
and are the only reason this matrix is not closed.

### CHROME OBSERVED — PASS

| # | Check | Evidence |
|---|---|---|
| 1 | All 8 routes load from `dist/` | 0 console errors, 0 exceptions, 0 CSP violations, 0 failed loads, on first load and on hard reload |
| 2 | Network posture | one host contacted (`127.0.0.1:8200`), 19 distinct URLs, **0 external requests** |
| 3 | SRI is enforced on module scripts | negative control: one appended byte in `engine/trajectory-engine.js` → "Failed to find a valid digest in the 'integrity' attribute", module blocked |
| 4 | `runner.html` executes its four module scripts | all four report `type=module`; 33 PASS lines, 0 FAIL, `✓ 33 / 33 passed · exitCode 0`, `CytherEngine` present |
| 5 | The zero-test guard is honest under real failure | same negative control → `✕ 0 tests executed — the suite failed to load`, class `bad`. DEF-001 cannot silently return |
| 6 | Direct navigation and refresh on every route | title stable, no new console output on reload |
| 7 | Service worker installs and activates | scope `/`, state `activated`, cache name == build hash, 18 entries |
| 8 | REL-001 scenario reproduced and fixed | landed on `/index.html` only (`"/"` never cached — confirmed absent), **killed the server** (`curl` → 000), navigated to `/` → homepage rendered, `CLAIMS 10/10 HOLDING`. CDP offline emulation was not trusted: it does not appear to cover the worker's own fetches |
| 9 | Offline uncached path fails deliberately | Chrome network-error page, never the homepage |
| 10 | Offline subresources | `runner.html` offline → 33/33 |
| 11 | Update path | new build served → worker updated, old cache deleted, exactly one cache remains; offline root still works on the new generation |
| 12 | Skip link | first Tab on all 6 content pages → `a.skip-link` at (12,12), visible, accent focus ring |
| 13 | Heading outline | h1 → 7×h2 → 5×h3, **no level skips**, single h1 |
| 14 | Focus | every sampled control accepts focus; `:focus-visible` rule live |
| 15 | CSP is genuinely enforced | positive control: injected inline `<script>` blocked on both `index.html` (`script-src 'self'`) and `privacy.html` (`script-src 'none'`), violation logged |
| 16 | Claims recompute live | 10/10 HOLDING with real detail; instrument audit 1500 proposals / 7 admitted / **0 invalid** |
| 17 | Ledger | records, labels, `clear()` empties it, **does not survive reload**, `sessionStorage`/`localStorage` both empty — matches the privacy text exactly |
| 18 | Optics | all three modes set `body[data-optics]`, persist to `sessionStorage`, and drive `#world` opacity (1.00 / 0.72 / 0.51) |
| 19 | Hold-to-cross, three input modes | pointer hold, Enter keydown→keyup, and AT double-activation each cross and each record exactly one act |
| 20 | Fork → capture → reproduce → reset | drag forked to `−1.536 +2.006 −0.906 −0.660`; capture wrote `#d=0.000&m=…`; reloading that link reproduced the mark exactly with `LOCAL FORK — VISITOR FORK OF THE PUBLIC CHECKSUM`; reset restored canonical |
| 21 | Reduced motion | media matched, `scroll-behavior: auto`, claims 10/10, instrument synchronous, 0 console errors |
| 22 | Responsive | 390×844, 768×1024, 1024×768, 1440×900 — no horizontal overflow, no centre-column obstruction |
| 23 | Rendered contrast of every ink layer | worst **4.63:1** at d=0.90, sampled every 5% of the descent over elements actually in the viewport, ground = the real paint stack. CL-06c's model predicted a 4.51:1 floor and the rendered measurement agrees |

Four defects were found and fixed during this pass: the `runner.html` favicon
404; the `.env::before` bleed widening the mobile layout viewport to 421px; the
core-sample map covering body text at 390px; and the phase-material lists
having drifted apart, which left `.chrome`/`.strip`/`.optics button` on paper
backgrounds at depth and `.core .lbl` at 1.36:1 through the whole flip band.

### CHROME OBSERVED — FAIL

None outstanding.

### WEBKIT-SPECIFIC — STILL REQUIRES SAFARI

Run this as a **differential certification, not a second checklist.** Chrome has
already established the baseline; Safari's job is to answer two questions only:

1. Does WebKit disagree with Chromium?
2. If it does, is the disagreement a bug, a compatibility difference, or purely
   a rendering difference?

Anything Chrome already settled does not need re-running — record only divergence.

**Class A — release blockers.** These two can invalidate a claim the site makes
about itself, so they are mandatory Safari observations.

| # | Check | Why Chrome cannot settle it |
|---|---|---|
| W1 | *Retired 2026-10-16 with the engine's runner* (`backup/trajectory-engine/pages/runner.html`): inline `<script type="module">` under `script-src 'self' 'unsafe-inline'`. No served page has an inline module; the contact pages' one inline script is admitted by its hash | — |
| W2 | *Retired with the module front doors*: SRI on **module** fetches. The front door's scripts are classic `defer` scripts with SRI | — |

**Class B — platform behaviour.** Observed, but a platform-specific fallback
here would not invalidate the architecture.

| # | Check | Why Chrome cannot settle it |
|---|---|---|
| W3 | `mailto:` form submission actually opening a mail client | No mail client exists in headless Chrome. Chrome confirms only that the submit dispatches and is not CSP-blocked |
| W4 | `form-action 'self' mailto:` | Deliberately omitted (see the comment in `contact.html`). Decide it on Safari: add it, submit, and keep it only if the mail client still opens |
| W5 | *Retired with instrument-v1* (`backup/instrument-v1/`): continuous `font-weight` kinetics (`.thesis .g`, `[data-wave]`) | — |
| W6 | Service-worker and viewport behaviour where WebKit differs | Notably `100vh`/dynamic viewport on iOS Safari and WebKit's SW update timing |
| W7 | VoiceOver rotor announcement | The heading DOM is verified; how VoiceOver reads it is AT-specific |
| W8 | *Retired with instrument-v1*: plate rendering fidelity (`backdrop-filter` + `mask-composite`) | — |

#### SAFARI 27.0 OBSERVED (2026-08-05, safaridriver against the built artifact, commit ff20fa8)

Driven over WebDriver against `dist/` served on localhost, with a
tampered-byte negative control on a second port. Divergence from the Chrome
record: **none observed** in the automated set.

| # | Result |
|---|---|
| **W1** | **PASS.** `runner.html`'s inline module executes under the CSP: `✓ 33 / 33 passed · exitCode 0 · mutation-verified` in WebKit. |
| **W2** | **PASS, both directions.** Positive: all six SRI'd modules execute; `CLAIMS 10/10 HOLDING` computed live in WebKit. Negative: one byte appended to `engine/trajectory-engine.js` → the module is refused and the runner shows the honest `✕ 0 tests executed — the suite failed to load`. WebKit enforces integrity on module fetches. |
| W5 | **Partial.** Static weight rendering matches the model exactly (thesis glyphs at 250; `.sec-h` at 340 = core-phase 310 + at-rest 30). Pointer-driven kinetics remain a visual observation. |
| W6 | **PASS (macOS).** Service worker activates on localhost; exactly one cache, named `cytherai-substrate-87C2467252E7272A`. iOS dynamic-viewport behaviour not covered by this pass. |
| **W8** | **PASS by observation.** At depth (gauge ×2.42, 46%): phase-changed panels ground light ink, the flip membrane holds, masked envelopes composite, the plate renders behind, the minimap and reticle draw, and the strip prints `CANONICAL STATE · EPOCH 03 · 75D1:89D1 · ADMISSION VERIFIED`. Narrow-window census: exactly two visible fixed surfaces, no horizontal overflow. |

Remaining interactive: W3 (real `mailto:` handoff), W4 (form-action decision,
contingent on W3), W7 (VoiceOver), and the pointer-driven half of W5.
One environment observation, not a site defect: Safari's automatic Reader
engaged on the homepage at wide windows in the test profile — user-setting
controlled, content-neutral, worth one glance at launch.

### OWNER DECISION REQUIRED

| # | Item |
|---|---|
| ~~O1~~ | **CLOSED** — accent-state accessibility decision taken and implemented; see below. |
| O2 | The epoch-04 commitment — see gate item 4 below |
| O3 | The `PROVISIONAL` manifest values |
| O4 | At 390px the `.optics` control transiently covers a zone label as content scrolls behind it. Same bottom chrome band the spec docks the reader ledger into, and it clears on scroll — recorded, not changed |

#### O1 — CLOSED. What was measured, and what was decided

**The finding.** Accent-coloured text drops below AA in the mid-descent: worst
**2.14:1** at d=1.20. Verified **pre-existing, not a P8 regression** — the
pre-P8 tree (aaec088) fails at five sample depths against four now, and P8
improved the worst case from 1.88:1 to 2.49:1.

**The cause.** `BGS` and `ACCENTS` are both locked (§4.1) and their luminance
ramps *cross* in the middle of the descent: the ambient falls from light to
dark while the accent rises from #2036C7 to #7FA0FF. Where they meet, the
accent is not separable from anything derived from the ambient.

**What this rules out.** Moving state onto an accent-coloured rule or border
does **not** help. Measured as a non-text indicator against the 3:1 threshold
of WCAG 1.4.11, the accent still fails in the same band — 2.14:1 on panels at
d=1.20, and 1.34:1 against the raw ambient at d=1.50. The channel is the
problem, not the role it plays.

**What works.** Ink is the one channel already proven to hold at every depth
(CL-06 worst 8.27:1 at full strength). Three ink-drawn cues were prototyped in
Chrome and measured across the descent; all three pass both thresholds with
large margins, and none touches a locked token:

| Candidate | worst text | worst cue | verdict |
|---|---|---|---|
| shipped — accent text | 2.14:1 | 2.14:1 | both fail |
| **A** inverse fill (ink surface, counter-ink text) | 14.98:1 | 10.72:1 | **pass** |
| **B** ink text + 2px ink underline | 10.72:1 | 10.72:1 | **pass** |
| **C** ink text + enclosing ink hairline | 10.72:1 | 10.72:1 | **pass** |

**The decision has two halves, and only the first is settled by the above.**

1. *Selected-state controls* (`.optics button[aria-pressed="true"]`,
   `body.crossed .b-state`). The Constitution requires that accent **marks**
   state; it does not require that state be carried **solely** by
   accent-coloured text. Adopting A, B or C keeps the accent as a mark while
   the load-bearing cue becomes ink. Note the state is already exposed
   non-visually via `aria-pressed`.
2. *Accent-coloured prose* — roughly twenty rules (`.zone-label b`, `.gauge b`,
   `.legend .lv`, `td .mk`, `.m-v.ok`, `.ep .st`, `.eyebrow`, …). Here the
   words themselves are the content, so a non-colour cue cannot rescue them.
   Either those runs stop being accent-coloured (ink plus the weight they
   already carry), or the `ACCENTS` ramp changes — and the ramp is locked.

**Decision taken (owner, this review): B for state, ink + existing weight for prose.**

Implemented:

* Selected state on the optics control is now full-strength ink text plus a 2px
  ink underline — worst 10.72:1 at every depth, and the rule follows the ink
  phase (dark at the surface, light through the flip). `aria-pressed` already
  carried the state non-visually.
* Twenty accent text rules were measured across the whole descent, taking the
  minimum over **every** matching element (an earlier first-match-only scan
  wrongly cleared `.zone-label b`, `th.cy`, `td .mk` and `td.cy`). The fourteen
  that can appear inside the crossing band now carry ink, keeping the weight
  that already marked them; three transient ones (`.copied`, `.rl-log b`,
  `.bi-log .adm`) were forced on screen at d=1.08 to measure rather than assume,
  and also failed at 1.9:1.
* Six rules keep the accent because they provably never enter the band where
  they appear, each annotated in the stylesheet with its measured minimum:
  `.eyebrow` 7.60:1, `.rung .r-impl.disclosed` 4.78:1, `.sys .o-val` 5.60:1,
  `.bi-head b` 5.30:1, `.manifest .m-v.acc` 5.01:1, `footer a:hover` 7.90:1.
  These are safe by **position**, which a reflow can undo — re-run the scoped
  harness after any layout change.
* Accent retained on all 11 fill/border/hover-affordance uses. No locked token
  changed; `ACCENTS` and `BGS` are untouched.

Result: accent text below AA — **0 samples**. Ink layers unchanged at 4.63:1
worst. O1 is closed.

The most useful thing this produced is not the fix but the constraint it
exposed, which should govern any future colour work:

> **The accent ramp is not a universally usable contrast channel through the
> descent.** Because the locked background and accent luminance curves cross,
> turning accent text into an accent border merely moves the same failure from
> text contrast (1.4.3) to non-text contrast (1.4.11). Essential information
> belongs on the ink channel, which is proven at every depth.

#### N1 — accent borders (non-blocking interpretation item, tracked separately)

Two accent borders sit under 3:1 in the crossing band: `.path-featured` and
`#coreRect`. This is **not** a launch blocker, and it is not automatically a
violation: WCAG 1.4.11 applies where visual information is *required* to
identify a component or its state, or where a graphical object is *necessary*
to understand the content. A coloured border does not attract the 3:1 boundary
merely by existing, and W3C techniques are advisory examples rather than
mandatory implementations — compliance is with the success criterion's
functional requirement.

The deciding test: *remove the accent from the border. Is information lost that
identifies the object, its state, or the meaning of the graphic?*

Applied:

* **`.path-featured`** — each clearance card names itself in text (`PATH 1 ·
  OPEN`, `PATH 2 · QUALIFIED`, `PATH 3 · CONTROLLED`), carries its own heading,
  and two carry their own CTA. The accent border visually weights the middle
  path; it encodes no name or state not already written. **Supplemental.**
* **`#coreRect`** — the graphic is labelled `POSITION IN FORM`, and the gauge
  states `DEPTH nn%` continuously and unconditionally. The rectangle is a second
  rendering of a reading always available as text. **Supplemental.** Worth
  noting that the minimap does become less legible in the band, which is a
  quality observation rather than an information loss.

Both therefore pass as supplemental and the documented exception is defensible.
Re-apply the test if either card or the minimap ever becomes the sole carrier of
a state — that is the condition that would promote this to a blocker.

### ORIGIN DEPLOYMENT REQUIRED

| # | Item |
|---|---|
| D1 | The §1 response headers, `curl -sI` verified on the live origin |
| D2 | HSTS on the final domain only |
| D3 | MIME types per §2 |
| D4 | 404 behaviour per §3 |

## 5a. Promoted terminal exposure — Chrome observed, 2026-09-08

Build `B2F25BCB98E56EDC`, Chrome 141 headless (SwiftShader), device scale factor 1.
These are **browser observations**, not repository proofs; `tools/test-poster.py`
proves the offline half of the chain and exits nonzero on any breach.

| # | Check | Observed |
|---|---|---|
| P1 | Kernel equivalence — the browser's own kernel developed plate 0 at a 1200×600 frame and tonemapped it | terminal step 15; sha256 `86be0b3d…8d188df3`, **identical** to the offline producer under jsc and to the decoded shipped PNG. `decode(P) == R_N` holds in the browser. |
| P2 | Displayed plate vs promoted raster | Canvas 2D stores **premultiplied** alpha, so `getImageData` read-back deviates by up to 12 levels on 11.36% of samples — every pixel of the plate is partially transparent (0 fully opaque pixels) and unpremultiplying amplifies quantisation. Compared in premultiplied space, which is what the compositor stores and shows: **max \|Δ\| = 0 over every sample**, alpha exact. The displayed plate is byte-identical to the promoted raster; the read-back delta is an artefact of the read-back. |
| P3 | Swap at equivalence | The poster is removed in the same frame plate 0 reaches D_N. No intermediate state is drawn over it on first load. |
| P4 | No poster authority under FORK | Removed after first development; still removed after FORK + arrow nudges + Escape (status `LOCAL FORK`), and after REDEVELOP. Removal is permanent. |
| P5 | `noscript` | With JavaScript disabled the poster remains and is the page's canonical mark — a truthful static representation of the same terminal plate. Decorative inside `#world` (`aria-hidden`), consistent with the existing accessibility model: the page states in text everything the world shows. |
| P6 | Aspect window (JS disabled, so the poster is never removed) | `display:block` at 1440×900 (1.60), 1200×600 (2.00), 1024×768 (1.33); `display:none` at 390×844 (0.46) and 2560×1080 (2.37). Shown exactly where a `cover` fit is the exact crop the developed plate would show, and — because a `display:none` element's background is never fetched — never downloaded elsewhere. |
| P7 | Presentation architecture, A/B | **A** (poster → streamed development) composites the partial plate over the finished poster: at t+200–450 ms the mark reads darker and dirtier than its terminal state, then resolves — a visible finished→wrong→finished regression. **B** (shipped: poster → terminal canvas; REDEVELOP exposes the trajectory) is correct in every frame from t+200 ms. B is what ships. |


## 5b. CY-SEM-003 — composited reading ground, Chrome observed, 2026-09-09

Build `C27AD347DF88A823`, Chrome 141 headless (SwiftShader). Method: for every line box
of every reading element in view (`.thesis, .dek, .sec-h, .d-body, .law, .b-sub`,
obtained from a Range so multi-line elements are measured per line), the element's own
computed colour is composited over **each background pixel beneath that line** — the page
rendered with those elements hidden, so the ground is the real paint stack including
plate, envelope and panel material — and the WCAG 2.1 ratio is taken. This measures the
criterion WCAG actually states (text colour against background colour); antialiased glyph
pixels are not the criterion and are not used.

**This is a SAMPLED observation.** It licenses nothing about depths, viewports, optics
modes or states it did not visit. `CY-SEM-003` carries no receipt: the numbers below are
evidence for the owner to admit or reject, not a self-admitted verdict.

| viewport | stop | phase | lines | bg px | worst | p01 | median | % below 4.5 | worst element |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| 1440×900 | surface | surface | 60 | 306,938 | 2.51:1 | 5.62:1 | 12.07:1 | 0.23% | `.dek` |
| 1440×900 | definition | surface | 8 | 93,654 | 4.99:1 | 5.69:1 | 10.04:1 | 0.00% | `.d-body` |
| 1440×900 | architecture | surface | 2 | 51,894 | 5.96:1 | 6.18:1 | 9.41:1 | 0.00% | `.sec-h` |
| 1440×900 | measurement | flip | 2 | 40,392 | 10.82:1 | 10.82:1 | 11.29:1 | 0.00% | `.sec-h` |
| 1440×900 | clearance | flip | 2 | 65,286 | 12.57:1 | 12.71:1 | 13.35:1 | 0.00% | `.sec-h` |
| 1440×900 | floor | depth | 7 | 100,530 | 4.33:1 | 5.38:1 | 6.82:1 | 0.00% | `.law` |
| 1200×600 | surface | surface | 60 | 273,413 | 2.22:1 | 5.63:1 | 11.85:1 | 0.15% | `.dek` |
| 1200×600 | definition | surface | 8 | 88,020 | 5.22:1 | 5.83:1 | 9.61:1 | 0.00% | `.d-body` |
| 1200×600 | architecture | surface | 2 | 46,104 | 7.46:1 | 7.88:1 | 10.04:1 | 0.00% | `.sec-h` |
| 1200×600 | measurement | flip | 2 | 35,853 | 10.69:1 | 10.85:1 | 11.16:1 | 0.00% | `.sec-h` |
| 1200×600 | clearance | flip | 2 | 58,089 | 12.41:1 | 12.57:1 | 12.74:1 | 0.00% | `.sec-h` |
| 1200×600 | floor | flip | 7 | 91,074 | 3.73:1 | 4.62:1 | 6.21:1 | 0.50% | `.law` |
| 390×844 | surface | surface | 65 | 122,994 | 2.07:1 | 4.54:1 | 10.55:1 | 0.94% | `.dek` |
| 390×844 | definition | surface | 13 | 56,667 | 1.00:1 | 2.94:1 | 7.76:1 | 1.40% | `.d-body` |
| 390×844 | architecture | surface | 2 | 16,560 | 6.49:1 | 6.84:1 | 10.56:1 | 0.00% | `.sec-h` |
| 390×844 | measurement | flip | 2 | 12,870 | 10.69:1 | 10.69:1 | 10.69:1 | 0.00% | `.sec-h` |
| 390×844 | clearance | flip | 3 | 20,670 | 12.73:1 | 12.73:1 | 13.08:1 | 0.00% | `.sec-h` |
| 390×844 | floor | depth | 7 | 34,294 | 3.01:1 | 4.48:1 | 6.29:1 | 1.04% | `.law` |

**Reading: the obligation would FAIL as sampled.** Six of eighteen samples contain
background beneath text at less than 4.5:1, worst 1.00:1 — ink and ground identical — on
mobile `.d-body`. Everything in the flip and controlled strata is comfortable (10–13:1);
the exposure is on the pale surface paper and on the floor's `.law`.

**It is a pre-existing defect, widened by the tone change, not created by it.** The same
harness against `917bebf` (the build before `docs/audit/07`):

| sample | before · worst / % below | after · worst / % below |
|---|---|---|
| 1440×900 surface | 2.57:1 / 0.09% | 2.51:1 / 0.23% |
| 1440×900 floor | 4.75:1 / 0.00% | 4.33:1 / 0.00% |
| 390×844 surface | 2.10:1 / 0.32% | 2.07:1 / 0.94% |
| 390×844 definition | **1.00:1 / 1.41%** | **1.00:1 / 1.40%** |
| 390×844 floor | 3.55:1 / 0.08% | 3.01:1 / 1.04% |

(The 1200×600 rows of the earlier build are omitted: that run never reached a developed,
scrolled state, so its numbers are not comparable and are not reported as if they were.)

The worst values barely moved; the affected *area* grew. The structural cause is not the
tone curve: the legibility envelope (`.env`) wraps zone labels and section headings, and
the reading paragraphs — `.dek`, `.d-body`, `.law` — sit directly on the plate with no
density-conditioned ground at all. Lowering the gamma again would shrink the symptom and
leave the hole. Naming it is what `CY-SEM-003` is for; closing it is a change to the
reading exposure and is the owner's to direct.

## 5c. The drawing set — Chrome observed, 2026-09-16

Build `EF57500CC99E3711`, the artifact `dist/` served as an origin root, HeadlessChrome 152
over CDP (`vaic/evidence/current-browser-observations.v0.json#canonical_settle_EF57500CC99E3711`
and `#epoch_reproduction_EF57500CC99E3711`; the receipts bind CY-SEM-001/002 in
`vaic/cytherai-obligations.v1.json`).

| Viewport | Settle | Three samples | Checksum sites | External requests | Console errors | Horizontal overflow | Offline reload through the worker |
|---|---:|---|---|---|---:|---|---|
| 1440×900 | 6.2 s | `CLAIMS 11/11 HOLDING` ×3 | 9 / 9 equal the derivation | 0 of 8 | 0 | none | same build, 11/11 |
| 390×844 | 5.6 s | ×3 | 9 / 9 | 0 of 8 | 0 | none | same build, 11/11 |
| 320×844 | 5.1 s | ×3 | 9 / 9 | 0 of 8 | 0 | none | same build, 11/11 |
| 1440×900 · reduced motion | 1.5 s | ×3 | 9 / 9 | 0 of 8 | 0 | none | — |

Also observed: the worker installs one build (`caches.keys()` is exactly
`cytherai-substrate-EF57500CC99E3711`, the page is controlled on first load); DS-04 finds
the redrawn seal pixel-identical to the stamped one on all seven title blocks; DS-01's
serial equals the parameters; CL-03 re-derives the three admissions and the revisions list
prints every epoch's checksum; FIG. 1 settles on `PRG-446DF7E6 · PROGRAM 3 OF 7 · LARGEST
ADMITTED` (the object `tools/test-drawing-set.js` pins); the keyboard edge (ArrowUp ×3 →
ARG RANGE, back to −3 → admitted, Enter → `PRG-F8FD3FB1` is the drawing, DS-05 restated)
matches the pinned limits; Sheet 7 discloses `9 OWED · 10 SUPERSEDED`.

**Open, named:**

- Safari/WebKit, VoiceOver, a physical phone, 120 Hz scrolling — the owner's observations,
  as before; append-only, and admission does not wait on them.
- CY-ORIGIN-001 on GitHub Pages: §7.

**Addendum, build `9236E6A692F915D4` (2026-09-17).** Two changes after an outside read of
the live set: every title block carries a seven-link sheet index (`#s1`–`#s7`, the current
sheet marked `aria-current`) so a visitor landing mid-set can cross it — drawing sets have
one; and the FIG. 1 edge handle's hit area is a 28 px `::after` around the unchanged 14 px
mark, with the four text controls under the figure lifted to 24 px (WCAG 2.5.8), pinned by
`tools/test-site.py`. The same bounded observation re-ran against the artifact as an origin
root — 1440×900 / 390×844 / 320×844 / reduced motion, three samples `CLAIMS 11/11 HOLDING`
each, 9/9 checksum sites, 0 external requests, 0 console errors, no overflow, offline reload
through the worker on the same build — plus: clicking `5` from sheet 1 lands sheet 5 at the
top; `elementFromPoint` 12 px from the handle's centre hits the handle in all four
directions. CY-SEM-001/002 re-bound (`#canonical_settle_9236E6A692F915D4`,
`#epoch_reproduction_9236E6A692F915D4`). Safari/WebKit, VoiceOver, a physical phone and
120 Hz remain the owner's.

## 5d. THE UNHAPPENED — Chrome observed, 2026-10-04

Build `33EF803E25246693`, the artifact `dist/` served as an origin root, HeadlessChrome 154
over CDP (`vaic/evidence/current-browser-observations.v0.json#unhappened_settle_33EF803E25246693`
and `#reading_ink_33EF803E25246693`; the receipts bind CY-TEMP-001 and CY-SEM-003 in
`vaic/cytherai-obligations.v2.json`). Frame requests are counted by wrapping
`requestAnimationFrame` before any page script; reading ink is measured against the ground
actually composited beneath it — the frame loop frozen, one capture with every glyph's fill
transparent (the ground), one with every fill magenta (glyph support) — at every
glyph-support pixel, one sample per section.

| Profile | Settle after the end | Frames in 3 s once settled | Scroll wakes, resettles | Reading-ink elements · worst | External requests | Console errors | Horizontal overflow | Offline reload through the worker |
|---|---:|---:|---|---|---|---:|---|---|
| 1440×900 | 2.31 s | 0 | yes | 142 · worst 5.01:1 | 0 of 22 | 0 | none | same build |
| 390×844 · dpr 3 | 1.79 s | 0 | yes | 132 · worst 4.85:1 | 0 of 22 | 0 | none | same build |
| 320×844 · dpr 2 | 1.54 s | 0 | yes | 132 · worst 4.83:1 | 0 of 22 | 0 | none | — |
| 1440×900 · reduced motion | 1.03 s | 0 | yes | 142 · worst 5.01:1 | 0 of 11 | 0 | none | — |
| 1440×900 · no WebGL | 0.0 s | 0 | yes | 61 · worst 5.24:1 | 0 of 11 | 0 | none | — |

Also observed: the four modules execute under SRI; the worker installs exactly one build
(`caches.keys()` is `cytherai-substrate-33EF803E25246693`) and controls the page after a
reload; with the server stopped, a reload renders the same build from the worker. The two
`data-m` marks print `0.00%` and `10.00%`, equal to `CytherManifest.project`, none outlined;
every claim renders with its condition and source. The opening runs once (≈4.4 s) and is
skipped under reduced motion and without WebGL. A forged `#trace=00000003.5.DEADBEEF` is
refused (`#unsent`); a press-and-drag on the glass produces `#trace=D7CF8F5E.1.7A60A047`
within 1.8 s, the link replays in a fresh page, and its receipt is carried to the end as
*sent to you · TRACE-1*.

**Fixed before this build, named here so the record is not more optimistic by omission.**
The first run of the harness (build `82B60586F9858C49`, a provisional candidate never
committed) measured the white law line inside the pane at 1.13–1.67:1 at its worst glyph
pixels (medians 1.2–3.2:1) on every profile, the HUD's quiet ink at 4.11:1 on desktop and
down to 1.79:1 over the pane's interior, and a bead behind *Most proposals* at 3.72:1 where
the left scrim had already faded. The law now reads in ink on a soft paper veil
(and, without WebGL, in the copy column), the HUD is `--ink2` over a bottom band of the scrim,
and the scrim keeps ≥ .46 of paper across the whole copy column. The HUD also printed
"1 proposed operations"; it now agrees in number.

**Release candidate, build `D215BA534299A451` (2026-10-04).** The review of the acceptance moment and the
release checks, against the same harness extended (`#unhappened_settle_D215BA534299A451`,
`#reading_ink_D215BA534299A451`; receipts on CY-TEMP-001 and CY-SEM-003):

| Profile | Settle | Frames in 3 s once settled | Reading-ink elements · worst | External requests | Console errors | Offline reload |
|---|---:|---:|---|---|---:|---|
| 1440×900 | 1.8 s | 0 | 143 · worst 5.01:1 | 0 of 22 | 0 | same build |
| 390×844 · dpr 3 | 1.54 s | 0 | 133 · worst 4.85:1 | 0 of 22 | 0 | same build |
| 320×844 · dpr 2 | 1.54 s | 0 | 133 · worst 4.83:1 | 0 of 22 | 0 | — |
| 1440×900 · reduced motion | 1.03 s | 0 | 143 · worst 5.01:1 | 0 of 11 | 0 | — |
| 1440×900 · no WebGL | 0.0 s | 0 | 122 · worst 5.24:1 | 0 of 11 | 0 | — |

- **Acceptance.** Scene 3 thins the rain, watches one proposer at a fixed place, recedes the
  pane's memory and follows that proposer's next real accepted step from strike to vertex.
  The black candidates were invisible before this build in every scene: their lines wrote no
  distance, so depth of field blurred them as if they lay at the floor behind them. They now
  render as v4 intended, black under the pane. Copy: *An accepted step is not yet an admitted
  program.* Whether a stranger reads it so is §5e, not a harness.
- **Without a mouse.** Keyboard: 20 stops, every one with a focus ring and fully visible (a
  focused section scrolls to its centre), the studio last; ← reads *REFUSED · AXIS ORDER · t…*, ↑ reads
  *ADMITTED · PRG-354F2E1…*, through `#receipt` (`role="status"`); Esc clears. Touch (390×844): a tap on a trace
  reads the same receipt the keys do and proposes nothing; a drag on the glass proposes.
- **200% zoom.** 720×450 and 640×360 CSS px: no copy clipped in any section, no overflow (the
  first run found four sections clipped at 640×360; a short-viewport rule fixed them).
- **No WebGL.** The cover is captioned with the three relations; the law reads in the copy
  column; reading ink ≥ 5.24:1 including the captions.
- **The artifact.** 9 pages, 33 local references, none broken; every film, CV, deck and
  image answers.
- **Upgrade from the live site.** A visitor holding the live build (`9236E6A692F915D4`, `0c839ac adii: full names and CVs`, its worker
  and cache): the first load after this build is deployed is still the old build from its
  cache; the new worker installs in 2.0 s, the old cache is deleted, and the next load is
  `D215BA534299A451` with every module executing and no console error.
- **Referrer.** Every page now withholds the referrer itself (`no-referrer`), the one §1
  header GitHub Pages cannot send and a page can.

**Open, named:** CY-TEMP-002 (the three transitions, human-reviewed) and CY-ORIGIN-001 (§7)
are NOT_EVALUATED; Safari/WebKit, VoiceOver, a physical phone, 200% zoom and 120 Hz
scrolling remain the owner's.

## 5g. Hardening pass — iOS Simulator, long sessions, weak devices, 2026-10-04

The concept frozen; one production-engineering pass. Build `A93820E17D59245C` (Chrome battery
§5d-style, receipts on CY-SEM-003 and CY-TEMP-001; `vaic/evidence/current-browser-observations.v0.json#hardening_A93820E17D59245C`
for everything below, each part naming the build it was measured on). iOS WebKit was run in
the iOS 26.5 Simulator (Xcode 27.0: iPhone 17, 17e, 17 Pro Max, Air) against a test copy of the
artifact that differs only by an injected diagnostics script and `connect-src 'self'`.

**Found and fixed.**

- **iOS startup was blank for seconds.** Shader compilation blocked the page: on a cold iPhone
  17 Pro Max the scene program's link alone took 2.4 s, first paint came at 6.5 s and the copy at
  11.6 s. The nine programs now compile on the driver's threads
  (`KHR_parallel_shader_compile`, available in WebKit and Chrome) and are queried only when
  finished; past 600 ms the opening is given up so initialisation never poses as silence; the
  canvas stays invisible until its first frame. Cold iPhone Air: first paint 2.6 s, copy 3.5 s,
  studio 4.2 s (simulator launch included). Chrome: first studio frame at 79 ms.
- **A returning iOS reader could get a dead page at every deploy.** Safari checks for the
  worker update at the navigation itself; a new worker that skipped waiting took over the
  previous-build page mid-load and answered its module requests with the new bytes, which then
  failed SRI. Two worker-side fixes were tried and rejected on evidence: serving by
  `request.integrity` (Safari sends an empty one for a parser-inserted deferred script) and
  serving pages open at activation from the previous cache (failed with differing module
  bytes). The fix is the standard one: a new worker waits, and a page whose modules have all run
  lets it in (`take-over`). With module bytes differing between builds, the old policy lost 3 of
  6 first visits; the waiting policy kept 9 of 9, every reload running. Cost: a tab holding a
  page from before this build stays on that build across reloads and moves on in its next
  session (Chrome, observed: reload = old build, next session = new, no error). The live build's
  own upgrade (from the drawing set) went through the old policy.
- **If the scripts never run, the copy now shows anyway**: the opening's hiding unveils itself
  after 6 s (CSS).
- **The HUD covered the copy on short iPhones** once "Your proposer" appeared under Safari's
  toolbar. The copy now clears the HUD at its measured height and pins to `100svh`; zero
  overlaps since, on every device and section.
- **A weak or software GPU ran a slideshow** (3–8 fps, frames to 965 ms). The governor now judges
  by the second, steps resolution down within seconds, and a device still under ~11 fps at the
  lowest resolution gets the paper cover (`starve()`), which reads as intended.
- **An unattended tab never rested**, and after ~48,000 refusals the pane's memory saturated
  into a solid cobalt field. After two minutes without input the rain now stops and the page
  rests; any input brings it back.
- **A tap on the glass made a proposal**, so a thumb landing to scroll could seed one. Only a
  drag proposes now; a tap reads.
- **Headings** now carry their system's name for assistive technology.

**Measured and left alone.** Frame times are flat: Chrome p99 ≤ 18.6 ms in every minute of a
20-minute session (57,723 operations, 204 programs, no frame over 33 ms), p99 18.3 ms and worst
29.5 ms in the 1.5 s after each of 184 admissions, 18.2 ms while hovering receipts over an
8,000-trace history; iOS Simulator ≈ 60 fps per scene, p99 17–23 ms. The JS heap moves between
7 and 30 MB with no trend; listeners stay at 11. The 6,000-cell prism cap holds about 565
programs (about an hour of continuous heavy rain). With the CPU slowed 6× Chrome still holds
p99 18.3 ms. The accessibility tree: one h1 and eight h2 in order, banner/navigation/main, all
20 interactive elements named, every factual statement present as text, the receipt region
polite.

**Addendum, build `8E49D942927C5361`: scene 3 on phones.** Reported by the owner: the accepted
step in *Only the valid crosses* did not show on a phone. Its close camera was tuned on desktop;
a portrait phone sees about a third of the width, and the phone's upward lens shift put the
watched place at the top edge, under the header, with the middle of the screen empty. Scene 3
now has a phone framing (further back, the place lowered into the open middle), and short wide
screens (a phone on its side) keep the desktop veil so the studio stays visible beside the
copy; only short narrow ones (200% zoom) are veiled whole. Observed: the candidate, its beads
and receipts in frame at 390×844, 320×700, 844×390 and on the iPhone 17e simulator (390×699);
reading ink ≥ 4.88:1 in every profile, 5.07:1 in landscape and 5.05:1 at 1280×520; the full
battery green (`#unhappened_settle_8E49D942927C5361`, `#reading_ink_8E49D942927C5361`).

**Still the owner's.** A physical iPhone (thermal throttling, real GPU, touch feel, Low Power
Mode, rotation), Safari on macOS (its automation is off on this Mac), VoiceOver, 120 Hz. There is
no sound to check: production has none.

## 5h. THE EXCEPTION — published as an experiment, 2026-10-04

`exception/` ships beside the front door and does not replace it; the homepage links it from
the nav ("Try it"), its closing section ("Would you let it happen? →") and its footer. Two
encounters: *Draw* releases a drawing to this site's real boundary engine (refused at operation
6, CROSSES; the alternative admitted, kernel-verified, `PRG-9FD9BC52`), and *Correct* holds a
number against evidence as a labelled illustration with constructed figures. Execute and Record
are parked until each has a defensible case.

**Status, stated plainly: understanding has not been tested.** No unfamiliar reader has used it
yet. The test stays optional and does not gate the release; when it is run (pick either
encounter, note whether they try the other unprompted, then ask "What does CytherAI build?"),
its answers are recorded here verbatim with the build they saw.

Build `5627D34CD6B86545`: both encounters run from the served path under SRI on desktop and
phone with no console error and nothing off-site; the homepage battery green with the new links
(reading ink ≥ 4.88:1 over 150 elements on desktop, "Try it" in the tab order, 10 pages and 35
local references resolving, none broken).

## 5i. The film — Chrome observed, 2026-10-12

Build `B068554A3A562886`, the artifact `dist/` served as an origin root by a static server that
answers byte ranges (as GitHub Pages does; `python3 -m http.server` does not, and a film cannot
seek there), HeadlessChrome 155 over CDP
(`vaic/evidence/current-browser-observations.v0.json#reading_ink_B068554A3A562886` and
`#film_settle_B068554A3A562886`; the receipts bind CY-SEM-003 and CY-TEMP-001 in
`vaic/cytherai-obligations.v3.json`). Reading ink: the film held at twelve declared seconds
(every seek confirmed to land, or the run stops), the still state and each section in view;
one capture with every glyph's fill transparent (the ground actually composited beneath it,
darkening and text-shadow included), one with every fill magenta (glyph support), WCAG 2.1
contrast at every glyph-support pixel. Settling: frame requests and timer callbacks counted
from before any page script, and the media playing, for 3 s once the film and every sequence
have ended.

| Profile | Film to still | Frames · timers · media in 3 s once settled | A sequence scrolled back plays, then resettles | Reading-ink elements · worst | External requests | Console errors | Horizontal overflow |
|---|---:|---|---|---|---|---:|---|
| 1440×900 | 11.35 s | 0 · 0 · 0 | yes | 134 · worst 5.17:1 | 0 of 17 | 0 | none |
| 390×844 · dpr 3 | 11.1 s | 0 · 0 · 0 | yes | 128 · worst 4.81:1 | 0 of 16 | 0 | none |
| 320×844 · dpr 2 | 11.1 s | 0 · 0 · 0 | yes | 126 · worst 4.75:1 | 0 of 16 | 0 | none |
| 1440×900 · reduced motion | at once | 0 · 0 · 0 | posters held, by design | — | 0 of 13 | 0 | none |

Also observed: the worker installs exactly one build (`caches.keys()` is
`cytherai-substrate-B068554A3A562886`) and controls the page after a reload; with the server
stopped, a reload renders the same build from the worker, in the still state, the statement
visible over the cached final composition, all three fonts loaded, and no console error
besides the unreachable film. Each sequence played when it came into view; the statement,
its links and Replay stand at the end; the page names no film that does not ship.

**Fixed before this build, named here so the record is not more optimistic by omission.** The
first measurement (on the study, the same day) found seven elements below 4.5:1 over bright
film: the header on phones (to 1.12:1), the conceptual-visualization line (to 1.0:1) and
Replay (2.21:1) along the film's lower edge, and the principle over the final composition (to
1.24:1). Localized darkening under the header, along the lower edge, behind Replay and behind
the principle fixed them; the captions and the statement already held. An earlier run of the
probe against a server without byte ranges never sought the film, so its captions were
measured over the opening frame only; it is not evidence. A reviewer also found the phone
document 479 px wide (a caption's darkening reached past the screen) while the harness
reported no overflow: it compared the width with `innerWidth`, which mobile emulation widens
to the content. The film section now clips its decoration, and every overflow figure here is
measured against the emulated width.

**The live origin (2026-10-12, after publishing).** CY-ORIGIN-001 PASS
(`#origin_closure_B068554A3A562886`): 53 of 53 served paths redirect from http to the same
https path and serve bytes identical to the artifact; every hidden path (THE UNHAPPENED's
snapshot and modules, the render scripts and the study included) is 404 with the styled body;
every film answers a byte range (206); the worker is `cytherai-substrate-B068554A3A562886`;
the header absences are exactly the limits accepted in §7. The film suite against
`https://cytherai.com/` passed on desktop and phone. On the first, cold-CDN fetch the phone's
vertical film started about 4 s after load and played slower than real time while it
buffered (it ended about 15 s after load); its sentences stayed in step with it, and the
replay ran at full speed. A mid-film stall is not covered by `GUARD`, which only gives way
when the film has not started: a refinement to weigh, not a defect against any obligation.

**Open, named:** Safari/WebKit muted inline autoplay, a physical phone (including iOS Low Power Mode, which
refuses autoplay and must show the still state), VoiceOver and a slow real network remain the
owner's (§5f). No unfamiliar viewer has yet been asked to say what the film shows.

## 5j. The stall fallback, the film's social card and a production audit — 2026-10-13

Build `7384EF28FD9CCBCB`, `dist/` served as an origin root with byte ranges, HeadlessChrome 155.0.8059.40 over CDP unless
stated (`vaic/evidence/current-browser-observations.v0.json#film_stall_7384EF28FD9CCBCB`,
`#film_settle_7384EF28FD9CCBCB`, `#reading_ink_7384EF28FD9CCBCB`, `#production_audit_7384EF28FD9CCBCB`).

**A film that starts and then stalls.** A reviewer read in `js/film.js` that the startup guard was cleared once playback
began and nothing handled a later stall; the live build confirmed it (§5i: the phone film stopped at 0.5 s on a cold CDN).
The film now gives way to its final composition and the whole statement when it stops advancing for `STALL` (2 s) while
the page is visible; it drops its source, so its poster stands and a late download cannot pull the visitor back; Replay
stays theirs. The sequences rest on their posters the same way. A test server that starves one file part way
(`stallserve.py`) showed, against the live build `B068554A3A562886` first, the failure: the film held a frame at 3.72 s
with its caption and no statement for as long as it was watched, the sequence held a frame at 1.42 s. Against this build:

| Case | Stopped advancing | Gave way | Then |
|---|---:|---:|---|
| The film starves at 35% (bytes released at 14 s) | 3.64 s | 5.45 s | the poster and the statement, 0 timers in 3 s, still after the bytes arrive; Replay plays the film |
| A sequence starves at 30% | 1.29 s | 3.6 s | rests on its poster, stays so scrolled away and back, 0 timers |
| The film starves while the page is hidden | — | 2.07 s after the page is visible | nothing while hidden (4 s) |

A screenshot of the first build of the fix caught the stopped caption fading out under the statement; captions now leave
without a fade once the page is still. A first settling run then counted one timer callback after a replayed sequence:
the sequences' watch noticed on its next 250 ms tick that nothing played. It now stops on the last pause or end, and the
page settles with its media (0 frames, 0 timers, 0 playing media in four profiles). Reading ink across 388 element samples,
worst 4.75:1; the probe holds the film at its declared seconds by reporting the page hidden, whose time the stall rule
does not count.

**The phone on Chrome's throttling presets** (390×844, worker bypassed, cache disabled):

| Connection | First sentence | What the visitor gets | Still at |
|---|---:|---|---:|
| Fast 4G | 1.31 | the whole film | 12.74 s |
| Slow 4G | — | the final composition and the statement, no film | 3.36 s |
| 3G | — | the final composition and the statement, no film | 4.12 s |

Below about 5 Mbit/s the vertical film cannot keep pace with real time (7.4 MB over 12 s); those visitors get the message
within about four seconds rather than a stuttering film.

**The social card** is now the film's last frame with its statement (`tools/render-og-film.py`, `assets/og/og-card.png`,
IMG-008, ILLUSTRATIVE); the orbit plate it replaced is `backup/og-card-v1/` with its receipt. Every page that names it
asks X for the large card (`twitter:card`); X's own markup documentation answered HTTP 402 and was not read.

**Audit, the same build.**
- iOS Safari 26.5 (Simulator, iPhone 16 Pro Max, an instrumented test copy reporting to a local server): the vertical film
  autoplays muted and inline, each sentence in its window, still at 12 s, no error; the sequences play in view and hold.
  The wordmark's ✳ rendered as a green colour-emoji tile; U+FE0E now asks for the text glyph, and it renders warm.
- A returning visitor (the live build's worker in place, then this build, `js/film.js` bytes differing): in Chrome and in
  iOS Safari the next load is the old build intact from its worker, the one after is this build, its script runs, no error.
- Accessibility: the statement, the page's only `h1`, was absent from the accessibility tree for the film's first 11 s;
  it is present from the start now, its links waiting for it. The silent film had no text alternative (WCAG 2.1 1.2.1);
  a screen-reader-only paragraph describes it and carries its three sentences. Twelve Tab stops, each visible and outlined.
- 200% zoom (720×450, 640×360), a phone on its side (844×390) and a small phone (320×568): no overflow, nothing outside the
  viewport, no overlap.
- `manifest.webmanifest` carried the light theme and background colours; both are `#07070a`.

**The live origin (2026-10-13, after publishing).** CY-ORIGIN-001 PASS (`#origin_closure_7384EF28FD9CCBCB`): 53 of 53 served paths redirect from http and serve the artifact's bytes (the new social card included); every hidden path is 404 with the styled body (the retired card and the render scripts included); every film answers a byte range; the worker is `cytherai-substrate-7384EF28FD9CCBCB`. Release CERTIFIED.

**Open, named:** macOS Safari (`safaridriver` needs the owner's admin password), a physical phone (Low Power Mode refuses
autoplay; the still state is built for it), VoiceOver as heard, and a first-time viewer.

## 5k. The Cyther Seal — 2026-10-13

Build `D163C64D2D9485FE` (`#seal_adoption_D163C64D2D9485FE`, `#reading_ink_D163C64D2D9485FE`,
`#film_settle_D163C64D2D9485FE`). The owner adopted the seal identity (`cyther-seal-identity.html`, a draft) and asked
for "whatever version is more aligned with the whole website". The primary lockup was chosen: the solid seal, in the
site's own ink and ground, left of the wordmark, in place of the ✳. The draft's "inline · replaces the asterisk" lockup
paints the whole seal warm, which its own colour rule forbids ("never the colour of the whole seal on ground"); warm
stays the site's accent for labels and the film's current.

- **Computed, not drawn.** The identity's published Python, its in-page JavaScript and `tools/render-seal.py` give the
  same path from SHA-256("CytherAI"): 77 proposals, 29 admitted, 48 refused, 30 of 36 cells. The script refuses to run if
  its path ever differs from the published one; `tools/test-site.py` requires every inline seal (the front door, six
  subpages, the card) to equal the computed one, and catches a one-cell move.
- **Where it is.** The front door's header (pixel-fitted, 26 px), the cold-paper subpages' nav (16 px, paper ink), the
  social card (34 px), the favicon (the 32-unit fitted seal) and the app icons (180, 192, 512 and a maskable 512 whose
  path stays inside the central 80% circle). The orbit icon family and its generator are retired to `backup/icon-v1/`.
- **Found before this build.** The first candidate set the header link as a flex row with a gap, which split the
  wordmark into "cyther ai"; the gap is the seal's own margin now.
- **Unchanged behaviour, re-observed.** Reading ink across 349 element samples, worst 4.75:1; 0 frames, timers or
  playing media once settled in four profiles; the stall fallback passes its three cases.
- **The live origin.** CY-ORIGIN-001 PASS (`#origin_closure_D163C64D2D9485FE`): 54 of 54 served paths redirect from http and serve the artifact's bytes (the maskable icon included); every hidden path is 404 (the retired icons and the seal's generator included). Release CERTIFIED.
- **iOS Safari.** On the iOS 26.5 Simulator (iPhone 16 Pro Max) the seal renders crisp on the front door and on the cold-paper brief; the film plays and settles, no error. One run of the Chrome playback suite logged a single connection reset from the local test server; a re-run was clean in every scenario.

## 5l. The sequences on a phone — 2026-10-13

Build `C9EF337977140EDC` (`#sequence_warmup_C9EF337977140EDC`, `#reading_ink_C9EF337977140EDC`,
`#film_settle_C9EF337977140EDC`). The owner saw ADII's and CytherCAD's sequences frozen on a phone while AWC-OS's
played. Chrome, even throttled to Slow 4G, played all three; iOS Safari did not, and the reason is how it loads video: it
downloads a clip only once asked to play it, and buffers all of it before the first frame moves. A sequence asked on
arrival therefore sat on its poster, which is its last frame, for the whole download, and the live build's start limit
could abandon it for good. At 1.8 Mbit/s (an instrumented test copy in the iOS Simulator, iOS 26.5 on an iPhone 16 Pro Max
image, the sequences rate-limited by the test server, the page scrolled by script at 16, 23 and 31 s; this is simulator
evidence, not a physical iPhone's):

| Sequence | Size | Live build `D163C64D2D9485FE`: still for | This build: playing after |
|---|---:|---:|---:|
| ADII | 0.72 MB | 3.5 s | 0.1 s |
| AWC-OS | 0.59 MB | 2.5 s | 0.2 s |
| CytherCAD | 0.72 MB | 3.1 s | 0.2 s |

Once the film is still, the three are warmed in turn: each is started muted off screen and paused as it plays, and the
next waits until the last is wholly buffered. (That did not keep a sequence being watched off a link shared with one
warming, as this section first said: a sequence arriving in view loaded beside the clip warming, and beside one scrolled
past mid-download. A reviewer found it; §5m.) A
slow start is never a failure; a sequence that has moved and then stalls rests on its poster and tries again on its next
arrival. Two attempts were discarded on the way: an early-download hint, which iOS ignored, and warming without waiting,
which slowed the watched sequence on Slow 4G. Chrome on Slow 4G now plays all three through, scrolled to during the film or
after it. Reading ink across 349 element samples, worst 4.75:1; 0 frames, timers or playing media once settled.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_C9EF337977140EDC`), 54 of 54 served paths matching the artifact. Release CERTIFIED.

## 5m. One download at a time — 2026-10-13

Build `E7D99F9F08D3BC89` (`#sequence_download_slot_E7D99F9F08D3BC89`, `#reading_ink_E7D99F9F08D3BC89`,
`#film_settle_E7D99F9F08D3BC89`). A reviewer read in `js/film.js` that a sequence arriving in view loaded and played on its
own, outside the warm-up queue, so two downloads could overlap and §5l's "never shares a slow link" was too broad. A
probe that records, every 100 ms, each moment two or more sequences hold a source not yet wholly buffered confirmed it
on the live build, and found a second path: a sequence scrolled past mid-download kept downloading beside the next.

The sequences now share one download slot. A sequence arriving in view takes it from a clip warming off screen, which
drops its download and goes back in the queue; it never takes it from another sequence in view, and waits behind it.
A free slot goes first to a sequence in view still waiting, then to the next to warm. The film is outside the queue: a
sequence scrolled to while the film is still loading downloads beside it.

**Chrome, Slow 4G** (Chrome's preset caps the whole link; cache disabled, worker bypassed; seconds after arrival):

| Scenario | Live build `C9EF337977140EDC` | This build |
|---|---|---|
| Phone, straight to CytherCAD as the warm-up begins | 2 downloading at once; first frame 1.29 s, ended 8.23 s | 1; 1.04 s, ended 6.97 s |
| Phone, past ADII and AWC-OS (0.6 s each) to CytherCAD | 3 at once; first frame 1.28 s, 4.9 of 6 s in 9 s, never ended | 1; 0.51 s, ended 6.7 s |
| Desktop 1440×900, ADII and AWC-OS both in view | 2 at once; ADII 1.03 → 8.76 s, AWC-OS 1.55 → 8.76 s | 1; ADII 1.03 → 7.23 s, AWC-OS waits: 5.69 → 11.61 s |
| Phone, each system after the film | — | 1; ADII 0.52, AWC-OS 0.26, CytherCAD 0.26 s, each ended |
| Phone, ADII 4 s after load, then on | — | 1; 0.26, 0.25, 0.25 s, each ended |

The cost is named: with two sequences in view on a slow link, the second now waits for the first (AWC-OS began at 5.7 s
rather than 1.6 s) while the first plays at its own pace instead of both sharing the link and stuttering. On a fast link
a clip of 0.6–0.7 MB arrives in a fraction of a second and the wait does not show.

**iOS Simulator** (iOS 26.5, an iPhone 16 Pro Max image; an instrumented test copy, the sequences served at 225 KB/s in
all, one link shared by every download; the page scrolled by script; simulator evidence, not a physical iPhone's):

| Walk | Live build `C9EF337977140EDC` | This build |
|---|---|---|
| Each system after the film (in view at 16, 23, 31 s) | playing 0.1, 0.2, 0.2 s after arrival | 0.1, 0.2, 0.2 s |
| Straight to CytherCAD at 13 s, as the warm-up begins; then ADII, AWC-OS | CytherCAD playing after 6.6 s, sharing the link with the warm-up, and not ended 11 s after arrival; the others 0.2 s | CytherCAD after 3.6 s, alone (iOS downloads a cold clip whole before it moves: 0.72 MB at 1.8 Mbit/s), ended at 22.7 s; the others 0.2 s |

Runs were discarded on the way, none admitted: a shell loop that passed no arguments opened a broken address in the
simulator during two runs; a tab left by one batch posted into the next one's log; a port reused from an earlier upgrade
test was still controlled by that test's service worker, which served an old build in place of the copy under test. Each
run now quits Safari first, takes a port never used before, and counts only the page it opened and the build it served.

**Unchanged behaviour, re-observed.** The stall fallback passes its three cases: the film starved at 35% gives way 2.0 s
after it stops; a starved sequence rests on its poster within `STALL` + 1.5 s at each of two arrivals, with 0 timer
callbacks once everything has stopped; the film starved while the page is hidden gives way 2.04 s after it is shown.
Settling: 0 frames, timers or playing media once still in four profiles; the worker caches exactly this build and serves
it with the server stopped. Reading ink across 349 element samples, worst 4.75:1. The playback suite (desktop, phone,
reduced motion, a refused play, a play that never starts) behaves as before. Accessibility and zoom were not re-run: no
markup or style changed.

**Open, named:** a physical iPhone (its radio, Low Power Mode, memory and thermal limits). Every iOS figure in §5l and here
is the Simulator's.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_E7D99F9F08D3BC89`), 54 of 54 served paths matching the artifact. Release CERTIFIED.

## 5n. The film on a real connection — 2026-10-13

Build `3C3C51BEDEAB3A59` (`#film_delivery_3C3C51BEDEAB3A59`, `#reading_ink_3C3C51BEDEAB3A59`,
`#film_settle_3C3C51BEDEAB3A59`). The owner reported that the film did not play in Safari or on an iPhone. The live
site in the iOS Simulator showed the same: the page gave way to the final composition and the statement without the
film ever moving. The cause was the films' weight against the link, not this morning's sequence change (the film's code
did not move):

- **The link.** From the owner's network the origin delivered a film at 3.9 to 9.5 Mbit/s on one connection and about
  6.8 Mbit/s on two. The films were encoded at 4.95 Mbit/s (phone) and 8.09 Mbit/s (desktop): the desktop film arrived
  slower than it plays, the phone film barely faster.
- **Safari.** iOS Safari starts a film only once it expects to play it through without stopping; it then never
  stopped. With the start limit lifted (an instrumented test copy, the film rate-limited by the test server), the
  shipped phone film began 12.1 s after load at 3.2 Mbit/s and 19.1 s at 2.4 Mbit/s. `GUARD` gave it 3 s, so at 4
  Mbit/s and below the visitor never saw it.

The fix is a lighter film and a start limit a real link can meet. Both films are re-encoded from their CRF 23 masters
(the render frames were not kept): the desktop film at 1440×810, 2.72 Mbit/s, 4.1 MB (from 12.1 MB); the phone film at
810×1440, 2.34 Mbit/s, 3.5 MB (from 7.4 MB); x264 `veryslow`, `-tune film`, CRF 29. Against the masters, VMAF 86.0 and
91.1; at a 1:1 crop the difference is a slightly softer motion blur. `GUARD` is 6 s.

**iOS Simulator** (iOS 26.5, an iPhone 16 Pro Max image; an instrumented test copy, the films and sequences served at
the stated rate in all; simulator evidence, not a physical iPhone's or Safari on a Mac):

| Link | Phone film, live build `E7D99F9F08D3BC89` | Phone film, this build | Desktop film in iOS WebKit, live build | Desktop film, this build |
|---|---|---|---|---|
| 5 Mbit/s | moving at 4.5 s, played through | — | — | — |
| 4 Mbit/s | never moved; still at 5.0 s | moving at 3.5 s, played through | never moved; still at 5.0 s | moving at 3.0 s, played through |
| 3.2 Mbit/s | never moved; still at 3.5 s | moving at 4.0 s, played through | never moved; still at 3.0 s | moving at 4.0 s, played through |
| 2.4 Mbit/s | — | moving at 4.0 s, played through | — | — |

(Seconds from the page's first script. The desktop film was played in iOS Safari by a test copy, because Safari on a Mac
cannot be driven here; both are WebKit, and the Mac remains the owner's to see.)

**A download turn that stuck.** While this was tested, the stall case for a sequence failed once: on its second
arrival AWC-OS never got the download turn, and stayed on its poster. Media events logged across 17 runs showed why. A
clip that arrives in one piece may report its progress (and suspend) before Chrome has parsed it, its buffered range
still empty, and never again: 3 of 68 loads, all in one run. The turn then stayed on a clip already whole; the next
arrival dropped that clip, and the turn stuck on one in view. The live build `E7D99F9F08D3BC89` has the same code (and
`C9EF337977140EDC`'s warm-up the same wait). Of 35 loads that completed, a full-buffer `progress` was seen in 32 and a
full-buffer `progress` or `canplaythrough` in all 35, so the turn is now also released on `canplaythrough`. A probe that
makes the race certain (every video's `buffered` reads empty until the clip has fired `canplaythrough`) warms only ADII
before the change, and all three after it.

**Chrome** (the phone, its throttling presets, worker bypassed, cache disabled) starts a film with little buffered and
plays it as it arrives, so the cost of the lighter film and the longer limit falls here, and is named: on Fast 4G the
whole film, as before (first sentence 1.32 s); on Slow 4G (1.6 Mbit/s) the film now plays through rather than giving way
at 3.6 s, but slower than real time, ending 21 s after load with its sentences in step (the statement readable at 19.8 s);
on 3G the statement at 7.4 s rather than 4.6 s, after `GUARD`'s 6 s.

**Unchanged behaviour, re-observed.** The stall fallback passes its three cases. Settling: 0 frames, timers or playing
media once still in four profiles; the worker caches exactly this build and serves it with the server stopped. Reading
ink over the re-encoded films across 349 element samples, worst 4.86:1. The sequences on Slow 4G: never more than one
download at once, after a jump, a skim, two in view and after the film. The playback suite as before; a play that never
starts gives way after 6 s.

**Open, named:** Safari on a Mac and a physical iPhone, as the owner sees them; below about 2.4 Mbit/s the film still
gives way to the statement after 6 s, by design.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_3C3C51BEDEAB3A59`), 54 of 54 served paths matching the artifact. Release CERTIFIED.

## 5o. The first visit — 2026-10-13

Build `FD22B035CA263E92` (`#film_first_visit_FD22B035CA263E92`, `#reading_ink_FD22B035CA263E92`,
`#film_settle_FD22B035CA263E92`). With `3C3C51BEDEAB3A59` live, the site in the iOS Simulator played the film for a
returning visitor, on the first load after the release and the next, every sentence in turn and then the statement; on a
newly created simulated iPhone, a first visit, it showed the film's first frame and gave way after `GUARD`. On a first
visit the worker registered as soon as the script ran, and its install fetched the precache past the HTTP cache (0.70
MB: the posters, the fonts, the pages) beside the film as it started; the simulator runs above had rate-limited only
the media, so they never saw it. The worker now registers once the film is still. A first visit with every file on one
shared link (an instrumented test copy in the iOS Simulator):

| Link | `3C3C51BEDEAB3A59` (worker at once) | This build (worker once still) |
|---|---|---|
| 4 Mbit/s | film moving at 5.6 s, played through | moving at 4.0 s, played through |
| 3.2 Mbit/s | never moved; still at 6.0 s | moving at 5.0 s, played through |

Everything else re-observed on this build, unchanged: in the iOS Simulator both films start in 3–4 s at 2.4–4 Mbit/s and
play through; Chrome's presets as in §5n; the stall fallback's three cases; settling, 0 frames, timers or playing media
in four profiles, the worker caching exactly this build once the film is still and serving it with the server stopped;
reading ink across 349 element samples, worst 4.86:1; the sequences, never more than one download at once, and the
warm-up past a clip that arrives in one piece; the playback suite.

**After publishing.** With `3C3C51BEDEAB3A59` live, the settled simulator, a returning visitor, played the film on the
first load after the release and the next. With this build live, the same simulator made a first-time visitor (Safari
quit, its website data and HTTP cache moved aside) played it too: each sentence in turn, the statement at 16 s, the link
measured just before at 1 MB in 1.6 s. Of three first visits on newly created simulated iPhones, two gave way to the
statement and one played the film; none of them counts as a measure of the site, because a new simulator's own
first-boot downloads take the link (1 MB in 43.7 s while one ran, 1.9 s with none).

**Open, named:** Safari on a Mac and a physical iPhone, as the owner sees them. A returning visitor's first load after a
release still installs the new worker beside the film (Safari checks for it at the navigation itself). Below about 3
Mbit/s on a first visit the film may give way to the statement after 6 s, by design.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_FD22B035CA263E92`), 54 of 54 served paths matching the artifact. Release CERTIFIED.

## 5p. Short pauses count together — 2026-10-13

Build `B466667CA05CD04F` (`#film_interruption_budget_B466667CA05CD04F`, `#reading_ink_B466667CA05CD04F`,
`#film_settle_B466667CA05CD04F`). A reviewer read in `js/film.js` that the stall clock reset whenever the film advanced,
so pauses shorter than `STALL` never added up: on Chrome's Slow 4G preset `FD22B035CA263E92` played the 12 s film over
21 s, the statement readable at 19.8 s. The film now gives way once it has fallen `STALL` (2 s) behind real time in all
while the page is visible: the wall time since it started, less the film time played, a hidden page's time excluded. A
single 2 s stop still gives way at 2 s. Replay keeps the same rule, as it kept the continuous one.

Before the change, the cost was checked: in every iOS run recorded on `FD22B035CA263E92` (2.4–4 Mbit/s, first visits
included) the film, once started, never fell more than 0.07 s behind real time, because Safari starts a film only once it
expects to play it through. A 2 s budget cannot take the film from those visitors.

**Chrome** (the phone, its throttling presets, worker bypassed, cache disabled):

| Preset | `FD22B035CA263E92` | This build |
|---|---|---|
| Fast 4G | the whole film; still at 12.85 s | the whole film; still at 12.9 s |
| Slow 4G | first sentence 3.86 s; the film played through, slowly; statement readable at 19.81 s | first sentence 3.89 s; gave way with the film at 4.6 s; statement readable at 9.79 s |
| 3G | the statement at 7.42 s, no film | the statement at 7.66 s, no film |

**iOS Simulator** (an instrumented test copy; simulator evidence, not a physical iPhone's): with the budget in place both
films still play through, the phone film moving at 4.1–4.6 s at 2.4–4 Mbit/s, the desktop film (played in iOS Safari) at
3.5–4.5 s at 3.2–4 Mbit/s, and a first visit with every file on the link at 4.1–4.7 s.

**Unchanged behaviour, re-observed.** The stall fallback's three cases; settling, 0 frames, timers or playing media in
four profiles, the worker caching exactly this build; reading ink across 349 element samples, worst 4.86:1; the
sequences, never more than one download at once, and the warm-up past a clip that arrives in one piece; the playback
suite, Replay included. (Its sample labels drift on desktop, because each screenshot takes time; measured without them,
the film advances at 1.0× the page's clock.)

**After publishing.** On the live site in the settled simulator, a returning visitor (two loads, the first possibly
the previous build from its worker) and a first-time visitor (Safari quit, its website data and HTTP cache moved aside)
each saw the whole film, sentence by sentence; the link measured before each at 1 MB in 1.0–1.8 s. The blank first
seconds in two of the runs are Safari launching cold: each run quits it first.

**Open, named:** Safari on a Mac and a physical iPhone.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_B466667CA05CD04F`), 54 of 54 served paths matching the artifact. Release CERTIFIED.

## 5q. Arabic and light mode — 2026-10-14

Build `2874B365763AE0ED` (`#arabic_and_light_2874B365763AE0ED`, `#reading_ink_2874B365763AE0ED`, `#film_settle_2874B365763AE0ED`). The owner asked for
an Arabic version "with professional implementation and consideration of everything like RTL", and a light mode. Their
choices: the front door and the contact page in Arabic, published as drafted and refined afterwards; the film dark in
light mode, everything below it light; light mode by the device's setting, with a switch whose choice is remembered.

**Arabic.** `ar/index.html` and `ar/contact.html`, `lang="ar" dir="rtl"`, each paired with its English page by
`hreflang` and a visible link marked with the language it leads to. The copy is Modern Standard Arabic for Saudi
investors, each claim as the English one states it and as its shipped source does: the CytherCAD sentence names
Text2CAD-192 as the external benchmark CytherAI does not operate, as the brief does. The figures are the projector's
(Western digits). Links to pages that exist only in English (the brief, ADII, the legal pages) say so (بالإنجليزية);
AWC-OS's page already opens in Arabic. Product names stay in Latin script, marked `lang="en"` so a screen reader says
them right, and isolated so a name like Text2CAD-192 never breaks or reorders. The type is IBM Plex Sans Arabic 300 and
400 (`fonts/`), shipped unmodified: its licence reserves the name "Plex", and subsetting would have saved 17 KB a
weight. Arabic is never letter-spaced or upper-cased, which breaks its joins; its lines are taller for its marks; its
headings and captions are balanced. The stylesheet is logical (`inset-inline`), so the English page is unchanged and
the Arabic one mirrors, the darkening behind its sentences included; the lockup stays left to right, as the identity
draws it. Arrows point the way the text reads (← ↖). The films and the worker resolve against the site's root, so
`/ar/` shares them. The Arabic card (`assets/og/og-card-ar.png`, IMG-010) is the English card's composition with the
Arabic statement. `tools/test-site.py` now requires the Arabic front door to carry exactly the English one's cues,
sections, sequences and figures, each Arabic page to be `ar`/`rtl`, and each pair to name the other.

**Light mode.** `js/theme.js` runs in the head, before the page paints: the remembered choice, or else the device's
setting, as `data-theme`; the header's switch (`aria-pressed`) toggles it, and choosing the device's own theme forgets
the choice. The principle, the systems and the close take light tokens; the film, the header and the sentences over it
stay dark. A first run caught the light sections' headings nearly invisible: they inherited the page's cream ink, set
once on the body; the light sections now set their own ink. Every ink holds 4.5:1 on its ground in both themes
(`tools/test-site.py`).

**Offline, in Arabic.** The worker matched a navigation's key only for the root: `/` read the precached `index.html`,
but `/ar/` asked the network. A visitor whose worker was installed from the English page and who then opened `/ar/`
offline reached the browser's error page (reproduced on the candidate before the fix). Every directory now reads its
precached index; the same visit renders the Arabic page, still, its statement visible.

**Observed on this build** (HeadlessChrome 155 over CDP unless stated):

| | `/` | `/ar/` |
|---|---|---|
| Reading ink, dark (3 viewports) | 365 samples, worst 4.86:1 | 403 samples, worst 5.36:1 |
| Reading ink, light (3 viewports) | 365 samples, worst 4.90:1 | 403 samples, worst 5.36:1 |
| Settled: frames · timers · playing media, 4 profiles | 0 · 0 · 0 | 0 · 0 · 0 |
| The worker: this build, control after reload, offline reload | yes | yes (registered at the root from `/ar/`) |
| Playback: the film, Replay, reduced motion, a refused play, a play that never starts | as before | the same, its captions in Arabic |
| Accessibility: the statement a heading from the first moment; Tab stops on screen, visible, outlined | 15 stops | 15 stops; names in Arabic |
| 200% zoom, a phone on its side, a small phone: overflow, overlaps | none | none |
| Sequences on Slow 4G: at most one download; the warm-up past a clip arriving in one piece | — | yes; all three warmed |

The switch, in both languages, from either device setting: dark (or light) with nothing remembered, a click to the
other, remembered; a reload keeps it, and the first frame painted is already that theme; a second click returns to
the device's theme and forgets. The light sections' headings are `#121118` on `#f3f1ec`. On both contact pages the
page's own validation (what the browser accepts and the page refuses: a name of one letter, `a@b`, a short message)
refuses three fields in the page's language, the Arabic counting them in the plural; with every field empty the
browser's own validation stops the form first, in both. The stall fallback passes its three cases. In the iOS
Simulator (iOS 26.5, an iPhone 16 Pro Max image; simulator evidence, not a physical iPhone's) `/ar/` plays the film
with its Arabic captions, balanced, and reaches its still state; the arrows render as text, not emoji; the light
appearance leaves the film dark, as designed.

**After publishing.** `https://cytherai.com/ar/` and `/ar/contact.html` serve the artifact's bytes (and `http://…/ar/`
redirects to them). On the live site in the iOS Simulator, a first-time visitor (Safari's website data moved aside),
the device set to light: `/ar/` played the whole film, its Arabic captions in turn, and reached its statement; the film
stayed dark, as designed.

**Open, named:** a native Arabic reader's review of the copy (the owner's, as agreed), VoiceOver in Arabic as heard,
Safari on a Mac and a physical iPhone.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_2874B365763AE0ED`), 61 of 61 served paths matching the artifact. Release CERTIFIED.

## 5r. The Arabic release reviewed — 2026-10-14

Build `E6B35C3BEFAE718A` (`#arabic_review_E6B35C3BEFAE718A`, `#reading_ink_E6B35C3BEFAE718A`, `#film_settle_E6B35C3BEFAE718A`).

**A returning visitor's first Arabic page lost its stylesheet.** A reviewer opened the live `/ar/` (`2874B365763AE0ED`) in
a browser that had visited before: no stylesheet applied, the headings in Times, the page 1,288 px wide at 390, while
the theme switch worked. The live stylesheet matched its integrity. Reproduced exactly with a worker installed by the
English-only build `B466667CA05CD04F`: that worker answers from its cache by URL; `/ar/` was not in its cache and came
new from the network, but `../css/film.css` and `../js/film.js` were, and it answered them with the old bytes, which
the page's integrity refused (the console names the old digests). `/ar/contact.html` lost `css/cytherai.css` the same
way; `js/theme.js`, new to that cache, came from the network and worked. Reloading could not help: the new worker
waits for the page's script to let it in, and that script had been refused.

Every integrity-checked URL now names its bytes (`?v=`, the first 12 hex of their SHA-256), stamped by
`generate-integrity.sh` into the pages and into the worker's precache alike. No older worker has cached such a URL, so
it fetches the matching bytes, and the fix reaches visitors whose old worker is already installed: it travels in the
new page's URLs, not in the worker. `tools/test-site.py` requires every such URL, in every page and in the precache, to
name its file's current bytes (a stale version fails it).

| Upgrade | `/ar/` | `/ar/contact.html` |
|---|---|---|
| Worker from `B466667CA05CD04F`, then the live `2874B365763AE0ED` | no stylesheet, Times, 1,288 px | no stylesheet, Times |
| Worker from `B466667CA05CD04F`, then this build | whole: stylesheet, the Arabic type, 390 px, no console error | whole |
| Worker from `2874B365763AE0ED`, then this build | whole | whole |

**The copy, corrected as the review asked.** CytherCAD's condition said complete privacy (بخصوصية تامة) and isolation
from any network (عن أي شبكة), stronger than "private and air-gapped"; it now reads يعمل داخل المنشأة، في بيئة خاصة ومعزولة
عن الشبكات الخارجية. ADII: «صحّحه، أو اتركه كما هو، أو أحِل المسألة للمراجعة» for "fix it, leave it, or escalate it",
and «ما إذا كان يجتاز التحقق» for "whether it holds". AWC-OS: «حُجب مقترح لأنه لم يستوفِ شرطًا من شروطه», as its own
Arabic page puts it (فشل تأكيده). CytherCAD's heading: «من وصفٍ لغوي إلى شكلٍ هندسي صالح», since هندسة alone also means
engineering. The brand links carried `lang="en"` around an Arabic label; the links no longer claim English (their
name is the Arabic label), and on the contact page the Latin brand text carries `lang="en"` itself. The contact page's hand-off reads «جارٍ فتح برنامج البريد لإكمال الإرسال», then that the page cannot verify
delivery; its navigation and footer say which of their links lead to English pages. The new navigation label sat above its links (each link
carries vertical padding, the label none); the navigation now centres its items, and the English subpages render
pixel for pixel as before (the contact page and the brief, at 1440 and 390 px).

**Re-observed on this build**, every check of §5q: reading ink over both front doors in both themes at three viewports,
1,534 element samples in all, worst 4.86:1 (`/`, the principle's label on a phone) and 5.36:1 (`/ar/`); 0 frames, timers or
playing media once settled in four profiles of each page, the worker caching exactly this build and serving it with
the server stopped; playback, accessibility (every Tab stop on screen, visible, outlined) and zoom in both languages,
no console error; the stall fallback's three cases; the sequences from `/ar/`, one download at a time, the warm-up past a
clip that arrives in one piece; `/ar/` offline for a visitor whose worker came from the English page; the theme switch;
both contact pages refusing in their own language.

**After publishing.** In a fresh Chrome on the live site, the worker installed from the English page, `/ar/` and
`/ar/contact.html` load whole at 390 px: the stylesheet applied, the Arabic type, nothing overflowing, the narrowed
CytherCAD line. Their console differs from the English pages' in one way, named here: under the worker Chrome requests
each Arabic font a second time (and the English serif, which the Arabic page does not use), every request answered from
the worker's cache, and warns that the preload went unused; on a first visit, where the preload matters, each font is
requested once and nothing warns. No byte crosses the network for it; it is left open. The contact pages' mixed-content
notice is the `mailto:` form, by design, in both languages.

**A returning visitor's switchover** (the reviewer saw it on the live site, reproduced here). A visitor whose worker is
from the previous build gets that build on their first load of `/ar/`, complete and styled, its old wording included,
and again on a reload while the film plays; once a page's film is still it lets the new worker in, and the next load is
this build. Measured in Chrome, the worker from `2874B365763AE0ED` and this build served: first load and an immediate
reload `2874B365763AE0ED` (the old CytherCAD line), the same page once still `2874B365763AE0ED`, the reload after that
`E6B35C3BEFAE718A` (the narrowed line). That is the worker's design (§5j: it never takes over a page that may still be
loading); the cost is one load, or two for a visitor who reloads during the film.

**The Arabic copy, reviewed.** A second review read the rest of the Arabic against the English and found no further
correction to make; it advised leaving the wording settled rather than changing it for preference.

**Open, named:** VoiceOver in Arabic as heard, Safari on a Mac and a physical iPhone.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_E6B35C3BEFAE718A`), 61 of 61 served paths matching the artifact. Release CERTIFIED.

## 5s. The repository reorganized; THE EXCEPTION retired — 2026-10-16

Build `B76DECC774B9AFBB` (`#reading_ink_B76DECC774B9AFBB`, `#film_settle_B76DECC774B9AFBB`).

**The repository holds the site, its release tooling and its record.** Retired material moved whole into `backup/`
(renames only; `backup/README.md` maps every path), the owner's untracked studies moved out to
`~/Desktop/cyther-studies/`, and `README.md` is the entry point. That alone moved no served byte: `E6B35C3BEFAE718A`
stayed live and certified, its 61 files byte-identical.

**THE EXCEPTION retired**, at the owner's direction. Linked from no page since 2026-10-12, it was the last page to load
`js/manifest.js` and `js/instrument.js`; the four files leave the served set (57 files), `/exception/` answers the
styled 404, and the page lives whole in `backup/exception-v1/`, with the modules as it loaded them, so its integrity
holds: opened from the repository root it loads its engine and its type with no console error. The modules stay at
their paths, which the corpus binds; their surface lost `fnv` (THE EXCEPTION's only call to it), and `judge` is
verifier surface (`tools/test-boundary.js`). `tools/test-api.py` now fails if a page loads either module again. The
front door's code, styles and media are unchanged; the build moved because the served set did.

**Every served script parses.** `./verify.sh` checks each `.js` in `deploy.paths` with jsc's `checkSyntax`, so `sw.js`
and `awc-os/awc-os.js`, never parsed before, now are: a syntax error appended to `awc-os/awc-os.js` fails it, and the
step it replaces let that through.

Re-observed on this build (Chrome 155.0.8059.82): reading ink over the film on both front doors, dark and light, at
three viewports, 1,534 element samples, none below 4.5:1, worst 4.86:1 (CY-SEM-003 PASS); both pages settle to no
frame, timer or playing media in every profile, the worker caching this build and serving it offline (CY-TEMP-001
PASS).

The retired branches are tagged `archive/<name>` (`docs/history-rewrite-2026-10-13.md`), the five that were on GitHub
there too; removing the branches themselves waits for the owner's permission.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_B76DECC774B9AFBB`), 57 of 57 served paths matching the artifact. Release CERTIFIED.

## 5t. The production audit implemented — 2026-10-18; the Alinma plan withdrawn — 2026-10-19

Build `39E089F84EA28E7D` (`#reading_ink_39E089F84EA28E7D`, `#film_settle_39E089F84EA28E7D`). A structural audit of
`4d55f21` (82 findings: 6 Medium, 45 Low, 31 Info) was implemented; what follows is what changed for a reader and
for the record, and what stays open.

**For a reader.** The privacy policy describes what the site stores today: the `theme` key in localStorage (kept only
when the visitor's choice differs from the device's setting) and the worker's cache, no longer a retired build's
session key and ledger. ADII's recorded run and both AWC-OS films have their text beside them (a `<details>` under
each video: WCAG 1.2.1). On AWC-OS, copper status text holds 5.7:1 (it read 3.66:1), the language toggle says which
language is pressed, fixed English and Arabic text is marked with its language, and the "Measured failure retained"
callout carries its Arabic without the script. The contact pages refuse with their own messages (the browser's
validation no longer pre-empts them, so the consent message is reachable), a focused refused field keeps a focus ring,
field edges hold 3:1, and their one inline script runs under its `sha256-` instead of `'unsafe-inline'`. The brief's
two exhibits are headings; ADII's page has a `main` landmark; each front door is one `main` (the film's stage, the
principle, the systems, the close) and a `footer` landmark, pixel-identical in 18 of 24 views measured against
`B76DECC774B9AFBB` and within raster noise (60–118 dB PSNR) in the other six. The stage's height falls back to
`100vh` where `svh` is unknown. A sequence whose download fails rests on its poster and frees the download slot: with
`sys-adii.mp4` missing, the previous build never requested the other two; this one warms them (Chrome 155). The
worker leaves pages it did not precache to the network and caches nothing from the HTTP cache's copy.

**For the record.** The ledger can now record a regression: a `FAIL` appended after a history of `PASS` is a `FAIL`,
not an `INVALID` corpus (reproduced with restamp and a failing harness before the fix, `VALID` after). Restamp writes
what its command observed (the 56 files `deploy.paths` now declares, the two tests it runs, `deploy.sh` included), not
the previous receipt's text ("27 files", 66 times). A
record or policy that moves under one build expires its receipts instead of invalidating them; two `EXTERNAL`
observations of one build are two receipts; a `PASS` cannot cite an observation of a `FAIL`; a row cannot leave
release judgment by changing its scope; admitted obligation definitions are frozen; malformed input of every kind the
audit found is `INVALID`, never `INTERNAL_ERROR`. The page list is `deploy.paths` (no second list in
`generate-integrity.sh`), page references resolve against the shipped set, every page's CSP is pinned to least
privilege, and the register rules are a test. The browser probes are committed (`tools/probe-ink.py`,
`tools/probe-settle.py`, rebuilt from their recorded methods and calibrated against `B76DECC774B9AFBB`'s record to the
sample) and so is the origin's (`tools/probe-origin.py`); `./publish.sh` keeps the artifact it replaces as
`rollback/<build>` (§7) and refuses any uncommitted change. The film's ten media have receipts (IMG-011, IMG-012).

Observed on this build (Chrome 155.0.8059.82): reading ink over the film on both front doors, dark and light, at three
viewports, 1,534 element samples, none below 4.5:1, worst 4.86:1, unchanged to the sample from the previous build
(CY-SEM-003 PASS); both pages settle to no frame, timer or playing media in every profile, the worker caching this
build and serving it offline (CY-TEMP-001 PASS).

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_39E089F84EA28E7D`), 56 of 56 served paths matching the artifact.

**Open, and the owner's.** The AWC-OS and CytherCAD sequences have recorded animation defects (IMG-012): a re-render.
The ADII CVs publish four people's phone numbers and personal email addresses; whether they consented is not recorded.
No browser floor is declared; below Safari 15.4 and Chrome 108 the stage now keeps its height, and an engine
whose wiring throws keeps the statement's no-script unveil.

**AWC-OS, the Alinma plan cancelled (2026-10-19, the owner).** Both AWC-OS films said, under *That's the
constitution.*, "LIVE ON THIS PHONE · DESIGNED FOR PRODUCTION INSIDE ALINMA'S INFRASTRUCTURE — READY TO LEARN FROM FIVE
MILLION CUSTOMERS" (in Arabic in the Arabic film), a production claim the page's own text had already withdrawn; the
transcripts made it visible. The line is masked over its whole path (66.5–72 s; audio unchanged, the rest of each film
at 53.4–60.4 dB PSNR against the original); the competition deck, whose slides 5 and 11 present the plan, and the link
to the unmasked 4K film on YouTube are withdrawn, and the deck's URL is among the paths `tools/probe-origin.py`
requires to 404. The page, its films and the deck as they were: `backup/awc-os-v1/`. Kept, because they happened: the
hackathon (AMAD 2026, Alinma Bank × Tuwaiq Academy) and the demonstration's halal alternative, a named Alinma product.
The YouTube video is the owner's to change.

## 5u. Two sequences re-rendered; the ADII CVs kept — 2026-10-19

Build `EAA945BC838E9BBC` (`#reading_ink_EAA945BC838E9BBC`, `#film_settle_EAA945BC838E9BBC`).

**The sequences' recorded defects are fixed** (IMG-012), in `tools/render-systems.py`, and both are re-rendered. In
AWC-OS's, the refused program, turned back, now also rises out of its lane and steps back from it, so the compliant
alternative passes in the lane it left: it had stayed in the lane and the alternative passed through it (3.90–4.17 s).
In CytherCAD's, the three refused tokens now stop on rows of their own, 0.56 apart, stepped back out of the stream,
and a passing token leaves the ring as it reaches it: two refused tokens had shared a row and merged (the poster showed
two of the three), later tokens passed through resting refused ones, and consecutive passing tokens clipped at the ring,
which the audit did not report. A check of every moving slab's and token's box, 96 times a second, finds those
intersections in the published motion and none in the new. Rendered with Blender 5.1.2 (`--factory-startup`, Cycles on
the Apple GPU, 48 samples, `TL=10`, about 12.5 minutes a sequence), encoded as before; over the motion they share, 47 dB
against the 2026-10-12 renders, which stay at `git show baba8d0:film/sys-<name>.mp4`.

**The ADII CVs stay published, contact details included** (the owner, 2026-10-19): they belong to the ADII team's own
page. The open question of §5t is closed by that decision.

Observed on this build (Chrome 155.0.8059.82): reading ink over the film on both front doors, dark and light, at three
viewports, 1,534 element samples, none below 4.5:1, worst 4.86:1 (CY-SEM-003 PASS); both pages settle to no frame,
timer or playing media in every profile, every re-rendered sequence playing to its last frame, the worker caching this
build and serving it offline (CY-TEMP-001 PASS).

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_EAA945BC838E9BBC`), 56 of 56 served paths matching the artifact.

## 5v. The passage: the film opens into ADII — 2026-10-20

Build `86CD52B68E33C36A` (`#reading_ink_86CD52B68E33C36A`, `#film_settle_86CD52B68E33C36A`).

**The owner's direction, *The Shape of Permission*** (2026-10-20, pasted): make the film's strongest moment — the change
that stops while everything else continues — the organizing idea of the whole site, and produce one complete transition
first, the opening film into ADII, with its copy, motion, phone composition and route to its real evidence; extend the
grammar through AWC-OS, CytherCAD and the close only if it succeeds. This build is that first piece; the owner judges it.

**What the visitor sees.** The statement stands over the film's final composition as before. As they scroll, the passage
(`tools/render-passage.py`, IMG-013), scrubbed by the scroll and never played, continues the film's own scene from its
last frame: the camera moves into the plane of the ring the refused slab never crossed, so the ring narrows to a single
line that stays where it stood (it is the ring seen edge on, the camera in its plane); the two halves of the structure
part around it, the refused slab suspended where it stopped, and a run of the structure's ceramic tiles is left standing
and comes forward as a row of fifteen values, one visibly wrong — the last, at the line, about half the rest, as the
recorded run's last day was (*↓51%*). A correction arrives from the proposing side and stops a fraction short of the
line, where the refused slab stopped; the authorizer's light traces the one slot it may change, the validator's scan
leaves the line and runs the row, the slot holds, and only then does the correction cross and take the wrong value's
place, which steps back behind it. Phones get the same scene in the film's portrait composition: the line horizontal,
the values stacked above it, the correction and the refused slab waiting under it side by side.

**Its words** arrive at the foot of the frame, below the scene, each held while its moment holds (`.beat`, `data-t`): the
principle; *01 · ADII · A conceptual illustration*, *A number looks wrong.* with the sentence on what ADII answers; *Changing
it is a separate decision.* as the correction waits; the two programs as the checks run; the condition and *See what
this is based on →* once it has crossed, to `adii/#run`, the recorded run itself (`tools/test-site.py` now requires a
link's fragment to name an element of the page it lands on). A screen-reader paragraph describes the illustration. In
Arabic, the same beats and moments.

**Its mechanics** (`js/film.js`). The passage downloads once the film is still (asked to play and paused at once: iOS
fetches only then), ahead of the sequences, and shows once whole, under the film's element: its first frame is the film's
last (the render against the film's final-frame posters: 48.2 dB landscape, 35.7 dB portrait at the poster's size, where
the film's own last frame reads 37.1 dB; delivered, the two encodings differ by their noise, and the passage fades in
over 0.4 s), so nothing changes where it takes over. The scroll then names a moment, interpolated through each beat's
hold, and the passage seeks to it, one seek at a time; a keyframe every six frames keeps every seek short (measured on
the film's own frames: in headless Chrome each seek landed within one display frame, 18.6 ms at most; in the iOS
Simulator, 14 ms median and 17 ms at the 90th percentile; at the film's 250-frame interval, 23–36 ms median and up to
66 ms in Chrome). Until it is whole, under reduced motion, or after a failed download, the film's element stands on the
final frame, and past the principle on the still of ADII's moment. A visitor who scrolls on past the film ends it, and a page
that opens past it (an anchor, a restored scroll) never plays it. Nothing runs while the scroll is still (CY-TEMP-001):
a frame is asked for only as the page scrolls.

**Checked.** No solid piece passes through another in any of its 288 frames: an oriented-box test of every moving piece
against every other and against every piece of the parting halves, the film's rings tested as rings (the first test,
treating each as a disc, flagged the tiles in their holes). It found one real defect before the render, now fixed: the
correction had existed from the first frame at its starting place, inside the film's left half. Rendered with Blender 5.1.2,
Cycles on the Apple GPU at the film's own settings (64 samples, `TL=24` landscape, `TL=14` portrait); delivered at 1440×810
and 810×1440, 1,045,732 and 952,673 bytes (0.69 and 0.63 Mbit/s), each with its still of 40 KB.

**Retired.** ADII's six-second sequence, whole, to `backup/adii-sequence-v1/` (IMG-012's ADII outputs moved with it), and
its branch of `tools/render-systems.py` (`git show 102fdf9:tools/render-systems.py`).

**Open, for the owner.** The creative question the direction asks: does the visitor feel still inside the same world while
understanding more about the company? AWC-OS, CytherCAD and the close keep their cards until that is answered; the deeper
pages keep their own design. The device checks (§5f) now include the passage on an iPhone.

**Reading ink over the passage, found and fixed before it was recorded.** The first probe of this build's passage failed
on phones and in Arabic on the desktop: the current runs through the words' band on a phone, and a tall Arabic block's
first line reached the current's glow, so the small warm labels and the dim condition fell to 2.18–3.0:1 over its light
(the film's soft radial darkening was not made for words over a bright line). The passage's words now carry their own
darkness, opaque under them and soft at its edges, and sit lower, 10vh from the foot of the frame, below the scene.

Observed on this build (Chrome 155.0.8059.85): reading ink over the film and the passage on both front doors, dark and
light, at three viewports, 1,488 element samples, none below 4.5:1, worst 4.9:1 (the film's statement on a phone; the
passage's words 6.11:1 at worst) (CY-SEM-003 PASS); both pages settle to no frame, timer or playing media in every
profile once the scroll stops, the passage following the scroll to the frame its anchors name (11.782 s at the last beat,
exactly) and, under reduced motion, never loading while ADII's still stands; every sequence played to its last frame;
the worker caching this build and serving it offline (CY-TEMP-001 PASS). The settle probe now lets a scroll be answered
(one frame) before its quiet window, and under reduced motion requires the stimulus to start no media and no timer:
written before the page answered a scroll at all, it had counted that answer as motion.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_86CD52B68E33C36A`), 58 of 58 served paths matching the artifact.

## 5w. The passage's pace made even — 2026-10-20

Build `EB79D2894F4F8A29` (`#reading_ink_EB79D2894F4F8A29`, `#film_settle_EB79D2894F4F8A29`).

**The owner, on the live passage:** *it's lagging and not even smooth when scrolling down, which should be smooth and
easy to follow the rhythm.* Measured before anything changed, by a harness that scrolls the passage at a constant speed
and records each frame the browser presents (`requestVideoFrameCallback`): the decoder was not the cause. At a viewport a
second, headless Chrome presented 49.8 frames a second and the iOS Simulator's WebKit 39.8, about a frame behind the
scroll; encoding every frame as a keyframe, or WebKit's `fastSeek`, changed neither. The cause was the pace: each beat
held the scene still while its words were read and the 90svh between beats then carried it on, so a viewport of scroll
moved the scene anywhere from 0.45 s (while *Changing it is a separate decision.* held) to 3.1 s (as the structure
parted), a sevenfold swing between nothing answering the scroll and a rush.

**Now** a viewport of scroll moves the scene 2 s throughout, the stage's own pace (its 100svh are the passage's first
two): the principle's stretch and ADII's (`.passage`, `data-t`) are each as tall as their seconds, and each caption
(`.say`, `data-t`, its window of those seconds) is fixed at the foot of the frame and fades in and out with the scroll.
The fade is the scroll's, not a timed transition: with a timed fade on those fixed captions WebKit missed 16–24 frames
(over 25 ms) in a pass of 200–400, without it 1–3; switching the video's seeking off did not remove them, removing the
fade did. The darkness under the words is a shadow, not a filter. The passage now downloads as soon as
the film is whole, so it is ready when the statement is; and its last words leave as the next system rises (the
passage's seconds run on past its end for the words alone, the scene holding its last frame), so nothing stays shown
under a later section. Measured on this build, a viewport a second: Chrome presents 59.7 frames a second on the desktop
and on a phone, every display frame, none late; the iOS Simulator 47.6, every frame of the scene, 2 late, the longest
hold on one frame 46 ms (it was 100). The passage's media are unchanged (IMG-013).

**The probes followed the page.** Each now samples the passage at the middle of each caption's window, the moment the
page's own stretches name for that scroll; the reading-ink probe first refused a sample 30 % into the last window
(its fade was not done) and was right to.

Observed on this build (Chrome 155.0.8059.85): reading ink over the film and the passage on both front doors, dark and
light, at three viewports, 1,488 element samples, none below 4.5:1, worst 4.9:1 (the film's statement on a phone)
(CY-SEM-003 PASS); both pages settle to no frame, timer or playing media in every profile once the scroll stops, the
passage at the last words showing exactly the frame they name (12.0 s) and, under reduced motion, never loading while
ADII's still stands; every sequence played to its last frame; the worker caching this build and serving it offline
(CY-TEMP-001 PASS).

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_EB79D2894F4F8A29`), 58 of 58 served paths matching the artifact.

## 5x. The passage through AWC-OS and CytherCAD, and back — 2026-10-20

Build `983A5A948DF4EF1B` (`#reading_ink_983A5A948DF4EF1B`, `#film_settle_983A5A948DF4EF1B`).

**The owner's decision** (2026-10-20, pasted), reviewing `EB79D2894F4F8A29` on the live site at the desktop and at
390 × 844: keep the passage and extend its visual continuity to the rest of the site, each remaining system a shorter,
distinct beat. *AWC-OS: one fixed rule, one changed proposal* — the boundary stays as ADII's row recedes; a program is
refused and its compliant alternative passes through the same opening; the rule visibly unchanged; one headline, one
concise explanation, then the evidence route; the existing corrected motion supplies the central event. *CytherCAD: the
payoff* — a permitted construction becomes the finished part, its shape, bore and dimensions clear, the most satisfying
moment of completion on the site; the validation figure beside its named benchmark, without another sequence of caption
stops. *The close: return to the opening's wider world* — pull back from the part into a composition that recalls the
opening; any refused component carried into it must remain visibly refused; then *Tell us what must never happen.* The
owner also corrected a status (the reviewed build was already committed and served live, `b9af466`) and declined to
endorse frame-rate figures measured from screenshots and discrete scrolls, or a claim of smoothness on their iPhone or
Mac Safari: §5w's figures are this repository's harness in headless Chrome and the iOS Simulator, not a device's.

**The owner's two further decisions** (the same day, on the plan before the footage was finished): *remove the theme
switch from the cinematic homepage* — once the systems and the close moved over the passage it changed only the footer,
a promise of an alternate view the page did not keep; the passage keeps its deliberately lit environment under either
device theme, the subpages their own treatment, and the header the brand, the language and a direct route past the
opening. And *make the change of subject from AWC-OS to CytherCAD unmistakable*: a seamless transformation could imply
that AWC-OS's financial program feeds CytherCAD, or that the two are stages of one product; the site has established a
shared principle, not a product connection. So AWC-OS completes its event (the alternative has crossed the unchanged
opening), CytherCAD is introduced before the shape takes any recognizable geometry, and its description-to-shape
sentence stands at that transition — by the words' timing, without another render. Caption stops stay reading windows,
never pauses in the scroll's mapping, and the closing invitation stays available once the scene settles, however fast
the visitor came. Further creative changes wait for the owner's review of the finished footage: does each system become
understandable at the moment its action becomes visible, and does the return feel like an ending?

**What the visitor sees.** The passage (IMG-013) is now twenty-five seconds, its first twelve ADII's frames unchanged.
From ADII's settled row the camera rises along the line, which stays where it stood, and the row sinks out of the frame;
on the line, an opening: two warm jaws that never move. A program arrives from the proposing side, too tall for the
opening, and stops a fraction short of it, where the film's slab stopped; its light goes out and it is set aside, up and
back out of the lane, as AWC-OS's corrected sequence set its refused program aside; its alternative, lower, passes
through the same opening. Beyond the line the shape comes to rest and, once CytherCAD's words have arrived, is built
into a part: it thickens into a base, a step grows on its far end, a bore is drilled through it, it turns, and its
length, its height and the bore's diameter are drawn on it, while the refused program turns back out of the frame. Then the camera returns to where the film ended: the line opens into the ring, the
structure closes back toward it with ADII's corrected row, the jaws and the part standing beside it, and the slab the
film refused still stops short of it. The close stands over that last frame, where the film's statement stood. Phones
get the film's portrait composition: the line horizontal, the proposals rising to it from below; for AWC-OS the frame
lifts the line to 0.35 of the height so the refused program waits above the words (0.42–0.57 of the frame).

**Its words.** AWC-OS: *02 · AWC-OS · A conceptual illustration*, *Not every answer is allowed.* with the card's
explanation over the arrival and the refusal (12.95–14.5 s), then its condition and *See the demonstration →*
(`awc-os/`) as the alternative crosses (14.6–15.7 s: it is wholly through the line at 15.50 s and clear of the jaws at
15.70, from the script's own motion); the card's second paragraph (*In the demonstration, a proposal was blocked …*) is
dropped for the one explanation. CytherCAD: *03 · CytherCAD · A conceptual illustration*, *Language in. Valid geometry
out.* with its description-to-shape sentence from 15.8 s, fully shown at 16.05, as the shape comes to rest and before it
takes any form (its light goes out from 16.0 and it thickens imperceptibly at first; the step, the first recognizable
geometry, begins at 16.8); then, as its dimensions are drawn, the figure with its benchmark (*0.00% invalid rate on
Text2CAD-192, against 10.00% for DeepCAD …*, still the front door's only `data-m` marks), its condition and *Read the
validation record →* (19.2–21.4 s). Two stops each, against ADII's four; each system's stretch is shorter (4 s and 5 s of
scroll, two viewports and two and a half, against ADII's seven seconds). Each stretch has its screen-reader description;
CytherCAD's begins *another application of the principle* and never says the program becomes the part. In Arabic, the
same windows and words (the cards' Arabic).

**Its mechanics** (`js/film.js`). The sequences and their machinery are gone: no IntersectionObserver, no download slot,
no warming. The passage is the only scene below the film: it downloads once the film is whole (or still) and is sought
by the scroll, never played. Under reduced motion, before it is whole, or after a failed download, the film's element
stands on the still of the moment: the film's final frame, then ADII's, AWC-OS's, CytherCAD's, and the return's (the
passage's last frame), each changing between two systems' words, never under them (`STILLS`, with the second each
stands until). The close is a viewport tall, static in the page's flow, its words where the statement stood, on the
captions' darkness: no window governs it, so it is there whenever the visitor arrives. The header's theme switch and
`js/theme.js` are retired (`backup/theme-switch-v1/`); the page is dark under either device setting, the privacy policy
no longer describes a stored theme (a choice saved before is no longer read), and `tools/test-site.py` holds the front
door to one environment. The header's route past the opening (*The three systems ↓*), hidden below 480px while the switch
took its room, now shows on any phone 360px wide or more (measured: 40px clear of the wordmark at 360px in English;
in Arabic it fits at 320).

**Checked before the render.** The script changes nothing before 12.0 s: the scene's evaluated state (every object's
world matrix and visibility, the camera's shifts and focus, every keyed material value, every light) compared with the
first render's script at twelve frames from f0288 to f0575, no difference, in both orientations. No solid piece passes
through another in any of the 600 frames: the oriented-box test now reads the halves' offsets from the scene, covers the
new pieces (the programs, the step, the jaws and the dimensions while lit), the ring's tube against every solid, and the
camera's clearance (1.38 landscape and 1.01 portrait at the closest, both from the ring). It found one real defect, fixed
before the render: as the structure closed, a fin swept through the refused program's resting place (23.25–23.92 s); the
program is now set aside beyond the fins' reach (radius 3.21 against their 3.08). Previews found three more, fixed: the
line visibly ended just above the opening (the ring's top in frame: the boundary looked like a post one could go around),
so the lane sits lower and further back and the line runs out of the frame; in CytherCAD the camera came within 0.3 of
the ring and its near edge blurred into a band, so the part is larger and the camera stays 1.4 away; on a phone the
refused program waited in the words' band, so the portrait frame lifts for AWC-OS. Rendered with Blender 5.1.2 at the
film's settings (64 samples, `TL=24` landscape, `TL=14` portrait).

**Measured on the delivered media** (IMG-013): 1440×810 and 810×1440, 25 s, 100 keyframes in 600 frames, 1,698,659 and
1,569,783 bytes (0.54 and 0.50 Mbit/s, lighter than the twelve-second passage's 0.69 and 0.63: AWC-OS's and CytherCAD's
frames are mostly dark ground). Its first frame is pixel-identical to the twelve-second encode's, so the hand-off from the
film is unchanged; the two renders join at 12.0 s without a seam (46.9 and 48.8 dB across the join, against 47.3 and 49.8
between neighbouring frames of one render); the line stands at column 683 of 1440 at every sampled moment from 2.58 s to
21.0 s in landscape, and in portrait on row 749 through ADII, 504 for AWC-OS and 749 again from 19.0 s. The new stills
weigh 21.5 KB (AWC-OS), 26.6 KB (CytherCAD) and 120.5 KB (the return) in landscape, about the same in portrait; with them
the worker's precache is 1.29 MB (0.98 MB before; the note in `js/film.js` that said 0.7 MB was already stale).

**Retired.** AWC-OS's and CytherCAD's six-second sequences with their posters, and `tools/render-systems.py`, whole, to
`backup/system-sequences-v1/` (IMG-012's outputs moved with them); light mode, `js/theme.js` with the switch and the
light tokens, to `backup/theme-switch-v1/`.

**Open, for the owner.** The review of the finished footage, landscape and portrait: does each system become
understandable at the moment its action becomes visible, and does the return to the opening feel like an ending? The
device checks (§5f) now include the whole passage on an iPhone.

Observed on this build (Chrome 155.0.8059.85, 2026-10-21): reading ink over the film and the passage on both front doors,
under a dark and a light device setting (the page the same in both), at three viewports, 1,400 element samples, none
below 4.5:1, worst 4.9:1 (the film's statement on a phone, as before); AWC-OS's and CytherCAD's words 6.11:1 at worst,
the close and the footer 6.11:1 (CY-SEM-003 PASS). Both pages settle to no frame, timer or playing media in every profile
once the scroll stops; at CytherCAD's figure the passage shows exactly the frame its moment names (20.3 s), and under
reduced motion it never loads while CytherCAD's still stands; a scroll back into the passage is answered with one frame
and no media or timer, and the page settles again; nothing overflows sideways at any viewport; the worker caches this
build and serves it offline (CY-TEMP-001 PASS). The settle probe's stimulus is now that scroll: with no sequence left,
nothing plays on the page below the film.

Smoothness, re-measured with §5w's harness (the passage scrolled at a constant speed, every presented frame recorded):
the scene moves 2 s a viewport through all five stretches; headless Chrome presents 59.9 frames a second at a viewport a
second and 59.7 at two, on the desktop and on a phone, every display frame, none late, the longest hold on one frame
16.8 ms; the iOS Simulator's WebKit presents 47.7 a second at a viewport a second (the scene's 48: every frame of it), 3
display frames late in 12.5 s, the longest hold 46 ms as before, and 59.5 at two viewports a second, the longest hold 35
ms. As the owner noted of §5w's figures, these are the harness's, in headless Chrome and the iOS Simulator, not a
phone's or a Mac's in hand.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_983A5A948DF4EF1B`), 59 of 59 served paths matching the artifact.

## 5y. AWC-OS's condition and route held with its words — 2026-10-21

Build `73B4CD7CEF71A0F3` (`#reading_ink_73B4CD7CEF71A0F3`, `#film_settle_73B4CD7CEF71A0F3`).

**The owner's review** (2026-10-21, pasted), of the live `983A5A948DF4EF1B` at the desktop and at 390 × 844 (a review of
the composition and its scroll-linked presentation, not a device's smoothness): the completed passage works as one
continuous world, and the return feels like an ending; keep the footage, the transitions and the ending. AWC-OS says its
idea (the opening fixed, the oversized proposal set aside, the smaller alternative through the same opening);
CytherCAD's name and description arrive before the shape develops, and the bore and dimensions make the result
concrete; the return gives *Tell us what must never happen.* a conclusion to sit beneath. One correction: AWC-OS's
condition-and-route caption (14.6–15.7 s) showed for 0.55 of a screen of scroll and was fully opaque for 0.30 — too
little to notice the qualification, read it, recognize the link and stop. Keep the condition and the evidence link
present throughout AWC-OS's explanation, a stable, subordinate pair beneath the main copy; keep the even pace and the
shorter treatment; no new frames, no new scene, no longer passage; if the copy grows too tall on a phone, shorten the
explanation, keeping its three outcomes, never the type.

**Now** AWC-OS's words are one caption for its whole window, 12.95–15.7 s (1.375 screens of scroll, 1.125 fully shown):
the label, the headline and the explanation, then the condition and *See the demonstration →* beneath them, quiet. The
pair alone would have pushed the caption's darkness over the refused program where it waits below the opening (by 61px
at 390 × 844, 28px at 1440 × 900, measured), so:

- the explanation is shorter, its three outcomes kept: *The AI proposes a financial program; a separate engine runs
  it, refuses it with an allowed alternative, or blocks it.* (the card's was *The AI proposes a financial program. A
  separate engine checks it against the rules: it can run, be refused with an allowed alternative, or be blocked.*).
  `awc-os/` states each part: the model's program goes to *AWCOSCore (canonical interpreter …) → EXECUTED · REFUSED ·
  BLOCKED*, and *the engine returned BLOCKED*. The Arabic follows it in the reviewers' words: *يقترح الذكاء الاصطناعي
  برنامجًا ماليًا، فيُنفّذه محرّك مستقل، أو يرفضه مع بديل مسموح به، أو يحجبه.*
- on a phone 360px wide or more the headline takes one line (*Not every answer is allowed.* fits at its 28px from 360
  to 430px, in both languages); narrower, it keeps its designed break rather than split *is / allowed*;
- a condition and its link sit 8px apart instead of 14, one quiet unit (ADII's and CytherCAD's pairs too).

No type is smaller, and nothing else on the page moved; the stills still change between two systems' words (AWC-OS's
until 15.75 s).

**Measured** (the caption's solid darkness, its box grown by its 14/22px inset and 22px shadow spread, against the refused
program where it waits at the opening, its place in the frame from the render's own camera mapped through
`object-fit: cover`): at 1440 × 900 clear by 4px, and at 390 × 844 clear by 1px in English and 12px over its lower edge
in Arabic, both within the darkness's soft edge; the old first caption alone was clear there by 66px and 34px. On screens
shorter or narrower than the frame was composed for, the caption sits over the program's lower part, the opening and the
gap it stops short of still in view: 1280 × 720 by 52px (the old first caption was clear by 10px), 375 × 667 by 58px (the
old one already covered it by 25px), 320 × 844 by 76px (the old one was clear by 34px). The words' window is 2.75 s of
the scene where the condition and route had 1.1 s: 1.375 screens of scroll, 1.125 fully shown, against 0.55 and 0.30.

Observed on this build (Chrome 155.0.8059.85, 2026-10-21): reading ink over the film and the passage on both front doors,
under a dark and a light device setting, at three viewports, 1,400 element samples, none below 4.5:1, worst 4.9:1 (the
film's statement on a phone, as before); AWC-OS's caption 6.11:1 at worst, its condition (CY-SEM-003 PASS). Both pages
settle to no frame, timer or playing media in every profile once the scroll stops; at CytherCAD's figure the passage
shows exactly the frame its moment names, and under reduced motion CytherCAD's still stands; a scroll back into the
passage is answered with one frame and no media or timer; the worker caches this build and serves it offline
(CY-TEMP-001 PASS).

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_73B4CD7CEF71A0F3`), 59 of 59 served paths matching the artifact.

## 5z. The first route out of the film: ADII's evidence, the contact page, and back — 2026-10-21

Build `B8E83779898CD5AB` (`#reading_ink_B8E83779898CD5AB`, `#film_settle_B8E83779898CD5AB`).

**The owner's direction** (2026-10-21, pasted): the passage is done, but the paths out of it have not had the same
treatment. Each evidence destination needs a composed arrival (where the link lands, what appears first, how much there
is to read, how to return or make contact), its artifact and its limits intact, quieter than the front door and sharing
its type, identity and care; *Talk to us* needs an arrival that continues *Tell us what must never happen.*, easy to
describe the system, the proposed use and the unacceptable outcome without a long questionnaire, and then a real
delivery check; Arabic needs an introduction to each system's evidence before the visitor crosses into English; and the
site's identity must hold outside the cinematic page (shared-link previews, titles, the contact screen, the missing
page), with no remnants of an earlier design. First, one complete route, homepage → ADII evidence → contact → return, at
desktop and phone sizes, in English and Arabic, with the real evidence; then AWC-OS and CytherCAD.

**Found, before anything changed.** *See what this is based on →* landed on `adii/#run`, the recording, 498px (desktop)
and 623px (phone) below the page's top: past its headline and past its limitation (*A research project … no deployment is
claimed*). The page kept the light design of its first publication, an ADII logo in place of the company's, and a
footer reading *ADII · Group 05 · 2026*; *← CytherAI* returned to the top of the front door, not to the passage. *Talk to
us ↗* opened the mail app directly. The contact page, like the brief, the legal pages and the 404, still spoke the retired
document register in system fonts: *COMMUNICATION PROTOCOL · Initiate Contact*, a *Transmission Protocol* table, name,
email, organisation, message and a consent box; *DOC-2026-002 · Capability Brief*; *404 · No Record*.

**Now: the rooms** (`css/room.css`). The pages a visitor reaches from the front door are rooms of it: its type, its tokens
(the room adds a lifted ground and a field's edge), its seal lockup going home and its footer, dark in either device
theme, no motion, the artifact the loudest thing in the room.

- **ADII's evidence** (`adii/`) opens on its arrival: *01 · ADII · The recorded run*, *A number looked wrong. Changing it
  was a separate decision.*, what the run shows in four sentences taken from its own text (the revenue drop, the staging
  filter ADII traced it to, its answer *Fix it* given only after the authorizer allowed the change and the validator
  accepted it on a rebuild from a frozen copy, and *The AI that proposed it didn't approve it*), then its limitation,
  beside the recording; on a phone the headline, the limitation and the recording come first (the recording's foot at
  557 of 844px; at 568 of 900 on the desktop), and what it shows follows. Under it, *Tell us what must never happen →*
  and *← Back to the passage* (`../#adii`, where the visitor left); then the run as text and the team with their CVs,
  verbatim. The *Group 05* footer gives way to the company's.
- **The Arabic introduction** (`ar/adii.html`): the same arrival in Arabic, the recording (its interface in English, said
  so), and a marked link to the English text and team; the Arabic front door's route lands here instead of on the English
  page.
- **The contact room** (`contact.html`, `ar/contact.html`) continues *Tell us what must never happen.* with three short
  answers, the system, what AI would do in it, and what must never happen, composed into one readable email for the
  visitor's own mail app (subject *What must never happen: <the system>*, the three answers labelled in the body). The
  transport stays `mailto:` by design: nothing passes through the site, which keeps nothing and never says a message was
  sent (*This page sends nothing and cannot see whether it arrives*); without the script the form posts the three answers
  to `mailto:`. Name, email, organisation and the consent box are gone (the visitor's own mail account carries who they
  are, and nothing reaches the site to consent to); the other addresses (security, NDA, a PGP key on request) stay,
  quietly. *Talk to us →* on both front doors now lands here; *← The three systems* returns to the passage.
- `pages/privacy.html` describes the contact page as it is now; the ADII poster, named as a link preview from outside
  `adii/` for the first time, has its receipt (IMG-014). The pages the rooms replaced are `backup/before-rooms/`.

**Checked.** `tools/test-site.py` holds each room to its stylesheet, its home lockup and its footer, the room's tokens to
the front door's, and its inks (≥ 4.5:1 on the ground and the lifted ground; a field's edge ≥ 3:1); each fails on its
mutation in a throwaway copy (a token drifting from the front door's, a field's edge below 3:1, a room without its footer,
a room on the old stylesheet). The new pages join the seal, language-pair and `lang`/`dir` laws. In a browser, both
contact rooms composed the email above from three filled answers (English and Arabic), and no room logged an error or
overflowed at 1440 × 900 or 390 × 844. Mail for cytherai.com is routed (MX `mail.protonmail.ch`, SPF Proton's).

**Open, for the owner.** The real delivery check: send one message from the contact page on your phone and on your Mac,
in each language, and confirm it arrives at contact@cytherai.com. A very long Arabic answer makes a long link (three
short ones already make 1,239 characters, every Arabic letter percent-encoded), which some mail apps cut. The review of
the route itself. The *Group 05* footer is gone from ADII's page: say if it should stay. Next, in rooms: AWC-OS's
demonstration, CytherCAD's validation record, the legal pages and the 404, with one review of titles, previews and naming
across them.

Observed on this build (Chrome 155.0.8059.85, 2026-10-21): reading ink over the film and the passage on both front doors,
under a dark and a light device setting, at three viewports, 1,400 element samples, none below 4.5:1, worst 4.9:1
(CY-SEM-003 PASS); both pages settle to no frame, timer or playing media in every profile once the scroll stops, and the
worker caches this build and serves it offline (CY-TEMP-001 PASS). The rooms' inks are flat colours on flat grounds,
held by the static law above rather than a capture.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_B8E83779898CD5AB`), 61 of 61 served paths matching the artifact.

## 5aa. The owner's review of the first route: authorship, the draft, the way back, and links that take a click — 2026-10-21

Build `16109F1BC4218636` (`#reading_ink_16109F1BC4218636`, `#film_settle_16109F1BC4218636`). It replaces build
`9FB00C1E35255378`, the review's first answer, which was never committed; its provisional receipts were discarded unadmitted.

**The review** (the owner, 2026-10-21, pasted; a decision on the approach §5z describes, not yet an inspection of its
pages): keep the dark rooms, the three-question contact form and the CytherAI navigation. The darkness is an
art-direction choice, not a consequence of the retired warm-paper colours (as my report had argued): the visitor keeps
the passage's world, and the quieter layout and the stillness give the change of pace. The shared identity must keep
ADII's authorship explicit: the evidence page must make clear whose research and recorded run the visitor is seeing.
Keep the form free of name, email and organisation (the email gives a reply address, not necessarily a useful name or
organisation; the conversation can establish those) and free of a consent box, provided the privacy description matches
what the page does: what it does with the answers and when they leave the browser. §5z's *nothing reaches the site to
consent to* was too broad: consent is not the only privacy consideration, and the host's logs are separate from the form.
Plain questions; a button that names the next step, *Open email draft*, not *Send*, with *Your email app will open with
these answers. Review the draft and send it there.* near it; if no email app opens, the contact address and an easy way to
copy the composed message. And *Back to the passage* must restore ADII's position without replaying the opening or making
the visitor find their place. Opening a correctly composed draft and confirming its receipt are separate checks; the
second stays the owner's.

**Found, before anything changed.** The rooms' way back, `../#adii`, landed on the top of ADII's stretch, passage second
5, where no words show (its first fade in from 5 s), three and a half screens before the words the visitor had left by
(*See what this is based on →*, 11.2–12.8 s). Below 400 px the header's way back was hidden, and the Arabic page had no
other. The browser's own Back was exact while Chrome kept the page in its back-forward cache; without it, a return to the
top replayed the film (the landing's *Talk to us →*, then Back: the film from 0).

**Now.**
- **Whose work it is.** Under ADII's headline: *Built by Group 05: Malek Alhazmi, Joorie Alsakran, Ibrahem Altowalah and
  Nasser Alzaid.* and *Their roles and CVs ↓* (the team section, now `#team`); in Arabic *من بناء فريق Group 05*, the names in
  Latin, each kept whole on its line. Both come from the page as first published (its *Group 05* label and its *Built by*
  list); the company's footer stays, and the team section and CVs are unchanged.
- **The draft.** The review's three questions (in Arabic *على أي نظام تعمل؟* · *ماذا تريد أن يفعل الذكاء الاصطناعي؟* ·
  *ما الذي يجب ألّا يحدث أبدًا؟*), the first with an example; *Open email draft* with the review's sentence under it; then
  *If no email app opens, copy the message and send it to contact@cytherai.com from any account.* and *Copy the message*,
  which copies the draft whole (the address, the subject and the three answers) and says so in a status line. The draft's
  body is the three questions, each followed by its answer.
- **Privacy, as implemented.** The contact page says the answers stay in the browser until the draft opens and that it
  neither sends nor stores them; `pages/privacy.html` says when they leave it (to the visitor's own email app as a draft,
  and to CytherAI only if the visitor sends it, with the address and name their mail account adds), that *Copy the
  message* puts them on the device's clipboard and nowhere else, and that loading any page is logged by the host apart
  from the answers: the site is served by GitHub Pages, which logs and stores each visitor's IP address for security
  purposes, as GitHub states (docs.github.com, *About GitHub Pages*, *Data collection*, read 2026-10-21).
- **The way back.** ADII's route words on both front doors carry an id, `adii-evidence`; both rooms link to it (the
  header's way back, and one under the arrival, in Arabic too), and `js/film.js` brings their moment on arrival, the
  middle of their window (12 s), as keyboard focus already did: the evidence moment, not the exact scroll the visitor
  left from (corrected 2026-10-21 on the owner's live review, §5ab: left at 4,248 px, back at 4,320 px). A reload or a
  return through the history keeps the scroll the browser restores, and a return through the history never plays the
  film, even to the top. The contact page, reached from many places, goes back through the history when the visitor came
  from this site (`navigation.canGoBack`, which counts only this origin's pages) and otherwise to the three systems. The
  header's way back shows at every phone width (the narrowest gap at 360 px: 58 px).

**Checked.**
- `tools/test-site.py`: a law that each evidence room's links to its front door name the passage's words whose route
  leads to the room. In a throwaway copy it fails on each of four mutations (the old `#adii`; a bare `./`; the id moved to
  ADII's first words; the Arabic id removed) and passes on a no-op control and on the restored copy. 27 tests pass.
- Chrome 155, headless, English and Arabic at 1440 × 900 and 390 × 844: the rooms' way back lands at 12.0 s, ADII's
  condition and route shown whole, the film still (before: 5 s, no words). The browser's Back from ADII's evidence
  restores the same moment with and without the back-forward cache; without it, Back to the top now shows the statement
  still (before: the film replayed). Keyboard Tab still brings each route's moment, at the same scrolls as the live build.
  The contact pages composed the draft from three answers in each language; the copied message read back from the
  clipboard whole, and the status line said so. *← Back* returned through the history to the front door's statement, and
  to `#systems` when the page was opened directly. `navigation.canGoBack` was false for a page opened directly or from
  another origin, and true from this one.
- iOS Simulator (Safari, iOS 26.5; not a phone): the Navigation API is present, `canGoBack` true from this origin and false
  from another; `/#adii-evidence` and `/ar/#adii-evidence` land on ADII's route words, without the film, at 3 s and 10 s.
- The rooms at 1440 × 900 and 390 × 844: no console error, no overflow. ADII's recording ends at 610 of 900 px on the
  desktop and 640 of 844 on the phone, so the headline, the byline, the limit and the run share the first screen.

**Observed, not changed.** In headless Chrome at phone size, opening the Arabic front door at a fragment directly (typed,
or from another app: `/ar/#systems`, and `/ar/#adii` on the live build) did not scroll to it; following the same link from
a page did (6 of 6), and the English door and the desktop were unaffected. The rooms' way back does not depend on it
(`js/film.js` brings the words' moment). Not reproduced on a device.

**The passage's links took no click or tap** (the owner, 2026-10-21, after the review: *in the main page the three system
links are not clickable*). Found: from build `EB79D2894F4F8A29` (2026-10-20), which fixed the passage's words to the foot
of the frame inside their stretches, each stretch made a stacking context (`.passage{position:relative;z-index:2}`) that
held its words inside it, and the next stretch, transparent and later in the page, lay over them. At each link's moment
the pointer met `section#awc-os` over *See what this is based on →*, `section#cythercad` over *See the demonstration →* and
`section#return` over *Read the validation record →*, in both languages at 1440 × 900 and 390 × 844, and a real click or
tap did nothing; ADII's link had been dead to the pointer since 2026-10-20, AWC-OS's and CytherCAD's since they joined the
passage on 2026-10-21. Keyboard focus reached all three throughout, and every check of mine had followed links by
keyboard or by script, which no covering layer stops. Now the stretches make no stacking context and the words keep
their own z-index (`.passage{position:relative}`), and `tools/test-site.py` holds it: a stretch's rules, by class or by id,
may set nothing that makes one (it fails on the old z-index, on an isolation, on a transform, and on words without their
own z-index, in a throwaway copy; it passes the control). Checked with real input (Chrome 155: the pointer's target at each
control's centre, `elementFromPoint`, and a real mouse press on the desktop, a real touch on the phone): every link and
control a visitor can see on both front doors (the statement, each system's link at its moment, the close, the footer) and
in the four rooms is the one the pointer reaches, at 1440 × 900 and 390 × 844, and all twelve presses on the systems' links
open their pages (on the live build's code: 12 covered, 12 presses that did nothing, nothing else covered). The passage
looks as it did: under reduced motion its screens at seven moments, in both languages at both sizes (28), match the live
build's to within one level in 255 (the live build against itself varies as much).

**Open, for the owner.** The delivery check, unchanged from §5z: on your phone and on your Mac, in each language, *Open
email draft*, send, and confirm the message arrives at contact@cytherai.com; on a device with no email app, *Copy the
message* into webmail. The review of this exact build end to end: attribution, the limitation, the draft and its
fallback, and the way back to the passage.

Observed on this build (Chrome 155.0.8059.85, 2026-10-21): reading ink over the film and the passage on both front doors,
under a dark and a light device setting, at three viewports, 1,400 element samples, none below 4.5:1, worst 4.9:1
(CY-SEM-003 PASS); both pages settle to no frame, timer or playing media in every profile once the scroll stops, and the
worker caches this build and serves it offline (CY-TEMP-001 PASS). The rooms' inks are flat colours on flat grounds, held
by the rooms law in `tools/test-site.py` rather than a capture.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_16109F1BC4218636`), 61 of 61 served paths matching the artifact.

## 5ab. AWC-OS's and CytherCAD's evidence as rooms — 2026-10-21

Build `502593FFB37C9DEE` (`#reading_ink_502593FFB37C9DEE`, `#film_settle_502593FFB37C9DEE`). It replaces build
`588FDDD6D3EEC588`, never committed, whose CytherCAD pages named `js/manifest.js` in a comment: `tools/test-api.py` holds
that no served page names the record, and the comments now name `CytherManifest`, as the brief's does; its provisional
receipts were discarded unadmitted.

**The review** (the owner, 2026-10-21, pasted: an independent live review of build `16109F1BC4218636`, desktop, in an
in-app browser): the first route works, by clicks at visible coordinates (each system's link, ADII's authorship under its
headline, ADII to contact, the draft, contact's Back to ADII, ADII's return with its caption shown and the film still);
keep the design and the corrections. One correction to my report: *the same scroll position as when they left* is
stronger than the implementation; the reviewer left at 4,248 px and came back at 4,320 px, because the way back lands on
the middle of the caption's window: describe it as *returns to the evidence moment* (corrected in §5aa, in the return
law's docstring and in CLAUDE.md). And the remaining work: *the other two destinations have not received this treatment.*
AWC-OS's link still took an English visitor into the older Arabic-first evaluation page, with its original home link and
mailto invitation; CytherCAD's still landed at the general brief's cover, before its record: the next bounded extension
of the chosen design, not a reason to reopen the film or invent another concept. The reviewer did not repeat the
language and device matrix, the clipboard, contrast, the release suite, real email delivery, a physical iPhone or
VoiceOver.

**Now.**
- **AWC-OS** (`awc-os/`, English; `ar/awc-os.html`, Arabic, each with its own film: the page it replaces was bilingual,
  so both films and both texts are originals). The arrival: *02 · AWC-OS · The demonstration*, *Not every answer was
  allowed.*, *Developed by Al-Baseera (البصيرة) and presented at the AMAD 2026 FinTech Hackathon (Alinma Bank × Tuwaiq
  Academy)* (the film's own closing card), what the demonstration shows in three sentences from the page's own text and
  the film's (the engine runs, refuses with a Sharia-compliant alternative, or blocks; the 5% interest request refused
  before it reaches the customer; the zakat computed exactly, SAR 4,226.25, its trace opened; the over-promising takaful
  program BLOCKED and no rule relaxed), and its limit (*A hackathon demonstration: the MVP runs on an evaluation machine,
  not on deployed hosting, and the iPhone demo runs offline. No deployment is claimed.*), beside its film. Then, verbatim:
  how it decides (the pipeline, the shared Swift engine, the three verdicts, the measured failure retained, *unauthorized
  answers fail safely*), the four demonstration paths with the live MVP's note (its live session now asked for through
  the contact page, not a mailto), the film as text, and its source. The gateway's language toggle (`awc-os.js`) retired
  with it to `backup/before-rooms/awc-os/`; `noindex` stays, as the gateway had it. The posters (IMG-015) are each film's
  frame at 52.0 s, the engine's trace marked EXECUTED: the refusal at 34 s was the obvious frame, but its card names the
  halal alternative's Alinma product, and a poster and a link preview would put that name first (the Alinma plan is
  cancelled); the films and their text keep it, as the owner decided on 2026-10-19.
- **CytherCAD** (`cythercad/`, a room of its own; `ar/cythercad.html`, its Arabic introduction with the record in its
  original English). The arrival: *03 · CytherCAD · The validation record*, *0.00% invalid on an external benchmark,
  against 10.00% for DeepCAD.* (projected), what CytherCAD does (the brief's own description, and *on-prem, private and
  air-gapped*), what the figures establish (*Text2CAD-192 is an external, published benchmark that CytherAI does not
  operate, and DeepCAD's figure is the one published with the Text2CAD benchmark. The invalid rate is the share of
  generated CAD sequences that are invalid: whether the output builds, not whether it is the part described. The other
  figures come from CytherAI's own logs.*), beside the validation summary (the key outcome and the six figures, all
  projections). The meaning of the invalid rate and the source of DeepCAD's figure were checked against the benchmark's
  paper (Text2CAD, arXiv 2409.17106v1, §5.1: *The Invalidity Ratio (IR) is calculated to measure the proportion of
  invalid CAD sequences*; Table 1: DeepCAD 10.00, Text2CAD 0.93; read 2026-10-21). Then the record as the brief states it.
  `tools/project-manifest.py` writes both rooms, and `tools/test-projection.py` holds each to print every validation
  identifier. The brief keeps its own Exhibit A, unchanged.
- **The routes and the way back.** *Read the validation record →* lands on `cythercad/`; the Arabic front door's AWC-OS
  and CytherCAD routes land on their Arabic rooms (no longer on the English gateway and the English brief, marked
  بالإنجليزية). AWC-OS's and CytherCAD's route words on both front doors carry ids (`awc-os-evidence`,
  `cythercad-evidence`); each room's way back names them, and `tools/test-site.py` holds all six evidence rooms to it.

**Checked.**
- `tools/test-site.py` (28 tests), `tools/test-projection.py` and `tools/test-assets.py` pass. The extended laws fail, in a
  throwaway copy, on five mutations (the Arabic AWC-OS way back to its stretch, not its words; CytherCAD's way back to
  AWC-OS's words; the Arabic CytherCAD room on the old stylesheet; a validation row dropped from the CytherCAD room; the
  Arabic AWC-OS room without its marked English link), and pass on a no-op control and on the restored copy.
- Chrome 155, real input (`elementFromPoint` at each control's centre, a real mouse press on the desktop, a real touch on
  the phone), at 1440 × 900 and 390 × 844: every link and control a visitor can see on both front doors and in all eight
  rooms is the one the pointer reaches; the twelve presses on the systems' links open the right rooms (English routes
  the English rooms, Arabic routes the Arabic rooms); each of the six evidence rooms' *Back to the passage*, pressed,
  returns to its evidence moment (12.0 s, 14.325 s, 20.3 s), that caption alone shown and the film still.
- The rooms at 1440 × 900 and 390 × 844: no console error, no sideways overflow (CytherCAD's key outcome first ran 94 px
  past a phone's width, in a cell that never wrapped, and stands on its own line now); each artifact in the first screen
  (AWC-OS's film ends at 613 of 900 px and 607 of 844; CytherCAD's record beside its arrival, and after its limit on a
  phone). ADII's and the contact rooms are the same height as before.

**For the owner.** The posters' frame (the trace, not the refusal) is a choice you may reverse. The CytherCAD record as
published carries two things worth your eye: *Dimensional Accuracy ±3mm (n=35)* 99% above *±5mm (n=35)* 97% (a wider
tolerance usually passes at least as many), and *Status: Production-validated*; both are printed as the record states
them. *DeepCAD's figure is the one published with the Text2CAD benchmark* is my addition from the benchmark's paper; if
CytherCAD's 0.00% was measured on a different set of prompts from that published figure (a *-192* set, against the
paper's test set), say so on the page or tell me and I will. Still to come in rooms: the brief, the legal pages and the
404, with one review of titles, previews and naming. (Answered in §5ad, 2026-10-21, from the runs' own records: none of
the three stood as printed, and the record was corrected.)

Observed on this build (Chrome 155.0.8059.85, 2026-10-21): reading ink over the film and the passage on both front doors,
under a dark and a light device setting, at three viewports, 1,400 element samples, none below 4.5:1, worst 4.9:1
(CY-SEM-003 PASS); both pages settle to no frame, timer or playing media in every profile once the scroll stops, and the
worker caches this build and serves it offline (CY-TEMP-001 PASS). The rooms' inks are flat colours on flat grounds, held
by the rooms law in `tools/test-site.py` rather than a capture.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_502593FFB37C9DEE`), 65 of 65 served paths matching the artifact.

## 5ac. The brief, the legal pages and the 404 as rooms, and one review of titles and link previews — 2026-10-21

Build `9D49A66EBBC940D3`, superseded before it was admitted by `937C44578B6186B4` (§5ad): its observations below were
provisional receipts, discarded with the build, and the same probes were run again on its successor.

**The direction** (the owner, 2026-10-21): *do the brief, the legal pages and the 404, then one review of titles and
link previews.*

**Found, before anything changed.** The five pages still wore the cold-paper design (`css/cytherai.css`): light paper,
system fonts, a bar of links under a scope line (*PRIVACY · PUBLIC SURFACE*), *LEGAL* stamps and inline styles, which
their policies admitted with `style-src 'unsafe-inline'`. The brief spoke the retired document register (*DOC-2026-002 ·
Capability Brief*, section stamps *§01 … 04 / 04*, *EXHIBIT A*, record ids, *Disclosure: Public Surface*) beside two
illustrative figures; the 404 said *404 · No Record* over an *EMPTY PLATE*. Titles followed three patterns (*X —
CytherAI*, *X | CytherAI*, *404 · No Record | CytherAI*), and the front doors' title was the film study's working name,
*CytherAI — Everything changes. One thing holds.*, which the page never said (its statement, its card and its
description say *Let AI change things. Keep control of what changes.*). Previews differed: the rooms carried no
`twitter:card`, so a shared link fell back to the small card; ADII's declared no image size; no page named the site
(`og:site_name`); only the front doors declared their language; the cold pages' theme was paper (`#ECF0F4`). Once the
evidence routes moved to the rooms, the brief was linked only from the cold pages' bar and the 404.

**Now.**
- **The legal pages** (`pages/privacy.html`, `security.html`, `terms.html`) are rooms: the front door's lockup, *← The
  three systems*, their label (*Legal*, *Security*), their title, their dates, and their text word for word (the visible
  text from the title to the end compared before and after: identical, 550, 224 and 350 words); only the frame changed.
- **The brief** (`pages/brief.html`) is a room: *Two systems, and the record behind each.*, what it covers and what is
  under qualified review, the architectural constraints, CytherCAD's record (every row, the validation summary with
  every figure projected, and a link to its own room for what the figures establish), SijilOS's record (every row), and
  qualified access (*Request a briefing*, the NDA address). Twenty-two facts of the old brief, each found in the new.
  The document register and the illustrative figures are gone; the section ids are the document's, so its links land.
- **The 404** is a room served at any depth (every URL absolute), in English and Arabic: *Nothing is published at this
  address.*, why that may be, and the ways on (the three systems, the contact page; the Arabic front door and contact).
- **Retired whole** to `backup/cold-paper-v1/`: the five pages as served, `css/cytherai.css`, the brief's two figures
  and the 404's plate with their generators (their receipts, IMG-003, IMG-004 and IMG-005, marked retired, their
  outputs moved with the bytes). `generate-integrity.sh`, `deploy.paths` and `sw.js` no longer name the stylesheet.
- **The way round.** *← The three systems* now lands on the passage's first words (`#principle`, an id on both front
  doors that `js/film.js` brings, as with the evidence words), and so does the contact room's fallback, which landed on
  a wordless second before. Every page's footer names the brief, the contact page, security, privacy and terms (in
  Arabic: الموجز among the English pages), and marks the one it is.
- **Titles and link previews, reviewed once.** Every title is *… — CytherAI*; the front doors lead with the name and
  their own statement (*CytherAI — Let AI change things. Keep control of what changes.*, and in Arabic the Arabic
  statement). Every shareable page previews with `og:site_name` CytherAI, its title, a description, its own URL, its
  language (`og:locale`, with the other as alternate where a pair exists), the large card, and an image of this site
  whose declared size and type are its real ones (ADII's poster now declares 1920 × 1080); every theme is the ground.
  The 404 carries no preview: it is served at every missing path and is not a page anyone shares.

**Checked.**
- `tools/test-site.py` (28 tests): the rooms law now covers the brief, the legal pages and the 404; two laws retire with
  the cold-paper design (the bar's navigation, the subpage inks) and one replaces the bar (every footer names the site
  and marks its page); the seal law reads every page as dark; the policy law no longer admits inline style; and a new
  law holds titles and previews (the declared image sizes read from the files). In a throwaway copy, eight mutations
  fail (the old front-door title; an image size that is not the image's; a page without the large card; an Arabic page
  previewed as English; a footer without the brief; the privacy page not marking itself; inline style admitted again;
  the 404 on another stylesheet) and the control and the restored copy pass. `tools/test-projection.py`,
  `tools/test-assets.py` and `tools/test-api.py` pass.
- Chrome 155, the five pages at 1440 × 900 and 390 × 844 (the 404 served, as GitHub Pages serves it, at
  `/no/such/deep/page`): the room's stylesheet and fonts load at any depth, no sideways overflow, no console error
  besides the 404's own status.

- Chrome 155, real input (a real mouse press on the desktop, a real touch on the phone): from the brief, the three legal
  pages, the 404 (both its English and its Arabic way) and the contact rooms arrived at directly, *The three systems*
  lands on the passage's first words (3.2 s, *One principle. Three systems.* shown alone, the film still), in both
  languages at both sizes; the six evidence rooms still return to their moments; every link and control a visitor can
  see, on both front doors and all thirteen rooms, is the one the pointer reaches, and the twelve presses on the
  systems' links open the right rooms.
- The register law now refuses any document number (`DOC-20xx-nnn`), so the brief's cannot return: it fails on
  *DOC-2026-002* put back in a throwaway copy and passes the restored one.

**For the owner.** The front doors' title changed from the film study's name to the page's statement: say if the
study's line should stay. The AWC-OS rooms keep `noindex`, as the evaluation gateway had it; every other page may be
indexed. Previews are cached by the services that show them (Slack, LinkedIn, iMessage, X): a page shared before this
build may show its old card until the service refetches it.

Observed on this build (Chrome 155.0.8059.85, 2026-10-21): reading ink over the film and the passage on both front doors,
under a dark and a light device setting, at three viewports, 1,412 element samples (the footer's *Brief* among them),
none below 4.5:1, worst 4.9:1 (CY-SEM-003 PASS); both pages settle to no frame, timer or playing media in every profile
once the scroll stops, and the worker caches this build and serves it offline (CY-TEMP-001 PASS). The rooms' inks are
flat colours on flat grounds, held by the rooms law in `tools/test-site.py` rather than a capture.

## 5ad. The production handover reviewed: the records behind two systems' claims, the journey observed again, load, search and operations — 2026-10-21

Build `9BD0C72EFFCAE053` (`#reading_ink_9BD0C72EFFCAE053`, `#film_settle_9BD0C72EFFCAE053`). It supersedes
`9D49A66EBBC940D3` (§5ac), which was never admitted.

**The direction.** The owner pasted a review on 2026-10-21. It kept the design and named six things to close before the
production handover could be called complete:
1. the strength of CytherCAD's claims;
2. mail that reaches a person;
3. device and accessibility evidence on this experience;
4. a load baseline;
5. deliberate search visibility;
6. an operational handover.

Then the candidate is released through the existing process.

**1. CytherCAD's record, checked against its runs' own files.** Read on 2026-10-21, read-only, from two sources:
- the CytherCAD repositories on the owner's Mac (`~/Desktop/cythercad`, `~/Desktop/cythercad_v1.1`): `docs/v11_status.md` of 2026-04-09, the April result files under `archive/legacy_evals/sprint/` (their checksums of 2026-05-11 match), `CHANGELOG.md`, `eval/`, and `docs/BENCHMARK_LEDGER.md` of 2026-07-19;
- the Text2CAD paper (arXiv 2409.17106v1, §5 and Table 1).

The six rows came unchanged from the owner's page of 2026-04-16 (`6f61ef5`), and none had been checked against a run
before. §5ab transcribed them. Its room's *Text2CAD-192 is an external, published benchmark that CytherAI does not
operate* was my own transcription of the brief's *External · Published · Not operated by CytherAI*.

| As printed until now | What the records show | Now |
|---|---|---|
| *0.00% invalid rate on Text2CAD-192, … an external benchmark CytherAI does not operate* | CytherAI chose 192 descriptions from the Text2CAD dataset: 48 for each of four kinds of operation, 12 of each at each of its four levels of detail. CytherAI ran the test on 2026-04-16 (`text2cad_v3_final.json`): one part per description from each of its two ways of reading one. Invalid: 0 of 192 on one way, 1 of 192 on the other (a program left incomplete). Valid meant the program ran and the kernel's topology check passed. Until 2026-05-06 a part whose fillet or boolean step failed kept its earlier shape and counted as valid (`CHANGELOG.md`). Not run again since | *In CytherAI's own test of April 2026, 1 of 384 parts was invalid*, with its conditions beside it, in the rooms and the brief (projected, `T2C192-INV-1-384`; the Arabic room's word order derived from the same string). The front doors print no figure |
| *against 10.00% for DeepCAD* (and Text2CAD's 0.93%) | The Text2CAD paper's own test: expert-level descriptions only, its own test set (size not given) and its own check, with DeepCAD driven through a layer its authors trained. Copied as constants | Withdrawn. The room says figures published for other systems come from another test and are not compared. The owner's ledger of 2026-07-19 says rows of different protocols are never ranked against each other |
| *GVR · Constrained Beam (n=100) 100%* | No such run. Beam figures elsewhere are V1.0 runs whose outputs were identical; on v1.1, 0 of 200 valid under beam (2026-05-06) | Withdrawn |
| *GVR · Completion (n=100) 100%* | No source names the row. The nearest run is 100 of 100 on 100 descriptions CytherAI wrote, after its decoding had been adjusted on failures seen on those same descriptions | Withdrawn |
| *Dimensional Accuracy ±3mm / ±5mm (n=35) 99% / 97%* | The source reads ≥3 mm and ≥5 mm *compliance*: with a manufacturing minimum of 3 or 5 mm set, 426 of 427 and 416 of 425 generated dimension values met it, over 50 generations without a description each. This is not accuracy against a requested size, and there is no n of 35. A stricter minimum is met less often, hence the inversion the review saw | Withdrawn |
| *Multi-Op Accuracy · Encoder (n=35) 91%* | 32 of 35 outputs used two or more operations. That is a rate, not an accuracy, and the raw output is not on record | Withdrawn |
| *Status: Production-validated* | No source uses the phrase. No deployment, customer or pilot is on record; the records of May and August 2026 say none exists | Withdrawn |
| *Verified: Log + external benchmark* · *Benchmark source: Text2CAD-192 · External · Published · Not operated by CytherAI* | The test is CytherAI's | *Verified: CytherAI's evaluation log* · *Test set: 192 descriptions chosen by CytherAI from the Text2CAD dataset (Khan et al., NeurIPS 2024)* |
| *Parameters: 16.1M* | That is the S configuration. The test ran the 5.5M XS decoder, which the records name as the production choice | Withdrawn |
| *Kernel-backed verification confirms dimensional accuracy post-generation* (the front door: *checks the dimensions afterwards*) | The kernel checks that the solid is valid. CytherCAD's own decks say it does not take exact dimensions from free text | *checks the geometry after generation* (the front door: *checks the result afterwards*) |

What the records support is kept: *on-prem, private and air-gapped* (the v1.1 server's air-gap mode, done in April 2026)
and the methodology line. The six rows as first printed stand in `backup/cold-paper-v1/pages/brief.html`. The record's
checksum moves from `75D1:89D1` to `5290:7C3B`. No served asset derives from it, and the retired derived assets keep the
state they record.

**SijilOS's record, checked the same way.** It was not in the review, but the same rule applies. Read on 2026-10-21 in
`~/Projects/SijilOS`, in the owner's SijilOS documents, and on zatca.gov.sa.

| As printed until now | What the records show | Now |
|---|---|---|
| *ZATCA Phase 1 · Kingdom of Saudi Arabia · Certified compliant · April 2025* | ZATCA does not certify Phase 1 solutions. Its e-invoicing FAQ asks *Should my electronic system be certified by ZATCA or a 3rd party for Phase 1?* and answers *No*. The earliest SijilOS code on the owner's Mac is from February 2026, and the owner's deck of May 2026 asks to *initiate ZATCA portal registration* | Withdrawn. In its place: *It produces the QR code that ZATCA's Phase 1 e-invoicing rules require* (the code does) |
| *Live beta · 2 production environments* | The owner's roadmap of March 2026 says *Phase 1 blocks go-live*, with every audit issue open. The deck of May 2026 asks to *approve Phase A pilot* | Withdrawn. In its place: *No certification, deployment or pilot is claimed* |
| *Event-Sourced Ledger Engine* · *Event-sourced · Immutable log* · *Stores intent over time rather than current state* · *Financial-grade* | Orders are edited in place and read as the source of truth beside the event log; the roadmap says events and tables are both treated as the source of truth. Nothing enforces the log's immutability, and financial issues are open in the audit tracker | Withdrawn. In its place: *Offline-First Ledger*, *On-device · Offline-first* |
| *Zero core cloud dependency · Full offline operation* · *On-prem · Offline-first* | The code imports only Apple's frameworks and makes no network call | Kept: *running on the device and fully offline-capable, with no cloud service at its core* |

**2. The visitor's journey, observed again on this build.** Chrome 156, headless, with real input only: CDP mouse, touch
and key events, and `elementFromPoint` for what a pointer would reach.
- **The film's stop (WCAG 2.2.2).** The film moves on its own for 12 s, once. The header's *The three systems ↓* is in
  view and on top from its first frame. It was pressed at 0.3 s, 5 s and 9.5 s, in both languages: by mouse and by
  keyboard (two Tabs, then Enter) at 1440 × 900, and by touch at 390 × 844, 18 presses in all. Each stopped the film
  (the still state, nothing playing, its source dropped) and landed on the three systems.
  - Below 360 px the header drops the route to save room. There a swipe, the wheel, Space or PageDown each stop the film,
    which yields once the page is a quarter screen down; ArrowDown's 40 px steps take several presses.
  - Reduced motion never plays it.
  - Evaluated: a way to stop the film exists throughout playback at every width, so no *Skip film* control was added. The
    one remaining judgment is that the route names where it goes, not that it stops the film.
- **Keyboard.** Once the statement stands, each front door has 15 tab stops, each one shown when focused and with a
  visible focus ring. Every route opens its room on Enter, and its way back returns to its moment with the film still. The
  contact room's *← Back* returns through the history, from the back-forward cache.
- **Reduced motion, and autoplay refused** (`play()` rejected, as in Low Power Mode). At both sizes and in both languages,
  the still state and the whole statement appear at once and Replay is offered (*Play the film* under reduced motion).
  Past the film, each system's still stands at its moment, with nothing playing.
- **A phone turned mid-film.** The portrait film plays on in the landscape window and fills it, softer but with its words
  legible. At its end the landscape composition and the statement stand.
- **Zoom.** At 200 % (720 × 450) all fifteen pages fit with nothing cut. At 400 % (320 × 256) every page reflows without
  sideways scroll, but the passage's fixed words reached past the top of the window, where nothing could scroll them back:
  - AWC-OS's words, by 88 px in English and 94 px in Arabic;
  - CytherCAD's English words, by 22 px;
  - and the smallest phone on its side (568 × 270) cut AWC-OS's Arabic words by 12 px.

  Now, in a window at most 300 px tall (or 359 px wide and 360 px tall), the words scroll within themselves on their own
  ground. At every other size their computed style is unchanged, checked at 1440 × 900, 390 × 844, 844 × 390,
  667 × 325, 568 × 320 and 360 × 640. The statement and the close are whole at 400 %.
- **The contact draft.** A realistic message was typed into each field with real input, in English and in Arabic, and
  again with a middle answer four times as long. The draft that *Open email draft* hands over and the text that *Copy the
  message* copies are exactly what was typed, subject and body. Pressing the draft leaves the page where it is.
  - Draft links: 1,262 and 3,218 characters in English, 3,834 and 9,756 in Arabic, since each Arabic letter becomes six
    characters.
  - Whether every visitor's email app accepts the longer drafts is for the delivery test to show (§5f). The copy route
    carries any length.
- **Not observed here; the owner's (§5f):** native Safari, a physical iPhone, VoiceOver in both languages, a slow real
  network, and mail arriving.

**3. Load, measured in the lab.** No visitor data is collected, and none is claimed. Chrome 155 ran with Lighthouse's
presets as DevTools applies them:
- *desktop*: 10 Mbps, 40 ms, CPU 1×, 1440 × 900;
- *slow 4G*: 1.47 Mbps, 562 ms, CPU 4×, 390 × 844.

Each was measured on a first visit (empty cache, no worker) and on the return, against this build served locally and
against the live origin (`502593FFB37C9DEE`, whose film and script are this build's).

| Profile, visit | First paint | Film starts | Statement | LCP (element) | CLS | Longest interaction |
|---|---|---|---|---|---|---|
| Desktop, first, this build | 0.24–0.25 s | 0.41 s | 11.0 s | 11.7 s (the statement) | 0 | ≤ 32 ms |
| Desktop, return, this build | 0.04–0.06 s | 0.14–0.16 s | 10.8 s | 11.4–11.5 s (the statement) | 0 | ≤ 24 ms |
| Desktop, first, live | 1.3–3.1 s | 1.6–4.1 s | 12.2–14.8 s | 12.8–15.4 s (the statement) | 0 | ≤ 40 ms |
| Desktop, return, live | 0.06–0.07 s | 0.04–0.06 s | 10.7 s | 11.3 s (the statement) | 0 | 16 ms |
| Slow 4G, first, this build | 1.5–1.6 s | 3.0–3.1 s | 7.7–8.2 s, the film stalled | 4.3 s (a film sentence) | ≤ 0.0002 | ≤ 32 ms |
| Slow 4G, return, this build | 0.08–0.10 s | 1.0 s | 6.2 s, the film stalled | 2.1 s (a film sentence) | 0 | ≤ 32 ms |
| Slow 4G, first, live | 2.6–3.0 s | 4.3–5.6 s | 9.5–10.8 s, the film stalled | 5.5–6.7 s (a film sentence) | 0 | ≤ 32 ms |
| Slow 4G, return, live | 0.09–0.10 s | 0.08–0.10 s | 9.3–9.8 s, the film stalled | 4.4–9.8 s (a film sentence) | 0 | ≤ 32 ms |

Each range covers both front doors. The longest interaction is the lab's stand-in for INP: two Tabs, then a press on the
header's route, read from the page's Event Timing entries. A first visit on the desktop receives 6.3 MB in its window
(the film, then the passage, whole by 5 s on this build).

- **LCP.** By Chrome's measure, LCP is the statement. It appears when the film reaches it (10.6 s of film), or earlier
  when a stalled film gives way to the still composition. So LCP stays above the 2.5 s mark by design, not by waiting.
  What a visitor waits for is the film's first frame and the header's route, at the *film starts* column.
- **Slow 4G.** The film cannot keep pace on slow 4G. The stall rule (`STALL`, 2 s behind) gives way to the still
  composition and the statement, as designed (§5n). The passage then loads behind the stills.
- **Field data.** The PageSpeed Insights API refused the query (its shared daily quota, 2026-10-21), so none was read.
  Search Console's Core Web Vitals report is the owner's (`docs/operations.md`).

**4. Search.**
- Every shareable page names its canonical URL, which is its `og:url` (the directory for an index page).
- `robots.txt` admits every crawler and names `sitemap.xml`. The sitemap lists twelve pages; it leaves out the 404 and
  AWC-OS's two `noindex` rooms, which keep the evaluation gateway's setting (the owner's decision).
- Language pairs already name each other both ways (`test_each_language_names_the_other`).
- `tools/test-site.py` holds the canonical link to `og:url`, and the sitemap to the indexable pages.

**5. Operations.** `docs/operations.md` records:
- the moving parts as observed: GitHub Pages; Namecheap DNS and registration to 2027-08-28, with the transfer lock on; the
  Let's Encrypt certificate to 2026-12-14; Proton Mail with SPF, DKIM and DMARC; and no GitHub domain-verification record;
- what only the owner can settle;
- a monitor that checks the pages' words, not only their status;
- the origin check after every publish and weekly;
- the restore.

The restore was rehearsed outside production. `rollback/16109F1BC4218636` was restored from its branch (`git archive`)
into a local origin and ran as the site: `tools/probe-settle.py` PASS on both front doors, its worker installed and
serving offline.

**Checked.**
- `tools/test-site.py` (29 tests: the preview law now requires the canonical link; a new law holds the sitemap and
  robots.txt). In a throwaway copy, nine mutations fail and the control passes:
  - a page without its canonical link;
  - a canonical naming the `index.html` variant;
  - two canonical links;
  - the sitemap missing a page;
  - the sitemap listing a `noindex` page;
  - the sitemap listing the 404;
  - a listed page turned `noindex`;
  - robots.txt without the sitemap;
  - robots.txt withholding everything.
- `tools/test-projection.py`. P3 now holds the front doors to no projection. P5 refuses the withdrawn names
  (`outcome:cad`, `…:deepcad`). P7 now searches for every value the record holds, printed or not. Four mutations fail and
  the control passes:
  - a figure put back on a front door;
  - the withdrawn comparison put back in the room (the projector refuses it);
  - the Arabic figure typed as a literal (the old P7 missed it);
  - the English figure typed as a literal in the brief.
- `tools/test-assets.py` and `tools/test-api.py` pass.

**For the owner.**
- **Claims.** CytherCAD's and SijilOS's records are corrected to what their own records show. Before any CytherCAD figure
  returns to the front door, run a current evaluation (the 192 descriptions under today's check, with its protocol
  published). Restore a withdrawn row only with the run that supports it.
- **The rest of the review is yours,** in `docs/operations.md`: the mail and its monitoring, the device pass, Search
  Console and AWC-OS's `noindex`, the domain's verification and renewal, and account recovery.

Observed on this build (Chrome 156.0.8078.48, 2026-10-21):
- **Reading ink** over the film and the passage on both front doors, under a dark and a light device setting at three
  viewports: 1,358 element samples, none below 4.5:1, worst 4.9:1 (CY-SEM-003 PASS).
- **Settling:** both pages settle to no frame, timer or playing media in every profile once the scroll stops, and the
  worker caches this build and serves it offline (CY-TEMP-001 PASS).
- **Real input:** 16 landings on the passage's first words; the 12 evidence moments; 50 sweeps of everything a visitor
  can see, none covered; and the 12 presses on the systems' links, each opening its room.
- **The pass above:** 18 presses that stop the film; Space and PageDown, typed, stopping it in 8 of 8 cases at 400 % and on
  the desktop; the keyboard routes; reduced motion and refused autoplay in 8 of 8 cases; 30 page-zooms with nothing cut;
  the contact drafts.
- **All fifteen pages** at 1440 × 900 and 390 × 844: no sideways overflow, and no console error besides the 404's own
  status.

The live origin's check (CY-ORIGIN-001) follows the owner's publish.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_9BD0C72EFFCAE053`), 63 of 63 served paths matching the artifact.

## 5ae. The passage downloaded whole, and its place kept when the viewport changes — 2026-10-22

Build `5F31ACE5CE649983` (`#reading_ink_5F31ACE5CE649983`, `#film_settle_5F31ACE5CE649983`). It follows the live
`9BD0C72EFFCAE053` (§5ad).

**The review.** The owner pasted it on 2026-10-22. It measured the live build and a local copy of it, and it withdrew
the earlier implication that the front door's performance was settled:
1. Turning the viewport skips part of the story. The resize handler re-measured the stretches and re-read the moment
   from the unchanged scroll offset. This was confirmed on the live site, at phone size.
2. In two portrait runs of the local copy, the passage stayed on its stills. Its paused video had stopped downloading
   at 17.743 of 25 s with readyState 4, while the loader waited for the whole clip. This was not established on the live
   origin.
3. Desktop scrolling was responsive.
4. Full-file transfer times from the live site: portrait film 1.97 s, portrait passage 2.08 s, desktop film 2.73 s.

**Reproduced before anything changed,** by a new regression probe, `tools/probe-passage.py`, on `9BD0C72EFFCAE053`:
- **Loading.** The probe's server answers the video element's own requests for the passage with its first 60 %, then
  nothing more. In all four cases (both front doors, a phone upright and on its side) the passage never became active:
  15 of 25 s buffered, readyState 3 or 4, no `scrub`.
- **Place.**
  - A phone-sized window turned at ADII's, AWC-OS's or CytherCAD's words landed at 25.9 s, past the passage (the close).
    Turned back, it landed at ADII's words, wherever it had started.
  - A desktop window resized from 1440 × 900 to 1100 × 700 moved the visitor from ADII to AWC-OS (12 → 15.4 s), from
    AWC-OS to CytherCAD (14.3 → 18.4 s), and from CytherCAD to the end (20.3 → 25.5 s).
  - A phone turned under Chrome's mobile emulation kept its moment without the page's help: Chrome anchors a turned
    mobile page itself. A window has no such anchor.

**Now (`js/film.js`).**
- **Loading.** The passage downloads whole, by a request of its own (`fetch`), and the video plays it from memory
  (`blob:`). As before, it is asked to play and paused at once, since iOS shows a clip's frames only then. It is ready
  once the download has ended and its first frame has arrived; the video element's buffering no longer decides. A
  failed download leaves the stills, as before. The front doors' CSP admits exactly this, `connect-src 'self'` and
  `media-src 'self' blob:`; every other page still connects nowhere (`tools/test-site.py`).
- **Place.** The page remembers the moment the scroll last named. A resize that changes the stretches scrolls back to it
  (`place`, which now carries on past the last stretch at its pace, as `moment` does). A resize that moves no stretch
  moves nothing (a phone's bars, under `svh`).
- **A turned phone** stands on the moment's still in the new orientation until that orientation's clip is whole.

**Checked.**
- **`tools/probe-passage.py` on this build: 22 of 22.**
  - Loading: 4 of 4, from memory, 25 of 25 s.
  - Place: 18 of 18. Every moment held within 0.005 s with its words shown, and once the turned clip was whole, its frame
    was within 0.002 s of the moment.
  - On `9BD0C72EFFCAE053` the same probe fails 16 of 22, as above. The proof came before the fix.
- **iOS Simulator** (iOS 26.5 Safari; an instrumented copy of this build, where a same-origin script scrolls and reports).
  - On both front doors the passage became active from memory (`blob:`, readyState 4) within 0.24–0.41 s of the page's
    script starting, in the order play, `loadeddata`, pause.
  - It followed the scroll to 12, 14.324 and 20.299 s, with the right words, and the frame is painted (screenshot).
  - The simulator cannot be turned from the command line, so rotation was not checked there.
- **Sustained touch scrolling** through the active portrait passage: Chrome 156 headless, 390 × 844, a 6.4 s swipe, in
  both languages, at CPU 1× and 4×.
  - 417 frames. Intervals were 16.7 ms median and 16.8 ms at worst, none over 33 ms.
  - The passage's frame trails the scroll's moment by 0.055 s of the passage (0.071 s at worst), about one frame of real
    time. At rest it equals the moment.
  - The 4× runs were identical. The page's own per-frame work is small, and video decoding runs outside the throttled
    thread, so this stands in for no slow phone's decoder.
- **`tools/probe-settle.py`** failed on this build at first: it counted the passage's `blob:` URL as a request leaving the
  origin. A `blob:` of the origin is memory the page made, so the rule now admits exactly that. A look-alike origin, a
  `blob:` from another origin and a `data:` URL still count as external.
- **The CSP law:** three mutations are caught and the control passes:
  - a room connecting to its origin;
  - a room admitting `blob:` media;
  - a front door without its passage's connection.
- **The suites:** `tools/test-site.py` (29), `tools/test-projection.py`, `tools/test-assets.py` and `tools/test-api.py`
  pass.
- **The journey, on this build:** 16 landings on the passage's first words, the 12 evidence moments, 50 sweeps with
  nothing covered, and the 12 presses on the systems' links. Also:
  - 18 presses that stop the film, and typed Space and PageDown in 8 of 8 cases;
  - the keyboard pass;
  - reduced motion and refused autoplay in 8 of 8 cases;
  - 30 page-zooms with nothing cut;
  - no console error on either front door.
- **Lab load** is unchanged but for the passage. A returning visitor now has it ready from the browser's cache: 3.3 s
  on the desktop and 6.2 s on slow 4G, where before the video element downloaded it again in pieces.

**Not observed here, and the owner's:** a physical phone turned; Safari's first visit on a real network; physical touch
scrolling.

Observed on this build (Chrome 156.0.8078.48, 2026-10-22):
- **Reading ink** over the film and the passage on both front doors, under a dark and a light device setting at three
  viewports: 1,358 element samples, none below 4.5:1, worst 4.9:1 (CY-SEM-003 PASS).
- **Settling:** both pages settle to no frame, timer or playing media in every profile once the scroll stops. The
  passage follows the scroll from memory, and the worker caches this build and serves it offline (CY-TEMP-001 PASS).

**Published, certified and reviewed independently, 2026-10-22.** The owner published this build and the live origin
passed (`f84a3ef`, release CERTIFIED). The reviewer then checked it again, on the live site and on an instrumented copy
of this build, and accepted both fixes, finding no remaining blocker in the cases checked:
- **The live site.** The Arabic passage, turned from 390 × 844 to 844 × 390 and back, held AWC-OS's moment (14.220379 s
  to 14.220512 s and back) and CytherCAD's (20.220379 s to 20.220512 s), each with its words, condition and link, with no
  sideways overflow. The portrait passage played from `blob:`, 25 of 25 s buffered, and advanced through AWC-OS and
  CytherCAD as the page scrolled.
- **The instrumented copy** (390 × 844, Arabic, stepped scrolling on a Mac). Every figure below was recomputed here from
  the reviewer's raw samples (2026-10-22) and reproduces exactly:
  - 763 frame intervals while moving: 16.7 ms median, 17.6 ms at the 95th percentile, 34.3 ms at most, 2 over 33.4 ms;
  - 93 seeks, completing in 6.5 ms at the 95th percentile and 8.1 ms at most;
  - presented video frames within 0.0417 s of the moment asked for (one frame of the 24 fps footage, at the passage's
    end), so this was not a smooth page over a frozen image;
  - no long task, no layout shift and no script error.
- **The reviewer's limits.** Stepped scrolling on a Mac says nothing of a physical iPhone's touch, or of Safari on a
  constrained device.
- **A tab already open stays on its build.** Its first load after the publish came from the previous build's cache, and a
  reload brought this one. That is the worker's designed path (`sw.js`): a new build's worker waits and never takes over
  a page that may still be loading; once the film is still, the page lets it in, and the next load is the new build.
  No page is changed mid-visit.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_5F31ACE5CE649983`), 63 of 63 served paths matching the artifact.

## 5af. The audit of 2026-10-29: five findings fixed; the ADII CVs withdrawn — 2026-10-30

Build `21274C6BC7C41E15` (`#reading_ink_21274C6BC7C41E15`, `#film_settle_21274C6BC7C41E15`). It follows the live
`3FFE3B0DA1273F4B` (Both looked flat, 2026-10-25), which was published without its browser observations: the corpus read
`release: NOT_CERTIFIED`, its ink, settle and origin receipts naming `5F31ACE5CE649983`, and `publish.sh` does not read
the corpus.

**The audit.** A production-readiness audit of `a37a750` (2026-10-29; the owner pasted its summary on 2026-10-30)
confirmed 40 findings: five medium, 31 low and four informational. The five medium are fixed here, each reproduced
first and its check shown to fail without its fix:
- **`publish.sh` could publish a served file no commit records.** Since `5553a23` (2026-10-19) its dirty-tree check
  skipped untracked files, and `deploy.sh` ships any working-tree file `deploy.paths` names. It now also refuses a
  `deploy.paths` file git does not track, ignored ones included (`git ls-files --error-unmatch`). In a scratch
  repository an untracked served file passed the old check; the new one refuses it and passes it once committed.
- **A severity relabel took a row out of the release judgment.** `tools/vaic_validate.py` checked severity only on core
  and grammar rows and chose a scope's judged rows by severity, so CY-SEM-003 relabelled `Mandatory` left the projection
  with the corpus VALID. Each judged scope now has one severity (projection `mandatory`, origin `release_mandatory`), and
  any other is INVALID (`test_a_row_cannot_leave_judgment_by_a_severity_relabel`).
- **The boundary test could not see the kernel.** `biKernel` only ever met programs `biAdmit` had already closed, so a
  kernel that admitted everything passed every check. `CytherInstrument` now publishes it, and `tools/test-boundary.js`
  asks it directly about ten programs, each breaking one of its rules and no other: removing any one of its nine checks,
  or making it admit everything, fails the test, each by the one program it alone refuses.
- **The contact draft went stale on an emoji.** The subject cut the first answer at 60 UTF-16 units; an emoji across the
  cut made `encodeURIComponent` throw on every keystroke, and *Open email draft* kept an older draft without the later
  answers. Both contact pages cut by character now, their CSP hashes following. In headless Chrome (59 letters, an
  emoji, then a later answer) the previous build kept the stale draft and threw two `URIError`s on each page; this one
  carries the later answer and throws none.
- **Both looked flat's close was cut at 400% zoom.** In a 320 × 256 window its words (342 px, 360 in Arabic) overflowed a
  fixed box that clips: the first sentence and *The model proposes. The system decides.* lay above its top, and no
  scroll reached them. In a window that short the close now grows to its words in the page's flow (`css/film.css`):
  392 px (410 in Arabic), its words 14 px from its top, nothing outside it and no sideways scroll. The front doors'
  close, which fit, is unchanged there to the pixel, and every close is unchanged at 1280 × 1024 and 390 × 844.

The 31 low and four informational findings are not addressed in this build.

**The ADII CVs withdrawn (the owner, 2026-10-30).** The team's four CVs, with their phone numbers and personal email
addresses (§5t; kept by decision in §5u), are no longer published: removed from `adii/`, `deploy.paths` and the
reviewed set, the room's links to them gone (*Their roles ↓*), the Arabic room's link no longer promising them, and their
four URLs among the paths `tools/probe-origin.py` requires to 404. They are deleted rather than retired to `backup/`, at
the owner's direction; every earlier commit, the local rollback branches and the published repository's history still
hold them.

Observed on this build (Chrome 156.0.8078.49): reading ink over the film and the passage on both front doors, dark and
light, at three viewports, 1,370 element samples, none below 4.5:1, worst 4.9:1 (CY-SEM-003 PASS); both pages settle to
no frame, timer or playing media in every profile, the worker caching this build and serving it offline (CY-TEMP-001
PASS).

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_21274C6BC7C41E15`), 81 of 81 served paths matching the artifact.

## 5ag. The audit of 2026-11-05: the statement from the first paint, a way to talk in view, the page's edges — 2026-11-05

Build `1E9D8B04B52FE24F` (`#reading_ink_1E9D8B04B52FE24F`, `#film_settle_1E9D8B04B52FE24F`). It follows the live
`21274C6BC7C41E15`.

**The direction.** The owner pasted a production-readiness audit of the live site (2026-11-05; desktop Chrome at
1470 × 779 and 1200 × 665, no phone, Safari or cold-cache timing). Its verdict: technically production-grade, not yet as a
lead-generation site, for three reasons: the headline waits for the film, there is one weak path to a conversation, and
a public repository contradicts the site. Every claim was checked against the build before anything changed:

| The audit | Observed on `21274C6BC7C41E15` | Now |
|---|---|---|
| H1: statement and links hidden until the film's end; LCP 11.4 s | Until 10.6 s, not its end; LCP 11,280 ms, the `h1`. §5ad recorded this as by design; this audit reverses it | They stand from the first paint where they stood at the film's end. LCP 360 ms on the desktop preset, 1,568 ms on slow 4G (324 and 1,600 in Arabic), the `h1`; CLS at most 0.0004. Served locally: the live origin's first paint was 1.3–3.1 s on the owner's link (§5ad), so measure it again once published |
| H2: the header scrolls away | Confirmed | `.bar`, fixed and slim, with *Talk to us*: what a pointer reaches at every one of the page's moments. Below 480 px tall it scrolls away again |
| H2: the address a 10 px `<span>` | Confirmed, with two more on the contact pages | Every address a page prints is a `mailto:` link |
| H2: no reaction where no email app answers | Confirmed in the code | The press says what should be happening. Gmail and Outlook links carry the draft, the visitor's to follow, and `pages/privacy.html` says so |
| H2: a real endpoint or a booking link | A form service needs an account and a reply field the contact page deliberately lacks, and breaks what the privacy policy says | Not done: the owner's (`docs/operations.md`, 9) |
| H2: *Both looked flat. See why →* tells a first-time visitor nothing | Confirmed | *Looking right is not a test: a demonstration in light →*, its own page's words |
| H3: the repository calls `cytherai.com/awc-os/` a live instance; no description; a redirecting link | Confirmed; its README also lists an `OPERATIONS.md` it does not contain. This account has `push: false` | The rooms link `cytheraii/aws-os_mvp` directly. The rest is the owner's (below) |
| M1: 6.2 MB; stills on Save-Data or 2G/3G | The sizes are right. **`3g` is not a signal:** Chrome reported it (rtt 400, 1.5 Mbit/s) on a loopback server, and to the audit on a link that played the film, so that rule would take the film from healthy links | Save-Data and 2G: the stills, no film, no passage, no worker, 527 KB (544 in Arabic). `3g` keeps the film, whose `GUARD` and `STALL` measure the link itself |
| M1: re-encode, or add AV1/HEVC | The film is CRF 29 at `ref=16 subme=10` already. Against its CRF 23 master at the served size (SSIM): H.264 4.08 MB at 0.9689, HEVC 3.76 MB at 0.9704 (CRF 30), AV1 4.22 MB at 0.9754 (CRF 38): by interpolation about 12% and 20% at equal fidelity | Not done: 0.5–0.8 MB is not worth two more files, a codec branch and a new look on a certified film. Reported, not decided against: the owner's eye |
| M1: a CDN in front of Pages | Pages' limits are accepted (§7) | Not done: the owner's (`docs/operations.md`, 11) |
| M2: `#adii` and `#awc-os` land at 0 | **Not in English** at either of its viewports: five paths on the live origin landed exactly on the audit's own targets. **On the Arabic page under mobile emulation, on every load:** y 0, with no script involved. Bisected on copies, it took `dir=rtl`, the fixed words and the preloaded fonts together: the browser's own anchor is lost. Why the audit saw it in English was not found | The page goes there itself as it opens, which also ends the browser's anchor, and as the address changes, to the stretch's first words, since a stretch's own top is a wordless second. WebKit runs its anchor after the load all the same, so each stretch's `scroll-margin` takes that one to the same words |
| M3: *The three systems ↓* lands on an empty frame | Confirmed: opacity 0 at 779 px | It names `#principle`, at the bar too, and a press again from anywhere returns there |
| M4: hard video edges | Confirmed: neighbouring pixel rows jump 12 levels at the stage's foot, 19 at the footer's top | Gradients; at most 1.14 levels |
| M5: the *g.* over a slab; the opening sentence across one | The second confirmed. The first only in mid-fade (opacity 0.4, about 100 px of scroll): at rest the words' opaque darkness hides the slab, and it fades with them | The film's sentences are subtitles in the frame's darkest band. The fade is unchanged |
| Low: 10 px type, 34 × 13 px targets | Confirmed, and the rooms' footers and labels too | A 12 px floor (a law); every link outside a sentence at least 24 × 24 |
| Low: `/favicon.ico` 404 | Confirmed | The fitted seal at 16 and 32 px, computed (`tools/render-seal.py`) |
| Low: no structured data | Confirmed | One Organization block on each front door; a data block runs nothing, and no page logged a violation of its `script-src 'self'` |
| Low: AWC-OS missing from the sitemap | **Refuted as a defect:** both rooms are `noindex`, and `tools/test-site.py` requires exactly that omission | Unchanged. Whether they stay `noindex` is the owner's (`docs/operations.md`, 8) |
| Low: a 612 KB card | Confirmed | JPEGs, 186 KB and 181 KB, byte-identical on two runs; the PNGs in `backup/og-card-v2/`. The 300 KB limit is reported, not documented, by the services |
| Low: an empty draft | Confirmed | Nothing answered opens nothing and asks again |
| Low: Arabic legal pages; analytics | Both owner's: a legal text is for whoever answers for it, and a beacon breaks *zero external requests* | Not done (`docs/operations.md`, 11 and 12) |

**The creative change, for the owner's eye.** The statement could not simply stand where it stands: above it runs the
film's current, and stacking the three sentences there would cover the subject. So they became subtitles in the band
under the links, the frame's darkest, at about 40% of their old size. The statement's own place is unchanged, so the film's
end is the composition the owner approved; what is new is that the film plays behind it. The memory of *type is never
shrunk* concerned fitting a caption; this is a change of hierarchy, and it is the owner's to keep or reverse.

**The statement over every frame, at every size.** A statement that waits for the film's end meets one frame; one that stands
from the first paint meets them all, and each window crops them differently. `tools/probe-ink.py` sampled three viewports and
found nothing, so ten more were tried first, and its bound failed at three: the English statement at 4.13:1 on a short phone
(360 × 640), 2.26:1 on a phone on its side (844 × 390), and the Arabic at 4.02:1 on a laptop (1280 × 720), where the film's glare
lies behind its right-aligned text. Each is answered where it occurs, by darkness alone: across the film's width on a phone, a
band on a short window, a shade more behind the Arabic. The English composition above 760 px is unchanged. The probe now
samples 1280 × 720, 844 × 390 and 375 × 667 for good. On a phone's first screen the lower half of the film is therefore darker
through its whole length than it was.

**Two bugs the audit could not have seen, in the iOS Simulator, on the live build's bytes.** It is WebKit, not a phone: whether a
physical iPhone does either is not known, and the first is in §5f.
- **The passage moving behind the statement.** At rest after the film, the page reports the passage paused at 0, and the screen
  shows it running in real time: AWC-OS's jaws at 14 s, CytherCAD's part at 18 s, behind the statement. No script can see it. Asked
  to play and paused at once (§5ae), the clip's layer can go on, until a seek stops it; and a seek to where it says it is does
  nothing, so it now goes a frame past its moment, and the scroll names the moment once that lands. Screenshots tied to the page's
  own clock, in turn on one harness: **unfixed, 8 of 10 loads still moving; fixed, 0 of 10.** Both looked flat, which downloads and
  holds its sequence the same way, had the same bug, its fringes forming on their own: **5 of 10; fixed, 0 of 10.**
- **Every moment 8% early.** On these loads `svh` settled after the page's first measure (8.58 px to 7.96), with no `resize` event, so
  its map of scroll to moment stayed wrong for the visit: words dim where they should be whole, and the page's foot short of the
  passage's end. The pages watch the boxes now as well as the window (`ResizeObserver`). Both, because a `resize` comes before the
  frame's scroll answer and an observer after it: with the observer alone a turned phone lost its moment, which `tools/probe-passage.py` caught.

`tools/probe-ios.py` holds both, with three looks a language, since one load can miss the first.

**Found on the way.** The flat page shares the stage's rules, and raising the statement for the subtitles' band put its Arabic
label at 2.11:1 at 320 × 640: `tools/probe-flat.py` caught it and the raise is the front door's alone now.
The passage's words had a timed fade. `.say.on` took `.on`'s `transition: opacity .6s`, against this
repository's own law that the scroll alone fades them (with a timed fade on these words WebKit missed 16–24 frames a pass, §5w).
It surfaced as a probe that read a computed opacity below 1 half a second after a press. `.say` now sets `transition: none`
(`test_no_stretch_holds_its_words_beneath_the_next`). What it did to WebKit's frames on the live site was not measured.

**For the owner: the repository's change** (`cytheraii/aws-os_mvp`, which this account cannot write). In the README, replace
*Live instance: https://cytherai.com/awc-os/* with *Demonstration: https://cytherai.com/awc-os/ (the film and its record).
This MVP runs on an evaluation machine, not on deployed hosting, so there is no public live instance; a live session can
be requested through https://cytherai.com/contact.html.*, remove the `OPERATIONS.md` row, and give the repository a
description. Renaming it to match the product is the owner's choice; GitHub redirects the old name, and the rooms' two
links should then follow.

**Checked.**
- `./verify.sh` passes. `tools/test-site.py` has seven new laws and two widened. In a throwaway copy, 20 mutations each fail the law they
  should and the control passes: the statement given a cue, the bar not fixed, the first link naming a stretch, an address
  as plain text, a link to the wrong address, no Organization block, another city, a logo that does not ship, 10 px type
  (three ways), a timed fade on the words, a stretch's margin missing or wrong, a favicon that is not the computed seal, a card's declared type wrong.
- `tools/probe-arrival.py`, new, real input throughout: 98 rows, all PASS. In throwaway copies of the artifact, 18 mutations each
  fail the step they should and 9 controls pass: each gradient removed, no arrival as the page opens (the audit's y 0 returns), a first press or a press again doing nothing,
  the bar scrolling away or under the words, a draft of nothing opening, the press saying nothing, a long draft keeping
  its links, subtitles over the statement, the stage cutting it at 400%, the footer's links unpadded, the statement waiting
  for the film, Save-Data ignored, `3g` counted as lean, the worker registering anyway.
- `tools/probe-passage.py`: 22 rows, PASS. `tools/probe-flat.py`, for the stylesheet it shares: PASS.
- `tools/probe-ios.py`, new, the iOS Simulator's WebKit (iOS 26.5, an iPhone 16 Pro Max image; not a phone): 32 rows, all PASS: the statement and the bar from the first report, the film at real time behind them, the frame holding at rest on both pages, the words shown at every anchor, the foot at the passage's last second, in both languages. Run on the builds without each fix, its `rest`, `flat`, `words` and `foot` rows failed.
- Gmail's link, signed out, keeps its parameters through its sign-in redirect. Outlook's app loads at its address and
  receives them; its sign-in then runs in the page, so what it does with them cannot be seen from outside. Gmail answered 302
  to a link of 8,060 characters and 400 to one of 9,860, hence the 8,000 at which they give way. Neither link is documented
  by its service. **Signed in, the draft filling in is not observed: §5f.**

**Not observed here; the owner's (§5f):** native Safari, a physical iPhone or Android (the resting frame above all), VoiceOver, a slow real network, a real
visitor on Save-Data, the webmail links signed in, and mail arriving.

Observed on this build (Chrome 156.0.8078.80): reading ink over the film and the passage on both front doors, dark and light,
at six viewports, 4,462 element samples, none below 4.5:1, worst 4.91:1 (CY-SEM-003 PASS), the statement now measured at every one of the film's twelve seconds; both
pages settle to no frame, timer or playing media in every profile, the film taking its 12 s, the worker caching this
build and serving it offline (CY-TEMP-001 PASS).

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_1E9D8B04B52FE24F`), 82 of 82 served paths matching the artifact.

## 5ah. The owner's decisions of 2026-11-06: Arabic privacy and terms; Cloudflare held on two findings

Build `7F5250D087FF0962` (`#reading_ink_7F5250D087FF0962`, `#film_settle_7F5250D087FF0962`). It follows the live `1E9D8B04B52FE24F`, whose origin
check passed the same day.

**The direction.** The owner pasted a review of the decisions §5ag left them: keep the email composer and add a booking link; put
Cloudflare in front of Pages for headers and edge analytics, with Web Analytics off; publish Arabic privacy and terms; review the
terms' blanket confidentiality; index AWC-OS's pages once publication rights are clear. Its order: Arabic legal, Cloudflare,
edge analytics, indexing, the booking link. It corrected §5ag, which said Cloudflare could count visitors "with no script": true of
one of its two analytics products. Each claim was checked first (primary sources, read 2026-11-06):

| The review | Observed | Now |
|---|---|---|
| Keep the composer; no form backend | The contact page and both privacy policies describe exactly that | Unchanged |
| A booking link as a secondary action | Needs a link and a provider's name, which only the owner has | Not added (`docs/operations.md`, 9) |
| Arabic privacy and terms, *high*; links lead to English | Confirmed. SDAIA's guideline (v1.0, August 2024): a policy "shall be designed in a language suitable for the target audience". Article 4(7) of the Implementing Regulation's "appropriate language" concerns a data subject who lacks legal capacity, which law-firm summaries blur. Neither says Arabic is mandatory, as the review said | `ar/privacy.html` and `ar/terms.html`, in every Arabic footer, in the sitemap and the worker's precache. **Drafted from the English; no lawyer has read them; neither says which language governs (the owner's decision).** No compliance is claimed |
| (Not in the review) Consistent rights, retention and providers | Consistent between the languages, which a law now holds. **Not yet what SDAIA asks of a notice, in either language:** the legal name, phone and postal address, legal basis, mandatory or optional, withdrawing consent, recipients and storage locations, destruction, the rights to a copy, to complain to SDAIA and to compensation, a complaints mechanism | Listed for the owner and a lawyer (`docs/operations.md`, 12): several are facts only the owner holds, and none is invented here |
| The terms' blanket confidentiality | Section 4 declared whatever is shared "confidential", and a notice cannot do that | Section 4 now says the terms and the site create no such agreement, one exists only if separately signed, and not to send confidential information before one is in place. Unreviewed, in both languages |
| Index AWC-OS once rights are clear | The page is as described, with its canonical and `hreflang`, and Google does advise against `noindex` for canonicalization. Rights are not visible from here. Indexing makes *Alinma Bank × Tuwaiq Academy* and *Alinma Wakala Investment Deposit* searchable, and the linked README still says *Live instance* | Stays `noindex` (the owner: not yet) |
| Zone Analytics needs no script; Web Analytics injects one | Both confirmed. Stronger than the review: Web Analytics' automatic setup "is enabled by default" | Nothing enabled |
| Response headers by Transform Rules; HTML not cached by default | Confirmed. The Transform Rules page does not state Free-plan availability. MP4 is cached by default | Nothing enabled |
| Full (strict) once the origin's certificate is verified; keep Pages as the origin | **It holds on the day and is the risk at renewal.** The certificate expires 2026-12-14. Discussions #208641 and #210196 (Sept–Oct 2026) report this setup stuck in `bad_authz`, with 526 for every visitor, no staff answer, and one still stuck after 13 hours on DNS only. Users' reports; GitHub's documentation says nothing about proxies. Free-plan Origin Rules cannot route around it | **Held.** Keep the records DNS only |
| CDN caching, selectively | **Cloudflare's CDN terms (2026-09-28):** non-Enterprise customers "must use" specific Paid Services "to serve video and other large files via the CDN". Video is 30.7 of the 34.1 MB this site serves. Not caching it does not change that it is served through the CDN | **Held.** `docs/operations.md`, 11, has the risk-free next step |

Also new since the review, all from Cloudflare's own pages: Email Address Obfuscation is on by default and rewrites addresses with an
injected script, and Bot Fight Mode's JavaScript detections insert a script and cannot be disabled. Each would break these pages'
CSP or their byte identity, which `tools/probe-origin.py` would catch on HTML. Before any switch, both privacy policies must drop
*no analytics* and name Cloudflare; shipping that now would state a provider the site does not use.

**Checked.**
- `./verify.sh` passes. `tools/test-site.py` has a new law, `test_the_legal_pages_say_the_same_in_both_languages`, and five widened.
  In a throwaway copy, 16 mutations fail and the control passes: a paragraph, a list item or a section missing, a date differing
  either way, an address differing, a provider in one language only, a Latin word the English lacks, an Arabic footer back on
  the English policy, a page unmarked in its footer, a lost language link or `hreflang`, the page out of the sitemap or `noindex`, a script.
- `tools/probe-arrival.py`: 102 rows, all PASS, its targets now covering both new pages. `tools/probe-flat.py`: PASS, for the Arabic
  footer it shares. `js/film.js` is unchanged, so `tools/probe-passage.py` and `tools/probe-ios.py` were not run again.
- By eye, both new pages on the desktop, the privacy page on a phone, and the new footer: right to left, Latin names whole, no overflow.

**Not observed here; the owner's:** a Saudi lawyer's reading of the Arabic and of section 4, and whether a clause should say which
language governs (`docs/operations.md`, 12); the README (10).

Observed on this build (Chrome 156.0.8078.80): reading ink over the film and the passage on both front doors, dark and light, at six viewports,
4,462 element samples, none below 4.5:1, worst 4.91:1 (CY-SEM-003 PASS); both pages settle to no frame, timer or playing media in every profile, the worker caching this
build and serving it offline (CY-TEMP-001 PASS).

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_7F5250D087FF0962`), 84 of 84 served paths matching the artifact.

## 5ai. The re-check of 2026-11-06: one portfolio story, ADII's paper, a founder named, the bar, the slow link and Both looked flat

Build `37DF4B7A5EBD6205` (`#reading_ink_37DF4B7A5EBD6205`, `#film_settle_37DF4B7A5EBD6205`). It follows the live `7F5250D087FF0962`, whose origin
check passed the same day.

**The direction.** The owner pasted a re-check of the audit of 2026-11-05, re-ranked for investors and candidates: *not yet
production-ready as a site for investors and candidates*, for three reasons, of which the headline (§5ag) had since been fixed.
Each claim was checked against the live pages and the repositories first. The owner then answered three questions, and their answers
replaced the options offered: *adii need too much updates check the repo it's more production than we credit*, with the
text the room now carries; *go to my github repo and any repo is public and worth showing in the website then it goes and i agree
with leading with what i build excluded from teams since this cytherai*; *minimal and put my linkedin and github*.

| The re-check | Observed | Now |
|---|---|---|
| H5: the line-up differs between the home page (ADII, AWC-OS, CytherCAD), the brief (CytherCAD, SijilOS, NTP) and the repositories | Confirmed. SijilOS and NTP appeared on the brief alone; ADII and AWC-OS were absent from it. NTP's only sources are retired pages (`backup/newC3/`), so it is dropped, not softened | The brief is the one story: CytherCAD, CytherAI's lead product (the owner's business plan and investor decks are all CytherCAD), then SijilOS, the founder's public repositories, then the two team projects, credited. A new law holds each system's status to one sentence: the front door's, the head of its room's limit, the brief's Status row |
| (Not in the re-check) ADII's status | **The site's own sentence was false.** *No evaluation results are published*, written on 2026-10-04 (`c8dbf70`), and the paper and its results are public in `AethersDev/adii_team` since 2026-10-02 (`122ff98`, *the pre-submission note goes now that the repository is public*). *From CytherAI* had no source either: the repository names neither CytherAI nor Group 05, and its copyright is the four authors' | The status now reads as the README does, and the room carries the paper, what ADII is in the repository's own words, and the licence. *More production than we credit* is stated in those words and never as deployed: *we have not deployed it into a production customer environment* |
| H4: no people, no About or careers page | Half right. `/about/`, `/team/` and `/careers/` answer 404, and no founder was named anywhere; but ADII's room names four people and AWC-OS's credits its team | `pages/about.html` and `ar/about.html`, minimal at the owner's direction: Malek Alhazmi, founder, Riyadh, LinkedIn and GitHub, from every footer. No photo, stage, registration or careers, which only the owner can give (`docs/operations.md`, 13). Not in the header, as the re-check asked: the owner asked for minimal |
| Which product is the bet | The film's order, ADII, AWC-OS, then CytherCAD, cannot change without rendering the passage again | Stated in words: each system's status says whose it is. The order is the owner's to change (`docs/operations.md`, 14) |
| The repositories | Five are public. `adii_team` and `aws-os_mvp` are team work; `menumind` and `barker-quotient` are the owner's alone (every commit); `CytherAI` is this site | `menumind` and `barker-quotient` go on the brief, each with its status from its own README, and `adii_team` on the brief and in the room. `aws-os_mvp` stays linked from its room alone until its README's *live instance* is fixed (`docs/operations.md`, 10). This site's own repository is not listed: it is public, but its `docs/` are the owner's working notes, the owner's to decide |
| M1: fixed in code, not tested under throttling | Tested with `Network.emulateNetworkConditions`. The statement always stood and the film gave way, but both films were still requested on Slow 3G and on 2G: **Chrome reports `3g` at 50 kbit/s**, so `/2g/` never fires under its own presets | `link.downlink < 1` as well: Chrome's estimate was 1.25 to 1.3 on Slow 4G, 1.65 on Fast 3G, 1.45 unthrottled and 1.5 on a loopback server, against 0.35 to 0.4 on Slow 3G and 0.05 on 2G. An absent estimate (Safari, Firefox) compares false. `tools/probe-arrival.py`'s new `slow` step holds it, throttled for real |
| New minor: the H1 shows faintly through the fixed header | Confirmed. By the same scroll with the statement shown and hidden, confined to the columns above the statement: 40 levels of 255 on a desktop, 33 to 34 on a phone. My first measure read a desktop's overlay scrollbar as show-through, and the probe's first run failed on it at 34. The review's *slightly more opaque* was tried first, at 97%: 8 levels, which the eye still found over the flat page's bright text | The bar is opaque for its whole height, then fades: 0 levels. `tools/probe-arrival.py`'s new `ghost` step, bound 1 |
| Sitemap: AWC-OS's pages missing | True, and the owner's decision of 2026-11-06 (*keep noindex*) | Unchanged: a page cannot be listed and hidden at once (`tools/test-site.py`) |

**The figures in ADII's room, against the paper (`AethersDev/adii_team`, `paper/paper.md`, read 2026-11-06).** Every number in the owner's
text stands, and the room states what each one is beneath it:

| The owner's text | The paper |
|---|---|
| One agent proposed 27 bad repairs; the gates caught all 27 | §6: Qwen3-4B, *27 proposed repairs: the authorizer permitted all 27, the validator rejected all 27*: 9 cases, 3 repeats, chosen *as the likeliest to propose a wrong fix*. §8 says to count cases, not runs, so the room says nine cases three times each |
| Other agents made seven wrong decisions not to act | §4, §7.6: gpt-4.1's 3 and gpt-6-luna's 4; gpt-6-sol made none |
| A counterexample corrupted every order amount, preserved every total, passed in all 18 worlds | §7.1: a scripted probe, *outside any pack*, *authorized, accepted and admitted in all 18 live worlds* |
| 18 cases, one domain | 12 benchmark and 6 held out, *in one domain*; the README: *synthetic incidents the team generated and labelled* |
| Enough to break a criterion, not to certify an agent | §7.6: *too small to qualify any subject* and *large enough to refute a criterion* |

The bootcamp (*Saudi Digital Academy Agentic AI Bootcamp × WeCloudData*) is the owner's statement: the repository does not name it.

**The other printed claims.** MenuMind's, from its README (*Evidence with a real model*, *Limitations, stated plainly*): 197 tests, 42 of
42 and 75 turns on 2026-10-13, *counts, not rates*, the app changed since. The Barker papers', from `PUBLIC_STATEMENT.md`, *the
public-language boundary*: 421 at size at most 6 over the first 80 hard primes, *public and frozen for review*, no solution and no new
obstruction. The brief's architectural constraints now name CytherCAD and SijilOS alone: MenuMind and ADII call a hosted model.

**The review of `/flat/`, pasted the same day, went into the same build, unpublished.** It called the page the site's strongest, and tested it
in desktop Chrome only. Each claim was checked by real input, a finger's swipes through Chrome's own touch pipeline (`Input.synthesizeScrollGesture`, which `touch-action` governs):

| The review | Observed | Now |
|---|---|---|
| High: *likely* a scroll trap on phones, not verified on a device | **Half.** A swipe that starts on the glass never moved the page, at any window, by design. Upright it is no trap: the canvas is 350×197 in an 844 px window, and a swipe in the 359 px above it moved the page. **On its side it was one:** 760×427 in a 390 px window with 42 px beside it, and 528×297 in 320 px. The trap was the canvas's height, not its width | The glass is never taller than the window less 140 px (floor 280 px wide, for 400% zoom): 444×250 with 200 px beside it, where a swipe moves the page. Of the review's three remedies this is the third. **`pan-y` was tried by mutation and takes the page's own gesture away:** the page moved 142 px under a swipe on the glass, and the words ask for *Drag up*. Horizontal drag or tap-to-activate mean new words and a state to explain, for a problem the height alone caused |
| Medium: the header is absolute, with no *Talk to us*, on a 10,170 px page | Confirmed: 10,167 px at 1470×779 | The front door's `.bar` with *Talk to us*. Its phone rules for the front door's statement stayed the front door's (`#film~main`): on the flat page they put the Arabic label at 3.29:1, which a mutation shows. New `clear` rows: at sixteen windows no words under the bar |
| Medium: the video fetched whole, no slow-link path | Confirmed: 3.2 MB and 3.4 MB by `fetch`, and no check | The same `lean` as `js/film.js`, a law holding the two equal: the stills stand and no sequence is fetched, 764 KB in all (782 KB in Arabic) with the instrument's plates. Not on `3g` by itself, for the reason in §5ag. The instrument's plates still load as it comes near: they are the page's point, and 441 KB |
| Low: the readout off-screen while dragging, *top at 828 px* at 779 | Under that window its place depends on the scroll: in view with the glass framed under the header (750 to 765), 7 px short with it centred. 828 not reproduced. **Worse elsewhere:** at 1200×665 and on a phone on its side it was out of view with the glass whole | `position:sticky`, on its own ground: in view and uncovered wherever the whole glass stands in the window, at eight windows, by hit test |
| Low: the canvas off-centre, 73 and 217 px | Confirmed: 74 and 216 at 1470 | Centred. The headline and text keep their left edge |
| Low: a screen reader may skip an `aria-label` on a canvas with no role | **Not reproduced in Chrome's accessibility tree:** role `Canvas`, named, focusable. HTML-AAM gives `<canvas>` no corresponding role, so other engines and screen readers are not vouched for. *Default focus outline:* confirmed, `auto 1px` | `role="application"`, whose definition in WAI-ARIA 1.2 is this (keyboard or gesture events that follow no widget's pattern; its name required, and it has one), and the front door's ring |

**Checked.**
- `./verify.sh` passes. `tools/test-site.py` has a new law, `test_each_system_states_one_status_everywhere`, and four widened: the
  footers (the About page, and the 404's links absolute), the rooms, the languages and their pairs. In a throwaway copy, 24 mutations fail and
  both controls pass: each system's status moving alone on the front door, the room, the Arabic pages or the brief, the brief dropping a system or
  its row, a second status in a stretch, a footer without About or with it pointing at the other language, the 404's link relative, the
  page unmarked in its own footer, a lost language link or `hreflang`, another stylesheet, out of the sitemap, not shipped. For the flat page, two more
  laws, the bar's widened, and 8 more mutations with 3 more controls: the `lean` rule drifting in either script, the canvas with no role in either language, the ring differing, the bar's
  class or its way to talk gone.
- `tools/probe-arrival.py`: PASS, 128 rows, with its two new steps and its targets now covering both ADII rooms and both About pages. By
  mutation on the built artifact: 9 mutations fail and 3 controls pass (the bar as it was, or at 97%; the estimate ignored or its bound too high, throttled and not; Save-Data ignored; `3g` counted; the worker registering anyway). `tools/probe-settle.py`, `tools/probe-passage.py`, `tools/probe-flat.py`: all PASS (the passage 22 rows).
  `tools/probe-ios.py` (`js/film.js` changed): PASS, 34 rows, with a new `glass` step: on WebKit the glass is ready, on `touch-action:none`, under the fixed bar,
  the reading in view with the glass at the window's foot. On the built flat page, 14 mutations fail and 6 controls pass: `pan-y`, no cap, off centre, the
  reading in the flow, the `lean` rule unread or short of a clause, `3g` counted, no role, the default ring, the bar's link elsewhere, words under the bar, the
  header as it was, the front door's phone rules on the flat page.
- By eye: the ADII rooms, the brief and the About pages on a desktop and a phone, the status lines over the passage in both languages, the bar
  with the statement under it. An Arabic button lost the spaces around its Latin name, since `.solid` is a flex box: fixed by wrapping its text.

**Not observed.** A finger on WebKit or on a real phone: the Simulator takes no scripted touch and cannot be turned by a script, so on its side the page was
measured in Chrome's emulation alone. A screen reader. The owner should try the glass and a scroll past it, upright and on its side, on their phone.

**The owner's.** LinkedIn answered a script with 999, as it does, so the owner should press that link once; every GitHub address answered 200. The Arabic of the
new pages is a draft to refine, and `مؤسِّس` is the conventional form of the title. The rest: `docs/operations.md`, 10, 13 and 14.

Observed on this build (Chrome/156.0.8078.80): reading ink over the film and the passage on both front doors, dark and light, at six viewports,
4,534 samples, worst 4.91:1 (CY-SEM-003 PASS); both pages settle to no frame, timer or playing media in every profile, the worker caching this
build and serving it offline (CY-TEMP-001 PASS).

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_37DF4B7A5EBD6205`), 86 of 86 served paths matching the artifact.

## 5aj. A returning visitor reads what is published: pages from the network, kept bytes checked — 2026-11-06

Build `CE139B3015FF2E15` (`#reading_ink_CE139B3015FF2E15`, `#film_settle_CE139B3015FF2E15`). It follows the live `37DF4B7A5EBD6205`, whose
origin check passed the same day. The only served change is `sw.js`; every page changes by its stamp alone.

**The question.** The owner: *what about the cache problem that users need to clear them manually otherwise they may still seeing old versions
from last time they visit*. Nothing here had tested it: `tools/probe-settle.py` holds one build and offline, and §7 stated an answer no one had measured.
`tools/probe-return.py`, new, is a returning visitor with a publish between two visits: one origin serving a build and then the build after it, every
stylesheet and script differing, under Pages' own `Cache-Control: max-age=600`.

**Observed on the live worker, before anything changed** (Chrome 156; in the iOS Simulator, on `/`, the first load old and the next visit new):

| A returning visitor | First load after a publish | A reload | Every tab of the site closed |
|---|---|---|---|
| The front doors | the old build | the old build; the new one once the film has ended (`take-over`) | the new build |
| The contact pages, the brief, About, the legal pages | the old build | the old build, however many times | the new build |
| `adii/`, `flat/`, the Arabic rooms the worker does not hold | the old build (the HTTP cache) | the new build | the new build |

So nothing had to be cleared, but to a visitor it looked as if it did: a reload changed nothing. §7's *at most ten minutes of the previous build* was false for
anyone the worker held, for as long as a tab stayed open. Cause: pages were cache-first, and a new build's worker waits.

**The one case that did need a clear.** Pages' CDN answers any `?v=` from its one copy of the path: three random values on `css/film.css` each answered
`x-cache: HIT` with the same bytes (2026-11-06). So part way through a publish, a new name can answer with the old bytes. Install checked one stamp, `index.html`'s, and kept
them. Reproduced, in Chrome and in the Simulator's WebKit: new pages and worker, old bytes at the stylesheets' and scripts' paths; the visitor returned; the worker kept the old bytes under the new names; and
once the publish had finished the page failed its integrity check on every load, its stylesheet and script refused, until the next publish or until
that visitor cleared the site's data. **Whether it reached a real visitor is not known.** How long that moment lasts on Pages was not measured; the origin check of
2026-10-22 ran before every file had switched and failed, and its re-run passed.

**The fix, in `sw.js`.**
- A page comes from the network, past the HTTP cache (`no-cache`: Pages' `max-age=600` would otherwise keep it ten minutes), and from the cache only when the network
  fails. A redirect (`/adii` to `/adii/`) stays the browser's to follow (`redirect: 'manual'`), as a navigation's must.
- What it keeps is checked first: a page by its stamp, a `?v=` file by the SHA-256 its name states, at install (any failure, and the previous build keeps
  serving and the browser tries again at the next navigation) and when it keeps a file it fetched.
- Nothing else changes. Files named by their bytes stay cache-first: a new page names new files, which this cache misses and fetches. The new worker still waits, which now
  holds back only the offline copy; the waiting rule itself came from a page that died of its own integrity check in iOS (§5g).

**Decided against.** Stale-while-revalidate: it shows the last build again, the complaint itself. `skipWaiting`, which is what §5g removed, and no longer needed. A timeout falling back to the
cache: on a poor link a visitor would read the last build again; they wait for the network instead, as on a first visit. `Clear-Site-Data`: a header Pages cannot send.

**The cost.** A returning visitor's page now takes a round trip to the host, where it took none. Not measured beyond that: its files stay cached. Offline is unchanged.

**What stays true.** Anyone whose browser holds a worker from before this build sees one more old page, whole, because that worker cannot be changed from here: once a front door's film has
ended, or every tab is closed, they are on this one, and after that they read each publish on their first load (the probe's `upgrade`, from `37DF4B7A5EBD6205`). A visitor with no worker yet
keeps the HTTP cache's ten minutes. A page loaded in the moment of a switch can fail for that load, as anyone's would; nothing of it is kept. A tab left open stays what it loaded.

**Checked.**
- `tools/probe-return.py` on the live worker: 22 of 31 rows fail, as above, the negative control. On this build: PASS, 34 rows, with `upgrade` and the iOS Simulator's eight: the first load after a publish, and a return during a publish part way and after it.
- On the built artifact, by mutation: 7 mutations fail and 4 controls pass, in Chrome: pages cache-first as on the live worker; pages from the HTTP cache's copy; a redirect followed by the worker; no copy when the
  network fails; install keeping bytes unchecked; a fetched file kept unchecked; a page's stamp unchecked. On the Simulator's WebKit the live worker fails the first load on `/` and all three rows after a publish part way, the page unstyled and its script refused. **One mutation survives there:** a fetched file kept
  unchecked. Both engines now give the worker `request.integrity`, so a fetch of the wrong bytes rejects and nothing is kept (measured on the Simulator, 2026-11-06; on 2026-10-04 its WebKit gave none, §5g). The check stays, three lines, for an engine that
  still does not, since what it prevents is the worst of these; Chrome holds it, through a fetch with no integrity.
- `./verify.sh` passes; `tools/test-site.py`'s law on the worker now holds a page to the network, install and keeping to the check. `tools/probe-settle.py` PASS, offline included. `js/film.js` and the stylesheets
  are unchanged, so `tools/probe-arrival.py`, `tools/probe-passage.py`, `tools/probe-flat.py` and `tools/probe-ios.py` were not run again.
- Two faults of the harness itself, kept out of the result: file times to the second answered a build made a moment after another with 304, and a socket Chrome opened ahead of its
  request carried the directory it was accepted under across the publish, which looked like the worker failing on some first loads and not others. `--disable-background-networking` also held Chrome's update check back by many seconds, so this probe runs without it.

**Not observed.** A real phone, and the real CDN during a real publish: the next publish is the first. Whatever the Simulator's relaunch does not share with a real return.

Observed on this build (Chrome/156.0.8078.80): reading ink over the film and the passage on both front doors, dark and light, at six viewports,
4,534 samples, worst 4.91:1 (CY-SEM-003 PASS); both pages settle to no frame, timer or playing media in every profile, the worker caching this
build and serving it offline (CY-TEMP-001 PASS).

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_CE139B3015FF2E15`), 86 of 86 served paths matching the artifact.

## 5ak. About: what CytherAI is, then its team — 2026-11-07

Build `C426DC8BB34C16D1` (`#reading_ink_C426DC8BB34C16D1`, `#film_settle_C426DC8BB34C16D1`). It follows the live `CE139B3015FF2E15`, whose origin check
passed the same day. The only served change is the text of `pages/about.html` and `ar/about.html`; every other page changes by its stamp alone.

**The direction.** The owner: *the about page need changing, first make the about on cytherai and move my info to team section in same page*. The page opened on their name. It now opens
on the company, and a Team section holds their name, role, LinkedIn and GitHub, in the list ADII's room already uses (no new style).

**Where each sentence comes from.** Nothing about the company is new to the site:

| About says | Already stated by |
|---|---|
| CytherAI builds the part of AI that decides what is allowed to happen | The film's third sentence |
| AI makes answers, numbers and parts that look right. Looking right is not a test | Both looked flat's close, word for word |
| Checks that stand outside the model | Both looked flat's close |
| The model proposes, the system decides | The passage's first words and the flat page's close |
| Based in Riyadh | Every footer, and the front doors' Organization block |
| Its lead product is CytherCAD, its second system SijilOS | The brief (§5ai), its wording the owner's to confirm |
| Describe a part, and it turns that description into instructions that build it, restricts invalid geometry during generation, and checks the result afterwards | CytherCAD's words on the front door |
| SijilOS, a transactional ledger for the Saudi market that runs on the device and works offline | The brief |
| No deployment is claimed for either | The brief's Status rows, its condition beside its claim |

Still not on the page, as only the owner can give them: a photo, the company's stage and registration, careers (`docs/operations.md`, 13). The Arabic is `ar/flat.html`'s and `ar/index.html`'s sentences where they
exist, and the rest a draft for the owner to refine.

**Checked.**
- `./verify.sh` passes. No law changed: the footers, the rooms, the language pair and the sitemap already hold these two pages.
- By eye, both pages at 1440, 390 and 320 px wide: no sideways scroll. Every link in the page's main is what a pointer reaches, by hit test, at each of those widths, and at least 24 × 24 px (`tools/probe-arrival.py`, `targets`).
- `js/`, `css/` and `sw.js`'s logic are unchanged, so the other probes were not run again, nor `tools/probe-return.py`: its question is what the next paragraph puts to the real site.

**The first real test of §5aj.** This is the first publish under the worker that build shipped. A visitor who has already had it should read this page on their first load after the publish, with nothing to clear.

**A release tool out of the scratchpad.** The script that appends the ink and settle receipts lived in a session's scratchpad, which went when the session restarted, as an earlier lesson had warned: the browser probes had been lost with an old scratchpad before they were committed in October. Recovered from the session's transcript and committed as `tools/vaic_record.py`: it takes the build's own words as an argument and carries forward the latest observation of each kind, where the script named one by hand.

Observed on this build (Chrome/156.0.8078.80): reading ink over the film and the passage on both front doors, dark and light, at six viewports,
4,534 samples, worst 4.91:1 (CY-SEM-003 PASS); both pages settle to no frame, timer or playing media in every profile, the worker caching this
build and serving it offline (CY-TEMP-001 PASS).

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_C426DC8BB34C16D1`), 86 of 86 served paths matching the artifact.

## 5al. One header on every page — 2026-11-07

Build `135A1B7B7DBCBA40` (`#reading_ink_135A1B7B7DBCBA40`, `#film_settle_135A1B7B7DBCBA40`). It follows the live `C426DC8BB34C16D1`, whose origin
check passed the same day.

**The question.** The owner, after browsing Anthropic's, OpenAI's and Apple's sites, saw a problem and asked whether it could be named. Compared on a desktop
and a phone, at the top and a screen down (2026-11-07; OpenAI's About page refused a headless browser): each of those sites opens every page with one
header naming its sections, the same on every page, with a menu on a phone. Here the front doors named *The three systems*, *Talk to us* and the language;
every other page only a way back (*← The three systems*, *← The passage*, the contact page's *← Back*) and the language, and on a room it scrolled away. The
brief and About were in the footers alone, on the front door about fourteen screens down. The owner's reviewer confirmed it and set the test: *a visitor
arriving on any page, without scrolling or knowing the website beforehand, can identify and reach What we build, About, and Contact*. Not to change: the film,
its length, its imagery.

**Now.** Every page opens with the same header: the brand going home, *What we build* (the brief), *About*, *Talk to us* (the contact page), the other
language (a page with no counterpart offers the other front door), the page itself marked. In Arabic *What we build* is marked `(EN)`, the brief being English. It stays
in view: fixed over the films, as the front door's already did, and sticky on the rooms' ground; in a window at most 480 px tall it scrolls away, as before.

**On a phone.** Measured with the site's own type: the five items need 386 px in one row in English (312 with the seal alone), and a phone 320 to 414 px wide offers
280 to 374. Two layouts were mocked on the real pages: a *Menu* (`<details>`, no script) beside *Talk to us*, 56 px tall, and a second row with every link
shown, 82 to 91 px. The second was chosen: nothing waits behind a tap, which is the test as written, and it needs no newer browser feature. Its cost is about 30 px of header.

**What went.** *The three systems* left the front door's header; the opening keeps its own button to the three systems. The rooms' ways back left their headers:
an evidence room keeps its *← Back to the passage* in its page, which the law on evidence rooms requires, and the contact pages' header link, with the three
lines of script that sent it back through the history, gave way to the browser's own Back (each page's script hash follows).

**Checked.**
- `tools/test-site.py`: `test_every_page_has_the_one_header` (replacing the front doors' law on a way to talk): every page's header, its destinations in order, its
  way to talk, the page marked. On the live build it fails. `./verify.sh` passes.
- `tools/probe-arrival.py`'s new `nav` step: every page, on a desktop and on phones 390 and 320 px wide, at its top, halfway and at its foot: the three links are what a
  pointer reaches and lead where they say, and pressing each opens it. On the live build all 87 of its rows fail (60 page rows, 27 presses); on this build all pass, and the whole probe passes, 213 rows.
- The battery's first run found two defects of this change, fixed before this build: at 400% zoom (320×256) the two-row header lay over the statement, the stage's
  padding having assumed one row (104 px now); and on a phone *What we build* and *About* were 23 px tall (4 px of padding now). `tools/probe-flat.py`: PASS.
- By eye: the front doors, About, the brief scrolled, the Arabic pages, at 1440, 390 and 320 px.

**Not observed.** A real phone; a screen reader. `js/` and `sw.js`'s logic are unchanged, so `tools/probe-passage.py`, `tools/probe-return.py` and `tools/probe-ios.py`
were not run again on this build (`tools/probe-ios.py` passed on its first, with the header in place).

Observed on this build (Chrome/156.0.8078.80): reading ink over the film and the passage on both front doors, dark and light, at six viewports,
5,536 samples (the header's new links among them), worst 4.91:1 (CY-SEM-003 PASS); both pages settle to no frame, timer or playing media in every profile, the worker caching this
build and serving it offline (CY-TEMP-001 PASS).

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_135A1B7B7DBCBA40`), 86 of 86 served paths matching the artifact.

## 5am. A review of the live site: the Outlook link for personal accounts; /flat/ on its side not reproduced; how dark the front door is — 2026-11-08

Build `C60A95AED2B10F6C` (`#reading_ink_C60A95AED2B10F6C`, `#film_settle_C60A95AED2B10F6C`). It follows the live `135A1B7B7DBCBA40`, whose origin
check passed the day before. The only served change is the contact pages' third web link; every other page changes by its stamp alone.

**The review** called the site ready for production and named two defects. Each was checked on the live site.

| The review | Observed | Now |
|---|---|---|
| /flat/ traps scrolling on a phone on its side; the canvas has no height cap | **Not reproduced** on the live site at eleven sideways sizes from 932×430 to 568×320, in both languages, by Chrome's own touch pipeline: the glass is 56 to 67% of the window's height, 124 to 208 px lie beside it, and a swipe there moved the page every time. The cap since §5ai is set through the width (`(100svh - 140px)*16/9`), which a search for `max-height` misses | Unchanged |
| The Outlook link goes to `outlook.office.com`, the work and school host, and may fail for a personal account | The host split is as stated (Mozilla's bug 1643922, Microsoft's community answers; nothing official documents either link). Signed out, the work host asks for a sign-in that takes personal accounts too, and the personal host shows Microsoft's product page with the draft still in its address. What a signed-in personal account gets at the work host cannot be seen from here | A third link, *Outlook.com*, to `outlook.live.com`, beside *Outlook for work or school*. `tools/probe-arrival.py`'s contact rows now require three links carrying the draft; on the previous build they fail. The Arabic privacy policy's dual *the two links* became the plural; the English says *the links* already |
| Deploys reach visitors cleanly | The reviewer's own Chrome held the old build and took the new one on its first load: the first observation of §5aj outside this machine | |
| Page weight on cellular not re-measured | A first visit to the live front door: 6.1 MB on a desktop and 5.3 MB on a phone, nearly all of it the film and the passage (5.6 and 5.0 MB); a lean link stays under 1 MB (§5ai) | |
| iOS autoplay and Low Power Mode | Not observable here. A refused or failed play shows the final composition within `GUARD` (6 s), by design; the iOS Simulator plays the film at real time (§5ag) | |

**Then a reply on readability, pasted the same day:** the front door is too dark to read comfortably. Measured on this build at every 0.1 s of the passage, on a desktop
and a phone: every block of words fully shown holds at least 6.08:1 at its glyphs (372 samples each; the dim status lines lowest); its *4.1:1 on ADII's line* is
not reproduced on words fully shown, and contrast that low occurs only within the half-second fades (1.16:1 at 20% opacity). The rest stands: about 80% of the
screen is near-black and the mean brightness about 11% of white; 45 of 121 positions down the page show no words in full; the seven darkening layers, the
headings at weight 300 and the 14 px dim status lines are as described. Its proposals (brighter type; the words in a column of their own beside the film; words
held for a whole scene; a light theme for the reading pages) were mocked on the real pages for the owner. Several reverse decisions on record (one dark
environment, 2026-10-20; the rooms dark, 2026-10-21; the film left as it is, 2026-11-07), so none is built until the owner chooses.

**Checked.** `./verify.sh` passes. The contact rows of `tools/probe-arrival.py` pass on this build, in both languages, and fail on the last. By eye, the contact
pages at 1440 and 390 px, both languages.

**Not observed.** The three web links signed in (`docs/operations.md`, 3); a real phone.

Observed on this build (Chrome/156.0.8078.80): reading ink over the film and the passage on both front doors, dark and light, at six viewports,
5,536 samples, worst 4.91:1 (CY-SEM-003 PASS); both pages settle to no frame, timer or playing media in every profile, the worker caching this
build and serving it offline (CY-TEMP-001 PASS).

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_C60A95AED2B10F6C`), 86 of 86 served paths matching the artifact.

## 5an. The CytherAI mark replaces the Cyther Seal — 2026-11-21

Build `27F82D15E3D706F0` (`#reading_ink_27F82D15E3D706F0`, `#film_settle_27F82D15E3D706F0`). The owner's reviewer approved the design the same day:
the sheet's ink, the 34/30 px header and the 42 px cards; the drawing kept as supplied at 16 px. It follows the live `C60A95AED2B10F6C`.

**The direction.** The owner, 2026-11-21: *here the new logo*, the sheet *A mark that counts itself* (`~/Desktop/cyther-studies/sheet.html`, outside the
repository), and on trademark: registration when it is needed, not now. No clearance search has been made either; the sheet lists both among what it does
not establish.

**What it is, checked here.** A C of eight positions round a ring, each 0 to 7 units thick, filled with the one sequence of 8⁸ = 16,777,216 in which
position n is as thick as the number of positions n thick: 4 2 1 0 1 0 0 0 (found by enumeration; of the 840 orders of its parts one is true). The sheet's
`verify.py` was not found beside it; the figure was checked independently. `tools/render-mark.py` computes the mark from the figure and stops unless it is the
sheet's drawing to the byte; the horizontal logo and the icon it writes are byte-identical to the sheet's. The name's letters are the sheet's drawing, carried
verbatim (1,286 straight segments): drawn, not computed. The mark is 92 units to the capitals' 45.5.

**Now.** Every page's header shows the logo as one image in the home link (`assets/logo/cytherai.svg`, 34 px high, 30 under 760 px), where the Seal and the
typed `cyther<span>ai</span>` stood; one shared file, 19.9 KB, rather than 20 KB inline on 21 pages. Its URL names its bytes (`generate-integrity.sh`'s new
`NAMED`: an `<img>` carries no integrity attribute) and the worker precaches it. `icon.svg`, `favicon.ico` and the app icons are the sheet's icon (the mark at
0.74 on Night, corners of radius 22; the apple-touch and maskable icons to the edges, the mark inside the central 80% circle). The four cards carry the logo at
42 px and were re-rendered. Colours are the sheet's, Ink `#f0ece2` on Night `#09090b`; the site's own ink stays `#ECE7DC` (4 to 6 levels apart).

**What went.** The Cyther Seal: `tools/render-seal.py`, its icons and favicon, and the four cards that carried its lockup moved whole to `backup/seal-v1/`; their
receipts (IMG-009, IMG-017 to IMG-020) stand with their paths moved, new ones are IMG-021 to IMG-026. The corpus declares `backup/seal-v1` an archive and the
generator retired; `tools/render-mark.py` takes its place in the verification set.

**Checked.**
- `tools/test-site.py`: `test_every_mark_is_the_computed_one` (replacing the Seal's law): the figure, the computed mark equal to the drawn one, the logo, icon and
  favicon what the generator writes, every page's home link and every card the logo at its URL naming its bytes, no Seal anywhere; two positions swapped is
  refused, and the Seal put back, or the logo dropped, fails. On the live build's front door it fails. The reviewer found it passed a Seal whose class was
  one of two (`class="seal decorative"` beside a correct logo): it now reads each class name, and that case is kept. `./verify.sh` passes; `tools/test-assets.py`
  all pass.
- `tools/render-mark.py` and `tools/render-og-film.py` run twice: byte-identical.
- `tools/probe-arrival.py`: PASS, 213 rows, 0 failed; among them the header's links reached by a real pointer on every page at 1440, 390 and 320 px.
- `tools/probe-ink.py`: PASS, 4,552 element samples over 24 profiles, worst 4.91:1 (Chrome/157.0.8103.79), as the live build's worst; fewer samples than its 5,536 because the typed wordmark's letters are gone.
- `tools/probe-settle.py`: PASS, both front doors settle to no frame, timer or playing media in every profile; the worker caches this build, the logo among its precache, and serves it offline.
- By eye: the header on the front doors, About, ADII's room and the 404 at 1440 and 390 px, in both languages; the four cards; the icons at 16, 32, 180, 192 and 512 px on light and dark ground.

**Not observed.** A real phone; a screen reader (the home link keeps its label, *CytherAI home*, the image is `alt=""`). At 16 px the favicon's one-unit bands are
0.77 px and show grey: the sheet's icon at its own scale.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_27F82D15E3D706F0`), 87 of 87 served paths matching the artifact.

## 5ao. Nightfall on the English and Arabic homepages — 2026-11-23

Build `8E38E5E2ACE1FAA2` (`#reading_ink_8E38E5E2ACE1FAA2`, `#film_settle_8E38E5E2ACE1FAA2`). It follows the live `27F82D15E3D706F0`; the first candidate, `4B8DDCAD234DE403`, carried the two locked masters as they are and was not published. The published statement and both routes stand over a silent journey from a rooftop room to the mast and back. Both films run 363 frames at 24 fps, 1440×900 and the separately composed 810×1440. The films are served under new paths so a cached range from the previous film cannot be mistaken for Nightfall. Each poster is the final decoded frame of its orientation’s locked master.

The visitor can go straight to the systems or contact from the first screen. At rest the rooftop remains visible. The first half-screen of scrolling blends the original three-systems passage into view. Reduced-motion and low-data visitors see the rooftop and the systems’ stills. English and Arabic descriptions and link previews follow the new shot. The previous film and previews are archived in `backup/front-door-film-v1/`. Asset receipts IMG-027 through IMG-029 identify the replacement bytes.

**How much a first visit downloads.** The first candidate served the locked masters, 6,826,522 and 5,559,950 bytes (3.61 and 2.94 Mbit/s). A fresh visit throttled in Chrome (90 ms latency) started both in about
a second at 4 Mbit/s and played them through; at 2.4 Mbit/s the landscape film paused to buffer six times in its first 3.4 seconds and the page fell back to the rooftop still about 7 s after arrival, before the
strike, and the portrait fell back too. The headline and its links stayed in view throughout. The return to the room is the film's point, so the films now served are a lighter encode of the same corrected frames
(`out/master/assembled/`, `out/portrait-master/assembled/` in the Nightfall study): two-pass x264, 1,600 kbit/s with a 2,200 kbit/s ceiling over a 4,400 kbit buffer, the masters' other settings kept: 3,086,626 and
3,068,849 bytes (1.63 and 1.62 Mbit/s), every one of the 363 frames. The locked masters stay in the study, unchanged.

- **Playback, this build** (the same test, on `dist/`): at 4 Mbit/s the first frame at 0.93 s (landscape) and 0.90 s (portrait), each played to 15.13 s; at 2.4 Mbit/s the first frame at 1.29 s and 1.36 s, two short
  waits at the start, each played to 15.13 s. Replay restarts both.
- **Picture, against the source frames** (luma PSNR, master / served): the room 43.5 / 40.2 dB; the street and climb 42.3 / 38.4; the leader and flash 45.7 / 41.9; leaving the mast 41.4 / 37.2; the return 39.9 / 35.7;
  the hold 41.3 / 37.0 (landscape; the portrait 2.6 to 3.2 dB under its master throughout, 38.0 to 40.9). Flicker added to the source's own frame-to-frame change, of 255: at most 2.18 / 3.43 (the landscape's return).
  In stills at full size (the climb, the flash and its decay, leaving the mast, the return's windows, the lamp and the roof at rest) the channel is whole with its finest side branches softer, and the lamp and the
  roof's reflections stand. Shimmer at speed was not judged here: frames were inspected, not playback.
- **The posters** were kept as extracted from the locked masters (sharper than the served films' last frames): against those last frames 35.8 dB (landscape) and 38.2 dB (portrait). At its natural end the film
  stands on its own last frame; the poster shows where no film plays, or one is stopped short.

**Checked, on this build** (`dist/` built from the stamped tree; reports in the release's scratch folder, `build-8E38E5E2ACE1FAA2/`):
- `./verify.sh` passes; `tools/test-assets.py` all pass (IMG-027's digests and sizes are the served films').
- `tools/probe-arrival.py`: PASS, 213 rows. `tools/probe-passage.py`: PASS, 46 rows. `tools/probe-settle.py`: PASS (both pages settle to no frame, timer or playing media; the worker caches this build and serves it
  offline). `tools/probe-return.py`: PASS, 31 rows. `tools/probe-ios.py`: PASS, 34 rows (iPhone 16 Pro Max in the iOS Simulator's WebKit, not a phone).
- `tools/probe-ink.py`: PASS, 5,138 element samples over 24 profiles, worst 5.1:1 (Chrome/157.0.8103.79) (CY-SEM-003 PASS; CY-TEMP-001 PASS).
- The first candidate passed the same probes with its heavier films (213, 46, 31 and 34 rows; 5,138 samples, worst 5.15:1).

**Not observed.** A real phone; a real slow network (the throttle is Chrome's); a first-time viewer at normal speed on the served encode. The corpus's two automated receipts for the unpublished drafts
(`5C1052AC9D085496`, `4B8DDCAD234DE403`) were provisional and were replaced by this build's one.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_8E38E5E2ACE1FAA2`), 87 of 87 served paths matching the artifact.

**Publishing, 2026-11-23.** The owner's reviewer fetched both homepages and both films from the public site and found all four byte for byte this build's, and reports that a second publish of the same build
landed while `publish.sh` was verifying the first, the two published trees compared and identical. Seen from this repository afterwards: one publish commit on `origin/gh-pages` (`3977e6a`, *publish 8E38E5E2ACE1FAA2
(45f9977)*), so the comparison itself is the reviewer's observation; a second, read-only run of `tools/probe-origin.py` (no `--record`) passed with the worker's cache named for this build; the rollback to the previous
film is the local branch `rollback/27F82D15E3D706F0`.

## 5ap. The identity's paper round the film: paper rooms, a paper header and footer — 2026-11-23

Build `B777DA2C301E811D` (`#reading_ink_B777DA2C301E811D`, `#film_settle_B777DA2C301E811D`). It follows the live `8E38E5E2ACE1FAA2`. A first candidate, `19A026C4C91875DA`, carried the paper rooms, header and
footer with the Night icons and the Nightfall card; it passed the same probes and was not published.

**The direction.** The owner, 2026-11-23, of the identity kit (`~/Desktop/cyther-studies/cyther-rod/cytherai/identity`, outside the repository: the mark as STANDARD No. 001, Paper `#f4f1ea` and Ink `#16161a`,
light banners): *Nightfall is the main while new identity would be merged, for example logo and vibe as light banners, so it should look like enterprise grade, not like a dark fully looking like startup*.
Three mock-ups were made on copies of the Nightfall candidate's pages (`~/Desktop/cyther-studies/site-identity-mock/`): A, the rooms on paper; B, A with a paper header and footer round the film; C, B with the
kit's Inter in place of the serif. The owner chose B and asked to see a liquid-glass header in place of the bar; it was mocked (a floating bar of blurred, tinted glass; over the film it turned mid-grey and its
grey links fell to 4.2:1, a denser one with ink links read 11.2:1), and the owner's reviewer chose the plain paper header: on the phone the eye went from the wordmark to the lit window, where the glass bar was
noticed first, and the check that keeps the navigation whole as the headline scrolls beneath it stays as it is.

**Now.** Every room (About, the brief, the contact pages, the legal pages, the evidence rooms, the 404, in both languages) is on the kit's Paper in its Ink, with its graphite and slate as the softer inks; the
accent is ink (the kit keeps amber for what is being checked and red for what was found false). The front doors and Both looked flat keep the dark film and passage, framed in paper: the header an opaque paper
bar with a hairline under it, the footer paper. Every header shows the logo in the kit's ink (`assets/logo/cytherai-ink.svg`, written by `tools/render-mark.py`; the sheet's light logo stays for the cards and is
no longer served). The browser's theme colour is paper on every page, as is the web manifest's.

**What went, and what was decided against an earlier rule.** The rooms' dark ground, the owner's own choice of 2026-10-21, and the header's darkness over the film. The audit of 2026-11-05 ended the scene softly
on a dark footer, with no line; the scene now ends at the paper footer's edge, a line meant to be there, as the header's is. `tools/probe-arrival.py`'s `edges` step is restated to match: the stage's foot still
meets the scene with no hard line, and the footer must be the kit's paper, unbroken under its edge.

**Checked** (the figures below are this build's; the failures told of were met on the first candidate, on the way).
- `tools/test-site.py`: the rooms' law now holds them to the kit's Paper and Ink and the front door's header and footer to the same paper and inks, every ink at 4.5:1 or more on the ground and on the lifted
  ground and a field's edge at 3:1 (the weakest: slate on the lifted ground, 4.56:1; the edge on it, 3.45:1); the front door's law holds its frame to opaque paper and its paper inks to 4.5:1; the mark's law holds
  every header to the ink logo at a URL naming its bytes. `./verify.sh` passes; `tools/test-assets.py` all pass (IMG-022 now names both logos).
- `tools/probe-arrival.py`: PASS, 213 rows (on its first run the four `edges` rows failed on the old rule: 176 to 191 levels at the footer's top, against 4). `tools/probe-settle.py`: PASS. `tools/probe-return.py`:
  PASS, 31 rows (its test of a styled page asked for the dark ground's colour on every page; it now asks that the stylesheet's ground is defined). `tools/probe-ios.py`: PASS, 34 rows (the iOS Simulator's
  WebKit, not a phone). `tools/probe-ink.py`: PASS, 5,142 element samples over 24 profiles, worst 4.99:1 (Chrome/157.0.8103.79).
- `tools/probe-passage.py`: PASS, 46 rows, four runs of four, after a correction to the probe itself. Its `rooftop` row at 0.5 s failed on a phone in the first two runs on this build, and then in two runs
  of two on the live build `8E38E5E2ACE1FAA2`, which had passed it twice that day. Followed to its cause: the probe scrolled past the film once, the moment the page's state said *film*; about one time in
  three the page was not yet tall enough to scroll, the scroll did nothing, and the page stood in its film state, where a scroll of exactly a quarter of the window rightly shows the film and not the
  passage (the page's rule is *more than* a quarter; on a 844 px phone the 0.5 s moment is 211 px, exactly a quarter). The page was right and the probe's set-up raced it; the set-up now asks for the scroll
  until the page has left the film. No change to `js/film.js`.
- By eye: the built pages against mock-up B, at 1440 px (the front door, its foot, About, contact, ADII's room) and at 390 px (the front door, About, the Arabic About).

**The icons and the English card** (the owner, the same day: *yes*). `icon.svg`, `favicon.ico` and the app icons are the identity kit's: the mark in Ink on Paper at 0.80 of the square (0.86 under 64 px), written by
`tools/render-mark.py` to the kit's rule; `icon.svg` is byte-identical to the kit's `favicon.svg` (the mark alone, Paper on a dark tab), and the rasters stand 33.7 to 39.9 dB from the kit's own, apart only at the marks'
edges (IMG-030; the Night icons are `backup/mark-night-icons-v1/`). The English link preview is the kit's Open Graph image, copied byte for byte (IMG-031: the mark as STANDARD No. 001, a rendering of a design, with the
kit's line *Every claim carries its check.*); the seven English pages' `og:image:alt` say what it is. The Arabic card and Both looked flat's two are unchanged: the kit has no Arabic card, and its line has no Arabic
wording yet.

**Not observed.** A real phone; a screen reader; how each service crops the new card.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_B777DA2C301E811D`), 87 of 87 served paths matching the artifact.

## 5aq. The Arabic link preview: the identity's card with its line in Arabic — 2026-11-24

Build `2A08C6343A217562` (`#reading_ink_2A08C6343A217562`, `#film_settle_2A08C6343A217562`). It follows the live `B777DA2C301E811D`.

**The direction.** §5ap left the Arabic pages previewing with the film's last frame: the identity kit has no Arabic card, and its line, *Every claim carries its check.*, had no Arabic
wording. On 2026-11-24 the owner passed on the wording, *مع كلّ ادّعاء طريقة للتحقّق منه.*, with its reason: it promises that each claim comes with a way to check it and leaves the outcome
open, and its word for checking is the one the Arabic front door shows in *اقرأ سجلّ التحقق* (written there without the shadda the line carries).

**Now.** `assets/og/og-card-ar.jpg` is the kit's English card with that line (IMG-032): the kit's own rendering of the mark as STANDARD No. 001 with nothing drawn on it
(`tools/og-plate-standard-001.jpg`, the kit's `deliver/standard/photos/social.jpg` byte for byte), the name where the kit sets it, and the line in the site's IBM Plex Sans Arabic 400,
right-aligned from the kit's margin. `tools/render-og-film.py ar` renders it from `tools/og-card-ar.html`, as it rendered the card before it. The five Arabic pages that name it (the front
door, contact, About, privacy, terms) say what it shows in `og:image:alt`, in Arabic: a computer-generated picture of the mark designed as a precision reference part, a design and not a made
object, beside the line. That sentence is a draft in Modern Standard Arabic, as the site's Arabic copy was, for the owner to refine. No page changed otherwise; the rest moved by their build
stamp alone.

**Decided in the building.**
- The name is the logo file seen at its name alone (`#svgView`), not the logo whole: the part beside it is the mark, and the kit's card sets the name alone. The kit's wordmark and the site's
  drawn name are one drawing (the same 1,306 path commands, every point within 0.005 of a logo unit at 1/6.5).
- The picture is not mirrored for a right-to-left page: mirrored, the part would spell another figure. The words stay on its left, as on the English card, and the name stays left to right.
- The kit's descriptor (*AI research · Systems · Verification*) is not on the Arabic card: it has no Arabic wording, and an English label would be a leftover on an Arabic card.
- The line is weight 400, lighter than the English card's Inter 600: the site carries IBM Plex Sans Arabic at 300 and 400 only, and no heavier one is on the machine. It is set at 52 px, where
  it spans what the English line spans.
- The plate is the kit's JPEG (quality 93); the PNG it was written from is not kept. The card is therefore a second JPEG of the rendering, where the English card is a first.

**What went.** The Arabic card with the film's last frame and the front door's statement, and its composition, to `backup/nightfall-card-v1/`, beside the English one (IMG-029 stands, its
output path moved with the bytes).

**Checked.**
- The picture, against the plate and the kit's English card: the line's ink spans x 76 to 432 and y 196 to 322 (the English line's: 74 to 430, 212 to 295) and ends 60 px short of the
  part's base; the name's ink box is the English card's to a pixel, its centre of darkness within 0.06 px across and 0.26 px down; right of the words the picture stands 54.6 dB from the
  plate and 41.1 dB from the English card. Rendered twice, the same bytes (74,718; the card it replaces was 159,603). By eye, at full size and at 400 px wide
  (`~/Desktop/cyther-studies/site-identity-mock/arabic-card-vs-english.jpg`): the letters join, each shadda sits on its letter, the full stop ends the line at its left.
- `tools/test-site.py`: the mark's law now holds the Arabic card to the logo file seen at its name, whole and without the mark (a view from the logo's edge, and a narrower one, each fail).
  `./verify.sh` passes; `tools/test-assets.py` all pass.
- `tools/probe-ink.py`: PASS, 5,142 element samples over 24 profiles, worst 4.99:1 (Chrome/157.0.8103.79). `tools/probe-settle.py`: PASS. `tools/probe-arrival.py`: PASS, 213 rows (run because a
  contact page is among the five whose `og:image:alt` moved).
- Not run again: `tools/probe-passage.py`, `tools/probe-return.py`, `tools/probe-ios.py`. Nothing they hold moved: no script, no stylesheet, no page body, no worker logic (the worker's cache name
  moved with the build, as at every build), and the card is not in the worker's precache.

**Not observed.** How each service crops the card, and when it fetches it again: the address is the one the old card had, so a preview a service already holds may show the old picture
for a time. An Arabic reader's eye on the line as set. A real phone; a screen reader.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_2A08C6343A217562`), 87 of 87 served paths matching the artifact.

## 5ar. The release tooling after the maintainability audit: a publish that can be attempted twice — 2026-11-24

No served byte changed: the build stays `2A08C6343A217562` (§5aq), and nothing was published for this. The verifier's identity moved
(`deploy.sh`, `publish.sh`, `verify.sh`, the validator, the tests), so the automated receipt was appended for it; the browser and origin
receipts of §5aq are bound to the build, which did not move.

**The audit.** `docs/maintainability-audit-2026-11-24.md`, the owner's reviewer's, eleven findings. Each of the eight acted on here was
first confirmed against the code. Two are left, for the reasons at the end.

**What changed, by finding.**
1. *A publish could go ahead on expired browser observations.* `./verify.sh` passes on any well-formed record, whatever it says, and
   `publish.sh` asked only for its exit status. `publish.sh` now also asks the validator for its verdict and refuses unless the
   projection holds, naming the obligations with no current PASS (`projection_open`, new in the validator's summary). The origin's own
   obligation is still judged after the publish.
2. *A failed build erased the last artifact, and the environment named what was erased.* `deploy.sh` removed its destination, which
   came from `DIST`, before it had checked one source. It now checks every source first, builds a whole artifact beside the old one,
   and replaces the old one only when the new one has passed; it replaces only an artifact (a directory holding nothing `deploy.paths`
   does not declare) and takes its destination as an argument, never from the environment. An artifact of an older allowlist, holding a
   file since retired, is therefore refused too: remove it by hand.
3. *Two publishers could replace each other unseen.* `publish.sh` builds in a directory of its own, keeps the artifact it replaces as
   `rollback/<build>` at origin as well as locally, and leases its push to the `gh-pages` commit it fetched. `./publish.sh --restore
   <build>` serves a kept artifact again under the same lease, from any checkout.
4. *The history guards passed in a depth-one clone.* They refuse a shallow checkout by name.
5. *A browser result was recorded under the probe, day and machine of whoever imported it.* `tools/probe-ink.py` and
   `tools/probe-settle.py` now write the digest of the probe that ran, the day and the machine into their results;
   `tools/vaic_record.py` records those and takes no day on its command line. Its refusals are raises, where they were asserts,
   which `python -O` drops.
6. *An interrupted recording left a state the next run refused.* One append (`record` in `tools/vaic_record.py`, which the origin's
   `--record` now calls too) holds a lock, stages every file beside itself before any is put in place, and passes over what is
   already recorded where it is the same; what differs is refused, never written over.
7. *The origin check ranged four of nine MP4s and judged only the status.* It asks every MP4 the site ships and compares the interval
   and total the answer names, and its bytes, with the artifact's. A fetch of the worker that returns nothing is now a defect of the
   run: on 2026-11-24 it was a traceback, once, and the next run passed.
8. *The Arabic card rendered without its picture and reported success.* `tools/render-og-film.py` refuses a composition that names a
   file not in the tree, or one that was not served to the page, and leaves the card it would have replaced; `tools/test-site.py`
   holds every card's inputs to the tree.
11. *The entry documents pointed at a retired site.* `README.md` (the film, the range-capable preview, the probes' one dependency, the
   release and restore commands, where each guide is), the architecture guide (the film's files and where it is made; the release
   steps), and the head of this document's certification block, which is history and now says so.

**Checked.**
- `tools/test-release.py`, new: nine tests on three-file sites of their own, `publish.sh` against its own bare remote. Run against the
  scripts as they were, eight of the nine fail; with the lease alone taken out, only the two-publishers test fails; with the gate
  alone taken out, only the gate's.
- `tools/test-record.py`, new: five tests on copies of the ledger and the corpus. Without the lock the two-appends test fails; with
  the old refusal of any recorded name, the interruption and the retry tests fail; with one refusal turned back into an assert, the
  optimized run records what it should refuse.
- The history guards: a fixture, and this repository cloned at depth one (one commit of its history), where both now fail by name.
- The card renderer, in a copy of its inputs: without the plate, exit 1 and the last card untouched; with the plate unreadable, the
  same; with it restored, the recorded card to the byte. All three cards re-render to their recorded bytes (Chrome 158.0.8127.37).
- The origin check, unrecorded, against the live site: PASS, nine MP4s, each 206 with its interval, its total and the artifact's bytes.
- The two browser probes, edited to say what ran, on the live build: `tools/probe-settle.py` PASS and `tools/probe-ink.py` PASS, 5,142
  element samples over 24 profiles, worst 4.99:1, in Chrome/158.0.8127.37 (the build's recorded observation is Chrome 157's; this one
  is not recorded, the build's observation being recorded already). Each result names its probe's digest, the day and the machine, and
  the recorder took both, in a copy of the record stamped for the build and not yet holding it.
- A rehearsal of the real scripts on a clone of this repository with these changes, its origin a bare repository holding the artifact
  `B777DA2C301E811D`: `./publish.sh` ran the whole of `./verify.sh`, built in a directory of its own, kept the outgoing artifact at
  that origin and published 87 files, each the source's bytes; `./publish.sh --restore B777DA2C301E811D` put the very commit back and
  kept the one it replaced; and a further build, stamped and observed by no browser, passed `./verify.sh` and was refused by
  `./publish.sh` for CY-SEM-003 and CY-TEMP-001, with nothing pushed.
- `./verify.sh` passes with the two new suites in it.

**Not done, and why.**
- Finding 9 (a film download is known only by its URL, so an old request can pass for the current one after a phone is turned twice)
  is in `js/film.js` and `js/flat.js`, served code: its fix is a build of its own, with the browser probes, not a tooling change.
- Finding 10 (tests that compare source text) is left for when those subjects next change, as the audit's own order has it.
- No CI workflow was added for finding 4: it would run on the owner's GitHub account, on a macOS runner (the suite needs
  JavaScriptCore), and is the owner's to decide. The guard that makes such a job honest is in.
- `publish.sh` and `--restore` were exercised against local remotes only. Nothing was pushed to GitHub for this. The first real publish
  after it will create a `rollback/<build>` branch at origin.

**Since** (§5as, the same day). Item 2 above overstates what `deploy.sh` did: it knew an artifact by its files' names, and it removed the
old one before the new one was in place; and a refused `dist/` is to be renamed aside, not removed. All three are corrected in §5as.
Finding 9 and the workflow, listed above as not done, are done there.

## 5as. A download is known by itself, not by its URL; the build replaces only what it built; `./verify.sh` on GitHub — 2026-11-24

Build `42BC6F2AF51A0AE2` (`#reading_ink_42BC6F2AF51A0AE2`, `#film_settle_42BC6F2AF51A0AE2`). It follows the live `2A08C6343A217562`. Two served files changed,
`js/film.js` and `js/flat.js`, and with them the stamps every page and the worker carry. The rest is the build script, a workflow and
the record.

**The audit's finding 9, as its own release** (the reviewer, 2026-11-24). Each media controller asks for its clip with `fetch`: the front
doors' passage (`js/film.js`) and Both looked flat's sequence (`js/flat.js`). When the answer came, each took it for its own if the URL it
had asked for was still the URL wanted. A phone turned upright, on its side, upright again asks for three clips, and the first and the
third have one URL. So the first, completing late, passed for the third. Arriving, it replaced the clip on show with a second copy and
left the first copy's blob held for the life of the page. Failing, it took the clip on show away, and the stills stood though the clip
had arrived. And no superseded download was cancelled: each ran to its end (the clips are 1.6 to 3.4 MB).

Each download is now known by itself, by the `AbortController` made for it, and a download dropped is cancelled. The release of a
displaced clip's blob URL was there already; a check now holds it. Ten lines changed in `js/film.js`, eight in `js/flat.js`.

**The two controllers still each carry that lifecycle.** The audit recommended sharing it where it is identical. It is about ten lines,
and sharing it means a second script on the front door, which loads one script and reads no module: one more request before the film can
start, on every first visit. So it is not shared (my decision; the owner's or the reviewer's to reverse), and what holds the two copies to
one behaviour is the probe below, which puts both pages through the same cases.

**The acceptance probe**, `tools/probe-turn.py`, new (no obligation; run after any change to how either controller asks for its clip, drops
it or holds it). The page's `fetch` is its one seam: every request for a clip is held and answered when the probe chooses, with the real
clip's bytes, in headless Chrome under mobile emulation, the phone turned by the emulated screen. On the front door (opened at `#adii`) and
on `/flat/`, each in two cases, the first download answered late with its clip and the first failing late:
1. Three clips are asked for, the first and the third by one URL, and the turn that superseded each of the first two cancelled it.
2. The third is answered and is on show.
3. The first is answered late, and nothing changes: the third on show, no second blob made, none released.
4. The phone turns once more: the clip on show is displaced and its blob URL released, and the fourth takes its place.

- On the live build `2A08C6343A217562` all four rows FAIL, as the finding says. Nothing was cancelled. The first arriving late made a second
  blob, which was shown, and the blob it displaced was never released. The first failing late removed the clip on show, and the next turn
  then asked for nothing.
- On this build all four PASS.
- In copies of this build: with a download known by its orientation again (which is by its URL), check 3 fails in all four rows; with the
  cancelling taken out, only check 1 fails; with the release taken out, check 4 fails. The unchanged copy passes.

What it does not show. A cancelled download is seen as the signal the page gave `fetch`, aborted, not as bytes saved on a phone's link.
The late answer is delivered whatever that signal says (a cancelled `fetch` cannot otherwise be made to answer), so what the case holds is
the page's own account of which download is its own. The turn is Chrome's emulated screen: the Simulator cannot be turned by a script,
and no phone was used.

**Checked, on this build.**
- `tools/probe-ink.py` (CY-SEM-003): PASS, 5142 element samples over 24 profiles, worst 4.99:1 (Chrome/158.0.8127.37). `tools/probe-settle.py` (CY-TEMP-001): PASS. Both recorded.
- `tools/probe-turn.py`: PASS, 4 rows. `tools/probe-passage.py`: PASS, 46 rows (the passage whole over a server that withholds the video
  element's own download; a phone turned and a window resized keeping their moment, and the turned clip showing its frame).
  `tools/probe-flat.py`: PASS, once two of its readings were corrected (below). `tools/probe-ios.py`: PASS, 34 rows in the iOS Simulator's
  WebKit (iPhone 16 Pro Max; not a phone), where the passage and the sequence load and rest with the request made this way.
- `./verify.sh` passes.
- Not run: `tools/probe-arrival.py` and `tools/probe-return.py`. Neither subject moved: no statement, bar, anchor, edge or contact page; no
  worker logic, and no change to how a page names its resources.

**Two readings of `tools/probe-flat.py`, corrected; and a release that was not run through it.** Its first run on this build failed in
four rows, none of them about the download. The live build `2A08C6343A217562` fails the same four, and so does `B777DA2C301E811D` before it
(each artifact as it was served, from its `rollback/` branch); `8E38E5E2ACE1FAA2` passes. They came with the paper header and footer
(§5ap). That release changed this page's header and footer and was not run through this probe: an omission of mine, and the reason
§5ap's list of what ran does not name it. (§5aq changed nothing this probe holds, and did not run it either.) Neither reading is a fault
a visitor meets.
- *A paragraph under the header read 1.45:1* (three rows, on phones, at the page's foot). The ink method took an element's box whole.
  Where the fixed header covers a paragraph's upper lines, the only glyphs in that part of its box are the header's own, and the method
  measured them in the hidden paragraph's ink: against the dark header that passed, and against the paper one it reads 1.45:1, which is
  that ink (207, 202, 192) on the paper. The covered lines are not on show: the header is opaque, and a pointer there reaches the
  header. `tools/probe-ink.py` now starts an element's box where the fixed header ends, wherever the header covers it. The front doors'
  reading is unchanged by it: run again on this build, 5142 element samples over 24 profiles, worst 4.99:1 (Chrome/158.0.8127.37), the figures recorded. (The observation recorded for
  this build is the earlier method's; the second run is not recorded.)
- *The place at the foot of the Arabic page* (one row, 1440 × 900). There the page ends 45 px before the notes reach the top of the
  window, so the block at the top is the close, with the view 975 px into it; in the smaller window that place lies past the page's end,
  and the page stands at its foot, 961 px into the close. The probe measured from the notes whatever stood at the top. It now holds the
  page to its own rule (`keep` in `js/flat.js`): as far into the block that was at the top, or, where the page ends before that, at its
  foot.
- With both corrections the probe passes on this build, and still fails what it should: on a copy with the notes' text made faint
  (`#3a3a40` on the ground), 27 rows at 1.78:1, paragraphs that reach under the header among them; on a copy that does not keep the place,
  18 rows.

**The build script: the audit's finding 2 was partly resolved, not resolved** (the reviewer, on the handover of §5ar). §5ar's item 2 says
`deploy.sh` "replaces only an artifact". It knew an artifact by its files' names, so a directory holding only an unrelated `index.html`
passed for one: reproduced here with the committed script, which replaced it. And its last step removed the old artifact and then moved
the new one in: stopped between the two, neither stood. §5ar also says of a refused `dist/`, "remove it by hand". The review's advice is
the right one: rename it aside, so that what it holds stays to be looked at.

`deploy.sh` now replaces a destination only if it is, to the byte, what it last built there. It writes a record beside each artifact
(`<destination>.sha256`, a line a file; for `dist/` that is `dist.sha256`, ignored by git and never in the artifact), and a destination
that does not match its record, or has none, is left whole, with the command that renames it aside. The Finder's `.DS_Store` is the
one thing overlooked. The swap is two renames, and the old artifact is removed only once the new one stands in its place; if the new one
cannot be moved in, the old one is put back.

- `tools/test-release.py`, ten tests now. A directory holding only an `index.html`, one that also holds a stranger's file, an artifact
  edited since it was built, one with a file added (its name has a space in it), one whose record is gone, a symbolic link to an
  artifact, the site's own folder and a plain file are each refused, named with and without a trailing slash, and left as they were.
  With the new artifact unable to move in (a `mv` that fails there), the last one stands in its place and the next build replaces it.
- Against the committed script both new tests fail. In copies of the new one: with the old artifact removed first, or not put back, the
  last-step test fails; with a record of names without bytes, with no record needed, or with a trailing slash kept, the other does.
  The unchanged copy passes.
- A `dist/` built before this has no record and is refused, once. Here it was renamed aside and rebuilt, the two were the same file for
  file, and the copy was removed.
- What remains. Between the two renames the destination's name is absent for an instant, both artifacts whole beside it; a run killed
  in that instant leaves the last good one as `dist.old.<pid>`. And the record says what this script built there, nothing more: a
  directory made by hand to match a record beside it would be replaced.

**`./verify.sh` on GitHub** (the owner, 2026-11-24: CI, as long as it stays within the free tier). `.github/workflows/verify.yml`: on every
push to `main`, and by hand, a clean checkout with the whole history on a macOS runner (the suite needs jsc), `master` made at the pushed
commit, then `./verify.sh`. One job, read-only permissions, no secret, no artifact or cache, a fifteen-minute limit, a newer push
cancelling an older run. It observes; it gates nothing and publishes nothing. This is the audit's "run the existing verifier on a clean
full-history checkout", and the job §5ar left to the owner.
- *The free tier.* The repository is public (GitHub's API, 2026-11-24). GitHub's billing page says the use of standard GitHub-hosted
  runners is free in public repositories, and its runners page lists the macOS ones among the standard runners for public repositories;
  larger runners are billed there, and none is used. In a private repository the same job would draw on the account's included usage at
  the macOS rate ($0.062 a minute against $12 a month, by the same page), so the job carries a condition: in a private repository it does
  not run. (Read 2026-11-24: `docs.github.com/en/billing/concepts/product-billing/github-actions`,
  `docs.github.com/en/actions/reference/runners/github-hosted-runners`, `docs.github.com/en/actions/reference/limits`.)
- *Rehearsed here, not yet run there.* In a fresh clone with the whole history and this change, an empty environment and no home
  directory, `./verify.sh` passes under Python 3.13.0, 3.14.7 and 3.15.0a7, and fails under 3.9.6 (a probe uses `match`): the suite needs
  3.10 or later. The runner's image lists Python 3.15.2 and Git 2.56.1 (`macos-26-arm64`, 20261117). The first run on GitHub is the push
  of this release; nothing here has seen it pass there.
- `actions/checkout` is its one dependency, pinned to the commit of v7.0.1 (`3d3c42e`).

**Not done.**
- No phone, no screen reader, no first-time viewer: the three observations of the served build that the reviewer listed are still open.
- Finding 10 (tests that compare source text): the low-bandwidth rule and the worker test it names did not change here.
- The lifecycle is not shared between the two controllers (above).

**Since: published, 2026-11-24.** The owner published it from `78482bb`. The reviewer checked the publish and so did I, each against
GitHub itself: `gh-pages` is `58dc468`, its 87 files those of a fresh build, and the artifact it replaced is kept there as
`rollback/2A08C6343A217562` (`f0e303a`). It is the first publish by the new `publish.sh` against GitHub; `--restore` has still run
against local remotes only. The workflow's first run passed (run 45390718732, 193 s, Python 3.15.2, the same 105 tests as here), and
GitHub's timing for it reports no billable time.

**One response of the origin is unexplained.** The reviewer's first scan (finished 13:04 UTC, some 50 minutes after Pages had the new
files) matched 86 of 87: for the header's logo, `assets/logo/cytherai-ink.svg`, 19,912 bytes, it received a body of 54,887. Their direct fetches straight
after, and their repeat of the whole scan, were right. Two causes are ruled out. It was not the build before this one: the logo's
bytes are the same in both. And it was not a whole file of ours: no file in this repository's history, published artifacts included, is
54,887 bytes long. What it was is not known, since the probe keeps a wrong answer's length and neither its status nor its bytes.

So it was sampled before anything was recorded, the rule set first: five whole scans, and nothing recorded unless all five passed. They
did, 87 of 87 each. Beside them every served file was fetched twelve times over HTTPS, any wrong answer to be kept whole: 1,044 fetches,
none wrong. The scan recorded below is a sixth. It licenses what CY-ORIGIN-001 says, the origin at the moment observed
(`continuity_claimed: false`); it does not explain the first response or show that it cannot happen again.

**Since: the probe keeps what it fails on** (2026-11-24, the reviewer's edit of `tools/probe-origin.py`, after the scan above was recorded:
the recorded receipt stays with the probe that produced it, and recording this build again is refused). A failed request's response is
saved whole and never fetched again; a check now asks for the status and for curl's success as well as the bytes. Reviewed here: on a
clean server its report is the old probe's but for its own digest; a 200 with the wrong body (the case above), a refused connection, a
hidden path served, a wrong redirect and an old worker each fail with the response kept, its digest right. Asking for curl's success
closed a hole: a hidden path's 404 cut off in transfer passed before. Against the live site, unrecorded: PASS, 87 of 87.

**Since: the origin check is tested** (2026-11-25, at the reviewer's direction). `tools/test-origin.py`, run by `./verify.sh` and so by CI,
runs `tools/probe-origin.py` as it stands against a server of its own, with this machine's curl and no network: four tests, eight scans.
- *A hidden path's 404 cut off in transfer*, a matched pair: one URL, one 404, one declared length; whole, it passes; cut off, it fails,
  with the 404, the part that came and curl's exit kept. Were curl's exit forgotten on a 404 alone, no other test would see it.
- *The response kept is the one that failed*: the logo answered 200 with the wrong body, then rightly. The first answer's headers, body
  and digest are kept, it is asked for once a scan, and a later scan under the same report name leaves them.
- *Each clause of each check fails by itself.* The cases of the reviewer's fixture and of mine reached 7 of the probe's 22 clauses: the
  other 15, six of them statuses the edit had added, could be deleted unseen. Each has a wrong answer now.

On the probe before the edit (with the interim `103` answers it never understood left out) the sound origin passes, and the cut-off 404,
the logo and the clauses fail. 22 mutations of the probe, and each clause removed alone, are caught; the control passes. Found by them, in
the test: on an overwritten capture unittest drew a diff of two 55 KB bodies, for ten minutes, when it was stopped, so CI would have timed out
and named nothing; no body that size is compared that way now. TLS is not exercised, nor the recorder, which has its own test.

The verification identity moved and nothing else: the build is `42BC6F2AF51A0AE2`, its ink, settle and origin observations stand as
recorded, with the probes that made them, and one CY-ART-001 receipt is appended. (CI on `ac1259d`, the certification, ended red without
running: *The job was not acquired by Runner of type hosted*, GitHub short of macOS machines; the next push, `3d0bae7`, passed.)

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_42BC6F2AF51A0AE2`), 87 of 87 served paths matching the artifact.

## 5at. One film, then one page on paper: the passage retires; the contact page says what is wrong where it is — 2026-11-25

Build `A5959C81CF4FA717` (`#reading_ink_A5959C81CF4FA717`, `#film_settle_A5959C81CF4FA717`). It follows the live `42BC6F2AF51A0AE2`.

**The owner:** *the website is confusing rn, when you first enter you see the new film but when you scroll it changes to the old one and
the whole user experince isn't excellent. Treat UX as part of engineering … every screen, abstraction, and dependency must earn its place.*

**What was wrong, observed on the live build.** The passage was rendered on 2026-10-20 to open on the last frame of the film Nightfall
replaced on 2026-11-23. From that day a quarter of a screen of scroll dissolved the rooftop into the old film's machine, which the page had
never introduced. The page was 13.6 screens tall (12,258 px at 1440 × 900) and held about 210 words under its film; each system's words
and its one route showed only in their own window of the scroll. Research on pages that take the scroll (Nielsen Norman Group,
*Scrolljacking 101*, read in search excerpts) finds them worst where they change its pace and ask for reading at once, which this did.

**What replaces it.** Nightfall, once; then the identity's paper, in the page's own flow: the principle, a row for each system (name, headline,
what it does, condition, route), the invitation. Every word is one the page already carried, in both languages; only where they stand has
changed, with `01 · ADII` where `01 · ADII · A conceptual illustration` labelled the retired picture. 3.0 screens at 1440 × 900. The other way, rendering
the three scenes again in Nightfall's world, was not taken: it keeps the scroll holding the words. The passage is whole in
`backup/passage-v1/`; `js/film.js` goes from 210 lines to 82
(18 added, 146 removed), and the artifact loses the passage's ten files (3.7 MB) and gains two first frames (114 KB): 79 files, from 87.
- The film plays while any of it shows under the header and stops once none does (until now it stopped a quarter of a screen down). The
  first window leaves 92 px of the paper in view, with its label. Replay takes the brighter of the film's inks: in the dimmer one the Arabic read 4.34:1
  over lit windows at 1280 × 720, on the build before this one, which was not recorded.
- Until the film plays its own first frame stands. Its last did, so on a first visit the ending showed before the opening (seen in frames
  taken every 0.15 s on a 9 Mbit/s link). Preloaded, the largest paint on a slow phone link is 2.3 to 2.5 s (2.9 to 3.0 s without the preload), and 0.3 s on a desktop
  one; the statement and its links stand at the first paint, as before. It was the statement that was measured, at 1.6 s, until now: the film filled
  the window, and Chrome leaves out an image that does.
- With scripting off the stylesheet shows the film's last frame; nothing under the film needs a script. The front doors connect to
  nothing of their own now (`connect-src 'none'`).
- CytherCAD's rooms previewed with a still of the passage; they preview with their language's card.

**The contact page.** Pressing *Open email draft* with nothing written took the page up to the first question and said why under the button, out of
view: 6 of 6, on a phone, a phone with its keyboard up and a laptop, in both languages. It is now said at that question, in view in all six, tied to the field
(`aria-describedby`, `aria-invalid`, `role="alert"`) and gone once an answer is written. The other ways to send a draft, four links in a sentence of small
print, are a row under the button. The answers still stay in the browser; what the privacy policy says of the page is unchanged.

**Every page starts at one edge.** The rooms were centred, so at 1440 their words began at 202 px and their own header at 72. All begin at the header's
now, and an evidence room's artifact is 723 px wide where it was 572. A link in running text was told by a line of 1.3:1; it is 3.8:1. The rooms' way back
said *Back to the passage*; it says *The three systems* (the words the 404 and the front door already use) and lands on the system.
Every page but Both looked flat declares a light colour scheme, which it has been since 2026-11-23.

**Both looked flat is unchanged to a visitor**: the words' rules it shared moved from `css/film.css` to `css/flat.css`, and at 120 views (two
languages, three windows, twenty places each) it differs from the live page by at most 1 level of 255, the gradients' dither.

**Checked, on this build.**
- `tools/probe-ink.py` (CY-SEM-003): PASS, 5,952 element samples over 24 profiles, worst 4.99:1 (Chrome/158.0.8127.37). `tools/probe-settle.py` (CY-TEMP-001): PASS; its
  stimulus is Replay, left for the page's foot. Both recorded.
- `tools/probe-arrival.py`: PASS, 229 rows. `tools/probe-turn.py`: PASS, 4 rows (Both looked flat, in both languages). `tools/probe-flat.py`: PASS. `tools/probe-return.py`:
  PASS, 31 rows, the iOS Simulator's among them. `tools/probe-ios.py`: PASS, 30 rows (iPhone 16 Pro Max, the Simulator's WebKit; not a phone).
- `./verify.sh` passes.
- `tools/probe-ios.py` found what Chrome's two phones had not: on a window 440 px wide the Arabic header takes one row, and *The three systems* stopped with
  28 px of the film, and its clipped note, under it. The offset had assumed a header's height from the window's width; it now holds for either, and
  `tools/probe-arrival.py` holds it at nineteen windows. On the build it was found on (`AA8D7EA7502860B6`, not recorded) that check fails in twelve rows: the 441 px English window, whose label lay under the header, and the
  short windows, whose header scrolls away, among them.

**What the checks were made to catch.** Each new or rewritten step of `tools/probe-arrival.py` was run on a copy broken the way it names: the last
frame first, a film that plays on out of view or stops early, a header not discounted, words hidden, covered or over a fixed film, anchors under the
header, a dark band under the film, the error under the button or never cleared, columns that collide: 12 caught, and the unchanged copy passes. So for the
site tests: 18 caught, the unchanged copy passes. One of them had first been written to strip a comment to the end of the file, and held nothing.

**Found on the way.** The recorder carried each observation's description forward from the last, so it would have said of this page that its passage was
scrolled through (and it had gone on saying the film is 12.0 s since it became 15.125). It now says what the probes do. Two probes asked questions of the
front door with the page's own `fetch`, which its policy now refuses; they ask past it. `tools/probe-return.py --from` the live build reads one row FAIL: it expects a
worker older than 2026-11-06, which answers the first load from its cache; the live build's fetches, so the first load after the publish is the new
build, whole.

**Not done, and not claimed.** No real phone, no screen reader, no first-time viewer. The systems' order (ADII, AWC-OS, CytherCAD) is as it was; the brief
leads with CytherCAD, and changing it no longer means rendering (`docs/operations.md`). Both looked flat keeps its own scroll-moved film: it is
optional, and the owner approved it on 2026-10-25. The Arabic words are the page's own, moved; *على الويب* is the only new phrase.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_A5959C81CF4FA717`), 79 of 79 served paths matching the artifact.

**Since: a push that fails says what origin holds** (2026-11-25). The first publish of this build ended in GitHub's *Internal Server Error*, and
`publish.sh` said *REFUSED: gh-pages at origin is no longer `58dc468` … someone published since*. It was still `58dc468`: every push that failed, for
any reason, was read as a lost lease. The second run published. Now, after a failed push, `publish.sh` asks origin for `gh-pages` and says which it was:
it landed all the same (the run goes on); it did not land, and nothing was replaced; origin could not be read; or someone published since. A
`--restore` says the same. The new test in `tools/test-release.py` fails on the script as it was and passes now; three mutations are caught, and the
control passes. GitHub's error itself is not explained.

`tools/probe-origin.py` run without its report's path prints its usage; it ended in a traceback (seen run, no test of its own). The verification
identity moved and nothing else: the build is `A5959C81CF4FA717`, its ink, settle and origin observations stand as recorded, with the probes that made
them, and one CY-ART-001 receipt is appended.

**Since: the origin check refuses arguments it cannot place** (2026-11-26, at the reviewer's direction). `probe-origin.py dist --record` took
`--record` for the report's name: the check ran, passed, and recorded nothing. So did a misspelt option, before or after the report's name, and
the two in the wrong order. It takes two paths, then `--record` or nothing; anything else prints the usage, exits 1, asks the origin nothing and writes
nothing. Two tests in `tools/test-origin.py` hold it: six of the eight cases fail on the probe as it was, 13 mutations are caught, and the control
passes. That a run not told to record records nothing had no test either. Again the verification identity alone moved; no receipt of this build came
from such a run, and one CY-ART-001 receipt is appended.

**Since: a path it cannot use stops it before it asks anything** (2026-11-26, at the reviewer's direction). An empty path passed the guard above. As the
report's (a wrapper's empty `"$REPORT"`) the whole check ran, 85 requests, and then failed to write; so it did for a report in a folder that does not
exist, or named as a directory. As the build's, it named the working directory, which in the repository's root holds every served file's source and
passes for a build. An empty path now prints the usage; a report that cannot be written there says so; neither asks the origin anything. Four cases are
added to the test, which fail on the probe as it was; its site has an `index.html` at its root, as the repository does; 10 mutations are caught and the
control passes. A report in a folder this user may not write is not checked. The verification identity alone moved, and one CY-ART-001 receipt is appended.

## 5au. What read as accidental: a first visit that moved, a word alone, a film run back to its start, a glass that took a hand it could not answer — 2026-11-28

Build `4B2E2CEA6373C706` (`#reading_ink_4B2E2CEA6373C706`, `#film_settle_4B2E2CEA6373C706`). It follows the live `A5959C81CF4FA717`.

**The direction** (pasted, 2026-11-28): the site must feel authored, nothing accidental, buggy or unfinished; keep the film, its restraint
and its minimalism; no generic SaaS UI, no marketing copy, no new dependency; no console errors or warnings, false affordances, layout
shifts or dead code. Two of its optional asks were not taken. Narrative markers (timestamps, versions, transmission marks) would bring
back the document register retired on 2026-10-21, and *intentional ambiguity* cannot reach the claims, which ship with their conditions.
A loading state and an ending were already there: the film's first frame until it plays, its last with Replay.

**How it was looked at.** First a sweep of the live build in Chrome 158: 25 addresses (the 404 at a depth among them) at 13 windows from
2560 × 1440 to 320 × 256. It recorded every console level, DevTools issues, exceptions, failed requests, CSP violations, layout shifts
with their sources, sideways overflow, clipped and overlapping text, pointers on what is not a control, controls a pointer cannot
reach, and buttons with no listener. Then four reviews (the film, Both looked flat, the rooms, the production surface). A second agent
verified each review against the live build and the candidate, and a completeness critic followed. The agents ran on Sonnet 5.5, at the
owner's direction of the same day. The live build was clean on these counts:
- no exception, CSP violation, unhandled rejection or request leaving the origin;
- no sideways scroll, control a pointer cannot reach, or pointer on what is not a control;
- no randomness or time in served code, and nothing fetched over http.

**What was wrong, and what changed.**
- *A first visit to a room moved* (CLS counted whole on cold loads: mobile emulation marks every early shift as input).
  - The cause: with the identity's type the header takes two rows up to 451 px in English and 439 in Arabic. A first paint lays the
    page out in the fallback face, which is narrower and kept one row 10 px further. When the face arrived, the links took their
    second row and the whole page moved 35 px.
  - On the live build at 9 Mbit/s: 0.15–0.16 at 446 px in English (contact, ADII, the brief, the 404) and 0.31 at 430 px in
    Arabic. At 1.47 Mbit/s it reached 0.40. (A sample of rooms. That 0.40 added two bursts of one load, more than a second
    apart, where the metric keeps the larger. Every page, by the metric's rule, is measured below: 0.44 at the most.)
  - The header now takes those rows by width, the same ones the face gives it. A room's label and the Arabic links have the line
    their face gives them, where it had grown 3 px and 1 px on arrival.
  - Cold, at 9 Mbit/s, no page of this build reaches 0.08 at any of ten widths from 360 to 1440 px, where the build before it
    reached 0.44 (the measurement of 2026-11-29, below). The Arabic About at 375 px went from 0.21 to 0.04.
  - Until 2026-11-29 that line read *every room is under 0.07* and *the front doors and Both looked flat are at 0*. The first
    was ten rooms (the contact page, ADII, CytherCAD, About, the brief and the 404; in Arabic the contact page, ADII, About and
    the privacy policy) at seven widths (360, 375, 390, 430, 440, 446 and 768 px) on the candidate before the last
    (`6671082A39D2EDB7`). It holds for those rooms and widths on this build too (the largest is 0.0635), and it left out the
    Arabic CytherCAD room, which is 0.079 at 412 px, a width it left out as well. The second was a run on the first candidate
    (`18B2DC0F148173D2`), which itself showed the Arabic front door at 0.018 at 360 px, where it still is.
  - Preloading the rooms' faces was built and measured, then taken out. It cost 100–120 ms of first paint and bought 0.001.
    `font-display: optional` ended the shift but drew a first visit's room in Times and Geeza Pro.
  - `tools/probe-arrival.py` holds it in a new step, `swap`: at 424–460 px the header is as tall with the faces blocked as with them
    loaded, on both front doors, contact pages and flat pages. It fails on all six on the live build and passes on all six on this one.
- *A word alone.*
  - On phones the statement read *Keep control of what / changes.*, and ADII's headline ended on *decision.* at every width from
    1024 to 2560. The film's note ended on *product.*, and five room headlines ended on one word.
  - Two no-break spaces fix the statement and ADII's headline. `text-wrap: balance` fixes the note and the rooms' and Both looked
    flat's headings.
  - Balance had split CytherCAD's figure (*1 of / 384*). A projected figure is now kept whole, and ADII's room headline breaks after
    its first sentence, as the front door's does.
  - Prose in the legal pages keeps its words as written, and some of its lines end on one word.
- *A film that stalled ran back to its opening.*
  - Dropping the source let the poster it had, the first frame, stand until the final frame downloaded: about 1 s on a 1.35 Mbit/s
    link.
  - The film's own frame now holds until the final one has decoded. On a slow link that frame stands 1.7 to 1.9 s, and the final
    frame comes 0.5 to 0.9 s later than it did, since the film downloads beside it until then.
- *A phone turned while the film played* ended on the other orientation's film, cropped, and Replay played that film again (§5ad
  records that the right composition should stand). An ended film now keeps its frame only when it is this orientation's.
- *Replay for a film never seen.*
  - The button read *Replay* after GUARD, a refused play or an anchor, when the film had not played.
  - It now reads *Play the film* until the film has played on the page, and *Replay* after. This changes the wording that
    `docs/architecture.md` and §5ad recorded.
- *The posters drew from the top down.*
  - They were baseline JPEGs, so on a slow link the frame came in bands behind a hard edge. All four are now progressive, transcoded
    without loss (pixels equal, `djpeg` to the byte).
  - At 600 kbit/s the whole composition stood at reduced sharpness by 1.9 to 2.5 s in two runs, where the live build's last band
    filled at 3.4 to 3.8 s. IMG-027's receipt is amended.
- *Both looked flat's glass took a hand it could not answer.*
  - It showed the grab and took a finger's swipe before its plates loaded and in its fallback, the still, where nothing moved.
  - Its reading read an instrument that was not drawn, and after a lost context showed its last value.
  - Both the hand and the reading now come only once the glass answers.
- *The contact pages.*
  - Over HTTPS every load logged Mixed Content and a DevTools issue, script or none: the form's target was `mailto:`. The target is
    now the no-script button's own `formaction`, so the pages load silent, and the no-script press works as before. Chrome's *Form is
    not secure* page still comes first (*Go back*, *Send anyway*), and Chrome logs the Mixed Content then, at the press. Until
    2026-11-29 this line said no page can change that, which was not tested: a press was, with the target on the form and on the
    button.
  - The page's own links (the header's *Talk to us*, the footer's *Contact*) reloaded the page and dropped what was written. They now
    take the visitor to the first question. The script's hash in the policy follows.
- *Small things.*
  - A solid way on darkened on hover by 1.16:1 and now lightens to graphite.
  - The verbatim summaries were 22 px tall and did not say they open. They are 26 px with ↓ and ↑.
  - Two rules no room matched are deleted.
  - Comments in served pages that read as drafts (unreviewed legal text, *for the owner to refine*, the cancelled Alinma plan) are
    trimmed. The facts stay in CLAUDE.md.
  - `js/film.js`'s last comment promised a fallback the passage took with it. It now says what `no-js` is for.

**Checked, on this build.**
- `tools/probe-ink.py` (CY-SEM-003): PASS, 5,952 element samples over 24 profiles, worst 4.99:1 (Chrome/158.0.8127.37).
  `tools/probe-settle.py` (CY-TEMP-001): PASS; the worker holds this build and serves it offline. Both recorded.
- `tools/probe-arrival.py`: PASS, 235 rows, its new `swap` step among them. That step was first written under the name of the
  probe's own list of results, which it hid, and crashed on its first record. Running it on both builds before relying on it found
  that.
- `tools/probe-flat.py`: PASS. `tools/probe-ios.py`: PASS, 30 rows (iPhone 16 Pro Max, the Simulator's WebKit; not a phone).
- `tools/probe-return.py`: PASS, 31 rows. With `--from` the live build, the one row §5at describes fails, and only that one: a
  worker older than 2026-11-06 answered the first load from its cache, and the live one fetches it.
- `./verify.sh` passes; the contact scripts' hashes in their policies follow the scripts (`tools/test-site.py`).
- Before this build was recorded, its predecessor (`6671082A39D2EDB7`, the same less the Arabic links' line) was observed and
  recorded in the working tree only. Its receipts were discarded before admission when `swap` found the 1 px.

**Not changed, the owner's.** (Both are taken up under *Settled on 2026-11-29*, below.)
- Chrome's *preloaded but not used* warning when the front door opens past the film (an anchor, a room's way back, Save-Data), and its
  first frame downloaded for nothing. The alternative is to keep that frame as the still's poster when the film has not played.
- On a slow link a room's body text still reflows when its face arrives: ADII at 440–446 px about 0.2 at 1.47 Mbit/s. Fallback faces
  sized to the identity's (`size-adjust`) would end it; they would have to be measured per platform.

**Settled on 2026-11-29**, by a review of the released build that the owner pasted (by its own account it read the repository, and
neither ran the live check again nor changed a file). It keeps the build as released. Settling these three changes no served
byte, so the build and its receipts stand.
- *The front door opened past the film keeps the film's final frame* and offers *Play the film*. The review accepts, for this
  release, the first frame downloaded for nothing on that route. Chrome's *preloaded but not used* warning is that download
  reported, and stays with it.
- *The no-script hand-off stays.* It carries the three answers into a draft, and the address stands on the page. Chrome's page
  before the hand-off is accepted. The claim is this and no more: over HTTPS the contact pages load with no console message and
  no DevTools issue, and a press without script goes through Chrome's *Form is not secure* page. Both were observed again on this
  build that day (Chrome 158; a local server whose certificate a flag accepts): the load in each language at 1440 and 390 px,
  with script and without, and the press in each language at 1440 px.
- *The shift a late face still makes stays open*, as a typography follow-up. The review named one case to test again when
  fallback faces are tried, ADII at 440–446 px on the slow link, and would narrow the figure above to *under 0.07 in every room
  tested on a cold load at 9 Mbit/s, from 360 to 768 px*. That is true of the ten rooms and seven widths the figure came from,
  on this build too. It is not the line now, because every page was then measured and one room outside that sample is 0.079.
  The measurement found the review's case, and larger ones beside it.

**The shift, measured on the released build** (2026-11-29).
- *How.* All 21 pages at ten widths (360, 375, 390, 412, 430, 440, 446, 768, 1024 and 1440 px), two cold loads each, the worker
  bypassed and the cache off. Each build is served from this machine and the link is Chrome's emulation: 9 Mbit/s with 85 ms of
  latency, or 1.47 Mbit/s with 562 ms and the processor slowed four times. A load is read once its faces have loaded and no
  shift has come for 1.5 s. Its score is its largest burst of shifts, as the metric defines it (shifts under a second apart,
  five seconds at most), counted whole as above. On this build that is a load's every shift added, to 0.0002. On the build
  before, on the slow link, it is not: six Arabic pages at 430 px shifted twice, more than a second apart, and adding the two
  would put 10 of its cells over 0.25 below, where there are 4. A cell is a page at a width, and keeps the larger of its two
  loads (they agree within 0.003). The build it replaced (`A5959C81CF4FA717`) was measured the same way: 1,680 loads in all.
  Chrome 158 on macOS, so the faces a first paint falls back to are this system's; another platform's differ.
- *What the score counts* (web.dev, *Cumulative Layout Shift*; the Layout Instability draft of 8 November 2026): the share of
  the window that moved, times the farthest any one thing in it travelled, across or down, over the window's longer side. A run
  of text counts by where its first line starts, once that is 3 px away. So a run that starts on another line counts by its
  way across the page: a link, or a Latin name in Arabic text, which is marked as a run of its own. 0.1 or less is called good,
  over 0.25 poor.
- *What a visitor sees on the slow link* (one load each of ADII at 446 px and the Arabic privacy policy at 768 px, a frame about
  every 0.35 s): the words drawn in the fallback face, then again in each of the identity's faces as it arrives. The shift came
  2.6 to 2.7 s in, between a frame in which the running text's face was still loading and the next, in which it had loaded: the
  sans on ADII, the Arabic on the Arabic privacy policy.

| link | build | cells of 210 at 0.1 or more | over 0.25 | largest |
|---|---|---|---|---|
| 9 Mbit/s | before | 20 | 7 | 0.44, the Arabic CytherCAD room at 430 px |
| 9 Mbit/s | this | 0 | 0 | 0.079, the Arabic CytherCAD room at 412 px |
| 1.47 Mbit/s | before | 35 | 4 | 0.44, the Arabic CytherCAD room at 430 px |
| 1.47 Mbit/s | this | 15 | 1 | 0.35, the Arabic privacy policy at 768 px |

- *At 9 Mbit/s* no cell is higher than it was. After 0.079 come 0.0635 (the English About at 360 px) and 0.054 (the Arabic
  CytherCAD room at 440 and 446 px).
- *At 1.47 Mbit/s* the fifteen are on five pages. At 1024 and 1440 px no page passes 0.07.

| page, at 1.47 Mbit/s | 360 | 375 | 390 | 412 | 430 | 440 | 446 | 768 |
|---|---|---|---|---|---|---|---|---|
| the Arabic privacy policy | 0.093 | 0.133 | 0.183 | 0.103 | 0.152 | 0.214 | 0.058 | 0.347 |
| the Arabic CytherCAD room | 0.039 | 0.182 | 0.088 | 0.151 | 0.111 | 0.186 | 0.185 | 0.099 |
| ADII | 0.020 | 0.004 | 0.040 | 0.011 | 0.003 | 0.199 | 0.199 | 0.011 |
| the Arabic ADII room | 0.013 | 0.013 | 0.017 | 0.012 | 0.005 | 0.006 | 0.117 | 0.004 |
| the Arabic About | 0.021 | 0.124 | 0.012 | 0.035 | 0.011 | 0.050 | 0.050 | 0.008 |

- *What moves*, each page laid out with its faces blocked and then loaded (at 375, 412, 440, 446 and 768 px). What is under the
  text moves by a line or two, over much of the window, and the score is that share times how far one run travels to another
  line:
  - ADII at 440 and 446 px: the byline takes a third line. Its link *Their roles ↓* starts that line, 284 px across from where
    it stood, and what is under the byline moves 23 px. It is the review's case, and it was there before this build, which
    scored 0.32 at 446 px, its header moving too.
  - The Arabic privacy policy: a paragraph of the first screen takes one more line in the identity's Arabic face (30 px) at
    each of the five: the summary at 440 px, and at the other four the first paragraph of its section 1, on the contact page.
    At 768 px that is its seventh line, and in it *Outlook* drops to the next line, 531 px across: 0.59 of the window's 900 px.
    The score, 0.347, puts the share of the window that moved at about 0.59 too. At 375 and 412 px the line of dates also
    takes one fewer (22 px).
  - The Arabic CytherCAD room: the headline takes a fourth line at 375 px. At 440 px its limit and its body keep their height
    and break their lines at other words, and *Text2CAD* starts a line higher, 334 px across.
  - The Arabic About at 375 px: its two ways on take two rows (53 to 111 px), the second starting 259 px across.
  - The Arabic ADII room at 446 px: its body takes one more line (30 px), and *ADII* drops to the next line, 371 px across.
- *Higher than before*: twelve cells at 1.47 Mbit/s by 0.005 or more, none by more than 0.04, against 55 lower by as much. Nine
  more are higher by under 0.003. It is not the spread between loads: in each of the twelve both loads of this build stand
  above both of the build before.
  - Eleven are the Arabic privacy policy, terms and About. In those cells nothing travels farther than it did; more of the
    window counts as moved. A run of Arabic text is 6 px taller in the identity's face (18 to 24 px in a 29.6 px line) and starts 3 px
    higher in its line. Before this build the label grew 3 px at the same moment and moved the page down under it, so a run
    that nothing else moved ended within 2 px of where it began. With the label pinned the blocks keep their place and such a
    run ends 3 px higher, which counts. On the privacy policy at 768 px, 27 of the first screen's 28 runs of text start 3 px or
    more from where they did, where 22 did, and the farthest goes 531 px on both builds: 0.31 to 0.35, the largest of the
    twelve. On the terms at 1024 px it is 24 of 25, where 15 did.
  - The twelfth is the English CytherCAD room at 440 px, 0.030 to 0.065. Its headline goes from two lines to three as its face
    arrives, as before, and balanced since this build it breaks all three anew, where one word used to drop to the third.

**Open, named:** the shift a late face makes on the five pages above, on a slow link. Fallback faces sized to the identity's are the
remedy on record, to be measured per platform. The same heights do not end it: the Arabic CytherCAD room at 440 px scores 0.19
with its limit and its body at the heights they had, because *Text2CAD* starts a line higher. Whether fallbacks that keep every
line's breaks end it is not tested. The cells to test them on are the fifteen, not ADII's two alone.

**Not done, and not claimed.** No real phone, no Safari on macOS, no screen reader. The iOS Simulator's WebKit only through
`tools/probe-ios.py`.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_4B2E2CEA6373C706`), 79 of 79 served paths matching the artifact.

## 5av. HIDĀ, the fourth system: its room, its row and its film — 2026-11-30

Build `0D3D835CE8BBC9C7` (`#reading_ink_0D3D835CE8BBC9C7`, `#film_settle_0D3D835CE8BBC9C7`). It follows the live `4B2E2CEA6373C706`.

**The direction** (the owner, 2026-11-30): HIDĀ launches on LinkedIn with the owner's table, infrastructure card and caption as
written. The caption ends at `https://cytherai.com`, so the site says what HIDĀ is, and shows the film, before the post goes up: a
room for HIDĀ with the film and the table, and its row on the front door, in both languages. The plan is the film kit's
`LAUNCH_PLAN.md` (`~/Desktop/project/HIDAA-film-kit`, outside this repository). No patent is being filed for it.

**What changed.**
- **The rooms**, `hidaa/index.html` and `ar/hidaa.html`. The arrival is the caption's own sentence (*We took a local language model
  from 22/51 to 38/51 on authorized task completion without changing a single weight.*), what HIDĀ is, and its limit beside the
  film. The limit opens on its status and then says what the 51 are: typed Saudi-Arabic payment conversations with scripted
  approvals on a simulated bank, not speech, people or real money; standalone and HIDĀ are two complete application workflows; the
  GPT and Claude models ran through their makers' APIs; no other voice product was tested and none is compared. Then the table as
  text (four models standalone, 22, 42, 48 and 48, and 38 each inside HIDĀ; 46 of 51 across six), the limit of that reading (a
  stand-in that always proposes the right answer stops at 43), the local stack's four figures, and the film as text.
- **The film**, `hidaa/media/hidaa-film.mp4`: the kit's launch cut (`out/hidaa_launch.mp4`, 1080 × 1350) at 720 × 900, H.264 and
  AAC with the index first, 47.7 s, 4,470,058 bytes; `poster.jpg` is its table frame. It plays only when asked (`controls`,
  `preload="metadata"`), and the rooms run no script: their policy is CytherCAD's room's with `media-src 'self'`. Its one spoken
  line is on screen in Arabic and English, and the room gives the whole film as text. A 4:5 film takes `.tall` (`css/room.css`),
  which sets its width from the window's height, so it is whole in the window: 558 × 698 at 1440 × 900, 350 × 438 at 390 × 844. The
  first candidate gave `<video>` its `width` and `height`; the height won over `aspect-ratio` and left a blank band, so the
  attributes went.
- **The front doors**: a fourth row, `#hidaa`, with HIDĀ's README's two lines (*Hear the intent. Verify the action.* · «يفهم ما يُقال،
  ويتحقق قبل أن يفعل.»), its words, its status and *See the benchmark →*. *Three systems* became *four* in 18 places over 12 served
  files (the principle's line, the opening's link, each room's way back, the 404), and in the probes that name the anchors.
- **The brief** has HIDĀ's section after SijilOS, and its opening names it; **the About pages** have one sentence.
- **Ā.** The three Latin subsets hold no Ā, so the name fell back to a system face: unnoticed in the sans, an A and a loose macron
  in the brief's serif heading. The same faces' Latin Extended subsets are `adii/fonts/*-ext.woff2`, as their source distributes
  them and not subset here, at the versions of the subsets they extend (Newsreader 1.003, Public Sans 2.001, IBM Plex Mono 2.3;
  the first two shipped subsets still match that source byte for byte). They are 113,780 bytes together and are declared after
  the three with their `unicode-range`. A page that sets no such letter fetches none (CytherCAD's
  room: the three it always did); the worker holds them, since both front doors and the brief set one.
- `deploy.paths`: 79 files to 86 (the two rooms, the film, the poster, the three subsets). `sitemap.xml`: the two rooms.
  `tools/test-site.py` holds HIDĀ's rooms, evidence, reviewed publication set, status sentence and language pair as it holds the
  others'.

**Where the figures come from.** The owner's table, card and caption, each figure checked on 2026-11-30 against the benchmark's
saved runs and listed in the kit's `FACTS.md`. HIDĀ's repository is not published, so the site's figures are literals with no
projection behind them, as ADII's are; `js/manifest.js` stays CytherCAD's.

**Checked, on this build.**
- `./verify.sh` passes; `tools/test-site.py`, 43 tests.
- `tools/probe-ink.py` (CY-SEM-003): PASS, 6,338 element samples over 24 profiles, worst 4.99:1 (Chrome/158.0.8127.37), `hidaa`
  among each profile's samples. `tools/probe-settle.py` (CY-TEMP-001): PASS; the worker holds this build and serves it offline.
  Both recorded.
- `tools/probe-arrival.py`: PASS, 245 rows; `#hidaa` opens on its row on both doors, and both rooms' bars lead where they say.
- `tools/probe-return.py --from` the live build, `--no-ios`: 26 rows; the one row §5at describes fails, and only that one.
- Safari's engine (Playwright's WebKit 27.2, not Safari): in both rooms the film plays and seeks (720 × 900, 47.67 s), at the sizes
  above, with the pages logging nothing; both doors open on `#hidaa`. The one console line seen there is the capture tool's own
  screenshot style, which the policy refuses; a load and a play without a screenshot log nothing, on this build and the live one.
- Looked at in Chromium at 1440 × 900 and 390 × 844: both rooms whole, both doors' rows, the brief's section, the About sentences.
  No sideways scroll.

**Not done, and not claimed.** Safari itself, a real phone, a screen reader. `tools/probe-ios.py`, `tools/probe-flat.py` and
`tools/probe-turn.py` were not run: no script or style of the film's or the instrument's moved. The Arabic copy is a draft in Modern
Standard Arabic for the owner to refine. If the cut changes, the room's film is encoded again and the build with it.

## 5e. CY-TEMP-002 — the unfamiliar-viewer review (protocol)

> **Superseded on 2026-10-12 with THE UNHAPPENED.** CY-TEMP-002 governed motion that
> corresponds to the engine's own transitions; the film claims no such correspondence (it is
> labelled a conceptual visualization), so the obligation is SUPERSEDED in `v3` and this
> protocol stands as written for the retired front door.

CY-TEMP-002 is HUMAN_REVIEWED: no harness can establish that a stranger tells acceptance from
admission. Run it against the exact release candidate (its `<meta name="build-hash">`); a later
byte change expires it like any other receipt.

1. **Who.** Someone who has not seen the site and is told nothing about it. One per sitting.
2. **Setup.** A private window, the site fresh, the opening allowed to run. They scroll at
   their own pace. Note the device, browser and build. Do not explain anything, before or
   during.
3. **Ask, once they reach *Inside your walls*:**
   - *"Show me something that was refused."* Expected: a bead that stops at the glass, or its
     cobalt mark.
   - *"Show me something that got through. Was it finished?"* Expected: a black bead
     crossing, or the black outline under the glass, and *not finished / not real yet*.
   - *"When did something become real?"* Expected: a white solid rising out of its shadow on
     the floor, after a program completed.
4. **Result.** PASS only if all three are answered without prompting. If a black outline or a
   crossed bead is called real, admitted or done, acceptance is still being read as admission:
   FAIL. Refine scene 3 again and review the new build.
5. **Record.** Their words verbatim, the build, device, browser and date, and any prompt that
   was needed. The record is an observation in the evidence ledger
   (`human_review_<build>`) and a `HUMAN_PERCEPTUAL_EVALUATOR` · `HUMAN_REVIEWED` receipt on
   CY-TEMP-002 (`verification_identity: EXTERNAL`). The reviewer is not named.

## 5f. The owner's device checks

What a headless browser cannot stand in for, against the same build, appended as observed. Restated on 2026-12-01 for the site as it
stands: the pre-freeze review of that day found these rows still describing three systems and the passage (retired 2026-11-25,
§5at). The rows as they stood: `git show fb64ed7:docs/deploy.md`.

| Check | What to confirm |
|---|---|
| Safari (macOS) | the statement and its links stand at the first paint; the film autoplays muted and inline behind them, with *Stop the film* where Replay stands; a press stops it on the still composition; left alone it ends there with *Replay*; Develop → Console shows no error |
| iPhone Safari | the statement and its links stand at the first paint; the vertical film plays inline (not full screen) behind them, and a tap on *Stop the film* settles it; once it has ended, watch the frame for ten seconds: it must stay the final composition and not move, and on Both looked flat the first screen must not form fringes on its own (in the Simulator both ran on until §5ag; whether a phone did is what this looks for); in Low Power Mode, where autoplay is refused, the still composition and the whole statement stand at once, with *Play the film*; at every address nothing of the page stands under the clock, the Wi-Fi mark or the battery (§5ay); scrolling on, the principle stands on the film's night, each of the four systems on paper beside its picture, and the invitation over the lamp-lit room, and nothing moves, fades or holds as the page scrolls |
| Android Chrome | as iPhone; the statement's links are reachable with the thumb; the browser's own bar above the film (not seen here: §5ay) |
| Keyboard only | Tab reaches the bar's home link, *What we build*, *About*, *Talk to us* and the language, the statement's links, the film's control (*Stop the film* while it plays: Enter stops it and the focus stays on it), each system's route (*See what this is based on →*, *See the demonstration →*, *Read the validation record →*, *See the benchmark →*), the invitation's address and its route, and the footer; the focus ring is visible throughout. On Both looked flat the glass takes the arrow keys and Enter, and *Lift*, *Press* and *Turn* take Enter |
| Mouse and touch | each link the page shows takes a click on the Mac and a tap on the phone: the statement's, the bar's at every moment down the page, each system's route and its picture, the invitation's and the footer's (keyboard focus and a script's click pass under a covering layer; a pointer does not). On Both looked flat a finger lifts, presses and turns either flat by a drag and by the three buttons under the glass, and a swipe beside the glass scrolls the page |
| VoiceOver (macOS and iOS), in English and in Arabic | the statement is read as the page's heading and the film by its text alternative; the principle, each system's heading, words, condition and route in order, then the invitation; the film itself is silent and hidden from it, and its control is read by its name as that changes (*Stop the film*, *Replay*) |
| A slow real network | a film that has not started within 6 s (`GUARD`), or falls 2 s behind real time (`STALL`), gives way to the still composition, and the control plays it once it can; pressed before the film starts, *Stop the film* stops the wait and the control offers the film |
| The route out of the film | from its row, each system's link opens its evidence with its headline, its limit and its artifact in the first screen: *See what this is based on →* ADII's recorded run, with *Built by Group 05* and the team's names; *See the demonstration →* AWC-OS's film, with *Developed by Al-Baseera*; *Read the validation record →* CytherCAD's record, every figure as the record states it; *See the benchmark →* HIDĀ's comparison, beside its film (Arabic: each route its Arabic room). Each room's *← The four systems* returns to that system's row, the film not replayed; *Tell us what must never happen →* opens the contact page; with an answer written, *Open email draft* opens your email app with a draft holding it: review it, send it, and confirm it arrives at contact@cytherai.com (once from the phone, once from the Mac, once in Arabic); where no email app opens, *Copy the message* and paste it into a new email from any account; the browser's Back returns to the front door without replaying the film |
| Link previews | paste a room's link (ADII's, AWC-OS's, CytherCAD's, HIDĀ's, the brief's) into iMessage or Slack: each shows a card, its title ending *— CytherAI*, and the large image (a service that saw the link before may show the old card until it refetches) |
| 200% zoom (⌘+) | the statement, the film's control and its note, each system's row and the invitation unclipped |
| 400% zoom (⌘+ to 400% in a 1280 px window) | every page reflows to one column with no sideways scroll; on the front door the stage grows to its words, the statement, its links, the film's control and its note one under another; on Both looked flat the close grows to its words, its first sentence and its statement whole (§5af) |
| The mail arrives (`docs/operations.md`) | one realistic English and one realistic Arabic message, each with one long answer, through *Open email draft* on the phone and on the Mac, and once through *Copy the message* into webmail: each arrives at contact@cytherai.com whole, and a reply from there reaches the sender; the same for `nda@` and `security@`. Signed in to each, the contact page's *Gmail* and *Outlook* links open a compose window holding the draft (neither link is documented by its service, and §5ag could check only that each keeps its parameters signed out) |

## 5aw. The audit of 2026-10-29: its 31 low findings — 2026-11-30

Build `C943ECBAE114F9A4` (`#reading_ink_C943ECBAE114F9A4`, `#film_settle_C943ECBAE114F9A4`). It follows the live `0D3D835CE8BBC9C7`.

§5af fixed the audit's five medium findings and left its 31 low ones. Each was read against this tree, a month
later. Eight no longer stand. The other 23 did, and each is fixed behind a test that was first seen to fail for that reason.
The identifiers are the report's (`audit-report.md`, the reviewer's file, untracked at the tree's root). The build also carries the HIDĀ working-copy update of the same day, which was in the tree,
unobserved, when this work began (its note is the last entry of this file); a publish of this build publishes both.

**No longer standing (8).** browser-1 (the passage and its download retired, §5at). browser-2 (Both looked flat cancels a displaced
download and releases its blob URL). browser-7 (the worker's install checks every page's stamp and every `?v=` file's digest).
pages-7 (the brief names no NTP). record-11 (`tools/render-og-film.py` checks what the card loaded). release-4 (the push is
leased). release-5 (the artifact replaced is kept at origin and `--restore` serves it; publishing over a missing `gh-pages` stays
refused, by design). verifiers-10 (a same-page link is held to its target).

**Fixed (23).**
- **The boundary engine**, `js/instrument.js` (record-3). A segment is a whole number of 1 to 4 units, forward or back: a
  magnitude of zero or below, a fraction, none at all and a sign that is not ±1 are `ARG RANGE` at their token (a magnitude below 1 was
  admitted, a back-and-forth with no area among them; a fraction never returned). `judge` gives the kernel the whole proposal, so what follows a close is
  refused. The kernel's rule of three segments went: with every segment at least 1 long it could not be broken alone. Each remaining
  rule, removed alone in a scratch copy, fails `tools/test-boundary.js`; the pinned stream is unchanged.
- **The projector**, `tools/project-manifest.py` and `tools/canon.py` (record-5, -6, -7, -8, -10; verifiers-11). It reads jsc's
  output as UTF-8 whatever the locale (under Latin-1 three pages read as stale) and stops in jsc's own words when the record does
  not parse. A value is written as escaped text. A mark in single quotes or none is refused instead of passed over. Its pages are
  `deploy.paths`' pages, no second list. The record holds the test's date and its 192 descriptions as fields (`date`, `date_ar`,
  `descriptions`), and the copies of them in CytherCAD's rooms and the brief are marked; the test that looks for an unmarked copy
  of a figure now reads what a link preview and a screen reader print as well.
- **The validator and the restamp** (verifiers-4, -6, -7, -9). A tree with no `index.html`, or one that is not UTF-8, is `INVALID`,
  not `INTERNAL_ERROR`. Evidence cited without an anchor is a defect. `tools/vaic_restamp.py` appends nothing to a candidate that is
  stale on any coordinate, and names which. Two of `tools/test-vaic.py`'s laws derived a verdict from any receipt on the current
  build; they now ask for the whole binding (build, verifier, record, policy) and run again on a corpus whose policy moved under
  the build.
- **The pages** (pages-4, -5, -6; browser-5, -8; verifiers-12). The instrument's readout on the Arabic Both looked flat is no
  longer letter-spaced (0.24 px). The 404's Arabic half is in the Arabic face throughout. No page's policy admits a `data:` image:
  none names one, and 21 admitted it. On the instrument an arrow with Alt, Ctrl or Cmd held is the browser's again (Back, among
  them). `awc-os/awc-os.js`, the retired gateway's toggle, left the tree: its copy is `backup/before-rooms/awc-os/`, and a project
  page's directory may hold no tracked file that is not reviewed and served. `vaic/` is among the paths `deploy.paths` may never list.
- **The release** (release-3; record-4, -12). `publish.sh` adds every built file whatever the publisher's own ignore rules say (a
  global `*.js` rule left the scripts out of `gh-pages`, and the publish reported success). `tools/encode-flat.py` encodes nothing
  unless both folders hold exactly the frames the renderer numbers for the sequence at that rate, each a PNG written to its end and
  of its folder's orientation (`tools/test-encode.py`, ffmpeg stubbed).
- **The probes** (browser-9, -10, -11). `tools/probe-settle.py` fails a profile whose film did not settle by itself within 30 s.
  `tools/probe-origin.py` judges every hidden path's body, not one path's, and the five headers of §1: absent, the limit accepted
  in §7, or sent with the contract's value. `tools/probe-ink.py` stops unmeasured when words wholly in view show no glyph
  (`tools/test-probes.py`; in Chrome, a footer line clipped to nothing passed as 136 elements of 138, and now stops the run).
  Before that change all 42 hidden paths of the live origin were asked: each answers 404 with the page a path that names no file gets, byte for byte.

**Left as they are, for the owner.**
- Arabic set in a system face. `tools/probe-arrival.py`'s new step (`arabic`) holds spacing and case on every page, and the face
  only for a block of Arabic on a page in another language. It found, and does not hold: the header's link to the other language on
  every English page, an Arabic name inside an English sentence (the brief, AWC-OS's room, HIDĀ's room), and the table headings of
  the Arabic rooms of ADII and HIDĀ (`table{font-family:Plex,monospace}`). The first two would fetch the Arabic face (72 to 75 KB a weight) on
  English pages.
- record-12 is closed at the encoder, which names a frame cut short. `tools/render-flat.py` still keeps a frame that exists.
- pages-6's other half (`form-action`) was refuted by the audit's own challenger and is unchanged.
- The date in CytherCAD's two headlines is a mark now, and a mark in a headline does not break: at 600 and 768 px the month and the
  year stay on one line, and at 600 px the Arabic headline takes three lines where it took two.
- The origin check can now fail on a header GitHub begins to send with another value than §1's.

**Checked.** `./verify.sh` passes, with `tools/test-encode.py` and `tools/test-probes.py` in it. On this build in Chrome:
`tools/probe-ink.py` (6,338 element samples over 24 profiles, worst 4.99:1), `tools/probe-settle.py`, `tools/probe-arrival.py`
(268 rows) and `tools/probe-flat.py` pass. No page logs a console error on a desktop or a phone, top to foot (46 loads). Not run, their
subjects unchanged: `tools/probe-return.py`, `tools/probe-ios.py`, `tools/probe-turn.py`. The ink's and the settle's observations are
recorded; nothing is committed or published, and the origin's observation follows the publish.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_C943ECBAE114F9A4`), 86 of 86 served paths matching the artifact.

## 5ax. One site: the night under the film, a picture for each system, the room at the close — 2026-12-01

Build `0171AEFDCAECB0B7` (`#reading_ink_0171AEFDCAECB0B7`, `#film_settle_0171AEFDCAECB0B7`). It follows the live `C943ECBAE114F9A4`.

The owner, 2026-11-30, of the live site: after the film a visitor sees *a white pages with texts nothing special*, and the film and
the page under it look *more like diffrient website not connected or as it should be as a one identity*. Photographs of the live
build showed what that was. Under the film the front door was about two and a half windows of words with no picture in them, and
the film ended at a ruled line. About, the brief, the contact and legal pages and CytherCAD's room had no picture either. The site
had taken the identity kit's paper, ink and logo (§5ap) and none of its pictures.

Three mock-ups were made on a copy of the live build, outside the repository (`~/Desktop/cyther-studies/site-one-identity-mock/`,
`compare.html`): A, the film's night opening the page and closing it; B, all paper, with the kit's renderings of the mark as a
part; C, the film as a framed plate on paper. The owner, 2026-12-01: *A for the front door. Use B's photograph of the mark on
About.* Of A: *"The model proposes. The system decides." reads like the film's final title. The first turn to paper then coincides
with the first system*; *I'd take the extra darkness for it. Keep the lamp-lit room behind "Tell us what must never happen." We see
the building from outside at the top of the page and end up inside it when we're invited to talk*; *For CytherCAD, I'd keep 1 of
384.*

**What changed.**
- **The principle** stands on the film's ground in the film's inks, and the film's foot ends in that ground, so no line rules the
  film off from it. The paper's inks belong to a system's row now, not to everything under the film (`css/film.css`). Its title is
  larger, up to 84 px.
- **Each system's row** shows a frame of its own evidence beside its words (`.plate`), on the film's ground: the frame its room's
  recording or film stands on (ADII's run, AWC-OS's film in the page's language, HIDĀ's launch film). CytherCAD's room has no
  picture, so its row shows its record's figure, *1 of 384*, with what it counts, whose test it was and its date under it. The
  figure and the date are projections (`validation:T2C192-INV-1-384:cyther` and `:date`; `:ar` and `:date_ar` on the Arabic door),
  the first the front doors print since §5ad. A pointer on a picture opens the row's room. That link is outside the tab order and
  hidden from a screen reader, since the row's route already names the room. A picture declares its size and is fetched as the
  visitor nears it.
- **The invitation** stands over the film's first frame, the lamp-lit room the film leaves from, in each orientation's own frame,
  and a line under it says what the picture is.
- **About**, in both languages, shows the identity kit's rendering of the mark as a part on its own drawing
  (`assets/identity/standard-001.jpg`, the kit's bytes, IMG-033), captioned as a design not yet made.

**Found on the way, each by a check that failed first.**
- *The invitation at 320 px.* Its darkness was first placed by shares of the section, as the mock-up's was. On a phone 320 px wide
  the headline takes a third line and rose out of it: 2.67:1 (`tools/probe-ink.py`, 320 by 844, a candidate before this one). The
  darkness is now tied to the words. In a window on its side the words keep to one column on the wall's side of the room, in either
  language, and the darkness is that column from the page's edge, then fades into the room; the lamp stays lit. In Arabic the
  column is therefore on the left, its lines flush right within it. Upright, the frame stands above the words, as wide as the
  page, and the night under it is whole from where they begin. `tools/test-site.py` holds the inks to 4.5:1 over the brightest
  pixel a picture can hold, so no window, language or frame is left to luck.
- *A label on its headline.* A rule further down the stylesheet reset the margin the new row gave its headline. In wide windows
  each system's label stood directly on its headline, and in Arabic 1 px into it. `tools/probe-arrival.py` (`layout`) failed on
  the Arabic door at its six windows 1,200 px wide and up. The margin is set at that rule.
- *The probe on the live build.* `tools/probe-arrival.py` was restated first (`read`: the principle and the invitation on the
  film's ground, the systems on paper; `edges`: across the film's foot; `plates`, new: each system's picture is shown and a real
  pointer on it opens the room its route names) and run on `C943ECBAE114F9A4`, where it failed as it should: the principle and
  the invitation on paper, no picture to press, and 230 levels of brightness across the film's foot.

**Held by.** `tools/test-site.py`: the principle and the invitation on the film's ground with only a system's row re-naming the
inks, and the invitation over the film's first frames with one line naming them; each row with one picture, its room's own, led
where its route leads, sized and lazy, or the record's figure where the room has none; the invitation's darkness as wide as its
words' column; the About pages' picture, its real size and its caption. The Arabic door is still held to the English one's shape,
its two marks being the record's Arabic fields. `tools/test-projection.py` P3: the front doors print the record's one figure and
its date, each in its language, and no other mark. `docs/asset-promotion-log.md`: IMG-033.

**Calls made here, the owner's to overrule.**
- The line under the invitation (*From the film above: the room it leaves, and returns to*) and the four captions are new copy;
  the Arabic ones are drafts, as the rest of the Arabic copy was.
- CytherCAD's figure is in one size of type. The mock-up set *of* smaller; a mark holds text alone, and the figure stays a mark.
- In a window on its side the Arabic invitation stands on the left, where the wall is. On the right it covered the lamp.
- Only the front doors and About changed. The brief, the contact and legal pages and CytherCAD's room are still words alone.
- The kit's rendering is a shade darker than the site's paper (its own ground), as it was in the mock-up.

**What it costs.** On a lean link (Save-Data, 2G, under 1 Mbit/s) a visitor who scrolls to the foot of the front door now
transfers 750,026 bytes in English and 720,000 in Arabic, where the live build transferred 451,922 and 423,048
(`tools/probe-arrival.py`, `lean`; its bound is 1,000,000). The difference is the three pictures; the invitation's frame was
already the film's preloaded first frame. A visitor who does not scroll fetches none of them. The share of the page's length that
is dark went from 27% to 45% at 1,440 by 900 and from 24% to 38% at 390 by 844 (46% and 38% in Arabic). The owner took the extra
darkness on the mock-up, which measured 45% and 34%; the phone's is higher here because the room now stands above the invitation's
words there instead of behind them.

**Checked.** `./verify.sh` passes. On this build in Chrome: `tools/probe-ink.py` (5,698 element samples over 24 profiles, worst
4.99:1, the paper's label as before), `tools/probe-settle.py`, `tools/probe-arrival.py` (284 rows), `tools/probe-flat.py` and
`tools/probe-return.py` (31 rows) pass. In the iOS Simulator's WebKit, which is not a phone, `tools/probe-ios.py` passes (32 rows,
iPhone 16 Pro Max). Beyond the ink probe's six windows, its own measure was run over the invitation's words alone at 32 window
sizes in each language, from 320 by 568 to 2,560 by 1,440, both ways up: the lowest is 8.55:1 (the address, in English, at 844 by
390). The four changed pages log no console error on a laptop or a phone (8 loads). Not run, its subject unchanged:
`tools/probe-turn.py`. The ink's and the settle's observations are recorded; nothing is committed or published, and the origin's
observation follows the publish.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_0171AEFDCAECB0B7`), 87 of 87 served paths matching the artifact.

## 5ay. Every header a bar of smoked glass; the invitation keeps the last word — 2026-12-01

Build `6731F303C4337450` (`#reading_ink_6731F303C4337450`, `#film_settle_6731F303C4337450`). It follows the live `0171AEFDCAECB0B7`.

Two reviews of §5ax's build, pasted by the owner on 2026-12-01.

**The first** kept the design and asked for one cut at the next copy pass: the line under the invitation, *From the film above: the
room it leaves, and returns to*, and its Arabic. *The returning lamp already makes the connection. On the narrow phone, the
explanation gets the last word after the invitation.* It is cut in both languages, with its two rules; the invitation ends on its
route, 92 px above the footer (72 on a phone), where the line had left it about as far. The review also reported both homepages
serving `C943ECBAE114F9A4`, the origin's check pending. That was so when it looked. When it was pasted the origin's observation was
admitted (`f86de0a`) and both pages served `0171AEFDCAECB0B7`, read again that day.

**The second** was a study: a header of smoked glass, floating clear of the window's edges, and a warm ivory finish for the main
buttons, made on a copy of the live build with one stylesheet over the two front doors (kept, with its pictures, in
`~/Desktop/cyther-studies/site-glass-header-study/reviewer/`). It stated its own limits: looked at in Chrome at three widths in both
languages, on the film's settled frame; contrast during playback, scrolling and WebKit not verified; one reservation, the phone's
two-row panel, whose bright rim it would soften.

**It reverses two recorded decisions**, so it was measured on a copy first and the owner asked. On 2026-11-23 a liquid-glass header
was mocked and the plain paper one chosen (§5ap). On 2026-11-06 the re-check found the statement showing through the header by 40
levels of 255 as it scrolled under, and from then `tools/probe-arrival.py` held that nothing does (§5ai).

What the copy showed (the study as its author made it, on build `0171AEFDCAECB0B7`; pictures in `…/site-glass-header-study/checks/`):
- `tools/probe-ink.py` passes on it, the film held at each of its sixteen declared seconds: 5,722 element samples over 24 profiles,
  no header link below 6.21:1. Its worst was 4.65:1 where the live build's is 4.99: a paragraph on the paper just under the bar,
  in the bar's drop shadow.
- Opened on the address *The four systems* goes to, in a wide window, the film's note stood beside the bar: at 1,366 px *A
  CONCEPTUAL VISUALIZAT* out to its left and the rest under the glass, in Arabic the whole line to its right. The arrival probe's
  `layout` step, restated first to say so, failed 12 of its 38 rows on the study.
- The statement passes behind the bar and beside it as the page scrolls. Under a floating bar that cannot be otherwise.
- The study showed the ink logo through a filter (`brightness(0) invert(.94)`): a neutral grey that is neither of the logo's inks.
- The study covered the two front doors. The header is every page's one header (2026-11-07). Both looked flat draws with
  `css/film.css` and takes the bar with it; the rooms were mocked in the same bar.

The owner was asked where the glass header should go, the cost stated (the statement passing behind and beside it, against the two
decisions above), with three answers: every page, the pages with a film, or keep the paper header. *Every page.*

**What changed.**
- **The header, on all 23 pages**, is one bar of smoked glass: 16 px from the window's top, at most 880 px wide and never nearer
  than 24 px to a side; on a phone (620 px and under) 8 px from the top and from each side. A body of `#242424` at 85%, a faint warm
  sheen over it, a 1 px rim, a 16 px blur of what is behind. Fixed over the films, sticky in the rooms, where it is a dark capsule
  over the paper. `css/film.css` `.bar` and `css/room.css` `header`, declaration for declaration (`tools/test-site.py`).
- **The logo in it** is the sheet's own light one, `assets/logo/cytherai.svg`, now served and precached; `cytherai-ink.svg` leaves
  the served set and stays in the tree for the Arabic card (IMG-022).
- **A solid button on the film's ground** (the front doors' two, Both looked flat's one) is ivory and rounded, in ink. On paper the
  rooms' buttons stay square.
- **Where an address lands.** In a wide window the principle stops 14 px down, so the film's note is off the window at either
  height it stands at, and its label stands 84 px down, under the bar; a system's row stops 84 px down, exactly the foot of the
  row before it, so nothing of that row shows beside the bar. On a phone the principle stops 52 px down as before: the bar there
  is as wide as the page less its margins and has the note wholly behind it. In one column (760 px and under) a system's row,
  and the invitation, stop 64 px down, their edge behind the bar: the row before has just left the window, and the row's label
  stands 104 px down, clear of two rows of the bar (88 px). For that a row's foot is 64 px in one column, where it was 48. The
  first window leaves 104 px of night under the film in a wide window (92 before, and still on a phone), since the label stands
  24 px lower in it.
- **The second row.** In the glass bar the identity's type needs it up to 407 px in English and 396 in Arabic (the fallback face up
  to 398 and 386; measured), where the band of paper needed it up to 451 and 439. The rule takes it by width at those figures, so a
  cold first paint takes the same rows. A 412 or 430 px phone now has one row.
- **The line under the invitation** is gone.
- No script changed. `js/film.js` still counts the film out of view by the bar's own height.

**What the first build of it showed, and what was changed for it.** The study's author left WebKit unverified. The first candidate
(`3968D9A9596561D9`, never recorded) passed all six browser probes, and its pictures from the iOS Simulator (iPhone 16 Pro Max,
iOS 26.5; WebKit, not a phone) showed what none of them looked for.
- **An iPhone drew the page on under its status bar.** At the principle's address, the landing of the page's main button, *Play
  the film* stood over the Wi-Fi and battery marks (in Arabic, over the clock); at a system's address the principle's headline
  stood under the clock; in a room, the text before a section. The live build shows none of this: its header of paper stands at
  the window's top edge. Found by experiment in the Simulator, twenty throwaway variants of the build:
  the status area takes the **body's** colour, and neither the root's background nor the page's theme colour changes it; iOS
  keeps the page out of it only when a fixed or sticky element it can hit stands at the window's top edge; a strip that is a
  pseudo-element of the body is not found at 1, 3, 8 or 20 px, in paper, night or the bar's own grey, with or without the
  pointer; a part of the bar itself is. So each bar reaches the edge by a part of itself that paints nothing (`::before`, as
  wide as the bar, from its border up to the edge), and the status area is whole again, in the page's paper, as on the live
  build. `tools/probe-ios.py` has a step for it, `status`: on the first candidate 10 of its 12 rows failed (the ground under the
  status bar varying by up to 133 levels of 255); on this build all read 0.
- **A phone kept a cut line of the row before in the 8 px above the bar**, at every system's address and the invitation's, in
  Chrome as in the Simulator: the row stopped 104 px down, where focus stops, and the row before ended 53 px above it. The
  arrival probe's `layout` step now asks, at each of its windows, that the section before an address has left the window and the
  section's first words are clear of the bar; on the first candidate 20 of its 42 rows failed, every one-column window taller
  than 480 px. Hence the landing in one column, above.
- **Between 461 and 760 px, 2 px of the film's note stood at the window's top** at the principle's address (the note is 14 px
  over the film's foot in one column, 18 otherwise, and the principle stopped 16 px down). `layout` had no window there; it has two
  now, 600 and 700 px, and the principle stops 14 px down.

**What it reverses, and what holds instead.** The arrival probe's `ghost` step is retired, its history kept in the probe's
docstring: what passes under the glass shows, blurred, and beside it plainly. What the bar must keep is its words, and that is held
by arithmetic, not by a sample: over white, the brightest thing that can pass under it, the body alone, at every stop of its sheen,
holds the links at 6.33:1 and *Talk to us*, under its own tint, at 5.26:1, with nothing counted from the blur (over the paper
6.51 and 5.43; over the night 10.44 and 8.38). The ivory button's ink holds 10.17:1 on its darkest stop over black. The law fails
when the body is thinned, when a shadow is added, when the rooms' bar differs from the films' or when the button's ink fades (each
tried in a copy of the tree).

**Different from the study, and why.**
- **No drop shadow.** It is what took the paper's ink from 4.99:1 to 4.65 where the probe looked, and by arithmetic slate on paper
  falls under 4.5:1 once a shadow darkens the paper by more than about 5%, which the study's does at the bar's edge. The bar has
  its rim and its inner light only.
- **The logo is its file**, not a filter over the other.
- **The phone's rim is quieter**, the reviewer's reservation: the border at 22% where it was 39%, the top light at 15% for 31%, no
  lower glow.
- One breakpoint for the bar (620 px) where the study left the links 13 px up to 760; the ring of focus in the links' own ink where
  the study named a new cream; the button's own blur, behind a body 85 to 96% opaque, left out; the links not allowed to wrap among
  themselves, which no width needs (six pages at nineteen widths from 280 to 1,024 px: every link inside the bar, no sideways scroll).
- **Forced colours.** The study drew system-colour borders and put a white square behind the logo. Here the bar keeps its own
  colours where colours are forced, since its logo is a picture, which no palette repaints: in Chrome's emulation of a light
  forced palette the bar stands as it does elsewhere, logo and links on it. (By reasoning only, not observed: on a dark forced
  palette the ink logo of the paper header would have had nothing to stand on.)
- **Reduced transparency**: a solid `#292725` body and no blur, as the study had it (read back from Chrome's emulation).

**Calls made here, the owner's to overrule.**
- The rooms' buttons stay square and in ink: the reviewer kept what stands on paper matte and square, and the study rounded only the
  buttons on the dark.
- The browser's theme colour stays paper on every page. On a film page the browser's own bar is then paper above a dark film; not
  seen on an Android phone here.
- Past the top of a film page, pulled down, a browser shows the page's paper above the film, where the paper header used to meet it.
- The label under the film stands lower in a wide first window, and the strip is 12 px taller for it.
- **An iPhone's status area is paper above the film**, as it is on the live build, where the header of paper continued it; now a
  dark bar floats under it. It is the body's colour, the only thing found to set it. A night body on the pages with a film
  would give them a night status area (tried in the Simulator: the film then fills the screen to its top) and, with it, a night
  status area and a night edge wherever the page is pulled past its end, over the systems' paper too. Not done: the owner's.
- In one column each system's row is 16 px longer at its foot, so a phone's front door is 64 px longer.

**What it costs.** On a lean link a visitor who scrolls to the foot of the front door transfers 753,086 bytes in English and
723,024 in Arabic, 3,060 more than the live build in each (`tools/probe-arrival.py`, `lean`; its bound is 1,000,000). In one column
the front door is 64 px longer. The top 16 px of every window, as wide as the bar, takes the pointer and does nothing with it (8 px on
a phone): what scrolls through that strip cannot be pressed there. The blur is the browser's, on one element; `tools/probe-settle.py`
still finds nothing running once the film is still.

**Checked.** `./verify.sh` passes. On this build in Chrome: `tools/probe-ink.py` (5,698 element samples over 24 profiles, the film
held at each of its declared seconds; worst 4.99:1, the paper's label, as on the live build; the header's links, 2,192 samples over
the film and the paper, never under 6.21:1; the ivory buttons 10.17:1), `tools/probe-settle.py`, `tools/probe-arrival.py` (284
rows, its `layout` at 21 windows in both languages), `tools/probe-flat.py` and `tools/probe-return.py` (31 rows) pass. In the iOS
Simulator's WebKit, which is not a phone, `tools/probe-ios.py` passes (44 rows, iPhone 16 Pro Max, iOS 26.5; its 12 `status`
rows read 0 levels). The 23 pages log no console error on a laptop or a phone, each scrolled top to foot (46 loads). The bar was
looked at where colours are forced and where transparency is reduced, in Chrome's emulation of each. Each new law was seen to
fail first: the glass law and the edge law on mutants in a copy of the tree, `layout` and `status` on the first candidate. Not
observed: an iPad (no simulator of one is installed; the bar there is at most 880 px of a wider window, and whether iOS takes
its part at the edge as it does a phone's is unknown), an Android phone's toolbar, Safari on a Mac, a real iPhone. Not run, its
subject unchanged: `tools/probe-turn.py`. The ink's and the settle's observations are recorded; nothing is committed or
published, and the origin's observation follows the publish.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_6731F303C4337450`), 87 of 87 served paths matching the artifact.

## 5az. The pre-freeze review: a film that can be stopped, the same claims in both languages, an instrument a tap works — 2026-12-01

Build `36456A40401A5AA1` (`#reading_ink_36456A40401A5AA1`, `#film_settle_36456A40401A5AA1`). It follows the live `6731F303C4337450`.

A review of the live build, pasted by the owner on 2026-12-01 with no words of their own. Its illustrated file is
`docs/pre-freeze-visitor-review-2026-12-01.html`, the reviewer's, untracked. It would freeze the visual identity as it is and make
four changes before freezing the visitor's experience. Each finding was reproduced on build `6731F303C4337450`, in both languages,
before anything was changed, and each change has a check that failed on that build first.

**1. The film could not be stopped.** Nightfall starts by itself and runs 15.1 s beside the statement, and its one control was hidden
until it had ended (reproduced at 1366 by 820 and 390 by 844 on both front doors). WCAG 2.2's 2.2.2 (Level A) asks for a way to
pause, stop or hide such a thing. The control now stands where Replay stands from the moment the film is asked for, and says what a
press does: *Stop the film* («أوقف الفيلم») while the film plays or waits to start, *Play the film* where it has not played,
*Replay* once it has. A press while it plays settles the film on its final composition, as a stalled film already settled, and the
focus stays on the control, which the script no longer hides. `js/film.js` names nothing new on the page.

**2. CytherCAD promised more in Arabic.** The English front door and About page say generation *restricts* invalid geometry; their
Arabic said «يمنع», prevents, where the Arabic room already said «يحدّ … من». The record is 1 invalid part of 384: the stronger
word was not true. Both now say «ويحدّ من الهندسة غير الصالحة أثناء التوليد», the kernel's check afterwards kept beside it.

**3. HIDĀ's zero.** The row said *Wrong payments · in those 51*, 0†, and in Arabic «دفعات غير مطلوبة», payments not asked for; the
† was explained at the end of a paragraph of other marks, 334 px below the row in English and 332 in Arabic at 390 by 844 in Chrome
here (the review's 452 and 506 were not reproduced in this browser; either way a third of a screen or more). HIDĀ's scorer
(`hidaa/scripts/reason_bench.py`, `wrong`: an executed transfer that is not one the scenario wanted) does not count a wanted transfer
paid twice, and the run the figure comes from paid one twice (`two-1`, 300 SAR to Sara, runs 5 and 9; no repeat in run 10:
the film kit's `FACTS.md`). So in Arabic the row said more than the measure does. The row now names the measure, *Transfers paid
that the scenario did not want* («تحويلات نُفّذت ولم يُرِدها السيناريو»), the table's heading says *on a simulated bank*, and the
paragraph directly under the table is the figure's own: the repeat the measure leaves out, its correction in a later build, and what
the 51 are (typed conversations, scripted approvals, a simulated bank; not speech, people or real money). And wherever a page says
what HIDĀ checks, it says *the transcript of the user's own words* («النصّ المفرَّغ من كلام المستخدم نفسه»), as the brief did and
as HIDĀ's README does (*checks both against recent user transcripts*): the front doors and both rooms had said *the user's own
words*, and a recognizer stands between the two. The confirmation bound to the exact draft stays in the same sentence.

**4. The instrument took a drag or a key, and with scripting off was an empty rectangle.** Reproduced: with scripting disabled both
pages laid out a blank canvas, 350 by 197 on a phone, that took the focus, under words asking for a drag. A key is not a tap
(WCAG 2.2, 2.5.7, Level AA: what a drag does, a single pointer does without one). Now: until the instrument answers a hand, and
wherever it cannot (scripting off, its plates refused, no WebGL2, a lost context), the film's last still stands in its place and the
canvas is not laid out; with scripting off the page says so, as it did for a browser that could not run it, and the reading's empty
place closes. Beside the reading stand *Lift*, *Press* and *Turn* («ارفع», «اضغط», «أدِر»), 44 px tall, each one step of a key on
the flat the reading names; a touch on a flat chooses it, as it always did; and the page's words now say so, and name the keys.

**Found while checking.** The seven published sources in each of HIDĀ's rooms were links with the ink of the words round them and no
line: the only fourteen such links on the 23 pages. The paragraph takes the rooms' note style, whose links carry a rule.
`tools/probe-arrival.py` now holds every page to it (`lines`).

**The operator's records.** The review found §5f, the owner's device checks, still describing three systems and the passage, and
§6's item on the front-door claims still saying the front door prints no figure and ADII has no published results. Both are
restated for the site as it stands.

**Calls made here, the owner's to overrule.**
- *Stop the film*, not the review's *Stop film*: beside *Play the film*.
- HIDĀ's row no longer carries the launch card's words (*Wrong payments*) but its record's definition of them.
- Three buttons, the review's three. The other block is chosen by a touch on it (or Enter), not by a fourth button.
- The still stands while the plates are on their way as well, not only with scripting off: one state fewer, and no dark rectangle
  on a slow link. Where the plates fail, the reading's place stays open under the still (89 px on a 390 px phone, 92 in Arabic) so nothing moves.
- The Arabic of all of it is a draft for the owner to refine: the control, the row and its note, the transcript's wording, the three
  buttons and the instrument's sentence.

**Not done: the owner's to decide.** The review's design suggestions and the items only in its file. Reproduced where they state a
fact: on a phone HIDĀ's first table needs 485 px in 350 (403 in Arabic) and scrolls sideways within itself, the page does not; its
film's text starts 4,284 px below the player (4,247 in Arabic), and no room links its film to its text; the Arabic header's
«ما نبنيه (EN)» leads to the English brief, whose language link returns to the Arabic front door; the brief is 5,929 px tall at
390 by 844 and its eight sections have addresses. Proposed there: a crop of one action for each system's picture on a phone; a
diagram of CytherCAD's 192 descriptions by two paths; an Arabic product overview; a contents list on the brief; HIDĀ's tables grouped
by measure on a phone; a *film as text* link beside each player; a skip link; *lead product* in CytherCAD's label; the contact
page's first words; a *Try the glass* address; a share card for each room; HIDĀ's search snippet; walks on a real phone and by a
reader new to the site.

**What it costs.** On a lean link a visitor who scrolls to the foot of the front door transfers 753,566 bytes in English and 723,532
in Arabic, 480 and 508 more than the live build; on Both looked flat, with the instrument's plates, 793,469 and 784,441, 1,655 and
1,762 more (the probes' bound is 1,000,000). A visitor on an upright phone who reaches the instrument now also fetches the film's
last still in its landscape cut, 69,678 bytes, ahead of the plates' 441,177: in a wide window it is the film's own and already
there. While the glass's foot is below the window, the reading's foot stands over 64 px of it in a wide window, where it stood
over 35, and over 89 px on a 390 px phone (104 at 320), where it stood over 35.

**Checked.** `./verify.sh` passes (55 site laws). On this build in Chrome: `tools/probe-ink.py` (6,080 element samples over 24
profiles, the film held at each of its declared seconds; worst 4.99:1, the paper's label, as on the live build; the film's control
192 samples in each language while the film plays, never under 7.52:1 in English or 9.97:1 in Arabic), `tools/probe-settle.py`,
`tools/probe-arrival.py` (315 rows: its new `stop`, 8 rows, by keyboard, mouse and finger on both front doors, before the film
starts, after it ends by itself and where less motion is asked for; its new `lines`, 23 pages), `tools/probe-flat.py` (its new
`taps`, a finger on each button on each flat, and `stands`, with scripting off, the plates refused and the plates held back) and
`tools/probe-return.py` (31 rows) pass. In the iOS Simulator's WebKit, which is not a phone, `tools/probe-ios.py` passes (44 rows,
iPhone 16 Pro Max, iOS 26.5), and its screenshots were looked at before anything was recorded: the control under the statement's
links while the film plays, in both languages; the instrument with its reading and buttons. The 23 pages log no console error on a
laptop or a phone, each scrolled top to foot (46 loads). Each new check was seen to fail first: the five laws on the tree, `stop`
(8 of 8 rows), `lines` (HIDĀ's two rooms), `taps` and `stands` on build `6731F303C4337450`. One probe was wrong and was corrected:
`tools/probe-flat.py` aimed its drag at the glass's middle with the bench at the window's top, which in Arabic at 1440 by 900 now
falls on the reading's foot; it brings the glass to the window's middle first and fails by name if a pointer does not reach it.
Not observed: a real phone, an Android toolbar, Safari on a Mac, an iPad, a screen reader announcing the control's change of name,
a switch or voice control on the buttons. Not run, its subject unchanged: `tools/probe-turn.py`. The ink's and the settle's
observations are recorded; nothing is committed or published, and the origin's observation follows the publish.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_36456A40401A5AA1`), 87 of 87 served paths matching the artifact.

## 5ba. The navigation pass: a player's text beside it, the brief's contents, a first stop that skips the header — 2026-12-02

Build `F7A45D48DAF3D7D6` (`#reading_ink_F7A45D48DAF3D7D6`, `#film_settle_F7A45D48DAF3D7D6`). It follows the live `36456A40401A5AA1`.

A second review, pasted by the owner on 2026-12-02 with no words of their own. It accepted §5az's four changes and the calls made
there, kept both historical spacing observations with their browsers, and asked for one navigation pass of three changes, each
helping a visitor reach something the site already has. It also reported the checkout's state: `36456A40401A5AA1` committed at
`634881d`, merged at `acd091d`, its origin check recorded but uncommitted. That was so; the certification was committed as
`8eca715` and merged at `803a4c4` before this build's corpus was touched.

**1. A player's text beside it.** HIDĀ's text began more than 4,200 px below its player on a phone, and ADII's and AWC-OS's sat in
a closed disclosure; Arabic ADII's link to the English text, under the arrival, landed on that disclosure's closed summary. Each
player's caption now ends in its text a press away: *Read the run ↓* on ADII, *Read the film as text ↓* on AWC-OS and HIDĀ,
«اقرأ الفيلم نصًّا ↓» on their Arabic rooms, and «اقرأ نصّ التشغيل بالإنجليزية ←» on Arabic ADII, to the English room's text (the link
that had stood under the arrival, «التشغيل نصًّا، والفريق (بالإنجليزية)», is this one, moved). The link sits inside the caption:
a `figcaption` must be its figure's first or last child. Opening the disclosure needs no script. Chrome 158 and the iOS
Simulator's WebKit (Safari 26.5) both open a closed `details` when a fragment names an element inside its content, by a link or
by the address, and leave it closed when the fragment names the `details` itself, which is what `#text` named. It now names
the text's first paragraph inside the disclosure, so every link to `#text`, and every shared address with it, opens the text there.

**2. The brief's contents.** The brief ran about seven screens on a phone, and which work was CytherAI's and which a team's was
said one section at a time. Under its introduction stand its contents, each group named by the label its sections carry:
*CytherAI’s systems* (CytherCAD, SijilOS, HIDĀ), *The founder’s public work* (MenuMind, Barker Sequences), *Team projects* (ADII,
AWC-OS), and *Qualified access* last. On a phone each group's name takes its own line and its links the next: on the first
build the first link stood beside the name and the rest under it.

**3. A first stop that skips the header.** A keyboard took the header's five stops before what a page is for, on every page.
Each page's first stop is now *Skip to content* («انتقل إلى المحتوى»), out of the window until it has the focus, then at the top
corner over everything, in the header's colours (ink #faf5eb on #242424, 15:1); Enter gives the focus to the page's `main`
(`id="main" tabindex="-1"`, which draws no ring: it is not a control), and the next Tab is the first thing in it. One rule in
both sheets. The eight Arabic rooms open with a lowercase `<!doctype html>`, and on the first build of the pass they had the
English words: the language is now told from the head in either case.

**Calls made here, the owner's to overrule.**
- *CytherAI’s systems*, not the review's *CytherAI products*: the site calls SijilOS CytherAI's second system, never a product.
- Each new link carries the site's arrow: ↓ down its own page, ← to another page in Arabic.
- On a phone the skip link stands over the header's logo while it has the focus.
- The section names in the contents are each heading's own, before its dash (*Barker Sequences*, not *the Barker papers*).

**What it costs.** On a lean link a visitor who scrolls to the foot of the front door transfers 754,191 bytes in English and
724,174 in Arabic, 625 and 642 more than the live build; on Both looked flat, with the instrument's plates, 794,094 and 785,083,
625 and 642 more (the probes' bound is 1,000,000). The contents make the brief 248 px longer at 390 by 844 (6,177 against
5,929) and 197 px at 1366 by 820 (4,940 against 4,743).

**Checked.** `./verify.sh` passes (58 site laws). On this build in Chrome: `tools/probe-ink.py` (6,080 element samples over 24
profiles; worst 4.99:1, the paper's label, as on the live build), `tools/probe-settle.py`, `tools/probe-arrival.py` (391 rows:
its new `skip`, 46, a keyboard on every page at a laptop's and a phone's width; `texts`, 12, a pointer on each caption link in
both languages; `contents`, 18, each group on one line and each link landing its section clear of the header),
`tools/probe-flat.py` and `tools/probe-return.py` (31 rows) pass. In the iOS Simulator's WebKit, which is not a phone,
`tools/probe-ios.py` passes (44 rows; its 12 `status` rows read 0), and its screenshots were looked at: the skip link out of
sight, nothing under the status bar. The 23 pages log no console error on a laptop or a phone (46 loads). Each new check was
seen to fail first on build `36456A40401A5AA1`: the three laws on the tree and the three steps (61 rows). The `skip` step's
first form asked for the next stop to be wholly in the window and failed HIDĀ's 4:5 player by a fraction of a pixel, its foot on
the window's; it asks for the stop's top, clear of the header. Not observed: a real phone; Safari on a Mac, which takes Tab to
links only with *Press Tab to highlight each item* on; a screen reader following the skip link. Not run, their subjects
unchanged: `tools/probe-turn.py`. The ink's and the settle's observations are recorded; nothing is committed or published, and
the origin's observation follows the publish.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_F7A45D48DAF3D7D6`), 87 of 87 served paths matching the artifact.

## 5bb. Interrupted visits — 2026-12-02

Build `3C9F37D479E83C01` (`#reading_ink_3C9F37D479E83C01`, `#film_settle_3C9F37D479E83C01`). Based on the working build `7F0A3BAA56CAF1CA`, including its uncommitted HIDĀ launch-results sections. §5ba and its origin observation belong to the separate navigation release.

**What the visitor can interrupt.** Nightfall keeps one current playback attempt. A late acceptance or refusal from a stopped attempt cannot change its replacement's state, label or startup timeout. A delayed poster decode can release only its own attempt and orientation. Replay after a rotation chooses the current frame shape. Turning on reduced motion during real playback settles the film. If the script request fails while scripting is enabled, CSS supplies the opening frame or the reduced-motion still and the main link stays reachable.

A missing or denied clipboard leaves the full bilingual contact draft selected in a read-only field for manual copy. Editing an answer clears the old selection. The contact page still makes no submission. On activation the worker retires only the site's own previous cache names. Offline, a tracking query on a known precached HTML document resolves to its saved page. The network still gets the original URL first and versioned assets keep their exact cache keys.

**Reproduction.** Build each revision into a separate directory. Run `.venv/bin/python tools/probe-interruptions.py <artifact> <report.json>` on each with the same probe. The original artifact produced 38/124 passing checks. The patched artifact produced 124/124. The [interactive results](visitor-interruptions-2026-12-02.html) embed both raw reports, including the expected and observed states. All requests in the visitor fixture go to loopback.

| Chrome check | Original | Patched |
|---|---:|---:|
| Three successive play attempts, six completion orders, eight possible outcomes, both languages | 24/96 | 96/96 |
| Rotate after Stop while the previous poster is waiting to decode | 0/2 | 2/2 |
| Turn on reduced motion during real playback | 0/2 | 2/2 |
| Block the film script with scripting enabled, then check the fallback and the link | 0/2 | 2/2 |
| Deny copying or remove the clipboard API, then compare the selected message to the draft | 0/4 | 4/4 |
| Preserve an unrelated synthetic bookmark cache through activation | 0/1 | 1/1 |
| Disconnect the origin, revisit contact in both languages and the brief, with and without a query | 3/6 | 6/6 |
| Controls for startup timeout, real playback, language switch and browser Back, worker control, old-cache retirement and a missing URL | 11/11 | 11/11 |

The schedule matrix uses controlled play promises in a real Chrome document. Each row checks the page after every completion and the name and focus of the control at rest. These counts are coverage of deliberately chosen schedules. They do not estimate failure frequency for visitors. The CSS fallback check inspects the computed background and hit-tests the main action. A restored English or Arabic contact form is checked against its composed email body. No real clipboard data or outgoing message was used.

**Two findings for the freeze decision.** The header on all ten Arabic documents sends “ما نبنيه (EN)” to the English brief. Its Arabic link lands on the Arabic home. The language switch is labelled, but someone trying to read a product overview in Arabic loses their place. In the ADII row of the iPhone Simulator capture, the 1,920-pixel source occupies 344 points on a 440-point display. The [phone framing comparison](visitor-interruptions-2026-12-02.html#phone-reading) puts the existing frame and its sign-off detail in the same space using the original recorded pixels. It is a design study outside the served artifact.

**Checks on the built artifact.** Reading ink passed across 6,080 samples in 24 Chrome profiles with a minimum of 4.99:1. Settle passed, and both observations were recorded. Arrival passed all 391 rows. Both looked flat and its separate four rotation cases passed. The iPhone 16 Pro Max Simulator passed 44 WebKit rows. A separate inspection of Chrome’s accessibility tree found the manual-copy field absent before use, named, focused and read-only with the full test answer after use, and absent again after an edit, in each language. No physical phone or screen reader was used.

**Returning visitors.** The existing optional upgrade test twice reported one failure with the recent working build as its starting point. It required the historical worker’s cached page on first load even though a network-first worker had already delivered the complete new page. The probe now accepts an explicit previous-worker policy and still checks one exact expected build on every load. Starting from `7F0A3BAA56CAF1CA`, the visitor saw `3C9F37D479E83C01` on first load, and the complete run passed 34/34 with Simulator WebKit included. Starting from the historical cache-first build `37DF4B7A5EBD6205`, reconstructed from the deploy allowlist at commit `2fd83ab`, first load still showed that older build. After the film ended the visitor saw the candidate, and after the following simulated publish the next build appeared on first load. The historical run passed 26/26 in Chrome.

After recording the observations, `./verify.sh` passed. The checked artifact manifest matches the working `dist.sha256` byte for byte. The validator reports VALID structure and projection. The live-origin receipt is for the earlier release, so this candidate is NOT_CERTIFIED.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_3C9F37D479E83C01`), 87 of 87 served paths matching the artifact.

## 5bc. What CytherAI builds, in Arabic; ADII's sign-off on a phone — 2026-12-03

Build `D51E73F027D28BE6` (`#reading_ink_D51E73F027D28BE6`, `#film_settle_D51E73F027D28BE6`). It follows the live
`3C9F37D479E83C01`, certified at `3db3796`, merged at `e109cab`.

Two reviews, pasted by the owner on 2026-12-02 and 2026-12-03 with no words of their own. The first accepted §5ba's calls and put
an Arabic product overview next. The second, the report on §5bb, kept that decision open and proposed one visual change, a crop
of ADII's picture on a phone. Asked, the owner chose the crop on 2026-12-03 (*Crop on phones*).

**1. What CytherAI builds, in Arabic.** All ten Arabic headers sent «ما نبنيه (EN)» to the English brief, whose language switch led
to the Arabic front door: an Arabic reader had to leave the language to learn what CytherAI builds, or piece it together room by
room. `ar/brief.html` is the brief in Arabic, as an overview. Every Arabic header's «ما نبنيه», every Arabic footer's «الموجز» and
the Arabic About page's «ما تبنيه CytherAI ←» now lead there, and the English brief's language switch comes there; no other Arabic
page links the English brief.
- Its contents are the English brief's groups: «أنظمة CytherAI» (CytherCAD, SijilOS, حِداء), «أعمال المؤسس المنشورة» (MenuMind,
  متتاليات باركر), «مشاريع الفرق» (ADII, AWC-OS). Then access, and «الموجز الكامل بالإنجليزية ←» to the full brief.
- CytherCAD, HIDĀ, ADII and AWC-OS each say what they do, their status and their route in the Arabic front door's own words.
  `tools/test-site.py` holds the two equal.
- SijilOS, which has no room, has its own entry, with its status as the English brief states it: no certification, deployment or
  pilot claimed.
- Drafted from the English brief for the owner to refine: the page's opening, SijilOS, MenuMind, the Barker papers (one sentence;
  their mathematics is left to the English brief and the repository) and access.
- The overview is 4,116 px long at 390 by 844 and 3,823 px at 1366 by 820. The worker keeps it for offline reading, as it keeps the
  English brief.

**2. ADII's sign-off on a phone.** At phone size ADII's plate set the whole 1,920-pixel recording in about 350 CSS px, so *The AI
that proposes a fix can't approve it.* stood about 4 px tall. At 620 px and under the plate now shows the recording's Sign-off panel
at 3.1 times, from the same frame's own pixels: source x 294 to 914, y 491 to 724, at 0.57 CSS px a source pixel, so the sentence
stands about 15 px tall, with the investigator who proposed the change under it. Wider windows keep the whole frame, at 0.30. The
picture still opens ADII's room, where the whole frame stands. This revises the plate rule of 2026-12-01, under which each plate
shows its room's frame, for ADII on a phone only.

**Found while checking.** In the overview's opening paragraph «AWC-OS» broke at its hyphen across two lines on a phone. The
overview's Latin names now stay whole, and `tools/probe-arrival.py` (`contents`) checks it. The same sweep over every Arabic page
found older breaks, not fixed here: `gpt-6-sol` and `AGPL-3.0` on Arabic ADII, `fsl-cli` and `AL-BASEERA` on Arabic AWC-OS, and
`mailto:` on the Arabic privacy page, there at 1366 px as well.

**What it costs.** On a lean link a visitor who scrolls to the foot of the front door transfers 755,637 bytes in English and 725,546
in Arabic, against 755,511 and 725,194 on the live build. On Both looked flat, with the instrument's plates, it is 794,991 and
785,906, against 795,313 and 785,554. Every difference is under 400 bytes, and both builds were measured here with the same probes.
The probes' bound is 1,000,000.

**Checked.** `./verify.sh` passes (60 site laws). In Chrome:
- `tools/probe-ink.py`: 5,834 element samples over 24 profiles, worst 4.99:1, the paper's label, as on the live build. There are 246
  fewer samples than the live build's 6,080. Profile by profile, against §5ba's run, which also totalled 6,080: the Arabic header's
  «(EN)» was its own element in each of a profile's sample windows (17 to 24 fewer in each Arabic profile), and ADII's shorter row on
  a phone brings 2 or 3 more into the English phone profiles.
- `tools/probe-arrival.py`: 428 rows pass. ADII's plate is read on both front doors (`plates`). The overview's contents land on their
  sections, stand one group to a line and keep their names whole, and its last link opens the English brief (`contents`).
- `tools/probe-settle.py`, `tools/probe-flat.py`, `tools/probe-return.py` (31 rows) and `tools/probe-interruptions.py` (124 of 124)
  pass. The 24 pages log no console error on a laptop or a phone (48 loads).

In the iOS Simulator's WebKit, which is not a phone, `tools/probe-ios.py` passes (44 rows), and its screenshots were looked at: ADII's
sign-off readable in both languages, the Arabic header's «ما نبنيه» without «(EN)», nothing under the status bar.

Each new check was seen to fail first, on `3C9F37D479E83C01`: the overview's and the crop's laws, the restated header, footer and
language-pair laws, and the probe's `plates` and `contents` rows. The whole-name row failed first on this pass's own first build. One probe step was restated, not loosened: `nav` held an Arabic
«ما نبنيه» to the English brief, and failed 36 rows on this build until it named the overview.

Not observed: a real phone, an Arabic reader new to the site, Safari on a Mac. Not run, its subject unchanged: `tools/probe-turn.py`.
The ink's and the settle's observations are recorded; nothing is committed or published, and the origin's observation follows the
publish.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_D51E73F027D28BE6`), 88 of 88 served paths matching the artifact.

## 5bd. Products first — 2026-12-03

Build `6BE9B384F72EEAFB`. The owner supplied the updated SijilOS deployment history. The English and Arabic homepages now lead with CytherCAD, SijilOS and HIDĀ, followed by the ADII and AWC-OS team projects. SijilOS links directly to the product section in each language. The About pages introduce it through its use in Saudi restaurants and coffee shops.

Both briefs describe the Arabic-first offline iPad POS, nearly two years of operation across multiple venues, payments, cash reconciliation, kitchen operations, resilient printing, Phase 1 QR generation and 292 automated tests. The merchant operating record has its own “In development” heading. Historical replay, anomaly detection and invoice hash chaining belong to that work. This supersedes the SijilOS deployment wording in §5ad.

The front doors drop the repeated deployment statements. The film has its title, and the invitation asks what the visitor is building. The English brief puts the geometry test, HIDĀ benchmark setup and MenuMind test results in native disclosures. Product room URLs and section addresses remain usable. The Arabic and English SijilOS routes were followed in Chrome at 390 and 1366 pixels. The English geometry-test disclosure was opened with the keyboard at both widths.

On the final candidate, `./verify.sh` passed. The Chrome arrival probe passed all 432 rows, settle passed, and the reading check covered 6,090 samples across 24 profiles with a minimum contrast of 4.99:1. The ink and settle observations are recorded. The workspace distribution matches the tested artifact byte for byte. This candidate is local and unpublished.

## 5be. STILL on the front door; Both looked flat retired; no status sentences — 2026-12-03

Build `62C70E34A866DBB4` (`#reading_ink_62C70E34A866DBB4`, `#film_settle_62C70E34A866DBB4`). It follows the live `D51E73F027D28BE6` and carries §5bd's candidate, `6BE9B384F72EEAFB`, which was never
published, with the owner's answers to its review.

**1. The review of 6BE9.** A pasted report from another session put SijilOS on both front doors, *Saudi restaurants and coffee
shops have used SijilOS for nearly two years*, with 292 automated tests in the briefs. The records on the owner's Mac did not show
that: the SijilOS code there was first created on 2026-02-26, its audit tracker of 2026-03-02 is *before pilot deployment*, the bank
decks of April 2026 propose a 90-day pilot, and the code holds 132 tests. Asked which is right, the owner answered on 2026-12-03:
*True: earlier version ran*. The sentence stands on that answer. No count of tests is printed: 292 had no source named, and §5bd's
figure is withdrawn. Asked whether the status sentences were meant to come off everywhere (the front doors' rows, each room, the
brief, the About pages, ADII's README paragraph, MenuMind's *not medical allergy safety*, the Barker papers' *neither closes the
conjecture*), the owner answered: *didn't we agreed to stopbtreating the website as it has to pass a research audit rather than
competing with the best tech ai companies websites.* They stay off. AWC-OS's link-preview descriptions, which still ended on *No
deployment is claimed* («لا ندّعي أنه قيد التشغيل»), now end on what it is. Every printed fact still traces to its source.

**2. Both looked flat, retired.** The owner, the same day: *remove the both looked flat because it was made with an earlier
identity*. `/flat/` and `/ar/flat.html`, with their sequence, stills, plates, script, stylesheet, two cards and five tools, are whole
in `backup/both-looked-flat-v1/` as `c3cbb72` served them; with Nightfall's six files, each of the 35 paths that left the tree is
there byte for byte. The front doors' invitation ends on its ways to talk. No page connects anywhere (`connect-src 'none'` on every
page). The sitemap, the worker's precache and `generate-integrity.sh` no longer name it, and `tools/render-og-film.py` renders the
Arabic card alone. Its six laws left `tools/test-site.py` (they stand at `c3cbb72`), and its four receipts in
`docs/asset-promotion-log.md` are marked retired, their outputs at the backup's paths. Both addresses answer 404.

**3. HIDĀ's 60-second film, held.** The HIDĀ film kit's session asked for its final 60 s master to replace the launch film in both
rooms. It was applied, then that session asked to hold it: the release folder will change once more, after the owner's shoot is
edited in. Both rooms are back to the published 47.7 s film. What stays is a law: each room's caption states its film's own length,
read from the file (`mvhd`), *48 seconds* and «48 ثانية», so a new film cannot stand beside the old length (`tools/test-site.py`).

**4. STILL replaces Nightfall.** The owner's film of the mark, *Still · A short film* (`~/Desktop/cyther-studies/cytherai/still/`,
outside the repository), third pass: 46 s, 4:5, with sound. Its figures were computed again and hold: of the 6,435 arrangements of
eight balls, 4,755 swing and 1,680 come to rest, all on 4 2 1 0 1 0 0 0, the one arrangement that describes itself. One thing did
not: under the first instrument a drone rose to −44 dB in its band, where the study's README says *nothing else is added* and its
post says every sound is the rule, run. It was taken out of `sound.py` and the sound made again, onto the same video stream (its MD5
unchanged); the band now reads −65 dB. The cut with the drone is the study's `deliver/previous/`.

Compared with Nightfall at the owner's request, STILL was the better film and was first judged not to fit the opening: 46 s against
15, sound a browser will not start, one 4:5 shape, 27.5 MB, a light film in an opening designed on night. The owner's answer was a
parable of a man who knows every station on the dial and never turns it. Four of those five were the site's own rules, and were
remade for STILL:
- The opening is on paper. The statement stands beside the film in a window on its side; upright, or where a window is too short
  for both, the film stands under it. Nothing is read over the film.
- The film is one web encode, 7.0 MB (x264 `slow`, film tuning, CRF 28; SSIM 0.9995 against the delivery). It plays once,
  muted, and *Turn sound on* («شغّل الصوت») is the only thing that changes that. *Stop the film* and Replay stand beside it, under the
  film with its title. Its first frame waits for it, its last stands where it will not play, and the lean path stays under 1 MB.
- Everything under the film is on the same paper: the principle, the systems and the invitation, which stands beside the film's
  instrument at rest (its cover frame), the one arrangement that finds rest. Receipt IMG-034.
- Nightfall is whole in `backup/nightfall-v1/`, its two masters and four frames with the front doors, stylesheet and script that
  showed them.

The laws followed the page: every film the front door names ships, and only those; one set of inks, the rooms'; the page opens
beside the film and closes beside its rest; the sound is the visitor's to turn on (the video is `muted` in the markup, one handler
changes it, and the file has a sound track); a solid button is the rooms'. The probes followed: `sound` in `tools/probe-arrival.py`,
the film's own times in `tools/probe-ink.py`, `tools/probe-settle.py` and `tools/probe-ios.py`, and in
`tools/probe-interruptions.py` a play pressed again before a stopped frame decodes, where a turned phone changed Nightfall's master.

The first probes on the new opening (build `F19B8D6478231FB2`) found three things, each corrected before the final build:
- On a phone, at the principle's address, the film's title stood cut above the floating bar. STILL's row takes two lines in
  English there (its title over its controls), and the stop that had kept Nightfall's one-line row wholly behind the glass left
  the title's top 7 px above it. The phone now has the wide window's arrangement: 24 px of the stage's paper under the row, the
  principle stopping 24 px down with the film and its row off the window, and its label at 96 px, clear of either bar.
- `tools/probe-ink.py` stopped on the film's text alternative: under Nightfall its box stood 1 px above the window and was left
  out by that alone. An element clipped to nothing is now left out wherever it stands (`tools/test-probes.py`).
- The new case in `tools/probe-interruptions.py` pressed play and stop on a page that opens still there (reduced motion), and so
  tested a stop. It now presses play, stop and play again, as Nightfall's did, and fails on a copy without the page's guard.

`tools/probe-return.py` held ADII's address to its heading standing under 120 px below the bar; since 6BE9 put HIDĀ before it,
ADII's row has a top border, and its heading stood at 194.3 px against 194. The row now holds the section where the page's own scroll
padding puts it (84.3 px against 84), which is what landing on it means; `tools/probe-arrival.py` holds the landing's geometry.

On the final build `./verify.sh` passed. Reading ink passed, 5,070 element samples over 24 profiles, the worst 4.99:1 (the film's
title and the principle's label, in their dim ink on the paper); the settle passed; arrival passed 416 rows, `sound` among them
(muted at first, the press turning the sound on with the film playing on, a second press off, in both languages on a laptop and a
phone); interruptions 124 of 124; a returning visitor from the live `D51E73F027D28BE6`, 33 rows; the iOS Simulator's WebKit, 40
rows, its screenshots looked at (on its tall iPhone the film's title and controls first stand under Safari's toolbar and come up
with the first scroll). The lean path is 764,925 bytes in English and 725,786 in Arabic, against 755,637 and 725,546 on the live
build. The film is 7,029,860 bytes. The ink and settle observations are recorded; the candidate is local and unpublished.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_62C70E34A866DBB4`), 64 of 64 served paths matching the artifact.

## 5bf. HIDĀ's 60-second film — 2026-12-04

Build `0846617CE7689A82` (`#reading_ink_0846617CE7689A82`, `#film_settle_0846617CE7689A82`). It follows the live
`62C70E34A866DBB4` and changes HIDĀ's film, its poster and the rooms' words for them, nothing else.

The film kit's session (`~/Desktop/project/HIDAA-film-kit`, outside the repository) delivered its final master once the owner's
shoot was edited in, in `out/release/site/`, checked here against `out/release/SHA256SUMS` (all OK). `hidaa/media/hidaa-film.mp4`
is the kit's `out/hidaa_receipt.final.mp4` at 720 × 900, H.264 at 30 frames a second and AAC, the index first, 60.000 s,
4,532,805 bytes (sha256 `e264e27ddcc0…`). `poster.jpg` is its first frame, the printed sheet *HIDĀ Bench Notes* (720 × 900,
94,363 bytes, `60e8dfef5ff4…`), which is also the picture in HIDĀ's row on both front doors. The 47.7 s launch cut and its poster,
as published from `40ef626`, are whole in `backup/hidaa-launch-film-v1/`; §5av keeps its record of 30 November as written.

The captions (*The film · 60 seconds · two synthesized voices, the caller’s and HIDĀ’s*; «الفيلم · 60 ثانية · صوتان مولَّدان
آليًا: المتصل وحِداء») and the film as text, eight scenes in each room where there were seven, are the kit's `FILM_AS_TEXT.md`
verbatim (sha256 `263a06c26e5a…`; its first delivery left out the sheet's second foot line, *Public Arabic test sets · published
rates*, and the kit's session added it). Every figure in them was checked: those the rooms already printed (5.30, 8.71, 25.72,
27.15, 45.63, 50.20, 0.51 SAR, US$0.08, 22 and 38) against the rooms, and the new ones against the kit's `FACTS.md` and
`out/release/PUBLIC_EVIDENCE.md`: the on-screen confirmation above the simulated bank's voice limit of 1,000 SAR; *18 only with
HIDĀ, 2 only without it* (20 both ways, 11 neither); each provider's default data storage, *Saudi Arabia* and *US by default*
(its terms read 3 December 2026); one take of the running product, 1 December 2026, in real time with nothing cut, beside a press
that is a rendered reconstruction, as the text says. The kit's `docs/` is unpublished and was not read for this.

The caption law (`tools/test-site.py`) holds each caption to the file's own length, 60 seconds; it failed on the new film under
the old caption before the text was applied. `./verify.sh` passes. On the build: reading ink, 5,070 samples over 24 profiles,
worst 4.99:1; the settle, PASS; arrival, 416 of 416; interruptions, 124 of 124; a returning visitor from `62C70E34A866DBB4`, 33 of
33; the iOS Simulator's WebKit, 40 of 40, its screenshots looked at (both front doors' HIDĀ row shows the sheet). The lean path is
718,561 bytes in English and 679,422 in Arabic, 46,364 less than on the live build: the poster's difference.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_0846617CE7689A82`), 64 of 64 served paths matching the artifact.

## 5bg. STILL's scene behind the statement; HIDĀ's room in five parts; an engineering pass — 2026-12-06

Build `363DAC68B321831F` (`#reading_ink_363DAC68B321831F`, `#film_settle_363DAC68B321831F`). It follows the live
`0846617CE7689A82`. One release with three parts, the owner's choice on 6 December (*One release with both*).

**The scene.** On a design review the owner approved on 5 December, the front doors open on STILL's second instrument behind the
statement, on the page's own paper: 11 s, silent, four compositions (English and Arabic, a window on its side and upright),
`film/scene-*`, each with its first frame and its last. On a phone the lens is shifted so that all eight balls stay in view (the
owner, 5 December: *Reframe both*). The control says *Stop scene*, *Play scene* or *Replay*; *Watch Still · 46 s* leads to STILL
whole, with its sound, in a room of its own (`pages/still.html`, `ar/still.html`). The scene's last frame is the reduced-motion
opening and stands beside the principle. The mark's frame it replaces is `backup/still-reel-v1/`. The media record is IMG-035
(`docs/asset-promotion-log.md`). The paper under the scene is the page's: drawn in RGB, the stills encoded by `cjpeg`, the films
tagged sRGB (`tools/test-site.py` holds the tag). Measured in Chrome 158 and the iOS Simulator's WebKit: the eight stills 0.0
levels from the page, the four films 1.0.

**HIDĀ's room.** The page as HIDĀ's own session delivered it on 6 December, at the owner's direction of that day
(`~/Desktop/project/HIDAA-film-kit/out/site-measured/`): a product title and description, and five parts (what was measured,
computational independence, competitive performance, independent execution authority with the gate under 86,989 operations,
original research). Its figures and its Arabic are that session's and the owner's and were not re-checked here (the owner,
6 December: engineering before wording). Two rules were added on the site's probes: a figure's link to its evidence is
underlined (`lines`: nothing told those links from the captions beside them), and an Arabic figure is not letter-spaced
(`arabic`: «0 ريال»).

**The engineering pass.** Each defect was found by a measurement and has a check that failed before its fix:

- A page opened in a tab that is not showing never played the scene: Chrome starts no film without sound there, so the page
  stood still on *Play scene* before anyone had seen it. It now waits on its opening frame, fetches no film, and plays when
  first shown (`tools/probe-interruptions.py`).
- A phone turned between a stop and the next play played the composition made for the other way up (the same probe, both
  languages; it also holds a scene that cannot be fetched, and a turn during playback).
- On paper (a browser's print, its Save as PDF) the bar and *Skip to content* printed over the words on every sheet, a button's
  words were paper on white and a film was an empty frame. One `@media print` block in each stylesheet; `tools/probe-arrival.py`
  (`print`) holds all 24 pages.
- On a 320 px phone two of ADII's invariants ran 23 px out of their list. `tools/probe-widths.py` is new: every page at thirteen
  widths, 320 to 1920 px, every disclosure open (312 loads, no finding).
- `tools/test-site.py` now holds every link to a place on another page to an element of that page (397 links between the
  site's pages, none broken).
- `tools/probe-ink.py` told the page it was hidden from its first byte; such a page now loads no film, so the probe reports it
  hidden once the page's script has run.

`./verify.sh` passes. On the build: reading ink, 5,278 samples over 24 profiles, worst 4.99:1, and 4.95:1 with every scene frame
replaced by its darkest; the settle, PASS; arrival, 450 of 450 (largest paint 0.41 s on a desktop link, 3.7 s on slow 4G, in
both languages); interruptions, 131 of 131; a returning visitor from `0846617CE7689A82`, 33 of 33; the iOS Simulator's WebKit,
40 of 40, its screenshots looked at; widths, 24 pages, no finding. The lean path is 756,247 bytes in English and 717,810 in
Arabic; the worker's precache 888,377 bytes in 31 files.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_363DAC68B321831F`), 77 of 77 served paths matching the artifact.

## 5bh. One list under the opening — 2026-12-07

Build `FDEFFDF950B97EC3` (`#reading_ink_FDEFFDF950B97EC3`, `#film_settle_FDEFFDF950B97EC3`). It follows the live
`363DAC68B321831F`.

The owner, 7 December: *why the website feels like pages when u scrol down rather than being one connected one*. Measured on the
live build at 1440×900: the page 5.7 windows long; the opening and the principle each 0.88 of a window, one composition twice;
each system's row under a hairline, 156 px from the words before it; the invitation under another, in a box, 0.80 of a window.
Two mock-ups were shown, A (one sheet) and B (A with the principle pinned beside the systems); the owner chose A.

**What changed.** The principle is the list's title, the first system's heading in the window with it. No line stands between
the rows, which stand 88 px apart, their pictures a size down. The invitation stands on the scene's last frame, whole, on the
page's paper, where STILL's cover frame stood in a box. What this replaces is `backup/principle-screen-v1/`. In English the page
is 4.3 windows at 1440×900 and 5.4 at 390×844 (5.7 and 6.2 on the live build); the lean path is 624,554 bytes in English and
586,114 in Arabic (756,247 and 717,810).

**Found on the way**, each by a measurement, each with a check that failed before its fix:

- The Arabic figure «1 من 384» was cut by its plate in windows 901 to 1280 px wide. It is sized to fit in both languages, and
  `tools/probe-widths.py` now fails on words cut by a box that clips them (it had passed over everything inside one).
- At 568×320 the invitation's address stood on the instrument's shadow, 1.5:1. The frame is never cropped on the words' side,
  and that window is the ink probe's seventh.
- Back from CytherCAD's room, 30 px of the list's title stood cut above the bar. The title has a row's foot, and
  `tools/probe-arrival.py` (`layout`) holds the first row's address as it holds the others'; `edges` holds every row's top and
  the invitation's to no line.
- `tools/probe-return.py` subtracted the scroll margin the browser adds, unseen while that margin was 0.

**Open, and live today.** In English only, the opening statement reads 3.25:1 at 800×700 (its last letters over a ball) and
1.41:1 at 480×320: the scene is sized by the stage's height, so in a window squarer than its frame it runs under the words. No
committed window covered either. Not fixed here: the fix moves the instrument in the opening, which is the owner's to direct.
In the Simulator's screenshots a few landings show a dark status area in every battery, the live build's included, different
ones from run to run; `status` passes them, the area being of one colour. Not investigated.

`./verify.sh` passes. On the build: reading ink, 6,350 samples over 28 profiles, worst 4.99:1 (the invitation's heading and
address 7.92:1 or better); the settle, PASS; arrival, 450 of 450 (largest paint 0.43 s on a desktop link and 3.7 s on slow 4G in
English, 0.44 s and 3.8 s in Arabic); interruptions, 131 of 131; a returning visitor from `363DAC68B321831F`, 33 of 33; the iOS
Simulator's WebKit, 40 of 40, its screenshots looked at; widths, 24 pages, no finding. The worker's precache is 888,532 bytes in
31 files.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_FDEFFDF950B97EC3`), 76 of 76 served paths matching the artifact.

## 5bi. The opening clear of the scene in every window — 2026-12-07

Build `92BDAF0C74772B10` (`#reading_ink_92BDAF0C74772B10`, `#film_settle_92BDAF0C74772B10`). It follows the live
`FDEFFDF950B97EC3`.

The owner approved the fix §5bh left open: move the instrument clear of the statement in windows near square. Measured first on
the live build, every word's box over each composition's darkest pixel at any moment, 1,140 windows a language, 320 to 2560 px
wide and 256 to 1472 tall: 188 failing in English and 128 in Arabic, near square on either side of it and in small windows. At
glyph level, half of a 1440×900 laptop's screen, 720×800, reads *Talk to us* at 4.04:1 in English and 3.49:1 in Arabic.

**What changed**, in `css/film.css` alone. Wide, the scene is no taller than 56vw, nor so tall that its instrument comes within
330 px of the leading edge, and where that makes it short it is lifted until the paper under the instrument holds the controls.
Upright, its box is at most .82 of its height wide (.726 at most 480 px tall), and a short stage grows to hold the words over the
disc. At every window the probes measured before, 1440×900 to 320×844, and at the iPads upright, the scene's box is unchanged
to the pixel; at 320×568 and at 400% zoom (320×256) the stage is now taller than the window, the disc under the words.

**The guard.** `tools/probe-arrival.py` (`clear`) is that sweep, in both languages; it failed on the live build as above and
passes here. The ink probe reads two more windows, 800×700 and 720×800: worst 4.99:1 at both, the list's label on paper.

`./verify.sh` passes. On the build: reading ink, 8,176 samples over 36 profiles, worst 4.99:1; the settle, PASS; arrival,
452 of 452 (largest paint 0.43 s on a desktop link and 3.7 s on slow 4G in English, 0.44 s and 3.9 s in Arabic); interruptions,
131 of 131; a returning visitor from `FDEFFDF950B97EC3`, 33 of 33; the iOS Simulator's WebKit, 40 of 40, its screenshots looked
at; widths, 24 pages, no finding. The worker's precache is 889,890 bytes in 31 files.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_92BDAF0C74772B10`), 76 of 76 served paths matching the artifact.

## 5bj. HIDĀ's rooms on its release — 2026-12-19

Build `4181EFFB7267BFFF` (`#reading_ink_4181EFFB7267BFFF`, `#film_settle_4181EFFB7267BFFF`). It follows the live
`92BDAF0C74772B10`.

HIDĀ's session brought its launch materials to HIDĀ's release of 19 December 2026 (its commit `3d65571`) and handed the site
`artifacts/release-candidate-3d65571/materials/site_update.py` in that project: sixteen find-and-replace pairs on
`hidaa/index.html` and `ar/hidaa.html`, each anchor checked to occur once. The owner pointed this session at it. Gemma inside
HIDĀ is 40 of 51 against 22 standalone (+81.8%, was 38 and +72.7%), its run paying no transfer twice; the speech figures and the
six-model table stay November's and say so; the film as text says that on the release only the word drawn for the draft pays.
Its figures and Arabic are HIDĀ's session's, not re-checked here. No other page prints them.

Two changes beside the script's. Its Arabic said the nine scenarios neither way completed «في أيٍّ منهما», *in either*; it says
«لم تكتمل في أيٍّ منهما». `tools/test-site.py` held the † note's Arabic to «نسخة لاحقة»; the note now says «نسخ لاحقة», as
the English says *later builds*, and the law follows it.

`./verify.sh` passes. On the build: reading ink, 8,176 samples over 36 profiles, worst 4.99:1; the settle, PASS; arrival,
452 of 452 (largest paint 0.48 s on a desktop link and 4.0 s on slow 4G in English, 0.48 s and 4.2 s in Arabic); widths, 24
pages, no finding. The changed passages were looked at in both languages at 1280 and 390 px.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_4181EFFB7267BFFF`), 76 of 76 served paths matching the artifact.

## 5bk. Every colour counts joins the site — 2026-12-26

Build `2171BC9FE6373031` (`#reading_ink_2171BC9FE6373031`, `#film_settle_2171BC9FE6373031`). It follows the live
`4181EFFB7267BFFF`. Not committed and not published: the owner's.

*Every colour counts* was a study outside the repository (`~/Desktop/cyther-studies/every-colour-counts`, another session's
work, left there as it was). The owner pasted its report here on 2026-12-26; this session reviewed it (its figures true over
every colour by an independent count, three defects, and what joining the site would need), and the owner answered: *fix all of
them and i think it should be included to this repo rather than staying there*. It is served at `/every-colour-counts/` and
`/ar/every-colour-counts.html`, listed in the sitemap, and linked from no page yet: where it is entered from is the owner's to say.

What was wrong, and what was done:

- **The ring was not the mark.** The piece began each of the eight places where the mark centres it, so its ring stood 22.5°
  round. `ringPath` (`gl.js`) is `tools/render-mark.py`'s outline, and for 4 2 1 0 1 0 0 0 gives `icon.svg`'s path character
  for character; the shader's ring and the digits round it are centred the same way.
- **1,456 colours opened on a buried picture**, the mark's own among them: those that stand in one of the three hearts, where
  every stem of a plant ends. The camera stood among the stems (mean light 59 of 255 for #804028). The stems fall away while
  such a colour is met, and the camera stands back for its flower (100).
- **Short windows.** At 480 by 320 *Count again* lay under the search and the piece's name printed over #804028; at 800 by 700
  the hint ran under the search. Ten shapes of window, 320 by 568 to 1920 by 1080, now hold at every state, in both languages.
- **Sound unasked.** The story's first press turned sound on, under a button that said *Unmute*. Nothing sounds until *Turn
  sound on* or *Hear it* is pressed; turned off, the audio context stops.
- **A frame at every refresh, for ever.** A frame is asked for in one place (`kick`), by whatever changes the picture, and by
  nothing once it stands: no frame and no timer in three seconds at rest.
- **Not of the site.** It draws with `css/room.css` and its own sheet: the identity's paper (the picture's ground too; the
  study's was a neutral grey), the site's type (Host Grotesk dropped), the one header over the picture, square buttons in ink,
  the skip link, a print sheet, link previews, and the footer at the end of *How it works*, since the page does not scroll.
  Under the site's policy a style attribute written by a script is refused without a word: the piece's tiles and swatches are
  built as elements. Its figures are worked out from the rule (`FIG`), none typed. `window.piece` and a leftover
  `claude:search` tag are gone.
- **No Arabic.** `words.js` holds both languages; the Arabic page reads right to left, the camera's room mirrored with the
  words. Drafted here for the owner to refine.

New tools: `tools/test-colours.js` (jsc, in `./verify.sh`, six seconds: every figure counted again over all 16,777,216 colours
from the definition, the shader's shuffle and unrank, the ring against `icon.svg`, the two languages); `tools/probe-colours.py`
(a browser: story, mark, met, windows, still, quiet, touch, lost); `tools/render-colours-layout.py` (the study's generator; needs
numpy, so outside `./verify.sh`; it wrote `layout.js` again byte for byte).

`./verify.sh` passes. On the build: reading ink, 8,176 samples over 36 profiles, worst 4.99:1; the settle, PASS; arrival, 468
of 468; widths, 26 pages, no finding; `tools/probe-colours.py`, 159 of 159. With four of the fixes undone in a copy of the
artifact (the ring's offset, the frame loop, the sound, the hearts' camera) that probe failed on each: mark, still, quiet, met.
In the iOS 26.5 Simulator's WebKit (iPhone 16 Pro Max) both languages ran to the end: 38 to 51 frames a second while moving,
none at rest, no graphics error, no sound before the button.

Not observed: a real phone, desktop Safari, Firefox, a screen reader. `tools/probe-return.py` was not run: the worker's logic
did not change, and the piece's pages are the network's, with no copy for when it fails, as ADII's are.

The live origin: CY-ORIGIN-001 PASS (`#origin_closure_2171BC9FE6373031`), 84 of 84 served paths matching the artifact.

## 6. Launch gate

All six must hold before the origin is public. Items 3, 4 and 6 are owner
decisions, not engineering steps.

1. The owner's device checks (§5f) and the WebKit residual that still targets a shipped
   mechanism (W3, W4, W6, W7; W1, W2, W5 and W8 retired with what they observed) have been
   run in Safari and recorded. The Chrome pass closes everything else observable in a
   browser; what remains is genuinely engine-specific, not merely unobserved.
2. `./deploy.sh` succeeds and `find dist -type f` is exactly the allowlist;
   the §4 checks (`tools/probe-origin.py`) pass on the origin.
3. The origin sends the §1 headers (`curl -sI` verified), or, on GitHub Pages, exactly the
   limits accepted in §7 and nothing more: every page withholds the referrer, and HTTP
   redirects to HTTPS.
4. **Owner decision — the front-door claims.** Each states only what a shipped source
   states, with its condition beside it: ADII as team research, a paper and a complete
   reference implementation that runs locally, not deployed in production (`adii/`; until 2026-11-06 this item said *no published
   results*, false since 2026-10-02: §5ai), AWC-OS as a demonstration on an evaluation
   machine (`awc-os/`), CytherCAD as validated by CytherAI's own test, with no deployment claimed, its record stated as its own runs
   record it (`cythercad/`, `pages/brief.html`; corrected 2026-10-21, §5ad: nothing is
   compared with DeepCAD, whose figure, stated until then against an "external benchmark", was another test; the front doors printed
   no figure from that day and print its one figure and its date, projected, since 2026-12-01, §5ax), and HIDĀ as a local research
   application with a simulated bank, with no deployment claimed (`hidaa/`). (Restated 2026-12-01: the pre-freeze review found this
   item behind the pages.) The film's sentences
   are positioning beside the line *A conceptual visualization. It measures no product.*
   The owner confirms each source is current before launch. (The epoch-04 commitment left the front door with the drawing set;
   its record is §5c and `backup/drawing-set-v1/`.)
5. `./verify.sh` green at the release commit; the served homepage settles and stops (§5i)
   with zero external requests. (The trajectory engine's browser runner left this gate on
   2026-10-16 with the engine, retired to `backup/trajectory-engine/`: no page loads it.)
6. The `PROVISIONAL` values in `js/manifest.js` (the disclosure tuple and its counts)
   reviewed by the owner. None is printed on the front door; they drive the checksum and
   the derived icon (the social card is the film's frame since 2026-10-13). Shipping them knowingly is permitted — they are
   marked in source — but it must be a decision.

---

## 7. Publishing — GitHub Pages

The origin is GitHub Pages serving the `gh-pages` branch of `origin`, with `CNAME`
(`cytherai.com`) and `.nojekyll` shipped in the artifact — both are in `deploy.paths`, so
they are in the build identity and `deploy.sh` ships them. `./publish.sh` builds `dist/`
and force-pushes its contents as a single-commit `gh-pages`; it refuses a served file
with uncommitted changes, a HEAD not reachable from `master` (publishing is for admitted
states), and a failing `./verify.sh`. The branch is an artifact, not a record: the record
is this repository, and each publish commit names the build and the source commit.

**Disposition — headers.** Pages cannot send the §1 headers (`frame-ancestors`, `nosniff`,
`Referrer-Policy`, `Permissions-Policy`, HSTS is Pages' own) and sets
`Cache-Control: max-age=600` on every response, so the §2 `no-cache` for `sw.js` and
`index.html` is not achievable there. Recorded, not hidden: the per-page meta CSP stands
(minus `frame-ancestors`, which a meta cannot carry); the atomic-install worker means a
stale HTTP cache costs a returning reader at most ten minutes of the previous build and
never a half-installed one. CY-ORIGIN-001 (`ORIGIN_MATCHES` the certified artifact and
origin contract) therefore cannot PASS on Pages as the contract is written; it stays
NOT_EVALUATED until either the origin can send the headers or the contract records Pages'
limits as accepted. That decision is the owner's, and it is a release-disposition entry,
not an edit to the obligation.

**OWNER DECISION — accepted, 2026-10-04: the site stays on GitHub Pages, and Pages' limits are
accepted.** Recorded in `vaic/release-dispositions.v0.json` (subject `CY-ORIGIN-001`,
`ACCEPTED_LIMITATION`). What is accepted, and why each is acceptable here:

| Pages cannot | Accepted because |
|---|---|
| send `frame-ancestors` | the site has no authenticated or state-changing action to be tricked into; contact composes a `mailto:` |
| send `X-Content-Type-Options: nosniff` | every script is same-origin and pinned by SRI; there are no user uploads to reinterpret |
| send `Permissions-Policy` | nothing on the site requests camera, microphone or location |
| send `Strict-Transport-Security` for a custom domain | it serves a valid certificate (Let's Encrypt, renewed by Pages); HTTP must redirect to HTTPS instead — not accepted as absent |
| serve `no-cache` for `index.html` and `sw.js` (it sends `max-age=600`) | browsers fetch a worker's script past the HTTP cache, and the worker fetches every page past it (§5aj); a visitor with no worker yet sees at most ten minutes of the previous build. A page loaded part way through a publish can be mixed, and fail, for that load; nothing of it is kept. Until 2026-11-06 this row said *at most ten minutes, never a mixed one*, which was false on both counts |
| serve `.js` as `text/javascript` (it sends `application/javascript`) | both are JavaScript MIME types every browser executes, module scripts included |

`Referrer-Policy` is not accepted as absent: every page withholds the referrer itself, pinned
by `tools/test-site.py`. The §1 contract is unchanged for any origin that can send headers;
moving to one (a `_headers` file on Cloudflare Pages or Netlify, or a proxy in front of Pages)
needs no new decision.

**Observed against the amended contract, 2026-10-04 (build `D215BA534299A451`;
`vaic/evidence/current-browser-observations.v0.json#origin_closure_D215BA534299A451`).** All 39
served files are byte-identical to the tested artifact; the hidden paths and a miss return 404
with the styled body; the manifest is `application/manifest+json`; the worker's cache is this
build's; headless Chrome on desktop and phone runs it with zero external requests, no console
error, and no frame requested once settled. **One defect: HTTP is not redirected** —
`http://cytherai.com/` serves the page with `200`. That is the *Enforce HTTPS* setting
(repository Settings → Pages), the owner's to switch on; until it is on, the observation is a
recorded FAIL (`OPEN_DEFECT` in the register) and CY-ORIGIN-001 stays NOT_EVALUATED. Once it
is on, re-run §4: `curl -sI http://cytherai.com/` must answer `301` to `https://`.

**Resolved, 2026-10-05 (build `5627D34CD6B86545`; `#origin_closure_5627D34CD6B86545`).** The owner
switched on *Enforce HTTPS*. The origin was observed again against the amended contract, over
every served path: all 41 answer `301` from `http://` to the same `https://` path and serve bytes
identical to the artifact; the hidden paths (including `prototype/exception/`) and a miss return
`404` with the styled body; the worker's cache is this build's; all ten pages withhold the
referrer; the certificate is valid to 2026-12-14; `www` in either scheme lands on
`https://cytherai.com/`. CY-ORIGIN-001 now carries a PASS receipt (ORIGIN_HARNESS, exhaustive over
the declared closure, the harness outside the recorded verification set). The release stays
NOT_CERTIFIED for one reason only: CY-TEMP-002, the human-reviewed reading of the three
transitions (§5e), has not been run.

**Rollback.** `./publish.sh` keeps the artifact it replaces: before it force-pushes, it fetches the live `gh-pages`
and keeps it as the local branch `rollback/<the build it serves>` (from 2026-10-18; until then this section named
`rollback/9236E6A692F915D4`, the drawing set's build of 2026-09-17, two front doors before the film, and kept no newer artifact).
Since 2026-11-24 the kept artifact is pushed to origin under the same name, so a second checkout can restore it, and every push
of `gh-pages` is leased to the commit the run fetched: a publish in between stops the later one (§5ar). To restore a kept build:
`./publish.sh --restore <build>` (`git ls-remote origin 'refs/heads/rollback/*'` lists what origin keeps), then
`tools/probe-origin.py` against a build of that commit. Re-running `./publish.sh` from an older release commit is refused: the history guard fails there, because
receipts admitted since are absent at that commit.

**A fresh clone.** The admission lineage is the local `master` (`CANONICAL_REF`), which tracks `origin/main`; a
fresh clone has `main` and no `master`, and `./verify.sh` fails until it exists: `git branch master origin/main`.
`./publish.sh` refuses any uncommitted change to a tracked file, so the `./verify.sh` it runs judges the
verifiers and the corpus of the commit it names.

## Next work — external certification and owner attestation

Construction is finished; nothing below is a repository change.

1. Run W1–W8 in Safari/WebKit as a **differential** against the Chrome record —
   record divergence only.
2. Deploy the exact candidate bytes to the intended origin.
3. Verify headers, HSTS, MIME behaviour and 404 handling there (§1–§4).
4. Confirm every front-door claim against its current source (gate item 4).
5. Sign off every `PROVISIONAL` manifest value at exactly its declared
   evidentiary status.
6. Re-run the complete release battery **only if candidate bytes change**.
7. Tag the exact certified commit.

### HIDĀ working-copy update · four-platform comparison (30 November 2026)

Both rooms lead with the published service terms and recognizer figures from the film kit. IFM figures for full-precision Cohere and Voho’s downloadable recognizer are identified at the table. The local simulated transaction suite follows separately. The 720 × 900 film and poster open on the four-platform terms card. The film remains 47.67 seconds. This entry records local integration.
