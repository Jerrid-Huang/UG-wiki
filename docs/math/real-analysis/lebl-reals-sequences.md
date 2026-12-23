# 实数、序列与级数

分析学在 $\mathbb{R}$ 上只做三件事：比较大小、做四则运算、取**上确界**（supremum）。前两件由**有序域**（ordered field）一次打包，第三件由**确界原理**（least-upper-bound property）给出，而后者正是 $\mathbb{R}$ 与 $\mathbb{Q}$ 的分界。

本页是这块内容的地图：三张子页分别处理实数与上确界、数列与完备性、级数与收敛判别，此处只说明它们各自回答什么、按什么顺序读，以及共用哪些记号；三页的编号各自从 1 开始，跨页引用一律写页名与编号（如「[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的定理 1.1」）。

!!! tip "前置与后续"
    - 前置：[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md) 的集合语言、归纳法与 $\mathbb{N}$ 的良序性。
    - 后续：[连续与导数](lebl-continuity-derivative.md) 用[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的定理 2.1 与定理 3.1 把 $\varepsilon$-$N$ 换成 $\varepsilon$-$\delta$。
    - 后续：[Riemann 积分](lebl-integral.md) 用[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的 $\sup$ 与 $\inf$ 建立 Darboux 和的上、下积分。

## 本页内容

三张子页按「实数 → 极限 → 级数」分工，每页只承担一个认知任务：

| 页面 | 一句话内容 |
| :--- | :--- |
| [实数、绝对值与上确界](lebl-reals-sequences-supremum.md) | 有序域、确界原理、$\varepsilon$ 判据、绝对值与三角不等式、区间套（nested intervals） |
| [数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) | 极限（limit）的 $\varepsilon$-$N$ 定义、单调收敛、夹逼、子列（subsequence）、Bolzano–Weierstrass、Cauchy 判据 |
| [级数与收敛判别](lebl-reals-sequences-series.md) | 部分和（partial sum）、几何级数、比较与 $p$ 级数、比值与交错判别、绝对收敛（absolutely convergent） |

三页的依赖是单向的：确界原理（[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的定义 1.2）是全部收敛定理的唯一来源；该页由它得到 $\varepsilon$ 判据（命题 1.1）、Archimedean 性质（定理 1.1）与区间套定理（定理 3.1）。[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 再用这些工具得到单调收敛（定理 2.1）与 Bolzano–Weierstrass（定理 3.1），并把收敛改写成 Cauchy 判据（定理 4.1）；[级数与收敛判别](lebl-reals-sequences-series.md) 则把每条判别法都归结为「部分和序列收敛」。

本组只讨论实数项级数；幂级数与收敛半径在复分析中的对应见[解析函数的级数表示](../math-physics/series.md)。

## 阅读路线

三页依赖严格单向，没有可并行阅读的组合；前一页的结论就是后一页的工具：

1. [实数、绝对值与上确界](lebl-reals-sequences-supremum.md)：先把「有上界的非空数集必有最小上界」与三角不等式固定下来。它只用到有序域公理、确界原理与 $\mathbb{N}$ 的良序性，是本组唯一不依赖其它子页的一页；$\varepsilon$ 判据（命题 1.1）、Archimedean 性质（定理 1.1）与三角不等式（定理 2.1）是后面一切估计的原料，区间套定理（定理 3.1）则是抽取收敛子列的原料。
2. [数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md)：把「靠近」写成 $\varepsilon$-$N$（定义 1.1）；用[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的确界原理与 $\varepsilon$ 判据得到单调收敛（定理 2.1）与夹逼（引理 2.1），用[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的区间套定理（定理 3.1）证明[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的 Bolzano–Weierstrass（定理 3.1），最后用 Cauchy 判据（定理 4.1）把收敛改写成数列内部就能检验的性质。
3. [级数与收敛判别](lebl-reals-sequences-series.md)：把级数化归成部分和序列（定义 1.1）；[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的单调收敛定理（定理 2.1）与 Cauchy 判据（定理 4.1）在这里变成几何级数（定理 2.1）、比较判别（命题 2.1）、$p$ 级数（定理 3.1）、绝对收敛（定理 4.1）、比值判别（命题 4.1）与交错判别（命题 4.2）。

按页查主结论（引用时写页名与编号）：

- [实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的主结论：有序域（定义 1.1）、确界原理（定义 1.2）、$\varepsilon$ 判据（命题 1.1）、Archimedean 性质（定理 1.1）、绝对值与三角不等式（命题 2.1、定理 2.1）、区间套定理（定理 3.1）、$\sqrt2$ 的存在性（命题 4.1）。
- [数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的主结论：极限的 $\varepsilon$-$N$ 定义（定义 1.1）、唯一性与有界性（命题 1.1、命题 1.2）、单调收敛（定理 2.1）、夹逼（引理 2.1）、子列与极限点（定义 3.1、命题 3.1）、用子列判别发散（推论 3.1）、Bolzano–Weierstrass（定理 3.1）、Cauchy 判据（定理 4.1）。
- [级数与收敛判别](lebl-reals-sequences-series.md) 的主结论：部分和（定义 1.1）、通项趋于零（命题 1.1）、级数的 Cauchy 判据（定理 1.1）、几何级数（定理 2.1）、比较判别（命题 2.1）、$p$ 级数（定理 3.1）、绝对收敛（定义 4.1、定理 4.1）、比值与根值（命题 4.1）、交错判别（命题 4.2）。

## 约定与记号

- $\mathbb{R}$、$\mathbb{Q}$ 分别为实数域与有理数域；$\mathbb{N}=\{1,2,\ldots\}$；$\varepsilon$ 总表示正实数；$M$、$N$、$k$、$j$ 表示自然数。
- $S\subset\mathbb{R}$ 的上确界记作 $\sup S$、下确界（infimum）记作 $\inf S$；两者都可能不属于 $S$。
- 数列（sequence）记作 $\{x_n\}$，第 $n$ 项为 $x_n$；子列记作 $\{x_{n_k}\}$，其中 $n_1<n_2<\cdots$。
- 收敛（converges）记作 $x_n\to x$ 或 $\lim_{n\to\infty}x_n=x$。
- 级数（series）记作 $\sum_{n=1}^\infty x_n$（或 $\sum x_n$），它的部分和记作 $s_k=\sum_{n=1}^k x_n$。
- 单调递增指 $x_n\le x_{n+1}$ 对一切 $n$ 成立，单调递减指 $x_n\ge x_{n+1}$ 对一切 $n$ 成立。
- $|x-y|$ 一律读作 $x$ 与 $y$ 之间的距离，全部 $\varepsilon$ 估计都用它来写。
- 本组说「收敛」时总指按 $\varepsilon$-$N$ 定义收敛；Cauchy 列（Cauchy sequence）与收敛的等价性是 Cauchy 判据（[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的定理 4.1），不是定义的一部分。

!!! note "三页共有的易错点"
    - 量词次序：极限定义里的 $M$ 依赖 $\varepsilon$，先给 $\varepsilon$ 再找 $M$；不能先固定 $M$ 再要求对一切 $\varepsilon$ 成立。
    - 有界不保证收敛：$x_n=(-1)^n$ 有界但发散；单调收敛定理（[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的定理 2.1）里的单调性也不能去掉。
    - 通项趋于零只是级数收敛的必要条件：$\sum_{n=1}^\infty1/n$ 发散（[级数与收敛判别](lebl-reals-sequences-series.md) 的定理 3.1 后的注）。
    - Cauchy 判据依赖 $\mathbb{R}$ 的完备性：在 $\mathbb{Q}$ 内不成立（[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的定理 4.1 后的注）。

## 例题

!!! example "例 1（$0.999\ldots$ 究竟等于什么）"
    把 $0.999\ldots$ 读成级数 $\sum_{n=1}^\infty 9\cdot10^{-n}$，用三页的内容说明这个值确实存在并且等于 $1$。

??? note "解答"
    **目标**：把一个「无限小数」翻译成已经定义过的对象，再验证它的值。
    
    **第一步（翻译成部分和）**：由[级数与收敛判别](lebl-reals-sequences-series.md) 的定义 1.1，级数的值就是部分和序列的极限。部分和是
    
    $$s_k=\sum_{n=1}^k9\cdot10^{-n}=9\cdot\frac{10^{-1}(1-10^{-k})}{1-10^{-1}}=1-10^{-k}.$$
    
    **第二步（极限存在）**：$s_k=1-10^{-k}$ 对一切 $k$ 成立，故 $\{s_k\}$ 单调递增且以 $1$ 为上界。由[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的定理 2.1，$\{s_k\}$ 收敛，且极限等于 $\sup\{s_k:k\in\mathbb{N}\}$。
    
    **第三步（算出上确界）**：$1$ 是 $\{s_k\}$ 的上界。任给 $\varepsilon>0$，由[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的定理 1.1 取 $k$ 使 $k>1/\varepsilon$，则 $10^k\ge k>1/\varepsilon$，即 $1-s_k=10^{-k}<\varepsilon$。于是对任意 $b<1$，取 $\varepsilon=1-b$ 便有某个 $s_k>b$，即 $b$ 不是上界；故由确界的定义（[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的定义 1.2）得 $\sup\{s_k:k\in\mathbb{N}\}=1$。
    
    **第四步（与几何级数核对）**：同一结果也可由[级数与收敛判别](lebl-reals-sequences-series.md) 的定理 2.1 读出：取 $r=10^{-1}$，由该定理 $\sum_{n=0}^\infty r^n=\frac1{1-r}$，减去首项 $1$ 得 $\sum_{n=1}^\infty r^n=\frac r{1-r}$；于是 $\sum_{n=1}^\infty9\cdot10^{-n}=9\cdot\frac{10^{-1}}{1-10^{-1}}=1$。
    
    **结论**：级数存在且值为 $1$，即 $0.999\ldots=1$：两个记号写的是同一个实数。$\square$

## 相关页面

- [连续与导数](lebl-continuity-derivative.md)：用[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的定理 2.1 与定理 3.1 把 $\varepsilon$-$N$ 换成 $\varepsilon$-$\delta$，再证明闭区间上的整体性质。
- [Riemann 积分](lebl-integral.md)：Darboux 和的上积分、下积分正是对分划取上确界与下确界，可直接使用[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的 $\sup$ 与 $\inf$；可积性判据也依赖这些确界。
- [函数列与度量空间](lebl-function-sequences.md)：把[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的 Cauchy 判据（定理 4.1）抽成完备度量空间，并把级数推广成函数项级数。
- [向量范数与矩阵范数](../numerical-linear-algebra/norms.md)：三角不等式在有限维的推广，$|\cdot|$ 的公理变成范数公理。
