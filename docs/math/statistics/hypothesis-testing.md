# 假设检验

点估计回答「参数是多少」，假设检验（hypothesis testing）回答「数据是否支持某个断言」。它先把关于总体的断言分成原假设与备择假设，再用样本决定是否拒绝原假设，并用两类错误与势函数衡量这个决定的可靠性。本页从拒绝域与势函数出发，沿 Neyman–Pearson 引理走到单调似然比与一致最优势检验，再介绍通用的广义似然比检验、$p$ 值、检验与置信集的对偶，最后汇总 $z$、$t$、$\chi^2$、$F$ 四种常见检验。

!!! tip "前置与后续"
    前置：样本、统计量与点估计见[统计推断](../probability/statistical-inference.md)，似然函数与最大似然估计见[点估计：矩估计与最大似然](estimation-mle.md)，充分统计量与 Fisher 信息见[充分统计量与 Cramér–Rao 下界](sufficiency-crlb.md)。
    后续：把线性约束写成检验见[最小二乘问题](../numerical-linear-algebra/least-squares.md)；用模拟代替渐近分布计算 $p$ 值见[蒙特卡罗方法](../../ml/monte-carlo.md)。

## 1. 原假设、备择与势函数

估计问题里没有「对错」，只有「准不准」；检验问题里必须先摆出一个待裁决的断言。法院的无罪推定是标准比喻：原假设 $H_0$ 是默认立场，只有在证据足够强时才拒绝它；备择假设 $H_1$ 是希望用数据证明的断言。两类错误因此天然不对称：冤枉好人（弃真）与放走坏人（取伪）的代价不同，检验把弃真概率压在一个小水平之下，再在此约束内尽量降低取伪概率。

!!! abstract "定义 1.1（原假设、备择假设与检验）"
    设总体的分布由参数 $\theta\in\Theta$ 决定，把 $\Theta$ 分成不相交的两部分 $\Theta_0$ 与 $\Theta_1$。称 $H_0:\theta\in\Theta_0$ 为**原假设**（null hypothesis），$H_1:\theta\in\Theta_1$ 为**备择假设**（alternative hypothesis）。若 $\Theta_0$ 只含一个点，称 $H_0$ 为**简单假设**（simple hypothesis），否则称为**复合假设**（composite hypothesis）；$H_1$ 的定义与之相同。
    
    检验（test）是样本空间的一个划分：**拒绝域**（rejection region）$R$ 与**接受域** $A=R^{c}$，当样本 $X\in R$ 时拒绝 $H_0$，当 $X\in A$ 时不拒绝。用**检验函数**（test function）$\varphi(x)=\mathbf{1}_{R}(x)$ 表示同一件事，$\varphi(X)=1$ 即拒绝。

!!! abstract "定义 1.2（势函数、两类错误与水平）"
    检验 $\varphi$ 的**势函数**（power function）为
    
    $$\beta(\theta)=\Pr_\theta(X\in R)=\mathbb{E}_\theta\varphi(X).$$
    
    当 $\theta\in\Theta_0$ 时，$\beta(\theta)$ 是**第一类错误**（弃真）的概率；当 $\theta\in\Theta_1$ 时，$1-\beta(\theta)$ 是**第二类错误**（取伪）的概率，而 $\beta(\theta)$ 称为该点的**功效**（power）。称
    
    $$\alpha_0=\sup_{\theta\in\Theta_0}\beta(\theta)$$
    
    为该检验的**尺寸**（size）；给定 $\alpha\in(0,1)$，若对一切 $\theta\in\Theta_0$ 有 $\beta(\theta)\le\alpha$，称 $\varphi$ 是**水平 $\alpha$**（level $\alpha$）的检验。

「水平」是一个上限而不是等式：尺寸 $\alpha_0$ 是实际的弃真上确界，水平 $\alpha$ 只要求 $\alpha_0\le\alpha$。离散分布里常常找不到使尺寸恰好等于 $\alpha$ 的临界值，实际尺寸会严格小于 $\alpha$，这种检验称为保守的。两类错误此消彼长：样本量固定时，把 $\alpha$ 压小通常要以抬高第二类错误为代价；在检验族固定时，唯一能同时改善两者的办法是增大样本量。这也解释了为什么只报告「在 $\alpha=0.05$ 下显著」会丢掉信息——后文的 $p$ 值把整个 $\alpha$ 轴上的结论压缩成一个数。

## 2. Neyman–Pearson 引理：简单假设的最优检验

最简单的情形是 $H_0:\theta=\theta_0$ 对 $H_1:\theta=\theta_1$，两个分布都完全已知。此时「最优」有明确含义：在所有水平 $\alpha$ 的检验里，挑在 $\theta_1$ 处功效最大的那个。直觉上应该拒绝那些「在 $H_1$ 下比在 $H_0$ 下更可能出现」的样本，也就是似然比 $f_1(x)/f_0(x)$ 大的样本；Neyman–Pearson 引理说明这个直觉不仅对，而且给出了唯一的最优形状。

