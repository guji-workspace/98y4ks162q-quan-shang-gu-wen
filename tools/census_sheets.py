#!/usr/bin/env python3
"""普查接触图：整页缩略图表、右上卷题区表、逐页墨量。
用法：census_sheets.py in.djvu outdir [zoom=页,页,...]
 - 无 zoom：出 v<册>_thumb_<k>.jpg（整页，每张 60 页）、v<册>_tr_<k>.jpg（右上卷题区，每张 48 页）、v<册>_stats.jsonl
 - zoom=…：只出 v<册>_zoom_p<页>.jpg（右上 45%×50%，较大）"""
import subprocess, sys, os, io, json
import numpy as np
from PIL import Image, ImageDraw
src, outdir = sys.argv[1:3]
def prange(t):
    out = []
    for r in t.split(','):
        a, _, b = r.partition('-'); out += range(int(a), int(b or a) + 1)
    return out
zoom = prange(sys.argv[3][5:]) if len(sys.argv) > 3 and sys.argv[3].startswith('zoom=') else None
win = prange(sys.argv[3][4:]) if len(sys.argv) > 3 and sys.argv[3].startswith('win=') else None
big = prange(sys.argv[3][4:]) if len(sys.argv) > 3 and sys.argv[3].startswith('big=') else None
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

if big:
    ims = []
    for p in big:
        if p > n: continue
        im = render(p, (800, 1600))
        im = im.resize((240, 340), Image.LANCZOS) if im is not None else Image.new('L', (240, 340), 128)
        d = ImageDraw.Draw(im); d.rectangle((0, 0, 40, 16), fill=255); d.text((2, 2), str(p), fill=0)
        ims.append(im)
    for k in range(0, len(ims), 32):
        sh = Image.new('L', (8 * 240, 4 * 340), 255)
        for i, it in enumerate(ims[k:k + 32]): sh.paste(it, ((i % 8) * 240, (i // 8) * 340))
        sh.save(f'{outdir}/v{vid}_big_{k // 32 + 1}.jpg', quality=70)
    sys.exit()
if zoom:
    for p in zoom:
        im = render(p, (1600, 3200))
        if im is None: print(vid, p, 'ERR'); continue
        W, H = im.size
        im.crop((int(W * 0.55), 0, W, int(H * 0.5))).convert('L').save(f'{outdir}/v{vid}_zoom_p{p:03d}.jpg', quality=70)
    sys.exit()

def colstats(a):
    """逐叶栏位空栏数（取自 leaf_cols.py）：ncol 栏数、empty 空栏数。"""
    H, W = a.shape
    rows = np.where(a.mean(1) > 0.05)[0]
    if len(rows) < 20: return {'ncol': 0, 'empty': 0}
    y0, y1 = rows[0], rows[-1]
    inner = a[y0 + int((y1 - y0) * 0.1): y1 - int((y1 - y0) * 0.1)]
    cp = inner.mean(0); lines = np.where(cp > 0.55)[0]
    ls = []
    for x in lines:
        if ls and x - ls[-1][-1] <= 3: ls[-1].append(x)
        else: ls.append([x])
    xs = [int(np.mean(g)) for g in ls]
    gaps = []
    for i in range(len(xs) - 1):
        w = xs[i + 1] - xs[i]
        if w < 20 or w > 200: continue
        gaps.append(float(inner[:, xs[i] + 6: xs[i + 1] - 5].mean()))
    return {'ncol': len(gaps), 'empty': sum(1 for g in gaps if g < 0.012), 'gaps': [round(g, 3) for g in gaps]}

TW, TH = 120, 170
CW, CH = 140, 258
thumbs, trs, stats = [], [], []
for p in (win if win else range(1, n + 1)):
    if p > n: continue
    im = render(p, (1000, 2000))
    if im is None:
        thumbs.append(Image.new('L', (TW, TH), 128)); trs.append(Image.new('L', (CW, CH), 128)); stats.append({'p': p, 'err': 1}); continue
    W, H = im.size
    a = np.asarray(im) < 128
    stats.append({'p': p, 'ink': round(float(a.mean()), 4), 'right_top': round(float(a[:int(H * .45), int(W * .7):].mean()), 4), 'lower': round(float(a[int(H * .55):].mean()), 4), 'size': [W, H], **colstats(a)})
    thumbs.append(label(im.resize((TW, TH), Image.LANCZOS), str(p)))
    trs.append(label(im.crop((int(W * 0.68), 0, W, int(H * 0.42))).resize((CW, CH), Image.LANCZOS), str(p)))
    if win: thumbs.pop()

def sheet(items, cols, rows, w, h, name):
    per = cols * rows
    for k in range(0, len(items), per):
        sh = Image.new('L', (cols * w, rows * h), 255)
        for i, it in enumerate(items[k:k + per]):
            sh.paste(it, ((i % cols) * w, (i // cols) * h))
        sh.save(f'{outdir}/v{vid}_{name}_{k // per + 1}.jpg', quality=60)
if not win: sheet(thumbs, 15, 4, TW, TH, 'thumb')
sheet(trs, 12, 4, CW, CH, 'win' if win else 'tr')
with open(f'{outdir}/v{vid}_stats.jsonl', 'w') as f:
    for s in stats: f.write(json.dumps(s) + '\n')
