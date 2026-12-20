import json,sys
sys.path.insert(0,'/home/user/open-guji/guji-agent/plugins/guji/templates/blind-cut')
import geom
from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
import os
os.makedirs('v0.11.30-1220/ovl',exist_ok=True)
for key in sys.argv[1:]:
    v,p,c=key.split(':');p=int(p);c=int(c)
    g=geom.load('pack:/tmp/packs/'+v,v,p).get(c)
    m=json.load(open(f'marks/{v}.json')).get(f'{p}:{c}',{})
    im=Image.open(f'/tmp/raw/{v}/{p}.png').convert('RGB');W,H=im.size
    if g is None: print(key,'NOGEOM');continue
    b=g['bounds'] or [];mb=m.get('bounds') or []
    x0=int(W-1-g['x1'])-30;x1=int(W-1-g['x0'])+30
    ys=(b+mb) or [0,H];ya=max(0,int(min(ys))-60);yb=min(H,int(max(ys))+60)
    cr=im.crop((x0,ya,x1,yb));d=ImageDraw.Draw(cr)
    for y in b:d.line([(0,y-ya),(cr.width//2,y-ya)],fill=(255,0,0),width=2)
    for y in mb:d.line([(cr.width//2,y-ya),(cr.width,y-ya)],fill=(0,80,255),width=2)
    n=3;h=(cr.height+n-1)//n
    for i in range(n):
        s=cr.crop((0,i*h,cr.width,min(cr.height,(i+1)*h)));s.save(f'v0.11.30-1220/ovl/{v}-{p}_{c}_{i}.png')
    print(key,'n_prod',len(b)-1,'n_blind',len(mb)-1,cr.size)
