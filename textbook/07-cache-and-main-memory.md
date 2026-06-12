# 7. Cache and Main Memory

## Core Question

为什么两个执行相同数量运算的程序，性能可能相差一个数量级？

处理器计算速度与主存访问延迟之间存在巨大差距。缓存通过局部性保存近期和相邻数据，
让大部分访问命中更快、更小的存储层。

## Cache Addressing

对于容量 `C`、块大小 `B`、相联度 `E` 的 cache：

```text
sets = C / (B × E)
offset bits = log2(B)
index bits = log2(sets)
tag bits = address bits - index bits - offset bits
```

当前 Xeon 的 cache line 为 64 bytes。访问一个 `int` miss 后，硬件通常同时取回相邻
15 个 `int`，这解释了顺序遍历的空间局部性优势。

## Hit, Miss, and AMAT

```text
AMAT = hit time + miss rate × miss penalty
```

多级 hierarchy 应递归计算 miss penalty。低 miss rate 不自动代表性能好：命中延迟、
memory-level parallelism、预取和工作量同样重要。

## Miss Types

- compulsory：第一次访问该 block；
- capacity：工作集超过 cache 能容纳的范围；
- conflict：映射限制导致本可容纳的数据互相驱逐；
- coherence：其他核心的写入使本地副本失效。

## Policies

- direct mapped、set associative、fully associative；
- write-through 与 write-back；
- write-allocate 与 no-write-allocate；
- replacement policy；
- hardware/software prefetch。

每种策略都在 hit latency、miss rate、带宽、能耗与复杂度之间权衡。

## DRAM and Bandwidth

DRAM 访问存在 row、bank 与 channel 行为。单次 pointer chase 主要暴露 latency；
多个独立 stream 和多核访问能产生足够并发，逐渐接近 memory bandwidth 上限。

必须区分：

- latency-bound：下一操作等待前一访问；
- bandwidth-bound：大量独立请求耗尽数据传输能力；
- compute-bound：执行资源限制性能。

## Self Check

1. 32 KiB、64-byte line、8-way cache 有多少 sets？
2. 两级 cache 的 AMAT 如何计算？
3. 为什么 pointer chasing 适合测 latency？
4. 为什么增加线程可能提高带宽却不能降低单次 load latency？

## Build / Measure / Explain

- Build: Cache Archaeology benchmark。
- Measure: 工作集、stride 与随机顺序的 latency 曲线。
- Explain: 将 transition 与本机 48 KiB L1D、1.25 MiB L2、48 MiB L3 对照。

