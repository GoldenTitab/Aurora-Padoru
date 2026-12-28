# Padoru

A combined winter terminal scene in one terminal with one command: a
spinning 3D ASCII Christmas tree in the centre, a transparent chibi
Padoru travelling left to right, exact terminal fireworks in the sky on
the left and right, gentle snowfall, and a blinking snowman beside the
tree — made to run in a fullscreen transparent terminal over an animated
winter wallpaper.

Part of the Aurora brand by [GoldenTitab](https://github.com/GoldenTitab).

![Preview](preview.png)

## Run

Make your terminal transparent and fullscreen (F11), then:

```bash
./run.sh            # the combined scene (everything together)
./run.sh tree       # only the 3D ASCII Christmas tree
./run.sh padoru     # only the transparent Padoru animation
./run.sh fireworks  # only the fireworkrs fireworks
```

Or run the combined scene directly:

```bash
python3 scene.py
```

- Press **F** to freeze the whole scene (for taking a photo); press
  **F** again to resume exactly where it stopped.
- Stop with `Ctrl+C`.
- There is no sound.

Requirements: Python 3, standard library only. No external binaries.

## How it works

Every part is a separate module; they work together on one shared
canvas, composited back to front. Transparent cells are plain spaces, so
the wallpaper shows through, and each cell's colour is isolated so no
layer's colours bleed into another.

- `scene.py` — orchestrator only: timing, the **F** freeze key, and
  printing each composited frame.
- `canvas.py` — the shared grid and ANSI renderer with per-cell colour
  isolation.
- `fireworks.py` — the exact
  [crisidev/fireworkrs](https://github.com/crisidev/fireworkrs)
  animation: its original 150 frame files live verbatim in
  `fireworkrs/fireworks/` (original characters, 256-colour codes and
  50 ms/frame timing). In the combined scene two fireworks sit in the
  sky, left and right, with the centre left empty.
- `snowfall.py` — gentle full-screen snow behind everything else.
- `tree3d.py` — the exact
  [alishsharma17/Ascii-Chrsitmas-Tree](https://github.com/alishsharma17/Ascii-Chrsitmas-Tree)
  rotating 3D ASCII Christmas tree; only the message was changed to
  `AURORA • CODE • WINTER` (and the original TikTok line removed).
- `tree_layer.py` — places the tree in the combined scene.
- `snowman.py` — the
  [benjilx/cli-kit](https://github.com/benjilx/cli-kit) snowman beside
  the tree, static and only blinking.
- `padoru.py` — 98 transparent frames (24 fps) rendered as truecolor
  half-blocks; the source video's background was colour-keyed out so
  only the character remains.
- `padoru_layer.py` — moves Padoru across the scene, left to right.
- `run.sh` — launcher for the combined scene or a single part.

## Credits

- Christmas tree:
  [alishsharma17/Ascii-Chrsitmas-Tree](https://github.com/alishsharma17/Ascii-Chrsitmas-Tree)
  (MIT License, see `LICENSE`).
- Fireworks:
  [crisidev/fireworkrs](https://github.com/crisidev/fireworkrs)
  (MIT License, see `fireworkrs/LICENSE`); original frames bundled
  verbatim.
- Snowman:
  [benjilx/cli-kit](https://github.com/benjilx/cli-kit)
  (MIT License, see `LICENSE-cli-kit`).
- Padoru: fan-made, non-commercial. The character belongs to its
  respective owners (Fate/EXTRA — Nero Claudius); frames were extracted
  and background-removed from a fan video for this terminal animation.

## License

MIT for the code in this repository, except the Padoru artwork noted
above. Bundled third-party parts keep their original MIT licenses
(`LICENSE`, `LICENSE-cli-kit`, `fireworkrs/LICENSE`).
