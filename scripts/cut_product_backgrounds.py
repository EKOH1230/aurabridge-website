#!/usr/bin/env python3
"""Create transparent PNG cutouts of studio product photos with a near-white background.

Flood-fills from the edges, so a pale or white product that does not touch the
edge is kept. A short, tighter second pass only walks pale contact-shadows
that are still connected to the field; it cannot cross a darker product outline.
Original JPEGs are left in place. Lifestyle photographs are not in the list.
"""
from __future__ import annotations

from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent

CUTTABLE = [
    "assets/product-images/kh-2307-1-card.jpg",
    "assets/product-images/ob-1600-card.jpg",
    "assets/product-images/ob-1600.jpg",
    "assets/products/kh-2205/kh-2205-1.jpg",
    "assets/products/kh-2306a/kh-2306a-1.jpg",
    "assets/products/kh-2401c/kh-2401c-1.jpg",
    "assets/products/kh-2403a/kh-2403a-1.jpg",
    "assets/products/kh-2406/kh-2406-1-card.jpg",
    "assets/products/kh-2406/kh-2406-1.jpg",
    "assets/products/kh-2406/kh-2406-2.jpg",
    "assets/products/kh-2406/kh-2406-3.jpg",
    "assets/products/kh-2408/kh-2408-1.jpg",
    "assets/products/sr-1903/sr-1903-1.jpg",
    "assets/products/sr-2003b/sr-2003b-1.jpg",
]

# Tight match to the sampled studio field.
THRESHOLD = 14
# Pale contact-shadows around a base; must stay light and cannot cross a rim.
SHADOW = 40
SHADOW_STEPS = 28
FEATHER = 3
UNMIX_SCALE = 14.0
# Restrict the pale-shadow pass to the lower part of the frame so highlights
# in a clear cover or a light housing cannot be reached from the top edge.
SHADOW_BELOW = {
    "assets/products/sr-1903/sr-1903-1.jpg": 0.88,
}


def _bg_color(rgb: np.ndarray) -> np.ndarray:
    edge = np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]])
    return np.median(edge, axis=0).astype(np.int16)


def _flood(rgb: np.ndarray, bg: np.ndarray, threshold: int, light_min: int) -> np.ndarray:
    h, w = rgb.shape[:2]
    dist = np.max(np.abs(rgb.astype(np.int16) - bg), axis=2)
    can = (dist <= threshold) & (rgb.min(axis=2) >= light_min)
    seen = np.zeros((h, w), dtype=bool)
    q: deque[tuple[int, int]] = deque()
    for x in range(w):
        for y in (0, h - 1):
            if can[y, x]:
                seen[y, x] = True
                q.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if can[y, x] and not seen[y, x]:
                seen[y, x] = True
                q.append((y, x))
    while q:
        y, x = q.popleft()
        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < h and 0 <= nx < w and not seen[ny, nx] and can[ny, nx]:
                seen[ny, nx] = True
                q.append((ny, nx))
    return seen


def _expand_shadows(rgb: np.ndarray, bg: np.ndarray, background: np.ndarray, y0: int = 0) -> np.ndarray:
    """Walk a limited number of steps through pale, still-light pixels only."""
    h, w = rgb.shape[:2]
    dist = np.max(np.abs(rgb.astype(np.int16) - bg), axis=2)
    can = (dist <= SHADOW) & (rgb.min(axis=2) >= 205)
    if y0:
        can[:y0, :] = False
    seen = background.copy()
    frontier = seen.copy()
    for _ in range(SHADOW_STEPS):
        pad = np.pad(frontier, 1, mode="constant", constant_values=False)
        dil = pad[:-2, 1:-1] | pad[2:, 1:-1] | pad[1:-1, :-2] | pad[1:-1, 2:]
        new = dil & can & ~seen
        if not new.any():
            break
        seen |= new
        frontier = new
    return seen


def _unmix_fringe(arr: np.ndarray, bg: np.ndarray, background: np.ndarray) -> np.ndarray:
    """Recover foreground RGB and a soft alpha on the antialiased silhouette
    only. Interior product pixels, including white housings, are left opaque."""
    product = ~background
    cur = background
    for _ in range(FEATHER + 1):
        pad = np.pad(cur, 1, mode="constant", constant_values=True)
        cur = pad[:-2, 1:-1] | pad[2:, 1:-1] | pad[1:-1, :-2] | pad[1:-1, 2:] | pad[1:-1, 1:-1]
    fringe = cur & product
    rgb = arr[..., :3].astype(np.float32)
    dist = np.max(np.abs(rgb - bg.astype(np.float32)), axis=2)
    # Only unmix pixels that are already close to the field colour. A white
    # product body sitting next to the cut stays fully opaque.
    near = fringe & (dist <= UNMIX_SCALE)
    a = np.ones((arr.shape[0], arr.shape[1]), dtype=np.float32)
    a[background] = 0.0
    a[near] = np.clip(dist[near] / UNMIX_SCALE, 0, 1)
    fg = (rgb - (1.0 - a)[..., None] * bg.astype(np.float32)) / np.maximum(a, 1e-6)[..., None]
    fg = np.clip(fg, 0, 255)
    out = arr.copy()
    out[..., :3] = np.where(near[..., None] | background[..., None], fg, rgb)
    out[background, :3] = 0
    out[..., 3] = np.clip(np.round(a * 255), 0, 255).astype(np.uint8)
    return out


def cutout(src: Path, dest: Path) -> dict:
    im = Image.open(src).convert("RGBA")
    arr = np.array(im)
    rgb = arr[..., :3]
    bg = _bg_color(rgb)
    background = _flood(rgb, bg, THRESHOLD, light_min=200)
    rel = src.relative_to(ROOT).as_posix()
    if rel in SHADOW_BELOW:
        y0 = int(arr.shape[0] * SHADOW_BELOW[rel])
        background = _expand_shadows(rgb, bg, background, y0=y0)
    arr = _unmix_fringe(arr, bg, background)
    dest.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(arr).save(dest, format="PNG", optimize=True)
    return {
        "src": src.as_posix(),
        "dest": dest.as_posix(),
        "bg": tuple(int(x) for x in bg),
        "bg_frac": float(background.mean()),
        "opaque_frac": float((arr[..., 3] == 255).mean()),
        "size": dest.stat().st_size,
    }


def png_for(jpg: str) -> Path:
    return (ROOT / jpg).with_suffix(".png")


def main() -> None:
    for rel in CUTTABLE:
        src = ROOT / rel
        dest = png_for(rel)
        info = cutout(src, dest)
        print(
            f"{rel} -> {dest.name}  bg={info['bg']}  "
            f"transparent={info['bg_frac']*100:.1f}%  {info['size']//1024}kB"
        )


if __name__ == "__main__":
    main()
