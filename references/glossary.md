# Core Glossary

| Term | Precise Working Meaning |
|---|---|
| Architecture | 软件可见合同与系统设计权衡；语境不同需明确范围 |
| Microarchitecture | 实现 ISA 的具体内部组织 |
| ISA | 指令、可见状态及其语义的合同 |
| Architectural state | 正确程序执行必须可见和保持的状态 |
| Microarchitectural state | cache、predictor 等实现状态，不属于 ISA 结果 |
| Latency | 一个工作单元从开始到完成的时间 |
| Throughput | 单位时间完成的工作量 |
| CPI / IPC | 每指令周期数 / 每周期退休指令数 |
| Critical path | 决定最小周期的最长组合延迟路径 |
| Hazard | 阻止流水线理想推进的资源、数据或控制冲突 |
| Retirement | 指令结果按程序语义成为 architectural state |
| Locality | 访问在时间或空间上的集中性 |
| Cache line | cache 与 coherence 传输的基本数据块，本机为 64 bytes |
| AMAT | 平均内存访问时间的层次模型 |
| TLB | 缓存近期虚拟页翻译的结构 |
| Coherence | 多缓存中单一地址副本的协调规则 |
| Consistency | 多地址内存操作可见顺序的规则 |
| NUMA | 内存代价取决于处理器与物理页面位置 |
| False sharing | 不同变量位于同一 line 导致无意 coherence traffic |
| Arithmetic intensity | 每个传输 byte 完成的 useful operations |
| Roofline | 计算峰值与带宽共同给出的性能上界模型 |

