#!/usr/bin/env python3
"""The front doors in the iOS Simulator's WebKit (no obligation; run after any change to how js/film.js loads or holds the film). It is iOS WebKit, not a phone: nothing here speaks for a radio, Low Power Mode, memory or heat.

    .venv/bin/python tools/probe-ios.py <dist-dir> <out-dir>

iOS Safari offers no CDP, so a throwaway copy of the artifact carries a script that reports to this probe's server, and its
worker is emptied (a reused port must not answer from an old cache). Its presses are a script's, since the simulator takes no
scripted touch; hit-testing is reported beside them. The first load after a boot measures the boot, and is not judged.

film     The statement and links shown, the film playing behind them at real time, the bar fixed and what a pointer reaches, no
         error; then the still state.
rest     With the film over, the frame holds: the middle of two screenshots four seconds apart differs by at most HOLD levels,
         on each of TRIALS loads. No script can see this: until 2026-11-05 a clip reported itself paused at 0 and went on showing
         frames on 8 of 10 loads (the passage, retired on 2026-11-25; Both looked flat's is sought after its pause, and held below).
words    Opened on the principle or a system, its heading is shown under the bar, the film not playing, and the frame holds.
status   Opened on the principle, a system or a room's section, nothing of the page stands under the status bar: its ground there
         is one colour (a strip of it at each side of the window, clear of the clock and the marks, spreads at most STATUS levels). iOS draws a page on
         under the status bar unless a fixed or sticky element it can hit stands at the window's top edge; the header floats clear
         of that edge since 2026-12-01, and on the first build of it *Play the film* stood over the Wi-Fi and battery marks at the
         principle's address, and the principle's headline under the clock at a system's. Read on a phone with a notch or an
         island, whose status area is at least 5.6% of the screen's height.
press    *The four systems ↓* brings the principle in and, out of view, the film stops; the invitation's address is a mailto: link.
flat     Both looked flat's frame holds at rest, as the film's does.
glass    Its instrument, upright (the Simulator cannot be turned by a script, and takes no scripted finger, so this is geometry and style): ready, on
         touch-action none, under the fixed bar, *Talk to us* what a pointer reaches, and the reading in view with the glass at the window's foot.

Writes <out-dir>/ios.json and the screenshots; exits 0 on PASS, 1 on FAIL.
"""
import importlib.util, json, re, shutil, subprocess, sys, tempfile, threading, time
from functools import partial
from http.server import ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("settle", HERE / "probe-settle.py")   # its server: byte ranges, as the films are fetched
ps = importlib.util.module_from_spec(spec); spec.loader.exec_module(ps)
DIST, OUT = Path(sys.argv[1]).resolve(), Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
HOLD, STATUS, TRIALS, REPORTS, rows, ok = 2.0, 6, 3, [], [], True
DIAG = r"""(function () {
  var q = new URLSearchParams(location.search), tag = q.get('t'), errors = [];
  addEventListener('error', function (e) { errors.push(String(e.message || (e.target && e.target.src))); }, true);
  addEventListener('securitypolicyviolation', function (e) { errors.push('CSP ' + e.violatedDirective + ' ' + e.blockedURI); });
  function snap(step) {
    var land = document.querySelector('.landing'), v = document.getElementById('film'), talk = document.querySelector('.talk'), mail = document.querySelector('a.mail'), edge = document.querySelector('.bar').getBoundingClientRect().bottom;
    var c = talk.getBoundingClientRect(), hit = document.elementFromPoint(c.left + c.width / 2, c.top + c.height / 2);
    return {tag: tag, step: step, state: document.body.dataset.state, y: Math.round(scrollY), overflow: document.documentElement.scrollWidth - innerWidth,
      statement: getComputedStyle(land).opacity === '1' && getComputedStyle(land.querySelector('nav')).visibility === 'visible',
      bar: getComputedStyle(document.querySelector('.bar')).position, talk: !!hit && (hit === talk || talk.contains(hit)), film: +(v.currentTime || 0).toFixed(2), playing: !v.paused, mail: mail && mail.href,
      first: Array.prototype.filter.call(document.querySelectorAll('.paper > section'), function (s) { var r = s.querySelector('h2, h3').getBoundingClientRect(); return r.top >= edge - 1 && r.bottom <= innerHeight; }).map(function (s) { return s.id; })[0], errors: errors.slice()};
  }
  function post(step) { var x = new XMLHttpRequest(); x.open('POST', '/__report', false); x.setRequestHeader('Content-Type', 'application/json'); x.send(JSON.stringify(snap(step))); }
  addEventListener('load', function () {
    (q.get('at') || '').split(',').forEach(function (s) { if (s) setTimeout(function () { post(s); }, +s * 1000); });
    if (q.get('press')) setTimeout(function () { document.querySelector('.landing .solid').click(); setTimeout(function () { post('pressed'); }, 800); }, 1500);
  });
})();"""
GLASS = r"""addEventListener('load', function () {
  var q = new URLSearchParams(location.search), c = document.getElementById('press'), tries = 0;
  if (!q.get('glass')) return;
  (function wait() {
    c.parentElement.scrollIntoView({block: 'end'});   // its figure: the canvas is not laid out until it answers
    if (!document.body.classList.contains('pressable') && tries++ < 60) return setTimeout(wait, 500);
    setTimeout(function () {
      var at = function (e) { var r = e.getBoundingClientRect(), h = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2); return !!h && (h === e || e.contains(h)); };
      var x = new XMLHttpRequest(); x.open('POST', '/__report', false); x.setRequestHeader('Content-Type', 'application/json');
      x.send(JSON.stringify({tag: q.get('t'), step: 'glass', ready: document.body.classList.contains('pressable'), touch: getComputedStyle(c).touchAction, bar: getComputedStyle(document.querySelector('.bar')).position,
        talk: at(document.querySelector('.talk')), reading: at(document.getElementById('reading')), foot: Math.round(document.getElementById('reading').getBoundingClientRect().bottom), window: innerHeight, overflow: document.documentElement.scrollWidth - innerWidth}));
    }, 700);
  })();
});"""


