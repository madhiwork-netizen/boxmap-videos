import sys, subprocess, json, glob, os
from PIL import Image
ID = sys.argv[1]
r = subprocess.run(['python3', 'eng.py', 'info', ID], capture_output=True, text=True); line = r.stdout.split('\n')[0].split(' ', 3)
TOTAL = float(line[1]); SC = json.loads(line[3]); VE = TOTAL - 3.8
ts = [round(SC[k] + 0.78 * ((SC[k + 1] if k + 1 < len(SC) else VE) - SC[k]), 2) for k in range(len(SC))]
for f in glob.glob(f'out/{ID}/st_*.png'): os.remove(f)
r = subprocess.run(['python3', 'eng.py', 'still', ID, ','.join(map(str, ts))], capture_output=True, text=True)
if r.returncode: print(ID, 'ERR', r.stderr.strip().split('\n')[-1]); sys.exit(1)
S = Image.new('RGB', (240 * len(ts), 427), 'white')
for i, t in enumerate(ts): S.paste(Image.open(f'out/{ID}/st_{t}.png').resize((240, 427)), (i * 240, 0))
S.save(f'out/{ID}/sheet.jpg', quality=85); print(ID, 'ok')
