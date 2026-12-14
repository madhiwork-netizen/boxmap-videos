# chk.py out id... (u:xxx | pexels id | v:vid) -> contact sheets via srcsheet
import sys, subprocess
out = sys.argv[1]; ids = sys.argv[2:]
parts = []
for i in ids:
    m = f"dict(vid='{i[2:]}', ss=0.3)" if i.startswith('v:') else f"dict(img='{i}')"
    parts.append(f"dict(a=0,b=0,key=0,parts=[dict(t='x', m={m})])")
cfg = f"NN='chk'\nL=[{','.join(parts)}]\nCOVER=('', '', dict(img='{[i for i in ids if not i.startswith('v:')][0]}'))\n"
open('/tmp/chk/cfg.py', 'w').write(cfg)
print(subprocess.run(['python3', '/home/claude/hf/srcsheet.py', '/tmp/chk/cfg.py', out], capture_output=True, text=True).stdout)
