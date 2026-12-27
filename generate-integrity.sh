#!/bin/bash
# ══════════════════════════════════════════════════════════════
# CytherAI Integrity Generator
# Computes SRI hashes for all CSS/JS files, derives the build identity from the
# canonical served-artifact manifest (every deploy.paths file), then patches HTML
# files in-place with integrity attributes and build-hash meta.
#
# Usage: ./generate-integrity.sh        (run from project root)
# Dependencies: shasum, openssl, sed    (pre-installed on macOS)
# ══════════════════════════════════════════════════════════════
set -euo pipefail

# Files to hash (paths relative to project root)
# the front door's script and stylesheet (the film) + the rooms' stylesheet: every resource a served page requests (Both looked flat's, until 2026-12-03)
# with an integrity attribute, and since 2026-12-26 Every colour counts' own stylesheet and five scripts. (The build identity below is a
# different projection: it covers every deploy.paths byte, requested or not.)
RESOURCES="css/film.css css/room.css js/film.js every-colour-counts/style.css every-colour-counts/words.js every-colour-counts/layout.js every-colour-counts/gl.js every-colour-counts/sound.js every-colour-counts/main.js"
# what a served page requests with no integrity attribute but by a URL that names its bytes all the same (?v=), in the pages
# and in the worker's precache: the logo in every header (an <img> cannot carry an integrity attribute)
NAMED="assets/logo/cytherai.svg"

# HTML files to patch: every served page, read from the one declaration of what is served (a page added there is
# stamped, and held to every per-page law in tools/test-site.py, with no second list to forget it in)
HTML_FILES=$(grep '\.html$' deploy.paths)

echo "[integrity] Computing SRI hashes..."

for FILE in $RESOURCES $NAMED; do
    if [ ! -f "$FILE" ]; then
        echo "  ERROR: $FILE not found" >&2
        exit 1
    fi
done
while IFS= read -r P; do
    [ -z "$P" ] || [ -f "$P" ] || { echo "  ERROR: deploy.paths declares $P, which is not in the tree" >&2; exit 1; }
done < deploy.paths

# Compute SRI for each resource and patch HTML files
for FILE in $RESOURCES; do
    HASH=$(openssl dgst -sha384 -binary "$FILE" | openssl base64 -A)
    SRI="sha384-${HASH}"
    BASENAME=$(basename "$FILE")
    echo "  $FILE → ${SRI:0:24}..."

    # The URL names the bytes (?v= the first 12 hex of their SHA-256), in every page and in the worker's precache. A worker
    # of an older build answers from its cache by URL: a page it never cached (the Arabic front door, on its first visit)
    # came new from the network and was answered the old stylesheet, which its integrity refused (docs/deploy.md §5r).
    # A URL that names the bytes is one no older worker has cached, so it goes to the network for them.
    VERSION=$(shasum -a 256 "$FILE" | cut -c1-12)
    for HTML in $HTML_FILES; do
        if [ ! -f "$HTML" ]; then continue; fi
        sed -i '' -E "s#((href|src)=\"[^\"]*${BASENAME})(\?v=[0-9a-f]*)?\"#\1?v=${VERSION}\"#g" "$HTML"
        sed -i '' -E "s|(href=\"[^\"]*${BASENAME}\?v=${VERSION}\"[^>]*) integrity=\"[^\"]*\"|\1 integrity=\"${SRI}\"|g" "$HTML"
        sed -i '' -E "s|(src=\"[^\"]*${BASENAME}\?v=${VERSION}\"[^>]*) integrity=\"[^\"]*\"|\1 integrity=\"${SRI}\"|g" "$HTML"
    done
    sed -i '' -E "s#'${FILE}(\?v=[0-9a-f]*)?'#'${FILE}?v=${VERSION}'#" sw.js
done

for FILE in $NAMED; do
    VERSION=$(shasum -a 256 "$FILE" | cut -c1-12)
    BASENAME=$(basename "$FILE")
    echo "  $FILE → ?v=${VERSION}"
    for HTML in $HTML_FILES; do
        if [ -f "$HTML" ]; then
            sed -i '' -E "s#((href|src)=\"[^\"]*${BASENAME})(\?v=[0-9a-f]*)?\"#\1?v=${VERSION}\"#g" "$HTML"
        fi
    done
    sed -i '' -E "s#'${FILE}(\?v=[0-9a-f]*)?'#'${FILE}?v=${VERSION}'#" sw.js
done

# Build identity = first 16 hex chars of SHA-256 of the canonical served-artifact
# manifest: one `<sha256>  <path>` line per deploy.paths entry, byte-sorted, with
# the two fields this identity is stamped INTO (the build-hash meta, the sw.js
# CACHE hash) blanked before hashing. Every served first-party byte moves it —
# HTML, the worker, assets — not only the SRI-covered resources, so one identity
# names one served candidate. tools/vaic_validate.py recomputes the same
# projection (build_identity) and rejects a stale stamp.
served_manifest() {
    LC_ALL=C sort deploy.paths | while IFS= read -r P; do
        [ -n "$P" ] || continue
        case "$P" in
            *.html) H=$(sed -E 's|(<meta name="build-hash" content=")[^"]*(">)|\1\2|g' "$P" | shasum -a 256 | awk '{print $1}') ;;
            sw.js)  H=$(sed -E "s|(var CACHE = 'cytherai-substrate-)[0-9A-F]*|\1|" "$P" | shasum -a 256 | awk '{print $1}') ;;
            *)      H=$(shasum -a 256 "$P" | awk '{print $1}') ;;
        esac
        printf '%s  %s\n' "$H" "$P"
    done
}
BUILD_HASH=$(served_manifest | shasum -a 256 | awk '{print $1}' | cut -c1-16 | tr '[:lower:]' '[:upper:]')
echo "[integrity] Build hash: $BUILD_HASH"

# Patch build-hash meta tag in all HTML files
echo "[integrity] Patching HTML files..."
for HTML in $HTML_FILES; do
    if [ ! -f "$HTML" ]; then
        echo "  SKIP: $HTML not found" >&2
        continue
    fi
    sed -i '' -E "s|(<meta name=\"build-hash\" content=\")[^\"]*(\">)|\1${BUILD_HASH}\2|g" "$HTML"
    # sed is a silent no-op on a file with no such tag: an unstamped page would
    # then claim provenance it does not carry. Assert the substitution landed.
    if ! grep -q "<meta name=\"build-hash\" content=\"${BUILD_HASH}\">" "$HTML"; then
        echo "  ERROR: $HTML has no build-hash meta to stamp" >&2
        exit 1
    fi
    echo "  $HTML ✓"
done

# Stamp the service-worker cache name: new build ⇒ new cache ⇒ atomic re-install.
# Replace ONLY the hex hash: a trailing -rN (worker-logic revision at an unchanged
# build) must survive, or a logic revision would be silently un-versioned here.
sed -i '' -E "s|(var CACHE = 'cytherai-substrate-)[0-9A-F]*|\1${BUILD_HASH}|" sw.js
echo "  sw.js ✓ (CACHE cytherai-substrate-${BUILD_HASH})"

echo "[integrity] Done. Build: $BUILD_HASH"
