# Gamma 函数与 Riemann Zeta 函数

Gamma 函数是阶乘的连续推广，它的倒数 $1/\Gamma$ 是零点为全部非正整数、阶为 $1$ 的最简整函数；Riemann zeta 函数则由 Euler 乘积与 theta 函数的变换律获得亚纯开拓与函数方程。本页用积分表示、无穷乘积与 theta 积分三种工具刻画这两个函数，并证明 $1/\Gamma$ 的乘积公式以及 $\zeta$ 亚纯开拓、函数方程和在直线 $\operatorname{Re}s=1$ 附近的增长估计。

!!! tip "前置与后续"
    前置：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[Taylor 展开、辐角原理与最大模](taylor.md)、[Laurent 展开与残数定理](laurent-residue.md)、[整函数的增长、Jensen 公式与 Hadamard 分解](entire-growth.md)。后续：[Zeta 函数的零点与素数定理](prime-number-theorem.md) 用本页的 $\zeta$ 增长估计与无零点性质；[椭圆函数与 Theta 函数](elliptic-theta.md) 进一步研究 theta 函数的模变换。相关：[Fourier 变换与 Paley–Wiener 定理](fourier-transform.md)中的 Poisson 求和给出 theta 变换律。

## 1. Gamma 函数：积分表示与亚纯开拓

阶乘 $n!$ 可以写成积分 $\int_0^\infty e^{-t}t^n\,dt$，把 $n$ 换成复变量 $s$ 就得到 Gamma 函数。先在一个半平面内用收敛的积分定义它，再利用函数方程把它越过极点延拓到整个复平面。

!!! abstract "定义 1.1（Gamma 函数）"
    对 $\operatorname{Re}s>0$，定义

    $$\Gamma(s)=\int_0^\infty e^{-t}t^{s-1}\,dt.$$

!!! abstract "定理 1.1（积分表示与函数方程）"
    (i) $\Gamma$ 在 $\operatorname{Re}s>0$ 上全纯；(ii) 对 $\operatorname{Re}s>0$ 有 $\Gamma(s+1)=s\Gamma(s)$，从而 $\Gamma(n+1)=n!$。

??? note "证明"
    **要证**：上述全纯性与函数方程。
    **已知**：$t^{s-1}=e^{(s-1)\log t}$；对 $0<\delta<M$，积分在条带 $\delta\le\operatorname{Re}s\le M$ 上被可积函数控制。
    **第一步**：在条带 $\delta\le\operatorname{Re}s\le M$ 上，$|e^{-t}t^{s-1}|\le e^{-t}(t^{\delta-1}+t^{M-1})$，右端在 $(0,\infty)$ 上可积，故截断积分一致收敛；由 Weierstrass 定理，$\Gamma$ 在此条带内全纯。
    **第二步**：在有限区间 $[\varepsilon,1/\varepsilon]$ 上分部积分，

    $$\int_\varepsilon^{1/\varepsilon}\frac{d}{dt}\left(e^{-t}t^s\right)dt=-\int_\varepsilon^{1/\varepsilon}e^{-t}t^s\,dt+s\int_\varepsilon^{1/\varepsilon}e^{-t}t^{s-1}\,dt.$$

    令 $\varepsilon\to0$，左端由 $e^{-t}t^s$ 在 $0$ 与 $\infty$ 处为零而消失，得 $\Gamma(s+1)=s\Gamma(s)$。又 $\Gamma(1)=\int_0^\infty e^{-t}dt=1$，归纳得 $\Gamma(n+1)=n!$。
    **结论**：两条结论均成立。$\square$

!!! abstract "定理 1.2（亚纯开拓与极点）"
    $\Gamma$ 可亚纯开拓到整个复平面，其唯一奇点是 $s=0,-1,-2,\dots$ 处的单极点，且

    $$\operatorname*{Res}_{s=-n}\Gamma(s)=\frac{(-1)^n}{n!}\qquad(n=0,1,2,\dots).$$

