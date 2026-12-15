import json,sys,os,numpy as np,cv2
def cellfeat(g,W,x):
    q=x['quad_page'];xs=[p[0] for p in q];ys=[p[1] for p in q]
    xa,xb=int(W-max(xs)),int(W-min(xs));ya,yb=int(min(ys)),int(max(ys))
    if xa<0 or ya<0 or xb<=xa or yb<=ya: return None
    s=g[ya:yb,xa:xb]<128;w=s.shape[1]
    cf=s.mean(axis=0);k=max(3,int(w*.06));sm=np.convolve(cf,np.ones(k)/k,mode='same')
    lo,hi=int(w*.33),int(w*.67)
    gap=float(sm[lo:hi].min()); gi=lo+int(sm[lo:hi].argmin())
    L=float(s[:,:gi].mean()) if gi>0 else 0; R=float(s[:,gi:].mean())
    # char-ness: both halves have ink density >= .05 ; each half's ink width (cols with density>0.05) >= 18% of w
    lw=float((cf[:gi]>0.04).mean()*gi/w);rw=float((cf[gi:]>0.04).mean()*(w-gi)/w)
    band=float((cf>0.85).mean())
    return dict(band=band,gap=gap,L=L,R=R,lw=lw,rw=rw,tot=float(s.mean()),gi=gi/w)
def cellok(f,thr=0.015):
    return f is not None and f['band']<0.03 and f['gap']<thr and f['L']>=0.05 and f['R']>=0.05 and f['lw']>=0.15 and f['rw']>=0.15 and 0.30<=f['gi']<=0.70
if __name__=='__main__':
    vol=sys.argv[1];a,b=json.load(open('/home/user/98y4ks162q-quan-shang-gu-wen/目录/正文页范围.json'))['ranges'][vol]
    res=[]
    for p in range(a,b+1):
        f=f'/home/user/pk/{vol}/row_segment/p{p:04d}.json';ip=f'/home/user/img{vol}/{p}.png'
        if not os.path.exists(f) or not os.path.exists(ip): continue
        d=json.load(open(f)).get('cells')
        if not d or 'columns' not in d: continue
        g=cv2.imread(ip,0)
        if g is None: continue
        W=g.shape[1]
        for c in d['columns']:
            cells=c.get('cells') or []
            if len(cells)<6: continue
            ok=[x['kind']=='char' and cellok(cellfeat(g,W,x)) for x in cells]
            i=0
            while i<len(ok):
                if ok[i]:
                    j=i
                    while j<len(ok) and ok[j]: j+=1
                    if j-i>=3: res.append((p,c['col'],i+1,j-i,len(cells)))
                    i=j
                else: i+=1
    json.dump(res,open(f'/home/user/work/c7_{vol}.json','w'));print(vol,len(res))
