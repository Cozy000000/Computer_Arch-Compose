# Assignment 3: Pipeline + Performance Detective

## Part A: Pipeline Model

扩展 pipeline cycle model，输出每周期 IF/ID/EX/MEM/WB 状态，并正确处理：

- EX/MEM 与 MEM/WB forwarding；
- load-use stall；
- taken branch flush。

为每类 hazard 编写最小测试，并与顺序 RV32I emulator 最终状态比较。

## Part B: Xeon Performance Detective

运行 `make benchmark LAB=ooo`，比较：

- 单依赖链和四条独立链；
- 可预测与不可预测 branch；
- `-O0`、`-O3`、`-O3 -march=native`。

报告 cycles、instructions、IPC、branch miss rate，并检查 disassembly。

## Required Argument

用一页文字说明：五级 RV32I 模型能解释 Xeon 的哪些现象？哪些现象必须依赖 rename、
out-of-order、speculation 或 SIMD 才能解释？

