# 常见分布族

分布很少单独出现：同一个函数形式配上不同参数，就得到一族分布，建模时真正使用的是这一族。本页按离散、连续两条线索列出常用分布族及其矩，提炼出指数族与位置-尺度族两种统一结构，并把概率论与统计推断中常用的不等式与恒等式收在一处。

!!! tip "前置与后续"
    前置：分布、期望与方差的定义见[概率论基础](../probability/foundations.md)，矩母函数与特征函数见[母函数、特征函数与极限定理](../probability/generating-functions.md)；样本与估计的语言见[统计推断](../probability/statistical-inference.md)。
    后续：[极大似然估计](estimation-mle.md)与[充分性与 Cramér–Rao 下界](sufficiency-crlb.md)都以这些分布族为工作模型，[大样本理论](asymptotic-theory.md)用它们验证中心极限定理。

## 1. 离散分布族：抽取与等待

离散分布的取值可数，通常取整数。它们大多由 Bernoulli 试验或有限总体的无放回抽样派生，下面从“抽取的计数”排到“等待的计数”，并给出期望、方差与递推。

!!! abstract "定义 1.1（离散均匀、超几何与二项分布）"
    离散均匀分布取值 $1,\dots,N$ 且等概率，$\mathrm EX=(N+1)/2$，$\operatorname{Var}X=(N+1)(N-1)/12$。从含 $M$ 个红球的 $N$ 个球中无放回抽 $K$ 个，红球数 $X$ 服从超几何分布

    $$P(X=x\mid N,M,K)=\frac{\binom{M}{x}\binom{N-M}{K-x}}{\binom{N}{K}},\quad \max(0,K-N+M)\le x\le\min(K,M),$$

    其 $\mathrm EX=KM/N$，$\operatorname{Var}X=\frac{KM}{N}\frac{(N-M)(N-K)}{N(N-1)}$。$n$ 次独立 Bernoulli 试验中成功次数 $X$ 服从二项分布

    $$P(X=x\mid n,p)=\binom{n}{x}p^x(1-p)^{n-x},\quad x=0,\dots,n,\qquad \mathrm EX=np,\ \operatorname{Var}X=np(1-p).$$

    Bernoulli 试验即 $n=1$ 的情形：$P(X=1)=p$、$P(X=0)=1-p$，故 $\mathrm EX=p$、$\operatorname{Var}X=p(1-p)$。

    二项概率之和为 1 由二项式定理 $(x+y)^n=\sum_{i=0}^n\binom{n}{i}x^iy^{n-i}$ 保证：取 $x=p,y=1-p$ 得和式为 1，取 $x=y=1$ 得 $2^n$。

!!! abstract "定义 1.2（Poisson、负二项与几何分布）"
    $P(X=x\mid\lambda)=e^{-\lambda}\lambda^x/x!$，$x=0,1,\dots$，则 $X\sim\mathrm{Poisson}(\lambda)$，$\mathrm EX=\operatorname{Var}X=\lambda$，$M_X(t)=\exp\{\lambda(e^t-1)\}$，并有递推 $P(X=x)=\frac{\lambda}{x}P(X=x-1)$。等待第 $r$ 个成功时失败的次数 $Y$ 服从负二项分布 $NB(r,p)$：

    $$P(Y=y\mid r,p)=\binom{r+y-1}{y}p^r(1-p)^y,\quad y=0,1,\dots,\qquad \mathrm EY=\frac{r(1-p)}{p},\ \operatorname{Var}Y=\frac{r(1-p)}{p^2}.$$

    取 $r=1$ 得几何分布 $P(X=x)=p(1-p)^{x-1}$（$x\ge1$），$\mathrm EX=1/p$，$\operatorname{Var}X=(1-p)/p^2$；它等待的是第一个成功。令 $\mu=r(1-p)/p$，负二项方差可写成 $\operatorname{Var}Y=\mu+\mu^2/r$，即方差是期望的二次函数。

    当 $r\to\infty$、$p\to1$ 且 $r(1-p)\to\lambda$ 时，$NB(r,p)$ 收敛到 $\mathrm{Poisson}(\lambda)$，这一步可由矩母函数的收敛性证明。

