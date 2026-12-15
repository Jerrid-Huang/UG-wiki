# 随机样本的性质

同一量重复观测 $n$ 次，最自然的模型是这 $n$ 个值独立同分布。本页从这一模型出发，建立样本均值与样本方差的矩和抽样分布，处理正态总体下 $\chi^2$、$t$、$F$ 的精确分布，最后给出次序统计量的分布。

!!! tip "前置与后续"
    前置：独立性与联合分布见[随机变量与常见分布](../probability/foundations-random-variables.md)，期望、方差与矩母函数见[矩、大数律与中心极限定理](../probability/foundations-moments-limits.md)；统计量与无偏性的语言见[统计推断基础](../probability/statistical-inference.md)。
    后续：样本均值的大样本行为见[大样本理论](asymptotic-theory.md)；用抽样生成随机样本见[蒙特卡罗方法](../../ml/monte-carlo.md)。

## 1. 随机样本模型

对同一观测量重复 $n$ 次，各次观测互不影响且服从同一分布。把这两点写成数学条件，就是本页所有结论的出发点。

!!! abstract "定义 1.1（随机样本）"
    若随机变量 $X_1,\dots,X_n$ 相互独立且具有相同的边缘概率密度（或概率质量函数）$f(x)$，则称它们是来自总体 $f(x)$ 的**大小为 $n$ 的随机样本**，也称独立同分布（iid）随机变量。样本的联合概率密度（或概率质量函数）为
    
    $$f(x_1,\dots,x_n)=\prod_{i=1}^n f(x_i).$$
    
    当总体属于参数族时记边缘密度为 $f(x\mid\theta)$，联合密度为 $\prod_{i=1}^n f(x_i\mid\theta)$。

有限总体 $\{x_1,\dots,x_N\}$ 上有放回抽样每次都在全部 $N$ 个值中抽取，正是定义 1.1 的模型；无放回抽样则不然：边缘分布仍均匀，但观测之间彼此牵制，只有 $N$ 远大于 $n$ 时才可以近似按 iid 处理。

!!! abstract "命题 1.1（无放回抽样的边缘分布）"
    从有限总体 $\{x_1,\dots,x_N\}$ 中无放回抽取 $n\le N$ 个，则每个 $X_i$ 都服从总体上的均匀分布 $P(X_i=x)=1/N$，但当 $N>1$ 时 $X_1,\dots,X_n$ 不相互独立。

??? note "证明"
    **要证**：每个 $X_i$ 的边缘分布均匀，且样本不独立。
    
    **已知**：每次从尚未抽出的值中等概率抽取（第一次 $1/N$，第二次 $1/(N-1)$，以此类推）。
    
    **第一步**：交换任意两次抽取不改变样本的联合分布，故各次抽取的边缘分布相同；第一次显然均匀，于是 $P(X_i=x)=1/N$ 对一切 $i$ 成立。
    
    **第二步**：取互异值 $x\ne y$。已知 $X_1=x$ 时 $X_2$ 不能再取 $x$，故 $P(X_2=x\mid X_1=x)=0$；又 $P(X_2=x\mid X_1=y)=1/(N-1)>0$。条件分布依赖 $X_1$，故 $X_1,X_2$ 不独立。
    
    **结论**：边缘同分布但不独立；当 $N\to\infty$、$n$ 固定时第二步的条件概率趋于 $1/N$，可近似当作 iid。$\square$

## 2. 统计量与样本的矩

拿到样本后首先把它压缩成少数几个数；最常用的是均值与方差。下面先算它们的矩，再讨论抽样分布。

!!! abstract "定义 2.1（统计量与抽样分布）"
    设 $T(x_1,\dots,x_n)$ 是定义在样本空间上的实值或向量值函数，且表达式中不含未知参数，则称 $Y=T(X_1,\dots,X_n)$ 为**统计量**，$Y$ 的概率分布称为 $Y$ 的**抽样分布**。

!!! abstract "定义 2.2（样本均值与样本方差）"
    随机样本的**样本均值**与**样本方差**分别定义为
    
    $$\bar X=\frac{1}{n}\sum_{i=1}^n X_i,\qquad S^2=\frac{1}{n-1}\sum_{i=1}^n\big(X_i-\bar X\big)^2,$$
    
    样本标准差为 $S=\sqrt{S^2}$。

