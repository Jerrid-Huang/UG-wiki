# 母函数、特征函数与极限定理

分布是无穷维信息，直接逐项比较几乎不可能。母函数与特征函数把分布编码成一个函数，使独立和变成乘积。本页建立这两类变换的运算规则、反转公式与连续性定理，讨论更新过程的极限行为，并证明强大数律与中心极限定理。

!!! tip "前置与后续"
    前置：[随机过程引论](basics.md)的独立增量与条件期望；[无穷级数与傅里叶展开](../calculus/series.md)的幂级数、Fourier 级数。
    后续：[随机游走与分支过程](random-walk.md)用概率母函数求首达时间与灭绝概率；[Markov 链](markov-chain.md)与[鞅过程](martingale.md)的极限理论以本页为工具。
    对照：[矩、大数律与中心极限定理](foundations-moments-limits.md)给出弱大数律与中心极限定理的初等版本；[Poisson 过程](poisson.md)是间隔服从指数分布的更新过程；[平稳过程](stationary.md)的特征函数与谱密度是同一套 Fourier 语言。

## 1. 概率母函数

!!! abstract "定义 1.1（母函数与概率母函数）"
    设 $a=(a_0,a_1,\dots)$ 为实数列，称 $G_a(s)=\sum_{n\ge0}a_ns^n$（在收敛处）为 $a$ 的**母函数**（generating function）。若 $X$ 取值于非负整数、$p_k=P(X=k)$，则称
    
    $$G_X(s)=\mathbb{E}s^X=\sum_{k\ge0}p_ks^k,\qquad 0\le s\le1,$$
    
    为 $X$ 的**概率母函数**（probability generating function）。

概率母函数在 $[0,1]$ 上总有定义，且 $G_X(1)=1$。独立和的分布是卷积，而取母函数后卷积变成乘积。

!!! abstract "定理 1.1（唯一性、矩与独立和）"
    设 $X,Y$ 取值于非负整数且独立，$\mathbb{E}X^2<\infty$，记 $G=G_X$、$G^{\prime}(1^-)=\lim_{s\uparrow1}G^{\prime}(s)$、$G^{\prime\prime}(1^-)=\lim_{s\uparrow1}G^{\prime\prime}(s)$。则
    
    (i) $p_k=G^{(k)}(0)/k!$，故 $G$ 与 $X$ 的分布一一对应；
    
    (ii) $G(1)=1$，$G^{\prime}(1^-)=\mathbb{E}X$，$G^{\prime\prime}(1^-)=\mathbb{E}[X(X-1)]$，且
    
    $$\operatorname{Var}X=G^{\prime\prime}(1^-)+G^{\prime}(1^-)-[G^{\prime}(1^-)]^2.$$
    
    (iii) $G_{X+Y}=G_XG_Y$。

??? note "证明"
    **要证**：(i)(ii)(iii)。
    
    **已知**：幂级数在收敛半径内可逐项求导；$p_k\ge0$，故 $s\uparrow1$ 时可由单调收敛定理交换极限与求和。
    
    **第一步**（系数）：逐项求导 $k$ 次得 $G^{(k)}(s)=\sum_{j\ge k}j(j-1)\cdots(j-k+1)p_js^{j-k}$，令 $s=0$ 只剩 $j=k$ 一项，故 $G^{(k)}(0)=k!p_k$。
    
    **第二步**（矩）：由 $\sum_kp_k=1$ 得 $G(1)=1$；又有 $G^{\prime}(s)=\sum_jjp_js^{j-1}\uparrow\sum_jjp_j=\mathbb{E}X$，$G^{\prime\prime}(s)\uparrow\mathbb{E}[X(X-1)]$；再由 $\mathbb{E}X^2=G^{\prime\prime}(1^-)+G^{\prime}(1^-)$ 得方差公式。
    
    **第三步**（独立和）：由独立性，$\mathbb{E}s^{X+Y}=\mathbb{E}s^X\mathbb{E}s^Y$，即 $G_{X+Y}=G_XG_Y$。$\square$

