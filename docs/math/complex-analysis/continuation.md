# 全纯开拓与整函数构造

给定域上的离散点列，能否按预先指定的极点主部、零点重数或 Taylor 展开的有限项构造出全纯或亚纯函数？反过来，一个已知的全纯函数能否越过原定义域的边界继续延拓？本页围绕这两类问题展开：Mittag–Leffler 定理、Weierstrass 因子分解定理与插值定理处理构造，Schwarz 对称原理、幂级数沿曲线的开拓和单值性定理处理延拓。

!!! tip "前置与后续"
    前置：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[全纯函数的积分表示](cauchy-integral.md)、[Taylor 展开、辐角原理与最大模](taylor.md) 与 [Laurent 展开与残数定理](laurent-residue.md)。后续：[共形映射与 Riemann 映射定理](conformal.md)、[调和函数与多复变](harmonic.md)；数学物理方法页[复数与平面点集](../math-physics/complex.md)、[解析函数](../math-physics/analytic.md)可作对照阅读。

!!! info "页面分工"
    本页在一般域上证明 Mittag–Leffler 定理、Weierstrass 因子分解定理与插值定理，并系统处理全纯开拓、Schwarz 对称原理、幂级数沿曲线的开拓与单值性定理；[Weierstrass 因子分解与 Mittag–Leffler 定理](weierstrass-factorization.md)则在 $\mathbb C$ 上给出乘积公式、部分分式与插值的显式构造。两页的构造定理分工为一般域情形与复平面情形，可按需对照阅读。

## 1. 一般域上的 Mittag–Leffler 定理

有限个极点时，把各主部相加即可；极点无限时，直接相加一般不收敛。$\mathbb C$ 上可以逐项减去多项式来换取收敛，一般域中没有全局多项式可用，于是改用局部光滑截断，再用一维 $\bar\partial$ 方程消去截断产生的非全纯性。

!!! abstract "定义 1.1（亚纯函数）"
    设 $D$ 为域。若 $f$ 在 $D$ 上除极点外处处全纯，则称 $f$ 为 $D$ 上的**亚纯函数**。

!!! abstract "事实 1.1（一维 $\bar\partial$ 方程的可解性）"
    设 $D\subset\mathbb C$ 为域，$h\in C^\infty(D)$。则存在 $v\in C^\infty(D)$，使 $\partial v/\partial\bar z=h$ 在 $D$ 上成立。

!!! abstract "定理 1.1（Mittag–Leffler 定理）"
    设 $D\subset\mathbb C$ 为域，$\{a_n\}$ 是 $D$ 中互不相同、在 $D$ 内无极限点的点列，$\varphi_n(z)=\sum_{j=1}^{k_n}c_{n,j}(z-a_n)^{-j}$ 为给定主部。则存在 $D$ 上的亚纯函数 $f$，使 $f$ 恰以 $\{a_n\}$ 为极点集，并在每个 $a_n$ 处的 Laurent 展开主部恰为 $\varphi_n$。

??? note "证明"
    **要证**：存在 $D$ 上的亚纯函数 $f$，其极点集恰为 $\{a_n\}$，且在 $a_n$ 处的主部恰为 $\varphi_n$。

    **已知**：点列 $\{a_n\}$ 在 $D$ 内无极限点；事实 1.1。

    **第一步**：取两两不交的圆盘 $B(a_n,3\varepsilon_n)\subset D$，取 $\chi_n\in C_c^\infty(D)$ 使 $\chi_n=1$ 于 $B(a_n,\varepsilon_n)$、$\operatorname{supp}\chi_n\subset B(a_n,2\varepsilon_n)$。令 $u=\sum_n\chi_n\varphi_n$，则 $u\in C^\infty(D\setminus\{a_n\})$ 且 $u=\varphi_n$ 于 $B(a_n,\varepsilon_n)$。

    **第二步**：在 $D\setminus\{a_n\}$ 上令 $h=\partial u/\partial\bar z$，在 $a_n$ 处令 $h=0$。因为 $\varphi_n$ 在 $a_n$ 附近全纯，$h$ 在 $B(a_n,\varepsilon_n)$ 上为零，故 $h\in C^\infty(D)$；由事实 1.1 取 $v\in C^\infty(D)$ 解 $\partial v/\partial\bar z=h$，并令 $f=u-v$。

    **结论**：在 $D\setminus\{a_n\}$ 上 $\partial f/\partial\bar z=h-h=0$，故 $f$ 全纯；在 $a_n$ 附近 $f=\varphi_n-v$，其主部恰为 $\varphi_n$。$\square$

