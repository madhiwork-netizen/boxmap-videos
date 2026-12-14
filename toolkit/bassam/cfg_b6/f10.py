# -*- coding: utf-8 -*-
# فكرة المقطع: البعد الثالث — ممر رفوف عالي، شاشة منقسمة الأرض/فوق، مؤشر المساحة الأرضية المستهلكة، كومة كراتين بحافة ممزقة، وفيديو غرفة كراتين
NN = 'f10'
FIX = {}
IDEA = dict(metaphor='البعد الثالث: المستودع له ارتفاع مو بس أرض', opening='لقطة كاملة لممر رفوف عالي والكلام فوق',
            techniques='full photo top → split الأرض/فوق → card+gauge → torn+ring → card(human) → duologo+tag → full video',
            palette='color photo, black, navy, lav, paper, dark duo→lav, color footage', media='صور 6 + فيديو 1', human='سطر 5 (رجل بكاب بني شايل كرتون بالشارع)', drawing_scene=None)
L = [
 dict(a=0, b=8, key=8, parts=[dict(t='full', m=dict(img='u:1770910278198-eed8b040554b'), mode='color', zone='top', big=[7, 8], small=[0, 1, 2, 3, 4, 5, 6])]),
 dict(a=9, b=12, key=12, parts=[dict(t='split', bg='black', m=[dict(img='u:1624137527136-66e631bdaa0e', mode='gray'), dict(img='5156696', mode='color')], at2=12, labels=('الأرض', 'فوق'), dim_a=True, big=[11, 12], small=[9, 10])]),
 dict(a=13, b=19, key=16, parts=[dict(t='card', bg='navy', m=dict(img='16955622', fy=.7), card=(150, 560, 780, 640), rot=-1, w=dict(kind='gauge', n0=30, n1=90, at=17, label='الأرض المستهلكة'), big=[15, 16, 17], small=[13, 14], small2=[18, 19])]),
 dict(a=20, b=26, key=26, parts=[dict(t='torn', bg='lav', m=dict(img='u:1783700697522-fb6c760dae82'), big=[25, 26], small=[20, 21, 22, 23, 24], ring=(540, 900, 210))]),
 dict(a=27, b=31, key=30, parts=[dict(t='card', bg='paper', m=dict(img='13432243', fx=.4), card=(150, 620, 780, 760), rot=-2, big=[29, 30, 31], small=[27, 28])]),
 dict(a=32, b=39, key=39, parts=[dict(t='duologo', m=dict(img='10697106'), mode='duod', small=[32], logo_word=33),
                                 dict(t='tag', at=34, big=[37, 38, 39], small=[34, 35, 36], label='كراتين بوكس ماب', tags=[('ترص', 37, 'cream'), ('رأسي', 39, 'navy')])]),
 dict(a=40, b=46, key=45, parts=[dict(t='full', m=dict(vid='4569914', ss=1.0), mode='color', zone='top', big=[44, 45, 46], small=[40, 41, 42, 43])]),
]
COVER = ('المساحة', 'اللي فوقك', dict(img='5156696'))
