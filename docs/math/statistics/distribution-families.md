# 常见分布族

分布很少单独出现：同一个函数形式装上不同参数，就得到一族分布，建模时真正使用的是这一族。本页按离散、连续两条线索整理常用分布族的取值、矩与尾部，再抽出指数族与位置-尺度族两种统一结构，最后收拢 Chebyshev 与 Stein 两类概率工具；这些对象会在后续的[大样本理论](asymptotic-theory.md)中反复出现。

!!! tip "前置与后续"
    前置：[概率论基础](../probability/foundations.md)给出分布、期望与方差的定义，[母函数、特征函数与极限定理](../probability/generating-functions.md)给出矩母函数与分布收敛。
    后续：[多维随机变量](multiple-random-variables.md)把分布族推广到随机向量，[随机样本的性质](random-sample.md)把分布族用到统计量与抽样分布。

## 1. 离散分布族：抽取、等待与方差修正

离散分布取值可数，通常取整数，大多由 Bernoulli 试验或有限总体的无放回抽样派生。下面按“固定次数的成功计数—等待成功—无放回抽取”排列，并给出各族的矩与适用边界；这些族也为后面的统一表示提供了具体例子。

!!! abstract "定义 1.1（Bernoulli、二项、超几何与离散均匀分布）"
    设 $k$ 次独立 Bernoulli 试验的成功概率为 $p\in(0,1)$，成功次数 $X$ 服从 $\mathrm{Binomial}(k,p)$：

    $$P(X=x\mid k,p)=\binom{k}{x}p^x(1-p)^{k-x},\quad x=0,\dots,k,$$

    其 $\mathbb E X=kp$、$\operatorname{Var}X=kp(1-p)$；$k=1$ 时即 $\mathrm{Bernoulli}(p)$，$\mathbb E X=p$。设 $0\le M\le N$、$1\le K\le N$，从含 $M$ 个红球的 $N$ 个球中无放回抽 $K$ 个，红球数 $X$ 服从超几何分布：

    $$P(X=x\mid N,M,K)=\frac{\binom{M}{x}\binom{N-M}{K-x}}{\binom{N}{K}},\quad \max(0,K-N+M)\le x\le\min(K,M),$$

    其 $\mathbb E X=KM/N$、$\operatorname{Var}X=\frac{KM}{N}\frac{(N-M)(N-K)}{N(N-1)}$。取值 $\{1,\dots,N\}$ 等可能的离散均匀分布则有 $\mathbb E X=(N+1)/2$、$\operatorname{Var}X=(N+1)(N-1)/12$。

!!! abstract "定义 1.2（Poisson、负二项与几何分布）"
    设 $\lambda>0$，$X\sim\mathrm{Poisson}(\lambda)$ 的概率质量函数为

    $$P(X=x\mid\lambda)=\mathrm e^{-\lambda}\frac{\lambda^x}{x!},\quad x=0,1,\dots,$$

    则 $\mathbb E X=\operatorname{Var}X=\lambda$，并满足递推 $P(X=x)=\frac{\lambda}{x}P(X=x-1)$。设 $p\in(0,1)$、$r$ 为正整数，等待第 $r$ 个成功时失败的次数 $Y$ 服从负二项分布：

    $$P(Y=y\mid r,p)=\binom{r+y-1}{y}p^r(1-p)^y,\quad y=0,1,\dots,$$

    其 $\mathbb E Y=\frac{r(1-p)}{p}$、$\operatorname{Var}Y=\frac{r(1-p)}{p^2}$；取 $r=1$ 得几何分布 $P(X=x)=p(1-p)^{x-1}$（$x\ge1$），$\mathbb E X=1/p$、$\operatorname{Var}X=(1-p)/p^2$。令 $\mu=r(1-p)/p$，则负二项方差为 $\mu+\mu^2/r$，是期望的二次函数；当 $r\to\infty$、$p\to1$、$r(1-p)\to\lambda$ 时，负二项分布趋于 $\mathrm{Poisson}(\lambda)$（可由矩母函数验证）。

