# ورقة مراجعة: الغلاف + فريم من نص كل سطر، مع الوقت ونص السطر
import sys, json, subprocess
from PIL import Image, ImageDraw, ImageFont
n = sys.argv[1]
mp4 = f'/home/claude/uiv2/final3/BOXMAP_v2_s{n}_alt.mp4'
tp = f'/home/claude/hf/alt{n}/timing.json'
if False:
    import re as _re
    # 35 بمولّده الأصلي: نحسب أوقات السطور من index.html
    h = open('/home/claude/hf/bm35m/index.html').read()
    LS35 = [float(x) for x in _re.findall(r'tl.set\("#t\d+",\{opacity:1\},([\d.]+)\)', h)]
    OUT35 = float(_re.search(r'tl\.to\("#nav",\{scaleY:1[^}]*\},([\d.]+)\)', h).group(1)) + 0.05
    LS = [x + 0.2 for x in LS35] + [OUT35]
    txt = [' '.join(_re.sub('<[^>]+>', ' ', m).split()) for m in _re.findall(r'<div class="ttl" id="t\d+">(.*?)</div></div>', h)]
    d = {'LS': LS, 'OUT': OUT35, 'lines': [t.split() for t in txt]}
else:
    d = json.load(open(tp)); LS = d['LS']
F = lambda s: ImageFont.truetype('/home/claude/hf/bm35m/assets/fonts/somar.otf', s)
TW, TH, LH = 405, 720, 150
tiles = [('الغلاف', 0.05)] + [(' '.join(d['lines'][k]), round(LS[k] + 0.5 * (LS[k + 1] - LS[k]), 2)) for k in range(len(LS) - 1)] + [('الختامية · أثناء الكتابة', round(d['OUT'] + 1.6 + 0.075*6, 2)), ('الختامية · النهائية', round(d['OUT'] + 3.3, 2))]
cols = 5; rows = (len(tiles) + cols - 1) // cols
S = Image.new('RGB', (cols * (TW + 20) + 20, 110 + rows * (TH + LH + 20)), (246, 243, 252)); dr = ImageDraw.Draw(S)
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp4], capture_output=True, text=True).stdout)
dr.text((S.width - 30, 55), f'BOXMAP S{n} · نسخة بديلة · المدة {dur:.2f} ث', font=F(40), fill=(28, 24, 43), anchor='rm', direction='rtl')
for j, (txt, t) in enumerate(tiles):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', mp4, '-frames:v', '1', '/tmp/_f.png'], check=True)
    im = Image.open('/tmp/_f.png').convert('RGB').resize((TW, TH))
    x = 20 + (j % cols) * (TW + 20); y = 110 + (j // cols) * (TH + LH + 20)
    S.paste(im, (x, y))
    lab = f'{t:.2f} ث' if j else f'{t:.2f} ث · الغلاف'
    dr.text((x + TW - 8, y + TH + 28), (f'سطر {j} · ' if 0 < j < len(tiles) - 2 else '') + lab, font=F(30), fill=(133, 108, 244), anchor='rm', direction='rtl')
    # لف النص لسطرين
    words = txt.split(); lines = ['']
    for w in words:
        tst = (lines[-1] + ' ' + w).strip()
        if F(28).getlength(tst, direction='rtl') > TW - 16: lines.append(w)
        else: lines[-1] = tst
    for i, l in enumerate(lines[:3]):
        dr.text((x + TW - 8, y + TH + 70 + i * 36), l, font=F(28), fill=(28, 24, 43), anchor='rm', direction='rtl')
S.save(f'/home/claude/uiv2/final3/review_s{n}_alt.jpg', quality=88)
print('ok', n, dur)
