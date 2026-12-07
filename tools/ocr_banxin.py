#!/usr/bin/env python3
"""逐页 OCR 版心上段（卷名）并量每叶下半墨量，输出 jsonl。用法：ocr_banxin.py in.djvu out.jsonl"""
import subprocess, sys, os, io, json
import numpy as np
from PIL import Image
src, out = sys.argv[1:3]
vid = os.path.basename(src)[10:13]
n = int(subprocess.check_output(['djvused', src, '-e', 'n']))
f = open(out, 'a')
for p in range(1, n + 1):
    r = subprocess.run(['ddjvu', f'-page={p}', '-format=pgm', '-size=1400x2800', src], capture_output=True)
    if r.returncode or not r.stdout:
        f.write(json.dumps({'v': vid, 'p': p, 'err': True}) + '\n'); continue
    im = Image.open(io.BytesIO(r.stdout)).convert('L'); W, H = im.size
    a = np.asarray(im) < 128
    # 内容框：墨在 x/y 方向的范围
    cols = np.where(a.sum(0) > H * 0.02)[0]; rows = np.where(a.sum(1) > W * 0.02)[0]
    if len(cols) < 10 or len(rows) < 10:
        f.write(json.dumps({'v': vid, 'p': p, 'ink': 0}) + '\n'); continue
    x0, x1, y0, y1 = cols[0], cols[-1], rows[0], rows[-1]
    cx = (x0 + x1) // 2; bw = x1 - x0
    # 版心：中缝，宽约内容框 12%；取上 45% 高
    crop = im.crop((x0 + int(bw * 0.01), y0, x0 + int(bw * 0.15), y0 + int((y1 - y0) * 0.38)))
    crop = crop.resize((crop.width * 2, crop.height * 2))
    crop = Image.fromarray(np.pad(np.asarray(crop), 30, constant_values=255))
    crop.save('/tmp/_c.png')
    if p in (3, 80, 140): crop.save(os.path.dirname(out) + f'/crop_{vid}_{p}.png'); im.resize((350, 700)).save(os.path.dirname(out) + f'/full_{vid}_{p}.png')
    t = subprocess.run(['tesseract', '/tmp/_c.png', '-', '-l', 'chi_tra_vert', '--psm', '5'], capture_output=True).stdout.decode(errors='replace').replace('\n', '').replace(' ', '')
    lower = a[y0 + int((y1 - y0) * 0.55): y1, x0:x1].mean()
    full = a[y0:y1, x0:x1].mean()
    f.write(json.dumps({'v': vid, 'p': p, 'ocr': t, 'lower': round(float(lower), 4), 'ink': round(float(full), 4), 'box': [int(x0), int(x1), int(y0), int(y1)]}, ensure_ascii=False) + '\n')
f.close()
