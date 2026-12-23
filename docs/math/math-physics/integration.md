# 复积分与 Cauchy 定理

复积分把实积分的 Riemann 和搬到复平面上，其值一般依赖积分路径；解析性恰好使闭路积分为零。本页从复积分的定义与参数化计算出发，建立 Cauchy 积分定理、原函数与 Cauchy 积分公式，再给出高阶导数公式、Morera 定理与最大模原理。这些结论是后续级数展开与留数计算的共同基础。

!!! tip "前置与后续"
    前置：[解析函数](analytic.md)中的解析性、Cauchy–Riemann 方程与[复数与平面点集](complex.md)中的曲线、区域概念。后续：[解析函数的级数表示](series.md)与[留数及其应用](residue.md)把本页的积分公式用于展开与围道计算；本区目录是[数学物理方法](index.md)。

## 1. 复积分的定义与计算

本节先定义有向曲线上的复积分，再把它化为实积分计算；线性、方向、可加性与模估计是后续各定理的工具。

!!! abstract "定义 1.1（复积分）"
    设 $C$ 是复平面上逐段光滑的有向曲线，$f$ 在 $C$ 上有定义。把 $C$ 分成 $n$ 段，分点为 $z_0,z_1,\dots,z_n$（起点、终点分别为 $z_0,z_n$），在每段上任取 $\zeta_k$，记各小段长度的最大值为 $\lambda$。若 $\lambda\to0$ 时和式

    $$S_n=\sum_{k=1}^{n}f(\zeta_k)(z_k-z_{k-1})$$

    的极限存在且与分法及 $\zeta_k$ 的取法无关，则称此极限为 $f$ 沿 $C$ 的**复积分**（complex integral），记作

    $$\int_C f(z)\,\mathrm{d}z=\lim_{\lambda\to0}S_n.$$

    当 $f$ 在 $C$ 上连续时该极限存在。

!!! abstract "定理 1.1（参数方程计算）"
    设 $C$ 由 $z=z(t)$（$a\le t\le b$）给出，参数增加方向为 $C$ 的方向，$z(t)$ 有连续导数，$f$ 在 $C$ 上连续。则

    $$\int_C f(z)\,\mathrm{d}z=\int_a^b f(z(t))z'(t)\,\mathrm{d}t.$$

    逐段光滑曲线分段计算后相加。

??? note "推导"
    **目标**：$\int_C f(z)\,\mathrm{d}z=\int_a^b f(z(t))z'(t)\,\mathrm{d}t$。

    **已知**：$z=z(t)$ 在 $[a,b]$ 上有连续导数，$f$ 在 $C$ 上连续。

    **第一步（分割）**：对 $[a,b]$ 作分割 $a=t_0<t_1<\dots<t_n=b$，令 $z_k=z(t_k)$、$\zeta_k=z(\tau_k)$（$\tau_k\in[t_{k-1},t_k]$）。

    **第二步（比较 Riemann 和）**：当最大子段长度充分小时，$z(t_k)-z(t_{k-1})=z'(\tau_k)(t_k-t_{k-1})+o(t_k-t_{k-1})$ 对所有子段一致成立，且误差之和趋于零，故

    $$\sum_{k=1}^{n}f(z(\tau_k))[z(t_k)-z(t_{k-1})]=\sum_{k=1}^{n}f(z(\tau_k))z'(\tau_k)\Delta t_k+o(1).$$

    **第三步（取极限）**：右端是 $\int_a^b f(z(t))z'(t)\,\mathrm{d}t$ 的 Riemann 和，令最大子段长度趋于零即得结论。$\square$

设 $f,g$ 在 $C$ 上连续，$\alpha,\beta\in\mathbb{C}$，则积分关于被积函数线性；记 $C^-$ 为 $C$ 的反向，则 $\int_{C^-}f\,\mathrm{d}z=-\int_C f\,\mathrm{d}z$；若 $C$ 由首尾相接的 $C_1,C_2$ 组成，则积分等于两段积分之和。若 $|f(z)|\le M$ 且 $C$ 的长度为 $L$，则有**长大不等式**（ML inequality）

$$\left|\int_C f(z)\,\mathrm{d}z\right|\le\int_C|f(z)|\,|\mathrm{d}z|\le ML.$$

!!! example "例 1.1（路径依赖）"
    分别沿两条路径计算 $\int_C\bar z\,\mathrm{d}z$：$C_1$ 是从 $0$ 到 $1+\mathrm{i}$ 的直线段；$C_2$ 先从 $0$ 沿实轴到 $1$，再竖直向上到 $1+\mathrm{i}$。

