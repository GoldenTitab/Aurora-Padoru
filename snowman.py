#!/usr/bin/env python3
# Snowman animation data from benjilx/cli-kit (xmas.js), MIT license.
# Copyright (c) 2026 Ben Gordon (Benji, @benjix). https://github.com/benjilx/cli-kit
# Only the "snowman" loader frames are included: 60 frames, 17x17 RGB dots,
# 10 fps / 6-second loop, black dots are transparent. See LICENSE-cli-kit.
import base64, zlib
W = H = 17
FRAMES = 60
FPS = 10
_DATA = (
    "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"
)
_RAW = zlib.decompress(base64.b64decode(_DATA))
assert len(_RAW) == FRAMES * W * H * 3

def pixel(frame, x, y):
    """Return (r,g,b) for a dot, or None when transparent."""
    at = ((frame % FRAMES) * W * H + y * W + x) * 3
    r, g, b = _RAW[at], _RAW[at+1], _RAW[at+2]
    return (r, g, b) if (r or g or b) else None

from canvas import put


def frame_at(t):
    """Static snowman (frame 0); only the eyes blink.

    Frame 4 is cli-kit's own blink frame: it differs from frame 0 in
    exactly the two eye pixels. Show it briefly every 3.4 seconds and
    never advance into the original melting animation (frames 10+).
    """
    return 4 if (t + 0.3) % 3.4 >= 3.22 else 0


def draw(grid, tc, tr, t):
    """Draw the snowman beside the tree, close to its base.

    Nearest-neighbour scaled a little larger than native 17x9 so it
    reads beside the tree. Transparent dots stay spaces; drawn after
    the tree and before Padoru, with the renderer's per-cell SGR reset
    keeping colours isolated.
    """
    sm_cols = max(17, min(26, int(tc * 0.16)))
    sm_rows = max(9, int(sm_cols / 2))
    sm_x = min(tc - sm_cols - 2, int(tc * 0.58))
    sm_y = max(0, tr - 4 - sm_rows)
    frame = frame_at(t)
    for ry in range(sm_rows):
        ya = min(H - 1, int(ry * 2 * H / (sm_rows * 2)))
        yb = min(H - 1, int((ry * 2 + 1) * H / (sm_rows * 2)))
        for rx in range(sm_cols):
            xa = min(W - 1, int(rx * W / sm_cols))
            top = pixel(frame, xa, ya)
            bot = pixel(frame, xa, yb)
            if top and bot:
                put(grid, tc, tr, sm_x + rx, sm_y + ry, '▀', top, bot)
            elif top:
                put(grid, tc, tr, sm_x + rx, sm_y + ry, '▀', top)
            elif bot:
                put(grid, tc, tr, sm_x + rx, sm_y + ry, '▄', bot)
