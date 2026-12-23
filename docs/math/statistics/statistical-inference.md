# 统计推断

概率论在分布已知时计算事件的概率，统计推断则只用样本 $X_1,\dots,X_n$ 反推未知参数 $\theta$：它等于多少、可能落在什么范围、关于它的断言能否得到数据支持。三条主线——点估计、区间估计与假设检验——共享同一套评价语言：偏差与均方误差、覆盖概率与置信系数、水平与功效。这一页把三条主线的模型、代表定理与短证压成一页速览，系统方法与更多例子见[点估计](estimation-mle.md)、[区间估计](interval-estimation.md)与[假设检验](hypothesis-testing.md)，页面分工见[数理统计](index.md)。

!!! tip "前置与后续"
    前置：[概率论基础](../probability/foundations.md)给出分布、期望方差与分位数；[母函数、特征函数与极限定理](../probability/generating-functions.md)给出独立和与极限定理。
    后续：系统的方法、最优性与更多例子见[点估计](estimation-mle.md)与[假设检验](hypothesis-testing.md)。

## 1. 样本模型与评价准则：无偏、均方误差与相合

推断的全部信息都装在 $n$ 次重复观测里：把观测看成相互独立、同分布的随机变量，才能谈论估计量的偏差与波动。评价估计量时，无偏、均方误差与相合回答三个不同问题，彼此不能替代。

!!! abstract "定义 1.1（样本、统计量与抽样分布）"
    设总体 $X$ 的分布属于族 $\{f(x\mid\theta):\theta\in\Theta\}$，记 $\mu=\mathbb E_\theta X$、$\sigma^2=\operatorname{Var}_\theta X<\infty$。与 $X$ 同分布且相互独立的 $X_1,\dots,X_n$ 称为容量为 $n$ 的**样本**（sample）；不含未知参数 $\theta$ 的样本函数 $T(X_1,\dots,X_n)$ 称为**统计量**（statistic），其分布称为**抽样分布**（sampling distribution）。常用 $\bar X=\frac1n\sum_{i=1}^nX_i$ 与 $S^2=\frac1{n-1}\sum_{i=1}^n(X_i-\bar X)^2$，记 $S=\sqrt{S^2}$。定义不要求 $T$ 无偏，也不要求 $T$ 的值域落在 $\Theta$ 内。

!!! abstract "定义 1.2（无偏、均方误差与相合）"
    设 $\hat\theta_n$ 是基于容量 $n$ 样本的估计量。若对一切 $\theta\in\Theta$ 有 $\mathbb E_\theta\hat\theta_n=\theta$，称 $(\hat\theta_n)$ **无偏**（unbiased）；定义偏差（bias）$\operatorname{bias}_\theta(\hat\theta_n)=\mathbb E_\theta\hat\theta_n-\theta$ 与均方误差（MSE）$\operatorname{MSE}_\theta(\hat\theta_n)=\mathbb E_\theta[(\hat\theta_n-\theta)^2]$。若 $n\to\infty$ 时 $\hat\theta_n\xrightarrow{P}\theta$ 对一切 $\theta\in\Theta$ 成立，称 $(\hat\theta_n)$ **相合**（consistent）。定义不要求无偏估计一定存在，也不把无偏当作相合的充分条件。

!!! abstract "定理 1.1（样本均值与样本方差的矩）"
    设 $\mathbb E_\theta X^2<\infty$，则

    $$\mathbb E_\theta\bar X=\mu,\qquad \operatorname{Var}_\theta\bar X=\frac{\sigma^2}{n},\qquad \mathbb E_\theta S^2=\sigma^2.$$

??? note "证明"
    **要证**：上述三个等式对一切 $\theta\in\Theta$ 成立。

    **已知**：$X_1,\dots,X_n$ 独立同分布，$\mathbb E_\theta X_i=\mu$，$\operatorname{Var}_\theta X_i=\sigma^2<\infty$。

    **第一步**（均值与方差）：由期望的线性性，$\mathbb E_\theta\bar X=\frac1n\sum_{i=1}^n\mu=\mu$；由独立性，$\operatorname{Var}_\theta\bar X=\frac1{n^2}\sum_{i=1}^n\sigma^2=\frac{\sigma^2}{n}$。

    **第二步**（平方和分解）：直接展开得

    $$\sum_{i=1}^n(X_i-\bar X)^2=\sum_{i=1}^n(X_i-\mu)^2-n(\bar X-\mu)^2.$$

    **第三步**（取期望）：右端的期望为 $n\sigma^2-n\cdot\frac{\sigma^2}{n}=(n-1)\sigma^2$，除以 $n-1$ 得 $\mathbb E_\theta S^2=\sigma^2$。

    **结论**：三个等式成立。$\square$

