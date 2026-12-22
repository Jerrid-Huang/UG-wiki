# 计算机

本模块收录 3 个领域、5 个方向、139 个知识点页面：从数据结构与算法（怎么算），到计算机系统与编译原理（算在什么之上、怎么变成机器码），再到机器学习（怎么从数据中学习）。

## 计算机基础（47）

| 方向 | 页面数 | 主要内容 |
| :--- | ---: | :--- |
| [数据结构](ds/index.md) | 17 | 线性表、栈队列、串、数组广义表、树与二叉树、查找、散列表、二叉搜索树、红黑树、B 树、堆、并查集、动态存储管理 |
| [算法](algo/index.md) | 30 | 渐进记号与递归式、随机与摊还分析、排序与选择、分治/动态规划/贪心、图算法、进阶专题、算法专题 |

## 计算机系统（66）

| 方向 | 页面数 | 主要内容 |
| :--- | ---: | :--- |
| [计算机系统概论 (ICS)](systems/ics/index.md) | 9 | 信息表示、门电路与逻辑结构、冯·诺依曼模型、LC-3 指令集与汇编、栈与递归、I/O 与中断、C 与指针 |
| [计算机组成（RISC-V）](systems/co/index.md) | 8 | RISC-V 指令集、计算机算术、数据通路与控制、流水线、存储层次与 Cache、虚拟内存与 TLB、磁盘与 RAID、并行处理器 |
| [操作系统](systems/os/index.md) | 20 | 导论与结构、进程与线程、调度、同步与死锁、内存与虚拟内存、文件管理、I/O、保护与安全、虚拟化与云、移动嵌入式与系统实例 |
| [计算机网络](systems/network/index.md) | 15 | 分层与因特网、应用层、传输层、TCP 与拥塞控制、网络层、物理层、数据链路层、介质访问控制、无线与移动、安全、SDN/QUIC、多媒体 |
| [数据库系统](systems/db/index.md) | 14 | 关系模型与查询、SQL、数据库设计、查询处理与优化、存储引擎与索引、事务与并发、Oracle 编程与应用、分布式数据与一致性 |

完整目录见[计算机系统](systems/index.md)。

## 语言与智能（26）

| 方向 | 页面数 | 主要内容 |
| :--- | ---: | :--- |
| [编译原理](compiler/index.md) | 8 | 文法与自动机、词法、LL/LR 分析、语法制导翻译、运行环境、代码优化 |
| [机器学习](ml/index.md) | 18 | 概率与贝叶斯视角、几何与条件建模视角、工程实现视角，以及表示学习、近似推断与生成模型 |

## 阅读顺序

**算法线**：[渐进记号](algo/asymptotics.md) → [递归式](algo/recurrences.md) → [随机分析](algo/probabilistic.md) → [摊还分析](algo/amortized.md) → [基本排序](algo/elementary-sorting.md) → [快速排序](algo/quicksort.md) → [堆排序](algo/heapsort.md) → [线性时间选择](algo/order-statistics.md) → [分治](algo/divide-conquer.md) → [动态规划](algo/dp.md) → [贪心](algo/greedy.md)

**结构线**：[基础数据结构](ds/elementary-ds.md) → [散列表](ds/hash.md) → [二叉搜索树](ds/bst.md) → [红黑树](ds/red-black.md) → [B 树](ds/btree.md) → [堆与可并堆](ds/heap-ds.md) → [并查集](ds/dsu.md)

**图算法线**：[图的表示与遍历](ds/graph-storage-traversal.md) → [最小生成树](algo/graph/mst.md) → [单源最短路径](algo/graph/sssp.md) → [全源最短路径](algo/graph/apsp.md) → [最大流与最小割](algo/graph/maxflow.md) → [网络流理论](algo/graph/network-flow.md)

**系统线**：[信息表示](systems/ics/representation.md) → [数字逻辑结构](systems/ics/logic-structures.md) → [冯·诺依曼模型](systems/ics/von-neumann.md) → [LC-3 指令集](systems/ics/isa-lc3.md) → [汇编与栈](systems/ics/assembly.md) → [进程与线程](systems/os/process.md) → [调度](systems/os/scheduling.md) → [同步与互斥](systems/os/sync.md) → [虚拟内存](systems/os/virtual-memory.md) → [文件系统](systems/os/filesystem.md) → [网络分层](systems/network/layers.md)

图的结构理论归入[数学·图论](../math/graph/index.md)，图算法、位运算、数论、字符串等工程技巧归入[算法](algo/index.md)。
