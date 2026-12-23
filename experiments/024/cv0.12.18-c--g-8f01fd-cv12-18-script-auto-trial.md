# cv0.12.18-c--g-8f01fd-cv12-18-script-auto-trial

## 摘要

（存包时没给 `--summary`）

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| page_survey | 178 | 0.12.18 | 12-23 04:01 → 12-23 04:01 | 0.0 分 |
| invert_detect | 178 | 0.12.18 | 12-23 04:01 → 12-23 04:02 | 1.7 分 |
| border_detect | 178 | 0.12.18 | 12-23 04:02 → 12-23 04:12 | 39.4 分 |
| border_detect_gate | 178 | 0.12.18 | 12-23 04:12 → 12-23 04:12 | 2.2 分 |
| seal_detect | 178 | 0.12.18 | 12-23 04:12 → 12-23 04:15 | 8.6 分 |
| column_warp | 178 | 0.12.18 | 12-23 04:15 → 12-23 04:20 | 20.4 分 |
| column_band | 178 | 0.12.18 | 12-23 04:20 → 12-23 04:20 | 2.0 分 |
| column_end | 178 | 0.12.18 | 12-23 04:21 → 12-23 04:21 | 2.4 分 |
| column_geometry | 178 | 0.12.18 | 12-23 04:21 → 12-23 04:22 | 0.6 分 |
| row_segment | 178 | 0.12.18 | 12-23 04:22 → 12-23 04:45 | 22.7 分 |
| cell_shrink | 178 | 0.12.18 | 12-23 04:45 → 12-23 04:48 | 13.0 分 |
| cut_gate | 178 | 0.12.18 | 12-23 04:48 → 12-23 04:52 | 12.8 分 |
| glyph_match | 178 | 0.12.18 | 12-23 04:52 → 12-23 05:18 | 87.3 分 |
| glyph_near | 178 | 0.12.18 | 12-23 05:19 → 12-23 05:22 | 3.7 分 |
| rare_candidates | 178 | 0.12.18 | 12-23 05:23 → 12-23 05:25 | 10.5 分 |
| glyph_candidate | 178 | 0.12.18 | 12-23 05:25 → 12-23 05:29 | 12.9 分 |
| cell_traits | 178 | 0.12.18 | 12-23 05:29 → 12-23 05:30 | 3.1 分 |
| glyph_analyzer | 178 | 0.12.18 | 12-23 05:30 → 12-23 05:30 | 0.6 分 |
| align_ref | 178 | 0.12.18 | 12-23 05:31 → 12-23 05:31 | 0.1 分 |
| context_decide | 178 | 0.12.18 | 12-23 05:31 → 12-23 05:31 | 0.3 分 |
| cell_state | 178 | 0.12.18 | 12-23 05:33 → 12-23 05:34 | 0.9 分 |
| group_decision | 178 | 0.12.18 | 12-23 05:34 → 12-23 05:34 | 0.2 分 |
| char_decide | 178 | 0.12.18 | 12-23 05:34 → 12-23 05:37 | 10.5 分 |
| decide_gate | 178 | 0.12.18 | 12-23 05:37 → 12-23 05:37 | 0.1 分 |

## 基本信息

- 册：024
- 存包：2026-12-23T14:14:50Z；说明：试跑包，不标 main、不发布：024 cv v0.12.18 整册从头；经环境变量 GUJI_REF_SCRIPT=auto 转繁（任务 #31236）
- 基线（存包时该册的 main）：`cv0.11.33-c--g13-job29551-a6`
- 包：`products/98y4ks162q/024/cv0.12.18-c--g-8f01fd-cv12-18-script-auto-trial`（4300 个文件，47.4 MB）；取回 `guji products pack fetch 024 --label cv0.12.18-c--g-8f01fd-cv12-18-script-auto-trial --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.12.18 | 14b00873e4e2 | — | — | — | h1:689:8f01fd5f578b4d2c | 98y4ks162q@main:3369613 |

## 册配置（存包时）

```yaml
id: '024'
volume: 24
title: 全上古三代秦漢三國六朝文 第24冊（CADAL08000494；全後漢文卷99–106）
edition: keben
raw_dir: data_full/024
raw_pattern: "{page}.png"
references:
  - file: wikisource_vol/024.nm.txt
    quality: best
    label: 维基文库（整篇文本，非逐列）
# 页型声明：目录/卷首与目录叶方案.md；本册 12-09 看图核定（目录/页型人工核定.json），cover 含书衣、封底与全空叶
page_kinds:
  cover: [1, 67, 178]
params:
  column_gate: {max_raised_hint: 0}   # 本书无抬头格，免列闸多切 26 格（CV2 12-08）
  border_detect: {fat_edge: true, grid_text_fit: true, bottom_weak_ratio: 0.3}
  row_segment: {mem_gb: 4, frame_edge_near: 0.35, snap_cut: 0.45, body_slots_tol: -100, jiazhu_pair_check: false, slots_frame_period: true, head_frag_fold: 0.3, short_cell_retry: true}   # 页大(约3600×6900)，宁大勿 OOM（Book 12-08，与全唐文同；后续按实测降）
  column_band: {stroke_guard_inner_ink: 0.10}
  seal_detect: {halftone: true}   # 红印章灰度实心团漏检（CV1 12-20：须 params.seal_detect.halftone）
  align_ref: {anchor_neighbor: 4}   # CV4 12-09 未锚定页退路（cv≥0.10.44）
  seed_admit: {cut_quality_detail: true}
expected_cols: 13
chars_per_line: 25
period_prior: 188
column_grid: true
col_pitch: 236
```

## 前后对比

（存包时没给 `--report <diff 目录>`）

## 记事

