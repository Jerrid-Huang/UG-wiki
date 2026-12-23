# 全纯开拓与整函数构造

给定域上的离散点列，能否按预先指定的极点主部、零点重数或 Taylor 展开的有限项构造出全纯或亚纯函数？反过来，一个全纯函数能否越过原定义域的边界继续延拓？本页先在一般域上证明 Mittag–Leffler 定理、Weierstrass 因子分解定理与插值定理，再讨论 Blaschke 乘积、全纯开拓、Schwarz 对称原理与单值性定理。

!!! tip "前置与后续"
    前置：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[全纯函数的积分表示](cauchy-integral.md)，以及一致收敛与光滑截断等预备工具。后续：本页结论用于[共形映射与 Riemann 映射定理](conformal.md)与[调和函数与多复变](harmonic.md)；数学物理方法对照可参看[复数与平面点集](../math-physics/complex.md)、[解析函数](../math-physics/analytic.md)。

!!! info "页面分工"
    本页与[Weierstrass 因子分解与 Mittag–Leffler 定理](weierstrass-factorization.md)共享 Weierstrass 因子分解定理、Mittag–Leffler 定理与插值定理。本页在一般域上建立三者，并讨论 Blaschke 乘积、全纯开拓、对称原理与单值性；对方页在 $\mathbb C$ 上给出显式乘积、部分分式与自同构群。本页的定理 1.1、2.1、2.2 分别与对方页的定理 3.1、2.1、4.1 平行，可按需对照阅读。

## 1. 一般域上的 Mittag–Leffler 定理

有限个极点时把主部相加即可；极点无限时直接相加一般不收敛。$\mathbb C$ 上可以逐项减去多项式，一般域没有全局多项式可用，于是改用局部截断，再用一维 $\bar\partial$ 方程消去截断产生的非全纯性。

!!! abstract "定义 1.1（亚纯函数）"
    设 $D$ 为域。若 $f$ 在 $D$ 内除孤立极点外处处全纯，则称 $f$ 为 $D$ 上的**亚纯函数**（meromorphic function）。

!!! abstract "事实 1.1（一维 $\bar\partial$ 方程的可解性）"
    设 $D\subset\mathbb C$ 为域，$h\in C^\infty(D)$。则存在 $v\in C^\infty(D)$，使 $\partial v/\partial\bar z=h$ 于 $D$（这里直接引用）。

!!! abstract "定理 1.1（Mittag–Leffler 定理）"
    设 $D\subset\mathbb C$ 为域，$\{a_n\}$ 是 $D$ 中互不相同、在 $D$ 内无极限点的点列，$k_n\in\mathbb N$，$\varphi_n(z)=\sum_{j=1}^{k_n}c_{n,j}(z-a_n)^{-j}$（$c_{n,j}\in\mathbb C$）为给定主部。则存在 $D$ 上的亚纯函数 $f$，使 $f$ 恰以 $\{a_n\}$ 为极点集，并在每个 $a_n$ 处的 Laurent 展开主部恰为 $\varphi_n$。

??? note "证明"
    **要证**：存在 $D$ 上的亚纯函数 $f$，其极点集恰为 $\{a_n\}$，且在 $a_n$ 处的主部恰为 $\varphi_n$。

    **已知**：点列 $\{a_n\}$ 在 $D$ 内无极限点；事实 1.1。

    **第一步**（局部截断）：因 $\{a_n\}$ 无聚点，可取 $\varepsilon_n>0$ 使圆盘 $B(a_n,3\varepsilon_n)\subset D$ 两两不交；取 $\chi_n\in C_c^\infty(D)$ 使 $\chi_n=1$ 于 $B(a_n,\varepsilon_n)$、$\operatorname{supp}\chi_n\subset B(a_n,2\varepsilon_n)$。令 $u=\sum_n\chi_n\varphi_n$，则 $u\in C^\infty(D\setminus\{a_n\})$，且 $u=\varphi_n$ 于 $B(a_n,\varepsilon_n)\setminus\{a_n\}$。

    **第二步**（消去非全纯性）：在 $D\setminus\{a_n\}$ 上令 $h=\partial u/\partial\bar z$，在 $a_n$ 处令 $h=0$。因 $\varphi_n$ 在去心圆盘 $B(a_n,\varepsilon_n)\setminus\{a_n\}$ 上全纯，故 $h=0$ 于 $B(a_n,\varepsilon_n)$，从而 $h\in C^\infty(D)$。由事实 1.1 取 $v\in C^\infty(D)$ 解 $\partial v/\partial\bar z=h$，令 $f=u-v$。

    **结论**：在 $D\setminus\{a_n\}$ 上 $\partial f/\partial\bar z=h-h=0$，故 $f$ 全纯；在 $B(a_n,\varepsilon_n)$ 上 $h=0$，故 $v$ 全纯，从而 $f=\varphi_n-v$ 的主部恰为 $\varphi_n$。$\square$

