import json,sys,os
arm=sys.argv[1]; M='/home/user/98y4ks162q-quan-shang-gu-wen/切分验收/T8-600列-种子20261210/marks/'
tot=ok=0
for v in sorted(os.listdir(f'/home/user/packs/{arm}')):
    for mf in (v+'.json',v+'c.json',v+'x.json'):
        if not os.path.exists(M+mf): continue
        marks=json.load(open(M+mf))
        for k,m in marks.items():
            if m.get('n')!=34: continue
            p,c=map(int,k.split(':'))
            f=f'/home/user/packs/{arm}/{v}/row_segment/p{p:04d}.json'
            if not os.path.exists(f): continue
            d=json.load(open(f))['cells']
            col=[x for x in d['columns'] if x['col']==c]
            if not col: continue
            cells=[x for x in col[0]['cells'] if x.get('kind')!='blank']
            n=len(cells)
            # align: shift = mark first bound - first cell y0 ; max dev
            ys=[x['y0'] for x in cells]+[cells[-1]['y1']] if cells else []
            b=m['bounds']
            dev=None
            if n+1==len(b) or n==len(b):
                k=min(len(b),len(ys))-1; sh=sum(bb-yy for bb,yy in zip(b[:k],ys[:k]))/k; dev=max(abs(bb-yy-sh) for bb,yy in zip(b[:k],ys[:k]))
            tot+=1; good = dev is not None and dev<45; ok+=good
            print(v,k,'cells',n,'mark',m['n'],'maxdev',None if dev is None else round(dev),'OK' if good else 'BAD',col[0]['flags'][:2])
print(ok,'/',tot)
