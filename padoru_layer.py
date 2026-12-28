#!/usr/bin/env python3
"""Padoru layer for the Padoru winter scene.

The transparent chibi frames themselves live in ``padoru.py`` (98
frames, 24 fps, background colour-keyed out, alpha kept). This module
places her into the combined scene: smaller than fullscreen, spinning
with her own animation while travelling left to right across the
bottom of the screen, one crossing every 12 seconds, then looping.
Drawn last, in front of the tree and snowman, as truecolor half-blocks;
transparent pixels stay spaces so the wallpaper shows through.
"""
import padoru
from canvas import put

TRAVEL_PERIOD = 12.0  # seconds for one left-to-right crossing


def draw(grid, tc, tr, t, frame):
    cols = max(16, min(24, int(tc * 0.15)))
    rows_p = max(6, int(cols * padoru.H / padoru.W / 2))
    if rows_p > tr - 5:
        rows_p = tr - 5
        cols = int(rows_p * 2 * padoru.W / padoru.H)
    progress = (t % TRAVEL_PERIOD) / TRAVEL_PERIOD
    x0 = int(progress * max(0, tc - cols))
    y0 = max(0, tr - 4 - rows_p)
    f = frame % padoru.NF
    for ry in range(rows_p):
        ya = int(ry * 2 * padoru.H / (rows_p * 2))
        yb = int((ry * 2 + 1) * padoru.H / (rows_p * 2))
        yc = min(padoru.H, int((ry * 2 + 2) * padoru.H / (rows_p * 2)))
        for rx in range(cols):
            xa = int(rx * padoru.W / cols)
            xb = max(xa + 1, int((rx + 1) * padoru.W / cols))
            r1, g1, b1, a1 = padoru.sample(f, xa, xb, ya, max(ya + 1, yb))
            r2, g2, b2, a2 = padoru.sample(f, xa, xb, yb, max(yb + 1, yc))
            t1, t2 = a1 > 85, a2 > 85
            if t1 and t2:
                put(grid, tc, tr, x0 + rx, y0 + ry, '▀', (r1, g1, b1), (r2, g2, b2))
            elif t1:
                put(grid, tc, tr, x0 + rx, y0 + ry, '▀', (r1, g1, b1))
            elif t2:
                put(grid, tc, tr, x0 + rx, y0 + ry, '▄', (r2, g2, b2))
