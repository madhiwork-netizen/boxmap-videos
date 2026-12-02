import json,subprocess,sys,shutil,os
d=sys.argv[1]; cuts=[tuple(map(float,c.split('-'))) for c in sys.argv[2:]]
os.chdir(d)
if not os.path.exists('vo_raw.mp3'): shutil.copy('vo.mp3','vo_raw.mp3'); shutil.copy('transcript.json','transcript_raw.json')
segs=[];prev=0.0
for a,b in cuts: segs.append((prev,a)); prev=b
segs.append((prev,None))
fc='';labels=[]
for i,(a,b) in enumerate(segs):
    fc+=f"[0]atrim={a}"+(f":{b}" if b else "")+f",asetpts=N/SR/TB[s{i}];"
cur='s0'
for i in range(1,len(segs)):
    fc+=f"[{cur}][s{i}]acrossfade=d=0.01:c1=tri:c2=tri[x{i}];"; cur=f'x{i}'
fc=fc.rstrip(';')
if len(segs)==1: fc='[0]anull'
subprocess.run(['ffmpeg','-v','error','-y','-i','vo_raw.mp3','-filter_complex',fc]+(['-map',f'[{cur}]'] if len(segs)>1 else [])+['-ar','44100','-b:a','128k','vo.mp3'],check=True)
t=json.load(open('transcript_raw.json'))
def m(x):
    s=0
    for a,b in cuts:
        if x>=b: s+=(b-a)-0.01
        elif x>a: return round(a-s,3)
    return round(x-s,3)
for w in t['words']: w['start']=m(w['start']); w['end']=m(w['end'])
json.dump(t,open('transcript.json','w'),ensure_ascii=False)
print(d,subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','vo.mp3'],capture_output=True,text=True).stdout.strip())
