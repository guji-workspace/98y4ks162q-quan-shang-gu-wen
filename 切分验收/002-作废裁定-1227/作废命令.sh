# 同意 002 重跑后执行（GM2 17:43Z 口径：只撤原行，不连 ~u）。ids.txt＝371 个事件 id（366 格；5 格有 AI 冷批＋H-g2 机器两条）
# 1) 演练（不带 --apply），核对 371 条；超 100 先取 --confirm-bulk 令牌
python -m guji_manager.datastore.ruling_void --ws 98y4ks162q --kind confirm --ids-file ids.txt --by SGW --reason "002 首次建账前作废按格号记的无框无u旧 AI／机器裁定（重跑会按格号读入，GM2 12-27）"
# 2) 对上后加 --apply [--confirm-bulk <令牌>]；之后 guji decision pull 98y4ks162q --full，重数读入应为 0
