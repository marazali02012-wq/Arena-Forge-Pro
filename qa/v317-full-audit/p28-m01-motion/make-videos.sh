#!/bin/bash
set -euo pipefail
dest=${1:-evidence}
mkdir -p "$dest"
for case in 740-lane1 800-lane1 740-lane0-grave 800-lane2-special; do
 tag=
 [[ "$case" == *-*grave || "$case" == *-*special ]] && tag=-edge
 ffmpeg -nostdin -v error -y -framerate 25 -start_number 1 -i "before${tag}/$case/%04d.jpg" -framerate 25 -start_number 1 -i "after${tag}/$case/%04d.jpg" -filter_complex "[0:v][1:v]hstack" -an -c:v libx264 -threads 2 -preset fast -crf 21 -pix_fmt yuv420p "$dest/$case.mp4"
 ffprobe -v error -show_entries stream=width,height,nb_frames,r_frame_rate -of compact "$dest/$case.mp4"
done
