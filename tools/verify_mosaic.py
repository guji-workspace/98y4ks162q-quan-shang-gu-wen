#!/usr/bin/env python3
"""卷首叶核对：据 census workflow 的 win 表（v<册>_win_<k>.jpg），把每个待核卷的 [p-1|p|p+1] 三格拼成一图（每图 12 卷），看图核卷题。
用法：改下面的路径后 python3 verify_mosaic.py out.jpg 册号(后三位) ...  （12-09 用过；路径写死在 /tmp）"""
import json,sys,os
from PIL import Image, ImageDraw
d=json.load(open('/home/user/98y4ks162q-quan-shang-gu-wen/目录/卷首叶表.json'))
spec=dict(s.split('=') for s in open('/tmp/winspec.txt').read().split(';'))
def pages_of(v):
    out=[]
    for r in spec[v].split(','):
        a,_,b=r.partition('-');out+=range(int(a),int(b or a)+1)
    return out
def cell(v,p):
    pg=pages_of(v)
    if p not in pg: return None
    i=pg.index(p); k=i//48; j=i%48; r,c=divmod(j,12)
    f=f'/tmp/cen2/B/v{v}_win_{k+1}.jpg'
    if not os.path.exists(f): return None
    return Image.open(f).crop((c*140,r*258,c*140+140,r*258+258))
def targets(vols):
    t=[]
    for v in vols:
        x=d['vols'][str(int(v)-470)]
        for j in x['juan']:
            if j.get('confidence')=='eye': t.append((v,j['collection']+str(j['juan']),j['page_from']))
    return t
def build(ts,out):
    W=140*3+10; H=258+22
    cols=3 if len(ts)>=3 else len(ts)
    sheet=Image.new('RGB',(2*W,((len(ts)+1)//2)*H),'white')
    dr=ImageDraw.Draw(sheet)
    for n,(v,name,pf) in enumerate(ts):
        ox=(n%2)*W; oy=(n//2)*H
        dr.text((ox+2,oy+4),f'vol{int(v)-470} {name} pf={pf}  [p-1 | p | p+1]',fill=(200,0,0))
        for m,p in enumerate((pf-1,pf,pf+1)):
            im=cell(v,p)
            if im is None: continue
            sheet.paste(im.convert('RGB'),(ox+m*140,oy+20))
            dr.rectangle((ox+m*140,oy+20,ox+m*140+139,oy+20+257),outline=(255,0,0) if m==1 else (180,180,180))
    sheet.save(out,quality=75)
if __name__=='__main__':
    vols=sys.argv[2:]; ts=targets(vols); print(len(ts))
    build(ts,sys.argv[1])
