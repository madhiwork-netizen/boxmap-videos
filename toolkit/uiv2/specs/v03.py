KEYS = {'طيحة', 'المكان', 'يستسلم', 'يميل', 'يطيح', 'تالفة', 'بوكس', 'الرص', 'والتكديس', 'واقف'}
SCENES = [
    S('stack', 'المستودع', mode='fall', t1=0.0, t2='طيحة', label='خسارة كبيرة'),
    S('stack', 'الرص', mode='tall', t1=None, t2='المكان', label='تستغل المكان', label_tone='n'),
    S('stack', 'الصف السفلي', mode='press', t1='يستسلم'),
    S('stack', 'العمود', mode='tilt', t1=0.0, t2='يميل', label='يميل'),
    S('stack', 'العمود', mode='fall', t1=0.0, t2='يطيح', label='طاح كل شي'),
    S('status', 'الخسارة', [('box', 'بضاعة تالفة', 'bad', 'تالفة'), ('person', 'خطر على عمالك', 'bad', 'عمالك')]),
    S('brand', [('تتحمل الرص', 'الرص'), ('والتكديس', 'والتكديس')], visual='stack'),
    S('stack', '', mode='tall', t1='بثقة', t2='واقف', logo=True, brand=True, label='العمود واقف', label_tone='good'),
]
DOCK = [('layers', 'ترص'), ('down', 'يستسلم'), ('warn', 'يميل'), ('x', 'يطيح')]
