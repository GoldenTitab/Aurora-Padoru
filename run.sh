#!/usr/bin/env bash
# Padoru — combined photo scene launcher
# Scenes: tree (3D ASCII Christmas tree), padoru (transparent chibi), fireworks (fireworkrs), all (cycle)
set -u
cd "$(dirname "$0")"
scene="${1:-menu}"
run_tree() { python3 tree3d.py; }
run_padoru() { python3 padoru.py --sound --text; }
run_fireworks() {
  if command -v fireworkrs >/dev/null 2>&1; then fireworkrs fireworks -1
  elif [ -x "$HOME/.cargo/bin/fireworkrs" ]; then "$HOME/.cargo/bin/fireworkrs" fireworks -1
  else echo "fireworkrs هنوز نصب نیست"; sleep 2; fi
}
case "$scene" in
  tree) run_tree ;;
  padoru) run_padoru ;;
  fireworks) run_fireworks ;;
  all)
    echo "هر صحنه با Ctrl+C تموم می‌شه و بعدی شروع می‌شه: درخت، پادورو، آتش‌بازی"
    sleep 2; run_tree; run_padoru; run_fireworks ;;
  *)
    echo "Padoru"
    echo "1) درخت کریسمس سه‌بعدی"
    echo "2) پادورو"
    echo "3) آتش‌بازی fireworkrs"
    echo "4) همه پشت سر هم"
    read -rp "انتخاب: " choice
    case "$choice" in
      1) run_tree ;; 2) run_padoru ;; 3) run_fireworks ;;
      4) run_tree; run_padoru; run_fireworks ;;
      *) echo "نامعتبر" ;;
    esac ;;
esac
