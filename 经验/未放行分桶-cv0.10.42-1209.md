# 正文未放行格分桶（cv0.10.42，glyph pin g1，正文 p≥44，12-09）

口径：char_decide 里 admit=false 的格，按 doubts 组合分桶（占该册正文格数）。001 用 v1 语料，004/007 用 nm 语料。

    001 cells 31879 admit 26417 0.829
       1873 0.059 上下文 margin 不足(#) | 库 unsure(cov=#)
       1011 0.032 ctx_garble_shape | 库里没有这个字
        436 0.014 near_form | replace_align | 上下文 margin 不足(#) | 库 unsure(cov=#)
        413 0.013 replace_align | 上下文 margin 不足(#) | 库 unsure(cov=#)
        315 0.010 ctx_garble_shape | 库 unsure(cov=#)
        167 0.005 context_vs_ref | replace_align | 库里没有这个字
        162 0.005 near_form | 上下文 margin 不足(#) | 库 unsure(cov=#)
        140 0.004 group_flow_abstain | 上下文 margin 不足(#) | 库 unsure(cov=#)
        117 0.004 human_unbound
        100 0.003 context_vs_ref | replace_align | 库 unsure(cov=#)
         93 0.003 context_tall_cell | 库里没有这个字
         77 0.002 group_flow_abstain | near_form | 上下文 margin 不足(#) | 库 unsure(cov=#)
         67 0.002 group_flow_abstain | near_form | replace_align | 上下文 margin 不足(#) | 库 unsure(cov=#)
         47 0.001 ctx_garble_shape | near_form | 库里没有这个字
    004 cells 31117 admit 20384 0.655
       6501 0.209 上下文 margin 不足(#) | 库 unsure(cov=#)
        674 0.022 ctx_garble_shape | 库里没有这个字
        616 0.020 near_form | 上下文 margin 不足(#) | 库 unsure(cov=#)
        584 0.019 near_form | replace_align | 上下文 margin 不足(#) | 库 unsure(cov=#)
        559 0.018 ctx_garble_shape | 库 unsure(cov=#)
        392 0.013 group_flow_abstain | 上下文 margin 不足(#) | 库 unsure(cov=#)
        330 0.011 group_flow_abstain | near_form | 上下文 margin 不足(#) | 库 unsure(cov=#)
        286 0.009 replace_align | 上下文 margin 不足(#) | 库 unsure(cov=#)
         70 0.002 context_vs_ref | replace_align | 库里没有这个字
         68 0.002 context_vs_ref | replace_align | 库 unsure(cov=#)
         62 0.002 group_flow_ref_missing | 上下文 margin 不足(#) | 库 unsure(cov=#)
         60 0.002 group_flow_abstain | near_form | replace_align | 上下文 margin 不足(#) | 库 unsure(cov=#)
         55 0.002 上下文 margin 不足(#) | 库 unsure(cov=#) | 护栏:conflict
         35 0.001 ctx_garble_shape | near_form | 库里没有这个字
    007 cells 35200 admit 28625 0.813
       2853 0.081 上下文 margin 不足(#) | 库 unsure(cov=#)
        768 0.022 near_form | replace_align | 上下文 margin 不足(#) | 库 unsure(cov=#)
        585 0.017 ctx_garble_shape | 库里没有这个字
        566 0.016 replace_align | 上下文 margin 不足(#) | 库 unsure(cov=#)
        328 0.009 ctx_garble_shape | 库 unsure(cov=#)
        313 0.009 near_form | 上下文 margin 不足(#) | 库 unsure(cov=#)
        219 0.006 group_flow_abstain | 上下文 margin 不足(#) | 库 unsure(cov=#)
        118 0.003 group_flow_abstain | near_form | 上下文 margin 不足(#) | 库 unsure(cov=#)
         85 0.002 context_vs_ref | replace_align | 库 unsure(cov=#)
         79 0.002 context_tall_cell | 库里没有这个字
         74 0.002 context_vs_ref | replace_align | 库里没有这个字
         69 0.002 group_flow_abstain | near_form | replace_align | 上下文 margin 不足(#) | 库 unsure(cov=#)
         54 0.002 near_form | 上下文 margin 不足(#) | 库 unsure(cov=#) | 护栏:conflict
         46 0.001 group_flow_weak | near_form | 上下文 margin 不足(#) | 库 unsure(cov=#)

## 结论（待补：每桶抽10格看图）
1. **最大桶「上下文 margin 不足 + 库 unsure」且 vis_ctx.ref 为空**：001 占 5.9%、007 占 8.1%、004 占 **20.9%**。这些格 100% 没有对位参照（ref 空），根因是整页 align_ref 未锚定（8-gram 一个都没命中，n_votes=0）。
2. 未锚定的正文页：001 9/133 页（1297 格，放行 258）、004 **41/123 页**（9013 格，放行 1559）、007 17/133 页（2187 格，放行 401）。004 的低放行率（65.5%）几乎全由这些页造成；锚定页的放行率与 001/007 相当。
3. 未锚定页特征：平均格数明显少（001 144 vs 247；004 220 vs 270；007 129 vs 285），「库里没有这个字」占比高 2–3 倍（004 6.9% vs 1.9%）。夹注占比、页宽、版框类型无区别。→ 读字噪声太大，凑不出 5 票 8-gram，不是语料缺失（004 语料 4.7 万字≈全册正文量）。
4. 其余桶都很小：ctx_garble_shape+库无字 1.7–3.2%；near_form 相关合计约 2–4%；replace_align（对位差）约 1–2%；group_flow_abstain 约 1%；human_unbound 0.4%（001）。
5. 004 的 p2–15 種目錄叶不在 p≥44 口径内，没污染；004 页宽中位 4296，col_pitch 236 无问题。
6. 切分类（seg_defect）在这批的 doubts 里没有单列桶（cut_quality_detail 的 pending 原因另在 seed_admit 阶段）；切分对放行率的影响主要是通过「格数少/读字噪声」间接体现。

## 建议
- 主瓶颈＝**对位锚定失败页**：让 align_ref 对低质量读字页有退路（跨页连续性／相邻页锚点外推，或降低 MIN_VOTES+用库无字格不投票、用 6-gram/OCR 候选集投票）。归 CV（align_ref 算法）；这是离 95% 最大的一块（004 约 20 个点，001/007 约 6–8 个点）。
- 库字覆盖（库里没有这个字）是第二层，归 GM4/字库冷启动。
