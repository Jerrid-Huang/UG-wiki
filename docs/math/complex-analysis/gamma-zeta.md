# Gamma 函数与 Riemann Zeta 函数

Gamma 函数把阶乘连续化，其倒数 $1/\Gamma$ 是零点为全体非正整数、阶为 $1$ 的最简整函数；Riemann Zeta 函数由 Theta 函数的变换律得到亚纯开拓与函数方程。本页用积分表示、无穷乘积与 Theta 积分刻画这两个函数，证明 $1/\Gamma$ 的乘积公式、$\zeta$ 的亚纯开拓与函数方程，以及 $\zeta$ 在直线 $\operatorname{Re}s=1$ 附近的增长估计。

!!! tip "前置与后续"
    前置：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[Taylor 展开、辐角原理与最大模](taylor.md)、[Laurent 展开与残数定理](laurent-residue.md)、[整函数的增长、Jensen 公式与 Hadamard 分解](entire-growth.md)。后续：本页的 $\zeta$ 增长估计用于 [Zeta 函数的零点与素数定理](prime-number-theorem.md)，Theta 变换律用于 [椭圆函数与 Theta 函数](elliptic-theta.md)；Theta 恒等式的来源可参看 [Fourier 变换与 Paley–Wiener 定理](fourier-transform.md)。

## 1. Gamma 函数：积分表示与亚纯开拓

阶乘 $n!$ 可写成积分 $\int_0^\infty \mathrm e^{-t}t^n\,dt$；把 $n$ 换成复变量 $s$ 就得到 Gamma 函数。先在右半平面用收敛的积分定义，再利用函数方程越过极点延拓到整个复平面。

!!! abstract "定义 1.1（Gamma 函数）"
    对 $\operatorname{Re}s>0$，定义 **Gamma 函数**

    $$\Gamma(s)=\int_0^\infty \mathrm e^{-t}t^{s-1}\,dt.$$

!!! abstract "定理 1.1（积分表示与函数方程）"
    (i) $\Gamma$ 在 $\operatorname{Re}s>0$ 上全纯；(ii) 对 $\operatorname{Re}s>0$ 有 $\Gamma(s+1)=s\Gamma(s)$，从而 $\Gamma(n+1)=n!$。

??? note "证明"
    **要证**：上述全纯性与函数方程。

    **已知**：$t^{s-1}=\mathrm e^{(s-1)\log t}$；Weierstrass 定理。

    **第一步**（全纯性）：对 $0<\delta<M$，在条带 $\delta\le\operatorname{Re}s\le M$ 上有 $|\mathrm e^{-t}t^{s-1}|\le \mathrm e^{-t}(t^{\delta-1}+t^{M-1})$，右端在 $(0,\infty)$ 上可积，故截断积分内闭一致收敛；由 Weierstrass 定理，$\Gamma$ 在 $\operatorname{Re}s>0$ 上全纯。

    **第二步**（函数方程）：在 $[\varepsilon,1/\varepsilon]$ 上分部积分，得

    $$\int_\varepsilon^{1/\varepsilon}\frac{d}{dt}\left(\mathrm e^{-t}t^s\right)dt=-\int_\varepsilon^{1/\varepsilon}\mathrm e^{-t}t^s\,dt+s\int_\varepsilon^{1/\varepsilon}\mathrm e^{-t}t^{s-1}\,dt.$$

    令 $\varepsilon\to0$，左端边界项 $\mathrm e^{-t}t^s$ 在 $0$ 与 $\infty$ 处消失，故 $\Gamma(s+1)=s\Gamma(s)$；由 $\Gamma(1)=1$ 归纳得 $\Gamma(n+1)=n!$。

    **结论**：两条结论成立。$\square$

!!! abstract "定理 1.2（亚纯开拓与极点）"
    $\Gamma$ 可亚纯开拓到整个复平面，其唯一奇点是 $s=0,-1,-2,\dots$ 处的单极点，且

    $$\operatorname{Res}(\Gamma,-n)=\frac{(-1)^n}{n!}\qquad(n=0,1,2,\dots).$$

