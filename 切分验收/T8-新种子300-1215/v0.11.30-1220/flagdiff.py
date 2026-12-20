import json,sys
sys.path.insert(0,'/home/user/open-guji/guji-agent/plugins/guji/templates/blind-cut')
import geom,flag_lines_1x as F,numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
out={};diff=[]
for i in range(1,13):
    v='%03d'%i
    marks=json.load(open(f'marks/{v}.json'));old=json.load(open(f'flag/{v}.json'))
    cache={}
    for k in marks:
        if marks[k].get('skip'):continue
        p,c=map(int,k.split(':'))
        g=geom.load('pack:/tmp/packs/'+v,v,p).get(c)
        if g is None or g.get('bounds') is None: out[f'{v}:{k}']=None;diff.append((f'{v}:{k}','NOGEOM',old.get(f'{v}:{k}')));continue
        if p not in cache: cache[p]=np.array(Image.open(f'/tmp/raw/{v}/{p}.png').convert('L'))
        fl=F.flagged(g,cache[p]);out[f'{v}:{k}']=fl
        o=old.get(f'{v}:{k}')
        if o is not None and sorted(o)!=sorted(fl): diff.append((f'{v}:{k}',o,fl))
json.dump(out,open('v0.11.30-1220/flags_new.json','w'),ensure_ascii=False)
print(len(out),'cols; flag differs/nogeom:',len(diff))
for d in diff:print(d)
