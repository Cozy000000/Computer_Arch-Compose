# 2. Assembly and Instruction Set Architecture

## Core Question

软件和处理器之间最低层、仍可稳定编程的合同是什么？

ISA 规定可见状态与改变状态的指令语义，通常包括寄存器、地址空间、指令编码、
异常和内存行为。ISA 不规定流水线级数、缓存大小或是否乱序执行。

## From C to Executable

```text
C source -> compiler -> assembly -> assembler -> object
         -> linker -> executable -> loader -> process
```

用这些命令观察阶段产物：

```bash
gcc -O2 -c example.c -o example.o
objdump -d -Mintel example.o
readelf -h -S -s example.o
nm example.o
```

编译器优化的是“可观察行为”，不是保留源代码形状。未定义行为会破坏这种推理基础。

## x86-64 as the Machine We Measure

当前机器执行 x86-64。重点不是记住所有指令，而是识别：

- registers carry values and addresses；
- load/store move data across the memory boundary；
- arithmetic creates dependency chains；
- compare and branch create control flow；
- calling convention lets separately compiled functions cooperate。

System V ABI 常用参数寄存器依次为 `rdi, rsi, rdx, rcx, r8, r9`，返回值通常在 `rax`。

## RV32I as the Machine We Build

RV32I 有 32 个 32-bit 整数寄存器；`x0` 永远为零。基础指令固定为 32 bits，适合清晰
地学习 decode、datapath 和 control。

### Instruction Formats

- R-type：寄存器到寄存器运算。
- I-type：立即数运算、load、`jalr`。
- S-type：store。
- B-type：conditional branch。
- U-type：高位立即数。
- J-type：`jal`。

### Representative Semantics

```text
add rd, rs1, rs2   : x[rd] = x[rs1] + x[rs2]
lw rd, imm(rs1)    : x[rd] = M32[x[rs1] + sext(imm)]
sw rs2, imm(rs1)   : M32[x[rs1] + sext(imm)] = x[rs2]
beq rs1, rs2, off  : PC = equal ? PC + sext(off) : PC + 4
jal rd, off        : x[rd] = PC + 4; PC = PC + sext(off)
```

除非明确要求，写 `x0` 的结果被丢弃。所有状态更新都应按 32-bit 截断。

## Calling Convention

ABI 是建立在 ISA 之上的软件协议。它规定哪些寄存器由 caller/callee 保存、参数如何
传递、栈如何对齐。递归不是新硬件功能，而是调用协议和内存共同实现的结果。

## Self Check

1. ISA 与 microarchitecture 的边界在哪里？
2. 为什么 RV32I 的 branch immediate 编码看起来“不连续”？
3. `jal x1, offset` 同时改变哪些可见状态？
4. 为什么 calling convention 不是某条指令的语义？

## Build / Measure / Explain

- Build: RV32I emulator。
- Measure: 用 `objdump` 比较 x86-64 的 `-O0` 与 `-O2`。
- Explain: 用依赖图描述一段汇编，而不是逐字翻译 mnemonic。