## 2. Weierstrass 因子分解定理与插值定理

零点问题不能靠局部相减解决，但对数导数把零点化为极点、把乘法化为加法。先在单连通域上构造对数导数的极点主部，再积分取指数即得零点；插值则先造出零点比所需高一阶的函数，再用一次 $\bar\partial$ 修正商。

!!! abstract "定理 2.1（Weierstrass 因子分解定理）"
    设 $D\subset\mathbb C$ 为单连通域，$\{a_n\}$ 是 $D$ 中互不相同、无极限点的点列，$k_n\in\mathbb N$。则存在 $f\in\mathcal H(D)$，使 $f$ 恰以 $\{a_n\}$ 为零点集，且每个 $a_n$ 是 $f$ 的 $k_n$ 阶零点。

??? note "证明"
    **要证**：存在 $D$ 上的全纯函数，其零点集恰为 $\{a_n\}$，零点阶数恰为 $k_n$。

    **已知**：$D$ 单连通；定理 1.1 给出以 $a_n$ 为极点、主部为 $k_n/(z-a_n)$ 的亚纯函数 $g$。

    **第一步**：固定 $a_0\in D\setminus\{a_n\}$，在 $D\setminus\{a_n\}$ 上令 $F(z)=\int_{a_0}^z g(\zeta)\,d\zeta$。不同路径的积分差等于 $2\pi i$ 乘以所围极点残数之和；因残数 $k_n$ 为整数，故积分差属于 $2\pi i\mathbb Z$。

    **第二步**：于是 $f=e^F$ 是 $D\setminus\{a_n\}$ 上的单值全纯函数。在 $a_n$ 附近 $g(z)=k_n/(z-a_n)+g_n(z)$ 且 $g_n$ 全纯，故 $F(z)=k_n\log(z-a_n)+H_n(z)$，从而 $f(z)=(z-a_n)^{k_n}e^{H_n(z)}$。

    **结论**：$f$ 的零点恰为 $a_n$ 且阶数为 $k_n$，并且 $f$ 可全纯延拓到各 $a_n$，成为 $D$ 上的全纯函数。$\square$

!!! abstract "定理 2.2（插值定理）"
    设 $D$ 与 $\{a_n\}$ 同上，$P_n(z)=\sum_{j=0}^{k_n}b_{n,j}(z-a_n)^j$ 为给定多项式。则存在 $f\in\mathcal H(D)$，使 $f$ 在每个 $a_n$ 处的 Taylor 展开前 $k_n+1$ 项部分和恰为 $P_n$。

??? note "证明"
    **要证**：存在 $f\in\mathcal H(D)$，使其在 $a_n$ 处的 Taylor 展开前 $k_n+1$ 项部分和恰为 $P_n$。

    **已知**：定理 2.1 给出 $g\in\mathcal H(D)$，恰以 $a_n$ 为 $k_n+1$ 阶零点；事实 1.1。

    **第一步**：取两两不交的圆盘 $B(a_n,3\varepsilon_n)\subset D$ 及截断函数 $\chi_n$（在 $B(a_n,\varepsilon_n)$ 上为 $1$，支集含于 $B(a_n,2\varepsilon_n)$）。在 $B(a_n,3\varepsilon_n)\setminus\{a_n\}$ 上令 $u=\chi_nP_n/g$，其余点令 $u=0$，则 $u\in C^\infty(D\setminus\{a_n\})$。

    **第二步**：因 $P_n/g$ 在 $a_n$ 附近全纯，$h=\partial u/\partial\bar z$（在 $a_n$ 处补 $0$）属于 $C^\infty(D)$；取 $v\in C^\infty(D)$ 解 $\partial v/\partial\bar z=h$，令 $f=g(u-v)$。在 $D\setminus\{a_n\}$ 上 $\partial f/\partial\bar z=g(h-h)=0$；在 $a_n$ 附近 $f=P_n-gv$，而 $gv$ 有至少 $k_n+1$ 阶零点。

    **结论**：$f\in\mathcal H(D)$，且 $f$ 在 $a_n$ 处 Taylor 展开的前 $k_n+1$ 项部分和恰为 $P_n$。$\square$

## 3. 特殊域上的典范乘积与 Blaschke 乘积

存在性定理没有给出显式公式。在 $\mathbb C$ 与圆盘上，利用收敛因子可以把零点排成无穷乘积，收敛性由零点趋向边界的速度保证。

