# -*- coding: utf-8 -*-
# فكرة المقطع: تقييم التجربة الكاملة — لقطة «FRAGILE» قريبة كأنها منتج ممتاز، سعر ↔ سرعة، تفصيلة صغيرة بالنقاط، وختم «متضرر» يخرب كل شي
NN = 'f34'
FIX = {}
IDEA = dict(metaphor='تقييم التجربة الكاملة: كل شي ممتاز إلا تفصيلة الكرتون', opening='لقطة فيديو كاملة قريبة لملصق FRAGILE والعنوان «ممتاز جدا» بالنص على بنفسجي غامق',
            techniques='full video duo → split سعر/سرعة → torn → card+stamp(video) → card(human) → duologo+tag → full photo',
            palette='duo footage, black, lav, black, paper, dark duo→lav, color photo', media='صور 6 + فيديو 2', human='سطر 5 (رجل بلحية يشيل كرتون OFFICE في غرفة)', drawing_scene=None)
L = [
 dict(a=0, b=4, key=3, parts=[dict(t='full', m=dict(vid='6170321', ss=0.2), mode='duo', zone='center', tbg='dpur', big=[3, 4], small=[0, 1, 2])]),
 dict(a=5, b=8, key=6, parts=[dict(t='split', bg='black', m=[dict(img='u:1783099779469-5b02ae272c09', mode='color'), dict(img='u:1695222833131-54ee679ae8e5', mode='color')], at2=7, labels=('السعر', 'السرعة'), big=[6, 7, 8], small=[5])]),
 dict(a=9, b=14, key=11, parts=[dict(t='torn', bg='lav', m=dict(img='u:1783700697522-fb6c760dae82'), big=[11, 12], small=[9, 10], small2=[13, 14], ring=(540, 900, 200))]),
 dict(a=15, b=19, key=19, parts=[dict(t='card', bg='black', m=dict(img='6169026', fx=.3, fy=.82, zoom=2.0), card=(150, 600, 780, 700), rot=2, w=dict(kind='stamp', text='متضرر', at=19), big=[18, 19], small=[15, 16, 17])]),
 dict(a=20, b=26, key=22, parts=[dict(t='card', bg='paper', m=dict(img='7218678', fy=.4), card=(150, 620, 780, 760), rot=-2, big=[22, 23], small=[20, 21], small2=[24, 25, 26])]),
 dict(a=27, b=34, key=29, parts=[dict(t='duologo', m=dict(img='8551121'), mode='duod', small=[27], logo_word=28),
                                 dict(t='tag', at=29, big=[29, 30], small=[31, 32, 33, 34], label='كراتين بوكس ماب', tags=[('قوية', 29, 'cream'), ('سميكة', 30, 'navy')])]),
 dict(a=35, b=41, key=37, parts=[dict(t='full', m=dict(img='7215962'), mode='color', zone='top', big=[36, 37, 38], small=[35], small2=[39, 40, 41])]),
]
COVER = ('منتج ممتاز', 'وتجربة سيئة', dict(img='6169026', fx=.3, fy=.82, zoom=1.6))
