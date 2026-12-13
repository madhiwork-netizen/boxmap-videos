#!/bin/bash
N=$1; SUF=${2:-}
cd /home/claude/hf/bassam4_$N && mkdir -p renders
npx --yes hyperframes@0.9.70 render -o renders/BOXMAP_${N}_bassam.mp4 -f 30 --quiet > /tmp/r4_$N.log 2>&1
cp renders/BOXMAP_${N}_bassam.mp4 /home/claude/uiv2/final3/BOXMAP_${N}_bassam${SUF}.mp4
ffmpeg -v error -y -ss 0.05 -i renders/BOXMAP_${N}_bassam.mp4 -frames:v 1 -q:v 2 /home/claude/v2m/$N/BOXMAP_${N}_cover${SUF}.jpg
python3 /home/claude/hf/sheet4.py $N $SUF