!!! abstract "定理 3.1（整函数的 Weierstrass 乘积）"
    设 $\{a_n\}$ 是 $\mathbb C\setminus\{0\}$ 中互异的无限点列，$k_n\in\mathbb N$。若存在整数 $m\ge0$ 使 $\sum_nk_n/|a_n|^{m+1}<\infty$，沿用[Weierstrass 因子分解与 Mittag–Leffler 定理](weierstrass-factorization.md)的记号，令 $E_n(w)=(1-w)\exp(w+w^2/2+\cdots+w^{n-1}/(n-1))$（$n=1$ 时 $E_1(w)=1-w$）。则 $P_m(z)=\prod_nE_{m+1}(z/a_n)^{k_n}$ 在 $\mathbb C$ 上内闭一致收敛于整函数，零点恰为 $a_n$（阶数 $k_n$）；并且若整函数 $f$ 的非零零点恰为 $a_n$（阶数 $k_n$）、在 $0$ 处有 $k_0$ 阶零点，则 $f(z)=z^{k_0}e^{g(z)}P_m(z)$，其中 $g$ 为整函数。

??? note "证明"
    **要证**：乘积 $P_m(z)=\prod_nE_{m+1}(z/a_n)^{k_n}$ 内闭一致收敛、零点恰为 $a_n$ 且阶数为 $k_n$；并证明满足条件的整函数 $f$ 可表为 $z^{k_0}e^{g(z)}P_m(z)$。

    **已知**：$\sum_nk_n/|a_n|^{m+1}<\infty$ 蕴含 $|a_n|\to\infty$，且 $f$ 的非零零点为 $a_n$、原点处零点阶为 $k_0$；对 $|w|\le1/2$，$\log E_{m+1}(w)=-\sum_{j=m+1}^{\infty}w^j/j$，故 $|\log E_{m+1}(w)|\le2|w|^{m+1}$。

    **第一步**：取紧集 $K\subset\mathbb C$。$n$ 充分大时 $|z/a_n|\le1/2$（$z\in K$），于是 $\sum_n k_n|\log E_{m+1}(z/a_n)|\le 2\sum_n k_n|z|^{m+1}/|a_n|^{m+1}$ 在 $K$ 上一致收敛，故乘积在 $K$ 上一致收敛且极限全纯。

    **第二步**：每个 $E_{m+1}(w)$ 仅在 $w=1$ 处有零点且为一阶，$E_{m+1}(0)=1$，故 $P_m$ 的零点恰为 $a_n$、阶数为 $k_n$；$f$ 与 $z^{k_0}P_m$ 的零点及阶数相同，故商是无零点整函数，因 $\mathbb C$ 单连通可写成 $e^{g(z)}$。

    **结论**：乘积的收敛性、零点刻画与整函数的表示式全部成立。$\square$

例如取 $m=1$ 并配对所有 $\pm n\pi$，得到 $\sin z=z\prod_{n=1}^{\infty}(1-z^2/(n^2\pi^2))$。同样，由极点主部逐项展开可得 $\cot z=\dfrac1z+\sum_{n=1}^{\infty}\dfrac{2z}{z^2-n^2\pi^2}$。

!!! abstract "定理 3.2（Blaschke 乘积）"
    设 $D_R=\{z:|z|<R\}$，$\{a_n\}$ 是 $D_R\setminus\{0\}$ 中互异的无限点列，$k_n\in\mathbb N$，且 $\sum_nk_n(R-|a_n|)<\infty$。记 $\beta_a(z)=\dfrac{R(a-z)}{R^2-\bar a z}\dfrac{|a|}{a}$。则 $\prod_n\beta_{a_n}(z)^{k_n}$ 在 $D_R$ 上内闭一致收敛于全纯函数 $B$，$B$ 恰以 $a_n$ 为 $k_n$ 阶零点且 $|B(z)|<1$；若 $0$ 也是零点，再乘以 $z^{k_0}$。

??? note "证明"
    **要证**：乘积 $\prod_n\beta_{a_n}(z)^{k_n}$ 内闭一致收敛，并且其零点、模长满足所述性质。

    **已知**：$\sum_nk_n(R-|a_n|)<\infty$；直接计算得 $1-\beta_a(z)=\dfrac{(R-|a|)(Ra+|a|z)}{a(R^2-\bar a z)}$，故对 $|z|\le\rho<R$ 有 $|1-\beta_a(z)|\le C_\rho(R-|a|)$。

    **第一步**：由 $|1-\beta_{a_n}(z)|\le C_\rho(R-|a_n|)$ 与收敛条件，$\sum_nk_n|1-\beta_{a_n}(z)|<\infty$ 在 $|z|\le\rho$ 上一致成立；由无穷乘积判别法，$\prod_n\beta_{a_n}(z)^{k_n}$ 在 $|z|<R$ 上内闭一致收敛于全纯函数 $B$。

    **第二步**：每个 $\beta_a$ 在 $D_R$ 内全纯、仅在 $a$ 处为零；又 $|R^2-\bar a z|^2-R^2|a-z|^2=(R^2-|a|^2)(R^2-|z|^2)>0$，故 $|\beta_a(z)|<1$。于是 $B$ 的零点恰为 $a_n$、阶数为 $k_n$，且 $|B(z)|<1$。

    **结论**：$B$ 满足定理的全部断言。$\square$

