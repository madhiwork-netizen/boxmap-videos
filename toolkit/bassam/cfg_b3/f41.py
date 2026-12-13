# -*- coding: utf-8 -*-
# فكرة المقطع: يوم التاجر على الساعة — عقارب تدور فوق غرفة التغليف، وشريط وقت يوقف كل شوي، وعدّاد دقايق ضايعة يتراكم
NN = 'f41'
FIX = {}
IDEA = dict(metaphor='الوقت: ساعة تدور + شريط وقت يتوقف + دقايق ضايعة تتراكم', opening='ساعة حائط تدور فوق كرت فيديو غرفة التغليف على بنفسجي صلب',
            techniques='card+clock(video) → card+timeline pauses → split swap → card+counter(video) → full duo video(human) → logo(object) → sticker+weights → full video',
            palette='purple, paper, navy, lav, duo, lav→purple, lav, gray footage', media='صور 5 + فيديو 4', human='سطر 5 (عامل ماشي بالكرتون بين الرفوف)')
L = [
 dict(a=0, b=5, key=4, parts=[dict(t='card', bg='purple', m=dict(vid='6169986', ss=0.5), card=(150, 600, 780, 720), w=dict(kind='clock', r=170, pos=(640, 1180), turns=5), big=[3, 4], small=[0, 1, 2], small2=[5])]),
 dict(a=6, b=13, key=12, parts=[dict(t='card', bg='paper', m=dict(img='4246242'), card=(150, 600, 780, 640), rot=1.5, w=dict(kind='timeline', pauses=[8, 12]), big=[10, 11, 12], small=[6, 7, 8, 9], small2=[13])]),
 dict(a=14, b=18, key=18, parts=[dict(t='split', bg='navy', m=[dict(img='7203699', mode='gray'), dict(img='u:1573376671258-62ee7b68c853', mode='color')], at2=18, labels=('', ''), dim_a=True, big=[17, 18], small=[14, 15, 16])]),
 dict(a=19, b=24, key=21, parts=[dict(t='card', bg='lav', m=dict(vid='7205601', ss=0.3), card=(150, 600, 780, 640), rot=-1.5, w=dict(kind='counter', n0=0, n1=45, unit='دقيقة', label='وقت ضايع اليوم', at=21, dur=1.2, x=110, y=1150), big=[21], small=[19, 20], small2=[22, 23, 24])]),
 dict(a=25, b=31, key=28, parts=[dict(t='full', m=dict(vid='4292299', ss=1.0, fx=.4), mode='duo', zone='center', tbg='dpur', big=[28], small=[25, 26, 27], small2=[29, 30, 31])]),
 dict(a=32, b=38, key=35, parts=[dict(t='logo', m=dict(img='4744742', kind='card', fy=.6, rot=-4), small=[33], logo_word=32, man_w=560, man_top=820),
                                 dict(t='sticker', at=34, bg='lav', m=dict(img='4744754', kind='object'), fly='weights', big=[35, 36], small=[34], small2=[37, 38], man_w=640,
                                      fly_pos=[(540, 900, -6), (430, 760, 8), (650, 640, -10)])]),
 dict(a=39, b=47, key=43, parts=[dict(t='full', m=dict(vid='6169121', ss=0.0), mode='gray', zone='top', big=[43, 44], small=[39, 40, 41, 42], small2=[45, 46, 47])]),
]
COVER = ('يومك كله', 'تغليف؟', dict(img='4246242'))
