# 大样本理论

$n$ 固定时，估计量的分布由总体的具体形状决定，几乎每个问题都要单独计算；$n\to\infty$ 时大量细节被平均掉，只剩少数常数决定估计量的行为。这一页把「$n$ 大时会发生什么」写成可用的工具：三种收敛方式、大数律与中心极限定理、连续映射与 Slutsky 定理、delta 方法，最后落到极大似然估计（MLE）的相合性、渐近正态性与渐近效率，以及 bootstrap（自助法）的相合性。

!!! tip "前置与后续"
    前置：[随机样本的性质](random-sample.md)（随机样本、统计量与抽样分布）、[点估计](estimation-mle.md)（Fisher 信息与 Cramér–Rao 下界）。
    后续：[统计推断](statistical-inference.md)（点估计、区间估计与假设检验的速览）。

## 1. 三种收敛方式

「$\hat\theta_n$ 很接近 $\theta$」在有限样本里只是一句概率陈述。$n$ 大时它分成强度不同的精确含义：依概率只控制偏离超过 $\varepsilon$ 的概率，几乎必然要求每条样本路径最终落入任意给定的邻域，依分布只关心分布函数的形状。

!!! abstract "定义 1.1（三种收敛）"
    设 $\{X_n\}$ 与 $X$ 定义在同一概率空间上，分布函数为 $F_n,F$。(i) 若对每个 $\varepsilon>0$ 有 $\lim_{n\to\infty}P(|X_n-X|\ge\varepsilon)=0$，称 $X_n$ **依概率收敛**到 $X$，记 $X_n\xrightarrow{P}X$；(ii) 若 $P(\lim_{n\to\infty}X_n=X)=1$，称 $X_n$ **几乎必然收敛**到 $X$，记 $X_n\xrightarrow{\text{a.s.}}X$；(iii) 若在每个 $F$ 的连续点 $x$ 处 $\lim_nF_n(x)=F(x)$，称 $X_n$ **依分布收敛**到 $X$，记 $X_n\xrightarrow{d}X$。依分布收敛只涉及边缘分布，$X_n$ 与 $X$ 不必定义在同一概率空间上。

!!! abstract "定理 1.1（三种收敛的强弱）"
    (i) $X_n\xrightarrow{\text{a.s.}}X$ 蕴含 $X_n\xrightarrow{P}X$；(ii) $X_n\xrightarrow{P}X$ 蕴含 $X_n\xrightarrow{d}X$；(iii) 若 $c$ 为常数，则 $X_n\xrightarrow{d}c$ 当且仅当 $X_n\xrightarrow{P}c$。

??? note "证明"
    **要证**：(i)(ii)(iii) 均成立。

    **已知**：(1) 定义 1.1；(2) 概率的上连续性：$A_n\downarrow A$ 且 $P(A_1)<\infty$ 时 $P(A_n)\to P(A)$。

    **第一步**（几乎必然推出依概率）：令 $A_n=\bigcup_{k\ge n}\{|X_k-X|\ge\varepsilon\}$，则 $A_n\downarrow A=\bigcap_nA_n$。在 $\{X_n\to X\}$ 上 $|X_k-X|\ge\varepsilon$ 只对有限多个 $k$ 成立，故 $P(A)=0$；由 (2) 得 $P(A_n)\to0$，而 $\{|X_n-X|\ge\varepsilon\}\subset A_n$，即 (i)。

    **第二步**（依概率推出依分布）：对 $F$ 的连续点 $x$ 与 $\varepsilon>0$，
    $$F_n(x)\le P(X\le x+\varepsilon)+P(|X_n-X|>\varepsilon),\qquad F_n(x)\ge P(X\le x-\varepsilon)-P(|X_n-X|>\varepsilon).$$
    令 $n\to\infty$ 得 $\limsup_nF_n(x)\le F(x+\varepsilon)$、$\liminf_nF_n(x)\ge F(x-\varepsilon)$；再令 $\varepsilon\downarrow0$，由 $F$ 在 $x$ 处连续得 $F_n(x)\to F(x)$，即 (ii)。

    **第三步**（常极限）：$X_n\xrightarrow{P}c$ 推 $X_n\xrightarrow{d}c$ 由已证的 (ii) 得到；反之若 $X_n\xrightarrow{d}c$，则
    $$P(|X_n-c|>\varepsilon)\le 1-F_n(c+\varepsilon)+F_n(c-\varepsilon)\to 1-F(c+\varepsilon)+F(c-\varepsilon)=0,$$
    其中 $c\pm\varepsilon$ 是退化分布的连续点，故 (iii)。

    **结论**：(i)(ii)(iii) 全部成立。$\square$