**有界全纯函数的分解。** 圆盘上不恒为零的有界全纯函数的零点必满足上述 Blaschke 条件；提出相应的 Blaschke 因子后，可写成 $f(z)=z^{k_0}B(z)g(z)$，其中 $g$ 是圆盘上无零点的有界全纯函数。

## 4. 全纯开拓与 Schwarz 对称原理

一个在域 $G$ 上全纯的函数，若能在更大的域 $D$ 上找到与它在 $G$ 上一致的全纯函数，则称后者为它的全纯开拓。开拓若存在必唯一；下面的 Schwarz 对称原理与 Painlevé 连续开拓原理给出构造开拓的两种途径。

!!! abstract "定义 4.1（全纯开拓）"
    设 $G\subset D$ 为域且 $D\ne G$。若 $F\in\mathcal H(D)$ 满足 $F|_G=f$，则称 $F$ 是 $f$ 在 $D$ 上的一个**全纯开拓**。

例如 $f(z)=\sum_{n\ge0}z^n=1/(1-z)$ 在单位圆盘上可开拓到 $\mathbb C\setminus\{1\}$；而 $\sum_{n\ge0}z^{n!}$ 的收敛圆周上每点都是奇点（例 7.3），不能越出单位圆盘。

!!! abstract "定理 4.1（开拓的唯一性）"
    设 $F_1,F_2$ 都是 $f\in\mathcal H(G)$ 在域 $D$ 上的全纯开拓，则 $F_1=F_2$ 于 $D$。

??? note "证明"
    **要证**：$F_1(z)=F_2(z)$ 对一切 $z\in D$ 成立。

    **已知**：定义 4.1；$G$ 是非空开集，$D$ 是域；全纯函数的内部唯一性定理（见 [全纯函数与 Cauchy–Riemann 方程](holomorphic.md)）。

    **第一步**：$F_1-F_2\in\mathcal H(D)$，且在开集 $G$ 上恒为零；由内部唯一性定理，$F_1-F_2$ 在 $D$ 上恒为零。

    **第二步**：等价地，$F_1-F_2$ 的零点集包含 $G$；由唯一性定理该零点集若非空即为全 $D$，而 $G$ 已给出非空，故 $F_1-F_2\equiv0$。

    **结论**：$F_1=F_2$ 于 $D$。$\square$

!!! abstract "定理 4.2（Painlevé 连续开拓原理）"
    设 $D$ 为域，$\gamma_1,\dots,\gamma_m$ 是 $\mathbb C$ 中的可求长曲线。若 $f$ 在 $D$ 上连续且在 $D\setminus\bigcup_{k=1}^m\gamma_k$ 上全纯，则 $f$ 在 $D$ 上全纯。

??? note "证明"
    **要证**：$f$ 在 $D$ 上全纯。

    **已知**：$f$ 在 $D$ 上连续；$f$ 在 $D\setminus\bigcup_{k=1}^m\gamma_k$ 上全纯；Morera 定理与 Cauchy 积分定理。

    **第一步**：任取圆盘 $B(a,r)\subset D$ 及其中可求长简单闭曲线 $\ell$。若 $\ell$ 不与任何 $\gamma_k$ 相交，则 $f$ 在 $\ell$ 内部及 $\ell$ 上全纯，$\oint_\ell f\,dz=0$。

    **第二步**：若 $\ell$ 与某些 $\gamma_k$ 相交，沿交点把 $\ell$ 分成有限段，并在每条 $\gamma_k$ 两侧用落在 $D\setminus\bigcup\gamma_k$ 内的折线作割缝分割；各子区域边界上积分的内部割缝成对抵消，再令折线逼近 $\gamma_k$ 并用 $f$ 的连续性，仍得 $\oint_\ell f\,dz=0$。由 Morera 定理，$f$ 在 $B(a,r)$ 内全纯。

    **结论**：$a,r$ 任意，故 $f\in\mathcal H(D)$。$\square$

