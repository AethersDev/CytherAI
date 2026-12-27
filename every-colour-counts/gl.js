/* The renderer. A grain is a number from 0 to 16,777,215 and nothing else: its colour, its answer, its flower and its
   place in it are worked out in the vertex shader from that number, so there is no particle data anywhere. */

const TOTAL = 1 << 24;

/* ---- the rule, on the CPU: the same arithmetic as the shader's, for the panel, the stems and the balls ---- */
const digitsOf = id => Array.from({ length: 8 }, (_, i) => (id >> (21 - 3 * i)) & 7);
const idOf = d => d.reduce((a, x) => a * 8 + x, 0);
const count = d => { const r = Array(8).fill(0); d.forEach(x => { if (x < 8) r[x]++; }); return r; };
/* digit i is layer i of the colour's code: 4 is red, 2 green, 1 blue, each layer counting for half as much as the one before */
const rgbOf = d => [2, 1, 0].map(b => d.reduce((a, x, i) => a | (((x >> b) & 1) << (7 - i)), 0));
const digitsFromRgb = ([r, g, b]) => Array.from({ length: 8 }, (_, i) => ((r >> (7 - i)) & 1) * 4 + ((g >> (7 - i)) & 1) * 2 + ((b >> (7 - i)) & 1));
const hexOf = d => "#" + rgbOf(d).map(x => x.toString(16).padStart(2, "0")).join("").toUpperCase();
/* the ring eight digits draw, in a square of 100: eight places round the centre, the first centred on the top and the rest anticlockwise, each as
   thick as its digit, every end cut along a ray. For 4 2 1 0 1 0 0 0 this is CytherAI's mark as tools/render-mark.py draws it, figure for
   figure (tools/test-colours.js holds it to icon.svg): each run of places that are not empty is one outline, the outer arc and then back
   along each place's inner edge */
function ringPath(d) {
  const R = 46, UNIT = 6.5, at = (deg, r) => { const a = deg * Math.PI / 180; return (50 - r * Math.sin(a)).toFixed(3) + " " + (50 - r * Math.cos(a)).toFixed(3); };
  const whole = d.every(x => x), starts = whole ? [0] : d.map((x, k) => x && !d[(k + 7) % 8] ? k : -1).filter(k => k >= 0);
  return starts.map(a => {
    let n = 1; while (n < 8 && d[(a + n) % 8]) n++;
    const lo = a * 45 - 22.5, hi = lo + 45 * n, arc = "A" + R.toFixed(1) + " " + R.toFixed(1) + " 0 ";
    let s = "M" + at(lo, R) + (whole ? arc + "1 0 " + at(lo + 180, R) + arc + "1 0 " + at(hi, R) : arc + (hi - lo > 180 ? 1 : 0) + " 0 " + at(hi, R));
    for (let j = n - 1; j >= 0; j--) { const k = a + j, r = R - UNIT * d[k % 8]; s += "L" + at(k * 45 + 22.5, r) + "A" + r.toFixed(3) + " " + r.toFixed(3) + " 0 0 1 " + at(k * 45 - 22.5, r); }
    return s + "Z";
  }).join("");
}

/* the 6,435 possible answers: eight numbers that add up to 8, in order */
const NODES = [];
(function list(left, parts, head) {
  if (parts === 1) { NODES.push([...head, left]); return; }
  for (let a = 0; a <= left; a++) list(left - a, parts - 1, [...head, a]);
})(8, 8, []);
const NODE_AT = new Map(NODES.map((c, i) => [c.join(""), i]));
const nodeOf = d => NODE_AT.get(count(d).join(""));
/* one state more: an answer with an 8 in it is no colour, since a layer stops at 7. Its own answer, seven 0s and one 8 that nobody
   can count, is 7 0 0 0 0 0 0 0, a colour again, but not one whose digits add up to 8 */
const SEVEN = NODES.push([7, 0, 0, 0, 0, 0, 0, 0]) - 1;
const FACT = [1, 1, 2, 6, 24, 120, 720, 5040, 40320];
const SIZE = NODES.map((c, i) => i === SEVEN ? 0 : c.reduce((m, x) => m / FACT[x], 40320));      // how many colours give this answer
const NEXT = NODES.map(c => c.includes(8) ? SEVEN : nodeOf(c));
const PETALS = NODES.map(c => c.filter(x => x).length);                    // a flower has a petal for each different digit in its colours
const HAS8 = NODES.map(c => c.includes(8));
const SIENNA = [4, 2, 1, 0, 1, 0, 0, 0], ROSE = [4, 3, 0, 0, 0, 1, 0, 0], VIOLET = [5, 1, 0, 1, 1, 0, 0, 0];
const [N_SIENNA, N_ROSE, N_VIOLET] = [SIENNA, ROSE, VIOLET].map(c => NODE_AT.get(c.join("")));
/* a colour's whole future, for eight counts and the ninth that shows whether it has come to rest */
function future(d) { const out = [d]; for (let i = 0; i < 9; i++) out.push(count(out[i])); return out; }
const isEnd = d => [SIENNA, ROSE, VIOLET].some(e => e.join("") === d.join(""));

