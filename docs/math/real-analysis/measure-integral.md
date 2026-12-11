# 测度与积分

长度、面积与概率都该满足「可数可加」，但对 $\mathbb{R}$ 的一切子集不可能同时要求可数可加与平移不变，因此必须先挑出一族可以赋值的集合，再在其上定义测度。本页从 $\sigma$-代数与测度出发，构造可测函数与 Lebesgue 积分，用单调收敛定理与控制收敛定理把极限搬进积分号内，最后用 Tonelli 与 Fubini 定理把重积分化为累次积分。

!!! tip "前置与后续"
    - 前置：[Riemann 积分](lebl-integral.md) 中的 Darboux 和与可积性判据，[函数列与度量空间](lebl-function-sequences.md) 中的一致收敛、Cauchy 列与完备性。
    - 后续：[L^p 空间与 Fourier 变换](lp-fourier.md) 用本页的积分定义范数、证明完备性并得到 Plancherel 定理；概率论中的期望就是积分，见[概率论基础](../probability/basics.md)。

## 1. σ-代数与测度

赋值的对象必须先定下来。若要求一切子集都有测度，可数可加与平移不变会立刻冲突（Vitali 用选择公理把 $[0,1)$ 拆成可数多个等长平移的碎块），所以定义域只能是一族对可数运算封闭的集合——这正是 $\sigma$-代数。

!!! abstract "定义 1.1（$\sigma$-代数与可测空间）"
    设 $X\neq\varnothing$，$\mathcal{M}\subset\mathcal{P}(X)$。若 (i) $X\in\mathcal{M}$；(ii) $E\in\mathcal{M}\Rightarrow E^{c}\in\mathcal{M}$；(iii) $E_1,E_2,\dots\in\mathcal{M}\Rightarrow\bigcup_{n}E_n\in\mathcal{M}$，则称 $\mathcal{M}$ 为 $X$ 上的 **$\sigma$-代数**，$(X,\mathcal{M})$ 为**可测空间**，$\mathcal{M}$ 中的元素称为**可测集**。对集合族 $\mathcal{E}$，一切包含 $\mathcal{E}$ 的 $\sigma$-代数之交仍是 $\sigma$-代数（逐条验证定义 1.1 的三条即可），故有最小的一个，记作 $\sigma(\mathcal{E})$，称为由 $\mathcal{E}$ **生成**的 $\sigma$-代数；$\sigma(\mathbb{R}\text{ 中开集})$ 称为 **Borel $\sigma$-代数** $\mathcal{B}(\mathbb{R})$。

!!! abstract "定义 1.2（测度与测度空间）"
    设 $\mathcal{M}$ 为 $X$ 上的 $\sigma$-代数。映射 $\mu:\mathcal{M}\to[0,\infty]$ 若满足 $\mu(\varnothing)=0$ 与**可数可加性**
    
    $$\mu\Big(\bigcup_{n=1}^{\infty}E_n\Big)=\sum_{n=1}^{\infty}\mu(E_n)\qquad(E_i\text{ 两两不交}),$$
    
    则称 $\mu$ 为**测度**，$(X,\mathcal{M},\mu)$ 为**测度空间**。$\mu(X)=1$ 时称为**概率测度**。

!!! abstract "定理 1.1（测度的基本性质）"
    设 $(X,\mathcal{M},\mu)$ 为测度空间。(a) 若 $E,F\in\mathcal{M}$ 且 $E\subset F$，则 $\mu(E)\le\mu(F)$；(b) $\mu\big(\bigcup_n E_n\big)\le\sum_n\mu(E_n)$；(c) 若 $E_1\subset E_2\subset\cdots$ 且 $E=\bigcup_n E_n$，则 $\mu(E_n)\to\mu(E)$；(d) 若 $E_1\supset E_2\supset\cdots$、$E=\bigcap_n E_n$ 且 $\mu(E_1)<\infty$，则 $\mu(E_n)\to\mu(E)$。

