# 测度与积分

长度、面积与概率都满足可数可加，但 $\mathbb R$ 的一切子集不能同时可数可加且平移不变，所以先选出一族可以赋值的集合，再在其上定义测度。本页走紧凑路线：$\sigma$-代数与测度 → 可测函数 → 积分与单调收敛 → 控制收敛与收敛模式 → 乘积测度与 Fubini；展开版见[测度的构造：从外测度到可测集](measure-construction.md)、[积分收敛定理：把极限搬进积分号](convergence-theorems.md) 与[乘积测度与重积分](product-measure.md)，各页编号互不相同，本页只保留短证。

!!! tip "前置与后续"
    - 前置：[Riemann 积分](lebl-integral.md) 的 Darboux 和与可积性判据，[函数列与度量空间](lebl-function-sequences.md) 的一致收敛、Cauchy 列与完备性。
    - 后续：[L^p 空间与 Fourier 变换](lp-fourier.md) 用本页的积分定义范数并证明 Plancherel 定理；[概率论基础](../probability/foundations.md) 中期望就是积分。

## 1. σ-代数与测度

赋值的对象必须先定下来。若要求一切子集都有测度，可数可加与平移不变会冲突（Vitali 用选择公理把 $[0,1)$ 拆成可数多个等长平移的碎块），所以定义域只能是一族对可数运算封闭的集合。

!!! abstract "定义 1.1（$\sigma$-代数与可测空间）"
    设 $X\neq\varnothing$，$\mathcal M\subset\mathcal P(X)$。若 (i) $X\in\mathcal M$；(ii) $E\in\mathcal M\Rightarrow E^c\in\mathcal M$；(iii) $E_1,E_2,\dots\in\mathcal M\Rightarrow\bigcup_nE_n\in\mathcal M$，则称 $\mathcal M$ 为 $X$ 上的 **$\sigma$-代数**（$\sigma$-algebra），$(X,\mathcal M)$ 为**可测空间**，$\mathcal M$ 中的元素称为**可测集**。对集合族 $\mathcal E$，一切含 $\mathcal E$ 的 $\sigma$-代数之交仍是 $\sigma$-代数，故有最小者 $\sigma(\mathcal E)$，称为由 $\mathcal E$ **生成**的 $\sigma$-代数；$\sigma(\mathbb R\text{ 中开集})$ 称为 **Borel $\sigma$-代数** $\mathcal B(\mathbb R)$。

!!! abstract "定义 1.2（测度与测度空间）"
    设 $\mathcal M$ 为 $X$ 上的 $\sigma$-代数。映射 $\mu:\mathcal M\to[0,\infty]$ 若满足 $\mu(\varnothing)=0$ 与**可数可加性**
    
    $$\mu\Big(\bigcup_{n=1}^{\infty}E_n\Big)=\sum_{n=1}^{\infty}\mu(E_n)\qquad(E_i\text{ 两两不交}),$$
    
    则称 $\mu$ 为**测度**（measure），$(X,\mathcal M,\mu)$ 为**测度空间**。若 $E\in\mathcal M$ 且 $\mu(E)=0$，称 $E$ 为**零测集**；若性质在某个零测集的补集上成立，则称它**几乎处处**（almost everywhere, a.e.）成立。$\mu(X)=1$ 时称 $\mu$ 为**概率测度**。

!!! abstract "定理 1.1（测度的基本性质）"
    设 $(X,\mathcal M,\mu)$ 为测度空间，下列集合均属于 $\mathcal M$。则 (a) $E\subset F$、$E,F\in\mathcal M$ 时 $\mu(E)\le\mu(F)$；(b) $\mu\big(\bigcup_nE_n\big)\le\sum_n\mu(E_n)$；(c) 若 $E_1\subset E_2\subset\cdots$、$E=\bigcup_nE_n$，则 $\mu(E_n)\to\mu(E)$。

