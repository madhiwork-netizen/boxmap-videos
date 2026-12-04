# ===================== محرك «بسام» v2 — يطابق BOXMAP_v2_s39_bassam_v2.mp4 سطر بسطر (انظر bassam_ref_map.md) =====================
# يحتاج من ملف الإعداد: NN, L (قائمة 7 أسطر بإعداداتها), M (الوسائط), COVER=(سطر1, سطر2, مفتاح صورة الغلاف), FIX
import json, re, subprocess, os, shutil, random, sys, math
import numpy as np
from PIL import Image, ImageFont, ImageOps, ImageDraw, ImageFilter
sys.path.insert(0, '/home/claude/hf')
from navy_outro import navy_outro
PROJ = f'/home/claude/hf/bassam3_{NN}'
VO = f'/home/claude/v2m/{NN}/transcript.json'; MP3 = f'/home/claude/v2m/{NN}/vo.mp3'
OFF = 0.25; W, H = 1080, 1920
LAV = '#EBE8F9'; NAVYBG = '#17131F'; P = '#856CF4'; P2 = '#9B83F4'; INK = '#1C182B'
FIX = globals().get('FIX', {})

# ---------- الكلمات + تصحيح بدايات السطور بالصمت ----------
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
    for ch in '.،,!»«؟:': x = x.replace(ch, '')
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
    open(f'{PROJ}/{f}', 'w').write(open(f'/home/claude/hf/bm35m/{f}').read().replace('bm35m', f'bassam3_{NN}'))

def fetch_img(pid):
    p = f'/tmp/alt/h_{pid}.jpg'; os.makedirs('/tmp/alt', exist_ok=True)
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
LUT = {'gray': 'format=gray,format=yuv420p', 'color': 'eq=saturation=0.75,format=yuv420p',
       'duo': "format=gray,format=rgb24,lutrgb=r='25+(238-25)*val/255':g='17+(234-17)*val/255':b='65+(255-65)*val/255',format=yuv420p"}
LUT['duod'] = "format=gray,curves=all='0/0 0.6/0.12 1/0.5',format=rgb24,lutrgb=r='25+(238-25)*val/255':g='17+(234-17)*val/255':b='65+(255-65)*val/255',format=yuv420p"
def make_clip(key, vid, w_, h_, ss, dur, g, fx=.5, fy=.5, rate=1.0):
    src = fetch_vid(vid)
    info = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout.strip().split(',')
    vw, vh = int(info[0]), int(info[1]); r = w_ / h_
    cw, ch = (int(vh * r), vh) if vw / vh > r else (vw, int(vw / r)); cw -= cw % 2; ch -= ch % 2
    cx = int(min(max(fx * vw - cw / 2, 0), vw - cw)); cy = int(min(max(fy * vh - ch / 2, 0), vh - ch))
    out = f'{PROJ}/assets/vid/{key}.mp4'
    vf = f"crop={cw}:{ch}:{cx}:{cy},scale={w_}:{h_}:flags=lanczos,setpts={1/rate:.4f}*PTS,fps=30,{LUT[g]}"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', f'{dur*rate:.2f}', '-i', src, '-vf', vf, '-an', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-movflags', '+faststart', out], check=True)
    return f'assets/vid/{key}.mp4'

H_ = []; J = []; VIDS = []
def tl(s): J.append(s)
def show(sel, t0, t1):
    tl(f'tl.set("{sel}",{{opacity:1}},{t0:.3f});')
    if t1 < TOTAL - 0.01: tl(f'tl.set("{sel}",{{opacity:0}},{t1:.3f});')

# ---------- النص ----------
KEYS = [S['key'] for S in L]
WID = 0
def words_html(idx, size, color, key=None, box_outline=False, typed=False):
    """كلمات كسبان، كل كلمة تنكشف بمسح من اليمين لليسار وقت نطقها"""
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
    return f'<div class="tb {cls}" style="font-size:{size}px;color:{color};{style}">{words_html(idx, size, color, key, box_outline, typed)}</div>'
