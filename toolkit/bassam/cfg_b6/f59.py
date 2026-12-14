# -*- coding: utf-8 -*-
# فكرة المقطع: استطلاع أصحاب المتاجر — سؤال ينكتب، عدسة على فيديو غرفة كراتين، قائمة المشاكل ✗، ختم «السبب»، وسؤال أخير بخيارين للتعليقات
NN = 'f59'
FIX = {'شي': 'شيء'}
IDEA = dict(metaphor='استطلاع مفتوح: وش أكثر مشكلة تتكرر؟ والجواب يرجع للكرتون', opening='سؤال «يا أصحاب المتاجر» ينكتب حرف حرف تحت صورة كراتين',
            techniques='chat(photo) → iris(video) → checks ✗ → card+stamp السبب → card(human) → duologo+tag → card+quiz',
            palette='white chat, black, paper, navy, paper, dark duo→lav, lav', media='صور 6 + فيديو 1', human='سطر 5 (رجل بكاب أبيض وجاكيت)', drawing_scene=None)
L = [
 dict(a=0, b=4, key=4, parts=[dict(t='chat', m=dict(img='36504458', mode='color'), label='سؤال', chat=[('s', [0, 1, 2, 3, 4])])]),
 dict(a=5, b=10, key=8, parts=[dict(t='iris', bg='black', m=dict(vid='4553290', ss=0.3), open_at=8, cy=1100, big=[7, 8], small=[5, 6], small2=[9, 10])]),
 dict(a=11, b=16, key=13, parts=[dict(t='checks', bg='paper', cross=True, m=dict(img='4554242'), rows=[[11, 12], [13, 14], [15, 16]], big=[])]),
 dict(a=17, b=23, key=22, parts=[dict(t='card', bg='navy', m=dict(img='4568727'), card=(150, 600, 780, 700), rot=2, w=dict(kind='stamp', text='السبب', at=22), big=[21, 22, 23], small=[17, 18, 19, 20])]),
 dict(a=24, b=29, key=28, parts=[dict(t='card', bg='paper', m=dict(img='6170396'), card=(150, 620, 780, 760), rot=-2, big=[27, 28, 29], small=[24, 25, 26])]),
 dict(a=30, b=37, key=33, parts=[dict(t='duologo', m=dict(img='u:1700165644892-3dd6b67b25bc'), mode='duod', small=[], logo_word=30),
                                 dict(t='tag', at=31, big=[32, 33], small=[31, 34, 35, 36, 37], label='كراتين بوكس ماب', tags=[('كراتين', 32, 'cream'), ('قوية', 33, 'navy')])]),
 dict(a=38, b=47, key=39, parts=[dict(t='card', bg='lav', m=dict(img='4498128'), card=(150, 560, 780, 600), w=dict(kind='quiz', opts=['التلف', 'المساحة'], at=43), big=[38, 39], small2=[40, 41, 42, 43, 44, 45, 46, 47])]),
]
COVER = ('وش يتعبك', 'بالمستودع؟', dict(img='4568727'))
