/* The sound. A digit is a note: 0 to 7 are the eight notes of one octave, so every colour is a tune of eight. */
const Sound = (() => {
  const STEPS = [0, 2, 4, 5, 7, 9, 11, 12];
  let ctx = null, out = null, wet = null, on = false;
  const hz = digit => 220 * 2 ** (STEPS[Math.min(7, digit)] / 12);
  function build() {
    ctx = new (window.AudioContext || window.webkitAudioContext)(); out = ctx.createGain(); out.gain.value = 0;
    const squeeze = ctx.createDynamicsCompressor(); out.connect(squeeze).connect(ctx.destination);
    const room = ctx.createConvolver(), n = ctx.sampleRate * 3.2, b = ctx.createBuffer(2, n, ctx.sampleRate);
    for (let c = 0; c < 2; c++) { const d = b.getChannelData(c); let low = 0; for (let i = 0; i < n; i++) { const t = i / n; low += (Math.random() * 2 - 1 - low) * (.55 - .5 * t); d[i] = low * (1 - t) ** 3.2; } }
    room.buffer = b; wet = ctx.createGain(); wet.gain.value = .55; wet.connect(room).connect(out);
  }
  /* a struck bar: a soft fundamental, and a bright overtone that dies at once */
  function strike(f, at = 0, loud = .2, ring = 1.6) {
    if (!on) return; const t = ctx.currentTime + at + .01;
    for (const [m, a, d] of [[1, 1, ring], [2, .16, ring * .5], [3.98, .22, ring * .16], [9.1, .05, .06]]) {
      const o = ctx.createOscillator(), g = ctx.createGain(); o.frequency.value = f * m; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(loud * a, t + .004); g.gain.exponentialRampToValueAtTime(.0001, t + d);
      o.connect(g); g.connect(out); g.connect(wet); o.start(t); o.stop(t + d + .05); }
  }
  /* air: what sixteen million grains sound like when they move */
  function rush(dur, loud = .12, from = 300, to = 1400) {
    if (!on) return; const t = ctx.currentTime, s = ctx.createBufferSource(), n = ctx.sampleRate * 2, b = ctx.createBuffer(1, n, ctx.sampleRate), d = b.getChannelData(0); for (let i = 0; i < n; i++) d[i] = Math.random() * 2 - 1;
    const f = ctx.createBiquadFilter(), g = ctx.createGain(); f.type = "bandpass"; f.Q.value = .8; f.frequency.setValueAtTime(from, t); f.frequency.exponentialRampToValueAtTime(to, t + dur * .55); f.frequency.exponentialRampToValueAtTime(from * .6, t + dur);
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(loud, t + dur * .5); g.gain.linearRampToValueAtTime(0, t + dur); s.buffer = b; s.loop = true; s.connect(f).connect(g); g.connect(out); g.connect(wet); s.start(t); s.stop(t + dur + .1);
  }
  function tune(digits, gap = .17, loud = .19) { digits.forEach((x, i) => strike(hz(x), i * gap, i === 7 ? loud * 1.15 : loud, i === 7 ? 2.8 : 1.3)); return gap * 8; }
  return {
    hz, strike, rush, tune, get on() { return on; },
    wake() { if (on && ctx.state !== "running") ctx.resume().catch(() => {}); },                                      // a phone call stops a page's sound
    turn(want) { if (want && !ctx) try { build(); } catch { ctx = null; } if (!ctx) return; on = want; if (want) ctx.resume().catch(() => {}); out.gain.setTargetAtTime(want ? .9 : 0, ctx.currentTime, .08);
      if (!want) setTimeout(() => { if (!on) ctx.suspend().catch(() => {}); }, 600); }                          // turned off, it stops running once it has faded
  };
})();