!!! abstract "命题 1.1（几何分布的无记忆性）"
    设 $X$ 服从几何分布，则对任意整数 $s>t>0$ 有

    $$P(X>s\mid X>t)=P(X>s-t).$$

??? note "证明"
    **要证**：对几何分布，$P(X>s\mid X>t)=P(X>s-t)$（$s>t>0$ 为整数）。
    
    **已知**：$P(X=x)=p(1-p)^{x-1}$（$x\ge1$），故 $P(X>n)=(1-p)^n$。
    
    **第一步**（包含关系）：由 $s>t$ 知 $\{X>s\}\subset\{X>t\}$，故 $P(X>s\mid X>t)=\frac{P(X>s)}{P(X>t)}$。
    
    **第二步**（代入）：$\frac{P(X>s)}{P(X>t)}=\frac{(1-p)^s}{(1-p)^t}=(1-p)^{s-t}$。
    
    **第三步**（对照定义）：上式末项就是 $P(X>s-t)$。
    
    **结论**：条件概率只依赖差值 $s-t$，几何分布具有无记忆性。$\square$

超几何分布与二项分布都数成功次数，但超几何是无放回：$\operatorname{Var}X=Kp(1-p)\frac{N-K}{N-1}$（$p=M/N$）比二项分布的 $Kp(1-p)$ 多出因子 $\frac{N-K}{N-1}$；当 $N$ 大、$K$ 相对小时超几何分布接近二项分布。无记忆性也只对几何、指数这类特殊族成立，一般离散分布不满足。

## 2. 连续分布族：形状、尺度与尾部

连续分布把概率质量换成密度。伽玛族是 $[0,\infty)$ 上的“积木”，正态族是位置-尺度变换的主角，贝塔、柯西与双指数分布则分别说明有界取值、厚尾与轻尾。下面先列定义，再给出正态平方与卡方的一步换算。

!!! abstract "定义 2.1（伽玛、卡方、指数与 Weibull 分布）"
    对 $\alpha,\beta>0$，$\mathrm{Gamma}(\alpha,\beta)$ 的密度为

    $$f(x\mid\alpha,\beta)=\frac{1}{\Gamma(\alpha)\beta^\alpha}x^{\alpha-1}\mathrm e^{-x/\beta},\quad x>0,$$

    其中 $\Gamma(\alpha)=\int_0^\infty t^{\alpha-1}\mathrm e^{-t}\,\mathrm dt$ 满足 $\Gamma(\alpha+1)=\alpha\Gamma(\alpha)$、$\Gamma(n)=(n-1)!$、$\Gamma(1/2)=\sqrt\pi$。其 $\mathbb E X=\alpha\beta$、$\operatorname{Var}X=\alpha\beta^2$；取 $\alpha=\nu/2,\beta=2$ 得自由度 $\nu$ 的 $\chi^2_\nu$ 分布，$\mathbb E X=\nu$、$\operatorname{Var}X=2\nu$。取 $\alpha=1$ 得 $\mathrm{Exp}(\lambda)$（$\lambda=1/\beta$），密度 $\lambda\mathrm e^{-\lambda x}$；若 $X\sim\mathrm{Exp}(\lambda)$，则 $Y=X^{1/\gamma}$（$\gamma>0$）的密度为 $\gamma\lambda y^{\gamma-1}\mathrm e^{-\lambda y^\gamma}$，即 Weibull 分布。指数分布也满足 $P(X>s\mid X>t)=P(X>s-t)$（由 $P(X>s)=\mathrm e^{-\lambda s}$ 直接验证）。

