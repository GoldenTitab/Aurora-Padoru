#!/usr/bin/env bash
# Padoru — combined winter terminal scene launcher.
# No argument: the full combined scene (tree + Padoru + fireworks +
# snowfall + snowman together). Press F inside the scene to freeze it
# for a photo, F again to resume. No sound.
set -u
cd "$(dirname "$0")"
scene="${1:-scene}"
case "$scene" in
  scene|all) python3 scene.py ;;
  tree) python3 tree3d.py ;;
  padoru) python3 padoru.py --text ;;
  fireworks) python3 fireworks.py ;;
  *)
    echo "Usage: ./run.sh [scene|tree|padoru|fireworks]"
    echo "  scene      combined winter scene (default)"
    echo "  tree       3D ASCII Christmas tree only"
    echo "  padoru     transparent Padoru only"
    echo "  fireworks  fireworkrs fireworks only"
    exit 1
    ;;
esac
