import json,glob,sys,numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
vol=sys.argv[1]; s=.25
def lines(root,pg):
    f=f'{root}/{vol}/border_detect/p{pg:04d}.json'
    try: b=json.load(open(f))['borders']
    except Exception: return None
    return [(v['x_at_top'],v['slope']) for v in b['verticals']], b['top']['y_at_right'] if 'top' in b else 0
def off(ls,ink,H):
    ys=np.arange(int(1100*s),int(min(4800,H/s-600)*s))
    res=[]
    for i in range(len(ls)-1):
        (xa,sa),(xb,sb)=ls[i],ls[i+1]
        num=den=0.0; wsum=0
        for y in ys[::3]:
            yy=y/s; a=xa+sa*yy; b=xb+sb*yy
            lo,hi=int(a*s),int(b*s)
            if hi<=lo+3 or lo<0 or hi>ink.shape[1]: continue
            seg=ink[y,lo:hi]; 
            if seg.sum()==0: continue
            num+=(seg*np.arange(lo,hi)).sum(); den+=seg.sum(); wsum+=(hi-lo)
        if den<200: res.append(None); continue
        n=len(ys[::3]); c=num/den/s; w=(b-a)
        # window centre average
        cen=np.mean([ (xa+sa*yy+xb+sb*yy)/2 for yy in ys[::3]/s ]); wid=np.mean([ (xb+sb*yy)-(xa+sa*yy) for yy in ys[::3]/s ])
        res.append((c-cen)/wid)
    return res
out={}
for f in sorted(glob.glob(f'/tmp/rec/{vol}/{vol}/border_detect/p*.json')):
    pg=int(f[-9:-5])
    m=lines('/tmp/mainp/'+vol,pg); r=lines('/tmp/rec/'+vol,pg)
    if not m or not r: continue
    # changed?
    ch=max(abs(a[0]+a[1]*3000-(b[0]+b[1]*3000)) for a,b in zip(m[0],r[0])) if len(m[0])==len(r[0]) else 999
    if ch<3: continue
    im=Image.open(f'/tmp/raw/{vol}/{pg}.png').convert('L'); H=im.height
    ink=(np.asarray(im.resize((int(im.width*s),int(H*s))),dtype=np.uint8)<140).astype(np.float32)
    om=off(m[0],ink,H); orc=off(r[0],ink,H)
    mm=[abs(x) for x in om if x is not None]; rr=[abs(x) for x in orc if x is not None]
    out[pg]=(round(ch,1),round(float(np.mean(mm)),3) if mm else None,round(float(np.mean(rr)),3) if rr else None,
             sum(1 for x in mm if x>0.12),sum(1 for x in rr if x>0.12))
json.dump(out,open(f'/tmp/recoff_{vol}.json','w'))
print(vol,len(out),'changed pages')
print('main>0.05:',[(p,v[1]) for p,v in out.items() if v[1] and v[1]>0.05])
print('worse:',[(p,v[1],v[2]) for p,v in out.items() if v[1] is not None and v[2] is not None and v[2]>v[1]+0.015])
print('better:',sum(1 for v in out.values() if v[1] and v[2] and v[2]<v[1]-0.015))
