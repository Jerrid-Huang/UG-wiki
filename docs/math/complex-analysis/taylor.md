# Taylor 展开、辐角原理与最大模

复变函数中，内闭一致收敛把全纯性与各阶导数一起传给极限，由此圆盘内的全纯函数可以展开为幂级数。Taylor 展开把局部信息编码为系数，辐角原理把零点计数化为边界上的辐角变化，最大模原理刻画非恒定全纯函数模的刚性。本页先建立 Weierstrass 定理与幂级数，再证明 Taylor 展开、辐角原理与 Rouché 定理，最后落到最大模原理与 Schwarz 引理。

!!! tip "前置与后续"
    前置：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md) 与 [全纯函数的积分表示](cauchy-integral.md)，以及级数收敛的基本判别法。后续：[Laurent 展开与残数定理](laurent-residue.md)、[全纯开拓与整函数构造](continuation.md)、[共形映射与 Riemann 映射定理](conformal.md) 和 [调和函数与多复变](harmonic.md)；数学物理方法页可对照 [解析函数的级数表示](../math-physics/series.md) 与 [留数及其应用](../math-physics/residue.md)。

!!! info "页面分工"
    本页与[全纯函数的积分表示](cauchy-integral.md)都讨论代数学基本定理：本页的推论 4.1 用 Rouché 定理给出零点个数，对方定理 4.3 用 Liouville 定理给出零点存在。两页的其余主线不同：本页处理幂级数、辐角原理与最大模，对方处理 Cauchy 积分公式与 Runge 逼近。

## 1. Weierstrass 定理

实分析中一致收敛不能保证可微，而全纯函数由 Cauchy 积分公式控制，局部一致收敛就足以控制紧集上的各阶导数。以下记 $H(D)$ 为域 $D$ 上的全纯函数类，$B(a,r)=\{z:|z-a|<r\}$；$K\Subset G$ 表示 $K$ 紧且 $\overline K\subset G$（$G$ 为开集）。

!!! abstract "定义 1.1（内闭一致收敛）"
    设 $D$ 是域，$\{f_n\}$ 是 $D$ 上的全纯函数列。若对 $D$ 的每个紧集 $K$ 都有 $\sup_{z\in K}|f_n(z)-f(z)|\to0$，则称 $\{f_n\}$ **内闭一致收敛**于 $f$；级数 $\sum f_n$ 的内闭一致收敛同样定义。

!!! abstract "引理 1.1（紧集上的导数估计）"
    设 $D$ 为域，$K$ 为紧集且 $K\Subset G\Subset D$。则对任意非负整数 $k$ 存在常数 $C=C(k,K,G)$，使对一切 $f\in H(D)$ 有

    $$\sup_{z\in K}|f^{(k)}(z)|\le C\sup_{z\in G}|f(z)|.$$

    具体可取 $C=k!/\rho^k$，其中 $\rho=\operatorname{dist}(K,\partial G)>0$。

??? note "证明"
    **要证**：存在只依赖 $k,K,G$ 的常数 $C$，使上述估计对一切 $f\in H(D)$ 成立。

    **已知**：$K\Subset G\Subset D$，$f\in H(D)$；Cauchy 导数公式。

    **第一步**：因 $K$ 紧且与闭集 $\partial G$ 不相交，$\rho=\operatorname{dist}(K,\partial G)>0$，且对每个 $a\in K$ 有 $B(a,\rho)\subset G$。

    **第二步**：对任意 $0<r<\rho$，在圆周 $|w-a|=r$ 上应用 Cauchy 导数公式得 $|f^{(k)}(a)|\le\frac{k!}{r^k}\sup_{|w-a|=r}|f(w)|\le\frac{k!}{r^k}\sup_G|f|$；令 $r\uparrow\rho$，再对 $a\in K$ 取上确界即得估计。

    **结论**：估计成立，常数可取 $C=k!/\rho^k$。$\square$

!!! abstract "定理 1.1（Weierstrass 定理）"
    设 $D$ 是域，$f_n\in H(D)$，且 $\sum_{n=1}^\infty f_n$ 在 $D$ 中内闭一致收敛于 $f$。则
    (1) $f\in H(D)$；
    (2) 对任意整数 $k\ge0$，$\sum_{n=1}^\infty f_n^{(k)}$ 在 $D$ 中内闭一致收敛于 $f^{(k)}$。

