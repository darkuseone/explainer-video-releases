# builds/egov16b — код идеального референса sci-pop (egov16b «Эговирусы»)

Документация: `docs/scipop-ideal-reference-egov16b.md`. Релиз: https://github.com/darkuseone/explainer-video-releases/releases/tag/egov16b

- `render/render_b.py` — покадровый Pillow-рендер 1080×1920 25 fps (фон, стекло, чипы, kinetic words, штампы, счётчики, 3D-вирус/спираль/глобус, футаж-панели, аватар, титры, сцены S1–S13, обложка в кадрах 0–2, зерно). Запуск: `python3 render_b.py <a> <z> [outdir]`.
- `mix/mix_b.py`, `mix/sfx_events.json` — VO + подложка с ducking + 188 SFX-событий.
- `cover/make_cover.py` — обложка из сгенерированного арта + крупный текст.
- `qa/sheet.py`, `qa/asr_words.txt` — контактный лист; пословные тайминги ASR для титров.
- `splice.json`, `line_timing.json`, `windows.json` — склейка правки ударения «странне́е», тайминг строк, окна аватара.

Медиа (видео, аудио, кадры, футаж) и Mixkit-файлы не включены. Пути в скриптах указывают на `/workspace/scipop/egovirus/` на машине.
