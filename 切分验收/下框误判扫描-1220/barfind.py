import json,sys,numpy as np
from PIL import Image
def bar(vol,pg):
    im=Image.open(f'/home/user/bimg/raw/{vol}/{pg}.png').convert('L'); W,H=im.size
    a=np.array(im)<128
    R=f'/home/user/pkcpl/{vol}/{vol}'
    b=json.load(open(f'{R}/border_detect/p{pg:04d}.json'))['borders']
    v=b['verticals']; 
    rs=json.load(open(f'{R}/row_segment/p{pg:04d}.json'))['cells']['columns']
    xs=[W-t[0] for c in rs for q in c['cells'] for t in q['quad_page']]
    x0,x1=int(np.percentile(xs,5)),int(np.percentile(xs,95))
    # strip of body width; row density
    dens=a[:,x0:x1].mean(axis=1)
    y0=int(b['bottom']['y_at_right'])-300
    ys=[y for y in range(max(0,y0),H) if dens[y]>0.6]
    # first y of a run >=25px of dens>0.6
    run=0
    for y in range(max(0,y0),H):
        run=run+1 if dens[y]>0.6 else 0
        if run>=25: return y-24,int(b['bottom']['y_at_right']),x0,x1
    return None,int(b['bottom']['y_at_right']),x0,x1
for vp in sys.argv[1:]:
    v,p=vp.split(':'); print(vp,bar(v,int(p)))