!!! abstract "定义 2.1（最优势检验）"
    考虑 $H_0:\theta=\theta_0$ 对 $H_1:\theta=\theta_1$。设 $\varphi$ 是水平 $\alpha$ 的检验。若对任何水平 $\alpha$ 的检验 $\psi$ 都有
    
    $$\mathbb{E}_{\theta_1}\varphi(X)\ge\mathbb{E}_{\theta_1}\psi(X),$$
    
    则称 $\varphi$ 是水平 $\alpha$ 的**最优势检验**（most powerful test，MP 检验）。

!!! abstract "定理 2.1（Neyman–Pearson 引理）"
    设 $H_0$ 与 $H_1$ 下的密度分别为 $f_0$ 与 $f_1$（关于同一测度），给定 $0<\alpha<1$。
    
    (1) 存在常数 $k\ge0$ 与 $0\le\gamma\le1$，使检验
    
    $$\varphi^{*}(x)=\begin{cases}1, & f_1(x)>k f_0(x),\\ \gamma, & f_1(x)=k f_0(x),\\ 0, & f_1(x)<k f_0(x)\end{cases}$$
    
    满足 $\mathbb{E}_{\theta_0}\varphi^{*}(X)=\alpha$。
    
    (2) 若 $\varphi$ 是任一水平 $\alpha$ 的检验，则 $\mathbb{E}_{\theta_1}\varphi(X)\le\mathbb{E}_{\theta_1}\varphi^{*}(X)$。
    
    (3) 若 $\varphi$ 是水平 $\alpha$ 的最优势检验，则存在 $k\ge0$，使 $\varphi$ 在 $\{f_1\ne k f_0\}$ 上与上述形式的 $\varphi^{*}$ 几乎处处一致；$\{f_1=kf_0\}$ 上的取值只改变随机化方式，不影响尺寸与功效。

??? note "证明"
    **要证**：任何水平 $\alpha$ 的检验在 $\theta_1$ 处的功效都不超过 $\varphi^{*}$，且取等时检验必为似然比阈值形。
    
    **已知**：(1) $\varphi^{*}$ 按似然比 $f_1/f_0$ 与阈值 $k$ 定义，且 $\mathbb{E}_{\theta_0}\varphi^{*}=\alpha$；(2) $\varphi$ 满足 $\mathbb{E}_{\theta_0}\varphi\le\alpha$；(3) $k\ge0$。
    
    **第一步**（逐点定符号）：把样本空间按 $f_1-kf_0$ 的符号分成三块。在 $f_1>kf_0$ 上 $\varphi^{*}=1$，故 $(\varphi^{*}-\varphi)(f_1-kf_0)=(1-\varphi)(f_1-kf_0)\ge0$；在 $f_1<kf_0$ 上 $\varphi^{*}=0$，故 $(\varphi^{*}-\varphi)(f_1-kf_0)=-\varphi(f_1-kf_0)\ge0$；在 $f_1=kf_0$ 上该乘积为零。三块合起来，
    
    $$\int(\varphi^{*}-\varphi)(f_1-kf_0)\,\mathrm{d}\mu\ge0.$$
    
    **第二步**（拆成两个期望）：把上式拆开得 $\mathbb{E}_{\theta_1}\varphi^{*}-\mathbb{E}_{\theta_1}\varphi\ge k\big(\mathbb{E}_{\theta_0}\varphi^{*}-\mathbb{E}_{\theta_0}\varphi\big)=k(\alpha-\mathbb{E}_{\theta_0}\varphi)\ge0$，最后一步用了 $\mathbb{E}_{\theta_0}\varphi\le\alpha$。
    
    **结论**：$\mathbb{E}_{\theta_1}\varphi\le\mathbb{E}_{\theta_1}\varphi^{*}$，故 $\varphi^{*}$ 最优势；等号成立要求在 $f_1\ne kf_0$ 处 $\varphi=\varphi^{*}$ 几乎处处，且 $\mathbb{E}_{\theta_0}\varphi=\alpha$，这正是 (3) 所述的形状。$\square$

常数 $k$ 与 $\gamma$ 的存在性来自尾概率 $\alpha(k)=\Pr_{\theta_0}(f_1/f_0>k)$ 关于 $k$ 的单调性：取使 $\alpha(k)\le\alpha\le\alpha(k-)$ 的 $k$（$\alpha(k-)$ 为左极限），再用 $\gamma$ 补齐跳点。引理把「最优」压缩成一个形状：拒绝域是似然比的大值集。$\gamma$ 只在离散分布中起作用，它允许以概率 $\gamma$ 随机拒绝边界点，使尺寸恰好等于 $\alpha$；不做随机化就只能取到 $\alpha$ 以下最近的可达值，检验变保守。当 $f_0,f_1$ 同属一个指数族时，似然比是某个充分统计量 $T$ 的单调函数，阈值检验简化为 $T>t_0$；下一节把这个观察系统化。