!!! abstract "定义 2.2（正态与对数正态分布）"
    对 $\mu\in\mathbb R$、$\sigma>0$，$\mathcal N(\mu,\sigma^2)$ 的密度为 $f(x\mid\mu,\sigma^2)=\frac{1}{\sqrt{2\pi}\sigma}\exp\left\{-\frac{(x-\mu)^2}{2\sigma^2}\right\}$，$\mathbb E X=\mu$、$\operatorname{Var}X=\sigma^2$。标准化 $Z=(X-\mu)/\sigma$ 后 $Z\sim\mathcal N(0,1)$，且 $P(|Z|\le1)\approx0.6826$、$P(|Z|\le2)\approx0.9544$、$P(|Z|\le3)\approx0.9974$。若 $\log X\sim\mathcal N(\mu,\sigma^2)$，则 $X$ 服从对数正态分布，其密度为 $\frac{1}{\sqrt{2\pi}\sigma x}\exp\left\{-\frac{(\log x-\mu)^2}{2\sigma^2}\right\}$（$x>0$），$\mathbb E X=\mathrm e^{\mu+\sigma^2/2}$、$\operatorname{Var}X=\mathrm e^{2(\mu+\sigma^2)}-\mathrm e^{2\mu+\sigma^2}$。

!!! abstract "定义 2.3（贝塔、柯西与双指数分布）"
    对 $a,b>0$，$\mathrm{Beta}(a,b)$ 的密度为 $f(x\mid a,b)=\frac{1}{B(a,b)}x^{a-1}(1-x)^{b-1}$（$0<x<1$），其中 $B(a,b)=\Gamma(a)\Gamma(b)/\Gamma(a+b)$；其 $k$ 阶矩为 $B(a+k,b)/B(a,b)$，故 $\mathbb E X=\frac{a}{a+b}$、$\operatorname{Var}X=\frac{ab}{(a+b)^2(a+b+1)}$。对 $\theta\in\mathbb R$，柯西分布 $f(x\mid\theta)=\frac{1}{\pi[1+(x-\theta)^2]}$ 有 $\mathbb E|X|=\infty$，故任意正阶矩都不存在，$\theta$ 是它的位置参数与中位数。对 $\mu\in\mathbb R$、$\sigma>0$，双指数分布 $f(x\mid\mu,\sigma)=\frac{1}{2\sigma}\mathrm e^{-|x-\mu|/\sigma}$ 满足 $\mathbb E X=\mu$、$\operatorname{Var}X=2\sigma^2$，尖点在 $x=\mu$。

!!! abstract "定理 2.1（正态平方与卡方）"
    设 $Z\sim\mathcal N(0,1)$，则 $Z^2\sim\chi^2_1$，即其密度为

    $$f_Y(y)=\frac{1}{\sqrt{2\pi y}}\mathrm e^{-y/2},\quad y>0.$$

??? note "证明"
    **要证**：$Z\sim\mathcal N(0,1)$ 时 $Y=Z^2$ 的密度为 $\frac{1}{\sqrt{2\pi y}}\mathrm e^{-y/2}$（$y>0$），与 $\chi^2_1=\mathrm{Gamma}(1/2,2)$ 的密度一致。
    
    **已知**：标准正态密度 $\phi(z)=\frac{1}{\sqrt{2\pi}}\mathrm e^{-z^2/2}$；定义 2.1 中 $\chi^2_1$ 为 $\mathrm{Gamma}(1/2,2)$；对 $y>0$，$Z^2\le y$ 等价于 $|Z|\le\sqrt y$。
    
    **第一步**（分布函数）：记 $\Phi$ 为标准正态分布函数，则 $F_Y(y)=P(Z^2\le y)=2\Phi(\sqrt y)-1$（$y\ge0$）。
    
    **第二步**（求导）：在 $y>0$ 处 $f_Y(y)=2\phi(\sqrt y)\cdot\frac{1}{2\sqrt y}=\frac{1}{\sqrt{2\pi y}}\mathrm e^{-y/2}$。
    
    **第三步**（对照伽玛密度）：$\mathrm{Gamma}(1/2,2)$ 的密度为 $\frac{1}{\Gamma(1/2)\sqrt2}y^{-1/2}\mathrm e^{-y/2}=(2\pi)^{-1/2}y^{-1/2}\mathrm e^{-y/2}$，与上式相同。
    
    **结论**：$Z^2\sim\chi^2_1$。$\square$

