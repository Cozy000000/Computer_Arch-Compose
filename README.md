# Computer Architecture: Build It, Measure It, Explain It

这是一门为当前双路 Xeon 服务器定制的 45 天计算机组成与体系结构课程。课程以
Stanford 系统课程的训练方式为参照，但所有教材、实验和作业均为原创。

课程不要求你记住一堆孤立结论。每个核心概念都要完成三个动作：

1. **Build It**：使用 RV32I、Python 和 Verilog 构建可执行模型。
2. **Measure It**：在真实 Xeon 服务器上进行可复现实验。
3. **Explain It**：用机制、数据和定量模型解释结果。

## Start Here

```bash
make doctor
make lesson DAY=1
make check DAY=1
```

每天投入 3--4 小时：

| 环节 | 时间 | 输出 |
|---|---:|---|
| 阅读与推导 | 60 分钟 | 带问题的阅读笔记 |
| Problem Set | 45 分钟 | 不查资料完成的答案 |
| 实验或项目 | 90 分钟 | 可运行代码与数据 |
| 主动回忆 | 30 分钟 | `reports/learning-log.md` |

完整日程见 [course/45-day-calendar.md](course/45-day-calendar.md)，评分规则见
[course/grading-rubric.md](course/grading-rubric.md)。

## Course Map

| 阶段 | 天数 | 你将回答的问题 | 主要产出 |
|---|---:|---|---|
| 程序到机器 | 1--7 | C 程序怎样成为处理器行为？ | Memory Detective |
| ISA 到 CPU | 8--17 | CPU 怎样执行一条 RV32I 指令？ | RV32I Emulator |
| 流水线 | 18--26 | 为什么真实处理器能并行执行指令？ | Pipeline Model |
| 存储层次 | 27--34 | 为什么内存访问位置决定性能？ | Cache Archaeology |
| 多核与 NUMA | 35--40 | 为什么增加核心有时更慢？ | Machine Labs |
| 综合答辩 | 41--45 | 能否用证据解释整个系统？ | Architecture Dossier |

## Repository

- `textbook/`：主教材。每章从核心问题开始，以实验和自测结束。
- `problem-sets/`：定量推导题，不用实验替代理论。
- `labs/machine-labs/`：专门利用当前双路 Xeon 的实验。
- `assignments/`：五个大型作业说明。
- `projects/rv32i-emulator/`：可运行的 RV32I 参考模型和待完成扩展。
- `projects/rv32i-pipeline-cpu/`：五级流水线设计规格和 RTL 起点。
- `projects/architecture-dossier/`：最终研究型报告模板。
- `tools/`：机器检测、实验运行与自动评分工具。

## Evidence Standard

一份合格实验报告必须包含：

1. 实验前预测，以及预测依据。
2. 控制变量、机器环境和重复次数。
3. 原始数据与汇总统计，不只报告最快结果。
4. 对机制的解释，以及至少一个可能的替代解释。
5. 失败、异常或预测错误的复盘。

## Core Commands

```bash
make doctor             # 检查本机能力与工具
make lesson DAY=12      # 显示当天任务
make check DAY=12       # 当日完成条件
make test               # 运行仓库测试
make test-rv32i         # RV32I 模拟器测试
make benchmark LAB=cache
make benchmark LAB=numa
make benchmark LAB=false-sharing
make grade              # 输出自评表
```

## Tooling Note

当前机器已经具备 GCC、Python、GDB、Valgrind、`perf`、`taskset`、`numactl`
和 `lstopo`。Icarus Verilog、Verilator 与 RISC-V 交叉工具链由
`tools/doctor/install-tools.md` 给出安装方案；缺失这些工具不会阻止前半程学习。

