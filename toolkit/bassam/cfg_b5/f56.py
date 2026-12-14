# -*- coding: utf-8 -*-
# فكرة المقطع: قبل وبعد — عدسة على كراج فوضوي «قبل»، ختم «مزدحمة»، بطاقة «بعد» تنقلب، جدار مرتب بتكديس رأسي، ومؤشر قوة التحمل
NN = 'f56'
FIX = {}
IDEA = dict(metaphor='قبل وبعد: فوضى أرضية ← تكديس رأسي مرتب', opening='دائرة عدسة تنفتح على كراج فوضوي بالأبيض والأسود على أسود',
            techniques='iris قبل → card+stamp → tag بعد → full photo → sticker(human) → card+gauge(aerial) → duologo(aerial)',
            palette='black, navy, lav, color photo, purple, navy, dark duo', media='صور 3 + فيديو 2', human='سطر 5 (العامل: الفرق مو بس في الترتيب)', drawing_scene=None)
L = [
 dict(a=0, b=3, key=2, parts=[dict(t='iris', bg='black', m=dict(img='u:1635108198854-26645ffe6714'), mode='gray', open_at=2, cy=1100, big=[2, 3], small=[0, 1])]),
 dict(a=4, b=8, key=8, parts=[dict(t='card', bg='navy', m=dict(img='4568695', fx=.62, fy=.72, zoom=1.45), card=(150, 600, 780, 640), rot=2, w=dict(kind='stamp', text='مزدحمة', at=8), big=[7, 8], small=[4, 5, 6])]),
 dict(a=9, b=12, key=11, parts=[dict(t='tag', big=[10, 11, 12], small=[9], label='والحين', tags=[('بعد', 11, 'navy')])]),
 dict(a=13, b=17, key=14, parts=[dict(t='full', m=dict(img='u:1727823065187-7b11ee08c1d8'), mode='color', zone='bottom', big=[13, 14], small2=[15, 16, 17])]),
 dict(a=18, b=23, key=18, parts=[dict(t='sticker', bg='purple', m=dict(img='4483943', human_only=True), big=[18], small2=[19, 20, 21, 22, 23], man_w=640)]),
 dict(a=24, b=30, key=26, parts=[dict(t='card', bg='navy', m=dict(vid='36332118', ss=2.0), card=(150, 560, 780, 640), w=dict(kind='gauge', n0=40, n1=95, at=27, label='قوة التحمل'), big=[25, 26, 27], small=[24], small2=[28, 29, 30])]),
 dict(a=31, b=37, key=34, parts=[dict(t='duologo', m=dict(vid='37703922', ss=2.0), mode='duod', small=[], logo_word=31, small2=[32, 33, 34, 35, 36, 37])]),
]
COVER = ('قبل وبعد', 'الترتيب', dict(img='u:1635108198854-26645ffe6714'))