??? note "证明"
    **要证**：和函数 $f$ 在 $D$ 中全纯，且各阶导数级数内闭一致收敛于 $f^{(k)}$。

    **已知**：$f_n\in H(D)$，$\sum f_n$ 在 $D$ 中内闭一致收敛于 $f$；引理 1.1；Morera 定理与 Cauchy 积分定理。

    **第一步**：任意圆盘 $B(z_0,r)\subset D$ 上 $f$ 连续，且对其中任意可求长闭曲线 $\gamma$，一致收敛允许逐项积分；每个 $\int_\gamma f_n=0$，故 $\int_\gamma f=0$。由 Morera 定理 $f$ 在该圆盘中全纯，$z_0$ 任意故 $f\in H(D)$。

    **第二步**：取紧集 $K\subset D$ 与开集 $G$ 使 $K\Subset G\Subset D$，记 $S_n=\sum_{j=1}^n f_j$。则 $S_n-f\in H(D)$ 且 $\sup_G|S_n-f|\to0$，由引理 1.1 得 $\sup_K|S_n^{(k)}-f^{(k)}|\le C\sup_G|S_n-f|\to0$。因 $K$ 任意，$\sum f_n^{(k)}$ 内闭一致收敛于 $f^{(k)}$。

    **结论**：$f\in H(D)$，且每个 $k\ge0$ 的导数级数内闭一致收敛于 $f^{(k)}$。$\square$

应用时常用 Weierstrass 判别法：若在 $E$ 上 $|f_n|\le a_n$ 且 $\sum a_n$ 收敛，则 $\sum f_n$ 在 $E$ 上一致收敛。例如 $\zeta(s)=\sum_{n=1}^\infty n^{-s}$ 在 $\operatorname{Re}s>1$ 的每个紧集上一致收敛，因而是该半平面上的全纯函数。

## 2. 幂级数

幂级数是最简单的全纯函数表达式，其收敛范围是一个圆盘；需要判断的是收敛半径与圆周上的行为。

!!! abstract "定义 2.1（幂级数、收敛半径与收敛圆）"
    形如 $\sum_{n=0}^\infty a_n(z-z_0)^n$ 的级数称为**幂级数**。若存在 $R\in[0,+\infty]$，使级数在 $|z-z_0|<R$ 时收敛、在 $|z-z_0|>R$ 时发散，则称 $R$ 为**收敛半径**，$B(z_0,R)$ 为**收敛圆**；圆周 $|z-z_0|=R$ 上的收敛性另行判断。

由根值判别法（Cauchy–Hadamard 公式），收敛半径由 $1/R=\limsup_{n\to\infty}|a_n|^{1/n}$ 给出（约定 $\limsup=0$ 时 $R=+\infty$，$\limsup=+\infty$ 时 $R=0$）。

!!! abstract "定理 2.1（Abel 定理）"
    若幂级数 $\sum_{n=0}^\infty a_n(z-z_0)^n$ 在 $w\ne z_0$ 处收敛，则它在圆盘 $|z-z_0|<|w-z_0|$ 中内闭一致绝对收敛；特别地 $R\ge|w-z_0|$。

??? note "证明"
    **要证**：对任意紧集 $K\subset\{|z-z_0|<|w-z_0|\}$，$\sum|a_n(z-z_0)^n|$ 在 $K$ 上一致收敛。

    **已知**：$\sum a_n(w-z_0)^n$ 收敛，故其通项趋于零，存在 $M$ 使 $|a_n||w-z_0|^n\le M$；Weierstrass 判别法。

    **第一步**：取 $r<|w-z_0|$ 使 $K\subset B(z_0,r)$。对 $z\in K$，$|a_n(z-z_0)^n|\le M(r/|w-z_0|)^n$。

    **第二步**：因 $r/|w-z_0|<1$，$\sum M(r/|w-z_0|)^n$ 收敛；由 Weierstrass 判别法 $\sum|a_n(z-z_0)^n|$ 在 $K$ 上一致收敛，$K$ 任意故级数内闭一致绝对收敛。

    **结论**：级数在 $|z-z_0|<|w-z_0|$ 中内闭一致绝对收敛。$\square$

