# -*- coding: utf-8 -*-
# فكرة المقطع: الصندوق الأسود للرحلة — كاميرا REC على شاحنة، خط زمني لمراحل النقل، عدسة على الكرتون عند الباب، ختم «متضرر»، ولقطة فيديو تحميل الفان
NN = 'f17'
FIX = {}
IDEA = dict(metaphor='الصندوق الأسود للرحلة: العميل ما يشوف الطريق، يشوف النتيجة بس', opening='إطار كاميرا REC بزوايا بيضاء وفلاش فوق صورة شاحنة على الطريق',
            techniques='full+REC+flash → card+timeline مراحل → iris الباب → card+stamp متضرر → card video(human) → duologo+tag → full photo',
            palette='color photo, paper, navy, black, lav, dark duo→lav, color photo', media='صور 6 + فيديو 1', human='سطر 5 (رجل بكاب يحمّل الكراتين للفان — فيديو)', drawing_scene=None)
L = [
 dict(a=0, b=11, key=6, parts=[dict(t='full', m=dict(img='u:1778103617525-76877c583fa5'), mode='color', zone='top', rec=True, flash_at=6, big=[5, 6], small=[0, 1, 2, 3, 4], small2=[7, 8, 9, 10, 11])]),
 dict(a=12, b=17, key=14, parts=[dict(t='card', bg='paper', m=dict(img='7843985', fx=.2, fy=.6, zoom=1.7), card=(150, 560, 780, 640), rot=-1, w=dict(kind='timeline', pauses=[15, 17]), big=[14, 15], small=[12, 13], small2=[16, 17])]),
 dict(a=18, b=23, key=20, parts=[dict(t='iris', bg='navy', m=dict(img='6170463'), open_at=20, cy=1100, big=[19, 20, 21], small=[18], small2=[22, 23])]),
 dict(a=24, b=32, key=27, parts=[dict(t='card', bg='black', m=dict(img='7363092'), card=(150, 600, 780, 700), rot=2, w=dict(kind='stamp', text='متضرر', at=27), big=[26, 27], small=[24, 25], small2=[28, 29, 30, 31, 32])]),
 dict(a=33, b=39, key=36, parts=[dict(t='card', bg='lav', m=dict(vid='6170600', ss=0.5, mode='color'), mode='color', card=(150, 620, 780, 760), rot=-2, big=[35, 36], small=[33, 34], small2=[37, 38, 39])]),
 dict(a=40, b=47, key=44, parts=[dict(t='duologo', m=dict(img='u:1672552226380-486fe900b322'), mode='duod', small=[40], logo_word=41),
                                 dict(t='tag', at=42, big=[42, 43, 44], small=[45, 46, 47], label='كراتين بوكس ماب', tags=[('سماكة', 43, 'cream'), ('قوة', 44, 'navy')])]),
 dict(a=48, b=54, key=50, parts=[dict(t='full', m=dict(img='7843978'), mode='color', zone='top', big=[49, 50], small=[48], small2=[51, 52, 53, 54])]),
]
COVER = ('العميل يشوف', 'النتيجة بس', dict(img='7363092'))
