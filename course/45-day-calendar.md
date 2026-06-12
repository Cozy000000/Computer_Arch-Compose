# 45-Day Calendar

每一天都以一个可回答的问题结束。`Deliverable` 是最低完成条件，不是可选建议。

## Phase I: Program to Machine

### Day 1: Establish the Evidence Habit
- Read: `textbook/00-how-to-think-like-an-architect.md`
- Lab: run `make doctor`; inspect `course/machine-profile.md`
- Problem: explain why elapsed time alone is insufficient evidence
- [ ] Predict three machine properties before inspecting the profile
- [ ] Save `reports/machine-profile.json`
- [ ] Start the learning log

### Day 2: Bits Are Representations
- Read: `textbook/01-bits-c-and-memory.md` through integer representation
- Work: Problem Set 1, questions 1--4
- Lab: implement and test bit masks in Assignment 1
- [ ] Explain overflow without saying “the computer made an error”
- [ ] Convert signed integers between decimal, binary, and hexadecimal

### Day 3: Floating Point Is a Tradeoff
- Read: floating-point section in Chapter 1
- Work: Problem Set 1, questions 5--7
- Lab: construct cancellation and non-associativity examples
- [ ] Derive the represented value of one IEEE-754 single
- [ ] Explain why `0.1 + 0.2 != 0.3`

### Day 4: Memory Has Shape
- Read: arrays, structs, pointers, alignment, endianness in Chapter 1
- Lab: inspect object layout with GDB and `sizeof`
- [ ] Predict struct size before compiling
- [ ] Explain row-major array address calculation

### Day 5: Programs Become Binaries
- Read: `textbook/02-assembly-and-isa.md` through x86-64
- Lab: compile at `-O0`, `-O2`, and inspect with `objdump`
- [ ] Identify function arguments, return value, stack frame, and loop
- [ ] Explain one optimization visible in assembly

### Day 6: Debug with Evidence
- Work: Assignment 1, Memory Detective
- Lab: use GDB and Valgrind to diagnose supplied failure patterns
- [ ] Reduce one failure to a minimal input
- [ ] Record a debugging transcript in `reports/assignment-1.md`

### Day 7: Phase I Review
- Closed notes: answer Phase I review questions in `exams/checkpoints.md`
- Deliver: Assignment 1 report
- [ ] Score at least 80% on the checkpoint
- [ ] Rework every missed question without notes

## Phase II: ISA to CPU

### Day 8: ISA Is a Contract
- Read: RV32I sections in Chapter 2
- Work: encode and decode ten instructions by hand
- [ ] Explain what ISA specifies and deliberately hides
- [ ] Decode one R-, I-, S-, B-, U-, and J-type instruction

### Day 9: Assembly Controls Dataflow
- Lab: write RV32I array sum and Fibonacci programs
- Project: inspect `projects/rv32i-emulator/`
- [ ] Trace register values for one loop
- [ ] Explain caller-saved versus callee-saved registers

### Day 10: Build the Fetch/Decode Loop
- Project: complete emulator decode exercises
- Test: `make test-rv32i`
- [ ] Explain PC update for sequential, branch, and jump instructions
- [ ] Add one instruction test before adding its implementation

### Day 11: Loads, Stores, and Addressing
- Project: implement and test byte-addressed memory behavior
- Work: Problem Set 2 memory questions
- [ ] Explain alignment and little-endian load behavior
- [ ] Trace a load/store program to final memory state

### Day 12: Control Flow and Calls
- Project: add branch and jump programs
- Lab: compare loop and recursive Fibonacci
- [ ] Explain `jal` and `jalr` without notes
- [ ] Draw a stack frame for a recursive call

### Day 13: Logic from Gates
- Read: `textbook/03-digital-logic.md`
- Lab: truth tables, mux, decoder, adder, ALU
- [ ] Derive a full adder
- [ ] Distinguish combinational and sequential logic

### Day 14: Time Is Part of Correctness
- Read: timing and state sections in Chapter 3
- Lab: reason through setup time and critical path exercises
- [ ] Explain why a faster clock can break a correct circuit
- [ ] Find the critical path in a supplied datapath

### Day 15: Single-Cycle Datapath
- Read: `textbook/04-datapath-and-control.md`
- Work: draw datapaths for `add`, `lw`, `sw`, and `beq`
- [ ] List the active components for each instruction
- [ ] Derive the required control signals

### Day 16: Control Is Encoded Intent
- Work: Problem Set 2 control questions
- Project: map RV32I decode into control decisions
- [ ] Explain hardwired control from opcode to state update
- [ ] Identify one illegal instruction behavior

### Day 17: Phase II Review
- Deliver: Assignment 2 and emulator tests
- Closed notes: Phase II checkpoint
- [ ] Pass all emulator tests
- [ ] Explain a complete instruction lifecycle

## Phase III: Pipeline and Modern Cores

### Day 18: Why Pipeline?
- Read: `textbook/05-pipeline-and-hazards.md`
- Work: calculate latency, throughput, CPI, and speedup
- [ ] Explain why pipelining improves throughput, not single-instruction latency
- [ ] Identify every pipeline register required

### Day 19: Data Hazards
- Work: RAW dependency diagrams
- Project: inspect the pipeline model
- [ ] Determine forwarding sources for an instruction sequence
- [ ] Explain why load-use requires a stall in a basic five-stage pipeline

### Day 20: Control Hazards
- Work: branches, flushes, and prediction calculations
- [ ] Calculate branch penalty contribution to CPI
- [ ] Explain precise state after a misprediction