/* ---- where things stand ---- */
const BIG = [-420, 120, 0], SMALL = [1750, -790, 760], FLOOR = -1290;
const CENTRE = [], OUT = [];
{
  const raw = Uint8Array.from(atob(LAYOUT), c => c.charCodeAt(0)), v = new Int16Array(raw.buffer);
  const fallsToSienna = i => { let n = i; for (let k = 0; k < 9; k++) n = NEXT[n]; return n === N_SIENNA; };
  for (let i = 0; i < SEVEN; i++) {
    const o = fallsToSienna(i) ? SMALL : BIG;
    CENTRE.push([v[i * 6] + o[0], v[i * 6 + 1] + o[1], v[i * 6 + 2] + o[2]]);
    OUT.push([v[i * 6 + 3] / 8000, v[i * 6 + 4] / 8000, v[i * 6 + 5] / 8000]);
  }
  const n = NEXT[SEVEN]; OUT[SEVEN] = OUT[n]; CENTRE[SEVEN] = CENTRE[n].map((x, k) => x + OUT[n][k] * 70);
}
const add = (a, b, s = 1) => a.map((x, i) => x + b[i] * s), sub = (a, b) => add(a, b, -1);
const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], len = a => Math.sqrt(dot(a, a)), unit = a => a.map(x => x / (len(a) || 1));
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const mixv = (a, b, t) => a.map((x, i) => x + (b[i] - x) * t);
/* the place in the order of all colours with the same eight digits */
function rankOf(d) {
  let c = count(d), m = c.reduce((a, x) => a / FACT[x], 40320), r = 0;
  d.forEach((x, i) => { const n = 8 - i; let below = 0; for (let j = 0; j < x; j++) below += c[j]; r += m * below / n; m = m * c[x] / n; c[x]--; });
  return Math.round(r);
}
const GOLD = 2.399963229728653;
function slotIn(node, rank) {   // GLSL's slotIn, below
  const m = SIZE[node], a = .56 * Math.sqrt(m), rho = .56 * Math.sqrt(rank + .5), th = rank * GOLD, q = rho / a;
  const u = OUT[node], h = Math.abs(u[1]) < .9 ? [0, 1, 0] : [1, 0, 0], x = unit(cross(h, u)), y = cross(u, x);
  const lobe = Math.cos(PETALS[node] * th), out = rho * .95 * (1 + .20 * q * q * lobe), lift = a * (.10 + .30 * q * q - .40 * q * q * q * q + .11 * q * q * lobe);
  return add(add(add(CENTRE[node], x, Math.cos(th) * out), y, Math.sin(th) * out), u, lift);
}
const SLOT = NODES.map((c, i) => HAS8[i] ? add(CENTRE[SEVEN], [Math.cos(c.indexOf(8) * .785) * 3, 0, Math.sin(c.indexOf(8) * .785) * 3]) : slotIn(NEXT[i], rankOf(c)));
SLOT[N_ROSE] = add(BIG, [-250, 0, 0]); SLOT[N_VIOLET] = add(BIG, [250, 0, 0]); SLOT[N_SIENNA] = SMALL.slice();
/* ANC[k][node]: where a colour with this answer stands after k + 1 counts. MASS[k][node]: how many stand there */
const ANC = [NODES.map((_, i) => i)]; for (let k = 1; k < 10; k++) ANC.push(ANC[k - 1].map(s => NEXT[s]));
const MASS = ANC.map(a => { const m = new Float64Array(NODES.length); a.forEach((s, i) => { m[s] += SIZE[i]; }); return m; });
const LEFT = [TOTAL, ...MASS.map(m => m.reduce((a, x) => a + (x > 0), 0))];       // different places still held after each count
const HEARTS = new Set([N_ROSE, N_VIOLET, N_SIENNA]);
const BRANCH = new Float64Array(NODES.length);                                  // how many colours pass down each stem
NODES.forEach((_, i) => { for (let n = i; !HEARTS.has(n); n = NEXT[n]) BRANCH[n] += SIZE[i]; });

/* one grain's place at time t, as the shader's place() has it for a grain that travels alone */
const ease = x => { x = Math.min(1, Math.max(0, x)); return x * x * x * (x * (6 * x - 15) + 10); };
function stemAt(n, t) {
  const c = CENTRE[n], s = SLOT[n], l = len(sub(c, s)) * .42, b = add(c, OUT[n], -l), d = add(s, OUT[NEXT[n]], l * .8), q = 1 - t;
  return c.map((x, i) => x * q * q * q + 3 * b[i] * q * q * t + 3 * d[i] * q * t * t + s[i] * t * t * t);
}
const stateNode = (d, k) => { let n = nodeOf(d); for (let i = 1; i < k; i++) n = NEXT[n]; return n; };   // the node a colour stands on after k counts, k > 0
function placeAlone(d, t) {
  const k = Math.floor(t), n1 = stateNode(d, k + 1), from = k ? SLOT[stateNode(d, k)] : slotIn(n1, rankOf(d)); if (t === k) return from;
  const f = ease(t - k), w = Math.min(1, f * 2.2), g = Math.min(1, Math.max(0, (f - .18) / .82)); if (f >= 1) return SLOT[n1];
  return mixv(mixv(from, stemAt(n1, g), ease(w)), SLOT[n1], ease((g - .8) / .2));
}

