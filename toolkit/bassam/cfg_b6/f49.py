# -*- coding: utf-8 -*-
# فكرة المقطع: محضر الجرد — كاميرا REC على مستودع، قائمة ✗ للمشاكل، ساعة الجرد تدور، شاشة منقسمة عشوائي/منظم، وفيديو بالنهاية
NN = 'f49'
FIX = {}
IDEA = dict(metaphor='محضر الجرد: كل مشكلة تنسجل والوقت يدور', opening='إطار كاميرا REC بزوايا بيضاء وفلاش فوق صورة مستودع طبليات كراتين',
            techniques='full+REC+flash → checks ✗ → card+clock → split عشوائي/منظم → card(human) → duologo+tag → full video',
            palette='color photo, paper, purple, black, lav, dark duo→lav, color footage', media='صور 7 + فيديو 1', human='سطر 5 (رجل بسماعات وسترة بين رفوف الكراتين)', drawing_scene=None)
L = [
 dict(a=0, b=5, key=2, parts=[dict(t='full', m=dict(img='u:1672552226380-486fe900b322'), mode='color', zone='top', rec=True, flash_at=2, big=[1, 2], small=[0], small2=[3, 4, 5])]),
 dict(a=6, b=12, key=7, parts=[dict(t='checks', bg='paper', cross=True, m=dict(img='6169014'), rows=[[6, 7], [8, 9, 10], [11, 12]], big=[])]),
 dict(a=13, b=18, key=17, parts=[dict(t='card', bg='purple', m=dict(img='5843171'), card=(150, 640, 780, 700), rot=-2, w=dict(kind='clock', r=130, pos=(70, 1240), turns=6), big=[16, 17], small=[13, 14, 15], small2=[18])]),
 dict(a=19, b=24, key=20, parts=[dict(t='split', bg='black', m=[dict(img='7203788', mode='gray'), dict(img='6170410', fx=.36, fy=.85, zoom=2.2, mode='color')], at2=20, labels=('عشوائي', 'منظم'), dim_a=True, big=[19, 20], small2=[21, 22, 23, 24])]),
 dict(a=25, b=31, key=31, parts=[dict(t='card', bg='lav', m=dict(img='6170412', fx=.4), card=(150, 620, 780, 760), rot=2, big=[30, 31], small=[25, 26, 27, 28, 29])]),
 dict(a=32, b=38, key=34, parts=[dict(t='duologo', m=dict(img='u:1609143739217-01b60dad1c67'), mode='duod', small=[32], logo_word=33),
                                 dict(t='tag', at=34, big=[34, 35], small=[36, 37, 38], label='كراتين بوكس ماب', tags=[('سميكة', 34, 'cream'), ('قوية', 35, 'navy')])]),
 dict(a=39, b=45, key=40, parts=[dict(t='full', m=dict(vid='6170320', ss=0.3), mode='color', zone='top', big=[39, 40, 41], small2=[42, 43, 44, 45])]),
]
COVER = ('الجرد صار', 'كابوس؟', dict(img='6169014'))
