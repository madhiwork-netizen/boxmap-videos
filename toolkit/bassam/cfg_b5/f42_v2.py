# -*- coding: utf-8 -*-
# فكرة المقطع: تقرير الموظف — قائمة أعطال بعلامات ✗ حمراء على الكراتين، ثم عدّة العمل الحقيقية (شريط، كرتون) تطلع وحدة وحدة
NN = 'f42'
FIX = {}
IDEA = dict(metaphor='تقرير أعطال الموظف بعلامات ✗ ثم عدّة عمل جاهزة', opening='رف كراتين ينكشف ببلوكات بكسل على أسود',
            techniques='pixel → checks ✗ (photo) → full photo(human) → card tape (photo) → strip → logo(object)+tag → full video',
            palette='black, paper, gray photo, lav, navy, lav→purple, color footage', media='صور 6 + فيديو 1', human='سطر 3 (الموظف: لا تحمّله المسؤولية)', drawing_scene=None)
L = [
 dict(a=0, b=6, key=4, parts=[dict(t='pixel', bg='black', m=dict(img='u:1587293852726-70cdb56c2866'), big=[3, 4], small=[0, 1, 2], small2=[5, 6])]),
 dict(a=7, b=13, key=11, parts=[dict(t='checks', bg='paper', cross=True, m=dict(img='4816480', fy=.6), rows=[[7, 8, 9], [10, 11, 12, 13]], big=[])]),
 dict(a=14, b=20, key=16, parts=[dict(t='full', m=dict(img='4483865', fx=.6, fy=.35), mode='gray', zone='bottom', big=[15, 16], small=[14], small2=[17, 18, 19, 20])]),
 dict(a=21, b=27, key=23, parts=[dict(t='card', bg='lav', m=dict(img='u:1760376208573-49ee415fc66c', zoom=1.2), card=(170, 640, 740, 640), rot=-3, big=[23], small=[21, 22], small2=[24, 25, 26, 27])]),
 dict(a=28, b=33, key=29, parts=[dict(t='strip', bg='navy', m=dict(img='u:1782405183431-893f08e24b1a', fx=.5), big=[28, 29], small2=[30, 31, 32, 33])]),
 dict(a=34, b=40, key=36, parts=[dict(t='logo', m=dict(img='u:1577705998148-6da4f3963bc8', kind='object', color=True), small=[34], logo_word=35, man_w=520, man_top=900),
                                 dict(t='tag', at=36, big=[36, 37], small=[38, 39, 40], label='كراتين بوكس ماب', tags=[('قوية', 36, 'cream'), ('سميكة', 37, 'lime'), ('تكديس', 40, 'navy')])]),
 dict(a=41, b=45, key=42, parts=[dict(t='full', m=dict(vid='6169987', ss=1.0), mode='color', zone='top', big=[41, 42], small2=[43, 44, 45])]),
]
COVER = ('لا تلوم', 'موظفك', dict(img='u:1587293852726-70cdb56c2866'))