!!! abstract "命题 1.1（几何分布的无记忆性）"
    几何分布随机变量 $X$ 对任意整数 $s>t>0$ 满足

    $$P(X>s\mid X>t)=P(X>s-t).$$

??? note "证明"
    **要证**：对几何分布，$P(X>s\mid X>t)=P(X>s-t)$（$s>t$）。

    **已知**：$P(X=x)=p(1-p)^{x-1}$（$x\ge1$），故 $P(X>n)=(1-p)^n$。

    **第一步**：由 $s>t$ 知 $\{X>s\}\subset\{X>t\}$，故 $P(X>s\mid X>t)=\frac{P(X>s)}{P(X>t)}=\frac{(1-p)^s}{(1-p)^t}=(1-p)^{s-t}$。

    **第二步**：上式末项按定义等于 $P(X>s-t)$。

    **结论**：条件概率只依赖差值 $s-t$，几何分布具有无记忆性。$\square$

超几何分布描述无放回抽样：其方差 $\operatorname{Var}X=Kp(1-p)\frac{N-K}{N-1}$（$p=M/N$）比二项分布的 $Kp(1-p)$ 多出因子 $(N-K)/(N-1)$；当 $N$ 大而 $K$ 相对小时二者接近，超几何也可用二项或 Poisson 近似。

## 2. 连续分布族：形状、尺度与尾部

连续分布把概率质量换成密度。伽玛族是 $[0,\infty)$ 上的“积木”，正态族与位置-尺度变换配合最紧，柯西与双指数分布则用来说明尾部与矩是否存在。

!!! abstract "定义 2.1（伽玛、卡方、指数与 Weibull 分布）"
    对 $\alpha,\beta>0$，伽玛分布 $\mathrm{gamma}(\alpha,\beta)$ 的密度为

    $$f(x\mid\alpha,\beta)=\frac{1}{\Gamma(\alpha)\beta^\alpha}x^{\alpha-1}e^{-x/\beta},\qquad 0<x<\infty,$$

    其中 $\Gamma(\alpha)=\int_0^\infty t^{\alpha-1}e^{-t}\,\mathrm dt$，满足 $\Gamma(\alpha+1)=\alpha\Gamma(\alpha)$、$\Gamma(n)=(n-1)!$、$\Gamma(1/2)=\sqrt\pi$。其 $\mathrm EX=\alpha\beta$，$\operatorname{Var}X=\alpha\beta^2$，$M_X(t)=(1-\beta t)^{-\alpha}$（$t<1/\beta$）。取 $\alpha=p/2,\beta=2$ 得自由度 $p$ 的 $\chi_p^2$ 分布（$\mathrm EX=p$，$\operatorname{Var}X=2p$）；取 $\alpha=1$ 得指数分布，它具有无记忆性 $P(X>s\mid X>t)=P(X>s-t)$。若 $X\sim\text{指数}(\beta)$，则 $Y=X^{1/\gamma}$ 的密度为 $\frac{\gamma}{\beta}y^{\gamma-1}e^{-y^\gamma/\beta}$（$y>0$），即 Weibull 分布。

!!! abstract "定义 2.2（正态与对数正态分布）"
    正态分布 $n(\mu,\sigma^2)$ 的密度为 $f(x\mid\mu,\sigma^2)=\frac{1}{\sqrt{2\pi}\sigma}\exp\{-(x-\mu)^2/(2\sigma^2)\}$，$\mathrm EX=\mu$，$\operatorname{Var}X=\sigma^2$。令 $Z=(X-\mu)/\sigma$ 即得标准正态 $n(0,1)$；$|Z|\le1,2,3$ 的概率依次约为 $0.6826$、$0.9544$、$0.9974$。若 $\log X\sim n(\mu,\sigma^2)$，称 $X$ 服从对数正态分布，其密度为 $\frac{1}{\sqrt{2\pi}\sigma x}\exp\{-(\log x-\mu)^2/(2\sigma^2)\}$，$\mathrm EX=e^{\mu+\sigma^2/2}$，$\operatorname{Var}X=e^{2(\mu+\sigma^2)}-e^{2\mu+\sigma^2}$。

    标准正态密度的归一化 $\int_{-\infty}^{\infty}e^{-z^2/2}\,\mathrm dz=\sqrt{2\pi}$ 可由二重积分与极坐标变换证明，并由此得到 $\Gamma(1/2)=\sqrt\pi$。

