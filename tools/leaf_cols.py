#!/usr/bin/env python3
"""逐叶统计空栏数（卷终叶／目錄终叶有大片空栏）。用法：leaf_cols.py in.djvu out.jsonl"""
import subprocess, sys, os, io, json
import numpy as np
from PIL import Image
src, out = sys.argv[1:3]
vid = os.path.basename(src)[10:13]
n = int(subprocess.check_output(['djvused', src, '-e', 'n']))
f = open(out, 'a')
for p in range(1, n + 1):
    r = subprocess.run(['ddjvu', f'-page={p}', '-format=pgm', '-size=1000x2000', src], capture_output=True)
    if r.returncode or not r.stdout:
        f.write(json.dumps({'v': vid, 'p': p, 'err': 1}) + '\n'); continue
    a = np.asarray(Image.open(io.BytesIO(r.stdout)).convert('L')) < 128
    H, W = a.shape
    cp = a.mean(0)
    # 满高竖线：栏线与边框
    rows = np.where(a.mean(1) > 0.05)[0]
    if len(rows) < 20: f.write(json.dumps({'v': vid, 'p': p, 'ink': 0}) + '\n'); continue
    y0, y1 = rows[0], rows[-1]
    inner = a[y0 + int((y1 - y0) * 0.1): y1 - int((y1 - y0) * 0.1)]
    cp = inner.mean(0)
    lines = np.where(cp > 0.55)[0]
    # 合并相邻线
    ls = []
    for x in lines:
        if ls and x - ls[-1][-1] <= 3: ls[-1].append(x)
        else: ls.append([x])
    xs = [int(np.mean(g)) for g in ls]
    gaps = []
    for i in range(len(xs) - 1):
        w = xs[i + 1] - xs[i]
        if w < 20 or w > 200: continue
        band = inner[:, xs[i] + 6: xs[i + 1] - 5]
        gaps.append(round(float(band.mean()), 4))
    empty = sum(1 for g in gaps if g < 0.012)
    f.write(json.dumps({'v': vid, 'p': p, 'ncol': len(gaps), 'empty': empty, 'ink': round(float(a.mean()), 4), 'gaps': gaps}) + '\n')
f.close()
