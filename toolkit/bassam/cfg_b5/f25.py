# -*- coding: utf-8 -*-
# فكرة المقطع: فاتورة التوسع — مبنى مستودع كبير بالنقاط، إيصال مصاريف (موظفين/مساحة/مخزون)، سؤال «هل تحتاجها؟»، وعدّاد مبيعات يرتفع بالنهاية
NN = 'f25'
FIX = {'شي': 'شيء'}
IDEA = dict(metaphor='فاتورة التوسع: كل توسع يجيب مصاريف، والحل كفاءة التخزين', opening='واجهة مستودع ضخم بنقاط هالفتون تنكشف بالبكسل مع شريط صورة ملوّن',
            techniques='pixel → receipt → card+quiz → card(human) → full video → duologo → card+counter %',
            palette='lav, dark photo+paper, lav, paper, color footage, dark duo, navy', media='صور 6 + فيديو 1', human='سطر 4 (المسؤول يراجع كفاءة التخزين على التابلت)', drawing_scene=None)
L = [
 dict(a=0, b=5, key=5, parts=[dict(t='pixel', bg='navy', m=dict(vid='35569744', ss=1.0), mode='color', big=[4, 5], small=[0, 1, 2, 3])]),
 dict(a=6, b=11, key=8, parts=[dict(t='receipt', m=dict(img='u:1772300704502-410f0fbd43bb'), small=[], head='مصاريف التوسع', total_label='المجموع', total='+ 55,000',
                                     rows=[([6, 7], '+ 12,000'), ([8, 9], '+ 18,000'), ([10, 11], '+ 25,000')])]),
 dict(a=12, b=17, key=17, parts=[dict(t='card', bg='lav', m=dict(img='7845307'), card=(150, 560, 780, 600), rot=1, w=dict(kind='quiz', opts=['لا', 'نعم'], at=15), big=[16, 17], small=[12, 13, 14, 15])]),
 dict(a=18, b=23, key=21, parts=[dict(t='card', bg='paper', m=dict(img='4483942', fy=.3), card=(150, 620, 780, 760), rot=-2, big=[21, 22], small=[18, 19, 20], small2=[23])]),
 dict(a=24, b=29, key=24, parts=[dict(t='full', m=dict(img='u:1770910278198-eed8b040554b'), mode='color', zone='top', big=[24, 25], small2=[26, 27, 28, 29])]),
 dict(a=30, b=35, key=32, parts=[dict(t='duologo', m=dict(img='u:1762427354397-854a52e0ded7'), mode='duod', small=[30], logo_word=31, small2=[32, 33, 34, 35])]),
 dict(a=36, b=42, key=39, parts=[dict(t='card', bg='navy', m=dict(img='11666903', fx=.22), card=(150, 600, 780, 640), rot=2, w=dict(kind='counter', n0=0, n1=40, unit='%+', label='المبيعات', at=38, dur=1.0, x=110, y=1130), big=[38, 39], small=[36, 37], small2=[40, 41, 42])]),
]
COVER = ('توسّعت وزادت', 'مصاريفك؟', dict(img='u:1759310347467-578dfd846229'))
