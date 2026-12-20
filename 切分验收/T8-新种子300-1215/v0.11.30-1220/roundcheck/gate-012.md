# 切分不回退闸：cv0.11.30-c--g13-job29194-a2 对 cv0.10.40-c--g1-job23250-a2

- 结论：**不能标 main**（回退 22 列、新页级错 1 页）
- 格几何没变、不算回退 10 列
- 对位串错回退但旧包已降级（已知，不挡）15 列：本列旧包已是 pair 11、旧包同页降级 4
- 已知未清（旧包就有）46 列，没带台账、没比根因（要比加 --ledger <台账> --book <书名>；台账只影响登记，不影响挡不挡）；本包修好 236 列
- 剩下结构列按根因：（未登记） 93
- 切分未定清单 `切分未定.tsv`（93 列）：下游跳过这些列或先当待审

## 回退（新包冒出来的结构列，挡）

- 012:21:4 cv丢笔：清界行抹笔 bbox [210, 4124, 226, 4159] 清界行抹笔 bbox [212, 4053, 231, 4123] 清界行抹笔 bbox [211, 4016, 226, 4050] 23Lv 24Lv 24FOR 25
- 012:22:13 需钉子：对位串错(pair) NNnNNNNNNNNNNnn 6bFpatch 9aA6 9bA9
- 012:30:6 需钉子：对位串错(pair) NNNNNNNNNNNnNNNnnN 11aA9 13aA9
- 012:35:1 需钉子：对位串错(pair) nNnnNNNNNNNNNNNNNNNnNNNN 1aFend 1aA6 2aA6
- 012:37:1 cv丢笔：清界行抹笔 bbox [241, 904, 256, 927]
- 012:67:13 cv丢笔：夹注半格宽 1b×0.68 2b×0.64 3b×0.59 4b×0.65 5b×0.66 6b×0.69 7b×0.64 本册半格宽 118px 清界行抹笔 bbox [14, 873, 29, 935] 3JZN 1bA6 3bA6 4
- 012:81:2 需钉子：对位串错(pair) nNnnNNn 15A9 17A9 21A9
- 012:82:2 需钉子：对位串错(pair) NNNNNnnnNn 1Lv 4Fpatch 6Lv 6FOR 7A9 8A9 10A9
- 012:85:2 需钉子：对位串错(pair) NNNNNNNNNnnnnNNNNNNNNNNNN 2FOR 10A9 11A9 12A9
- 012:86:3 需钉子：对位串错(pair) NNNNNNNNNNNNNNNNNnnnNNNNN 18A9 19A9 20A9
- 012:94:2 需钉子：对位串错(pair) NNNNNNNNNNNNNNNNnnnnNnnNN 20FOR 17A9 18A9 19A9 20A9
- 012:95:10 需钉子：对位串错(pair) NNNNNNNNNNNNNNnNNnNNNNNNNNnn 16aFpatch 18bA9
- 012:134:1 cv丢笔：25字框外丢墨 墨 959px bbox [32, 4645, 48, 4823]
- 012:134:11 需钉子：对位串错(pair) NNNNNNNNNNNNNNNNNNNNNnnnn 22A9 23A9 24A6 25A9
- 012:155:2 需钉子：对位串错(pair) nnnnNNNNNNNNNNNNNNNNnNNNNN 25aLv 2A9
- 012:159:8 需钉子：对位串错(pair) NNNNNNNNNnNnnNnNnNNNNNNNN 12A9 13A9 15A9
- 012:160:13 需钉子：字块过高×1.35 1 字块高 188px 格高 139px
- 012:161:9 需钉子：对位串错(pair) NNnNNNNNNNNNNNnNNNNNNNNnn 24A9 25A9
- 012:168:11 需钉子：对位串错(pair) NNNNNNNNNNNNNnNnNNNNNNNNNNNNNNnNNNnnnN 14bA9 22aA6 24aA6 25aA9
- 012:170:10 cv丢笔：清界行抹笔 bbox [206, 4564, 225, 4588] 清界行抹笔 bbox [202, 4374, 222, 4541]
- 012:173:13 需钉子：对位串错(pair) NNnNNNNNNNNNNNNNNNNNNNnnn 23A9
- 012:175:1 需钉子：对位串错(pair) nNNNNNNnNNNNNNNNnNnnNNNNN 1A9 19A9 20A9

