# 4. Datapath and Control

## Core Question

一条指令如何从 bit pattern 变成有组织的状态变化？

数据通路运送和变换值；控制器根据指令编码决定数据通路如何连接。设计时先写指令
语义，再找完成语义所需的数据流，最后产生控制信号。

## Architectural State

基础 RV32I 教学 CPU 的可见状态：

- program counter；
- 32 integer registers；
- byte-addressed memory。

执行一条指令可视为从旧 state 到新 state 的原子转换。单周期 CPU 用一个长周期完成
这个转换。

## Shared Datapath Components

- PC register 与 `PC + 4` adder；
- instruction memory；
- decoder 与 immediate generator；
- 2-read/1-write register file；
- ALU；
- data memory；
- writeback mux；
- next-PC mux。

复用组件减少硬件，但需要 mux 和 control。新增 mux 也会增加延迟与验证复杂度。

## Deriving Control

以 `lw rd, imm(rs1)` 为例：

1. 读取 `rs1`。
2. sign-extend I-immediate。
3. ALU 相加得到地址。
4. 读取 data memory。
5. 选择 memory data 写回 `rd`。
6. PC 更新为 `PC + 4`。

因此需要类似控制：

```text
ALUSrc=imm, ALUOp=add, MemRead=1, MemWrite=0,
RegWrite=1, WritebackSel=memory, NextPC=pc+4
```

控制表必须为每类合法指令定义所有有意义信号；非法指令不得静默写坏状态。

## Correctness Strategy

不要一开始运行大型程序。按层验证：

1. ALU 与 immediate generator；
2. register file 的读写与 `x0`；
3. 单条算术指令；
4. load/store；
5. branch/jump；
6. 多指令程序。

参考模型与 DUT 在每次 architectural state update 后比较，称为 differential testing。

## Self Check

1. 为什么 `sw` 不需要 register writeback？
2. branch 和 `jal` 对 next PC 的来源有什么不同？
3. 单周期设计中为什么 CPI 近似 1，却不一定快？
4. 设计非法 opcode 的安全行为。

## Build / Measure / Explain

- Build: 单周期 RV32I 数据通路或其软件模型。
- Measure: 统计不同指令类别所需组件与关键路径。
- Explain: 从语义逐步推导控制，而不是背控制表。

