# -*- coding: utf-8 -*-
# فكرة المقطع: فاتورة اكتساب العميل — عدّاد تكلفة العميل فوق شاشة جوال، إيصال إعلان/خصم/محتوى، ختم «متضرر»، غرفة فاضية بديوتون، وفيديو كراتين بالنهاية
NN = 'f29'
FIX = {}
IDEA = dict(metaphor='فاتورة اكتساب العميل: كل الريالات تضيع عند الباب', opening='عدّاد «تكلفة العميل» بالريال يطلع فوق كرت شاشة جوال على كحلي',
            techniques='card+counter ريال → receipt تسويق → card+stamp متضرر → full duo center → card(human) → duologo+strip → full video',
            palette='navy, dark photo+paper, black, dark duo, lav, dark duo→navy, color footage', media='صور 7 + فيديو 1', human='سطر 5 (مندوب بتيشيرت DELIVERY شايل كرتون كبير)', drawing_scene=None)
L = [
 dict(a=0, b=6, key=5, parts=[dict(t='card', bg='navy', m=dict(img='4224967'), card=(150, 600, 780, 640), rot=-2, w=dict(kind='counter', n0=0, n1=85, unit='ريال', label='تكلفة العميل', at=1, dur=1.1, x=110, y=1130), big=[4, 5, 6], small=[0, 1, 2, 3])]),
 dict(a=7, b=11, key=8, parts=[dict(t='receipt', m=dict(img='9736531'), small=[], head='كسب عميل جديد', total_label='المجموع', total='+ 85',
                                     rows=[([7], '+ 40'), ([8], '+ 20'), ([9], '+ 15'), ([10, 11], '+ 10')])]),
 dict(a=12, b=16, key=16, parts=[dict(t='card', bg='black', m=dict(img='6170408', fx=.5, fy=.92, zoom=1.9), card=(150, 600, 780, 700), rot=2, w=dict(kind='stamp', text='متضرر', at=16), big=[15, 16], small=[12, 13, 14])]),
 dict(a=17, b=21, key=19, parts=[dict(t='full', m=dict(img='6835105'), mode='duo', zone='center', tbg='dpur', big=[19, 20], small=[17, 18], small2=[21])]),
 dict(a=22, b=27, key=23, parts=[dict(t='card', bg='lav', m=dict(img='6868184', fx=.5, fy=.4), card=(150, 620, 780, 760), rot=-2, big=[22, 23], small2=[24, 25, 26, 27])]),
 dict(a=28, b=35, key=30, parts=[dict(t='duologo', m=dict(img='11666897'), mode='duod', small=[28], logo_word=29),
                                 dict(t='strip', at=30, bg='navy', m=dict(img='38195854'), big=[30, 31], small2=[32, 33, 34, 35])]),
 dict(a=36, b=41, key=37, parts=[dict(t='full', m=dict(vid='4553195', ss=0.3), mode='color', zone='top', big=[36, 37, 38], small2=[39, 40, 41])]),
]
COVER = ('كم كلّفك', 'العميل؟', dict(img='6170408', fx=.5, fy=.92, zoom=1.6))
