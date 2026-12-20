import json,sys
sys.path.insert(0,'/home/user/open-guji/guji-agent/plugins/guji/templates/blind-cut')
import geom,numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
res=[]
for i in range(1,13):
    v='%03d'%i;marks=json.load(open(f'marks/{v}.json'));cache={}
    for k,m in marks.items():
        if m.get('skip'):continue
        p,c=map(int,k.split(':'));g=geom.load('pack:/tmp/packs/'+v,v,p).get(c)
        if not g or not g.get('bounds'):continue
        if p not in cache: cache[p]=np.array(Image.open(f'/tmp/raw/{v}/{p}.png').convert('L'))<128
        im=cache[p];H,W=im.shape;b=g['bounds'];pitch=np.median(np.diff(b))
        xa=int(W-1-g['x1']);xb=int(W-1-g['x0']);mg=int(0.2*(xb-xa));core=im[:,xa+mg:xb-mg]
        y=int(b[-1]);seg=core[y:y+int(0.6*pitch)]
        # ink fraction by row; ignore black border band (rows >0.9)
        rows=seg.mean(1) if len(seg) else np.array([0])
        rows=rows[rows<0.85]
        d=float((rows>0.05).mean()) if len(rows) else 0
        res.append((d,f'{v}:{k}',round(pitch)))
res.sort(reverse=True)
for r in res[:25]:print(r)
