import sys, json, subprocess
from PIL import Image, ImageDraw, ImageFont
n = sys.argv[1]; REF = '/home/claude/boxmap-videos/BOXMAP_v2_s39_bassam_v2.mp4'
mp4 = f'/home/claude/uiv2/final3/BOXMAP_v2_s{n}_bassam3.mp4'
d = json.load(open(f'/home/claude/hf/bassam3_{n}/timing.json')); LS = d['LS']; O = d['OUT']
F = lambda s: ImageFont.truetype('/home/claude/hf/bm35m/assets/fonts/somar.otf', s)
REFT = [2.6, 4.4, 5.5, 7.8, 10.9, 13.9, 16.2, 17.4, 19.6, 20.1, 22.0, 24.6]
NAMES = ['سطر 1 أ', 'سطر 1 ب', 'سطر 2 أ', 'سطر 2 ب', 'سطر 3', 'سطر 4', 'سطر 5 أ', 'سطر 5 ب', 'سطر 6 أ', 'سطر 6 ب', 'سطر 6 ج', 'سطر 7']
new = []
for k in range(7):
    b = [LS[k]] + d['beats'].get(str(k), []) + [LS[k + 1]]
    for j in range(len(b) - 1): new.append(round(b[j] + 0.6 * (b[j + 1] - b[j]), 2))
def grab(src, t):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', src, '-frames:v', '1', '/tmp/_g.png'], check=True)
    return Image.open('/tmp/_g.png').convert('RGB')
TW, TH = 240, 427; GAP = 12; PW = 2 * TW + 6 + GAP * 2
cols = 4; rows = 3
S = Image.new('RGB', (cols * PW + 20, 120 + rows * (TH + 80) + TH + 110), (246, 243, 252)); dr = ImageDraw.Draw(S)
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp4], capture_output=True, text=True).stdout)
dr.text((S.width - 30, 50), f'BOXMAP S{n} · قالب بسام v3 · المدة {dur:.2f} ث · (يسار: المرجع 39، يمين: الجديد)', font=F(36), fill=(28, 24, 43), anchor='rm', direction='rtl')
for j in range(12):
    x = 10 + (j % cols) * PW; y = 100 + (j // cols) * (TH + 80)
    S.paste(grab(REF, REFT[j]).resize((TW, TH)), (x + GAP, y))
    S.paste(grab(mp4, new[j]).resize((TW, TH)), (x + GAP + TW + 6, y))
    dr.text((x + PW - GAP, y + TH + 26), f'{NAMES[j]} · مرجع {REFT[j]} ث · جديد {new[j]} ث', font=F(24), fill=(133, 108, 244), anchor='rm', direction='rtl')
y = 100 + rows * (TH + 80) + 10
extra = [('الغلاف', grab(mp4, 0.05)), ('الختامية · أثناء الكتابة', grab(mp4, O + 2.05)), ('الختامية · النهائية', grab(mp4, O + 3.3))]
cov = Image.open(f'/home/claude/v2m/{n}/BOXMAP_v2_s{n}_bassam_cover.jpg').convert('RGB').crop((0, 240, 1080, 1680))
for i, (lab, im) in enumerate(extra):
    x = 10 + GAP + i * (TW + 40); S.paste(im.resize((TW, TH)), (x, y))
    dr.text((x + TW, y + TH + 26), lab, font=F(24), fill=(133, 108, 244), anchor='rm', direction='rtl')
x = 10 + GAP + 3 * (TW + 40); gc = cov.resize((TW + 80, int((TW + 80) * 1440 / 1080))); S.paste(gc, (x, y + (TH - gc.height) // 2))
dr.text((x + TW + 80, y + TH + 26), 'قص شبكة 3:4 للغلاف', font=F(24), fill=(133, 108, 244), anchor='rm', direction='rtl')
S.save(f'/home/claude/uiv2/final3/review_s{n}_bassam3.jpg', quality=88); print('ok', n, dur)
