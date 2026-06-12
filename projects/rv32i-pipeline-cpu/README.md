# RV32I Five-Stage Pipeline Project

本项目由两个层次组成：

1. `model.py`：可运行的 cycle-level timing model，用于学习 hazard decisions。
2. `rtl/`：Verilog 基础组件和 CPU 接口，课程中逐步完成。

```bash
make test-pipeline
python3 projects/rv32i-pipeline-cpu/model.py
```

## Required Behavior

- IF / ID / EX / MEM / WB 五级。
- ALU result 从 EX/MEM 与 MEM/WB forwarding。
- load-use dependency 插入一个 bubble，并冻结 IF/ID。
- taken branch 在 EX 确定，flush younger instructions。
- `x0` 不产生 dependency。

每个 RTL retirement event 最终应包含：

```text
valid, pc, instruction, rd, rd_value, memory_address, memory_value
```

这使 RTL 可与 `projects/rv32i-emulator/` 做 differential testing。

## Milestones

1. 通过 ALU 与 register file tests。
2. 实现无 hazard 的流水线。
3. 添加 forwarding。
4. 添加 load-use stall。
5. 添加 branch flush。
6. 输出 retirement trace，与 emulator 比较。

