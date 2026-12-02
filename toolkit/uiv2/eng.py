# -*- coding: utf-8 -*-
# محرك مقاطع بوكس ماب بأسلوب كروت الواجهات (UI) — يقرأ specs/<ID>.py
# usage: eng.py ID out.mp4 F0 [F1] | still ID t1,t2 | info ID | mix ID
import sys, os, math, json, re, subprocess, importlib.util
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__)); CO = '/home/claude/collage'
spec = importlib.util.spec_from_file_location('col', f'{CO}/collage.py'); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
FB = lambda s: ImageFont.truetype(f'{CO}/somar-sans-semibold.otf', max(1, int(s)))
FR = lambda s: ImageFont.truetype(f'{CO}/alfont_com_Somar-Regular.otf', max(1, int(s)))
P = (0x85, 0x6C, 0xF4); PL = (0xEE, 0xEA, 0xFF); INK = (0x1C, 0x18, 0x2B); GR = (0x9A, 0x96, 0xA8); LG = (0xE9, 0xE6, 0xEF)
RED = (0xE5, 0x5B, 0x6E); REDL = (0xFD, 0xEC, 0xEE); GREEN = (0x2F, 0xB3, 0x7A); GREENL = (0xE4, 0xF6, 0xEC); WHT = (255, 255, 255); BGc = (0xF5, 0xF3, 0xF8)
KRAFT = (0xD9, 0xB0, 0x7C); KRAFT_D = (0xB8, 0x8A, 0x52); KRAFT_L = (0xF3, 0xDF, 0xBE)
clamp, eo, eio, eback, lerp = C.clamp, C.eo, C.eio, C.eback, C.lerp
TONE = {'n': (P, PL), 'bad': (RED, REDL), 'good': (GREEN, GREENL), 'g': (GR, (0xF4, 0xF2, 0xF8))}

ID = sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] in ('still', 'info', 'mix') else sys.argv[1]
if ID.startswith('v'):
    n2 = ID[1:]; SRC = f'/home/claude/v2m/{n2}'; COVER = f'BOXMAP_v2_s{n2}_cover.jpg'; NAME = f'BOXMAP_v2_s{n2}_ui'
else:
    SRC = f'/home/claude/m4357/{ID}'; COVER = f'BOXMAP_m{ID}_cover.jpg'; NAME = f'BOXMAP_m{ID}_ui'
OUTD = f'{HERE}/out/{ID}'; os.makedirs(OUTD, exist_ok=True)

# ---------- التوقيت ----------
T = json.load(open(f'{SRC}/transcript.json'))
WORDS = []; skip = False
for w in T['words']:
    x = w['text']
    if x.startswith('['): skip = True
    if skip:
        if x.endswith(']'): skip = False
        continue
    if w.get('type', 'word') == 'word': WORDS.append({'text': x, 's': w['start'], 'e': w['end']})
LINES = [n for n in (len(re.sub(r'\[[^\]]*\]', '', l).split()) for l in T['text'].split('\n')) if n]
SC = []; i_ = 0
for n_ in LINES: SC.append(WORDS[i_]['s']); i_ += n_
NS = len(SC)
STRIP = dict.fromkeys(map(ord, 'ًٌٍَُِّْ'), None)
CLEAN = [w['text'].translate(STRIP).replace('بكس', 'بوكس').replace('،', '').replace('.', '').replace('!', '').replace('؟', '') for w in WORDS]
DISP = [w['text'].translate(STRIP).replace('بكس', 'بوكس').replace('،', '').replace('.', '').replace(':', '') for w in WORDS]
# «بُكْسماب» تنقرأ كلمة وحدة في الصوت، وتطلع كلمتين على الشاشة
# «box map» بالإنجليزي في الصوت (قرار 2 ديسمبر 7:41 م) تطلع «بوكس ماب» على الشاشة
for _i, _c in enumerate(CLEAN):
    _l = _c.lower()
    if _l.startswith('boxmap'):
        CLEAN[_i] = 'بوكسماب'; DISP[_i] = re.sub('(?i)boxmap', 'بوكس ماب', DISP[_i]); continue
    if _l.startswith('box'):
        CLEAN[_i] = 'بوكس'; DISP[_i] = re.sub('(?i)box', 'بوكس', DISP[_i]); continue
    if _l.startswith('map') and _i and CLEAN[_i - 1] == 'بوكس':
        CLEAN[_i] = 'ماب'; DISP[_i] = re.sub('(?i)map', 'ماب', DISP[_i]); continue
    if _c.startswith('بوكسماب') or _c.startswith('بكسماب'):
        CLEAN[_i] = 'بوكسماب'; DISP[_i] = DISP[_i].replace('بوكسماب', 'بوكس ماب').replace('بكسماب', 'بوكس ماب')
VO_END = WORDS[-1]['e']; TOTAL = VO_END + 0.4 + 3.4
C.VO_END = VO_END; C.TOTAL = TOTAL
def wt(w):
    nth = 0
    if '#' in w: w, nth = w.split('#'); nth = int(nth)
    hits = [WORDS[i]['s'] for i, x in enumerate(CLEAN) if x == w]
    if not hits: raise KeyError(f'word not found: {w}')
    return hits[nth]
def TT(x, k):
    """زمن مطلق: كلمة (نص) أو إزاحة من بداية المشهد (رقم)"""
    return wt(x) if isinstance(x, str) else SC[k] + x

# ---------- spec ----------
KEYS = set(); REPL = {}; MERGE = []; DOCK = []; CURSOR = []
def S(*a, **kw): return (a, kw)
LIB = {}
def template(fn): LIB[fn.__name__] = fn; return fn

# ---------- أيقونات ----------
def ic_bolt(d, cx, cy, s, col): d.polygon([(cx + 8 * s, cy - 34 * s), (cx - 18 * s, cy + 4 * s), (cx - 1 * s, cy + 4 * s), (cx - 8 * s, cy + 34 * s), (cx + 18 * s, cy - 6 * s), (cx + 1 * s, cy - 6 * s)], fill=col)
def ic_snow(d, cx, cy, s, col):
    for a in range(3):
        an = math.radians(a * 60 + 90); dx, dy = 32 * s * math.cos(an), 32 * s * math.sin(an)
        d.line((cx - dx, cy - dy, cx + dx, cy + dy), fill=col, width=max(1, int(7 * s)))
    d.ellipse((cx - 9 * s, cy - 9 * s, cx + 9 * s, cy + 9 * s), fill=col)
def ic_spark(d, cx, cy, s, col):
    for (x, y, r) in ((cx - 6 * s, cy + 4 * s, 26 * s), (cx + 22 * s, cy - 20 * s, 12 * s)):
        d.polygon([(x, y - r), (x + r * .28, y - r * .28), (x + r, y), (x + r * .28, y + r * .28), (x, y + r), (x - r * .28, y + r * .28), (x - r, y), (x - r * .28, y - r * .28)], fill=col)
def ic_wrench(d, cx, cy, s, col):
    d.line((cx - 22 * s, cy + 22 * s, cx + 12 * s, cy - 12 * s), fill=col, width=max(1, int(12 * s)))
    d.ellipse((cx + 2 * s, cy - 36 * s, cx + 36 * s, cy - 2 * s), fill=col); d.ellipse((cx + 14 * s, cy - 30 * s, cx + 30 * s, cy - 14 * s), fill=WHT)
def ic_person(d, cx, cy, s, col):
    d.ellipse((cx - 14 * s, cy - 32 * s, cx + 14 * s, cy - 4 * s), fill=col); d.pieslice((cx - 28 * s, cy, cx + 28 * s, cy + 52 * s), 180, 360, fill=col)
def ic_box(d, cx, cy, s, col):
    d.rounded_rectangle((cx - 28 * s, cy - 16 * s, cx + 28 * s, cy + 26 * s), max(1, int(5 * s)), fill=col)
    d.polygon([(cx - 32 * s, cy - 18 * s), (cx - 22 * s, cy - 32 * s), (cx + 22 * s, cy - 32 * s), (cx + 32 * s, cy - 18 * s)], fill=col)
    d.rectangle((cx - 5 * s, cy - 32 * s, cx + 5 * s, cy + 0 * s), fill=WHT)
def ic_cal(d, cx, cy, s, col):
    d.rounded_rectangle((cx - 30 * s, cy - 24 * s, cx + 30 * s, cy + 30 * s), max(1, int(8 * s)), outline=col, width=max(1, int(6 * s))); d.rectangle((cx - 30 * s, cy - 24 * s, cx + 30 * s, cy - 8 * s), fill=col)
    for x in (-14, 14): d.line((cx + x * s, cy - 34 * s, cx + x * s, cy - 18 * s), fill=col, width=max(1, int(6 * s)))
