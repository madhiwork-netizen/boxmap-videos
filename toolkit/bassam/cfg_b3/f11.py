# -*- coding: utf-8 -*-
# فكرة المقطع: رحلة الطلبية — كرت حالة «تم الشحن» ومسار يرسم نفسه، ثم ختم «تالف» ينضرب على الكرتون لحظة الوصول
NN = 'f11'
FIX = {'إنت': 'أنت'}
IDEA = dict(metaphor='رحلة الطلبية بحالة شحن وختم «تالف» عند الوصول', opening='كرت صورة لكرتون على الطريق + شارة «تم الشحن» + مسار ونقطة تتحرك',
            techniques='card+status → card+stamp → strip → chat(video) → torn+ring → duologo → tag → full',
            palette='lav, black, navy, off-white chat, lav, dark duo, lav, color photo', media='صور 6 + فيديو 1', human='سطر 4 (محادثة: تحميل طلب جديد بالفان)')
L = [
 dict(a=0, b=5, key=5, parts=[dict(t='card', bg='lav', m=dict(img='4744757'), card=(150, 620, 780, 700), rot=2, w=dict(kind='status', text='تم الشحن', at=4), big=[4, 5], small=[0, 1, 2, 3])]),
 dict(a=6, b=10, key=9, parts=[dict(t='card', bg='black', m=dict(img='12492301', fx=.26, fy=.63, zoom=1.9), card=(150, 600, 780, 760), rot=-3, w=dict(kind='stamp', text='تالف', at=9), big=[8, 9], small=[6, 7], small2=[10])]),
 dict(a=11, b=15, key=14, parts=[dict(t='strip', bg='navy', m=dict(img='30625278', fx=.88), big=[14, 15], small=[11, 12, 13])]),
 dict(a=16, b=23, key=18, parts=[dict(t='chat', m=dict(vid='4296840', ss=0.2, mode='color'), label='خدمة العملاء', chat=[('s', [16, 17, 18, 19, 20, 21, 22, 23])])]),
 dict(a=24, b=30, key=27, parts=[dict(t='torn', bg='lav', m=dict(img='16549277'), big=[26, 27], small=[24, 25], small2=[28, 29, 30])]),
 dict(a=31, b=38, key=33, parts=[dict(t='duologo', m=dict(img='6169669'), mode='duod', small=[31], logo_word=32),
                                 dict(t='tag', at=33, big=[33, 34], small=[35, 36, 37, 38], label='كراتين بوكس ماب', tags=[('سميكة', 33, 'cream'), ('تكديس', 36, 'lime'), ('أوزان', 37, 'navy')])]),
 dict(a=39, b=45, key=45, parts=[dict(t='full', m=dict(img='4744759', fx=.5), mode='color', zone='top', big=[43, 44, 45], small=[39, 40, 41, 42])]),
]
COVER = ('وصل بس', 'مو نفسه!', dict(img='12492301', fx=.3, fy=.66, zoom=2.1))
