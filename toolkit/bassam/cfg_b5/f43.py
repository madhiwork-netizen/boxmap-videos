# -*- coding: utf-8 -*-
# فكرة المقطع: مقياس ضغط الموسم — مؤشر هادي وقت الطلبات العادية، ثم بكسلات وعامل يركض، ختم «ضعيفة» على الكراتين، وعدسة على رزنامة يوم 1
NN = 'f43'
FIX = {'شي': 'شيء'}
IDEA = dict(metaphor='مقياس ضغط الموسم: كل شي تمام لين يجي الضغط', opening='مؤشر ضغط هادي (10→30%) تحت كرت صورة مستودع مرتب على لافندر',
            techniques='card+gauge → pixel → full video(human) → card+stamp → iris → duologo+tag → full photo',
            palette='lav, black, gray footage, black, navy, dark duo→lav, color photo', media='صور 6 + فيديو 1', human='سطر 3 (عامل يشيل كرتون: التجهيز يصير أسرع)', drawing_scene=None)
L = [
 dict(a=0, b=6, key=6, parts=[dict(t='card', bg='lav', m=dict(vid='4553195', ss=0.0), card=(150, 560, 780, 640), rot=-1, w=dict(kind='gauge', n0=10, n1=30, at=5, label='ضغط الطلبات'), big=[5, 6], small=[0, 1, 2, 3, 4])]),
 dict(a=7, b=12, key=11, parts=[dict(t='pixel', bg='black', m=dict(img='30341205'), big=[10, 11], small=[7, 8, 9], small2=[12])]),
 dict(a=13, b=19, key=19, parts=[dict(t='full', m=dict(vid='4293550', ss=1.0), mode='gray', zone='top', big=[18, 19], small=[13, 14, 15, 16, 17])]),
 dict(a=20, b=24, key=24, parts=[dict(t='card', bg='black', m=dict(img='5775103'), card=(150, 600, 780, 700), rot=2, w=dict(kind='stamp', text='ضعيفة', at=24), big=[23, 24], small=[20, 21, 22])]),
 dict(a=25, b=30, key=27, parts=[dict(t='iris', bg='navy', m=dict(img='u:1611988615248-5d4f0b9ac31e'), open_at=27, cy=1100, big=[27], small=[25, 26], small2=[28, 29, 30])]),
 dict(a=31, b=38, key=34, parts=[dict(t='duologo', m=dict(img='4487364'), mode='duod', small=[], logo_word=31, small2=[32]),
                                 dict(t='tag', at=33, big=[33, 34], small=[35, 36, 37, 38], label='كراتين بوكس ماب', tags=[('سميكة', 34, 'cream'), ('قوية', 35, 'lime'), ('أوزان', 37, 'navy')])]),
 dict(a=39, b=43, key=40, parts=[dict(t='full', m=dict(img='18395054'), mode='color', zone='top', big=[39, 40], small2=[41, 42, 43])]),
]
COVER = ('الضغط يكشف', 'الكرتون', dict(img='v4553195'))