贝塔分布在 $a=b=1$ 时退化为 $[0,1]$ 上的均匀分布；两个独立标准正态变量之比服从柯西分布（可由二维变量变换验证），说明比值运算会制造厚尾。$\chi^2$ 分布是正态总体抽样推断的核心，后续的样本方差、区间估计与检验都会反复用到它。二项分布在 $\min(kp,k(1-p))$ 足够大时可用 $\mathcal N(kp,kp(1-p))$ 近似，边界处加连续性校正：$P(X\le x)\approx P(Y\le x+1/2)$、$P(X\ge x)\approx P(Y\ge x-1/2)$，其中 $Y\sim\mathcal N(kp,kp(1-p))$。

## 3. 指数族：一种统一形式

逐个记分布不如把共同结构写成统一形式。指数族把参数只放进 $c(\theta)$ 与指数上的 $\sum_{i=1}^m w_i(\theta)t_i(x)$，于是求矩变成对 $\log c$ 求导；支撑随参数移动的族则被排除在外。

!!! abstract "定义 3.1（指数族）"
    设 $X$ 的密度或概率质量函数为 $f(x\mid\theta)$，$\theta\in\Theta$。若存在 $h(x)\ge0$、$c(\theta)>0$、实值函数 $t_i(x)$ 与 $w_i(\theta)$（$i=1,\dots,m$），使

    $$f(x\mid\theta)=h(x)c(\theta)\exp\left\{\sum_{i=1}^m w_i(\theta)t_i(x)\right\},$$

    且支撑 $S=\{x:f(x\mid\theta)>0\}=\{x:h(x)>0\}$ 与 $\theta$ 无关，则称 $\{f(x\mid\theta):\theta\in\Theta\}$ 为**指数族**（exponential family）。二项、Poisson、负二项、正态、伽玛、贝塔族都是指数族；$U(0,\theta)$（$(0,\theta)$ 上的均匀密度 $1/\theta$）的支撑随 $\theta$ 移动，不是指数族。

!!! abstract "定理 3.1（指数族的矩公式）"
    设 $X$ 的密度形如定义 3.1，$w_i$ 二阶可导，且可在积分号下对 $\theta_j$ 求导两次。记 $S_j=\sum_{i=1}^m\frac{\partial w_i(\theta)}{\partial\theta_j}t_i(X)$，则

    $$\mathbb E_\theta S_j=-\frac{\partial}{\partial\theta_j}\log c(\theta),$$

    $$\operatorname{Var}_\theta S_j=-\frac{\partial^2}{\partial\theta_j^2}\log c(\theta)-\mathbb E_\theta\left(\sum_{i=1}^m\frac{\partial^2 w_i(\theta)}{\partial\theta_j^2}t_i(X)\right).$$

??? note "证明"
    **要证**：上述两条矩公式对形如定义 3.1 的密度成立。
    
    **已知**：归一化 $\int h(x)\exp\{\sum_i w_i(\theta)t_i(x)\}\,\mathrm dx=1/c(\theta)$，且可在积分号下对 $\theta_j$ 求导两次。
    
    **第一步**（一次求导）：对归一化等式求导，左端为 $\mathbb E_\theta S_j/c(\theta)$，右端为 $-\partial_{\theta_j}c(\theta)/c(\theta)^2=-(\partial_{\theta_j}\log c(\theta))/c(\theta)$，乘以 $c(\theta)$ 即得第一式。
    
    **第二步**（二次求导）：再求一次导，左端为 $\{\mathbb E_\theta S_j^2+\mathbb E_\theta T_j\}/c(\theta)$，其中 $T_j=\sum_i\partial_{\theta_j}^2w_i(\theta)t_i(X)$；右端为 $[-\partial_{\theta_j}^2\log c(\theta)+(\partial_{\theta_j}\log c(\theta))^2]/c(\theta)$。
    
    **第三步**（消去一阶项）：比较两端并用第一步的 $\mathbb E_\theta S_j=-\partial_{\theta_j}\log c(\theta)$，即得 $\operatorname{Var}_\theta S_j=-\partial_{\theta_j}^2\log c(\theta)-\mathbb E_\theta T_j$。
    
    **结论**：两条公式成立。$\square$

