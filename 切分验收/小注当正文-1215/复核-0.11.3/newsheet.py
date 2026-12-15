import json,os,random,cv2,numpy as np
def load(d,v,p=None):
    if p is None: raise
    return json.load(open(f'{d}/p{p:04d}.json'))['cells']['columns']
pool=[]
for v in ['001','002','003','004','005','006','007','008','009','010','011','012']:
    od=f'/home/user/pk/{v}/row_segment'; nd=f'/home/user/pkn/{v}/{v}/row_segment'
    for f in sorted(os.listdir(od)):
        if not(f.startswith('p') and f.endswith('.json')):continue
        p=int(f[1:5])
        if not os.path.exists(f'/home/user/img{v}/{p}.png'):continue
        try:a=load(od,v,p);b=load(nd,v,p)
        except Exception:continue
        for x,y in zip(a,b):
            ka=[z['kind'] for z in x['cells']];kb=[z['kind'] for z in y['cells']]
            ja=sum(t.startswith('jiazhu_') for t in ka);jb=sum(t.startswith('jiazhu_') for t in kb)
            if jb>ja and len(kb)>=len(ka) and len(ka)!=34:
                # first index of new jz not at same place
                idx=[i for i,t in enumerate(kb) if t.startswith('jiazhu_')]
                pool.append((v,p,y['col'],idx[0],len(idx)))
print(len(pool))
random.seed(7);s=random.sample(pool,24);json.dump(s,open('sample_new24.json','w'))
def tile(v,p,c,i0,n,scale=0.3):
    g=cv2.imread(f'/home/user/img{v}/{p}.png');W=g.shape[1]
    col=[z for z in load(f'/home/user/pkn/{v}/{v}/row_segment',v,p) if z['col']==c][0]
    cs=col['cells'];lo=max(0,i0-2);hi=min(len(cs),i0+10)
    xs=[q[0] for x in cs[lo:hi] for q in x['quad_page']];ys=[q[1] for x in cs[lo:hi] for q in x['quad_page']]
    xa,xb=int(W-max(xs))-15,int(W-min(xs))+15;ya,yb=int(min(ys)),int(max(ys))
    im=g[ya:yb,max(xa,0):xb].copy()
    for x in cs[lo:hi]:
        y=int(min(q[1] for q in x['quad_page'])-ya);col_=(0,0,255) if x['kind']=='char' else (0,160,0)
        cv2.line(im,(0,y),(im.shape[1],y),col_,4)
    im=cv2.resize(im,None,fx=scale,fy=scale,interpolation=cv2.INTER_AREA)
    cv2.putText(im,f'{v}:{p}:{c}#{i0}',(2,14),cv2.FONT_HERSHEY_SIMPLEX,0.45,(255,0,0),1);return im

H=0
for k in range(3):
    ts=[tile(*it) for it in s[k*8:(k+1)*8]];H=max(t.shape[0] for t in ts);row=[]
    for t in ts:
        q=np.full((H,t.shape[1],3),255,np.uint8);q[:t.shape[0]]=t;row+=[q,np.full((H,8,3),120,np.uint8)]
    cv2.imwrite(f'/tmp/ns{k}.jpg',np.hstack(row))
