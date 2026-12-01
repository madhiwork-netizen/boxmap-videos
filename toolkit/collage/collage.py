# -*- coding: utf-8 -*-
# كولاج B-roll لبوكس ماب — سكريبت v2-3 (صوت طيحة في المستودع)
# قصاصات صور حقيقية (Pexels/Unsplash) بحواف ممزقة على ورق شبكي + ماركر + كلمة كلمة + الختامية المعتمدة
import sys, os, math, json, random, re, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
FB = lambda s: ImageFont.truetype(os.path.join(HERE, 'somar-sans-semibold.otf'), max(1, int(s)))
P = (0x85, 0x6C, 0xF4); DEEP = (0x2A, 0x1B, 0x5E); INK = (0x16, 0x10, 0x24); WHT = (255, 255, 255)
PAPER = (0xFA, 0xF8, 0xFF); GRID = (0xEC, 0xE7, 0xFB); RED = (0xE5, 0x5B, 0x6E); GREEN = (0x3F, 0xB5, 0x7E); YEL = (0xF2, 0xC1, 0x4E)
CREAM = (0xF6, 0xEF, 0xDF); BAND = (0x1F, 0x15, 0x46); LAVL = (0xC9, 0xBC, 0xFF)
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def eio(x): x = clamp(x); return x * x * (3 - 2 * x)
def eback(x):
    x = clamp(x); c = 1.70158; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def lerp(a, b, k): return a + (b - a) * k

# ---------- الكلمات والتوقيت ----------
T = json.load(open(os.path.join(HERE, 'transcript.json')))
WORDS = []; skip = False
for w in T['words']:
    x = w['text']
    if x.startswith('['): skip = True
    if skip:
        if x.endswith(']'): skip = False
        continue
    if w.get('type', 'word') == 'word': WORDS.append({'text': x, 's': w['start'], 'e': w['end']})
LINES = [len(re.sub(r'\[[^\]]*\]', '', l).split()) for l in T['text'].split('\n')]
LINES = [n for n in LINES if n]
SC = []; i_ = 0
for n_ in LINES: SC.append(WORDS[i_]['s']); i_ += n_
NS = len(SC)
STRIP = dict.fromkeys(map(ord, 'ًٌٍَُِّْ'), None)
DISPLAY = [w['text'].translate(STRIP).replace('،', '').replace('.', '').replace('بكس', 'بوكس') for w in WORDS]
KEYS = {'طيحة', 'المكان', 'يستسلم', 'يميل', 'يطيح', 'تالفة', 'بوكس', 'الرص', 'والتكديس', 'واقف'}
VO_END = WORDS[-1]['e']; OUTRO = 3.4; TOTAL = VO_END + 0.4 + OUTRO
def wtime(disp, nth=0): return [WORDS[i]['s'] for i, x in enumerate(DISPLAY) if x.strip('!؟') == disp][nth]

# ---------- الخلفية الشبكية ----------
BG = Image.new('RGB', (W, H), PAPER); _d = ImageDraw.Draw(BG)
for x in range(0, W, 60): _d.line([(x, 0), (x, H)], fill=GRID, width=2)
for y in range(0, H, 60): _d.line([(0, y), (W, y)], fill=GRID, width=2)
BG = BG.convert('RGBA')
GRAIN = Image.effect_noise((W, H), 40).convert('L').point(lambda v: int(max(0, v - 128) * 0.12))
GRAIN = Image.merge('RGBA', (Image.new('L', (W, H), 60),) * 3 + (GRAIN,))
LOGO = Image.open(os.path.join(HERE, 'logo_h.png')).convert('RGBA'); LOGO = LOGO.resize((190, int(190 * LOGO.height / LOGO.width)), Image.LANCZOS)

