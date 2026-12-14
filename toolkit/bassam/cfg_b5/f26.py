# -*- coding: utf-8 -*-
# فكرة المقطع: عدّاد إعادة التغليف — سؤال ينكتب، عدّاد مرات إعادة، قائمة ✗ للأسباب، وفاتورة وقت وتكلفة لكل إعادة
NN = 'f26'
FIX = {'شي': 'شيء', 'اختار': 'اختر'}
IDEA = dict(metaphor='عدّاد إعادة التغليف: نفس الطلبية تتغلّف مرتين وثلاث', opening='سؤال ينكتب حرف حرف كأنه رسالة تحت صورة رفوف غرفة تخزين',
            techniques='chat(photo) → card+counter مرات → checks ✗ → receipt → card(human) → duologo+tag → full aerial video',
            palette='off-white chat, navy, paper, dark photo+paper, paper, dark duo→lav, color aerial', media='صور 5 + فيديو 1', human='سطر 5 (المندوب يشيل الكراتين: اختر كرتون مناسب)', drawing_scene=None)
L = [
 dict(a=0, b=7, key=4, parts=[dict(t='chat', m=dict(img='9736531', mode='color'), label='سؤال', chat=[('s', [0, 1, 2, 3, 4, 5, 6, 7])])]),
 dict(a=8, b=12, key=9, parts=[dict(t='card', bg='navy', m=dict(img='11666897'), card=(150, 600, 780, 640), rot=2, w=dict(kind='counter', n0=1, n1=3, unit='مرات', label='تغليف نفس الطلبية', at=9, dur=0.8, x=110, y=1130), big=[9, 10], small=[8], small2=[11, 12])]),
 dict(a=13, b=22, key=16, parts=[dict(t='checks', bg='paper', cross=True, m=dict(img='6170410', fx=.36, fy=.85, zoom=2.2), rows=[[13, 14, 15, 16], [17, 18, 19, 20, 21, 22]], big=[])]),
 dict(a=23, b=29, key=28, parts=[dict(t='receipt', m=dict(img='u:1790707760431-e1620c37c993'), small=[], head='كل إعادة تغليف', total_label='الخسارة', total='وقت + تكلفة',
                                      rows=[([23, 24, 25], '× 1'), ([26, 27], '15 دقيقة'), ([28, 29], '+ 12 ريال')])]),
 dict(a=30, b=35, key=32, parts=[dict(t='card', bg='paper', m=dict(img='6169059', fy=.45), card=(150, 620, 780, 760), rot=-2, big=[31, 32], small=[30], small2=[33, 34, 35])]),
 dict(a=36, b=42, key=38, parts=[dict(t='duologo', m=dict(img='u:1790707760428-9647bab25bef'), mode='duod', small=[36], logo_word=37),
                                 dict(t='tag', at=38, big=[38, 39], small=[40, 41, 42], label='كراتين بوكس ماب', tags=[('قوية', 38, 'cream'), ('سميكة', 39, 'lime'), ('أوزان', 41, 'navy')])]),
 dict(a=43, b=50, key=44, parts=[dict(t='full', m=dict(vid='31635295', ss=2.0), mode='color', zone='top', big=[43, 44, 45], small2=[46, 47, 48, 49, 50])]),
]
COVER = ('فريقك يعيد', 'التغليف!', dict(img='11666897'))
