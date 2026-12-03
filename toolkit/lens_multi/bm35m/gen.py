# -*- coding: utf-8 -*-
# بوكس ماب — سكريبت 35 بأسلوب «عدسة الكاميرا» (مستوحى من مقطع إحسان العبسي) — يولّد index.html
import json, re
VO = '/home/claude/v2m/35/transcript.json'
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
    sp.append([x, w['start'] + OFF, w['end'] + OFF])
STRIP = dict.fromkeys(map(ord, 'ًٌٍَُِّْ'), None)
def disp(x):
    x = x.translate(STRIP).replace('.', '').replace('،', '').replace(',', '')
    return re.sub('(?i)boxmap', 'بوكس ماب', x)

# (أول كلمة، آخر كلمة، بداية السطر الكبير، الكلمات المهمة، القسم)
LINES = [
    (0, 6, 5, [6], '01 · HOOK'),
    (7, 11, 9, [11], '02 · PROBLEM'),
    (12, 18, 14, [18], '02 · PROBLEM'),
    (19, 23, 22, [23], '02 · PROBLEM'),
    (24, 29, 26, [28, 29], '02 · PROBLEM'),
    (30, 40, 35, [33, 39, 40], '03 · SOLUTION'),
    (41, 47, 44, [44, 45], '03 · SOLUTION'),
]
# قاعدة: ممنوع خلفية بنفسجية على كلمتين ورا بعض
LINES = [(a, b, big, [i for i in keys if (i - 1) not in keys], sec) for a, b, big, keys, sec in LINES]
VO_END = sp[-1][2]; OUT = VO_END + 0.35; TOTAL = round(OUT + 3.6, 2)
LS = [sp[a][1] for a, *_ in LINES] + [OUT]

H = []   # html
J = []   # js
def tl(s): J.append(s)

# ---------- العناوين ----------
for k, (a, b, big, keys, sec) in enumerate(LINES):
    def wspan(i):
        t = disp(sp[i][0])
        if i in keys:
            return f'<span class="w kw" id="w{i}"><i class="kb"></i><b>{t}</b></span>'
        return f'<span class="w" id="w{i}">{t}</span>'
    small = ' '.join(wspan(i) for i in range(a, big))
    bigl = ' '.join(wspan(i) for i in range(big, b + 1))
    bl = len(' '.join(disp(sp[i][0]) for i in range(big, b + 1)))
    bs = 104 if bl <= 14 else (86 if bl <= 21 else 78)
    H.append(f'<div class="ttl" id="t{k}"><div class="sm">{small}</div><div class="bg" style="font-size:{bs}px">{bigl}</div></div>')
    t0, t1 = LS[k], LS[k + 1]
    tl(f'tl.set("#t{k}",{{opacity:1}},{t0-0.2:.3f});')
    for i in range(a, b + 1):
        s = sp[i][1] - 0.06
        tl(f'tl.fromTo("#w{i}",{{opacity:0,y:34,filter:"blur(10px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.3,ease:"power3.out"}},{s:.3f});')
        if i in keys:
            tl(f'tl.fromTo("#w{i} .kb",{{scaleX:0}},{{scaleX:1,duration:.32,ease:"expo.out"}},{s+0.04:.3f});')
            tl(f'tl.to("#w{i} b",{{color:"#fff",duration:.15}},{s+0.08:.3f});')
    tl(f'tl.to("#t{k}",{{opacity:0,y:-40,filter:"blur(8px)",duration:.28,ease:"power2.in"}},{t1-0.24:.3f});')

# ---------- الكروت الثلاثية الأبعاد ----------
for k in range(7):
    H.append(f'<div class="card" id="c{k}"><img src="assets/img/s{k+1}.jpg" alt=""><div class="gl"></div></div>')
    t0, t1 = LS[k], LS[k + 1]
    tl(f'tl.fromTo("#c{k}",{{x:760,rotationY:-48,rotationZ:4,scale:.78,opacity:0}},{{x:0,rotationY:-9,rotationZ:-1.5,scale:1,opacity:1,duration:.62,ease:"power3.out"}},{t0-0.32:.3f});')
    tl(f'tl.to("#c{k}",{{rotationY:7,rotationZ:1,y:-14,duration:{max(.4,t1-t0-0.4):.3f},ease:"sine.inOut"}},{t0+0.3:.3f});')
    if k < 6:
        tl(f'tl.to("#c{k}",{{x:-780,rotationY:50,scale:.74,opacity:0,duration:.55,ease:"power3.in"}},{t1-0.3:.3f});')
    else:
        tl(f'tl.to("#c{k}",{{scale:.6,opacity:0,y:120,duration:.45,ease:"power2.in"}},{OUT-0.1:.3f});')

