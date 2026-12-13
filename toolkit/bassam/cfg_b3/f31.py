# -*- coding: utf-8 -*-
# فكرة المقطع: أول نظرة — عدسة دائرية تنفتح على الكرتون عند الباب، ثم شاشة جوال تقييمها ينزل من 4.9 لـ 2.1 بسبب تغليف متضرر
NN = 'f31'
FIX = {'شي': 'شيء'}
IDEA = dict(metaphor='أول نظرة للعميل + تقييم نجوم ينزل على شاشة جوال', opening='دائرة (عدسة) تنفتح على كرتون عند باب على خلفية سوداء',
            techniques='iris → halftone+band → full photo(human) → pixel → phone+stars → full duo video → duologo → sticker → full color',
            palette='black, lav, gray photo, navy, purple, duo, dark duo, lav, color photo', media='صور 9 + فيديو 1', human='سطر 3 (عامل قاعد ينتظر بالمستودع)')
L = [
 dict(a=0, b=7, key=2, parts=[dict(t='iris', bg='black', m=dict(img='6170461', fx=.53, fy=.8, zoom=1.6), open_at=2, cy=1080, big=[2, 3], small=[0, 1], small2=[4, 5, 6, 7])]),
 dict(a=8, b=12, key=8, parts=[dict(t='halftone', bg='lav', m=dict(img='7203698', scale=0.9), big=[8], small2=[9, 10, 11, 12])]),
 dict(a=13, b=20, key=20, parts=[dict(t='full', m=dict(img='4483864', fx=.4, fy=.45), mode='gray', zone='top', big=[13, 14], small2=[15, 16, 17]),
                                 dict(t='pixel', at=18, bg='navy', m=dict(img='27607949', fx=.42, fy=.47, zoom=2.7), big=[19, 20], small=[18])]),
 dict(a=21, b=27, key=25, parts=[dict(t='card', bg='purple', phone=True, m=dict(img='9594426'), card=(250, 560, 580, 620), rot=0, w=dict(kind='stars', at=27), big=[25, 26, 27], small=[21, 22, 23, 24])]),
 dict(a=28, b=33, key=30, parts=[dict(t='full', m=dict(vid='7464140', ss=0.5), mode='duo', zone='center', tbg='dpur', big=[30], small=[28, 29], small2=[31, 32, 33])]),
 dict(a=34, b=41, key=38, parts=[dict(t='duologo', m=dict(img='6590930', fy=.65), mode='duod', small=[34], logo_word=35),
                                 dict(t='sticker', at=36, bg='lav', m=dict(img='4744743', kind='object', fx=.6), big=[37, 38], small=[36], small2=[39, 40, 41], man_w=700)]),
 dict(a=42, b=48, key=47, parts=[dict(t='full', m=dict(img='9594432'), mode='color', zone='top', big=[46, 47], small=[42, 43, 44, 45], small2=[48])]),
]
COVER = ('أول انطباع', 'كرتون!', dict(img='9594432', fy=.55))
