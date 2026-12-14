# -*- coding: utf-8 -*-
# فكرة المقطع: دفتر التعويضات — بطاقة سؤال تنقلب، عدّاد مرات التعويض فوق كومة كراتين منهارة، أوراق ممزقة بدائرة، فاتورة الشحن والوقت، وفيديو رفوف بالنهاية
NN = 'f18'
FIX = {}
IDEA = dict(metaphor='دفتر التعويضات: كل تعويض له فاتورة أكبر من قيمة المنتج', opening='بطاقة «كم مرة؟ / عوضت» تنقلب على لافندر',
            techniques='tag سؤال → card+counter مرات → torn+ring أوراق → receipt → card(human) → duologo+tag → full video',
            palette='lav, navy, lav, dark photo+paper, paper, dark duo→lav, gray footage', media='صور 6 + فيديو 1', human='سطر 5 (رجل بتيشيرت أخضر شايل كرتونين يغطون وجهه)', drawing_scene=None)
L = [
 dict(a=0, b=8, key=4, parts=[dict(t='tag', big=[2, 3, 4], small=[0, 1], small2=[5, 6, 7, 8], label='سؤال للتجار', tags=[('كم مرة؟', 2, 'cream'), ('عوّضت', 4, 'navy')])]),
 dict(a=9, b=11, key=10, parts=[dict(t='card', bg='navy', m=dict(img='u:1773125929765-99d4d67e831d'), card=(150, 600, 780, 640), rot=2, w=dict(kind='counter', n0=1, n1=7, unit='مرات', label='تعويض', at=9, dur=1.0, x=110, y=1130), big=[9, 10, 11])]),
 dict(a=12, b=16, key=13, parts=[dict(t='torn', bg='lav', m=dict(img='u:1771758249853-415175dc29b9'), big=[13, 14], small=[12], small2=[15, 16], ring=(540, 900, 210))]),
 dict(a=17, b=22, key=19, parts=[dict(t='receipt', m=dict(img='7111592'), small=[], head='فوق قيمة المنتج', total_label='كل تعويض', total='+ 90',
                                      rows=[([17, 18, 19], '+ 45'), ([20], '+ 25'), ([21, 22], '+ 20')])]),
 dict(a=23, b=28, key=28, parts=[dict(t='card', bg='paper', m=dict(img='4498126', fy=.4), card=(150, 620, 780, 760), rot=-2, big=[27, 28], small=[23, 24, 25, 26])]),
 dict(a=29, b=36, key=31, parts=[dict(t='duologo', m=dict(img='29454378'), mode='duod', small=[29], logo_word=30),
                                 dict(t='tag', at=31, big=[31, 32], small=[33, 34, 35, 36], label='كراتين بوكس ماب', tags=[('قوية', 31, 'cream'), ('سميكة', 32, 'navy')])]),
 dict(a=37, b=43, key=38, parts=[dict(t='full', m=dict(vid='6169086', ss=0.3), mode='gray', zone='top', big=[37, 38], small2=[39, 40, 41, 42, 43])]),
]
COVER = ('كم مرة', 'عوّضت عميل؟', dict(img='u:1773125929765-99d4d67e831d'))
