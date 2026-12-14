# يجمع كل الصور من cfg_b5 ويكشف التكرار بين المقاطع ومع image_log، ويحدّث taken.json
import re, glob, json, collections
def norm(u):
    if u.startswith('u:'): return 'unsplash:' + u[2:]
    return 'pexels:' + u
use = collections.defaultdict(set)
for f in sorted(glob.glob('/home/claude/hf/cfg_b5/*.py') + glob.glob('/home/claude/hf/cfg_b6/*.py')):
    s = open(f).read(); nn = re.search(r"NN = '(f\d+)'", s).group(1) + ('_v2' if '_v2' in f else '')
    for m in re.finditer(r"img='([^']+)'", s): use[norm(m.group(1))].add(nn)
    for m in re.finditer(r"vid='([^']+)'", s): use['pexels-video:' + m.group(1)].add(nn)
il = json.load(open('/home/claude/uiv2/image_log.json')); logged = collections.defaultdict(set)
for x in il['images']: logged[x['id']].add(str(x['video']))
for x in il.get('used_before_rule', []): logged[x].add('old')
bad = 0
for k, v in use.items():
    if len(v) > 1: print('DUP between videos', k, v); bad += 1
    other = logged.get(k, set()) - v
    if other: print('IN LOG', k, v, other); bad += 1
json.dump(sorted(k.replace('pexels-video:', 'v:') for k in use), open('/home/claude/hf/tools4/taken.json', 'w'))
print('checked', len(use), 'bad', bad)
