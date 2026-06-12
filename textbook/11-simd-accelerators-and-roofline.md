# 11. SIMD, Accelerators, and Roofline

## Core Question

怎样判断一个内核应该优化计算、内存访问，还是并行组织？

当前 Ice Lake Server 支持 AVX2、AVX-512、FMA 与 VNNI。SIMD 用一条指令对多个 lane
执行相同操作。它提高潜在 compute throughput，但不能自动解决 memory bandwidth、
分支不规则和依赖问题。

## Vectorization

编译器更容易向量化：

- 连续、对齐或可证明安全的访问；
- 没有 loop-carried dependency；
- 迭代间无 alias；
- 规则控制流。

检查优化不能只看 source。使用：

```bash
gcc -O3 -march=native -fopt-info-vec example.c
objdump -d -Mintel a.out
```

## Arithmetic Intensity

```text
arithmetic intensity = useful operations / bytes transferred
```

Roofline 给出性能上限：

```text
attainable performance <= min(
    peak compute,
    arithmetic intensity × memory bandwidth
)
```

低 arithmetic intensity 内核通常 memory-bound；增加 SIMD 宽度不一定有效。通过 blocking
提高数据复用，可以提高 arithmetic intensity。

## Accelerators

GPU、TPU 和专用加速器通过大量并行、专用数据通路与高带宽存储提高特定工作负载性能。
评价加速器必须包含数据传输、编程约束和未加速部分。当前机器没有可用 GPU，因此课程
重点是建立判断模型，而非 CUDA 实现。

## Energy and Specialization

通用处理器为灵活性支付取指、decode、调度和 speculation 成本。专用硬件减少这些成本，
但牺牲通用性。现代体系结构的核心问题往往不是“能否计算”，而是“数据怎样移动”。

## Self Check

1. 为什么 AVX-512 理论宽度翻倍，程序却可能几乎不加速？
2. 怎样提高矩阵乘法 arithmetic intensity？
3. Roofline 模型忽略了哪些现实因素？
4. 为什么专用加速器必须考虑 host-device transfer？

## Build / Measure / Explain

- Build: scalar、auto-vectorized 与 blocked kernels。
- Measure: useful GB/s、operations/s 和 scaling。
- Explain: 使用 Roofline 判断下一步优化，而不是盲目改代码。

