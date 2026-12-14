# -*- coding: utf-8 -*-
# فكرة المقطع: استمارة ما قبل الطلب — ختم «وقف»، أسئلة تنكتب، عدّاد الوزن، عدسة على كرتون مفتوح، وفيديو كراتين بالشمس بالنهاية
NN = 'f50'
FIX = {'شي': 'شيء', 'اختار': 'اختر'}
IDEA = dict(metaphor='استمارة ما قبل الطلب: أربع أسئلة توفر عليك مشاكل', opening='ختم «وقف» ينضرب على كرت صورة كراتين مكدسة على أسود',
            techniques='card+stamp وقف → chat سؤال → card+counter KG → iris → card(human) → duologo+tag → full video',
            palette='black, white chat, purple, navy, paper, dark duo→lav, color footage', media='صور 6 + فيديو 1', human='سطر 5 (رجل بنظارة وكاب يكتب الطلبات على المكتب)', drawing_scene=None)
L = [
 dict(a=0, b=7, key=6, parts=[dict(t='card', bg='black', m=dict(img='6169674', fy=.33, zoom=1.35), card=(150, 600, 780, 700), rot=2, w=dict(kind='stamp', text='وقف', at=6), big=[6, 7], small=[0, 1, 2, 3, 4, 5])]),
 dict(a=8, b=12, key=9, parts=[dict(t='chat', m=dict(img='u:1577703762212-d2ea532f9fc0', mode='color', fx=.42, fy=.38, zoom=1.3), label='سؤال 1', chat=[('s', [8, 9, 10, 11, 12])])]),
 dict(a=13, b=18, key=14, parts=[dict(t='card', bg='purple', m=dict(img='4568698', fy=.6), card=(150, 600, 780, 640), rot=-2, w=dict(kind='counter', n0=0, n1=30, unit='KG', label='وزن المنتج', at=14, dur=0.8, x=110, y=1130), big=[13, 14], small2=[15, 16, 17, 18])]),
 dict(a=19, b=24, key=22, parts=[dict(t='iris', bg='navy', m=dict(img='u:1597276144232-6f56f1a7f2e3'), open_at=22, cy=1100, big=[21, 22, 23], small=[19, 20], small2=[24])]),
 dict(a=25, b=30, key=29, parts=[dict(t='card', bg='paper', m=dict(img='6169642'), card=(150, 620, 780, 760), rot=2, big=[29, 30], small=[25, 26, 27, 28])]),
 dict(a=31, b=39, key=35, parts=[dict(t='duologo', m=dict(img='u:1741655262435-4890ab9918fa'), mode='duod', small=[], logo_word=31),
                                 dict(t='tag', at=32, big=[34, 35], small=[32, 33, 36, 37, 38, 39], label='كراتين بوكس ماب', tags=[('قوية', 34, 'cream'), ('سميكة', 35, 'navy')])]),
 dict(a=40, b=47, key=41, parts=[dict(t='full', m=dict(vid='35569744', ss=1.0), mode='color', zone='top', big=[40, 41], small2=[42, 43, 44, 45, 46, 47])]),
]
COVER = ('فكّر قبل', 'تطلب كراتين', dict(img='6169674', fy=.33, zoom=1.2))
