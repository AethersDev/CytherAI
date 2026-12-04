#!/usr/bin/env python3
"""test-probes.py — the browser probes' own verdicts, against a page that is wrong (the audit of 2026-10-29: a probe that reads a
page can pass one it never measured).

No browser runs here. The probes are loaded as they stand in this tree; the tab they drive, the clock they wait by and the socket
module they import are the seams, and each is a fake of a few lines that answers the probe's own expressions.

  tools/probe-settle.py  a film that never settles by itself was settled by the probe's own scroll, and passed.
  tools/probe-ink.py     words in view that show no glyph (covered, or not painted) were left out of the sample, unsaid.

Run: python3 tools/test-probes.py   ·   one: python3 tools/test-probes.py SettleTests.test_<name>
"""
import contextlib, importlib.util, io, json, sys, types, unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.modules.setdefault("websocket", types.ModuleType("websocket"))   # websocket-client lives in .venv; no socket opens here


def probe(name: str):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), ROOT / "tools" / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


SETTLE, INK = probe("probe-settle"), probe("probe-ink")


class FrontDoor:
    """A front door as the settle probe's tab reads it: its film settles by itself `ends` seconds after it starts, if ever; scrolled
    past, it is settled by the scroll (js/film.js), and Replay starts it again."""

    def __init__(self, ends: float | None) -> None:
        self.ends, self.now, self.requests, self.errors = ends, 0.0, [], []

    def sleep(self, seconds: float) -> None:
        self.now += seconds
        if self.state == "film" and self.ends is not None and self.now >= self.started + self.ends:
            self.still(self.started + self.ends)

    def still(self, at: float | None = None) -> None:
        self.state = "still"
        if self.stamp is None: self.stamp = ((self.now if at is None else at) - self.loaded) * 1000   # page time, as the probe stamps it

    def load(self, _url: str | None = None) -> None:
        self.loaded = self.started = self.now
        self.state, self.stamp = "film", None

    def emulate(self, *_spec) -> None: pass

    def js(self, expr: str):
        if "scrollIntoView" in expr or expr == SETTLE.FOOT: return self.still()
        if expr.startswith(SETTLE.RESET):
            if "replay" in expr: self.state, self.started = "film", self.now
            return None
        if expr == SETTLE.READ: return {"raf": 0, "timers": 0, "playing": int(self.state == "film"), "state": self.state}
        if expr.endswith(SETTLE.STILL): return self.state == "still"
        return {"document.body.dataset.state": self.state, "__settle.still": self.stamp, "document.documentElement.scrollWidth": 1440,
                "!document.documentElement.classList.contains('no-js')": True, "document.querySelectorAll('.paper > section').length": 2}[expr]


class SettleTests(unittest.TestCase):
    def observe(self, ends: float | None) -> dict:
        tab = FrontDoor(ends)
        with mock.patch.object(SETTLE.time, "sleep", tab.sleep), mock.patch.object(SETTLE.time, "monotonic", lambda: tab.now):
            return SETTLE.observe(tab, "http://origin.invalid", "/", 1440, 900, 1, False, False)

    def test_a_film_that_settles_by_itself_passes(self) -> None:
        row = self.observe(ends=15.2)
        self.assertEqual((row["pass"], row["film_settled_after_s"]), (True, 15.2), row)

    def test_a_film_only_the_probe_s_own_scroll_settled_fails(self) -> None:
        """CY-TEMP-001 says nothing runs once the film has ended. The probe waits 30 s for the still state and then reads the page to
        its foot, which settles any film; the settled windows that follow are then quiet whatever the film did by itself."""
        row = self.observe(ends=None)
        self.assertEqual((row["settled_3s"]["state"], row["film_settled_after_s"]), ("still", None), row)
        self.assertFalse(row["pass"], row)


class InkTests(unittest.TestCase):
    def measure(self, glyphs: list, whole: bool, clipped: bool = False):
        """One paragraph in black on a white window of 4 by 2 pixels; `glyphs` are the pixels its words cover (the second capture
        shows them in the probe's fill), `whole` whether all of its box is on show, `clipped` whether it is clipped to nothing."""
        ground = b"\xff\xff\xff" * 8
        filled = b"".join(b"\xff\x00\xff" if [x, y] in glyphs else b"\xff\xff\xff" for y in range(2) for x in range(4))
        words = {"element": "p", "text": "words", "ink": "rgb(0, 0, 0)", "x": 0, "y": 0, "w": 4, "h": 2, "whole": whole, "clipped": clipped}
        captures = {"transparent": (4, 2, ground), "#FF00FF": (4, 2, filled)}
        with mock.patch.object(INK, "js", lambda expr: json.dumps([words]) if expr == INK.ELEMENTS else None), \
             mock.patch.object(INK, "capture", lambda color, _shot: captures[color]):
            return INK.measure("sample", 4, 2, 1, None)

    def test_words_whose_glyphs_show_are_measured(self) -> None:
        self.assertEqual([(row["element"], row["glyph_px"], row["min"]) for row in self.measure([[1, 0], [2, 1]], whole=True)], [("p", 2, 21.0)])

    def test_words_cut_by_the_window_with_no_glyph_on_show_are_left_out(self) -> None:
        """As a paragraph whose last padding alone is in view is."""
        self.assertEqual(self.measure([], whole=False), [])

    def test_words_clipped_to_nothing_are_left_out_wherever_they_stand(self) -> None:
        """The film's text alternative, for a screen reader: under Nightfall its box stood 1 px above the window, and the rule
        above left it out by that accident; beside STILL it stands in view (2026-12-03)."""
        self.assertEqual(self.measure([], whole=True, clipped=True), [])

    def test_words_wholly_on_show_with_no_glyph_stop_the_run_unmeasured(self) -> None:
        said = io.StringIO()
        with self.assertRaises(SystemExit) as stopped, contextlib.redirect_stderr(said):
            self.measure([], whole=True)
        self.assertEqual(stopped.exception.code, 2)
        self.assertIn("p 'words'", said.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=2)
