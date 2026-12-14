# -*- coding: utf-8 -*-
# فكرة المقطع: رفوف مدفوعة وفاضية — رف مهجور ينكشف بالبكسل، ختم «خطر» على الكراتين اللي تحت، مؤشر استفادة ينزل، وعدّاد كيلو للوزن اللي فوق
NN = 'f05'
FIX = {}
IDEA = dict(metaphor='رفوف مدفوعة وفاضية: مؤشر الاستفادة ينزل لأن الكرتون اللي تحت ما يتحمل', opening='رف مهجور فاضي ينكشف ببلوكات بكسل على أسود',
            techniques='pixel → card+stamp → card+gauge ↓ → card(human) → card+counter KG → duologo+tag → full video',
            palette='black, navy, paper, lav, purple, dark duo→lav, color footage', media='صور 6 + فيديو 1', human='سطر 4 (مسؤول المستودع: المشكلة تبدأ من اختيار الكرتون)', drawing_scene=None)
L = [
 dict(a=0, b=6, key=6, parts=[dict(t='pixel', bg='black', m=dict(img='28774510'), mode='color', big=[5, 6], small=[0, 1, 2, 3, 4])]),
 dict(a=7, b=13, key=13, parts=[dict(t='card', bg='navy', m=dict(img='u:1577703762212-d2ea532f9fc0', fx=.42, fy=.38, zoom=1.5), card=(150, 600, 780, 700), rot=2, w=dict(kind='stamp', text='خطر', at=13), big=[12, 13], small=[7, 8, 9, 10, 11])]),
 dict(a=14, b=21, key=20, parts=[dict(t='card', bg='paper', m=dict(vid='40476051', ss=1.0), card=(150, 560, 780, 640), rot=-1, w=dict(kind='gauge', n0=100, n1=40, at=20, label='الاستفادة من الرفوف'), big=[19, 20, 21], small=[14, 15, 16, 17, 18])]),
 dict(a=22, b=27, key=25, parts=[dict(t='card', bg='lav', m=dict(img='4484150', fy=.3), card=(150, 620, 780, 760), rot=2, big=[25, 26, 27], small=[22, 23, 24])]),
 dict(a=28, b=34, key=31, parts=[dict(t='card', bg='purple', m=dict(img='39223826'), card=(150, 600, 780, 640), rot=-2, w=dict(kind='counter', n0=0, n1=120, unit='KG', label='الوزن فوقه', at=31, dur=1.0, x=110, y=1130), big=[30, 31], small=[28, 29], small2=[32, 33, 34])]),
 dict(a=35, b=42, key=38, parts=[dict(t='duologo', m=dict(img='33303545'), mode='duod', small=[35], logo_word=36),
                                 dict(t='tag', at=37, big=[37, 38, 39], small=[40, 41, 42], label='كراتين بوكس ماب', tags=[('قوة', 38, 'cream'), ('سماكة', 39, 'lime'), ('تكديس', 42, 'navy')])]),
 dict(a=43, b=47, key=45, parts=[dict(t='full', m=dict(img='u:1694601618351-dbbbb2b8934f'), mode='color', zone='top', big=[43, 44, 45], small2=[46, 47])]),
]
COVER = ('رفوفك فاضية', 'ليه؟', dict(img='28774510'))
