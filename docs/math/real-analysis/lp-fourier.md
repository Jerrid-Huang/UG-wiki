# L^p 空间与 Fourier 变换

「平均意义下」的收敛需要一个完备空间来安置极限，而平均的度量方式是积分：$\|f\|_p=\big(\int|f|^{p}\big)^{1/p}$。本页先定义 $L^{p}$ 空间，用 Hölder 与 Minkowski 不等式证明它是赋范空间，再用 Riesz–Fischer 定理证明完备；有了完备性，最后把 $L^{1}$ 上的 Fourier 变换延拓成 $L^{2}$ 上的等距满射，即 Plancherel 定理。

!!! tip "前置与后续"
    - 前置：[测度与积分](measure-integral.md) 的可测函数、积分、单调/控制收敛定理与 Fubini 定理（本页证明反复使用），以及 [函数列与度量空间](lebl-function-sequences.md) 的 Cauchy 列与完备性。
    - 后续：[积分变换方法与 Green 函数](../math-physics/integral-transform.md) 的 $\omega$ 约定 Fourier 变换与反演（按 $\xi=\omega/(2\pi)$ 换算），以及 [Fourier 级数与偏微分方程](../ode/ode-fourier-pde.md) 的离散正交展开。
    
## 1. L^p 空间与范数

积分只看见函数在零测集以外的值，因此「$f=0$」在 $L^{p}$ 中必须理解为「几乎处处为零」，否则会出现范数为零而函数并不恒为零的矛盾。把几乎处处相等的函数粘成同一个等价类，范数公理才能成立。

!!! abstract "定义 1.1（$L^{p}$ 空间与本质上界）"
    设 $(X,\mathcal{M},\mu)$ 为测度空间，$1\le p<\infty$。对可测函数 $f$ 令
    
    $$\|f\|_p=\Big(\int_X|f|^{p}\,d\mu\Big)^{1/p};$$
    
    $L^{p}(\mu)$ 是满足 $\|f\|_p<\infty$ 的可测函数全体，并把几乎处处相等的函数视为同一元素。对 $p=\infty$，令
    
    $$\|f\|_\infty=\inf\{M\ge0:\mu(\{|f|>M\})=0\},$$
    
    称 $\|f\|_\infty$ 为 $f$ 的**本质上界**（essential supremum），$L^{\infty}(\mu)$ 为满足 $\|f\|_\infty<\infty$ 的可测函数全体（仍按几乎处处相等取等价类）。
    
!!! abstract "命题 1.1（Chebyshev 不等式）"
    设 $1\le p<\infty$，$f\in L^{p}(\mu)$。则对每个 $\lambda>0$ 有 $\mu(\{|f|>\lambda\})\le\lambda^{-p}\|f\|_p^{p}$。
    
??? note "证明"
    **要证**：$f$ 的分布函数被 $L^{p}$ 范数控制。
    
    **第一步（只在坏集上积分）**：由积分的单调性（[测度与积分](measure-integral.md) 的定义 3.2），$\|f\|_p^{p}=\int_X|f|^{p}\,d\mu\ge\int_{\{|f|>\lambda\}}|f|^{p}\,d\mu\ge\lambda^{p}\mu(\{|f|>\lambda\})$。
    
    **第二步（移项）**：两边除以 $\lambda^{p}>0$ 即得。
    
    **结论**：$L^{p}$ 中的小范数蕴含分布函数的小尾巴，这是 $L^{p}$ 收敛到依测度收敛的桥梁。$\square$
    
## 2. Hölder 与 Minkowski 不等式

两个函数的乘积能否积分，取决于它们分别落在哪两个 $L^{p}$ 中；和的范数是否受控，取决于范数是否满足三角不等式。这两个问题分别由 Hölder 与 Minkowski 不等式回答，源头都是 Young 不等式。

!!! abstract "引理 2.1（Young 不等式）"
    设 $1<p<\infty$、$1/p+1/q=1$，$a,b\ge0$。则 $ab\le\dfrac{a^{p}}{p}+\dfrac{b^{q}}{q}$，等号当且仅当 $a^{p}=b^{q}$。
    
