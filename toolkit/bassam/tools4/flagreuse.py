# flagreuse.py NN... — قبل logs.py: يحسب آخر ظهور سابق لكل صورة ويحطه بعد التسجيل
import json, sys
sys.path.insert(0, '/home/claude/hf/tools4'); from order import ORDER, pos
p = '/home/claude/uiv2/image_log.json'; d = json.load(open(p))
pre = set(d.get('used_before_rule', []))
for NN in sys.argv[1:]:
    me = pos(NN)
    for x in d['images']:
        if x['video'] != NN: continue
        prev = [(pos(y['video']), str(y['video'])) for y in d['images'] if y['id'] == x['id'] and y['video'] != NN and pos(y['video']) < me]
        if prev:
            x['reused'] = True; x['reused_last'] = max(prev)[1]; x['gap_posts'] = me - max(prev)[0] - 1
        elif x['id'] in pre:
            x['reused'] = True; x['reused_last'] = 'pre35'; x['reused_from_pre35'] = True
d['reuse_rule_gap10'] = 'قرار صاحب المتجر 14/12 4:36 م: الصورة تنعاد بعد 10 منشورات على الأقل في ترتيب النشر (يحل محل شرط 60 لملف الـ60)'
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)
print('ok', sum(1 for x in d['images'] if x['video'] in sys.argv[1:] and x.get('reused')))
