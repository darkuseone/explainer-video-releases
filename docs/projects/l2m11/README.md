# l2m11 — «Lineage 3 так и не вышла» (NCsoft, Bluehole, 2007–2014)

Шортс в стиле l2m10: хук, история ~55 с (160 слов, ~2,9 слова в секунду), субтитры по 1–2 слова, кадр меняется каждые 1–2 с. Собран без согласования сценария по запросу «сразу собирай».

- `script.md` — сценарий, источники (корейская пресса о деле Lineage III, Wikipedia Krafton) и что в ролике сознательно не утверждается.
- `v/`:
  - `raw.mp3` — ElevenLabs eleven_v4, голос пользователя (7fU3YUxRrVGjNaZ5dzEH), один дубль, 605 кредитов;
  - `trim.py` — паузы по индексам слов, затем rubberband ×1,26, тёплая цепочка и loudnorm → `story.wav` (55,2 с);
  - `words_chk.json` — тайминги слов, ASR по финальному `story.wav`.
- Концовка — l2m10 v2 без изменений и без новых генераций: аватар `l2m10/b/shots/av10`, видео с телефона `l2m10/b/shots/phone`, CTA `l2m10/v/cta3.wav` (`words_cta3.json`). Для сборки нужны кадры l2m10 (`l2m10/b/prep.py`, `phone_prep.py`, `fixblink.py`).
- Футаж: `shots` l2m10 (`raid2`), l2m09 (геймплей и машинима: `hg_trace`, `hg_thieves`, `hg_chair`, `hg_court` — суд только в окне 16:9 и сверху, без серьги), l2m07, l2m08. Запрещённые шоты не используются.
- `b/r.py` — движок l2m10. Графика:
  - LINEAGE III + штамп «НЕ ВЫШЛА» (хук и середина), LINEAGE III в финале;
  - цепочки карточек: NCSOFT → НОВАЯ СТУДИЯ → PUBG; ПЛАН LINEAGE III → ЯПОНСКАЯ КОМПАНИЯ;
  - карточки «LINEAGE III в разработке», «ПРОДЮСЕР LINEAGE II», BLUEHOLE, «МИЛЛИАРДЫ ВОН»;
  - штамп «УВОЛЕН», счётчик ≈ 40 РАЗРАБОТЧИКОВ, папка LINEAGE III + «СЕКРЕТНО»;
  - панель «УГОЛОВНЫЙ ПРИГОВОР», счётчик 2 000 000 000 ВОН и обратный отсчёт до 0;
  - окно «Удаление LINEAGE III», таймлайн 2007 Bluehole / 2011 TERA / 2017 PUBG / 2018 Krafton.
- `b/mix.py`:
  - та же музыкальная подложка `audio/music/CuIAqvgYvYSIBrRdLAub.mp3`, зациклена по 8 тактам, под голосом примерно на −19 дБ;
  - SFX из `audio/sfx/hq`, `sfx/warm`, тиков `sfx/ui/picker_tick_*` (счётчики тикают как колесо выбора времени iPhone);
  - итог −14 LUFS.
- `b/build.sh` → `l2m11.mp4`: 1080×1920, 25 fps, H.264 10 Мбит/с, AAC 256k.
- `publish.txt` — тексты для YouTube Shorts, TikTok и Instagram.