!!! abstract "定义 2.3（贝塔、柯西与双指数分布）"
    贝塔分布 $\mathrm{beta}(\alpha,\beta)$ 的密度为 $f(x\mid\alpha,\beta)=\frac{1}{B(\alpha,\beta)}x^{\alpha-1}(1-x)^{\beta-1}$，$0<x<1$，其中 $B(\alpha,\beta)=\Gamma(\alpha)\Gamma(\beta)/\Gamma(\alpha+\beta)$；$n$ 阶矩 $\mathrm EX^n=B(\alpha+n,\beta)/B(\alpha,\beta)$，故 $\mathrm EX=\frac{\alpha}{\alpha+\beta}$，$\operatorname{Var}X=\frac{\alpha\beta}{(\alpha+\beta)^2(\alpha+\beta+1)}$。柯西分布 $f(x\mid\theta)=\frac{1}{\pi[1+(x-\theta)^2]}$ 有 $\mathrm E|X|=\infty$，任意阶矩不存在；$\theta$ 是它的位置参数与中位数。双指数分布 $f(x\mid\mu,\sigma)=\frac{1}{2\sigma}e^{-|x-\mu|/\sigma}$，$\mathrm EX=\mu$，$\operatorname{Var}X=2\sigma^2$，其尖点在 $x=\mu$。

贝塔分布在 $\alpha=\beta=1$ 时退化为 $[0,1]$ 上的均匀分布；两个独立标准正态变量之比服从柯西分布，说明比值运算会制造厚尾。二项分布在 $\min(np,n(1-p))$ 足够大时可用 $n(np,np(1-p))$ 近似，边界处用连续性校正：$P(X\le x)\approx P(Y\le x+1/2)$、$P(X\ge x)\approx P(Y\ge x-1/2)$。当伽玛分布的形状参数 $\alpha$ 为整数时，它与 Poisson 分布还有对应：$P(X\le x)=P(Y\ge\alpha)$，其中 $Y\sim\mathrm{Poisson}(x/\beta)$。

$\chi^2$ 分布是正态总体抽样推断的核心分布，后续的样本方差分布、区间估计与检验都会反复用到它。

## 3. 指数族：一种统一形式

与其逐个记分布，不如把含有共同结构的族写成统一形式。指数族把参数只放进 $c(\theta)$ 与指数上的 $\sum w_i(\theta)t_i(x)$，于是求矩变成对 $\log c$ 求导。

!!! abstract "定义 3.1（指数族）"
    若密度或概率质量函数可以写成

    $$f(x\mid\theta)=h(x)c(\theta)\exp\left\{\sum_{i=1}^k w_i(\theta)t_i(x)\right\},\qquad c(\theta)>0,$$

    其中 $h(x)\ge0$、$t_i(x)$ 只依赖 $x$、$w_i(\theta)$ 只依赖 $\theta$，且支撑 $\{x:f(x\mid\theta)>0\}=\{x:h(x)>0\}$ 与 $\theta$ 无关，则称该族为**指数族**（exponential family）。二项、Poisson、负二项、正态、伽玛、贝塔族都是指数族；支撑随参数移动的族（如 $U(0,\theta)$、平移的一参数指数族）不是指数族。

!!! abstract "定理 3.1（指数族的矩公式）"
    设 $X$ 的密度形如定义 3.1，则对任意参数分量 $\theta_j$，

    $$\mathrm E\left(\sum_{i=1}^k\frac{\partial w_i(\theta)}{\partial\theta_j}t_i(X)\right)=-\frac{\partial}{\partial\theta_j}\log c(\theta),$$

    $$\operatorname{Var}\left(\sum_{i=1}^k\frac{\partial w_i(\theta)}{\partial\theta_j}t_i(X)\right)=-\frac{\partial^2}{\partial\theta_j^2}\log c(\theta)-\mathrm E\left(\sum_{i=1}^k\frac{\partial^2 w_i(\theta)}{\partial\theta_j^2}t_i(X)\right).$$

