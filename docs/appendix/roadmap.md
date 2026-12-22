# 学习路线图

505 个知识点页面不必按顺序读。这一页给出**先修依赖**与五条推荐路线，按你的目标选一条走即可。

!!! tip "前置与后续"
    本页是全站导航，无前置知识。后续：按选定路线阅读各知识页面；术语速查见[术语表（中英对照）](glossary.md)。

## 1. 全局依赖关系

```text
数学基础                         算法基础                      系统基础
├─ 集合与映射                    ├─ 渐进记号                   ├─ 信息表示
│   └─ 数理逻辑                  │   └─ 递归式                 │   └─ 数字逻辑
├─ 复数与解析函数                ├─ 排序与选择                 │       └─ 冯·诺依曼
│   └─ 复积分 → 留数             │   └─ 数据结构                │           └─ 指令集/汇编
│       └─ 积分变换 → Green       │       └─ 算法设计（DP/贪心） │               └─ 操作系统
├─ 线性代数与数值线性代数        │           └─ 图算法          │                   └─ 文件/虚拟内存
│   └─ 数值分析                  │               └─ 网络流    └─ 计算机网络
├─ 概率与随机过程                └─ 算法专题（数论/字符串/几何/NP）
├─ 最优化（凸集 → 凸函数 → 最优性/对偶 → 算法）
├─ 图论（结构理论）              └─ 电子与信息：电路分析 → 模拟/数字电路 → 信号与系统
└─ 图算法（归入算法）
```

依赖的基本原则：**先离散后连续、先确定性后随机、先单机后网络**。同一层内的页面可以并行阅读。

## 2. 路线 A：算法竞赛 / 算法工程师

| 阶段 | 页面 | 目标 |
| :--- | :--- | :--- |
| 1 | [渐进记号](../cs/algo/asymptotics.md) → [递归式](../cs/algo/recurrences.md) → [摊还分析](../cs/algo/amortized.md) | 会算复杂度、会解递归式 |
| 2 | [简单排序](../cs/algo/elementary-sorting.md) → [快速排序](../cs/algo/quicksort.md) → [堆排序](../cs/algo/heapsort.md) → [线性时间排序](../cs/algo/linear-sorting.md) | 掌握排序族与下界 |
| 3 | [栈队列链表](../cs/ds/elementary-ds.md) → [散列表](../cs/ds/hash.md) → [二叉搜索树](../cs/ds/bst.md) → [红黑树](../cs/ds/red-black.md) → [并查集](../cs/ds/dsu.md) | 能手写基础数据结构 |
| 4 | [分治](../cs/algo/divide-conquer.md) → [动态规划](../cs/algo/dp.md) → [贪心](../cs/algo/greedy.md) | 三大设计范式 |
| 5 | [图遍历](../math/graph/graph-basic.md) → [最小生成树](../cs/algo/graph/mst.md) → [最短路](../cs/algo/graph/sssp.md) → [最大流](../cs/algo/graph/maxflow.md) | 图算法主线 |
| 6 | [数论](../cs/algo/topics/number-theory.md) → [字符串](../cs/algo/topics/string.md) → [计算几何](../cs/algo/topics/geometry.md) → [NP 完全性](../cs/algo/topics/np.md) | 专题补全 |

## 3. 路线 B：计算机系统 / 后端工程师

