# ===================== محرك «بسام» v4 — نفس القالب (خطوط، ألوان، كلمة كلمة، كلمة مظللة وحدة، غلاف ثابت، ختامية كحلية) =====================
# الجديد: كل سطر يختار تقنيته (parts) وخلفيته ووسائطه، عشان كل مقطع يطلع بفكرة وترتيب تقنيات مختلف.
# يحتاج من ملف الإعداد: NN ('f01'), L (7 أسطر، كل سطر dict(a,b,key,parts=[...])), COVER=(سطر1, سطر2, dict(img=..)), FIX
import json, re, subprocess, os, shutil, random, sys, math, zlib
import numpy as np
from PIL import Image, ImageFont, ImageOps, ImageDraw, ImageFilter
sys.path.insert(0, '/home/claude/hf')
from navy_outro import navy_outro
PROJ = f'/home/claude/hf/bassam4_{NN}'
VO = f'/home/claude/v2m/{NN}/transcript.json'; MP3 = f'/home/claude/v2m/{NN}/vo.mp3'
OFF = 0.25; W, H = 1080, 1920
LAV = '#EBE8F9'; NAVYBG = '#17131F'; P = '#856CF4'; P2 = '#9B83F4'; INK = '#1C182B'
FIX = globals().get('FIX', {})
SEEDN = zlib.crc32(NN.encode()) % 997

# ---------- الكلمات + تصحيح بدايات السطور بالصمت (نفس v3) ----------
T = json.load(open(VO)); sp = []; skip = False
for w in T['words']:
    if w.get('type', 'word') != 'word': continue
    x = w['text']
    if x.startswith('['): skip = True
    if skip:
        if x.endswith(']'): skip = False
        continue
    sp.append([x, w['start'], w['end']])
RAW = [s[1] for s in sp]
def silences(n, d):
    o = subprocess.run(['ffmpeg', '-hide_banner', '-i', MP3, '-af', f'silencedetect=n={n}dB:d={d}', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return list(zip([float(v) for v in re.findall(r'silence_start: ([\d.]+)', o)], [float(v) for v in re.findall(r'silence_end: ([\d.]+)', o)]))
COARSE = silences(-38, 0.12); FINE = silences(-40, 0.05); CORR = {}
for k, S in enumerate(L):
    a, b = S['a'], S['b']; tA = sp[a][1]
    if k == 0: act = next((e for s, e in FINE if s < 0.02 and e < 0.4), tA if tA < 0.4 else 0.0)
    else:
        c = [e for s, e in COARSE if sp[a - 1][1] + 0.1 < e <= tA + 0.2]; act = max(c) if c else tA
    d0 = act - tA; ta = tA; CORR[k] = (round(tA, 3), round(act, 3)); prev = act
    for i in range(a, b + 1):
        t = RAW[i]
        if i == a: delta = d0
        else:
            c = [e for s, e in FINE if t - 0.25 <= e <= t + 0.08 and e > prev + 0.12 and (e - s) >= 0.05]
            if c: d0 = c[-1] - t; ta = t; delta = d0
            else: delta = d0 * max(0.0, 1 - (t - ta) / 0.8)
        sp[i][1] = t + delta; sp[i][2] = sp[i][2] + delta; prev = sp[i][1]
for s in sp: s[1] += OFF; s[2] += OFF
STRIP = dict.fromkeys(map(ord, 'ًٌٍَُِّْ'), None)
def disp(i):
    x = sp[i][0].translate(STRIP)
    for ch in '.،,!»«؟?:': x = x.replace(ch, '')
    if x in FIX: return FIX[x]
    return re.sub('(?i)boxmap|بوكسماب|بكسماب|box|map', 'بوكس ماب', x)
NS = len(L); VO_END = sp[-1][2]; OUT = VO_END + 0.35; TOTAL = round(OUT + 3.6, 2)
LS = [sp[S['a']][1] for S in L] + [OUT]
def wt(i): return sp[i][1]
def lend(k): return LS[k + 1] - 0.05 if k + 1 < NS else TOTAL
FNT = '/home/claude/hf/bm35m/assets/fonts/somar.otf'
def tw(t, size): return ImageFont.truetype(FNT, int(size)).getlength(t, direction='rtl', features=['-kern'])

# ---------- المشروع ----------
for d in ['assets/img', 'assets/audio', 'assets/vid']: os.makedirs(f'{PROJ}/{d}', exist_ok=True)
for f in ['fonts', 'gsap.min.js']:
    src = f'/home/claude/hf/bm35m/assets/{f}'; dst = f'{PROJ}/assets/{f}'
    if not os.path.exists(dst): (shutil.copytree if os.path.isdir(src) else shutil.copy)(src, dst)
for f in ['click.mp3', 'whoosh.wav', 'whoosh2.wav', 'keys.wav']: shutil.copy(f'/home/claude/hf/bm35m/assets/audio/{f}', f'{PROJ}/assets/audio/{f}')
shutil.copy(MP3, f'{PROJ}/assets/audio/vo.mp3')
for f in ['logo_w_en.png', 'logo_mapw.png']: shutil.copy(f'/home/claude/hf/alt_common/{f}', f'{PROJ}/assets/img/{f}')
shutil.copy('/home/claude/hf/bm35m/assets/img/logo.png', f'{PROJ}/assets/img/logo.png')
for f in ['hyperframes.json', 'package.json', 'meta.json']:
    open(f'{PROJ}/{f}', 'w').write(open(f'/home/claude/hf/bm35m/{f}').read().replace('bm35m', f'bassam4_{NN}'))

def fetch_img(pid):
    os.makedirs('/tmp/alt', exist_ok=True)
    if str(pid).startswith('u:'):
        p = f'/tmp/alt/u_{pid[2:]}.jpg'
        if not os.path.exists(p): subprocess.run(['curl', '-s', '-o', p, f'https://images.unsplash.com/photo-{pid[2:]}?w=1800&q=85&fm=jpg'], check=True)
    else:
        p = f'/tmp/alt/h_{pid}.jpg'
        if not os.path.exists(p): subprocess.run(['curl', '-s', '-o', p, f'https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&cs=tinysrgb&w=1800'], check=True)
    return Image.open(p).convert('RGB')
def fetch_vid(vid):
    p = f'/tmp/vd/c_{vid}.mp4'; os.makedirs('/tmp/vd', exist_ok=True)
    if not os.path.exists(p): subprocess.run(['curl', '-sL', '-o', p, f'https://www.pexels.com/download/video/{vid}/'], check=True)
    return p
def crop(im, w_, h_, fx=.5, fy=.5, zoom=1.0):
    w, h = im.size; r = w_ / h_
    cw, ch = (int(h * r), h) if w / h > r else (w, int(w / r))
    cw, ch = int(cw / zoom), int(ch / zoom)
    x = int(min(max(fx * w - cw / 2, 0), w - cw)); y = int(min(max(fy * h - ch / 2, 0), h - ch))
    return im.crop((x, y, x + cw, y + ch)).resize((w_, h_), Image.LANCZOS)
def gray(im): return ImageOps.autocontrast(im.convert('L'), cutoff=1).convert('RGB')
def duo(im, dark=False):
    g = ImageOps.autocontrast(im.convert('L'), cutoff=1)
    if dark: g = g.point(lambda v: int(255 * (v / 255) ** 1.35))
    return ImageOps.colorize(g, (25, 17, 65), (238, 234, 255), mid=(118, 96, 236))
_RS = {}
def cutout(im, model='u2net_human_seg'):
    from rembg import remove, new_session
    if model not in _RS: _RS[model] = new_session(model)
    return remove(im, session=_RS[model])
def save(im, name, q=90):
    p = f'{PROJ}/assets/img/{name}'; (im.convert('RGB').save(p, quality=q) if name.endswith('.jpg') else im.save(p)); return f'assets/img/{name}'
LUT = {'gray': 'format=gray,format=yuv420p', 'color': 'eq=saturation=0.8,format=yuv420p',
       'duo': "format=gray,format=rgb24,lutrgb=r='25+(238-25)*val/255':g='17+(234-17)*val/255':b='65+(255-65)*val/255',format=yuv420p"}
LUT['duod'] = "format=gray,curves=all='0/0 0.6/0.12 1/0.5',format=rgb24,lutrgb=r='25+(238-25)*val/255':g='17+(234-17)*val/255':b='65+(255-65)*val/255',format=yuv420p"
def make_clip(key, vid, w_, h_, ss, dur, g, fx=.5, fy=.5, rate=1.0, zoom=1.0):
    src = fetch_vid(vid)
    info = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout.strip().split(',')
    vw, vh = int(info[0]), int(info[1]); r = w_ / h_
    cw, ch = (int(vh * r), vh) if vw / vh > r else (vw, int(vw / r)); cw = int(cw / zoom); ch = int(ch / zoom); cw -= cw % 2; ch -= ch % 2
    cx = int(min(max(fx * vw - cw / 2, 0), vw - cw)); cy = int(min(max(fy * vh - ch / 2, 0), vh - ch))
    out = f'{PROJ}/assets/vid/{key}.mp4'
    vf = f"crop={cw}:{ch}:{cx}:{cy},scale={w_}:{h_}:flags=lanczos,setpts={1/rate:.4f}*PTS,fps=30,{LUT[g]}"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', f'{dur*rate:.2f}', '-i', src, '-vf', vf, '-an', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-movflags', '+faststart', out], check=True)
    return f'assets/vid/{key}.mp4'

H_ = []; J = []; VIDS = []; USED = []
def tl(s): J.append(s)
def show(sel, t0, t1):
    tl(f'tl.set("{sel}",{{opacity:1}},{t0:.3f});')
    if t1 < TOTAL - 0.01: tl(f'tl.set("{sel}",{{opacity:0}},{t1:.3f});')

# ---------- النص ----------
WID = 0
def words_html(idx, key=None, box_outline=False, typed=False):
    global WID
    out = []
    for i in idx:
        t = disp(i); WID += 1; idn = f'q{WID}'
        if i == key:
            out.append(f'<span class="w kw{" ol" if box_outline else ""}" id="{idn}"><i class="kb"></i><b>{t}</b></span>')
            tl(f'tl.fromTo("#{idn} .kb",{{scaleX:0}},{{scaleX:1,duration:.28,ease:"expo.out"}},{wt(i)-0.02:.3f});')
            tl(f'tl.to("#{idn} b",{{color:"#fff",duration:.1}},{wt(i)+0.04:.3f});')
        else:
            out.append(f'<span class="w" id="{idn}">{t}</span>')
        d = min(max(sp[i][2] - sp[i][1], 0.15), 0.45) if typed else 0.3
        tl(f'tl.fromTo("#{idn}",{{clipPath:"inset(-20% 0% -30% 100%)",opacity:1}},{{clipPath:"inset(-20% 0% -30% 0%)",duration:{d:.2f},ease:"{"none" if typed else "power2.out"}"}},{wt(i)-0.04:.3f});')
    return ' '.join(out)
def block(idx, size, color, style, key=None, box_outline=False, typed=False, cls=''):
    if not idx: return ''
    return f'<div class="tb {cls}" style="font-size:{size}px;color:{color};{style}">{words_html(idx, key if key in idx else None, box_outline, typed)}</div>'
