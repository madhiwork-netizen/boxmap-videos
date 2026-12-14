#!/bin/bash
# build5.sh fNN cfgfile suffix  — يولّد ويرندر ويطلع الغلاف وورقة المراجعة
set -e; N=$1; CFG=$2; SUF=${3:-}
cd /home/claude/hf
python3 -c "exec(open('$CFG').read()); exec(open('bassam_engine4.py').read())" > /tmp/b5_$N.log 2>&1
cd /home/claude/hf/bassam4_$N && mkdir -p renders
npx --yes hyperframes@0.9.70 render -o renders/BOXMAP_${N}_bassam.mp4 -f 30 --quiet >> /tmp/b5_$N.log 2>&1
cp renders/BOXMAP_${N}_bassam.mp4 /home/claude/uiv2/final3/BOXMAP_${N}_bassam${SUF}.mp4
ffmpeg -v error -y -ss 0.05 -i renders/BOXMAP_${N}_bassam.mp4 -frames:v 1 -q:v 2 /home/claude/v2m/$N/BOXMAP_${N}_cover${SUF}.jpg
python3 /home/claude/hf/sheet4.py $N $SUF >> /tmp/b5_$N.log 2>&1
echo "DONE $N"
