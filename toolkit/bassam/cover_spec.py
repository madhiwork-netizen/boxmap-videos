# مواصفة الغلاف الموحّدة (BOXMAP) — كل الأغلفة لازم تتبعها
# السطر 1: top 365، حجم 180 (يصغر فقط إذا ما وسع 900px)
# الماركر: صندوق ثابت 860x200 بمنتصف الشاشة، top 575، مائل -2.5°، الخط داخله يصغر فقط (≥ 64px فراغ كل جهة)
# الصورة: 860x620 عند x110 y860، حواف 50، إطار أبيض 12 — الشعار 300px عند x390 y1535
from PIL import ImageFont
FNT = '/home/claude/hf/bm35m/assets/fonts/somar.otf'
MW, MH, PAD = 860, 200, 64
def _w(t, s): return ImageFont.truetype(FNT, int(s)).getlength(t, direction='rtl', features=['-kern'])
def cover_sizes(c1, c2):
    s1 = 180
    while _w(c1, s1) * 1.04 > 900 and s1 > 100: s1 -= 4
    s2 = 150
    while _w(c2, s2) * 1.04 > MW - 2 * PAD and s2 > 70: s2 -= 2
    return s1, s2
def cover_html(c1, c2, img='assets/img/c1.jpg', logo='assets/img/logo.png'):
    s1, s2 = cover_sizes(c1, c2)
    return (f'<div id="cover"><div class="cv1" style="--c1:{s1}px">{c1}</div><div class="cv2"><span style="--cs:{s2}px">{c2}</span></div>'
            f'<div class="cvc"><img src="{img}" alt=""></div><img class="cvl" src="{logo}" alt=""></div>')
CSS = """#cover{position:absolute;inset:0;z-index:90;background:radial-gradient(ellipse 75% 55% at 50% 48%,#FDFCFF 0%,#F4F0FF 55%,#E3DAFB 100%);text-align:center;}
#cover .cv1{position:absolute;left:0;right:0;top:365px;font-size:var(--c1,180px);line-height:1.1;color:#1C182B;white-space:nowrap;}
#cover .cv2{position:absolute;left:110px;top:575px;width:860px;height:200px;}
#cover .cv2 span{display:flex;align-items:center;justify-content:center;width:860px;height:200px;font-size:var(--cs,150px);white-space:nowrap;color:#fff;background:#856CF4;border-radius:44px;padding:0 0 .12em;box-shadow:0 26px 54px rgba(133,108,244,.42);transform:rotate(-2.5deg);}
#cover .cvc{position:absolute;left:110px;top:860px;width:860px;height:620px;border-radius:50px;overflow:hidden;border:12px solid #fff;box-shadow:0 50px 80px -30px rgba(40,20,110,.45);}
#cover .cvc img{width:100%;height:100%;object-fit:cover;display:block;}
#cover .cvl{position:absolute;left:390px;top:1535px;width:300px;}
"""
