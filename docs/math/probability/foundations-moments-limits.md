# 矩、大数律与中心极限定理

分布包含全部信息，但通常只需要几个数概括「中心在哪」与「散得多开」，把这两个问题量化就得到期望与方差。这一页先用期望、方差、协方差把分布压成数字，再用二阶矩证明 Chebyshev 不等式，由此得到弱大数律；最后把「量级」结论加强为「形状」结论——标准化和依分布收敛于正态，这就是中心极限定理。

!!! tip "前置与后续"
    前置：随机变量、分布函数与常见分布（[随机变量与常见分布](foundations-random-variables.md)）；定积分与级数收敛（[数项级数](../calculus/series.md)）。
    后续：特征函数给出的完整极限理论见[母函数、特征函数与极限定理](generating-functions.md)；用极限定理做区间估计与检验见[统计推断](statistical-inference.md)；全组概览见[概率论基础](foundations.md)。

## 1. 期望与 LOTUS

**动机**：分布是一个函数或一张表，信息完整但不便于比较；期望把它压成一个数，回答「平均落在哪里」。

!!! abstract "定义 1.1（期望）"
    对离散型 $X$ 定义 $\mathbb{E}X=\sum_kx_kp_k$，对连续型 $X$ 定义 $\mathbb{E}X=\int_{-\infty}^{\infty}xf(x)\,\mathrm{d}x$；两者都以 $\mathbb{E}|X|<\infty$ 为存在条件，否则和式或积分可能按不同方式发散。期望就是按概率加权的平均。

!!! abstract "定理 1.1（线性性与 LOTUS）"
    设 $\mathbb{E}|X|,\mathbb{E}|Y|<\infty$，则对常数 $a,b$ 有 $\mathbb{E}(aX+bY)=a\mathbb{E}X+b\mathbb{E}Y$，且不需要 $X,Y$ 独立；又对可测函数 $g$ 有 $\mathbb{E}g(X)=\sum_kg(x_k)p_k$（连续型换成 $\int g(x)f(x)\,\mathrm{d}x$），称为 **LOTUS**（law of the unconscious statistician）。

??? note "证明"
    **要证**：线性性与 LOTUS（离散情形）。

    **已知**：定义 1.1；联合分布列 $p_{ij}=P(X=x_i,Y=y_j)$ 及其边缘 $P(X=x_i)=\sum_jp_{ij}$；绝对收敛级数可重排。

    **第一步**（线性性）：按联合分布列求和，$\mathbb{E}(X+Y)=\sum_{i,j}(x_i+y_j)p_{ij}$；把和拆成两项，$\sum_{i,j}x_ip_{ij}=\sum_ix_i\big(\sum_jp_{ij}\big)=\sum_ix_iP(X=x_i)=\mathbb{E}X$，另一项把 $X$ 与 $Y$ 的角色对换，做同一串代入得 $\mathbb{E}Y$。系数 $a,b$ 随求和提出。

    **第二步**（LOTUS）：按 $X$ 的取值把样本点分组，$g(X)$ 在 $\{X=x_k\}$ 上取常值 $g(x_k)$，故 $\mathbb{E}g(X)=\sum_kg(x_k)P(X=x_k)=\sum_kg(x_k)p_k$。

    **结论**：线性性与 LOTUS 成立，且线性性对任意（不必独立的）随机变量都有效。$\square$

## 2. 方差、矩与协方差

期望给位置，方差给散布；两者合起来还是不够时，就用更高阶的矩或整条矩母函数。

!!! abstract "定义 2.1（方差、矩与矩母函数）"
    $\operatorname{Var}X=\mathbb{E}(X-\mathbb{E}X)^2=\mathbb{E}X^2-(\mathbb{E}X)^2$ 称为**方差**（variance），其算术平方根称标准差；$\mathbb{E}X^k$ 与 $\mathbb{E}(X-\mathbb{E}X)^k$ 分别为 $k$ 阶原点矩与中心矩；$M(t)=\mathbb{E}\mathrm{e}^{tX}$ 称**矩母函数**（moment generating function），在 $0$ 的邻域内存在时 $\mathbb{E}X^k=M^{(k)}(0)$。

