# 复积分与 Cauchy 定理

复变函数的积分把实积分的 Riemann 和搬到复平面上，其值一般依赖积分路径。本页从复积分的定义与计算出发，先建立 Cauchy 积分定理与路径无关性，再给出 Cauchy 积分公式、Morera 定理与最大模原理。这些结论是后续级数展开、留数法与保形变换的起点。

!!! tip "前置与后续"
    前置：[解析函数](analytic.md)中的解析性与 Cauchy–Riemann 方程，以及[复数与平面点集](complex.md)中的曲线与区域概念。后续：[解析函数的级数表示](series.md)与[留数及其应用](residue.md)把本页结论用于展开与围道计算；[保形变换](conformal.md)与[拉普拉斯变换](laplace-transform.md)也使用积分公式。本区目录是[数学物理方法](index.md)。

## 1. 复积分的定义与性质

本节先定义复积分，再给出参数化计算方法与基本估计；这些性质是后续定理证明的工具。

!!! abstract "定义 1.1（复积分）"
    设 $C$ 是复平面上一条**逐段光滑**的有向曲线，$f$ 在 $C$ 上有定义。把 $C$ 任意分成 $n$ 段，分点为 $z_0,z_1,\dots,z_n$（$z_0$、$z_n$ 分别为起点、终点），在每段上任取 $\zeta_k$，令 $\lambda$ 为各小段长度的最大值。若 $\lambda\to0$ 时和式

    $$S_n=\sum_{k=1}^{n}f(\zeta_k)(z_k-z_{k-1})$$

    的极限存在且与分法及 $\zeta_k$ 的取法无关，则称此极限为 $f$ 沿 $C$ 的**复积分**（complex integral），记作

    $$\int_C f(z)\,\mathrm{d}z=\lim_{\lambda\to0}S_n.$$

    当 $f$ 在 $C$ 上连续时，该积分一定存在。

!!! abstract "定理 1.1（复积分的计算）"
    设 $C$ 由参数方程 $z=z(t)$（$a\le t\le b$）给出，参数增加方向为 $C$ 的方向，$z(t)$ 有连续导数，$f$ 在 $C$ 上连续。则

    $$\int_C f(z)\,\mathrm{d}z=\int_a^b f(z(t))z'(t)\,\mathrm{d}t.$$

    若 $C$ 是逐段光滑曲线，则分段计算后相加。

??? note "推导"
    **目标**：把复积分 $\int_C f(z)\,\mathrm{d}z$ 化为实积分 $\int_a^b f(z(t))z'(t)\,\mathrm{d}t$。

    **第一步（分割）**：对 $[a,b]$ 作分割 $a=t_0<t_1<\dots<t_n=b$，记 $\Delta t_k=t_k-t_{k-1}$，相应得到 $C$ 上分点 $z_k=z(t_k)$ 与子段上的点 $\zeta_k=z(\tau_k)$，其中 $\tau_k\in[t_{k-1},t_k]$。

    **第二步（比较 Riemann 和）**：由 $z$ 在 $[a,b]$ 上有连续导数，当分割的最大子段长度充分小时，$z(t_k)-z(t_{k-1})=z'(\tau_k)\Delta t_k+o(\Delta t_k)$ 对所有子段一致成立，且误差项之和趋于零，故

    $$\sum_{k=1}^{n}f(z(\tau_k))[z(t_k)-z(t_{k-1})]=\sum_{k=1}^{n}f(z(\tau_k))z'(\tau_k)\Delta t_k+o(1).$$

    **第三步（取极限）**：右端是实积分 $\int_a^b f(z(t))z'(t)\,\mathrm{d}t$ 的 Riemann 和，令分割的最大子段长度趋于零，两种和式的极限相同。$\square$

设 $f,g$ 在 $C$ 上连续，$\alpha,\beta$ 为复常数，则

$$\int_C[\alpha f(z)+\beta g(z)]\,\mathrm{d}z=\alpha\int_C f(z)\,\mathrm{d}z+\beta\int_C g(z)\,\mathrm{d}z.$$

