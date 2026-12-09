#!/usr/bin/env python3
"""普查接触图：整页缩略图表、右上卷题区表、逐页墨量。
用法：census_sheets.py in.djvu outdir [zoom=页,页,...]
 - 无 zoom：出 v<册>_thumb_<k>.jpg（整页，每张 60 页）、v<册>_tr_<k>.jpg（右上卷题区，每张 48 页）、v<册>_stats.jsonl
 - zoom=…：只出 v<册>_zoom_p<页>.jpg（右上 45%×50%，较大）"""
import subprocess, sys, os, io, json
import numpy as np
from PIL import Image, ImageDraw
src, outdir = sys.argv[1:3]
zoom = [int(x) for x in sys.argv[3][5:].split(',')] if len(sys.argv) > 3 and sys.argv[3].startswith('zoom=') else None
vid = os.path.basename(src)[10:13]
os.makedirs(outdir, exist_ok=True)
n = int(subprocess.check_output(['djvused', src, '-e', 'n']))

def render(p, box):
    for extra in ([], ['-mode=black'], ['-mode=background']):
        r = subprocess.run(['ddjvu', f'-page={p}', '-format=pgm', f'-size={box[0]}x{box[1]}'] + extra + [src], capture_output=True)
        if r.returncode == 0 and r.stdout:
            return Image.open(io.BytesIO(r.stdout)).convert('L')
    return None

def label(im, text):
    d = ImageDraw.Draw(im); d.rectangle((0, 0, 30 + 8 * len(text), 16), fill=255); d.text((2, 2), text, fill=0)
    return im

if zoom:
    for p in zoom:
        im = render(p, (1600, 3200))
        if im is None: print(vid, p, 'ERR'); continue
        W, H = im.size
        im.crop((int(W * 0.55), 0, W, int(H * 0.5))).convert('L').save(f'{outdir}/v{vid}_zoom_p{p:03d}.jpg', quality=70)
    sys.exit()

TW, TH = 120, 170
CW, CH = 140, 258
thumbs, trs, stats = [], [], []
for p in range(1, n + 1):
    im = render(p, (1000, 2000))
    if im is None:
        thumbs.append(Image.new('L', (TW, TH), 128)); trs.append(Image.new('L', (CW, CH), 128)); stats.append({'p': p, 'err': 1}); continue
    W, H = im.size
    a = np.asarray(im) < 128
    stats.append({'p': p, 'ink': round(float(a.mean()), 4), 'right_top': round(float(a[:int(H * .45), int(W * .7):].mean()), 4), 'lower': round(float(a[int(H * .55):].mean()), 4), 'size': [W, H]})
    thumbs.append(label(im.resize((TW, TH), Image.LANCZOS), str(p)))
    trs.append(label(im.crop((int(W * 0.68), 0, W, int(H * 0.42))).resize((CW, CH), Image.LANCZOS), str(p)))

def sheet(items, cols, rows, w, h, name):
    per = cols * rows
    for k in range(0, len(items), per):
        sh = Image.new('L', (cols * w, rows * h), 255)
        for i, it in enumerate(items[k:k + per]):
            sh.paste(it, ((i % cols) * w, (i // cols) * h))
        sh.save(f'{outdir}/v{vid}_{name}_{k // per + 1}.jpg', quality=60)
sheet(thumbs, 15, 4, TW, TH, 'thumb')
sheet(trs, 12, 4, CW, CH, 'tr')
with open(f'{outdir}/v{vid}_stats.jsonl', 'w') as f:
    for s in stats: f.write(json.dumps(s) + '\n')