$S^2$ 的分母取 $n-1$ 是为了抵消 $\bar X$ 消耗的一个自由度；若除以 $n$，期望变成 $\frac{n-1}{n}\sigma^2$，会系统性低估方差。由定义还直接得到 $\operatorname{MSE}_\theta(\hat\theta_n)=\operatorname{Var}_\theta(\hat\theta_n)+(\operatorname{bias}_\theta(\hat\theta_n))^2$，所以无偏只让第二项为零，不能代替对方差的比较；相合则是 $n\to\infty$ 的极限性质。定理只用独立同分布与有限二阶矩，不要求总体正态；但支撑随 $\theta$ 移动时（如 $U(0,\theta)$），$\bar X$ 与 $S^2$ 并不包含样本的全部信息，极值 $\max_iX_i$ 才是关键统计量。

## 2. 点估计：矩估计与极大似然

把参数压成一个数，最常用的两种构造是把样本矩与总体矩相等，或选让观测出现概率最大的参数。它们都不需要先验信息，但也都可能失败：样本矩与总体矩相等的方程组可能无解或不唯一，极大似然估计也可能在边界取到。

!!! abstract "定义 2.1（矩估计与极大似然估计）"
    设 $X_1,\dots,X_n$ 独立同分布，密度或质量函数为 $f(x\mid\theta)$，$\theta=(\theta_1,\dots,\theta_k)\in\Theta$。**矩估计**：令样本矩等于总体矩

    $$m_j=\frac1n\sum_{i=1}^nX_i^j=\mu_j'(\theta)=\mathbb E_\theta X^j,\qquad j=1,\dots,k,$$

    若该方程组在 $\Theta$ 内有解，任一解 $\hat\theta$ 称为 $\theta$ 的矩估计。**极大似然估计**（MLE）：观测 $x$ 后定义

    $$L(\theta\mid x)=\prod_{i=1}^n f(x_i\mid\theta),\qquad \ell(\theta)=\log L(\theta\mid x),$$

    使 $L(\cdot\mid x)$ 在 $\Theta$ 上取最大值的 $\hat\theta$ 称为 MLE。似然方程指 $\partial_{\theta_i}\ell(\theta)=0$（$i=1,\dots,k$）。定义不要求最大值在 $\Theta$ 的内点取到，也不要求最大值唯一或该方程有解。

!!! abstract "定理 2.1（MLE 的不变性）"
    设 $\hat\theta$ 是 $\theta$ 的 MLE，$g$ 是 $\Theta$ 上的函数，记 $g(\Theta)=\{g(\theta):\theta\in\Theta\}$。定义诱导似然

    $$L^*(\eta\mid x)=\sup_{\theta\in\Theta:\,g(\theta)=\eta}L(\theta\mid x),\qquad \eta\in g(\Theta).$$

    则 $g(\hat\theta)$ 是 $\eta=g(\theta)$ 的 MLE。

??? note "证明"
    **要证**：对一切 $\eta\in g(\Theta)$，有 $L^*(\eta\mid x)\le L^*(g(\hat\theta)\mid x)$。

    **已知**：$\hat\theta$ 使 $L(\theta\mid x)$ 在 $\Theta$ 上取最大值；$L^*$ 的定义如上。

    **第一步**（下界）：集合 $\{\theta:g(\theta)=g(\hat\theta)\}$ 含 $\hat\theta$，故 $L^*(g(\hat\theta)\mid x)\ge L(\hat\theta\mid x)$。

    **第二步**（上界）：对任意 $\eta$，凡 $g(\theta)=\eta$ 的 $\theta$ 都满足 $L(\theta\mid x)\le L(\hat\theta\mid x)$，故 $L^*(\eta\mid x)\le L(\hat\theta\mid x)$。

    **结论**：$L^*(\eta\mid x)\le L^*(g(\hat\theta)\mid x)$，即 $g(\hat\theta)$ 最大化 $L^*$。$\square$