若把 $C$ 的方向反转记为 $C^-$，则 $\int_{C^-}f\,\mathrm{d}z=-\int_C f\,\mathrm{d}z$；若 $C=C_1+C_2$ 首尾相接，则积分可分段相加。若 $|f(z)|\le M$ 且 $C$ 的长度为 $L$，则有**长大不等式**（ML inequality）

$$\left|\int_C f(z)\,\mathrm{d}z\right|\le\int_C|f(z)|\,|\mathrm{d}z|\le ML.$$

!!! example "例 1.1"
    分别沿两条路径计算 $\displaystyle\int_C\bar z\,\mathrm{d}z$：$C_1$ 是从 $0$ 到 $1+\mathrm{i}$ 的直线段；$C_2$ 先从 $0$ 沿实轴到 $1$，再竖直向上到 $1+\mathrm{i}$。

??? note "解答"
    沿 $C_1$：取 $z(t)=(1+\mathrm{i})t$（$0\le t\le1$），则 $\bar z=(1-\mathrm{i})t$、$\mathrm{d}z=(1+\mathrm{i})\mathrm{d}t$，故

    $$\int_{C_1}\bar z\,\mathrm{d}z=\int_0^1(1-\mathrm{i})(1+\mathrm{i})t\,\mathrm{d}t=\int_0^1 2t\,\mathrm{d}t=1.$$

    沿 $C_2$：第一段 $z=x$（$0\le x\le1$），积分为 $\int_0^1x\,\mathrm{d}x=\dfrac12$；第二段 $z=1+\mathrm{i}y$（$0\le y\le1$），$\bar z=1-\mathrm{i}y$、$\mathrm{d}z=\mathrm{i}\,\mathrm{d}y$，积分为

    $$\int_0^1(1-\mathrm{i}y)\mathrm{i}\,\mathrm{d}y=\int_0^1(\mathrm{i}+y)\,\mathrm{d}y=\mathrm{i}+\frac12.$$

    故 $\int_{C_2}\bar z\,\mathrm{d}z=1+\mathrm{i}$，与沿 $C_1$ 的结果不同；$\bar z$ 不是解析函数，积分值依赖路径。

## 2. Cauchy 积分定理

本节把解析性转化为闭路积分条件，约定简单闭曲线取正向（逆时针），并记 $\oint_C$ 为沿 $C$ 的积分。Cauchy 积分定理是后面原函数、积分公式与级数展开的共同基础。

!!! abstract "定理 2.1（Cauchy 积分定理）"
    设 $f$ 在**单连通区域** $D$ 内解析，$C$ 是 $D$ 内一条逐段光滑的简单闭曲线，取正向（逆时针）。则

    $$\oint_C f(z)\,\mathrm{d}z=0.$$

??? note "证明"
    **要证**：$\oint_C f(z)\,\mathrm{d}z=0$。

    **第一步（展开积分）**：先设 $f'$ 在 $D$ 内连续，记 $f=u+\mathrm{i}v$，$u_x=\partial u/\partial x$ 等；此时 $u,v$ 的一阶偏导连续，且由 $C$ 围成的区域 $G$ 含于 $D$。由 $\mathrm{d}z=\mathrm{d}x+\mathrm{i}\,\mathrm{d}y$，

    $$\oint_C f\,\mathrm{d}z=\oint_C(u\,\mathrm{d}x-v\,\mathrm{d}y)+\mathrm{i}\oint_C(v\,\mathrm{d}x+u\,\mathrm{d}y).$$

    **第二步（Green 公式）**：

    $$\oint_C(u\,\mathrm{d}x-v\,\mathrm{d}y)=\iint_G(-v_x-u_y)\,\mathrm{d}x\,\mathrm{d}y,\qquad \oint_C(v\,\mathrm{d}x+u\,\mathrm{d}y)=\iint_G(u_x-v_y)\,\mathrm{d}x\,\mathrm{d}y.$$

    **第三步（Cauchy–Riemann 方程）**：由解析性与 Cauchy–Riemann 方程，$u_x=v_y$、$u_y=-v_x$，两个被积函数都为零，从而 $\oint_C f\,\mathrm{d}z=0$。一般情形下 $f'$ 不一定连续，Goursat 用三角形分割与逐次二分证明结论仍成立，本课程直接采用该一般结论。$\square$

