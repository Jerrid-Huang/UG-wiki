# Poisson 过程

Poisson 过程是描述稀有事件在时间上随机发生的计数模型，电话呼入、粒子到达与事故都可用它近似刻画。作为随机过程部分最基本的连续时间计数模型，本页给出其公理化定义与无穷小刻画，讨论到达时间间隔与等待时间，再推广到非齐次与复合情形，并讨论条件分布与稀疏，最后给出应用例题。

!!! tip "前置与后续"
    前置：独立增量、均值与协方差函数（[随机过程引论](basics.md)）。
    后续：[Markov 链](markov-chain.md)、[连续时间 Markov 链与生灭过程](continuous-markov.md)；对照：[Brown 运动](brownian.md)、[平稳过程](stationary.md)。

## 1. 公理化定义与等价无穷小刻画

!!! abstract "定义 1.1（Poisson 过程）"
    设强度 $\lambda>0$，单位为「事件数/单位时间」。整值过程 $\{N(t),t\ge0\}$ 的状态空间为 $\{0,1,2,\dots\}$，若满足

    (i) 初始条件 $N(0)=0$；

    (ii) 独立增量：对任意 $0\le t_0<t_1<\cdots<t_n$，增量 $N(t_1)-N(t_0),\dots,N(t_n)-N(t_{n-1})$ 相互独立；

    (iii) 平稳增量与增量分布：对任意 $0\le s<t$，

    $$\Pr\{N(t)-N(s)=k\}=\frac{(\lambda(t-s))^k}{k!}\mathrm{e}^{-\lambda(t-s)},\qquad k=0,1,2,\dots,$$

    则称 $\{N(t)\}$ 为强度（intensity）为 $\lambda$ 的 **Poisson 过程**。

由定义得 $\mathbb{E}N(t)=\operatorname{Var}N(t)=\lambda t$，且条件 (iii) 说明增量分布只依赖区间长度；$\lambda$ 是单位时间内的平均事件数，也称速率（rate）。

!!! abstract "定理 1.1（无穷小刻画）"
    设 $\lambda>0$ 带上述单位，$\{N(t),t\ge0\}$ 的状态空间为 $\{0,1,2,\dots\}$，满足 $N(0)=0$、独立增量与平稳增量，且对任意 $t\ge0$、$h>0$，

    (i) $\Pr\{N(t+h)-N(t)=1\}=\lambda h+o(h)$；

    (ii) $\Pr\{N(t+h)-N(t)\ge2\}=o(h)$。

    则 $\{N(t)\}$ 是强度为 $\lambda$ 的 Poisson 过程。

??? note "证明"
    **要证**：$P_m(t)=\Pr\{N(t)=m\}=\mathrm{e}^{-\lambda t}(\lambda t)^m/m!$。

    **第一步**（$m=0$）：由独立增量与平稳增量，$P_0(t+h)=P_0(t)P_0(h)$，且 $P_0(h)=1-\lambda h+o(h)$，故 $P_0'(t)=-\lambda P_0(t)$，$P_0(0)=1$，解得 $P_0(t)=\mathrm{e}^{-\lambda t}$。

    **第二步**（$m\ge1$ 的递推）：把 $(t,t+h]$ 内至少两次跳跃的项并入 $o(h)$，得

    $$P_m(t+h)=P_m(t)(1-\lambda h)+P_{m-1}(t)\lambda h+o(h),$$

    故 $P_m'(t)=-\lambda P_m(t)+\lambda P_{m-1}(t)$，$P_m(0)=0$。

    **第三步**（归纳求解）：由 $(\mathrm{e}^{\lambda t}P_m(t))'=\lambda\mathrm{e}^{\lambda t}P_{m-1}(t)=\lambda^m t^{m-1}/(m-1)!$，积分得 $P_m(t)=\mathrm{e}^{-\lambda t}(\lambda t)^m/m!$；由平稳增量，任意增量的分布只依赖区间长度，结合独立增量即得定义 1.1。$\square$

!!! example "例 1.1（二项到 Poisson 近似）"
    某设备有 $n=1000$ 个独立元件，每个元件在 1 小时内损坏的概率为 $p=0.001$。求 1 小时内恰有 2 个元件损坏的精确概率，并与强度 $\lambda=np=1$ 次/小时的 Poisson 近似比较。

