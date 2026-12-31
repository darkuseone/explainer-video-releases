# l2m07 — «Армия в подштанниках» (Bartz war, от первого лица)

- `script.md` — сценарий с фактчеком (утверждён), `sb/` — раскадровка.
- `v/` — raw.mp3 (ElevenLabs eleven_v4, NIKITA, один дубль), `trim.py` (паузы по пунктуации сценария: точка 0,42 с, абзац 0,62 с, кульминации 0,8 с), rubberband ×1,12 + тёплая цепочка + loudnorm → story.wav / cta.wav; words.json (faster-whisper), av.wav (аудио клипа аватара), words_av.json, words_cta.json.
- `m/` — music.mp3 (ElevenLabs eleven_music_v2_5: напряжение → кульминация ~38 с → обрыв 42,5 с → пианино), sfx_marker/battle/slash.mp3 (eleven_text_to_sound_v3).
- `b/prep.py` — футаж в кадры: TikTok @l2meta_net (dk, lava, castle, walls, throne, field, town), красный телефон из окна роликов l2m05/l2m06 (r_*), клип аватара l2m01 v2 (0–3,5 с, без «пиши L2 в комментах»), из l2m02: giran, charsel. Кадры с разработчиком (hook, hook2, tail) не используются.
- `b/r.py` — рендер: окно 16:9 ↔ вертикаль, бумажные записки, маркерные дудлы, инфографика (налог, флаг, счёт смертей, HP DK), кинетические субтитры (центр y=1232, выше UI соцсетей), hero-слова, финал как в l2m06.
- `b/mix.py` — микс; `b/build.sh` — полная сборка → `l2m07.mp4`.