??? note "解答"
    **沿 $C_1$**：取 $z(t)=(1+\mathrm{i})t$（$0\le t\le1$），则 $\bar z=(1-\mathrm{i})t$、$\mathrm{d}z=(1+\mathrm{i})\mathrm{d}t$，故

    $$\int_{C_1}\bar z\,\mathrm{d}z=\int_0^1(1-\mathrm{i})(1+\mathrm{i})t\,\mathrm{d}t=\int_0^1 2t\,\mathrm{d}t=1.$$

    **沿 $C_2$**：第一段 $z=x$ 给出 $\int_0^1x\,\mathrm{d}x=\dfrac12$；第二段 $z=1+\mathrm{i}y$ 上 $\bar z=1-\mathrm{i}y$、$\mathrm{d}z=\mathrm{i}\,\mathrm{d}y$，积分为

    $$\int_0^1(1-\mathrm{i}y)\mathrm{i}\,\mathrm{d}y=\int_0^1(\mathrm{i}+y)\,\mathrm{d}y=\mathrm{i}+\frac12.$$

    故两路径的结果分别为 $1$ 与 $1+\mathrm{i}$，$\bar z$ 的积分依赖路径。$\square$

## 2. Cauchy 积分定理与路径变形

本节把解析性转化为闭路积分为零的条件；约定简单闭曲线的正向为逆时针（内部在左侧），$\oint_C$ 表示沿 $C$ 的积分。

!!! abstract "定理 2.1（Cauchy 积分定理）"
    设 $f$ 在单连通区域 $D$ 内解析，$C$ 是 $D$ 内一条逐段光滑的简单闭曲线，取正向。则

    $$\oint_C f(z)\,\mathrm{d}z=0.$$

??? note "证明"
    **要证**：$\oint_C f(z)\,\mathrm{d}z=0$。

    **已知**：$f$ 在 $D$ 内解析，$C$ 取正向，$C$ 所围区域 $G$ 含于 $D$；本页先设 $f'$ 在 $D$ 内连续，一般情形在末句说明。

    **第一步（化为实积分）**：记 $z=x+\mathrm{i}y$、$f=u+\mathrm{i}v$，由 $\mathrm{d}z=\mathrm{d}x+\mathrm{i}\,\mathrm{d}y$ 得

    $$\oint_C f\,\mathrm{d}z=\oint_C(u\,\mathrm{d}x-v\,\mathrm{d}y)+\mathrm{i}\oint_C(v\,\mathrm{d}x+u\,\mathrm{d}y).$$

    **第二步（Green 公式）**：

    $$\oint_C(u\,\mathrm{d}x-v\,\mathrm{d}y)=\iint_G(-v_x-u_y)\,\mathrm{d}x\,\mathrm{d}y,\qquad \oint_C(v\,\mathrm{d}x+u\,\mathrm{d}y)=\iint_G(u_x-v_y)\,\mathrm{d}x\,\mathrm{d}y.$$

    **第三步（Cauchy–Riemann 方程）**：由解析性与 $u_x=v_y$、$u_y=-v_x$，两个二重积分都为零。$f'$ 不一定连续的一般情形由 Goursat 论证（三角形分割与逐次二分）得到，本课程直接采用。$\square$

一般逐段光滑闭曲线可分解为有限条简单闭曲线，故定理对任意逐段光滑闭曲线成立。

单连通的条件不能去掉：$f(z)=1/z$ 在圆环 $0<|z|<2$ 内解析，但取 $z=\mathrm{e}^{\mathrm{i}\theta}$（$0\le\theta\le2\pi$）得

$$\oint_{|z|=1}\frac{\mathrm{d}z}{z}=\int_0^{2\pi}\mathrm{i}\,\mathrm{d}\theta=2\pi\mathrm{i}\ne0.$$

对由外边界 $C_0$ 与内边界 $C_1,\dots,C_m$ 围成的多连通区域，若 $f$ 在区域内解析、在边界上连续，则沿所有边界（外边界逆时针、内边界顺时针）的积分之和为零；特别地，绕内边界逆时针一周的积分等于绕外边界逆时针一周的积分。这就是积分路径的变形原理。

## 3. 原函数与 Cauchy 积分公式

本节先由 Cauchy 定理说明积分只依赖端点，据此定义原函数，再把解析函数在内部一点的值写成边界上的积分。

!!! abstract "定义 3.1（原函数）"
    设 $f$ 在区域 $D$ 内有定义。若存在解析函数 $F$ 使 $F'(z)=f(z)$ 对一切 $z\in D$ 成立，则称 $F$ 为 $f$ 的**原函数**（primitive）。

