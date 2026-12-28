# Padoru

A fun winter terminal scene: a spinning 3D ASCII Christmas tree, a transparent
chibi Padoru animation, and optional terminal fireworks — made to run in a
fullscreen transparent terminal over an animated winter wallpaper.

Part of the Aurora brand by [GoldenTitab](https://github.com/GoldenTitab).

## Run

Make your terminal transparent and fullscreen (F11), then:

```bash
./run.sh            # menu
./run.sh tree       # 3D ASCII Christmas tree
./run.sh padoru     # Padoru animation with sound
./run.sh fireworks  # fireworkrs fireworks (if installed)
./run.sh all        # all scenes in sequence
```

Stop any scene with `Ctrl+C`.

Requirements: Python 3 (standard library only). The Padoru sound uses
`ffplay` (ffmpeg) if available. Fireworks need the optional external
[fireworkrs](https://github.com/crisidev/fireworkrs) binary.

## How it works

- `tree3d.py` — rotating 3D ASCII Christmas tree with falling snow,
  blinking ornaments and a golden garland, rendered with ANSI colors.
  Empty cells stay transparent, so the wallpaper shows through.
- `padoru.py` — 98 transparent frames (24 fps) rendered as truecolor
  half-blocks; transparent cells are plain spaces. The background of the
  source video was color-keyed out so only the character remains.
- `run.sh` — scene launcher/menu.

## Credits

- Christmas tree: based on
  [alishsharma17/Ascii-Chrsitmas-Tree](https://github.com/alishsharma17/Ascii-Chrsitmas-Tree)
  (MIT License, see `LICENSE`); message changed to
  `AURORA • CODE • WINTER`.
- Fireworks: optional external
  [crisidev/fireworkrs](https://github.com/crisidev/fireworkrs)
  (not bundled in this repo).
- Padoru: fan-made, non-commercial. The character and the
  "Padoru Padoru" song belong to their respective owners
  (Fate/EXTRA — Nero Claudius); frames were extracted and
  background-removed from a fan video for this terminal animation.

## License

MIT for the code in this repository, except the Padoru artwork/audio
noted above. The tree code keeps its original MIT license (`LICENSE`).
