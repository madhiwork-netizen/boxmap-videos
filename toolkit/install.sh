#!/bin/bash
# Restore the BOXMAP video toolkit to the paths the engine expects (/home/claude/...)
set -e; SRC="$(cd "$(dirname "$0")" && pwd)"
for d in uiv2 collage intro covers_new v13; do mkdir -p /home/claude/$d; cp -rn "$SRC/$d/." /home/claude/$d/; done
cp -n "$SRC/addintro.sh" /home/claude/addintro.sh; cp -n "$SRC/BOXMAP_logo_horizontal.png" /home/claude/
mkdir -p /home/claude/v2m /home/claude/uiv2/out /home/claude/uiv2/final3 /tmp/claude-0
python3 -c "import PIL, numpy" 2>/dev/null || pip install pillow numpy --break-system-packages -q
echo "BOXMAP toolkit installed"