!!! abstract "定理 3.1（原函数存在与路径无关）"
    设 $f$ 在单连通区域 $D$ 内解析，则 $f$ 在 $D$ 内有原函数 $F$，且对 $D$ 内任意连接 $z_0$ 与 $z_1$ 的逐段光滑曲线 $C$，

    $$\int_C f(z)\,\mathrm{d}z=F(z_1)-F(z_0).$$

    即积分只依赖起点与终点。

??? note "证明"
    **要证**：$f$ 有原函数 $F$，且 $\int_C f(z)\,\mathrm{d}z=F(z_1)-F(z_0)$。

    **已知**：$f$ 在单连通区域 $D$ 内解析，$C$ 是 $D$ 内连接 $z_0$ 与 $z_1$ 的逐段光滑曲线。

    **第一步（变上限积分）**：固定 $z_0\in D$，沿 $D$ 内连接 $z_0$ 与 $z$ 的逐段光滑曲线定义

    $$F(z)=\int_{z_0}^{z}f(\zeta)\,\mathrm{d}\zeta.$$

    由定理 2.1 及一般闭曲线情形，$D$ 内闭曲线积分为零，故积分与路径无关，$F$ 单值。

    **第二步（求导）**：取 $\Delta z\ne0$ 使 $z$ 到 $z+\Delta z$ 的线段含于 $D$，则

    $$\frac{F(z+\Delta z)-F(z)}{\Delta z}=f(z)+\frac{1}{\Delta z}\int_z^{z+\Delta z}[f(\zeta)-f(z)]\,\mathrm{d}\zeta.$$

    由 $f$ 连续与长大不等式，$\Delta z\to0$ 时第二项趋于零，故 $F'(z)=f(z)$。

    **第三步（端点公式）**：沿 $C$ 用 $F'=f$ 与微积分基本定理得 $\int_C f\,\mathrm{d}z=F(z_1)-F(z_0)$；任意两个原函数相差常数。$\square$

!!! abstract "定理 3.2（Cauchy 积分公式）"
    设 $f$ 在单连通区域 $D$ 内解析，$C$ 是 $D$ 内取正向的简单闭曲线，$z_0$ 位于 $C$ 内部。则

    $$f(z_0)=\frac{1}{2\pi\mathrm{i}}\oint_C\frac{f(z)}{z-z_0}\,\mathrm{d}z.$$

    解析函数在一点的值由它在边界上的值决定。

??? note "证明"
    **要证**：$f(z_0)=\dfrac{1}{2\pi\mathrm{i}}\oint_C\dfrac{f(z)}{z-z_0}\,\mathrm{d}z$。

    **已知**：$f$ 在 $D$ 内解析，$C$ 取正向，$z_0$ 在 $C$ 内；多连通区域的 Cauchy 定理见上节。

    **第一步（缩圈）**：以 $z_0$ 为圆心作充分小的圆 $C_\rho$，使其内部含于 $C$ 内部且不含 $C$ 上的点。由多连通区域的 Cauchy 定理，

    $$\oint_C\frac{f(z)}{z-z_0}\,\mathrm{d}z=\oint_{C_\rho}\frac{f(z)}{z-z_0}\,\mathrm{d}z.$$

    **第二步（拆项）**：写 $f(z)=f(z_0)+[f(z)-f(z_0)]$，得

    $$\oint_{C_\rho}\frac{f(z)}{z-z_0}\,\mathrm{d}z=f(z_0)\oint_{C_\rho}\frac{\mathrm{d}z}{z-z_0}+\oint_{C_\rho}\frac{f(z)-f(z_0)}{z-z_0}\,\mathrm{d}z.$$

    **第三步（计算与估计）**：取 $z=z_0+\rho\mathrm{e}^{\mathrm{i}\theta}$ 得 $\oint_{C_\rho}\frac{\mathrm{d}z}{z-z_0}=2\pi\mathrm{i}$，第一项为 $2\pi\mathrm{i}f(z_0)$。由 $f$ 连续，$|f(z)-f(z_0)|<\varepsilon$ 当 $\rho$ 充分小时成立；由长大不等式，第二项的模不超过 $2\pi\varepsilon$，令 $\rho\to0$ 即得。$\square$

## 4. 高阶导数与 Morera 定理

本节由 Cauchy 积分公式推出解析函数的各阶导数公式，并给出 Cauchy 积分定理的逆命题 Morera 定理；两者一起说明解析性可以用积分刻画。

