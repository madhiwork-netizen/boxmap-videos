#!/bin/bash
# Restore the BOXMAP video toolkit to the paths the engine expects (/home/claude/...)
set -e; SRC="$(cd "$(dirname "$0")" && pwd)"
for d in uiv2 collage intro covers_new v13; do mkdir -p /home/claude/$d; cp -rn "$SRC/$d/." /home/claude/$d/; done
cp -n "$SRC/addintro.sh" /home/claude/addintro.sh; cp -n "$SRC/BOXMAP_logo_horizontal.png" /home/claude/
mkdir -p /home/claude/v2m /home/claude/uiv2/out /home/claude/uiv2/final3 /tmp/claude-0
python3 -c "import PIL, numpy" 2>/dev/null || pip install pillow numpy --break-system-packages -q
mkdir -p /home/claude/tools /home/claude/hf/bm35m; cp -rn "$SRC/tools/." /home/claude/tools/; cp -rn "$SRC/lens/." /home/claude/hf/bm35m/
cp -f "$SRC/uiv2/image_log.json" /home/claude/uiv2/image_log.json
# التسجيلات والسكريبتات (حالة الفريق)
R="$(cd "$SRC/.." && pwd)"; [ -d "$R/state/v2m" ] && cp -rn "$R/state/v2m/." /home/claude/v2m/
mkdir -p /home/claude/v2; [ -f "$R/state/BOXMAP_scripts_22-81.md" ] && cp -n "$R/state/BOXMAP_scripts_22-81.md" "$R/state/team_state.md" /home/claude/v2/
cp -n "$SRC/uiv2/idea_log.json" /home/claude/uiv2/idea_log.json 2>/dev/null
echo "BOXMAP toolkit installed"
