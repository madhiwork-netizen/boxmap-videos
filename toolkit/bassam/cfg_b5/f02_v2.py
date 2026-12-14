# -*- coding: utf-8 -*-
# فكرة المقطع: رزنامة الإيجار الحقيقية — صورة رزنامة يوم 30 مدوّر والأيام تتقلّب لـ 1، فاتورة مكررة بعدّاد، مستودع فاضي تدفع عليه، والحل ارتفاع بدل الأرض (صور حقيقية فقط)
NN = 'f02'
FIX = {'شي': 'شيء'}
IDEA = dict(metaphor='رزنامة الإيجار: يوم 30 → 1 ونفس المبلغ كل شهر، ثم الأرض مقابل الارتفاع', opening='كرت صورة رزنامة حقيقية (30 مدوّر) + رزنامة UI تتقلّب 27→1 على ورق',
            techniques='card+calflip → card+counter → torn+ring → full photo(human) → split floor/height(video+photo) → logo(object)+tag → full video',
            palette='paper, navy, lav, gray photo, black, lav→purple, gray footage', media='صور 6 + فيديو 2', human='سطر 4 (عامل بالمستودع: رتّب بطريقة أذكى)', drawing_scene=None)
L = [
 dict(a=0, b=6, key=6, parts=[dict(t='card', bg='paper', m=dict(img='u:1633526543814-9718c8922b7a'), card=(150, 560, 780, 700), rot=-1.5, w=dict(kind='calflip', days=['27', '28', '29', '30', '1'], at=5, pos=(110, 1120)), big=[5, 6], small=[0, 1, 2, 3, 4])]),
 dict(a=7, b=11, key=11, parts=[dict(t='card', bg='navy', m=dict(img='u:1772588627488-cd80adbe891d'), card=(150, 600, 780, 640), rot=2, w=dict(kind='counter', n0=0, n1=15000, unit='ريال', label='إيجار الشهر', at=9, dur=1.0, x=110, y=1130), big=[10, 11], small=[7, 8, 9])]),
 dict(a=12, b=19, key=19, parts=[dict(t='torn', bg='lav', m=dict(img='u:1772305336606-989a457ffbae'), big=[18, 19], small=[12, 13, 14, 15, 16, 17], ring=(540, 980, 200))]),
 dict(a=20, b=26, key=26, parts=[dict(t='full', m=dict(img='4484044', fx=.4, fy=.35), mode='gray', zone='bottom', big=[25, 26], small=[20, 21, 22, 23, 24])]),
 dict(a=27, b=34, key=34, parts=[dict(t='split', bg='black', m=[dict(vid='7205601', ss=0.5, mode='gray'), dict(img='u:1782948603191-065fb15e2e8e', mode='color')], at2=33, labels=('الأرض', 'الارتفاع'), dim_a=True,
                                      big=[33, 34], small=[27, 28, 29, 30, 31, 32])]),
 dict(a=35, b=39, key=38, parts=[dict(t='logo', m=dict(img='u:1656543802898-41c8c46683a7', kind='object', color=True), small=[35], logo_word=36, man_w=560, man_top=900),
                                 dict(t='tag', at=37, big=[37, 38], small=[39], label='كراتين بوكس ماب', tags=[('رص', 38, 'cream'), ('تكديس', 39, 'navy')])]),
 dict(a=40, b=46, key=46, parts=[dict(t='full', m=dict(vid='19896989', ss=4.0), mode='gray', zone='top', big=[44, 45, 46], small=[40, 41, 42, 43])]),
]
COVER = ('الإيجار ياكل', 'أرباحك', dict(img='u:1633526543814-9718c8922b7a'))
