#!/bin/bash
set -e; ID=$1; cd /home/claude/uiv2; D=out/$ID
if [[ $ID == v* ]]; then N=${ID:1}; SRC=/home/claude/v2m/$N; CB=BOXMAP_v2_s$N; else SRC=/home/claude/m4357/$ID; CB=BOXMAP_m$ID; fi
NAME=${CB}_ui
python3 eng.py $ID $D/v.mp4 0 >/dev/null 2>&1
python3 eng.py mix $ID
ffmpeg -v error -y -i $D/v.mp4 -i $D/mix.wav -c:v copy -c:a aac -b:a 192k -shortest $D/${NAME}_nocover.mp4
cp $SRC/${CB}_cover.jpg $D/
bash /home/claude/addintro.sh /home/claude/uiv2/$D $NAME $CB