??? note "证明"
    **要证**：单调性、可数次可加性与上、下两种连续性。
    
    **已知**：定义 1.2 的可数可加性；定义 1.1 中 $\mathcal{M}$ 对补与可数并封闭（配合 De Morgan 律，$\varnothing$、可数交、差都可测）。
    
    **第一步（单调性）**：$E\subset F$ 时 $F=E\cup(F\setminus E)$ 且两块不交，把其余项取 $\varnothing$ 用可数可加得 $\mu(F)=\mu(E)+\mu(F\setminus E)\ge\mu(E)$。
    
    **第二步（可数次可加）**：令 $F_1=E_1$、$F_n=E_n\setminus\bigcup_{k<n}E_k$，则 $F_n$ 两两不交、$\bigcup_nF_n=\bigcup_nE_n$ 且 $F_n\subset E_n$；于是 $\mu(\bigcup_nE_n)=\sum_n\mu(F_n)\le\sum_n\mu(E_n)$，末步用第一步。
    
    **第三步（从下连续）**：$E_1\subset E_2\subset\cdots$ 时第二步中的 $F_n=E_n\setminus E_{n-1}$，且 $E_n=F_1\cup\cdots\cup F_n$，故 $\mu(E)=\sum_{n}\mu(F_n)=\lim_n\sum_{k\le n}\mu(F_k)=\lim_n\mu(E_n)$。
    
    **第四步（从上连续）**：令 $G_n=E_1\setminus E_n$，则 $G_n$ 递增且 $\bigcup_nG_n=E_1\setminus E$，由第三步 $\mu(E_1)-\mu(E_n)=\mu(G_n)\to\mu(E_1\setminus E)=\mu(E_1)-\mu(E)$；因 $\mu(E_1)<\infty$ 各项相减合法，移项即得 $\mu(E_n)\to\mu(E)$。
    
    **结论**：四条性质成立。$\square$

Lebesgue 测度按下面的顺序造出来：先定义**外测度** $m^{*}(E)=\inf\big\{\sum_i(b_i-a_i):E\subset\bigcup_i(a_i,b_i)\big\}$，再称 $E$ 为**可测**当且仅当对一切 $A$ 有 $m^{*}(A)=m^{*}(A\cap E)+m^{*}(A\setminus E)$（Carathéodory 条件）。Carathéodory 定理说明这类集合构成 $\sigma$-代数、$m^{*}$ 在其上可数可加，并对区间给出长度、对平移不变。

## 2. 可测函数

积分要对 $f$ 取极限，而极限只由集合 $\{f>a\}$ 决定；只要这些集合都能测度，逐点运算就安全。可测性就是把「原像可测」作为公理固定下来。

!!! abstract "定义 2.1（可测函数）"
    设 $(X,\mathcal{M})$、$(Y,\mathcal{N})$ 为可测空间。若对一切 $E\in\mathcal{N}$ 有 $f^{-1}(E)\in\mathcal{M}$，则称 $f:X\to Y$ 为**可测函数**。实值情形取 $\mathcal{N}=\mathcal{B}(\mathbb{R})$。

!!! abstract "命题 2.1（实值可测的判据）"
    $f:X\to\mathbb{R}$ 可测当且仅当对每个 $a\in\mathbb{R}$ 有 $\{x:f(x)>a\}\in\mathcal{M}$。

??? note "证明"
    **要证**：只用半直线 $(a,\infty)$ 的原像即可判定可测。
    
    **已知**：定义 1.1（$\sigma$-代数对补、可数并封闭），定义 2.1；De Morgan 律。
    
    **第一步（必要性）**：$(a,\infty)\in\mathcal{B}(\mathbb{R})$，故其原像可测。
    
    **第二步（半直线生成 Borel 集）**：由 $(a,\infty)$ 取补得 $(-\infty,a]$，再与 $(b,\infty)$ 求交得 $(a,b]$；又 $(a,b)=\bigcup_{n}(a,b-1/n]$，故所有开区间都属于 $\sigma(\{(a,\infty)\})$，从而 $\mathcal{B}(\mathbb{R})=\sigma(\{(a,\infty):a\in\mathbb{R}\})$。
    
    **第三步（充分性）**：若每个 $\{f>a\}$ 可测，则对这些集合取补与可数并、交所得的每个集合的原像仍可测；由第二步，这些集合恰是全部 Borel 集。
    
    **结论**：判据成立，可测性只需在一列生成元上检验。$\square$

