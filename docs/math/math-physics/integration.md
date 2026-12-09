# 复积分与 Cauchy 定理

复积分把实积分的 Riemann 和搬到复平面上。它的定义与实积分几乎逐字相同，但由于积分路径是平面曲线，积分值一般依赖路径。Cauchy 积分定理指出：解析函数的积分在单连通区域内与路径无关，闭路积分为零。这条定理是复分析的地基——原函数、Cauchy 积分公式、级数展开与留数定理都从它生长出来。

!!! tip "前置与后续"
    前置：[解析函数](analytic.md)与[复数与平面点集](complex.md)中的曲线、区域概念。后续：[解析函数的级数表示](series.md)、[留数及其应用](residue.md)；积分公式在[保形变换](conformal.md)与[拉普拉斯变换](laplace-transform.md)中反复使用。

## 1. 复积分的定义与性质

!!! abstract "定义 1.1（复积分）"
    设 $C$ 是复平面上一条**逐段光滑**的有向曲线，$f$ 在 $C$ 上有定义。把 $C$ 任意分成 $n$ 段，分点为 $z_0,z_1,\dots,z_n$（$z_0$ 为起点，$z_n$ 为终点），在每段上任取 $\zeta_k$，作和
    
    $$S_n=\sum_{k=1}^{n}f(\zeta_k)(z_k-z_{k-1}).$$
    
    当各小段长度最大值 $\lambda\to0$ 时，若 $S_n$ 的极限存在且与分法及 $\zeta_k$ 的取法无关，则称此极限为 $f$ 沿 $C$ 的**复积分**（complex integral），记作
    
    $$\int_C f(z)\,\mathrm{d}z=\lim_{\lambda\to0}\sum_{k=1}^{n}f(\zeta_k)(z_k-z_{k-1}).$$
    
    当 $f$ 在 $C$ 上连续时，该积分一定存在。

!!! abstract "定理 1.1（复积分的计算）"
    设 $C$ 由参数方程 $z=z(t)$（$a\le t\le b$）给出，$z(t)$ 有连续导数，$f$ 在 $C$ 上连续，则
    
    $$\int_C f(z)\,\mathrm{d}z=\int_a^b f(z(t))z'(t)\,\mathrm{d}t.$$
    
    若 $C$ 是逐段光滑曲线，则分段计算后相加。

??? note "推导"
    **目标**：把复积分 $\int_C f(z)\,\mathrm{d}z$ 化成实积分 $\int_a^b f(z(t))z'(t)\,\mathrm{d}t$。

    对 $[a,b]$ 作分割 $a=t_0<t_1<\dots<t_n=b$，相应得到 $C$ 上的分点 $z_k=z(t_k)$ 与子段上的点 $\zeta_k=z(\tau_k)$。由 $z(t)$ 的可微性（把增量写成一阶近似）$z(t_k)-z(t_{k-1})\approx z'(\tau_k)\Delta t_k$，故 Riemann 和
    
    $$\sum_{k=1}^{n}f(z(\tau_k))[z(t_k)-z(t_{k-1})]\approx\sum_{k=1}^{n}f(z(\tau_k))z'(\tau_k)\Delta t_k.$$
    
    右端正是实积分 $\int_a^b f(z(t))z'(t)\,\mathrm{d}t$ 的 Riemann 和。令分割加细，两种 Riemann 和的极限相同，故复积分就等于这个实积分：$\int_C f(z)\,\mathrm{d}z=\int_a^b f(z(t))z'(t)\,\mathrm{d}t$。$\square$

复积分具有与实积分类似的线性性质：

$$\int_C[\alpha f(z)+\beta g(z)]\,\mathrm{d}z=\alpha\int_C f(z)\,\mathrm{d}z+\beta\int_C g(z)\,\mathrm{d}z.$$

