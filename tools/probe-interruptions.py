"""Visitor tasks interrupted mid-action. Run: .venv/bin/python tools/probe-interruptions.py dist report.json

Fresh Chrome profile and loopback only. The film cases control the order of play() settlements.
The offline cases disconnect the origin after the real service worker has taken control.
No email, clipboard contents, or browser profile from the host are used.
"""
import argparse
import datetime
import importlib.util
import itertools
import json
import re
import socket
import tempfile
import threading
import time
import urllib.request
from functools import partial
from pathlib import Path

spec = importlib.util.spec_from_file_location("settle", Path(__file__).with_name("probe-settle.py"))
browser = importlib.util.module_from_spec(spec)
spec.loader.exec_module(browser)


class Files(browser.Files):
    def do_GET(self):
        if self.server.disconnected:
            self.connection.shutdown(socket.SHUT_RDWR)
            self.close_connection = True
            return
        super().do_GET()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dist", type=Path)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    stamp = re.search(r'name="build-hash" content="([0-9A-F]+)"', (args.dist / "index.html").read_text())[1]
    rows = []
    server = browser.ThreadingHTTPServer(("127.0.0.1", 0), partial(Files, directory=str(args.dist.resolve())))
    server.disconnected = False
    server.block_on_close = False
    threading.Thread(target=server.serve_forever, daemon=True).start()
    origin = f"http://127.0.0.1:{server.server_port}"

    def check(case, path, expected, actual):
        rows.append(dict(case=case, path=path, expected=expected, actual=actual, passed=actual == expected))

    try:
        with tempfile.TemporaryDirectory() as profile:
            proc, port, ws = browser.chrome(profile)
            try:
                tab = browser.Tab(ws)
                version = tab.send("Browser.getVersion")["product"]
                tab.load(origin + "/contact.html")
                tab.js("""Promise.all([caches.open('independent-reader').then(c=>c.put('bookmark',new Response('saved'))),
                    caches.open('cytherai-substrate-0000000000000000')])""")
                for path in ("/", "/ar/"):
                    scene = f"/film/scene-{'ar' if path == '/ar/' else 'en'}-phone"   # the upright composition, in the page's language
                    wide = scene.replace("phone", "desktop")                            # and the one for a window on its side
                    tab.emulate(390, 844, 1, True, True)
                    # Three starts, with Stop between them. Settle the three play promises in all six
                    # orders with all eight success/failure combinations, using the real page controls.
                    for order in itertools.permutations(range(3)):
                        for results in itertools.product(("resolve", "reject"), repeat=3):
                            tab.load(origin + path)
                            tab.js("""window.attempts = [];
                                document.querySelector('video').play = () => new Promise((resolve,reject) =>
                                    attempts.push({resolve,reject}));
                                const control = document.querySelector('#replay');
                                control.focus();
                                for (let i=0;i<5;i++) control.click();""")
                            states = []
                            expected = []
                            latest = "film"
                            for i in order:
                                tab.js(f"attempts[{i}].{results[i]}()")
                                if i == 2 and results[i] == "reject":
                                    latest = "still"
                                expected.append(latest)
                                states.append(tab.js("document.body.dataset.state"))
                            tab.js("if (document.body.dataset.state === 'film') control.click()")
                            expected.extend([results[2] == "resolve", "replay"])
                            states.extend(tab.js("[control.textContent !== control.dataset.play,document.activeElement.id]"))
                            check(f"play order {order} outcomes {results}", path, expected, states)

                    tab.load(origin + path)
                    tab.js("""const control=document.querySelector('#replay');
                        document.querySelector('video').play=()=>new Promise(()=>{}); control.click()""")
                    browser.until(tab, "document.body.dataset.state === 'still'", 8)
                    check("unstarted attempt times out", path, "still", tab.js("document.body.dataset.state"))

                    # The page opens still here (reduced motion). Play, Stop: the stop is waiting for its decoded still. Play
                    # again, then deliver the old decode: the playing film keeps its source (until 2026-12-03 a phone was turned
                    # before the second play, Nightfall having a film for each way up).
                    tab.load(origin + path)
                    tab.js("""window.framesWaiting=[];
                        HTMLImageElement.prototype.decode = () => new Promise(r=>framesWaiting.push(r));
                        const button=document.querySelector('#replay');
                        button.click(); button.click(); button.click(); framesWaiting.forEach(done=>done())""")
                    time.sleep(.25)
                    check("play again before the stopped frame decodes", path, [True, "film"],
                          tab.js(f"[document.querySelector('video').src.endsWith('{scene}.mp4'),document.body.dataset.state]"))
                    # The same, the phone turned before the second play: the scene composed for the window as it now is plays,
                    # not the one it was stopped in (until 2026-12-06 the upright scene played on in a window on its side).
                    tab.load(origin + path)
                    tab.js("""window.framesWaiting=[];
                        HTMLImageElement.prototype.decode = () => new Promise(r=>framesWaiting.push(r));
                        const button=document.querySelector('#replay'); button.click(); button.click()""")
                    tab.emulate(844, 390, 1, True, True)
                    time.sleep(.25)
                    tab.js("button.click(); framesWaiting.forEach(done=>done())")
                    time.sleep(.25)
                    check("turned, then played before the stopped frame decodes", path, [True, "film"],
                          tab.js(f"[document.querySelector('video').src.endsWith('{wide}.mp4'),document.body.dataset.state]"))
                    tab.emulate(390, 844, 1, True, False)
                    tab.load(origin + path)
                    browser.until(tab, "document.querySelector('video').currentTime > 0", 4)
                    check("real playback started", path, True, tab.js("document.querySelector('video').currentTime > 0"))
                    tab.emulate(844, 390, 1, True, False)
                    browser.until(tab, "!document.querySelector('video').hasAttribute('src')", 4)
                    check("turned during playback", path, ["still", True, False], tab.js(f"""[document.body.dataset.state,
                        document.querySelector('video').poster.endsWith('{wide}.jpg'),document.querySelector('video').hasAttribute('src')]"""))
                    tab.emulate(390, 844, 1, True, False)
                    tab.load(origin + path)
                    browser.until(tab, "document.querySelector('video').currentTime > 0", 4)
                    tab.send("Emulation.setEmulatedMedia", features=[dict(name="prefers-reduced-motion", value="reduce")])
                    time.sleep(.25)
                    check("motion preference changed during playback", path, ["still", True],
                          tab.js("[document.body.dataset.state,document.querySelector('video').paused]"))

                    tab.emulate(390, 844, 1, True, False)   # motion allowed again: reduced, the page is still whatever is blocked
                    tab.send("Network.setBypassServiceWorker", bypass=True)
                    tab.send("Network.setCacheDisabled", cacheDisabled=True)
                    tab.send("Network.setBlockedURLs", urls=["*scene-*.mp4"])
                    tab.load(origin + path)
                    browser.until(tab, "!document.querySelector('video').hasAttribute('src')", 4)
                    check("film unavailable", path, ["still", True, False, True], tab.js(f"""[document.body.dataset.state,
                        document.querySelector('video').poster.endsWith('{scene}.jpg'),document.querySelector('video').hasAttribute('src'),
                        document.querySelector('#replay').textContent === document.querySelector('#replay').dataset.play]"""))
                    tab.send("Network.setBlockedURLs", urls=["*film.js*"])
                    tab.load(origin + path)
                    check("film script unavailable", path, [True, True], tab.js(f"""[
                        getComputedStyle(document.getElementById('film')).backgroundImage.includes('{scene}-open.jpg'),
                        document.elementFromPoint(...(()=>{{let r=document.querySelector('.landing .solid').getBoundingClientRect();
                            return [r.x+r.width/2,r.y+r.height/2]}})()) === document.querySelector('.landing .solid')]"""))
                    tab.send("Network.setBlockedURLs", urls=[])
                    tab.send("Network.setCacheDisabled", cacheDisabled=False)
                    tab.send("Network.setBypassServiceWorker", bypass=False)

                for path, other in (("/contact.html","/ar/contact.html"),("/ar/contact.html","/contact.html")):
                    tab.load(origin + path)
                    tab.js("""const field=document.querySelector('#never');field.focus();""")
                    marker = "مراجعة · B-17"
                    tab.send("Input.insertText", text=marker)
                    tab.js("document.querySelector('header [hreflang]').closest('nav').querySelector('a[lang][hreflang]').click()")
                    browser.until(tab, f"location.pathname === '{other}'", 3)
                    check("language destination", path, other, tab.js("location.pathname"))
                    tab.js("history.back()")
                    browser.until(tab, f"location.pathname === '{path}' && !!document.querySelector('#never')", 3)
                    check("Back restores both field and draft", path, [marker, True],
                          tab.js(f"[document.querySelector('#never').value,new URL(document.querySelector('#write').href).searchParams.get('body').includes({json.dumps(marker)})]"))
                    for mode in ("denied", "unavailable"):
                        clipboard = "{writeText:()=>Promise.reject(new Error('Denied'))}" if mode == "denied" else "undefined"
                        shim = tab.send("Page.addScriptToEvaluateOnNewDocument",
                                        source="Object.defineProperty(navigator,'clipboard',{value:" + clipboard + "})")
                        tab.load(origin + path)
                        tab.send("Page.removeScriptToEvaluateOnNewDocument", identifier=shim["identifier"])
                        tab.js("document.querySelector('#never').focus()")
                        tab.send("Input.insertText", text=marker)
                        tab.js("const copy=document.querySelector('#copy'); if(copy.getClientRects().length) copy.click()")
                        draft = tab.js("""(()=>{
                            const e=document.activeElement;
                            return e.tagName==='TEXTAREA' && e.readOnly && e.selectionStart===0 &&
                                e.selectionEnd===e.value.length ? e.value : null})()""")
                        fields = tab.js("""(()=>{const url=new URL(document.querySelector('#write').href);
                            return [url.pathname,url.searchParams.get('subject'),url.searchParams.get('body')]})()""")
                        address, subject, body = fields
                        headers = ("To", "Subject") if path == "/contact.html" else ("إلى", "الموضوع")
                        expected = f"{headers[0]}: {address}\n{headers[1]}: {subject}\n\n{body}"
                        check(f"{mode} clipboard leaves complete draft selected", path, expected, draft)

                # A link opened in a tab that is not showing: the scene waits for its visitor and plays when the tab is first shown.
                # Chrome starts no film without sound in a hidden tab, which until 2026-12-06 left the page still, on Play scene,
                # before anyone had seen it.
                tab.emulate(1280, 800, 1, False, False)
                devtools = f"http://127.0.0.1:{port}/json/"
                front = json.load(urllib.request.urlopen(urllib.request.Request(devtools + "new?about:blank", method="PUT")))
                mine = next(t["id"] for t in json.load(urllib.request.urlopen(devtools + "list")) if t["type"] == "page" and t["id"] != front["id"])
                tab.load(origin + "/")
                time.sleep(1.5)   # Chrome's refusal came within a second of the load
                waiting = tab.js("""[document.visibilityState,document.body.dataset.state,document.querySelector('video').hasAttribute('src'),
                    document.querySelector('video').poster.endsWith('/film/scene-en-desktop-open.jpg')]""")
                urllib.request.urlopen(devtools + "activate/" + mine).read()
                browser.until(tab, "document.querySelector('video').currentTime > 0", 4)
                check("opened in a tab that is not showing", "/", [["hidden", "film", False, True], "visible", "film", True],
                      [waiting] + tab.js("[document.visibilityState,document.body.dataset.state,document.querySelector('video').currentTime > 0]"))
                urllib.request.urlopen(devtools + "close/" + front["id"]).read()

                tab.emulate(390, 844, 1, True, True)
                tab.load(origin + "/")
                browser.until(tab, "!!navigator.serviceWorker.controller", 8)
                check("offline reader already controlled", "/", True, tab.js("!!navigator.serviceWorker.controller"))
                check("activation preserves unrelated reader cache", "/", "saved",
                      tab.js("caches.match('bookmark',{cacheName:'independent-reader'}).then(r=>r ? r.text() : null)"))
                check("activation retires previous site cache", "/", False,
                      tab.js("caches.has('cytherai-substrate-0000000000000000')"))
                server.disconnected = True
                for path in ("/contact.html", "/ar/contact.html", "/pages/brief.html"):
                    for suffix in ("", "?utm_source=reader#main"):
                        tab.load(origin + path + suffix)
                        check("saved document after disconnection", path + suffix, stamp,
                              tab.js("document.querySelector('meta[name=build-hash]')?.content || null"))
                tab.load(origin + "/missing-reader-page.html?utm_source=reader")
                check("unknown offline URL stays missing", "/missing-reader-page.html", False,
                      tab.js("!!document.querySelector('meta[name=build-hash]')"))
            finally:
                proc.terminate()
                proc.wait()
    finally:
        server.shutdown()
        server.server_close()
    args.report.write_text(json.dumps(dict(build=stamp, chrome=version, observed_at=datetime.date.today().isoformat(), rows=rows), indent=2, ensure_ascii=False) + "\n")
    for row in rows:
        if not row["passed"]:
            if not row["case"].startswith("play order"):
                print(row["case"], row["path"], repr(row["actual"]))
    print(sum(r["passed"] for r in rows), "of", len(rows), "passed on", stamp)
    return int(any(not r["passed"] for r in rows))


if __name__ == "__main__":
    raise SystemExit(main())
