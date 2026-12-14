# -*- coding: utf-8 -*-
# فكرة المقطع: ميزان المقارنة — عدسة على غرفة كراتين (فيديو)، شاشة منقسمة كرتون/مرتجع، فاتورة المرتجع، عدّاد التكلفة، وسؤال أخير للمشاهد
NN = 'f57'
FIX = {}
IDEA = dict(metaphor='ميزان المقارنة: سعر الكرتون مقابل فاتورة المرتجع', opening='دائرة عدسة تنفتح على لقطة فيديو غرفة كراتين بشمس الشباك على أسود',
            techniques='iris(video) → split كرتون/مرتجع → receipt مرتجع → card+counter ريال → card(human) → duologo+tag → card+quiz',
            palette='black, navy, dark photo+paper, purple, paper, dark duo→lav, lav', media='صور 7 + فيديو 1', human='سطر 5 (شخص شايل كرتون كبير يغطيه — تبان الرجلين بس)', drawing_scene=None)
L = [
 dict(a=0, b=3, key=2, parts=[dict(t='iris', bg='black', m=dict(vid='4553292', ss=0.3), open_at=2, cy=1100, big=[2, 3], small=[0, 1])]),
 dict(a=4, b=10, key=9, parts=[dict(t='split', bg='navy', m=[dict(img='7362844', mode='color'), dict(img='7363116', mode='gray')], at2=8, labels=('كرتون', 'مرتجع'), big=[8, 9, 10], small=[4, 5, 6, 7])]),
 dict(a=11, b=15, key=13, parts=[dict(t='receipt', m=dict(img='7111490'), small=[], head='تكلفة المرتجع', total_label='المجموع', total='+ 215',
                                      rows=[([11, 12], '+ 35'), ([13], '+ 120'), ([14, 15], '+ 60')])]),
 dict(a=16, b=20, key=20, parts=[dict(t='card', bg='purple', m=dict(img='5466798'), card=(150, 600, 780, 640), rot=-2, w=dict(kind='counter', n0=0, n1=215, unit='ريال', label='تكلفة الطلبية', at=19, dur=0.9, x=110, y=1130), big=[19, 20], small=[16, 17, 18])]),
 dict(a=21, b=27, key=26, parts=[dict(t='card', bg='paper', m=dict(img='4569857', fy=.55), card=(150, 620, 780, 760), rot=2, big=[25, 26, 27], small=[21, 22, 23, 24])]),
 dict(a=28, b=35, key=34, parts=[dict(t='duologo', m=dict(img='7464685'), mode='duod', small=[28], logo_word=29),
                                 dict(t='tag', at=30, big=[33, 34, 35], small=[30, 31, 32], label='كراتين بوكس ماب', tags=[('قوية', 30, 'cream'), ('سميكة', 31, 'lime'), ('تلف أقل', 34, 'navy')])]),
 dict(a=36, b=39, key=38, parts=[dict(t='card', bg='lav', m=dict(img='4744757'), card=(150, 560, 780, 600), w=dict(kind='quiz', opts=['المرتجع', 'الكرتون'], at=37), big=[37, 38, 39], small=[36])]),
]
COVER = ('الكرتون أغلى', 'ولا المرتجع؟', dict(img='7362844'))