## 3. 单调似然比与一致最优势检验

实际问题里的备择通常是复合的：不是 $\mu=\mu_1$ 一个点，而是 $\mu>\mu_0$ 一整片区域。我们希望同一个检验对 $H_1$ 中每个 $\theta$ 都同时达到最大功效，这就是一致最优势。Neyman–Pearson 只保证对单个 $\theta_1$ 最优；要让最优检验不随 $\theta_1$ 改变，分布族需要具备单调似然比。

!!! abstract "定义 3.1（单调似然比）"
    设 $\{f(x;\theta):\theta\in\Theta\subset\mathbb{R}\}$ 是一族密度，$T=T(X)$ 是统计量。若对任意 $\theta_1<\theta_2$，比值 $f(x;\theta_2)/f(x;\theta_1)$ 在 $f(x;\theta_1)>0$ 处作为 $T(x)$ 的函数非降，且 $f(x;\theta_1)=0<f(x;\theta_2)$ 时视为 $+\infty$，则称该族在 $T$ 上具有**单调似然比**（monotone likelihood ratio，MLR）。

!!! abstract "定义 3.2（一致最优势检验）"
    设 $H_0:\theta\in\Theta_0$ 对 $H_1:\theta\in\Theta_1$。若水平 $\alpha$ 的检验 $\varphi$ 满足：对任何水平 $\alpha$ 的检验 $\psi$ 以及每个 $\theta\in\Theta_1$，都有 $\mathbb{E}_\theta\varphi(X)\ge\mathbb{E}_\theta\psi(X)$，则称 $\varphi$ 是水平 $\alpha$ 的**一致最优势检验**（uniformly most powerful test，UMP 检验）。

!!! abstract "定理 3.1（Karlin–Rubin 定理）"
    设 $\{f(x;\theta)\}$ 在 $T(X)$ 上具有单调似然比。考虑检验问题 $H_0:\theta\le\theta_0$ 对 $H_1:\theta>\theta_0$：若 $t_0$ 使 $\Pr_{\theta_0}(T>t_0)=\alpha$，则拒绝域 $\{T>t_0\}$ 给出水平 $\alpha$ 的 UMP 检验。把不等号反向，$\{T<t_0\}$ 是 $H_0:\theta\ge\theta_0$ 对 $H_1:\theta<\theta_0$ 的 UMP 检验。上述陈述针对 $T$ 连续的情形；$T$ 离散时取满足 $\Pr_{\theta_0}(T>t_0)\le\alpha<\Pr_{\theta_0}(T\ge t_0)$ 的 $t_0$，检验的水平仍为 $\alpha$，尺寸可能小于 $\alpha$，用随机化可补足。

??? note "证明"
    **要证**：$\{T>t_0\}$ 是水平 $\alpha$ 的 UMP 检验。
    
    **已知**：(1) 族在 $T$ 上有单调似然比；(2) $\Pr_{\theta_0}(T>t_0)=\alpha$；(3) 任取 $\theta_1>\theta_0$。
    
    **第一步**（定水平）：单调似然比蕴含 $T$ 关于 $\theta$ 随机单调递增，即对 $\theta\le\theta_0$ 有 $\Pr_\theta(T>t_0)\le\Pr_{\theta_0}(T>t_0)=\alpha$，故该检验的水平为 $\alpha$。
    
    **第二步**（对每个 $\theta_1$ 套 Neyman–Pearson）：由单调似然比，$f(x;\theta_1)/f(x;\theta_0)$ 是 $T(x)$ 的非降函数，故似然比阈值检验等价于某个 $\{T>t(\theta_1)\}$。Neyman–Pearson 引理保证它是 $\theta_0$ 对 $\theta_1$ 的最优势检验。而 $t(\theta_1)$ 由 $\Pr_{\theta_0}(T>t(\theta_1))=\alpha$ 决定，该方程只含 $\theta_0$ 与 $\alpha$，与 $\theta_1$ 无关，故 $t(\theta_1)=t_0$。
    
    **结论**：同一个检验 $\{T>t_0\}$ 对每个 $\theta_1>\theta_0$ 都最优势，按定义就是 UMP。$\square$

验证单调似然比通常只需看指数族：若 $f(x;\theta)=h(x)c(\theta)\exp\big(w(\theta)T(x)\big)$ 且 $w$ 单调增，则对 $\theta_1<\theta_2$，

$$\frac{f(x;\theta_2)}{f(x;\theta_1)}=\frac{c(\theta_2)}{c(\theta_1)}\exp\big((w(\theta_2)-w(\theta_1))T(x)\big),$$