??? note "证明"
    **要证**：$\Gamma$ 可亚纯开拓到 $\mathbb C$，极点与残数如所述。
    **已知**：定理 1.1 的函数方程；亚纯开拓的唯一性。
    **第一步**：在 $\operatorname{Re}s>-1$ 上定义 $F_1(s)=\Gamma(s+1)/s$。它在该半平面亚纯，唯一可能的极点是 $s=0$；因 $\Gamma(1)=1$，$s=0$ 确为单极点且残数为 $1$。在 $\operatorname{Re}s>0$ 上 $F_1=\Gamma$，故 $F_1$ 是 $\Gamma$ 的开拓。
    **第二步**：对整数 $m\ge1$，在 $\operatorname{Re}s>-m$ 上定义

    $$F_m(s)=\frac{\Gamma(s+m)}{(s+m-1)(s+m-2)\cdots s}.$$

    它与 $\Gamma$ 在 $\operatorname{Re}s>0$ 上一致，故给出到 $\operatorname{Re}s>-m$ 的亚纯开拓；由唯一性，各 $F_m$ 在公共定义域上重合，得到整个复平面上的亚纯函数，仍记作 $\Gamma$。
    **第三步**：$F_m$ 的极点只在 $s=0,-1,\dots,-m+1$。在 $s=-n$（$0\le n<m$）处，分母的简单零点贡献残数 $\Gamma(m-n)/\bigl((-1)^nn!(m-1-n)!\bigr)=(-1)^n/n!$。
    **结论**：$\Gamma$ 的亚纯开拓与残数公式成立。$\square$

## 2. Gamma 的对称性与倒数

函数方程只描述平移，而反射公式 $\Gamma(s)\Gamma(1-s)=\pi/\sin\pi s$ 描述关于 $\operatorname{Re}s=1/2$ 的对称性。它同时给出 $1/\Gamma$ 的整函数性质，而后者又由 Hadamard 分解得到无穷乘积。

!!! abstract "定理 2.1（反射公式）"
    对一切 $s\in\mathbb C$，

    $$\Gamma(s)\Gamma(1-s)=\frac{\pi}{\sin\pi s}.$$

    特别地，$\Gamma(1/2)=\sqrt{\pi}$。

??? note "证明"
    **要证**：反射公式。
    **已知**：$\Gamma$ 在 $\operatorname{Re}s>0$ 的积分表示；对 $0<a<1$，$\int_0^\infty v^{a-1}/(1+v)\,dv=\pi/\sin\pi a$（作代换 $v=e^x$ 后用围道积分）。
    **第一步**：设 $0<s<1$。由 $\Gamma(1-s)=\int_0^\infty e^{-u}u^{-s}du$，令 $u=vt$ 得 $\Gamma(1-s)=t\int_0^\infty e^{-vt}(vt)^{-s}dv$，故

    $$\Gamma(s)\Gamma(1-s)=\int_0^\infty e^{-t}t^{s-1}\left(t\int_0^\infty e^{-vt}(vt)^{-s}dv\right)dt=\int_0^\infty\int_0^\infty e^{-t(1+v)}v^{-s}\,dv\,dt=\int_0^\infty\frac{v^{-s}}{1+v}\,dv.$$

    由已知公式，右端等于 $\pi/\sin\pi(1-s)=\pi/\sin\pi s$。
    **第二步**：两边都是 $\mathbb C$ 上的亚纯函数，在带形 $0<\operatorname{Re}s<1$ 上相等；由亚纯开拓的唯一性，公式在整个复平面上成立。
    **第三步**：令 $s=1/2$，由 $\Gamma(1/2)>0$ 得 $\Gamma(1/2)^2=\pi$，故 $\Gamma(1/2)=\sqrt\pi$。
    **结论**：反射公式与特殊值成立。$\square$

!!! abstract "定理 2.2（$1/\Gamma$ 的整函数表示与乘积公式）"
    (i) $1/\Gamma(s)$ 是整函数，其零点恰为 $s=0,-1,-2,\dots$，且都是单零点；(ii) $1/\Gamma$ 的阶为 $1$；(iii) 记 Euler 常数 $\gamma=\lim_{N\to\infty}\left(\sum_{n=1}^N\frac1n-\log N\right)$，则

    $$\frac{1}{\Gamma(s)}=e^{\gamma s}\prod_{n=1}^{\infty}\left(1+\frac{s}{n}\right)e^{-s/n}\qquad(s\in\mathbb C).$$

