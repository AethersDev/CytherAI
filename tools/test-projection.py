#!/usr/bin/env python3
"""test-projection.py — the manifest is the only authority for the facts the pages print.

P1  the committed pages equal their projection (tools/project-manifest.py --check);
P2  the validation display rows are the checksum-bearing identifiers, in order;
P3  the brief and CytherCAD's rooms print every identifier (a new record cannot be silently omitted); the
    front doors print the record's one figure and its date, each in its language, and no other projection or count
    (from 2026-10-21 to 2026-12-01 they printed none: the comparison they had printed, 0.00% against DeepCAD's 10.00%
    on "an external benchmark", was not what the run's own record shows; docs/deploy.md §5ad);
P4  a projected value corrupted in a page is detected;
P5  an unknown projection name is refused by the manifest itself, and never written;
P6  a manifest edit moves every printed site of the value it owns, on every page, and nothing else;
P7  no figure the record holds, printed or not (each display field of each row), survives as text outside a marked
    element, anywhere in a page's text.

The drawing set's P8 (CL-02's runtime read-back) and P9 (Sheet 7's obligations block) retired
with it on 2026-10-04 and run against its snapshot: backup/drawing-set-v1/verify.sh.

Run: python3 tools/test-projection.py   ·   exit nonzero on any failure.
"""
import json, os, re, shutil, subprocess, sys, tempfile
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import importlib
PM = importlib.import_module("project-manifest")
fails = []
def check(cond, name):
    print(("PASS  " if cond else "FAIL  ") + name)
    if not cond: fails.append(name)

pages = {p: open(os.path.join(ROOT, p), encoding="utf-8").read() for p in PM.PAGES}
names = {p: PM.names_in(s) for p, s in pages.items()}
values, record = PM.projections([n for ns in names.values() for n in ns])
FIGURE = "validation:T2C192-INV-1-384:cyther"

# P1
run = subprocess.run([sys.executable, "-B", os.path.join(ROOT, "tools/project-manifest.py"), "--check"], capture_output=True, text=True)
check(all(PM.project(s, values) == s for s in pages.values()) and run.returncode == 0 and run.stdout.startswith("0 page(s) stale"),
      "P1 committed pages equal their projection (%d marked facts)%s" % (sum(len(v) for v in names.values()), "" if run.returncode == 0 else " — " + run.stdout + run.stderr))
# P1 again where the locale is not UTF-8: the record's words are (· ’ and the Arabic figure), and so are the pages
latin = subprocess.run([sys.executable, "-B", os.path.join(ROOT, "tools/project-manifest.py"), "--check"], capture_output=True,
                       env=dict(os.environ, LC_ALL="en_US.ISO8859-1", PYTHONUTF8="0", PYTHONCOERCECLOCALE="0"))   # its output is in that locale: bytes here
check(latin.returncode == 0, "P1 the projector reads the record as UTF-8 under a Latin-1 locale%s" % ("" if latin.returncode == 0 else " — " + (latin.stdout + latin.stderr).decode("latin-1").strip()[-200:]))
# P2
check(record["ids"] == record["index"], "P2 VALIDATION rows are validation_index, in order: %s" % record["index"])
rows = json.loads(PM.jsc(os.path.join(ROOT, "js/manifest.js"), "-e", "print(JSON.stringify(CytherManifest.VALIDATION))"))
# a figure inside a longer field is a field of its own, or P7 could not find a page's copy of it (the test's date, its 192 descriptions)
check(all(isinstance(r.get("date"), str) and isinstance(r.get("descriptions"), str) and r["date"] in r["metric"] and r["descriptions"] in r["metric"]
          and not re.search(r"(?<![A-Za-z])\d", r["metric"].replace(r["date"], "").replace(r["descriptions"], "")) for r in rows),
      "P2 a row's metric holds no figure but its date and its descriptions, each a field of its own")
# P3
for page in ("pages/brief.html", "cythercad/index.html", "ar/cythercad.html"):
    printed = {n.split(":")[1] for n in names[page] if n.startswith("validation:") and n.endswith(":cyther")}
    check(printed == set(record["index"]), "P3 %s prints every validation identifier" % page)
check(names["index.html"] == [FIGURE, "validation:T2C192-INV-1-384:date"] and names["ar/index.html"] == ["validation:T2C192-INV-1-384:ar", "validation:T2C192-INV-1-384:date_ar"],
      "P3 the front doors print the record's one figure and its date, each in its language, and no other projection: %s · %s" % (names["index.html"], names["ar/index.html"]))
served = [line for line in open(os.path.join(ROOT, "deploy.paths"), encoding="utf-8").read().split() if line.endswith(".html")]
check(sorted(PM.PAGES) == sorted(served), "P3 every served page is projected and checked, not a list of five: a mark on any other was never read (%d of %d)" % (len(PM.PAGES), len(served)))
# P4 — on CytherCAD's room, which prints the record's figure
idx = pages["cythercad/index.html"]
corrupt = idx.replace('data-m="%s">1 of 384<' % FIGURE, 'data-m="%s">0 of 384<' % FIGURE, 1)
check(corrupt != idx and PM.project(corrupt, values) == idx, "P4 a corrupted projected value is restored by projection — the check would report it stale")
marked = PM.project('<b data-m="x">a</b>', {"x": "< 1 of 384 & more"})
check(marked == '<b data-m="x">&lt; 1 of 384 &amp; more</b>' and PM.project(marked, {"x": "< 1 of 384 & more"}) == marked,
      "P4 a value is written as text, so the page it is written into can be projected again: %s" % marked)
