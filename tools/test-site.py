#!/usr/bin/env python3
"""Zero-dependency integration tests for the shipped static-site contract.

These tests cover the recent cross-page and release-integration changes that
cannot be exercised by the pure jsc suites: navigation completeness, local
resource closure, module order, SRI/build identity, deploy/service-worker
parity, CSP script posture, and manifest icon integrity.

Run: python3 tools/test-site.py
"""

from __future__ import annotations

import base64
import copy
import hashlib
import importlib.util
import json
import posixpath
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[1]
INTEGRITY_SCRIPT = (ROOT / "generate-integrity.sh").read_text(encoding="utf-8")
SW_SOURCE = (ROOT / "sw.js").read_text(encoding="utf-8")

sys.dont_write_bytecode = True
_SPEC = importlib.util.spec_from_file_location("vaic_validate", ROOT / "tools/vaic_validate.py")
assert _SPEC and _SPEC.loader
VAIC = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(VAIC)


def shell_list(source: str, name: str) -> list[str]:
    match = re.search(rf"^{re.escape(name)}=\"(.*?)\"", source, re.MULTILINE | re.DOTALL)
    if not match:
        raise AssertionError(f"{name} list not found")
    return match.group(1).split()


RESOURCES = shell_list(INTEGRITY_SCRIPT, "RESOURCES")
NAMED = shell_list(INTEGRITY_SCRIPT, "NAMED")   # named by their bytes (?v=) with no integrity attribute: the logo
# the deployable set is DECLARED ONCE and read here, by deploy.sh, by generate-integrity.sh (its pages) and by
# the artifact identity in tools/vaic_validate.py — never transcribed a second time: a page added to deploy.paths
# is stamped and held to every per-page law below, because no second list exists for it to be missing from
DEPLOY_FILES = [line.strip() for line in
                (ROOT / "deploy.paths").read_text(encoding="utf-8").splitlines() if line.strip()]
DEPLOYED = set(DEPLOY_FILES)
HTML_FILES = [path for path in DEPLOY_FILES if path.endswith(".html")]
# the link-preview cards the site renders itself, each from a composition in tools/ (the English card is the identity kit's own image since 2026-11-23)
CARDS = ["tools/og-card-ar.html", "tools/og-card-flat.html", "tools/og-card-flat-ar.html"]
HOST = (ROOT / "CNAME").read_text(encoding="utf-8").strip()
# the register rules in CLAUDE.md: the retired gold register, the document register (any document number: the brief's
# DOC-2026-002 retired with the cold-paper pages, 2026-10-21), fake meters and the retired
# ledger's vocabulary may not reach a served file
BANNED = re.compile(r"--brass|--gold|DOC-20\d\d-\d{3}|CONDUCT RECEIPT|[Aa]ppend-only|1e-12|−\d+\s?M\b")
# ADII keeps every URL its first publication served but the team's CVs (withdrawn by the owner, 2026-10-30); AWC-OS ships its room and its films with their
# posters — not the live-MVP tunnel redirect, not the competition deck (the cancelled Alinma plan, withdrawn 2026-10-19 to
# backup/awc-os-v1/), and not the gateway's language toggle, retired with it to backup/before-rooms/awc-os/ (2026-10-21);
# CytherCAD's record is a page of its own
# the rooms: the pages a visitor reaches from the front door, drawn with css/room.css (2026-10-21)
ROOMS = ("adii/index.html", "ar/adii.html", "awc-os/index.html", "ar/awc-os.html", "cythercad/index.html", "ar/cythercad.html",
         "hidaa/index.html", "ar/hidaa.html",
         "contact.html", "ar/contact.html", "pages/brief.html", "pages/privacy.html", "pages/security.html", "pages/terms.html",
         "ar/privacy.html", "ar/terms.html", "pages/about.html", "ar/about.html", "ar/brief.html", "404.html")
# each evidence room and the front door it returns to
EVIDENCE = (("adii/index.html", "index.html"), ("ar/adii.html", "ar/index.html"), ("awc-os/index.html", "index.html"),
            ("ar/awc-os.html", "ar/index.html"), ("cythercad/index.html", "index.html"), ("ar/cythercad.html", "ar/index.html"),
            ("hidaa/index.html", "index.html"), ("ar/hidaa.html", "ar/index.html"))
REVIEWED_PUBLICATION = {
    "adii/": {"adii/index.html", "adii/favicon.svg", "adii/fonts/OFL.txt", "adii/fonts/ibm-plex-mono-400.woff2",
              "adii/fonts/newsreader-variable.woff2", "adii/fonts/public-sans-variable.woff2", "adii/poster.jpg",
              # the three faces' Latin Extended subsets (2026-11-30: the Ā of HIDĀ), beside the subsets they extend
              "adii/fonts/ibm-plex-mono-400-ext.woff2", "adii/fonts/newsreader-variable-ext.woff2", "adii/fonts/public-sans-variable-ext.woff2",
              "adii/replay.mp4"},
    "awc-os/": {"awc-os/index.html", "awc-os/media/AWC_OS_film_ar.mp4", "awc-os/media/AWC_OS_film_en.mp4",
                "awc-os/media/poster-ar.jpg", "awc-os/media/poster-en.jpg"},
    "cythercad/": {"cythercad/index.html"},
    # HIDĀ (2026-11-30): its room, the launch film (the film kit's out/hidaa_launch.mp4 at 720 by 900) and the film's first frame
    "hidaa/": {"hidaa/index.html", "hidaa/media/hidaa-film.mp4", "hidaa/media/poster.jpg"},
    # Both looked flat (2026-10-25): its page, its sequence in both orientations and the stills that stand in for it
    # (tools/render-flat.py, tools/encode-flat.py)
    "flat/": {"flat/index.html", "flat/media/flat-landscape.mp4", "flat/media/flat-portrait.mp4", "flat/media/plate.json",
              *(f"flat/media/still-{n}-{o}.jpg" for n in ("open", "lines", "rings", "both") for o in ("landscape", "portrait")),
              *(f"flat/media/plate-{r:03d}.jpg" for r in (0, 25, 50, 75, 100))},
}


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.tags: list[tuple[str, dict[str, str]]] = []
        self.ids: set[str] = set()
        self.nav_links: list[tuple[str, dict[str, str]]] = []
        self.styles: list[str] = []      # the text of each <style>, whose url()s are fetched too
        self._in_nav = False
        self._in_style = False
        self._anchor_attrs: dict[str, str] | None = None
        self._anchor_text: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = {key: value or "" for key, value in attrs}
        self.tags.append((tag, values))
        self._in_style = tag == "style"
        if values.get("id"):
            self.ids.add(values["id"])
        if tag == "nav" and "nav" in values.get("class", "").split():
            self._in_nav = True
        if tag == "a" and self._in_nav:
            self._anchor_attrs = values
            self._anchor_text = []

    def handle_data(self, data: str) -> None:
        if self._in_style:
            self.styles.append(data)
        if self._anchor_attrs is not None:
            self._anchor_text.append(data)

    def handle_endtag(self, tag: str) -> None:
        self._in_style = False
        if tag == "a" and self._anchor_attrs is not None:
            text = " ".join("".join(self._anchor_text).split())
            self.nav_links.append((text, self._anchor_attrs))
            self._anchor_attrs = None
            self._anchor_text = []
        if tag == "nav":
            self._in_nav = False


def parse_page(relative: str) -> PageParser:
    parser = PageParser()
    parser.feed((ROOT / relative).read_text(encoding="utf-8"))
    return parser


def local_target(page: str, raw_url: str) -> str | None:
    """The served path a same-origin URL on `page` names, resolved as a browser resolves it (a directory serves
    its index; ".." stops at the site's root), or None for another origin. Judged against deploy.paths, never
    against the source tree: a file in the repository that is not shipped 404s in production."""
    parts = urlsplit(raw_url)
    if parts.scheme or parts.netloc:
        return None
    if not parts.path:
        return page
    resolved = posixpath.normpath(posixpath.join("/" + posixpath.dirname(page), parts.path))
    if parts.path.endswith("/"):
        resolved = posixpath.join(resolved, "index.html")
    return resolved.lstrip("/")


def references(page: str) -> list[tuple[str, str]]:
    """(kind, url) for every URL `page` names: "fetch" for what a browser requests on its own (src, poster,
    data-src, srcset, a <link> other than alternate or canonical, a url() in its <style>), "link" for what a
    reader follows (<a>, alternate, canonical), "site" for the absolute URLs it gives others (og:url, og:image)."""
    parsed = parse_page(page)
    found = []
    for tag, attrs in parsed.tags:
        found += [("fetch", attrs[key]) for key in ("src", "poster", "data-src") if attrs.get(key)]
        found += [("fetch", item.split()[0]) for item in attrs.get("srcset", "").split(",") if item.strip()]
        if tag == "link" and attrs.get("href"):
            found.append(("link" if set(attrs.get("rel", "").split()) & {"alternate", "canonical"} else "fetch", attrs["href"]))
        if tag == "a" and attrs.get("href") and not attrs["href"].startswith("#"):
            found.append(("link", attrs["href"]))
        if tag == "meta" and attrs.get("property") in ("og:url", "og:image"):
            found.append(("site", attrs["content"]))
    found += [("fetch", url) for style in parsed.styles for url in css_urls(style)]
    return found


def css_urls(css: str) -> list[str]:
    return [m.group(2) for m in re.finditer(r"""url\((['"]?)([^'")]+)\1\)""", css) if not m.group(2).startswith("data:")]


def image_size(data: bytes) -> tuple[str, str, str]:
    """(width, height, type) as a page declares them, read from a PNG's header or a JPEG's frame marker."""
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        width, height = struct.unpack(">II", data[16:24])
        return str(width), str(height), "image/png"
    i = 2
    while data[i] == 0xFF:
        marker, length = data[i + 1], struct.unpack(">H", data[i + 2:i + 4])[0]
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height, width = struct.unpack(">HH", data[i + 5:i + 9])
            return str(width), str(height), "image/jpeg"
        i += 2 + length
    raise ValueError("neither a PNG nor a JPEG with a frame marker")