当极限是随机变量时，依分布收敛不控制 $X_n$ 与 $X$ 的距离；$r$ 阶平均收敛 $X_n\xrightarrow{L^r}X$（即 $\mathbb E|X_n-X|^r\to0$）由 Chebyshev 不等式蕴含依概率收敛，反之不成立，缺的是一致可积性。

## 2. 大数律与中心极限定理

大数律说平均值的抖动被 $n$ 抹平，中心极限定理说把抖动放大 $\sqrt n$ 倍后形状固定为正态。前者给位置，后者给尺度，两者合起来是后面一切渐近结论的发动机。

!!! abstract "定义 2.1（依概率有界与 $o_P$）"
    设 $\{T_n\}$ 为随机变量序列，$\{a_n\}$ 为正数列。若对每个 $\varepsilon>0$ 存在 $M>0$ 使 $\sup_nP(|T_n|/a_n\ge M)<\varepsilon$，则称 $T_n=O_P(a_n)$；若 $T_n/a_n\xrightarrow{P}0$，则称 $T_n=o_P(a_n)$。特别地，$T_n=O_P(1)$ 称依概率有界，$T_n=o_P(1)$ 即 $T_n\xrightarrow{P}0$。

!!! abstract "定理 2.1（弱大数律）"
    设 $X_1,X_2,\dots$ 独立同分布，$\mathbb E_\theta X_1=\mu$、$\operatorname{Var}_\theta X_1=\sigma^2<\infty$，则 $\bar X_n=\frac1n\sum_{i=1}^nX_i\xrightarrow{P}\mu$。

??? note "证明"
    **要证**：对每个 $\varepsilon>0$，$P(|\bar X_n-\mu|\ge\varepsilon)\to0$。

    **已知**：(1) $\mathbb E_\theta\bar X_n=\mu$；(2) 独立性给出 $\operatorname{Var}_\theta\bar X_n=\sigma^2/n$；(3) Chebyshev 不等式 $P(|Y-\mathbb E_\theta Y|\ge\varepsilon)\le\operatorname{Var}_\theta Y/\varepsilon^2$。

    **第一步**（Chebyshev 给上界）：对 $Y=\bar X_n$ 用 (3)，得
    $$P(|\bar X_n-\mu|\ge\varepsilon)\le\frac{\sigma^2}{n\varepsilon^2}.$$

    **第二步**（取极限）：固定 $\varepsilon>0$，右端只通过 $1/n$ 依赖 $n$，故趋于 $0$。

    **结论**：$\bar X_n\xrightarrow{P}\mu$。$\square$

$\sigma^2<\infty$ 不能省：若 $X_i$ 来自标准柯西分布，则 $\bar X_n$ 仍服从标准柯西分布，不依概率收敛到任何常数。

!!! abstract "定理 2.2（中心极限定理）"
    在定理 2.1 的条件与 $\sigma^2>0$ 下，
    $$\frac{\sqrt n(\bar X_n-\mu)}{\sigma}\xrightarrow{d}\mathcal N(0,1).$$

??? note "证明"
    **要证**：上式的依分布收敛。

    **已知**：(1) $Y_i=(X_i-\mu)/\sigma$ 独立同分布，$\mathbb E_\theta Y_i=0$、$\operatorname{Var}_\theta Y_i=1$，其特征函数满足 $\varphi_Y(t)=\mathbb E_\theta[\mathrm e^{itY}]=1-\frac{t^2}{2}+o(t^2)$（$t\to0$）；(2) 独立和的特征函数为 $\varphi_Y^n$；(3) 列维连续性定理：特征函数逐点收敛到 $\mathrm e^{-t^2/2}$ 即推出依分布收敛到 $\mathcal N(0,1)$。

    **第一步**（写出特征函数）：记 $Z_n=\sqrt n(\bar X_n-\mu)/\sigma$，则
    $$\varphi_{Z_n}(t)=\Big[\varphi_Y\big(t/\sqrt n\big)\Big]^n=\Big(1-\frac{t^2}{2n}+o\Big(\frac1n\Big)\Big)^n.$$

    **第二步**（取极限）：对固定 $t$，$\log\varphi_{Z_n}(t)=n\log\big(1-\frac{t^2}{2n}+o(1/n)\big)\to-\frac{t^2}{2}$，故 $\varphi_{Z_n}(t)\to\mathrm e^{-t^2/2}=\varphi_{\mathcal N(0,1)}(t)$。

    **结论**：由 (3)，$Z_n\xrightarrow{d}\mathcal N(0,1)$。$\square$

