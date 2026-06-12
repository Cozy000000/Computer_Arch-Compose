# Problem Set 1: Representation and Memory

先独立完成，再用程序验证。

1. 将 `-73` 表示为 8-bit two's complement，并计算 `-73 + 45`。
2. 给出两个 8-bit 有符号数相加溢出的例子，写出检测规则。
3. 在 32-bit C 中解释 `-1 < 1u` 的结果。
4. 推导 `uint32_t x` 的 rotate-left 13 bits 实现，处理 shift 边界。
5. 手工解码 IEEE-754 single `0xC1200000`。
6. 构造浮点加法不满足结合律的三个数，并解释舍入发生在哪里。
7. 对 `{char a; double b; int c; char d;}` 预测 offset、padding 与总大小。
8. 一个 `int a[100][200]` 基地址为 `0x1000`，求 `a[7][11]` 地址。
9. 解释 dangling pointer、memory leak 与 out-of-bounds 的区别。
10. 设计最小实验确定机器字节序。

## Mastery Check

任何答案若只给结果、不写表示或地址推导，按未掌握处理。