def ic_gift(d, cx, cy, s, col):
    d.rounded_rectangle((cx - 30 * s, cy - 10 * s, cx + 30 * s, cy + 32 * s), max(1, int(6 * s)), fill=col)
    d.rounded_rectangle((cx - 36 * s, cy - 24 * s, cx + 36 * s, cy - 6 * s), max(1, int(5 * s)), fill=col)
    d.rectangle((cx - 5 * s, cy - 24 * s, cx + 5 * s, cy + 32 * s), fill=WHT)
    d.ellipse((cx - 24 * s, cy - 42 * s, cx - 2 * s, cy - 22 * s), outline=col, width=max(1, int(6 * s))); d.ellipse((cx + 2 * s, cy - 42 * s, cx + 24 * s, cy - 22 * s), outline=col, width=max(1, int(6 * s)))
def heart_pts(cx, cy, s):
    return [(cx + 32 * s * math.sin(a) ** 3, cy - (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) * s * 2.0) for a in [i / 40 * 2 * math.pi for i in range(41)]]
def ic_heart(d, cx, cy, s, col, broken=0.0):
    pts = heart_pts(cx, cy + 4 * s, s)
    if broken <= 0: d.polygon(pts, fill=col); return
    off = 8 * s * broken; left = [p for p in pts if p[0] <= cx]; right = [p for p in pts if p[0] >= cx]
    crack = [(cx, cy - 18 * s), (cx - 6 * s, cy - 4 * s), (cx + 5 * s, cy + 8 * s), (cx - 2 * s, cy + 22 * s), (cx, cy + 34 * s)]
    d.polygon([(x - off, y + off * .4) for x, y in left + crack[::-1]], fill=col); d.polygon([(x + off, y + off * .4) for x, y in right + crack], fill=col)
def ic_truck(d, cx, cy, s, col):
    d.rounded_rectangle((cx - 40 * s, cy - 24 * s, cx + 10 * s, cy + 16 * s), max(1, int(5 * s)), fill=col)
    d.polygon([(cx + 12 * s, cy - 12 * s), (cx + 30 * s, cy - 12 * s), (cx + 42 * s, cy + 2 * s), (cx + 42 * s, cy + 16 * s), (cx + 12 * s, cy + 16 * s)], fill=col)
    for x in (-24, 26): d.ellipse((cx + x * s - 10 * s, cy + 10 * s, cx + x * s + 10 * s, cy + 30 * s), fill=col, outline=WHT, width=max(1, int(4 * s)))
def ic_home(d, cx, cy, s, col):
    d.polygon([(cx, cy - 36 * s), (cx + 38 * s, cy - 4 * s), (cx - 38 * s, cy - 4 * s)], fill=col)
    d.rectangle((cx - 28 * s, cy - 6 * s, cx + 28 * s, cy + 32 * s), fill=col); d.rounded_rectangle((cx - 9 * s, cy + 8 * s, cx + 9 * s, cy + 32 * s), max(1, int(3 * s)), fill=WHT)
def ic_shield(d, cx, cy, s, col):
    d.polygon([(cx, cy - 40 * s), (cx + 34 * s, cy - 26 * s), (cx + 30 * s, cy + 10 * s), (cx, cy + 40 * s), (cx - 30 * s, cy + 10 * s), (cx - 34 * s, cy - 26 * s)], fill=col)
    d.line((cx - 13 * s, cy, cx - 3 * s, cy + 11 * s, cx + 15 * s, cy - 11 * s), fill=WHT, width=max(1, int(7 * s)), joint='curve')
def ic_warn(d, cx, cy, s, col):
    d.polygon([(cx, cy - 36 * s), (cx + 38 * s, cy + 30 * s), (cx - 38 * s, cy + 30 * s)], fill=col)
    d.rectangle((cx - 4 * s, cy - 14 * s, cx + 4 * s, cy + 10 * s), fill=WHT); d.ellipse((cx - 5 * s, cy + 15 * s, cx + 5 * s, cy + 25 * s), fill=WHT)
def ic_drop(d, cx, cy, s, col):
    d.polygon([(cx, cy - 38 * s), (cx + 24 * s, cy + 2 * s), (cx - 24 * s, cy + 2 * s)], fill=col); d.ellipse((cx - 26 * s, cy - 14 * s, cx + 26 * s, cy + 36 * s), fill=col)
def ic_star(d, cx, cy, s, col):
    d.polygon([(cx + (34 if i % 2 == 0 else 15) * s * math.cos(-math.pi / 2 + i * math.pi / 5), cy + (34 if i % 2 == 0 else 15) * s * math.sin(-math.pi / 2 + i * math.pi / 5)) for i in range(10)], fill=col)
def ic_shop(d, cx, cy, s, col):
    d.rectangle((cx - 34 * s, cy - 6 * s, cx + 34 * s, cy + 32 * s), fill=col)
    for j in range(4): d.pieslice((cx - 34 * s + j * 17 * s, cy - 30 * s, cx - 17 * s + j * 17 * s, cy - 2 * s), 0, 180, fill=col)
    d.rectangle((cx - 34 * s, cy - 32 * s, cx + 34 * s, cy - 16 * s), fill=col); d.rectangle((cx - 9 * s, cy + 10 * s, cx + 9 * s, cy + 32 * s), fill=WHT)
def ic_ware(d, cx, cy, s, col):
    d.polygon([(cx - 40 * s, cy - 10 * s), (cx, cy - 36 * s), (cx + 40 * s, cy - 10 * s), (cx + 40 * s, cy + 32 * s), (cx - 40 * s, cy + 32 * s)], fill=col)
    d.rectangle((cx - 20 * s, cy + 4 * s, cx + 20 * s, cy + 32 * s), fill=WHT)
    for y in (12, 20): d.line((cx - 20 * s, cy + y * s, cx + 20 * s, cy + y * s), fill=col, width=max(1, int(3 * s)))
def ic_fuel(d, cx, cy, s, col):
    d.rounded_rectangle((cx - 24 * s, cy - 32 * s, cx + 14 * s, cy + 32 * s), max(1, int(6 * s)), fill=col); d.rectangle((cx - 16 * s, cy - 24 * s, cx + 6 * s, cy - 8 * s), fill=WHT)
    d.line((cx + 14 * s, cy - 14 * s, cx + 28 * s, cy - 4 * s, cx + 28 * s, cy + 22 * s), fill=col, width=max(1, int(5 * s)))
def ic_clock(d, cx, cy, s, col):
    d.ellipse((cx - 34 * s, cy - 34 * s, cx + 34 * s, cy + 34 * s), outline=col, width=max(1, int(7 * s))); d.line((cx, cy - 20 * s, cx, cy, cx + 14 * s, cy + 10 * s), fill=col, width=max(1, int(6 * s)))
def ic_pallet(d, cx, cy, s, col):
    d.rectangle((cx - 38 * s, cy + 14 * s, cx + 38 * s, cy + 22 * s), fill=col); d.rectangle((cx - 38 * s, cy + 30 * s, cx + 38 * s, cy + 36 * s), fill=col)
    for x in (-34, -4, 26): d.rectangle((cx + x * s, cy + 20 * s, cx + (x + 8) * s, cy + 32 * s), fill=col)
    d.rounded_rectangle((cx - 30 * s, cy - 26 * s, cx + 30 * s, cy + 10 * s), max(1, int(4 * s)), fill=col)
def ic_cart(d, cx, cy, s, col):
    d.line((cx - 40 * s, cy - 28 * s, cx - 28 * s, cy - 28 * s, cx - 18 * s, cy + 14 * s, cx + 28 * s, cy + 14 * s, cx + 36 * s, cy - 16 * s, cx - 24 * s, cy - 16 * s), fill=col, width=max(1, int(7 * s)), joint='curve')
    for x in (-12, 22): d.ellipse((cx + x * s - 7 * s, cy + 22 * s, cx + x * s + 7 * s, cy + 36 * s), fill=col)
def ic_tag(d, cx, cy, s, col):
    d.polygon([(cx - 34 * s, cy - 10 * s), (cx - 10 * s, cy - 34 * s), (cx + 34 * s, cy - 34 * s), (cx + 34 * s, cy + 10 * s), (cx + 10 * s, cy + 34 * s)], fill=col); d.ellipse((cx + 12 * s, cy - 24 * s, cx + 24 * s, cy - 12 * s), fill=WHT)
def ic_book(d, cx, cy, s, col):
    d.rounded_rectangle((cx - 34 * s, cy - 28 * s, cx - 3 * s, cy + 30 * s), max(1, int(4 * s)), fill=col); d.rounded_rectangle((cx + 3 * s, cy - 28 * s, cx + 34 * s, cy + 30 * s), max(1, int(4 * s)), fill=col)