## 2. 特征函数与反转公式

!!! abstract "定义 2.1（特征函数）"
    对随机变量 $X$，称
    
    $$\varphi_X(t)=\mathbb{E}\mathrm{e}^{itX}=\mathbb{E}\cos(tX)+i\,\mathbb{E}\sin(tX),\qquad t\in\mathbb{R},$$
    
    为 $X$ 的**特征函数**（characteristic function）。它存在且 $|\varphi_X(t)|\le1$；对非负整值变量有 $\varphi_X(t)=G_X(\mathrm{e}^{it})$。若 $M_X(t)=\mathbb{E}\mathrm{e}^{tX}$ 在 $0$ 的某邻域内有限，则 $M_X$ 称为**矩母函数**（moment generating function），此时 $M_X(t)=\varphi_X(-it)$。

特征函数是分布的 Fourier 变换；它比母函数适用面广，因为对任意实随机变量都存在。独立和对应函数相乘，二阶矩控制 $t\to0$ 时的展开。

!!! abstract "定理 2.1（特征函数的性质）"
    (i) $\varphi_X(0)=1$，且 $\varphi_X$ 在 $\mathbb{R}$ 上一致连续；(ii) 若 $X,Y$ 独立，则 $\varphi_{X+Y}=\varphi_X\varphi_Y$；(iii) 若 $\mathbb{E}X^2<\infty$，则当 $t\to0$ 时
    
    $$\varphi_X(t)=1+it\,\mathbb{E}X-\frac{t^2}{2}\mathbb{E}X^2+o(t^2).$$

??? note "证明"
    **要证**：(i)(ii)(iii)。
    
    **已知**：控制收敛定理；Taylor 展开 $\mathrm{e}^{iu}=1+iu-\frac{u^2}{2}+R(u)$，其中 $|R(u)|\le Cu^2$ 且 $R(u)/u^2\to0$。
    
    **第一步**（归一与一致连续）：由定义 $\varphi_X(0)=\mathbb{E}1=1$；又 $|\varphi_X(t+h)-\varphi_X(t)|\le\mathbb{E}|\mathrm{e}^{ihX}-1|$，右端与 $t$ 无关，且由控制收敛定理随 $h\to0$ 趋于 $0$。
    
    **第二步**（独立和）：$\mathbb{E}\mathrm{e}^{it(X+Y)}=\mathbb{E}[\mathrm{e}^{itX}\mathrm{e}^{itY}]=\varphi_X(t)\varphi_Y(t)$。
    
    **第三步**（二阶展开）：由 Taylor 展开与控制收敛定理，$\mathbb{E}R(tX)=o(t^2)$，逐项取期望即得。$\square$

!!! abstract "定理 2.2（反转公式与唯一性）"
    设 $X$ 的分布函数为 $F$、特征函数为 $\varphi$。若 $a<b$ 都是 $F$ 的连续点，则
    
    $$F(b)-F(a)=\lim_{N\to\infty}\frac{1}{2\pi}\int_{-N}^{N}\frac{\mathrm{e}^{-ita}-\mathrm{e}^{-itb}}{it}\,\varphi(t)\,\mathrm{d}t;$$
    
    因此 $\varphi$ 唯一决定分布。又若 $\int_{\mathbb{R}}|\varphi(t)|\,\mathrm{d}t<\infty$，则 $X$ 有连续密度
    
    $$f(x)=\frac{1}{2\pi}\int_{\mathbb{R}}\mathrm{e}^{-itx}\varphi(t)\,\mathrm{d}t.$$

