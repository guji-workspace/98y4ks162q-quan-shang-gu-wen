"""补页登记：主套 CADAL08 + 备用套 SSID（只补坏页）。
 新册：解全册 DjVu 成叶 zip（解不出的页用补页图占位）→ 页表 r001，s1=CADAL(commons 根)，s2=SSID(commons-patch)。
 已登记册（--existing）：读 r001，换补页，出 r002。
补页的页记 src=s2:…、ops=[{manual:说明, patch:{…}}]（manual 不带 by＝回传 Commons 时用根的原页，不会把别套的图传上去）。
"""
import sys,os,json,io,re,zipfile,subprocess,tempfile,argparse
from pathlib import Path
from types import SimpleNamespace
from guji_manager._cv import sources as S
from guji_manager.datastore import pagemeta as PM
import guji_manager.cli_source as C

ap=argparse.ArgumentParser()
ap.add_argument('--vol',required=True); ap.add_argument('--djvu',required=True); ap.add_argument('--ssid',required=True)
ap.add_argument('--cadal-info',required=True); ap.add_argument('--ssid-info',required=True)
ap.add_argument('--patch-dir',required=True); ap.add_argument('--pages',required=True)   # 逗号
ap.add_argument('--reasons',required=True)      # json {页: 原因}
ap.add_argument('--report',required=True)       # patch_report 中本册的 json 路径片段（文件）
ap.add_argument('--existing',action='store_true'); ap.add_argument('--dry-run',action='store_true')
ap.add_argument('--why',required=True); ap.add_argument('--by',default=os.environ.get('GUJI_ACTOR') or 'claude-sgw')
a=ap.parse_args()
BOOK='98y4ks162q'; vol=S.norm_vol(a.vol)
pages_t=[int(x) for x in a.pages.split(',')]
reasons={int(k):v for k,v in json.loads(a.reasons).items()}
rep={int(k):v for k,v in json.load(open(a.report)).items()}
src=C._src()
cinfo=json.load(open(a.cadal_info)) if not a.existing else None; sinfo=json.load(open(a.ssid_info))
args=SimpleNamespace(dry_run=a.dry_run,by=a.by,no_pagemeta=False,src_sizes=None,no_detect=False,why=a.why)

# 源件记录
rec1=S.commons_source(Path(a.djvu),cinfo) if not a.existing else {'file':'(existing s1)','sha256':'-'*64}
rec2=S.commons_source(Path(a.ssid),sinfo); rec2['kind']='commons-patch'
for r in (rec1,rec2): print('源件',r['file'],r['sha256'][:12])
if not a.dry_run:
    if not a.existing: rec1['r2']=S.store_original(src,BOOK,vol,rec1)
    rec2['r2']=S.store_original(src,BOOK,vol,rec2)
    print('已存 R2',rec2['r2'])

def patch_ops(p):
    r=rep[p]
    return [{"manual":f"补配：主套 CADAL08 第{p}页{reasons[p]}，换用 SSID 第{p}页（同版黃岡王氏刻本），背景归一后按版框缩放入主套页框",
             "patch":{"from":"s2","leaf":p,"reason":reasons[p],"scale":r['scale'],"offset":r['offset'],"canvas":r['size'],"bg_norm":True}}]
def s2name(p): return f"{Path(rec2['file']).stem.split('_')[0]}_{p:04d}.jpg"
level,enc=None,S.ENCODING
if a.existing:
    t=S.read_table(src,BOOK,vol)
    level=1 if t.get('encoding')==S.ENCODING_FAST else None
    blobs={}
    for row in t['pages']:
        p=row['page']
        if p in pages_t:
            data=S.encode_page(__import__('PIL.Image',fromlist=['x']).open(f"{a.patch_dir}/{p:04d}.png"),level)
            s=S.sha256(data); blobs[s]=data
            w,h=S.png_size(data)
            row.update({"sha256":s,"bytes":len(data),"w":w,"h":h,"src":f"s2:{s2name(p)}","ops":patch_ops(p)})
    t['sources']=[*[x for x in t['sources'] if x['key']=='s1'],{"key":"s2",**{k:v for k,v in rec2.items() if k!='path'}}]
    for k in ("rev","prev","prev_sha256","created","by","why","changed","n_pages"): t.pop(k,None)
    table=t
else:
    from PIL import Image
    with tempfile.TemporaryDirectory() as td:
        z=Path(td)/'leaves.zip'
        n=S.djvu_count(Path(a.djvu)); stem=re.sub(r"[^A-Za-z0-9-]+","_",Path(a.djvu).stem).strip("_")
        with zipfile.ZipFile(z,'w',zipfile.ZIP_STORED) as zf:
            for i in range(1,n+1):
                name=f"{stem}_{i:04d}.tif"
                if i in pages_t:
                    zf.write(f"{a.patch_dir}/{i:04d}.png",name); continue
                tif=Path(td)/'p.tif'
                r=subprocess.run(['ddjvu','-format=tiff',f'-page={i}',a.djvu,str(tif)])
                if r.returncode: raise SystemExit(f'p{i} 解码失败且不在补页表')
                zf.write(tif,name)
        lv,enc=C._png_level(args,src,S,vol) if False else (S.FAST_LEVEL,S.ENCODING_FAST)
        pages,blobs=S.build_from_zip(z,source_key='s1',level=lv)
    level=lv
    for row in pages:
        if row['page'] in pages_t:
            p=row['page']; row['src']=f"s2:{s2name(p)}"; row['ops']=patch_ops(p)
    table=S.new_table(BOOK,vol,ws=BOOK,book=vol,sources=[{"key":"s1",**{k:v for k,v in rec1.items() if k!='path'}},
                      {"key":"s2",**{k:v for k,v in rec2.items() if k!='path'}}],pages=pages,encoding=enc,decoder="ddjvu")
print('页表',len(table['pages']),'页；补页',len(pages_t),'张；blobs',len(blobs))
C._finish(src,args,table,blobs,a.why,pagemeta=not a.existing)
