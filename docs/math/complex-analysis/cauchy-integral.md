# 全纯函数的积分表示

复变函数的积分沿曲线对复值函数求和，与实变量 Riemann 积分共享定义与估计手法；全纯性使闭曲线的积分、变上限积分与边界积分具有极强的刚性。本页先建立积分与长大不等式，再证明 Cauchy–Goursat 定理、Cauchy 积分公式及其推论，最后处理非齐次公式、一维 $\bar\partial$ 问题与 Runge 逼近。

!!! tip "前置与后续"
    前置：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[复数与复变函数](complex-numbers.md)中的曲线、模与辐角语言。后续：[Taylor 展开、辐角原理与最大模](taylor.md)、[Laurent 展开与残数定理](laurent-residue.md)。

## 1. 复积分

沿曲线对复变函数求和与实变量 Riemann 积分平行，只是被积函数取值于复平面、权重为复增量；本节给出积分定义与长大不等式。

!!! abstract "定义 1.1（沿可求长曲线的积分）"
    设 $\gamma$ 是长度为 $L$ 的可求长曲线，$f$ 是 $\gamma$ 上的复值函数。沿 $\gamma$ 的正方向取分点 $z_0,\dots,z_n$，在第 $k$ 段弧上任取 $\zeta_k$，作 Riemann 和 $\sum_{k=1}^n f(\zeta_k)(z_k-z_{k-1})$。若当各段弧长的最大值 $\lambda\to0$ 时，不论分点与 $\zeta_k$ 如何选取，这些和总趋于同一极限，则称此极限为 $f$ 沿 $\gamma$ 的**积分**（当 $f$ 连续时该极限存在），记作

    $$\int_\gamma f(z)\,dz=\lim_{\lambda\to0}\sum_{k=1}^n f(\zeta_k)(z_k-z_{k-1}).$$

若 $\gamma$ 光滑，$z=\gamma(t)$（$a\le t\le b$），则 $\int_\gamma f(z)\,dz=\int_a^b f(\gamma(t))\gamma'(t)\,dt$；积分对曲线可加、随反向变号。特别地，沿圆周 $|z-a|=r$（逆时针）与 $n\in\mathbb Z$，

$$\int_{|z-a|=r}\frac{dz}{(z-a)^n}=\begin{cases}2\pi\mathrm i,&n=1,\\0,&n\ne1.\end{cases}$$

!!! abstract "性质 1.1（长大不等式）"
    设 $f$ 在可求长曲线 $\gamma$ 上连续，$\gamma$ 的长度为 $L$，$M=\sup_{z\in\gamma}|f(z)|$。则

    $$\left|\int_\gamma f(z)\,dz\right|\le ML.$$

??? note "证明"
    **要证**：$\left|\int_\gamma f(z)\,dz\right|\le ML$。

    **已知**：定义 1.1；$|f(z)|\le M$ 于 $\gamma$。

    **第一步**：对任一 Riemann 和，由三角不等式与 $|f(\zeta_k)|\le M$，有

    $$\left|\sum_{k=1}^n f(\zeta_k)(z_k-z_{k-1})\right|\le M\sum_{k=1}^n|z_k-z_{k-1}|.$$

    **第二步**：每段弦长不超过对应弧长，故右端不超过 $ML$；令 $\lambda\to0$，由极限保序得结论。

    **结论**：长大不等式成立。$\square$

## 2. Cauchy 积分定理与原函数

以下记 $H(D)$ 为域 $D$ 上的全纯函数类，$C(\overline D)$ 为在 $\overline D$ 上连续的函数类，$B(a,r)=\{z:|z-a|<r\}$ 为圆盘。若全纯函数沿闭曲线的积分总为零，则积分只依赖起点与终点，可以定义变上限积分并求导；单连通性正是这一性质的几何条件。

!!! abstract "定理 2.1（Cauchy–Goursat 定理）"
    设 $D\subset\mathbb C$ 是单连通域，$f\in H(D)$。则对 $D$ 中任一条可求长闭曲线 $\gamma$，有 $\int_\gamma f(z)\,dz=0$。

