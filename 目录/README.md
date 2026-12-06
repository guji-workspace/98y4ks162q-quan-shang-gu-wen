# 目录：册→卷→篇的挂钩（Work 层位置表＋Book 层册卷表）

> 2026-12-06 · 详见 ai-team `全书整理/全上古三代秦汉三国六朝文/位置键方案-v3-分清work与book.md`。

**先分清 Work 和 Book**：
- **作品层（Work）**：问「这是书里哪一篇」。位置＝**种 Work id ＋ `volume_index`（种内卷号）＋ `order`（卷内序）**，即 book-index 单篇 `collected_in` 已有的三项。不造新键、不用内部代号。→ `位置表.jsonl`
- **版本层（Book 98y4ks162q，黃岡王氏廣州刻本）**：问「这一卷在哪套影像的哪一册、哪一页」。用 `vol`（册）与 `leaf`（页）。→ `册卷表.json`
- 篇键里没有册；册不是作品的属性。

文件：
- `位置表.jsonl`：全书位置表，一行一个位置（种 Work id＋volume_index＋order），含 14 种＋先唐文 d59gqeetp6v4。2026-12-06 据 book-index main（含 A11 补建 #3345/#3346/#3348/#3350、深度清理 #3352）与维基文库卷页重对账生成。`status`：`ok`；`deleted`（A11 删误建人名条，位次不回收，无 Work）；`title-mismatch`（篇题与维基卷页对不上，待核）；`gap-missing-in-A11`（维基有、库里无，order 为建议续号）。
- `册卷表.json`：CADAL-08 100 册×14 种×种内卷号，每卷恰在 1 册（已校验）。
- `生成册卷表.py`：由 ai-team `CADAL08册卷对照.md` 生成。

规则：已发 `order` 不重编不回收；漏篇卷尾续号；并条沿 `merged_into`；序沿维基文库卷页标题次序（该页只作参校本，不进 book-text）。
