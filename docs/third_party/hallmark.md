# Hallmark

Источник: https://github.com/Nutlope/hallmark
Лицензия: MIT
Закреплённая версия: 04977e15f3dfd6ee4b74c887dac3eb52665d6c92 (2026-11-11)
Вердикт: **ДОБАВЛЕН условно (`sloplint` как справочный линтер), не установлен**

Дата проверки: 2026-11-28 (VBMB-7). Код читал локально на боксе; код сторонних репозиториев в этот проект НЕ скопирован, только ссылки, закреплённые коммиты и пересказ своими словами.

## Что это
Скилл «анти-AI-slop» для сайтов и детерминированный `sloplint.mjs` (правила: чистый #000/#fff, дефолтные градиенты, шаблонные композиции). Есть опциональный `imagegen.mjs` (Together API).

## Проверка безопасности
Чисто: сеть только Google Fonts/Fontshare для тем и Together API при заданном `TOGETHER_API_KEY` (мы не задаём). Eval-скрипты зовут внешние LLM API с ключами из окружения: не запускать.

## Поддержка
Последний коммит 2026-11-11 (17 дней), 62k звёзд.

## Чем поможет роликам
`node skills/hallmark/scripts/sloplint.mjs card.html` работает на боксе (проверено: ловит чистый #000/#fff как REFLEX). Часть правил веб-специфична (штамп в CSS, `overflow-x: hidden`): для видео-карточек смотреть только на цвет, типографику, дефолтные градиенты.

## Как вызывать
```bash
git clone https://github.com/Nutlope/hallmark /workspace/tools/hallmark && git -C /workspace/tools/hallmark checkout 04977e15f3dfd6ee4b74c887dac3eb52665d6c92
node /workspace/tools/hallmark/skills/hallmark/scripts/sloplint.mjs path/to/card.html
```

## Когда применять
Финальная проверка HTML-карточек и титров (рядом с `hyperframes check`).

## Чего не делать
Не использовать `/hallmark redesign` на существующих брендбуках; не включать `imagegen`.