它是 $T(x)$ 的非降函数。正态均值（$T=\bar X$）、二项参数（$T=\sum X_i$）、泊松参数（$T=\sum X_i$）与指数尺度（$T=\sum X_i$）都属于指数族这一情形，因此单侧检验都有 UMP。均匀分布 $U(0,\theta)$ 不属于指数族，但直接计算比值可知：它在 $T\le\theta_1$ 时为 $(\theta_1/\theta_2)^n$，在 $\theta_1<T\le\theta_2$ 时为 $+\infty$，故关于 $T=\max X_i$ 非降，同样有 MLR 与单侧 UMP 检验。

双侧问题 $H_0:\theta=\theta_0$ 对 $H_1:\theta\ne\theta_0$ 一般没有 UMP 检验。原因在 Neyman–Pearson 引理的两侧要求相反：对 $\theta_1>\theta_0$，最优拒绝域在 $T$ 的高端；对 $\theta_1<\theta_0$，最优拒绝域在 $T$ 的低端。一个拒绝域不可能同时是两端的最优，除非 $\alpha$ 大到把两端都放进来。实用的补救是加约束（如无偏性）或改用下一节的广义似然比检验。

## 4. 广义似然比检验

现实模型几乎都带冗余参数：检验正态均值时 $\sigma^2$ 未知，比较两个样本时两个方差都未知。Neyman–Pearson 要求两个分布完全已知，Karlin–Rubin 要求一族单参数分布；带冗余参数时两者都不能直接套用。广义似然比检验（generalized likelihood ratio test，GLRT）换一个角度：分别算出 $H_0$ 内与全参数空间上的最大似然，若 $H_0$ 把似然压得足够低，就拒绝。它把复合假设的检验化成一个优化问题，代价是通常没有精确最优性，只有大样本保证。

!!! abstract "定义 4.1（广义似然比检验）"
    设样本的联合密度为 $L(\theta;x)$，$\Theta_0\subset\Theta$。**广义似然比统计量**为
    
    $$\lambda(x)=\frac{\sup_{\theta\in\Theta_0}L(\theta;x)}{\sup_{\theta\in\Theta}L(\theta;x)}.$$
    
    由于 $\Theta_0\subset\Theta$，有 $0\le\lambda(x)\le1$；$\lambda$ 越小，$H_0$ 越不可信。取 $\lambda_0$ 使 $\sup_{\theta\in\Theta_0}\Pr_\theta\big(\lambda(X)\le\lambda_0\big)\le\alpha$，则拒绝域 $\{\lambda(X)\le\lambda_0\}$ 称为水平 $\alpha$ 的**广义似然比检验**。等价地可用 $-2\log\lambda(X)$，拒绝域为 $\{-2\log\lambda(X)\ge c\}$。

!!! abstract "定理 4.1（Wilks 定理）"
    在正则条件下（$\Theta_0$ 是 $\Theta$ 内部的光滑低维子流形，观测独立同分布，Fisher 信息正定，参数不在边界上），当 $H_0$ 成立时
    
    $$-2\log\lambda(X)\xrightarrow{\ d\ }\chi^2_k,\qquad k=\dim\Theta-\dim\Theta_0.$$
    
    因此水平 $\alpha$ 的近似拒绝域为 $\{-2\log\lambda(X)\ge\chi^2_{k,1-\alpha}\}$，$p$ 值近似为 $\Pr(\chi^2_k\ge-2\log\lambda(x))$。

$k$ 是 $H_0$ 施加的独立约束个数。例如检验单个正态均值、方差未知时 $k=1$；检验三个均值相等时 $k=2$。Wilks 定理只是渐近结论：小样本、模型未嵌套、参数落在边界时都可能失效。边界情形最常见的修正来自 Chernoff：若 $H_0$ 把某个方差参数压在 $0$，零分布是 $\frac12\chi^2_0+\frac12\chi^2_1$ 的混合，直接用 $\chi^2_1$ 会把 $p$ 值高估一倍。

!!! abstract "命题 4.1（正态均值的 GLRT 等价于 $t$ 检验）"
    设 $X_1,\dots,X_n$ 独立同分布服从 $\mathcal{N}(\mu,\sigma^2)$，$\mu,\sigma^2$ 都未知。检验 $H_0:\mu=\mu_0$ 对 $H_1:\mu\ne\mu_0$，则广义似然比统计量为
    
    $$\lambda=\left(1+\frac{T^2}{n-1}\right)^{-n/2},\qquad T=\frac{\bar X-\mu_0}{S/\sqrt n},$$
    
    其中 $S^2=\frac{1}{n-1}\sum_{i=1}^n(X_i-\bar X)^2$。拒绝域 $\{\lambda\le\lambda_0\}$ 等价于 $\{\lvert T\rvert\ge t_{n-1,1-\alpha/2}\}$，也就是双侧 $t$ 检验的拒绝域。

