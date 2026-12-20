# 切分不回退闸：cv0.11.30-c--g13-job29187-a8 对 cv0.10.40-c--g1-job23236

- 结论：**不能标 main**（回退 39 列、新页级错 0 页）
- 格几何没变、不算回退 6 列
- 对位串错回退但旧包已降级（已知，不挡）8 列：本列旧包已是 pair 5、旧包同页降级 3
- 已知未清（旧包就有）40 列，没带台账、没比根因（要比加 --ledger <台账> --book <书名>；台账只影响登记，不影响挡不挡）；本包修好 138 列
- 剩下结构列按根因：（未登记） 93
- 切分未定清单 `切分未定.tsv`（93 列）：下游跳过这些列或先当待审

## 回退（新包冒出来的结构列，挡）

- 005:5:5 需钉子：对位串错(pair) NNNNNNNNNNNNnnNnNnNNNNNNN 1Fend 1Lv 13A9 14A9 16A9
- 005:8:1 需钉子：对位串错(pair) NNnNNnNnnn 8Fpatch 3A9
- 005:10:1 需钉子：对位串错(pair) nnnN 2A6 3A6 1aA6
- 005:30:1 cv丢笔：清界行抹笔 bbox [204, 1400, 222, 1491] 清界行抹笔 bbox [204, 1272, 228, 1305] 25A6
- 005:31:13 cv丢笔：清界行抹笔 bbox [238, 4639, 259, 4664]
- 005:35:7 需钉子：对位串错(pair) nnNnNnNNNnNnNnNNNNNNNNNNNN 5aFpatch 1A9 2aA6 3aA6 4aA6 6aA9 7aA6 8aA9
- 005:47:7 需钉子：对位串错(pair) nnNnNnNNNnNNNNNNNNNNNNNNnNNNNnNNNNNNnNNNNNNNNNNN 1aLv 1bLv
- 005:62:1 cv丢笔：格高对整页 列×1.24  本页格高 154px 清界行抹笔 bbox [231, 4118, 244, 4147] 清界行抹笔 bbox [231, 3176, 244, 3227]
- 005:73:3 需钉子：对位串错(pair) NNNNNnNNNNNNNNNNNNNNNNNNnn
- 005:77:13 需钉子：对位串错(pair) NNNNNnnnnnNNNNNNNNnNNNNNn 6A9 7A9 8A9 9A9 10A9 25A9
- 005:78:2 需钉子：对位串错(pair) NNNNNNNNNnnNNNNNNNNNNNnN 格高对整页 列×1.042 10×1.67 本页格高 190px 字块格高离群 格10 高 317＝1.80×中位 176 21FOR 24Lv 10A6 11A9
- 005:78:7 cv丢笔：清界行抹笔 bbox [231, 87, 249, 115]
- 005:79:13 需钉子：字内落缝 25|26 缝 5px，-42px 处有 35px 宽缝（线挪到页 y≈4305／列图 3218）；同段窄缝线 24|25@页 y≈4243／列图 3155 字内落缝 15|16 缝 0px，+36px 处有 21px 宽缝（线挪
- 005:80:12 需钉子：对位串错(pair) NNNNnnnnNNNNnNNNNNNnnNNNn 5A9 6A9 7A9 8A9 25A6
- 005:82:2 需钉子：格高对整页 列×1.193  本页格高 161px
- 005:84:2 需钉子：对位串错(pair) NNnnnNn 17A9 18A9 19A9 21A9
- 005:90:7 需钉子：对位串错(pair) nnNNNNNNNNNNNNNNNNNNNNNnN
- 005:91:11 需钉子：对位串错(pair) nNNNNNNnNNNNNNNNNNNnnNnNN 20A9 21A9
- 005:95:13 需钉子：对位串错(pair) NNnNNNNNNNNNNNNnNNNNNNNnn 24A9 25A9
- 005:96:1 需钉子：对位串错(pair) nNNNNNnNnnnnNNNNNNNNNNNNN 1Fend 1A9 7A9 9A9 10A9 11A9 12A9
- 005:97:1 需钉子：对位串错(pair) nnNNNNNNNNNNNNNNNNNNNNNnN 23FOR 1A9
- 005:97:2 需钉子：对位串错(pair) NnNNNNNNNNNNNNNNNNNnnnnNN 20A9 21A9 22A9
- 005:99:2 需钉子：字块格高离群 格1 高 269＝1.60×中位 168 1A9
- 005:106:10 需钉子：对位串错(pair) nnnNNNNNNNNNNNNNNNNNNNNNNNnNN 1A9 2A9 3A9
- 005:109:13 需钉子：对位串错(pair) NNNNNNNnNNNnnNnNNNNNNNNNN 15A9
- 005:112:4 需钉子：对位串错(pair) nNNNNNNNnNnnNNNNNNNNnNNNN 11A9 12A9
- 005:113:2 需钉子：字内落缝 31|32 缝 0px，-48px 处有 30px 宽缝（线挪到页 y≈5456／列图 4412）；同段窄缝线 29|30@页 y≈5318／列图 4276、30|31@页 y≈5441／列图 4398 字内落缝 23|24 缝 
- 005:114:8 需钉子：对位串错(pair) NNnNNNNNNNNNNNNNNNNNNNNNNNNNnnn 24aA6 24bA6 25aA9
- 005:117:2 需钉子：对位串错(pair) NNNNNNNNNNNNNNNnNNNnNNNnNnNnNnNnn 12bA9 16bA9 17bA6 18bA9 19bA9 20bA9
- 005:119:13 需钉子：对位串错(pair) nnnNNn 1Fend 6A6
- 005:123:11 cv丢笔：对位串错(pair) NNNNNNNNNNNNNNNNNNNNNNnNnNnnn 清界行抹笔 bbox [16, 4206, 31, 4267] 清界行抹笔 bbox [16, 4150, 35, 4204] 23bA6 24bA6 25a
- 005:124:1 需钉子：对位串错(pair) NNnnNnNNNnNnNnNNNNN 夹注半格宽 4a×0.7 7a×0.67 本册半格宽 119px 4JZN 7JZN 2aA6 3aA9 6aA6 7aA6 8aA6
- 005:127:3 需钉子：字内落缝 22|23 缝 0px，+54px 处有 33px 宽缝（线挪到页 y≈4328／列图 3250）；同段窄缝线 23|24@页 y≈4339／列图 3261 字内落缝 14|15 缝 0px，-72px 处有 24px 宽缝（线挪
- 005:133:4 需钉子：劈字强 6|7 切割量 4534px 16FOR
- 005:137:10 cv丢笔：清界行抹笔 bbox [25, 3139, 38, 3160]
- 005:139:8 cv丢笔：对位串错(pair) NNNNNNNNNnnNnNNNnNNnNNNNNNNNNNNNNnNnNNNNNNNNNNNN 清界行抹笔 bbox [14, 3156, 28, 3178] 7aA9 8aA9
- 005:142:1 需钉子：漏切tail[30, 3752, 83, 3833] 1aA6 2aA6
- 005:145:4 需钉子：对位串错(pair) NNNNNNNNNnNNNNNNNNnnNNNNN
- 005:146:2 需钉子：对位串错(pair) NNNNNNNNNNNNNNNNNNnnnnNNN 20A9 21A9 22A9

