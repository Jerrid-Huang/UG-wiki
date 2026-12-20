# 计算机系统

本区收录 5 个方向、66 个知识点页面：从硬件与指令集（ICS、计算机组成与体系结构），到资源管理（操作系统）、数据管理（数据库系统）与进程间通信（计算机网络），是一条自底向上的主线。

| 方向 | 页面数 | 主要内容 |
| :--- | ---: | :--- |
| [计算机系统概论 (ICS)](ics/index.md) | 9 | 信息表示、门电路与逻辑结构、冯·诺依曼模型、LC-3 指令集与汇编、栈与递归、I/O 与中断、C 与指针 |
| [计算机组成（RISC-V）](co/index.md) | 8 | RISC-V 指令集、计算机算术、数据通路与控制、流水线、存储层次与 Cache、虚拟内存与 TLB、磁盘与 RAID、并行处理器 |
| [操作系统](os/index.md) | 20 | 导论与结构、计算机系统概述、进程与线程、调度（单处理器、多处理器与实时）、同步与死锁、内存与虚拟内存、文件管理、I/O 管理与磁盘调度、保护与安全、虚拟化与云、移动嵌入式与系统实例 |
| [数据库系统](db/index.md) | 14 | 关系模型与查询、SQL、数据库设计与建模、查询处理与优化、存储引擎与索引、事务与并发控制、Oracle 数据库编程与应用、分布式数据与一致性 |
| [计算机网络](network/index.md) | 15 | 分层与因特网、应用层、传输层、TCP 与拥塞控制、网络层数据/控制平面、物理层、数据链路层、介质访问控制、链路层与局域网、无线与移动、安全、SDN/QUIC、多媒体 |

## 阅读顺序

[信息表示](ics/representation.md) → [数字逻辑结构](ics/logic-structures.md) → [冯·诺依曼模型](ics/von-neumann.md) → [LC-3 指令集](ics/isa-lc3.md) → [汇编与栈](ics/assembly.md) → [I/O 与中断](ics/io.md) → [进程与线程](os/process.md) → [进程调度](os/scheduling.md) → [同步与互斥](os/sync.md) → [内存管理](os/memory.md) → [虚拟内存](os/virtual-memory.md) → [文件系统](os/filesystem.md) → [I/O 系统](os/io-storage.md) → [因特网与分层](network/layers.md) → [传输层](network/transport.md) → [TCP](network/tcp.md) → [网络层](network/network-layer.md) → [链路层](network/link.md)

计算机组成（RISC-V）是 ICS 的进阶视角：[RISC-V 指令集](co/rv-isa.md) → [计算机算术](co/rv-arithmetic.md) → [数据通路与控制](co/rv-datapath.md) → [流水线处理器](co/rv-pipeline.md) → [存储层次与 Cache](co/cache-hierarchy.md) → [虚拟内存与 TLB](co/virtual-memory.md)。

ICS 讲「一台机器怎么执行程序」，操作系统讲「一台机器怎么被多个程序共享」，数据库系统讲「数据怎么被组织、查询与并发访问」，计算机网络讲「多台机器怎么互相说话」。四者可独立阅读，但连起来读能看清抽象层次的递进。
