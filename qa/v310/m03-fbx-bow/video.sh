#!/bin/bash
set -euo pipefail
old=$1 new=$2 out=$3
dir=$(mktemp -d);trap 'rm -rf "$dir"' EXIT
for spec in 'normal ally 13 54 NORMAL' 'skill enemy 1 150 DONDURAN'; do
 read -r mode team start crop label <<<"$spec"
 XDG_CACHE_HOME="$dir" ffmpeg -v error -framerate 12 -start_number "$start" -i "$old/motion/$mode/$team/%04d.png" -framerate 12 -start_number "$start" -i "$new/motion/$mode/$team/%04d.png" \
  -filter_complex "[0:v]crop=216:128:$crop:12,scale=360:214:flags=lanczos,setsar=1[l];[1:v]crop=216:128:$crop:12,scale=360:214:flags=lanczos,setsar=1[r];[l][r]hstack,pad=720:258:0:44:color=0x101623,drawtext=text='ESKI  /  $label OK':x=12:y=12:fontsize=19:fontcolor=white,drawtext=text='FBX  /  $label OK':x=374:y=12:fontsize=19:fontcolor=0xcfefff" -c:v libx264 -pix_fmt yuv420p -preset fast -crf 19 -r 24 "$dir/$mode.mp4"
done
printf "file '%s'\n" "$dir/normal.mp4" "$dir/skill.mp4" > "$dir/parts"
ffmpeg -v error -f concat -safe 0 -i "$dir/parts" -c copy -movflags +faststart "$out"
ffmpeg -nostdin -v error -i "$out" -f null -
