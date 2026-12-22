# 随机样本的性质

同一量重复观测 $n$ 次，最自然的模型是这 $n$ 个值独立同分布。本页从这一模型出发，建立样本均值与样本方差的矩，处理正态总体下 $\chi^2$、$t$、$F$ 的精确抽样分布，最后给出次序统计量的分布。

!!! tip "前置与后续"
    前置：联合分布与独立性见[多维随机变量](multiple-random-variables.md)，期望、方差与矩母函数见[矩、大数律与中心极限定理](../probability/foundations-moments-limits.md)。
    后续：数据压缩见[数据简化原理（充分性、极小充分、辅助统计量、完备性与指数族）](sufficiency-crlb.md)，估计见[点估计](estimation-mle.md)；本子模块地图见[数理统计](index.md)。

## 1. 随机样本模型：独立同分布与无放回抽样

把“各次观测互不影响且服从同一分布”写成数学条件，就是定义 1.1 的模型。有放回与无放回抽样的差别也在这里显形。

!!! abstract "定义 1.1（随机样本）"
    若随机变量 $X_1,\dots,X_n$ 相互独立且具有相同的边缘概率密度（或概率质量函数）$f(x)$，则称它们是来自总体 $f(x)$ 的**大小为 $n$ 的随机样本**，也称独立同分布（iid）。当总体属于参数族 $\{f(x\mid\theta):\theta\in\Theta\}$ 时，其联合概率密度（或概率质量函数）为
    
    $$f(x_1,\dots,x_n)=\prod_{i=1}^n f(x_i\mid\theta).$$

!!! abstract "命题 1.1（无放回抽样的边缘分布）"
    从有限总体 $\{a_1,\dots,a_N\}$ 中等概率无放回抽取 $n\le N$ 个值 $X_1,\dots,X_n$。则每个 $X_i$ 都服从总体上的均匀分布 $P(X_i=a_j)=1/N$，但当 $N>1$ 且 $n\ge2$ 时它们不相互独立。

??? note "证明"
    **要证**：每个 $X_i$ 的边缘分布均匀，且样本不相互独立。
    
    **已知**：每次从尚未抽出的值中等概率抽取，第一次各值概率为 $1/N$，第二次为 $1/(N-1)$，依此类推。
    
    **第一步**（对称性）：任意交换两次抽取的次序不改变样本的联合分布，故各次抽取的边缘分布相同；第一次抽取均匀，于是 $P(X_i=a_j)=1/N$ 对所有 $i,j$ 成立。
    
    **第二步**（条件分布随前次变化）：取互异值 $a_j\ne a_k$。已知 $X_1=a_j$ 时 $X_2$ 不能再取 $a_j$，故 $P(X_2=a_j\mid X_1=a_j)=0$；而 $P(X_2=a_j\mid X_1=a_k)=1/(N-1)>0$。条件分布依赖 $X_1$，故 $X_1,X_2$ 不相互独立。
    
    **结论**：边缘同分布但不相互独立；当 $N\to\infty$、$n$ 固定时第二步的条件概率趋于 $1/N$，可近似按 iid 处理。$\square$

无放回抽样在 $n/N$ 不小时不能用 iid 模型：边缘同分布不等于相互独立。有放回抽样则每次都在全部 $N$ 个值中抽取，正好回到定义 1.1。

## 2. 统计量与样本矩：均值、方差与无偏性

拿到样本后先把它压缩成少数几个数，最常用的是均值与方差。下面先给统计量、抽样分布与样本矩的定义，再算它们的矩。

!!! abstract "定义 2.1（统计量与抽样分布）"
    设 $T(x_1,\dots,x_n)$ 是定义在样本空间上的实值或向量值函数，且表达式中不含未知参数。则 $Y=T(X_1,\dots,X_n)$ 称为**统计量**，$Y$ 的概率分布称为它的**抽样分布**。

