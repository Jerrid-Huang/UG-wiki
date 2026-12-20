# 数据结构

本区收录 19 个知识点页面，按「线性结构 → 树与图 → 排序 → 查找结构 → 有序结构 → 集合结构 → 存储管理」组织。算法的设计与分析见「算法」栏目，图上的结构见「图论」。

## 阅读顺序

[栈、队列、链表与根树](elementary-ds.md) → [线性表的顺序与链式实现](linear-list.md) → [栈与队列的应用](stack-queue-apps.md) → [数组与广义表](array-generalized-list.md) → [串与模式匹配](string-matching.md) → [树与二叉树](tree-binary.md) → [图的存储与遍历](graph-storage-traversal.md) → [内部排序](internal-sorting.md) → [外部排序](external-sorting.md) → [静态查找](static-search.md) → [散列表](hash.md) → [二叉搜索树与平衡树](bst.md) → [红黑树](red-black.md) → [B 树](btree.md) → [堆与可并堆](heap-ds.md) → [不相交集合（并查集）](dsu.md) → [跳表](morin-skiplist.md) → [整数结构与外存搜索：二进制 trie 与 B 树](morin-integer-external.md) → [动态存储管理](dynamic-memory.md)

线性结构部分先给出数组与链表的存储模型，再展开线性表的顺序/链式实现、栈与队列的应用；数组与广义表、串与模式匹配延续顺序存储与字符序列；树与二叉树、图的存储与遍历连接层次与图结构。内部排序与外部排序按数据能否全部装入内存区分；静态查找给出顺序、折半、分块与次优查找树；散列表、二叉搜索树、红黑树、B 树、堆、并查集、跳表与整数 trie 覆盖动态字典、优先队列与集合结构；动态存储管理讨论空闲块分配、回收与垃圾回收。

## 本区页面

| 页面 | 主要内容 |
| :--- | :--- |
| [栈、队列、链表与根树](elementary-ds.md) | 顺序表与链表、栈与队列（循环队列判空判满）、根树与二叉树表示、遍历 |
| [线性表的顺序与链式实现](linear-list.md) | 顺序表地址映射与插删平均移动次数、单链表头结点与建表、循环/双向链表、静态链表、有序表与一元多项式 |
| [栈与队列的应用](stack-queue-apps.md) | 数制转换、括号匹配、行编辑、迷宫求解、算符优先表达式求值、递归工作栈、链队列与循环队列、离散事件模拟 |
| [数组与广义表](array-generalized-list.md) | 数组的行优先地址映射、对称/三对角矩阵压缩存储、稀疏矩阵三元组与快速转置、广义表与头尾链表 |
| [串与模式匹配](string-matching.md) | 串的三种存储、BF 算法、KMP 的 next 与 nextval 函数、线性时间匹配证明、串操作应用 |
| [树与二叉树](tree-binary.md) | 二叉树性质与存储、遍历与重建、线索二叉树、树与森林转换、哈夫曼树与编码 |
| [图的存储与遍历](graph-storage-traversal.md) | 邻接矩阵/邻接表/十字链表/邻接多重表、DFS/BFS、Prim/Kruskal 与 Dijkstra 的数组实现 |
| [内部排序](internal-sorting.md) | 插入、交换、选择、归并、基数排序及其复杂度、稳定性与选择策略 |
| [外部排序](external-sorting.md) | 初始归并段、k 路平衡归并与归并趟数、败者树、置换-选择排序、最佳归并树 |
| [静态查找](static-search.md) | 顺序查找与监视哨、折半查找判定树与 ASL、次优查找树、分块查找与最优块长 |
| [散列表](hash.md) | 散列函数（除法/乘法/全域）、冲突处理（拉链、线性/二次探查、双重散列）、装载因子与性能 |
| [二叉搜索树与平衡树](bst.md) | BST 操作与形态、AVL 旋转、Treap 与随机平衡、旋转的正确性 |
| [红黑树](red-black.md) | 五条性质、插入与删除的修复、黑高与高度界、与 2-3-4 树的对应 |
| [B 树](btree.md) | 定义与最小度数、插入与分裂、删除与合并、磁盘 I/O 模型、B+ 树 |
| [堆与可并堆](heap-ds.md) | 二叉堆与建堆、优先队列、左偏树与斜堆、可并堆的 merge 复杂度 |
| [不相交集合（并查集）](dsu.md) | 按秩合并与路径压缩、Ackermann 反函数界、带权并查集、应用 |
| [跳表](morin-skiplist.md) | 多层链表与随机高度、期望 $O(\log n)$ 查找、插入与删除 |
| [整数结构与外存搜索：二进制 trie 与 B 树](morin-integer-external.md) | 二进制 trie、X-fast/Y-fast trie、外存模型与 BlockStore、B 树的 I/O 分析 |
| [动态存储管理](dynamic-memory.md) | 可利用空间表与三种拟合、边界标识法、伙伴系统、无用单元收集、存储紧缩 |