def fit(idx, size, maxw, key=None):
    t = ' '.join(disp(i) for i in idx)
    while size > 70 and tw(t, size) * 1.04 + (0.35 * size if key in idx else 0) > maxw: size -= 4
    return size
def fitr(idx, size, maxw):
    t = ' '.join(disp(i) for i in idx)
    while size > 40 and tw(t, size) * 1.05 > maxw: size -= 2
    return size
def nrows(idx, size, maxw):
    r = 1; cur = ''
    for i in idx:
        t = (cur + ' ' + disp(i)).strip()
        if cur and tw(t, size) * 1.04 > maxw: r += 1; cur = disp(i)
        else: cur = t
    return r

BGS = {'lav': (LAV, 'gl', P, INK), 'paper': ('#F6F2E9', 'gl', P, INK), 'navy': (NAVYBG, 'gn', '#fff', '#fff'),
       'purple': (P, 'gp', '#fff', '#fff'), 'dpur': ('#2D235F', 'gn', '#fff', '#fff'), 'black': ('#0D0B12', 'gn', '#fff', '#fff')}
def grid(cls='g'): return f'<div class="{cls}"></div>'

def texts(X, key, zone, bg, big_max=880, shd=False):
    """big + small + small2 حسب المنطقة. small فوق big إذا كان ينقال قبله، وإلا تحته"""
    _, _, cb, cs = BGS[bg]; ol = bg == 'purple'; big = X.get('big', []); sm = X.get('small', []); sm2 = X.get('small2', [])
    pre = sm if (sm and big and sm[0] < big[0]) else []; post = (sm if not pre else []) + sm2
    cls = 'shd' if shd else ''
    h = ''
    if zone == 'top':
        bs = fit(big, X.get('bs', 170), big_max, key); yb = X.get('ytop', 300)
        if pre: h += block(pre, 34, cs, f'right:90px;top:{yb-52}px;text-align:right;max-width:860px', key, cls=cls)
        h += block(big, bs, cb, f'right:84px;top:{yb}px;text-align:right;white-space:nowrap', key, ol, cls=cls)
        if X.get('mid'): h += block(X['mid'], fit(X['mid'], 96, big_max), cb, f'right:88px;top:{yb+int(bs*1.18)}px;text-align:right;white-space:nowrap', key, ol, cls=cls)
        yp = yb + int(bs * 1.22) + (110 if X.get('mid') else 0)
        if post: h += block(post, 34, cs, f'right:90px;top:{yp}px;text-align:right;max-width:860px;line-height:1.35', key, cls=cls)
    elif zone == 'bottom':
        yb = X.get('ybot', 1262); bs = fit(big, X.get('bs', 170), 740, key)
        if pre: h += block(pre, 32, cs, f'right:180px;top:{yb-50}px;text-align:right;max-width:740px', key, cls=cls)
        h += block(big, bs, cb, f'right:178px;top:{yb}px;text-align:right;white-space:nowrap', key, ol, cls=cls)
        if post: h += block(post, 32, cs, f'right:182px;top:{yb+int(bs*1.25)}px;text-align:right;max-width:740px', key, cls=cls)
    elif zone == 'center':
        yb = X.get('ycen', 800); bs = fit(big, X.get('bs', 180), 780, key)
        if pre: h += block(pre, 40, cs, f'left:150px;right:150px;top:{yb-64}px;text-align:center', key, cls=cls)
        h += block(big, bs, cb, f'left:150px;right:150px;top:{yb}px;text-align:center;white-space:nowrap', key, ol, cls=cls)
        if post: h += block(post, 62, cs, f'left:150px;right:150px;top:{yb+int(bs*1.25)}px;text-align:center;line-height:1.25', key, typed=True, cls=cls)
    elif zone == 'side':   # بجانب شريط الصورة
        bs = min(fit([i], 150, 440, key) for i in big) if big else 150; yb = X.get('yside', 805)
        if pre: h += block(pre, 30, cs, f'right:160px;top:{yb-45}px;text-align:right;max-width:440px', key)
        h += block(big, bs, cb, f'right:160px;top:{yb}px;text-align:right;width:450px;line-height:1.0', key, ol)
        if post: h += block(post, 30, cs, f'right:160px;top:{yb+int(bs*1.02*nrows(big, bs, 450))+24}px;text-align:right;max-width:440px', key)
    return h

def pixel_cells(t, color, seed, region=(0, 0, W, H), cols=8, rows=14, span=0.3, mode='cover', hold=0.0):
    rng = random.Random(seed * 7 + SEEDN); n = cols * rows; order = list(range(n)); rng.shuffle(order)
    x0, y0, x1, y1 = region; cw = (x1 - x0) / cols; chh = (y1 - y0) / rows
    cells = ''.join(f'<i class="px" id="px{seed}_{j}" style="left:{x0+(j%cols)*cw:.1f}px;top:{y0+(j//cols)*chh:.1f}px;width:{cw+1:.1f}px;height:{chh+1:.1f}px;background:{color}"></i>' for j in range(n))
    H_.append(f'<div class="pxw">{cells}</div>')
    for rank, j in enumerate(order):
        d = rank / n * span
        if mode == 'cover':
            tl(f'tl.set("#px{seed}_{j}",{{opacity:1}},{t+d:.3f});tl.set("#px{seed}_{j}",{{opacity:0}},{t+span+0.06+hold:.3f});')
        elif mode == 'reveal':
            tl(f'tl.set("#px{seed}_{j}",{{opacity:1}},{t-0.01:.3f});tl.set("#px{seed}_{j}",{{opacity:0}},{t+d:.3f});')
        else:
            if rank % 3 == 0:
                tl(f'tl.set("#px{seed}_{j}",{{opacity:.85}},{t+d:.3f});tl.set("#px{seed}_{j}",{{opacity:0}},{t+d+0.12:.3f});')
def scribble(cx, cy, r, seed):
    rng = random.Random(seed); pts = []
    for i in range(0, 372, 9):
        a = math.radians(i - 90); rr = r * (1 + rng.uniform(-0.07, 0.07))
        pts.append((cx + rr * 1.05 * math.cos(a), cy + rr * 0.95 * math.sin(a)))
    return 'M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in pts)

# =============== الوسائط ===============
def media_still(key, spec, w_, h_, mode):
    im = fetch_img(spec['img']); USED.append(spec['img'])
    c = crop(im, w_, h_, spec.get('fx', .5), spec.get('fy', .5), spec.get('zoom', 1.0))
    if spec.get('flip'): c = ImageOps.mirror(c)
    c = {'gray': gray, 'duo': duo, 'duod': lambda x: duo(x, True), 'color': lambda x: x}[mode](c)
    return save(c, f'{key}.jpg')
def media_any(key, spec, w_, h_, mode, t0, t1, track=5):
    if 'vid' in spec:
        USED.append('v:' + spec['vid'])
        vp = make_clip(key, spec['vid'], w_, h_, spec.get('ss', 0), t1 - t0 + 0.3, mode if mode in LUT else 'gray', spec.get('fx', .5), spec.get('fy', .5), spec.get('rate', 1.0), spec.get('zoom', 1.0))
        VIDS.append((key, f'<video id="vv_{key}" class="clip" src="{vp}" muted playsinline data-start="{t0:.3f}" data-duration="{t1-t0+0.05:.3f}" data-track-index="{track}"></video>'))
        return f'%%V:{key}%%'
    return f'<img src="{media_still(key, spec, w_, h_, mode)}">'
TRK = [3]
_SD = [0]
def seed():
    _SD[0] += 1; return 100 + _SD[0] * 37
def track():
    TRK[0] += 1; return 3 + TRK[0] % 4

def halftone(spec, sid):
    im = fetch_img(spec['img']); USED.append(spec['img']); box = (240, 681, 900, 1890); bw, bh = box[2] - box[0], box[3] - box[1]
    if spec.get('cut', True):
        im.thumbnail((1400, 1400)); rgba = cutout(im, 'isnet-general-use'); a = rgba.getchannel('A').point(lambda v: 255 if v > 110 else 0)
        bb = a.getbbox(); src = im.crop(bb); al = a.crop(bb)
        sc = min(bw / src.width, bh / src.height) * spec.get('scale', 1.0)
        nw, nh = int(src.width * sc), int(src.height * sc)
        c = Image.new('RGB', (bw, bh), (235, 232, 249)); A = Image.new('L', (bw, bh), 0)
        ox = (bw - nw) // 2; oy = bh - nh if spec.get('bottom', True) else (bh - nh) // 2
        c.paste(src.resize((nw, nh), Image.LANCZOS), (ox, oy)); A.paste(al.resize((nw, nh)), (ox, oy))
        alpha = np.array(A).astype(float) / 255
    else:
        c = crop(im, bw, bh, spec.get('fx', .5), spec.get('fy', .5), spec.get('zoom', 1.0)); alpha = np.ones((bh, bw))
    arr = np.array(c.convert('L')).astype(float); msk = alpha > 0.5
    lo, hi = (np.percentile(arr[msk], 3), np.percentile(arr[msk], 97)) if msk.any() else (0, 255)
    g = np.clip((arr - lo) / max(hi - lo, 1), 0, 1) * 0.62 + 0.38
    cell = 14; out = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(out)
    for y in range(0, bh, cell):
        for x in range(0, bw, cell):
            if alpha[y:y + cell, x:x + cell].mean() < 0.4: continue
            v = 1 - g[y:y + cell, x:x + cell].mean()
            r = (0.16 + 0.84 * v) * cell * 0.6; cx_, cy_ = x + cell / 2, y + cell / 2
            (d.rectangle if v > 0.7 else d.ellipse)((cx_ - r, cy_ - r, cx_ + r, cy_ + r), fill=(30, 26, 46, 255))
    hp = save(out, f'ht_{sid}.png')
    by0, by1 = spec.get('band', (1190, 1330)); bx0, bx1 = spec.get('band_x', (300, 720))
    band = c.crop((bx0 - box[0], by0 - box[1], bx1 - box[0], by1 - box[1]))
    bp = save(band, f'band_{sid}.jpg')
    return hp, bp, (box, (bx0, by0, bx1, by1))

