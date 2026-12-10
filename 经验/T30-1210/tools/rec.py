import sys,json,os
# usage: rec.py vol read(1|2) sheet "idx=ch idx=ch ..."
v,rd,sh,s=sys.argv[1:5]
idx=json.load(open(f'/tmp/sheets{v}/idx.json'))[sh] if rd=='1' else json.load(open(f'/tmp/sheets{v}_2/idx.json'))[sh]
fn=f'/home/user/work/read{rd}_{v}.json'
d=json.load(open(fn)) if os.path.exists(fn) else {}
n=0
for t in s.split():
    i,c=t.split('='); i=int(i); k,m,r,o=idx[i]
    if c not in o: print('BAD',sh,i,c,o); continue
    d[k]=c; n+=1
json.dump(d,open(fn,'w'),ensure_ascii=False); print(sh,n)