def ic_pen(d, cx, cy, s, col):
    d.polygon([(cx - 30 * s, cy + 30 * s), (cx - 22 * s, cy + 8 * s), (cx + 18 * s, cy - 32 * s), (cx + 32 * s, cy - 18 * s), (cx - 8 * s, cy + 22 * s)], fill=col)
def ic_ruler(d, cx, cy, s, col):
    d.rounded_rectangle((cx - 38 * s, cy - 14 * s, cx + 38 * s, cy + 14 * s), max(1, int(4 * s)), fill=col)
    for j in range(7): d.line((cx - 30 * s + j * 10 * s, cy - 14 * s, cx - 30 * s + j * 10 * s, cy - (2 if j % 2 else -4) * s), fill=WHT, width=max(1, int(3 * s)))
def ic_up(d, cx, cy, s, col):
    d.polygon([(cx, cy - 36 * s), (cx + 28 * s, cy - 6 * s), (cx + 10 * s, cy - 6 * s), (cx + 10 * s, cy + 34 * s), (cx - 10 * s, cy + 34 * s), (cx - 10 * s, cy - 6 * s), (cx - 28 * s, cy - 6 * s)], fill=col)
def ic_down(d, cx, cy, s, col):
    d.polygon([(cx, cy + 36 * s), (cx + 28 * s, cy + 6 * s), (cx + 10 * s, cy + 6 * s), (cx + 10 * s, cy - 34 * s), (cx - 10 * s, cy - 34 * s), (cx - 10 * s, cy + 6 * s), (cx - 28 * s, cy + 6 * s)], fill=col)
def ic_x(d, cx, cy, s, col):
    for a, b in (((-24, -24), (24, 24)), ((-24, 24), (24, -24))): d.line((cx + a[0] * s, cy + a[1] * s, cx + b[0] * s, cy + b[1] * s), fill=col, width=max(1, int(10 * s)))
def ic_check(d, cx, cy, s, col): d.line((cx - 26 * s, cy, cx - 8 * s, cy + 18 * s, cx + 28 * s, cy - 20 * s), fill=col, width=max(1, int(10 * s)), joint='curve')
def ic_money(d, cx, cy, s, col):
    d.rounded_rectangle((cx - 40 * s, cy - 24 * s, cx + 40 * s, cy + 24 * s), max(1, int(6 * s)), fill=col); d.ellipse((cx - 13 * s, cy - 13 * s, cx + 13 * s, cy + 13 * s), outline=WHT, width=max(1, int(4 * s)))
def ic_eye(d, cx, cy, s, col):
    d.ellipse((cx - 40 * s, cy - 22 * s, cx + 40 * s, cy + 22 * s), outline=col, width=max(1, int(7 * s))); d.ellipse((cx - 12 * s, cy - 12 * s, cx + 12 * s, cy + 12 * s), fill=col)
def ic_search(d, cx, cy, s, col):
    d.ellipse((cx - 30 * s, cy - 30 * s, cx + 14 * s, cy + 14 * s), outline=col, width=max(1, int(8 * s))); d.line((cx + 8 * s, cy + 8 * s, cx + 32 * s, cy + 32 * s), fill=col, width=max(1, int(10 * s)))
def ic_layers(d, cx, cy, s, col):
    for j in range(3): d.polygon([(cx, cy - 30 * s + j * 18 * s), (cx + 38 * s, cy - 12 * s + j * 18 * s), (cx, cy + 6 * s + j * 18 * s), (cx - 38 * s, cy - 12 * s + j * 18 * s)], fill=col, outline=WHT)
ICON = {k[3:]: v for k, v in globals().items() if k.startswith('ic_')}
def icon(d, name, cx, cy, s, col):
    if isinstance(name, str) and name.startswith('t:'):
        d.text((cx, cy), name[2:], font=FB(54 * s), fill=col, anchor='mm', direction='rtl')
    else: ICON[name](d, cx, cy, s, col)

def boxdraw(d, cx, cy, s, col=KRAFT, squash=0.0, open_=0.0, thick=False, brand=False, wet=0.0):
    w, h = 150 * s * (1 + 0.12 * squash), 120 * s * (1 - 0.32 * squash); by = cy + 60 * s
    x0, x1, y0 = cx - w / 2, cx + w / 2, by - h
    d.rounded_rectangle((x0, y0, x1, by), max(1, int(10 * s)), fill=col)
    if thick: d.rounded_rectangle((x0 + 12 * s, y0 + 12 * s, x1 - 12 * s, by - 12 * s), max(1, int(6 * s)), outline=KRAFT_D, width=max(1, int(5 * s)))
    d.rectangle((cx - 12 * s, y0, cx + 12 * s, y0 + h * 0.4), fill=KRAFT_L)
    if brand: d.rounded_rectangle((cx - 40 * s, by - 34 * s, cx + 40 * s, by - 14 * s), max(1, int(6 * s)), fill=P)
    if wet > 0:
        for j in range(3): d.ellipse((x0 + (20 + j * 40) * s, by - (40 + 14 * (j % 2)) * s, x0 + (52 + j * 40) * s, by - (14 + 14 * (j % 2)) * s), fill=(0x8E, 0x9C, 0xB8, int(170 * wet)))
    if open_ > 0:
        d.polygon([(x1, y0), (x1 - 46 * s, y0), (x1 - 10 * s * (1 - open_) + 26 * s * open_, y0 - 40 * s * open_), (x1 + 34 * s * open_, y0 - 22 * s * open_)], fill=(0xC6, 0x95, 0x5C))
        d.polygon([(x1 - 40 * s, y0), (x1, y0), (x1, y0 + 30 * s * open_)], fill=(0x8A, 0x63, 0x38))
    if squash > 0.2:
        for j in range(3): d.line((x0 + 20 * s + j * 40 * s, by - 8 * s, x0 + 34 * s + j * 40 * s, by - 26 * s), fill=(0x9E, 0x72, 0x40), width=max(1, int(4 * s)))

# ---------- الكرت والتركيب ----------
def card(w, h, r=40, border=None):
    im = Image.new('RGBA', (int(w), int(h))); d = ImageDraw.Draw(im, 'RGBA')
    d.rounded_rectangle((0, 0, w - 1, h - 1), r, fill=WHT, outline=border or LG, width=5 if border else 2); return im, d
