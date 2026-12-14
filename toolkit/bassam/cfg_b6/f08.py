# -*- coding: utf-8 -*-
# فكرة المقطع: قبل ما تشتري — شريط ممر رفوف، ختم «انتظر» على رفوف فاضية، عدسة على كراتينك الحالية، قائمة فحص الرص والارتفاع، وفيديو كراتين جاهزة
NN = 'f08'
FIX = {}
IDEA = dict(metaphor='فحص قبل الشراء: الحل في كراتينك مو في رفوف جديدة', opening='شريط صورة طولي لممر رفوف مستودع يطلع من تحت على كحلي',
            techniques='strip → card+stamp انتظر → iris → checks ✓ → card(human) → duologo+tag → full video',
            palette='navy, black, black, paper, lav, dark duo→lav, color footage', media='صور 6 + فيديو 1', human='سطر 5 (رجل بكاب وسترة يدفّ عربة كراتين عند الفان)', drawing_scene=None)
L = [
 dict(a=0, b=4, key=4, parts=[dict(t='strip', bg='navy', m=dict(img='4277794'), big=[3, 4], small=[0, 1, 2])]),
 dict(a=5, b=11, key=8, parts=[dict(t='card', bg='black', m=dict(img='36126272'), card=(150, 600, 780, 700), rot=2, w=dict(kind='stamp', text='انتظر', at=8), big=[8, 9], small=[5, 6, 7], small2=[10, 11])]),
 dict(a=12, b=17, key=14, parts=[dict(t='iris', bg='black', m=dict(img='7203775'), open_at=14, cy=1100, big=[13, 14], small=[12], small2=[15, 16, 17])]),
 dict(a=18, b=25, key=24, parts=[dict(t='checks', bg='paper', m=dict(img='6169020'), rows=[[18, 19, 20], [21, 22, 23], [24, 25]], big=[])]),
 dict(a=26, b=32, key=27, parts=[dict(t='card', bg='lav', m=dict(img='6169660', fx=.6), card=(150, 620, 780, 760), rot=-2, big=[27, 28], small=[26], small2=[29, 30, 31, 32])]),
 dict(a=33, b=37, key=37, parts=[dict(t='duologo', m=dict(img='u:1709804945989-c8be542e04db'), mode='duod', small=[33], logo_word=34),
                                 dict(t='tag', at=35, big=[35, 36, 37], small=[], label='كراتين بوكس ماب', tags=[('سميكة', 35, 'cream'), ('تتحمل', 36, 'lime'), ('التكديس', 37, 'navy')])]),
 dict(a=38, b=44, key=41, parts=[dict(t='full', m=dict(vid='6170601', ss=0.3), mode='color', zone='top', big=[39, 40, 41], small=[38], small2=[42, 43, 44])]),
]
COVER = ('لا تشتري', 'رفوف جديدة!', dict(img='36126272'))
