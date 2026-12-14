# -*- coding: utf-8 -*-
# فكرة المقطع: اختبار الـ81 كيلو — عدّاد يطلع لـ81، «مستحيل!»، قائمة الاختبار، ثم تركيب صورتين حقيقيتين: رجل واقف فوق كرتون وعدّاد الوزن، وختم «سليم»
NN = 'f55'
FIX = {'واحد': '81', 'وثمانين': ''}
IDEA = dict(metaphor='اختبار الـ81 كيلو: رجل فوق كرتون والنتيجة سليم', opening='عدّاد كيلو يطلع من 0 لـ81 فوق كرت صورة رصيف تحميل فاضي على كحلي',
            techniques='card+counter KG → tag مستحيل → checks → stand (تركيب رجل فوق كرتون، صور حقيقية) → card+stamp سليم → duologo → full aerial video',
            palette='navy, lav, paper, lav, black, dark duo, color aerial', media='صور 6 + فيديو 1', human='سطر 4 (الشخص اللي وزنه 81 كيلو فوق الكرتون — تركيب صورتين حقيقيتين)', drawing_scene=None)
L = [
 dict(a=0, b=5, key=2, parts=[dict(t='card', bg='navy', m=dict(img='20021122'), card=(150, 600, 780, 640), rot=-2, w=dict(kind='counter', n0=0, n1=81, unit='KG', label='الوزن', at=0, dur=1.2, x=110, y=1130), big=[0, 1, 2], small2=[3, 4, 5])]),
 dict(a=6, b=8, key=8, parts=[dict(t='tag', big=[6, 7, 8], small=[], label='الناس تقول', tags=[('مستحيل!', 8, 'navy')])]),
 dict(a=9, b=13, key=11, parts=[dict(t='checks', bg='paper', m=dict(img='34968619'), rows=[[9, 10, 11], [12, 13]], big=[])]),
 dict(a=14, b=20, key=19, parts=[dict(t='stand', bg='lav', m=dict(img='4483771', crop=(0.6, 0.25, 0.97, 0.97)), box=dict(img='7464656', crop=(0.55, 0.53, 0.84, 0.87), color=True),
                                      count=dict(n0=0, n1=81, unit='KG', label='وزن الشخص', dur=0.9), at=18, box_w=480, floor=1560, head_y=560, big=[19, 20], small=[14, 15, 16, 17, 18])]),
 dict(a=21, b=26, key=24, parts=[dict(t='card', bg='black', m=dict(img='12522022'), card=(150, 600, 780, 700), rot=2, w=dict(kind='stamp', text='سليم', at=24), big=[22, 23, 24], small=[21], small2=[25, 26])]),
 dict(a=27, b=32, key=30, parts=[dict(t='duologo', m=dict(img='u:1577702312706-e23ff063064f'), mode='duod', small=[27, 28, 29, 30, 31], logo_word=32)]),
 dict(a=33, b=40, key=37, parts=[dict(t='full', m=dict(vid='35569740', ss=3.0), mode='color', zone='top', big=[36, 37, 38], small=[33, 34, 35], small2=[39, 40])]),
]
COVER = ('كرتون يتحمّل', '81 كيلو؟', dict(img='20021122'))
