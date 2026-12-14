# -*- coding: utf-8 -*-
# فكرة المقطع: عدّاد المشتركين ينزل بصمت — صندوق اشتراك مفتوح، ختم «متضرر»، رسائل إلغاء هادية، فاتورة دخل سنة ضايع، وفيديو كرتون سليم بالنهاية
NN = '33'
FIX = {'عشرين': '20'}
IDEA = dict(metaphor='عدّاد المشتركين ينزل بصمت: كل كرتون متضرر = اشتراك ملغي', opening='عدّاد «مشتركين» ينزل من 120 لـ100 فوق كرت صورة صندوق مفتوح على كحلي',
            techniques='card+counter ↓ → card(human) → card+stamp متضرر → chat إلغاء → receipt دخل سنة → duologo(video)+strip → full video',
            palette='navy, lav, black, white chat, dark photo+paper, dark duo→navy, color footage', media='صور 5 + فيديو 2', human='سطر 2 (رجل بلحية وجاكيت بني شايل صندوق الطلب عند الباب)', drawing_scene=None)
L = [
 dict(a=0, b=8, key=1, parts=[dict(t='card', bg='navy', m=dict(img='u:1782405183431-893f08e24b1a'), card=(150, 600, 780, 640), rot=-2, w=dict(kind='counter', n0=120, n1=100, unit='', label='المشتركين', at=2, dur=1.0, x=110, y=1130), big=[1, 2, 3], small=[0], small2=[4, 5, 6, 7, 8])]),
 dict(a=9, b=14, key=11, parts=[dict(t='card', bg='lav', m=dict(img='7217922', fx=.42, fy=.45), card=(150, 620, 780, 760), rot=2, big=[11, 12], small=[9, 10], small2=[13, 14])]),
 dict(a=15, b=25, key=20, parts=[dict(t='card', bg='black', m=dict(img='7363092'), card=(150, 600, 780, 700), rot=-2, w=dict(kind='stamp', text='متضرر', at=20), big=[19, 20], small=[15, 16, 17, 18], small2=[21, 22, 23, 24, 25])]),
 dict(a=26, b=32, key=31, parts=[dict(t='chat', m=dict(img='11781094', mode='color'), label='إلغاء الاشتراك', chat=[('s', [26, 27, 28, 29, 30, 31, 32])])]),
 dict(a=33, b=40, key=38, parts=[dict(t='receipt', m=dict(img='7111490'), small=[], head='كل مشترك يروح', total_label='السنة', total='− 1,440',
                                      rows=[([33, 34, 35], '− 1'), ([36, 37, 38], '− 120 × 12'), ([39, 40], '− 1,440')])]),
 dict(a=41, b=51, key=48, parts=[dict(t='duologo', m=dict(vid='6169615', ss=0.5), mode='duod', small=[41, 42, 43], logo_word=44),
                                 dict(t='strip', at=45, bg='navy', m=dict(img='7363116'), big=[47, 48], small=[45, 46], small2=[49, 50, 51])]),
 dict(a=52, b=57, key=57, parts=[dict(t='full', m=dict(vid='7464140', ss=0.3), mode='color', zone='top', big=[56, 57], small=[52, 53, 54, 55])]),
]
COVER = ('خسرت 20', 'مشترك!', dict(img='7363092'))
