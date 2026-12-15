import json,sys
from PIL import Image, ImageDraw
Image.MAX_IMAGE_PIXELS=None
arm,v,p,c,raw=sys.argv[1:6]; p=int(p); c=int(c)
P=f'/home/user/packs/{arm}/{v}'
w=json.load(open(f'{P}/column_warp/p{p:04d}.json'))['column_windows']['columns']
cw=[x for x in w if x['col']==c][0]
cells=[x for x in [y for y in json.load(open(f'{P}/row_segment/p{p:04d}.json'))['cells']['columns'] if y['col']==c][0]['cells'] if x.get('kind')!='blank']
bt=cw['border_top_y']
xl=cw['left_line']['x_at_top']; xr=cw['right_line']['x_at_top']
im=Image.open(f'{raw}/{p}.png').convert('RGB')
W=im.width; x0,x1=int(W-max(xl,xr)-30),int(W-min(xl,xr)+30)
y0=int(bt)-20; y1=int(cw['bottom_y'])+20
cr=im.crop((x0,y0,x1,y1)); d=ImageDraw.Draw(cr)
for x in cells:
    for y in (x['y0'],x['y1']):
        yy=bt+y-y0; d.line([(0,yy),(cr.width*0.55,yy)],fill=(255,0,0),width=3)
M=json.load(open(f'/home/user/98y4ks162q-quan-shang-gu-wen/切分验收/T8-600列-种子20261210/marks/{v}.json')).get(f'{p}:{c}')
if M:
    for b in M['bounds']:
        yy=b-y0; d.line([(cr.width*0.45,yy),(cr.width,yy)],fill=(0,0,255),width=3)
H=cr.height; k=3
for i in range(k):
    seg=cr.crop((0,i*H//k,cr.width,(i+1)*H//k)); seg.save(f'/home/user/work/ovl_{arm}_{v}_{p}_{c}_{i}.png')
print(cr.size,x0,y0)
