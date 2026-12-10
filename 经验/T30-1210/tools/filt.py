import json,sys,glob
rng={'006':(2,164),'007':(2,174),'008':(2,169),'009':(2,164)}
risk=set('王士土三二一匡不丕少小帝五母毋於闕字')
done=set()
for f in glob.glob('/home/user/book/经验/T30-1210/放行*.json'):
    try:
        for r in json.load(open(f)): done.add(r[0])
    except Exception as e: pass
for v in sys.argv[1:]:
    lo,hi=rng[v]; out=[];n=0
    for l in open(f'/tmp/rep{v}.tsv').read().split('\n')[1:]:
        if not l: continue
        r=l.split('\t'); k=r[0]; n+=1
        if k[-1].isalpha(): continue
        pg=int(k.split(':')[1])
        if not lo<=pg<=hi or r[4]=='1' or k in done: continue
        if r[1] in risk or r[2] in risk or len(r[1])!=1 or len(r[2])!=1: continue
        out.append(l)
    open(f'/tmp/rows{v}.tsv','w').write('\n'.join(out)); open(f'/tmp/keys{v}.txt','w').write('\n'.join(x.split('\t')[0] for x in out)); print(v,n,len(out))
