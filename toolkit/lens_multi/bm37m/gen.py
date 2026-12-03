# -*- coding: utf-8 -*-
# بوكس ماب — سكريبت 37 «هدية المبتعث» بأسلوب «عدسة الكاميرا» — يولّد index.html
NN = 37
LINES = [
    (0, 7, 5, [0, 6]),
    (8, 16, 12, [12, 16]),
    (17, 24, 21, [18, 22]),
    (25, 33, 30, [27, 30]),
    (34, 40, 36, [37]),
    (41, 50, 47, [43, 46, 49]),
    (51, 57, 54, [52, 55]),
]
SEC = ['01 · HOOK', '02 · PROBLEM', '02 · PROBLEM', '02 · PROBLEM', '03 · SOLUTION', '03 · SOLUTION', '03 · SOLUTION']
OVL = [
    dict(t='pill', text='هدية للمبتعث', line=0),
    dict(t='cal', head='الشحن الدولي ينحسب على', a='الوزن', b='الحجم', ws=None, wb=12, line=1),
    dict(t='steps', labels=['كرتون كبير', 'فاتورة', 'مبعثرة'], words=[18, 22, 30], **{'from': 2, 'to': 4}),
    dict(t='ntf', head='فاتورة الشحن · دولي', body='«الحجم رفع السعر»', at=21, line=2),
    dict(t='pill', text='رحلة طويلة', at=31, line=3),
    dict(t='cal', head='عشان تحمي أغراضك', a='كرتون أكبر', b='مقاس مضبوط', ws=37, wb=40, line=4),
    dict(t='lab', head='SIZE FIT', title='تكلفة الشحن', text='مقاس مضبوط', fill=(1, .4), **{'pass': 'FIT ✓'}, chip=46, at=47, w0=47, w1=50, line=5),
    dict(t='ok', text='هدية ثانية له', at=55, line=6),
]
COVER = ('الشحن', 'أغلى من الهدية', 1)
IMGPOS = {1: '50% 55%', 7: '50% 62%'}
# ===================== محرك «عدسة الكاميرا» (نفس شكل وتوقيت مقطع 35) =====================
# يحتاج المتغيرات من أعلى الملف: NN, LINES, SEC, OVL, COVER, IMGPOS
import json, re, subprocess, os
from PIL import ImageFont
PROJ = f'/home/claude/hf/bm{NN}m'
VO = f'/home/claude/v2m/{NN}/transcript.json'
MP3 = f'/home/claude/v2m/{NN}/vo.mp3'
OFF = 0.25            # الغلاف أول 0.2 ث ثم يبدأ الصوت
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

