# 数据简化原理（充分性、极小充分、辅助统计量、完备性与指数族）

样本 $X_1,\dots,X_n$ 是一长列观测。若只保留某个统计量 $T(X)$，就把所有满足 $T(x)=t$ 的样本点视作等价，这是样本空间上的一个划分。数据简化要回答：哪些划分不丢失关于未知参数 $\theta$ 的信息？本页依次讨论充分统计量、因子分解定理、极小充分性、辅助统计量、完备性与 Basu 定理，并说明指数族如何把这些性质打包；最后交代似然原理与同变性原理。

!!! tip "前置与后续"
    前置：样本、统计量与条件期望的语言见[统计推断](../probability/statistical-inference.md)，条件分布与条件期望的运算见[概率论基础](../probability/foundations.md)。
    后续：用似然函数求估计见[极大似然估计](estimation-mle.md)；估计的渐近性质见[大样本理论](asymptotic-theory.md)。

## 1. 数据简化与充分统计量

统计量 $T(X)$ 把样本空间 $\mathcal X$ 划分成 $A_t=\{x:T(x)=t\}$。若只观测 $T(x)$，同一 $A_t$ 内的样本点无法区分。我们希望这种不可区分性只发生在与 $\theta$ 无关的差异上。

!!! abstract "定义 1.1（充分统计量）"
    设样本 $X=(X_1,\dots,X_n)$ 的联合密度（离散时为概率函数）为 $f(x\mid\theta)$。若对每个满足 $P_\theta(T=t)>0$ 的 $t$，条件分布 $P_\theta(X\in A\mid T=t)$ 与 $\theta$ 无关，则称 $T(X)$ 是 $\theta$ 的**充分统计量**（sufficient statistic）。

条件的含义是：知道 $T=t$ 后，再补充完整样本也不会改变对 $\theta$ 的看法。充分性是对整族分布说的；换一个参数化或只看族的一个子集，同一统计量可能不再充分。

!!! abstract "定理 1.1（比值判据）"
    设 $q(t\mid\theta)$ 是 $T(X)$ 的密度或概率函数。若对每个样本点 $x$，比值 $f(x\mid\theta)/q(T(x)\mid\theta)$ 都是 $\theta$ 的常函数，则 $T(X)$ 是 $\theta$ 的充分统计量；离散情形下这也是必要条件。

??? note "证明"
    **要证**：若比值与 $\theta$ 无关，则 $T$ 充分。

    **已知**：离散情形，$q(t\mid\theta)>0$，且 $\{X=x\}\subset\{T(X)=T(x)\}$。

    **第一步（条件概率写成比值）**：对 $T(x)=t$，条件概率公式给出

    $$P_\theta(X=x\mid T=t)=\frac{P_\theta(X=x,T=t)}{P_\theta(T=t)}=\frac{f(x\mid\theta)}{q(t\mid\theta)},$$

    右端与 $\theta$ 无关。对 $T(x)\neq t$，条件概率恒为 $0$。

    **第二步（从定义读出充分性）**：充分性要求所有 $t$ 下的条件概率都与 $\theta$ 无关。$T(x)\neq t$ 时的 $0$ 自动满足；非零情形由第一步的比值保证。

    **结论**：$T$ 充分。$\square$

在 Bernoulli 族里，给定 $T=\sum X_i=t$，样本在 $\binom n t$ 个恰有 $t$ 个 $1$ 的序列上均匀分布，每个序列的条件概率都是 $1/\binom n t$；正态族中 $\sigma^2$ 已知时，条件于 $\bar X=t$ 的剩余变异只经由 $S^2$ 出现，而 $S^2$ 的分布不含 $\mu$。

## 2. 因子分解定理与指数族

直接用定义验证充分性，要先猜 $T$、再求 $T$ 的分布并算比值。因子分解定理把这一步换成一次代数拆解：看 $\theta$ 从密度的哪个因子进入。

