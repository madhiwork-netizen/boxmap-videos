import sys, os, subprocess, concurrent.futures as cf
from PIL import Image, ImageDraw, ImageFont
ids = sys.argv[2:]; out = sys.argv[1]; FR = [0.04,0.17,0.3,0.43,0.56,0.69,0.82,0.95]; os.makedirs('/tmp/vd', exist_ok=True)
def get(v):
    p = f'/tmp/vd/c_{v}.mp4'
    if not os.path.exists(p) or os.path.getsize(p) < 10000:
        subprocess.run(['curl', '-sL', '-m', '180', '-o', p, f'https://www.pexels.com/download/video/{v}/'])
    try:
        d = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
    except Exception: return v, []
    fr = []
    for j, f in enumerate(FR):
        q = f'/tmp/vd/f_{v}_{j}.jpg'
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(d*f),'-i',p,'-frames:v','1','-vf','scale=360:-2',q])
        fr.append(q)
    return v, fr, d
with cf.ThreadPoolExecutor(4) as ex: R = list(ex.map(get, ids))
TW = 240; S = Image.new('RGB', (8*TW, len(R)*240), 'white'); d = ImageDraw.Draw(S); F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18)
for i, r in enumerate(R):
    for j, q in enumerate(r[1]):
        try: im = Image.open(q); im.thumbnail((TW-4, 210)); S.paste(im, (j*TW+2, i*240+2))
        except Exception: pass
    d.text((4, i*240+214), f'{r[0]}  {r[2] if len(r)>2 else 0:.1f}s', fill='red', font=F)
S.save(out, quality=80); print(out)
