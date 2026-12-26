/* The direction: what is on the stage, where the camera is, and what the visitor may do. */
{
const $ = id => document.getElementById(id), body = document.body, canvas = $("view");
const calm = matchMedia("(prefers-reduced-motion: reduce)").matches, handheld = matchMedia("(pointer: coarse)").matches;
const fmt = n => n.toLocaleString("en-US"), wait = s => new Promise(r => setTimeout(r, s * 1000)), clamp = (x, a, b) => Math.min(b, Math.max(a, x));
let stage;
try { stage = new Stage(canvas); } catch (e) { console.error(e); $("sorry").hidden = false; throw e; }

/* ---- the world ---- */
const w = { t: 0, bloom: 0, gap: .34, stems: 0, floorOn: 0, beads: [], path: [], mark: 0, open: 0, whole: -1, face: [Math.sin(-.6), 0, Math.cos(-.6)] };
const SUN = unit([-.55, .78, .5]);
const SIZES = [1]; for (let j = 0; j < 8; j++) SIZES.push(SIZES[j] * (2 + w.gap));             // how wide a block of 8 ** j grains is
/* the middle of the block of 8 ** level grains that the sienna grain belongs to */
const blockCentre = level => rgbOf(SIENNA).map(v => { let x = (SIZES[level] - 1) / 2 - (SIZES[8] - 1) / 2; for (let j = level; j < 8; j++) if ((v >> j) & 1) x += SIZES[j] * (1 + w.gap); return x; });

/* ---- the camera. A shot says what must be seen; the room the words leave decides from how far, and where on the page ---- */
const cam = { yaw: .62, pitch: .30, dist: 5, to: [0, 0, 0], fov: .5, spin: 0, shiftX: 0, shiftY: 0 };
const upright = () => innerWidth / innerHeight < 1.05, shown_ = e => !e.hidden && getComputedStyle(e).display !== "none";
function room(kind) {
  const W = innerWidth, H = innerHeight, r = [10, 58, W - 10, H - 34];
  if (kind === "card") { const c = $("card").getBoundingClientRect(); if (upright()) r[3] = c.top - 8; else r[2] = c.left - 8; return r; }
  if (kind === "roam") { r[3] = H - (upright() ? 176 : H < 560 ? 60 : 96); return r; }
  if (upright()) r[3] = Math.min(H - 250, $("story").getBoundingClientRect().top - 6); else r[0] = W * (kind === "wide" ? .25 : .42); return r;
}
function fit({ to, yaw, pitch, wide, tall, dist, kind }) {
  const [x0, y0, x1, y1] = room(kind), H = innerHeight, k = 2 * Math.tan(cam.fov / 2);
  return { to, yaw, pitch, dist: dist || Math.max(wide / (x1 - x0), tall / Math.max(80, y1 - y0)) * H / k, shiftX: 1 - (x0 + x1) / innerWidth, shiftY: (y0 + y1) / H - 1 };
}
const CUBE = l => ({ to: blockCentre(l), yaw: .62 + .085 * l, pitch: .32, wide: SIZES[l] * 1.52 + .9, tall: SIZES[l] * 1.4 + .9 });
const HOME = () => upright() ? { yaw: .95, pitch: .17, to: [360, 230, 300], wide: 2350, tall: 3750, kind: "wide" } : { yaw: -.28, pitch: .10, to: [330, 330, 200], wide: 4350, tall: 3700, kind: "wide" };
const ROAM = () => ({ ...HOME(), kind: "roam" });
const CROWN = [0, 1, 2, 3, 4, 5, 6, 7], FLOWER = () => ({ to: add(CENTRE[nodeOf(CROWN)], [0, 12, 0]), yaw: .4, pitch: .72, wide: 290, tall: 230 });
const THREE = () => ({ to: mixv(BIG, SMALL, .5), yaw: .75, pitch: .1, wide: 2150, tall: 2000 });
const PAIR = () => upright() ? { to: BIG, yaw: .75, pitch: .16, wide: 800, tall: 640 } : { to: BIG, yaw: .2, pitch: .16, wide: 960, tall: 760 };
const BALL = () => ({ to: SMALL, yaw: -.5, pitch: .14, wide: 330, tall: 330 }), RING = () => ({ to: SMALL, yaw: -.47, pitch: .06, wide: 640, tall: 640 });
let shot = null, stale = false, handled = false;                                 // the shot that stands, whether the window has changed under it, whether the visitor has moved the camera since
let stood = upright(); const settle = () => { stale = false; if (!shot) return; const f = fit(shot()), turned = stood !== upright(); stood = upright(); Object.assign(cam, turned ? f : handled ? { shiftX: f.shiftX, shiftY: f.shiftY } : { dist: f.dist, shiftX: f.shiftX, shiftY: f.shiftY }); };
addEventListener("resize", () => { if (running.size) stale = true; else settle(); });

/* ---- drawing: fast while anything moves, all 16,777,216 grains once nothing does ---- */
let budget = handheld ? 500000 : 1500000, moved = 0, done = 0, shown = "", worldShown = "", settled = 0, last = 0, pace = 16.7, beat = 40, slow = 0, fading = 0, sceneNow = null, sharp = 1, taps = handheld ? 20 : 36, lost = false;
function compose() {
  const cp = Math.cos(cam.pitch), eye = add(cam.to, [Math.sin(cam.yaw) * cp, Math.sin(cam.pitch), Math.cos(cam.yaw) * cp], cam.dist);
  const near_ = Math.max(.05, cam.dist * .03), far_ = cam.dist + 9000, view = lookAt(eye, cam.to), proj = perspective(cam.fov, stage.w / stage.h, near_, far_); proj[8] = cam.shiftX; proj[9] = cam.shiftY;
  const grown = Math.min(1, w.bloom * 1.6), l = Math.min(8, Math.ceil(w.open));                          // what the sun has to see: the block that is open, or everything
  const r = w.bloom > 0 ? Math.max(850, 300 + 2550 * grown) : SIZES[l] * .9 + .4, mid = w.bloom > 0 ? [400 * grown, -200 * grown, 250 * grown] : blockCentre(l);
  const light = times(ortho(r, r * 3), lookAt(add(mid, SUN, r), mid)), macro = 1 - clamp((cam.dist - 260) / 900, 0, 1);
  const b = w.beads[0]; let clear = [0, 0, -1, 0]; if (b) { const p = placeAlone(digitsOf(b.id), b.t); clear = [0, 1, 2].map(i => view[i] * p[0] + view[4 + i] * p[1] + view[8 + i] * p[2] + view[12 + i]).concat(.07); }
  return { ...w, clear, view, proj, inv: inverse(times(proj, view)), eye, near_, far_, light, reach: r, sun: SUN, swell: 1, focus: cam.dist, bokeh: (w.open < 3 && !w.bloom ? 5 : 10) * macro, taps, floor: FLOOR };
}
const key = () => JSON.stringify([cam, w, stage.w, stage.h, stage.q]), worldKey = () => JSON.stringify([w.t, w.bloom, w.mark, w.open]);
/* `beat` is the display's own rhythm, read off frames that cost nothing; the number of grains follows from how far behind it we fall */
let ten = 0, tens = 0; function listen(dt) { ten += dt; if (++tens === 10) { beat = Math.max(16.7, Math.min(beat, ten / 10)); ten = tens = 0; } }
function adapt(dt) {
  if (w.open <= 6.05) { listen(dt); pace = beat * 1.2; return; }
  const b = Math.min(beat, 34); pace += (dt - pace) * .1;
  if (pace < b * 1.08) { budget = Math.min(TOTAL, budget * 1.03 | 0); slow = 0; } else if (pace > b * 1.45) { budget = Math.max(150000, budget * .94 | 0); slow++; }
  if (slow > 45 && budget < 3e5) sharp = .6; else if (budget > 8e5) sharp = 1;
}
function draw(now) {
  const dt = Math.min(100, now - last); last = now; if (lost) return;
  const most = Math.min(2, Math.sqrt((handheld ? 2.6e6 : 5.2e6) / (innerWidth * innerHeight)));                                                // stills are drawn at up to twice the page's size
  stage.resize(Math.round(innerWidth * most), Math.round(innerHeight * most), Math.min(1, (devicePixelRatio > 1.4 ? 1.4 : 1) / most * sharp));
  const k = key(), wk = worldKey();
  if (k !== shown) {
    shown = k; moved = now; done = 0; fading = 0; sceneNow = compose();
    if (wk !== worldShown) { worldShown = wk; stage.shadow(sceneNow, Math.min(budget >> 1, 1 << 20)); }
    stage.grains(stage.live, sceneNow, 0, budget, Math.min(3.4, Math.sqrt(TOTAL / budget))); stage.show(stage.live, sceneNow);
    adapt(dt); settled = 0; tell(budget);
  } else if (!settled && now - moved > 90) {
    const n = Math.min(TOTAL - done, budget); stage.grains(stage.full, sceneNow, done, n, 1); done += n; tell(done);
    if (done >= TOTAL) { settled = now; fading = 1; }
  } else if (fading) { const a = Math.min(1, (now - settled) / 260); stage.show(stage.full, sceneNow, a < 1 ? a * .5 + .1 : 1); if (a >= 1) fading = 0; } else if (settled) listen(dt);
}
let told = ""; function tell(n) { const s = w.open < 8 ? "" : n >= TOTAL ? "All 16,777,216 grains drawn" : fmt(n) + " of 16,777,216 grains drawn"; if (s !== told) $("drawn").textContent = told = s; }

/* ---- time ---- */
const running = new Set(); let turn = 0;                                     // a new turn stops whatever the last one was doing
const smooth = x => { x = clamp(x, 0, 1); return x * x * (3 - 2 * x); }, glide = x => x < .5 ? 4 * x ** 3 : 1 - (-2 * x + 2) ** 3 / 2, even = x => x;
let turnedAt = 0; const drift = v => { cam.spin = v; turnedAt = performance.now(); };
function over(seconds, step, curve = glide) {
  const mine = turn; if (calm) seconds = Math.min(seconds, .01);
  return new Promise((yes, no) => { let from = 0; const f = now => { if (mine !== turn) { running.delete(f); no("stopped"); return; } from ||= now; const x = Math.min(1, (now - from) / 1000 / seconds); step(curve(x), x); if (x === 1) { running.delete(f); yes(); } }; running.add(f); });
}
/* go to a shot. It is fitted again if the window changes shape */
function move(to, s, curve) {
  shot = to; handled = false; const a = { ...cam }; let b = fit(to()); const half = Math.PI; let yaw = b.yaw; while (yaw - a.yaw > half) yaw -= 2 * half; while (a.yaw - yaw > half) yaw += 2 * half;
  return over(s, x => { if (stale) { stale = false; b = fit(to()); } cam.to = mixv(a.to, b.to, x); cam.dist = a.dist * (b.dist / a.dist) ** x; cam.yaw = a.yaw + (yaw - a.yaw) * x; for (const k of ["pitch", "shiftX", "shiftY"]) cam[k] = a[k] + (b[k] - a[k]) * x; }, curve);
}
const quietly = p => p.catch(() => {});
const pause = s => { const mine = turn; return wait(s).then(() => { if (mine !== turn) throw "stopped"; }); };
function frame(now) {
  for (const f of [...running]) f(now);
  if (stale && !running.size) settle();
  if (cam.spin && !drag && !calm) { const dt = Math.min(50, now - last) / 1000; cam.yaw += cam.spin * dt; if (now - turnedAt > 5000) { cam.spin *= Math.exp(-dt / 1.6); if (Math.abs(cam.spin) < .0012) cam.spin = 0; } }   // it turns a while, then stands, and everything is drawn
  for (const k in push) if (Math.abs(push[k]) > 1e-4) { const d = push[k] * .16; push[k] -= d; if (k === "dyaw") cam.yaw += d; else if (k === "dpitch") cam.pitch = clamp(cam.pitch + d, -.35, 1.45); else cam.dist = clamp(cam.dist * Math.exp(d), 12, 16000); } else push[k] = 0;
  draw(now); overlay(); requestAnimationFrame(frame);
}

/* ---- words ---- */
let keyed = false;                                                              // a keyboard keeps its place when the buttons change
function say(text, big = "", acts = []) {
  if ($("acts").contains(document.activeElement) && document.activeElement.matches(":focus-visible")) keyed = true;
  $("say").textContent = text; $("big").textContent = big; if (!say.keep) $("sum").hidden = true;
  $("acts").replaceChildren(...acts.map(([label, go, plain]) => { const b = document.createElement("button"); b.textContent = label; if (plain) b.className = "plain"; b.onclick = () => begin(go); return b; }));
  if (keyed && acts.length && document.activeElement === body && $("notes").hidden) { keyed = false; $("acts").firstChild.focus(); }
}
function begin(scene) { turn++; running.clear(); if (scene !== opening) wake(); scene().catch(e => { if (e !== "stopped") throw e; }); }
/* sound starts with the visitor's first press, unless they have turned it off */
let mute = false; function wake() { if (!mute && !Sound.on) { Sound.turn(true); label(); } else Sound.wake(); }
const label = () => { $("sound").textContent = Sound.on ? "Mute" : "Unmute"; };
$("sound").onclick = () => { mute = Sound.on; Sound.turn(!Sound.on); label(); if (Sound.on) Sound.tune(SIENNA); };
document.addEventListener("visibilitychange", () => { if (!document.hidden) Sound.wake(); });
/* a scene of the story: no card, no path, no search */
function clear() { met = null; w.whole = -1; w.beads = []; w.path = []; cam.spin = 0; say.keep = false; body.classList.remove("explore", "met", "close"); $("card").hidden = $("find").hidden = true; }
const SKIP = [["Skip to the flowers", bloom, true]];

/* ---- one: a grain that divides, eight times ---- */
async function opening() {
  Object.assign(w, { t: 0, open: 0, bloom: 0, stems: 0, floorOn: 0, mark: 0 }); say("This is one colour.", "1", SKIP); shot = () => CUBE(0); Object.assign(cam, fit(CUBE(0))); await pause(2.3);
  const steps = [[1.4, 2.5, "These are eight. You can’t tell them apart."], [1.3, 1.1, "Nor these."], [.8, .06], [.75, .06], [.75, .06], [.75, .06], [.9, .06], [2.7, 0, "Every colour that six characters can name, from #000000 to #FFFFFF."]];
  for (let l = calm ? 8 : 1; l <= 8; l++) {
    const [s, hold, text] = steps[l - 1], from = w.open; $("big").textContent = fmt(8 ** l); if (text) $("say").textContent = text; else if (l === 3) $("say").textContent = "\u00a0"; Sound.strike(Sound.hz(l - 1), 0, .2);
    quietly(over(s, x => { w.open = from + (l - from) * x; }, l === 8 ? glide : smooth)); await move(() => CUBE(l), s, l === 8 ? glide : smooth); if (hold) await pause(hold);
  }
  await pause(2.6); say("One grain for each of them. Now give them all one rule.", "16,777,216", [["Show me the rule", rule], ...SKIP]); await move(() => CUBE(8), .8); drift(.07);
}

/* ---- two: the rule, done by hand ---- */
const ink = ([r, g, b]) => r * .3 + g * .59 + b * .11 > 120 ? "#111" : "#fff", tile = (x, d, c = "") => `<b class="${c}" style="--c:${d ? hexOf(d) : "#dededc"};--t:${d ? ink(rgbOf(d)) : "#111"}">${x}</b>`;
/* eight digits over the count of each. `at` is the digit being counted now: its tiles stand out, the others step back */
function sums(d, at, upTo) {
  const a = count(d), whole = upTo >= 8; $("sum").hidden = false;
  $("sum").innerHTML = d.map(x => tile(x, d, at < 0 ? "" : x === at ? "up" : "dim")).join("") + (upTo < 0 ? "" : "<hr>" + a.map((x, i) => tile(i < upTo ? x : "", whole ? a : null)).join("") + a.map((_, i) => `<i class="${i === at ? "up" : ""}">${i}s</i>`).join(""));
}
async function countOut(d, quick = 1) {
  const a = count(d); for (let i = 0; i < 8; i++) { sums(d, i, i); await pause((a[i] ? .4 : .2) * quick); sums(d, i, i + 1); Sound.strike(Sound.hz(a[i]), 0, .2); await pause((a[i] ? .55 : .25) * quick); } sums(d, -1, 8);
}
async function rule() {
  const d = digitsFromRgb([242, 169, 0]); drift(.05);
  say("Any colour can be written as eight digits, 0 to 7.", "", SKIP); say.keep = true; sums(d, -1, -1); quietly(move(() => ({ ...CUBE(8), wide: 1650, tall: 1550 }), 1.4)); Sound.tune(d, .22); await pause(4.6);
  say("The rule is to count them. How many 0s? How many 1s?", "", SKIP); sums(d, -1, 0); await pause(2.6); await countOut(d); await pause(.8);
  say("The answer is eight digits too, so it is another colour.", "", [["Ask all 16,777,216", bloom]]); say.keep = false;
}

/* ---- three: every colour goes to stand with the ones that share its answer ---- */
const stemsAt = t => 1 - smooth((t - 2) / 2);
async function bloom() {
  clear(); const from = w.bloom; w.t = 0; w.mark = 0; w.open = 8; say("Colours with the same answer go and stand together."); Sound.rush(7, .16);
  for (let i = 0; i < 22; i++) Sound.strike(Sound.hz(i * 5 % 8) * (i % 3 ? 2 : 1), .9 + i * .21, .05 + .002 * i, 1.8);
  const grow = over(8, (_, x) => { w.bloom = Math.max(from, x); w.stems = Math.max(0, (x - .55) / .45); w.floorOn = smooth((x - .3) / .7); }); await move(HOME, 4.6); body.classList.add("close"); w.whole = nodeOf(CROWN); quietly(move(FLOWER, 3.6)); await grow;
  const wide = [["See them all", garden, true]]; say("These all have the same answer. Together they make a flower.", "40,320", wide); await move(FLOWER, .5); await pause(5); await garden();
}
async function garden() {
  w.whole = -1; say("One flower for every answer. Each stem leads to the answer itself.", "6,435", [["Make them all count", counting], ["Look around first", explore, true]]); Sound.rush(4, .07, 200, 700); await move(HOME, 5); body.classList.remove("close"); drift(.03);
}

/* ---- four: eight counts ---- */
const LINES = ["First count. Every flower falls into its answer.", "Second count.", "Third count.", "Fourth count.", "Fifth count.", "Sixth count.", "Seventh count.", "Eighth count. Three are left."]; let counted = false;
async function counting() {
  clear(); if (w.t > 0) await back(2); Object.assign(w, { t: 0, mark: 0, open: 8, bloom: 1, stems: 1, floorOn: 1 }); const end = [["Skip to the end", ending, true]]; say(LINES[0], fmt(TOTAL), end); quietly(move(HOME, 2.5));
  for (let k = 0; k < 8; k++) {
    const s = calm ? .01 : k < 2 ? 3.6 : 1.9; $("say").textContent = LINES[k]; Sound.rush(s, .2 - k * .012, 220, 1100 - k * 90); Sound.strike(55, 0, .5, 2.6);
    const held = MASS[k].reduce((a, m, n) => { if (m) a.push([m, n]); return a; }, []).sort((a, b) => b[0] - a[0]).slice(0, 4); held.forEach(([, n], i) => NODES[n].forEach((x, j) => Sound.strike(Sound.hz(x) * (i % 2 ? 2 : 1), s * .62 + j * .085 + i * .02, .055, 1.2)));
    if (k === 3) quietly(move(THREE, 7));
    await over(s, x => { w.t = k + x; w.stems = stemsAt(w.t); $("big").textContent = fmt(k ? LEFT[x > .75 ? k + 1 : k] : Math.round(TOTAL * (LEFT[1] / TOTAL) ** smooth(x * 1.15))); }, even); $("big").textContent = fmt(LEFT[k + 1]); await pause(calm ? 1.8 : k < 2 ? 1 : .3);
  }
  await pause(1.4); await ending();
}
async function ending() {
  clear(); counted = true; Object.assign(w, { t: 8, mark: 0, open: 8, bloom: 1, stems: 0, floorOn: 1 }); const out = [["Find your own colour", again, true]], mine = turn;
  say("These change places for ever, between two colours.", "14,660,416", out); const dance = calm ? 0 : swap(mine); await move(PAIR, 3.6); await pause(3.6); swapping = false; await dance; if (mine !== turn) return;
  say("These have stopped, all on one colour.", "2,116,800", out); await move(BALL, 4.4); await pause(1.6);
  say("Count it, and it answers with itself.", "#804028", out); say.keep = true; sums(SIENNA, -1, 0); quietly(move(BALL, .8)); await pause(1.6); await countOut(SIENNA, .8); await pause(2.4);
  say("Of all 16,777,216, only this one does.", "#804028", out); Sound.tune(SIENNA, .42, .26); await pause(4);
  say("The same eight digits, drawn as a ring. It is the grain you started with.", "#804028", [["Find your own colour", again]]); say.keep = false; quietly(move(RING, 5)); await over(5, x => { w.mark = x; }, even);
  if (!calm) await over(9, x => { if (!handled) cam.yaw = -.47 + .13 * Math.sin(x * 2 * Math.PI); }, even);
}
let swapping = false;
async function swap(mine) { swapping = true; while (mine === turn && swapping) { try { const t0 = w.t >= 9 ? 9 : 8; await over(2.2, x => { w.t = Math.min(t0 + x, t0 + .9999); }, even); w.t = t0 === 9 ? 8 : 9; Sound.strike(w.t === 9 ? 110 : 146.83, 0, .16, 3); await pause(.4); } catch { return; } } }
/* time run backwards, to the flowers */
const back = s => { const t0 = w.t, m0 = w.mark, s0 = w.stems; return over(s, x => { w.t = t0 * (1 - x); w.mark = m0 * (1 - Math.min(1, x * 5)); w.stems = Math.max(s0 * (1 - x) + x * x, 0); }, smooth); };
async function again() { clear(); say("Every colour back to its flower."); Sound.rush(6, .18, 1200, 260); quietly(move(HOME, 5)); await back(1.5 + .55 * w.t); await explore(); }

/* ---- five: yours ---- */
let used = false;
async function explore() {
  clear(); Object.assign(w, { t: 0, open: 8, bloom: 1, stems: 1, floorOn: 1, mark: 0 }); body.classList.add("explore"); $("find").hidden = false;
  say(used ? "" : innerWidth > 1100 ? "Drag to turn, scroll or pinch to go in, and press any grain to meet its colour." : "Press any grain to meet its colour. Drag to turn.", "", [[counted ? "Count again" : "Make them all count", counting]]); await move(ROAM, 2); drift(.03);
}
let met = null, came = canvas;
function ring(d) {   // eight places, from the top, anticlockwise; a digit is a thickness
  const at = (r, a) => { const t = -Math.PI / 2 - a * Math.PI / 4; return (50 + r * Math.cos(t)).toFixed(3) + " " + (50 + r * Math.sin(t)).toFixed(3); };
  $("ring").innerHTML = d.map((x, i) => x ? `<path fill="${hexOf(d)}" d="M${at(46, i)}A46 46 0 0 0 ${at(46, i + 1)}L${at(46 - 6.5 * x, i + 1)}A${46 - 6.5 * x} ${46 - 6.5 * x} 0 0 1 ${at(46 - 6.5 * x, i)}Z"/>` : "").join("");
}
const fateOf = d => { const f = future(d), steps = f.findIndex(isEnd); return { f, steps, rests: f[steps].join("") === SIENNA.join("") }; };
function meet(d, from = canvas) {
  turn++; running.clear(); cam.spin = 0; met = d; came = from; used = true; $("say").textContent = "";
  const { f, steps, rests } = fateOf(d), kin = SIZE[nodeOf(d)], path = f.slice(0, Math.max(rests ? 1 : 2, steps + (rests ? 1 : 2))), n = `${steps} count${steps > 1 ? "s" : ""}`;
  $("card").hidden = false; body.classList.add("met"); $("hex").textContent = hexOf(d); $("digits").textContent = d.join(" "); ring(d);
  $("fate").textContent = (kin === 1 ? "No other colour is made of these eight digits. " : `It is one of ${fmt(kin)} colours made of the same eight digits. `)
    + (rests ? steps ? `In ${n} it comes to rest on the one colour that describes itself.` : "It is the one colour that describes itself, and it never moves." : steps ? `In ${n} it reaches the two that change places for ever.` : "It is one of the two that change places for ever.")
    + (path.some(x => x.includes(8)) ? " The empty square is an answer with an 8 in it, which is no colour." : "");
  $("path").innerHTML = path.map(x => `<li style="--c:${x.includes(8) ? "transparent" : hexOf(x)}"></li>`).join(""); mark(0); $("follow").hidden = rests && !steps;
  w.whole = nodeOf(d); w.path = []; for (let n = nodeOf(d), k = 0; k < 9 && !HEARTS.has(n); k++, n = NEXT[n]) w.path.push(n);
  w.beads = [{ id: idOf(d), t: 0, size: 2.2, lift: .01 }]; Sound.tune(d); if (from !== canvas) $("card").focus({ preventScroll: true });
  if (w.t > 0 || w.stems < 1) quietly(back(1 + .3 * w.t));
  const o = OUT[nodeOf(d)], close = Math.min(cam.dist, upright() ? 95 : 70); quietly(move(() => ({ to: placeAlone(d, 0), dist: close, yaw: Math.atan2(o[0], o[2]) + .5, pitch: clamp(Math.asin(o[1]) + .1, -.3, 1.2), kind: "card" }), 3.4).then(() => drift(.05)));
}
const mark = k => [...$("path").children].forEach((e, i) => e.classList.toggle("on", i === k));
/* down with it: every colour counts along, and the camera stays with this one */
async function follow() {
  const d = met, { f, steps, rests } = fateOf(d), n = Math.max(1, steps + (rests ? 0 : 1)), id = idOf(d), far = upright() ? 1500 : 1050;
  cam.spin = 0; mark(0); $("fate").textContent = "Each count takes it to its own answer."; if (w.t > 0) await back(.8); w.beads = [{ id, t: 0, size: 2.2, lift: .01 }];
  const s0 = w.stems, d0 = cam.dist, y0 = cam.yaw, p0 = cam.pitch, spot = fit({ to: [0, 0, 0], dist: 1, kind: "card" }); let gone = 0; shot = null;
  const at = t => { cam.to = placeAlone(d, t); w.beads = [{ id, t, size: Math.max(2.2, cam.dist * .017), lift: .01 + cam.dist * .012 * Math.min(1, t) }]; };
  await over(2.6, x => { w.stems = s0 * (1 - x); cam.dist = d0 * (far / d0) ** x; cam.pitch = p0 + (.24 - p0) * x; cam.shiftX = spot.shiftX; cam.shiftY = spot.shiftY; at(0); });
  for (let k = 0; k < n; k++) {
    const s = calm ? .01 : k < 2 ? 3.4 : 2.1, a = gone; Sound.rush(s, .12, 260, 900);
    await over(s, x => { at(k + Math.min(x, .9999)); gone = a + s * x; cam.yaw = y0 + .09 * gone; }, even); at(k + 1); mark(Math.min(k + 1, $("path").children.length - 1)); await pause(Sound.on ? Sound.tune(f[k + 1], .13) + .2 : calm ? 1.2 : .5);
  }
  /* it has arrived. Now everything else comes after it */
  $("fate").textContent = "And now all the others."; Sound.rush(9, .2, 220, 1100); const small = cam.dist * .017, ball = .6 * Math.cbrt(MASS[7][stateNode(d, n)]);
  quietly(move(() => ({ ...(rests ? BALL() : PAIR()), wide: rests ? 1500 : 1700, tall: rests ? 1300 : 1500, kind: "card" }), 3));
  await over(10, x => { w.t = 8 * x; w.beads = [{ id, t: n, size: small, lift: 12 + ball * 1.1 * smooth(x * 1.6) }]; }, x => x < .5 ? x * .66 : .33 + (x - .5) * 1.34);
  $("fate").textContent = rests ? "Here it rests. 2,116,799 other colours end here too." : "Here it changes places for ever. 14,660,415 other colours end here too.";
  await move(() => ({ ...(rests ? BALL() : PAIR()), wide: rests ? 420 : 960, tall: rests ? 420 : 700, kind: "card" }), 3); drift(.04);
}
$("follow").onclick = () => begin(follow); $("play").onclick = () => { mute = false; wake(); Sound.tune(met); };
function leave() { const to = came === canvas ? canvas : $("hexin"); begin(async () => { const t = w.t; explore(); if (t > 0) { w.t = t; w.stems = 0; await back(1 + .4 * t); } }); to.focus({ preventScroll: true }); }
$("close").onclick = leave;
function go(text) {
  const m = /^#?([0-9a-f]{6}|[0-9a-f]{3})$/i.exec(text.trim()), e = $("hexin"); e.setCustomValidity(""); e.setAttribute("aria-invalid", !m);
  if (!m) { e.setCustomValidity("Write a colour as six digits or letters A to F, such as #0A84FF"); e.reportValidity(); return; }
  const s = m[1].length === 3 ? [...m[1]].map(c => c + c).join("") : m[1]; wake(); meet(digitsFromRgb([0, 2, 4].map(i => parseInt(s.slice(i, i + 2), 16))), $("find"));
}
const seek = () => go($("hexin").value || $("pick").value); $("find").onsubmit = e => e.preventDefault(); $("go").onclick = seek; $("hexin").onkeydown = e => { if (e.key === "Enter") { e.preventDefault(); seek(); } }; $("hexin").oninput = () => $("hexin").setCustomValidity("");
$("pick").onchange = () => { $("hexin").value = $("pick").value.toUpperCase(); seek(); }; $("any").onclick = () => { $("hexin").value = hexOf(digitsOf(Math.random() * TOTAL | 0)); seek(); };
const notes = open => { $("notes").hidden = !open; $("how").setAttribute("aria-expanded", open); (open ? $("shut") : $("how")).focus(); }; $("how").onclick = () => notes($("notes").hidden); $("shut").onclick = () => notes(false);

/* ---- drawn over the picture: a circle round the chosen grain, and the ring's eight digits ---- */
function onPage(p) {
  const v = sceneNow.view, P = sceneNow.proj, q = [0, 1, 2].map(i => v[i] * p[0] + v[4 + i] * p[1] + v[8 + i] * p[2] + v[12 + i]); if (q[2] > -.1) return null;
  return [((P[0] * q[0] + P[8] * q[2]) / -q[2] * .5 + .5) * innerWidth, (.5 - (P[5] * q[1] + P[9] * q[2]) / -q[2] * .5) * innerHeight, P[5] * innerHeight / -q[2] * .5];
}
{ const s = $("over"); s.innerHTML = '<circle id="here" fill="none"/><path id="rim" fill="none"/>' + SIENNA.map(x => `<text>${x}</text>`).join(""); }
function overlay() {
  if (!sceneNow) return; const b = w.beads[0], q = b && onPage(placeAlone(digitsOf(b.id), b.t)), e = $("here"); e.style.display = q ? "" : "none"; if (q) { e.setAttribute("cx", q[0]); e.setAttribute("cy", q[1]); e.setAttribute("r", Math.max(13, b.size * .55 * q[2] + 7)); }
  const show = w.mark > .97 && w.t >= 8, x = unit(cross([0, 1, 0], w.face)), at = (r, a) => add(add(SMALL, x, Math.cos(a) * r), [0, 1, 0], Math.sin(a) * r); $("rim").style.display = show ? "" : "none";
  if (show) $("rim").setAttribute("d", "M" + Array.from({ length: 73 }, (_, i) => { const p = onPage(add(at(251, i * Math.PI / 36), w.face, 57)); return p ? p[0].toFixed(1) + " " + p[1].toFixed(1) : "0 0"; }).join("L"));
  document.querySelectorAll("#over text").forEach((t, i) => { t.style.display = show ? "" : "none"; if (show) { const p = onPage(at(284, Math.PI / 2 + (i + .5) * Math.PI / 4)); if (p) { t.setAttribute("x", p[0]); t.setAttribute("y", p[1]); } } });
}

/* ---- hands ---- */
const push = { dyaw: 0, dpitch: 0, dzoom: 0 }, held = new Map(); let drag = null, apart = 0;
canvas.onpointerdown = e => { try { canvas.setPointerCapture(e.pointerId); } catch {} held.set(e.pointerId, [e.clientX, e.clientY]); drag = { x: e.clientX, y: e.clientY, far: held.size > 1 ? 99 : 0 }; apart = 0; };
canvas.onpointermove = e => { const was = held.get(e.pointerId); if (!was || !drag) return; held.set(e.pointerId, [e.clientX, e.clientY]); const dx = e.clientX - was[0], dy = e.clientY - was[1];
  if (held.size === 2) { const [a, b] = [...held.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (apart) push.dzoom -= Math.log(d / apart) * 1.4; apart = d; drag.far = 99; handled = true; return; }
  drag.far += Math.abs(dx) + Math.abs(dy); if (drag.far > 5) { push.dyaw -= dx * .005; push.dpitch += dy * .004; cam.spin = 0; handled = true; } };
canvas.onpointerup = canvas.onpointercancel = e => { const tap = drag && drag.far < 6 && e.type === "pointerup" && held.size === 1; held.delete(e.pointerId); apart = 0; if (!held.size) drag = null;
  if (tap && body.classList.contains("explore") && w.t === 0) { const from = settled ? stage.full : stage.live, s = from.w / innerWidth, c = stage.read(from, e.clientX * s, from.h - e.clientY * s); if (c) { wake(); meet(digitsFromRgb(c)); } } };
canvas.addEventListener("wheel", e => { e.preventDefault(); push.dzoom += clamp(e.deltaY * (e.deltaMode ? .05 : .0016), -.4, .4); cam.spin *= .5; handled = true; }, { passive: false });
addEventListener("keydown", e => {
  if (e.key === "Escape") { if (!$("notes").hidden) notes(false); else if (!$("card").hidden) leave(); return; } if (e.target !== canvas) return;
  const m = { ArrowLeft: ["dyaw", -.25], ArrowRight: ["dyaw", .25], ArrowUp: ["dpitch", .18], ArrowDown: ["dpitch", -.18], "+": ["dzoom", -.35], "=": ["dzoom", -.35], "-": ["dzoom", .35] }[e.key]; if (m) { push[m[0]] += m[1]; handled = true; e.preventDefault(); } });
canvas.addEventListener("webglcontextlost", e => { e.preventDefault(); lost = true; $("sorry").textContent = "The browser has put the picture away. It should be back in a moment."; $("sorry").hidden = false; });
canvas.addEventListener("webglcontextrestored", () => { stage = new Stage(canvas); shown = worldShown = ""; lost = false; $("sorry").hidden = true; });   // everything on the graphics card is worked out again from nothing
window.piece = { w, cam, get stage() { return stage; }, shots: { CUBE, HOME, ROAM, FLOWER, THREE, PAIR, BALL, RING }, fit, meet, explore, begin, opening, bloom, garden, counting, ending, again, rule, follow, back, set budget(n) { budget = n; }, get settled() { return settled; } };
requestAnimationFrame(frame); begin(opening);
}
