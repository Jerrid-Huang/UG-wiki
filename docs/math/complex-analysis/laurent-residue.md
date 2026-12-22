# Laurent 展开与残数定理

Taylor 级数只在圆盘内收敛，无法描述圆环上全纯而环内有奇点的函数。Laurent 展开用正幂与负幂两部分刻画圆环上的全纯函数；主要部分给出孤立奇点的分类，负一次幂系数引出残数，残数定理把围道积分化为局部计算。本页先建立 Laurent 展开与奇点分类，再证明残数定理，最后用辅助围道计算若干实积分。

!!! tip "前置与后续"
    前置：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[全纯函数的积分表示](cauchy-integral.md)与 [Taylor 展开、辐角原理与最大模](taylor.md)。后续：[全纯开拓与整函数构造](continuation.md)、[共形映射与 Riemann 映射定理](conformal.md)与[调和函数与多复变](harmonic.md)。

## 1. Laurent 展开

Taylor 级数的收敛域只能是圆盘；当函数在圆环上全纯而环内有奇点时，必须加入负幂项，使环内的奇点由主要部分吸收、环外的奇点由全纯部分承担。

!!! abstract "定义 1.1（Laurent 级数）"
    设 $z_0\in\mathbb C$。形如

    $$\sum_{n=-\infty}^{\infty}a_n(z-z_0)^n=\sum_{n=0}^{\infty}a_n(z-z_0)^n+\sum_{n=1}^{\infty}a_{-n}(z-z_0)^{-n}$$

    的级数称为 **Laurent 级数**。右端第一个级数称为**全纯部分**，第二个称为**主要部分**。当两部分都收敛时称该 Laurent 级数收敛，其收敛域为圆环 $r<|z-z_0|<R$：$R$ 是正幂部分的收敛半径，$r$ 由负幂部分作代换 $w=1/(z-z_0)$ 后的收敛半径确定；若 $r\ge R$，两部分不能同时收敛。

!!! abstract "定理 1.1（Laurent 展开定理）"
    设 $f$ 在圆环 $D=\{z:r<|z-z_0|<R\}$ 内全纯，其中 $0\le r<R\le\infty$。则对每个 $z\in D$ 有

    $$f(z)=\sum_{n=-\infty}^{\infty}a_n(z-z_0)^n,$$

    其中对任意 $r<\rho<R$，

    $$a_n=\frac{1}{2\pi\mathrm i}\int_{|\zeta-z_0|=\rho}\frac{f(\zeta)}{(\zeta-z_0)^{n+1}}\,d\zeta,$$

    积分沿逆时针方向。该级数在 $D$ 内绝对收敛且内闭一致收敛，并且展开式唯一。

??? note "证明"
    **要证**：$f$ 在 $D$ 内可展开为上述 Laurent 级数，级数内闭一致收敛，且展开式唯一。

    **已知**：多连通域上的 Cauchy 积分公式；$\frac1{1-w}=\sum_{n=0}^{\infty}w^n$ 在 $|w|<1$ 内成立，且在 $|w|\le q<1$ 上一致收敛。

    **第一步**（外圆周）：取 $r<r_1<r_2<R$ 使 $r_1<|z-z_0|<r_2$。对 $|\zeta-z_0|=r_2$ 有 $|(z-z_0)/(\zeta-z_0)|<1$，故 $\frac1{\zeta-z}=\sum_{n=0}^{\infty}\frac{(z-z_0)^n}{(\zeta-z_0)^{n+1}}$；逐项积分并由 Cauchy 定理把圆周换为 $|\zeta-z_0|=\rho$（$r<\rho<R$），得 $\sum_{n=0}^{\infty}a_n(z-z_0)^n$，其中 $a_n$ 如定理中的系数公式。

    **第二步**（内圆周）：对 $|\zeta-z_0|=r_1$ 有 $|(\zeta-z_0)/(z-z_0)|<1$，故 $\frac1{\zeta-z}=-\sum_{n=1}^{\infty}\frac{(\zeta-z_0)^{n-1}}{(z-z_0)^n}$；逐项积分并换圆周，得 $\sum_{n=-\infty}^{-1}a_n(z-z_0)^n$。

    **第三步**（收敛性与唯一性）：两式中几何级数的公比在 $D$ 的任一紧集上一致小于 $1$，故展开内闭一致收敛。若另有在 $D$ 内内闭一致收敛的展开 $f(z)=\sum_{n=-\infty}^{\infty}a'_n(z-z_0)^n$，乘 $(z-z_0)^{-m-1}$ 后沿 $|z-z_0|=\rho$ 逐项积分，仅有 $n=m$ 项留下，得 $a'_m=a_m$，故唯一。

    **结论**：两式相加即得展开与系数公式，且展开内闭一致收敛、唯一。$\square$

