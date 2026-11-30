"""The canonical derivation surface shared by the asset tools.

dsin/dcos are ports of the engine-invariant polynomial sine (IEEE-exact +,*,floor)
that js/manifest.js carried until the drawing set retired (2026-10-04; the JS now lives
in backup/drawing-set-v1/js/manifest.js), bit-identical to it under jsc.
canon_from_source() never hand-copies parameters: it executes the repository's own
js/manifest.js under jsc and reads them out.
"""
import json, math, os, subprocess, sys

JSC = "/System/Library/Frameworks/JavaScriptCore.framework/Versions/A/Helpers/jsc"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TWO_PI, HALF_PI, D_PI = 6.283185307179586, 1.5707963267948966, 3.141592653589793


def dsin(x):
    x = x - TWO_PI * math.floor(x / TWO_PI + 0.5)
    if x > HALF_PI: x = D_PI - x
    elif x < -HALF_PI: x = -D_PI - x
    x2 = x * x
    return x * (1 + x2 * (-1/6 + x2 * (1/120 + x2 * (-1/5040 + x2 * (1/362880 + x2 * (-1/39916800))))))


def dcos(x):
    return dsin(x + HALF_PI)


def jsc(*args):
    """What jsc printed, read as UTF-8 whatever the locale (the record's words are not ASCII). A run that fails exits with
    jsc's own words: until the audit of 2026-10-29 they were captured and dropped, and a SyntaxError in the record read
    as "returned non-zero exit status 3"."""
    run = subprocess.run([JSC, *args], capture_output=True, encoding="utf-8")
    if run.returncode:
        sys.exit("jsc failed (%d): %s" % (run.returncode, (run.stdout + run.stderr).strip()))
    return run.stdout


def canon_from_source():
    """(CANON, ADMISSION_NONCE, CHECKSUM) — from js/manifest.js, via jsc."""
    driver = ('print(JSON.stringify({p:CytherManifest.CANON,'
              'n:CytherManifest.ADMISSION_NONCE,c:CytherManifest.CHECKSUM}))')
    j = json.loads(jsc(os.path.join(ROOT, "js/manifest.js"), "-e", driver))   # -e: nothing written to tools/
    return j["p"], j["n"], j["c"]


def warmed_orbit(P):
    """(x, y) after the canonical 40-step warmup from (0.08, 0.12)."""
    a, b, c, d = P
    x, y = 0.08, 0.12
    for _ in range(40):
        nx = dsin(a*y) + c*dcos(a*x); ny = dsin(b*x) + d*dcos(b*y)
        x, y = nx, ny
    return x, y
