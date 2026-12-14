# -*- coding: utf-8 -*-
# فكرة المقطع: ذاكرة العميل — بطاقة «إعلانك / بعد فترة»، ساعة فوق رزنامة، عدسة على كرتون زجاج، ختم «متضرر»، وفيديو غرفة كراتين بالنهاية
NN = 'f38'
FIX = {}
IDEA = dict(metaphor='ذاكرة العميل: ينسى الإعلان والخصم ويتذكر الكرتون المتضرر', opening='بطاقة «إعلانك / بعد فترة» تنقلب على لافندر',
            techniques='tag → card+clock رزنامة → iris → card+stamp متضرر → card(human) → duologo+tag → full video',
            palette='lav, purple, navy, black, lav, dark duo→lav, color footage', media='صور 6 + فيديو 1', human='سطر 5 (ذراع رجل بكم أزرق شايل كرتون — بدون وجه)', drawing_scene=None)
L = [
 dict(a=0, b=5, key=3, parts=[dict(t='tag', big=[2, 3], small=[0, 1], small2=[4, 5], label='العميل', tags=[('ينسى', 2, 'cream'), ('إعلانك', 3, 'navy')])]),
 dict(a=6, b=12, key=9, parts=[dict(t='card', bg='purple', m=dict(img='u:1633526543814-9718c8922b7a'), card=(150, 640, 780, 700), rot=-2, w=dict(kind='clock', r=130, pos=(70, 1240), turns=6), big=[8, 9], small=[6, 7], small2=[10, 11, 12])]),
 dict(a=13, b=18, key=16, parts=[dict(t='iris', bg='navy', m=dict(img='7464700'), open_at=16, cy=1100, big=[14, 15, 16], small=[13], small2=[17, 18])]),
 dict(a=19, b=24, key=24, parts=[dict(t='card', bg='black', m=dict(img='7362843'), card=(150, 600, 780, 700), rot=2, w=dict(kind='stamp', text='متضرر', at=24), big=[23, 24], small=[19, 20, 21, 22])]),
 dict(a=25, b=31, key=25, parts=[dict(t='card', bg='lav', m=dict(img='6699423'), card=(150, 620, 780, 760), rot=-2, big=[25, 26], small2=[27, 28, 29, 30, 31])]),
 dict(a=32, b=39, key=34, parts=[dict(t='duologo', m=dict(img='u:1587293852726-70cdb56c2866'), mode='duod', small=[32], logo_word=33),
                                 dict(t='tag', at=34, big=[34, 35], small=[36, 37, 38, 39], label='كراتين بوكس ماب', tags=[('القوية', 34, 'cream'), ('السميكة', 35, 'navy')])]),
 dict(a=40, b=46, key=45, parts=[dict(t='full', m=dict(vid='4553200', ss=0.3), mode='color', zone='top', big=[44, 45, 46], small=[40, 41, 42, 43])]),
]
COVER = ('العميل', 'ما ينسى', dict(img='7362843'))
