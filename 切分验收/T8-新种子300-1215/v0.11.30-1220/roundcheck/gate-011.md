# 切分不回退闸：cv0.11.30-c--g13-job29193 对 cv0.10.40-c--g1-job23248-a2

- 结论：**不能标 main**（回退 30 列、新页级错 0 页）
- 格几何没变、不算回退 9 列
- 对位串错回退但旧包已降级（已知，不挡）7 列：本列旧包已是 pair 6、旧包同页降级 1
- 已知未清（旧包就有）73 列，没带台账、没比根因（要比加 --ledger <台账> --book <书名>；台账只影响登记，不影响挡不挡）；本包修好 216 列
- 剩下结构列按根因：（未登记） 119
- 切分未定清单 `切分未定.tsv`（119 列）：下游跳过这些列或先当待审

## 回退（新包冒出来的结构列，挡）

- 011:6:11 cv丢笔：夹注半格宽 2a×0.59 7a×0.69 本册半格宽 119px 清界行抹笔 bbox [204, 843, 219, 871] 6Lv 15Fpatch 25Lv 对位串错(pair,page) nnnnnnnnNnNNnnNNnNnn
- 011:10:1 需钉子：字块格高离群 格25 高 271＝1.60×中位 169 25Fend 1A9
- 011:12:13 需钉子：对位串错(pair) NNNNNNNNNNNNNNNNNNNNNNnnn 23A9 24A9 25A9
- 011:18:12 cv丢笔：清界行抹笔 bbox [240, 3427, 253, 3453] 清界行抹笔 bbox [240, 3382, 253, 3402] 清界行抹笔 bbox [19, 476, 39, 504] 对位串错(pair,page) nnnnnn
- 011:22:1 需钉子：对位串错(pair) nNNNNNNNNNnNNNNNNnnnnNNNN 1A9 18A9 19A6 21A9
- 011:24:8 需钉子：对位串错(pair) NNNNNNNNNNNnNNNNNNNNNNnnN 23A9 24A9
- 011:25:3 需钉子：对位串错(pair) nNnn 1Fend 1A6 3A9 4A9
- 011:25:4 需钉子：对位串错(pair) nnNNNNNNNNNNNNnn 1aFend 1bFend 3A9 4A9 1aA6 1bA6
- 011:29:6 cv丢笔：清界行抹笔 bbox [16, 1689, 29, 1741]
- 011:33:11 需钉子：对位串错(pair) NNNNNNNNNNNNNNNNNNNNNnnNNNnN 夹注半格宽 22a×0.7 本册半格宽 119px 22bFpatch 22JZN 23A6 22aA6 25aA6
- 011:36:2 需钉子：对位串错(pair) nnNNNNNNNNnNNNNNNNNNNNNNNNN 1A9 2A9
- 011:36:6 cv丢笔：对位串错(pair) NNNNNNNNNNNNNNNNNNnNnNnnNnNnNnN 清界行抹笔 bbox [218, 4418, 231, 4464] 清界行抹笔 bbox [212, 4010, 227, 4045] 24aFpatch
- 011:38:12 需钉子：对位串错(pair) nnnnNnNnNnNnNnN 3aFpatch 5bFpatch 4bA9 5bA6 6bA6 7bA6 8bA6
- 011:43:2 cv丢笔：清界行抹笔 bbox [21, 70, 36, 90] 1JZFLAT 1A6
- 011:43:8 需钉子：对位串错(pair) nnnNNNNNNNNNNNNNNNNNNNNNNNNNN 劈字中 1|2 切割量 1399px 1aFend
- 011:49:13 需钉子：对位串错(pair) nnnnnn 1Lv 1Fend 1A6 2A9 3A9 4A9 5A9 6A6
- 011:55:13 需钉子：对位串错(pair) NnnNNn 2A9 3A9 6A6
- 011:61:5 需钉子：对位串错(pair) NNNNNNNNNNNNNNnnNnNNNNNNN 15A9 16A9 18A9
- 011:63:13 需钉子：对位串错(pair) nnnnNn 字块格高离群 格6 高 221＝1.74×中位 127 2A9 6A6
- 011:77:4 需钉子：对位串错(pair) NNnnNNNNNnNNNNNNNNNNNNnNN 3A9 4A9
- 011:85:2 需钉子：格高对整页 列×0.989 25×0.54 本页格高 183px 1Fend 24FOR 17A9 19A9
- 011:85:12 需钉子：对位串错(pair) nnNNNnNNNnNNNnNNNNnNNNNNNNNNnNN 1Fend 9bA9 11bA6 14aA9
- 011:87:13 需钉子：对位串错(pair) nnnNNNNNNNNNNNnNNNNNNNNnNnN 夹注半格宽 2a×0.66 2ab 差0.32 本册半格宽 119px 2JZN 3JZN 1A9 2aA9
- 011:93:13 需钉子：字内落缝 4|5 缝 5px，+64px 处有 40px 宽缝（线挪到页 y≈1435／列图 853） 字内落缝 2|3 缝 8px，-36px 处有 31px 宽缝（线挪到页 y≈946／列图 357）；同段窄缝线 1|2@页 y≈786
- 011:125:13 需钉子：对位串错(pair) NNNNnNNNNNNnNNNNNNNNNNNnn 24A9 25A9
- 011:131:8 cv丢笔：清界行抹笔 bbox [18, 3005, 32, 3056]
- 011:135:9 需钉子：对位串错(pair) nnNNNNnNNNNNNNNNNNNNNNNnN
- 011:149:1 需钉子：对位串错(pair) nNnnNnNnnnNNNnNnnNnnnnNNN 1A9 4A9 8A9 9A9 10A9 14A9 17A9 19A9 21A9 22A9
- 011:150:5 需钉子：对位串错(pair) NnnnnNnNNNNNNNNNNNNNNN 3aFpatch 4aFpatch 2A9 3aA6 3bA9 4aA9 5aA9
- 011:158:4 需钉子：对位串错(pair) NNNNNNNNNNNNnNnnNNNNNNNNN 13A9

