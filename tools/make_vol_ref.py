#!/usr/bin/env python3
"""把维基文库种/卷文件按 目录/册卷表.json 拼成册级参校语料（原始 wikitext 轻清洗，非逐列）。
用法：make_vol_ref.py <raw目录> <册卷表.json> <输出目录> [册序...]
输出每行：卷题行 `#卷 <原题>`、作者行 `#作者 …`、篇题行 `#篇 …`、正文；{{*|…}} 夹注转 〔注：…〕。
"""
import json, re, sys
from pathlib import Path
CN = "零一二三四五六七八九"
def cn(n):
    if n < 10: return CN[n]
    if n < 20: return "十" + (CN[n % 10] if n % 10 else "")
    if n < 100: return CN[n // 10] + "十" + (CN[n % 10] if n % 10 else "")
    h, r = divmod(n, 100)
    s = CN[h] + "百"
    if r == 0: return s
    if r < 10: return s + "零" + CN[r]
    return s + cn(r) if r >= 20 else s + "十" + (CN[r % 10] if r % 10 else "")
def clean(t):
    t = re.sub(r"^\{\{Header\|.*?\}\}\s*", "", t, flags=re.S)
    t = re.sub(r"\{\{\*\|(.*?)\}\}", r"〔注：\1〕", t, flags=re.S)
    t = t.replace("-{", "").replace("}-", "")
    t = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", t)
    t = re.sub(r"^===+\s*(.*?)\s*===+\s*$", r"#篇 \1", t, flags=re.M)
    t = re.sub(r"^==\s*(.*?)\s*==\s*$", r"#作者 \1", t, flags=re.M)
    t = re.sub(r"^:", "", t, flags=re.M)
    return re.sub(r"\n{3,}", "\n\n", t).strip()
def main():
    raw, tab, out = Path(sys.argv[1]), json.load(open(sys.argv[2])), Path(sys.argv[3])
    want = {int(x) for x in sys.argv[4:]}
    zh = {z["code"]: z["title"] for z in tab["zhong"]}
    out.mkdir(parents=True, exist_ok=True)
    for v in tab["vol"]:
        if want and v["vol"] not in want: continue
        parts, miss = [], []
        for s in v["segments"]:
            for j in range(s["juan_from"], s["juan_to"] + 1):
                title = zh[s["zhong"]]
                f = raw / title / f"卷{cn(j)}.txt"
                if not f.exists(): f = raw / title / "全卷.txt"
                if not f.exists(): miss.append((title, j)); continue
                parts.append(f"#卷 {title}卷{cn(j)}\n" + clean(f.read_text(encoding="utf-8")))
        (out / f"{v['vol']:03d}.txt").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
        print(v["vol"], len(parts), "卷", "缺" if miss else "", miss)
main()