??? note "证明"
    **要证**：上述两条矩公式对形如定义 3.1 的密度成立。

    **已知**：归一化 $\int h(x)\exp\{\sum_i w_i(\theta)t_i(x)\}\,\mathrm dx=1/c(\theta)$，且可在积分号下对 $\theta_j$ 求导。

    **第一步**：记 $S=\sum_i \partial_{\theta_j}w_i(\theta)t_i(X)$。对归一化等式求导，得 $-\partial_{\theta_j}\log c(\theta)/c(\theta)=\mathrm ES/c(\theta)$，乘 $c(\theta)$ 即得第一式。

    **第二步**：再求一次导数，左端为 $[-\partial^2_{\theta_j}\log c(\theta)+(\partial_{\theta_j}\log c(\theta))^2]/c(\theta)$，右端为 $\{\mathrm E[S^2]+\mathrm E[\sum_i \partial^2_{\theta_j}w_i(\theta)t_i(X)]\}/c(\theta)$；比较并用第一步的 $\mathrm ES=-\partial_{\theta_j}\log c(\theta)$，得第二式。

    **结论**：两条公式成立。$\square$

令 $\eta_i=w_i(\theta)$ 得到自然参数形式 $f(x\mid\eta)=h(x)c^*(\eta)\exp\{\sum_i\eta_i t_i(x)\}$；使积分有限的 $\eta$ 集合 $\mathcal H$ 称为自然参数空间，它是凸集。参数维数 $d<k$ 时称曲指数族，$d=k$ 时称完全指数族；正态族取 $\theta=(\mu,\sigma)$ 时 $k=2$、$d=2$，属于完全指数族。

两个常用写法：二项族取 $h(x)=\binom nx$、$c(p)=(1-p)^n$、$w(p)=\log\frac p{1-p}$、$t(x)=x$；正态族取 $w=(-1/(2\sigma^2),\mu/\sigma^2)$、$t=(x^2,x)$，把参数从形状中分离出来。

## 4. 位置与尺度族：平移与拉伸

位置与尺度族回答另一个问题：怎样从一个标准密度 $f$ 生成一整族？位置参数平移图像，尺度参数拉伸图像，两者合起来就是位置-尺度族。

!!! abstract "定义 4.1（位置族、尺度族与位置-尺度族）"
    设 $f$ 为概率密度函数，则 $f(x-\mu)$（$-\infty<\mu<\infty$）是标准密度为 $f$ 的**位置族**；$\frac1\sigma f(x/\sigma)$（$\sigma>0$）是**尺度族**；$\frac1\sigma f((x-\mu)/\sigma)$（$\mu\in\mathbb R,\sigma>0$）是**位置-尺度族**，其中 $\mu$ 为位置参数、$\sigma$ 为尺度参数。对任意这样的 $f,\mu,\sigma$，$\frac1\sigma f((x-\mu)/\sigma)$ 仍是非负且积分为 1 的密度。正态族与双指数族是位置-尺度族；固定 $\alpha$ 的伽玛族、指数族是尺度族。

!!! abstract "定理 4.1（位置-尺度表示）"
    设 $f$ 是密度，$\mu\in\mathbb R$，$\sigma>0$。随机变量 $X$ 的密度为 $\frac1\sigma f((x-\mu)/\sigma)$，当且仅当 $Z=(X-\mu)/\sigma$ 的密度为 $f(z)$，等价地 $X=\sigma Z+\mu$。