## 2. Weierstrass 因子分解与插值定理

零点问题不能靠局部相减解决，但取对数导数可以把零点化为极点、把乘法化为加法。先在单连通域上构造以 $a_n$ 为极点、主部为 $k_n/(z-a_n)$ 的亚纯函数，再积分取指数即得零点；插值则先造出零点比所需高一阶的函数，再用一次 $\bar\partial$ 修正商。

!!! abstract "定理 2.1（Weierstrass 因子分解定理）"
    设 $D\subset\mathbb C$ 为单连通域，$\{a_n\}$ 是 $D$ 中互不相同、无极限点的点列，$k_n\in\mathbb N$。则存在 $f\in H(D)$，使 $f$ 恰以 $\{a_n\}$ 为零点集，且每个 $a_n$ 是 $f$ 的 $k_n$ 阶零点。

??? note "证明"
    **要证**：存在 $f\in H(D)$，其零点集恰为 $\{a_n\}$，且零点阶数恰为 $k_n$。

    **已知**：$D$ 单连通；定理 1.1 给出以 $a_n$ 为极点、主部为 $k_n/(z-a_n)$ 的亚纯函数 $g$。

    **第一步**（积分构造单值函数）：固定 $a_0\in D\setminus\{a_n\}$，在 $D\setminus\{a_n\}$ 上令 $F(z)=\int_{a_0}^z g(\zeta)\,d\zeta$。两条路径的积分差等于 $2\pi\mathrm i$ 乘以围道内极点残数之和；各残数 $k_n$ 为整数，故积分差属于 $2\pi\mathrm i\mathbb Z$，于是 $f=\mathrm e^F$ 是 $D\setminus\{a_n\}$ 上的单值全纯函数。

    **第二步**（取指数与展开）：在 $a_n$ 附近 $g(z)=k_n/(z-a_n)+g_n(z)$ 且 $g_n$ 全纯，故 $F(z)=k_n\log(z-a_n)+H_n(z)$，从而 $f(z)=(z-a_n)^{k_n}\mathrm e^{H_n(z)}$。

    **结论**：$f$ 的零点恰为 $a_n$、阶数为 $k_n$，并可在各 $a_n$ 处全纯开拓，成为 $D$ 上的全纯函数。$\square$

!!! abstract "定理 2.2（插值定理）"
    设 $D$ 与 $\{a_n\}$ 同上，$k_n\in\mathbb N$，$P_n(z)=\sum_{j=0}^{k_n}b_{n,j}(z-a_n)^j$ 为给定多项式。则存在 $f\in H(D)$，使 $f$ 在每个 $a_n$ 处的 Taylor 展开前 $k_n+1$ 项的部分和恰为 $P_n$。

