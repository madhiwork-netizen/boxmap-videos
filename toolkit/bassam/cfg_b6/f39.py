# -*- coding: utf-8 -*-
# فكرة المقطع: العميل اللي اختفى — كرتون عند الباب يختفي ببلوكات بكسل، عدّاد فرق السعر، عدسة على كراتين عند البيت، تقييم ينكتب، وفيديو رفوف
NN = 'f39'
FIX = {}
IDEA = dict(metaphor='العميل اللي اختفى: مو السعر، الانطباع عند الاستلام', opening='مستودع فاضي ينكشف ويختفي ببلوكات بكسل على أسود',
            techniques='pixel → card+counter فرق السعر → iris → chat تقييم → card(human) → duologo+tag → full video',
            palette='black, purple, navy, white chat, paper, dark duo→lav, gray footage', media='صور 6 + فيديو 1', human='سطر 5 (رجل بكاب أسود وتيشيرت أبيض شايل كراتين)', drawing_scene=None)
L = [
 dict(a=0, b=4, key=4, parts=[dict(t='pixel', bg='black', m=dict(img='6028170'), mode='color', big=[3, 4], small=[0, 1, 2])]),
 dict(a=5, b=10, key=9, parts=[dict(t='card', bg='purple', m=dict(img='5482134'), card=(150, 600, 780, 640), rot=2, w=dict(kind='counter', n0=0, n1=5, unit='ريال', label='فرق السعر', at=9, dur=0.8, x=110, y=1130), big=[9, 10], small=[5, 6, 7, 8])]),
 dict(a=11, b=16, key=15, parts=[dict(t='iris', bg='navy', m=dict(img='u:1638847868668-a05a2f69622f'), open_at=15, cy=1100, big=[15, 16], small=[11, 12, 13, 14])]),
 dict(a=17, b=24, key=22, parts=[dict(t='chat', m=dict(img='7843978', mode='color'), label='تقييم العميل', chat=[('s', [17, 18, 19, 20, 21, 22, 23, 24])])]),
 dict(a=25, b=32, key=28, parts=[dict(t='card', bg='paper', m=dict(img='5025497'), card=(150, 620, 780, 760), rot=-2, big=[27, 28], small=[25, 26], small2=[29, 30, 31, 32])]),
 dict(a=33, b=40, key=39, parts=[dict(t='duologo', m=dict(img='15086618'), mode='duod', small=[], logo_word=33, small2=[34]),
                                 dict(t='tag', at=35, big=[39, 40], small=[35, 36, 37, 38], label='كراتين بوكس ماب', tags=[('قوية', 39, 'cream'), ('سميكة', 40, 'navy')])]),
 dict(a=41, b=47, key=46, parts=[dict(t='full', m=dict(vid='31635295', ss=1.0), mode='gray', zone='top', big=[45, 46, 47], small=[41, 42, 43, 44])]),
]
COVER = ('اشترى مرة', 'واختفى!', dict(img='6028170'))
