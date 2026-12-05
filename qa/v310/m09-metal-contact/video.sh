#!/bin/bash
set -euo pipefail
old=$1 new=$2 out=$3
dir=$(mktemp -d);trap 'rm -rf "$dir"' EXIT
for team in ally enemy; do
 ffmpeg -v error -framerate 16 -start_number 23 -i "$old/motion/$team/%04d.jpg" -framerate 16 -start_number 23 -i "$new/motion/$team/%04d.jpg" \
  -filter_complex "[0:v]scale=360:255:flags=lanczos,setsar=1[l];[1:v]scale=360:255:flags=lanczos,setsar=1[r];[l][r]hstack,pad=720:300:0:45:color=0x111321,drawtext=text='ESKI':x=16:y=12:fontsize=22:fontcolor=white,drawtext=text='YENI   /   NORMAL':x=378:y=12:fontsize=22:fontcolor=0xe1d1ff" \
  -c:v libx264 -pix_fmt yuv420p -preset fast -crf 21 -r 32 "$dir/$team.mp4"
done
printf "file '%s'\n" "$dir/ally.mp4" "$dir/enemy.mp4" >"$dir/parts"
ffmpeg -v error -f concat -safe 0 -i "$dir/parts" -c copy -movflags +faststart "$out"
ffmpeg -nostdin -v error -i "$out" -f null -
