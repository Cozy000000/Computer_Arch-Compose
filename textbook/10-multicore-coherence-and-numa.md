# 10. Multicore, Coherence, and NUMA

## Core Question

为什么 64 核服务器运行并行程序时，可能只得到很小加速，甚至变慢？

多核增加计算资源，也增加通信、同步、调度和共享层次的压力。当前机器有两个 socket，
每个 socket 32 核、共享 48 MiB L3 与本地约 1 TiB 内存。

## Scaling

Amdahl's Law 描述固定问题规模的 serial limit。实际扩展还受到：

- load imbalance；
- synchronization；
- memory bandwidth；
- cache coherence；
- NUMA placement；
- runtime overhead。

报告 speedup 时同时报告：

```text
speedup(N) = T1 / TN
efficiency(N) = speedup(N) / N
```

## Cache Coherence

每核 private cache 中可能存在同一地址副本。coherence protocol 维护单地址的写入传播
与写序列化。典型状态包括 Modified、Exclusive、Shared、Invalid。

### False Sharing

两个线程写不同变量，但变量位于同一 64-byte cache line。line ownership 在核心间来回
转移，导致性能严重下降。padding 改变布局即可改善，而算法有效工作完全不变。

## NUMA

Non-Uniform Memory Access 表示内存延迟和带宽取决于 CPU 与物理页面位置。当前机器：

- CPUs 0--31 属于 node 0；
- CPUs 32--63 属于 node 1；
- 本地 distance 10，远端 distance 20。

`taskset` 控制线程位置，`numactl --membind` 控制分配位置。first-touch 决定默认页面
归属，所以初始化策略是性能设计的一部分。

## Memory Consistency

coherence 关注单地址副本一致；consistency model 规定多地址操作的可见顺序。同步原语
不只是阻止编译器重排，也要求处理器提供适当 ordering。

## Self Check

1. 90% 可并行程序在无限核心上的最大 speedup？
2. false sharing 与 true sharing 的区别？
3. coherence 与 consistency 的区别？
4. 为什么串行初始化会破坏双 socket 扩展？

## Build / Measure / Explain

- Build: false-sharing 与 NUMA benchmark。
- Measure: 1--64 核 scaling、本地与远端 latency/bandwidth。
- Explain: 用 cache line ownership 和 page placement 支持结论。