若把 $C$ 的方向反转记为 $C^-$，则 $\int_{C^-}f\,\mathrm{d}z=-\int_C f\,\mathrm{d}z$；若 $C=C_1+C_2$ 首尾相接，则积分可分段相加。最重要的大小估计是**长大不等式**（ML inequality）：若 $|f(z)|\le M$ 且 $C$ 的长度为 $L$，则

$$\left|\int_C f(z)\,\mathrm{d}z\right|\le\int_C|f(z)|\,|\mathrm{d}z|\le ML.$$

!!! example "例 1.1"
    分别沿两条路径计算 $\displaystyle\int_C\bar z\,\mathrm{d}z$：路径 $C_1$ 是从 $0$ 到 $1+\mathrm{i}$ 的直线段；路径 $C_2$ 先从 $0$ 沿实轴到 $1$，再竖直向上到 $1+\mathrm{i}$。

??? note "解答"
    沿 $C_1$：$z(t)=(1+\mathrm{i})t$，$0\le t\le1$，$\bar z=(1-\mathrm{i})t$，$\mathrm{d}z=(1+\mathrm{i})\mathrm{d}t$，故
    
    $$\int_{C_1}\bar z\,\mathrm{d}z=\int_0^1(1-\mathrm{i})(1+\mathrm{i})t\,\mathrm{d}t=\int_0^12t\,\mathrm{d}t=1.$$
    
    沿 $C_2$：第一段 $z=x$（$0\le x\le1$），$\bar z=x$，积分为 $\int_0^1x\,\mathrm{d}x=\dfrac12$；第二段 $z=1+\mathrm{i}y$（$0\le y\le1$），$\bar z=1-\mathrm{i}y$，$\mathrm{d}z=\mathrm{i}\,\mathrm{d}y$，积分为
    
    $$\int_0^1(1-\mathrm{i}y)\mathrm{i}\,\mathrm{d}y=\int_0^1(\mathrm{i}+y)\,\mathrm{d}y=\mathrm{i}+\frac12.$$
    
    故 $\int_{C_2}\bar z\,\mathrm{d}z=1+\mathrm{i}$，与沿 $C_1$ 的结果不同。$\bar z$ 不是解析函数，积分值依赖路径，这与下一节的 Cauchy 定理形成对照。

## 2. Cauchy 积分定理

!!! abstract "定理 2.1（Cauchy 积分定理）"
    设 $f$ 在**单连通区域** $D$ 内解析，$C$ 是 $D$ 内任一条逐段光滑的**闭曲线**，则
    
    $$\oint_C f(z)\,\mathrm{d}z=0.$$
    
    等价地说：解析函数沿 $D$ 内任何闭曲线的积分都为零。

??? note "证明"
    **要证**：对 $D$ 内任一条逐段光滑闭曲线 $C$，有 $\oint_C f(z)\,\mathrm{d}z=0$。

    先假设 $f'$ 在 $D$ 内连续。记 $f=u+\mathrm{i}v$，$\mathrm{d}z=\mathrm{d}x+\mathrm{i}\,\mathrm{d}y$，则
    
    $$\oint_C f\,\mathrm{d}z=\oint_C(u\,\mathrm{d}x-v\,\mathrm{d}y)+\mathrm{i}\oint_C(v\,\mathrm{d}x+u\,\mathrm{d}y).$$
    
    设 $C$ 围成的区域为 $G$（单连通保证 $G\subseteq D$）。由 Green 公式，
    
    $$\oint_C(u\,\mathrm{d}x-v\,\mathrm{d}y)=\iint_G(-v_x-u_y)\,\mathrm{d}x\,\mathrm{d}y,\qquad \oint_C(v\,\mathrm{d}x+u\,\mathrm{d}y)=\iint_G(u_x-v_y)\,\mathrm{d}x\,\mathrm{d}y.$$
    
    由 C–R 方程 $u_x=v_y$，$u_y=-v_x$，两个被积函数都为零，故两个积分都为零，从而 $\oint_C f\,\mathrm{d}z=0$。
    
    一般情形下 $f'$ 未必连续，Goursat 用三角形分割与逐次二分证明了对任何解析函数结论仍成立；本课程直接采用一般情形。$\square$

