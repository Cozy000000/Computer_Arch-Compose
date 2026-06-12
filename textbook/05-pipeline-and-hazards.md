# 5. Pipeline and Hazards

## Core Question

怎样让多条指令重叠执行，同时保持顺序 ISA 的可见结果？

经典五级流水线：

```text
IF -> ID -> EX -> MEM -> WB
```

级间 pipeline registers 保存每条在途指令需要的信息。理想稳态每周期完成一条指令，
但单条指令 latency 约为五个周期。

## Hazards

### Structural Hazard

两条指令同周期需要同一不可共享资源。解决方式包括增加端口、复制资源或 stall。

### Data Hazard

基础顺序流水线最重要的是 RAW：

```text
add x3, x1, x2
sub x5, x3, x4
```

`sub` 在 EX 需要尚未写回的 `x3`。forwarding 可从后续 pipeline register 把结果直接
送入 ALU 输入。

load-use 即使 forwarding 也通常需要一个 bubble，因为 load 数据到 MEM 末尾才可用：

```text
lw  x3, 0(x1)
add x5, x3, x4
```

### Control Hazard

在 branch 结果确定前，前端已经取到可能错误的指令。基础方案在 branch taken 时 flush
错误路径；预测器则猜测路径并在错误时恢复。

## Pipeline Correctness

每周期要同时基于旧 pipeline state 计算所有 next state，再一起更新。软件模型若按阶段
顺序原地修改，会让后级结果错误地“穿越”多个阶段。

### Precise State

即使内部重叠执行，处理器仍应使异常和退休表现为一个合理顺序。更先进的乱序核心
使用 reorder buffer 保持 in-order retirement。

## Performance

```text
CPI = ideal CPI + structural stalls + data stalls + control stalls + memory stalls
```

优化某类 stall 前先计算它对总 CPI 的贡献。

## Self Check

1. forwarding 为什么不能消除基础五级流水线的 load-use stall？
2. flush 与 stall 分别如何改变 pipeline registers？
3. 分支频率 20%、误预测率 5%、代价 12 cycles，对 CPI 贡献多少？
4. 为什么流水线 depth 增加不保证性能提高？

## Build / Measure / Explain

- Build: `projects/rv32i-pipeline-cpu/` 的 cycle model。
- Measure: 对程序统计 ideal cycles、stalls、flushes。
- Explain: 用 cycle table 证明最终状态正确。