定理 2.1 与定理 2.2 的差别只在尺度：前者说 $\bar X_n-\mu=o_P(1)$，后者把误差精确到 $O_P(n^{-1/2})$ 并给出极限形状；证明 CLT 的特征函数工具见[母函数、特征函数与极限定理](../probability/generating-functions.md)，在相应矩存在时把定理 2.1 用在 $Y_i=X_i^j$ 上得样本矩相合；概率论中的另一证明见[矩、大数律与中心极限定理](../probability/foundations-moments-limits.md)。

## 3. 连续映射与 Slutsky

依分布收敛只说分布函数逐点逼近，一碰到变换就要问 $g(X_n)$ 的分布是否也逼近 $g(X)$ 的分布。连续映射定理回答这个问题；Slutsky 定理则允许把依概率收敛到常数的量当作常数直接代入。

!!! abstract "定义 3.1（连续点集）"
    设 $g:\mathbb R\to\mathbb R$，称
    $$C_g=\{x\in\mathbb R:g\text{ 在 }x\text{ 处连续}\}$$
    为 $g$ 的**连续点集**；若 $P(X\in C_g)=1$，则称 $g$ 在 $X$ 处几乎必然连续。

!!! abstract "定理 3.1（连续映射）"
    设 $X_n\xrightarrow{P}X$，$P(X\in C_g)=1$，则 $g(X_n)\xrightarrow{P}g(X)$。

??? note "证明"
    **要证**：$g(X_n)\xrightarrow{P}g(X)$。

    **已知**：(1) 对每个 $\varepsilon>0$，$P(|X_n-X|\ge\varepsilon)\to0$；(2) $g$ 在 $C_g$ 上连续，且 $P(X\in C_g)=1$。

    **第一步**（把不连续性隔离）：固定 $\varepsilon>0$，令 $B_k=\{x:\text{存在 }y,\ |y-x|<1/k,\ |g(y)-g(x)|\ge\varepsilon\}$。若 $X\notin B_k$ 且 $|X_n-X|<1/k$，则 $|g(X_n)-g(X)|<\varepsilon$，故
    $$P(|g(X_n)-g(X)|\ge\varepsilon)\le P(|X_n-X|\ge1/k)+P(X\in B_k).$$

    **第二步**（先让 $n\to\infty$，再让 $k\to\infty$）：固定 $k$，由 (1) 第一项趋于 $0$；又 $B_k\downarrow B\subset C_g^c$，由 $P(X\in C_g)=1$ 与概率的连续性得 $P(X\in B_k)\to0$。

    **结论**：$g(X_n)\xrightarrow{P}g(X)$。$\square$

这里 $P(X\in C_g)=1$ 不能省：取 $X_n=1/n$、$X=0$，令 $g(x)=1$（$x>0$）、$g(x)=0$（$x\le0$），则 $X_n\xrightarrow{P}X$ 但 $g(X_n)=1\not\to0=g(X)$；失效正因为 $X=0$ 是 $g$ 的不连续点。把 $\xrightarrow{P}$ 换成 $\xrightarrow{d}$ 且 $P(X\in C_g)=1$ 时结论同样成立。

!!! abstract "定理 3.2（Slutsky）"
    设 $X_n\xrightarrow{d}X$，$Y_n\xrightarrow{P}c$，$c$ 为常数，则 (i) $X_n+Y_n\xrightarrow{d}X+c$；(ii) $X_nY_n\xrightarrow{d}cX$；(iii) 当 $c\ne0$ 时 $X_n/Y_n\xrightarrow{d}X/c$。

