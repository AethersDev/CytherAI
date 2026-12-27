"""Every colour counts, in a browser: the piece as a visitor meets it, held to the site's laws and to its own words.
Run: .venv/bin/python tools/probe-colours.py dist <out-dir>   (no obligation; after any change to every-colour-counts/, to its Arabic
page, to css/room.css or to the header). It drives the page as a visitor does, by its buttons, with a pointer, a finger and the window's
size, and reads the picture from screenshots: the page publishes nothing for a probe to hold.

quiet    in each language the page asks nothing of another origin, logs no error (a refused policy is one), and makes no sound it was
         not asked for: no audio context exists until the sound button is pressed (until 2026-12-26 the story's first press made one)
story    by its buttons, to the mark: the figures it shows on the way, in order (the largest flower, the flowers, what is left after
         each count, the two ends, the mark's colour)
mark     the ring the grains settle into is the mark: where each of the eight places stands and how thick it is, read from the picture
         in sectors of 30 degrees about the middle of each place (until 2026-12-26 a place began where it should be centred, and the
         ring stood 22.5 degrees round); each digit beside the middle of its place; and the ring on #804028's card is icon.svg's path
met      the colours in the three hearts (the mark's own, and the two that swap), white and a blue: the card names the colour, its
         grain is circled where a pointer reaches the picture, and the picture is light enough to be the flower and not the stems
         (until 2026-12-26 the camera stood among the stems that end on a heart: the mark's colour opened on a picture near black, the
         other two on one filled with stems)
windows  at each state of the piece and ten shapes of window, 320 by 568 to 1920 by 1080: no control cut by the window or covered, no
         panel over another or under the header, no line of the story cut (until 2026-12-26 Count again lay under the search at 480 by 320)
still    when nothing is changing, nothing runs: no frame and no timer in three seconds once the story has come to the mark, among the
         flowers, and, with motion not reduced, once the garden has stopped turning (until 2026-12-26 a frame was asked for at every refresh)
touch    on a phone, a finger on a grain opens its card
lost     a graphics context the browser takes away is said to be away, and comes back

Serves <dist-dir> as probe-settle.py does. Writes <out-dir>/colours.json and a picture of each state; exits 0 on PASS, 1 on FAIL.
"""
import base64, importlib.util, json, math, re, sys, tempfile, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
def module(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m
ps, ink = module("settle", "probe-settle.py"), module("ink", "probe-ink.py")   # the server, Chrome and tab, with its count of frames and timers; the PNG reader
DIST, OUT = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
PAGES = {"en": "/every-colour-counts/", "ar": "/ar/every-colour-counts.html"}
SHAPES = ((1920, 1080), (1440, 900), (1280, 720), (1024, 768), (800, 700), (768, 1024), (844, 390), (480, 320), (390, 844), (320, 568))
FIGURES = ["40,320", "6,435", "22", "12", "9", "6", "5", "4", "3", "14,660,416", "2,116,800", "#804028"]
PLACES = (4, 2, 1, 0, 1, 0, 0, 0)
LIGHT = 86   # of 255, the least mean light of a met colour's picture: among the stems the three hearts' colours gave 59, 71 and 72 (2026-12-26, the fix undone in a copy); with the stems fallen away 100, 162 and 119
ICON = re.search(r'<path d="([^"]+)"', (DIST / "icon.svg").read_text(encoding="utf-8"))[1]
AUDIO = "window.__audio = 0; for (const k of ['AudioContext', 'webkitAudioContext']) if (window[k]) { const A = window[k]; window[k] = class extends A { constructor(...a) { super(...a); __audio++; } }; }"
HIT = """(e => { if (!e || !e.getClientRects().length) return null; const r = e.getBoundingClientRect(), h = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2);
  return {x: r.left + r.width / 2, y: r.top + r.height / 2, on: !!h && (h === e || e.contains(h))}; })(document.querySelector(%s))"""
# what stands where: every control in the window and under a pointer, no panel over another, no line of the story cut
LAYOUT = r"""(() => { const W = innerWidth, H = innerHeight, bad = [], shown = e => e && !e.closest('[hidden]') && e.getClientRects().length > 0 && getComputedStyle(e).visibility !== 'hidden';
  const box = e => { const r = e.getBoundingClientRect(); return [Math.round(r.left), Math.round(r.top), Math.round(r.right), Math.round(r.bottom)]; };
  const name = e => e.id ? '#' + e.id : e.tagName.toLowerCase() + ' ' + e.textContent.trim().slice(0, 18), open = !document.getElementById('more').hidden;
  for (const e of document.querySelectorAll('.bar a, main button, main input, #more button, #more a')) { if (!shown(e)) continue; const [l, t, r, b] = box(e), x = (l + r) / 2, y = (t + b) / 2, pane = e.closest('#more, #card');
    if (pane) { const p = pane.getBoundingClientRect(); if (t < p.top || b > p.bottom) continue; }                                      // a panel scrolls within itself: what it has not yet shown is not cut
    if (l < 0 || t < 0 || r > W || b > H) { bad.push(['cut by the window', name(e), [l, t, r, b]]); continue; }
    const h = document.elementFromPoint(x, y); if (h && open && h.closest('#more') && !e.closest('.bar')) continue;                     // How it works lies over the piece's other panels while it is open
    if (!(h === e || e.contains(h))) bad.push(['covered', name(e), h ? name(h) : 'nothing']); }
  const panels = ['.bar', '.tools h1', '#sound', '#how', '#story', '#card', '#find', '#more', '#drawn'].map(s => document.querySelector(s)).filter(e => shown(e) && e.getBoundingClientRect().width > 2);
  panels.forEach((p, i) => panels.slice(i + 1).forEach(q => { if (open && !p.matches('.bar') && (p.id === 'more' || q.id === 'more')) return;
    const a = box(p), b = box(q), w = Math.min(a[2], b[2]) - Math.max(a[0], b[0]), h = Math.min(a[3], b[3]) - Math.max(a[1], b[1]); if (w > 1 && h > 1) bad.push(['one over another', name(p), name(q), [w, h]]); }));
  for (const s of ['#big', '#say', '#acts', '#sum']) { const e = document.querySelector(s); if (!shown(e) || !e.textContent.trim()) continue; const g = document.createRange(); g.selectNodeContents(e); const r = g.getBoundingClientRect(), top = document.querySelector('.bar').getBoundingClientRect().bottom;
    if (r.left < -1 || r.right > W + 1 || r.top < top || r.bottom > H + 1) bad.push(['cut', s, [Math.round(r.left), Math.round(r.top), Math.round(r.right), Math.round(r.bottom)]]); }
  return bad; })()"""
RING = """(() => { const rim = document.getElementById('rim'); return {shown: getComputedStyle(rim).display !== 'none', digits: [...document.querySelectorAll('#over text')].map(t => [t.textContent, +t.getAttribute('x'), +t.getAttribute('y')])}; })()"""
rows, ok = [], True


def record(probe, passed, **detail):
    global ok
    ok &= bool(passed); rows.append({"probe": probe, "pass": bool(passed), **detail})
    print(("PASS  " if passed else "FAIL  ") + probe + "  " + json.dumps(detail, ensure_ascii=False)[:260], flush=True)


def press(tab, selector, touch=False):
    """what a pointer or a finger does at the element's centre; False if something else is what it reaches there"""
    at = tab.js(HIT % json.dumps(selector))
    if not (at and at["on"]):
        return False
    tap(tab, at["x"], at["y"], touch); return True


def tap(tab, x, y, touch):
    if touch:
        tab.send("Input.dispatchTouchEvent", type="touchStart", touchPoints=[{"x": x, "y": y}])
        tab.send("Input.dispatchTouchEvent", type="touchEnd", touchPoints=[])
    else:
        for kind, button in (("mouseMoved", "none"), ("mousePressed", "left"), ("mouseReleased", "left")):
            tab.send("Input.dispatchMouseEvent", type=kind, x=x, y=y, button=button, clickCount=1)


def rest(tab, seconds=60):
    """wait for the page to ask for no frame for half a second; False if it never does"""
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        if ps.window(tab, 0.5)["raf"] == 0:
            return True
    return False


# what the large figure says, each time it changes: kept in the page as it happens, since a figure may stand for five seconds and a probe that asked now and then missed one
FIGURE = """window.__big = []; new MutationObserver(() => { const t = document.getElementById('big').textContent; if (t && __big[__big.length - 1] !== t) __big.push(t); })
  .observe(document.getElementById('big'), {childList: true, characterData: true, subtree: true})"""


def reach(tab, done, seconds):
    ps.until(tab, done, seconds)
    return bool(tab.js(done))


def picture(tab, name=None):
    png = base64.b64decode(tab.send("Page.captureScreenshot", format="png")["data"])
    if name:
        OUT.mkdir(parents=True, exist_ok=True); (OUT / f"{name}.png").write_bytes(png)
    return ink.pixels(png)


def windows(tab, lang, state, back=(1440, 900)):
    for w, h in SHAPES:
        tab.emulate(w, h, 1, False, True); time.sleep(0.6)
        bad = tab.js(LAYOUT)
        record("windows", not bad, lang=lang, state=state, window=f"{w}x{h}", found=bad[:6])
        if (w, h) in ((480, 320), (390, 844), (800, 700)):
            rest(tab, 20); picture(tab, f"{lang}-{state}-{w}x{h}")
    tab.emulate(*back, 1, False, True); time.sleep(0.6)


def mark(tab, lang):
    geo = tab.js(RING); pts = [(x, y) for _, x, y in geo["digits"]]
    cx, cy = sum(x for x, _ in pts) / 8, sum(y for _, y in pts) / 8
    far = sum(math.hypot(x - cx, y - cy) for x, y in pts) / 8                                       # the digits stand 284 from the middle, the ring's outer edge 239, its thickest place's inner edge 104
    angles = [round(math.degrees(math.atan2(cy - y, x - cx)) % 360) for x, y in pts]
    beside = all(abs((a - (90 + 45 * i)) % 360 if (a - (90 + 45 * i)) % 360 < 180 else (a - (90 + 45 * i)) % 360 - 360) <= 8 for i, a in enumerate(angles))
    w, h, px = picture(tab, f"{lang}-mark")
    cover = []
    for i in range(8):
        hit = n = 0
        for da in range(-15, 16, 3):
            a = math.radians(90 + 45 * i + da)
            for k in range(40):
                r = far * (104 + (239 - 104) * (k + 0.5) / 40) / 284
                x, y = round(cx + r * math.cos(a)), round(cy - r * math.sin(a))
                if 0 <= x < w and 0 <= y < h:
                    n += 1; hit += px[(y * w + x) * 3] - px[(y * w + x) * 3 + 2] > 35                 # sienna, not the paper and not a shadow on it
        cover.append(round(hit / max(n, 1), 2))
    want = [min(1, 6.5 * 5.2 * d / (239 - 104)) for d in PLACES]
    record("mark", geo["shown"] and [d for d, _, _ in geo["digits"]] == [str(d) for d in PLACES] and beside and all(abs(c - t) <= 0.17 for c, t in zip(cover, want)),
           lang=lang, digits_at_degrees=angles, thickness_read=cover, thickness_of_the_mark=[round(t, 2) for t in want])


def meet(tab, lang, colour, name):
    tab.js("(e => { e.value = %s; })(document.getElementById('hexin'))" % json.dumps(colour))
    pressed = press(tab, "#go"); rested = rest(tab, 60)
    seen = tab.js("""(() => { const c = document.getElementById('here'), r = c.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2, h = document.elementFromPoint(x, y);
      return {hex: document.getElementById('hex').textContent, card: !document.getElementById('card').hidden, circled: getComputedStyle(c).display !== 'none' && !!h && h.id === 'view', ring: document.querySelector('#ring path').getAttribute('d')}; })()""")
    w, h, px = picture(tab, f"{lang}-met-{name}")
    light = round(sum(0.2126 * px[p] + 0.7152 * px[p + 1] + 0.0722 * px[p + 2] for p in range(0, w * h * 3, 3 * 7)) / len(range(0, w * h * 3, 3 * 7)))
    record("met", pressed and rested and seen["card"] and seen["hex"] == colour and seen["circled"] and light >= LIGHT and (colour != "#804028" or seen["ring"] == ICON),
           lang=lang, colour=colour, card=seen["card"], names=seen["hex"], grain_circled_in_the_picture=seen["circled"], mean_light_of_255=light, came_to_rest=rested,
           **({"ring_is_the_icon": seen["ring"] == ICON} if colour == "#804028" else {}))
    return seen


def visit(tab, origin, lang):
    """the whole piece in one language, motion reduced so its moves are instant: the story to the mark, then the visitor's part"""
    tab.load("about:blank"); tab.emulate(1440, 900, 1, False, True); tab.requests.clear(); tab.errors.clear(); tab.load(origin + PAGES[lang])
    ps.until(tab, "document.querySelector('#acts button')", 20); time.sleep(1.5); tab.js(FIGURE)
    windows(tab, lang, "opening")
    went = press(tab, "#acts button:last-child") and reach(tab, "__big.includes('40,320')", 30)
    if tab.js("document.getElementById('big').textContent === '40,320'"):                           # it stands five seconds, then the garden opens by itself
        windows(tab, lang, "flower")
    went = went and reach(tab, "document.getElementById('big').textContent === '6,435' && document.querySelectorAll('#acts button').length === 2", 60)
    time.sleep(1.5); windows(tab, lang, "garden")
    went = went and press(tab, "#acts button:first-child") and reach(tab, "getComputedStyle(document.getElementById('rim')).display !== 'none'", 120)
    rested = rest(tab, 60); seen = tab.js("__big")
    order, at = [], 0
    for figure in seen:
        if at < len(FIGURES) and figure == FIGURES[at]:
            order.append(figure); at += 1
    record("story", went and order == FIGURES, lang=lang, figures_in_order=order, said=tab.js("document.getElementById('say').textContent"))
    mark(tab, lang)
    still = ps.window(tab, 3)
    record("still", rested and still["raf"] == 0 and still["timers"] == 0, lang=lang, state="the mark", frames_in_3s=still["raf"], timers_in_3s=still["timers"])
    windows(tab, lang, "mark")
    found = press(tab, "#acts button") and (ps.until(tab, "!document.getElementById('find').hidden", 30) or True) and rest(tab, 60)
    still = ps.window(tab, 3)
    record("still", found and still["raf"] == 0 and still["timers"] == 0, lang=lang, state="among the flowers", frames_in_3s=still["raf"], timers_in_3s=still["timers"])
    windows(tab, lang, "explore")
    for colour, name in (("#804028", "mark"), ("#804044", "rose"), ("#8000D8", "violet"), ("#FFFFFF", "white"), ("#0A84FF", "blue")) if lang == "en" else (("#804028", "mark"),):
        meet(tab, lang, colour, name)
        if name == "mark":
            windows(tab, lang, "met")
        press(tab, "#close"); rest(tab, 30)
    press(tab, "#how"); time.sleep(0.4); windows(tab, lang, "notes")
    foot = tab.js("[...document.querySelectorAll('#more footer a')].length")
    press(tab, "#shut")
    before, label = tab.js("__audio"), tab.js("document.getElementById('sound').textContent")
    press(tab, "#sound"); time.sleep(0.5)
    record("quiet", not tab.errors and all(u.startswith(origin + "/") or u == "about:blank" for u in tab.requests) and before == 0 and tab.js("__audio") == 1 and tab.js("document.getElementById('sound').textContent") != label and foot == 6,
           lang=lang, errors=tab.errors[:4], other_origins=[u for u in tab.requests if not u.startswith(origin + "/") and u != "about:blank"][:4], requests=len(tab.requests),
           audio_contexts_before_the_button=before, after=tab.js("__audio"), button=[label, tab.js("document.getElementById('sound').textContent")], footer_links=foot)


def turning(tab, origin):
    """with motion not reduced: the garden turns for a while, then stands, and then nothing runs"""
    tab.load("about:blank"); tab.emulate(1440, 900, 1, False, False); tab.load(origin + PAGES["en"])
    ps.until(tab, "document.querySelector('#acts button')", 20); time.sleep(1)
    moved = ps.window(tab, 1)["raf"]
    went = press(tab, "#acts button:last-child") and reach(tab, "document.getElementById('big').textContent === '6,435' && document.querySelectorAll('#acts button').length === 2", 60)
    rested = rest(tab, 90); still = ps.window(tab, 3)
    record("still", went and moved > 0 and rested and still["raf"] == 0 and still["timers"] == 0, lang="en", state="the garden, motion not reduced", frames_in_a_second_while_it_opens=moved, frames_in_3s=still["raf"], timers_in_3s=still["timers"])
    tab.js("window.__lose = document.getElementById('view').getContext('webgl2').getExtension('WEBGL_lose_context'); __lose.loseContext()"); time.sleep(0.6)
    away = tab.js("!document.getElementById('sorry').hidden && document.getElementById('sorry').textContent.length > 10")
    tab.js("__lose.restoreContext()"); time.sleep(1.5); back = tab.js("document.getElementById('sorry').hidden") and rest(tab, 60)
    w, h, px = picture(tab, "en-restored"); coloured = sum(1 for p in range(0, w * h * 3, 3 * 11) if max(px[p:p + 3]) - min(px[p:p + 3]) > 60)
    record("lost", away and back and coloured > 2000, said_while_away=away, back=bool(back), coloured_samples_after=coloured)


def finger(tab, origin):
    tab.load("about:blank"); tab.emulate(390, 844, 2, True, True); tab.load(origin + PAGES["en"])
    ps.until(tab, "document.querySelector('#acts button')", 20); time.sleep(1)
    went = press(tab, "#acts button:last-child", True) and reach(tab, "document.getElementById('big').textContent === '6,435' && document.querySelectorAll('#acts button').length === 2", 60)
    went = went and press(tab, "#acts button:last-child", True) and (ps.until(tab, "!document.getElementById('find').hidden", 30) or True) and rest(tab, 60)
    w, h, px = picture(tab, "en-phone-explore"); spot = None
    for y in range(h // 4, h // 2, 6):                                                             # a grain: strong colour, where a finger reaches the picture
        for x in range(w // 4, 3 * w // 4, 6):
            p = (y * w + x) * 3
            if max(px[p:p + 3]) - min(px[p:p + 3]) > 90 and tab.js(f"(document.elementFromPoint({x / 2}, {y / 2}) || {{}}).id") == "view":
                spot = (x / 2, y / 2); break
        if spot:
            break
    if spot:
        tap(tab, *spot, True); time.sleep(1.2)
    opened = tab.js("document.getElementById('card').hidden ? null : document.getElementById('hex').textContent")
    record("touch", went and bool(spot) and bool(opened) and re.fullmatch(r"#[0-9A-F]{6}", opened or "") is not None, finger_at=spot, card=opened)


httpd = ps.serve(DIST, 0)
origin = f"http://127.0.0.1:{httpd.server_address[1]}"
with tempfile.TemporaryDirectory() as profile:
    proc, _, url = ps.chrome(profile)
    try:
        tab = ps.Tab(url); tab.send("Page.addScriptToEvaluateOnNewDocument", source=AUDIO)
        for lang in PAGES:
            visit(tab, origin, lang)
        turning(tab, origin)
        finger(tab, origin)
    finally:
        proc.terminate(); proc.wait()
httpd.shutdown()
OUT.mkdir(parents=True, exist_ok=True)
build = re.search(r'name="build-hash" content="(\w*)"', (DIST / "every-colour-counts/index.html").read_text(encoding="utf-8"))[1]
(OUT / "colours.json").write_text(json.dumps({"artifact_build": build, "result": "PASS" if ok else "FAIL", "rows": rows}, indent=1, ensure_ascii=False), encoding="utf-8")
print(("PASS" if ok else "FAIL") + f": build {build}, {len(rows)} rows, {sum(not r['pass'] for r in rows)} failed")
sys.exit(0 if ok else 1)
