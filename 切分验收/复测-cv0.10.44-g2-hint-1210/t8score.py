import json,glob,os,sys
sys.path.insert(0,'/home/user/open-guji/guji-agent/plugins/guji/templates/blind-cut')
import geom
Bk='/home/user/98y4ks162q-quan-shang-gu-wen/切分验收/抽样盲标-cv0.10.42-1209'
NEWD=sys.argv[1] if len(sys.argv)>1 else '/tmp/t8h'
NEWP=sys.argv[2] if len(sys.argv)>2 else '/home/user/pk44h'
def oldpack(v):
    for c in (f'/home/user/pk42/{v}/{v}',f'/home/user/pk42/{v}'):
        if os.path.exists(c+'/row_segment'): return c
tot={'agree':0,'ok_old':0,'bad_old_same':0,'need':[], 'skip':0}
for v in '001 002 003 004 005 007 010 011'.split():
    new=json.load(open(f'{NEWD}/result{v}.json'))['rows']
    vf=f'{Bk}/{v}/verdict.json'; ver=json.load(open(vf)) if os.path.exists(vf) else {}
    op=oldpack(v)
    for r in new:
        k=r['key']; p,c=map(int,k.split(':'))
        if r['verdict']=='skip': tot['skip']+=1; continue
        if r['verdict']=='agree': tot['agree']+=1; continue
        ov=ver.get(k)
        og=geom.load('pack:'+op,v,p).get(c) if op else None
        ng=geom.load(f'pack:{NEWP}/{v}',v,p).get(c)
        same=bool(og and ng and len(og['bounds'])==len(ng['bounds']) and max(abs(a-b) for a,b in zip(og['bounds'],ng['bounds']))<=4)
        if ov and same:
            if ov['verdict']=='product_ok': tot['ok_old']+=1
            else: tot['bad_old_same']+=1
        else: tot['need'].append((v,k,r['verdict'],ov['verdict'] if ov else None,same))
print({k:(v if k!='need' else len(v)) for k,v in tot.items()})
for x in tot['need']: print(x)