!!! abstract "定理 2.1（因子分解定理）"
    统计量 $T(X)$ 是 $\theta$ 的充分统计量，当且仅当存在函数 $g(t\mid\theta)$ 与 $h(x)$，使对一切 $x$ 与 $\theta$ 都有

    $$f(x\mid\theta)=g(T(x)\mid\theta)\,h(x).$$

??? note "证明"
    **要证**：充分性等价于存在上述分解。

    **已知**：离散情形，$f(x\mid\theta)=P_\theta(X=x)$；样本取值至多可数。

    **第一步（充分推出分解）**：取 $g(t\mid\theta)=P_\theta(T=t)$，$h(x)=P(X=x\mid T=T(x))$。因为 $T$ 充分，$h$ 不含 $\theta$；乘法公式给出

    $$f(x\mid\theta)=P_\theta(X=x,T=T(x))=g(T(x)\mid\theta)h(x).$$

    **第二步（分解推出充分）**：设 $f=g\,h$。令 $q(t\mid\theta)$ 为 $T$ 的概率函数，则

    $$q(t\mid\theta)=\sum_{T(y)=t}g(t\mid\theta)h(y)=g(t\mid\theta)\sum_{T(y)=t}h(y).$$

    于是 $f(x\mid\theta)/q(T(x)\mid\theta)=h(x)/\sum_{T(y)=T(x)}h(y)$，与 $\theta$ 无关，由定理 1.1 得 $T$ 充分。

    **结论**：分解即充分。$\square$

若支撑 $\{x:f(x\mid\theta)>0\}$ 随 $\theta$ 变化，等式仍须对所有 $x$、$\theta$ 成立：$f=0$ 处必须有 $g(T(x)\mid\theta)h(x)=0$。这一点在边界含参数时是找充分统计量的关键。

指数族让这个过程自动化：$\theta$ 与 $x$ 被分离为两个因子，$\theta$ 只通过少数几个函数 $t_i(x)$ 进入。

!!! abstract "定义 2.1（指数族）"
    若 $f(x\mid\theta)=h(x)\,c(\theta)\exp\left(\sum_{i=1}^k w_i(\theta)t_i(x)\right)$，则称该分布族为**指数族**，$t_1,\dots,t_k$ 为它的**自然统计量函数**。

!!! abstract "定理 2.2（指数族的充分统计量）"
    设 $X_1,\dots,X_n$ 独立同分布，单观测密度为上述指数族，则

    $$T(X)=\left(\sum_{j=1}^n t_1(X_j),\dots,\sum_{j=1}^n t_k(X_j)\right)$$

    是 $\theta$ 的充分统计量。

把 $n$ 个观测的乘积展开，与 $\theta$ 有关的部分只通过各 $t_i(X_j)$ 的和依赖样本，与 $\theta$ 无关的部分并入 $h$，再套用因子分解定理即可。常见例：Bernoulli$(p)$ 取 $w(p)=\log\frac{p}{1-p}$、$t(x)=x$，得 $T=\sum X_i$；Poisson$(\lambda)$ 取 $w=\log\lambda$、$t(x)=x$；$N(\mu,\sigma^2)$ 取 $w=(\mu/\sigma^2,-1/(2\sigma^2))$、$t=(x,x^2)$，得 $T=(\sum X_i,\sum X_i^2)$，它与 $(\bar X,S^2)$ 一一对应；$U(0,\theta)$ 的支撑随 $\theta$ 移动，不属于指数族。

## 3. 极小充分统计量

样本 $X$ 本身总是充分的；充分统计量在一一映射下的象仍是充分的。因此充分统计量很多，问题变成：在保留全部 $\theta$ 信息的前提下，哪一个划分最粗？

!!! abstract "定义 3.1（极小充分统计量）"
    若 $T(X)$ 充分，并且对任意充分统计量 $T'(X)$，$T$ 都是 $T'$ 的函数（即 $T'(x)=T'(y)$ 必有 $T(x)=T(y)$），则称 $T(X)$ 为**极小充分统计量**（minimal sufficient statistic）。它对应的划分是所有充分统计量划分中最粗的一个。