??? note "证明"
    **要证**：$\Gamma$ 可亚纯开拓到 $\mathbb C$，极点与残数如所述。

    **已知**：定理 1.1；亚纯开拓的唯一性。

    **第一步**（到 $\operatorname{Re}s>-1$）：定义 $F_1(s)=\Gamma(s+1)/s$。它在 $\operatorname{Re}s>-1$ 上亚纯，唯一可能的极点是 $s=0$；由 $\Gamma(1)=1$，$s=0$ 是单极点，残数为 $1$。在 $\operatorname{Re}s>0$ 上 $F_1=\Gamma$，故 $F_1$ 是 $\Gamma$ 的开拓。

    **第二步**（到整个平面）：对 $m\ge1$，在 $\operatorname{Re}s>-m$ 上定义

    $$F_m(s)=\frac{\Gamma(s+m)}{(s+m-1)(s+m-2)\cdots s}.$$

    它与 $\Gamma$ 在 $\operatorname{Re}s>0$ 上一致，故给出到 $\operatorname{Re}s>-m$ 的亚纯开拓；由唯一性，各 $F_m$ 在公共定义域上重合，得到整个复平面上的亚纯函数 $\Gamma$。

    **第三步**（残数）：$F_m$ 的极点只在 $s=0,-1,\dots,-m+1$。在 $s=-n$（$0\le n<m$）处，分母的简单零点给出残数

    $$\frac{\Gamma(m-n)}{(-1)^n n!(m-1-n)!}=\frac{(-1)^n}{n!}.$$

    **结论**：亚纯开拓与残数公式成立。$\square$

## 2. Gamma 的对称性与倒数

函数方程只描述平移，反射公式 $\Gamma(s)\Gamma(1-s)=\pi/\sin\pi s$ 描述关于 $\operatorname{Re}s=1/2$ 的对称性；它同时给出 $1/\Gamma$ 的整函数性与零点。

!!! abstract "定理 2.1（反射公式）"
    作为亚纯函数恒等式，对 $s\in\mathbb C$ 有

    $$\Gamma(s)\Gamma(1-s)=\frac{\pi}{\sin\pi s}.$$

    特别地，$\Gamma(1/2)=\sqrt\pi$。

??? note "证明"
    **要证**：反射公式与 $\Gamma(1/2)=\sqrt\pi$。

    **已知**：定理 1.1 的积分表示；对 $0<a<1$，由残数定理得 $\int_0^\infty v^{a-1}/(1+v)\,dv=\pi/\sin\pi a$。

    **第一步**（$0<s<1$）：由 $\Gamma(1-s)=\int_0^\infty \mathrm e^{-u}u^{-s}du$，令 $u=vt$ 得 $\Gamma(1-s)=t\int_0^\infty \mathrm e^{-vt}(vt)^{-s}dv$，故

    $$\Gamma(s)\Gamma(1-s)=\int_0^\infty\frac{v^{-s}}{1+v}\,dv=\frac{\pi}{\sin\pi s}.$$

    **第二步**（全平面）：两边都是亚纯函数，在带形 $0<\operatorname{Re}s<1$ 上相等，由亚纯开拓的唯一性，公式在 $\mathbb C$ 上成立。

    **第三步**（特殊值）：令 $s=1/2$，由 $\Gamma(1/2)>0$ 得 $\Gamma(1/2)^2=\pi$，故 $\Gamma(1/2)=\sqrt\pi$。

    **结论**：反射公式与特殊值成立。$\square$

!!! abstract "定理 2.2（$1/\Gamma$ 的整函数性与阶）"
    (i) $1/\Gamma(s)$ 是整函数，零点恰为 $s=0,-1,-2,\dots$，且都是单零点；(ii) $1/\Gamma$ 的阶为 $1$。

??? note "证明"
    **要证**：$1/\Gamma$ 的整函数性、零点与阶。

    **已知**：定理 1.2、定理 2.1；[整函数的增长、Jensen 公式与 Hadamard 分解](entire-growth.md)中的零点密度估计。

    **第一步**（整函数与零点）：由定理 2.1，$1/\Gamma(s)=\Gamma(1-s)\sin\pi s/\pi$。$\Gamma(1-s)$ 的单极点在 $s=1,2,\dots$，恰被 $\sin\pi s$ 的单零点抵消；而 $\sin\pi s$ 在 $s=0,-1,-2,\dots$ 的单零点保留，故 $1/\Gamma$ 是整函数，零点恰为 $0,-1,-2,\dots$。

    **第二步**（阶）：由积分表示、函数方程与 $|\sin\pi s|\le\mathrm e^{\pi|s|}$ 得 $|1/\Gamma(s)|\le c_1\mathrm e^{c_2|s|\log|s|}$，故阶不超过 $1$。又 $1/\Gamma$ 在 $|s|\le r$ 内有 $\lfloor r\rfloor+1$ 个零点；若阶 $\rho<1$，由零点密度估计零点数至多 $Cr^{\rho}$，矛盾。故阶恰为 $1$。

    **结论**：两条结论成立。$\square$

