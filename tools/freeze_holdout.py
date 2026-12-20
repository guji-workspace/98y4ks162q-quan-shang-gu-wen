#!/usr/bin/env python3
"""冻结金标留出集：对清单内文件记 sha256，输出 切分验收/金标留出集-冻结清单.json。改动任何文件→校验失败→该次评测作废。
用法: freeze_holdout.py [--check]"""
import hashlib,json,sys,os,glob
FILES=['切分验收/待人审-1214/30列-索引.tsv','切分验收/待人审-1214/放行字错核-20格.tsv',
 '切分验收/待人审-1215/agree抽查32列-ids.json','切分验收/待人审-1215/agree抽查32列-sample.json',
 '切分验收/T8-新种子300-1215/sample.json','切分验收/T8-600列-种子20261210/抽样.json',
 '经验/抽样/002-margin桶30格-1210.json','经验/抽样/002-replace桶30格-1210.json','经验/抽样/006-补hint页新放行30格-1210.json',
 '切分验收/回归清单-cv切分-1210.json']
out='切分验收/金标留出集-冻结清单.json'
def h(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
cur={p:h(p) for p in FILES if os.path.exists(p)}
if '--check' in sys.argv:
    old=json.load(open(out))['sha256'];bad=[p for p in old if cur.get(p)!=old[p]]
    print('OK' if not bad else f'留出集被改动: {bad}');sys.exit(1 if bad else 0)
json.dump({'frozen':'2026-12-20','rule':'留出集只用于评测，不得用于调参/做示例；改动即作废','sha256':cur},open(out,'w'),ensure_ascii=False,indent=1)
print(len(cur),'files frozen')