!!! abstract "定理 3.1（似然比判据）"
    设 $f(x\mid\theta)>0$ 对一切 $x,\theta$ 成立。若对任意样本点 $x,y$，比值 $f(x\mid\theta)/f(y\mid\theta)$ 与 $\theta$ 无关当且仅当 $T(x)=T(y)$，则 $T(X)$ 是极小充分统计量。

??? note "证明"
    **要证**：满足条件的 $T$ 既充分，又比任何充分统计量更粗。

    **已知**：$f(x\mid\theta)>0$；对任意 $x,y$，$f(x\mid\theta)/f(y\mid\theta)$ 不依赖 $\theta$ 当且仅当 $T(x)=T(y)$。

    **第一步（充分性）**：令 $\mathcal T$ 为 $T$ 的取值集，对每个 $t\in\mathcal T$ 取 $x_t\in A_t=\{x:T(x)=t\}$。定义

    $$g(t\mid\theta)=f(x_t\mid\theta),\qquad h(x)=\frac{f(x\mid\theta)}{f(x_{T(x)}\mid\theta)}.$$

    由条件，$h(x)$ 与 $\theta$ 无关，且 $f(x\mid\theta)=g(T(x)\mid\theta)h(x)$，故由定理 2.1，$T$ 充分。

    **第二步（极小的含义）**：设 $T'$ 是任一充分统计量，由定理 2.1 有 $f(x\mid\theta)=g'(T'(x)\mid\theta)h'(x)$。若 $T'(x)=T'(y)$，则 $f(x\mid\theta)/f(y\mid\theta)=h'(x)/h'(y)$ 与 $\theta$ 无关。由假设 $T(x)=T(y)$，故 $T$ 是 $T'$ 的函数。

    **结论**：$T$ 充分且极小。$\square$

判据用熟之后，找极小充分统计量等于找“似然比相同”的等价类。正态样本（$\mu,\sigma^2$ 均未知）的比值只通过 $(\bar x,s_x^2)$ 依赖样本，故 $(\bar X,S^2)$ 极小充分；$U(\theta,\theta+1)$ 的支撑为 $\theta<x_{(1)}\le x_{(n)}<\theta+1$，比值与 $\theta$ 无关当且仅当 $(x_{(1)},x_{(n)})=(y_{(1)},y_{(n)})$，故 $(X_{(1)},X_{(n)})$ 极小充分，维数大于参数维数 $1$。极小充分统计量不唯一，但彼此只差一个一一映射。

## 4. 辅助统计量

充分统计量保留关于 $\theta$ 的全部信息；另一类统计量走向反面，其分布完全不含 $\theta$。

!!! abstract "定义 4.1（辅助统计量）"
    若统计量 $S(X)$ 的分布与 $\theta$ 无关，则称 $S(X)$ 为**辅助统计量**（ancillary statistic）。

辅助统计量本身不携带 $\theta$ 的信息，但它刻画了样本点处随机性的规模。位置族与尺度族里，这种规模常由极差或比值给出：

- 位置族 $F(x-\theta)$：$X_i=Z_i+\theta$，故极差 $R=X_{(n)}-X_{(1)}$ 的分布与 $\theta$ 无关；具体地，$U(\theta,\theta+1)$ 样本的 $R$ 服从 $\mathrm{Beta}(n-1,2)$，密度为 $n(n-1)r^{n-2}(1-r)$，$0<r<1$。
- 尺度族 $F(x/\sigma)$：$X_i=\sigma Z_i$，故 $(X_1/X_n,\dots,X_{n-1}/X_n)$ 的分布与 $\sigma$ 无关，其任意函数的分布也与 $\sigma$ 无关。

辅助统计量单独没有参数信息，与其他统计量联合时却可能“定位”参数。设 $X_1,X_2$ 独立取自 $P_\theta(X=\theta)=P_\theta(X=\theta+1)=P_\theta(X=\theta+2)=1/3$。这时 $(R=X_{(2)}-X_{(1)},M=(X_{(1)}+X_{(2)})/2)$ 极小充分，$R$ 是辅助统计量。只看 $M=m$ 时，$\theta$ 可能是 $m,m-1,m-2$；若进一步知道 $R=2$，则 $X_{(1)}=m-1$、$X_{(2)}=m+1$，于是 $\theta=m-1$ 唯一确定。另一方面，极小充分统计量未必与辅助统计量独立：上例的 $(R,M)$ 本身含 $R$，可见辅助统计量可以是极小充分统计量的组成部分。

## 5. 完全统计量与 Basu 定理

完备性排除一种退化：某个 $T$ 的函数在每个 $\theta$ 下期望都为零，函数本身却不为零。它把“期望为零”升级为“几乎处处为零”，这是估计量唯一性和独立性的来源。

!!! abstract "定义 5.1（完备统计量）"
    设 $T(X)$ 的分布为 $f(t\mid\theta)$。若对任意函数 $g$，由 $\mathbb E_\theta g(T)=0$ 对一切 $\theta$ 成立可推出 $P_\theta(g(T)=0)=1$ 对一切 $\theta$ 成立，则称分布族 $\{f(t\mid\theta)\}$ **完全**，$T(X)$ 称为**完备统计量**（complete statistic）。

完备性是对一整族分布而言。单个 $N(0,1)$ 总体取 $g(x)=x$ 时 $\mathbb E g(X)=0$，但 $P(g(X)=0)=0$，所以它不完备；而正态位置族 $N(\theta,1)$ 若 $\mathbb E_\theta g(X)=0$ 对一切 $\theta$ 成立，$g$ 只能是零函数。二项族也一样：把 $\mathbb E_p g(T)$ 写成 $r=p/(1-p)$ 的多项式，系数全为零即得 $g\equiv0$。

!!! abstract "定理 5.1（Basu 定理）"
    若 $T(X)$ 是完备充分统计量，$S(X)$ 是辅助统计量，则 $T(X)$ 与 $S(X)$ 独立。（这里不需要“极小”这一条。）

??? note "证明"
    **要证**：$P(S=s\mid T=t)=P(S=s)$ 对一切 $t$ 成立。

    **已知**：$T$ 充分且完备；$S$ 的分布与 $\theta$ 无关；在此只证离散情形。

    **第一步（构造零期望函数）**：因为 $T$ 充分，条件概率 $P(S=s\mid T=t)$ 与 $\theta$ 无关；因为 $S$ 辅助，$P(S=s)$ 也与 $\theta$ 无关。令

    $$g(t)=P(S=s\mid T=t)-P(S=s).$$

    全概率公式给出

    $$P(S=s)=\sum_t P(S=s\mid T=t)P_\theta(T=t)=\sum_t P(S=s)P_\theta(T=t),$$

    故 $\mathbb E_\theta g(T)=\sum_t g(t)P_\theta(T=t)=0$ 对一切 $\theta$ 成立。

    **第二步（完备性收口）**：由 $T$ 完备得 $g(t)=0$ 对 $T$ 的一切可能取值成立，即条件概率等于边缘概率，故 $T$ 与 $S$ 独立。

    **结论**：$T\perp S$。$\square$

!!! abstract "定理 5.2（指数族的完备性）"
    设 $X_1,\dots,X_n$ 来自指数族 $f(x\mid\theta)=h(x)c(\theta)\exp(\sum_{j=1}^k w_j(\theta)t_j(x))$，其中 $\theta=(\theta_1,\dots,\theta_k)$。若参数空间 $\Theta$ 包含 $\mathbb R^k$ 中的开集，则

    $$T(X)=\left(\sum_{i=1}^n t_1(X_i),\dots,\sum_{i=1}^n t_k(X_i)\right)$$

    是完备统计量。

开集条件不能省：$N(\theta,\theta^2)$ 的参数空间是 $\mathbb R^2$ 中的抛物线。此时 $T=(\sum X_i,\sum X_i^2)$ 虽然充分，却不完备；取 $g(T)=\sum X_i^2-\frac{2}{n+1}(\sum X_i)^2$，则 $\mathbb E_\theta g(T)=0$ 对一切 $\theta$ 成立，而 $g(T)\not\equiv0$。这类参数空间为低维曲线的指数族称为曲指数族。

!!! abstract "定理 5.3（完备统计量必极小）"
    若极小充分统计量存在，则任意完备统计量都是极小充分统计量。

这条定理说明：Basu 定理中省去“极小”是合法的，因为完备性已经把它推成了极小充分。定理 5.2 加上定理 2.2，正态样本中 $\bar X$（$\sigma^2$ 已知）与 $S^2$（位置族辅助统计量）的独立性就由 Basu 定理由一句话得到，无需联合密度计算。

## 6. 似然原理与同变性原理

充分性把推断压缩到 $T(x)$；似然原理则说，可以压缩到整条似然函数 $L(\theta\mid x)$。两者都规定哪些样本点给出相同的推断，区别是一个看统计量的值，一个看函数形状。

!!! abstract "定义 6.1（似然函数）"
    观测到样本 $X=x$ 后，称 $\theta$ 的函数 $L(\theta\mid x)=f(x\mid\theta)$ 为**似然函数**（likelihood function）。它与密度函数不同：密度把 $x$ 当变量，似然把 $x$ 固定、让 $\theta$ 变化。

!!! abstract "命题 6.1（似然原理）"
    若存在只与 $x,y$ 有关而和 $\theta$ 无关的常数 $C(x,y)>0$，使 $L(\theta\mid x)=C(x,y)L(\theta\mid y)$ 对一切 $\theta$ 成立，则由 $x$ 和由 $y$ 出发关于 $\theta$ 的推断完全相同。

!!! abstract "定理 6.1（Birnbaum 定理）"
    形式化的似然原理与“形式化充分性原理 + 条件原理”等价。

??? note "证明"
    **要证**：由形式充分性原理与条件原理推出形式似然原理；反向也成立。

    **已知**：$L_2(\theta\mid x_2^*)=C L_1(\theta\mid x_1^*)$，$C$ 不依赖 $\theta$；混合试验 $E^*$ 满足 $f^*((j,x_j)\mid\theta)=\frac12 f_j(x_j\mid\theta)$。

    **第一步（混合试验里造充分统计量）**：令

    $$T(j,x_j)=\begin{cases}(1,x_1^*),& (j,x_j)=(1,x_1^*)\text{ 或 }(2,x_2^*),\\ (j,x_j),&\text{否则}.\end{cases}$$

    取 $g((j,x_j)\mid\theta)=f^*((j,x_j)\mid\theta)$，并令 $h$ 在 $(2,x_2^*)$ 处取 $C$、其余处取 $1$。比例条件保证 $f^*((j,x_j)\mid\theta)=g(T(j,x_j)\mid\theta)h(j,x_j)$，故 $T$ 在 $E^*$ 中充分。

    **第二步（用两条原理连接）**：$T(1,x_1^*)=T(2,x_2^*)$，形式充分性原理给出 $\mathrm{Ev}(E^*,(1,x_1^*))=\mathrm{Ev}(E^*,(2,x_2^*))$；条件原理又给出 $\mathrm{Ev}(E^*,(j,x_j))=\mathrm{Ev}(E_j,x_j)$。合并即 $\mathrm{Ev}(E_1,x_1^*)=\mathrm{Ev}(E_2,x_2^*)$，即形式似然原理。

    **第三步（反向）**：$L^*(\theta\mid(j,x_j))=\frac12 f_j(x_j\mid\theta)\propto L_j(\theta\mid x_j)$，故形式似然原理推出条件原理；若 $T(x)=T(y)$ 且 $T$ 充分，则 $f(x\mid\theta)=g(T(x)\mid\theta)h(x)$ 与 $f(y\mid\theta)$ 成比例，故形式似然原理推出形式充分性原理。

    **结论**：两条原理合起来等价于形式似然原理。$\square$

即使用不同试验方案（例如二项试验与负二项试验）碰巧得到成比例的似然，形式似然原理也要求它们导出相同的推断。反过来，许多常见做法（如基于残差的模型检查）不被充分性原理涵盖，正是“模型依赖”的代价。

同变性原理走另一条路：允许 $T(x)\neq T(y)$ 时推断不同，但要求它们通过测量尺度变换联系起来。它包括**度量同变**（按不同单位记录同一数据得到相同推断）与**形式不变**（形式结构相同的推断问题使用同一推断程序）。样本空间上的一族变换 $G$ 若满足逆、复合、单位元三条性质，称为**变换群**；若对每个 $\theta$ 和 $g\in G$ 都存在唯一的 $\theta'$，使 $X\sim f(x\mid\theta)$ 蕴含 $g(X)\sim f(y\mid\theta')$，则称分布族在 $G$ 下不变。