!!! abstract "命题 2.2（可测函数的运算与极限）"
    设 $f,g$ 实值可测，则 $f+g$、$fg$、$\max(f,g)$、$|f|$ 可测；若 $\{f_n\}$ 可测，则 $\sup_nf_n$、$\inf_nf_n$、$\limsup_nf_n$、$\liminf_nf_n$ 可测，在极限存在处极限也可测。

??? note "证明"
    **要证**：上述运算保持可测性。
    
    **已知**：命题 2.1（只需检验半直线原像）；$\mathcal{M}$ 对可数并、可数交与补封闭（由定义 1.1 与 De Morgan 律）。
    
    **第一步（$\max$ 与上确界）**：$\{\max(f,g)>a\}=\{f>a\}\cup\{g>a\}$，$\{\sup_nf_n>a\}=\bigcup_n\{f_n>a\}$，右端都可测。
    
    **第二步（下确界与上、下极限）**：$\inf_nf_n=-\sup_n(-f_n)$，$\limsup_nf_n=\inf_k\sup_{n\ge k}f_n$，$\liminf_nf_n=\sup_k\inf_{n\ge k}f_n$，由第一步逐次套用；极限存在时它等于 $\limsup_nf_n$。
    
    **第三步（和与积）**：$\{f+g>a\}=\bigcup_{q\in\mathbb{Q}}\big(\{f>q\}\cap\{g>a-q\}\big)$（$\mathbb{Q}$ 稠密，逐个有理数 $q$ 可数并即可覆盖所有 $f(x)>q$），故 $f+g$ 可测；$f^{2}$ 由 $\{f^{2}>a\}=\{f>\sqrt{a}\}\cup\{f<-\sqrt{a}\}$（$a\ge0$）可测，再由 $fg=\frac12\big((f+g)^{2}-f^{2}-g^{2}\big)$ 得 $fg$ 可测，$|f|$ 由 $|f|=\max(f,-f)$ 得到。
    
    **结论**：四则运算与上、下极限都不破坏可测性。$\square$

!!! abstract "定理 2.1（简单函数单调逼近）"
    设 $f\ge0$ 可测，则存在简单可测函数 $0\le\varphi_1\le\varphi_2\le\cdots$ 使 $\varphi_n(x)\to f(x)$ 对每个 $x$ 成立（$f(x)=\infty$ 时发散到 $\infty$）。

??? note "证明"
    **要证**：构造一条单调递增、逐点收敛到 $f$ 的简单函数列。
    
    **已知**：命题 2.2（可测集上示性函数可测，运算与极限保可测）；$\lfloor\cdot\rfloor$ 表示下取整。
    
    **第一步（构造）**：令 $\varphi_n(x)=\min\big(2^{-n}\lfloor 2^{n}f(x)\rfloor,\,n\big)$。等式 $\{2^{-n}\lfloor2^{n}f\rfloor=k2^{-n}\}=\{k2^{-n}\le f<(k+1)2^{-n}\}$ 说明 $\varphi_n$ 是只取有限个值、在可测集上取常数的函数，即可测的简单函数。
    
    **第二步（单调性）**：由 $\lfloor2^{n+1}t\rfloor\ge2\lfloor2^{n}t\rfloor$ 得 $2^{-(n+1)}\lfloor2^{n+1}t\rfloor\ge2^{-n}\lfloor2^{n}t\rfloor$；上界 $n$ 也随 $n$ 变大，故 $\varphi_{n+1}\ge\varphi_n$。
    
    **第三步（收敛）**：若 $f(x)<\infty$，则当 $n>f(x)$ 时 $\varphi_n(x)=2^{-n}\lfloor2^{n}f(x)\rfloor$，与 $f(x)$ 相差不超过 $2^{-n}\to0$；若 $f(x)=\infty$，则 $\varphi_n(x)=n\to\infty$。
    
    **结论**：$\varphi_n\uparrow f$，非负可测函数可被简单函数从下方逼近。$\square$

