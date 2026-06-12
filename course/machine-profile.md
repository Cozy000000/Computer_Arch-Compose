# Machine Profile: Dual-Socket Ice Lake Server

本文件记录课程开始时确认的机器事实。实验报告必须注明实验当天的实际检测结果；
共享服务器负载会变化，因此这里的数字不是性能答案。

## Hardware

| 项目 | 已确认配置 |
|---|---|
| CPU | 2 × Intel Xeon Platinum 8358P |
| Microarchitecture | Ice Lake Server |
| Cores | 64 physical cores，2 sockets × 32 cores，无 SMT |
| Frequency | 0.8--3.4 GHz，当前 governor 为 `performance` |
| NUMA | 2 nodes；本地 distance 10，远端 distance 20 |
| Memory | 约 2 TiB，每个 NUMA node 约 1 TiB |
| L1I / L1D | 每核 32 KiB / 48 KiB |
| L2 | 每核 1.25 MiB |
| L3 | 每个 socket 48 MiB，共享于该 socket 的 32 核 |
| Cache line | 64 bytes |
| SIMD | AVX2、AVX-512、VNNI、FMA |

## Available Measurement Tools

- `perf stat`：用户态 cycles、instructions、branches、cache 与 TLB 事件可用。
- `taskset`：将实验固定到指定核心。
- `numactl`：固定 CPU 与内存 NUMA 节点。
- `lstopo`：显示处理器、缓存和 NUMA 拓扑。
- `objdump`、`readelf`、`nm`：分析二进制。
- `gdb`、`valgrind`、`strace`：调试程序行为。

当前 `perf_event_paranoid=2`。基础用户态事件已验证可用，但高级 uncore 事件可能需要
额外权限。课程实验必须能够在只有基础事件时完成。

## Reproducibility Rules

1. 单线程实验默认固定到 CPU 0；跨 NUMA 实验使用 CPU 0 与 CPU 32。
2. 运行一个未计入结果的 warm-up，再至少重复 7 次。
3. 报告 median、min、max；存在明显噪声时报告 MAD。
4. 同时保存命令、编译参数、时间、CPU 绑定和 `/proc/loadavg`。
5. 不得把一次最快值作为结论。

## Questions This Machine Can Answer

- 工作集何时越过 L1、L2 和 L3？
- 顺序访问为何比随机访问快？
- 数据依赖如何限制乱序核心的 IPC？
- 不可预测分支代价有多大？
- 远端 NUMA 内存相对本地内存慢多少？
- false sharing 如何破坏多核扩展性？
- AVX-512 何时有效，何时仍受内存带宽限制？