## 例题

!!! example "例 1.1（Bernoulli 样本：充分、极小、完备）"
    $X_1,\dots,X_n$ 独立同分布 $\mathrm{Bernoulli}(p)$，$0<p<1$。求 $p$ 的充分、极小充分与完备统计量。

??? note "解答"
    $f(x\mid p)=p^{\sum x_i}(1-p)^{n-\sum x_i}$ 只通过 $t=\sum x_i$ 依赖 $p$，取 $h\equiv1$，由因子分解定理 $T=\sum X_i$ 充分。

    对充分统计量 $T'$，两样本点的密度比 $p^{t_x-t_y}(1-p)^{-(t_x-t_y)}=(p/(1-p))^{t_x-t_y}$ 与 $p$ 无关当且仅当 $t_x=t_y$。由定理 3.1，$T=\sum X_i$ 极小充分。

    它是指数族 $w(p)=\log\frac{p}{1-p}$、$t(x)=x$ 的和，且 $w$ 的像集为 $(-\infty,\infty)$，由定理 5.2，$T$ 完备；定理 5.3 再次确认它极小。

!!! example "例 2.1（正态位置族与 Basu 定理）"
    $X_1,\dots,X_n$ 独立同分布 $N(\mu,\sigma^2)$，$\sigma^2$ 已知，$\mu\in\mathbb R$。求 $\mu$ 的极小充分统计量，并说明 $\bar X$ 与 $S^2$ 为何独立。