def person_cut(spec, name):
    im = fetch_img(spec['img']); USED.append(spec['img'])
    if spec.get('crop'): x0, y0, x1, y1 = spec['crop']; im = im.crop((int(x0 * im.width), int(y0 * im.height), int(x1 * im.width), int(y1 * im.height)))
    if spec.get('flip'): im = ImageOps.mirror(im)
    if spec.get('kind') == 'card':
        c = crop(im, 700, 760, spec.get('fx', .5), spec.get('fy', .5), spec.get('zoom', 1.0))
        c = (gray(c) if not spec.get('color') else c).convert('RGBA')
        b = Image.new('RGBA', (c.width + 32, c.height + 32), (255, 255, 255, 255)); b.paste(c, (16, 16))
        b = b.rotate(spec.get('rot', -4), Image.BICUBIC, expand=True)
        p1 = save(b, f'{name}.png'); return p1, p1, b.size
    a1 = np.array(cutout(im, 'u2net_human_seg').getchannel('A')); a1 = a1 if spec.get('kind', 'person') == 'person' else np.zeros_like(a1)
    a2 = a1 if spec.get('human_only') else np.array(cutout(im, 'isnet-general-use').getchannel('A'))
    a = Image.fromarray(np.maximum(a1, a2)).point(lambda v: 255 if v > 128 else 0).filter(ImageFilter.MedianFilter(5))
    bb = a.getbbox()
    g = (ImageOps.autocontrast(im.convert('L'), cutoff=1).convert('RGBA') if not spec.get('color') else im.convert('RGBA')); g.putalpha(a)
    g = g.crop(bb)
    if spec.get('cut_y'): g = g.crop((0, 0, g.width, int(g.height * spec['cut_y'])))
    if spec.get('cut_top'): g = g.crop((0, int(g.height * spec['cut_top']), g.width, g.height))
    p1 = save(g, f'{name}.png')
    pad = 16; big = Image.new('RGBA', (g.width + 2 * pad, g.height + 2 * pad), (0, 0, 0, 0)); big.paste(g, (pad, pad), g)
    al = big.getchannel('A').filter(ImageFilter.MaxFilter(25))
    st = Image.new('RGBA', big.size, (255, 255, 255, 0)); st.putalpha(al); st.alpha_composite(big)
    p2 = save(st, f'{name}_st.png')
    return p1, p2, g.size

# ---------- مكوّنات صغيرة ----------
def steps_html(sid, vals, cls, style):
    return f'<div class="{cls}" id="{sid}" style="{style}">' + ''.join(f'<span class="stp" id="{sid}_{j}">{v}</span>' for j, v in enumerate(vals)) + '</div>'
def steps_tl(sid, n, t0, dur):
    for j in range(n):
        t = t0 + dur * j / max(n - 1, 1)
        tl(f'tl.set("#{sid}_{j}",{{opacity:1}},{t:.3f});')
        if j + 1 < n: tl(f'tl.set("#{sid}_{j}",{{opacity:0}},{t0 + dur*(j+1)/max(n-1,1):.3f});')
def fmt(v, unit=''):
    s = f'{int(round(v)):,}'
    return f'{s}{unit}'
STAR = 'M50,4 L62,38 L98,38 L69,59 L80,94 L50,73 L20,94 L31,59 L2,38 L38,38 Z'

# =============== التقنيات ===============
def scn_open(sid, bg, extra=''):
    c, g, _, _ = BGS[bg]
    return f'<div class="scn" id="{sid}" style="background:{c}">{grid("g " + g)}{extra}'

def T_halftone(S, X, sid, t0, t1):
    hp, bp, (box, band) = halftone(X['m'], sid); x0, y0, x1, y1 = box
    H_.append(scn_open(sid, X.get('bg', 'lav')) +
              f'<img class="ab" src="{hp}" style="left:{x0}px;top:{y0}px;width:{x1-x0}px;height:{y1-y0}px">'
              f'<div class="ab bandw" id="bd{sid}" style="left:{band[0]}px;top:{band[1]}px;width:{band[2]-band[0]}px;height:{band[3]-band[1]}px"><img src="{bp}"></div>'
              + texts(X, S['key'], 'top', X.get('bg', 'lav')) + '</div>')
    show(f'#{sid}', t0, t1)
    pixel_cells(t0, BGS[X.get('bg', 'lav')][0], seed(), region=(x0, y0, x1, y1), cols=12, rows=22, span=0.55, mode='reveal')
    tl(f'tl.fromTo("#bd{sid}",{{clipPath:"inset(0 0 0 100%)"}},{{clipPath:"inset(0 0 0 0%)",duration:.35,ease:"power2.out"}},{t0+1.0:.3f});')

def T_chat(S, X, sid, t0, t1):
    C = X['m']; med = media_any(f'ch{sid}', C, 1080, 900, C.get('mode', 'color'), t0, t1, track())
    ch = X['chat']; y = 1000; parts = []
    for n, m in enumerate(ch):
        if m[0] == 's':
            parts.append(f'<div class="cl" id="cl{sid}_{n}" style="top:{y}px">{X.get("label", "")}</div>')
            fs_ = X.get('size', 50)
            parts.append(block(m[1], fs_, P, f'right:150px;top:{y+38}px;text-align:right;max-width:780px;line-height:1.3', S['key'], typed=True))
            tl(f'tl.fromTo("#cl{sid}_{n}",{{opacity:0}},{{opacity:1,duration:.15}},{max(wt(m[1][0])-0.15, t0):.3f});')
            rows = nrows(m[1], X.get('size', 50), 780); y += 40 + int(1.32 * X.get('size', 50)) * rows + 60
        else:
            parts.append(f'<div class="cq" id="cq{sid}_{n}" style="top:{y}px">{m[1]}</div>')
            tl(f'tl.fromTo("#cq{sid}_{n}",{{clipPath:"inset(0 0 0 100%)"}},{{clipPath:"inset(0 0 0 0%)",duration:.35,ease:"none"}},{wt(ch[n-1][1][-1])+0.25:.3f});')
            y += 120
    H_.append(f'<div class="scn" id="{sid}" style="background:#FAFAFA"><div class="vtop">{med}</div>{"".join(parts)}</div>')
    show(f'#{sid}', t0, t1)

def T_full(S, X, sid, t0, t1):
    m = X['m']; mode = X.get('mode', 'gray'); zone = X.get('zone', 'top')
    med = media_any(f'fu{sid}', m, 1188, 2112, mode, t0, t1, track())
    over = '<div class="shade"></div>' if zone == 'top' else '<div class="dim"></div>'
    if X.get('rec'):
        over += ('<div class="recui"><i class="cn" style="left:60px;top:200px;border-width:8px 0 0 8px"></i><i class="cn" style="right:60px;top:200px;border-width:8px 8px 0 0"></i>'
                 '<i class="cn" style="left:60px;bottom:330px;border-width:0 0 8px 8px"></i><i class="cn" style="right:60px;bottom:330px;border-width:0 8px 8px 0"></i>'
                 f'<div class="rdt" style="left:90px;bottom:390px"><b id="rb{sid}"></b>REC</div></div><div class="flash" id="fl{sid}"></div>')
        tl(f'tl.to("#rb{sid}",{{opacity:.15,duration:.3,repeat:{int((t1-t0)/0.6)},yoyo:true,ease:"steps(1)"}},{t0:.3f});')
        if X.get('flash_at') is not None:
            tf = wt(X['flash_at'])
            tl(f'tl.fromTo("#fl{sid}",{{opacity:.9}},{{opacity:0,duration:.35,ease:"power2.out"}},{tf:.3f});')
    H_.append(f'<div class="scn" id="{sid}" style="background:#222"><div class="fb" id="fb{sid}">{med}</div>{over}'
              + texts(X, S['key'], zone, X.get('tbg', 'navy'), shd=True) + '</div>')
    show(f'#{sid}', t0, t1)
    tl(f'tl.fromTo("#fb{sid} > *",{{scale:{X.get("z0",1.0)}}},{{scale:{X.get("z1",1.07)},duration:{t1-t0+0.3:.2f},ease:"none"}},{t0:.3f});')

def T_strip(S, X, sid, t0, t1):
    bg = X.get('bg', 'navy'); strip = media_still(f'st{sid}', X['m'], 340, 1320, X.get('mode', 'gray'))
    H_.append(scn_open(sid, bg) + f'<div class="ab stripw" id="st{sid}" style="left:110px;top:300px;width:340px;height:1320px"><img src="{strip}"></div>'
              + texts(X, S['key'], 'side', bg) + '</div>')
    show(f'#{sid}', t0, t1)
    tl(f'tl.fromTo("#st{sid}",{{clipPath:"inset(100% 0 0 0)"}},{{clipPath:"inset(0% 0 0 0)",duration:.4,ease:"power3.out"}},{t0:.3f});')
    tl(f'tl.fromTo("#st{sid} img",{{scale:1.08}},{{scale:1,duration:{t1-t0:.2f},ease:"none"}},{t0:.3f});')

def fly_html(sid, kind, n=3):
    out = []
    for j in range(n):
        if kind in ('coins', 'coins_fall'): out.append(f'<div class="fcn" id="fx{sid}_{j}">ريال</div>')
        elif kind == 'weights': out.append(f'<div class="fwt" id="fx{sid}_{j}">{["20KG","30KG","30KG"][j]}</div>')
        else: out.append(f'<div class="fbx" id="fx{sid}_{j}"><i class="tp"></i><i class="lb"></i></div>')
    return ''.join(out)
def T_sticker(S, X, sid, t0, t1):
    bg = X.get('bg', 'purple'); mp, mst, (mw, mh) = person_cut(X['m'], f'c{sid}')
    w_ = X.get('man_w', 720); h_ = int(mh * w_ / mw); top = X.get('man_top', max(820, min(1020, 1920 - h_ + 40)))
    fly = X.get('fly')
    cnt = ''
    if X.get('count'):
        c = X['count']; vals = [fmt(c['n0'] + (c['n1'] - c['n0']) * j / 11, c.get('unit', '')) for j in range(12)]
        cnt = f'<div class="kgt" id="kg{sid}"><small>{c.get("label","")}</small>' + steps_html(f'kn{sid}', vals, 'kgn', '') + '</div>'
    H_.append(scn_open(sid, bg) +
              f'<img class="ab" id="mn{sid}" src="{mst}" style="left:{540-w_/2-16+X.get("dx",0):.0f}px;top:{top}px;width:{w_+32}px">'
              f'{fly_html(sid, fly) if fly else ""}{cnt}' + texts(X, S['key'], 'top', bg) + '</div>')
    show(f'#{sid}', t0, t1)
    tl(f'tl.fromTo("#mn{sid}",{{y:80}},{{y:0,duration:.5,ease:"power3.out"}},{t0:.3f});')
    if X.get('count'):
        c = X['count']; ta = wt(c['at']) - 0.1
        tl(f'tl.fromTo("#kg{sid}",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.25,ease:"back.out(2)"}},{ta:.3f});')
        steps_tl(f'kn{sid}', 12, ta, min(c.get('dur', 1.0), t1 - ta - 0.2))
    if not fly: return
    ts = [t0 + 0.45, t0 + 0.45 + (t1 - t0) * 0.4, t0 + 0.5 + (t1 - t0) * 0.62]
    if fly == 'coins_fall':
        pos = [(300, 520, -8), (560, 430, 12), (780, 560, -14)]
        for j, (tt, (x, y, r)) in enumerate(zip(ts, pos)):
            tl(f'tl.fromTo("#fx{sid}_{j}",{{left:{x-70},top:{y},rotation:0,opacity:1}},{{left:{x-40},top:2000,rotation:{r*8},duration:1.1,ease:"power2.in"}},{tt:.3f});')
        return
    pos = X.get('fly_pos', [(540, 815, -8), (470, 650, 10), (600, 500, -14)])
    for j, (tt, (x, y, r)) in enumerate(zip(ts, pos)):
        tl(f'tl.fromTo("#fx{sid}_{j}",{{left:{x-70},top:1500,rotation:{r*3},opacity:0}},{{left:{x-70},top:{y},rotation:{r},opacity:1,duration:.45,ease:"back.out(1.6)"}},{tt:.3f});')

