#!/usr/bin/env python3
"""读回 sheldon 在两个验收页的点选（db_list as_file 导出的 json），对 AI 盲标/裁决算一致率。
用法: readback_compare.py --p005 s.json --agree review_colcheck.json [--ai30 ../待人审-1214/30列-AI裁决-人审前勿看.tsv]
导出文件格式: {"docs":[{"id":..,"data":{..}}]}，或 docs 列表本身。
005 页: 文档 id 为 c-<页>-<列>(切线30列)、j-<页>-<列>(夹注24列)，data.v ∈ ok/no/un。
agree 页: 文档 i_<safeId(册:页:列)>，data.id=册:页:列，data.v/_v 为 ok/有错（以实际字段为准，先 --dump 看）。
AI 侧：30 列用 ai30 tsv（裁决:ok/坏）；agree 32 列 AI 全判 ok（盲标 agree＋flag 复看通过）。
输出：混淆表、一致率、Wilson 95% 区间、AI 判 ok 而人判错的列（漏检）。"""
import json,sys,argparse,math,re
def wilson(k,n,z=1.96):
    if n==0:return (0,0)
    p=k/n;d=1+z*z/n;c=p+z*z/(2*n);m=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))
    return ((c-m)/d,(c+m)/d)
def load(p):
    d=json.load(open(p));d=d.get('docs',d)
    return {(x.get('id') or ''):(x.get('data') or x) for x in d} if isinstance(d,list) else d
def human_v(x):
    v=x.get('v');v=v.get('v') if isinstance(v,dict) else v
    return {'ok':'ok','no':'bad','un':'unsure','对':'ok','错':'bad'}.get(v,v)
ap=argparse.ArgumentParser();ap.add_argument('--p005');ap.add_argument('--agree');ap.add_argument('--ai30');ap.add_argument('--dump',action='store_true')
a=ap.parse_args();res={}
if a.p005:
    h=load(a.p005)
    if a.dump:print(json.dumps(h,ensure_ascii=False)[:1500])
    ai={}
    if a.ai30:
        for l in open(a.ai30,encoding='utf8').read().splitlines()[1:]:
            k,v=l.split('\t')[:2];ai[k]='bad' if ('坏' in v or '错' in v) else 'ok'
    rows=[]
    for i,x in h.items():
        m=re.match(r'(?:s/)?c-(\d+)-(\d+)$',i)
        if m:rows.append((f'{m[1]}:{m[2]}',human_v(x)))
    conf={}
    for k,v in rows:conf[(ai.get(k,'?'),v)]=conf.get((ai.get(k,'?'),v),0)+1
    res['切线30列 (AI裁决, 人判)']=conf
if a.agree:
    h=load(a.agree)
    if a.dump:print(json.dumps(h,ensure_ascii=False)[:1500])
    n=len(h);bad=[(x.get('id') or i) for i,x in h.items() if human_v(x) in('bad','错','有错')]
    lo,hi=wilson(n-len(bad),n)
    res['agree32 人判']={'n':n,'人判有错':bad,'AI漏检率(人判错/AI判ok)':f'{len(bad)}/{n}','人判ok率Wilson95':[round(lo,3),round(hi,3)]}
print(json.dumps(res,ensure_ascii=False,indent=1))
