# -*- coding: utf-8 -*-
# فكرة المقطع: موسم بوجهين — ختم «تخفيضات» على مستودع مليان، صندوق شكاوى ينكتب، شاشة منقسمة طلبات ↔ مرتجعات، والختام لقطة جوية للمستودعات
NN = 'f15'
FIX = {'شي': 'شيء'}
IDEA = dict(metaphor='موسم بوجهين: ضغط طلبات يقابله ضغط مرتجعات', opening='ختم «تخفيضات» ينضرب على كرت صورة رفوف مليانة على لافندر',
            techniques='card+stamp → chat(video) → split طلبات/مرتجعات → torn+ring → sticker(human) → duologo+tag → full aerial video',
            palette='lav, off-white chat, black, lav, purple, dark duo→lav, color aerial', media='صور 5 + فيديو 2', human='سطر 5 (عامل بطاقية زرقاء يمسح الباركود: جهّز من البداية)', drawing_scene=None)
L = [
 dict(a=0, b=5, key=1, parts=[dict(t='card', bg='lav', m=dict(img='u:1565793298595-6a879b1d9492'), card=(150, 600, 780, 700), rot=-2, w=dict(kind='stamp', text='تخفيضات', at=1), big=[0, 1, 2], small2=[3, 4, 5])]),
 dict(a=6, b=12, key=8, parts=[dict(t='chat', m=dict(vid='4941466', ss=0.5, mode='color'), label='شكاوى العملاء', chat=[('s', [6, 7, 8, 9, 10, 11, 12])])]),
 dict(a=13, b=18, key=15, parts=[dict(t='split', bg='black', m=[dict(img='9498584', mode='color'), dict(img='14474007', mode='gray')], at2=17, labels=('طلبات', 'مرتجعات'), big=[15, 16, 17, 18], small=[13, 14])]),
 dict(a=19, b=24, key=20, parts=[dict(t='torn', bg='lav', m=dict(img='5843172'), big=[20, 21], small=[19], small2=[22, 23, 24], ring=(540, 900, 210))]),
 dict(a=25, b=32, key=29, parts=[dict(t='sticker', bg='purple', m=dict(img='4484153', human_only=True), big=[28, 29], small=[25, 26, 27], small2=[30, 31, 32], man_w=560)]),
 dict(a=33, b=38, key=35, parts=[dict(t='duologo', m=dict(img='23625701'), mode='duod', small=[33], logo_word=34),
                                 dict(t='tag', at=35, big=[35, 36], small=[37, 38], label='كراتين بوكس ماب', tags=[('سميكة', 35, 'cream'), ('قوية', 36, 'navy')])]),
 dict(a=39, b=43, key=40, parts=[dict(t='full', m=dict(vid='36306203', ss=2.0), mode='color', zone='top', big=[39, 40], small2=[41, 42, 43])]),
]
COVER = ('موسمك صار', 'مرتجعات!', dict(img='u:1565793298595-6a879b1d9492'))
