# 留数及其应用

留数（residue）是解析函数在孤立奇点处 Laurent 展开中负一次幂的系数。它只依赖奇点附近的局部信息，却通过留数定理决定了沿闭曲线的积分。本页从 Laurent 展开出发，先定义留数并证明留数定理，再给出极点留数的计算规则与实积分的围道方法，最后以辐角原理和 Rouché 定理讨论零点计数；这些工具也是后续保形变换与拉普拉斯变换反演计算的基础。

!!! tip "前置与后续"
    前置：[解析函数的级数表示](series.md)中的 Laurent 展开与孤立奇点分类，[复积分与 Cauchy 定理](integration.md)中的 Cauchy 积分公式与多连通区域定理。后续：[保形变换](conformal.md)用辐角原理计数零点、[拉普拉斯变换](laplace-transform.md)用留数计算反演积分；另一链的[积分变换方法与 Green 函数](integral-transform.md)在积分表示处与本页衔接。本区目录是[数学物理方法](index.md)。

## 1. 留数与留数定理

先用 Laurent 展开定义孤立奇点处的负一次幂系数，再证明这个局部量如何决定整条闭曲线上的积分。

!!! abstract "定义 1.1（留数）"
    设 $a$ 是解析函数 $f$ 的孤立奇点，$f$ 在去心邻域 $0<|z-a|<\rho$ 内的 Laurent 展开为

    $$f(z)=\sum_{n=-\infty}^{\infty}c_n(z-a)^n.$$

    系数 $c_{-1}$ 称为 $f$ 在 $a$ 处的**留数**（residue），记作 $\operatorname{Res}[f,a]$。若 $a$ 是可去奇点，则 $\operatorname{Res}[f,a]=0$。

留数只依赖 $f$ 在 $a$ 附近的局部行为，下面说明它如何决定闭曲线上的积分。

!!! abstract "定理 1.1（留数定理）"
    设 $f$ 在简单闭曲线 $C$ 的内部除有限个孤立奇点 $a_1,a_2,\dots,a_n$ 外解析，在 $C$ 上解析，则

    $$\oint_C f(z)\,\mathrm{d}z=2\pi\mathrm{i}\sum_{k=1}^{n}\operatorname{Res}[f,a_k],$$

    其中 $C$ 取逆时针方向；若取顺时针方向，右端取负号。

??? note "证明"
    **要证**：$\oint_C f(z)\,\mathrm{d}z=2\pi\mathrm{i}\sum_{k=1}^{n}\operatorname{Res}[f,a_k]$。

    **已知**：$f$ 在 $C$ 内除 $a_1,\dots,a_n$ 外解析、在 $C$ 上解析，$C$ 为逆时针方向的简单闭曲线。

    **第一步（缩为小圆积分）**：以每个 $a_k$ 为圆心作足够小的圆 $C_k$，使各 $C_k$ 互不相交且都在 $C$ 内部。由多连通区域的 Cauchy 定理，

    $$\oint_C f(z)\,\mathrm{d}z=\sum_{k=1}^{n}\oint_{C_k}f(z)\,\mathrm{d}z.$$

    **第二步（逐项积分）**：在 $C_k$ 上把 $f$ 展开为 $f(z)=\sum_{m=-\infty}^{\infty}c_m^{(k)}(z-a_k)^m$，一致收敛保证可逐项积分。对 $m\ne-1$，$(z-a_k)^m$ 有原函数 $\dfrac{(z-a_k)^{m+1}}{m+1}$，沿 $C_k$ 的积分为零；只剩 $m=-1$ 的项

    $$\oint_{C_k}\frac{c_{-1}^{(k)}}{z-a_k}\,\mathrm{d}z=2\pi\mathrm{i}c_{-1}^{(k)}=2\pi\mathrm{i}\operatorname{Res}[f,a_k].$$

    **结论**：对 $k$ 求和即得 $\oint_C f(z)\,\mathrm{d}z=2\pi\mathrm{i}\sum_{k=1}^{n}\operatorname{Res}[f,a_k]$。$\square$

留数定理把闭路积分化归为有限个留数之和，这是后两节计算方法的出发点。

## 2. 留数的计算