??? note "证明"
    **要证**：单调性、可数次可加性与下连续性。
    
    **已知**：定义 1.1、1.2。
    
    **第一步（单调性）**：$E\subset F$ 时 $F=E\cup(F\setminus E)$ 为不交并，用可数可加得 $\mu(F)=\mu(E)+\mu(F\setminus E)\ge\mu(E)$。
    
    **第二步（可数次可加）**：令 $F_1=E_1$、$F_n=E_n\setminus\bigcup_{k<n}E_k$，则 $F_n$ 两两不交、$\bigcup_nF_n=\bigcup_nE_n$ 且 $F_n\subset E_n$；故 $\mu(\bigcup_nE_n)=\sum_n\mu(F_n)\le\sum_n\mu(E_n)$，末步用第一步。
    
    **第三步（下连续性）**：取 $G_n=E_n\setminus E_{n-1}$（$E_0=\varnothing$），则 $E_n=\bigcup_{k\le n}G_k$，故 $\mu(E)=\sum_n\mu(G_n)=\lim_n\sum_{k\le n}\mu(G_k)=\lim_n\mu(E_n)$。
    
    **结论**：三条性质成立。$\square$

Lebesgue 测度由外测度 $m^*(E)=\inf\big\{\sum_i(b_i-a_i):E\subset\bigcup_i(a_i,b_i)\big\}$ 构造：满足 Carathéodory 条件 $m^*(A)=m^*(A\cap E)+m^*(A\setminus E)$（对一切 $A\subset\mathbb R$）的集合构成 $\sigma$-代数，$m^*$ 在其上可数可加并记作 $m$，且与区间长度一致、平移不变。构造细节见[测度的构造：从外测度到可测集](measure-construction.md)。

## 2. 可测函数

积分要对 $f$ 取极限，而极限由集合 $\{f>a\}$ 控制；把这些集合都放进 $\sigma$-代数，逐点运算才安全。可测性就是把「原像可测」固定为公理。

!!! abstract "定义 2.1（可测函数）"
    设 $(X,\mathcal M)$、$(Y,\mathcal N)$ 为可测空间。若对一切 $E\in\mathcal N$ 有 $f^{-1}(E)\in\mathcal M$，则称 $f:X\to Y$ 为**可测函数**（measurable function）；实值情形取 $\mathcal N=\mathcal B(\mathbb R)$。

!!! abstract "命题 2.1（实值可测的判据）"
    设 $f:X\to\mathbb R$。则 $f$ 可测当且仅当对每个 $a\in\mathbb R$ 有 $\{f>a\}\in\mathcal M$。

??? note "证明"
    **要证**：只需检验半直线 $(a,\infty)$ 的原像。
    
    **已知**：定义 1.1、2.1；$(a,\infty)\in\mathcal B(\mathbb R)$。
    
    **第一步（必要性）**：由定义 2.1，$\{f>a\}=f^{-1}((a,\infty))\in\mathcal M$。
    
    **第二步（半直线生成 Borel 集）**：$(a,b]=(a,\infty)\setminus(b,\infty)$，$(a,b)=\bigcup_{n:b-1/n>a}(a,b-1/n]$，故开区间都在 $\sigma(\{(a,\infty)\})$ 中，从而 $\mathcal B(\mathbb R)=\sigma(\{(a,\infty):a\in\mathbb R\})$。
    
    **第三步（充分性）**：若每个 $\{f>a\}$ 可测，则对这些集合取补、可数并、可数交所得集合的原像仍可测；由第二步，它们恰是全部 Borel 集。
    
    **结论**：判据成立，可测性只需在一列生成元上检验。$\square$

!!! abstract "命题 2.2（可测函数的运算与极限）"
    设 $f,g$ 实值可测，则 $f+g$、$fg$、$\max(f,g)$、$|f|$ 可测；若 $f_n$ 可测，则 $\sup_nf_n$、$\inf_nf_n$、$\limsup_nf_n$、$\liminf_nf_n$ 可测，在极限存在处极限也可测。

