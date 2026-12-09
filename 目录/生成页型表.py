#!/usr/bin/env python3
"""由 册卷表.json ＋ 001 册人工页型表 生成 目录/页型表.json。
用法：python3 目录/生成页型表.py
规则见 目录/卷首与目录叶方案.md。001 册为目测定稿（见 页型段-001-002.md，再经 12-07 接触图复核）；
其余册只落「书衣／種目錄叶／正文／封底」骨架，目錄叶范围取自册卷表 zhong[].mulu（多为墨量推定，confidence 照抄），
空叶、卷首件、跋等待逐页普查补。
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
tab = json.load(open(HERE / "册卷表.json", encoding="utf-8"))
zh = {z["code"]: z for z in tab["zhong"]}

# kind 取值见方案：cover 书衣封底扉页 / blank 全空叶 / text 卷首文字件（敘、凡例，按正文版式）
# zhiming 職名 / toc 總目附目目錄（后两者 cv 都走 roster 分支）/ paibei 牌记 / body 正文 / afterword 跋
V1 = [  # 001 册，页号＝cv 页号（半叶，1 起）
    (1, 1, "cover", "书衣（題簽「第壹類共三冊／上古三代文 卷一至五」）"),
    (2, 2, "cover", "篆書扉页（total 书名）"),
    (3, 3, "paibei", "牌记「光緒戊子季春黃岡王氏栞記」"),
    (4, 6, "text", "敘（義甯陳寶箴）"),
    (7, 7, "blank", ""),
    (8, 9, "text", "敘（黃岡王毓藻，光緒十九年）"),
    (10, 12, "zhiming", "刊全上古三代秦漢三國六朝文提調收掌校各銜名"),
    (13, 13, "blank", ""),
    (14, 15, "text", "全上古三代秦漢三國六朝文敘（嚴可均）"),
    (16, 21, "text", "凡例"),
    (22, 23, "toc", "總目"),
    (24, 32, "toc", "附目（附見／集目錄、各朝紀目錄、附張溥百三家集目錄；p27 空叶）"),
    (33, 33, "blank", ""),
    (34, 41, "toc", "全上古三代文目錄"),
    (42, 43, "blank", ""),
    (44, 175, "body", "卷一至卷五（p175「卷五終」）"),
    (176, 176, "cover", "封底"),
]
H1 = [  # 001 册标题符骨架：(层级, 标签, 页, 说明)
    (1, "牌記", 3, ""),
    (1, "敘（陳寶箴）", 4, ""),
    (1, "敘（王毓藻）", 8, ""),
    (1, "職名", 10, "標題行「刊全上古三代秦漢三國六朝文提調收掌校各銜名」"),
    (1, "敘（嚴可均）", 14, ""),
    (1, "凡例", 16, ""),
    (1, "總目", 22, ""),
    (1, "附目", 24, "子件（附見、各朝紀目錄、百三家集目錄）待逐页核后补 L2"),
    (1, "全上古三代文目錄", 34, "種不立标题（種＝text_layout.collections）；目錄叶自成 L1，锚在页首字"),
    (1, "卷一", 44, "全上古三代文卷一／烏程嚴可均校輯"),
    (1, "卷二", None, "卷首页待钉位"),
    (1, "卷三", None, "卷首页待钉位（p100 疑为卷三卷首，见开书经验）"),
    (1, "卷四", None, "卷首页待钉位"),
    (1, "卷五", None, "卷首页待钉位"),
]


def seg(a, b, kind, label=""):
    return {"pages": [a, b], "kind": kind, "label": label}


vols = []
for v in tab["vol"]:
    n, pages = v["vol"], v["pages"]
    if n == 1:
        segs = [seg(*x) for x in V1]
        vols.append({"vol": n, "pages": pages, "status": "目测定稿（待钉位再核）",
                     "segments": segs, "headings": [
                         {"level": l, "label": t, "page": p, "note": s} for l, t, p, s in H1]})
        continue
    segs = [seg(1, 1, "cover", "书衣")]
    cur = 2
    heads = []
    for s in v["segments"]:
        z = zh[s["zhong"]]
        m = z.get("mulu")
        # 本册内種的第一卷＝种首卷才会有種目錄叶
        if s["juan_from"] == 1 and m and str(m["vol_cadal"]) == v["cadal"][-3:]:
            a, b = m["page_from"], m["page_to"]
            if a > cur:
                segs.append(seg(cur, a - 1, "body", f"上一种卷末（{'/'.join(x['zhong'] for x in v['segments'][:1])}）"))
            segs.append(seg(a, b, "toc", f"{z['title']}目錄（{m['confidence'][:12]}…）"))
            heads.append({"level": 1, "label": z["title"] + "目錄", "page": a, "note": "目錄叶自成 L1，種不立标题"})
            cur = b + 1
        elif s["juan_from"] == 1 and s["zhong"] == "xtw":
            pass  # 無目錄的種不立标题
    if n == 100:  # 册 570：p190 为先唐文之后另一叶跋／附记长文（册卷表 last_leaf）
        segs.append(seg(cur, pages - 2, "body", "正文（含先唐文约 p175–p189）"))
        segs.append(seg(pages - 1, pages - 1, "afterword", "先唐文之后的跋／附记（待核内容）"))
    else:
        segs.append(seg(cur, pages - 1, "body", "正文（空叶、種界、卷首页、跋待普查）"))
    segs.append(seg(pages, pages, "cover", "封底"))
    vols.append({"vol": n, "pages": pages, "status": "骨架（自册卷表机器生成，未逐页核）",
                 "segments": segs, "headings": heads})

# ---- 003–012 册：人工核定（看图），见 页型人工核定.json ----
CN = "零一二三四五六七八九"
def cn(n):
    if n < 10: return CN[n]
    if n < 20: return "十" + (CN[n - 10] if n > 10 else "")
    if n < 100: return CN[n // 10] + "十" + (CN[n % 10] if n % 10 else "")
    return CN[n // 100] + "百" + ("" if n % 100 == 0 else (CN[0] + CN[n % 100] if n % 100 < 10 else cn(n % 100) if n % 100 >= 20 else "一" + cn(n % 100)))
rev = json.load(open(HERE / "页型人工核定.json", encoding="utf-8"))["vols"]
sht = json.load(open(HERE / "卷首叶表.json", encoding="utf-8"))["vols"]
ZT = {z["code"]: z["title"] for z in tab["zhong"]}
def manual_vol(n, pages):
    m = rev[str(n)]; kind = {}
    for p in m["cover"]: kind[p] = "cover"
    for p in m["blank"]: kind[p] = "blank"
    for a, b in m["toc"]:
        for p in range(a, b + 1): kind[p] = "toc"
    for a, b in m.get("afterword", []):
        for p in range(a, b + 1): kind[p] = "afterword"
    juan = sht[str(n)]["juan"]
    def body_label(a, b):
        hit = [j for j in juan if j["page_from"] <= b and j["page_to"] >= a]
        if not hit: return "正文"
        names = [f'{ZT[j["collection"]]}卷{cn(j["juan"])}' for j in hit]
        return "正文：" + (names[0] if len(names) == 1 else names[0] + "至" + names[-1])
    segs, cur = [], None
    for p in range(1, pages + 1):
        k = kind.get(p, "body")
        if cur and cur[2] == k: cur[1] = p
        else:
            if cur: segs.append(cur)
            cur = [p, p, k]
    segs.append(cur)
    out = []
    for a, b, k in segs:
        lab = body_label(a, b) if k == "body" else {"cover": "书衣／黑封底", "blank": "全空叶（版框空白）", "toc": "目錄叶", "afterword": "跋"}[k]
        if k == "toc":
            z = [j["collection"] for j in juan][0] if n != 3 else "qin"
            lab = f"{ZT[z]}目錄"
        if str(a) in m["notes"] and k not in ("body",) and (a == b or k == "afterword"): lab = m["notes"][str(a)]
        out.append(seg(a, b, k, lab))
    heads = []
    for a, b in m["toc"]:
        z = "qin" if n == 3 else juan[0]["collection"]
        heads.append({"level": 1, "label": ZT[z] + "目錄", "page": a, "note": "目錄叶自成 L1，種不立标题"})
    for j in juan:
        heads.append({"level": 1, "label": f'卷{cn(j["juan"])}', "page": j["page_from"], "note": f'{ZT[j["collection"]]}卷{cn(j["juan"])}卷首叶（看图核对）'})
    heads.sort(key=lambda h: h["page"])
    notes = {int(k): v for k, v in m["notes"].items()}
    return {"vol": n, "pages": pages, "status": "看图定稿（接触图＋疑难页大图；待钉位再核）", "segments": out, "headings": heads, "page_notes": {str(k): notes[k] for k in sorted(notes)}}
vols = [manual_vol(v["vol"], v["pages"]) if str(v["vol"]) in rev else v for v in vols]

out = {
    "note": "页型表：每册按页段声明页型与标题符骨架。001 册为落样（目测）；003–012 册看图核定（目录/页型人工核定.json）；其余册仅骨架。kind 含义见 目录/卷首与目录叶方案.md。cv 声明：zhiming、toc、paibei 都写 roster，blank/cover 写 cover，text 按正文切、无参校 no_ref（GM1 12-07 答复）。",
    "book_id": tab["book_id"],
    "layout_rule": "roster 类叶（职名、總目、各種目錄首叶）列位＝版心＋12 正文列＋界行外的最右标题列＝14；按页写 expected_cols_pages（border_detect／column_geometry／border_detect_gate 三处同值）。001 实测 p34/p22 用 14（标题列切 8／2 格，版心列自动不当正文）；p10 用 13 或 14 皆可标题列对（14 时版心被当 roster 多切，版心非正文可忽略）。无标题列的叶（敘、凡例、总目续叶、目錄续叶）用正文列数。標題列只出现在每個件的首叶。",
    "heading_levels": ["卷", "作者", "篇"],
    "metrics": {"nonbody_kinds": ["cover", "blank", "paibei", "zhiming", "toc"], "body_kinds": ["text", "body", "afterword"], "note": "沿用史记 round-check --body：非正文＝cv 的 roster/table/cover；afterword 等落进 body 的另算"},
    "vols": vols,
}
(HERE / "页型表.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("ok", len(vols), "册")