!!! abstract "定理 2.1（方差的可加性与协方差）"
    $\operatorname{Var}(aX+b)=a^2\operatorname{Var}X$；$\operatorname{Var}(X+Y)=\operatorname{Var}X+\operatorname{Var}Y+2\operatorname{Cov}(X,Y)$；$X,Y$ 独立时交叉项为零，故方差可加。

??? note "证明"
    **要证**：三个等式。

    **已知**：定义 2.1；定理 1.1 的线性性与 LOTUS；独立时 $\mathbb{E}(XY)=\mathbb{E}X\cdot\mathbb{E}Y$（联合分布列是边缘之积后按第一步的求和方式拆开）。

    **第一步**（仿射）：$\mathbb{E}(aX+b)=a\mathbb{E}X+b$，故 $aX+b-\mathbb{E}(aX+b)=a(X-\mathbb{E}X)$，平方取期望得 $a^2\operatorname{Var}X$。

    **第二步**（两项）：记 $\tilde X=X-\mathbb{E}X$、$\tilde Y=Y-\mathbb{E}Y$，则 $\operatorname{Var}(X+Y)=\mathbb{E}(\tilde X+\tilde Y)^2=\mathbb{E}\tilde X^2+\mathbb{E}\tilde Y^2+2\mathbb{E}\tilde X\tilde Y$，最后一项正是 $2\operatorname{Cov}(X,Y)$。

    **第三步**（独立情形）：独立时 $\mathbb{E}\tilde X\tilde Y=\mathbb{E}\tilde X\cdot\mathbb{E}\tilde Y=0$，于是 $\operatorname{Var}(X+Y)=\operatorname{Var}X+\operatorname{Var}Y$。

    **结论**：三个式子成立；「独立则方差可加」的实质是交叉项为零。$\square$

!!! abstract "定义 2.2（协方差与相关系数）"
    $\operatorname{Cov}(X,Y)=\mathbb{E}\big[(X-\mathbb{E}X)(Y-\mathbb{E}Y)\big]=\mathbb{E}(XY)-\mathbb{E}X\,\mathbb{E}Y$ 度量 $X,Y$ 的**线性**关联；$\rho_{XY}=\operatorname{Cov}(X,Y)/(\sigma_X\sigma_Y)$ 称**相关系数**（correlation coefficient），它无量纲，消除了量纲与平移的影响。

## 3. 相关系数的界

相关系数无量纲，但它并不是「关联强度」的任意刻度：它被夹在 $[-1,1]$ 里，而取到端点恰好意味着两个变量互为仿射函数。这条事实的证明只需要方差恒非负，而等号情形说明了 $\rho_{XY}$ 到底在测什么。

!!! abstract "定理 3.1（相关系数的界）"
    设 $X,Y$ 的二阶矩存在且方差为正，则 $\lvert\rho_{XY}\rvert\le1$；且 $\lvert\rho_{XY}\rvert=1$ 当且仅当存在常数 $a\ne0,b$ 使 $Y=aX+b$ 几乎必然成立。

??? note "证明"
    **要证**：$\lvert\rho\rvert\le1$，以及等号与线性关系的等价性。

    **已知**：定义 2.1、2.2；定理 2.1 的方差展开；方差恒非负且 $\operatorname{Var}Z=0$ 时 $Z$ 几乎必然为常数。

    **第一步**（造二次函数）：对任意实数 $t$，$0\le\operatorname{Var}(Y-tX)=\sigma_Y^2-2t\operatorname{Cov}(X,Y)+t^2\sigma_X^2$；右端是 $t$ 的非负二次式，判别式 $4\operatorname{Cov}^2-4\sigma_X^2\sigma_Y^2\le0$，即 $\rho^2\le1$。

    **第二步**（读等号条件）：判别式为零时有 $t=a$ 使右端为 $0$，于是 $\operatorname{Var}(Y-aX)=0$，即 $Y=aX+b$ 几乎必然成立；反之把 $Y=aX+b$ 代入定义 2.2 直接算出 $\rho^2=1$。

    **结论**：$\lvert\rho\rvert\le1$，且等号严格对应线性关系。$\square$