??? note "证明"
    **要证**：$1/\Gamma$ 的整函数性、阶与乘积公式。
    **已知**：定理 2.1 与定理 1.1；定理 1.2；Hadamard 分解定理（见 [整函数的增长、Jensen 公式与 Hadamard 分解](entire-growth.md)）。
    **第一步**：由反射公式 $\frac{1}{\Gamma(s)}=\Gamma(1-s)\frac{\sin\pi s}{\pi}$。$\Gamma(1-s)$ 的单极点在 $s=1,2,\dots$，恰被 $\sin\pi s$ 的单零点抵消；而 $\sin\pi s$ 在 $s=0,-1,-2,\dots$ 的单零点不再被抵消，故 $1/\Gamma$ 是整函数，零点恰为 $0,-1,-2,\dots$。
    **第二步**：由积分表示与 $|\sin\pi s|\le e^{\pi|s|}$ 可得 $|1/\Gamma(s)|\le c_1e^{c_2|s|\log|s|}$，故 $1/\Gamma$ 的阶不超过 $1$；它在每个负整数和 $0$ 处有单零点；若阶小于 $1$，则由[整函数的增长、Jensen 公式与 Hadamard 分解](entire-growth.md)中的零点密度估计有 $n_{1/\Gamma}(r)\le Cr^\rho$（$\rho<1$），与 $n_{1/\Gamma}(r)=r+O(1)$ 矛盾，故阶恰为 $1$。
    **第三步**：对阶为 $1$ 的整函数 $1/\Gamma$ 用 Hadamard 分解（$k=1$，典型因子 $E_2(w)=(1-w)e^w$），零点为 $0,-1,-2,\dots$，得

    $$\frac{1}{\Gamma(s)}=e^{As+B}s\prod_{n=1}^{\infty}E_2\!\left(-\frac{s}{n}\right)=e^{As+B}s\prod_{n=1}^{\infty}\left(1+\frac{s}{n}\right)e^{-s/n}.$$

    由 $\lim_{s\to0}s\Gamma(s)=1$ 得 $1/\Gamma(s)\sim s$，故 $e^B=1$；令 $s=1$ 并利用 $\Gamma(1)=1$，得 $e^{-A}=\prod_{n=1}^{\infty}(1+1/n)e^{-1/n}=e^{-\gamma}$，故 $A=\gamma$。
    **结论**：三条结论成立。$\square$

## 3. Theta 函数与 Zeta 的亚纯开拓

对 $\operatorname{Re}s>1$，$\zeta(s)=\sum_{n\ge1}n^{-s}$ 绝对收敛；要把它延拓到左半平面，关键是 theta 函数的变换律与一个积分表示。

!!! abstract "定义 3.1（Euler 乘积与 Theta 函数）"
    (i) 对 $\operatorname{Re}s>1$，定义 $\zeta(s)=\sum_{n=1}^{\infty}n^{-s}$，并有 Euler 乘积 $\zeta(s)=\prod_p(1-p^{-s})^{-1}$；(ii) 对 $u>0$，令 $\vartheta(u)=\sum_{n\in\mathbb Z}e^{-\pi n^2u}$，由 Poisson 求和得 $\vartheta(u)=u^{-1/2}\vartheta(1/u)$。

!!! abstract "定理 3.1（Zeta 的 theta 积分表示）"
    对 $\operatorname{Re}s>1$，

    $$\pi^{-s/2}\Gamma\!\left(\frac{s}{2}\right)\zeta(s)=\frac12\int_0^\infty u^{(s/2)-1}[\vartheta(u)-1]\,du.$$

