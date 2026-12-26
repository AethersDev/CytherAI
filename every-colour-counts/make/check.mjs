/* Check the figures the piece prints, and its arithmetic, over all 16,777,216 colours: node make/check.mjs */
import fs from "node:fs";
import vm from "node:vm";
const read = name => fs.readFileSync(new URL("../" + name, import.meta.url), "utf8");
vm.runInThisContext(read("layout.js") + read("gl.js") + ";globalThis.piece = { NODES, SIZE, SEVEN, LEFT, count, digitsOf, idOf, digitsFromRgb, rgbOf, nodeOf, rankOf, future, isEnd };");
const { NODES, SIZE, SEVEN, LEFT, count, digitsOf, idOf, digitsFromRgb, rgbOf, nodeOf, rankOf, future, isEnd } = globalThis.piece;
let failed = 0;
const expect = (what, got, want) => { const ok = String(got) === String(want); failed += !ok; console.log(ok ? "ok  " : "FAIL", what, ok ? got : `${got}, not ${want}`); };

/* every colour, by its answer: an answer's fate is the fate of all the colours that give it */
let rest = 0, swap = 0, eight = 0, own = [];
for (let k = 0; k < SEVEN; k++) {
  const f = future(NODES[k]), steps = f.findIndex(isEnd);
  if (f[steps].join("") === "42101000") rest += SIZE[k]; else swap += SIZE[k];
}
for (let id = 0; id < 1 << 24; id++) {
  let a = 0; for (let i = 0, x = id; i < 8; i++, x >>= 3) a += 8 ** (7 - (x & 7));   // the count, as a number in base 8
  if (a === id) own.push(id);
}
for (let k = 0; k < SEVEN; k++) if (future(NODES[k]).findIndex(isEnd) === 7) eight += SIZE[k];
expect("colours that come to rest", rest, 2116800);
expect("colours that change places for ever", swap, 14660416);
expect("colours that need eight counts", eight, 40320);
expect("colours that describe themselves", own.map(id => digitsOf(id).join("")), "42101000");
expect("answers left after each count", LEFT.slice(1, 9), "6435,22,12,9,6,5,4,3");

/* the shader's shuffle meets every colour once */
{ const seen = new Uint8Array(1 << 24); let twice = 0;
  for (let v = 0; v < 1 << 24; v++) { let x = (Math.imul(v, 0x5bd1e995) + 0x3c6ef3) & 0xffffff; x ^= x >>> 11; x = Math.imul(x, 0x2c1b3c6d) & 0xffffff; x ^= x >>> 13; twice += seen[x]++ > 0; }
  expect("colours the shuffle repeats", twice, 0); }

/* the shader's unrank, in 32-bit floats, makes every colour once and in its own place */
{ const f = Math.fround, seen = new Uint8Array(1 << 24); let made = 0, wrong = 0;
  for (let k = 0; k < SEVEN; k++) for (let q = 0; q < SIZE[k]; q++) {
    let r = q, m = SIZE[k], id = 0; const p = NODES[k].slice();
    for (let i = 0; i < 8; i++) for (let d = 0; d < 8; d++) { const s = Math.floor(f(f(f(m * p[d]) / (8 - i)) + .5)); if (r < s) { id = id * 8 + d; m = s; p[d]--; break; } r -= s; }
    made++; wrong += seen[id]++ > 0;
    if (made % 211 === 0) { const g = digitsOf(id); wrong += nodeOf(g) !== k || rankOf(g) !== q || idOf(digitsFromRgb(rgbOf(g))) !== id; }
  }
  expect("colours made from their places", made, 1 << 24); expect("of them wrong or repeated", wrong, 0); }
process.exit(failed ? 1 : 0);
