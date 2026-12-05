#!/bin/bash
set -euo pipefail
old=$1 new=$2 out=$3
dir=$(mktemp -d);trap 'rm -rf "$dir"' EXIT
for pair in ally enemy; do
 a="$old/motion/base/$pair"; b="$new/motion/candidate/$pair"
 f=$(find "$a" -name '*.png' -printf '%f\n'|sort|head -1|sed -e 's/\.png$//' -e 's/^0*//')
 XDG_CACHE_HOME="$dir" ffmpeg -v error -framerate 8 -start_number "$f" -i "$a/%04d.png" -framerate 8 -start_number "$f" -i "$b/%04d.png" \
 -filter_complex "[0:v]scale=360:176:flags=lanczos,setsar=1[l];[1:v]scale=360:176:flags=lanczos,setsar=1[r];[l][r]hstack,pad=720:224:0:48:color=0x111321,drawtext=text='ESKI':x=18:y=15:fontsize=20:fontcolor=white,drawtext=text='YENI / IKI 3D TEMAS':x=378:y=15:fontsize=20:fontcolor=0xccedff" \
 -c:v libx264 -pix_fmt yuv420p -preset fast -crf 19 -r 32 "$dir/$pair.mp4"
done
printf "file '%s'\n" "$dir/ally.mp4" "$dir/enemy.mp4" > "$dir/parts"
ffmpeg -v error -f concat -safe 0 -i "$dir/parts" -c copy -movflags +faststart "$out"
ffmpeg -nostdin -v error -i "$out" -f null -