??? note "证明"
    **要证**：上述积分等式。
    **已知**：定义 3.1；对 $n\ge1$ 与 $\operatorname{Re}s>1$，作代换 $t=\pi n^2u$ 得 $\int_0^\infty e^{-\pi n^2u}u^{s/2-1}du=\pi^{-s/2}\Gamma(s/2)n^{-s}$；$\vartheta$ 的增长与衰减保证可逐项积分。
    **第一步**：由 $(\vartheta(u)-1)/2=\sum_{n\ge1}e^{-\pi n^2u}$，逐项积分得

    $$\frac12\int_0^\infty u^{(s/2)-1}[\vartheta(u)-1]\,du=\sum_{n=1}^{\infty}\int_0^\infty u^{s/2-1}e^{-\pi n^2u}\,du.$$

    **第二步**：代入上述代换，右端成为 $\pi^{-s/2}\Gamma(s/2)\sum_{n\ge1}n^{-s}=\pi^{-s/2}\Gamma(s/2)\zeta(s)$。
    **结论**：积分表示成立。$\square$

!!! abstract "定理 3.2（Xi 函数的延拓与对称性）"
    对 $\operatorname{Re}s>1$ 定义 $\xi(s)=\pi^{-s/2}\Gamma(s/2)\zeta(s)$。则 $\xi$ 可亚纯延拓到整个复平面，其唯一奇点是 $s=0$ 与 $s=1$ 处的单极点，且

    $$\xi(s)=\xi(1-s)\qquad(s\in\mathbb C).$$

??? note "证明"
    **要证**：$\xi$ 的亚纯延拓与对称性。
    **已知**：定理 3.1；$\vartheta(u)=u^{-1/2}\vartheta(1/u)$；$\psi(u)=[\vartheta(u)-1]/2$ 在 $u\to\infty$ 时指数衰减。
    **第一步**：令 $\psi(u)=[\vartheta(u)-1]/2$。theta 变换律给出 $\psi(u)=u^{-1/2}\psi(1/u)+1/(2u^{1/2})-1/2$。把定理 3.1 的右端拆成 $\int_0^1+\int_1^\infty$，对 $\int_0^1$ 用此关系并作代换 $u\mapsto1/u$，整理得（$\operatorname{Re}s>1$）

    $$\xi(s)=\frac{1}{s-1}-\frac{1}{s}+\int_1^\infty\left(u^{-s/2-1/2}+u^{s/2-1}\right)\psi(u)\,du.$$

    **第二步**：因 $\psi$ 在 $u\to\infty$ 时指数衰减，上式右端积分在整个复平面上定义全纯函数；故 $\xi$ 可延拓为 $\mathbb C$ 上的亚纯函数，极点在 $s=0,1$，且由两项 $1/(s-1)-1/(s)$ 均为单极点。
    **第三步**：把上式中的 $s$ 换成 $1-s$，积分部分与 $\frac1{s-1}-\frac1s$ 都不变，故 $\xi(s)=\xi(1-s)$。
    **结论**：定理成立。$\square$

!!! abstract "定理 3.3（Zeta 的延拓、函数方程与零点）"
    $\zeta$ 可亚纯延拓到 $\mathbb C$，唯一奇点是 $s=1$ 处的单极点；对所有 $s$（在极点处按极限理解）有函数方程

    $$\zeta(s)=\pi^{s-1/2}\frac{\Gamma((1-s)/2)}{\Gamma(s/2)}\zeta(1-s).$$

    并且 $\zeta$ 在 $\operatorname{Re}s<0$ 内的零点恰为负偶数 $-2,-4,-6,\dots$。

??? note "证明"
    **要证**：延拓、函数方程与负半平面的零点。
    **已知**：定理 3.2；$\Gamma$ 的极点与 $1/\Gamma$ 的零点（定理 1.2、定理 2.2）。
    **第一步**：由 $\xi(s)=\pi^{-s/2}\Gamma(s/2)\zeta(s)$ 得 $\zeta(s)=\pi^{s/2}\xi(s)/\Gamma(s/2)$。$\xi$ 在 $s=0,1$ 有单极点；$1/\Gamma(s/2)$ 在 $s=0,-2,-4,\dots$ 有单零点，故 $s=0$ 处的极点被抵消，只剩 $s=1$ 处的单极点。
    **第二步**：把 $\xi(s)=\xi(1-s)$ 写成 $\pi^{-s/2}\Gamma(s/2)\zeta(s)=\pi^{-(1-s)/2}\Gamma((1-s)/2)\zeta(1-s)$，解出 $\zeta(s)$ 即得函数方程。
    **第三步**：当 $\operatorname{Re}s<0$ 时，$\operatorname{Re}(1-s)>1$，故 $\zeta(1-s)\ne0$；$\Gamma((1-s)/2)$ 无零点；$\zeta$ 的零点只能来自 $1/\Gamma(s/2)$ 的零点 $s=-2,-4,\dots$。
    **结论**：延拓、函数方程与零点结论成立。$\square$

