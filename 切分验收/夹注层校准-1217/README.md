# 夹注层 AI 盲标校准（12-17，SGW，Claude 子代理盲标）
样本：cut-bench 金标含雙行小注的列，`pick_calib.py --jiazhu --per-book 20 --seed 20261217`：史記 42 册 17 列、脉经 1 册 10 列、全唐文 053 册 8 列，共 35 列（金标级别 count 28／human／cut，史記全 count 级）。图用 `blind_col.py crop --geom gold:` 出（不叠线、1× 带 y 尺）；3 个子代理各标一本，不碰金标。比对 `blind_compare.py --geom gold:`，tol 缺省 0.4 格距。
结果：35 列 agree 32，count_diff 3；其中 2 列（史記 81:1、全唐文 104:7）是「只有右行小注、左行 n=0」，AI 与金标都是 n=0，工具对 n=0 且 bounds=[] 报 count_diff（`_row_cmp` 的 `len(bounds)!=n+1` 判定对空行误判），实为一致。**扣除后 34/35 一致＝0.971，Wilson 95% 下界 0.85；字数一致率点估计 <98%，下界 <0.90，未达「≥98%且下界≥0.90」→夹注层不能走全 AI 盲标。**
真不一致 1 列：脉经 1 册 37:9，夹注行 AI 数 4/4、金标 3/3，随后大字 AI 11、金标 12（段边界一字归属不同）。
内部界线：32 列无 cut_diff（0.4 格距内）。局限：金标级别多为 count（切点＝算法线），样本仅 35 列、三本书；AI 界线是读尺目测（±20–40px）。
结论：夹注层校准未过（下界 0.85）；按口径，夹注层验收只用 col_check 模板抽查页（复用已有 artifact，12 列/屏），AI 盲标仅用来挑难例。如需过线，需 ≥60 列且错 ≤1。
建议修 blind_compare：n=0 且 bounds=[] 时视为 agree（待交 guji-agent）。
文件：marks/<书>.json（盲标）、<书>.json（比对）。
