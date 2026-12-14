# -*- coding: utf-8 -*-
# فكرة المقطع: سؤال للمشاهد — غرفة تخزين صغيرة بدائرة، الأرض مقابل الارتفاع بشاشة منقسمة، مؤشر ضغط يرتفع، وآخر شي كرت سؤال باختيارين يرجع القرار للمشاهد
NN = 'f52'
FIX = {}
IDEA = dict(metaphor='سؤال للمشاهد: تتمدد ولا ترتفع؟ (الأرض مقابل الرفوف العالية)', opening='صورة غرفة تخزين صغيرة بحافة ممزقة ودائرة مرسومة باليد على لافندر',
            techniques='torn+ring → full video → split floor/height → sticker(human) → card+gauge → duologo+strip → card+quiz',
            palette='lav, gray footage, black, purple, navy, dark duo→navy, lav', media='صور 7 + فيديو 1', human='سطر 4 (عامل بالمستودع: قوة الكرتون)', drawing_scene=None)
L = [
 dict(a=0, b=5, key=2, parts=[dict(t='torn', bg='lav', m=dict(img='u:1663625318264-695d2d04f11a'), big=[2, 3], small=[0, 1], small2=[4, 5], ring=(540, 900, 220))]),
 dict(a=6, b=10, key=9, parts=[dict(t='full', m=dict(vid='4553200', ss=0.5), mode='gray', zone='bottom', big=[9, 10], small=[6, 7, 8])]),
 dict(a=11, b=15, key=13, parts=[dict(t='split', bg='black', m=[dict(img='u:1771531072574-af6ed6b954c0', mode='gray'), dict(img='u:1592085198739-ffcad7f36b54', mode='color')], at2=12, dim_a=True,
                                      big=[13], small=[11, 12], small2=[14, 15])]),
 dict(a=16, b=22, key=19, parts=[dict(t='sticker', bg='purple', m=dict(img='4483861', human_only=True), big=[19, 20], small=[16, 17, 18], small2=[21, 22], man_w=640)]),
 dict(a=23, b=28, key=24, parts=[dict(t='card', bg='navy', m=dict(img='29454378'), card=(150, 560, 780, 640), w=dict(kind='gauge', n0=20, n1=90, at=27, label='الضغط على الكرتون'), big=[24], small=[23], small2=[25, 26, 27, 28])]),
 dict(a=29, b=35, key=31, parts=[dict(t='duologo', m=dict(img='u:1714650601435-67a4d51a0798'), mode='duod', small=[29], logo_word=30),
                                 dict(t='strip', at=31, bg='navy', m=dict(img='u:1553413077-190dd305871c'), big=[31, 32], small2=[33, 34, 35])]),
 dict(a=36, b=41, key=40, parts=[dict(t='card', bg='lav', m=dict(img='u:1644079446600-219068676743'), card=(150, 560, 780, 600), w=dict(kind='quiz', opts=['تتمدد', 'ترتفع'], at=39), big=[39, 40, 41], small=[36, 37, 38])]),
]
COVER = ('تتمدّد', 'ولا ترتفع؟', dict(img='u:1663625318264-695d2d04f11a'))
