# ===================== محرك «بسام» — بوكس ماب =====================
# يعيد إنتاج شكل وحركة BOXMAP_v2_s39_bassam_v3.mp4 (بدون مصدر): صور/فيديو duotone أو رمادي بكامل الشاشة،
# كلمة كبيرة بيضاء/بنفسجية لكل مقطع وسطر صغير تحتها، انتقالات مربعات، ملصقات ورق ممزّق، صورة بدائرة،
# كشف الشعار حرف حرف، والختامية الكحلية مع keys.wav فوق لقطة متحركة.
# يحتاج من ملف الإعداد: NN, SC (قائمة المشاهد), COVER=(سطر1, سطر2, رقم المشهد للصورة), FIX (تصحيح كلمات الشاشة)
import json, re, subprocess, os, shutil, random, sys
from PIL import Image, ImageFont, ImageOps
sys.path.insert(0, '/home/claude/hf')
from navy_outro import navy_outro
PROJ = f'/home/claude/hf/bassam{NN}'
VO = f'/home/claude/v2m/{NN}/transcript.json'
MP3 = f'/home/claude/v2m/{NN}/vo.mp3'
OFF = 0.25
W, H = 1080, 1920
P = '#856CF4'; NAVY = '#1F1546'; DARK = '#17112E'; LAV = '#ECE7FB'
SAFE_L, SAFE_R = 75, 930          # المحتوى المهم بين x 75 و 930
FIX = globals().get('FIX', {})

# ---------- الكلمات + تصحيح بدايات السطور بالصمت ----------
T = json.load(open(VO))
sp = []; skip = False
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
COARSE = silences(-38, 0.12); FINE = silences(-40, 0.05)
CORR = {}
for k, S in enumerate(SC):
    a, b = S['a'], S['b']; tA = sp[a][1]
    if k == 0: act = next((e for s, e in FINE if s < 0.02 and e < 0.4), tA if tA < 0.4 else 0.0)
    else:
        cands = [e for s, e in COARSE if sp[a - 1][1] + 0.1 < e <= tA + 0.2]
        act = max(cands) if cands else tA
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
    x0 = sp[i][0]; x = x0.translate(STRIP)
    for ch in '.،,!»«؟:': x = x.replace(ch, '')
    if x in FIX: return FIX[x]
    if x.lower() in ('box',): return 'بوكس'
    if x.lower() in ('map',): return 'ماب'
    return re.sub('(?i)boxmap|بوكسماب|بكسماب', 'بوكس ماب', x)
NS = len(SC)
VO_END = sp[-1][2]; OUT = VO_END + 0.35; TOTAL = round(OUT + 3.6, 2)
LS = [sp[S['a']][1] for S in SC] + [OUT]
FNT = '/home/claude/hf/bm35m/assets/fonts/somar.otf'
def tw(t, size): return ImageFont.truetype(FNT, int(size)).getlength(t, direction='rtl', features=['-kern'])

# ---------- المشروع ----------
for d in ['assets/img', 'assets/audio', 'assets/vid']: os.makedirs(f'{PROJ}/{d}', exist_ok=True)
for f in ['fonts', 'gsap.min.js']:
    src = f'/home/claude/hf/bm35m/assets/{f}'; dst = f'{PROJ}/assets/{f}'
    if not os.path.exists(dst): (shutil.copytree if os.path.isdir(src) else shutil.copy)(src, dst)
for f in ['click.mp3', 'whoosh.wav', 'whoosh2.wav', 'keys.wav']: shutil.copy(f'/home/claude/hf/bm35m/assets/audio/{f}', f'{PROJ}/assets/audio/{f}')
shutil.copy(MP3, f'{PROJ}/assets/audio/vo.mp3')
for f in ['logo_w_en.png', 'logo_mapw.png', 'logo_full.png']: shutil.copy(f'/home/claude/hf/alt_common/{f}', f'{PROJ}/assets/img/{f}')
shutil.copy('/home/claude/hf/bm35m/assets/img/logo.png', f'{PROJ}/assets/img/logo.png')
for f in ['hyperframes.json', 'package.json', 'meta.json']:
    open(f'{PROJ}/{f}', 'w').write(open(f'/home/claude/hf/bm35m/{f}').read().replace('bm35m', f'bassam{NN}'))