/* ---- shaders ---- */
const RULE_GLSL = `
precision highp float; precision highp int; precision highp sampler2D;
uniform sampler2D uRank, uNode, uAnc, uShadow;
uniform mat4 uView, uProj, uLight; uniform vec3 uEye, uSun;
uniform float uT, uBloom, uL[8], uHalf, uPx, uLod, uGrow; uniform float uHasShadow, uCrowd, uMark, uOpen, uReach; uniform vec4 uClear; uniform int uSienna; uniform uint uSeed; uniform vec3 uFace;
const uint MASK = 0xffffffu;
uint scatter(uint x) { x = (x * 0x5bd1e995u + 0x3c6ef3u) & MASK; x ^= x >> 11; x = (x * 0x2c1b3c6du) & MASK; return x ^ (x >> 13); }   // one to one on 24 bits
uint digit(uint id, int i) { return (id >> uint(21 - 3 * i)) & 7u; }
vec3 rgb(uint id) { uvec3 c = uvec3(0); for (int i = 0; i < 8; i++) { uint d = digit(id, i); c |= uvec3((d >> 2) & 1u, (d >> 1) & 1u, d & 1u) << uint(7 - i); } return vec3(c) / 255.; }
uint tally(uint id) { uint p = 0u; for (int i = 0; i < 8; i++) p += 1u << (4u * digit(id, i)); return p; }                               // eight counts, four bits each
int nodeIndex(uint p) { int rem = 8; float r = 0.; for (int i = 0; i < 8; i++) { int c = int((p >> uint(4 * i)) & 15u); r += texelFetch(uRank, ivec2(rem * 9 + c, i), 0).r; rem -= c; } return int(r + .5); }
float permRank(uint id, uint p, float m) {
  float r = 0.; for (int i = 0; i < 8; i++) { uint d = digit(id, i); float n = float(8 - i);
    float below = float(((p & ((1u << (4u * d)) - 1u)) * 0x11111111u) >> 28); if (d == 0u) below = 0.;
    r += floor(m * below / n + .5); m = floor(m * float((p >> (4u * d)) & 15u) / n + .5); p -= 1u << (4u * d); } return r; }
uint unrank(float r, uint p, float m) {                                                                                                  // permRank backwards: the colour at place r of a flower
  uint id = 0u; for (int i = 0; i < 8; i++) for (uint d = 0u; d < 8u; d++) { float s = floor(m * float((p >> (4u * d)) & 15u) / float(8 - i) + .5); if (r < s) { id = (id << 3) | d; m = s; p -= 1u << (4u * d); break; } r -= s; } return id; }
vec4 nodeTex(int n, int row) { return texelFetch(uNode, ivec2(n & 127, (n >> 7) + 51 * row), 0); }                                      // 0 centre, size; 1 out, branch; 2 slot; 3 colour, petals
vec2 anc(int n, int k) { return texelFetch(uAnc, ivec2(n & 127, (n >> 7) + 51 * k), 0).rg; }                                              // the state after k + 1 counts; its ball's radius
void frame(vec3 u, out vec3 x, out vec3 y) { x = normalize(cross(abs(u.y) < .9 ? vec3(0, 1, 0) : vec3(1, 0, 0), u)); y = cross(u, x); }
vec3 slotIn(vec4 c, vec3 u, float petals, float rank, out vec3 nrm) {
  float a = .56 * sqrt(c.w), rho = .56 * sqrt(rank + .5), th = float(uint(rank + .5) * 1640531527u >> 8) * 3.7450702829239305e-7, q = rho / a; vec3 x, y; frame(u, x, y);
  vec3 dir = x * cos(th) + y * sin(th);
  float lobe = cos(petals * th), edge = sin(petals * th);
  nrm = normalize(u - dir * (.6 * q - 1.6 * q * q * q + .22 * q * lobe) + cross(u, dir) * .11 * q * petals * edge);
  return c.xyz + dir * rho * .95 * (1. + .20 * q * q * lobe) + u * a * (.10 + .30 * q * q - .40 * q * q * q * q + .11 * q * q * lobe); }
vec3 bez(vec3 a, vec3 b, vec3 c, vec3 d, float t) { float s = 1. - t; return a * s * s * s + 3. * b * s * s * t + 3. * c * s * t * t + d * t * t * t; }
vec3 stem(int n, float t) {                                                                                                          // from flower n's centre down to its own grain in the next flower
  vec4 c = nodeTex(n, 0); vec3 u = nodeTex(n, 1).xyz, s = nodeTex(n, 2).xyz, w = nodeTex(int(nodeTex(n, 2).w + .5), 1).xyz; float l = distance(c.xyz, s) * .42;
  return bez(c.xyz, c.xyz - u * l, s + w * l * .8, s, t); }
bool inTheWay(vec3 v, float soft) { return uClear.w > 0. && v.z > uClear.z + 6. && length(v.xy / v.z - uClear.xy / uClear.z) < uClear.w * soft; }              // between the eye and the chosen grain
vec3 h3(uint n) { n = n * 747796405u + 2891336453u; n = ((n >> 16) ^ n) * 0x45d9f3bu; n = (n >> 15) ^ n; uint m = (n ^ (n >> 13)) * 0x5bd1e995u; m ^= m >> 15; return (vec3(n & 0xffffu, n >> 16, m & 0xffffu) + .5) / 65536.; }
float ease(float x) { x = clamp(x, 0., 1.); return x * x * x * (x * (6. * x - 15.) + 10.); }
vec3 inBall(uint id, float r, out vec3 n) { vec3 h = h3(id); float z = 2. * h.x - 1., a = 6.2831853 * h.y; n = vec3(sqrt(1. - z * z) * vec2(cos(a), sin(a)), z); return n * r * pow(h.z, .3333); }
/* the sienna grains settle into a ring that draws their own number: eight places, the first centred on the top and the rest anticlockwise, each
   as thick as its digit. It is the mark, so a place is centred on its multiple of 45 degrees, as ringPath has it (until 2026-12-26 a place began there,
   and the ring stood 22.5 degrees round from the mark) */
vec3 portrait(uint id, out vec3 n) {
  vec3 h = h3(id * 13u + 3u), g = h3(id * 29u + 17u); float a = h.x * 3854.5, i = 0., d = 4., w = 1716.;
  if (a > 3298.75) { a -= 3298.75; i = 4.; d = 1.; w = 555.75; } else if (a > 2743.) { a -= 2743.; i = 2.; d = 1.; w = 555.75; } else if (a > 1716.) { a -= 1716.; i = 1.; d = 2.; w = 1027.; }
  float r0 = 46. - 6.5 * d, r = sqrt(mix(r0 * r0, 2116., h.y)), th = 1.5707963 + (i - .5 + a / w) * .7853982, z = h.z * 2. - 1., s = 5.2; vec3 x = normalize(cross(vec3(0, 1, 0), uFace)), y = vec3(0, 1, 0), dir = x * cos(th) + y * sin(th); n = uFace * sign(z);
  if (g.x < .30) z = sign(z); else if (g.x < .5) { r = 46.; n = dir; } else if (g.x < .62) { r = r0; n = -dir; } else if (r > 44.5) n = dir; else if (r < r0 + 1.5) n = -dir;
  return s * (dir * r + uFace * z * 11.) + (g - .5) * 1.6; }
/* where grain id stands: in the cube, in its flower, or on its way through the counts */
vec3 cubeAt(vec3 c8) { uvec3 c = uvec3(c8 * 255. + .5); vec3 p = vec3(-uHalf); for (int j = 0; j < 8; j++) p += vec3((c >> uint(j)) & 1u) * uL[j]; return p; }
void place(uint id, out vec3 pos, out vec3 nrm, out vec3 col, out vec3 state) {
  state = rgb(id); col = state; nrm = vec3(0);
  vec3 cube = cubeAt(state);
  if (uOpen < 8.) {   // the opening: every grain parts from the one it differs from in a single layer
    uint x = id ^ uSeed; int j = 0; for (int i = 0; i < 8; i++) if (((x >> uint(3 * i)) & 7u) != 0u) j = i + 1;
    float f = uOpen - float(j - 1); if (j > 0 && f <= 0.) { pos = vec3(1e9); return; }
    if (j > 0 && f < 1.) { uint m = 7u << uint(3 * (j - 1)); vec3 was = rgb((id & ~m) | (uSeed & m)); f = ease(f); pos = mix(cubeAt(was), cube, f); col = mix(was, state, f); return; } }
  if (uBloom <= 0.) { pos = cube; return; }
  uint p = tally(id); int a = nodeIndex(p); vec4 c = nodeTex(a, 0); vec3 u = nodeTex(a, 1).xyz, h = h3(id * 7u + 5u), slot;
  if (uT < 1.) {
    float rank = permRank(id, p, c.w); slot = slotIn(c, u, nodeTex(a, 3).w, rank, nrm);
    if (uBloom < 1.) {
      float late = .55 * h3(uint(a)).x + .2 * sqrt(rank / c.w), t = ease((uBloom - late * .62) / .52);
      vec3 mid = mix(cube, slot, .5) * vec3(.55, 1., .55) + vec3(0, 700., 0) + (h - .5) * 260.; float s = 1. - t;
      pos = cube * s * s + mid * 2. * s * t + slot * t * t; nrm *= smoothstep(.7, 1., t); return; } }
  if (uT <= 0.) { pos = slot; return; }
  int k = int(floor(uT)); float f = ease((fract(uT) - h.x * .38 * uCrowd) / mix(1., .6, uCrowd));
  vec2 now = k > 0 ? anc(a, k - 1) : vec2(0), then_ = anc(a, k); int n0 = int(now.x + .5), n1 = int(then_.x + .5); vec3 bn, bm, from;
  vec3 b1 = inBall(id, then_.y * uCrowd, bm);
  if (k > 0) { from = nodeTex(n0, 2).xyz + inBall(id, now.y * uCrowd, bn); state = nodeTex(n0, 3).rgb; nrm = bn; } else from = slot;
  vec3 c1 = nodeTex(n1, 3).rgb, to = nodeTex(n1, 2).xyz;
  if (n0 == n1 && k > 0) { pos = to + mix(from - nodeTex(n0, 2).xyz, b1, f); nrm = bm; col = c1; state = c1;
    if (uMark > 0. && n1 == uSienna) { vec3 n; vec3 q = portrait(id, n); float g = ease((uMark - h.x * .45) / .55); pos = mix(pos, to + q, g) + (vec3(0, 60. + 70. * h.y, 0) + (h - .5) * 120.) * sin(3.14159 * g); nrm = normalize(mix(bm, n, g)); } return; }
  bool heart = nodeTex(n1, 1).w < 0. && k > 0 && nodeTex(n0, 1).w < 0.;
  float w = min(1., f * 2.2), g = clamp((f - .18) / .82, 0., 1.); vec3 along = stem(n1, g);
  if (heart) { vec3 o = nodeTex(n0, 2).xyz, d = to - o; float t = 6.2831853 * h.y; along = mix(o, to, g) + (vec3(0, cos(t), sin(t)) * 230. * (.35 + .65 * h.z)) * sin(3.14159 * g); }
  float girth = 1.5 + 3. * h.z; vec3 fuzz = uCrowd * (h - .5) * girth * (heart ? 24. : 3.);
  pos = mix(mix(from, along + fuzz, ease(w)), to + b1, ease((g - .8) / .2)); if (f >= 1.) pos = to + b1;
  col = mix(state, c1, ease((f - .25) / .5)); nrm = f > .97 ? bm : nrm * (1. - w); if (f > .5) state = c1;
}
float sunlit(vec3 pos, vec3 nrm, uint id) {
  if (uHasShadow < .5) return 1.; vec4 l = uLight * vec4(pos + (nrm * .0011 + uSun * .002) * uReach, 1.); vec3 q = l.xyz * .5 + .5; vec3 h = h3(id * 3u + 11u); float s = 0.;
  for (int i = 0; i < 4; i++) { float a = 6.2831853 * (h.x + float(i) * .25), r = (.5 + 2.6 * fract(h.y + float(i) * .381)) / 1024.; s += step(q.z - .0016, textureLod(uShadow, q.xy + vec2(cos(a), sin(a)) * r, 0.).r); }
  return s * .25; }
`;
const GRAIN_VS = quad => `#version 300 es
${RULE_GLSL}
uniform uint uStart, uPrefix; uniform int uPrefixBits, uWhole; uniform uint uFlower; uniform float uFlowerSize; uniform float uSwell, uLift, uPointMax; uniform int uShadowPass;
flat out vec3 vCol, vTrue, vN; flat out float vLit, vSize; ${quad ? "out vec2 vP;" : ""}
void main() {
  ${quad ? "uint id = uPrefix | uint(gl_InstanceID);" : "uint id = uWhole == 2 ? unrank(float(gl_VertexID), uFlower, uFlowerSize) : uWhole == 1 ? uint(gl_VertexID) + uStart : scatter(uint(gl_VertexID) + uStart); if (uPrefixBits > 0 && ((id ^ uPrefix) >> uint(24 - uPrefixBits)) == 0u || uWhole == 0 && uFlower != 0u && tally(id) == uFlower) { gl_Position = vec4(2, 2, 2, 1); gl_PointSize = 1.; return; }"}
  vec3 pos; place(id, pos, vN, vCol, vTrue); if (pos.x > 1e8) { gl_Position = vec4(2, 2, 2, 1);${quad ? "" : " gl_PointSize = 1.;"} return; }
  float r = .55 * uSwell;
  if (uShadowPass == 1) { gl_Position = uLight * vec4(pos, 1); gl_PointSize = clamp(r * uPx * uLod, 1.6, 400.); vLit = 1.; vSize = 1.; return; }
  vLit = sunlit(pos, vN, id);
  vec4 v = uView * vec4(pos, 1); if (uLift <= 0. && inTheWay(v.xyz, .35 + h3(id * 5u + 9u).x)) { gl_Position = vec4(2, 2, 2, 1);${quad ? "" : " gl_PointSize = 1.;"} return; } v.xyz -= normalize(v.xyz) * uLift;
  ${quad ? "vP = vec2(gl_VertexID & 1, gl_VertexID >> 1) * 2. - 1.; v.xy += vP * r; vSize = 99.; gl_Position = uProj * v;"
         : "gl_Position = uProj * v; float s = 2. * r * uPx / max(gl_Position.w, .01) * uLod; vSize = s; gl_PointSize = clamp(s, 1.15, uPointMax);"}
}`;
const GRAIN_FS = quad => `#version 300 es
precision highp float; precision highp int; flat in vec3 vCol, vTrue, vN; flat in float vLit, vSize; ${quad ? "in vec2 vP;" : ""}
uniform mat4 uView; uniform vec3 uSun; uniform int uShadowPass; 
layout(location = 0) out vec4 o; layout(location = 1) out vec4 oTrue;
void main() {
  if (uShadowPass == 1) { o = vec4(1); oTrue = vec4(1); return; }
  vec2 p = ${quad ? "vP" : "vec2(gl_PointCoord.x, 1. - gl_PointCoord.y) * 2. - 1."}; float d = dot(p, p); vec3 l = mat3(uView) * uSun, n = vec3(0); float big = smoothstep(2.5, 7., vSize);
  if (vSize > 2.2 && d > 1.) discard;
  if (dot(vN, vN) > .1) n = mat3(uView) * vN; vec3 bead = vec3(p, sqrt(max(0., 1. - d)));
  float has = step(.1, dot(n, n)); vec3 m = normalize(mix(mix(l, n, has), bead + n * .55, big) + 1e-4);
  float lam = dot(m, l), wrap = clamp(lam * .62 + .38, 0., 1.);
  float light = mix(.34, 1.1, wrap * mix(.42, 1., vLit)); vec3 c = pow(vCol, vec3(2.2)) * light;
  float gloss = pow(max(0., dot(normalize(l + vec3(0, 0, 1)), bead)), 46.) * big; c += gloss * .34 * vLit + .010 * light + big * .045 * pow(1. - bead.z, 3.);
  o = vec4(pow(c, vec3(1. / 2.2)), 1.); oTrue = vec4(vTrue, 1.);
}`;
const STEM_VS = `#version 300 es
${RULE_GLSL}
uniform int uFirst, uInk; uniform float uThick;
flat out vec3 vCol; out float vX; flat out float vLit; out vec3 vSide, vTo, vAt;
void main() {
  int n = gl_InstanceID + uFirst; float t = float(gl_VertexID >> 1) / 14.; vX = float(gl_VertexID & 1) * 2. - 1.;
  vec4 a = nodeTex(n, 1); float g = clamp(uGrow * 1.6 - .6 * h3(uint(n)).x, 0., 1.); if (a.w < 0. || g <= 0.) { gl_Position = vec4(2, 2, 2, 1); return; }
  float tt = 1. - (1. - t) * g; vec3 p = stem(n, tt), q = stem(n, tt + .01) - p; vec3 side = normalize(cross(q, uEye - p));
  float w = uThick * mix(.55, 1., tt) * (1.1 + .0125 * sqrt(a.w)); float px = .55 * distance(uEye, p) / uPx; vTo = normalize(uEye - p);
  if (uInk == 1) { p += vTo * (w * 1.02 + .4); w = max(min(w * .3, .9), px * 3.); } else w = max(w, px); p += side * vX * w;
  vCol = nodeTex(n, 3).rgb; vLit = .45 + .55 * sunlit(p, vec3(0), uint(n)); vSide = side;
  vec4 v = uView * vec4(p, 1); vAt = v.xyz; gl_Position = uProj * v; }`;