# ---------- تصحيح بداية كل سطر بحدود الصمت في vo.mp3 ----------
def silences(n, d):
    o = subprocess.run(['ffmpeg', '-hide_banner', '-i', MP3, '-af', f'silencedetect=n={n}dB:d={d}', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    st = [float(v) for v in re.findall(r'silence_start: ([\d.]+)', o)]
    en = [float(v) for v in re.findall(r'silence_end: ([\d.]+)', o)]
    return list(zip(st, en))
COARSE = silences(-38, 0.12)
FINE = [p for p in silences(-40, 0.05)]
CORR = {}
for k, (a, b, *_r) in enumerate(LINES):
    tA = sp[a][1]
    if k == 0:
        act = next((e for s, e in FINE if s < 0.02 and e < 0.4), 0.0)
    else:
        lo = sp[a - 1][1] + 0.1
        cands = [e for s, e in COARSE if lo < e <= tA + 0.2]
        act = max(cands) if cands else tA
    d0 = act - tA; ta = tA                      # إزاحة آخر مرساة ووقتها
    CORR[k] = (round(tA, 3), round(act, 3))
    prev = act
    for i in range(a, b + 1):
        t = RAW[i]
        if i == a:
            delta = d0
        else:
            c = [e for s, e in FINE if t - 0.25 <= e <= t + 0.08 and e > prev + 0.12 and (e - s) >= 0.05]
            if c: d0 = c[-1] - t; ta = t; delta = d0
            else: delta = d0 * max(0.0, 1 - (t - ta) / 0.8)   # الإزاحة تتلاشى مع الوقت لأن وسط السطر في الترانسكربت دقيق
        sp[i][1] = t + delta
        sp[i][2] = sp[i][2] + delta
        prev = sp[i][1]
for s in sp:
    s[1] += OFF; s[2] += OFF

STRIP = dict.fromkeys(map(ord, 'ًٌٍَُِّْ'), None)
def disp(x):
    x = x.translate(STRIP).replace('.', '').replace('،', '').replace('!', '').replace('»', '').replace('«', '')
    lx = x.lower()
    if lx == 'box': return 'بوكس'
    if lx == 'map': return 'ماب'
    x = re.sub('(?i)boxmap|بوكسماب|بكسماب', 'بوكس ماب', x)
    return x
# كلمتين box + map = وحدة واحدة للتمييز
PAIR = {i for i in range(len(sp) - 1) if sp[i][0].lower() == 'box' and sp[i + 1][0].lower().startswith('map')}

# قاعدة: ممنوع خلفية بنفسجية على كلمتين ورا بعض (الزوج box map يحسب كلمة وحدة)
L2 = []
for a, b, big, keys in LINES:
    ks = [p for p in sorted(PAIR) if a <= p <= b]          # اسم المتجر دايم مميّز
    occ = set(ks) | {p + 1 for p in ks}
    for i in sorted(keys):
        if i in occ or (i - 1) in occ or (i + 1) in occ: continue
        ks.append(i); occ.add(i)
    L2.append((a, b, big, sorted(ks)))
LINES = L2
VO_END = sp[-1][2]; OUT = VO_END + 0.35; TOTAL = round(OUT + 3.6, 2)
LS = [sp[a][1] for a, *_ in LINES] + [OUT]
SOL = next(k for k, s in enumerate(SEC) if 'SOLUTION' in s)
NL = len(LINES)

FNT = '/home/claude/hf/bm35m/assets/fonts/somar.otf'
def tw(t, size):
    return ImageFont.truetype(FNT, size).getlength(t, direction='rtl', features=['-kern'])

H = []; J = []
def tl(s): J.append(s)
TT = []; CARDS = []; OV = []

# ---------- العناوين ----------
for k, (a, b, big, keys) in enumerate(LINES):
    def wspan(i):
        t = disp(sp[i][0])
        if i in PAIR:
            t2 = disp(sp[i + 1][0])
            return f'<span class="w kw" id="w{i}"><i class="kb"></i><b>{t} <span class="wi" id="w{i+1}">{t2}</span></b></span>'
        if i in keys:
            return f'<span class="w kw" id="w{i}"><i class="kb"></i><b>{t}</b></span>'
        return f'<span class="w" id="w{i}">{t}</span>'
    def row(r0, r1):
        out = []; i = r0
        while i <= r1:
            out.append(wspan(i)); i += 2 if i in PAIR else 1
        return ' '.join(out)
    small = row(a, big - 1)
    bigl = row(big, b)
    btxt = ' '.join(disp(sp[i][0]) for i in range(big, b + 1))
    bl = len(btxt)
    bs = 104 if bl <= 14 else (86 if bl <= 21 else 78)
    nk = sum(1 for i in keys if big <= i <= b)
    while tw(btxt, bs) * 1.04 + nk * 0.5 * bs > 915 and bs > 70: bs -= 2
    TT.append(f'<div class="ttl" id="t{k}"><div class="sm">{small}</div><div class="bg" style="font-size:{bs}px">{bigl}</div></div>')
    t0, t1 = LS[k], LS[k + 1]
    tl(f'tl.set("#t{k}",{{opacity:1}},{t0-0.2:.3f});')
    for i in range(a, b + 1):
        s = sp[i][1] - 0.06
        if (i - 1) in PAIR:
            tl(f'tl.fromTo("#w{i}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.25,ease:"power3.out"}},{s:.3f});')
            tl(f'tl.to("#w{i-1} .kb",{{scaleX:1,duration:.28,ease:"expo.out"}},{s:.3f});')
            continue
        tl(f'tl.fromTo("#w{i}",{{opacity:0,y:34,filter:"blur(10px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.3,ease:"power3.out"}},{s:.3f});')
        if i in PAIR:
            tl(f'tl.fromTo("#w{i} .kb",{{scaleX:0}},{{scaleX:.56,duration:.32,ease:"expo.out"}},{s+0.04:.3f});')
            tl(f'tl.to("#w{i} b",{{color:"#fff",duration:.15}},{s+0.08:.3f});')
        elif i in keys:
            tl(f'tl.fromTo("#w{i} .kb",{{scaleX:0}},{{scaleX:1,duration:.32,ease:"expo.out"}},{s+0.04:.3f});')
            tl(f'tl.to("#w{i} b",{{color:"#fff",duration:.15}},{s+0.08:.3f});')
    tl(f'tl.to("#t{k}",{{opacity:0,y:-40,filter:"blur(8px)",duration:.28,ease:"power2.in"}},{t1-0.24:.3f});')

# ---------- الكروت الثلاثية الأبعاد ----------
for k in range(NL):
    op = IMGPOS.get(k + 1, '50% 50%')
    CARDS.append(f'<div class="card" id="c{k}"><img src="assets/img/s{k+1}.jpg" alt="" style="--op:{op}"><div class="gl"></div></div>')
    t0, t1 = LS[k], LS[k + 1]
    tl(f'tl.fromTo("#c{k}",{{x:760,rotationY:-48,rotationZ:4,scale:.78,opacity:0}},{{x:0,rotationY:-9,rotationZ:-1.5,scale:1,opacity:1,duration:.62,ease:"power3.out"}},{max(t0-0.32,OFF):.3f});')
    tl(f'tl.to("#c{k}",{{rotationY:7,rotationZ:1,y:-14,duration:{max(.4,t1-t0-0.4):.3f},ease:"sine.inOut"}},{t0+0.3:.3f});')
    if k < NL - 1:
        tl(f'tl.to("#c{k}",{{x:-780,rotationY:50,scale:.74,opacity:0,duration:.55,ease:"power3.in"}},{t1-0.3:.3f});')
    else:
        tl(f'tl.to("#c{k}",{{scale:.6,opacity:0,y:120,duration:.45,ease:"power2.in"}},{OUT-0.1:.3f});')

# ---------- عناصر فوق الكروت (حسب محتوى السكريبت) ----------
def W(i): return sp[i][1]
def hide_at(o):
    u = o.get('until', o['line'] + 1)
    return (OUT - 0.1) if u >= NL else LS[u] - 0.3
for n, o in enumerate(OVL):
    t = o['t']; hid = hide_at(o) if 'line' in o else None
    at = W(o['at']) if 'at' in o else (LS[o['line']] + 0.35 if 'line' in o else None)
    if t == 'pill':
        pos = o.get('pos', 'right:86px;top:640px')
        OV.append(f'<div class="pill" id="o{n}" style="{pos}"><i></i>{o["text"]}</div>')
        tl(f'tl.fromTo("#o{n}",{{scale:.3,rotation:-14,opacity:0}},{{scale:1,rotation:-5,opacity:1,duration:.45,ease:"back.out(2)"}},{at:.3f});')
        tl(f'tl.to("#o{n}",{{opacity:0,scale:.6,duration:.25}},{hid:.3f});')
    elif t == 'steps':
        L = o['labels']
        OV.append('<div id="steps"><svg viewBox="0 0 900 120"><line id="stl" x1="790" y1="60" x2="110" y2="60" /></svg>'
                  + ''.join(f'<div class="st" id="st{j}" style="right:{[0,330,640][j]}px"><em>0{j+1}</em>{L[j]}</div>' for j in range(3)) + '</div>')
        f0, f1 = o['from'], o['to']
        tl(f'tl.set("#steps",{{opacity:1}},{LS[f0]:.3f});')
        tl(f'tl.fromTo("#stl",{{strokeDashoffset:680}},{{strokeDashoffset:0,duration:{max(.6,W(o["words"][2])-LS[f0]):.2f},ease:"none"}},{LS[f0]+0.2:.3f});')
        for j, wi in enumerate(o['words']):
            tt = W(wi)
            tl(f'tl.fromTo("#st{j}",{{scale:.5,opacity:0,y:20}},{{scale:1,opacity:1,y:0,duration:.4,ease:"back.out(2.2)"}},{tt:.3f});')
            tl(f'tl.to("#st{j}",{{backgroundColor:"#856CF4",color:"#fff",duration:.2}},{tt+0.25:.3f});')
        tl(f'tl.to("#steps",{{opacity:0,y:30,duration:.3}},{LS[f1]-0.3:.3f});')
    elif t == 'cal':
        xw = int(tw(o['a'], 52) + 16)
        OV.append(f'<div class="cal" id="o{n}"><div class="ch">{o["head"]}</div><div class="cr"><span class="c0w"><span class="c0">{o["a"]}</span><i class="cx" style="--xw:{xw}px"></i></span><span class="c1">{o["b"]}</span></div></div>')
        tl(f'tl.fromTo("#o{n}",{{x:-120,rotation:-12,opacity:0}},{{x:0,rotation:-6,opacity:1,duration:.45,ease:"back.out(1.8)"}},{at:.3f});')
        if o.get('ws') is not None:
            tl(f'tl.fromTo("#o{n} .cx",{{scaleX:0}},{{scaleX:1,duration:.25,ease:"power2.out"}},{W(o["ws"]):.3f});')
            tl(f'tl.to("#o{n} .c0",{{opacity:.35,duration:.2}},{W(o["ws"]):.3f});')
        tl(f'tl.fromTo("#o{n} .c1",{{y:40,opacity:0}},{{y:0,opacity:1,duration:.3,ease:"back.out(2)"}},{W(o["wb"]):.3f});')
        tl(f'tl.to("#o{n}",{{opacity:0,x:-80,duration:.3}},{hid+0.05:.3f});')
    elif t == 'ntf':
        st = ''
        if o.get('stars') is not None:
            s = o['stars']; st = f'<div class="ns"><b>{"★"*s}</b><span>{"★"*(5-s)}</span></div>'
        OV.append(f'<div class="ntf" id="o{n}"><div class="nh"><i></i>{o["head"]}</div><div class="nb">{o["body"]}</div>{st}</div>')
        tl(f'tl.fromTo("#o{n}",{{y:-60,scale:.8,opacity:0}},{{y:0,scale:1,opacity:1,duration:.45,ease:"back.out(1.8)"}},{at:.3f});')
        if st:
            tl(f'tl.fromTo("#o{n} .ns",{{opacity:0}},{{opacity:1,duration:.2}},{W(o["ws"]):.3f});')
        tl(f'tl.to("#o{n}",{{opacity:0,y:-40,duration:.3}},{hid+0.02:.3f});')
    elif t == 'lab':
        cnt = o.get('count')
        ln = f'<b id="kg">{cnt[0]}</b> {o["unit"]}' if cnt else o['text']
        OV.append(f'<div id="lab"><div class="lh"><span>{o["head"]}</span><em id="pass">{o["pass"]}</em></div><div class="lt">{o["title"]}</div><div class="lbar"><i id="fill"></i></div><div class="ln">{ln}</div></div>')
        OV.append('<div id="bmchip"><img src="assets/img/logo.png" alt=""></div>')
        tl(f'tl.fromTo("#bmchip",{{scale:.4,rotation:-14,opacity:0}},{{scale:1,rotation:-5,opacity:1,duration:.45,ease:"back.out(2)"}},{W(o["chip"]):.3f});')
        tl(f'tl.fromTo("#lab",{{x:140,rotation:10,opacity:0}},{{x:0,rotation:4,opacity:1,duration:.45,ease:"back.out(1.6)"}},{at:.3f});')
        k0 = W(o['w0']); k1 = sp[o['w1']][2]
        f0, f1 = o.get('fill', (0, 1))
        tl(f'tl.fromTo("#fill",{{scaleX:{f0}}},{{scaleX:{f1},duration:{k1-k0:.2f},ease:"power2.out"}},{k0:.3f});')
        if cnt:
            tl(f'const KG={{v:{cnt[0]}}}; tl.to(KG,{{v:{cnt[1]},duration:{k1-k0:.2f},ease:"power2.out",onUpdate:()=>{{document.getElementById("kg").textContent=Math.round(KG.v)}}}},{k0:.3f});')
        tl(f'tl.fromTo("#pass",{{scale:.3,opacity:0}},{{scale:1,opacity:1,duration:.3,ease:"back.out(3)"}},{k1:.3f});')
        tl(f'tl.to(["#lab","#bmchip"],{{opacity:0,y:40,duration:.3}},{hid+0.02:.3f});')
    elif t == 'ok':
        OV.append(f'<div id="ok"><i>✓</i>{o["text"]}</div>')
        tl(f'tl.fromTo("#ok",{{scale:.4,opacity:0,y:30}},{{scale:1,opacity:1,y:0,duration:.45,ease:"back.out(2.2)"}},{at:.3f});')
        tl(f'tl.to("#ok",{{opacity:0,duration:.3}},{hid:.3f});')

# ---------- أجسام أمامية مغبّشة (عمق ميدان) ----------
FG = '''<div class="fg" id="fgA"><div class="box"><i class="tp"></i><i class="fl"></i></div></div>
<div class="fg" id="fgB"><div class="roll"></div></div>
<div class="fg" id="fgC"><div class="box pb"><i class="tp"></i><i class="fl"></i></div></div>'''
tl(f'tl.fromTo("#fgA",{{x:-60,y:-40,opacity:0}},{{x:0,y:0,opacity:1,duration:.8,ease:"power2.out"}},{OFF:.3f});')
tl(f'tl.to("#fgA",{{x:40,y:30,rotation:"+=6",duration:{LS[2]-OFF:.2f},ease:"none"}},{OFF+0.8:.3f});')
tl(f'tl.to("#fgA",{{x:-500,opacity:0,duration:.6,ease:"power2.in"}},{LS[1]+1.4:.3f});')
tl(f'tl.fromTo("#fgB",{{x:300,opacity:0}},{{x:0,opacity:1,duration:.8,ease:"power2.out"}},{LS[1]+1.6:.3f});')
tl(f'tl.to("#fgB",{{rotation:40,y:-60,duration:{LS[SOL]-LS[1]:.2f},ease:"none"}},{LS[1]+1.6:.3f});')
tl(f'tl.to("#fgB",{{x:400,opacity:0,duration:.6,ease:"power2.in"}},{LS[SOL]-0.4:.3f});')
tl(f'tl.fromTo("#fgC",{{x:-300,y:200,opacity:0}},{{x:0,y:0,opacity:1,duration:.8,ease:"power2.out"}},{LS[SOL]-0.2:.3f});')
tl(f'tl.to("#fgC",{{rotation:-8,y:-50,duration:{OUT-LS[SOL]:.2f},ease:"none"}},{LS[SOL]+0.6:.3f});')
tl(f'tl.to("#fgC",{{opacity:0,duration:.5}},{OUT:.3f});')

# ---------- خط بنفسجي يرسم نفسه بين الأقسام ----------
ARC = '<svg id="arc" viewBox="0 0 1080 1920"><path id="arcp" d="M1180,330 C820,240 380,260 -100,520"/></svg>'
for t in (LS[1], LS[SOL]):
    tl(f'tl.fromTo("#arcp",{{strokeDashoffset:1500,opacity:1}},{{strokeDashoffset:0,duration:.7,ease:"power2.inOut"}},{t-0.45:.3f});')
    tl(f'tl.to("#arcp",{{opacity:0,duration:.3}},{t+0.35:.3f});')

# ---------- الختامية: دائرة ترسم + الشعار ----------
OUTRO = '''<div id="outro"><svg viewBox="0 0 1080 1920"><circle id="oc" cx="540" cy="900" r="390"/><circle id="od" cx="540" cy="510" r="11"/></svg>
<img id="olog" src="assets/img/logo.png" alt=""><div id="otag" dir="ltr"><span class="oc">w</span><span class="oc">w</span><span class="oc">w</span><span class="oc">.</span><span class="oc">b</span><span class="oc">o</span><span class="oc">x</span><span class="oc">m</span><span class="oc">a</span><span class="oc">p</span><span class="oc">.</span><span class="oc">s</span><span class="oc">a</span></div><div id="ohash">#غلّفها_صح</div></div>'''
tl(f'tl.set("#outro",{{opacity:1}},{OUT:.3f});')
tl(f'tl.fromTo("#oc",{{strokeDashoffset:2451}},{{strokeDashoffset:0,duration:1.1,ease:"power2.inOut"}},{OUT:.3f});')
tl(f'tl.fromTo("#od",{{rotation:0,svgOrigin:"540 900",opacity:0}},{{rotation:-360,svgOrigin:"540 900",opacity:1,duration:1.1,ease:"power2.inOut"}},{OUT:.3f});')
tl(f'tl.fromTo("#olog",{{scale:.6,opacity:0,filter:"blur(12px)"}},{{scale:1,opacity:1,filter:"blur(0px)",duration:.6,ease:"power3.out"}},{OUT+0.45:.3f});')
tl(f'tl.fromTo("#otag",{{y:30,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"power3.out"}},{OUT+0.85:.3f});')
tl(f'tl.fromTo("#otag .oc",{{opacity:0,y:18,scale:.92,filter:"blur(8px)"}},{{opacity:1,y:0,scale:1,filter:"blur(0px)",duration:.5,ease:"power3.out",stagger:.04}},{OUT+0.85:.3f});')
tl(f'tl.fromTo("#ohash",{{scale:.5,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:"back.out(2)"}},{OUT+1.15:.3f});')

# ---------- HUD الكاميرا ----------
secs = []
for k in range(NL):
    if not secs or secs[-1][1] != SEC[k]: secs.append((LS[k], SEC[k]))
secs.append((OUT, '04 · BOXMAP'))
HUD = ('<div id="hud"><i class="cn tl"></i><i class="cn tr"></i><i class="cn bl"></i><i class="cn br"></i>'
       f'<div id="sec">{SEC[0]}</div><div id="rec"><i></i>REC</div><div id="bml">BOXMAP · S{NN}</div><div id="tc">00:00:00 · 30 FPS</div></div>')
for t, s in secs:
    tl(f'tl.call(()=>{{document.getElementById("sec").textContent="{s}"}},null,{max(t-0.05,OFF):.3f});')
tl(f'const TC={{v:0}}; tl.to(TC,{{v:{TOTAL},duration:{TOTAL},ease:"none",onUpdate:()=>{{const f=Math.floor(TC.v*30),s=Math.floor(f/30),ff=f%30;document.getElementById("tc").textContent="00:"+String(s).padStart(2,"0")+":"+String(ff).padStart(2,"0")+" · 30 FPS"}}}},0);')
tl('tl.to("#rec i",{opacity:.15,duration:.5,repeat:%d,yoyo:true,ease:"steps(1)"},0);' % int(TOTAL * 2))
LOGO = '<img id="logo" src="assets/img/logo.png" alt="">'
tl(f'tl.to("#logo",{{opacity:0,duration:.3}},{OUT:.3f});')

# ---------- الغلاف (أول 0.2 ث) ----------
c1, c2, ci = COVER
cs = 170
while tw(c2, cs) * 1.03 + 120 > 950 and cs > 90: cs -= 4
CV = (f'<div id="cover"><div class="cv1">{c1}</div><div class="cv2"><span style="--cs:{cs}px">{c2}</span></div>'
      f'<div class="cvc"><img src="assets/img/s{ci}.jpg" alt="" style="object-position:{IMGPOS.get(ci, "50% 50%")}"></div><img class="cvl" src="assets/img/logo.png" alt=""></div>')
tl('tl.set("#cover",{opacity:0},0.22);')

# ---------- الصوت ----------
AU = [f'<audio id="vo" class="clip" src="assets/audio/vo.mp3" data-start="{OFF}" data-duration="{VO_END-OFF+0.3:.2f}" data-track-index="10" data-volume="1"></audio>']
n = 0
for k in range(NL):
    AU.append(f'<audio id="fx{n}" class="clip" src="assets/audio/{"whoosh.wav" if k%2 else "whoosh2.wav"}" data-start="{max(LS[k]-0.34,OFF):.3f}" data-duration="0.6" data-track-index="{11+n%3}" data-volume="0.32"></audio>'); n += 1
for a, b, big, keys in LINES:
    if keys:
        AU.append(f'<audio id="fx{n}" class="clip" src="assets/audio/click.mp3" data-start="{sp[keys[0]][1]:.3f}" data-duration="0.4" data-track-index="{14+n%2}" data-volume="0.35"></audio>'); n += 1
AU.append(f'<audio id="fx{n}" class="clip" src="assets/audio/whoosh2.wav" data-start="{OUT:.3f}" data-duration="0.6" data-track-index="16" data-volume="0.45"></audio>')

CSS = open(f'{PROJ}/style.css').read()
html = f'''<!doctype html>
<html lang="ar">
<head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="assets/gsap.min.js"></script>
<style>{CSS}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
<div id="bgv"></div><div id="cross"></div>
<div id="stage">{''.join(CARDS)}</div>
{''.join(TT)}
{''.join(OV)}
{FG}
{ARC}
{OUTRO}
{HUD}
{LOGO}
{CV}
{''.join(AU)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(J)}
window.__timelines["main"] = tl;
</script>
</body></html>'''
open(f'{PROJ}/index.html', 'w').write(html)
# بيانات للمراجعة
json.dump({'TOTAL': TOTAL, 'OUT': OUT, 'LS': LS, 'corr': CORR,
           'lines': [[disp(sp[i][0]) for i in range(a, b + 1)] for a, b, *_ in LINES],
           'keys': [[disp(sp[i][0]) + (' ' + disp(sp[i + 1][0]) if i in PAIR else '') for i in ks] for a, b, big, ks in LINES],
           'keyidx': [ks for a, b, big, ks in LINES],
           'words': [[disp(s[0]), round(s[1], 3)] for s in sp]},
          open(f'{PROJ}/timing.json', 'w'), ensure_ascii=False, indent=1)
print('TOTAL', TOTAL, 'OUT', round(OUT, 2), 'lines', [round(x, 2) for x in LS])
print('corr (transcript→silence)', CORR)
