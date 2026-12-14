# pool.py add <src> <tag> <<< "id|alt" lines   |  sheet <tag-regex> [out]  | used
import json, sys, os, re, subprocess, concurrent.futures as cf
from PIL import Image, ImageDraw, ImageFont
P = '/home/claude/hf/tools4/pool.json'
pool = json.load(open(P)) if os.path.exists(P) else {}
def used_ids():
    d = json.load(open('/home/claude/uiv2/image_log.json')); s = set(d.get('used_before_rule', []))
    for x in d['images']: s.add(x['id'])
    return s
def key(src, i): return f'{src}:{i}'
def thumb(k):
    src, i = k.split(':', 1); p = f'/tmp/th/{src}_{i}.jpg'; os.makedirs('/tmp/th', exist_ok=True)
    if os.path.exists(p) and os.path.getsize(p) > 1000: return p
    url = f'https://images.unsplash.com/photo-{i}?w=420&q=70&fm=jpg' if src == 'unsplash' else f'https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&cs=tinysrgb&w=420'
    subprocess.run(['curl', '-s', '-m', '30', '-o', p, url])
    return p
cmd = sys.argv[1]
if cmd == 'add':
    src, tag = sys.argv[2], sys.argv[3]; n = 0
    for line in sys.stdin:
        line = line.strip()
        if not line or '|' not in line: continue
        i, alt = line.split('|', 1); k = key(src, i.strip())
        if k not in pool: pool[k] = dict(alt=alt.strip(), tags=[tag]); n += 1
        elif tag not in pool[k]['tags']: pool[k]['tags'].append(tag)
    json.dump(pool, open(P, 'w'), ensure_ascii=False, indent=0); print('added', n, 'total', len(pool))
elif cmd == 'sheet':
    rx = re.compile(sys.argv[2]); out = sys.argv[3] if len(sys.argv) > 3 else '/tmp/sheet.jpg'
    U = used_ids(); taken = set(json.load(open('/home/claude/hf/tools4/taken.json'))) if os.path.exists('/home/claude/hf/tools4/taken.json') else set()
    ks = [k for k, v in pool.items() if any(rx.search(t) for t in v['tags']) and k not in U and k not in taken and not v.get('bad')]
    with cf.ThreadPoolExecutor(8) as ex: ps = list(ex.map(thumb, ks))
    TW, TH = 300, 300; C = 6; rows = (len(ks) + C - 1) // C
    S = Image.new('RGB', (C * TW, rows * (TH + 30)), 'white'); d = ImageDraw.Draw(S); F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
    for j, (k, p) in enumerate(zip(ks, ps)):
        x = (j % C) * TW; y = (j // C) * (TH + 30)
        try: im = Image.open(p).convert('RGB'); im.thumbnail((TW - 6, TH - 6)); S.paste(im, (x + 3, y + 3))
        except Exception: d.text((x + 10, y + 100), 'ERR', fill='red', font=F)
        d.text((x + 4, y + TH + 4), f'{j}:{k[:30]}', fill='black', font=F)
    S.save(out, quality=80); json.dump(ks, open(out + '.json', 'w')); print(out, len(ks))
elif cmd == 'bad':
    for k in sys.argv[2:]: pool[k]['bad'] = True
    json.dump(pool, open(P, 'w'), ensure_ascii=False, indent=0)
