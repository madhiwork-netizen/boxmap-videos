import json, sys, re
STRIP = dict.fromkeys(map(ord, 'ًٌٍَُِّْ'), None)
D = open('/tmp/s_docx.txt').read()
def docx(n):
    m = re.search(rf'\n{n}\. (.*?)\n(.*?)(?=\n\d+\. |\nالمجموعة|\Z)', D, re.S)
    return m.group(1), [l.split(':',1)[1].strip() for l in m.group(2).split('\n') if l.startswith('المشهد')]
for NN in sys.argv[1:]:
    T = json.load(open(f'/home/claude/v2m/{NN}/transcript.json')); sp = []; skip = False
    for w in T['words']:
        if w.get('type', 'word') != 'word': continue
        x = w['text']
        if x.startswith('['): skip = True
        if skip:
            if x.endswith(']'): skip = False
            continue
        sp.append([x, w['start'], w['end']])
    # split lines by text lines
    lines = [re.sub(r'\[.*?\]', '', l).strip() for l in T['text'].split('\n') if l.strip()]
    title, dl = docx(int(NN[1:]))
    print(f'===== {NN}  «{title}»  words={len(sp)} end={sp[-1][2]:.2f}')
    i = 0
    for k, l in enumerate(lines):
        n = len(l.split()); seg = sp[i:i+n]
        print(f'L{k+1} a={i} b={i+n-1} t={seg[0][1]:.2f}: ' + ' '.join(f'{i+j}:{s[0].translate(STRIP)}' for j, s in enumerate(seg)))
        if k < len(dl): print('    docx:', dl[k])
        i += n
    if i != len(sp): print('!! word count mismatch', i, len(sp))