令 $\eta_i=w_i(\theta)$ 并记 $c^*(\eta)=c(\theta)$，得自然参数形式 $f(x\mid\eta)=h(x)c^*(\eta)\exp\{\sum_i\eta_i t_i(x)\}$；使 $\int h(x)\exp\{\sum_i\eta_i t_i(x)\}\,\mathrm dx$ 有限的 $\eta$ 集合 $\mathcal H$ 称为自然参数空间，它是凸集。参数维数 $d<m$ 时称曲指数族，$d=m$ 时称完全指数族；例如二项族取 $h(x)=\binom{k}{x}$、$c(p)=(1-p)^k$、$w(p)=\log\frac{p}{1-p}$、$t(x)=x$，正态族取 $w=(-1/(2\sigma^2),\mu/\sigma^2)$、$t=(x^2,x)$，二者都是完全指数族。

## 4. 位置与尺度族：平移与拉伸

位置与尺度族回答另一个问题：怎样从一个标准密度 $f$ 生成一整族？位置参数平移图像，尺度参数拉伸图像，两者合起来就是位置-尺度族。懂了这一节，正态、双指数与指数分布都可以从同一个标准密度读出来。

!!! abstract "定义 4.1（位置族、尺度族与位置-尺度族）"
    设 $f$ 为概率密度函数。对 $\mu\in\mathbb R$，$f(x-\mu)$ 称为标准密度为 $f$ 的**位置族**；对 $\sigma>0$，$\frac1\sigma f(x/\sigma)$ 称为**尺度族**；一般地，$\frac1\sigma f\left(\frac{x-\mu}{\sigma}\right)$（$\mu\in\mathbb R,\sigma>0$）称为**位置-尺度族**，$\mu$ 为位置参数、$\sigma$ 为尺度参数。每个这样的函数都是非负且积分为 $1$ 的密度。

!!! abstract "定理 4.1（位置-尺度表示）"
    设 $f$ 是密度，$\mu\in\mathbb R$，$\sigma>0$。随机变量 $X$ 的密度为 $\frac1\sigma f\left(\frac{x-\mu}{\sigma}\right)$，当且仅当 $Z=(X-\mu)/\sigma$ 的密度为 $f(z)$，等价地 $X=\sigma Z+\mu$。

??? note "证明"
    **要证**：$X$ 的密度为 $\frac1\sigma f((x-\mu)/\sigma)$ 当且仅当 $Z=(X-\mu)/\sigma$ 的密度为 $f$。
    
    **已知**：$f$ 是密度，$\mu\in\mathbb R$，$\sigma>0$；$x=g(z)=\sigma z+\mu$ 严格单调，$g^{-1}(x)=(x-\mu)/\sigma$，$|(g^{-1})'(x)|=1/\sigma$。
    
    **第一步**（充分性）：若 $X=\sigma Z+\mu$ 且 $Z$ 的密度为 $f$，由变量变换公式 $f_X(x)=f(g^{-1}(x))|(g^{-1})'(x)|=\frac1\sigma f((x-\mu)/\sigma)$。
    
    **第二步**（必要性）：若 $X$ 的密度为 $\frac1\sigma f((x-\mu)/\sigma)$，令 $Z=(X-\mu)/\sigma$；反变换 $z\mapsto\sigma z+\mu$ 的导数绝对值为 $\sigma$，故 $f_Z(z)=\sigma\cdot\frac1\sigma f((\sigma z+\mu-\mu)/\sigma)=f(z)$，再代回得 $X=\sigma Z+\mu$。
    
    **结论**：两侧等价，且 $Z=(X-\mu)/\sigma$ 服从以 $f$ 为标准密度的分布。$\square$

由 $X=\sigma Z+\mu$ 立即得 $\mathbb E X=\sigma\mathbb E Z+\mu$、$\operatorname{Var}X=\sigma^2\operatorname{Var}Z$；若标准密度满足 $\mathbb E Z=0$、$\operatorname{Var}Z=1$，则 $\mu,\sigma^2$ 正是 $X$ 的期望与方差。双指数分布的标准密度 $\frac12\mathrm e^{-|z|}$ 的方差为 $2$，所以其常用参数化写成 $\operatorname{Var}X=2\sigma^2$；把标准密度取成方差 $1$ 不是定义位置-尺度族的必要条件。正态族与双指数族是位置-尺度族，固定 $\alpha$ 的伽玛族与指数族是尺度族。