「不相关」远比「独立」弱：$X\sim U(-1,1)$、$Y=X^2$ 时 $\mathbb{E}X=\mathbb{E}X^3=0$，故 $\rho_{XY}=0$，然而 $Y$ 完全由 $X$ 决定：$Y\le0.25$ 等价于 $X\in[-0.5,0.5]$，在该条件下 $X$ 均匀分布于此区间，故 $P\big(X\in(0,0.5)\mid Y\le0.25\big)=0.5$，而不加条件时只有 $P\big(X\in(0,0.5)\big)=0.25$，二者不独立。相关系数只能抓线性关联，抓不到 $Y=X^2$ 这种对称的弯曲关系。

## 4. Chebyshev 不等式

只要二阶矩有限，就能把「偏离期望很远」的概率压住——这是全部弱极限结论的起点。

!!! abstract "引理 4.1（Chebyshev 不等式）"
    设 $\mathbb{E}X^2<\infty$，$\mu=\mathbb{E}X$，$\sigma^2=\operatorname{Var}X$，则对任意 $\varepsilon>0$ 有 $P(\lvert X-\mu\rvert\ge\varepsilon)\le\sigma^2/\varepsilon^2$。

??? note "证明"
    **要证**：$P(\lvert X-\mu\rvert\ge\varepsilon)\le\sigma^2/\varepsilon^2$。

    **已知**：定义 2.1 的方差；期望保序，即 $g\ge0$ 时 $\mathbb{E}g(X)\ge0$。

    **第一步**（逐点放大）：在事件 $E=\{\lvert X-\mu\rvert\ge\varepsilon\}$ 上 $(X-\mu)^2\ge\varepsilon^2$，在 $E$ 外 $(X-\mu)^2\ge0$，故处处有 $(X-\mu)^2\ge\varepsilon^2\mathbf{1}_E$。

    **第二步**（取期望）：两边取期望得 $\sigma^2\ge\varepsilon^2P(E)$，除以 $\varepsilon^2>0$ 得到 $P(E)\le\sigma^2/\varepsilon^2$。

    **结论**：不等式成立；它只用到二阶矩，故对任何方差有限的随机变量都可用。$\square$

## 5. 弱大数律

!!! abstract "定理 5.1（弱大数律）"
    设 $X_1,\dots,X_n$ 独立同分布，$\mathbb{E}X_1=\mu$、$\operatorname{Var}X_1=\sigma^2<\infty$，记 $\bar X_n=\frac1n\sum_{i=1}^{n}X_i$，则对任意 $\varepsilon>0$ 有 $P(\lvert\bar X_n-\mu\rvert\ge\varepsilon)\le\frac{\sigma^2}{n\varepsilon^2}\to0$，即 $\bar X_n$ 依概率收敛于 $\mu$。

??? note "证明"
    **要证**：估计式 $P(\lvert\bar X_n-\mu\rvert\ge\varepsilon)\le\sigma^2/(n\varepsilon^2)$。

    **已知**：(1) 引理 4.1；(2) 定理 1.1 的线性性给出 $\mathbb{E}\bar X_n=\mu$；(3) 定理 2.1 的方差可加性（独立同分布）给出 $\operatorname{Var}\bar X_n=\frac{1}{n^2}\sum_i\operatorname{Var}X_i=\sigma^2/n$。

    **第一步**（算中心与方差）：由 (2)(3)，$\bar X_n$ 的期望仍是 $\mu$、方差却是 $\sigma^2/n$：平均不改变中心，但把散布按 $1/n$ 压小，这正是它能压制噪声的原因。

    **第二步**（套 Chebyshev）：把引理 4.1 用于 $\bar X_n$，得 $P(\lvert\bar X_n-\mu\rvert\ge\varepsilon)\le(\sigma^2/n)/\varepsilon^2$。

    **结论**：右端随 $n\to\infty$ 趋于 $0$，故 $\bar X_n\to\mu$ 依概率成立；把 $X_i$ 取成「第 $i$ 次试验中事件 $A$ 是否发生」的示性函数，则 $\bar X_n$ 恰是频率，频率因而稳定于概率。$\square$

## 6. 中心极限定理

Chebyshev 只说明涨落随 $n$ 变大而消失，中心极限定理进一步给出涨落的精确量级与形状。