!!! abstract "定理 4.3（Schwarz 对称原理）"
    设域 $D$ 关于实轴对称，$f$ 在 $D\cap\{\operatorname{Im}z>0\}$ 上全纯，在 $D\cap\{\operatorname{Im}z\ge0\}$ 上连续，且 $f(D\cap\mathbb R)\subset\mathbb R$。则 $F(z)=f(z)$（$\operatorname{Im}z>0$）、$F(z)=\overline{f(\bar z)}$（$\operatorname{Im}z<0$）连续延拓到 $D\cap\mathbb R$ 后，给出 $f$ 在 $D$ 上的全纯开拓。

??? note "证明"
    **要证**：$F$ 在 $D$ 上全纯且与 $f$ 在 $D\cap\{\operatorname{Im}z>0\}$ 上一致。

    **已知**：$D$ 关于实轴对称；$f$ 的条件；定理 4.2。

    **第一步**：在 $D\cap\{\operatorname{Im}z<0\}$ 上，$z\mapsto\bar z$ 把点送到上半平面，故 $\overline{f(\bar z)}$ 全纯；于是 $F$ 在上下两个开半域上全纯。

    **第二步**：对 $x\in D\cap\mathbb R$，$f(x)\in\mathbb R$。从下半平面 $z\to x$ 时 $\bar z\to x$ 且 $F(z)=\overline{f(\bar z)}\to\overline{f(x)}=f(x)$；从上半平面亦趋于 $f(x)$，故 $F$ 连续。由定理 4.2（局部取曲线为 $D\cap\mathbb R$ 的有限段）得 $F\in\mathcal H(D)$。

    **结论**：$F$ 是 $f$ 在 $D$ 上的全纯开拓。$\square$

!!! abstract "定理 4.4（关于圆周的对称原理）"
    设 $D$ 关于圆周 $\gamma=\partial B(z_0,r)$ 对称，$\mu=\partial B(w_0,\rho)$。若 $f$ 在 $D$ 的一侧半域上全纯、连续到 $\gamma$、在该半域上不取 $w_0$，且 $f(D\cap\gamma)\subset\mu$，则 $f$ 可对称开拓到 $D$：另一侧的点 $z$ 处（$z^*=z_0+r^2/(\bar z-\bar z_0)$ 为对称点）

    $$F(z)=w_0+\frac{\rho^2}{\overline{f(z^*)}-\bar w_0},$$

    且 $F$ 把关于 $\gamma$ 对称的两点映为关于 $\mu$ 对称的两点。

??? note "证明"
    **要证**：$F$ 在 $D$ 上全纯，并在另一侧由对称公式给出 $f$ 的开拓。

    **已知**：关于圆周的对称公式：$z^*=z_0+r^2/(\bar z-\bar z_0)$ 与 $w^*=w_0+\rho^2/(\bar w-\bar w_0)$；定理 4.2；条件 $f(z)\ne w_0$。

    **第一步**：在已知半域上取 $F=f$，在另一侧令 $F(z)=w_0+\rho^2/(\overline{f(z^*)}-\bar w_0)$，其中 $z^*$ 为 $z$ 关于 $\gamma$ 的对称点。$z\mapsto z^*$ 反全纯、$f$ 全纯，再取共轭并关于 $\mu$ 反射，链式法则表明 $F$ 全纯；条件 $f(z)\ne w_0$ 保证分母不为零。

    **第二步**：当 $z\to\xi\in D\cap\gamma$ 时 $z^*\to\xi$，且 $f(z^*)\to f(\xi)\in\mu$，故 $F(z)\to w_0+\rho^2/(\overline{f(\xi)}-\bar w_0)=f(\xi)$，即 $F$ 连续跨过 $\gamma$；由定理 4.2（曲线取 $\gamma$ 的局部段）得 $F\in\mathcal H(D)$，对称性由公式直接得到。

    **结论**：$F$ 是 $f$ 到 $D$ 的对称开拓。$\square$

## 5. 幂级数的全纯开拓与奇点

幂级数在收敛圆盘内定义一个全纯函数，它在边界上的延拓性是逐点问题。沿半径向内取一点 $z_0$，把函数在 $z_0$ 处重新展开，新收敛圆可能越出原圆盘；能否越出，由这个新收敛半径决定。

!!! abstract "定义 5.1（正则点与奇点）"
    设 $f\in\mathcal H(D)$，$\xi\in\partial D$。若存在 $\xi$ 的邻域 $B(\xi,\delta)$ 及 $g\in\mathcal H(B(\xi,\delta))$ 使 $f=g$ 于 $D\cap B(\xi,\delta)$，则称 $\xi$ 为 $f$ 的**正则点**，否则称为**奇点**。

