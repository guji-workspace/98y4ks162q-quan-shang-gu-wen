import json,glob,collections,sys
root=sys.argv[1]; out=open(sys.argv[2],'w')
d=json.load(open('/home/user/open-guji-cv/config/near_groups/v2.json'))
grp=collections.defaultdict(set)
for g in d['groups'].values():
    for c in g['chars']: grp[c]|=set(g['chars'])
out.write('id\tmach\tref\tdoubts\tingrp\n')
st=collections.Counter(); op=collections.Counter()
for vd in sorted(glob.glob(root+'/[0-9]*')):
    v=vd.rsplit('/',1)[1]; ar={}
    for f in glob.glob(vd+'/align_ref/p*.json'):
        for c in json.load(open(f))['align_ref']['chars']: ar[c['id']]=c
    for f in glob.glob(vd+'/char_decide/p*.json'):
        for col in json.load(open(f))['char_decide']['columns']:
            for c in col['chars']:
                if c.get('sub') or c.get('admit'): continue
                a=ar.get(c['id'],{}); o=a.get('align_op'); op[o]+=1
                if o!='replace': continue
                ref=a.get('align_char') or ''
                if not ref or not c.get('char'): continue
                out.write('\t'.join([c['id'],c['char'],ref,';'.join(map(str,c.get('doubts') or [])),'1' if ref in grp.get(c['char'],()) else '0'])+'\n'); st[v]+=1
print(dict(st)); print(op.most_common(6))