一般逐段光滑闭曲线可分解为有限条简单闭曲线（按方向相加），故定理对任意逐段光滑闭曲线也成立。

**单连通**的条件不能去掉。例如 $f(z)=1/z$ 在圆环 $0<|z|<2$ 内解析，但取 $z=\mathrm{e}^{\mathrm{i}\theta}$（$0\le\theta\le2\pi$），有 $\oint_{|z|=1}z^{-1}\,\mathrm{d}z=\int_0^{2\pi}\mathrm{i}\,\mathrm{d}\theta=2\pi\mathrm{i}\ne0$；该圆环非单连通，$|z|=1$ 的内部含不在定义域内的点 $z=0$。

对多连通区域，Cauchy 定理推广为：若 $f$ 在由外边界 $C_0$ 与内边界 $C_1,\dots,C_m$ 围成的区域内解析，且在各边界上连续，则沿所有边界（外边界逆时针、内边界顺时针）的积分之和为零。特别地，绕内边界一周的积分等于绕外边界一周的积分，这称为**积分路径的变形原理**。

## 3. 原函数与路径无关

本节利用 Cauchy 定理说明：单连通区域上解析函数的积分只依赖端点，因而可以像实积分一样由原函数计算。

!!! abstract "定义 3.1（原函数）"
    设 $f$ 在区域 $D$ 内有定义。若存在解析函数 $F$，使 $F'(z)=f(z)$ 对一切 $z\in D$ 成立，则称 $F$ 为 $f$ 的**原函数**（primitive）。

!!! abstract "定理 3.1（原函数存在定理）"
    设 $f$ 在单连通区域 $D$ 内解析，则 $f$ 在 $D$ 内有原函数 $F$，并且对 $D$ 内任意连接 $z_0$ 与 $z_1$ 的逐段光滑曲线 $C$，有

    $$\int_C f(z)\,\mathrm{d}z=F(z_1)-F(z_0),$$

    即积分只与起点、终点有关，与路径无关。

??? note "证明"
    **要证**：存在 $D$ 内的解析函数 $F$ 使 $F'(z)=f(z)$，并且对 $D$ 内任意连接 $z_0$ 与 $z_1$ 的逐段光滑曲线 $C$，有 $\int_C f(z)\,\mathrm{d}z=F(z_1)-F(z_0)$。

    **第一步（变上限积分）**：固定 $z_0\in D$，对任意 $z\in D$ 沿 $D$ 内连接 $z_0$ 与 $z$ 的逐段光滑曲线定义

    $$F(z)=\int_{z_0}^{z}f(\zeta)\,\mathrm{d}\zeta.$$

    由定理 2.1 及一般闭曲线情形，$D$ 内闭曲线积分为零，故所定义积分与路径无关，$F$ 是 $D$ 内的单值函数。

    **第二步（求导）**：取 $\Delta z\ne0$ 充分小，使从 $z$ 到 $z+\Delta z$ 的线段含于 $D$，则

    $$\frac{F(z+\Delta z)-F(z)}{\Delta z}=\frac{1}{\Delta z}\int_z^{z+\Delta z}f(\zeta)\,\mathrm{d}\zeta=f(z)+\frac{1}{\Delta z}\int_z^{z+\Delta z}[f(\zeta)-f(z)]\,\mathrm{d}\zeta.$$

    由 $f$ 连续与长大不等式，当 $\Delta z\to0$ 时第二项趋于零，故 $F'(z)=f(z)$，$F$ 解析。

    **第三步（端点公式）**：沿 $C$ 分段用 $F'=f$ 与微积分基本定理，得 $\int_C f\,\mathrm{d}z=F(z_1)-F(z_0)$；任意两个原函数相差常数。$\square$

