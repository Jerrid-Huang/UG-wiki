# 一元函数微分学

一元微分学的全部内容可以概括成一句话：用一条直线局部替代一条曲线，再把这种替代的阶数与误差管起来。极限提供「替代」的严格语言，导数给出替代用的斜率，中值定理把一点处的斜率换回整段的增量，Taylor 公式把「一条直线」升级成「$n$ 次多项式加一个可控余项」；积分再把求导反过来变成累积，多元与场论则把这套语言搬到空间。本页是整组 10 张内容页的地图：先给出页面分工与五条线索，再给出阅读顺序和一个跨页综合例题。

!!! tip "前置与后续"
    前置：实数与数列极限的严格讨论在[实数、序列与级数](../real-analysis/lebl-reals-sequences.md)，连续与导数的一般框架在[连续与导数](../real-analysis/lebl-continuity-derivative.md)。后续：把线性替代换成梯度与 Hessian 见[多元函数微分学](multivariable-differential.md)；把求导法则用于含导数的方程见[一阶方程](../ode/ode-first-order.md)。

## 本页内容

十张内容页按「一元微分 → 一元积分 → 多元与场论 → 级数与逼近」排列；同一条线上，前一页的结论是后一页的已知条件。

| 页面 | 主要内容 |
| :--- | :--- |
| [极限与连续](single-variable-differential-limits.md) | ε-δ 定义与四则运算、夹逼准则、两个重要极限、等价无穷小替换、连续与间断点分类、闭区间上的整体性质 |
| [导数与中值定理](single-variable-differential-derivative.md) | 导数与微分、链式法则、高阶导数、Fermat–Rolle–Lagrange–Cauchy 四个定理、洛必达法则 |
| [Taylor 展开与极值](single-variable-differential-taylor.md) | Taylor 公式与两种余项、常用展开、单调性与极值判别、凹凸与拐点 |
| [一元函数积分学](single-variable-integral.md) | 不定积分、换元与分部、Riemann 和、Newton–Leibniz、反常积分、应用 |
| [空间解析几何与向量代数](space-analytic-geometry.md) | 向量运算、数量积/向量积/混合积、平面与直线、二次曲面、坐标变换 |
| [多元函数微分学](multivariable-differential.md) | 偏导与全微分、方向导数与梯度、隐函数、Taylor 展开、Lagrange 乘子、最小二乘 |
| [重积分与场论公式](multiple-integrals.md) | 二重/三重积分、换元与 Jacobi 因子、曲线与曲面积分、Green/Gauss/Stokes、散度与旋度 |
| [向量场与微分形式](vector-fields-forms.md) | 微分形式与楔积、外微分与广义 Stokes 公式、梯度/散度/旋度、有势场与向量势、Poincaré 引理、Maxwell 方程组与等周问题 |
| [无穷级数与傅里叶展开](series.md) | 正项级数判别、绝对与条件收敛、幂级数与 Taylor 级数、Fourier 级数与 Parseval 等式 |
| [Bernstein 多项式与 Bézier 曲线](bernstein-bezier.md) | Lagrange/Hermite 插值与样条、Bernstein 基与 Weierstrass 逼近、Bézier 曲线、曲面与三角曲面、Coons 曲面 |

## 五条线索

- **局部替代**：[极限与连续](single-variable-differential-limits.md) 把「函数值靠近极限」写成 $\varepsilon$-$\delta$ 不等式，[导数与中值定理](single-variable-differential-derivative.md) 用差商的极限给出替代直线的斜率，[Taylor 展开与极值](single-variable-differential-taylor.md) 把余项写成可估计的 Lagrange 形式。
- **累积**：[一元函数积分学](single-variable-integral.md) 把微分反过来做：Newton–Leibniz 公式让「整段增量」等于导数的积分，换元与分部是链式法则和乘积法则的逆用。
- **空间与多元**：[空间解析几何与向量代数](space-analytic-geometry.md) 先建立向量、平面与曲面，[多元函数微分学](multivariable-differential.md) 再把局部线性替代推广为梯度、Hessian 与隐函数定理。
- **场论收束**：[重积分与场论公式](multiple-integrals.md) 把换元与定向带到高维，并把 Green、Gauss、Stokes 收束为「区域内部的导数积分等于边界上的积分」；[向量场与微分形式](vector-fields-forms.md) 用外微分把这组公式写成一个形式，并指出势函数与向量势所需的单连通、曲面单连通或星形条件。
- **级数与逼近**：[无穷级数与傅里叶展开](series.md) 把 Taylor 多项式推到无穷项，回答收敛半径与逐项运算的合法性；[Bernstein 多项式与 Bézier 曲线](bernstein-bezier.md) 用 Bernstein 基做整体保形的多项式逼近与自由曲面造型。

