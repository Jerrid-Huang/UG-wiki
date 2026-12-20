# 全纯函数的积分表示

复变函数的积分是沿复平面中的曲线对复值函数求和。它与实变量 Riemann 积分共享定义与估计手法，但全纯性使沿闭曲线的积分、变上限积分与边界积分表现出极强的刚性。本页建立 Cauchy 积分定理与 Cauchy 积分公式，推导原函数存在性、Morera 定理、Cauchy 不等式、Liouville 定理与代数学基本定理，最后把 Cauchy 积分公式推广到 $C^1$ 函数并解一维 $\bar\partial$ 问题。

!!! tip "前置与后续"
    前置：先读[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)，并熟悉[复数与复平面](complex-numbers.md)中的曲线、模与辐角；若想先看直观版本，可参考[复积分与 Cauchy 定理](../math-physics/integration.md)。后续：本页导出的积分表示将用于[解析函数的级数表示](taylor.md)、[Laurent 级数与留数](laurent-residue.md)与[调和函数](harmonic.md)。

## 1. 复积分

沿曲线对复变函数求和，定义与实变量 Riemann 积分完全平行；区别只在于被积函数取值于复平面，并用曲线上的复增量作权重。先把定义、计算形式与估计工具准备好。

!!! abstract "定义 1.1（沿可求长曲线的积分）"
    设 $\gamma$ 是复平面中的一条可求长曲线，$f$ 是定义在 $\gamma$ 上的复值函数。沿 $\gamma$ 的正方向依次取分点 $z_0,\dots,z_n$（$z_0,z_n$ 为起终点），在第 $k$ 段弧上任取 $\zeta_k$，作 Riemann 和 $\sum_{k=1}^n f(\zeta_k)(z_k-z_{k-1})$。若当各段弧长的最大值 $\lambda\to0$ 时，不论分点与 $\zeta_k$ 如何选取，这些和总趋于同一极限，则称此极限为 $f$ 沿 $\gamma$ 的**积分**，记作

    $$\int_\gamma f(z)\,dz=\lim_{\lambda\to0}\sum_{k=1}^n f(\zeta_k)(z_k-z_{k-1}).$$

    当 $f$ 在可求长曲线 $\gamma$ 上连续时，该极限一定存在。

若 $f=u+iv$，$z=x+iy$，把 Riemann 和按实部与虚部拆开，得到

$$\int_\gamma f(z)\,dz=\int_\gamma u\,dx-v\,dy+i\int_\gamma v\,dx+u\,dy.$$

若 $\gamma$ 光滑，参数方程为 $z=\gamma(t)$（$a\le t\le b$），则 $\int_\gamma f(z)\,dz=\int_a^b f(\gamma(t))\gamma'(t)\,dt$。由定义可算出 $\int_\gamma dz=\beta-\alpha$ 与 $\int_\gamma z\,dz=(\beta^2-\alpha^2)/2$（$\alpha,\beta$ 是起终点）；积分对函数线性，逆向曲线变号，首尾相接的曲线积分相加。特别地，沿以 $a$ 为圆心、$r$ 为半径的正向圆周有

$$\int_{|z-a|=r}\frac{dz}{(z-a)^n}=\begin{cases}2\pi i,& n=1,\\0,& n\ne1,\end{cases}\qquad n\in\mathbb Z.$$

!!! abstract "性质 1.2（长大不等式）"
    设 $f$ 在可求长曲线 $\gamma$ 上连续，$\gamma$ 的长度为 $L$，$M=\sup_{z\in\gamma}|f(z)|$。则

    $$\left|\int_\gamma f(z)\,dz\right|\le ML.$$

??? note "证明"
    **要证**：$|\int_\gamma f(z)\,dz|\le ML$。

    **已知**：定义 1.1 中积分是 Riemann 和的极限，且 $|f(z)|\le M$ 在 $\gamma$ 上成立。

    **第一步**：任取一个 Riemann 和，用三角不等式与 $|f(\zeta_k)|\le M$ 得

    $$\left|\sum_{k=1}^n f(\zeta_k)(z_k-z_{k-1})\right|\le M\sum_{k=1}^n|z_k-z_{k-1}|.$$

    **第二步**：每段弦长不超过同段弧长，故上式右端不超过 $M L$；令 $\lambda\to0$，由极限保序得 $|\int_\gamma f\,dz|\le ML$。

    **结论**：长大不等式成立。$\square$

