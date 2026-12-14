# page.py prefix dir id... — صفحات 60 صورة
import sys
from PIL import Image, ImageDraw, ImageFont
pre, dr_ = sys.argv[1], sys.argv[2]; ids = sys.argv[3:]
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 17); C = 10; TS = 190; outs = []
for s in range(0, len(ids), 60):
    g = ids[s:s+60]; S = Image.new('RGB', (C*TS, ((len(g)+C-1)//C)*(TS+20)), 'white'); d = ImageDraw.Draw(S)
    for j, i in enumerate(g):
        try: im = Image.open(f'{dr_}/{i}.jpg').convert('RGB'); im.thumbnail((TS-4, TS-4))
        except Exception: continue
        x = (j%C)*TS; y = (j//C)*(TS+20); S.paste(im, (x+2, y+2)); d.text((x+2, y+TS-2), str(i), fill='red', font=F)
    o = f'{pre}_{s//60}.jpg'; S.save(o, quality=80); outs.append(o)
print(' '.join(outs))