??? note "解答"
    记损坏元件数为 $K\sim B(1000,0.001)$（二项分布），精确概率为

    $$P(K=2)=\binom{1000}{2}(0.001)^2(0.999)^{998}\approx0.1840.$$

    Poisson 近似给出 $\Pr\{N(1)=2\}=\mathrm{e}^{-1}/2!\approx0.1839$，两者相差约 $9.2\times10^{-5}$，相对误差约 $0.05\%$；这里 $n$ 大、$p$ 小而 $np=1$ 适中，近似很精确。$\square$

## 2. 到达时间间隔与等待时间

!!! abstract "定义 2.1（到达时间与到达间隔）"
    设 $\{N(t),t\ge0\}$ 为强度为 $\lambda$ 的 Poisson 过程。令 $W_n=\inf\{t\ge0:N(t)\ge n\}$（$n\ge1$）为第 $n$ 次事件的到达时间（arrival time），$X_1=W_1$，$X_n=W_n-W_{n-1}$（$n\ge2$）为相邻事件的时间间隔。

由定义，$W_n$ 是累计事件数首次达到 $n$ 的时刻；$X_n$ 是相邻两次到达之间的等待时间。

!!! abstract "定理 2.1（指数间隔与 Gamma 等待时间）"
    设 $\{N(t)\}$ 是强度为 $\lambda$ 的 Poisson 过程，$X_n$、$W_n$ 如定义 2.1。则 $X_1,X_2,\dots$ 相互独立，均服从 $\mathrm{Exp}(\lambda)$；$W_n\sim\Gamma(n,\lambda)$，其中 $\mathrm{Exp}(\lambda)$ 为速率 $\lambda$ 的指数分布，$\Gamma(n,\lambda)$ 为形状 $n$、速率 $\lambda$ 的 Gamma 分布，且 $W_n$ 的密度为

    $$f_{W_n}(t)=\frac{\lambda(\lambda t)^{n-1}}{(n-1)!}\mathrm{e}^{-\lambda t},\qquad t>0.$$

由 $\mathbb{E}X_n=1/\lambda$、$\mathbb{E}W_n=n/\lambda$ 可知平均到达间隔与速率互为倒数；当 $\lambda$ 以「次/小时」为单位时，平均首次等待时间为 $1/\lambda$ 小时。

??? note "证明"
    **要证**：$X_1,X_2,\dots$ 相互独立同分布于 $\mathrm{Exp}(\lambda)$，且 $W_n$ 的密度为 $\lambda(\lambda t)^{n-1}\mathrm{e}^{-\lambda t}/(n-1)!$。

    **第一步**：$\{X_1>t\}=\{N(t)=0\}$，故 $\Pr\{X_1>t\}=\mathrm{e}^{-\lambda t}$。给定 $W_{n-1}=s$，由独立平稳增量，

    $$\Pr\{X_n>t\mid W_{n-1}=s\}=\Pr\{N(s+t)-N(s)=0\}=\mathrm{e}^{-\lambda t},$$

    该条件分布与 $s$ 无关，故逐次相乘得 $X_1,\dots,X_n$ 相互独立同分布于 $\mathrm{Exp}(\lambda)$。

    **第二步**：由 $\{W_n\le t\}=\{N(t)\ge n\}$，

    $$\Pr\{W_n\le t\}=\sum_{j=n}^{\infty}\mathrm{e}^{-\lambda t}\frac{(\lambda t)^j}{j!}.$$

    记 $P_j(t)=\mathrm{e}^{-\lambda t}(\lambda t)^j/j!$，对 $t$ 求导并相消得 $f_{W_n}(t)=\lambda P_{n-1}(t)=\lambda(\lambda t)^{n-1}\mathrm{e}^{-\lambda t}/(n-1)!$。$\square$

## 3. 非齐次 Poisson 过程

!!! abstract "定义 3.1（非齐次 Poisson 过程）"
    设强度函数 $\lambda(t)>0$，单位为「事件数/单位时间」。整值过程 $\{N(t),t\ge0\}$ 的状态空间为 $\{0,1,2,\dots\}$，若满足

    (i) $N(0)=0$；

    (ii) 有独立增量；

    (iii) 对任意 $0\le s<t$，

    $$\Pr\{N(t)-N(s)=k\}=\frac{\left(\int_s^t\lambda(u)\,\mathrm{d}u\right)^k}{k!}\mathrm{e}^{-\int_s^t\lambda(u)\,\mathrm{d}u},\qquad k=0,1,2,\dots,$$

    则称为**非齐次 Poisson 过程**（nonhomogeneous Poisson process），$\lambda(t)$ 为**强度函数**（intensity function）。

