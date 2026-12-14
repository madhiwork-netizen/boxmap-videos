# -*- coding: utf-8 -*-
# فكرة المقطع: تسريب الأرباح — رسم بياني «على الورق»، عدّاد الأرباح ينزل، قائمة ✗ (يتلف/يرجع/يختفي)، رزنامة تتكرر، وفيديو ممر المستودع
NN = 'f28'
FIX = {}
IDEA = dict(metaphor='تسريب صغير في خزان الأرباح: التفاصيل تسحب بصمت', opening='صورة رسوم بيانية على الورق بلون ديوتون والكلمة بالنص على بنفسجي غامق',
            techniques='full duo center → card+counter ↓ → checks ✗ → card+calflip → card(human) → duologo+strip → full video',
            palette='dark duo, navy, paper, lav, paper, dark duo→navy, color footage', media='صور 7 + فيديو 1', human='سطر 5 (رجل بلحية وطاقية وسترة قاعد بالفان بين الكراتين)', drawing_scene=None)
L = [
 dict(a=0, b=5, key=3, parts=[dict(t='full', m=dict(img='9433330'), mode='duo', zone='center', tbg='dpur', big=[3], small=[0, 1, 2], small2=[4, 5])]),
 dict(a=6, b=12, key=10, parts=[dict(t='card', bg='navy', m=dict(img='u:1772588627488-cd80adbe891d'), card=(150, 600, 780, 640), rot=2, w=dict(kind='counter', n0=100, n1=72, unit='%', label='الأرباح', at=10, dur=1.0, x=110, y=1130), big=[9, 10], small=[6, 7, 8], small2=[11, 12])]),
 dict(a=13, b=18, key=14, parts=[dict(t='checks', bg='paper', cross=True, m=dict(img='u:1772546553887-acf215214154'), rows=[[13, 14], [15, 16], [17, 18]], big=[])]),
 dict(a=19, b=24, key=22, parts=[dict(t='card', bg='lav', m=dict(img='4816480'), card=(150, 560, 780, 700), rot=2, w=dict(kind='calflip', days=['1', '2', '3', '4', '5'], at=22, pos=(110, 1120)), big=[22, 23, 24], small=[19, 20, 21])]),
 dict(a=25, b=29, key=28, parts=[dict(t='card', bg='paper', m=dict(img='4487517'), card=(150, 620, 780, 760), rot=-2, big=[27, 28, 29], small=[25, 26])]),
 dict(a=30, b=36, key=33, parts=[dict(t='duologo', m=dict(img='29454379'), mode='duod', small=[], logo_word=30),
                                 dict(t='strip', at=31, bg='navy', m=dict(img='u:1777026321659-64941fb943dd'), big=[32, 33, 34], small=[31], small2=[35, 36])]),
 dict(a=37, b=42, key=41, parts=[dict(t='full', m=dict(vid='6169987', ss=0.3), mode='color', zone='top', big=[40, 41, 42], small=[37, 38, 39])]),
]
COVER = ('الربح يضيع', 'بالتفاصيل', dict(img='u:1772546553716-223166b787d2'))
