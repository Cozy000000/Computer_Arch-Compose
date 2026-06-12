# 0. How to Think Like a Computer Architect

## Core Question

当程序变慢或计算机行为异常时，怎样区分猜测、模型和事实？

计算机体系结构研究接口与权衡：软件希望得到简单、稳定的抽象；硬件通过缓存、
流水线、预测和并行隐藏复杂性。优秀的系统学生必须同时掌握两种视角：

- **抽象视角**：ISA、虚拟地址、顺序程序语义。
- **实现视角**：微操作、缓存行、乱序执行、物理内存与互连。

## The Evidence Loop

所有实验遵循：

```text
Question -> Model -> Prediction -> Controlled Experiment
         -> Measurement -> Mechanism-level Explanation -> New Question
```

例：问题“数组为什么比链表遍历快？”不能只用“缓存更友好”回答。应先建立模型：
数组连续，单次 cache miss 带来一整条 64-byte cache line；链表下一地址通常依赖当前
load，难以并行和预取。然后控制节点数量、布局、编译参数和 CPU 绑定，测量 cycles、
instructions、cache misses，最后判断数据是否支持模型。

## Three Quantitative Laws

### Performance Equation

```text
CPU time = Instruction count × CPI × Clock cycle time
```

这不是把所有性能问题压成一个数字，而是迫使你指出变化来自哪里。

### Amdahl's Law

若可优化比例为 `p`，该部分加速 `s` 倍：

```text
Speedup = 1 / ((1 - p) + p / s)
```

任何优化前都要问：它影响总执行时间的多大比例？

### Locality

过去访问过的数据和相邻数据更可能再次被访问。缓存、TLB、预取、页和 NUMA
策略都建立在局部性上。局部性不是程序必然拥有的性质，而是算法与布局共同产生的。

## Latency, Throughput, Utilization

- **Latency**：一个工作单元完成需要多久。
- **Throughput**：单位时间完成多少工作。
- **Utilization**：资源有多少时间在做有效工作。

流水线通常提高 throughput，不一定降低 latency。多核提高总 throughput，不一定降低
单线程 latency。报告性能时必须说明测量的是哪一个。

## Experimental Discipline

共享服务器上的一次时间测量几乎没有价值。至少控制：

- 输入与工作量；
- 编译器和 flags；
- CPU affinity 与 NUMA placement；
- warm-up、重复次数和统计量；
- 是否包含初始化、I/O 或分配；
- 同时运行的系统负载。

## Self Check

1. 为什么“优化后快了 20%”不是完整结论？
2. 一个程序 instructions 减少但时间增加，可能有哪些原因？
3. 为什么 microbenchmark 的结论不能自动推广到真实应用？
4. 设计实验区分“分支预测差”和“缓存 miss 多”。

## Build / Measure / Explain

- Build: 写一个可重复计时的最小程序。
- Measure: 使用 `perf stat` 同时观察时间、cycles、instructions。
- Explain: 说明 IPC 的变化能支持什么结论、不能支持什么结论。

