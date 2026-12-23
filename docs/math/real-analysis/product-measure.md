# 乘积测度与重积分

一元积分把「面积」变成「原函数之差」，多元积分则要先把一维的测度乘成高维的测度，而矩体的体积必须满足 $|I\times J|=|I|\cdot|J|$，其余由 Carathéodory 扩张决定。真正的问题是换序：重积分能不能拆成两次一元积分？本页先给出乘积 $\sigma$-代数与乘积测度的构造，再证明 Tonelli 与 Fubini 定理，最后用截面测度处理图形与卷积；同一批结论的紧凑路线见[测度与积分](measure-integral.md)，本页展开证明且编号独立。

!!! tip "前置与后续"
    - 前置：[测度的构造：从外测度到可测集](measure-construction.md) 的 Carathéodory 扩张与等测包、[积分收敛定理：把极限搬进积分号](convergence-theorems.md) 的 Levi 引理与控制收敛，是本页全部证明的工具。
    - 后续：[L^p 空间与 Fourier 变换](lp-fourier.md) 在卷积与 Plancherel 定理中交换二重积分次序；[重积分与场论公式](../calculus/multiple-integrals.md) 在 Riemann 可积函数上建立累次积分公式，与本页结论对应。

## 1. 乘积空间与乘积测度

把 $\mathbb{R}^n$ 写成 $\mathbb{R}^p\times\mathbb{R}^q$，$n=p+q$，点记作 $(x,y)$。矩体 $I\times J$（$I\subset\mathbb{R}^p$、$J\subset\mathbb{R}^q$ 为矩体）的体积只能是 $|I|\cdot|J|$：把 $I$ 分成 $m$ 份、$J$ 分成 $k$ 份，小矩体个数是 $mk$，体积相加正好给出乘积。这条乘法规则决定了整个乘积测度。

!!! abstract "定义 1.1（乘积 $\sigma$-代数）"
    设 $\mathcal{B}_p$、$\mathcal{B}_q$ 分别是 $\mathbb{R}^p$、$\mathbb{R}^q$ 的 Borel $\sigma$-代数。称 $\mathcal{B}_p\otimes\mathcal{B}_q=\sigma\big(\{E\times F:E\in\mathcal{B}_p,\ F\in\mathcal{B}_q\}\big)$ 为**乘积 $\sigma$-代数**（product $\sigma$-algebra）。

!!! abstract "命题 1.1（乘积 $\sigma$-代数与 Borel $\sigma$-代数）"
    设 $\mathcal{B}_p$、$\mathcal{B}_q$ 如上。则 $\mathcal{B}_p\otimes\mathcal{B}_q=\mathcal{B}_{p+q}$。

??? note "证明"
    **要证**：两个 $\sigma$-代数互含。
    
    **第一步（$\subset$）**：对 $E\in\mathcal{B}_p$，集合族 $\{E\subset\mathbb{R}^p:E\times\mathbb{R}^q\in\mathcal{B}_{p+q}\}$ 含一切开集（开集乘 $\mathbb{R}^q$ 仍开），且对补与可数并封闭，故含 $\mathcal{B}_p$，即 $E\times\mathbb{R}^q$ 是 Borel 集；同理 $\mathbb{R}^p\times F$ 对 $F\in\mathcal{B}_q$ 是 Borel 集。二者之交 $E\times F$ 是 Borel 集，故生成元全在 $\mathcal{B}_{p+q}$ 中。
    
    **第二步（$\supset$）**：每个开矩体 $I\times J$（$I$、$J$ 为开矩体）属于 $\mathcal{B}_p\otimes\mathcal{B}_q$；$\mathbb{R}^{p+q}$ 中每个开集是可数个端点为有理数的开矩体之并，故开集属于 $\mathcal{B}_p\otimes\mathcal{B}_q$，于是 $\mathcal{B}_{p+q}\subset\mathcal{B}_p\otimes\mathcal{B}_q$。
    
    **结论**：$\mathcal{B}_p\otimes\mathcal{B}_q=\mathcal{B}_{p+q}$。$\square$

