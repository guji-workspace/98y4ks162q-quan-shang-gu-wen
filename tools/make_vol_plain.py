#!/usr/bin/env python3
"""把册级参校语料（make_vol_ref.py 输出）转成纯文本参校本：去 #卷/#作者/#篇 标记符（保留题名文字），
〔注：…〕去括号保留内容，一段一行。用于不分列整理本的 8-gram 对位（references 不写 line_is_column）。
用法：make_vol_plain.py <册级语料目录> [册序...]"""
import re, sys
from pathlib import Path
d = Path(sys.argv[1])
for v in (sys.argv[2:] or [f.stem for f in d.glob("[0-9][0-9][0-9].txt")]):
    t = (d / f"{int(v):03d}.txt").read_text(encoding="utf-8")
    t = re.sub(r"^#(卷|作者|篇) ", "", t, flags=re.M)
    t = re.sub(r"〔注：(.*?)〕", r"\1", t, flags=re.S)
    t = re.sub(r"【(.)】", r"\1", t)        # 转繁草稿的存疑字标记，纯文本参校不要括号
    t = "\n".join(l.strip() for l in t.splitlines() if l.strip())
    (d / f"{int(v):03d}.plain.txt").write_text(t + "\n", encoding="utf-8")
    print(v, len(t))