## 2. Cauchy 积分定理与原函数

若全纯函数沿闭曲线的积分总为零，则其积分只依赖起点和终点，从而可以像实变量微积分那样定义变上限积分并求导。下面的定理说明单连通性正是这一性质的几何条件；核心证明用不断细分三角形的办法绕开了对 $f'$ 连续性的假设。

!!! abstract "定理 2.1（Cauchy–Goursat 定理）"
    设 $D\subset\mathbb C$ 是单连通区域，$f\in H(D)$。则对 $D$ 中任一条可求长闭曲线 $\gamma$，有 $\int_\gamma f(z)\,dz=0$。

??? note "证明"
    **要证**：单连通区域 $D$ 上全纯函数的任一可求长闭曲线积分为零。

    **已知**：$D$ 单连通，$f$ 在 $D$ 上全纯；闭曲线上 $\int_\gamma dz=\int_\gamma z\,dz=0$。

    **第一步**（三角形与不断细分）：设 $\gamma$ 是 $D$ 中三角形的边界，$M=|\int_\gamma f\,dz|$。连接三边中点，把三角形分成四个全等小三角形；沿四个小三角形边界的积分之和恰为沿大三角形边界的积分，故至少有一个小三角形的边界 $\gamma_1$ 满足 $|\int_{\gamma_1}f\,dz|\ge M/4$。重复此过程，得到边界为 $\gamma_n$、直径趋于 $0$ 的三角形序列，且 $|\int_{\gamma_n}f\,dz|\ge M/4^n$。由 Cantor 定理，这些闭三角形有唯一公共点 $z_0$；因 $D$ 单连通，三角形及其内部都含于 $D$，故 $z_0\in D$。由 $f$ 在 $z_0$ 处全纯，对任意 $\varepsilon>0$，充分大的 $n$ 使 $\gamma_n$ 落在以 $z_0$ 为中心、半径 $\delta$ 的圆盘内时，$|f(z)-f(z_0)-f'(z_0)(z-z_0)|<\varepsilon|z-z_0|$。因闭曲线上 $\int dz=\int z\,dz=0$，用长大不等式得 $|\int_{\gamma_n}f\,dz|\le \varepsilon L^2/4^n$（$L$ 为 $\gamma$ 的长度），与 $|\int_{\gamma_n}f\,dz|\ge M/4^n$ 比较得 $M\le\varepsilon L^2$；由 $\varepsilon$ 任意，$M=0$。

    **第二步**（多边形与一般闭曲线）：多边形的边界可分解为若干三角形的边；再把任意可求长闭曲线在小弧段上换成弦，利用 $f$ 的一致连续性可使积分差任意小。故对一般闭曲线，积分也为零。

    **结论**：定理得证。$\square$

在多连通区域中，闭路积分不必为零；但沿所有边界圈的积分之和仍为零。

!!! abstract "定理 2.2（多连通区域上的 Cauchy 定理）"
    设 $\gamma_0,\dots,\gamma_n$ 是可求长简单闭曲线，$\gamma_1,\dots,\gamma_n$ 都在 $\gamma_0$ 内部，且其中每一条都在其余 $n-1$ 条的外部，$D$ 是由它们围成的 $n+1$ 连通区域，边界 $\partial D$ 取正向（区域在左侧）。若 $f\in H(D)\cap C(\overline D)$，则

    $$\int_{\partial D}f(z)\,dz=0,\qquad\text{即}\qquad \int_{\gamma_0}f\,dz=\sum_{k=1}^n\int_{\gamma_k}f\,dz,$$

    右端沿各 $\gamma_k$ 的逆时针方向计算。

??? note "证明"
    **要证**：上述多连通区域的边界积分满足 $\int_{\partial D}f\,dz=0$。

    **已知**：$f\in H(D)\cap C(\overline D)$，$D$ 的边界由 $\gamma_0,\dots,\gamma_n$ 组成。

    **第一步**：用若干条位于 $D$ 内的辅助线把各内边界与 $\gamma_0$ 连接起来，把 $D$ 分成若干单连通区域；$f$ 在每个分出的闭域上连续且在其内部全纯。

    **第二步**：对每个分出的单连通区域，先把边界略微向内移动，在其上用定理 2.1 得积分为零；再由 $f$ 的一致连续性令移动距离趋于零，得到沿每个分块边界的积分为零。相加时辅助线被来回各走一次而抵消，剩下的正是沿 $\partial D$ 的积分，故为零。

    **结论**：边界积分为零，移项即得第二式。$\square$

