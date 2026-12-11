# 计算机系统

本区收录 4 个方向、36 个知识点页面：从硬件与指令集（ICS）、到资源管理（操作系统）、再到进程间通信（计算机网络），是一条自底向上的主线。

| 方向 | 页面数 | 主要内容 |
| :--- | ---: | :--- |
| [计算机系统概论 (ICS)](ics/index.md) | 9 | 信息表示、门电路与逻辑结构、冯·诺依曼模型、LC-3 指令集与汇编、栈与递归、I/O 与中断、C 与指针 |
| [操作系统](os/index.md) | 12 | 导论与结构、进程与线程、调度、同步与死锁、内存与虚拟内存、文件与 I/O、保护与安全、真实系统实例 |
| [数据库系统](db/index.md) | 5 | 关系模型与查询、查询处理与优化、存储引擎与索引、事务与并发控制、分布式数据与一致性 |
| [计算机网络](network/index.md) | 10 | 分层与因特网、应用层、传输层、TCP 与拥塞控制、网络层数据/控制平面、链路层、无线、安全、多媒体 |

## 阅读顺序

[信息表示](ics/representation.md) → [数字逻辑结构](ics/logic-structures.md) → [冯·诺依曼模型](ics/von-neumann.md) → [LC-3 指令集](ics/isa-lc3.md) → [汇编与栈](ics/assembly.md) → [I/O 与中断](ics/io.md) → [进程与线程](os/process.md) → [进程调度](os/scheduling.md) → [同步与互斥](os/sync.md) → [内存管理](os/memory.md) → [虚拟内存](os/virtual-memory.md) → [文件系统](os/filesystem.md) → [I/O 系统](os/io-storage.md) → [因特网与分层](network/layers.md) → [传输层](network/transport.md) → [TCP](network/tcp.md) → [网络层](network/network-layer.md) → [链路层](network/link.md)

ICS 讲「一台机器怎么执行程序」，操作系统讲「一台机器怎么被多个程序共享」，计算机网络讲「多台机器怎么互相说话」。三者可独立阅读，但连起来读能看清抽象层次的递进。
