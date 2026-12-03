# -*- coding: utf-8 -*-
# بوكس ماب — سكريبت 38 «العميل ما يهمه الكرتون» بأسلوب «عدسة الكاميرا» — يولّد index.html
NN = 38
LINES = [
    (0, 8, 6, [5, 8]),
    (9, 16, 12, [9, 12]),
    (17, 25, 21, [19, 25]),
    (26, 32, 29, [28, 30]),
    (33, 39, 36, [35, 39]),
    (40, 51, 47, [42, 51]),
    (52, 57, 55, [53, 57]),
]
SEC = ['01 · HOOK', '02 · PROBLEM', '02 · PROBLEM', '02 · PROBLEM', '02 · PROBLEM', '03 · SOLUTION', '03 · SOLUTION']
OVL = [
    dict(t='pill', text='خرافة', at=6, line=0),
    dict(t='cal', head='أول شي يلمسه العميل', a='المنتج', b='الكرتون', ws=16, wb=14, line=1),
    dict(t='steps', labels=['منطعج', 'يتردد', 'إعلانات'], words=[19, 29, 35], **{'from': 2, 'to': 5}),
    dict(t='ntf', head='العميل · الحين', body='«شكله رخيص»', stars=1, ws=28, at=26, line=3),
    dict(t='pill', text='إعلان من جديد', at=34, line=4),
    dict(t='lab', head='FIRST TOUCH', title='أول لمسة', text='كرتون قوي · عميل يرجع', fill=(0, 1), **{'pass': 'PASS ✓'}, chip=45, at=47, w0=48, w1=51, line=5),
    dict(t='ok', text='قيمة منتجك من برا', at=55, line=6),
]
COVER = ('الكرتون', 'يسعّر منتجك', 1)
IMGPOS = {3: '50% 85%', 4: '50% 60%'}
