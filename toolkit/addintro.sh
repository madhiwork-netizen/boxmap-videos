#!/bin/bash
# usage: addintro.sh DIR VIDEO_BASENAME PREFIX
set -e; cd "$1"; V="$2"; P="$3"
python3 /home/claude/intro/make_intro.py "${P}_cover.jpg" /tmp/claude-0/intro_$P
ffmpeg -v error -y -i "${V}_nocover.mp4" -framerate 30 -i /tmp/claude-0/intro_$P/c_%02d.png -filter_complex \
 "[0:v]setsar=1,fps=30,tpad=start_duration=0.2:start_mode=clone[v];[1:v]format=rgba,setpts=PTS-STARTPTS[c];[v][c]overlay=0:0:eof_action=pass,format=yuv420p[ov];[0:a]adelay=200:all=1[oa]" \
 -map "[ov]" -map "[oa]" -c:v libx264 -preset veryfast -crf 18 -c:a aac -b:a 192k "$V.mp4"
cp "${P}_cover.jpg" "${P}_thumbnail.jpg"
echo "$V $(ffprobe -v error -show_entries format=duration -of csv=p=0 $V.mp4)"