!!! abstract "定义 2.2（样本均值与样本方差）"
    随机样本的**样本均值**与**样本方差**分别定义为
    
    $$\bar X=\frac{1}{n}\sum_{i=1}^n X_i,\qquad S^2=\frac{1}{n-1}\sum_{i=1}^n\big(X_i-\bar X\big)^2,$$
    
    样本标准差为 $S=\sqrt{S^2}$。对观测值 $x_1,\dots,x_n$ 同样记 $\bar x$ 与 $s^2$；约定 $n\ge2$ 使 $S^2$ 有定义。

!!! abstract "定理 2.1（样本均值与样本方差的矩）"
    设随机样本 $X_1,\dots,X_n$（$n\ge2$）来自参数为 $\theta$ 的总体，$\mu=\mathbb E_\theta X_1$、$\sigma^2=\operatorname{Var}_\theta X_1<\infty$。则
    
    $$\mathbb E_\theta\bar X=\mu,\qquad \operatorname{Var}_\theta\bar X=\frac{\sigma^2}{n},\qquad \mathbb E_\theta S^2=\sigma^2.$$

??? note "证明"
    **要证**：上述三个等式。
    
    **已知**：$X_1,\dots,X_n$ 相互独立同分布，$\mathbb E_\theta X_i=\mu$、$\operatorname{Var}_\theta X_i=\sigma^2$，故 $\mathbb E_\theta X_i^2=\sigma^2+\mu^2$。
    
    **第一步**（均值与方差）：由期望的线性性与同分布，$\mathbb E_\theta\bar X=\frac1n\sum_i\mu=\mu$；由相互独立变量的方差可加，$\operatorname{Var}_\theta\bar X=\frac1{n^2}\sum_i\sigma^2=\frac{\sigma^2}{n}$。
    
    **第二步**（平方和恒等式）：展开平方得 $(n-1)S^2=\sum_iX_i^2-n\bar X^2$；取期望并用 $\mathbb E_\theta\bar X^2=\frac{\sigma^2}{n}+\mu^2$，
    
    $$\mathbb E_\theta S^2=\frac{1}{n-1}\left(n(\sigma^2+\mu^2)-n\left(\frac{\sigma^2}{n}+\mu^2\right)\right)=\sigma^2.$$
    
    **结论**：$\bar X$ 与 $S^2$ 分别是 $\mu$ 与 $\sigma^2$ 的无偏估计。$\square$

分母取 $n-1$ 正是为了让 $\mathbb E_\theta S^2=\sigma^2$；若取 $\tilde S^2=\frac1n\sum_i(X_i-\bar X)^2$，则 $\mathbb E_\theta\tilde S^2=\frac{n-1}{n}\sigma^2$，有向下偏差。

## 3. 和的抽样分布：矩母函数与卷积

样本均值是 $X_1+\cdots+X_n$ 的缩放，因此关键是求和的分布。独立和的矩母函数把乘积变成幂，正态与伽玛等分布族由此闭合；矩母函数不存在时改用特征函数或卷积。

!!! abstract "定义 3.1（矩母函数与特征函数）"
    设 $X$ 为随机变量、$\theta$ 为总体参数。若期望存在，称 $M_X(t)=\mathbb E_\theta[\mathrm e^{tX}]$ 为 $X$ 的**矩母函数**；对实数 $t$，称 $\varphi_X(t)=\mathbb E_\theta[\mathrm e^{\mathrm itX}]$ 为 $X$ 的**特征函数**。对独立同分布样本 $X_1,\dots,X_n$，记 $S_n=\sum_{i=1}^nX_i$、$\bar X=S_n/n$；矩母函数在 $0$ 的邻域内、特征函数在实轴上均唯一确定分布。

!!! abstract "定理 3.1（样本均值的矩母函数）"
    设 $X_1,\dots,X_n$ 相互独立同分布，$M_X(t)$ 在 $|t|<\delta$ 内有限。则对 $|t|<\delta$，
    
    $$M_{\bar X}(t)=\left[M_X(t/n)\right]^n.$$

