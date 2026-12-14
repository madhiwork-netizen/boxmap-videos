# -*- coding: utf-8 -*-
# فكرة المقطع: الكاميرا شغالة REC — إطار تصوير وفلاش على الطلب عند الباب، عدّاد مشاهدات في شاشة جوال، كرتون يحترق رمز للضرر، ومؤشر سمعة المتجر ينزل
NN = 'f32'
FIX = {}
IDEA = dict(metaphor='الكاميرا شغالة REC: الطلب يتصوّر وينتشر بالمشاهدات وسمعة المتجر تنزل', opening='إطار كاميرا REC بزوايا بيضاء وفلاش فوق صورة كرتون على ممر البيت',
            techniques='full+REC+flash → card phone+counter(video) → torn+ring → card photo(human) → card+gauge → duologo+tag → full video+REC',
            palette='color photo, purple, navy, gray photo, black, dark duo→lav, color footage', media='صور 5 + فيديو 2', human='سطر 4 (التاجر يجهّز الطلب: المشكلة ما عادت بينك وبينه)', drawing_scene=None)
L = [
 dict(a=0, b=6, key=3, parts=[dict(t='full', m=dict(img='5025657', fx=.45), mode='color', zone='top', rec=True, flash_at=3, big=[2, 3, 4], small=[0, 1], small2=[5, 6])]),
 dict(a=7, b=11, key=10, parts=[dict(t='card', bg='purple', phone=True, m=dict(vid='6169086', ss=0.5), card=(250, 560, 580, 620), rot=0, w=dict(kind='counter', n0=0, n1=12400, unit='مشاهدة', label='', at=8, dur=1.4, x=330, y=1110), big=[10, 11], small=[7, 8, 9])]),
 dict(a=12, b=17, key=16, parts=[dict(t='torn', bg='navy', m=dict(img='10973225', fy=.55), big=[15, 16, 17], small=[12, 13, 14], ring=(540, 900, 210))]),
 dict(a=18, b=24, key=19, parts=[dict(t='card', bg='lav', m=dict(img='7289708', fx=.4, fy=.27, zoom=1.55), mode='gray', card=(150, 620, 780, 720), rot=-2, big=[19], small=[18], small2=[20, 21, 22, 23, 24])]),
 dict(a=25, b=30, key=25, parts=[dict(t='card', bg='black', m=dict(img='6169009'), card=(150, 560, 780, 640), w=dict(kind='gauge', n0=96, n1=58, at=28, label='تقييم المتجر'), big=[25, 26], small2=[27, 28, 29, 30])]),
 dict(a=31, b=39, key=34, parts=[dict(t='duologo', m=dict(img='4277794'), mode='duod', small=[31, 32], logo_word=33),
                                 dict(t='tag', at=34, big=[34, 35], small=[36, 37, 38, 39], label='كراتين بوكس ماب', tags=[('قوية', 34, 'cream'), ('سميكة', 35, 'navy')])]),
 dict(a=40, b=46, key=45, parts=[dict(t='full', m=dict(vid='6170601', ss=0.5), mode='color', zone='top', rec=True, big=[44, 45, 46], small=[40, 41, 42, 43])]),
]
COVER = ('عميلك بيصوّر', 'طلبك', dict(img='5025657', fx=.45))