??? note "证明"
    **要证**：反转公式、唯一性与密度公式。
    
    **已知**：$\frac{\mathrm{e}^{-ita}-\mathrm{e}^{-itb}}{it}=\int_a^b\mathrm{e}^{-itx}\mathrm{d}x$；Fubini 定理；Dirichlet 积分 $\frac1\pi\int_0^\infty\frac{\sin u}{u}\mathrm{d}u=\frac12$，且 $\sup_{M\ge0}|\int_0^M\frac{\sin u}{u}\mathrm{d}u|<\infty$；$\mathbf1_A$ 为 $A$ 的示性函数。
    
    **第一步**（核）：交换积分次序，得
    
    $$\frac{1}{2\pi}\int_{-N}^{N}\frac{\mathrm{e}^{-ita}-\mathrm{e}^{-itb}}{it}\varphi(t)\mathrm{d}t=\int_{\mathbb{R}}K_N(x)\,\mathrm{d}F(x),\quad K_N(x)=\frac1\pi\int_a^b\frac{\sin N(x-y)}{x-y}\,\mathrm{d}y.$$
    
    **第二步**（取极限）：作替换 $u=N(x-y)$，得 $K_N(x)=\frac1\pi\int_{N(x-b)}^{N(x-a)}\frac{\sin u}{u}\mathrm{d}u\to\mathbf{1}_{(a,b)}(x)+\frac12\mathbf{1}_{\{a,b\}}(x)$；又由已知的一致有界性 $|K_N(x)|\le C$，故由控制收敛得 $F(b)-F(a)$。
    
    **第三步**（唯一与密度）：反转公式对每对连续点成立，故 $F$ 被 $\varphi$ 唯一决定。若 $\int|\varphi|<\infty$，则 $f(x)=\frac{1}{2\pi}\int_{\mathbb{R}}\mathrm{e}^{-itx}\varphi(t)\mathrm{d}t$ 由控制收敛定理连续，且由反转公式 $\int_a^bf(x)\,\mathrm{d}x=F(b)-F(a)$ 对一切 $a<b$ 成立，故 $f$ 是 $X$ 的密度。$\square$

!!! abstract "定理 2.3（连续性定理）"
    设 $X_n,X$ 的分布函数为 $F_n,F$，特征函数为 $\varphi_n,\varphi$。
    (a) 若 $F_n(x)\to F(x)$ 对 $F$ 的每个连续点 $x$ 成立，则 $\varphi_n(t)\to\varphi(t)$ 对每个 $t\in\mathbb{R}$ 成立；
    (b) 反之，若 $\varphi_n(t)\to\varphi(t)$ 对每个 $t$ 成立且 $\varphi$ 在 $0$ 处连续，则 $\varphi$ 是某分布的特征函数，且相应的分布函数 $G$ 满足 $F_n(x)\to G(x)$ 对其每个连续点成立。

??? note "证明"
    **要证**：(a) 与 (b)。
    
    **已知**：定理 2.2 的唯一性；不等式
    
    $$P(|X_n|\ge2/u)\le\frac1u\int_{-u}^{u}[1-\operatorname{Re}\varphi_n(t)]\,\mathrm{d}t,$$
    
    其来源是 $|x|\ge2/u$ 时 $\frac1u\int_{-u}^{u}(1-\cos tx)\,\mathrm{d}t\ge1$；分布函数列有子列在某个右连续不减函数的连续点收敛（Helly 选择定理）。
    
    **第一步**（(a)）：把 $\mathrm{e}^{itx}$ 按 $|x|\le M$ 与 $|x|>M$ 分段，取 $\pm M$ 为 $F$ 的连续点。第一段由 $F_n(x)\to F(x)$ 给出主项，第二段被 $2P(|X_n|>M)+2P(|X|>M)$ 控制，随 $M\to\infty$ 一致趋于 $0$，故 $\varphi_n(t)\to\varphi(t)$。
    
    **第二步**（(b) 的尾部控制）：先固定 $u$，由 $\varphi_n\to\varphi$ 与控制收敛定理得 $\frac1u\int_{-u}^{u}[1-\operatorname{Re}\varphi_n]\to\frac1u\int_{-u}^{u}[1-\operatorname{Re}\varphi]$；再由 $\varphi$ 在 $0$ 连续，$u$ 足够小时右端一致小，对有限个尚未受控的 $n$ 再取更小的 $u$，于是已知不等式给出 $\sup_nP(|X_n|\ge2/u)\to0$。
    
    **第三步**（子列极限）：由第二步的 $\sup_nP(|X_n|\ge2/u)\to0$，任取子列都有进一步子列使 $F_{n_k}(x)\to G(x)$ 于 $G$ 的连续点，其中 $G$ 是分布函数；由第一步 $\varphi_G=\varphi$，再由定理 2.2 的唯一性知 $G$ 与子列无关，故整个 $F_n$ 也对 $G$ 的连续点收敛。$\square$