设 $f(z)=\sum_{n\ge0}a_nz^n$ 的收敛半径为 $R>0$，$\xi\in\partial B(0,R)$，$z_0=t\xi$（$0<t<1$）。$f$ 在 $z_0$ 处的 Taylor 级数收敛半径 $\rho\ge R-|z_0|$：若 $\rho>R-|z_0|$，则 $f$ 可沿半径 $O\xi$ 全纯开拓到 $B(z_0,\rho)$，称 $f$ 可沿半径 $O\xi$ 开拓；若 $\rho=R-|z_0|$，则 $\xi$ 是 $f$ 的奇点。

!!! abstract "定理 5.1（收敛圆周上必有奇点）"
    设 $f(z)=\sum_{n\ge0}a_nz^n$ 的收敛半径为 $R$，$0<R<\infty$。则 $\partial B(0,R)$ 上至少有一个 $f$ 的奇点。

??? note "证明"
    **要证**：$\partial B(0,R)$ 上存在 $f$ 的奇点。

    **已知**：$f$ 在 $B(0,R)$ 上全纯；定义 5.1。

    **第一步**：反设圆周上每点正则。对每个 $\xi\in\partial B(0,R)$ 取 $r_\xi>0$ 与 $g_\xi\in\mathcal H(B(\xi,r_\xi))$ 使 $g_\xi=f$ 于 $B(0,R)\cap B(\xi,r_\xi)$。由紧性选有限个 $\xi_1,\dots,\xi_m$，使圆周被 $\bigcup_kB(\xi_k,r_{\xi_k})$ 覆盖。

    **第二步**：由唯一性定理，这些 $g_{\xi_k}$ 与 $f$ 在重叠处相容，拼接为 $D'=B(0,R)\cup\bigcup_kB(\xi_k,r_{\xi_k})$ 上的全纯函数 $g$，而 $D'$ 严格大于 $B(0,R)$。

    **结论**：$g$ 在 $0$ 处的 Taylor 展开就是 $\sum a_nz^n$，但其收敛半径大于 $R$，与定义矛盾。$\square$

!!! abstract "命题 5.1（非负系数判别法）"
    设 $f(z)=\sum_{n\ge0}a_nz^n$ 的收敛半径为 $R$（$0<R<\infty$），且存在 $N$ 使 $n\ge N$ 时 $a_n\ge0$。则 $z=R$ 是 $f$ 的奇点。

??? note "证明"
    **要证**：$z=R$ 是 $f$ 的奇点。

    **已知**：收敛半径为 $R$；$n\ge N$ 时 $a_n\ge0$；定理 5.1。

    **第一步**：反设 $R$ 正则。取 $\delta>0$ 使 $f$ 全纯于 $B(R,\delta)$。于是 $f$ 在 $R/2$ 处的 Taylor 级数收敛半径 $\rho>R/2$。

    **第二步**：对 $k\ge N$ 与任意实数 $\theta$，由 $a_n\ge0$ 得 $|f^{(k)}(Re^{i\theta}/2)|\le f^{(k)}(R/2)$，故 $f$ 在 $Re^{i\theta}/2$ 处的 Taylor 级数收敛半径也不小于 $\rho>R/2$，其收敛圆盘包含 $Re^{i\theta}$ 的一个邻域，故圆周上每点都是正则点。

    **结论**：这与定理 5.1 矛盾，故 $R$ 是奇点。$\square$

例如 $f(z)=\sum_{n\ge0}z^{n!}$ 的收敛圆周上每点都是奇点，此时称 $\partial B(0,1)$ 为 $f$ 的**自然边界**（见例 7.3）。

## 6. 多值全纯函数与单值性定理

$\sqrt z$、$\log z$ 的多值性源于绕奇点一周后函数值改变。为了把“多值”说清楚，先定义幂级数沿曲线的全纯开拓，再借此定义多值全纯函数；单值性定理说明单连通域上总能选出单值分支。

!!! abstract "定义 6.1（沿曲线的全纯开拓）"
    设 $P(z)=\sum_{n\ge0}a_n(z-a)^n$ 的收敛半径 $R>0$，$\gamma(t)$（$\alpha\le t\le\beta$）是以 $a$ 为起点的曲线。若存在幂级数族 $P_t(z)=\sum_{n\ge0}a_n(t)(z-\gamma(t))^n$，满足：(1) 每个 $P_t$ 的收敛圆盘非退化；(2) 对每个 $t_0$ 有 $\delta>0$，当 $|t-t_0|<\delta$ 时两圆盘相交且 $P_t$ 与 $P_{t_0}$ 在其交上恒等；(3) $P_\alpha=P$，则称 $P$ 能沿 $\gamma$ 全纯开拓，$P_\beta$ 称为沿 $\gamma$ 的开拓。

