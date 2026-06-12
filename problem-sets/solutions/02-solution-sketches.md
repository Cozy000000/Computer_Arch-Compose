# Problem Set 2: Solution Sketches

1. 按 R/I field 位置填入并用十六进制复核；不要直接查最终编码。
2. `opcode=0x33`，按 fields 解码为 `add x5,x6,x7`。
3. 每次迭代包含 load、sum dependency、pointer/index update 与 branch。
4. 从指令语义逐步推导 RegWrite、MemRead/Write、ALUSrc、ALUOp、WB 与 NextPC。
5. 将 `lw` 实际经过的组件延迟相加；不能把未经过的 branch path 加入。
6. `lw` 与 dependent `add` 之间插入一个 bubble，后续依次推迟。
7. load-use 需要 stall；load 数据随后从 MEM/WB forwarding；第二依赖可 forwarding。
8. `0.18 × 0.07 × 14 = 0.1764 CPI`。
9. 原 CPI `1.67`，新 CPI `1.47`，speedup `1.67/1.47`。
10. 更深 pipeline 增加 register overhead、hazard/branch penalty，并可能不能显著缩短最长级。

