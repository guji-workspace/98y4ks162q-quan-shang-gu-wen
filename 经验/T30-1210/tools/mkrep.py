import json,random,sys,os
from PIL import Image,ImageDraw,ImageFont
rows=[l.split('\t') for l in open(sys.argv[1]).read().split('\n')]
crops=sys.argv[2]; out=sys.argv[3]; seed=int(sys.argv[4]); os.makedirs(out,exist_ok=True)
random.seed(seed); random.shuffle(rows)
f1=ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',22)
import glob
jf=(glob.glob('/home/user/open-guji-cv/fonts/jigmo/*.ttf')+glob.glob('/home/user/open-guji-cv/fonts/jigmo/*.otf'))
f2=ImageFont.truetype(jf[0],22) if jf else f1
def has(font,ch):
    try: return font.getmask(ch).getbbox() is not None
    except Exception: return False
idx={}
N=30
for s in range(0,len(rows),N):
    ch=rows[s:s+N]; W=Image.new('L',(6*200,5*215),255); d=ImageDraw.Draw(W); opts=[]
    for i,r in enumerate(ch):
        im=Image.open(f"{crops}/{r[0].replace(':','_')}.png").convert('L'); im.thumbnail((190,160))
        x,y=(i%6)*200,(i//6)*215
        W.paste(im,(x+5,y+22))
        o=[r[1],r[2]]; random.shuffle(o); opts.append(o)
        d.text((x+4,y+2),str(i),fill=0,font=f1)
        t=f"A{o[0]}  B{o[1]}"
        xx=x+4
        for lab,c in (('A',o[0]),('B',o[1])):
            d.text((xx,y+186),lab,fill=0,font=f1); xx+=16
            d.text((xx,y+186),c,fill=0,font=f1 if has(f1,c) else f2); xx+=40
    W.save(f'{out}/s{s//N:02d}.png'); idx[f's{s//N:02d}']=[(r[0],r[1],r[2],o) for r,o in zip(ch,opts)]
json.dump(idx,open(f'{out}/idx.json','w'),ensure_ascii=False); print(len(idx))