!!! abstract "定理 6.1（中心极限定理，独立同分布情形）"
    设 $X_1,X_2,\dots$ 独立同分布，$\mathbb{E}X_1=\mu$，$\operatorname{Var}X_1=\sigma^2\in(0,\infty)$，则标准化和
    
    $$Z_n=\frac{\sum_{i=1}^{n}X_i-n\mu}{\sigma\sqrt n}$$
    
    的分布函数对每个 $x$ 收敛于标准正态分布函数：$P(Z_n\le x)\to\Phi(x)$。

??? note "证明（特征函数法）"
    **要证**：$P(Z_n\le x)\to\Phi(x)$ 对每个 $x$ 成立。

    **已知**：(1) $Y_i=(X_i-\mu)/\sigma$ 期望为 $0$、方差为 $1$，且 $Z_n=\frac1{\sqrt n}\sum_iY_i$；(2) 二阶矩有限时特征函数在 $0$ 处可展为 $\varphi_Y(t)=1-\frac{t^2}{2}+o(t^2)$；(3) 连续性定理：特征函数逐点收敛到某个在 $0$ 处连续的函数，则分布弱收敛到以它为特征函数的分布，而 $\mathrm{e}^{-t^2/2}$ 正是 $N(0,1)$ 的特征函数。特征函数的构造与连续性定理见[母函数、特征函数与极限定理](generating-functions.md)。

    **第一步**（相乘）：由 $Y_i$ 独立，和的特征函数是各特征函数之积，故 $\varphi_{Z_n}(t)=\big[\varphi_Y(t/\sqrt n)\big]^n$。

    **第二步**（展开取对数）：代入 (2) 得 $\varphi_{Z_n}(t)=\big[1-\frac{t^2}{2n}+o(1/n)\big]^n$；取对数用 $\ln(1-u)=-u+O(u^2)$，得 $n\ln\varphi_{Z_n}(t)=n\big[-\frac{t^2}{2n}+o(1/n)\big]\to-\frac{t^2}{2}$。

    **第三步**（识别极限）：于是 $\varphi_{Z_n}(t)\to\mathrm{e}^{-t^2/2}$，由 (3) 得 $Z_n$ 的分布弱收敛于 $N(0,1)$；因极限分布函数 $\Phi$ 连续，弱收敛在此可提升为逐点（事实上一致）收敛。

    **结论**：无论 $X_i$ 原来服从什么分布，只要方差有限，标准化和的分布都趋于正态——这是正态分布普适性的来源。$\square$

中心极限定理与弱大数律描述的是同一件事的两面：前者说 $\bar X_n$ 的**涨落**量级是 $\sigma/\sqrt n$ 且形状趋正态，后者说 $\bar X_n$ **本身**趋于 $\mu$。因此 $n$ 越大，用 $\bar X_n$ 估计 $\mu$ 的误差越小，且误差可用 $\Phi$ 定量。

## 例题

!!! example "例 7.1（用中心极限定理做近似）"
    一道工序含 $100$ 个独立同分布的步骤，每步耗时均值 $10\ \mathrm{s}$、标准差 $2\ \mathrm{s}$。求：(1) 总耗时超过 $1040\ \mathrm{s}$ 的概率；(2) 有 $95\%$ 把握按时完成时，应预留多少时间。

??? note "解答"
    设总耗时 $S=\sum_{i=1}^{100}T_i$，则 $\mathbb{E}S=100\times10=1000$，由独立性 $\operatorname{Var}S=100\times4=400$，故 $\sigma_S=20$。由定理 6.1，$Z=(S-1000)/20$ 近似服从 $N(0,1)$。
    
    (1) $P(S>1040)=P(Z>2)=1-\Phi(2)=1-0.9772=0.0228$，约 $2.3\%$。
    
    (2) 要求 $P(S\le t)=0.95$，即 $\Phi\big((t-1000)/20\big)=0.95$；由 $\Phi(1.645)=0.95$ 得 $t=1000+1.645\times20\approx1032.9\ \mathrm{s}$。可见 $1040\ \mathrm{s}$ 已高于 $95\%$ 分位，恰好对应 (1) 中不足 $5\%$ 的超时概率。

!!! example "例 7.2（Chebyshev 与 CLT 给出的样本量）"
    投掷一枚均匀硬币 $n$ 次，$f_n$ 为正面频率。要求 $P(\lvert f_n-1/2\rvert\le0.01)\ge0.95$：(1) 用 Chebyshev 不等式给出 $n$ 的充分条件；(2) 用中心极限定理估计实际所需的 $n$，并解释两者差距。