!!! abstract "定理 2.1（离差平方和的分解）"
    对任意实数 $x_1,\dots,x_n$ 及任意 $a\in\mathbb R$，有
    
    $$\sum_{i=1}^n(x_i-a)^2=\sum_{i=1}^n(x_i-\bar x)^2+n(\bar x-a)^2.$$
    
    因此左端在 $a=\bar x$ 处取最小值 $\sum_i(x_i-\bar x)^2$；取 $a=0$ 得
    
    $$(n-1)s^2=\sum_{i=1}^n x_i^2-n\bar x^2.$$

??? note "证明"
    **要证**：上述两个恒等式。
    
    **已知**：$\bar x=\frac1n\sum_i x_i$，故 $\sum_i(x_i-\bar x)=0$。
    
    **第一步**：在 $(x_i-a)$ 中加减 $\bar x$ 并展开平方，交叉项因 $\sum_i(x_i-\bar x)=0$ 消失，得第一个恒等式。
    
    **第二步**：右端 $n(\bar x-a)^2\ge0$，仅在 $a=\bar x$ 时为零，故最小值为 $\sum_i(x_i-\bar x)^2$。令 $a=0$ 并乘以 $n-1$ 即得第二式。
    
    **结论**：$\square$

!!! abstract "定理 2.2（样本均值与样本方差的矩）"
    设随机样本 $X_1,\dots,X_n$（$n\ge2$）来自期望为 $\mu$、方差为 $\sigma^2<\infty$ 的总体，则
    
    $$\mathbb E\bar X=\mu,\qquad \operatorname{Var}\bar X=\frac{\sigma^2}{n},\qquad \mathbb E S^2=\sigma^2.$$

??? note "证明"
    **要证**：三个等式。
    
    **已知**：$\mathbb EX_i=\mu$、$\operatorname{Var}X_i=\sigma^2$，故 $\mathbb EX_i^2=\sigma^2+\mu^2$；$X_i$ 相互独立。
    
    **第一步**：由期望的线性性与同分布，$\mathbb E\bar X=\frac1n\sum_i\mu=\mu$；由独立变量方差可加，$\operatorname{Var}\bar X=\frac1{n^2}\sum_i\sigma^2=\frac{\sigma^2}{n}$。
    
    **第二步**：以定理 2.1 中 $a=0$ 的恒等式写作 $S^2=\frac{1}{n-1}(\sum_iX_i^2-n\bar X^2)$，取期望：
    
    $$\mathbb E S^2=\frac{1}{n-1}\left(n(\sigma^2+\mu^2)-n\left(\frac{\sigma^2}{n}+\mu^2\right)\right)=\sigma^2.$$
    
    **结论**：$\bar X$ 与 $S^2$ 分别是 $\mu$、$\sigma^2$ 的无偏估计；分母改用 $n$ 时期望为 $\frac{n-1}{n}\sigma^2$。$\square$

## 3. 和的抽样分布

样本均值是 $X_1+\cdots+X_n$ 的缩放，因此只需会求和的分布：矩母函数把独立和变成乘积；当矩母函数不存在时用卷积。

!!! abstract "定理 3.1（样本均值的矩母函数）"
    设总体矩母函数 $M_X(t)$ 存在，则
    
    $$M_{\bar X}(t)=\left[M_X(t/n)\right]^n.$$

??? note "证明"
    **要证**：等式成立。
    
    **已知**：$M_X(t)=\mathbb Ee^{tX}$；$X_i$ 独立同分布。
    
    **第一步**：$t\bar X=(t/n)\sum_iX_i$，故 $\mathbb Ee^{t\bar X}=\mathbb E\prod_i e^{(t/n)X_i}$。
    
    **第二步**：独立性把乘积的期望拆开，每个因子都是 $M_X(t/n)$，共 $n$ 个，故 $M_{\bar X}(t)=[M_X(t/n)]^n$。
    
    **结论**：$\square$

若 $X_i\sim N(\mu,\sigma^2)$，上式立刻给出 $\bar X\sim N(\mu,\sigma^2/n)$；若 $X_i$ 来自形状参数 $\alpha$、尺度参数 $\beta$ 的伽玛分布，则 $\bar X$ 服从参数为 $(n\alpha,\beta/n)$ 的伽玛分布。矩母函数不存在时，用下面的卷积。