!!! abstract "定理 2.3（$1/\Gamma$ 的乘积公式）"
    记 Euler 常数 $\gamma=\lim_{N\to\infty}\left(\sum_{n=1}^N\frac1n-\log N\right)$。则

    $$\frac{1}{\Gamma(s)}=s\mathrm e^{\gamma s}\prod_{n=1}^\infty\left(1+\frac{s}{n}\right)\mathrm e^{-s/n}\qquad(s\in\mathbb C).$$

??? note "证明"
    **要证**：乘积公式。

    **已知**：定理 1.1、定理 2.2；[整函数的增长、Jensen 公式与 Hadamard 分解](entire-growth.md)中的 Hadamard 分解定理。

    **第一步**（Hadamard 分解）：$1/\Gamma$ 的阶为 $1$，零点为 $s=0$（一阶）与 $s=-1,-2,\dots$，故取 $E_2(w)=(1-w)\mathrm e^w$ 得

    $$\frac{1}{\Gamma(s)}=\mathrm e^{As+B}s\prod_{n=1}^\infty E_2\left(-\frac{s}{n}\right)=\mathrm e^{As+B}s\prod_{n=1}^\infty\left(1+\frac{s}{n}\right)\mathrm e^{-s/n}.$$

    **第二步**（确定 $B$）：由 $s>0$ 时两边为正实数知 $A,B$ 为实数；由 $\lim_{s\to0}s\Gamma(s)=1$ 得 $1/\Gamma(s)\sim s$；令 $s\to0$，上式给出 $\mathrm e^B=1$，故 $B=0$。

    **第三步**（确定 $A$）：令 $s=1$，由 $\Gamma(1)=1$ 得 $1=\mathrm e^A\prod_{n=1}^\infty(1+1/n)\mathrm e^{-1/n}$。取 $N$ 项部分积，$\prod_{n=1}^N(1+1/n)\mathrm e^{-1/n}=(N+1)\mathrm e^{-\sum_{n=1}^N1/n}\to\mathrm e^{-\gamma}$，故 $\mathrm e^A=\mathrm e^{\gamma}$，即 $A=\gamma$。

    **结论**：乘积公式成立。$\square$

## 3. Theta 函数与 Zeta 的亚纯开拓

对 $\operatorname{Re}s>1$，级数 $\sum_{n\ge1}n^{-s}$ 绝对收敛；把它延拓到左半平面，关键是 Theta 函数的变换律与一个积分表示。

!!! abstract "定义 3.1（Riemann Zeta 函数）"
    对 $\operatorname{Re}s>1$，定义 **Riemann Zeta 函数**

    $$\zeta(s)=\sum_{n=1}^{\infty}n^{-s}.$$

    此时 Euler 乘积 $\zeta(s)=\prod_p(1-p^{-s})^{-1}$（$p$ 遍历素数）也收敛，故 $\zeta(s)\ne0$（这里直接引用 Euler 乘积）。

!!! abstract "定义 3.2（Theta 函数与变换律）"
    对 $u>0$，定义 **Theta 函数**

    $$\vartheta(u)=\sum_{n\in\mathbb Z}\mathrm e^{-\pi n^2u}.$$

    由 [Fourier 变换与 Paley–Wiener 定理](fourier-transform.md)中的 Poisson 求和公式得 $\vartheta(u)=u^{-1/2}\vartheta(1/u)$。

!!! abstract "定理 3.1（Zeta 的 Theta 积分表示）"
    对 $\operatorname{Re}s>1$，

    $$\pi^{-s/2}\Gamma\left(\frac{s}{2}\right)\zeta(s)=\frac12\int_0^\infty u^{s/2-1}[\vartheta(u)-1]\,du.$$