## 5. 概率上界：示性函数与 Chebyshev

统计里常要把事件概率化成可计算的上界。下面先用示性函数把概率写成期望，再把 $g(X)$ 在尾部事件上截断，得到 Markov 与 Chebyshev 不等式；随后用矩母函数把同一想法推到 Chernoff 界。

!!! abstract "定义 5.1（示性函数与尾部截断）"
    设 $X$ 的分布含参数 $\theta\in\Theta$。对事件 $A$，称 $\mathbf 1_A(x)$（$x\in A$ 时为 $1$，否则为 $0$）为 $A$ 的**示性函数**，它满足 $P_\theta(A)=\mathbb E_\theta\mathbf 1_A(X)$。对非负函数 $g$ 与水平 $r>0$，称事件 $\{g(X)\ge r\}$ 为 $g(X)$ 的**尾部事件**，称 $g(X)\mathbf 1_{\{g(X)\ge r\}}$ 为它在水平 $r$ 处的截断。

!!! abstract "定理 5.1（Markov 与 Chebyshev 不等式）"
    在定义 5.1 的模型下，设 $g$ 非负且 $\mathbb E_\theta g(X)<\infty$，$r>0$，则

    $$P_\theta(g(X)\ge r)\le\frac{\mathbb E_\theta g(X)}{r}.$$

    取 $g(x)=(x-\mu)^2/\sigma^2$（$\mu=\mathbb E_\theta X$、$\sigma^2=\operatorname{Var}_\theta X>0$）即得 $P_\theta(|X-\mu|\ge t\sigma)\le1/t^2$（$t>0$）。

??? note "证明"
    **要证**：$P_\theta(g(X)\ge r)\le\mathbb E_\theta g(X)/r$。
    
    **已知**：$g\ge0$，$r>0$；$\mathbb E_\theta h(X)=\int h(x)f(x\mid\theta)\,\mathrm dx$（离散时换为求和，下同）。
    
    **第一步**（截断）：令 $A=\{x:g(x)\ge r\}$。在 $A$ 外 $g\ge0$，在 $A$ 内 $g(x)\ge r$，故 $\mathbb E_\theta g(X)\ge\int_A g(x)f(x\mid\theta)\,\mathrm dx\ge r\int_A f(x\mid\theta)\,\mathrm dx$。
    
    **第二步**（写成概率）：$\int_A f(x\mid\theta)\,\mathrm dx=P_\theta(g(X)\ge r)$，两边除以 $r$ 即得结论。
    
    **结论**：不等式成立；取 $g(x)=(x-\mu)^2/\sigma^2$ 得 $P_\theta(|X-\mu|\ge t\sigma)\le1/t^2$。$\square$

Chebyshev 不等式对任何分布都成立，但通常偏保守；例如标准正态 $Z$ 满足 $P(|Z|\ge t)\le\sqrt{2/\pi}\,\mathrm e^{-t^2/2}/t$（$t>0$），在 $t=2$ 处把上界从 $0.25$ 改进到约 $0.054$。若矩母函数 $M_X(t)=\mathbb E_\theta\mathrm e^{tX}$ 在 $t>0$ 附近存在，取 $g(x)=\mathrm e^{tx}$ 得 Chernoff 界 $P_\theta(X\ge a)\le\mathrm e^{-at}M_X(t)$（$a\in\mathbb R$），它把概率问题转成对 $t$ 的最优化。

## 6. 恒等式与递推：Stein 引理

上一节把概率问题变成对截断函数的期望；这一节反过来，用分部积分把难求的矩化成导数或相邻参数的期望。Stein 引理是正态分布上的分部积分恒等式，离散族与伽玛族也有平行恒等式。

!!! abstract "定义 6.1（可积边界条件）"
    设 $X$ 的密度 $f(x\mid\theta)$ 在支撑内部可微，$g$ 可导且 $\mathbb E_\theta|g'(X)|<\infty$。若 $g(x)f(x\mid\theta)$ 在支撑两端趋于 $0$，则称 $g$ 满足**可积边界条件**。