## 3. 积分的构造与单调收敛定理

积分分两层定义：先对「只取有限个值」的函数按「值 × 测度」求和，再对一般非负可测函数取上确界。这套构造的回报是单调收敛定理——只要函数列单调，极限与积分号就能自由交换。

!!! abstract "定义 3.1（简单函数的积分）"
    非负简单函数 $\varphi=\sum_{j=1}^{m}a_j\mathbf{1}_{E_j}$（$E_j$ 两两不交可测，$a_j\ge0$）的积分定义为 $\int\varphi\,d\mu=\sum_{j=1}^{m}a_j\mu(E_j)$，约定 $0\cdot\infty=0$。该值与表示无关：两种表示各自的划分取公共加细后，用可数可加性逐块相加即相等。

!!! abstract "定义 3.2（非负可测函数的积分）"
    设 $f\ge0$ 可测，定义 $\int f\,d\mu=\sup\big\{\int\varphi\,d\mu:0\le\varphi\le f,\ \varphi\text{ 简单}\big\}\in[0,\infty]$；$\int f\,d\mu<\infty$ 时称 $f$ **可积**。一般实值或复值 $f$ 若 $\int|f|\,d\mu<\infty$ 则称**可积**（Lebesgue 可积），此时 $\int f=\int f^{+}-\int f^{-}$（实值）或按实部、虚部分解（复值）。

!!! abstract "定理 3.1（单调收敛定理）"
    设 $0\le f_1\le f_2\le\cdots$ 可测且 $f_n\to f$ 逐点，则 $f$ 可测且 $\int f\,d\mu=\lim_{n\to\infty}\int f_n\,d\mu$。

??? note "证明"
    **要证**：$\int f=\lim_n\int f_n$，即两个不等式。
    
    **已知**：定义 3.1、3.2；$f_n\le f$ 使 $\int f_n\le\int f$（定义 3.2 的上确界在更大的集合上取，不小于原来的）；命题 2.2（极限可测）；定理 1.1(c)（测度从下连续）。
    
    **第一步（$\lim\le\int f$）**：由单调性 $\int f_n$ 递增且每项不超过 $\int f$，故 $\lim_n\int f_n\le\int f$。
    
    **第二步（取定简单函数与 $c<1$）**：设 $0\le\varphi\le f$ 简单，取 $c\in(0,1)$，令 $E_n=\{f_n\ge c\varphi\}$，则 $E_n$ 递增且 $\bigcup_nE_n=X$（因 $f_n\to f\ge\varphi$）。
    
    **第三步（逐块取极限）**：$\int f_n\ge\int_{E_n}f_n\ge c\int_{E_n}\varphi=c\sum_j a_j\,\mu(E_j\cap E_n)$；固定 $j$ 时 $E_j\cap E_n$ 递增到 $E_j$，由定理 1.1(c) 得 $\mu(E_j\cap E_n)\to\mu(E_j)$，故 $\lim_n\int f_n\ge c\int\varphi$。
    
    **第四步（两层上确界，得 $\lim\ge\int f$）**：先令 $c\uparrow1$ 得 $\lim_n\int f_n\ge\int\varphi$，再对一切 $\varphi\le f$ 取上确界，由定义 3.2 得 $\lim_n\int f_n\ge\int f$。
    
    **结论**：两个不等式合起来给出 $\int f=\lim_n\int f_n$。$\square$

!!! abstract "推论 3.1（Fatou 引理）"
    设 $f_n\ge0$ 可测，则 $\int\liminf_nf_n\,d\mu\le\liminf_n\int f_n\,d\mu$。