def T_torn(S, X, sid, t0, t1):
    bg = X.get('bg', 'lav'); ph = media_still(f'tn{sid}', X['m'], 720, 778, X.get('mode', 'gray'))
    cx, cy, r = X.get('ring', (540, 860, 200))
    H_.append(scn_open(sid, bg) + f'<div class="ab torn" id="tn{sid}" style="left:180px;top:420px;width:720px;height:778px"><img src="{ph}"></div>'
              f'<svg class="ring" viewBox="0 0 1080 1920"><path id="rg{sid}" d="{scribble(cx, cy-80, r, len(sid))}"/></svg>'
              + texts(X, S['key'], 'bottom', bg) + '</div>')
    show(f'#{sid}', t0, t1)
    tl(f'tl.fromTo("#tn{sid}",{{x:-120,opacity:0}},{{x:0,opacity:1,duration:.3,ease:"power3.out"}},{t0:.3f});')
    tl(f'tl.fromTo("#tn{sid}",{{clipPath:"polygon(0% 0%,100% 0%,100% 100%,0% 100%)"}},{{clipPath:"polygon(3% 0%,100% 0%,100% 100%,2% 100%,5% 93%,0% 87%,4% 80%,1% 72%,6% 64%,0% 57%,4% 49%,1% 41%,5% 33%,0% 25%,4% 17%,1% 9%)",duration:.4,ease:"power2.out"}},{t0+0.35:.3f});')
    ra = wt(X.get('ring_at', S['key'])) - 0.4
    tl(f'tl.fromTo("#rg{sid}",{{strokeDashoffset:2200,opacity:1}},{{strokeDashoffset:0,duration:.6,ease:"power2.out"}},{max(ra, t0+0.2):.3f});')
    tl(f'tl.to("#rg{sid}",{{opacity:.75,duration:.08,repeat:{int((t1-t0)*6)},yoyo:true,ease:"steps(1)"}},{max(ra, t0+0.2)+0.65:.3f});')

def T_pixel(S, X, sid, t0, t1):
    bg = X.get('bg', 'navy'); sq = media_any(f'px{sid}', X['m'], 720, 840, X.get('mode', 'gray'), t0, t1, track())
    H_.append(scn_open(sid, bg) + f'<div class="ab" style="left:180px;top:360px;width:720px;height:840px;overflow:hidden"><div id="sq{sid}" class="fill">{sq}</div></div>'
              + texts(X, S['key'], 'bottom', bg) + '</div>')
    show(f'#{sid}', t0, t1)
    sd = seed()
    pixel_cells(t0, BGS[bg][0], sd, region=(180, 360, 900, 1200), cols=6, rows=7, span=0.5, mode='reveal')
    pixel_cells(t0 + 0.1, P2, sd + 1, region=(180, 360, 900, 1200), cols=6, rows=7, span=0.6, mode='flash')
    tl(f'tl.fromTo("#sq{sid}",{{scale:1}},{{scale:1.05,duration:{t1-t0:.2f},ease:"none"}},{t0:.3f});')

LET = [(2, 292), (334, 712), (712, 1023), (1056, 1409), (1435, 1766), (1792, 2075)]
def T_logo(S, X, sid, t0, t1):
    if X.get('m'):
        mp, mst, (mw, mh) = person_cut(X['m'], f'c{sid}'); w_ = X.get('man_w', 723); top = X.get('man_top', 700)
        vis = f'<img class="ab" id="mm{sid}" src="{mp}" style="left:{548-w_/2:.0f}px;top:{top}px;width:{w_}px">'
    else:
        w_ = 0; top = 0
        vis = f'<div class="ab" id="mm{sid}" style="left:0;top:0;width:1080px;height:1920px">' + cart(f'lg{sid}a', 230, 1180, 330) + cart(f'lg{sid}b', 520, 1180, 330, shade=1) + cart(f'lg{sid}c', 375, 930, 330) + '</div>'
    LW = 857; sc = LW / 2078; lh = 506 * sc
    parts = ''.join(f'<i class="lt" id="lt{sid}_{j}" style="clip-path:inset(0 {LW-(bb+2)*sc:.1f}px {lh-300*sc:.1f}px {max(0,aa-2)*sc:.1f}px)"></i>' for j, (aa, bb) in enumerate(LET))
    parts += f'<i class="lt" id="lt{sid}_ar" style="clip-path:inset({300*sc:.1f}px 0 0 0)"></i>'
    H_.append(f'<div class="scn" id="{sid}" style="background:{LAV}"><div class="ab" id="pb{sid}" style="inset:0;background:{P2};opacity:0">{grid("g gp")}</div>'
              + vis +
              f'<div class="lrv" style="left:112px;top:340px;width:{LW}px;height:{lh:.0f}px">{parts}</div>'
              + block(X.get('small', []), 34, INK, 'right:110px;top:585px;text-align:right;max-width:860px', S['key'], cls='asm') + '</div>')
    show(f'#{sid}', t0, t1)
    tl(f'tl.set("#pb{sid}",{{opacity:1}},{t0+0.45:.3f});')
    tl(f'tl.to("#{sid} .asm",{{color:"#fff",duration:.01}},{t0+0.45:.3f});')
    tl(f'tl.fromTo("#mm{sid}",{{y:70}},{{y:0,duration:.45,ease:"power3.out"}},{t0:.3f});')
    at = wt(X['logo_word']) - 0.06
    for j in range(6): tl(f'tl.fromTo("#lt{sid}_{j}",{{opacity:0}},{{opacity:1,duration:.06}},{at+j*0.085:.3f});')
    tl(f'tl.fromTo("#lt{sid}_ar",{{opacity:0}},{{opacity:1,duration:.2}},{at+6*0.085:.3f});')

def T_duologo(S, X, sid, t0, t1):
    dm = media_any(f'dl{sid}', X['m'], 1188, 2112, X.get('mode', 'duod'), t0, t1, track())
    at = wt(X['logo_word']) - 0.06
    H_.append(f'<div class="scn" id="{sid}" style="background:#2D235F"><div class="fb" id="dm{sid}">{dm}</div>'
              f'<img class="ab" id="lw{sid}" src="assets/img/logo_w_en.png" style="left:150px;top:{X.get("ylogo",760)}px;width:780px;opacity:0">'
              + block(X.get('small', []), 40, '#fff', f'left:150px;right:150px;top:{X.get("ylogo",760)-80}px;text-align:center', S['key'])
              + block(X.get('small2', []), 40, '#fff', f'left:150px;right:150px;top:{X.get("ylogo",760)+170}px;text-align:center', S['key']) + '</div>')
    show(f'#{sid}', t0, t1)
    tl(f'tl.fromTo("#dm{sid} > *",{{scale:1.06}},{{scale:1.0,duration:{t1-t0+0.2:.2f},ease:"none"}},{t0:.3f});')
    tl(f'tl.fromTo("#lw{sid}",{{opacity:0,scale:.9}},{{opacity:1,scale:1,duration:.25,ease:"back.out(2)"}},{at:.3f});')

def T_tag(S, X, sid, t0, t1):
    tags = ''.join(f'<span class="tt{" serif" if re.match(r"[A-Za-z0-9%+]", txt) else ""}" id="tt{sid}_{j}">{txt}</span>' for j, (txt, wi, cls) in enumerate(X['tags']))
    H_.append(f'<div class="scn" id="{sid}" style="background:{LAV}">{grid("g gl")}'
              f'<div class="tlab" id="tl{sid}">{X.get("label","كراتين بوكس ماب")}</div>'
              f'<div class="tag" id="tg{sid}"><div class="tgu"></div><div class="tgb" id="tb{sid}"><i></i>{tags}</div></div>'
              + block(X['big'], fit(X['big'], 150, 820, S['key']), P, 'left:120px;right:120px;top:1080px;text-align:center;white-space:nowrap', S['key'])
              + block(X.get('small', []), 40, INK, 'left:140px;right:140px;top:1290px;text-align:center;line-height:1.35', S['key']) + '</div>')
    show(f'#{sid}', t0, t1)
    tl(f'tl.fromTo("#tg{sid}",{{scale:.35,opacity:0}},{{scale:1,opacity:1,duration:.22,ease:"back.out(2)"}},{t0+0.02:.3f});')
    tl(f'tl.fromTo("#tl{sid}",{{opacity:0}},{{opacity:1,duration:.2}},{t0+0.1:.3f});')
    for j, (txt, wi, cls) in enumerate(X['tags']):
        tt = max(wt(wi) - 0.05, t0 + 0.02) if j else t0 + 0.02
        tl(f'tl.set("#tt{sid}_{j}",{{display:"flex"}},{tt:.3f});')
        tl(f'tl.call(()=>{{document.getElementById("tb{sid}").className="tgb {cls}"}},null,{tt:.3f});')
        if j: tl(f'tl.fromTo("#tb{sid}",{{rotationX:-70}},{{rotationX:0,duration:.18,ease:"power2.out"}},{tt:.3f});')
        if j + 1 < len(X['tags']):
            tl(f'tl.set("#tt{sid}_{j}",{{display:"none"}},{max(wt(X["tags"][j+1][1])-0.05, t0+0.03):.3f});')

def T_outline(S, X, sid, t0, t1):
    """كلمة/رقم ضخم مفرّغ ورا جسم مقصوص (نص ورا الأشياء)"""
    bg = X.get('bg', 'lav'); _, _, cb, _ = BGS[bg]
    mp, mst, (mw, mh) = person_cut(X['m'], f'c{sid}')
    w_ = X.get('man_w', 760); h_ = int(mh * w_ / mw); top = X.get('man_top', max(820, 1700 - h_))
    gs = X.get('gsize', 520); gcol = X.get('gcol', P if bg in ('lav', 'paper') else '#fff')
    H_.append(scn_open(sid, bg) +
              f'<div class="ghost" id="gh{sid}" style="top:{X.get("gtop",640)}px;font-size:{gs}px;-webkit-text-stroke:7px {gcol};direction:{X.get("gdir","ltr")}">{X["ghost"]}</div>'
              f'<img class="ab" id="ob{sid}" src="{mst if X.get("st", True) else mp}" style="left:{540-w_/2-16+X.get("dx",0):.0f}px;top:{top}px;width:{w_+32}px">'
              + texts(X, S['key'], 'top', bg) + '</div>')
    show(f'#{sid}', t0, t1)
    tl(f'tl.fromTo("#gh{sid}",{{scale:1.25,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"expo.out"}},{t0+0.05:.3f});')
    tl(f'tl.fromTo("#ob{sid}",{{y:140,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"power3.out"}},{t0+0.15:.3f});')
    if X.get('fill_at') is not None:
        tl(f'tl.to("#gh{sid}",{{color:"{gcol}",duration:.2}},{wt(X["fill_at"])-0.02:.3f});')
    tl(f'tl.to("#gh{sid}",{{y:-30,duration:{t1-t0:.2f},ease:"none"}},{t0:.3f});')