??? note "证明"
    **要证**：上述运算保持可测性。
    
    **已知**：命题 2.1（只需检验半直线原像）；定义 1.1（可数并、交与补封闭）。
    
    **第一步（$\max$ 与上下确界）**：$\{\max(f,g)>a\}=\{f>a\}\cup\{g>a\}$，$\{\sup_nf_n>a\}=\bigcup_n\{f_n>a\}$；再由 $\inf_nf_n=-\sup_n(-f_n)$、$\limsup_nf_n=\inf_k\sup_{n\ge k}f_n$、$\liminf_nf_n=\sup_k\inf_{n\ge k}f_n$ 逐次套用。
    
    **第二步（和）**：由 $\mathbb Q$ 的稠密性，$\{f+g>a\}=\bigcup_{q\in\mathbb Q}\big(\{f>q\}\cap\{g>a-q\}\big)$ 可测。
    
    **第三步（积与绝对值）**：$f^2$ 由 $\{f^2>a\}=\{f>\sqrt a\}\cup\{f<-\sqrt a\}$（$a\ge0$）可测，故 $fg=\frac12\big((f+g)^2-f^2-g^2\big)$ 可测；$|f|=\max(f,-f)$ 可测；极限存在处等于 $\limsup_nf_n$。
    
    **结论**：四则运算与极限都不破坏可测性。$\square$

!!! abstract "定义 2.2（简单函数）"
    只取有限个值的可测函数称为**简单函数**（simple function）；非负简单函数可写成 $\varphi=\sum_{j=1}^Ma_j\mathbf 1_{E_j}$，其中 $E_j$ 两两不交可测、$a_j\ge0$，$\mathbf 1_E$ 为 $E$ 的**示性函数**。

!!! abstract "定理 2.1（简单函数单调逼近）"
    设 $f\ge0$ 可测。则存在简单可测函数 $0\le\varphi_1\le\varphi_2\le\cdots$ 使 $\varphi_n(x)\to f(x)$ 对每个 $x$ 成立（$f(x)=\infty$ 时趋于 $\infty$）。

??? note "证明"
    **要证**：构造单调递增、逐点收敛到 $f$ 的简单函数列。
    
    **已知**：定义 2.2、命题 2.2；$\lfloor\cdot\rfloor$ 为下取整。
    
    **第一步（构造）**：令 $\varphi_n(x)=\min\big(2^{-n}\lfloor2^nf(x)\rfloor,\,n\big)$（$f(x)=\infty$ 时约定 $\varphi_n(x)=n$）。由 $\{2^{-n}\lfloor2^nf\rfloor=k2^{-n}\}=\{k2^{-n}\le f<(k+1)2^{-n}\}$ 知 $\varphi_n$ 只取有限个值且在可测集上取常数，故是简单可测函数。
    
    **第二步（单调性）**：由 $\lfloor2^{n+1}t\rfloor\ge2\lfloor2^nt\rfloor$ 得 $2^{-(n+1)}\lfloor2^{n+1}f\rfloor\ge2^{-n}\lfloor2^nf\rfloor$，上界 $n$ 也递增，故 $\varphi_{n+1}\ge\varphi_n$。
    
    **第三步（收敛）**：$f(x)<\infty$ 且 $n>f(x)$ 时，$\varphi_n(x)=2^{-n}\lfloor2^nf(x)\rfloor$ 与 $f(x)$ 相差不超过 $2^{-n}\to0$；$f(x)=\infty$ 时 $\varphi_n(x)=n\to\infty$。
    
    **结论**：$\varphi_n\uparrow f$，非负可测函数可被简单函数从下方逼近。$\square$

## 3. 积分的构造与单调收敛定理

积分分两层定义：先对只取有限个值的函数按「值 × 测度」求和，再对一般非负可测函数取上确界。回报是单调收敛定理：函数列单调时，极限与积分可以换序。

!!! abstract "定义 3.1（简单函数的积分）"
    设 $\varphi=\sum_{j=1}^Ma_j\mathbf 1_{E_j}$ 为非负简单函数。定义 $\int\varphi\,d\mu=\sum_{j=1}^Ma_j\mu(E_j)$，约定 $0\cdot\infty=0$。该值与表示无关：两种表示取公共加细后，逐块用可数可加性即知相等。

