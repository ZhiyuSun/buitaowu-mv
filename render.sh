#!/bin/bash
# 渲染全片并合上音乐。
#   ./render.sh              渲染所有片段
#   ./render.sh "4 5 6"      只重渲染第 4、5、6 段，其余沿用上次的结果
# 每段 400 帧（约 13.3 秒），共 16 段。JOBS 是并行进程数，默认为 CPU 核数。
set -euo pipefail
cd "$(dirname "$0")"
SONG="${MV_SONG:-assets/song.mp3}"
JOBS="${JOBS:-$(nproc 2>/dev/null || sysctl -n hw.ncpu)}"
LAST=15
PARTS="${1:-$(seq -s ' ' 0 $LAST)}"
[ -f "$SONG" ] || { echo "找不到歌曲：$SONG（或设置 MV_SONG）" >&2; exit 1; }
[ -f build/eq.npy ] || python3 analyze.py
mkdir -p build/ch out
printf '%s\n' $PARTS | xargs -P "$JOBS" -I{} bash -c \
  'python3 film.py clip $(( {} * 400 )) $(( {} * 400 + 400 )) "$(printf "build/ch/%02d.mp4" {})"'
: > build/list.txt
for i in $(seq 0 $LAST); do printf "file 'ch/%02d.mp4'\n" "$i" >> build/list.txt; done
ffmpeg -v error -y -f concat -i build/list.txt -c copy build/video.mp4
# 先解码成 wav，去掉 mp3 自带的起始延迟，画面才能和拍点对齐
ffmpeg -v error -y -i "$SONG" build/song.wav
ffmpeg -v error -y -i build/video.mp4 -i build/song.wav -map 0:v -map 1:a -c:v copy \
  -af afade=t=out:st=212.3:d=0.9 -c:a aac -b:a 256k -movflags +faststart -shortest out/mv.mp4
echo "完成：out/mv.mp4"
