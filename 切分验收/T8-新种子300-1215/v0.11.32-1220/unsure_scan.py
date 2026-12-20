import json,sys,glob,os
sys.path.insert(0,'/home/user/open-guji/guji-agent/plugins/guji/templates/blind-cut')
import geom,flag_lines_1x as F,numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
rows=[];cache={}
for setname,d in (('s300','T8-新种子300-1215'),('s600','T8-600列-种子20261210')):
    for f in sorted(glob.glob(d+'/marks/*.json')):
        v=f.split('/')[-1][:-5]
        if not v.isdigit():continue
        m=json.load(open(f));m=m.get('cols',m)
        for k,x in m.items():
            if not(isinstance(x,dict) and x.get('unsure')):continue
            p,c=map(int,k.split(':'))
            g=geom.load('pack:/tmp/p32/'+v,v,p).get(c)
            nb=len(x.get('bounds') or [])-1 if x.get('bounds') else None
            if g is None or not g.get('bounds'):rows.append((setname,v,p,c,'NOGEOM',nb,None,[],None));continue
            key=(v,p)
            if key not in cache:cache[key]=np.array(Image.open(f'/tmp/raw/{v}/{p}.png').convert('L'))
            fl=F.flagged(g,cache[key]);n=len(g['bounds'])-1
            pitch=float(np.median(np.diff(g['bounds'])));dev=None
            if nb==n and n>1 and x.get('bounds'):
                dev=round(max(abs(a-b) for a,b in zip(g['bounds'][1:-1],x['bounds'][1:-1]))/pitch,2)
            rows.append((setname,v,p,c,'ok' if nb==n else 'COUNT',nb,n,fl,dev))
json.dump(rows,open('/tmp/unsure_rows.json','w'))
from collections import Counter
print(Counter((r[0],r[4]) for r in rows))
for r in rows:
    if r[4]!='ok' or r[7] or (r[8] or 0)>0.4:print(r)