## 2. 孤立奇点

Laurent 展开把孤立奇点附近的性态归结为主要部分；主要部分含多少负幂项，就把奇点分为可去奇点、极点与本性奇点。

!!! abstract "定义 2.1（孤立奇点及其分类）"
    若 $f$ 在去心圆盘 $0<|z-z_0|<R$ 内全纯，则称 $z_0$ 为 $f$ 的**孤立奇点**。按 $z\to z_0$ 时的极限行为分为三类：若 $\lim_{z\to z_0}f(z)$ 存在且有限，称 $z_0$ 为**可去奇点**；若 $\lim_{z\to z_0}f(z)=\infty$，称 $z_0$ 为**极点**；若极限不存在，称 $z_0$ 为**本性奇点**。

!!! abstract "定理 2.1（Riemann 可去奇点定理）"
    设 $z_0$ 是 $f$ 的孤立奇点。则下列三件事等价：$z_0$ 是 $f$ 的可去奇点；$f$ 在 $z_0$ 的某去心邻域内有界；$f$ 在 $z_0$ 附近的 Laurent 展开没有负幂项。

??? note "证明"
    **要证**：上述三个条件等价。

    **已知**：定义 2.1；定理 1.1 的系数公式；积分估值。

    **第一步**（可去 $\Rightarrow$ 有界 $\Rightarrow$ 无负幂项）：可去奇点附近 $f$ 有有限极限，故有界。若去心邻域内 $|f(\zeta)|\le M$，由系数公式

    $$a_{-n}=\frac{1}{2\pi\mathrm i}\int_{|\zeta-z_0|=\rho}f(\zeta)(\zeta-z_0)^{n-1}\,d\zeta$$

    得 $|a_{-n}|\le M\rho^n$。令 $\rho\to0$ 即得 $a_{-n}=0$（$n\ge1$），故主要部分为零。

    **第二步**（无负幂项 $\Rightarrow$ 可去）：若所有 $a_{-n}=0$，则 $f(z)=\sum_{n=0}^{\infty}a_n(z-z_0)^n$；令 $f(z_0)=a_0$，右端在 $|z-z_0|<R$ 内全纯，故 $z_0$ 是可去奇点。

    **结论**：三个条件等价。$\square$

若 $z_0$ 是 $f$ 的极点，则 $1/f$ 在 $z_0$ 有可去奇点，延拓后以 $z_0$ 为零点。此时 $f$ 在 $z_0$ 的 Laurent 主要部分为有限项

$$f(z)=\frac{a_{-m}}{(z-z_0)^m}+\cdots+\frac{a_{-1}}{z-z_0}+\sum_{n=0}^{\infty}a_n(z-z_0)^n,\qquad a_{-m}\ne0,$$

其中正整数 $m$ 是 $1/f$ 在 $z_0$ 的零点阶数，称 $z_0$ 为 $f$ 的 **$m$ 阶极点**。因此可去奇点的主要部分为零，$m$ 阶极点的主要部分恰有 $m$ 项，本性奇点的主要部分有无穷多项。由 Weierstrass–Casorati 定理，本性奇点的邻域内 $f$ 的取值在 $\mathbb C_\infty$ 中稠密；由 Picard 大定理，每个有限复值至多有一个例外。

## 3. 残数定理

