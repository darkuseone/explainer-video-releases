# HyperFrames

Источник: https://github.com/heygen-com/hyperframes
Лицензия: Apache-2.0
Закреплённая версия: b639c2edfed4db6e30dd82bd3f036f95271917c1 (репо 2026-11-28); CLI npm `hyperframes@0.9.104`
Вердикт: **ДОБАВЛЕН, установлен и проверен на боксе**

Дата проверки: 2026-11-28 (VBMB-7). Код читал локально на боксе; код сторонних репозиториев в этот проект НЕ скопирован, только ссылки, закреплённые коммиты и пересказ своими словами.

## Что это
HTML/CSS/GSAP → детерминированное MP4 (покадровый рендер в headless Chrome). Кроме CLI: ~450 готовых блоков и компонентов в `registry/` (переходы, капшены по словам, графики, карты, 3D, рисованные подчёркивания и стрелки `hw-*`, count-up, лоуэр-тёрды), скиллы `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`, `remotion-to-hyperframes`, `style-sampling`.

## Проверка безопасности
Код читал. Скриптов preinstall/postinstall у самого CLI нет (только `lefthook install` в dev-режиме). **Телеметрия PostHog включена по умолчанию** → всегда `export DO_NOT_TRACK=1 HYPERFRAMES_NO_TELEMETRY=1`. Сеть: Google Fonts (кэшируется), CDN gsap (jsdelivr), HeyGen API только если запускать `media-use` (платные кредиты) и `share`/`publish`/`billing`. Обфускации и чтения чужих ключей не найдено.

## Поддержка
Очень активный: коммиты в день аудита, 92k звёзд, релизы почти ежедневно (0.9.x). Версию пиним.

## Чем поможет роликам
Главный новый инструмент. Быстро собирает слоёные композиции с блюр-зонами, крупным текстом, покадровыми словными капшенами, переходами и графиками. Субпиксельные CSS-трансформы дают плавную камеру без «лесенки». Для L2 и научпопа подходит одинаково, стили разные (см. playbook).

## Как вызывать
```bash
export DO_NOT_TRACK=1 HYPERFRAMES_NO_TELEMETRY=1 HYPERFRAMES_SKIP_SKILLS=1
export PATH=/workspace/tools/ffmpeg-7.0.2-amd64-static:$PATH CHROME_PATH=/usr/bin/google-chrome
cd /workspace/tools/hf-smoke
npx --yes hyperframes@0.9.104 init <name> -e blank --resolution portrait --non-interactive --skip-skills --skip-transcribe
cd <name> && npx --yes hyperframes@0.9.104 add hw-callout-circle     # компонент из registry
npx --yes hyperframes@0.9.104 check                                   # lint + runtime + layout
npx --yes hyperframes@0.9.104 render -o out.mp4 -f 25 -q standard --quiet
```
Результат проверки: 1080×1920, h264, 25 fps. Пример композиции с блюр-леттербоксом и кириллицей: `docs/guides/examples/hyperframes_letterbox_l2.html`.

## Когда применять
Любой ролик, где нужны слоёные графика/текст/переходы. Рендерим видео без звука, звук микшируем нашим `mix.py` (−14 LUFS, музыка −19 дБ) и муксим ffmpeg.

## Чего не делать
Не запускать `media-use` генерацию музыки/голоса/аватара (платные кредиты HeyGen, нарушает правила по ElevenLabs/HeyGen). Не оформлять Pro/billing. Не использовать шейдерные WebGL-блоки без нужды: на боксе нет GPU, рендер через Mesa llvmpipe медленный. Не брать `whip-pan*`, `shutter-slam`, `rgb-glitch-text` как переходы.
