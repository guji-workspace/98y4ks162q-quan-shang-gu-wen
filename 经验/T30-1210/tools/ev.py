import json,os,collections,datetime,sys
out='/home/user/book/经验/T30-1210/待推'; os.makedirs(out,exist_ok=True)
ts=datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')
tot=0; pairs=collections.Counter()
for v in sys.argv[1:]:
    rel=json.load(open(f'rel_{v}.json'))
    json.dump(rel,open(f'{out}/放行-replace桶-{v}-两读一致.json','w'),ensure_ascii=False)
    B=f'T30-ai-1210-rp-{v}'
    with open(f'{out}/{B}.jsonl','w') as f:
        for i,(k,c,m,r) in enumerate(rel,1):
            b,p,col,s=k.split(':')
            note=f'T30 replace桶两读盲读（pick2，机器「{m}」／整理本「{r}」，读「{c}」，待回测）'
            f.write(json.dumps({"actor":"model","batch":B,"id":f"evt_{B}_{i:06d}","kind":"confirm","payload":{"by":"claude-sgw","channel":"llm","level":"ai","model":"claude","shape":c,"v":"confirm","note":note},"reviewer":None,"seq":i,"source_format":None,"target":{"anchor":None,"book":v,"col":int(col),"key":k,"page":int(p),"slot":int(s),"step":"char_decide","unit":"cell"},"ts":ts},ensure_ascii=False)+'\n')
    for k,c,m,r in rel: pairs[tuple(sorted((m,r)))]+=1
    tot+=len(rel); print(v,len(rel))
print(tot); print(pairs.most_common(40))
json.dump([[a,b,n] for (a,b),n in pairs.most_common()],open(f'{out}/replace桶-形近对统计-006-009.json','w'),ensure_ascii=False)