不变性只说明换参数化后 MLE 随函数走，不保证估计量无偏：对 $\mathcal N(\mu,\sigma^2)$ 样本，$\hat\mu=\bar X$ 无偏，而 $\hat\sigma^2=\frac1n\sum_i(X_i-\bar X)^2$ 有偏。最大值也常在边界：$U(0,\theta)$ 的似然在 $\theta\ge\max_i x_i$ 时为 $\theta^{-n}$，故 $\hat\theta=\max_i x_i$，似然方程无根；矩估计 $2\bar X$ 的观测值 $2\bar x$ 也可能小于 $\max_i x_i$，与支撑约束冲突。系统方法与更多例子见[点估计](estimation-mle.md)。

## 3. 信息与下界：Fisher 信息量与 Cramér–Rao 下界

无偏只排除了系统偏差，没有说明方差能小到什么程度。Fisher 信息量用一个期望刻画样本对参数的敏感度，Cramér–Rao 下界给出任何无偏估计都无法突破的方差下限，也是判断有效性的参照。

!!! abstract "定义 3.1（Fisher 信息量）"
    设 $f(x\mid\theta)$ 关于 $\theta$ 可微。单个观测的 **Fisher 信息量**（Fisher information）为

    $$I(\theta)=\mathbb E_\theta\!\left[\left(\partial_\theta\log f(X\mid\theta)\right)^2\right],$$

    容量 $n$ 的独立同分布样本的信息量为 $nI(\theta)$。定义要求 $0<I(\theta)<\infty$，但不要求支撑 $S_\theta=\{x:f(x\mid\theta)>0\}$ 与 $\theta$ 无关；这一正则条件在定理 3.1 中单独列出。

!!! abstract "定理 3.1（Cramér–Rao 下界）"
    设 $X_1,\dots,X_n$ 独立同分布，密度或质量函数为 $f(x\mid\theta)$，支撑 $S_\theta$ 不依赖 $\theta$，$I(\theta)\in(0,\infty)$，且可在积分号下对 $\theta$ 求导。若 $W=W(X_1,\dots,X_n)$ 是 $\theta$ 的无偏估计，则

    $$\operatorname{Var}_\theta W\ge\frac{1}{nI(\theta)}.$$

??? note "证明"
    **要证**：$\operatorname{Var}_\theta W\ge\frac1{nI(\theta)}$。

    **已知**：$\mathbb E_\theta W=\theta$；$X_1,\dots,X_n$ 独立同分布；支撑不依赖 $\theta$，故可交换求导与积分；记 $\ell(\theta)=\log L(\theta\mid x)$。

    **第一步**（无偏等式求导）：由 $\mathbb E_\theta W=\theta$ 两边对 $\theta$ 求导，并用 $\partial_\theta f(x\mid\theta)=f(x\mid\theta)\partial_\theta\log f(x\mid\theta)$，得 $\mathbb E_\theta[W\partial_\theta\ell(\theta)]=1$；同理由 $\int L(\theta\mid x)\,\mathrm dx=1$ 得 $\mathbb E_\theta[\partial_\theta\ell(\theta)]=0$，对单个观测也有 $\mathbb E_\theta[\partial_\theta\log f(X\mid\theta)]=0$。

    **第二步**（Cauchy–Schwarz）：于是

    $$1=\mathbb E_\theta[W\,\partial_\theta\ell(\theta)]=\operatorname{Cov}_\theta\big(W,\partial_\theta\ell(\theta)\big),\qquad 1\le\operatorname{Var}_\theta(W)\operatorname{Var}_\theta(\partial_\theta\ell(\theta)).$$

    **第三步**（计算信息量）：由独立同分布与零均值，$\operatorname{Var}_\theta(\partial_\theta\ell(\theta))=\sum_{i=1}^n\operatorname{Var}_\theta\big(\partial_\theta\log f(X_i\mid\theta)\big)=nI(\theta)$。

    **结论**：代入得 $\operatorname{Var}_\theta W\ge\frac1{nI(\theta)}$。$\square$

