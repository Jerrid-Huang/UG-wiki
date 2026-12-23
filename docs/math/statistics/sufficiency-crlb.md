# 数据简化原理（充分性、极小充分、辅助统计量、完备性与指数族）

样本 $X_1,\dots,X_n$ 是一长列观测；若只保留统计量 $T(X)$，就把样本空间 $\mathcal X$ 按 $T$ 的等值集划分成纤维。数据简化要回答：哪些划分不丢失关于未知参数 $\theta$ 的信息、最粗的划分是什么，以及何时参数信息与样本随机性可以分离。本页依次给出充分统计量、因子分解定理、极小充分性、辅助统计量、完备性与 Basu 定理，最后落到似然原理与同变性原理；每条判据先写模型与支撑条件，再给结论与证明。

!!! tip "前置与后续"
    前置：[随机样本的性质](random-sample.md)给出样本、统计量与抽样分布。
    后续：[点估计](estimation-mle.md)用充分性与完备性构造最佳无偏估计；[假设检验](hypothesis-testing.md)用似然比构造拒绝域。

## 1. 数据简化与充分统计量

统计量 $T(X)$ 把样本空间划成纤维 $A_t=\{x:T(x)=t\}$；只观测 $T(x)$ 后，同一 $A_t$ 内的样本点无法区分。合理的简化应让这种不可区分只发生在与 $\theta$ 无关的差异上；下面的定义把这一直觉写成条件分布不依赖 $\theta$，而直接验证它需要知道 $T$ 的条件分布。

!!! abstract "定义 1.1（充分统计量）"
    设样本 $X=(X_1,\dots,X_n)$ 的联合密度或概率函数为 $f(x\mid\theta)$，$\theta\in\Theta$（$\Theta$ 为参数空间），$T(X)$ 为统计量。若给定 $T(X)$ 后 $X$ 的条件分布与 $\theta$ 无关（离散时即对每个满足 $P_\theta(T=t)>0$ 的 $t$ 与事件 $A$，$P_\theta(X\in A\mid T=t)$ 不依赖 $\theta$；连续情形取正则条件分布），则称 $T(X)$ 是 $\theta$ 的**充分统计量**（sufficient statistic）。定义只要求条件分布不依赖 $\theta$，不要求 $T$ 的取值维数与 $\theta$ 相同，也不要求 $T$ 完备或无偏。

!!! abstract "定理 1.1（比值判据）"
    设样本取值至多可数，$q(t\mid\theta)$ 为 $T(X)$ 的概率函数。则 $T(X)$ 是 $\theta$ 的充分统计量，当且仅当对每个 $x$，比值 $f(x\mid\theta)/q(T(x)\mid\theta)$（在 $q(T(x)\mid\theta)>0$ 处取）与 $\theta$ 无关。

??? note "证明"
    **要证**：离散样本下，$T$ 充分当且仅当上述比值与 $\theta$ 无关。

    **已知**：样本取值至多可数；$q(t\mid\theta)=P_\theta(T=t)$；$T(x)=t$ 时 $\{X=x\}\subseteq\{T=t\}$。

    **第一步（充分性）**：当 $q(t\mid\theta)>0$ 时，条件概率公式给出
    $$P_\theta(X=x\mid T=t)=\frac{P_\theta(X=x,T=t)}{P_\theta(T=t)}=\frac{f(x\mid\theta)}{q(t\mid\theta)}，$$
    右端与 $\theta$ 无关；当 $T(x)\neq t$ 时条件概率为 $0$。因此给定 $T$ 的条件分布不依赖 $\theta$，$T$ 充分。

    **第二步（必要性）**：若 $T$ 充分，则第一步左端不依赖 $\theta$，于是右端也不依赖 $\theta$，即比值是 $\theta$ 的常函数。

    **结论**：离散情形下充分性等价于比值与 $\theta$ 无关。$\square$

当支撑 $S_\theta=\{x:f(x\mid\theta)>0\}$ 随 $\theta$ 变化时，比值要在 $S_\theta$ 上逐点检查，不能只在一个 $\theta$ 区间内部计算：某点可能在 $S_{\theta_1}$ 却不在 $S_{\theta_2}$。充分性是对整族 $\{f(x\mid\theta):\theta\in\Theta\}$ 说的，只在参数子集上验证条件分布不够。Bernoulli 族给定 $\sum X_i=t$ 后，样本在 $\binom nt$ 个恰有 $t$ 个 $1$ 的序列上均匀分布，与 $p$ 无关。

