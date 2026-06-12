# 6. Quantitative Performance

## Core Question

怎样把“感觉更快”转化为可复现、可归因的体系结构结论？

## Metrics

```text
IPC = retired instructions / cycles
CPI = cycles / retired instructions
Speedup = old time / new time
Efficiency(N) = speedup(N) / N
```

IPC 高不等于程序一定快：不同实现可能执行不同数量的指令。最终目标通常是固定工作量
的 elapsed time，同时用内部指标解释变化。

## Counter Interpretation

当前机器可用基础 `perf stat`：

```bash
perf stat -e cycles,instructions,branches,branch-misses,cache-references,cache-misses -- ./program
```

计数器提供相关证据，不自动提供因果关系。cache miss 与慢同时出现，可能是 cache miss
导致慢，也可能是更大工作量同时导致两者。实验设计必须改变一个因素来区分。

## Dependency and ILP

串行依赖链限制并行：

```c
x = f(x);
x = f(x);
x = f(x);
```

多个独立累加器给乱序核心更多 instruction-level parallelism。比较两者可观察吞吐与
依赖 latency 的区别。

## Branches

branch miss rate：

```text
branch-misses / branches
```

分支代价还取决于 pipeline depth、错误路径工作和前端恢复。比较分支程序时必须控制
数据访问与有效工作。

## Benchmark Design

- 防止编译器删除结果；
- 把初始化与计时区间分开；
- 使用足够工作量压过 timer noise；
- 检查汇编确认测到了预期代码；
- 固定 CPU，记录频率与系统负载；
- 报告分布，而不只报告均值。

## Self Check

1. CPI 从 1 降至 0.8、instruction count 增加 40%，频率不变，性能如何变化？
2. 为什么用 debug build 比较算法性能通常无效？
3. 如何证明一次优化是减少 branch misses，而非减少工作量？
4. 设计一个测量整数加法 latency 与 throughput 的实验。

## Build / Measure / Explain

- Build: OOO machine lab。
- Measure: cycles、instructions、IPC、branch misses。
- Explain: 提出至少一个替代解释，并设计下一实验排除它。