## 3. 更新过程

!!! abstract "定义 3.1（更新过程与更新函数）"
    设 $X_1,X_2,\dots$ 独立同分布、$\Pr\{X_i>0\}=1$，记 $\mu=\mathbb{E}X_1$、$T_0=0$、$T_n=X_1+\cdots+X_n$。称
    
    $$N(t)=\max\{n\ge0:T_n\le t\}=\sum_{n\ge1}\mathbf{1}_{\{T_n\le t\}},\qquad t\ge0,$$
    
    为**更新过程**（renewal process），$X_n$ 为间隔时间、$T_n$ 为第 $n$ 次到达时刻；$m(t)=\mathbb{E}N(t)$ 称为**更新函数**（renewal function）。

更新过程在每次到达后从头开始，到达间隔独立同分布；Poisson 过程是间隔服从指数分布的特例。

!!! abstract "定理 3.1（更新方程）"
    记 $F$ 为 $X_1$ 的分布函数，$F_n$ 为 $T_n$ 的分布函数（$F_1=F$，$F_{n+1}(t)=\int_0^tF_n(t-x)\,\mathrm{d}F(x)$）。则
    
    $$m(t)=\sum_{n\ge1}F_n(t)=F(t)+\int_0^tm(t-x)\,\mathrm{d}F(x).$$

??? note "证明"
    **要证**：$m(t)$ 的两种表达式相等。
    
    **已知**：$N(t)=\sum_{n\ge1}\mathbf{1}_{\{T_n\le t\}}$；非负项可交换期望与求和（Tonelli 定理）；$T_{n+1}=T_n+X_{n+1}$ 且 $X_{n+1}$ 与 $T_n$ 独立。
    
    **第一步**（求和形式）：取期望并逐项相加，$m(t)=\sum_{n\ge1}\Pr\{T_n\le t\}=\sum_{n\ge1}F_n(t)$。
    
    **第二步**（递推）：由独立性，$F_{n+1}(t)=\int_0^tF_n(t-x)\,\mathrm{d}F(x)$；对 $n\ge1$ 求和得 $m(t)-F(t)=\int_0^tm(t-x)\,\mathrm{d}F(x)$。$\square$

在 $0<\mu<\infty$ 时，更新定理给出

$$\frac{m(t)}{t}\to\frac{1}{\mu}.$$

若再设 $X_1$ 的分布非算术（不集中在某个格点上）且 $\mathbb{E}X_1^2<\infty$，余寿 $E(t)=T_{N(t)+1}-t$ 满足

$$\Pr\{E(t)\le y\}\to\frac{1}{\mu}\int_0^y[1-F(x)]\,\mathrm{d}x,\qquad \mathbb{E}E(t)\to\frac{\mathbb{E}X_1^2}{2\mu}.$$

极限分布称为**平衡分布**，其均值 $\frac{\mathbb{E}X_1^2}{2\mu}=\frac\mu2(1+\frac{\sigma^2}{\mu^2})$ 大于 $\mu/2$（除非间隔非随机），其中 $\sigma^2=\operatorname{Var}X_1$。这就是**检验悖论**（inspection paradox）：随机到访一个时刻，更可能落在长间隔内部，于是「等下一班车」的平均时间比平均间隔的一半更长。

## 4. 大数律

**分工**：弱大数律的 Chebyshev 证明见[矩、大数律与中心极限定理](foundations-moments-limits.md)第 5 节；本页补充四种收敛的关系与强大数律。

