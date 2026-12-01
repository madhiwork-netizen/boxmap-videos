import sys, os
sys.path.insert(0,'/home/claude/v13')
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
FB=lambda s: ImageFont.truetype('/home/claude/v13/somar-sans-semibold.otf',s)
P=(0x85,0x6C,0xF4); DEEP=(0x3B,0x24,0x8C); INK=(0x16,0x10,0x24)
def fit(t,mx,s):
    while FB(s).getlength(t,direction='rtl')>mx: s-=6
    return FB(s)
def deco(d,R,y,im=None):
    L=110; th=10
    g=Image.new('RGBA',(int(R-L),th))
    for x in range(g.width):
        a=int(255*(x/g.width)**1.6)
        for yy in range(th): g.putpixel((x,yy),P+(a,))
    m=Image.new('L',g.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,g.width-1,th-1),th//2,fill=255)
    lay=Image.new('RGBA',g.size); lay.paste(g,(0,0),m)
    im.paste(lay,(int(L),int(y-th/2)),lay)

def grid_cover(lines, top=False, bottom=False, bg=(0xFA,0xF8,0xFF), gl=(0xEC,0xE7,0xFB), ha=120):
    """lines: [(text, is_key)] — غلاف ورق شبكي + ماركر"""
    im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
    for x in range(0,W,60): d.line([(x,0),(x,H)],fill=gl,width=2)
    for y in range(0,H,60): d.line([(0,y),(W,y)],fill=gl,width=2)
    R=W-110; TOP,BOT=655,1265
    kmax=190 if len(lines)==3 else 250
    ks=min(fit(t,860,kmax).size for t,k in lines if k)
    ps=min(150 if len(lines)==3 else 190, int(ks*0.8))
    fs=[ks if k else ps for _,k in lines]
    hs=[f*1.15+30 for f in fs]
    sc=(BOT-TOP)/sum(hs); hs=[h*sc for h in hs]
    if bottom: deco(d,R,BOT+60,im)
    if top: deco(d,R,TOP-30,im)
    y=TOP
    for (t,k),h,fsz in zip(lines,hs,fs):
        cy=y+h/2
        if k:
            f=fit(t,860,fsz); tw=f.getlength(t,direction='rtl'); hh=f.size
            hl=Image.new('RGBA',(W,H)); hd=ImageDraw.Draw(hl)
            hd.polygon([(R-tw-30,cy-0.03*hh),(R+20,cy-0.13*hh),(R+28,cy+0.42*hh),(R-tw-24,cy+0.53*hh)],fill=P+(ha,))
            im.paste(hl,(0,0),hl); d=ImageDraw.Draw(im)
            d.text((R,cy),t,font=f,fill=DEEP,anchor='rm',direction='rtl')
        else:
            d.text((R,cy),t,font=fit(t,860,fsz),fill=INK,anchor='rm',direction='rtl')
        y+=h
    return im
if __name__=='__main__':
    C=[("الإيجار",0),("الضايع",1),("فوق كراتينك",0)]
    vs=[(True,False,"خط فوق"),(False,True,"خط تحت"),(True,True,"فوق وتحت")]
    pad=24; tw,th=360,640
    sh=Image.new('RGB',(pad+3*(tw+pad),90+th+pad),(246,243,252)); sd=ImageDraw.Draw(sh)
    for i,(t,b,lab) in enumerate(vs):
        im=grid_cover(C,t,b); x=pad+i*(tw+pad)
        sd.text((x+tw/2,50),lab,font=FB(34),fill=INK,anchor='mm',direction='rtl'); sh.paste(im.resize((tw,th)),(x,90))
        im.save(f'/home/claude/BOXMAP_m43_cover_deco{i+1}.jpg',quality=94)
    sh.save('/home/claude/BOXMAP_cover_deco_preview.jpg',quality=90); print('ok')
