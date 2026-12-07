#!/usr/bin/env python3
"""v2：把维基文库种/卷文件按 目录/册卷表.json 拼成册级参校语料（wikitext 清洗，非逐列）。
和 make_vol_ref.py（v1，001/002 用）的差别：模板按大括号配对展开（v1 的 {{*|…}} 非贪婪，嵌套 {{YL}} 会截断）；
{{:篇名}} 嵌入从 _transcluded/ 展开；{{?|IDS}}／{{PUA|…}} 记成 □；{{box|a|校注}} 取 a；碑标点模板（{{碑標点}}）丢弃；{{!|a|b}} 取 b；{{sub|x}}／{{YL|x}} 取内容；
{{參|a|b}} 取 a；footer／PD-old／作品分类等丢弃；<ref> 记成夹注；其余标签去掉留内容。
输出（每册一个 NNN.txt，一行一段）：
  #卷 <种名卷N>      卷题行（卷首页钉位的锚点；每卷一行，种首卷前不另挂种名）
  #作者 …／#篇 …    标题行（种内标题层级映射：上古／秦／後漢 2→作者 3,4,5→篇；漢 1→作者 2,3,4→篇）
  〔注：…〕          夹注（双行小注）
用法：make_vol_ref2.py <wikisource目录> <册卷表.json> <输出目录> <册序...>
"""
import json, re, sys
from collections import Counter
from pathlib import Path