!!! abstract "定义 4.1（四种收敛）"
    设 $X,X_1,X_2,\dots$ 为随机变量，$F_X(x)=P(X\le x)$。称：
    (i) $X_n\to X$ **几乎必然**（a.s.）若 $P(\lim_{n\to\infty}X_n=X)=1$；
    (ii) $X_n$ **依概率**收敛于 $X$ 若对每个 $\varepsilon>0$，$P(|X_n-X|>\varepsilon)\to0$；
    (iii) $X_n$ 在 $L^r$（$r>0$）中收敛于 $X$ 若 $\mathbb{E}|X_n-X|^r\to0$；
    (iv) $X_n$ **依分布**收敛于 $X$（记 $X_n\Rightarrow X$）若 $F_{X_n}(x)\to F_X(x)$ 对 $F_X$ 的每个连续点 $x$ 成立。

四种收敛中，依分布收敛最弱，只比较分布函数；几乎必然收敛与 $L^r$ 收敛都蕴含依概率收敛，但二者互不蕴含。下面的定理给出它们的相互蕴含。

!!! abstract "定理 4.1（收敛的强弱关系）"
    $L^r$ 收敛蕴含依概率收敛，依概率收敛蕴含依分布收敛，几乎必然收敛蕴含依概率收敛。若极限是非随机常数 $c$，则依分布收敛也蕴含依概率收敛。

??? note "证明"
    **要证**：上述四条蕴含。
    
    **已知**：Markov 不等式 $P(|Y|>\varepsilon)\le\varepsilon^{-1}\mathbb{E}|Y|$（对 $|Y|^r$ 使用即得 $L^r$ 情形）；概率的单调连续性。
    
    **第一步**（$L^r$ 与几乎必然）：$P(|X_n-X|>\varepsilon)\le\varepsilon^{-r}\mathbb{E}|X_n-X|^r\to0$；若 $X_n\to X$ a.s.，则 $\sup_{k\ge n}|X_k-X|\to0$ a.s.，故 $P(|X_n-X|>\varepsilon)\le P(\sup_{k\ge n}|X_k-X|>\varepsilon)\to0$。
    
    **第二步**（依概率到依分布）：设 $x$ 是 $F_X$ 的连续点、$\varepsilon>0$。由 $\{X_n\le x\}\subseteq\{X\le x+\varepsilon\}\cup\{|X_n-X|>\varepsilon\}$ 得 $F_{X_n}(x)\le F_X(x+\varepsilon)+o(1)$，对称地 $F_{X_n}(x)\ge F_X(x-\varepsilon)-o(1)$。先令 $n\to\infty$，再令 $\varepsilon\downarrow0$，由 $F_X$ 在 $x$ 连续即得。
    
    **第三步**（常数极限的反向）：若 $X_n\Rightarrow c$，取 $0<\delta<\varepsilon$ 使 $c\pm\delta$ 为 $F_c$ 的连续点，则 $P(|X_n-c|>\varepsilon)\le[1-F_{X_n}(c+\delta)]+F_{X_n}(c-\delta)\to0$。$\square$

!!! abstract "定理 4.2（强大数律，四阶矩情形）"
    设 $X_1,X_2,\dots$ 独立同分布、$\mathbb{E}X_1^4<\infty$、$\mu=\mathbb{E}X_1$，$S_n=X_1+\cdots+X_n$。则 $S_n/n\to\mu$ 几乎必然。

??? note "证明"
    **要证**：$S_n/n\to\mu$ a.s.
    
    **已知**：Borel–Cantelli 引理：若 $\sum_nP(A_n)<\infty$，则 $P(A_n\text{ 只对有限多个 }n\text{ 发生})=1$；Markov 不等式 $P(|Y|\ge\varepsilon)\le\varepsilon^{-4}\mathbb{E}Y^4$。
    
    **第一步**（四阶矩的量级）：令 $Y_i=X_i-\mu$，展开并合并同类项，得
    
    $$\mathbb{E}\Big(\sum_{i=1}^nY_i\Big)^4=n\,\mathbb{E}Y_1^4+3n(n-1)(\mathbb{E}Y_1^2)^2\le Cn^2,$$
    
    其中 $C$ 只依赖分布。
    
    **第二步**（可和性）：$P(|S_n-n\mu|>\varepsilon n)\le\varepsilon^{-4}n^{-4}\mathbb{E}(S_n-n\mu)^4\le C\varepsilon^{-4}n^{-2}$，故 $\sum_nP(|S_n/n-\mu|>\varepsilon)<\infty$。
    
    **第三步**（Borel–Cantelli）：对每个 $k\ge1$ 用第二步，得 $|S_n/n-\mu|>1/k$ 只对有限多个 $n$ 发生；取可数交即得 $S_n/n\to\mu$ a.s.。$\square$


