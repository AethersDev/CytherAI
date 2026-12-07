# Production asset promotion log

One entry per asset promoted into the deployment artifact. Studies never ship;
every shipped asset is **DERIVED** (deterministically produced from
canonical repository state), **COMPUTED** (deterministically produced from a
fixed input the receipt names, not from repository state) or **ILLUSTRATIVE**
(claim-free imagery whose status is stated in adjacent HTML). Every entry records the reproduction
command and the output digest; a promoted asset with no receipt is a defect.
`tools/test-assets.py` (a `./verify.sh` stage) re-reads these receipts: every output's
bytes must match its digest and size, every live DERIVED entry's state checksum and
canonical parameters must equal the current manifest's, and every served file under
`assets/` and `film/`, the icon, and every icon and card the web manifest and the pages
name must have an entry.

An entry is the record of a promotion. Those of retired assets (OG-CARD-V1, OG-CARD-V2, OG-CARD-AR-V2, ICON-V1,
SURFACE-TERMINAL, MOT-001/002, NIGHTFALL) stand as written: the tools they name retired with them
(`backup/README.md` maps every path that moved), a retired DERIVED entry stays bound to the
state it records, and their Deployment lines describe the build identity of their day; since
2026-09-08 it has been a projection of every served byte.

---

## STILL's scene — the homepage's opening, in four compositions, with their first and last frames