按定义求留数需要作 Laurent 展开；若奇点是极点，主部的有限性给出只涉及导数的公式。

!!! abstract "定理 2.1（极点处的留数）"
    设 $a$ 是 $f$ 的 $m$ 阶极点（$m\ge1$，即主部为 $\sum_{k=1}^{m}c_{-k}(z-a)^{-k}$ 且 $c_{-m}\ne0$），则

    $$\operatorname{Res}[f,a]=\frac{1}{(m-1)!}\lim_{z\to a}\frac{\mathrm{d}^{m-1}}{\mathrm{d}z^{m-1}}\bigl[(z-a)^m f(z)\bigr].$$

    当 $m=1$ 时，$\operatorname{Res}[f,a]=\lim_{z\to a}(z-a)f(z)$。特别地，若 $f(z)=\dfrac{P(z)}{Q(z)}$，$P,Q$ 在 $a$ 解析，$P(a)\ne0$，$Q(a)=0$，$Q'(a)\ne0$，则

    $$\operatorname{Res}[f,a]=\frac{P(a)}{Q'(a)}.$$

??? note "证明"
    **要证**：对 $f$ 的 $m$ 阶极点，$\operatorname{Res}[f,a]=\dfrac{1}{(m-1)!}\lim_{z\to a}\dfrac{\mathrm{d}^{m-1}}{\mathrm{d}z^{m-1}}\bigl[(z-a)^m f(z)\bigr]$；$m=1$ 时等于 $\lim_{z\to a}(z-a)f(z)$；当 $f=P/Q$ 且 $P(a)\ne0$、$Q(a)=0$、$Q'(a)\ne0$ 时等于 $P(a)/Q'(a)$。

    **已知**：$a$ 是 $f$ 的 $m$ 阶极点，其 Laurent 展开的主部为 $\sum_{k=1}^{m}c_{-k}(z-a)^{-k}$ 且 $c_{-m}\ne0$。

    **第一步（乘幂消去主部）**：由 $m$ 阶极点的定义，

    $$(z-a)^m f(z)=c_{-m}+c_{-m+1}(z-a)+\cdots+c_{-1}(z-a)^{m-1}+c_0(z-a)^m+\cdots.$$

    **第二步（求导取极限）**：对上式求 $m-1$ 阶导数并令 $z\to a$，次数高于 $m-1$ 的项消失、低于 $m-1$ 的项求导后为零，只剩 $(m-1)!c_{-1}$，故 $\operatorname{Res}[f,a]=c_{-1}$ 等于题中导数极限。$m=1$ 时导数阶数为零，即得 $\lim_{z\to a}(z-a)f(z)$。

    **第三步（$P/Q$ 情形）**：$Q(a)=0$、$Q'(a)\ne0$ 使 $a$ 是 $Q$ 的一阶零点，故 $f$ 有简单极点。由第二步，

    $$\operatorname{Res}[f,a]=\lim_{z\to a}\frac{(z-a)P(z)}{Q(z)}=\lim_{z\to a}\frac{P(z)}{\dfrac{Q(z)-Q(a)}{z-a}}=\frac{P(a)}{Q'(a)}.$$

    **结论**：三式均成立。$\square$

实际计算中 $m=1$ 与 $P/Q$ 两种情形最常用。

## 3. 用留数计算实积分

留数方法最典型的应用是计算实积分：把实积分补成闭路积分，用留数定理算出闭路积分，再证明补上的部分在极限中消失。设 $f$ 在相关区域内除有限个奇点外解析，一般流程为：

1. 选围道：按被积函数与衰减因子选择上半平面大圆盘、单位圆或辅助扇形；
2. 找极点：列出围道内的全部奇点并判定类型；
3. 算留数：按定理 2.1 计算各留数；
4. 取极限：令半径趋于无穷或零，用下列估计处理补上的圆弧；实轴上有简单极点时，用上半平面小半圆绕过并取主值。

常用的圆弧估计有：

- **小圆弧引理**：若 $f$ 在 $a$ 的邻域内连续且 $(z-a)f(z)\to0$（$z\to a$），则沿以 $a$ 为圆心、张角不超过 $\pi$、半径 $\rho\to0$ 的小圆弧积分趋于零；
- **大圆弧引理**：若 $|z|\to\infty$ 时 $zf(z)\to0$，则沿上半平面半径趋于无穷的大圆弧积分趋于零；
- **Jordan 引理**：若 $|z|\to\infty$ 时 $f(z)\to0$，则对 $\lambda>0$，沿上半平面大圆弧 $C_R$（半径为 $R$ 的上半圆周）有 $\int_{C_R}\mathrm{e}^{\mathrm{i}\lambda z}f(z)\,\mathrm{d}z\to0$。

若实轴上有简单极点 $a_0$，上半平面内的极点为 $a_k$，且大圆弧项趋于零，取上半平面小半圆绕过可得主值（Cauchy principal value，记作 $\operatorname{p.v.}$）

$$\operatorname{p.v.}\int_{-\infty}^{+\infty}f(x)\,\mathrm{d}x=2\pi\mathrm{i}\sum_{\operatorname{Im}a_k>0}\operatorname{Res}[f,a_k]+\pi\mathrm{i}\operatorname{Res}[f,a_0].$$

!!! abstract "定理 3.1（有理函数的实轴积分）"
    设 $f(z)=\dfrac{P(z)}{Q(z)}$ 为有理函数，$Q$ 在实轴上无零点，且 $\deg Q\ge\deg P+2$，则

    $$\int_{-\infty}^{+\infty}f(x)\,\mathrm{d}x=2\pi\mathrm{i}\sum_{\operatorname{Im}a_k>0}\operatorname{Res}[f,a_k].$$

??? note "证明"
    **要证**：在题设条件下 $\int_{-\infty}^{+\infty}f(x)\,\mathrm{d}x=2\pi\mathrm{i}\sum_{\operatorname{Im}a_k>0}\operatorname{Res}[f,a_k]$。

    **已知**：$f=P/Q$ 为有理函数，$Q$ 在实轴上无零点，且 $\deg Q\ge\deg P+2$。

    **第一步（补上半圆）**：取上半平面大圆盘边界 $C=[-R,R]\cup C_R$，$C_R$ 为上半圆周。$R$ 充分大时，上半平面内全部奇点在 $C$ 内，由留数定理

    $$\int_{-R}^{R}f(x)\,\mathrm{d}x+\int_{C_R}f(z)\,\mathrm{d}z=2\pi\mathrm{i}\sum_{\operatorname{Im}a_k>0}\operatorname{Res}[f,a_k].$$

    **第二步（估计大圆弧）**：由 $\deg Q\ge\deg P+2$，存在 $M>0$ 使 $|z|$ 充分大时 $|f(z)|\le M/|z|^2$，故

    $$\left|\int_{C_R}f(z)\,\mathrm{d}z\right|\le\frac{M}{R^2}\cdot\pi R=\frac{\pi M}{R}\to0\qquad(R\to\infty).$$

    **结论**：令 $R\to\infty$，大圆弧积分消失，实轴积分收敛且等于 $2\pi\mathrm{i}\sum_{\operatorname{Im}a_k>0}\operatorname{Res}[f,a_k]$。$\square$

!!! abstract "定理 3.2（三角函数有理式的积分）"
    设 $R(\cos\theta,\sin\theta)$ 是 $\cos\theta,\sin\theta$ 的有理函数，在 $0\le\theta\le2\pi$ 上连续，则

    $$\int_0^{2\pi}R(\cos\theta,\sin\theta)\,\mathrm{d}\theta=2\pi\sum_{|a_k|<1}\operatorname{Res}\left[\frac{1}{z}R\left(\frac{z+z^{-1}}{2},\frac{z-z^{-1}}{2\mathrm{i}}\right),a_k\right],$$

    其中 $a_k$ 为被积函数在 $|z|<1$ 内的奇点。

??? note "推导"
    **目标**：把 $\int_0^{2\pi}R(\cos\theta,\sin\theta)\,\mathrm{d}\theta$ 化为 $|z|=1$ 上的复积分并用留数定理求值。

    **已知**：$R(\cos\theta,\sin\theta)$ 是 $\cos\theta,\sin\theta$ 的有理函数且在 $0\le\theta\le2\pi$ 上连续。

    令 $z=\mathrm{e}^{\mathrm{i}\theta}$，则 $\mathrm{d}z=\mathrm{i}z\,\mathrm{d}\theta$，且

    $$\cos\theta=\frac{z+z^{-1}}{2},\qquad \sin\theta=\frac{z-z^{-1}}{2\mathrm{i}},\qquad \mathrm{d}\theta=\frac{\mathrm{d}z}{\mathrm{i}z}.$$

    当 $\theta$ 从 $0$ 变到 $2\pi$ 时，$z$ 沿 $|z|=1$ 逆时针绕行一周。代入得

    $$\int_0^{2\pi}R(\cos\theta,\sin\theta)\,\mathrm{d}\theta=\frac{1}{\mathrm{i}}\oint_{|z|=1}\frac{1}{z}R\left(\frac{z+z^{-1}}{2},\frac{z-z^{-1}}{2\mathrm{i}}\right)\mathrm{d}z.$$

    由留数定理，右端等于 $\dfrac{1}{\mathrm{i}}\cdot2\pi\mathrm{i}\sum_{|a_k|<1}\operatorname{Res}[\cdots,a_k]=2\pi\sum_{|a_k|<1}\operatorname{Res}[\cdots,a_k]$。

    **结论**：公式成立。$\square$

!!! example "例 3.1"
    计算 $\displaystyle\int_0^{2\pi}\frac{\mathrm{d}\theta}{a+b\cos\theta}$，其中 $a>|b|\ge0$。

??? note "解答"
    先设 $b\ne0$；$b=0$ 时结果为 $2\pi/a$。令 $z=\mathrm{e}^{\mathrm{i}\theta}$，则

    $$\int_0^{2\pi}\frac{\mathrm{d}\theta}{a+b\cos\theta}=\frac{2}{\mathrm{i}}\oint_{|z|=1}\frac{\mathrm{d}z}{bz^2+2az+b}.$$

    分母的两根为 $z_{1,2}=\dfrac{-a\pm\sqrt{a^2-b^2}}{b}$，由 $a>|b|$ 可检验 $|z_1|<1$，再由 $z_1z_2=1$ 得 $|z_2|>1$，故仅 $z_1=\dfrac{-a+\sqrt{a^2-b^2}}{b}$ 在单位圆内。$z_1$ 是简单极点，留数为 $\dfrac{1}{2bz_1+2a}=\dfrac{1}{2\sqrt{a^2-b^2}}$，于是

    $$\int_0^{2\pi}\frac{\mathrm{d}\theta}{a+b\cos\theta}=\frac{2}{\mathrm{i}}\cdot2\pi\mathrm{i}\cdot\frac{1}{2\sqrt{a^2-b^2}}=\frac{2\pi}{\sqrt{a^2-b^2}}.$$

## 4. 辐角原理与 Rouché 定理

留数还可用来计数零点：下面把 $f'/f$ 的积分与 $f$ 的零点、极点数目联系起来。

!!! abstract "定理 4.1（辐角原理）"
    设 $f$ 在简单闭曲线 $C$ 的内部除有限个极点外解析，在 $C$ 上解析且无零点、无极点，$C$ 内部有 $Z$ 个零点（按重数计）与 $P$ 个极点（按阶数计），则

    $$\frac{1}{2\pi\mathrm{i}}\oint_C\frac{f'(z)}{f(z)}\,\mathrm{d}z=Z-P.$$

    特别地，若 $f$ 在 $C$ 内解析且无极点，则右端为 $C$ 内零点的个数（按重数计）。

??? note "证明"
    **要证**：$\dfrac{1}{2\pi\mathrm{i}}\oint_C\dfrac{f'(z)}{f(z)}\,\mathrm{d}z=Z-P$。

    **已知**：$f$ 在 $C$ 内除有限个极点外解析，在 $C$ 上解析且无零点、无极点。

    **第一步（零点处的留数）**：若 $a$ 是 $f$ 的 $m$ 阶零点，写 $f(z)=(z-a)^m g(z)$，其中 $g$ 在 $a$ 解析且 $g(a)\ne0$。于是

    $$\frac{f'(z)}{f(z)}=\frac{m}{z-a}+\frac{g'(z)}{g(z)},$$

    后一项在 $a$ 解析，故 $\operatorname{Res}[f'/f,a]=m$。

    **第二步（极点处的留数）**：若 $a$ 是 $f$ 的 $p$ 阶极点，写 $f(z)=(z-a)^{-p}g(z)$，同理得 $\operatorname{Res}[f'/f,a]=-p$。

    **结论**：对 $C$ 内全部零点与极点求和，由留数定理得 $Z-P$。$\square$

几何上，当 $z$ 沿 $C$ 绕行一周时，$f(z)$ 的辐角改变量为 $2\pi(Z-P)$，即曲线 $f(C)$ 绕原点转动的圈数。

!!! abstract "定理 4.2（Rouché 定理）"
    设 $f$ 与 $g$ 在简单闭曲线 $C$ 的内部及 $C$ 上解析，且在 $C$ 上有 $|g(z)|<|f(z)|$，则 $f$ 与 $f+g$ 在 $C$ 内的零点个数（按重数计）相同。

??? note "证明"
    **要证**：在 $|g(z)|<|f(z)|$ 的条件下，$f$ 与 $f+g$ 在 $C$ 内的零点个数（按重数计）相同。

    **第一步（构造连续变形）**：对 $t\in[0,1]$，令 $f_t(z)=f(z)+tg(z)$。在 $C$ 上 $|tg|<|f|$，故 $f_t$ 在 $C$ 上无零点。设 $N(t)$ 为 $f_t$ 在 $C$ 内的零点数，由辐角原理

    $$N(t)=\frac{1}{2\pi\mathrm{i}}\oint_C\frac{f_t'(z)}{f_t(z)}\,\mathrm{d}z.$$

    **第二步（取整数值的连续函数）**：被积函数关于 $t$ 连续，分母在 $C$ 上不为零，故 $N(t)$ 关于 $t$ 连续；但 $N(t)$ 只取整数值，因而必为常数。

    **结论**：$N(0)=N(1)$，即 $f$ 与 $f+g$ 在 $C$ 内零点个数相同。$\square$

!!! example "例 4.1"
    证明方程 $z^5+3z+1=0$ 在单位圆 $|z|<1$ 内恰有一个根。

??? note "解答"
    在 $|z|=1$ 上取 $f(z)=3z$，$g(z)=z^5+1$，则

    $$|g(z)|\le|z|^5+1=2<3=|f(z)|.$$

    由 Rouché 定理，$f+g=z^5+3z+1$ 与 $f=3z$ 在 $|z|<1$ 内的零点数相同。$3z$ 在单位圆内只有一个零点 $z=0$，故原方程在单位圆内恰有一个根。$\square$

## 习题

1. 求 $\dfrac{\mathrm{e}^z-1}{z^3}$ 在 $z=0$ 处的留数。
2. 证明方程 $z^7-4z^3+z-1=0$ 在单位圆内恰有三个根（按重数计）。

??? note "习题答案"
    **1.** $\dfrac{\mathrm{e}^z-1}{z^3}=\dfrac{1}{z^2}+\dfrac{1}{2z}+\dfrac16+\cdots$，故留数为 $\dfrac12$。

    **2.** 取 $f(z)=-4z^3$，$g(z)=z^7+z-1$。在 $|z|=1$ 上，$|g(z)|\le1+1+1=3<4=|f(z)|$。由 Rouché 定理，$f+g$ 与 $-4z^3$ 在 $|z|<1$ 内零点数相同；$-4z^3$ 在原点有三阶零点，故原方程在单位圆内恰有三个根（按重数计）。

## 相关页面

- 先修：[解析函数的级数表示](series.md)：本页的留数定义与极点判据来自 Laurent 展开与孤立奇点分类。
- 后续：[积分变换方法与 Green 函数](integral-transform.md)：方程链用 Fourier/Laplace 反演与 Green 表示解无界区域问题，可对照本页的围道计算。
- 延伸：[特殊函数](special-functions.md)：其积分表示与渐近分析可与本页的围道估计对照。
