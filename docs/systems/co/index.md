# 计算机组成（RISC-V）

本子模块共 9 页，按 Patterson & Hennessy《计算机组成与设计：硬件/软件接口（RISC-V 版）》的顺序，从指令集讲到流水线，回答「一条 C 语句怎样变成时钟周期」。

| 页面 | 主要内容 | 对应章节 |
| :--- | :--- | :--- |
| [RISC-V 指令集](rv-isa.md) | 寄存器与寻址、六种指令格式、过程调用与栈帧、数组与指针的编译、lr/sc 同步 | 第 2 章 |
| [计算机算术](rv-arithmetic.md) | 补码加减与溢出、乘法与除法、IEEE 754 浮点、舍入与精度、快速加法器 | 第 3 章 |
| [数据通路与控制](rv-datapath.md) | ALU 与寄存器堆、单周期数据通路、控制信号、临界路径与性能 | 第 4 章 |
| [流水线处理器](rv-pipeline.md) | 五级流水线、三类冒险、前递与阻塞、分支预测、异常处理 | 第 4 章 |
| [存储层次与 Cache](cache-hierarchy.md) | 局部性、存储技术、三种映射、替换与写策略、AMAT 与多级 cache、3C 与优化 | 第 5 章 |
| [虚拟内存与 TLB](virtual-memory.md) | 页与地址翻译、页表与保护、缺页与可重启指令、TLB、多级页表与 Sv39、虚拟机 | 第 5 章 |
| [磁盘、SSD 与 RAID](storage-and-raid.md) | 磁盘几何与寻道、SSD 与闪存、ECC 与可靠性、RAID 0/1/4/5/6、MTTF 与可用性 | 第 5 章 |
| [并行处理器与领域定制体系结构](parallel-architectures.md) | SISD/MIMD/SIMD/SPMD、硬件多线程、多核与共享内存、GPU 与 SIMT、DSA、集群与网络拓扑、cache 一致性 | 第 5–6 章 |

## 阅读顺序

[RISC-V 指令集](rv-isa.md) → [计算机算术](rv-arithmetic.md) → [数据通路与控制](rv-datapath.md) → [流水线处理器](rv-pipeline.md) → [存储层次与 Cache](cache-hierarchy.md) → [虚拟内存与 TLB](virtual-memory.md) → [磁盘、SSD 与 RAID](storage-and-raid.md) → [并行处理器与领域定制体系结构](parallel-architectures.md)

[计算机系统概论（LC-3）](../ics/index.md) 给的是同一套概念的另一套实现：LC-3 是教学用的简化指令集，RISC-V 是工业界在用的真实 ISA。先读 LC-3 再读 RISC-V，可以看清哪些是「指令集的共性」、哪些是「具体设计的取舍」。

## 与其他子模块的关系

- 指令与寄存器之上是[操作系统](../os/index.md)：进程切换、虚拟内存、中断都是在这一层被硬件支持、被系统调用的；
- 编译器把高级语言翻译成这里的指令（见[编译原理](../../compiler/index.md)）；
- 存储层次与缓存的行为决定了程序的实际性能，与[数据结构](../../ds/index.md)的局部性讨论互为因果。

## 教材来源

*计算机组成与设计：硬件/软件接口（RISC-V 版）*（Patterson & Hennessy，第 2 版中译）。
