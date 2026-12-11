"""Readiness check: run this before any font work starts.

Usage: ~/.local/bin/uv run setup-check/check_tools.py [path/to/scan.pdf]
With no path, it uses the one PDF in the project folder that isn't the blank template.

It checks the tools, then the scan, and prints PASS or FIX for each check in plain words.
It only reads files: it changes nothing in this folder (the test font goes to a temporary folder).
Exit code 0 means everything passed.
"""
import importlib.metadata as md
import shutil
import sys
import tempfile
import tomllib
from pathlib import Path

here = Path(__file__).resolve().parent
root = here.parent
template_path = root / "drawing-template.pdf"
problems = []


def ok(msg):
    print(f"  PASS  {msg}")


def fix(msg):
    print(f"  FIX   {msg}")
    problems.append(msg)


def finish():
    print()
    if problems:
        print(f"NOT READY: {len(problems)} thing(s) to fix:")
        for p in problems:
            print(f"  - {p}")
        sys.exit(1)
    print("READY: everything checks out. You can start on the font.")
    sys.exit(0)


# ---------------------------------------------------------------- 1. tools
print("Tools")
uv = Path.home() / ".local/bin" / ("uv.exe" if sys.platform == "win32" else "uv")
if uv.exists() or shutil.which("uv"):
    ok(f"uv is installed ({uv if uv.exists() else shutil.which('uv')})")
else:
    fix("uv isn't installed. Install it with its official installer (switch Claude Code to ask-first mode and click Allow).")

lock = tomllib.loads((root / "uv.lock").read_text())
for pkg in lock.get("package", []):
    if pkg.get("source", {}).get("virtual") or pkg.get("source", {}).get("editable"):
        continue  # this project itself
    name, want = pkg["name"], pkg["version"]
    try:
        have = md.version(name)
    except md.PackageNotFoundError:
        fix(f"{name} isn't installed. Run: ~/.local/bin/uv sync")
        continue
    if have == want:
        ok(f"{name} {have}")
    else:
        fix(f"{name} is {have}, but this folder expects {want}. Run: ~/.local/bin/uv sync")

try:
    import cv2
    import numpy as np
    import potrace
    import pypdfium2 as pdfium
    import pypdfium2.raw as pdfium_c
    from fontTools.fontBuilder import FontBuilder
    from fontTools.pens.t2CharStringPen import T2CharStringPen
    from fontTools.ttLib import TTFont
    from PIL import Image
    ok("all the tools load")
except Exception as e:  # noqa: BLE001
    fix(f"a tool won't load ({e}). Run: ~/.local/bin/uv sync")
    finish()

# ---------------------------------------------------------------- 2. the scan
print("\nYour scan")
if len(sys.argv) > 1:
    pdf_path = Path(sys.argv[1]).expanduser()
    if not pdf_path.exists():
        fix(f"there's no file at {pdf_path}.")
        finish()
else:
    found = sorted(p for p in root.glob("*.pdf") if p.name != template_path.name)
    if not found:
        fix("there's no scan in this folder. Save your scanned PDF next to README.md.")
        finish()
    if len(found) > 1:
        fix("there's more than one PDF here (" + ", ".join(p.name for p in found)
            + "). Scan every page into one PDF, or say which file to use.")
        finish()
    pdf_path = found[0]

try:
    scan = pdfium.PdfDocument(str(pdf_path))
except Exception as e:  # noqa: BLE001
    fix(f"{pdf_path.name} won't open as a PDF ({e}). Scan again and save as PDF.")
    finish()
ok(f"{pdf_path.name} opens as one PDF")

template = pdfium.PdfDocument(str(template_path))
n_scan, n_tmpl = len(scan), len(template)
if n_scan > n_tmpl:
    fix(f"it has {n_scan} pages, but the template only has {n_tmpl}. Check for duplicate or extra pages. "
        "If you printed an older copy of the template, print drawing-template.pdf from this folder and fill that in.")
else:
    ok(f"it has {n_scan} of the template's {n_tmpl} pages (skipping pages is fine)")

