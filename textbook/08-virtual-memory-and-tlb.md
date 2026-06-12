# 8. Virtual Memory and TLB

## Core Question

每个进程如何拥有连续、私有的大地址空间，同时共享有限物理内存？

虚拟内存把 virtual page 映射到 physical frame。它提供隔离、重定位、共享和按需分配。
地址翻译是每次内存访问的一部分，因此处理器用 TLB 缓存近期 page translations。

## Address Translation

若 page size 为 `2^p`：

```text
virtual address = virtual page number | page offset
physical address = physical frame number | same page offset
```

page table entry 还包含 valid、permission、dirty、accessed 等元数据。多级页表只为实际
使用的地址范围分配下级结构。

## TLB Reach

```text
TLB reach = number of cached translations × page size
```

当工作集页面数超过 TLB 容量，程序即使数据仍在 cache 中也可能因 translation miss
变慢。huge pages 增大 reach，但带来内存碎片和管理权衡。

## Page Faults

TLB miss 通常由硬件 page walk 解决；page fault 是操作系统必须处理的异常。两者不是
同一事件。major page fault 可能涉及存储设备，代价远高于普通内存访问。

## First Touch and NUMA

Linux 通常在页面第一次被写入时决定物理分配位置。并行程序若由单线程初始化全部数组，
页面可能集中在一个 NUMA node，导致其他 socket 远端访问。

## Self Check

1. 4 KiB page 需要多少 offset bits？
2. TLB 有 128 entries、page 4 KiB，reach 是多少？
3. TLB miss 与 page fault 的区别是什么？
4. 为什么并行初始化可能改善 NUMA 性能？

## Build / Measure / Explain

- Build: page-stride pointer chase。
- Measure: dTLB miss 与 cycles/access 随页面数变化。
- Explain: 区分 cache、TLB 和 page fault 的代价。

