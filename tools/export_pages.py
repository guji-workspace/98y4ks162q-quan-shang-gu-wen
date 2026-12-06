#!/usr/bin/env python3
"""导出指定页缩略图。用法：export_pages.py in.djvu outdir "473=2-3,136-147;570=175-190" """
import subprocess, sys, os, io
from PIL import Image
src, outdir, spec = sys.argv[1:4]
vid = os.path.basename(src)[11:14]
os.makedirs(outdir, exist_ok=True)
pages = []
for part in spec.split(';'):
    k, v = part.split('=')
    if k != vid: continue
    for r in v.split(','):
        a, _, b = r.partition('-'); pages += range(int(a), int(b or a) + 1)
for p in pages:
    r = subprocess.run(['ddjvu', f'-page={p}', '-format=pgm', '-size=520x1040', src], capture_output=True)
    if r.returncode or not r.stdout: print(vid, p, 'ERR'); continue
    Image.open(io.BytesIO(r.stdout)).convert('L').save(f'{outdir}/{vid}_p{p:03d}.jpg', quality=65)
