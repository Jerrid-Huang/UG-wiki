# 大样本理论

$n$ 固定时，估计量的分布由总体的具体形状决定，几乎每个问题都得单独算；$n\to\infty$ 时大量细节被平均掉，只剩少数几个常数决定估计量的行为。这一页把「$n$ 大时会发生什么」写成可用的工具：三种收敛方式、大数律与中心极限定理、连续映射与 Slutsky 定理、delta 方法，最后落到极大似然估计的相合性、渐近正态性与渐近效率，以及 bootstrap 的相合性。

!!! tip "前置与后续"
    前置：样本、统计量与相合的定义见[随机样本的性质](random-sample.md)与[统计推断](statistical-inference.md)，Fisher 信息与 Cramér–Rao 下界见[点估计](estimation-mle.md)，区间估计见[区间估计](interval-estimation.md)。
    后续：似然方程的数值求解见[非线性方程求根](../numerical-analysis/nonlinear-equations.md)，用抽样代替解析近似见[蒙特卡罗方法与马尔可夫链采样](../../cs/ml/monte-carlo.md)。

## 1. 三种收敛方式

「$\hat\theta_n$ 很接近 $\theta$」在有限样本里只是一句概率陈述。$n$ 大时它有确定含义，但「确定」的程度分层次：依概率只要求偏离超过 $\varepsilon$ 的概率小，几乎必然要求每条样本路径最终都落进任意给定的邻域，依分布只关心分布函数的形状。

!!! abstract "定义 1.1（依概率收敛）"
    设 $\{X_n\}$ 与 $X$ 定义在同一概率空间上。若对每个 $\varepsilon>0$ 有
    
    $$\lim_{n\to\infty}P\big(|X_n-X|\ge\varepsilon\big)=0,$$
    
    则称 $X_n$ **依概率收敛**到 $X$，记 $X_n\xrightarrow{P}X$；等价地 $P(|X_n-X|<\varepsilon)\to1$。

!!! abstract "定义 1.2（几乎必然收敛）"
    若
    
    $$P\Big(\lim_{n\to\infty}X_n=X\Big)=1,$$
    
    则称 $X_n$ **几乎必然收敛**到 $X$，记 $X_n\xrightarrow{\text{a.s.}}X$。它等价于：对每个 $\varepsilon>0$，事件 $\{|X_n-X|\ge\varepsilon\}$ 只发生有限多次的概率为 $1$。

!!! abstract "定义 1.3（依分布收敛）"
    设 $F_n$、$F$ 分别是 $X_n$、$X$ 的分布函数。若在每个 $F$ 的连续点 $x$ 处 $\lim_nF_n(x)=F(x)$，则称 $X_n$ **依分布收敛**到 $X$，记 $X_n\xrightarrow{d}X$。它只涉及边缘分布，$X_n$ 与 $X$ 甚至不必定义在同一概率空间上。

三种收敛的严格程度递减，缺口在例 1.1 里看得很清楚：极限是随机的时候，依分布收敛完全不控制 $X_n$ 与 $X$ 之间的距离。另有一根更细的标尺：$r$ 阶平均收敛要求 $\mathbb{E}|X_n-X|^r\to0$，由 Chebyshev 不等式它蕴含依概率收敛，反之不然——差的正是一致可积性。

!!! abstract "定理 1.1（三种收敛的强弱）"
    (i) $X_n\xrightarrow{\text{a.s.}}X$ 蕴含 $X_n\xrightarrow{P}X$；(ii) $X_n\xrightarrow{P}X$ 蕴含 $X_n\xrightarrow{d}X$；(iii) 若 $c$ 为常数，则 $X_n\xrightarrow{d}c$ 当且仅当 $X_n\xrightarrow{P}c$。