!!! abstract "推论 2.3（同伦不变性）"
    设 $D$ 是区域，$f\in H(D)$。若两条可求长曲线 $\gamma_0,\gamma_1$ 有相同起点和终点，且在 $D$ 中同伦（保持端点固定，并可通过逐段光滑的曲线族实现），则 $\int_{\gamma_0}f\,dz=\int_{\gamma_1}f\,dz$。特别地，若闭曲线在 $D$ 中可收缩为一点，则其积分为零。

!!! abstract "定理 2.4（原函数存在定理）"
    设 $D$ 是单连通区域，$f\in H(D)$，取定 $z_0\in D$。则 $F(z)=\int_{z_0}^{z}f(\zeta)\,d\zeta$ 与连接 $z_0,z$ 的路径无关，$F\in H(D)$，且 $F'(z)=f(z)$ 在 $D$ 上成立。

??? note "证明"
    **要证**：变上限积分 $F(z)=\int_{z_0}^{z}f(\zeta)\,d\zeta$ 单值、全纯且 $F'=f$。

    **已知**：$D$ 单连通，$f\in H(D)$；由定理 2.1，$f$ 沿 $D$ 中任一可求长闭曲线的积分为零。

    **第一步**（路径无关）：若 $\Gamma_1,\Gamma_2$ 是 $D$ 中从 $z_0$ 到 $z$ 的两条可求长曲线，则 $\Gamma_1$ 与 $\Gamma_2$ 的反向拼接为闭曲线，由定理 2.1 得 $\int_{\Gamma_1}f\,dz-\int_{\Gamma_2}f\,dz=0$，故 $F$ 单值。

    **第二步**（求导）：对 $a\in D$ 及靠近 $a$ 的 $z$，取一条从 $z_0$ 到 $a$ 的路径，再接线段 $[a,z]$，则 $F(z)-F(a)=\int_{[a,z]}f(\zeta)\,d\zeta$。由 $f$ 在 $a$ 处连续，当 $|z-a|$ 充分小时 $|f(\zeta)-f(a)|<\varepsilon$（$\zeta\in[a,z]$），于是 $|(F(z)-F(a))/(z-a)-f(a)|\le\frac{1}{|z-a|}\int_{[a,z]}|f(\zeta)-f(a)|\,|d\zeta|<\varepsilon$。令 $z\to a$ 得 $F'(a)=f(a)$。由于 $a$ 任意，$F'(z)=f(z)$ 且 $F$ 全纯。

    **结论**：$F$ 是 $f$ 在 $D$ 中的一个原函数。$\square$

由此在单连通区域上 $\int_{z_0}^{z}f(\zeta)\,d\zeta=\Phi(z)-\Phi(z_0)$（$\Phi'=f$）。而 $1/z$ 在 $\mathbb C\setminus\{0\}$ 上没有原函数：$\int_{|z|=1}dz/z=2\pi i\ne0$；若 $F'=1/z$，沿闭曲线的积分应为 $F(1)-F(1)=0$，矛盾。

## 3. Cauchy 积分公式

Cauchy 定理给出闭路积分为零与路径无关，但还没有给出函数值的显式表达。下面的公式把区域内部的函数值用边界上 $f$ 的积分表示出来，是全纯函数理论中最核心的表示公式。

!!! abstract "定理 3.1（Cauchy 积分公式）"
    设 $D$ 是由可求长简单闭曲线 $\gamma$ 围成的区域，$f\in H(D)\cap C(\overline D)$。则对任意 $z\in D$，

    $$f(z)=\frac{1}{2\pi i}\int_\gamma\frac{f(\zeta)}{\zeta-z}\,d\zeta,$$

    其中 $\gamma$ 取正向。

