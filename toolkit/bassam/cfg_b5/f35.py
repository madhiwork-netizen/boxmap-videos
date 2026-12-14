# -*- coding: utf-8 -*-
# فكرة المقطع: سباق التجربة — نفس السعر ونفس الجودة، والفرق في لحظة الاستلام: شارة «تم التسليم» وقائمة صح للتغليف
NN = 'f35'
FIX = {}
IDEA = dict(metaphor='سباق التجربة: المنافس يكسب بلحظة الاستلام مو بالمنتج', opening='صورة صناديق تخزين بحافة ممزقة ودائرة يدوية على لافندر',
            techniques='torn+ring → sticker(human) → tag الفرق → card+status → checks → duologo+tag → full video',
            palette='lav, purple, lav, navy, paper, dark duo→lav, color footage', media='صور 5 + فيديو 1', human='سطر 2 (رجل بنظارة وكاب يكتب الطلبات على المكتب)', drawing_scene=None)
L = [
 dict(a=0, b=4, key=3, parts=[dict(t='torn', bg='lav', m=dict(img='7018662'), big=[2, 3, 4], small=[0, 1], ring=(540, 900, 210))]),
 dict(a=5, b=9, key=9, parts=[dict(t='sticker', bg='purple', m=dict(img='6169642', human_only=True), big=[8, 9], small=[5, 6, 7], man_w=640)]),
 dict(a=10, b=15, key=11, parts=[dict(t='tag', big=[11, 12, 13, 14, 15], small=[10], label='وين الفرق؟', tags=[('المنتج؟', 14, 'cream'), ('لا', 15, 'navy')])]),
 dict(a=16, b=22, key=17, parts=[dict(t='card', bg='navy', m=dict(img='u:1776316170808-f59232c1a85e'), card=(150, 620, 780, 700), rot=2, w=dict(kind='status', text='تم التسليم', at=19), big=[17, 18, 19], small=[16], small2=[20, 21, 22])]),
 dict(a=23, b=26, key=23, parts=[dict(t='checks', bg='paper', m=dict(img='10096900'), rows=[[23, 24], [25, 26]], big=[])]),
 dict(a=27, b=34, key=30, parts=[dict(t='duologo', m=dict(img='8377807'), mode='duod', small=[], logo_word=27, small2=[28]),
                                 dict(t='tag', at=29, big=[29, 30, 31], small=[32, 33, 34], label='كراتين بوكس ماب', tags=[('قوية', 30, 'cream'), ('سميكة', 31, 'navy')])]),
 dict(a=35, b=43, key=38, parts=[dict(t='full', m=dict(vid='9498583', ss=2.0), mode='color', zone='top', big=[37, 38], small=[35, 36], small2=[39, 40, 41, 42, 43])]),
]
COVER = ('ليه راح', 'للمنافس؟', dict(img='7018662'))