!!! abstract "定理 3.2（和的卷积公式）"
    设 $X,Y$ 独立，密度分别为 $f_X,f_Y$，则 $Z=X+Y$ 的密度为
    
    $$f_Z(z)=\int_{-\infty}^{+\infty}f_X(w)f_Y(z-w)\,\mathrm dw.$$

??? note "证明"
    **要证**：$Z$ 的密度表达式。
    
    **已知**：$X,Y$ 的联合密度为 $f_X(x)f_Y(y)$。
    
    **第一步**：作变量替换 $(x,y)\mapsto(z,w)=(x+y,x)$，逆变换为 $x=w$、$y=z-w$，雅可比行列式为 $1$，故 $(Z,W)$ 的联合密度为 $f_X(w)f_Y(z-w)$。
    
    **第二步**：对 $w$ 积分消去 $W$，即得 $Z$ 的边缘密度。
    
    **结论**：卷积公式成立。$\square$

位置-尺度族里还能再省：若 $X_i=\mu+\sigma Z_i$，其中 $Z_i$ 来自标准密度 $f(z)$ 的随机样本，则 $\bar X=\mu+\sigma\bar Z$。于是只需对标准分布求 $\bar Z$ 的分布，参数 $\mu,\sigma$ 只负责最后的平移与缩放。两个独立柯西分布之和仍是柯西分布：若 $U\sim\mathrm{Cauchy}(0,\sigma)$、$V\sim\mathrm{Cauchy}(0,\tau)$ 独立，则 $U+V\sim\mathrm{Cauchy}(0,\sigma+\tau)$。因此来自 $\mathrm{Cauchy}(0,1)$ 的 $n$ 个样本，其均值 $\bar X$ 仍服从 $\mathrm{Cauchy}(0,1)$，与 $n$ 无关——这与方差有限时 $\operatorname{Var}\bar X=\sigma^2/n$ 形成鲜明对照。

指数族把和的分布写成同类形式：若总体密度为

$$f(x\mid\theta)=h(x)c(\theta)\exp\left(\sum_{i=1}^kw_i(\theta)t_i(x)\right),$$

则 $T_i=\sum_{j=1}^nt_i(X_j)$ 的联合密度仍含相同的 $c(\theta)$ 与 $w_i(\theta)$，只是 $c(\theta)$ 变为 $[c(\theta)]^n$、指数中的 $t_i$ 换成 $T_i$。这里要求 $(w_1(\theta),\dots,w_k(\theta))$ 随 $\theta$ 变化时其像含有 $\mathbb R^k$ 的开子集；否则如曲指数族，$T$ 仍充分却可能不再完备。

!!! abstract "定理 3.3（指数族的充分统计量之和）"
    设总体的密度具有上述指数族形式，并定义 $T_i=\sum_{j=1}^nt_i(X_j)$。若 $w(\Theta)$ 含 $\mathbb R^k$ 中的开集，则 $T=(T_1,\dots,T_k)$ 的联合密度（或质量函数）为
    
    $$f_T(u_1,\dots,u_k\mid\theta)=H(u_1,\dots,u_k)[c(\theta)]^n\exp\left(\sum_{i=1}^kw_i(\theta)u_i\right),$$
    
    其中 $H$ 只依赖 $(u_1,\dots,u_k)$，$c$ 与 $w_i$ 与原族一致。

## 4. 正态总体的抽样分布

正态总体有不可替代的好处：样本均值与样本方差独立，它们的组合精确给出 $\chi^2$、$t$、$F$ 三种分布。

!!! abstract "引理 4.1（$\chi^2$ 分布的可加性）"
    若 $Z\sim N(0,1)$，则 $\chi_1^2$ 是 $Z^2$ 的分布；若 $V_1,\dots,V_n$ 独立且 $V_i\sim\chi_{p_i}^2$，则 $V_1+\cdots+V_n\sim\chi_{p_1+\cdots+p_n}^2$。特别地，$n$ 个独立标准正态变量的平方和服从 $\chi_n^2$。

!!! abstract "定理 4.1（正态样本的均值与方差）"
    设随机样本 $X_1,\dots,X_n$ 来自 $N(\mu,\sigma^2)$，$n\ge2$。则 (a) $\bar X$ 与 $S^2$ 相互独立；(b) $\bar X\sim N(\mu,\sigma^2/n)$；(c) $(n-1)S^2/\sigma^2\sim\chi_{n-1}^2$。