!!! abstract "命题 6.1（沿曲线开拓的唯一性）"
    若幂级数 $P$ 能沿曲线 $\gamma$ 全纯开拓，则沿 $\gamma$ 的开拓唯一。

??? note "证明"
    **要证**：沿 $\gamma$ 的任意两个开拓 $P_\beta,Q_\beta$ 相同。

    **已知**：定义 6.1；全纯函数的内部唯一性定理。

    **第一步**：令 $S=\{t\in[\alpha,\beta]:P_t=Q_t\}$。由定义 6.1 的局部相容性与唯一性定理，$P_{t_0}=Q_{t_0}$ 蕴含 $t_0$ 附近 $P_t=Q_t$，故 $S$ 是开集。

    **第二步**：若 $t_0$ 是 $S$ 的极限点，取 $t\in S$ 充分接近 $t_0$ 使相应圆盘相交；$P_{t_0}$ 与 $Q_{t_0}$ 都在交圆盘上等于 $P_t=Q_t$，再由唯一性定理得 $P_{t_0}=Q_{t_0}$，故 $S$ 是闭集。

    **结论**：$S$ 非空且既开又闭，故 $S=[\alpha,\beta]$，特别地 $P_\beta=Q_\beta$。$\square$

!!! abstract "定义 6.2（多值全纯函数）"
    设 $D$ 为域，$f$ 是 $D$ 上的多值函数（每个 $f(z)$ 是非空复数集）。若存在以 $a\in D$ 为中心的幂级数 $P_0$，使：(1) $P_0$ 能沿 $D$ 中从 $a$ 出发的任意曲线全纯开拓；(2) 对每个 $z\in D$，$f(z)=\{P_\beta(z):P_\beta\text{ 是 }P_0\text{ 沿 }D\text{ 中连接 }a,z\text{ 的曲线的开拓}\}$，则称 $f$ 是 $D$ 上的**多值全纯函数**。

!!! abstract "定理 6.1（单值性定理）"
    设 $f$ 是域 $D$ 上的多值全纯函数，$z_0\in D$，$w_0\in f(z_0)$。若 $G\subset D$ 是单连通域且 $z_0\in G$，则存在 $g\in\mathcal H(G)$，使 $g(z_0)=w_0$，并且 $f$ 可由 $g$ 的 Taylor 级数在 $D$ 上沿曲线开拓得到。

??? note "证明"
    **要证**：$G$ 上存在满足 $g(z_0)=w_0$ 的全纯分支 $g$，且 $f$ 由 $g$ 的幂级数开拓得到。

    **已知**：定义 6.2；$G$ 单连通；命题 6.1。

    **第一步**：由定义 6.2，取 $D$ 中从 $P_0$ 的中心到 $z_0$ 的曲线并沿之开拓，得到以 $z_0$ 为中心、在 $z_0$ 处取 $w_0$ 的幂级数 $P$；$f$ 也可由 $P$ 开拓得到。

    **第二步**：对 $z\in G$，沿 $G$ 中从 $z_0$ 到 $z$ 的任意曲线开拓 $P$，以终点的函数值定义 $g(z)$。两条这样的曲线间有定端同伦；沿同伦作局部开拓并用命题 6.1 与唯一性定理，终点值相同，故 $g$ 定义良好。

    **第三步**：在 $z$ 附近取沿曲线到达 $z$ 后的局部幂级数，它给出 $g$ 在 $z$ 邻域的全纯表达式，故 $g\in\mathcal H(G)$；且对 $D$ 中任意曲线，沿 $P$ 的开拓与沿 $g$ 的 Taylor 级数的开拓一致。

    **结论**：$g(z_0)=w_0$，$f$ 由 $g$ 的幂级数开拓得到。$\square$

## 例题

!!! example "例 7.1"
    构造 $\mathbb C$ 上的亚纯函数，使其极点集为 $\mathbb N=\{1,2,\dots\}$，且在 $n$ 处的 Laurent 主部为 $1/(z-n)$。

??? note "解答"
    取

    $$F(z)=\sum_{n=1}^{\infty}\left(\frac{1}{z-n}+\frac{1}{n}\right).$$

    对固定紧集 $K\subset\mathbb C\setminus\mathbb N$，$n$ 充分大时 $|z-n|\ge n/2$，通项 $z/[n(z-n)]$ 的绝对值不超过 $2|z|/n^2$，故级数在 $K$ 上一致收敛。于是 $F$ 在 $\mathbb C\setminus\mathbb N$ 全纯；在 $n$ 附近除第 $n$ 项外各项全纯，故 $F$ 在 $n$ 处的主部恰为 $1/(z-n)$，且无其他极点。

