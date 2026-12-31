#!/bin/bash
# l2m08 full build: render (N procs) -> concat -> mix -> 2-pass H.264 10 Mbit/s -> ../l2m08.mp4
set -e; cd "$(dirname "$0")"
NF=$(python3 -c "import r;print(int(round(r.TOT*r.FPS)))"); P=${P:-4}; Q=$(( (NF+P-1)/P ))
mkdir -p parts; rm -f parts/p*.mkv; : > parts/list.txt
for k in $(seq 0 $((P-1))); do python3 r.py $((k*Q)) $(((k+1)*Q)) parts/p$k.mkv & echo "file 'p$k.mkv'" >> parts/list.txt; done; wait
ffmpeg -v error -y -f concat -safe 0 -i parts/list.txt -c copy parts/master.mkv
python3 mix.py
cd parts
ffmpeg -v error -y -i master.mkv -c:v libx264 -preset slow -profile:v high -pix_fmt yuv420p -g 50 -b:v 10M -maxrate 15M -bufsize 20M -pass 1 -an -f null /dev/null
ffmpeg -v error -y -i master.mkv -c:v libx264 -preset slow -profile:v high -pix_fmt yuv420p -g 50 -b:v 10M -maxrate 15M -bufsize 20M -pass 2 -an v.mp4
ffmpeg -v error -y -i v.mp4 -i ../mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart ../../l2m08.mp4
ffprobe -v error -show_entries format=duration,bit_rate -of csv=p=0 ../../l2m08.mp4
