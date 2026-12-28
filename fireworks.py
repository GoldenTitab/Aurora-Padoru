#!/usr/bin/env python3
"""Fireworks layer — the exact crisidev/fireworkrs animation.

Its original 150 frame files live verbatim in ``fireworkrs/fireworks/``
(original characters + 256-color ANSI codes, original 50 ms/frame
timing, looped). They are parsed unchanged: every non-space cell keeps
its exact character and exact colour code. Space cells stay transparent
(in the original they are black-on-default spaces, i.e. invisible), so
the animated wallpaper shows through.

In the combined scene two separated fireworks sit in the sky, one on
the left and one on the right, with the centre left empty; each is
nearest-neighbour scaled to its side zone and hard-clipped to that zone
so nothing ever enters the central gap. The right one runs half a loop
out of phase so the bursts alternate instead of mirroring each other.

Standalone: ``python3 fireworks.py`` plays the original animation.
"""
import os
import re
import sys
import time

from canvas import put

_ANSI = re.compile(r"\x1b\[([0-9;]*)m")
FRAME_SECONDS = 0.05  # original fireworkrs timing: 50 ms per frame


def _load_frames():
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "fireworkrs", "fireworks")
    frames = []
    n = 0
    while os.path.exists(os.path.join(base, f"{n}.txt")):
        with open(os.path.join(base, f"{n}.txt"), encoding="utf-8") as fh:
            text = fh.read()
        rows = []
        for line in text.splitlines():
            cells = []
            code = None
            i = 0
            while i < len(line):
                m = _ANSI.match(line, i)
                if m:
                    code = m.group(1) or None
                    i = m.end()
                    continue
                cells.append((line[i], code))
                i += 1
            rows.append(cells)
        frames.append(rows)
        n += 1
    return frames


FRAMES = _load_frames()
FW_W = max((len(r) for f in FRAMES for r in f), default=0)
FW_H = max((len(f) for f in FRAMES), default=0)


def draw(grid, tc, tr, t):
    """Draw the two sky fireworks (behind everything else)."""
    if not FRAMES:
        return
    fw_w = max(28, int(tc * 0.40))
    fw_h = max(12, int(FW_H * fw_w / FW_W))
    oy = -int(fw_h * 0.32)
    gap_l = int(tc * 0.42)
    gap_r = int(tc * 0.58)
    zones = [(0, gap_l, 0.0), (tc - fw_w, tc, len(FRAMES) * FRAME_SECONDS / 2)]
    for ox, clip_end, phase in zones:
        clip_start = 0 if ox == 0 else gap_r
        fw = FRAMES[int((t + phase) / FRAME_SECONDS) % len(FRAMES)]
        for y in range(max(0, oy), min(tr, oy + fw_h)):
            row = fw[min(FW_H - 1, (y - oy) * FW_H // fw_h)]
            for x in range(max(clip_start, ox), min(clip_end, ox + fw_w)):
                rx = min(len(row) - 1, (x - ox) * FW_W // fw_w)
                if rx < 0:
                    continue
                ch, code = row[rx]
                if ch != ' ':
                    put(grid, tc, tr, x, y, ch, ('ansi', code) if code else None)


def main():
    """Play the original fireworkrs animation on its own."""
    sys.stdout.write("\x1b[?25l\x1b[2J")
    try:
        i = 0
        while True:
            t0 = time.time()
            lines = []
            for row in FRAMES[i % len(FRAMES)]:
                out = []
                last = None
                for ch, code in row:
                    if ch == ' ':
                        if last is not None:
                            out.append("\x1b[0m")
                            last = None
                        out.append(' ')
                        continue
                    esc = f"\x1b[0m\x1b[{code}m" if code else "\x1b[0m"
                    if esc != last:
                        out.append(esc)
                        last = esc
                    out.append(ch)
                out.append("\x1b[0m")
                lines.append("".join(out))
            sys.stdout.write("\x1b[H" + "\n".join(lines) + "\x1b[J")
            sys.stdout.flush()
            i += 1
            time.sleep(max(0, FRAME_SECONDS - (time.time() - t0)))
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write("\x1b[0m\x1b[?25h\n")


if __name__ == "__main__":
    main()
