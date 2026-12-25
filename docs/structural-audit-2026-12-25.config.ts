/**
 * Every shared hardcoded value of cytherai.com in one place, as it stood on 2026-12-25 (commit fbcca8a).
 *
 * A REFERENCE: nothing loads this file, and changing a value here changes nothing. The site has no compile step, so a
 * browser could not run it; a stylesheet's @media rules, a page's markup, a shell script and a Python tool could not read
 * it either. The owner of each value is the file named beside it. Why it is not wired in, and what would hold the copies
 * equal instead, is docs/structural-audit-2026-12-25.md, section 3.
 *
 * Each line reads:  name: value,   // `the text as its source writes it` : the files that write it
 *
 * Left out: visible copy (it belongs in the HTML), numbers used once in one rule, and secrets, of which there are none.
 */

/** The identity kit's Paper and Ink, and the inks and edges made from them. */
export const colors = {
  paper: "#f4f1ea",          // `--ground:#f4f1ea` : css/film.css, css/room.css
  paperHeadMeta: "#f4f1ea",  // `content="#f4f1ea"` : index.html, ar/index.html, contact.html, 404.html
  paperManifest: "#f4f1ea",  // `#f4f1ea` : manifest.webmanifest
  ink: "#16161a",            // `--ink:#16161a` : css/film.css, css/room.css
  inkSoft: "#4a4741",        // `--soft:#4a4741` : css/film.css, css/room.css
  inkDim: "#6b675f",         // `--dim:#6b675f` : css/film.css, css/room.css
  /** The 3:1 line under a link. One colour under two names: film.css calls it --rule, room.css --edge. */
  linkLineHome: "#807a70",   // `--rule:#807a70` : css/film.css
  linkLineRooms: "#807a70",  // `--edge:#807a70` : css/room.css
  /** The faint separator. room.css gives it the name film.css uses for the line under a link. */
  hairlineHome: "#d4cec2",   // `--hairline:#d4cec2` : css/film.css
  hairlineRooms: "#16161a24", // `--rule:#16161a24` : css/room.css
  paperLifted: "#ebe7dd",    // `--lift:#ebe7dd` : css/room.css
  wrong: "#b33a26",          // `--wrong:#b33a26` : css/room.css
  plateGround: "#07070a",    // `#07070a` : css/film.css
  plateShadow: "#000c",      // `#000c` : css/film.css
  skipLinkGround: "#242424", // `background:#242424;` : css/film.css, css/room.css
  /** The mark on the dark header. It is a file's own colour and is never applied by a filter. */
  logoOnDark: "#f0ece2",     // `#f0ece2` : assets/logo/cytherai.svg, tools/render-mark.py
  logoOnPaper: "#16161a",    // `#16161a` : assets/logo/cytherai-ink.svg, icon.svg, tools/render-mark.py
} as const;

/** The header's smoked glass: one bar, declared in both stylesheets. */
export const glass = {
  body: "#242424d9",           // `#242424d9` : css/film.css, css/room.css
  bodyOpaqueFallback: "#292725", // `#292725` : css/film.css, css/room.css
  link: "#faf5eb",             // `#faf5eb` : css/film.css, css/room.css
  linkHover: "#fff",           // `#fff` : css/film.css, css/room.css
  linkRule: "#f5e0bb",         // `#f5e0bb` : css/film.css, css/room.css
  rim: "#f8ead663",            // `#f8ead663` : css/film.css, css/room.css
  rimPhone: "#f8ead638",       // `#f8ead638` : css/film.css, css/room.css
  innerLight: "#fff6df4f",     // `#fff6df4f` : css/film.css, css/room.css
  innerLightPhone: "#fff6df26", // `#fff6df26` : css/film.css, css/room.css
  innerFoot: "#fff4da26",      // `#fff4da26` : css/film.css, css/room.css
  sheenStart: "#f9eccd21",     // `#f9eccd21` : css/film.css, css/room.css
  sheenMiddle: "#3329202b",    // `#3329202b` : css/film.css, css/room.css
  sheenEnd: "#eed9be19",       // `#eed9be19` : css/film.css, css/room.css
  contactRim: "#fff0d766",     // `#fff0d766` : css/film.css, css/room.css
  contactTint: "#fff1d914",    // `#fff1d914` : css/film.css, css/room.css
} as const;

