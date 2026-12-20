import json,glob,os,statistics as st,sys
root='/home/user/pkcpl'; TH=0.7*188
out=[]
for v in sorted(os.listdir(root)):
    d=f'{root}/{v}/{v}/border_detect'
    P={}
    for f in glob.glob(d+'/p*.json'):
        try: b=json.load(open(f))['borders']
        except Exception: continue
        pg=int(os.path.basename(f)[1:5]); 
        P[pg]=(b['bottom']['y_at_right'] if b.get('bottom') else None, b['top']['y_at_right'] if b.get('top') else None, b.get('bottom_frame_kind'), b.get('top_frame_kind'),b.get('height'))
    pgs=sorted(P)
    for i,p in enumerate(pgs):
        nb=[q for q in pgs if q!=p and abs(q-p)<=12]
        bs=[P[q][0] for q in nb if P[q][0] and P[q][4]==P[p][4]]
        ts=[P[q][1] for q in nb if P[q][1] and P[q][4]==P[p][4]]
        if len(bs)<4: continue
        mb=st.median(bs); mt=st.median(ts)
        b,t=P[p][0],P[p][1]
        fl=[]
        if b and mb-b>=TH: fl.append(('bottom高',round(b-mb)))
        if b and b-mb>=TH: fl.append(('bottom低',round(b-mb)))
        if t and t-mt>=TH: fl.append(('top低',round(t-mt)))
        if t and mt-t>=TH: fl.append(('top高',round(t-mt)))
        if fl: out.append((v,p,fl,P[p][2],P[p][3]))
for o in out: print(*o)
print(len(out))