LO = (0x1F, 0x15, 0x46); HI = (0xD2, 0xC7, 0xFF)
def grade_img(im, g):
    if g == 'color': return im
    gr = ImageOps.autocontrast(im.convert('L'), cutoff=1)
    return gr.convert('RGB') if g == 'gray' else ImageOps.colorize(gr, LO, HI)
def fetch_img(pid):
    p = f'/tmp/alt/h_{pid}.jpg'; os.makedirs('/tmp/alt', exist_ok=True)
    if not os.path.exists(p): subprocess.run(['curl', '-s', '-o', p, f'https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&cs=tinysrgb&w=1800'], check=True)
    return Image.open(p).convert('RGB')
def fetch_vid(vid):
    p = f'/tmp/vd/c_{vid}.mp4'; os.makedirs('/tmp/vd', exist_ok=True)
    if not os.path.exists(p): subprocess.run(['curl', '-sL', '-o', p, f'https://www.pexels.com/download/video/{vid}/'], check=True)
    return p
def crop(im, w_, h_, fx=.5, fy=.5):
    w, h = im.size; r = w_ / h_
    cw, ch = (int(h * r), h) if w / h > r else (w, int(w / r))
    x = int(min(max(fx * w - cw / 2, 0), w - cw)); y = int(min(max(fy * h - ch / 2, 0), h - ch))
    return im.crop((x, y, x + cw, y + ch)).resize((w_, h_), Image.LANCZOS)
LUT = {'gray': 'format=gray,format=yuv420p', 'color': 'format=yuv420p',
       'duo': "format=gray,format=rgb24,lutrgb=r='31+(210-31)*val/255':g='21+(199-21)*val/255':b='70+(255-70)*val/255',format=yuv420p"}
def make_media(k, M, w_, h_, g):
    """يرجع (html داخل الإطار, مدة) — صورة أو فيديو مقصوص ومعالج"""
    if 'img' in M:
        im = fetch_img(M['img']); crop(grade_img(im, g), w_, h_, M.get('fx', .5), M.get('fy', .5)).save(f'{PROJ}/assets/img/m{k}.jpg', quality=90)
        return f'<img src="assets/img/m{k}.jpg" alt="">', None
    src = fetch_vid(M['vid']); ss = M.get('ss', 0); dur = M.get('dur', 6)
    info = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout.strip().split(',')
    vw, vh = int(info[0]), int(info[1]); r = w_ / h_
    cw, ch = (int(vh * r), vh) if vw / vh > r else (vw, int(vw / r))
    cw -= cw % 2; ch -= ch % 2
    cx = int(min(max(M.get('fx', .5) * vw - cw / 2, 0), vw - cw)); cy = int(min(max(M.get('fy', .5) * vh - ch / 2, 0), vh - ch))
    rate = M.get('rate', 1.0)
    vf = f"crop={cw}:{ch}:{cx}:{cy},scale={w_}:{h_}:flags=lanczos,setpts={1/rate:.4f}*PTS,fps=30,{LUT[g]}"
    out = f'{PROJ}/assets/vid/v{k}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', f'{dur*rate:.2f}', '-i', src, '-vf', vf, '-an', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-movflags', '+faststart', out], check=True)
    return None, dur

H_ = []; J = []; CSS = []; VIDS = []
def tl(s): J.append(s)