??? note "证明"
    **要证**：上述三条。
    
    **已知**：$X_i$ 独立同分布 $N(\mu,\sigma^2)$；引理 4.1；取正交矩阵 $O$，第一行为 $n^{-1/2}(1,\dots,1)$。
    
    **第一步**：令 $Y=O(X-\mu\mathbf 1)$。正交变换把协方差阵 $\sigma^2I$ 仍变为 $\sigma^2I$，故 $Y_1,\dots,Y_n$ 独立同分布 $N(0,\sigma^2)$；又 $Y_1=n^{-1/2}\sum_i(X_i-\mu)=\sqrt n(\bar X-\mu)$。
    
    **第二步**：由正交性 $\sum_i(X_i-\mu)^2=\sum_iY_i^2$，而 $\sum_i(X_i-\mu)^2=\sum_i(X_i-\bar X)^2+n(\bar X-\mu)^2$，相减得
    
    $$\sum_{i=1}^n(X_i-\bar X)^2=\sum_{i=2}^nY_i^2.$$
    
    **第三步**：$Y_1$ 与 $(Y_2,\dots,Y_n)$ 独立，而 $\bar X=\mu+Y_1/\sqrt n$ 与 $S^2=\frac{1}{n-1}\sum_{i=2}^nY_i^2$ 分属两组，故 (a) 成立。由 $Y_1/\sqrt n\sim N(0,\sigma^2/n)$ 得 (b)；由 $\sum_{i=2}^n(Y_i/\sigma)^2=(n-1)S^2/\sigma^2$ 及引理 4.1 得 (c)。
    
    **结论**：$\square$

更一般地，若 $U=\sum_j a_jX_j$、$V=\sum_j b_jX_j$ 是独立正态变量的线性组合，则 $\operatorname{Cov}(U,V)=\sigma^2\sum_j a_jb_j$，且 $U,V$ 独立当且仅当该协方差为零；对正态向量逐对验证即得两组线性形式独立。这是正态密度中交叉项消失的直接推论。

!!! abstract "定义 4.1（学生 $t$ 分布）"
    设 $U\sim N(0,1)$、$V\sim\chi_p^2$ 且独立，则 $T=U/\sqrt{V/p}$ 服从自由度为 $p$ 的**学生 $t$ 分布**，记 $T\sim t_p$，密度为
    
    $$f_T(t)=\frac{\Gamma\left(\frac{p+1}{2}\right)}{\Gamma\left(\frac p2\right)\sqrt{p\pi}}\left(1+\frac{t^2}{p}\right)^{-\frac{p+1}{2}},\qquad -\infty<t<+\infty.$$
    
    当 $X_1,\dots,X_n$ 为 $N(\mu,\sigma^2)$ 的样本时，统计量 $\frac{\bar X-\mu}{S/\sqrt n}$ 可写成 $[(\bar X-\mu)/(\sigma/\sqrt n)]/\sqrt{[(n-1)S^2/\sigma^2]/(n-1)}$：分子为 $N(0,1)$，分母为 $\sqrt{\chi^2_{n-1}/(n-1)}$，由定理 4.1 二者独立，故服从 $t_{n-1}$。其矩为 $\mathbb ET_p=0$（$p>1$）、$\operatorname{Var}T_p=\frac{p}{p-2}$（$p>2$），$t_1$ 即柯西分布。

!!! abstract "定义 4.2（$F$ 分布）"
    设 $V_1\sim\chi_p^2$、$V_2\sim\chi_q^2$ 独立，则 $F=\frac{V_1/p}{V_2/q}$ 服从自由度为 $p,q$ 的 **Snedecor $F$ 分布**，记 $F\sim F_{p,q}$，密度为
    
    $$f_F(x)=\frac{\Gamma\left(\frac{p+q}{2}\right)}{\Gamma\left(\frac p2\right)\Gamma\left(\frac q2\right)}\left(\frac pq\right)^{\frac p2}\frac{x^{\frac p2-1}}{\left(1+\frac pq x\right)^{\frac{p+q}{2}}},\qquad x>0.$$
    
    两个独立正态总体（样本量分别为 $n,m$）的样本方差之比满足 $\frac{S_X^2/\sigma_X^2}{S_Y^2/\sigma_Y^2}\sim F_{n-1,m-1}$；当 $q>2$ 时 $\mathbb EF_{p,q}=q/(q-2)$。

