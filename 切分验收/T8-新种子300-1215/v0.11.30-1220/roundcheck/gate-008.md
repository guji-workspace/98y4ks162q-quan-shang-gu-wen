# 切分不回退闸：cv0.11.30-c--g13-job29190 对 cv0.10.40-c--g1-job23242-a5

- 结论：**不能标 main**（回退 50 列、新页级错 2 页）
- 格几何没变、不算回退 11 列
- 对位串错回退但旧包已降级（已知，不挡）14 列：本列旧包已是 pair 10、旧包同页降级 4
- 已知未清（旧包就有）63 列，没带台账、没比根因（要比加 --ledger <台账> --book <书名>；台账只影响登记，不影响挡不挡）；本包修好 144 列
- 剩下结构列按根因：（未登记） 138
- 切分未定清单 `切分未定.tsv`（138 列）：下游跳过这些列或先当待审

## 回退（新包冒出来的结构列，挡）

- 008:3:5 cv丢笔：清界行抹笔 bbox [147, 3677, 176, 3736] 清界行抹笔 bbox [147, 3199, 170, 3225] 清界行抹笔 bbox [147, 2885, 171, 2932] 清界行抹笔 bbox [157, 2
- 008:6:4 需钉子：对位串错(pair) NNNNNNNNNNNNNNNNNNnnnnNNN 20A9 21A9 22A9
- 008:6:11 需钉子：对位串错(pair) NnNNNnnnnNNnNnNnNNNNNNNNN 6A6 7A9 8A6 9A6 14A6
- 008:8:7 需钉子：字内落缝 24|25 缝 4px，-66px 处有 17px 宽缝（线挪到页 y≈3916／列图 3183）；同段窄缝线 23|24@页 y≈3870／列图 3136 字内落缝 23|24 缝 0px，+46px 处有 17px 宽缝（线挪
- 008:19:13 cv丢笔：清界行抹笔 bbox [39, 1069, 53, 1093] 11aFpatch
- 008:25:6 需钉子：1aFpatch 1JZN
- 008:27:7 需钉子：对位串错(pair) NNNNNNNnnnnNNNNnNNNNNNNNN 8A9 9A9 11A9
- 008:28:8 需钉子：字内落缝 24|25 缝 5px，+54px 处有 17px 宽缝（线挪到页 y≈5309／列图 4512） 19Fpatch
- 008:30:10 cv丢笔：字内落缝 5|6 缝 5px，-78px 处有 17px 宽缝（线挪到页 y≈1534／列图 876）；同段窄缝线 6|7@页 y≈1832／列图 1171、7|8@页 y≈2027／列图 1363 7字框外丢墨 墨 979px bbox 
- 008:31:12 需钉子：对位串错(pair) NNNNNnNNNNNnnnnNNNNNNNNNn 25Fend 12A9 14A9 15A9
- 008:33:6 需钉子：对位串错(pair) nNNnNnNnnNNnNNNnNNNNNNNNNNnNN 1Fend 8aFpatch 10aFpatch 3bA6 4bA9 5bA9 7bA6 9bA9 15aA6
- 008:35:4 需钉子：字内落缝 1|2 缝 3px，-60px 处有 53px 宽缝（线挪到页 y≈736／列图 79） 格高对整页 列×1.0 9×1.67 本页格高 188px 字块格高离群 格9 高 312＝1.93×中位 162 1Fend 2A6 9A
- 008:38:2 需钉子：对位串错(pair) NNNNNNNnnNNNNNNNNNNNNNNNn 25Fend 25A6
- 008:47:3 cv丢笔：清界行抹笔 bbox [15, 3602, 28, 3623]
- 008:49:13 cv丢笔：清界行抹笔 bbox [38, 3190, 58, 3251] 清界行抹笔 bbox [30, 3093, 58, 3131] 清界行抹笔 bbox [33, 3052, 58, 3076] 清界行抹笔 bbox [16, 2755, 58
- 008:64:11 需钉子：对位串错(pair) NnNNNNNNNNNNNNnn 3A9 16A9 17A9
- 008:68:1 cv丢笔：清界行抹笔 bbox [14, 4404, 28, 4447] 对位串错(pair,page) NNNNNNNnnnnnnnn 21A6 25A6 22aA6 22bA6 23aA6 23bA6 24aA6 24bA6
- 008:68:2 需钉子：23FOR 24FOR 25JZFLAT 对位串错(pair,page) nNnNNNnnnnn 15A9 17A9 21A9 22A9 23A6 24A6 25A6
- 008:68:4 cv丢笔：清界行抹笔 bbox [218, 4483, 232, 4506]
- 008:72:1 需钉子：字块格高离群 格7 高 284＝1.68×中位 169 25Fend
- 008:72:6 需钉子：对位串错(pair) NNNNNNNNNNNNNNNNNNnNNNNnn 25A9
- 008:72:12 cv丢笔：对位串错(pair) NNnNNNNNNNNNNNnnNNnNNnNnN 清界行抹笔 bbox [16, 4478, 31, 4498] 24A9
- 008:81:13 需钉子：对位串错(pair) NNNNNNNNNNNNNnnNNNNNNNNNn 25A9
- 008:86:10 需钉子：对位串错(pair) nNNNNNNNNNnNnNnNnNNnnNNNN 15A9 17A9
- 008:91:3 cv丢笔：清界行抹笔 bbox [43, 3040, 57, 3184] 对位串错(pair,page) nnNn 2A6 1aA6
- 008:93:12 需钉子：格高对整页 列×1.357  本页格高 143px 1Fend
- 008:96:1 cv丢笔：对位串错(pair) NNNNNNNNnNnNnnnNnN 夹注半格宽 9a×0.63 10a×0.6 11a×0.6 12a×0.6 13a×0.6 本册半格宽 120px 清界行抹笔 bbox [172, 2323, 186, 2368
- 008:101:12 需钉子：对位串错(pair) NNNNNNNNNNNNNnNNnNNNNNnnn 23A9 25A9
- 008:107:3 cv丢笔：夹注半格宽 1a×0.51 本册半格宽 120px 1a字框外丢墨 墨 1415px bbox [150, 57, 178, 166] 1a字框外丢墨 墨 2389px bbox [185, 30, 232, 158] 漏切mid[150,
- 008:107:11 需钉子：字块过高×1.37 20 字块高 192px 格高 140px 20FOR
- 008:108:10 cv丢笔：清界行抹笔 bbox [209, 4472, 222, 4492] 对位串错(pair,page) NNNnNNNnNNNNNNnNNnnNNnnNN
- 008:109:2 需钉子：对位串错(pair) NnNnnnNnnNNNNNNNNnNNNNNNN 2A9 4A9 5A6 6A9 8A9 9A6
- 008:110:1 cv丢笔：清界行抹笔 bbox [15, 4636, 28, 4662] 对位串错(pair,page) NNNNNNNnnnn 22A6 24A6 25A6
- 008:110:3 需钉子：字内落缝 22|23 缝 0px，-96px 处有 51px 宽缝（线挪到页 y≈4646／列图 3935） 24JZFLAT 对位串错(pair,page) NNNnnnn 22A6 23A9 24A6 25A6
- 008:112:10 需钉子：对位串错(pair) NNNNNNNnnnnNNNNNNNNNNNNNN 8A9 9A9 10A9 11A9
- 008:113:11 需钉子：对位串错(pair) NnNNNNNNNNNNNNNNNNNNNNNnn 24A9 25A9
- 008:119:7 需钉子：字内落缝 1|2 缝 0px，+40px 处有 21px 宽缝（线挪到页 y≈1047／列图 309） 2FOR 8JZFLAT 对位串错(pair,page) nnNNNNNnNNNNNNNNNNnNNNNNN 1A6 2A6 8A6
- 008:131:13 需钉子：对位串错(pair) NNNNNNNNNNNNNNNNNNNNNNnNnNnn 13FOR 14FOR 18bA6 19bA9 20bA6 21aA6
- 008:134:1 需钉子：对位串错(pair) nNnnNNn 15A9 17A9 21A9
- 008:150:4 需钉子：对位串错(pair) nnnNnNnNNnNn 1aA6 1bA9 2aA6 3aA6 4aA6 6aA6 7aA9
- 008:156:1 需钉子：对位串错(pair) NNNNNNNNNnNNNnnNNNNNNN 11A9 1aA9 1bA9
- 008:158:1 需钉子：对位串错(pair) nnNnnNnnnNnnNNNnnnNnnnnnNNNnNNNNnN 劈字中 18|19 切割量 1075px 格高对整页 列×0.732 7×0.57 34×0.37 本页格高 179px 字块过高×1.4 19 字
- 008:158:2 cv丢笔：清界行抹笔 bbox [214, 3370, 228, 3445] 21bFpatch 20aA6 21aA6 22aA6 23aA6
- 008:159:13 cv丢笔：清界行抹笔 bbox [39, 4449, 61, 4546] 清界行抹笔 bbox [45, 4321, 61, 4368] 清界行抹笔 bbox [43, 4022, 61, 4184]
- 008:160:11 cv丢笔：清界行抹笔 bbox [208, 2136, 223, 2160] 2Fpatch
- 008:161:6 cv丢笔：对位串错(pair) NnnNnNnNNnNnNnNnNNNn 夹注半格宽 2a×0.63 2ab 差0.35 本册半格宽 120px 5a字框外丢墨 墨 1260px bbox [41, 988, 64, 1121] 清界行抹笔 bbox
- 008:161:7 需钉子：夹注半格宽 1b×1.67 2b×1.71 3b×1.7 4b×1.7 24b×1.48 1ab 差0.31 2ab 差0.34 3ab 差0.33 4ab 差0.33 本册半格宽 120px 1aFpatch 1JZN 2JZN 3JZN
- 008:167:2 需钉子：对位串错(pair) NNNNNNNNNnnNNNNNnNN
- 008:167:8 cv丢笔：清界行抹笔 bbox [16, 112, 34, 167]
- 008:169:9 需钉子：格高对整页 列×1.0 23×1.51 本页格高 180px 22Lv 23Lv 24Lv 对位串错(pair,page) nnnN 22A5 23A5 24A5

## 格几何没变（新冒出的结构列，但格子与旧包一样：对位／放行／参校本变了，不挡）

- 008:4:9 需钉子
- 008:42:2 需钉子
- 008:61:3 需钉子
- 008:99:3 需钉子
- 008:100:9 需钉子
- 008:113:12 需钉子
- 008:115:10 需钉子
- 008:117:1 需钉子
- 008:123:12 需钉子
- 008:124:5 需钉子
- 008:155:5 需钉子

## 已知（旧包同页降级）：对位串错回退，旧包本列已是 pair 或同页 ≥3 列被降成提示，不挡

- 008:16:3 旧包本列已是 pair：对位串错(pair) NNNNnNNNNNNNNNNNNNNNNNNnn
- 008:17:6 旧包本列已是 pair：对位串错(pair) NNNNnNNNNNNNNNNNNNnnNNNNN 22FOR
- 008:27:2 旧包本列已是 pair：对位串错(pair) NNNNNNNNNNNnNNNnnNNNNNNNN
- 008:33:5 旧包同页降级：对位串错(pair) NNNNNNNNnNNNNnnNNNNNNNNNN
- 008:59:6 旧包本列已是 pair：对位串错(pair) NNNNNNNNNNNNnNNNNNNNNNNNNNNnn
- 008:73:12 旧包本列已是 pair：对位串错(pair) NNNNnNNNNNNNNNNNNNNnNNNnn 25Fend
- 008:85:7 旧包同页降级：对位串错(pair) nnnNNNNNNNNNNNnNNNNNNNNN 1aFend 1bFend
- 008:88:12 旧包本列已是 pair：对位串错(pair) NNNNNNNNNNNNNNNNNNNNNNNNNNNnNnNNNNNNNNNNNnn
- 008:99:5 旧包同页降级：对位串错(pair) NNNNNNNNNnNNNNnnnNN
- 008:107:6 旧包本列已是 pair：对位串错(pair) NNNNNNNNnnNNNNNNNNNNNNNNn
- 008:115:4 旧包同页降级：对位串错(pair) NnNnNNNNNNNNNNNNNNNNNNnnN
- 008:118:3 旧包本列已是 pair：对位串错(pair) NNNNnNNNNNNNNNNNnnNNNNNNn
- 008:142:8 旧包本列已是 pair：对位串错(pair) NNNNNNnnNNNNNNNNNNNNNnNNN
- 008:147:13 旧包本列已是 pair：对位串错(pair) NNNNNNNNNNNnnNNNNnNNNNNNN

## 新页级错（一页 ≥4 列且过半是结构列，挡）

- 008:2
- 008:68

## 已知未清、未挂台账（不挡，请登记根因或钉住）

- 008:2:1 cv丢笔
- 008:2:2 需钉子
- 008:2:3 需钉子
- 008:2:4 cv丢笔
- 008:3:3 cv丢笔
- 008:3:4 cv丢笔
- 008:8:13 cv丢笔
- 008:15:12 需钉子
- 008:19:11 需钉子
- 008:20:13 需钉子
- 008:23:13 需钉子
- 008:25:12 需钉子
- 008:28:13 需钉子
- 008:34:1 cv丢笔
- 008:44:1 cv丢笔
- 008:44:2 cv丢笔
- 008:44:3 需钉子
- 008:46:11 需钉子
- 008:46:12 cv丢笔
- 008:52:12 cv丢笔
- 008:58:9 需钉子
- 008:62:13 cv丢笔
- 008:67:10 需钉子
- 008:68:3 需钉子
- 008:69:1 cv丢笔
- 008:69:2 cv丢笔
- 008:69:3 cv丢笔
- 008:86:1 需钉子
- 008:87:1 cv丢笔
- 008:88:11 cv丢笔
- 008:91:1 cv丢笔
- 008:91:2 cv丢笔
- 008:94:12 需钉子
- 008:108:11 cv丢笔
- 008:108:12 cv丢笔
- 008:109:1 cv丢笔
- 008:109:11 需钉子
- 008:110:2 cv丢笔
- 008:119:8 cv丢笔
- 008:119:9 cv丢笔
- 008:120:4 需钉子
- 008:124:3 需钉子
- 008:132:2 需钉子
- 008:133:13 需钉子
- 008:137:1 cv丢笔
- 008:137:13 cv丢笔
- 008:138:11 cv丢笔
- 008:138:12 cv丢笔
- 008:138:13 cv丢笔
- 008:141:10 需钉子
- 008:147:4 cv丢笔
- 008:149:10 需钉子
- 008:151:12 需钉子
- 008:156:2 cv丢笔
- 008:156:3 cv丢笔
- 008:157:3 cv丢笔
- 008:162:4 需钉子
- 008:162:6 cv丢笔
- 008:165:2 cv丢笔
- 008:165:3 cv丢笔
- 008:166:11 需钉子
- 008:169:10 需钉子
- 008:169:11 需钉子