| 阶段 | 页面 | 目标 |
| :--- | :--- | :--- |
| 1 | [信息表示](../cs/systems/ics/representation.md) → [数字逻辑](../cs/systems/ics/logic-structures.md) → [冯·诺依曼](../cs/systems/ics/von-neumann.md) → [LC-3](../cs/systems/ics/isa-lc3.md) | 建立“程序如何跑在硬件上”的直觉 |
| 2 | [汇编与栈](../cs/systems/ics/assembly.md) → [C 语言](../cs/systems/ics/c-programming.md) → [指针与动态结构](../cs/systems/ics/pointers.md) | 理解调用约定与内存布局 |
| 3 | [操作系统导论](../cs/systems/os/intro.md) → [进程](../cs/systems/os/process.md) → [调度](../cs/systems/os/scheduling.md) → [同步](../cs/systems/os/sync.md) → [死锁](../cs/systems/os/deadlock.md) | 并发与调度 |
| 4 | [内存管理](../cs/systems/os/memory.md) → [虚拟内存](../cs/systems/os/virtual-memory.md) → [文件系统](../cs/systems/os/filesystem.md) → [I/O](../cs/systems/os/io-storage.md) | 存储栈 |
| 5 | [分层体系](../cs/systems/network/layers.md) → [应用层](../cs/systems/network/application.md) → [传输层](../cs/systems/network/transport.md) → [TCP](../cs/systems/network/tcp.md) | 网络主线 |
| 6 | [网络层](../cs/systems/network/network-layer.md) → [路由](../cs/systems/network/routing.md) → [链路层](../cs/systems/network/link.md) → [安全](../cs/systems/network/security.md) | 端到端打通 |
| 7 | [编译原理](../cs/compiler/intro.md) → [文法](../cs/compiler/grammar.md) → [词法](../cs/compiler/lexer.md) → [LL](../cs/compiler/ll.md) → [LR](../cs/compiler/lr.md) | 看懂语言实现 |

## 4. 路线 C：数学 / 计算科学

| 阶段 | 页面 | 目标 |
| :--- | :--- | :--- |
| 1 | [复数](../math/math-physics/complex.md) → [解析函数](../math/math-physics/analytic.md) → [复积分](../math/math-physics/integration.md) → [留数](../math/math-physics/residue.md) | 复变函数基本功 |
| 2 | [范数](../math/numerical-linear-algebra/norms.md) → [Gauss/LU](../math/numerical-linear-algebra/gauss-lu.md) → [QR](../math/numerical-linear-algebra/orthogonal-qr.md) → [SVD](../math/numerical-linear-algebra/svd.md) | 数值线性代数 |
| 3 | [误差分析](../math/numerical-analysis/error-arithmetic.md) → [插值](../math/numerical-analysis/interpolation.md) → [数值积分](../math/numerical-analysis/numerical-integration.md) → [ODE](../math/numerical-analysis/ode.md) | 数值分析主线 |
| 4 | [概率引论](../math/probability/basics.md) → [Poisson](../math/probability/poisson.md) → [Markov 链](../math/probability/markov-chain.md) → [Brown 运动](../math/probability/brownian.md) → [鞅](../math/probability/martingale.md) | 随机过程 |
| 5 | [图论基本概念](../math/graph/basics.md) → [树](../math/graph/trees.md) → [网络流](../cs/algo/graph/network-flow.md) → [图矩阵](../math/graph/graph-matrix.md) | 图论与谱方法 |
| 6 | [定解问题](../math/math-physics/pde-modeling.md) → [分离变量](../math/math-physics/separation.md) → [特殊函数](../math/math-physics/special-functions.md) → [Green 函数](../math/math-physics/integral-transform.md) | 数学物理方程 |

## 5. 路线 D：最优化 / 机器学习

| 阶段 | 页面 | 目标 |
| :--- | :--- | :--- |
| 1 | [机器学习与最优化](../math/opt/intro.md) → [凸集](../math/opt/convex-sets.md) → [凸函数](../math/opt/convex-functions.md) | 优化语言与凸性基础 |
| 2 | [最优性条件](../math/opt/optimality.md) → [对偶理论](../math/opt/duality.md) | 一阶/二阶条件、KKT 与对偶 |
| 3 | [梯度下降法](../math/opt/gradient-descent.md) → [梯度类方法与加速](../math/opt/gradient-accelerated.md) → [牛顿法](../math/opt/newton.md) | 确定性一阶与二阶方法 |
| 4 | [对偶算法](../math/opt/dual-algorithms.md) → [增广拉格朗日函数法](../math/opt/alm.md) → [交替方向乘子法](../math/opt/admm.md) | 约束与分解算法 |
| 5 | [随机优化算法](../math/opt/sgd.md) → [方差缩减与前沿](../math/opt/variance-reduction.md) | 大规模随机方法 |