??? note "解答"
    $f(x\mid\mu)=(2\pi\sigma^2)^{-n/2}\exp\left(-\frac1{2\sigma^2}\left[\sum(x_i-\bar x)^2+n(\bar x-\mu)^2\right]\right)$。与 $\mu$ 有关的因子只通过 $\bar x$ 进入，故 $\bar X$ 充分。

    对 $x,y$，比值

    $$\frac{f(x\mid\mu)}{f(y\mid\mu)}=\exp\left(-\frac{\sum(x_i-\bar x)^2-\sum(y_i-\bar y)^2}{2\sigma^2}\right)\exp\left(-\frac{n(\bar x^2-\bar y^2)-2n\mu(\bar x-\bar y)}{2\sigma^2}\right)$$

    与 $\mu$ 无关当且仅当 $\bar x=\bar y$；由定理 3.1，$\bar X$ 极小充分。它是 $N(\mu,\sigma^2/n)$ 指数族的自然统计量，参数空间为 $\mathbb R$，故由定理 5.2 完备。

    $S^2$ 只通过位置变换起作用：平移全体观测时 $S^2$ 不变，其分布与 $\mu$ 无关，故为 $\mu$ 的辅助统计量。于是由 Basu 定理，$\bar X$ 与 $S^2$ 独立。