## 格几何没变（新冒出的结构列，但格子与旧包一样：对位／放行／参校本变了，不挡）

- 011:5:9 需钉子
- 011:8:5 需钉子
- 011:19:2 需钉子
- 011:39:12 需钉子
- 011:61:9 需钉子
- 011:104:13 需钉子
- 011:123:2 需钉子
- 011:139:5 需钉子
- 011:159:7 需钉子

## 已知（旧包同页降级）：对位串错回退，旧包本列已是 pair 或同页 ≥3 列被降成提示，不挡

- 011:21:10 旧包本列已是 pair：对位串错(pair) nnNNNNnNNNNNNNNNNNNNNNNNNNNNNNNNNNN
- 011:26:5 旧包本列已是 pair：对位串错(pair) NNNNNNNNNNNNNNNNnnnNNNNNN
- 011:35:8 旧包同页降级：对位串错(pair) NnNNNNNNNnnNNNNNNNN
- 011:63:2 旧包本列已是 pair：对位串错(pair) NnNNNNNNnNNNNNNNNNNNNnnNN
- 011:74:2 旧包本列已是 pair：对位串错(pair) nNNNNNNNNNNNNNNNnnNNNNNNN
- 011:93:10 旧包本列已是 pair：对位串错(pair) NNNNNNNNNNNNNNNNNNnnnNNNN
- 011:132:9 旧包本列已是 pair：对位串错(pair) NNNNNNNNNNnnnNNNNN

## 新页级错（一页 ≥4 列且过半是结构列，挡）

- 无

## 已知未清、未挂台账（不挡，请登记根因或钉住）

- 011:2:2 需钉子
- 011:2:3 需钉子
- 011:2:4 需钉子
- 011:2:11 cv丢笔
- 011:6:2 cv丢笔
- 011:6:3 cv丢笔
- 011:6:4 cv丢笔
- 011:6:5 cv丢笔
- 011:6:6 cv丢笔
- 011:6:9 cv丢笔
- 011:6:10 cv丢笔
- 011:10:2 需钉子
- 011:11:13 需钉子
- 011:14:1 cv丢笔
- 011:14:7 cv丢笔
- 011:14:8 需钉子
- 011:14:9 cv丢笔
- 011:14:13 cv丢笔
- 011:16:1 cv丢笔
- 011:17:9 需钉子
- 011:18:13 cv丢笔
- 011:19:1 cv丢笔
- 011:23:11 需钉子
- 011:24:12 需钉子
- 011:32:1 需钉子
- 011:37:10 cv丢笔
- 011:37:13 需钉子
- 011:39:6 需钉子
- 011:40:7 cv丢笔
- 011:40:12 cv丢笔
- 011:42:1 cv丢笔
- 011:44:1 需钉子
- 011:45:6 cv丢笔
- 011:50:11 需钉子
- 011:52:1 需钉子
- 011:52:3 需钉子
- 011:55:1 cv丢笔
- 011:57:4 需钉子
- 011:60:2 需钉子
- 011:62:3 cv丢笔
- 011:69:13 需钉子
- 011:71:1 需钉子
- 011:71:2 需钉子
- 011:71:3 需钉子
- 011:71:5 需钉子
- 011:71:6 需钉子
- 011:71:7 需钉子
- 011:71:12 需钉子
- 011:73:12 需钉子
- 011:78:1 cv丢笔
- 011:85:4 需钉子
- 011:85:5 需钉子
- 011:107:11 需钉子
- 011:108:9 需钉子
- 011:113:11 需钉子
- 011:115:9 cv丢笔
- 011:119:13 需钉子
- 011:121:13 需钉子
- 011:122:1 cv丢笔
- 011:126:12 需钉子
- 011:127:11 需钉子
- 011:133:7 需钉子
- 011:142:13 需钉子
- 011:144:1 需钉子
- 011:147:11 需钉子
- 011:147:13 需钉子
- 011:148:2 需钉子
- 011:156:1 cv丢笔
- 011:160:1 cv丢笔
- 011:160:2 cv丢笔
- 011:161:5 需钉子
- 011:161:11 需钉子
- 011:161:12 需钉子