def fit(idx, size, maxw, key=None):
    t = ' '.join(disp(i) for i in idx)
    while size > 70 and tw(t, size) * 1.04 + (0.35 * size if key in idx else 0) > maxw: size -= 4
    return size

def grid(cls='g'): return f'<div class="{cls}"></div>'
def pixel_cells(t, color, seed, region=(0, 0, W, H), cols=8, rows=14, span=0.3, mode='cover', hold=0.0):
    """مربعات: cover = تغطي ثم تختفي (انتقال)، flash = تومض داخل المنطقة"""
    rng = random.Random(seed * 7 + NN); n = cols * rows; order = list(range(n)); rng.shuffle(order)
    x0, y0, x1, y1 = region; cw = (x1 - x0) / cols; chh = (y1 - y0) / rows
    cells = ''.join(f'<i class="px" id="px{seed}_{j}" style="left:{x0+(j%cols)*cw:.1f}px;top:{y0+(j//cols)*chh:.1f}px;width:{cw+1:.1f}px;height:{chh+1:.1f}px;background:{color}"></i>' for j in range(n))
    H_.append(f'<div class="pxw">{cells}</div>')
    for rank, j in enumerate(order):
        d = rank / n * span
        if mode == 'cover':
            tl(f'tl.set("#px{seed}_{j}",{{opacity:1}},{t+d:.3f});tl.set("#px{seed}_{j}",{{opacity:0}},{t+span+0.06+hold:.3f});')
        elif mode == 'reveal':      # تبدأ مغطاة وتختفي واحدة واحدة
            tl(f'tl.set("#px{seed}_{j}",{{opacity:1}},{t-0.01:.3f});tl.set("#px{seed}_{j}",{{opacity:0}},{t+d:.3f});')
        else:                       # flash
            if rank % 3 == 0:
                tl(f'tl.set("#px{seed}_{j}",{{opacity:.85}},{t+d:.3f});tl.set("#px{seed}_{j}",{{opacity:0}},{t+d+0.12:.3f});')

def scribble(cx, cy, r, seed):
    rng = random.Random(seed); pts = []
    for i in range(0, 372, 9):
        a = math.radians(i - 90); rr = r * (1 + rng.uniform(-0.07, 0.07))
        pts.append((cx + rr * 1.05 * math.cos(a), cy + rr * 0.95 * math.sin(a)))
    return 'M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in pts)

# =============== الوسائط ===============
MED = {}
def media_still(key, spec, w_, h_, mode):
    im = fetch_img(spec['img'])
    c = crop(im, w_, h_, spec.get('fx', .5), spec.get('fy', .5), spec.get('zoom', 1.0))
    c = {'gray': gray, 'duo': duo, 'duod': lambda x: duo(x, True), 'color': lambda x: x}[mode](c)
    return save(c, f'{key}.jpg')

def media_any(key, spec, w_, h_, mode, t0, t1, track=5):
    if 'vid' in spec:
        vp = make_clip(key, spec['vid'], w_, h_, spec.get('ss', 0), t1 - t0 + 0.3, mode if mode in LUT else 'gray', spec.get('fx', .5), spec.get('fy', .5), spec.get('rate', 1.0))
        VIDS.append((key, f'<video id="vv_{key}" class="clip" src="{vp}" muted playsinline data-start="{t0:.3f}" data-duration="{t1-t0+0.05:.3f}" data-track-index="{track}"></video>'))
        return f'%%V:{key}%%'
    return f'<img src="{media_still(key, spec, w_, h_, mode)}">'