## 格几何没变（新冒出的结构列，但格子与旧包一样：对位／放行／参校本变了，不挡）

- 005:14:5 需钉子
- 005:49:2 需钉子
- 005:49:9 需钉子
- 005:56:10 需钉子
- 005:80:8 需钉子
- 005:106:2 需钉子

## 已知（旧包同页降级）：对位串错回退，旧包本列已是 pair 或同页 ≥3 列被降成提示，不挡

- 005:3:2 旧包同页降级：对位串错(pair) NNNNNNNNNNnNNNNNnnNNnNNNN
- 005:18:1 旧包本列已是 pair：对位串错(pair) NNNNNnnNNNNNNNNNNNNnNNNNN 1Fend 10FOR
- 005:74:13 旧包本列已是 pair：对位串错(pair) NNNNNnnnNNNNNNNNNNNNNNNNN
- 005:78:11 旧包同页降级：对位串错(pair) NNNNNNnnNNNNNnNNNNNNNNNNNNNN
- 005:93:4 旧包本列已是 pair：对位串错(pair) NnNnNNNNNNNnnNNNNNNNNNNNN
- 005:96:7 旧包同页降级：对位串错(pair) NNNNNNNnnNNnNNNNNNNNNNNNN
- 005:132:1 旧包本列已是 pair：对位串错(pair) NNNNNNNnNNnNNNNNNNNNnnNNN
- 005:140:11 旧包本列已是 pair：对位串错(pair) nnNnNNNNNNNNNNNNNNNNNNNNnNNNNNN 1Fend

## 新页级错（一页 ≥4 列且过半是结构列，挡）

- 无

## 已知未清、未挂台账（不挡，请登记根因或钉住）

- 005:3:9 需钉子
- 005:19:6 cv丢笔
- 005:19:10 需钉子
- 005:19:13 cv丢笔
- 005:26:10 需钉子
- 005:48:1 cv丢笔
- 005:55:13 cv丢笔
- 005:60:6 需钉子
- 005:62:10 需钉子
- 005:72:3 需钉子
- 005:74:1 cv丢笔
- 005:76:9 cv丢笔
- 005:76:10 cv丢笔
- 005:76:11 cv丢笔
- 005:76:12 cv丢笔
- 005:76:13 cv丢笔
- 005:80:11 需钉子
- 005:82:10 需钉子
- 005:85:5 需钉子
- 005:87:1 需钉子
- 005:93:13 需钉子
- 005:99:13 需钉子
- 005:102:2 需钉子
- 005:102:9 需钉子
- 005:104:11 cv丢笔
- 005:110:1 cv丢笔
- 005:121:13 需钉子
- 005:122:4 cv丢笔
- 005:122:5 cv丢笔
- 005:122:6 cv丢笔
- 005:123:7 需钉子
- 005:123:12 cv丢笔
- 005:125:13 需钉子
- 005:127:2 需钉子
- 005:136:3 需钉子
- 005:142:2 需钉子
- 005:143:13 需钉子
- 005:151:13 需钉子
- 005:152:3 需钉子
- 005:158:8 需钉子