_SH = {}
def shadow(w, h):
    k = (w // 8, h // 8)
    if k not in _SH:
        pad = 60; s = Image.new('RGBA', (w + 2 * pad, h + 2 * pad)); ImageDraw.Draw(s).rounded_rectangle((pad + 10, pad + 26, pad + w - 10, pad + h + 10), 40, fill=(60, 40, 110, 46))
        _SH[k] = s.filter(ImageFilter.GaussianBlur(26))
    return _SH[k]
def put(fr, im, cx, cy, k=1.0, out=0.0, z=1.0):
    if k <= 0 or out >= 1: return
    sc = (0.9 + 0.1 * eback(k) + 0.08 * eio(out)) * z; al = min(1, k * 2) * (1 - eio(out)); bl = (1 - eo(k)) * 8 + out * 14
    w, h = int(im.width * sc), int(im.height * sc); pad = 60
    L = shadow(w, h).resize((w + 2 * pad, h + 2 * pad)) if True else None
    L = L.copy(); L.alpha_composite(im.resize((w, h), Image.BICUBIC) if (w, h) != im.size else im, (pad, pad))
    if bl > 0.6: L = L.filter(ImageFilter.GaussianBlur(bl))
    if al < 1: L.putalpha(L.getchannel('A').point(lambda v: int(v * al)))
    fr.alpha_composite(L, (int(cx - L.width / 2), int(cy - L.height / 2)))
def kin(t, t0, dur=0.3): return clamp((t - t0) / dur)
def A(k): return int(255 * min(1, k * 2))
def rtl(d, xy, txt, f, col, anchor='rm'): d.text(xy, txt, font=f, fill=col, anchor=anchor, direction='rtl')
def pill(d, cx, cy, txt, f, fg, bg, pad=28, a=255):
    w = f.getlength(txt, direction='rtl'); hh = f.size * 0.75
    d.rounded_rectangle((cx - w / 2 - pad, cy - hh, cx + w / 2 + pad, cy + hh), int(hh), fill=bg + (a,)); d.text((cx, cy), txt, font=f, fill=fg + (a,), anchor='mm', direction='rtl')
def header(d, w, title, tag=None, logo=False, im=None):
    rtl(d, (w - 60, 80), title, FB(46), INK)
    if tag: pill(d, 60 + FB(30).getlength(tag, direction='rtl') / 2 + 28, 80, tag, FB(30), P, PL)
    if logo and im is not None:
        lg = LOGO.resize((150, int(LOGO.height * 150 / LOGO.width))); im.alpha_composite(lg, (60, 60))
    d.line((60, 140, w - 60, 140), fill=LG, width=3)
LOGO = Image.open(f'{CO}/logo_h.png').convert('RGBA')
CY = 1000

# ======================= القوالب =======================
@template
def status(k, title, rows, tag=None, logo=False, border_bad=None):
    """rows: [(icon, label, tone, trig)] — tone n/bad/good/g"""
    h = 180 + len(rows) * 130
    def f(fr, t, out):
        bb = border_bad is not None and t >= TT(border_bad, k)
        im, d = card(680, h, 40, RED if bb else None); header(d, 680, title, tag, logo, im)
        for j, (ic, lab, tone, trig) in enumerate(rows):
            kk = kin(t, TT(trig, k) - 0.05, 0.3)
            if kk <= 0: continue
            a = A(kk); y = 230 + j * 130; fg, bg = TONE[tone]; xo = 26 * (1 - eo(kk))
            if tone in ('bad', 'good'): d.rounded_rectangle((40, y - 58, 640, y + 58), 28, fill=bg + (a,))
            d.ellipse((550 + xo, y - 40, 630 + xo, y + 40), fill=(bg if tone not in ('bad', 'good') else WHT) + (a,)); icon(d, ic, 590 + xo, y, 0.75, fg + (a,))
            rtl(d, (520 + xo, y), lab, FB(46), (fg if tone in ('bad', 'good') else INK) + (a,))
        put(fr, im, 540, CY, kin(t, SC[k] - 0.1), out)
        return CY - h / 2
    return f

@template
def grid(k, items):
    """items: [(icon|'t:نص', label, tone, trig)] حتى 4"""
    n = len(items); rows = (n + 1) // 2
    def f(fr, t, out):
        for i, (ic, lab, tone, trig) in enumerate(items):
            r_, c_ = divmod(i, 2); cx = 540 + (165 if c_ == 0 else -165) if n > 1 else 540; cy = CY - 165 * (rows - 1) + r_ * 330
            if n % 2 == 1 and i == n - 1 and n > 1: cx = 540
            t0 = TT(trig, k) - 0.05; kk = kin(t, t0); act = t >= t0 and tone != 'g'
            fg, bg = TONE[tone]
            im, d = card(300, 300, 36, fg if act else None)
            d.ellipse((95, 45, 205, 155), fill=bg); icon(d, ic, 150, 100, 1.05, fg)
            d.text((150, 232), lab, font=FB(36), fill=INK if act else GR, anchor='mm', direction='rtl')
            put(fr, im, cx, cy, kk, out)
        return CY - 165 * rows
    return f

@template
def chat(k, name, msgs, box=None):
    """msgs: [(text, trig)] ; box=(trig, squash, open) صورة كرتون في الشات"""
    def f(fr, t, out):
        im, d = card(680, 720); d.ellipse((560, 50, 630, 120), fill=PL); ic_person(d, 595, 88, 0.9, P)
        rtl(d, (540, 70), name, FB(40), INK); rtl(d, (540, 108), 'متصل الآن', FR(26), GR); d.line((40, 150, 640, 150), fill=LG, width=3)
        y = 190
        for txt, trig in msgs:
            kk = kin(t, TT(trig, k) - 0.05)
            if kk > 0:
                a = A(kk); w = FB(36).getlength(txt, direction='rtl') + 80
                d.rounded_rectangle((640 - w, y, 640, y + 96), 34, fill=(0xF1, 0xEF, 0xF6, a)); rtl(d, (600, y + 48), txt, FB(36), INK + (a,))
            y += 116
        if box:
            kk = kin(t, TT(box[0], k) - 0.05)
            if kk > 0:
                d.rounded_rectangle((300, y, 640, y + 200), 30, fill=(0xF1, 0xEF, 0xF6, A(kk))); boxdraw(d, 470, y + 90, 0.85, squash=box[1], open_=box[2])
        put(fr, im, 540, CY, kin(t, SC[k] - 0.1), out)
        return CY - 360
    return f

FILLED = {(0, 0), (0, 1), (1, 0), (1, 1), (0, 2), (2, 0), (1, 2), (0, 3), (2, 1), (3, 0)}
@template
def plan(k, title, waste=None, label='مساحة ضايعة', stacked=None, free=None, free_label='مساحة متوفرة', logo=False, crowd=None):
    """مخطط مستودع: waste=كلمة تلوين الفاضي، stacked=كلمة تكديس، free=كلمة إظهار المساحة المتوفرة، crowd=كلمة زحمة (كل الخلايا ممتلئة)"""
    def f(fr, t, out):
        im, d = card(720, 820, 40, P if logo else None)
        if logo:
            lg = LOGO.resize((230, int(LOGO.height * 230 / LOGO.width))); im.alpha_composite(lg, (720 - 60 - 230, 50)); pill(d, 145, 79, 'الحل', FB(32), P, PL)
        else: rtl(d, (660, 80), title, FB(46), INK)
        wk = kin(t, TT(waste, k), 0.4) if waste else 0; sk = kin(t, TT(stacked, k), 0.6) if stacked else 0; ck = kin(t, TT(crowd, k), 0.6) if crowd else 0
        x0, y0, cell = 90, 170, 90
        for r in range(6):
            for c in range(6):
                x = x0 + c * cell; y = y0 + r * cell
                if sk > 0.5: fl = r < 2 and (r, c) != (1, 5)
                elif ck > 0: fl = (r, c) in FILLED or ((r * 7 + c * 3) % 10) < ck * 10
                else: fl = (r, c) in FILLED
                if fl:
                    d.rounded_rectangle((x + 6, y + 6, x + cell - 6, y + cell - 6), 12, fill=P if sk > 0.5 else KRAFT)
                    if sk > 0.5: d.rounded_rectangle((x + 14, y + 14, x + cell - 14, y + cell - 14), 8, outline=WHT, width=3)
                else:
                    col = RED if wk > 0 else (0xD6, 0xD2, 0xE0)
                    d.rounded_rectangle((x + 6, y + 6, x + cell - 6, y + cell - 6), 12, outline=col, width=3, fill=(RED + (int(60 * wk),)) if wk > 0 else None)
        if wk > 0: pill(d, 470, 560, label, FB(44), WHT, RED, a=A(wk))
        if free:
            kb = kin(t, TT(free, k), 0.7)
            if kb > 0:
                y = y0 + 2 * cell + 20; d.rounded_rectangle((x0, y, x0 + 6 * cell, y0 + 6 * cell - 6), 16, fill=GREENL + (A(kb),), outline=GREEN + (A(kb),), width=3)
                d.text((x0 + 3 * cell, (y + y0 + 6 * cell) / 2), free_label, font=FB(50), fill=GREEN + (A(kb),), anchor='mm', direction='rtl')
        put(fr, im, 540, CY, kin(t, SC[k] - 0.1), out)
        return CY - 410
    return f

@template
def stack(k, title, mode='press', t1=None, t2=None, rows=5, tag=None, logo=False, brand=False, label=None, label_tone='bad'):
    """عمود كراتين داخل كرت. mode: press | tilt | fall | low | tall | side | wet
    t1/t2 كلمات أحداث (ضغط/ميلان/طيحة...)"""
    def f(fr, t, out):
        k1 = eo(kin(t, TT(t1, k), 0.5)) if t1 is not None else 0; k2 = eo(kin(t, TT(t2, k), 0.6)) if t2 is not None else 0
        bad = mode in ('press', 'tilt', 'fall', 'wet') and (k1 > 0.5 or k2 > 0.5)
        im, d = card(680, 860, 40, RED if bad else (P if logo else None))
        if logo:
            lg = LOGO.resize((210, int(LOGO.height * 210 / LOGO.width))); im.alpha_composite(lg, (680 - 60 - 210, 52)); pill(d, 140, 80, 'الحل', FB(32), P, PL); d.line((60, 140, 620, 140), fill=LG, width=3)
        else: header(d, 680, title, tag)
        base = 790; bw, bh = 220, 96; cx = 340
        if mode == 'side':
            n = 5 if k1 <= 0 else 5
            for j in range(n):
                kk = clamp(k1 * 5 - j) if t1 is not None else 1
                x = 100 + j * 100
                if kk > 0: boxdraw(d, x + 30, base - 60, 0.55)
            d.rectangle((60, 200, 620, base - 140), outline=(0xD6, 0xD2, 0xE0), width=3)
            for y in range(220, base - 160, 44): d.line((70, y, 610, y), fill=(0xEE, 0xEB, 0xF4), width=2)
            if k2 > 0: pill(d, 340, 400, label or 'المساحة فوق فاضية', FB(40), WHT, RED, a=A(k2))
        else:
            n = rows if mode not in ('low',) else 2
            sq = k1 if mode in ('press', 'tilt', 'fall', 'wet') else 0
            tilt = (k2 if mode == 'tilt' else (k1 * 0.6 if mode == 'fall' else 0)) * 7
            fall = k2 if mode == 'fall' else 0
            for j in range(n):
                y_base = base - j * bh; x = cx + math.sin(math.radians(tilt)) * j * bh
                if fall > 0:
                    x += (j - 1) * 120 * fall * (1 if j % 2 else -1); y_base = lerp(y_base, base - (j % 2) * 60, fall)
                kb = kin(t, SC[k] + 0.06 * j - 0.1, 0.3)
                if kb <= 0: continue
                hh = bh * (1 - 0.3 * sq) if j == 0 else bh
                col = (P if brand else KRAFT)
                d.rounded_rectangle((x - bw / 2, y_base - hh + 4, x + bw / 2, y_base - 4), 12, fill=col)
                d.rectangle((x - 14, y_base - hh + 4, x + 14, y_base - hh * 0.55), fill=(0xD5, 0xCC, 0xFB) if brand else KRAFT_L)
                if brand: d.rounded_rectangle((x - bw / 2 + 12, y_base - hh + 16, x + bw / 2 - 12, y_base - 16), 8, outline=WHT, width=3)
                if j == 0 and sq > 0.2 and not brand:
                    for q in range(4): d.line((x - 90 + q * 50, y_base - 10, x - 70 + q * 50, y_base - 34), fill=(0x9E, 0x72, 0x40), width=4)
                if mode == 'wet' and j < 2: d.ellipse((x - 70, y_base - hh + 20, x - 10, y_base - 20), fill=(0x8E, 0x9C, 0xB8, int(150 * k2)))
            if mode in ('press', 'wet') and k1 > 0:
                for q in range(3): d.line((180 + q * 160, 190, 180 + q * 160, 250), fill=RED, width=7); d.polygon([(166 + q * 160, 240), (194 + q * 160, 240), (180 + q * 160, 262)], fill=RED)
            if mode == 'low':
                ytop = base - 2 * bh
                d.rounded_rectangle((cx - bw / 2, 210, cx + bw / 2, ytop - 20), 12, outline=RED if k1 > 0 else (0xD6, 0xD2, 0xE0), width=4)
                if k1 > 0: d.text((cx, (210 + ytop) / 2), '؟', font=FB(120), fill=RED + (A(k1),), anchor='mm')
            if mode == 'tilt' and k2 > 0: d.line((cx - bw / 2 - 30, base, cx - bw / 2 - 30, base - n * bh), fill=RED + (A(k2),), width=5)
            if mode == 'tall' and k1 > 0:
                d.line((560, base, 560, base - n * bh), fill=GREEN, width=6); ic_check(d, 590, base - n * bh - 40, 1.2 * eback(k1), GREEN)
            if label and k2 > 0 and mode != 'side': pill(d, 340, 220, label, FB(38), WHT, TONE[label_tone][0], a=A(k2))
        d.line((60, base + 4, 620, base + 4), fill=(0xD6, 0xD2, 0xE0), width=4)
        put(fr, im, 540, CY, kin(t, SC[k] - 0.1), out)
        return CY - 430
    return f

@template
def brand(k, feats, visual='box', badge=None, badge_trig=None, sub=None):
    """كرت الحل: feats=[(label, trig)] ، visual: box | stack | truck | pallet ، badge نص كبير مثل '80 كيلو'"""
    def f(fr, t, out):
        im, d = card(700, 830, 40, P)
        lg = LOGO.resize((230, int(LOGO.height * 230 / LOGO.width))); im.alpha_composite(lg, (700 - 60 - 230, 50)); pill(d, 145, 79, 'الحل', FB(32), P, PL)
        kb = kin(t, SC[k] - 0.05, 0.45)
        if visual == 'box': boxdraw(d, 350, 350 if badge else 300, 1.6 * (0.8 + 0.2 * eback(kb)), thick=True, brand=True)
        elif visual == 'stack':
            for j in range(3):
                kk = kin(t, SC[k] + j * 0.12, 0.3)
                if kk > 0:
                    y = 600 - j * 96 + 30 * (1 - eo(kk)); d.rounded_rectangle((190, y - 90, 510, y - 4), 14, fill=P); d.rounded_rectangle((204, y - 78, 496, y - 16), 8, outline=WHT, width=3)
                    d.rectangle((336, y - 90, 364, y - 52), fill=(0xD5, 0xCC, 0xFB))
        elif visual == 'truck':
            d.rounded_rectangle((110, 200, 480, 440), 18, fill=PL, outline=P, width=4)
            for r in range(3):
                for c in range(4):
                    kk = kin(t, SC[k] + (r * 4 + c) * 0.04, 0.2)
                    if kk > 0: d.rounded_rectangle((126 + c * 88, 216 + r * 74, 206 + c * 88, 284 + r * 74), 8, fill=P)
            d.polygon([(490, 290), (560, 290), (600, 350), (600, 440), (490, 440)], fill=P)
            for x in (190, 400, 545): d.ellipse((x - 30, 420, x + 30, 480), fill=INK, outline=WHT, width=6)
        elif visual == 'pallet':
            d.rectangle((150, 540, 550, 560), fill=KRAFT_D); d.rectangle((150, 580, 550, 594), fill=KRAFT_D)
            for x in (150, 335, 520): d.rectangle((x, 558, x + 30, 582), fill=KRAFT_D)
            for r in range(3):
                for c in range(4):
                    kk = kin(t, SC[k] + (r * 4 + c) * 0.035, 0.2)
                    if kk > 0: d.rounded_rectangle((156 + c * 98, 454 - r * 84, 248 + c * 98, 532 - r * 84), 8, fill=P)
        if badge:
            kk = kin(t, TT(badge_trig, k) - 0.05, 0.35)
            if kk > 0:
                s = 0.6 + 0.4 * eback(kk); f_ = FB(70 * s); w = f_.getlength(badge, direction='rtl')
                d.rounded_rectangle((350 - w / 2 - 30, 150, 350 + w / 2 + 30, 150 + 96 * s), 30, fill=INK + (A(kk),)); d.text((350, 150 + 48 * s), badge, font=f_, fill=WHT + (A(kk),), anchor='mm', direction='rtl')
        y = 680
        for j, (lab, trig) in enumerate(feats):
            kk = kin(t, TT(trig, k) - 0.05, 0.3)
            if kk <= 0: continue
            a = A(kk); w = FB(36).getlength(lab, direction='rtl') + 110
            x1 = 640 if j % 2 == 0 else 640 - (FB(36).getlength(feats[j - 1][0], direction='rtl') + 110) - 20
            yy = y + (j // 2) * 90
            d.rounded_rectangle((x1 - w, yy - 36, x1, yy + 36), 36, fill=GREENL + (a,)); d.text((x1 - 30, yy), lab, font=FB(36), fill=GREEN + (a,), anchor='rm', direction='rtl')
            d.line((x1 - w + 24, yy, x1 - w + 34, yy + 11, x1 - w + 52, yy - 13), fill=GREEN + (a,), width=6, joint='curve')
        put(fr, im, 540, CY, kin(t, SC[k] - 0.1), out)
        return CY - 415
    return f

@template
def result(k, title, items, logo=True):
    """items: [(label, trig, chip, tone)]"""
    h = 200 + len(items) * 120
    def f(fr, t, out):
        im, d = card(700, h); header(d, 700, title, None, logo, im)
        for j, (lab, trig, chip, tone) in enumerate(items):
            kk = kin(t, TT(trig, k) - 0.05, 0.35)
            if kk <= 0: continue
            y = 230 + j * 120; a = A(kk); xo = 30 * (1 - eo(kk)); fg, bg = TONE[tone]
            d.ellipse((580 + xo, y - 32, 644 + xo, y + 32), fill=P + (a,)); d.text((612 + xo, y), str(j + 1), font=FB(38), fill=WHT + (a,), anchor='mm')
            rtl(d, (555 + xo, y), lab, FB(46), INK + (a,))
            if chip == '✓':
                d.ellipse((60, y - 32, 124, y + 32), fill=bg + (a,)); ic_check(d, 92, y, 0.75, fg + (a,))
            elif chip:
                w = FB(32).getlength(chip, direction='rtl') + 60
                d.rounded_rectangle((60, y - 32, 60 + w, y + 32), 32, fill=bg + (a,)); d.text((60 + w / 2, y), chip, font=FB(32), fill=fg + (a,), anchor='mm', direction='rtl')
        put(fr, im, 540, CY, kin(t, SC[k] - 0.1), out)
        return CY - h / 2
    return f

@template
def invoice(k, title, rows, stamp=None, stamp_trig=None, tag='فاتورة'):
    """rows: [(icon, label, trig)] — بدون أرقام، كل بند عليه '+' أحمر"""
    h = 200 + len(rows) * 110 + (120 if stamp else 0)
    def f(fr, t, out):
        im, d = card(680, h); header(d, 680, title, tag)
        for j, (ic, lab, trig) in enumerate(rows):
            kk = kin(t, TT(trig, k) - 0.05, 0.3)
            if kk <= 0: continue
            y = 220 + j * 110; a = A(kk)
            d.ellipse((550, y - 36, 622, y + 36), fill=PL + (a,)); icon(d, ic, 586, y, 0.65, P + (a,)); rtl(d, (520, y), lab, FB(44), INK + (a,))
            pill(d, 110, y, '+', FB(44), WHT, RED, 24, a)
        if stamp:
            kk = kin(t, TT(stamp_trig, k) - 0.05, 0.3)
            if kk > 0:
                y = h - 90; d.line((60, y - 60, 620, y - 60), fill=LG, width=3); pill(d, 340, y, stamp, FB(44), WHT, RED, 40, A(kk))
        put(fr, im, 540, CY, kin(t, SC[k] - 0.1), out)
        return CY - h / 2
    return f

@template
def hero(k, ic, label, trig=0.0, tone='n', sub=None, sub_trig=None, sub_tone='bad'):
    def f(fr, t, out):
        fg, bg = TONE[tone]; kk = kin(t, TT(trig, k) - 0.05, 0.4)
        im, d = card(560, 600, 44, fg if tone != 'g' else None)
        r = 130 * (0.6 + 0.4 * eback(kk)); d.ellipse((280 - r, 230 - r, 280 + r, 230 + r), fill=bg); icon(d, ic, 280, 230, 2.4 * (0.6 + 0.4 * eback(kk)), fg)
        d.text((280, 430), label, font=FB(52), fill=INK, anchor='mm', direction='rtl')
        if sub:
            ks = kin(t, TT(sub_trig, k) - 0.05, 0.3)
            if ks > 0: pill(d, 280, 520, sub, FB(36), WHT, TONE[sub_tone][0], a=A(ks))
        put(fr, im, 540, CY, kin(t, SC[k] - 0.1), out)
        return CY - 300
    return f

@template
def truckcard(k, title, fill_from=0.5, fill_to=0.5, trig=None, label=None, label_tone='bad', count_trig=None, logo=False):
    """شاحنة بمستوى تعبئة، count_trig يضيف شاحنات صغيرة (رحلات أكثر)"""
    def f(fr, t, out):
        im, d = card(700, 760, 40, P if logo else None); header(d, 700, title, None, logo, im)
        kf = eo(kin(t, TT(trig, k), 0.8)) if trig else 1; fl = lerp(fill_from, fill_to, kf)
        x0, y0, x1, y1 = 90, 220, 470, 500
        d.rounded_rectangle((x0, y0, x1, y1), 18, outline=INK, width=5, fill=(0xF8, 0xF7, 0xFB))
        cols, rws = 5, 4; cw = (x1 - x0 - 20) / cols; ch = (y1 - y0 - 20) / rws; nfill = int(round(fl * cols * rws))
        for i in range(cols * rws):
            r, c = divmod(i, cols);
            if i >= nfill: continue
            xx = x0 + 10 + c * cw; yy = y1 - 10 - (r + 1) * ch
            d.rounded_rectangle((xx + 4, yy + 4, xx + cw - 4, yy + ch - 4), 8, fill=P if logo else KRAFT)
        if fl < 0.99:
            yy = y1 - 10 - (nfill // cols + (1 if nfill % cols else 0)) * ch
            d.rectangle((x0 + 8, y0 + 8, x1 - 8, yy), outline=RED, width=0)
        d.polygon([(480, 320), (560, 320), (610, 390), (610, 500), (480, 500)], fill=INK)
        for x in (170, 400, 560): d.ellipse((x - 32, 480, x + 32, 544), fill=INK, outline=WHT, width=6)
        if label:
            kk = kin(t, TT(trig, k) + 0.3, 0.3) if trig else 1
            pill(d, 350, 620, label, FB(40), WHT, TONE[label_tone][0], a=A(kk))
        if count_trig:
            for j in range(3):
                kk = kin(t, TT(count_trig, k) + j * 0.18, 0.3)
                if kk > 0: ic_truck(d, 560 - j * 110, 680, 0.9 * eback(kk), RED)
        put(fr, im, 540, CY, kin(t, SC[k] - 0.1), out)
        return CY - 380
    return f

@template
def pallets(k, title, full=False, more=None, label=None, label_tone='bad', logo=False):
    """طبلية نص معبّاة (فراغ فوق) أو معبّاة بالكامل ؛ more=كلمة لزيادة عدد الطبليات"""
    def f(fr, t, out):
        im, d = card(700, 780, 40, P if logo else None); header(d, 700, title, None, logo, im)
        def pal(cx, by, s, rows, col):
            d.rectangle((cx - 120 * s, by - 20 * s, cx + 120 * s, by - 8 * s), fill=KRAFT_D); d.rectangle((cx - 120 * s, by + 4 * s, cx + 120 * s, by + 14 * s), fill=KRAFT_D)
            for x in (-120, -15, 90): d.rectangle((cx + x * s, by - 10 * s, cx + (x + 30) * s, by + 6 * s), fill=KRAFT_D)
            for r in range(rows):
                for c in range(3): d.rounded_rectangle((cx - 116 * s + c * 78 * s, by - 20 * s - (r + 1) * 66 * s, cx - 42 * s + c * 78 * s, by - 24 * s - r * 66 * s), max(1, int(8 * s)), fill=col)
        rows = 5 if full else 2
        pal(350, 600 if full else 560, 1.2 if full else 1.4, rows, P if logo else KRAFT)
        if not full:
            d.rounded_rectangle((350 - 170, 560 - 28 - 5 * 66 * 1.4, 350 + 170, 560 - 28 - 2 * 66 * 1.4 - 10), 14, outline=RED, width=4)
            pill(d, 350, 560 - 28 - 3.5 * 66 * 1.4, 'فراغ', FB(44), WHT, RED)
        if more:
            for j in range(3):
                kk = kin(t, TT(more, k) + j * 0.15, 0.3)
                if kk > 0: ic_pallet(d, 560 - j * 110, 680, 0.9 * eback(kk), RED)
        if label: pill(d, 350, 680 if not more else 620, label, FB(40), WHT, TONE[label_tone][0])
        put(fr, im, 540, CY, kin(t, SC[k] - 0.1), out)
        return CY - 390
    return f

@template
def compare(k, title, a_label, b_label, a=1.0, b=0.45, trig=0.4, logo=True, a_tone='bad', b_tone='good'):
    def f(fr, t, out):
        im, d = card(700, 560); header(d, 700, title, None, logo, im)
        kb = eo(kin(t, TT(trig, k), 0.8))
        for j, (lab, v, tone) in enumerate(((a_label, a, a_tone), (b_label, lerp(a, b, kb), b_tone))):
            y = 250 + j * 150; fg, bg = TONE[tone]
            rtl(d, (640, y - 40), lab, FB(38), INK); d.rounded_rectangle((60, y, 640, y + 50), 25, fill=LG)
            d.rounded_rectangle((640 - 580 * v, y, 640, y + 50), 25, fill=fg)
        put(fr, im, 540, CY, kin(t, SC[k] - 0.1), out)
        return CY - 280
    return f

@template
def review(k, stars=1, trig=0.3, text='الكرتون وصل مضروب', name='عميل'):
    def f(fr, t, out):
        im, d = card(680, 520); d.ellipse((560, 50, 630, 120), fill=PL); ic_person(d, 595, 88, 0.9, P); rtl(d, (540, 85), name, FB(40), INK)
        d.line((40, 150, 640, 150), fill=LG, width=3)
        for j in range(5):
            kk = kin(t, TT(trig, k) + j * 0.08, 0.25); x = 580 - j * 100
            ic_star(d, x, 240, 1.3 * (0.7 + 0.3 * eback(kk)) if kk > 0 else 1.3 * 0.7, ((0xF2, 0xB8, 0x2E) if j < stars else LG) if kk > 0 else LG)
        kk = kin(t, TT(trig, k) + 0.5, 0.3)
        if kk > 0: rtl(d, (620, 360), f'«{text}»', FB(42), INK + (A(kk),))
        if kk > 0: pill(d, 200, 450, 'تقييم سيئ', FB(34), WHT, RED, a=A(kk))
        put(fr, im, 540, CY, kin(t, SC[k] - 0.1), out)
        return CY - 260
    return f

@template
def calendar(k, title, trig, label=None, tone='bad'):
    def f(fr, t, out):
        im, d = card(680, 700); header(d, 680, title)
        fg, bg = TONE[tone]
        for i in range(28):
            r, c = divmod(i, 7); x = 600 - c * 76; y = 210 + r * 86
            kk = kin(t, TT(trig, k) + i * 0.025, 0.2); hot = (i % 7 in (2, 5)) or tone == 'good'
            d.rounded_rectangle((x - 32, y, x + 32, y + 64), 14, fill=(fg if (kk > 0 and hot) else (0xF4, 0xF2, 0xF8)))
        if label: pill(d, 340, 610, label, FB(40), WHT, fg, a=A(kin(t, TT(trig, k) + 0.5)))
        put(fr, im, 540, CY, kin(t, SC[k] - 0.1), out)
        return CY - 350
    return f

@template
def shelf(k, title, store_trig=None, sell_trig=None, logo=False, half=0.5):
    """رف: جزء تخزين (كراتين) وجزء عرض (منتجات)"""
    def f(fr, t, out):
        im, d = card(700, 760, 40, P if logo else None); header(d, 700, title, None, logo, im)
        ks = kin(t, TT(store_trig, k), 0.5) if store_trig else 1
        h_ = half if not logo else 0.2
        for r in range(4):
            y = 280 + r * 130; d.rectangle((70, y + 70, 630, y + 80), fill=(0xC9, 0xC4, 0xD6))
            for c in range(6):
                x = 600 - c * 92; store = c >= 6 * (1 - h_)
                if store:
                    if ks > 0: d.rounded_rectangle((x - 40, y + 70 - 64 * eo(ks), x + 40, y + 68), 8, fill=KRAFT)
                else:
                    col = [P, (0x5E, 0xC4, 0xE8), (0xF2, 0xB8, 0x2E), (0x3F, 0xB5, 0x7E)][(r + c) % 4]
                    d.rounded_rectangle((x - 26, y + 14, x + 26, y + 68), 10, fill=col)
        kk = kin(t, TT(sell_trig, k), 0.3) if sell_trig else 0
        xs = 70 + (630 - 70) * h_
        if not logo: pill(d, (70 + xs) / 2 + 10, 230, 'تخزين', FB(34), WHT, RED, a=A(max(ks, 0.5)))
        pill(d, (xs + 630) / 2, 230, 'عرض وبيع', FB(34), WHT, GREEN if logo else P, a=255)
        put(fr, im, 540, CY, kin(t, SC[k] - 0.1), out)
        return CY - 380
    return f

@template
def sizes(k, title, mixed=True, trig=None, label=None, label_tone='bad', logo=False):
    """مقاسات كراتين: مختلطة غير متناسقة أو موحّدة مرصوصة"""
    def f(fr, t, out):
        im, d = card(700, 760, 40, P if logo else None); header(d, 700, title, None, logo, im)
        kk = kin(t, TT(trig, k), 0.5) if trig else 1
        if mixed:
            spec_ = [(110, 70), (180, 90), (90, 120), (150, 60), (200, 100), (120, 80), (80, 60), (170, 110)]
            x = 80; y = 640
            for j, (w, h) in enumerate(spec_):
                if x + w > 640: x = 80; y -= 130
                tl = (j % 3 - 1) * 4 * kk
                pts = [(x, y), (x + w, y), (x + w, y - h), (x, y - h)]
                cxp, cyp = x + w / 2, y
                pts = [(cxp + (px - cxp) * math.cos(math.radians(tl)) - (py - cyp) * math.sin(math.radians(tl)), cyp + (px - cxp) * math.sin(math.radians(tl)) + (py - cyp) * math.cos(math.radians(tl))) for px, py in pts]
                d.polygon(pts, fill=KRAFT, outline=KRAFT_D)
                x += w + 14
            if kk > 0 and label: pill(d, 350, 230, label, FB(40), WHT, TONE[label_tone][0], a=A(kk))
        else:
            for r in range(4):
                for c in range(4):
                    k2 = kin(t, SC[k] + (r * 4 + c) * 0.04, 0.25)
                    if k2 > 0: d.rounded_rectangle((110 + c * 122, 620 - r * 100 - 90 * eo(k2) + 90, 220 + c * 122, 700 - r * 100 - 90 * eo(k2) + 90), 10, fill=P if logo else KRAFT)
            if label: pill(d, 350, 230, label, FB(40), WHT, TONE[label_tone][0], a=A(kk))
        put(fr, im, 540, CY, kin(t, SC[k] - 0.1), out)
        return CY - 380
    return f

@template
def tips(k, title, items, logo=False):
    """قائمة نصائح مع ✓ : items [(icon, label, trig)]"""
    h = 200 + len(items) * 120
    def f(fr, t, out):
        im, d = card(700, h, 40, P if logo else None); header(d, 700, title, None, logo, im)
        for j, (ic, lab, trig) in enumerate(items):
            kk = kin(t, TT(trig, k) - 0.05, 0.35)
            if kk <= 0: continue
            y = 230 + j * 120; a = A(kk)
            d.ellipse((560, y - 40, 640, y + 40), fill=PL + (a,)); icon(d, ic, 600, y, 0.75, P + (a,)); rtl(d, (530, y), lab, FB(44), INK + (a,))
            d.ellipse((60, y - 30, 120, y + 30), fill=GREEN + (a,)); ic_check(d, 90, y, 0.8, WHT + (a,))
        put(fr, im, 540, CY, kin(t, SC[k] - 0.1), out)
        return CY - h / 2
    return f

@template
def duo(k, left, right):
    """كرتين صغيرين جنب بعض: كل واحد (icon, label, tone, trig)"""
    def f(fr, t, out):
        for j, (ic, lab, tone, trig) in enumerate((right, left)):
            on = t >= TT(trig, k) - 0.05; kk = kin(t, SC[k] - 0.1 + j * 0.15)
            fg, bg = TONE[tone] if on else TONE['g']; ka = eback(kin(t, TT(trig, k) - 0.05, 0.3))
            im, d = card(400, 480, 40, fg if on and tone != 'g' else None)
            r = 90 * (1 + 0.12 * math.sin(math.pi * clamp(ka))); d.ellipse((200 - r, 160 - r, 200 + r, 160 + r), fill=bg); icon(d, ic, 200, 160, 1.8, fg)
            d.text((200, 360), lab, font=FB(44), fill=INK if on else GR, anchor='mm', direction='rtl')
            put(fr, im, 760 - j * 440, CY, kk, out)
        return CY - 240
    return f

# ---------- تحميل المواصفات ----------
exec(open(f'{HERE}/specs/{ID}.py', encoding='utf-8').read(), globals())
for i, x in enumerate(CLEAN):
    if x in REPL: DISP[i] = REPL[x]
SKIPW = set()
for seq, disp in MERGE:
    for i in range(len(CLEAN) - len(seq) + 1):
        if CLEAN[i:i + len(seq)] == seq:
            DISP[i] = disp
            for j in range(i + 1, i + len(seq)): SKIPW.add(j)
assert len(SCENES) == NS, (len(SCENES), NS)
SCN = [LIB[a[0]](k, *a[1:], **kw) for k, (a, kw) in enumerate(SCENES)]
CHUNKS = []; i_ = 0
for n_ in LINES:
    cur = []
    for j in range(i_, i_ + n_):
        if j not in SKIPW: cur.append(j)
        if (WORDS[j]['text'].endswith('،') or len(cur) == 3 or j == i_ + n_ - 1) and cur:
            CHUNKS.append(cur); cur = []
    i_ += n_
GOOD = next((k for k in range(NS) if any(CLEAN[j] in ('بوكس', 'بوكسماب') for j in range(sum(LINES[:k]), sum(LINES[:k + 1])))), NS)

# ---------- الخلفية ----------
BG = Image.new('RGBA', (W, H), BGc + (255,)); _d = ImageDraw.Draw(BG)
for y in range(0, H, 54):
    for x in range(27, W, 54): _d.ellipse((x - 1.6, y - 1.6, x + 1.6, y + 1.6), fill=(0xDD, 0xD9, 0xE6))
_v = Image.new('L', (W, H), 0); ImageDraw.Draw(_v).ellipse((-300, -200, W + 300, H + 200), fill=255)
_v = _v.filter(ImageFilter.GaussianBlur(160)).point(lambda v: 255 - v)
BG.alpha_composite(Image.merge('RGBA', (Image.new('L', (W, H), 0xD8), Image.new('L', (W, H), 0xD2), Image.new('L', (W, H), 0xE4), _v.point(lambda v: v // 2))))
_lg = LOGO.resize((170, int(LOGO.height * 170 / LOGO.width)), Image.LANCZOS); BG.alpha_composite(_lg, (W // 2 - 85, 1830 - _lg.height // 2))

# ---------- الدوك ----------
def dock(fr, t):
    if not DOCK or t < SC[1] - 0.1 or t > VO_END + 0.35: return
    shown = [(ic, TT(tr, 0)) for ic, tr in DOCK if t >= TT(tr, 0) - 0.05]
    if not shown: return
    n = len(shown); w = 60 + n * 110; im, d = card(w, 130, 34); good = t >= SC[GOOD] - 0.05 if GOOD < NS else False
    for j, (ic, t0) in enumerate(shown):
        kk = eback(clamp((t - t0 + 0.05) / 0.3)); x = w - 85 - j * 110
        d.rounded_rectangle((x - 45, 20, x + 45, 110), 22, fill=PL if not good else GREENL); icon(d, ic, x, 65, 0.7 * kk, P if not good else GREEN)
    if good:
        for j in range(n):
            kk = clamp((t - SC[GOOD] - 0.3 - j * 0.08) / 0.25); x = w - 85 - j * 110
            if kk > 0: d.ellipse((x + 18, 12, x + 50, 44), fill=GREEN); d.polygon([(x + 26, 24), (x + 42, 24), (x + 34, 36)], fill=WHT)
    put(fr, im, 540, 1600, 1.0, 0)

# ---------- العنوان ----------
HY = 330
def headline(fr, t):
    if t > VO_END + 0.35: return None
    ci = None
    for i, ch in enumerate(CHUNKS):
        if t >= WORDS[ch[0]]['s'] - 0.08: ci = i
    if ci is None: return None
    ch = CHUNKS[ci]; nxt = WORDS[CHUNKS[ci + 1][0]]['s'] - 0.08 if ci + 1 < len(CHUNKS) else VO_END + 0.35
    out = clamp((t - (nxt - 0.14)) / 0.14)
    words = [DISP[j] for j in ch]; size = 92
    while True:
        f = FB(size); gap = 26; ws = [f.getlength(w_, direction='rtl') for w_ in words]; tot = sum(ws) + gap * (len(ws) - 1)
        if tot < 960 or size < 60: break
        size -= 6
    L = Image.new('RGBA', (W, 260)); d = ImageDraw.Draw(L); x = W / 2 + tot / 2
    for j, wd in zip(ch, ws):
        k = clamp((t - WORDS[j]['s'] + 0.06) / 0.2)
        if k > 0:
            key = CLEAN[j] in KEYS or DISP[j] in KEYS or (CLEAN[j] == 'بوكسماب' and 'بوكس' in KEYS); col = P if key else INK; a = int(255 * min(1, k * 1.6)); dy = 26 * (1 - eo(k))
            d.text((x - wd / 2, 120 + dy), DISP[j], font=f, fill=col + (a,), anchor='mm', direction='rtl')
            if key:
                ku = clamp((t - WORDS[j]['s'] - 0.1) / 0.25); uw = wd * 0.7 * eo(ku)
                if ku > 0: d.rounded_rectangle((x - wd / 2 - uw / 2, 196, x - wd / 2 + uw / 2, 204), 4, fill=P + (a,))
        x -= wd + gap
    if out > 0:
        L = L.filter(ImageFilter.GaussianBlur(out * 12)); L.putalpha(L.getchannel('A').point(lambda v: int(v * (1 - out))))
    fr.alpha_composite(L, (0, HY - 120))
    return True

def cursor(fr, t):
    pts = [(TT(a, 0), x, y, c) for a, x, y, c in CURSOR]
    if not pts: return
    act = None
    for i in range(len(pts) - 1):
        if pts[i][0] <= t <= pts[i + 1][0] + 0.5: act = i
    if act is None: return
    (t0, x0, y0, _), (t1, x1, y1, cl) = pts[act], pts[act + 1]
    if t1 - t0 > 3.5 or t > t1 + 0.5: return
    k = eio((t - t0) / max(0.01, t1 - t0)); x, y = lerp(x0, x1, k), lerp(y0, y1, k)
    d = ImageDraw.Draw(fr, 'RGBA')
    if cl and t1 <= t <= t1 + 0.4:
        r = 20 + 60 * eo((t - t1) / 0.4); d.ellipse((x - r, y - r, x + r, y + r), outline=P + (int(200 * (1 - (t - t1) / 0.4)),), width=5)
    s = 1.3 * (0.88 if cl and t1 <= t <= t1 + 0.15 else 1)
    poly = [(x, y), (x, y + 44 * s), (x + 11 * s, y + 33 * s), (x + 20 * s, y + 52 * s), (x + 28 * s, y + 48 * s), (x + 19 * s, y + 30 * s), (x + 34 * s, y + 30 * s)]
    d.polygon([(a + 3, b + 4) for a, b in poly], fill=(30, 20, 60, 60)); d.polygon(poly, fill=INK); d.line(poly + [poly[0]], fill=WHT, width=3)

def scene_of(t):
    k = 0
    for i, s in enumerate(SC):
        if t >= s - 0.12: k = i
    return k
def frame(t):
    fr = BG.copy(); k = scene_of(t); hl = headline(fr, t)
    if t < VO_END + 0.35:
        for j in (k - 1, k):
            if j < 0: continue
            nxt = SC[j + 1] - 0.12 if j + 1 < NS else VO_END + 0.35
            out = clamp((t - nxt + 0.05) / 0.22)
            if out >= 1: continue
            top = SCN[j](fr, t, out)
            if j == k and hl and out == 0 and top:
                ImageDraw.Draw(fr, 'RGBA').line((540, HY + 110, 540, top - 30), fill=(0xC9, 0xC4, 0xD6, 255), width=2)
        dock(fr, t); cursor(fr, t)
    if t > VO_END + 0.3:
        kw = eio((t - VO_END - 0.3) / 0.4)
        pan = Image.new('RGBA', (W, H)); ImageDraw.Draw(pan).rectangle((0, H * (1 - kw), W, H), fill=C.BAND + (255,)); fr.alpha_composite(pan)
        if kw >= 1:
            ol = Image.new('RGBA', (W, H)); C.outro(ol, t); fr.alpha_composite(ol)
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
    vo = load(f'{SRC}/vo.mp3'); wh = load(f'{CO}/whoosh.wav'); ck = load(f'{CO}/click.mp3')
    out = np.zeros(int((TOTAL + 0.1) * sr), np.float32); rng = np.random.default_rng(5)
    def add(x, t, g=1.0):
        i = int(t * sr); n = min(len(x), len(out) - i)
        if n > 0 and i >= 0: out[i:i + n] += x[:n] * g
    def pop(f0=900):
        n = int(0.09 * sr); tt = np.arange(n) / sr
        return (np.sin(2 * np.pi * (f0 + 900 * tt / 0.09) * tt) * np.exp(-tt * 45) * 0.28).astype(np.float32)
    add(vo, 0)
    for k in range(1, NS): add(wh, SC[k] - 0.25, 0.35)
    for i, x in enumerate(CLEAN):
        if (x in KEYS or DISP[i] in KEYS or (x == 'بوكسماب' and 'بوكس' in KEYS)) and i not in SKIPW: add(pop(rng.uniform(800, 1100)), WORDS[i]['s'] - 0.03, 0.7)
    for a, x, y, c in CURSOR:
        if c: add(ck, TT(a, 0), 0.5)
    add(wh, VO_END + 0.3, 0.7)
    T0 = VO_END + 0.4
    def key():
        n = int(0.05 * sr); tt = np.arange(n) / sr; nz = np.diff(rng.standard_normal(n), prepend=0)
        return ((nz * np.exp(-tt * 180) * 0.35 + np.sin(2 * np.pi * rng.uniform(140, 190) * tt) * np.exp(-tt * 90) * 0.35) * rng.uniform(0.7, 1.0)).astype(np.float32)
    for i in range(len(C.SITE)): add(key(), T0 + C.TYPE_T0 + i * C.TYPE_DT + rng.uniform(-0.008, 0.008))
    out = out[:int(TOTAL * sr)]; out /= max(1.0, np.abs(out).max() / 0.98)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-', f'{OUTD}/mix.wav'], input=out.tobytes())

if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'still':
        for t in a[3].split(','): frame(float(t)).save(f'{OUTD}/st_{t}.png')
    elif a[1] == 'info': print(ID, round(TOTAL, 2), NS, [round(s, 2) for s in SC]); print(list(enumerate(CLEAN)))
    elif a[1] == 'mix': mixaudio()
    else: render(a[2], int(a[3]), int(a[4]) if len(a) > 4 else None)