??? note "证明"
    **要证**：$X$ 的密度为 $\frac1\sigma f((x-\mu)/\sigma)$ 当且仅当 $Z=(X-\mu)/\sigma$ 的密度为 $f$。

    **已知**：$f$ 是密度，$\mu\in\mathbb R$，$\sigma>0$；$x=g(z)=\sigma z+\mu$ 单调，且 $g^{-1}(x)=(x-\mu)/\sigma$、$|(g^{-1})'(x)|=1/\sigma$。

    **第一步（充分性）**：若 $X=\sigma Z+\mu$ 且 $Z$ 的密度为 $f$，由变量变换公式 $f_X(x)=f_Z(g^{-1}(x))|(g^{-1})'(x)|=\frac1\sigma f((x-\mu)/\sigma)$。

    **第二步（必要性）**：若 $X$ 的密度为 $\frac1\sigma f((x-\mu)/\sigma)$，令 $Z=(X-\mu)/\sigma$；反变换 $z\mapsto\sigma z+\mu$ 的导数绝对值为 $\sigma$，故 $f_Z(z)=\sigma\cdot\frac1\sigma f((\sigma z+\mu-\mu)/\sigma)=f(z)$，再代回得 $X=\sigma Z+\mu$。

    **结论**：两侧等价，且 $Z=(X-\mu)/\sigma$ 服从以 $f$ 为标准密度的分布。$\square$

由 $X=\sigma Z+\mu$ 立即得到 $\mathrm EX=\sigma\mathrm EZ+\mu$、$\operatorname{Var}X=\sigma^2\operatorname{Var}Z$。若取 $f$ 使 $\mathrm EZ=0$、$\operatorname{Var}Z=1$，则 $\mu,\sigma^2$ 正好是 $X$ 的期望与方差；双指数分布的标准密度方差为 2，所以它的常用参数化写成 $\operatorname{Var}X=2\sigma^2$。概率也可标准化：$P(X\le x)=P(Z\le (x-\mu)/\sigma)$。

## 5. 概率不等式与恒等式

统计里常要把事件概率化成可计算的上界，或把难求的积分、和式用递推与分部积分改写。下面几条不等式与恒等式是后续大样本论证的常用零件。

!!! abstract "定理 5.1（Chebyshev 不等式）"
    设 $X$ 为随机变量，$g(x)\ge0$，则对任意 $r>0$ 有

    $$P(g(X)\ge r)\le\frac{\mathrm Eg(X)}{r}.$$

??? note "证明"
    **要证**：$P(g(X)\ge r)\le \mathrm Eg(X)/r$。

    **已知**：$g\ge0$，$r>0$；对非负函数，$\mathrm Eh(X)=\int h(x)f_X(x)\,\mathrm dx$（离散时换为求和）。

    **第一步**：在集合 $A=\{x:g(x)\ge r\}$ 上把积分截断，得 $\mathrm Eg(X)\ge\int_A g(x)f_X(x)\,\mathrm dx$。

    **第二步**：在 $A$ 上 $g(x)\ge r$，故上式 $\ge r\int_A f_X(x)\,\mathrm dx=rP(g(X)\ge r)$；两边除以 $r$ 即得结论。

    **结论**：不等式成立；取 $g(x)=(x-\mu)^2/\sigma^2$ 得 $P(|X-\mu|\ge t\sigma)\le 1/t^2$。$\square$

Chebyshev 不等式对任何分布都成立，但通常偏保守。对具体分布可以利用尾部结构改进：标准正态 $Z$ 满足 $P(|Z|\ge t)\le\sqrt{2/\pi}\,e^{-t^2/2}/t$（$t>0$），在 $t=2$ 处上界从 $0.25$ 改进到约 $0.054$。

若矩母函数在 $t>0$ 附近存在，用 $g(x)=e^{tx}$ 还能得到 Chernoff 界 $P(X\ge a)\le e^{-at}M_X(t)$；它把概率问题转成了对 $t$ 的优化。

!!! abstract "定理 5.2（Stein 引理）"
    设 $X\sim n(\theta,\sigma^2)$，$g$ 可导且 $\mathrm E|g'(X)|<\infty$，则

    $$\mathrm E[g(X)(X-\theta)]=\sigma^2\mathrm E g'(X).$$