??? note "证明"
    **要证**：极限下确界的积分不超过积分的下极限。
    
    **已知**：定理 3.1（单调收敛）；命题 2.2（下确界可测）；积分的单调性。
    
    **第一步（造单调列）**：令 $g_k=\inf_{n\ge k}f_n$，则 $g_k$ 递增且 $g_k\to\liminf_nf_n$，由定理 3.1 得 $\int\liminf_nf_n=\lim_k\int g_k$。
    
    **第二步（比较）**：$g_k\le f_n$ 对一切 $n\ge k$ 成立，故 $\int g_k\le\inf_{n\ge k}\int f_n$；令 $k\to\infty$，右端趋于 $\liminf_n\int f_n$，左端趋于 $\int\liminf_nf_n$。
    
    **结论**：Fatou 引理成立，它给出「先取极限再积分」与「先积分再取极限」之间唯一可靠的不等号方向。$\square$

## 4. 控制收敛定理与收敛模式

单调收敛定理要求 $f_n$ 单调，而多数极限并不单调。控制收敛定理把单调性换成「被一个可积函数压住」，代价是只对几乎处处收敛成立，换来的是最强的结论：$\int|f_n-f|\to0$。

!!! abstract "定理 4.1（控制收敛定理）"
    设 $f_n$ 可测、$f_n\to f$ 几乎处处，且存在可积函数 $g$ 使 $|f_n|\le g$ 几乎处处对所有 $n$ 成立。则 $f$ 可积，$\int f_n\,d\mu\to\int f\,d\mu$，且 $\int|f_n-f|\,d\mu\to0$。

??? note "证明"
    **要证**：$\int|f_n-f|\to0$，再由三角不等式得积分的收敛。
    
    **已知**：推论 3.1（Fatou）；命题 2.2（极限可测）；$|f_n|\le g$ 与极限保序给出 $|f|\le g$，故 $f$ 可积；积分的线性与单调性。
    
    **第一步（造非负列）**：由 $|f_n-f|\le|f_n|+|f|\le2g$ 知 $2g-|f_n-f|\ge0$ 可测且几乎处处有定义。
    
    **第二步（对非负列用 Fatou）**：由推论 3.1，
    
    $$\int2g\,d\mu\le\liminf_n\int\big(2g-|f_n-f|\big)d\mu=\int2g\,d\mu-\limsup_n\int|f_n-f|\,d\mu,$$
    
    末步用了线性与 $\liminf(-a_n)=-\limsup a_n$。
    
    **第三步（消去 $\int2g$）**：$\int2g<\infty$，两边减去它得 $\limsup_n\int|f_n-f|\le0$；积分非负，故 $\lim_n\int|f_n-f|=0$。
    
    **第四步（回到积分）**：$\big|\int f_n-\int f\big|\le\int|f_n-f|\to0$，即 $\int f_n\to\int f$。
    
    **结论**：控制收敛定理成立；$g$ 的三处作用分别是保证 $f$ 可积、保证 $2g-|f_n-f|\ge0$、保证可以从 Fatou 的两端消去 $\int2g$。$\square$

控制条件不能去掉。在 $(0,1)$ 上取 $f_n=n\mathbf{1}_{(0,1/n)}$，则 $f_n(x)\to0$ 处处成立（固定 $x$ 时 $f_n(x)=n$ 只对 $n<1/x$ 成立），而 $\int f_n=n\cdot\frac1n=1$ 对一切 $n$ 成立。也没有可积函数能压住它：对 $x<1/2$ 取 $n=\lfloor1/(2x)\rfloor+1$ 便有 $n<1/x$，故 $\sup_nf_n(x)\ge n\ge\frac1{2x}$，而 $\int_0^{1/2}\frac{dx}{x}=\infty$。

!!! abstract "定义 4.1（依测度收敛）"
    设 $f_n,f$ 可测。若对每个 $\varepsilon>0$ 有 $\mu\big(\{|f_n-f|>\varepsilon\}\big)\to0$，则称 $f_n$ **依测度收敛**于 $f$。

!!! abstract "命题 4.1（依测度收敛与几乎处处收敛）"
    (a) 若 $f_n\to f$ 依测度收敛，则存在子列 $f_{n_k}\to f$ 几乎处处；(b) 反之不成立：在 $X=\mathbb{N}$ 上取计数测度，$f_n=\mathbf{1}_{\{n\}}$ 处处收敛到 $0$ 而 $\mu(\{\lvert f_n\rvert>1/2\})=1$；在 $[0,1)$ 上依次滑动的方波 $g_n=\mathbf{1}_{I_n}$（$\mu(I_n)\to0$）依测度收敛到 $0$，却对每个 $x$ 都不收敛。