!!! abstract "定理 4.2（$F$ 分布的基本关系）"
    (a) $X\sim F_{p,q}$ 则 $1/X\sim F_{q,p}$；(b) $X\sim t_q$ 则 $X^2\sim F_{1,q}$；(c) $X\sim F_{p,q}$ 则 $\frac{(p/q)X}{1+(p/q)X}\sim\mathrm{Beta}(p/2,q/2)$。

## 5. 次序统计量

均值与方差依赖具体数值，而极值、中位数只依赖大小次序。它们在稳健性和极端事件分析中不可替代；下面给出它们的精确分布。

!!! abstract "定义 5.1（次序统计量）"
    将随机样本 $X_1,\dots,X_n$ 按升序排列为 $X_{(1)}\le\cdots\le X_{(n)}$，称它们为**次序统计量**。其中 $X_{(1)}=\min_iX_i$、$X_{(n)}=\max_iX_i$；样本极差 $R=X_{(n)}-X_{(1)}$；样本中位数 $M$ 在 $n$ 为奇数时取 $X_{((n+1)/2)}$，在 $n$ 为偶数时取 $\frac12(X_{(n/2)}+X_{(n/2+1)})$。若总体连续，则样本取值互异的概率为 $1$，可设 $X_{(1)}<\cdots<X_{(n)}$。

!!! abstract "定理 5.1（离散总体的次序统计量分布）"
    设总体取值 $x_1<x_2<\cdots$，概率质量函数 $P(X=x_i)=p_i$，记 $P_i=p_1+\cdots+p_i$、$P_0=0$。则
    
    $$P\big(X_{(j)}\le x_i\big)=\sum_{k=j}^n\binom nkP_i^k(1-P_i)^{n-k},$$
    
    $$P\big(X_{(j)}=x_i\big)=\sum_{k=j}^n\binom nk\left[P_i^k(1-P_i)^{n-k}-P_{i-1}^k(1-P_{i-1})^{n-k}\right].$$

??? note "证明"
    **要证**：两式。
    
    **已知**：$X_1,\dots,X_n$ 独立同分布；令 $Y$ 为样本中小于等于 $x_i$ 的观测个数。
    
    **第一步**：每个观测不超过 $x_i$ 的概率为 $P_i$ 且彼此独立，故 $Y\sim\mathrm{Binomial}(n,P_i)$。
    
    **第二步**：$X_{(j)}\le x_i$ 等价于至少有 $j$ 个观测不超过 $x_i$，即 $Y\ge j$，得第一式。第二式由 $P(X_{(j)}=x_i)=P(X_{(j)}\le x_i)-P(X_{(j)}\le x_{i-1})$ 及 $P_0=0$ 得到，$i=1$ 时同样成立。
    
    **结论**：$\square$

!!! abstract "定理 5.2（单个次序统计量的密度）"
    设总体连续，累积分布函数 $F_X$ 与密度 $f_X$，则
    
    $$f_{X_{(j)}}(x)=\frac{n!}{(j-1)!(n-j)!}\,f_X(x)\big[F_X(x)\big]^{j-1}\big[1-F_X(x)\big]^{n-j}.$$

??? note "证明"
    **要证**：$f_{X_{(j)}}$ 为上式。
    
    **已知**：$Y$ 为样本中小于等于 $x$ 的个数，$Y\sim\mathrm{Binomial}(n,F_X(x))$。
    
    **第一步**：$F_{X_{(j)}}(x)=P(Y\ge j)=\sum_{k=j}^n\binom nkF^k(1-F)^{n-k}$，其中 $F=F_X(x)$。
    
    **第二步**：对 $x$ 求导，利用 $\binom nk k=n\binom{n-1}{k-1}$ 与 $\binom nk(n-k)=n\binom{n-1}{k}$，相邻和式相消，只余 $k=j$ 的边界项，即上式的密度。
    
    **结论**：$\square$