??? note "证明"
    **要证**：对 $X\sim n(\theta,\sigma^2)$ 与可导 $g$，$\mathrm E[g(X)(X-\theta)]=\sigma^2\mathrm E g'(X)$。

    **已知**：$f(x)=\frac{1}{\sqrt{2\pi}\sigma}e^{-(x-\theta)^2/(2\sigma^2)}$，故 $(x-\theta)f(x)=-\sigma^2 f'(x)$；$g$ 可导且 $\mathrm E|g'(X)|<\infty$。

    **第一步**：分部积分，取 $u=g(x)$、$\mathrm dv=(x-\theta)f(x)\,\mathrm dx=-\sigma^2 f'(x)\,\mathrm dx$，得 $\int g(x)(x-\theta)f(x)\,\mathrm dx=-\sigma^2[g(x)f(x)]_{-\infty}^{\infty}+\sigma^2\int g'(x)f(x)\,\mathrm dx$。

    **第二步**：由 $g$ 的增长条件，边界项 $[g(x)f(x)]_{-\infty}^{\infty}$ 为 0，余项即 $\sigma^2\mathrm Eg'(X)$。

    **结论**：引理成立；取 $g(x)=x^2$ 得 $\mathrm EX^3=3\theta\sigma^2+\theta^3$。$\square$

离散情形有类似的恒等式（Hwang）：对 $\mathrm{Poisson}(\lambda)$ 的 $X$ 有 $\mathrm E[\lambda g(X)]=\mathrm E[Xg(X-1)]$；对 $NB(r,p)$ 的 $X$ 有 $\mathrm E[(1-p)g(X)]=\mathrm E\big[\frac{X}{r+X-1}g(X-1)\big]$。伽玛分布则有分部积分得到的递推 $P(a<X_{\alpha,\beta}<b)=\beta\big(f(a\mid\alpha,\beta)-f(b\mid\alpha,\beta)\big)+P(a<X_{\alpha-1,\beta}<b)$，反复使用可把整数形状参数的概率化到指数分布的计算。

## 例题

!!! example "例 1.1（Poisson 近似）"
    某排字工人平均每排 500 字错 1 字，一页 300 字。他排 5 页（1500 字）错字不超过 2 的概率是多少？

??? note "解答"
    把每个字是否排错看成成功概率 $p=1/500$ 的独立 Bernoulli 试验，错字数 $X\sim\text{二项}(1500,1/500)$。精确值 $\sum_{x=0}^2\binom{1500}{x}(1/500)^x(499/500)^{1500-x}=0.4230$。用 $np=3$ 的 Poisson 近似：$P(X\le2)\approx e^{-3}(1+3+3^2/2)=0.4232$。近似与精确值相差不到 $0.0002$；适用条件是 $n$ 大、$p$ 小、$\lambda=np$ 适中。

!!! example "例 2.1（用指数族公式求二项矩）"
    用定理 3.1 求二项分布的期望与方差。

??? note "解答"
    取 $f(x\mid p)=\binom{n}{x}(1-p)^n\exp\{x\log\frac{p}{1-p}\}$，即 $w_1(p)=\log\frac{p}{1-p}$、$t_1(x)=x$、$c(p)=(1-p)^n$、$h(x)=\binom{n}{x}$。一阶导 $w_1'(p)=\frac{1}{p(1-p)}$、$(\log c)'(p)=-\frac{n}{1-p}$，由定理 3.1 第一式 $\mathrm E[X/(p(1-p))]=n/(1-p)$，即 $\mathrm EX=np$。二阶导 $w_1''(p)=-\frac{1-2p}{p^2(1-p)^2}$、$(\log c)''(p)=-\frac{n}{(1-p)^2}$，故 $\operatorname{Var}X/[p^2(1-p)^2]=\frac{n}{(1-p)^2}+\frac{n(1-2p)}{p(1-p)^2}=\frac{n}{p(1-p)}$，得到 $\operatorname{Var}X=np(1-p)$。

!!! example "例 3.1（双指数族：标准密度不必方差为 1）"
    求双指数分布 $f(x\mid\mu,\sigma)=\frac{1}{2\sigma}e^{-|x-\mu|/\sigma}$ 的期望与方差，并说明其标准密度。

