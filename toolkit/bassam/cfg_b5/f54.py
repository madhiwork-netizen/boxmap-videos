# -*- coding: utf-8 -*-
# فكرة المقطع: مسابقة التاجر — شريط وقت يعدّ للسؤال، بطاقة تتقلّب بين الشكل والسعر وقوة التحمل، مؤشر قوة يرتفع، والختام تعليق ينكتب كأنه جواب المشاهد
NN = 'f54'
FIX = {'شي': 'شيء'}
IDEA = dict(metaphor='مسابقة التاجر: الخيارات تتقلّب والجواب قوة التحمل', opening='شريط وقت يمشي ويوقف تحت كرت صورة مستودع فاضي (عدّ تنازلي للسؤال) على ورق',
            techniques='card+timeline → tag خيارات → full photo(human) → card+gauge → pixel → duologo+tag → chat(video)',
            palette='paper, lav, gray photo, navy, black, dark duo→lav, off-white chat', media='صور 5 + فيديو 1', human='سطر 3 (مندوب بتيشيرت DELIVERY شايل كرتون كبير)', drawing_scene=None)
L = [
 dict(a=0, b=7, key=3, parts=[dict(t='card', bg='paper', m=dict(img='u:1771530789155-b1f03fbf82b5'), card=(150, 560, 780, 640), rot=-1, w=dict(kind='timeline', pauses=[2, 6]), big=[2, 3], small=[0, 1], small2=[4, 5, 6, 7])]),
 dict(a=8, b=12, key=11, parts=[dict(t='tag', big=[11, 12], small=[8, 9, 10], label='وش أهم شي؟', tags=[('الشكل؟', 8, 'cream'), ('السعر؟', 9, 'lime'), ('التحمل', 11, 'navy')])]),
 dict(a=13, b=19, key=16, parts=[dict(t='full', m=dict(img='6868184', fx=.5, fy=.4), mode='gray', zone='bottom', big=[15, 16], small=[13, 14], small2=[17, 18, 19])]),
 dict(a=20, b=24, key=23, parts=[dict(t='card', bg='navy', m=dict(img='u:1758351507026-71ad3645cb43'), card=(150, 560, 780, 640), w=dict(kind='gauge', n0=40, n1=100, at=23, label='قوة التحمل'), big=[23, 24], small=[20, 21, 22])]),
 dict(a=25, b=29, key=28, parts=[dict(t='pixel', bg='black', m=dict(img='u:1786306781460-3d2171115b5d'), big=[27, 28], small=[25, 26], small2=[29])]),
 dict(a=30, b=36, key=33, parts=[dict(t='duologo', m=dict(img='9769974'), mode='duod', small=[], logo_word=30, small2=[31]),
                                 dict(t='tag', at=32, big=[32, 33, 34], small=[35, 36], label='كراتين بوكس ماب', tags=[('قوية', 33, 'cream'), ('سميكة', 34, 'lime'), ('تكديس', 36, 'navy')])]),
 dict(a=37, b=41, key=40, parts=[dict(t='chat', m=dict(img='u:1707157284454-553ef0a4ed0d', mode='color'), label='تعليقك', chat=[('s', [37, 38, 39, 40, 41])])]),
]
COVER = ('وش أهم شي', 'بالكرتون؟', dict(img='u:1758351507026-71ad3645cb43'))
