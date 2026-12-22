# 实数、序列与级数

分析学在 $\mathbb{R}$ 上只做三件事：比较大小、做四则运算、取上确界。前两件由「有序域」一次打包，第三件由「确界原理」给出，而后者正是 $\mathbb{R}$ 与 $\mathbb{Q}$ 的分界。

本页是这块内容的地图：三条主线各自成页，此处只说明它们各自回答什么问题、按什么顺序读。三个专题页都能独立阅读，但后面的页会反复引用前面页的编号，编号在每页内从 1 开始，所以不同专题页上同号的定理是不同的结论，引用时一律写明所在的专题页。

!!! tip "前置与后续"
    前置：[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md) 中的集合语言与归纳法。后续：[连续与导数](lebl-continuity-derivative.md) 把 $\varepsilon$-$N$ 换成 $\varepsilon$-$\delta$，[Riemann 积分](lebl-integral.md) 继续使用上、下确界；范数形式的不等式见[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)。

## 本页内容

| 页面 | 一句话内容 |
| :--- | :--- |
| [实数、绝对值与上确界](lebl-reals-sequences-supremum.md) | 有序域、确界原理、$\varepsilon$ 判据、绝对值与三角不等式、区间套 |
| [数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) | 极限的 $\varepsilon$-$N$ 定义、单调收敛、子列、Bolzano–Weierstrass、Cauchy 判据 |
| [级数与收敛判别](lebl-reals-sequences-series.md) | 部分和、几何级数、比较与 $p$ 级数、比值与交错判别、绝对收敛 |

三页的依赖是单向的：确界原理是全部收敛定理的唯一来源，单调收敛定理与 Cauchy 判据由它导出，而级数的四类判别法最后都归结为「部分和序列收敛」。所以不要跳读：极限页的每个证明都会引用上确界页的编号，级数页又会引用前两页的编号。

## 阅读路线

1. [实数、绝对值与上确界](lebl-reals-sequences-supremum.md)：先把「有上界的非空数集必有最小上界」与三角不等式固定下来，这是后面一切估计的原料。
2. [数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md)：把「靠近」写成 $\varepsilon$-$N$，再用确界原理得到单调收敛、夹逼、Bolzano–Weierstrass 与 Cauchy 判据。
3. [级数与收敛判别](lebl-reals-sequences-series.md)：把级数化归成部分和序列，前两步的工具在这里变成四条判别法。

## 约定与记号

- $\mathbb{N}$ 从 $1$ 开始，$\varepsilon$ 总表示正实数，$M$、$N$、$k$、$j$ 表示自然数。
- $S\subset\mathbb{R}$ 的上确界记作 $\sup S$、下确界记作 $\inf S$；两者都可能不属于 $S$。
- 数列记作 $\{x_n\}$，级数记作 $\sum_{n=1}^\infty x_n$，它的部分和记作 $s_k$。
- $|x-y|$ 一律读作 $x$ 与 $y$ 之间的距离，全部 $\varepsilon$ 估计都用它来写。

## 例题

!!! example "例 1（$0.999\ldots$ 究竟等于什么）"
    把 $0.999\ldots$ 读成级数 $\sum_{n=1}^\infty 9\cdot10^{-n}$，用三页的内容说明这个值确实存在并且等于 $1$。

??? note "解答"
    **目标**：把一个「无限小数」翻译成已经定义过的对象，再验证它的值。
    
    部分和是 $s_k=\sum_{n=1}^k9\cdot10^{-n}=1-10^{-k}$，这是等比求和的直接计算（[级数与收敛判别](lebl-reals-sequences-series.md) 的几何级数）。$\{s_k\}$ 单调递增且以 $1$ 为上界，故由单调收敛定理（[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md)）它收敛，极限等于 $\sup\{s_k:k\in\mathbb{N}\}$，而这个上确界的存在性由确界原理（[实数、绝对值与上确界](lebl-reals-sequences-supremum.md)）保证。
    
    再验证这个上确界就是 $1$：$1$ 是上界；任给 $\varepsilon>0$，由 Archimedean 性质取 $k$ 使 $10^k>1/\varepsilon$，则 $1-s_k=10^{-k}<\varepsilon$。于是 $\sup\{s_k\}=1$，即 $0.999\ldots=1$：两个记号写的是同一个实数。

!!! example "例 2（精度可以取成 $1/k$）"
    证明：$\{x_n\}$ 收敛到 $0$ 当且仅当对每个 $k\in\mathbb{N}$ 存在 $M$ 使 $n\ge M$ 时 $|x_n|<1/k$。

??? note "解答"
    **目标**：说明极限定义里的「对一切 $\varepsilon>0$」与「对一切 $1/k$」是同一件事。
    
    设 $x_n\to0$。任给 $k\in\mathbb{N}$，取 $\varepsilon=1/k>0$，由收敛的定义（[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的定义 1.1）得到相应的 $M$，于是 $n\ge M$ 时 $|x_n|<1/k$。
    
    反过来，设条件成立。任给 $\varepsilon>0$，由 Archimedean 性质（[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的定理 1.1）取 $k$ 使 $1/k<\varepsilon$，并取该 $k$ 对应的 $M$，则 $n\ge M$ 时 $|x_n|<1/k<\varepsilon$，故 $x_n\to0$。这条等价性说明：验证收敛时把 $\varepsilon$ 换成一列具体的 $1/k$ 不会损失力量。

## 相关页面

- [连续与导数](lebl-continuity-derivative.md)：把数列极限换成函数极限，得到介值定理与中值定理。
- [Riemann 积分](lebl-integral.md)：Darboux 和的上、下确界正是这一组页面的 $\sup$ 与 $\inf$ 的直接应用。
- [函数列与度量空间](lebl-function-sequences.md)：把 Cauchy 判据抽成完备度量空间，把级数推广成函数项级数。
- [向量范数与矩阵范数](../numerical-linear-algebra/norms.md)：三角不等式在有限维的推广，$|\cdot|$ 的公理变成范数公理。
- [解析函数的级数表示](../math-physics/series.md)：幂级数与收敛半径在复分析中的对应。
- [预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)：本组页面用到的归纳法、集合记号与可数性。