??? note "推导"
    **目标**：算出 $\lambda$ 的表达式，并把它化成 $\lvert T\rvert$ 的单调函数。
    
    **已知**：$X_1,\dots,X_n$ 独立同分布服从 $\mathcal{N}(\mu,\sigma^2)$，联合密度为 $\prod_{i=1}^n(2\pi\sigma^2)^{-1/2}e^{-(x_i-\mu)^2/(2\sigma^2)}$。
    
    **第一步**（无约束最大似然）：对 $(\mu,\sigma^2)$ 一起最大化，得 $\hat\mu=\bar X$，$\hat\sigma^2=\frac1n\sum_i(X_i-\bar X)^2$，最大值为 $(2\pi\hat\sigma^2)^{-n/2}e^{-n/2}$。
    
    **第二步**（零假设下的最大似然）：固定 $\mu=\mu_0$，对 $\sigma^2$ 最大化，得 $\tilde\sigma^2=\frac1n\sum_i(X_i-\mu_0)^2=\hat\sigma^2+(\bar X-\mu_0)^2$，最大值为 $(2\pi\tilde\sigma^2)^{-n/2}e^{-n/2}$。
    
    **第三步**（取比值）：$\lambda=(\tilde\sigma^2/\hat\sigma^2)^{-n/2}$。由 $\sum_i(X_i-\mu_0)^2=\sum_i(X_i-\bar X)^2+n(\bar X-\mu_0)^2$ 得
    
    $$\frac{\tilde\sigma^2}{\hat\sigma^2}=1+\frac{n(\bar X-\mu_0)^2}{\sum_i(X_i-\bar X)^2}=1+\frac{T^2}{n-1},$$
    
    故 $\lambda=(1+T^2/(n-1))^{-n/2}$，它关于 $\lvert T\rvert$ 严格递减。
    
    **结论**：$\lambda\le\lambda_0$ 当且仅当 $\lvert T\rvert\ge c$；$H_0$ 下 $T\sim t_{n-1}$，取 $c=t_{n-1,1-\alpha/2}$ 就得到水平 $\alpha$ 的双侧 $t$ 检验。$\square$

## 5. $p$ 值与检验、置信集的对偶

检验的结论只有「拒绝」或「不拒绝」，而 $\alpha$ 是事先选定的；$p$ 值把证据强度连续化，让读者自己挑阈值。另一方面，区间估计与假设检验是同一件事的两种说法：置信集就是全体「不会被拒绝」的参数值。

!!! abstract "定义 5.1（$p$ 值）"
    设 $W=W(X)$ 是检验统计量，$W$ 的较大值支持 $H_1$。**$p$ 值**（$p$-value）定义为
    
    $$p(x)=\sup_{\theta\in\Theta_0}\Pr_\theta\big(W(X)\ge W(x)\big).$$
    
    若 $H_0$ 是简单假设，上确界退化为 $\Pr_{\theta_0}(W(X)\ge W(x))$。若统计量的较小值支持 $H_1$，把不等号反向。称 $p(X)$ 是**有效的**（valid），若对一切 $\theta\in\Theta_0$ 与 $\alpha\in(0,1)$ 有 $\Pr_\theta\big(p(X)\le\alpha\big)\le\alpha$。

对双侧 $z$ 检验，$p=2(1-\Phi(\lvert z\rvert))$；对双侧 $t$ 检验，$p=2\Pr(T_{n-1}\ge\lvert t\rvert)$。$p$ 值是统计量：样本固定后它是一个数，样本随机时它是随机变量；把它读成「$H_0$ 为真的概率」是常见错误，它衡量的是「若 $H_0$ 为真，出现不亚于观测的极端结果的概率」。对复合 $H_0$，取上确界使 $p$ 值在边界参数处也保持有效，代价是偏保守。

若拒绝域取为 $\{W\ge c_\alpha\}$ 且 $c_\alpha$ 由水平 $\alpha$ 定出，则 $p(x)\le\alpha$ 当且仅当样本落入水平 $\alpha$ 的拒绝域：这就是「$p\le\alpha$ 就拒绝」的由来，也是把 $p$ 值当作连续化显著性水平的依据。

!!! abstract "定理 5.1（检验与置信集的对偶）"
    对每个 $\theta_0\in\Theta$，设 $A(\theta_0)$ 是检验 $H_0:\theta=\theta_0$ 的水平 $\alpha$ 检验的接受域。定义
    
    $$C(x)=\{\theta_0\in\Theta:x\in A(\theta_0)\}.$$
    
    则 $C(X)$ 是置信水平 $1-\alpha$ 的**置信集**（confidence set），即对一切 $\theta$ 有 $\Pr_\theta\big(\theta\in C(X)\big)\ge1-\alpha$。反之，若 $C(X)$ 是 $1-\alpha$ 置信集，则 $A(\theta_0)=\{x:\theta_0\in C(x)\}$ 是水平 $\alpha$ 检验的接受域。

