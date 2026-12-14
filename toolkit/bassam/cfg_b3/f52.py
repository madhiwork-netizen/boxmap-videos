# -*- coding: utf-8 -*-
# فكرة المقطع: لعبة خيارين A أو B — تتمدد على الأرض ولا ترتفع لفوق، أوزان تنزل على الكرتون، والسؤال الأخير للمشاهد
NN = 'f52'
FIX = {}
IDEA = dict(metaphor='لعبة خيارين A/B: الأرض مقابل الارتفاع', opening='صورة مستودع صغير مظلم تنكشف ببلوكات بكسل على لافندر',
            techniques='pixel → full video aerial → sticker+boxes(human) → iris → press(css) → logo(css)+stackviz tall → stackviz A/B',
            palette='lav, gray aerial, purple, black, navy, lav→purple, lav', media='صور 3 + فيديو 1', human='سطر 3 (عامل واقف عند الرفوف العالية)')
L = [
 dict(a=0, b=5, key=3, parts=[dict(t='pixel', bg='lav', m=dict(img='7215962', fx=.5), mode='gray', big=[2, 3], small=[0, 1], small2=[4, 5])]),
 dict(a=6, b=10, key=10, parts=[dict(t='full', m=dict(vid='31363034', ss=2.0), mode='gray', zone='center', tbg='navy', big=[9, 10], small=[6, 7, 8])]),
 dict(a=11, b=15, key=13, parts=[dict(t='sticker', bg='purple', m=dict(img='4483940', human_only=True, cut_y=0.75), fly='boxes', big=[12, 13], small=[11], small2=[14, 15], man_w=560, dx=170,
                                      fly_pos=[(260, 1200, -6), (230, 1030, 8), (270, 860, -10)])]),
 dict(a=16, b=22, key=19, parts=[dict(t='iris', bg='black', m=dict(img='479454'), open_at=19, cy=1100, big=[19, 20], small=[16, 17, 18], small2=[21, 22])]),
 dict(a=23, b=28, key=28, parts=[dict(t='press', bg='navy', w_at=[24, 26, 28], big=[27, 28], small=[23, 24, 25, 26])]),
 dict(a=29, b=35, key=31, parts=[dict(t='logo', small=[29], logo_word=30),
                                 dict(t='stackviz', at=31, bg='purple', mode='tall', big=[31, 32], small2=[33, 34, 35])]),
 dict(a=36, b=41, key=40, parts=[dict(t='stackviz', bg='lav', mode='both', at2=39, big=[39, 40, 41], small=[36, 37, 38])]),
]
COVER = ('تتمدّد', 'ولا ترتفع؟', dict(img='4483940', fy=.35))
