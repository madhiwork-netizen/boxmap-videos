# -*- coding: utf-8 -*-
# فكرة المقطع: رحلة التعب — ساعة تدور على وقت المنتج، فاتورة تصنيع وتخزين وتسويق، ثم ختم «ما يتحمل» في آخر خطوة
NN = 'f16'
FIX = {'إنت': 'أنت'}
IDEA = dict(metaphor='رحلة تعب المنتج: كل المصاريف تضيع في آخر خطوة', opening='ساعة تدور فوق كرت صورة تقرير مصاريف وحاسبة على بنفسجي (وقت وتعب)',
            techniques='card+clock → receipt → card+stamp → sticker(human) → tag → duologo+strip → full video',
            palette='purple, dark photo+paper, black, purple, lav, dark duo→navy, gray footage', media='صور 7 + فيديو 0', human='سطر 4 (رجل بكاب أسود شايل كراتين تحت السما)', drawing_scene=None)
L = [
 dict(a=0, b=6, key=2, parts=[dict(t='card', bg='purple', m=dict(img='u:1709534486708-fb8f94150d0a'), card=(150, 640, 780, 700), rot=-2, w=dict(kind='clock', r=130, pos=(70, 1240), turns=5), big=[2], small=[0, 1], small2=[3, 4, 5, 6])]),
 dict(a=7, b=11, key=9, parts=[dict(t='receipt', m=dict(img='u:1763958470434-bf7f5065cc3b'), small=[], head='تكاليف المنتج', total_label='المجموع', total='− 50,000',
                                     rows=[([7, 8, 9], '− 30,000'), ([10], '− 8,000'), ([11], '− 12,000')])]),
 dict(a=12, b=17, key=17, parts=[dict(t='card', bg='black', m=dict(img='u:1577702313391-e0b637707765'), card=(150, 600, 780, 700), rot=2, w=dict(kind='stamp', text='ما يتحمل', at=17), big=[15, 16, 17], small=[12, 13, 14])]),
 dict(a=18, b=23, key=20, parts=[dict(t='sticker', bg='purple', m=dict(img='5025653', human_only=True), big=[20, 21], small=[18, 19], small2=[22, 23], man_w=620)]),
 dict(a=24, b=28, key=24, parts=[dict(t='tag', big=[24, 25, 26, 27, 28], small=[], label='التغليف', tags=[('مو مجرد', 25, 'cream'), ('خطوة أخيرة', 27, 'navy')])]),
 dict(a=29, b=35, key=32, parts=[dict(t='duologo', m=dict(img='u:1723258344172-0af23318a4a5'), mode='duod', small=[], logo_word=29, small2=[30]),
                                 dict(t='strip', at=31, bg='navy', m=dict(img='29607924', fx=.5), big=[31, 32, 33], small2=[34, 35])]),
 dict(a=36, b=41, key=38, parts=[dict(t='full', m=dict(img='u:1696764190824-bcdb5c8278d3'), mode='color', zone='top', big=[38, 39], small=[36, 37], small2=[40, 41])]),
]
COVER = ('آخر خطوة', 'تخرّب تعبك', dict(img='u:1577702313391-e0b637707765'))
