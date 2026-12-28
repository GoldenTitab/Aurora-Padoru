#!/usr/bin/env python3
# Padoru — ONE terminal, ONE command.
#
# The combined winter scene is built from separate layer modules that
# work together on one shared canvas (canvas.py), back to front:
#   fireworks.py    exact crisidev/fireworkrs frames, left + right sky
#   snowfall.py     gentle full-screen snow
#   tree_layer.py   exact Ascii-Chrsitmas-Tree (tree3d.py), centre/bottom
#   snowman.py      cli-kit snowman beside the tree, static, blinking
#   padoru_layer.py transparent Padoru (padoru.py) travelling left->right
# This file only orchestrates them: timing, the F freeze key, and
# printing each composited frame. Transparent cells are plain spaces,
# so a transparent terminal shows the animated winter wallpaper behind
# the whole scene. No sound.
#
# Usage: python3 scene.py [--fps N] [--frames N] [--size WxH]
# Press F to freeze/unfreeze the whole scene (for taking a photo).
import os
import select
import shutil
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import fireworks
import padoru_layer
import snowman
from canvas import new_grid, render_ansi
from snowfall import Snowfall
from tree_layer import TreeLayer


class State:
    """Live state of the layers that animate between frames."""

    def __init__(self, tc, tr, seed=7):
        self.tree = TreeLayer()
        self.snowfall = Snowfall(tc, tr, seed=seed)
        self.dt = 0.04

    def update(self, tc, tr, t, dt):
        self.dt = dt
        self.tree.dt = dt
        self.snowfall.update(tc, tr, t, dt)


def make_canvas(tc, tr, frame, t, st):
    """Composite every layer, back to front, into one grid."""
    grid = new_grid(tc, tr)
    fireworks.draw(grid, tc, tr, t)
    st.snowfall.draw(grid, tc, tr, t)
    st.tree.draw(grid, tc, tr, t)
    snowman.draw(grid, tc, tr, t)
    padoru_layer.draw(grid, tc, tr, t, frame)
    return grid


def _poll_key():
    """Return a pressed key without blocking, or None (tty raw mode)."""
    try:
        if select.select([sys.stdin], [], [], 0)[0]:
            return os.read(sys.stdin.fileno(), 1).decode(errors="ignore")
    except Exception:
        pass
    return None


def main():
    args = sys.argv[1:]

    def opt(name, default):
        return int(args[args.index(name) + 1]) if name in args else default

    fps = opt("--fps", 24)
    max_frames = opt("--frames", 0)
    size = None
    if "--size" in args:
        w, h = args[args.index("--size") + 1].lower().split('x')
        size = (int(w), int(h))
    tc, tr = size or shutil.get_terminal_size()
    st = State(tc, tr)
    if not max_frames:
        sys.stdout.write("\x1b[?25l\x1b[2J")
    frame = 0
    iterations = 0
    scene_t = 0.0
    last = time.time()
    frozen = False
    # Raw tty mode so F is read instantly without Enter (interactive only).
    old_term = None
    if sys.stdin.isatty() and not max_frames:
        try:
            import termios
            import tty
            old_term = termios.tcgetattr(sys.stdin.fileno())
            tty.setcbreak(sys.stdin.fileno())
        except Exception:
            old_term = None
    try:
        while True:
            now = time.time()
            dt = min(0.1, now - last)
            last = now
            key = _poll_key() if old_term is not None else None
            if key and key.lower() == "f":
                frozen = not frozen
            if not size:
                tc, tr = shutil.get_terminal_size()
            if not frozen:
                scene_t += dt if iterations else 0.0
                st.update(tc, tr, scene_t, dt if iterations else 0.04)
            else:
                st.dt = 0.0  # tree snow frozen too
                st.tree.dt = 0.0
            grid = make_canvas(tc, tr, frame, scene_t, st)
            lines = render_ansi(grid)
            sys.stdout.write("\x1b[H" + "\n".join(lines) + "\x1b[J")
            sys.stdout.flush()
            if not frozen:
                frame += 1
            iterations += 1
            if max_frames and iterations >= max_frames:
                break
            time.sleep(max(0, 1.0 / fps - (time.time() - now)))
    except KeyboardInterrupt:
        pass
    finally:
        if old_term is not None:
            try:
                import termios
                termios.tcsetattr(sys.stdin.fileno(), termios.TCSADRAIN, old_term)
            except Exception:
                pass
        sys.stdout.write("\x1b[0m\x1b[?25h\n")


if __name__ == "__main__":
    main()
