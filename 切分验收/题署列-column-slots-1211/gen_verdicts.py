#!/usr/bin/env python3
"""按候选列.json 生成 verdicts char-segmentation/column-slots（{n_slots:34,uniform:false}），写 GUJI 数据目录 verdicts 分片。
用法（manager venv python）: gen_verdicts.py [--apply]；缺省只报告。规则生成、非逐格手钉；label_origin=derived。"""
import json,sys
from pathlib import Path
from open_guji_cv.gold.item import GoldItem,Anchor
from open_guji_cv.gold.store import verdict_store
C=json.load(open(Path(__file__).with_name('候选列.json')))['cands']
ONLY=None
for a in sys.argv:
    if a.startswith('--only='): ONLY=set(open(a[7:]).read().split())
items=[]
for k in C:
    if ONLY is not None and k not in ONLY: continue
    v,p,c=k.split(':')
    items.append(GoldItem(id=f'{v}:{p}:{c}',anchor=Anchor(book=v,page=int(p),col=int(c)),expected={'n_slots':34,'uniform':False},label_origin='derived',stratum='题署列',source_events=[]))
print(len(items),'items; store root',verdict_store().root)
if '--apply' in sys.argv:
    print(verdict_store().upsert('char-segmentation/column-slots',items,why='题署小字列(34字)按规则生成 12-11 SGW'))
