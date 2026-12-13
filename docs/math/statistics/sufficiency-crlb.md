# 充分统计量与 Cramér–Rao 下界

样本有 $n$ 个数，能不能压成一两个而不丢关于参数的信息？本页先回答「怎么压」：充分统计量的定义、因子分解定理、最小充分性与完备性；再回答「压到底能估多准」：Fisher 信息给出的 Cramér–Rao 下界，以及判定有效估计与 UMVUE 的可用判据。

!!! tip "前置与后续"
    前置：样本、统计量与无偏性的语言见[统计推断](../probability/statistical-inference.md)，条件分布与条件期望的运算见[概率论基础](../probability/foundations.md)。
    后续：估计量的极限行为见[母函数、特征函数与极限定理](../probability/generating-functions.md)；用重采样代替下界论证的做法见[蒙特卡罗方法](../../ml/monte-carlo.md)。

## 1. 充分统计量：压缩不丢信息

统计量是样本的函数，且式中不能出现未知参数。$n$ 个观测压成一两个数，一定丢掉信息；要问的是丢掉的那部分会不会改变我们对 $\theta$ 的判断。理想的压缩是：除了与 $\theta$ 无关的残余，其余全丢。

!!! abstract "定义 1.1（充分统计量）"
    设样本 $X=(X_1,\dots,X_n)$ 的联合密度（离散时取概率函数）为 $f(x;\theta)$，$T=T(X)$ 是统计量。若对每个满足 $P_\theta(T=t)>0$ 的 $t$，条件分布 $P_\theta(X\in A\mid T=t)$ 都与 $\theta$ 无关，则称 $T$ 是 $\theta$ 的**充分统计量**（sufficient statistic）。

这条件读起来是「知道 $t$ 之后，再把完整样本告诉你也不会改变你对 $\theta$ 的看法」——条件分布在各 $\theta$ 下是同一个，剩下的变异全是纯噪声。

注意定义是对整族 $\{f(\cdot;\theta)\}$ 说的：换一个参数化、甚至只看族的一个子集，同一个统计量可能就不再充分——充分性是「族与统计量」之间的关系，不是单个分布的性质。

两个典型例子。$\text{Bernoulli}(p)$ 的样本，给定 $T=\sum X_i=t$，样本在 $\binom{n}{t}$ 个「恰有 $t$ 个 $1$」的序列上均匀分布，权重 $\binom{n}{t}^{-1}$ 不含 $p$；$U(0,\theta)$ 的样本，给定 $T=\max X_i=t$，其余观测在 $(0,t)$ 上仍是独立均匀，也不含 $\theta$。

## 2. 因子分解定理

按定义验证充分性要算一个和式或积分，几乎每次都绕不开条件分布。因子分解定理把这件事换成一次代数拆解：只要看出 $\theta$ 从哪里进入联合密度，就能读出统计量。

!!! abstract "定理 2.1（因子分解定理）"
    设 $f(x;\theta)$ 为样本的联合密度（离散时取概率函数）。统计量 $T$ 关于 $\theta$ 充分，当且仅当存在函数 $g(t;\theta)\ge0$ 与 $h(x)\ge0$，使
    
    $$f(x;\theta)=g\big(T(x);\theta\big)\,h(x)$$
    
    对一切 $x$ 与 $\theta$ 成立。

??? note "证明"
    **要证**：$T$ 充分（条件分布与 $\theta$ 无关）当且仅当联合密度可分解为 $g(T(x);\theta)h(x)$。
    
    **已知**：离散情形，$f(x;\theta)=P_\theta(X=x)$，样本取值至多可数；连续情形把和式换成积分、概率换成密度，论证逐字不变。
    
    **第一步（充分 ⟹ 分解）**：取 $g(t;\theta)=P_\theta(T=t)$，$h(x)=P\big(X=x\mid T=T(x)\big)$。充分性保证 $h$ 不含 $\theta$；又 $\{X=x\}\subset\{T=T(x)\}$，乘法公式给出 $P_\theta(X=x)=P_\theta(T=T(x))\,P\big(X=x\mid T=T(x)\big)=g\big(T(x);\theta\big)h(x)$，这就是所需的分解。
    
    **第二步（分解 ⟹ 充分）**：设 $f=g\,h$，且 $g(t;\theta)>0$（否则该 $t$ 在 $\theta$ 下不出现）。对满足 $T(x)=t$ 的 $x$，
    
    $$P_\theta(X=x\mid T=t)=\frac{f(x;\theta)}{\sum_{T(y)=t}f(y;\theta)}=\frac{g(t;\theta)h(x)}{g(t;\theta)\sum_{T(y)=t}h(y)}=\frac{h(x)}{\sum_{T(y)=t}h(y)},$$
    
    公因子 $g(t;\theta)$ 约去，右端只与 $x$ 有关而与 $\theta$ 无关，故 $T$ 充分。
    
    **结论**：两个方向合起来即得分解判据。$\square$