## 4. Cauchy 积分公式

本节把解析函数在内部一点的值写成边界上的积分，并推出各阶导数公式。

!!! abstract "定理 4.1（Cauchy 积分公式）"
    设 $f$ 在单连通区域 $D$ 内解析，$C$ 是 $D$ 内一条简单闭曲线且取正向，$z_0$ 位于 $C$ 的内部。则

    $$f(z_0)=\frac{1}{2\pi\mathrm{i}}\oint_C\frac{f(z)}{z-z_0}\,\mathrm{d}z.$$

    公式表明：解析函数在内部一点的值由它在边界上的值完全决定。这是“整体决定局部”的第一个定量表达。

??? note "证明"
    **要证**：$f(z_0)=\dfrac{1}{2\pi\mathrm{i}}\oint_C\dfrac{f(z)}{z-z_0}\,\mathrm{d}z$。

    **第一步（缩圈）**：以 $z_0$ 为圆心、$\rho>0$ 为半径作小圆 $C_\rho$，使 $C_\rho$ 及其内部含于 $C$ 的内部。由第 2 节多连通区域的 Cauchy 定理，

    $$\oint_C\frac{f(z)}{z-z_0}\,\mathrm{d}z=\oint_{C_\rho}\frac{f(z)}{z-z_0}\,\mathrm{d}z.$$

    **第二步（拆项）**：写 $f(z)=f(z_0)+[f(z)-f(z_0)]$，则

    $$\oint_{C_\rho}\frac{f(z)}{z-z_0}\,\mathrm{d}z=f(z_0)\oint_{C_\rho}\frac{\mathrm{d}z}{z-z_0}+\oint_{C_\rho}\frac{f(z)-f(z_0)}{z-z_0}\,\mathrm{d}z.$$

    **第三步（计算与估计）**：取 $z=z_0+\rho\mathrm{e}^{\mathrm{i}\theta}$（$0\le\theta\le2\pi$），得 $\oint_{C_\rho}\frac{\mathrm{d}z}{z-z_0}=\int_0^{2\pi}\mathrm{i}\,\mathrm{d}\theta=2\pi\mathrm{i}$，故第一项为 $2\pi\mathrm{i}f(z_0)$。对第二项，由 $f$ 连续，任给 $\varepsilon>0$，当 $\rho$ 足够小时 $|f(z)-f(z_0)|<\varepsilon$；由长大不等式其模不超过 $\frac{\varepsilon}{\rho}\cdot2\pi\rho=2\pi\varepsilon$。令 $\rho\to0$，第二项为零。$\square$

!!! abstract "定理 4.2（高阶导数公式）"
    设 $f$ 在单连通区域 $D$ 内解析，$C$ 是 $D$ 内一条简单闭曲线且取正向，$z_0$ 位于 $C$ 的内部。则 $f$ 在 $z_0$ 处有各阶导数，且

    $$f^{(n)}(z_0)=\frac{n!}{2\pi\mathrm{i}}\oint_C\frac{f(z)}{(z-z_0)^{n+1}}\,\mathrm{d}z,\qquad n=0,1,2,\dots$$

    因此解析函数自动具有任意阶导数，这与实可导函数形成鲜明对比。