### Day 21: Build a Pipeline Model
- Project: complete pipeline model exercises
- Test: `make test-pipeline`
- [ ] Produce a cycle-by-cycle trace
- [ ] Demonstrate one forwarding, one stall, and one flush case

### Day 22: Measure Dependencies on Xeon
- Read: `textbook/06-quantitative-performance.md`
- Lab: `make benchmark LAB=ooo`
- [ ] Predict dependent versus independent chain performance
- [ ] Explain observed IPC using ILP and dependencies

### Day 23: Measure Branches
- Lab: extend OOO benchmark with predictable and random branches
- [ ] Report branch miss rate and cycles per element
- [ ] Separate branch cost from memory cost

### Day 24: Compiler and Vectorization
- Lab: inspect `-O0`, `-O3`, and `-march=native`
- [ ] Identify vector instructions in disassembly
- [ ] Explain why source-level operation counts can mislead

### Day 25: Beyond Five Stages
- Read: `textbook/09-ooo-branch-and-speculation.md`
- Work: reorder buffer and branch prediction reasoning
- [ ] Explain register renaming and in-order retirement
- [ ] Identify what speculation may change and may not expose

### Day 26: Midterm
- Closed notes: `exams/midterm.md`
- Deliver: Assignment 3 report
- [ ] Complete the exam under 90 minutes
- [ ] Write corrections for every uncertain answer

## Phase IV: Memory Hierarchy

### Day 27: Locality Creates the Hierarchy
- Read: `textbook/07-cache-and-main-memory.md`
- Work: cache address decomposition
- [ ] Calculate tag, index, and offset bits
- [ ] Explain temporal and spatial locality with code examples

### Day 28: Cache Archaeology I
- Lab: `make benchmark LAB=cache`
- [ ] Predict latency transitions before viewing data
- [ ] Relate transitions to L1, L2, and L3 capacities

### Day 29: Cache Archaeology II
- Lab: vary stride and access order
- [ ] Estimate the 64-byte line size from data
- [ ] Explain hardware prefetch effects

### Day 30: Misses and Policies
- Work: compulsory, capacity, conflict, write policy questions
- [ ] Classify cache misses in supplied traces
- [ ] Derive AMAT for a two-level hierarchy

### Day 31: DRAM and Bandwidth
- Read: DRAM section in Chapter 7
- Lab: measure sequential bandwidth by working-set size
- [ ] Explain latency-bound versus bandwidth-bound
- [ ] Report useful bytes per second, not just loop time

### Day 32: Virtual Memory
- Read: `textbook/08-virtual-memory-and-tlb.md`
- Work: address translation and page table problems
- [ ] Translate a virtual address by hand
- [ ] Explain why page size changes TLB reach

### Day 33: TLB Measurement
- Lab: page-stride pointer chase
- [ ] Identify a likely TLB capacity transition
- [ ] Separate cache-line effects from page effects

### Day 34: Memory Review
- Deliver: Assignment 4, Cache Archaeology report
- [ ] Defend each inferred machine property with data
- [ ] State uncertainty and alternative explanations

## Phase V: Multicore, NUMA, and SIMD

### Day 35: Parallel Speedup Has Limits
- Read: `textbook/10-multicore-coherence-and-numa.md`
- Work: Amdahl and scaling calculations
- [ ] Derive maximum speedup from serial fraction
- [ ] Distinguish latency, throughput, and scalability

### Day 36: Cache Coherence and False Sharing
- Lab: `make benchmark LAB=false-sharing`
- [ ] Explain results using cache-line ownership
- [ ] Show that padding changes performance without changing useful work

### Day 37: NUMA Is Part of the Program
- Lab: `make benchmark LAB=numa`
- [ ] Compare local and remote memory
- [ ] Explain first-touch allocation

### Day 38: Scaling Across Sockets
- Lab: run a bandwidth kernel at 1, 2, 4, 8, 16, 32, 64 cores
- [ ] Plot speedup and efficiency
- [ ] Identify the point where adding cores stops helping

### Day 39: SIMD and Roofline
- Read: `textbook/11-simd-accelerators-and-roofline.md`
- Lab: `make benchmark LAB=roofline`
- [ ] Calculate arithmetic intensity
- [ ] Classify kernels as memory- or compute-bound

### Day 40: Optimize with a Hypothesis
- Deliver: Assignment 5
- [ ] Optimize one bottleneck supported by measurements
- [ ] Show a failed optimization and explain why it failed

## Phase VI: Architecture Dossier

### Day 41: Form the Thesis
- Project: read `projects/architecture-dossier/README.md`
- [ ] State three defensible claims about this machine
- [ ] Map each claim to evidence

### Day 42: Reproduce the Evidence
- Project: rerun decisive experiments under controlled conditions
- [ ] Save raw JSON/CSV and commands
- [ ] Quantify variability

### Day 43: Connect Build and Measure
- Project: compare RV32I pipeline behavior with Xeon observations
- [ ] Explain what the teaching CPU captures
- [ ] Explain what it intentionally omits

### Day 44: Write and Rehearse
- Project: finish dossier and oral defense slides
- [ ] Every graph has units, conditions, and a claim
- [ ] Rehearse a 15-minute defense without notes

### Day 45: Final Defense
- Complete: `exams/final-oral.md`
- [ ] Defend one surprising result
- [ ] Trace one C loop through ISA, pipeline, cache, and NUMA
- [ ] Write the next 90-day study plan

