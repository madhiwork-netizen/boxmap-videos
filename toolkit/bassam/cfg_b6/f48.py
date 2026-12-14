# -*- coding: utf-8 -*-
# فكرة المقطع: خط سير الطلب المتعطل — خط زمني يتوقف فوق فان، ختم «تأخر»، رسالة مشكلة التجهيز، شاشة منقسمة متضرر/بديل، وفيديو ممر المستودع
NN = 'f48'
FIX = {}
IDEA = dict(metaphor='خط سير الطلب: كل توقف في التجهيز يأخر الشحنة', opening='خط زمني بنقطتين توقف تحت كرت صورة فان مليان كراتين على ورق',
            techniques='card+timeline → card+stamp تأخر → chat(photo) → split متضرر/بديل → card(human) → duologo+tag → full video',
            palette='paper, black, white chat, navy, lav, dark duo→lav, color footage', media='صور 7 + فيديو 1', human='سطر 5 (رجل بتيشيرت أبيض بين أكوام الكراتين)', drawing_scene=None)
L = [
 dict(a=0, b=4, key=4, parts=[dict(t='card', bg='paper', m=dict(img='7843987'), card=(150, 560, 780, 640), rot=-1, w=dict(kind='timeline', pauses=[1, 2]), big=[3, 4], small=[0, 1, 2])]),
 dict(a=5, b=10, key=7, parts=[dict(t='card', bg='black', m=dict(img='6169009'), card=(150, 600, 780, 700), rot=2, w=dict(kind='stamp', text='تأخر', at=7), big=[6, 7], small=[5], small2=[8, 9, 10])]),
 dict(a=11, b=20, key=18, parts=[dict(t='chat', m=dict(img='4498114', mode='color'), label='مشكلة التجهيز', chat=[('s', [11, 12, 13, 14, 15, 16, 17, 18, 19, 20])])]),
 dict(a=21, b=26, key=24, parts=[dict(t='split', bg='navy', m=[dict(img='11781094', mode='gray'), dict(img='4498124', mode='color')], at2=22, labels=('متضرر', 'بديل'), big=[23, 24], small=[21, 22], small2=[25, 26])]),
 dict(a=27, b=33, key=30, parts=[dict(t='card', bg='lav', m=dict(img='7203725'), card=(150, 620, 780, 760), rot=-2, big=[30, 31], small=[27, 28, 29], small2=[32, 33])]),
 dict(a=34, b=41, key=37, parts=[dict(t='duologo', m=dict(img='u:1684695749267-233af13276d0'), mode='duod', small=[], logo_word=34, small2=[35]),
                                 dict(t='tag', at=36, big=[36, 37, 38], small=[39, 40, 41], label='كراتين بوكس ماب', tags=[('كراتين', 36, 'cream'), ('قوية', 37, 'lime'), ('سميكة', 38, 'navy')])]),
 dict(a=42, b=48, key=43, parts=[dict(t='full', m=dict(vid='19896989', ss=0.5), mode='color', zone='top', big=[42, 43, 44], small2=[45, 46, 47, 48])]),
]
COVER = ('طلباتك تتأخر', 'ليه؟', dict(img='7843987'))
