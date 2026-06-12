# Midterm: 90 Minutes, Closed Notes

## Part A: Explain Precisely

1. 用不超过 120 字解释 ISA、pipeline 与 out-of-order execution 的关系。
2. 为什么单周期 CPU 的 CPI=1 不代表其性能优于五级流水线？
3. 为什么随机 linked-list traversal 难以被乱序执行和预取器隐藏？
4. 一次 `perf stat` 结果能证明什么，不能证明什么？

## Part B: Derive

5. 画出 `lw; add dependent; beq taken` 的五级 pipeline table，标注 stall/forward/flush。
6. 给定 branch 与 cache stall 参数，计算 CPI 和一次优化的 Amdahl speedup。
7. 为给定 cache 参数划分地址，并分析一段访问 trace 的 hit/miss。
8. 解码一条 RV32I branch，并写出 next-PC 计算。

## Part C: Design

9. 设计实验区分分支预测瓶颈与 memory latency 瓶颈。
10. 给出三条会使实验结论失效的 uncontrolled variables。

