import json,random,sys,glob
from PIL import Image,ImageDraw,ImageFont
f1=ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',24)
random.seed(5); allsel={}
for v in sys.argv[1:]:
    rel=json.load(open(f'rel_{v}.json')); s=random.sample(rel,min(30,len(rel))); allsel[v]=[x[0] for x in s]
    W=Image.new('L',(6*200,5*215),255); d=ImageDraw.Draw(W)
    for i,(k,c,m,r) in enumerate(s):
        im=Image.open(f"/tmp/crops{v}/{k.replace(':','_')}.png").convert('L'); im.thumbnail((190,160))
        x,y=(i%6)*200,(i//6)*215; W.paste(im,(x+5,y+22)); d.text((x+4,y+2),str(i),fill=0,font=f1); d.text((x+4,y+186),'= '+c,fill=0,font=f1)
    W.save(f'/tmp/chk{v}.png')
json.dump(allsel,open('chk_keys.json','w'))
