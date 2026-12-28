#!/usr/bin/env python3
"""Shared terminal canvas for the Padoru winter scene.

Every layer module (fireworks, snowfall, tree, snowman, Padoru) draws
into the same grid of cells. A cell is ``(char, fg, bg)`` where fg/bg are
either ``None`` (transparent), an ``(r, g, b)`` truecolor tuple, or
``('ansi', code)`` for an exact 256-color code kept from an original
project. Transparent cells stay plain spaces, so a transparent terminal
shows the wallpaper behind the scene. The renderer resets SGR before
every coloured cell, so no layer's colours can bleed into another layer.
"""


def new_grid(tc, tr):
    """Return a fresh tc x tr grid of transparent cells."""
    return [[(' ', None, None)] * tc for _ in range(tr)]


def put(grid, tc, tr, x, y, ch, fg=None, bg=None):
    x, y = int(round(x)), int(round(y))
    if 0 <= x < tc and 0 <= y < tr:
        grid[y][x] = (ch, fg, bg)


def render_ansi(grid):
    """Render a grid to ANSI lines, isolating every cell's colours."""
    lines = []
    for row in grid:
        out = []
        last = None
        for ch, fg, bg in row:
            if ch == ' ' and fg is None and bg is None:
                if last is not None:
                    out.append("\x1b[0m")
                    last = None
                out.append(' ')
                continue
            if fg and fg[0] == 'ansi':
                code = f"\x1b[0m\x1b[{fg[1]}m"
                if code != last:
                    out.append(code)
                    last = code
                out.append(ch)
                continue
            code = ""
            if fg:
                code += f"38;2;{fg[0]};{fg[1]};{fg[2]}"
            if bg:
                code += (";" if code else "") + f"48;2;{bg[0]};{bg[1]};{bg[2]}"
            code = f"\x1b[0m\x1b[{code}m" if code else "\x1b[0m"
            if code != last:
                out.append(code)
                last = code
            out.append(ch)
        out.append("\x1b[0m")
        lines.append("".join(out))
    return lines
