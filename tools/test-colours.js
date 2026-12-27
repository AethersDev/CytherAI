/* Every colour counts: what the piece says, counted again. Run from the repository's root (verify.sh):
     jsc tools/test-colours.js
   It loads the page's own words, layout and rule (every-colour-counts/words.js, layout.js, gl.js) and holds:
   T1  every figure the piece shows, as main.js works it out (FIG), to a count over all 16,777,216 colours made here from the
       definition alone: a colour's eight digits, how many of each, again and again
   T2  the rule's own tables, as the study's checker held them (make/check.mjs, node, until 2026-12-26): the answers left after
       each count, the shader's shuffle meeting every colour once, its unrank making every colour once and in its place
   T3  the ring: for 4 2 1 0 1 0 0 0 it is icon.svg's path, character for character (tools/render-mark.py writes that file, and
       tools/test-site.py holds it to the generator); for every answer it is one outline for each run of places that are not empty
   T4  the two languages name the same things, with the same figures in them, and each figure is one main.js can fill
   T5  the pages print no figure and no colour but those, and main.js types none
   Until 2026-12-26 the ring stood 22.5 degrees round from the mark, a place beginning where the mark centres it. */
var atob = s => { const A = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"; let out = "", b = 0, n = 0;   // jsc has none: the page decodes its layout with the browser's
  for (const c of s) { if (c === "=") break; b = (b << 6 | A.indexOf(c)) & 0xffff; n += 6; if (n >= 8) { n -= 8; out += String.fromCharCode(b >> n & 255); } } return out; };
load("every-colour-counts/words.js"); load("every-colour-counts/layout.js"); load("every-colour-counts/gl.js");
let failed = 0;
const expect = (what, got, want) => { const ok = String(got) === String(want); failed += !ok; print((ok ? "ok    " : "FAIL  ") + what + (ok ? "" : ": " + String(got).slice(0, 200) + ", not " + String(want).slice(0, 200))); };
const fmt = n => String(n).replace(/\B(?=(\d{3})+$)/g, ",");

/* T1: from the definition. A colour is its 24 bits; digit i is bit 7 - i of red, green and blue, as 4, 2 and 1 */
const digits = id => { const r = id >> 16, g = id >> 8 & 255, b = id & 255, d = []; for (let i = 0; i < 8; i++) d.push((r >> (7 - i) & 1) * 4 + (g >> (7 - i) & 1) * 2 + (b >> (7 - i) & 1)); return d; };
const tally = d => { const c = [0, 0, 0, 0, 0, 0, 0, 0]; for (const x of d) if (x < 8) c[x]++; return c; };
const MARK = "42101000", fate = new Map();                                      // an answer's end, and the counts it takes from there
function end(answer) {
  const key = answer.join(""); let f = fate.get(key); if (f) return f;
  let d = answer, steps = 0; const seen = [];
  while (!seen.includes(d.join(""))) { seen.push(d.join("")); d = tally(d); steps++; }
  const loop = seen.slice(seen.indexOf(d.join("")));
  f = { rests: loop.length === 1, on: loop.slice().sort().join(" "), into: seen.indexOf(d.join("")) }; fate.set(key, f); return f;
}
let rest = 0, swap = 0, own = [], eights = 0, most = 0, mostHas = 0; const flowers = new Map(), steps = Array(10).fill(0);
for (let id = 0; id < 1 << 24; id++) {
  const d = digits(id), a = tally(d), key = a.join(""), f = end(a), n = d.join("") === key ? 0 : f.into + 1;   // counts until it stands on its end
  flowers.set(key, (flowers.get(key) || 0) + 1); if (a.includes(8)) eights++; if (d.join("") === key) own.push(d.join(""));
  if (f.rests) rest++; else swap++; steps[Math.min(9, n)]++;
}
for (const n of flowers.values()) if (n > most) most = n;
expect("T1 colours", flowers.size && rest + swap, TOTAL);
expect("T1 ends", [...new Set([...fate.values()].map(f => f.on))].sort(), ["42101000", "43000100 51011000"]);
expect("T1 colours that describe themselves", own, MARK);
expect("T1 colours that answer with an 8", eights, 8);
const AT_REST = MASS[7][N_SIENNA], FIG = { total: fmt(TOTAL), flowers: fmt(LEFT[1]), crown: fmt(SIZE[nodeOf([0, 1, 2, 3, 4, 5, 6, 7])]), rest: fmt(AT_REST), pair: fmt(TOTAL - AT_REST), restOthers: fmt(AT_REST - 1), pairOthers: fmt(TOTAL - AT_REST - 1), mark: hexOf(SIENNA) };
expect("T1 main.js's figures", JSON.stringify(FIG), JSON.stringify({ total: fmt(1 << 24), flowers: fmt(flowers.size), crown: fmt(most), rest: fmt(rest), pair: fmt(swap), restOthers: fmt(rest - 1), pairOthers: fmt(swap - 1), mark: "#804028" }));
expect("T1 main.js works them out as this file does", /const AT_REST = MASS\[7\]\[N_SIENNA\], FIG = \{ total: fmt\(TOTAL\), flowers: fmt\(LEFT\[1\]\), crown: fmt\(SIZE\[nodeOf\(\[0, 1, 2, 3, 4, 5, 6, 7\]\)\]\), rest: fmt\(AT_REST\), pair: fmt\(TOTAL - AT_REST\), restOthers: fmt\(AT_REST - 1\), pairOthers: fmt\(TOTAL - AT_REST - 1\), mark: hexOf\(SIENNA\) \};/.test(read("every-colour-counts/main.js")), true);
expect("T1 the colours of the two that swap", [hexOf(ROSE), hexOf(VIOLET)], "#804044,#8000D8");