由定理 2.1 与定理 1.1，幂级数在收敛圆内内闭一致绝对收敛，其和函数 $f$ 全纯且可逐项求导：$f'(z)=\sum_{n=1}^\infty n a_n(z-z_0)^{n-1}$，一般地 $f^{(k)}(z)=\sum_{n=k}^\infty \frac{n!}{(n-k)!}a_n(z-z_0)^{n-k}$。

收敛圆周上的性态并不由收敛半径决定：$\sum_{n=0}^\infty z^n$ 与 $\sum_{n=1}^\infty z^n/n^2$ 的收敛半径都为 $1$，前者在 $|z|=1$ 上处处发散，后者在圆周上处处收敛。

## 3. Taylor 展开

任何在圆盘内全纯的函数都有幂级数展开，这就是 Taylor 展开；它把局部可导性转化为由各阶导数确定的系数。

!!! abstract "定理 3.1（Taylor 展开定理）"
    设 $f\in H(B(z_0,R))$，$0<R\le+\infty$。则对 $|z-z_0|<R$，

    $$f(z)=\sum_{n=0}^\infty\frac{f^{(n)}(z_0)}{n!}(z-z_0)^n.$$

    该级数在任意紧子集上一致收敛，称为 $f$ 的 **Taylor 级数**；系数由在 $z_0$ 的各阶导数唯一确定，故展开唯一。

??? note "证明"
    **要证**：上式在 $B(z_0,R)$ 中成立且在紧集上一致收敛，系数为 $f^{(n)}(z_0)/n!$。

    **已知**：$f\in H(B(z_0,R))$；Cauchy 积分公式与 Cauchy 导数公式；$|q|<1$ 时几何级数一致收敛。

    **第一步**：固定 $z\in B(z_0,R)$，取 $\rho$ 使 $|z-z_0|<\rho<R$，$\gamma$ 为圆周 $|w-z_0|=\rho$（正向）。由 Cauchy 积分公式及 $|z-z_0|/\rho<1$，在 $\gamma$ 上一致地有

    $$\frac1{w-z}=\frac1{w-z_0}\sum_{n=0}^\infty\left(\frac{z-z_0}{w-z_0}\right)^n.$$

    **第二步**：记 $M=\max_\gamma|f|$，通项模被 $M\rho^{-1}(|z-z_0|/\rho)^n$ 控制，故可逐项积分；由 Cauchy 导数公式得 $f(z)=\sum_{n=0}^\infty\frac{f^{(n)}(z_0)}{n!}(z-z_0)^n$。对紧集 $K$，取 $\rho$ 使 $K\subset B(z_0,\rho)\subset B(z_0,R)$，同样估计给出一致收敛；逐项求导 $n$ 次后令 $z=z_0$ 得系数唯一。

    **结论**：Taylor 展开式成立，系数为 $f^{(n)}(z_0)/n!$，且在紧集上一致收敛。$\square$

Taylor 级数的收敛半径 $R_T$ 至少为 $R$，等于 $z_0$ 到 $f$ 的最近不可全纯延拓点的距离；例如 $1/(1-z)$ 与 $\log(1+z)$ 在 $z_0=0$ 的 Taylor 级数收敛半径都为 $1$（奇点分别为 $z=1$ 与分支点 $z=-1$）。延拓的唯一性见[全纯开拓与整函数构造](continuation.md)。

!!! abstract "定义 3.1（零点的阶数）"
    设 $f\in H(D)$，$z_0\in D$，$f(z_0)=0$，且 $f$ 在 $z_0$ 的邻域内不恒为零。由定理 3.1，存在最小非负整数 $m$ 使 $f^{(m)}(z_0)\ne0$，则称 $z_0$ 为 $f$ 的 **$m$ 阶零点**；此时 $f(z_0)=\cdots=f^{(m-1)}(z_0)=0$。

