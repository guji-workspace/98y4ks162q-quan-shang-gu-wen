import json,sys
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
v,p,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); thr=float(sys.argv[4]) if len(sys.argv)>4 else 4
P=f'/home/user/packs/F/{v}'
w=[x for x in json.load(open(f'{P}/column_warp/p{p:04d}.json'))['column_windows']['columns'] if x['col']==c][0]
col=[y for y in json.load(open(f'{P}/row_segment/p{p:04d}.json'))['cells']['columns'] if y['col']==c][0]
cells=[x for x in col['cells'] if x.get('kind')!='blank']
bt=w['border_top_y']; xl=w['left_line']['x_at_top']; xr=w['right_line']['x_at_top']
im=Image.open(f'/home/user/raw{v}/{p}.png').convert('L'); W=im.width
x0=int(W-max(xl,xr))+45; x1=int(W-min(xl,xr))-45
a=(np.array(im.crop((x0,int(bt),x1,int(w['bottom_y']))))<128)
sm=np.convolve(a.sum(1).astype(float),np.ones(5)/5,'same')
runs=[];s=None
for y,val in enumerate(sm):
    if val<thr and s is None: s=y
    if val>=thr and s is not None:
        if y-s>=5: runs.append((s,y)); 
        s=None
ys=[cells[0]['y0']]+[x['y1'] for x in cells]
print('cells',len(cells),'gap runs',len(runs))
print('product ys',[round(y) for y in ys])
print('gaps',[(a_,b_) for a_,b_ in runs])