# ---- L1A: نقاط halftone ----
def halftone(spec):
    im = fetch_img(spec['img']); box = (240, 681, 900, 1890); bw, bh = box[2] - box[0], box[3] - box[1]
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
    g = np.array(ImageOps.autocontrast(c.convert('L'), cutoff=1)).astype(float) / 255
    cell = 14; out = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(out)
    for y in range(0, bh, cell):
        for x in range(0, bw, cell):
            if alpha[y:y + cell, x:x + cell].mean() < 0.4: continue
            v = 1 - g[y:y + cell, x:x + cell].mean()
            r = (0.16 + 0.84 * v) * cell * 0.6; cx_, cy_ = x + cell / 2, y + cell / 2
            (d.rectangle if v > 0.7 else d.ellipse)((cx_ - r, cy_ - r, cx_ + r, cy_ + r), fill=(30, 26, 46, 255))
    hp = save(out, 'ht.png')
    by0, by1 = spec.get('band', (1190, 1330)); bx0, bx1 = spec.get('band_x', (300, 720))
    band = c.crop((bx0 - box[0], by0 - box[1], bx1 - box[0], by1 - box[1]))
    bp = save(band, 'band.jpg')
    return hp, bp, (box, (bx0, by0, bx1, by1))

# ---- الرجل المقصوص (رمادي) ----
def person_cut(spec, name='man'):
    im = fetch_img(spec['img'])
    if spec.get('kind') == 'card':
        c = gray(crop(im, 700, 760, spec.get('fx', .5), spec.get('fy', .5), spec.get('zoom', 1.0))).convert('RGBA')
        b = Image.new('RGBA', (c.width + 32, c.height + 32), (255, 255, 255, 255)); b.paste(c, (16, 16))
        b = b.rotate(spec.get('rot', -4), Image.BICUBIC, expand=True)
        p1 = save(b, f'{name}.png'); return p1, p1, b.size
    a1 = np.array(cutout(im, 'u2net_human_seg').getchannel('A')); a1 = a1 if spec.get('kind', 'person') == 'person' else np.zeros_like(a1)
    a2 = a1 if spec.get('human_only') else np.array(cutout(im, 'isnet-general-use').getchannel('A'))
    a = Image.fromarray(np.maximum(a1, a2)).point(lambda v: 255 if v > 128 else 0).filter(ImageFilter.MedianFilter(5))
    bb = a.getbbox(); g = ImageOps.autocontrast(im.convert('L'), cutoff=1).convert('RGBA'); g.putalpha(a)
    g = g.crop(bb)
    if spec.get('cut_y'): g = g.crop((0, 0, g.width, int(g.height * spec['cut_y'])))
    p1 = save(g, f'{name}.png')
    # نسخة ستيكر بحد أبيض
    pad = 16; big = Image.new('RGBA', (g.width + 2 * pad, g.height + 2 * pad), (0, 0, 0, 0)); big.paste(g, (pad, pad), g)
    al = big.getchannel('A').filter(ImageFilter.MaxFilter(25))
    st = Image.new('RGBA', big.size, (255, 255, 255, 0)); st.putalpha(al); st.alpha_composite(big)
    p2 = save(st, f'{name}_st.png')
    return p1, p2, g.size