??? note "证明"
    **要证**：单连通域 $D$ 上全纯函数的任一可求长闭曲线积分为零。

    **已知**：$D$ 单连通，$f\in H(D)$；长大不等式；Cantor 闭集套定理。

    **第一步**（三角形）：设 $\gamma$ 是 $D$ 中三角形边界（其内部含于 $D$），$M=\left|\int_\gamma f\,dz\right|$。四等分三角形，四个小三角形边界的积分之和等于原积分，故有一小三角形边界 $\gamma_1$ 满足 $\left|\int_{\gamma_1}f\,dz\right|\ge M/4$；重复得嵌套三角形 $\gamma_n$，满足 $\left|\int_{\gamma_n}f\,dz\right|\ge M/4^n$，长度 $L_n=L/2^n$，直径趋于 $0$，由 Cantor 闭集套定理有公共点 $z_0\in D$。写 $f(z)=f(z_0)+f'(z_0)(z-z_0)+r(z)$，当 $n$ 充分大时 $|r(z)|\le\varepsilon|z-z_0|$；因 $1,z$ 有原函数，$\int_{\gamma_n}dz=\int_{\gamma_n}z\,dz=0$，由长大不等式得 $\left|\int_{\gamma_n}f\,dz\right|\le\varepsilon L_n^2$。结合 $M/4^n\le\left|\int_{\gamma_n}f\,dz\right|$ 得 $M\le\varepsilon L^2$，故 $M=0$。

    **第二步**（一般情形）：多边形边界可分解为三角形；一般闭曲线可用落在 $D$ 内小圆盘中的弦逐段代替，积分差由 $f$ 的一致连续性任意小。

    **结论**：定理得证。$\square$

!!! abstract "定理 2.2（多连通域上的 Cauchy 定理）"
    设 $\gamma_0,\gamma_1,\dots,\gamma_n$ 是可求长简单闭曲线，$\gamma_1,\dots,\gamma_n$ 都在 $\gamma_0$ 内部，且其中每一条都在其余各条的外部；它们围成 $n+1$ 连通域 $D$，取正向边界 $\partial D$（区域在左侧）。若 $f\in H(D)\cap C(\overline D)$，则下式成立（$\gamma_k$ 取逆时针方向）：

    $$\int_{\partial D}f(z)\,dz=0,\qquad\text{即}\qquad \int_{\gamma_0}f\,dz=\sum_{k=1}^n\int_{\gamma_k}f\,dz.$$

??? note "证明"
    **要证**：$\int_{\partial D}f\,dz=0$。

    **已知**：$f\in H(D)\cap C(\overline D)$，$D$ 的边界由 $\gamma_0,\dots,\gamma_n$ 组成；定理 2.1。

    **第一步**：用 $D$ 内辅助线把各内边界与 $\gamma_0$ 连接，把 $D$ 分成若干单连通域；$f$ 在每个分出的闭域上连续、内部全纯。

    **第二步**：对各分块把边界略微向内移动，用定理 2.1 得积分为零，再令移动距离趋于零。相加时辅助线来回抵消，剩下沿 $\partial D$ 的积分，故为零。

    **结论**：$\int_{\partial D}f\,dz=0$，移项即得第二式。$\square$

!!! abstract "推论 2.1（同伦不变性）"
    设 $D$ 是域，$f\in H(D)$。若两条可求长曲线 $\gamma_0,\gamma_1$ 有相同起点和终点，且在 $D$ 中同伦（保持端点固定，并可通过逐段光滑的曲线族实现），则 $\int_{\gamma_0}f\,dz=\int_{\gamma_1}f\,dz$。特别地，若闭曲线在 $D$ 中可收缩为一点，则其积分为零。

??? note "证明"
    **要证**：同伦保持积分；可收缩闭曲线的积分为零。

    **已知**：定理 2.1；$f\in H(D)$；同伦 $H:[0,1]^2\to D$ 保持端点。

    **第一步**：由 $H$ 的一致连续性与 $D$ 的开性，把正方形细分为小矩形，使每个小矩形的像落在 $D$ 内一个小圆盘中；由定理 2.1，每个小矩形边界的像积分为零。相加后内部边抵消，剩下 $\gamma_0$ 与 $-\gamma_1$ 的积分差。

    **第二步**：故 $\int_{\gamma_0}f\,dz=\int_{\gamma_1}f\,dz$；闭曲线可收缩时取常值 $\gamma_1$，即得积分为零。

    **结论**：同伦不变性成立。$\square$

