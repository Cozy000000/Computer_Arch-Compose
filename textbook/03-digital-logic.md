# 3. Digital Logic and Time

## Core Question

怎样从简单逻辑门构建能长期保存并有序更新状态的处理器？

## Combinational Logic

组合逻辑输出只由当前输入决定。常见组件：

- mux：从多个输入选择一个；
- decoder：把编码映射为 one-hot 控制；
- adder：实现固定宽度加法；
- ALU：根据 control 选择算术、逻辑或比较结果。

布尔表达式可以通过真值表验证。设计控制逻辑时，先定义输入/输出和 don't-care，再做
化简；不要从一串门开始猜功能。

## Sequential Logic

时序逻辑包含 state。边沿触发寄存器在 clock edge 捕获输入，并在周期内保持输出。
处理器可抽象为：

```text
next_state = combinational(current_state, input)
current_state <- next_state on clock edge
```

这条关系是理解单周期、流水线和模拟器的共同基础。

## Timing

寄存器之间最长组合路径决定最低 clock period：

```text
T_clock >= T_clk-to-q + T_combinational,max + T_setup
```

还必须满足 hold constraint。逻辑功能正确但时序不满足的电路，在真实硬件中仍然错误。

### Critical Path

单周期 CPU 的 clock 必须容纳最慢指令的完整路径，通常是 load：

```text
PC -> instruction memory -> decode/register file -> ALU
   -> data memory -> writeback mux -> register file
```

## HDL Mental Model

Verilog 描述硬件，不是按文本顺序执行的软件。应区分：

- combinational block：所有路径都赋值，避免意外 latch；
- sequential block：在时钟边沿使用 nonblocking assignment；
- testbench：产生输入、时钟与检查，不属于被综合硬件。

## Self Check

1. mux 和 decoder 分别解决什么问题？
2. latch 与 edge-triggered register 有何区别？
3. 为什么给 ALU 增加功能可能降低整个 CPU 最大频率？
4. 为什么时序块通常使用 nonblocking assignment？

## Build / Measure / Explain

- Build: ALU、register file、立即数生成器。
- Measure: 用测试向量覆盖边界值。
- Explain: 标出 critical path 和每个 cycle edge 上更新的 state。