??? note "证明"
    **要证**：乘积被两个幂次之和控制。
    
    **第一步（退化情形）**：若 $a=0$ 或 $b=0$，两边都为 $0$；以下设 $a,b>0$。取 $t=1/p$、$u=a^{p}$、$v=b^{q}$，由 $\ln$ 在 $(0,\infty)$ 上的严格凹性 $\ln(tu+(1-t)v)\ge t\ln u+(1-t)\ln v$ 得
    
    $$\ln\Big(\frac{a^{p}}{p}+\frac{b^{q}}{q}\Big)\ge\frac1p\ln a^{p}+\frac1q\ln b^{q}=\ln(ab).$$
    
    **第二步（取指数）**：$\exp$ 单调递增，故 $ab\le a^{p}/p+b^{q}/q$；凹性严格且 $u\ne v$ 时取严格不等号，故等号只在 $a^{p}=b^{q}$ 时成立。
    
    **结论**：Young 不等式成立，它是 Hölder 证明中「逐点估计再积分」的一步。$\square$
    
!!! abstract "定理 2.1（Hölder 不等式）"
    设 $1\le p,q\le\infty$，$1/p+1/q=1$（约定 $1/\infty=0$，并称 $q$ 为 $p$ 的**共轭指数**（conjugate exponent））。若 $f\in L^{p}(\mu)$、$g\in L^{q}(\mu)$，则 $fg\in L^{1}(\mu)$ 且 $\|fg\|_1\le\|f\|_p\|g\|_q$。
    
??? note "证明"
    **要证**：$\int|fg|\,d\mu\le\|f\|_p\|g\|_q$。
    
    **已知**：引理 2.1（Young）；积分的线性与单调性（[测度与积分](measure-integral.md) 的定义 3.2）；$q=\infty$ 时 $|fg|\le\|g\|_\infty|f|$ 几乎处处成立（本质上界的定义）。
    
    **第一步（$p=1$ 或 $q=1$）**：若 $p=1$（此时 $q=\infty$），由本质上界的定义得 $|fg|\le\|g\|_\infty|f|$ 几乎处处，积分即得 $\|fg\|_1\le\|f\|_1\|g\|_\infty$；若 $q=1$，交换 $f,g$ 的角色同样成立。
    
    **第二步（归一化）**：设 $1<p<\infty$、$\|f\|_p=\|g\|_q=1$。对每点取 $a=|f(x)|$、$b=|g(x)|$ 用引理 2.1 并积分，得
    
    $$\int|fg|\,d\mu\le\frac1p\int|f|^{p}\,d\mu+\frac1q\int|g|^{q}\,d\mu=\frac1p+\frac1q=1.$$
    
    **第三步（齐次性还原）**：若 $\|f\|_p$ 或 $\|g\|_q$ 为零则 $fg=0$ 几乎处处；否则对 $f/\|f\|_p$、$g/\|g\|_q$ 用第二步，再乘回即得一般形式。
    
    **结论**：Hölder 不等式成立；$p=q=2$ 时即 Cauchy–Schwarz 不等式。$\square$
    
!!! abstract "定理 2.2（Minkowski 不等式）"
    设 $1\le p\le\infty$，$f,g\in L^{p}(\mu)$。则 $f+g\in L^{p}(\mu)$ 且 $\|f+g\|_p\le\|f\|_p+\|g\|_p$。
    
??? note "证明"
    **要证**：三角不等式及 $L^{p}$ 对加法封闭。
    
    **已知**：定理 2.1（Hölder，共轭指数 $q=p/(p-1)$）；$\|\cdot\|_p$ 的齐次性与 $\|f\|_p=0\iff f=0$ 几乎处处；积分的单调性（[测度与积分](measure-integral.md) 的定义 3.2）。
    
    **第一步（$p=1$ 与 $p=\infty$）**：$p=1$ 时由逐点不等式 $|f+g|\le|f|+|g|$ 积分即得；$p=\infty$ 时几乎处处取本质上界即得。以下设 $1<p<\infty$。
    
    **第二步（拆成两项）**：由凸性 $|f+g|^{p}\le2^{p-1}(|f|^{p}+|g|^{p})$ 知 $f+g\in L^{p}$，且
    
    $$\int|f+g|^{p}\,d\mu\le\int|f||f+g|^{p-1}\,d\mu+\int|g||f+g|^{p-1}\,d\mu.$$
    
    **第三步（用 Hölder 并约去公因子）**：$|f+g|^{p-1}\in L^{q}$，其 $L^{q}$ 范数为 $\big(\int|f+g|^{p}\big)^{1/q}$，故右端不超过 $(\|f\|_p+\|g\|_p)\big(\int|f+g|^{p}\big)^{1/q}$；若 $\int|f+g|^{p}=0$ 则左端为 $0$，否则两边除以 $\big(\int|f+g|^{p}\big)^{1/q}$，用 $1-1/q=1/p$ 得 $\|f+g\|_p\le\|f\|_p+\|g\|_p$。
    
    **结论**：三角不等式成立；结合齐次性与 $\|f\|_p=0\iff f=0$ 几乎处处，$\|\cdot\|_p$ 是 $L^{p}(\mu)$ 上的范数。$\square$
    
