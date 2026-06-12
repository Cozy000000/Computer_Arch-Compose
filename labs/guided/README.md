# Guided Labs

Guided Lab 用于第一次接触机制。先完成它，再进入开放式 Machine Lab。

## GL1: Object Layout

写一个包含 `char`、`int`、`double` 和 pointer 的 struct。编译前预测每个字段 offset 与
总大小，再用 `sizeof`、`offsetof` 和 GDB 验证。改变字段顺序，解释大小变化。

## GL2: Assembly Reading

对 array sum 分别使用 `-O0`、`-O2`、`-O3 -march=native`。标注 loop、loads、arithmetic、
branch 和 return value。不要逐条翻译；画 dependency graph。

## GL3: RV32I Encoding

手工编码 R/I/S/B/J 各一条指令，再用 emulator 执行。故意翻转一个 opcode bit 和一个
immediate bit，记录行为差异。

## GL4: Pipeline Table

对 `lw; dependent add; independent add; taken branch` 画 cycle table。先预测 stalls 与
flushes，再运行 `projects/rv32i-pipeline-cpu/model.py` 对照。

## GL5: Measurement Sanity

对同一短程序运行一次、三次和三十次。比较噪声，说明 warm-up、重复次数和 CPU affinity
为何属于实验设计，而不是报告装饰。

## Completion Rule

每个 guided lab 用一页以内回答：预测、证据、机制、仍不确定的部分。