??? note "证明"
    **要证**：(a) 从依测度收敛的序列中抽出几乎处处收敛的子列。
    
    **已知**：定理 1.1(a)(b)（单调性与可数次可加）；定义 4.1（不要求 $\mu(X)<\infty$）。
    
    **第一步（抽子列）**：取 $n_k$ 使 $\mu\big(E_k\big)<2^{-k}$，其中 $E_k=\{|f_{n_k}-f|>2^{-k}\}$（由依测度收敛可逐次做到，不妨设 $n_k$ 递增）。
    
    **第二步（估计并集的测度）**：由定理 1.1(b)，$\mu\big(\bigcup_{k\ge j}E_k\big)\le\sum_{k\ge j}2^{-k}=2^{1-j}\to0$，令 $N=\bigcap_j\bigcup_{k\ge j}E_k$ 得 $\mu(N)=0$，这一步用定理 1.1(a) 的单调性。
    
    **第三步（在补集上收敛）**：若 $x\notin N$，则 $x$ 只属于有限个 $E_k$，故存在 $k_0$ 使 $k\ge k_0$ 时 $|f_{n_k}(x)-f(x)|\le2^{-k}\to0$，即 $f_{n_k}(x)\to f(x)$。
    
    **结论**：(a) 成立，依测度收敛的序列总能沿子列取出逐点极限；(b) 的两组反例说明依测度收敛与几乎处处收敛互不包含。$\square$

## 5. 乘积测度与 Fubini 定理

重积分要化成累次积分，第一步是把两边的 $\sigma$-代数拼成乘积 $\sigma$-代数，第二步是用截面的测度定义乘积测度，最后用两次单调收敛定理把非负函数的积分拆成两次一元积分。

!!! abstract "定义 5.1（乘积 $\sigma$-代数与乘积测度）"
    设 $(X,\mathcal{M},\mu)$、$(Y,\mathcal{N},\nu)$ 为测度空间。称 $\mathcal{M}\otimes\mathcal{N}=\sigma\big(\{A\times B:A\in\mathcal{M},B\in\mathcal{N}\}\big)$ 为**乘积 $\sigma$-代数**；对 $E\in\mathcal{M}\otimes\mathcal{N}$ 定义**截面** $E_x=\{y:(x,y)\in E\}$ 与 $E^{y}=\{x:(x,y)\in E\}$，并令 $(\mu\times\nu)(E)=\int_X\nu(E_x)\,d\mu(x)$。可以证明它确实是 $\mathcal{M}\otimes\mathcal{N}$ 上的测度，且等于 $\int_Y\mu(E^{y})\,d\nu(y)$：验证可数可加性只需对示性函数用单调收敛定理，再对简单函数线性延拓。

!!! abstract "定理 5.1（Tonelli 定理）"
    设 $f\ge0$ 关于 $\mu\times\nu$ 可测。则 $x\mapsto\int f(x,y)\,d\nu(y)$ 与 $y\mapsto\int f(x,y)\,d\mu(x)$ 都可测，且

$$\int_{X\times Y}f\,d(\mu\times\nu)=\int_X\Big(\int_Yf(x,y)\,d\nu(y)\Big)d\mu(x)=\int_Y\Big(\int_Xf(x,y)\,d\mu(x)\Big)d\nu(y).$$