def T_card(S, X, sid, t0, t1):
    """صورة بكرت دائري الحواف + أداة: gauge | counter | stamp | status | stars | clock | timeline | quiz"""
    bg = X.get('bg', 'lav'); _, _, cb, cs = BGS[bg]
    cx, cy, cw, chh = X.get('card', (150, 640, 780, 720)); rot = X.get('rot', -2)
    med = media_any(f'cd{sid}', X['m'], cw - 24, chh - 24, X.get('mode', 'color'), t0, t1, track())
    phone = X.get('phone')
    cardcls = 'card phone' if phone else 'card'
    wid = ''; w = X.get('w', {}); kind = w.get('kind')
    if kind == 'gauge':
        vals = [fmt(w['n0'] + (w['n1'] - w['n0']) * j / 11, '%') for j in range(12)]
        gy = cy + chh + 50
        wid = (f'<div class="glab" style="top:{gy}px">{w.get("label","")}</div>' + steps_html(f'gn{sid}', vals, 'gnum', f'top:{gy-24}px')
               + f'<div class="gtr" style="top:{gy+86}px"><i id="gf{sid}" style="width:{w["n0"]}%"></i></div>')
    elif kind == 'counter':
        vals = [fmt(w['n0'] + (w['n1'] - w['n0']) * (j / 13) ** 0.7, '') for j in range(14)]
        wid = (f'<div class="cbadge" id="cb{sid}" style="left:{w.get("x",110)}px;top:{w.get("y", cy+chh-120)}px">'
               f'<small>{w.get("label","")}</small>' + steps_html(f'cn{sid}', vals, 'cnum', '') + f'<em>{w.get("unit","")}</em></div>')
    elif kind == 'stamp':
        wid = f'<div class="stamp" id="sm{sid}" style="left:{cx+cw//2-260}px;top:{cy+chh//2-110}px">{w["text"]}</div>'
    elif kind == 'status':
        wid = (f'<div class="pill" id="pl{sid}" style="right:{1080-cx-cw+40}px;top:{cy-46}px"><i class="ck"></i>{w["text"]}</div>'
               f'<svg class="route" viewBox="0 0 1080 1920"><path id="rt{sid}" d="M{cx+cw-120},{cy+chh+10} C{cx+cw-60},{cy+chh+160} {cx+140},{cy+chh+90} {cx+90},{cy+chh+230}"/></svg>'
               f'<i class="rdot" id="rd{sid}" style="left:{cx+cw-138}px;top:{cy+chh-8}px"></i>')
    elif kind == 'stars':
        sy = cy + chh + 40
        wid = (f'<div class="stars" style="top:{sy}px">' + ''.join(f'<svg viewBox="0 0 100 100" id="sr{sid}_{j}"><path d="{STAR}"/></svg>' for j in range(5)) + '</div>'
               + steps_html(f'rv{sid}', ['4.9', '3.8', '2.6', '2.1'], 'rate', f'top:{sy+130}px'))
    elif kind == 'clock':
        r = w.get('r', 180); ox, oy = w.get('pos', (cx + 40, cy - 120))
        ticks = ''.join(f'<line x1="100" y1="12" x2="100" y2="{26 if j%3 else 34}" transform="rotate({j*30} 100 100)"/>' for j in range(12))
        wid = (f'<div class="clock" id="ck{sid}" style="left:{ox}px;top:{oy}px;width:{2*r}px;height:{2*r}px"><svg viewBox="0 0 200 200"><circle cx="100" cy="100" r="92"/>{ticks}</svg>'
               f'<i class="hh" id="hh{sid}"></i><i class="mh" id="mh{sid}"></i><b></b></div>')
    elif kind == 'timeline':
        ty = cy + chh + 70
        marks = ''.join(f'<span class="pz" id="pz{sid}_{j}" style="left:{(wt(pi)-t0)/(t1-t0)*100:.1f}%"><i></i><i></i></span>' for j, pi in enumerate(w['pauses']))
        wid = f'<div class="tline" style="top:{ty}px"><div class="ttr"><i id="tf{sid}"></i></div>{marks}<b id="th{sid}"></b></div>'
    elif kind == 'calflip':
        bx, by = w.get('pos', (cx + cw - 250, cy + chh - 170))
        wid = f'<div class="calb" id="cb{sid}" style="left:{bx}px;top:{by}px"><div class="ch"></div>' + steps_html(f'cf{sid}', w['days'], 'cn', '') + '</div>'
    elif kind == 'quiz':
        qy = cy + chh + 50
        wid = ''.join(f'<div class="qopt" id="qo{sid}_{j}" style="top:{qy}px;{"right:150px" if j==0 else "left:150px"}">{t}</div>' for j, t in enumerate(w['opts']))
        wid += f'<div class="qbar" style="top:{qy+150}px"><i id="qb{sid}"></i></div>'
    zone = X.get('zone', 'top')
    H_.append(scn_open(sid, bg) +
              f'<div class="{cardcls}" id="cd{sid}" style="left:{cx}px;top:{cy}px;width:{cw}px;height:{chh}px;transform:rotate({rot}deg)"><div class="fill">{med}</div></div>'
              + wid + texts(X, S['key'], zone, bg) + '</div>')
    show(f'#{sid}', t0, t1)
    tl(f'tl.fromTo("#cd{sid}",{{y:120,opacity:0,rotation:{rot+6}}},{{y:0,opacity:1,rotation:{rot},duration:.45,ease:"back.out(1.4)"}},{t0:.3f});')
    tl(f'tl.fromTo("#cd{sid} .fill",{{scale:1.0}},{{scale:1.06,duration:{t1-t0:.2f},ease:"none"}},{t0:.3f});')
    if kind == 'gauge':
        ta = wt(w['at']) - 0.05; d = min(1.0, t1 - ta - 0.15)
        steps_tl(f'gn{sid}', 12, ta, d)
        tl(f'tl.fromTo("#gf{sid}",{{width:"{w["n0"]}%"}},{{width:"{w["n1"]}%",duration:{d:.2f},ease:"power2.out"}},{ta:.3f});')
    elif kind == 'counter':
        ta = wt(w.get('at', S['a'])) - 0.05; d = min(w.get('dur', 1.4), t1 - ta - 0.15)
        tl(f'tl.fromTo("#cb{sid}",{{scale:.5,opacity:0}},{{scale:1,opacity:1,duration:.25,ease:"back.out(2)"}},{max(ta-0.15, t0+0.1):.3f});')
        steps_tl(f'cn{sid}', 14, ta, d)
    elif kind == 'stamp':
        ta = wt(w['at']) - 0.05
        tl(f'tl.fromTo("#sm{sid}",{{scale:2.6,opacity:0,rotation:-4}},{{scale:1,opacity:1,rotation:-12,duration:.22,ease:"power4.in"}},{ta:.3f});')
        tl(f'tl.fromTo("#cd{sid}",{{x:-10}},{{x:0,duration:.25,ease:"elastic.out(1,0.3)"}},{ta+0.22:.3f});')
    elif kind == 'status':
        tl(f'tl.fromTo("#pl{sid}",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.3,ease:"back.out(2)"}},{wt(w.get("at", S["key"]))-0.05:.3f});')
        tl(f'tl.fromTo("#rt{sid}",{{strokeDashoffset:900}},{{strokeDashoffset:0,duration:{t1-t0-0.4:.2f},ease:"none"}},{t0+0.3:.3f});')
        tl(f'tl.fromTo("#rd{sid}",{{opacity:0}},{{opacity:1,duration:.1}},{t0+0.3:.3f});')
    elif kind == 'stars':
        for j in range(5): tl(f'tl.fromTo("#sr{sid}_{j}",{{scale:0}},{{scale:1,duration:.2,ease:"back.out(2)"}},{t0+0.25+j*0.07:.3f});')
        ta = wt(w['at']) - 0.05
        for j in (4, 3, 2): tl(f'tl.to("#sr{sid}_{j} path",{{fill:"rgba(255,255,255,.18)",duration:.15}},{ta+(4-j)*0.18:.3f});')
        tl(f'tl.set("#rv{sid}_0",{{opacity:1}},{t0+0.25:.3f});')
        for j in range(1, 4):
            tl(f'tl.set("#rv{sid}_{j-1}",{{opacity:0}},{ta+(j-1)*0.18:.3f});tl.set("#rv{sid}_{j}",{{opacity:1}},{ta+(j-1)*0.18:.3f});')
    elif kind == 'clock':
        tl(f'tl.fromTo("#ck{sid}",{{scale:0,rotation:-90}},{{scale:1,rotation:0,duration:.45,ease:"back.out(1.6)"}},{t0+0.1:.3f});')
        tl(f'tl.fromTo("#mh{sid}",{{rotation:0}},{{rotation:{360*w.get("turns",4)},duration:{t1-t0:.2f},ease:"none"}},{t0:.3f});')
        tl(f'tl.fromTo("#hh{sid}",{{rotation:60}},{{rotation:{60+30*w.get("turns",4)},duration:{t1-t0:.2f},ease:"none"}},{t0:.3f});')
    elif kind == 'timeline':
        pts = [t0 + 0.2] + [wt(pi) for pi in w['pauses']] + [t1]
        for j in range(len(pts) - 1):
            a_, b_ = pts[j], pts[j + 1]; pa = (a_ - t0) / (t1 - t0) * 100; pb = (b_ - t0) / (t1 - t0) * 100
            run = max(0.05, (b_ - a_) * (0.55 if j else 1.0))
            tl(f'tl.fromTo("#tf{sid}",{{width:"{pa:.1f}%"}},{{width:"{pb:.1f}%",duration:{run:.2f},ease:"none"}},{a_ if j==0 else a_+ (b_-a_)*0.45:.3f});')
            tl(f'tl.fromTo("#th{sid}",{{left:"{pa:.1f}%"}},{{left:"{pb:.1f}%",duration:{run:.2f},ease:"none"}},{a_ if j==0 else a_+ (b_-a_)*0.45:.3f});')
        for j, pi in enumerate(w['pauses']):
            tl(f'tl.fromTo("#pz{sid}_{j}",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:.2,ease:"back.out(2)"}},{wt(pi)-0.05:.3f});')
    elif kind == 'calflip':
        ta = t0 + 0.35; tl(f'tl.fromTo("#cb{sid}",{{scale:.4,opacity:0,rotation:-8}},{{scale:1,opacity:1,rotation:4,duration:.35,ease:"back.out(2)"}},{ta-0.1:.3f});')
        n_ = len(w['days']); tend = wt(w['at']) - 0.05
        for j in range(n_):
            t = ta + (tend - ta) * j / max(n_ - 1, 1)
            tl(f'tl.set("#cf{sid}_{j}",{{opacity:1}},{t:.3f});')
            if j + 1 < n_: tl(f'tl.set("#cf{sid}_{j}",{{opacity:0}},{ta + (tend - ta) * (j + 1) / max(n_ - 1, 1):.3f});')
        tl(f'tl.fromTo("#cb{sid}",{{scale:1.15}},{{scale:1,duration:.3,ease:"back.out(3)"}},{tend:.3f});')
    elif kind == 'quiz':
        for j in range(len(w['opts'])): tl(f'tl.fromTo("#qo{sid}_{j}",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.3,ease:"back.out(1.7)"}},{wt(w["at"])-0.1+j*0.12:.3f});')
        tl(f'tl.fromTo("#qb{sid}",{{scaleX:1}},{{scaleX:0,duration:{t1-wt(w["at"]):.2f},ease:"none"}},{wt(w["at"]):.3f});')

