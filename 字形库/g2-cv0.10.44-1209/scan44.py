import json,glob,os,collections,sqlite3,sys
con=sqlite3.connect('file:/home/user/98y4ks162q-quan-shang-gu-wen/output/glyph.db?mode=ro',uri=True)
own=collections.Counter(dict(con.execute("select label,count(*) from instances where label_status in ('human','auto') group by 1")))
SIM=set("日曰己已巳末未木王玉主冡冢子于約田還環入八人卞十面而宫官東束大太犬春泰丈文衞椒土士志忘侯矦毁毀爭争并幷間閒")
def walk(o,acc):
    if isinstance(o,dict):
        if 'id' in o and 'align_char' in o: acc.setdefault(o['id'],{}).update({'align_char':o['align_char'],'align_op':o.get('align_op')})
        for v in o.values(): walk(v,acc)
    elif isinstance(o,list):
        for v in o: walk(v,acc)
st=collections.Counter(); cands=[]
for v in ['001','002','003','004','005','006','007','008','009','010','011','012']:
    base=glob.glob(f'pk44/{v}/**/glyph_match',recursive=True)[0][:-len('glyph_match')]
    for f in sorted(glob.glob(base+'glyph_match/p*.json')):
        pg=os.path.basename(f); p=int(pg[1:5])
        if p<44: continue
        gm=json.load(open(f))['glyph_match']
        cd_={c['id']:c for c in json.load(open(base+'char_decide/'+pg))['char_decide']['columns'] and [c for col in json.load(open(base+'char_decide/'+pg))['char_decide']['columns'] for c in col['chars']]}
        A={}; walk(json.load(open(base+'align_ref/'+pg)),A)
        for col in gm['columns']:
            for c in col['chars']:
                st['cells']+=1
                al=A.get(c['id'],{}); ref=al.get('align_char'); ali=ref if al.get('align_op')=='equal' else None
                cd=c.get('candidates') or []
                if not(ref and ali==ref and cd and cd[0][0]==ref): continue
                st['ref=align=top']+=1
                if ref in SIM: st['sim']+=1; continue
                if own[ref]>=8: st['own>=8']+=1; continue
                if cd[0][1]<0.90: st['cov<.90']+=1; continue
                cands.append((v,c['id'],ref,cd[0][1],own[ref],cd_.get(c['id'],{}).get('admit')))
print(st); print(len(cands),'cand;', len({x[2] for x in cands}),'chars')
print('admitted among cands',sum(1 for x in cands if x[5]))
import pickle; pickle.dump(cands,open('/tmp/cands44.pkl','wb'))
c2=collections.Counter(x[2] for x in cands); print(c2.most_common(10))
print('chars with ≥3 cands',sum(1 for k,n in c2.items() if n>=3))

# ---- selection ----
import random,statistics
bad=set(json.load(open('/tmp/bad_cols.json')).keys())
flagok={}
def cellinfo(v,base,pg):
    d=json.load(open(base+'cell_shrink/'+pg))['char_index']
    return {c['id']:c for col in d['columns'] for c in col['chars']}
byc=collections.defaultdict(list)
cs=set((x[0],x[1]) for x in cands)
# group cands by vol/page for cell_shrink lookups
bp=collections.defaultdict(list)
for x in cands: bp[(x[0],int(x[1].split(':')[1]))].append(x)
for (v,p),L in bp.items():
    base=glob.glob(f'pk44/{v}/**/glyph_match',recursive=True)[0][:-len('glyph_match')]
    ci=cellinfo(v,base,'p%04d.json'%p)
    for x in L:
        c=ci.get(x[1])
        if not c or c.get('flags') or c.get('sub') or c.get('cell_type')!='char': continue
        if not(0.12<=c.get('ink_ratio',0)<=0.65): continue
        if ':'.join(x[1].split(':')[:3]).replace(x[0]+':','',1) in bad: pass
        if '%s:%d:%s'%(v,p,x[1].split(':')[2]) in bad or ('%s:%d:%s'%(v.lstrip('0') or v,p,x[1].split(':')[2])) in bad: continue
        byc[x[2]].append((x[3],v,p,x[1]))
N=12; sel=[]
for ch,L in byc.items():
    L.sort(key=lambda t:(-t[0]))
    seenp=set(); vc=collections.Counter(); k=0
    # round-robin by volume
    L2=sorted(L,key=lambda t:(vc[t[1]],-t[0]))
    pool=L[:]
    while pool and k<N:
        pool.sort(key=lambda t:(vc[t[1]],-t[0]))
        t=pool.pop(0)
        if (t[1],t[2]) in seenp: continue
        seenp.add((t[1],t[2])); vc[t[1]]+=1; sel.append((ch,)+t); k+=1
print('selected',len(sel),'chars',len({s[0] for s in sel}),'vols',collections.Counter(s[2] for s in sel))
json.dump([dict(ch=s[0],cov=s[1],vol=s[2],page=s[3],id=s[4]) for s in sel],open('/tmp/g2_sel.json','w'),ensure_ascii=False)
json.dump({ch:[(t[1],t[2],t[3],t[0]) for t in L] for ch,L in byc.items()},open('/tmp/g2_pool.json','w'),ensure_ascii=False)
print('pool cells',sum(len(L) for L in byc.values()))