!!! abstract "定理 6.1（Stein 引理）"
    设 $X\sim\mathcal N(\theta,\sigma^2)$，$g$ 可导且满足定义 6.1 的可积边界条件，则

    $$\mathbb E_\theta[g(X)(X-\theta)]=\sigma^2\mathbb E_\theta g'(X).$$

??? note "证明"
    **要证**：对 $X\sim\mathcal N(\theta,\sigma^2)$ 与满足可积边界条件的 $g$，有 $\mathbb E_\theta[g(X)(X-\theta)]=\sigma^2\mathbb E_\theta g'(X)$。
    
    **已知**：$f(x\mid\theta)=\frac{1}{\sqrt{2\pi}\sigma}\mathrm e^{-(x-\theta)^2/(2\sigma^2)}$，故 $(x-\theta)f(x\mid\theta)=-\sigma^2\partial_x f(x\mid\theta)$；$g$ 可导且 $\mathbb E_\theta|g'(X)|<\infty$。
    
    **第一步**（改写被积函数）：$\mathbb E_\theta[g(X)(X-\theta)]=\int g(x)(x-\theta)f(x\mid\theta)\,\mathrm dx=-\sigma^2\int g(x)\partial_x f(x\mid\theta)\,\mathrm dx$。
    
    **第二步**（分部积分）：$\int g(x)\partial_x f(x\mid\theta)\,\mathrm dx=[g(x)f(x\mid\theta)]_{-\infty}^{\infty}-\int g'(x)f(x\mid\theta)\,\mathrm dx$；由可积边界条件，边界项为 $0$。
    
    **第三步**（合并）：代回得 $\mathbb E_\theta[g(X)(X-\theta)]=\sigma^2\int g'(x)f(x\mid\theta)\,\mathrm dx=\sigma^2\mathbb E_\theta g'(X)$。
    
    **结论**：引理成立。$\square$

离散情形有平行恒等式：对 $X\sim\mathrm{Poisson}(\lambda)$ 与可积的 $g$ 有 $\mathbb E[\lambda g(X)]=\mathbb E[Xg(X-1)]$；对 $Y$ 服从参数 $(r,p)$ 的负二项分布有 $\mathbb E[(1-p)g(Y)]=\mathbb E\big[\frac{Y}{r+Y-1}g(Y-1)\big]$。伽玛分布则有分部积分递推：对 $X_{\alpha,\beta}\sim\mathrm{Gamma}(\alpha,\beta)$ 与 $u<v$，

$$P(u<X_{\alpha,\beta}<v)=\beta\big(f(u\mid\alpha,\beta)-f(v\mid\alpha,\beta)\big)+P(u<X_{\alpha-1,\beta}<v),$$

反复使用可把整数形状参数的概率化到指数分布的计算。

## 例题

!!! example "例 1.1（Poisson 近似）"
    某排字工人平均每排 500 字错 1 字，一页 300 字，他排 5 页（1500 字）错字不超过 2 个的概率是多少？并比较精确值与近似值。

??? note "解答"
    **建模**：把每个字是否排错看成独立 Bernoulli 试验，成功概率 $p=1/500$，错字数 $X\sim\mathrm{Binomial}(1500,1/500)$。
    
    **精确值**：$\sum_{x=0}^2\binom{1500}{x}(1/500)^x(499/500)^{1500-x}\approx0.4230$。
    
    **Poisson 近似**：$kp=3$，故 $P(X\le2)\approx\mathrm e^{-3}(1+3+3^2/2)\approx0.4232$。
    
    两者相差不到 $0.0002$；适用条件是 $k$ 大、$p$ 小、$kp$ 适中。$\square$

!!! example "例 3.1（用指数族求二项矩）"
    用定理 3.1 求 $X\sim\mathrm{Binomial}(k,p)$ 的期望与方差。