# ---------- القصاصة الممزقة ----------
_cache = {}
def cutout(name, w, h, crop=None, seed=1, gray=False):
    key = (name, w, h, crop, seed, gray)
    if key in _cache: return _cache[key]
    im = Image.open(os.path.join(HERE, 'dl', name)).convert('RGB')
    if crop: iw, ih = im.size; im = im.crop((int(crop[0] * iw), int(crop[1] * ih), int(crop[2] * iw), int(crop[3] * ih)))
    iw, ih = im.size; s = max(w / iw, h / ih); im = im.resize((int(iw * s) + 1, int(ih * s) + 1), Image.LANCZOS)
    im = im.crop(((im.width - w) // 2, (im.height - h) // 2, (im.width - w) // 2 + w, (im.height - h) // 2 + h))
    if gray: im = im.convert('L').convert('RGB')
    B = 16; pad = 40; rr = random.Random(seed)
    cw, ch = w + 2 * B, h + 2 * B
    def torn(x0, y0, x1, y1, amp):
        pts = []
        for x in range(x0, x1, 12): pts.append((x, y0 + rr.uniform(-amp, amp)))
        for y in range(y0, y1, 12): pts.append((x1 + rr.uniform(-amp, amp), y))
        for x in range(x1, x0, -12): pts.append((x, y1 + rr.uniform(-amp, amp)))
        for y in range(y1, y0, -12): pts.append((x0 + rr.uniform(-amp, amp), y))
        return pts
    card = Image.new('RGBA', (cw + 2 * pad, ch + 2 * pad))
    outer = torn(pad, pad, pad + cw, pad + ch, 5)
    sh = Image.new('RGBA', card.size); ImageDraw.Draw(sh).polygon([(x + 8, y + 14) for x, y in outer], fill=(20, 10, 50, 85))
    card.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    ImageDraw.Draw(card).polygon(outer, fill=(255, 255, 255, 255))
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).polygon([(x - pad - B, y - pad - B) for x, y in torn(pad + B, pad + B, pad + B + w, pad + B + h, 3)], fill=255)
    card.paste(im, (pad + B, pad + B), m)
    _cache[key] = card
    return card

def tape(d, cx, cy, ang, L=130):
    ca, sa = math.cos(ang), math.sin(ang); hw = 22
    pts = [(cx - L / 2 * ca - hw * sa, cy - L / 2 * sa + hw * ca), (cx + L / 2 * ca - hw * sa, cy + L / 2 * sa + hw * ca),
           (cx + L / 2 * ca + hw * sa, cy + L / 2 * sa - hw * ca), (cx - L / 2 * ca + hw * sa, cy - L / 2 * sa - hw * ca)]
    d.polygon(pts, fill=(0xE9, 0xE2, 0xFF, 170))

def place(fr, card, cx, cy, rot, sc, alpha=1.0):
    if sc <= 0.02 or alpha <= 0: return
    im = card.rotate(rot, expand=True, resample=Image.BICUBIC)
    if abs(sc - 1) > 0.005: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BICUBIC)
    if alpha < 1: im.putalpha(im.getchannel('A').point(lambda v: int(v * alpha)))
    fr.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