??? note "证明"
    **要证**：存在 $f\in H(D)$，其在每个 $a_n$ 处的 Taylor 展开前 $k_n+1$ 项的部分和恰为 $P_n$。

    **已知**：定理 2.1 给出 $g\in H(D)$，恰以 $a_n$ 为 $k_n+1$ 阶零点；事实 1.1。

    **第一步**（局部截断）：取两两不交的圆盘 $B(a_n,3\varepsilon_n)\subset D$ 及截断函数 $\chi_n$（在 $B(a_n,\varepsilon_n)$ 上为 $1$，支集含于 $B(a_n,2\varepsilon_n)$）。令 $u=\sum_n\chi_nP_n$，则 $u\in C^\infty(D)$。

    **第二步**（消去非全纯部分）：令 $h=\partial u/\partial\bar z$。因 $\chi_n=1$ 于 $B(a_n,\varepsilon_n)$ 且 $P_n$ 全纯，故 $h=0$ 于 $B(a_n,\varepsilon_n)$；又 $g$ 在 $a_n$ 处有 $k_n+1$ 阶零点，故 $h/g$ 在 $a_n$ 处可去，补值后 $h/g\in C^\infty(D)$。由事实 1.1 取 $v\in C^\infty(D)$ 解 $\partial v/\partial\bar z=h/g$，令 $f=u-gv$。

    **结论**：在 $D$ 上 $\partial f/\partial\bar z=h-g(h/g)=0$，故 $f\in H(D)$；在 $B(a_n,\varepsilon_n)$ 上 $u=P_n$ 且 $h=0$，故 $v$ 全纯，$f=P_n-gv$，而 $gv$ 的 Taylor 展开从 $k_n+1$ 阶项开始，故 $f$ 的 Taylor 展开前 $k_n+1$ 项部分和恰为 $P_n$。$\square$

## 3. 圆盘上的 Blaschke 乘积

整函数在 $\mathbb C$ 上的显式收敛因子乘积见[Weierstrass 因子分解与 Mittag–Leffler 定理](weierstrass-factorization.md)；圆盘内零点趋向边界时，因子还需保持模长结构，为此使用 Blaschke 因子。

!!! abstract "定理 3.1（Blaschke 乘积）"
    设 $D_R=\{z:|z|<R\}$，$\{a_n\}$ 是 $D_R\setminus\{0\}$ 中互异的无限点列，$k_n\in\mathbb N$，且 $\sum_n k_n(R-|a_n|)<\infty$。记 $\beta_a(z)=\dfrac{R(a-z)}{R^2-\bar a z}\dfrac{|a|}{a}$。则 $\prod_n\beta_{a_n}(z)^{k_n}$ 在 $D_R$ 上内闭一致收敛于全纯函数 $B$，$B$ 恰以 $a_n$ 为 $k_n$ 阶零点且 $|B(z)|<1$；若还指定 $0$ 为 $k_0$ 阶零点，则把 $z^{k_0}/R^{k_0}$ 乘入。

??? note "证明"
    **要证**：乘积 $\prod_n\beta_{a_n}(z)^{k_n}$ 在 $D_R$ 上内闭一致收敛，其零点为 $a_n$ 且阶数为 $k_n$，并且 $|B(z)|<1$。

    **已知**：$\sum_nk_n(R-|a_n|)<\infty$；直接计算得 $1-\beta_a(z)=\dfrac{(R-|a|)(Ra+|a|z)}{a(R^2-\bar a z)}$。

    **第一步**（收敛性）：由 $\sum_nk_n(R-|a_n|)<\infty$ 知 $|a_n|\to R$，故 $n$ 充分大时 $|a_n|>R/2$。对 $|z|\le\rho<R$，此时存在仅依赖 $\rho,R$ 的常数 $C_\rho$ 使 $|1-\beta_{a_n}(z)|\le C_\rho(R-|a_n|)$，从而 $|1-\beta_{a_n}(z)^{k_n}|\le k_n|1-\beta_{a_n}(z)|\le C_\rho k_n(R-|a_n|)$。由 $\sum_nk_n(R-|a_n|)<\infty$ 及无穷乘积判别法，乘积在 $|z|\le\rho$ 上一致收敛于全纯函数 $B$。

    **第二步**（零点与模长）：每个 $\beta_a$ 在 $D_R$ 内全纯、仅在 $a$ 处为零；又 $|R^2-\bar a z|^2-R^2|z-a|^2=(R^2-|a|^2)(R^2-|z|^2)>0$，故 $|\beta_a(z)|<1$。于是 $B$ 的零点恰为 $a_n$、阶数为 $k_n$，且 $|B(z)|<1$。

    **结论**：$B$ 满足定理的全部断言。$\square$