!!! abstract "定理 2.3（原函数存在定理）"
    设 $D$ 是单连通域，$f\in H(D)$，取定 $z_0\in D$。则 $F(z)=\int_{z_0}^{z}f(\zeta)\,d\zeta$ 与连接 $z_0,z$ 的路径无关，$F\in H(D)$，且 $F'(z)=f(z)$ 在 $D$ 上成立。

??? note "证明"
    **要证**：$F$ 单值、全纯且 $F'=f$。

    **已知**：$D$ 单连通，$f\in H(D)$；定理 2.1。

    **第一步**：两条从 $z_0$ 到 $z$ 的路径反向拼接成闭曲线，由定理 2.1 积分相等，故 $F$ 单值。

    **第二步**：对 $a\in D$ 与靠近 $a$ 的 $z$，取从 $z_0$ 到 $a$ 的路径再接线段 $[a,z]$，则 $F(z)-F(a)=\int_{[a,z]}f(\zeta)\,d\zeta$。由 $f$ 在 $a$ 处连续，$\left|\frac{F(z)-F(a)}{z-a}-f(a)\right|\le\frac{1}{|z-a|}\int_{[a,z]}|f(\zeta)-f(a)|\,|d\zeta|<\varepsilon$，故 $F'(a)=f(a)$；$a$ 任意，$F\in H(D)$ 且 $F'=f$。

    **结论**：$F$ 是 $f$ 的一个原函数。$\square$

## 3. Cauchy 积分公式

Cauchy–Goursat 定理还没有给出函数值的显式表达；下面的公式把区域内一点的函数值用边界积分表示出来，是全纯函数理论的核心表示公式。

!!! abstract "定理 3.1（Cauchy 积分公式）"
    设 $D$ 是由可求长简单闭曲线 $\gamma$ 围成的域（$\gamma$ 取正向），$f\in H(D)\cap C(\overline D)$。则对任意 $z\in D$，

    $$f(z)=\frac{1}{2\pi\mathrm i}\int_\gamma\frac{f(\zeta)}{\zeta-z}\,d\zeta.$$

??? note "证明"
    **要证**：上式对 $z\in D$ 成立。

    **已知**：$f\in H(D)\cap C(\overline D)$；定理 2.2；基本积分 $\int_{|\zeta-z|=r}\frac{d\zeta}{\zeta-z}=2\pi\mathrm i$。

    **第一步**：取 $0<r<\min_{\zeta\in\gamma}|z-\zeta|$。对 $g(\zeta)=f(\zeta)/(\zeta-z)$ 在 $\gamma$ 与圆周 $|\zeta-z|=r$ 围成的二连通域上用定理 2.2，得 $\int_\gamma g\,d\zeta=\int_{|\zeta-z|=r}g\,d\zeta$（逆时针）。

    **第二步**：由基本积分，左端与 $f(z)$ 之差等于 $\frac{1}{2\pi\mathrm i}\int_{|\zeta-z|=r}\frac{f(\zeta)-f(z)}{\zeta-z}\,d\zeta$；当 $r$ 充分小时分子模小于 $\varepsilon$，由长大不等式知其模小于 $\varepsilon$。

    **结论**：令 $\varepsilon\to0$ 即得公式。$\square$

!!! abstract "定理 3.2（Cauchy 导数公式）"
    设 $D$ 是域，$f\in H(D)$。则 $f$ 在 $D$ 内有任意阶导数；若进一步 $D$ 由可求长简单闭曲线 $\gamma$ 围成且 $f\in C(\overline D)$，则对 $z\in D$ 和 $n=1,2,\dots$ 有

    $$f^{(n)}(z)=\frac{n!}{2\pi\mathrm i}\int_\gamma\frac{f(\zeta)}{(\zeta-z)^{n+1}}\,d\zeta.$$