??? note "证明"
    **要证**：$M_{\bar X}(t)=[M_X(t/n)]^n$。
    
    **已知**：$M_X(s)=\mathbb E_\theta[\mathrm e^{sX_1}]$ 在 $|s|<\delta$ 内有限；$X_1,\dots,X_n$ 相互独立同分布。
    
    **第一步**（改写指数）：$t\bar X=(t/n)S_n=\sum_{i=1}^n(t/n)X_i$，故 $\mathbb E_\theta[\mathrm e^{t\bar X}]=\mathbb E_\theta\left[\prod_{i=1}^n\mathrm e^{(t/n)X_i}\right]$。
    
    **第二步**（独立性拆乘积）：相互独立性使乘积的期望等于期望的乘积，且各因子同分布，均为 $M_X(t/n)$，共 $n$ 个，所以 $M_{\bar X}(t)=[M_X(t/n)]^n$。
    
    **结论**：等式成立。$\square$

!!! abstract "定理 3.2（和的卷积公式）"
    设 $X,Y$ 相互独立，分别具有密度 $f_X,f_Y$，则 $Z=X+Y$ 的密度为
    
    $$f_Z(z)=\int_{-\infty}^{+\infty}f_X(w)f_Y(z-w)\,\mathrm dw.$$

??? note "证明"
    **要证**：$Z$ 的密度为上式。
    
    **已知**：$X,Y$ 相互独立，联合密度为 $f_X(x)f_Y(y)$。
    
    **第一步**（变量替换）：作变换 $(x,y)\mapsto(z,w)=(x+y,x)$，逆变换为 $x=w$、$y=z-w$，雅可比行列式的绝对值为 $1$，故 $(Z,W)$ 的联合密度为 $f_X(w)f_Y(z-w)$。
    
    **第二步**（消去辅助变量）：对 $w$ 积分得 $Z$ 的边缘密度，即上述卷积公式。
    
    **结论**：卷积公式成立。$\square$

若 $X_i\sim\mathcal N(\mu,\sigma^2)$，则 $M_X(t)=\mathrm e^{\mu t+\sigma^2t^2/2}$，代入得 $M_{\bar X}(t)=\mathrm e^{\mu t+\sigma^2t^2/(2n)}$，故 $\bar X\sim\mathcal N(\mu,\sigma^2/n)$。若 $X_i\sim\mathrm{Gamma}(\alpha,\beta)$（形状参数 $\alpha$、尺度参数 $\beta$，均值 $\alpha\beta$），则 $\bar X\sim\mathrm{Gamma}(n\alpha,\beta/n)$。

在特征函数的框架下，若 $X_i$ 来自标准柯西分布 $\mathrm{Cauchy}(0,1)$（密度 $f(x)=\frac1{\pi(1+x^2)}$），则 $\varphi_X(t)=\mathrm e^{-|t|}$，故 $\varphi_{\bar X}(t)=[\varphi_X(t/n)]^n=\mathrm e^{-|t|}$，即 $\bar X\sim\mathrm{Cauchy}(0,1)$ 对一切 $n$ 成立；其期望与方差不存在，定理 2.1 的 $\sigma^2<\infty$ 条件失效。矩母函数不存在时，可由定理 3.2 的卷积公式计算和的密度，或继续用特征函数。卷积公式以相互独立为前提：若 $X,Y$ 不相互独立，联合密度不能分解为 $f_X(w)f_Y(z-w)$，公式失效。

## 4. 正态总体的抽样分布：$\chi^2$、$t$ 与 $F$

正态总体有不可替代的好处：样本均值与样本方差相互独立，两者的组合精确给出 $\chi^2$、$t$、$F$ 三种分布。先定义这三种分布，再证明正态样本的均值与方差定理。

!!! abstract "定义 4.1（$\chi^2$、$t$ 与 $F$ 分布）"
    设 $Z_1,\dots,Z_p$ 相互独立且都服从 $\mathcal N(0,1)$，则 $V=\sum_{i=1}^pZ_i^2$ 服从自由度为 $p$ 的 **$\chi^2$ 分布**，记 $V\sim\chi_p^2$。若 $U\sim\mathcal N(0,1)$ 与 $V\sim\chi_p^2$ 相互独立，则 $T=U/\sqrt{V/p}$ 服从自由度为 $p$ 的**学生 $t$ 分布**，记 $T\sim t_p$。若 $V_1\sim\chi_p^2$ 与 $V_2\sim\chi_q^2$ 相互独立，则 $F=\frac{V_1/p}{V_2/q}$ 服从自由度为 $p,q$ 的 **$F$ 分布**，记 $F\sim F_{p,q}$。

