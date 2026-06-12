# Problem Set 1: Solution Sketches

1. `73=0x49`，取反加一得到 `0xB7`；`0xB7+0x2D=0xE4`，解释为 `-28`。
2. 同号输入、异号输出表示 signed overflow，例如 `100+60` 的 8-bit 结果。
3. usual arithmetic conversions 将 `-1` 转为大 unsigned，因此比较为 false。
4. `(x << 13) | (x >> (32 - 13))`；通用实现必须单独处理 shift 为 0。
5. 按 sign/exponent/fraction 拆分，再计算 `(-1)^s × 1.f × 2^(e-127)`。
6. 选择一个大数和两个小数，使小数在与大数相加时被舍弃。
7. 每个字段向其 alignment 对齐，struct 总大小向最大 alignment 对齐。
8. `0x1000 + (7×200+11)×4`。
9. dangling 指向生命周期结束对象；leak 失去可释放引用；越界访问对象边界之外。
10. 写入多字节已知值，通过 `unsigned char*` 检查最低地址字节。

