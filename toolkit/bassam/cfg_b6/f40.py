# -*- coding: utf-8 -*-
# فكرة المقطع: السمعة تنبني طلبية طلبية — رف كراتين FRAGILE، جوال فيه عدّاد مشاهدات الإعلان، عدسة على كرتون عند الباب، شاشة منقسمة المنتج/الوصول، وفيديو كراتين بالنهاية
NN = 'f40'
FIX = {'شي': 'شيء'}
IDEA = dict(metaphor='السمعة تنبني طلبية طلبية، مو بعدد مشاهدات الإعلان', opening='لقطة كاملة لكراتين على رف معدني أبيض والكلام فوق',
            techniques='full photo → card phone+counter مشاهدات → iris → split المنتج/الوصول → card(human) → duologo+tag → full video',
            palette='color photo, purple, navy, black, lav, dark duo→lav, color footage', media='صور 7 + فيديو 1', human='سطر 5 (رجل بلحية وجاكيت أسود شايل كرتون عند البوابة)', drawing_scene=None)
L = [
 dict(a=0, b=4, key=2, parts=[dict(t='full', m=dict(img='u:1587293852726-70cdb56c2866'), mode='color', zone='top', big=[2, 3], small=[0, 1], small2=[4])]),
 dict(a=5, b=10, key=10, parts=[dict(t='card', bg='purple', phone=True, m=dict(img='u:1762427354397-854a52e0ded7'), card=(250, 560, 580, 620), rot=0, w=dict(kind='counter', n0=0, n1=12000, unit='', label='مشاهدات الإعلان', at=9, dur=1.0, x=110, y=1100), big=[9, 10], small=[5, 6, 7, 8])]),
 dict(a=11, b=16, key=15, parts=[dict(t='iris', bg='navy', m=dict(img='6347891'), open_at=15, cy=1100, big=[14, 15, 16], small=[11, 12, 13])]),
 dict(a=17, b=22, key=22, parts=[dict(t='split', bg='black', m=[dict(img='4464817', mode='color'), dict(img='u:1758351507026-71ad3645cb43', mode='color')], at2=20, labels=('المنتج', 'الوصول'), big=[20, 21, 22], small=[17, 18, 19])]),
 dict(a=23, b=27, key=23, parts=[dict(t='card', bg='lav', m=dict(img='7844015', fy=.55), card=(150, 620, 780, 760), rot=-2, big=[23, 24], small2=[25, 26, 27])]),
 dict(a=28, b=35, key=30, parts=[dict(t='duologo', m=dict(img='u:1777026321659-64941fb943dd'), mode='duod', small=[28], logo_word=29),
                                 dict(t='tag', at=30, big=[30, 31], small=[32, 33, 34, 35], label='كراتين بوكس ماب', tags=[('قوية', 30, 'cream'), ('سميكة', 31, 'navy')])]),
 dict(a=36, b=43, key=41, parts=[dict(t='full', m=dict(vid='29960101', ss=1.0), mode='color', zone='top', big=[40, 41], small=[36, 37, 38, 39], small2=[42, 43])]),
]
COVER = ('السمعة', 'مو إعلانات', dict(img='6347891'))
