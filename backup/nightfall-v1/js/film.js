/* Nightfall plays once behind the statement, at the head of the page. The rest of the page is the page's own: nothing here moves it. */
(function () {
"use strict";
if (typeof document === "undefined") return;

const v = document.getElementById("film"), replay = document.getElementById("replay"), body = document.body, stage = v.parentElement;
const portrait = matchMedia("(orientation: portrait)");
/* a visitor who asks to save data, whom the browser calls 2G or whose link it estimates under 1 Mbit/s gets the still and no
   worker: under 1 MB, not 4 (Chromium alone reports these). Never "3g" by itself: Chrome reported it, rtt 400, on a loopback
   server with nothing to estimate from, and to the audit of 2026-11-05 on a link that played the film, but it reported it
   at 50 kbit/s too. The estimate tells them apart: loopback 1.5, Slow 4G 1.3, Fast 3G 1.65; Slow 3G 0.4, 2G 0.05 (2026-11-06,
   throttled). Above it the film's own GUARD and STALL measure what the link does */
const link = navigator.connection || {}, lean = link.saveData || /2g/.test(link.effectiveType) || link.downlink < 1;
const reducedMotion = matchMedia("(prefers-reduced-motion: reduce)");
const root = new URL("../", document.currentScript.src);   // the site's root: the films and the worker are the same from ar/
const GUARD = 6000;  // ms the film may take to start before its final frame stands in: Safari starts it only once it expects to play
                     // through, about 4 s in on a 2.4–3.2 Mbit/s link
const STALL = 2000;  // ms the film may then fall behind real time, in all, while the page is visible, before its final frame stands
                     // in: short pauses count together (on Slow 4G they stretched its 12 s to 21)
let timer = 0, guard = 0, last = 0, at = 0, behind = 0, started = false, enlisted = false;
let playbackAttempt = 0;
const again = replay.textContent;   // Replay's word once the film has played here; until then the button offers to play it (2026-11-28)
/* the film's one control stays where it is and says what a press does: it stops the film while it plays or waits to (it runs
   15 s beside the statement: WCAG 2.2, 2.2.2), and plays it once it is still. Never hidden once shown, so a press keeps the
   keyboard's focus (until the review of 2026-12-01 it was hidden while the film played) */

/* the poster is the frame the visitor is about to see: the film's first until it plays (until 2026-11-25 its last, so the
   film's ending showed for a moment before its opening), its last when it will not play, and then nothing downloads. The
   film's own frame holds until that last one is ready: dropped at once, the poster it had, its first frame, stood between
   them on a slow link, the film run back to its opening (the review of 2026-11-28) */
function source(load) {
  const p = portrait.matches;
  v.poster = new URL(load ? (p ? "film/nightfall-portrait-open.jpg" : "film/nightfall-landscape-open.jpg")
                          : (p ? "film/nightfall-portrait.jpg" : "film/nightfall-landscape.jpg"), root).href;
  if (load) v.src = new URL(p ? "film/nightfall-portrait.mp4" : "film/nightfall-landscape.mp4", root).href;
  else if (v.hasAttribute("src")) {
    const attempt = playbackAttempt, frame = new Image();
    frame.src = v.poster;
    const drop = () => {
      if (attempt === playbackAttempt && body.dataset.state === "still" && v.poster === frame.src) {
        v.removeAttribute("src"); v.load();
      }
    };
    frame.decode().then(drop, drop);   // a frame that cannot be had (an EncodingError) drops the source all the same
  }
}
/* an ended film keeps its last frame, if it is this orientation's (a phone turned while it played ended on the other's,
   cropped); one stopped short of its end gives way to the poster, the same composition */
function still(e) {
  playbackAttempt++;
  clearInterval(timer); clearTimeout(guard); v.pause();
  if (!(e && e.type === "ended" && v.src.includes(portrait.matches ? "-portrait." : "-landscape."))) source(false);
  body.dataset.state = "still"; replay.hidden = false; replay.textContent = started ? again : replay.dataset.play;
  enlist();
}
function tick() {
  const t = v.currentTime, now = performance.now();
  if (started && !document.hidden) behind = Math.max(0, behind + (now - at) - (t - last) * 1000);   // a hidden page's time does not count
  last = t; at = now;
  if (behind > STALL) still();
}
function film() {
  const attempt = ++playbackAttempt;
  if (v.src.endsWith(portrait.matches ? "-portrait.mp4" : "-landscape.mp4")) v.currentTime = 0; else source(true);
  body.dataset.state = "film"; replay.hidden = false; replay.textContent = replay.dataset.stop; started = false; behind = 0; last = v.currentTime; at = performance.now();
  clearInterval(timer); timer = setInterval(tick, 80);
  clearTimeout(guard); guard = setTimeout(still, GUARD);
  // A stopped play() can settle after a new press. Only the current attempt owns the timers and label.
  v.play().then(() => {
    if (attempt === playbackAttempt) { clearTimeout(guard); started = true; }
  }, () => { if (attempt === playbackAttempt) still(); });
}
v.addEventListener("ended", still);
v.addEventListener("error", still);
replay.addEventListener("click", () => body.dataset.state === "film" ? still() : film());
reducedMotion.addEventListener("change", e => { if (e.matches && body.dataset.state === "film") still(); });
portrait.addEventListener("change", () => { if (body.dataset.state === "still") source(false); });
/* a visitor who has read past it is done with it: it plays on while any of it shows under the header, and never out of view */
new IntersectionObserver(([e]) => { if (!e.isIntersecting && body.dataset.state === "film") still(); },
                         { rootMargin: -document.querySelector(".bar").offsetHeight + "px 0px 0px" }).observe(stage);

/* the worker, once the film is still: its install fetches the precache past the HTTP cache (0.7 MB), which on a first
   visit would take the link from the film as it starts. A new build's worker waits (sw.js): it may not take over a page
   still loading. This page's script has run, so it asks a waiting worker in, now or once it has installed; the next load
   is the new build */
function enlist() {
  if (enlisted || lean || !("serviceWorker" in navigator)) return;
  enlisted = true;
  navigator.serviceWorker.register(new URL("sw.js", root)).then(reg => {
    const letIn = w => w && w.postMessage("take-over");
    letIn(reg.waiting);
    reg.addEventListener("updatefound", () => { const w = reg.installing; w.addEventListener("statechange", () => { if (w.state === "installed") letIn(w); }); });
  }).catch(() => {});   /* insecure context — run online-only */
}
/* the film, unless the page opens past it (an anchor, a scroll the browser restored, or a return through the history,
   which restores even the top: Chrome without its back-forward cache replayed the film to a visitor back from the
   contact page): that is not the visitor's moment */
const how = (performance.getEntriesByType("navigation")[0] || {}).type;
if (lean || reducedMotion.matches || location.hash.length > 1 || scrollY > innerHeight / 4 || how === "back_forward") still();
else film();

/* last: it tells the probes this script ran to its end (tools/probe-settle.py). An engine that throws above keeps it, and the
   stage its dark ground under the statement: no rule draws on it since the passage retired (2026-11-25), and one that drew the
   last frame would show the ending first, wherever the script runs after the first paint */
document.documentElement.classList.remove("no-js");
})();