??? note "证明"
    **要证**：对 $z\in D$，上述积分等于 $2\pi i f(z)$。

    **已知**：$f\in H(D)\cap C(\overline D)$；对足够小的 $r>0$，圆周 $\gamma_r=\{\zeta:|\zeta-z|=r\}$ 位于 $D$ 内，且 $\gamma$ 与 $\gamma_r$ 围成二连通区域。

    **第一步**（缩小到小圆周）：取 $r$ 小于 $z$ 到 $\gamma$ 的距离。由定理 2.2，$f(\zeta)/(\zeta-z)$ 在由 $\gamma$ 与 $\gamma_r$ 围成的区域上全纯且在闭区域上连续，故

    $$\int_\gamma\frac{f(\zeta)}{\zeta-z}\,d\zeta=\int_{|\zeta-z|=r}\frac{f(\zeta)}{\zeta-z}\,d\zeta.$$

    **第二步**（分离 $f(z)$）：由基本积分 $\int_{|\zeta-z|=r}\frac{d\zeta}{\zeta-z}=2\pi i$，

    $$\frac{1}{2\pi i}\int_{|\zeta-z|=r}\frac{f(\zeta)}{\zeta-z}\,d\zeta-f(z)=\frac{1}{2\pi i}\int_{|\zeta-z|=r}\frac{f(\zeta)-f(z)}{\zeta-z}\,d\zeta.$$

    由 $f$ 在 $z$ 处连续，对 $\varepsilon>0$，当 $r$ 充分小时分子绝对值小于 $\varepsilon$，用长大不等式得右边绝对值小于 $\varepsilon$。

    **结论**：令 $\varepsilon\to0$ 即得 $f(z)=\frac{1}{2\pi i}\int_\gamma\frac{f(\zeta)}{\zeta-z}\,d\zeta$。$\square$

公式表明：全纯函数在区域内部的值被它在边界上的值完全确定。把右端看作 $z$ 的函数并逐次在积分号下求导，就得到全纯函数的任意阶导数。

!!! abstract "定理 3.2（Cauchy 导数公式）"
    设 $D$ 由可求长简单闭曲线 $\gamma$ 围成，$f\in H(D)\cap C(\overline D)$。则 $f$ 在 $D$ 内有任意阶导数，且对 $z\in D$，

    $$f^{(n)}(z)=\frac{n!}{2\pi i}\int_\gamma\frac{f(\zeta)}{(\zeta-z)^{n+1}}\,d\zeta,\qquad n=1,2,\dots.$$

    特别地，区域上的全纯函数在每一点都有任意阶导数。

??? note "证明"
    **要证**：公式成立且 $f$ 任意阶可导。

    **已知**：定理 3.1 的 Cauchy 积分公式；$f$ 在 $\gamma$ 上连续。

    **第一步**：由定理 3.1，$f(z)=\frac{1}{2\pi i}\int_\gamma\frac{f(\zeta)}{\zeta-z}\,d\zeta$。在 $D$ 的任一紧子集上，$|\zeta-z|$ 一致地有正下界，故可在积分号下对 $z$ 求导。对 $1/(\zeta-z)$ 按 $z$ 作几何级数展开并逐项积分，即得导数公式；重复求导得到所有 $n$。

    **第二步**：对于一般区域 $D$ 内任一点，取以该点为中心、闭包含于 $D$ 的小圆盘，在小圆盘边界上重复第一步，即得该点处的各阶导数。

    **结论**：$f$ 有任意阶导数，公式成立。$\square$

## 4. 重要推论

Cauchy 积分公式把函数值与边界积分联系起来，对边界积分作估计就能控制各阶导数；这些定量控制在代数与函数论中产生一系列定性结论。

!!! abstract "定理 4.1（Cauchy 不等式）"
    设 $f$ 在圆盘 $B(a,R)$ 内全纯，$M_r=\max_{|z-a|=r}|f(z)|$（$0<r<R$）。则 $|f^{(n)}(a)|\le n!M_r/r^n$（$n=1,2,\dots$）；若 $|f(z)|\le M$ 对一切 $z\in B(a,R)$ 成立，则 $|f^{(n)}(a)|\le n!M/R^n$。

??? note "证明"
    **要证**：$|f^{(n)}(a)|\le n!M_r/r^n$。

    **已知**：$f$ 在 $B(a,R)$ 内全纯，$0<r<R$，$M_r=\max_{|z-a|=r}|f(z)|$；定理 3.2。

    **第一步**：在闭圆盘 $|z-a|\le r$ 上应用定理 3.2，取以 $a$ 为中心、$r$ 为半径的圆周，得 $f^{(n)}(a)=\frac{n!}{2\pi i}\int_{|z-a|=r}\frac{f(z)}{(z-a)^{n+1}}\,dz$。

    **第二步**：在圆周上 $|z-a|=r$、$|f(z)|\le M_r$，由长大不等式得 $|f^{(n)}(a)|\le\frac{n!}{2\pi}\cdot\frac{M_r}{r^{n+1}}\cdot2\pi r=\frac{n!M_r}{r^n}$。

    **结论**：不等式成立。$\square$

