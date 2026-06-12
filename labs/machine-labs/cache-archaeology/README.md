# Cache Archaeology

benchmark 构建随机 pointer cycle，使下一地址依赖当前 load，从而抑制预取和
memory-level parallelism。观察 `ns_per_access` 随 working-set 增长的变化。

实验前画出预期曲线，并标出 48 KiB、1.25 MiB 和 48 MiB。实验后回答：

1. transition 是否与容量精确重合？
2. 为什么结果不仅包含 cache hit latency？
3. 如何修改实验测 cache line size 与 hardware prefetch？

