"""Make the lucky draw wheel's frame and disk images (design/lucky-draw.md §3).

The EM's art (scripts/wheel-art/: frame 466 x 481, disk 376 x 376, as in the EM's
vien-phuc-wheel.zip, the crop of the approved event design) is small for a wheel now drawn ~640 px
wide on the page and ~1000 px in the presentation, and its frame carries a baked glow: a
half-transparent orange haze, light streaks and a speckled backdrop around the gold rim. On the
stage that haze reads as a blurred edge (EM 2026-11-28: "cái viền nó bị mờ chứ không full 1 cái
vòng rõ ràng").

So both images are resampled to twice the crop (Lanczos), and the frame is cut clean at its rim:
everything outside the rim circle goes, with an anti-aliased edge computed from the circle itself
(not from the hazy alpha), except the four ornaments that stand proud of the rim: the side and
bottom lotuses where the art is opaque and attached to the ring, and the pointer's dome by an
ellipse fitted to its gold outline. The rim circle was fitted to the art's opaque edge over 341 of
360 rays (sd ~1 px).

Run from apps/web (Pillow + NumPy):  python scripts/wheel-cutout.py
"""

from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parent
ART = HERE / "wheel-art"
ASSETS = HERE.parent / "src" / "features" / "lucky-draw" / "assets"

SCALE = 2
QUALITY = 90
# The gold rim's outer edge in the frame crop's pixels: centre and radius.
RIM_X, RIM_Y, RIM_R = 228.0, 251.0, 212.7
# Lotuses past the rim: (angle in degrees counter-clockwise from 3 o'clock, half-width in
# degrees, reach past the rim in crop px). The side lotuses, the bottom lotus.
LOTUSES = [(0, 7, 18), (180, 7, 18), (270, 11, 30)]
# Art at least this opaque is a lotus; the haze around it is less.
SOLID = 240
# The pointer's dome, cut by its own shape: the haze right beside it is as opaque as the dome, so
# its opacity cannot tell them apart (EM 2026-11-28: two cut-off haze "ears" beside the tip). An
# ellipse fitted to the outer edge of its gold outline (sd 0.5 px): centre x, centre y, half-width,
# half-height in crop px. Below the centre it keeps its full width down into the ring.
DOME = (228.71, 26.95, 31.01, 20.94)
# Sub-samples per output pixel along each axis for the dome's anti-aliased edge.
DOME_AA = 4
# Morphological opening (output px) that drops glow specks stuck to an ornament, not its petals.
OPENING = 3


def cut_frame(frame: Image.Image) -> Image.Image:
    rgba = np.asarray(frame, dtype=np.float64).copy()
    height, width = rgba.shape[:2]
    rows, cols = np.mgrid[0:height, 0:width]
    dx = (cols + 0.5) / SCALE - RIM_X
    dy = RIM_Y - (rows + 0.5) / SCALE
    radius = np.hypot(dx, dy)
    angle = np.degrees(np.arctan2(dy, dx)) % 360

    # 1 inside the rim, 0 one output pixel outside: an even, sharp circle.
    ring = np.clip((RIM_R - radius) * SCALE + 0.5, 0, 1)
    inside = ring > 0.5

    near = np.zeros_like(inside)
    for centre, half_width, reach in LOTUSES:
        off = np.abs((angle - centre + 180) % 360 - 180)
        near |= (off < half_width) & (radius < RIM_R + reach)

    solid = (rgba[..., 3] >= SOLID) & (near | inside)
    mask = Image.fromarray(solid.astype(np.uint8) * 255)
    mask = mask.filter(ImageFilter.MinFilter(OPENING)).filter(ImageFilter.MaxFilter(OPENING))
    opened = np.asarray(mask) > 127

    # Keep only what is attached to the ring (grow from it through the opened mask).
    kept = inside.copy()
    allowed = opened | inside
    while True:
        grown = kept.copy()
        grown[1:] |= kept[:-1]
        grown[:-1] |= kept[1:]
        grown[:, 1:] |= kept[:, :-1]
        grown[:, :-1] |= kept[:, 1:]
        grown &= allowed
        if np.array_equal(grown, kept):
            break
        kept = grown
    ornaments = Image.fromarray((kept & (near | inside)).astype(np.uint8) * 255)
    ornaments = np.asarray(ornaments.filter(ImageFilter.GaussianBlur(0.7)), dtype=np.float64) / 255

    rgba[..., 3] *= np.maximum(np.maximum(ring, ornaments), dome(height, width))
    return Image.fromarray(np.clip(rgba + 0.5, 0, 255).astype(np.uint8), "RGBA")


def dome(height: int, width: int) -> np.ndarray:
    """Coverage of the pointer's dome per output pixel (upper half-ellipse over a box)."""
    cx, cy, half_w, half_h = DOME
    coverage = np.zeros((height, width))
    top, bottom = int((cy - half_h - 1) * SCALE), int((RIM_Y - RIM_R + 8) * SCALE)
    left, right = int((cx - half_w - 1) * SCALE), int((cx + half_w + 1) * SCALE) + 1
    step = (np.arange(DOME_AA) + 0.5) / DOME_AA
    rows = (np.arange(top, bottom)[:, None] + step[None, :]).ravel() / SCALE
    cols = (np.arange(left, right)[:, None] + step[None, :]).ravel() / SCALE
    y, x = np.meshgrid(rows, cols, indexing="ij")
    upper = ((x - cx) / half_w) ** 2 + ((y - cy) / half_h) ** 2 <= 1
    lower = (y > cy) & (np.abs(x - cx) <= half_w)
    hits = (upper | lower).reshape(bottom - top, DOME_AA, right - left, DOME_AA)
    coverage[top:bottom, left:right] = hits.mean(axis=(1, 3))
    return coverage


def doubled(path: Path) -> Image.Image:
    image = Image.open(path).convert("RGBA")
    return image.resize((image.width * SCALE, image.height * SCALE), Image.Resampling.LANCZOS)


def save(image: Image.Image, name: str) -> None:
    target = ASSETS / name
    image.save(target, "WEBP", quality=QUALITY, method=6)
    print(f"{name}: {image.width}x{image.height}, {target.stat().st_size // 1024} KB")


def main() -> None:
    save(cut_frame(doubled(ART / "wheel-frame.webp")), "wheel-frame.webp")
    save(doubled(ART / "wheel-disk.webp"), "wheel-disk.webp")


if __name__ == "__main__":
    main()
