# -*- coding: utf-8 -*-
"""1d 页钉位：把「不分列的册级参校本」按页、按列切成逐列整理本，并出 page_pins.jsonl（12-14）。

背景：维基文库只有整篇文本，没有列信息（经验/开书经验.md 12-07），标准的 `guji start` 页钉位
（页↔整理本半叶头）无从直接钉。本脚本用已跑出的识别串（char_decide 产物）当尺子：
  1. 参校本 R＝册级 plain 去非汉字；识别串 S＝各页各列识别字（小注先右行 a 后左行 b，与参校本读序一致）。
  2. 6-gram 唯一锚（R、S 各只出现一次）取最长单调链，锚间 difflib 精配，得 S 每字在 R 的位置。
  3. 页匹配率 ≥ 阈值才钉；目录、职名、空叶、封面等 R 里没有的叶匹配率低，不钉。
  4. 每列整理本＝R[该列首字位置 : 下一列首字位置)，同页相邻列无缝；页末列止于其末字。
产出（数据根 corpus/wikisource_vol/）：
  NNN.cols.txt   逐列整理本，`#@ NNN-pPPPP` 页头＋每列一行（格式同 guji 逐列整理本）
  page_pins.jsonl  每行 {"book":"NNN","page":P,"head":"NNN-pPPPP"}
  另在 --report 写页钉位报告（每页匹配率、未钉页、R 里没被任何页认领的缺口）。
用法：make_page_pins.py --prod <产物根> --corpus <corpus/wikisource_vol> --vols 001 002 … [--report out.tsv]
识别串只是尺子：位置准度受识别率限制，各页首末列须再用 `guji start page-edges`／看图抽查复核。"""
import argparse
import bisect
import difflib
import json
import re
from pathlib import Path

CJK = re.compile(r'[^㐀-鿿豈-﫿\U00020000-\U0003ffff]')
K = 6


def cl(s):
    return CJK.sub('', s)


def load_ref(corpus, vol):
    for name in (f'{vol}.nm.plain.txt', f'{vol}.plain.txt'):
        p = corpus / name
        if p.exists():
            return cl(re.sub(r'^#\S*[ \t]?', '', p.read_text(encoding='utf-8'), flags=re.M)), name
    raise SystemExit(f'{vol}: 没有参校本 plain')


def col_string(chars):
    """列识别串：小注（sub a/b）连续段内先 a 后 b，其余按序。"""
    out, i = [], 0
    while i < len(chars):
        if chars[i].get('sub') in ('a', 'b'):
            j = i
            while j < len(chars) and chars[j].get('sub') in ('a', 'b'):
                j += 1
            seg = chars[i:j]
            out += [c['char'] for c in seg if c['sub'] == 'a'] + [c['char'] for c in seg if c['sub'] == 'b']
            i = j
        else:
            out.append(chars[i]['char'])
            i += 1
    return cl(''.join(out))


def load_rec(prod, vol):
    """[(页, [列串…])]，页升序。"""
    d = Path(prod) / vol / 'char_decide'
    if not d.exists():
        d = Path(prod) / vol / 'seed_admit'
    pages = []
    for f in sorted(d.glob('p[0-9]*.json')):
        pg = int(f.stem[1:])
        data = json.load(open(f, encoding='utf-8'))
        data = data.get('char_decide') or data.get('seed_admit') or {}
        cols = []
        for c in data.get('columns', []):
            s = col_string(c.get('chars', []))
            if s:
                cols.append(s)
        pages.append((pg, cols))
    return pages


def lis_chain(pairs):
    """pairs＝[(s位, r位)] 按 s 升序，取 r 严格递增的最长链。"""
    tails, idx, prev = [], [], [-1] * len(pairs)
    for n, (_, r) in enumerate(pairs):
        k = bisect.bisect_left(tails, r)
        if k == len(tails):
            tails.append(r); idx.append(n)
        else:
            tails[k] = r; idx[k] = n
        prev[n] = idx[k - 1] if k else -1
    out, n = [], idx[-1] if idx else -1
    while n >= 0:
        out.append(pairs[n]); n = prev[n]
    return out[::-1]