!!! abstract "定理 4.1（高阶导数公式）"
    设 $f$ 在单连通区域 $D$ 内解析，$C$ 是 $D$ 内取正向的简单闭曲线，$z_0$ 位于 $C$ 内部。则 $f$ 在 $z_0$ 处有各阶导数，且

    $$f^{(n)}(z_0)=\frac{n!}{2\pi\mathrm{i}}\oint_C\frac{f(z)}{(z-z_0)^{n+1}}\,\mathrm{d}z,\qquad n=0,1,2,\dots$$

    因此解析函数自动具有任意阶导数。

??? note "推导"
    **目标**：先得 $n=1$ 的公式，$n\ge2$ 重复论证，从而 $f^{(n)}(z_0)=\dfrac{n!}{2\pi\mathrm{i}}\oint_C\dfrac{f(z)}{(z-z_0)^{n+1}}\,\mathrm{d}z$。

    **已知**：Cauchy 积分公式（定理 3.2）；$C$ 与 $z_0$ 满足其条件。

    **第一步（差商）**：对定理 3.2 关于 $z_0$ 取差商，得

    $$\frac{f(z_0+\Delta z_0)-f(z_0)}{\Delta z_0}=\frac{1}{2\pi\mathrm{i}}\oint_C\frac{f(z)}{(z-z_0-\Delta z_0)(z-z_0)}\,\mathrm{d}z.$$

    **第二步（取极限）**：$z$ 在 $C$ 上时 $|z-z_0|$ 有正下界，被积函数当 $\Delta z_0\to0$ 时一致趋于 $\dfrac{f(z)}{(z-z_0)^2}$，故可交换极限与积分，得 $f'(z_0)=\dfrac{1}{2\pi\mathrm{i}}\oint_C\dfrac{f(z)}{(z-z_0)^2}\,\mathrm{d}z$。

    **第三步（重复论证）**：每求导一次，分母增加因子 $(z-z_0)$ 并产生相应因子；用同一正下界估计余项，可交换极限与积分，归纳得一般公式。$\square$

!!! abstract "定理 4.2（Morera 定理）"
    设 $f$ 在区域 $D$ 内连续，且对 $D$ 内任一条逐段光滑闭曲线 $C$ 都有 $\oint_C f(z)\,\mathrm{d}z=0$，则 $f$ 在 $D$ 内解析。

??? note "证明"
    **要证**：在上述条件下 $f$ 在 $D$ 内解析。

    **已知**：$f$ 在 $D$ 内连续，$D$ 内任一逐段光滑闭曲线上的积分为零。

    **第一步（构造原函数）**：固定 $z_0\in D$，沿 $D$ 内连接 $z_0$ 与 $z$ 的逐段光滑曲线定义 $F(z)=\int_{z_0}^{z}f(\zeta)\,\mathrm{d}\zeta$。条件保证积分与路径无关，$F$ 单值。

    **第二步（求导）**：与定理 3.1 证明的第二步相同，由 $f$ 连续得 $F'(z)=f(z)$，故 $F$ 在 $D$ 内解析。

    **第三步（解析性）**：对 $F$ 在 $D$ 内各点的圆盘应用定理 4.1，$F$ 的各阶导数存在，故 $f=F'$ 也可导，即 $f$ 解析。$\square$

## 5. 最大模原理

本节把 Cauchy 积分公式用于模的估计，得到解析函数模的最大值不能在区域内部取得；这是判断函数为常数与估计边界模的基本工具。

!!! abstract "定理 5.1（最大模原理）"
    设 $f$ 在区域 $D$ 内解析且不恒为常数，则 $|f(z)|$ 在 $D$ 内不能达到最大值。等价地，若 $|f|$ 在 $D$ 内某点达到最大值，则 $f$ 在 $D$ 内为常数。

