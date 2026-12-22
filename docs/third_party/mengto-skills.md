# Meng To Skills

Источник: https://github.com/MengTo/Skills
Лицензия: MIT
Закреплённая версия: 059d2d4b20f50db3927977994118244d051afb4b (2026-11-29 по времени автора)
Вердикт: **ДОБАВЛЕН как каталог, выборочно (репо 314 МБ, 1996 файлов: не клонируем целиком в проект)**

Дата проверки: 2026-11-28 (VBMB-7). Код читал локально на боксе; код сторонних репозиториев в этот проект НЕ скопирован, только ссылки, закреплённые коммиты и пересказ своими словами.

## Что это
Коллекция из сотен markdown-скиллов: UI/веб-дизайн, 3D/Three.js, game-combat VFX, иллюстрации (14 SVG-стилей), `html-reel`, `html-explainer-video`, `video-editing/*`, `ui/no-ai-design-slop`, `ui/audit-ai-design-slop`.

## Проверка безопасности
Скиллы — текст, но рядом лежат Node/Python-скрипты захвата (puppeteer/CDP, `install.sh` копирует инструменты в `.dream-loop/` чужого чекаута). Ничего скрытого не нашли, но многое привязано к его личному стеку (Fil-редактор, Seedance, RunPod, аватар самого Meng To). Такое не использовать.

## Поддержка
Очень активно (коммит в день аудита, 8.5k звёзд).

## Чем поможет роликам
Полезные пункты: `ui/no-ai-design-slop` и `ui/audit-ai-design-slop` (проверка карточек/инфографики на «нейрослоп»), `illustration/illustration-ink-sketch`, `illustration-halftone-line`, `illustration-outlined-cartoon` (стили для научпоп-вставок), `media/html-reel` (структура 9:16 с резкой «на слово»), `video-editing/long-video-to-short` (идеи по субтитрам), `game-combat/*` (как читаются VFX умений).

## Как вызывать
Читать нужные SKILL.md точечно через raw.githubusercontent.com на закреплённом коммите или sparse-checkout: `git clone --filter=blob:none --sparse https://github.com/MengTo/Skills && git sparse-checkout set agent-skills/ui agent-skills/illustration agent-skills/media`.

## Когда применять
Проектирование карточек и стилей иллюстраций; аудит финальных кадров на штампы AI-дизайна.

## Чего не делать
Не использовать скиллы про его аватар, посты в соцсети (`short-release`, `tiktok-post`: публикация только с разрешения), RunPod/Seedance (платное). Не копировать его палитру в каналы Маркуса.
