import json,sys,numpy as np
from PIL import Image
def chk(vol,pg):
    im=Image.open(f'/home/user/bimg/raw/{vol}/{pg}.png').convert('L'); W,H=im.size
    a=np.array(im)<128
    R=f'/home/user/pkcpl/{vol}/{vol}'
    rs=json.load(open(f'{R}/row_segment/p{pg:04d}.json'))['cells']['columns']
    res=[]
    for i,c in enumerate(rs):
        C=c['cells']
        if not C: continue
        q=C[-1]['quad_page']; xx=[W-t[0] for t in q]; yb=int(max(t[1] for t in q)); x0,x1=int(min(xx)),int(max(xx))
        strip=a[yb:yb+170,x0:x1]
        res.append((i+1,round(strip.mean(),3)))
    return res
for vp in sys.argv[1:]:
    v,p=vp.split(':'); print(vp,chk(v,int(p)))