# ---------- الوسائط لكل مشهد ----------
def media_block(k, S, box, cls, g):
    x, y, w_, h_ = box
    M = S['media']; html, dur = make_media(k, M, w_, h_, g)
    t0 = LS[k] - 0.12; t1 = (LS[k + 1] - 0.12) if k + 1 < NS else TOTAL
    if html is None:     # فيديو: الوقت على <video> نفسه
        vd = min(dur, t1 - t0 + 0.05)
        VIDS.append(f'<video id="vid{k}" class="clip" src="assets/vid/v{k}.mp4" muted playsinline data-start="{t0:.3f}" data-duration="{vd:.3f}" data-track-index="{3+k%2}"></video>')
        html = f'%%VID{k}%%'
    H_.append(f'<div class="md {cls}" id="md{k}" style="left:{x}px;top:{y}px;width:{w_}px;height:{h_}px"><div class="mdi" id="mdi{k}">{html}</div></div>')
    dz = S.get('drift', 1.08); dx = S.get('dx', 0)
    tl(f'tl.fromTo("#mdi{k}",{{scale:1,x:0}},{{scale:{dz},x:{dx},duration:{t1-t0+0.2:.2f},ease:"none"}},{t0:.3f});')
    return t0, t1

# ---------- النص: كلمة كبيرة + سطر صغير، مربع بنفسجي على كلمة وحدة ----------
def text_block(k, S, top, align, big_col, small_col, maxw=SAFE_R - SAFE_L, big_size=170, small_size=54, small_above=False):
    a, b = S['a'], S['b']; b0, b1 = S['big']; key = S['key']
    # اسم المتجر وحدة وحدة: ما يتقسم بين الكبير والصغير
    def word(i, cls):
        t = disp(i)
        if i == key: return f'<span class="w kw {cls}" id="w{i}"><i class="kb"></i><b>{t}</b></span>'
        return f'<span class="w {cls}" id="w{i}">{t}</span>'
    hide_big = S.get('logo_word')      # كلمة المتجر تظهر كشعار بدل النص الكبير
    bigi = [i for i in range(b0, b1 + 1) if i != hide_big]
    smalli = [i for i in range(a, b + 1) if not (b0 <= i <= b1) and i != hide_big]
    btxt = ' '.join(disp(i) for i in bigi); bs = big_size
    rows = 1
    while bs > 96 and tw(btxt, bs) * 1.05 + (0.4 * bs if key in bigi else 0) > maxw: bs -= 4
    if tw(btxt, bs) * 1.05 > maxw: rows = 2
    stxt = ' '.join(disp(i) for i in smalli); ss = small_size
    while ss > 40 and tw(stxt, ss) * 1.05 + (0.4 * ss if key in smalli else 0) > maxw * 2: ss -= 2
    big_html = ' '.join(word(i, 'big') for i in bigi)
    small_html = ' '.join(word(i, 'sml') for i in smalli)
    bl = f'<div class="bgl" style="font-size:{bs}px;color:{big_col}">{big_html}</div>' if bigi else ''
    sl = f'<div class="sml-l" style="font-size:{ss}px;color:{small_col}">{small_html}</div>' if smalli else ''
    inner = (sl + bl) if small_above else (bl + sl)
    H_.append(f'<div class="tx" id="tx{k}" style="top:{top}px;left:{SAFE_L}px;width:{maxw}px;text-align:{align}">{inner}</div>')
    t1 = LS[k + 1] if k + 1 < NS else OUT
    tl(f'tl.set("#tx{k}",{{opacity:1}},{LS[k]-0.15:.3f});')
    for i in range(a, b + 1):
        if i == hide_big: continue
        s = sp[i][1] - 0.05
        if b0 <= i <= b1:
            tl(f'tl.fromTo("#w{i}",{{opacity:0,scale:1.35,filter:"blur(14px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:.32,ease:"power3.out"}},{s:.3f});')
        else:
            tl(f'tl.fromTo("#w{i}",{{opacity:0,y:18}},{{opacity:1,y:0,duration:.25,ease:"power2.out"}},{s:.3f});')
        if i == key:
            tl(f'tl.fromTo("#w{i} .kb",{{scaleX:0}},{{scaleX:1,duration:.3,ease:"expo.out"}},{s+0.05:.3f});')
            tl(f'tl.to("#w{i} b",{{color:"#fff",duration:.12}},{s+0.08:.3f});')
    tl(f'tl.set("#tx{k}",{{opacity:0}},{t1-0.12:.3f});')

