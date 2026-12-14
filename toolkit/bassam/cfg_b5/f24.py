# -*- coding: utf-8 -*-
# فكرة المقطع: لوحة متابعة يومية — صح على المبيعات، عدّاد مرتجعات يطلع، ورقة مرتجع ممزقة، وفي الآخر شاشة منقسمة المرتجعات ↔ المبيعات
NN = 'f24'
FIX = {}
IDEA = dict(metaphor='لوحة متابعة: المبيعات تنراقب والمرتجعات تنسى', opening='قائمة متابعة بعلامة صح «تتابع مبيعاتك يوميا» تحت كرت صورة شاشة رسم بياني على ورق',
            techniques='checks → card+counter → torn+ring → sticker(human) → iris → duologo+tag → split(video+photo)',
            palette='paper, navy, lav, purple, navy, dark duo→lav, black', media='صور 7 + فيديو 1', human='سطر 4 (الموظف: وقت إعادة التغليف)', drawing_scene=None)
L = [
 dict(a=0, b=2, key=1, parts=[dict(t='checks', bg='paper', m=dict(img='3861957'), rows=[[0, 1, 2]], big=[])]),
 dict(a=3, b=8, key=7, parts=[dict(t='card', bg='navy', m=dict(img='u:1721937127582-ed331de95a04'), card=(150, 600, 780, 640), rot=-2, w=dict(kind='counter', n0=0, n1=37, unit='مرتجع', label='هالشهر', at=6, dur=1.0, x=110, y=1130), big=[6, 7, 8], small=[3, 4, 5])]),
 dict(a=9, b=17, key=10, parts=[dict(t='torn', bg='lav', m=dict(img='479454'), big=[10, 11, 12], small=[9], small2=[13, 14, 15, 16, 17], ring=(540, 920, 210))]),
 dict(a=18, b=24, key=20, parts=[dict(t='sticker', bg='purple', m=dict(img='4487598', human_only=True), big=[19, 20], small=[18], small2=[21, 22, 23, 24], man_w=640)]),
 dict(a=25, b=30, key=30, parts=[dict(t='iris', bg='navy', m=dict(img='8382613'), open_at=29, cy=1100, big=[29, 30], small=[25, 26, 27, 28])]),
 dict(a=31, b=39, key=33, parts=[dict(t='duologo', m=dict(img='236705'), mode='duod', small=[31], logo_word=32),
                                 dict(t='tag', at=33, big=[33, 34], small=[35, 36, 37, 38, 39], label='كراتين بوكس ماب', tags=[('سميكة', 33, 'cream'), ('قوية', 34, 'navy')])]),
 dict(a=40, b=45, key=41, parts=[dict(t='split', bg='black', m=[dict(vid='6169984', ss=0.5, mode='gray'), dict(img='28353121', mode='color')], at2=44, labels=('المرتجعات', 'المبيعات'), big=[40, 41], small2=[42, 43, 44, 45])]),
]
COVER = ('المرتجعات', 'تاكل أرباحك', dict(img='8382613'))