??? note "证明"
    **要证**：上述积分等式。

    **已知**：定义 3.1、定义 3.2；对 $n\ge1$，作代换 $t=\pi n^2u$ 得 $\int_0^\infty \mathrm e^{-\pi n^2u}u^{s/2-1}du=\pi^{-s/2}\Gamma(s/2)n^{-s}$。

    **第一步**：由 $(\vartheta(u)-1)/2=\sum_{n\ge1}\mathrm e^{-\pi n^2u}$，且 $u\to0^+$ 时 $\vartheta(u)-1=O(u^{-1/2})$、$u\to\infty$ 时指数衰减，在 $\operatorname{Re}s>1$ 时可逐项积分得

    $$\frac12\int_0^\infty u^{s/2-1}[\vartheta(u)-1]\,du=\sum_{n=1}^{\infty}\int_0^\infty u^{s/2-1}\mathrm e^{-\pi n^2u}\,du.$$

    **第二步**：代入上述代换，右端等于 $\pi^{-s/2}\Gamma(s/2)\sum_{n\ge1}n^{-s}=\pi^{-s/2}\Gamma(s/2)\zeta(s)$。

    **结论**：积分表示成立。$\square$

!!! abstract "定理 3.2（Xi 函数的延拓与对称性）"
    对 $\operatorname{Re}s>1$ 定义 $\xi(s)=\pi^{-s/2}\Gamma(s/2)\zeta(s)$。则 $\xi$ 可亚纯延拓到 $\mathbb C$，唯一奇点是 $s=0,1$ 处的单极点，且作为亚纯函数有

    $$\xi(s)=\xi(1-s).$$

??? note "证明"
    **要证**：$\xi$ 的亚纯延拓与对称性。

    **已知**：定理 3.1；$\vartheta(u)=u^{-1/2}\vartheta(1/u)$（定义 3.2）；$\psi(u):=[\vartheta(u)-1]/2$ 在 $u\to\infty$ 时指数衰减。

    **第一步**（拆分积分）：Theta 变换律给出 $\psi(u)=u^{-1/2}\psi(1/u)+1/(2u^{1/2})-1/2$。把定理 3.1 的右端拆成 $\int_0^1+\int_1^\infty$，对 $\int_0^1$ 用此关系并作代换 $u\mapsto1/u$，整理得

    $$\xi(s)=\frac{1}{s-1}-\frac{1}{s}+\int_1^\infty\left(u^{-s/2-1/2}+u^{s/2-1}\right)\psi(u)\,du.$$

    **第二步**（延拓）：$\psi$ 在 $u\to\infty$ 时指数衰减，故上式右端积分在整个复平面上定义全纯函数；因此 $\xi$ 亚纯延拓到 $\mathbb C$，极点来自 $1/(s-1)$ 与 $-1/s$，即 $s=1,0$ 处的单极点。

    **第三步**（对称性）：把上式中的 $s$ 换成 $1-s$，积分部分与 $1/(s-1)-1/s$ 都不变，故 $\xi(s)=\xi(1-s)$。

    **结论**：延拓与对称性成立。$\square$

!!! abstract "定理 3.3（Zeta 的延拓、函数方程与零点）"
    $\zeta$ 可亚纯延拓到 $\mathbb C$，唯一奇点是 $s=1$ 处的单极点；对所有 $s$（在极点处按极限理解）有

    $$\zeta(s)=\pi^{s-1/2}\frac{\Gamma((1-s)/2)}{\Gamma(s/2)}\zeta(1-s).$$

    并且 $\zeta$ 在 $\operatorname{Re}s<0$ 内的零点恰为负偶数 $-2,-4,-6,\dots$。

??? note "证明"
    **要证**：延拓、函数方程与负半平面的零点。

    **已知**：定理 3.2；定理 1.2、定理 2.2；Euler 乘积与 $\operatorname{Re}s>1$ 时 $\zeta(s)\ne0$。

    **第一步**（延拓）：由 $\xi(s)=\pi^{-s/2}\Gamma(s/2)\zeta(s)$ 得 $\zeta(s)=\pi^{s/2}\xi(s)/\Gamma(s/2)$。$\xi$ 在 $s=0,1$ 有单极点，而 $1/\Gamma(s/2)$ 在 $s=0,-2,-4,\dots$ 有单零点，故 $s=0$ 处的极点被抵消，只剩 $s=1$ 处的单极点。

    **第二步**（函数方程）：由 $\xi(s)=\xi(1-s)$ 得

    $$\pi^{-s/2}\Gamma(s/2)\zeta(s)=\pi^{-(1-s)/2}\Gamma((1-s)/2)\zeta(1-s),$$

    解出 $\zeta(s)$ 即得函数方程。

    **第三步**（零点）：当 $\operatorname{Re}s<0$ 时 $\operatorname{Re}(1-s)>1$，故 $\zeta(1-s)\ne0$；$\Gamma((1-s)/2)$ 无零点，因此 $\zeta$ 的零点只能来自 $1/\Gamma(s/2)$ 的零点 $s=-2,-4,\dots$。

    **结论**：延拓、函数方程与零点结论成立。$\square$