def bg(k, color, grid=False):
    t0 = LS[k] - 0.12; t1 = (LS[k + 1] - 0.12) if k + 1 < NS else TOTAL
    H_.append(f'<div class="bg{" grid" if grid else ""}" id="bg{k}" style="background-color:{color}"></div>')
    return t0, t1

def show(ids, t0, t1):
    for i in ids:
        tl(f'tl.set("{i}",{{opacity:1}},{t0:.3f});')
        if t1 < TOTAL - 0.01: tl(f'tl.set("{i}",{{opacity:0}},{t1:.3f});')

def pixel_transition(t, color, seed, cols=8, rows=14):
    rng = random.Random(seed * 7 + NN); n = cols * rows; order = list(range(n)); rng.shuffle(order)
    cw = W / cols; chh = H / rows
    H_.append('<div class="pxw">' + ''.join(f'<i class="px" id="px{seed}_{j}" style="left:{(j%cols)*cw:.1f}px;top:{(j//cols)*chh:.1f}px;width:{cw+1:.1f}px;height:{chh+1:.1f}px;background:{color}"></i>' for j in range(n)) + '</div>')
    for rank, j in enumerate(order):
        d = rank / n * 0.2
        tl(f'tl.set("#px{seed}_{j}",{{opacity:1}},{t-0.24+d:.3f});tl.set("#px{seed}_{j}",{{opacity:0}},{t+0.0+d:.3f});')

TORN_L = 'polygon(' + ','.join([f'{x}% {y}%' for x, y in [(100, 0), (100, 100), (0, 100)]] + [f'{[3,0,4,1,5,0,3,1,4][i%9]}% {100 - i*100/26:.1f}%' for i in range(27)]) + ')'
def scribble(cx, cy, r, seed):
    rng = random.Random(seed); pts = []
    import math
    for i in range(0, 380, 14):
        a = math.radians(i - 90); rr = r * (1 + rng.uniform(-0.09, 0.09))
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d = 'M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in pts)
    return d

