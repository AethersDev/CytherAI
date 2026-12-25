#!/usr/bin/env python3
"""The visitor's first screen, and every way on from it, in a real browser.

    .venv/bin/python tools/probe-arrival.py <dist-dir> <out-dir> [--only probe[,probe...]]

A regression probe with no obligation in the corpus: no receipt cites it. Run it after any change to the front door, the
header, the anchors, the page's edges or the contact pages. It began as the audit of 2026-11-05 and has gained a probe
for each defect found since; each probe's docstring says what it holds and what went wrong before it did.

It needs Chrome and websocket-client, as tools/probe-settle.py does, and ffmpeg and ffprobe for `clear`. Input is real
throughout: DevTools mouse, touch and key events and elementFromPoint, never element.click(), because a click() reaches
an element that something else covers and a visitor's finger does not.

Writes <out-dir>/arrival.json (the build, the probes that ran, the verdict and one row per observation) and exits
    0  PASS          every observation passed
    1  FAIL          an observation failed: the site is wrong, or changed
    2  NOT_MEASURED  something could not be observed (no Chrome, a page script that threw): it says nothing of the site
"""
from __future__ import annotations

import argparse
import base64
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
import traceback
from collections.abc import Callable, Iterator, Sequence
from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import Path
from types import ModuleType
from typing import Any, NamedTuple, Protocol

TOOLS = Path(__file__).resolve().parent
REPOSITORY = TOOLS.parent


class NotMeasured(Exception):
    """The observation could not be made. Kept apart from a failure: a missing tool is not a defect of the site."""