## 4. 直线 $\operatorname{Re}s=1$ 附近的增长

证明素数定理时需要 $\zeta$ 在 $1$ 附近的信息：除 $s=1$ 处的极点外，它还能延拓到右半平面，且在虚部很大时增长很慢。

!!! abstract "定理 4.1（单极点附近的形式）"
    存在在 $\operatorname{Re}s>0$ 上全纯的函数 $H$，使

    $$\zeta(s)=\frac{1}{s-1}+H(s)\qquad(\operatorname{Re}s>0).$$

??? note "证明"
    **要证**：存在这样的全纯函数 $H$。

    **已知**：对 $\operatorname{Re}s>1$，$\zeta(s)=\sum_{n\ge1}n^{-s}$ 且 $\int_1^\infty x^{-s}dx=1/(s-1)$。

    **第一步**：对整数 $n\ge1$，令 $\delta_n(s)=\int_n^{n+1}(n^{-s}-x^{-s})\,dx$。由 $\int_1^N x^{-s}dx=\sum_{1\le n<N}\int_n^{n+1}x^{-s}dx$ 得

    $$\sum_{1\le n<N}n^{-s}-\int_1^N x^{-s}dx=\sum_{1\le n<N}\delta_n(s).$$

    **第二步**：由中值定理，$x\in[n,n+1]$ 时 $|n^{-s}-x^{-s}|\le|s|/n^{\sigma+1}$（$\sigma=\operatorname{Re}s$），故 $|\delta_n(s)|\le|s|/n^{\sigma+1}$。于是 $\sum_{n\ge1}\delta_n(s)$ 在任一紧含于 $\operatorname{Re}s>0$ 的集合上一致收敛，由 Weierstrass 定理定义 $\operatorname{Re}s>0$ 上的全纯函数 $H(s)=\sum_{n\ge1}\delta_n(s)$。

    **第三步**：在 $\operatorname{Re}s>1$ 上令 $N\to\infty$，得 $\zeta(s)=\frac{1}{s-1}+H(s)$；由唯一性，此式给出 $\zeta$ 在 $\operatorname{Re}s>0$ 上的亚纯延拓。

    **结论**：形式成立。$\square$

!!! abstract "定理 4.2（接近 $\operatorname{Re}s=1$ 的增长估计）"
    设 $s=\sigma+\mathrm i t$，$\sigma,t\in\mathbb R$。对每个 $0<\sigma_0\le1$ 与 $\varepsilon>0$，存在仅依赖 $\varepsilon,\sigma_0$ 的常数 $c_{\varepsilon,\sigma_0}>0$ 使：若 $\sigma\ge\sigma_0$ 且 $|t|\ge1$，则

    $$|\zeta(s)|\le c_{\varepsilon,\sigma_0}|t|^{1-\sigma_0+\varepsilon};$$

    又存在仅依赖 $\varepsilon$ 的 $c_\varepsilon>0$，使当 $\sigma\ge1$ 且 $|t|\ge1$ 时有

    $$|\zeta'(s)|\le c_\varepsilon|t|^{\varepsilon}.$$

