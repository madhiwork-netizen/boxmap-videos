# -*- coding: utf-8 -*-
# فكرة المقطع: عدّ تنازلي للموسم — شاشة منقسمة (ممر كراتين قديم ↔ رفوف مرتبة)، رزنامة تعدّ الشهور 6→1، ورقم KG ضخم ورا العامل
NN = 'f03'
FIX = {'شي': 'شيء'}
IDEA = dict(metaphor='عدّ تنازلي للموسم: الشهور تنقص والمخزون يكبر', opening='شاشة منقسمة: ممر كراتين معتم يقابله رفوف ملونة مرتبة على أسود',
            techniques='split → card+calflip months → full duo → torn+ring → outline KG(human) → duologo+strip → full video',
            palette='black, paper, duo, lav, paper, dark duo→navy, color footage', media='صور 7 + فيديو 1', human='سطر 5 (عامل الرافعة: قوة كرتون التخزين)', drawing_scene=None)
L = [
 dict(a=0, b=6, key=2, parts=[dict(t='split', bg='black', m=[dict(img='u:1570086625846-f33f679eb4f5', mode='gray'), dict(img='u:1741655262435-4890ab9918fa', mode='color')], at2=4, big=[1, 2], small=[0], small2=[3, 4, 5, 6])]),
 dict(a=7, b=13, key=13, parts=[dict(t='card', bg='paper', m=dict(img='u:1649298173603-9c95aa950879'), card=(150, 560, 780, 700), rot=2, w=dict(kind='calflip', days=['6', '5', '4', '3', '2', '1'], at=13, pos=(110, 1120)), big=[12, 13], small=[7, 8, 9, 10, 11])]),
 dict(a=14, b=20, key=18, parts=[dict(t='full', m=dict(img='u:1694885169342-909981fb408a'), mode='duo', zone='center', tbg='dpur', big=[18], small=[14, 15, 16, 17], small2=[19, 20])]),
 dict(a=21, b=28, key=26, parts=[dict(t='torn', bg='lav', m=dict(img='6169674', fy=.33, zoom=1.35), big=[25, 26], small=[21, 22, 23, 24], small2=[27, 28], ring=(540, 920, 210))]),
 dict(a=29, b=36, key=34, parts=[dict(t='outline', bg='paper', m=dict(img='4487450', human_only=True), ghost='KG', gsize=480, gtop=640, big=[34, 35], small=[29, 30, 31, 32, 33], small2=[36], man_w=700)]),
 dict(a=37, b=42, key=41, parts=[dict(t='duologo', m=dict(img='29786116'), mode='duod', small=[], logo_word=37, small2=[38]),
                                 dict(t='strip', at=39, bg='navy', m=dict(img='u:1577702312572-5bb9328a9f15', fx=.62), big=[40, 41], small=[39], small2=[42])]),
 dict(a=43, b=50, key=45, parts=[dict(t='full', m=dict(vid='852388', ss=0.3), mode='color', zone='top', big=[43, 44, 45], small2=[46, 47, 48, 49, 50])]),
]
COVER = ('جهّز مخزونك', 'للموسم', dict(img='u:1741655262435-4890ab9918fa'))