# P5 — the manifest's own refusal (null), not a lookup the projector happens to miss; then the projector's
unknown = ["validation:nonsense:cyther", FIGURE + ":extra", "count:nonsense", "__checksum", "validation:T2C192-INV-1-384:id",
           "outcome:cad", "validation:T2C192-IR-0.00:deepcad"]   # the last two: the withdrawn comparison, refused
refusals = PM.projections(unknown)[0]
bogus = idx.replace('data-m="%s"' % FIGURE, 'data-m="validation:nonsense:cyther"', 1)
unwritable = idx.replace('<span data-m="%s">1 of 384</span>' % FIGURE, '<span data-m="%s"><b>1 of 384</b></span>' % FIGURE, 1)
def refused(source):
    try:
        PM.project(source, dict(values, **refusals)); return False
    except ValueError:
        return True
check(all(refusals[n] is None for n in unknown) and refused(bogus) and refused(unwritable) and unwritable != idx,
      "P5 an unknown projection name is null in the manifest and refused by the projector, as is a mark it cannot rewrite")
quoted = idx.replace('data-m="%s">1 of 384<' % FIGURE, "data-m='%s'>0 of 384<" % FIGURE, 1)
bare = idx.replace('data-m="%s">1 of 384<' % FIGURE, "data-m=%s>0 of 384<" % FIGURE, 1)
check(quoted != idx and bare != idx and refused(quoted) and refused(bare), "P5 a mark quoted another way, or not at all, is refused: it was passed over, wrong figure and all")
def said(fn):
    try:
        fn(); return "returned"
    except BaseException as exc:   # the assertion is on what was raised, whatever it was
        return "%s: %s" % (type(exc).__name__, exc)
# P6 — over every page and every name: the figure moves wherever it is printed, and nothing else moves
src = open(os.path.join(ROOT, "js/manifest.js"), encoding="utf-8").read()
assert src.count('cyther: "1 of 384"') == 1
scratch = tempfile.mkdtemp()                    # never inside the repository: verify.sh writes nothing there
try:
    mut = os.path.join(scratch, "manifest.js")
    open(mut, "w", encoding="utf-8").write(src.replace('cyther: "1 of 384"', 'cyther: "2 of 384"'))
    mv = PM.projections([n for ns in names.values() for n in ns], mut)[0]
    open(mut, "w", encoding="utf-8").write(src + "\n)(;\n")
    broken = said(lambda: PM.projections([FIGURE], mut))
finally:
    shutil.rmtree(scratch)
for p, source in pages.items():
    moved = PM.project(source, mv)
    owned = [m.group(3) for m in PM.MARK.finditer(source) if re.search("1 (of|من) 384", m.group(4))]
    check(moved.replace("2 of 384", "1 of 384").replace("2 من 384", "1 من 384") == source and all(re.search("2 (of|من) 384", mv[n]) for n in owned),
          "P6 %s: the figure 1 of 384→2 of 384 moves its %d printed site(s), and nothing it does not own" % (p, len(owned)))
check(broken.startswith("SystemExit") and "SyntaxError" in broken, "P5 a record that does not parse is refused in the engine's own words: %s" % " ".join(broken.split())[:160])
# P7 — every value the record holds (an Arabic room's figure is a field of its own), searched in the text a reader sees
class Text(HTMLParser):
    def __init__(self):
        super().__init__(); self.parts, self.skip = [], False
    def handle_starttag(self, tag, attrs):
        self.skip = tag in ("style", "script")
        self.parts.extend(v for k, v in attrs if k in ("content", "alt", "title", "aria-label") and v)   # what a preview or a screen reader prints
    def handle_endtag(self, tag): self.skip = False
    def handle_data(self, data):
        if not self.skip: self.parts.append(data)
held = [v for r in rows for k, v in r.items() if k not in ("id", "mark")]
figures = sorted({v for v in [*values.values(), *held] if isinstance(v, str) and re.search(r"\d", v)}, key=len, reverse=True)
def survivors(source):
    reader = Text(); reader.feed(PM.MARK.sub(lambda m: m.group(1) + m.group(5), source))
    return [f for f in figures if re.search(r"(?<![\d.])" + re.escape(f) + r"(?!\d)", " ".join(reader.parts))]
for p in PM.PAGES:
    check(not survivors(pages[p]), "P7 %s: no projected figure survives as text outside a marked element%s" % (p, "" if not survivors(pages[p]) else " — " + ", ".join(survivors(pages[p]))))
check(survivors("<p>in prose, 1 of 384 parts was invalid</p>") == ["1 of 384"], "P7 the search has teeth on prose")
check(survivors('<meta name="description" content="1 of 384 parts was invalid">') == ["1 of 384"], "P7 the search has teeth on what a link preview prints")

print()
if fails:
    print("PROJECTION LAWS: %d FAILURE(S)" % len(fails)); sys.exit(1)
print("PROJECTION LAWS: all pass")