# =============== المشاهد ===============
for k, S in enumerate(SC):
    kind = S['kind']; key_t = sp[S['key']][1]
    if kind == 'dots':          # بنفسجي فاتح + صورة رمادية تظهر بنقاط halftone + كلمة بنفسجية كبيرة فوق
        t0, t1 = bg(k, LAV, grid=True)
        media_block(k, S, (150, 640, 780, 900), 'halftone', 'gray')
        show([f'#bg{k}', f'#md{k}'], t0, t1)
        tl(f'tl.fromTo("#md{k}",{{"--r":"0px"}},{{"--r":"9px",duration:.9,ease:"power2.out"}},{t0:.3f});')
        tl(f'tl.to("#md{k}",{{"--r":"30px",duration:.6,ease:"power2.in"}},{t0+1.3:.3f});')
        text_block(k, S, 250, 'right', P, NAVY, big_size=160)
    elif kind == 'strip':       # كحلي + شريط صورة طولي يسار + نص أبيض يمين
        t0, t1 = bg(k, DARK)
        media_block(k, S, (SAFE_L, 430, 330, 980), 'plain', S.get('grade', 'gray'))
        show([f'#bg{k}', f'#md{k}'], t0, t1)
        tl(f'tl.fromTo("#md{k}",{{clipPath:"inset(0 0 100% 0)"}},{{clipPath:"inset(0 0 0% 0)",duration:.45,ease:"power3.out"}},{t0:.3f});')
        text_block(k, S, 760, 'right', '#FFFFFF', '#C9BCFF', maxw=SAFE_R - 440, big_size=150, small_size=48, small_above=True)
        H_[-1] = H_[-1].replace(f'left:{SAFE_L}px', 'left:440px')
    elif kind == 'torn':        # فاتح + صورة رمادية مربعة بحافة ممزقة + دائرة خربشة بنفسجية متوهجة + كلمة بنفسجية تحت
        t0, t1 = bg(k, LAV, grid=True)
        media_block(k, S, (180, 400, 720, 720), 'torn', 'gray')
        cx, cy, r = S.get('ring', (540, 760, 210))
        H_.append(f'<svg class="ring" id="rg{k}" viewBox="0 0 1080 1920"><path d="{scribble(cx, cy, r, k)}"/></svg>')
        show([f'#bg{k}', f'#md{k}', f'#rg{k}'], t0, t1)
        tl(f'tl.fromTo("#md{k}",{{x:-160,opacity:0}},{{x:0,opacity:1,duration:.4,ease:"power3.out"}},{t0:.3f});')
        tl(f'tl.fromTo("#rg{k} path",{{strokeDashoffset:1800}},{{strokeDashoffset:0,duration:.7,ease:"power2.out"}},{key_t-0.1:.3f});')
        text_block(k, S, 1180, 'center', P, NAVY, big_size=170, small_size=50)
    elif kind == 'full':        # لقطة رمادية بكامل الشاشة + كلمة بيضاء كبيرة فوق يمين
        t0, t1 = bg(k, DARK)
        media_block(k, S, (0, 0, W, H), 'plain', S.get('grade', 'gray'))
        H_.append(f'<div class="shade" id="sh{k}"></div>')
        show([f'#bg{k}', f'#md{k}', f'#sh{k}'], t0, t1)
        text_block(k, S, S.get('ty', 420), 'right', '#FFFFFF', '#FFFFFF', big_size=170)
        H_[-1] = H_[-1].replace('class="tx"', 'class="tx shadowtxt"')
    elif kind == 'duo':         # لقطة duotone بنفسجي بكامل الشاشة + كلمة بيضاء بالنص
        t0, t1 = bg(k, NAVY)
        media_block(k, S, (0, 0, W, H), 'plain', 'duo')
        show([f'#bg{k}', f'#md{k}'], t0, t1)
        text_block(k, S, S.get('ty', 760), 'center', '#FFFFFF', '#FFFFFF', big_size=180)
    elif kind == 'tags':        # فاتح + ملصق ورق ممزق يتقلّب مع كل كلمة + صورة بدائرة تحت
        t0, t1 = bg(k, LAV, grid=True)
        media_block(k, S, (340, 1110, 400, 400), 'circle', 'gray')
        tg = ''.join(f'<div class="tag {st}" id="tg{k}_{j}"><i></i><span>{txt}</span></div>' for j, (txt, wi, st) in enumerate(S['tags']))
        H_.append(f'<div class="tagw" id="tw{k}">{tg}</div>')
        show([f'#bg{k}', f'#md{k}', f'#tw{k}'], t0, t1)
        tl(f'tl.fromTo("#md{k}",{{scale:.3,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"back.out(1.7)"}},{t0+0.1:.3f});')
        for j, (txt, wi, st) in enumerate(S['tags']):
            ts = sp[wi][1] - 0.08
            tl(f'tl.fromTo("#tg{k}_{j}",{{rotationX:-90,opacity:0}},{{rotationX:0,opacity:1,duration:.22,ease:"power2.out"}},{ts:.3f});')
            if j + 1 < len(S['tags']):
                tl(f'tl.to("#tg{k}_{j}",{{rotationX:90,opacity:0,duration:.16,ease:"power2.in"}},{sp[S["tags"][j+1][1]][1]-0.24:.3f});')
        text_block(k, S, 640, 'center', P, NAVY, big_size=150, small_size=50)
    elif kind == 'logo':        # بنفسجي + كشف الشعار حرف حرف (MAP أبيض) + صورة/لقطة بدائرة + نص أبيض
        t0, t1 = bg(k, P, grid=True)
        media_block(k, S, (290, 640, 500, 500), 'circle', 'gray')
        LET = [(2, 292), (334, 712), (712, 1023), (1056, 1409), (1435, 1766), (1792, 2075)]
        LW = 780; sc = LW / 2078; lh = 506 * sc
        parts = ''.join(f'<i class="lt" id="lt{k}_{j}" style="clip-path:inset(0 {LW-(bb+2)*sc:.1f}px {lh-300*sc:.1f}px {max(0,aa-2)*sc:.1f}px)"></i>' for j, (aa, bb) in enumerate(LET))
        parts += f'<i class="lt" id="lt{k}_ar" style="clip-path:inset({300*sc:.1f}px 0 0 0)"></i>'
        H_.append(f'<div class="lrv" id="lr{k}" style="left:{(W-LW)/2:.0f}px;top:300px;width:{LW}px;height:{lh:.0f}px">{parts}</div>')
        show([f'#bg{k}', f'#md{k}', f'#lr{k}'], t0, t1)
        tl(f'tl.fromTo("#md{k}",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.5,ease:"back.out(1.6)"}},{t0+0.05:.3f});')
        at = sp[S['logo_word']][1] - 0.08
        for j in range(6): tl(f'tl.fromTo("#lt{k}_{j}",{{opacity:0,y:34}},{{opacity:1,y:0,duration:.16,ease:"power3.out"}},{at+j*0.075:.3f});')
        tl(f'tl.fromTo("#lt{k}_ar",{{opacity:0}},{{opacity:1,duration:.25}},{at+6*0.075:.3f});')
        text_block(k, S, 1190, 'center', '#FFFFFF', '#FFFFFF', big_size=130, small_size=46)
        H_[-1] = H_[-1].replace('class="tx"', 'class="tx onp"')
    elif kind == 'brand':       # لقطة duotone + الشعار الإنجليزي أبيض كبير بدل كلمة المتجر
        t0, t1 = bg(k, NAVY)
        media_block(k, S, (0, 0, W, H), 'plain', 'duo')
        H_.append(f'<img class="lgw" id="lg{k}" src="assets/img/logo_w_en.png" alt="">')
        show([f'#bg{k}', f'#md{k}', f'#lg{k}'], t0, t1)
        tl(f'tl.fromTo("#lg{k}",{{opacity:0,scale:1.25,filter:"blur(12px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:.4,ease:"power3.out"}},{sp[S["logo_word"]][1]-0.05:.3f});')
        text_block(k, S, 980, 'center', '#FFFFFF', '#FFFFFF', big_size=130, small_size=48)
    if S.get('px'): pixel_transition(LS[k] - 0.12, S['px'], k)
    for tg in S.get('stickers', []):     # ملصق ورقي إضافي (مثلاً 59%)
        txt, wi, st, pos = tg; idn = f'st{k}_{wi}'
        H_.append(f'<div class="tag {st} one" id="{idn}" style="{pos}"><i></i><span>{txt}</span></div>')
        tl(f'tl.fromTo("#{idn}",{{rotationX:-90,opacity:0}},{{rotationX:0,opacity:1,duration:.24,ease:"power2.out"}},{sp[wi][1]-0.06:.3f});')
        tl(f'tl.set("#{idn}",{{opacity:0}},{(LS[k+1] if k+1<NS else OUT)-0.12:.3f});')

