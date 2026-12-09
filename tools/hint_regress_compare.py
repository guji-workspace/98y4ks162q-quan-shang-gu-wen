import json,sys,collections
sys.path.insert(0,'/home/user/open-guji/guji-agent/plugins/guji/templates/blind-cut')
import geom
def sc(prod,blind,pitch=186):
    tol=0.4*pitch
    if not prod: return None
    ok=sum(1 for b in blind if min(abs(b-p) for p in prod)<=tol)
    return ok/len(blind), len(prod)==len(blind)
tot=collections.Counter(); chg=[]
for v in ['001','002','003','004','005','007','009','010']:
    marks=json.load(open(f'/tmp/blind/sgw{v}/marks.json'))
    for k,m in marks.items():
        b=m.get('bounds')
        if not b: continue
        p,c=map(int,k.split(':'))
        r={}
        for tag,d in (('base','pkfe3'),('hint','pkhs')):
            try: r[tag]=sc(geom.load(f'pack:/home/user/{d}/{v}/{v}',v,p)[c]['bounds'],b)
            except Exception as e: r[tag]=None
        if r['base'] is None or r['hint'] is None: tot['nodata']+=1; continue
        okb=r['base'][0]>=0.96 and r['base'][1]; okh=r['hint'][0]>=0.96 and r['hint'][1]
        tot['cols']+=1; tot['base_ok']+=okb; tot['hint_ok']+=okh
        if okb and not okh: tot['REGRESS']+=1; chg.append(('REG',v,k,r))
        if okh and not okb: tot['FIXED']+=1; chg.append(('FIX',v,k,r))
print(dict(tot))
for x in chg: print(x)
