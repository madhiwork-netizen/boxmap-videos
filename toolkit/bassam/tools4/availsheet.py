# availsheet.py NN out — صفحات مصغّرات الصور المسموحة لمقطع NN (مع آخر ظهور)
import sys, os, subprocess, concurrent.futures as cf
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, '/home/claude/hf/tools4'); from order import avail, ORDER
NN, out = sys.argv[1], sys.argv[2]; skip = set(sys.argv[3:])
A = avail(NN); ks = sorted(A, key=lambda k: (A[k], k))
ks = [k for k in ks if k not in skip and k != 'pexels:12955822']
os.makedirs('/tmp/th', exist_ok=True)
def th(k):
    src, i = k.split(':', 1); p = f'/tmp/th/{src}_{i}.jpg'
    if os.path.exists(p) and os.path.getsize(p) > 1000: return p
    if src == 'unsplash': u = f'https://images.unsplash.com/photo-{i}?w=420&q=70&fm=jpg'
    elif src == 'pexels': u = f'https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&cs=tinysrgb&w=420'
    else: u = f'https://images.pexels.com/videos/{i}/pexels-photo-{i}.jpeg?auto=compress&w=420'
    subprocess.run(['curl', '-s', '-m', '30', '-o', p, u]); return p
with cf.ThreadPoolExecutor(12) as ex: ps = list(ex.map(th, ks))
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 15); C = 8; TS = 225; outs = []
for s in range(0, len(ks), 48):
    g = list(zip(ks, ps))[s:s + 48]; S = Image.new('RGB', (C * TS, ((len(g) + C - 1) // C) * (TS + 36)), 'white'); d = ImageDraw.Draw(S)
    for j, (k, p) in enumerate(g):
        x = (j % C) * TS; y = (j // C) * (TS + 36)
        try: im = Image.open(p).convert('RGB'); im.thumbnail((TS - 4, TS - 4)); S.paste(im, (x + 2, y + 2))
        except Exception: d.text((x + 10, y + 90), 'ERR', fill='red', font=F)
        lp = A[k]; d.text((x + 2, y + TS), f"{s+j}:{k.replace('pexels-video:','v:').replace('unsplash:','u:').replace('pexels:','')[:24]}", fill='red', font=F)
        d.text((x + 2, y + TS + 17), ORDER[lp] if lp >= 0 else 'pre', fill='blue', font=F)
    o = f'{out}_{s//48}.jpg'; S.save(o, quality=80); outs.append(o)
import json; json.dump(ks, open(out + '.json', 'w')); print(len(ks), ' '.join(outs))
