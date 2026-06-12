# Assignment 2: RV32I Emulator

扩展 `projects/rv32i-emulator/`，使其可靠执行课程 RV32I 子集。

## Required ISA

`add sub and or xor slt addi andi ori xori lw sw beq bne jal jalr lui`

## Requirements

- `x0` 始终为零。
- arithmetic 结果截断到 32 bits。
- immediate 正确 sign extension。
- memory byte addressed、little endian、越界时明确失败。
- 每条指令可输出 PC、instruction、register write 和 memory write trace。
- 每种 instruction 至少一个 unit test；branch/jump 覆盖 taken 与 not-taken。

## Property Tests

- `decode(encode(instruction))` 保持字段语义。
- `add x, y` 与 32-bit 模加法一致。
- 执行 N 条非跳转指令后 PC 增加 `4N`。

## Defense Questions

1. 为什么 emulator 的实现结构与硬件 datapath 有相似之处？
2. ISA state 与 emulator 内部 Python state 的边界是什么？
3. 如何证明一次 branch 更新不会同时使用错误 PC？

