# Optional Tool Installation

The first half of the course works with the existing tools. RTL assignments additionally need:

```bash
sudo dnf install iverilog verilator gtkwave
```

A RISC-V cross compiler is optional because the provided Python assembler covers the required
teaching subset. When system installation is unavailable, install tools in a dedicated Conda
environment rather than modifying the base environment.

After installation, run:

```bash
make doctor
make test
```

