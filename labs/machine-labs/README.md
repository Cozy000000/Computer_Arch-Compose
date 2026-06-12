# Machine Labs

这些实验把当前双路 Xeon 当作待研究对象。快速迭代使用默认三次重复；正式报告必须运行：

```bash
python3 tools/experiment-runner/run.py --lab cache --repetitions 7
```

| Lab | Command | Main Question |
|---|---|---|
| Cache Archaeology | `make benchmark LAB=cache` | 工作集跨越缓存层次时发生什么？ |
| OOO Core | `make benchmark LAB=ooo` | 依赖与分支怎样限制单核？ |
| NUMA | `make benchmark LAB=numa` | 页面位置为何影响性能？ |
| False Sharing | `make benchmark LAB=false-sharing` | 不共享变量为何仍会竞争？ |
| Roofline | `make benchmark LAB=roofline` | 内核受计算还是带宽限制？ |

正式实验前在报告中写预测。共享服务器噪声很大时，不要删除“不好看”的数据；记录负载、
增加重复次数并解释不确定性。

