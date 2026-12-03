# الختامية الكحلية — منقولة من محرك UI (/home/claude/collage/collage.py: outro + site_type + eng.py frame)
from PIL import ImageFont
def navy_outro(OUT, font='/home/claude/hf/bm35m/assets/fonts/somar.otf'):
    P = '#856CF4'; BAND = '#1F1546'; LAV = '#E4DCFF'; SITE = 'www.boxmap.sa'; TYPE_T0, TYPE_DT = 1.55, 0.075
    T0 = OUT + 0.05                                   # = VO_END+0.4 كما في UI
    f0 = 120; F = ImageFont.truetype(font, f0); fw = ImageFont.truetype(font, 54)
    wh = F.getlength('#'); wa = F.getlength('غلّفها', direction='rtl'); wb = F.getlength('صح', direction='rtl'); us = 58
    tot = wh + 10 + wa + us + wb; hh = f0 * 1.15
    full = fw.getlength(SITE); x0 = 540 - full / 2; Y = 1060
    H = f'''<div id="nav"></div>
<div id="nvt"><div id="nvm"><svg viewBox="0 0 {tot+60:.0f} 100" preserveAspectRatio="none"><polygon points="0,15 {tot+52:.0f},0 {tot+60:.0f},83 6,100" fill="{P}" fill-opacity=".78"/></svg></div>
<span id="nh">#</span><span id="na">غلّفها</span><span id="nu"><i></i></span><span id="nb">صح</span></div>
<div id="nsite">{''.join(f'<span class="sc">{c}</span>' for c in SITE)}</div><i id="ncar"></i><i id="nund"></i>'''
    CSS = f'''#nav{{position:absolute;left:0;right:0;bottom:0;height:1920px;background:{BAND};transform:scaleY(0);transform-origin:50% 100%;z-index:50;}}
#nvt{{opacity:0;position:absolute;left:0;right:0;top:{860-hh/2:.0f}px;height:{hh:.0f}px;display:flex;justify-content:center;align-items:center;direction:rtl;z-index:51;font-family:'Somar';font-size:{f0}px;line-height:{hh:.0f}px;color:#fff;white-space:nowrap;}}
#nvt>span{{position:relative;display:inline-block;z-index:2;}}
#nvm{{position:absolute;z-index:1;top:{-0.13*hh+hh/2:.0f}px;height:{0.66*hh:.0f}px;width:{tot+60:.0f}px;left:50%;margin-left:{-(tot+60)/2-4:.0f}px;clip-path:inset(0 0 0 100%);}}
#nvm svg{{width:100%;height:100%;display:block;}}
#nh{{color:{LAV};margin-left:10px;opacity:0;}} #na{{clip-path:inset(-90px 0 -60px 100%);}}
#nu{{width:{us}px;height:{hh:.0f}px;}} #nu i{{position:absolute;right:8px;width:{us-16}px;top:{hh/2+50:.0f}px;height:13px;border-radius:6px;background:{LAV};transform:scaleX(0);transform-origin:100% 50%;}}
#nb{{opacity:0;}}
#nsite{{position:absolute;left:{x0:.0f}px;top:{Y-40}px;height:80px;line-height:80px;direction:ltr;font-family:'Somar';font-size:54px;color:#fff;white-space:nowrap;z-index:51;}}
#nsite .sc{{opacity:0;}}
#ncar{{position:absolute;top:{Y-32}px;width:5px;height:64px;background:{P};opacity:0;z-index:52;left:{x0+6:.0f}px;}}
#nund{{position:absolute;left:{x0:.0f}px;top:{Y+45}px;width:{full:.0f}px;height:6px;background:{P};transform:scaleX(0);transform-origin:0 50%;z-index:51;}}'''
    J = [f'tl.to("#nav",{{scaleY:1,duration:.4,ease:"power1.inOut"}},{OUT-0.05:.3f});',
         f'tl.fromTo("#nh",{{rotation:120,scale:.3,opacity:0}},{{rotation:0,scale:1,opacity:1,duration:.38,ease:"back.out(1.7)"}},{T0:.3f});',
         f'tl.fromTo("#na",{{clipPath:"inset(-90px 0 -60px 100%)",y:26}},{{clipPath:"inset(-90px 0 -60px 0%)",y:0,duration:.45,ease:"power3.out"}},{T0+0.22:.3f});',
         f'tl.to("#nu i",{{scaleX:1,duration:.18,ease:"power3.out"}},{T0+0.55:.3f});',
         f'tl.fromTo("#nb",{{scale:.55,opacity:0}},{{scale:1,opacity:1,duration:.3,ease:"back.out(1.7)"}},{T0+0.66:.3f});',
         f'tl.to("#nvm",{{clipPath:"inset(0 0 0 0%)",duration:.45,ease:"power3.out"}},{T0+0.85:.3f});',
         f'tl.to("#nvt",{{y:5,duration:.49,repeat:3,yoyo:true,ease:"sine.inOut"}},{T0+1.3:.3f});']
    J.append(f'tl.fromTo("#nvt",{{opacity:0}},{{opacity:1,duration:.01}},{OUT+0.35:.3f});')   # النص يطلع بعد ما تغطي اللوحة الشاشة
    ts = T0 + TYPE_T0
    for i, c in enumerate(SITE):
        t = ts + i * TYPE_DT
        cx = x0 + fw.getlength(SITE[:i + 1]) + 6
        J.append(f'tl.set("#nsite .sc:nth-child({i+1})",{{opacity:1}},{t:.3f}); tl.set("#ncar",{{opacity:1,left:{cx:.1f}}},{t:.3f});')
    end = ts + len(SITE) * TYPE_DT
    k = 0; t = end + 0.1
    while t < end + 1.6:
        J.append(f'tl.set("#ncar",{{opacity:{0 if k % 2 == 0 else 1}}},{t:.3f});'); t += 0.4; k += 1
    J.append(f'tl.to("#nund",{{scaleX:1,duration:.35,ease:"power3.out"}},{end:.3f});')
    return H, CSS, J, end
