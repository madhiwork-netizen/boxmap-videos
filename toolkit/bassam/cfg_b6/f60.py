# -*- coding: utf-8 -*-
# فكرة المقطع: تغيير واحد — بطاقة «شي واحد»، شاشة منقسمة الإيجار/المرتجعات، عدّاد العملاء اللي يرجعون، تفصيلة كرتون تنكشف بالبكسل، وفيديو رفوف بالنهاية
NN = 'f60'
FIX = {'شي': 'شيء'}
IDEA = dict(metaphor='تغيير واحد صغير: الكرتون يحرّك الإيجار والمرتجعات والعملاء', opening='بطاقة «شي واحد» تنقلب على لافندر',
            techniques='tag → split الإيجار/المرتجعات → card+counter % → pixel تفصيلة → card(human) → duologo+tag → full video',
            palette='lav, black, purple, navy, lav, dark duo→lav, gray footage', media='صور 6 + فيديو 1', human='سطر 5 (عامل بطاقية زرقاء يمسح الباركود)', drawing_scene=None)
L = [
 dict(a=0, b=8, key=4, parts=[dict(t='tag', big=[3, 4], small=[0, 1, 2], small2=[5, 6, 7, 8], label='لو تقدر تغيّر', tags=[('شي', 3, 'cream'), ('واحد', 4, 'navy')])]),
 dict(a=9, b=12, key=10, parts=[dict(t='split', bg='black', m=[dict(img='236709', mode='gray'), dict(img='u:1714627798569-b3e36d409c4b', mode='color')], at2=11, labels=('الإيجار', 'المرتجعات'), big=[9, 10], small2=[11, 12])]),
 dict(a=13, b=17, key=16, parts=[dict(t='card', bg='purple', m=dict(img='7362844'), card=(150, 600, 780, 640), rot=2, w=dict(kind='counter', n0=0, n1=70, unit='%', label='عملاء يرجعون', at=16, dur=0.8, x=110, y=1130), big=[16, 17], small=[13, 14, 15])]),
 dict(a=18, b=25, key=22, parts=[dict(t='pixel', bg='navy', m=dict(img='u:1577702313310-f2e3529b3cfd'), mode='color', big=[22, 23, 24, 25], small=[18, 19, 20, 21])]),
 dict(a=26, b=32, key=27, parts=[dict(t='card', bg='lav', m=dict(img='4484153', fx=.5), card=(150, 620, 780, 760), rot=-2, big=[27, 28], small=[26], small2=[29, 30, 31, 32])]),
 dict(a=33, b=39, key=35, parts=[dict(t='duologo', m=dict(img='u:1696764190824-bcdb5c8278d3'), mode='duod', small=[33], logo_word=34),
                                 dict(t='tag', at=35, big=[35, 36], small=[37, 38, 39], label='كراتين بوكس ماب', tags=[('قوية', 35, 'cream'), ('سميكة', 36, 'navy')])]),
 dict(a=40, b=49, key=46, parts=[dict(t='full', m=dict(vid='6169102', ss=0.3), mode='gray', zone='top', big=[45, 46, 47], small=[40, 41, 42, 43, 44], small2=[48, 49])]),
]
COVER = ('غيّر شي', 'واحد بس', dict(img='u:1577702313310-f2e3529b3cfd'))