**有界全纯函数的分解。** 圆盘上不恒为零的有界全纯函数的零点必满足 $\sum_nk_n(R-|a_n|)<\infty$；提出相应的 Blaschke 因子（$0$ 处用 $(z/R)^{k_0}$）后，可写成 $f(z)=B(z)g(z)$，其中 $g$ 是圆盘上无零点的有界全纯函数。

## 4. 全纯开拓与 Schwarz 对称原理

一个在域 $G$ 上全纯的函数，若能在更大的域 $D$ 上找到与它在 $G$ 上一致的全纯函数，则后者称为它的全纯开拓。本节先给开拓的唯一性，再用 Painlevé 连续开拓原理与 Schwarz 对称原理构造开拓。

!!! abstract "定义 4.1（全纯开拓）"
    设 $G,D$ 为域，$G\subset D$ 且 $D\ne G$，$f\in H(G)$。若 $F\in H(D)$ 满足 $F|_G=f$，则称 $F$ 是 $f$ 在 $D$ 上的一个**全纯开拓**（holomorphic continuation）。

例如 $f(z)=\sum_{n\ge0}z^n=1/(1-z)$ 在单位圆盘上可开拓到 $\mathbb C\setminus\{1\}$。

!!! abstract "定理 4.1（开拓的唯一性）"
    设 $G,D$ 为域，$G\subset D$，$f\in H(G)$，$F_1,F_2\in H(D)$ 均满足 $F_j|_G=f$（$j=1,2$）。则 $F_1=F_2$ 于 $D$。

??? note "证明"
    **要证**：$F_1(z)=F_2(z)$ 对一切 $z\in D$ 成立。

    **已知**：$F_1-F_2\in H(D)$ 且在非空开集 $G$ 上为零；全纯函数的唯一性定理（[Taylor 展开、辐角原理与最大模](taylor.md)中的定理 3.2）。

    **第一步**（零点集含开集）：任取 $a\in G$，存在序列 $z_n\to a$、$z_n\ne a$ 使 $(F_1-F_2)(z_n)=0$。

    **第二步**（由唯一性定理）：由定理 3.2 得 $F_1-F_2\equiv0$ 于 $D$。

    **结论**：$F_1=F_2$ 于 $D$。$\square$

!!! abstract "定理 4.2（Painlevé 连续开拓原理）"
    设 $D$ 为域，$\gamma_1,\dots,\gamma_m$ 是 $D$ 中的可求长曲线。若 $f$ 在 $D$ 上连续且在 $D\setminus\bigcup_{k=1}^m\gamma_k$ 上全纯，则 $f$ 在 $D$ 上全纯。

??? note "证明"
    **要证**：$f\in H(D)$。

    **已知**：$f$ 在 $D$ 上连续，在 $D\setminus\bigcup_k\gamma_k$ 上全纯；Cauchy 积分定理与 Morera 定理。

    **第一步**（不与曲线相遇）：任取圆盘 $B(a,r)\subset D$ 及其中可求长简单闭曲线 $\ell$。若 $\ell$ 及其内部不含任何 $\gamma_k$ 的曲线段，则 $f$ 在 $\ell$ 及其内部全纯，$\oint_\ell f\,dz=0$。

    **第二步**（与曲线相交）：若 $\ell$ 与某些 $\gamma_k$ 相交，或其内部含有 $\gamma_k$ 的曲线段，把 $\ell$ 所围区域沿各 $\gamma_k$ 分割成若干区域，并在每条 $\gamma_k$ 两侧用落在 $D\setminus\bigcup\gamma_k$ 内的折线逼近；沿 $\gamma_k$ 两侧的积分因方向相反且 $f$ 连续而相消，再令折线逼近 $\gamma_k$，仍得 $\oint_\ell f\,dz=0$。由 Morera 定理，$f\in H(B(a,r))$。

    **结论**：$a,r$ 任意，故 $f\in H(D)$。$\square$