??? note "推导"
    **目标**：先证 $n=1$ 的公式，$n\ge2$ 重复同一论证；得到 $f^{(n)}(z_0)=\dfrac{n!}{2\pi\mathrm{i}}\oint_C\dfrac{f(z)}{(z-z_0)^{n+1}}\,\mathrm{d}z$。

    **第一步（差商）**：对 $f(z_0)=\frac{1}{2\pi\mathrm{i}}\oint_C\frac{f(z)}{z-z_0}\,\mathrm{d}z$ 关于 $z_0$ 取差商，得

    $$\frac{f(z_0+\Delta z_0)-f(z_0)}{\Delta z_0}=\frac{1}{2\pi\mathrm{i}}\oint_C\frac{f(z)}{(z-z_0-\Delta z_0)(z-z_0)}\,\mathrm{d}z.$$

    **第二步（取极限）**：当 $\Delta z_0\to0$ 时，因 $z$ 在 $C$ 上时 $|z-z_0|$ 有正下界，被积函数一致趋于 $\dfrac{f(z)}{(z-z_0)^2}$，故可交换极限与积分，得 $f'(z_0)=\dfrac{1}{2\pi\mathrm{i}}\oint_C\dfrac{f(z)}{(z-z_0)^2}\,\mathrm{d}z$。

    **第三步（重复论证）**：对 $f^{(n)}$ 每次求导都在分母增加一个 $(z-z_0)$ 因子并产生因子 $n!$；用同一正下界估计余项，可交换极限与积分，归纳得一般公式。$\square$

## 5. Morera 定理与最大模原理

Cauchy 定理的逆命题给出判断解析性的 Morera 定理；Cauchy 积分公式则推出最大模原理（maximum modulus principle），说明解析函数的模在区域内部不能取极大值。

!!! abstract "定理 5.1（Morera 定理）"
    设 $f$ 在区域 $D$ 内连续，且对 $D$ 内任一条逐段光滑闭曲线 $C$ 都有 $\oint_C f(z)\,\mathrm{d}z=0$，则 $f$ 在 $D$ 内解析。

??? note "证明"
    **要证**：若 $f$ 在 $D$ 内连续且沿 $D$ 内一切逐段光滑闭曲线的积分为零，则 $f$ 在 $D$ 内解析。

    **第一步（构造原函数）**：固定 $z_0\in D$，沿 $D$ 内连接 $z_0$ 与 $z$ 的逐段光滑曲线定义 $F(z)=\int_{z_0}^{z}f(\zeta)\,\mathrm{d}\zeta$。条件保证积分与路径无关，故 $F$ 单值。

    **第二步（求导）**：与定理 3.1 证明的第二步相同，沿 $z$ 到 $z+\Delta z$ 的小线段积分并令 $\Delta z\to0$，由 $f$ 连续得 $F'(z)=f(z)$。

    **第三步（解析性）**：于是 $F$ 在 $D$ 内解析；在 $D$ 内各点的小圆盘上应用定理 4.2，$F$ 的各阶导数存在，故 $f=F'$ 也可导，即 $f$ 在 $D$ 内解析。$\square$

!!! abstract "定理 5.2（最大模原理）"
    设 $f$ 在区域 $D$ 内解析且不恒为常数，则 $|f(z)|$ 在 $D$ 内不能达到最大值。换言之，若 $|f|$ 在 $D$ 内某点达到最大值，则 $f$ 必为常数。

??? note "证明"
    **要证**：若 $|f|$ 在 $z_0\in D$ 达到最大值 $M$，则 $f$ 在 $D$ 内恒为常数。

    **第一步（局部平均）**：取 $\rho>r>0$ 使 $\{|z-z_0|\le\rho\}\subseteq D$。在圆盘 $|z-z_0|<\rho$ 上对圆周 $|z-z_0|=r$ 应用定理 4.1，参数化得

    $$f(z_0)=\frac{1}{2\pi}\int_0^{2\pi}f(z_0+r\mathrm{e}^{\mathrm{i}\theta})\,\mathrm{d}\theta.$$

    于是 $M=|f(z_0)|\le\frac{1}{2\pi}\int_0^{2\pi}|f(z_0+r\mathrm{e}^{\mathrm{i}\theta})|\,\mathrm{d}\theta\le M$。两处不等号都取等号，故圆周上 $|f|\equiv M$ 且各 $f(z_0+r\mathrm{e}^{\mathrm{i}\theta})$ 与 $f(z_0)$ 同向，从而 $f(z_0+r\mathrm{e}^{\mathrm{i}\theta})=f(z_0)$。

    **第二步（圆内恒值）**：对 $|w-z_0|<r$，对 $g(z)=f(z)-f(z_0)$ 在同一圆盘上应用定理 4.1，得 $g(w)=0$，故 $f(w)=f(z_0)$。

    **第三步（连通扩张）**：令 $U=\{z\in D:f(z)=f(z_0)\}$。对 $U$ 中任一点重复第一、二步的论证，可知 $U$ 中每点有邻域含于 $U$，故 $U$ 非空且开；由 $f$ 连续 $U$ 闭。$D$ 连通，故 $U=D$，即 $f$ 为常数。$\square$