!!! abstract "定理 4.2（Liouville 定理）"
    有界整函数必为常数。

??? note "证明"
    **要证**：若 $f\in H(\mathbb C)$ 且 $|f(z)|\le M$，则 $f$ 为常数。

    **已知**：对任意 $a\in\mathbb C$ 与 $R>0$，定理 4.1 给出 $|f'(a)|\le M/R$。

    **第一步**：任取 $a\in\mathbb C$，在 $B(a,R)$ 上用定理 4.1 的 $n=1$ 情形得 $|f'(a)|\le M/R$。

    **第二步**：该估计对一切 $R>0$ 成立，令 $R\to\infty$ 得 $f'(a)=0$。

    **结论**：$f'$ 在 $\mathbb C$ 上恒为零，故 $f$ 为常数。$\square$

!!! abstract "定理 4.3（代数学基本定理）"
    任一非常数复系数多项式 $P(z)=a_0z^n+a_1z^{n-1}+\cdots+a_n$（$a_0\ne0$，$n\ge1$）在 $\mathbb C$ 中至少有一个零点。

??? note "证明"
    **要证**：$P$ 在 $\mathbb C$ 中有零点。

    **已知**：$P$ 非常数，$|P(z)|\to\infty$ 当 $|z|\to\infty$；定理 4.2。

    **第一步**：若 $P$ 无零点，则 $1/P$ 是整函数。由 $|P(z)|\to\infty$，存在 $R>0$ 使 $|z|>R$ 时 $|1/P(z)|\le1$；而 $1/P$ 在闭圆盘 $|z|\le R$ 上连续因而有界，故 $1/P$ 是有界整函数。

    **第二步**：由 Liouville 定理，$1/P$ 为常数，于是 $P$ 为常数，矛盾。

    **结论**：$P$ 必有零点。$\square$

!!! abstract "定理 4.4（Morera 定理）"
    设 $f$ 是区域 $D$ 上的连续函数。若对 $D$ 中任一可求长闭曲线 $\gamma$ 都有 $\int_\gamma f(z)\,dz=0$，则 $f\in H(D)$。

??? note "证明"
    **要证**：$f$ 在 $D$ 上全纯。

    **已知**：$f$ 在 $D$ 上连续，且沿任一可求长闭曲线积分为零。

    **第一步**：与定理 2.4 证明中的求导计算相同，变上限积分 $F(z)=\int_{z_0}^{z}f(\zeta)\,d\zeta$ 与路径无关且满足 $F'(z)=f(z)$，故 $F\in H(D)$。

    **第二步**：由定理 3.2，全纯函数 $F$ 的导数 $F'$ 仍在 $D$ 上全纯，而 $F'=f$，故 $f\in H(D)$。

    **结论**：Morera 定理成立。$\square$

## 5. 非齐次 Cauchy 公式与 ∂̄ 问题

全纯函数满足 Cauchy–Riemann 方程，Cauchy 积分公式只适用于这类函数。若只假设 $f$ 有一阶连续偏导数，它一般不全纯，需要在积分表示中加入一项来度量 $\partial f/\partial\bar z$；这就是非齐次 Cauchy 积分公式（Pompeiu 公式）。它同时给出求解一维 $\bar\partial$ 方程的积分公式，是构造全纯函数的工具。

对 $f\in C^1(D)$ 记 $\frac{\partial f}{\partial\bar z}=\frac12(\partial_x+i\partial_y)f$；由 Cauchy–Riemann 方程，$f$ 全纯当且仅当 $\partial f/\partial\bar z=0$。

!!! abstract "定理 5.1（复 Green 公式）"
    设 $D$ 是由有限条可求长简单闭曲线围成的区域，边界取正向，$f=u+iv\in C^1(\overline D)$（即 $u,v$ 有一阶连续偏导数）。则

    $$\int_{\partial D}f(z)\,dz=2i\int_D\frac{\partial f}{\partial\bar z}(z)\,dA(z),$$

    其中 $dA$ 是面积元素。