# ---------- عناصر فوق الكروت ----------
# 1) علامة اقتباس كبيرة على الهوك
H.append('<div id="quote"><i></i>كلام المندوب</div>')
tl(f'tl.fromTo("#quote",{{scale:.3,rotation:-14,opacity:0}},{{scale:1,rotation:-5,opacity:1,duration:.45,ease:"back.out(2)"}},{LS[0]+0.35:.3f});')
tl(f'tl.to("#quote",{{opacity:0,scale:.6,duration:.25}},{LS[1]-0.3:.3f});')
# 2) سلسلة المشكلة (ستيبر) من مشهد 3 إلى 5
H.append('''<div id="steps"><svg viewBox="0 0 900 120"><line id="stl" x1="790" y1="60" x2="110" y2="60" /></svg>
<div class="st" id="st0" style="right:0"><em>01</em>ما يتحمّل</div>
<div class="st" id="st1" style="right:330px"><em>02</em>يتأجّل</div>
<div class="st" id="st2" style="right:640px"><em>03</em>يتأخّر</div></div>''')
tl(f'tl.set("#steps",{{opacity:1}},{LS[2]:.3f});')
tl(f'tl.fromTo("#stl",{{strokeDashoffset:680}},{{strokeDashoffset:0,duration:{LS[4]-LS[2]:.2f},ease:"none"}},{LS[2]+0.2:.3f});')
for j, t in enumerate([sp[12][1], sp[19][1] + 0.3, sp[23][1]]):
    tl(f'tl.fromTo("#st{j}",{{scale:.5,opacity:0,y:20}},{{scale:1,opacity:1,y:0,duration:.4,ease:"back.out(2.2)"}},{t:.3f});')
    tl(f'tl.to("#st{j}",{{backgroundColor:"#856CF4",color:"#fff",duration:.2}},{t+0.25:.3f});')
tl(f'tl.to("#steps",{{opacity:0,y:30,duration:.3}},{LS[5]-0.3:.3f});')
# 3) تقويم اليوم ← بكرة (مشهد 4)
H.append('<div id="cal"><div class="ch">موعد التوصيل</div><div class="cr"><span id="cal0">اليوم</span><span id="cal1">بكرة</span></div><div id="calx"></div></div>')
tl(f'tl.fromTo("#cal",{{x:-120,rotation:-12,opacity:0}},{{x:0,rotation:-6,opacity:1,duration:.45,ease:"back.out(1.8)"}},{LS[3]+0.2:.3f});')
tl(f'tl.fromTo("#calx",{{scaleX:0}},{{scaleX:1,duration:.25,ease:"power2.out"}},{sp[22][1]:.3f});')
tl(f'tl.to("#cal0",{{opacity:.35,duration:.2}},{sp[22][1]:.3f});')
tl(f'tl.fromTo("#cal1",{{y:40,opacity:0}},{{y:0,opacity:1,duration:.3,ease:"back.out(2)"}},{sp[23][1]:.3f});')
tl(f'tl.to("#cal",{{opacity:0,x:-80,duration:.3}},{LS[4]-0.25:.3f});')
# 4) إشعار العميل وتقييم نجمة (مشهد 5)
H.append('<div id="ntf"><div class="nh"><i></i>العميل · الحين</div><div class="nb">«طلبي للحين ما وصل؟»</div><div class="ns"><b>★</b><span>★★★★</span></div></div>')
tl(f'tl.fromTo("#ntf",{{y:-60,scale:.8,opacity:0}},{{y:0,scale:1,opacity:1,duration:.45,ease:"back.out(1.8)"}},{sp[25][1]:.3f});')
tl(f'tl.fromTo("#ntf .ns",{{opacity:0}},{{opacity:1,duration:.2}},{sp[28][1]:.3f});')
tl(f'tl.to("#ntf",{{opacity:0,y:-40,duration:.3}},{LS[5]-0.28:.3f});')
# 5) لوحة اختبار الرص + الشعار (مشهد 6)
H.append('<div id="lab"><div class="lh"><span>STACK TEST</span><em id="pass">PASS ✓</em></div><div class="lt">اختبار الرص</div><div class="lbar"><i id="fill"></i></div><div class="ln"><b id="kg">0</b> كيلو</div></div>')
H.append('<div id="bmchip"><img src="assets/img/logo.png" alt=""></div>')
tl(f'tl.fromTo("#bmchip",{{scale:.4,rotation:-14,opacity:0}},{{scale:1,rotation:-5,opacity:1,duration:.45,ease:"back.out(2)"}},{sp[33][1]:.3f});')
tl(f'tl.fromTo("#lab",{{x:140,rotation:10,opacity:0}},{{x:0,rotation:4,opacity:1,duration:.45,ease:"back.out(1.6)"}},{sp[35][1]:.3f});')
kg0 = sp[36][1]; kg1 = sp[40][2]
tl(f'tl.fromTo("#fill",{{scaleX:0}},{{scaleX:1,duration:{kg1-kg0:.2f},ease:"power2.out"}},{kg0:.3f});')
tl(f'const KG={{v:0}}; tl.to(KG,{{v:80,duration:{kg1-kg0:.2f},ease:"power2.out",onUpdate:()=>{{document.getElementById("kg").textContent=Math.round(KG.v)}}}},{kg0:.3f});')
tl(f'tl.fromTo("#pass",{{scale:.3,opacity:0}},{{scale:1,opacity:1,duration:.3,ease:"back.out(3)"}},{kg1:.3f});')
tl(f'tl.to(["#lab","#bmchip"],{{opacity:0,y:40,duration:.3}},{LS[6]-0.28:.3f});')
# 6) شارة أول رحلة (مشهد 7)
H.append('<div id="ok"><i>✓</i>طلع في أول رحلة</div>')
tl(f'tl.fromTo("#ok",{{scale:.4,opacity:0,y:30}},{{scale:1,opacity:1,y:0,duration:.45,ease:"back.out(2.2)"}},{sp[44][1]:.3f});')
tl(f'tl.to("#ok",{{opacity:0,duration:.3}},{OUT-0.1:.3f});')