const STEM_FS = `#version 300 es
precision highp float; precision highp int; flat in vec3 vCol; in float vX; flat in float vLit; in vec3 vSide, vTo, vAt; uniform vec3 uSun; uniform vec4 uClear; uniform int uInk; layout(location = 0) out vec4 o; layout(location = 1) out vec4 oTrue;
void main() { if (uInk == 0 && uClear.w > 0. && vAt.z > uClear.z + 6. && length(vAt.xy / vAt.z - uClear.xy / uClear.z) < uClear.w) discard;
  float l = .42 + .58 * dot(normalize(vSide * vX + vTo * sqrt(max(0., 1. - vX * vX))), uSun); vec3 c = pow(vCol, vec3(2.2)) * mix(.26, 1.05, max(0., l) * vLit) + .012; o = vec4(uInk == 1 ? vec3(.05) : pow(c, vec3(1. / 2.2)), 1.); oTrue = vec4(0); }`;
const FULL_VS = `#version 300 es
out vec2 uv; void main() { uv = vec2(gl_VertexID & 1, gl_VertexID >> 1) * 2.; gl_Position = vec4(uv * 2. - 1., 0, 1); }`;
/* the sun's view, blurred, for the shadow on the ground */
const BLUR_FS = `#version 300 es
precision highp float; precision highp int; in vec2 uv; uniform sampler2D uTex; uniform vec2 uStep; uniform int uFirstPass; out vec4 o;
void main() { float s = 0., w = 0.; for (int i = -12; i <= 12; i++) { float g = exp(-float(i * i) / 60.); float v = textureLod(uTex, uv + uStep * float(i), 0.).r; s += g * (uFirstPass == 1 ? step(v, .9999) : v); w += g; } o = vec4(s / w); }`;
const LOOK_FS = `#version 300 es
precision highp float; precision highp sampler2D; in vec2 uv; out vec4 o;
uniform sampler2D uCol, uDep, uSoft; uniform mat4 uInv, uLight; uniform vec3 uEye, uSun; uniform vec2 uSize; uniform float uNear, uFar, uFocus, uBokeh, uFloor, uFloorOn, uRadius, uTaps;
const vec3 PAPER = vec3(.957, .945, .918);   // the identity's paper, #f4f1ea: the page's own ground (a neutral grey until 2026-12-26)
float dist(vec2 p) { float z = textureLod(uDep, p, 0.).r; return z >= 1. ? 1e9 : uNear * uFar / (uFar - z * (uFar - uNear)); }
vec3 ground(vec2 p) {
  vec4 a = uInv * vec4(p * 2. - 1., 1, 1); vec3 r = normalize(a.xyz / a.w - uEye); vec3 c = PAPER * (.93 + .07 * smoothstep(-.35, .5, r.y));
  c *= 1. - .10 * dot(p - vec2(.42, .6), p - vec2(.42, .6));
  if (uFloorOn > 0. && r.y < -.001) { vec3 g = uEye + r * ((uFloor - uEye.y) / r.y); vec4 l = uLight * vec4(g, 1); vec2 q = l.xy * .5 + .5; float e = smoothstep(.0, .08, min(min(q.x, q.y), min(1. - q.x, 1. - q.y)));
    c *= 1. - .62 * uFloorOn * e * textureLod(uSoft, q, 0.).r; }
  return c; }
vec3 at(vec2 p, out float d) { vec4 c = textureLod(uCol, p, 0.); d = dist(p); return c.a < .5 ? ground(p) : c.rgb; }
float relief(vec2 p, float d) {   // darker where a neighbour stands in front: eye-dome lighting
  if (d > 1e8) return 1.; float s = 0.; for (int i = 0; i < 12; i++) { float a = float(i) * 2.399963, r = 1.2 + float(i) * .62; float e = dist(p + vec2(cos(a), sin(a)) * r * uSize.y / 900. / uSize); s += clamp((log2(d) - log2(e)) * 1.0, 0., .035); }
  return exp(-s * 3.1); }
void main() {
  float d; vec3 c = at(uv, d); c *= relief(uv, d);
  if (uBokeh > 0.) {
    float mine = uBokeh * abs(1. / uFocus - 1. / min(d, 1e7)) * uFocus; float maxr = min(uBokeh, 26. * uSize.y / 900.); vec3 s = c; float w = 1.;
    for (float i = 1.; i < uTaps; i++) { float r = sqrt(i / uTaps) * maxr, a = i * 2.399963; vec2 p = uv + vec2(cos(a), sin(a)) * r / uSize; float e; vec3 t = at(p, e); float coc = min(maxr, uBokeh * abs(1. / uFocus - 1. / min(e, 1e7)) * uFocus);
      if (e > d) coc = min(coc, mine * 1.5); float g = smoothstep(r - 1.5, r + 1.5, coc); s += t * g; w += g; }
    c = s / w; }
  float n = fract(sin(dot(gl_FragCoord.xy, vec2(12.9898, 78.233))) * 43758.5453) - .5; o = vec4(c + n / 255., 1); }`;