Laurent 展开中只有 $(z-z_0)^{-1}$ 的系数对闭曲线积分有贡献：沿圆周逐项积分时仅 $n=-1$ 项留下 $2\pi\mathrm i$。这个系数称为残数，残数定理把边界积分化为内部残数之和。

!!! abstract "定义 3.1（残数）"
    设 $z_0$ 是 $f$ 的孤立奇点，且 $f$ 在 $0<|z-z_0|<R$ 内的 Laurent 展开为 $f(z)=\sum_{n=-\infty}^{\infty}c_n(z-z_0)^n$。称 $c_{-1}$ 为 $f$ 在 $z_0$ 的**残数**，记作 $\operatorname{Res}(f,z_0)$。对 $0<\rho<R$，沿圆周 $|z-z_0|=\rho$ 逆时针积分有

    $$\int_{|z-z_0|=\rho}f(z)\,dz=2\pi\mathrm i\operatorname{Res}(f,z_0).$$

!!! abstract "定义 3.2（无穷远点的残数）"
    若 $f$ 在 $R<|z|<\infty$ 内全纯，定义（沿 $|z|=\rho$ 逆时针方向，$\rho>R$）

    $$\operatorname{Res}(f,\infty)=-\frac{1}{2\pi\mathrm i}\int_{|z|=\rho}f(z)\,dz.$$

    若在该区域内的 Laurent 展开为 $f(z)=\sum_{n=-\infty}^{\infty}b_nz^n$，则 $\operatorname{Res}(f,\infty)=-b_{-1}$。此定义带有负号，不能套用有限点处的残数公式。

!!! abstract "命题 3.1（极点处的残数）"
    设 $z_0$ 是 $f$ 的 $m$ 阶极点，则

    $$\operatorname{Res}(f,z_0)=\frac{1}{(m-1)!}\lim_{z\to z_0}\frac{d^{m-1}}{dz^{m-1}}\bigl[(z-z_0)^mf(z)\bigr].$$

    特别地，$m=1$ 时 $\operatorname{Res}(f,z_0)=\lim_{z\to z_0}(z-z_0)f(z)$。

??? note "证明"
    **要证**：$m$ 阶极点处的残数公式及 $m=1$ 的特例。

    **已知**：$z_0$ 为 $m$ 阶极点时 $f(z)=g(z)/(z-z_0)^m$，其中 $g$ 在 $z_0$ 全纯且 $g(z_0)\ne0$；Taylor 展开。

    **第一步**：把 $g$ 在 $z_0$ 展开，

    $$f(z)=\sum_{n=0}^{\infty}\frac{g^{(n)}(z_0)}{n!}(z-z_0)^{n-m}.$$

    **第二步**：这是 $f$ 在 $z_0$ 的 Laurent 展开，$(z-z_0)^{-1}$ 的系数对应 $n=m-1$，故 $\operatorname{Res}(f,z_0)=g^{(m-1)}(z_0)/(m-1)!$。又 $g(z)=(z-z_0)^mf(z)$，求导取极限即得公式；$m=1$ 时化为 $\lim_{z\to z_0}(z-z_0)f(z)$。

    **结论**：公式及特例成立。$\square$