!!! abstract "定义 1.2（乘积测度）"
    在矩体 $I\times J$ 上令 $\mu_0(I\times J)=|I|\cdot|J|$（约定 $0\cdot\infty=0$）。矩体全体对有限交封闭，两个矩体的差可分解为有限个不交矩体之并，且 $\mu_0$ 在矩体的有限并上可数可加；由[测度的构造：从外测度到可测集](measure-construction.md) 的定理 3.2 后的说明，其 Carathéodory 扩张给出 $\mathcal{B}_p\otimes\mathcal{B}_q$ 上的测度，记 $m_p\times m_q$，称为**乘积测度**（product measure）；再由该页定理 4.2 的完备化，补上零测集后即得 $\mathbb{R}^{p+q}$ 上的 Lebesgue 测度 $m$。

## 2. Tonelli 定理：非负函数的换序

对非负可测函数，重积分与累次积分相等，不需要任何可积性假设——两边都可能等于 $+\infty$。证明的办法是把函数从示性函数一路「爬」到非负可测函数：先验证矩体与开集，再用等测包处理一般可测集，简单函数用线性性，最后用 Levi 定理取单调极限。

!!! abstract "定理 2.1（Tonelli 定理）"
    设 $f(x,y)$ 是 $\mathbb{R}^p\times\mathbb{R}^q$ 上的非负可测函数。则 (A) 对几乎处处的 $x$，$f(x,\cdot)$ 是 $\mathbb{R}^q$ 上的非负可测函数；(B) $F_f(x)=\int_{\mathbb{R}^q}f(x,y)\,dy$ 在零测集上任意补充定义后可测；(C)
    
    $$\int_{\mathbb{R}^p}F_f(x)\,dx=\int_{\mathbb{R}^p}\!dx\!\int_{\mathbb{R}^q}f(x,y)\,dy=\int_{\mathbb{R}^{p+q}}f\,dxdy=\int_{\mathbb{R}^q}\!dy\!\int_{\mathbb{R}^p}f(x,y)\,dx.$$

??? note "证明"
    **要证**：对每个非负可测 $f$，结论 (A)(B)(C) 成立。
    
    **已知**：命题 1.1、定义 1.2；[测度的构造：从外测度到可测集](measure-construction.md) 的定理 4.2；[积分收敛定理：把极限搬进积分号](convergence-theorems.md) 的定理 2.1（Levi）与定理 4.1（控制收敛）。
    
    **第一步（矩体）**：对矩体 $I\times J$，$F_{\mathbf{1}_{I\times J}}(x)=\mathbf{1}_I(x)|J|$，截面为 $J$ 或空集，故 (A)(B)(C) 直接成立；由测度的有限可加性，有限个不交矩体之并也成立。
    
    **第二步（一般可测集的示性函数）**：先设 $m(E)<\infty$，并记 $S_x=\{y\in\mathbb{R}^q:(x,y)\in S\}$。由[测度的构造：从外测度到可测集](measure-construction.md) 的定理 4.2，写 $E=H\setminus Z$，其中 $H=\bigcap_nG_n$ 为 $G_\delta$ 集（可数个开集之交），可取 $G_n$ 递减开集、$m(G_1)<\infty$，且 $m(Z)=0$。开集是可数个递增的有限矩体并之极限，有限矩体并按端点网分成有限个不交矩体（相差零测边界，不影响几乎处处的截面与积分），故对开集 $G_n$ 用 Levi 定理得 (A)(B)(C)。取开集 $V_n\supset Z$ 使 $m(V_n)<2^{-n}$，则 $\sum_n\int m((V_n)_x)\,dx<\infty$，故 $m((V_n)_x)\to0$ 对几乎处处的 $x$ 成立，于是 $Z_x$ 可测且 $m(Z_x)=0$ 几乎处处。对递减列 $G_n$ 用控制收敛（控制函数 $F_{\mathbf{1}_{G_1}}$ 的积分为 $m(G_1)<\infty$）得 $F_{\mathbf{1}_H}$ 可测且 $\int F_{\mathbf{1}_H}=\lim_nm(G_n)=m(H)$；相减得 $F_{\mathbf{1}_E}$ 可测且积分等于 $m(E)$。若 $m(E)=\infty$，用 $E\cap[-k,k]^{p+q}\uparrow E$ 与 Levi 定理取极限。
    
    **第三步（简单函数）**：设 $f=\sum_{j=1}^N a_j\mathbf{1}_{E_j}$，$a_j\ge0$，$E_j$ 不交可测。由第二步与积分的线性，(A)(B)(C) 成立。
    
    **第四步（一般非负函数）**：取非负简单函数列 $f_k\uparrow f$。对每个 $k$，(A) 的例外集是零测集；可数多个零测集之并仍为零测集，故对几乎处处的 $x$，所有 $(f_k)_x$ 可测，逐点极限保持可测。由 Levi 定理 $F_{f_k}\uparrow F_f$，故 (B)(C) 取极限成立。
    
    **结论**：Tonelli 定理成立，非负情形不需要可积性假设。$\square$

