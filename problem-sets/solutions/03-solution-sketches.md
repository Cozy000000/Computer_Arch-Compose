# Problem Set 3: Solution Sketches

1. `48 KiB/(64×12)=64 sets`；offset 6 bits、index 6 bits、其余 tag。
2. `4 + 0.05 × (14 + 0.20 × 180)` cycles。
3. 顺序访问利用 cache line 与 prefetch；随机链表产生依赖 load 并破坏空间局部性。
4. `128×4 KiB=512 KiB`；使用 2 MiB page 时为 `256 MiB`。
5. 每次写需要取得 line ownership，导致 line 在核心间 invalidation/transfer。
6. 使用 `1/((1-p)+p/N)`；无限核心上限为 `20×`。
7. 分别计算 `T1/TN` 与再除以 N；64 核变慢指向资源饱和或额外通信。
8. 远端访问经过 socket interconnect；用绑定 CPU/内存的 latency 与 bandwidth 实验区分。
9. `1 FLOP / 24 bytes`，若按 write allocate 计入额外流量则更低。
10. `min(2 TFLOP/s, 150 GB/s × 1/24 FLOP/B) = 6.25 GFLOP/s`。

