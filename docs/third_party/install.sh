#!/usr/bin/env bash
# Воспроизводит локальные инструменты из docs/third_party/ на новом боксе.
# Ничего не запускается автоматически: скрипт вызывать вручную. Ключей нет и не нужно.
# Использование: bash docs/third_party/install.sh [hyperframes|laa|sakuga|rough|video-use|hallmark|all]
set -euo pipefail
TOOLS="${TOOLS:-/workspace/tools}"
mkdir -p "$TOOLS"
export DO_NOT_TRACK=1 HYPERFRAMES_NO_TELEMETRY=1 HYPERFRAMES_SKIP_SKILLS=1

pin() { # repo dir sha
  [ -d "$TOOLS/$2/.git" ] || git clone -q "https://github.com/$1.git" "$TOOLS/$2"
  git -C "$TOOLS/$2" fetch -q origin "$3" 2>/dev/null || git -C "$TOOLS/$2" fetch -q --unshallow 2>/dev/null || true
  git -C "$TOOLS/$2" checkout -q "$3"
  echo "pinned $2 @ $(git -C "$TOOLS/$2" rev-parse --short HEAD)"
}

what="${1:-all}"
want() { [ "$what" = all ] || [ "$what" = "$1" ]; }

if want hyperframes; then
  # CLI не клонируем: npx с закреплённой версией. Проверка:
  npx --yes hyperframes@0.9.104 --version
fi
if want laa; then
  pin JDhruv14/line-art-animation line-art-animation f9be468823ce9efa763be038dca1a90077d2404e
  (cd "$TOOLS/line-art-animation" && npm ci --no-audit --no-fund)
fi
if want sakuga; then
  pin finktheartist/sakuga-vfx sakuga-vfx 58e1fae697fde98957d4bdad21e9ae8184bed7bf
fi
if want rough; then
  mkdir -p "$TOOLS/rough-smoke" && (cd "$TOOLS/rough-smoke" && { [ -f package.json ] || npm init -y >/dev/null; } && npm i --no-audit --no-fund roughjs@4.6.6)
fi
if want video-use; then
  pin browser-use/video-use video-use 43cfc566833548093455c9d4a46bd69913b7e552
fi
if want hallmark; then
  pin Nutlope/hallmark hallmark 04977e15f3dfd6ee4b74c887dac3eb52665d6c92
fi
echo "done. ffmpeg: $TOOLS/ffmpeg-7.0.2-amd64-static (уже на боксе); Chrome: /usr/bin/google-chrome"
