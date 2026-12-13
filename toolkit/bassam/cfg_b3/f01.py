# -*- coding: utf-8 -*-
# فكرة المقطع: عدّاد سعة المستودع — رقم 100% ضخم مفرّغ ورا كوم كراتين، ثم مؤشر يكشف إن البضاعة الفعلية 35% بس والباقي هواء بين كراتين ما تنرص
NN = 'f01'
FIX = {'إنت': 'أنت', 'اختار': 'اختر'}
IDEA = dict(metaphor='عدّاد سعة المستودع (100% مقابل 35% بضاعة فعلية)', opening='رقم 100% ضخم مفرّغ ورا كوم كراتين مقصوص (نص ورا الأشياء)',
            techniques='outline → card+gauge → full duo → torn+ring → pixel+wipe → sticker+boxes → logo(human) → full video',
            palette='lav, navy, dpur, paper, black, purple, lav→purple, gray footage', media='صور 7 + فيديو 1', human='سطر 6 (لحظة الشعار)')
L = [
 dict(a=0, b=5, key=1, parts=[dict(t='outline', bg='lav', m=dict(img='7203788', kind='card', fy=.6, rot=-3), ghost='100%', gsize=330, gtop=640, big=[0, 1], small=[2, 3, 4, 5], man_w=820)]),
 dict(a=6, b=11, key=11, parts=[dict(t='card', bg='navy', m=dict(img='36126272'), card=(150, 600, 780, 640), w=dict(kind='gauge', n0=100, n1=35, at=10, label='البضاعة الفعلية'), big=[10, 11], small=[6, 7, 8, 9])]),
 dict(a=12, b=16, key=13, parts=[dict(t='full', m=dict(img='9594422'), mode='duo', zone='center', tbg='dpur', big=[13], small=[12], small2=[14, 15, 16])]),
 dict(a=17, b=25, key=23, parts=[dict(t='torn', bg='paper', m=dict(img='7203702', fy=.6), big=[23, 24, 25], small=[17, 18, 19, 20, 21, 22], ring=(540, 900, 230))]),
 dict(a=26, b=33, key=29, parts=[dict(t='pixel', bg='black', m=dict(img='5843171', fy=.6), big=[28, 29], small=[26, 27], small2=[30, 31, 32, 33], wipe=True)]),
 dict(a=34, b=40, key=37, parts=[dict(t='sticker', bg='purple', m=dict(img='7464685', kind='object', cut_top=0.19), fly='boxes', big=[36, 37], small=[34, 35], man_w=700, man_top=1000, fly_pos=[(300, 760, -8), (800, 700, 10), (250, 600, -14)]),
                                 dict(t='logo', at=38, m=dict(img='7844015'), small=[38, 39], logo_word=40, man_w=700, man_top=700)]),
 dict(a=41, b=48, key=44, parts=[dict(t='full', m=dict(vid='4294436', ss=0.5), mode='gray', zone='top', big=[43, 44], small=[41, 42], small2=[45, 46, 47, 48])]),
]
COVER = ('مستودعك مليان', 'على الفاضي!', dict(img='7203788', fy=.6))