Cauchy 定理中“单连通”的条件不能去掉。例如 $f(z)=1/z$ 在挖去原点的圆环 $0<|z|<2$ 内解析，但沿 $|z|=1$ 的积分等于 $2\pi\mathrm{i}\ne0$；原因是该圆环不是单连通的，$|z|=1$ 的内部含有不属于定义域的点 $z=0$。

对多连通区域，Cauchy 定理推广为：若 $f$ 在由外边界 $C_0$ 与内边界 $C_1,\dots,C_m$ 围成的区域内解析，且在各边界上连续，则沿所有边界（外边界逆时针、内边界顺时针）的积分之和为零。特别地，绕内边界一周的积分等于绕外边界一周的积分，这称为**积分路径的变形原理**。

## 3. 原函数与路径无关

!!! abstract "定理 3.1（原函数存在定理）"
    设 $f$ 在单连通区域 $D$ 内解析，则 $f$ 在 $D$ 内有**原函数**（primitive）：存在解析函数 $F$，使 $F'(z)=f(z)$。此时对 $D$ 内任意连接 $z_0$ 与 $z_1$ 的逐段光滑曲线 $C$，有
    
    $$\int_C f(z)\,\mathrm{d}z=F(z_1)-F(z_0),$$
    
    即积分只与起点、终点有关，与路径无关。

??? note "证明"
    **要证**：存在 $D$ 内的解析函数 $F$，使 $F'(z)=f(z)$；并且对 $D$ 内任意连接 $z_0$ 与 $z_1$ 的逐段光滑曲线 $C$，有 $\int_C f(z)\,\mathrm{d}z=F(z_1)-F(z_0)$。

    固定 $z_0\in D$，对任意 $z\in D$ 定义
    
    $$F(z)=\int_{z_0}^{z}f(\zeta)\,\mathrm{d}\zeta,$$
    
    由 Cauchy 定理，该积分与路径无关，故 $F$ 是单值函数。取 $\Delta z$ 使 $z+\Delta z\in D$，沿从 $z$ 到 $z+\Delta z$ 的直线段积分，
    
    $$\frac{F(z+\Delta z)-F(z)}{\Delta z}=\frac{1}{\Delta z}\int_z^{z+\Delta z}f(\zeta)\,\mathrm{d}\zeta=f(z)+\frac{1}{\Delta z}\int_z^{z+\Delta z}[f(\zeta)-f(z)]\,\mathrm{d}\zeta.$$
    
    由 $f$ 连续，当 $\Delta z\to0$ 时第二个积分趋于零，故 $F'(z)=f(z)$。再由 $F'=f$ 与微积分基本定理，任意原函数只差常数，且 $\int_C f\,\mathrm{d}z=F(z_1)-F(z_0)$。$\square$

!!! example "例 3.1"
    计算 $\displaystyle\oint_{|z-a|=r}\frac{\mathrm{d}z}{z-a}$，其中 $r>0$。

??? note "解答"
    参数化 $z=a+r\mathrm{e}^{\mathrm{i}\theta}$，$0\le\theta\le2\pi$，则 $\mathrm{d}z=r\mathrm{e}^{\mathrm{i}\theta}\mathrm{i}\,\mathrm{d}\theta$，$z-a=r\mathrm{e}^{\mathrm{i}\theta}$，故
    
    $$\oint_{|z-a|=r}\frac{\mathrm{d}z}{z-a}=\int_0^{2\pi}\frac{r\mathrm{e}^{\mathrm{i}\theta}\mathrm{i}}{r\mathrm{e}^{\mathrm{i}\theta}}\,\mathrm{d}\theta=\mathrm{i}\int_0^{2\pi}\mathrm{d}\theta=2\pi\mathrm{i}.$$
    
    注意 $1/(z-a)$ 在 $z=a$ 无定义，故不能在含 $a$ 的区域内应用 Cauchy 定理；积分值与 $r$ 无关。