判据的用法是「看 $\theta$ 从哪里进入密度」。正态族 $\theta=(\mu,\sigma^2)$ 只通过 $\sum X_i$ 与 $\sum X_i^2$ 出现，故 $(\sum X_i,\sum X_i^2)$ 充分；$U(0,\theta)$ 的指示函数 $\prod_i 1\{0\le x_i\le\theta\}$ 只通过 $\max X_i$ 依赖 $\theta$，故 $\max X_i$ 充分。

反过来，当 $\theta$ 同时藏在支撑与形状里（如 $U(\theta,\theta+1)$），分解会要求把支撑的两个端点都留下，这是顺序统计量频繁出任充分统计量的原因。

## 3. 最小充分统计量与完备性

充分统计量不唯一：整个样本 $X$ 总是充分的（取 $h\equiv1$、$g=f$）；但在 $U(0,\theta)$ 里 $\bar X$ 并不充分（极大值才是），可见「压得多」与「压得对」不是一回事。它们携带的信息一样多，压缩程度却差得远，于是要挑压得最狠的那一个。

!!! abstract "定义 3.1（最小充分统计量）"
    若 $T$ 充分，且对任何充分统计量 $T'$ 都存在函数 $r$ 使 $T=r(T')$（即 $T$ 总能由 $T'$ 算出），则称 $T$ 是**最小充分统计量**（minimal sufficient statistic）。

「$T$ 由 $T'$ 算出」是压缩程度的精确说法：$T'$ 能恢复的量 $T$ 都能算出，而 $T$ 的取值更少、信息量却与 $T'$ 相同。

!!! abstract "定理 3.1（似然比判据）"
    设 $T$ 充分。若对任意两点 $x,y$，比值 $f(x;\theta)/f(y;\theta)$ 与 $\theta$ 无关总能推出 $T(x)=T(y)$，则 $T$ 最小充分。

常用结论：$N(\mu,\sigma^2)$ 的最小充分统计量是 $(\bar X,S^2)$；$U(\theta,\theta+1)$ 的是 $(X_{(1)},X_{(n)})$——支撑的两个端点都必须记住，少一个就不是充分统计量。

!!! abstract "定义 3.2（完备统计量）"
    若对任何函数 $\varphi$，$\mathbb E_\theta\varphi(T)=0$ 对一切 $\theta$ 成立都蕴含 $P_\theta\big(\varphi(T)=0\big)=1$ 对一切 $\theta$ 成立，则称 $T$ 是**完备**（complete）的。

完备性排除「$\varphi(T)$ 处处期望为零却不为零」的情形，它是估计量唯一性的锁：下一节判 UMVUE 全靠它。另一个用处是独立性——完备充分统计量与不含参数信息的统计量互不干扰。

!!! abstract "定理 3.2（Basu 定理）"
    若 $T$ 是完备充分统计量，$S$ 是辅助统计量（其分布不依赖 $\theta$），则 $T$ 与 $S$ 独立。

Basu 定理的用途是把独立性从计算里救出来：正态样本中 $\bar X$ 与 $S^2$ 独立——取 $T=\bar X$（$\sigma^2$ 已知时它是 $\mu$ 的完备充分统计量）、$S=S^2$（其分布不含 $\mu$），套 Basu 定理即可。

还有一条只用充分性的工具：若 $T$ 充分，则 $\mathbb E[\hat\theta\mid T]$ 无偏（当 $\hat\theta$ 无偏时）且 $\operatorname{Var}\mathbb E[\hat\theta\mid T]\le\operatorname{Var}\hat\theta$。所以最优无偏估计只需在 $T$ 的函数里找，样本其余部分一律可以扔掉。