!!! abstract "定理 5.2（非齐次 Cauchy 积分公式）"
    设 $D$ 由可求长简单闭曲线 $\gamma$ 围成，$f\in C^1(\overline D)$。则对任意 $z\in D$，

    $$f(z)=\frac{1}{2\pi i}\int_\gamma\frac{f(\zeta)}{\zeta-z}\,d\zeta-\frac{1}{\pi}\int_D\frac{\partial f/\partial\bar\zeta(\zeta)}{\zeta-z}\,dA(\zeta).$$

    若 $f$ 全纯，则第二项消失，公式退化为定理 3.1 的 Cauchy 积分公式，故名非齐次 Cauchy 积分公式（也称 Pompeiu 公式）。

??? note "证明"
    **要证**：上述表示式成立。

    **已知**：$f\in C^1(\overline D)$，$z\in D$；定理 5.1；小圆盘 $B(z,\varepsilon)$ 的闭包含于 $D$。

    **第一步**：对 $g(\zeta)=f(\zeta)/(\zeta-z)$ 在 $D_\varepsilon=D\setminus\overline{B(z,\varepsilon)}$ 上应用定理 5.1（边界为 $\gamma$ 与外圆周的反向），得

    $$\int_\gamma\frac{f(\zeta)}{\zeta-z}\,d\zeta-\int_{|\zeta-z|=\varepsilon}\frac{f(\zeta)}{\zeta-z}\,d\zeta=2i\int_{D_\varepsilon}\frac{\partial f/\partial\bar\zeta(\zeta)}{\zeta-z}\,dA(\zeta).$$

    **第二步**：由 $f$ 在 $z$ 处连续与 $\int_{|\zeta-z|=\varepsilon}\frac{d\zeta}{\zeta-z}=2\pi i$，小圆周积分趋于 $2\pi i f(z)$；又 $\partial f/\partial\bar\zeta$ 有界且 $\int_{B(z,\varepsilon)}\frac{dA(\zeta)}{|\zeta-z|}=2\pi\varepsilon\to0$，故右端积分趋于 $\int_D\frac{\partial f/\partial\bar\zeta}{\zeta-z}\,dA$。

    **结论**：令 $\varepsilon\to0$ 代入第一步并整理，即得所示公式。$\square$

!!! abstract "定理 5.3（一维 ∂̄ 问题的解）"
    设 $D$ 是区域，$f\in C^1(D)$ 且 $f$ 在 $D$ 中有紧支集（或可延拓为 $\mathbb C$ 上紧支集的 $C^1$ 函数）。令

    $$u(z)=\frac{1}{\pi}\int_D\frac{f(\zeta)}{z-\zeta}\,dA(\zeta).$$

    则 $u\in C^1(\mathbb C)$ 且在 $D$ 上 $\partial u/\partial\bar z=f$。对一般的 $f\in C^1(D)$，可在任一相对紧子域中用截断化为上述情形；方程的两个解之差属于 $H(D)$。

??? note "证明"
    **要证**：$u\in C^1(\mathbb C)$ 且 $\partial u/\partial\bar z=f$。

    **已知**：$f$ 紧支于 $D$，延拓到 $\mathbb C$ 后仍记作 $f$；定理 5.2。

    **第一步**（奇异积分）：记 $Ch(z)=-\frac1\pi\int_{\mathbb C}\frac{h(\zeta)}{\zeta-z}\,dA(\zeta)$，则 $u=Cf$。挖去 $|\zeta-z|\le\varepsilon$ 后在积分号下求 $\partial/\partial\bar z$，换元 $\zeta=z+w$ 得

    $$\frac{\partial}{\partial\bar z}C_\varepsilon h(z)=-\frac1\pi\int_{|\zeta-z|>\varepsilon}\frac{\partial h/\partial\bar\zeta(\zeta)}{\zeta-z}\,dA(\zeta)\to-\frac1\pi\int_{\mathbb C}\frac{\partial h/\partial\bar\zeta(\zeta)}{\zeta-z}\,dA(\zeta).$$

    **第二步**（用 Pompeiu 公式）：对紧支集 $h$，在包含其支集的大圆盘上应用定理 5.2，边界项为零，得 $h(z)=-\frac1\pi\int_{\mathbb C}\frac{\partial h/\partial\bar\zeta(\zeta)}{\zeta-z}\,dA(\zeta)$。故 $\partial C h/\partial\bar z=h$；对 $\partial/\partial z$ 同样处理，可知 $u\in C^1$。取 $h=f$ 便得 $\partial u/\partial\bar z=f$。

    **结论**：$u$ 满足要求；两解之差满足 $\partial h/\partial\bar z=0$，属于 $H(D)$。$\square$