!!! abstract "定理 4.3（Schwarz 对称原理）"
    设域 $D$ 关于实轴对称，$f$ 在 $D\cap\{\operatorname{Im}z>0\}$ 上全纯、在 $D\cap\{\operatorname{Im}z\ge0\}$ 上连续，且 $f(D\cap\mathbb R)\subset\mathbb R$。定义

    $$F(z)=\begin{cases}f(z),&\operatorname{Im}z>0,\\ \overline{f(\bar z)},&\operatorname{Im}z<0,\end{cases}$$

    则 $F$ 连续延拓到 $D\cap\mathbb R$ 后给出 $f$ 在 $D$ 上的全纯开拓。

??? note "证明"
    **要证**：$F$ 在 $D$ 上全纯，且与 $f$ 在 $D\cap\{\operatorname{Im}z>0\}$ 上一致。

    **已知**：$D$ 关于实轴对称；$f$ 的条件；定理 4.2。

    **第一步**（下半平面的全纯性）：在 $D\cap\{\operatorname{Im}z<0\}$ 上，$z\mapsto\bar z$ 把点送到上半平面，$f$ 全纯，故 $F(z)=\overline{f(\bar z)}$ 全纯（可直接验证 Cauchy–Riemann 方程）。

    **第二步**（连续跨越实轴）：对 $x\in D\cap\mathbb R$，$f(x)\in\mathbb R$。从下半平面 $z\to x$ 时 $\bar z\to x$，故 $F(z)=\overline{f(\bar z)}\to\overline{f(x)}=f(x)$；从上半平面亦趋于 $f(x)$，故 $F$ 连续。

    **第三步**（局部应用定理 4.2）：在 $D\cap\mathbb R$ 的每一点取小圆盘，把实轴线段作为曲线应用定理 4.2，知 $F$ 在该点附近全纯；其余点由前两步知全纯。

    **结论**：$F$ 是 $f$ 在 $D$ 上的全纯开拓。$\square$

**圆周情形。** 关于圆周的对称原理可由分式线性变换化为实轴情形：设 $D$ 关于 $\gamma=\partial B(z_0,r)$ 对称，$f$ 在 $D$ 的一侧半域上全纯、连续到 $\gamma$、在该半域上不取 $w_0$，且 $f(D\cap\gamma)\subset\mu=\partial B(w_0,\rho)$，则另一侧由

$$F(z)=w_0+\frac{\rho^2}{\overline{f(z^*)}-\bar w_0},\qquad z^*=z_0+\frac{r^2}{\bar z-\bar z_0},$$

给出，并把关于 $\gamma$ 对称的两点映为关于 $\mu$ 对称的两点。

## 5. 幂级数的全纯开拓与奇点

幂级数在收敛圆盘内定义一个全纯函数，它在边界上的开拓性是逐点问题：不同边界点可以有不同的正则性。

!!! abstract "定义 5.1（正则点与奇点）"
    设 $f\in H(D)$，$\xi\in\partial D$。若存在 $\xi$ 的邻域 $B(\xi,\delta)$ 及 $g\in H(B(\xi,\delta))$ 使 $f=g$ 于 $D\cap B(\xi,\delta)$，则称 $\xi$ 为 $f$ 的**正则点**，否则称为**奇点**。

!!! abstract "定理 5.1（收敛圆周上必有奇点）"
    设 $f(z)=\sum_{n\ge0}a_nz^n$ 的收敛半径为 $R$，$0<R<\infty$。则 $\partial B(0,R)$ 上至少有一个 $f$ 的奇点。