def load_sibling(module_name: str, file_name: str) -> ModuleType:
    """A probe beside this one, as a module. Its file name has a hyphen, so an import statement cannot name it."""
    spec = importlib.util.spec_from_file_location(module_name, TOOLS / file_name)
    if spec is None or spec.loader is None:
        raise NotMeasured(f"cannot load tools/{file_name}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


try:
    settle = load_sibling("settle", "probe-settle.py")   # the range-answering server, Chrome, and its DevTools tab
    ink = load_sibling("ink", "probe-ink.py")            # the PNG reader and WCAG luminance
except ModuleNotFoundError as missing:                   # websocket-client, the one package outside the standard library
    print(f"probe-arrival: NOT MEASURED: {missing}. Run it with .venv/bin/python (README.md)", file=sys.stderr)
    raise SystemExit(2) from missing


# ---- what is held -------------------------------------------------------------------------------------------------

LCP_BOUND_MS = 2500            # web.dev's "good" largest contentful paint
CLS_BOUND = 0.01               # a tenth of web.dev's "good": nothing here has a reason to move at all
EDGE_LEVELS = 4                # the largest step in mean brightness (0-255) between neighbouring rows that is not a line
TEXT_CONTRAST = 4.5            # WCAG 2.2, 1.4.3
LINE_CONTRAST = 3              # WCAG 2.2, 1.4.1 with 1.4.11: a link told by more than colour, by a line that can be seen
LEAN_BYTES = 1_000_000         # what a visitor who asks to save data may be sent for the whole front door
MAX_TAB_STOPS = 12             # more presses than any page has stops before the scene's control: past it, there is no path
PAPER = "rgb(244, 241, 234)"   # --ground (#f4f1ea) as getComputedStyle writes it

# ADII's recording is 1,920 by 1,080. Its Sign-off panel holds the sentence and the investigator's line in this part of
# it, each line 26 px high; a phone must show them at 13 px a line, where the whole frame would set them at about 4.
FRAME_WIDTH, FRAME_HEIGHT = 1920, 1080
SIGN_OFF = {"x0": 330, "x1": 880, "y0": 580, "y1": 715}
SIGN_OFF_LINE_PX, READABLE_LINE_PX = 26, 13

# How long the page is given after each kind of input, in seconds. Fixed waits, not polls, where the question is what
# stands once things are quiet: a poll would stop at the first moment the answer happened to be right.
FRAME_PAUSE = 0.05             # a style or scroll change drawn
LAYOUT_PAUSE = 0.15            # a page laid out again after a scroll
INPUT_PAUSE = 0.4              # a press answered, or a page's own script run after its load
LANDING_PAUSE = 1.2            # a link followed and its page scrolled to the target
NAVIGATION_LIMIT = 4           # and this long, polled, for an address to change
PLAY_LIMIT = 8                 # past the front door's own GUARD (6 s, js/film.js), so the page has given up by then


class Viewport(NamedTuple):
    """A window as DevTools emulates it. `mobile` also means touch: no probe wants one without the other."""
    width: int
    height: int
    pixel_ratio: int = 1
    mobile: bool = False


class Device(NamedTuple):
    name: str
    viewport: Viewport


class FrontDoor(NamedTuple):
    lang: str
    path: str
    contact: str


class Link(NamedTuple):
    """A throttled connection. DevTools takes bytes a second; links are named in bits, so they are written in bits."""
    down_bits: float
    up_bits: float
    latency_ms: int
    kind: str | None = None    # DevTools' connectionType, which navigator.connection then reports

    def parameters(self) -> dict[str, Any]:
        rates = {"latency": self.latency_ms, "downloadThroughput": self.down_bits / 8, "uploadThroughput": self.up_bits / 8}
        return rates | ({"connectionType": self.kind} if self.kind else {})


DESKTOP, PHONE = Viewport(1440, 900), Viewport(390, 844, 2, True)
SMALL_PHONE = Viewport(320, 568, 2, True)
A4_PAGE = Viewport(718, 1000)              # A4 less a browser's default margins
DEVICES = (Device("desktop", DESKTOP), Device("phone", PHONE))
FRONT_DOORS = (FrontDoor("en", "/", "/contact.html"), FrontDoor("ar", "/ar/", "/ar/contact.html"))
UNTHROTTLED = Link(-8, -8, 0)              # -1 byte a second is DevTools' "no limit"

# 400% zoom on a small laptop (320 by 256) to a large desktop, and each side of the stylesheet's breakpoints between
LAYOUT_WINDOWS = ((2560, 1440), (1920, 1080), (1470, 779), (1440, 900), (1280, 720), (1200, 665), (844, 390), (720, 450),
                  (700, 900), (667, 375), (600, 900), (568, 320), (441, 900), (440, 956), (430, 932), (390, 844), (375, 667),
                  (360, 640), (320, 844), (320, 568), (320, 256))
SHORT_WINDOW = 480                         # at most this tall, the header scrolls away with the page (css/film.css)


# ---- what is asked of the page -------------------------------------------------------------------------------------
# Each is a JavaScript function, called with JSON arguments by ask(). No value is ever formatted into a script, so a
# selector with a quote in it cannot change what the script means.

PAINT_OBSERVER = """
window.__paint = {lcp: [], cls: 0};
new PerformanceObserver(list => {
  for (const e of list.getEntries()) __paint.lcp.push({t: Math.round(e.startTime), el: e.element && e.element.tagName});
}).observe({type: 'largest-contentful-paint', buffered: true});
new PerformanceObserver(list => {
  for (const e of list.getEntries()) if (!e.hadRecentInput) __paint.cls += e.value;
}).observe({type: 'layout-shift', buffered: true});"""

PLAY_NEVER_SETTLES = "HTMLMediaElement.prototype.play = () => new Promise(() => {});"

# The hand-off to the operating system is the one seam stubbed: whether the page let the link through is recorded, and
# then no email app opens.
MAILTO_GUARD = """
addEventListener('click', e => {
  const link = e.target.closest('a');
  if (link && link.href.startsWith('mailto:')) { window.__opened = !e.defaultPrevented; e.preventDefault(); }
});"""

STATEMENT_STANDS = """() => {
  const landing = document.querySelector('.landing');
  return getComputedStyle(landing).opacity === '1' && getComputedStyle(landing.querySelector('nav')).visibility === 'visible';
}"""

# the section whose heading stands first under the header, whole and in the window
FIRST_SECTION_UNDER_HEADER = """() => {
  const bar = document.querySelector('.bar');
  const headerFoot = getComputedStyle(bar).position === 'fixed' ? bar.getBoundingClientRect().bottom : 0;
  const first = [...document.querySelectorAll('.paper > section')].find(section => {
    const heading = section.querySelector('h2, h3').getBoundingClientRect();
    return heading.top >= headerFoot - 1 && heading.bottom <= innerHeight;
  });
  return first ? first.id : null;
}"""

# an element's centre, and whether the element is what a pointer reaches there
POINTER_AT_CENTRE = """selector => {
  const element = document.querySelector(selector), box = element.getBoundingClientRect();
  const x = box.left + box.width / 2, y = box.top + box.height / 2, hit = document.elementFromPoint(x, y);
  return {x, y, reached: !!hit && (hit === element || element.contains(hit))};
}"""

SCROLL_TO_SECTION = """index =>
  document.querySelectorAll('.paper > section')[index].scrollIntoView({block: 'start', behavior: 'instant'})"""

SCENE_CONTROL = """() => {
  const control = document.getElementById('replay'), style = getComputedStyle(control);
  return {state: document.body.dataset.state, label: control.textContent,
          shown: style.display !== 'none' && style.visibility === 'visible',
          held: document.activeElement === control, paused: document.getElementById('film').paused};
}"""

# the first ground painted behind a section, and whether the film is among what lies under its foot
SECTION_GROUND = """id => {
  const section = document.getElementById(id), foot = section.getBoundingClientRect().bottom;
  let ground = null;
  for (let e = section; e && !ground; e = e.parentElement) {
    const colour = getComputedStyle(e).backgroundColor;
    if (colour !== 'rgba(0, 0, 0, 0)') ground = colour;
  }
  return {ground, film: document.elementsFromPoint(innerWidth / 2, Math.min(innerHeight - 2, foot - 2)).some(e => e.id === 'film')};
}"""

# whether the first line of an element's words is painted and is what a pointer reaches
WORDS_ON_SHOW = """(selector, index) => {
  const element = document.querySelectorAll(selector)[index], style = getComputedStyle(element), words = document.createRange();
  words.selectNodeContents(element);
  const line = words.getClientRects()[0];
  const hit = document.elementFromPoint(line.left + line.width / 2, line.top + line.height / 2);
  return style.visibility === 'visible' && style.opacity === '1' && !!hit && (hit === element || element.contains(hit));
}"""

# CytherCAD's plate has no picture: it is its record's figure, in type, so there is nothing to wait for
PLATE_LOADED = """system => {
  const image = document.querySelector(`#${system} .plate img`);
  return !image || (image.complete && image.naturalWidth > 0);
}"""

# the part of ADII's frame its plate shows, in the frame's own pixels, and how many CSS px one of them takes
ADII_FRAME_SHOWN = """() => {
  const plate = document.querySelector('#adii .plate div').getBoundingClientRect();
  const image = document.querySelector('#adii .plate img'), box = image.getBoundingClientRect();
  const perCssPx = image.naturalWidth / box.width;
  const within = (value, most) => Math.round(Math.max(0, Math.min(most, value * perCssPx)));
  return {x0: within(plate.left - box.left, image.naturalWidth), x1: within(plate.right - box.left, image.naturalWidth),
          y0: within(plate.top - box.top, image.naturalHeight), y1: within(plate.bottom - box.top, image.naturalHeight),
          css_per_px: Math.round(100 / perCssPx) / 100};
}"""

BYTES_RECEIVED = """() => [...performance.getEntriesByType('navigation'), ...performance.getEntriesByType('resource')]
  .reduce((sum, entry) => sum + entry.transferSize, 0)"""

# brings a row's top to the middle of the window, away from the header and the footer, and says where it stands
ROW_TOP_AT_MIDDLE = """index => {
  const row = document.querySelectorAll('.system, #talk')[index];
  scrollBy(0, row.getBoundingClientRect().top - innerHeight / 2);
  return Math.round(row.getBoundingClientRect().top);
}"""

ERROR_IN_VIEW = """() => {
  const error = document.getElementById('error').getBoundingClientRect();
  const headerFoot = document.querySelector('.bar').getBoundingClientRect().bottom;
  return error.height > 0 && error.top >= headerFoot && error.bottom <= innerHeight;
}"""

OPENED_ON_PRINCIPLE = """() => {
  const heading = document.createRange();
  heading.selectNodeContents(document.querySelector('.system h3'));
  return {stageFoot: document.querySelector('.stage').getBoundingClientRect().bottom,
          headerFoot: Math.max(0, document.querySelector('.bar').getBoundingClientRect().bottom),   // above the window once it scrolls away
          labelTop: document.querySelector('#principle small').getBoundingClientRect().top,
          firstHeadingLineFoot: heading.getClientRects()[0].bottom};
}"""

OPENING_BOXES = """() => {
  const edges = r => [r.left, r.top, r.right, r.bottom];
  const box = selector => {
    const element = document.querySelector(selector);
    return !element || getComputedStyle(element).display === 'none' ? null : edges(element.getBoundingClientRect());
  };
  const words = element => { const r = document.createRange(); r.selectNodeContents(element); return edges(r.getBoundingClientRect()); };
  return {stage: box('.stage'), landing: box('.landing'), controls: box('.reel>div'), header: box('.bar'),
          systems: [...document.querySelectorAll('.system')].map(row => ['small', 'h3', 'div'].map(part => words(row.querySelector(part)))),
          width: document.documentElement.scrollWidth};
}"""

# at an address: where the words before its section end and where its own begin, line by line rather than box by box (a
# box's padding may stand in the window with nothing in it), and whether the page could still scroll further
ARRIVED_AT_HASH = """() => {
  const target = document.querySelector(location.hash);
  const lines = element => {
    const found = [], walker = document.createTreeWalker(element, NodeFilter.SHOW_TEXT);
    for (let node; node = walker.nextNode();) {
      if (!node.data.trim()) continue;
      const range = document.createRange();
      range.selectNodeContents(node);
      found.push(...[...range.getClientRects()].filter(line => line.width > 2));
    }
    return found;
  };
  return {before: Math.max(...lines(target.previousElementSibling).map(line => line.bottom)),
          first: Math.min(...lines(target).map(line => line.top)),
          headerFoot: Math.max(0, document.querySelector('.bar').getBoundingClientRect().bottom),
          canScroll: scrollY + innerHeight < document.documentElement.scrollHeight - 1};
}"""

# the opening's words over the scene: the composition the window takes, the scene's box and how its frame is laid in it,
# and each word's boxes with its colour (the solid button is left out: it carries its own ground)
WORDS_OVER_SCENE = """() => {
  const film = document.getElementById('film'), box = film.getBoundingClientRect();
  const stage = document.querySelector('.stage').getBoundingClientRect();
  const words = [...document.querySelectorAll('.landing h1, .landing nav .plain, .reel > div > *')]
    .filter(element => element.getClientRects().length)
    .map(element => {
      const boxes = [], walker = document.createTreeWalker(element, NodeFilter.SHOW_TEXT);
      for (let node; node = walker.nextNode();) {
        if (!node.data.trim()) continue;
        const range = document.createRange();
        range.selectNodeContents(node);
        for (const line of range.getClientRects()) if (line.width > 1) boxes.push([line.left, line.top, line.right, line.bottom]);
      }
      return {name: element.tagName.toLowerCase() + ' ' + element.textContent.trim().slice(0, 16), colour: getComputedStyle(element).color, boxes};
    });
  return {upright: matchMedia('(orientation: portrait), (max-height: 300px)').matches,
          scene: [box.left, box.top, box.width, box.height],
          position: getComputedStyle(film).objectPosition.split(' ').map(value => parseFloat(value) / 100),
          stage: [stage.left, stage.top, stage.right, stage.bottom], words};
}"""

TWO_FRAMES = "() => new Promise(done => requestAnimationFrame(() => requestAnimationFrame(done)))"

# each link with words of its sentence beside it, and its line's contrast on its ground (null: no line)
SENTENCE_LINKS = """() => {
  const channels = colour => { const c = colour.match(/[\\d.]+/g).map(Number); return [c[0], c[1], c[2], c.length > 3 ? c[3] : 1]; };
  const linear = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; };
  const luminance = c => 0.2126 * linear(c[0]) + 0.7152 * linear(c[1]) + 0.0722 * linear(c[2]);
  const groundOf = element => {
    for (let e = element; e; e = e.parentElement) { const c = channels(getComputedStyle(e).backgroundColor); if (c[3] === 1) return c; }
    return [255, 255, 255, 1];
  };
  const inSentence = link => link.getClientRects().length
    && [...link.parentElement.childNodes].some(node => node.nodeType === 3 && node.data.trim().length > 1);
  return [...document.querySelectorAll('main a')].filter(inSentence).map(link => {
    const style = getComputedStyle(link), ground = groundOf(link), text = link.textContent.trim().slice(0, 24);
    const line = parseFloat(style.borderBottomWidth) > 0 ? channels(style.borderBottomColor)
      : style.textDecorationLine.includes('underline') ? channels(style.textDecorationColor) : null;
    if (!line) return [text, null];
    const drawn = line.slice(0, 3).map((v, i) => v * line[3] + ground[i] * (1 - line[3]));
    const [lighter, darker] = [luminance(drawn), luminance(ground)].sort((a, b) => b - a);
    return [text, Math.round((lighter + 0.05) / (darker + 0.05) * 100) / 100];
  });
}"""

# where the focus is: what it is, whether it is in the main, its top in the window, and whether a pointer reaches it there
FOCUSED = """() => {
  const element = document.activeElement, box = element.getBoundingClientRect();
  const inside = (value, most) => Math.max(0, Math.min(most - 1, value));
  const hit = document.elementFromPoint(inside(box.left + box.width / 2, innerWidth), inside(box.top + Math.min(8, box.height / 2), innerHeight));
  const className = typeof element.className === 'string' && element.className ? '.' + element.className.split(' ')[0] : '';
  return {el: element.tagName.toLowerCase() + className, text: element.textContent.trim().slice(0, 30), lang: document.documentElement.lang,
          in_main: !!element.closest('main') && element.tagName !== 'MAIN', box: [Math.round(box.top), Math.round(box.bottom)],
          shown: box.width > 0 && box.top >= 0 && box.top + 16 <= innerHeight && box.left >= 0 && box.right <= innerWidth,
          reached: !!hit && (hit === element || element.contains(hit))};
}"""

# a target's first words: clear of the header, in the window, what a pointer reaches; its disclosure, if any, open
LANDED_ON = """selector => {
  const target = document.querySelector(selector), box = target.getBoundingClientRect(), disclosure = target.closest('details');
  const headerFoot = document.querySelector('header').getBoundingClientRect().bottom;
  const inside = (value, most) => Math.max(0, Math.min(most - 1, value));
  const hit = document.elementFromPoint(inside(box.left + 20, innerWidth), inside(box.top + 8, innerHeight));
  return {path: location.pathname, hash: location.hash, top: Math.round(box.top), header_foot: Math.round(headerFoot),
          open: disclosure ? disclosure.open : null, clear: box.top >= headerFoot - 0.5 && box.top + 16 <= innerHeight,
          reached: !!hit && (hit === target || target.contains(hit))};
}"""

CONTENTS_IN_PAGE = """() => [...document.querySelectorAll('.toc a')]
  .filter(link => link.pathname === location.pathname && link.hash).map(link => link.hash.slice(1))"""

CONTENTS_AWAY = """() => {
  const link = [...document.querySelectorAll('.toc a')].find(link => link.pathname !== location.pathname);
  return link ? link.pathname : null;
}"""

LINES_PER_GROUP = """() => [...document.querySelectorAll('.toc li')].map(group =>
  new Set([...group.querySelectorAll('a')].map(link => Math.round(link.getBoundingClientRect().top))).size)"""

SPLIT_LATIN_NAMES = """() => [...document.querySelectorAll('main p [lang=en]')]
  .filter(name => !/\\s/.test(name.textContent.trim()) && name.getClientRects().length > 1).map(name => name.textContent)"""

TARGETS_UNDER_24 = """selector => [...document.querySelectorAll(selector)]
  .filter(element => getComputedStyle(element).display !== 'none' && element.getClientRects().length)
  .map(element => { const box = element.getBoundingClientRect(); return [element.textContent.trim().slice(0, 18), Math.round(box.width), Math.round(box.height)]; })
  .filter(([, width, height]) => width < 24 || height < 24)"""

ARABIC_MISSET = """() => {
  const misset = [], walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (let node; node = walker.nextNode();) {
    const element = node.parentElement, style = getComputedStyle(element);
    if (!/[\\u0600-\\u06FF]/.test(node.textContent) || ['SCRIPT', 'STYLE'].includes(element.tagName)) continue;
    // a block of Arabic on a page in another language; a word or a link inside an English sentence is not held to the face
    const island = element.closest('[lang="ar"]');
    const isBlock = island && island !== document.documentElement && !['SPAN', 'A'].includes(island.tagName);
    const faults = [];
    if (parseFloat(style.letterSpacing)) faults.push('spaced ' + style.letterSpacing);
    if (style.textTransform !== 'none') faults.push(style.textTransform);
    if (isBlock && !/\\bArabic\\b/.test(style.fontFamily)) faults.push('face ' + style.fontFamily);
    if (faults.length) misset.push([node.textContent.trim().slice(0, 20), ...faults]);
  }
  return misset;
}"""

HEADER_HEIGHT = "() => Math.round(document.querySelector('header').getBoundingClientRect().height)"

PRINTED_PAGE = """() => {
  const channels = colour => colour.match(/[\\d.]+/g).map(Number);
  const linear = v => { v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; };
  const luminance = ([r, g, b]) => .2126 * linear(r) + .7152 * linear(g) + .0722 * linear(b);
  const ancestry = function* (element) { for (let e = element; e; e = e.parentElement) yield getComputedStyle(e); };
  const shown = element => element.getClientRects().length > 0
    && [...ancestry(element)].every(style => style.display !== 'none' && style.visibility !== 'hidden');
  // paper is white: a ground prints only where its element insists on it
  const groundOf = element => {
    for (const style of ancestry(element)) {
      const c = channels(style.backgroundColor);
      if (style.printColorAdjust === 'exact' && (c.length < 4 || c[3] === 1)) return c;
    }
    return [255, 255, 255];
  };
  const contrast = element => {
    const ground = groundOf(element), ink = channels(getComputedStyle(element).color), alpha = ink.length > 3 ? ink[3] : 1;
    const both = [luminance(ground), luminance(ink.slice(0, 3).map((v, i) => v * alpha + ground[i] * (1 - alpha)))];
    return (Math.max(...both) + .05) / (Math.min(...both) + .05);
  };
  const name = e => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '')
    + (typeof e.className === 'string' && e.className ? '.' + e.className.trim().split(/\\s+/)[0] : '');
  const unique = elements => [...new Set(elements.map(name))];
  const hasWords = element => [...element.childNodes].some(node => node.nodeType === 3 && node.data.trim());
  const everything = [...document.querySelectorAll('body *')].filter(shown), heading = document.querySelector('h1');
  return {pinned: unique(everything.filter(e => /fixed|sticky/.test(getComputedStyle(e).position))),
          furniture: unique(everything.filter(e => e.matches('.skip, .bar, body > header, video, .reel'))),
          faint: unique(everything.filter(e => hasWords(e) && contrast(e) < 4.5)),
          heading: !!heading && shown(heading) && getComputedStyle(heading.parentElement).opacity === '1'};
}"""

# short expressions more than one probe asks
STATE = "document.body.dataset.state"
IS_STILL = f"{STATE} === 'still'"
PATH = "location.pathname"
POSTER = "document.getElementById('film').poster.split('/').pop()"
SCENE_PLAYS = "(film => !film.paused && film.currentTime > 0.2)(document.getElementById('film'))"
PAGE_FOOT = "document.documentElement.scrollHeight"


# ---- the run ------------------------------------------------------------------------------------------------------

class Tab(Protocol):
    """What this probe uses of tools/probe-settle.py's Tab. That class is loaded at run time, so a type checker needs it said."""
    requests: list[str]

    def send(self, method: str, **params: Any) -> dict[str, Any]: ...
    def js(self, expression: str) -> Any: ...
    def load(self, url: str | None = None) -> None: ...


@dataclass
class Report:
    """The observations in the order they were made, each printed as it is: a run takes minutes and is watched."""
    rows: list[dict[str, Any]] = field(default_factory=list)
    unmeasured: list[str] = field(default_factory=list)

    def record(self, probe: str, passed: object, **detail: Any) -> None:
        # `passed` is often the last value of an `and` chain (None, "", a dict): what is stored is always a bool
        self.rows.append({"probe": probe, "pass": bool(passed), **detail})
        self._say("PASS" if passed else "FAIL", probe, detail)

    def could_not_measure(self, probe: str, reason: BaseException) -> None:
        self.unmeasured.append(probe)
        self.rows.append({"probe": probe, "pass": False, "not_measured": f"{type(reason).__name__}: {reason}"})
        self._say("NOT MEASURED", probe, {"reason": str(reason)})

    @property
    def verdict(self) -> str:
        # an observed failure outranks a missing observation: it is known, whatever else is not
        if any(not row["pass"] and "not_measured" not in row for row in self.rows):
            return "FAIL"
        return "NOT_MEASURED" if self.unmeasured or not self.rows else "PASS"

    @staticmethod
    def _say(verdict: str, probe: str, detail: dict[str, Any]) -> None:
        print(f"{verdict}  {probe}  {json.dumps(detail, ensure_ascii=False)[:230]}", flush=True)


@dataclass(frozen=True)
class Site:
    """The built site under observation, where it is served, and where what is seen of it goes."""
    dist: Path
    origin: str
    report: Report

    @property
    def pages(self) -> list[str]:
        """every built page, as a path from the root without its slash"""
        return sorted(page.relative_to(self.dist).as_posix() for page in self.dist.rglob("*.html"))


# ---- driving the page ---------------------------------------------------------------------------------------------

def ask(tab: Tab, function: str, *arguments: Any) -> Any:
    """What a page function answers for JSON arguments."""
    return tab.js(f"({function})({', '.join(json.dumps(argument) for argument in arguments)})")


def wait_until(tab: Tab, expression: str, seconds: float) -> bool:
    """Whether the expression came true in time. The caller decides what a "no" means: often it is the finding itself."""
    deadline = time.monotonic() + seconds
    while not (true := bool(tab.js(expression))) and time.monotonic() < deadline:
        time.sleep(0.1)
    return true


def wait_for_path(tab: Tab, path: str, seconds: float = NAVIGATION_LIMIT) -> bool:
    return wait_until(tab, f"{PATH} === {json.dumps(path)}", seconds)


def set_viewport(tab: Tab, viewport: Viewport) -> None:
    tab.send("Emulation.setDeviceMetricsOverride", width=viewport.width, height=viewport.height,
             deviceScaleFactor=viewport.pixel_ratio, mobile=viewport.mobile)
    tab.send("Emulation.setTouchEmulationEnabled", enabled=viewport.mobile)


def open_page(tab: Tab, viewport: Viewport, url: str) -> None:
    """A fresh arrival. By way of about:blank, since going to the address the tab is already on would restore its scroll."""
    tab.load("about:blank")
    set_viewport(tab, viewport)
    tab.load(url)


def scroll_to(tab: Tab, top: str) -> None:
    """Scroll to a height given as a JavaScript expression, so that it is worked out on the page as it stands."""
    tab.js(f"scrollTo(0, {top})")


def scroll_into_view(tab: Tab, selector: str, block: str = "center", index: int = 0) -> None:
    ask(tab, "(selector, index, block) => document.querySelectorAll(selector)[index].scrollIntoView({block, behavior: 'instant'})",
        selector, index, block)


def press(tab: Tab, selector: str, touch: bool = False) -> bool:
    """What a mouse or a finger does at the element's centre, and whether the element is what it reached there."""
    centre = ask(tab, POINTER_AT_CENTRE, selector)
    x, y = centre["x"], centre["y"]
    if touch:
        tab.send("Input.dispatchTouchEvent", type="touchStart", touchPoints=[{"x": x, "y": y}])
        tab.send("Input.dispatchTouchEvent", type="touchEnd", touchPoints=[])
    else:
        for kind, button in (("mouseMoved", "none"), ("mousePressed", "left"), ("mouseReleased", "left")):
            tab.send("Input.dispatchMouseEvent", type=kind, x=x, y=y, button=button, clickCount=1)
    return centre["reached"]


def press_key(tab: Tab, name: str) -> None:
    """Tab or Enter. Enter carries the text a real one does: without it Chrome does not activate a focused control."""
    code, text = {"Tab": (9, {}), "Enter": (13, {"text": "\r"})}[name]
    tab.send("Input.dispatchKeyEvent", type="keyDown", key=name, code=name, windowsVirtualKeyCode=code, **text)
    tab.send("Input.dispatchKeyEvent", type="keyUp", key=name, code=name, windowsVirtualKeyCode=code)


def set_media(tab: Tab, media: str = "", reduced_motion: bool = False) -> None:
    """Always both, and always said: a call that names one resets the other, and with no motion preference given the page
    would take this machine's own, so a Mac set to reduce motion would see no scene play."""
    preference = "reduce" if reduced_motion else "no-preference"
    tab.send("Emulation.setEmulatedMedia", media=media, features=[{"name": "prefers-reduced-motion", "value": preference}])


# Each change to the browser that outlives a page is undone on the way out, however the probe leaves: the probes share one
# browser, and a throttle left on by one that threw would fail the next for a reason that is not the site's.

@contextmanager
def emulated_media(tab: Tab, media: str = "", reduced_motion: bool = False) -> Iterator[None]:
    set_media(tab, media, reduced_motion)
    try:
        yield
    finally:
        set_media(tab)


@contextmanager
def page_script(tab: Tab, source: str) -> Iterator[None]:
    """A script that runs in every page opened meanwhile, before the page's own."""
    identifier = tab.send("Page.addScriptToEvaluateOnNewDocument", source=source)["identifier"]
    try:
        yield
    finally:
        tab.send("Page.removeScriptToEvaluateOnNewDocument", identifier=identifier)


@contextmanager
def throttled(tab: Tab, link: Link, cpu_slowdown: int) -> Iterator[None]:
    def apply(limit: Link, rate: int) -> None:
        tab.send("Network.emulateNetworkConditions", offline=False, **limit.parameters())
        tab.send("Emulation.setCPUThrottlingRate", rate=rate)
    apply(link, cpu_slowdown)
    try:
        yield
    finally:
        apply(UNTHROTTLED, 1)


@contextmanager
def first_visit(tab: Tab) -> Iterator[None]:
    """No HTTP cache and no worker: what a visitor who has never been here is sent."""
    tab.send("Network.setCacheDisabled", cacheDisabled=True)
    tab.send("Network.setBypassServiceWorker", bypass=True)
    try:
        yield
    finally:
        tab.send("Network.setCacheDisabled", cacheDisabled=False)
        tab.send("Network.setBypassServiceWorker", bypass=False)


@contextmanager
def blocked(tab: Tab, *patterns: str) -> Iterator[None]:
    tab.send("Network.setBlockedURLs", urls=list(patterns))
    try:
        yield
    finally:
        tab.send("Network.setBlockedURLs", urls=[])


@contextmanager
def browser() -> Iterator[Tab]:
    """Headless Chrome on a profile of its own, gone when the block is left, whatever left it."""
    # Chrome's helpers can still be writing to the profile as it exits; a file left in a temporary directory fails no run
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
        process, _, socket_url = settle.chrome(profile)
        try:
            tab = settle.Tab(socket_url)
            set_media(tab)
            yield tab
        finally:
            process.terminate()
            process.wait()


# ---- the probes ---------------------------------------------------------------------------------------------------

def paint(tab: Tab, site: Site) -> None:
    """First paint, on Lighthouse's presets as DevTools applies them: the statement and its links stand before the scene
    does, the largest contentful paint is within its bound on a desktop, and nothing shifts.

    The slow phone's time is recorded and not judged: it is this machine's, slowed, and varies from run to run."""
    profiles = (("desktop 10 Mbit/s, 40 ms", DESKTOP, Link(10e6, 10e6, 40), 1, LCP_BOUND_MS),
                ("slow 4G 1.47 Mbit/s, 562 ms, CPU 4x", PHONE, Link(1.47e6, 1.47e6, 562), 4, None))
    with first_visit(tab), page_script(tab, PAINT_OBSERVER):
        for door in FRONT_DOORS:
            for profile, viewport, link, cpu_slowdown, bound_ms in profiles:
                tab.load("about:blank")
                set_viewport(tab, viewport)
                with throttled(tab, link, cpu_slowdown):
                    # navigate, not load: load() returns at the load event, and the question is what stands at first paint
                    tab.send("Page.navigate", url=site.origin + door.path)
                    painted = wait_until(tab, "!!window.__paint && __paint.lcp.length > 0", 10)
                    stands = painted and ask(tab, STATEMENT_STANDS)
                    time.sleep(5)   # long enough for a later, larger paint and for a late shift to be counted
                    seen = tab.js("window.__paint") if painted else None
                if not seen:
                    site.report.record("paint", False, page=door.path, profile=profile, statement_at_first_paint=None, lcp_ms=None)
                    continue
                largest = seen["lcp"][-1]   # the browser reports each larger paint as it comes: the last is the largest
                site.report.record("paint", stands and (bound_ms is None or largest["t"] <= bound_ms) and seen["cls"] <= CLS_BOUND,
                                   page=door.path, profile=profile, statement_at_first_paint=stands, lcp_ms=largest["t"],
                                   lcp_element=largest["el"], cls=round(seen["cls"], 4))


def opening(tab: Tab, site: Site) -> None:
    """The frame shown before the scene plays is its first, and the one shown when it will not play its last, each in the
    composition the page's language and window take. Until 2026-11-25 the last stood in both places, so the film's ending
    showed before its opening."""
    with page_script(tab, PLAY_NEVER_SETTLES):
        for door in FRONT_DOORS:
            for device, viewport in DEVICES:
                open_page(tab, viewport, site.origin + door.path)
                time.sleep(INPUT_PAUSE)
                waits_on = tab.js(POSTER)
                wait_until(tab, IS_STILL, PLAY_LIMIT)   # the page gives up on a scene that never starts
                stands_on, scene = tab.js(POSTER), f"scene-{door.lang}-{device}"
                site.report.record("opening", waits_on == f"{scene}-open.jpg" and stands_on == f"{scene}.jpg",
                                   page=door.path, device=device, waits_on=waits_on, stands_on=stands_on)


def control_is(seen: dict[str, Any], state: str, label: str | None, paused: bool) -> bool:
    """The scene's control is on show, says this, and the page and the film are in the state it names."""
    return seen["shown"] and (seen["state"], seen["label"], seen["paused"]) == (state, label, paused)


def stop(tab: Tab, site: Site) -> None:
    """The scene can be stopped where it plays (WCAG 2.2, 2.2.2: it starts by itself and runs 11 s).

    Its one control is on show while it plays and says what a press does. A keyboard reaches it by Tab; Enter stops the
    scene and Enter again plays it, the focus still on it; a pointer does the same. Once the scene has ended by itself the
    control offers it again. A scene that has not started is stopped too, and one held back for a visitor who asked for
    less motion is offered. Until the review of 2026-12-01 the control was hidden while the film played."""
    for door in FRONT_DOORS:
        # "Replay" in the page's language, from the page as built: once its script has run the button says something else
        source = (site.dist / door.path.strip("/") / "index.html").read_text(encoding="utf-8")
        replay_button = re.search(r'<button id="replay"[^>]*>([^<]+)<', source)
        if not replay_button:
            raise NotMeasured(f"{door.path} has no #replay button to read")
        for device, viewport in DEVICES:
            _stop_while_it_plays(tab, site, door, device, viewport, replay_button[1])
        _stop_before_it_starts(tab, site, door)
        _stop_with_less_motion(tab, site, door, replay_button[1])


def _control_labels(tab: Tab) -> tuple[str | None, str | None]:
    """What the control says to stop the scene, and to play it for the first time."""
    stop_label, play_label = tab.js("(({stop, play}) => [stop || null, play || null])(document.getElementById('replay').dataset)")
    return stop_label, play_label


def _stop_while_it_plays(tab: Tab, site: Site, door: FrontDoor, device: str, viewport: Viewport, replay_label: str) -> None:
    control = lambda: ask(tab, SCENE_CONTROL)
    touch = viewport.mobile
    open_page(tab, viewport, site.origin + door.path)
    wait_until(tab, SCENE_PLAYS, PLAY_LIMIT)
    stop_label, _ = _control_labels(tab)
    playing, tab_stops = control(), 0
    while tab_stops < MAX_TAB_STOPS and not control()["held"]:
        press_key(tab, "Tab")
        tab_stops += 1
    if tab_stops == MAX_TAB_STOPS or not control_is(playing, "film", stop_label, False):
        # stop here: Enter on whatever else holds the focus would leave the page, and every reading after it be of another
        site.report.record("stop", False, page=door.path, device=device, while_it_plays=playing, tabs_to_it=None)
        return

    press_key(tab, "Enter")
    time.sleep(INPUT_PAUSE)
    entered = control()
    press_key(tab, "Enter")
    wait_until(tab, SCENE_PLAYS, PLAY_LIMIT)
    entered_again = control()

    reached = press(tab, "#replay", touch)
    time.sleep(INPUT_PAUSE)
    pressed = control()
    press(tab, "#replay", touch)
    wait_until(tab, SCENE_PLAYS, PLAY_LIMIT)

    # its end is reached by itself, from close by: eleven seconds more would show nothing else
    tab.js("(film => { film.currentTime = film.duration - 0.4; })(document.getElementById('film'))")
    wait_until(tab, IS_STILL, PLAY_LIMIT)
    ended = control()
    press(tab, "#replay", touch)
    wait_until(tab, SCENE_PLAYS, PLAY_LIMIT)
    replayed = control()

    passed = (bool(stop_label) and reached
              and control_is(entered, "still", replay_label, True) and entered["held"]
              and control_is(entered_again, "film", stop_label, False) and entered_again["held"]
              and control_is(pressed, "still", replay_label, True)
              and control_is(ended, "still", replay_label, True)
              and control_is(replayed, "film", stop_label, False))
    site.report.record("stop", passed, page=door.path, device=device, while_it_plays=playing, tabs_to_it=tab_stops, enter=entered,
                       enter_again=entered_again, pointer_reaches_it=reached, pressed=pressed, ended_by_itself=ended, pressed_again=replayed)


def _stop_before_it_starts(tab: Tab, site: Site, door: FrontDoor) -> None:
    with page_script(tab, PLAY_NEVER_SETTLES):
        open_page(tab, DESKTOP, site.origin + door.path)
        time.sleep(INPUT_PAUSE)
        stop_label, play_label = _control_labels(tab)
        waiting = ask(tab, SCENE_CONTROL)
        reached = press(tab, "#replay")
        time.sleep(INPUT_PAUSE)
        stopped = ask(tab, SCENE_CONTROL)
    # it has not played here, so what it offers is to play it, not to replay it
    site.report.record("stop", bool(stop_label) and reached and control_is(waiting, "film", stop_label, True)
                       and control_is(stopped, "still", play_label, True),
                       page=door.path, case="before it starts", waiting=waiting, pressed=stopped)


def _stop_with_less_motion(tab: Tab, site: Site, door: FrontDoor, replay_label: str) -> None:
    with emulated_media(tab, reduced_motion=True):
        open_page(tab, DESKTOP, site.origin + door.path)
        time.sleep(INPUT_PAUSE)
        stop_label, play_label = _control_labels(tab)
        at_rest = ask(tab, SCENE_CONTROL)
        press(tab, "#replay")
        wait_until(tab, SCENE_PLAYS, PLAY_LIMIT)
        played = ask(tab, SCENE_CONTROL)
        press(tab, "#replay")
        time.sleep(INPUT_PAUSE)
        stopped = ask(tab, SCENE_CONTROL)
    site.report.record("stop", bool(stop_label) and control_is(at_rest, "still", play_label, True)
                       and control_is(played, "film", stop_label, False) and control_is(stopped, "still", replay_label, True),
                       page=door.path, case="less motion asked for", at_rest=at_rest, played=played, pressed=stopped)


def route(tab: Tab, site: Site) -> None:
    """*Explore our work*, pressed while the scene plays, brings the principle in under the header and, the scene out of
    view, stops it. Pressed early and late: a scene about to start and one well under way stop by different paths."""
    for door in FRONT_DOORS:
        for device, viewport in DEVICES:
            for pressed_at in (0.3, 5):
                open_page(tab, viewport, site.origin + door.path)
                time.sleep(pressed_at)
                reached = press(tab, ".landing .solid", viewport.mobile)
                time.sleep(0.7)
                first, state = ask(tab, FIRST_SECTION_UNDER_HEADER), tab.js(STATE)
                site.report.record("route", reached and first == "principle" and state == "still",
                                   page=door.path, device=device, pressed_at=pressed_at, hit=reached, first=first, state=state)


def read(tab: Tab, site: Site) -> None:
    """The scene plays on while any of it is in view, and stops once it is not; under it the principle, each system and the
    invitation stand on paper with no film behind them, each heading, paragraph and route on show and what a pointer
    reaches. (From 2026-12-01 to 2026-12-03 the principle and the invitation stood on Nightfall's night.)"""
    for door in FRONT_DOORS:
        for device, viewport in DEVICES:
            open_page(tab, viewport, site.origin + door.path)
            time.sleep(1.5)
            scroll_to(tab, "innerHeight / 2")
            time.sleep(0.6)
            plays_in_view = tab.js(f"{STATE} === 'film' && !document.getElementById('film').paused")
            missing: list[str] = []
            for index, section in enumerate(tab.js("[...document.querySelectorAll('.paper > section')].map(section => section.id)")):
                ask(tab, SCROLL_TO_SECTION, index)
                time.sleep(LAYOUT_PAUSE * 2)
                under = ask(tab, SECTION_GROUND, section)
                for selector in (f"#{section} h2, #{section} h3", f"#{section} p", f"#{section} a.route"):
                    for part in range(ask(tab, "selector => document.querySelectorAll(selector).length", selector)):
                        scroll_into_view(tab, selector, index=part)
                        time.sleep(FRAME_PAUSE)
                        if not ask(tab, WORDS_ON_SHOW, selector, part):
                            missing.append(f"{selector} [{part}]")
                if under != {"ground": PAPER, "film": False}:
                    missing.append(f"#{section} stands on {under}")
            stopped = tab.js(f"{IS_STILL} && document.getElementById('film').paused")
            site.report.record("read", plays_in_view and stopped and not missing, page=door.path, device=device,
                               film_half_in_view_plays=plays_in_view, out_of_view_stopped=stopped, not_on_show=missing)


def _shows_enough_of_adii(shown: dict[str, float], phone: bool) -> bool:
    """A phone shows the Sign-off panel at a size that can be read; a wide window shows the whole frame, to a pixel."""
    if phone:
        return (shown["x0"] <= SIGN_OFF["x0"] and shown["x1"] >= SIGN_OFF["x1"]
                and shown["y0"] <= SIGN_OFF["y0"] and shown["y1"] >= SIGN_OFF["y1"]
                and shown["css_per_px"] * SIGN_OFF_LINE_PX >= READABLE_LINE_PX)
    return shown["x0"] <= 1 and shown["y0"] <= 1 and shown["x1"] >= FRAME_WIDTH - 1 and shown["y1"] >= FRAME_HEIGHT - 1


def plates(tab: Tab, site: Site) -> None:
    """Each system's picture is there once the visitor reaches it, a pointer on it opens the room its row's route names,
    and ADII's shows what can be read at its size (the owner, 2026-12-03). SijilOS has no picture."""
    for door in FRONT_DOORS:
        for device, viewport in DEVICES:
            for system in ("adii", "awc-os", "cythercad", "hidaa"):
                open_page(tab, viewport, f"{site.origin}{door.path}#{system}")
                time.sleep(INPUT_PAUSE)
                loaded = f"({PLATE_LOADED})({json.dumps(system)})"
                exists = ask(tab, "selector => !!document.querySelector(selector)", f"#{system} .plate div")
                shown = reached = False
                if exists:
                    scroll_into_view(tab, f"#{system} .plate div")   # its picture loads when it is near, so bring it near
                    shown = wait_until(tab, loaded, 5)
                expected = ask(tab, "selector => document.querySelector(selector).pathname", f"#{system} a.route")
                if system == "adii" and shown:
                    region = ask(tab, ADII_FRAME_SHOWN)
                    site.report.record("plates", _shows_enough_of_adii(region, viewport.mobile), page=door.path, device=device,
                                       system="adii, what shows", source_region=region)
                if exists:
                    reached = press(tab, f"#{system} .plate a", viewport.mobile)
                    wait_for_path(tab, expected)
                opened = tab.js(PATH)
                site.report.record("plates", shown and reached and opened == expected, page=door.path, device=device, system=system,
                                   shown=shown, pointer_on_it=reached, opened=opened, route=expected)


def anchor(tab: Tab, site: Site) -> None:
    """An address naming a section opens on it, its heading clear of the header and the scene still; and so does the
    address changing on a page already open, which the browser scrolls by itself and no script sees."""
    for door in FRONT_DOORS:
        for viewport in (DESKTOP, PHONE):
            for fragment in ("principle", "cythercad", "sijilos", "hidaa", "adii", "awc-os"):
                open_page(tab, viewport, f"{site.origin}{door.path}#{fragment}")
                time.sleep(INPUT_PAUSE)
                first = ask(tab, FIRST_SECTION_UNDER_HEADER)
                site.report.record("anchor", first == fragment and tab.js(IS_STILL), page=door.path, frag=fragment,
                                   width=viewport.width, first=first)
            tab.js("location.hash = '#adii'")
            time.sleep(INPUT_PAUSE)
            first = ask(tab, FIRST_SECTION_UNDER_HEADER)
            site.report.record("anchor", first == "adii", page=door.path, frag="adii, the address changed in place",
                               width=viewport.width, first=first)


def bar(tab: Tab, site: Site) -> None:
    """At the top, at every section and at the foot, *Talk to us* is what a pointer reaches; pressed, it opens the contact page."""
    for door in FRONT_DOORS:
        for device, viewport in DEVICES:
            open_page(tab, viewport, f"{site.origin}{door.path}#principle")
            sections = tab.js("document.querySelectorAll('.paper > section').length")
            covered: list[str | int] = []
            for moment in ("top", *range(sections), "foot"):
                if moment == "top":
                    scroll_to(tab, "0")
                elif moment == "foot":
                    scroll_to(tab, PAGE_FOOT)
                else:
                    ask(tab, SCROLL_TO_SECTION, moment)
                time.sleep(LAYOUT_PAUSE)
                if not ask(tab, POINTER_AT_CENTRE, ".talk")["reached"]:
                    covered.append(moment)
            ask(tab, SCROLL_TO_SECTION, sections // 2)   # pressed from the middle of the page, where a visitor decides
            time.sleep(LAYOUT_PAUSE)
            press(tab, ".talk", viewport.mobile)
            arrived = wait_for_path(tab, door.contact)
            site.report.record("bar", not covered and arrived, page=door.path, device=device, moments=sections + 2,
                               covered_at=covered, opened=tab.js(PATH))


def _header_leads_to(page: str) -> list[str]:
    """Where *What we build*, *About* and *Talk to us* go from a page: the same three, in its own language."""
    root = "/ar/" if page.startswith("ar/") else "/"
    # the Arabic pages stand together in ar/; the English brief and About are in pages/, and the contact page at the root
    shelf = root if root == "/ar/" else "/pages/"
    return [f"{shelf}brief.html", f"{shelf}about.html", f"{root}contact.html"]


def navigable_pages() -> list[str]:
    """The pages the site declares it serves (deploy.paths) but the 404, which is in both languages and has a header of its own."""
    declared = (REPOSITORY / "deploy.paths").read_text(encoding="utf-8").split()
    return [path for path in declared if path.endswith(".html") and path != "404.html"]


def nav(tab: Tab, site: Site) -> None:
    """On every page, at its top, halfway down and at its foot, the header's three links are what a pointer reaches and
    lead where they should; and pressed, on one page of each kind, they take the visitor there. Until 2026-11-07 only the
    front doors named a way to talk, and no header named the brief or About."""
    link = ".bar .side a:nth-child({})".format
    for viewport in (DESKTOP, PHONE, SMALL_PHONE):
        for page in navigable_pages():
            path = "/" + page.removesuffix("index.html")
            open_page(tab, viewport, site.origin + path)
            time.sleep(INPUT_PAUSE)
            if tab.js("document.querySelectorAll('.bar .side a').length") < 3:
                site.report.record("nav", False, page=path, width=viewport.width,
                                   links=tab.js("[...document.querySelectorAll('header a')].map(link => link.textContent.trim())"))
                continue
            covered = []
            for place, top in (("top", "0"), ("half", f"{PAGE_FOOT} / 2"), ("foot", PAGE_FOOT)):
                scroll_to(tab, top)
                time.sleep(LAYOUT_PAUSE * 2)
                covered += [f"{place}:{number}" for number in range(3) if not ask(tab, POINTER_AT_CENTRE, link(number + 1))["reached"]]
            leads = [ask(tab, "selector => document.querySelector(selector).pathname", link(number + 1)) for number in range(3)]
            site.report.record("nav", not covered and leads == _header_leads_to(page), page=path, width=viewport.width,
                               covered=covered, leads=leads)
        for path in ("/", "/pages/about.html", "/ar/cythercad.html"):   # a front door, an English page and an Arabic room
            for number, expected in enumerate(_header_leads_to(path.lstrip("/"))):
                open_page(tab, viewport, site.origin + path)
                time.sleep(INPUT_PAUSE)
                if not ask(tab, "selector => !!document.querySelector(selector)", link(number + 1)):
                    site.report.record("nav", False, page=path, width=viewport.width, pressed=number, missing="no such link in a header")
                    continue
                press(tab, link(number + 1), viewport.mobile)
                arrived = wait_for_path(tab, expected)
                site.report.record("nav", arrived, page=path, width=viewport.width, pressed=number, opened=tab.js(PATH))


def brightness_step(tab: Tab, row: int) -> float:
    """The largest change in mean brightness between neighbouring rows of the window within 10 device px of a row. A line is
    a step; the paper and the film's shadow on it change by less than one can see. Means, because a row of a film is noisy."""
    shot = tab.send("Page.captureScreenshot", format="png", optimizeForSpeed=True)["data"]
    width, height, samples = ink.pixels(base64.b64decode(shot))
    stride = width * 3
    first, last = max(0, row - 10), min(height - 1, row + 10)
    if first >= last:
        raise NotMeasured(f"row {row} is not in a window {height} px tall")
    means = [sum(samples[y * stride:(y + 1) * stride]) / stride for y in range(first, last + 1)]
    return round(max(abs(below - above) for above, below in zip(means, means[1:])), 2)


def edges(tab: Tab, site: Site) -> None:
    """The opening's foot meets the page under it with no line, no line stands over a system's row or the invitation (since
    2026-12-07: a hairline stood over each), and the footer's paper is unbroken. The one line meant to be there is the footer's."""
    for door in FRONT_DOORS:
        for device, viewport in DEVICES:
            open_page(tab, viewport, f"{site.origin}{door.path}#principle")
            scroll_to(tab, "Math.round(innerHeight * 0.4)")   # the opening's foot well inside the window, clear of the header
            time.sleep(0.6)
            seam = tab.js("Math.round(document.querySelector('.stage').getBoundingClientRect().bottom)")
            opening_step = brightness_step(tab, seam * viewport.pixel_ratio)
            scroll_to(tab, PAGE_FOOT)
            time.sleep(LANDING_PAUSE)
            footer_top = tab.js("Math.round(document.querySelector('body>footer').getBoundingClientRect().top)")
            footer_step = brightness_step(tab, (footer_top + 14) * viewport.pixel_ratio)   # under its own line and above its words
            row_steps = []
            for index in range(tab.js("document.querySelectorAll('.system, #talk').length")):
                top = ask(tab, ROW_TOP_AT_MIDDLE, index)
                time.sleep(LAYOUT_PAUSE * 2)
                row_steps.append(brightness_step(tab, top * viewport.pixel_ratio))
            ground = tab.js("getComputedStyle(document.querySelector('body>footer')).backgroundColor")
            unbroken = max(opening_step, footer_step, *row_steps) <= EDGE_LEVELS
            site.report.record("edges", unbroken and ground == PAPER, page=door.path, device=device, across_the_opening_s_foot=opening_step,
                               footer_paper=footer_step, across_each_row_s_top=row_steps, ground=ground, bound=EDGE_LEVELS)


def contact(tab: Tab, site: Site) -> None:
    """A draft of nothing opens nothing and asks again, at the question it takes the visitor to and in view there; a draft
    says what should be happening, since where no app answers mailto: nothing else shows; and one too long for webmail drops
    those links and keeps the copy (the audit of 2026-11-05)."""
    webmail = "[...document.querySelectorAll('.webmail')]"
    write = lambda: (scroll_into_view(tab, "#write"), press(tab, "#write"), time.sleep(INPUT_PAUSE))
    with page_script(tab, MAILTO_GUARD):
        for page in ("contact.html", "ar/contact.html"):
            open_page(tab, DESKTOP, f"{site.origin}/{page}")
            write()
            asked, opened, focus = tab.js("[document.getElementById('error').textContent, window.__opened, document.activeElement.id]")
            in_view = ask(tab, ERROR_IN_VIEW)
            marked = tab.js("document.activeElement.getAttribute('aria-invalid')") == "true"
            site.report.record("contact", asked and in_view and opened is False and focus == "system" and marked, page=page,
                               blank_opened=opened, said=asked, in_view=in_view, focus=focus)

            tab.send("Input.insertText", text="a payments ledger")   # into the first question, where the focus was taken
            time.sleep(LAYOUT_PAUSE)
            cleared = tab.js("!document.getElementById('error').textContent && !document.activeElement.hasAttribute('aria-invalid')")
            site.report.record("contact", cleared, page=page, answered="what was wrong is no longer said")

            write()
            said, opened = tab.js("[document.getElementById('status').textContent, window.__opened]")
            links = tab.js("[...document.querySelectorAll('#gmail, #outlook, #outlook-live')]"
                           ".map(a => [a.href.split('?')[0], a.target, a.rel, a.href.includes('payments%20ledger')])")
            offered = tab.js(f"{webmail}.every(element => !element.hidden)")
            carried = len(links) == 3 and all(link[1:] == ["_blank", "noopener", True] for link in links)
            site.report.record("contact", opened is True and said and said != asked and offered and carried, page=page,
                               draft_opened=opened, status=said, webmail_shown=offered, links=[link[0] for link in links])

            tab.js("(field => { field.value = 'x'.repeat(8000); field.dispatchEvent(new Event('input', {bubbles: true})); })"
                   "(document.getElementById('never'))")
            dropped = tab.js(f"{webmail}.every(element => element.hidden && getComputedStyle(element).display === 'none')")
            site.report.record("contact", dropped, page=page, long_draft="the links to webmail give way; copy remains",
                               copy=tab.js("!document.getElementById('copy').hidden"))


def _overlap(a: Sequence[float] | None, b: Sequence[float] | None) -> bool:
    """Whether two boxes (left, top, right, bottom) share more than half a pixel, which is rounding and not a collision."""
    return bool(a and b) and a[0] < b[2] - 0.5 and b[0] < a[2] - 0.5 and a[1] < b[3] - 0.5 and b[1] < a[3] - 0.5


def _opening_defects(boxes: dict[str, Any], opened: dict[str, float], width: int, height: int) -> list[str]:
    """What is wrong with the first screen in one window, in words a person can act on."""
    stage, landing, controls, header, systems = (boxes[name] for name in ("stage", "landing", "controls", "header", "systems"))
    header_foot, heading_foot = opened["headerFoot"], opened["firstHeadingLineFoot"]
    words = [box for row in systems for box in row]
    defects = {
        f"{opened['stageFoot'] - header_foot:.0f} px of the stage under the header": opened["stageFoot"] > header_foot + 0.5,
        "the principle's label under the header": opened["labelTop"] < header_foot,
        # a shorter window cannot hold both, and there the header leaves with the page
        f"the first system's heading {heading_foot - height:.0f} px below the window the principle opens in":
            height > SHORT_WINDOW and heading_foot > height + 0.5,
        "statement cut": landing[1] < stage[1] or landing[3] > stage[3],
        "statement under the bar": _overlap(landing, header),
        "the scene's controls past the stage": controls[3] > stage[3] + 0.5,
        "the scene's controls on the statement": _overlap(controls, landing),
        "a system's words on each other": any(_overlap(a, b) for row in systems for i, a in enumerate(row) for b in row[i + 1:]),
        "a system's words past the window": any(box[0] < -0.5 or box[2] > width + 0.5 for box in words),
        f"sideways scroll {boxes['width']}": boxes["width"] > width,
    }
    return [defect for defect, found in defects.items() if found]


def layout(tab: Tab, site: Site) -> None:
    """In every window: the statement whole on its stage and clear of the header, the scene's controls inside the stage and
    clear of the statement, each system's words clear of each other, and no sideways scroll. Opened on the principle, none
    of the stage under the header and the first system's heading in the window with it (since 2026-12-07; the principle had a
    screen to itself). Opened on a row or the invitation, the section before it has left the window: on the first build of
    the floating header a phone kept a cut line of the row before in the 8 px above it."""
    for door in FRONT_DOORS:
        for width, height in LAYOUT_WINDOWS:
            viewport = Viewport(width, height)
            open_page(tab, viewport, f"{site.origin}{door.path}#principle")   # an address past the scene: it stands still
            time.sleep(LAYOUT_PAUSE)
            opened = ask(tab, OPENED_ON_PRINCIPLE)
            scroll_to(tab, "0")
            time.sleep(LAYOUT_PAUSE)
            defects = _opening_defects(ask(tab, OPENING_BOXES), opened, width, height)
            for fragment in ("cythercad", "adii", "awc-os", "talk"):   # after the list's title, after a row (twice), after the last row
                open_page(tab, viewport, f"{site.origin}{door.path}#{fragment}")
                time.sleep(LAYOUT_PAUSE)
                arrived = ask(tab, ARRIVED_AT_HASH)
                if arrived["canScroll"] and arrived["before"] > 0.5:   # a page at its end can bring its last section no higher
                    defects.append(f"#{fragment}: {arrived['before']:.0f} px of the words before it left in the window")
                if arrived["first"] < arrived["headerFoot"]:
                    defects.append(f"#{fragment}: its first words under the header")
            site.report.record("layout", not defects, page=door.path, window=f"{width}x{height}", defects=sorted(defects))


class DarkestFrame(NamedTuple):
    """A composition of the scene, each cell the luminance of the darkest pixel it holds at any moment."""
    width: int
    height: int
    columns: int
    cells: list[float]


CELL = 4   # px of the frame to a cell's side: small enough to follow the disc's edge, and a sixteenth of the pixels to search


def darkest_frame(dist: Path, composition: str) -> DarkestFrame:
    """The darkest each pixel of a composition ever is, over the film's every frame and its two stills."""
    source = dist / "film" / f"scene-{composition}"
    try:
        size = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0",
                               f"{source}.mp4"], capture_output=True, text=True, check=True).stdout
        width, height = map(int, size.split(","))
        with tempfile.TemporaryDirectory() as scratch:
            # ffmpeg keeps the brightest over time (lagfun, no decay) and not the darkest: negate, keep, and negate back. The
            # stills are then laid over it, the darker of the two winning. -update writes every frame to one file: the last.
            still = f"scale={width}:{height}:flags=area,format=gbrp"
            graph = (f"[0]format=gbrp,negate,lagfun=decay=1,negate[film];[1]{still}[open];[2]{still}[end];"
                     "[film][open]blend=all_mode=darken[both];[both][end]blend=all_mode=darken,format=rgb24")
            target = Path(scratch, "darkest.ppm")
            subprocess.run(["ffmpeg", "-v", "error", "-i", f"{source}.mp4", "-i", f"{source}-open.jpg", "-i", f"{source}.jpg",
                            "-filter_complex", graph, "-update", "1", str(target)], capture_output=True, text=True, check=True)
            samples = target.read_bytes().split(b"\n", 3)[3]   # a PPM's header is three lines
    except subprocess.CalledProcessError as failed:
        raise NotMeasured(f"{failed.cmd[0]} could not read film/scene-{composition}: {failed.stderr.strip()}") from failed

    # one table for the three channels: each is linearised alike and then weighed, and a table is what makes this seconds
    linear = [ink.lum((value, 0, 0)) / 0.2126 for value in range(256)]
    red, green, blue = ([weight * value for value in linear] for weight in (0.2126, 0.7152, 0.0722))
    columns = -(-width // CELL)
    cells = [1.0] * (columns * -(-height // CELL))
    for y in range(height):
        row, start = (y // CELL) * columns, y * width * 3
        for x in range(width):
            at = start + 3 * x
            luminance = red[samples[at]] + green[samples[at + 1]] + blue[samples[at + 2]]
            cell = row + x // CELL
            if luminance < cells[cell]:
                cells[cell] = luminance
    return DarkestFrame(width, height, columns, cells)


def least_contrast(frame: DarkestFrame, page: dict[str, Any]) -> tuple[float, str]:
    """The lowest contrast of any word on the darkest ground under its boxes, and which word: the frame laid in the scene's
    box as object-fit: cover lays it, at its object-position, and seen only inside the box and the stage."""
    left, top, box_width, box_height = page["scene"]
    scale = max(box_width / frame.width, box_height / frame.height)
    frame_left = left + (box_width - frame.width * scale) * page["position"][0]
    frame_top = top + (box_height - frame.height * scale) * page["position"][1]
    stage_left, stage_top, stage_right, stage_bottom = page["stage"]
    seen_left, seen_top = max(left, stage_left), max(top, stage_top)
    seen_right, seen_bottom = min(left + box_width, stage_right), min(top + box_height, stage_bottom)
    rows = len(frame.cells) // frame.columns

    def cells_across(start: float, end: float, origin: float, count: int) -> range:
        return range(max(0, int((start - origin) / scale / CELL)), min(count - 1, int((end - origin) / scale / CELL)) + 1)

    lowest = (99.0, "")   # above the 21:1 that is the most there can be: no word over the scene at all
    for word in page["words"]:
        ink_luminance = ink.lum([float(channel) for channel in re.findall(r"[\d.]+", word["colour"])[:3]])
        for x0, y0, x1, y1 in word["boxes"]:
            x0, y0, x1, y1 = max(x0, seen_left), max(y0, seen_top), min(x1, seen_right), min(y1, seen_bottom)
            if x1 <= x0 or y1 <= y0:
                continue   # none of the scene is under this line
            across = cells_across(x0, x1, frame_left, frame.columns)
            ground = min(frame.cells[r * frame.columns + c] for r in cells_across(y0, y1, frame_top, rows) for c in across)
            lighter, darker = max(ground, ink_luminance), min(ground, ink_luminance)
            lowest = min(lowest, ((lighter + 0.05) / (darker + 0.05), word["name"]))
    return lowest


def clear(tab: Tab, site: Site) -> None:
    """The opening's words stand clear of the scene in every window, 320 to 2560 px wide and 256 to 1472 tall: no word's box
    over a pixel that is, at any moment, too dark for its ink.

    A box is coarser than a glyph, so this errs towards failing; tools/probe-ink.py measures the glyphs, at its windows. Until
    2026-12-07 the scene was as tall as its stage whatever the window's shape, and in one near square it ran under the words
    (*Talk to us* 4.04:1 at 720 by 800, the statement 1.41:1 at 480 by 320): no window the ink probe measured was one."""
    missing = [tool for tool in ("ffprobe", "ffmpeg") if not shutil.which(tool)]
    if missing:
        raise NotMeasured(f"{' and '.join(missing)} not found: they read the scene's frames")
    frames = {f"{door.lang}-{device}": darkest_frame(site.dist, f"{door.lang}-{device}") for door in FRONT_DOORS for device, _ in DEVICES}
    for door in FRONT_DOORS:
        with emulated_media(tab, reduced_motion=True):   # the still, laid out as the film is, with no film to fetch at each size
            open_page(tab, DESKTOP, site.origin + door.path)
            if not wait_until(tab, "document.fonts.status === 'loaded'", 10):
                raise NotMeasured(f"{door.path}: its faces did not load, and the fallback's words stand elsewhere")
            failing, windows = [], 0
            for width in range(320, 2600, 40):
                for height in range(256, 1480, 64):
                    set_viewport(tab, Viewport(width, height))   # resized, not reloaded: 2,280 windows are measured
                    ask(tab, TWO_FRAMES)                         # one to lay it out and one to know that it was
                    page = ask(tab, WORDS_OVER_SCENE)
                    contrast, word = least_contrast(frames[f"{door.lang}-{'phone' if page['upright'] else 'desktop'}"], page)
                    windows += 1
                    if contrast < TEXT_CONTRAST:
                        failing.append(f"{width}x{height} {word} {contrast:.2f}")
        site.report.record("clear", not failing, page=door.path, windows=windows, failing=len(failing), first=failing[:8])


def lines(tab: Tab, site: Site) -> None:
    """On every page a link with words of its sentence beside it is told from them by a line, never by colour alone. Until
    the review of 2026-12-01 the seven published sources in each of HIDĀ's rooms had the ink of the words round them and no line."""
    for page in site.pages:
        past_the_scene = "#principle" if page in ("index.html", "ar/index.html") else ""   # so that no film starts under the reading
        open_page(tab, DESKTOP, f"{site.origin}/{page}{past_the_scene}")
        time.sleep(LAYOUT_PAUSE)
        links = ask(tab, SENTENCE_LINKS)
        unmarked = [link for link in links if link[1] is None or link[1] < LINE_CONTRAST]
        site.report.record("lines", not unmarked, page=page, links_in_sentences=len(links), no_line_of_3_to_1=unmarked[:8])


def skip(tab: Tab, site: Site) -> None:
    """On every page the first Tab is *Skip to content*, shown and what a pointer reaches; Enter gives the focus to the page's
    main, and the next Tab is in it, clear of the header (the review of 2026-12-02 counted five stops before what a page is for).

    The next stop's top is held to the window and not all of it: on a phone HIDĀ's is its 4:5 player, which the browser brings
    in with its foot on the window's, a fraction of a pixel past."""
    wording = {"ar": "انتقل إلى المحتوى"}
    for page in site.pages:
        for device, viewport in DEVICES:
            open_page(tab, viewport, f"{site.origin}/{page}")
            time.sleep(INPUT_PAUSE)
            press_key(tab, "Tab")
            first = ask(tab, FOCUSED)
            press_key(tab, "Enter")
            time.sleep(INPUT_PAUSE)
            landed = tab.js("document.activeElement.tagName.toLowerCase()")
            press_key(tab, "Tab")
            time.sleep(INPUT_PAUSE)
            following = ask(tab, FOCUSED)
            offered = (first["el"] == "a.skip" and first["text"] == wording.get(first["lang"], "Skip to content")
                       and first["shown"] and first["reached"])
            inside = landed == "main" and following["in_main"] and following["shown"] and following["reached"]
            site.report.record("skip", offered and inside, page=page, device=device, first=first, focus_after_enter=landed, next=following)


def texts(tab: Tab, site: Site) -> None:
    """In each room with a film or a recorded run, the link in the player's caption lands on the text's first words, clear of
    the header, its disclosure open. Arabic ADII's leads to the English room, where the run's text is."""
    link = "figcaption a"
    rooms = {"/adii/": "/adii/", "/awc-os/": "/awc-os/", "/hidaa/": "/hidaa/", "/ar/adii.html": "/adii/",
             "/ar/awc-os.html": "/ar/awc-os.html", "/ar/hidaa.html": "/ar/hidaa.html"}
    for room, text_is_on in rooms.items():
        for device, viewport in DEVICES:
            open_page(tab, viewport, site.origin + room)
            time.sleep(INPUT_PAUSE)
            if not ask(tab, "selector => !!document.querySelector(selector)", link):
                site.report.record("texts", False, page=room, device=device, link=None)
                continue
            scroll_into_view(tab, link)
            time.sleep(LAYOUT_PAUSE * 2)
            reached = press(tab, link, viewport.mobile)
            time.sleep(LANDING_PAUSE)
            landed = ask(tab, LANDED_ON, "#text")
            passed = (reached and landed["path"] == text_is_on and landed["hash"] == "#text"
                      and landed["open"] is not False   # null where the text is in no disclosure
                      and landed["clear"] and landed["reached"])
            site.report.record("texts", passed, page=room, device=device, pressed=reached, landed=landed)


def contents(tab: Tab, site: Site) -> None:
    """On the brief and its Arabic overview: each group's links stand together on one line (on the first build a phone kept the
    first beside the group's name and the rest under it), a Latin name in Arabic is not broken at its hyphen, and each link
    brings its section's heading in clear of the header. The overview's last opens the full brief, in English."""
    for device, viewport in DEVICES:
        for brief in ("/pages/brief.html", "/ar/brief.html"):
            open_page(tab, viewport, site.origin + brief)
            time.sleep(INPUT_PAUSE)
            sections = ask(tab, CONTENTS_IN_PAGE)
            if not sections:
                site.report.record("contents", False, page=brief, device=device, links=0)
                continue
            rows = ask(tab, LINES_PER_GROUP)
            site.report.record("contents", all(count == 1 for count in rows), page=brief, device=device, lines_per_group=rows)
            split = ask(tab, SPLIT_LATIN_NAMES)
            site.report.record("contents", not split, page=brief, device=device, names_split_across_lines=split)
            for section in sections:
                link = f".toc a[href='#{section}']"
                scroll_to(tab, "0")   # each from the top, as a visitor finds it
                scroll_into_view(tab, link, "nearest")
                time.sleep(LAYOUT_PAUSE)
                reached = press(tab, link, viewport.mobile)
                time.sleep(0.6)
                landed = ask(tab, LANDED_ON, f"#{section} h2")
                site.report.record("contents", reached and landed["hash"] == f"#{section}" and landed["clear"] and landed["reached"],
                                   page=brief, device=device, section=section, pressed=reached, landed=landed)
            full_brief = ask(tab, CONTENTS_AWAY)
            if full_brief:
                scroll_to(tab, "0")
                time.sleep(LAYOUT_PAUSE)
                reached = press(tab, f".toc a[href$='{full_brief.rsplit('/', 1)[-1]}']", viewport.mobile)
                arrived = wait_for_path(tab, full_brief)
                site.report.record("contents", reached and arrived, page=brief, device=device, section="the full brief",
                                   pressed=reached, opened=tab.js(PATH))


def targets(tab: Tab, site: Site) -> None:
    """Each link or control a pointer takes outside a sentence is at least 24 by 24 CSS px (WCAG 2.2, 2.5.8, which excepts
    the ones in a sentence)."""
    shared = ".top, .solid, .plain, body>footer a, .wordmark"
    front_door, room = f"{shared}, .route, .mail, .reel>div>*", f"{shared}, .toc a"
    pages = {"/#principle": front_door, "/ar/#principle": front_door} | dict.fromkeys(
        ("/contact.html", "/ar/contact.html", "/pages/brief.html", "/ar/brief.html", "/ar/privacy.html", "/ar/terms.html",
         "/pages/about.html", "/ar/about.html", "/adii/", "/ar/adii.html"), room)
    for viewport in (DESKTOP, PHONE):
        for page, selector in pages.items():
            open_page(tab, viewport, site.origin + page)
            small = ask(tab, TARGETS_UNDER_24, selector)
            site.report.record("targets", not small, page=page, width=viewport.width, below_24=small)


def arabic(tab: Tab, site: Site) -> None:
    """Arabic is never letter-spaced or upper-cased, on any page that sets it (spacing breaks the joins), and a block of it on
    a page in another language is in the Arabic face. Until the audit of 2026-10-29 the 404's Arabic sentence and links stood
    in a system face under a heading in the site's.

    Not held to the face, and in a system face today: an Arabic word inside an English page's sentence (the header's link to
    the other language among them), which alone would fetch the face there, and the table headings of Arabic ADII and HIDĀ."""
    for page in [*navigable_pages(), "404.html"]:
        open_page(tab, DESKTOP, f"{site.origin}/{page}")
        misset = ask(tab, ARABIC_MISSET)
        site.report.record("arabic", not misset, page=f"/{page}", wrong=misset)


def swap(tab: Tab, site: Site) -> None:
    """The header takes its rows from the first paint: at each width round where its words wrap it is as tall with the faces
    blocked, which is the fallback a cold first paint lays out in, as with them loaded. Until 2026-11-28 the narrower fallback
    kept one row 10 px further, and the face's arrival moved the whole page 35 px."""
    widths = range(380, 416)   # where the glass header wraps; 424 to 460 in the band of paper it was until 2026-12-01
    for path in ("/", "/ar/", "/contact.html", "/ar/contact.html"):
        def heights() -> list[int]:
            open_page(tab, Viewport(480, 800, 2, True), site.origin + path)
            tab.js("document.fonts.ready.then(() => 1)")
            measured = []
            for width in widths:
                set_viewport(tab, Viewport(width, 800, 2, True))
                time.sleep(FRAME_PAUSE)
                measured.append(ask(tab, HEADER_HEIGHT))
            return measured
        loaded = heights()
        with blocked(tab, "*.woff2"):
            fallback = heights()
        moved = {width: [a, b] for width, a, b in zip(widths, loaded, fallback) if a != b}
        site.report.record("swap", not moved, page=path, loaded_vs_fallback_px=moved)


def printed(tab: Tab, site: Site) -> None:
    """On paper a page is its words: no header, skip link, film or scene control, nothing fixed or sticky (a fixed element
    prints on every sheet, over the words: until 2026-12-06 the header and *Skip to content* did), its heading on show, and
    every word at 4.5:1 on white. Read under the print media type at a sheet's width, where a PDF's layers could not be."""
    for page in site.pages:
        open_page(tab, A4_PAGE, f"{site.origin}/{page}")
        with emulated_media(tab, media="print"):
            time.sleep(LAYOUT_PAUSE)
            seen = ask(tab, PRINTED_PAGE)
        site.report.record("print", not (seen["pinned"] or seen["furniture"] or seen["faint"]) and seen["heading"], page=page, **seen)


def lean(site: Site) -> None:
    """Asked to save data, on a connection the browser calls 2G, or on one it estimates under 1 Mbit/s, a front door fetches
    no film and no worker and stands on the scene's last frame. "3g", which Chrome reports on a loopback server, still plays it.

    A browser of its own for each: a worker one visit installed would answer the next."""
    links = (("Save-Data", "{saveData: true, effectiveType: '4g'}", False),
             ("2g", "{saveData: false, effectiveType: '2g'}", False),
             ("slow-2g", "{saveData: false, effectiveType: 'slow-2g'}", False),
             ("under 1 Mbit/s", "{saveData: false, effectiveType: '3g', downlink: 0.4}", False),
             ("3g", "{saveData: false, effectiveType: '3g'}", True),
             ("3g at 1.65 Mbit/s", "{saveData: false, effectiveType: '3g', downlink: 1.65}", True))
    for door in FRONT_DOORS:
        scene = f"scene-{door.lang}-desktop"
        for name, connection, plays in links:
            with browser() as tab, page_script(tab, f"Object.defineProperty(navigator, 'connection', {{get: () => ({connection})}});"):
                tab.requests = []
                open_page(tab, DESKTOP, site.origin + door.path)
                time.sleep(2.5)   # past the load, when the film and then the worker would have been asked for
                state = tab.js(STATE)
                films = [url for url in tab.requests if url.endswith(".mp4")]
                if plays:
                    right_film = any(url.endswith(f"/film/{scene}.mp4") for url in films)
                    site.report.record("lean", state == "film" and right_film, page=door.path, link=name, state=state, films=len(films))
                    continue
                workers = tab.js("navigator.serviceWorker.getRegistrations().then(found => found.length)")
                scroll_to(tab, PAGE_FOOT)   # the pictures load as they come near: count the whole page's bytes, not its top's
                time.sleep(0.5)
                still, received = tab.js(POSTER), ask(tab, BYTES_RECEIVED)
                site.report.record("lean", state == "still" and not films and not workers and still == f"{scene}.jpg" and received < LEAN_BYTES,
                                   page=door.path, link=name, state=state, films=len(films), workers=workers, still=still, bytes=received,
                                   label=tab.js("document.getElementById('replay').textContent"))


def slow(site: Site) -> None:
    """The same under real throttling, where Chrome itself names the link and calls even 50 kbit/s "3g": Slow 3G and 2G fetch
    no film, Slow 4G does, and the statement stands on all three. Both slower ones fetched it until 2026-11-06."""
    links = (("Slow 4G", Link(1.47e6, 675e3, 562), True),
             ("Slow 3G", Link(400e3, 400e3, 400, "cellular3g"), False),
             ("2G", Link(50e3, 20e3, 800, "cellular2g"), False))
    for door in FRONT_DOORS:
        for name, link, plays in links:
            with browser() as tab:
                set_viewport(tab, DESKTOP)
                tab.send("Network.setCacheDisabled", cacheDisabled=True)
                tab.send("Network.emulateNetworkConditions", offline=False, **link.parameters())
                tab.requests = []
                tab.send("Page.navigate", url=site.origin + door.path)
                wait_until(tab, "document.readyState === 'complete'", 60)   # a minute: 2G takes most of it
                time.sleep(3)
                films = sorted({url.rsplit("/", 1)[-1] for url in tab.requests if url.endswith(".mp4")})
                stands = tab.js("getComputedStyle(document.querySelector('.landing')).opacity === '1'")
                site.report.record("slow", stands and bool(films) == plays, page=door.path, link=name, statement=stands, films=films,
                                   chrome_reports=tab.js("[navigator.connection.effectiveType, navigator.connection.downlink]"))


# In the order they run. The first group shares one browser, as one visitor's visits would; the second opens its own.
SHARED_BROWSER: dict[str, Callable[[Tab, Site], None]] = {
    "paint": paint, "opening": opening, "stop": stop, "route": route, "read": read, "plates": plates, "anchor": anchor, "bar": bar,
    "nav": nav, "edges": edges, "contact": contact, "layout": layout, "clear": clear, "lines": lines, "skip": skip, "texts": texts,
    "contents": contents, "targets": targets, "arabic": arabic, "swap": swap, "print": printed,
}
OWN_BROWSER: dict[str, Callable[[Site], None]] = {"lean": lean, "slow": slow}
ALL_PROBES = (*SHARED_BROWSER, *OWN_BROWSER)


# ---- running them -------------------------------------------------------------------------------------------------

def attempt(site: Site, name: str, observe: Callable[[], None]) -> bool:
    """Run one probe; whether it ran to its end. This is the one place that catches everything, on purpose: a page script
    that throws or a dropped connection must cost that probe and not the twenty after it, and must never read as a pass."""
    try:
        observe()
        return True
    except (Exception, SystemExit) as reason:   # SystemExit: tools/probe-ink.py leaves by it at a picture it cannot read
        if not isinstance(reason, NotMeasured):
            traceback.print_exc()               # unforeseen, so where it happened matters; NotMeasured says all there is
        site.report.could_not_measure(name, reason)
        return False


def observe_site(site: Site, chosen: Sequence[str]) -> None:
    waiting = [name for name in SHARED_BROWSER if name in chosen]
    while waiting:   # a new browser after a probe that threw: the old one is in a state nobody chose
        with browser() as tab:
            while waiting:
                name = waiting.pop(0)
                if not attempt(site, name, lambda: SHARED_BROWSER[name](tab, site)):
                    break
    for name in OWN_BROWSER:
        if name in chosen:
            attempt(site, name, lambda: OWN_BROWSER[name](site))


def parse_arguments(arguments: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(prog="probe-arrival.py", description="The visitor's first screen, and every way on from it.",
                                     epilog=f"probes: {', '.join(ALL_PROBES)}")
    parser.add_argument("dist", type=Path, help="the built site (./deploy.sh writes dist/)")
    parser.add_argument("out", type=Path, help="where arrival.json is written")
    parser.add_argument("--only", default=",".join(ALL_PROBES), metavar="PROBE[,PROBE...]",
                        help="run these alone; the result then says so, and is no verdict on the whole")
    options = parser.parse_args(arguments)
    options.only = [name for name in options.only.split(",") if name]
    unknown = sorted(set(options.only) - set(ALL_PROBES))
    if unknown or not options.only:
        parser.error(f"--only: no such probe: {', '.join(unknown) or 'none was named'}")
    return options


def main() -> int:
    options = parse_arguments()
    dist = options.dist.resolve()
    try:   # before Chrome is opened: a wrong directory should cost a second and say what it is
        stamp = re.search(r'name="build-hash" content="(\w+)"', (dist / "index.html").read_text(encoding="utf-8"))
    except OSError as reason:
        print(f"probe-arrival: NOT MEASURED: {dist} is not a built site: {reason}", file=sys.stderr)
        return 2
    if not stamp:
        print(f"probe-arrival: NOT MEASURED: {dist}/index.html carries no build-hash", file=sys.stderr)
        return 2

    server = settle.serve(dist, 0)   # port 0: the system's choice, so that two runs at once do not meet
    site = Site(dist, f"http://127.0.0.1:{server.server_address[1]}", Report())
    try:
        observe_site(site, options.only)
    except (OSError, SystemExit) as reason:   # Chrome did not start, which attempt() is too late to see
        site.report.could_not_measure("browser", reason)
    finally:
        server.shutdown()

    report = site.report
    result = {"artifact_build": stamp[1], "result": report.verdict, "probes": [name for name in ALL_PROBES if name in options.only],
              "rows": report.rows}
    options.out.mkdir(parents=True, exist_ok=True)
    (options.out / "arrival.json").write_text(json.dumps(result, indent=1, ensure_ascii=False), encoding="utf-8")
    failed = sum(not row["pass"] and "not_measured" not in row for row in report.rows)
    print(f"{report.verdict}: build {stamp[1]}, {len(report.rows)} rows, {failed} failed, {len(report.unmeasured)} probes not measured"
          + ("" if len(options.only) == len(ALL_PROBES) else f" (only {', '.join(options.only)})"))
    return {"PASS": 0, "FAIL": 1, "NOT_MEASURED": 2}[report.verdict]


if __name__ == "__main__":
    sys.exit(main())
