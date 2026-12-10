# Arena Lifetimes

把训练执行器导出的定时临时张量生命周期装入对齐内存池，交付可播放的静态偏移映射和峰值。

## Linux 运行

使用 Python **3.11.2**，仅依赖标准库。在仓库根目录执行以下命令。

```sh
python3 --version
python3 -m compileall -q arenalife
python3 -m arenalife.demo all
```

## Python 接口

```python
from arenalife import Lifetime, audit, plan
tensors = (Lifetime('a', 0, 2, 8, 4), Lifetime('b', 2, 4, 8, 4))
layout = plan(tensors)
assert audit(tensors, layout)
assert layout.placements[0].offset == layout.placements[1].offset
```

## 工作流

| 命令 | 验证内容 |
| --- | --- |
| `python3 -m arenalife.demo reuse` | 相接的半开生命周期复用空间 |
| `python3 -m arenalife.demo alignment` | 不同对齐和尺寸下分配最小可达偏移 |
| `python3 -m arenalife.demo budget` | 失败时区分最低真实占用与碎片 |
| `python3 -m arenalife.demo replay` | 用读取事件独立验证地址映射 |
| `python3 -m arenalife.demo compare` | 策略对照同时核对峰值和计算行程 |
| `python3 -m arenalife.demo groups` | 隔离不同内存池并比较全局占用 |

输入约束及模块索引见 [PROJECT_SPEC.md](PROJECT_SPEC.md)。

## 精确对齐内存布局

按固定的执行轨迹限制地址域和冲突边，支持固定地址、带权搬迁、容量二分及节点预算。

精确搜索的最坏复杂度为指数级，节点上限可能留下尚未判定的容量区间。

| 已验证工作流 | 行为 |
| --- | --- |
| `python3 -m arenalife.demo preserve_pinned` | 布局尽量复用并保持固定地址 |
| `python3 -m arenalife.demo relocate_weighted` | 按搬迁权重优化已有偏移 |
| `python3 -m arenalife.demo prove_capacity` | 证明最小可行容量 |
| `python3 -m arenalife.demo bound_layout_search` | 节点预算保留可审计容量区间 |