# =============== المشاهد السبعة ===============
def L1(S, k):
    t0, t1 = LS[k] - 0.05, lend(k); split = wt(S['split']) - 0.05
    hp, bp, (box, band) = halftone(MED['hook'])
    x0, y0, x1, y1 = box
    H_.append(f'<div class="scn" id="s{k}a" style="background:{LAV}">{grid("g gl")}'
              f'<img class="ab" src="{hp}" style="left:{x0}px;top:{y0}px;width:{x1-x0}px;height:{y1-y0}px">'
              f'<div class="ab bandw" id="bd{k}" style="left:{band[0]}px;top:{band[1]}px;width:{band[2]-band[0]}px;height:{band[3]-band[1]}px"><img src="{bp}"></div>'
              + block(S['big'], fit(S['big'], 170, 900, S['key']), P, 'right:84px;top:322px;text-align:right;line-height:1.15;white-space:nowrap', S['key'])
              + block(S['small'], 32, INK, 'right:90px;top:560px;text-align:right;max-width:860px;line-height:1.35') + '</div>')
    show(f'#s{k}a', t0, split)
    pixel_cells(t0, LAV, 900 + k, region=(x0, y0, x1, y1), cols=12, rows=22, span=0.55, mode='reveal')
    tl(f'tl.fromTo("#bd{k}",{{clipPath:"inset(0 0 0 100%)"}},{{clipPath:"inset(0 0 0 0%)",duration:.35,ease:"power2.out"}},{t0+1.25:.3f});')
    # B: محادثة
    C = MED['chat']; vp = make_clip('chat', C['vid'], 1080, 900, C.get('ss', 0), t1 - split + 0.2, 'color', C.get('fx', .5), C.get('fy', .5))
    VIDS.append((f'k{k}', f'<video id="v{k}" class="clip" src="{vp}" muted playsinline data-start="{split:.3f}" data-duration="{t1-split+0.1:.3f}" data-track-index="3"></video>'))
    ch = S['chat']; y = 1000; parts = []
    for n, m in enumerate(ch):
        if m[0] == 's':
            parts.append(f'<div class="cl" id="cl{k}_{n}" style="top:{y}px">{ch_label}</div>')
            parts.append(block(m[1], 50, P, f'right:160px;top:{y+38}px;text-align:right;max-width:760px;line-height:1.3', S['key'] if S['key'] in m[1] else None, typed=True))
            tl(f'tl.fromTo("#cl{k}_{n}",{{opacity:0}},{{opacity:1,duration:.15}},{wt(m[1][0])-0.15:.3f});')
            rows = 1 + int(tw(' '.join(disp(i) for i in m[1]), 50) > 740); y += 40 + 66 * rows + 70
        else:
            parts.append(f'<div class="cq" id="cq{k}_{n}" style="top:{y}px">{m[1]}</div>')
            tl(f'tl.fromTo("#cq{k}_{n}",{{clipPath:"inset(0 0 0 100%)"}},{{clipPath:"inset(0 0 0 0%)",duration:.35,ease:"none"}},{m[2] if len(m)>2 else wt(ch[n-1][1][-1])+0.2:.3f});')
            y += 120
    H_.append(f'<div class="scn" id="s{k}b" style="background:#FAFAFA"><div class="vtop">%%V:k{k}%%</div>{"".join(parts)}</div>')
    show(f'#s{k}b', split, t1)

def L2(S, k):
    t0, t1 = LS[k] - 0.05, lend(k); split = wt(S['split']) - 0.05
    sp_ = MED['l2']; full = media_still('l2full', sp_, 1188, 2112, 'gray')
    strip = media_still('l2strip', dict(sp_, fx=sp_.get('sfx', sp_.get('fx', .5))), 340, 1320, 'gray')
    H_.append(f'<div class="scn" id="s{k}a" style="background:#222"><div class="fb" id="fb{k}"><img src="{full}"></div>'
              + block(S['a_small'], 34, '#fff', 'right:90px;top:300px;text-align:right;max-width:820px;text-shadow:0 4px 18px rgba(0,0,0,.6)') + '</div>')
    show(f'#s{k}a', t0, split)
    tl(f'tl.fromTo("#fb{k} img",{{scale:1}},{{scale:1.06,duration:{split-t0+0.2:.2f},ease:"none"}},{t0:.3f});')
    bs = min(fit([i], 150, 440, S['key']) for i in S['big'])
    H_.append(f'<div class="scn" id="s{k}b" style="background:{NAVYBG}">{grid("g gn")}<div class="ab stripw" id="st{k}" style="left:110px;top:300px;width:340px;height:1320px"><img src="{strip}"></div>'
              + block(S['small'], 30, '#fff', 'right:160px;top:760px;text-align:right;max-width:440px')
              + block(S['big'], bs, '#fff', f'right:160px;top:805px;text-align:right;width:450px;line-height:1.0', S['key'] if S['key'] in S['big'] else None)
              + block(S.get('small2', []), 30, '#fff', f'right:160px;top:{805+int(bs*1.02*nrows(S["big"], bs, 450))+24}px;text-align:right;max-width:440px') + '</div>')
    show(f'#s{k}b', split, t1)
    tl(f'tl.fromTo("#st{k} img",{{scale:1.08}},{{scale:1,duration:{t1-split:.2f},ease:"none"}},{split:.3f});')

