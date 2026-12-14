# -*- coding: utf-8 -*-
# فكرة المقطع: اختبار المدة الطويلة — شريط كرتون نقل طولي، رزنامة تعدّ الشهور، قائمة ✗ للكرتون الضعيف، ومؤشر «مناسب للوزن» يرتفع
NN = 'f06'
FIX = {'اختار': 'اختر'}
IDEA = dict(metaphor='اختبار المدة الطويلة: الشهور تمشي والكرتون الضعيف ينهار', opening='شريط صورة طولي لكرتون مكتوب عليه بيانات النقل يطلع من تحت على كحلي',
            techniques='strip → card+calflip شهور → checks ✗ → card(human) → card+gauge → duologo+tag → full aerial video',
            palette='navy, paper, paper, lav, navy, dark duo→lav, color aerial', media='صور 5 + فيديو 1', human='سطر 4 (العامل: تعيد ترتيب المخزون من جديد)', drawing_scene=None)
L = [
 dict(a=0, b=6, key=2, parts=[dict(t='strip', bg='navy', m=dict(img='7464234', fx=.5), big=[2, 3], small=[0, 1], small2=[4, 5, 6])]),
 dict(a=7, b=11, key=11, parts=[dict(t='card', bg='paper', m=dict(img='u:1736507748808-31bb64ce6fcc', fy=.62), card=(150, 560, 780, 700), rot=2, w=dict(kind='calflip', days=['1', '3', '6', '9', '12'], at=11, pos=(110, 1120)), big=[10, 11], small=[7, 8, 9])]),
 dict(a=12, b=17, key=13, parts=[dict(t='checks', bg='paper', cross=True, m=dict(img='u:1577702313310-f2e3529b3cfd'), rows=[[12, 13], [14, 15], [16, 17]], big=[])]),
 dict(a=18, b=24, key=21, parts=[dict(t='card', bg='lav', m=dict(img='4484149', fy=.35), card=(150, 620, 780, 760), rot=-2, big=[20, 21, 22], small=[18, 19], small2=[23, 24])]),
 dict(a=25, b=31, key=28, parts=[dict(t='card', bg='navy', m=dict(img='12585840'), card=(150, 560, 780, 640), w=dict(kind='gauge', n0=30, n1=95, at=28, label='مناسب للوزن'), big=[27, 28, 29], small=[25, 26], small2=[30, 31])]),
 dict(a=32, b=37, key=35, parts=[dict(t='duologo', m=dict(img='u:1714627798569-b3e36d409c4b'), mode='duod', small=[], logo_word=32, small2=[33]),
                                 dict(t='tag', at=34, big=[34, 35, 36], small=[37], label='كراتين بوكس ماب', tags=[('سميكة', 35, 'cream'), ('قوية', 36, 'lime'), ('تكديس', 37, 'navy')])]),
 dict(a=38, b=42, key=39, parts=[dict(t='full', m=dict(vid='35570661', ss=2.0), mode='color', zone='top', big=[38, 39], small2=[40, 41, 42])]),
]
COVER = ('مو أي كرتون', 'يخزّن!', dict(img='7464234'))