const FADE_FS = `#version 300 es
precision highp float; in vec2 uv; uniform sampler2D uTex; uniform float uA; out vec4 o; void main() { o = vec4(textureLod(uTex, uv, 0.).rgb, uA); }`;

/* ---- the machine ---- */
class Stage {
  constructor(canvas) {
    this.canvas = canvas;
    const gl = this.gl = canvas.getContext("webgl2", { antialias: false, alpha: false, depth: false, powerPreference: "high-performance", preserveDrawingBuffer: true });
    if (!gl) throw new Error("no WebGL2");
    gl.bindVertexArray(gl.createVertexArray());
    this.pointMax = gl.getParameter(gl.ALIASED_POINT_SIZE_RANGE)[1];
    this.grain = this.program(GRAIN_VS(false), GRAIN_FS(false)); this.quad = this.program(GRAIN_VS(true), GRAIN_FS(true)); this.stems = this.program(STEM_VS, STEM_FS);
    this.blur = this.program(FULL_VS, BLUR_FS); this.look = this.program(FULL_VS, LOOK_FS); this.fade = this.program(FULL_VS, FADE_FS);
    this.tables();
    this.sun = this.target(1024, 1024, 0, true); this.soft = [this.target(256, 256, 1), this.target(256, 256, 1)];
  }
  program(vs, fs) {
    const gl = this.gl, p = gl.createProgram();
    for (const [type, src] of [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]]) {
      const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s);
      if (!gl.getShaderParameter(s, gl.COMPILE_STATUS) && !gl.isContextLost()) throw new Error(gl.getShaderInfoLog(s)); gl.attachShader(p, s);
    }
    gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS) && !gl.isContextLost()) throw new Error(gl.getProgramInfoLog(p));
    const at = {}; for (let i = 0, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i < n; i++) { const u = gl.getActiveUniform(p, i); at[u.name.replace("[0]", "")] = { loc: gl.getUniformLocation(p, u.name), type: u.type }; }
    return { p, at };
  }
  use(prog, values) {
    const gl = this.gl; gl.useProgram(prog.p); let unit = 0;
    for (const [k, v] of Object.entries(values)) {
      const u = prog.at[k]; if (!u) continue;
      if (u.type === gl.SAMPLER_2D) { gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, v); gl.uniform1i(u.loc, unit++); }
      else if (u.type === gl.FLOAT_MAT4) gl.uniformMatrix4fv(u.loc, false, v); else if (u.type === gl.FLOAT_VEC4) gl.uniform4fv(u.loc, v); else if (u.type === gl.FLOAT_VEC3) gl.uniform3fv(u.loc, v); else if (u.type === gl.FLOAT_VEC2) gl.uniform2fv(u.loc, v);
      else if (u.type === gl.INT) gl.uniform1i(u.loc, v); else if (u.type === gl.UNSIGNED_INT) gl.uniform1ui(u.loc, v); else if (Array.isArray(v)) gl.uniform1fv(u.loc, v); else gl.uniform1f(u.loc, v);
    }
  }
  texture(w, h, internal, format, type, data, filter) {
    const gl = this.gl, t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.texImage2D(gl.TEXTURE_2D, 0, internal, w, h, 0, format, type, data);
    for (const p of [gl.TEXTURE_MIN_FILTER, gl.TEXTURE_MAG_FILTER]) gl.texParameteri(gl.TEXTURE_2D, p, filter || gl.NEAREST);
    for (const p of [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T]) gl.texParameteri(gl.TEXTURE_2D, p, gl.CLAMP_TO_EDGE); return t;
  }
  target(w, h, colours, depth) {
    const gl = this.gl, f = gl.createFramebuffer(), t = { f, w, h, c: [], d: null };
    for (let i = 0; i < colours; i++) t.c.push(this.texture(w, h, gl.RGBA8, gl.RGBA, gl.UNSIGNED_BYTE, null, gl.LINEAR));
    if (depth) t.d = this.texture(w, h, gl.DEPTH_COMPONENT24, gl.DEPTH_COMPONENT, gl.UNSIGNED_INT, null);
    gl.bindFramebuffer(gl.FRAMEBUFFER, f);
    t.c.forEach((c, i) => gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0 + i, gl.TEXTURE_2D, c, 0));
    if (depth) gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.TEXTURE_2D, t.d, 0);
    gl.drawBuffers(colours ? t.c.map((_, i) => gl.COLOR_ATTACHMENT0 + i) : [gl.NONE]); return t;
  }
  drop(t) { if (!t) return; const gl = this.gl; t.c.forEach(c => gl.deleteTexture(c)); if (t.d) gl.deleteTexture(t.d); gl.deleteFramebuffer(t.f); }
  tables() {
    const gl = this.gl, choose = (n, k) => { let r = 1; for (let i = 0; i < k; i++) r = r * (n - i) / (i + 1); return r; };
    const rank = new Float32Array(81 * 8);
    for (let i = 0; i < 7; i++) for (let rem = 0; rem < 9; rem++) for (let c = 0, s = 0; c <= rem; c++) { rank[i * 81 + rem * 9 + c] = s; s += choose(rem - c + 6 - i, 6 - i); }
    const node = new Float32Array(128 * 51 * 4 * 4), anc = new Float32Array(128 * 51 * 10 * 4), put = (a, row, n, v) => a.set(v, (row * 51 * 128 + n) * 4);
    NODES.forEach((c, n) => {
      put(node, 0, n, [...CENTRE[n], SIZE[n]]); put(node, 1, n, [...OUT[n], HEARTS.has(n) ? -1 : BRANCH[n]]); put(node, 2, n, [...SLOT[n], NEXT[n]]); put(node, 3, n, [...(HAS8[n] ? [.5, .5, .5] : rgbOf(c).map(x => x / 255)), PETALS[n]]);
      for (let k = 0; k < 10; k++) put(anc, k, n, [ANC[k][n], .60 * Math.cbrt(MASS[k][ANC[k][n]]), 0, 0]);
    });
    this.rank = this.texture(81, 8, gl.R32F, gl.RED, gl.FLOAT, rank); this.node = this.texture(128, 204, gl.RGBA32F, gl.RGBA, gl.FLOAT, node); this.anc = this.texture(128, 510, gl.RGBA32F, gl.RGBA, gl.FLOAT, anc);
  }
  /* the canvas has the still's size; moving pictures are drawn at `q` of it and enlarged */
  resize(w, h, q) {
    if (this.w !== w || this.h !== h) { this.w = this.canvas.width = w; this.h = this.canvas.height = h; this.q = 0; this.drop(this.full); this.full = this.target(w, h, 2, true); }
    if (this.q !== q) { this.q = q; const a = Math.round(w * q), b = Math.round(h * q); [this.live, this.half].forEach(t => this.drop(t)); this.live = this.target(a, b, 2, true); this.half = this.target(a, b, 1); }
  }
  /* everything both grain programs and the stems need to know */
  world(s) {
    const L = [], S = [1]; for (let j = 0; j < 8; j++) { L.push(S[j] * (1 + s.gap)); S.push(S[j] * (2 + s.gap)); }
    return { uRank: this.rank, uNode: this.node, uAnc: this.anc, uShadow: this.sun.d, uT: s.t, uBloom: s.bloom, uL: L, uHalf: (S[8] - 1) / 2, uGrow: s.stems, uSun: s.sun, uLight: s.light, uSwell: s.swell, uPrefixBits: 0, uPrefix: 0, uWhole: 0, uFlower: 0, uCrowd: 1, uOpen: s.open, uSeed: idOf(SIENNA), uReach: s.reach, uMark: s.mark || 0, uSienna: N_SIENNA, uFace: s.face };
  }
  /* while the opening counts up, the block that has opened is drawn whole, and only what is beyond it is sampled */
  points(s, all, from, n, lod, near) {
    const gl = this.gl, seed = idOf(SIENNA), bits = near ? 15 : 0, level = s.open < 8 ? Math.min(6, Math.ceil(s.open)) : 0, f = s.whole >= 0 && n < TOTAL && lod > 1 ? NODES[s.whole].reduce((a, c, i) => a + c * 16 ** i, 0) : 0;   // the flower in front of the camera is never sampled
    if (level > (near ? 3 : -1) && s.open < 8 && !from) { const size = 8 ** level; this.use(this.grain, { ...all, uWhole: 1, uStart: seed - seed % size, uPrefix: seed, uPrefixBits: bits, uLod: 1 }); gl.drawArrays(gl.POINTS, 0, size); }
    if (s.open > 6) { this.use(this.grain, { ...all, uStart: from, uPrefix: seed, uPrefixBits: s.open < 8 ? 6 : 0, uLod: lod, uFlower: f }); gl.drawArrays(gl.POINTS, 0, n); }
    if (f) { this.use(this.grain, { ...all, uWhole: 2, uFlower: f, uFlowerSize: SIZE[s.whole], uLod: 1 }); gl.drawArrays(gl.POINTS, 0, SIZE[s.whole]); }
  }
  shadow(s, n) {
    const gl = this.gl; gl.bindFramebuffer(gl.FRAMEBUFFER, this.sun.f); gl.viewport(0, 0, 1024, 1024); gl.enable(gl.DEPTH_TEST); gl.disable(gl.BLEND); gl.clearDepth(1); gl.clear(gl.DEPTH_BUFFER_BIT);
    this.points(s, { ...this.world(s), uShadow: this.rank, uShadowPass: 1, uHasShadow: 0, uPx: 1024 / s.reach }, 0, n, Math.sqrt(TOTAL / n), false);
    gl.disable(gl.DEPTH_TEST);
    for (const [to, from, step, first] of [[0, this.sun.d, [1 / 256, 0], 1], [1, this.soft[0].c[0], [0, 1 / 256], 0], [0, this.soft[1].c[0], [.6 / 256, 0], 0], [1, this.soft[0].c[0], [0, .6 / 256], 0]]) {
      gl.bindFramebuffer(gl.FRAMEBUFFER, this.soft[to].f); gl.viewport(0, 0, 256, 256); this.use(this.blur, { uTex: from, uStep: step, uFirstPass: first }); gl.drawArrays(gl.TRIANGLES, 0, 3); }
  }
  /* grains `from` up to `from + n` of the shuffled order; the first batch clears the picture and draws the stems */
  grains(target, s, from, n, lod) {
    const gl = this.gl; gl.bindFramebuffer(gl.FRAMEBUFFER, target.f); gl.viewport(0, 0, target.w, target.h); gl.enable(gl.DEPTH_TEST); gl.depthFunc(gl.LEQUAL); gl.disable(gl.BLEND);
    const all = { ...this.world(s), uView: s.view, uProj: s.proj, uEye: s.eye, uClear: s.clear, uLift: 0, uPointMax: this.pointMax * .98, uPx: target.h * .5 * s.proj[5], uShadowPass: 0, uHasShadow: 1 };
    if (!from) {
      gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
      if (s.stems > 0) { this.use(this.stems, { ...all, uFirst: 0, uInk: 0, uThick: 1 }); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 30, NODES.length); }
    }
    const near = s.open <= 4 && this.w > 0;                                     // the nearest 512 are drawn as squares: some devices stop a point at 64 pixels
    if (near) { this.use(this.quad, { ...all, uPrefix: idOf(SIENNA) & ~511 }); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, 512); }
    this.points(s, all, from, n, lod, near);
    if (s.path.length || s.beads.length) {                                      // the chosen grain and its way down lie over everything
      gl.depthFunc(gl.ALWAYS);
      for (const p of s.path) { this.use(this.stems, { ...all, uFirst: p, uInk: 1, uThick: 1, uGrow: 1 }); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 30, 1); }
      for (const b of s.beads) { this.use(this.quad, { ...all, uPrefix: b.id, uT: b.t, uSwell: b.size, uLift: b.lift, uCrowd: 0 }); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, 1); }
      gl.depthFunc(gl.LEQUAL); }
  }
  show(target, s, alpha = 1) {
    const gl = this.gl, small = target === this.live && this.q < 1, W = target.w, H = target.h; gl.bindFramebuffer(gl.FRAMEBUFFER, small ? this.half.f : null); gl.viewport(0, 0, W, H); gl.disable(gl.DEPTH_TEST);
    if (alpha < 1) { gl.enable(gl.BLEND); gl.blendColor(0, 0, 0, alpha); gl.blendFunc(gl.CONSTANT_ALPHA, gl.ONE_MINUS_CONSTANT_ALPHA); } else gl.disable(gl.BLEND);
    this.use(this.look, { uCol: target.c[0], uDep: target.d, uSoft: this.soft[1].c[0], uInv: s.inv, uLight: s.light, uEye: s.eye, uSun: s.sun, uSize: [W, H], uNear: s.near_, uFar: s.far_, uFocus: s.focus, uBokeh: s.bokeh * H / 900, uTaps: s.taps, uFloor: s.floor, uFloorOn: s.floorOn });
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    if (small) { gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.viewport(0, 0, this.w, this.h); this.use(this.fade, { uTex: this.half.c[0], uA: 1 }); gl.drawArrays(gl.TRIANGLES, 0, 3); }
  }
  /* the exact colour of the grain nearest to a point of the picture, or null on the ground */
  read(target, x, y) {
    const gl = this.gl, r = 6, w = 2 * r + 1, b = new Uint8Array(w * w * 4); gl.bindFramebuffer(gl.FRAMEBUFFER, target.f); gl.readBuffer(gl.COLOR_ATTACHMENT1);
    gl.readPixels(Math.round(x) - r, Math.round(y) - r, w, w, gl.RGBA, gl.UNSIGNED_BYTE, b); gl.readBuffer(gl.COLOR_ATTACHMENT0);
    let best = null, d0 = 1e9; for (let i = 0; i < w * w; i++) if (b[i * 4 + 3] === 255) { const d = (i % w - r) ** 2 + ((i / w | 0) - r) ** 2; if (d < d0) { d0 = d; best = [b[i * 4], b[i * 4 + 1], b[i * 4 + 2]]; } } return best;
  }
}

