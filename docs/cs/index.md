# 计算机

本模块收录 6 个方向、79 个知识点页面：从数据结构与算法（怎么算），到计算机系统与编译原理（算在什么之上、怎么变成机器码）。

| 方向 | 页面数 | 主要内容 |
| :--- | ---: | :--- |
| [数据结构](../ds/index.md) | 9 | 栈队列链表、散列表、二叉搜索树、红黑树、B 树、堆与可并堆、并查集 |
| [算法](../algo/index.md) | 14 | 渐进记号与递归式、随机与摊还分析、五种排序与选择、分治/动态规划/贪心 |
| [专题](../misc/index.md) | 6 | 位运算技巧、数论算法、字符串匹配、计算几何、NP 完全性、近似与随机算法 |
| [计算系统](../systems/index.md) | 34 | 计算机组成 9 页（ICS/LC-3）、操作系统 12 页、计算机网络 10 页 |
| [机器学习](../ml/index.md) | 8 | Bishop、Prince、D2L 三本书：概率视角、可视化视角、工程视角 |
| [编译原理](../compiler/index.md) | 8 | 文法与自动机、词法、LL/LR 分析、语法制导翻译、运行环境、代码优化 |

## 阅读顺序

**算法线**：[渐进记号](../algo/asymptotics.md) → [递归式](../algo/recurrences.md) → [随机分析](../algo/probabilistic.md) → [摊还分析](../algo/amortized.md) → [基本排序](../algo/elementary-sorting.md) → [快速排序](../algo/quicksort.md) → [堆排序](../algo/heapsort.md) → [线性时间选择](../algo/order-statistics.md) → [分治](../algo/divide-conquer.md) → [动态规划](../algo/dp.md) → [贪心](../algo/greedy.md)

**结构线**：[基础数据结构](../ds/elementary-ds.md) → [散列表](../ds/hash.md) → [二叉搜索树](../ds/bst.md) → [红黑树](../ds/red-black.md) → [B 树](../ds/btree.md) → [堆与可并堆](../ds/heap-ds.md) → [并查集](../ds/dsu.md)

**系统线**：[信息表示](../systems/ics/representation.md) → [数字逻辑结构](../systems/ics/logic-structures.md) → [冯·诺依曼模型](../systems/ics/von-neumann.md) → [LC-3 指令集](../systems/ics/isa-lc3.md) → [汇编与栈](../systems/ics/assembly.md) → [进程与线程](../systems/os/process.md) → [调度](../systems/os/scheduling.md) → [同步与互斥](../systems/os/sync.md) → [虚拟内存](../systems/os/virtual-memory.md) → [文件系统](../systems/os/filesystem.md) → [网络分层](../systems/network/layers.md)

图论既是最优化的近邻也是算法的分支，本站放在[数学](../math/index.md)模块；位运算、数论、字符串等工程技巧放在[专题](../misc/index.md)。

## 教材来源

算法导论（CLRS 中/英文）、算法心得、计算机系统概论（Patt & Patel）、操作系统概念（Silberschatz）、计算机网络：自顶向下方法（Kurose & Ross）、编译原理（陈意云 / 王生原等）。
