# Assignment 5: Make This Machine Fast

选择一个至少处理 1 GiB 数据的内核，依次进行：

1. 建立单核 baseline。
2. 用 `perf` 判断主要瓶颈。
3. 使用线程扩展到 1、2、4、8、16、32、64 cores。
4. 比较单 socket 和双 socket。
5. 检查 first-touch、false sharing 与数据布局。
6. 尝试编译器向量化或 blocking。

每次优化必须先写预测。最终报告必须包含一个有效优化和一个无效优化，并解释原因。

## Required Plots

- time 与 core count；
- speedup 与 parallel efficiency；
- useful bandwidth 或 operations/s；
- Roofline 位置的近似解释。

