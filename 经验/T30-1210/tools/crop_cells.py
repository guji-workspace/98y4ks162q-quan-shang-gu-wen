import sys,os,json,collections
import numpy as np
from PIL import Image
ws=os.path.abspath(sys.argv[1]); keys=[l.strip() for l in open(sys.argv[2]) if l.strip()]; out=sys.argv[3]
os.environ['GUJI_WORKSPACE']=ws
from guji_manager._cv import load_book, sources as S
from guji_manager.cli_source import _src, _locate
byv=collections.defaultdict(lambda: collections.defaultdict(list))
for k in keys:
    p=k.split(':'); byv[p[0]][int(p[1])].append(k)
src=_src(); os.makedirs(out,exist_ok=True)
for v,pages in sorted(byv.items()):
    book=load_book(v); bid,vol=_locate(src,S,v)
    table=S.read_table(src,bid,vol,book.source_rev)
    sub=dict(table); sub['pages']=[p for p in table['pages'] if int(p['page']) in pages]
    S.pull(src,sub,book.raw_path)
    for pg,cells in pages.items():
        fp=f'{ws}/products/{v}/cell_shrink/p{pg:04d}.json'
        if not os.path.exists(fp): print('no shrink',v,pg); continue
        bb={c['id']:c for col in json.load(open(fp))['char_index']['columns'] for c in col['chars']}
        try: im=np.array(Image.open(book.raw_path(pg)).convert('L'))
        except Exception as e: print('noimg',v,pg,e); continue
        W=im.shape[1]
        for cid in cells:
            c=bb.get(cid)
            if not c: print('no cell',cid); continue
            x0,y0,x1,y1=[int(round(t)) for t in c['bbox_page']]
            p=im[max(y0,0):y1,max(W-1-x1,0):W-1-x0]
            if p.size: Image.fromarray(p).save(f"{out}/{cid.replace(':','_')}.png")
        try: book.raw_path(pg).unlink()
        except Exception: pass
    print(v,len(os.listdir(out)),flush=True)