# ---------- الختامية الكحلية المعتمدة ----------
OH, NCSS, NJ, NEND = navy_outro(OUT)
J.extend(NJ)

# ---------- الغلاف (التخطيط الجديد) ----------
c1, c2, ci = COVER
M = SC[ci]['media']
if 'img' in M: cim = fetch_img(M['img'])
else:
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(M.get('ss', 0) + M.get('cover_t', 1.0)), '-i', fetch_vid(M['vid']), '-frames:v', '1', '/tmp/_cv.png'], check=True)
    cim = Image.open('/tmp/_cv.png').convert('RGB')
crop(cim, 860, 620, M.get('cfx', M.get('fx', .5)), M.get('cfy', M.get('fy', .5))).save(f'{PROJ}/assets/img/c1.jpg', quality=93)
cs = 150
while tw(c2, cs) * 1.06 + 128 > 930 and cs > 80: cs -= 4
CV = (f'<div id="cover"><div class="cv1">{c1}</div><div class="cv2"><span style="--cs:{cs}px">{c2}</span></div>'
      f'<div class="cvc"><img src="assets/img/c1.jpg" alt=""></div><img class="cvl" src="assets/img/logo.png" alt=""></div>')
tl('tl.set("#cover",{opacity:0},0.22);')

# ---------- الصوت ----------
AU = [f'<audio id="vo" class="clip" src="assets/audio/vo.mp3" data-start="{OFF}" data-duration="{VO_END-OFF+0.3:.2f}" data-track-index="10" data-volume="1"></audio>']
n = 0
for k in range(1, NS):
    AU.append(f'<audio id="fx{n}" class="clip" src="assets/audio/{"whoosh.wav" if k%2 else "whoosh2.wav"}" data-start="{max(LS[k]-0.28,OFF):.3f}" data-duration="0.6" data-track-index="{11+n%3}" data-volume="0.3"></audio>'); n += 1