下界依赖支撑不随 $\theta$ 变化、积分与求导可交换、$I(\theta)>0$ 三个前提；支撑移动时 $U(0,\theta)$ 是反例：无偏估计 $\frac{n+1}{n}\max_iX_i$ 的方差为 $\frac{\theta^2}{n(n+2)}$，小于形式地按 $I(\theta)=\theta^{-2}$ 算出的 $\theta^2/n$，下界失效。即使下界成立，它也可能严格小于无偏估计能达到的最小方差，因此不能仅凭「没有达到下界」断言不存在一致最小方差无偏估计（UMVUE）；更多讨论见[点估计](estimation-mle.md)。

## 4. 区间估计：覆盖概率与枢轴量

点估计给一个数，却不说这个数可能偏多远；区间估计把答案写成随机区间，并保证重复抽样下的覆盖比例。构造区间的常用入口是枢轴量：找一个分布不依赖 $\theta$ 的量，夹住它的分位数，再反解参数。

!!! abstract "定义 4.1（覆盖概率与置信区间）"
    设样本 $X=(X_1,\dots,X_n)$ 的分布由 $\theta\in\Theta$ 决定，$C(X)\subset\Theta$ 为集合估计量。$P_\theta(\theta\in C(X))$ 称为**覆盖概率**（coverage probability）；当 $C(X)$ 取区间 $[\hat\theta_L(X),\hat\theta_U(X)]$ 时，它等于 $P_\theta(\hat\theta_L(X)\le\theta\le\hat\theta_U(X))$。**置信系数**（confidence coefficient）为 $\inf_{\theta\in\Theta}P_\theta(\theta\in C(X))$；若它至少为 $1-\alpha$，称 $C(X)$ 为置信水平 $1-\alpha$ 的**置信集**（confidence set），区间情形称为**置信区间**（confidence interval）。定义不要求等号处处成立，也不要求 $C(x)$ 为区间；覆盖概率描述的是随机区间在重复抽样中的行为，不是参数 $\theta$ 本身带概率。

!!! abstract "定理 4.1（枢轴量法）"
    设 $Q(X,\theta)$ 为枢轴量，即其分布不依赖 $\theta$，常数 $a<b$ 满足 $P(a\le Q(X,\theta)\le b)=1-\alpha$。若对每个样本点 $x$，集合

    $$C(x)=\{\theta\in\Theta:a\le Q(x,\theta)\le b\}$$

    都是区间，则 $C(X)$ 是置信水平 $1-\alpha$ 的置信区间。

??? note "证明"
    **要证**：$P_\theta(\theta\in C(X))=1-\alpha$ 对一切 $\theta$ 成立，且 $C(X)$ 为区间。

    **已知**：$Q$ 的分布不依赖 $\theta$，$P(a\le Q(X,\theta)\le b)=1-\alpha$ 与 $\theta$ 无关；对每个 $x$，$C(x)$ 是区间。

    **第一步**（事件等价）：固定 $\theta$，由 $C$ 的定义，$\theta\in C(X)$ 当且仅当 $a\le Q(X,\theta)\le b$。

    **第二步**（取概率）：于是 $P_\theta(\theta\in C(X))=P(a\le Q(X,\theta)\le b)=1-\alpha$。

    **结论**：$C(X)$ 覆盖 $\theta$ 的概率恒为 $1-\alpha$，且按假设它是区间。$\square$

记 $z_p$ 与 $t_{\nu,p}$ 分别为 $\mathcal N(0,1)$ 与 $t_\nu$ 分布的 $p$ 分位数。对 $\mathcal N(\mu,\sigma^2)$ 样本，$\sigma$ 已知时取 $Q=(\bar X-\mu)/(\sigma/\sqrt n)\sim\mathcal N(0,1)$，得 $\bar X\pm z_{1-\alpha/2}\sigma/\sqrt n$；$\sigma$ 未知时取 $Q=(\bar X-\mu)/(S/\sqrt n)\sim t_{n-1}$，得 $\bar X\pm t_{n-1,1-\alpha/2}S/\sqrt n$。$\theta$ 固定而区间随机，所以「95% 置信区间」不是「$\theta$ 有 95% 概率落在其中」，概率只属于抽样程序；离散分布下通常只能保守地取到覆盖概率不低于 $1-\alpha$。更一般的构造与评价见[区间估计](interval-estimation.md)。

