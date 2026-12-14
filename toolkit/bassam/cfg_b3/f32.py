# -*- coding: utf-8 -*-
# فكرة المقطع: الكاميرا شغالة REC — العميل يصوّر وينزل، فإطار تصوير وفلاش ومشاهدات تزيد، وكرتون متضرر داخل شاشة الجوال
NN = 'f32'
FIX = {}
IDEA = dict(metaphor='الكاميرا شغالة REC: كل طلب يتصوّر وينتشر بالمشاهدات', opening='إطار كاميرا REC بزوايا بيضاء وفلاش فوق لقطة العميل ماسك جواله',
            techniques='full+REC+flash(human) → card phone → dmg phone+stamp(css) → strip → card+counter views → duologo+tag → full video',
            palette='color photo, purple, navy, black, lav, dark duo→lav, color footage', media='صور 5 + فيديو 1', human='سطر 1 (العميل يصوّر بجواله)')
L = [
 dict(a=0, b=6, key=3, parts=[dict(t='full', m=dict(img='7534794', fx=.52, fy=.5), mode='color', zone='top', rec=True, flash_at=3, z0=1.05, z1=1.0, big=[3, 4], small=[0, 1, 2], small2=[5, 6])]),
 dict(a=7, b=11, key=11, parts=[dict(t='card', bg='purple', phone=True, m=dict(img='9594425', fy=.5), card=(250, 560, 580, 700), rot=0, big=[10, 11], small=[7, 8, 9])]),
 dict(a=12, b=17, key=16, parts=[dict(t='dmg', bg='navy', mode='broken', phone=True, at=16, stamp='تالف', stamp_at=17, cy=760, big=[16, 17], small=[12, 13, 14, 15])]),
 dict(a=18, b=24, key=19, parts=[dict(t='strip', bg='black', m=dict(img='5025512', fx=.45), big=[18, 19], small2=[20, 21, 22, 23, 24])]),
 dict(a=25, b=30, key=25, parts=[dict(t='card', bg='lav', m=dict(img='3861957', fx=.6), card=(150, 600, 780, 560), rot=-2, w=dict(kind='counter', n0=0, n1=18500, unit='مشاهدة', label='', at=27, dur=1.3, x=110, y=1080), big=[25, 26], small2=[27, 28, 29, 30])]),
 dict(a=31, b=39, key=34, parts=[dict(t='duologo', m=dict(img='6407553', fx=.6), mode='duod', small=[31, 32], logo_word=33),
                                 dict(t='tag', at=34, big=[34, 35], small=[36, 37, 38, 39], label='كراتين بوكس ماب', tags=[('قوية', 34, 'cream'), ('سميكة', 35, 'navy')])]),
 dict(a=40, b=46, key=45, parts=[dict(t='full', m=dict(vid='4569914', ss=0.0, rate=.42), mode='color', zone='top', big=[45, 46], small=[40, 41, 42, 43, 44])]),
]
COVER = ('عميلك بيصوّر', 'طلبك', dict(img='7534794', fx=.55, fy=.5))
