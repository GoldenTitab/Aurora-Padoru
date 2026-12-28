#!/usr/bin/env python3
"""Christmas-tree layer for the Padoru winter scene.

The tree itself is the EXACT alishsharma17/Ascii-Chrsitmas-Tree
``tree3d.py``, kept verbatim in its own file (only the MESSAGE text
changed, the tiktok hint removed, and a main guard added so it can be
imported; spin speed, ornaments and render are untouched). This module
only places that original render into the combined scene: rendered by
the tree's own ``render()`` into a centred sub-canvas anchored to the
bottom of the screen, down where Padoru travels, so the tree base and
message sit in Padoru's lane and she passes in front of it.

Non-space cells keep their exact characters and exact 256-color codes;
spaces stay transparent so the fireworks and wallpaper show through.
"""
import re

import tree3d
from canvas import put

_ANSI = re.compile(r"\x1b\[([0-9;]*)m")


class TreeLayer:
    def __init__(self):
        self.scene = tree3d.build_scene()
        self.snow = []  # the tree's own falling snow, updated by tree3d
        self.dt = 0.04

    def draw(self, grid, tc, tr, t):
        th = max(16, int(tr * 0.82))
        tw = max(54, min(tc - 2, int(th * 2.45)))
        ox = (tc - tw) // 2
        oy = max(0, tr - th - 1)
        tree3d.update_snow(self.snow, self.dt, tw, th)
        out = tree3d.render(self.scene, t, tw, th, self.snow)
        out = out.replace("\x1b[H", "", 1).replace(tree3d.RESET, "")
        for ry, line in enumerate(out.split("\n")):
            code = None
            rx = 0
            i = 0
            while i < len(line):
                m = _ANSI.match(line, i)
                if m:
                    code = m.group(1) or None
                    i = m.end()
                    continue
                if line[i] != ' ':
                    put(grid, tc, tr, ox + rx, oy + ry, line[i],
                        ('ansi', code) if code else None)
                rx += 1
                i += 1