# Resolution: the pixel size of the scanned image on each page.
low, no_image = [], []
dpis = []
for i in range(n_scan):
    imgs = list(scan[i].get_objects(filter=[pdfium_c.FPDF_PAGEOBJ_IMAGE]))
    if not imgs:
        no_image.append(i + 1)
        continue
    m = max((o.get_metadata() for o in imgs), key=lambda m: m.width * m.height)
    dpi = min(m.horizontal_dpi, m.vertical_dpi)
    dpis.append(dpi)
    if dpi < 550:
        low.append((i + 1, round(dpi)))
if no_image:
    fix(f"page(s) {no_image} have no scanned image in them. Make sure every page is a scan of the printed sheet.")
if low and len(low) == len(dpis):
    fix(f"it was scanned at about {round(min(dpis))} dpi. Scan again at 600 dpi.")
elif low:
    fix("these pages were scanned below 600 dpi: " + ", ".join(f"page {p} at {d} dpi" for p, d in low)
        + ". Scan them again at 600 dpi.")
if dpis and not low:
    ok(f"scanned at about {round(min(dpis))} dpi")

# Corner squares, then page order (match each page's footer to the template's).
RES = 200  # dpi for these checks: plenty to find the squares and compare footers


def render(doc, i):
    return np.array(doc[i].render(scale=RES / 72).to_pil().convert("L"))