## 3. 完备性与收敛

$L^{p}$ 的价值在于 Cauchy 列一定收敛——这正是 Riemann 可积函数空间做不到的：Riemann 可积函数在 $L^{1}$ 范数下的极限可以不再是 Riemann 可积的。证明的思路是：先沿子列把范数差求和，得到一个几乎处处有限的「总管函数」，再用控制收敛定理把范数差压到零。下面记 $f_n\to f$ 于 $L^{p}$ 表示 $\|f_n-f\|_p\to0$；$\mathbf{1}_E$ 表示集合 $E$ 的示性函数。

!!! abstract "定理 3.1（Riesz–Fischer 完备性定理）"
    设 $1\le p\le\infty$。则 $L^{p}(\mu)$ 完备：每个按 $\|\cdot\|_p$ 的 Cauchy 列都收敛于某个 $f\in L^{p}(\mu)$。
    
??? note "证明"
    **要证**：$L^{p}(\mu)$ 中每个 Cauchy 列按 $\|\cdot\|_p$ 收敛。
    
    **已知**：定理 2.2（Minkowski，$L^{p}$ 是赋范空间）；命题 1.1（Chebyshev）；控制收敛定理（[测度与积分](measure-integral.md) 的定理 4.1）；[测度与积分](measure-integral.md) 的命题 2.2（可测函数的极限可测）。
    
    **第一步（$p=\infty$）**：取子列使 $\|f_{n_{k+1}}-f_{n_k}\|_\infty<2^{-k}$；除去一个零测集后可设对一切 $k$ 有 $|f_{n_{k+1}}(x)-f_{n_k}(x)|<2^{-k}$，故 $\sum_k(f_{n_{k+1}}-f_{n_k})$ 一致绝对收敛于某可测 $f$，且 $\|f_{n_k}-f\|_\infty\le\sum_{j\ge k}2^{-j}=2^{1-k}\to0$。整列收敛由三角不等式得到。
    
    **第二步（$p<\infty$，抽子列并求和）**：以下设 $1\le p<\infty$。取子列使 $\|f_{n_{k+1}}-f_{n_k}\|_p<2^{-k}$，令 $g=\sum_k|f_{n_{k+1}}-f_{n_k}|$。由定理 2.2，$\|g\|_p\le\sum_k2^{-k}=1$，故 $g<\infty$ 几乎处处（由命题 1.1）。
    
    **第三步（几乎处处收敛）**：$f_{n_k}=f_{n_1}+\sum_{j<k}(f_{n_{j+1}}-f_{n_j})$，其绝对值被 $|f_{n_1}|+g$ 控制；由 $g<\infty$ 几乎处处知部分和几乎处处绝对收敛，故存在可测 $f$ 使 $f_{n_k}\to f$ 几乎处处，且 $|f|\le|f_{n_1}|+g$ 几乎处处（极限可测由[测度与积分](measure-integral.md) 的命题 2.2）。
    
    **第四步（子列 $L^{p}$ 收敛）**：由 $|f_{n_k}|\le|f_{n_1}|+g$ 与 $|f|\le|f_{n_1}|+g$ 得 $|f_{n_k}-f|^{p}\le2^{p}(|f_{n_1}|+g)^{p}$；右端可积（$|f_{n_1}|+g\in L^{p}$，由定理 2.2），控制收敛定理给出 $\|f_{n_k}-f\|_p^{p}=\int|f_{n_k}-f|^{p}\,d\mu\to0$，特别 $f\in L^{p}$。
    
    **第五步（整列收敛）**：给定 $\varepsilon>0$，取 $N$ 使 $m,n\ge N$ 时 $\|f_n-f_m\|_p<\varepsilon$；取 $k$ 充分大使 $n_k\ge N$ 且 $\|f_{n_k}-f\|_p<\varepsilon$，则 $n\ge N$ 时 $\|f_n-f\|_p\le\|f_n-f_{n_k}\|_p+\|f_{n_k}-f\|_p<2\varepsilon$。
    
    **结论**：$L^{p}$ 完备，极限唯一到几乎处处相等。$\square$
    