## 4. 指数族

有一族分布把上两节的好处一次性打包：充分统计量的形式自动出现，而且它既完备又最小。

!!! abstract "定义 4.1（指数族）"
    若联合密度可写成
    
    $$f(x;\theta)=h(x)\,c(\theta)\exp\left(\sum_{i=1}^{k}w_i(\theta)\,t_i(x)\right),$$
    
    则称 $\{f(\cdot;\theta)\}$ 是**指数族**（exponential family），$T=(t_1(X),\dots,t_k(X))$ 称为**自然充分统计量**（natural sufficient statistic）。

!!! abstract "定理 4.1（指数族的充分完备性）"
    若 $w(\theta)=(w_1,\dots,w_k)$ 的像集含 $\mathbb R^k$ 中的开集，且 $t_1,\dots,t_k$ 线性无关，则 $T=(t_1(X),\dots,t_k(X))$ 是完备的最小充分统计量。

三个例子的写法：$\text{Bernoulli}(p)$ 取 $w(p)=\log\frac{p}{1-p}$、$t(x)=x$，自然统计量为 $\sum X_i$；$\text{Poisson}(\lambda)$ 取 $w=\log\lambda$、$t=x$，也是 $\sum X_i$；$N(\mu,\sigma^2)$ 取 $w=(\mu/\sigma^2,-1/(2\sigma^2))$、$t=(x,x^2)$，自然统计量为 $(\sum X_i,\sum X_i^2)$。$U(0,\theta)$ 不属于指数族——它的支撑随 $\theta$ 移动，这正预告了下一节的麻烦。

条件「$w$ 的像集含开集」不能省：若自然参数被约束在低维曲面上（曲线指数族），统计量仍然充分，却可能不再完备。

## 5. Fisher 信息与 Cramér–Rao 下界

无偏估计的方差有没有底？对数似然对 $\theta$ 越敏感，数据越能分辨参数，方差就该越小。把「敏感程度」量化为 Fisher 信息，就能把这句话变成一个不等式。

!!! abstract "定义 5.1（Fisher 信息）"
    在正则条件 (C1)(C2) 下，$S(\theta;X)=\partial_\theta\log f(X;\theta)$ 称为**得分函数**（score function），
    
    $$I(\theta)=\mathbb E_\theta\big[S(\theta;X)^2\big]=-\mathbb E_\theta\big[\partial_\theta^2\log f(X;\theta)\big]$$
    
    称为**Fisher 信息**（Fisher information）；独立同分布样本的信息按观测相加，$I_n(\theta)=nI(\theta)$。

两个表达式相等靠的正是 (C2) 的换序；后者免去平方，计算上通常更省事。

正则条件在此固定下来：(C1) 支撑 $\{x:f(x;\theta)>0\}$ 与 $\theta$ 无关；(C2) $f(x;\theta)$ 关于 $\theta$ 可微且可在积分号下求导；(C3) $0<I_n(\theta)<\infty$。这三条都不成立时，下面的下界可以完全不适用。

失败的典型：$U(0,\theta)$ 打破 (C1)；若分布族根本不随 $\theta$ 变化，信息为零，下界退化成 $+\infty$，等于没有约束。