??? note "证明"
    **要证**：若 $|f|$ 在 $z_0\in D$ 达到最大值 $M$，则 $f$ 在 $D$ 内恒为常数。

    **已知**：$f$ 在区域 $D$ 内解析；$|f(z)|\le M$ 对一切 $z\in D$ 成立，且 $|f(z_0)|=M$。

    **第一步（局部平均）**：取 $0<r<\rho$ 使闭圆盘 $|z-z_0|\le\rho$ 含于 $D$。对圆周 $|z-z_0|=r$ 用定理 3.2，参数化得

    $$f(z_0)=\frac{1}{2\pi}\int_0^{2\pi}f(z_0+r\mathrm{e}^{\mathrm{i}\theta})\,\mathrm{d}\theta.$$

    于是 $M=|f(z_0)|\le\frac{1}{2\pi}\int_0^{2\pi}|f(z_0+r\mathrm{e}^{\mathrm{i}\theta})|\,\mathrm{d}\theta\le M$。两处不等号均取等号，故圆周上 $|f|\equiv M$，且各 $f(z_0+r\mathrm{e}^{\mathrm{i}\theta})$ 与 $f(z_0)$ 同向，从而 $f$ 在该圆周上恒等于 $f(z_0)$。

    **第二步（圆内恒值）**：对任意 $w$ 满足 $|w-z_0|<\rho$，取 $r$ 使 $|w-z_0|<r<\rho$，重复第一步得 $|z-z_0|=r$ 上 $f\equiv f(z_0)$；对 $g(z)=f(z)-f(z_0)$ 用定理 3.2，得 $g(w)=0$，故 $f(w)=f(z_0)$。

    **第三步（连通扩张）**：令 $U=\{z\in D:f(z)=f(z_0)\}$。$U$ 非空；对 $U$ 中任一点重复第一、二步，可知 $U$ 中每点有邻域含于 $U$，故 $U$ 开；由 $f$ 连续，$U$ 闭。$D$ 连通，故 $U=D$，即 $f$ 为常数。$\square$

对 $1/f$ 应用定理 5.1 可得最小模原理：若 $f$ 在 $D$ 内解析、不恒为常数且处处不为零，则 $|f|$ 在 $D$ 内不能达到最小值。最大模原理常用于证明解析函数为常数，或把区域内部的最大模控制到边界。

## 例题

!!! example "例 6.1（Cauchy 积分公式与高阶导数公式）"
    计算 $\displaystyle\oint_{|z|=2}\frac{\mathrm{e}^z}{z-1}\,\mathrm{d}z$ 与 $\displaystyle\oint_{|z|=1}\frac{\cos z}{z^3}\,\mathrm{d}z$（两圆均取正向）。

??? note "解答"
    第一个积分：$f(z)=\mathrm{e}^z$ 处处解析，$z_0=1$ 在 $|z|=2$ 内，由定理 3.2，

    $$\oint_{|z|=2}\frac{\mathrm{e}^z}{z-1}\,\mathrm{d}z=2\pi\mathrm{i}\,\mathrm{e}.$$

    第二个积分：$f(z)=\cos z$ 处处解析，$z_0=0$ 在 $|z|=1$ 内，由定理 4.1（$n=2$），

    $$\oint_{|z|=1}\frac{\cos z}{z^3}\,\mathrm{d}z=\frac{2\pi\mathrm{i}}{2!}f''(0),\qquad f''(z)=-\cos z,$$

    故结果为 $\dfrac{2\pi\mathrm{i}}{2}\cdot(-1)=-\pi\mathrm{i}$。$\square$

## 习题

1. 计算 $\displaystyle\int_C z^2\,\mathrm{d}z$，其中 $C$ 是从 $0$ 到 $1+\mathrm{i}$ 的直线段。
2. 设 $f$ 在包含圆盘 $|z|\le1$ 的区域内解析且在该圆盘上 $|f(z)|\le1$，求 $|f'(0)|$ 的上界。

??? note "习题答案"
    **1.** 取 $z(t)=(1+\mathrm{i})t$（$0\le t\le1$），$\mathrm{d}z=(1+\mathrm{i})\,\mathrm{d}t$，故

    $$\int_C z^2\,\mathrm{d}z=\int_0^1(1+\mathrm{i})^3t^2\,\mathrm{d}t=\frac{(1+\mathrm{i})^3}{3}=\frac{-2+2\mathrm{i}}{3}.$$

    **2.** 由定理 4.1（$n=1$）与长大不等式，

    $$\left|f'(0)\right|=\left|\frac{1}{2\pi\mathrm{i}}\oint_{|z|=1}\frac{f(z)}{z^2}\,\mathrm{d}z\right|\le\frac{1}{2\pi}\cdot\frac{1}{1^2}\cdot2\pi\cdot1=1.$$

    上界为 $1$，且 $f(z)=z$ 时取到。$\square$

## 相关页面

- 先修：[解析函数](analytic.md)、[复数与平面点集](complex.md)：本页用到解析性、Cauchy–Riemann 方程以及曲线与区域概念。
- 后续：[解析函数的级数表示](series.md)、[留数及其应用](residue.md)把本页的积分公式用于级数展开与围道计算，[保形变换](conformal.md)则使用解析函数的积分性质与边界对应。
- 应用：[拉普拉斯变换](laplace-transform.md)、[数学物理方程与定解问题](pde-modeling.md)：积分公式用于反演与积分变换计算。