# ---------- أجسام أمامية مغبّشة (عمق ميدان) ----------
H.append('''<div class="fg" id="fgA"><div class="box"><i class="tp"></i><i class="fl"></i></div></div>
<div class="fg" id="fgB"><div class="roll"></div></div>
<div class="fg" id="fgC"><div class="box pb"><i class="tp"></i><i class="fl"></i></div></div>''')
tl(f'tl.fromTo("#fgA",{{x:-60,y:-40,opacity:0}},{{x:0,y:0,opacity:1,duration:.8,ease:"power2.out"}},{OFF:.3f});')
tl(f'tl.to("#fgA",{{x:40,y:30,rotation:"+=6",duration:{LS[2]-OFF:.2f},ease:"none"}},{OFF+0.8:.3f});')
tl(f'tl.to("#fgA",{{x:-500,opacity:0,duration:.6,ease:"power2.in"}},{LS[1]+1.4:.3f});')
tl(f'tl.fromTo("#fgB",{{x:300,opacity:0}},{{x:0,opacity:1,duration:.8,ease:"power2.out"}},{LS[1]+1.6:.3f});')
tl(f'tl.to("#fgB",{{rotation:40,y:-60,duration:{LS[5]-LS[1]:.2f},ease:"none"}},{LS[1]+1.6:.3f});')
tl(f'tl.to("#fgB",{{x:400,opacity:0,duration:.6,ease:"power2.in"}},{LS[5]-0.4:.3f});')
tl(f'tl.fromTo("#fgC",{{x:-300,y:200,opacity:0}},{{x:0,y:0,opacity:1,duration:.8,ease:"power2.out"}},{LS[5]-0.2:.3f});')
tl(f'tl.to("#fgC",{{rotation:-8,y:-50,duration:{OUT-LS[5]:.2f},ease:"none"}},{LS[5]+0.6:.3f});')
tl(f'tl.to("#fgC",{{opacity:0,duration:.5}},{OUT:.3f});')

# ---------- خط بنفسجي يرسم نفسه بين الأقسام ----------
H.append('<svg id="arc" viewBox="0 0 1080 1920"><path id="arcp" d="M1180,330 C820,240 380,260 -100,520"/></svg>')
for t in (LS[1], LS[5]):
    tl(f'tl.fromTo("#arcp",{{strokeDashoffset:1500,opacity:1}},{{strokeDashoffset:0,duration:.7,ease:"power2.inOut"}},{t-0.45:.3f});')
    tl(f'tl.to("#arcp",{{opacity:0,duration:.3}},{t+0.35:.3f});')