!!! abstract "定理 5.3（两个次序统计量的联合密度）"
    设总体连续，$1\le i<j\le n$，则对 $-\infty<u<v<+\infty$，
    
    $$f_{X_{(i)},X_{(j)}}(u,v)=\frac{n!}{(i-1)!(j-i-1)!(n-j)!}f_X(u)f_X(v)\big[F_X(u)\big]^{i-1}\big[F_X(v)-F_X(u)\big]^{j-i-1}\big[1-F_X(v)\big]^{n-j}.$$

??? note "证明"
    **要证**：联合密度公式。
    
    **已知**：总体连续；取 $u<u+\varepsilon<v<v+\delta$，把实轴分成五段 $(-\infty,u]$、$(u,u+\varepsilon]$、$(u+\varepsilon,v]$、$(v,v+\delta]$、$(v+\delta,+\infty)$。
    
    **第一步**：事件 $X_{(i)}\in(u,u+\varepsilon]$ 且 $X_{(j)}\in(v,v+\delta]$ 等价于五段中的观测个数依次为 $i-1,1,j-i-1,1,n-j$；由多项分布，其概率为
    
    $$\frac{n!}{(i-1)!(j-i-1)!(n-j)!}\big[F_X(u)\big]^{i-1}\big[f_X(u)\varepsilon+o(\varepsilon)\big]\big[F_X(v)-F_X(u)\big]^{j-i-1}\big[f_X(v)\delta+o(\delta)\big]\big[1-F_X(v)\big]^{n-j}.$$
    
    **第二步**：此概率也是联合密度在矩形上的积分；除以 $\varepsilon\delta$ 后令 $\varepsilon,\delta\downarrow0$，即得该式。
    
    **结论**：$\square$

所有次序统计量的联合密度更简单：

$$f_{X_{(1)},\dots,X_{(n)}}(x_1,\dots,x_n)=n!\prod_{i=1}^nf_X(x_i),\qquad x_1<\cdots<x_n,$$

因为 $n!$ 种排列给出同一组次序统计量。极值的分布直接可得：$P(X_{(n)}\le x)=F_X(x)^n$、$P(X_{(1)}>x)=[1-F_X(x)]^n$。

!!! abstract "推论 5.1（均匀样本的次序统计量）"
    若 $X_1,\dots,X_n$ 来自 $U(0,1)$，则 $X_{(j)}\sim\mathrm{Beta}(j,n-j+1)$，等价地
    
    $$f_{X_{(j)}}(x)=\frac{n!}{(j-1)!(n-j)!}x^{j-1}(1-x)^{n-j},\quad 0<x<1,$$
    
    且 $\mathbb EX_{(j)}=\frac{j}{n+1}$、$\operatorname{Var}X_{(j)}=\frac{j(n-j+1)}{(n+1)^2(n+2)}$。更一般地，对连续分布 $F_X$，有 $F_X(X_{(j)})\sim\mathrm{Beta}(j,n-j+1)$。

## 例题

!!! example "例 1.1（有限总体的无放回抽样）"
    从 $\{1,\dots,1000\}$ 中无放回抽取 $n=10$ 个数。求这 $10$ 个数都大于 $200$ 的概率，并与按 iid 有放回抽样算出的值比较。

??? note "解答"
    按 iid 模型，单次 $P(X>200)=800/1000=0.8$，故全部大于 $200$ 的概率为 $0.8^{10}\approx0.107374$。
    
    准确计算：令 $Y$ 为样本中大于 $200$ 的个数，则 $Y$ 服从超几何分布（$N=1000$、$M=800$、抽取 $10$ 个），
    
    $$\Pr(Y=10)=\frac{\binom{800}{10}}{\binom{1000}{10}}=\prod_{k=0}^{9}\frac{800-k}{1000-k}\approx0.106164.$$
    
    两者相对差约 $1\%$，因为 $n/N=0.01$ 很小，iid 近似可用。

!!! example "例 2.1（均匀样本的中位数与最大值）"
    设 $X_1,\dots,X_5$ 独立同分布 $U(0,1)$。求 $X_{(3)}$ 的密度、期望与方差，以及 $\Pr(X_{(5)}\le0.9)$。