# ---------- عناصر كل مشهد ----------
# (ملف، عرض، ارتفاع، قص، مركز x، مركز y، دوران، تأخير دخول، اتجاه دخول)
SCENES = [
    [('p16955622.jpg', 760, 430, None, 470, 560, -3, 0.0, 'r'), ('p36504458.jpg', 560, 620, (0, .25, 1, .95), 640, 980, 4, 0.35, 'l')],
    [('p29653988.jpg', 600, 700, (0, 0, 1, 1), 420, 760, -4, 0.0, 'l'), ('p15086618.jpg', 380, 560, None, 790, 1010, 5, 0.3, 'r')],
    [('p7363092.jpg', 820, 620, (.25, .15, .95, .95), 540, 820, -2, 0.0, 'u')],
    [('p15086618.jpg', 470, 780, None, 460, 840, 0, 0.0, 'l'), ('p6170157.jpg', 300, 380, None, 830, 640, 6, 0.4, 'r')],
    [('u1766040923580-16ad32fae8b4.jpg', 860, 640, None, 540, 820, 3, 0.0, 'u')],
    [('p7363100.jpg', 560, 640, (.2, .25, .9, 1), 380, 760, -5, 0.0, 'l'), ('p6169052.jpg', 470, 520, (.25, 0, .95, 1), 760, 1060, 4, 0.35, 'r')],
    [('p38195854.jpg', 640, 800, None, 470, 820, -3, 0.0, 'l')],
    [('p4483610.jpg', 820, 560, None, 540, 700, 2, 0.0, 'u'), ('p16955622.jpg', 420, 300, None, 760, 1060, -6, 0.4, 'r')],
]
CARDS = [[cutout(f, w, h, crop, seed=si * 10 + j) for j, (f, w, h, crop, *_r) in enumerate(sc)] for si, sc in enumerate(SCENES)]

def scene_alpha(k, t):
    """دخول وخروج المشهد"""
    t0 = SC[k] - 0.15; t1 = SC[k + 1] - 0.15 if k + 1 < NS else VO_END + 0.35
    return t0, t1

def draw_scene(fr, k, t):
    t0, t1 = scene_alpha(k, t)
    if t < t0 - 0.05 or t > t1 + 0.4: return None
    out = clamp((t - t1) / 0.35)
    pos = []
    for j, (f, w, h, crop, cx, cy, rot, dl, dirn) in enumerate(SCENES[k]):
        ki = clamp((t - t0 - dl) / 0.45)
        if ki <= 0: continue
        e = eback(ki); off = (1 - eo(ki))
        dx, dy = {'l': (-700, 0), 'r': (700, 0), 'u': (0, -900)}[dirn]
        x = cx + dx * off; y = cy + dy * off; r = rot + (1 - e) * (-12 if dirn == 'l' else 12)
        # حركة خاصة: مشهد 3 العمود يميل
        if k == 3 and j == 0: r = rot - 14 * eio((t - SC[3] - 0.3) / 2.0)
        fl = 6 * math.sin((t - t0) * 1.6 + j)
        sc = (0.86 + 0.14 * e) * (1 + 0.025 * clamp((t - t0) / 4))
        if out > 0: x -= 900 * eo(out) * (1 if j % 2 else -1) * 0.8; y -= 250 * eo(out); r += 18 * out
        place(fr, CARDS[k][j], x, y + fl, r, sc)
        pos.append((x, y + fl, r, sc, ki))
    return pos

# ---------- تعليقات الماركر ----------
def scribble_circle(d, cx, cy, rx, ry, k, col=RED, w=9):
    if k <= 0: return
    pts = []; n = int(60 * clamp(k)) + 2
    for i in range(n):
        a = -math.pi / 2 + i / 60 * math.pi * 2.15; jit = 1 + 0.04 * math.sin(i * 1.7)
        pts.append((cx + rx * jit * math.cos(a), cy + ry * jit * math.sin(a)))
    d.line(pts, fill=col, width=w, joint='curve')

def marker_arrow(d, x0, y0, x1, y1, k, col=P, w=12):
    if k <= 0: return
    xe, ye = lerp(x0, x1, eo(k)), lerp(y0, y1, eo(k))
    mx, my = (x0 + xe) / 2 + (ye - y0) * 0.12, (y0 + ye) / 2 - (xe - x0) * 0.12
    pts = [(lerp(lerp(x0, mx, s), lerp(mx, xe, s), s), lerp(lerp(y0, my, s), lerp(my, ye, s), s)) for s in [i / 20 for i in range(21)]]
    d.line(pts, fill=col, width=w, joint='curve')
    if k > 0.9:
        a = math.atan2(ye - pts[-3][1], xe - pts[-3][0]); L = 40
        d.line([(xe, ye), (xe - L * math.cos(a - 0.5), ye - L * math.sin(a - 0.5))], fill=col, width=w)
        d.line([(xe, ye), (xe - L * math.cos(a + 0.5), ye - L * math.sin(a + 0.5))], fill=col, width=w)

