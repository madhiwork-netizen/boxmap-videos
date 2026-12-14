# -*- coding: utf-8 -*-
# فكرة المقطع: العميل الساكت — صندوق رسائل فاضي ما فيه شكوى، نجوم تنطفي بصمت، وشاشة منقسمة متجرك ↔ منافسك
NN = 'f33'
FIX = {}
IDEA = dict(metaphor='العميل الساكت: لا رسالة ولا شكوى، بس يروح للمنافس', opening='شريط صورة طولي لممر مستودع يطلع من تحت على كحلي والعنوان جنبه',
            techniques='strip → card phone+stars(video) → chat(photo) → split متجرك/منافسك → sticker(human) → duologo+tag → full photo',
            palette='navy, purple, off-white chat, black, purple, dark duo→lav, color photo', media='صور 7 + فيديو 1', human='سطر 5 (رجل بكاب أسود وتيشيرت أبيض شايل كراتين)', drawing_scene=None)
L = [
 dict(a=0, b=9, key=4, parts=[dict(t='strip', bg='navy', m=dict(img='4170172'), big=[3, 4], small=[0, 1, 2], small2=[5, 6, 7, 8, 9])]),
 dict(a=10, b=16, key=16, parts=[dict(t='card', bg='purple', phone=True, m=dict(vid='6169615', ss=0.5), card=(250, 560, 580, 620), rot=0, w=dict(kind='stars', at=16), big=[15, 16], small=[10, 11, 12, 13, 14])]),
 dict(a=17, b=22, key=19, parts=[dict(t='chat', m=dict(img='u:1694885156873-6a0823e14848', mode='gray'), label='الرسائل', chat=[('s', [17, 18, 19, 20, 21, 22])])]),
 dict(a=23, b=29, key=27, parts=[dict(t='split', bg='black', m=[dict(img='31886730', mode='gray'), dict(img='5860937', mode='color')], at2=27, labels=('متجرك', 'منافسك'), dim_a=True,
                                      big=[27, 28, 29], small=[23, 24, 25, 26])]),
 dict(a=30, b=35, key=32, parts=[dict(t='sticker', bg='purple', m=dict(img='5025497', human_only=True), big=[32], small=[30, 31], small2=[33, 34, 35], man_w=680)]),
 dict(a=36, b=42, key=38, parts=[dict(t='duologo', m=dict(img='36126305'), mode='duod', small=[36], logo_word=37),
                                 dict(t='tag', at=38, big=[38, 39], small=[40, 41, 42], label='كراتين بوكس ماب', tags=[('سميكة', 38, 'cream'), ('قوية', 39, 'navy')])]),
 dict(a=43, b=52, key=45, parts=[dict(t='full', m=dict(img='5775099'), mode='color', zone='top', big=[43, 44, 45], small2=[46, 47, 48, 49, 50, 51, 52])]),
]
COVER = ('العميل الساكت', 'أخطر', dict(img='5860937'))
