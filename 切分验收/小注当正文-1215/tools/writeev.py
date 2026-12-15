import sys,json
from open_guji_cv.feedback.events import EventLog,make_event,EventTarget,provenance
BATCH=sys.argv[1]; items=json.load(open(sys.argv[2]))   # [[vol,page,col,start,n],...]
log=EventLog();base=log.latest_seq(BATCH) if hasattr(log,'latest_seq') else 0
evs=[];seq=base+1
for v,p,c,s,n in items:
    for slot in range(s,s+n):
        key=f'{v}:{p}:{c}:{slot}'
        pl={"v":"seg_defect","quality":"truncated","reason":"jiazhu_as_main","defect":"jiazhu","note":"SGW 12-15 规则生成：双行小注被当大字格（中缝无墨＋两半有墨，逐段看图确认）",**provenance("ai","claude-sgw","script")}
        evs.append(make_event(BATCH,seq,"confirm",EventTarget(step="char_decide",unit="cell",key=key),pl,actor="user"));seq+=1
print(len(evs),log.append(evs))
