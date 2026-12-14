# -*- coding: utf-8 -*-
# فكرة المقطع: تقرير مفتش — كاميرا REC على كومة طبليات عشوائية، قائمة ✗ (مايلة/فوقها/على الطرف)، تنبيه «صداع»، وختم «ضغط»
NN = 'f45'
FIX = {}
IDEA = dict(metaphor='تقرير مفتش التكديس: كل خطأ ينسجّل بعلامة ✗', opening='إطار كاميرا REC بزوايا بيضاء وفلاش فوق صورة طبليات مكدسة بعشوائية',
            techniques='full+REC+flash → checks ✗ → tag صداع → card+stamp → card(human) → duologo+tag → full video',
            palette='color photo, paper, lav, navy, lav, dark duo→lav, color photo', media='صور 5 + فيديو 1', human='سطر 5 (المسؤول: التخزين الصح يحتاج كراتين مناسبة)', drawing_scene=None)
L = [
 dict(a=0, b=4, key=4, parts=[dict(t='full', m=dict(img='34908275'), mode='color', zone='top', rec=True, flash_at=2, big=[3, 4], small=[0, 1, 2])]),
 dict(a=5, b=11, key=6, parts=[dict(t='checks', bg='paper', cross=True, m=dict(img='14674132'), rows=[[5, 6], [7, 8], [9, 10, 11]], big=[])]),
 dict(a=12, b=17, key=16, parts=[dict(t='tag', big=[15, 16, 17], small=[12, 13, 14], label='تنبيه', tags=[('مو تنظيم', 12, 'cream'), ('صداع', 16, 'navy')])]),
 dict(a=18, b=23, key=23, parts=[dict(t='card', bg='navy', m=dict(img='u:1577705987917-e42c8be73e81', fx=.72), card=(150, 600, 780, 700), rot=-2, w=dict(kind='stamp', text='ضغط', at=23), big=[22, 23], small=[18, 19, 20, 21])]),
 dict(a=24, b=29, key=28, parts=[dict(t='card', bg='lav', m=dict(img='4484151', fy=.3), card=(150, 620, 780, 760), rot=2, big=[27, 28, 29], small=[24, 25, 26])]),
 dict(a=30, b=36, key=32, parts=[dict(t='duologo', m=dict(vid='40476050', ss=0.5), mode='duod', small=[30], logo_word=31),
                                 dict(t='tag', at=32, big=[32, 33], small=[34, 35, 36], label='كراتين بوكس ماب', tags=[('قوية', 32, 'cream'), ('سميكة', 33, 'lime'), ('تكديس', 36, 'navy')])]),
 dict(a=37, b=43, key=38, parts=[dict(t='full', m=dict(img='u:1689942010216-dc412bb1e7a9'), mode='color', zone='top', big=[37, 38], small2=[39, 40, 41, 42, 43])]),
]
COVER = ('تكديسك العشوائي', 'صداع!', dict(img='34908275'))