换序对 Riemann 积分并不成立：在 $[0,1]^2$ 中取一个稠密集 $E$，使任一平行于坐标轴的直线至多与 $E$ 交于一点，令 $f=\mathbf{1}_E$。则 $f$ 不是 Riemann 可积的，但两个累次 Riemann 积分都等于 $0$；这说明 Tonelli 定理用的是 Lebesgue 积分的可数可加性，而不是连续性。对照见 [Riemann 积分与重积分](../analysis/riemann-integral.md)。

## 3. Fubini 定理：可积函数的换序

非负性一旦失去，换序就需要可积性作保。办法是拆成正部与负部：$f=f^{+}-f^{-}$，对两个非负函数分别用 Tonelli 定理，再把两个有限的积分相减。以下记 $L^1(\mathbb{R}^n)$ 为关于 Lebesgue 测度可积的函数全体，并记 $\|f\|_1=\int|f|\,dx$。

!!! abstract "定理 3.1（Fubini 定理）"
    设 $f\in L^1(\mathbb{R}^{p+q})$。则 (A) 对几乎处处的 $x$，$f(x,\cdot)\in L^1(\mathbb{R}^q)$；(B) $x\mapsto\int_{\mathbb{R}^q}f(x,y)\,dy$ 属于 $L^1(\mathbb{R}^p)$；(C)
    
    $$\int_{\mathbb{R}^{p+q}}f\,dxdy=\int_{\mathbb{R}^p}\!dx\!\int_{\mathbb{R}^q}f(x,y)\,dy=\int_{\mathbb{R}^q}\!dy\!\int_{\mathbb{R}^p}f(x,y)\,dx.$$

??? note "证明"
    **要证**：三个积分相等且中间量可积。
    
    **已知**：定理 2.1（Tonelli）；[测度与积分](measure-integral.md) 的定义 3.2（$L^1$ 与正负部）。
    
    **第一步（拆正负部）**：$f^{+},f^{-}\ge0$，$|f|=f^++f^-$ 可积，故 $f^\pm$ 都可积。对它们分别用 Tonelli 定理。
    
    **第二步（相减）**：Tonelli 给出 $\int f^{\pm}dxdy=\int dx\int f^{\pm}dy$，且 $F_{f^{\pm}}$ 几乎处处有限（因其积分有限）。
    
    **第三步（得结论）**：$f=f^{+}-f^{-}$，在几乎处处的 $x$ 上 $f(x,\cdot)$ 可积，且 $\int f\,dxdy=\int F_{f^{+}}dx-\int F_{f^{-}}dx=\int dx\int f\,dy$；另一顺序对称。
    
    **结论**：Fubini 定理成立。$\square$

两个累次积分存在且相等，并不能保证 $f$ 可积：Fubini 定理的假设 $f\in L^1$ 是对 $|f|$ 的全局要求。实际计算时若被积函数变号且不知可积性，应先用 $|f|$ 做 Tonelli 判断。

有了 Tonelli 定理，乘积集的测度公式立刻可得。

!!! abstract "定理 3.2（可测乘积集的测度相乘）"
    设 $E\subset\mathbb{R}^p$、$F\subset\mathbb{R}^q$ 可测。则 $E\times F$ 是 $\mathbb{R}^{p+q}$ 中的可测集，且
    
    $$m(E\times F)=m(E)\cdot m(F).$$