## 2. 指数族与因子分解定理

直接用定义验证充分性，要先猜 $T$、再求 $T$ 的分布、再算条件概率。因子分解定理把这件事换成一次代数拆解：看 $\theta$ 从密度的哪个因子进入。指数族则把这套拆解标准化，参数只经少数几个统计量的和出现。

!!! abstract "定义 2.1（指数族）"
    设单观测的密度或概率函数为 $f(x\mid\theta)$，$\theta\in\Theta$。若存在正整数 $k$、函数 $h(x)\ge0$、$c(\theta)>0$、实值函数 $t_1,\dots,t_k$ 与 $w_1,\dots,w_k$，使
    $$f(x\mid\theta)=h(x)c(\theta)\exp\left(\sum_{i=1}^k w_i(\theta)t_i(x)\right)，$$
    且支撑 $S_\theta=\{x:f(x\mid\theta)>0\}=\{x:h(x)>0\}$ 与 $\theta$ 无关，则称该族为**指数族**（exponential family），$t_i$ 称为它的**自然统计量函数**。定义不要求 $w_i$ 是 $\theta$ 本身，也不要求各 $t_i$ 线性无关；$U(0,\theta)$ 的支撑随 $\theta$ 移动，不是指数族。

!!! abstract "定理 2.1（因子分解定理与指数族的充分统计量）"
    (a) 设样本的联合密度或概率函数为 $f(x\mid\theta)$。则 $T(X)$ 是 $\theta$ 的充分统计量，当且仅当存在函数 $g(t\mid\theta)$ 与 $h(x)$，使对一切 $x$ 与 $\theta$ 有
    $$f(x\mid\theta)=g(T(x)\mid\theta)h(x)。$$
    (b) 若 $X_1,\dots,X_n$ 独立同分布，单观测密度形如定义 2.1 的指数族，则
    $$T(X)=\left(\sum_{j=1}^n t_1(X_j),\dots,\sum_{j=1}^n t_k(X_j)\right)$$
    是 $\theta$ 的充分统计量。

??? note "证明"
    **要证**：(a) 充分性等价于因子分解；(b) 指数族样本的和向量充分。

    **已知**：以下只证 (a) 的离散情形（连续情形把求和换为积分，在正则条件分布下同法）；离散时 $f(x\mid\theta)=P_\theta(X=x)$，$q(t\mid\theta)=P_\theta(T=t)$；(b) 中单观测密度为定义 2.1 的形式且各观测独立同分布。

    **第一步（(a) 充分推出分解）**：取 $g(t\mid\theta)=P_\theta(T=t)$，$h(x)=P(X=x\mid T=T(x))$。由 $T$ 充分，$h$ 与 $\theta$ 无关，乘法公式给出
    $$f(x\mid\theta)=P_\theta(X=x,T=T(x))=g(T(x)\mid\theta)h(x)。$$

    **第二步（(a) 分解推出充分）**：设 $f(x\mid\theta)=g(T(x)\mid\theta)h(x)$。则
    $$q(t\mid\theta)=\sum_{T(y)=t}g(t\mid\theta)h(y)=g(t\mid\theta)\sum_{T(y)=t}h(y)，$$
    于是 $f(x\mid\theta)/q(T(x)\mid\theta)=h(x)/\sum_{T(y)=T(x)}h(y)$ 与 $\theta$ 无关，由定理 1.1 得 $T$ 充分。

    **第三步（(b) 乘开并代入）**：把 $n$ 个独立观测的密度相乘，得
    $$f(x\mid\theta)=\left(\prod_{j=1}^n h(x_j)\right)c(\theta)^n\exp\left(\sum_{i=1}^k w_i(\theta)\sum_{j=1}^n t_i(x_j)\right)=h^*(x)g(T(x)\mid\theta)，$$
    其中 $h^*(x)=\prod_j h(x_j)$、$g(t\mid\theta)=c(\theta)^n\exp(\sum_i w_i(\theta)t_i)$，由 (a) 得 $T$ 充分。

    **结论**：(a)(b) 均成立。$\square$