def T_split(S, X, sid, t0, t1):
    bg = X.get('bg', 'navy'); A_, B_ = X['m']; y0 = X.get('y', 360); hh = X.get('h', 820)
    ma = media_any(f'sa{sid}', A_, 430, hh, A_.get('mode', X.get('mode', 'gray')), t0, t1, track())
    mb = media_any(f'sb{sid}', B_, 430, hh, B_.get('mode', X.get('mode', 'color')), t0, t1, track())
    la, lb = X.get('labels', ('', ''))
    H_.append(scn_open(sid, bg) +
              f'<div class="sc2" id="sa{sid}" style="right:90px;top:{y0}px;width:430px;height:{hh}px"><div class="fill">{ma}</div>{f"<span>{la}</span>" if la else ""}</div>'
              f'<div class="sc2" id="sb{sid}" style="left:90px;top:{y0}px;width:430px;height:{hh}px"><div class="fill">{mb}</div>{f"<span>{lb}</span>" if lb else ""}</div>'
              f'<i class="vsl" id="vs{sid}" style="top:{y0-30}px;height:{hh+60}px"></i>'
              + texts(X, S['key'], 'bottom', bg) + '</div>')
    show(f'#{sid}', t0, t1)
    tl(f'tl.fromTo("#sa{sid}",{{x:200,opacity:0}},{{x:0,opacity:1,duration:.4,ease:"power3.out"}},{t0:.3f});')
    tb = wt(X['at2']) - 0.1
    tl(f'tl.fromTo("#vs{sid}",{{scaleY:0}},{{scaleY:1,duration:.3,ease:"power2.out"}},{tb-0.2:.3f});')
    tl(f'tl.fromTo("#sb{sid}",{{x:-200,opacity:0}},{{x:0,opacity:1,duration:.4,ease:"power3.out"}},{tb:.3f});')
    if X.get('dim_a'): tl(f'tl.to("#sa{sid}",{{opacity:.45,duration:.3}},{tb+0.2:.3f});')

def T_iris(S, X, sid, t0, t1):
    bg = X.get('bg', 'black'); r = X.get('r', 420); cy = X.get('cy', 1060)
    med = media_any(f'ir{sid}', X['m'], 2 * r, 2 * r, X.get('mode', 'color'), t0, t1, track())
    H_.append(scn_open(sid, bg) +
              f'<div class="iris" id="ir{sid}" style="left:{540-r}px;top:{cy-r}px;width:{2*r}px;height:{2*r}px"><div class="fill">{med}</div></div>'
              f'<svg class="iring" viewBox="0 0 1080 1920"><circle id="ic{sid}" cx="540" cy="{cy}" r="{r+22}"/></svg>'
              + texts(X, S['key'], 'top', bg) + '</div>')
    show(f'#{sid}', t0, t1)
    tl(f'tl.fromTo("#ir{sid}",{{clipPath:"circle(3% at 50% 50%)"}},{{clipPath:"circle(12% at 50% 50%)",duration:.35,ease:"power2.out"}},{t0+0.05:.3f});')
    tl(f'tl.to("#ir{sid}",{{clipPath:"circle(50% at 50% 50%)",duration:.55,ease:"expo.out"}},{wt(X.get("open_at", S["key"]))-0.1:.3f});')
    tl(f'tl.fromTo("#ic{sid}",{{strokeDashoffset:2900}},{{strokeDashoffset:0,duration:.7,ease:"power2.out"}},{wt(X.get("open_at", S["key"]))-0.05:.3f});')
    tl(f'tl.fromTo("#ir{sid} .fill",{{scale:1.12}},{{scale:1.0,duration:{t1-t0:.2f},ease:"none"}},{t0:.3f});')

def T_receipt(S, X, sid, t0, t1):
    bg = X.get('bg', 'paper'); full = media_still(f'rb{sid}', X['m'], 1080, 1920, 'gray')
    rows = X['rows']; ry = 520; rows_h = ''
    for j, (wi, amt) in enumerate(rows):
        idx = wi if isinstance(wi, list) else [wi]
        rows_h += (f'<div class="rrow" style="top:{ry+j*120}px">' + block(idx, fitr(idx, 64, 470), INK, 'right:40px;top:0;text-align:right;white-space:nowrap', S['key'])
                   + f'<span class="ramt" id="ra{sid}_{j}">{amt}</span></div>')
    tot_y = ry + len(rows) * 120 + 30
    H_.append(f'<div class="scn" id="{sid}" style="background:#1a1a1a"><div class="fb"><img src="{full}" style="opacity:.45;left:0;top:0;width:1080px;height:1920px"></div>'
              f'<div class="rcpt" id="rc{sid}"><div class="rhd">{X.get("head","")}</div>{rows_h}'
              f'<div class="rtot" style="top:{tot_y}px"><span>{X.get("total_label","")}</span><b id="rt{sid}">{X.get("total","")}</b></div></div>'
              + block(X.get('small', []), 40, '#fff', 'right:110px;top:250px;text-align:right', S['key'], cls='shd') + '</div>')
    show(f'#{sid}', t0, t1)
    tl(f'tl.fromTo("#rc{sid}",{{clipPath:"inset(0 0 100% 0)"}},{{clipPath:"inset(0 0 72% 0)",duration:.35,ease:"power2.out"}},{t0+0.05:.3f});')
    for j, (wi, amt) in enumerate(rows):
        i0 = wi[0] if isinstance(wi, list) else wi
        frac = 100 - (ry + (j + 1) * 120 + 20) / 1080 * 100
        tl(f'tl.to("#rc{sid}",{{clipPath:"inset(0 0 {max(frac,0):.1f}% 0)",duration:.25,ease:"power2.out"}},{wt(i0)-0.12:.3f});')
        tl(f'tl.fromTo("#ra{sid}_{j}",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.2}},{wt(i0)+0.1:.3f});')
    tl(f'tl.to("#rc{sid}",{{clipPath:"inset(0 0 0% 0)",duration:.3,ease:"power2.out"}},{wt(rows[-1][0] if not isinstance(rows[-1][0], list) else rows[-1][0][0])+0.35:.3f});')

def T_checks(S, X, sid, t0, t1):
    bg = X.get('bg', 'paper'); _, _, cb, cs = BGS[bg]
    med = media_any(f'ck{sid}', X['m'], 696, 476, X.get('mode', 'gray'), t0, t1, track()) if X.get('m') else None
    rows_h = ''; y = 900
    for j, idx in enumerate(X['rows']):
        mk = '<b id="tk%s_%d" style="border:none;transform:scale(0)"><svg viewBox="0 0 40 40" style="position:absolute;left:-14px;top:4px;width:56px;height:56px"><path d="M8,8 L32,32 M32,8 L8,32" stroke="#FF4D5E" stroke-width="7" stroke-linecap="round"/></svg></b>' % (sid, j) if X.get('cross') else f'<b id="tk{sid}_{j}"></b>'
        rows_h += (f'<div class="chk" id="cx{sid}_{j}" style="top:{y+j*125}px"><i class="bx"><b id="tk{sid}_{j}"></b></i></div>'
                   + block(idx, 76, INK, f'right:270px;top:{y+j*125-12}px;text-align:right;white-space:nowrap', S['key']))
    top_ = (f'<div class="card" id="cd{sid}" style="left:180px;top:330px;width:720px;height:500px;transform:rotate(1.5deg)"><div class="fill">{med}</div></div>' if med else cart(f'cd{sid}', 330, 300, 420))
    H_.append(scn_open(sid, bg) + top_
              + rows_h + block(X.get('big', []), fit(X.get('big', []), 150, 740, S['key']), P, 'right:178px;top:1300px;text-align:right;white-space:nowrap', S['key']) + '</div>')
    show(f'#{sid}', t0, t1)
    tl(f'tl.fromTo("#cd{sid}",{{y:-80,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"power3.out"}},{t0:.3f});')
    for j, idx in enumerate(X['rows']):
        tl(f'tl.fromTo("#cx{sid}_{j}",{{scale:0}},{{scale:1,duration:.2,ease:"back.out(2)"}},{wt(idx[0])-0.2:.3f});')
        tl(f'tl.fromTo("#tk{sid}_{j}",{{scale:0}},{{scale:1,duration:.18,ease:"back.out(3)"}},{wt(idx[-1])+0.1:.3f});')


# ================= تقنيات الدفعة 2 (رسومات بدون صور) =================
def carton_svg(cid, crack=False, tape=True, shade=0):
    f, sd, tp = [('#C99D6B', '#A97F50', '#DDB887'), ('#BE915F', '#9C7446', '#D4AE7C')][shade]
    h = (f'<svg viewBox="0 0 300 270"><polygon points="20,90 220,90 220,260 20,260" fill="{f}"/>'
         f'<polygon points="220,90 285,55 285,220 220,260" fill="{sd}"/>'
         f'<polygon points="20,90 85,55 285,55 220,90" fill="{tp}"/>'
         f'<line x1="52" y1="72" x2="252" y2="72" stroke="#B08458" stroke-width="3"/>')
    if tape: h += '<polygon class="tapeL" points="140,90 160,90 225,55 205,55"/><rect class="tapeL" x="140" y="90" width="20" height="58"/>'
    h += '<rect x="34" y="200" width="56" height="34" rx="3" fill="#fff" opacity=".85"/>'
    if crack: h += f'<path class="crk" id="ck{cid}" d="M60,95 L88,140 L72,170 L110,205 L96,258 M220,120 L250,150 L238,185 L268,205"/>'
    return h + '</svg>'
def cart(cid, x, y, w, crack=False, tape=True, shade=0, extra=''):
    return f'<div class="cart" id="{cid}" style="left:{x}px;top:{y}px;width:{w}px;height:{w*0.9:.0f}px;{extra}">{carton_svg(cid, crack, tape, shade)}</div>'