def wcag(a: str, b: str) -> float:
    """WCAG 2.1 contrast of two #rrggbb colours"""
    def rel(h):
        f = [(v / 255) / 12.92 if v / 255 <= 0.03928 else ((v / 255 + 0.055) / 1.055) ** 2.4
             for v in (int(h[k:k + 2], 16) for k in (1, 3, 5))]
        return 0.2126 * f[0] + 0.7152 * f[1] + 0.0722 * f[2]
    la, lb = rel(a), rel(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def sri_for(relative: str) -> str:
    digest = hashlib.sha384((ROOT / relative).read_bytes()).digest()
    return "sha384-" + base64.b64encode(digest).decode("ascii")


class SiteContractTests(unittest.TestCase):
    maxDiff = None

    def test_every_footer_names_the_site_and_marks_the_current_page(self) -> None:
        """Every page ends with the same way round the site (it replaced the cold-paper pages' bar, which retired with them
        to backup/cold-paper-v1/ on 2026-10-21): its footer links the brief, the security page, and the About, contact, privacy
        and terms pages in its own language (Arabic privacy and terms since 2026-11-06), and marks the one it is."""
        site = ("pages/about.html", "pages/brief.html", "contact.html", "pages/security.html", "pages/privacy.html", "pages/terms.html")
        arabic = {"pages/about.html": "ar/about.html", "pages/brief.html": "ar/brief.html", "contact.html": "ar/contact.html", "pages/privacy.html": "ar/privacy.html", "pages/terms.html": "ar/terms.html"}
        for page in HTML_FILES:
            with self.subTest(page=page):
                footer = re.search(r"<footer[^>]*>(.*?)</footer>", (ROOT / page).read_text(encoding="utf-8"), re.S).group(1)
                links = re.findall(r'<a href="([^"]+)"([^>]*)>', footer)
                if page == "404.html":   # served at any depth, so every URL it names is absolute
                    self.assertTrue(all(href.startswith("/") for href, _ in links), links)
                expected = sorted(arabic.get(p, p) if page.startswith("ar/") else p for p in site)
                self.assertEqual(sorted(local_target(page, href) for href, _ in links), expected)
                marked = [local_target(page, href) for href, rest in links if 'aria-current="page"' in rest]
                self.assertEqual(marked, [page] if page in expected else [])

    def test_every_page_reference_resolves_into_the_shipped_set_and_nothing_is_fetched_elsewhere(self) -> None:
        """Zero external requests, ever: everything a page or a stylesheet makes the browser fetch is a shipped file
        of this origin. A link a reader follows may leave the site; one that stays must land on a shipped file, and on
        an element of it when it names one (the front door's route to ADII's recorded run is adii/#run), as must the
        absolute URLs a page gives others (its og:url and og:image name this host)."""
        for page in HTML_FILES:
            for kind, url in references(page):
                parts = urlsplit(url)
                if kind == "fetch":
                    self.assertFalse(parts.scheme or parts.netloc, f"{page} fetches {url} from another origin")
                if kind == "site":
                    self.assertEqual((parts.scheme, parts.netloc), ("https", HOST), f"{page}: {url}")
                if parts.netloc == HOST or not (parts.scheme or parts.netloc):
                    target = local_target(page, parts.path if parts.netloc else url)
                    self.assertIn(target, DEPLOYED, f"{page}: {url} names a file that is not shipped")
                    if parts.fragment and target.endswith(".html"):
                        self.assertIn(parts.fragment, {a.get("id") for t, a in parse_page(target).tags}, f"{page}: {url}")
        for sheet in (p for p in DEPLOY_FILES if p.endswith(".css")):
            for url in css_urls((ROOT / sheet).read_text(encoding="utf-8")):
                self.assertIn(local_target(sheet, url), DEPLOYED, f"{sheet}: url({url})")

    def test_every_page_pins_a_least_privilege_csp(self) -> None:
        """Each page's CSP admits its own origin and nothing else (no data: image, which no page names, though 22 admitted
        one until the audit of 2026-10-29 was acted on; no inline style since the cold-paper pages retired, 2026-10-21), and
        its script-src is exactly what the page runs: 'self' if it loads same-origin scripts, a hash per inline
        script, 'none' if it runs nothing. A widened policy ('unsafe-inline' scripts, a scheme, a host) fails. The one
        connections pages make are Both looked flat's to its own sequence, which js/flat.js downloads whole and plays from
        memory (connect-src 'self', media-src blob:): asked of the video element, a paused clip's download is the
        browser's to defer, and Chrome left one short of its end for good (2026-10-22). Every other page connects nowhere
        (the front doors until 2026-11-25, to their passage: backup/passage-v1/)."""
        for page in HTML_FILES:
            parsed = parse_page(page)
            csps = [a["content"] for t, a in parsed.tags if t == "meta" and a.get("http-equiv") == "Content-Security-Policy"]
            self.assertEqual(len(csps), 1, page)
            policy = {d.split()[0]: d.split()[1:] for d in csps[0].split(";") if d.strip()}
            source = (ROOT / page).read_text(encoding="utf-8")
            inline = re.findall(r"<script>(.*?)</script>", source, re.S)
            script = (["'self'"] if any(t == "script" and a.get("src") for t, a in parsed.tags) else []) + \
                ["'sha256-%s'" % base64.b64encode(hashlib.sha256(body.encode("utf-8")).digest()).decode() for body in inline]
            self.assertEqual(policy.get("script-src"), script or ["'none'"], page)
            film = any(t == "script" and (a.get("src") or "").split("?")[0].endswith("js/flat.js") for t, a in parsed.tags)
            for directive, expected in (("default-src", ["'self'"]), ("object-src", ["'none'"]), ("base-uri", ["'self'"]),
                                        ("connect-src", ["'self'"] if film else ["'none'"]), ("frame-src", ["'none'"])):
                self.assertEqual(policy.get(directive), expected, f"{page} {directive}")
            extra = {"script-src": set(script), "media-src": {"blob:"} if film else set()}
            for directive, sources in policy.items():
                self.assertLessEqual(set(sources), {"'self'", "'none'"} | extra.get(directive, set()), f"{page} {directive}")

    def test_the_privacy_policy_names_exactly_what_the_site_stores(self) -> None:
        """From light mode's release (2026-10-14) to 2026-10-18 the policy described a retired build's sessionStorage
        key and omitted the localStorage key the front door writes. Every key a served script stores is
        named in the policy with its storage, and a storage no served script uses is not described there. Since light
        mode retired (2026-10-20) no served script stores anything."""
        found = lambda text: set(re.findall(r'\b(localStorage|sessionStorage)\.(?:get|set|remove)Item\("([^"]+)"', text))
        self.assertEqual(found('try { chosen = localStorage.getItem("theme"); }'), {("localStorage", "theme")}, "the scan has teeth")
        stored = set()
        for path in DEPLOY_FILES:
            if path.endswith((".js", ".html")):
                stored |= found((ROOT / path).read_text(encoding="utf-8"))
        for page in ("pages/privacy.html", "ar/privacy.html"):
            policy = (ROOT / page).read_text(encoding="utf-8")
            for storage, key in stored:
                self.assertIn(f"<b>{key}</b>", policy, key)
                self.assertIn(storage, policy, storage)
            for storage in {"localStorage", "sessionStorage"} - {s for s, _ in stored}:
                self.assertNotIn(storage, policy, storage)

    def test_the_legal_pages_say_the_same_in_both_languages(self) -> None:
        """Arabic privacy and terms (2026-11-06) are the English pages in Arabic, not a summary of them: the same headings,
        paragraphs and list items in the same order, the same numbers (dates, sections, retention) in the same order, the same
        addresses, and the same named providers, so one cannot be disclosed in one language and not in the other. No Latin word
        reaches the Arabic that the English does not have. Whether the Arabic says the same thing in words a lawyer would accept
        is not something a test can hold (docs/operations.md)."""
        providers = ("GitHub Pages", "Gmail", "Outlook", "Cloudflare", "PGP")
        def read(page):
            article = re.search(r'<article class="legal">(.*?)</article>', (ROOT / page).read_text(encoding="utf-8"), re.S).group(1)
            text = re.sub(r"<[^>]+>", " ", article)
            return (re.findall(r"<(h1|h2|p|ul|li)\b", article), re.findall(r"\d+", text),
                    re.findall(r'href="mailto:([^"]+)"', article), text)
        for en, ar in (("pages/privacy.html", "ar/privacy.html"), ("pages/terms.html", "ar/terms.html")):
            with self.subTest(page=ar):
                (eshape, enumbers, email, etext), (ashape, anumbers, amail, atext) = read(en), read(ar)
                self.assertEqual(ashape, eshape, "the same blocks in the same order")
                self.assertEqual(anumbers, enumbers, "the same numbers in the same order")
                self.assertEqual(amail, email, "the same addresses")
                for name in providers:
                    self.assertEqual(name in atext, name in etext, name)
                latin = lambda t: {w.lower() for w in re.findall(r"[A-Za-z]+", t)}
                self.assertLessEqual(latin(atext), latin(etext), "a Latin word the English does not have")

    def test_no_served_file_carries_a_retired_register(self) -> None:
        """CLAUDE.md's register rules, which nothing grepped until 2026-10-18."""
        for path in DEPLOY_FILES:
            if path.endswith((".html", ".css", ".js", ".webmanifest", ".svg", ".txt")):
                found = BANNED.findall((ROOT / path).read_text(encoding="utf-8"))
                self.assertEqual(found, [], path)
        self.assertTrue(BANNED.search("color:var(--brass)") and BANNED.search("−540 M"), "the pattern has teeth")

    def test_homepage_module_order_and_script_posture(self) -> None:
        # each front door reads no module and runs one script: the film and the worker are
        # js/film.js, deferred (js/theme.js retired with light mode, 2026-10-20). Their CSP forbids inline script.
        for page, up in (("index.html", ""), ("ar/index.html", "../")):
            # (the Organization block is data, which no browser runs and script-src does not govern)
            scripts = [attrs for tag, attrs in parse_page(page).tags if tag == "script" and attrs.get("type") != "application/ld+json"]
            self.assertEqual([urlsplit(attrs.get("src")).path for attrs in scripts], [up + "js/film.js"], page)
            self.assertEqual([attrs.get("defer") for attrs in scripts], [""], page)

        for page in ("contact.html", "ar/contact.html"):
            contact_scripts = [attrs for tag, attrs in parse_page(page).tags if tag == "script"]
            self.assertEqual(len(contact_scripts), 1, page)
            self.assertFalse(contact_scripts[0].get("src"), f"{page} keeps exactly one inline form script")

        for page in ("pages/brief.html", "pages/privacy.html", "pages/security.html", "pages/terms.html", "ar/privacy.html", "ar/terms.html"):
            self.assertFalse([attrs for tag, attrs in parse_page(page).tags if tag == "script"], page)

    def test_sri_build_hash_and_cache_identity_are_exact(self) -> None:
        expected_sri = {resource: sri_for(resource) for resource in RESOURCES}
        referenced: set[str] = set()
        for page in HTML_FILES:
            parsed = parse_page(page)
            for tag, attrs in parsed.tags:
                raw_url = attrs.get("src") if tag == "script" else attrs.get("href") if tag == "link" else None
                if not raw_url:
                    continue
                relative = local_target(page, raw_url)
                if relative in expected_sri:
                    referenced.add(relative)
                    self.assertEqual(attrs.get("integrity"), expected_sri[relative], f"{page}: {relative}")
                    self.assertEqual(attrs.get("crossorigin"), "anonymous", f"{page}: {relative}")
        self.assertEqual(referenced, set(RESOURCES))

        build_hash = VAIC.build_identity(ROOT)
        for page in HTML_FILES:
            metas = [attrs for tag, attrs in parse_page(page).tags
                     if tag == "meta" and attrs.get("name") == "build-hash"]
            self.assertEqual([attrs.get("content") for attrs in metas], [build_hash], page)
        cache = re.search(r"var CACHE = 'cytherai-substrate-([0-9A-F]+)(?:-r\d+)?'", SW_SOURCE)
        self.assertIsNotNone(cache)
        self.assertEqual(cache.group(1), build_hash)

    def test_every_module_url_names_its_bytes(self) -> None:
        """A worker answers from its cache by URL. When a page its build never cached (the Arabic front door, on its first
        visit) came new from the network, an English-only build's worker answered its stylesheet and script with the old
        bytes, which the page's integrity refused: no style, Times, 1288 px wide at 390 (docs/deploy.md §5r). So every
        integrity-checked URL names its bytes (?v= the first 12 hex of their SHA-256), in the pages and in the precache
        alike, and no older worker has ever cached a newer one. So does what a page requests with no integrity attribute
        (NAMED: the logo, an <img>), its URL checked where it is drawn (test_every_mark_is_the_computed_one)."""
        version = {r: "v=" + hashlib.sha256((ROOT / r).read_bytes()).hexdigest()[:12] for r in RESOURCES + NAMED}
        for page in HTML_FILES:
            for tag, attrs in parse_page(page).tags:
                raw = attrs.get("src") if tag == "script" else attrs.get("href") if tag == "link" else None
                if not raw or "integrity" not in attrs:
                    continue
                resource = local_target(page, raw)
                self.assertEqual(urlsplit(raw).query, version[resource], f"{page}: {raw}")
        assets = re.findall(r"'([^']+)'", re.search(r"var ASSETS = \[(.*?)\n\];", SW_SOURCE, re.DOTALL).group(1))
        for asset in assets:
            path, _, query = asset.partition("?")
            self.assertEqual(query, version.get(path, ""), f"sw.js precaches {asset}")

    def test_every_page_withholds_the_referrer_itself(self) -> None:
        """docs/deploy.md §1 requires Referrer-Policy: no-referrer; GitHub Pages cannot send it (§7), and a page can."""
        for page in HTML_FILES:
            policies = [attrs.get("content") for tag, attrs in parse_page(page).tags if tag == "meta" and attrs.get("name") == "referrer"]
            self.assertEqual(policies, ["no-referrer"], page)

    def test_build_identity_commits_to_every_served_byte(self) -> None:
        """Same identity ⇒ same served candidate.

        A semantic HTML change, a worker change and an asset change must each move
        the stamped identity, and the shell projection must equal the Python one.
        What is not served — verifiers, docs, the receipt corpus — never moves it.
        """
        baseline = VAIC.build_identity(ROOT)
        self.assertEqual(baseline, VAIC.current_build(ROOT), "the stamp is the projection")
        mutations = {
            "index.html": lambda b: b.replace(b"Keep control of what changes.", b"Keep control of what changes (counterfactual).", 1),
            "sw.js": lambda b: b.replace(b"var ASSETS = [", b"var ASSETS = [ /* counterfactual */", 1),
            "assets/og/og-card.jpg": lambda b: b[:-1] + bytes([b[-1] ^ 1]),
        }
        for relative, mutate in mutations.items():
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                for path in DEPLOY_FILES + ["deploy.paths", "generate-integrity.sh"]:
                    (root / path).parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy(ROOT / path, root / path)
                original = (root / relative).read_bytes()
                mutated = mutate(original)
                self.assertNotEqual(original, mutated, relative)
                (root / relative).write_bytes(mutated)
                run = subprocess.run(["bash", "generate-integrity.sh"], cwd=root, capture_output=True, text=True)
                self.assertEqual(run.returncode, 0, run.stderr)
                stamped = VAIC.current_build(root)
                self.assertNotEqual(stamped, baseline, relative)
                self.assertEqual(stamped, VAIC.build_identity(root), relative)
        served = set(DEPLOY_FILES)
        for relative in (*VAIC.IDENTITY_COVERAGE["verification_identity"],
                         "vaic/cytherai-obligations.v0.json", "docs/deploy.md", "CLAUDE.md"):
            self.assertNotIn(relative, served, relative)

    def test_deploy_allowlist_and_service_worker_cannot_drift(self) -> None:
        self.assertEqual(len(DEPLOY_FILES), len(set(DEPLOY_FILES)), "deploy allowlist contains duplicates")
        for relative in DEPLOY_FILES:
            self.assertTrue((ROOT / relative).is_file(), f"allowlisted file missing: {relative}")
        unservable = lambda paths: [path for path in paths if path.startswith(("backup/", "docs/", "vaic/", "awc-os/live/"))]   # awc-os/live/ redirects to an ephemeral tunnel
        self.assertEqual(unservable(DEPLOY_FILES), [])
        # nor is the record served: every receipt appended to it would move the build it had just been stamped with (until the audit
        # of 2026-10-29 only the retired v0 corpus was named, so the live one and the ledger could have been listed)
        record = ["vaic/cytherai-obligations.v3.json", "vaic/evidence/current-browser-observations.v0.json",
                  "vaic/evaluator-matrix.v0.json", "vaic/release-dispositions.v0.json"]
        self.assertEqual(unservable(["index.html", *record]), record)
        self.assertFalse(any(path.endswith(".DS_Store") for path in DEPLOY_FILES))
        # the project pages ship only their reviewed publication set: a new file under
        # either directory is served after it is reviewed and named here, never before
        for directory, reviewed in REVIEWED_PUBLICATION.items():
            served = {path for path in DEPLOY_FILES if path.startswith(directory)}
            self.assertEqual(served, reviewed, directory)
            # and the repository keeps nothing else there: what retires from a project page moves to backup/ (awc-os/awc-os.js, the
            # evaluation gateway's toggle, stayed beside its copy in backup/before-rooms/ from 2026-10-21 until the audit of 2026-10-29 was acted on)
            tracked = subprocess.run(["git", "ls-files", "--", directory], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
            self.assertEqual({path for path in tracked if (ROOT / path).is_file()}, reviewed, directory)

        assets_block = re.search(r"var ASSETS = \[(.*?)\n\];", SW_SOURCE, re.DOTALL)
        self.assertIsNotNone(assets_block)
        sw_assets = [a.split("?")[0] for a in re.findall(r"'([^']+)'", assets_block.group(1))]   # ?v= names the bytes, not the path
        self.assertEqual(len(sw_assets), len(set(sw_assets)), "service-worker assets contain duplicates")
        self.assertTrue(set(sw_assets).issubset(DEPLOY_FILES))

    def test_service_worker_installs_one_build_or_nothing(self) -> None:
        """A build is atomic only if install cannot precache the previous build's bytes.

        Reproduced in Chrome 151 under docs/deploy.md's headers (index.html and sw.js
        no-cache, modules max-age): addAll's default fetch took the old module from
        the HTTP cache, paired it with the new index.html whose SRI names the new
        one, and every load failed until the HTTP cache expired. Install therefore
        fetches past the HTTP cache, commits only when each page's build stamp is
        this cache's own and each ?v= file's bytes are what its name says (2026-11-06:
        Pages switches files one by one, and the old bytes kept under a new name failed
        every load until the next publish), and the fetch handler reads this build's cache alone.
        """
        install = SW_SOURCE[SW_SOURCE.index("function ours("):SW_SOURCE.index("addEventListener('message'")]
        self.assertIn("new Request(a, { cache: 'reload' })", install, "install must bypass the HTTP cache")
        self.assertNotIn("addAll", install, "addAll consults the HTTP cache")
        self.assertIn('/<meta name="build-hash" content="([0-9A-F]+)">/', install)
        self.assertIn("crypto.subtle.digest('SHA-256', bytes)", install)
        self.assertLess(install.index("return ours(ASSETS[i], r)"), install.index("caches.open(CACHE)"),
                        "each file is checked before any byte is committed to the cache")
        self.assertEqual(re.findall(r"'([^']+)'", re.search(r"var ASSETS = \[(.*?)\n\];", SW_SOURCE, re.DOTALL).group(1))[0],
                         "index.html", "the stamp is read from ASSETS[0]")
        fetch_handler = SW_SOURCE[SW_SOURCE.index("addEventListener('fetch'"):]
        self.assertEqual(re.findall(r"caches\.open\(([^)]+)\)", fetch_handler), ["CACHE", "CACHE"],
                         "both fetch paths open only the active build's cache")
        self.assertNotIn("caches.match(", fetch_handler)
        self.assertIn("if (path.endsWith('/')) documentPath += 'index.html';", fetch_handler)
        self.assertIn("ASSETS.includes(documentPath)", fetch_handler)
        self.assertIn("return cache.match(documentPath)", fetch_handler)
        self.assertIn("return cache.match(e.request).then", fetch_handler, "asset versions remain exact")
        # a page is the network's first and the cache's only when that fails, past the HTTP cache, so a returning visitor reads what
        # is published (2026-11-06, tools/probe-return.py); nothing is kept from the HTTP cache's copy (SW-1, SW-2) or unverified
        self.assertIn("fetch(e.request.url, { cache: 'no-cache', redirect: 'manual' }).catch(", fetch_handler)
        self.assertIn("fetch(new Request(e.request, { cache: 'no-cache' }))", fetch_handler)
        self.assertLess(fetch_handler.index("return ours(e.request.url, response)"), fetch_handler.index("cache.put(e.request"))
        # A new build never takes over a page that may still be loading: in Safari (iOS 26.5 simulator) a worker that skipped
        # waiting answered a returning reader's previous-build page mid-load with this build's modules, and it died of its own
        # SRI check. It waits until a page whose modules have all run asks it in.
        self.assertNotIn("skipWaiting", install, "install must not take over open pages")
        self.assertIn("if (e.data === 'take-over') self.skipWaiting();", SW_SOURCE)
        self.assertIn('postMessage("take-over")', (ROOT / "js/film.js").read_text(encoding="utf-8"),
                      "the page that has loaded is the one that lets the new build in")

    def test_manifest_icons_are_valid_and_deployed(self) -> None:
        manifest = json.loads((ROOT / "manifest.webmanifest").read_text(encoding="utf-8"))
        for icon in manifest["icons"]:
            relative = icon["src"]
            self.assertIn(relative, DEPLOY_FILES)
            data = (ROOT / relative).read_bytes()
            if icon["type"] == "image/png":
                self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
                width, height = struct.unpack(">II", data[16:24])
                declared = tuple(map(int, icon["sizes"].split("x")))
                self.assertEqual((width, height), declared, relative)

    def test_every_film_the_front_door_names_ships(self) -> None:
        """js/film.js picks the film, its first frame and its last by orientation, and no resolver above reads those paths.
        Each must be a deployed file, or the page shows a black frame where the film was. Each front door holds one film and
        no other (the owner, 2026-11-25: *when you first enter you see the new film but when you scroll it changes to the old
        one*; the passage that went on under the scroll is backup/passage-v1/). The frame that waits for the film to play is its
        first: until that day it was its last, so its ending showed before its opening."""
        named = set(re.findall(r'"(film/[^"]+)"', (ROOT / "js/film.js").read_text(encoding="utf-8")))   # resolved at the site's root
        for page in ("index.html", "ar/index.html"):
            self.assertEqual([attrs.get("id") for tag, attrs in parse_page(page).tags if tag == "video"], ["film"], page)
        for shape in ("landscape", "portrait"):
            self.assertLessEqual({f"film/nightfall-{shape}{end}" for end in (".mp4", "-open.jpg", ".jpg")}, named, shape)
        self.assertTrue(named, "the page names no film")
        self.assertEqual(sorted(named - set(DEPLOY_FILES)), [], "named but not shipped")
        self.assertEqual(sorted(p for p in DEPLOY_FILES if p.startswith("film/") and p not in named), [],
                         "shipped but named by nothing")

    def test_every_mark_is_the_computed_one(self) -> None:
        """The CytherAI mark is computed (tools/render-mark.py, adopted 2026-11-21 from the owner's sheet): the one filling of
        eight positions in which position n is as thick as the number of positions that are n thick, 4 2 1 0 1 0 0 0, drawn as
        a C. The generator stops unless its mark is the drawn one; here the logo, the icon and the favicon must be exactly what
        it writes, and every served page's header and every card must show the logo file and nothing else for the mark: one
        <img class="logo"> in the home link (the cards: in their .mark), no other drawing of it and no Seal. The law has
        teeth: two positions swapped is a mark the generator refuses, and a page with the Seal back, or with the logo dropped,
        fails. A header shows the sheet's own logo, light, since 2026-12-01, when every header became a bar of smoked glass
        (test_the_header_is_one_bar_of_smoked_glass); from 2026-11-23 it showed the ink one, on paper, which the Arabic card
        still draws with. Neither is ever recoloured by a filter: the study the glass came from did that, and got a grey that
        is neither ink."""
        spec = importlib.util.spec_from_file_location("render_mark", ROOT / "tools/render-mark.py")
        mark = importlib.util.module_from_spec(spec); spec.loader.exec_module(mark)
        self.assertEqual(mark.SEQ, (4, 2, 1, 0, 1, 0, 0, 0), "the figure that describes itself")
        self.assertEqual(mark.mark_path(), mark.DRAWN, "the computed mark is the drawn one")
        self.assertEqual((ROOT / "assets/logo/cytherai.svg").read_text(encoding="utf-8"), mark.logo_svg(), "the logo is the computed one")
        self.assertEqual((ROOT / "assets/logo/cytherai-ink.svg").read_text(encoding="utf-8"), mark.logo_svg(mark.PEN), "the logo on paper is the computed one, in the identity's ink")
        self.assertEqual((ROOT / "icon.svg").read_text(encoding="utf-8"), mark.icon_svg(), "the icon is the computed one")
        self.assertEqual((ROOT / "favicon.ico").read_bytes(), mark.favicon(), "favicon.ico is the computed icon")
        named = hashlib.sha256((ROOT / "assets/logo/cytherai.svg").read_bytes()).hexdigest()[:12]   # generate-integrity.sh's NAMED
        logo = re.compile(r'<img class="logo" src="(?:\.\./|/)?assets/logo/cytherai\.svg\?v=' + named + r'" width="131" height="34" alt="">')   # every header is smoked glass since 2026-12-01
        for sheet in ("css/film.css", "css/room.css"):
            self.assertNotRegex((ROOT / sheet).read_text(encoding="utf-8"), r"\.logo\{[^}]*filter", f"{sheet}: the logo is its file, never a filter over another")
        card = re.compile(r'<div class="mark"><img src="\.\./assets/logo/cytherai(?:\.svg" width="162" height="42"|-ink\.svg#svgView\(viewBox\([\d.,]+\)\)" width="238" height="57") alt=""></div>')
        def defect(page: str, html: str) -> str | None:
            if any("seal" in names.split() for names in re.findall(r'class=["\']([^"\']*)["\']', html)) or "cyther<span>ai</span>" in html:
                return f"{page}: the retired Seal lockup"     # a class among others counts: class="seal decorative" (the review of 2026-11-21)
            home = re.findall(r'<a class="wordmark"[^>]*>(.*?)</a>', html, re.S)
            if page.startswith("tools/"): return None if len(card.findall(html)) == 1 else f"{page}: the card shows no logo"
            return None if len(home) == 1 and logo.fullmatch(home[0]) else f"{page}: the home link is not the logo"
        for page in HTML_FILES + CARDS:
            self.assertIsNone(defect(page, (ROOT / page).read_text(encoding="utf-8")))
        # The Arabic card stands on the identity kit's rendering of the part, which is the mark (2026-11-24): beside it the logo is seen
        # at its name alone, as the kit's English card sets it. The view must hold the name whole and none of the mark's square (0 to 100).
        nx, ny = ([float(v) for v in re.findall(pat, mark.NAME)] for pat in (r"[ML](-?[\d.]+) ", r"[ML]-?[\d.]+ (-?[\d.]+)"))
        def name_alone(html: str) -> bool:
            x, y, w, h = map(float, re.search(r"cytherai-ink\.svg#svgView\(viewBox\(([\d.,]+)\)\)", html).group(1).split(","))
            return 100 <= x <= min(nx) and x + w >= max(nx) and y <= min(ny) and y + h >= max(ny)
        ar_card = (ROOT / "tools/og-card-ar.html").read_text(encoding="utf-8")
        self.assertTrue(name_alone(ar_card), "the Arabic card shows the name whole, without the mark")
        self.assertFalse(name_alone(re.sub(r"viewBox\([\d.]+,", "viewBox(0,", ar_card)), "a view from the logo's edge shows the mark too")
        self.assertFalse(name_alone(re.sub(r"viewBox\(([\d.]+,[\d.]+),[\d.]+,", r"viewBox(\1,200,", ar_card)), "a narrower view cuts the name")
        swapped = list(mark.SEQ); swapped[1], swapped[2] = swapped[2], swapped[1]
        self.assertNotEqual(mark.mark_path(tuple(swapped)), mark.DRAWN, "two positions swapped is not the mark")
        index = (ROOT / "index.html").read_text(encoding="utf-8"); seal = (ROOT / "backup/seal-v1/icon.svg").read_text(encoding="utf-8")
        self.assertIsNotNone(defect("index.html", re.sub(r'<img class="logo"[^>]*>', '<svg class="seal"></svg>cyther<span>ai</span>', index)))
        self.assertIsNotNone(defect("index.html", re.sub(r'<img class="logo"[^>]*>', '', index)))
        about = (ROOT / "ar/about.html").read_text(encoding="utf-8")   # the Seal beside a correct logo, its class one of two
        self.assertIsNotNone(defect("ar/about.html", about.replace("</header>", '<svg class="seal decorative"></svg></header>', 1)))
        self.assertIn("rect", seal, "the retired Seal stands in backup/seal-v1/")

    def test_a_card_draws_only_with_files_in_the_tree(self) -> None:
        """A link-preview card is rendered from a composition (tools/render-og-film.py). Headless Chrome renders a composition
        whose picture is missing all the same, the right size (the audit of 2026-11-24: the Arabic card without its plate, 33,842
        bytes for 74,718, and every check passed), so each file a composition names must be in the tree; the renderer refuses
        one that is not, or that did not reach the page."""
        for card in CARDS:
            named = re.findall(r'(?:url\(|src=")([^)"#]+)', (ROOT / card).read_text(encoding="utf-8"))
            self.assertTrue(named, card)
            for url in named:
                self.assertTrue((ROOT / "tools" / url).is_file(), f"{card} names {url}, which is not in the tree")

    def test_the_front_door_is_one_environment(self) -> None:
        """The front door keeps one deliberately lit environment whatever the device's theme (the owner, 2026-10-20: light
        mode re-tokened only the footer by then, a promise the page did not keep, and retired): no switch, no theme on the
        root and no colour-scheme query in css/film.css. Since 2026-11-23 the footer is on the identity's paper (the
        owner: Nightfall is the main piece, the identity's paper and ink are merged round it; the header was too, until it became a
        bar of glass on 2026-12-01: test_the_header_is_one_bar_of_smoked_glass), and from 2026-11-25 to 2026-12-01 everything
        under the film was; since then the four systems are, between the film's night under the principle and at the invitation
        (test_the_film_s_night_opens_the_page_and_closes_it). What stands on paper takes the rooms' inks, by the same names. Every ink holds 4.5:1 on its ground, dark and paper alike, tokens read from
        css/film.css and never restated here. (Text over the film itself, and over its frame at the invitation, is measured in a browser: CY-SEM-003.)"""
        css = (ROOT / "css/film.css").read_text(encoding="utf-8")
        for absent in ("data-theme", "prefers-color-scheme", "#theme"):
            self.assertNotIn(absent, css, absent)
        for page in ("index.html", "ar/index.html"):
            self.assertNotIn('id="theme"', (ROOT / page).read_text(encoding="utf-8"), page)
        self.assertNotIn("data-theme", (ROOT / "js/film.js").read_text(encoding="utf-8"))
        tok = {name: value if len(value) == 7 else "#" + "".join(c * 2 for c in value[1:])
               for name, value in re.findall(r"--([\w-]+):(#[0-9a-fA-F]{6}|#[0-9a-fA-F]{3})\b", re.search(r":root\{([^}]*)\}", css).group(1))}
        for ink in ("ink", "soft", "dim", "warm"):
            with self.subTest(ink=ink):
                self.assertGreaterEqual(wcag(tok[ink], tok["ground"]), 4.5, f"--{ink} on --ground")
        for ink in ("pen", "slate"):
            with self.subTest(ink=ink):
                self.assertGreaterEqual(wcag(tok[ink], tok["paper"]), 4.5, f"--{ink} on --paper")
        inks = dict(re.findall(r"--(\w+):(#[0-9a-fA-F]{6})", re.search(r"^\.system\{([^}]*)\}", css, re.M).group(1)))   # the row's own rule
        room = dict(re.findall(r"--(\w+):(#[0-9a-fA-F]{6})", re.search(r":root\{([^}]*)\}", (ROOT / "css/room.css").read_text(encoding="utf-8")).group(1)))
        self.assertEqual((inks["ink"], inks["soft"], inks["dim"], inks["rule"]), (room["ink"], room["soft"], room["dim"], room["edge"]), "a link's line is an edge, 3:1")
        for rule in ("body>footer{", ".paper{"):                      # the paper is opaque: nothing of the film shows through it
            self.assertIn("background:var(--paper)", re.search(re.escape(rule) + r"[^}]*\}", css).group(0), rule)

    def test_the_film_s_night_opens_the_page_and_closes_it(self) -> None:
        """One site, not a film and then another (the owner, 2026-11-30: after the film *all they see is a white pages with texts
        nothing special*, and the film and the page under it *looks more like diffrient website*; of the mock-up chosen on
        2026-12-01: the principle *reads like the film's final title*, the first turn to paper *coincides with the first system*,
        and *we see the building from outside at the top of the page and end up inside it when we're invited to talk*). So the
        principle and the invitation stand on the film's own ground, in its inks, by the root's names: only a system's row
        re-names them for paper, and the dark ring of focus is the paper's alone. The invitation stands over the film's first
        frame, the room it leaves from, in each orientation, and has the last word: the lamp coming back says what the picture
        is, and a line that said so (*From the film above: the room it leaves, and returns to*, on one build) took the last word
        from the invitation, most of all on a narrow phone (the review of 2026-12-01)."""
        css = re.sub(r"/\*.*?\*/", "", (ROOT / "css/film.css").read_text(encoding="utf-8"), flags=re.S)
        night = re.search(r"#principle,#talk\{([^}]*)\}", css)
        self.assertTrue(night, "one rule gives the principle and the invitation their ground")
        self.assertIn("background:var(--ground)", night.group(1))
        self.assertIn("color:var(--ink)", night.group(1))
        self.assertEqual([sel.strip() for sel, _ in re.findall(r"([^{}]+)\{([^{}]*--ink:[^{}]*)\}", css)], [":root", ".system"],
                         "the film's inks hold under the film but on a system's row")
        self.assertIn(":is(.system,body>footer) :focus-visible{outline-color:var(--pen)}", css)
        self.assertRegex(css, r"#talk\{[^}]*url\(\.\./film/nightfall-landscape-open\.jpg\)")
        self.assertRegex(css, r"@media\(orientation:portrait\)\{#talk\{[^}]*url\(\.\./film/nightfall-portrait-open\.jpg\)")
        for page in ("index.html", "ar/index.html"):
            talk = re.search(r'<section id="talk".*?</section>', (ROOT / page).read_text(encoding="utf-8"), re.S).group(0)
            self.assertRegex(talk, r'<a class="route" href="[^"]+">[^<]+</a></div></section>$', f"{page}: the invitation ends on its way on")
            self.assertNotIn("<small", talk, f"{page}: and nothing under it explains the picture")
        self.assertNotIn("#talk small", css, "nor is a line under it styled")

    def test_the_invitation_reads_over_its_picture_however_its_words_wrap(self) -> None:
        """Words over a photograph read by the darkness under them, and that darkness has to be where the words are. Placed by
        shares of the section it was not: on a phone 320 px wide the headline took a third line, rose out of it and read at
        2.67:1 (tools/probe-ink.py, 2026-12-01). So it is tied to the words. On its side the picture keeps its lit half: the
        words keep to one column and the darkness is that column's width from the page's edge. Upright the picture stands above
        them and the night under it is whole from where they begin. Either way the inks hold 4.5:1 over the brightest pixel a
        picture can hold, so no window size, language or frame is left to luck; the browser measures six (CY-SEM-003)."""
        css = re.sub(r"/\*.*?\*/", "", (ROOT / "css/film.css").read_text(encoding="utf-8"), flags=re.S)
        tokens = dict(re.findall(r"--(\w+):(#[0-9a-fA-F]{6})\b", re.search(r":root\{([^}]*)\}", css).group(1)))
        self.assertIn("#talk div{max-width:var(--col)}", css, "the words keep to one column")
        pool = re.search(r"#talk::before\{([^}]*)\}", css).group(1)
        dark = re.search(r"left:0;width:calc\(5vw \+ var\(--col\) \+ (\d+vw)\);background:linear-gradient\(to right,(#[0-9a-fA-F]{6})([0-9a-fA-F]{2}) calc\(100% - (\d+vw)\),#07070a00\)", pool)
        self.assertTrue(dark, "and the darkness is that column from the page's edge, at one strength, before it fades into the room")
        self.assertEqual(dark.group(1), dark.group(4), "its full strength ends where the column ends")
        alpha = int(dark.group(3), 16) / 255
        worst = "#" + "".join(f"{round(255 * (1 - alpha) + int(dark.group(2)[k:k + 2], 16) * alpha):02x}" for k in (1, 3, 5))   # over white
        for ink in ("ink", "soft", "warm"):
            self.assertGreaterEqual(wcag(tokens[ink], worst), 4.5, f"--{ink} over the brightest pixel, darkened")
        upright = re.search(r"@media\(orientation:portrait\)\{(#talk\{.*?)\}\}", css, re.S).group(1)
        self.assertRegex(upright, r"#talk\{[^}]*padding-top:var\(--room\)", "upright, the words begin under the picture")
        self.assertRegex(upright, r"#talk::before\{[^}]*inset:calc\(var\(--room\) - 140px\) 0 0;[^}]*linear-gradient\(#07070a00,#07070a 120px\)", "where the night is whole")
        for door in ("index.html", "ar/index.html"):
            talk = re.search(r'<section id="talk"[^>]*>(.*?)</section>', (ROOT / door).read_text(encoding="utf-8"), re.S).group(1)
            self.assertRegex(talk, r"^<div>.*</div>$", f"{door}: every word of the invitation is in the column")

    def test_each_system_shows_a_frame_of_its_own_evidence(self) -> None:
        """Under the film the front door had no picture at all (2026-11-30). Each system's row shows one, and it is its room's
        own: the frame the room's film or recording stands on, in the page's language where the room has one. CytherCAD's room
        has no picture, so its row shows its record's figure, projected. The picture leads where the row's route leads, for a
        pointer only: the route stays the row's one named link. Its real size is declared, so the page does not move when it
        arrives, and it is fetched as the visitor nears it."""
        for door in ("index.html", "ar/index.html"):
            rows = re.findall(r'<section class="system" id="([\w-]+)"[^>]*>(.*?)</section>', (ROOT / door).read_text(encoding="utf-8"), re.S)
            self.assertEqual(len(rows), 4, door)
            for system, row in rows:
                with self.subTest(door=door, system=system):
                    figures = re.findall(r'<figure class="plate">(.*?)</figure>', row, re.S)
                    self.assertEqual(len(figures), 1, "one picture")
                    figure, room = figures[0], local_target(door, re.search(r'<a class="route" href="([^"]+)"', row).group(1))
                    leads = re.findall(r'<a href="([^"]+)" tabindex="-1" aria-hidden="true">', figure)
                    self.assertEqual([local_target(door, href) for href in leads], [room], "it leads to the row's room, outside the tab order")
                    self.assertEqual(len(re.findall(r"<figcaption[ >]", figure)), 1, "and says what it is")
                    posters = [local_target(room, a["poster"]) for t, a in parse_page(room).tags if t == "video"]
                    images = [dict(re.findall(r'([\w-]+)="([^"]*)"', img)) for img in re.findall(r"<img ([^>]*)>", figure)]
                    if not posters:
                        self.assertEqual(images, [], "a room with no picture lends none")
                        self.assertRegex(figure, r'<span class="fig" data-m="validation:[\w-]+:(?:cyther|ar)">', "its record's figure, projected")
                        continue
                    self.assertEqual([local_target(door, image["src"]) for image in images], posters, "the frame its room stands on")
                    width, height, _ = image_size((ROOT / posters[0]).read_bytes())
                    self.assertEqual((images[0]["width"], images[0]["height"], images[0]["loading"], images[0]["alt"]), (width, height, "lazy", ""))

    def test_the_about_pages_show_the_mark_as_a_part(self) -> None:
        """A room that is all words takes a picture too, and About is the identity's home (the owner, 2026-12-01: *the photograph of
        the mark as a physical part gives the identity kit a natural home*): the kit's rendering of STANDARD No. 001 on its own
        drawing, its bytes the kit's (docs/asset-promotion-log.md, IMG-033), its real size declared, named as what it is."""
        for page in ("pages/about.html", "ar/about.html"):
            with self.subTest(page=page):
                figures = re.findall(r'<figure class="plate">(.*?)</figure>', (ROOT / page).read_text(encoding="utf-8"), re.S)
                self.assertEqual(len(figures), 1)
                image = dict(re.findall(r'([\w-]+)="([^"]*)"', re.search(r"<img ([^>]*)>", figures[0]).group(1)))
                self.assertEqual(local_target(page, image["src"]), "assets/identity/standard-001.jpg")
                width, height, _ = image_size((ROOT / "assets/identity/standard-001.jpg").read_bytes())
                self.assertEqual((image["width"], image["height"]), (width, height))
                self.assertTrue(image["alt"].strip(), "the picture is content: it is described")
                self.assertIn("STANDARD No. 001", re.search(r"<figcaption[^>]*>(.*?)</figcaption>", figures[0], re.S).group(1))

    def test_the_statement_stands_from_the_first_paint(self) -> None:
        """A visitor learns what the page says, and has its two links, at the first paint: the markup shows the statement, no
        cue names a moment for it, and neither script nor stylesheet can hide it. It waited for the film's 10.6th second until
        the audit of 2026-11-05 (LCP 11.3 s, by design: docs/deploy.md §5ad)."""
        for page in ("index.html", "ar/index.html"):
            landing = next(a for _, a in parse_page(page).tags if "landing" in a.get("class", "").split())
            self.assertIn("on", landing["class"].split(), page)
            self.assertNotIn("data-from", landing, page)
        self.assertNotIn("landing", (ROOT / "js/film.js").read_text(encoding="utf-8"))
        css = (ROOT / "css/film.css").read_text(encoding="utf-8")
        for absent in (".landing:not(.on)", "unveil"):
            self.assertNotIn(absent, css, absent)

    def test_every_page_has_the_one_header(self) -> None:
        """One header on every page (the owner, 2026-11-07, after comparing the site with Anthropic's, OpenAI's and Apple's): the brand
        going home, then What we build (the brief), About, Talk to us (the contact page) and the other language, in that order, in the
        page's own language, the page itself marked. Until then the front doors named the three systems and a way to talk (the audit of
        2026-11-05: the next way to talk was ten screens down), every other page only a way back, and the brief and About were in the
        footers alone. It stays in view, fixed over the films and sticky in the rooms, the bar's own margin from the window's top."""
        self.assertIn(".bar{position:fixed;top:16px", (ROOT / "css/film.css").read_text(encoding="utf-8"))
        self.assertIn("header{position:sticky;top:16px", (ROOT / "css/room.css").read_text(encoding="utf-8"))
        for page in HTML_FILES:
            with self.subTest(page=page):
                ar, tags = page.startswith("ar/"), parse_page(page).tags
                header = re.search(r'<header class="bar">(.*?)</header>', (ROOT / page).read_text(encoding="utf-8"), re.S).group(1)
                home = re.search(r'<a class="wordmark" href="([^"]+)"', header).group(1)
                self.assertEqual(local_target(page, home), "ar/index.html" if ar else "index.html")
                pair = {a["hreflang"]: local_target(page, urlsplit(a["href"]).path) for t, a in tags if t == "link" and a.get("rel") == "alternate"}
                other = pair.get("en" if ar else "ar") or ("index.html" if ar else "ar/index.html")
                links = re.findall(r'<a class="(top[^"]*)" href="([^"]+)"([^>]*)>', header)
                self.assertEqual([local_target(page, h) for _, h, _ in links],
                                 ["ar/brief.html" if ar else "pages/brief.html", "ar/about.html" if ar else "pages/about.html", "ar/contact.html" if ar else "contact.html", other])
                self.assertEqual(links[2][0], "top talk")
                self.assertEqual([local_target(page, h) for _, h, rest in links if 'aria-current="page"' in rest],
                                 [page] if page in {local_target(page, h) for _, h, _ in links} else [])

    def test_the_header_is_one_bar_of_smoked_glass(self) -> None:
        """Every page's header is one bar of smoked glass, floating clear of the window's edges, so a film fills the first screen
        round it (the owner, 2026-12-01, on the reviewer's study of that day, asked where it should go: *Every page*). It reverses
        two things on purpose: the band of paper chosen over a glass bar on 2026-11-23, and the rule of 2026-11-06 that nothing
        passing under the header shows through it. What the glass must keep instead is its words: its dark body alone holds
        the links' ink at 4.5:1 over the brightest thing that can pass under it, white, at every stop of its sheen and under
        the tint of *Talk to us*, with no help counted from the blur. It casts no shadow: the study's took the ink of the
        paper's words under its edge from 4.99:1 to 4.65 where the probe looked, and by arithmetic lower at the edge itself.
        The rooms' bar is the films', declaration for declaration. Where transparency is to be reduced the body is solid; where
        colours are forced it keeps its own, since its logo is a picture no palette can repaint. On the film's own ground the
        solid button is the same family: ivory, in ink that holds on its darkest stop over black."""
        strip = lambda path: re.sub(r"/\*.*?\*/", "", (ROOT / path).read_text(encoding="utf-8"), flags=re.S)
        film, room = strip("css/film.css"), strip("css/room.css")
        def rule(css: str, selector: str) -> dict[str, str]:
            found = re.findall(r"(?:^|[}\n])\s*" + re.escape(selector) + r"\{([^}]*)\}", css)
            self.assertTrue(found, f"no rule for {selector}")
            return dict(d.split(":", 1) for d in found[0].split(";"))
        bar, rooms = rule(film, ".bar"), rule(room, "header")
        glass = ("width", "min-height", "gap", "padding", "padding-inline-start", "border", "border-radius", "background", "box-shadow",
                 "-webkit-backdrop-filter", "backdrop-filter")
        self.assertEqual([bar.get(k) for k in glass], [rooms.get(k) for k in glass], "the rooms' bar is the films'")
        self.assertNotIn(None, [bar.get(k) for k in glass])
        self.assertEqual(bar["width"], "min(880px,calc(100% - 48px))", "it floats clear of the window's edges")
        self.assertTrue(all(layer.startswith("inset ") for layer in bar["box-shadow"].split(",")), "and casts no shadow on what passes under it")
        for ours, theirs in ((".top", ".top"), (".top:hover", ".top:hover"), (".side .talk", ".side .talk"), (".logo", ".logo"), (".side", ".side"),
                             (".bar :focus-visible", "header :focus-visible")):
            self.assertEqual(rule(film, ours), rule(room, theirs), f"{ours}: one header")
        rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
        over = lambda top, alpha, under: tuple(alpha * t + (1 - alpha) * u for t, u in zip(top, under))
        show = lambda c: "#" + "".join(f"{round(v):02x}" for v in c)
        layers = re.findall(r"#([0-9a-fA-F]{6})([0-9a-fA-F]{2})\b", bar["background"])
        self.assertGreaterEqual(len(layers), 2, "a sheen over a body")
        smoked = over(rgb(layers[-1][0]), int(layers[-1][1], 16) / 255, (255, 255, 255))     # the body over white: nothing brighter can pass under it
        lit = [smoked] + [over(rgb(c), int(a, 16) / 255, smoked) for c, a in layers[:-1]]     # and under each stop of the sheen at its strongest
        tint = re.fullmatch(r"#([0-9a-fA-F]{6})([0-9a-fA-F]{2})", rule(film, ".side .talk")["background"])
        ink = rule(film, ".top")["color"]
        for ground in lit + [over(rgb(tint.group(1)), int(tint.group(2), 16) / 255, g) for g in lit]:
            self.assertGreaterEqual(wcag(ink, show(ground)), 4.5, f"a link on the glass at its brightest, {show(ground)}")
        self.assertGreaterEqual(wcag(rule(film, ".bar :focus-visible")["outline-color"], show(max(lit, key=sum))), 3, "the ring of focus on it")
        for css, selector in ((film, ".bar"), (room, "header")):
            self.assertRegex(css, r"@media\(prefers-reduced-transparency:reduce\)\{" + re.escape(selector) + r"\{background:#[0-9a-fA-F]{6};-webkit-backdrop-filter:none;backdrop-filter:none\}\}")
            self.assertIn("@media(forced-colors:active){" + selector + "{forced-color-adjust:none}}", css)
        solid = rule(film, ".solid")
        stops = re.findall(r"#([0-9a-fA-F]{6})([0-9a-fA-F]{2})\b", solid["background"])
        self.assertTrue(stops, "the solid button on the film's ground is ivory")
        for c, a in stops:
            self.assertGreaterEqual(wcag(solid["color"], show(over(rgb(c), int(a, 16) / 255, (0, 0, 0)))), 4.5, f"its ink on #{c} over black")

    def test_the_header_reaches_the_window_s_top_edge_unseen(self) -> None:
        """iOS draws a page on under the status bar unless a fixed or sticky element it can hit stands at the window's top edge
        (the iOS Simulator, 26.5, 2026-12-01: a strip that is a pseudo-element of the body is not found, whatever its height or
        colour; a part of the bar itself is, and the status area then takes the body's colour, whole). The bar floats 16 px
        clear of that edge, 8 on a phone, and on the first build of it *Play the film* stood over an iPhone's Wi-Fi and battery
        marks at the principle's address, the principle's headline under its clock at a system's. So each bar reaches the edge by
        a part of itself that paints nothing: as wide as the bar, from its border up to the edge at either of its heights, taking
        the pointer as the bar does. `tools/probe-ios.py` (`status`) is the observation."""
        for path, selector in (("css/film.css", ".bar"), ("css/room.css", "header")):
            css = re.sub(r"/\*.*?\*/", "", (ROOT / path).read_text(encoding="utf-8"), flags=re.S)
            self.assertEqual(re.findall(re.escape(selector) + r"::before\{([^}]*)\}", css), ['content:"";position:absolute;inset:auto 0 100%;height:17px'], path)
            tops = [int(t) for t in re.findall(r"[{}\n]" + re.escape(selector) + r"\{(?:[^}]*?;)?top:(\d+)px", css)]
            self.assertEqual(sorted(tops), [8, 16], f"{path}: where the bar floats, wide and on a phone")
            self.assertIn(";border:1px solid ", re.search(r"\n" + re.escape(selector) + r"\{([^}]*)\}", css).group(1), path)
            self.assertGreaterEqual(17, max(tops) + 1, f"{path}: from under its 1 px border up to the window's edge")

    def test_a_lean_link_is_one_rule(self) -> None:
        """The film and Both looked flat give way on the same links: a request to save data, a connection the browser calls 2G, or
        one it estimates under 1 Mbit/s. The flat page had no such rule until the review of 2026-11-06, and fetched 3.2 MB whole."""
        rule = lambda path: re.search(r"\blean = ([^;]+);", (ROOT / path).read_text(encoding="utf-8")).group(1)
        self.assertEqual(rule("js/flat.js"), rule("js/film.js"))

    def test_every_same_page_link_lands_where_it_names(self) -> None:
        """A link to a place on its own page names an element of that page, and on a front door a section of it that opens on
        its own words (its first link landed on a wordless second of the passage until the audit of 2026-11-05). The link that
        skips the header names the page's main, and has a law of its own."""
        for page in HTML_FILES:
            parsed = parse_page(page)
            for target in (a["href"][1:] for t, a in parsed.tags if t == "a" and a.get("href", "").startswith("#") and a.get("class") != "skip"):
                self.assertIn(target, parsed.ids, f"{page}: #{target}")
                if page in ("index.html", "ar/index.html"):
                    self.assertRegex((ROOT / page).read_text(encoding="utf-8"), rf'<section [^>]*id="{target}"[^>]*><small [^>]*>[^<]+</small><h', f"{page}: #{target}")

    def test_a_keyboard_can_pass_the_header(self) -> None:
        """Until the review of 2026-12-02 a keyboard reached what a page is for after the header's five stops, on every page.
        Each page's first stop is now *Skip to content* («انتقل إلى المحتوى»): off the window until it has the focus, then over
        everything at the window's top, in the header's own colours; it moves the focus to the page's main, which draws no ring
        of its own (it is not a control). One rule in both sheets. tools/probe-arrival.py (`skip`) presses it on every page."""
        rule = (".skip{position:fixed;top:8px;inset-inline-start:8px;z-index:6;padding:10px 18px;border:1px solid #f8ead663;border-radius:22px;"
                "background:#242424;color:#faf5eb;font-size:15px;transform:translateY(calc(-100% - 16px))}.skip:focus{transform:none}main:focus{outline:none}")
        for sheet in ("css/film.css", "css/room.css"):
            css = (ROOT / sheet).read_text(encoding="utf-8")
            self.assertIn(rule, css, sheet)
            self.assertLess(max(int(z) for z in re.findall(r"z-index:(\d+)", css.replace(rule, ""))), 6, f"{sheet}: it stands over everything")
        self.assertGreaterEqual(wcag("#faf5eb", "#242424"), 4.5)
        for page in HTML_FILES:
            html = (ROOT / page).read_text(encoding="utf-8")
            words = "انتقل إلى المحتوى" if re.search(r'^<!doctype html>\n<html lang="ar"', html, re.I) else "Skip to content"   # in the page's language
            self.assertRegex(html, r'<body[^>]*>\n<a class="skip" href="#main">' + words + "</a>\n", page)
            self.assertEqual(len(re.findall(r"<main[ >]", html)), 1, page)
            self.assertRegex(html, r'<main(?: class="[^"]+")? id="main" tabindex="-1">', page)

    def test_each_player_has_its_text_beside_it(self) -> None:
        """A room's film, or its recorded run, has its text a press away, in the player's own caption (the review of 2026-12-02:
        HIDĀ's text began more than 4,200 px below its player on a phone, and ADII's and AWC-OS's sat in a closed disclosure).
        Where the text is in a disclosure, its address names the text's first paragraph, inside it, so that following it opens
        the disclosure there: Chrome 158 and the iOS Simulator's WebKit (26.5) open a closed details for a fragment inside its
        content and not for the details itself, by a link or by the address. Until then #text named the details, and Arabic
        ADII's link to it, under the arrival, landed on a closed summary."""
        for page, href, words in (("adii/index.html", "#text", "Read the run ↓"), ("awc-os/index.html", "#text", "Read the film as text ↓"),
                                  ("hidaa/index.html", "#text", "Read the film as text ↓"), ("ar/adii.html", "../adii/#text", "اقرأ نصّ التشغيل بالإنجليزية ←"),
                                  ("ar/awc-os.html", "#text", "اقرأ الفيلم نصًّا ↓"), ("ar/hidaa.html", "#text", "اقرأ الفيلم نصًّا ↓")):
            html = (ROOT / page).read_text(encoding="utf-8")
            marked = ' hreflang="en"' if href.startswith("../") else ""
            self.assertRegex(html, r'<figure id="(?:run|film)"><video [^\n]*</video><figcaption>[^<\n]*(?:<span lang="en">[^<]+</span>[^<\n]*)? <a class="plain" href="'
                             + re.escape(href) + '"' + marked + ">" + re.escape(words) + "</a></figcaption></figure>", page)
            self.assertEqual(html.count(f'href="{href}"'), 1, f"{page}: one way to it")
        for page in ("adii/index.html", "awc-os/index.html", "ar/awc-os.html"):
            self.assertRegex((ROOT / page).read_text(encoding="utf-8"), r'<details>\n<summary>[^<]+</summary>\n\s*<p id="text">', page)
        css = (ROOT / "css/room.css").read_text(encoding="utf-8")
        self.assertIn("figcaption .plain{display:table;margin-top:16px;font-family:Public,sans-serif;letter-spacing:0;text-transform:none;color:var(--ink)}"
                      ":lang(ar) figcaption .plain{font-family:Arabic,Public,sans-serif}", css, "a link of the page's own, under the caption's words")

    def test_the_brief_says_what_is_whose_at_its_head(self) -> None:
        """The brief ran about seven screens on a phone, and which work is CytherAI's and which a team's was told one section at
        a time (the review of 2026-12-02). Under its introduction, its contents: each group named by the label its sections carry,
        each section by its own name, in the brief's order, and its access last."""
        html = (ROOT / "pages/brief.html").read_text(encoding="utf-8")
        toc = re.search(r'<p class="limit">[^\n]+</p>\n<nav class="toc" aria-label="Contents"><ul>\n(.*?)\n</ul></nav>\n<section id="cythercad"', html, re.S)
        self.assertIsNotNone(toc, "the contents, between the introduction and the first section")
        rows = [(re.findall(r'<span class="label">([^<]+)</span>', li), re.findall(r'<a href="#([\w-]+)">([^<]+)</a>', li)) for li in toc.group(1).split("\n")]
        sections = re.findall(r'<section id="([\w-]+)" aria-labelledby="[\w-]+">\n(?:<span class="label">([^<]+)</span>\n)?<h2 id="[\w-]+">([^<]+)</h2>', html)
        self.assertEqual([i for _, links in rows for i, _ in links], [i for i, _, _ in sections], "every section, in order")
        named = {i: (label, h2.split(" — ")[0]) for i, label, h2 in sections}
        self.assertEqual([[(i, w) for i, w in links] for _, links in rows], [[(i, named[i][1]) for i, _ in links] for _, links in rows], "each by its name")
        groups = {"CytherAI’s systems": ("CytherAI’s lead product", "CytherAI’s second system", "CytherAI’s product"),
                  "The founder’s public work": ("The founder’s public work",), "Team projects": ("A team project",)}
        for heads, links in rows[:-1]:
            self.assertEqual(len(heads), 1)
            self.assertTrue(all(named[i][0] in groups[heads[0]] for i, _ in links), heads)
        self.assertEqual(rows[-1], ([], [("clearance", "Qualified access")]))

    def test_an_arabic_reader_finds_what_cytherai_builds_in_arabic(self) -> None:
        """Until the review of 2026-12-02 every Arabic header sent «ما نبنيه (EN)» to the English brief, whose language switch led
        to the Arabic front door: an Arabic reader had to leave the language to learn what CytherAI builds. ar/brief.html is the
        brief in Arabic, as an overview: its contents in the English brief's groups (CytherAI's systems; the founder's public work
        and the team projects, credited apart), then access and the full brief in English, offered by name. A system with an
        Arabic room says what it does and its status in the Arabic front door's own words and goes where its route goes; SijilOS,
        which has no room, has its status. No other Arabic page sends a reader to the English brief."""
        page = lambda path: (ROOT / path).read_text(encoding="utf-8")
        text = lambda html: " ".join(re.sub(r"<[^>]+>", "", html).split())
        overview, door = page("ar/brief.html"), page("ar/index.html")
        toc = re.search(r'<nav class="toc" aria-label="المحتويات"><ul>\n(.*?)\n</ul></nav>', overview, re.S)
        self.assertIsNotNone(toc, "its contents")
        rows = [(text("".join(re.findall(r'<span class="label">(.*?)</span>(?= )', li))), re.findall(r'<a href="([^"]+)"', li)) for li in toc.group(1).split("\n")]
        self.assertEqual(rows, [("أنظمة CytherAI", ["#cythercad", "#sijilos", "#hidaa"]), ("أعمال المؤسس المنشورة", ["#menumind", "#barker"]),
                                ("مشاريع الفرق", ["#adii", "#awc-os"]), ("", ["#clearance", "../pages/brief.html"])])
        self.assertIn('<a href="../pages/brief.html" hreflang="en">الموجز الكامل بالإنجليزية ←</a>', toc.group(1))
        sections = re.findall(r'<section id="([\w-]+)" aria-labelledby="[\w-]+">(.*?)</section>', overview, re.S)
        self.assertEqual([i for i, _ in sections], ["cythercad", "sijilos", "hidaa", "menumind", "barker", "adii", "awc-os", "clearance"])
        rooms = dict(re.findall(r'<section class="system" id="([\w-]+)"[^>]*>(.*?)</section>', door, re.S))
        for system, body in sections:
            if system in rooms:
                said = re.search(r'</h3>\s*<div><p>(.*?)</p>', rooms[system], re.S).group(1)
                cond = re.search(r'<p class="cond">(.*?)</p>', rooms[system]).group(1)
                route = re.search(r'<a class="route" href="([^"]+)">([^<]+)</a>', rooms[system]).groups()
                self.assertEqual(text(re.search(r'</h2>\n<p>(.*?)</p>', body, re.S).group(1)), text(said), f"#{system}: what it does")
                self.assertEqual(text(re.search(r'<p class="cond">(.*?)</p>', body).group(1)), text(cond), f"#{system}: its status")
                self.assertIn(f'<a class="plain" href="{route[0]}">{route[1]}</a>', body, f"#{system}: its room")
        self.assertRegex(dict(sections)["sijilos"], r'<p class="cond">[^<]+</p>')
        for other in (p for p in HTML_FILES if p.startswith("ar/") and p != "ar/brief.html"):
            self.assertNotIn("pages/brief.html", page(other), other)

    def test_adii_s_picture_reads_on_a_phone(self) -> None:
        """On a phone the whole recording of ADII's run shrank to 344 points, and the sentence that earns the row's headline, *The
        AI that proposes a fix can't approve it.*, could not be read (the review of 2026-12-02, the iOS Simulator). There the plate
        shows the recording's Sign-off panel at 3.1 times, from the same frame (the owner, 2026-12-03: crop on phones); a wider
        window keeps the whole frame, and the picture still opens the room. tools/probe-arrival.py (`plates`) reads what shows."""
        self.assertIn("@media(max-width:620px){#adii .plate div{aspect-ratio:2.65}#adii .plate img{position:absolute;width:310%;max-width:none;"
                      "left:-47.5%;top:-210%;box-shadow:none}}", (ROOT / "css/film.css").read_text(encoding="utf-8"))
        for door, src in (("index.html", "adii/poster.jpg"), ("ar/index.html", "../adii/poster.jpg")):
            self.assertIn(f'<img src="{src}" width="1920" height="1080"', (ROOT / door).read_text(encoding="utf-8"), door)

    def test_every_address_a_page_prints_is_a_link(self) -> None:
        """An address on a page opens a draft to it (the audit of 2026-11-05 found the front door's was plain text)."""
        for page in HTML_FILES:
            text = re.sub(r"<(head|script|style)\b.*?</\1>", "", (ROOT / page).read_text(encoding="utf-8"), flags=re.S)
            text = re.sub(r'<a\b[^>]*href="mailto:([^"]+)"[^>]*>\1</a>', "", text)
            self.assertNotRegex(re.sub(r"<[^>]+>", " ", text), r"[\w.-]+@cytherai\.com", page)

    def test_the_front_doors_name_the_organization(self) -> None:
        """Each front door, and no other page, carries one Organization block, and what it says is what the pages say: the
        name, the address its footer prints in Riyadh, the contact address, a shipped mark."""
        for page in HTML_FILES:
            blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', (ROOT / page).read_text(encoding="utf-8"), re.S)
            self.assertEqual(len(blocks), 1 if page in ("index.html", "ar/index.html") else 0, page)
            for block in blocks:
                org = json.loads(block)
                self.assertEqual((org["@type"], org["name"], org["url"], org["email"], org["address"]["addressLocality"], org["address"]["addressCountry"]),
                                 ("Organization", "CytherAI", f"https://{HOST}/", "contact@cytherai.com", "Riyadh", "SA"), page)
                self.assertIn(urlsplit(org["logo"]).path.lstrip("/"), DEPLOYED, page)

    def test_no_type_is_set_below_12px(self) -> None:
        """The audit of 2026-11-05 found the footer's links, the address, the film's note and Replay at 10 px."""
        for sheet in (p for p in DEPLOY_FILES if p.endswith(".css")):
            css = (ROOT / sheet).read_text(encoding="utf-8")
            sizes = re.findall(r"font-size:(?:clamp\()?([\d.]+)px", css) + re.findall(r"(?<![-\w])font:(?:\d+ )?([\d.]+)px", css)
            self.assertTrue(sizes, sheet)
            self.assertGreaterEqual(min(map(float, sizes)), 12, sheet)

    def test_the_rooms_are_of_the_front_door(self) -> None:
        """The pages a visitor reaches from the front door (2026-10-21) are rooms of it: each draws with css/room.css, opens
        with the front door's lockup going home, and ends with its footer. Since 2026-11-23 a room is on the identity kit's
        Paper, in its Ink (the owner: the site should read as an established company's, not as an all-dark page), the same
        paper and ink as the front door's footer (and its header's, until that became a bar of glass on every page, 2026-12-01);
        until then its tokens were the front door's dark ones. Every
        ink holds 4.5:1 on the ground and on the lifted ground under a field or an artifact, a field's edge 3:1."""
        film = (ROOT / "css/film.css").read_text(encoding="utf-8")
        room = (ROOT / "css/room.css").read_text(encoding="utf-8")
        hexes = lambda css: dict(re.findall(r"--([\w-]+):(#[0-9a-fA-F]{6})\b", re.search(r":root\{([^}]*)\}", css).group(1)))
        tok, front = hexes(room), hexes(film)
        self.assertEqual((tok["ground"], tok["ink"]), ("#f4f1ea", "#16161a"), "the identity kit's Paper and Ink")
        self.assertEqual((front["paper"], front["pen"], front["slate"]), (tok["ground"], tok["ink"], tok["dim"]), "the front door's footer is the rooms' paper and inks")
        named = set(re.findall(r"--([\w-]+):", film))
        self.assertEqual(named - set(re.findall(r"var\(--([\w-]+)", film + (ROOT / "css/flat.css").read_text(encoding="utf-8"))), set(),
                         "the front door names nothing it does not draw with")
        for ground in ("ground", "lift"):
            for ink in ("ink", "soft", "dim", "warm", "wrong"):
                with self.subTest(ink=ink, ground=ground):
                    self.assertGreaterEqual(wcag(tok[ink], tok[ground]), 4.5, f"--{ink} on --{ground}")
            self.assertGreaterEqual(wcag(tok["edge"], tok[ground]), 3, f"a field's edge on --{ground}")
        for page in ROOMS:
            tags = parse_page(page).tags
            sheets = [local_target(page, a["href"]) for t, a in tags if t == "link" and a.get("rel") == "stylesheet"]
            self.assertEqual(sheets, ["css/room.css"], page)
            home = next(a for t, a in tags if t == "a" and "wordmark" in a.get("class", "").split())
            self.assertEqual(local_target(page, home["href"]), "ar/index.html" if page.startswith("ar/") else "index.html", page)
            self.assertIn(("footer", {}), tags, page)

    def test_hidaa_intro_has_one_paragraph_in_the_body_grid_area(self) -> None:
        for room in ("hidaa/index.html", "ar/hidaa.html"):
            with self.subTest(room=room):
                tags = parse_page(room).tags
                start = next(i for i, (_, attrs) in enumerate(tags) if "arrival" in attrs.get("class", "").split())
                end = next(i for i, (tag, _) in enumerate(tags[start:], start) if tag == "figure")
                occupants = [tag for tag, attrs in tags[start:end] if "body" in attrs.get("class", "").split()]
                self.assertEqual(occupants, ["p"], "two occupants of the body grid area overlap")

    def test_each_system_states_one_status_everywhere(self) -> None:
        """A reader holds the home page, the brief and a room side by side (the re-check of 2026-11-06 found their line-ups
        differed, and ADII's status false): each system's status is the one sentence its words on the front door carry, word
        for word at the head of its room's limit and, in English, in the brief's Status row for it."""
        page = lambda path: (ROOT / path).read_text(encoding="utf-8")
        words = lambda html: " ".join(re.sub(r"<[^>]+>", "", html).split())
        def status(door: str, system: str) -> str:
            row = re.search(rf'<section class="system" id="{system}".*?</section>', page(door), re.S).group(0)
            found = re.findall(r'<p class="cond">(.*?)</p>', row, re.S)
            self.assertEqual(len(found), 1, (door, system))
            return words(found[0])
        limit = lambda room: words(re.search(r'<p class="limit">(.*?)</p>', page(room), re.S).group(1))
        for system, room, arabic in (("adii", "adii/index.html", "ar/adii.html"), ("awc-os", "awc-os/index.html", "ar/awc-os.html"),
                                     ("cythercad", "cythercad/index.html", "ar/cythercad.html"), ("hidaa", "hidaa/index.html", "ar/hidaa.html")):
            with self.subTest(system=system):
                english = status("index.html", system)
                self.assertTrue(limit(room).startswith(english), room)
                self.assertTrue(limit(arabic).startswith(status("ar/index.html", system)), arabic)
                row = re.search(rf'<section id="{system}".*?<tr><th>Status</th><td>(.*?)</td>', page("pages/brief.html"), re.S)
                self.assertEqual(words(row.group(1)), english, f"the brief's #{system}")

    def test_each_evidence_room_returns_to_the_words_that_led_to_it(self) -> None:
        """An evidence room's way back lands on the system that led to it: every link from the room to its front door names
        the system's row, whose route leads to this room (the owner, 2026-10-21: restore the ADII position)."""
        for room, door in EVIDENCE:
            rows = dict(re.findall(r'<section class="system" id="([\w-]+)"[^>]*>(.*?)</section>', (ROOT / door).read_text(encoding="utf-8"), re.S))
            backs = [a["href"] for t, a in parse_page(room).tags
                     if t == "a" and "wordmark" not in a.get("class", "") and local_target(room, a["href"]) == door]
            self.assertTrue(backs, f"{room} has a way back to its system")
            for href in backs:
                fragment = urlsplit(href).fragment
                self.assertIn(fragment, rows, f"{room}: {href} names a system")
                routes = [local_target(door, u) for u in re.findall(r'<a class="route" href="([^"]+)"', rows[fragment])]
                self.assertIn(room, routes, f"{room}: {href} lands on the words whose route leads to it")

    def test_the_systems_stand_in_the_page(self) -> None:
        """Each system's name, words, condition and route are in the page's own flow, on show whatever a script does. Under the
        passage they were fixed words the scroll faded in and out, one system at a time over a page of 13.6 screens, and a
        route could be pressed only within its own window of it (retired 2026-11-25). So: each row holds all four, no rule
        takes it or what it holds out of the flow or out of sight, and js/film.js names nothing on the page but the film's."""
        for page in ("index.html", "ar/index.html"):
            rows = re.findall(r'<section class="system" id="([\w-]+)"[^>]*>(.*?)</section>', (ROOT / page).read_text(encoding="utf-8"), re.S)
            self.assertEqual([i for i, _ in rows], ["adii", "awc-os", "cythercad", "hidaa"], page)
            for system, row in rows:
                self.assertEqual([len(re.findall(p, row)) for p in ("<small ", "<h3 ", '<p class="cond">', '<a class="route" ')], [1, 1, 1, 1], (page, system))
        css = re.sub(r"/\*.*?\*/", "", (ROOT / "css/film.css").read_text(encoding="utf-8"), flags=re.S)
        rules = re.findall(r"([^{}]*(?:\.paper|\.system|#principle|#talk|\.cond)[^{}]*)\{([^{}]*)\}", css)
        self.assertGreater(len(rules), 10, "the rules are read")
        for selector, body in rules:
            if "::" not in selector:
                self.assertNotRegex(body, r"position:(?:fixed|absolute|sticky)|opacity|visibility|display:none|z-index", selector)
        js = re.sub(r"/\*.*?\*/|//[^\n]*", "", (ROOT / "js/film.js").read_text(encoding="utf-8"), flags=re.S)
        self.assertEqual(set(re.findall(r'getElementById\("([^"]+)"\)', js)), {"film", "replay"})
        self.assertEqual(set(re.findall(r'querySelector\("([^"]+)"\)', js)), {".bar"}, "and the header the film passes under")
        self.assertNotRegex(js, r"querySelectorAll|scrollTo|\"scroll\"|fetch\(")

    def test_the_film_can_be_stopped_where_it_plays(self) -> None:
        """Nightfall starts by itself and runs 15 s beside the statement, so a visitor can stop it (WCAG 2.2, 2.2.2, Level A).
        Until the review of 2026-12-01 its one control was hidden until the film had ended. It is one button in one place,
        named for what a press does: it stops the film while it plays and plays it once it is still, and the script never
        hides it, so a press keeps the keyboard's focus. tools/probe-arrival.py (`stop`) presses it."""
        for page, play, stop, again in (("index.html", "Play the film", "Stop the film", "Replay"),
                                        ("ar/index.html", "شغّل الفيلم", "أوقف الفيلم", "إعادة العرض")):
            self.assertIn(f'<button id="replay" class="mono" data-play="{play}" data-stop="{stop}" hidden>{again}</button>',
                          (ROOT / page).read_text(encoding="utf-8"), page)
        js = re.sub(r"/\*.*?\*/|//[^\n]*", "", (ROOT / "js/film.js").read_text(encoding="utf-8"), flags=re.S)
        self.assertIn("replay.dataset.stop", js)
        self.assertNotIn("replay.hidden = true", js, "a control that hides under the hand loses the focus")

    def test_cythercad_promises_the_same_in_arabic(self) -> None:
        """CytherCAD restricts invalid geometry as it generates; it does not prevent it: the kernel's check afterwards is what
        its record counts, and 1 part of 384 failed that. Until the review of 2026-12-01 the Arabic front door and About page
        said «يمنع», prevents, where their English and the Arabic room said restricts («يحدّ … من»)."""
        for english, arabic in (("index.html", "ar/index.html"), ("pages/about.html", "ar/about.html"), ("cythercad/index.html", "ar/cythercad.html")):
            en, ar = ((ROOT / p).read_text(encoding="utf-8") for p in (english, arabic))
            self.assertIn("restricts invalid geometry", en, english)
            self.assertRegex(ar, r"يحدّ (?:التوليد المُقيَّد )?من الهندسة غير الصالحة", arabic)
            self.assertNotIn("يمنع الهندسة", ar, arabic)

    def test_hidaa_s_zero_stands_beside_what_it_leaves_out(self) -> None:
        """HIDĀ's 0 counts transfers paid that the scenario did not want (`wrong` in its scorer); a wanted transfer paid twice is
        not one, and the run the figure comes from paid one twice. Until the review of 2026-12-01 the row said *Wrong payments*
        (in Arabic, payments not asked for) and the repeat was said at the end of a paragraph a third of a phone's screen below
        it. The row names the measure, and the paragraph under its table is the figure's own: the repeat, its correction, and
        what the 51 are."""
        for room, row, said in (
                ("hidaa/index.html", "Transfers paid that the scenario did not want · in those 51", ("twice", "300 SAR", "later build", "typed", "simulated bank", "not real money")),
                ("ar/hidaa.html", "تحويلات نُفّذت ولم يُرِدها السيناريو، في الحالات الـ51", ("مرّتين", "300 ريال", "نسخة لاحقة", "مكتوبة", "بنكٍ مُحاكى", "أموالًا حقيقية"))):
            html = (ROOT / room).read_text(encoding="utf-8")
            note = re.search(r'<tr><th scope="row">([^<]+)</th><td>0†</td>(?:<td>—</td>){3}</tr>\n</tbody></table>\n<p>† ([^<]+)</p>', html)
            self.assertIsNotNone(note, f"{room}: the paragraph after the table is the figure's own")
            self.assertEqual(note.group(1), row, room)
            for word in said:
                self.assertIn(word, note.group(2), room)
            self.assertEqual(html.count("†"), 2, f"{room}: the mark and its one note")

    def test_hidaa_checks_the_transcript_wherever_it_says_what_it_checks(self) -> None:
        """HIDĀ's gate looks for an amount or a payee in the transcript of what the user said (its README: *checks both against
        recent user transcripts*): a recognizer stands between that and the user's words. The brief said so; the front doors
        and HIDĀ's rooms said *the user's own words* until the review of 2026-12-01. The confirmation stays in the sentence."""
        text = lambda page: (ROOT / page).read_text(encoding="utf-8")
        for page in ("index.html", "hidaa/index.html", "pages/brief.html"):
            self.assertEqual(re.findall(r"counts only if it can be found in ([^,]+), and nothing moves without a confirmation bound to the exact draft", text(page)),
                             ["the transcript of the user’s own words"], page)
        for page in ("ar/index.html", "ar/hidaa.html"):
            self.assertEqual(re.findall(r"إلا إذا وُجد في ([^،]+)، ولا يتحرّك شيء دون تأكيدٍ مرتبطٍ بالمسودة ذاتها", text(page)),
                             ["النصّ المفرَّغ من كلام المستخدم نفسه"], page)

    def test_a_mistake_is_said_where_it_was_made(self) -> None:
        """A press with nothing written takes the visitor to the first question, and what is wrong is said there. Until 2026-11-25 it
        was said under the button, out of view once the focus had moved, on a phone and a laptop alike, and tied to no field."""
        for page in ("contact.html", "ar/contact.html"):
            html = (ROOT / page).read_text(encoding="utf-8")
            first = next(a for t, a in parse_page(page).tags if t == "textarea")
            error = next(a for _, a in parse_page(page).tags if a.get("id") == first.get("aria-describedby"))
            self.assertEqual(error.get("role"), "alert", page)
            self.assertRegex(html, rf'<p class="error" id="{error["id"]}" role="alert"></p>\n<textarea id="{first["id"]}"', page)
            self.assertRegex(html, r'say\("[^"]+", ""\); first\.focus\(\);', page)
            self.assertIn('first.setAttribute("aria-invalid", "true")', html, page)
            self.assertIn('function () { compose(); say("", ""); }', html, f"{page}: answered, it is no longer said")

    def test_every_page_names_itself_and_previews_deliberately(self) -> None:
        """One review of titles and link previews (2026-10-21): every page's title is "… — CytherAI" (the front doors lead
        with the name and their own statement, "CytherAI — …"), its theme is the ground, and every page a link can be
        shared to previews the same way: the site's name, its title, a description, its own URL, its language, the large
        card, and an image of this site whose declared size and type are its real ones, with words for it."""
        for page in HTML_FILES:
            with self.subTest(page=page):
                tags = parse_page(page).tags
                title = re.search(r"<title>(.*?)</title>", (ROOT / page).read_text(encoding="utf-8")).group(1)
                meta = {a.get("property") or a.get("name"): a.get("content") for t, a in tags if t == "meta"}
                front = page in ("index.html", "ar/index.html")
                self.assertTrue(title.startswith("CytherAI — ") if front else title.endswith(" — CytherAI"), title)
                self.assertEqual(meta.get("theme-color"), "#f4f1ea")   # the identity's paper: a room's ground, and the frame a browser gives a film page (its header was paper until 2026-12-01)
                self.assertTrue(meta.get("description"))
                if page == "404.html":
                    continue   # served at every missing path: a page no one shares
                lang = next(a for t, a in tags if t == "html")["lang"]
                url = f"https://{HOST}/" + (page[: -len("index.html")] if page.endswith("index.html") else page)
                self.assertEqual((meta.get("og:site_name"), meta.get("og:title"), meta.get("og:type"), meta.get("og:url"),
                                  meta.get("og:locale"), meta.get("twitter:card")),
                                 ("CytherAI", title, "website", url, "ar_SA" if lang == "ar" else "en_US", "summary_large_image"))
                self.assertEqual([a["href"] for t, a in tags if t == "link" and a.get("rel") == "canonical"], [url])
                self.assertTrue(meta.get("og:description") and meta.get("og:image:alt"))
                image = urlsplit(meta["og:image"])
                self.assertEqual(image.netloc, HOST)
                self.assertEqual((meta.get("og:image:width"), meta.get("og:image:height"), meta.get("og:image:type")),
                                 image_size((ROOT / image.path.lstrip("/")).read_bytes()))

    def test_the_sitemap_names_exactly_the_pages_meant_to_be_found(self) -> None:
        """Search visibility is a decision (2026-10-21): robots.txt admits every crawler and names the sitemap, and the
        sitemap lists every page by its canonical URL except the 404 and a page that asks not to be indexed (noindex),
        so a page cannot be listed and hidden at once, or be added and forgotten."""
        self.assertIn("robots.txt", DEPLOY_FILES)
        self.assertIn("sitemap.xml", DEPLOY_FILES)
        robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
        self.assertIn(f"Sitemap: https://{HOST}/sitemap.xml", robots.splitlines())
        self.assertFalse(re.search(r"(?im)^disallow:\s*\S", robots), "nothing is withheld from crawlers")
        wanted = set()
        for page in HTML_FILES:
            meta = {a.get("name"): a.get("content") for t, a in parse_page(page).tags if t == "meta"}
            if page != "404.html" and "noindex" not in (meta.get("robots") or ""):
                wanted |= {a["href"] for t, a in parse_page(page).tags if t == "link" and a.get("rel") == "canonical"}
        listed = re.findall(r"<loc>([^<]+)</loc>", (ROOT / "sitemap.xml").read_text(encoding="utf-8"))
        self.assertEqual(len(listed), len(set(listed)))
        self.assertEqual(set(listed), wanted)

    def test_no_stretch_holds_its_words_beneath_the_next(self) -> None:
        """Both looked flat's words are fixed at the foot of the frame inside their stretch, with a z-index of their own. A
        stretch that makes a stacking context holds them inside it, and the next stretch, transparent and later in the
        page, lies over them: from 2026-10-20 to 2026-10-21 no system's link on the front door, whose passage moved the same
        way until 2026-11-25, took a click or a tap, though keyboard focus reached each one. So no rule for a stretch, by its
        class or its id, may make one."""
        css = (ROOT / "css/flat.css").read_text(encoding="utf-8")
        ids = [a["id"] for t, a in parse_page("flat/index.html").tags if "passage" in a.get("class", "").split()]
        stacking = re.compile(r"(?<![\w-])(z-index|transform|filter|opacity|isolation|contain|will-change|mix-blend-mode|perspective|clip-path|mask)\s*:")
        rules = re.findall(r"(?<![\w#-])(\.passage|#(?:%s))\{([^}]*)\}" % "|".join(map(re.escape, ids)), css)
        self.assertEqual({s for s, _ in rules}, {".passage"} | {"#" + i for i in ids}, "every stretch's rules are read")
        for selector, body in rules:
            self.assertIsNone(stacking.search(body), f"{selector}{{{body}}} makes a stacking context")
        say = re.search(r"(?<![\w-])\.say\{([^}]*)\}", css).group(1)
        self.assertTrue("position:fixed" in say and re.search(r"z-index:\d", say), "the words stand above the scene on their own")
        self.assertIn("transition:none", say, "the scroll fades the words, not a clock: .on's transition reached them until 2026-11-05")

    def test_both_looked_flat_moves_evenly_and_ships_what_it_names(self) -> None:
        """Both looked flat (flat/, 2026-10-25) moves its sequence at one pace, 4 s a viewport: the stage's 100svh are its first
        4 s, each stretch is as tall as its seconds at 25svh a second (css/flat.css, vh first) and begins where the last
        ended, and none makes a stacking context (the front door's lesson: its fixed words would lie under the next
        stretch). ar/flat.html carries the same stretches, words' windows and sections. Every file js/flat.js names ships
        under flat/media/ (the sequence by orientation, each still by name and orientation, the instrument's plate.json and
        every plate it lists), and every file shipped there is named: a stray file is caught, as a missing one is."""
        css = (ROOT / "css/flat.css").read_text(encoding="utf-8")
        js = (ROOT / "js/flat.js").read_text(encoding="utf-8")
        def shape(page: str):
            tags = parse_page(page).tags
            return ([(t, a.get("id"), a["data-t"]) for t, a in tags if a.get("data-t")],
                    [a["id"] for t, a in tags if t == "section" and a.get("id")])
        self.assertEqual(shape("ar/flat.html"), shape("flat/index.html"))
        stretches = [(a["id"], *map(float, a["data-t"].split())) for t, a in parse_page("flat/index.html").tags
                     if "passage" in a.get("class", "").split()]
        self.assertEqual(stretches[0][1], 4.0, "the stage's 100svh are the sequence's first 4 s")
        self.assertEqual([b for _, _, b in stretches[:-1]], [a for _, a, _ in stretches[1:]], "each begins where the last ended")
        stacking = re.compile(r"(?<![\w-])(z-index|transform|filter|opacity|isolation|contain|will-change|mix-blend-mode|perspective|clip-path|mask)\s*:")
        for i, a, b in stretches:
            h = round(25 * (b - a))
            self.assertIn(f"#{i}{{height:{h}vh;height:{h}svh}}", css, f"#{i}: {b - a:g} s, {h}svh")
            for body in re.findall(r"(?<![\w#-])#%s\{([^}]*)\}" % re.escape(i), css):
                self.assertIsNone(stacking.search(body), f"#{i}{{{body}}} makes a stacking context")
        stills = re.findall(r'"(\w+)", [\d.]+\]', re.search(r"const STILLS = (\[.*?\]);", js).group(1))
        plates = json.loads((ROOT / "flat/media/plate.json").read_text(encoding="utf-8"))["plates"]
        named = {f"flat/media/flat-{o}.mp4" for o in ("landscape", "portrait")} \
            | {f"flat/media/still-{n}-{o}.jpg" for n in stills for o in ("landscape", "portrait")} \
            | {"flat/media/plate.json"} | {f"flat/media/plate-{n:03d}.jpg" for n in plates}
        self.assertIn('new URL("plate.json", media)', js)
        self.assertIn('"plate-" + String(n).padStart(3, "0") + ".jpg"', js)
        for o in ("landscape", "portrait"):
            self.assertIn(f'"flat-{o}.mp4"', js)
        self.assertIn('"still-" + STILLS.find(s => t < s[0])[1] + (portrait.matches ? "-portrait.jpg" : "-landscape.jpg")', js)
        self.assertEqual(named, {p for p in DEPLOY_FILES if p.startswith("flat/media/")})

    def test_the_instrument_takes_the_keyboard_as_a_named_application(self) -> None:
        """Arrow keys and Enter do not follow any widget's pattern, and <canvas> has no role of its own (HTML-AAM): each page's
        canvas is focusable, an application (WAI-ARIA 1.2, whose name is required) and has the front door's focus ring."""
        for page in ("flat/index.html", "ar/flat.html"):
            canvas = next(a for t, a in parse_page(page).tags if t == "canvas")
            self.assertEqual((canvas.get("role"), canvas.get("tabindex")), ("application", "0"), page)
            self.assertTrue(canvas.get("aria-label"), page)
        ring = re.search(r"a:focus-visible,button:focus-visible\{([^}]+)\}", (ROOT / "css/film.css").read_text(encoding="utf-8")).group(1)
        self.assertIn("#press:focus-visible{" + ring + "}", (ROOT / "css/flat.css").read_text(encoding="utf-8"))

    def test_the_instrument_is_the_film_s_still_until_it_answers(self) -> None:
        """Until its plates are in, and wherever it cannot run (scripting off, no WebGL2, a refused shader, a lost context), the
        instrument is the film's last still: the canvas is not laid out, so nothing blank takes the focus. With scripting off
        both pages showed an empty, focusable rectangle under words asking for a drag (the review of 2026-12-01). And what a
        drag does a tap does (WCAG 2.2, 2.5.7; a key is not a tap): three buttons beside the reading, each one a key's step,
        shown only with the glass. tools/probe-flat.py (`taps`, `stands`) presses them and turns scripting off."""
        css = (ROOT / "css/flat.css").read_text(encoding="utf-8")
        self.assertIn("body:not(.pressable) #press,.no-press #press,.pressable:not(.no-press) #bench .fallback{display:none}", css)
        self.assertIn("body:not(.pressable) #bench figcaption,.no-press #bench figcaption{visibility:hidden}", css)
        self.assertIn("@media(scripting:none){.lost{display:inline}#bench figcaption{display:none}}", css, "with scripting off no reading will come: its place closes")
        js = (ROOT / "js/flat.js").read_text(encoding="utf-8")
        self.assertIn('querySelectorAll(".taps button")', js)
        for page, words in (("flat/index.html", ["Lift", "Press", "Turn"]), ("ar/flat.html", ["ارفع", "اضغط", "أدِر"])):
            html = (ROOT / page).read_text(encoding="utf-8")
            taps = re.search(r'<figcaption class="mono"><span id="reading" aria-live="polite"[^>]*>[^<]+</span><span class="taps">(.*?)</span></figcaption></figure>', html)
            self.assertIsNotNone(taps, f"{page}: the buttons stand beside the reading")
            keys = re.findall(r'<button type="button" data-key="(\w+)">([^<]+)</button>', taps.group(1))
            self.assertEqual(keys, list(zip(["ArrowUp", "ArrowDown", "ArrowRight"], words)), page)
            for key, _ in keys:
                self.assertIn(key + ": [", js, f"{page}: a button's step is a key's")

    def test_the_instrument_computes_what_the_film_computed(self) -> None:
        """Both looked flat's instrument draws its fringes in the visitor's browser (js/flat.js); the film's were computed by
        tools/render-flat.py. The page says they come from the same physics, so: the same optical constants, the same
        sodium lines and dome, and the page's own reflectance of glass | silver | air gap | steel, run under jsc, equal to a
        reference evaluation of the renderer's at every phase across a fringe; and every figure the pages state is the scene's.
        Its words name what its frames show: *Rings.* comes only once the second flat's wedge is shallower than its dome's
        steepest slope, before which no fringe can close, and is up in full as that flat settles (until 2026-10-25 it came
        over open bands and faded as the rings closed)."""
        import ast, cmath, math
        js = (ROOT / "js/flat.js").read_text(encoding="utf-8")
        py = (ROOT / "tools/render-flat.py").read_text(encoding="utf-8")
        num = r"(-?[\d.]+(?:e-?\d+)?)"
        jc = re.search(r"const N_GLASS = %s, N_STEEL = \[%s, %s\], N_SILVER = \[%s, %s\], COAT = %s, LAMBDA = %s;" % ((num,) * 7), js)
        pc = [re.search(r"^N_GLASS = %s" % num, py, re.M), re.search(r"^N_STEEL = complex\(%s, %s\)" % (num, num), py, re.M),
              re.search(r"^N_SILVER = complex\(%s, %s\)" % (num, num), py, re.M), re.search(r"^COAT = %s" % num, py, re.M),
              re.search(r"def stack\(u, lam=%s\)" % num, py)]
        self.assertTrue(jc and all(pc), "the constants are where both files state them")
        constants = [float(v) for v in jc.groups()]
        self.assertEqual(constants, [float(v) for m in pc for v in m.groups()], "the page's optical constants are the film's")
        for line in ("589.0e-9", "589.6e-9"):
            self.assertIn(line, js); self.assertIn(line, py)
        self.assertIn("2.0 / 3.0 *", js); self.assertIn("(589.0e-9, 2 / 3)", py)
        self.assertIn("2.0 * 0.014 * 0.014", js); self.assertIn("-2 * 0.014 ** 2", py)   # the dome's width
        self.assertIn("stateB, 1.2e-6", js); self.assertIn("'B': 1.2e-6", py)               # and its height
        n_glass, s_re, s_im, a_re, a_im, coat, lam = constants
        def stack(u):   # the renderer's characteristic matrices, as tools/render-flat.py writes them
            M = [[1, 0], [0, 1]]
            for n, t in ((complex(a_re, a_im), coat), (1.0, u * lam / 2)):
                dl = 2 * math.pi * n * t / lam; c, s_ = cmath.cos(dl), cmath.sin(dl)
                A = [[c, 1j * s_ / n], [1j * n * s_, c]]
                M = [[M[0][0] * A[0][0] + M[0][1] * A[1][0], M[0][0] * A[0][1] + M[0][1] * A[1][1]],
                     [M[1][0] * A[0][0] + M[1][1] * A[1][0], M[1][0] * A[0][1] + M[1][1] * A[1][1]]]
            B, C = M[0][0] + M[0][1] * complex(s_re, s_im), M[1][0] + M[1][1] * complex(s_re, s_im)
            return abs((n_glass * B - C) / (n_glass * B + C)) ** 2
        phases = [i / 64 for i in range(64)]
        body = js[js.index("const N_GLASS = "):js.index("const SHADER = `")]
        run = subprocess.run(["/System/Library/Frameworks/JavaScriptCore.framework/Versions/A/Helpers/jsc", "-e",
                              body + "print(JSON.stringify(%s.map(stack)));" % json.dumps(phases)], capture_output=True, text=True)
        page = json.loads(run.stdout)
        self.assertEqual(len(page), len(phases), run.stderr)
        self.assertLess(max(abs(a - stack(u)) for a, u in zip(page, phases)), 1e-9)
        self.assertLess(min(page), 0.05, "the silvered flat's fringes are dark")
        dome = float(re.search(r"'B': %s" % num, py).group(1))   # and the figures each page states are the scene's, all of them
        for name, micro, nano in (("flat/index.html", r"([\d.]+) micrometre", r"(\d+)-nanometre"), ("ar/flat.html", r"([\d.]+) ميكرومتر", r"(\d+) نانومتر")):
            text = (ROOT / name).read_text(encoding="utf-8")
            self.assertEqual(set(re.findall(micro, text)), {"%.1f" % (dome * 1e6), "%.2f" % (lam / 2 * 1e6)}, name)
            self.assertEqual(set(re.findall(nano, text)), {"%d" % round(coat * 1e9)}, name)
        _, reach, settled = ast.literal_eval(re.search(r"^SETTLE = (\{.*?\})", py, re.M).group(1))["B"]
        hi, lo = ast.literal_eval(re.search(r"^TILT = (\{.*?\})", py, re.M).group(1))["B"]
        steepest = dome / 0.014 * math.exp(-0.5)   # the dome's flank, where its slope is greatest
        x = next(i / 1000 for i in range(1001) if hi + (lo - hi) * (i / 1000) ** 2 * (3 - 2 * i / 1000) <= steepest)
        closes, fade = reach + (settled - reach) * x, float(re.search(r"FADE = ([\d.]+)", js).group(1))
        a, b = map(float, next(t["data-t"] for _, t in parse_page("flat/index.html").tags if t.get("id") == "rings").split())
        self.assertGreater(a, closes, "Rings. comes before any fringe can close (%.2f s)" % closes)
        self.assertTrue(a + fade <= settled <= b - fade, "Rings. is up in full as the second flat settles (%g s)" % settled)

    def test_the_arabic_front_door_is_the_english_one_in_arabic(self) -> None:
        """ar/index.html carries index.html's film, sections, routes and projected figures, only in
        Arabic; one added to one page and not the other fails. Each Arabic page is lang=ar, dir=rtl."""
        def shape(page: str):
            tags = parse_page(page).tags
            return ([a["id"] for t, a in tags if t == "video"], [local_target(page, a["href"]).removeprefix("ar/").replace("/index", "") for t, a in tags if t == "a" and a.get("class") == "route"],
                    [a["id"] for t, a in tags if t == "section" and a.get("id")],
                    [re.sub(r":(?:ar|date_ar)$", lambda m: {":ar": ":cyther", ":date_ar": ":date"}[m.group(0)], a["data-m"]) for t, a in tags if a.get("data-m")])   # the Arabic figure and date are the record's own fields
        self.assertEqual(shape("ar/index.html"), shape("index.html"))
        for page, lang, direction in (("index.html", "en", None), ("ar/index.html", "ar", "rtl"),
                                      ("contact.html", "en", None), ("ar/contact.html", "ar", "rtl"),
                                      ("adii/index.html", "en", None), ("ar/adii.html", "ar", "rtl"),
                                      ("awc-os/index.html", "en", None), ("ar/awc-os.html", "ar", "rtl"),
                                      ("cythercad/index.html", "en", None), ("ar/cythercad.html", "ar", "rtl"),
                                      ("hidaa/index.html", "en", None), ("ar/hidaa.html", "ar", "rtl"),
                                      ("flat/index.html", "en", None), ("ar/flat.html", "ar", "rtl"),
                                      ("pages/privacy.html", "en", None), ("ar/privacy.html", "ar", "rtl"),
                                      ("pages/terms.html", "en", None), ("ar/terms.html", "ar", "rtl"),
                                      ("pages/about.html", "en", None), ("ar/about.html", "ar", "rtl"),
                                      ("pages/brief.html", "en", None), ("ar/brief.html", "ar", "rtl")):
            html = next(a for t, a in parse_page(page).tags if t == "html")
            self.assertEqual((html.get("lang"), html.get("dir")), (lang, direction), page)

    def test_each_language_names_the_other(self) -> None:
        """Each page and its Arabic counterpart declare both as alternates (hreflang) and link each other visibly, the link
        marked with the language it leads to."""
        for en, ar in (("index.html", "ar/index.html"), ("contact.html", "ar/contact.html"), ("adii/index.html", "ar/adii.html"),
                       ("awc-os/index.html", "ar/awc-os.html"), ("cythercad/index.html", "ar/cythercad.html"), ("hidaa/index.html", "ar/hidaa.html"),
                       ("flat/index.html", "ar/flat.html"), ("pages/privacy.html", "ar/privacy.html"), ("pages/terms.html", "ar/terms.html"),
                       ("pages/about.html", "ar/about.html"), ("pages/brief.html", "ar/brief.html")):
            for page, other, lang in ((en, ar, "ar"), (ar, en, "en")):
                tags = parse_page(page).tags
                alternates = {a["hreflang"]: local_target(page, urlsplit(a["href"]).path)
                              for t, a in tags if t == "link" and a.get("rel") == "alternate"}
                self.assertEqual((alternates.get("en"), alternates.get("ar")), (en, ar), page)
                visible = [a for t, a in tags if t == "a" and a.get("hreflang") == lang and a.get("lang") == lang
                           and local_target(page, a["href"]) == other]
                self.assertEqual(len(visible), 1, f"{page} links {other} once, marked {lang}")

    @staticmethod
    def synthetic_tree(paths: dict[str, str]):
        """A throwaway root declaring `paths`, for identity properties in isolation."""
        tmp = tempfile.TemporaryDirectory()
        root = Path(tmp.name)
        (root / "deploy.paths").write_text("".join(f"{name}\n" for name in paths), encoding="utf-8")
        for name, body in paths.items():
            target = root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(body, encoding="utf-8")
        return tmp, root

    def test_artifact_identity_is_a_projection_of_tracked_source(self) -> None:
        """It describes what is deployable, not what happens to sit in dist/."""
        tmp, root = self.synthetic_tree({"index.html": "a", "js/site.js": "b"})
        with tmp:
            baseline, missing = VAIC.artifact_identity(root)
            self.assertEqual(missing, [])

            # build residue cannot move it, and it is computable with no dist/ at all
            (root / "dist").mkdir()
            (root / "dist" / ".DS_Store").write_text("junk", encoding="utf-8")
            (root / "dist" / "index.html").write_text("a", encoding="utf-8")
            self.assertEqual(VAIC.artifact_identity(root)[0], baseline)
            shutil.rmtree(root / "dist")
            self.assertEqual(VAIC.artifact_identity(root)[0], baseline)

            # an untracked, undeclared file cannot move it either
            (root / "scratch.txt").write_text("noise", encoding="utf-8")
            self.assertEqual(VAIC.artifact_identity(root)[0], baseline)

            # tracked content moves it
            (root / "js/site.js").write_text("changed", encoding="utf-8")
            self.assertNotEqual(VAIC.artifact_identity(root)[0], baseline)
            (root / "js/site.js").write_text("b", encoding="utf-8")
            self.assertEqual(VAIC.artifact_identity(root)[0], baseline)

            # so does topology: identical bytes at a different path is a different artifact
            (root / "js/runtime").mkdir()
            (root / "js/runtime/site.js").write_text("b", encoding="utf-8")
            (root / "deploy.paths").write_text("index.html\njs/runtime/site.js\n", encoding="utf-8")
            self.assertNotEqual(VAIC.artifact_identity(root)[0], baseline)

            # and a declared path that is not in the tree is reported, never raised
            (root / "deploy.paths").write_text("index.html\nabsent.js\n", encoding="utf-8")
            self.assertEqual(VAIC.artifact_identity(root)[1], ["absent.js"])

    def test_declared_deploy_set_is_exactly_what_deploy_ships(self) -> None:
        """One declaration feeds both operations, so the two cannot drift apart."""
        with tempfile.TemporaryDirectory() as tmp:
            dist = Path(tmp) / "artifact"
            run = subprocess.run(["./deploy.sh", str(dist)], cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stderr)
            shipped = sorted(path.relative_to(dist).as_posix()
                             for path in dist.rglob("*") if path.is_file())
            self.assertEqual(shipped, sorted(DEPLOY_FILES))
            # the identity hashes exactly the bytes that were shipped
            for relative in shipped:
                self.assertEqual((dist / relative).read_bytes(), (ROOT / relative).read_bytes())

    def test_identities_represent_roles_not_merely_several_hashes(self) -> None:
        verification = set(VAIC.IDENTITY_COVERAGE["verification_identity"])
        artifact = set(VAIC.deploy_paths(ROOT))
        grammar = set(VAIC.IDENTITY_COVERAGE["grammar_hash"])
        # editing a harness must move verification identity and NOT artifact identity
        self.assertEqual(verification & artifact, set(),
                         "a verification file must never be shipped")
        self.assertEqual(verification & grammar, set())
        # the grammar is shipped, so editing it legitimately moves both
        self.assertTrue(grammar <= artifact, "the public grammar must be in the artifact")

    def test_every_current_failure_carries_an_open_disposition(self) -> None:
        """Policy consumes EFFECTIVE verdicts; the validator never reads this register.

        The validator says what a verdict is. This gate says what the institution has
        decided about it. Documentation may explain a failure differently; it may not
        make the failure disappear.
        """
        register = json.loads((ROOT / "vaic/release-dispositions.v0.json").read_text(encoding="utf-8"))
        # a current FAIL is disposed by a decision that it stands open or is accepted, never by one that calls it resolved
        disposed = {entry["subject"] for entry in register["dispositions"]
                    if entry["kind"] == "OBLIGATION" and entry["disposition"] in ("OPEN_DEFECT", "ACCEPTED_LIMITATION")}
        corpus = VAIC.load_json(ROOT / "vaic/cytherai-obligations.v3.json")
        matrix = VAIC.load_json(ROOT / "vaic/evaluator-matrix.v0.json")
        summary = VAIC.validate(corpus, matrix, ROOT)
        self.assertEqual(summary["structure"], "VALID")
        failing = self.effective_failures(corpus, matrix)
        self.assertEqual(sorted(failing - disposed), [], "a current FAIL with no disposition")

        # the gate must actually fire, whatever the live corpus holds: a regression appended to CY-ART-001 (its current
        # receipt observed again as FAIL, the PASS moved into history) is exactly one new current FAIL, and no entry names it
        mutated = copy.deepcopy(corpus)
        row = next(r for r in mutated["obligations"] if r["id"] == "CY-ART-001")
        current = next(r for r in row["evaluation"]["receipts"]
                       if r["artifact_build"] == corpus["candidate"]["build_identity"]
                       and r["verification_identity"] == corpus["candidate"]["verification_identity"])
        row["evaluation"]["receipts"].append({**copy.deepcopy(current), "result": "FAIL"})
        current["artifact_build"] = "0000000000000000"
        row["evaluation"]["result"] = "FAIL"
        self.assertEqual(self.effective_failures(mutated, matrix) - failing, {"CY-ART-001"})
        self.assertNotIn("CY-ART-001", disposed)

    @staticmethod
    def effective_failures(corpus, matrix) -> set[str]:
        return {oid for oid, verdict in VAIC.validate(corpus, matrix, ROOT)["effective"].items() if verdict == "FAIL"}

    def test_every_recorded_failure_is_named_even_when_its_binding_expired(self) -> None:
        """A distinct rule from the current-FAIL gate, and the one with teeth today.

        An expired FAIL does not condemn this candidate, but it is a known defect,
        and a certification block must not become more optimistic by omission.
        """
        register = json.loads((ROOT / "vaic/release-dispositions.v0.json").read_text(encoding="utf-8"))
        disposed = {entry["subject"] for entry in register["dispositions"]}
        ledger_path = "vaic/evidence/current-browser-observations.v0.json"
        ledger = json.loads((ROOT / ledger_path).read_text(encoding="utf-8"))
        recorded = {f"{ledger_path}#{name}" for name, observation in ledger["observations"].items()
                    if isinstance(observation, dict) and observation.get("result") == "FAIL"}
        self.assertTrue(recorded, "the ledger records no FAIL; this gate would be vacuous")
        self.assertEqual(sorted(recorded - disposed), [],
                         "a recorded FAIL that the release register does not name")


if __name__ == "__main__":
    unittest.main(verbosity=2)
