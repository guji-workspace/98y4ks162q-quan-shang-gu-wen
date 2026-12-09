import json,re,sys,yaml
h=json.load(open('/tmp/hints_all2.json'))
D='/root/.guji-data/main/98y4ks162q/books'
dry=len(sys.argv)>1 and sys.argv[1]=='dry'
for v,hv in sorted(h.items()):
    if not hv: continue
    f=f'{D}/{v}.yaml'; s=open(f,encoding='utf-8').read()
    ex={}
    if 'hline_hints' in s:
        ex={int(k):x['top'] for k,x in yaml.safe_load(s)['params']['border_detect']['hline_hints'].items()}
        s=re.sub(r'hline_hints: \{(?:[^{}]|\{[^{}]*\})*\}, ?','',s,count=1)
        hv={**{int(p):y for p,y in hv.items()},**ex}
    body=', '.join(f'{p}: {{top: {y}}}' for p,y in sorted((int(p),y) for p,y in hv.items()))
    n=re.subn(r'^(  border_detect: \{.*?bottom_weak_ratio: 0\.3)\}',lambda m:m.group(1)+', hline_hints: {'+body+'}}',s,count=1,flags=re.M)
    assert n[1]==1,v
    y=yaml.safe_load(n[0]); hh=y['params']['border_detect']['hline_hints']; assert len(hh)==len(hv) and all(hh[k]['top']==x for k,x in ex.items())
    print(v,len(hh),'ok')
    if not dry: open(f,'w',encoding='utf-8').write(n[0])