??? note "证明"
    **要证**：由一族水平 $\alpha$ 检验的接受域反解出的 $C(X)$ 满足 $\Pr_\theta(\theta\in C(X))\ge1-\alpha$。
    
    **已知**：对每个 $\theta_0$，$\Pr_{\theta_0}(X\in A(\theta_0))\ge1-\alpha$。
    
    **第一步**（把集合关系翻译成事件）：$x\in A(\theta_0)$ 当且仅当 $\theta_0\in C(x)$；取 $x=X$，事件 $\{\theta\in C(X)\}$ 与 $\{X\in A(\theta)\}$ 相同。
    
    **第二步**（代入水平条件）：对任意固定的真值 $\theta$，
    
    $$\Pr_\theta\big(\theta\in C(X)\big)=\Pr_\theta\big(X\in A(\theta)\big)\ge1-\alpha.$$
    
    **结论**：$C(X)$ 的覆盖概率不低于 $1-\alpha$；把上述两步反向读，得到逆命题。$\square$

对偶的实用价值在于：不必为每个区间单独找枢轴量，只要把检验的接受域对参数反解。$z$ 检验的接受域 $\lvert\bar X-\mu_0\rvert\le z_{1-\alpha/2}\sigma/\sqrt n$ 反解出区间 $\bar X\pm z_{1-\alpha/2}\sigma/\sqrt n$；$t$ 检验反解出 $\bar X\pm t_{n-1,1-\alpha/2}S/\sqrt n$；方差检验 $\chi^2=(n-1)S^2/\sigma_0^2$ 反解出

$$\left[\frac{(n-1)S^2}{\chi^2_{n-1,1-\alpha/2}},\ \frac{(n-1)S^2}{\chi^2_{n-1,\alpha/2}}\right].$$

单侧检验对应单侧置信限：接受 $H_0:\mu\le\mu_0$ 的检验反解出下限 $\bar X-z_{1-\alpha}\sigma/\sqrt n$，接受 $H_0:\mu\ge\mu_0$ 的检验反解出上限 $\bar X+z_{1-\alpha}\sigma/\sqrt n$。对偶要求检验与置信集用同一个 $\alpha$：$1-\alpha$ 区间对应显著性水平 $\alpha$ 的检验；把 $\alpha$ 与 $1-\alpha$ 弄混是区间与检验结论矛盾的常见来源。

## 6. 常见检验：$z$、$t$、$\chi^2$、$F$

经典检验大多能写成同一个模板：构造一个在 $H_0$ 下分布已知的统计量，拒绝域取该分布的两侧或单侧尾部。其中 $z$、$t$、$F$ 检验是正态模型下的广义似然比检验；Pearson $\chi^2$ 统计量与多项分布的似然比统计量渐近等价，相差一个二阶小量。下表汇总记号：$S^2$ 为样本方差，$S_p^2=\frac{(n_1-1)S_1^2+(n_2-1)S_2^2}{n_1+n_2-2}$ 为合并方差，$k$ 为组数或类别数，$\delta_0$ 为 $H_0$ 下的均值差，$MSB$ 与 $MSW$ 分别为组间与组内均方。

| 场景 | 检验统计量 | $H_0$ 下的分布 | 水平 $\alpha$ 的拒绝域 |
| :--- | :--- | :--- | :--- |
| 单样本均值，$\sigma$ 已知 | $Z=\dfrac{\bar X-\mu_0}{\sigma/\sqrt n}$ | $\mathcal{N}(0,1)$ | $\lvert Z\rvert>z_{1-\alpha/2}$ |
| 单样本均值，$\sigma$ 未知 | $T=\dfrac{\bar X-\mu_0}{S/\sqrt n}$ | $t_{n-1}$ | $\lvert T\rvert>t_{n-1,1-\alpha/2}$ |
| 配对样本 | $T=\dfrac{\bar D}{S_D/\sqrt n}$ | $t_{n-1}$ | $\lvert T\rvert>t_{n-1,1-\alpha/2}$ |
| 两样本均值差，方差相等 | $T=\dfrac{\bar X-\bar Y-\delta_0}{S_p\sqrt{1/n_1+1/n_2}}$ | $t_{n_1+n_2-2}$ | $\lvert T\rvert>t_{n_1+n_2-2,1-\alpha/2}$ |
| 单样本方差 | $\chi^2=\dfrac{(n-1)S^2}{\sigma_0^2}$ | $\chi^2_{n-1}$ | $\chi^2<\chi^2_{n-1,\alpha/2}$ 或 $\chi^2>\chi^2_{n-1,1-\alpha/2}$ |
| 两样本方差比 | $F=\dfrac{S_1^2}{S_2^2}$ | $F_{n_1-1,n_2-1}$ | $F<F_{n_1-1,n_2-1,\alpha/2}$ 或 $F>F_{n_1-1,n_2-1,1-\alpha/2}$ |
| 拟合优度 | $X^2=\sum_i\dfrac{(O_i-E_i)^2}{E_i}$ | $\chi^2_{k-1-m}$ | $X^2>\chi^2_{k-1-m,1-\alpha}$ |
| 列联表独立性 | $X^2=\sum_{i,j}\dfrac{(O_{ij}-E_{ij})^2}{E_{ij}}$ | $\chi^2_{(r-1)(c-1)}$ | $X^2>\chi^2_{(r-1)(c-1),1-\alpha}$ |
| 单因素方差分析 | $F=\dfrac{MSB}{MSW}$ | $F_{k-1,N-k}$ | $F>F_{k-1,N-k,1-\alpha}$ |

