# order.py — ترتيب النشر وآخر ظهور لكل صورة. avail(NN) يرجع الصور المسموحة (الفرق ≥ 10 منشورات)
import json
OLD = [str(i) for i in range(35, 45)]
F = []
for b in range(1, 11):
    for g in range(0, 6):
        n = g * 10 + b
        F.append(f'f{n:02d}')
ORDER = OLD + F + ['o33', 'o34']
def pos(v):
    v = str(v).replace('_v2', '').replace('_v3', '')
    return ORDER.index(v) if v in ORDER else -1
def last_pos():
    d = json.load(open('/home/claude/uiv2/image_log.json')); L = {}
    for x in d.get('used_before_rule', []): L.setdefault(x, -100)
    for x in d['images']:
        p = pos(x['video']); L[x['id']] = max(L.get(x['id'], -100), p)
    return L
def avail(NN, gap=10):
    p = pos(NN); L = last_pos()
    return {k: v for k, v in L.items() if v <= p - gap - 1}
if __name__ == '__main__':
    import sys
    a = avail(sys.argv[1]); print(len(a))
def check_cfg(path):
    import re
    g = {}; exec(open(path).read(), g); NN = g['NN']; p = pos(NN); L = last_pos(); bad = []; seen = set()
    def norm(u):
        if u.startswith('u:'): return 'unsplash:' + u[2:]
        if u[:1] == 'v' and u[1:].isdigit(): return 'pexels-video:' + u[1:]
        return 'pexels:' + u
    s = open(path).read()
    ids = [norm(m) for m in re.findall(r"img='([^']+)'", s)] + ['pexels-video:' + m for m in re.findall(r"vid='([^']+)'", s)]
    cov = norm(g['COVER'][2]['img'])
    for k in ids:
        if k in seen and k != cov: bad.append(('dup-in-video', k))
        seen.add(k)
        lp = L.get(k)
        if lp is not None and lp > p - 11 and lp != p: bad.append(('too-soon', k, ORDER[lp] if lp >= 0 else 'pre'))
    return NN, bad
def session_check(path, span=15):
    """صور قريبة الرقم (نفس جلسة التصوير غالبًا) ظهرت خلال آخر 10 منشورات"""
    import re
    g = {}; exec(open(path).read(), g); p = pos(g['NN'])
    d = json.load(open('/home/claude/uiv2/image_log.json'))
    recent = [(x['id'], x['video']) for x in d['images'] if 0 <= p - pos(x['video']) - 1 < 10 and pos(x['video']) != p]
    s = open(path).read(); ids = set(re.findall(r"img='(\d+)'", s)) | set(re.findall(r"vid='(\d+)'", s))
    out = []
    for i in ids:
        for rid, rv in recent:
            n = rid.split(':')[-1]
            if n.isdigit() and abs(int(n) - int(i)) <= span: out.append((i, rid, rv))
    return g['NN'], out
