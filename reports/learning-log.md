# Learning Log

## Template

复制下面模板，每天追加一节。

### Three Things I Can Explain Without Notes

1.
2.
3.

### One Remaining Question


### One Incorrect Prediction and What Corrected It


### First Review Task Tomorrow


## Day 2

### Three Things I Can Explain Without Notes

1. 同一个 bit pattern 可以按照 signed 或 unsigned 等不同规则解释。
2. 将正数按位取反并加一，可以得到对应负数的补码。
3. 两个正数相加却得到负数，说明发生了 signed overflow。

### One Remaining Question

需要继续练习二进制、十六进制与十进制之间的快速转换。

### One Incorrect Prediction and What Corrected It

最初将十进制 45 写成了二进制 `101110`。通过把十六进制 `0x2D` 的每一位分别转换为
四个 bits，纠正为 `00101101`。

### First Review Task Tomorrow

闭卷写出 `45` 和 `-45` 的 8-bit 二进制与十六进制表示。


## Day 3

### Three Things I Can Explain Without Notes

1. `0.5`、`0.25` 和 `0.75` 可以用有限位二进制精确表示，但 `0.1` 不可以。
2. `0.1 + 0.2` 不等于精确的 `0.3`，因为输入和运算结果都可能经过舍入。
3. 浮点加法不一定满足结合律；数量级相差很大时，小量可能被大数吞掉。

### One Remaining Question

需要进一步理解 IEEE-754 的 sign、exponent 和 fraction 如何共同表示具体数值。

### One Incorrect Prediction and What Corrected It

最初只用“后面有误差”解释 `1e20 + (-1e20 + 3.14)` 的结果。进一步分析后明确：
计算 `-1e20 + 3.14` 时，有效位数有限，`3.14` 被舍入丢失，因此中间结果近似为
`-1e20`。

### First Review Task Tomorrow

闭卷解释为什么浮点加法不满足结合律，并写出一个具体例子。


## Day 4

### Three Things I Can Explain Without Notes

1. 一维数组元素地址为 `base + index * sizeof(element)`；例如 `numbers[6]` 从
   `0x2000` 开始时位于 `0x2018`。
2. C 二维数组按 row-major 连续存储，`matrix[i][j]` 的地址为
   `base + (i * column_count + j) * sizeof(element)`。
3. 结构体会为字段对齐加入 padding，字段顺序因此会影响结构体总大小。

### One Remaining Question

需要通过实际内存检查进一步熟悉 little endian 中多字节值的字节排列。

### One Incorrect Prediction and What Corrected It

最初认为 `{char a; int b; char c;}` 的结构体大小是字段大小之和 `6 bytes`。分析
`int` 的 4-byte alignment 和结构体数组的末尾对齐后，纠正为通常占用 `12 bytes`。

### First Review Task Tomorrow

闭卷计算一个二维数组元素地址，并解释结构体为什么需要字段间 padding 和末尾 padding。


## Day 7

### Three Things I Can Explain Without Notes

1. 8-bit pattern `11111111` 按 unsigned 解释为 `255`，按 two's complement signed
   解释为 `-1`。
2. GDB 的 `next` 执行下一行但不进入函数，`step` 会进入函数，`bt` 查看调用栈。
3. 程序崩溃的位置不一定是错误发生的位置；之前的越界写可能先破坏数据，之后才触发崩溃。

### One Remaining Question

需要继续练习十进制与十六进制转换，并通过实际 GDB 会话熟悉调用栈。

### One Incorrect Prediction and What Corrected It

最初把 `11111111` 解释为 `511`，忽略了它只有 8 bits。使用公式 `2^8 - 1` 后纠正为
unsigned `255`；按补码解释则为 signed `-1`。

### First Review Task Tomorrow

运行一个会崩溃的最小 C 程序，在 GDB 中使用 `bt`、`frame`、`info args` 和
`info locals`。


## Day 8

### Three Things I Can Explain Without Notes

1. RISC-V 是适合学习和构建 CPU 的规则 ISA；当前真实服务器执行更复杂的 x86-64。
2. `add` 和 `addi` 在寄存器中计算；`lw` 从内存读取到寄存器；`sw` 从寄存器写入内存。
3. 数字电路用组合逻辑计算、用寄存器保存状态；多核 NUMA 机器访问本地内存通常比远端
   内存快。

### One Remaining Question

暂时还不熟悉 PC、条件分支和循环如何组合，需要在后续模拟器课程中逐步掌握。

### One Incorrect Prediction and What Corrected It

最初对 `addi x3, x1, 5` 沿用了上一题答案。重新按照指令语义
`destination = source + immediate` 计算后，明确每条指令都必须使用当前输入状态。

### First Review Task Tomorrow

闭卷解释 `add`、`addi`、`lw`、`sw` 的数据流方向，并复习本机双 Socket、双 NUMA
结构。