def align(S, R):
    """S 每字在 R 的位置（匹配上的），None＝没配上。"""
    from collections import Counter
    cs = Counter(S[i:i + K] for i in range(len(S) - K + 1))
    cr = Counter(R[i:i + K] for i in range(len(R) - K + 1))
    posr = {}
    for i in range(len(R) - K + 1):
        g = R[i:i + K]
        if cr[g] == 1:
            posr[g] = i
    pairs = [(i, posr[S[i:i + K]]) for i in range(len(S) - K + 1)
             if cs[S[i:i + K]] == 1 and S[i:i + K] in posr]
    chain = lis_chain(pairs)
    m = [None] * len(S)
    bounds = [(0, 0)] + [(a, b) for a, b in chain] + [(len(S), len(R))]
    # 锚本身 K 字直接配；锚间 difflib
    for (a1, b1), (a2, b2) in zip(bounds, bounds[1:]):
        if (a1, b1) != (0, 0):
            for t in range(K):
                if a1 + t < len(S):
                    m[a1 + t] = b1 + t
        lo_s, lo_r = (a1 + K if (a1, b1) != (0, 0) else 0), (b1 + K if (a1, b1) != (0, 0) else 0)
        if a2 <= lo_s or b2 <= lo_r:
            continue
        s_seg, r_seg = S[lo_s:a2], R[lo_r:b2]
        if len(s_seg) * len(r_seg) > 4_000_000:   # 太大的缺口不精配
            continue
        sm = difflib.SequenceMatcher(None, s_seg, r_seg, autojunk=False)
        for blk in sm.get_matching_blocks():
            for t in range(blk.size):
                m[lo_s + blk.a + t] = lo_r + blk.b + t
    return m