因子分解等式必须在每个 $(x,\theta)$ 上成立；在 $f(x\mid\theta)=0$ 处也要有 $g(T(x)\mid\theta)h(x)=0$，这是支撑随 $\theta$ 移动时的检查点。例如 $U(0,\theta)$ 不是指数族，但取 $T=\max_i X_i$ 仍有分解 $f(x\mid\theta)=\theta^{-n}1\{\max_i x_i<\theta\}$，参数只通过 $T$ 进入。指数族的常见例：$\mathrm{Bernoulli}(p)$ 取 $t(x)=x$、$w(p)=\log\frac{p}{1-p}$；$\mathrm{Poisson}(\lambda)$ 取 $t(x)=x$、$w(\lambda)=\log\lambda$；$\mathcal N(\mu,\sigma^2)$ 取 $t(x)=(x,x^2)$、$w(\mu,\sigma^2)=(\mu/\sigma^2,-1/(2\sigma^2))$，后者的充分统计量为 $(\sum_i X_i,\sum_i X_i^2)$。

## 3. 极小充分统计量

样本 $X$ 本身总是充分的，且充分统计量在一一映射下的象仍充分，所以充分统计量很多。问题变成：在保留全部 $\theta$ 信息的前提下，哪一个划分最粗？极小充分统计量就是最粗的那一个；下面的判据用似然比的等价类来定位它。

!!! abstract "定义 3.1（极小充分统计量）"
    若 $T(X)$ 充分，且对任意充分统计量 $T'(X)$，$T$ 都是 $T'$ 的函数（即 $T'(x)=T'(y)$ 必有 $T(x)=T(y)$），则称 $T(X)$ 为 $\theta$ 的**极小充分统计量**（minimal sufficient statistic）。定义并不保证这样的统计量一定存在；存在时它对应所有充分统计量划分中最粗的一个。

!!! abstract "定理 3.1（似然比判据）"
    设 $f(x\mid\theta)>0$ 对一切 $x,\theta$ 成立。若对任意样本点 $x,y$，比值 $f(x\mid\theta)/f(y\mid\theta)$ 与 $\theta$ 无关当且仅当 $T(x)=T(y)$，则 $T(X)$ 是极小充分统计量。