def corner_squares(a):
    """Centres of the four solid corner squares, or None for any that are missing."""
    h, w = a.shape
    _, ink = cv2.threshold(a, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    n, _, st, cen = cv2.connectedComponentsWithStats(ink, 8)
    found = {}
    reach = 0.9 * RES  # squares must sit within 0.9 in of the corner
    for k in range(1, n):
        x, y, bw, bh, area = st[k]
        side = (bw + bh) / 2
        if not (0.10 * RES <= side <= 0.24 * RES and 0.7 < bw / bh < 1.4 and area > 0.8 * bw * bh):
            continue
        cx, cy = cen[k]
        for name, (px, py) in {"top left": (0, 0), "top right": (w, 0),
                               "bottom left": (0, h), "bottom right": (w, h)}.items():
            if abs(cx - px) < reach and abs(cy - py) < reach:
                found.setdefault(name, (cx, cy))
    return [found.get(n) for n in ("top left", "top right", "bottom left", "bottom right")]


def footer(a, squares):
    """Straighten the page on its corner squares, then cut out the footer strip."""
    src = np.float32(squares[:3])
    dst = np.float32(TMPL_SQUARES[:3])
    M = cv2.getAffineTransform(src, dst)
    flat = cv2.warpAffine(a, M, (TMPL_SHAPE[1], TMPL_SHAPE[0]), borderValue=255)
    y0, y1 = int(10.40 * RES), int(10.90 * RES)
    return flat[y0:y1, int(7.35 * RES):int(8.05 * RES)]  # just the "N / 17" page number


t0 = render(template, 1)
TMPL_SHAPE, TMPL_SQUARES = t0.shape, corner_squares(t0)
tmpl_footers = [footer(render(template, j), TMPL_SQUARES) for j in range(n_tmpl)]

missing, order = [], []
for i in range(n_scan):
    a = render(scan, i)
    if a.shape[0] < a.shape[1]:
        fix(f"page {i + 1} is sideways. Scan it upright, the same way up as the printout.")
        continue
    sq = corner_squares(a)
    gone = [n for n, s in zip(("top left", "top right", "bottom left", "bottom right"), sq) if s is None]
    if gone:
        missing.append((i + 1, gone))
        continue
    f = footer(a, sq)
    scores = []
    for j, t in enumerate(tmpl_footers):
        pad = cv2.copyMakeBorder(f, 6, 6, 6, 6, cv2.BORDER_CONSTANT, value=255)
        scores.append(cv2.matchTemplate(pad, t, cv2.TM_CCOEFF_NORMED).max())
    best = int(np.argmax(scores))
    order.append((i + 1, best + 1, float(scores[best])))

if missing:
    fix("couldn't find all four black corner squares on "
        + "; ".join(f"page {p} ({', '.join(g)})" for p, g in missing)
        + ". Scan the whole sheet, with a little white space around the edges, and don't crop the corners.")
else:
    ok("all four corner squares found on every page")

if order:
    unsure = [p for p, m, s in order if s < 0.5]
    seen = {}
    for p, m, s in order:
        seen.setdefault(m, []).append(p)
    dupes = {m: ps for m, ps in seen.items() if len(ps) > 1}
    if unsure:
        fix(f"couldn't read the page number on page(s) {unsure}. Check they're scanned upright and not smudged at the bottom.")
    elif dupes:
        fix("the same template page shows up more than once: " + "; ".join(
            f"PDF pages {', '.join(map(str, ps))} all look like template page {m}" for m, ps in dupes.items())
            + ". Remove the extra copy, or tell Claude which one to use.")
    else:
        got = sorted(seen)
        skipped = [j for j in range(1, n_tmpl + 1) if j not in seen]
        ok("read every page number: template page(s) " + ", ".join(map(str, got))
           + (f"; skipped page(s) {', '.join(map(str, skipped))}" if skipped else "")
           + (" (any order is fine)" if [m for _, m, _ in order] != got else ""))

# ---------------------------------------------------------------- 3. tools on the scan
print("\nTools on your scan")
try:
    img = scan[min(1, n_scan - 1)].render(scale=600 / 72).to_pil().convert("L")
    arr = np.array(img)
    _, ink = cv2.threshold(arr, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    n, labels, stats, _ = cv2.connectedComponentsWithStats(ink, connectivity=8)
    ok(f"read a page at 600 dpi and found {n - 1} ink marks on it")

    # Trace a letter-sized mark (closest to 2,000 pixels at 600 dpi), not a speck of dust.
    areas = stats[1:, cv2.CC_STAT_AREA]
    idx = 1 + int(np.argmin(np.abs(areas - 2000)))
    x, y, bw, bh = stats[idx, :4]
    crop = labels[y:y + bh, x:x + bw] == idx
    path = potrace.Bitmap(crop).trace()
    if len(path) == 0:
        raise RuntimeError("potracer returned no outlines")
    ok(f"traced one mark into {len(path)} outline(s)")

    # Build a one-letter test font with cubic (CFF) outlines, as the real font will be.
    UPM, scale = 1000, 1000 / max(bw, bh)
    pen = T2CharStringPen(UPM, None)
    for curve in path:
        def p(pt):
            return (round(pt.x * scale), round((bh - pt.y) * scale))
        pen.moveTo(p(curve.start_point))
        for seg in curve.segments:
            if seg.is_corner:
                pen.lineTo(p(seg.c)); pen.lineTo(p(seg.end_point))
            else:
                pen.curveTo(p(seg.c1), p(seg.c2), p(seg.end_point))
        pen.closePath()
    fb = FontBuilder(UPM, isTTF=False)
    fb.setupGlyphOrder([".notdef", "A"])
    fb.setupCharacterMap({ord("A"): "A"})
    empty = T2CharStringPen(500, None).getCharString()
    fb.setupCFF("SetupCheck-Regular", {"FullName": "SetupCheck"}, {".notdef": empty, "A": pen.getCharString()}, {})
    fb.setupHorizontalMetrics({".notdef": (500, 0), "A": (UPM, 0)})
    fb.setupHorizontalHeader(ascent=800, descent=-200)
    fb.setupNameTable({"familyName": "SetupCheck", "styleName": "Regular"})
    fb.setupOS2(); fb.setupPost()
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "setup-check-test.otf"
        fb.save(str(out))
        glyphs = len(TTFont(str(out)).getGlyphOrder())
    ok(f"built and reopened a test font ({glyphs} glyphs, cubic outlines)")
except Exception as e:  # noqa: BLE001
    fix(f"the tools didn't work on your scan ({type(e).__name__}: {e}).")

finish()