??? note "证明"
    **要证**：可测性与测度公式。
    
    **已知**：定义 1.2；定理 2.1；[测度的构造：从外测度到可测集](measure-construction.md) 的定理 4.2。
    
    **第一步（可测性）**：由[测度的构造：从外测度到可测集](measure-construction.md) 的定理 4.2，写 $E=K_E\cup Z_E$、$F=K_F\cup Z_F$，其中 $K_E,K_F$ 是可数个闭集之并，$Z_E,Z_F$ 为零测集。于是 $E\times F$ 与 $K_E\times K_F$ 只差零测集：$Z_E\times\mathbb{R}^q$、$\mathbb{R}^p\times Z_F$ 由 $Z_E,Z_F$ 的零测性为零测集；$K_E\times K_F$ 是可数个闭集之并，故 $E\times F$ 可测。
    
    **第二步（测度）**：$\mathbf{1}_{E\times F}(x,y)=\mathbf{1}_E(x)\mathbf{1}_F(y)$，对非负可测函数 $\mathbf{1}_E(x)\mathbf{1}_F(y)$ 用 Tonelli 定理，得
    
    $$m(E\times F)=\int_{\mathbb{R}^p}\mathbf{1}_E(x)\,dx\int_{\mathbb{R}^q}\mathbf{1}_F(y)\,dy=m(E)m(F).$$
    
    **结论**：可测乘积集的测度等于测度之积。$\square$

## 4. 截面测度与积分的几何意义

Tonelli 定理取 $f=\mathbf{1}_E$，就把「重积分」翻译成「截面的测度积分」。这条截面公式是理解重积分几何意义的钥匙：积分的值就是下方图形的测度。

!!! abstract "定义 4.1（截面）"
    设 $E\subset\mathbb{R}^{p+q}$。对 $x\in\mathbb{R}^p$，称 $E_x=\{y\in\mathbb{R}^q:(x,y)\in E\}$ 为 $E$ 在 $x$ 处的**截面**（section）；对函数 $f$，称 $f_x(y)=f(x,y)$ 为 $f$ 在 $x$ 处的截函数。

!!! abstract "定理 4.1（截面测度公式）"
    设 $E$ 是 $\mathbb{R}^{p+q}$ 中的可测集。则对几乎处处的 $x$，$E_x$ 是 $\mathbb{R}^q$ 中的可测集，$x\mapsto m(E_x)$ 是 $\mathbb{R}^p$ 上的可测函数，且
    
    $$m(E)=\int_{\mathbb{R}^p}m\big(E_x\big)\,dx.$$

??? note "证明"
    **要证**：截面可测且积分公式成立。
    
    **已知**：定理 2.1（Tonelli）。
    
    **第一步（用 Tonelli）**：在 Tonelli 定理中取 $f=\mathbf{1}_E$，则 $F_f(x)=\int\mathbf{1}_E(x,y)\,dy=m(E_x)$。
    
    **第二步（结论）**：由定理 2.1 的 (A)(B)(C) 得 $E_x$ 几乎处处可测、$m(E_x)$ 可测，且 $m(E)=\int F_f(x)\,dx=\int m(E_x)\,dx$。
    
    **结论**：截面公式成立。$\square$

由定理 4.1，$m(E)=0$ 当且仅当对几乎处处的 $x$ 有 $m(E_x)=0$。

!!! abstract "定理 4.2（图形的测度为零）"
    设 $E\subset\mathbb{R}^n$ 可测，$f$ 是 $E$ 上的非负可测函数，$G_f=\{(x,f(x)):x\in E,\ f(x)<\infty\}\subset\mathbb{R}^{n+1}$。则 $m(G_f)=0$。

??? note "证明"
    **要证**：图形可被总测度任意小的集合盖住。
    
    **已知**：定理 3.2；$m^*$ 为 Lebesgue 外测度（[测度的构造：从外测度到可测集](measure-construction.md) 的定义 2.1）。
    
    **第一步（分层）**：先设 $m(E)<\infty$。对 $\varepsilon>0$，令 $E_k=\{x\in E:k\varepsilon\le f(x)<(k+1)\varepsilon\}$，则 $G_f\subset\bigcup_k E_k\times[k\varepsilon,(k+1)\varepsilon]$。
    
    **第二步（估计）**：由定理 3.2，$m(E_k\times[k\varepsilon,(k+1)\varepsilon])=\varepsilon\,m(E_k)$，故 $m^*(G_f)\le\varepsilon\sum_k m(E_k)=\varepsilon\,m(E)$。
    
    **第三步（令 ε 趋于零）**：$\varepsilon$ 任意，得 $m(G_f)=0$。对一般的 $E$，写 $E=\bigcup_j(E\cap\{|x|\le j\})$，每个 $E\cap\{|x|\le j\}$ 上的图形测度为零，可数个零测集之并仍为零测集。
    
    **结论**：图形的测度为零。$\square$