def nrows(idx, size, maxw):
    r = 1; cur = ''
    for i in idx:
        t = (cur + ' ' + disp(i)).strip()
        if cur and tw(t, size) * 1.04 > maxw: r += 1; cur = disp(i)
        else: cur = t
    return r
def boxes_html(k, n=3, kind='boxes'):
    out = []
    for j in range(n):
        if kind == 'coins': out.append(f'<div class="fcn" id="fx{k}_{j}">ريال</div>')
        else: out.append(f'<div class="fbx" id="fx{k}_{j}"><i class="tp"></i><i class="lb"></i></div>')
    return ''.join(out)
def L3(S, k):
    t0, t1 = LS[k] - 0.05, lend(k)
    mp, mst, (mw, mh) = MED['_l3']
    w_ = S.get('man_w', 720); h_ = int(mh * w_ / mw)
    H_.append(f'<div class="scn" id="s{k}" style="background:{P}">{grid("g gp")}'
              f'<img class="ab" id="mn{k}" src="{mst}" style="left:{540-w_/2-16:.0f}px;top:{S.get('man_top',1000)}px;width:{w_+32}px">'
              f'{boxes_html(k, kind=S.get("fly", "boxes")) if S.get("fly", "boxes") else ""}'
              + block(S['small'], 34, '#fff', 'right:90px;top:250px;text-align:right;max-width:820px')
              + block(S['big'], fit(S['big'], 170, 860, S['key']), '#fff', 'right:84px;top:300px;text-align:right;white-space:nowrap', S['key'], box_outline=True) + '</div>')
    show(f'#s{k}', t0, t1)
    tl(f'tl.fromTo("#mn{k}",{{y:60}},{{y:0,duration:.5,ease:"power3.out"}},{t0:.3f});')
    # الكراتين تطير وتترص فوق راسه
    if not S.get('fly', 'boxes'): return
    ts = [t0 + 0.5, t0 + 0.5 + (t1 - t0) * 0.55, t0 + 0.6 + (t1 - t0) * 0.6]
    pos = [(540, 815, -8), (470, 650, 10), (600, 500, -14)]
    for j, (tt, (x, y, r)) in enumerate(zip(ts, pos)):
        tl(f'tl.fromTo("#fx{k}_{j}",{{left:{x-70},top:1400,rotation:{r*3},opacity:0}},{{left:{x-70},top:{y},rotation:{r},opacity:1,duration:.45,ease:"back.out(1.6)"}},{tt:.3f});')

def L4(S, k):
    t0, t1 = LS[k] - 0.05, lend(k)
    ph = media_still('l4', MED['l4'], 720, 778, 'gray')
    cx, cy, r = S.get('ring', (540, 860, 200))
    H_.append(f'<div class="scn" id="s{k}" style="background:{LAV}">{grid("g gl")}<div class="ab torn" id="tn{k}" style="left:180px;top:480px;width:720px;height:778px"><img src="{ph}"></div>'
              f'<svg class="ring" viewBox="0 0 1080 1920"><path id="rg{k}" d="{scribble(cx, cy-80, r, k)}"/></svg>'
              + block(S['big'], fit(S['big'], 170, 760, S['key']), P, 'right:180px;top:1268px;text-align:right;white-space:nowrap', S['key'])
              + block(S['small'], 32, INK, 'right:182px;top:1490px;text-align:right;max-width:720px') + '</div>')
    show(f'#s{k}', t0, t1)
    tl(f'tl.fromTo("#tn{k}",{{clipPath:"polygon(0% 0%,100% 0%,100% 100%,0% 100%)"}},{{clipPath:"polygon(3% 0%,100% 0%,100% 100%,2% 100%,5% 93%,0% 87%,4% 80%,1% 72%,6% 64%,0% 57%,4% 49%,1% 41%,5% 33%,0% 25%,4% 17%,1% 9%)",duration:.4,ease:"power2.out"}},{t0+0.35:.3f});')
    tl(f'tl.fromTo("#rg{k}",{{strokeDashoffset:2200,opacity:1}},{{strokeDashoffset:0,duration:.6,ease:"power2.out"}},{wt(S["key"])-0.4:.3f});')
    tl(f'tl.to("#rg{k}",{{opacity:.75,duration:.08,repeat:{int((t1-t0)*6)},yoyo:true,ease:"steps(1)"}},{wt(S["key"])+0.25:.3f});')

