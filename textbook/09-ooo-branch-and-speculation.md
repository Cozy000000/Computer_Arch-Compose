# 9. Out-of-Order Execution, Branches, and Speculation

## Core Question

真实 Xeon 如何在保留顺序程序语义的同时，每周期处理多条指令？

基础五级流水线遇到等待就停。乱序核心把指令拆为内部操作，只要 operands 和执行单元
可用，就允许较新的独立操作先执行。

## Key Mechanisms

- **rename**：把 architectural register 映射到 physical register，消除 WAR/WAW
  false dependencies；
- **scheduler / reservation stations**：等待 operands，选择 ready operations；
- **multiple execution units**：同周期执行不同或相同类型操作；
- **load/store queue**：管理 memory ordering 与依赖；
- **reorder buffer**：按程序顺序 retirement，维持 precise state。

RAW true dependency 无法通过 rename 消除。多个独立累加器比单一依赖链快，正是因为
它们提供更多 ready operations。

## Branch Prediction

前端在 branch 确定前必须选择下一 PC。预测正确保持供应；预测错误则丢弃错误路径工作
并恢复状态。现代预测器利用历史相关性，但随机、数据依赖分支仍困难。

```text
branch CPI cost ~= branch frequency × miss rate × miss penalty
```

将 branch 改为 branchless 代码也有成本：可能增加指令、依赖或无用工作。

## Speculation Boundary

speculation 不应改变错误路径上的 architectural state，但可能改变 cache 等
microarchitectural state。这既是性能来源，也是侧信道安全问题的根源。

## Frontend and Backend

- frontend 提供 decoded operations；
- backend 调度执行并访问数据；
- retirement 提交可见结果。

低 IPC 可能源于 frontend supply、bad speculation、backend execution 或 memory。
当前系统的 `perf` 版本没有预配置 Top-Down metric group，因此本课程用针对性
microbenchmarks 和基础计数器逐步排除。

## Self Check

1. register renaming 消除哪些依赖，不能消除哪些？
2. 为什么乱序执行仍需要 in-order retirement？
3. branchless 一定更快吗？
4. 为什么 speculation 可被撤销，却仍可能留下 cache 影响？

## Build / Measure / Explain

- Build: dependent/independent chain 与 branch benchmark。
- Measure: IPC 与 branch miss rate。
- Explain: 把教学流水线中显式 stall 与 Xeon 的隐藏机制对应起来。

