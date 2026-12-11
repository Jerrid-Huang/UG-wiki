# 一元函数微分学

一元微分学的全部内容可以概括成一句话：用一条直线局部替代一条曲线，再把这种替代的阶数与误差管起来。极限提供「替代」的严格语言，导数给出替代用的斜率，中值定理把一点处的斜率换回整段的增量，Taylor 公式则把「一条直线」升级成「$n$ 次多项式加一个可控余项」。本页给出这条线索的地图，具体的计算与证明分布在下面三页。

!!! tip "前置与后续"
    前置：实数与数列极限的严格讨论在[实数系与数列](../real-analysis/lebl-reals-sequences.md)，连续与导数的一般框架在[连续性与导数](../real-analysis/lebl-continuity-derivative.md)。后续：把线性替代换成梯度与 Hessian 见[多元函数微分学](multivariable-differential.md)；把 Taylor 多项式推成无穷级数见[无穷级数与傅里叶展开](series.md)；把求导法则用于含导数的方程见[一阶常微分方程](../ode/ode-first-order.md)。

## 本页内容

三页按「极限 → 导数与中值定理 → Taylor 与极值」排列，前者的结论是后者的已知条件：

| 页面 | 主要内容 |
| :--- | :--- |
| [极限与连续](single-variable-differential-limits.md) | ε-δ 定义与四则运算、夹逼准则、两个重要极限、等价无穷小替换、连续与间断点分类、闭区间上的整体性质 |
| [导数与中值定理](single-variable-differential-derivative.md) | 导数与微分、链式法则、高阶导数、Fermat–Rolle–Lagrange–Cauchy 四个定理、洛必达法则 |
| [Taylor 展开与极值](single-variable-differential-taylor.md) | Taylor 公式与两种余项、常用展开、单调性与极值判别、凹凸与拐点 |

## 三条线索

- **替代**：[极限与连续](single-variable-differential-limits.md) 把「$f(x)$ 靠近 $A$」写成不等式，于是「局部看像什么」第一次有了可计算的判据。
- **斜率**：[导数与中值定理](single-variable-differential-derivative.md) 用差商的极限给出这条直线的斜率，并用中值定理保证它在一整段上至少被取到一次。
- **误差**：[Taylor 展开与极值](single-variable-differential-taylor.md) 把余项写成 $\frac{f^{(n+1)}(\xi)}{(n+1)!}(x-x_0)^{n+1}$，误差有多大从此可以估计，而不只是「趋于零」。

这条线索的枢纽是中值定理：没有它，导数只是某点的数；有了它，导数才能换回整段的增量，Taylor 公式的余项也才有 $\xi$ 可写。

## 记号与约定

三页共用一套记号，遇到不熟悉的符号回到这张表：

| 记号 | 含义 |
| :--- | :--- |
| $f'(x_0)$、$f'_+(x_0)$、$f'_-(x_0)$ | 导数、右导数、左导数，都是差商的极限 |
| $\mathrm{d}y$ | 微分，即函数增量的线性主部 |
| $f^{(n)}$ | $n$ 阶导数，$f^{(0)}=f$ |
| $o(g)$、$O(g)$ | 比 $g$ 高阶的无穷小、被 $g$ 的同阶量控制住 |
| $f\in C^k(I)$ | $f$ 在区间 $I$ 上有 $k$ 阶连续导数 |

## 阅读顺序

按 [极限与连续](single-variable-differential-limits.md) → [导数与中值定理](single-variable-differential-derivative.md) → [Taylor 展开与极值](single-variable-differential-taylor.md) 的顺序读：中值定理链的第一环（可导蕴含连续）就来自极限那一页，而最后一页把「一次替代」升级成 $n$ 次，并用它读出图象的形状。

三页都按「先算例、后证明」组织：计算部分可以直接跳读，证明部分建议按页首的「前置与后续」逐条核对引用，因为同一个结论常常在后面被当成已知条件。

## 例题

!!! example "例 1.1（三页各取一个工具）"
    计算 $\lim_{x\to0}\dfrac{1-\cos x}{x^2}$，并说明它属于哪一页的范围。

??? note "解答"
    用等价无穷小 $1-\cos x\sim\dfrac{x^2}{2}$（[极限与连续](single-variable-differential-limits.md)的定义 3.1），原式 $=\lim_{x\to0}\dfrac{x^2/2}{x^2}=\dfrac{1}{2}$。
    
    同一题也可以按 [Taylor 展开与极值](single-variable-differential-taylor.md) 的推论 2.1 展开 $\cos x=1-\dfrac{x^2}{2}+o(x^2)$ 得到；若把分母换成 $x^4$，就必须把两个函数都保留到四阶，这正是「阶数要够」那条经验。

## 相关页面

- [微积分](index.md)：本区的总览与阅读顺序。
- [多元函数微分学](multivariable-differential.md)：把导数换成梯度、把 Taylor 公式换成 Hessian。
- [无穷级数与傅里叶展开](series.md)：Taylor 系数推到无穷项后的收敛半径与展开。
- [重积分与场论公式](multiple-integrals.md)：把一元的换元与分部换成 Jacobi 因子与散度。
- [连续性与导数](../real-analysis/lebl-continuity-derivative.md)：连续、可导与单调性的更一般处理。
- [一阶常微分方程](../ode/ode-first-order.md)：把求导法则反过来用，解含 $y'$ 的方程。