# Problem Set 3: Memory and Multicore

1. 48 KiB、64-byte line、12-way L1D 有多少 sets？32-bit address 如何划分？
2. L1 hit 4 cycles、miss rate 5%；L2 hit 14 cycles、local miss rate 20%；memory 180
   cycles。计算 AMAT。
3. 解释 sequential array 与 randomly shuffled linked list 的预期差异。
4. 128-entry TLB、4 KiB pages 的 TLB reach 是多少？2 MiB pages 呢？
5. 画出两个核心反复写同一 cache line 不同 word 时的 coherence 行为。
6. 程序 95% 可并行，计算 8、32、64 核的 Amdahl upper bound。
7. 实测 `T1=100s, T8=16s, T32=8s, T64=9s`，计算 speedup 与 efficiency 并解释趋势。
8. 为什么 CPU0 访问 node1 memory 可能更慢？列出两个可测机制。
9. 向量加法每元素读取两个 8-byte 输入、写一个 8-byte 输出、做一次加法，计算
   arithmetic intensity。
10. 内存带宽 150 GB/s、峰值计算 2 TFLOP/s，上题的 Roofline 上限是多少？

