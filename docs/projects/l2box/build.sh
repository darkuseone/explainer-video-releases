#!/bin/bash
# l2box build: frames -> composite (comp.py) -> audio (original + 1 s pad/fade, insert shimmer, chime) -> H.264 -> l2box.mp4
set -e; cd "$(dirname "$0")"
S=/tmp/claude-0/-home-user-explainer-video-releases/1daf0731-67b3-5928-83d9-53622580d33d/scratchpad/box
SRC="/root/.claude/uploads/1daf0731-67b3-5928-83d9-53622580d33d/a88da41e-aiodownloader--Baloo_Dalmatian_on_Instagram_22CHRISTMAS_GIFT_A_tr-6145795.mp4"
mkdir -p $S/fr $S/ins
[ -f $S/fr/f0001.jpg ] || ffmpeg -v error -y -i "$SRC" -q:v 2 $S/fr/f%04d.jpg
[ -f $S/ins/i0001.png ] || ffmpeg -v error -y -i gen/box_vid_v1.mp4 $S/ins/i%04d.png
python3 comp.py
SFX=/home/user/explainer-video-releases/audio/sfx
ffmpeg -v error -y -i "$SRC" -i gen/box_vid_v1.mp4 -i $SFX/ui/chime.wav -filter_complex \
 "[0:a]aresample=48000,apad=pad_dur=1.2,atrim=0:14.1,afade=t=out:st=13.3:d=0.8[a0];\
  [1:a]aresample=48000,atempo=0.8,adelay=5800|5800,volume=0.55[a1];\
  [2:a]aresample=48000,adelay=8000|8000,volume=0.35[a2];\
  [a0][a1][a2]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5[a]" -map "[a]" -ac 2 -ar 48000 $S/mix.wav
ffmpeg -v error -y -i $S/comp.mkv -i $S/mix.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 16 -profile:v high -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart l2box.mp4
ffprobe -v error -show_entries format=duration,bit_rate -of csv=p=0 l2box.mp4