$\bar\partial$ 方程的解由 Cauchy 核给出，而解之间的自由度恰好是全纯函数。因此可以先解 $\bar\partial$ 方程，再用全纯修正项去满足奇性、零点或插值条件；这是构造全纯与亚纯函数的基本方法。

## 6. Runge 逼近定理

闭曲线积分只依赖边界，而用网格把紧集附近的区域切成方块后，Cauchy 积分公式可以把 $f$ 写成有限条远离 $K$ 的线段上的积分。把积分用 Riemann 和代替，就得到有理逼近；当补集连通时，再把这些有理函数的奇点推到无穷远，就得到多项式逼近。

!!! abstract "定理 6.1（Runge 逼近定理）"
    设 $K\subset\mathbb C$ 为紧集，$\Omega$ 为包含 $K$ 的开集，$f\in H(\Omega)$。则对任意 $\varepsilon>0$，存在奇点全在 $\mathbb C\setminus K$ 中的有理函数 $R$，使

    $$\sup_{z\in K}|f(z)-R(z)|<\varepsilon.$$

    若 $\mathbb C\setminus K$ 连通，则 $R$ 可取为多项式。

??? note "证明"
    **要证**：$f$ 在 $K$ 上可被奇点在 $K^c$ 中的有理函数一致逼近；当 $K^c$ 连通时可用多项式逼近。
    **已知**：Cauchy 积分公式；$K$ 紧、$\Omega$ 开；$f\in H(\Omega)$。
    **第一步（网格分解）**：取 $d>0$ 充分小，使任何与 $K$ 相交的边长为 $d$ 的闭方块都含于 $\Omega$（例如 $2d<\operatorname{dist}(K,\Omega^c)$，若 $\Omega=\mathbb C$ 则任取 $d>0$）。设 $Q_1,\dots,Q_M$ 是所有与 $K$ 相交的闭方块。对 $z\in K$，由 Cauchy 积分公式，$f(z)$ 等于 $z$ 所在方块边界上的积分；把所有 $Q_m$ 边界上的积分相加，内部公共边因方向相反抵消，剩下的有限条线段 $\gamma_1,\dots,\gamma_N$ 都含于 $\Omega\setminus K$，且

    $$f(z)=\sum_{n=1}^N\frac{1}{2\pi i}\int_{\gamma_n}\frac{f(\zeta)}{\zeta-z}\,d\zeta\qquad(z\in K).$$

    **第二步（有理逼近）**：每条 $\gamma_n$ 与紧集 $K$ 有正距离，且 $f(\zeta)/(\zeta-z)$ 在 $\gamma_n\times K$ 上一致连续。把上述积分用 Riemann 和逼近，

    $$R(z)=\sum_{n=1}^N\frac{1}{2\pi i}\sum_j\frac{f(\zeta_{n,j})\Delta\zeta_{n,j}}{\zeta_{n,j}-z}.$$

    只要分割足够细，就有 $\sup_K|f-R|<\varepsilon$；$R$ 的极点全在 $\zeta_{n,j}\in\gamma_n\subset K^c$。
    **第三步（$K^c$ 连通时化为多项式）**：先看单个极点 $a\notin K$。由于 $K^c$ 是连通开集，从 $a$ 在 $K^c$ 中可走到无穷远。沿这条路径取一串点 $a=a_0,a_1,\dots,a_M$ 使 $|a_M|$ 大于 $K$ 中点的模的两倍且相邻点足够接近；由

    $$\frac{1}{z-a_{j-1}}=\frac{1}{z-a_j}\cdot\frac{1}{1+\dfrac{a_{j-1}-a_j}{z-a_j}}$$

    在 $K$ 上几何展开并取部分和，可用仅以 $a_j$ 为极点的有理函数一致逼近 $1/(z-a_{j-1})$。逐次把极点推到 $a_M$ 后，再把 $1/(z-a_M)$ 在 $K$ 上按 $z/a_M$ 展开并取部分和，即得多项式逼近。任意有理函数的各极点同样处理，故 $f$ 可被多项式一致逼近。
    **结论**：Runge 逼近定理成立。$\square$

