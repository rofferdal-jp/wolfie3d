#!/usr/bin/env python3
"""
Generate a classic/clean grey slate tiles texture ("old-look") and save to assets/textures/slate.png.
- Simple subtle block noise for stone variation
- Straight grout lines
- Gentle bevel shading near grout
This mirrors the earlier simpler visual you preferred.
"""
from __future__ import annotations

import math
from pathlib import Path

import pygame

SIZE = 512              # final texture size
BASE_COL = (80, 85, 90) # base grey
BLOCK = 4               # block size for subtle noise
TILES = 4               # 4x4 large tiles across the image
GROUT_W = 2             # grout line width
GROUT_COL = (60, 62, 65, 255)


def simple_hash(x: int, y: int) -> int:
    # Small, fast integer hash -> 0..255
    n = (x * 73856093) ^ (y * 19349663)
    n ^= (n >> 13)
    n *= 1274126177 & 0xFFFFFFFF
    return (n >> 24) & 0xFF


def generate_slate_surface(size: int = SIZE) -> pygame.Surface:
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    surf.fill((*BASE_COL, 255))

    # 1) Subtle block noise (4x4 clusters)
    for y0 in range(0, size, BLOCK):
        for x0 in range(0, size, BLOCK):
            # deterministic delta around [-8, +8]
            h = simple_hash(x0 // BLOCK, y0 // BLOCK)
            delta = (h % 17) - 8
            r = max(0, min(255, BASE_COL[0] + delta))
            g = max(0, min(255, BASE_COL[1] + delta + 1))
            b = max(0, min(255, BASE_COL[2] + delta + 2))
            col = (r, g, b, 255)
            rect_w = min(BLOCK, size - x0)
            rect_h = min(BLOCK, size - y0)
            pygame.draw.rect(surf, col, pygame.Rect(x0, y0, rect_w, rect_h))

    # 2) Grout grid (straight, slightly soft by drawing 2px)
    tile = size // TILES  # 128 for 512
    for i in range(TILES + 1):
        t = i * tile
        # vertical line
        pygame.draw.line(surf, GROUT_COL, (t, 0), (t, size - 1), GROUT_W)
        # horizontal line
        pygame.draw.line(surf, GROUT_COL, (0, t), (size - 1, t), GROUT_W)

    # 3) Gentle bevel/darken near grout (1px on both sides)
    for i in range(1, TILES):
        t = i * tile
        for y in range(size):
            for dx in (-2, -1, 1, 2):
                x = t + dx
                if 0 <= x < size:
                    r, g, b, a = surf.get_at((x, y))
                    r = int(r * 0.94)
                    g = int(g * 0.94)
                    b = int(b * 0.94)
                    surf.set_at((x, y), (r, g, b, a))
        for x in range(size):
            for dy in (-2, -1, 1, 2):
                y = t + dy
                if 0 <= y < size:
                    r, g, b, a = surf.get_at((x, y))
                    r = int(r * 0.94)
                    g = int(g * 0.94)
                    b = int(b * 0.94)
                    surf.set_at((x, y), (r, g, b, a))

    return surf


def main() -> None:
    pygame.init()
    out_path = Path(__file__).resolve().parents[1] / "assets" / "textures" / "slate.png"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    surf = generate_slate_surface(SIZE)
    pygame.image.save(surf, str(out_path))
    print(f"[generate_slate] Wrote: {out_path} ({SIZE}x{SIZE})")


if __name__ == "__main__":
    main()