!!! abstract "命题 3.1（零点的局部因式分解）"
    在定义 3.1 的条件下，$f(z)=(z-z_0)^mg(z)$，其中 $g$ 在 $z_0$ 的邻域内全纯且 $g(z_0)\ne0$。

??? note "证明"
    **要证**：$f$ 在 $z_0$ 附近可写成 $(z-z_0)^m$ 与一个在 $z_0$ 处非零的全纯函数之积。

    **已知**：$z_0$ 是 $f$ 的 $m$ 阶零点；定理 3.1 的 Taylor 展开。

    **第一步**：由 Taylor 展开，$f(z)=\sum_{n=m}^\infty\frac{f^{(n)}(z_0)}{n!}(z-z_0)^n=(z-z_0)^m\sum_{j=0}^\infty\frac{f^{(m+j)}(z_0)}{(m+j)!}(z-z_0)^j$。

    **第二步**：令 $g(z)=\sum_{j=0}^\infty\frac{f^{(m+j)}(z_0)}{(m+j)!}(z-z_0)^j$，它在该邻域内全纯且 $g(z_0)=\frac{f^{(m)}(z_0)}{m!}\ne0$。

    **结论**：$f=(z-z_0)^mg$，且 $g(z_0)\ne0$。$\square$

!!! abstract "定理 3.2（唯一性定理）"
    设 $D$ 是域，$f_1,f_2\in H(D)$。若存在 $D$ 中序列 $\{z_n\}$ 满足 $f_1(z_n)=f_2(z_n)$、$z_n\ne a$ 且 $z_n\to a\in D$，则 $f_1\equiv f_2$ 于 $D$。

??? note "证明"
    **要证**：在题设条件下 $f_1$ 与 $f_2$ 在 $D$ 上恒等。

    **已知**：$f_1,f_2\in H(D)$，$D$ 连通；$f_1(z_n)=f_2(z_n)$，$z_n\ne a$，$z_n\to a\in D$；定理 3.1 与命题 3.1。

    **第一步**：令 $h=f_1-f_2$。由连续性 $h(a)=0$，且 $h$ 的零点在 $a$ 处有聚点；若某个 $h^{(m)}(a)\ne0$，取最小的 $m$，由命题 3.1 得 $h(z)=(z-a)^mg(z)$ 且 $g(a)\ne0$，但当 $n$ 充分大时 $h(z_n)=0$、$z_n\ne a$ 给出 $g(z_n)=0$，与 $g$ 在 $a$ 处连续且非零矛盾。故一切 $h^{(m)}(a)=0$。

    **第二步**：由定理 3.1，$h$ 在 $a$ 的某邻域中恒为零；令 $Z=\{z\in D:h^{(m)}(z)=0\ (\forall m\ge0)\}$，则 $a\in Z$。由各阶导数的连续性，$Z$ 是闭集；若 $z_0\in Z$，定理 3.1 给出 $h$ 在 $z_0$ 的邻域中恒为零，故该邻域含于 $Z$，即 $Z$ 是开集。因 $D$ 连通且 $Z\ne\emptyset$，$Z=D$，从而 $h\equiv0$。

    **结论**：$f_1\equiv f_2$ 于 $D$。$\square$

常见展开为：对一切 $z\in\mathbb C$，

$$\mathrm e^z=\sum_{n=0}^\infty\frac{z^n}{n!},\qquad \cos z=\sum_{n=0}^\infty\frac{(-1)^nz^{2n}}{(2n)!},\qquad \sin z=\sum_{n=0}^\infty\frac{(-1)^nz^{2n+1}}{(2n+1)!};$$

对 $|z|<1$，

$$\log(1+z)=\sum_{n=1}^\infty\frac{(-1)^{n-1}z^n}{n},\qquad (1+z)^\alpha=\sum_{n=0}^\infty\binom{\alpha}{n}z^n,\quad \binom{\alpha}{n}=\frac{\alpha(\alpha-1)\cdots(\alpha-n+1)}{n!}.$$

## 4. 辐角原理与 Rouché 定理

全纯函数的零点计数可以化为边界积分：$f'/f$ 的积分给出零点总数，其几何意义是 $f(\gamma)$ 绕原点的圈数；Rouché 定理把零点计数化为边界上两个函数模的比较。