def build(vol, corpus, prod, min_frac, min_chars, fill_min=100):
    R, ref_name = load_ref(corpus, vol)
    pages = load_rec(prod, vol)
    S, owner = '', []           # owner[i]＝(页序号, 列序号)
    for pi, (pg, cols) in enumerate(pages):
        for ci, c in enumerate(cols):
            S += c
            owner += [(pi, ci)] * len(c)
    m = align(S, R)
    # 页匹配率
    tot, hit = {}, {}
    for i, (pi, _) in enumerate(owner):
        tot[pi] = tot.get(pi, 0) + 1
        hit[pi] = hit.get(pi, 0) + (m[i] is not None)
    good = {pi for pi in tot if tot[pi] >= min_chars and hit[pi] / tot[pi] >= min_frac}
    # 好页内未配上的字：位置＝前一个已配字＋1（只在好页内顺延）
    pos = [None] * len(S)
    run = None
    for i, (pi, _) in enumerate(owner):
        if pi not in good:
            run = None
            continue
        if m[i] is not None:
            run = m[i]
        elif run is not None:
            run += 1
        pos[i] = run
    # 逐页逐列切
    result, claimed, spans = {}, [], {}
    off = 0
    for pi, (pg, cols) in enumerate(pages):
        starts = []
        for c in cols:
            ps = [p for p in pos[off:off + len(c)] if p is not None]
            starts.append((min(ps) if ps else None, (max(ps) + 1) if ps else None))
            off += len(c)
        if pi not in good:
            continue
        # 补空列、保单调
        cur, lines = None, []
        for k, (s, e) in enumerate(starts):
            if s is None:
                s = cur if cur is not None else 0
                e = s
            if cur is not None and s < cur:
                s = cur
            e = max(e, s)
            lines.append([s, e])
            cur = e
        # 相邻列小缺口并入前一列（识别噪声）
        for k in range(len(lines) - 1):
            gap = lines[k + 1][0] - lines[k][1]
            if 0 < gap <= 3:
                lines[k][1] = lines[k + 1][0]
        result[pg] = [R[s:e] for s, e in lines]
        claimed.append((pg, lines[0][0], lines[-1][1]))
        spans[pg] = (lines[0][0], lines[-1][1])
    # 补钉：相邻两个已钉页之间、识别串很长但没配上的页（识别差的正文页），
    # 取两端之间的参校本缺口，按各页识别字数比例分，页内再按各列识别字数比例分列。状态记 fill。
    filled, capped = set(), set()
    order = [pg for pg, _ in pages]
    pinned = sorted(spans)
    page_cols = dict(pages)
    for a_pg, b_pg in zip(pinned, pinned[1:]):
        run = [pg for pg in order if a_pg < pg < b_pg and sum(map(len, page_cols[pg])) >= fill_min]
        gap_s, gap_e = spans[a_pg][1], spans[b_pg][0]
        if not run or gap_e - gap_s < 20:
            continue
        w = [sum(map(len, page_cols[pg])) for pg in run]
        cut, acc = gap_s, 0
        for pg, wi in zip(run, w):
            ps = cut
            acc += wi
            pe = gap_s + round((gap_e - gap_s) * acc / sum(w))
            cl_ = [len(c) for c in page_cols[pg]]
            lines, c0, a2 = [], ps, 0
            for n in cl_:
                a2 += n
                c1 = ps + round((pe - ps) * a2 / sum(cl_))
                lines.append([c0, c1]); c0 = c1
            result[pg] = [R[s:e] for s, e in lines]
            spans[pg] = (ps, pe)
            filled.add(pg)
            cut = pe
        for pg in run:
            claimed.append((pg, *spans[pg]))
    claimed.sort(key=lambda x: x[0])
    # 页界缺口（≤60 字，多为识别漏了一整列）：归到列数少于本册常见列数的那一页；两页都不缺不归，留在报告里。
    from collections import Counter
    mode_n = Counter(len(page_cols[pg]) for pg in spans).most_common(1)[0][0]
    for k in range(len(claimed) - 1):
        (p1, s1, e1), (p2, s2, e2) = claimed[k], claimed[k + 1]
        g = s2 - e1
        if not 20 < g <= 60:
            continue
        miss1 = mode_n - len(result[p1]); miss2 = mode_n - len(result[p2])
        if miss1 > 0 and miss1 >= miss2:
            result[p1].append(R[e1:s2]); claimed[k] = (p1, s1, s2); spans[p1] = (s1, s2); capped.add(p1)
        elif miss2 > 0:
            result[p2].insert(0, R[e1:s2]); claimed[k + 1] = (p2, e1, e2); spans[p2] = (e1, e2); capped.add(p2)
    gaps = []
    for (p1, s1, e1), (p2, s2, e2) in zip(claimed, claimed[1:]):
        if s2 - e1 > 20:
            gaps.append((p1, p2, e1, s2 - e1))
    rep = []
    for pi, (pg, cols) in enumerate(pages):
        rep.append((pg, tot.get(pi, 0), round(hit.get(pi, 0) / max(1, tot.get(pi, 0)), 3), 'pin' if pi in good else ('fill' if pg in filled else 'skip')))
    return R, ref_name, result, rep, gaps


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--prod', required=True)
    ap.add_argument('--corpus', required=True)
    ap.add_argument('--vols', nargs='+', required=True)
    ap.add_argument('--min-frac', type=float, default=0.35)
    ap.add_argument('--min-chars', type=int, default=20)
    ap.add_argument('--report', default='')
    a = ap.parse_args()
    corpus = Path(a.corpus)
    pins_path = corpus / 'page_pins.jsonl'
    old = [json.loads(l) for l in pins_path.open(encoding='utf-8')] if pins_path.exists() else []
    old = [o for o in old if o['book'] not in a.vols]
    rep_all = []
    for vol in a.vols:
        R, ref_name, result, rep, gaps = build(vol, corpus, a.prod, a.min_frac, a.min_chars)
        with open(corpus / f'{vol}.cols.txt', 'w', encoding='utf-8') as f:
            for pg in sorted(result):
                f.write(f'#@ {vol}-p{pg:04d}\n')
                for ln in result[pg]:
                    f.write(ln + '\n')
                old.append({'book': vol, 'page': pg, 'head': f'{vol}-p{pg:04d}'})
        n_pin = len(result)
        n_claim = sum(len(l) for ls in result.values() for l in ls)
        print(f'{vol}: 参校本 {len(R)} 字（{ref_name}），钉 {n_pin}/{len(rep)} 页（其中补钉 {sum(1 for r in rep if r[3]=='fill')}），认领 {n_claim} 字（{n_claim / max(1, len(R)):.1%}），缺口>20字 {len(gaps)} 处')
        for g in gaps[:8]:
            print(f'    缺口 p{g[0]}→p{g[1]}：{g[3]} 字（参校本位置 {g[2]}）')
        for pg, tot, frac, ok in rep:
            rep_all.append((vol, pg, tot, frac, ok))
    with open(pins_path, 'w', encoding='utf-8') as f:
        for o in sorted(old, key=lambda o: (o['book'], o['page'])):
            f.write(json.dumps(o, ensure_ascii=False) + '\n')
    if a.report:
        with open(a.report, 'w', encoding='utf-8') as f:
            f.write('vol\tpage\tn_rec\tmatch_frac\tstatus\n')
            for r in rep_all:
                f.write('\t'.join(map(str, r)) + '\n')


if __name__ == '__main__':
    main()
