#!/usr/bin/env python3
"""由 book-index 抽出的 /tmp/a11.json（ai-team 对账脚本 extract_a11.py）、对账结果 sgw_duizhang.json、先唐文条 xtw_a11.json 生成 位置表.jsonl。
2026-12-06 夜版：晉卷51 的 34 条篇题不符属简繁假阳性（A11 确认），记为 ok-variant。"""
import json,collections
Z={'d59gdzjpxyww':'shang','d59gdzjpxywx':'qin','d59gdzjpxywy':'han','d59gdzjpxywz':'hhan','d59gdzjpxyx0':'sanguo','d59gdzjpxyx1':'jin','d59gdzjpxyx2':'song','d59gdzjpxyx3':'qi','d59gdzjpxyx4':'liang','d59gdzjpxyx5':'chen','d59gdzjpxyx6':'hwei','d59gdzjpxyx7':'bqi','d59gdzjpxyx8':'hzhou','d59gdzjpxyx9':'sui'}
W={v:k for k,v in Z.items()}
a=json.load(open('/tmp/a11.json')); dz=json.load(open('/home/user/work/sgw_duizhang.json')); x=json.load(open('/tmp/xtw_a11.json'))
ext={(e['zhong'],e['juan'],e['ord']):e for e in dz['extras']}
by=collections.defaultdict(dict)
for o in a: by[(o['zhong'],o['juan'])][o['ord']]=o
rows=[];cnt=collections.Counter()
for (z,n),m in sorted(by.items(),key=lambda kv:(list(Z.values()).index(kv[0][0]),kv[0][1])):
    for od in range(1,max(m)+1):
        o=m.get(od)
        if o is None:
            rows.append(dict(work_id=W[z],volume_index=n,order=od,single_work_id=None,title=None,status='deleted',note='order 空位：A11 删误建条（#3352、#3353）或未分配序号，位次不回收'));cnt['deleted']+=1;continue
        e=ext.get((z,n,od))
        if e and z=='jin' and n==51: rows.append(dict(work_id=W[z],volume_index=n,order=od,single_work_id=o['id'],title=o['title'],status='ok-variant',note='篇题简繁异体，A11 确认假阳性'));cnt['ok-variant']+=1
        elif e: rows.append(dict(work_id=W[z],volume_index=n,order=od,single_work_id=o['id'],title=o['title'],status='title-mismatch',note='篇题与维基卷页对不上，待核'));cnt['title-mismatch']+=1
        else: rows.append(dict(work_id=W[z],volume_index=n,order=od,single_work_id=o['id'],title=o['title'],status='ok'));cnt['ok']+=1
for g in dz['gaps']:
    rows.append(dict(work_id=W[g['zhong']],volume_index=g['juan'],order=g.get('suggested_ord'),single_work_id=None,title=g['title'],status='gap-missing-in-A11',note=f"维基卷页第{g['page_pos']}篇；order 为建议续号；多为页内人名子标题，可能是对账误判"));cnt['gap']+=1
for o in x: rows.append(dict(work_id='d59gqeetp6v4',volume_index=1,order=o['ord'],single_work_id=o['id'],title=o['title'],status='ok'));cnt['ok-xtw']+=1
with open('目录/位置表.jsonl','w',encoding='utf8') as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(rows),dict(cnt))
