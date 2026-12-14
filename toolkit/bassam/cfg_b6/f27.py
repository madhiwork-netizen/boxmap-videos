# -*- coding: utf-8 -*-
# فكرة المقطع: عدّاد المساحة المدفوعة — أرضية مستودع فاضية تنكشف بالبكسل، عدّاد إيجار فوق كرتون فاضي مفتوح، فاتورة كهرباء وتشغيل، سؤال «تستغلها؟»، وآخر شي فيديو غرفة الكراتين
NN = 'f27'
FIX = {'إنت': 'أنت'}
IDEA = dict(metaphor='عدّاد المساحة المدفوعة: كل متر فاضي له فاتورة', opening='أرضية مستودع وطبليات كراتين تنكشف ببلوكات بكسل على كحلي',
            techniques='pixel → card+counter ريال → receipt مصاريف → card+quiz → card(human) → duologo+tag → full video',
            palette='navy, navy, dark photo+paper, lav, paper, dark duo→lav, color footage', media='صور 6 + فيديو 1', human='سطر 5 (رجل بكاب أسود ولحية شايل كرتونين: ابدأ بتحسين الرص)', drawing_scene=None)
L = [
 dict(a=0, b=5, key=1, parts=[dict(t='pixel', bg='navy', m=dict(img='16955622', fy=.7), mode='color', big=[0, 1], small2=[2, 3, 4, 5])]),
 dict(a=6, b=10, key=8, parts=[dict(t='card', bg='navy', m=dict(img='u:1573376670329-0261ea9fde97'), card=(150, 600, 780, 640), rot=2, w=dict(kind='counter', n0=0, n1=12000, unit='ريال', label='إيجار الشهر', at=8, dur=1.0, x=110, y=1130), big=[7, 8], small=[6], small2=[9, 10])]),
 dict(a=11, b=14, key=12, parts=[dict(t='receipt', m=dict(img='6170157'), small=[], head='مصاريف المساحة', total_label='كل شهر', total='+ 4,200',
                                      rows=[([11, 12], '+ 2,400'), ([13, 14], '+ 1,800')])]),
 dict(a=15, b=21, key=18, parts=[dict(t='card', bg='lav', m=dict(img='7843989', fx=.15, fy=.55, zoom=1.6), card=(150, 560, 780, 600), rot=1, w=dict(kind='quiz', opts=['لا', 'نعم'], at=19), big=[17, 18], small=[15, 16], small2=[19, 20, 21])]),
 dict(a=22, b=26, key=25, parts=[dict(t='card', bg='paper', m=dict(img='5025652', fx=.6), card=(150, 620, 780, 760), rot=-2, big=[24, 25], small=[22, 23], small2=[26])]),
 dict(a=27, b=33, key=31, parts=[dict(t='duologo', m=dict(img='6169022', fy=.2), mode='duod', small=[27], logo_word=28),
                                 dict(t='tag', at=29, big=[29, 30, 31], small=[32, 33], label='كراتين بوكس ماب', tags=[('تستغل', 30, 'cream'), ('الارتفاع', 31, 'navy')])]),
 dict(a=34, b=40, key=40, parts=[dict(t='full', m=dict(vid='4569914', ss=1.0), mode='color', zone='top', big=[39, 40], small=[34, 35, 36, 37, 38])]),
]
COVER = ('تدفع على', 'مساحة فاضية', dict(img='16955622', fy=.7))
