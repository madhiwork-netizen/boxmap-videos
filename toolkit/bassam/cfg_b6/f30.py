# -*- coding: utf-8 -*-
# فكرة المقطع: المقارنة الكاملة — سؤال باختيارين السعر/التحمل، بطاقة «غالبا»، مؤشر قوة التحمل، قائمة فحص الوزن والتخزين، وفيديو كراتين بالنهاية
NN = 'f30'
FIX = {'شي': 'شيء'}
IDEA = dict(metaphor='المقارنة الكاملة: السعر سطر واحد من فاتورة أطول', opening='كرت سؤال باختيارين «السعر / التحمل» فوق صورة كراتين مكدسة على لافندر',
            techniques='card+quiz → tag غالبا → card+gauge تحمل → checks ✓ → card(human) → duologo+strip → full video',
            palette='lav, lav, navy, paper, paper, dark duo→navy, color footage', media='صور 6 + فيديو 1', human='سطر 5 (رجل بلحية يشيل كرتون في غرفة)', drawing_scene=None)
L = [
 dict(a=0, b=7, key=6, parts=[dict(t='card', bg='lav', m=dict(img='u:1573376670329-0261ea9fde97'), card=(150, 560, 780, 600), rot=1, w=dict(kind='quiz', opts=['التحمل', 'السعر'], at=6), big=[5, 6, 7], small=[0, 1, 2, 3, 4])]),
 dict(a=8, b=9, key=8, parts=[dict(t='tag', big=[8, 9], small=[], label='أغلب التجار', tags=[('السعر؟', 8, 'navy')])]),
 dict(a=10, b=14, key=13, parts=[dict(t='card', bg='navy', m=dict(img='8580789'), card=(150, 560, 780, 640), rot=-1, w=dict(kind='gauge', n0=30, n1=90, at=13, label='قوة التحمل'), big=[13, 14], small=[10, 11, 12])]),
 dict(a=15, b=20, key=17, parts=[dict(t='checks', bg='paper', m=dict(img='u:1736507748808-31bb64ce6fcc', fy=.62), rows=[[15, 16], [17, 18], [19, 20]], big=[])]),
 dict(a=21, b=28, key=26, parts=[dict(t='card', bg='paper', m=dict(img='7218678', fy=.4), card=(150, 620, 780, 760), rot=2, big=[25, 26, 27, 28], small=[21, 22, 23, 24])]),
 dict(a=29, b=34, key=31, parts=[dict(t='duologo', m=dict(vid='36306203', ss=1.0), mode='duod', small=[], logo_word=29),
                                 dict(t='strip', at=30, bg='navy', m=dict(img='1555199'), big=[31, 32], small=[30], small2=[33, 34])]),
 dict(a=35, b=41, key=36, parts=[dict(t='full', m=dict(img='u:1554224155-cfa08c2a758f'), mode='color', zone='top', big=[35, 36, 37], small2=[38, 39, 40, 41])]),
]
COVER = ('لا تقارن', 'بالسعر بس', dict(img='u:1573376670329-0261ea9fde97'))