!!! abstract "定义 4.1（辐角变化与环绕数）"
    设 $\gamma:[a,b]\to\mathbb C$ 是不经过原点的可求长闭曲线。沿 $\gamma$ 连续选取辐角 $\theta(t)$，使 $\gamma(t)=|\gamma(t)|\mathrm e^{\mathrm i\theta(t)}$，称 $\Delta_\gamma\arg w=\theta(b)-\theta(a)$ 为 $w=\gamma(t)$ 沿 $\gamma$ 的**辐角变化**（此处的 $\arg$ 指沿 $\gamma$ 连续选取的辐角，不是主值）；它除以 $2\pi$ 是 $\gamma$ 绕原点的圈数，称为**环绕数**，记作 $\operatorname{Ind}(\gamma,0)$。对不经过 $w_0$ 的闭曲线，环绕 $w_0$ 的圈数同理定义；记 $\operatorname{Int}\gamma$ 为 $\gamma$ 的内部。

!!! abstract "定理 4.1（辐角原理）"
    设 $f\in H(D)$，$\gamma$ 是 $D$ 中的可求长简单闭曲线且其内部含于 $D$。若 $f$ 在 $\gamma$ 上无零点，则

    $$\frac1{2\pi\mathrm i}\int_\gamma\frac{f'(z)}{f(z)}\,dz=N=\frac1{2\pi}\Delta_\gamma\arg f(z),$$

    其中 $N$ 是 $f$ 在 $\gamma$ 内部的零点个数（$m$ 阶零点计为 $m$ 个），右端也是 $f(\gamma)$ 绕原点的圈数。

??? note "证明"
    **要证**：$\frac1{2\pi\mathrm i}\int_\gamma f'/f\,dz=N$，且该积分等于 $\frac1{2\pi}\Delta_\gamma\arg f$。

    **已知**：$f\in H(D)$，$\gamma$ 及其内部含于 $D$，$\gamma$ 上 $f\ne0$；内部零点 $a_1,\dots,a_s$，阶数 $m_1,\dots,m_s$；命题 3.1；多连通区域上的 Cauchy 积分定理。

    **第一步**：由命题 3.1，在每个 $a_k$ 附近 $f(z)=(z-a_k)^{m_k}g_k(z)$，$g_k(a_k)\ne0$，故 $f'/f=m_k/(z-a_k)+g_k'/g_k$。取两两不交的小圆盘 $B(a_k,\varepsilon)\Subset\operatorname{Int}\gamma$ 使 $g_k$ 在其中无零点，由多连通区域的 Cauchy 积分定理，$\gamma$ 上的积分等于各圆周 $\gamma_k=\partial B(a_k,\varepsilon)$ 上积分之和。

    **第二步**：在 $\gamma_k$ 上 $\frac1{2\pi\mathrm i}\int_{\gamma_k}\frac{m_k}{z-a_k}\,dz=m_k$，而 $g_k'/g_k$ 在圆盘内全纯、积分为零，故积分等于 $N=\sum m_k$。又 $f'/f\,dz=d\log f=d\log|f|+\mathrm i\,d\arg f$，沿闭曲线 $\log|f|$ 回到原值，故该积分等于 $\frac1{2\pi}\Delta_\gamma\arg f$。

    **结论**：积分等于零点总数 $N$，也等于辐角变化除以 $2\pi$。$\square$

!!! abstract "定理 4.2（Rouché 定理）"
    设 $f,g\in H(D)$，$\gamma$ 是 $D$ 中的可求长简单闭曲线且其内部含于 $D$。若在 $\gamma$ 上恒有 $|f(z)-g(z)|<|f(z)|$，则 $f$ 与 $g$ 在 $\gamma$ 内部零点个数（计重数）相同。

??? note "证明"
    **要证**：$f$ 与 $g$ 在 $\gamma$ 内部的零点个数相同。

    **已知**：$f,g\in H(D)$；在 $\gamma$ 上 $|f-g|<|f|$；辐角原理。

    **第一步**：在 $\gamma$ 上 $|f|>|f-g|\ge0$，故 $f\ne0$；又 $|g|\ge|f|-|f-g|>0$，故 $g\ne0$。令 $h=g/f$，则 $|h-1|<1$，故 $h(\gamma)$ 落在圆盘 $B(1,1)$ 内、不绕过原点，$\Delta_\gamma\arg h=0$。

    **第二步**：由辐角相加，$\Delta_\gamma\arg g=\Delta_\gamma\arg f+\Delta_\gamma\arg h=\Delta_\gamma\arg f$；辐角原理给出两边的零点数均为 $\frac1{2\pi}\Delta_\gamma\arg$ 的值，故相等。

    **结论**：$f$ 和 $g$ 在 $\gamma$ 内部零点个数相同。$\square$

!!! abstract "推论 4.1（代数学基本定理）"
    设 $p(z)=a_nz^n+\cdots+a_0$ 为 $n\ge1$ 次复系数多项式，$a_n\ne0$，则 $p$ 在 $\mathbb C$ 中恰有 $n$ 个零点（计重数）。

??? note "证明"
    **要证**：$n$ 次复系数多项式 $p$ 在 $\mathbb C$ 中恰有 $n$ 个零点（计重数）。

    **已知**：$p(z)=a_nz^n+\cdots+a_0$，$a_n\ne0$，$n\ge1$；Rouché 定理。

    **第一步**：取 $R$ 充分大，使 $\sum_{j=0}^{n-1}|a_j|R^j<|a_n|R^n$。在圆周 $|z|=R$ 上，对 $f(z)=a_nz^n$ 与 $g(z)=p(z)$ 有 $|f-g|<|f|$。

    **第二步**：由 Rouché 定理，$p$ 在 $|z|<R$ 中的零点数与 $a_nz^n$ 相同，为 $n$；$n$ 次多项式零点总数（计重数）不超过 $n$（逐次提取因子 $(z-z_j)$ 即得），故全部 $n$ 个零点都在该圆盘内，即在 $\mathbb C$ 中恰有 $n$ 个。

    **结论**：$p$ 在 $\mathbb C$ 中恰有 $n$ 个零点。$\square$

!!! abstract "定理 4.3（开映射定理）"
    设 $D$ 是域，$f\in H(D)$ 且非常数。则 $f$ 把 $D$ 中的开集映为开集。

??? note "证明"
    **要证**：对任意开集 $U\subset D$，$f(U)$ 是开集。

    **已知**：$f\in H(D)$ 非常数；非恒为零的全纯函数零点孤立（定理 3.2）；Rouché 定理。

    **第一步**：任取 $a\in U$，记 $w_0=f(a)$。因 $f-w_0$ 的零点孤立，取 $r>0$ 使 $\overline{B(a,r)}\subset U$ 且 $|z-a|=r$ 上 $f(z)\ne w_0$；令 $\varepsilon=\min_{|z-a|=r}|f(z)-w_0|>0$。

    **第二步**：对 $|w-w_0|<\varepsilon$，在圆周 $|z-a|=r$ 上取 $F=f-w_0$、$G=w_0-w$，则 $|G|<\varepsilon\le|F|$。对 $F$ 与 $F+G=f-w$ 应用 Rouché 定理（因 $|F-(F+G)|=|G|<|F|$）：$F$ 在 $a$ 处有零点，故 $f-w$ 在 $B(a,r)$ 内有零点，即 $w\in f(B(a,r))$。

    **结论**：$B(w_0,\varepsilon)\subset f(B(a,r))\subset f(U)$，$a$ 任意故 $f(U)$ 开。$\square$

## 5. 最大模原理与 Schwarz 引理

模的最大值不能在内部达到，这是全纯函数刚性的又一表现；它直接推出 Schwarz 引理，后者约束单位圆盘到自身的全纯映射。

!!! abstract "定理 5.1（最大模原理）"
    设 $D$ 是域，$f\in H(D)$ 且非常数。则 $|f|$ 在 $D$ 中不能取到最大值：对任意 $z_0\in D$，存在 $z_1\in D$ 使 $|f(z_1)|>|f(z_0)|$。

??? note "证明"
    **要证**：非常数全纯函数 $f$ 的模 $|f|$ 在域 $D$ 内不能达到最大值。

    **已知**：$f\in H(D)$ 非常数；Cauchy 积分公式；定理 3.2。

    **第一步**：反设 $|f|$ 在 $z_0\in D$ 取最大值 $M=|f(z_0)|$，取 $r>0$ 使 $\overline{B(z_0,r)}\subset D$。由 Cauchy 积分公式参数化得 $f(z_0)=\frac1{2\pi}\int_0^{2\pi}f(z_0+r\mathrm e^{\mathrm i t})\,dt$，故 $M=|f(z_0)|\le\frac1{2\pi}\int_0^{2\pi}|f(z_0+r\mathrm e^{\mathrm i t})|\,dt\le M$，两端相等，故 $|f(z_0+r\mathrm e^{\mathrm i t})|\equiv M$；对一切充分小的 $r$ 成立，于是 $|f|$ 在 $z_0$ 的某邻域恒为 $M$。

    **第二步**：若 $M=0$，则 $f$ 在该邻域恒为零，由定理 3.2 $f\equiv0$ 于 $D$，与非常数矛盾；故 $M>0$ 且 $f$ 在该邻域无零点；在该邻域内取圆盘，由圆盘单连通可取全纯分支 $\log f$，则 $\operatorname{Re}\log f=\log M$ 为常数，由 Cauchy–Riemann 方程 $\log f$ 为常数，故 $f$ 在该邻域为常数；再由定理 3.2，$f$ 在 $D$ 上为常数，矛盾。

    **结论**：非恒定全纯函数在域内不能取到模的最大值。$\square$

设 $D$ 为有界域，$f\in H(D)$ 且在 $\overline D$ 上连续，则 $\max_{\overline D}|f|=\max_{\partial D}|f|$；若 $f$ 非常数，最大值只能在边界达到。有界性不可省略，例如在带域 $|\operatorname{Im}z|<\pi/2$ 上 $f(z)=\mathrm e^{\mathrm e^z}$ 在边界上模恒为 $1$，在内部无界。

!!! abstract "定理 5.2（Schwarz 引理）"
    设 $f\in H(B(0,1))$，满足 $|f(z)|\le1$（$z\in B(0,1)$）与 $f(0)=0$。则
    (1) $|f(z)|\le|z|$ 对一切 $z\in B(0,1)$；
    (2) $|f'(0)|\le1$；
    (3) 若存在 $z_0\ne0$ 使 $|f(z_0)|=|z_0|$，或 $|f'(0)|=1$，则存在 $\theta\in\mathbb R$ 使 $f(z)=\mathrm e^{\mathrm i\theta}z$。

??? note "证明"
    **要证**：以上三个结论。

    **已知**：$f\in H(B(0,1))$，$|f|\le1$，$f(0)=0$；最大模原理。

    **第一步**：因 $f(0)=0$，写 $f(z)=zg(z)$，其中 $g\in H(B(0,1))$ 且 $g(0)=f'(0)$。对 $0<r<1$，当 $|z|=r$ 时 $|g(z)|=|f(z)|/r\le1/r$；由有界域的最大模形式，$|g(z)|\le1/r$ 于 $B(0,r)$。令 $r\uparrow1$ 得 $|g|\le1$ 于 $B(0,1)$，从而 $|f(z)|\le|z|$，且 $|f'(0)|=|g(0)|\le1$。

    **第二步**：若 $|f(z_0)|=|z_0|$（$z_0\ne0$）则 $|g(z_0)|=1$；若 $|f'(0)|=1$ 则 $|g(0)|=1$。两种情形下 $g$ 都在内点取到最大模 $1$，由定理 5.1 $g$ 为常数，且该常数模为 $1$，故 $g(z)=\mathrm e^{\mathrm i\theta}$，即 $f(z)=\mathrm e^{\mathrm i\theta}z$。

    **结论**：三个结论均成立。$\square$

特别地，圆盘到自身的全纯双射（即自同构）正是 $z\mapsto\mathrm e^{\mathrm i\theta}\frac{a-z}{1-\bar a z}$（$|a|<1$，$\theta\in\mathbb R$），它们构成圆盘的全纯自同构群。记 $\varphi_a(z)=\frac{a-z}{1-\bar a z}$，对全纯 $f\colon B(0,1)\to B(0,1)$ 且 $f(a)=b$，Schwarz–Pick 不等式为 $|\varphi_b(f(z))|\le|\varphi_a(z)|$ 与 $|f'(a)|\le\frac{1-|b|^2}{1-|a|^2}$，等号在内点成立时 $f$ 为自同构；$a=b=0$ 时退化为 Schwarz 引理。

## 例题

!!! example "例 6.1"
    求 $P(z)=z^8-4z^5+z^2-1$ 在单位圆 $|z|<1$ 内的零点个数（计重数）。

??? note "解答"
    在 $|z|=1$ 上取 $f(z)=-4z^5$，则

    $$|P(z)-f(z)|=|z^8+z^2-1|\le1+1+1=3<4=|f(z)|.$$

    由 Rouché 定理，$P$ 与 $-4z^5$ 在 $|z|<1$ 中零点个数相同；$-4z^5$ 在 $z=0$ 有 $5$ 阶零点，故 $P$ 在单位圆内有 $5$ 个零点。

!!! example "例 6.2"
    设 $f\colon B(0,1)\to B(0,1)$ 全纯，且 $f(0)=f'(0)=0$。证明 $|f(z)|\le|z|^2$，并求等号成立的条件。

??? note "解答"
    由 $f(0)=0$，写 $f(z)=zg(z)$。由 Schwarz 引理，$|f(z)|\le|z|$ 给出 $|g(z)|\le1$；又 $g(0)=f'(0)=0$。再次对 $g$ 用 Schwarz 引理得 $|g(z)|\le|z|$，故 $|f(z)|\le|z|^2$。若在 $z_0\ne0$ 处取等号，则 $|g(z_0)|=|z_0|$，由 Schwarz 引理（3）得 $g(z)=\mathrm e^{\mathrm i\theta}z$，即 $f(z)=\mathrm e^{\mathrm i\theta}z^2$；反之这种形式显然取到等号。

## 习题

1. 求 $f(z)=\frac{\mathrm e^z}{1-z}$ 在 $z=0$ 处的 Taylor 展开及其收敛半径。
2. 用 Rouché 定理确定方程 $z^5+3z^2+1=0$ 在单位圆内的根的个数（计重数）。
3. 设 $f$ 在域 $D$ 上全纯、不取零值且非常数。证明 $|f|$ 在 $D$ 内不能取得最小值。

??? note "习题答案"
    **1.** 收敛半径为 $1$：$1/(1-z)$ 在 $|z|<1$ 内展开而 $z=1$ 是奇点。由 Cauchy 乘积，

    $$f(z)=\left(\sum_{k=0}^\infty\frac{z^k}{k!}\right)\left(\sum_{m=0}^\infty z^m\right)=\sum_{n=0}^\infty\left(\sum_{k=0}^n\frac1{k!}\right)z^n,\qquad |z|<1.$$

    **2.** 在 $|z|=1$ 上 $|z^5+1|\le2<3=|3z^2|$；由 Rouché 定理，$z^5+3z^2+1$ 与 $3z^2$ 在 $|z|<1$ 中零点数相同，而 $3z^2$ 在 $0$ 处有 $2$ 阶零点，故方程有 $2$ 个根。

    **3.** 因 $f$ 不取零值且非常数，$1/f$ 在 $D$ 上全纯且非常数。若 $|f|$ 在某内点取最小值，则 $|1/f|$ 在该点取最大值，与定理 5.1 矛盾。

## 相关页面

- 先修：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[全纯函数的积分表示](cauchy-integral.md)、[复数与复变函数](complex-numbers.md)
- 后续：[Laurent 展开与残数定理](laurent-residue.md)、[全纯开拓与整函数构造](continuation.md)、[共形映射与 Riemann 映射定理](conformal.md)、[调和函数与多复变](harmonic.md)
- 对照：[复数与平面点集](../math-physics/complex.md)、[解析函数的级数表示](../math-physics/series.md)、[留数及其应用](../math-physics/residue.md)
- 返回：[复变函数目录](index.md)