??? note "证明"
    **要证**：(i) 与 (iii)，即几乎必然收敛强于依概率收敛，且极限为常数时依分布与依概率等价。
    
    **已知**：(1) 几乎必然收敛即 $P(\lim_nX_n=X)=1$；(2) 概率的上连续性：$A_n\downarrow A$ 且 $P(A_1)<\infty$ 时 $P(A_n)\toP(A)$；(3) $X_n\xrightarrow{d}c$ 指 $F_n(x)\to F(x)$ 在每个 $x\ne c$ 处成立，其中 $F$ 是退化于 $c$ 的分布函数。
    
    **第一步**（把偏离写成尾并）：固定 $\varepsilon>0$，令 $A_n=\bigcup_{k\ge n}\{|X_k-X|\ge\varepsilon\}$，则 $A_n\downarrow A=\bigcap_{n\ge1}A_n$。在 $\{X_n\to X\}$ 上，$|X_k-X|\ge\varepsilon$ 只对有限多个 $k$ 成立，故 $A\subset\{X_n\not\to X\}$、$P(A)=0$，由 (2) 得 $P(A_n)\to0$。又 $\{|X_n-X|\ge\varepsilon\}\subset A_n$，故它的概率也趋于 $0$，即 (i)。
    
    **第二步**（常数情形的两个方向）：先设 $X_n\xrightarrow{P}c$。若 $x>c$，取 $\varepsilon=x-c$，则 $F_n(x)\geP(|X_n-c|<\varepsilon)\to1$；若 $x<c$，由 $|X_n-c|<c-x$ 蕴含 $X_n>x$ 得 $F_n(x)\le1-P(|X_n-c|<c-x)\to0$。故 $F_n(x)\to F(x)$ 于一切 $x\ne c$，即 $X_n\xrightarrow{d}c$。反之若 $X_n\xrightarrow{d}c$，则 $c\pm\varepsilon$ 都是 $F$ 的连续点，由 (3)
    
    $$P(|X_n-c|\le\varepsilon)\ge F_n(c+\varepsilon)-F_n(c-\varepsilon)\to1-0=1,$$
    
    对每个 $\varepsilon>0$ 成立，即 $X_n\xrightarrow{P}c$。
    
    **结论**：(i)(iii) 成立；(ii) 把下面的子序列判据与 (i) 合用即得。$\square$

!!! abstract "定理 1.2（子序列判据）"
    $X_n\xrightarrow{P}X$ 当且仅当每个子序列 $\{X_{n_k}\}$ 都含有一个进一步子序列 $\{X_{n_{k_j}}\}$ 使 $X_{n_{k_j}}\xrightarrow{\text{a.s.}}X$。

这条判据把依概率收敛化归为几乎必然收敛，是下面证明连续映射定理与 Slutsky 定理的主要工具：先沿子序列取到几乎必然收敛，再把结论推回整个序列。

## 2. 大数律与中心极限定理

大数律说平均值的抖动被 $n$ 抹平，中心极限定理说把抖动放大 $\sqrt n$ 倍后形状固定为正态。前者给位置，后者给尺度，两者合起来是后面一切渐近结论的发动机。

!!! abstract "定理 2.1（弱大数律）"
    设 $X_1,X_2,\dots$ 独立同分布，$\mathbb{E}X_1=\mu$，$\operatorname{Var}X_1=\sigma^2<\infty$，则 $\bar X_n=\frac1n\sum_{i=1}^nX_i\xrightarrow{P}\mu$。

??? note "证明"
    **要证**：对每个 $\varepsilon>0$，$P(|\bar X_n-\mu|\ge\varepsilon)\to0$。
    
    **已知**：(1) $\mathbb{E}\bar X_n=\mu$；(2) 独立性给出 $\operatorname{Var}\bar X_n=\sigma^2/n$；(3) Chebyshev 不等式 $P(|Y-\mathbb{E}Y|\ge\varepsilon)\le\operatorname{Var}Y/\varepsilon^2$。
    
    **第一步**（Chebyshev 给上界）：对 $Y=\bar X_n$ 用 (3)，得
    
    $$P(|\bar X_n-\mu|\ge\varepsilon)\le\frac{\sigma^2}{n\varepsilon^2}.$$
    
    **第二步**（取极限）：固定 $\varepsilon>0$，右端只通过 $1/n$ 依赖 $n$，故趋于 $0$，且与 $\mu$、$\sigma^2$ 的具体取值无关。
    
    **结论**：$\bar X_n\xrightarrow{P}\mu$。$\square$

!!! abstract "定理 2.2（中心极限定理）"
    在定理 2.1 的条件与 $\sigma^2>0$ 下，
    
    $$\frac{\sqrt n(\bar X_n-\mu)}{\sigma}\xrightarrow{d}\mathcal N(0,1),\qquad\text{即}\qquadP\Big(\frac{\sqrt n(\bar X_n-\mu)}{\sigma}\le x\Big)\to\Phi(x)\ \text{对一切 }x.$$

定理 2.1 与定理 2.2 的差别只在尺度：前者说 $\bar X_n-\mu=o_P(1)$，后者把误差精确到 $O_P(n^{-1/2})$ 并给出极限形状。用特征函数证明 CLT 要走列维连续性定理，见[母函数、特征函数与极限定理](../probability/generating-functions.md)。

