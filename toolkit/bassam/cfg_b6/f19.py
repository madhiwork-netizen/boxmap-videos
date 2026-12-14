# -*- coding: utf-8 -*-
# فكرة المقطع: اختبار ما وراء الشكل — بطاقة «شكله؟/سعره؟»، عدسة على كرتون عند الباب، شارة «وصل» فوق فان، حافة ممزقة على كرتون FRAGILE، وفيديو كراتين بالشمس
NN = 'f19'
FIX = {}
IDEA = dict(metaphor='ما وراء الشكل: الكرتون اختبار حماية مو واجهة', opening='بطاقة «شكله؟ / سعره؟» تنقلب على لافندر',
            techniques='tag → iris → card+status وصل → torn+ring → card(human) → duologo+tag → full video',
            palette='lav, black, navy, lav, paper, dark duo→lav, color footage', media='صور 6 + فيديو 1', human='سطر 5 (رجل بلحية وجاكيت بني شايل كرتون عند الباب)', drawing_scene=None)
L = [
 dict(a=0, b=7, key=6, parts=[dict(t='tag', big=[6, 7], small=[0, 1, 2, 3, 4, 5], label='التاجر يختار', tags=[('شكله؟', 6, 'cream'), ('سعره؟', 7, 'navy')])]),
 dict(a=8, b=10, key=9, parts=[dict(t='iris', bg='black', m=dict(img='6170463'), open_at=9, cy=1100, big=[9, 10], small=[8])]),
 dict(a=11, b=16, key=12, parts=[dict(t='card', bg='navy', m=dict(img='7843985', fx=.2, fy=.6, zoom=1.7), card=(150, 620, 780, 700), rot=2, w=dict(kind='status', text='وصل', at=16), big=[12, 13, 14], small=[11], small2=[15, 16])]),
 dict(a=17, b=22, key=21, parts=[dict(t='torn', bg='lav', m=dict(img='7464716'), big=[20, 21, 22], small=[17, 18, 19], ring=(540, 900, 210))]),
 dict(a=23, b=27, key=26, parts=[dict(t='card', bg='paper', m=dict(img='7217922', fx=.42, fy=.45), card=(150, 620, 780, 760), rot=-2, big=[26, 27], small=[23, 24, 25])]),
 dict(a=28, b=35, key=32, parts=[dict(t='duologo', m=dict(img='10261153'), mode='duod', small=[28, 29, 30], logo_word=31),
                                 dict(t='tag', at=32, big=[32, 33], small=[34, 35], label='كراتين بوكس ماب', tags=[('قوية', 32, 'cream'), ('سميكة', 33, 'navy')])]),
 dict(a=36, b=43, key=39, parts=[dict(t='full', m=dict(vid='7205601', ss=0.3), mode='color', zone='top', big=[38, 39], small=[36, 37], small2=[40, 41, 42, 43])]),
]
COVER = ('الكرتون', 'مو شكل!', dict(img='7464716'))