??? note "证明"
    **要证**：$f$ 任意阶可导，且公式成立。

    **已知**：定理 3.1；取 $r>0$ 使 $\overline{B(z,r)}\subset D$。

    **第一步**：对 $w\in B(z,r)$，由定理 3.1 应用于圆周 $|\zeta-z|=r$，得 $f(w)=\frac{1}{2\pi\mathrm i}\int_{|\zeta-z|=r}\frac{f(\zeta)}{\zeta-w}\,d\zeta$。

    **第二步**：设对 $n$ 已有 $f^{(n)}(w)=\frac{n!}{2\pi\mathrm i}\int_{|\zeta-z|=r}\frac{f(\zeta)}{(\zeta-w)^{n+1}}\,d\zeta$（$w\in B(z,r/2)$）。当 $|h|$ 小时，圆周上 $|\zeta-w|\ge r/2$，被积函数的差商一致收敛到 $(n+1)f(\zeta)/(\zeta-w)^{n+2}$，故得 $f^{(n+1)}$ 的公式。最后由定理 2.2 把圆周积分换为 $\gamma$。

    **结论**：$f$ 有任意阶导数，公式成立。$\square$

## 4. 重要推论

对边界积分作估计即可控制各阶导数，进而得到一系列定性结论。

!!! abstract "定理 4.1（Cauchy 不等式）"
    设 $f$ 在 $B(a,R)$ 内全纯，$M_r=\max_{|z-a|=r}|f(z)|$（$0<r<R$）。则 $|f^{(n)}(a)|\le n!M_r/r^n$（$n=1,2,\dots$）；若 $|f(z)|\le M$ 对一切 $z\in B(a,R)$ 成立，则 $|f^{(n)}(a)|\le n!M/R^n$。

??? note "证明"
    **要证**：上述两个估计。

    **已知**：$f\in H(B(a,R))$；定理 3.2。

    **第一步**：在圆周 $|z-a|=r$ 上用定理 3.2 得 $f^{(n)}(a)=\frac{n!}{2\pi\mathrm i}\int_{|z-a|=r}\frac{f(z)}{(z-a)^{n+1}}\,dz$。

    **第二步**：由长大不等式，$|f^{(n)}(a)|\le\frac{n!}{2\pi}\frac{M_r}{r^{n+1}}2\pi r=\frac{n!M_r}{r^n}$；若 $|f|\le M$，令 $r\to R$ 得第二式。

    **结论**：两个估计成立。$\square$

!!! abstract "定理 4.2（Liouville 定理）"
    设 $f\in H(\mathbb C)$（即 $f$ 为整函数）且有界，即存在 $M>0$ 使 $|f(z)|\le M$（$z\in\mathbb C$）。则 $f$ 为常数。

??? note "证明"
    **要证**：有界整函数为常数。

    **已知**：定理 4.1。

    **第一步**：任取 $a$，对任意 $R>0$ 用定理 4.1 的 $n=1$ 情形得 $|f'(a)|\le M/R$。

    **第二步**：令 $R\to\infty$ 得 $f'(a)=0$；由 $a$ 任意及 $\mathbb C$ 连通，$f$ 为常数。

    **结论**：成立。$\square$

!!! abstract "定理 4.3（代数学基本定理）"
    任一非常数复系数多项式 $P(z)=a_0z^n+a_1z^{n-1}+\cdots+a_n$（$a_0\ne0$，$n\ge1$）在 $\mathbb C$ 中至少有一个零点。

??? note "证明"
    **要证**：$P$ 有零点。

    **已知**：$P$ 非常数；定理 4.2。

    **第一步**：若 $P$ 无零点，则 $1/P$ 是整函数；由 $|P(z)|\to\infty$ 知 $|1/P(z)|\le1$ 于 $|z|>R$，又 $1/P$ 在闭圆盘 $|z|\le R$ 上有界，故 $1/P$ 有界。

    **第二步**：由定理 4.2，$1/P$ 为常数，于是 $P$ 为常数，矛盾。

    **结论**：$P$ 必有零点。$\square$

!!! abstract "定理 4.4（Morera 定理）"
    设 $f$ 是域 $D$ 上的连续函数。若对 $D$ 中任一可求长闭曲线 $\gamma$ 都有 $\int_\gamma f(z)\,dz=0$，则 $f\in H(D)$。

