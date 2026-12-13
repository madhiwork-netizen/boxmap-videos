# -*- coding: utf-8 -*-
# فكرة المقطع: مسابقة واختبار مختبر — سؤال باختيارين ومؤقت، «لا» ضخمة مفرّغة، قائمة فحص بعلامات صح، وعدّاد كيلو يطلع لـ 80KG
NN = 'f51'
FIX = {'إنت': 'أنت', 'شي': 'شيء'}
IDEA = dict(metaphor='مسابقة سؤال + اختبار مختبر بقائمة فحص وعدّاد كيلو', opening='كرت سؤال باختيارين (نعم/لا) ومؤقت يخلص على لافندر',
            techniques='card+quiz → outline «لا» → pixel → checklist → full video → sticker+KG counter(human) → torn+ring',
            palette='lav, black, navy, paper, gray footage, purple, lav', media='صور 7 + فيديو 1', human='سطر 6 (عامل يرص كراتين ثقيلة)')
L = [
 dict(a=0, b=8, key=8, parts=[dict(t='card', bg='lav', m=dict(img='7203775', fy=.6), card=(150, 560, 780, 620), rot=-1.5, w=dict(kind='quiz', opts=['نعم', 'لا'], at=3), big=[7, 8], small=[0, 1, 2, 3, 4, 5, 6])]),
 dict(a=9, b=10, key=10, parts=[dict(t='outline', bg='black', m=dict(img='15373129', kind='card', rot=5), ghost='لا', gdir='rtl', gsize=700, gtop=560, fill_at=10, big=[9, 10], man_w=700)]),
 dict(a=11, b=14, key=13, parts=[dict(t='pixel', bg='navy', m=dict(img='4246110', fy=.55), mode='color', big=[13, 14], small=[11, 12])]),
 dict(a=15, b=20, key=15, parts=[dict(t='checks', bg='paper', m=dict(img='28316095'), rows=[[15], [16, 17], [18, 19]], big=[20])]),
 dict(a=21, b=25, key=24, parts=[dict(t='full', m=dict(vid='37208839', ss=0.2), mode='gray', zone='top', big=[24], small=[21, 22, 23], small2=[25])]),
 dict(a=26, b=33, key=28, parts=[dict(t='sticker', bg='purple', m=dict(img='4487484', crop=(0.6, 0.08, 1.0, 1.0)), big=[26, 27, 28], small2=[29, 30, 31, 32, 33], man_w=620, dx=150,
                                      count=dict(n0=0, n1=80, unit='KG', label='اختبار التحمل', at=31, dur=1.0))]),
 dict(a=34, b=42, key=36, parts=[dict(t='torn', bg='lav', m=dict(img='6169020'), big=[36, 37], small=[34, 35], small2=[38, 39, 40, 41, 42])]),
]
COVER = ('كل الكراتين', 'نفس الشي؟', dict(img='7203775', fy=.6))
