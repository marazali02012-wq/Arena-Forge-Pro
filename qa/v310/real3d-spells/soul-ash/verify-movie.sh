#!/usr/bin/env bash
set -euo pipefail
f=Can-Kullesmesi-once-sonra.mp4
ffmpeg -v error -i "$f" -f null -
ffprobe -v error -select_streams v:0 -count_frames -show_entries stream=width,height,r_frame_rate,nb_read_frames,duration -of json "$f"
sha256sum "$f"
wc -c "$f"