def sticker(fr, cx, cy, text, k, col=P, size=58, rot=-4, txt=WHT):
    if k <= 0: return
    f = FB(size); tw = f.getlength(text, direction='rtl')
    im = Image.new('RGBA', (int(tw + 110), int(size * 2.1))); d = ImageDraw.Draw(im)
    d.rounded_rectangle((14, 14, im.width - 14, im.height - 14), 26, fill=col, outline=WHT, width=6)
    d.text((im.width / 2, im.height / 2), text, font=f, fill=txt, anchor='mm', direction='rtl')
    place(fr, im, cx, cy, rot, 0.6 + 0.4 * eback(k), min(1, k * 2))

def warn_sticker(d, cx, cy, s, k):
    if k <= 0: return
    s *= eback(k); r = 80 * s
    d.polygon([(cx, cy - r), (cx + r, cy + r * 0.75), (cx - r, cy + r * 0.75)], fill=YEL, outline=WHT)
    d.rectangle((cx - 7 * s, cy - r * 0.45, cx + 7 * s, cy + r * 0.25), fill=INK); d.ellipse((cx - 8 * s, cy + r * 0.38, cx + 8 * s, cy + r * 0.54), fill=INK)

def check_mark(d, cx, cy, r, k, col=GREEN):
    if k <= 0: return
    p = [(cx - r, cy), (cx - r * 0.3, cy + r * 0.7), (cx + r, cy - r * 0.7)]
    if k < 0.5: d.line([p[0], (lerp(p[0][0], p[1][0], k * 2), lerp(p[0][1], p[1][1], k * 2))], fill=col, width=18)
    else: d.line([p[0], p[1], (lerp(p[1][0], p[2][0], k * 2 - 1), lerp(p[1][1], p[2][1], k * 2 - 1))], fill=col, width=18, joint='curve')