for k, S in enumerate(SC):
    AU.append(f'<audio id="fx{n}" class="clip" src="assets/audio/click.mp3" data-start="{sp[S["key"]][1]:.3f}" data-duration="0.4" data-track-index="{14+n%2}" data-volume="0.3"></audio>'); n += 1
AU.append(f'<audio id="fx{n}" class="clip" src="assets/audio/whoosh2.wav" data-start="{OUT:.3f}" data-duration="0.6" data-track-index="16" data-volume="0.45"></audio>')
AU.append(f'<audio id="fxkeys" class="clip" src="assets/audio/keys.wav" data-start="{OUT+0.05+1.55:.3f}" data-duration="1.15" data-track-index="17" data-volume="0.9"></audio>')

body = ''.join(H_)
for k in range(NS):
    if f'%%VID{k}%%' in body:
        v = next(x for x in VIDS if f'id="vid{k}"' in x); body = body.replace(f'%%VID{k}%%', v)
BASE = open('/home/claude/hf/bassam_style.css').read() + open('/home/claude/hf/alt_style.css').read().split('/* الغلاف */')[1]
html = f'''<!doctype html>
<html lang="ar">
<head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="assets/gsap.min.js"></script>
<style>{BASE}{"".join(CSS)}{NCSS}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
<div id="base"></div>
{body}
{OH}
{CV}
{"".join(AU)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(J)}
window.__timelines["main"] = tl;
</script>
</body></html>'''
open(f'{PROJ}/index.html', 'w').write(html)
json.dump({'TOTAL': TOTAL, 'OUT': OUT, 'LS': LS, 'corr': CORR,
           'lines': [[disp(i) for i in range(S['a'], S['b'] + 1)] for S in SC],
           'keys': [disp(S['key']) for S in SC], 'kinds': [S['kind'] for S in SC],
           'media': [S['media'] for S in SC]}, open(f'{PROJ}/timing.json', 'w'), ensure_ascii=False, indent=1)
print('TOTAL', TOTAL, 'OUT', round(OUT, 2), 'LS', [round(x, 2) for x in LS])
print('keys', [disp(S['key']) for S in SC])