## 4. 直线 $\operatorname{Re}s=1$ 附近的增长

在证明素数定理时，需要 $\zeta$ 在 $1$ 附近的信息：除 $s=1$ 处的极点外，它还能延拓到右半平面，而且在 $t$ 很大时增长很慢。

!!! abstract "定理 4.1（单极点附近的形式）"
    在 $\operatorname{Re}s>0$ 上有

    $$\zeta(s)=\frac{1}{s-1}+H(s),$$

    其中 $H$ 在 $\operatorname{Re}s>0$ 上全纯。

??? note "证明"
    **要证**：存在这样的全纯函数 $H$。
    **已知**：对 $\operatorname{Re}s>1$，$\zeta(s)=\sum_{n\ge1}n^{-s}$、$\int_1^\infty x^{-s}dx=1/(s-1)$。
    **第一步**：对整数 $N>1$，令 $\delta_n(s)=\int_n^{n+1}(n^{-s}-x^{-s})dx$。由 $\int_1^N x^{-s}dx=\sum_{1\le n<N}\int_n^{n+1}x^{-s}dx$，得

    $$\sum_{1\le n<N}n^{-s}-\int_1^N x^{-s}\,dx=\sum_{1\le n<N}\delta_n(s).$$

    **第二步**：由中值定理，$|n^{-s}-x^{-s}|\le|s|/n^{\sigma+1}$（$x\in[n,n+1]$），故 $|\delta_n(s)|\le|s|/n^{\sigma+1}$。于是 $\sum_{n\ge1}\delta_n(s)$ 在任一紧含于 $\operatorname{Re}s>0$ 的集合上一致收敛，定义全纯函数 $H$。
    **第三步**：令 $N\to\infty$，得 $\zeta(s)=1/(s-1)+H(s)$。
    **结论**：形式成立。$\square$

!!! abstract "定理 4.2（接近 $\operatorname{Re}s=1$ 的增长估计）"
    设 $s=\sigma+it$。对每个 $0\le\sigma_0\le1$ 与 $\varepsilon>0$，存在 $c_\varepsilon>0$ 使：若 $\sigma\ge\sigma_0$ 且 $|t|\ge1$，则

    $$|\zeta(s)|\le c_\varepsilon|t|^{1-\sigma_0+\varepsilon};$$

    若 $\sigma\ge1$ 且 $|t|\ge1$，则 $|\zeta'(s)|\le c_\varepsilon|t|^{\varepsilon}$。

??? note "证明"
    **要证**：上述两个估计。
    **已知**：定理 4.1 中的 $\delta_n$ 估计 $|\delta_n(s)|\le|s|/n^{\sigma+1}$，以及直接估计 $|\delta_n(s)|\le2/n^\sigma$。
    **第一步**：由两个估计的插值，对 $0\le\delta\le1$ 有 $|\delta_n(s)|\le(|s|/n^{\sigma_0+1})^\delta(2/n^{\sigma_0})^{1-\delta}\le2|s|^\delta/n^{\sigma_0+\delta}$。取 $\delta=1-\sigma_0+\varepsilon$，则 $\sum_n|\delta_n(s)|$ 被 $2|s|^\delta\sum_n n^{-1-\varepsilon}$ 控制，从而得第一式。
    **第二步**：对 $\sigma\ge1$ 与 $|t|\ge1$，把第一式用于以 $s$ 为圆心、半径 $\varepsilon$ 的圆周（取 $\sigma_0=1-\varepsilon$），由 Cauchy 积分公式 $|\zeta'(s)|\le r^{-1}\max_{|z-s|=r}|\zeta(z)|$ 得 $|\zeta'(s)|\le C_\varepsilon|t|^{2\varepsilon}$；把 $2\varepsilon$ 换成 $\varepsilon$ 即得第二式。
    **结论**：两个估计成立。$\square$