??? note "解答"
    标准密度 $f(z)=\frac12e^{-|z|}$。由对称性 $\mathrm EZ=0$；$\mathrm EZ^2=\int_{-\infty}^\infty z^2\frac12e^{-|z|}\,\mathrm dz=\int_0^\infty z^2e^{-z}\,\mathrm dz=\Gamma(3)=2$。令 $X=\sigma Z+\mu$，由定理 4.1，$X$ 的密度为 $\frac1\sigma f((x-\mu)/\sigma)=\frac{1}{2\sigma}e^{-|x-\mu|/\sigma}$，即参数 $(\mu,\sigma)$ 的双指数分布，且 $\mathrm EX=\mu$，$\operatorname{Var}X=\sigma^2\cdot2=2\sigma^2$。可见把标准密度取成方差 1 并非定义位置-尺度族的必要条件。

## 习题

1. 证明负二项分布在 $r\to\infty$、$p\to1$、$r(1-p)\to\lambda$ 时收敛到 $\mathrm{Poisson}(\lambda)$（可用矩母函数）。
2. 设 $X\sim\mathrm{beta}(\alpha,\beta)$，验证 $\mathrm EX^n=B(\alpha+n,\beta)/B(\alpha,\beta)$，并据此求 $\mathrm EX$ 与 $\operatorname{Var}X$。
3. 利用 Stein 引理求 $X\sim n(\theta,\sigma^2)$ 的 $\mathrm EX^3$ 与 $\mathrm EX^4$。

??? note "习题答案"
    1. $NB(r,p)$ 的矩母函数 $M_Y(t)=\big[p/(1-(1-p)e^t)\big]^r$。记 $q=1-p$，$1-qe^t=p-q(e^t-1)$，故 $M_Y(t)=\big[1-\frac{q}{p}(e^t-1)\big]^{-r}\to\exp\{\lambda(e^t-1)\}$；这正是 Poisson 矩母函数，矩母函数收敛推出分布收敛。

    2. $\mathrm EX^n=\frac{1}{B(\alpha,\beta)}\int_0^1 x^{\alpha+n-1}(1-x)^{\beta-1}\,\mathrm dx=\frac{B(\alpha+n,\beta)}{B(\alpha,\beta)}=\frac{\Gamma(\alpha+n)\Gamma(\alpha+\beta)}{\Gamma(\alpha+\beta+n)\Gamma(\alpha)}$。取 $n=1,2$ 得 $\mathrm EX=\frac{\alpha}{\alpha+\beta}$、$\mathrm EX^2=\frac{\alpha(\alpha+1)}{(\alpha+\beta)(\alpha+\beta+1)}$，故 $\operatorname{Var}X=\mathrm EX^2-(\mathrm EX)^2=\frac{\alpha\beta}{(\alpha+\beta)^2(\alpha+\beta+1)}$。

    3. 取 $g(x)=x^2$，得 $\mathrm E[X^2(X-\theta)]=2\sigma^2\mathrm EX=2\sigma^2\theta$，故 $\mathrm EX^3=\mathrm E[X^2(X-\theta)]+\theta\mathrm EX^2=2\sigma^2\theta+\theta(\sigma^2+\theta^2)=3\theta\sigma^2+\theta^3$。取 $g(x)=x^3$，得 $\mathrm E[X^3(X-\theta)]=3\sigma^2\mathrm EX^2=3\sigma^2(\sigma^2+\theta^2)$，故 $\mathrm EX^4=3\sigma^2(\sigma^2+\theta^2)+\theta(3\theta\sigma^2+\theta^3)=\theta^4+6\theta^2\sigma^2+3\sigma^4$。

## 相关页面

- [统计推断概览](index.md)：本子模块的页面地图。
- [概率论基础](../probability/foundations.md)：分布、期望、条件分布等基础概念。
- [母函数、特征函数与极限定理](../probability/generating-functions.md)：矩母函数与分布收敛。
- [统计推断](../probability/statistical-inference.md)：样本、统计量与无偏性。
- [极大似然估计](estimation-mle.md)：以这些分布族为工作模型的参数估计。
- [充分性与 Cramér–Rao 下界](sufficiency-crlb.md)：指数族与充分统计量的衔接。
