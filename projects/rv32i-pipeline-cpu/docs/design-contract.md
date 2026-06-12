# Pipeline Design Contract

## Invariants

1. 每条有效指令只 retirement 一次。
2. 被 flush 的指令不得写 register 或 memory。
3. stall 时 PC 与 IF/ID 保持，ID/EX 注入 bubble。
4. forwarding 改变 operand 来源，不改变 architectural register file state。
5. `x0` 永远为零，且不触发 forwarding/stall。

## Stage Responsibilities

| Stage | Responsibility | State passed forward |
|---|---|---|
| IF | read instruction, compute `pc+4` | valid, pc, instruction |
| ID | decode, read registers, build immediate | control, operands, register ids |
| EX | ALU, branch decision, target | result, store data, destination |
| MEM | data memory access | load/result value, destination |
| WB | architectural register update | retirement event |

## Priority

当多个控制事件同周期出现，课程设计使用：

```text
reset > branch flush > load-use stall > normal advance
```

实现前为每项 invariant 写最小 test。

