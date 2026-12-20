#!/usr/bin/env python3
"""T8 col_exact 按页整簇重算 CI（总则六 12-20）。用法: cluster_ci.py sample.json bad列表(逗号分隔 册:页:列) [skip列表]
簇=(册,页)；估计量=分层加权（hard/random 按池大小）；自助法按簇重采样（层内）。"""
import json,sys,random,math
sample=json.load(open(sys.argv[1]))['cols']
bad=set(sys.argv[2].split(',')) if len(sys.argv)>2 and sys.argv[2] else set()
skip=set(sys.argv[3].split(',')) if len(sys.argv)>3 else set()
rows=[]
for v,d in sample.items():
    for layer,pool in (('hard','npool_hard'),('random','npool_rand')):
        for c in d[layer]:
            k=f'{v}:{c}'
            if k in skip: continue
            p=c.split(':')[0]
            rows.append((v,p,layer,int(k in {b for b in bad})) if False else (v,p,layer,int(k in bad)))
# 层权重：各册各层池大小/该层样本数
npool={(v,l):sample[v][pn] for v in sample for l,pn in (('hard','npool_hard'),('random','npool_rand'))}
from collections import Counter,defaultdict
cnt=Counter((v,l) for v,p,l,b in rows)
w=lambda v,l: npool[(v,l)]/cnt[(v,l)]
def est(rs):
    num=sum(w(v,l)*b for v,p,l,b in rs); den=sum(w(v,l) for v,p,l,b in rs)
    return 1-num/den
def wilson_lo(n,x,z=1.96):
    # x=坏数；返回 col_exact 的 Wilson 下界=1-坏率上界
    p=x/n;d=1+z*z/n;c=p+z*z/(2*n);m=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n));return 1-(c+m)/d
n=len(rows);x=sum(b for *_,b in rows)
clusters=defaultdict(list)
for r in rows: clusters[(r[0],r[1])].append(r)
keys=list(clusters)
random.seed(20261220);B=5000;sims=[]
for _ in range(B):
    rs=[]
    for k in random.choices(keys,k=len(keys)): rs+=clusters[k]
    sims.append(1-sum(b for *_,b in rs)/len(rs))
sims.sort()
m=n/len(keys)  # 平均簇大小；设计效应用簇内相关粗估: 保守取 deff=1+(m-1)*rho, rho 无法由 6 个坏估，给 deff=1/1.5/2.5 三档
print(f'列数 n={n} 坏 x={x} 簇(页)数={len(keys)} 平均每页{m:.2f}列')
print(f'点估计(未加权) col_exact={1-x/n:.4f}  Wilson按格下界={wilson_lo(n,x):.4f}')
print(f'分层加权点估计={est(rows):.4f}')
print(f'按页簇自助 95%区间: [{sims[int(.025*B)]:.4f},{sims[int(.975*B)]:.4f}]  单侧2.5%下界={sims[int(.025*B)]:.4f}')
for deff in (1,1.5,2.5):
    ne=n/deff; print(f'设计效应{deff}: 有效n={ne:.0f} Wilson下界={wilson_lo(ne,x/deff):.4f}')
