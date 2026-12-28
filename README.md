# Padoru

> A combined winter terminal scene in one command: a spinning 3D ASCII Christmas tree, a transparent chibi Padoru, terminal fireworks, gentle snowfall, and a blinking snowman.

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Standard Library Only](https://img.shields.io/badge/dependencies-stdlib%20only-brightgreen)
![Terminal](https://img.shields.io/badge/terminal-ANSI%20truecolor-purple)
![License](https://img.shields.io/badge/license-MIT-blue)

![Padoru animated preview](docs/preview.gif)

## Overview

Padoru combines several terminal animations into one scene in a single
terminal: a spinning 3D ASCII Christmas tree in the centre, a transparent
chibi Padoru travelling left to right, exact terminal fireworks in the sky
on the left and right, gentle snowfall, and a blinking snowman beside the
tree. It is made to run in a fullscreen transparent terminal over an
animated winter wallpaper — transparent cells are plain spaces, so the
wallpaper shows through. There is no sound.

Part of the Aurora brand by [GoldenTitab](https://github.com/GoldenTitab).

## Features

- **One combined scene, one command** — tree, Padoru, fireworks, snowfall,
  and snowman composited together on one shared canvas.
- **Spinning 3D ASCII Christmas tree** in the centre, with the message
  `AURORA • CODE • WINTER`.
- **Transparent chibi Padoru** travelling left to right: 98 transparent
  frames (24 fps) rendered as truecolor half-blocks, with the source
  video's background colour-keyed out so only the character remains.
- **Exact terminal fireworks** on the left and right of the sky, centre
  left empty — the original 150 frame files, characters, 256-colour codes,
  and 50 ms/frame timing, bundled verbatim.
- **Gentle full-screen snowfall** behind everything else.
- **Blinking snowman** beside the tree, static apart from the blink.
- **Per-cell colour isolation** — transparent cells are plain spaces and
  each cell's colour is isolated, so no layer's colours bleed into another
  and the wallpaper shows through.
- **Freeze key** — press **F** to freeze the whole scene (for taking a
  photo); press **F** again to resume exactly where it stopped.
- **Single-part modes** — run only the tree, only Padoru, or only the
  fireworks.
- **No sound, no dependencies** — Python 3 standard library only, no
  external binaries.

## Tech Stack

| Layer | Technology |
| --- | --- |
| Language | Python 3 (standard library only) |
| Rendering | ANSI escape codes, truecolor half-blocks, 256-colour fireworks |
| Launcher | Bash (`run.sh`) |
| Assets | Bundled firework frame files, embedded Padoru frames |

## Getting Started

### Prerequisites

- Python 3
- A terminal that supports ANSI colours (truecolor recommended); make it
  transparent and fullscreen (F11) for the intended effect over a winter
  wallpaper.

### Installation

Clone the repository and run it directly — there is nothing to install:

```bash
git clone https://github.com/GoldenTitab/Aurora-Padoru.git
cd Aurora-Padoru
./run.sh
```

### Run

Make your terminal transparent and fullscreen (F11), then run `./run.sh`
for the combined scene, or `./run.sh tree`, `./run.sh padoru`, or
`./run.sh fireworks` for a single part. Stop with `Ctrl+C`.

## Project Structure

```text
scene.py          Orchestrator only: timing, the F freeze key, printing each composited frame
canvas.py         Shared grid and ANSI renderer with per-cell colour isolation
fireworks.py      Fireworks layer (exact crisidev/fireworkrs animation)
fireworkrs/       Original 150 firework frame files, bundled verbatim, plus its LICENSE
snowfall.py       Gentle full-screen snow behind everything else
tree3d.py         Rotating 3D ASCII Christmas tree (alishsharma17/Ascii-Chrsitmas-Tree)
tree_layer.py     Places the tree in the combined scene
snowman.py        Blinking snowman beside the tree (benjilx/cli-kit)
padoru.py         98 transparent Padoru frames as truecolor half-blocks
padoru_layer.py   Moves Padoru across the scene, left to right
run.sh            Launcher for the combined scene or a single part
docs/preview.gif  Animated preview of the combined scene
preview.png       Still preview of the combined scene
LICENSE           MIT license for the Christmas tree
LICENSE-cli-kit   MIT license for the cli-kit snowman
```

Every part is a separate module; they work together on one shared canvas,
composited back to front.

## Usage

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

- Press **F** to freeze the whole scene (for taking a photo); press **F**
  again to resume exactly where it stopped.
- Stop with `Ctrl+C`.
- There is no sound.

## Contributing

Issues and pull requests are welcome. Please keep the project
standard-library-only, keep each part in its own module on the shared
canvas, and preserve the credits and licenses of the bundled third-party
parts.

## License

MIT for the code in this repository, except the Padoru artwork noted
above. Bundled third-party parts keep their original MIT licenses
(`LICENSE`, `LICENSE-cli-kit`, `fireworkrs/LICENSE`).

### Credits

- Christmas tree:
  [alishsharma17/Ascii-Chrsitmas-Tree](https://github.com/alishsharma17/Ascii-Chrsitmas-Tree)
  (MIT License, see `LICENSE`). Only the message was changed to
  `AURORA • CODE • WINTER` (and the original TikTok line removed).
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


## Author

Ali D. Shah ([@GoldenTitab](https://github.com/GoldenTitab))
