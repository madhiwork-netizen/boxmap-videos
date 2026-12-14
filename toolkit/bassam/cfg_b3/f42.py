# -*- coding: utf-8 -*-
# فكرة المقطع: صندوق شكاوى الموظف — رسالة شكوى، ثم عدّة أدوات جاهزة (شريط، كتر، كرتون) تطلع وحدة وحدة
NN = 'f42'
FIX = {}
IDEA = dict(metaphor='شكوى الموظف تتحول لعدّة أدوات جاهزة', opening='محادثة شكوى تنكتب تحت صورة رف كراتين',
            techniques='chat(photo) → full video(human) → dmg crack(css) → card → torn+ring → logo(css)+tag → icons(css)',
            palette='off-white chat, color footage, navy css, lav, paper, lav→purple, purple', media='صور 3 + فيديو 1', human='سطر 2 (موظف يرتب الكراتين في الرف)')
L = [
 dict(a=0, b=6, key=4, parts=[dict(t='chat', m=dict(img='6169029', fy=.45, mode='color'), label='', size=84, chat=[('s', [0, 1, 2, 3, 4, 5, 6])])]),
 dict(a=7, b=13, key=11, parts=[dict(t='full', m=dict(vid='6170317', ss=8.0), mode='color', zone='bottom', big=[10, 11], small=[7, 8, 9], small2=[12, 13])]),
 dict(a=14, b=20, key=16, parts=[dict(t='dmg', bg='navy', mode='broken', at=17, cy=900, big=[15, 16], small=[14], small2=[17, 18, 19, 20])]),
 dict(a=21, b=27, key=23, parts=[dict(t='card', bg='lav', m=dict(img='7845307', fy=.6), card=(150, 600, 780, 640), rot=1.5, big=[21, 22, 23], small2=[24, 25, 26, 27])]),
 dict(a=28, b=33, key=29, parts=[dict(t='torn', bg='paper', m=dict(img='6170458', fx=.4), big=[29], small=[28], small2=[30, 31, 32, 33], ring=(520, 880, 220))]),
 dict(a=34, b=40, key=36, parts=[dict(t='logo', small=[34], logo_word=35),
                                 dict(t='tag', at=36, big=[36, 37], small=[38, 39, 40], label='كراتين بوكس ماب', tags=[('قوية', 36, 'cream'), ('سميكة', 37, 'lime'), ('تكديس', 40, 'navy')])]),
 dict(a=41, b=45, key=42, parts=[dict(t='icons', bg='purple', icons=['tape', 'cutter', 'box'], icon_at=[43, 44, 45], big=[41, 42], small2=[43, 44, 45])]),
]
COVER = ('لا تلوم', 'موظفك', dict(img='6169029', fx=.4))