??? note "证明"
    **要证**：$\partial B(0,R)$ 上存在 $f$ 的奇点。

    **已知**：$f$ 在 $B(0,R)$ 上全纯；定义 5.1；全纯函数的唯一性定理（[Taylor 展开、辐角原理与最大模](taylor.md)中的定理 3.2）。

    **第一步**（反设与有限覆盖）：反设圆周上每点都是正则点。对每个 $\xi\in\partial B(0,R)$ 取 $r_\xi>0$ 与 $g_\xi\in H(B(\xi,r_\xi))$ 使 $g_\xi=f$ 于 $B(0,R)\cap B(\xi,r_\xi)$。由圆周紧性选有限个 $\xi_1,\dots,\xi_m$，使圆周被 $\bigcup_kB(\xi_k,r_{\xi_k})$ 覆盖。

    **第二步**（拼接与矛盾）：由唯一性定理，这些 $g_{\xi_k}$ 与 $f$ 在重叠处相容（重叠圆盘必与 $B(0,R)$ 相交），从而拼接为 $D'=B(0,R)\cup\bigcup_kB(\xi_k,r_{\xi_k})$ 上的全纯函数 $g$。由紧性，$D'$ 含某个圆盘 $B(0,R+\eta)$（$\eta>0$）。于是 $g$ 在 $0$ 处的 Taylor 展开就是 $\sum a_nz^n$，但收敛半径大于 $R$，与 $R$ 为收敛半径矛盾。

    **结论**：$\partial B(0,R)$ 上存在奇点。$\square$

!!! abstract "定义 5.2（自然边界）"
    设 $R>0$，$f\in H(B(0,R))$。若 $\partial B(0,R)$ 上每点都是 $f$ 的奇点（定义 5.1），则称 $\partial B(0,R)$ 为 $f$ 的**自然边界**。

!!! abstract "命题 5.1（非负系数判别法）"
    设 $f(z)=\sum_{n\ge0}a_nz^n$ 的收敛半径为 $R$（$0<R<\infty$），且存在 $N$ 使 $n\ge N$ 时 $a_n\ge0$。则 $z=R$ 是 $f$ 的奇点。

??? note "证明"
    **要证**：$z=R$ 是 $f$ 的奇点。

    **已知**：收敛半径为 $R$；$n\ge N$ 时 $a_n\ge0$；定理 5.1。

    **第一步**（反设与局部全纯）：反设 $R$ 是正则点，取 $\delta>0$ 使 $f$ 可全纯开拓到 $B(0,R)\cup B(R,\delta)$。于是 $f$ 在 $R/2$ 处的 Taylor 级数收敛半径 $\rho>R/2$。

    **第二步**（系数比较）：对 $k\ge N$ 与任意实数 $\theta$，由 $a_n\ge0$ 得 $|f^{(k)}(R\mathrm e^{\mathrm i\theta}/2)|\le f^{(k)}(R/2)$，故由 Cauchy–Hadamard 公式，$f$ 在 $R\mathrm e^{\mathrm i\theta}/2$ 处的 Taylor 级数收敛半径也不小于 $\rho>R/2$。其收敛圆盘包含 $R\mathrm e^{\mathrm i\theta}$ 的一个邻域，故圆周上每点都是正则点。

    **结论**：这与定理 5.1 矛盾，故 $R$ 是奇点。$\square$

## 6. 多值全纯函数与单值性定理

$\sqrt z$、$\log z$ 的多值性源于绕奇点一周后函数值改变。为了把“多值”说清楚，先定义幂级数沿曲线的全纯开拓，再借此定义多值全纯函数；单值性定理说明单连通域上总能选出单值分支。

!!! abstract "定义 6.1（沿曲线的全纯开拓）"
    设 $P(z)=\sum_{n\ge0}a_n(z-a)^n$ 的收敛半径 $R>0$，$\gamma(t)$（$\alpha\le t\le\beta$）是以 $a$ 为起点（$\gamma(\alpha)=a$）的曲线。若存在幂级数族 $P_t(z)=\sum_{n\ge0}a_n(t)(z-\gamma(t))^n$，满足：(1) 每个 $P_t$ 的收敛圆盘非退化；(2) 对每个 $t_0\in[\alpha,\beta]$ 有 $\delta>0$，当 $|t-t_0|<\delta$ 时相应收敛圆盘相交且 $P_t$ 与 $P_{t_0}$ 在其交上恒等；(3) $P_\alpha=P$，则称 $P$ 能沿 $\gamma$ 全纯开拓，$P_\beta$ 称为沿 $\gamma$ 的开拓。

!!! abstract "命题 6.1（沿曲线开拓的唯一性）"
    若幂级数 $P$ 能沿曲线 $\gamma$ 全纯开拓，则沿 $\gamma$ 的开拓唯一。

