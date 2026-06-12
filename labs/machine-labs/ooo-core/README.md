# Inside an Out-of-Order Core

`dependent` 只有一条长 RAW dependency chain；`independent4` 提供四条独立 chain。
分支部分比较容易预测与输入随机的 branch。

不要只比较时间。检查 `perf` 和 disassembly 后回答：

1. independent chains 为什么能提高 throughput？
2. 编译器是否保留了你以为存在的 branch？
3. 哪些结果是五级流水线无法解释的？