??? note "证明"
    **要证**：满足条件的 $T$ 既充分，又是任意充分统计量的函数。

    **已知**：$f(x\mid\theta)>0$ 对一切 $x,\theta$ 成立；比值 $f(x\mid\theta)/f(y\mid\theta)$ 与 $\theta$ 无关当且仅当 $T(x)=T(y)$。

    **第一步（充分性）**：对每个 $t$ 取 $x_t\in A_t=\{x:T(x)=t\}$，定义
    $$g(t\mid\theta)=f(x_t\mid\theta),\qquad h(x)=\frac{f(x\mid\theta)}{f(x_{T(x)}\mid\theta)}。$$
    由假设，$h(x)$ 与 $\theta$ 无关，且 $f(x\mid\theta)=g(T(x)\mid\theta)h(x)$，由定理 2.1(a) 得 $T$ 充分。

    **第二步（极小性）**：设 $T'$ 是任一充分统计量。由定理 2.1(a)，$f(x\mid\theta)=g'(T'(x)\mid\theta)h'(x)$。若 $T'(x)=T'(y)$，则 $f(x\mid\theta)/f(y\mid\theta)=h'(x)/h'(y)$ 与 $\theta$ 无关；由假设 $T(x)=T(y)$，故 $T$ 是 $T'$ 的函数。

    **结论**：$T$ 充分且极小。$\square$

设 $f(x\mid\theta)>0$ 的正性条件是判据使用前提；支撑随 $\theta$ 变化时，比值在某些 $\theta$ 处没有定义，要比较样本的支撑区间。把样本从小到大记为 $X_{(1)}\le\cdots\le X_{(n)}$。正态样本（$\mu,\sigma^2$ 均未知）的比值只通过 $(\sum_i x_i,\sum_i x_i^2)$ 依赖样本，故 $(\sum_i X_i,\sum_i X_i^2)$ 极小充分；$U(\theta,\theta+1)$ 的支撑要求 $\theta<x_{(1)}$ 且 $x_{(n)}<\theta+1$，比值与 $\theta$ 无关当且仅当 $(x_{(1)},x_{(n)})=(y_{(1)},y_{(n)})$，故 $(X_{(1)},X_{(n)})$ 极小充分，维数 $2$ 大于参数维数 $1$。极小充分统计量不唯一，但彼此只差一个一一映射。

## 4. 辅助统计量

充分统计量保留关于 $\theta$ 的全部信息；另一类统计量走向反面，其分布完全不含 $\theta$。它们本身不携带参数信息，却刻画了样本随机性的规模，并可与含参数信息的统计量联合定位参数。

!!! abstract "定义 4.1（辅助统计量）"
    设 $S(X)$ 为统计量。若 $S(X)$ 的分布与 $\theta$ 无关（即对每个集合 $B$，$P_\theta(S(X)\in B)$ 不依赖 $\theta$），则称 $S(X)$ 为**辅助统计量**（ancillary statistic）。定义只要求 $S$ 的分布不含 $\theta$，不要求 $S$ 与任何充分统计量相互独立。

!!! abstract "定理 4.1（位置族与尺度族的辅助统计量）"
    设 $X_1,\dots,X_n$ 独立同分布。(a) 若 $X_i=\theta+Z_i$，其中 $Z_1,\dots,Z_n$ 独立同分布且其分布不依赖 $\theta$，则极差 $R=X_{(n)}-X_{(1)}$ 是 $\theta$ 的辅助统计量。(b) 若 $X_i=\sigma Z_i$，其中 $Z_1,\dots,Z_n$ 独立同分布且其分布不依赖 $\sigma$，$\sigma>0$，$P(Z_n=0)=0$，则比值向量 $(X_1/X_n,\dots,X_{n-1}/X_n)$ 是 $\sigma$ 的辅助统计量。

??? note "证明"
    **要证**：(a) $R$ 的分布与 $\theta$ 无关；(b) 比值向量的分布与 $\sigma$ 无关。

    **已知**：(a) $X_i=\theta+Z_i$；(b) $X_i=\sigma Z_i$，且 $P(Z_n=0)=0$。

    **第一步**：在 (a) 中 $R=(\theta+Z_{(n)})-(\theta+Z_{(1)})=Z_{(n)}-Z_{(1)}$，消去了 $\theta$；故 $R$ 的分布与 $\theta$ 无关。

    **第二步**：在 (b) 中 $X_i/X_n=Z_i/Z_n$，消去了 $\sigma$；由 $P(Z_n=0)=0$ 该比值几乎处处有定义，其分布只由 $Z$ 的分布决定，与 $\sigma$ 无关。

    **结论**：两类统计量都是辅助统计量。$\square$

上述辅助性依赖位置/尺度表示中 $Z_i$ 的分布不随参数变化；若分布随 $\theta$ 变动，极差的分布一般也会变。位置族的极差不是唯一来源：$U(\theta,\theta+1)$ 样本的 $R$ 服从 $\mathrm{Beta}(n-1,2)$，密度为 $n(n-1)r^{n-2}(1-r)$（$0<r<1$），期望为 $(n-1)/(n+1)$。辅助统计量本身没有参数信息，但它可以成为极小充分统计量的组成部分：取 $X_1,X_2$ 相互独立，$P_\theta(X=\theta)=P_\theta(X=\theta+1)=P_\theta(X=\theta+2)=1/3$，则 $(R=X_{(2)}-X_{(1)},M=(X_{(1)}+X_{(2)})/2)$ 极小充分而 $R$ 辅助；只知 $M=m$ 时 $\theta\in\{m,m-1,m-2\}$，若再知 $R=2$ 则 $\theta=m-1$。

## 5. 完备统计量与 Basu 定理

完备性排除一种退化：某个 $T$ 的函数在每个 $\theta$ 下期望都为零，函数本身却不恒为零。它把“期望为零”升级为“几乎处处为零”，这是最佳无偏估计唯一性和独立性的来源。

!!! abstract "定义 5.1（完备统计量）"
    设 $T(X)$ 在 $\theta$ 下的分布为 $P_\theta^T$。若对任意实值函数 $g$，由 $\mathbb E_\theta g(T)=0$ 对一切 $\theta\in\Theta$ 成立可推出 $P_\theta(g(T)=0)=1$ 对一切 $\theta\in\Theta$ 成立，则称分布族 $\{P_\theta^T:\theta\in\Theta\}$ **完备**（complete），并称 $T(X)$ 为**完备统计量**（complete statistic）。定义不要求 $T$ 充分；完备性是对整族分布说的。

!!! abstract "定理 5.1（Basu 定理）"
    若 $T(X)$ 是 $\theta$ 的完备充分统计量，$S(X)$ 是辅助统计量，则 $T(X)$ 与 $S(X)$ 相互独立。（这里不需要假设 $T$ 极小。）

??? note "证明"
    **要证**：对一切 $t$ 有 $P_\theta(S=s\mid T=t)=P_\theta(S=s)$，即 $T$ 与 $S$ 相互独立；以下只证离散情形。

    **已知**：$T$ 完备充分（定义 5.1、定义 1.1）；$S$ 的分布与 $\theta$ 无关（定义 4.1）；$S$ 与 $T$ 都取离散值。

    **第一步（构造零期望函数）**：因为 $T$ 充分，$P_\theta(S=s\mid T=t)$ 与 $\theta$ 无关；因为 $S$ 辅助，$P_\theta(S=s)$ 与 $\theta$ 无关。令
    $$g(t)=P(S=s\mid T=t)-P(S=s)。$$
    全概率公式给出 $P_\theta(S=s)=\sum_t P(S=s\mid T=t)P_\theta(T=t)$，故
    $$\mathbb E_\theta g(T)=\sum_t g(t)P_\theta(T=t)=0\quad\text{对一切 }\theta\in\Theta。$$

    **第二步（完备性收口）**：由 $T$ 完备得 $P_\theta(g(T)=0)=1$ 对一切 $\theta$；对 $T$ 的每个支撑点 $t$（总有某个 $\theta$ 使 $P_\theta(T=t)>0$）便有 $g(t)=0$。于是条件概率等于边缘概率，故 $T$ 与 $S$ 相互独立。

    **结论**：$T\perp S$。$\square$

指数族的完备性有一个开集条件：设 $X_1,\dots,X_n$ 独立同分布，单观测密度形如定义 2.1，记自然参数 $\eta_i=w_i(\theta)$；若 $\eta$ 的像集包含 $\mathbb R^k$ 中的开集，则 $T(X)=(\sum_j t_1(X_j),\dots,\sum_j t_k(X_j))$ 是完备统计量（这里只陈述判据，不展开其分析证明）。

开集条件不能省：$\mathcal N(\theta,\theta^2)$ 的支撑不随 $\theta$ 移动，$T=(\sum_i X_i,\sum_i X_i^2)$ 充分，但自然参数的像集 $\{(\eta_1,\eta_2)=(1/\theta,-1/(2\theta^2)):\theta>0\}$ 是抛物线 $\eta_2=-\eta_1^2/2$，不含 $\mathbb R^2$ 中的开集。当 $n\ge2$ 时，取 $g(T)=\sum_i X_i^2-\frac{2}{n+1}(\sum_i X_i)^2$，则 $\mathbb E_\theta g(T)=0$ 对一切 $\theta>0$ 成立而 $g(T)\not\equiv0$，故 $T$ 不完备；这类指数族称为**曲指数族**（curved exponential family）。另一方面，若极小充分统计量存在，则完备充分统计量必极小充分，故 Basu 定理不必额外要求 $T$ 极小。正态位置族（$\sigma^2$ 已知）中 $\bar X$ 完备充分，样本方差 $S^2=\frac{1}{n-1}\sum_{i=1}^n(X_i-\bar X)^2$（样本均值 $\bar X=\frac1n\sum_{i=1}^nX_i$）是辅助统计量，Basu 定理直接给出 $\bar X\perp S^2$，无需计算联合密度。

## 6. 似然原理与同变性原理

充分性把推断压缩到统计量 $T(x)$；似然原理则说，可以压缩到整条似然函数 $L(\theta\mid x)$。两者都规定哪些样本点应给出相同推断，区别是一个看统计量的值，一个看函数形状。

!!! abstract "定义 6.1（似然函数）"
    观测到样本 $X=x$ 后，称 $\theta$ 的函数 $L(\theta\mid x)=f(x\mid\theta)$ 为**似然函数**（likelihood function）。它与密度不同：密度把 $x$ 当变量、让 $\theta$ 固定；似然把 $x$ 固定、让 $\theta$ 变化。定义只比较函数形状，不要求 $L$ 归一化。

!!! abstract "定理 6.1（充分性与似然形状）"
    若 $T(X)$ 是 $\theta$ 的充分统计量，$x,y$ 满足 $f(x\mid\theta)>0$ 与 $f(y\mid\theta)>0$ 对某个 $\theta$ 成立，且 $T(x)=T(y)$，则存在只依赖 $x,y$ 的常数 $C(x,y)>0$，使 $L(\theta\mid x)=C(x,y)L(\theta\mid y)$ 对一切 $\theta$ 成立。

??? note "证明"
    **要证**：同一 $T$ 纤维内的两点给出成比例的似然函数。

    **已知**：$T$ 充分；由定理 2.1(a) 存在 $g,h$ 使 $f(x\mid\theta)=g(T(x)\mid\theta)h(x)$、$f(y\mid\theta)=g(T(y)\mid\theta)h(y)$，且 $h(x),h(y)>0$。

    **第一步**：$T(x)=T(y)$ 时 $g(T(x)\mid\theta)=g(T(y)\mid\theta)$，两式相除得
    $$\frac{L(\theta\mid x)}{L(\theta\mid y)}=\frac{f(x\mid\theta)}{f(y\mid\theta)}=\frac{h(x)}{h(y)}，$$
    右端与 $\theta$ 无关，取 $C(x,y)=h(x)/h(y)$ 即可。

    **结论**：同一充分统计量的纤维内，似然函数只差一个常数倍。$\square$

定理 6.1 只覆盖同一个充分统计量的纤维；不同纤维的两点也可能有成比例的似然，所以它有边界。反过来，似然原理把要求放宽到所有成比例的似然：只要 $L(\theta\mid x)$ 与 $L(\theta\mid y)$ 成比例（比值不依赖 $\theta$），由 $x$ 与 $y$ 出发的推断就应相同；它比“属于同一充分统计量的纤维”更强，形式化时要把试验设计空间也写进模型。同变性原理则要求推断与数据变换协变：按不同单位记录同一数据应得相同结论，结构相同的问题应使用同一推断程序。

## 例题

!!! example "例 2.1（Bernoulli 样本：因子分解）"
    设 $X_1,\dots,X_5$ 独立同分布 $\mathrm{Bernoulli}(p)$，观测为 $1,0,1,1,0$。用因子分解定理求 $p$ 的充分统计量；若观测换成 $1,1,0,1,1$，充分统计量及其值如何变化？

??? note "解答"
    **因子分解**：记 $T=\sum_{i=1}^5X_i$。联合概率
    $$f(x\mid p)=p^{\sum_i x_i}(1-p)^{5-\sum_i x_i}=p^t(1-p)^{5-t}，$$
    取 $g(t\mid p)=p^t(1-p)^{5-t}$、$h(x)=1$，由定理 2.1(a) 知 $T$ 充分；给定观测 $1,0,1,1,0$ 时 $t=3$。

    **换观测**：观测 $1,1,0,1,1$ 给出 $t=4$；因子分解形式对每个 $t\in\{0,\dots,5\}$ 都成立，故 $T=\sum_iX_i$ 仍是充分统计量，只是取值由 $3$ 变为 $4$。$\square$

!!! example "例 5.1（指数样本：Basu 定理算期望）"
    设 $X_1,\dots,X_5$ 独立同分布，密度 $f(x\mid\theta)=\theta^{-1}\mathrm e^{-x/\theta}$，$x>0$，$\theta>0$。求 $\mathbb E_\theta\!\left[X_5/\sum_{i=1}^5X_i\right]$。

??? note "解答"
    **完备充分性**：该密度是 $h(x)=1$、$c(\theta)=1/\theta$、$t(x)=x$、$w(\theta)=-1/\theta$ 的指数族，支撑 $(0,\infty)$ 不随 $\theta$ 变化，且 $w(\theta)$ 的像集为 $(-\infty,0)$（$\mathbb R$ 中的开集）。由定理 2.1(b) 及指数族的完备性开集条件，$T=\sum_{i=1}^5X_i$ 完备充分。

    **辅助性**：写 $X_i=\theta Z_i$，其中 $Z_i$ 独立同分布 $\mathrm{Exp}(1)$，则
    $$\frac{X_5}{T}=\frac{Z_5}{\sum_{i=1}^5Z_i}$$
    的分布与 $\theta$ 无关，故 $G=X_5/T$ 是辅助统计量。

    **独立性与期望**：由 Basu 定理，$G$ 与 $T$ 相互独立，于是
    $$\mathbb E_\theta X_5=\mathbb E_\theta[TG]=\mathbb E_\theta T\,\mathbb E_\theta G=5\theta\,\mathbb E_\theta G。$$
    另一方面 $\mathbb E_\theta X_5=\theta$，故 $\mathbb E_\theta G=1/5$。$\square$

## 习题

1. $X_1,\dots,X_n$ 独立同分布 $U(\theta,\theta+1)$。求 $\theta$ 的极小充分统计量，说明极差 $R=X_{(n)}-X_{(1)}$ 是辅助统计量，并判断 $T=(X_{(1)},X_{(n)})$ 是否完备。
2. $X_1,\dots,X_n$ 独立同分布 $U(0,\theta)$，$\theta>0$。证明 $X_{(n)}$ 是 $\theta$ 的完备充分统计量。

??? note "习题答案"
    **1.** 联合密度为 $1\{\theta<x_{(1)}\le x_{(n)}<\theta+1\}$，取 $g(t\mid\theta)=1\{\theta<t_1,\,t_2<\theta+1\}$、$h(x)=1$，由定理 2.1(a) 知 $T=(X_{(1)},X_{(n)})$ 充分。若充分统计量 $T'$ 满足 $T'(x)=T'(y)$，则给定 $T'$ 的条件分布与 $\theta$ 无关；而 $x$ 有正概率的 $\theta$ 区间是 $(x_{(n)}-1,x_{(1)})$，$y$ 的对应区间是 $(y_{(n)}-1,y_{(1)})$，两区间必须相同，否则某个 $\theta$ 下条件概率为 $0$、另一个 $\theta$ 下不为 $0$。故 $(x_{(1)},x_{(n)})=(y_{(1)},y_{(n)})$，$T$ 是任一充分统计量的函数，极小充分。由定理 4.1，$R$ 在位置族中是辅助统计量；且 $R\sim\mathrm{Beta}(n-1,2)$，$\mathbb E_\theta R=(n-1)/(n+1)$。取 $g(T)=R-(n-1)/(n+1)$，则 $\mathbb E_\theta g(T)=0$ 对一切 $\theta$ 成立而 $P_\theta(g(T)=0)=0$，故 $T$ 不完备。

    **2.** 联合密度 $f(x\mid\theta)=\theta^{-n}1\{0<x_{(1)},\,x_{(n)}<\theta\}$。取 $g(t\mid\theta)=\theta^{-n}1\{t<\theta\}$、$h(x)=1\{x_{(1)}>0\}$，由定理 2.1(a) 知 $T=X_{(n)}$ 充分。$T$ 的密度为 $f_T(t\mid\theta)=nt^{n-1}\theta^{-n}$（$0<t<\theta$）。若 $\mathbb E_\theta g(T)=\int_0^\theta g(t)nt^{n-1}\theta^{-n}\,\mathrm dt=0$ 对一切 $\theta>0$ 成立，乘以 $\theta^n/n$ 得 $\int_0^\theta g(t)t^{n-1}\,\mathrm dt=0$，对 $\theta$ 求导得 $g(\theta)\theta^{n-1}=0$，故 $g(\theta)=0$ 对一切 $\theta>0$ 成立，$T$ 完备。

## 相关页面

- 先修：[概率论基础](../probability/foundations.md)给出条件分布与条件期望的运算。
- 后续：[区间估计](interval-estimation.md)把检验反转成置信区间；[大样本理论](asymptotic-theory.md)给出估计量与检验统计量的渐近性质。
- 延伸：[统计推断](statistical-inference.md)把点估计、区间估计与假设检验收成一页；[数理统计](index.md)是本子模块的页面地图。