??? note "证明"
    **要证**：上述两个估计。

    **已知**：$\delta_n(s)=\int_n^{n+1}(n^{-s}-x^{-s})\,dx$ 满足 $|\delta_n(s)|\le|s|/n^{\sigma+1}$ 与 $|\delta_n(s)|\le2/n^\sigma$；定理 4.1。

    **第一步**（插值）：不妨设 $\varepsilon<\sigma_0$，否则先对更小的 $\varepsilon$ 证明再放宽。对 $0\le\delta\le1$，由两个估计得

    $$|\delta_n(s)|\le\left(\frac{|s|}{n^{\sigma_0+1}}\right)^\delta\left(\frac{2}{n^{\sigma_0}}\right)^{1-\delta}\le\frac{2|s|^\delta}{n^{\sigma_0+\delta}}.$$

    取 $\delta=1-\sigma_0+\varepsilon$。若 $\sigma_0\le\sigma\le2$，则 $|s|\le3|t|$，故 $\sum_n|\delta_n(s)|\le2|s|^\delta\sum_n n^{-1-\varepsilon}\le C_{\varepsilon,\sigma_0}|t|^\delta$；又 $|1/(s-1)|\le1$，由定理 4.1 得第一式。若 $\sigma>2$，则 $|\zeta(s)|\le1+\int_1^\infty x^{-\sigma}dx\le2\le2|t|^{1-\sigma_0+\varepsilon}$。

    **第二步**（导数）：对 $\sigma\ge1$、$|t|\ge1$，不妨设 $\varepsilon<1$，取 $r=\varepsilon/2$。在圆周 $|z-s|=r$ 上 $\operatorname{Re}z\ge1-r$，且 $|\operatorname{Im}z|$ 与 $|t|$ 同阶；由第一式（取 $\sigma_0=1-r$，$\varepsilon$ 换成 $\varepsilon/2$）与 $\zeta$ 在紧集上的有界性得 $|\zeta(z)|\le C_\varepsilon|t|^\varepsilon$。由 Cauchy 积分公式 $|\zeta'(s)|\le r^{-1}\max_{|z-s|=r}|\zeta(z)|$ 得第二式。

    **结论**：两个估计成立。$\square$

## 例题

!!! example "例 5.1"
    用函数方程计算 $\zeta(0)$。

??? note "解答"
    由定理 3.3，$\zeta(s)=\pi^{s-1/2}\Gamma((1-s)/2)\Gamma(s/2)^{-1}\zeta(1-s)$。当 $s\to0$ 时，$\pi^{s-1/2}\Gamma((1-s)/2)\to\pi^{-1/2}\Gamma(1/2)=1$，$1/\Gamma(s/2)\sim s/2$，而由定理 4.1，$\zeta(1-s)\sim-1/s$。乘积极限为 $(s/2)(-1/s)=-1/2$，故 $\zeta(0)=-1/2$。

!!! example "例 5.2"
    用 $1/\Gamma$ 的乘积公式证明 $\Gamma'(1)=-\gamma$。

??? note "解答"
    由定理 2.3，对充分小的 $s\ne0$ 取对数并逐项展开，得

    $$\log\frac{1}{\Gamma(s)}=\log s+\gamma s+\sum_{n=1}^\infty\left[\log\left(1+\frac{s}{n}\right)-\frac{s}{n}\right]=\log s+\gamma s+O(s^2).$$

    故 $1/\Gamma(s)=s(1+\gamma s+O(s^2))$，即 $\Gamma(s)=1/s-\gamma+O(s)$。于是

    $$\Gamma'(1)=\lim_{s\to0}\frac{\Gamma(1+s)-\Gamma(1)}{s}=\lim_{s\to0}\frac{s\Gamma(s)-1}{s}=-\gamma.$$

## 习题

1. 对 $t\in\mathbb R$，用反射公式证明 $\left|\Gamma(1/2+\mathrm i t)\right|^2=\pi/\cosh(\pi t)$。
2. 用定理 4.1 说明 $\zeta$ 在 $s=1$ 处的残数为 $1$。

??? note "习题答案"
    **1.** 取 $s=1/2+\mathrm i t$，则 $\sin\pi s=\sin(\pi/2+\mathrm i\pi t)=\cos(\mathrm i\pi t)=\cosh\pi t$。由反射公式得 $\Gamma(1/2+\mathrm i t)\Gamma(1/2-\mathrm i t)=\pi/\cosh\pi t$；又由积分表示，$\overline{\Gamma(1/2+\mathrm i t)}=\Gamma(1/2-\mathrm i t)$，故左边为 $|\Gamma(1/2+\mathrm i t)|^2$。

    **2.** 由定理 4.1，$\zeta(s)-1/(s-1)=H(s)$ 在 $s=1$ 附近全纯，故 $\lim_{s\to1}(s-1)\zeta(s)=1$，即残数为 $1$。

## 相关页面

- 先修：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[整函数的增长、Jensen 公式与 Hadamard 分解](entire-growth.md)
- 后续：[Zeta 函数的零点与素数定理](prime-number-theorem.md)、[椭圆函数与 Theta 函数](elliptic-theta.md)
- 对照：[Fourier 变换与 Paley–Wiener 定理](fourier-transform.md)、[调和函数与多复变](harmonic.md)
- 返回：[复变函数目录](index.md)
