# logs.py NN:cfg[:suffix] ...  — يسجل صور المقطع (من timing.json) والفكرة
import json, sys, re, datetime
IL = '/home/claude/uiv2/image_log.json'; DL = '/home/claude/uiv2/idea_log.json'
il = json.load(open(IL)); dl = json.load(open(DL))
def norm(u):
    if u.startswith('v:'): return 'pexels-video:' + u[2:]
    if u[:1] == 'v' and u[1:].isdigit(): return 'pexels-video:' + u[1:]
    if u.startswith('u:'): return 'unsplash:' + u[2:]
    return 'pexels:' + u
for job in sys.argv[1:]:
    NN, cfg, *suf = job.split(':'); suf = suf[0] if suf else ''
    tag = NN + suf
    g = {}; exec(open(cfg).read(), g)
    used = json.load(open(f'/home/claude/hf/bassam4_{NN}/timing.json'))['used']
    il['images'] = [x for x in il['images'] if x.get('video') != tag]
    seen = []
    for u in used:
        k = norm(u)
        if k in seen: continue
        seen.append(k)
        il['images'].append({'id': k, 'video': tag, 'use': 'مشهد/غلاف', 'note': 'بسام v4 — قرار 14 ديسمبر (صور حقيقية فقط)'})
    I = dict(g['IDEA']); idea = open(cfg).read().split('\n')[1].lstrip('# ').replace('فكرة المقطع: ', '')
    dl['ideas'] = [x for x in dl['ideas'] if x.get('video') != tag]
    dl['ideas'].append(dict(video=tag, date=str(datetime.date.today()), idea=idea, **I))
    print(tag, len(seen), 'images')
json.dump(il, open(IL, 'w'), ensure_ascii=False, indent=1)
json.dump(dl, open(DL, 'w'), ensure_ascii=False, indent=1)
