# -*- coding: utf-8 -*-
# فكرة المقطع: ساعة البحث الضايع — ساعة تدور فوق الموظف وهو يدوّر، شريط وقت يوقف كل شوي، ثم شاشة منقسمة فوضى ↔ رف مرتب
NN = 'f04'
FIX = {}
IDEA = dict(metaphor='ساعة البحث الضايع: وقت الموظف يروح بين كراتين عشوائية', opening='ساعة حائط تدور فوق كرت صورة الموظف بين الرفوف على بنفسجي',
            techniques='card+clock(human) → torn+ring → card+timeline → split فوضى/ترتيب → full video → duologo → full photo',
            palette='purple, lav, paper, black, color footage, dark duo, color photo', media='صور 7 + فيديو 1', human='سطر 1 (الموظف بين الرفوف)', drawing_scene=None)
L = [
 dict(a=0, b=8, key=6, parts=[dict(t='card', bg='purple', m=dict(img='4483940', fy=.3), card=(150, 640, 780, 760), rot=-2, w=dict(kind='clock', r=130, pos=(70, 1290), turns=6), big=[5, 6, 7, 8], small=[0, 1, 2, 3, 4])]),
 dict(a=9, b=15, key=15, parts=[dict(t='torn', bg='lav', m=dict(img='6169001'), big=[14, 15], small=[9, 10, 11, 12, 13], ring=(540, 920, 210))]),
 dict(a=16, b=21, key=21, parts=[dict(t='card', bg='paper', m=dict(img='5505927'), card=(150, 560, 780, 640), rot=1, w=dict(kind='timeline', pauses=[17, 19]), big=[20, 21], small=[16, 17, 18, 19])]),
 dict(a=22, b=27, key=22, parts=[dict(t='split', bg='black', m=[dict(img='6170458', mode='gray', fx=.25), dict(img='6169029', mode='color', fx=.75, fy=.76, zoom=1.6)], at2=26, dim_a=True, big=[22, 23], small2=[24, 25, 26, 27])]),
 dict(a=28, b=35, key=31, parts=[dict(t='full', m=dict(vid='4553290', ss=0.3), mode='color', zone='top', big=[30, 31], small=[28, 29], small2=[32, 33, 34, 35])]),
 dict(a=36, b=41, key=40, parts=[dict(t='duologo', m=dict(img='5775105'), mode='duod', small=[36, 37, 38, 39, 40], logo_word=41)]),
 dict(a=42, b=49, key=46, parts=[dict(t='full', m=dict(img='12706241'), mode='color', zone='top', big=[45, 46, 47], small=[42, 43, 44], small2=[48, 49])]),
]
COVER = ('موظفك يضيّع', 'وقته!', dict(img='6169001'))
