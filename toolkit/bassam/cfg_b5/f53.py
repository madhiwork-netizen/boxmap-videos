# -*- coding: utf-8 -*-
# فكرة المقطع: لغز السبب الغريب — بطاقة تتقلّب «سبب ← غريب»، قائمة استبعاد ✗ للسعر والجودة، والجواب: التغليف؛ نجوم تنطفي وسؤال أخير للمشاهد
NN = 'f53'
FIX = {}
IDEA = dict(metaphor='لغز السبب الغريب: استبعاد السعر والجودة والجواب التغليف', opening='بطاقة UI تتقلّب كلمة كلمة (سبب ← غريب) على لافندر',
            techniques='tag → checks ✗ → full video duo → card(human) → card phone+stars → duologo+strip → card+quiz',
            palette='lav, paper, duo, navy, purple, dark duo→navy, lav', media='صور 6 + فيديو 1', human='سطر 4 (رجل بجاكيت بني يشيل كرتون الطلب عند الباب)', drawing_scene=None)
L = [
 dict(a=0, b=9, key=3, parts=[dict(t='tag', big=[2, 3], small=[0, 1, 4, 5, 6, 7, 8, 9], label='لغز اليوم', tags=[('سبب', 2, 'cream'), ('غريب', 3, 'navy')])]),
 dict(a=10, b=14, key=11, parts=[dict(t='checks', bg='paper', cross=True, m=dict(img='u:1554224155-cfa08c2a758f'), rows=[[10, 11], [12, 13, 14]], big=[])]),
 dict(a=15, b=17, key=17, parts=[dict(t='full', m=dict(vid='7463988', ss=0.5), mode='duo', zone='center', tbg='dpur', big=[17], small=[15, 16])]),
 dict(a=18, b=23, key=23, parts=[dict(t='card', bg='navy', m=dict(img='7217922', fx=.42, fy=.45), card=(150, 600, 780, 720), rot=-2, big=[22, 23], small=[18, 19, 20, 21])]),
 dict(a=24, b=29, key=27, parts=[dict(t='card', bg='purple', phone=True, m=dict(img='16924265'), card=(250, 560, 580, 620), rot=0, w=dict(kind='stars', at=27), big=[26, 27], small=[24, 25], small2=[28, 29])]),
 dict(a=30, b=40, key=35, parts=[dict(t='duologo', m=dict(img='u:1673874855449-e8620ddfa867'), mode='duod', small=[30, 31], logo_word=32, small2=[33]),
                                 dict(t='strip', at=34, bg='navy', m=dict(img='33041460'), big=[34, 35, 36], small2=[37, 38, 39, 40])]),
 dict(a=41, b=48, key=43, parts=[dict(t='card', bg='lav', m=dict(img='12380630'), card=(150, 560, 780, 600), w=dict(kind='quiz', opts=['لا', 'نعم'], at=47), big=[43, 44], small=[41, 42], small2=[45, 46, 47, 48])]),
]
COVER = ('سبب غريب', 'يطفّش عميلك', dict(img='16924265'))