!!! abstract "命题 3.1（$L^{p}$ 收敛与依测度收敛）"
    设 $1\le p<\infty$。若 $f_n\to f$ 于 $L^{p}$，则 $f_n$ 依测度收敛于 $f$，且存在子列 $f_{n_k}\to f$ 几乎处处；但依测度收敛一般不蕴含 $L^{p}$ 收敛。
    
??? note "证明"
    **要证**：$L^{p}$ 收敛推出依测度收敛与子列几乎处处收敛，且依测度收敛不蕴含 $L^{p}$ 收敛。
    
    **第一步（Chebyshev）**：由命题 1.1，$\mu(\{|f_n-f|>\varepsilon\})\le\varepsilon^{-p}\|f_n-f\|_p^{p}\to0$，故依测度收敛。
    
    **第二步（抽子列）**：由[测度与积分](measure-integral.md) 的命题 4.1(a)，依测度收敛的序列有几乎处处收敛的子列。
    
    **第三步（逆命题的反例）**：在 $(0,1)$ 上取 Lebesgue 测度，令 $f_n=n^{1/p}\mathbf{1}_{(0,1/n)}$。则 $f_n\to0$ 依测度收敛（当 $n^{1/p}>\varepsilon$ 时坏集测度为 $1/n$），而 $\|f_n\|_p=1$ 不趋于 $0$。
    
    **结论**：$L^{p}$ 收敛蕴含依测度收敛，依测度收敛再蕴含某个子列几乎处处收敛；但依测度收敛不蕴含 $L^{p}$ 收敛。$\square$
    
## 4. Fourier 变换与基本性质

Fourier 变换把一个函数按频率 $\xi$ 分解。本页用频率 $\xi$、核 $e^{2\pi ix\xi}$ 的无系数约定：$\hat f(\xi)=\int_{\mathbb{R}}f(x)e^{-2\pi ix\xi}\,dx$，逆变换用 $e^{2\pi ix\xi}$；与[积分变换方法与 Green 函数](../math-physics/integral-transform.md) 的 $\omega$ 约定按 $\xi=\omega/(2\pi)$ 换算。

!!! abstract "定义 4.1（Fourier 变换）"
    设 $f\in L^{1}(\mathbb{R})$，称
    
    $$\hat f(\xi)=\int_{\mathbb{R}}f(x)e^{-2\pi ix\xi}\,dx$$
    
    为 $f$ 的**Fourier 变换**（Fourier transform）；相应地
    
    $$\check g(x)=\int_{\mathbb{R}}g(\xi)e^{2\pi ix\xi}\,d\xi$$
    
    称 $g$ 的**逆变换**（inverse Fourier transform）。
    
!!! abstract "命题 4.1（Fourier 变换的基本性质）"
    设 $f,g\in L^{1}(\mathbb{R})$。下列各式的右端均有意义：
    
    1. 平移：$\widehat{f(\cdot-a)}(\xi)=e^{-2\pi ia\xi}\hat f(\xi)$；
    2. 调制：$\widehat{e^{2\pi ibx}f(x)}(\xi)=\hat f(\xi-b)$；
    3. 伸缩：$c>0$ 时 $\widehat{f(c\cdot)}(\xi)=c^{-1}\hat f(\xi/c)$；
    4. 导数：$f$ 连续可微且 $f,f'\in L^{1}$ 时 $\widehat{f'}(\xi)=2\pi i\xi\hat f(\xi)$；
    5. 卷积：$\widehat{f*g}(\xi)=\hat f(\xi)\hat g(\xi)$，其中 $(f*g)(x)=\int_{\mathbb{R}}f(x-y)g(y)\,dy$。
    
