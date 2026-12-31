#!/bin/bash
# l2m23 full build: render (N procs) -> mix -> 2-pass H.264 10 Mbit/s straight from the parts -> ../l2m23.mp4
# (no joined master: with film grain the lossless parts take ~4 GB)
# usage: ./build.sh        everything;   ./build.sh enc   only mix + encode from existing parts
set -e; cd "$(dirname "$0")"
if [ "$1" != enc ]; then
  NF=$(python3 -c "import r;print(r.NF)"); P=${P:-4}; Q=$(( (NF+P-1)/P ))
  mkdir -p parts; rm -f parts/p*.mkv; : > parts/list.txt
  for k in $(seq 0 $((P-1))); do python3 r.py $((k*Q)) $(((k+1)*Q)) parts/p$k.mkv & echo "file 'p$k.mkv'" >> parts/list.txt; done; wait
fi
python3 mix.py
cd parts
# setpts by frame number: without it the concat demuxer loses a frame at the joins and the picture drifts ahead of the voice
E="-vf setpts=N/25/TB -r 25 -c:v libx264 -preset medium -profile:v high -pix_fmt yuv420p -g 50 -b:v 10M -maxrate 15M -bufsize 20M"
ffmpeg -v error -y -f concat -safe 0 -i list.txt $E -pass 1 -an -f null /dev/null
ffmpeg -v error -y -f concat -safe 0 -i list.txt $E -pass 2 -an v.mp4
ffmpeg -v error -y -i v.mp4 -i ../mix.wav -map 0:v -map 1:a -c:v copy -af afade=t=out:st=59.6:d=0.32 -c:a aac -b:a 256k -t 59.92 -movflags +faststart ../../l2m23.mp4
ffprobe -v error -show_entries format=duration,bit_rate -of csv=p=0 ../../l2m23.mp4
