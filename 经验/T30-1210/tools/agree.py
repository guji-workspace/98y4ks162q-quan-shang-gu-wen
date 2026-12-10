import json,sys,glob
tot={}
for v in sys.argv[1:]:
    a=json.load(open(f'read1_{v}.json')); b=json.load(open(f'read2_{v}.json'))
    agree={k:c for k,c in a.items() if b.get(k)==c}
    dis=[(k,a[k],b[k]) for k in a if k in b and b[k]!=a[k]]
    print(v,'r1',len(a),'r2',len(b),'agree',len(agree),'dis',len(dis),dis[:10])
    json.dump(agree,open(f'agree_{v}.json','w'),ensure_ascii=False)
