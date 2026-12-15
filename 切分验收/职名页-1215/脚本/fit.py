import json,sys
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
# usage: fit.py v p c  "anchors json {idx:y}"  ; fills others by interpolation + valley snap
v,p,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); anc={int(k):float(x) for k,x in json.loads(sys.argv[4]).items()}
snap=int(sys.argv[5]) if len(sys.argv)>5 else 22
P=f'/home/user/packs/F/{v}'
w=[x for x in json.load(open(f'{P}/column_warp/p{p:04d}.json'))['column_windows']['columns'] if x['col']==c][0]
bt=w['border_top_y']; xl=w['left_line']['x_at_top']; xr=w['right_line']['x_at_top']
im=Image.open(f'/home/user/raw{v}/{p}.png').convert('L'); W=im.width
x0=int(W-max(xl,xr))+45; x1=int(W-min(xl,xr))-45
a=(np.array(im.crop((x0,int(bt),x1,int(w['bottom_y']))))<128)
sm=np.convolve(a.sum(1).astype(float),np.ones(9)/9,'same')
ks=sorted(anc); ys={}
for k in range(ks[0],ks[-1]+1):
    if k in anc: ys[k]=anc[k]; continue
    lo=max(i for i in ks if i<k); hi=min(i for i in ks if i>k)
    y=anc[lo]+(anc[hi]-anc[lo])*(k-lo)/(hi-lo)
    yi=int(round(y)); s0=max(0,yi-snap); s1=min(len(sm),yi+snap+1)
    # choose minimum, tie -> closest to y
    seg=sm[s0:s1]; m=seg.min(); cand=[s0+i for i,vv in enumerate(seg) if vv<=m+1.0]
    ys[k]=float(min(cand,key=lambda t:abs(t-y)))
out=[round(ys[k]) for k in sorted(ys)]
print(json.dumps(out))