## 例题

!!! example "例 7.1"
    计算 $\int_{|z|=2}\frac{e^z}{z^2}\,dz$。

??? note "解答"
    被积函数在 $|z|<2$ 内只有一个奇点 $z=0$。取 $f(z)=e^z$，它在 $|z|\le2$ 上全纯。由定理 3.2，

    $$\int_{|z|=2}\frac{e^z}{z^2}\,dz=\frac{2\pi i}{1!}f'(0)=2\pi i e^0=2\pi i.$$

!!! example "例 7.2"
    设整函数 $f$ 满足 $|f(z)|\le C(1+|z|)^\alpha$，其中 $C>0$，$0\le\alpha<1$。证明 $f$ 为常数。

??? note "解答"
    任取 $a\in\mathbb C$。对任意 $R>0$，在圆盘 $|z-a|<R$ 上用定理 4.1 的 $n=1$ 情形，

    $$|f'(a)|\le\frac{1}{R}\max_{|z-a|=R}|f(z)|\le\frac{C(1+|a|+R)^\alpha}{R}.$$

    由于 $\alpha<1$，右边当 $R\to\infty$ 时趋于 $0$，故 $f'(a)=0$。由 $a$ 任意，$f$ 为常数。

!!! example "例 7.3"
    在单位圆盘 $D=\{|z|<1\}$ 上取 $f(z)=|z|^2$，用定理 5.2 验证 $z=0$ 处的公式。

??? note "解答"
    由 $\partial f/\partial\bar z=z$，定理 5.2 给出

    $$f(0)=\frac{1}{2\pi i}\int_{|z|=1}\frac{|z|^2}{z}\,dz-\frac{1}{\pi}\int_{|z|<1}\frac{z}{z}\,dA.$$

    第一项中 $|z|=1$ 上 $|z|^2=1$，故为 $\frac{1}{2\pi i}\int_{|z|=1}\frac{dz}{z}=1$；第二项为 $-\frac1\pi\cdot\pi=-1$。两项之和为 $0=|0|^2$，与左边一致。

## 习题

1. 计算 $\int_{|z|=2}\frac{dz}{(z-1)(z+3)}$。
2. 证明：若整函数 $f$ 满足 $\lim_{z\to\infty}\frac{f(z)}{z}=0$，则 $f$ 为常数。
3. 证明 $1/z$ 在 $\mathbb C\setminus\{0\}$ 上不存在原函数。

??? note "习题答案"
    **1.** 奇点 $z=1$ 在圆内，$z=-3$ 在圆外。取 $g(z)=1/(z+3)$，它在 $|z|\le2$ 上全纯，由 Cauchy 积分公式

    $$\int_{|z|=2}\frac{dz}{(z-1)(z+3)}=2\pi i\,g(1)=2\pi i\cdot\frac14=\frac{\pi i}{2}.$$

    **2.** 任取 $a\in\mathbb C$。由假设，对任意 $\varepsilon>0$，当 $|z|$ 足够大时 $|f(z)|\le\varepsilon|z|$。取充分大的 $R$，则在 $|z-a|=R$ 上有 $|z|\le R+|a|\le2R$，故 $|f(z)|\le2\varepsilon R$。由定理 4.1，$|f'(a)|\le2\varepsilon$；由 $\varepsilon$ 任意得 $f'(a)=0$，因而 $f$ 为常数。

    **3.** 若存在 $F\in H(\mathbb C\setminus\{0\})$ 使 $F'=1/z$，则对单位圆周由链式法则与闭路端点的抵消有 $\int_{|z|=1}\frac{dz}{z}=\int_{|z|=1}F'(z)\,dz=0$；但左端等于 $2\pi i$，矛盾。

## 相关页面

- 先修：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[复数与复平面](complex-numbers.md)
- 后续：[解析函数的级数表示](taylor.md)、[Laurent 级数与留数](laurent-residue.md)、[调和函数](harmonic.md)、[保形变换](conformal.md)
- 旧版对照：[复积分与 Cauchy 定理](../math-physics/integration.md)、[解析函数](../math-physics/analytic.md)、[留数](../math-physics/residue.md)
- 返回：[复变函数目录](index.md)
