#!/usr/bin/env bash
# Yeni bir oturumda bir kez çalıştır: araçların bağımlılıklarını kurar.
set -e
pip install -q -r requirements.txt
command -v ffmpeg >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg)
ls /usr/share/fonts/opentype/inter/Inter-Bold.otf >/dev/null 2>&1 || (apt-get install -y -qq fonts-inter || true)
node -e "require('playwright')" 2>/dev/null || npm i -g playwright
echo "kurulum tamam"
