# -*- coding: utf-8 -*-
# فكرة المقطع: منحنى النمو مقابل الإيجار — عدّاد مبيعات يطلع فوق شاحنة على الطريق، عدسة تنفتح على غرفة مليانة، فاتورة إيجار ترتفع، ختم «عشوائي»، وآخر لقطة فيديو كراتين بشمس الغرفة
NN = 'f07'
FIX = {'شي': 'شيء'}
IDEA = dict(metaphor='منحنى النمو: المبيعات تطلع والإيجار يلحقها إذا الرص غلط', opening='عدّاد مبيعات %+ يطلع فوق كرت صورة شاحنة على الطريق على كحلي',
            techniques='card+counter % → iris → receipt إيجار → card+stamp عشوائي → card(human) → duologo → full video',
            palette='navy, black, dark photo+paper, paper, lav, dark duo, color footage', media='صور 6 + فيديو 1', human='سطر 5 (رجل بكاب ولحية شايل كرتون FRAGILE: الكرتون القوي يعطيك فرصة)', drawing_scene=None)
L = [
 dict(a=0, b=2, key=1, parts=[dict(t='card', bg='navy', m=dict(img='u:1694113372786-2553caec0c76', fy=.85), card=(150, 600, 780, 640), rot=-2, w=dict(kind='counter', n0=0, n1=40, unit='%+', label='المبيعات', at=1, dur=0.8, x=110, y=1130), big=[1, 2], small=[0])]),
 dict(a=3, b=9, key=9, parts=[dict(t='iris', bg='black', m=dict(img='u:1609143739217-01b60dad1c67', fy=.6), open_at=8, cy=1100, big=[8, 9], small=[3, 4, 5, 6, 7])]),
 dict(a=10, b=16, key=16, parts=[dict(t='receipt', m=dict(img='15086618'), small=[10, 11], head='فاتورة المستودع', total_label='الإيجار', total='+ 18,000',
                                      rows=[([12, 13], '+ 40%'), ([14, 15, 16], '+ 18,000')])]),
 dict(a=17, b=22, key=21, parts=[dict(t='card', bg='paper', m=dict(img='36504458', fy=.55), card=(150, 600, 780, 700), rot=2, w=dict(kind='stamp', text='عشوائي', at=21), big=[20, 21], small=[17, 18, 19], small2=[22])]),
 dict(a=23, b=29, key=29, parts=[dict(t='card', bg='lav', m=dict(img='6170413', fy=.35), card=(150, 620, 780, 760), rot=-2, big=[27, 28, 29], small=[23, 24, 25, 26])]),
 dict(a=30, b=34, key=32, parts=[dict(t='duologo', m=dict(img='38195854'), mode='duod', small=[30, 31, 32, 33], logo_word=34)]),
 dict(a=35, b=39, key=36, parts=[dict(t='full', m=dict(vid='4553294', ss=0.0), mode='color', zone='top', big=[35, 36], small2=[37, 38, 39])]),
]
COVER = ('كبّر تجارتك', 'مو إيجارك', dict(img='u:1609143739217-01b60dad1c67'))
