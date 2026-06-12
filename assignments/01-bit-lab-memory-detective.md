# Assignment 1: Bit Lab + Memory Detective

## Part A: Bit-Level Functions

只使用整数和位操作实现并测试：

- `saturating_add_i32`
- `rotate_left_u32`
- `is_power_of_two`
- `float_abs_bits`
- `float_twice_bits`

测试必须包含 zero、边界值、溢出附近和 NaN。

## Part B: Memory Detective

自行编写四个最小 C 程序，分别展示：

- stack out-of-bounds；
- heap use-after-free；
- uninitialized read；
- struct padding misunderstanding。

使用 GDB、Valgrind、`sizeof` 和 `objdump` 诊断。报告不能只粘贴工具输出；必须说明证据
如何定位错误。

## Defense Questions

1. C 有符号溢出与硬件补码加法的关系是什么？
2. Valgrind 能发现哪些错误，不能证明什么？
3. 为什么修复“症状行”不一定修复根因？

