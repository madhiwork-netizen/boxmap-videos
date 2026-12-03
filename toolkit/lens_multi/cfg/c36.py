# -*- coding: utf-8 -*-
# بوكس ماب — سكريبت 36 «المتجر المنزلي» بأسلوب «عدسة الكاميرا» — يولّد index.html
NN = 36
# (أول كلمة، آخر كلمة، بداية السطر الكبير، الكلمات المهمة)
LINES = [
    (0, 5, 2, [2]),
    (6, 12, 9, [8]),
    (13, 19, 16, [17]),
    (20, 25, 22, [25]),
    (26, 37, 33, [35]),
    (38, 43, 41, [43]),
    (44, 49, 47, [46]),
]
SEC = ['01 · HOOK', '02 · PROBLEM', '02 · PROBLEM', '02 · PROBLEM', '03 · SOLUTION', '03 · SOLUTION', '03 · SOLUTION']
OVL = [
    dict(t='pill', text='بيت ولا مستودع؟', line=0),
    dict(t='pill', text='قبل', line=1),
    dict(t='steps', labels=['الأرض', 'الكنب', 'الممر'], words=[15, 17, 19], **{'from': 2, 'to': 4}),
    dict(t='cal', head='تجهيز الطلبات', a='سريع', b='بطيء', ws=24, wb=25, line=3),
    dict(t='lab', head='SPACE CHECK', title='الهدر في المساحة', text='رص أعلى · مساحة أقل', fill=(1, .22), **{'pass': 'SAVED ✓'}, chip=31, at=33, w0=34, w1=37, line=4),
    dict(t='pill', text='بعد', line=5),
    dict(t='ok', text='رجع لك بيتك', at=46, line=6),
]
COVER = ('المتجر', 'أكل البيت', 1)
IMGPOS = {1: '50% 72%', 4: '50% 88%'}
