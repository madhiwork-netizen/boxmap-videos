# srcsheet.py cfgfile [out]  — ورقة الصور الأصلية لكل مشهد (لفحص الناس/الكراتين/الشعارات بالحجم الكبير)
import sys, os, subprocess
from PIL import Image, ImageDraw, ImageFont
cfg = sys.argv[1]; g = {}
exec(open(cfg).read(), g)
NN = g['NN']; out = sys.argv[2] if len(sys.argv) > 2 else f'/tmp/src_{NN}.jpg'
F = ImageFont.truetype('/home/claude/hf/bm35m/assets/fonts/somar.otf', 26)
def fimg(pid):
    os.makedirs('/tmp/alt', exist_ok=True)
    if str(pid).startswith('u:'):
        p = f'/tmp/alt/u_{pid[2:]}.jpg'
        if not os.path.exists(p): subprocess.run(['curl', '-s', '-o', p, f'https://images.unsplash.com/photo-{pid[2:]}?w=1800&q=85&fm=jpg'], check=True)
    else:
        p = f'/tmp/alt/h_{pid}.jpg'
        if not os.path.exists(p): subprocess.run(['curl', '-s', '-o', p, f'https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&cs=tinysrgb&w=1800'], check=True)
    return Image.open(p).convert('RGB')
def fvid(vid, ss):
    p = f'/tmp/vd/c_{vid}.mp4'; os.makedirs('/tmp/vd', exist_ok=True)
    if not os.path.exists(p): subprocess.run(['curl', '-sL', '-o', p, f'https://www.pexels.com/download/video/{vid}/'], check=True)
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout or 8)
    fr = []
    for t in [ss, ss + 1.5, ss + 3, min(ss + 5, d - 0.2)]:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', p, '-frames:v', '1', '-vf', 'scale=900:-2', '/tmp/_sf.jpg'], check=True)
        fr.append(Image.open('/tmp/_sf.jpg').convert('RGB'))
    W_ = sum(f.width for f in fr) // 2; H_ = max(f.height for f in fr) * 2
    c = Image.new('RGB', (fr[0].width * 2, fr[0].height * 2), 'white')
    for j, f in enumerate(fr): c.paste(f, ((j % 2) * fr[0].width, (j // 2) * fr[0].height))
    return c
items = []
for k, S in enumerate(g['L']):
    for j, X in enumerate(S['parts']):
        ms = X.get('m'); ms = ms if isinstance(ms, list) else ([ms] if ms else [])
        if X.get('box'): ms = ms + [X['box']]
        for m in ms:
            lab = f"L{k+1}{'abcd'[j]} {X['t']} " + (('v:' + m['vid']) if 'vid' in m else m['img'])
            items.append((lab, fvid(m['vid'], m.get('ss', 0)) if 'vid' in m else fimg(m['img'])))
c = g['COVER'][2]; items.append(('COVER ' + c['img'], fimg(c['img'])))
TW = 760
tiles = []
for lab, im in items:
    im = im.copy(); im.thumbnail((TW, 900)); t = Image.new('RGB', (TW, im.height + 40), 'white'); t.paste(im, (0, 40))
    ImageDraw.Draw(t).text((8, 6), lab, font=F, fill='black'); tiles.append(t)
C = 3; outs = []
for s in range(0, len(tiles), 6):
    grp = tiles[s:s + 6]; rows = [grp[i:i + C] for i in range(0, len(grp), C)]
    Hh = sum(max(t.height for t in r) for r in rows)
    S_ = Image.new('RGB', (C * TW + 20, Hh + 10 * len(rows)), (200, 200, 200)); y = 0
    for r in rows:
        for i, t in enumerate(r): S_.paste(t, (i * (TW + 10), y))
        y += max(t.height for t in r) + 10
    o = out.replace('.jpg', f'_{s//6}.jpg'); S_.save(o, quality=85); outs.append(o)
print(' '.join(outs))
