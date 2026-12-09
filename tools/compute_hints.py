import json,glob,os,sys,numpy as np
from multiprocessing import Pool
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
def work(a):
    v,f=a
    p=int(os.path.basename(f)[1:5])
    try:
        d=json.load(open(f)); d=d.get('border_detect',d); b=d.get('borders',d)
        W=b['width']; t=b['top']; ytop=t['y_at_right']+t['slope']*W/2
        ip=f'/home/user/98y4ks162q-quan-shang-gu-wen/data_full/{v}/{p}.png'
        im=np.array(Image.open(ip).convert('L'))
    except Exception: return v,p,None
    ink=(im[:,int(W*0.2):int(W*0.8)]<128).mean(1); y0=max(0,int(ytop)-160); y1=min(im.shape[0],int(ytop)+200)
    runs=[];s=None
    for y in range(y0,y1):
        if ink[y]>0.35:
            if s is None:s=y
        elif s is not None: runs.append((s,y-1));s=None
    for a_,ee in runs:
        if ee-a_+1>=40 and a_-70<=ytop<=ee+10: return v,p,int(ee)+18
    return v,p,None
if __name__=='__main__':
    jobs=[]
    for v in ['001','002','003','004','005','006','007','008','009','010','011','012']:
        base=glob.glob(f'/home/user/pk44/{v}/**/border_detect',recursive=True)[0]
        jobs+=[(v,f) for f in sorted(glob.glob(base+'/p*.json'))]
    out={}
    with Pool(8) as pool:
        for v,p,h in pool.imap_unordered(work,jobs,chunksize=8):
            out.setdefault(v,{})
            if h: out[v][p]=h
    json.dump(out,open('/tmp/hints_all2.json','w'))
    print({v:len(x) for v,x in sorted(out.items())})
