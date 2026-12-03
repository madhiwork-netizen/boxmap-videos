# -*- coding: utf-8 -*-
# بوكس ماب — سكريبت 39 «سيارة التوزيع» بأسلوب «عدسة الكاميرا» — يولّد index.html
NN = 39
LINES = [
    (0, 8, 5, [6, 8]),
    (9, 15, 12, [13, 15]),
    (16, 24, 21, [18, 24]),
    (25, 30, 28, [25, 28]),
    (31, 36, 34, [32, 34]),
    (37, 47, 42, [43, 46]),
    (48, 56, 53, [53, 56]),
]
SEC = ['01 · HOOK', '02 · PROBLEM', '02 · PROBLEM', '02 · PROBLEM', '02 · PROBLEM', '03 · SOLUTION', '03 · SOLUTION']
OVL = [
    dict(t='pill', text='سيارة التوزيع', line=0),
    dict(t='cal', head='ارتفاع الرص', a='متوسط', b='لين السقف', ws=14, wb=15, line=1),
    dict(t='steps', labels=['مطب', 'ينطبق', 'مرتجع'], words=[18, 25, 32], **{'from': 2, 'to': 5}),
    dict(t='ntf', head='المندوب · الحين', body='«العلب انكسرت وسالت»', at=26, line=3),
    dict(t='cal', head='حالة الطلب', a='تم التسليم', b='مرفوض', ws=32, wb=33, line=4),
    dict(t='lab', head='STACK TEST', title='اختبار الرص', count=(0, 80), unit='كيلو', fill=(0, 1), **{'pass': 'PASS ✓'}, chip=39, at=42, w0=43, w1=47, line=5),
    dict(t='ok', text='رجعت فاضية من البيع', at=53, line=6),
]
COVER = ('رجعت', 'بنص البضاعة', 1)
IMGPOS = {7: '50% 66%'}