## 4. Cauchy 积分公式

!!! abstract "定理 4.1（Cauchy 积分公式）"
    设 $f$ 在单连通区域 $D$ 内解析，$C$ 是 $D$ 内一条简单闭曲线，$z_0$ 位于 $C$ 的内部，则
    
    $$f(z_0)=\frac{1}{2\pi\mathrm{i}}\oint_C\frac{f(z)}{z-z_0}\,\mathrm{d}z.$$
    
    公式表明：解析函数在区域内部任意一点的值，完全由它在边界上的值决定。这是复分析“整体决定局部”的第一个定量表达。

??? note "证明"
    **要证**：$f(z_0)=\dfrac{1}{2\pi\mathrm{i}}\oint_C\dfrac{f(z)}{z-z_0}\,\mathrm{d}z$，即 $f$ 在内部一点的值完全由它在边界 $C$ 上的值决定。

    以 $z_0$ 为圆心、$\rho>0$ 为半径作小圆 $C_\rho$，使 $C_\rho$ 完全位于 $C$ 内部。由多连通区域的 Cauchy 定理，
    
    $$\oint_C\frac{f(z)}{z-z_0}\,\mathrm{d}z=\oint_{C_\rho}\frac{f(z)}{z-z_0}\,\mathrm{d}z.$$
    
    把分子写成 $f(z)=f(z_0)+[f(z)-f(z_0)]$，则
    
    $$\oint_{C_\rho}\frac{f(z)}{z-z_0}\,\mathrm{d}z=f(z_0)\oint_{C_\rho}\frac{\mathrm{d}z}{z-z_0}+\oint_{C_\rho}\frac{f(z)-f(z_0)}{z-z_0}\,\mathrm{d}z.$$
    
    第一项由例 3.1 等于 $2\pi\mathrm{i}f(z_0)$。对第二项，由 $f$ 连续，任给 $\varepsilon>0$，当 $\rho$ 足够小时 $|f(z)-f(z_0)|<\varepsilon$，故其绝对值不超过 $\dfrac{\varepsilon}{\rho}\cdot2\pi\rho=2\pi\varepsilon$。令 $\rho\to0$ 得第二项为零，于是公式成立。$\square$

!!! abstract "定理 4.2（高阶导数公式）"
    设 $f$ 在单连通区域 $D$ 内解析，$C$ 是 $D$ 内一条简单闭曲线，$z_0$ 位于 $C$ 的内部，则 $f$ 在 $z_0$ 处有各阶导数，且
    
    $$f^{(n)}(z_0)=\frac{n!}{2\pi\mathrm{i}}\oint_C\frac{f(z)}{(z-z_0)^{n+1}}\,\mathrm{d}z,\qquad n=0,1,2,\dots$$
    
    因此解析函数自动具有**任意阶导数**，这与实可导函数形成鲜明对比。

??? note "推导"
    **目标**：在积分号下关于 $z_0$ 逐次求导，得到 $f^{(n)}(z_0)=\dfrac{n!}{2\pi\mathrm{i}}\oint_C\dfrac{f(z)}{(z-z_0)^{n+1}}\,\mathrm{d}z$（$n=0,1,2,\dots$）。

    对 $f(z_0)=\dfrac{1}{2\pi\mathrm{i}}\oint_C\dfrac{f(z)}{z-z_0}\,\mathrm{d}z$ 在积分号下关于 $z_0$ 求导：先证 $n=1$，
    
    $$\frac{f(z_0+\Delta z_0)-f(z_0)}{\Delta z_0}=\frac{1}{2\pi\mathrm{i}}\oint_C\frac{f(z)}{(z-z_0-\Delta z_0)(z-z_0)}\,\mathrm{d}z.$$
    
    当 $\Delta z_0\to0$ 时，被积函数一致趋于 $\dfrac{f(z)}{(z-z_0)^2}$（因为 $z$ 在 $C$ 上，$|z-z_0|$ 有正的下界），故可交换极限与积分，得 $f'(z_0)=\dfrac{1}{2\pi\mathrm{i}}\oint_C\dfrac{f(z)}{(z-z_0)^2}\,\mathrm{d}z$。对 $f^{(n)}$ 重复同一论证（每一步都用 $|z-z_0|$ 在 $C$ 上的正下界估计余项），即得一般公式 $f^{(n)}(z_0)=\dfrac{n!}{2\pi\mathrm{i}}\oint_C\dfrac{f(z)}{(z-z_0)^{n+1}}\,\mathrm{d}z$（$n=0,1,2,\dots$）。$\square$