CN = "零一二三四五六七八九"
def cn(n):
    if n < 10: return CN[n]
    if n < 20: return "十" + (CN[n % 10] if n % 10 else "")
    if n < 100: return CN[n // 10] + "十" + (CN[n % 10] if n % 10 else "")
    h, r = divmod(n, 100)
    s = CN[h] + "百"
    if r == 0: return s
    if r < 10: return s + CN[r]      # 维基文库文件名：卷一百一（不带零）
    return s + cn(r) if r >= 20 else s + "十" + (CN[r % 10] if r % 10 else "")

import os
TRAD_DIR = Path(os.environ.get("TRAD_DIR", "/mnt/project-files/sgw/draft_trad"))   # 晉梁齊後魏简体卷的转繁草稿（存疑字用【】标出）
TRAD_ZHONG = {"全晉文", "全梁文", "全齊文", "全後魏文"}
DROP = {"footer", "PD-old", "PD", "碑標點", "碑标点", "textquality", "Header", "西漢作品", "秦朝作品", "東漢作品", "全上古三代秦漢三國六朝文"}
unknown = Counter()
TRANS_DIR = None
CUR_ZHONG = ""

def split_args(body):
    """顶层按 | 切，括号内不切"""
    parts, depth, cur, i = [], 0, [], 0
    while i < len(body):
        two = body[i:i + 2]
        if two in ("{{", "[["): depth += 1; cur.append(two); i += 2; continue
        if two in ("}}", "]]"): depth -= 1; cur.append(two); i += 2; continue
        if body[i] == "|" and depth == 0: parts.append("".join(cur)); cur = []
        else: cur.append(body[i])
        i += 1
    parts.append("".join(cur))
    return parts

def expand(t, depth=0):
    out, i = [], 0
    while i < len(t):
        if t.startswith("{{", i):
            d, j = 1, i + 2
            while j < len(t) and d:
                if t.startswith("{{", j): d += 1; j += 2
                elif t.startswith("}}", j): d -= 1; j += 2
                else: j += 1
            if d:                      # 未配对：丢掉这对左括号
                i += 2; continue
            body = t[i + 2:j - 2]
            out.append(template(body, depth)); i = j
        else:
            out.append(t[i]); i += 1
    return "".join(out)

def template(body, depth):
    if body.startswith(":"):                                  # 嵌入单篇
        name = split_args(body[1:])[0].strip()
        f = TRANS_DIR / f"{CUR_ZHONG}__{name}.txt"
        if not f.exists():
            unknown["transclude-missing:" + name] += 1
            return ""
        if depth > 3: return ""
        return "\n" + clean_text(f.read_text(encoding="utf-8"), depth + 1) + "\n"
    a = split_args(body)
    name = a[0].strip()
    args = [expand(x, depth) for x in a[1:]]
    if name == "*": return "〔注：" + "|".join(args) + "〕"
    if name in ("YL", "sub", "box", "碑文"): return args[0] if args else ""
    if name in ("?", "PUA", "？"): return "□"
    if name in ("另", "校", "Y", "参", "quote"): return args[0] if args else ""
    if name == "font": return "".join(x for x in args if "=" not in x or "【" in x or "，" in x)
    if name == "~": return "〔注：" + "|".join(args) + "〕"
    if name.startswith("#lst:") or name.endswith("作品") or name in ("gap", "header", "Album header", "Album Novel-f", "Textquality", "傳統漢字", "Unihan", "正體化", "reflist", "Collection header"): return ""
    if name == "!": return args[-1] if args else ""
    if name == "參": return args[0] if args else ""
    if name in DROP: return ""
    unknown[name] += 1
    return ""

def clean_text(t, depth=0):
    t = re.sub(r"<noinclude>.*?</noinclude>", "", t, flags=re.S)
    t = re.sub(r"\{\{Header\|.*?\}\}\s*", "", t, count=1, flags=re.S) if depth == 0 else t
    t = re.sub(r"<section [^>]*/>", "", t)
    t = re.sub(r"<ref[^>]*>(.*?)</ref>", r"{{*|\1}}", t, flags=re.S)
    t = re.sub(r"</?(onlyinclude|includeonly|u|small|sub|sup|poem|big|span|div|br)[^>]*>", "", t)
    t = expand(t, depth)
    t = t.replace("-{", "").replace("}-", "")
    t = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", t)
    t = re.sub(r"^:+", "", t, flags=re.M)
    t = t.replace("__NOEDITSECTION__", "")
    t = re.sub(r"^[\u3000 ]+", "", t, flags=re.M)
    return t

def heading_map(zhong):
    return ({1: "作者", 2: "篇", 3: "篇", 4: "篇", 5: "篇"} if zhong == "全漢文"
            else {2: "作者", 3: "篇", 4: "篇", 5: "篇"})

def render(t, zhong):
    hm = heading_map(zhong)
    lines = []
    for l in t.splitlines():
        m = re.match(r"^(=+)\s*(.*?)\s*\1\s*$", l)
        if m and len(m.group(1)) in hm:
            lines.append(f"#{hm[len(m.group(1))]} {m.group(2)}")
        else:
            lines.append(l.rstrip())
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()

def main():
    global TRANS_DIR, CUR_ZHONG
    raw, tab, out = Path(sys.argv[1]), json.load(open(sys.argv[2], encoding="utf-8")), Path(sys.argv[3])
    want = {int(x) for x in sys.argv[4:]}
    TRANS_DIR = raw / "_transcluded"
    zh = {z["code"]: z["title"] for z in tab["zhong"]}
    out.mkdir(parents=True, exist_ok=True)
    for v in tab["vol"]:
        if want and v["vol"] not in want: continue
        parts, miss = [], []
        for s in v["segments"]:
            for j in range(s["juan_from"], s["juan_to"] + 1):
                title = zh[s["zhong"]]; CUR_ZHONG = title
                f = raw / title / f"卷{cn(j)}.txt"
                if not f.exists(): f = raw / title / f"卷{j}.txt"        # 全三國文用阿拉伯数字
                if not f.exists(): f = raw / title / "全卷.txt"
                if title in TRAD_ZHONG and (TRAD_DIR / title / f"卷{cn(j)}.txt").exists():
                    f = TRAD_DIR / title / f"卷{cn(j)}.txt"
                if not f.exists(): miss.append((title, j)); continue
                body = render(clean_text(f.read_text(encoding="utf-8")), title)
                body = re.sub(rf"^卷{cn(j)}\s*$", "", body, count=1, flags=re.M).strip()   # 转繁草稿正文前有一行裸卷号
                parts.append(f"#卷 {title}卷{cn(j)}\n" + body)
        (out / f"{v['vol']:03d}.txt").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
        print(v["vol"], len(parts), "卷", "缺" if miss else "", miss)
    if unknown: print("未处理模板／嵌入：", dict(unknown))
main()