!!! abstract "定理 5.1（Cramér–Rao 下界）"
    在 (C1)–(C3) 下，若统计量 $T$ 满足 $\mathbb E_\theta T=\psi(\theta)$ 且 $\psi$ 可微，则
    
    $$\operatorname{Var}_\theta T\ \ge\ \frac{\big[\psi'(\theta)\big]^2}{nI(\theta)};$$
    
    特别地，$T$ 是 $\theta$ 的无偏估计时 $\operatorname{Var}_\theta T\ge 1/\big(nI(\theta)\big)$。

??? note "证明"
    **要证**：$\operatorname{Var}_\theta T\ge[\psi'(\theta)]^2/\big(nI(\theta)\big)$。
    
    **已知**：(C1) 使求导范围不随 $\theta$ 变化，(C2) 使 $\frac{d}{d\theta}\mathbb E_\theta\varphi(X)=\mathbb E_\theta\big[\varphi(X)S(\theta;X)\big]$ 对 $\varphi\equiv1$ 与 $\varphi=T$ 都成立；(C3) 保证 $I_n(\theta)>0$ 可作除数。
    
    **第一步（得分期望为零，故其方差就是信息）**：对 $\varphi\equiv1$ 用上面的求导公式，$0=\frac{d}{d\theta}\int f=\mathbb E_\theta S$，于是 $\operatorname{Var}_\theta S=I_n(\theta)$。这一步是后面能用协方差说话的关键。
    
    **第二步（协方差等于参数的导数）**：对 $\varphi=T$，$\psi'(\theta)=\frac{d}{d\theta}\mathbb E_\theta T=\mathbb E_\theta[TS]$；再由第一步 $\mathbb E_\theta S=0$，得 $\psi'(\theta)=\operatorname{Cov}_\theta(T,S)$。
    
    **第三步（Cauchy–Schwarz）**：$\big[\operatorname{Cov}(T,S)\big]^2\le\operatorname{Var}T\cdot\operatorname{Var}S$，代入前两步即 $[\psi'(\theta)]^2\le\operatorname{Var}_\theta T\cdot nI(\theta)$；两边除以 $nI(\theta)>0$ 即得所求。
    
    **结论**：$\operatorname{Var}_\theta T\ge[\psi'(\theta)]^2/\big(nI(\theta)\big)$。$\square$

证明还顺带给出等号条件：第三步的 Cauchy–Schwarz 取等，当且仅当 $S(\theta;X)=a(\theta)\big[T(X)-\psi(\theta)\big]$ 几乎必然——得分与估计量完全线性相关。这一条是下一节判别有效性的全部内容。

反过来读也成立：若得分永远写不成 $T$ 的线性函数，则一切无偏估计都严格高于下界，此时下界只说明「没人达到过」，并不排除别处有更好的估计。

## 6. 有效估计与 UMVUE 的判定

下界只是一条参照线：达到它的估计最好叫「有效」；达不到时要问「全体无偏估计里究竟谁方差最小」，这需要完备充分统计量出面。

!!! abstract "定义 6.1（有效估计与效率）"
    若 $T$ 是 $\theta$ 的无偏估计且 $\operatorname{Var}_\theta T=1/\big(nI(\theta)\big)$，称 $T$ 为**有效估计**（efficient estimator）；一般地 $e(T)=\dfrac{1/(nI(\theta))}{\operatorname{Var}_\theta T}\le1$ 称为**效率**（efficiency）。

效率只对无偏估计有定义；估计有偏时要先把偏差换成均方误差再比较。

!!! abstract "定理 6.1（有效性的判别）"
    正则族中，无偏估计 $T$ 有效，当且仅当存在函数 $a(\theta)$ 使
    
    $$\partial_\theta\log L(\theta;x)=a(\theta)\big[T(x)-\theta\big]$$
    
    对几乎一切 $x$ 成立；此时必有 $a(\theta)=nI(\theta)$。

它正是上节等号条件的翻译：由 $\partial_\theta\log L=a(\theta)(T-\theta)$ 取方差得 $nI(\theta)=a^2\operatorname{Var}T$，再与 $\operatorname{Cov}(T,\partial_\theta\log L)=1$ 对照，解出 $a=nI$ 与 $\operatorname{Var}T=1/(nI)$。

!!! abstract "定理 6.2（Lehmann–Scheffé）"
    若 $T$ 是完备充分统计量，$h(T)$ 是 $\tau(\theta)$ 的无偏估计，则 $h(T)$ 是 $\tau(\theta)$ 的**唯一 UMVUE**（一致最小方差无偏估计，uniformly minimum variance unbiased estimator）。

??? note "证明"
    **要证**：任何无偏估计 $U$ 都满足 $\operatorname{Var}_\theta h(T)\le\operatorname{Var}_\theta U$，且取等的必为 $h(T)$。
    
    **已知**：$T$ 完备且充分；$\mathbb E_\theta h(T)=\tau(\theta)=\mathbb E_\theta U$ 对一切 $\theta$ 成立；条件期望的定义与全方差公式 $\operatorname{Var}U=\mathbb E\operatorname{Var}(U\mid T)+\operatorname{Var}\mathbb E[U\mid T]$。
    
    **第一步（条件化不掉无偏性、只会降方差）**：令 $W=\mathbb E[U\mid T]$。$T$ 充分使 $W$ 是 $T$ 的函数且不含 $\theta$；条件期望保期望，故 $\mathbb E_\theta W=\tau(\theta)$；全方差公式右端第一项非负，故 $\operatorname{Var}U\ge\operatorname{Var}W$。
    
    **第二步（完备性把 $W$ 钉成 $h(T)$）**：$\mathbb E_\theta[h(T)-W]=0$ 对一切 $\theta$ 成立，而 $h(T)-W$ 是 $T$ 的函数，由 $T$ 完备得 $h(T)=W$ 几乎必然。代回第一步即 $\operatorname{Var}U\ge\operatorname{Var}h(T)$。
    
    **第三步（唯一性）**：若某个无偏估计 $U$ 也达到该方差，则全方差公式必须取等，于是 $\mathbb E\operatorname{Var}(U\mid T)=0$，即 $U=W=h(T)$ 几乎必然。
    
    **结论**：$h(T)$ 是 $\tau(\theta)$ 的唯一 UMVUE。$\square$

判 UMVUE 的三步口诀：用因子分解或指数族找出完备充分统计量 $T$；在 $T$ 的函数里找一个无偏的；Lehmann–Scheffé 收工。Cramér–Rao 下界只用来判断「是否有效」，达不到下界不等于没有更好的估计——例 2.1 的均匀分布就是反例。

## 例题

!!! example "例 1.1（Bernoulli 参数：三条判据互相印证）"
    $X_1,\dots,X_n$ 独立同分布 $\text{Bernoulli}(p)$，$0<p<1$。说明 $\sum X_i$ 充分完备，并判定 $\bar X$ 是否为有效估计。

??? note "解答"
    分解：$f(x;p)=p^{\sum x_i}(1-p)^{n-\sum x_i}=\big[p^{t}(1-p)^{n-t}\big]_{t=\sum x_i}\cdot1$，故 $T=\sum X_i$ 充分；它是指数族，$w(p)=\log\frac{p}{1-p}$ 的像集为 $\mathbb R$，故由定理 4.1 完备且最小充分。
    
    信息：单观测的对数密度为 $x\log\frac{p}{1-p}+\log(1-p)$，得分 $S=\frac{X_1-p}{p(1-p)}$，故
    
    $$I(p)=\frac{\operatorname{Var}X_1}{p^2(1-p)^2}=\frac{p(1-p)}{p^2(1-p)^2}=\frac{1}{p(1-p)}.$$
    
    下界 $1/\big(nI(p)\big)=p(1-p)/n=\operatorname{Var}\bar X$，故 $\bar X$ 有效；由定理 6.2 它还是 $p$ 的唯一 UMVUE。定理 6.1 也对得上：$\partial_p\log L=\frac{n(\bar X-p)}{p(1-p)}=\frac{n}{p(1-p)}(\bar X-p)$，系数 $a(p)=nI(p)$。

!!! example "例 2.1（$U(0,\theta)$：下界不适用，估计反而更快）"
    $X_1,\dots,X_n$ 独立同分布 $U(0,\theta)$，$\theta>0$。求最小充分统计量与 $\theta$ 的无偏估计，并说明 Cramér–Rao 下界为何不适用。

??? note "解答"
    支撑 $(0,\theta)$ 随 $\theta$ 移动，(C1) 不成立：对 $\theta$ 求导不能移入积分号，$I(\theta)$ 的定义本身失效，下界无从谈起。
    
    分解：$f(x;\theta)=\theta^{-n}\prod_i 1\{0\le x_i\le\theta\}=\theta^{-n}1\{x_{(n)}\le\theta\}1\{x_{(1)}\ge0\}$，故 $T=X_{(n)}$ 充分；似然比判据说明它还是最小充分的。$T$ 的密度为 $f_T(t)=nt^{n-1}/\theta^n$，$\mathbb E T=\frac{n}{n+1}\theta$，故 $\hat\theta=\frac{n+1}{n}T$ 无偏，$\operatorname{Var}\hat\theta=\frac{\theta^2}{n(n+2)}$。
    
    与矩估计 $2\bar X$ 比：$\operatorname{Var}(2\bar X)=\theta^2/(3n)$，而 $\frac{1}{n(n+2)}<\frac{1}{3n}$。把样本压成极大值比压成均值更值钱——这正是「下界只在正则族内成立」的注脚。

!!! example "例 3.1（正态均值：有效估计的标准模板）"
    $X_1,\dots,X_n$ 独立同分布 $N(\mu,\sigma^2)$，$\sigma^2$ 已知。求 $\mu$ 的 Fisher 信息与 Cramér–Rao 下界，并判定 $\bar X$。

??? note "解答"
    $\log f(x;\mu)=-\frac{(x-\mu)^2}{2\sigma^2}-\log(\sqrt{2\pi}\sigma)$，$\partial_\mu\log f=\frac{x-\mu}{\sigma^2}$，故 $I(\mu)=\frac{1}{\sigma^4}\operatorname{Var}X_1=\frac{1}{\sigma^2}$，下界为 $\sigma^2/n=\operatorname{Var}\bar X$。
    
    定理 6.1 的等号条件也满足：$\partial_\mu\log L=\frac{n(\bar X-\mu)}{\sigma^2}=a(\mu)(\bar X-\mu)$，$a(\mu)=n/\sigma^2=nI(\mu)$。故 $\bar X$ 有效，且作为完备充分统计量 $\sum X_i$ 的函数，由定理 6.2 它是唯一 UMVUE。

## 习题

1. $X_1,\dots,X_n$ 独立同分布 $\text{Poisson}(\lambda)$。求最小充分统计量，并判断 $\bar X$ 是否有效（提示：$I(\lambda)=1/\lambda$）。
2. 证明 $U(0,\theta)$ 的极大值 $T=X_{(n)}$ 是完备统计量。
3. 设 $X_1,\dots,X_n$ 独立同分布 $U(\theta,\theta+1)$。用因子分解定理证明 $(X_{(1)},X_{(n)})$ 充分，并说明该族不是指数族。

??? note "习题答案"
    1. $f(x;\lambda)=\lambda^{\sum x_i}e^{-n\lambda}/\prod_i x_i!$，取 $g(t;\lambda)=\lambda^{t}e^{-n\lambda}$、$h(x)=1/\prod_i x_i!$ 得 $T=\sum X_i$ 充分；$w(\lambda)=\log\lambda$ 的像集为 $\mathbb R$，故完备最小充分。$\partial_\lambda\log L=\frac{T-n\lambda}{\lambda}$，$I(\lambda)=1/\lambda$，下界 $\lambda/n=\operatorname{Var}\bar X$，故 $\bar X$ 有效且是唯一 UMVUE。
    
    2. 设 $\mathbb E_\theta\varphi(T)=0$ 对一切 $\theta>0$ 成立，即 $\int_0^\theta\varphi(t)\,nt^{n-1}\theta^{-n}\,\mathrm{d}t=0$。乘以 $\theta^n/n$ 得 $\int_0^\theta\varphi(t)t^{n-1}\,\mathrm{d}t=0$；被积函数连续，对 $\theta$ 求导得 $\varphi(\theta)\theta^{n-1}=0$，故 $\varphi=0$ 于 $(0,\infty)$，$T$ 完备。
    
    3. 联合密度的指示函数为 $\prod_i1\{\theta\le x_i\le\theta+1\}=1\{\theta\le x_{(1)},x_{(n)}\le\theta+1\}$，它只通过 $(x_{(1)},x_{(n)})$ 依赖 $\theta$，取 $h\equiv1$ 即得分解，故 $(X_{(1)},X_{(n)})$ 充分。但该族支撑是随 $\theta$ 平移的定长区间，不可能写成 $h(x)c(\theta)\exp(\sum_i w_i(\theta)t_i(x))$ 的形式（后者支撑固定），故不是指数族。

## 相关页面

- [统计推断](../probability/statistical-inference.md)：样本、点估计与估计的评价。
- [概率论基础](../probability/foundations.md)：分布、条件分布、期望与方差。
- [母函数、特征函数与极限定理](../probability/generating-functions.md)：估计量的渐近正态性从何而来。
- [蒙特卡罗方法](../../ml/monte-carlo.md)：不靠下界、直接用抽样评估估计量。