与齐次情形不同，这里增量分布一般依赖区间起点，不再有平稳增量；$m(t)=\int_0^t\lambda(u)\,\mathrm{d}u$ 称为累积强度（cumulative intensity），且 $\mathbb{E}N(t)=m(t)$。

!!! abstract "定理 3.1（时间变换）"
    设 $\{N(t)\}$ 是非齐次 Poisson 过程，$\lambda(t)>0$，$m(t)=\int_0^t\lambda(u)\,\mathrm{d}u$ 的反函数记为 $\ell(t)$（定义在 $m$ 的值域上）。则 $N_1(t)=N(\ell(t))$ 是强度为 $1$ 的齐次 Poisson 过程。

??? note "证明"
    **要证**：$N_1(t)=N(\ell(t))$ 是强度 $1$ 的齐次 Poisson 过程。

    **第一步**：$N_1(0)=N(0)=0$；不交区间在 $\ell$ 下仍为不交区间，故 $N_1$ 的增量相互独立，状态空间仍为 $\{0,1,2,\dots\}$。

    **第二步**：对 $0\le s<t$，$N_1(t)-N_1(s)=N(\ell(t))-N(\ell(s))$，由定义 3.1 及 $m(\ell(t))=t$，

    $$\Pr\{N_1(t)-N_1(s)=k\}=\frac{(t-s)^k}{k!}\mathrm{e}^{-(t-s)}.$$

    右端只依赖 $t-s$，故 $N_1$ 是强度为 $1$ 的齐次 Poisson 过程。$\square$

## 4. 复合 Poisson 过程

!!! abstract "定义 4.1（复合 Poisson 过程）"
    设 $\{N(t),t\ge0\}$ 是强度为 $\lambda$ 的 Poisson 过程，$Y_1,Y_2,\dots$ 是取值于 $\mathbb{R}$ 的相互独立同分布随机变量，且与 $\{N(t)\}$ 独立。令

    $$X(t)=\sum_{i=1}^{N(t)}Y_i,\qquad t\ge0,$$

    并约定 $N(t)=0$ 时 $X(t)=0$。称 $\{X(t),t\ge0\}$ 为**复合 Poisson 过程**（compound Poisson process）；其状态空间为 $\mathbb{R}$，且 $X(0)=0$。

由 $N$ 的独立平稳增量与 $Y_i$ 的独立性，$\{X(t)\}$ 也有独立平稳增量；$Y_i\equiv1$ 时它退化为普通 Poisson 过程。

!!! abstract "命题 4.1（均值与方差）"
    设 $X(t)$ 为定义 4.1 中的复合 Poisson 过程，$\mu=\mathbb{E}Y_1$、$\tau^2=\operatorname{Var}Y_1$ 有限。则

    $$\mathbb{E}X(t)=\lambda\mu t,\qquad \operatorname{Var}X(t)=\lambda(\tau^2+\mu^2)t.$$

??? note "推导"
    **目标**：求 $\mathbb{E}X(t)$ 与 $\operatorname{Var}X(t)$。

    **第一步**：给定 $N(t)=n$，$X(t)$ 是 $n$ 个独立同分布 $Y_i$ 之和，故 $\mathbb{E}[X(t)\mid N(t)]=\mu N(t)$、$\operatorname{Var}[X(t)\mid N(t)]=\tau^2N(t)$。

    **第二步**：由全方差公式 $\operatorname{Var}X=\mathbb{E}[\operatorname{Var}(X\mid N)]+\operatorname{Var}(\mathbb{E}[X\mid N])$ 与全期望公式，并用 $\mathbb{E}N(t)=\operatorname{Var}N(t)=\lambda t$，得

    $$\mathbb{E}X(t)=\mu\mathbb{E}N(t)=\lambda\mu t,\qquad \operatorname{Var}X(t)=\tau^2\mathbb{E}N(t)+\mu^2\operatorname{Var}N(t)=\lambda(\tau^2+\mu^2)t.$$

    故 $\mathbb{E}X(t)=\lambda\mu t$、$\operatorname{Var}X(t)=\lambda(\tau^2+\mu^2)t$。$\square$