??? note "解答"
    $\mathbb{E}f_n=1/2$、$\operatorname{Var}f_n=\frac{1}{4n}$（由定理 2.1 的方差可加性与 $\operatorname{Var}(S_n/n)=\operatorname{Var}(S_n)/n^2$）。
    
    (1) 由引理 4.1，$P(\lvert f_n-\tfrac12\rvert\ge\varepsilon)\le\frac{1}{4n\varepsilon^2}$；取 $\varepsilon=0.01$ 并要求右端 $\le0.05$，得 $n\ge\frac{1}{4\times10^{-4}\times0.05}=50000$。
    
    (2) 由定理 6.1，$f_n$ 近似正态、标准差 $1/(2\sqrt n)$，要求 $1.96/(2\sqrt n)\le0.01$，得 $n\ge(1.96/0.02)^2\approx9604$。Chebyshev 只用二阶矩、不依赖分布形状，故必然保守，两式相差五倍多。

## 习题

1. 设 $X\sim E(\lambda)$，矩母函数 $M(t)=\lambda/(\lambda-t)$（$t<\lambda$）。用 $\mathbb{E}X^k=M^{(k)}(0)$ 求 $\mathbb{E}X$、$\mathbb{E}X^2$、$\operatorname{Var}X$，再求 $\mathbb{E}(2X+3)$ 与 $\operatorname{Var}(2X+3)$。
2. 证明 $\operatorname{Var}(X-Y)=\operatorname{Var}X+\operatorname{Var}Y-2\operatorname{Cov}(X,Y)$；并说明 $X,Y$ 独立时它化为 $\operatorname{Var}X+\operatorname{Var}Y$。
3. 设 $X\sim B(n,p)$，$q=1-p$，矩母函数 $M(t)=(q+p\mathrm{e}^t)^n$。用求导算出 $\mathbb{E}X$ 与 $\operatorname{Var}X$。

??? note "习题答案"
    1. $M'(t)=\lambda/(\lambda-t)^2$，故 $\mathbb{E}X=M'(0)=1/\lambda$；$M''(t)=2\lambda/(\lambda-t)^3$，故 $\mathbb{E}X^2=M''(0)=2/\lambda^2$，于是 $\operatorname{Var}X=2/\lambda^2-1/\lambda^2=1/\lambda^2$。再由定理 2.1，$\mathbb{E}(2X+3)=2/\lambda+3$、$\operatorname{Var}(2X+3)=4/\lambda^2$。
    2. 由 $X-Y=X+(-Y)$ 与定理 2.1，$\operatorname{Var}(X-Y)=\operatorname{Var}X+\operatorname{Var}(-Y)+2\operatorname{Cov}(X,-Y)$；而 $\operatorname{Var}(-Y)=\operatorname{Var}Y$、$\operatorname{Cov}(X,-Y)=-\operatorname{Cov}(X,Y)$，把这两条关系代回上式就得到结论。独立时 $\operatorname{Cov}(X,Y)=0$（由定理 2.1 第三步），故只剩两项。
    3. $M'(t)=n(q+p\mathrm{e}^t)^{n-1}p\mathrm{e}^t$，故 $\mathbb{E}X=M'(0)=np$；再求导 $M''(t)=n(n-1)(q+p\mathrm{e}^t)^{n-2}(p\mathrm{e}^t)^2+n(q+p\mathrm{e}^t)^{n-1}p\mathrm{e}^t$，在 $0$ 处为 $n(n-1)p^2+np$，于是 $\operatorname{Var}X=n(n-1)p^2+np-(np)^2=np(1-p)$。

## 相关页面

- [概率论基础](foundations.md)：本组三页的概览与阅读顺序。
- [概率空间与条件概率](foundations-axioms.md)：概率公理、条件概率与独立性。
- [随机变量与常见分布](foundations-random-variables.md)：分布函数、密度与五个常用分布。
- [母函数、特征函数与极限定理](generating-functions.md)：特征函数、四种收敛与极限定理的完整证明。
- [统计推断](statistical-inference.md)：把 $\bar X_n$ 的极限行为翻译成置信区间与检验。
- [符号表](../../appendix/notation.md)：本页记号速查。