def L5(S, k):
    t0, t1 = LS[k] - 0.05, lend(k); split = wt(S['split']) - 0.05
    sq = media_any('l5a', MED['l5a'], 720, 900, 'gray', t0, split)
    H_.append(f'<div class="scn" id="s{k}a" style="background:{NAVYBG}">{grid("g gn")}<div class="ab" style="left:180px;top:340px;width:720px;height:900px;overflow:hidden"><div id="sq{k}" class="fill">{sq}</div></div>'
              + block(S['a_big'], fit(S['a_big'], 170, 720, S['key']), '#fff', 'right:180px;top:1262px;text-align:right;white-space:nowrap', S['key'] if S['key'] in S['a_big'] else None)
              + block(S['a_small'], 30, '#fff', 'right:182px;top:1486px;text-align:right;max-width:720px') + '</div>')
    show(f'#s{k}a', t0, split)
    pixel_cells(t0, NAVYBG, 500 + k, region=(180, 340, 900, 1240), cols=6, rows=8, span=0.5, mode='reveal')
    pixel_cells(t0 + 0.1, P2, 600 + k, region=(180, 340, 900, 1240), cols=6, rows=8, span=0.6, mode='flash')
    tl(f'tl.fromTo("#sq{k}",{{scale:1}},{{scale:1.05,duration:{split-t0:.2f},ease:"none"}},{t0:.3f});')
    face = media_any('l5b', MED['face'], 1188, 2112, 'duo', split, t1)
    bb = fit(S['b_big'], 190, 880, S['key'])
    H_.append(f'<div class="scn" id="s{k}b" style="background:#191141"><div class="fb" id="fc{k}">{face}</div>'
              + block(S['b_big'], bb, '#fff', 'left:100px;right:100px;top:790px;text-align:center;white-space:nowrap', S['key'] if S['key'] in S['b_big'] else None)
              + block(S['b_small'], 72, '#fff', 'left:100px;right:100px;top:1040px;text-align:center', typed=True) + '</div>')
    show(f'#s{k}b', split, t1)
    tl(f'tl.fromTo("#fc{k} > *",{{scale:1.0}},{{scale:1.07,duration:{t1-split+0.3:.2f},ease:"none"}},{split:.3f});')
    pixel_cells(t1 - 0.32, NAVYBG, 700 + k, cols=8, rows=14, span=0.28, mode='cover', hold=0.0)