## 格几何没变（新冒出的结构列，但格子与旧包一样：对位／放行／参校本变了，不挡）

- 012:27:13 需钉子
- 012:29:2 需钉子
- 012:34:12 需钉子
- 012:62:9 需钉子
- 012:62:10 需钉子
- 012:63:10 需钉子
- 012:152:5 需钉子
- 012:154:10 需钉子
- 012:161:10 需钉子
- 012:164:6 需钉子

## 已知（旧包同页降级）：对位串错回退，旧包本列已是 pair 或同页 ≥3 列被降成提示，不挡

- 012:22:10 旧包同页降级：对位串错(pair) nNNNNNNNnnNNNNNNNNNNNNNNn
- 012:26:6 旧包本列已是 pair：对位串错(pair) nnNNNNnNNNNNNNNNNNNNNNNNN
- 012:47:2 旧包同页降级：对位串错(pair) NNNNNNNNNNNNNNNNNnNNNNNNNnNNNNNNnn 6aFpatch 7aFpatch 14bFpatch
- 012:65:10 旧包本列已是 pair：对位串错(pair) nnNNNNNNNNNNnNNNNNNNNNNNN
- 012:81:7 旧包本列已是 pair：对位串错(pair) NnNNNNNNNNNNNNNNNNnnNNNNN
- 012:89:7 旧包同页降级：对位串错(pair) NNNNNNNNNNnnNNNNNNNNNNNNn
- 012:92:2 旧包同页降级：对位串错(pair) NnnNNNNNNNNNNnNNNNN
- 012:104:11 旧包本列已是 pair：对位串错(pair) NNNNNNNnNNNNNNNNNNNNNnNNNNnnN
- 012:109:5 旧包本列已是 pair：对位串错(pair) NNNNNNNNNNNNnNNNNNnNNNNNnn 25aFend 25bFend
- 012:113:12 旧包本列已是 pair：对位串错(pair) NNNNNnnNNNNNNNNNNNNNNNNNn
- 012:128:10 旧包本列已是 pair：对位串错(pair) NNNNNNNNnnNNNNNNnNNNNNNNNNNNNN 5FOR
- 012:131:1 旧包本列已是 pair：对位串错(pair) NNNNNNnnn
- 012:131:8 旧包本列已是 pair：对位串错(pair) NNNNNNNNNNNNNnNNNNNNnnNNN 5FOR 劈字弱 4|5 切割量 1883px
- 012:155:1 旧包本列已是 pair：对位串错(pair) NNNNNNNnNNNNNNNNNNNNNNNnn 19FOR
- 012:159:13 旧包本列已是 pair：对位串错(pair) NNNNNnnNNNNNNnNNNN

## 新页级错（一页 ≥4 列且过半是结构列，挡）

- 012:38

## 已知未清、未挂台账（不挡，请登记根因或钉住）

- 012:21:2 需钉子
- 012:21:3 cv丢笔
- 012:26:8 需钉子
- 012:28:13 需钉子
- 012:32:12 需钉子
- 012:32:13 cv丢笔
- 012:38:1 cv丢笔
- 012:38:2 需钉子
- 012:38:3 cv丢笔
- 012:38:4 cv丢笔
- 012:39:2 需钉子
- 012:41:11 需钉子
- 012:41:13 需钉子
- 012:55:8 需钉子
- 012:58:1 需钉子
- 012:59:11 需钉子
- 012:66:7 cv丢笔
- 012:77:2 需钉子
- 012:79:3 需钉子
- 012:80:11 需钉子
- 012:80:13 需钉子
- 012:82:1 cv丢笔
- 012:92:4 需钉子
- 012:96:9 需钉子
- 012:101:2 需钉子
- 012:103:3 需钉子
- 012:103:6 需钉子
- 012:109:1 需钉子
- 012:110:3 需钉子
- 012:112:10 需钉子
- 012:115:1 cv丢笔
- 012:121:12 需钉子
- 012:127:4 cv丢笔
- 012:136:4 cv丢笔
- 012:137:1 cv丢笔
- 012:140:2 需钉子
- 012:140:10 需钉子
- 012:140:13 需钉子
- 012:141:2 需钉子
- 012:144:12 需钉子
- 012:146:2 cv丢笔
- 012:162:10 需钉子
- 012:162:13 需钉子
- 012:170:12 需钉子
- 012:178:11 需钉子
- 012:178:13 cv丢笔
