import json,glob,os,random,collections
from PIL import Image,ImageDraw,ImageFont
pool=json.load(open('/tmp/g2_pool.json'))
raw={}
for d in glob.glob('/tmp/raw/sgw*'):
    v=d[-3:]
    raw[v]={int(os.path.basename(f)[:-4]) for f in glob.glob(d+'/*.png')}
cells=[(ch,v,p,i,cov) for ch,L in pool.items() for (v,p,i,cov) in L if v in raw and p in raw[v]]
print(len(cells),'cells on raw pages')
random.seed(20261209)
# stratify by char frequency across whole pool
freq={ch:len(L) for ch,L in pool.items()}
hi=[c for c in cells if freq[c[0]]>=500]; mid=[c for c in cells if 50<=freq[c[0]]<500]; lo=[c for c in cells if freq[c[0]]<50]
print(len(hi),len(mid),len(lo))
S=random.sample(hi,50)+random.sample(mid,50)+random.sample(lo,min(50,len(lo)))
random.shuffle(S)
os.makedirs('/tmp/g2gate',exist_ok=True)
json.dump([dict(n=k+1,ch=s[0],vol=s[1],page=s[2],id=s[3],cov=s[4]) for k,s in enumerate(S)],open('/tmp/g2gate/key.json','w'),ensure_ascii=False)
font=ImageFont.load_default()
T=100
for sheet in range(0,len(S),30):
    ims=[]
    for k,s in enumerate(S[sheet:sheet+30]):
        ch,v,p,i,cov=s
        base=glob.glob(f'pk44/{v}/**/cell_shrink',recursive=True)[0]
        d=json.load(open(f'{base}/p{p:04d}.json'))['char_index']
        b=[c for col in d['columns'] for c in col['chars'] if c['id']==i][0]['bbox_page']
        im=Image.open(f'/tmp/raw/sgw{v}/{p}.png').convert('L'); W=im.size[0]
        x0,x1,y0,y1=int(W-1-b[2]),int(W-1-b[0]),int(b[1]),int(b[3])
        t=im.crop((x0-6,y0-6,x1+6,y1+6)); t.thumbnail((T,T)); 
        c=Image.new('RGB',(T+8,T+22),'white'); c.paste(t.convert('RGB'),(4,18)); ImageDraw.Draw(c).text((4,3),str(sheet+k+1),fill=(200,0,0),font=font); ims.append(c)
    sh=Image.new('RGB',(6*(T+8),5*(T+22)),'white')
    for k,c in enumerate(ims): sh.paste(c,((k%6)*(T+8),(k//6)*(T+22)))
    sh.save(f'/tmp/g2gate/sheet{sheet//30+1}.png')
print('sheets',(len(S)+29)//30)