两条直接推论值得记住。其一，把定理 2.1 用在 $Y_i=X_i^j$ 上得 $m_j=\frac1n\sum_iX_i^j\xrightarrow{P}\mathbb{E}X_1^j$——[点估计](estimation-mle.md)的相合性不过是大数律的改写。其二，若四阶矩有限，Borel 强大数律给出更强的 $\bar X_n\to\mu$ 几乎必然，但它对渐近分布没有额外帮助。

## 3. 连续映射与 Slutsky

依分布收敛只说分布函数逐点逼近，一碰到变换就要问 $g(X_n)$ 的分布是否也逼近 $g(X)$ 的分布。连续映射定理回答这个问题；Slutsky 定理则允许把依概率收敛到常数的量当作常数直接代入。

!!! abstract "定理 3.1（连续映射）"
    设 $X_n\xrightarrow{d}X$，$g:\mathbb R\to\mathbb R$ 满足 $P(X\in C_g)=1$，其中 $C_g$ 是 $g$ 的连续点集，则 $g(X_n)\xrightarrow{d}g(X)$。把 $\xrightarrow{d}$ 换成 $\xrightarrow{P}$ 结论同样成立。

??? note "证明"
    **要证**：依概率收敛情形的连续映射，即 $X_n\xrightarrow{P}X$ 且 $P(X\in C_g)=1$ 时 $g(X_n)\xrightarrow{P}g(X)$。
    
    **已知**：(1) 定理 1.2 的子序列判据；(2) $g$ 在 $C_g$ 上连续；(3) $g$ 只可能在 $C_g$ 以外不连续，而那里 $X$ 不取值。
    
    **第一步**（沿子序列取几乎必然收敛）：任取子序列 $\{X_{n_k}\}$，由 (1) 存在进一步子序列使 $X_{n_{k_j}}\to X$ 几乎必然。
    
    **第二步**（连续性把几乎必然收敛传过去）：在这条子序列上 $X\in C_g$，而 $g$ 在 $C_g$ 上连续，故 $g(X_{n_{k_j}})\to g(X)$ 几乎必然。于是 $\{g(X_n)\}$ 的每个子序列都含有一个几乎必然收敛到 $g(X)$ 的进一步子序列。
    
    **结论**：再用一次 (1) 得 $g(X_n)\xrightarrow{P}g(X)$；依分布情形把同样的子序列论证与分布函数在连续点处的收敛配合即可。$\square$

!!! abstract "定理 3.2（Slutsky）"
    设 $X_n\xrightarrow{d}X$，$Y_n\xrightarrow{P}c$，$c$ 为常数，则 (i) $X_n+Y_n\xrightarrow{d}X+c$；(ii) $X_nY_n\xrightarrow{d}cX$；(iii) 当 $c\ne0$ 时 $X_n/Y_n\xrightarrow{d}X/c$。

??? note "证明"
    **要证**：(i)。
    
    **已知**：(1) 列维连续性定理：$Z_n\xrightarrow{d}Z$ 当且仅当特征函数满足 $\varphi_{Z_n}(t)\to\varphi_Z(t)$ 对每个 $t$；(2) 子序列判据；(3) 控制收敛定理，控制函数取常数 $2$。
    
    **第一步**（沿子序列把 $Y_n$ 变成常数）：任取子序列，由 (2) 抽出进一步子序列使 $Y_{n_j}\to c$ 几乎必然。此时 $|e^{itY_{n_j}}-e^{itc}|\le\min\{|t|\,|Y_{n_j}-c|,2\}\to0$ 几乎必然，由 (3) 得 $\mathbb{E}|e^{itY_{n_j}}-e^{itc}|\to0$。
    
    **第二步**（拆开特征函数）：因为 $|e^{itX_{n_j}}|=1$，
    
    $$\big|\varphi_{X_{n_j}+Y_{n_j}}(t)-\varphi_{X+c}(t)\big|\le\mathbb{E}\big|e^{itY_{n_j}}-e^{itc}\big|+\big|\varphi_{X_{n_j}}(t)-\varphi_X(t)\big|\to0.$$
    
    **第三步**（回到整个序列）：每个子序列都含有一个使特征函数收敛到 $\varphi_{X+c}(t)$ 的进一步子序列，故整个序列也收敛，由 (1) 得 (i)。
    
    **结论**：(ii)(iii) 只需把 $e^{itX_n}$ 换成有界连续函数，重复同一套子序列论证。$\square$

Slutsky 的意义是把「凡 $Y_n$ 出现的位置都可以换成 $c$」合法化，但极限必须是常数：若 $Y_n$ 依分布收敛到非常数，$X_n+Y_n$ 的极限就依赖两者的联合行为，结论不再成立。

## 4. delta 方法

