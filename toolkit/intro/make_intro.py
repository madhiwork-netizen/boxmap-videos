# يصنع مقدمة الغلاف: 0.2 ث الغلاف بزوم خفيف ثم 0.1 ث ينطلق (يكبر ويختفي) فوق بداية الهوك
import sys, os, subprocess
from PIL import Image
cover, outdir = sys.argv[1], sys.argv[2]
os.makedirs(outdir, exist_ok=True)
im = Image.open(cover).convert('RGBA'); W, H = im.size
for i in range(9):
    t = i / 30
    if t < 0.2: s = 1 + 0.1 * t; a = 1.0
    else:
        k = (t - 0.2) / 0.1; s = 1.02 + 0.18 * k; a = max(0.0, 1 - k)
    fr = im.resize((int(W * s), int(H * s)), Image.LANCZOS)
    x = (fr.width - W) // 2; y = (fr.height - H) // 2
    fr = fr.crop((x, y, x + W, y + H))
    if a < 1: fr.putalpha(fr.getchannel('A').point(lambda v: int(v * a)))
    fr.save(f'{outdir}/c_{i:02d}.png')
