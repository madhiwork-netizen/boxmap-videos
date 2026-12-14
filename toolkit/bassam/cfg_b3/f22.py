# -*- coding: utf-8 -*-
# فكرة المقطع: النسخة المكررة ×2 — قائمة مراحل الطلب تنشطب، ثم كل شي يتكرر: تكلفة ثانية، شحنة ثانية، كرتون ثاني
NN = 'f22'
FIX = {'اختار': 'اختر'}
IDEA = dict(metaphor='النسخة المكررة ×2: كل تكلفة تنعاد مرتين', opening='قائمة مراحل بعلامات صح (اشتريت/دفعت/جهزت) فوق كرتون مرسوم',
            techniques='checks → full video center → card+counter → full photo(human) → twin ×2(css) → press(css)+duologo → full color',
            palette='paper, gray footage, navy, gray photo, paper, navy→dark duo, color photo', media='صور 4 + فيديو 1', human='سطر 4 (مندوب بالفان يرسل البديل)')
L = [
 dict(a=0, b=5, key=2, parts=[dict(t='checks', bg='paper', rows=[[0, 1], [2, 3], [4, 5]], big=[])]),
 dict(a=6, b=9, key=7, parts=[dict(t='full', m=dict(vid='18380170', ss=0.5), mode='gray', zone='center', tbg='dpur', big=[7], small=[6], small2=[8, 9])]),
 dict(a=10, b=13, key=12, parts=[dict(t='card', bg='navy', m=dict(img='8382613', fx=.5), card=(150, 600, 780, 600), rot=2, w=dict(kind='counter', n0=0, n1=350, unit='ريال', label='', at=12, dur=1.0, x=110, y=1110), big=[12, 13], small=[10, 11])]),
 dict(a=14, b=18, key=16, parts=[dict(t='full', m=dict(img='4487598', fx=.5, fy=.32), mode='gray', zone='bottom', big=[16], small=[14, 15], small2=[17, 18])]),
 dict(a=19, b=24, key=21, parts=[dict(t='twin', bg='paper', at2=21, big=[20, 21], small=[19], small2=[22, 23, 24])]),
 dict(a=25, b=34, key=26, parts=[dict(t='press', bg='navy', w_at=[27, 28, 30], big=[25, 26], small2=[27, 28, 29, 30]),
                                 dict(t='duologo', at=31, m=dict(img='5843172', fy=.6), mode='duod', small=[31, 32], logo_word=33, small2=[34])]),
 dict(a=35, b=41, key=38, parts=[dict(t='full', m=dict(img='12955822', fx=.5), mode='color', zone='top', big=[37, 38], small=[35, 36], small2=[39, 40, 41])]),
]
COVER = ('دفعت مرتين', 'لنفس المنتج', dict(img='12955822', fy=.6))
