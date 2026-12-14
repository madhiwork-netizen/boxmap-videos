# -*- coding: utf-8 -*-
# فكرة المقطع: رحلة شحنة وحدة بفاتورتها — حالة «تم الشحن»، ختم «متضرر» على المنتج، فاتورة تعويض واستبدال، وعدّاد شحن من جديد
NN = 'f14'
FIX = {}
IDEA = dict(metaphor='شحنة وحدة وفاتورتها: تعويض + استبدال + شحن ثاني', opening='كرت صورة كراتين داخل الفان مع شارة «تم الشحن» ومسار يرسم نفسه على لافندر',
            techniques='card+status → card+stamp → receipt → card+counter → card(human) → duologo+tag → full video',
            palette='lav, black, dark photo+paper, navy, paper, dark duo→lav, color footage', media='صور 6 + فيديو 1', human='سطر 5 (التاجر يراجع: التغليف ما كان بالمستوى)', drawing_scene=None)
L = [
 dict(a=0, b=6, key=6, parts=[dict(t='card', bg='lav', m=dict(img='5025512', fx=.42, zoom=1.15), card=(150, 620, 780, 700), rot=2, w=dict(kind='status', text='تم الشحن', at=3), big=[5, 6], small=[0, 1, 2, 3, 4])]),
 dict(a=7, b=11, key=11, parts=[dict(t='card', bg='black', m=dict(img='9594425'), card=(150, 600, 780, 700), rot=-2, w=dict(kind='stamp', text='متضرر', at=11), big=[10, 11], small=[7, 8, 9])]),
 dict(a=12, b=16, key=14, parts=[dict(t='receipt', m=dict(img='7054757'), small=[], head='فاتورة الطلب', total_label='الخسارة', total='− 1,700',
                                      rows=[([12, 13, 14], '− 850'), ([15, 16], '− 850')])]),
 dict(a=17, b=22, key=19, parts=[dict(t='card', bg='navy', m=dict(img='u:1789130963347-cc572f0e9be0'), card=(150, 600, 780, 640), rot=2, w=dict(kind='counter', n0=0, n1=95, unit='ريال', label='شحن من جديد', at=19, dur=0.9, x=110, y=1130), big=[19, 20, 21], small=[17, 18], small2=[22])]),
 dict(a=23, b=30, key=26, parts=[dict(t='card', bg='paper', m=dict(img='7534794', fx=.55, fy=.4), card=(150, 620, 780, 720), rot=-2, big=[26], small=[23, 24, 25], small2=[27, 28, 29, 30])]),
 dict(a=31, b=37, key=34, parts=[dict(t='duologo', m=dict(img='4481326'), mode='duod', small=[31], logo_word=32, small2=[33]),
                                 dict(t='tag', at=34, big=[34, 35], small=[36, 37], label='كراتين بوكس ماب', tags=[('حماية', 34, 'cream'), ('سماكة', 36, 'lime'), ('قوة', 37, 'navy')])]),
 dict(a=38, b=44, key=43, parts=[dict(t='full', m=dict(vid='6169419', ss=0.5), mode='color', zone='top', big=[42, 43, 44], small=[38, 39, 40, 41])]),
]
COVER = ('شحنة وحدة', 'تكلّفك كثير', dict(img='9594425'))