## 5. Morera 定理与最大模原理

!!! abstract "定理 5.1（Morera 定理）"
    设 $f$ 在区域 $D$ 内连续，且对 $D$ 内任一条逐段光滑闭曲线 $C$ 都有 $\oint_C f(z)\,\mathrm{d}z=0$，则 $f$ 在 $D$ 内解析。

??? note "证明"
    **要证**：若 $f$ 在 $D$ 内连续，且沿 $D$ 内一切逐段光滑闭曲线的积分都为零，则 $f$ 在 $D$ 内解析。

    在 $D$ 内固定 $z_0$，定义 $F(z)=\int_{z_0}^{z}f(\zeta)\,\mathrm{d}\zeta$。条件保证该积分与路径无关，故 $F$ 单值。对 $\Delta z\to0$，沿从 $z$ 到 $z+\Delta z$ 的直线段积分，
    
    $$\frac{F(z+\Delta z)-F(z)}{\Delta z}=\frac{1}{\Delta z}\int_z^{z+\Delta z}f(\zeta)\,\mathrm{d}\zeta=f(z)+\frac{1}{\Delta z}\int_z^{z+\Delta z}[f(\zeta)-f(z)]\,\mathrm{d}\zeta.$$
    
    由 $f$ 连续，第二个积分当 $\Delta z\to0$ 时趋于零，故 $F'(z)=f(z)$，即 $F$ 解析且 $F'=f$。由定理 4.2，解析函数 $F$ 的导数 $F'=f$ 仍解析，故 $f$ 解析。$\square$

!!! abstract "定理 5.2（最大模原理）"
    设 $f$ 在区域 $D$ 内解析且不恒为常数，则 $|f(z)|$ 在 $D$ 内不能达到最大值。换言之，若 $|f|$ 在 $D$ 内某点达到最大值，则 $f$ 必为常数。

??? note "证明"
    **要证**：若 $|f|$ 在 $D$ 内某点 $z_0$ 取到最大值，则 $f$ 在 $D$ 内必恒为常数。

    反证。设 $|f|$ 在 $z_0\in D$ 达到最大值 $M=|f(z_0)|$。在 $z_0$ 的邻域内把 $f$ 展开为幂级数（见[解析函数的级数表示](series.md)）
    
    $$f(z)=c_0+c_n(z-z_0)^n+\cdots,\qquad c_n\ne0,$$
    
    其中 $n\ge1$ 是第一个非零项的次数，$c_0=f(z_0)$。令 $z=z_0+\rho\mathrm{e}^{\mathrm{i}\theta}$，取 $\theta$ 使 $c_n\rho^n\mathrm{e}^{\mathrm{i}n\theta}$ 与 $c_0$ 同向，则当 $\rho$ 充分小时，$f(z)$ 的模为
    
    $$|f(z)|=|c_0|+|c_n|\rho^n+o(\rho^n)>|c_0|=M,$$
    
    与 $M$ 是最大值矛盾。故 $f$ 只能是常数。$\square$

最大模原理说明解析函数不能有“内部的严格极大值”，这与调和函数的极值原理一脉相承。它常用于证明解析函数恒为常数，或给出函数在边界上的最大模估计。

