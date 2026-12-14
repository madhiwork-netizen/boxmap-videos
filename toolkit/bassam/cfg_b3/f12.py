# -*- coding: utf-8 -*-
# فكرة المقطع: جبل الجليد — الفاتورة طافية فوق السطح والخسائر الحقيقية تحت الماي، ونكشفها وحدة وحدة
NN = 'f12'
FIX = {}
IDEA = dict(metaphor='جبل الجليد: الفاتورة فوق الماي والخسائر المخفية تحت', opening='كرت فاتورة يطفو فوق سطح ماي كحلي وتطلع أيقونات تحت الموج',
            techniques='water → dmg broken+stamp(css) → full duo photo → outline «؟»(human) → press crush(css) → logo(css)+dmg safe → full video',
            palette='lav/navy split, black, duo, lav, paper css, lav→purple, gray footage', media='صور 3 + فيديو 1', human='سطر 4 (العميل اللي يقرر)')
L = [
 dict(a=0, b=7, key=5, parts=[dict(t='water', m=dict(img='7054757', fy=.5), small=[0, 1, 2, 3], big=[4, 5, 6, 7], hide_at=7)]),
 dict(a=8, b=15, key=9, parts=[dict(t='dmg', bg='black', mode='broken', at=14, stamp='تالف', stamp_at=15, cy=820, big=[9], small=[8], small2=[10, 11, 12, 13, 14, 15])]),
 dict(a=16, b=21, key=19, parts=[dict(t='full', m=dict(img='6169001', fx=.4, fy=.55), mode='duo', zone='center', tbg='dpur', big=[19], small=[16, 17, 18], small2=[20, 21])]),
 dict(a=22, b=30, key=25, parts=[dict(t='outline', bg='lav', m=dict(img='7155762', kind='card', fx=.62, rot=-4), ghost='؟', gdir='rtl', gsize=760, gtop=560, big=[25, 26, 27], small=[22, 23, 24], small2=[28, 29, 30], man_w=640, man_top=930, st=True)]),
 dict(a=31, b=38, key=38, parts=[dict(t='press', bg='paper', crush=True, weights=['20KG', '30KG'], w_at=[34, 36], big=[37, 38], small=[31, 32, 33, 34, 35, 36])]),
 dict(a=39, b=46, key=42, parts=[dict(t='logo', small=[40], logo_word=39),
                                 dict(t='dmg', at=41, bg='lav', mode='safe', cy=900, big=[41, 42], small2=[43, 44, 45, 46])]),
 dict(a=47, b=52, key=52, parts=[dict(t='full', m=dict(vid='6170316', ss=0.5, rate=.6), mode='gray', zone='top', big=[51, 52], small=[47, 48, 49, 50])]),
]
COVER = ('خسائر', 'ما تشوفها', dict(img='7054757', fy=.5))
