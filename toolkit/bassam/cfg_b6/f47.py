# -*- coding: utf-8 -*-
# فكرة المقطع: مقابلة صاحب المستودع — بطاقة «سؤال مهم» تنقلب، مؤشر الوزن فوق الكرتون، شاشة منقسمة «تخاف/ترص»، عدّاد المساحة المستغلة، وفيديو رفوف الكراتين
NN = 'f47'
FIX = {'إنت': 'أنت'}
IDEA = dict(metaphor='مقابلة سريعة مع صاحب المستودع: أسئلة تنكشف إجاباتها بالأرقام', opening='بطاقة «سؤال/مهم» تنقلب على لافندر',
            techniques='tag سؤال → card+gauge وزن → split تخاف/ترص → card+counter % → card(human) → duologo+strip → full video',
            palette='lav, navy, black, paper, lav, dark duo→navy, gray footage', media='صور 7 + فيديو 1', human='سطر 5 (رجل بكاب بني شايل كرتون بالشارع)', drawing_scene=None)
L = [
 dict(a=0, b=4, key=1, parts=[dict(t='tag', big=[0, 1], small=[2, 3, 4], label='للمستودعات', tags=[('سؤال', 0, 'cream'), ('مهم', 1, 'navy')])]),
 dict(a=5, b=10, key=7, parts=[dict(t='card', bg='navy', m=dict(img='5025500'), card=(150, 560, 780, 640), rot=-1, w=dict(kind='gauge', n0=20, n1=90, at=8, label='الوزن فوقه'), big=[6, 7], small=[5], small2=[8, 9, 10])]),
 dict(a=11, b=18, key=15, parts=[dict(t='split', bg='black', m=[dict(img='7203701', mode='gray'), dict(img='5025503', mode='color')], at2=15, labels=('تخاف', 'ترص'), dim_a=True, big=[14, 15], small=[11, 12, 13], small2=[16, 17, 18])]),
 dict(a=19, b=27, key=24, parts=[dict(t='card', bg='paper', m=dict(img='5156696'), card=(150, 600, 780, 640), rot=2, w=dict(kind='counter', n0=0, n1=45, unit='%', label='المساحة المستغلة', at=24, dur=1.0, x=110, y=1130), big=[24, 25], small=[19, 20, 21, 22, 23], small2=[26, 27])]),
 dict(a=28, b=32, key=32, parts=[dict(t='card', bg='lav', m=dict(img='13432243', fx=.4), card=(150, 620, 780, 760), rot=-2, big=[31, 32], small=[28, 29, 30])]),
 dict(a=33, b=38, key=37, parts=[dict(t='duologo', m=dict(img='10834810'), mode='duod', small=[33, 34, 35], logo_word=36),
                                 dict(t='strip', at=37, bg='navy', m=dict(img='10697106'), big=[37, 38])]),
 dict(a=39, b=44, key=43, parts=[dict(t='full', m=dict(vid='6169102', ss=0.3), mode='gray', zone='top', big=[43, 44], small=[39, 40, 41, 42])]),
]
COVER = ('كرتونك يتحمّل', 'اللي فوقه؟', dict(img='5025500'))