/** Widths and heights, in px, at which a layout changes. @media cannot read a custom property, so each is typed again. */
export const breakpoints = {
  oneColumnMaxWidth: 760,          // `max-width:760px` : css/film.css, css/room.css
  phoneMaxWidth: 620,              // `max-width:620px` : css/film.css, css/room.css
  smallPhoneMaxWidth: 460,         // `max-width:460px` : css/film.css, css/room.css
  headerTwoRowsMaxWidthEnglish: 407, // `max-width:407px` : css/film.css, css/room.css
  headerTwoRowsMaxWidthArabic: 396, // `max-width:396px` : css/film.css, css/room.css
  headerScrollsAwayMaxHeight: 480, // `max-height:480px` : css/film.css, css/room.css
  /** Below this the phone's composition is used. Written three ways, so a change must reach all five files. */
  sceneTooShortMaxHeightCss: 300,  // `max-height:300px` : css/film.css
  sceneTooShortMaxHeightPages: 300, // `max-height: 300px` : index.html, ar/index.html, js/film.js
  sceneTallEnoughMinHeight: 301,   // `min-height: 301px` : index.html, ar/index.html
} as const;

export const layers = {
  behindTheWords: -1,   // `z-index:-1` : css/film.css
  homeHeader: 3,        // `z-index:3` : css/film.css
  roomHeader: 5,        // `z-index:5` : css/room.css
  skipLink: 6,          // `z-index:6` : css/film.css, css/room.css
} as const;

/** Latin letter-spacing. Arabic is never spaced: it breaks the joins. */
export const letterSpacing = {
  label: "0.08em",      // `.08em` : css/film.css, css/room.css
  roomLabel: "0.04em",  // `.04em` : css/room.css
  body: "-0.01em",      // `-.01em` : css/film.css, css/room.css
  heading: "-0.02em",   // `-.02em` : css/film.css, css/room.css
  display: "-0.03em",   // `-.03em` : css/film.css
} as const;

/** The front door's scene. */
export const scene = {
  startTimeoutMs: 6000,        // `GUARD = 6000` : js/film.js
  stallLimitMs: 2000,          // `STALL = 2000` : js/film.js
  stallCheckMs: 80,            // `setInterval(tick, 80)` : js/film.js
  /** Under this estimate, in Mbit/s, the visitor gets the still picture and no worker. */
  leanDownlinkMbit: 1,         // `link.downlink < 1` : js/film.js
  leanConnectionPattern: /2g/, // `/2g/.test(link.effectiveType)` : js/film.js
  /** Opened further down than this share of a screen, a page does not play the scene. */
  scrolledPastScreens: 1 / 4,  // `scrollY > innerHeight / 4` : js/film.js
  mediaPrefix: "film/scene-",  // `film/scene-` : js/film.js, index.html, ar/index.html, sw.js, deploy.paths
} as const;

export const contact = {
  email: "contact@cytherai.com",         // `contact@cytherai.com` : contact.html, ar/contact.html, index.html, ar/index.html
  ndaEmail: "nda@cytherai.com",          // `nda@cytherai.com` : contact.html, ar/contact.html, cythercad/index.html, pages/brief.html
  securityEmail: "security@cytherai.com", // `security@cytherai.com` : pages/security.html, contact.html, ar/contact.html
  subjectMaxCharacters: 60,              // `.slice(0, 60)` : contact.html, ar/contact.html
  /** Gmail refused a link of 9,800 characters. */
  webmailLinkMaxCharacters: 8000,        // `gmail.href.length > 8000` : contact.html, ar/contact.html
  gmailComposeUrl: "https://mail.google.com/mail/?tf=cm&to=", // `https://mail.google.com/mail/?tf=cm&to=` : contact.html, ar/contact.html
  outlookWorkComposeUrl: "https://outlook.office.com/mail/deeplink/compose?to=", // `https://outlook.office.com/mail/deeplink/compose?to=` : contact.html, ar/contact.html
  outlookPersonalComposeUrl: "https://outlook.live.com/mail/0/deeplink/compose?to=", // `https://outlook.live.com/mail/0/deeplink/compose?to=` : contact.html, ar/contact.html
} as const;

