# -*- coding: utf-8 -*-
# فكرة المقطع: صباح الصدمة — مؤشر «سلامة المخزون» ينزل فوق لقطة جوية للمستودع، أسئلة تنقلب، ختم «خطر»، وفاتورة جرد وتعويض
NN = 'f46'
FIX = {}
IDEA = dict(metaphor='صباح الصدمة: مؤشر سلامة المخزون ينهار وتبدأ فاتورة الجرد', opening='مؤشر «سلامة المخزون» ينزل من 100 لـ35 تحت كرت لقطة جوية للمستودع على كحلي',
            techniques='card+gauge ↓(video) → tag أسئلة → card+stamp → receipt → card(human) → duologo(aerial)+tag → full photo',
            palette='navy, lav, black, dark photo+paper, lav, dark duo→lav, color photo', media='صور 4 + فيديو 2', human='سطر 5 (المسؤول بالتابلت: لا تنتظر لين تصير المشكلة)', drawing_scene=None)
L = [
 dict(a=0, b=5, key=5, parts=[dict(t='card', bg='navy', m=dict(vid='29960101', ss=2.0), card=(150, 560, 780, 640), rot=-1, w=dict(kind='gauge', n0=100, n1=35, at=5, label='سلامة المخزون'), big=[4, 5], small=[0, 1, 2, 3])]),
 dict(a=6, b=12, key=10, parts=[dict(t='tag', big=[8, 9, 10], small=[6, 7], small2=[11, 12], label='أول سؤال', tags=[('وش صار؟', 8, 'cream'), ('المنتجات', 10, 'navy')])]),
 dict(a=13, b=19, key=19, parts=[dict(t='card', bg='black', m=dict(img='6170408', fx=.5, fy=.92, zoom=1.9), card=(150, 600, 780, 700), rot=2, w=dict(kind='stamp', text='خطر', at=19), big=[18, 19], small=[13, 14, 15, 16, 17])]),
 dict(a=20, b=25, key=22, parts=[dict(t='receipt', m=dict(img='u:1769596722510-b92780d03424'), small=[], head='بعد التلف', total_label='المجموع', total='− 8,000',
                                      rows=[([20, 21, 22], 'ساعات'), ([23], '− 2,400'), ([24, 25], '− 5,600')])]),
 dict(a=26, b=30, key=30, parts=[dict(t='card', bg='lav', m=dict(img='4487359', fy=.35), card=(150, 620, 780, 760), rot=-2, big=[29, 30], small=[26, 27, 28])]),
 dict(a=31, b=37, key=34, parts=[dict(t='duologo', m=dict(vid='35911111', ss=2.0), mode='duod', small=[31, 32], logo_word=33),
                                 dict(t='tag', at=34, big=[34, 35], small=[36, 37], label='كراتين بوكس ماب', tags=[('قوية', 34, 'cream'), ('سميكة', 35, 'lime'), ('تكديس', 37, 'navy')])]),
 dict(a=38, b=43, key=39, parts=[dict(t='full', m=dict(img='10261153'), mode='color', zone='top', big=[38, 39, 40], small2=[41, 42, 43])]),
]
COVER = ('فتحت المستودع', 'وانصدمت!', dict(img='10261153'))
