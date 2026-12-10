#!/usr/bin/env bash
# Yeni bir oturumda bir kez çalıştır: araçların bağımlılıklarını kurar.
set -e
pip install -q -r requirements.txt
command -v ffmpeg >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg)
ls /usr/share/fonts/opentype/inter/Inter-Bold.otf >/dev/null 2>&1 || (apt-get install -y -qq fonts-inter || true)
# Metne bakma kontrolü (projeler/nike/gaze.py) için: EGL kütüphanesi ve yüz modeli
dpkg -s libegl1 >/dev/null 2>&1 || apt-get install -y -qq libegl1 libgles2 || true
[ -f face_landmarker.task ] || curl -sSfL -o face_landmarker.task https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task || true
node -e "require('playwright')" 2>/dev/null || npm i -g playwright
echo "kurulum tamam"
