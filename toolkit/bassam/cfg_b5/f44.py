# -*- coding: utf-8 -*-
# فكرة المقطع: ميزان الأوزان — عدسة تنفتح على رف فيه أكياس خفيفة وكراتين ثقيلة، رفوف كراتين متطابقة، تنبيه «!»، وعدّاد كيلو يطلع جنب العامل
NN = 'f44'
FIX = {'شي': 'شيء', 'اختار': 'اختر'}
IDEA = dict(metaphor='ميزان الأوزان: خفيف وثقيل بنفس الكرتون', opening='دائرة عدسة تنفتح على لقطة فيديو كراتين بظل الشمس على أسود',
            techniques='iris(video) → pixel → tag تنبيه → sticker+KG(human) → checks ✗(video) → duologo+tag → full photo',
            palette='black, navy, lav, purple, paper, dark duo→lav, color photo', media='صور 3 + فيديو 2', human='سطر 4 (رجل بكاب أبيض وجاكيت: وزن المنتج يفرق)', drawing_scene=None)
L = [
 dict(a=0, b=5, key=3, parts=[dict(t='iris', bg='black', m=dict(vid='4553201', ss=0.2), open_at=3, cy=1100, big=[2, 3], small=[0, 1], small2=[4, 5])]),
 dict(a=6, b=10, key=8, parts=[dict(t='pixel', bg='navy', m=dict(vid='6169617', ss=0.3), big=[7, 8], small=[6], small2=[9, 10])]),
 dict(a=11, b=13, key=13, parts=[dict(t='tag', big=[11, 12, 13], small=[], label='انتبه', tags=[('!', 13, 'navy')])]),
 dict(a=14, b=20, key=15, parts=[dict(t='sticker', bg='purple', m=dict(img='6170396', human_only=True), count=dict(n0=0, n1=80, unit='KG', label='الوزن', at=15, dur=1.0), big=[15, 16], small=[14], small2=[17, 18, 19, 20], man_w=600)]),
 dict(a=21, b=26, key=24, parts=[dict(t='checks', bg='paper', cross=True, m=dict(img='u:1628495359998-48e663a82b74'), rows=[[21, 22, 23], [24, 25, 26]], big=[])]),
 dict(a=27, b=36, key=30, parts=[dict(t='duologo', m=dict(img='18395055'), mode='duod', small=[], logo_word=27, small2=[28]),
                                 dict(t='tag', at=29, big=[29, 30, 31], small=[32, 33, 34, 35, 36], label='كراتين بوكس ماب', tags=[('قوية', 30, 'cream'), ('سميكة', 31, 'lime'), ('تخزين', 34, 'navy')])]),
 dict(a=37, b=43, key=41, parts=[dict(t='full', m=dict(img='u:1597276144232-6f56f1a7f2e3'), mode='color', zone='top', big=[40, 41], small=[37, 38, 39], small2=[42, 43])]),
]
COVER = ('كرتون واحد', 'لكل شي؟', dict(img='u:1597276144232-6f56f1a7f2e3'))
