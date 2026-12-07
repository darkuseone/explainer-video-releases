# l2box — коробка-подарок с мобильной Lineage 2 (green-screen шаблон)

- gen/box_img_v1.png — HeyGen create_image, gpt-image-2.6, 16:9 (1920×1088), 2 кредита HeyGen.
- gen/box_vid_v1.mp4 — HeyGen image_to_video, heygen-video-1, 6 с, 768p, prompt enhancement off, 3 кредита HeyGen.
- comp.py — вставка в зелёное: мягкий кей + despill, трекинг проёма, тень от стенок, тёплый свет на картон, подгонка цвета/зерна, удаление вотермарки шаблона (кадры 128–157), графика (лого META, «Мобильная Lineage 2», iOS · Android, «ссылка в шапке профиля»).
- build.sh — сборка l2box.mp4 (1080×1920, 14,0 с: исходник + 1 с).