!!! abstract "命题 3.2（$g/h$ 型一阶极点的残数）"
    设 $f=g/h$，$g,h$ 在 $z_0$ 全纯，$g(z_0)\ne0$，$h(z_0)=0$，$h'(z_0)\ne0$。则 $z_0$ 是 $f$ 的一阶极点，且

    $$\operatorname{Res}(f,z_0)=\frac{g(z_0)}{h'(z_0)}.$$

??? note "证明"
    **要证**：$z_0$ 是 $f$ 的一阶极点，且残数等于 $g(z_0)/h'(z_0)$。

    **已知**：$g,h$ 在 $z_0$ 全纯，$g(z_0)\ne0$，$h(z_0)=0$，$h'(z_0)\ne0$。

    **第一步**：由 $h(z_0)=0$ 与 $h'(z_0)\ne0$，函数 $q(z)=h(z)/(z-z_0)$ 在 $z_0$ 全纯且 $q(z_0)=h'(z_0)\ne0$；于是 $f=(g/q)/(z-z_0)$，其中 $g/q$ 在 $z_0$ 全纯且取值非零，故 $z_0$ 是 $f$ 的一阶极点。

    **第二步**：由命题 3.1 的 $m=1$ 情形，$\operatorname{Res}(f,z_0)=\lim_{z\to z_0}(z-z_0)f(z)=\lim_{z\to z_0}g(z)/q(z)=g(z_0)/h'(z_0)$。

    **结论**：$z_0$ 是一阶极点且残数公式成立。$\square$

!!! abstract "定理 3.1（残数定理）"
    设 $D$ 是有界区域，$\partial D$ 由有限条简单闭曲线组成并取正向。若 $f$ 在 $D$ 内除孤立奇点 $z_1,\dots,z_n$ 外全纯，在 $\overline D$ 上除这些点外连续，则

    $$\int_{\partial D}f(z)\,dz=2\pi\mathrm i\sum_{k=1}^{n}\operatorname{Res}(f,z_k).$$

??? note "证明"
    **要证**：$\int_{\partial D}f(z)\,dz=2\pi\mathrm i\sum_{k=1}^{n}\operatorname{Res}(f,z_k)$。

    **已知**：定义 3.1；多连通区域上的 Cauchy 积分定理；$f$ 在 $\overline D\setminus\{z_1,\dots,z_n\}$ 上连续。

    **第一步**：在每个 $z_k$ 周围取互不相交、完全位于 $D$ 内的小圆周 $\gamma_k$，取逆时针方向。由多连通区域上的 Cauchy 积分定理，$\int_{\partial D}f(z)\,dz=\sum_{k=1}^{n}\int_{\gamma_k}f(z)\,dz$。

    **第二步**：由定义 3.1，$\int_{\gamma_k}f(z)\,dz=2\pi\mathrm i\operatorname{Res}(f,z_k)$；代入即得。

    **结论**：公式成立。$\square$

!!! abstract "定理 3.2（残数总和定理）"
    若 $f$ 在 $\mathbb C$ 上除孤立奇点 $z_1,\dots,z_n$ 外全纯，则 $\infty$ 是 $f$ 的孤立奇点，且

    $$\sum_{k=1}^{n}\operatorname{Res}(f,z_k)+\operatorname{Res}(f,\infty)=0.$$

??? note "证明"
    **要证**：有限奇点的残数与无穷远点的残数之和为零。

    **已知**：定理 3.1；定义 3.2。

    **第一步**：取 $\rho$ 充分大使所有 $z_k$ 都在 $|z|<\rho$ 内。在圆盘 $|z|<\rho$ 上用定理 3.1，得 $\int_{|z|=\rho}f(z)\,dz=2\pi\mathrm i\sum_{k=1}^{n}\operatorname{Res}(f,z_k)$。

    **第二步**：由定义 3.2，$\int_{|z|=\rho}f(z)\,dz=-2\pi\mathrm i\operatorname{Res}(f,\infty)$。代入第一步并除以 $2\pi\mathrm i$，即得。

    **结论**：公式成立。$\square$

## 4. 用残数计算定积分

残数定理把实轴上的积分转成辅助围道内的残数计算。关键是按奇点位置、增长性与多值性选取复函数与辅助曲线，并验证非实轴部分的积分在极限下消失或可直接算出。

!!! abstract "定理 4.1（上半平面半圆围道）"
    设 $f$ 在上半平面 $\{\operatorname{Im}z>0\}$ 内除有限个奇点 $a_1,\dots,a_n$ 外全纯，在闭上半平面内除这些点外连续，且 $\lim_{z\to\infty,\ \operatorname{Im}z\ge0}zf(z)=0$。则

    $$\lim_{R\to\infty}\int_{-R}^{R}f(x)\,dx=2\pi\mathrm i\sum_{k=1}^{n}\operatorname{Res}(f,a_k),$$

    左端为对称主值；当 $\int_{-\infty}^{\infty}|f(x)|\,dx<\infty$ 时即为通常的无穷积分。

??? note "证明"
    **要证**：实的对称积分趋于上半平面各奇点残数和的 $2\pi\mathrm i$ 倍。

    **已知**：定理 3.1；条件 $\lim_{z\to\infty,\operatorname{Im}z\ge0}zf(z)=0$；积分估值。

    **第一步**：取 $R$ 充分大使 $a_k$ 都在上半圆盘 $\{|z|<R,\operatorname{Im}z>0\}$ 中，记 $C_R=\{Re^{\mathrm i\theta}:0\le\theta\le\pi\}$（沿 $\theta$ 增加方向）。由定理 3.1，

    $$\int_{-R}^{R}f(x)\,dx+\int_{C_R}f(z)\,dz=2\pi\mathrm i\sum_{k=1}^{n}\operatorname{Res}(f,a_k).$$

    **第二步**：记 $M(R)=\max_{C_R}|f(z)|$。由条件得 $RM(R)\to0$，故 $\bigl|\int_{C_R}f(z)\,dz\bigr|\le\pi RM(R)\to0$。令 $R\to\infty$ 即得。

    **结论**：公式成立。$\square$

!!! abstract "引理 4.1（Jordan 引理）"
    设 $f$ 在 $\{z:R_0\le|z|<\infty,\ \operatorname{Im}z\ge0\}$ 上连续，且 $\lim_{z\to\infty,\ \operatorname{Im}z\ge0}f(z)=0$。则对任意 $\alpha>0$，

    $$\lim_{R\to\infty}\int_{C_R}e^{\mathrm i\alpha z}f(z)\,dz=0,$$

    其中 $C_R=\{Re^{\mathrm i\theta}:0\le\theta\le\pi\}$，沿 $\theta$ 增加方向。

??? note "证明"
    **要证**：当 $R\to\infty$ 时 $\int_{C_R}e^{\mathrm i\alpha z}f(z)\,dz\to0$。

    **已知**：$f$ 在闭上半平面内 $R_0\le|z|<\infty$ 上连续且趋于 $0$；$\sin\theta\ge2\theta/\pi$（$0\le\theta\le\pi/2$）。

    **第一步**：记 $M(R)=\max_{C_R}|f(z)|$，则 $M(R)\to0$。参数化 $z=Re^{\mathrm i\theta}$，由 $|e^{\mathrm i\alpha z}|=e^{-\alpha R\sin\theta}$ 得

    $$\left|\int_{C_R}e^{\mathrm i\alpha z}f(z)\,dz\right|\le M(R)R\int_0^\pi e^{-\alpha R\sin\theta}\,d\theta.$$

    **第二步**：利用对称性与 $\sin\theta\ge2\theta/\pi$，

    $$\int_0^\pi e^{-\alpha R\sin\theta}\,d\theta=2\int_0^{\pi/2}e^{-\alpha R\sin\theta}\,d\theta\le2\int_0^{\pi/2}e^{-2\alpha R\theta/\pi}\,d\theta\le\frac{\pi}{\alpha R}.$$

    **结论**：积分模不超过 $\pi M(R)/\alpha\to0$。$\square$

!!! abstract "定理 4.2（Fourier 型积分）"
    设 $f$ 在上半平面内除有限个奇点 $a_1,\dots,a_n$ 外全纯，在闭上半平面内除这些点外连续，且 $\lim_{z\to\infty,\ \operatorname{Im}z\ge0}f(z)=0$。则对任意 $\alpha>0$，

    $$\lim_{R\to\infty}\int_{-R}^{R}e^{\mathrm i\alpha x}f(x)\,dx=2\pi\mathrm i\sum_{k=1}^{n}\operatorname{Res}\bigl(e^{\mathrm i\alpha z}f(z),a_k\bigr),$$

    左端为对称主值；绝对收敛时为通常的无穷积分。

??? note "证明"
    **要证**：$\lim_{R\to\infty}\int_{-R}^{R}e^{\mathrm i\alpha x}f(x)\,dx=2\pi\mathrm i\sum_{k=1}^{n}\operatorname{Res}(e^{\mathrm i\alpha z}f(z),a_k)$。

    **已知**：定理 3.1；引理 4.1。

    **第一步**：取 $R$ 充分大使 $a_k$ 都在上半圆盘内，并记 $C_R=\{Re^{\mathrm i\theta}:0\le\theta\le\pi\}$（沿 $\theta$ 增加方向）。由定理 3.1，

    $$\int_{-R}^{R}e^{\mathrm i\alpha x}f(x)\,dx+\int_{C_R}e^{\mathrm i\alpha z}f(z)\,dz=2\pi\mathrm i\sum_{k=1}^{n}\operatorname{Res}\bigl(e^{\mathrm i\alpha z}f(z),a_k\bigr).$$

    **第二步**：由引理 4.1（$f\to0$），大圆弧上的积分趋于 $0$；令 $R\to\infty$ 即得。

    **结论**：公式成立。$\square$

!!! abstract "引理 4.2（小圆弧引理）"
    设 $A\in\mathbb C$，$f$ 在扇形域 $G=\{z=a+\rho e^{\mathrm i\theta}:0<\rho\le\rho_0,\ \theta_0\le\theta\le\theta_0+\alpha\}$ 上连续，且 $\lim_{z\to a}(z-a)f(z)=A$。则

    $$\lim_{\rho\to0}\int_{\gamma_\rho}f(z)\,dz=\mathrm iA\alpha,$$

    其中 $\gamma_\rho=\{a+\rho e^{\mathrm i\theta}:\theta_0\le\theta\le\theta_0+\alpha\}$ 沿 $\theta$ 增加方向。

??? note "证明"
    **要证**：$\lim_{\rho\to0}\int_{\gamma_\rho}f(z)\,dz=\mathrm iA\alpha$。

    **已知**：$f$ 在 $G$ 上连续且 $\lim_{z\to a}(z-a)f(z)=A$。

    **第一步**：令 $g(z)=(z-a)f(z)$（$z\ne a$）并令 $g(a)=A$，则 $g$ 在 $a$ 连续。参数化 $z=a+\rho e^{\mathrm i\theta}$，由 $dz=\mathrm i\rho e^{\mathrm i\theta}\,d\theta$ 得

    $$\int_{\gamma_\rho}f(z)\,dz=\mathrm i\int_{\theta_0}^{\theta_0+\alpha}g(a+\rho e^{\mathrm i\theta})\,d\theta.$$

    **第二步**：由 $g$ 在 $a$ 连续，当 $\rho\to0$ 时右端一致趋于 $\mathrm iA\alpha$。

    **结论**：公式成立。$\square$

**三角有理积分。** 对 $\int_0^{2\pi}\Phi(\sin\theta,\cos\theta)\,d\theta$（$\Phi$ 为二元有理函数），令 $z=e^{\mathrm i\theta}$，则

$$\sin\theta=\frac{z-z^{-1}}{2\mathrm i},\qquad \cos\theta=\frac{z+z^{-1}}{2},\qquad d\theta=\frac{dz}{\mathrm i z},$$

积分化为 $|z|=1$ 上有理函数的围道积分，再用残数定理计算。

**多值函数与割线。** 含 $z^{p-1}$ 或 $\log z$ 的积分要先取单值分支并选择带割线的围道。例如对

$$\int_0^\infty\frac{x^{p-1}}{1+x}\,dx=\frac{\pi}{\sin p\pi}\qquad(0<p<1),$$

取 $\log z=\ln|z|+\mathrm i\arg z$、$0<\arg z<2\pi$（割线为正实轴）及 $z^{p-1}=e^{(p-1)\log z}$，记 $f(z)=z^{p-1}/(1+z)$，沿正实轴作钥匙孔围道。下岸相对上岸多出因子 $e^{2\pi\mathrm i(p-1)}=e^{2\pi\mathrm i p}$，而小、大圆周上的积分分别为 $O(\rho^p)$（$\rho\to0$）与 $O(R^{p-1})$（$R\to\infty$），常数仅依赖 $p$，故均趋于零；围道内只有一阶极点 $z=-1$，由命题 3.2 得 $\operatorname{Res}(f,-1)=e^{\pi\mathrm i(p-1)}$。由残数定理，

$$(1-e^{2\pi\mathrm i p})\int_0^\infty\frac{x^{p-1}}{1+x}\,dx=2\pi\mathrm i\,e^{\pi\mathrm i(p-1)},$$

化简即得开头公式。

## 例题

!!! example "例 5.1"
    将 $f(z)=\dfrac{1}{(z-1)(z-2)}$ 分别在圆环 $1<|z|<2$ 与 $|z|>2$ 内展开为 Laurent 级数。

??? note "解答"
    先分解为部分分式 $f(z)=\dfrac{1}{z-2}-\dfrac{1}{z-1}$。

    当 $1<|z|<2$ 时，$|z/2|<1$ 且 $|1/z|<1$，故

    $$f(z)=-\sum_{n=0}^{\infty}\frac{z^n}{2^{n+1}}-\sum_{n=1}^{\infty}\frac1{z^n}.$$

    当 $|z|>2$ 时，$|2/z|<1$ 且 $|1/z|<1$，故

    $$f(z)=\sum_{n=0}^{\infty}\frac{2^n-1}{z^{n+1}}.$$

!!! example "例 5.2"
    计算 $\int_0^\infty\dfrac{\sin x}{x}\,dx$。

??? note "解答"
    取 $f(z)=e^{\mathrm iz}/z$ 与由 $[-R,-\varepsilon]$、上半小圆弧、$[\varepsilon,R]$ 和上半大圆弧组成的围道，其中大圆弧逆时针、小圆弧顺时针。由 Cauchy 定理总积分为零；由引理 4.1 大圆弧积分趋于 $0$，由引理 4.2 小圆弧积分趋于 $-\mathrm i\pi$。于是

    $$\int_{-\infty}^{\infty}\frac{e^{\mathrm ix}}{x}\,dx=\mathrm i\pi,$$

    取虚部得 $\int_{-\infty}^{\infty}\frac{\sin x}{x}\,dx=\pi$，再由对称性得 $\int_0^\infty\frac{\sin x}{x}\,dx=\frac\pi2$。

## 习题

1. 将 $f(z)=\dfrac{1}{z(z-1)}$ 分别在 $0<|z|<1$ 与 $|z|>1$ 内展开为 Laurent 级数。
2. 计算 $\operatorname{Res}\left(\dfrac{1}{z^2+1},\mathrm i\right)$ 与 $\operatorname{Res}\left(\dfrac{e^z}{(z-1)^2},1\right)$。
3. 计算 $\int_0^{2\pi}\dfrac{d\theta}{a+b\cos\theta}$，其中 $0<b<a$。

??? note "习题答案"
    **1.** 当 $0<|z|<1$ 时 $f(z)=-\frac1z-\sum_{n=0}^{\infty}z^n$；当 $|z|>1$ 时 $f(z)=\frac1{z^2}\frac1{1-1/z}=\sum_{n=0}^{\infty}z^{-n-2}$。

    **2.** 由命题 3.2，$\operatorname{Res}(1/(z^2+1),\mathrm i)=1/(2\mathrm i)$；$z=1$ 是 $e^z/(z-1)^2$ 的二阶极点，由命题 3.1 得残数为 $(e^z)'|_{z=1}=e$。

    **3.** 令 $z=e^{\mathrm i\theta}$，积分化为 $|z|=1$ 上的有理函数积分。单位圆内极点为 $z=(-a+\sqrt{a^2-b^2})/b$，由命题 3.1 算得残数为 $-\mathrm i/\sqrt{a^2-b^2}$，故积分值为 $2\pi/\sqrt{a^2-b^2}$。

## 相关页面

- 先修：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[全纯函数的积分表示](cauchy-integral.md)、[Taylor 展开、辐角原理与最大模](taylor.md)
- 后续：[全纯开拓与整函数构造](continuation.md)、[共形映射与 Riemann 映射定理](conformal.md)、[调和函数与多复变](harmonic.md)
- 对照：[留数及其应用](../math-physics/residue.md)、[解析函数的级数表示](../math-physics/series.md)、[复积分与 Cauchy 定理](../math-physics/integration.md)
- 返回：[复变函数目录](index.md)