!!! example "例 3.1（指数样本：用 Basu 定理算期望）"
    $X_1,\dots,X_n$ 独立同分布，密度 $f(x\mid\theta)=\theta^{-1}e^{-x/\theta}$，$\theta>0$。求 $\mathbb E_\theta\left[X_n/\sum_{i=1}^n X_i\right]$。

??? note "解答"
    该密度写为 $\theta^{-1}\exp(-x/\theta)$，支撑不随 $\theta$ 变化，是指数族（$t(x)=x$），参数空间 $(0,\infty)$ 含 $\mathbb R$ 中的开集。由定理 2.2 与定理 5.2，$T=\sum_i X_i$ 是完备充分统计量。

    模型是尺度族，缩放所有观测不改变 $X_n/T$ 的值，故 $g=X_n/T$ 的分布与 $\theta$ 无关，是辅助统计量。由 Basu 定理，$g$ 与 $T$ 独立，于是

    $$\mathbb E_\theta X_n=\mathbb E_\theta[Tg]=\mathbb E_\theta T\,\mathbb E_\theta g=n\theta\,\mathbb E_\theta g.$$

    另一方面 $\mathbb E_\theta X_n=\theta$，故 $\mathbb E_\theta g=1/n$。

## 习题

1. $X_1,\dots,X_n$ 独立同分布 $U(\theta,\theta+1)$。求 $\theta$ 的极小充分统计量，并说明极差 $R=X_{(n)}-X_{(1)}$ 是辅助统计量。
2. 承接第 1 题，证明 $T=(X_{(1)},X_{(n)})$ 不是完备统计量。
3. $X_1,\dots,X_n$ 独立同分布 $U(0,\theta)$，$\theta>0$。证明 $X_{(n)}$ 是 $\theta$ 的完备充分统计量。