| | |
|---|---|
| Asset ID | IMG-035 |
| Classification | **ILLUSTRATIVE** |
| Source | STILL's second instrument (IMG-034), rendered again for the page from the film's own score in the owner's study (`~/Desktop/cyther-studies/cytherai/still/home/`, outside the repository; `home.py` imports the film's `scene.py`): Blender 5.3.0, Cycles on Metal, 64 samples, the film's motion blur (shutter 0.42), the floor a shadow catcher on a transparent film, the key and top lights held. The cut: `Blender -b --factory-startup --python-exit-code 1 -P home.py -- <en|ar> <desktop|phone> --cut --res <1920 1000, or 1080 2082 upright> --samples 64`, the film's 16.7 s to 27.7 s at 24 a second, 264 frames, the camera locked: frame 0 and frames 60 to 148 rendered (the balls move from 19.201 s to 21.287 s by the film's `score.npz`, its light whole at rest + 1.4 s), the others copies of frame 0 or 148 (`use_animated_seed` off, so an unchanged scene renders the same frame). The last frames are the stills of 2026-12-05, `home.py -- <en|ar> <desktop|phone>` (the film's 24.0 s; 2880×1500 and 1170×2256): the desktop pair as the owner approved them, the phone pair at the framing the owner chose later that day, the lens shifted −0.06 where the first crop had −0.13, so that all eight balls stay in view (at −0.13 four stood off the English frame before the first move and one off the Arabic at rest, by the score's positions through the camera; that crop's stills and cut are `out/*-phone.crop-v1*` in the study). Against its placed last frame, scaled to the cut's size (lanczos), each cut's held frame (22.87 s, read at 10.9 s of the file) gives SSIM 0.9992 and PSNR 56.4 dB (both desktop cuts), 0.9987 and at least 45.4 dB (both phone cuts). Each is laid on the page's paper by `compose.sh` (#f4f1ea; a 3 px median on the alpha against the denoiser's isolated pixels; the shadow faded over the bottom 12% and the leading 4%): the frames into H.264 (libx264, preset slow, CRF 18, tune film, BT.709 limited range, its transfer said to be sRGB (`setparams`; the file's colour box), the index first, no sound), frame 0 into the first frame and the still into the last, each handed over by ffmpeg as RGB and encoded by libjpeg (`cjpeg -quality 85 -sample 1x1 -optimize -progressive`). The paper is drawn in RGB (`format=rgba` on the colour source), and every file's bare paper, an 8 px square at the top of its leading edge, is the page's to within a level: 244 241 234 in the eight JPEGs (`djpeg`), 245 241 235 in the four films' last frames (ffmpeg, BT.709 limited range, exact rounding), the nearest an 8-bit limited-range film comes to it. On a page of #f4f1ea Chrome 158 and the iOS Simulator's WebKit (iPhone 16 Pro Max, iOS 26.5) show exactly that: the eight JPEGs in the page's colour, the four films 1 level from it in red and blue. The first placement, never published, left the paper to ffmpeg's colour source, whose YUV comes back to RGB by the frame's width, the JPEGs to ffmpeg's encoder and the films' transfer unsaid: both phone compositions' stills stood 5 levels off the page's paper in blue and the desktop stills 2, and Chrome, converting a film that does not say sRGB, showed all four films' paper 3 levels light (`docs/deploy.md` §5bg). Each film's darkest pixel, channel by channel over every frame (`darkest.py`), is the ground `tools/probe-ink.py` was also run over (`docs/deploy.md` §5bg). |
| Output | `film/scene-en-desktop.mp4` · 242,017 bytes · `film/scene-en-desktop-open.jpg` · 39,981 bytes · `film/scene-en-desktop.jpg` · 79,030 bytes · `film/scene-en-phone.mp4` · 382,097 bytes · `film/scene-en-phone-open.jpg` · 53,331 bytes · `film/scene-en-phone.jpg` · 59,462 bytes · `film/scene-ar-desktop.mp4` · 237,356 bytes · `film/scene-ar-desktop-open.jpg` · 40,384 bytes · `film/scene-ar-desktop.jpg` · 79,636 bytes · `film/scene-ar-phone.mp4` · 377,544 bytes · `film/scene-ar-phone-open.jpg` · 52,742 bytes · `film/scene-ar-phone.jpg` · 59,272 bytes |
| SHA-256 | scene-en-desktop.mp4 `1ee3ad3df4978ef58dbc241039221d30c4edfa9f2a0fc3f34c382671826ba82e` · scene-en-desktop-open.jpg `a50663d446ed2c6abe8411150ecd216f8f20709684fd1de4d73f3c6177c8baaa` · scene-en-desktop.jpg `9a3048156925bfbcf98f4c8b503d73ef316cb474f45a6455d4325b9346d69648` · scene-en-phone.mp4 `1c0ba0b201ecaf29584a6a66a909a7285bd04e391434e73fd2041b43f348dc21` · scene-en-phone-open.jpg `c2f9c20118f8195434bdb976276c57591d6a7fc35baf50b7f969f930bd3d2e0a` · scene-en-phone.jpg `b5ad74f8cd6d057382caa897546eee1f410f5a38f65437d2389e38d5f39ca4b7` · scene-ar-desktop.mp4 `ae32609bfa80251a413cdc2ca5bdd1fd180415f358f467ea579d7e15a6396428` · scene-ar-desktop-open.jpg `b185cb8d9ff992896f66fdb64183e4a2f8939b930d811a7f50c8135c23e034ce` · scene-ar-desktop.jpg `bd9e908cdf2e737b913d5e9adba6756984ee1a45fef1f27c0d062ffc679b187e` · scene-ar-phone.mp4 `3f115a24bba81a4bfc1d525b91a3e0ff2a853baadf88ac83c24a962db7700d8f` · scene-ar-phone-open.jpg `2444a3468d68a9a0d09ff2e87b70b46349924f05f44f5b3d09ffba3bcf3dff90` · scene-ar-phone.jpg `128b80f5eac0f237cb38274c16a1dd8c3b8fd92fe8e7d551bfb52c7318bb4d90` |
| Deployment | Listed in `deploy.paths`; the four last frames precached (`sw.js`). |

## STILL — the film, its first and last frames, and its instrument at rest

| | |
|---|---|
| Moved | 2026-12-06: the film and its first frame are its room's (`pages/still.html`, `ar/still.html`) since the front door opens on its scene (IMG-035); its last frame, the mark, the front door's still state until then, moved to `backup/still-reel-v1/film/` with the front door as last published. The receipt below stands as written, that output's path moved with the bytes. |
| Asset ID | IMG-034 |
| Classification | **ILLUSTRATIVE** |
| Source | The owner's film STILL (`~/Desktop/cyther-studies/cytherai/still/`, outside the repository), its delivery `deliver/still_4x5.mp4`: 1080×1350, 24 fps, 46.0 s, stereo, sha256 `f4e7f9af2ec533013832752f50cf16d1e8c8d4a9cddffd719288d8d6313755fd`. On 2026-12-03 its drone was taken out of `sound.py` (`a += drone(3.0, T_B, 0.035)` and the function), `sim.py` and `sound.py` run again, the sound edited as `finish.py` edits it and muxed onto the delivery's own video stream, copied (its MD5 unchanged); the cut with the drone is the study's `deliver/previous/still_4x5.with-drone.mp4`. Web encode: `ffmpeg -i still_4x5.mp4 -vf scale=1080:-2:flags=lanczos -c:v libx264 -preset slow -tune film -crf 28 -profile:v high -pix_fmt yuv420p -g 48 -c:a aac -b:a 128k -movflags +faststart film/still.mp4` (ffmpeg 9.0.2; SSIM 0.9995 against the delivery at its own size). First and last frames: `ffmpeg -i film/still.mp4 -frames:v 1` and `ffmpeg -sseof -0.2 -i film/still.mp4 -update 1`, the last the mark on the film's paper, #f3f0e7. At rest: the study's cover, `deliver/still_cover.jpg` (sha256 `ea9a7e5a8056e3f7f8ea3b598ca3fbd07c3306112e78d1d8079af0c15e22e90a`), the lit instrument at rest from above, scaled to 864×1080 (lanczos). Each JPEG through `sips -s format jpeg -s formatOptions 82`, then `jpegtran -copy none -progressive -optimize`, its decoded pixels the baseline file's (`djpeg`, to the byte). |
| Output | `film/still.mp4` · 7,029,860 bytes · `film/still-open.jpg` · 48,248 bytes · `backup/still-reel-v1/film/still.jpg` · 36,627 bytes · `backup/principle-screen-v1/film/still-rest.jpg` · 131,487 bytes |
| SHA-256 | still.mp4 `ac2ce57cb580425cf60969b6f34a6938cf02ecf2a8d8d3c6e091ff961e89b267` · still-open.jpg `e46c347383341ee72fd0e2edab7e9733ee50cdb92c76b0e0eb0896bb8ecae1b2` · still.jpg `f0a63fc8a112e1e066616c6e20fbc902e9357ae1c70e0ba01243a358ee817ecf` · still-rest.jpg `b811fa0efa9fd2b28ac00c3a567de3f9b148d15d27846f99a9ff0501884c5f13` |
| Supersedes | IMG-027, Nightfall, retired to `backup/nightfall-v1/` on 2026-12-03 (below) |
| Deployment | Listed in `deploy.paths`. |

## NIGHTFALL — the homepage film and final-frame posters, retired

| | |
|---|---|
| Retired | 2026-12-03: the homepage's film until STILL (IMG-034) replaced it; the six files moved to `backup/nightfall-v1/film/` with the two front doors, their stylesheet and their script as last published. The receipt below stands as written, its output paths moved with the bytes. |
| Asset ID | IMG-027 |
| Classification | **ILLUSTRATIVE** |
| Source | The Nightfall study's corrected frames (`out/master/assembled/` and `out/portrait-master/assembled/`: 363 frames each at 24 fps, 1440×900 and 810×1440), the frames its two locked masters were encoded from. The delivered films are a lighter encode of those frames, made so that a first visit on a slow link reaches the ending (two-pass x264: `-preset veryslow -tune film -b:v 1600k -maxrate 2200k -bufsize 4400k -g 24 -keyint_min 24 -sc_threshold 0 -pix_fmt yuv420p -movflags +faststart`): 1.63 and 1.62 Mbit/s against the masters' 3.61 and 2.94. The locked masters stay in the study, unchanged (6,826,522 and 5,559,950 bytes; sha256 `e5f00551382617a4b430f82c04589ac06acd3d017c2829919dc7e6c8780b560b`, `3cf963b25fa3cb2d4269e3e8424e92cf81d8213807a5ef7f131bcd1f78434157`). The JPEGs are frame 362 of each locked master, extracted with FFmpeg at JPEG quality 2; against the delivered films' last decoded frames they stand at 35.8 dB (landscape) and 38.2 dB (portrait). |
| Output | `backup/nightfall-v1/film/nightfall-landscape.jpg` · 149,546 bytes · `backup/nightfall-v1/film/nightfall-landscape.mp4` · 3,086,626 bytes · `backup/nightfall-v1/film/nightfall-portrait.jpg` · 104,556 bytes · `backup/nightfall-v1/film/nightfall-portrait.mp4` · 3,068,849 bytes · `backup/nightfall-v1/film/nightfall-landscape-open.jpg` · 54,281 bytes · `backup/nightfall-v1/film/nightfall-portrait-open.jpg` · 57,244 bytes |
| SHA-256 | nightfall-landscape.jpg `fd5acae31a275bc046be49abc1b795b8b1f7bcd54abf9672b1d67b2598cd3cd8` · nightfall-landscape.mp4 `845ad7dab68bb19141089d8e6948232296f939249337a35b8978d0dc70542784` · nightfall-portrait.jpg `33ab33aea7691fc755bada04aa7ddb5bde81ddae2a0b1e7094b743d26ac0f4d8` · nightfall-portrait.mp4 `83144cc130f94039fa2b6764bb6cd0cd8782361488436451283ac0db419d9a78` · nightfall-landscape-open.jpg `fb899b3f4e432baba432b7073de1e7c2f401c3e443258a568862e17c417cbdd6` · nightfall-portrait-open.jpg `e0df06577b08c6e16eb2a260a70bcc9c7c9bed8748c64f80d9903fcec98da1bc` |
| First frames | Since 2026-11-25: each encode's own (`ffmpeg -i film/nightfall-<orientation>.mp4 -frames:v 1 -q:v 3`), shown until the film plays. |
| Progressive | Since 2026-11-28 the four JPEGs are progressive, transcoded without loss (`jpegtran -copy none -progressive -optimize`; the decoded pixels are those of the baseline files, `djpeg` to the byte): on a slow link the whole frame resolves at once where a baseline file drew from the top down behind a hard edge. The baseline files were 150,874, 104,198, 55,797 and 58,452 bytes (`git show 5d39cda:film/…`). |
| Deployment | Listed in `deploy.paths`. |

---

## IDENTITY-PART — the mark as a part, on the About pages

| | |
|---|---|
| Asset ID | IMG-033 |
| Classification | **ILLUSTRATIVE** — a rendering of the mark designed as a part (STANDARD No. 001) on its own engineering drawing, a design and not a manufactured object; the caption beside it on each About page says so |
| Source | The identity kit's rendering, `deliver/standard/photos/hero.jpg` in `~/Desktop/cyther-studies/cyther-rod/cytherai/identity` (outside the repository): Blender, Cycles, from the kit's checked CAD solids (`standard/render.py`), measured by its `verify.py`. Copied byte for byte; nothing in this repository renders it. |
| Output | `assets/identity/standard-001.jpg` · 2400×1500 · 217,440 bytes |
| SHA-256 | standard-001.jpg `dc76ce4b4d606cd9ee4116b63ae796456783bb3943de6b9c1b33ae7ae1a48432` |
| Deployment | Listed in `deploy.paths`; shown by `pages/about.html` and `ar/about.html` (`tools/test-site.py` holds both to it and to its real size). |
| Owner sign-off | The owner, 2026-12-01, of the mock-up that showed it there: *the photograph of the mark as a physical part gives the identity kit a natural home* |

---

## IDENTITY-CARD — English link preview, the identity kit's

| | |
|---|---|
| Asset ID | IMG-031 |
| Classification | **ILLUSTRATIVE** — a rendering of the mark designed as a part (STANDARD No. 001), a design and not a manufactured object; every page that names it says so in `og:image:alt` |
| Source | The identity kit's Open Graph image, `deliver/web/og-1200x630.jpg` in `~/Desktop/cyther-studies/cyther-rod/cytherai/identity` (outside the repository): built by the kit's `make.py` from its checked CAD solids and their Blender rendering, measured by its `verify.py`. Copied byte for byte; nothing in this repository renders it. Its line, *Every claim carries its check.*, is the kit's. |
| Output | `assets/og/og-card.jpg` · 1200×630 · 61,587 bytes |
| SHA-256 | og-card.jpg `a74371a3090d0172ede2b55fda99ee1c9c2d2f6bd8de94f46febf3f54bd81085` |
| Deployment | Listed in `deploy.paths`; named by the seven English pages that previewed IMG-028. The Arabic pages kept IMG-029 (the film's last frame with the Arabic statement) until 2026-11-24, the kit having no Arabic card; IMG-032 is its line in Arabic on the kit's rendering. |
| Supersedes | IMG-028, retired to `backup/nightfall-card-v1/` on 2026-11-23 (below) |
| Owner sign-off | The owner, 2026-11-23: *yes*, to the kit's paper icons and link-preview card in this release |

---

## NIGHTFALL-CARD-V1 — English link preview with the film's last frame, retired

| | |
|---|---|
| Retired | 2026-11-23: served as `assets/og/og-card.jpg` until the identity kit's Open Graph image (IMG-031) replaced it; the bytes and the composition `tools/og-card.html` moved to `backup/nightfall-card-v1/`. The receipt below stands as written, its output path moved with the bytes. |
|---|---|
| Asset ID | IMG-028 |
| Classification | **ILLUSTRATIVE** |
| Source | The landscape rooftop poster with the published mark and English statement. Run `python3 tools/render-og-film.py`. |
| Output | `backup/nightfall-card-v1/assets/og/og-card.jpg` · 163,456 bytes |
| SHA-256 | og-card.jpg `aeec5c1d39124e5a02127ef74f12ed75fc3c5d2cfd4873c620dd4a45df6287f6` |
| Deployment | Listed in `deploy.paths`. |

---

## IDENTITY-CARD-AR — Arabic link preview, the identity kit's card with its line in Arabic

| | |
|---|---|
| Asset ID | IMG-032 |
| Classification | **ILLUSTRATIVE** — a rendering of the mark designed as a part (STANDARD No. 001), a design and not a manufactured object; every page that names it says so in `og:image:alt` |
| Source | The composition of the identity kit's English card (IMG-031; `social()` in the kit's `kit.py`) with its line in Arabic, `tools/og-card-ar.html`. The picture: the kit's rendering of the part with nothing drawn on it, `tools/og-plate-standard-001.jpg`, which is the kit's `deliver/standard/photos/social.jpg` byte for byte (45,420 bytes, sha256 `62f66269eac3ad60202575c55c13b4bd3df718f17e084c3edfb2cc3a507aee9b`; the kit lays its English card on the PNG that JPEG was written from, which it does not keep). The name: where the kit sets it (capitals 40 px high, from 72 px, on a baseline at 112 px), and it is `assets/logo/cytherai-ink.svg` seen at its name alone (IMG-022), the part beside it being the mark; the kit's wordmark is that drawing at 1/6.5 (the same 1,306 path commands, every point within 0.005 of a logo unit). The line: *مع كلّ ادّعاء طريقة للتحقّق منه.*, the wording handed over on 2026-11-24 for the kit's *Every claim carries its check.*, in the site's IBM Plex Sans Arabic 400 (`fonts/`) at 52 px, right-aligned from the kit's margin. The kit's descriptor (*AI research · Systems · Verification*) is not carried: it has no Arabic wording. |
| Command | `python3 tools/render-og-film.py ar` (headless Chrome renders `tools/og-card-ar.html` at 1200×630, device scale 1, from a local server on 127.0.0.1; `sips` writes the JPEG at 88) |
| Output | `assets/og/og-card-ar.jpg` · 1200×630 · 74,718 bytes |
| SHA-256 | og-card-ar.jpg `efe59d8ac37e677987c2a742f1b0f959603ffb671577e2d42ff58090e0fb6bb8` |
| Determinism | Run twice; byte-identical (Google Chrome 157.0.8103.79, the same machine). |
| Acceptance checks | Measured against the plate and the kit's English card: the line's ink spans x 76 to 432 and y 196 to 322 (the English line's: 74 to 430, 212 to 295), 60 px short of the part's base at its nearest, and nothing is drawn below it; the name's ink box is the English card's to a pixel and its centre of darkness within 0.06 px across and 0.26 px down; right of the words the picture stands 54.6 dB from the plate and 41.1 dB from the English card (written from the PNG). `tools/test-site.py` holds the card to the logo file, seen at its name whole and without the mark. By eye, at full size and at 400 px wide: the letters join, each shadda sits on its letter, the full stop ends the line at its left. The line is lighter than the English card's, which is Inter 600: the site carries no Arabic weight above 400. |
| Deployment | Listed in `deploy.paths` (the path IMG-029 had); named by the five Arabic pages that previewed IMG-029, whose `og:image:alt` now says what it shows. |
| Supersedes | IMG-029, retired to `backup/nightfall-card-v1/` on 2026-11-24 (below) |
| Owner sign-off | The wording: the handoff the owner passed on 2026-11-24, *Use this line on the Arabic paper card*. The built picture had not been seen by the owner when this entry was written. |

---

## NIGHTFALL-CARD-AR-V1 — Arabic link preview with the film's last frame, retired

| | |
|---|---|
| Retired | 2026-11-24: served as `assets/og/og-card-ar.jpg` until the identity kit's card with its line in Arabic (IMG-032) replaced it; the bytes and the composition `tools/og-card-ar.html` moved to `backup/nightfall-card-v1/` at the paths they had. The receipt below stands as written, its output path moved with the bytes. |
|---|---|
| Asset ID | IMG-029 |
| Classification | **ILLUSTRATIVE** |
| Source | The same rooftop poster with the published mark and Arabic statement. Run `python3 tools/render-og-film.py ar`. |
| Output | `backup/nightfall-card-v1/assets/og/og-card-ar.jpg` · 159,603 bytes |
| SHA-256 | og-card-ar.jpg `cb1bfb6d33b232a04f886fdab7f1a7f4604b177113810a6b5d1b409f91ad78bc` |
| Deployment | Listed in `deploy.paths`. |

---

## ICON — the mark on paper, the identity kit's icon

| | |
|---|---|
| Asset ID | IMG-030 |
| Source | The identity kit (`~/Desktop/cyther-studies/cyther-rod/cytherai/identity`, outside the repository): its `favicon.svg` and its `icon()` rule (`kit.py`): the mark in Ink `#16161a` on Paper `#f4f1ea` to the edges, about the centre, at 0.80 of the square, 0.86 under 64 px |
| Classification | **COMPUTED** |
| Command | `python3 tools/render-mark.py` |
| Fixed input | As IMG-022: the figure `4 2 1 0 1 0 0 0`, the one of 8**8 that describes itself. |
| Method | `icon.svg`: the computed mark alone, Ink, and Paper where the browser's theme is dark; byte-identical to the kit's `favicon.svg`. The rasters: the kit's rule drawn by this repository's own rasterizer (exact areas, 8 by 8 samples near an edge), not copies of the kit's files, which its browser drew: against them 39.9 dB (180 px, the kit's `apple-touch-icon.png`), 33.7 dB (192) and 38.0 dB (512), 0.4 to 1.2% of pixels apart by more than 16 levels, at the marks' edges; at 32 px 23.6 dB, the kit's mark standing a fraction of a pixel off its centre. `icon-512-maskable.png` is `icon-512.png`'s picture: the mark's outer radius is 36.8 of 100, inside the central 80% circle. `favicon.ico`: the icon at 16 and 32 px, 32-bit DIBs. |
| Outputs | `favicon.ico` · 5,430 bytes · `icon.svg` · 448 bytes · `assets/icons/icon-180.png` · 1,949 bytes · `icon-192.png` · 2,044 bytes · `icon-512.png` · 6,698 bytes · `icon-512-maskable.png` · 6,698 bytes |
| SHA-256 | ico `0486a1154c4eb78ef38261039caca6f14c9e13ce26ae34e7ea375fd9b4e1b95d` · svg `a43f6212fb39070b7fbe3083858fbf1ccc2389b48b1adc725e7f8c134eea73dd` · 180 `0be22fea868c2e120e600e42df4e6193f41290497c96939809ebcd4fcb90bb32` · 192 `8c79edd2279cf09e3e65dbcd6dd326657f8982645404c4dfc6370d5515310e98` · 512 `8a521ed02f1c2d262081d4ac45bd4e956c02dbd268de865371b3a7bef971d95f` · maskable `8a521ed02f1c2d262081d4ac45bd4e956c02dbd268de865371b3a7bef971d95f` |
| Determinism | Run twice; all outputs byte-identical (fixed zlib through `tools/pngout.py`). |
| Acceptance checks | The generator stops unless the computed mark is the drawn one; the icon and the favicon are what it writes (`tools/test-site.py`). |
| Deployment | `deploy.sh` allowlist (paths unchanged). `sw.js` ASSETS keeps `icon.svg`, the favicon every page links; the rasters are fetched by the OS at install or pin time. |
| Supersedes | IMG-021, the mark on a rounded Night square (the sheet's icon), retired to `backup/mark-night-icons-v1/` on 2026-11-23 (below) |
| Owner sign-off | The owner, 2026-11-23: *yes*, to the kit's paper icons and link-preview card in this release |

---

## ICON-NIGHT — the mark on Night as the site's icon, retired

| | |
|---|---|
| Retired | 2026-11-23: served as `favicon.ico`, `icon.svg` and `assets/icons/icon-{180,192,512,512-maskable}.png` until the identity kit's paper icons (IMG-030) replaced them; the bytes moved to `backup/mark-night-icons-v1/` at the paths they had. The receipt below stands as written, its output paths moved with the bytes. |
|---|---|
| Asset ID | IMG-021 |
| Source | The owner's sheet "A mark that counts itself" (`~/Desktop/cyther-studies/sheet.html`, kept outside the repository), adopted 2026-11-21: its icon, the mark at 0.74 on a Night square with corners of radius 22 |
| Classification | **COMPUTED** |
| Command | `python3 tools/render-mark.py` |
| Fixed input | The number eight: of the 8**8 = 16,777,216 fillings of eight positions with 0 to 7, the one in which position n is as thick as the number of positions n thick, `4 2 1 0 1 0 0 0` (found by enumeration). Drawn from the top, anticlockwise, 45° a position, on a 100-unit square: outer radius 46, 6.5 a unit, every end cut along a ray from the centre. Ink `#f0ece2`, Night `#09090b`, the sheet's. |
| Method | `icon.svg`: the computed mark, byte-identical to the sheet's icon. The rasters: each pixel the shapes' exact area where it lies wholly in or out, 8 by 8 samples where an edge is within reach; `icon-192.png`, `icon-512.png` the icon with transparent corners (`any`); `icon-180.png` (apple-touch) and `icon-512-maskable.png` the mark at 0.74 on Night to the edges (the platform rounds them), the mark inside the central 80% circle (radius 34 of 40). `favicon.ico`: the icon at 16 and 32 px, 32-bit DIBs. |
| Outputs | `backup/mark-night-icons-v1/favicon.ico` · 5,430 bytes · `backup/mark-night-icons-v1/icon.svg` · 530 bytes · `backup/mark-night-icons-v1/assets/icons/icon-180.png` · 1,838 bytes · `icon-192.png` · 2,763 bytes · `icon-512.png` · 8,827 bytes · `icon-512-maskable.png` · 6,245 bytes |
| SHA-256 | ico `b7efc5a9703590f0fc501563b4ef72c088ed488c53f80e2684ae101d7ecb4164` · svg `60ff285f4e60a4673c9c4056ba201dddff25ebe4feb67e9b66c9ac8061e48004` · 180 `96d56581528d824180e568171f7d5c6307e4314a47dc15d548ec9bc5459143a0` · 192 `a247d382e5ca7f8ad7a6eb4ff40dcb1d856313965a79fb7b322dbc20f88e131f` · 512 `f4cf4bdcc37d7f1e5bef643ae8a33321c3f3bd2ce631085a548fd9829f38e545` · maskable `ef7c9fcdbf8f082db37e803c9820c1ad01d61b03d9ddb77632f0f41af9fe6002` |
| Determinism | Run twice; all outputs byte-identical (fixed zlib through `tools/pngout.py`). |
| Acceptance checks | The generator stops unless the computed mark is the drawn one; the logo, the icon and the favicon are what it writes, every page's header shows the logo, and two positions swapped is refused (`tools/test-site.py`). At 16 px a unit is 0.77 px and the thinnest bands show grey: the sheet's icon at its own scale. |
| Deployment | `deploy.sh` allowlist (paths unchanged). `sw.js` ASSETS keeps `icon.svg`, the favicon every page links; the rasters are fetched by the OS at install or pin time. |
| Supersedes | IMG-009, the Cyther Seal, retired whole to `backup/seal-v1/` on 2026-11-21 (below) |
| Owner sign-off | The owner, 2026-11-21: "here the new logo" (the sheet); trademark registration later, when it is needed |

---

## LOGO — the CytherAI logo

| | |
|---|---|
| Asset ID | IMG-022 |
| Source | The owner's sheet, its horizontal logo: the mark and the name beside it, the mark twice the capitals' height (92 units against 45.5) |
| Classification | **COMPUTED** (the mark) with the name **drawn**: the letters are the sheet's own drawing, carried verbatim in `tools/render-mark.py` (`NAME`), on the mark's terms (one stroke a unit wide), not computed |
| Command | `python3 tools/render-mark.py` |
| Fixed input | As IMG-021. |
| Method | The computed mark and the drawn name in one SVG, Ink `#f0ece2`, viewBox 384.18 by 100; byte-identical to the sheet's horizontal logo. Every served page's header shows it as an image in the home link (34 px high, 30 px under 760 px wide), the four cards at 42 px. Since 2026-11-23 (the identity's paper round the film) every header is on paper and shows `cytherai-ink.svg`, the same drawing in the identity kit's Ink `#16161a`; `cytherai.svg`, in the sheet's Ink, stays for the cards, over the film, and is no longer served. |
| Outputs | `assets/logo/cytherai-ink.svg` · 384.18×100 units · 19,912 bytes · `assets/logo/cytherai.svg` · 19,912 bytes |
| SHA-256 | cytherai-ink.svg `d84165ce30d691cf3e84c187a424e7734a1e6012d8b5562248a97305027db3e4` · cytherai.svg `b6d98fce2e04827c5042b7b09a5c8efbd494bde093d43a583451599a7476bc2d` |
| Determinism | Run twice; byte-identical. |
| Acceptance checks | As IMG-021. |
| Deployment | Since 2026-12-01 (every header a bar of smoked glass): `cytherai.svg`: `deploy.sh` allowlist; precached by `sw.js`; its URL names its bytes (`?v=`, `generate-integrity.sh`'s `NAMED`) in every page and in the precache. `cytherai-ink.svg`: in the tree for the Arabic card (`tools/og-card-ar.html`), not in `deploy.paths`. From 2026-11-23 to that day the two stood the other way round: the ink logo served, in every header, on paper, and the light one in the tree for the cards. |
| Supersedes | The typed wordmark (`cyther<span>ai</span>` in Public) beside the Seal in every header (IMG-009, retired) |
| Owner sign-off | As IMG-021 |

---

## OG-CARD — the link-preview plate

| | |
|---|---|
| Asset ID | IMG-023 |
| Archive | The previous homepage film and previews are preserved in `backup/front-door-film-v1/` for the Nightfall release. |
| Source | The film's card as IMG-008 composed it: `tools/og-card.html`, `film/final-landscape.jpg` and the statement, unchanged; the identity's lockup is now the CytherAI logo (IMG-022, `assets/logo/cytherai.svg`, 42 px high) where the Cyther Seal and the typed wordmark stood (2026-11-21) |
| Classification | **ILLUSTRATIVE** — a frame of the film, a conceptual visualization; every page that names it says so in `og:image:alt` |
| Command | `python3 tools/render-og-film.py` (headless Chrome renders `tools/og-card.html` at 1200×630, device scale 1, from a local server on 127.0.0.1; `sips` makes the JPEG, quality 88) |
| Canonical inputs | None — the composition, the frame and the fonts (`adii/fonts/`) are tracked files. |
| Output | `backup/front-door-film-v1/assets/og/og-card.jpg` · 1200×630 · 186,363 bytes |
| SHA-256 | `48a78f293f81d39925bb1e4ae35d4c6480df3b01abc98e4e300b47afe4d6ee18` |
| Determinism | Run twice on Google Chrome 157.0.8103.50 (macOS, Apple Silicon); byte-identical output both runs. Chrome's PNG on the way to it equals IMG-008's bytes. Another Chrome or machine may rasterize differently; the receipt binds these bytes, not the renderer. |
| Acceptance checks | 1200×630 JPEG under 300 KB (the audit of 2026-11-05: IMG-008 was 612 KB, and link previews are commonly reported to drop an image over about 300 KB; that limit is reported, not documented by the services); the statement's edges clean on the dark frame at 100%, by eye. |
| Deployment | `deploy.sh` allowlist only; named by the English pages that previewed IMG-008. Not precached, not in the SRI fingerprint; no page requests it. |
| Supersedes | IMG-019, the same card with the Cyther Seal, retired to `backup/seal-v1/` on 2026-11-21 (below) |
| Owner sign-off | PENDING |

---

## OG-CARD-AR — the Arabic link-preview plate

| | |
|---|---|
| Asset ID | IMG-024 |
| Archive | The previous homepage film and previews are preserved in `backup/front-door-film-v1/` for the Nightfall release. |
| Source | The Arabic card as IMG-010 composed it: `tools/og-card-ar.html`, unchanged; the identity's lockup is now the CytherAI logo (IMG-022, `assets/logo/cytherai.svg`, 42 px high) where the Cyther Seal and the typed wordmark stood (2026-11-21) |
| Classification | **ILLUSTRATIVE** — a frame of the film, a conceptual visualization; both Arabic pages say so in `og:image:alt` |
| Command | `python3 tools/render-og-film.py ar` (as IMG-019) |
| Canonical inputs | None — the composition, the frame and the fonts (`adii/fonts/`, `fonts/`) are tracked files. |
| Output | `backup/front-door-film-v1/assets/og/og-card-ar.jpg` · 1200×630 · 181,107 bytes |
| SHA-256 | `b9dd9d74f159ffa9bd4be1396e26813306d28bc5425c275b9877150304ceeb34` |
| Determinism | Run twice on Google Chrome 157.0.8103.50 (macOS, Apple Silicon); byte-identical output both runs. Chrome's PNG on the way to it equals IMG-010's bytes. |
| Acceptance checks | As IMG-019; the Arabic joined and its marks unclipped. |
| Deployment | `deploy.sh` allowlist only; named by `ar/index.html` and `ar/contact.html`. Not precached, not in the SRI fingerprint; no page requests it. |
| Supersedes | IMG-020, the same card with the Cyther Seal, retired to `backup/seal-v1/` on 2026-11-21 (below) |
| Owner sign-off | PENDING |

---

## OG-CARD-FLAT — Both looked flat's link-preview plate, retired

| | |
|---|---|
| Retired | 2026-12-03: Both looked flat retired at the owner's direction (*it was made with an earlier identity*); the card moved to `backup/both-looked-flat-v1/` at the paths it had. The receipt below stands as written, its output paths moved with the bytes. |
| Asset ID | IMG-025 |
| Source | The sequence's last still (`flat/media/still-both-landscape.jpg`, IMG-016): both blocks under their flats, straight fringes on the first, rings on the second; the identity's lockup is now the CytherAI logo (IMG-022, `assets/logo/cytherai.svg`, 42 px high) where the Cyther Seal and the typed wordmark stood (2026-11-21) |
| Classification | **ILLUSTRATIVE** — a frame of the rendering; the page that names it says what it shows in `og:image:alt` |
| Command | `python3 tools/render-og-film.py flat` (headless Chrome renders `tools/og-card-flat.html` at 1200×630, device scale 1, from a local server on 127.0.0.1) |
| Canonical inputs | None — the composition, the still and the fonts are tracked files. |
| Method | The still covers the card; the darkening the pages set behind their words (a top band and a foot band); the identity's primary lockup (the Cyther Seal pixel-fitted at 34 px, left of the wordmark); *Both looked flat.* in Newsreader 300, 60 px, with *A demonstration in light* in Plex Mono above it, `#ece7dc` with the front door's text-shadow. |
| Output | `backup/both-looked-flat-v1/assets/og/og-card-flat.png` · 1200×630 · 274,611 bytes |
| SHA-256 | `e8882946e86c907ab2de74a5dfeedc2f703d350747ac4a87c0fcf9dab255d0af` |
| Determinism | Rendered on Google Chrome 157.0.8103.50 ; another Chrome or machine may rasterize differently; the receipt binds these bytes, not the renderer. |
| Acceptance checks | 1200×630 PNG; the title and the wordmark whole inside the 1.91:1 frame; the lines and the rings visible beside the title. |
| Deployment | `deploy.sh` allowlist only; named by `flat/index.html`. Not precached, not in the SRI fingerprint; no page requests it. |
| Supersedes | IMG-017, the same card with the Cyther Seal, retired to `backup/seal-v1/` on 2026-11-21 (below) |
| Owner sign-off | PENDING |

---

## OG-CARD-FLAT-AR — Both looked flat's link-preview plate, in Arabic, retired

| | |
|---|---|
| Retired | 2026-12-03: Both looked flat retired at the owner's direction (*it was made with an earlier identity*); the card moved to `backup/both-looked-flat-v1/` at the paths it had. The receipt below stands as written, its output paths moved with the bytes. |
| Asset ID | IMG-026 |
| Source | The sequence's last still (`flat/media/still-both-landscape.jpg`, IMG-016): both blocks under their flats, straight fringes on the first, rings on the second; the identity's lockup is now the CytherAI logo (IMG-022, `assets/logo/cytherai.svg`, 42 px high) where the Cyther Seal and the typed wordmark stood (2026-11-21) |
| Classification | **ILLUSTRATIVE** — a frame of the rendering; the page that names it says what it shows in `og:image:alt` |
| Command | `python3 tools/render-og-film.py flat-ar` (headless Chrome renders `tools/og-card-flat-ar.html` at 1200×630, device scale 1, from a local server on 127.0.0.1) |
| Canonical inputs | None — the composition, the still and the fonts are tracked files. |
| Method | The still covers the card; the darkening the pages set behind their words (a top band and a foot band); the identity's primary lockup (the Cyther Seal pixel-fitted at 34 px, left of the wordmark); *كلتاهما بدت مستوية.* in IBM Plex Sans Arabic 300, 58 px, line height 1.4, with *عرضٌ بالضوء* in IBM Plex Sans Arabic 300, 22 px, above it (the lockup stays left to right, as the identity draws it), `#ece7dc` with the front door's text-shadow. |
| Output | `backup/both-looked-flat-v1/assets/og/og-card-flat-ar.png` · 1200×630 · 274,961 bytes |
| SHA-256 | `9551876f70b1e19bb3bd527e2e656c97dd30aaf07b1be39a0c472e2cefce0b44` |
| Determinism | Rendered on Google Chrome 157.0.8103.50 ; another Chrome or machine may rasterize differently; the receipt binds these bytes, not the renderer. |
| Acceptance checks | 1200×630 PNG; the title and the wordmark whole inside the 1.91:1 frame; the lines and the rings visible beside the title. |
| Deployment | `deploy.sh` allowlist only; named by `ar/flat.html`. Not precached, not in the SRI fingerprint; no page requests it. |
| Supersedes | IMG-018, the same card with the Cyther Seal, retired to `backup/seal-v1/` on 2026-11-21 (below) |
| Owner sign-off | PENDING |

---
## OG-CARD-V3 — the film's card with the Seal, retired

| | |
|---|---|
| Retired | 2026-11-21: served as `assets/og/og-card.jpg` until IMG-023, the same card with the CytherAI logo, replaced it; the bytes moved to `backup/seal-v1/` at the paths they had, when the CytherAI mark replaced the Cyther Seal. The receipt below stands as written, its output paths moved with the bytes. |
|---|---|
| Asset ID | IMG-019 |
| Source | The film's card as IMG-008 composed it: `tools/og-card.html`, `film/final-landscape.jpg` and the statement, unchanged |
| Classification | **ILLUSTRATIVE** — a frame of the film, a conceptual visualization; every page that names it says so in `og:image:alt` |
| Command | `python3 tools/render-og-film.py` (headless Chrome renders `tools/og-card.html` at 1200×630, device scale 1, from a local server on 127.0.0.1; `sips` makes the JPEG, quality 88) |
| Canonical inputs | None — the composition, the frame and the fonts (`adii/fonts/`) are tracked files. |
| Output | `backup/seal-v1/assets/og/og-card.jpg` · 1200×630 · 186,426 bytes |
| SHA-256 | `965fa4cd87c656b4e6be802dbb7798328d6efef4c54b394255b73d60dd388440` |
| Determinism | Run twice on Google Chrome 156.0.8078.80 (macOS, Apple Silicon); byte-identical output both runs. Chrome's PNG on the way to it equals IMG-008's bytes. Another Chrome or machine may rasterize differently; the receipt binds these bytes, not the renderer. |
| Acceptance checks | 1200×630 JPEG under 300 KB (the audit of 2026-11-05: IMG-008 was 612 KB, and link previews are commonly reported to drop an image over about 300 KB; that limit is reported, not documented by the services); the statement's edges clean on the dark frame at 100%, by eye. |
| Deployment | `deploy.sh` allowlist only; named by the English pages that previewed IMG-008. Not precached, not in the SRI fingerprint; no page requests it. |
| Supersedes | IMG-008, the same card as a PNG, retired to `backup/og-card-v2/` on 2026-11-05 (below) |
| Owner sign-off | PENDING |

---
## OG-CARD-AR-V3 — the Arabic card with the Seal, retired

| | |
|---|---|
| Retired | 2026-11-21: served as `assets/og/og-card-ar.jpg` until IMG-024, the same card with the CytherAI logo, replaced it; the bytes moved to `backup/seal-v1/` at the paths they had, when the CytherAI mark replaced the Cyther Seal. The receipt below stands as written, its output paths moved with the bytes. |
|---|---|
| Asset ID | IMG-020 |
| Source | The Arabic card as IMG-010 composed it: `tools/og-card-ar.html`, unchanged |
| Classification | **ILLUSTRATIVE** — a frame of the film, a conceptual visualization; both Arabic pages say so in `og:image:alt` |
| Command | `python3 tools/render-og-film.py ar` (as IMG-019) |
| Canonical inputs | None — the composition, the frame and the fonts (`adii/fonts/`, `fonts/`) are tracked files. |
| Output | `backup/seal-v1/assets/og/og-card-ar.jpg` · 1200×630 · 181,170 bytes |
| SHA-256 | `ab72a67c060fde3460896e759162f80ea385d89bf79675b3a6401ef672b6d67d` |
| Determinism | Run twice on Google Chrome 156.0.8078.80 (macOS, Apple Silicon); byte-identical output both runs. Chrome's PNG on the way to it equals IMG-010's bytes. |
| Acceptance checks | As IMG-019; the Arabic joined and its marks unclipped. |
| Deployment | `deploy.sh` allowlist only; named by `ar/index.html` and `ar/contact.html`. Not precached, not in the SRI fingerprint; no page requests it. |
| Supersedes | IMG-010, the same card as a PNG, retired to `backup/og-card-v2/` on 2026-11-05 (below) |
| Owner sign-off | PENDING |

---
## OG-CARD-V2 — the film's card as a PNG, retired

| | |
|---|---|
| Retired | 2026-11-05: served as `assets/og/og-card.png` until the same card as a JPEG (IMG-019) replaced it, at 612 KB against 186 KB; the bytes moved to `backup/og-card-v2/`. The receipt below stands as written, its output path moved with the bytes. |
| Asset ID | IMG-008 |
| Source | The front door's film: its final frame, `film/final-landscape.jpg` (the last frame of `tools/render-film.py`'s landscape render), and the statement it ends on |
| Classification | **ILLUSTRATIVE** — a frame of the film, a conceptual visualization; every page that names it says so in `og:image:alt` |
| Command | `python3 tools/render-og-film.py` (headless Chrome renders `tools/og-card.html` at 1200×630, device scale 1, from a local server on 127.0.0.1) |
| Canonical inputs | None — the composition, the frame and the fonts (`adii/fonts/`) are tracked files. |
| Method | The frame covers the card (centred, 45 px cropped top and bottom); the darkening the front door sets behind its statement (a top band and a radial veil, lower left); the identity's primary lockup: the Cyther Seal pixel-fitted at 34 px (`tools/render-seal.py`) left of the wordmark (Public Sans 720/340); *Let AI change things. Keep control of what changes.* in Newsreader 300, 60 px, `#ece7dc` with the front door's text-shadow. Until 2026-10-13 the wordmark carried a warm ✳ instead of the seal (612,765 bytes, `ade67c693e77d62263acea0e230e9cd3b0c09d640ec74abfb11a38c43abc7d15`). |
| Output | `backup/og-card-v2/og-card.png` · 1200×630 · 612,212 bytes |
| SHA-256 | `7433e5b37b8a91b40ec86a5f3878b3dad7ce2214c323257a814432c7e8e18e6e` |
| Determinism | Run twice on Google Chrome 155.0.8059.40 (macOS, Apple Silicon); byte-identical output both runs. Another Chrome or machine may rasterize differently; the receipt binds these bytes, not the renderer. |
| Acceptance checks | 1200×630 PNG; the statement and the wordmark whole inside the 1.91:1 frame; the ring and the current visible right of the statement. A square centre crop keeps the ring and the current and cuts the statement's left edge. |
| Deployment | `deploy.sh` allowlist only, at the path the previous card had, so the six pages that name it (`index.html`, `contact.html`, `pages/brief.html`, `pages/{privacy,security,terms}.html`) keep their `og:image` URL. Not precached, not in the SRI fingerprint; no page requests it. |
| Supersedes | IMG-001, the derived orbit plate, retired whole to `backup/og-card-v1/` on 2026-10-13 (below) |
| Owner sign-off | PENDING |

---
## OG-CARD-AR-V2 — the Arabic card as a PNG, retired

| | |
|---|---|
| Retired | 2026-11-05: served as `assets/og/og-card-ar.png` until the same card as a JPEG (IMG-020) replaced it; the bytes moved to `backup/og-card-v2/`. The receipt below stands as written, its output path moved with the bytes. |
| Asset ID | IMG-010 |
| Source | The English card's composition (IMG-008) with the Arabic front door's statement (`ar/index.html`) |
| Classification | **ILLUSTRATIVE** — a frame of the film, a conceptual visualization; both Arabic pages say so in `og:image:alt` |
| Command | `python3 tools/render-og-film.py ar` (headless Chrome renders `tools/og-card-ar.html` at 1200×630, device scale 1, from a local server on 127.0.0.1) |
| Canonical inputs | None — the composition, the frame and the fonts (`adii/fonts/`, `fonts/`) are tracked files. |
| Method | IMG-008's frame, darkening and lockup (the lockup stays left to right, as the identity draws it); *دع الذكاء الاصطناعي يغيّر الأشياء. واحتفظ بزمام ما يتغيّر.* in IBM Plex Sans Arabic 300, 58 px, line height 1.4, right-aligned, kept over the frame's dark left side where it reads, `#ece7dc` with the front door's text-shadow. |
| Output | `backup/og-card-v2/og-card-ar.png` · 1200×630 · 606,626 bytes |
| SHA-256 | `b0c7765545a846d0a2bff8062e7eb615a160d419518a70e69635b4875fcfc3af` |
| Determinism | Run twice on Google Chrome 155.0.8059.40 (macOS, Apple Silicon); byte-identical output both runs. Another Chrome or machine may rasterize differently; the receipt binds these bytes, not the renderer. |
| Acceptance checks | 1200×630 PNG; the statement and the wordmark whole inside the 1.91:1 frame, the Arabic joined and its marks unclipped; the ring and the current visible right of the statement. |
| Deployment | `deploy.sh` allowlist only; named by `ar/index.html` and `ar/contact.html`. Not precached, not in the SRI fingerprint; no page requests it. |
| Supersedes | Nothing; added 2026-10-14 with the Arabic front door. |
| Owner sign-off | PENDING |

---
## FILM — the front door's film and its final composition

| | |
|---|---|
| Asset ID | IMG-011 |
| Archive | The previous homepage film and previews are preserved in `backup/front-door-film-v1/` for the Nightfall release. |
| Source | `tools/render-film.py` (Blender 5.1, Cycles on the Apple GPU), rendered offline once per orientation |
| Classification | **ILLUSTRATIVE** — a conceptual visualization; the page says so under the film (*A conceptual visualization. It measures no product.*) and claims no correspondence to a system event |
| Command | `TL=24 blender -b -P tools/render-film.py -- l anim <dir> 1920x1080 64` and `TL=14 … -- p anim <dir> 1080x1920 64`; the frames encoded as the CRF 23 master (`ffmpeg -framerate 24 -i <dir>/f%04d.png -c:v libx264 -preset slow -crf 23 -pix_fmt yuv420p -movflags +faststart`), its last frame kept as the poster; the delivered film re-encoded from the master: `ffmpeg -i <master> [-vf scale=1440:810:flags=lanczos] -c:v libx264 -preset veryslow -tune film -crf 29 -pix_fmt yuv420p -movflags +faststart -an` (docs/architecture.md, docs/deploy.md §5n) |
| Canonical inputs | None — the scene is the script. |
| Output | `backup/front-door-film-v1/film/film-landscape.mp4` · 1440×810, 12 s, H.264 High · 4,081,008 bytes; `backup/front-door-film-v1/film/film-portrait.mp4` · 810×1440, 12 s · 3,502,599 bytes; `backup/front-door-film-v1/film/final-landscape.jpg` · 1920×1080 · 273,896 bytes; `backup/front-door-film-v1/film/final-portrait.jpg` · 810×1440 · 155,883 bytes |
| SHA-256 | film-landscape.mp4 `fb5d1ce53e76e96846418b9f4be21b067be43bc89412ec3a281ba02494899972` · film-portrait.mp4 `cfddb2b23d1019ae487a08db4a2bb59323c99bc6ad4771748ddd620ef6bb9d37` · final-landscape.jpg `a070f7443f547eead2ec1ed8ebddc80c9b3bf561cb3587e7ebed0fc1750c8c7c` · final-portrait.jpg `2682827ce8a62f83e93c31fc39a339f0b192993415bba80354cf724dab3e78bf` |
| Determinism | **Not reproducible byte for byte.** Cycles sampled under a wall-clock limit (`TL`, seconds per frame), so another machine or load samples differently; the render frames were not kept. The CRF 23 masters are `git show e40fa72:film/film-<orientation>.mp4`, and the delivered films are reproducible from them by the command above, given the same x264. The receipt binds these bytes, not the renderer. |
| Acceptance checks | Every `moov` before its `mdat` (faststart); each poster is its film's last frame (PSNR of the poster, scaled to the film, against the film's decoded last frame: 39.1 dB landscape, 39.3 dB portrait; 2026-10-18). Reading ink over the film is the browser obligation CY-SEM-003, re-observed on every build. |
| Deployment | `deploy.sh` allowlist; `js/film.js` names the films by orientation; the posters are precached by `sw.js` (the still composition stands offline). `tools/test-site.py` holds every film the page names to `deploy.paths`, and back. |
| Commit | the film was published on 2026-10-12 and re-encoded lighter on 2026-10-13 (`git log -- film/film-landscape.mp4`) |
| Owner sign-off | PENDING |

---

## SYSTEMS — the three sequences

| | |
|---|---|
| Retired | ADII's sequence, 2026-10-20: the passage (PASSAGE, IMG-013) took its place on the front door; its bytes moved whole to `backup/adii-sequence-v1/` and its outputs below with them. AWC-OS's and CytherCAD's, later on 2026-10-20, when the passage extended through both systems and back to the film's world: their bytes and their generator moved whole to `backup/system-sequences-v1/`, and their outputs below with them. No sequence is served. |
| Asset ID | IMG-012 |
| Source | `tools/render-systems.py` (Blender 5.1, Cycles on the Apple GPU; now `backup/system-sequences-v1/render-systems.py`), one six-second sequence per system in the film's materials |
| Classification | **ILLUSTRATIVE** — each shows only what its system's shipped page states (the script's header); the front door gives each its source |
| Command | `TL=10 blender -b --factory-startup --python-exit-code 1 -P tools/render-systems.py -- <adii\|awcos\|cad> anim <dir> 1280x720 48` (AWC-OS and CytherCAD re-rendered so on 2026-10-19, Blender 5.1.2; ADII's is the 2026-10-12 render, without the two flags); the frames encoded with `ffmpeg -framerate 24 -i <dir>/f%04d.png -c:v libx264 -preset slow -crf 23 -pix_fmt yuv420p -movflags +faststart`, the last frame kept as the poster |
| Canonical inputs | None — the scenes are the script. |
| Output | `backup/adii-sequence-v1/sys-adii.mp4` · 1280×720, 6 s · 718,353 bytes; `backup/system-sequences-v1/sys-awcos.mp4` · 600,935 bytes; `backup/system-sequences-v1/sys-cad.mp4` · 721,469 bytes; `backup/adii-sequence-v1/sys-adii.jpg` · 1280×720 · 78,273 bytes; `backup/system-sequences-v1/sys-awcos.jpg` · 86,745 bytes; `backup/system-sequences-v1/sys-cad.jpg` · 78,928 bytes |
| SHA-256 | sys-adii.mp4 `7179b4fe9e9bdffaeb2765093a89b46cf6058e97191d7b0a1e29ed5dddc9a4a3` · sys-awcos.mp4 `b66120352ceb42d62148a481169db04516224957ee7e86f36214cc59d55258fe` · sys-cad.mp4 `3e8d19d1d369bcbaa6ff20743ccb507a677467f459bb2b954b92022d7888d39a` · sys-adii.jpg `edabf54454f253a10df668303441cb2727f0a8810ee716714063bd1b1fcf1ff9` · sys-awcos.jpg `aedfee9f0b4ecb0d89a88d00b7e2a32a072936d05b3f9a22539560881fde8030` · sys-cad.jpg `11a4bc1885aa67a5ff63a3325aa4076d935d2426ca126da46e79143a2478b283` |
| Determinism | **Not reproducible byte for byte**, as IMG-011: Cycles under a wall-clock limit, frames not kept. The receipt binds these bytes. |
| Acceptance checks | Faststart; each poster is its sequence's last frame (PSNR 43.9 dB ADII, 2026-10-18; 44.0 dB AWC-OS, 43.0 dB CytherCAD, 2026-10-19). No moving slab or token meets another: their boxes, checked 96 times a second, never intersect (2026-10-19); the published motion failed it. The defects that check found, recorded 2026-10-18 and fixed in the script and re-rendered on 2026-10-19: in AWC-OS's, the pale alternative shared the refused slab's lane and passed through it (3.90–4.17 s), and the refused slab now rises out of its lane and steps back from it; in CytherCAD's, two refused tokens shared a row (≈ 82 % overlap, so the poster showed two of three), later tokens passed through resting refused ones, and consecutive passing tokens clipped at the ring; the refused now stop on rows of their own, 0.56 apart, stepped back out of the stream, and a passing token leaves the ring as it reaches it. Over the motion they share, the re-renders read 47 dB against the 2026-10-12 renders. Those renders: `git show baba8d0:film/sys-awcos.mp4` (and `.jpg`, and `sys-cad`): AWC-OS 594,267 bytes `a9c6526d…`, its poster `66a85294…`; CytherCAD 715,829 bytes `f327e24a…`, its poster `eca8e93d…`. |
| Deployment | Until 2026-10-20: `deploy.sh` allowlist; each `<video class="seq">` named its poster and `data-src`; warmed one at a time once the passage was whole (`js/film.js`; before that day, once the film was still). |
| Commit | published on 2026-10-12 (`git log -- film/sys-adii.mp4`) |
| Owner sign-off | PENDING |

---
## PASSAGE — the film's final composition through the three systems and back

| | |
|---|---|
| Asset ID | IMG-013 |
| Source | `tools/render-passage.py` (Blender 5.1.2, Cycles on the Apple GPU), rendered from the film's own scene (`tools/render-film.py -- <l\|p> blend`), so its first frame is the film's last |
| Classification | **ILLUSTRATIVE** — labelled on the page (*01 · ADII · A conceptual illustration*, *02 · AWC-OS · …*, *03 · CytherCAD · …*), each system followed by its route to its evidence (*See what this is based on →*, `adii/#run`; *See the demonstration →*, `awc-os/`; *Read the validation record →*, `pages/brief.html`); scrubbed by the scroll, never played |
| Premise ledger | What it shows, against what each system's shipped page states. ADII (`adii/`): a row of daily values, the last about half the others — the run's chart, *nearly flat, then a sharp drop on Aug 18*, *↓51% against the 14 days before*; a correction proposed from outside the row that waits — *The AI that proposes a fix can't approve it*; two separate checks before it crosses — *Two programs outside the model decide whether the change is allowed and whether it holds*, the sign-off's *Authorizer … Allowed* and *Validator … Accepted* before the answer *Fix it*; the authorizer's light on the one slot — *within what ADII may change here*; the validator's scan along the whole row — *It rebuilt the data from a frozen copy with the change applied*; the corrected value level with the rest — *the rebuild stays level*. The wrong value stepping back behind the correction is the illustration of a replacement and claims nothing about ADII's storage. AWC-OS (`awc-os/`): a rule that does not move and a proposal refused at it, its alternative passing — the engine's verdicts *EXECUTED · REFUSED · BLOCKED*, the refusal with its alternative (*REFUSED. Halal alternative: …*), and *No rule was relaxed*; the opening, the jaws and the programs' shapes are the illustration and claim nothing about AWC-OS's rules or interface. CytherCAD (`pages/brief.html`): a shape built into a part operation by operation (base, step, bore) and its dimensions drawn after it is built — *Constrained decoding enforces geometric validity at generation time*, *Kernel-backed verification confirms dimensional accuracy post-generation*; the part is illustrative, not one of the benchmark's. The scene continues from AWC-OS's, but the page introduces CytherCAD as the shape comes to rest, before it takes any form: the systems share a principle, and the passage claims no product connection between them (the owner, 2026-10-20). The line is the film's ring seen edge on, and the refused slab is the film's, never moved: in the return it still stops short of the ring. |
| Command | `blender -b --factory-startup --python-exit-code 1 -P tools/render-film.py -- l blend <dir> 1920x1080 64` (portrait `p … 1080x1920 64`), then `TL=24 blender -b --factory-startup <dir>/film-l.blend --python-exit-code 1 -P tools/render-passage.py -- l anim <dir> 1920x1080 64` (portrait `TL=14 … film-p.blend … -- p anim <dir> 1080x1920 64`): ADII's twelve seconds (f0288–f0575) rendered first, the rest (f0576–f0887) with `FROM=12`, by a script that changes nothing before 12.0 s (the scene's state compared at twelve frames from f0288 to f0575: no difference); the 600 frames encoded `ffmpeg -framerate 24 -start_number 288 -i <dir>/f%04d.png -vf scale=1440:810:flags=lanczos -c:v libx264 -preset veryslow -tune film -crf 29 -g 6 -keyint_min 6 -sc_threshold 0 -pix_fmt yuv420p -movflags +faststart -an` (portrait `scale=810:1440`); each still its frame, `-vf scale=… -q:v 3`: ADII's at 8.0 s (f0480), AWC-OS's at 15.42 s (f0658), CytherCAD's at 20.58 s (f0782), the return's the last (f0887) |
| Canonical inputs | None — the scene is the film's script and this one. |
| Output | `backup/passage-v1/film/passage-landscape.mp4` · 1440×810, 25 s, H.264 High, a keyframe every 6 frames · 1,698,659 bytes; `backup/passage-v1/film/passage-portrait.mp4` · 810×1440, 25 s · 1,569,783 bytes; `backup/passage-v1/film/passage-adii-landscape.jpg` · 1440×810 · 39,775 bytes; `backup/passage-v1/film/passage-adii-portrait.jpg` · 810×1440 · 40,259 bytes; `backup/passage-v1/film/passage-awcos-landscape.jpg` · 21,528 bytes; `backup/passage-v1/film/passage-awcos-portrait.jpg` · 21,854 bytes; `backup/passage-v1/film/passage-cad-landscape.jpg` · 26,616 bytes; `backup/passage-v1/film/passage-cad-portrait.jpg` · 26,472 bytes; `backup/passage-v1/film/passage-close-landscape.jpg` · 120,480 bytes; `backup/passage-v1/film/passage-close-portrait.jpg` · 101,586 bytes |
| SHA-256 | passage-landscape.mp4 `b9b0bdf36474b801766c5d3443c2f8f818f418250d296ad666fbf046f06957e1` · passage-portrait.mp4 `1483e1e6885a9b6de842ec8c54c58ce6d5959ba0f20e6e047ac96a2b412e607e` · passage-adii-landscape.jpg `550b922802b7c086ef439305b7603ac6e52ab14114da86654f4dc573d14209c2` · passage-adii-portrait.jpg `4f6cfec1bf260844696555fa92adf63a23e0ac6db08592732310969da9329a39` · passage-awcos-landscape.jpg `94aba65f6d088c659903b08a77963606d1d17ccdea0582171eec6f9851aa13a5` · passage-awcos-portrait.jpg `1c652a39dd6278d10eccaa7df7151372b789bdd1beda7bd97a4aa20b2f00f6cb` · passage-cad-landscape.jpg `9d58762194a45491035be7e5e101e73f481060f22043a560336b5c8db5090909` · passage-cad-portrait.jpg `a7b569a0942e8601ea5171d80dbc6a082d99c45ff06a4feb6204a65deceb7952` · passage-close-landscape.jpg `b87324accab684d278b1b806a6e8b5b8807cf71d81d98990581d96f08f644d4d` · passage-close-portrait.jpg `0bf5b91591e6c9e9db4c4b47ab5d6dac0ffac3616e4a86bfc5794898142d8e7a` |
| Determinism | **Not reproducible byte for byte**, as IMG-011: Cycles under a wall-clock limit (`TL`), frames not kept. The receipt binds these bytes. The ADII stills are reproduced byte for byte from their frame by the command above. |
| Acceptance checks | Every `moov` before its `mdat` (faststart); 100 keyframes in 600 frames (25.0 s, H.264 High). Its first frame is the film's last, unchanged: the delivered first frame is pixel-identical to the twelve-second encode's (PSNR ∞), which this receipt measured on 2026-10-20 (the render against the film's final-frame posters 48.2 dB landscape, 35.7 dB portrait at the poster's size; delivered against the film's decoded last frame 37.0 dB and 35.5 dB). The two renders meet without a seam: f0575, the first render's last, against f0576, the second's first, reads 46.9 dB landscape and 48.8 dB portrait, as close as two neighbouring frames of one render (f0574 against f0575: 47.3 and 49.8 dB); nothing before 12.0 s changed in the scene (its evaluated state compared at twelve frames from f0288 to f0575, both orientations), and the landscape scene is the same under the script both orientations finished with (eight frames from f0576 to f0887; the one edit made while the landscape rendered lifted the portrait's AWC-OS frame). The line holds its place: in the decoded landscape frames its brightest column is x = 683 of 1440 at 2.58, 4.17, 5.83, 11.96, 13.0, 14.0, 15.42, 16.5, 17.5, 19.0, 20.58 and 21.0 s, through ADII, AWC-OS and CytherCAD (the ring's centre as Blender projects it from the film's last frame); in portrait its row is y = 749 of 1440 through ADII, rises to 504 for AWC-OS (so the refused program waits above the words) and is 749 again from 19.0 s. Above the opening the line runs out of the frame (the ring's top projects above it), so the boundary never reads as a post with an end. No solid piece passes through another in any of the 600 frames: an oriented-box test of every moving piece against every other and against every piece of the halves (their offsets read from the scene), the film's rings tested as rings, the ring's tube against every solid, and the camera's clearance from every solid and the ring, 1.38 landscape and 1.01 portrait at the closest (2026-10-20); it found the refused program in a fin's sweep as the structure closed, fixed before the render. The stills are the frames at 8.0 s, 15.42 s, 20.58 s and the last; ADII's are reproduced byte for byte from their frame. Reading ink over the passage's words is CY-SEM-003, re-observed on every build. |
| Deployment | `deploy.sh` allowlist; `js/film.js` names the passage by orientation and its stills in `STILLS`, each with the second it stands until; the stills are precached by `sw.js` (the passage's moments stand offline); the passages go to the network uncached, as all media. `tools/test-site.py` holds every file the page names to `deploy.paths`, and back. |
| History | 2026-10-20, build `86CD52B68E33C36A`: the first twelve seconds alone, ADII's (`film/passage-landscape.mp4` 1,045,732 bytes `56f71044…`, `film/passage-portrait.mp4` 952,673 bytes `a8950df6…`; their stills, the ADII stills above, were `film/passage-<orientation>.jpg`); `git show b9af466:film/passage-landscape.mp4`. Extended the same day through AWC-OS and CytherCAD and back to the film's world at the owner's decision; the first twelve seconds' frames are those renders' own. |
| Supersedes | ADII's sequence (IMG-012's `sys-adii`), retired whole to `backup/adii-sequence-v1/`; AWC-OS's and CytherCAD's (IMG-012's `sys-awcos`, `sys-cad`), retired whole with their generator to `backup/system-sequences-v1/` |
| Retired | 2026-11-25: whole to `backup/passage-v1/`, its bytes, its scripts and its probe at the paths they had; the film it opened from had given way to Nightfall on 2026-11-23, and the page dissolved from the one into the other (`docs/deploy.md` §5at). |
| Owner sign-off | PENDING |
---
## FLAT — Both looked flat: the sequence, its stills and the instrument's plates, retired

| | |
|---|---|
| Retired | 2026-12-03: Both looked flat retired at the owner's direction (*it was made with an earlier identity*); the sequence, its stills and plates moved to `backup/both-looked-flat-v1/` at the paths they had. The receipt below stands as written, its output paths moved with the bytes. |
| Asset ID | IMG-016 |
| Source | `tools/render-flat.py` (Blender 5.1.2, Cycles on the Apple GPU): the scene is the script, nothing imported |
| Classification | **ILLUSTRATIVE** — a rendering, and the page says so beside it (*A rendering. Every fringe in it is computed, not drawn.*); its fringes are computed from published optical constants (the stack glass, 15 nm silver, air gap, steel, by characteristic matrices, for the sodium D lines), while the blocks, the dome and the wedges are the scene's, which the page's notes state |
| Command | `blender -b --factory-startup --python-exit-code 1 -P tools/render-flat.py -- l <dir> 40 12 1-384` and `-- p <dir> 40 12 1-384` (the portrait composed on its own: one block beyond the other); `-- plates <dir> 64` for the instrument's five plates and `plate.json`; then `python3 tools/encode-flat.py <l-dir> <p-dir> 12 <plates-dir>` (H.264, CRF 23, a keyframe each second, faststart; each still the frame at its second in `js/flat.js`; the plates as JPEG at q 2) |
| Canonical inputs | None from the repository — the scene is the script. The optical constants are cited in it: fused silica (Malitson 1965), iron (Johnson and Christy 1974), silver (Johnson and Christy 1972), from the refractiveindex.info database (CC0). |
| Outputs | `backup/both-looked-flat-v1/flat/media/flat-landscape.mp4` · 1440×810 · 3,220,863 bytes · `backup/both-looked-flat-v1/flat/media/flat-portrait.mp4` · 810×1440 · 3,359,645 bytes · `backup/both-looked-flat-v1/flat/media/still-open-landscape.jpg` · 1440×810 · 30,662 bytes · `backup/both-looked-flat-v1/flat/media/still-open-portrait.jpg` · 810×1440 · 27,701 bytes · `backup/both-looked-flat-v1/flat/media/still-lines-landscape.jpg` · 1440×810 · 78,288 bytes · `backup/both-looked-flat-v1/flat/media/still-lines-portrait.jpg` · 810×1440 · 76,895 bytes · `backup/both-looked-flat-v1/flat/media/still-rings-landscape.jpg` · 1440×810 · 78,963 bytes · `backup/both-looked-flat-v1/flat/media/still-rings-portrait.jpg` · 810×1440 · 76,984 bytes · `backup/both-looked-flat-v1/flat/media/still-both-landscape.jpg` · 1440×810 · 69,678 bytes · `backup/both-looked-flat-v1/flat/media/still-both-portrait.jpg` · 810×1440 · 64,995 bytes · `backup/both-looked-flat-v1/flat/media/plate-000.jpg` · 1440×810 · 69,296 bytes · `backup/both-looked-flat-v1/flat/media/plate-025.jpg` · 1440×810 · 92,280 bytes · `backup/both-looked-flat-v1/flat/media/plate-050.jpg` · 1440×810 · 92,886 bytes · `backup/both-looked-flat-v1/flat/media/plate-075.jpg` · 1440×810 · 93,077 bytes · `backup/both-looked-flat-v1/flat/media/plate-100.jpg` · 1440×810 · 93,638 bytes; `backup/both-looked-flat-v1/flat/media/plate.json` (the plates' camera and planes) |
| SHA-256 | flat-landscape.mp4 `ce39d38394a20a32ad06164bf4e77e06e73ac866828e9cf990ac2b9293e7f1dd` · flat-portrait.mp4 `44d508abcd2b1cea1bd4b06faf94da32d6d1a70fe061d6fbc2ce3d6ddbd18065` · still-open-landscape.jpg `251f7f31134e274047f0feae64331df405123d026bb625f55534b77f3641bcdf` · still-open-portrait.jpg `f0ef8b26d5b0ecf4090791edc13b5c86043eceed24f1742a304a2682b57dc682` · still-lines-landscape.jpg `c6136b7c20a384db3c5f232fd67cad87cebb71855c936830fa45b4b494f82a27` · still-lines-portrait.jpg `e82e539f3ace5a3e8996d59a264a1762961f594aa6d0431571143aeec3a0816a` · still-rings-landscape.jpg `c5d9bb5dba25b0c1051f22d39755f479ccd965b140195697af0ee58e84ef502f` · still-rings-portrait.jpg `1fe3fece42e2cd8618cb2610d64b673148d83dd8c4178443dcd8b8fb9c04c3fd` · still-both-landscape.jpg `8241d98aa6a283e70f00b764e76befc7822bedd20f6566ef2007c6407f365a5a` · still-both-portrait.jpg `e7bfc2ce291489125948dc47828f57a3daa98f6a8b6b337fc35ac2f96c8d5989` · plate-000.jpg `813b6d588a83537017e991d6bc54b0d47d81fba063bd5c2132356514bb0578f9` · plate-025.jpg `84221a33bce19863cdd2c1f7f33d600f8f2a1a47ec2796f4dfdd450bce59511c` · plate-050.jpg `aa01a3702669266e69553646bc0de065e4e055c850c095f40408fa6fb6a9e260` · plate-075.jpg `ce0a828318f3285968bd794bf54ed78c9d85bab329d1a4c56343b213a158da37` · plate-100.jpg `e2a20d3448baedf185bc6ca6f415a41e5b59aad40cca7ed875861f4050f14278` |
| Determinism | **Not reproducible byte for byte**: Cycles sampling and its denoiser on one machine; the receipt binds these bytes, not the renderer. The physics is: `tools/test-site.py` holds the page's constants to the renderer's and runs the page's own reflectance against the renderer's under jsc (1e-9). |
| Acceptance checks | Faststart; 384 frames an orientation at 12 a second (32 s); each still the frame its second names. The fringes stop at the flat's footprint (the bare steel beyond it is the steel's own reflectance); the silver film is a semi-mirror until a flat is within 0.2 mm of its block (R 0.575, T 0.395, from the same matrices). The stack's phase average (0.6918) equals the semi-mirror over bare steel (0.6917), so nothing jumps where the stack takes over. Under the flat at rest the second block shows about four rings, as its dome predicts: 1.06 µm of rise inside the flat, 2 × 1.06 / 0.589 = 3.6 fringes from centre to edge. Browser: `tools/probe-flat.py` (the frame each scroll names, reading ink). |
| Deployment | `deploy.sh` allowlist; named by `js/flat.js` (the sequence by orientation, each still) and by `flat/media/plate.json` (each plate); `tools/test-site.py` holds the named set to the shipped set, and back. Not precached; media go to the network. |
| Commit | candidate on the branch `both-looked-flat` (2026-10-25), not yet admitted |
| Owner sign-off | PENDING |

---
## OG-CARD-FLAT-V1 — Both looked flat's card with the Seal, retired

| | |
|---|---|
| Retired | 2026-11-21: served as `assets/og/og-card-flat.png` until IMG-025, the same card with the CytherAI logo, replaced it; the bytes moved to `backup/seal-v1/` at the paths they had, when the CytherAI mark replaced the Cyther Seal. The receipt below stands as written, its output paths moved with the bytes. |
|---|---|
| Asset ID | IMG-017 |
| Source | The sequence's last still (`flat/media/still-both-landscape.jpg`, IMG-016): both blocks under their flats, straight fringes on the first, rings on the second |
| Classification | **ILLUSTRATIVE** — a frame of the rendering; the page that names it says what it shows in `og:image:alt` |
| Command | `python3 tools/render-og-film.py flat` (headless Chrome renders `tools/og-card-flat.html` at 1200×630, device scale 1, from a local server on 127.0.0.1) |
| Canonical inputs | None — the composition, the still and the fonts are tracked files. |
| Method | The still covers the card; the darkening the pages set behind their words (a top band and a foot band); the identity's primary lockup (the Cyther Seal pixel-fitted at 34 px, left of the wordmark); *Both looked flat.* in Newsreader 300, 60 px, with *A demonstration in light* in Plex Mono above it, `#ece7dc` with the front door's text-shadow. |
| Output | `backup/seal-v1/assets/og/og-card-flat.png` · 1200×630 · 276,299 bytes |
| SHA-256 | `de9e5d2e8d6a6814607bce7cc27a5f9d45ea70a64791c4f6215837fed06b4f5f` |
| Determinism | Rendered on Google Chrome 156.0.8078.48 ; another Chrome or machine may rasterize differently; the receipt binds these bytes, not the renderer. |
| Acceptance checks | 1200×630 PNG; the title and the wordmark whole inside the 1.91:1 frame; the lines and the rings visible beside the title. |
| Deployment | `deploy.sh` allowlist only; named by `flat/index.html`. Not precached, not in the SRI fingerprint; no page requests it. |
| Supersedes | Nothing; added 2026-10-25 with Both looked flat. |
| Owner sign-off | PENDING |

---

## OG-CARD-FLAT-AR-V1 — Both looked flat's Arabic card with the Seal, retired

| | |
|---|---|
| Retired | 2026-11-21: served as `assets/og/og-card-flat-ar.png` until IMG-026, the same card with the CytherAI logo, replaced it; the bytes moved to `backup/seal-v1/` at the paths they had, when the CytherAI mark replaced the Cyther Seal. The receipt below stands as written, its output paths moved with the bytes. |
|---|---|
| Asset ID | IMG-018 |
| Source | The sequence's last still (`flat/media/still-both-landscape.jpg`, IMG-016): both blocks under their flats, straight fringes on the first, rings on the second |
| Classification | **ILLUSTRATIVE** — a frame of the rendering; the page that names it says what it shows in `og:image:alt` |
| Command | `python3 tools/render-og-film.py flat-ar` (headless Chrome renders `tools/og-card-flat-ar.html` at 1200×630, device scale 1, from a local server on 127.0.0.1) |
| Canonical inputs | None — the composition, the still and the fonts are tracked files. |
| Method | The still covers the card; the darkening the pages set behind their words (a top band and a foot band); the identity's primary lockup (the Cyther Seal pixel-fitted at 34 px, left of the wordmark); *كلتاهما بدت مستوية.* in IBM Plex Sans Arabic 300, 58 px, line height 1.4, with *عرضٌ بالضوء* in IBM Plex Sans Arabic 300, 22 px, above it (the lockup stays left to right, as the identity draws it), `#ece7dc` with the front door's text-shadow. |
| Output | `backup/seal-v1/assets/og/og-card-flat-ar.png` · 1200×630 · 276,671 bytes |
| SHA-256 | `6123073cfdd74aaf146fcba55b3589b4d36e7a6ef2ab43ab5329dc8b9a0a3a34` |
| Determinism | Rendered on Google Chrome 156.0.8078.48 ; another Chrome or machine may rasterize differently; the receipt binds these bytes, not the renderer. |
| Acceptance checks | 1200×630 PNG; the title and the wordmark whole inside the 1.91:1 frame; the lines and the rings visible beside the title. |
| Deployment | `deploy.sh` allowlist only; named by `ar/flat.html`. Not precached, not in the SRI fingerprint; no page requests it. |
| Supersedes | Nothing; added 2026-10-25 with Both looked flat. |
| Owner sign-off | PENDING |

---
## ADII-POSTER — the recorded run's last frame

| | |
|---|---|
| Asset ID | IMG-014 |
| Source | `adii/replay.mp4`, ADII's recorded run: a screen recording of its interface, 68 seconds, without sound, served with `adii/` since its first reviewed publication (`1fca6ae`, 2026-10-04) |
| Classification | **COMPUTED** — a frame taken from the fixed input above, the recording's last; every page that shows or names it states its status beside it (a research project; one recorded run) |
| Command | Not recorded when it was first published; it is the recording's last frame, the answer *Fix it* and the sign-off of the investigator, the authorizer and the validator |
| Canonical inputs | None — the recording is a tracked file. |
| Output | `adii/poster.jpg` · 1920×1080 · 101,602 bytes |
| SHA-256 | `128222d879b66d1f8a5ba23f50ebb41b48ae1e34073eba18d073d087f44b205e` |
| Determinism | **Not reproducible byte for byte**: its extraction command was not kept. Against the recording's decoded last frame it reads 47.6 dB (2026-10-21); the receipt binds these bytes. |
| Acceptance checks | 1920×1080 JPEG; the recording's last frame (above). |
| Deployment | `deploy.sh` allowlist, in ADII's reviewed publication set (`tools/test-site.py`); the recording's poster on `adii/` and on its Arabic introduction (`ar/adii.html`), and both pages' link preview (`og:image`), receipted from 2026-10-21 when a page outside `adii/` first named it. |
| Owner sign-off | PENDING |

---
## AWC-OS-POSTERS — a frame of each AWC-OS film, the engine's trace marked EXECUTED

| | |
|---|---|
| Asset ID | IMG-015 |
| Source | `awc-os/media/AWC_OS_film_en.mp4` and `awc-os/media/AWC_OS_film_ar.mp4`, AWC-OS's films (85 s, music, no speech), with their closing production line masked since 2026-10-19 (`backup/awc-os-v1/`) |
| Classification | **COMPUTED** — one frame of each fixed input above, at 52.0 s: the engine's trace of the zakat computation, marked EXECUTED (in Arabic, نُفِّذ), above the phone that asked for it. Chosen over the refusal at 34 s, whose card names the halal alternative's Alinma product: a poster and a link preview would put that name first, and the Alinma plan is cancelled (2026-10-19). Every page that shows or names it states its status beside it (a hackathon demonstration; no deployment is claimed) |
| Command | `ffmpeg -ss 52 -i awc-os/media/AWC_OS_film_<en\|ar>.mp4 -frames:v 1 -q:v 3 awc-os/media/poster-<en\|ar>.jpg` (ffmpeg 9.0.2) |
| Canonical inputs | None — the films are tracked files. |
| Output | `awc-os/media/poster-en.jpg` · 1280×720 · 50,354 bytes; `awc-os/media/poster-ar.jpg` · 1280×720 · 49,046 bytes |
| SHA-256 | poster-en.jpg `daeef2c7e70648b960e65c6b4143515e80be60dd5e8ab3b909a1f69f63c04b95` · poster-ar.jpg `8adc59c94029ebb8b59b72045847c9e7e6f874c4e39f61f1c75d0a3bb68288f0` |
| Determinism | Reproduced byte for byte by the command above (2026-10-21, ffmpeg 9.0.2). |
| Acceptance checks | 1280×720 JPEG, the films' own size; each its film's frame at 52.0 s (above). |
| Deployment | `deploy.sh` allowlist, in AWC-OS's reviewed publication set (`tools/test-site.py`); each film's poster in its room (`awc-os/` English, `ar/awc-os.html` Arabic), and that room's link preview (`og:image`), from 2026-10-21. |
| Owner sign-off | PENDING |

---
## OG-CARD-V1 — the derived link-preview plate, retired

| | |
|---|---|
| Retired | 2026-10-13: served as `assets/og/og-card.png` from `4f09d81` until the film's card (IMG-008) replaced it; the bytes and their generator moved whole to `backup/og-card-v1/`. The receipt below stands as written, its output path moved with the bytes. |
| Asset ID | IMG-001 |
| Source study | `docs/audit/generation-studies/img/IMG-001-og-composition-study.png` (visual-work, round 1, approved composition) — framing reference only; no study pixel ships |
| Classification | **DERIVED** |
| Command | `python3 tools/render-og.py` (renderer rev 1; now `backup/og-card-v1/render-og.py`, kept as the record of the method: it imports `pngout` and `canon` from its own directory, which the snapshot does not carry) |
| Canonical inputs | `CytherManifest.CANON = [-1.7515999999999998, 1.85944, -0.98268, -0.6072]` and admission nonce 0, read from `js/manifest.js` (sha256 `84b0fee171f2029f7494dc4916bf4cb520d2f139da4074f1ba04dd4ac3d878f9`) by executing it under jsc — never hand-copied. State checksum `75D1:89D1`. |
| Method | dsin/dcos orbit recurrence (engine-invariant; Python port verified bit-identical to jsc), plate-0 grammar of `js/substrate.js` verbatim: angular-lobe anchor inks with rot 0.12, log tonemap with gamma 1.5, dark core on light paper, alpha over `#ECF0F4`. 2400×1260 source, 12,000,000 iterations, then exact 2×2 box-mean downsample. The 2× source is never written to disk. |
| Output | `backup/og-card-v1/og-card.png` · 1200×630 · 355,054 bytes |
| SHA-256 | `bd59c137b1c5eb29bacf9347b149f73a703079c2b61d96233b6c418953ab1d9d` |
| Determinism | Run twice; byte-identical output both runs. |
| Acceptance checks | Left-45% lane and bottom-12% band: every 24px block mean L ≥ 229 (`#E0E6EF` floor) — measured pure paper, min block L 239.4. Core = the lobe-convergence point (the orbit origin, where the four angular ink anchors meet): (0.671 W, 0.505 H), 48px box mean L 170.8 against paper 239.4. Palette: warm 0.00%, off-cold-hue 0.00%, accent (saturated cold hue) 4.58% ≤ 8%. Crops 1.91:1, centered 1:1, centered 4:5: convergence core inside each with ≥ 40px margin; quiet fraction ≥ 30%. |
| Recorded diagnostics | The aggregate deep-ink centroid sits at (938, 271) and the darkest 48px sliver at (990, 210) — the orbit's upper-right rim caustic. The composition core is the convergence point, which is a derived quantity of the plate grammar; the mass asymmetry is the real object's geometry and matches the approved round-1 framing study. |
| Deployment | `deploy.sh` allowlist only. Not in `sw.js` ASSETS: the card is fetched by link scrapers, never by any page — precaching 355 KB for a resource the browser never requests has no offline value. Not in the SRI fingerprint: `generate-integrity.sh` covers the nine JS/CSS resources; images cannot move the build hash. The homepage runtime makes no request for this file. |
| Commit | `4f09d81` |
| Owner sign-off | PENDING |

---
## ICON-SEAL — the Cyther Seal, retired

| | |
|---|---|
| Retired | 2026-11-21: served as `favicon.ico`, `icon.svg` and `assets/icons/icon-{180,192,512,512-maskable}.png` until IMG-021 replaced them, and `tools/render-seal.py` with them; the bytes moved to `backup/seal-v1/` at the paths they had, when the CytherAI mark replaced the Cyther Seal. The receipt below stands as written, its output paths moved with the bytes. |
|---|---|
| Asset ID | IMG-009 |
| Source | The Cyther Seal identity (`cyther-seal-identity.html`, a draft the owner adopted on 2026-10-13: "for the seal chose what ever version that is more aligned with the whole website then apply it"): the principal mark, the solid seal |
| Classification | **COMPUTED** |
| Command | `python3 tools/render-seal.py` |
| Fixed input | The word `CytherAI`: SHA-256 `9db0cc58ca67af9c2f718a3fe85403455c16cda52e4f49f73f2a3d7eba07befe`, read two bits at a time; a constrained walk on a 6×6 grid: 77 proposals, 29 admitted, 48 refused; the published path `00 01 11 21 20 30 40 50 51 52 53 54 44 43 33 32 22 12 02 03 04 05 15 25 35 34 24 14 13 23`, which the script refuses to run without. |
| Method | `icon.svg`: the identity's pixel-fitted seal on a 32-unit grid (u = 2, crispEdges), so it is sharp at 16 and 32 px. The PNGs: the seal full-bleed in ink `#ECE7DC` with its path in ground `#07070A`, a square-capped, mitred polyline on whole pixels at the vector seal's proportions (180: stroke 10, spacing 22; 192: 11, 24; 512: 28, 64); the maskable 512 keeps its path inside the central 80% circle (stroke 23, spacing 53). No warm: the identity keeps warm for the end cell of the open line only. |
| Outputs | `backup/seal-v1/favicon.ico` (the fitted seal at 16 and 32 px, uncompressed DIBs; added 2026-11-05: browsers and crawlers ask for that path whatever a page names) · `backup/seal-v1/icon.svg` · `backup/seal-v1/assets/icons/icon-180.png` (apple-touch) · `icon-192.png`, `icon-512.png` (web manifest, `any`), `icon-512-maskable.png` (web manifest, `maskable`) |
| SHA-256 | ico `9d0f3cd1a4991d3cd350d9e3ac1ca9d6ec68a92d92c103c87ab9f8a4d05056ba` · svg `0e293384f3f81f6a68ea8deb2d1a51ea2b03dee30f2b9385bf777343f394a2f2` · 180 `3525ea646b48ba55ef4fa8ae86c0ef588150def4a39b529590cbb636eb786b07` · 192 `5b35146f6a916a44285c8f1068c2e8fe5c1c5b16474d76ab4736ab5e7f630469` · 512 `f23ff1cb401544e819a354aec0c15acb43ff41af1697adf990f2ded44ca686c1` · maskable `988f49c2a82743262a2e9021a9cfd19137fa2f39d028387c10f01bae397b8352` |
| Determinism | Run twice; all six outputs byte-identical (no anti-aliased pixel, fixed zlib through `tools/pngout.py`). |
| Acceptance checks | The computed path equals the published one (the script exits otherwise); 512 maskable: half-diagonal of the path 203.6 px ≤ 204.8 px (40% of the side); every seal inline on a page equals the computed one (`tools/test-site.py`). |
| Deployment | `deploy.sh` allowlist (`icon-512-maskable.png` added). `sw.js` ASSETS keeps `icon.svg`, the favicon every page links; the rasters are fetched by the OS at install or pin time. |
| Supersedes | IMG-002, the derived orbit filament, retired whole to `backup/icon-v1/` on 2026-10-13 (below) |
| Owner sign-off | The adoption above |

---
## ICON-V1 — the derived mark, retired

| | |
|---|---|
| Retired | 2026-10-13: served as `icon.svg` and `assets/icons/icon-{180,192,512}.png` from `6dbc9a1` until the Cyther Seal (IMG-009) replaced them; the bytes and `derive-icon.py` moved whole to `backup/icon-v1/`. The receipt below stands as written, its output paths moved with the bytes. |
|---|---|
| Asset ID | IMG-002 |
| Source study | `docs/audit/generation-studies/img/IMG-002-icon-study-rev2.png` (visual-work, round 2, accepted as SVG derivation reference) — geometric reference only; no study pixel ships |
| Classification | **DERIVED** |
| Command | `python3 tools/derive-icon.py` (rev 1; now `backup/icon-v1/derive-icon.py`, kept as the record of the method: it imports `pngout` and `canon` from its own directory, which the snapshot does not carry) |
| Canonical inputs | `CytherManifest.CANON` and admission nonce 0 via jsc from `js/manifest.js`; state checksum `75D1:89D1` |
| Method | The silhouette is the **densest filament of the canonical mark**: dsin-orbit density field at 384-grid (4,000,000 iterations), cells above the 95th percentile of occupied density, largest connected component — the orbit's right rim caustic, a sweeping band with a dense knot. Regularized by Euclidean-disk morphology (close 3 / dilate 16 / open 18; the opening radius constructs the minimum stroke width), hole-filled, traced (Moore), simplified (Douglas–Peucker 2.0), smoothed (Chaikin ×2, DP 0.6), placed into the central 76% of a 512 viewBox. Rasters are scanline even-odd fills of the same polygon, 4×4 supersampled, ink on opaque paper. |
| Outputs | `backup/icon-v1/icon.svg` (replaced the retired warm-gold lambda — closed ADV-001) · `backup/icon-v1/assets/icons/icon-180.png` (apple-touch) · `icon-192.png`, `icon-512.png` (web-manifest, `any` + `maskable`) |
| SHA-256 | svg `884d04d844768cc653ac8315d141966dddee54127053eab705189b019bf2552b` · 180 `7351a474f52eba33eb04d26a96b2136f897bf096e1cb6fc32506e722f85615b0` · 192 `daa09fb19742c55ffd79fe177fdd1d27082b28d8f9e3f55317824565deb939f8` · 512 `24dcbaee5a902979d5edcd6825cb29b5026dded9552d608203f9768241f82998` |
| Determinism | Run twice; all four outputs byte-identical. |
| Acceptance checks | 16×16 single-bit reduction: **1** four-connected component at thresholds 0.25 / 0.50 / 0.75 (the round-2 study split 21+13 at midpoint — this is the test that had to pass). 32×32: 1 / 1 / 1. Minimum stroke width: disk opening at r=25 (floor 50px = 9.8% of viewBox) keeps 99.5% of ink in one component; construction gives ≈54px = 10.6%. Margins ≥ 12% all sides. Circular mask: rmax 200.3 ≤ 256 (no clipping), and ≤ 204.8 — inside the 40% maskable safe zone, so `purpose: maskable` is mechanically true. Monochrome: paper + ink only, no accent anywhere (removability is trivial). Ink coverage 12.3% of viewBox. |
| Deployment | `deploy.sh` allowlist (3 raster additions; icon.svg already listed). Rasters are not precached: `sw.js` ASSETS keeps `icon.svg` (the favicon every page links) — the PNGs are fetched by the OS at install/pin time, not by any page. |
| Commit | `6dbc9a1` |
| Owner sign-off | PENDING |

---
## EXHIBIT-A — the constraint boundary, retired

| | |
|---|---|
| Retired | 2026-10-21: served as `assets/brief/exhibit-a-boundary.svg` until the cold-paper pages became rooms of the front door (`css/room.css`), at the owner's direction (*do the brief, the legal pages and the 404*); the bytes and their generator moved whole to `backup/cold-paper-v1/`. The receipt below stands as written, its output path moved with the bytes. |
| Asset ID | IMG-003 |
| Source study | `docs/audit/generation-studies/img/IMG-003-exhibit-a-composition-study.png` (visual-work, round 1) — composition reference only; no study pixel ships |
| Classification | **ILLUSTRATIVE** — the adjacent caption states it: `FIGURE — ILLUSTRATIVE · NOT A MEASUREMENT` |
| Command | `python3 tools/gen-exhibit-a.py` (LCG seed 11, grid 32px) |
| Canonical inputs | None — a fixed algorithm and seed; the SVG is a pure function of the script. |
| Method | SVG, 2560×800 (16:5): `#E0E6EF` ground; 1px hairline grid at ink opacity 0.12; eight open rejected rectilinear fragments (ink, opacity 0.14–0.25) thinning toward the left; exactly one closed axis-aligned cobalt ring — a rectangle with non-overlapping castellation notches, simple by construction. SVG chosen over PNG: rectilinear hairlines are resolution-independent, the file is 3 KB against ~100 KB raster, CSP `img-src 'self'` admits it, and `.svg` MIME is already in the deployment contract. |
| Output | `backup/cold-paper-v1/assets/brief/exhibit-a-boundary.svg` · displayed in `pages/brief.html` §02 Exhibit A above the record type line |
| SHA-256 | `ab3dbd18f85403eafce10c070ffd461e17c248c0d936d2a87fef34b6ad0335ca` |
| Determinism | Pure text generation, no clock, no environment; two runs byte-identical. |
| Acceptance checks | Exactly one accent element; the ring is closed, axis-aligned, spur-free and non-self-intersecting (segment-pair receipt); ring bbox inside the right 40% and clear of the top/bottom 15%; 8 fragments (window 8–12), all open, all axis-aligned, none left of x=640 — the left 25% label lane carries grid only; palette closed over {`#E0E6EF`, `#101620`, `#2036C7`}; no text, no curve commands, no arrows. |
| Deployment | `deploy.sh` allowlist (24 files). Not precached — the brief is not an offline-critical surface and the figure is decoration on it. |
| Commit | `c3e7d82` |
| Owner sign-off | PENDING |

---
## EXHIBIT-B — the event strata, retired

| | |
|---|---|
| Retired | 2026-10-21: served as `assets/brief/exhibit-b-strata.png` until the cold-paper pages became rooms of the front door (`css/room.css`), at the owner's direction (*do the brief, the legal pages and the 404*); the bytes and their generator moved whole to `backup/cold-paper-v1/`. The receipt below stands as written, its output path moved with the bytes. |
| Asset ID | IMG-004 |
| Source study | `docs/audit/generation-studies/img/IMG-004-exhibit-b-composition-study.png` (visual-work, round 1) — composition reference only; no study pixel ships |
| Classification | **ILLUSTRATIVE** — captioned `FIGURE — ILLUSTRATIVE · NOT A MEASUREMENT` |
| Command | `python3 tools/gen-exhibit-b.py` (integer-hash stipple, seed 5) |
| Canonical inputs | None — fixed algorithm and seed. |
| Method | PNG, 2560×800: nine horizontal strata of per-pixel Bernoulli stipple under a deterministic integer hash — accumulation, not gradient; every pixel is exactly one of four colours. Coverage ramp 0.015 → 0.92 top-to-bottom; boundaries are piecewise-linear deposition lines (±9px, control points every 160px); stratum 8 of 9 is thin (48px nominal) and cobalt. |
| Output | `backup/cold-paper-v1/assets/brief/exhibit-b-strata.png` · 247,669 bytes · displayed in `pages/brief.html` §03 Exhibit B above the record type line |
| SHA-256 | `ff344466b0cfb4c48c8326144e4687012bc9b83d25165c0736316feb85c72149` |
| Determinism | Pure integer arithmetic, no clock; two runs byte-identical. |
| Acceptance checks | Nine strata, ink coverage strictly increasing downward (0.015 / 0.040 / 0.089 / 0.159 / 0.259 / 0.399 / 0.549 / 0.698 / 0.921); accent pixels 86,305 in the lower third and **0** above it; every stratum present at both 64px edge columns at ≥ 40% of its interior coverage (no truncation); palette exactly {`#E0E6EF`, `#3A4658`, `#101620`, `#2036C7`} — 4 colours total, which also proves stipple-not-gradient. |
| Deployment | `deploy.sh` allowlist (25 files). Not precached, same reasoning as Exhibit A. |
| Commit | `1917a41` |
| Owner sign-off | PENDING |

---
## EMPTY-PLATE — the 404 emblem, retired

| | |
|---|---|
| Retired | 2026-10-21: served as `assets/error/plate-empty.svg` until the cold-paper pages became rooms of the front door (`css/room.css`), at the owner's direction (*do the brief, the legal pages and the 404*); the bytes and their generator moved whole to `backup/cold-paper-v1/`. The receipt below stands as written, its output path moved with the bytes. |
| Asset ID | IMG-005 |
| Source study | `docs/audit/generation-studies/img/IMG-005-empty-plate-candidate.png` (visual-work, round 1) — reference only; the 1024px study is not upscaled and does not ship |
| Classification | **ILLUSTRATIVE** — decorative on `404.html` (`alt=""`); the explanation is live HTML |
| Command | `python3 tools/gen-empty-plate.py` (LCG seed 3) |
| Canonical inputs | None — fixed algorithm and seed. |
| Method | Transparent SVG, 1200×1200: one square hairline frame (720×720 = 60%, ink at 0.16, 2px stroke) and 200 fixed-seed stipple deposits entering from the frame's lower-left corner and dying out before the center. No accent — nothing is verified on an empty plate. CSS supplies the cold-paper ground. |
| Output | `backup/cold-paper-v1/assets/error/plate-empty.svg` · displayed on the new `404.html` |
| SHA-256 | `274b9c7ef354b50a50e8c840a9a03558b8ffad5b85019d9d88dad93f6641ab65` |
| Determinism | Pure LCG; two runs byte-identical. |
| Acceptance checks | 200 deposits (window 180–220), all inside the frame; nearest deposit 133px from center (floor 110) — the center is genuinely empty; drift density strictly decreasing (95/54/51 per band); one stroked element (the frame); no accent; no opaque ground. |
| Deployment | `deploy.sh` allowlist (27 files, with `404.html`). `404.html` joins `generate-integrity.sh` HTML_FILES — it carries the build-hash meta and the stylesheet SRI like every shipped page; this does not move the build hash (the fingerprint is the nine JS/CSS resources). Not precached: the offline reader is served by the worker's cached routes; a styled 404 is origin behaviour, which must be verified live (docs/deploy.md §3–4). |
| Commit | `5c20d99` |
| Owner sign-off | PENDING |

---
## SURFACE-TERMINAL — the promoted terminal exposure

| | |
|---|---|
| Asset ID | IMG-006 |
| Source study | None. The image is not composed; it is the plate the page's own kernel develops. |
| Classification | **DERIVED** |
| Command | `python3 tools/promote-poster.py` — which runs `jsc js/manifest.js js/substrate.js tools/promote-poster.js` and encodes what comes back |
| Producer binding | The pixels come from the repository's substrate kernel, not a second renderer: `js/manifest.js` sha256 `df0ad2da86d3011a4e86dcf7c5b42498acdfb67cc084e27d3abeb286bef6e20b`, `js/substrate.js` sha256 `45fbe61e865ffbbdda9b9d166750fb2c8eb7a4f6dc49b43c5d7c22615565fa6d`, `tools/promote-poster.js` sha256 `79f7c2e1ab45377fe1713e6c83880b5a0a3a78b4b943ecb08b0275f66811cee2`. The Python step is a lossless container writer and receipt printer; it computes no pixel. |
| Provenance chain | manifest → kernel → terminal development state D_N → terminal raster R_N → encoded poster P. Recorded below at every edge. |
| Canonical inputs | `CytherManifest.CANON = [-1.7515999999999998, 1.85944, -0.98268, -0.6072]`, admission nonce 0, state checksum `75D1:89D1`, epoch 3 — read by executing `js/manifest.js` under jsc, never hand-copied. |
| Method | Plate 0 (`ZOOMS[0]` 1.3, `PLATE[0]` anchor inks, rot 0.12, and the luminous exposure `floor` 0.16 / `gain` 0.65 / `satQ` 0.997) developed by `developStep` at the fixed `DEV_BATCH` of 60,000 iterations to its terminal state, then `tonemapInto` — the same function the page calls — into a `Uint8ClampedArray`, whose round-half-even clamping is part of the exposure law. Every recurrence is `dsin`/`dcos`/`datan2` (§8.1), so D_N and R_N are engine-invariant: jsc and Chrome produce the identical raster (measured 2026-09-09, rgba FNV `5f13f462` at a 800×343 probe frame). Plate 0 is now the LUMINOUS end of the exposure order: it emits onto the unexposed field rather than depositing ink on paper, so the promoted raster is mostly transparent and its alpha carries the accumulation. `#poster` composites it `plus-lighter`, exactly as the tile it stands in for, or the swap at D_N would step in brightness by the ground beneath it. |
| Reference frame | 1200×600. A real viewport frame whose bin raster is exactly `BIN_TGT` (720,000 cells) — the most the runtime ever develops — at the widest aspect the page presents it. |
| Terminal state | step 15 · 900,000 deposits · 900,000 iterations · max density 128 · density hash (FNV-1a over the field and counters) `ef4bf18f` |
| Terminal raster R_N | 1200×600 RGBA · sha256 `c3acb1b07cc336145e2f40e91f0056745ef686cc18c1b423f1969896c302c190` |
| Encoder | `tools/pngout.py write_png(alpha=True)` — PNG colour type 6, 8-bit, filter 0 on every row, zlib level 9, no ancillary chunks. Lossless by construction: the poster is the canonical representation of a generated plate, not a bandwidth optimisation, so there is no gap between "the plate" and "an approximation shown until the real one arrives". |
| Output | `backup/instrument-v1/assets/plate/surface-terminal.png` · 1200×600 · 393,801 bytes — retired with instrument-v1 (2026-09-16); the drawing set has no plate and the file left `deploy.paths`; bytes, digest and provenance unchanged |
| SHA-256 | `d28fcea417bca3fb881449ba5e15a8c4848337fb063a0233fa9f1f810df94298` |
| Determinism | Run twice; byte-identical output both runs (`tools/test-poster.py`). |
| Acceptance checks | `python3 tools/test-poster.py`, five gates: producer determinism; **decode(P) == R_N pixel for pixel** (the load-bearing proof — not an equality between the PNG digest and the kernel's FNV checkpoint, which identify different objects); a change to any declared derivation input (`normalizeManifest`: epoch, derived, revision, disclosed, indexed, controlled, validation, not_claimed) moves the raster and makes these bytes stale, while a presentation-only manifest field does not; a one-bit pixel edit, a corrupted file, and a substituted valid image (`og-card.png`) each fail verification; the promotion log and deployment contract record this artifact. |
| Presentation | A CSS `background-image` on `#poster` inside `#world`, under the tiles, shown only for viewport aspects in [1, 2] — the window where a `cover` fit **is** the exact crop the developed plate would show, because vertical world extent is constant across landscape frames and horizontal extent scales with aspect. Outside that window it is not shown at all, and because a `display:none` element's background is never fetched, the aspect window is also the download rule. `js/substrate.js` removes it the moment plate 0 reaches D_N and never restores it: a fork or a redevelopment is a different world and the poster cannot speak for it. |
| Deployment | `deploy.sh` allowlist (28 files). **Not** in `sw.js` ASSETS: 394 KB at install time to save a few hundred milliseconds on a warm cache is a bad trade (the file grew with the denser plate of `docs/audit/07` and again with the luminous exposure — a bigger poster simply wins the race less often, which is the intended failure mode), and its absence degrades exactly to the previous behaviour — the reader's own plate develops. On a cold or slow connection the poster loses the race and is removed before it paints, which is the intended failure mode. Not in the SRI fingerprint (images cannot carry SRI); it does move the build identity, which since 2026-09-08 is a projection of every served byte. |
| Commit | promoted on branch `visual-pass`; `git log --follow -- assets/plate/surface-terminal.png` names the commit |
| Owner sign-off | PENDING |

---
## MOT-001 / MOT-002 — motion conformance (no asset; no implementation change)

The two accepted motion studies are verification references. The shipped
implementation was checked against their laws by `tools/test-motion.py`
(13 mechanical assertions) and **required no change**:

- **MOT-001, the ink flip** — bistable with a 0.09 hysteresis gap
  (`READING` read from `js/substrate.js` under jsc); the retained-state
  machine in `js/site.js` is authoritative; zero border-radius anywhere in
  `index.html`; membrane softness is `mask-image` attenuation; none of the
  43 `data-ink`/`data-phase` rules moves layout — colour and background
  only; the flip is a 0.25s controlled crossfade. No illegible interpolated
  midpoint exists in the model: the storyboard's panel-3 crossfade wording
  was retired in round 2, and the implementation is what the study was
  corrected toward.
- **MOT-002, plate development** — the exposure order runs luminous → ink,
  and the two kinds are laws in opposite senses. The INK plates (2–3)
  darken monotonically with density for every anchor at exposure ceilings
  10/100/1000 and never exceed paper luminance — ink cannot emit. The
  LUMINOUS plates (0–1) brighten monotonically over the unexposed field,
  deposit nothing at all below their declared threshold, and are bounded
  by their own white core. The mirror names the plates by kind, not by
  index: the earlier mirror was pinned to indices 0–1 and kept reporting
  PASS after those plates became luminous, testing nothing.
  the cobalt anchor is hue, not luminance (L 60 vs paper 239); the shipped
  plate render (`assets/og/og-card.png`, same grammar) shows a radial
  profile rising monotonically out of the core — no bloom ring
  (165→207→216→220→222); reduced motion develops whole plates and
  tonemaps only at completion; development never touches the camera
  anchors. The monotonic-core and radial-profile receipts from the
  round-2 verification harness now live in the maintained tree as
  `tools/test-motion.py`.

Run: `python3 tools/test-motion.py` — exits nonzero on any breach.