def L6(S, k):
    t0, t1 = LS[k] - 0.05, lend(k); sB = wt(S['splitB']) - 0.05; sC = wt(S['splitC']) - 0.05
    mp, mst, (mw, mh) = MED['_l6']
    w_ = 723; h_ = int(mh * w_ / mw)
    LET = [(2, 292), (334, 712), (712, 1023), (1056, 1409), (1435, 1766), (1792, 2075)]
    LW = 857; sc = LW / 2078; lh = 506 * sc
    parts = ''.join(f'<i class="lt" id="lt{k}_{j}" style="clip-path:inset(0 {LW-(bb+2)*sc:.1f}px {lh-300*sc:.1f}px {max(0,aa-2)*sc:.1f}px)"></i>' for j, (aa, bb) in enumerate(LET))
    parts += f'<i class="lt" id="lt{k}_ar" style="clip-path:inset({300*sc:.1f}px 0 0 0)"></i>'
    H_.append(f'<div class="scn" id="s{k}a" style="background:{LAV}"><div class="ab" id="pb{k}" style="inset:0;background:{P2};opacity:0">{grid("g gp")}</div>'
              f'<img class="ab" id="mm{k}" src="{mp}" style="left:{548-w_/2:.0f}px;top:655px;width:{w_}px">'
              f'<div class="lrv" style="left:112px;top:360px;width:{LW}px;height:{lh:.0f}px">{parts}</div>'
              + block(S['a_small'], 32, INK, 'right:110px;top:600px;text-align:right;max-width:860px', cls='asm') + '</div>')
    show(f'#s{k}a', t0, sB)
    tl(f'tl.set("#pb{k}",{{opacity:1}},{t0+0.5:.3f});')
    tl(f'tl.to("#s{k}a .asm",{{color:"#fff",duration:.01}},{t0+0.5:.3f});')
    at = wt(S['logo_word']) - 0.06
    for j in range(6): tl(f'tl.fromTo("#lt{k}_{j}",{{opacity:0}},{{opacity:1,duration:.06}},{at+j*0.085:.3f});')
    tl(f'tl.fromTo("#lt{k}_ar",{{opacity:0}},{{opacity:1,duration:.2}},{at+6*0.085:.3f});')
    dm = media_any('l6b', MED['duoman'], 1188, 2112, 'duod', sB, sC)
    H_.append(f'<div class="scn" id="s{k}b" style="background:#2D235F"><div class="fb" id="dm{k}">{dm}</div>'
              f'<img class="ab" src="assets/img/logo_w_en.png" style="left:150px;top:745px;width:780px">'
              + block(S['b_small'], 32, '#fff', 'left:120px;right:120px;top:1190px;text-align:center') + '</div>')
    show(f'#s{k}b', sB, sC)
    tl(f'tl.fromTo("#dm{k} > *",{{scale:1.04}},{{scale:1.0,duration:{sC-sB+0.2:.2f},ease:"none"}},{sB:.3f});')
    tags = ''.join(f'<span class="tt{" serif" if re.match(r"[A-Za-z0-9%+]", txt) else ""}" id="tt{k}_{j}">{txt}</span>' for j, (txt, wi, cls) in enumerate(S['tags']))
    H_.append(f'<div class="scn" id="s{k}c" style="background:{LAV}">'
              f'<div class="tlab" id="tl{k}">{S.get("label","كراتين بوكس ماب")}</div>'
              f'<div class="tag" id="tg{k}"><div class="tgu"></div><div class="tgb" id="tb{k}"><i></i>{tags}</div></div>'
              + block(S['c_big'], fit(S['c_big'], 150, 820, S['key']), P, 'left:100px;right:100px;top:1115px;text-align:center;white-space:nowrap', S['key'] if S['key'] in S['c_big'] else None)
              + block(S['c_small'], 34, INK, 'left:120px;right:120px;top:1060px;text-align:center') + '</div>')
    show(f'#s{k}c', sC, t1)
    tl(f'tl.fromTo("#tg{k}",{{scale:.35,opacity:0}},{{scale:1,opacity:1,duration:.22,ease:"back.out(2)"}},{sC+0.02:.3f});')
    tl(f'tl.fromTo("#tl{k}",{{opacity:0}},{{opacity:1,duration:.2}},{sC+0.1:.3f});')
    for j, (txt, wi, cls) in enumerate(S['tags']):
        tt = max(wt(wi) - 0.05, sC + 0.02) if j else sC + 0.02
        tl(f'tl.set("#tt{k}_{j}",{{display:"flex"}},{tt:.3f});')
        tl(f'tl.call(()=>{{document.getElementById("tb{k}").className="tgb {cls}"}},null,{tt:.3f});')
        if j: tl(f'tl.fromTo("#tb{k}",{{rotationX:-70}},{{rotationX:0,duration:.18,ease:"power2.out"}},{tt:.3f});')
        if j + 1 < len(S['tags']):
            tl(f'tl.set("#tt{k}_{j}",{{display:"none"}},{max(wt(S["tags"][j+1][1])-0.05, sC+0.03):.3f});')

