NN = 35; MODE = 'chat'
LINES = [(0, 6, 6), (7, 11, 11), (12, 18, 18), (19, 23, 23), (24, 29, 28), (30, 40, 33), (41, 47, 44)]
SEC = ['H', 'P', 'P', 'P', 'P', 'S', 'S']
IMGS = [dict(id='4498128', fy=.8, fx=.45), dict(id='11932102', fy=.45), dict(id='5156696', fy=.3), dict(id='14384827', fy=.6),
        dict(id='6835105'), dict(id='4483609', fy=.45), dict(id='10911941', fy=.55)]
OV = [dict(msgs=[dict(side='in', text='بيتضرر لو حطيته تحت', at=5)]),
      dict(msgs=[dict(side='sys', text='المندوب يرتّب السيارة', at=10)]),
      dict(msgs=[dict(side='in', text='طلبك يتأجّل للرحلة الجاية', at=13, typing=True)]),
      dict(msgs=[dict(side='sys', text='التوصيل تأجّل لبكرة', at=22)]),
      dict(msgs=[dict(side='cust', who='العميل', text='وين طلبي؟', at=25, typing=True)]),
      dict(msgs=[dict(side='out', text='بكراتين تتحمّل 80 كيلو', at=36)]),
      dict(msgs=[dict(side='in', text='طلع مع أول رحلة ✓', at=44)])]
COVER = ('المندوب', 'أجّل طلبك')
