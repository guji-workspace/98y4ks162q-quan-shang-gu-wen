import json,sys,collections,random
sys.path.insert(0,'/opt/guji-manager-seed')
from guji_manager import collect
d=json.load(open('/home/user/open-guji-cv/config/near_groups/v2.json'))
pairs=collections.defaultdict(set)
for g in d['groups'].values():
    for a in g['chars']:
        for b in g['chars']:
            if a!=b: pairs[a].add(b)
risk=set('王士土三二一匡不丕少小帝五母毋於')
res={}
for v in sys.argv[1:]:
    rows={l.split('\t')[0]:l.split('\t') for l in open(f'/tmp/rowsg{v}.tsv').read().split('\n') if l}
    ag=json.load(open(f'agree_{v}.json')); out=[]; why=collections.Counter()
    for k,c in ag.items():
        r=rows[k]; m,rf=r[1],r[2]
        if c in risk: why['risk']+=1; continue
        w=collect.release_gate(c,m,rf,{'conf':'high','ab':[c,c],'conf_ab':['high','high']},pairs,groups={})
        if w: why[w[:30]]+=1; continue
        out.append([k,c,m,rf])
    json.dump(out,open(f'rel_{v}.json','w'),ensure_ascii=False); print(v,len(ag),'->',len(out),dict(why))
