"""Every page at thirteen widths, 320 to 1920 px: is anything wider than its window or its box?
Run: .venv/bin/python tools/probe-widths.py dist <out-dir> [path-substring ...]   (no obligation; after any change to a page or a stylesheet)

For each page and width, every disclosure open: (1) the document is no wider than the window; (2) nothing that shows words or a
picture is cut by the window's side, unless what holds it scrolls sideways by design; (3) no block's words are wider than the block
(until 2026-12-06 two of ADII's invariants, identifiers of some forty letters, ran 23 px out of their list on a 320 px phone);
(4) no words are cut by a box that clips what leaves it (until 2026-12-07 the Arabic front door's figure, sized by the window and not
by its plate, took two lines in a plate grown narrower and lost the second); (5) every link into the page has its target. Motion is
reduced, so a film stands on its last frame."""
import importlib.util, json, sys, tempfile, threading
from functools import partial
from pathlib import Path

spec = importlib.util.spec_from_file_location("settle", Path(__file__).with_name("probe-settle.py"))
browser = importlib.util.module_from_spec(spec); spec.loader.exec_module(browser)
dist, out, only = Path(sys.argv[1]).resolve(), Path(sys.argv[2]), sys.argv[3:]
WIDTHS = (320, 360, 390, 430, 600, 760, 761, 1024, 1100, 1101, 1280, 1440, 1920)
pages = sorted("/" + str(p.relative_to(dist)) for p in dist.rglob("*.html"))
pages = [p for p in pages if not only or any(s in p for s in only)]
LOOK = r"""(W => { const bad = [], seen = new Set();
  const say = (kind, e, extra) => { const r = e.getBoundingClientRect(); const key = kind + e.tagName + (e.id || e.className) + Math.round(r.left) + Math.round(r.top);
    if (seen.has(key)) return; seen.add(key);
    bad.push({kind, el: e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (typeof e.className === 'string' && e.className ? '.' + e.className.trim().split(/\s+/).join('.') : ''),
              text: (e.textContent || e.alt || '').trim().replace(/\s+/g, ' ').slice(0, 48), left: Math.round(r.left), right: Math.round(r.right), ...extra}) };
  const de = document.documentElement;
  for (const d of document.querySelectorAll('details')) d.open = true;                              // what a press would show is measured too
  if (de.scrollWidth > W + 1) bad.push({kind: 'page wider than window', el: 'html', text: '', left: 0, right: de.scrollWidth});
  const scrolls = e => { for (let a = e.parentElement; a; a = a.parentElement) { const s = getComputedStyle(a);
      if ((s.overflowX === 'auto' || s.overflowX === 'scroll' || s.overflowX === 'hidden' || s.overflowX === 'clip') && a !== document.body && a !== de) return true } return false };
  for (const e of document.querySelectorAll('body *')) {
    const s = getComputedStyle(e); if (s.display === 'none' || s.visibility === 'hidden' || s.opacity === '0') continue;
    const r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue;
    const own = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) || /^(IMG|VIDEO|SVG|BUTTON|INPUT|TEXTAREA)$/i.test(e.tagName);
    if (!own) continue;
    if (e.closest('.sr, .skip') || s.clip !== 'auto' && s.position === 'absolute') continue;       // off the window by design
    if (e.tagName === 'VIDEO' && e.id === 'film') continue;                                         // the scene is a background, cut by its stage
    if ((r.right > W + 1 && r.left < W || r.left < -1 && r.right > 0) && !scrolls(e)) say('cut by the window', e, {});
    for (let a = e.parentElement; a && a !== document.body && e.tagName !== 'VIDEO' && e.tagName !== 'IMG'; a = a.parentElement) {   // the words, by the nearest box that hides what leaves it
      if (!/hidden|clip/.test(getComputedStyle(a).overflowX + getComputedStyle(a).overflowY)) continue;
      const g = document.createRange(); g.selectNodeContents(e); const t = g.getBoundingClientRect(), b = a.getBoundingClientRect();
      if (t.width && (t.left < b.left - 1 || t.right > b.right + 1 || t.top < b.top - 1 || t.bottom > b.bottom + 1)) say('words cut by the box that clips them', e, {box: [Math.round(b.width), Math.round(b.height)], words: [Math.round(t.width), Math.round(t.height)]});
      break; }
    if (s.display !== 'inline' && s.overflowX === 'visible' && !scrolls(e)) {                     // the words themselves, not a hit area round them
      const g = document.createRange(); g.selectNodeContents(e); const t = g.getBoundingClientRect();
      if (t.width && (t.right > r.right + 1 || t.left < r.left - 1)) say('text wider than its box', e, {box: Math.round(r.width), needs: Math.round(t.width)});
      if (t.width && (t.right > W + 1 && t.left < W || t.left < -1 && t.right > 0)) say('text cut by the window', e, {textRight: Math.round(t.right)});
    }
  }
  for (const a of document.querySelectorAll('a[href^="#"]')) { const id = decodeURIComponent(a.getAttribute('href').slice(1));
    if (id && !document.getElementById(id)) say('link to nothing', a, {target: id}) }
  return bad })(%d)"""
server = browser.ThreadingHTTPServer(("127.0.0.1", 0), partial(browser.Files, directory=str(dist)))
threading.Thread(target=server.serve_forever, daemon=True).start()
origin = f"http://127.0.0.1:{server.server_port}"; found, loads = [], 0
with tempfile.TemporaryDirectory() as profile:
    proc, _, ws = browser.chrome(profile)
    try:
        tab = browser.Tab(ws)
        for page in pages:
            for w in WIDTHS:
                mobile = w <= 760
                tab.emulate(w, 844 if mobile else 900, 2 if mobile else 1, mobile, True); tab.load(origin + page + f"?w{w}")
                browser.until(tab, "document.readyState === 'complete' && document.fonts.status === 'loaded'", 10)
                loads += 1
                for b in tab.js(LOOK % w): found.append({"page": page, "width": w, **b})
    finally:
        proc.terminate(); proc.wait(); server.shutdown()
out.mkdir(parents=True, exist_ok=True)
(out / "widths.json").write_text(json.dumps(found, ensure_ascii=False, indent=1), encoding="utf-8")
groups = {}
for f in found: groups.setdefault((f["page"], f["kind"], f["el"], f["text"]), []).append(f["width"])
for (page, kind, el, text), ws_ in sorted(groups.items()): print(f"{page} · {kind} · {el} · “{text}” · at {ws_}")
print(f"{'FAIL' if found else 'PASS'}: {len(pages)} pages at {len(WIDTHS)} widths, {loads} loads, {len(groups)} findings")
sys.exit(1 if found else 0)
