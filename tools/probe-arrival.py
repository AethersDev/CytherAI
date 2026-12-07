#!/usr/bin/env python3
"""The visitor's first screen and the ways on from it, on both front doors and contact pages: a regression probe of the
audit of 2026-11-05 (no obligation; run after any change to the statement, the bar, the anchors, the page's edges or the
contact pages). Real input throughout: CDP mouse and touch events and elementFromPoint, never element.click().

    .venv/bin/python tools/probe-arrival.py <dist-dir> <out-dir>

paint    First paint, under Lighthouse's presets as DevTools applies them, no cache and no worker: the statement and its links
         stand before the film; the largest contentful paint is within GOOD on the desktop; no layout shift.
opening  On an ordinary link, the frame shown before the scene plays is its first, not its last (until 2026-11-25 the film's
         ending stood there, so it showed before its opening), and each is the composition the page's language and window take:
         film/scene-<en|ar>-<desktop|phone>, first -open.jpg, then .jpg once it will not play (since 2026-12-06).
stop     The scene can be stopped where it plays (WCAG 2.2, 2.2.2: it starts by itself and runs 11 s behind the statement; STILL
         whole ran 46 s beside it from 2026-12-03 to 2026-12-06). Its one control is on show while it plays, named *Stop scene*
         (*Stop the film* until 2026-12-06), and is what a pointer reaches there; a keyboard reaches it by
         Tab, Enter stops the film and Enter again plays it, the focus still on it; a mouse or a finger does the same; once the
         film has ended by itself the control says *Replay* and a press plays it; a film that has not started yet is stopped
         too and the control then offers to play it; and to a visitor who asked for less motion it offers the film, plays it
         and stops it. Until the review of 2026-12-01 the control was hidden while the film played.
route    *Explore our work*, pressed while the film plays (0.3 s and 5 s in), brings the principle
         in under the bar and, the film out of view, stops it.
read     Read on in the film's company: the film plays while any of it is in view; under it the principle, each system and the
         invitation stand on paper (since 2026-12-03; from 2026-12-01 the principle and the invitation stood on Nightfall's night),
         with no film behind any of them (since 2026-12-07 the invitation stands on the scene's last frame, an image on the same
         paper, whose ink tools/probe-ink.py measures; from 2026-12-06 the principle did), and each system's words and route are on show and what a pointer reaches, in the page's
         own order.
plates   Each system's picture is there once the visitor reaches it, and a pointer on it opens the room its row's route names.
         And what ADII's shows: on a phone the recording's Sign-off panel, its sentence and the investigator's line in view at 13 px
         a line or more (the owner, 2026-12-03); in a wide window the whole frame. On a phone the whole frame had set that sentence
         at about 4 px.
anchor   An address naming a section (#principle, #adii, #awc-os, #cythercad) opens on it, its heading shown clear of the bar, and
         so does the address changing on the open page.
bar      At the top, at every section and at the foot, *Talk to us* is what a pointer reaches, and pressing it opens the contact page.
nav      Every page, arriving at its top, then halfway and at its foot, on a desktop and two phones: What we build, About and Talk to us are
         what a pointer reaches, and pressing each opens the brief, About and the contact page of its language. Until 2026-11-07 only the
         front doors named a way to talk, and no page's header named the brief or About (the owner's success test, 2026-11-07).
         (Retired 2026-12-01, `ghost`: the statement scrolling under the bar did not show through it, within 1 level of 255; it had
         shown by 40 until the re-check of 2026-11-06. The bar is glass now, the owner's choice, and what passes under it shows
         by design; what it must keep is its links' ink, which tools/test-site.py holds over the brightest ground there is and
         tools/probe-ink.py measures over the film.)
lean     Save-Data, a connection the browser calls 2G, and one it estimates under 1 Mbit/s fetch no film and no worker, and the
         scene's last frame stands, in the composition the page's language and window take; "3g", which Chrome reports on a loopback server, still plays the film.
slow     The same under real throttling, where Chrome itself names the link and calls even 50 kbit/s "3g": Slow 3G and 2G fetch no
         film, Slow 4G does, and the statement stands on all three. Both films were fetched on the first two until 2026-11-06.
edges    The opening's foot meets the page under it with no line, and under the footer's top the paper is unbroken: neighbouring
         pixel rows stay within EDGE levels. (From 2026-12-01 to 2026-12-03 Nightfall's foot met its night there; until 2026-12-01
         the film ended on paper, at a line meant to be there.) Nor does a line stand over a system's row or over the invitation,
         whose picture has no edge to see (since 2026-12-07; a hairline stood over each): the one line meant to be there is the footer's.
contact  A draft of nothing opens nothing and asks again, at the question it takes the visitor to and in view there; a draft says what should be happening; a long one drops the links to
         webmail that would refuse it. The hand-off to the OS is the one seam stubbed: no email app opens.
layout   At twenty-one windows, 320×256 (400% zoom) to 2560×1440: the statement whole on its stage and clear of the bar, the
         scene's controls inside the stage and clear of the statement, each system's words clear of each other, no sideways
         scroll; and, opened on the principle, none of the stage under the header and the principle's label clear of it (until
         2026-12-06 the statement stood clear of the film, the film clear of the bar and its note beside neither: since then the
         scene stands behind the words, its paper under them and under the floating bar, and tools/probe-ink.py measures their
         ink over every second of it), however many rows the header's words take; and,
         opened on the principle, the first line of the first system's heading in the window with it, in a window taller than
         480 px, where the bar stays in view (since 2026-12-07: the principle is the list's title, where it had a screen to
         itself, the owner: the site *feels like pages*); and,
         opened on a system or the invitation, the section before it has left the window (its last words are above the window's top,
         where the page can scroll that far) and the section's first words are clear of the header. On the first build of the
         floating bar a phone kept a cut line of the row before in the 8 px above the bar at every such address.
clear    The opening's words stand clear of the scene at every window, 320 to 2560 px wide and 256 to 1472 tall: no word's
         box (the statement's lines, *Talk to us*, the scene's controls) over a pixel of the composition the window takes that is,
         at any moment of the film or in either still, too dark for the word's ink at 4.5:1. A box is coarser than a glyph, so
         this errs towards failing; tools/probe-ink.py measures the glyphs at its windows. Until 2026-12-07 the scene was as tall
         as its stage whatever the window's shape, and in a window near square it ran under the words: *Talk to us* at 4.04:1
         at 720×800, half of a laptop's screen, and the statement at 1.41:1 at 480×320. No window the ink probe measured was one.
lines    On every page, a link with words of its sentence beside it is told from them by a line (an underline or a rule under it)
         that holds 3:1 on its ground (WCAG 2.2, 1.4.1: never by colour alone). Until the review of 2026-12-01 the seven published
         sources in each of HIDĀ's rooms had the ink of the words round them and no line.
skip     On every page, from its first paint, the first Tab is *Skip to content* («انتقل إلى المحتوى»), shown and what a pointer
         reaches there; Enter moves the focus to the page's main, and the next Tab is in it, its top in the window and clear of the
         header (the review of 2026-12-02 counted five stops in the header before what a page is for). Its top, not all of it: on a
         phone HIDĀ's next stop is its 4:5 player, which the browser brings in with its foot on the window's, a fraction of a pixel past.
texts    On each room with a film or a recorded run, in both languages, a laptop and a phone: the link in the player's caption,
         pressed, lands on the text's first words, clear of the header, its disclosure open (Arabic ADII's on the English room).
contents On the brief and its Arabic overview, a laptop and a phone (the overview's last link, the full brief in English, opens it): each group's links stand together on one line (on the first build a phone's kept the first
         beside the group's name and the rest under it), and each, pressed, brings its section's heading in clear of the header.
targets  Each link or control a pointer takes outside a sentence is at least 24 × 24 CSS px (WCAG 2.2, 2.5.8).
swap     The header takes its rows from the first paint: at the widths round where its words wrap (380 to 415 px in the glass bar; 424
         to 460 in the band of paper it was until 2026-12-01), it is as tall with the faces
         blocked (the fallback a cold first paint lays out in) as with them loaded, on both front doors and contact pages (and
         Both looked flat's, until it retired on 2026-12-03). Until 2026-11-28 the narrower fallback kept one row 10 px further, and the face's arrival moved
         the whole page 35 px (CLS 0.15 to 0.31 on a cold visit at 430 px in Arabic and 446 in English).
arabic   Arabic, on every page that sets any, is never letter-spaced or upper-cased (spacing breaks the joins), and a block of it on
         a page in another language (the 404's Arabic half) is in the Arabic face throughout. Until the audit of 2026-10-29 the
         instrument's readout on the Arabic Both looked flat was spaced by 0.24 px, and the 404's Arabic sentence and links stood
         in a system face under a heading in the site's. Not held to the face, and in a system face today: an Arabic word or name
         inside a sentence of an English page (the header's link to the other language among them), which alone would fetch the
         face there, and the table headings of the Arabic rooms of ADII and HIDĀ.

Serves <dist-dir> as probe-settle.py does. Writes <out-dir>/arrival.json; exits 0 on PASS, 1 on FAIL.
"""
import base64, importlib.util, json, re, subprocess, sys, tempfile, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
def module(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m
ps, ink = module("settle", "probe-settle.py"), module("ink", "probe-ink.py")   # the server, Chrome and tab; the PNG reader
DIST, OUT = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
GOOD, EDGE = 2500, 4
DESK, PHONE = (1440, 900, 1, False), (390, 844, 2, True)
LANGS = (("/", "contact.html"), ("/ar/", "contact.html"))
FIRST = """window.__p = {lcp: [], cls: 0};
new PerformanceObserver(l => { for (const e of l.getEntries()) __p.lcp.push({t: Math.round(e.startTime), el: e.element && e.element.tagName}); }).observe({type: 'largest-contentful-paint', buffered: true});
new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) __p.cls += e.value; }).observe({type: 'layout-shift', buffered: true});"""
# the section whose heading stands first under the bar, whole and in the window
FIRST_UP = """(bar => { const h = [...document.querySelectorAll('.paper > section')].find(s => { const r = s.querySelector('h2, h3').getBoundingClientRect(); return r.top >= bar - 1 && r.bottom <= innerHeight; }); return h && h.id; })(
  (b => getComputedStyle(b).position === 'fixed' ? b.getBoundingClientRect().bottom : 0)(document.querySelector('.bar')))"""
HIT = """(e => { const r = e.getBoundingClientRect(), h = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2);
  return {x: r.left + r.width / 2, y: r.top + r.height / 2, on: !!h && (h === e || e.contains(h))}; })(document.querySelector(%s))"""
PLACE = "document.querySelectorAll('.paper > section')[%d].scrollIntoView({block: 'start', behavior: 'instant'})"
rows, ok = [], True


def record(probe, passed, **detail):
    global ok
    ok &= bool(passed); rows.append({"probe": probe, "pass": bool(passed), **detail})
    print(("PASS  " if passed else "FAIL  ") + probe + "  " + json.dumps(detail, ensure_ascii=False)[:230], flush=True)


def view(tab, spec):
    w, h, dpr, mobile = spec
    tab.send("Emulation.setDeviceMetricsOverride", width=w, height=h, deviceScaleFactor=dpr, mobile=mobile)
    tab.send("Emulation.setTouchEmulationEnabled", enabled=mobile)


def fresh(tab, spec, url):
    tab.load("about:blank"); view(tab, spec); tab.load(url)


def press(tab, selector, touch):
    """what a pointer does at the element's centre; returns whether the element is what it reaches there"""
    at = tab.js(HIT % json.dumps(selector))
    if touch:
        tab.send("Input.dispatchTouchEvent", type="touchStart", touchPoints=[{"x": at["x"], "y": at["y"]}])
        tab.send("Input.dispatchTouchEvent", type="touchEnd", touchPoints=[])
    else:
        for kind, button in (("mouseMoved", "none"), ("mousePressed", "left"), ("mouseReleased", "left")):
            tab.send("Input.dispatchMouseEvent", type=kind, x=at["x"], y=at["y"], button=button, clickCount=1)
    return at["on"]


def jump(tab, line):
    """the largest change in mean brightness between neighbouring pixel rows within 10 px of a line across the window"""
    png = base64.b64decode(tab.send("Page.captureScreenshot", format="png", optimizeForSpeed=True)["data"])
    w, h, px = ink.pixels(png)
    mean = lambda y: sum(px[y * w * 3:(y + 1) * w * 3]) / (w * 3)
    span = range(max(0, line - 10), min(h - 1, line + 10))
    return round(max(abs(mean(y + 1) - mean(y)) for y in span), 2)


def throttle(tab, down, latency, cpu):
    tab.send("Network.emulateNetworkConditions", offline=False, latency=latency, downloadThroughput=down / 8, uploadThroughput=down / 8)
    tab.send("Emulation.setCPUThrottlingRate", rate=cpu)


def paint(tab, origin):
    tab.send("Network.setCacheDisabled", cacheDisabled=True)
    tab.send("Network.setBypassServiceWorker", bypass=True)
    script = tab.send("Page.addScriptToEvaluateOnNewDocument", source=FIRST)["identifier"]
    for lang, _ in LANGS:
        for name, spec, net, bound in (("desktop 10 Mbit/s, 40 ms", DESK, (10e6, 40, 1), GOOD), ("slow 4G 1.47 Mbit/s, 562 ms, CPU 4x", PHONE, (1.47e6, 562, 4), None)):
            tab.load("about:blank"); view(tab, spec); throttle(tab, *net)
            tab.send("Page.navigate", url=origin + lang)
            for _ in range(200):   # as soon as it paints, before the film could reach any moment
                if tab.js("!!window.__p && __p.lcp.length > 0"):
                    break
                time.sleep(0.05)
            stands = tab.js("(l => getComputedStyle(l).opacity === '1' && getComputedStyle(l.querySelector('nav')).visibility === 'visible')(document.querySelector('.landing'))")
            time.sleep(5)
            p = tab.js("__p")
            last = p["lcp"][-1]
            passed = stands and (bound is None or last["t"] <= bound) and p["cls"] <= 0.01
            record("paint", passed, page=lang, profile=name, statement_at_first_paint=stands, lcp_ms=last["t"], lcp_element=last["el"], cls=round(p["cls"], 4))
            throttle(tab, -8, 0, 1)
    tab.send("Page.removeScriptToEvaluateOnNewDocument", identifier=script)
    tab.send("Network.setCacheDisabled", cacheDisabled=False)
    tab.send("Network.setBypassServiceWorker", bypass=False)


def opening(tab, origin):
    """the poster the film's element stands on before the film plays, and the still that stands when it will not"""
    for lang, _ in LANGS:
        for name, spec in (("desktop", DESK), ("phone", PHONE)):
            script = tab.send("Page.addScriptToEvaluateOnNewDocument", source="HTMLMediaElement.prototype.play = () => new Promise(() => {});")["identifier"]
            fresh(tab, spec, origin + lang); time.sleep(0.5)
            poster = "document.getElementById('film').poster.split('/').pop()"
            waits = tab.js(poster)
            ps.until(tab, "document.body.dataset.state === 'still'", 8)   # GUARD: it never starts
            scene = f"scene-{'ar' if 'ar' in lang else 'en'}-{name}"
            record("opening", waits == f"{scene}-open.jpg" and tab.js(poster) == f"{scene}.jpg", page=lang, device=name, waits_on=waits, stands_on=tab.js(poster))
            tab.send("Page.removeScriptToEvaluateOnNewDocument", identifier=script)


STOP = """(b => ({state: document.body.dataset.state, label: b.textContent, shown: getComputedStyle(b).display !== 'none' && getComputedStyle(b).visibility === 'visible',
  held: document.activeElement === b, paused: document.getElementById('film').paused}))(document.getElementById('replay'))"""
def key(tab, name, code, text=None):
    for kind in ("keyDown", "keyUp"):
        tab.send("Input.dispatchKeyEvent", type=kind, key=name, code=name, windowsVirtualKeyCode=code, **({"text": text} if text and kind == "keyDown" else {}))


def stop(tab, origin):
    playing = "(v => !v.paused && v.currentTime > 0.2)(document.getElementById('film'))"
    on_it = lambda seen, state, label, paused: seen["shown"] and (seen["state"], seen["label"], seen["paused"]) == (state, label, paused)
    for lang, _ in LANGS:
        again = re.search(r'<button id="replay"[^>]*>([^<]+)<', (DIST / lang.strip("/") / "index.html").read_text(encoding="utf-8"))[1]
        for name, spec, touch in (("desktop", DESK, False), ("phone", PHONE, True)):
            fresh(tab, spec, origin + lang); ps.until(tab, playing, 8)
            halt, play = tab.js("(b => [b.dataset.stop || null, b.dataset.play])(document.getElementById('replay'))")
            first, tabs = tab.js(STOP), 0
            while tabs < 12 and not tab.js("document.activeElement === document.getElementById('replay')"):
                key(tab, "Tab", 9); tabs += 1
            if tabs == 12 or not on_it(first, "film", halt, False):   # Enter on whatever else has the focus would leave the page
                record("stop", False, page=lang, device=name, while_it_plays=first, tabs_to_it=None); continue
            key(tab, "Enter", 13, "\r"); time.sleep(0.4); keyed = tab.js(STOP)
            key(tab, "Enter", 13, "\r"); ps.until(tab, playing, 8); rekeyed = tab.js(STOP)
            on = press(tab, "#replay", touch); time.sleep(0.4); pointed = tab.js(STOP)
            press(tab, "#replay", touch); ps.until(tab, playing, 8)
            tab.js("(v => { v.currentTime = v.duration - 0.4; })(document.getElementById('film'))"); ps.until(tab, "document.body.dataset.state === 'still'", 8); ended = tab.js(STOP)
            press(tab, "#replay", touch); ps.until(tab, playing, 8); replayed = tab.js(STOP)
            record("stop", bool(halt) and on_it(keyed, "still", again, True) and keyed["held"] and on_it(rekeyed, "film", halt, False) and rekeyed["held"]
                   and on and on_it(pointed, "still", again, True) and on_it(ended, "still", again, True) and on_it(replayed, "film", halt, False),
                   page=lang, device=name, while_it_plays=first, tabs_to_it=tabs, enter=keyed, enter_again=rekeyed, pointer_reaches_it=on, pressed=pointed, ended_by_itself=ended, pressed_again=replayed)
        script = tab.send("Page.addScriptToEvaluateOnNewDocument", source="HTMLMediaElement.prototype.play = () => new Promise(() => {});")["identifier"]
        fresh(tab, DESK, origin + lang); time.sleep(0.5); waiting = tab.js(STOP)
        on = press(tab, "#replay", False); time.sleep(0.4); stopped = tab.js(STOP)
        tab.send("Page.removeScriptToEvaluateOnNewDocument", identifier=script)
        record("stop", bool(halt) and on_it(waiting, "film", halt, True) and on and on_it(stopped, "still", play, True), page=lang, case="before it starts", waiting=waiting, pressed=stopped)
        tab.send("Emulation.setEmulatedMedia", features=[{"name": "prefers-reduced-motion", "value": "reduce"}])
        fresh(tab, DESK, origin + lang); time.sleep(0.5); rest = tab.js(STOP)
        press(tab, "#replay", False); ps.until(tab, playing, 8); asked = tab.js(STOP)
        press(tab, "#replay", False); time.sleep(0.4); stopped = tab.js(STOP)
        tab.send("Emulation.setEmulatedMedia", features=[{"name": "prefers-reduced-motion", "value": "no-preference"}])
        record("stop", bool(halt) and on_it(rest, "still", play, True) and on_it(asked, "film", halt, False) and on_it(stopped, "still", again, True), page=lang, case="less motion asked for", at_rest=rest, played=asked, pressed=stopped)



def route(tab, origin):
    for lang, _ in LANGS:
        for name, spec, touch in (("desktop", DESK, False), ("phone", PHONE, True)):
            for at in (0.3, 5):
                fresh(tab, spec, origin + lang)
                time.sleep(at)
                hit = press(tab, ".landing .solid", touch); time.sleep(0.7)
                up, state = tab.js(FIRST_UP), tab.js("document.body.dataset.state")
                record("route", hit and up == "principle" and state == "still", page=lang, device=name, pressed_at=at, hit=hit, first=up, state=state)


def read(tab, origin):
    for lang, _ in LANGS:
        for name, spec in (("desktop", DESK), ("phone", PHONE)):
            fresh(tab, spec, origin + lang); time.sleep(1.5)
            tab.js("scrollTo(0, innerHeight / 2)"); time.sleep(0.6)
            going = tab.js("document.body.dataset.state === 'film' && !document.getElementById('film').paused")
            missed = []
            for i, section in enumerate(tab.js("[...document.querySelectorAll('.paper > section')].map(s => s.id)")):
                tab.js(PLACE % i); time.sleep(0.25)
                ground = tab.js(f"(s => [...function* () {{ for (let e = s; e; e = e.parentElement) yield getComputedStyle(e).backgroundColor; }}()].find(c => c !== 'rgba(0, 0, 0, 0)') + ' ' + document.elementsFromPoint(innerWidth / 2, Math.min(innerHeight - 2, s.getBoundingClientRect().bottom - 2)).some(e => e.id === 'film'))(document.getElementById('{section}'))")
                for part in ("h2, #%s h3" % section, "p", "a.route"):
                    for j in range(tab.js(f"document.querySelectorAll('#{section} {part}').length")):
                        tab.js(f"document.querySelectorAll('#{section} {part}')[{j}].scrollIntoView({{block: 'center', behavior: 'instant'}})"); time.sleep(0.05)
                        seen = tab.js(f"(e => {{ const c = getComputedStyle(e), r = document.createRange(); r.selectNodeContents(e); const b = r.getClientRects()[0], at = document.elementFromPoint(b.left + b.width / 2, b.top + b.height / 2); return c.visibility === 'visible' && c.opacity === '1' && !!at && (at === e || e.contains(at)); }})(document.querySelectorAll('#{section} {part}')[{j}])")
                        if not seen: missed.append(f"{section} {part}")
                if ground != "rgb(244, 241, 234) false": missed.append(f"{section} on {ground}")
            gone = tab.js("document.body.dataset.state === 'still' && document.getElementById('film').paused")
            record("read", going and gone and not missed, page=lang, device=name, film_half_in_view_plays=going, out_of_view_stopped=gone, not_on_show=missed)


# the part of ADII's frame its plate shows, in the frame's own pixels, and how many CSS px one of them takes
SEEN = """(() => { const d = document.querySelector('#adii .plate div').getBoundingClientRect(), i = document.querySelector('#adii .plate img'), r = i.getBoundingClientRect(), k = i.naturalWidth / r.width;
  const c = v => Math.round(Math.max(0, Math.min(i.naturalWidth, v)));
  return {x0: c((d.left - r.left) * k), x1: c((d.right - r.left) * k), y0: c((d.top - r.top) * k), y1: Math.round(Math.max(0, Math.min(i.naturalHeight, (d.bottom - r.top) * k))), css_per_px: Math.round(100 / k) / 100}; })()"""
def plates(tab, origin):
    loaded = "(i => !i || (i.complete && i.naturalWidth > 0))(document.querySelector('#%s .plate img'))"   # CytherCAD's is its record's figure, in type
    for lang, _ in LANGS:
        for name, spec, touch in (("desktop", DESK, False), ("phone", PHONE, True)):
            for system in ("adii", "awc-os", "cythercad", "hidaa"):
                fresh(tab, spec, f"{origin}{lang}#{system}"); time.sleep(0.4)
                there = tab.js(f"!!document.querySelector('#{system} .plate div')")
                if there:
                    tab.js(f"document.querySelector('#{system} .plate div').scrollIntoView({{block: 'center', behavior: 'instant'}})")
                    ps.until(tab, loaded % system, 5)
                shown, want = there and tab.js(loaded % system), tab.js(f"document.querySelector('#{system} a.route').pathname")
                if system == "adii" and shown:   # which part of the 1,920 by 1,080 frame shows, and at what scale (source pixels)
                    seen = tab.js(SEEN)
                    sign_off = seen["x0"] <= 330 and seen["x1"] >= 880 and seen["y0"] <= 580 and seen["y1"] >= 715   # its sentence and the investigator's line
                    whole = seen["x0"] <= 1 and seen["x1"] >= 1919 and seen["y0"] <= 1 and seen["y1"] >= 1079
                    record("plates", sign_off and seen["css_per_px"] * 26 >= 13 if touch else whole, page=lang, device=name, system="adii, what shows", source_region=seen)
                hit = there and press(tab, f"#{system} .plate a", touch)
                for _ in range(40 if hit else 0):
                    if tab.js("location.pathname") == want:
                        break
                    time.sleep(0.1)
                record("plates", shown and hit and tab.js("location.pathname") == want, page=lang, device=name, system=system, shown=shown, pointer_on_it=hit, opened=tab.js("location.pathname"), route=want)


def anchor(tab, origin):
    for lang, _ in LANGS:
        for spec in (DESK, PHONE):
            for frag in ("principle", "cythercad", "sijilos", "hidaa", "adii", "awc-os"):
                fresh(tab, spec, f"{origin}{lang}#{frag}")
                time.sleep(0.5)
                up = tab.js(FIRST_UP)
                record("anchor", up == frag and tab.js("document.body.dataset.state") == "still", page=lang, frag=frag, width=spec[0], first=up)
            tab.js("location.hash = '#adii'"); time.sleep(0.5)   # the address changed on the open page
            record("anchor", tab.js(FIRST_UP) == "adii", page=lang, frag="adii, the address changed in place", width=spec[0], first=tab.js(FIRST_UP))


def bar(tab, origin):
    for lang, contact in LANGS:
        for name, spec, touch in (("desktop", DESK, False), ("phone", PHONE, True)):
            fresh(tab, spec, origin + lang + "#principle")
            missed, n = [], tab.js("document.querySelectorAll('.paper > section').length")
            for moment in ["top", *range(n), "foot"]:
                tab.js("scrollTo(0, 0)" if moment == "top" else "scrollTo(0, document.documentElement.scrollHeight)" if moment == "foot" else PLACE % moment)
                time.sleep(0.2)
                if not tab.js(HIT % json.dumps(".talk"))["on"]:
                    missed.append(moment)
            tab.js(PLACE % (n // 2)); time.sleep(0.2)
            press(tab, ".talk", touch)
            for _ in range(40):
                if tab.js("location.pathname").endswith(contact):
                    break
                time.sleep(0.1)
            record("bar", not missed and tab.js("location.pathname").endswith(contact), page=lang, device=name, moments=n + 2, covered_at=missed, opened=tab.js("location.pathname"))


def slow(origin):
    for lang, _ in LANGS:
        for name, net, plays in (("Slow 4G", dict(latency=562, downloadThroughput=1.47e6 / 8, uploadThroughput=675e3 / 8), True),
                                 ("Slow 3G", dict(latency=400, downloadThroughput=400e3 / 8, uploadThroughput=400e3 / 8, connectionType="cellular3g"), False),
                                 ("2G", dict(latency=800, downloadThroughput=50e3 / 8, uploadThroughput=20e3 / 8, connectionType="cellular2g"), False)):
            with tempfile.TemporaryDirectory() as profile:
                proc, _, url = ps.chrome(profile)
                tab = ps.Tab(url)
                view(tab, DESK)
                tab.send("Network.setCacheDisabled", cacheDisabled=True)
                tab.send("Network.emulateNetworkConditions", offline=False, **net)
                tab.requests = []
                tab.send("Page.navigate", url=origin + lang)
                for _ in range(240):
                    if tab.js("document.readyState") == "complete":
                        break
                    time.sleep(0.25)
                time.sleep(3)
                films = sorted({u.rsplit("/", 1)[-1] for u in tab.requests if u.endswith(".mp4")})
                seen, stands = tab.js("[navigator.connection.effectiveType, navigator.connection.downlink]"), tab.js("getComputedStyle(document.querySelector('.landing')).opacity === '1'")
                record("slow", stands and bool(films) == plays, page=lang, link=name, chrome_reports=seen, statement=stands, films=films)
                proc.terminate(); proc.wait()


NAV_PAGES = [p for p in (HERE.parent / "deploy.paths").read_text(encoding="utf-8").split() if p.endswith(".html") and p != "404.html"]


def nav(tab, origin):
    want = lambda page: ["/ar/brief.html" if page.startswith("ar/") else "/pages/brief.html", "/ar/about.html" if page.startswith("ar/") else "/pages/about.html", "/ar/contact.html" if page.startswith("ar/") else "/contact.html"]   # an Arabic «ما نبنيه», the Arabic overview since 2026-12-03
    for spec in (DESK, PHONE, (320, 568, 2, True)):
        for page in NAV_PAGES:
            path = "/" + (page[: -len("index.html")] if page.endswith("index.html") else page)
            fresh(tab, spec, origin + path); time.sleep(0.3)
            if tab.js("document.querySelectorAll('.bar .side a').length") < 3:
                record("nav", False, page=path, width=spec[0], links=tab.js("[...document.querySelectorAll('header a')].map(a => a.textContent.trim())"))
                continue
            missed = []
            for at in ("top", "half", "foot"):
                tab.js("scrollTo(0, 0)" if at == "top" else "scrollTo(0, document.documentElement.scrollHeight / 2)" if at == "half" else "scrollTo(0, document.documentElement.scrollHeight)")
                time.sleep(0.3)
                for i in range(3):
                    if not tab.js(HIT % json.dumps(f".bar .side a:nth-child({i + 1})"))["on"]:
                        missed.append(f"{at}:{i}")
            leads = [tab.js(f"new URL(document.querySelector('.bar .side a:nth-child({i + 1})').href).pathname") for i in range(3)]
            record("nav", not missed and leads == want(page), page=path, width=spec[0], covered=missed, leads=leads)
        for path in ("/", "/pages/about.html", "/ar/cythercad.html"):   # and a press takes the visitor there
            for i in range(3):
                fresh(tab, spec, origin + path); time.sleep(0.3)
                if not tab.js(f"!!document.querySelector('.bar .side a:nth-child({i + 1})')"):
                    record("nav", False, page=path, width=spec[0], pressed=i, missing="no such link in a header")
                    continue
                press(tab, f".bar .side a:nth-child({i + 1})", spec[3])
                for _ in range(40):
                    if tab.js("location.pathname") == want(path.lstrip("/") or "index.html")[i]:
                        break
                    time.sleep(0.1)
                record("nav", tab.js("location.pathname") == want(path.lstrip("/") or "index.html")[i], page=path, width=spec[0], pressed=i, opened=tab.js("location.pathname"))


def lean(origin):
    for lang, _ in LANGS:
        scene = f"scene-{'ar' if 'ar' in lang else 'en'}-desktop"
        for name, link, plays in (("Save-Data", "{saveData: true, effectiveType: '4g'}", False), ("2g", "{saveData: false, effectiveType: '2g'}", False),
                                  ("slow-2g", "{saveData: false, effectiveType: 'slow-2g'}", False), ("under 1 Mbit/s", "{saveData: false, effectiveType: '3g', downlink: 0.4}", False),
                                  ("3g", "{saveData: false, effectiveType: '3g'}", True), ("3g at 1.65 Mbit/s", "{saveData: false, effectiveType: '3g', downlink: 1.65}", True)):
            with tempfile.TemporaryDirectory() as profile:
                proc, _, url = ps.chrome(profile)
                tab = ps.Tab(url)
                tab.send("Page.addScriptToEvaluateOnNewDocument", source=f"Object.defineProperty(navigator, 'connection', {{get: () => ({link})}});")
                tab.requests = []
                fresh(tab, DESK, origin + lang)
                time.sleep(2.5)
                state, films = tab.js("document.body.dataset.state"), [u for u in tab.requests if u.endswith(".mp4")]
                workers = tab.js("navigator.serviceWorker.getRegistrations().then(r => r.length)")
                if plays:
                    passed = state == "film" and any(u.split("?")[0].endswith(f"/film/{scene}.mp4") for u in films)
                    record("lean", passed, page=lang, link=name, state=state, films=len(films))
                else:
                    tab.js("document.documentElement.scrollTo(0, document.documentElement.scrollHeight)"); time.sleep(0.5)
                    poster = tab.js("document.getElementById('film').poster.split('/').pop()")
                    size = tab.js("performance.getEntriesByType('resource').reduce((n, r) => n + r.transferSize, performance.getEntriesByType('navigation')[0].transferSize)")
                    passed = state == "still" and not films and not workers and poster == f"{scene}.jpg" and size < 1_000_000
                    record("lean", passed, page=lang, link=name, state=state, films=len(films), workers=workers, still=poster, bytes=size,
                           label=tab.js("document.getElementById('replay').textContent"))
                proc.terminate(); proc.wait()


def edges(tab, origin):
    for lang, _ in LANGS:
        for name, spec in (("desktop", DESK), ("phone", PHONE)):
            fresh(tab, spec, origin + lang + "#principle")
            h = tab.js("innerHeight")
            tab.js(f"scrollTo(0, {round(h * 0.4)})"); time.sleep(0.6)
            seam = tab.js("Math.round(document.querySelector('.stage').getBoundingClientRect().bottom)")
            a = jump(tab, seam * spec[2])                             # across the opening's foot: its last rows and the page's first
            tab.js("scrollTo(0, document.documentElement.scrollHeight)"); time.sleep(1.2)
            foot = tab.js("Math.round(document.querySelector('body>footer').getBoundingClientRect().top)")
            b = jump(tab, (foot + 14) * spec[2])                      # inside the footer's own paper, clear of its edge and above its words
            tops = []                                                 # across each row's top and the invitation's, brought to the middle of the window
            for i in range(tab.js("document.querySelectorAll('.system, #talk').length")):
                top = tab.js(f"(e => (scrollBy(0, e.getBoundingClientRect().top - innerHeight / 2), Math.round(e.getBoundingClientRect().top)))(document.querySelectorAll('.system, #talk')[{i}])")
                time.sleep(0.3); tops.append(jump(tab, top * spec[2]))
            paper = tab.js("getComputedStyle(document.querySelector('body>footer')).backgroundColor")
            record("edges", a <= EDGE and b <= EDGE and max(tops) <= EDGE and paper == "rgb(244, 241, 234)", page=lang, device=name, across_the_opening_s_foot=a, footer_paper=b, across_each_row_s_top=tops, ground=paper, bound=EDGE)


def contact(tab, origin):
    guard = "addEventListener('click', e => { const a = e.target.closest('a'); if (a && a.href.startsWith('mailto:')) { window.__opened = !e.defaultPrevented; e.preventDefault(); } });"
    script = tab.send("Page.addScriptToEvaluateOnNewDocument", source=guard)["identifier"]
    for page in ("contact.html", "ar/contact.html"):
        fresh(tab, DESK, f"{origin}/{page}")
        tab.js("document.getElementById('write').scrollIntoView({block: 'center'})")
        press(tab, "#write", False); time.sleep(0.2)
        asked, opened, focus = tab.js("document.getElementById('error').textContent"), tab.js("window.__opened"), tab.js("document.activeElement.id")
        seen = tab.js("(r => r.height > 0 && r.top >= document.querySelector('.bar').getBoundingClientRect().bottom && r.bottom <= innerHeight)(document.getElementById('error').getBoundingClientRect())")
        record("contact", asked and seen and opened is False and focus == "system" and tab.js("document.activeElement.getAttribute('aria-invalid')") == "true", page=page, blank_opened=opened, said=asked, in_view=seen, focus=focus)
        tab.send("Input.insertText", text="a payments ledger"); time.sleep(0.1)
        record("contact", not tab.js("document.getElementById('error').textContent") and not tab.js("document.activeElement.hasAttribute('aria-invalid')"), page=page, answered="what was wrong is no longer said")
        tab.js("document.getElementById('write').scrollIntoView({block: 'center'})")   # the focus took the page up to the first question
        press(tab, "#write", False); time.sleep(0.2)
        said, opened = tab.js("document.getElementById('status').textContent"), tab.js("window.__opened")
        links = tab.js("[...document.querySelectorAll('#gmail, #outlook, #outlook-live')].map(a => [a.href.split('?')[0], a.target, a.rel, a.href.includes('payments%20ledger')])")
        shown = tab.js("[...document.querySelectorAll('.webmail')].every(e => !e.hidden)")
        record("contact", opened is True and said and said != asked and shown and len(links) == 3 and all(l[1:] == ["_blank", "noopener", True] for l in links),
               page=page, draft_opened=opened, status=said, webmail_shown=shown, links=[l[0] for l in links])
        tab.js("(f => { f.value = 'x'.repeat(8000); f.dispatchEvent(new Event('input', {bubbles: true})); })(document.getElementById('never'))")
        record("contact", tab.js("[...document.querySelectorAll('.webmail')].every(e => e.hidden && getComputedStyle(e).display === 'none')"), page=page, long_draft="the links to webmail give way; copy remains",
               copy=tab.js("!document.getElementById('copy').hidden"))
    tab.send("Page.removeScriptToEvaluateOnNewDocument", identifier=script)


LAYOUT = """(() => { const r = s => { const e = document.querySelector(s); if (!e || getComputedStyle(e).display === 'none') return null; const b = e.getBoundingClientRect(); return [b.left, b.top, b.right, b.bottom]; };
  const ink = s => { const g = document.createRange(); g.selectNodeContents(document.querySelector(s)); const b = g.getBoundingClientRect(); return [b.left, b.top, b.right, b.bottom]; };
  return {stage: r('.stage'), landing: r('.landing'), film: r('#film'), row: r('.reel>div'), bar: r('.bar'), fixed: getComputedStyle(document.querySelector('.bar')).position === 'fixed',
          systems: [...document.querySelectorAll('.system')].map(s => ['small', 'h3', 'div'].map(q => { const g = document.createRange(); g.selectNodeContents(s.querySelector(q)); const b = g.getBoundingClientRect(); return [b.left, b.top, b.right, b.bottom]; })), width: document.documentElement.scrollWidth}; })()"""
ARRIVED = """(t => { const words = e => { const out = []; const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT); for (let n; n = w.nextNode();) { if (!n.data.trim()) continue; const r = document.createRange(); r.selectNodeContents(n); out.push(...[...r.getClientRects()].filter(q => q.width > 2)); } return out; };
  return [Math.max(...words(t.previousElementSibling).map(q => q.bottom)), Math.min(...words(t).map(q => q.top)), Math.max(0, document.querySelector('.bar').getBoundingClientRect().bottom), scrollY + innerHeight < document.documentElement.scrollHeight - 1]; })(document.querySelector(location.hash))"""
WINDOWS = ((2560, 1440), (1920, 1080), (1470, 779), (1440, 900), (1280, 720), (1200, 665), (844, 390), (720, 450), (700, 900), (667, 375), (600, 900), (568, 320), (441, 900), (440, 956), (430, 932), (390, 844), (375, 667), (360, 640), (320, 844), (320, 568), (320, 256))


def layout(tab, origin):
    meet = lambda a, b: a and b and a[0] < b[2] - 0.5 and b[0] < a[2] - 0.5 and a[1] < b[3] - 0.5 and b[1] < a[3] - 0.5
    for lang, _ in LANGS:
        for w, h in WINDOWS:
            fresh(tab, (w, h, 1, False), origin + lang + "#principle")   # still: Replay is shown
            time.sleep(0.15); foot, edge, label, line = tab.js("(r => [document.querySelector('.stage').getBoundingClientRect().bottom, document.querySelector('.bar').getBoundingClientRect().bottom, document.querySelector('#principle small').getBoundingClientRect().top, (r.selectNodeContents(document.querySelector('.system h3')), r.getClientRects()[0].bottom)])(document.createRange())")
            edge = max(0, edge)   # a bar that scrolls away has gone above the window
            tab.js("scrollTo(0, 0)"); time.sleep(0.15)
            g, bad = tab.js(LAYOUT), []
            if foot > edge + 0.5: bad.append(f"{foot - edge:.0f} px of the stage under the header")
            if label < edge: bad.append("the principle's label under the header")
            if h > 480 and line > h + 0.5: bad.append(f"the first system's heading {line - h:.0f} px below the window the principle opens in")
            if g["landing"][1] < g["stage"][1] or g["landing"][3] > g["stage"][3]: bad.append("statement cut")
            if meet(g["landing"], g["bar"]): bad.append("statement under the bar")
            if g["row"][3] > g["stage"][3] + 0.5: bad.append("the scene's controls past the stage")
            if meet(g["row"], g["landing"]): bad.append("the scene's controls on the statement")
            if any(meet(a, b) for s in g["systems"] for i, a in enumerate(s) for b in s[i + 1:]): bad.append("a system's words on each other")
            if any(r[0] < -0.5 or r[2] > w + 0.5 for s in g["systems"] for r in s): bad.append("a system's words past the window")
            if g["width"] > w: bad.append(f"sideways scroll {g['width']}")
            for frag in ("cythercad", "adii", "awc-os", "talk"):   # after the list's title (where CytherCAD's room returns: until 2026-12-07 a screen of its own stood there), after a row, after the last row
                fresh(tab, (w, h, 1, False), origin + lang + "#" + frag); time.sleep(0.15)
                left, first, edge, more = tab.js(ARRIVED)
                if more and left > 0.5: bad.append(f"#{frag}: {left:.0f} px of the words before it left in the window")
                if first < edge: bad.append(f"#{frag}: its first words under the header")
            record("layout", not bad, page=lang, window=f"{w}x{h}", defects=sorted(set(bad)))


# the opening's words over the scene: the composition the window takes, the scene's box and how its frame is laid in it, and each
# word's boxes, with its colour (the solid button carries its own ground)
CLEAR = """(() => { const f = document.getElementById('film'), r = f.getBoundingClientRect(), st = document.querySelector('.stage').getBoundingClientRect();
  const words = [...document.querySelectorAll('.landing h1, .landing nav .plain, .reel > div > *')].filter(e => e.getClientRects().length).map(e => {
    const boxes = [], w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT);
    for (let n; n = w.nextNode();) { if (!n.data.trim()) continue; const g = document.createRange(); g.selectNodeContents(n); for (const q of g.getClientRects()) if (q.width > 1) boxes.push([q.left, q.top, q.right, q.bottom]); }
    return [e.tagName.toLowerCase() + ' ' + e.textContent.trim().slice(0, 16), getComputedStyle(e).color, boxes]; });
  return {upright: matchMedia('(orientation: portrait), (max-height: 300px)').matches, box: [r.left, r.top, r.width, r.height],
          at: getComputedStyle(f).objectPosition.split(' ').map(v => parseFloat(v) / 100), clip: [st.left, st.top, st.right, st.bottom], words}; })()"""


def darkest(comp, cell=4):
    """film/scene-<comp>'s darkest image, each pixel the darkest it is over the film's frames and its two stills, as luminance
    pooled cell × cell (each cell its darkest pixel): (width, height, cell columns, cells)"""
    f = DIST / "film" / f"scene-{comp}"
    w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", f"{f}.mp4"], capture_output=True, text=True, check=True).stdout.split(","))
    with tempfile.TemporaryDirectory() as d:   # negate, keep the brightest, negate: the darkest over time; -update keeps the last
        subprocess.run(["ffmpeg", "-v", "error", "-i", f"{f}.mp4", "-i", f"{f}-open.jpg", "-i", f"{f}.jpg", "-filter_complex",
                        f"[0]format=gbrp,negate,lagfun=decay=1,negate[a];[1]scale={w}:{h}:flags=area,format=gbrp[b];[2]scale={w}:{h}:flags=area,format=gbrp[c];"
                        "[a][b]blend=all_mode=darken[ab];[ab][c]blend=all_mode=darken,format=rgb24", "-update", "1", f"{d}/dark.ppm"], check=True)
        px = Path(d, "dark.ppm").read_bytes().split(b"\n", 3)[3]
    lin = [ink.lum((v, 0, 0)) / 0.2126 for v in range(256)]
    cols = -(-w // cell); cells = [1.0] * (cols * -(-h // cell))
    for y in range(h):
        row, base = (y // cell) * cols, y * w * 3
        for x in range(w):
            i = base + 3 * x; l = 0.2126 * lin[px[i]] + 0.7152 * lin[px[i + 1]] + 0.0722 * lin[px[i + 2]]
            if l < cells[row + x // cell]: cells[row + x // cell] = l
    return w, h, cols, cells, cell


def worst(scene, lang, g):
    """the lowest contrast of a word on the darkest ground under its boxes, and the word: the frame laid in the scene's box as
    object-fit: cover lays it, at its object-position, clipped to the box and the stage"""
    w, h, cols, cells, cell = scene[f"{lang}-{'phone' if g['upright'] else 'desktop'}"]
    bx, by, bw, bh = g["box"]; s = max(bw / w, bh / h); left, top = bx + (bw - w * s) * g["at"][0], by + (bh - h * s) * g["at"][1]
    cx0, cy0, cx1, cy1 = max(bx, g["clip"][0]), max(by, g["clip"][1]), min(bx + bw, g["clip"][2]), min(by + bh, g["clip"][3])
    low = (99.0, "")
    for name, color, boxes in g["words"]:
        lt = ink.lum([float(v) for v in re.findall(r"[\d.]+", color)[:3]])
        for x0, y0, x1, y1 in boxes:
            x0, y0, x1, y1 = max(x0, cx0), max(y0, cy0), min(x1, cx1), min(y1, cy1)
            if x1 <= x0 or y1 <= y0: continue
            c0, c1 = int((x0 - left) / s / cell), min(cols - 1, int((x1 - left) / s / cell))
            r0, r1 = int((y0 - top) / s / cell), min(len(cells) // cols - 1, int((y1 - top) / s / cell))
            lg = min(cells[r * cols + c] for r in range(max(0, r0), r1 + 1) for c in range(max(0, c0), c1 + 1))
            low = min(low, ((max(lg, lt) + .05) / (min(lg, lt) + .05), name))
    return low


def clear(tab, origin):
    scene = {c: darkest(c) for c in ("en-desktop", "ar-desktop", "en-phone", "ar-phone")}
    for lang, (page, _) in zip(("en", "ar"), LANGS):
        tab.send("Emulation.setEmulatedMedia", features=[{"name": "prefers-reduced-motion", "value": "reduce"}])   # the still: no film to fetch
        fresh(tab, DESK, origin + page); ps.until(tab, "document.fonts.status === 'loaded'", 10)
        bad, n = [], 0
        for w in range(320, 2600, 40):
            for h in range(256, 1480, 64):
                view(tab, (w, h, 1, False)); tab.js("new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))")
                ratio, word = worst(scene, lang, tab.js(CLEAR)); n += 1
                if ratio < 4.5: bad.append(f"{w}x{h} {word} {ratio:.2f}")
        tab.send("Emulation.setEmulatedMedia", features=[])
        record("clear", not bad, page=page, windows=n, failing=len(bad), first=bad[:8])


LINES = """(() => { const rgb = c => { const m = c.match(/[\\d.]+/g).map(Number); return [m[0], m[1], m[2], m.length > 3 ? m[3] : 1]; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }; return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
  const ground = e => { for (let a = e; a; a = a.parentElement) { const c = rgb(getComputedStyle(a).backgroundColor); if (c[3] === 1) return c; } return [255, 255, 255, 1]; };
  return [...document.querySelectorAll('main a')].filter(a => a.getClientRects().length && [...a.parentElement.childNodes].some(n => n.nodeType === 3 && n.data.trim().length > 1)).map(a => {
    const cs = getComputedStyle(a), g = ground(a), line = parseFloat(cs.borderBottomWidth) > 0 ? rgb(cs.borderBottomColor) : cs.textDecorationLine.includes('underline') ? rgb(cs.textDecorationColor) : null;
    if (!line) return [a.textContent.trim().slice(0, 24), null];
    const over = line.slice(0, 3).map((v, i) => v * line[3] + g[i] * (1 - line[3])), [hi, lo] = [lum(over), lum(g)].sort((x, y) => y - x);
    return [a.textContent.trim().slice(0, 24), Math.round((hi + 0.05) / (lo + 0.05) * 100) / 100]; }); })()"""
def lines(tab, origin):
    for page in sorted(p.relative_to(DIST).as_posix() for p in DIST.rglob("*.html")):
        fresh(tab, DESK, origin + "/" + page + ("#principle" if page in ("index.html", "ar/index.html") else "")); time.sleep(0.2)
        seen = tab.js(LINES)
        record("lines", all(r and r >= 3 for _, r in seen), page=page, links_in_sentences=len(seen), no_line_of_3_to_1=[t for t in seen if not (t[1] and t[1] >= 3)][:8])


# where the focus is: what it is, whether it is in the main, its top in the window, and what a pointer reaches just under its top
FOCUS = """(a => { const r = a.getBoundingClientRect(), h = document.elementFromPoint(Math.max(0, Math.min(innerWidth - 1, r.left + r.width / 2)), Math.max(0, Math.min(innerHeight - 1, r.top + Math.min(8, r.height / 2))));
  return {el: a.tagName.toLowerCase() + (typeof a.className === 'string' && a.className ? '.' + a.className.split(' ')[0] : ''), text: a.textContent.trim().slice(0, 30), lang: document.documentElement.lang, in_main: !!a.closest('main') && a.tagName !== 'MAIN',
          box: [Math.round(r.top), Math.round(r.bottom)], shown: r.width > 0 && r.top >= 0 && r.top + 16 <= innerHeight && r.left >= 0 && r.right <= innerWidth, reached: !!h && (h === a || a.contains(h))}; })(document.activeElement)"""
def skip(tab, origin):
    for page in sorted(p.relative_to(DIST).as_posix() for p in DIST.rglob("*.html")):
        for name, spec in (("desktop", DESK), ("phone", PHONE)):
            fresh(tab, spec, origin + "/" + page); time.sleep(0.3)
            key(tab, "Tab", 9); first = tab.js(FOCUS)
            key(tab, "Enter", 13, "\r"); time.sleep(0.3); landed = tab.js("document.activeElement.tagName.toLowerCase()")
            key(tab, "Tab", 9); time.sleep(0.3); then = tab.js(FOCUS)
            said = {"ar": "انتقل إلى المحتوى"}.get(first["lang"], "Skip to content")   # in the page's language
            record("skip", first["el"] == "a.skip" and first["text"] == said and first["shown"] and first["reached"] and landed == "main" and then["in_main"] and then["shown"] and then["reached"],
                   page=page, device=name, first=first, focus_after_enter=landed, next=then)


# a target's first words: clear of the header's foot, in the window, and what a pointer reaches there; its disclosure, if any, open
LANDED = """(t => { const r = t.getBoundingClientRect(), head = document.querySelector('header').getBoundingClientRect(), d = t.closest('details'),
  h = document.elementFromPoint(Math.max(0, Math.min(innerWidth - 1, r.left + 20)), Math.max(0, Math.min(innerHeight - 1, r.top + 8)));
  return {path: location.pathname, hash: location.hash, top: Math.round(r.top), header_foot: Math.round(head.bottom), open: d ? d.open : null,
          clear: r.top >= head.bottom - 0.5 && r.top + 16 <= innerHeight, reached: !!h && (h === t || t.contains(h))}; })(document.getElementById(%s))"""
def texts(tab, origin):
    for page, lands in (("/adii/", "/adii/"), ("/awc-os/", "/awc-os/"), ("/hidaa/", "/hidaa/"), ("/ar/adii.html", "/adii/"), ("/ar/awc-os.html", "/ar/awc-os.html"), ("/ar/hidaa.html", "/ar/hidaa.html")):
        for name, spec, touch in (("desktop", DESK, False), ("phone", PHONE, True)):
            fresh(tab, spec, origin + page); time.sleep(0.4)
            if not tab.js("!!document.querySelector('figcaption a')"):
                record("texts", False, page=page, device=name, link=None); continue
            tab.js("document.querySelector('figcaption a').scrollIntoView({block: 'center'})"); time.sleep(0.3)
            on = press(tab, "figcaption a", touch); time.sleep(1.2)
            seen = tab.js(LANDED % json.dumps("text"))
            record("texts", on and seen["path"] == lands and seen["hash"] == "#text" and seen["open"] is not False and seen["clear"] and seen["reached"], page=page, device=name, pressed=on, landed=seen)


def contents(tab, origin):
    for name, spec, touch in (("desktop", DESK, False), ("phone", PHONE, True)):
        for brief in ("/pages/brief.html", "/ar/brief.html"):
            fresh(tab, spec, origin + brief); time.sleep(0.3)
            ids = tab.js("[...document.querySelectorAll('.toc a')].filter(a => a.pathname === location.pathname && a.hash).map(a => a.hash.slice(1))")
            if not ids:
                record("contents", False, page=brief, device=name, links=0); continue
            rows = tab.js("[...document.querySelectorAll('.toc li')].map(li => [...new Set([...li.querySelectorAll('a')].map(a => Math.round(a.getBoundingClientRect().top)))].length)")
            record("contents", all(n == 1 for n in rows), page=brief, device=name, lines_per_group=rows)   # a group's links stand together
            broken = tab.js("[...document.querySelectorAll('main p [lang=en]')].filter(e => !/\\s/.test(e.textContent.trim()) && e.getClientRects().length > 1).map(e => e.textContent)")
            record("contents", not broken, page=brief, device=name, names_split_across_lines=broken)   # a Latin name kept whole: on the first build «AWC-OS» broke at its hyphen
            for i in ids:
                tab.js(f"scrollTo(0, 0); document.querySelector(\".toc a[href='#{i}']\").scrollIntoView({{block: 'nearest'}})"); time.sleep(0.2)   # as a visitor finds it
                on = press(tab, f".toc a[href='#{i}']", touch); time.sleep(0.6)
                seen = tab.js(LANDED.replace("(document.getElementById(%s))", "(document.getElementById(%s).querySelector('h2'))") % json.dumps(i))
                record("contents", on and seen["hash"] == "#" + i and seen["clear"] and seen["reached"], page=brief, device=name, section=i, pressed=on, landed=seen)
            away = tab.js("(a => a && a.pathname)([...document.querySelectorAll('.toc a')].find(a => a.pathname !== location.pathname))")
            if away:   # the Arabic overview's last word: the full brief, in English
                tab.js("scrollTo(0, 0)"); time.sleep(0.2)
                on = press(tab, f".toc a[href$='{away.rsplit('/', 1)[-1]}']", touch); ps.until(tab, f"location.pathname === {json.dumps(away)}", 5)
                record("contents", on and tab.js("location.pathname") == away, page=brief, device=name, section="the full brief", pressed=on, opened=tab.js("location.pathname"))


def targets(tab, origin):
    size = """(s => [...document.querySelectorAll(s)].filter(e => getComputedStyle(e).display !== 'none' && e.getClientRects().length).map(e => { const b = e.getBoundingClientRect(); return [e.textContent.trim().slice(0, 18), Math.round(b.width), Math.round(b.height)]; }).filter(t => t[1] < 24 || t[2] < 24))(%s)"""
    front = ".top, .solid, .plain, .route, .mail, .reel>div>*, body>footer a, .wordmark"
    room = ".top, .solid, .plain, .toc a, body>footer a, .wordmark"
    for spec in (DESK, PHONE):
        for path, what in (("/#principle", front), ("/ar/#principle", front), ("/contact.html", room), ("/ar/contact.html", room), ("/pages/brief.html", room), ("/ar/brief.html", room), ("/ar/privacy.html", room), ("/ar/terms.html", room), ("/pages/about.html", room), ("/ar/about.html", room), ("/adii/", room), ("/ar/adii.html", room)):
            fresh(tab, spec, origin + path)
            small = tab.js(size % json.dumps(what))
            record("targets", not small, page=path, width=spec[0], below_24=small)



def arabic(tab, origin):
    wrong = """(w => { const out = []; for (let n; n = w.nextNode();) { const e = n.parentElement, cs = getComputedStyle(e);
      if (!/[\\u0600-\\u06FF]/.test(n.textContent) || ['SCRIPT', 'STYLE'].includes(e.tagName)) continue;
      const isle = e.closest('[lang="ar"]'), block = isle && isle !== document.documentElement && !['SPAN', 'A'].includes(isle.tagName);
      const why = [parseFloat(cs.letterSpacing) ? 'spaced ' + cs.letterSpacing : '', cs.textTransform !== 'none' ? cs.textTransform : '',
                   block && !/\\bArabic\\b/.test(cs.fontFamily) ? 'face ' + cs.fontFamily : ''].filter(Boolean);
      if (why.length) out.push([n.textContent.trim().slice(0, 20), ...why]); } return out; })(document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT))"""
    for page in NAV_PAGES + ["404.html"]:
        fresh(tab, DESK, origin + "/" + page)
        found = tab.js(wrong)
        record("arabic", not found, page="/" + page, wrong=found)


def swap(tab, origin):
    head = "Math.round(document.querySelector('header').getBoundingClientRect().height)"
    for path in ("/", "/ar/", "/contact.html", "/ar/contact.html"):
        seen = {}
        for blocked in (False, True):
            tab.send("Network.setBlockedURLs", urls=["*.woff2"] if blocked else [])
            fresh(tab, (480, 800, 2, True), origin + path)
            tab.js("document.fonts.ready.then(() => 1)")
            for w in range(380, 416):
                view(tab, (w, 800, 2, True)); time.sleep(0.03)
                seen.setdefault(w, []).append(tab.js(head))
        tab.send("Network.setBlockedURLs", urls=[])
        moved = {w: hs for w, hs in seen.items() if hs[0] != hs[1]}
        record("swap", not moved, page=path, loaded_vs_fallback_px=moved)


# a page on paper (a browser's print, its Save as PDF), read under the print media type on a sheet's width: no header, skip link, film
# or scene control on it, nothing fixed or sticky (a fixed element prints on every sheet, over the words: until 2026-12-06 the bar and
# Skip to content did), the page's heading on show, and every word 4.5:1 on white, where no ground prints unless its element keeps it
PRINTED = """(() => { const rgb = c => c.match(/[\\d.]+/g).map(Number);
  const lum = c => { const [r, g, b] = c.slice(0, 3).map(v => { v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }); return .2126 * r + .7152 * g + .0722 * b; };
  const shown = e => { for (let a = e; a; a = a.parentElement) { const s = getComputedStyle(a); if (s.display === 'none' || s.visibility === 'hidden') return false; } return e.getClientRects().length > 0; };
  const ground = e => { for (let a = e; a; a = a.parentElement) { const s = getComputedStyle(a), g = rgb(s.backgroundColor); if (s.printColorAdjust === 'exact' && (g.length < 4 || g[3] === 1)) return g; } return [255, 255, 255]; };
  const ratio = e => { const g = ground(e), c = rgb(getComputedStyle(e).color), a = c.length > 3 ? c[3] : 1, l = [lum(g), lum(c.slice(0, 3).map((v, i) => v * a + g[i] * (1 - a)))]; return (Math.max(...l) + .05) / (Math.min(...l) + .05); };
  const name = e => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (typeof e.className === 'string' && e.className ? '.' + e.className.trim().split(/\\s+/)[0] : '');
  const all = [...document.querySelectorAll('body *')].filter(shown), h = document.querySelector('h1');
  return {pinned: [...new Set(all.filter(e => /fixed|sticky/.test(getComputedStyle(e).position)).map(name))],
          furniture: [...new Set(all.filter(e => e.matches('.skip, .bar, body > header, video, .reel')).map(name))],
          faint: [...new Set(all.filter(e => [...e.childNodes].some(n => n.nodeType === 3 && n.data.trim()) && ratio(e) < 4.5).map(name))],
          heading: !!h && shown(h) && getComputedStyle(h.parentElement).opacity === '1'}; })()"""
def printed(tab, origin):
    for page in sorted(p.relative_to(DIST).as_posix() for p in DIST.rglob("*.html")):
        fresh(tab, (718, 1000, 1, False), origin + "/" + page)   # A4 less a browser's default margins
        tab.send("Emulation.setEmulatedMedia", media="print"); time.sleep(0.2)
        seen = tab.js(PRINTED)
        tab.send("Emulation.setEmulatedMedia", media="")
        record("print", not (seen["pinned"] or seen["furniture"] or seen["faint"]) and seen["heading"], page=page, **seen)


httpd = ps.serve(DIST, 0)
origin = f"http://127.0.0.1:{httpd.server_address[1]}"
with tempfile.TemporaryDirectory() as profile:
    proc, _, url = ps.chrome(profile)
    tab = ps.Tab(url)
    for step in (paint, opening, stop, route, read, plates, anchor, bar, nav, edges, contact, layout, clear, lines, skip, texts, contents, targets, arabic, swap, printed):
        step(tab, origin)
    proc.terminate(); proc.wait()
lean(origin)
slow(origin)
httpd.shutdown()
OUT.mkdir(parents=True, exist_ok=True)
build = re.search(r'name="build-hash" content="(\w+)"', (DIST / "index.html").read_text(encoding="utf-8"))[1]
(OUT / "arrival.json").write_text(json.dumps({"artifact_build": build, "result": "PASS" if ok else "FAIL", "rows": rows}, indent=1, ensure_ascii=False), encoding="utf-8")
print(("PASS" if ok else "FAIL") + f": build {build}, {len(rows)} rows, {sum(not r['pass'] for r in rows)} failed")
sys.exit(0 if ok else 1)