/* ---- the camera's matrices ---- */
function lookAt(eye, to, up = [0, 1, 0]) { const z = unit(sub(eye, to)), x = unit(cross(up, z)), y = cross(z, x); return new Float32Array([x[0], y[0], z[0], 0, x[1], y[1], z[1], 0, x[2], y[2], z[2], 0, -dot(x, eye), -dot(y, eye), -dot(z, eye), 1]); }
function perspective(fov, aspect, n, f) { const t = 1 / Math.tan(fov / 2); return new Float32Array([t / aspect, 0, 0, 0, 0, t, 0, 0, 0, 0, (f + n) / (n - f), -1, 0, 0, 2 * f * n / (n - f), 0]); }
function ortho(r, depth) { return new Float32Array([1 / r, 0, 0, 0, 0, 1 / r, 0, 0, 0, 0, -1 / depth, 0, 0, 0, 0, 1]); }
function times(a, b) { const o = new Float32Array(16); for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) { let s = 0; for (let k = 0; k < 4; k++) s += a[k * 4 + r] * b[c * 4 + k]; o[c * 4 + r] = s; } return o; }
function inverse(m) { const a = Array.from({ length: 4 }, (_, r) => Array.from({ length: 8 }, (_, c) => c < 4 ? m[c * 4 + r] : +(c - 4 === r)));
  for (let i = 0; i < 4; i++) { let p = i; for (let r = i; r < 4; r++) if (Math.abs(a[r][i]) > Math.abs(a[p][i])) p = r; [a[i], a[p]] = [a[p], a[i]]; const d = a[i][i]; a[i] = a[i].map(x => x / d); for (let r = 0; r < 4; r++) if (r !== i) { const f = a[r][i]; a[r] = a[r].map((x, c) => x - f * a[i][c]); } }
  const o = new Float32Array(16); for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) o[c * 4 + r] = a[r][c + 4]; return o; }
