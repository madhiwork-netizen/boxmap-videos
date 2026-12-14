# -*- coding: utf-8 -*-
# فكرة المقطع: رحلة الضغط — عدسة على فان بالطريق، خط زمني تخزين/نقل/تسليم فوق شاحنة، فيديو كراتين مكدسة، مؤشر قوة التغليف، وشارة «جاهزة للرحلة»
NN = 'f20'
FIX = {}
IDEA = dict(metaphor='رحلة الضغط: الشحنة تمر بمراحل وكل مرحلة فيها وزن فوقها', opening='دائرة عدسة تنفتح على لقطة فيديو جوية لمستودعات وشاحنات على أسود',
            techniques='iris → card+timeline مراحل → full video bottom → card+gauge قوة → card(human) → duologo+tag → card+status',
            palette='black, paper, color footage, navy, lav, dark duo→lav, navy', media='صور 6 + فيديو 1', human='سطر 5 (رجل بتيشيرت أخضر وجهه مغطى بكرتونين)', drawing_scene=None)
L = [
 dict(a=0, b=8, key=8, parts=[dict(t='iris', bg='black', m=dict(vid='35746044', ss=1.0), mode='color', open_at=8, cy=1100, big=[7, 8], small=[0, 1, 2, 3, 4, 5, 6])]),
 dict(a=9, b=13, key=12, parts=[dict(t='card', bg='paper', m=dict(img='u:1695222833131-54ee679ae8e5'), card=(150, 560, 780, 640), rot=-1, w=dict(kind='timeline', pauses=[10, 12]), big=[10, 11, 12, 13], small=[9])]),
 dict(a=14, b=20, key=17, parts=[dict(t='full', m=dict(img='10834810'), mode='color', zone='bottom', big=[16, 17, 18], small=[14, 15], small2=[19, 20])]),
 dict(a=21, b=26, key=25, parts=[dict(t='card', bg='navy', m=dict(img='12483334'), card=(150, 560, 780, 640), rot=1, w=dict(kind='gauge', n0=30, n1=95, at=25, label='قوة التغليف'), big=[25, 26], small=[21, 22, 23, 24])]),
 dict(a=27, b=34, key=32, parts=[dict(t='card', bg='lav', m=dict(img='4498126', fy=.4), card=(150, 620, 780, 760), rot=-2, big=[31, 32], small=[27, 28, 29, 30], small2=[33, 34])]),
 dict(a=35, b=43, key=38, parts=[dict(t='duologo', m=dict(img='u:1689942010216-dc412bb1e7a9'), mode='duod', small=[], logo_word=35),
                                 dict(t='tag', at=36, big=[38, 39], small=[36, 37, 40, 41, 42, 43], label='كراتين بوكس ماب', tags=[('قوية', 38, 'cream'), ('سميكة', 39, 'navy')])]),
 dict(a=44, b=50, key=46, parts=[dict(t='card', bg='navy', m=dict(img='u:1565793298595-6a879b1d9492'), card=(150, 620, 780, 700), rot=2, w=dict(kind='status', text='جاهزة للرحلة', at=46), big=[44, 45, 46], small2=[47, 48, 49, 50])]),
]
COVER = ('شحنتك تنضغط', 'بالطريق', dict(img='10834810'))