单侧检验把表中的两侧拒绝域换成相应一侧的尾部：例如 $H_1:\mu>\mu_0$ 用 $Z>z_{1-\alpha}$ 或 $T>t_{n-1,1-\alpha}$，$H_1:\sigma^2>\sigma_0^2$ 用 $\chi^2>\chi^2_{n-1,1-\alpha}$。

$z$ 检验要求 $\sigma$ 已知，现实中很少见；$t$ 检验用 $S$ 代替 $\sigma$，多出的不确定性由 $t$ 分布补偿，因此在正态总体下精确，在非正态大样本下由中心极限定理近似。两样本合并 $t$ 检验假设两总体方差相等；方差不齐时改用 Welch 调整，自由度按 Welch–Satterthwaite 公式取小数。$\chi^2$ 拟合优度通常要求每个格子的期望频数至少为 $5$，否则应合并类别或用精确检验；$F$ 检验对非正态极其敏感，比较方差前应先看残差，必要时改用 Levene 或 Brown–Forsythe 检验。

功效与样本量：单侧 $z$ 检验在 $\mu=\mu_0+\delta$ 处的功效为

$$\beta(\mu_0+\delta)=\Phi\left(\frac{\delta\sqrt n}{\sigma}-z_{1-\alpha}\right),$$

给定目标功效 $1-\beta_{\mathrm{II}}$（$\beta_{\mathrm{II}}$ 为允许的第二类错误概率），所需样本量约为

$$n\approx\left(\frac{(z_{1-\alpha}+z_{1-\beta_{\mathrm{II}}})\sigma}{\delta}\right)^2.$$

双侧检验把 $z_{1-\alpha}$ 换成 $z_{1-\alpha/2}$；$t$ 检验把 $z$ 分位数换成 $t$ 分位数后再迭代求解。样本量公式说明：检验族固定时，想同时压低两类错误只能增加 $n$；这也解释了为什么小样本研究里「不显著」往往只反映功效不足。

## 例题

!!! example "例 1.1（单侧 $z$ 检验的功效与样本量）"
    某灌装机的灌装量服从 $\mathcal{N}(\mu,4)$（标准差 $2$ 克），标准要求平均灌装量不超过 $500$ 克。取 $n=16$，在 $\alpha=0.05$ 下检验 $H_0:\mu\le500$ 对 $H_1:\mu>500$，并求真实 $\mu=501$ 时的功效；若要功效达到 $0.9$，样本量至少多大？

??? note "解答"
    拒绝域为 $\bar X>500+z_{0.95}\cdot2/4=500+1.645\times0.5=500.82$。真值为 $501$ 时 $\bar X\sim\mathcal{N}(501,0.25)$，功效
    
    $$\Pr(\bar X>500.82)=1-\Phi\left(\frac{500.82-501}{0.5}\right)=1-\Phi(-0.36)\approx0.64.$$
    
    由样本量公式，$n\ge\big((z_{0.95}+z_{0.90})\cdot2/1\big)^2=(2.927\times2)^2\approx34.3$，故取 $n=35$。$\square$

!!! example "例 2.1（指数总体的 Neyman–Pearson 检验）"
    设 $X_1,\dots,X_5$ 独立同分布服从指数分布，密度为 $\theta^{-1}e^{-x/\theta}$。检验 $H_0:\theta=1$ 对 $H_1:\theta=2$，取 $\alpha=0.05$。求最优势检验的拒绝域与功效；若备择改为 $\theta=3$，拒绝域是否改变？