!!! abstract "定义 3.2（非负可测函数的积分）"
    设 $f\ge0$ 可测，定义 $\int f\,d\mu=\sup\big\{\int\varphi\,d\mu:0\le\varphi\le f,\ \varphi\text{ 简单}\big\}\in[0,\infty]$；$\int f\,d\mu<\infty$ 时称 $f$ **可积**（integrable）。可测的实值 $f$ 若 $\int|f|\,d\mu<\infty$ 则称**可积**，此时 $\int f\,d\mu=\int f^+\,d\mu-\int f^-\,d\mu$，其中 $f^\pm=\max(\pm f,0)$，并记 $L^1(\mu)=\{f:\int|f|\,d\mu<\infty\}$。对可测集 $E$ 约定 $\int_E f\,d\mu=\int f\mathbf 1_E\,d\mu$；Lebesgue 情形（$\mu=m$）把 $\int_E f\,d\mu$ 写作 $\int_E f\,dx$。由定义立得单调性：$f\le g$ 时 $\int f\,d\mu\le\int g\,d\mu$。

!!! abstract "定理 3.1（单调收敛定理）"
    设 $0\le f_1\le f_2\le\cdots$ 可测且 $f_n\to f$ 逐点，则 $f$ 可测且
    
    $$\int f\,d\mu=\lim_{n\to\infty}\int f_n\,d\mu.$$
    
??? note "证明"
    **要证**：$\int f\,d\mu=\lim_n\int f_n\,d\mu$。
    
    **已知**：定义 2.2、3.1、3.2；命题 2.2（极限可测）；定理 1.1(c)（测度从下连续）。
    
    **第一步（$\lim\le\int f$）**：由 $f_n\le f$ 与定义 3.2 的单调性，$\int f_n\le\int f$，取极限即得。
    
    **第二步（取简单函数与 $0<c<1$）**：设 $0\le\varphi\le f$ 简单，令 $E_n=\{f_n\ge c\varphi\}$，则 $E_n$ 递增且 $\bigcup_nE_n=X$（因 $f_n\to f\ge\varphi$）。
    
    **第三步（在 $E_n$ 上比较）**：$\int f_n\ge\int_{E_n}f_n\ge c\int_{E_n}\varphi=c\sum_ja_j\mu(E_j\cap E_n)$；由定理 1.1(c)，$\mu(E_j\cap E_n)\to\mu(E_j)$，故 $\lim_n\int f_n\ge c\int\varphi$。
    
    **第四步（两次取上确界）**：令 $c\uparrow1$，再对一切 $\varphi\le f$ 取上确界，由定义 3.2 得 $\lim_n\int f_n\ge\int f$。
    
    **结论**：两式合起来给出 $\int f=\lim_n\int f_n$。$\square$

!!! abstract "推论 3.1（Fatou 引理）"
    设 $f_n\ge0$ 可测，则
    
    $$\int\liminf_nf_n\,d\mu\le\liminf_n\int f_n\,d\mu.$$
    
??? note "证明"
    **要证**：极限下确界的积分不超过积分的下极限。
    
    **已知**：定理 3.1（单调收敛）；命题 2.2（下确界可测）；定义 3.2 的单调性。
    
    **第一步（造单调列）**：令 $g_k=\inf_{n\ge k}f_n$，则 $g_k$ 递增且 $g_k\to\liminf_nf_n$，由定理 3.1 得 $\int\liminf_nf_n=\lim_k\int g_k$。
    
    **第二步（比较）**：$g_k\le f_n$ 对一切 $n\ge k$ 成立，故 $\int g_k\le\inf_{n\ge k}\int f_n$；令 $k\to\infty$，左端趋于 $\int\liminf_nf_n$，右端趋于 $\liminf_n\int f_n$。
    
    **结论**：Fatou 引理成立。$\square$

!!! abstract "命题 3.1（积分的线性）"
    设 $f,g\in L^1(\mu)$，$a,b\in\mathbb R$。则 $af+bg\in L^1(\mu)$，且 $\int(af+bg)\,d\mu=a\int f\,d\mu+b\int g\,d\mu$；非负可测情形 $f,g\ge0$、$a,b\ge0$ 时同一等式在 $[0,\infty]$ 中成立（约定 $0\cdot\infty=0$）。

