# -*- coding: utf-8 -*-
# فكرة المقطع: ملف الخسائر المخفية — كرتون منقّط (هالفتون) يطلع من البكسل، ساعة تدور على الوقت الضايع، ختم «مرتجع»، عدسة على كرتون العميل
NN = 'f12'
FIX = {}
IDEA = dict(metaphor='ملف الخسائر المخفية: وقت يدور + ختم مرتجع + عميل ما يرجع', opening='كرتون مقصوص بنقاط هالفتون ينكشف ببكسلات على لافندر مع شريط صورة',
            techniques='halftone → card+clock(human) → card+stamp → iris → torn+ring → duologo+tag → full video',
            palette='lav, purple, black, black, paper, dark duo→lav, color footage', media='صور 6 + فيديو 1', human='سطر 2 (عامل متعب على الرافعة: وقت معالجة الشحنات)', drawing_scene=None)
L = [
 dict(a=0, b=7, key=1, parts=[dict(t='halftone', bg='lav', m=dict(img='11666827', cut=False, fx=.45, fy=.55, zoom=1.0), big=[0, 1], small2=[2, 3, 4, 5, 6, 7])]),
 dict(a=8, b=15, key=9, parts=[dict(t='card', bg='purple', m=dict(img='4487385', fy=.35), card=(150, 640, 780, 760), rot=-2, w=dict(kind='clock', r=130, pos=(70, 1290), turns=5), big=[9], small=[8], small2=[10, 11, 12, 13, 14, 15])]),
 dict(a=16, b=21, key=17, parts=[dict(t='card', bg='black', m=dict(img='18500278'), card=(150, 600, 780, 700), rot=2, w=dict(kind='stamp', text='مرتجع', at=19), big=[17], small=[16], small2=[18, 19, 20, 21])]),
 dict(a=22, b=30, key=23, parts=[dict(t='iris', bg='black', m=dict(img='u:1772546553887-acf215214154', fx=.5, fy=.5), open_at=23, cy=1100, big=[22, 23], small2=[24, 25, 26, 27, 28, 29, 30])]),
 dict(a=31, b=38, key=36, parts=[dict(t='torn', bg='paper', m=dict(img='u:1773125929765-99d4d67e831d', fy=.6), big=[36, 37, 38], small=[31, 32, 33, 34, 35], ring=(540, 920, 210))]),
 dict(a=39, b=46, key=42, parts=[dict(t='duologo', m=dict(img='u:1709804945989-c8be542e04db'), mode='duod', small=[], logo_word=39, small2=[40]),
                                 dict(t='tag', at=41, big=[41, 42], small=[43, 44, 45, 46], label='كراتين بوكس ماب', tags=[('سميكة', 42, 'cream'), ('قوية', 43, 'navy')])]),
 dict(a=47, b=52, key=49, parts=[dict(t='full', m=dict(vid='6170320', ss=0.5), mode='color', zone='top', big=[48, 49], small=[47], small2=[50, 51, 52])]),
]
COVER = ('خسائر', 'ما تشوفها', dict(img='u:1773125929765-99d4d67e831d', fy=.6))