??? note "证明"
    **要证**：逐条验证上述五条变换公式。
    
    **已知**：换元与 Fubini 定理（[测度与积分](measure-integral.md) 的定理 5.2）；导数情形中 $f,f'\in L^{1}$ 给出 $f$ 在 $\pm\infty$ 的极限，而 $f\in L^{1}$ 迫使该极限为 $0$。
    
    **第一步（换元）**：平移令 $u=x-a$ 得 $e^{-2\pi ia\xi}\hat f(\xi)$；调制直接代入 $e^{2\pi ibx}$；伸缩令 $u=cx$ 得 $c^{-1}\hat f(\xi/c)$；卷积由 Fubini 与换元 $u=x-y$ 得
    
    $$\widehat{f*g}(\xi)=\iint f(u)g(y)e^{-2\pi i(u+y)\xi}\,du\,dy=\hat f(\xi)\hat g(\xi).$$
    
    **第二步（导数）**：由 $f$ 在 $\pm\infty$ 的极限为零，分部积分给出 $\hat f(\xi)=\dfrac{\widehat{f'}(\xi)}{2\pi i\xi}$（$\xi\ne0$），且 $\widehat{f'}(0)=\int f'=0$，故 $\widehat{f'}(\xi)=2\pi i\xi\hat f(\xi)$ 对一切 $\xi$ 成立。
    
    **结论**：五条性质成立。$\square$
    
!!! abstract "定理 4.1（Riemann–Lebesgue 引理）"
    设 $f\in L^{1}(\mathbb{R})$。则 $\hat f$ 有界、连续，且 $|\hat f(\xi)|\le\|f\|_1$、$\lim_{|\xi|\to\infty}\hat f(\xi)=0$。
    
??? note "证明"
    **要证**：$\hat f$ 有界、连续，并在无穷远处趋于零。
    
    **已知**：$|e^{-2\pi ix\xi}|=1$；控制收敛定理（[测度与积分](measure-integral.md) 的定理 4.1）；阶梯函数在 $L^{1}(\mathbb{R})$ 中稠密（由[测度与积分](measure-integral.md) 的定理 2.1 的简单函数逼近与区间逼近得到）。
    
    **第一步（有界与连续）**：由 $|\hat f(\xi)|\le\int|f|=\|f\|_1$ 得有界；对 $h\to0$，由控制收敛定理（被积函数被 $2|f|$ 控制）
    
    $$|\hat f(\xi+h)-\hat f(\xi)|\le\int_{\mathbb{R}}|f(x)|\,|e^{-2\pi ixh}-1|\,dx\to0,$$
    
    此式与 $\xi$ 无关，故 $\hat f$ 一致连续。
    
    **第二步（先对区间算极限）**：$f=\mathbf 1_{(a,b)}$ 时
    
    $$\hat f(\xi)=\frac{e^{-2\pi ia\xi}-e^{-2\pi ib\xi}}{2\pi i\xi},\qquad |\hat f(\xi)|\le\frac{1}{\pi|\xi|}\to0.$$
    
    阶梯函数由区间示性函数的线性组合得到同样结论。
    
    **第三步（稠密延拓）**：任给 $\varepsilon>0$，取阶梯函数 $s$ 使 $\|f-s\|_1<\varepsilon$。则 $|\hat f(\xi)|\le|\hat s(\xi)|+\|f-s\|_1$，故 $\limsup_{|\xi|\to\infty}|\hat f(\xi)|\le\varepsilon$；由 $\varepsilon$ 任意得极限为零。
    
    **结论**：$\hat f$ 连续、有界且在无穷远处趋于零，结论成立。$\square$
    
!!! abstract "引理 4.1（乘法公式）"
    设 $f,g\in L^{1}(\mathbb{R})$，则 $\int_{\mathbb{R}}\hat f(\xi)g(\xi)\,d\xi=\int_{\mathbb{R}}f(x)\hat g(x)\,dx$。
    
??? note "证明"
    **要证**：两个变换可以互相搬动。
    
    **已知**：Fubini 定理（[测度与积分](measure-integral.md) 的定理 5.2）；$f,g\in L^1$ 保证 $|f(x)g(\xi)|$ 在 $\mathbb{R}^2$ 上可积。
    
    **第一步（写成二重积分）**：$\int\hat f(\xi)g(\xi)\,d\xi=\iint f(x)g(\xi)e^{-2\pi ix\xi}\,dx\,d\xi$，交换积分次序由 Fubini 定理保证。
    
    **第二步（先对 $\xi$ 积分）**：内层 $\int_{\mathbb{R}}g(\xi)e^{-2\pi ix\xi}\,d\xi=\hat g(x)$，故结果为 $\int f(x)\hat g(x)\,dx$。
    
    **结论**：乘法公式成立，它是 Plancherel 定理的主要计算输入。$\square$
    