最大模原理说明解析函数不能有内部的严格极大值，常用于证明函数恒为常数或估计边界上的最大模。对 $1/f$ 应用它还可得最小模原理：若 $f$ 在 $D$ 内解析、不恒为常数且处处不为零，则 $|f|$ 在 $D$ 内不能达到最小值。

## 例题

!!! example "例 6.1（Cauchy 积分公式与高阶导数公式）"
    计算 $\displaystyle\oint_{|z|=2}\frac{\mathrm{e}^z}{z-1}\,\mathrm{d}z$ 与 $\displaystyle\oint_{|z|=1}\frac{\cos z}{z^3}\,\mathrm{d}z$（两圆均取正向）。

??? note "解答"
    第一个积分：$f(z)=\mathrm{e}^z$ 处处解析，$z_0=1$ 在圆内，由定理 4.1，

    $$\oint_{|z|=2}\frac{\mathrm{e}^z}{z-1}\,\mathrm{d}z=2\pi\mathrm{i}\,\mathrm{e}=2\pi\mathrm{e}\,\mathrm{i}.$$

    第二个积分：$f(z)=\cos z$ 处处解析，$z_0=0$ 在圆内，由定理 4.2（$n=2$），

    $$\oint_{|z|=1}\frac{\cos z}{z^3}\,\mathrm{d}z=\frac{2\pi\mathrm{i}}{2!}f''(0)=\pi\mathrm{i}\cdot(-\cos0)=-\pi\mathrm{i}.$$

## 习题

1. 计算 $\displaystyle\int_C z^2\,\mathrm{d}z$，其中 $C$ 是从 $0$ 到 $1+\mathrm{i}$ 的直线段。
2. 设 $f$ 在包含圆盘 $|z|\le1$ 的区域内解析且在该圆盘上 $|f(z)|\le1$，求 $|f'(0)|$ 的上界。

??? note "习题答案"
    **1.** 取 $z(t)=(1+\mathrm{i})t$（$0\le t\le1$），$\mathrm{d}z=(1+\mathrm{i})\,\mathrm{d}t$，故 $\int_C z^2\,\mathrm{d}z=\int_0^1(1+\mathrm{i})^3t^2\,\mathrm{d}t=\dfrac{(1+\mathrm{i})^3}{3}=\dfrac{-2+2\mathrm{i}}{3}$。

    **2.** 由定理 4.2（$n=1$）与长大不等式，

    $$\left|f'(0)\right|=\left|\frac{1}{2\pi\mathrm{i}}\oint_{|z|=1}\frac{f(z)}{z^2}\,\mathrm{d}z\right|\le\frac{1}{2\pi}\cdot\frac{1}{1^2}\cdot2\pi\cdot1=1.$$

    上界为 $1$，且 $f(z)=z$ 时取到。

## 相关页面

- 先修：[解析函数](analytic.md)、[复数与平面点集](complex.md)：本页用到解析性、Cauchy–Riemann 方程以及曲线与区域概念。
- 后续：[解析函数的级数表示](series.md)、[留数及其应用](residue.md)、[保形变换](conformal.md)：Cauchy 积分公式是级数展开与留数计算的基础，保形变换使用解析函数的积分性质。
- 应用：[拉普拉斯变换](laplace-transform.md)、[数学物理方程与定解问题](pde-modeling.md)：积分公式用于反演与积分变换计算。