## 5. 假设检验：水平、功效与 $p$ 值

假设检验把参数空间分成互补的两部分，再问数据更支持哪一边。判决由拒绝域作出，评价看两类错误：原假设下拒绝得太频繁是水平失控，备择下拒绝得太少是功效不足；$p$ 值把观测压成一条证据刻度。

!!! abstract "定义 5.1（拒绝域、水平、功效与 $p$ 值）"
    设样本 $X=(X_1,\dots,X_n)$ 的分布为 $P_\theta$，$\Theta_0\subset\Theta$。检验 $H_0:\theta\in\Theta_0$ 对 $H_1:\theta\in\Theta\setminus\Theta_0$，拒绝域为 $W$，功效函数为 $\pi(\theta)=P_\theta(X\in W)$。若 $\sup_{\theta\in\Theta_0}\pi(\theta)=\alpha_0$，称 $\alpha_0$ 为**真实水平**（size）；若对事先给定的显著性水平 $\alpha$ 有 $\sup_{\theta\in\Theta_0}\pi(\theta)\le\alpha$，称该检验为水平 $\alpha$ 的检验。对 $\theta\in\Theta_0$，$\pi(\theta)$ 是第一类错误概率；对 $\theta\in\Theta\setminus\Theta_0$，$\pi(\theta)$ 是**功效**（power），$1-\pi(\theta)$ 是第二类错误概率。若对每个 $\alpha$ 取水平 $\alpha$ 的拒绝域 $W_\alpha$，且 $W_\alpha$ 随 $\alpha$ 增大，定义

    $$p(x)=\inf\{\alpha:x\in W_\alpha\},$$

    称为 **$p$ 值**（p-value）；当 $W_\alpha=\{T\ge c_\alpha\}$ 时，它等于 $\sup_{\theta\in\Theta_0}P_\theta(T(X)\ge T(x))$。定义不要求 $\Theta_0$ 为单点集，也不把「不拒绝」等同于「接受」。

!!! abstract "定理 5.1（检验与置信集的对偶）"
    对每个 $\theta_0\in\Theta$，设 $A(\theta_0)$ 是检验 $H_0:\theta=\theta_0$ 的一个水平 $\alpha$ 检验的接受域，即 $P_{\theta_0}(X\in A(\theta_0))\ge1-\alpha$。定义

    $$C(x)=\{\theta_0\in\Theta:x\in A(\theta_0)\}.$$

    则 $C(X)$ 是置信水平至少 $1-\alpha$ 的置信集。

??? note "证明"
    **要证**：对每个 $\theta\in\Theta$，$P_\theta(\theta\in C(X))\ge1-\alpha$。

    **已知**：对每个 $\theta_0$，$P_{\theta_0}(X\in A(\theta_0))\ge1-\alpha$；$C(x)=\{\theta_0:x\in A(\theta_0)\}$。

    **第一步**（事件等价）：固定 $\theta$，由 $C$ 的定义，$\theta\in C(X)$ 当且仅当 $X\in A(\theta)$。

    **第二步**（取概率）：于是 $P_\theta(\theta\in C(X))=P_\theta(X\in A(\theta))\ge1-\alpha$。

    **结论**：$C(X)$ 是置信水平至少 $1-\alpha$ 的置信集。$\square$

拒绝域是样本空间中的集合，接受域反解成参数空间中的集合 $C(x)$，它未必是区间；双侧检验的 $p$ 值是两侧尾部概率之和在 $\Theta_0$ 上的上确界。真实水平是 $\sup_{\theta\in\Theta_0}\pi(\theta)$，水平是事先规定的上界，功效是备择下的拒绝概率，三者不能混说；$p$ 值只在 $H_0$ 下计算，不是「$H_0$ 为真的概率」，不拒绝 $H_0$ 也不等于接受 $H_0$。对 $H_0:\mu=\mu_0$，$\sigma$ 未知的正态均值检验用 $T=(\bar X-\mu_0)/(S/\sqrt n)\sim t_{n-1}$，拒绝域为 $|T|>t_{n-1,1-\alpha/2}$；更多检验构造与最优性见[假设检验](hypothesis-testing.md)。

## 6. 贝叶斯视角：后验与可信区间

