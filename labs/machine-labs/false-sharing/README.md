# False Sharing

每个线程只更新自己的 counter。`packed` counters 共享 cache lines，`padded` counters
相隔 64 bytes。有效工作相同，性能差异来自 coherence traffic。

回答：为什么 `volatile` 不提供同步？为什么此实验虽然没有同地址竞争，仍会发生 line
ownership transfer？