??? note "证明"
    **要证**：$f\in H(D)$。

    **已知**：$f$ 连续，闭曲线积分为零；定理 3.2。

    **第一步**：固定 $z_0\in D$，令 $F(z)=\int_{z_0}^{z}f(\zeta)\,d\zeta$。两条路径拼成闭曲线，故积分与路径无关；同定理 2.3 第二步的估计，由 $f$ 的连续性得 $F'(z)=f(z)$，故 $F\in H(D)$。

    **第二步**：由定理 3.2，$F'$ 全纯；而 $F'=f$，故 $f\in H(D)$。

    **结论**：Morera 定理成立。$\square$

## 5. 非齐次 Cauchy 公式与 ∂̄ 问题

Cauchy 积分公式只适用于全纯函数；若只假设 $f$ 有一阶连续偏导数，需要在积分表示中加入一项来度量 $\partial f/\partial\bar z$，即非齐次 Cauchy 积分公式（Pompeiu 公式），它也是求解一维 $\bar\partial$ 方程的公式。对 $f\in C^1(D)$（一阶连续偏导的函数）记 $\frac{\partial f}{\partial\bar z}=\frac12(\partial_x+\mathrm i\partial_y)f$，并记 $\bar\partial f=\frac{\partial f}{\partial\bar z}$；由 Cauchy–Riemann 方程，$f$ 全纯当且仅当 $\partial f/\partial\bar z=0$。

!!! abstract "事实 5.1（复 Green 公式）"
    设 $D$ 由有限条可求长简单闭曲线围成，边界取正向，$f=u+\mathrm i v\in C^1(\overline D)$。这里直接引用实 Green 公式（把 $f\,dz$ 按实部与虚部展开即得，$dA$ 为面积元），则

    $$\int_{\partial D}f(z)\,dz=2\mathrm i\int_D\frac{\partial f}{\partial\bar z}(z)\,dA(z).$$

!!! abstract "定理 5.1（非齐次 Cauchy 积分公式）"
    设 $D$ 由可求长简单闭曲线 $\gamma$ 围成，$f\in C^1(\overline D)$。则对任意 $z\in D$，

    $$f(z)=\frac{1}{2\pi\mathrm i}\int_\gamma\frac{f(\zeta)}{\zeta-z}\,d\zeta-\frac{1}{\pi}\int_D\frac{1}{\zeta-z}\frac{\partial f}{\partial\bar\zeta}(\zeta)\,dA(\zeta).$$

    若 $f$ 全纯，则第二项消失，公式退化为定理 3.1 的 Cauchy 积分公式，故名非齐次 Cauchy 积分公式（也称 Pompeiu 公式）。

??? note "证明"
    **要证**：上述表示式成立。

    **已知**：$f\in C^1(\overline D)$，$z\in D$；事实 5.1。

    **第一步**：取 $\varepsilon>0$ 使 $\overline{B(z,\varepsilon)}\subset D$，令 $D_\varepsilon=D\setminus\overline{B(z,\varepsilon)}$。对 $g(\zeta)=f(\zeta)/(\zeta-z)$ 在 $D_\varepsilon$ 上用事实 5.1（边界为 $\gamma$ 与顺时针的圆周 $|\zeta-z|=\varepsilon$），得

    $$\int_\gamma\frac{f(\zeta)}{\zeta-z}\,d\zeta-\int_{|\zeta-z|=\varepsilon}\frac{f(\zeta)}{\zeta-z}\,d\zeta=2\mathrm i\int_{D_\varepsilon}\frac{1}{\zeta-z}\frac{\partial f}{\partial\bar\zeta}(\zeta)\,dA(\zeta).$$

    **第二步**：令 $\varepsilon\to0$。小圆周积分趋于 $2\pi\mathrm i f(z)$（由 $f$ 在 $z$ 处连续与基本积分），且 $\int_{B(z,\varepsilon)}\frac{dA(\zeta)}{|\zeta-z|}=2\pi\varepsilon\to0$，故右端积分趋于 $\int_D\frac{1}{\zeta-z}\frac{\partial f}{\partial\bar\zeta}(\zeta)\,dA(\zeta)$。

    **结论**：整理即得公式。$\square$

!!! abstract "定理 5.2（一维 $\bar\partial$ 问题的解）"
    设 $D$ 是域，$f\in C^1(D)$ 且在 $D$ 中有紧支集。令

    $$u(z)=\frac{1}{\pi}\int_D\frac{f(\zeta)}{z-\zeta}\,dA(\zeta).$$

    则 $u\in C^1(\mathbb C)$ 且在 $D$ 上 $\partial u/\partial\bar z=f$。对一般的 $f\in C^1(D)$，可在相对紧子域中用截断化为上述情形；两解之差属于 $H(D)$。