??? note "证明"
    **要证**：(i) $X_n+Y_n\xrightarrow{d}X+c$；(ii)(iii) 由 (i) 与依概率有界的性质推出。

    **已知**：(1) $X_n\xrightarrow{d}X$、$Y_n\xrightarrow{P}c$；(2) 依分布收敛蕴含特征函数逐点收敛，列维连续性定理给出逆命题；(3) 定理 3.1；(4) 由 $X_n\xrightarrow{d}X$ 得 $X_n=O_P(1)$，且 $Y_n-c=o_P(1)$，$O_P(1)\cdot o_P(1)=o_P(1)$。

    **第一步**（拆开特征函数）：记 $\varphi_T(t)=\mathbb E[\mathrm e^{itT}]$，则
    $$\big|\varphi_{X_n+Y_n}(t)-\varphi_{X+c}(t)\big|\le\mathbb E\big|\mathrm e^{itY_n}-\mathrm e^{itc}\big|+\big|\varphi_{X_n}(t)-\varphi_X(t)\big|.$$
    第二项趋于 $0$。给定 $\delta>0$，在 $\{|Y_n-c|\le\delta\}$ 上第一项的被积函数不超过 $|t|\delta$，在补集上不超过 $2$，故第一项不超过 $|t|\delta+2P(|Y_n-c|>\delta)\to0$。

    **第二步**（得到 (i)）：于是 $\varphi_{X_n+Y_n}(t)\to\varphi_X(t)\mathrm e^{itc}=\varphi_{X+c}(t)$，由 (2) 得 (i)。

    **第三步**（(ii)(iii)）：由 $X_n(Y_n-c)=o_P(1)$ 及 $cX_n\xrightarrow{d}cX$，在 (i) 中取 $X_n'=cX_n$、$Y_n'=X_n(Y_n-c)$ 得 (ii)。由定理 3.1，$Y_n^{-1}\xrightarrow{P}c^{-1}$（$c\ne0$），再用 (ii) 得 (iii)。

    **结论**：(i)(ii)(iii) 全部成立。$\square$

Slutsky 的意义是把「凡 $Y_n$ 出现的位置都可以换成 $c$」合法化，但极限必须是常数：若 $Y_n$ 依分布收敛到非常数 $Y$，$X_n+Y_n$ 的极限依赖两者的联合行为，结论不再成立。

## 4. delta 方法

有了 CLT 就有 $\sqrt n(\bar X_n-\mu)\xrightarrow{d}\mathcal N(0,\sigma^2)$，而实际要估的常是 $\mu$ 的函数 $g(\mu)$。delta 方法把「$T_n$ 的渐近分布」翻译成「$g(T_n)$ 的渐近分布」，做法是一次泰勒展开加一次 Slutsky。

!!! abstract "定义 4.1（渐近正态与渐近方差）"
    设 $\theta$ 为实参数，$T_n$ 为 $\theta$ 的估计量。若存在 $\sigma^2(\theta)\ge0$ 使 $\sqrt n(T_n-\theta)\xrightarrow{d}\mathcal N(0,\sigma^2(\theta))$，则称 $T_n$ 为 $\theta$ 的**渐近正态**估计量，称 $\sigma^2(\theta)$ 为 $T_n$ 的**渐近方差**（按惯例指 $\sqrt n(T_n-\theta)$ 的极限方差；$T_n$ 本身的方差量级为 $\sigma^2(\theta)/n$）。