??? note "证明"
    **要证**：先证非负可测函数的线性，再用正负部分解处理可积函数。
    
    **已知**：定义 3.1、3.2；定理 2.1（简单函数逼近）；定理 3.1（单调收敛）。
    
    **第一步（简单函数）**：对非负简单函数 $\varphi,\psi$，两种表示取公共加细后逐块相加，得 $\int(\varphi+\psi)=\int\varphi+\int\psi$ 与 $\int a\varphi=a\int\varphi$（$a\ge0$），依据定义 3.1。
    
    **第二步（非负可测）**：取 $\varphi_n\uparrow f$、$\psi_n\uparrow g$ 如定理 2.1，则 $\varphi_n+\psi_n\uparrow f+g$、$a\varphi_n+b\psi_n\uparrow af+bg$；由定理 3.1 与第一步，$\int(af+bg)=\lim_n\int(a\varphi_n+b\psi_n)=a\int f+b\int g$。
    
    **第三步（可积函数）**：$|f+g|\le|f|+|g|$ 说明 $f+g\in L^1$；由 $(f+g)^++f^-+g^-=(f+g)^-+f^++g^+$ 与第二步的非负线性，两边积分后移项得 $\int(f+g)=\int f+\int g$。对 $af$：$a\ge0$ 时 $(af)^\pm=af^\pm$，$a<0$ 时 $(af)^\pm=(-a)f^\mp$，代入正负部分解即得 $\int af=a\int f$。
    
    **结论**：积分在可积函数上线性。$\square$

## 4. 控制收敛定理与收敛模式

单调收敛要求 $f_n$ 单调，而多数极限并不单调。控制收敛定理把单调性换成「被一个可积函数压住」，代价是只对几乎处处收敛成立，换来更强的结论 $\int|f_n-f|\,d\mu\to0$。

!!! abstract "定理 4.1（控制收敛定理）"
    设 $f,f_n$ 可测，$f_n\to f$ 几乎处处，且存在可积函数 $g$ 使 $|f_n|\le g$ 几乎处处对所有 $n$ 成立。则 $f$ 可积，$\int f_n\,d\mu\to\int f\,d\mu$，且 $\int|f_n-f|\,d\mu\to0$。

??? note "证明"
    **要证**：$\int|f_n-f|\,d\mu\to0$，再由三角不等式得积分收敛。
    
    **已知**：推论 3.1（Fatou）；命题 2.2（极限可测）；命题 3.1（积分线性）；$|f_n|\le g$ 几乎处处与极限保序给出 $|f|\le g$，故 $f$ 可积；积分的单调性。
    
    **第一步（造非负列）**：$|f_n-f|\le|f_n|+|f|\le2g$，故 $2g-|f_n-f|\ge0$ 可测且几乎处处有定义。
    
    **第二步（用 Fatou）**：由推论 3.1，
    
    $$\int2g\,d\mu\le\liminf_n\int(2g-|f_n-f|)\,d\mu=\int2g\,d\mu-\limsup_n\int|f_n-f|\,d\mu.$$
    
    **第三步（消去 $\int2g$）**：$\int2g<\infty$，两边相减得 $\limsup_n\int|f_n-f|\le0$；积分非负，故 $\lim_n\int|f_n-f|=0$。
    
    **第四步（回到积分）**：$\big|\int f_n-\int f\big|\le\int|f_n-f|\to0$，即 $\int f_n\to\int f$。
    
    **结论**：控制收敛定理成立；$g$ 保证 $f$ 可积、保证 $2g-|f_n-f|\ge0$、并保证可消去 $\int2g$。$\square$

控制条件不能去掉：在 $(0,1)$ 上取 $f_n=n\mathbf 1_{(0,1/n)}$，则 $f_n\to0$ 处处成立，而 $\int_0^1f_n\,dx=1$ 对一切 $n$ 成立；也没有可积函数能压住它——对 $x<1/2$ 取 $n=\lfloor1/(2x)\rfloor+1$ 得 $\sup_nf_n(x)\ge n\ge\frac1{2x}$，而 $\int_0^{1/2}\frac{dx}{x}=\infty$。

