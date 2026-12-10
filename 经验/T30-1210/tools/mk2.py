import json,sys,subprocess
v=sys.argv[1]; d=json.load(open(f'/home/user/work/read1_{v}.json'))
rows=[l for l in open(f'/tmp/rowsg{v}.tsv').read().split('\n') if l and l.split('\t')[0] in d]
open(f'/tmp/rows2_{v}.tsv','w').write('\n'.join(rows)); print(v,len(rows))