## 5. L^2 理论与 Plancherel 定理

$L^{1}$ 上的 Fourier 变换不是满射，也不保持范数；但把它限制在 $L^{1}\cap L^{2}$ 上它等距，于是由定理 3.1 的完备性可以唯一延拓成 $L^{2}$ 上的等距满射。记 $L^{2}$ 的内积为 $\langle f,g\rangle=\int_{\mathbb{R}}f(x)\overline{g(x)}\,dx$，则 $\|f\|_2^2=\langle f,f\rangle$。

!!! abstract "定理 5.1（反演公式）"
    设 $f\in L^{1}(\mathbb{R})$ 且 $\hat f\in L^{1}(\mathbb{R})$。则
    
    $$f(x)=\check{\hat f}(x)=\int_{\mathbb{R}}\hat f(\xi)e^{2\pi ix\xi}\,d\xi$$
    
    对几乎每个 $x$ 成立；特别地，在 $f$ 的每个连续点成立。
    
??? note "证明"
    **要证**：$f$ 由 $\hat f$ 的逆变换还原（几乎处处）。
    
    **已知**：Gauss 核 $G_\varepsilon(z)=\varepsilon^{-1/2}e^{-\pi z^2/\varepsilon}$ 满足 $\int G_\varepsilon=1$ 及
    
    $$G_\varepsilon(z)=\int_{\mathbb{R}}e^{-\varepsilon\pi\xi^2}e^{2\pi iz\xi}\,d\xi$$
    
    （由 $\int e^{-\pi t^2}\,dt=1$ 与伸缩换元）；$G_\varepsilon$ 是逼近恒等：$\|f*G_\varepsilon-f\|_1\to0$，且对 $f$ 的 Lebesgue 点 $x$（即区间平均收敛到 $f(x)$ 的点，由[微分与积分](differentiation.md) 的定理 1.2 几乎处处成立）有 $(f*G_\varepsilon)(x)\to f(x)$；Fubini 定理与控制收敛定理（[测度与积分](measure-integral.md) 的定理 5.2、4.1）。
    
    **第一步（加 Gauss 因子）**：令
    
    $$f_\varepsilon(x)=\int_{\mathbb{R}}e^{-\varepsilon\pi\xi^2}\hat f(\xi)e^{2\pi ix\xi}\,d\xi;$$
    
    因 $\hat f\in L^1$ 且 Gauss 因子有界，积分绝对收敛。
    
    **第二步（化为卷积）**：把 $\hat f$ 的定义代入并用 Fubini 交换积分次序，得
    
    $$f_\varepsilon(x)=\int_{\mathbb{R}}f(y)G_\varepsilon(x-y)\,dy=(f*G_\varepsilon)(x).$$
    
    **第三步（控制收敛）**：$|e^{-\varepsilon\pi\xi^2}\hat f(\xi)e^{2\pi ix\xi}|\le|\hat f(\xi)|\in L^1$，且 $\varepsilon\to0$ 时因子趋于 $1$，故由控制收敛定理 $f_\varepsilon(x)\to\check{\hat f}(x)$ 对每个 $x$ 成立。
    
    **第四步（比较两条极限）**：由逼近恒等性质，$(f*G_\varepsilon)(x)\to f(x)$ 对几乎每个 $x$ 成立，故 $f(x)=\check{\hat f}(x)$ 几乎处处；在 $f$ 的连续点处，由定理 4.1 知 $\check{\hat f}$ 连续，且它与 $f$ 几乎处处相等，等式也成立。
    
    **结论**：逆变换还原 $f$。$\square$
    
!!! abstract "定理 5.2（Plancherel 定理）"
    设 $f\in L^{1}\cap L^{2}(\mathbb{R})$。则 $\hat f\in L^{2}(\mathbb{R})$ 且 $\|\hat f\|_2=\|f\|_2$。Fourier 变换唯一延拓为 $L^{2}(\mathbb{R})$ 上保持范数的线性满射 $\mathcal{F}$，其逆满足 $(\mathcal{F}^{-1}g)(x)=(\mathcal{F}g)(-x)$，并保持内积：
    
    $$\langle f,g\rangle=\langle \mathcal{F}f,\mathcal{F}g\rangle\quad(f,g\in L^{2}),$$
    
    即 Parseval 等式。
    
