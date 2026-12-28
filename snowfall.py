#!/usr/bin/env python3
"""Gentle snowfall layer for the Padoru winter scene.

Sparse, slow flakes (mostly tiny dots with a few brighter ones) drift
over the whole scene with a soft blue-white twinkle. Drawn behind the
tree and Padoru and only on cells the fireworks left empty, so the
frame stays uncluttered and no layer's colours ever mix. Driven by
scene time, so the F freeze key freezes the snow with everything else.
"""
import math
import random

from canvas import put


class Snowfall:
    def __init__(self, tc, tr, seed=7):
        self.rng = random.Random(seed)
        self.flakes = [[self.rng.uniform(0, tc), self.rng.uniform(0, tr),
                        self.rng.uniform(0.10, 0.32),
                        self.rng.choice('......***❄'),
                        self.rng.uniform(0, math.tau)]
                       for _ in range(max(24, min(64, tc // 3)))]

    def update(self, tc, tr, t, dt):
        for s in self.flakes:
            s[1] += s[2] * dt * 4.5
            s[0] += math.sin(t * 0.7 + s[4]) * dt * 0.8
            if s[1] >= tr:
                s[1] = -0.5
                s[0] = self.rng.uniform(0, tc)
            s[0] %= tc

    def draw(self, grid, tc, tr, t):
        for sx, sy, _speed, ch, phase in self.flakes:
            x, y = int(sx) % tc, int(sy)
            if not (0 <= y < tr) or grid[y][x][0] != ' ':
                continue
            tw = 0.72 + 0.28 * math.sin(t * 1.6 + phase)
            base = {'❄': (245, 250, 255), '*': (215, 232, 252)}.get(
                ch, (175, 198, 232))
            put(grid, tc, tr, x, y, ch, tuple(int(c * tw) for c in base))