??? note "证明"
    **要证**：沿 $\gamma$ 的任意两个开拓 $P_\beta,Q_\beta$ 相同。

    **已知**：定义 6.1；全纯函数的唯一性定理（[Taylor 展开、辐角原理与最大模](taylor.md)中的定理 3.2）。

    **第一步**（开性）：令 $S=\{t\in[\alpha,\beta]:P_t=Q_t\}$。若 $t_0\in S$，取 $t$ 充分接近 $t_0$ 使这些收敛圆盘有公共部分；$P_t$ 与 $P_{t_0}$ 在交上恒等，$Q_t$ 与 $Q_{t_0}$ 在交上恒等，而 $P_{t_0}=Q_{t_0}$，由唯一性定理得 $P_t=Q_t$，故 $S$ 是开集。

    **第二步**（闭性）：若 $t_0$ 是 $S$ 的极限点，取 $t\in S$ 充分接近 $t_0$ 使这些收敛圆盘有公共部分；$P_{t_0}$ 与 $Q_{t_0}$ 都在交上等于 $P_t=Q_t$，再由唯一性定理得 $P_{t_0}=Q_{t_0}$，故 $S$ 是闭集。

    **结论**：$S$ 非空（$\alpha\in S$）且既开又闭，故 $S=[\alpha,\beta]$，特别地 $P_\beta=Q_\beta$。$\square$

!!! abstract "定义 6.2（多值全纯函数）"
    设 $D$ 为域，$f$ 是 $D$ 上的多值函数（每个 $f(z)$ 是非空复数集）。若存在以 $a\in D$ 为中心的幂级数 $P_0$，使：(1) $P_0$ 能沿 $D$ 中从 $a$ 出发的任意曲线全纯开拓；(2) 对每个 $z\in D$，$f(z)=\{P_\beta(z):P_\beta\text{ 是 }P_0\text{ 沿 }D\text{ 中连接 }a,z\text{ 的曲线的开拓}\}$，则称 $f$ 是 $D$ 上的**多值全纯函数**。

!!! abstract "定理 6.1（单值性定理）"
    设 $f$ 是域 $D$ 上的多值全纯函数，$z_0\in D$，$w_0\in f(z_0)$。若 $G\subset D$ 是单连通域且 $z_0\in G$，则存在 $g\in H(G)$，使 $g(z_0)=w_0$，并且 $f$ 可由 $g$ 在 $z_0$ 的 Taylor 级数沿 $D$ 中曲线开拓得到。

??? note "证明"
    **要证**：$G$ 上存在满足 $g(z_0)=w_0$ 的全纯分支 $g$，且 $f$ 由 $g$ 的 Taylor 级数沿 $D$ 中曲线开拓得到。

    **已知**：定义 6.2；$G$ 单连通；命题 6.1。

    **第一步**（转移到 $z_0$）：由 $w_0\in f(z_0)$ 与定义 6.2，取 $D$ 中一条从 $P_0$ 的中心 $a$ 到 $z_0$ 的曲线，使其沿之开拓后在 $z_0$ 处取 $w_0$，记所得幂级数为 $P$；$f$ 也可由 $P$ 沿 $D$ 中曲线开拓得到。

    **第二步**（沿 $G$ 的路径与同伦）：对 $z\in G$，沿 $G$ 中从 $z_0$ 到 $z$ 的任意曲线开拓 $P$，以终点的函数值定义 $g(z)$。两条这样的曲线间有定端同伦；由于 $G$ 单连通，沿同伦连续作局部开拓并用命题 6.1 与唯一性定理，终点值相同，故 $g$ 定义良好。

    **第三步**（全纯性与开拓一致性）：在 $z$ 附近取沿曲线到达 $z$ 后的局部幂级数，它给出 $g$ 在 $z$ 邻域的全纯表达式，故 $g\in H(G)$；在 $z_0$ 附近 $g=P$，故 $g$ 的 Taylor 级数就是 $P$，于是沿 $P$ 与沿 $g$ 的 Taylor 级数的开拓一致。

    **结论**：$g(z_0)=w_0$，$f$ 由 $g$ 的幂级数开拓得到。$\square$

