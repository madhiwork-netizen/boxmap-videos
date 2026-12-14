# -*- coding: utf-8 -*-
# فكرة المقطع: إيصال الطلب يتكرر — إيصال ينطبع بخطوات الطلب، ثم كل شي ينعاد: تكلفة جديدة، شحنة بديلة من الفان، ورقم x2 ضخم ورا الكرتون
NN = 'f22'
FIX = {'اختار': 'اختر'}
IDEA = dict(metaphor='إيصال الطلب ينطبع مرتين: كل تكلفة تنعاد x2', opening='إيصال ورقي ينطبع سطر سطر (اشتريت/دفعت/جهزت) فوق صورة كراتين معتمة',
            techniques='receipt → pixel → card+counter → card+status(human) → outline x2 (photo cutout) → strip+duologo → full photo',
            palette='dark photo+paper receipt, navy, purple, navy, paper, navy→dark duo, color photo', media='صور 8', human='سطر 4 (مندوب عند الفان يرسل البديل)', drawing_scene=None)
L = [
 dict(a=0, b=5, key=2, parts=[dict(t='receipt', m=dict(img='7217904'), small=[], head='طلب رقم 1024', total_label='الحالة', total='جاهز',
                                    rows=[([0, 1], '✓'), ([2, 3], '✓'), ([4, 5], '✓')])]),
 dict(a=6, b=9, key=7, parts=[dict(t='pixel', bg='navy', m=dict(img='7464700'), mode='color', big=[7], small=[6], small2=[8, 9])]),
 dict(a=10, b=13, key=12, parts=[dict(t='card', bg='purple', m=dict(img='u:1771758249853-415175dc29b9'), card=(150, 600, 780, 600), rot=2, w=dict(kind='counter', n0=0, n1=350, unit='ريال', label='تكلفة جديدة', at=12, dur=1.0, x=110, y=1110), big=[12, 13], small=[10, 11])]),
 dict(a=14, b=18, key=16, parts=[dict(t='card', bg='navy', m=dict(img='6169663', fx=.55, fy=.5), card=(150, 620, 780, 700), rot=-2, w=dict(kind='status', text='شحنة بديلة', at=16), big=[16], small=[14, 15], small2=[17, 18])]),
 dict(a=19, b=24, key=21, parts=[dict(t='outline', bg='paper', m=dict(img='u:1772546553716-223166b787d2', kind='object', color=True), ghost='x2', gsize=520, gtop=660, big=[20, 21], small=[19], small2=[22, 23, 24], man_w=640, man_top=1080)]),
 dict(a=25, b=34, key=26, parts=[dict(t='strip', bg='navy', m=dict(img='u:1777026321659-64941fb943dd'), big=[25, 26], small2=[27, 28, 29, 30]),
                                 dict(t='duologo', at=31, m=dict(img='u:1684695749267-233af13276d0'), mode='duod', small=[31, 32], logo_word=33, small2=[34])]),
 dict(a=35, b=41, key=38, parts=[dict(t='full', m=dict(img='29454379'), mode='color', zone='top', big=[37, 38], small=[35, 36], small2=[39, 40, 41])]),
]
COVER = ('دفعت مرتين', 'لنفس المنتج', dict(img='7464700'))