??? note "证明"
    **要证**：$u\in C^1(\mathbb C)$ 且 $\partial u/\partial\bar z=f$。

    **已知**：$f\in C^1(D)$ 且紧支于 $D$；定理 5.1；标准奇异积分估计（$f$ 连续且紧支集，核 $1/|\zeta-z|$ 局部可积，$\int_{|\zeta-z|<\varepsilon}|\zeta-z|^{-1}dA=2\pi\varepsilon\to0$；这里直接引用，其可解性在[全纯开拓与整函数构造](continuation.md)中作为事实 1.1 引用）。

    **第一步**：记 $Cf(z)=-\frac1\pi\int_{\mathbb C}\frac{f(\zeta)}{\zeta-z}\,dA(\zeta)$，则 $u=Cf$。对截断核 $C_\varepsilon f(z)=-\frac1\pi\int_{|\zeta-z|>\varepsilon}\frac{f(\zeta)}{\zeta-z}\,dA(\zeta)$ 换元 $\zeta=z+w$ 后在积分号下求 $\partial/\partial\bar z$，得 $\frac{\partial}{\partial\bar z}C_\varepsilon f(z)=-\frac1\pi\int_{|\zeta-z|>\varepsilon}\frac{1}{\zeta-z}\frac{\partial f}{\partial\bar\zeta}(\zeta)\,dA(\zeta)$，令 $\varepsilon\to0$ 得右端的全积分。

    **第二步**：对紧支集的 $f$，在大圆盘上用定理 5.1，边界项为零，得 $f(z)=-\frac1\pi\int_{\mathbb C}\frac{1}{\zeta-z}\frac{\partial f}{\partial\bar\zeta}(\zeta)\,dA(\zeta)$，故 $\partial u/\partial\bar z=f$；由奇异积分估计，$u\in C^1(\mathbb C)$。

    **结论**：$u$ 满足要求；两解之差属于 $H(D)$。$\square$

## 6. Runge 逼近定理

用网格把紧集附近的区域切成方块后，Cauchy 积分公式把 $f$ 写成远离 $K$ 的线段上的积分；用 Riemann 和代替得有理逼近，补集连通时再把极点推到无穷远得多项式逼近。

!!! abstract "定理 6.1（Runge 逼近定理）"
    设 $K\subset\mathbb C$ 为紧集，$\Omega$ 为包含 $K$ 的开集，$f\in H(\Omega)$。则对任意 $\varepsilon>0$，存在奇点全在 $\mathbb C\setminus K$ 中的有理函数 $R$，使下式成立；若 $\mathbb C\setminus K$ 连通，则 $R$ 可取为多项式：

    $$\sup_{z\in K}|f(z)-R(z)|<\varepsilon.$$

??? note "证明"
    **要证**：上述有理逼近与多项式逼近。

    **已知**：定理 3.1。

    **第一步**（网格分解）：取 $d>0$ 使每个与 $K$ 相交的边长 $d$ 的闭方块含于 $\Omega$，并作边长 $d$ 的方格剖分；设 $Q_1,\dots,Q_M$ 是所有与 $K$ 相交的闭方块，$U=\bigcup_m Q_m$，则 $K\subset U^\circ\subset U\subset\Omega$。对 $U$ 用 Cauchy 积分公式并抵消内部边，得 $f(z)=\sum_{n=1}^N\frac{1}{2\pi\mathrm i}\int_{\gamma_n}\frac{f(\zeta)}{\zeta-z}\,d\zeta$（$z\in K$），其中 $\gamma_n$ 是未被抵消的边，与 $K$ 有正距离。

    **第二步**（有理逼近）：把积分用 Riemann 和逼近，取 $R(z)=\sum_{n=1}^N\frac{1}{2\pi\mathrm i}\sum_j\frac{f(\zeta_{n,j})\Delta\zeta_{n,j}}{\zeta_{n,j}-z}$。因 $\gamma_n$ 与 $K$ 有正距离且 $f(\zeta)/(\zeta-z)$ 在 $\gamma_n\times K$ 上一致连续，分割足够细时 $\sup_K|f-R|<\varepsilon$；$R$ 的极点全在 $\gamma_n\subset\mathbb C\setminus K$。

    **第三步**（化为多项式）：若 $\mathbb C\setminus K$ 连通，对单个极点 $a\notin K$ 取 $\mathbb C\setminus K$ 中通向无穷远的点列 $a=a_0,\dots,a_M$，使 $|a_M|>2\max_{z\in K}|z|$ 且相邻点足够接近。由 $\frac{1}{z-a_{j-1}}=\frac{1}{z-a_j}\bigl(1+\frac{a_{j-1}-a_j}{z-a_j}\bigr)^{-1}$ 在 $K$ 上几何展开，可逐次用仅以 $a_j$ 为极点的有理函数逼近，把极点推到 $a_M$；再按 $z/a_M$ 展开 $1/(z-a_M)$，即得多项式逼近。对每个极点同样处理。

    **结论**：Runge 逼近定理成立。$\square$