class Reports(ps.Files):
    def do_POST(self):
        REPORTS.append(json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0)))))
        self.send_response(204); self.end_headers()


def record(probe, passed, **detail):
    global ok
    ok &= bool(passed); rows.append({"probe": probe, "pass": bool(passed), **detail})
    print(("PASS  " if passed else "FAIL  ") + probe + "  " + json.dumps(detail, ensure_ascii=False)[:230], flush=True)


def sim(*args):
    return subprocess.run(["xcrun", "simctl", *args], capture_output=True, text=True)


def visit(origin, device, path, tag, steps):
    """opens the page and waits for its reports, not for a clock (Safari's relaunch takes seconds of its own); a screenshot as each arrives"""
    sim("terminate", device, "com.apple.mobilesafari"); time.sleep(0.5)
    sim("openurl", device, origin + path)
    got = {}
    for step in steps:
        end = time.time() + 45
        while time.time() < end and step not in got:
            got.update({r["step"]: r for r in REPORTS if r["tag"] == tag})
            time.sleep(0.2)
        if step in got:
            sim("io", device, "screenshot", str(OUT / f"{tag}-{step}.png"))
    return got


def drift(a, b):
    """the mean difference, in levels, of the middle of two screenshots (the clock and the toolbars left out), as small grey images"""
    def grey(png):
        return subprocess.run(["ffmpeg", "-v", "error", "-i", str(png), "-vf", "crop=iw:ih*0.3:0:ih*0.15,scale=64:24", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout
    x, y = grey(a), grey(b)
    return round(sum(abs(p - q) for p, q in zip(x, y)) / len(x), 2)


def spread(png):
    """how far the status area's ground varies, in levels: a strip at each side of the window, outside the clock and the marks, from
    under the screen's top to 5.3% down (a page's words begin at one side or the other, by its language)"""
    def strip(x, w):
        px = subprocess.run(["ffmpeg", "-v", "error", "-i", str(png), "-vf", f"crop=iw*{w}:ih*0.047:iw*{x}:ih*0.006,scale=4:12", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout
        return max(px) - min(px)
    return max(strip(0.02, 0.08), strip(0.92, 0.06))


devices = json.loads(sim("list", "devices", "available", "-j").stdout)["devices"]
device = next(d for runtime, ds in sorted(devices.items(), reverse=True) if "iOS" in runtime for d in ds if d["name"].startswith("iPhone"))
with tempfile.TemporaryDirectory() as t:
    d = Path(t) / "d"; shutil.copytree(DIST, d)
    (d / "__diag.js").write_text(DIAG, encoding="utf-8")
    for page in ("index.html", "ar/index.html"):
        s = (d / page).read_text(encoding="utf-8")
        assert "connect-src 'none'" in s
        s = s.replace("connect-src 'none'", "connect-src 'self'")   # the copy's, so that the diagnostic script may report
        (d / page).write_text(s.replace('<script src="', '<script src="/__diag.js"></script>\n<script src="', 1), encoding="utf-8")
    (d / "__glass.js").write_text(GLASS, encoding="utf-8")
    for page in ("flat/index.html", "ar/flat.html"):
        s = (d / page).read_text(encoding="utf-8")
        (d / page).write_text(s.replace('<script src="', '<script src="/__glass.js"></script>\n<script src="', 1), encoding="utf-8")
    (d / "sw.js").write_text("", encoding="utf-8")
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), partial(Reports, directory=str(d)))
    httpd.daemon_threads = True
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    origin = f"http://127.0.0.1:{httpd.server_address[1]}"
    sim("boot", device["udid"]); sim("bootstatus", device["udid"], "-b")
    visit(origin, device["udid"], "/?t=warm&at=2", "warm", ("2",))
    for lang, base in (("en", "/"), ("ar", "/ar/")):
        for trial in range(TRIALS):
            tag = f"{lang}-film{trial}"
            got = visit(origin, device["udid"], f"{base}?t={tag}&at=2,6,18,22", tag, ("2", "6", "18", "22"))
            first, mid, end = got.get("2"), got.get("6"), got.get("18")
            passed = first and mid and end and first["statement"] and first["bar"] == "fixed" and first["talk"] and abs(mid["film"] - 6) < 1.5 and end["state"] == "still" and not end["errors"] and end["overflow"] <= 0
            record("film", passed, page=base, at_2s=first and {k: first[k] for k in ("state", "statement", "bar", "talk", "film")}, film_at_6s=mid and mid["film"], at_18s=end and end["state"], errors=end and end["errors"])
            moved = drift(OUT / f"{tag}-18.png", OUT / f"{tag}-22.png") if "18" in got and "22" in got else None
            record("rest", moved is not None and moved <= HOLD, page=base, trial=trial, moved_levels=moved, bound=HOLD)
        for frag in ("principle", "adii", "awc-os", "cythercad", "hidaa"):
            tag = f"{lang}-{frag}"
            got = visit(origin, device["udid"], f"{base}?t={tag}&at=3,7#{frag}", tag, ("3", "7"))
            a, b = got.get("3"), got.get("7")
            moved = drift(OUT / f"{tag}-3.png", OUT / f"{tag}-7.png") if a and b else None
            record("words", a and b and b["first"] == frag and b["state"] == "still" and not b["playing"] and moved <= HOLD and not b["errors"], page=base, frag=frag, first=b and b["first"], y=b and b["y"], moved_levels=moved)
            if b:
                record("status", spread(OUT / f"{tag}-7.png") <= STATUS, page=base, frag=frag, spread_levels=spread(OUT / f"{tag}-7.png"), bound=STATUS)
        got = visit(origin, device["udid"], f"{base}?t={lang}-press&press=1&at=3", f"{lang}-press", ("pressed", "3"))
        a = got.get("3")
        record("press", a and a["first"] == "principle" and a["state"] == "still" and not a["playing"] and a["mail"] == "mailto:contact@cytherai.com", page=base, first=a and a["first"], state=a and a["state"], address=a and a["mail"])
    for lang, path in (("en", "/adii/"), ("ar", "/ar/adii.html")):   # a room: its header is sticky, and its page reports nothing (connect-src 'none')
        sim("openurl", device["udid"], f"{origin}{path}?t={lang}-room#paper"); time.sleep(7)
        sim("io", device["udid"], "screenshot", str(OUT / f"{lang}-room.png"))
        record("status", spread(OUT / f"{lang}-room.png") <= STATUS, page=path, frag="paper", spread_levels=spread(OUT / f"{lang}-room.png"), bound=STATUS)
    for lang, path in (("en", "/flat/"), ("ar", "/ar/flat.html")):
        for trial in range(TRIALS):
            sim("terminate", device["udid"], "com.apple.mobilesafari"); time.sleep(0.5)
            sim("openurl", device["udid"], f"{origin}{path}?trial={trial}")
            time.sleep(9)   # no clock to tie it to, and none needed: it has no film to wait out
            a, b = OUT / f"flat-{lang}{trial}a.png", OUT / f"flat-{lang}{trial}b.png"
            sim("io", device["udid"], "screenshot", str(a)); time.sleep(4); sim("io", device["udid"], "screenshot", str(b))
            moved = drift(a, b)
            record("flat", moved <= HOLD, page=path, trial=trial, moved_levels=moved, bound=HOLD)
        a = visit(origin, device["udid"], f"{path}?t={lang}-glass&glass=1", f"{lang}-glass", ("glass",)).get("glass")
        record("glass", a and a["ready"] and a["touch"] == "none" and a["bar"] == "fixed" and a["talk"] and a["reading"] and a["foot"] <= a["window"] and a["overflow"] <= 0, page=path, **(a or {}))
    sim("terminate", device["udid"], "com.apple.mobilesafari")
    sim("shutdown", device["udid"])
    httpd.shutdown()
build = re.search(r'name="build-hash" content="(\w+)"', (DIST / "index.html").read_text(encoding="utf-8"))[1]
(OUT / "ios.json").write_text(json.dumps({"artifact_build": build, "device": device["name"], "result": "PASS" if ok else "FAIL", "rows": rows}, indent=1, ensure_ascii=False), encoding="utf-8")
print(("PASS" if ok else "FAIL") + f": build {build}, {device['name']} (the iOS Simulator's WebKit, not a phone), {len(rows)} rows, {sum(not r['pass'] for r in rows)} failed")
sys.exit(0 if ok else 1)
