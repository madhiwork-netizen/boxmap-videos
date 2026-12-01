# BOXMAP video toolkit
محرّك فيديوهات بوكس ماب (قالب كروت UI). للتثبيت في جلسة جديدة:
```
git clone --depth 1 https://github.com/madhiwork-netizen/boxmap-videos /home/claude/boxmap-videos
bash /home/claude/boxmap-videos/toolkit/install.sh
```
- المحرك: /home/claude/uiv2/eng.py ، المواصفات: /home/claude/uiv2/specs/vNN.py
- البناء: `cd /home/claude/uiv2 && ./build1.sh vNN` (يحتاج /home/claude/v2m/NN/{transcript.json,vo.mp3,BOXMAP_v2_sNN_cover.jpg})
- ورقة المراجعة: `python3 sheet.py vNN`
- الغلاف: `covers_new/grid.py` ← grid_cover([(نص, مفتاح؟)...], False, True)