由截面公式，下方区域 $\{(x,y):x\in E,\ 0\le y\le f(x)\}$ 的测度为 $\int_E f(x)\,dx$，这就是「积分是曲边梯形面积」在 Lebesgue 理论中的精确表述。

## 5. 卷积与分布函数

重积分的两个标准应用是**卷积**（convolution）与**分布函数**（distribution function）。卷积把两个一元函数「混合」成一个，$L^1$ 范数不超过范数之积；分布函数把函数的「高度」换成集合的测度，函数绝对值 $p$ 次方的积分可以写成分布函数的加权积分。两者的证明都以 Tonelli 定理为核心，卷积还用到 Lebesgue 测度的平移不变性。

!!! abstract "定理 5.1（卷积的 $L^1$ 估计）"
    设 $f,g\in L^1(\mathbb{R}^n)$。则对几乎处处的 $x$，$(f*g)(x)=\int_{\mathbb{R}^n}f(x-y)g(y)\,dy$ 存在且有限，$f*g\in L^1(\mathbb{R}^n)$，且 $\|f*g\|_1\le\|f\|_1\|g\|_1$。

??? note "证明"
    **要证**：卷积几乎处处存在且范数受控。
    
    **已知**：定理 2.1（Tonelli）；Lebesgue 测度的平移不变性（[测度的构造：从外测度到可测集](measure-construction.md) 的定理 3.1 后的说明）。
    
    **第一步（非负情形）**：设 $f,g\ge0$。对 $\mathbb{R}^n\times\mathbb{R}^n$ 上的非负可测函数 $f(x-y)g(y)$ 用 Tonelli 定理，先对 $y$ 后对 $x$ 积分得
    
    $$\int_{\mathbb{R}^n}(f*g)(x)\,dx=\int_{\mathbb{R}^n}g(y)\,dy\int_{\mathbb{R}^n}f(x-y)\,dx=\|f\|_1\|g\|_1<\infty.$$
    
    故 $(f*g)(x)$ 几乎处处有限。
    
    **第二步（一般情形）**：$|f*g|\le|f|*|g|$，用第一步于 $|f|,|g|$ 即得 $\|f*g\|_1\le\||f|*|g|\|_1=\|f\|_1\|g\|_1$。
    
    **结论**：卷积的 $L^1$ 范数不超过两因子范数之积。$\square$

!!! abstract "定理 5.2（分布函数公式）"
    设 $E\subset\mathbb{R}^n$ 可测，$f$ 在 $E$ 上可测，$f_*(\lambda)=m(\{x\in E:|f(x)|>\lambda\})$。则对 $1\le p<\infty$，
    
    $$\int_E|f(x)|^p\,dx=p\int_0^{\infty}\lambda^{p-1}f_*(\lambda)\,d\lambda.$$

??? note "证明"
    **要证**：将 $|f|^p$ 写成分布函数的积分。
    
    **已知**：定理 2.1（Tonelli）。
    
    **第一步（用 Tonelli）**：对 $E\times(0,\infty)$ 上的非负可测函数 $F(x,\lambda)=p\lambda^{p-1}\mathbf{1}_{\{|f(x)|>\lambda\}}$ 用 Tonelli 定理，先对 $x$ 积分得 $\int_EF(x,\lambda)\,dx=p\lambda^{p-1}f_*(\lambda)$。
    
    **第二步（交换）**：$\int_0^{\infty}p\lambda^{p-1}f_*(\lambda)\,d\lambda=\int_E dx\int_0^{|f(x)|}p\lambda^{p-1}\,d\lambda$。
    
    **第三步（内层积分）**：内层等于 $|f(x)|^p$，故等式成立。
    
    **结论**：分布函数公式成立。$\square$

## 例题

!!! example "例 1（用 Tonelli 计算二重积分）"
    计算 $\displaystyle\int_0^{\infty}\!\!\int_0^{\infty}y\,e^{-(1+x^2)y^2}\,dy\,dx$。

??? note "解答"
    **目标**：求这个累次积分。
    
    **第一步（非负性）**：被积函数非负可测，Tonelli 定理允许任意换序。
    
    **第二步（先对 $y$ 积分）**：$\int_0^{\infty}ye^{-(1+x^2)y^2}\,dy=\dfrac{1}{2(1+x^2)}$，故原积分为 $\dfrac12\int_0^{\infty}\dfrac{dx}{1+x^2}=\dfrac{\pi}{4}$。
    
    **第三步（换序核对）**：先对 $x$ 积分得 $\int_0^{\infty}ye^{-y^2}\cdot\dfrac{\sqrt{\pi}}{2y}\,dy=\dfrac{\sqrt{\pi}}{2}\cdot\dfrac{\sqrt{\pi}}{2}=\dfrac{\pi}{4}$，与第二步一致。$\square$

