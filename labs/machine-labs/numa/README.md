# NUMA Is Part of the Program

runner 尝试四种 CPU-node / memory-node 组合：`0/0`、`0/1`、`1/1`、`1/0`。若托管环境
拒绝 memory policy，JSON 会记录 `numa_policy_fallback=true`；该结果不能用于声称
local/remote 内存差异。

正式报告还应比较串行 first-touch 与每个 node 本地 first-touch。