## 例题

!!! example "例 5.1"
    用积分表示计算 $\Gamma(1/2)$。

??? note "解答"
    由定义 $\Gamma(1/2)=\int_0^\infty t^{-1/2}e^{-t}\,dt$。令 $t=u^2$，则 $dt=2u\,du$，$t^{-1/2}=1/u$，故

    $$\Gamma(1/2)=2\int_0^\infty e^{-u^2}\,du=2\cdot\frac{\sqrt\pi}{2}=\sqrt\pi.$$

!!! example "例 5.2"
    用函数方程计算 $\zeta(0)$。

??? note "解答"
    由定理 3.3，$\zeta(s)=\pi^{s-1/2}\Gamma((1-s)/2)\Gamma(s/2)^{-1}\zeta(1-s)$。当 $s\to0$ 时，$\pi^{s-1/2}\Gamma((1-s)/2)\to\pi^{-1/2}\Gamma(1/2)=1$，$1/\Gamma(s/2)\sim s/2$，而由定理 4.1，$\zeta(1-s)\sim 1/(1-s-1)=-1/s$。乘积极限为 $(s/2)(-1/s)=-1/2$，故 $\zeta(0)=-1/2$。

!!! example "例 5.3"
    用 $1/\Gamma$ 的乘积公式证明 $\Gamma'(1)=-\gamma$。

??? note "解答"
    由定理 2.2 的乘积公式，$\log(1/\Gamma(s))=\gamma s+\sum_{n=1}^\infty[\log(1+s/n)-s/n]$（$|s|$ 充分小），在 $s=0$ 附近 $1/\Gamma(s)=s(1+\gamma s+O(s^2))$。于是 $\Gamma(s)=1/s-\gamma+O(s)$，故 $1/\Gamma(s)$ 的展开中一次项系数为 $\gamma$。由 $\Gamma(s+1)=s\Gamma(s)$ 得 $\Gamma'(1)=\lim_{s\to0}\frac{s\Gamma(s)-1}{s}=\lim_{s\to0}\frac{1-\gamma s+O(s^2)-1}{s}=-\gamma$。

## 习题

1. 用 $\Gamma$ 的积分表示计算 $\Gamma(3/2)$ 与 $\Gamma(5/2)$。
2. 用反射公式证明 $|\Gamma(1/2+it)|^2=\pi/\cosh(\pi t)$。
3. 用定理 4.1 说明 $\zeta$ 在 $s=1$ 处的残数为 $1$。

??? note "习题答案"
    **1.** $\Gamma(3/2)=\frac12\Gamma(1/2)=\frac{\sqrt\pi}{2}$；$\Gamma(5/2)=\frac32\Gamma(3/2)=\frac{3\sqrt\pi}{4}$。
    **2.** 由反射公式取 $s=1/2+it$，$\Gamma(1/2+it)\Gamma(1/2-it)=\pi/\sin(\pi/2+i\pi t)=\pi/\cos(i\pi t)=\pi/\cosh(\pi t)$。又 $\overline{\Gamma(1/2+it)}=\Gamma(1/2-it)$（积分表示在实参数下取共轭，再由唯一性定理），故左边等于 $|\Gamma(1/2+it)|^2$。
    **3.** 由定理 4.1，$\zeta(s)-1/(s-1)=H(s)$ 在 $s=1$ 附近全纯，故 $\lim_{s\to1}(s-1)\zeta(s)=\lim_{s\to1}[1+(s-1)H(s)]=1$，即残数为 $1$。

## 相关页面

- 先修：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[Taylor 展开、辐角原理与最大模](taylor.md)、[Laurent 展开与残数定理](laurent-residue.md)、[整函数的增长、Jensen 公式与 Hadamard 分解](entire-growth.md)
- 后续：[Zeta 函数的零点与素数定理](prime-number-theorem.md)、[椭圆函数与 Theta 函数](elliptic-theta.md)
- 对照：[Fourier 变换与 Paley–Wiener 定理](fourier-transform.md)、[调和函数与多复变](harmonic.md)
- 目录：[复变函数目录](index.md)
