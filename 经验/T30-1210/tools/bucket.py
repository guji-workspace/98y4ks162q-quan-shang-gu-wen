import json,glob,collections,re,sys
root=sys.argv[1]; out=open(sys.argv[2],'w')
out.write('id\tchar\tcov\tref\tdoubts\tgm_top\tgm_s\tgm2\tgm2s\n')
st=collections.Counter(); tot=collections.Counter()
for vd in sorted(glob.glob(root+'/[0-9]*')):
    v=vd.rsplit('/',1)[1]
    ar={}
    for f in glob.glob(vd+'/align_ref/p*.json'):
        for c in json.load(open(f))['align_ref']['chars']: ar[c['id']]=c
    gm={}
    for f in glob.glob(vd+'/glyph_match/p*.json'):
        for col in json.load(open(f))['glyph_match']['columns']:
            for c in col['chars']: gm[c['id']]=c
    for f in glob.glob(vd+'/char_decide/p*.json'):
        pg=int(f[-9:-5])
        for col in json.load(open(f))['char_decide']['columns']:
            for c in col['chars']:
                if c.get('sub'): continue
                tot[v]+=1
                if c.get('admit'): continue
                d=[str(x) for x in (c.get('doubts') or [])]
                ok=all(x.startswith('上下文 margin 不足') or x.startswith('库 unsure') for x in d) and d
                if not ok: continue
                g=gm.get(c['id'],{}); cs=(g.get('candidates') or [])+[['',0],['',0]]
                cov=c['evidence'].get('cov') or g.get('cov') or 0
                if cs[0][1]<0.95: continue
                a=ar.get(c['id'],{})
                out.write('\t'.join(map(str,[c['id'],c.get('char'),cs[0][1],a.get('align_char') or '|'.join([a.get('align_op') or '']),';'.join(d),cs[0][0],cs[0][1],cs[1][0],cs[1][1]]))+'\n'); st[v]+=1
print({v:(st[v],tot[v],round(100*st[v]/tot[v],1)) for v in tot})