一元部分的枢纽是中值定理：没有它，导数只是某点的数；有了它，导数才能换回整段的增量，Taylor 公式的余项也才有 $\xi$ 可写。多元与场论一侧的枢纽则是 Green–Gauss–Stokes：它们把「微分」与「积分」的关系从一维推广到边界。

## 记号与约定

本页示例与各页正文共用的记号：

| 记号 | 含义 |
| :--- | :--- |
| $f'(x_0)$、$f'_+(x_0)$、$f'_-(x_0)$ | 导数、右导数、左导数，都是差商的极限 |
| $\mathrm{d}y$ | 微分，即函数增量的线性主部 |
| $f^{(n)}$ | $n$ 阶导数，$f^{(0)}=f$ |
| $f\sim g$ | 在指定极限下等价无穷小，即 $f/g\to1$ |
| $o(g)$、$O(g)$ | 比 $g$ 高阶的无穷小、被 $g$ 的同阶量控制住 |
| $\varepsilon$、$\delta$ | 极限定义中任意给定的正数与随之选定的正数 |
| $\xi$ | 中值定理与 Lagrange 余项中介于两个端点之间的点 |
| $f\in C^k(I)$ | $f$ 在区间 $I$ 上有 $k$ 阶连续导数 |

## 阅读顺序

先按 [极限与连续](single-variable-differential-limits.md) → [导数与中值定理](single-variable-differential-derivative.md) → [Taylor 展开与极值](single-variable-differential-taylor.md) → [一元函数积分学](single-variable-integral.md) 读一元部分：中值定理链的第一环（可导蕴含连续）来自极限页，Taylor 页把「一次替代」升级成 $n$ 次并用它读出图象的形状，积分页再把求导反过来做累积。多元与场论按 [空间解析几何与向量代数](space-analytic-geometry.md) → [多元函数微分学](multivariable-differential.md) → [重积分与场论公式](multiple-integrals.md) → [向量场与微分形式](vector-fields-forms.md) 读，前一页给出坐标、向量与曲面，后一页才谈偏导、重积分与边界；[无穷级数与傅里叶展开](series.md) 与 [Bernstein 多项式与 Bézier 曲线](bernstein-bezier.md) 则是两条可独立插入的分支。

内容页都把证明折叠在定理之后：计算部分可以先看例题，证明部分建议按页首的「前置与后续」逐条核对引用，因为同一个结论常常在后面被当成已知条件。

## 例题

!!! example "例 1.1（三页各取一个工具）"
    计算 $\lim_{x\to0}\dfrac{1-\cos x}{x^2}$，分别用极限、导数、Taylor 三页的工具各算一次，并说明各自的前提。

??? note "解答"
    **求解**：这是 $0/0$ 型，三种做法如下。

    **等价无穷小**：$x\to0$ 时 $1-\cos x\sim\dfrac{x^2}{2}$（[极限与连续](single-variable-differential-limits.md)的定义 3.1），故原式 $=\lim_{x\to0}\dfrac{x^2/2}{x^2}=\dfrac{1}{2}$。

    **洛必达**：分子、分母在 $0$ 附近可导，去心邻域内分母导数 $2x\ne0$，且 $\lim_{x\to0}\dfrac{\sin x}{2x}=\dfrac{1}{2}$（[极限与连续](single-variable-differential-limits.md)的定理 2.1），满足[导数与中值定理](single-variable-differential-derivative.md)定理 4.1 的条件，原式 $=\dfrac{1}{2}$。

    **Taylor**：$\cos x$ 在 $0$ 的邻域内三阶导数连续，由 [Taylor 展开与极值](single-variable-differential-taylor.md)的推论 2.1，$\cos x=1-\dfrac{x^2}{2}+o(x^2)$，故原式 $=\lim_{x\to0}\dfrac{x^2/2+o(x^2)}{x^2}=\dfrac{1}{2}$。

    三种结果一致，但门槛不同：等价替换只对乘除因子合法；洛必达要先核对未定式与导数比极限存在；Taylor 的展开阶数要与分母匹配（把分子换成 $\cos x-1+\dfrac{x^2}{2}$、分母换成 $x^4$ 时须展开到四阶）。

## 相关页面

- [微积分](index.md)：本区的总览与阅读顺序。
- [重积分与场论公式](multiple-integrals.md)：把一元的换元与分部换成 Jacobi 因子与散度。
- [无穷级数与傅里叶展开](series.md)：Taylor 系数推到无穷项后的收敛半径与展开。