有了 CLT 就有 $\sqrt n(\bar X_n-\mu)\xrightarrow{d}\mathcal N(0,\sigma^2)$，而实际要估的常是 $\mu$ 的函数 $g(\mu)$。delta 方法把「$T_n$ 的渐近分布」翻译成「$g(T_n)$ 的渐近分布」，做法是一次泰勒展开加一次 Slutsky。

!!! abstract "定理 4.1（一阶 delta 方法）"
    设 $\sqrt n(T_n-\theta)\xrightarrow{d}\mathcal N(0,\sigma^2)$，$g$ 在 $\theta$ 处可微且 $g'(\theta)\ne0$，则
    
    $$\sqrt n\big(g(T_n)-g(\theta)\big)\xrightarrow{d}\mathcal N\big(0,\sigma^2[g'(\theta)]^2\big).$$

??? note "推导"
    **要证**：$\sqrt n(g(T_n)-g(\theta))$ 依分布收敛到 $\mathcal N(0,\sigma^2[g'(\theta)]^2)$。
    
    **已知**：(1) $\sqrt n(T_n-\theta)=O_P(1)$；(2) $g$ 在 $\theta$ 处可微，即 $g(t)=g(\theta)+g'(\theta)(t-\theta)+o(|t-\theta|)$；(3) 定理 3.1（连续映射）与定理 3.2（Slutsky）。
    
    **第一步**（泰勒展开，误差是高阶小量）：记 $R_n=g(T_n)-g(\theta)-g'(\theta)(T_n-\theta)$，则 $R_n=o_P(|T_n-\theta|)$。于是
    
    $$\sqrt n\big(g(T_n)-g(\theta)\big)=g'(\theta)\sqrt n(T_n-\theta)+\sqrt nR_n,$$
    
    而 $\sqrt nR_n=\dfrac{R_n}{|T_n-\theta|}\cdot\big|\sqrt n(T_n-\theta)\big|$，第一个因子是 $o_P(1)$、第二个是 $O_P(1)$，乘积为 $o_P(1)$。
    
    **第二步**（Slutsky 收尾）：由 (3)，$g'(\theta)\sqrt n(T_n-\theta)\xrightarrow{d}\mathcal N(0,\sigma^2[g'(\theta)]^2)$，加上一个 $o_P(1)$ 不改变极限分布。
    
    **结论**：$\sqrt n(g(T_n)-g(\theta))\xrightarrow{d}\mathcal N(0,\sigma^2[g'(\theta)]^2)$。$\square$

!!! abstract "定理 4.2（二阶 delta 方法）"
    设 $\sqrt n(T_n-\theta)\xrightarrow{d}\mathcal N(0,\sigma^2)$，$g'(\theta)=0$，$g''$ 在 $\theta$ 处存在且连续，则
    
    $$n\big(g(T_n)-g(\theta)\big)\xrightarrow{d}\frac{\sigma^2g''(\theta)}{2}\chi_1^2.$$

此时一阶项消失，$\sqrt n(g(T_n)-g(\theta))\xrightarrow{P}0$，信息全在二阶项：$g(T_n)-g(\theta)=\frac12g''(\theta)(T_n-\theta)^2+o_P\big((T_n-\theta)^2\big)$，两边乘 $n$ 并把 $n(T_n-\theta)^2$ 写成 $[\sqrt n(T_n-\theta)]^2$，由连续映射定理它依分布收敛到 $\sigma^2\chi_1^2$。极限不再是正态，而是一个偏向一侧的卡方分布——这时用正态做区间会完全错位。

## 5. MLE 的相合性与渐近正态性

定理 2.2 只针对样本均值；MLE 是似然方程 $\ell'(\hat\theta_n)=0$ 的解，不是平均，却可以看成「得分的零点」，同样的机器仍能开动：相合性来自大数律，渐近正态来自 CLT 加一次泰勒展开。先把正则条件固定下来。

- (R1) 支撑 $\{x:f(x\mid\theta)>0\}$ 与 $\theta$ 无关，且参数可识别：$\theta\ne\theta'$ 时 $f(\cdot\mid\theta)\ne f(\cdot\mid\theta')$ 于一个正测集上。
- (R2) $f(x\mid\theta)$ 关于 $\theta$ 二阶连续可微，且前两阶导数可在积分号下与期望交换。
- (R3) $0<I(\theta)=\mathbb{E}_\theta\big[(\partial_\theta\log f(X\mid\theta))^2\big]<\infty$，且 $I(\theta)$ 关于 $\theta$ 连续。

!!! abstract "定理 5.1（MLE 的相合性）"
    在 (R1)–(R3) 下，$\hat\theta_n\xrightarrow{P}\theta$。

??? note "证明"
    **要证**：对每个 $\varepsilon>0$，$P(|\hat\theta_n-\theta|\ge\varepsilon)\to0$。
    
    **已知**：(1) 由 (R2)，$M(\theta')=\mathbb{E}_\theta[\log f(X\mid\theta')]$ 存在且连续；(2) Jensen 不等式给出 $M(\theta')-M(\theta)=\mathbb{E}_\theta\log\frac{f(X\mid\theta')}{f(X\mid\theta)}\le\log\mathbb{E}_\theta\frac{f(X\mid\theta')}{f(X\mid\theta)}=0$，等号仅当 $f(\cdot\mid\theta')=f(\cdot\mid\theta)$ 几乎处处，由 (R1) 的识别性这只在 $\theta'=\theta$ 时发生；(3) 大数律：对每个固定 $\theta'$，$\frac1n\ell(\theta')\xrightarrow{P}M(\theta')$。
    
    **第一步**（坏区域上似然一致地低）：由 (1)(2)，$M$ 在 $\theta$ 处有唯一严格最大值，故对给定的 $\varepsilon>0$，在去掉 $\theta$ 的 $\varepsilon$ 邻域后（参数空间无界时先作截断）存在 $\delta>0$ 使该区域上 $\sup M(\theta')\le M(\theta)-\delta$；再由 (R2) 的连续性把逐点收敛升级为一致收敛，$\frac1n\ell(\theta')$ 在该区域上一致地不超过 $M(\theta)-\delta/2$。
    
    **第二步**（MLE 只能待在好区域）：$\hat\theta_n$ 使 $\ell(\hat\theta_n)\ge\ell(\theta)$。若 $|\hat\theta_n-\theta|\ge\varepsilon$，则 $\frac1n\ell(\hat\theta_n)\le M(\theta)-\delta/2$，于是
    
    $$P\big(|\hat\theta_n-\theta|\ge\varepsilon\big)\leP\Big(\tfrac1n\ell(\theta)\le M(\theta)-\tfrac{\delta}{2}\Big)\to0,$$
    
    最后一步由 (3) 与 $M(\theta)=\mathbb{E}_\theta\log f(X\mid\theta)$ 得到。
    
    **结论**：$\hat\theta_n\xrightarrow{P}\theta$。$\square$

!!! abstract "定理 5.2（MLE 的渐近正态性）"
    在 (R1)–(R3) 下，
    
    $$\sqrt n\big(\hat\theta_n-\theta\big)\xrightarrow{d}\mathcal N\Big(0,\frac{1}{I(\theta)}\Big),$$
    
    其中 $I(\theta)$ 是单观测的 Fisher 信息。

??? note "推导"
    **要证**：$\sqrt n(\hat\theta_n-\theta)\xrightarrow{d}\mathcal N(0,1/I(\theta))$。
    
    **已知**：(1) 定理 5.1 给出 $\hat\theta_n\xrightarrow{P}\theta$；(2) $\mathbb{E}_\theta[\partial_\theta\log f(X\mid\theta)]=0$ 且 $\operatorname{Var}_\theta[\partial_\theta\log f(X\mid\theta)]=I(\theta)$；(3) 定理 2.2（CLT）与定理 3.2（Slutsky）。
    
    **第一步**（得分是零均值的独立和）：记 $S_n(\theta)=\ell'(\theta)=\sum_{i=1}^n\partial_\theta\log f(X_i\mid\theta)$，由 (2)(3)
    
    $$\frac{1}{\sqrt n}S_n(\theta)=\sqrt n\cdot\frac1n\sum_{i=1}^n\partial_\theta\log f(X_i\mid\theta)\xrightarrow{d}\mathcal N\big(0,I(\theta)\big).$$
    
    **第二步**（观测信息收敛到 Fisher 信息）：记 $J_n(\theta)=-\ell''(\theta)$，由大数律
    
    $$\frac{J_n(\theta)}{n}=-\frac1n\sum_{i=1}^n\partial_\theta^2\log f(X_i\mid\theta)\xrightarrow{P}I(\theta).$$
    
    **第三步**（泰勒展开后解出来）：存在 $\tilde\theta_n$ 介于 $\hat\theta_n$ 与 $\theta$ 之间使 $0=S_n(\theta)+S_n'(\tilde\theta_n)(\hat\theta_n-\theta)$，即 $\hat\theta_n-\theta=S_n(\theta)/J_n(\tilde\theta_n)$。由相合性与 $I$ 的连续性，$\frac1nJ_n(\tilde\theta_n)\xrightarrow{P}I(\theta)$，故
    
    $$\sqrt n(\hat\theta_n-\theta)=\frac{S_n(\theta)/\sqrt n}{J_n(\tilde\theta_n)/n}\xrightarrow{d}\frac{\mathcal N(0,I(\theta))}{I(\theta)}=\mathcal N\Big(0,\frac{1}{I(\theta)}\Big).$$
    
    **结论**：渐近方差恰是 Cramér–Rao 下界 $1/(nI(\theta))$ 的倒数形式，MLE 渐近有效。$\square$

实践中 $I(\theta)$ 未知，用 $I(\hat\theta_n)$ 或观测信息 $J_n(\hat\theta_n)/n$ 代入仍然相合，于是 $\hat\theta_n\pm z_{1-\alpha/2}\big/\sqrt{nI(\hat\theta_n)}$ 给出 Wald 型区间。

## 6. 渐近效率与 bootstrap

两个估计量都相合、都渐近正态时，比较退化为比较渐近方差。渐近效率把这个比较标准化到 Cramér–Rao 下界；当解析方差算不出来时，bootstrap 用重抽样直接模拟抽样分布——前提是这个分布能被相合地估计。

!!! abstract "定义 6.1（渐近方差与渐近效率）"
    若 $\sqrt n(T_n-\theta)\xrightarrow{d}\mathcal N(0,\sigma_T^2(\theta))$，称 $\sigma_T^2(\theta)$ 为 $T_n$ 的**渐近方差**，
    
    $$e(T_n)=\frac{1/(nI(\theta))}{\sigma_T^2(\theta)/n}=\frac{1}{I(\theta)\sigma_T^2(\theta)}$$
    
    称为 $T_n$ 的**渐近效率**（asymptotic efficiency），$e=1$ 时称 $T_n$ **渐近有效**；两个估计量的渐近方差之比 $\sigma_{T_1}^2/\sigma_{T_2}^2$ 称为**渐近相对效率**。

$e\le1$ 对每个固定 $\theta$ 并不自动成立：Hodges 的估计量在 $|\bar X_n|\ge n^{-1/4}$ 时取 $\bar X_n$、否则取 $0$，它在 $\theta=0$ 处的渐近方差为 $0$，效率无穷大。Bahadur 定理说明这类超效率只能发生在一个 Lebesgue 零测集上；而 Hodges 估计量在 $\theta_n=c/\sqrt n$ 这样的局部参数上表现极差，可见点态渐近正态是很弱的描述。MLE 没有这个毛病：定理 5.2 直接给出 $e(\hat\theta_n)=1$。

!!! abstract "定义 6.2（bootstrap 分布）"
    设观测为 $x_1,\dots,x_n$，$\hat F_n$ 是每个点放质量 $1/n$ 的经验分布。从 $\hat F_n$ 独立同分布抽取 $X_1^*,\dots,X_n^*$（即有放回重抽 $n$ 次），记 $T_n^*=T(X_1^*,\dots,X_n^*)$。给定数据后 $T_n^*$ 的条件分布称为 $T_n$ 的 **bootstrap 分布**，用它近似 $T_n$ 的无条件分布。

!!! abstract "定理 6.1（均值的 bootstrap 相合性）"
    设 $\mathbb{E}X_1^2<\infty$、$\sigma^2>0$，$\hat\sigma_n^2=\frac1n\sum_{i=1}^n(X_i-\bar X_n)^2$，$P^*$ 表示给定数据后的条件概率，则
    
    $$\sup_{t\in\mathbb R}\Big|P^*\big(\sqrt n(\bar X_n^*-\bar X_n)\le t\big)-\Phi\big(t/\hat\sigma_n\big)\Big|\xrightarrow{P}0.$$

??? note "证明"
    **要证**：bootstrap 分布与 $\mathcal N(0,\hat\sigma_n^2)$ 的 Kolmogorov 距离依概率趋于 $0$，且 $\hat\sigma_n^2\xrightarrow{P}\sigma^2$。
    
    **已知**：(1) 给定数据后 $X_1^*,\dots,X_n^*$ 条件独立同分布，条件均值 $\bar X_n$、条件方差 $\hat\sigma_n^2$；(2) 定理 2.2 对任意二阶矩有限的分布成立；(3) 大数律给出 $\hat\sigma_n^2\xrightarrow{P}\sigma^2$；(4) 定理 3.1（连续映射）。
    
    **第一步**（对 bootstrap 样本用 CLT）：对几乎每个固定数据序列，$X_i^*$ 是来自 $\hat F_n$ 的独立同分布样本且二阶矩有限，故
    
    $$\sup_t\Big|P^*\Big(\frac{\sqrt n(\bar X_n^*-\bar X_n)}{\hat\sigma_n}\le t\Big)-\Phi(t)\Big|\to0.$$
    
    **第二步**（换回原尺度并对 $\hat\sigma_n$ 取极限）：把 $\hat\sigma_n$ 从分母移到右边，第一步说的正是 bootstrap 分布与 $\mathcal N(0,\hat\sigma_n^2)$ 一致地接近；再由 (3)(4)，$\hat\sigma_n\xrightarrow{P}\sigma$，而 $\mathcal N(0,\hat\sigma_n^2)$ 依概率逼近 $\mathcal N(0,\sigma^2)$。
    
    **结论**：bootstrap 分布依概率逼近 $\sqrt n(\bar X_n-\mu)$ 的极限分布 $\mathcal N(0,\sigma^2)$，故 bootstrap 相合。$\square$

相合性依赖「统计量对数据足够光滑」。对 $U(0,\theta)$ 的 MLE $\hat\theta_n=X_{(n)}$，重抽样得到的最大值不超过 $\hat\theta_n$ 恒成立，且 $P^*(\hat\theta_n^*=\hat\theta_n)=1-(1-1/n)^n\to1-e^{-1}\approx0.632$：bootstrap 分布带一个质量点，而真实的极限分布（$n(\theta-\hat\theta_n)/\theta$ 收敛到的 $\mathrm{Exp}(1)$）连续且无界，两者不会靠近。柯西分布的样本均值同理失效。

## 例题

!!! example "例 1.1（依分布不蕴含依概率）"
    $X_1,X_2,\dots$ 独立同分布 $\mathcal N(0,1)$，$X\sim\mathcal N(0,1)$ 且与它们独立。判断 $X_n$ 是否依分布、依概率收敛到 $X$。

??? note "解答"
    **依分布**：三个分布函数都是 $\Phi$，故 $F_n(x)=\Phi(x)=F(x)$ 对一切 $x$ 成立，$X_n\xrightarrow{d}X$。
    
    **依概率**：$X_n-X\sim\mathcal N(0,2)$ 与 $n$ 无关，故 $P(|X_n-X|\ge1)=2\big(1-\Phi(1/\sqrt2)\big)\approx0.479$ 不趋于零，$X_n\not\xrightarrow{P}X$。
    
    这正说明定理 1.1(iii) 中「极限为常数」不可省：极限随机时，依分布收敛完全不控制 $X_n$ 与 $X$ 的联合行为。它也解释了 delta 方法为什么要用 Slutsky 把随机分母换成常数——分母随机，极限就不存在。

!!! example "例 2.1（delta 方法：指数分布的变换）"
    $X_1,\dots,X_n$ 独立同分布 $\mathrm{Exp}(\lambda)$，$\hat\lambda=1/\bar X$。求 $\hat\lambda$ 与 $e^{-\hat\lambda}$（即 $P(X>1)$ 的 MLE）的渐近分布，并给出 $n=100$、$\lambda=0.5$ 时的近似标准误。

??? note "解答"
    指数分布的 $\mathbb{E}X_1=1/\lambda$、$\operatorname{Var}X_1=1/\lambda^2$，故 $\sqrt n(\bar X-1/\lambda)\xrightarrow{d}\mathcal N(0,1/\lambda^2)$。
    
    **$\hat\lambda$**：取 $g(\mu)=1/\mu$，则 $g'(1/\lambda)=-\lambda^2$，由定理 4.1 得 $\sqrt n(\hat\lambda-\lambda)\xrightarrow{d}\mathcal N(0,\lambda^2)$，与 $1/I(\lambda)=\lambda^2$ 一致（$I(\lambda)=1/\lambda^2$）。
    
    **$e^{-\hat\lambda}$**：取 $h(\lambda)=e^{-\lambda}$，则 $h'(\lambda)=-e^{-\lambda}$，渐近方差为 $\lambda^2e^{-2\lambda}$，即 $\sqrt n(e^{-\hat\lambda}-e^{-\lambda})\xrightarrow{d}\mathcal N(0,\lambda^2e^{-2\lambda})$。两个变换可以一次做完：复合函数的导数就是 $h'(\lambda)\,g'(1/\lambda)$。
    
    **数值**：$\lambda=0.5$、$n=100$ 时 $\hat\lambda$ 的标准误约 $\lambda/\sqrt n=0.05$；$e^{-\hat\lambda}$ 的约 $0.5\times0.6065/10\approx0.030$。

!!! example "例 3.1（渐近标准误在小样本里偏低）"
    $n=8$ 的指数样本给出 $\bar x=1.5$。用渐近结果给出 $\hat\lambda$ 的标准误，并与精确值比较。

??? note "解答"
    **渐近**：$\hat\lambda=1/1.5\approx0.667$，标准误约 $\hat\lambda/\sqrt n=0.667/2.828\approx0.236$。
    
    **精确**：$\bar X\sim\Gamma(n,n\lambda)$，由 $\mathbb{E}(1/\bar X)=\frac{n}{n-1}\lambda$ 与 $\operatorname{Var}(1/\bar X)=\frac{n^2}{(n-1)^2(n-2)}\lambda^2$，代入 $n=8$ 得标准误 $\sqrt{64/(49\times6)}\times0.667\approx0.311$。
    
    渐近值比精确值低约 $24\%$。$1/\bar X$ 是凸函数，Jensen 不等式保证它系统性地高估 $\lambda$（偏差 $\lambda/(n-1)\approx0.095$），而渐近正态把这点偏差完全忽略了；两者的差距是 $O(1/n)$ 量级，$n$ 越大越接近。这正是 bootstrap 在小样本里更可取的原因。

## 习题

1. 设 $X_n\xrightarrow{d}\mathcal N(0,1)$。用连续映射定理求 $X_n^2$ 的极限分布，并举例说明不能由此推出 $\mathbb{E}X_n^2\to1$。
2. 设 $\hat p$ 是 $n$ 次伯努利试验的成功频率。求 $\hat p(1-\hat p)$ 在 $p\ne1/2$ 与 $p=1/2$ 两种情形下的渐近分布。
3. 说明 bootstrap 对 $U(0,\theta)$ 的 MLE 为何不相合。

??? note "习题答案"
    **1.** 取 $g(x)=x^2$，它在 $\mathbb R$ 上连续，故 $X_n^2\xrightarrow{d}Z^2$，其中 $Z\sim\mathcal N(0,1)$，而 $Z^2\sim\chi_1^2$。依分布收敛不蕴含矩收敛：令 $X_n=Z$ 以概率 $1-1/n$、$X_n=n$ 以概率 $1/n$，则 $X_n\xrightarrow{d}\mathcal N(0,1)$，但 $\mathbb{E}X_n^2=(1-1/n)+n\to\infty$——缺的是一致可积性。
    
    **2.** 由 CLT，$\sqrt n(\hat p-p)\xrightarrow{d}\mathcal N(0,p(1-p))$。取 $g(p)=p(1-p)$，则 $g'(p)=1-2p$。当 $p\ne1/2$ 时由定理 4.1，
    
    $$\sqrt n\big(\hat p(1-\hat p)-p(1-p)\big)\xrightarrow{d}\mathcal N\big(0,p(1-p)(1-2p)^2\big).$$
    
    当 $p=1/2$ 时 $g'=0$，改用定理 4.2：$g''(p)=-2$，故 $n\big(\hat p(1-\hat p)-\frac14\big)\xrightarrow{d}-\frac14\chi_1^2$，估计量从下方逼近 $\frac14$，与 $\hat p(1-\hat p)\le\frac14$ 恒成立相符。
    
    **3.** 给定数据后 $\hat\theta_n^*=\max_iX_i^*$ 只取原始观测中的值，故 $\hat\theta_n^*\le\hat\theta_n$ 恒成立，且 $P^*(\hat\theta_n^*=\hat\theta_n)=1-(1-1/n)^n\to1-e^{-1}$。bootstrap 分布把 $0.632$ 的质量压在右端点，而真实的极限分布 $\mathrm{Exp}(1)$ 连续且无界；质量点与连续分布的距离不趋于零，故不相合。根源是极大值不是数据的光滑泛函。

## 相关页面

- 先修：[统计推断](statistical-inference.md)（统计量、无偏与相合）、[点估计](estimation-mle.md)（Fisher 信息与 Cramér–Rao 下界）、[概率论基础](../probability/foundations.md)（分布、期望与方差）。
- 同组：[数据简化原理（充分性、极小充分、辅助统计量、完备性与指数族）](sufficiency-crlb.md)（充分统计量与完备性）、[区间估计](interval-estimation.md)（渐近区间）。
- 工具：[母函数、特征函数与极限定理](../probability/generating-functions.md)（CLT 与列维连续性定理）、[矩、大数律与中心极限定理](../probability/foundations-moments-limits.md)。
- 延伸：[蒙特卡罗方法与马尔可夫链采样](../../cs/ml/monte-carlo.md)（用抽样代替解析近似）、[非线性方程求根](../numerical-analysis/nonlinear-equations.md)（似然方程的数值解）。
