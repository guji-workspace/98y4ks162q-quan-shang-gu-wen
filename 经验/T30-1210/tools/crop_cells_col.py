# 同 crop_cells.py，另出整列图（红框标目标格）与框外墨比：
#   框外墨比 = 目标格 bbox 外扩 12% 的环带内黑像素(<128)数 / bbox 内黑像素数
# 用法: python crop_cells_col.py <书仓> <keys.txt> <outdir>   （先 ln -sfn <包根> products）
import sys,os,json,collections
import numpy as np
from PIL import Image,ImageDraw
ws=os.path.abspath(sys.argv[1]); keys=[l.strip() for l in open(sys.argv[2]) if l.strip()]; out=sys.argv[3]
os.environ['GUJI_WORKSPACE']=ws
from guji_manager._cv import load_book, sources as S
from guji_manager.cli_source import _src, _locate
byv=collections.defaultdict(lambda: collections.defaultdict(list))
for k in keys:
    p=k.split(':'); byv[p[0]][int(p[1])].append(k)
src=_src(); os.makedirs(out,exist_ok=True); meta={}
for v,pages in sorted(byv.items()):
    book=load_book(v); bid,vol=_locate(src,S,v)
    table=S.read_table(src,bid,vol,book.source_rev)
    sub=dict(table); sub['pages']=[p for p in table['pages'] if int(p['page']) in pages]
    S.pull(src,sub,book.raw_path)
    for pg,cells in pages.items():
        fp=f'{ws}/products/{v}/cell_shrink/p{pg:04d}.json'
        if not os.path.exists(fp): continue
        cols={col['col']:col for col in json.load(open(fp))['char_index']['columns']}
        try: im=np.array(Image.open(book.raw_path(pg)).convert('L'))
        except Exception as e: print('noimg',v,pg,e); continue
        H,W=im.shape
        def box(c):
            x0,y0,x1,y1=[int(round(t)) for t in c['bbox_page']]
            return max(W-1-x1,0),max(y0,0),min(W-1-x0,W),y1
        for cid in cells:
            ci=int(cid.split(':')[2]); col=cols.get(ci)
            c=next((x for x in (col or {}).get('chars',[]) if x['id']==cid),None)
            if not c: continue
            a,b,e,f=box(c); p=im[b:f,a:e]
            if not p.size: continue
            Image.fromarray(p).save(f"{out}/{cid.replace(':','_')}.png")
            dx,dy=int((e-a)*.12),int((f-b)*.12)
            big=im[max(b-dy,0):f+dy,max(a-dx,0):e+dx]<128
            inner=(p<128).sum(); ring=big.sum()-inner
            bs=[box(x) for x in col['chars'] if x.get('bbox_page')]
            ca,cb=min(t[0] for t in bs),min(t[1] for t in bs); ce,cf=max(t[2] for t in bs),max(t[3] for t in bs)
            pad=10; col_im=Image.fromarray(im[max(cb-pad,0):cf+pad,max(ca-pad,0):ce+pad]).convert('RGB')
            d=ImageDraw.Draw(col_im); d.rectangle([a-max(ca-pad,0),b-max(cb-pad,0),e-max(ca-pad,0),f-max(cb-pad,0)],outline=(255,0,0),width=3)
            col_im.save(f"{out}/{cid.replace(':','_')}_col.png")
            meta[cid]={'frame_ink_out_ratio':round(float(ring)/max(float(inner),1),3)}
        try: book.raw_path(pg).unlink()
        except Exception: pass
json.dump(meta,open(f'{out}/meta.json','w'))
print(len(meta))
