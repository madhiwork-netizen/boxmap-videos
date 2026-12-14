# -*- coding: utf-8 -*-
# فكرة المقطع: دفتر نصايح التاجر الجديد — كرتون مفتوح ينكشف بالبكسل، شاشة منقسمة التسويق/التخزين، مؤشر «من رأس مالك»، كومة كراتين بحافة ممزقة، وفيديو تحميل الفان
NN = 'f58'
FIX = {'اختار': 'اختر'}
IDEA = dict(metaphor='دفتر نصايح التاجر الجديد: المخزون رأس مالك', opening='كرتون مفتوح من فوق ينكشف ببلوكات بكسل على أسود',
            techniques='pixel → split تسويق/تخزين → card+gauge رأس المال → torn+ring → card video(human) → duologo+tag → full video',
            palette='black, navy, navy, lav, lav, dark duo→lav, color footage', media='صور 5 + فيديو 2', human='سطر 5 (فيديو رجل من ظهره يشيل كرتون للفان)', drawing_scene=None)
L = [
 dict(a=0, b=5, key=5, parts=[dict(t='pixel', bg='black', m=dict(img='u:1573376671258-62ee7b68c853'), mode='color', big=[4, 5], small=[0, 1, 2, 3])]),
 dict(a=6, b=12, key=12, parts=[dict(t='split', bg='navy', m=[dict(img='577210', mode='gray'), dict(img='6169055', mode='color')], at2=11, labels=('التسويق', 'التخزين'), dim_a=True, big=[11, 12], small=[6, 7, 8, 9, 10])]),
 dict(a=13, b=19, key=19, parts=[dict(t='card', bg='navy', m=dict(img='7217904'), card=(150, 560, 780, 640), rot=-1, w=dict(kind='gauge', n0=10, n1=60, at=17, label='من رأس مالك'), big=[18, 19], small=[13, 14, 15, 16, 17])]),
 dict(a=20, b=26, key=24, parts=[dict(t='torn', bg='lav', m=dict(img='7203702'), big=[23, 24], small=[20, 21, 22], small2=[25, 26], ring=(540, 900, 210))]),
 dict(a=27, b=31, key=29, parts=[dict(t='card', bg='lav', m=dict(vid='6170609', ss=0.5, mode='color'), mode='color', card=(150, 620, 780, 760), rot=-2, big=[28, 29], small=[27], small2=[30, 31])]),
 dict(a=32, b=39, key=35, parts=[dict(t='duologo', m=dict(img='u:1782948603191-065fb15e2e8e'), mode='duod', small=[], logo_word=32, small2=[33]),
                                 dict(t='tag', at=34, big=[35, 36], small=[34, 37, 38, 39], label='كراتين بوكس ماب', tags=[('قوية', 35, 'cream'), ('سميكة', 36, 'navy')])]),
 dict(a=40, b=45, key=40, parts=[dict(t='full', m=dict(vid='5054381', ss=0.3), mode='color', zone='top', big=[40, 41, 42], small2=[43, 44, 45])]),
]
COVER = ('نصيحة لكل', 'تاجر جديد', dict(img='u:1573376671258-62ee7b68c853'))
