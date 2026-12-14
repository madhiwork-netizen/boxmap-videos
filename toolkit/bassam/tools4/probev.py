import subprocess, os, sys, concurrent.futures as cf, json
from PIL import Image, ImageDraw, ImageFont
out=sys.argv[1]; ids=[]
for r in sys.argv[2:]:
    a,b=map(int,r.split('-')); ids+=list(range(a,b+1))
U=set(); d=json.load(open('/home/claude/uiv2/image_log.json')); U|=set(d.get('used_before_rule',[])); U|={x['id'] for x in d['images']}
T=json.load(open('/home/claude/hf/tools4/taken.json'))
ids=[i for i in ids if f'pexels-video:{i}' not in U and f'v:{i}' not in T]
os.makedirs('/tmp/probev',exist_ok=True)
def g(i):
    p=f'/tmp/probev/{i}.jpg'
    if not os.path.exists(p): subprocess.run(['curl','-s','-m','20','-o',p,f'https://images.pexels.com/videos/{i}/pexels-photo-{i}.jpeg?auto=compress&w=300'])
    try: Image.open(p).verify(); return i
    except Exception:
        if os.path.exists(p): os.remove(p)
        return None
with cf.ThreadPoolExecutor(16) as ex: ok=[i for i in ex.map(g,ids) if i]
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14); C=10; TS=180
S=Image.new('RGB',(C*TS,max(1,(len(ok)+C-1)//C)*(TS+18)),'white'); dr=ImageDraw.Draw(S)
for j,i in enumerate(ok):
    im=Image.open(f'/tmp/probev/{i}.jpg').convert('RGB'); im.thumbnail((TS-4,TS-4)); x=(j%C)*TS; y=(j//C)*(TS+18); S.paste(im,(x+2,y+2)); dr.text((x+2,y+TS),str(i),fill='red',font=F)
S.save(out,quality=78); print(out,len(ok))
