import json,sys,collections
ids=json.load(open('/dev/stdin'))
arm=sys.argv[1]; 
by=collections.defaultdict(lambda: collections.defaultdict(list))
for k in ids:
    v,p,c=k.split(':'); by[v][int(p)].append(int(c))
out={}
for v,d in by.items():
    out[v]={"pages":",".join(str(p) for p in sorted(d)),"roster_cols":{str(p):sorted(cs) for p,cs in sorted(d.items())}}
json.dump(out,open(f'/home/user/work/vols.json','w'),ensure_ascii=False,indent=1)
print({v:len(x['roster_cols']) for v,x in out.items()})
