# RV32I Teaching Emulator

这是课程的 ISA executable specification。它实现作业要求的 RV32I 子集，并刻意保持
结构清晰，使 decode、datapath、control 与 architectural state 可对应。

```bash
make test-rv32i
cd projects/rv32i-emulator
python3 -m rv32i.cli programs/sum.hex --trace
```

`sum.hex` 每行一个 little-endian 语义下的 32-bit instruction word。程序用 `ebreak`
结束。模拟器提供：

- byte-addressed little-endian memory；
- aligned `lw`/`sw`；
- 32 个寄存器且 `x0=0`；
- 每条指令后的 PC、register write 和 memory write trace；
- 明确的 illegal instruction、alignment 与 memory bounds 错误。

## Extension Exercises

1. 添加 `sll/srl/sra`。
2. 添加 byte/halfword load/store。
3. 为随机合法指令生成 differential tests。
4. 将 trace 与 RTL CPU retirement trace 比较。