??? note "习题答案"
    1. 联合密度为 $1\{\theta<x_{(1)}\le x_{(n)}<\theta+1\}$。两样本点 $x,y$ 的密度比作为 $\theta$ 的常函数，当且仅当 $x_{(1)}=y_{(1)}$ 且 $x_{(n)}=y_{(n)}$；此时密度比恒为 $1$。由定理 3.1，$(X_{(1)},X_{(n)})$ 极小充分。极差 $R$ 的密度为 $n(n-1)r^{n-2}(1-r)$，$0<r<1$，与 $\theta$ 无关，故 $R$ 辅助。

    2. $R\sim\mathrm{Beta}(n-1,2)$，故 $\mathbb E_\theta R=(n-1)/(n+1)$。取 $g(T)=R-(n-1)/(n+1)$，则 $\mathbb E_\theta g(T)=0$ 对一切 $\theta$ 成立，但 $P_\theta(g(T)=0)=0$，因为连续密度在单点处为 $0$。故 $T$ 不完备。

    3. $T=X_{(n)}$ 的密度为 $f_T(t\mid\theta)=nt^{n-1}\theta^{-n}$，$0<t<\theta$。充分性由因子分解 $f(x\mid\theta)=\theta^{-n}1\{x_{(n)}<\theta\}\prod_i 1\{x_i>0\}$ 得到。设 $\mathbb E_\theta g(T)=\int_0^\theta g(t)nt^{n-1}\theta^{-n}\,\mathrm dt=0$ 对一切 $\theta>0$ 成立。乘以 $\theta^n/n$ 得 $\int_0^\theta g(t)t^{n-1}\,\mathrm dt=0$，对 $\theta$ 求导得 $g(\theta)\theta^{n-1}=0$，故 $g(\theta)=0$ 对一切 $\theta>0$ 成立，$T$ 完备。

## 相关页面

- [极大似然估计](estimation-mle.md)：从似然函数出发求估计量。
- [假设检验](hypothesis-testing.md)：p 值与似然比检验。
- [大样本理论](asymptotic-theory.md)：估计量的渐近性质。
- [统计推断](../probability/statistical-inference.md)：样本、统计量与无偏性。
- [概率论基础](../probability/foundations.md)：条件分布与条件期望。
- [统计推断索引](index.md)：本子模块的页面地图。