!!! abstract "定义 4.1（依测度收敛）"
    设 $f_n,f$ 几乎处处有限且可测。若对每个 $\varepsilon>0$ 有 $\mu\big(\{|f_n-f|>\varepsilon\}\big)\to0$，则称 $f_n$ **依测度收敛**（convergence in measure）于 $f$。

!!! abstract "命题 4.1（依测度收敛与几乎处处收敛）"
    (a) 若 $f_n$ 依测度收敛于 $f$，则存在子列 $f_{n_k}\to f$ 几乎处处；(b) 反之不成立：在 $X=\mathbb N$ 上取计数测度，$f_n=\mathbf 1_{\{n\}}$ 处处收敛到 $0$ 而 $\mu(\{|f_n|>1/2\})=1$；在 $[0,1)$ 上让长度趋于 $0$ 的区间 $I_n$ 依次扫过，$g_n=\mathbf 1_{I_n}$ 依测度收敛到 $0$，却对每个 $x$ 都不收敛。

??? note "证明"
    **要证**：(a) 抽出几乎处处收敛的子列；(b) 验证两组反例。
    
    **已知**：定理 1.1(a)(b)；定义 4.1（不要求 $\mu(X)<\infty$）。
    
    **第一步（抽子列）**：逐次取 $n_k$ 使 $E_k=\{|f_{n_k}-f|>2^{-k}\}$ 满足 $\mu(E_k)<2^{-k}$（依测度收敛保证做得到，且不妨设 $n_k$ 递增）。
    
    **第二步（并集测度）**：由定理 1.1(b)，$\mu\big(\bigcup_{k\ge j}E_k\big)\le\sum_{k\ge j}2^{-k}=2^{1-j}\to0$；令 $N=\bigcap_j\bigcup_{k\ge j}E_k$，由单调性得 $\mu(N)=0$。
    
    **第三步（补集上收敛）**：若 $x\notin N$，则 $x$ 只属于有限个 $E_k$，故 $k$ 充分大时 $|f_{n_k}(x)-f(x)|\le2^{-k}\to0$。
    
    **第四步（反例）**：在 $X=\mathbb N$ 上令 $\mu(A)=|A|$（计数测度），则 $\mathbf 1_{\{n\}}$ 处处收敛但坏集测度为 $1$；在 $[0,1)$ 上第 $k$ 轮取长度为 $1/k$ 的 $k$ 个区间 $I_n$ 依次扫过，则坏集测度趋于 $0$ 而每点都不收敛，故 (b) 成立。
    
    **结论**：依测度收敛可抽出几乎处处收敛子列，反向不成立。$\square$

## 5. 乘积测度与 Fubini 定理

重积分化成累次积分分两步：先把两边的 $\sigma$-代数拼成乘积 $\sigma$-代数，用截面测度定义乘积测度；再用两次单调收敛定理把非负函数的积分拆成两次一元积分。

!!! abstract "定义 5.1（乘积 $\sigma$-代数与乘积测度）"
    设 $(X,\mathcal M,\mu)$、$(Y,\mathcal N,\nu)$ 为测度空间。称 $\mathcal M\otimes\mathcal N=\sigma\big(\{A\times B:A\in\mathcal M,B\in\mathcal N\}\big)$ 为**乘积 $\sigma$-代数**（product $\sigma$-algebra）；对 $E\in\mathcal M\otimes\mathcal N$ 定义**截面** $E_x=\{y:(x,y)\in E\}$、$E^y=\{x:(x,y)\in E\}$，并令 $(\mu\times\nu)(E)=\int_X\nu(E_x)\,d\mu(x)$。可以证明它确为 $\mathcal M\otimes\mathcal N$ 上的测度，且等于 $\int_Y\mu(E^y)\,d\nu(y)$：对示性函数用定理 3.1 验证可数可加性，再对简单函数线性延拓。

!!! abstract "定理 5.1（Tonelli 定理）"
    设 $f\ge0$ 关于 $\mu\times\nu$ 可测。则 $x\mapsto\int f(x,y)\,d\nu(y)$ 与 $y\mapsto\int f(x,y)\,d\mu(x)$ 都可测，且
    
    $$\int_{X\times Y}f\,d(\mu\times\nu)=\int_X\Big(\int_Yf(x,y)\,d\nu(y)\Big)d\mu(x)=\int_Y\Big(\int_Xf(x,y)\,d\mu(x)\Big)d\nu(y).$$
    
