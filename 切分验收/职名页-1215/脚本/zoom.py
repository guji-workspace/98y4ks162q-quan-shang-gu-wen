import json,sys
from PIL import Image, ImageDraw
Image.MAX_IMAGE_PIXELS=None
v,p,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); ya,yb=int(sys.argv[4]),int(sys.argv[5])
ys_override=json.loads(sys.argv[6]) if len(sys.argv)>6 else None
P=f'/home/user/packs/F/{v}'
w=[x for x in json.load(open(f'{P}/column_warp/p{p:04d}.json'))['column_windows']['columns'] if x['col']==c][0]
col=[y for y in json.load(open(f'{P}/row_segment/p{p:04d}.json'))['cells']['columns'] if y['col']==c][0]
cells=[x for x in col['cells'] if x.get('kind')!='blank']
ys=ys_override or ([cells[0]['y0']]+[x['y1'] for x in cells])
im=Image.open(f'/home/user/raw{v}/{p}.png').convert('RGB'); W=im.width
bt=w['border_top_y']; xl=w['left_line']['x_at_top']; xr=w['right_line']['x_at_top']
x0=int(W-max(xl,xr)); x1=int(W-min(xl,xr))
cr=im.crop((x0,int(bt)+ya,x1,int(bt)+yb)); d=ImageDraw.Draw(cr)
for i,y in enumerate(ys):
    if ya<=y<=yb: d.line([(40,y-ya),(cr.width-40,y-ya)],fill=(255,0,0),width=2); d.text((2,y-ya-12),f'{i}:{round(y)}',fill=(255,0,0))
for y in range((ya//100+1)*100,yb,100): d.line([(cr.width-14,y-ya),(cr.width,y-ya)],fill=(0,0,255),width=2); d.text((cr.width-44,y-ya-5),str(y),fill=(0,0,255))
cr.save(f'/home/user/work/zoom_{v}_{p}_{c}_{ya}.png')
