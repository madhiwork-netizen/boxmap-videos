# -*- coding: utf-8 -*-
# فكرة المقطع: جرد آخر السنة — عدّاد خسارة البضاعة الراكدة، عدسة على رفوف المستودع، رزنامة الإيجار تقلّب 12 شهر، شاشة منقسمة مبعثرة/مرصوصة، وبطاقة «تخسر مرتين»
NN = '34'
FIX = {}
IDEA = dict(metaphor='جرد آخر السنة: البضاعة الراكدة تدفع إيجار كل شهر', opening='عدّاد «بضاعة راكدة» بالريال يطلع فوق كرت صورة غرفة مليانة كراتين على بنفسجي',
            techniques='card+counter ريال → iris(video) → card+calflip 12 شهر → split مبعثرة/مرصوصة → tag مرتين → duologo → card(human)',
            palette='purple, black, paper, navy, lav, dark duo, lav', media='صور 6 + فيديو 1', human='سطر 7 (رجل بلحية وطاقية قاعد بالفان بين الكراتين: فضّي المكان)', drawing_scene=None)
L = [
 dict(a=0, b=7, key=5, parts=[dict(t='card', bg='purple', m=dict(img='u:1782405183299-f177ddb3f437'), card=(150, 600, 780, 640), rot=-2, w=dict(kind='counter', n0=0, n1=18000, unit='ريال', label='بضاعة راكدة', at=4, dur=1.0, x=110, y=1130), big=[4, 5, 6, 7], small=[0, 1, 2, 3])]),
 dict(a=8, b=15, key=12, parts=[dict(t='iris', bg='black', m=dict(vid='6169987', ss=0.3), open_at=12, cy=1100, big=[11, 12], small=[8, 9, 10], small2=[13, 14, 15])]),
 dict(a=16, b=25, key=23, parts=[dict(t='card', bg='paper', m=dict(img='4483610'), card=(150, 560, 780, 700), rot=2, w=dict(kind='calflip', days=['1', '3', '6', '9', '12'], at=24, pos=(110, 1120)), big=[22, 23], small=[16, 17, 18, 19, 20, 21], small2=[24, 25])]),
 dict(a=26, b=32, key=31, parts=[dict(t='split', bg='navy', m=[dict(img='7203701', mode='gray'), dict(img='12354555', mode='color')], at2=30, labels=('مبعثرة', 'مرصوصة'), dim_a=True, big=[30, 31, 32], small=[26, 27, 28, 29])]),
 dict(a=33, b=40, key=34, parts=[dict(t='tag', big=[33, 34], small=[35, 36, 37, 38, 39, 40], label='الخسارة', tags=[('ما انباع', 33, 'cream'), ('التخزين', 38, 'navy')])]),
 dict(a=41, b=48, key=47, parts=[dict(t='duologo', m=dict(img='u:1577705998148-6da4f3963bc8', fy=.62, zoom=1.7), mode='duod', small=[41, 42, 43], logo_word=44, small2=[45, 46, 47, 48])]),
 dict(a=49, b=53, key=50, parts=[dict(t='card', bg='lav', m=dict(img='4487517'), card=(150, 620, 780, 760), rot=-2, big=[49, 50], small2=[51, 52, 53])]),
]
COVER = ('بضاعتك تاكل', 'من جيبك', dict(img='u:1782405183299-f177ddb3f437'))