def annotate(fr, k, t):
    d = ImageDraw.Draw(fr, 'RGBA'); lt = t - SC[k]
    if k == 0:
        scribble_circle(d, 640, 1000, 330, 360, clamp((lt - 0.9) / 0.7))
        if lt > 1.5: d.text((900, 680), '!!', font=FB(120), fill=RED, anchor='mm')
    elif k == 1:
        marker_arrow(d, 960, 1240, 960, 760, clamp((lt - 0.8) / 0.6), P)
        sticker(fr, 330, 380, 'ارصّ لفوق', clamp((lt - 0.5) / 0.35), P, 50, -5)
    elif k == 2:
        scribble_circle(d, 560, 900, 300, 200, clamp((lt - 0.4) / 0.7))
        for j in range(3): marker_arrow(d, 330 + j * 210, 420, 330 + j * 210, 540, clamp((lt - 0.2 - j * 0.12) / 0.4), RED, 10)
    elif k == 3:
        a = clamp((lt - 0.4) / 1.0)
        if a > 0:
            for yy in range(480, 1240, 40): d.line([(240, yy), (240, yy + 20)], fill=P, width=6)
            ang = math.radians(-14 * eio((lt - 0.3) / 2.0)); L = 720
            d.line([(240 + 0, 1240), (240 + L * math.sin(-ang), 1240 - L * math.cos(ang))], fill=RED, width=8)
        warn_sticker(d, 860, 1010, 0.9, clamp((lt - 0.9) / 0.3))
    elif k == 4:
        if lt > 0.3:
            ph = ((lt - 0.3) * 2.2) % 1
            for j in range(10):
                a = j * 0.63; r0 = 430 + 40 * ph; r1 = r0 + 70
                d.line([(540 + r0 * math.cos(a), 820 + r0 * 0.8 * math.sin(a)), (540 + r1 * math.cos(a), 820 + r1 * 0.8 * math.sin(a))], fill=RED, width=9)
        sticker(fr, 540, 380, 'طاح كل شي!', clamp((lt - 0.4) / 0.3), RED, 56, 3)
    elif k == 5:
        warn_sticker(d, 860, 560, 1.1, clamp((lt - 0.6) / 0.3))
        sticker(fr, 330, 1260, 'بضاعة تالفة', clamp((lt - 0.3) / 0.3), RED, 46, -4)
    elif k == 6:
        kb = clamp((t - wtime('الرص') + 0.1) / 0.4)
        sticker(fr, 790, 520, 'تتحمّل الرص', kb, P, 52, 5)
        sticker(fr, 800, 650, 'والتكديس', clamp((t - wtime('والتكديس') + 0.1) / 0.4), P, 52, -3)
        kl = clamp((lt - 0.2) / 0.4)
        if kl > 0:
            card = Image.new('RGBA', (360, 170)); cd = ImageDraw.Draw(card)
            cd.rounded_rectangle((10, 10, 350, 160), 28, fill=WHT, outline=P, width=6)
            card.alpha_composite(LOGO.resize((290, int(290 * LOGO.height / LOGO.width))), (35, 85 - int(290 * LOGO.height / LOGO.width) // 2))
            place(fr, card, 790, 1040, -4, 0.6 + 0.4 * eback(kl))
    elif k == 7:
        kk = clamp((lt - 0.3) / 0.6)
        if kk > 0:
            for j in range(4):
                x = 260 + j * 190; d.line([(x, 980), (x, 980 - 520 * eo(kk))], fill=GREEN, width=8)
        check_mark(d, 860, 1080, 70, clamp((lt - 0.9) / 0.5))

# ---------- الختامية المعتمدة ----------
SITE = 'www.boxmap.sa'; TYPE_T0 = 1.55; TYPE_DT = 0.075
def site_type(lay, t, y):
    T_ = t - (VO_END + 0.4) - TYPE_T0
    if T_ < 0: return
    n = min(len(SITE), int(T_ / TYPE_DT) + 1); fw = FB(54); full = fw.getlength(SITE)
    d = ImageDraw.Draw(lay); x0 = W / 2 - full / 2; sub = SITE[:n]
    d.text((x0, y), sub, font=fw, fill=WHT, anchor='lm')
    cx = x0 + fw.getlength(sub) + 6; endT = len(SITE) * TYPE_DT
    if T_ < endT + 0.1 or int((T_ - endT) / 0.4) % 2 == 0: d.rectangle((cx, y - 32, cx + 5, y + 32), fill=P)
    ku = clamp((T_ - endT) / 0.35)
    if ku > 0: d.line([(x0, y + 48), (x0 + full * eo(ku), y + 48)], fill=P, width=6)

def _paste_scaled(lay, im, cx, cy, sc, al=1.0):
    if sc <= 0.02: return
    im2 = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BICUBIC)
    if al < 1: im2.putalpha(im2.getchannel('A').point(lambda v: int(v * al)))
    lay.alpha_composite(im2, (int(cx - im2.width / 2), int(cy - im2.height / 2)))

def outro(lay, t):
    T0 = VO_END + 0.4; d = ImageDraw.Draw(lay)
    fl = 5 * math.sin((t - T0) * 3.2) * clamp((t - T0 - 1.3) / 0.4)
    HY = 860 + fl; f0 = 120; F0 = FB(f0); a, b = 'غلّفها', 'صح'
    wh = F0.getlength('#'); wa = F0.getlength(a, direction='rtl'); wb = F0.getlength(b, direction='rtl'); us = 58
    tot = wh + 10 + wa + us + wb; xr = W / 2 + tot / 2; xl = xr - tot; hh = f0 * 1.15; LAV = (0xE4, 0xDC, 0xFF)
    km = clamp((t - T0 - 0.85) / 0.45)
    if km > 0:
        R = xr + 26; L = xl - 26; mw = (R - L) * eo(km); oy = HY - 200
        ml = Image.new('RGBA', (W, 400)); md = ImageDraw.Draw(ml); cy = HY - oy
        md.polygon([(R - mw, cy - 0.03 * hh), (R, cy - 0.13 * hh), (R + 8, cy + 0.42 * hh), (R - mw + 6, cy + 0.53 * hh)], fill=P + (200,))
        lay.alpha_composite(ml, (0, int(oy)))
    k1 = clamp((t - T0) / 0.38)
    if k1 > 0:
        hl = Image.new('RGBA', (220, 220)); ImageDraw.Draw(hl).text((110, 110), '#', font=F0, fill=LAV, anchor='mm')
        _paste_scaled(lay, hl.rotate(-120 * (1 - eo(k1)), Image.BICUBIC), xr - wh / 2, HY, 0.3 + 0.7 * eback(k1), min(1, k1 * 2))
    x = xr - wh - 10; k2 = clamp((t - T0 - 0.22) / 0.45)
    if k2 > 0:
        tl = Image.new('RGBA', (int(wa + 40), 240)); ImageDraw.Draw(tl).text((tl.width - 20, 120), a, font=F0, fill=WHT, anchor='rm', direction='rtl')
        m = Image.new('L', tl.size, 0); rv = tl.width * eo(k2); ImageDraw.Draw(m).rectangle((tl.width - rv, 0, tl.width, tl.height), fill=255)
        tl.putalpha(Image.composite(tl.getchannel('A'), m, m)); lay.alpha_composite(tl, (int(x + 20 - tl.width), int(HY - 120 + 26 * (1 - eo(k2)))))
    x -= wa; k3 = clamp((t - T0 - 0.55) / 0.18)
    if k3 > 0: d.rounded_rectangle((x - 8 - (us - 16) * eo(k3), HY + 50, x - 8, HY + 63), 6, fill=LAV)
    x -= us; k5 = clamp((t - T0 - 0.66) / 0.3)
    if k5 > 0: sc = 0.55 + 0.45 * eback(k5); d.text((x - wb / 2, HY), b, font=FB(f0 * sc), fill=(255, 255, 255, int(255 * min(1, k5 * 2))), anchor='mm', direction='rtl')
    site_type(lay, t, 1060)

# ---------- الإطار ----------
def frame(t):
    fr = BG.copy()
    for k in range(NS): draw_scene(fr, k, t)
    for k in range(NS):
        if SC[k] - 0.1 <= t < (SC[k + 1] - 0.15 if k + 1 < NS else VO_END + 0.35): annotate(fr, k, t)
    lay = Image.new('RGBA', (W, H)); dd = ImageDraw.Draw(lay)
    # الهوك
    if t < SC[1] - 0.1:
        a = 1 - clamp((t - SC[1] + 0.4) / 0.3); k = eback(clamp(t / 0.45))
        tl = Image.new('RGBA', (W, 300)); td = ImageDraw.Draw(tl)
        td.text((W / 2, 70), 'صوت طيحة في المستودع', font=FB(78), fill=INK, anchor='mm', direction='rtl')
        f2 = FB(96); tw = f2.getlength('وراها خسارة!', direction='rtl')
        td.rounded_rectangle((W / 2 - tw / 2 - 40, 130, W / 2 + tw / 2 + 40, 240), 30, fill=P)
        td.text((W / 2, 184), 'وراها خسارة!', font=f2, fill=WHT, anchor='mm', direction='rtl')
        _paste_scaled(lay, tl, W / 2, 1540, 0.85 + 0.15 * k, a)
    # الكلمة الحالية
    idx = None
    for i, w in enumerate(WORDS):
        if t >= w['s'] - 0.03: idx = i
    if idx is not None and t < VO_END + 0.35 and t >= SC[1] - 0.1:
        txt = DISPLAY[idx]; key = txt.strip('!؟') in KEYS
        ks = eback(clamp((t - WORDS[idx]['s'] + 0.03) / 0.16)); s = 0.82 + 0.18 * ks
        f = FB(132 * s); tw = f.getlength(txt, direction='rtl'); cy = 1500
        if key:
            dd.rounded_rectangle((W / 2 - tw / 2 - 44 * s, cy - 92 * s, W / 2 + tw / 2 + 44 * s, cy + 84 * s), int(36 * s), fill=P)
            dd.text((W / 2, cy), txt, font=f, fill=WHT, anchor='mm', direction='rtl')
        else:
            dd.text((W / 2, cy), txt, font=f, fill=DEEP, anchor='mm', direction='rtl')
    fr.alpha_composite(lay)
    fr.alpha_composite(LOGO, (W - 90 - LOGO.width, 150))
    # الختامية: لوح بنفسجي غامق يمسح الشاشة ثم #غلّفها_صح
    if t > VO_END + 0.3:
        kw = eio((t - VO_END - 0.3) / 0.4)
        pan = Image.new('RGBA', (W, H)); pd = ImageDraw.Draw(pan)
        pd.rectangle((0, H * (1 - kw), W, H), fill=BAND + (255,))
        fr.alpha_composite(pan)
        if kw >= 1:
            ol = Image.new('RGBA', (W, H)); outro(ol, t); fr.alpha_composite(ol)
    fr.alpha_composite(GRAIN)
    return fr.convert('RGB')

def render(out, f0=0, f1=None):
    n = int(TOTAL * FPS); f1 = n if f1 is None else min(f1, n)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for i in range(f0, f1): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()

def mixaudio():
    import numpy as np
    sr = 44100
    def load(f):
        r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '1', '-ar', str(sr), '-'], capture_output=True)
        return np.frombuffer(r.stdout, np.float32).copy()
    vo = load('vo.mp3'); wh = load('whoosh.wav'); ck = load('click.mp3')
    out = np.zeros(int((TOTAL + 0.1) * sr), np.float32)
    def add(x, t, g=1.0):
        i = int(t * sr); n = min(len(x), len(out) - i)
        if n > 0: out[i:i + n] += x[:n] * g
    add(vo, 0)
    for k in range(NS):
        for j, el in enumerate(SCENES[k]):
            add(wh, SC[k] - 0.15 + el[7] - 0.05, 0.55)          # سحبة القصاصة
            add(ck, SC[k] - 0.15 + el[7] + 0.35, 0.45)          # نقرة لما تثبت
    add(wh, VO_END + 0.3, 0.7)                                   # مسحة اللوح الختامي
    T0 = VO_END + 0.4; rng = np.random.default_rng(7)
    def key():
        n = int(0.05 * sr); tt = np.arange(n) / sr
        nz = np.diff(rng.standard_normal(n), prepend=0)
        return ((nz * np.exp(-tt * 180) * 0.35 + np.sin(2 * np.pi * rng.uniform(140, 190) * tt) * np.exp(-tt * 90) * 0.35) * rng.uniform(0.7, 1.0)).astype(np.float32)
    for i in range(len(SITE)): add(key(), T0 + TYPE_T0 + i * TYPE_DT + rng.uniform(-0.008, 0.008))
    out = out[:int(TOTAL * sr)]; out /= max(1.0, np.abs(out).max() / 0.98)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-', 'mix.wav'], input=out.tobytes())

if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'still':
        os.makedirs('/tmp/claude-0/st', exist_ok=True)
        for t in a[2].split(','): frame(float(t)).save(f'/tmp/claude-0/st/col_{t}.png')
    elif a[1] == 'info': print(round(TOTAL, 2), int(TOTAL * FPS), [round(s, 2) for s in SC])
    elif a[1] == 'mix': mixaudio()
    else: render(a[1], int(a[2]), int(a[3]) if len(a) > 3 else None)
