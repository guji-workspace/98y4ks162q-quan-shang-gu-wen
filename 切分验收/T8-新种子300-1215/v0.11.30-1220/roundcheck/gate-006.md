# 切分不回退闸：cv0.11.30-c--g13-job29188-a4 对 cv0.10.40-c--g1-job23238

- 结论：**不能标 main**（回退 31 列、新页级错 1 页）
- 格几何没变、不算回退 2 列
- 对位串错回退但旧包已降级（已知，不挡）9 列：本列旧包已是 pair 7、旧包同页降级 2
- 已知未清（旧包就有）39 列，没带台账、没比根因（要比加 --ledger <台账> --book <书名>；台账只影响登记，不影响挡不挡）；本包修好 206 列
- 剩下结构列按根因：（未登记） 85
- 切分未定清单 `切分未定.tsv`（85 列）：下游跳过这些列或先当待审

## 回退（新包冒出来的结构列，挡）

- 006:4:1 需钉子：对位串错(pair) NNNNNNNnNNNnnnNNNNNNNNNnN 12A9 13A9 14A9
- 006:7:13 需钉子：夹注半格宽 12b×0.66 15b×0.7 18b×0.69 本册半格宽 119px 7bA6 8bA6 9bA9 10bA6 11bA9 12bA9 15bA6 18bA6 19bA6
- 006:10:1 需钉子：字内落缝 6|7 缝 6px，-54px 处有 18px 宽缝（线挪到页 y≈2220／列图 1102）；同段窄缝线 5|6@页 y≈2054／列图 934 25Lv
- 006:14:11 需钉子：对位串错(pair) NNNNNNNNNNNNNNNNNNnNnNnnn 19A9 21A9 23A9 24A9 25A9
- 006:26:1 需钉子：格高对整页 列×1.24  本页格高 150px
- 006:42:3 需钉子：对位串错(pair) NNNNNNNNNNNnnnnNNNNNNNNNn 12A9 13A9 14A9 15A9 25A9
- 006:44:11 需钉子：对位串错(pair) NNNNNNNNNNNNnnnNnNNNNNNNN 3Fpatch 14A9
- 006:52:12 需钉子：对位串错(pair) nNNnNnnnNnNNNNNNNNNNNNNNN 5Fpatch 4A9 6A9 8A9
- 006:54:3 需钉子：对位串错(pair) NNNNNNNNNnNnnNnnNNNNNNnNN 12A9
- 006:56:13 需钉子：对位串错(pair) NNNNnNNNNNNNNNNNNnnNnNNNN 1Fpatch 20Fpatch 19A9
- 006:57:4 需钉子：对位串错(pair) nnnnNNNNNNNNNNNNNNnNNNNNN 25Fend 25Lv 1A9 2A9 3A9 4A9
- 006:57:8 需钉子：对位串错(pair) NNnNnnnNnNnNNNNNNNNNNNNNN 5A9 6A9 7A9 9A9 11A9
- 006:77:13 需钉子：对位串错(pair) NNNNNnNNnNNNNNNnNNNNNNnnN 24A9
- 006:84:7 需钉子：对位串错(pair) NNNNNNNNNNNNNnNnnNNNNNNNN 17A9
- 006:106:3 需钉子：对位串错(pair) NNNNNNnnNNNNNnNNNNNNNNNNN 7A9 8A9
- 006:116:7 需钉子：对位串错(pair) NNNnNNNNNNNNNnnnnNNNNNNnN 25Fend 14A9 15A9 16A9 17A9
- 006:121:12 需钉子：对位串错(pair) NNNNNNNNNNNNNNnnnnnNNNNNN 15A9 16A9 17A9 18A9 19A6
- 006:121:13 需钉子：对位串错(pair) NNNNNNNNNNNNnnnnNNNnNNNNN 13A9 14A9 15A9 16A9
- 006:130:2 需钉子：对位串错(pair) nNnnNNn 14A9 16A9 17A9 20A9
- 006:138:1 需钉子：对位串错(pair) NnnNnNNnnNNNNNNnNNNNNNNNN 2A9 3A9 5A9 8A9 9A9
- 006:138:8 需钉子：对位串错(pair) NnNNNNNNNNNNNNnNNnNnnnnNN 18A9 20A9 21A9 23A9
- 006:148:12 需钉子：字块格高离群 格24 高 285＝1.68×中位 170 25FOR
- 006:148:13 需钉子：对位串错(pair) NNnNNNNNNNNNNNnNNNNNNNNnn 24A9 25A9
- 006:150:13 需钉子：对位串错(pair) NnnnnNNNNNNNNNNNnNNNNNNNN 2A9 3A9 4A9 5A6
- 006:151:11 需钉子：对位串错(pair) nNNnNnnnnNNNNNNNNNNNNNNNN 4A9 6A9 7A9 8A9 9A9
- 006:156:1 需钉子：对位串错(pair) nnnNNNNNNNNNNNnNNNNNNNNNN 1A9 2A9 3A9
- 006:158:3 需钉子：字内落缝 24|25 缝 4px，-58px 处有 35px 宽缝（线挪到页 y≈5575／列图 4482）
- 006:158:12 cv丢笔：清界行抹笔 bbox [16, 2792, 70, 2861] 清界行抹笔 bbox [45, 2703, 70, 2782] 清界行抹笔 bbox [16, 2430, 70, 2574] 清界行抹笔 bbox [15, 2164, 70
- 006:159:11 需钉子：对位串错(pair) nnNNNNNnNNNNNNNNNNNNNNNNN 1A9 2A9
- 006:160:13 需钉子：对位串错(pair) NNnnnnNNNNnNNNnNNNNNNnnnn 3A9 4A9 6A9 22A9 23A9 24A9 25A9
- 006:161:1 需钉子：对位串错(pair) nnnNNNnnnNnnnnnnnNNNNNNNNNNNNNNN 2A9 3A9 7A9 9A9 11A9 12A9 14A9 15A9 16A9 17A9

## 格几何没变（新冒出的结构列，但格子与旧包一样：对位／放行／参校本变了，不挡）

- 006:60:7 需钉子
- 006:141:2 需钉子

## 已知（旧包同页降级）：对位串错回退，旧包本列已是 pair 或同页 ≥3 列被降成提示，不挡

- 006:5:10 旧包本列已是 pair：对位串错(pair) NNNNnnNNNNNNNNNNNNnNNNNNN
- 006:7:4 旧包同页降级：对位串错(pair) NNNNNNNNNNNNNNNNNNNNNnNnn 6Fpatch
- 006:79:6 旧包本列已是 pair：对位串错(pair) NNnnNNNNNnNNNNNNNNNNNNNNN
- 006:109:2 旧包同页降级：对位串错(pair) NNNNNNNNNNNNNNNNnNNNnnNNN
- 006:109:8 旧包本列已是 pair：对位串错(pair) NNNNNNNNNNNNNNNNNNNnNNNnn
- 006:130:9 旧包本列已是 pair：对位串错(pair) NNNNNnNNNNnnNNnNNNNNNNNnN
- 006:148:10 旧包本列已是 pair：对位串错(pair) NNNNNNNnnNNNNNNNNNNNNNnNN
- 006:149:3 旧包本列已是 pair：对位串错(pair) NNNNNNNNNNNNNNNNNNNnNNNnn
- 006:153:7 旧包本列已是 pair：对位串错(pair) NNNnnnnnn

## 新页级错（一页 ≥4 列且过半是结构列，挡）

- 006:158

## 换图页（候选包原图与对照包不同、无可比基线；结构列不算回退，页级错照挡）

- 换图页：006:34，006:48，006:65
- 006:34:3 需钉子
- 006:48:10 需钉子
- 006:48:13 需钉子
- 006:65:12 需钉子

## 已知未清、未挂台账（不挡，请登记根因或钉住）

- 006:12:3 需钉子
- 006:26:10 需钉子
- 006:33:11 cv丢笔
- 006:38:1 cv丢笔
- 006:40:1 cv丢笔
- 006:47:3 需钉子
- 006:51:5 需钉子
- 006:51:13 需钉子
- 006:54:11 需钉子
- 006:60:1 cv丢笔
- 006:88:1 需钉子
- 006:89:9 需钉子
- 006:90:2 需钉子
- 006:98:1 需钉子
- 006:103:1 需钉子
- 006:110:10 需钉子
- 006:112:4 需钉子
- 006:119:1 需钉子
- 006:127:5 需钉子
- 006:128:1 需钉子
- 006:133:1 需钉子
- 006:133:4 需钉子
- 006:134:5 需钉子
- 006:140:13 cv丢笔
- 006:141:11 需钉子
- 006:144:3 需钉子
- 006:144:4 需钉子
- 006:145:9 需钉子
- 006:145:10 需钉子
- 006:145:13 需钉子
- 006:146:2 需钉子
- 006:147:3 需钉子
- 006:151:7 需钉子
- 006:157:5 需钉子
- 006:158:8 需钉子
- 006:158:10 cv丢笔
- 006:158:13 cv丢笔
- 006:163:12 需钉子
- 006:164:10 需钉子