## 5. 条件分布与稀疏

!!! abstract "定义 5.1（独立标记）"
    设 $\{N(t),t\ge0\}$ 是强度为 $\lambda$ 的 Poisson 过程。对每个到达事件独立地以概率 $p$ 标记为保留、以概率 $1-p$ 标记为丢弃（$0<p<1$），记 $N_1(t)$、$N_2(t)$ 分别为 $(0,t]$ 内保留与丢弃的事件数，则 $N_2(t)=N(t)-N_1(t)$。

这一操作称为稀疏（thinning）：是否保留由独立标记决定，只与事件本身有关，而与其它事件无关。

!!! abstract "定理 5.1（给定总数的条件分布）"
    设 $\{N(t)\}$ 为强度为 $\lambda$ 的 Poisson 过程，$0<s<t$。给定 $N(t)=n$，则

    $$\Pr\{N(s)=k\mid N(t)=n\}=\binom nk\left(\frac st\right)^k\left(1-\frac st\right)^{n-k},\qquad k=0,1,\dots,n.$$

    进一步，给定 $N(t)=n$ 时，到达时刻 $(W_1,\dots,W_n)$ 的条件联合密度为 $n!/t^n$（$0<w_1<\cdots<w_n<t$），即与 $[0,t]$ 上 $n$ 个独立均匀随机变量的次序统计量同分布。

??? note "证明"
    **要证**：给定 $N(t)=n$ 时 $N(s)\sim\mathrm{Binomial}(n,s/t)$，且 $(W_1,\dots,W_n)$ 的条件联合密度为 $n!/t^n$。

    **第一步**：由独立增量，$N(s)$ 与 $N(t)-N(s)$ 独立，分别服从 $\mathrm{Poisson}(\lambda s)$ 与 $\mathrm{Poisson}(\lambda(t-s))$，故

    $$\Pr\{N(s)=k,N(t)=n\}=\frac{\mathrm{e}^{-\lambda s}(\lambda s)^k}{k!}\cdot\frac{\mathrm{e}^{-\lambda(t-s)}(\lambda(t-s))^{n-k}}{(n-k)!}.$$

    除以 $\Pr\{N(t)=n\}=\mathrm{e}^{-\lambda t}(\lambda t)^n/n!$ 并化简，即得条件二项分布。

    **第二步**：取互不相交的充分小 $\Delta w_i$，事件 $\{w_i\le W_i<w_i+\Delta w_i,\ i=1,\dots,n,\ N(t)=n\}$ 等价于各区间 $[w_i,w_i+\Delta w_i)$ 内恰有一个事件、其余区间无事件。由独立增量，该概率为 $\lambda^n\Delta w_1\cdots\Delta w_n\mathrm{e}^{-\lambda t}+o(\Delta w_1\cdots\Delta w_n)$；除以 $\Pr\{N(t)=n\}$ 并令 $\Delta w_i\to0$，得 $n!/t^n$。$\square$

!!! abstract "定理 5.2（稀疏）"
    设 $\{N(t)\}$ 是强度为 $\lambda$ 的 Poisson 过程，按定义 5.1 独立标记。则 $\{N_1(t),t\ge0\}$ 与 $\{N_2(t),t\ge0\}$ 分别是强度为 $\lambda p$、$\lambda(1-p)$ 的 Poisson 过程（单位同 $\lambda$），且两者相互独立。

