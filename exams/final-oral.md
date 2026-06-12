# Final Oral Defense

15 分钟陈述，15 分钟追问。不得把回答变成术语列表。

## Required Opening

选择一个简单 C loop，从以下层次连续解释：

```text
C semantics -> compiler/assembly -> ISA state -> pipeline/OOO
-> cache/TLB -> physical memory/NUMA -> measured performance
```

## Question Bank

- 展示一个预测错误。什么证据迫使你改变模型？
- 为什么你的 cache 容量推断可能偏离 `/sys` 数字？
- RV32I 五级 pipeline 和 Xeon 最大的三个差异？
- 如果 `cache-misses` 减少但程序变慢，你下一步测什么？
- 为什么双 socket 机器不是“64 个相同核心 + 一块相同内存”？
- 给你一段扩展性曲线，如何定位瓶颈？

## Pass Standard

能够明确区分事实、推断和假设；遇到未知问题时提出可验证实验，而不是编造答案。