## 5. 中心极限定理

**分工**：本页给出特征函数路线的证明；同一结论的简版见[矩、大数律与中心极限定理](foundations-moments-limits.md)第 6 节，其例 7.1 给出数值应用。

!!! abstract "定义 5.1（标准化和）"
    设 $X_1,X_2,\dots$ 独立同分布，$\mu=\mathbb{E}X_1$、$0<\sigma^2=\operatorname{Var}X_1<\infty$，$S_n=X_1+\cdots+X_n$。称
    
    $$Z_n=\frac{S_n-n\mu}{\sigma\sqrt n}$$
    
    为**标准化和**（standardized sum）。

$Z_n$ 的均值为 $0$、方差为 $1$，中心极限定理断言极限分布恰是同样均值与方差的 $N(0,1)$。

!!! abstract "定理 5.1（独立同分布的中心极限定理）"
    在定义 5.1 的条件下，
    
    $$Z_n\Rightarrow N(0,1)\qquad(n\to\infty).$$

??? note "证明"
    **要证**：$Z_n\Rightarrow N(0,1)$。
    
    **已知**：定理 2.1(ii)(iii)；定理 2.3(b)；$\mathrm{e}^{-t^2/2}$ 是 $N(0,1)$ 的特征函数。
    
    **第一步**（标准化）：令 $Y_i=(X_i-\mu)/\sigma$，则 $Y_i$ 独立同分布、均值 $0$、方差 $1$，且 $Z_n=n^{-1/2}\sum_{i=1}^nY_i$，故 $\varphi_{Z_n}(t)=[\varphi_{Y_1}(t/\sqrt n)]^n$。
    
    **第二步**（展开取极限）：由定理 2.1(iii)，$\varphi_{Y_1}(u)=1-u^2/2+o(u^2)$，故 $n[\varphi_{Y_1}(t/\sqrt n)-1]\to-t^2/2$，于是 $\varphi_{Z_n}(t)\to\mathrm{e}^{-t^2/2}$。
    
    **第三步**（转回分布）：$\mathrm{e}^{-t^2/2}$ 在 $0$ 处连续，由定理 2.3(b) 得 $Z_n\Rightarrow N(0,1)$。$\square$

大数律与中心极限定理给出不同量级的结论：前者说 $S_n$ 的主项是 $n\mu$、相对误差 $o(1)$；后者说涨落恰是 $\sqrt n\sigma$ 量级，形状与分布无关，只有前两阶矩进入极限。方差不存在时结论可以完全失效。对支撑在整数格点上（步长为 $1$）的分布，由反转公式还可得到局部极限定理

$$P(S_n=k)\sim\frac{1}{\sigma\sqrt{2\pi n}}\mathrm{e}^{-(k-n\mu)^2/(2n\sigma^2)},\qquad k\in\mathbb{Z},$$

其成立需要格点条件与附加条件（如非周期性），可见依分布收敛并不自动给出概率质量的逐点收敛。

## 例题

!!! example "例 6.1（Poisson 变量之和）"
    设 $X\sim\mathrm{Poisson}(\lambda)$、$Y\sim\mathrm{Poisson}(\mu)$ 且独立。用概率母函数证明 $X+Y\sim\mathrm{Poisson}(\lambda+\mu)$，并求 $\operatorname{Var}X$。