/** The published origin. The site calls no API and holds no key. */
export const origin = {
  host: "cytherai.com",                    // `cytherai.com` : CNAME
  url: "https://cytherai.com/",            // `https://cytherai.com/` : index.html, ar/index.html, sitemap.xml
  socialCard: "https://cytherai.com/assets/og/og-card.jpg", // `https://cytherai.com/assets/og/og-card.jpg` : index.html, contact.html
  socialCardArabic: "https://cytherai.com/assets/og/og-card-ar.jpg", // `https://cytherai.com/assets/og/og-card-ar.jpg` : ar/index.html, ar/about.html
  socialCardWidth: 1200,                   // `content="1200"` : index.html, ar/index.html
  socialCardHeight: 630,                   // `content="630"` : index.html, ar/index.html
  hstsMaxAgeSeconds: 31_536_000,           // `max-age=31536000` : tools/probe-origin.py
} as const;

export const offlineWorker = {
  cachePrefix: "cytherai-substrate-", // `cytherai-substrate-` : sw.js, generate-integrity.sh, tools/vaic_validate.py
  takeOverMessage: "take-over",       // `take-over` : sw.js, js/film.js
  buildIdLength: 16,                  // `[0-9A-F]{16}` : sw.js, tools/vaic_validate.py
  fileVersionLength: 12,              // `[0-9a-f]{12}` : sw.js
  integrityAlgorithm: "sha384",       // `sha384` : generate-integrity.sh, index.html
} as const;

export const repository = {
  canonicalRef: "refs/heads/master",  // `refs/heads/master` : publish.sh, tools/test-vaic.py
  publishedBranch: "gh-pages",        // `gh-pages` : publish.sh
  rollbackPrefix: "rollback/",        // `rollback/` : publish.sh
  corpus: "vaic/cytherai-obligations.v3.json", // `vaic/cytherai-obligations.v3.json` : tools/vaic_validate.py, tools/vaic_restamp.py, tools/probe-origin.py
  evidenceLedger: "vaic/evidence/current-browser-observations.v0.json", // `vaic/evidence/current-browser-observations.v0.json` : tools/test-site.py, tools/vaic_record.py
} as const;

/** What the tools need on the machine that runs them. */
export const toolchain = {
  javaScriptCore: "/System/Library/Frameworks/JavaScriptCore.framework/Versions/A/Helpers/jsc", // `/System/Library/Frameworks/JavaScriptCore.framework/Versions/A/Helpers/jsc` : verify.sh, tools/canon.py, tools/test-api.py, tools/vaic_restamp.py
  chrome: "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", // `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome` : tools/probe-ink.py, tools/probe-settle.py, tools/render-og-film.py
  mobileSafariBundle: "com.apple.mobilesafari", // `com.apple.mobilesafari` : tools/probe-ios.py, tools/probe-return.py
  websocketClient: "1.9.2",           // `websocket-client==1.9.2` : README.md
  previewPort: 8000,                  // `-p 8000` : README.md
  ciRunner: "macos-26",               // `runs-on: macos-26` : .github/workflows/verify.yml
  ciTimeoutMinutes: 15,               // `timeout-minutes: 15` : .github/workflows/verify.yml
} as const;

/** The bounds a page is held to by the probes and the tests. */
export const qualityBounds = {
  textContrast: 4.5,                  // `4.5` : tools/probe-arrival.py, tools/probe-ink.py, tools/test-site.py
  linkLineContrast: 3,                // `LINE_CONTRAST = 3` : tools/probe-arrival.py
  largestContentfulPaintMs: 2500,     // `LCP_BOUND_MS = 2500` : tools/probe-arrival.py
  cumulativeLayoutShift: 0.01,        // `CLS_BOUND = 0.01` : tools/probe-arrival.py
  leanPageBytes: 1_000_000,           // `LEAN_BYTES = 1_000_000` : tools/probe-arrival.py
  readingInkSupportPixels: 64,        // `BOUND, SUPPORT, INF = 4.5, 64` : tools/probe-ink.py
  widthsPx: [320, 360, 390, 430, 600, 760, 761, 1024, 1100, 1101, 1280, 1440, 1920], // `(320, 360, 390, 430, 600, 760, 761, 1024, 1100, 1101, 1280, 1440, 1920)` : tools/probe-widths.py
} as const;
