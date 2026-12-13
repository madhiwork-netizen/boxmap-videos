import sys, json, subprocess
from PIL import Image, ImageDraw, ImageFont
n = sys.argv[1]; suf = sys.argv[2] if len(sys.argv) > 2 else ''
mp4 = f'/home/claude/uiv2/final3/BOXMAP_{n}_bassam{suf}.mp4'
d = json.load(open(f'/home/claude/hf/bassam4_{n}/timing.json')); LS = d['LS']; O = d['OUT']
F = lambda s: ImageFont.truetype('/home/claude/hf/bm35m/assets/fonts/somar.otf', s)
shots = [('الغلاف', 0.05)]
for k in range(7):
    b = [LS[k]] + d['beats'].get(str(k), []) + [LS[k + 1]]
    for j in range(len(b) - 1):
        shots.append((f'سطر {k+1}{"أبجد"[j] if len(b)>2 else ""} · {d["keys"][k]}', round(b[j] + 0.85 * (b[j + 1] - b[j]), 2)))
shots += [('الختامية', O + 2.2), ('الختامية النهائية', O + 3.4)]
def grab(t):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', mp4, '-frames:v', '1', '/tmp/_g4.png'], check=True)
    return Image.open('/tmp/_g4.png').convert('RGB')
TW, TH = 300, 533; C = 6; rows = (len(shots) + C - 1) // C
S = Image.new('RGB', (C * (TW + 14) + 14, 90 + rows * (TH + 56)), (246, 243, 252)); dr = ImageDraw.Draw(S)
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp4], capture_output=True, text=True).stdout)
dr.text((S.width - 20, 45), f'BOXMAP {n}{suf} · بسام v4 · المدة {dur:.2f} ث', font=F(34), fill=(28, 24, 43), anchor='rm', direction='rtl')
for i, (lab, t) in enumerate(shots):
    x = S.width - (i % C + 1) * (TW + 14); y = 90 + (i // C) * (TH + 56)
    S.paste(grab(t).resize((TW, TH)), (x, y))
    dr.text((x + TW, y + TH + 24), f'{lab} · {t:.2f}ث', font=F(22), fill=(133, 108, 244), anchor='rm', direction='rtl')
out = f'/home/claude/uiv2/final3/review_{n}_bassam{suf}.jpg'; S.save(out, quality=88); print(out, dur)