与最大模原理对偶，若 $f$ 在区域 $D$ 内解析、不恒为常数且处处不为零，则 $|f(z)|$ 在 $D$ 内也不能达到最小值（最小模原理）；对 $1/f$ 应用最大模原理即可得到。

## 例题

!!! example "例 6.1"
    计算积分 $\displaystyle\oint_{|z|=2}\frac{\mathrm{e}^z}{z-1}\,\mathrm{d}z$ 与 $\displaystyle\oint_{|z|=1}\frac{\cos z}{z^3}\,\mathrm{d}z$。

??? note "解答"
    第一个积分：$f(z)=\mathrm{e}^z$ 在 $|z|\le2$ 内解析，$z_0=1$ 在圆内，由 Cauchy 积分公式
    
    $$\oint_{|z|=2}\frac{\mathrm{e}^z}{z-1}\,\mathrm{d}z=2\pi\mathrm{i}\,\mathrm{e}^1=2\pi\mathrm{e}\,\mathrm{i}.$$
    
    第二个积分：$f(z)=\cos z$ 在 $|z|\le1$ 内解析，$z_0=0$ 是分母的三重零点，由高阶导数公式（$n=2$）
    
    $$\oint_{|z|=1}\frac{\cos z}{z^3}\,\mathrm{d}z=\frac{2\pi\mathrm{i}}{2!}f''(0)=\pi\mathrm{i}\cdot(-\cos0)=-\pi\mathrm{i}.$$

## 习题

1. 计算 $\displaystyle\int_C z^2\,\mathrm{d}z$，其中 $C$ 是从 $0$ 到 $1+\mathrm{i}$ 的直线段。
2. 利用长大不等式估计 $\displaystyle\left|\oint_{|z|=2}\frac{\mathrm{e}^z}{z^2+1}\,\mathrm{d}z\right|$。
3. 设 $f$ 在 $|z|\le1$ 上解析且 $|f(z)|\le1$，求 $|f'(0)|$ 的上界。
4. 计算 $\displaystyle\oint_{|z-i|=1}\frac{z^2+1}{(z-i)^2}\,\mathrm{d}z$。

??? note "习题答案"
    **1.** $z(t)=(1+\mathrm{i})t$，$\mathrm{d}z=(1+\mathrm{i})\mathrm{d}t$，故积分 $=\int_0^1(1+\mathrm{i})^3t^2\,\mathrm{d}t=(1+\mathrm{i})^3/3=\dfrac{-2+2\mathrm{i}}{3}$。
    
    **2.** 在 $|z|=2$ 上，$|\mathrm{e}^z|=\mathrm{e}^{\operatorname{Re}z}\le\mathrm{e}^2$，$|z^2+1|\ge|z|^2-1=3$，曲线长 $L=4\pi$，故积分模不超过 $\dfrac{\mathrm{e}^2}{3}\cdot4\pi=\dfrac{4\pi\mathrm{e}^2}{3}$。
    
    **3.** 由高阶导数公式（$n=1$）与长大不等式，$|f'(0)|\le\dfrac{1}{2\pi}\cdot\dfrac{1}{1^2}\cdot2\pi\cdot1=1$。
    
    **4.** $f(z)=z^2+1$ 在 $|z-i|\le1$ 内解析，$f'(z)=2z$，由高阶导数公式，积分 $=2\pi\mathrm{i}f'(i)=2\pi\mathrm{i}\cdot2\mathrm{i}=-4\pi$。

## 相关页面

- 先修：[解析函数](analytic.md)、[复数与平面点集](complex.md)
- 后续：[解析函数的级数表示](series.md)、[留数及其应用](residue.md)、[保形变换](conformal.md)
- 应用：[拉普拉斯变换](laplace-transform.md)、[数学物理方程与定解问题](pde-modeling.md)

## 教材出处

教材：*数学物理方法*（严镇军，中国科学技术大学出版社），第 3 章“解析函数的积分表示”，PDF p.81–120。