前置是[范数](../math/numerical-linear-algebra/norms.md)与[最小二乘](../math/numerical-linear-algebra/least-squares.md)；若只关心求解器怎么用，可直接从阶段 3 开始，遇到 KKT 再回补阶段 2。

## 6. 路线 E：电子与信号

| 阶段 | 页面 | 目标 |
| :--- | :--- | :--- |
| 1 | [电阻电路与网络定理](../electronics/circuits/resistive-networks.md) → [一阶与二阶暂态](../electronics/circuits/transient-analysis.md) → [正弦稳态与相量法](../electronics/circuits/ac-phasors.md) | 会用节点/网孔法、相量法与暂态三要素 |
| 2 | [模拟电子技术基础](../electronics/analog/semiconductor.md) → [BJT](../electronics/analog/bjt.md) → [FET](../electronics/analog/mosfet.md) → [反馈放大电路](../electronics/analog/feedback.md) | 从小信号模型到负反馈 |
| 3 | [数制与逻辑代数](../electronics/digital/number-systems.md) → [组合逻辑电路](../electronics/digital/combinational.md) → [时序逻辑电路](../electronics/digital/sequential.md) | 会分析与设计组合/时序电路 |
| 4 | [信号与系统基本概念](../electronics/signals/basic-concepts.md) → [LTI 系统与卷积](../electronics/signals/lti-convolution.md) → [连续时间傅里叶变换](../electronics/signals/ctft.md) | 建立时域与频域两套语言 |
| 5 | [采样与重建](../electronics/signals/sampling.md) → [拉普拉斯变换](../electronics/signals/laplace.md) → [z 变换](../electronics/signals/z-transform.md) | 打通连续/离散变换与采样 |

电路分析是模拟、数字与信号共用的网络语言；场与波的物理背景见[电磁学](../physics/electromagnetism/index.md)。

## 7. 阶段自检

??? note "每阶段结束后的自检清单（点击展开）"
    **算法线**：能否在 20 分钟内写出正确且复杂度达标的快排、堆排、Dijkstra、并查集？能否对一道新题判断是 DP 还是贪心，并给出状态定义与正确性证明？

    **系统线**：能否解释一次 `read()` 系统调用从用户态到磁盘再返回的完整路径？能否画出 TCP 三次握手与拥塞窗口随时间变化的曲线？

    **数学线**：能否独立证明 Cauchy 积分定理、Gauss 消元的舍入误差界、Markov 链平稳分布存在性？能否把一个 PDE 定解问题用分离变量法解到级数形式？

## 8. 跨学科连接

- **图论 ↔ 算法**：[网络流](../cs/algo/graph/network-flow.md) 与 [最大流](../cs/algo/graph/maxflow.md) 是同一套理论的两种讲法；
- **数值线性代数 ↔ 机器学习**：[SVD](../math/numerical-linear-algebra/svd.md) 的低秩逼近是降维与推荐系统的基础；
- **随机过程 ↔ 网络**：[Poisson 过程](../math/probability/poisson.md) 是排队论与网络流量建模的起点；
- **数理逻辑 ↔ 编译原理**：[命题/谓词演算](../math/logic/propositional.md) 是语法分析与形式语义的理论源头；
- **数字电路 ↔ 计算机系统**：[触发器](../electronics/digital/latches.md) 与 [时序逻辑](../electronics/digital/sequential.md) 直接支撑 [冯·诺依曼模型](../cs/systems/ics/von-neumann.md) 的寄存器与存储器；
- **量子物理 ↔ 信息**：[量子比特](../physics/quantum/qubit.md) 把 [自旋](../physics/quantum/spin.md) 与 [量子技术](../physics/quantum/quantum-tech.md) 连接起来。

## 相关页面

- [术语表](glossary.md)
- [阅读指南](../guide.md)