??? note "证明"
    **要证**：三重等式与内层函数的可测性。
    
    **已知**：定义 5.1（对示性函数成立）；定义 3.1（简单函数积分）；命题 3.1（积分线性）；定理 3.1（单调收敛）；定理 2.1（简单函数逼近）。
    
    **第一步（示性函数）**：$f=\mathbf 1_E$ 时 $\int f\,d\nu=\nu(E_x)$，三重等式退化为定义 5.1 的截面公式。
    
    **第二步（非负简单函数）**：$f=\sum_ja_j\mathbf 1_{E_j}$ 时，内层积分是第一步结果的有限线性组合，外层积分由积分线性得等式；可测性由有限和保持可测得。
    
    **第三步（一般非负 $f$）**：取 $\varphi_n\uparrow f$ 如定理 2.1；对每个 $x$，由定理 3.1 得 $\int\varphi_n\,d\nu\uparrow\int f\,d\nu$，故 $x\mapsto\int f\,d\nu$ 可测（命题 2.2），且 $\int_X\int_Y\varphi_n\uparrow\int_X\int_Yf$；左边 $\int\varphi_n\uparrow\int f$。两边各用一次定理 3.1 得极限相等。
    
    **结论**：Tonelli 定理成立，非负情形不需要可积性假设。$\square$

!!! abstract "定理 5.2（Fubini 定理）"
    设 $f\in L^1(\mu\times\nu)$。则对几乎每个 $x$，$y\mapsto f(x,y)\in L^1(\nu)$；$x\mapsto\int f(x,y)\,d\nu(y)\in L^1(\mu)$；且定理 5.1 中的三重等式成立（内层积分取几乎处处的值）。

??? note "证明"
    **要证**：内层积分几乎处处有限，且三重等式成立。
    
    **已知**：定理 5.1（非负函数的三重等式）；命题 3.1（积分线性）；$f=f^+-f^-$ 且 $\int f^\pm\le\int|f|<\infty$。
    
    **第一步（对 $|f|$ 用 Tonelli）**：$\int_X\big(\int_Y|f(x,y)|\,d\nu\big)d\mu=\int|f|\,d(\mu\times\nu)<\infty$；若 $X$ 上非负可积函数 $h$ 满足 $\mu(\{h=\infty\})>0$，则 $h\ge n\mathbf 1_{\{h=\infty\}}$ 给出 $\int h\ge n\mu(\{h=\infty\})$，令 $n\to\infty$ 与 $\int h<\infty$ 矛盾；取 $h(x)=\int_Y|f|\,d\nu$ 得 $\int_Y|f(x,y)|\,d\nu<\infty$ 对几乎每个 $x$ 成立。
    
    **第二步（对 $f^\pm$ 用 Tonelli）**：两个非负函数的积分有限，故 $x\mapsto\int f^\pm(x,y)\,d\nu\in L^1(\mu)$，且各自累次积分等于 $\int f^\pm$。
    
    **第三步（相减）**：在第一步的几乎处处集合上，$\int f\,d\nu=\int f^+\,d\nu-\int f^-\,d\nu$；再对 $x$ 积分，由线性得 $\int_X\int_Yf=\int f^+-\int f^-=\int f$，交换 $X$、$Y$ 后另一累次积分同理。$\square$

## 例题

!!! example "例 1（用控制收敛定理求极限）"
    求 $\displaystyle\lim_{n\to\infty}\int_0^{\infty}\frac{n\sin(x/n)}{x(1+x^{2})}\,dx$。

