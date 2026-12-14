# -*- coding: utf-8 -*-
# فكرة المقطع: الشكل مقابل الحقيقة — كومة مرتبة بالشمس، شاشة منقسمة الشكل/الحقيقة، سؤال عشوائي أو مدروس، مؤشر الضغط، وختم «سليم» بالنهاية
NN = 'f09'
FIX = {}
IDEA = dict(metaphor='الشكل مقابل الحقيقة: المرتّب مو دايم يتحمّل', opening='لقطة كاملة لكراتين مكدسة جنب شباك والكلام تحت',
            techniques='full photo bottom → split الشكل/الحقيقة → card+quiz → card+gauge ضغط → card(human) → duologo(video) → card+stamp سليم',
            palette='color photo, navy, lav, navy, paper, dark duo, black', media='صور 6 + فيديو 1', human='سطر 5 (رجل بكاب أسود يكتب على كرتون)', drawing_scene=None)
L = [
 dict(a=0, b=4, key=2, parts=[dict(t='full', m=dict(img='u:1773625706534-4cfa0e74f229'), mode='color', zone='bottom', big=[1, 2], small=[0], small2=[3, 4])]),
 dict(a=5, b=10, key=6, parts=[dict(t='split', bg='navy', m=[dict(img='4498118', mode='color'), dict(img='7363092', mode='gray')], at2=8, labels=('الشكل', 'الحقيقة'), big=[5, 6], small2=[7, 8, 9, 10])]),
 dict(a=11, b=17, key=15, parts=[dict(t='card', bg='lav', m=dict(img='4569338', fx=.7), card=(150, 560, 780, 600), rot=1, w=dict(kind='quiz', opts=['مدروس', 'عشوائي'], at=15), big=[14, 15], small=[11, 12, 13], small2=[16, 17])]),
 dict(a=18, b=25, key=23, parts=[dict(t='card', bg='navy', m=dict(img='12354555'), card=(150, 560, 780, 640), rot=-1, w=dict(kind='gauge', n0=20, n1=95, at=23, label='الضغط على اللي تحت'), big=[22, 23], small=[18, 19, 20, 21], small2=[24, 25])]),
 dict(a=26, b=31, key=28, parts=[dict(t='card', bg='paper', m=dict(img='5025666', fx=.45), card=(150, 620, 780, 760), rot=2, big=[28, 29], small=[26, 27], small2=[30, 31])]),
 dict(a=32, b=36, key=35, parts=[dict(t='duologo', m=dict(vid='4553294', ss=0.3), mode='duo', small=[32, 33, 34, 35], logo_word=36)]),
 dict(a=37, b=42, key=42, parts=[dict(t='card', bg='black', m=dict(img='u:1782405183299-f177ddb3f437'), card=(150, 600, 780, 700), rot=-2, w=dict(kind='stamp', text='سليم', at=42), big=[41, 42], small=[37, 38, 39, 40])]),
]
COVER = ('مرتّبة بس', 'ما تتحمّل؟', dict(img='u:1773625706534-4cfa0e74f229'))
