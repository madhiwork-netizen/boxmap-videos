# -*- coding: utf-8 -*-
# فكرة المقطع: إيصال الأرباح — عدّاد مبيعات يطلع، ثم فاتورة تنطبع سطر سطر وتخصم الإيجار والرواتب والشحن والتشغيل حتى يبان الصافي
NN = 'f21'
FIX = {}
IDEA = dict(metaphor='فاتورة تنطبع وتخصم من المبيعات', opening='عدّاد مبيعات يعدّ بالريال فوق كرت شاشة رسم بياني',
            techniques='card+counter → receipt → torn+ring → sticker+coins falling → full duo video(human) → logo(object) → strip → split',
            palette='navy, dark photo+paper receipt, lav, purple, duo, lav→purple, navy, black', media='صور 9 + فيديو 1', human='سطر 5 (عامل شايل كرتون مناسب)')
L = [
 dict(a=0, b=6, key=4, parts=[dict(t='card', bg='navy', m=dict(img='5466250', fx=.3, fy=.62, zoom=1.5), card=(150, 600, 780, 700), w=dict(kind='counter', n0=0, n1=48750, unit='ريال', label='مبيعات الشهر', at=0, dur=1.4, x=110, y=1180), big=[3, 4, 5, 6], small=[0, 1, 2])]),
 dict(a=7, b=11, key=8, parts=[dict(t='receipt', m=dict(img='7680685'), small=[7], head='فاتورة الشهر', total_label='يبقى لك', total='؟',
                                    rows=[(8, '− 12,000'), (9, '− 18,500'), (10, '− 6,200'), (11, '− 4,300')])]),
 dict(a=12, b=17, key=17, parts=[dict(t='torn', bg='lav', m=dict(img='15719608'), big=[16, 17], small=[12, 13, 14, 15])]),
 dict(a=18, b=24, key=20, parts=[dict(t='sticker', bg='purple', m=dict(img='6170154', kind='card', rot=4, color=True), fly='coins_fall', big=[20], small=[18, 19], small2=[21, 22, 23, 24], man_w=640)]),
 dict(a=25, b=30, key=27, parts=[dict(t='full', m=dict(vid='4292578', ss=3.0, fx=.45), mode='duo', zone='center', tbg='dpur', big=[27, 28], small=[25, 26], small2=[29, 30])]),
 dict(a=31, b=37, key=33, parts=[dict(t='logo', m=dict(img='4744748', kind='object'), small=[31], logo_word=32, man_w=640, man_top=820),
                                 dict(t='strip', at=33, bg='navy', m=dict(img='34221998', fx=.75), big=[33, 34], small2=[35, 36, 37])]),
 dict(a=38, b=46, key=44, parts=[dict(t='split', bg='black', m=[dict(img='6694543', mode='gray'), dict(img='585292', mode='color')], at2=42, labels=('تبيع', 'تحتفظ'), dim_a=True,
                                      big=[42, 43, 44], small=[38, 39, 40, 41], small2=[45, 46])]),
]
COVER = ('كم يبقى', 'من مبيعاتك؟', dict(img='585292'))
