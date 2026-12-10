# Arena Lifetimes 算法规格

输入每个临时张量的名称、半开存活区间、字节数、地址对齐和池名称。布局按池处理并使用候选槽策略，返回布局、未放置项及逻辑驻留下界。预算失败可能来自地址碎片或启发式顺序。回放只接受布局中在指定时刻存活且未越界的字节区间。

## 模块索引

| 模块 | 职责 |
| --- | --- |
| `arenalife/address.py` | 实现 `Placement` 对应的运算。 |
| `arenalife/alignment.py` | 实现 `align` 对应的运算。 |
| `arenalife/audit.py` | 实现 `audit` 对应的运算。 |
| `arenalife/capacity.py` | 实现 `capacities` 对应的运算。 |
| `arenalife/choose.py` | 实现 `compare` 对应的运算。 |
| `arenalife/conflicts.py` | 实现 `interfere`、`collision` 对应的运算。 |
| `arenalife/events.py` | 实现 `Access` 对应的运算。 |
| `arenalife/footprint.py` | 实现 `footprints` 对应的运算。 |
| `arenalife/fragmentation.py` | 实现 `gaps` 对应的运算。 |
| `arenalife/grouping.py` | 实现 `by_pool` 对应的运算。 |
| `arenalife/lifetime.py` | 实现 `Lifetime` 对应的运算。 |
| `arenalife/lower_bound.py` | 实现 `bounds` 对应的运算。 |
| `arenalife/neighbors.py` | 实现 `neighbors` 对应的运算。 |
| `arenalife/occupied.py` | 实现 `occupied` 对应的运算。 |
| `arenalife/outcome.py` | 实现 `Plan` 对应的运算。 |
| `arenalife/overlap.py` | 实现 `overlap` 对应的运算。 |
| `arenalife/peak.py` | 实现 `joint_peak` 对应的运算。 |
| `arenalife/pick.py` | 实现 `select` 对应的运算。 |
| `arenalife/planner.py` | 实现 `plan` 对应的运算。 |
| `arenalife/replay.py` | 实现 `replay` 对应的运算。 |
| `arenalife/reshape.py` | 实现 `retime` 对应的运算。 |
| `arenalife/revision.py` | 实现 `movement` 对应的运算。 |
| `arenalife/schedule.py` | 实现 `order` 对应的运算。 |
| `arenalife/slack.py` | 实现 `slack` 对应的运算。 |
| `arenalife/slots.py` | 实现 `candidates` 对应的运算。 |
| `arenalife/summary.py` | 实现 `summary` 对应的运算。 |
| `arenalife/sweep.py` | 实现 `demand` 对应的运算。 |
| `arenalife/trace.py` | 实现 `trace` 对应的运算。 |
| `arenalife/trial.py` | 实现 `place` 对应的运算。 |
| `arenalife/visibility.py` | 实现 `active` 对应的运算。 |
