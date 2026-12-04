#!/usr/bin/env python3
"""test-encode.py — tools/encode-flat.py encodes Both looked flat's sequence only from frames that are all there.

The frames come from a render of hours that is made to be stopped and resumed (tools/render-flat.py keeps a frame that
exists). Until the audit of 2026-10-29 was acted on the encoder counted the files and looked for the one that count names, so
a frame lost from the middle, a folder one frame short, the two folders handed over the wrong way round and a frame cut
short by a stopped run each encoded, shorter or broken, and reported success.

The script runs as it stands in this tree, copied into a site of its own under a temporary directory, at one frame a second
(32 frames); ffmpeg is the one seam stubbed: what it is asked for is recorded, and nothing here needs it installed.

Run: python3 tools/test-encode.py   ·   one: python3 tools/test-encode.py EncodeTests.test_<name>
"""
import json, os, shutil, struct, subprocess, sys, tempfile, unittest, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FRAMES = 32   # the sequence's 32 s (tools/render-flat.py DUR) at the one frame a second these tests ask for


def png(width: int, height: int) -> bytes:
    def chunk(kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    rows = b"".join(b"\x00" + b"\x00" * width for _ in range(height))
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 0, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b"")


class EncodeTests(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        for kept in ("tools/encode-flat.py", "tools/render-flat.py", "js/flat.js"):
            (self.root / kept).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / kept, self.root / kept)
        (self.root / "flat/media").mkdir(parents=True)
        self.folders = {"landscape": self.root / "frames-l", "portrait": self.root / "frames-p"}
        for orient, (width, height) in (("landscape", (16, 9)), ("portrait", (9, 16))):
            self.folders[orient].mkdir()
            for n in range(1, FRAMES + 1):
                (self.folders[orient] / ("f%04d.png" % n)).write_bytes(png(width, height))
        self.plates = self.root / "plates"
        self.plates.mkdir()
        (self.plates / "plate.json").write_text(json.dumps({"plates": [0]}), encoding="utf-8")
        (self.plates / "plate-000.png").write_bytes(png(16, 9))
        self.asked = self.root / "ffmpeg.asked"       # the stub: one line for each call, and the file the call would write
        stub = self.root / "bin/ffmpeg"
        stub.parent.mkdir()
        stub.write_text(f'#!/bin/sh\necho "$*" >> "{self.asked}"\nfor last; do :; done\n: > "$last"\n', encoding="utf-8")
        stub.chmod(0o755)

    def encode(self, landscape: Path | None = None, portrait: Path | None = None) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, "-B", "tools/encode-flat.py", str(landscape or self.folders["landscape"]),
                               str(portrait or self.folders["portrait"]), "1", str(self.plates)], cwd=self.root, capture_output=True, text=True,
                              env={**os.environ, "PATH": f"{self.root / 'bin'}{os.pathsep}{os.environ['PATH']}"})

    def refused(self, run: subprocess.CompletedProcess, *named: str) -> None:
        self.assertNotEqual(run.returncode, 0, run.stdout + run.stderr)
        for word in named:
            self.assertIn(word, run.stdout + run.stderr)
        self.assertFalse(self.asked.exists(), "nothing was encoded")
        self.assertEqual(list((self.root / "flat/media").iterdir()), [], "and nothing written")

    def test_frames_that_are_all_there_are_encoded(self) -> None:
        run = self.encode()
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        asked = self.asked.read_text(encoding="utf-8")
        for orient, folder in self.folders.items():
            self.assertIn(f"-framerate 1 -i {folder / 'f%04d.png'}", asked)
            self.assertIn(f"ENCODED flat/media/flat-{orient}.mp4", run.stdout)

    def test_a_frame_missing_from_the_middle_stops_it(self) -> None:
        (self.folders["landscape"] / "f0005.png").unlink()
        self.refused(self.encode(), "f0005.png")

    def test_a_folder_one_frame_short_stops_it(self) -> None:
        (self.folders["portrait"] / ("f%04d.png" % FRAMES)).unlink()
        self.refused(self.encode(), "f%04d.png" % FRAMES)

    def test_a_frame_too_many_stops_it(self) -> None:
        extra = self.folders["landscape"] / ("f%04d.png" % (FRAMES + 1))      # as a folder rendered at another rate holds
        extra.write_bytes(png(16, 9))
        self.refused(self.encode(), extra.name)

    def test_the_folders_the_wrong_way_round_stop_it(self) -> None:
        self.refused(self.encode(self.folders["portrait"], self.folders["landscape"]), "landscape", "9x16")

    def test_a_frame_cut_short_stops_it(self) -> None:
        frame = self.folders["portrait"] / "f0007.png"
        frame.write_bytes(frame.read_bytes()[:-20])       # as a render stopped while writing it leaves it
        self.refused(self.encode(), "f0007.png")


if __name__ == "__main__":
    unittest.main(verbosity=2)
