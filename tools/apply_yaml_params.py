import re,sys,glob,yaml,os
D='/root/.guji-data/main/98y4ks162q/books'
dry=len(sys.argv)>1 and sys.argv[1]=='dry'
n=0
for f in sorted(glob.glob(D+'/*.yaml')):
    s=open(f).read();o=s
    if 'frame_edge_near' not in s:
        s,k=re.subn(r'^(  row_segment: \{)([^}]*)\}',lambda m:m.group(1)+m.group(2).rstrip()+', frame_edge_near: 0.35}',s,flags=re.M)
        assert k==1,(f,k)
    if 'anchor_neighbor' not in s:
        s,k=re.subn(r'^(  row_segment: \{[^}]*\}[^\n]*\n)',lambda m:m.group(1)+'  align_ref: {anchor_neighbor: 4}   # CV4 12-09 未锚定页退路（cv≥0.10.44）\n',s,count=1,flags=re.M)
        assert k==1,(f,'ar')
    if 'bottom_weak_ratio' not in s:
        s,k=re.subn(r'^(  border_detect: \{.*?grid_text_fit: true)\}',lambda m:m.group(1)+', bottom_weak_ratio: 0.3}',s,count=1,flags=re.M)
        assert k==1,(f,'bd')
    d=yaml.safe_load(s);p=d['params']
    assert p['border_detect']['bottom_weak_ratio']==0.3
    assert p['row_segment']['frame_edge_near']==0.35 and p['align_ref']['anchor_neighbor']==4 and p['row_segment']['mem_gb']==4
    if s!=o:
        n+=1
        if not dry: open(f,'w').write(s)
print('changed',n,'dry' if dry else 'written')
