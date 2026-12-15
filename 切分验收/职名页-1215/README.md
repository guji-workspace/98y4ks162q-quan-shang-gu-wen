# 职名页（题署/官衔列）按职名切——试验记录（12-15，SGW，线程「修复职名页按职名切」）
对象：column-slots 登记的 83 列＋005:147:8（84 列，001–012 册；这类列是「賜進士出身…黃岡王毓藻校刊」34 字官衔长列，字距约 130–145px）。
cv bf290786（dev），pin 13，`--fresh --pages` 只跑这些页，存非 main 包（change 名 roster-A／B／C），任务 #26307–26354。
三臂（脚本见 脚本/）：
- A：`row_segment.roster_cols`（职名分支，纯几何、不定字数）。
- B：A＋`roster_em` 140（002、005 册）。
- C：现行做法，column-slots n=34（verdict）＋`slots_frame_period`，不点名 roster_cols。
对照：T8 盲标里 n=34 的列（marks/*.json），粗判=格数相等且常数平移后最大偏差<45px（cmp.py；盲标对其中几列自标「估计」，只作粗判）。
| 臂 | 格数=34 | 偏差<45px |
|---|---|---|
| A（17 列，10 册已取包） | 2/17 | 1/17（cmp_A.txt；字数 31–56 乱） |
| B（7 列） | 0/7 | 0/7（cmp_B.txt） |
| C（17 列） | 16/17 | 8/17（cmp_C.txt） |
叠线图（图/，002:167:10；红=产物线，蓝=盲标线，右上原点列图，页 x 用 W−x）：C 的线与盲标多在 20px 内；A 多出线、字数不对。
结论：
1. `roster_cols` 是纯几何的不定字数切法，对这类粘连密排的官衔长列不可用。
2. `roster_ref_corpus`（按整理本字数重切）只有 wenben 套书的 roster_segment 实现了 `refit_column`／`page_ref_lines`（史記、汉书文渊阁），本书走 keben 实现，书层开不了，要 CV 加。
3. 现行 C 做法格数对，剩余偏差在「一、二、品」等扁字比别字短，等距格高放不准：缺「按字形宽度分配格高」的能力（交 CV2）。
未做：seg check／gate 留证——只跑了坏列页，没有整册包，没法出有意义的 check／gate；整册重跑需先和「进中心库／R2」线对齐，书层 yaml 本次没有动，column-slots verdict 也没有撤。