/* T2: the rule's tables */
expect("T2 answers left after each count", LEFT.slice(1, 9), "6435,22,12,9,6,5,4,3");
{ let eight = 0; for (let k = 0; k < SEVEN; k++) if (future(NODES[k]).findIndex(isEnd) === 7) eight += SIZE[k]; expect("T2 colours that need eight counts", eight, 40320); }
{ const seen = new Uint8Array(1 << 24); let twice = 0;
  for (let v = 0; v < 1 << 24; v++) { let x = (Math.imul(v, 0x5bd1e995) + 0x3c6ef3) & 0xffffff; x ^= x >>> 11; x = Math.imul(x, 0x2c1b3c6d) & 0xffffff; x ^= x >>> 13; twice += seen[x]++ > 0; }
  expect("T2 colours the shader's shuffle repeats", twice, 0); }
{ const f = Math.fround, seen = new Uint8Array(1 << 24); let made = 0, wrong = 0;
  for (let k = 0; k < SEVEN; k++) for (let q = 0; q < SIZE[k]; q++) {
    let r = q, m = SIZE[k], id = 0; const p = NODES[k].slice();
    for (let i = 0; i < 8; i++) for (let d = 0; d < 8; d++) { const s = Math.floor(f(f(f(m * p[d]) / (8 - i)) + .5)); if (r < s) { id = id * 8 + d; m = s; p[d]--; break; } r -= s; }
    made++; wrong += seen[id]++ > 0;
    if (made % 211 === 0) { const g = digitsOf(id); wrong += nodeOf(g) !== k || rankOf(g) !== q || idOf(digitsFromRgb(rgbOf(g))) !== id; }
  }
  expect("T2 colours the shader makes from their places", made, 1 << 24); expect("T2 of them wrong or repeated", wrong, 0); }
{ let off = 0; for (let id = 0; id < 1 << 24; id += 4099) { const d = digits(id); off += digitsFromRgb([id >> 16, id >> 8 & 255, id & 255]).join("") !== d.join("") || rgbOf(d).join() !== [id >> 16, id >> 8 & 255, id & 255].join() || count(d).join("") !== tally(d).join(""); }
  expect("T2 the page's digits, colours and count differ from the definition's", off, 0); }

/* T3: the ring */
expect("T3 the ring of 4 2 1 0 1 0 0 0 is the icon's path", ringPath(SIENNA), /<path d="([^"]+)"/.exec(read("icon.svg"))[1]);
{ let wrong = 0; for (let k = 0; k < SEVEN; k++) { const d = NODES[k]; if (d.includes(8)) continue;
    const runs = d.every(x => x) ? 1 : d.filter((x, i) => x && !d[(i + 7) % 8]).length, path = ringPath(d);
    wrong += (path.match(/M/g) || []).length !== runs || (path.match(/Z/g) || []).length !== runs || /NaN|-0\.000/.test(path); }
  expect("T3 answers whose ring is not one outline for each run of places", wrong, 0); }

/* T4: the two languages */
const holes = s => (String(s).match(/\{\w+\}/g) || []).sort().join(), fills = new Set(Object.keys(FIG).concat(["n", "kin", "i"]).map(k => "{" + k + "}"));
expect("T4 the Arabic names what the English names", Object.keys(WORDS.ar).sort(), Object.keys(WORDS.en).sort());
expect("T4 names whose figures differ between the languages", Object.keys(WORDS.en).filter(k => k !== "askAll" && holes(WORDS.en[k]) !== holes(WORDS.ar[k])), "");
expect("T4 figures main.js cannot fill", Object.values(WORDS.en).concat(Object.values(WORDS.ar)).flatMap(v => String(v).match(/\{\w+\}/g) || []).filter(h => !fills.has(h)), "");
expect("T4 a line for each of the eight counts", [WORDS.en.counts.length, WORDS.ar.counts.length], "8,8");
expect("T4 names main.js asks for that the words lack", [...new Set((read("every-colour-counts/main.js").match(/tx\("(\w+)"/g) || []).map(m => m.slice(4, -1)))].filter(k => !(k in WORDS.en)), "");

/* T5: no figure of its own */
const printed = new Set([FIG.total, FIG.crown, FIG.rest, FIG.pair]), codes = new Set(["#000000", "#FFFFFF", "#804028", "#804044", "#8000D8", "#0A84FF"]);
for (const page of ["every-colour-counts/index.html", "ar/every-colour-counts.html"]) {
  const body = read(page).replace(/^[\s\S]*<body>/, "");
  expect("T5 " + page + " prints a figure the rule does not give", (body.match(/\d{1,3}(,\d{3})+/g) || []).filter(n => !printed.has(n)), "");
  expect("T5 " + page + " prints a colour the piece does not name", (body.match(/#[0-9A-Fa-f]{6}\b/g) || []).filter(c => !codes.has(c.toUpperCase())), "");
}
expect("T5 figures typed into main.js", read("every-colour-counts/main.js").replace(/\/\*[\s\S]*?\*\//g, "").replace(/\/\/.*$/gm, "").match(/\d,\d{3}/g) || [], "");   // its comments may name them
expect("T5 figures typed into the words", (read("every-colour-counts/words.js").match(/\d,\d{3}/g) || []), "");
print(failed ? failed + " FAILED" : "every colour counted: all hold");
if (failed) throw new Error("test-colours: " + failed + " failed");