??? note "证明"
    **要证**：三重等式（外加内层函数的可测性）。
    
    **已知**：定义 5.1（等式对 $f=\mathbf{1}_E$ 成立）；定义 3.1（简单函数的积分是逐项求和）；定理 3.1（单调收敛）；定理 2.1（简单函数逼近）。
    
    **第一步（示性函数）**：$f=\mathbf{1}_E$ 时 $\int f\,d\nu=\nu(E_x)$，三重等式退化为定义 5.1 的截面公式。
    
    **第二步（非负简单函数）**：$f=\sum_ja_j\mathbf{1}_{E_j}$ 时，各内层积分是第一步结果的有限线性组合，外层积分由积分的线性得等式；可测性由有限和保持可测得。
    
    **第三步（一般非负 $f$）**：取 $\varphi_n\uparrow f$ 如定理 2.1。对每个 $x$，由定理 3.1 得 $\int\varphi_n(x,y)\,d\nu\uparrow\int f(x,y)\,d\nu$，故 $x\mapsto\int f\,d\nu$ 作为可测函数列的极限可测（命题 2.2），且 $\int_X\int_Y\varphi_n\uparrow\int_X\int_Yf$；左边 $\int\varphi_n\uparrow\int f$。两边各用一次定理 3.1，三步的极限值相等。
    
    **结论**：Tonelli 定理成立，非负情形不需要任何可积性假设。$\square$

!!! abstract "定理 5.2（Fubini 定理）"
    设 $f\in L^{1}(\mu\times\nu)$。则对几乎每个 $x$，$y\mapsto f(x,y)\in L^{1}(\nu)$；$x\mapsto\int f(x,y)\,d\nu(y)\in L^{1}(\mu)$；且 Tonelli 定理中的三重等式成立（内层积分取几乎处处的值）。

??? note "证明"
    **要证**：内层积分几乎处处有限，且三重等式成立。
    
    **已知**：定理 5.1（对非负函数的三重等式）；$f=f^{+}-f^{-}$ 且 $f^{\pm}\ge0$；$\int f^{\pm}\le\int|f|<\infty$。
    
    **第一步（对 $|f|$ 用 Tonelli）**：$\int_X\big(\int_Y|f(x,y)|\,d\nu\big)d\mu=\int|f|\,d(\mu\times\nu)<\infty$；非负函数积分有限推出它几乎处处有限，故 $\int_Y|f(x,y)|\,d\nu<\infty$ 对几乎每个 $x$ 成立，特别是 $f(x,\cdot)\in L^{1}(\nu)$。
    
    **第二步（对 $f^{\pm}$ 用 Tonelli）**：两个非负函数的积分有限，故 $x\mapsto\int f^{\pm}(x,y)\,d\nu\in L^{1}(\mu)$，且各自的累次积分等于 $\int f^{\pm}$。
    
    **第三步（相减）**：在第一步给出的几乎处处集合上，两个有限数相减得 $\int f\,d\nu=\int f^{+}d\nu-\int f^{-}d\nu$；再对 $x$ 积分，由积分的线性得 $\int_X\int_Yf=\int f^{+}-\int f^{-}=\int f$。$\square$

## 例题

!!! example "例 1（用控制收敛定理求极限）"
    求 $\displaystyle\lim_{n\to\infty}\int_0^{\infty}\frac{n\sin(x/n)}{x(1+x^{2})}\,dx$。

??? note "解答"
    **第一步（逐点极限）**：由 $\sin t/t\to1$，$\dfrac{n\sin(x/n)}{x(1+x^{2})}=\dfrac{\sin(x/n)}{x/n}\cdot\dfrac{1}{1+x^{2}}\to\dfrac{1}{1+x^{2}}$。
    
    **第二步（找控制函数）**：由 $|\sin t|\le|t|$ 得 $|n\sin(x/n)|\le x$，故被积函数绝对值不超过 $\dfrac{1}{1+x^{2}}$，而它在 $(0,\infty)$ 上可积（值为 $\pi/2$）。
    
    **第三步（交换）**：由定理 4.1，$\lim\int=\int\lim=\int_0^{\infty}\dfrac{dx}{1+x^{2}}=\dfrac{\pi}{2}$。$\square$

!!! example "例 2（用 Tonelli 定理算一个累次积分）"
    设 $0<a<b$，求 $\displaystyle\int_0^{\infty}\frac{e^{-ax}-e^{-bx}}{x}\,dx$。