def T_stackviz(S, X, sid, t0, t1):
    """كراتين مرسومة: floor = منفرشة على الأرض، tall = مرصوصة لفوق، morph = تتحول من الأرض لفوق عند at2، both = خيارين A/B"""
    bg = X.get('bg', 'purple'); mode = X.get('mode', 'morph'); fy = 1440; cw = 215; ch = cw * 0.9 * 0.82
    H = scn_open(sid, bg) + f'<i class="floorln" style="top:{fy}px"></i>'
    n = 5; ids = [f'cv{sid}_{j}' for j in range(n)]
    floor_pos = [(90 + j * 150 - (j % 2) * 10, fy - cw * 0.9 + 8) for j in range(n)]
    floor_pos = [(40 + j * 200, fy - cw * 0.9 + 6) for j in range(n)]
    tall_pos = [(430 - (j % 2) * 8, fy - cw * 0.9 + 6 - j * ch) for j in range(n)]
    if mode == 'both':
        floor_pos = [(40 + j * 160, fy - cw * 0.9 + 6) for j in range(3)]
        tall_pos = [(760, fy - cw * 0.9 + 6 - j * ch) for j in range(3)]
        for j, (x, y) in enumerate(floor_pos): H += cart(f'cvA{sid}_{j}', x, y, 150 if False else cw, shade=j % 2)
        for j, (x, y) in enumerate(tall_pos): H += cart(f'cvB{sid}_{j}', x, y, cw, shade=j % 2)
        H += f'<div class="abl" id="ab{sid}a" style="left:{300-60}px;top:{fy+40}px">A</div><div class="abl" id="ab{sid}b" style="left:{867-60}px;top:{fy+40}px">B</div>'
    else:
        start = tall_pos if mode == 'tall' else floor_pos
        for j, (x, y) in enumerate(start): H += cart(ids[j], x, y, cw, shade=j % 2)
        if mode != 'floor': H += f'<i class="ruler" id="ru{sid}" style="left:{720}px;top:{fy - n*ch - cw*0.15:.0f}px;height:{n*ch + cw*0.15:.0f}px;transform:scaleY(0)"></i>'
    H += texts(X, S['key'], X.get('zone', 'top'), bg) + '</div>'
    H_.append(H); show(f'#{sid}', t0, t1)
    if mode == 'both':
        for j in range(3):
            tl(f'tl.fromTo("#cvA{sid}_{j}",{{y:-300,opacity:0}},{{y:0,opacity:1,duration:.35,ease:"bounce.out"}},{t0+0.15+j*0.12:.3f});')
            tl(f'tl.fromTo("#cvB{sid}_{j}",{{y:-300,opacity:0}},{{y:0,opacity:1,duration:.35,ease:"bounce.out"}},{wt(X["at2"])-0.1+j*0.12:.3f});')
        tl(f'tl.fromTo("#ab{sid}a",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:.3,ease:"back.out(2)"}},{t0+0.5:.3f});')
        tl(f'tl.fromTo("#ab{sid}b",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:.3,ease:"back.out(2)"}},{wt(X["at2"])+0.3:.3f});')
        return
    if mode == 'tall':
        for j in range(n): tl(f'tl.fromTo("#{ids[j]}",{{y:-500,opacity:0}},{{y:0,opacity:1,duration:.3,ease:"back.out(1.4)"}},{t0+0.15+j*0.14:.3f});')
        tl(f'tl.to("#ru{sid}",{{scaleY:1,duration:.5,ease:"power2.out"}},{t0+0.3+n*0.14:.3f});')
        return
    for j in range(n): tl(f'tl.fromTo("#{ids[j]}",{{y:-260,opacity:0}},{{y:0,opacity:1,duration:.32,ease:"bounce.out"}},{t0+0.1+j*0.08:.3f});')
    if mode == 'morph':
        tm = wt(X['at2']) - 0.1
        for j in range(n):
            dx = tall_pos[j][0] - floor_pos[j][0]; dy = tall_pos[j][1] - floor_pos[j][1]
            tl(f'tl.to("#{ids[j]}",{{x:{dx:.0f},y:{dy:.0f},duration:.42,ease:"power3.inOut"}},{tm+j*0.07:.3f});')
        tl(f'tl.to("#ru{sid}",{{scaleY:1,duration:.5,ease:"power2.out"}},{tm+0.5:.3f});')

def T_dmg(S, X, sid, t0, t1):
    """كرتون مرسوم كبير: broken = شق يرسم نفسه + ختم، safe = شريط يقفل + علامة صح، phone = داخل إطار جوال مع REC"""
    bg = X.get('bg', 'black'); mode = X.get('mode', 'broken'); phone = X.get('phone')
    cw = 560 if not phone else 470; cx = 540 - cw * 0.48; cy = X.get('cy', 640)
    H = scn_open(sid, bg)
    if phone: H += f'<div class="card phone" style="left:255px;top:{cy-110}px;width:570px;height:760px;background:#EFE9FF;transform:none"></div>'
    H += cart(f'dm{sid}', cx, cy, cw, crack=(mode != 'safe'), tape=True)
    if phone:
        H += (f'<div class="recui" style="left:300px;top:{cy-70}px;right:300px;bottom:auto;height:690px;position:absolute">'
              f'<div class="rdt" style="left:20px;top:10px"><b id="rb{sid}"></b>REC</div></div>')
    if X.get('stamp'): H += f'<div class="stamp" id="sm{sid}" style="left:{540-260}px;top:{cy+cw*0.35:.0f}px">{X["stamp"]}</div>'
    if mode == 'safe': H += f'<i class="tickb" id="tk{sid}" style="left:{cx+cw*0.78:.0f}px;top:{cy-40}px"></i>'
    H += texts(X, S['key'], X.get('zone', 'top'), bg) + '</div>'
    H_.append(H); show(f'#{sid}', t0, t1)
    tl(f'tl.fromTo("#dm{sid}",{{scale:.6,opacity:0,rotation:-6}},{{scale:1,opacity:1,rotation:0,duration:.45,ease:"back.out(1.6)"}},{t0+0.05:.3f});')
    if phone: tl(f'tl.to("#rb{sid}",{{opacity:.15,duration:.3,repeat:{int((t1-t0)/0.6)},yoyo:true,ease:"steps(1)"}},{t0:.3f});')
    ta = wt(X.get('at', S['key'])) - 0.1
    if mode != 'safe':
        tl(f'tl.to("#ck{"dm"+sid}",{{strokeDashoffset:0,duration:.45,ease:"power2.out"}},{ta:.3f});')
        tl(f'tl.fromTo("#dm{sid}",{{x:-14}},{{x:0,duration:.35,ease:"elastic.out(1,0.3)"}},{ta+0.1:.3f});')
        tl(f'tl.to("#dm{sid}",{{rotation:{X.get("tilt",-5)},y:24,duration:.4,ease:"power2.out"}},{ta+0.35:.3f});')
    else:
        tl(f'tl.fromTo("#tk{sid}",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:.3,ease:"back.out(2)"}},{ta:.3f});')
    if X.get('stamp'):
        st = wt(X.get('stamp_at', S['key'])) - 0.05
        tl(f'tl.fromTo("#sm{sid}",{{scale:2.6,opacity:0,rotation:-4}},{{scale:1,opacity:1,rotation:-12,duration:.22,ease:"power4.in"}},{st:.3f});')

def T_twin(S, X, sid, t0, t1):
    bg = X.get('bg', 'paper'); cw = 330
    H = scn_open(sid, bg) + f'<div class="ghost2" id="gx{sid}" style="top:560px;font-size:360px">x2</div>'
    H += cart(f'ta{sid}', 130, 1060, cw) + cart(f'tb{sid}', 610, 1060, cw, shade=1)
    H += texts(X, S['key'], 'top', bg) + '</div>'
    H_.append(H); show(f'#{sid}', t0, t1)
    tl(f'tl.fromTo("#ta{sid}",{{x:-300,opacity:0}},{{x:0,opacity:1,duration:.4,ease:"power3.out"}},{t0+0.05:.3f});')
    tb = wt(X['at2']) - 0.1
    tl(f'tl.fromTo("#tb{sid}",{{x:300,opacity:0}},{{x:0,opacity:1,duration:.4,ease:"power3.out"}},{tb:.3f});')
    tl(f'tl.fromTo("#gx{sid}",{{scale:1.4,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:"expo.out"}},{tb+0.1:.3f});')

ICONS = {
 'tape': '<svg viewBox="0 0 100 100"><circle cx="45" cy="50" r="34" fill="#856CF4"/><circle cx="45" cy="50" r="14" fill="#fff"/><rect x="45" y="78" width="48" height="10" rx="3" fill="#C9BCFF"/></svg>',
 'cutter': '<svg viewBox="0 0 100 100"><rect x="10" y="40" width="62" height="22" rx="6" fill="#1F1546" transform="rotate(-25 40 50)"/><polygon points="66,26 92,14 80,40" fill="#C9BCFF"/></svg>',
 'box': '<svg viewBox="0 0 100 100"><polygon points="12,34 50,18 88,34 50,50" fill="#DDB887"/><polygon points="12,34 50,50 50,90 12,74" fill="#C99D6B"/><polygon points="88,34 50,50 50,90 88,74" fill="#A97F50"/><polygon points="28,27 66,43 72,40 34,24" fill="#EBDDBE"/></svg>',
 'shelf': '<svg viewBox="0 0 100 100"><rect x="10" y="10" width="6" height="80" fill="#1F1546"/><rect x="84" y="10" width="6" height="80" fill="#1F1546"/><rect x="10" y="46" width="80" height="6" fill="#1F1546"/><rect x="10" y="84" width="80" height="6" fill="#1F1546"/><rect x="22" y="22" width="26" height="24" fill="#C99D6B"/><rect x="52" y="28" width="22" height="18" fill="#A97F50"/><rect x="24" y="60" width="50" height="24" fill="#C99D6B"/></svg>',
}
def T_icons(S, X, sid, t0, t1):
    bg = X.get('bg', 'lav'); keys = X['icons']; H = scn_open(sid, bg)
    xs = [125, 415, 705]
    for j, k in enumerate(keys): H += f'<div class="icn" id="ic{sid}_{j}" style="left:{xs[j]}px;top:{X.get("iy",820)+(40 if j==1 else 0)}px">{ICONS[k]}</div>'
    H += texts(X, S['key'], X.get('zone', 'top'), bg) + '</div>'
    H_.append(H); show(f'#{sid}', t0, t1)
    ats = X.get('icon_at', [None] * len(keys))
    for j in range(len(keys)):
        tt = wt(ats[j]) - 0.1 if ats[j] is not None else t0 + 0.2 + j * 0.25
        tl(f'tl.fromTo("#ic{sid}_{j}",{{y:80,scale:.5,opacity:0}},{{y:0,scale:1,opacity:1,duration:.35,ease:"back.out(1.8)"}},{tt:.3f});')

