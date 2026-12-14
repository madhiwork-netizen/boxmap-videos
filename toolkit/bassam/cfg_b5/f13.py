# -*- coding: utf-8 -*-
# فكرة المقطع: تحقيق «مين السبب؟» — رسالة العميل الغاضبة، علامة استفهام تنختم على الكرتون، قائمة أسئلة تنعلّم، ومؤشر حماية الشحنة يرتفع
NN = 'f13'
FIX = {'اختار': 'اختر'}
IDEA = dict(metaphor='تحقيق مين السبب: شركة الشحن ولا الكرتون؟', opening='رسالة عميل تنكتب حرف حرف تحت لقطة كراتين عند رصيف التحميل',
            techniques='chat(photo) → card+stamp ؟(human) → checks → card+gauge → full video → duologo+tag → full photo',
            palette='off-white chat, navy, paper, purple, color footage, dark duo→lav, color photo', media='صور 6 + فيديو 1', human='سطر 2 (المندوب يكتب على الكرتون: سألت نفسك عن الكرتون؟)', drawing_scene=None)
L = [
 dict(a=0, b=7, key=5, parts=[dict(t='chat', m=dict(img='12585837', mode='color'), label='العميل', chat=[('s', [0, 1, 2, 3, 4, 5, 6, 7])])]),
 dict(a=8, b=14, key=12, parts=[dict(t='card', bg='navy', m=dict(img='6169048', fx=.6), card=(150, 600, 780, 700), rot=-2, w=dict(kind='stamp', text='؟', at=12), big=[12], small=[8, 9, 10, 11], small2=[13, 14])]),
 dict(a=15, b=21, key=17, parts=[dict(t='checks', bg='paper', m=dict(img='u:1672552226669-f6c3041972ea'), rows=[[15, 16, 17, 18], [19, 20, 21]], big=[])]),
 dict(a=22, b=28, key=27, parts=[dict(t='card', bg='purple', m=dict(img='4487363'), card=(150, 560, 780, 640), w=dict(kind='gauge', n0=20, n1=95, at=27, label='حماية الشحنة'), big=[27, 28], small=[22, 23, 24, 25, 26])]),
 dict(a=29, b=36, key=35, parts=[dict(t='full', m=dict(vid='10472351', ss=0.3), mode='color', zone='top', big=[34, 35, 36], small=[29, 30, 31, 32, 33])]),
 dict(a=37, b=41, key=40, parts=[dict(t='duologo', m=dict(img='27111449'), mode='duod', small=[37, 38], logo_word=39),
                                 dict(t='tag', at=40, big=[40, 41], small=[], label='كراتين بوكس ماب', tags=[('قوية', 40, 'cream'), ('سميكة', 41, 'navy')])]),
 dict(a=42, b=46, key=43, parts=[dict(t='full', m=dict(img='u:1638847868668-a05a2f69622f'), mode='color', zone='top', big=[42, 43, 44], small2=[45, 46])]),
]
COVER = ('لا تلوم', 'شركة الشحن', dict(img='12585837'))
