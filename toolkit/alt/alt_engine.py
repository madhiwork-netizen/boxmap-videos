# ===================== محرك النسخ البديلة (alt) — بوكس ماب =====================
# يحتاج من ملف الإعداد: NN, MODE, LINES[(a,b,key)], SEC, IMGS[{id,fy}], COVER, OV (عناصر كل سطر)
import json, re, subprocess, os, shutil, random, sys
from PIL import Image, ImageFont
sys.path.insert(0, '/home/claude/hf')
from navy_outro import navy_outro
PROJ = f'/home/claude/hf/alt{NN}'
VO = f'/home/claude/v2m/{NN}/transcript.json'
MP3 = f'/home/claude/v2m/{NN}/vo.mp3'
OFF = 0.25
W, H = 1080, 1920
P = '#856CF4'; NAVY = '#1F1546'; INK = '#1C182B'; LAVBG = '#F3EFFF'

# ---------- الكلمات من الترانسكربت (بدون وسوم الإخراج) ----------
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
    o = subprocess.run(['ffmpeg', '-hide_banner', '-i', MP3, '-af', f'silencedetect=n={n}dB:d={d}', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    st = [float(v) for v in re.findall(r'silence_start: ([\d.]+)', o)]
    en = [float(v) for v in re.findall(r'silence_end: ([\d.]+)', o)]
    return list(zip(st, en))
COARSE = silences(-38, 0.12); FINE = silences(-40, 0.05)
CORR = {}
for k, (a, b, key) in enumerate(LINES):
    tA = sp[a][1]
    if k == 0:
        act = next((e for s, e in FINE if s < 0.02 and e < 0.4), 0.0)
    else:
        lo = sp[a - 1][1] + 0.1
        cands = [e for s, e in COARSE if lo < e <= tA + 0.2]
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
def disp(x):
    x = x.translate(STRIP)
    for ch in '.،,!»«؟:': x = x.replace(ch, '')
    lx = x.lower()
    if lx == 'box': return 'بوكس'
    if lx == 'map': return 'ماب'
    return re.sub('(?i)boxmap|بوكسماب|بكسماب', 'بوكس ماب', x)
PAIR = {i for i in range(len(sp) - 1) if sp[i][0].lower() == 'box' and sp[i + 1][0].lower().startswith('map')}
# كلمة وحدة مميّزة: اسم المتجر إن وجد بالسطر وإلا الكلمة المختارة
KEYS = []
for a, b, key in LINES:
    pr = [p for p in range(a, b + 1) if p in PAIR or 'بوكس ماب' in disp(sp[p][0])]
    KEYS.append(pr[0] if pr else key)
VO_END = sp[-1][2]; OUT = VO_END + 0.35; TOTAL = round(OUT + 3.6, 2)
LS = [sp[a][1] for a, *_ in LINES] + [OUT]
NL = len(LINES)
SOL = next(k for k, s in enumerate(SEC) if s == 'S')

FNT = '/home/claude/hf/bm35m/assets/fonts/somar.otf'
def tw(t, size): return ImageFont.truetype(FNT, int(size)).getlength(t, direction='rtl', features=['-kern'])

# ---------- تجهيز المشروع ----------
os.makedirs(f'{PROJ}/assets/img', exist_ok=True); os.makedirs(f'{PROJ}/assets/audio', exist_ok=True)
for f in ['fonts', 'gsap.min.js']:
    src = f'/home/claude/hf/bm35m/assets/{f}'; dst = f'{PROJ}/assets/{f}'
    if not os.path.exists(dst): (shutil.copytree if os.path.isdir(src) else shutil.copy)(src, dst)
for f in ['click.mp3', 'whoosh.wav', 'whoosh2.wav', 'keys.wav']:
    shutil.copy(f'/home/claude/hf/bm35m/assets/audio/{f}', f'{PROJ}/assets/audio/{f}')
shutil.copy(MP3, f'{PROJ}/assets/audio/vo.mp3')
for f in ['logo_w_en.png', 'logo_mapw.png', 'logo_full.png']:
    shutil.copy(f'/home/claude/hf/alt_common/{f}', f'{PROJ}/assets/img/{f}')
shutil.copy('/home/claude/hf/bm35m/assets/img/logo.png', f'{PROJ}/assets/img/logo.png')
for f, v in [('hyperframes.json', None), ('package.json', None), ('meta.json', None)]:
    s = open(f'/home/claude/hf/bm35m/{f}').read().replace('bm35m', f'alt{NN}'); open(f'{PROJ}/{f}', 'w').write(s)

def fetch(pid):
    p = f'/tmp/alt/h_{pid}.jpg'
    if not os.path.exists(p):
        os.makedirs('/tmp/alt', exist_ok=True)
        subprocess.run(['curl', '-s', '-o', p, f'https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&cs=tinysrgb&w=1600'], check=True)
    return Image.open(p).convert('RGB')
def crop(im, tw_, th_, fy=0.5, fx=0.5):
    w, h = im.size; r = tw_ / th_
    if w / h > r: cw, ch = int(h * r), h
    else: cw, ch = w, int(w / r)
    x = int(min(max(fx * w - cw / 2, 0), w - cw)); y = int(min(max(fy * h - ch / 2, 0), h - ch))
    return im.crop((x, y, x + cw, y + ch)).resize((tw_, th_), Image.LANCZOS)
def duotone(im, lo=(0x1F, 0x15, 0x46), hi=(0xD9, 0xD0, 0xFF), gamma=1.0):
    from PIL import ImageOps
    g = ImageOps.autocontrast(im.convert('L'), cutoff=1).point(lambda v: int(255 * ((v / 255) ** gamma)))
    return ImageOps.colorize(g, lo, hi)
for k, I in enumerate(IMGS):
    im = fetch(I['id'])
    if MODE in ('chat', 'myth'):
        c = crop(im, 1188, 2112, I.get('fy', .5), I.get('fx', .5)); duotone(c, gamma=I.get('g', 1.0)).save(f'{PROJ}/assets/img/s{k+1}.jpg', quality=90)
    elif MODE == 'split':
        crop(im, 1000, 1000, I.get('fy', .5), I.get('fx', .5)).save(f'{PROJ}/assets/img/s{k+1}.jpg', quality=90)
    else:
        crop(im, 760, 760, I.get('fy', .5), I.get('fx', .5)).save(f'{PROJ}/assets/img/s{k+1}.jpg', quality=90)
    crop(im, 860, 620, I.get('fy', .5), I.get('fx', .5)).save(f'{PROJ}/assets/img/c{k+1}.jpg', quality=92)

H_ = []; J = []; CSS = []
def tl(s): J.append(s)

# ---------- العنوان: كلمة كلمة + مربع بنفسجي على كلمة وحدة ----------
TS = {'chat': dict(size=94, color='#FFFFFF', top=250, align='right', maxw=930, rows=3, anim='side'),
      'split': dict(size=86, color=INK, top=240, align='center', maxw=930, rows=3, anim='rise'),
      'route': dict(size=84, color=INK, top=230, align='center', maxw=930, rows=3, anim='pop'),
      'myth': dict(size=132, color='#FFFFFF', top=560, align='center', maxw=930, rows=4, anim='drop')}[MODE]
def units(a, b):
    u = []; i = a
    while i <= b:
        if i in PAIR: u.append([i, i + 1]); i += 2
        else: u.append([i]); i += 1
    return u
def utext(u): return ' '.join(disp(sp[i][0]) for i in u)
TITLE_BOTTOM = []
for k, (a, b, key) in enumerate(LINES):
    U = units(a, b); size = TS['size']
    while True:
        rows = [[]]; pad = 0.45 * size
        for u in U:
            cand = rows[-1] + [u]
            wdt = tw(' '.join(utext(x) for x in cand), size) * 1.04 + (pad if any(KEYS[k] in x for x in cand) else 0)
            if rows[-1] and wdt > TS['maxw']: rows.append([u])
            else: rows[-1] = cand
        if len(rows) <= TS['rows'] or size < 60: break
        size -= 4
    lh = size * 1.32
    TITLE_BOTTOM.append(TS['top'] + lh * len(rows))
    html = []
    for r in rows:
        ws = []
        for u in r:
            t = utext(u); idn = f'w{u[0]}'
            if KEYS[k] in u: ws.append(f'<span class="w kw" id="{idn}"><i class="kb"></i><b>{t}</b></span>')
            else: ws.append(f'<span class="w" id="{idn}">{t}</span>')
        html.append(f'<div class="tr">{" ".join(ws)}</div>')
    H_.append(f'<div class="ttl" id="t{k}" style="font-size:{size}px;line-height:{lh:.0f}px">{"".join(html)}</div>')
    t0, t1 = LS[k], LS[k + 1]
    tl(f'tl.set("#t{k}",{{opacity:1}},{t0-0.2:.3f});')
    A = TS['anim']
    for u in U:
        s = sp[u[0]][1] - 0.06; idn = f'#w{u[0]}'
        if A == 'side': fr, to = '{opacity:0,x:60,filter:"blur(8px)"}', '{opacity:1,x:0,filter:"blur(0px)",duration:.32,ease:"power3.out"}'
        elif A == 'rise': fr, to = '{opacity:0,y:40}', '{opacity:1,y:0,duration:.3,ease:"power3.out"}'
        elif A == 'pop': fr, to = '{opacity:0,scale:.6}', '{opacity:1,scale:1,duration:.32,ease:"back.out(2.4)"}'
        else: fr, to = '{opacity:0,y:-70,skewX:-8}', '{opacity:1,y:0,skewX:0,duration:.34,ease:"power4.out"}'
        tl(f'tl.fromTo("{idn}",{fr},{to},{s:.3f});')
        if KEYS[k] in u:
            tl(f'tl.fromTo("{idn} .kb",{{scaleX:0}},{{scaleX:1,duration:.32,ease:"expo.out"}},{s+0.04:.3f});')
            tl(f'tl.to("{idn} b",{{color:"#fff",duration:.15}},{s+0.08:.3f});')
    tl(f'tl.to("#t{k}",{{opacity:0,duration:.22,ease:"power2.in"}},{t1-0.22:.3f});')

# ---------- انتقال المربعات (pixel blocks) — ترتيب ثابت بالبذرة ----------
def pixel_transition(t, color, cols=8, rows=14, seed=0):
    rng = random.Random(seed); n = cols * rows; order = list(range(n)); rng.shuffle(order)
    cw = W / cols; chh = H / rows; ids = []
    cells = []
    for j in range(n):
        r, c = divmod(j, cols)
        cells.append(f'<i class="px" id="px{seed}_{j}" style="left:{c*cw:.1f}px;top:{r*chh:.1f}px;width:{cw+1:.1f}px;height:{chh+1:.1f}px;background:{color}"></i>')
    H_.append(f'<div class="pxw">{"".join(cells)}</div>')
    for rank, j in enumerate(order):
        d = rank / n * 0.22
        tl(f'tl.set("#px{seed}_{j}",{{opacity:1}},{t-0.26+d:.3f});tl.set("#px{seed}_{j}",{{opacity:0}},{t+0.02+d:.3f});')

def scene_times(k):
    return LS[k] - 0.15, (LS[k + 1] - 0.15 if k + 1 < NL else TOTAL)

# =============== المفاهيم ===============
if MODE in ('chat', 'myth'):
    # صور كاملة الشاشة بلون duotone وحركة كاميرا مستمرة
    for k in range(NL):
        t0, t1 = scene_times(k)
        H_.append(f'<div class="fb" id="f{k}"><img src="assets/img/s{k+1}.jpg" alt=""></div>')
        tl(f'tl.set("#f{k}",{{opacity:1}},{t0:.3f});')
        if k < NL - 1: tl(f'tl.set("#f{k}",{{opacity:0}},{t1:.3f});')
        dx = 40 if k % 2 else -40
        tl(f'tl.fromTo("#f{k} img",{{scale:1.0,x:0}},{{scale:1.1,x:{dx},duration:{t1-t0+0.3:.2f},ease:"none"}},{t0:.3f});')
        if k > 0: pixel_transition(LS[k] - 0.15, P if k % 2 else NAVY, seed=k)
    H_.append('<div id="vig"></div>')
    H_.append('<img id="lgw" src="assets/img/logo_w_en.png" alt="">')
    tl(f'tl.to("#lgw",{{opacity:0,duration:.3}},{OUT-0.2:.3f});')

if MODE == 'chat':
    # هاتف/محادثة مع المندوب: فقاعات تتراكم وتنسحب للأعلى
    H_.append('<div id="ph"><div class="phh"><i class="av"></i><div><b>المندوب</b><em id="phs">متصل الحين</em></div></div><div id="chat"></div></div>')
    BUB = []
    for k, o in enumerate(OV):
        for m in o.get('msgs', []):
            BUB.append((k, m))
    y = 0; hist = []
    for n, (k, m) in enumerate(BUB):
        side = m['side']; txt = m['text']; at = sp[m['at']][1] if 'at' in m else LS[k] + 0.45
        cls = {'in': 'bi', 'out': 'bo', 'sys': 'bs', 'cust': 'bc'}[side]
        who = m.get('who', '')
        H_.append(f'<div class="bub {cls}" id="b{n}">{f"<small>{who}</small>" if who else ""}{txt}</div>')
        hgt = 116 if not who else 156
        # كل الفقاعات السابقة تطلع فوق
        for (pn, ph_) in hist:
            pass
        tl(f'tl.fromTo("#b{n}",{{opacity:0,y:40,scale:.9}},{{opacity:1,y:0,scale:1,duration:.38,ease:"back.out(1.8)"}},{at:.3f});')
        tl(f'tl.to(".bub.up{n}",{{y:"-={hgt+22}",duration:.35,ease:"power3.out"}},{at:.3f});')
        hist.append((n, hgt))
        # فقاعات أقدم من 3 تختفي
        if len(hist) > 3:
            old = hist[-4][0]; tl(f'tl.to("#b{old}",{{opacity:0,duration:.25}},{at:.3f});')
        if m.get('typing'):
            tl(f'tl.call(()=>{{document.getElementById("phs").textContent="يكتب..."}},null,{at-0.6:.3f});tl.call(()=>{{document.getElementById("phs").textContent="متصل الحين"}},null,{at:.3f});')
    # الفقاعات داخل شاشة المحادثة + كلاسات up للأقدم
    bh = []
    for n in range(len(BUB)):
        ups = ' '.join(f'up{j}' for j in range(n + 1, len(BUB)))
        h = next(x for x in H_ if x.startswith('<div class="bub') and f'id="b{n}"' in x)
        H_.remove(h); bh.append(h.replace('class="bub', f'class="{ups} bub', 1))
    H_ = [x.replace('<div id="chat"></div>', '<div id="chat">' + ''.join(bh) + '</div>') for x in H_]
    tl(f'tl.fromTo("#ph",{{y:120,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"power3.out"}},{LS[0]+0.2:.3f});')
    tl(f'tl.to("#ph",{{y:80,opacity:0,duration:.35,ease:"power2.in"}},{OUT-0.4:.3f});')

if MODE == 'myth':
    for k, o in enumerate(OV):
        for n, tg in enumerate(o.get('tags', [])):
            idn = f'tg{k}_{n}'; at = sp[tg['at']][1] if 'at' in tg else LS[k] + 0.5
            sty = tg.get('style', 'paper')
            pos = tg.get('pos', 'left:50%;top:1290px;')
            H_.append(f'<div class="tag {sty}" id="{idn}" style="{pos}--r:{tg.get("rot",-6)}deg">{tg["text"]}</div>')
            tl(f'tl.fromTo("#{idn}",{{opacity:0,scale:1.6,rotation:{tg.get("rot",-6)-10}}},{{opacity:1,scale:1,rotation:{tg.get("rot",-6)},duration:.32,ease:"back.out(2)"}},{at:.3f});')
            hide = LS[k + 1] - 0.25 if k + 1 < NL else OUT - 0.2
            tl(f'tl.to("#{idn}",{{opacity:0,duration:.2}},{hide:.3f});')
        if o.get('logo_reveal'):
            # كشف الشعار حرف حرف على لوحة بنفسجية (MAP أبيض)
            LET = [(2, 292), (334, 712), (712, 1023), (1056, 1409), (1435, 1766), (1792, 2075)]
            LW = 760; sc = LW / 2078; lh = 506 * sc
            parts = ''.join(f'<i class="lt" id="lt{j}" style="clip-path:inset(0 {LW-(b+2)*sc:.1f}px {lh-300*sc:.1f}px {max(0,a-2)*sc:.1f}px)"></i>' for j, (a, b) in enumerate(LET))
            parts += f'<i class="lt" id="ltar" style="clip-path:inset({300*sc:.1f}px 0 0 0)"></i>'
            H_.append(f'<div id="lrv"><div id="lrvl" style="width:{LW}px;height:{lh:.0f}px">{parts}</div></div>')
            at = sp[o['logo_reveal']][1] - 0.1
            tl(f'tl.fromTo("#lrv",{{clipPath:"inset(0 0 100% 0)"}},{{clipPath:"inset(0 0 0% 0)",duration:.3,ease:"power3.out"}},{at:.3f});')
            for j in range(6):
                tl(f'tl.fromTo("#lt{j}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.16,ease:"power3.out"}},{at+0.25+j*0.085:.3f});')
            tl(f'tl.fromTo("#ltar",{{opacity:0}},{{opacity:1,duration:.25}},{at+0.25+6*0.085:.3f});')
            tl(f'tl.to("#lrv",{{clipPath:"inset(100% 0 0% 0)",duration:.3,ease:"power3.in"}},{at+1.5:.3f});')
            tl(f'tl.to("#lgw",{{opacity:0,duration:.2}},{at:.3f});tl.to("#lgw",{{opacity:1,duration:.3}},{at+1.8:.3f});')
    CSS.append('#lrv{position:absolute;left:0;right:0;top:1400px;height:300px;background:#856CF4;z-index:30;display:flex;align-items:center;justify-content:center;clip-path:inset(0 0 100% 0);}'
               '#lrvl{position:relative;} #lrvl .lt{position:absolute;inset:0;background:url(assets/img/logo_mapw.png) 0 0/100% 100% no-repeat;opacity:0;}')

if MODE == 'split':
    # كرت صورة مربع + مسح «قبل/بعد» بمقبض سلايدر
    H_.append('<div id="card">' + ''.join(f'<div class="ci" id="ci{k}"><img src="assets/img/s{k+1}.jpg" alt=""></div>' for k in range(NL))
              + '<div id="bar"><i>⟷</i></div><div id="chip">قبل</div></div>')
    for k in range(NL):
        t0, t1 = scene_times(k)
        if k == 0:
            tl(f'tl.fromTo("#card",{{y:80,opacity:0,scale:.94}},{{y:0,opacity:1,scale:1,duration:.55,ease:"power3.out"}},{max(OFF,LS[0]-0.1):.3f});')
            tl(f'tl.set("#ci0",{{clipPath:"inset(0 0 0 0%)"}},0);')
        else:
            tl(f'tl.fromTo("#ci{k}",{{clipPath:"inset(0 0 0 100%)"}},{{clipPath:"inset(0 0 0 0%)",duration:.6,ease:"power2.inOut"}},{t0:.3f});')
            tl(f'tl.fromTo("#bar",{{left:"100%",opacity:1}},{{left:"0%",duration:.6,ease:"power2.inOut"}},{t0:.3f});')
            tl(f'tl.set("#bar",{{opacity:0}},{t0+0.62:.3f});')
        tl(f'tl.fromTo("#ci{k} img",{{scale:1.12}},{{scale:1.0,duration:{t1-t0+0.6:.2f},ease:"none"}},{t0:.3f});')
    tl(f'tl.call(()=>{{document.getElementById("chip").textContent="قبل"}},null,0);')
    tl(f'tl.call(()=>{{document.getElementById("chip").textContent="بعد"}},null,{LS[SOL]-0.15+0.3:.3f});')
    tl(f'tl.fromTo("#chip",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:"back.out(2)"}},{LS[0]+0.5:.3f});')
    tl(f'tl.fromTo("#chip",{{scale:.4}},{{scale:1,duration:.4,ease:"back.out(2)"}},{LS[SOL]+0.15:.3f});')
    tl(f'tl.to("#chip",{{backgroundColor:"#856CF4",duration:.2}},{LS[SOL]+0.15:.3f});')
    # عدّاد المساحة: خانات تنور
    for k, o in enumerate(OV):
        w = o.get('w')
        if not w: continue
        idn = f'wg{k}'; at = LS[k] + 0.4; hide = (LS[k + 1] - 0.25) if k + 1 < NL else OUT - 0.2
        if w['t'] == 'tiles':
            tiles = ''.join(f'<div class="tl" id="{idn}_{j}"><em>{lab}</em></div>' for j, lab in enumerate(w['labels']))
            H_.append(f'<div class="wg tiles" id="{idn}"><div class="wh">{w["head"]}</div><div class="tw">{tiles}</div></div>')
            for j, wi in enumerate(w['on']):
                tl(f'tl.to("#{idn}_{j}",{{backgroundColor:"{w.get("col",P)}",color:"#fff",scale:1.06,duration:.25,ease:"back.out(2)"}},{sp[wi][1]:.3f});')
        elif w['t'] == 'meter':
            H_.append(f'<div class="wg meter" id="{idn}"><div class="wh">{w["head"]}</div><div class="mb"><i id="{idn}_f"></i></div><div class="mv"><b id="{idn}_v">{w["v0"]}</b>{w.get("unit","")}</div></div>')
            t_a = sp[w['w0']][1]; t_b = sp[w['w1']][2]
            tl(f'tl.fromTo("#{idn}_f",{{scaleX:{w["v0"]/100}}},{{scaleX:{w["v1"]/100},duration:{t_b-t_a:.2f},ease:"power2.out"}},{t_a:.3f});')
            tl(f'const V{k}={{v:{w["v0"]}}}; tl.to(V{k},{{v:{w["v1"]},duration:{t_b-t_a:.2f},ease:"power2.out",onUpdate:()=>{{document.getElementById("{idn}_v").textContent=Math.round(V{k}.v)}}}},{t_a:.3f});')
        elif w['t'] == 'stack':
            boxes = ''.join(f'<i class="sb" id="{idn}_{j}" style="bottom:{j*54}px;left:{[0,26,8,34][j%4]}px"></i>' for j in range(w['n']))
            H_.append(f'<div class="wg stack" id="{idn}"><div class="wh">{w["head"]}</div><div class="sk">{boxes}</div><div class="corner"></div></div>')
            for j in range(w['n']):
                tl(f'tl.fromTo("#{idn}_{j}",{{y:-260,opacity:0}},{{y:0,opacity:1,duration:.35,ease:"bounce.out"}},{sp[w["w0"]][1]+j*0.22:.3f});')
        elif w['t'] == 'badge':
            H_.append(f'<div class="wg badge" id="{idn}"><i>✓</i>{w["text"]}</div>')
            at = sp[w['at']][1] if 'at' in w else at
        tl(f'tl.fromTo("#{idn}",{{y:50,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"power3.out"}},{at:.3f});')
        tl(f'tl.to("#{idn}",{{y:30,opacity:0,duration:.25}},{hide:.3f});')
    H_.append('<img id="lgf" src="assets/img/logo.png" alt="">')

if MODE == 'route':
    # خريطة مسار + دائرة صورة + فاتورة
    H_.append('<div id="dots"></div>')
    H_.append('<svg id="rt" viewBox="0 0 1080 1920"><path id="rtp" d="M960,980 C960,520 120,520 120,980"/></svg>'
              '<div class="pin" id="pa" style="left:960px;top:980px"><i></i><span>الرياض</span></div>'
              '<div class="pin" id="pb" style="left:120px;top:980px"><i></i><span>الوجهة</span></div><div id="pl">✈</div>')
    H_.append('<div id="circ">' + ''.join(f'<div class="cc" id="cc{k}"><img src="assets/img/s{k+1}.jpg" alt=""></div>' for k in range(NL)) + '</div>')
    for k in range(NL):
        t0, t1 = scene_times(k)
        if k == 0:
            tl(f'tl.fromTo("#circ",{{scale:.3,opacity:0}},{{scale:1,opacity:1,duration:.6,ease:"back.out(1.6)"}},{max(OFF,LS[0]-0.1):.3f});')
            tl(f'tl.set("#cc0",{{clipPath:"circle(50% at 50% 50%)"}},0);')
        else:
            tl(f'tl.fromTo("#cc{k}",{{clipPath:"circle(0% at 50% 50%)"}},{{clipPath:"circle(50% at 50% 50%)",duration:.55,ease:"power3.inOut"}},{t0:.3f});')
        tl(f'tl.fromTo("#cc{k} img",{{scale:1.15,rotation:-3}},{{scale:1.0,rotation:0,duration:{t1-t0+0.6:.2f},ease:"none"}},{t0:.3f});')
    # المسار والطيارة على أول سطرين ثم آخر سطر
    L_ = 1240
    tl(f'tl.fromTo("#rtp",{{strokeDashoffset:{L_}}},{{strokeDashoffset:0,duration:{LS[2]-LS[0]-0.4:.2f},ease:"power1.inOut"}},{LS[0]+0.3:.3f});')
    tl(f'tl.fromTo(["#pa","#pb"],{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:.4,stagger:.3,ease:"back.out(2)"}},{LS[0]+0.2:.3f});')
    tl(f'const RP={{p:0}}; const RPATH=document.getElementById("rtp"); tl.to(RP,{{p:1,duration:{LS[2]-LS[0]-0.4:.2f},ease:"power1.inOut",onUpdate:()=>{{const q=RPATH.getPointAtLength(RP.p*RPATH.getTotalLength()),q2=RPATH.getPointAtLength(Math.min(1,RP.p+0.01)*RPATH.getTotalLength());const a=Math.atan2(q2.y-q.y,q2.x-q.x)*180/Math.PI;const e=document.getElementById("pl");e.style.left=(q.x-36)+"px";e.style.top=(q.y-36)+"px";e.style.transform="rotate("+(a+180)+"deg)";}}}},{LS[0]+0.3:.3f});')
    tl(f'tl.fromTo("#pl",{{opacity:0}},{{opacity:1,duration:.2}},{LS[0]+0.3:.3f});')
    tl(f'tl.to(["#rt","#pa","#pb","#pl"],{{opacity:0,duration:.3}},{LS[2]-0.3:.3f});')
    tl(f'tl.to(["#rt","#pa","#pb","#pl"],{{opacity:1,duration:.3}},{LS[NL-1]:.3f});')
    tl(f'tl.to(["#rt","#pa","#pb","#pl"],{{opacity:0,duration:.3}},{OUT-0.3:.3f});')
    # فاتورة الشحن: أسطر تنضاف + مبلغ يتغير
    rows = ''.join(f'<div class="rr" id="rr{j}"><span>{r["l"]}</span><b>{r["v"]}</b></div>' for j, r in enumerate(RECEIPT['rows']))
    H_.append(f'<div id="rc"><div class="rch"><span>فاتورة الشحن الدولي</span><em>#{RECEIPT["no"]}</em></div>{rows}<div class="rtot"><span>الإجمالي</span><b><i id="rv">{RECEIPT["v0"]}</i> ريال</b></div></div>')
    tl(f'tl.fromTo("#rc",{{y:160,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"power3.out"}},{LS[1]+0.2:.3f});')
    for j, r in enumerate(RECEIPT['rows']):
        tl(f'tl.fromTo("#rr{j}",{{opacity:0,x:40}},{{opacity:1,x:0,duration:.3,ease:"power3.out"}},{sp[r["at"]][1]:.3f});')
    for n, (wa, wb, va, vb) in enumerate(RECEIPT['moves']):
        ta_ = sp[wa][1]; tb_ = sp[wb][2]
        tl(f'const RV{n}={{v:{va}}}; tl.to(RV{n},{{v:{vb},duration:{tb_-ta_:.2f},ease:"power2.out",onUpdate:()=>{{document.getElementById("rv").textContent=Math.round(RV{n}.v)}}}},{ta_:.3f});')
    tl(f'tl.to("#rc",{{y:120,opacity:0,duration:.3,ease:"power2.in"}},{LS[NL-1]-0.3:.3f});')
    for k, o in enumerate(OV):
        if 'tip' in o:
            idn = f'tp{k}'; at = sp[o['tip']['at']][1]; hide = LS[k + 1] - 0.25 if k + 1 < NL else OUT - 0.2
            H_.append(f'<div class="tip" id="{idn}"><i>✓</i>{o["tip"]["text"]}</div>')
            tl(f'tl.fromTo("#{idn}",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:"back.out(2.2)"}},{at:.3f});')
            tl(f'tl.to("#{idn}",{{opacity:0,duration:.25}},{hide:.3f});')
    H_.append('<img id="lgf" src="assets/img/logo.png" alt="">')

if MODE in ('split', 'route'):
    tl(f'tl.to("#lgf",{{opacity:0,duration:.3}},{OUT-0.2:.3f});')

# ---------- الختامية الكحلية المعتمدة ----------
OH, NCSS, NJ, NEND = navy_outro(OUT)
J.extend(NJ)

# ---------- الغلاف أول 0.2 ث ----------
c1, c2 = COVER
cs = 170
while tw(c2, cs) * 1.03 + 120 > 950 and cs > 90: cs -= 4
CV = (f'<div id="cover"><div class="cv1">{c1}</div><div class="cv2"><span style="--cs:{cs}px">{c2}</span></div>'
      f'<div class="cvc"><img src="assets/img/c1.jpg" alt=""></div><img class="cvl" src="assets/img/logo.png" alt=""></div>')
tl('tl.set("#cover",{opacity:0},0.22);')

# ---------- الصوت ----------
AU = [f'<audio id="vo" class="clip" src="assets/audio/vo.mp3" data-start="{OFF}" data-duration="{VO_END-OFF+0.3:.2f}" data-track-index="10" data-volume="1"></audio>']
n = 0
for k in range(1, NL):
    AU.append(f'<audio id="fx{n}" class="clip" src="assets/audio/{"whoosh.wav" if k%2 else "whoosh2.wav"}" data-start="{max(LS[k]-0.3,OFF):.3f}" data-duration="0.6" data-track-index="{11+n%3}" data-volume="0.3"></audio>'); n += 1
for k in range(NL):
    AU.append(f'<audio id="fx{n}" class="clip" src="assets/audio/click.mp3" data-start="{sp[KEYS[k]][1]:.3f}" data-duration="0.4" data-track-index="{14+n%2}" data-volume="0.32"></audio>'); n += 1
AU.append(f'<audio id="fx{n}" class="clip" src="assets/audio/whoosh2.wav" data-start="{OUT:.3f}" data-duration="0.6" data-track-index="16" data-volume="0.45"></audio>')
AU.append(f'<audio id="fxkeys" class="clip" src="assets/audio/keys.wav" data-start="{OUT+0.05+1.55:.3f}" data-duration="1.15" data-track-index="17" data-volume="0.9"></audio>')

BASE = open('/home/claude/hf/alt_style.css').read()
BGC = {'chat': NAVY, 'myth': NAVY, 'split': LAVBG, 'route': LAVBG}[MODE]
TC = TS
CSS.insert(0, f'#root{{background:{BGC};}} .ttl{{top:{TC["top"]}px;text-align:{TC["align"]};color:{TC["color"]};}}')
html = f'''<!doctype html>
<html lang="ar">
<head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="assets/gsap.min.js"></script>
<style>{BASE}{"".join(CSS)}{NCSS}</style></head>
<body>
<div id="root" class="m-{MODE}" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{"".join(H_)}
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
           'lines': [[disp(sp[i][0]) for i in range(a, b + 1)] for a, b, _ in LINES],
           'keys': [utext([i, i + 1] if i in PAIR else [i]) for i in KEYS],
           'title_bottom': TITLE_BOTTOM}, open(f'{PROJ}/timing.json', 'w'), ensure_ascii=False, indent=1)
print('TOTAL', TOTAL, 'OUT', round(OUT, 2), 'LS', [round(x, 2) for x in LS])
print('keys', [utext([i, i + 1] if i in PAIR else [i]) for i in KEYS])
