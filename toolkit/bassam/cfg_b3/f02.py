# -*- coding: utf-8 -*-
# فكرة المقطع: رزنامة الإيجار — أيام الشهر تتقلّب لين يوم 1 وتجي نفس الفاتورة كل مرة، والحل كراتين ترتفع بدل ما تنفرش على الأرض
NN = 'f02'
FIX = {'شي': 'شيء'}
IDEA = dict(metaphor='رزنامة الإيجار: الأيام تتقلّب لـ 1 وكل شهر نفس الفاتورة، وكراتين تنتقل من الأرض لفوق', opening='رزنامة تقلّب الأيام 28→1 فوق كرت صورة رجل يكتب فاتورة',
            techniques='card+calflip(human) → strip → torn+ring → icons(css) → stackviz morph → logo(css)+tag → full video',
            palette='paper, navy, lav, lav, purple, lav→purple, gray footage', media='صور 3 + فيديو 1', human='سطر 1 (رجل يكتب فاتورة على المكتب)')
L = [
 dict(a=0, b=6, key=6, parts=[dict(t='card', bg='paper', m=dict(img='6169642', fy=.42), card=(150, 560, 780, 840), rot=-1.5, w=dict(kind='calflip', days=['28', '29', '30', '31', '1'], at=5, pos=(110, 1230)), big=[5, 6], small=[0, 1, 2, 3, 4])]),
 dict(a=7, b=11, key=11, parts=[dict(t='strip', bg='navy', m=dict(img='20376766', fx=.5), big=[10, 11], small=[7, 8, 9])]),
 dict(a=12, b=19, key=19, parts=[dict(t='torn', bg='lav', m=dict(img='5505927', fx=.5, fy=.6), big=[18, 19], small=[12, 13, 14, 15, 16, 17], ring=(540, 900, 220))]),
 dict(a=20, b=26, key=26, parts=[dict(t='icons', bg='lav', icons=['box', 'shelf', 'box'], icon_at=[22, 24, 26], iy=860, big=[25, 26], small=[20, 21, 22, 23, 24])]),
 dict(a=27, b=34, key=34, parts=[dict(t='stackviz', bg='purple', mode='morph', at2=33, big=[33, 34], small=[27, 28, 29, 30, 31, 32])]),
 dict(a=35, b=39, key=38, parts=[dict(t='logo', small=[35], logo_word=36),
                                 dict(t='tag', at=37, big=[37, 38], small=[39], label='كراتين بوكس ماب', tags=[('رص', 38, 'cream'), ('تكديس', 39, 'navy')])]),
 dict(a=40, b=46, key=44, parts=[dict(t='full', m=dict(vid='3969002', ss=6.0, rate=.8), mode='gray', zone='top', big=[44, 45, 46], small=[40, 41, 42, 43])]),
]
COVER = ('الإيجار ياكل', 'أرباحك', dict(img='28353121', fy=.5))