def T_water(S, X, sid, t0, t1):
    """جبل جليد: كرت الفاتورة فوق السطح، والكلام تحت الماي"""
    wl = X.get('wl', 1060); bg = 'lav'
    med = media_any(f'wa{sid}', X['m'], 600, 420, X.get('mode', 'color'), t0, t1, track())
    H = (scn_open(sid, bg) + f'<div class="card" id="wc{sid}" style="left:240px;top:{wl-500}px;width:600px;height:420px;transform:rotate(-2deg)"><div class="fill">{med}</div></div>'
         f'<div class="water" id="ww{sid}" style="top:{wl}px"><svg viewBox="0 0 1080 40" preserveAspectRatio="none"><path d="M0,20 Q67,0 135,20 T270,20 T405,20 T540,20 T675,20 T810,20 T945,20 T1080,20 V40 H0 Z" fill="#1F1546"/></svg></div>')
    hid = X.get('hidden', 3)
    for j in range(hid): H += f'<div class="icn" id="hw{sid}_{j}" style="left:{150+j*290}px;top:{wl+110}px;width:200px;height:200px;background:rgba(255,255,255,.08);box-shadow:none">{ICONS[["box","tape","shelf"][j%3]]}</div>'
    X2 = dict(X); X2['ybot'] = wl + 380
    H += block(X.get('small', []), 34, INK, f'right:90px;top:{wl-560}px;text-align:right;max-width:860px', S['key'])
    H += block(X['big'], fit(X['big'], 150, 860, S['key']), '#fff', f'right:90px;top:{wl+360}px;text-align:right;white-space:nowrap', S['key'])
    H += block(X.get('small2', []), 34, '#fff', f'right:94px;top:{wl+560}px;text-align:right;max-width:860px', S['key']) + '</div>'
    H_.append(H); show(f'#{sid}', t0, t1)
    tl(f'tl.fromTo("#wc{sid}",{{y:-120,opacity:0}},{{y:0,opacity:1,duration:.45,ease:"back.out(1.4)"}},{t0+0.05:.3f});')
    tl(f'tl.fromTo("#ww{sid}",{{y:400}},{{y:0,duration:.5,ease:"power3.out"}},{t0+0.1:.3f});')
    tl(f'tl.to("#wc{sid}",{{y:-10,duration:.9,repeat:{int((t1-t0)/0.9)},yoyo:true,ease:"sine.inOut"}},{t0+0.6:.3f});')
    for j in range(hid): tl(f'tl.fromTo("#hw{sid}_{j}",{{opacity:0,y:40}},{{opacity:.9,y:0,duration:.4}},{wt(X.get("hide_at", S["key"]))+j*0.15:.3f});')

def T_press(S, X, sid, t0, t1):
    bg = X.get('bg', 'navy'); cw = 420; cx = 330; cy = 1030
    H = scn_open(sid, bg) + f'<i class="floorln" style="top:{cy+cw*0.9-4:.0f}px;background:rgba(255,255,255,.25)"></i>' + cart(f'pc{sid}', cx, cy, cw, crack=bool(X.get('crush')))
    wts = X.get('weights', ['30KG', '30KG', '20KG'])
    for j, w in enumerate(wts): H += f'<div class="wt" id="pw{sid}_{j}" style="left:{cx+cw*0.42-110:.0f}px;top:{cy-14-(j+1)*112}px">{w}</div>'
    H += texts(X, S['key'], 'top', bg) + '</div>'
    H_.append(H); show(f'#{sid}', t0, t1)
    tl(f'tl.fromTo("#pc{sid}",{{scale:.7,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"back.out(1.6)"}},{t0+0.05:.3f});')
    ts = X.get('w_at'); ts = [wt(i) - 0.1 for i in ts] if ts else [t0 + 0.5 + j * 0.45 for j in range(len(wts))]
    for j, tt in enumerate(ts):
        tl(f'tl.fromTo("#pw{sid}_{j}",{{y:-700,opacity:0}},{{y:0,opacity:1,duration:.32,ease:"power2.in"}},{tt:.3f});')
        tl(f'tl.fromTo("#pc{sid}",{{scaleY:.96}},{{scaleY:1,duration:.3,ease:"elastic.out(1,0.4)",transformOrigin:"50% 100%"}},{tt+0.32:.3f});')
    if X.get('crush'):
        tc = ts[-1] + 0.4
        tl(f'tl.to("#pc{sid}",{{scaleY:.62,skewX:-6,duration:.3,ease:"power3.in",transformOrigin:"50% 100%"}},{tc:.3f});')
        tl(f'tl.to("#ckpc{sid}",{{strokeDashoffset:0,duration:.3}},{tc:.3f});')
        for j in range(len(wts)): tl(f'tl.to("#pw{sid}_{j}",{{y:{cw*0.9*0.38:.0f},rotation:{[-8,6,-12][j%3]},duration:.3,ease:"power3.in"}},{tc:.3f});')

def T_stand(S, X, sid, t0, t1):
    """تركيب صورتين حقيقيتين: رجل مقصوص واقف فوق كرتون مقصوص + عدّاد كيلو (اختبار التحمل)"""
    bg = X.get('bg', 'lav')
    bp, bst, (bw0, bh0) = person_cut(dict(X['box'], kind='object'), f'bx{sid}')
    mp, mst, (mw0, mh0) = person_cut(dict(X['m'], human_only=True), f'mn{sid}')
    bw = X.get('box_w', 500); bh = int(bh0 * bw / bw0); by = X.get('floor', 1540) - bh
    mh = by - X.get('head_y', 560) + 30; mw = int(mw0 * mh / mh0)
    cnt = ''
    if X.get('count'):
        c = X['count']; vals = [fmt(c['n0'] + (c['n1'] - c['n0']) * j / 11, c.get('unit', '')) for j in range(12)]
        cnt = f'<div class="kgt" id="kg{sid}" style="left:{X.get("kg_x", 90)}px;top:{X.get("kg_y", by + 40)}px;right:auto"><small>{c.get("label","")}</small>' + steps_html(f'kn{sid}', vals, 'kgn', '') + '</div>'
    H_.append(scn_open(sid, bg) +
              f'<i class="floorln" style="top:{X.get("floor",1540)-4}px"></i>'
              f'<img class="ab" id="bx{sid}" src="{bst}" style="left:{540-bw/2-16:.0f}px;top:{by-16}px;width:{bw+32}px;transform-origin:50% 100%">'
              f'<img class="ab" id="mn{sid}" src="{mst}" style="left:{540-mw/2-16+X.get("dx",0):.0f}px;top:{by-mh+X.get("sink",18)}px;width:{mw+32}px">'
              + cnt + texts(X, S['key'], 'top', bg) + '</div>')
    show(f'#{sid}', t0, t1)
    tl(f'tl.fromTo("#bx{sid}",{{y:80,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"power3.out"}},{t0:.3f});')
    ta = wt(X.get('at', S['key'])) - 0.15
    tl(f'tl.fromTo("#mn{sid}",{{y:-900,opacity:1}},{{y:0,duration:.38,ease:"power2.in"}},{max(ta - 0.3, t0 + 0.1):.3f});')
    tl(f'tl.fromTo("#bx{sid}",{{scaleY:.965}},{{scaleY:1,duration:.4,ease:"elastic.out(1,0.35)"}},{max(ta + 0.08, t0 + 0.48):.3f});')
    if X.get('count'):
        c = X['count']; tc = max(ta + 0.1, t0 + 0.5)
        tl(f'tl.fromTo("#kg{sid}",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.25,ease:"back.out(2)"}},{tc:.3f});')
        steps_tl(f'kn{sid}', 12, tc, min(c.get('dur', 1.0), t1 - tc - 0.2))

TECH = {k[2:]: v for k, v in list(globals().items()) if k.startswith('T_')}

# ---------- بناء المشاهد ----------
ALLW = []
for k, S in enumerate(L):
    parts = S['parts']; starts = [LS[k] - 0.05] + [wt(p['at']) - 0.05 for p in parts[1:]]
    for j, X in enumerate(parts):
        t0 = starts[j]; t1 = (starts[j + 1] if j + 1 < len(parts) else lend(k))
        sid = f's{k}{"abcd"[j]}'
        for f in ('big', 'small', 'small2', 'mid'): ALLW.extend(X.get(f, []))
        for m in X.get('chat', []):
            if m[0] == 's': ALLW.extend(m[1])
        for r in X.get('rows', []):
            r0 = r[0] if isinstance(r, tuple) else r
            ALLW.extend(r0 if isinstance(r0, list) else [r0])
        if 'logo_word' in X: ALLW.append(X['logo_word'])
        TECH[X['t']](S, X, sid, t0, t1)
        if X.get('wipe'): pixel_cells(t1 - 0.3, NAVYBG, seed(), cols=8, rows=14, span=0.28, mode='cover')
    seg = list(range(S['a'], S['b'] + 1))
assert sorted(ALLW) == list(range(len(sp))), ('words missing/duplicated', sorted(set(range(len(sp))) - set(ALLW)), [x for x in ALLW if ALLW.count(x) > 1])

# ---------- الختامية الكحلية المعتمدة ----------
OH, NCSS, NJ, NEND = navy_outro(OUT); J.extend(NJ)

# ---------- الغلاف (cover_spec الموحّد) ----------
c1, c2, cimg = COVER
cim = fetch_img(cimg['img']); USED.append(cimg['img']); save(crop(cim, 860, 620, cimg.get('fx', .5), cimg.get('fy', .5), cimg.get('zoom', 1.0)), 'c1.jpg', 93)
from cover_spec import cover_html, CSS as COVER_CSS
CV = cover_html(c1, c2, 'assets/img/c1.jpg')
tl('tl.set("#cover",{opacity:0},0.22);')

# ---------- الصوت ----------
KEYS = [S['key'] for S in L]
AU = [f'<audio id="vo" class="clip" src="assets/audio/vo.mp3" data-start="{OFF}" data-duration="{VO_END-OFF+0.3:.2f}" data-track-index="10" data-volume="1"></audio>']
n = 0
for k in range(1, NS):
    AU.append(f'<audio id="fx{n}" class="clip" src="assets/audio/{"whoosh.wav" if k%2 else "whoosh2.wav"}" data-start="{max(LS[k]-0.22,OFF):.3f}" data-duration="0.5" data-track-index="{11+n%3}" data-volume="0.22"></audio>'); n += 1
for k in range(NS):
    AU.append(f'<audio id="fx{n}" class="clip" src="assets/audio/click.mp3" data-start="{wt(KEYS[k]):.3f}" data-duration="0.4" data-track-index="{14+n%2}" data-volume="0.28"></audio>'); n += 1
AU.append(f'<audio id="fx{n}" class="clip" src="assets/audio/whoosh2.wav" data-start="{OUT:.3f}" data-duration="0.6" data-track-index="16" data-volume="0.45"></audio>')
AU.append(f'<audio id="fxkeys" class="clip" src="assets/audio/keys.wav" data-start="{OUT+0.05+1.55:.3f}" data-duration="1.15" data-track-index="17" data-volume="0.9"></audio>')

body = ''.join(H_)
for key, v in VIDS:
    assert f'%%V:{key}%%' in body, key
    body = body.replace(f'%%V:{key}%%', v)
assert '%%V' not in body
BASE = open('/home/claude/hf/bassam3_style.css').read() + open('/home/claude/hf/bassam4_extra.css').read() + COVER_CSS
html = f'''<!doctype html>
<html lang="ar"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="assets/gsap.min.js"></script><style>{BASE}{NCSS}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{body}
{OH}
{CV}
{"".join(AU)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(J)}
window.__timelines["main"] = tl;
</script></body></html>'''
open(f'{PROJ}/index.html', 'w').write(html)
json.dump({'TOTAL': TOTAL, 'OUT': OUT, 'LS': LS, 'corr': CORR, 'used': USED,
           'lines': [[disp(i) for i in range(S['a'], S['b'] + 1)] for S in L],
           'keys': [disp(k_) for k_ in KEYS],
           'beats': {k: [wt(p['at']) for p in S['parts'][1:]] for k, S in enumerate(L)}},
          open(f'{PROJ}/timing.json', 'w'), ensure_ascii=False, indent=1)
print('TOTAL', TOTAL, 'OUT', round(OUT, 2), 'LS', [round(x, 2) for x in LS])
print('keys', [disp(k_) for k_ in KEYS])
