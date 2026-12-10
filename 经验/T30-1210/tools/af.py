import sys
from PIL import Image
v=sys.argv[1]; out=[]
for l in open(f'/tmp/rows{v}.tsv').read().split('\n'):
    k=l.split('\t')[0]
    try: w,h=Image.open(f"/tmp/crops{v}/{k.replace(':','_')}.png").size
    except Exception: continue
    if h<90 or not 0.42<=w/h<=1.6: continue
    out.append(l)
open(f'/tmp/rowsf{v}.tsv','w').write('\n'.join(out)); print(v,len(out))