def L7(S, k):
    t0 = LS[k] - 0.05; C = MED['end']
    vp = make_clip('end', C['vid'], 1080, 1920, C.get('ss', 0), TOTAL - t0 + 0.3, 'gray', C.get('fx', .5), C.get('fy', .5), C.get('rate', 1.0))
    VIDS.append((f'k{k}', f'<video id="v{k}" class="clip" src="{vp}" muted playsinline data-start="{t0:.3f}" data-duration="{TOTAL-t0:.3f}" data-track-index="4"></video>'))
    H_.append(f'<div class="scn" id="s{k}" style="background:#333"><div class="fb vfull">%%V:k{k}%%</div><div class="shade"></div>'
              + block(S['tiny1'], 30, '#fff', 'right:110px;top:330px;text-align:right;max-width:820px')
              + block(S['big'], fit(S['big'], 170, 840, S['key']), '#fff', 'right:100px;top:370px;text-align:right;white-space:nowrap', S['key'], cls='shd')
              + block(S['mid'], fit(S['mid'], 96, 840), '#fff', 'right:104px;top:585px;text-align:right;white-space:nowrap', cls='shd')
              + block(S['tiny2'], 30, '#fff', 'right:110px;top:712px;text-align:right;max-width:820px') + '</div>')
    show(f'#s{k}', t0, TOTAL)

MED.update(M)
MED['_l3'] = person_cut(M['l3'], 'c3'); MED['_l6'] = person_cut(M['l6a'], 'c6')
for k, f in enumerate([L1, L2, L3, L4, L5, L6, L7]):
    if f is L1: ch_label = L[0].get('label', 'المندوب')
    f(L[k], k)

# ---------- الختامية الكحلية المعتمدة ----------
OH, NCSS, NJ, NEND = navy_outro(OUT); J.extend(NJ)

# ---------- الغلاف ----------
c1, c2, cimg = COVER
cs = 150
while tw(c2, cs) * 1.06 + 128 > 930 and cs > 80: cs -= 4
cim = fetch_img(cimg['img']); save(crop(cim, 860, 620, cimg.get('fx', .5), cimg.get('fy', .5)), 'c1.jpg', 93)
CV = (f'<div id="cover"><div class="cv1">{c1}</div><div class="cv2"><span style="--cs:{cs}px">{c2}</span></div>'
      f'<div class="cvc"><img src="assets/img/c1.jpg" alt=""></div><img class="cvl" src="assets/img/logo.png" alt=""></div>')
tl('tl.set("#cover",{opacity:0},0.22);')

# ---------- الصوت ----------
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
BASE = open('/home/claude/hf/bassam3_style.css').read() + open('/home/claude/hf/alt_style.css').read().split('/* الغلاف */')[1]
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
json.dump({'TOTAL': TOTAL, 'OUT': OUT, 'LS': LS, 'corr': CORR,
           'lines': [[disp(i) for i in range(S['a'], S['b'] + 1)] for S in L],
           'keys': [disp(k_) for k_ in KEYS], 'beats': {k: [wt(S[s]) for s in ('split', 'splitB', 'splitC') if s in S] for k, S in enumerate(L)}},
          open(f'{PROJ}/timing.json', 'w'), ensure_ascii=False, indent=1)
print('TOTAL', TOTAL, 'OUT', round(OUT, 2), 'LS', [round(x, 2) for x in LS])
print('keys', [disp(k_) for k_ in KEYS])