??? note "解答"
    **第一步（写成累次积分）**：$\dfrac{e^{-ax}-e^{-bx}}{x}=\int_a^{b}e^{-tx}\,dt\ge0$，被积函数在 $(0,\infty)\times(a,b)$ 上非负可测。
    
    **第二步（用 Tonelli 换序）**：$\int_0^{\infty}\int_a^{b}e^{-tx}\,dt\,dx=\int_a^{b}\int_0^{\infty}e^{-tx}\,dx\,dt=\int_a^{b}\dfrac{dt}{t}=\ln\dfrac{b}{a}$。
    
    **第三步（说明合法性）**：非负性保证 Tonelli 定理适用，无需事先证明可积；结论有限反过来说明原积分收敛。$\square$

## 习题

1. 设 $f:X\to\mathbb{R}$ 可测。证明 $f^{+}=\max(f,0)$、$f^{-}=\max(-f,0)$、$|f|$ 可测，且 $f$ 可积当且仅当 $|f|$ 可积。
2. 说明为什么在 $f_n=n\mathbf{1}_{(0,1/n)}$ 上单调收敛定理与控制收敛定理都不能用，并指出各自的假设中哪一条被违反。
3. 设 $\sum_{n=1}^{\infty}\int|f_n|\,d\mu<\infty$。用 Tonelli 定理证明 $\sum_nf_n$ 几乎处处绝对收敛，且 $\int\big(\sum_nf_n\big)d\mu=\sum_n\int f_n\,d\mu$。

??? note "习题答案"
    **1.** 由命题 2.2，$f^{+}=\max(f,0)$ 与 $f^{-}=\max(-f,0)$ 可测，$|f|=f^{+}+f^{-}$ 也可测。又 $|f|=f^{+}+f^{-}$ 且 $f=f^{+}-f^{-}$：若 $\int|f|<\infty$ 则 $\int f^{\pm}\le\int|f|<\infty$，按定义 3.2 的分解 $f$ 可积；反之若 $\int f^{+},\int f^{-}$ 都有限，则 $\int|f|=\int f^{+}+\int f^{-}<\infty$。
    
    **2.** 这里 $f_n\to0$ 处处成立，但固定 $x$ 时 $f_n(x)=n$ 只在 $n<1/x$ 时成立、之后掉回 $0$，故 $f_n$ 不单调，定理 3.1 的单调假设被违反；若 $|f_n|\le g$ 处处成立，则对一切 $n<1/x$ 有 $g(x)\ge n$，于是 $x<1/2$ 时 $g(x)\ge\lceil1/x\rceil-1\ge\frac1{2x}$，而 $\frac1{2x}$ 在 $(0,1/2)$ 上不可积，与 $g$ 可积矛盾，定理 4.1 的控制假设也被违反。
    
    **3.** 令 $g=\sum_n|f_n|$ 为非负可测函数。把定理 5.1（Tonelli）用于计数测度与 $\mu$ 的乘积（或直接用定理 3.1 于部分和），得 $\int g\,d\mu=\sum_n\int|f_n|<\infty$，故 $g<\infty$ 几乎处处，即 $\sum_nf_n$ 几乎处处绝对收敛。对部分和 $S_N=\sum_{n\le N}f_n$ 用 $|S_N|\le g$ 与定理 4.1 得 $\int S_N\to\int\sum_nf_n$，而 $\int S_N=\sum_{n\le N}\int f_n\to\sum_n\int f_n$。

## 相关页面

- [Riemann 积分](lebl-integral.md)：Darboux 和是最朴素的「值 × 长度」，本页把它换成「值 × 测度」，并说明有界并不足以保证可积。
- [函数列与度量空间](lebl-function-sequences.md)：一致收敛与 Cauchy 列的语言，本页换成几乎处处收敛、依测度收敛与 $L^{1}$ 收敛。
- [L^p 空间与 Fourier 变换](lp-fourier.md)：用本页的积分定义 $L^{p}$ 范数，在第 5 节重积分换序的基础上证明 Plancherel 定理。
- [概率论基础](../probability/basics.md)：概率就是总测度为 $1$ 的测度，期望与方差都是本页的积分。
- [向量范数与矩阵范数](../numerical-linear-algebra/norms.md)：有限维的 $p$ 范数与算子范数，其三角不等式与下一页的 Minkowski 不等式同出一源。