!!! example "例 2（Fubini 的可积性条件不可省）"
    在 $(0,1)^2$ 上令 $f(x,y)=\dfrac{x^2-y^2}{(x^2+y^2)^2}$，在 $\mathbb{R}^2$ 其余部分令 $f=0$（$f$ 在 $(0,1)^2$ 上连续，故可测）。证明两个累次积分都存在但不相等，并说明 $f\notin L^1(\mathbb{R}^2)$。

??? note "解答"
    **目标**：计算两个累次积分，并检验 Tonelli 定理在 $|f|$ 上发散。
    
    **第一步（先对 $x$ 积分）**：对 $y>0$，由 $\partial_x\big[x/(x^2+y^2)\big]=-f(x,y)$，得 $\int_0^1f(x,y)\,dx=-\dfrac1{1+y^2}$，故 $\int_0^1dy\int_0^1f\,dx=-\dfrac{\pi}{4}$。
    
    **第二步（先对 $y$ 积分）**：对 $x>0$，由 $\partial_y\big[y/(x^2+y^2)\big]=f(x,y)$，得 $\int_0^1f(x,y)\,dy=\dfrac1{1+x^2}$，故 $\int_0^1dx\int_0^1f\,dy=\dfrac{\pi}{4}$。
    
    **第三步（不可积）**：在极坐标下 $f(r\cos\theta,r\sin\theta)=\cos2\theta/r^2$，故 $\int_{(0,1)^2}|f|=\int_0^{\pi/2}|\cos2\theta|\,d\theta\int_0^1\dfrac{dr}{r}=\infty$。于是 Tonelli 定理对 $|f|$ 不适用，两个累次积分不等并不矛盾。$\square$

## 习题

1. 设 $f_1(y,z)$、$f_2(x,z)$、$f_3(x,y)$ 是 $\mathbb{R}^2$ 上的非负可测函数，记 $I_1=\iint f_1\,dydz$、$I_2=\iint f_2\,dxdz$、$I_3=\iint f_3\,dxdy$。证明

    $$\int_{\mathbb{R}^3}f_1(y,z)f_2(x,z)f_3(x,y)\,dxdydz=I_1I_2I_3.$$

2. 设 $f\in L^1(\mathbb{R}^2)$。证明对几乎处处的 $x$，$f(x,\cdot)\in L^1(\mathbb{R})$；再说明「几乎处处」不能改成「处处」，并给出具体构造。

??? note "习题答案"
    **1.** 反复使用 Tonelli 定理：把 $I_1I_2$ 写成 $\iiint f_1(y,z)f_2(x,z)\,dxdydz$，再乘 $I_3$ 并把 $f_3(x,y)$ 并入，得 $\int_{\mathbb{R}^3}f_1f_2f_3\,dxdydz$；每一步被积函数非负，换序合法。
    
    **2.** 对 $|f|$ 用 Tonelli 定理，$\int_{\mathbb{R}}\big(\int_{\mathbb{R}}|f(x,y)|\,dy\big)\,dx=\int|f|<\infty$，故内层积分对几乎处处的 $x$ 有限。反例：令 $g(0,y)=1/y$（$0<y<1$），其余点令 $g=0$；则 $g$ 可测且 $\int|g|=0$（因 $\{0\}\times(0,1)$ 是零测集），故 $g\in L^1(\mathbb{R}^2)$，但在 $x=0$ 处 $\int_{\mathbb{R}}|g(0,y)|\,dy=\int_0^1dy/y=\infty$。

## 相关页面

- [测度的构造：从外测度到可测集](measure-construction.md)：本页的乘积测度由该页定理 3.2 的 Carathéodory 扩张得到，等测包与零测集来自其定理 4.2。
- [L^p 空间与 Fourier 变换](lp-fourier.md)：后续；该页在卷积与 Plancherel 定理中交换二重积分次序，依赖 Fubini 定理。
- [测度与积分](measure-integral.md)：同一批结论的紧凑路线：该页用截面定义乘积测度，只保留 Tonelli、Fubini 的短证；两页编号不同，本页展开构造。