??? note "解答"
    由推论 5.1，$X_{(3)}\sim\mathrm{Beta}(3,3)$：
    
    $$f_{X_{(3)}}(x)=\frac{5!}{2!2!}x^2(1-x)^2=30x^2(1-x)^2,\quad 0<x<1.$$
    
    故 $\mathbb EX_{(3)}=\frac36=\frac12$，$\operatorname{Var}X_{(3)}=\frac{3\cdot3}{6^2\cdot7}=\frac1{28}$。又 $\Pr(X_{(5)}\le x)=x^5$，所以 $\Pr(X_{(5)}\le0.9)=0.9^5\approx0.59049$。

!!! example "例 3.1（柯西样本的均值不集中）"
    设 $X_1,\dots,X_n$ 独立同分布 $\mathrm{Cauchy}(0,1)$，密度为 $f(x)=\frac1{\pi(1+x^2)}$。证明 $\bar X\sim\mathrm{Cauchy}(0,1)$，求 $\Pr(|\bar X|\le1)$，并解释它为何与 $\operatorname{Var}\bar X=\sigma^2/n$ 不矛盾。

??? note "解答"
    标准柯西分布的特征函数为 $\varphi_X(t)=e^{-|t|}$（矩母函数不存在）。特征函数对独立和相乘，故
    
    $$\varphi_{\bar X}(t)=\left[\varphi_X(t/n)\right]^n=e^{-n|t/n|}=e^{-|t|},$$
    
    这正是标准柯西的特征函数，所以 $\bar X\sim\mathrm{Cauchy}(0,1)$，与 $n$ 无关。于是 $\Pr(|\bar X|\le1)=\frac1\pi\int_{-1}^1\frac{\mathrm dx}{1+x^2}=\frac12$。柯西分布的期望和方差不存在，定理 2.2 的前提 $\sigma^2<\infty$ 不成立，公式 $\sigma^2/n$ 自然不能套用。

## 习题

1. 设 $X_1,\dots,X_n$ 来自均值 $\mu$、方差 $\sigma^2$ 的总体，定义 $\tilde S^2=\frac1n\sum_{i=1}^n(X_i-\bar X)^2$。求 $\mathbb E\tilde S^2$，并说明分母为何取 $n-1$。
2. 设 $X_1,X_2,X_3$ 独立同分布 $N(0,1)$。求 $P\left(\left|\frac{\sqrt3\,\bar X}{S}\right|>\sqrt2\right)$。（提示：$t_2$ 的分布函数为 $F(t)=\frac12+\frac{t}{2\sqrt{2+t^2}}$。）
3. 设 $X_1,\dots,X_n$ 独立同分布 $U(0,1)$。求 $X_{(1)}$ 的密度、期望及 $P(X_{(1)}>0.5)$。

??? note "习题答案"
    1. 定理 2.2 的第二步给出 $\mathbb E\sum_i(X_i-\bar X)^2=(n-1)\sigma^2$，故 $\mathbb E\tilde S^2=\frac{n-1}{n}\sigma^2$；用 $n-1$ 才有 $\mathbb ES^2=\sigma^2$，即无偏性。
    
    2. 由定理 4.1 与定义 4.1，$T=\sqrt3\,\bar X/S\sim t_2$。于是 $P(|T|>\sqrt2)=2\big(1-F(\sqrt2)\big)=2\big(1-\frac12-\frac{\sqrt2}{2\sqrt4}\big)=1-\frac{\sqrt2}{2}$。
    
    3. 由定理 5.2 取 $j=1$，$f_{X_{(1)}}(x)=n(1-x)^{n-1}$（$0<x<1$），故 $\mathbb EX_{(1)}=\int_0^1xn(1-x)^{n-1}\,\mathrm dx=\frac1{n+1}$，$P(X_{(1)}>0.5)=(1-0.5)^n=2^{-n}$。

## 相关页面

- [统计推断](index.md)：本子模块的阅读顺序与总览。
- [统计推断基础](../probability/statistical-inference.md)：样本、统计量、点估计与估计的评价。
- [母函数、特征函数与极限定理](../probability/generating-functions.md)：矩母函数、特征函数与和的分布。
- [随机变量与常见分布](../probability/foundations-random-variables.md)：正态、伽玛、贝塔等分布的定义与变换。
- [大样本理论](asymptotic-theory.md)：样本均值依概率收敛与中心极限定理。
- [充分统计量与 Cramér–Rao 下界](sufficiency-crlb.md)：样本均值与方差作为统计量的信息压缩。