!!! abstract "定理 4.1（正态样本的均值与方差）"
    设随机样本 $X_1,\dots,X_n$ 来自 $\mathcal N(\mu,\sigma^2)$，$n\ge2$。则 (a) $\bar X$ 与 $S^2$ 相互独立；(b) $\bar X\sim\mathcal N(\mu,\sigma^2/n)$；(c) $(n-1)S^2/\sigma^2\sim\chi_{n-1}^2$。

??? note "证明"
    **要证**：上述三条结论。
    
    **已知**：$X_i$ 相互独立同分布 $\mathcal N(\mu,\sigma^2)$；取正交矩阵 $O$，其第一行为 $n^{-1/2}(1,\dots,1)$。
    
    **第一步**（正交变换）：令 $Y=O(X-\mu\mathbf1)$，其中 $X=(X_1,\dots,X_n)'$、$\mathbf1=(1,\dots,1)'$。正交变换把协方差阵 $\sigma^2I$ 仍变为 $\sigma^2I$，故 $Y_1,\dots,Y_n$ 相互独立同分布 $\mathcal N(0,\sigma^2)$；又 $Y_1=n^{-1/2}\sum_i(X_i-\mu)=\sqrt n(\bar X-\mu)$。
    
    **第二步**（平方和分解）：由正交性 $\sum_i(X_i-\mu)^2=\sum_iY_i^2$；而 $\sum_i(X_i-\mu)^2=\sum_i(X_i-\bar X)^2+n(\bar X-\mu)^2$，相减得
    
    $$\sum_{i=1}^n(X_i-\bar X)^2=\sum_{i=2}^nY_i^2.$$
    
    **第三步**（独立性）：$Y_1$ 与 $(Y_2,\dots,Y_n)$ 相互独立，而 $\bar X=\mu+Y_1/\sqrt n$、$S^2=\frac{1}{n-1}\sum_{i=2}^nY_i^2$ 分属这两组，故 (a) 成立。由 $Y_1/\sqrt n\sim\mathcal N(0,\sigma^2/n)$ 得 (b)；由 $\sum_{i=2}^n(Y_i/\sigma)^2=(n-1)S^2/\sigma^2$ 及定义 4.1 得 (c)。
    
    **结论**：三条结论均成立。$\square$

由此，当 $X_i\sim\mathcal N(\mu,\sigma^2)$ 时，统计量 $(\bar X-\mu)/(S/\sqrt n)$ 可写成
    
$$\frac{(\bar X-\mu)/(\sigma/\sqrt n)}{\sqrt{[(n-1)S^2/\sigma^2]/(n-1)}},$$
    
分子为 $\mathcal N(0,1)$，分母为 $\sqrt{\chi_{n-1}^2/(n-1)}$，且由 (a) 二者相互独立，故由定义 4.1 服从 $t_{n-1}$。对两个相互独立的正态总体 $\mathcal N(\mu_X,\sigma_X^2)$、$\mathcal N(\mu_Y,\sigma_Y^2)$ 的样本（样本量分别为 $n,m$），有 $(S_X^2/\sigma_X^2)/(S_Y^2/\sigma_Y^2)\sim F_{n-1,m-1}$。又由定义 4.1 直接可得：$T\sim t_q$ 时 $T^2\sim F_{1,q}$，$F\sim F_{p,q}$ 时 $1/F\sim F_{q,p}$，且当 $q>2$ 时 $\mathbb E F_{p,q}=q/(q-2)$。这里“相互独立”是构造比值时的前提：若分子分母不相互独立，比值不再服从 $t$ 或 $F$ 分布。

