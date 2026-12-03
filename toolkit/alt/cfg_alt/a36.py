NN = 36; MODE = 'split'
LINES = [(0, 5, 2), (6, 12, 8), (13, 19, 17), (20, 25, 25), (26, 37, 35), (38, 43, 43), (44, 49, 46)]
SEC = ['H', 'P', 'P', 'P', 'S', 'S', 'S']
IMGS = [dict(id='7534561'), dict(id='4592995'), dict(id='5490356', fx=.35), dict(id='4498135', fy=.6),
        dict(id='8580789', fx=.6), dict(id='6169055', fx=.55, fy=.55), dict(id='8146158', fx=.4)]
OV = [dict(w=dict(t='tiles', head='المخزون واصل', labels=['الغرفة الأولى', 'الغرفة الثانية', 'الصالة'], on=[2, 3])),
      dict(w=dict(t='meter', head='تحمّل الرص', v0=100, v1=25, unit='%', w0=9, w1=12)),
      dict(w=dict(t='tiles', head='منفرشة في', labels=['الأرض', 'الكنب', 'الممر'], on=[15, 17, 19])),
      dict(w=dict(t='meter', head='سرعة التجهيز', v0=90, v1=30, unit='%', w0=22, w1=25)),
      dict(w=dict(t='meter', head='الهدر في المساحة', v0=100, v1=20, unit='%', w0=34, w1=37)),
      dict(w=dict(t='stack', head='زاوية وحدة', n=3, w0=38)),
      dict(w=dict(t='badge', text='رجع لك بيتك', at=46))]
COVER = ('المتجر', 'أكل البيت')