??? note "证明"
    **要证**：$N_1$、$N_2$ 分别是强度 $\lambda p$、$\lambda(1-p)$ 的 Poisson 过程且相互独立。

    **第一步**：给定 $N(t)=n$，$N_1(t)\sim\mathrm{Binomial}(n,p)$。由全概率公式，

    $$\Pr\{N_1(t)=k\}=\sum_{n\ge k}\mathrm{e}^{-\lambda t}\frac{(\lambda t)^n}{n!}\binom nk p^k(1-p)^{n-k}=\mathrm{e}^{-\lambda pt}\frac{(\lambda pt)^k}{k!},$$

    故 $N_1(t)\sim\mathrm{Poisson}(\lambda pt)$；同理 $N_2(t)\sim\mathrm{Poisson}(\lambda(1-p)t)$。

    **第二步**：对固定 $t$，由 $N_1(t)+N_2(t)=N(t)$，

    $$\Pr\{N_1(t)=k,N_2(t)=m\}=\mathrm{e}^{-\lambda t}\frac{(\lambda t)^{k+m}}{(k+m)!}\binom{k+m}{k}p^k(1-p)^m=\mathrm{e}^{-\lambda pt}\frac{(\lambda pt)^k}{k!}\cdot\mathrm{e}^{-\lambda(1-p)t}\frac{(\lambda(1-p)t)^m}{m!},$$

    故 $N_1(t)$ 与 $N_2(t)$ 独立，且结合原过程的独立增量与标记的独立性可知不同区间上的标记结果相互独立。由定义 $N_1(0)=N_2(0)=0$，状态空间为 $\{0,1,2,\dots\}$；对任意区间 $(u,u+t]$ 重复第一步并结合平稳性，得增量独立且分布只依赖区间长度，故两者都是相应强度的 Poisson 过程。$\square$

可见独立标记把原过程按强度拆成两个互不影响的 Poisson 过程，这正是稀疏名称的含义。

## 例题

!!! example "例 6.1（机器故障的维修费用）"
    某车间有 $n=200$ 台独立运行的机器，每台在 1 小时内发生故障的概率为 $p=0.01$。把故障次数用强度为 $\lambda=2$ 次/小时的 Poisson 过程近似。每次故障的维修费用 $Y_i$ 独立同分布，$\mathbb{E}Y_i=500$ 元、$\operatorname{Var}Y_i=300^2$ 元$^2$，且与故障次数独立。求 1 小时内维修总费用 $X$ 的均值与方差，并与保留二项分布时的方差比较。

??? note "解答"
    记故障次数为 $M\sim B(200,0.01)$，则 $\mathbb{E}M=2$、$\operatorname{Var}M=1.98$；Poisson 近似取 $\lambda=2$ 次/小时，即 $N(1)\sim\mathrm{Poisson}(2)$，均值与方差均为 $2$。由命题 4.1，

    $$\mathbb{E}X=2\times500=1000\ \text{元},\qquad \operatorname{Var}X=2\times(300^2+500^2)=680000\ \text{元}^2,$$

    标准差约 $824.62$ 元。若保留二项分布，则 $\operatorname{Var}X=300^2\times2+500^2\times1.98=675000$ 元$^2$，与近似结果相差约 $0.7\%$；两模型的均值相同。这里 $n=200$ 大、$p=0.01$ 小，二项到 Poisson 的近似误差很小；方差中由故障次数波动贡献的 $\mu^2=250000$ 大于由单笔费用波动贡献的 $\tau^2=90000$。$\square$

## 习题

1. 设 $\{N(t),t\ge0\}$ 是强度 $\lambda=2$ 次/小时的 Poisson 过程。求 (i) $\Pr\{N(1)\le2\}$；(ii) $\Pr\{N(1)=1,N(2)=3\}$；(iii) $\Pr\{N(1)\ge2\mid N(1)\ge1\}$。
2. 设 $\{N(t),t\ge0\}$ 是非齐次 Poisson 过程，强度函数 $\lambda(t)=2+3t$ 次/小时（$t$ 以小时计）。求 (i) $N(2)$ 的均值；(ii) $\Pr\{N(2)-N(1)=0\}$。

??? note "习题答案"
    **1.** (i) $5\mathrm{e}^{-2}\approx0.6767$；(ii) $4\mathrm{e}^{-4}\approx0.0733$；(iii) $\frac{1-3\mathrm{e}^{-2}}{1-\mathrm{e}^{-2}}\approx0.6870$。

    **2.** $m(t)=2t+\frac32t^2$，故 $\mathbb{E}N(2)=m(2)=10$；$\Pr\{N(2)-N(1)=0\}=\mathrm{e}^{-(m(2)-m(1))}=\mathrm{e}^{-13/2}\approx0.0015$。

## 相关页面

- 先修：[随机过程引论](basics.md)
- 后续：[Markov 链](markov-chain.md)
- 对照：[Brown 运动](brownian.md)
