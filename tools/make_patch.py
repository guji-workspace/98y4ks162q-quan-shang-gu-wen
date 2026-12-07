"""补页：把备用套（SSID）的一页变换到主套（CADAL08）页面尺寸与版框位置。
变换＝同册同奇偶页（左右半叶）的内容外包框比例中位数（逐页抖动取中位抵消）。
用法：make_patch.py <册> <cadal.djvu> <ssid页图目录> <页…>
"""
import sys,os,glob,subprocess,json,statistics
sys.path.insert(0,os.path.dirname(__file__))
import numpy as np, cv2
from PIL import Image
from geom import content_bbox

def djsize(djvu,p):
    o=subprocess.run(['djvused',djvu,'-e',f'select {p}; size'],capture_output=True,text=True).stdout
    try:
        d=dict(kv.split('=') for kv in o.split()); return int(d['width']),int(d['height'])
    except Exception: return None

def norm_bg(g):
    k=max(15,g.shape[1]//40)|1
    bg=cv2.dilate(g,np.ones((k,k),np.uint8)); bg=cv2.GaussianBlur(bg,(0,0),k)
    out=np.clip(g.astype(np.float32)/np.maximum(bg,1)*255,0,255)
    # 轻度拉伸：把纸色推到白、笔画保持灰度
    out=np.clip((out-110)/(215-110)*255,0,255)
    return out.astype(np.uint8)

def estimate(n,cdir,sdir,exclude,parity):
    kxs=[];kys=[];oxs=[];oys=[]
    for f in sorted(glob.glob(f'{cdir}/p*.pgm')):
        p=int(f[-7:-4])
        if p%2!=parity or p in exclude or p<4: continue
        s=f'{sdir}/g-{p:03d}.pgm'
        if not os.path.exists(s): continue
        bc,bs=content_bbox(Image.open(f)),content_bbox(Image.open(s))
        if not bc or not bs: continue
        # 只用正文饱满的页（宽高占比大）
        if (bc[2]-bc[0])<0.7 or (bc[3]-bc[1])<0.7 or (bs[2]-bs[0])<0.5: continue
        kx=(bc[2]-bc[0])/(bs[2]-bs[0]); ky=(bc[3]-bc[1])/(bs[3]-bs[1])
        kxs.append(kx);kys.append(ky);oxs.append(bc[0]-bs[0]*kx);oys.append(bc[1]-bs[1]*ky)
    m=statistics.median
    return dict(kx=m(kxs),ky=m(kys),ox=m(oxs),oy=m(oys),n=len(kxs),
                kx_sd=float(np.std(kxs)),ox_sd=float(np.std(oxs)),oy_sd=float(np.std(oys)))

def cadal_median(cdir,exclude,parity):
    bs=[]
    for f in sorted(glob.glob(f'{cdir}/p*.pgm')):
        p=int(f[-7:-4])
        if p%2!=parity or p in exclude or p<4: continue
        b=content_bbox(Image.open(f))
        if b and (b[2]-b[0])>0.7 and (b[3]-b[1])>0.7: bs.append(b)
    a=np.array(bs); return [float(np.median(a[:,i])) for i in range(4)],[float(np.std(a[:,i])) for i in range(4)],len(bs)

def make(n,djvu,cdir,sdir_pgm,ssid_imgs,pages,outdir,exclude):
    os.makedirs(outdir,exist_ok=True)
    est={par:cadal_median(cdir,exclude,par) for par in (0,1)}
    sizes=[djsize(djvu,p) for p in range(5,60) if p not in exclude]
    sizes=[s for s in sizes if s]; Wc,Hc=max(set(sizes),key=sizes.count)
    rep={}
    for p in pages:
        (tb,tsd,tn)=est[p%2]; sz=djsize(djvu,p) or (Wc,Hc)
        # decode 失败页 djvused 仍能报尺寸；若与册内众数差太多，用册内众数
        if abs(sz[0]-Wc)>0.2*Wc or abs(sz[1]-Hc)>0.2*Hc: sz=(Wc,Hc)
        W,H=sz
        im=Image.open(ssid_imgs[p]).convert('L'); g=np.asarray(im)
        g=norm_bg(g)
        hs,ws=g.shape
        sb=content_bbox(Image.fromarray(g))
        if not sb or (sb[2]-sb[0])<0.5 or (sb[3]-sb[1])<0.5: raise SystemExit(f'{n} p{p}：SSID 外包框不可靠 {sb}')
        kx=(tb[2]-tb[0])/(sb[2]-sb[0]); ky=(tb[3]-tb[1])/(sb[3]-sb[1])
        sx=kx*W/ws; sy=ky*H/hs
        nw,nh=int(round(ws*sx)),int(round(hs*sy))
        e=dict(ox=tb[0]-sb[0]*kx, oy=tb[1]-sb[1]*ky, sb=[round(v,3) for v in sb], tb=[round(v,3) for v in tb])
        r=cv2.resize(g,(nw,nh),interpolation=cv2.INTER_CUBIC)
        canvas=np.full((H,W),255,np.uint8)
        x0=int(round(e['ox']*W)); y0=int(round(e['oy']*H))
        xa,ya=max(0,x0),max(0,y0); xb,yb=min(W,x0+nw),min(H,y0+nh)
        canvas[ya:yb,xa:xb]=r[ya-y0:yb-y0, xa-x0:xb-x0]
        out=f'{outdir}/{p:04d}.png'
        Image.fromarray(canvas).save(out,optimize=False)
        rep[p]=dict(frame_ssid=e['sb'],frame_target=e['tb'],file=out,size=[W,H],scale=[round(sx,4),round(sy,4)],offset=[x0,y0],src_size=[ws,hs],parity=p%2)
    return est,rep