??? note "解答"
    Poisson 分布的母函数为
    
    $$G_X(s)=\sum_{k\ge0}\frac{\lambda^k}{k!}\mathrm{e}^{-\lambda}s^k=\mathrm{e}^{\lambda(s-1)}.$$
    
    由定理 1.1(iii)，$G_{X+Y}(s)=\mathrm{e}^{(\lambda+\mu)(s-1)}$，这正是 $\mathrm{Poisson}(\lambda+\mu)$ 的母函数，由定理 1.1(i) 的唯一性即得。又 $G_X^{\prime}(1)=\lambda$、$G_X^{\prime\prime}(1)=\lambda^2$，故 $\operatorname{Var}X=\lambda^2+\lambda-\lambda^2=\lambda$。$\square$

!!! example "例 6.2（反转公式与 Cauchy 分布）"
    设 $\varphi(t)=\mathrm{e}^{-|t|}$。证明它是标准 Cauchy 分布的特征函数，即对应的密度为 $f(x)=\frac{1}{\pi(1+x^2)}$。

??? note "解答"
    因 $\int_{\mathbb{R}}|\varphi(t)|\,\mathrm{d}t=2<\infty$，由定理 2.2 的密度公式，
    
    $$f(x)=\frac{1}{2\pi}\int_{\mathbb{R}}\mathrm{e}^{-itx}\mathrm{e}^{-|t|}\mathrm{d}t=\frac1\pi\int_0^\infty\cos(tx)\,\mathrm{e}^{-t}\mathrm{d}t=\frac{1}{\pi(1+x^2)},$$
    
    其中用到余弦为偶函数以及 $\int_0^\infty\mathrm{e}^{-t}\cos(tx)\,\mathrm{d}t=\frac{1}{1+x^2}$。故 $\varphi$ 是该密度的特征函数。Cauchy 分布的均值不存在，这正是定理 5.1 中 $\sigma^2<\infty$ 不可省的原因；若 $X_i$ 为独立标准 Cauchy 变量，则 $\varphi_{S_n/n}(t)=[\mathrm{e}^{-|t|/n}]^n=\mathrm{e}^{-|t|}$，故 $S_n/n$ 仍为标准 Cauchy。$\square$

## 习题

1. 设 $X$ 服从参数为 $p$ 的几何分布（$P(X=k)=pq^{k-1}$，$k\ge1$，$q=1-p$）。求概率母函数、$\mathbb{E}X$、$\operatorname{Var}X$ 与 $P(X\le n)$。
2. 设 $X_n\sim B(n,\lambda/n)$。用概率母函数与定理 2.3 证明 $X_n\Rightarrow\mathrm{Poisson}(\lambda)$。

??? note "习题答案"
    **1.** $G(s)=\sum_{k\ge1}pq^{k-1}s^k=\frac{ps}{1-qs}$，故 $G^{\prime}(s)=\frac{p}{(1-qs)^2}$、$G^{\prime\prime}(s)=\frac{2pq}{(1-qs)^3}$，于是 $\mathbb{E}X=\frac1p$、$\operatorname{Var}X=\frac{2q}{p^2}+\frac1p-\frac{1}{p^2}=\frac{q}{p^2}$。又 $P(X\le n)=1-P(X>n)=1-q^n$。
    **2.** $G_{X_n}(s)=\bigl(1-\frac\lambda n+\frac{\lambda s}{n}\bigr)^n=\bigl(1+\frac{\lambda(s-1)}{n}\bigr)^n\to\mathrm{e}^{\lambda(s-1)}$，即 $\mathrm{Poisson}(\lambda)$ 的母函数。把 $s$ 换成 $\mathrm{e}^{it}$ 得特征函数的逐点收敛，由定理 2.3(b) 得 $X_n\Rightarrow\mathrm{Poisson}(\lambda)$。

## 相关页面

- 先修：[随机过程引论](basics.md)：独立增量、条件期望与随机和公式。
- 后续：[随机游走与分支过程](random-walk.md)：用概率母函数解首达时间与灭绝概率的函数方程。
- 对照：[矩、大数律与中心极限定理](foundations-moments-limits.md)：弱大数律与中心极限定理的初等证明。
