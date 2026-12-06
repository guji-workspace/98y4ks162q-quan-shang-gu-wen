#!/usr/bin/env python3
"""逐页检查 DjVu：页数、各页尺寸、空白页、近重复页（dHash），并导出首尾页缩略图。用法：check_djvu.py in.djvu outdir"""
import subprocess, sys, os, json
import numpy as np
from PIL import Image
import io
src, outdir = sys.argv[1], sys.argv[2]
vid = os.path.basename(src)[:-5]
os.makedirs(outdir, exist_ok=True)
n = int(subprocess.check_output(['djvused', src, '-e', 'n']))
rows = []
errs = {}
def render(p, w):
    last = ''
    for extra in ([], ['-mode=black'], ['-mode=background']):
        r = subprocess.run(['ddjvu', f'-page={p}', '-format=pgm', f'-size={w}x{w*2}'] + extra + [src], capture_output=True)
        if r.returncode == 0 and r.stdout:
            return Image.open(io.BytesIO(r.stdout)).convert('L')
        last = f'rc={r.returncode} {r.stderr.decode(errors="replace")[:120]}'
    errs[p] = last
    return None
for p in range(1, n + 1):
    sz = subprocess.check_output(['djvused', src, '-e', f'select {p}; size']).decode().strip()
    im = render(p, 256)
    if im is None:
        rows.append({'p': p, 'size': sz, 'ink': 1.0, 'h': '0' * 256, 'err': True}); continue
    a = np.asarray(im, dtype=np.float32)
    ink = float((a < 128).mean())
    d = np.asarray(im.resize((17, 16), Image.LANCZOS), dtype=np.float32)
    h = (d[:, 1:] > d[:, :-1]).flatten()
    rows.append({'p': p, 'size': sz, 'ink': round(ink, 4), 'h': ''.join('1' if x else '0' for x in h)})
blank = [r['p'] for r in rows if r['ink'] < 0.005]
dups = []
for i in range(len(rows)):
    for j in range(i + 1, len(rows)):
        if rows[i]['ink'] < 0.005 or rows[j]['ink'] < 0.005 or rows[i].get('err') or rows[j].get('err'): continue
        dist = sum(x != y for x, y in zip(rows[i]['h'], rows[j]['h']))
        if dist <= 6: dups.append([rows[i]['p'], rows[j]['p'], dist])
sizeset = {}
for r in rows: sizeset.setdefault(r['size'], []).append(r['p'])
odd = {k: v for k, v in sizeset.items() if len(v) <= 3}
rep = {'id': vid, 'pages': n, 'blank_pages': blank, 'near_dup_pairs(p1,p2,hamming)': dups, 'rare_sizes': odd, 'render_errors': errs, 'ink_min_max': [min(r['ink'] for r in rows), max(r['ink'] for r in rows)]}
json.dump(rep, open(f'{outdir}/{vid}.json', 'w'), ensure_ascii=False)
for p in [1, 2, 3, 4, n - 1, n]:
    if 1 <= p <= n:
        im = render(p, 500)
        if im: im.save(f'{outdir}/{vid}_p{p:03d}.jpg', quality=60)
print(json.dumps(rep, ensure_ascii=False))