??? note "证明"
    **要证**：等距性、延拓为等距满射，以及内积保持。
    
    **已知**：定理 5.1（反演公式）；引理 4.1（乘法公式）；定理 3.1（$L^2$ 完备）；$C_c^\infty(\mathbb{R})$（紧支光滑函数全体）在 $L^2$ 中稠密，且 $f\in C_c^\infty$ 时由分部积分 $\hat f\in L^1$。
    
    **第一步（稠密类上等距）**：设 $f\in C_c^\infty$，令 $g=\overline{\hat f}\in L^1$。由定理 5.1，$\hat g(x)=\overline{f(x)}$ 几乎处处。对 $f,g$ 用引理 4.1 得
    
    $$\int_{\mathbb{R}}|\hat f(\xi)|^2\,d\xi=\int_{\mathbb{R}}|f(x)|^2\,dx,$$
    
    即 $\|\hat f\|_2=\|f\|_2$。
    
    **第二步（延拓到 $L^2$）**：设 $f\in L^2$，取 $f_n\in C_c^\infty$ 使 $\|f_n-f\|_2\to0$。由第一步，$\{\hat f_n\}$ 是 $L^2$ 中的 Cauchy 列，由定理 3.1 收敛于某 $F\in L^2$；若另取一列 $h_n$，则 $\|\hat f_n-\hat h_n\|_2=\|f_n-h_n\|_2\to0$，故极限与逼近列无关。定义 $\mathcal{F}f=F$，等距性由范数的连续性推出。若 $f\in L^1\cap L^2$，可取 $f_n\in C_c^\infty$ 同时使 $\|f_n-f\|_1\to0$ 与 $\|f_n-f\|_2\to0$（截断后与光滑函数卷积）；则 $\hat f_n\to\hat f$ 一致且 $\hat f_n\to\mathcal{F}f$ 于 $L^2$，故 $\mathcal{F}f=\hat f$ 几乎处处，两种定义一致。
    
    **第三步（逆与满射）**：记 $Rh=h(-\cdot)$（$R$ 是 $L^2$ 上的等距）。对 $f\in C_c^\infty$，反演公式给出 $\check{\mathcal{F}f}=f$，而 $\check g=R\mathcal{F}g$，故 $R\mathcal{F}\mathcal{F}f=f$；由稠密性，$R\mathcal{F}\mathcal{F}=\mathrm{id}$ 于 $L^2$。于是 $R\mathcal{F}$ 是满射等距（对任意 $h$，$(R\mathcal{F})(\mathcal{F}h)=h$），从而可逆，且 $\mathcal{F}^{-1}=R\mathcal{F}$，即 $(\mathcal{F}^{-1}g)(x)=(\mathcal{F}g)(-x)$。
    
    **第四步（保持内积）**：由极化恒等式
    
    $$\langle f,g\rangle=\frac14\sum_{k=0}^{3}i^k\|f+i^k g\|_2^2$$
    
    与等距性，$\langle \mathcal{F}f,\mathcal{F}g\rangle=\langle f,g\rangle$，即 Parseval 等式。
    
    **结论**：Plancherel 定理成立；Fourier 变换在 $L^2$ 上是保持内积的等距满射。$\square$
    
## 例题

!!! example "例 1（用 Hölder 内插两个 $L^{p}$ 范数）"
    设 $1<p<r<s<\infty$，$f$ 使 $\|f\|_p,\|f\|_s<\infty$。取 $\theta\in(0,1)$ 使 $\dfrac1r=\dfrac{\theta}{p}+\dfrac{1-\theta}{s}$，证明 $\|f\|_r\le\|f\|_p^{\theta}\|f\|_s^{1-\theta}$，从而 $f\in L^{r}$。
    
??? note "解答"
    **目标**：证明 $\|f\|_r\le\|f\|_p^{\theta}\|f\|_s^{1-\theta}$，并由此得 $f\in L^{r}$。
    
    **第一步（拆幂次）**：$|f|^{r}=|f|^{\theta r}\cdot|f|^{(1-\theta)r}$；在定理 2.1（Hölder）中取指数 $p/(\theta r)$ 与 $s/((1-\theta)r)$。
    
    **第二步（验证共轭）**：由 $\theta$ 的取法，$\dfrac{\theta r}{p}+\dfrac{(1-\theta)r}{s}=1$，故这两个指数互为共轭且都大于 $1$。
    
    **第三步（用 Hölder）**：由定理 2.1，$\int|f|^{r}\le\Big(\int|f|^{p}\Big)^{\theta r/p}\Big(\int|f|^{s}\Big)^{(1-\theta)r/s}$，两边开 $r$ 次方即得结论。$\square$
    
