import re,json
D={'零':0,'一':1,'二':2,'三':3,'四':4,'五':5,'六':6,'七':7,'八':8,'九':9}
def cn(s):
    s=s.strip()
    if s.isdigit(): return int(s)
    n=0;cur=0
    # 百/十
    if '百' in s:
        a,b=s.split('百',1); h=D[a] if a else 1; n=h*100; s=b
    if '十' in s:
        a,b=s.split('十',1); t=D[a] if a else 1; n+=t*10; s=b
    if s: n+=D[s]
    return n
rows=[]
for line in open('/home/user/ai-team/全书整理/全上古三代秦汉三国六朝文/CADAL08册卷对照.md',encoding='utf8'):
    m=re.match(r'\| (CADAL08\d+) \| (.*) \|',line)
    if m: rows.append((m.group(1),m.group(2)))
SP=['全上古三代文','全秦文','全漢文','全後漢文','全三國文','全晉文','全宋文','全齊文','全梁文','全陳文','全後魏文','全北齊文','全後周文','全隋文']
out=[];
for i,(cid,lab) in enumerate(rows,1):
    lab2=lab.replace('全上古三代秦漢三國六朝文 ','|')
    parts=re.findall(r'(全(?:上古三代|秦|漢|後漢|三國|晉|宋|齊|梁|陳|後魏|北齊|後周|隋)文)：卷([〇零一二三四五六七八九十百]+)(?:至卷?([〇零一二三四五六七八九十百]+))?',lab2)
    segs=[dict(zhong=z,juan_from=cn(a),juan_to=cn(b) if b else cn(a)) for z,a,b in parts]
    out.append(dict(ce=i,cadal=cid,label=lab,segs=segs))
json.dump(out,open('vol.json','w'),ensure_ascii=False,indent=1)
N={'全上古三代文':16,'全秦文':1,'全漢文':63,'全後漢文':106,'全三國文':75,'全晉文':167,'全宋文':64,'全齊文':26,'全梁文':74,'全陳文':18,'全後魏文':60,'全北齊文':10,'全後周文':24,'全隋文':36}
cov={z:[0]*(n+1) for z,n in N.items()}
for r in out:
    for s in r['segs']:
        for j in range(s['juan_from'],s['juan_to']+1): cov[s['zhong']][j]+=1
for z,c in cov.items():
    miss=[j for j in range(1,len(c)) if c[j]!=1]
    print(z,N[z],'bad',miss)
print(len(out),sum(len(r['segs']) for r in out), [r['ce'] for r in out if not r['segs']])
print([r for r in out if len(r['segs'])>1])