频率派把 $\theta$ 当作固定未知的常数，概率来自重复抽样；贝叶斯派把 $\theta$ 也当作随机变量，用先验分布编码观测前的信息，观测后用 Bayes 公式更新。两套概率语言必须分开使用：本节的 $1-\alpha$ 是后验概率，第 4 节的是覆盖概率。

!!! abstract "定义 6.1（先验、后验与可信区间）"
    设参数 $\theta$ 的先验密度为 $\pi(\theta)$，观测 $x$ 的似然为 $L(\theta\mid x)$。后验密度为

    $$\pi(\theta\mid x)=\frac{L(\theta\mid x)\pi(\theta)}{\int_\Theta L(\theta'\mid x)\pi(\theta')\,\mathrm d\theta'}.$$

    若对样本空间中的每个 $x$，后验与先验属于同一分布族，称该先验（族）为**共轭先验**（conjugate prior）。若集合 $C(x)$ 满足 $P(\theta\in C(x)\mid x)\ge1-\alpha$（概率按后验分布计算），称 $C(x)$ 为 $1-\alpha$ 的**贝叶斯可信区间**（credible interval）。定义不要求先验有客观频率解释，也不要求共轭先验存在。

!!! abstract "定理 6.1（平方损失下的后验均值）"
    对平方损失 $(\theta-a)^2$，设后验二阶矩有限，则使后验期望损失 $\mathbb E[(\theta-a)^2\mid x]$ 最小的 $a$ 为 $a^*=\mathbb E[\theta\mid x]$。

??? note "证明"
    **要证**：对任意 $a$，$\mathbb E[(\theta-a)^2\mid x]\ge\mathbb E[(\theta-a^*)^2\mid x]$，其中 $a^*=\mathbb E[\theta\mid x]$，且等号仅在 $a=a^*$ 时成立。

    **已知**：条件期望的线性性，$\mathbb E[\theta-a^*\mid x]=0$，$a$ 在给定 $x$ 后为常数。

    **第一步**（配方）：$\mathbb E[(\theta-a)^2\mid x]=\mathbb E[(\theta-a^*)^2\mid x]+2(a-a^*)\mathbb E[\theta-a^*\mid x]+(a-a^*)^2=\mathbb E[(\theta-a^*)^2\mid x]+(a-a^*)^2$。

    **第二步**（取最小）：右端第一项不含 $a$，第二项非负且仅在 $a=a^*$ 时为零。

    **结论**：$a^*=\mathbb E[\theta\mid x]$。$\square$

$\mathrm{Beta}(a,b)$ 先验配 $\mathrm{Bernoulli}(p)$ 似然时，观测 $n$ 次中 $k$ 次成功后后验为 $\mathrm{Beta}(a+k,b+n-k)$，后验均值 $\frac{a+k}{a+b+n}$ 是先验均值 $\frac{a}{a+b}$ 与样本均值 $k/n$ 的加权平均：数据越多，先验权重越小。可信区间的 $1-\alpha$ 是后验概率，置信区间的 $1-\alpha$ 是覆盖概率，数值可以接近但含义不同。样本量增大时的渐近近似与重抽样实现分别见[大样本理论](asymptotic-theory.md)与[蒙特卡罗方法与马尔可夫链采样](../../cs/ml/monte-carlo.md)；共轭族的更多计算与区间估计的系统理论见[区间估计](interval-estimation.md)。

## 例题

!!! example "例 2.1（指数分布参数的 MLE 与无偏修正）"
    设 $n=5$ 的样本来自 $\mathrm{Exp}(\lambda)$ 分布，观测得 $\sum_{i=1}^5x_i=10$。求 $\lambda$ 的 MLE 值；对一般 $n$，判断 $1/\bar X$ 是否无偏，并给出无偏修正。

??? note "解答"
    **MLE**：$\ell(\lambda)=n\log\lambda-\lambda\sum_ix_i$，令 $\partial_\lambda\ell(\lambda)=n/\lambda-\sum_ix_i=0$，得 $\hat\lambda=1/\bar x=n/\sum_ix_i$；代入观测得 $\hat\lambda=5/10=0.5$。

    **无偏性**：$\sum_iX_i\sim\mathrm{Gamma}(n,\lambda)$，由 Gamma 分布的期望公式得 $\mathbb E_\lambda[1/\sum_iX_i]=\lambda/(n-1)$（$n>1$），故 $\mathbb E_\lambda[1/\bar X]=n\lambda/(n-1)\ne\lambda$，$1/\bar X$ 有偏。乘 $(n-1)/n$ 后的 $\tilde\lambda=(n-1)/\sum_iX_i$ 满足 $\mathbb E_\lambda\tilde\lambda=\lambda$，为无偏修正；对应的观测值为 $\tilde\lambda=4/10=0.4$。$\square$

!!! example "例 4.1（正态均值的 95% 置信区间）"
    设 $n=25$ 的正态样本得 $\bar x=12.4$、$s=2.0$。求 $\mu$ 的 95% 置信区间（$t_{24,0.975}=2.064$），并与误用 $z_{0.975}=1.96$ 的结果比较。

??? note "解答"
    **枢轴量**：$\sigma$ 未知，取 $Q=(\bar X-\mu)/(S/\sqrt n)\sim t_{24}$，由定理 4.1 得区间 $\bar x\pm t_{24,0.975}s/\sqrt n=12.4\pm2.064\times2.0/5=12.4\pm0.8256$，即 $[11.57,13.23]$。

    **比较**：若误用 $z_{0.975}=1.96$，区间为 $12.4\pm0.784$，长度为 $1.568$，比 $t$ 区间的 $1.651$ 短约 $5.0\%$；小样本用正态分位数会低估不确定性。$\square$

## 习题

1. 设 $X_1,\dots,X_n$ 独立同分布服从 $U(0,\theta)$。求 $\theta$ 的矩估计与 MLE，比较两者的均方误差，并判断 MLE 是否无偏。
2. 抛硬币 100 次得 58 次正面，检验 $H_0:p=0.5$ 对 $H_1:p\ne0.5$（$\alpha=0.05$，$z_{0.975}=1.96$）。计算 $z$ 统计量与 $p$ 值并给出结论。
3. 设两个独立正态总体方差相等，$n_1=n_2=10$，$\bar x_1-\bar x_2=1.2$，合并样本标准差 $s_p=1.5$，检验 $H_0:\mu_1=\mu_2$ 对 $H_1:\mu_1\ne\mu_2$（$\alpha=0.05$，$t_{18,0.975}=2.101$）。

??? note "习题答案"
    **1.** 矩估计为 $2\bar X$；MLE 为 $\max_iX_i$（似然在 $\theta\ge\max_ix_i$ 时为 $\theta^{-n}$，在边界取最大）。$\operatorname{MSE}_\theta(\max_iX_i)=\frac{\theta^2}{(n+1)^2}+\frac{n\theta^2}{(n+1)^2(n+2)}=\frac{2\theta^2}{(n+1)(n+2)}$，而 $\operatorname{MSE}_\theta(2\bar X)=\frac{\theta^2}{3n}$；$n=1,2$ 时两者相等，$n\ge3$ 时 MLE 的 MSE 更小。MLE 有偏，乘 $(n+1)/n$ 后无偏。

    **2.** 在 $H_0$ 下 $\hat p=\bar X$ 的标准误为 $\sqrt{0.25/100}=0.05$，$z=(0.58-0.5)/0.05=1.6<1.96$，不拒绝 $H_0$；双侧 $p$ 值为 $2P(Z\ge1.6)\approx0.11>\alpha$，其中 $Z\sim\mathcal N(0,1)$。$p$ 值不是 $H_0$ 为真的概率。

    **3.** 合并检验的自由度为 $n_1+n_2-2=18$，故 $t=\frac{1.2}{1.5\sqrt{1/10+1/10}}=\frac{1.2}{1.5\sqrt{0.2}}\approx1.79<2.101$，不拒绝 $H_0$（双侧 $p\approx0.09$）。

## 相关页面

- 先修：[随机样本的性质](random-sample.md)：样本均值、样本方差与 $\chi^2$、$t$、$F$ 抽样分布。
- 后续：[大样本理论](asymptotic-theory.md)：三种收敛、delta 方法与极大似然估计的渐近正态性。
- 工具：[最小二乘问题](../numerical-linear-algebra/least-squares.md)：线性模型的正规方程与最小二乘解。