# ---------- الختامية: دائرة ترسم + الشعار ----------
H.append('''<div id="outro"><svg viewBox="0 0 1080 1920"><circle id="oc" cx="540" cy="900" r="390"/><circle id="od" cx="540" cy="510" r="11"/></svg>
<img id="olog" src="assets/img/logo.png" alt=""><div id="otag" dir="ltr"><span class="oc">w</span><span class="oc">w</span><span class="oc">w</span><span class="oc">.</span><span class="oc">b</span><span class="oc">o</span><span class="oc">x</span><span class="oc">m</span><span class="oc">a</span><span class="oc">p</span><span class="oc">.</span><span class="oc">s</span><span class="oc">a</span></div><div id="ohash">#غلّفها_صح</div></div>''')
tl(f'tl.set("#outro",{{opacity:1}},{OUT:.3f});')
tl(f'tl.fromTo("#oc",{{strokeDashoffset:2451}},{{strokeDashoffset:0,duration:1.1,ease:"power2.inOut"}},{OUT:.3f});')
tl(f'tl.fromTo("#od",{{rotation:0,svgOrigin:"540 900",opacity:0}},{{rotation:-360,svgOrigin:"540 900",opacity:1,duration:1.1,ease:"power2.inOut"}},{OUT:.3f});')
tl(f'tl.fromTo("#olog",{{scale:.6,opacity:0,filter:"blur(12px)"}},{{scale:1,opacity:1,filter:"blur(0px)",duration:.6,ease:"power3.out"}},{OUT+0.45:.3f});')
tl(f'tl.fromTo("#otag",{{y:30,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"power3.out"}},{OUT+0.85:.3f});')
tl(f'tl.fromTo("#otag .oc",{{opacity:0,y:18,scale:.92,filter:"blur(8px)"}},{{opacity:1,y:0,scale:1,filter:"blur(0px)",duration:.5,ease:"power3.out",stagger:.04}},{OUT+0.85:.3f});')
tl(f'tl.fromTo("#ohash",{{scale:.5,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:"back.out(2)"}},{OUT+1.15:.3f});')

# ---------- HUD الكاميرا ----------
secs = []
for k, L in enumerate(LINES):
    if not secs or secs[-1][1] != L[4]: secs.append((LS[k], L[4]))
secs.append((OUT, '04 · BOXMAP'))
H.append('<div id="hud"><i class="cn tl"></i><i class="cn tr"></i><i class="cn bl"></i><i class="cn br"></i>'
         '<div id="sec">01 · HOOK</div><div id="rec"><i></i>REC</div><div id="bml">BOXMAP · S35</div><div id="tc">00:00:00 · 30 FPS</div></div>')
for t, s in secs:
    tl(f'tl.call(()=>{{document.getElementById("sec").textContent="{s}"}},null,{max(t-0.05,OFF):.3f});')
tl(f'const TC={{v:0}}; tl.to(TC,{{v:{TOTAL},duration:{TOTAL},ease:"none",onUpdate:()=>{{const f=Math.floor(TC.v*30),s=Math.floor(f/30),ff=f%30;document.getElementById("tc").textContent="00:"+String(s).padStart(2,"0")+":"+String(ff).padStart(2,"0")+" · 30 FPS"}}}},0);')
tl('tl.to("#rec i",{opacity:.15,duration:.5,repeat:%d,yoyo:true,ease:"steps(1)"},0);' % int(TOTAL * 2))
H.append('<img id="logo" src="assets/img/logo.png" alt="">')
tl(f'tl.to("#logo",{{opacity:0,duration:.3}},{OUT:.3f});')

# ---------- الغلاف (أول 0.2 ث) ----------
H.append('<div id="cover"><div class="cv1">المندوب</div><div class="cv2"><span>أجّل طلبك</span></div><div class="cvc"><img src="assets/img/s2.jpg" alt=""></div><img class="cvl" src="assets/img/logo.png" alt=""></div>')
tl('tl.set("#cover",{opacity:0},0.22);')

# ---------- الصوت ----------
AU = [f'<audio id="vo" class="clip" src="assets/audio/vo.mp3" data-start="{OFF}" data-duration="{VO_END-OFF+0.3:.2f}" data-track-index="10" data-volume="1"></audio>']
n = 0
for k in range(7):
    AU.append(f'<audio id="fx{n}" class="clip" src="assets/audio/{"whoosh.wav" if k%2 else "whoosh2.wav"}" data-start="{max(LS[k]-0.34,OFF):.3f}" data-duration="0.6" data-track-index="{11+n%3}" data-volume="0.32"></audio>'); n += 1
for i in [6, 11, 18, 23, 28, 33, 39, 44]:
    AU.append(f'<audio id="fx{n}" class="clip" src="assets/audio/click.mp3" data-start="{sp[i][1]:.3f}" data-duration="0.4" data-track-index="{14+n%2}" data-volume="0.35"></audio>'); n += 1
AU.append(f'<audio id="fx{n}" class="clip" src="assets/audio/whoosh2.wav" data-start="{OUT:.3f}" data-duration="0.6" data-track-index="16" data-volume="0.45"></audio>')

CSS = open('/home/claude/hf/bm35m/style.css').read()
html = f'''<!doctype html>
<html lang="ar">
<head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="assets/gsap.min.js"></script>
<style>{CSS}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
<div id="bgv"></div><div id="cross"></div>
<div id="stage">{''.join(H[7:14])}</div>
{''.join(H[:7])}
{''.join(H[14:])}
{''.join(AU)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(J)}
window.__timelines["main"] = tl;
</script>
</body></html>'''
open('/home/claude/hf/bm35m/index.html', 'w').write(html)
print('TOTAL', TOTAL, 'OUT', round(OUT, 2), 'lines', [round(x, 2) for x in LS])
