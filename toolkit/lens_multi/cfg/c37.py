# -*- coding: utf-8 -*-
# بوكس ماب — سكريبت 37 «هدية المبتعث» بأسلوب «عدسة الكاميرا» — يولّد index.html
NN = 37
LINES = [
    (0, 7, 5, [0, 6]),
    (8, 16, 12, [12, 16]),
    (17, 24, 21, [18, 22]),
    (25, 33, 30, [27, 30]),
    (34, 40, 36, [37]),
    (41, 50, 47, [43, 46, 49]),
    (51, 57, 54, [52, 55]),
]
SEC = ['01 · HOOK', '02 · PROBLEM', '02 · PROBLEM', '02 · PROBLEM', '03 · SOLUTION', '03 · SOLUTION', '03 · SOLUTION']
OVL = [
    dict(t='pill', text='هدية للمبتعث', line=0),
    dict(t='cal', head='الشحن الدولي ينحسب على', a='الوزن', b='الحجم', ws=None, wb=12, line=1),
    dict(t='steps', labels=['كرتون كبير', 'فاتورة', 'مبعثرة'], words=[18, 22, 30], **{'from': 2, 'to': 4}),
    dict(t='ntf', head='فاتورة الشحن · دولي', body='«الحجم رفع السعر»', at=21, line=2),
    dict(t='pill', text='رحلة طويلة', at=31, line=3),
    dict(t='cal', head='عشان تحمي أغراضك', a='كرتون أكبر', b='مقاس مضبوط', ws=37, wb=40, line=4),
    dict(t='lab', head='SIZE FIT', title='تكلفة الشحن', text='مقاس مضبوط', fill=(1, .4), **{'pass': 'FIT ✓'}, chip=46, at=47, w0=47, w1=50, line=5),
    dict(t='ok', text='هدية ثانية له', at=55, line=6),
]
COVER = ('الشحن', 'أغلى من الهدية', 1)
IMGPOS = {}
