# 交接：replace_align 桶「参校 vs 机器 二选一」两读盲读放行（T30 第二轮）

对象：pin 8 整册重跑包里，char_decide 未入库、且 align_ref 给出 `replace`（参校字≠机器字）的格。
002 已试做：桶 828 格 → 两读一致 305 → 过 release_gate 301 格，抽 30 格 0 错。清单见 `放行-replace桶-002-两读一致.json`。
分册：001、003 原线程；004–006、007–009、010–012 新线程。脚本在 `tools/`（原在 /home/user/work，容器重置会丢）。

## 0 环境（不打印令牌）
```
export PATH=/opt/guji-venv/bin:$PATH GUJI_CV_ROOT=/home/user/open-guji-cv GUJI_WORKSPACE=$PWD   # cwd=书仓
# 只读取包：GUJI_DATA_TOKEN=$GUJI_DATA_TOKEN_READ ；JOBSDB_TOKEN 从 guji-dev-secret gsecrets.py export 取，不打印
```
需 add_repo：open-guji/guji-agent、open-guji-core 的 guji-manager/open-guji-cv 已在 /home/user，guji-dev-secret（用户已允许）。

## 1 取桶
```
guji products -w . pack list <vol>                       # 取 pin 8 整册重跑的 label（任务 #23703–#23712）
guji products -w . pack fetch <vol> --label <label> --to /tmp/prodN --steps glyph_match,seed_admit,cell_shrink,align_ref,char_decide
# fetch 会嵌套成 /tmp/prodN/<vol>/<vol>，mv 压平成 /tmp/prodN/<vol>/
python tools/bucket_rep.py /tmp/prodN /tmp/rep.tsv       # 列：key、机器字、参校字、doubts、是否在近形组
```
bucket_rep 已排除：已入库格、子格（key 末尾带字母）。**还要自己再剔**：
- 近形组（`/home/user/open-guji-cv/config/near_groups/v2.json` 的 `groups[*].chars`）里机器字与参校字同组的对；
- 风险字 王士土三二一匡不丕（后几册另有 少小帝五母毋於）、闕/一/二/字；
- 非正文页（`目录/正文页范围.json`：001 44–175，002 2–167，003 2–147，004 16–165，005 2–163，006 2–164，007 2–174，008 2–169，009 2–164，010 2–178，011 2–161，012 21–178）；
- 异体对（曰日、廉亷、梁、眞真、貌等）属「刻形字」政策，不在本轮放行，留给 GM4。

## 2 切格图与拼图
```
ln -sfn /tmp/prodN products; python tools/crop_cells.py . keys.txt /tmp/cropsVOL; rm -f products   # 重，加 timeout 110，分批
python tools/mkrep.py rows.tsv /tmp/cropsVOL /tmp/sheetsVOL <seed>
```
- 滤掉宽高比 >1.6 或 <0.42、高 <90px 的格（切错/残格）。
- mkrep 每张 30 格（6×5），行序按 seed 打乱，每格 A/B 两个选项（机器字、参校字）顺序随机，**图上不标哪个是机器字**；idx.json 记 `{sheet:[(key,机器,参校,[A选项,B选项])]}`。

## 3 两读（打乱换位）
- 第一读：看拼图逐格选 A/B（或「都不像/看不清」）。**记录选中的字，不记字母**（字母记账易错位，002 踩过）。
- 第二读：换 seed 重出拼图（行序和 A/B 位置都重新随机），独立再选一遍；与第一读比较。
- 只留两读选中字一致且清晰的格。不一致、看不清、选项对不上的一律弃。002：一读 314 → 二读一致 305。
- 另一路模型批量盲读花钱，暂不用。

## 4 release_gate
```
from guji_manager import collect   # 具体导入照 004 以前已用的写法
collect.release_gate(ch, machine, ref, {'conf':'high','ab':[c,c],'conf_ab':['high','high']}, pairs, groups={})
```
B 档：选中字等于机器字或参校字即过。通过才放行；风险字再剔一遍。

## 5 清单与事件批
- 清单提交到书仓：`经验/T30-1210/放行-replace桶-<vol>-两读一致.json`，条目 `[key, 选中字, 机器字, 参校字]`；README 加一小节写数字（桶/一读/二读/放行/抽查）。
- 事件批名：`T30-ai-1210-rp-<vol>`，写 `~/.guji-data/main/98y4ks162q/feedback/events/<batch>.jsonl`，每行：
```
{"actor":"model","batch":B,"id":"evt_B_000001","kind":"confirm","payload":{"by":"claude-sgw","channel":"llm","level":"ai","model":"claude","shape":CHAR,"v":"confirm","note":NOTE},"reviewer":null,"seq":1,"source_format":null,"target":{"anchor":null,"book":VOL,"col":N,"key":"VOL:page:col:slot","page":N,"slot":N,"step":"char_decide","unit":"cell"},"ts":"..."}
```
不写 payload.source。
- 推送（**一条命令一步，不合并**）：`GUJI_ACTOR="<线程名>" guji db push --only feedback/events/<batch>.jsonl`，再 `guji events route <batch>`（glyphdb_admit 显示 no_products 无妨）。用会话自带的 GUJI_DATA_TOKEN，别换成只读令牌。本机权限层曾拦下 r2 与 rp-002 的推送，**被拦不绕**：事件留本地，清单入库，向 Book（`python3 process/send.py Book`）与总管报被拦的原命令与原因。

## 6 抽 30 格核
放行清单随机抽 30 格，对着切格图逐格核对所选字；有错整册退回重审。002 为 0 错。再整册汇总：桶数 → 一读 → 二读 → 放行 → 抽查错数，报总管。
