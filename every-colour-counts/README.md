# Every colour counts

An immersive 3D piece grown from the CytherAI mark. The mark is one of 8⁸ = 16,777,216 possible rings, which is also
the number of colours from #000000 to #FFFFFF. So every ring is a colour, and the rule behind the mark, a number that
counts its own digits, can be asked of every one of them.

One grain divides until every colour is there. The colours that give the same answer gather into 6,435 flowers. They
count again, eight times, until three colours are left. One of them, #804028, is the only colour that describes itself,
and it is the mark. Then the visitor may press any grain, find any colour, hear it, and follow it to its end.

## Run it

Open `index.html` in a browser with WebGL 2, or serve this folder:

```bash
python3 -m http.server 8000
```

Then go to <http://localhost:8000>. There is nothing to install or build, there are no environment variables, and it
asks nothing of any other site.

## What is here

| File | What it does |
|---|---|
| `index.html`, `style.css` | The page, its words and its look |
| `main.js` | The direction: the scenes, the camera, what the visitor can do |
| `gl.js` | The rule and the WebGL 2 renderer. A grain's colour and place are worked out in the shader from its number |
| `sound.js` | The sound, made in the browser: a digit is one of the eight notes of an octave |
| `layout.js` | Where the 6,435 flowers stand. Written by `make/layout.py` |
| `fonts/` | Host Grotesk, under the SIL Open Font License |
| `make/layout.py` | Works out `layout.js` again (Python 3 and numpy, about a minute) |
| `make/check.mjs` | Checks the printed figures over all 16,777,216 colours (`node make/check.mjs`) |

## Known limits

It has been tested in Chromium with software rendering only: not on a real graphics card or phone, and not in Safari or
Firefox. While something moves it draws as many grains as the device can keep up with, and all of them once it is still.

This folder is not part of the website. It is not in `deploy.paths`, so publishing the site does not publish it.
