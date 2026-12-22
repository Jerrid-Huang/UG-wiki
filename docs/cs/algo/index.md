# 算法

本区收录 30 个知识点页面，按「复杂度与分析 → 排序与选择 → 算法设计 → 图算法 → 进阶专题 → 算法专题」组织。数据结构见[数据结构](../ds/index.md)，图的结构理论见[图论](../../math/graph/index.md)。

## 阅读顺序

**复杂度与分析**：[渐进记号与算法分析](asymptotics.md) → [递归式与主定理](recurrences.md) → [概率分析与随机化算法](probabilistic.md) → [摊还分析](amortized.md)

**排序与选择**：[简单排序与比较排序下界](elementary-sorting.md) → [快速排序](quicksort.md) → [堆排序与优先队列](heapsort.md) → [线性时间排序](linear-sorting.md) → [顺序统计量](order-statistics.md) → [内部排序](internal-sorting.md) → [外部排序](external-sorting.md)

**算法设计**：[分治法](divide-conquer.md) → [动态规划](dp.md) → [贪心算法](greedy.md)

先读复杂度与分析，后面每一页的复杂度结论都要用它；排序是设计技术的试炼场（分治、堆、随机化、下界），前五页按单算法专题展开，[内部排序](internal-sorting.md) 再把五类方法收拢成统一的 C 实现与横向对照；三种设计技术按「重叠子问题 → 最优子结构 → 贪心选择性质」的顺序递进。

**图算法**：[图的存储与遍历](../ds/graph-storage-traversal.md) → [最小生成树](graph/mst.md) → [单源最短路径](graph/sssp.md) → [全源最短路径](graph/apsp.md) → [网络流理论](graph/network-flow.md) → [最大流与最小割](graph/maxflow.md) → [最大流与最小割的应用](graph/erickson-flow-app.md)

**进阶专题**：三项相互独立，可按兴趣选读：[多项式与快速傅里叶变换](fft.md) 把分治与转换技巧推到 $\Theta(n\lg n)$ 的多项式乘法；[在线算法与竞争比](online-algorithms.md) 讨论只有过去信息时的竞争比与随机化；[回溯法](erickson-backtracking.md) 给出解空间树上的系统搜索与剪枝。

**算法专题**：[位运算技巧](topics/bit-tricks.md)、[数论算法](topics/number-theory.md)、[字符串匹配](topics/string.md)、[计算几何](topics/geometry.md)、[组合计数](topics/counting.md)、[NP 完全性](topics/np.md)、[近似算法与随机算法](topics/approximation.md)。详见[算法专题](topics/index.md)。

## 本区页面

| 页面 | 主要内容 |
| :--- | :--- |
| **复杂度与分析** | |
| [渐进记号与算法分析](asymptotics.md) | Θ/O/Ω 的定义与运算、常见函数的阶、循环不变式与复杂度分析实例、渐进记号的使用陷阱 |
| [递归式与主定理](recurrences.md) | 代入法、递归树、主定理及其证明、Akra–Bazzi 与常见递归式 |
| [概率分析与随机化算法](probabilistic.md) | 指示器随机变量、雇用问题、生日悖论、随机排列、概率方法、随机化快排、Las Vegas 与 Monte Carlo |
| [摊还分析](amortized.md) | 聚合分析、记账法、势能法；动态表与二进制计数器 |
| **排序与选择** | |
| [简单排序与比较排序下界](elementary-sorting.md) | 插入/冒泡/归并排序、逆序对、决策树下界 |
| [快速排序](quicksort.md) | 划分、期望复杂度、随机化、三路划分与工程优化 |
| [堆排序与优先队列](heapsort.md) | 堆的性质、建堆、排序、优先队列操作 |
| [线性时间排序](linear-sorting.md) | 计数排序、基数排序、桶排序及其适用条件 |
| [顺序统计量](order-statistics.md) | 最小/最大值、期望线性时间选择、最坏线性时间（中位数的中位数） |
| [内部排序](internal-sorting.md) | 插入、交换、选择、归并、基数排序及其复杂度、稳定性与选择策略 |
| [外部排序](external-sorting.md) | 初始归并段、k 路平衡归并与归并趟数、败者树、置换-选择排序、最佳归并树 |
| **算法设计** | |
| [分治法](divide-conquer.md) | 分治三步骤、最大子数组、Strassen 矩阵乘法、FFT、主定理定界 |
| [动态规划](dp.md) | 最优子结构与重叠子问题、备忘录、背包/LCS/LIS/区间 DP、状态设计与优化 |
| [贪心算法](greedy.md) | 贪心选择性质与最优子结构、活动选择、Huffman、拟阵 |
| **图算法** | |
| [最小生成树](graph/mst.md) | 割性质与环性质、Kruskal、Prim、Borůvka、正确性证明与复杂度 |
| [单源最短路径](graph/sssp.md) | Dijkstra、Bellman–Ford、SPFA、DAG 最短路、负环检测、差分约束 |
| [全源最短路径](graph/apsp.md) | Floyd–Warshall、Johnson 重赋权、矩阵乘法与 min-plus 闭包 |
| [网络流理论](graph/network-flow.md) | 最大流最小割定理、Ford–Fulkerson、Dinic、最小费用流、匹配建模 |
| [最大流与最小割](graph/maxflow.md) | 残量网络与增广路、Dinic 与 ISAP 实现、割的构造、常见建模 |
| [最大流与最小割的应用](graph/erickson-flow-app.md) | 路径族、匹配、项目选择、元组选择与图像分割 |
| **进阶专题** | |
| [多项式与快速傅里叶变换](fft.md) | 系数表示与点值表示、单位复根三条引理、DFT/FFT 分治、逆 DFT、卷积定理与 $\Theta(n\lg n)$ 乘法 |
| [在线算法与竞争比](online-algorithms.md) | 竞争比定义、滑雪租赁的两界、LRU 与 $\Omega(k)$ 下界、随机化 MARKING、在线二分匹配 |
| [回溯法](erickson-backtracking.md) | 递归框架与解空间树、子集和/排列/$n$ 皇后、剪枝与分支限界 |
| **算法专题** | |
| [位运算技巧](topics/bit-tricks.md) | 补码与移位、lowbit、位掩码枚举子集、popcount、位并行技巧 |
| [数论算法](topics/number-theory.md) | 整除与 gcd、扩展 Euclid、模运算与快速幂、素性测试与因子分解、中国剩余定理、RSA |
| [字符串匹配](topics/string.md) | 朴素匹配、KMP 与前缀函数、Z 函数、AC 自动机、后缀数组与后缀自动机 |
| [计算几何](topics/geometry.md) | 向量与叉积、线段相交、凸包（Graham/Andrew）、点在多边形内、最近点对 |
| [组合计数](topics/counting.md) | 加法/乘法原理、排列组合、容斥、Catalan 数、生成函数与群作用 |
| [NP 完全性](topics/np.md) | 判定问题与归约、P/NP/NPC、SAT 与 3-SAT、常见归约链、NP 难 |
| [近似算法与随机算法](topics/approximation.md) | 近似比、顶点覆盖与集合覆盖、TSP 近似、随机化与去随机化 |