## 5. 次序统计量：分布函数与均匀样本

均值与方差依赖具体数值，而极值、中位数只依赖大小次序，它们在稳健性与极端事件分析中不可替代。下面给出次序统计量的定义与单个次序统计量的精确分布。

!!! abstract "定义 5.1（次序统计量）"
    将随机样本 $X_1,\dots,X_n$ 按升序排列为 $X_{(1)}\le\cdots\le X_{(n)}$，称它们为**次序统计量**。其中 $X_{(1)}=\min_iX_i$、$X_{(n)}=\max_iX_i$；样本极差 $R=X_{(n)}-X_{(1)}$；样本中位数 $M$ 在 $n$ 为奇数时取 $X_{((n+1)/2)}$，在 $n$ 为偶数时取 $\frac12(X_{(n/2)}+X_{(n/2+1)})$。若总体连续，则样本取值互异的概率为 $1$，可设 $X_{(1)}<\cdots<X_{(n)}$。

!!! abstract "定理 5.1（单个次序统计量的分布）"
    设总体具有累积分布函数 $F_X$，$1\le j\le n$。则
    
    $$F_{X_{(j)}}(x)=\sum_{k=j}^n\binom nk\big[F_X(x)\big]^k\big[1-F_X(x)\big]^{n-k};$$
    
    若总体连续且具有密度 $f_X$，则
    
    $$f_{X_{(j)}}(x)=\frac{n!}{(j-1)!(n-j)!}\,f_X(x)\big[F_X(x)\big]^{j-1}\big[1-F_X(x)\big]^{n-j}.$$

??? note "证明"
    **要证**：$X_{(j)}$ 的分布函数与密度公式。
    
    **已知**：记 $Y=\#\{i:X_i\le x\}$，$X_1,\dots,X_n$ 相互独立同分布，故 $Y\sim\mathrm{Binomial}(n,F_X(x))$。
    
    **第一步**（计数事件）：$X_{(j)}\le x$ 等价于至少有 $j$ 个观测不超过 $x$，即 $Y\ge j$，故 $F_{X_{(j)}}(x)=\sum_{k=j}^n\binom nkF^k(1-F)^{n-k}$，其中 $F=F_X(x)$。
    
    **第二步**（求导）：对 $x$ 求导，利用 $\binom nk k=n\binom{n-1}{k-1}$ 与 $\binom nk(n-k)=n\binom{n-1}{k}$，相邻和式相消，只余 $k=j$ 的边界项，即得
    
    $$\frac{n!}{(j-1)!(n-j)!}\,f_X(x)\big[F_X(x)\big]^{j-1}\big[1-F_X(x)\big]^{n-j}.$$
    
    **结论**：两式成立。$\square$

离散总体没有密度，但 $P(X_{(j)}\le x)$ 仍由第一式给出，$P(X_{(j)}=x)$ 由相邻两点的分布函数相减得到。特别地，$P(X_{(n)}\le x)=F_X(x)^n$、$P(X_{(1)}>x)=[1-F_X(x)]^n$。当 $X_i\sim U(0,1)$ 时 $F_X(x)=x$，定理 5.1 给出 $X_{(j)}\sim\mathrm{Beta}(j,n-j+1)$，即
    
$$f_{X_{(j)}}(x)=\frac{n!}{(j-1)!(n-j)!}x^{j-1}(1-x)^{n-j},\qquad 0<x<1,$$
    
且 $\mathbb E X_{(j)}=\frac{j}{n+1}$、$\operatorname{Var}X_{(j)}=\frac{j(n-j+1)}{(n+1)^2(n+2)}$；更一般地，对连续分布 $F_X$ 有 $F_X(X_{(j)})\sim\mathrm{Beta}(j,n-j+1)$。

## 例题

!!! example "例 1.1（有限总体的无放回抽样）"
    从 $\{1,\dots,1000\}$ 中无放回抽取 $n=10$ 个数。求这 $10$ 个数都大于 $200$ 的概率，并与按 iid 有放回抽样算出的值比较。

