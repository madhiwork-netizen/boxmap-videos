# -*- coding: utf-8 -*-
# فكرة المقطع: كشف حساب التوفير — عدّاد تكاليف بالريال فوق جهاز دفع، إيصال خسائر متكررة ينطبع، وعدسة تنفتح على الكرتون المناسب
NN = 'f23'
FIX = {}
IDEA = dict(metaphor='كشف حساب: التوفير الحقيقي مو بأرخص سعر بل بتقليل الخسائر المتكررة', opening='عدّاد تكاليف بالريال يطلع فوق كرت صورة جهاز دفع بإيصال طويل',
            techniques='card+counter → strip → card(human) → receipt → iris → duologo+tag → full video',
            palette='navy, black, lav, dark photo+paper, black, dark duo→lav, color footage', media='صور 6 + فيديو 1', human='سطر 3 (مسؤول المستودع يراجع على التابلت)', drawing_scene=None)
L = [
 dict(a=0, b=3, key=2, parts=[dict(t='card', bg='navy', m=dict(img='u:1634733988138-bf2c3a2a13fa'), card=(150, 600, 780, 640), rot=-2, w=dict(kind='counter', n0=0, n1=27500, unit='ريال', label='تكاليف الشهر', at=0, dur=1.3, x=110, y=1130), big=[2, 3], small=[0, 1])]),
 dict(a=4, b=9, key=7, parts=[dict(t='strip', bg='black', m=dict(img='u:1709880945165-d2208c6ad2ec', fx=.6), big=[6, 7], small=[4, 5], small2=[8, 9])]),
 dict(a=10, b=16, key=15, parts=[dict(t='card', bg='lav', m=dict(img='4483941', fx=.55, fy=.35), card=(150, 620, 780, 760), rot=2, big=[15, 16], small=[10, 11, 12, 13, 14])]),
 dict(a=17, b=22, key=18, parts=[dict(t='receipt', m=dict(img='24862481'), small=[17], head='خسائر متكررة', total_label='المجموع', total='− 10,700',
                                      rows=[([18, 19], '− 4,200'), ([20, 21, 22], '− 6,500')])]),
 dict(a=23, b=29, key=26, parts=[dict(t='iris', bg='black', m=dict(img='6169028'), open_at=25, cy=1100, big=[25, 26], small=[23, 24], small2=[27, 28, 29])]),
 dict(a=30, b=37, key=33, parts=[dict(t='duologo', m=dict(img='12234109'), mode='duod', small=[], logo_word=30, small2=[31]),
                                 dict(t='tag', at=32, big=[32, 33, 34], small=[35, 36, 37], label='كراتين بوكس ماب', tags=[('قوية', 33, 'cream'), ('سميكة', 34, 'lime'), ('تكديس', 37, 'navy')])]),
 dict(a=38, b=45, key=39, parts=[dict(t='full', m=dict(vid='7210955', ss=0.5), mode='color', zone='top', big=[38, 39], small2=[40, 41, 42, 43, 44, 45])]),
]
COVER = ('التوفير', 'مو بالسعر', dict(img='u:1634733988138-bf2c3a2a13fa'))