## 例题

!!! example "例 7.1"
    计算 $\int_{|z|=2}\frac{\mathrm e^z}{z^2}\,dz$。

??? note "解答"
    在 $|z|<2$ 内被积函数只有奇点 $z=0$；取 $f(z)=\mathrm e^z$，由定理 3.2，

    $$\int_{|z|=2}\frac{\mathrm e^z}{z^2}\,dz=\frac{2\pi\mathrm i}{1!}f'(0)=2\pi\mathrm i.$$

!!! example "例 7.2"
    设整函数 $f$ 满足 $|f(z)|\le C(1+|z|)^\alpha$，其中 $C>0$，$0\le\alpha<1$。证明 $f$ 为常数。

??? note "解答"
    任取 $a\in\mathbb C$。由定理 4.1 的 $n=1$ 情形，

    $$|f'(a)|\le\frac1R\max_{|z-a|=R}|f(z)|\le\frac{C(1+|a|+R)^\alpha}{R}.$$

    由于 $\alpha<1$，右边当 $R\to\infty$ 时趋于 $0$，故 $f'(a)=0$。由 $a$ 任意，$f$ 为常数。

## 习题

1. 计算 $\int_{|z|=2}\frac{dz}{(z-1)(z+3)}$。
2. 证明：若整函数 $f$ 满足 $\lim_{z\to\infty}\frac{f(z)}{z}=0$，则 $f$ 为常数。
3. 证明 $1/z$ 在 $\mathbb C\setminus\{0\}$ 上不存在原函数。

??? note "习题答案"
    **1.** 取 $g(z)=1/(z+3)$，它在 $|z|\le2$ 上全纯，由定理 3.1，

    $$\int_{|z|=2}\frac{dz}{(z-1)(z+3)}=2\pi\mathrm i\,g(1)=2\pi\mathrm i\cdot\frac14=\frac{\pi\mathrm i}{2}.$$

    **2.** 任取 $a\in\mathbb C$。对任意 $\varepsilon>0$，当 $|z|$ 足够大时 $|f(z)|\le\varepsilon|z|$。取充分大的 $R$，在 $|z-a|=R$ 上 $|z|\le R+|a|\le2R$，故 $|f(z)|\le2\varepsilon R$；由定理 4.1，$|f'(a)|\le2\varepsilon$，故 $f'(a)=0$，$f$ 为常数。

    **3.** 若存在 $F\in H(\mathbb C\setminus\{0\})$ 使 $F'=1/z$，则对单位圆周由链式法则与闭路端点抵消有 $\int_{|z|=1}\frac{dz}{z}=\int_{|z|=1}F'(z)\,dz=0$；但左端等于 $2\pi\mathrm i$，矛盾。

## 相关页面

- 先修：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[复数与复变函数](complex-numbers.md)
- 后续：[Taylor 展开、辐角原理与最大模](taylor.md)、[Laurent 展开与残数定理](laurent-residue.md)、[调和函数与多复变](harmonic.md)、[共形映射与 Riemann 映射定理](conformal.md)
- 对照：[复积分与 Cauchy 定理](../math-physics/integration.md)、[解析函数](../math-physics/analytic.md)、[留数及其应用](../math-physics/residue.md)
- 返回：[复变函数目录](index.md)
