import numpy as np
from PIL import Image
def _minpool(a,f):
    h,w=a.shape; h2,w2=h//f*f,w//f*f
    return a[:h2,:w2].reshape(h2//f,f,w2//f,f).min(axis=(1,3))
def content_bbox(im, target=700):
    """框线＋文字的外包框（占整页比例）：最小值池化后阈值，行列墨量超阈值的外缘。"""
    a=np.asarray(im.convert('L')).astype(np.float32)
    h,w=a.shape
    f=max(1,w//target)
    m=_minpool(a,f)
    lo,hi=np.percentile(m,[2,70])
    d=m<(lo+(hi-lo)*0.5)
    H,W=d.shape
    cf=d.sum(axis=0); rf=d.sum(axis=1)
    cm=cf[int(W*.02):int(W*.98)]; rm=rf[int(H*.02):int(H*.98)]
    ct=max(cm.max()*0.25,3); rt=max(rm.max()*0.25,3)
    cols=np.nonzero(cf>ct)[0]; rows=np.nonzero(rf>rt)[0]
    cols=cols[(cols>W*.02)&(cols<W*.98)]; rows=rows[(rows>H*.02)&(rows<H*.98)]
    if len(cols)<5 or len(rows)<5: return None
    return (cols.min()/W, rows.min()/H, (cols.max()+1)/W, (rows.max()+1)/H)
