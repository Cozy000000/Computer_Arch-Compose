# Problem Set 2: ISA, Datapath, and Pipeline

1. 手工编码 `add x5, x6, x7` 与 `addi x5, x6, -12`。
2. 解码 `0x007302B3` 的 opcode、register fields 和操作。
3. 写 RV32I 循环计算 16 个 word 的和，并标注每条依赖。
4. 为 `lw`、`sw`、`beq` 写出单周期 control signals。
5. 假设 instruction memory 200 ps、register file read 100 ps、ALU 150 ps、data memory
   250 ps、mux 30 ps，估算 `lw` critical path。
6. 对序列 `lw x3,0(x1); add x4,x3,x2; sub x5,x4,x6` 绘制五级 pipeline table。
7. 指明上题所有 forwarding 与 stalls。
8. branch frequency 18%、mispredict rate 7%、penalty 14 cycles，计算 CPI contribution。
9. 理想 CPI=1、load-use stall=0.12、branch stall=0.20、memory stall=0.35，优化 branch
   完全消除其 stall，求 speedup。
10. 解释为什么更深 pipeline 可能提高频率但降低总性能。

