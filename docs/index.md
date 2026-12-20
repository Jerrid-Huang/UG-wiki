# 知识库

数学、物理、计算机三大模块共 **505** 个知识点，按**知识主题**组织、按认知顺序排列，**所有证明默认折叠**，适合快速查阅与系统复习。

<div class="grid cards" markdown>

-   :material-calculus: __[数学](math/index.md)__

    数理逻辑、数值线性代数、数值分析、概率与随机过程、数学物理方法、最优化、图论、线性代数、实分析、微积分、常微分方程、形式逻辑（239 页）。

-   :material-atom: __[物理](physics/index.md)__

    经典力学、光学、电磁学、原子与近代物理、信号与系统、量子物理、量子力学、热力学、电子（132 页）。

-   :material-laptop: __[计算机](cs/index.md)__

    数据结构、算法、专题、计算系统（ICS / 组成 / 操作系统 / 网络 / 数据库）、编译原理、机器学习（134 页）。

</div>

## 模块一览

| 模块 | 子模块 | 页面数 |
| :--- | :--- | ---: |
| **数学**（239） | [数学分析](math/analysis/index.md) 16 · [数理逻辑](math/logic/index.md) 6 · [形式逻辑](math/logic-formal/index.md) 2 · [线性代数](math/linear-algebra/index.md) 19 · [实分析](math/real-analysis/index.md) 14 · [常微分方程](math/ode/index.md) 7 · [泛函分析](math/functional-analysis/index.md) 6 · [微积分](math/calculus/index.md) 11 · [数值线性代数](math/numerical-linear-algebra/index.md) 8 · [数值分析](math/numerical-analysis/index.md) 10 · [概率与随机过程](math/probability/index.md) 14 · [数学物理方法](math/math-physics/index.md) 11 · [最优化](opt/index.md) 49 · [机器学习数学基础](math/ml-math/index.md) 6 · [统计学](math/statistics/index.md) 10 · [复变函数](math/complex-analysis/index.md) 17 · [图论](graph/index.md) 16 · [运筹学](or/index.md) 17 | 239 |
| **物理**（132） | [经典力学](physics/mechanics/index.md) 13 · [光学](physics/optics/index.md) 10 · [电磁学](physics/electromagnetism/index.md) 17 · [原子与近代物理](physics/modern/index.md) 9 · [量子物理](physics/quantum/index.md) 11 · [量子力学](physics/qm/index.md) 21 · [热力学](physics/thermal/index.md) 3 · [信号与系统](physics/signals/index.md) 9 · [电子](electronics/index.md) 39 | 132 |
| **计算机**（134） | [数据结构](ds/index.md) 19 · [算法](algo/index.md) 16 · [专题](misc/index.md) 7 · [计算系统](systems/index.md) 66（[系统概论](systems/ics/index.md) 9 / [组成](systems/co/index.md) 8 / [操作系统](systems/os/index.md) 20 / [网络](systems/network/index.md) 15 / [数据库](systems/db/index.md) 14）· [编译原理](compiler/index.md) 8 · [机器学习](ml/index.md) 18 | 134 |

另有[阅读指南](guide.md)、[附录](appendix/index.md)（全站索引、符号表、术语表、学习路线图）与[关于本站](about.md)。

## 本站怎么用

!!! tip "折叠即证明"
    每一条定理、引理、命题之后都紧跟一个灰色的**折叠块**，标题为“证明”“推导”或“解答”。
    默认收起，点击标题即可展开——先把结论读通，需要细节时再展开证明，这是本站的基本阅读节奏。

**三步定位一个知识点**

1. 顶部导航分**数学 / 物理 / 计算机**三大模块，每个模块下再分若干子模块（见上表），进入页面后左侧是该子模块全部页面的目录；
2. 页面内按“定义 → 直觉 → 定理 → 证明（折叠） → 例题 → 习题”的顺序组织，右侧目录可跳到任意小节；
3. 页面底部给出**相关页面**（先修、后续与对照页），可沿知识依赖继续阅读。

## 页面约定

| 元素 | 写法 | 含义 |
| :--- | :--- | :--- |
| 蓝色框 | `!!! abstract "定理 1.2（名称）"` | 定义、定理、命题等**结论性内容**，始终展开 |
| 灰色折叠块 | `??? note "证明"` | 证明、推导、解答，**默认折叠** |
| 绿色框 | `!!! example "例 1"` | 例题陈述，解答放在其后的折叠块里 |

## 站点规模

- 覆盖数理逻辑、数值分析、数值线性代数、概率与随机过程、数学物理方法、最优化、图论、量子物理、数字与模拟电路、数据结构、算法、计算系统、编译原理、机器学习等方向；
- **505** 个知识点页面，分属 **3** 大模块、**33** 个子模块；
- 全部公式使用 MathJax 渲染，全部证明可折叠，全部交叉链接可点击。

!!! note "关于本站"
    各知识点统一记号与叙述顺序，补齐动机、直觉与例题，并把所有证明移入折叠块；
    站点来源、制作流程与维护说明见[关于本站](about.md)。
