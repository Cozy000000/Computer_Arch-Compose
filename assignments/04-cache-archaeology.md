# Assignment 4: Cache Archaeology

只依据实验数据，推断当前机器：

- cache line size；
- L1D、L2 和 L3 容量转折；
- 顺序访问与随机访问差异；
- hardware prefetch 可能产生的影响；
- TLB reach 的一个近似边界。

之后才可与 `course/machine-profile.md` 对照。预测错误不会扣分；隐瞒错误预测会扣分。

## Experimental Rules

- 固定 CPU；
- 每个点 warm-up 后重复至少 7 次；
- 报告 median 与范围；
- 工作集覆盖 4 KiB 到至少 256 MiB；
- 区分初始化与测量；
- 保存 raw CSV/JSON。

## Defense Questions

1. latency transition 为什么不一定精确等于 cache capacity？
2. 怎样区分 prefetch 与 cache line spatial locality？
3. pointer chase 为什么抑制 memory-level parallelism？