!!! example "例 2（用 Plancherel 计算积分）"
    证明
    
    $$\int_0^\infty\Big(\frac{\sin t}{t}\Big)^2dt=\frac{\pi}{2}.$$
    
??? note "解答"
    **目标**：计算上述积分。
    
    **第一步（取方波）**：令 $f=\mathbf 1_{[-1,1]}$，则 $\|f\|_2^2=2$，且
    
    $$\hat f(\xi)=\int_{-1}^{1}e^{-2\pi ix\xi}\,dx=\frac{\sin(2\pi\xi)}{\pi\xi}.$$
    
    **第二步（用 Plancherel）**：$f\in L^1\cap L^2$，由定理 5.2 得
    
    $$\int_{\mathbb{R}}\Big(\frac{\sin(2\pi\xi)}{\pi\xi}\Big)^2d\xi=2.$$
    
    **第三步（换元）**：令 $t=2\pi\xi$，被积函数化为 $4\sin^2t/t^2$，$d\xi=dt/(2\pi)$。利用被积函数为偶函数，
    
    $$2=\int_{\mathbb{R}}\Big(\frac{\sin2\pi\xi}{\pi\xi}\Big)^2d\xi=\frac{4}{\pi}\int_0^\infty\frac{\sin^2t}{t^2}dt,$$
    
    故 $\int_0^\infty(\sin t/t)^2dt=\pi/2$。$\square$
    
## 习题

1. 设 $\mu(X)<\infty$，$f\in L^{\infty}(\mu)$。证明 $\|f\|_q\to\|f\|_\infty$（$q\to\infty$）。
2. 取 $f=\mathbf 1_{(0,1)}$，算出 $\hat f$ 并证明 $\hat f\notin L^{1}(\mathbb{R})$；再说明这不与定理 5.2 矛盾。

??? note "习题答案"
    **1.** 记 $M=\|f\|_\infty$。若 $M=0$，则 $f=0$ 几乎处处，两边均为 $0$；以下设 $M>0$。上界：$\|f\|_q\le M\mu(X)^{1/q}\to M$。下界：任给 $0<\varepsilon<M$，集合 $A=\{|f|>M-\varepsilon\}$ 的测度 $c>0$（否则 $M-\varepsilon$ 是更小的本质上界），故 $\|f\|_q\ge(M-\varepsilon)c^{1/q}\to M-\varepsilon$；先令 $q\to\infty$ 再令 $\varepsilon\downarrow0$ 得 $\liminf\|f\|_q\ge M$。
    
    **2.** 对 $\xi\ne0$，$\hat f(\xi)=\dfrac{1-e^{-2\pi i\xi}}{2\pi i\xi}$，且 $\hat f(0)=1$；故 $|\hat f(\xi)|=\dfrac{|\sin\pi\xi|}{\pi|\xi|}$。由 $\int_k^{k+1}|\sin\pi\xi|\,d\xi=2/\pi$ 与调和级数发散得 $\int_{\mathbb{R}}|\hat f|=\infty$。这不矛盾：定理 5.2 的延拓 $\mathcal{F}$ 由 $L^2$ 极限定义，不要求 $\hat f\in L^1$；它只断言 $f\in L^1\cap L^2$ 时 $\hat f\in L^2$，而本例中 $\hat f\in L^2$ 确实成立（$\xi\to0$ 时有界，$|\xi|\ge1$ 时 $|\hat f|^2\le1/(\pi^2\xi^2)$）。
    
## 相关页面

- [乘积测度与重积分](product-measure.md)：同一组 Hölder、Minkowski 不等式的重积分表述；那里只给陈述，本页定理 2.1 与定理 2.2 给出完整证明，可对照阅读。
- [概率论基础](../probability/foundations.md)：矩与相关系数的计算依赖 Cauchy–Schwarz，即本页定理 2.1 在 $p=q=2$ 的情形。
- [鞅过程](../probability/martingale.md)：条件期望是 $L^2$ 子空间上的正交投影，本页的完备性与内积是那里的出发点。
