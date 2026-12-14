# -*- coding: utf-8 -*-
# فكرة المقطع: سلسلة التقييمات — نجوم تنطفي على شاشة جوال، تقييم ينكتب «وصل التغليف متضرر»، عميل جديد يقرأ ويتردد، وبطاقة «ثقة» تنقلب
NN = 'f36'
FIX = {}
IDEA = dict(metaphor='سلسلة التقييمات: تقييم واحد يطفّش العميل اللي بعده', opening='شاشة جوال فيها خمس نجوم تنطفي وحدة وحدة لين 2.1 على بنفسجي',
            techniques='card phone+stars → chat تقييم → card(human) → tag ثقة → full duo → duologo(aerial)+tag → full aerial video',
            palette='purple, off-white chat, lav, lav, duo, dark duo→lav, color aerial', media='صور 4 + فيديو 2', human='سطر 3 (العميل اللي بعده يقرأ التقييم على التابلت)', drawing_scene=None)
L = [
 dict(a=0, b=4, key=1, parts=[dict(t='card', bg='purple', phone=True, m=dict(img='4224967'), card=(250, 560, 580, 620), rot=0, w=dict(kind='stars', at=2), big=[1, 2], small=[0], small2=[3, 4])]),
 dict(a=5, b=12, key=12, parts=[dict(t='chat', m=dict(img='34585139', mode='color'), label='تقييم العميل', chat=[('s', [5, 6, 7, 8, 9, 10, 11, 12])])]),
 dict(a=13, b=19, key=18, parts=[dict(t='card', bg='lav', m=dict(img='4484155', fy=.35), card=(150, 620, 780, 760), rot=2, big=[18, 19], small=[13, 14, 15, 16, 17])]),
 dict(a=20, b=27, key=21, parts=[dict(t='tag', big=[20, 21, 22], small=[23, 24, 25, 26, 27], label='خسرت', tags=[('ثقة', 21, 'navy')])]),
 dict(a=28, b=33, key=31, parts=[dict(t='full', m=dict(img='6895381'), mode='duo', zone='center', tbg='dpur', big=[31], small=[28, 29, 30], small2=[32, 33])]),
 dict(a=34, b=40, key=36, parts=[dict(t='duologo', m=dict(vid='35746044', ss=2.0), mode='duod', small=[34], logo_word=35),
                                 dict(t='tag', at=36, big=[36, 37], small=[38, 39, 40], label='كراتين بوكس ماب', tags=[('سميكة', 36, 'cream'), ('قوية', 37, 'navy')])]),
 dict(a=41, b=47, key=46, parts=[dict(t='full', m=dict(vid='40074525', ss=2.0), mode='color', zone='top', big=[45, 46, 47], small=[41, 42, 43, 44])]),
]
COVER = ('نجمة وحدة', 'بسبب كرتون', dict(img='4224967'))