??? note "解答"
    **iid 模型**：单次 $P(X>200)=800/1000=0.8$，故全部大于 $200$ 的概率为 $0.8^{10}\approx0.107374$。
    
    **无放回模型**：令 $Y$ 为样本中大于 $200$ 的个数，则
    
    $$P(Y=10)=\frac{\binom{800}{10}}{\binom{1000}{10}}=\prod_{k=0}^{9}\frac{800-k}{1000-k}\approx0.106164.$$
    
    两者相对差约 $1\%$，因为 $n/N=0.01$ 很小，iid 近似可用。

!!! example "例 5.1（均匀样本的中位数与最大值）"
    设 $X_1,\dots,X_5$ 相互独立同分布 $U(0,1)$。求 $X_{(3)}$ 的密度、期望与方差，以及 $P(X_{(5)}\le0.9)$。

??? note "解答"
    由定理 5.1（或 $X_{(3)}\sim\mathrm{Beta}(3,3)$），
    
    $$f_{X_{(3)}}(x)=\frac{5!}{2!2!}x^2(1-x)^2=30x^2(1-x)^2,\qquad 0<x<1.$$
    
    故 $\mathbb E X_{(3)}=\frac36=\frac12$，$\operatorname{Var}X_{(3)}=\frac{3\cdot3}{6^2\cdot7}=\frac1{28}$。又 $P(X_{(5)}\le x)=x^5$，所以 $P(X_{(5)}\le0.9)=0.9^5\approx0.59049$。

## 习题

1. 设 $X_1,\dots,X_n$ 相互独立同分布，期望为 $\mu$、方差为 $\sigma^2$。定义 $\tilde S^2=\frac1n\sum_{i=1}^n(X_i-\bar X)^2$。求 $\mathbb E_\theta\tilde S^2$，并说明分母为何取 $n-1$。
2. 设 $X_1,X_2,X_3$ 相互独立同分布 $\mathcal N(0,1)$。求 $P\left(\left|\frac{\sqrt3\,\bar X}{S}\right|>\sqrt2\right)$。（提示：$t_2$ 的分布函数为 $F(t)=\frac12+\frac{t}{2\sqrt{2+t^2}}$。）
3. 设 $X_1,\dots,X_n$ 相互独立同分布 $U(0,1)$。求 $X_{(1)}$ 的密度、期望及 $P(X_{(1)}>0.5)$。

??? note "习题答案"
    **1.** 由定理 2.1 证明中的恒等式，$\mathbb E_\theta\sum_i(X_i-\bar X)^2=(n-1)\sigma^2$，故 $\mathbb E_\theta\tilde S^2=\frac{n-1}{n}\sigma^2$；取 $n-1$ 才有 $\mathbb E_\theta S^2=\sigma^2$，即无偏性。
    
    **2.** 由定理 4.1 与定义 4.1，$T=\sqrt3\,\bar X/S\sim t_2$。于是 $P(|T|>\sqrt2)=2\big(1-F(\sqrt2)\big)=2\big(1-\frac12-\frac{\sqrt2}{2\sqrt4}\big)=1-\frac{\sqrt2}{2}$。
    
    **3.** 由定理 5.1 取 $j=1$，$f_{X_{(1)}}(x)=n(1-x)^{n-1}$（$0<x<1$），故 $\mathbb E X_{(1)}=\int_0^1xn(1-x)^{n-1}\,\mathrm dx=\frac1{n+1}$，$P(X_{(1)}>0.5)=(0.5)^n=2^{-n}$。

## 相关页面

- 先修：[随机变量与常见分布](../probability/foundations-random-variables.md)（联合分布与常见分布族）、[母函数、特征函数与极限定理](../probability/generating-functions.md)（矩母函数、特征函数与独立和）。
- 后续：[统计推断](statistical-inference.md)（估计、区间与检验速览）、[大样本理论](asymptotic-theory.md)（样本均值的极限行为）。
- 延伸：[蒙特卡罗方法与马尔可夫链采样](../../cs/ml/monte-carlo.md)（用抽样生成随机样本）。