!!! example "例 7.2"
    求以全体正整数为单零点的整函数。

??? note "解答"
    取 $E_1(w)=(1-w)e^w$。由 $\sum_{n\ge1}1/n^2<\infty$ 及定理 3.1，

    $$f(z)=\prod_{n=1}^{\infty}\left(1-\frac{z}{n}\right)e^{z/n}$$

    在 $\mathbb C$ 上内闭一致收敛于整函数 $f$，其零点恰为 $n\in\mathbb N$，且均为单零点。

!!! example "例 7.3"
    证明 $f(z)=\sum_{n\ge0}z^{n!}$ 的收敛圆周是自然边界。

??? note "解答"
    由系数根值判别法，收敛半径为 $1$；由命题 5.1，$1$ 是 $f$ 的奇点。任取既约分数 $p/q$，令 $g(z)=f(e^{2\pi ip/q}z)$。当 $n\ge q$ 时 $q\mid n!$，故 $g(z)=f(z)+Q(z)$，其中 $Q$ 为多项式。若 $e^{2\pi ip/q}$ 是 $f$ 的正则点，则 $1$ 是 $g$ 的正则点，从而 $1$ 也是 $f=g-Q$ 的正则点，矛盾。因此所有单位根都是 $f$ 的奇点。

    单位根在单位圆周上稠密；若圆周上某点正则，则其正则邻域必含单位根，矛盾。故收敛圆周上每点都是奇点，即自然边界。

## 习题

1. 设 $D$ 是单连通域，$f\in\mathcal H(D)$ 且 $f(z)\ne0$。证明：存在 $g\in\mathcal H(D)$ 使 $f=e^g$。
2. 设 $D$ 是域，$f\in\mathcal H(D)$，$z_0\in D$。证明：$F(z)=\int_{z_0}^z f(\zeta)\,d\zeta$（沿 $D$ 中连接 $z_0$ 与 $z$ 的曲线积分）是 $D$ 上的多值全纯函数。
3. 设 $D$ 关于实轴对称，$f$ 在 $D\cap\{\operatorname{Im}z>0\}$ 全纯、在 $D\cap\{\operatorname{Im}z\ge0\}$ 连续，且 $f(D\cap\mathbb R)\subset i\mathbb R$。证明：$F(z)=f(z)$（上半平面）、$F(z)=-\overline{f(\bar z)}$（下半平面）给出 $f$ 在 $D$ 上的全纯开拓。

??? note "习题答案"
    **1.** 因 $f$ 无零点，$f'/f\in\mathcal H(D)$。$D$ 单连通，固定 $a\in D$ 后 $g(z)=\int_a^z f'(\zeta)/f(\zeta)\,d\zeta$ 与路径无关，且 $(e^{-g}f)'=0$，故 $f=Ce^g$（$C\ne0$）。取 $c$ 使 $e^c=C$，令 $h=g+c$，则 $f=e^h$。

    **2.** 局部取 $f$ 在 $z_0$ 附近的一个原函数 $U$ 及其幂级数 $P_0$。沿任意曲线 $\gamma$，局部原函数沿 $\gamma$ 开拓，终点值为 $U(z_0)+\int_\gamma f$；这些值恰是 $F(z)$ 的全部取值，故按定义 6.2，$F$ 是多值全纯函数。

    **3.** 下半平面上 $z\mapsto-\overline{f(\bar z)}$ 全纯；对 $x\in D\cap\mathbb R$，$f(x)\in i\mathbb R$，故 $-\overline{f(x)}=f(x)$，从而 $F$ 连续跨过实轴。由 Painlevé 原理（定理 4.2）得 $F\in\mathcal H(D)$。

## 相关页面

- 先修：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[全纯函数的积分表示](cauchy-integral.md)、[Taylor 展开、辐角原理与最大模](taylor.md)、[Laurent 展开与残数定理](laurent-residue.md)
- 后续：[共形映射与 Riemann 映射定理](conformal.md)、[调和函数与多复变](harmonic.md)
- 数学物理方法对照：[复数与平面点集](../math-physics/complex.md)、[解析函数](../math-physics/analytic.md)、[解析函数的级数表示](../math-physics/series.md)、[留数及其应用](../math-physics/residue.md)
- 返回：[复变函数目录](index.md)
