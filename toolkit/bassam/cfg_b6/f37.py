# -*- coding: utf-8 -*-
# فكرة المقطع: يوميات هدية — رسالة طلب هدية تنكتب، ساعة انتظار فوق فان على الطريق، فيديو كرتون متضرر عند الباب، قطع كرتون ممزقة، وتاق القوة
NN = 'f37'
FIX = {'اختار': 'اختر'}
IDEA = dict(metaphor='يوميات هدية: من الطلب للانتظار للصدمة عند الباب', opening='رسالة «طلب هدية» تنكتب حرف حرف تحت صورة كرتون جنب نبتة',
            techniques='chat(photo) → card+clock انتظار → card+stamp(video) → full duo ممزق → card(human) → duologo+tag → full photo',
            palette='white chat, purple, black, dark duo, lav, dark duo→lav, color photo', media='صور 6 + فيديو 1', human='سطر 5 (رجل بلحية وجاكيت أسود شايل كرتون عند البوابة)', drawing_scene=None)
L = [
 dict(a=0, b=6, key=4, parts=[dict(t='chat', m=dict(img='4464817', mode='color'), label='طلب جديد', chat=[('s', [0, 1, 2, 3, 4, 5, 6])])]),
 dict(a=7, b=11, key=8, parts=[dict(t='card', bg='purple', m=dict(img='11932102'), card=(150, 640, 780, 700), rot=-2, w=dict(kind='clock', r=130, pos=(70, 1240), turns=5), big=[8], small=[7], small2=[9, 10, 11])]),
 dict(a=12, b=15, key=15, parts=[dict(t='card', bg='black', m=dict(vid='7362620', ss=0.3, mode='color'), card=(150, 600, 780, 700), rot=2, w=dict(kind='stamp', text='متضرر', at=15), big=[14, 15], small=[12, 13])]),
 dict(a=16, b=20, key=17, parts=[dict(t='full', m=dict(img='6632858'), mode='duo', zone='center', tbg='dpur', big=[17], small=[16], small2=[18, 19, 20])]),
 dict(a=21, b=28, key=24, parts=[dict(t='card', bg='lav', m=dict(img='7844015', fy=.55), card=(150, 620, 780, 760), rot=-2, big=[24], small=[21, 22, 23], small2=[25, 26, 27, 28])]),
 dict(a=29, b=36, key=32, parts=[dict(t='duologo', m=dict(img='6169669'), mode='duod', small=[29], logo_word=31),
                                 dict(t='tag', at=32, big=[32, 33], small=[30, 34, 35, 36], label='كراتين بوكس ماب', tags=[('القوية', 32, 'cream'), ('السميكة', 33, 'navy')])]),
 dict(a=37, b=42, key=40, parts=[dict(t='full', m=dict(img='u:1624137527136-66e631bdaa0e'), mode='color', zone='top', big=[40, 41, 42], small=[37, 38, 39])]),
]
COVER = ('هدية وصلت', 'متضرّرة!', dict(img='7363100'))
