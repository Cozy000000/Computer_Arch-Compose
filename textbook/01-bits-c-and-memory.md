# 1. Bits, C, and Memory

## Core Question

相同的 bit pattern 为什么可以表示整数、浮点数、指令或地址？

bit 没有内在含义。含义来自解释规则和上下文。计算机的强大之处不是“理解”数据，
而是可靠地执行约定的表示与转换。

## Integer Representation

无符号 `w` 位整数：

```text
value = sum(bit_i × 2^i), 0 <= value <= 2^w - 1
```

二进制补码的最高位权重为 `-2^(w-1)`：

```text
value = -bit_(w-1) × 2^(w-1) + sum(bit_i × 2^i)
range = [-2^(w-1), 2^(w-1) - 1]
```

补码让加法器同时服务有符号和无符号运算。溢出不是硬件算错，而是数学结果无法用
固定宽度表示。有符号加法中，两个同号输入得到异号结果表示溢出。

### C Consequences

- 无符号运算按模 `2^w` 进行。
- C 的有符号溢出是 undefined behavior，编译器可假设它不发生。
- signed/unsigned 混合比较可能先把 signed 转为 unsigned。
- 移位宽度、右移负数和类型提升必须谨慎处理。

## Floating Point

IEEE-754 single precision：

```text
(-1)^sign × 1.fraction × 2^(exponent - 127)
```

普通数使用 1 sign、8 exponent、23 fraction bits。特殊 exponent 编码表示 zero、
subnormal、infinity 与 NaN。浮点数密度随指数变化，因此绝对精度不是常数。

关键结论：

- 大多数十进制小数不能精确表示。
- 舍入使加法不满足结合律。
- 两个接近的大数相减会发生 cancellation。
- 比较浮点结果应基于问题尺度，而非固定“魔法 epsilon”。

## Memory as a Byte Array

内存可先抽象为以 byte 为单位寻址的巨大数组。一个多字节值需要约定：

- 起始地址；
- 长度；
- 字节序；
- 对齐；
- 类型解释。

当前 Xeon 和 RV32I 教学环境采用 little endian：最低有效字节存于最低地址。

数组地址：

```text
address(a[i]) = base(a) + i × sizeof(element)
```

二维 C 数组按 row-major 存储。`a[i][j]` 的线性偏移取决于列数，因此交换循环顺序会
改变局部性。

## Alignment and Struct Layout

编译器通常让对象地址满足其 alignment，并在 struct 字段之间与末尾插入 padding。
字段排序可能显著改变对象大小，也可能改变遍历时的缓存效率。

## Stack, Heap, and Lifetime

- stack frame 保存调用相关的局部状态，生命周期通常随调用结束。
- heap 对象生命周期由显式分配协议控制。
- 指针只是地址值；它不自动记录对象长度、所有权或生命周期。

use-after-free、越界和未初始化读取常来自“地址仍存在，所以对象仍存在”的错误推理。

## Self Check

1. 用 8 位补码表示 `-37`，并验证与 `37` 相加得到 0。
2. 为什么 `-1 < 1u` 可能为假？
3. 预测 `{char a; int b; char c;}` 的大小并解释 padding。
4. 为什么按列遍历大型 C 矩阵通常较慢？

## Build / Measure / Explain

- Build: Assignment 1 的位运算函数和 struct-layout 程序。
- Measure: 用 `sizeof`、GDB 和 `objdump` 检查表示。
- Explain: 将源代码对象映射到实际 bytes 和地址。

