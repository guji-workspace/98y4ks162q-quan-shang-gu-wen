import sys, collections, json
from pathlib import Path
from guji_manager.review_pages import char_review as cr
from guji_manager.review_pages.build import build
ws, book, out, topn, per = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
SIM=set("日曰己已巳末未木王玉主冡冢子于約田還環入八人卞十面而宫官東束大太犬春泰丈文衞椒土士志忘乎平行衍地池西酉生民保")
gm, ar, sa = cr.load(Path(ws)/"products"/book)
g=collections.defaultdict(list)
for i,r in gm.items():
    top=(r.get("candidates") or [[None]])[0][0]
    if top and ar.get(i)==top and top not in SIM and 0.90<=float(r.get("cov") or 0)<=0.975: g[top].append(i)
chars=sorted(g,key=lambda c:-len(g[c]))[:topn]
patches=Path(ws)/"cache"/book/"char_patch"; items=[]
for ch in chars:
    best=sorted(g[ch],key=lambda i:-float(gm[i]["cov"]))[:per]
    for i in sorted(best,key=cr._key):
        p=patches/cr.patch_name(i)
        if p.exists(): items.append({"id":i,"pre":ch,"cov":round(float(gm[i]["cov"]),3),"img":cr.thumb(p),"n":len(g[ch])})
st=build("char_grid",items,book,out,per_page=40)
print(len(items),"格",len(chars),"字",st["pages"],"页",chars[:40])