??? note "解答"
    似然比为 $f_2/f_1=2^{-5}\exp\big((1-1/2)\sum_i x_i\big)$，关于 $\sum_i x_i$ 递增，故 Neyman–Pearson 检验的拒绝域为 $\sum_i X_i\ge c$。$H_0$ 下 $2\sum_i X_i\sim\chi^2_{10}$，故
    
    $$c=\frac{\chi^2_{10,0.95}}{2}=\frac{18.307}{2}=9.154.$$
    
    功效为 $\Pr_{\theta=2}\big(\sum_iX_i\ge9.154\big)=\Pr(\chi^2_{10}\ge9.154)\approx0.518$。换成 $\theta=3$ 时，似然比仍关于 $\sum_iX_i$ 递增，拒绝域形状不变、仍为 $\sum_iX_i\ge9.154$；功效变为 $\Pr(\chi^2_{10}\ge18.307/3)\approx0.809$。这正是单调似然比的含义：拒绝域不随备择值变，变的只是功效。$\square$

!!! example "例 3.1（$t$ 检验与对偶区间）"
    $n=16$ 的正态样本给出 $\bar x=10.6$、$s=1.2$。检验 $H_0:\mu=10$ 对 $H_1:\mu\ne10$，取 $\alpha=0.05$；求 $p$ 值与 $95\%$ 置信区间，并用对偶解释两个结论一致。

??? note "解答"
    检验统计量 $t=(10.6-10)/(1.2/4)=2.00$，自由度 $15$。临界值 $t_{15,0.975}=2.131>2.00$，故不拒绝 $H_0$；$p=2\Pr(T_{15}\ge2.00)\approx0.064$。由定理 5.1，把接受域反解得到
    
    $$10.6\pm2.131\times0.3=[9.96,\ 11.24].$$
    
    $10$ 落在区间内，正对应「不拒绝 $\mu=10$」；若数据使 $\lvert t\rvert\ge2.131$，则 $10$ 会落到区间外，两个结论同步翻转。$\square$

## 习题

1. 抛硬币 $20$ 次，记正面次数为 $X$。检验 $H_0:p\le0.3$ 对 $H_1:p>0.3$，取 $\alpha=0.05$。求精确拒绝域、实际尺寸，以及 $p=0.5$ 处的功效。
2. 正态总体取 $n=10$，样本方差 $s^2=0.04$。检验 $H_0:\sigma^2=0.02$ 对 $H_1:\sigma^2\ne0.02$，取 $\alpha=0.05$。写出检验统计量与结论，并求 $p$ 值。
3. 正态总体已知 $\sigma=1$，$n=25$，$\bar x=5.2$。求 $\mu$ 的 $95\%$ 置信区间，并据此判断 $H_0:\mu=5.5$ 在 $\alpha=0.05$ 下是否被拒绝。

??? note "习题答案"
    **1.** 拒绝域形如 $X\ge k$。计算得 $\Pr_{0.3}(X\ge10)=0.048\le0.05$，而 $\Pr_{0.3}(X\ge9)=0.113>0.05$，故拒绝域为 $X\ge10$，实际尺寸 $0.048<0.05$——离散分布取不到恰好 $0.05$，检验偏保守。$p=0.5$ 时功效为 $\Pr_{0.5}(X\ge10)\approx0.588$。
    
    **2.** 统计量 $\chi^2=(n-1)s^2/\sigma_0^2=9\times0.04/0.02=18$，自由度 $9$。临界值 $\chi^2_{9,0.025}=2.700$、$\chi^2_{9,0.975}=19.023$，$18$ 落在两者之间，故不拒绝。双侧 $p$ 值为 $2\min\{\Pr(\chi^2_9\le18),\Pr(\chi^2_9\ge18)\}\approx0.070$。
    
    **3.** 区间为 $\bar x\pm z_{0.975}\sigma/\sqrt n=5.2\pm1.96\times0.2=[4.808,\ 5.592]$。$5.5$ 落在区间内，故不拒绝 $H_0$；直接计算 $z=(5.2-5.5)/0.2=-1.5$，$\lvert z\rvert=1.5<1.96$，结论一致。

## 相关页面

- [统计推断](../probability/statistical-inference.md)：样本、点估计、区间估计与假设检验的全景。
- [点估计：矩估计与最大似然](estimation-mle.md)：似然函数、MLE 与渐近正态性，是广义似然比检验的基础。
- [充分统计量与 Cramér–Rao 下界](sufficiency-crlb.md)：Fisher 信息与估计效率，是理解 Wilks 定理正则条件的背景。
- [概率论基础](../probability/foundations.md)：分布、条件分布、期望与方差。
- [母函数、特征函数与极限定理](../probability/generating-functions.md)：中心极限定理，$z$ 与 $\chi^2$ 检验的渐近依据。
- [最小二乘问题](../numerical-linear-algebra/least-squares.md)：线性模型中的 $F$ 检验与方差分析。
- [蒙特卡罗方法](../../ml/monte-carlo.md)：用重采样估计 $p$ 值与检验的功效。