!!! abstract "定理 4.1（一阶 delta 方法）"
    设 $Z_n=\sqrt n(T_n-\theta)\xrightarrow{d}\mathcal N(0,\sigma^2)$，$g$ 在 $\theta$ 处可微且 $g'(\theta)\ne0$，则
    $$\sqrt n\big(g(T_n)-g(\theta)\big)\xrightarrow{d}\mathcal N\big(0,\sigma^2[g'(\theta)]^2\big).$$

??? note "推导"
    **要证**：上式的依分布收敛。

    **已知**：(1) $Z_n\xrightarrow{d}\mathcal N(0,\sigma^2)$，故 $T_n\xrightarrow{P}\theta$ 且 $Z_n=O_P(1)$；(2) $g(t)=g(\theta)+g'(\theta)(t-\theta)+r(t)|t-\theta|$，其中 $r(t)\to0$（$t\to\theta$）；(3) 定理 3.2（Slutsky）。

    **第一步**（泰勒展开）：记 $R_n=g(T_n)-g(\theta)-g'(\theta)(T_n-\theta)=r(T_n)|T_n-\theta|$，则 $\sqrt nR_n=r(T_n)Z_n=o_P(1)$，故
    $$\sqrt n\big(g(T_n)-g(\theta)\big)=g'(\theta)Z_n+o_P(1).$$

    **第二步**（Slutsky 收尾）：由依分布收敛的定义，$g'(\theta)Z_n\xrightarrow{d}\mathcal N(0,\sigma^2[g'(\theta)]^2)$；由 (3)，加上 $o_P(1)$ 不改变极限分布。

    **结论**：$\sqrt n(g(T_n)-g(\theta))\xrightarrow{d}\mathcal N(0,\sigma^2[g'(\theta)]^2)$。$\square$

若 $g'(\theta)=0$，一阶项消失，需要保留二阶项：$g''$ 在 $\theta$ 处连续时，$n(g(T_n)-g(\theta))\xrightarrow{d}\frac{\sigma^2g''(\theta)}2\chi_1^2$，极限由正态变为卡方，用正态做区间会完全错位。

## 5. MLE 的相合性与渐近正态性

定理 2.2 只针对样本均值；MLE 由最大化似然函数得到，不是平均，却可以看成「似然方程的零点」，同样的机器仍能开动：相合性来自大数律，渐近正态来自 CLT 加一次泰勒展开。先把正则条件固定下来。

!!! abstract "定义 5.1（正则族）"
    设 $X_1,\dots,X_n$ 独立同分布，密度或质量函数为 $f(x\mid\theta)$，$\theta\in\Theta\subset\mathbb R$，对数似然 $\ell(\theta)=\log L(\theta\mid x)=\sum_{i=1}^n\log f(x_i\mid\theta)$。若下列条件成立，称 $\{f(x\mid\theta):\theta\in\Theta\}$ 为**正则族**（regular family）：

    - (R1) 支撑 $S_\theta=\{x:f(x\mid\theta)>0\}$ 与 $\theta$ 无关，且参数可识别：$\theta\ne\theta'$ 时 $f(\cdot\mid\theta)\ne f(\cdot\mid\theta')$ 于一个正测集上；
    - (R2) $f(x\mid\theta)$ 关于 $\theta$ 二阶连续可微，$\mathbb E_\theta|\log f(X\mid\theta')|<\infty$，且前两阶导数可在积分号下与期望交换；
    - (R3) $0<I(\theta)=\mathbb E_\theta[(\partial_\theta\log f(X\mid\theta))^2]<\infty$，且 $I(\theta)$ 关于 $\theta$ 连续（$I$ 为单观测 Fisher 信息）；
    - (R4) 对任一紧集 $K\subset\Theta$，$\frac1n\ell(\theta')$ 在 $K$ 上一致地依概率收敛到 $M(\theta')=\mathbb E_\theta[\log f(X\mid\theta')]$。

!!! abstract "定理 5.1（MLE 的相合性）"
    设 $\{f(x\mid\theta):\theta\in\Theta\}$ 为正则族，$\Theta$ 紧，$\theta$ 为 $\Theta$ 的内点，$\hat\theta_n$ 为 $\Theta$ 上的极大似然估计，则 $\hat\theta_n\xrightarrow{P}\theta$。

??? note "证明"
    **要证**：对每个 $\varepsilon>0$，$P(|\hat\theta_n-\theta|\ge\varepsilon)\to0$。

    **已知**：(1) 由 (R1)(R2) 与 Jensen 不等式，$M$ 在 $\theta$ 处唯一严格最大：$\theta'\ne\theta$ 时 $M(\theta')-M(\theta)=\mathbb E_\theta\log\frac{f(X\mid\theta')}{f(X\mid\theta)}\le\log\mathbb E_\theta\frac{f(X\mid\theta')}{f(X\mid\theta)}=0$，等号仅在 $f(\cdot\mid\theta')=f(\cdot\mid\theta)$ 几乎处处时成立；(2) $M$ 连续；(3) (R4) 的一致大数律；(4) 由定理 2.1，$\frac1n\ell(\theta)\xrightarrow{P}M(\theta)$；(5) $\hat\theta_n$ 使 $\ell(\hat\theta_n)\ge\ell(\theta)$。

    **第一步**（坏区域上似然一致地低）：固定 $\varepsilon>0$，令 $K=\{\theta'\in\Theta:|\theta'-\theta|\ge\varepsilon\}$。由 $\Theta$ 紧与 (1)(2)，$\sup_KM(\theta')=M(\theta)-\delta$，$\delta>0$；由 (3)，事件 $E_n=\{\sup_{\theta'\in K}\frac1n\ell(\theta')\le M(\theta)-\frac\delta2\}$ 满足 $P(E_n)\to1$。

    **第二步**（MLE 只能待在好区域）：在 $E_n$ 上，若 $\hat\theta_n\in K$，则 $\frac1n\ell(\hat\theta_n)\le M(\theta)-\delta/2$，而由 (5) $\frac1n\ell(\hat\theta_n)\ge\frac1n\ell(\theta)$。故
    $$P(|\hat\theta_n-\theta|\ge\varepsilon)\le P\big(\tfrac1n\ell(\theta)\le M(\theta)-\tfrac\delta2\big)+P(E_n^c)\to0,$$
    最后一步由 (4)。

    **结论**：$\hat\theta_n\xrightarrow{P}\theta$。$\square$

紧性在证明中把坏区域上的似然压低；若 $\Theta$ 无界且远处存在与真值似然相当的峰，MLE 可能逃向远处；$\theta$ 在边界时 MLE 也可能落在边界而不满足似然方程。

!!! abstract "定理 5.2（MLE 的渐近正态性）"
    在定理 5.1 的条件下，
    $$\sqrt n\big(\hat\theta_n-\theta\big)\xrightarrow{d}\mathcal N\Big(0,\frac1{I(\theta)}\Big),$$
    其中 $I(\theta)$ 是单观测的 Fisher 信息。

??? note "推导"
    **要证**：上式的依分布收敛。

    **已知**：(1) 定理 5.1 给出 $\hat\theta_n\xrightarrow{P}\theta$，故 $\hat\theta_n$ 以趋于 $1$ 的概率满足 $\ell'(\hat\theta_n)=0$；(2) $\mathbb E_\theta[\partial_\theta\log f(X\mid\theta)]=0$ 且 $\operatorname{Var}_\theta[\partial_\theta\log f(X\mid\theta)]=I(\theta)$；(3) 定理 2.2（CLT）与定理 3.2（Slutsky）。

    **第一步**（得分是零均值的独立和）：记 $S_n(\theta)=\ell'(\theta)=\sum_{i=1}^n\partial_\theta\log f(X_i\mid\theta)$，由 (2)(3) 得
    $$\frac{S_n(\theta)}{\sqrt n}=\sqrt n\cdot\frac1n\sum_{i=1}^n\partial_\theta\log f(X_i\mid\theta)\xrightarrow{d}\mathcal N\big(0,I(\theta)\big).$$

    **第二步**（观测信息收敛到 Fisher 信息）：记 $J_n(\theta)=-\ell''(\theta)$，由大数律与 (R2) 得
    $$\frac{J_n(\theta)}n=-\frac1n\sum_{i=1}^n\partial_\theta^2\log f(X_i\mid\theta)\xrightarrow{P}I(\theta).$$

    **第三步**（泰勒展开后解出来）：存在 $\tilde\theta_n$ 介于 $\hat\theta_n$ 与 $\theta$ 之间使 $0=S_n(\hat\theta_n)=S_n(\theta)+S_n'(\tilde\theta_n)(\hat\theta_n-\theta)$，即 $\hat\theta_n-\theta=S_n(\theta)/J_n(\tilde\theta_n)$。由相合性与二阶导连续性，$\frac1nJ_n(\tilde\theta_n)\xrightarrow{P}I(\theta)$，故
    $$\sqrt n(\hat\theta_n-\theta)=\frac{S_n(\theta)/\sqrt n}{J_n(\tilde\theta_n)/n}\xrightarrow{d}\frac{\mathcal N(0,I(\theta))}{I(\theta)}=\mathcal N\Big(0,\frac1{I(\theta)}\Big).$$

    **结论**：$\hat\theta_n$ 的渐近方差为 $1/I(\theta)$，恰与 Cramér–Rao 下界相同。$\square$

实践中 $I(\theta)$ 未知，用 $I(\hat\theta_n)$ 或 $J_n(\hat\theta_n)/n$ 代入仍相合，于是 $\hat\theta_n\pm z_{1-\alpha/2}/\sqrt{nI(\hat\theta_n)}$ 给出渐近 $1-\alpha$ 置信区间，其中 $z_{1-\alpha/2}$ 为标准正态的 $1-\alpha/2$ 分位数；似然方程数值求解见[非线性方程求根](../numerical-analysis/nonlinear-equations.md)。支撑随 $\theta$ 移动时 (R1) 不成立，定理 5.2 不能套用：如 $U(0,\theta)$ 的 MLE 是 $\hat\theta_n=X_{(n)}=\max_iX_i$，收敛速度是 $n$ 而不是 $\sqrt n$，$n(\theta-\hat\theta_n)/\theta\xrightarrow{d}\mathrm{Exp}(1)$，极限分布不是正态。

## 6. 渐近效率与 bootstrap

两个估计量都相合、都渐近正态时，比较退化为比较渐近方差。渐近效率把这个比较标准化到 Cramér–Rao 下界；当解析方差算不出来时，bootstrap 用重抽样直接模拟抽样分布——前提是这个分布能被相合地估计。

!!! abstract "定义 6.1（渐近效率）"
    设 $T_n$ 是 $\theta$ 的渐近正态估计量，渐近方差为 $\sigma_T^2(\theta)$（定义 4.1）。称 $e(T_n)=\frac{1/(nI(\theta))}{\sigma_T^2(\theta)/n}=\frac1{I(\theta)\sigma_T^2(\theta)}$ 为 $T_n$ 的**渐近效率**（asymptotic efficiency）；$e(T_n)=1$ 时称 $T_n$ **渐近有效**。两个估计量的渐近方差之比 $\sigma_{T_1}^2(\theta)/\sigma_{T_2}^2(\theta)$ 称为**渐近相对效率**。

$e\le1$ 对每个固定 $\theta$ 并不自动成立：取 $X_i\sim\mathcal N(\theta,1)$，Hodges 的估计量在 $|\bar X_n|\ge n^{-1/4}$ 时取 $\bar X_n$、否则取 $0$，它在 $\theta=0$ 处的渐近方差为 $0$，效率无穷大；由 Bahadur 定理，这类超效率只能发生在一个 Lebesgue 零测集上。MLE 没有这个毛病：定理 5.2 直接给出 $e(\hat\theta_n)=1$。

!!! abstract "定义 6.2（bootstrap 分布）"
    设观测为 $x_1,\dots,x_n$，$\hat F_n$ 是每个点放质量 $1/n$ 的经验分布。从 $\hat F_n$ 独立同分布抽取 $X_1^*,\dots,X_n^*$（即有放回重抽 $n$ 次），记 $T_n^*=T(X_1^*,\dots,X_n^*)$。给定数据后 $T_n^*$ 的条件分布称为 $T_n$ 的 **bootstrap 分布**（自助分布），用它近似 $T_n$ 的无条件分布；$P^*$ 表示给定数据后的条件概率。

!!! abstract "定理 6.1（均值的 bootstrap 相合性）"
    设 $\mathbb E_\theta X_1^2<\infty$、$\sigma^2=\operatorname{Var}_\theta X_1>0$，$\hat\sigma_n^2=\frac1n\sum_{i=1}^n(X_i-\bar X_n)^2$，则
    $$\sup_t\Big|P^*\big(\sqrt n(\bar X_n^*-\bar X_n)\le t\big)-\Phi\big(t/\hat\sigma_n\big)\Big|\xrightarrow{P}0,$$
    其中 $\Phi$ 为标准正态分布函数。

??? note "证明"
    **要证**：上式左端的上确界以概率趋于 $0$。

    **已知**：(1) 给定数据后 $X_1^*,\dots,X_n^*$ 条件独立同分布，条件均值为 $\bar X_n$、条件方差为 $\hat\sigma_n^2$；(2) 定理 2.2（CLT）；(3) 大数律给出 $\hat\sigma_n^2\xrightarrow{P}\sigma^2$；(4) 定理 3.1（连续映射）。

    **第一步**（对 bootstrap 样本用 CLT）：对几乎每个固定数据序列，$X_i^*$ 是来自 $\hat F_n$ 的独立同分布样本且二阶矩有限，故 $\sup_t|P^*(\frac{\sqrt n(\bar X_n^*-\bar X_n)}{\hat\sigma_n}\le t)-\Phi(t)|\to0$。

    **第二步**（换回原尺度）：把 $\hat\sigma_n$ 从分母移到右边，第一步说明 bootstrap 分布与 $\mathcal N(0,\hat\sigma_n^2)$ 一致地接近；再由 (3)(4) 得 $\hat\sigma_n\xrightarrow{P}\sigma$，故与 $\mathcal N(0,\sigma^2)$ 一致地接近。

    **结论**：bootstrap 分布依概率逼近 $\sqrt n(\bar X_n-\mu)$ 的极限分布，故 bootstrap 相合。$\square$

相合性依赖「统计量对数据足够光滑」。对 $U(0,\theta)$ 的 MLE $\hat\theta_n=X_{(n)}$，$P^*(\hat\theta_n^*=\hat\theta_n)=1-(1-1/n)^n\to1-\mathrm e^{-1}\approx0.632$，bootstrap 分布带一个质量点，而真实极限（$n(\theta-\hat\theta_n)/\theta$ 收敛到的 $\mathrm{Exp}(1)$）连续且无界，两者不会靠近；柯西分布的样本均值同理失效。

## 例题

!!! example "例 1.1（依分布不蕴含依概率）"
    $X_1,X_2,\dots$ 独立同分布 $\mathcal N(0,1)$，$X\sim\mathcal N(0,1)$ 且与它们独立。判断 $X_n$ 是否依分布、依概率收敛到 $X$。

??? note "解答"
    **依分布**：三个分布函数都是 $\Phi$，故 $F_n(x)=\Phi(x)=F(x)$ 对一切 $x$ 成立，$X_n\xrightarrow{d}X$。

    **依概率**：$X_n-X\sim\mathcal N(0,2)$ 与 $n$ 无关，故 $P(|X_n-X|\ge1)=2(1-\Phi(1/\sqrt2))\approx0.479$ 不趋于零，$X_n\not\xrightarrow{P}X$。

    这正说明定理 1.1(iii) 中「极限为常数」不可省：极限随机时，依分布收敛完全不控制 $X_n$ 与 $X$ 的联合行为。$\square$

!!! example "例 4.1（delta 方法：指数分布的变换）"
    $X_1,\dots,X_n$ 独立同分布 $\mathrm{Exp}(\lambda)$，$\hat\lambda=1/\bar X$。求 $\hat\lambda$ 与 $\mathrm e^{-\hat\lambda}$（即 $P(X>1)$ 的 MLE）的渐近分布，并给出 $n=100$、$\lambda=0.5$ 时的近似标准误。

??? note "解答"
    指数分布的 $\mathbb E_\lambda X_1=1/\lambda$、$\operatorname{Var}_\lambda X_1=1/\lambda^2$，故 $\sqrt n(\bar X-1/\lambda)\xrightarrow{d}\mathcal N(0,1/\lambda^2)$。

    **$\hat\lambda$**：取 $g(\mu)=1/\mu$，则 $g'(1/\lambda)=-\lambda^2$，由定理 4.1 得 $\sqrt n(\hat\lambda-\lambda)\xrightarrow{d}\mathcal N(0,\lambda^2)$，与 $1/I(\lambda)=\lambda^2$ 一致（$I(\lambda)=1/\lambda^2$）。

    **$\mathrm e^{-\hat\lambda}$**：取 $h(\lambda)=\mathrm e^{-\lambda}$，则 $h'(\lambda)=-\mathrm e^{-\lambda}$，渐近方差为 $\lambda^2\mathrm e^{-2\lambda}$，即 $\sqrt n(\mathrm e^{-\hat\lambda}-\mathrm e^{-\lambda})\xrightarrow{d}\mathcal N(0,\lambda^2\mathrm e^{-2\lambda})$。

    **数值**：$\lambda=0.5$、$n=100$ 时 $\hat\lambda$ 的渐近标准误约 $\lambda/\sqrt n=0.05$；$\mathrm e^{-\hat\lambda}$ 的约 $0.5\times0.6065/10\approx0.030$。$\square$

## 习题

1. 设 $X_n\xrightarrow{d}\mathcal N(0,1)$。用连续映射定理求 $X_n^2$ 的极限分布，并举例说明不能由此推出 $\mathbb E X_n^2\to1$。
2. 设 $X_1,\dots,X_n$ 独立同分布 $U(0,\theta)$，$\hat\theta_n=X_{(n)}=\max_iX_i$ 为 MLE。指出定义 5.1 中哪个条件失效；并计算 $P^*(\hat\theta_n^*=\hat\theta_n)$，说明定理 6.1 的论证为何不能推广到 $\hat\theta_n$。

??? note "习题答案"
    **1.** 取 $g(x)=x^2$，它在 $\mathbb R$ 上连续，故 $X_n^2\xrightarrow{d}Z^2$，其中 $Z\sim\mathcal N(0,1)$，$Z^2\sim\chi_1^2$。依分布收敛不蕴含矩收敛：令 $X_n=Z$ 以概率 $1-1/n$、$X_n=n$ 以概率 $1/n$，则 $X_n\xrightarrow{d}\mathcal N(0,1)$，但 $\mathbb E X_n^2=(1-1/n)+n\to\infty$。

    **2.** (R1) 失效：$U(0,\theta)$ 的支撑 $S_\theta=(0,\theta)$ 随 $\theta$ 移动。给定数据后 $\hat\theta_n^*=\max_iX_i^*$ 以概率 $1-(1-1/n)^n\to1-\mathrm e^{-1}\approx0.632$ 等于 $\hat\theta_n$，bootstrap 分布含质量点，而真实极限分布（$n(\theta-\hat\theta_n)/\theta\xrightarrow{d}\mathrm{Exp}(1)$）连续，故 bootstrap 分布不会一致地逼近真实分布。

## 相关页面

- 先修：[概率论基础](../probability/foundations.md)（分布、期望与方差）、[数据简化原理（充分性、极小充分、辅助统计量、完备性与指数族）](sufficiency-crlb.md)（Fisher 信息与似然）。
- 后续：[区间估计](interval-estimation.md)（渐近区间与 bootstrap 区间）。
- 延伸：[蒙特卡罗方法与马尔可夫链采样](../../cs/ml/monte-carlo.md)（用抽样近似分布）。