## 例题

!!! example "例 7.1"
    构造 $\mathbb C$ 上的亚纯函数，使其极点集为 $\mathbb N=\{1,2,\dots\}$，且在 $n$ 处的主部为 $1/(z-n)$。

??? note "解答"
    由定理 1.1（取 $D=\mathbb C$）存在；显式可取

    $$F(z)=\sum_{n=1}^{\infty}\left(\frac{1}{z-n}+\frac{1}{n}\right).$$

    对固定紧集 $K\subset\mathbb C\setminus\mathbb N$，$n$ 充分大时 $|z-n|\ge n/2$，通项 $z/[n(z-n)]$ 的绝对值不超过 $2|z|/n^2$，故级数在 $K$ 上一致收敛。于是 $F$ 在 $\mathbb C\setminus\mathbb N$ 上全纯；在 $n$ 附近除第 $n$ 项外各项全纯，故 $F$ 在 $n$ 处的主部恰为 $1/(z-n)$，且无其他极点。

!!! example "例 7.2"
    证明 $f(z)=\sum_{n\ge0}z^{n!}$ 的收敛圆周是自然边界。

??? note "解答"
    由根值判别法，$f$ 的收敛半径为 $1$；由命题 5.1，$1$ 是 $f$ 的奇点。任取单位根 $\mathrm e^{2\pi\mathrm i p/q}$（$p/q$ 为既约分数），令 $g(z)=f(\mathrm e^{2\pi\mathrm i p/q}z)$。当 $n\ge q$ 时 $q\mid n!$，故 $g(z)=f(z)+Q(z)$，其中 $Q$ 是多项式。若 $\mathrm e^{2\pi\mathrm i p/q}$ 是 $f$ 的正则点，则 $1$ 是 $g$ 的正则点，从而 $1$ 也是 $f=g-Q$ 的正则点，矛盾。因此所有单位根都是 $f$ 的奇点。

    单位根在单位圆周上稠密；若圆周上某点正则，则其正则邻域必含单位根，矛盾。故收敛圆周上每点都是奇点，即单位圆周是 $f$ 的自然边界。

## 习题

1. 设 $D$ 是域，$f\in H(D)$，$z_0\in D$。证明：由沿 $D$ 中连接 $z_0$ 与 $z$ 的曲线积分所得的全体值定义的 $F(z)$ 是 $D$ 上的多值全纯函数。
2. 设 $D$ 关于实轴对称，$f$ 在 $D\cap\{\operatorname{Im}z>0\}$ 上全纯、在 $D\cap\{\operatorname{Im}z\ge0\}$ 上连续，且 $f(D\cap\mathbb R)\subset\mathrm i\mathbb R$。证明：$F(z)=f(z)$（上半平面）、$F(z)=-\overline{f(\bar z)}$（下半平面）给出 $f$ 在 $D$ 上的全纯开拓。

??? note "习题答案"
    **1.** 取 $f$ 在 $z_0$ 附近的一个满足 $U(z_0)=0$ 的原函数 $U$，令 $P_0$ 为 $U$ 的 Taylor 级数。沿任意曲线 $\gamma$，$U$ 沿 $\gamma$ 全纯开拓，终点值为 $\int_\gamma f$；这些值恰是 $F(z)$ 的全部取值，故按定义 6.2，$F$ 是多值全纯函数。

    **2.** 下半平面上 $z\mapsto-\overline{f(\bar z)}$ 全纯；对 $x\in D\cap\mathbb R$，$f(x)\in\mathrm i\mathbb R$，故 $-\overline{f(x)}=f(x)$，从而 $F$ 连续跨过实轴。由 Painlevé 原理（定理 4.2，局部把实轴线段作为曲线应用）得 $F\in H(D)$。

## 相关页面

- 先修：[Taylor 展开、辐角原理与最大模](taylor.md)、[Laurent 展开与残数定理](laurent-residue.md)
- 对照：[解析函数的级数表示](../math-physics/series.md)、[留数及其应用](../math-physics/residue.md)
- 返回：[复变函数](index.md)