??? note "解答"
    **写成指数族**：$f(x\mid p)=\binom{k}{x}(1-p)^k\exp\{x\log\frac{p}{1-p}\}$，即 $h(x)=\binom{k}{x}$、$c(p)=(1-p)^k$、$w_1(p)=\log\frac{p}{1-p}$、$t_1(x)=x$。
    
    **一阶矩**：$w_1'(p)=\frac{1}{p(1-p)}$、$(\log c)'(p)=-\frac{k}{1-p}$，由定理 3.1 第一式得 $\mathbb E X/(p(1-p))=k/(1-p)$，即 $\mathbb E X=kp$。
    
    **二阶矩**：$w_1''(p)=-\frac{1-2p}{p^2(1-p)^2}$、$(\log c)''(p)=-\frac{k}{(1-p)^2}$，故 $\operatorname{Var}X/[p^2(1-p)^2]=\frac{k}{(1-p)^2}+\frac{k(1-2p)}{p(1-p)^2}=\frac{k}{p(1-p)}$，即 $\operatorname{Var}X=kp(1-p)$。

## 习题

1. 证明负二项分布在 $r\to\infty$、$p\to1$、$r(1-p)\to\lambda$ 时收敛到 $\mathrm{Poisson}(\lambda)$（可用矩母函数）。
2. 设 $X\sim\mathrm{Beta}(a,b)$，验证 $\mathbb E X^m=B(a+m,b)/B(a,b)$，并据此求 $\mathbb E X$ 与 $\operatorname{Var}X$。
3. 利用定理 6.1 求 $X\sim\mathcal N(\theta,\sigma^2)$ 的 $\mathbb E X^3$ 与 $\mathbb E X^4$。

??? note "习题答案"
    **1.** 负二项分布的矩母函数为 $M_Y(t)=\big[p/(1-(1-p)\mathrm e^t)\big]^r$。记 $q=1-p$，则 $1-q\mathrm e^t=p-q(\mathrm e^t-1)$，故 $M_Y(t)=\big[1-\frac qp(\mathrm e^t-1)\big]^{-r}\to\exp\{\lambda(\mathrm e^t-1)\}$；这正是 $\mathrm{Poisson}(\lambda)$ 的矩母函数，矩母函数收敛推出分布收敛。
    
    **2.** $\mathbb E X^m=\frac{1}{B(a,b)}\int_0^1 x^{a+m-1}(1-x)^{b-1}\,\mathrm dx=\frac{B(a+m,b)}{B(a,b)}=\frac{\Gamma(a+m)\Gamma(a+b)}{\Gamma(a+b+m)\Gamma(a)}$。取 $m=1,2$ 得 $\mathbb E X=\frac{a}{a+b}$、$\mathbb E X^2=\frac{a(a+1)}{(a+b)(a+b+1)}$，故 $\operatorname{Var}X=\frac{ab}{(a+b)^2(a+b+1)}$。
    
    **3.** 取 $g(x)=x^2$，由定理 6.1 得 $\mathbb E[X^2(X-\theta)]=2\sigma^2\mathbb E X=2\sigma^2\theta$，故 $\mathbb E X^3=\mathbb E[X^2(X-\theta)]+\theta\mathbb E X^2=2\sigma^2\theta+\theta(\sigma^2+\theta^2)=3\theta\sigma^2+\theta^3$。取 $g(x)=x^3$，得 $\mathbb E[X^3(X-\theta)]=3\sigma^2\mathbb E X^2=3\sigma^2(\sigma^2+\theta^2)$，故 $\mathbb E X^4=3\sigma^2(\sigma^2+\theta^2)+\theta(3\theta\sigma^2+\theta^3)=\theta^4+6\theta^2\sigma^2+3\sigma^4$。

## 相关页面

- 先修：[概率论基础](../probability/foundations.md)（分布、期望与方差；本页沿用其记号）。
- 后续：[数据简化原理（充分性、极小充分、辅助统计量、完备性与指数族）](sufficiency-crlb.md)（指数族与充分统计量的衔接）。
- 后续：[点估计](estimation-mle.md)（以这些分布族为工作模型的参数估计）。
- 工具：[数理统计](index.md)（本课程的页面地图与阅读顺序）。
- 延伸：[统计推断](statistical-inference.md)（点估计、区间估计与检验的一页速览）。