??? note "解答"
    **目标**：求极限，并验证可交换极限与积分。
    
    **第一步（逐点极限）**：由 $\sin t/t\to1$，$\frac{n\sin(x/n)}{x(1+x^{2})}=\frac{\sin(x/n)}{x/n}\cdot\frac1{1+x^{2}}\to\frac1{1+x^{2}}$。
    
    **第二步（找控制函数）**：由 $|\sin t|\le|t|$ 得 $|n\sin(x/n)|\le x$，故被积函数绝对值不超过 $\frac1{1+x^{2}}$，而它在 $(0,\infty)$ 上可积（值为 $\pi/2$）。
    
    **第三步（交换）**：由定理 4.1，$\lim_n\int=\int\lim=\int_0^{\infty}\frac{dx}{1+x^{2}}=\frac\pi2$。$\square$

!!! example "例 2（用 Tonelli 定理算累次积分）"
    设 $0<a<b$，求 $\displaystyle\int_0^{\infty}\frac{e^{-ax}-e^{-bx}}{x}\,dx$。

??? note "解答"
    **目标**：求积分，并用 Tonelli 定理确认换序合法。
    
    **第一步（写成累次积分）**：$\frac{e^{-ax}-e^{-bx}}{x}=\int_a^{b}e^{-tx}\,dt\ge0$，被积函数在 $(0,\infty)\times(a,b)$ 上非负可测。
    
    **第二步（用 Tonelli 换序）**：$\int_0^{\infty}\int_a^{b}e^{-tx}\,dt\,dx=\int_a^{b}\int_0^{\infty}e^{-tx}\,dx\,dt=\int_a^{b}\frac{dt}{t}=\ln\frac ba$。
    
    **第三步（说明合法性）**：非负性保证定理 5.1 适用，无需事先证明可积；结论有限反过来说明原积分收敛。$\square$

## 习题

1. 设 $f_n$ 可测且 $\sum_{n=1}^{\infty}\int|f_n|\,d\mu<\infty$。证明 $\sum_nf_n$ 几乎处处绝对收敛，且 $\int\big(\sum_nf_n\big)d\mu=\sum_n\int f_n\,d\mu$。
2. 在 $f_n=n\mathbf 1_{(0,1/n)}$（定义在 $(0,1)$ 上）上，单调收敛定理与控制收敛定理分别违反哪条假设？

??? note "习题答案"
    **1.** 令 $g=\sum_n|f_n|$，则 $\int g\,d\mu=\sum_n\int|f_n|<\infty$（对部分和用定理 3.1），故 $g<\infty$ 几乎处处，即 $\sum_nf_n$ 几乎处处绝对收敛。对部分和 $S_N=\sum_{n\le N}f_n$ 用 $|S_N|\le g$ 与定理 4.1 得 $\int S_N\to\int\sum_nf_n$，而 $\int S_N=\sum_{n\le N}\int f_n\to\sum_n\int f_n$。
    
    **2.** $f_n\to0$ 处处成立，但固定 $x$ 时 $f_n(x)=n$ 只在 $n<1/x$ 时成立，之后掉回 $0$，故 $f_n$ 不单调，定理 3.1 的单调假设被违反；若 $|f_n|\le g$ 处处成立，则对一切 $n<1/x$ 有 $g(x)\ge n$，于是 $x<1/2$ 时 $g(x)\ge\lceil1/x\rceil-1\ge\frac1{2x}$，而 $\frac1{2x}$ 在 $(0,1/2)$ 上不可积，与 $g$ 可积矛盾，定理 4.1 的控制假设也被违反。

## 相关页面

- [L^p 空间与 Fourier 变换](lp-fourier.md)：用本页的积分定义 $L^p$ 范数，并由本页的收敛定理与 Fubini 定理证明 Plancherel。
- [测度的构造：从外测度到可测集](measure-construction.md)：本页第 1 节外测度与可测集构造的展开版，编号不同，构造细节在该页展开。
- [积分收敛定理：把极限搬进积分号](convergence-theorems.md)：本页第 3、4 节收敛定理的展开版，按逐点、依测度、平均收敛组织并补 Vitali 与 Riesz 子列定理，编号不同。
- [乘积测度与重积分](product-measure.md)：本页第 5 节 Tonelli/Fubini 的展开版，含截面测度、卷积与分布函数，编号不同。
- [向量范数与矩阵范数](../numerical-linear-algebra/norms.md)：有限维的 $p$ 范数与算子范数，与 $L^p$ 的 Minkowski 不等式同源。
