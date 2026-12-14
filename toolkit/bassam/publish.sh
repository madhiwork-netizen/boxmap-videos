#!/bin/bash
# publish.sh "f02:_v2 f03:" "commit message"
set -e; R=/home/claude/boxmap-videos
for j in $1; do N=${j%%:*}; S=${j#*:}
  cp /home/claude/uiv2/final3/BOXMAP_${N}_bassam${S}.mp4 $R/videos/f/
  cp /home/claude/v2m/$N/BOXMAP_${N}_cover${S}.jpg $R/videos/f/
done
mkdir -p $R/toolkit/bassam/cfg_b5 $R/toolkit/bassam/tools4
cp /home/claude/hf/cfg_b5/*.py $R/toolkit/bassam/cfg_b5/; mkdir -p $R/toolkit/bassam/cfg_b6; cp /home/claude/hf/cfg_b6/*.py $R/toolkit/bassam/cfg_b6/
cp /home/claude/hf/tools4/*.py /home/claude/hf/tools4/pool.json /home/claude/hf/tools4/taken.json $R/toolkit/bassam/tools4/
cp /home/claude/hf/build5.sh /home/claude/hf/queue.sh /home/claude/hf/publish.sh /home/claude/hf/bassam_engine4.py $R/toolkit/bassam/
cp /home/claude/uiv2/image_log.json /home/claude/uiv2/idea_log.json $R/toolkit/uiv2/
cd $R && git add -A videos/f toolkit && git commit -q -m "$2" && git -c push.negotiate=true push -q 2>&1 | tail -2; git log --oneline -1
