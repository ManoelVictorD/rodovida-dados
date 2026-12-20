#!/usr/bin/env bash
# Baseline visual PNG 1440/768/390 (ESP-03/14): screenshot real do
# Chrome do runner contra baselines versionadas; diff reprova.
# Sem baseline: gera em /tmp e falha alto pedindo commit revisado
# (nunca passa em silencio nem atualiza sozinho).
set -euo pipefail
CHROME="${CHROME_PATH:-$(command -v google-chrome || command -v chromium || command -v chromium-browser)}"
python3 -m http.server 4173 --directory docs --bind 127.0.0.1 >/dev/null 2>&1 &
SERVIDOR=$!
trap 'kill $SERVIDOR' EXIT
for i in $(seq 1 30); do curl -sf http://127.0.0.1:4173/ >/dev/null && break; sleep 0.5; done
mkdir -p /tmp/visual-atual tests/visual-baselines
falhou=0
for vp in "desktop 1440 900" "tablet 768 1024" "celular 390 844"; do
  set -- $vp
  "$CHROME" --headless=new --no-sandbox --disable-gpu --hide-scrollbars \
    --force-device-scale-factor=1 --window-size="$2,$3" \
    --virtual-time-budget=5000 --screenshot="/tmp/visual-atual/$1.png" \
    http://127.0.0.1:4173/ >/dev/null 2>&1
  if [ -f "tests/visual-baselines/$1.png" ]; then
    python3 scripts/visual_compare.py "tests/visual-baselines/$1.png" \
      "/tmp/visual-atual/$1.png" 0.02 || falhou=1
  else
    echo "baseline ausente: tests/visual-baselines/$1.png (gerada em /tmp/visual-atual/$1.png; revisar e commitar)"
    falhou=1
  fi
done
exit $falhou
