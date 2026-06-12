# Architecture Dossier

最终项目是一份关于当前机器和教学 RV32I CPU 的证据驱动档案。

复制 `REPORT-TEMPLATE.md` 为 `REPORT.md`，并提交原始数据、生成图表的命令与口试材料。

## Required Claims

报告至少捍卫三条 claim：

1. 一个关于单核执行或分支/依赖的 claim；
2. 一个关于 cache/TLB/memory 的 claim；
3. 一个关于 multicore/NUMA/scaling 的 claim。

每条 claim 必须有 prediction、method、data、mechanism、alternative explanation 和
limitation。最后将真实 Xeon 与 RV32I 五级 pipeline 对比，说明抽象模型的价值与边界。

