import json,sys,cv2,numpy as np,random
def tile(vol,page,col,start,n,scale=0.3):
    g=cv2.imread(f'/home/user/img{vol}/{page}.png');W=g.shape[1]
    d=json.load(open(f'/home/user/pk/{vol}/row_segment/p{page:04d}.json'))['cells']
    c=[c for c in d['columns'] if c['col']==col][0]
    cs=c['cells'][max(0,start-2):start-1+n+1]
    xs=[p[0] for x in cs for p in x['quad_page']];ys=[p[1] for x in cs for p in x['quad_page']]
    xa,xb=int(W-max(xs))-15,int(W-min(xs))+15;ya,yb=int(min(ys)),int(max(ys))
    im=g[ya:yb,max(xa,0):xb].copy()
    for x in cs:
        y=int(min(p[1] for p in x['quad_page'])-ya);cv2.line(im,(0,y),(im.shape[1],y),(0,0,255),4)
    im=cv2.resize(im,None,fx=scale,fy=scale,interpolation=cv2.INTER_AREA)
    cv2.putText(im,f'{vol}:{page}:{col}#{start}',(2,14),cv2.FONT_HERSHEY_SIMPLEX,0.45,(255,0,0),1)
    return im
def sheet(items,out,scale=0.3):
    ts=[tile(*it,scale=scale) for it in items];H=max(t.shape[0] for t in ts)
    row=[]
    for t in ts:
        p=np.full((H,t.shape[1],3),255,np.uint8);p[:t.shape[0]]=t;row+= [p,np.full((H,8,3),120,np.uint8)]
    cv2.imwrite(out,np.hstack(row))
if __name__=='__main__':
    random.seed(1);pool=[]
    for v in ['001','002','003','004','005','006','007','008','009','010','011','012']:
        for x in json.load(open(f'/home/user/work/c5_{v}.json')): pool.append((v,x[0],x[1],x[2],x[3]))
    s=random.sample(pool,24);json.dump(s,open('/home/user/work/sample24.json','w'))
    for k in range(3): sheet(s[k*8:(k+1)*8],f'/tmp/rs{k}.jpg')
