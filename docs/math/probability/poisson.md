# Poisson 过程

Poisson 过程是描述“稀有事件在时间或空间上随机发生”的基本模型：电话呼入、粒子到达、事故与地震都可近似刻画为 Poisson 过程。本页给出它的公理化定义与无穷小刻画，讨论到达间隔与等待时间，并推广到非齐次、复合与稀疏等情形。

!!! tip "前置与后续"
    前置：[随机过程引论](basics.md)中的独立增量、均值与协方差函数。后续：[Markov 链](markov-chain.md)、[连续时间 Markov 链与生灭过程](continuous-markov.md)；它与[Brown 运动](brownian.md)同为独立增量过程的两个基本范例。

## 1. 定义与等价刻画

!!! abstract "定义 1.1（Poisson 过程）"
    设 $\lambda>0$。若整值随机过程 $\{N(t),t\ge0\}$ 满足：
    
    (i) $N(0)=0$；
    
    (ii) $N(t)$ 有独立增量；
    
    (iii) 对任意 $t>0$、$s\ge0$，增量 $N(s+t)-N(s)$ 服从参数为 $\lambda t$ 的 Poisson 分布，即
    
    $$\Pr\{N(s+t)-N(s)=k\}=\frac{(\lambda t)^k}{k!}e^{-\lambda t},\qquad k=0,1,2,\dots,$$
    
    则称 $\{N(t),t\ge0\}$ 为**强度**（intensity）为 $\lambda$ 的 **Poisson 过程**。

由 Poisson 分布的性质立得 $\mathbb{E}N(t)=\operatorname{Var}N(t)=\lambda t$。条件 (iii) 说明增量分布只依赖于区间长度，故过程有平稳增量；$\lambda$ 表示单位时间平均发生的事件数，也称**速率**（rate）。

!!! abstract "定理 1.1（Poisson 过程的无穷小刻画）"
    设 $\{N(t),t\ge0\}$ 满足：
    
    (1) 不相交区间上的增量相互独立；
    
    (2) 增量分布只依赖于区间长度；
    
    (3) $\Pr\{N(t+h)-N(t)\ge1\}=\lambda h+o(h)$；
    
    (4) $\Pr\{N(t+h)-N(t)\ge2\}=o(h)$。
    
    则 $\{N(t)\}$ 是强度为 $\lambda$ 的 Poisson 过程。

??? note "证明"
    **要证**：$N(0)=0$，$\{N(t)\}$ 有独立增量，且 $N(s+t)-N(s)\sim\mathrm{Poisson}(\lambda t)$ 对一切 $s,t\ge0$ 成立，即 $P_m(t)=\Pr\{N(t)=m\}=e^{-\lambda t}(\lambda t)^m/m!$。
    
    记 $P_m(t)=\Pr\{N(t)=m\}$。由独立增量性，$P_0(t+h)=P_0(t)P_0(h)$。而 $P_0(h)=1-\lambda h+o(h)$，故
    
    $$\frac{P_0(t+h)-P_0(t)}{h}=-\lambda P_0(t)+o(1),$$
    
    令 $h\downarrow0$ 得 $P_0'(t)=-\lambda P_0(t)$，结合 $P_0(0)=1$ 得 $P_0(t)=e^{-\lambda t}$。对 $m\ge1$，在 $(t,t+h]$ 内到达的事件数至多一个（忽略 $o(h)$ 项），故
    
    $$P_m(t+h)=P_m(t)(1-\lambda h)+P_{m-1}(t)\lambda h+o(h),$$
    
    即 $P_m'(t)=-\lambda P_m(t)+\lambda P_{m-1}(t)$。用归纳法可验证 $P_m(t)=e^{-\lambda t}(\lambda t)^m/m!$ 满足该方程与初值 $P_m(0)=0$，故 $N(t)\sim\mathrm{Poisson}(\lambda t)$。$\square$

直观上，假设 (1)–(4) 是把时间切成许多很小的区间，在每个小区间内事件以概率 $\lambda h$ 发生、且不能同时发生两件：这正是独立 Bernoulli 试验的连续化，二项分布的 Poisson 极限由此而来。

!!! example "例 1.1（到达人数）"
    顾客按速率 $\lambda=4$ 人/小时的 Poisson 过程到达商店，9:00 开门。求 9:30 时仅到 1 人、而到 11:30 时共到 5 人的概率。

??? note "解答"
    以小时计时，所求为 $\Pr\{N(\tfrac12)=1,\ N(\tfrac52)=5\}$。由独立增量性，它等于
    
    $$\Pr\{N(\tfrac12)=1\}\cdot\Pr\{N(2)=4\}=\frac{e^{-2}2^1}{1!}\cdot\frac{e^{-8}8^4}{4!}\approx0.0155.$$
    
    其中 $N(2)\sim\mathrm{Poisson}(8)$ 表示 9:30 到 11:30 两小时内到达的人数。$\square$

## 2. 到达时间间隔与等待时间

设 $X_1$ 为第一次事件发生的等待时间，$X_n$ 为第 $n-1$ 次与第 $n$ 次事件之间的间隔；记 $W_n=X_1+\dots+X_n$ 为第 $n$ 次事件的**到达时间**（arrival time）或**等待时间**（waiting time）。

!!! abstract "定理 2.1（指数间隔与 Gamma 等待时间）"
    设 $\{N(t)\}$ 是强度为 $\lambda$ 的 Poisson 过程，$X_1$ 为第一次事件发生的等待时间，$X_n$（$n\ge2$）为第 $n-1$ 次与第 $n$ 次事件之间的时间间隔，$W_n=X_1+\dots+X_n$。则 $X_1,X_2,\dots$ 相互独立、都服从均值为 $1/\lambda$ 的指数分布，且 $W_n$ 服从参数为 $(n,\lambda)$ 的 Gamma 分布，密度为
    
    $$f_{W_n}(t)=\frac{\lambda(\lambda t)^{n-1}}{(n-1)!}e^{-\lambda t},\qquad t>0.$$

??? note "证明"
    **要证**：$X_1,X_2,\dots$ 相互独立且都服从均值为 $1/\lambda$ 的指数分布，并且 $W_n$ 的密度为 $f_{W_n}(t)=\lambda(\lambda t)^{n-1}e^{-\lambda t}/(n-1)!$（$t>0$）。
    
    事件 $\{X_1>t\}$ 等价于 $(0,t]$ 内没有事件发生，故 $\Pr(X_1>t)=\Pr(N(t)=0)=e^{-\lambda t}$。对 $X_2$，给定 $X_1=s$ 后，由独立增量性与平稳增量性，$\Pr(X_2>t\mid X_1=s)=\Pr\{(s,s+t]\text{ 无事件}\}=e^{-\lambda t}$，故 $X_2$ 与 $X_1$ 独立同分布。依此类推得 $X_n$ 独立同分布。
    
    又 $\{W_n\le t\}=\{N(t)\ge n\}$，故
    
    $$\Pr(W_n\le t)=\sum_{j=n}^{\infty}e^{-\lambda t}\frac{(\lambda t)^j}{j!}.$$
    
    对 $t$ 求导，相邻两项相消，得 $f_{W_n}(t)=\lambda e^{-\lambda t}(\lambda t)^{n-1}/(n-1)!$。$\square$

!!! abstract "定理 2.2（给定总数的条件分布）"
    设 $\{N(t)\}$ 为 Poisson 过程。给定 $N(t)=n$，等待时间 $W_1,\dots,W_n$ 的联合密度为
    
    $$f_{W_1,\dots,W_n\mid N(t)=n}(w_1,\dots,w_n)=\frac{n!}{t^n},\qquad 0<w_1<\dots<w_n\le t.$$
    
    即 $(W_1,\dots,W_n)$ 与 $[0,t]$ 上 $n$ 个独立均匀随机变量的次序统计量同分布。

??? note "证明"
    **要证**：给定 $N(t)=n$ 时 $(W_1,\dots,W_n)$ 的联合密度恒为 $n!/t^n$（$0<w_1<\dots<w_n\le t$），即等于 $n$ 个独立 $U(0,t)$ 随机变量次序统计量的密度。
    
    取充分小的 $\Delta w_i$，事件“$w_i\le W_i<w_i+\Delta w_i$，$i=1,\dots,n$ 且 $N(t)=n$”等价于在每个小区间 $[w_i,w_i+\Delta w_i)$ 内恰有一个事件、在其余区间内没有事件。由独立增量性，其概率为
    
    $$\lambda^n\Delta w_1\cdots\Delta w_n\cdot e^{-\lambda t}+o(\Delta w_1\cdots\Delta w_n).$$
    
    而 $\Pr(N(t)=n)=e^{-\lambda t}(\lambda t)^n/n!$。两式相除并令 $\Delta w_i\to0$，即得 $n!/t^n$。$\square$

定理 2.2 说明：在已知 $[0,t]$ 内发生 $n$ 次事件的条件下，这 $n$ 个到达时刻“就像”在 $[0,t]$ 上独立均匀地撒下的 $n$ 个点，只是按先后排序。这一性质是 Poisson 过程与均匀分布之间的桥梁，也是计算条件期望的有力工具。

!!! example "例 2.1（平均总等待时间）"
    顾客按速率 $\lambda$ 的 Poisson 过程到达车站，火车在时刻 $t$ 离站。求 $(0,t]$ 内所有顾客的平均总等待时间。

??? note "解答"
    给定 $N(t)=n$，由定理 2.2，$W_i$ 与 $n$ 个独立 $U(0,t)$ 随机变量的次序统计量同分布，故 $\mathbb{E}\sum_{i=1}^nW_i=n\cdot\frac t2$。于是
    
    $$\mathbb{E}\Big[\sum_{i=1}^{N(t)}(t-W_i)\Big|N(t)=n\Big]=nt-\frac{nt}{2}=\frac{nt}{2}.$$
    
    再由全期望公式得平均总等待时间为 $\frac t2\mathbb{E}N(t)=\frac{\lambda t^2}{2}$。$\square$

## 3. 非齐次 Poisson 过程

!!! abstract "定义 3.1（非齐次 Poisson 过程）"
    若整值过程 $\{N(t),t\ge0\}$ 满足 $N(0)=0$、有独立增量，且对任意 $t\ge0$、$h>0$，
    
    $$\Pr\{N(t+h)-N(t)=k\}=\frac{\left(\int_t^{t+h}\lambda(u)\,du\right)^k}{k!}\exp\left\{-\int_t^{t+h}\lambda(u)\,du\right\},$$
    
    其中 $\lambda(t)>0$ 称为**强度函数**（intensity function），则称 $\{N(t)\}$ 为非齐次 Poisson 过程。等价地，只需把定理 1.1 的假定 (3) 改为 $\Pr\{N(t+h)-N(t)\ge1\}=\lambda(t)h+o(h)$。

非齐次 Poisson 过程刻画“事件发生率随时间变化”的现象，例如一天中不同时段的电话流量、随年龄变化的故障率。令 $m(t)=\int_0^t\lambda(u)\,du$，若 $m$ 有反函数 $\ell$，则 $N_1(t)=N(\ell(t))$ 是强度为 $1$ 的齐次 Poisson 过程——这就是时间变换的直观含义。

一个典型例子是**记录值过程**：设 $X_1,X_2,\dots$ 独立同分布、分布函数 $F$、密度 $f$。当 $X_n$ 超过以往所有记录时称创下新记录，记 $N(t)$ 为记录值不超过 $t$ 的次数，则 $\{N(t)\}$ 是非齐次 Poisson 过程，强度函数为失效率 $\lambda(t)=f(t)/[1-F(t)]$。灾害与事故常被看作“负面的破纪录”，这解释了它们为何可用 Poisson 过程建模。

## 4. 复合 Poisson 过程

!!! abstract "定义 4.1（复合 Poisson 过程）"
    设 $\{N(t),t\ge0\}$ 是强度为 $\lambda$ 的 Poisson 过程，$Y_1,Y_2,\dots$ 是独立同分布的随机变量，且与 $\{N(t)\}$ 独立。称
    
    $$X(t)=\sum_{i=1}^{N(t)}Y_i,\qquad t\ge0$$
    
    为**复合 Poisson 过程**（compound Poisson process），其中约定 $N(t)=0$ 时 $X(t)=0$。

复合 Poisson 过程记录的不是事件次数，而是事件带来的“累计量”：总维修费、总保险赔付、股票价格的总变动都可这样建模。若 $Y_i\equiv1$，它退化为普通 Poisson 过程。

!!! abstract "命题 4.1（复合 Poisson 过程的均值与方差）"
    设 $\{N(t)\}$ 是强度为 $\lambda$ 的 Poisson 过程，$Y_1,Y_2,\dots$ 独立同分布且与 $\{N(t)\}$ 独立，$X(t)=\sum_{i=1}^{N(t)}Y_i$（约定 $N(t)=0$ 时 $X(t)=0$），记 $\mu=\mathbb{E}Y_1$、$\tau^2=\operatorname{Var}Y_1$。则对任意 $t\ge0$，
    
    $$\mathbb{E}X(t)=\lambda\mu t,\qquad \operatorname{Var}X(t)=\lambda(\tau^2+\mu^2)t.$$

??? note "推导（均值与方差）"
    **目标**：算出 $\mathbb{E}X(t)$ 与 $\operatorname{Var}X(t)$ 关于 $\lambda,\mu,\tau^2,t$ 的表达式，即 $\lambda\mu t$ 与 $\lambda(\tau^2+\mu^2)t$。
    
    记 $\mathbb{E}Y_1=\mu$，$\operatorname{Var}Y_1=\tau^2$。由条件期望与随机和公式（见[随机过程引论](basics.md)例 5.1），
    
    $$\mathbb{E}[X(t)]=\mathbb{E}N(t)\cdot\mu=\lambda\mu t,$$
    
    $$\operatorname{Var}[X(t)]=\mathbb{E}N(t)\cdot\tau^2+\mu^2\operatorname{Var}N(t)=\lambda(\tau^2+\mu^2)t.$$
    
    若用 $G^{(n)}$ 表示 $Y_1$ 分布的 $n$ 重卷积，则 $\Pr\{X(t)\le x\}=\sum_{n=0}^\infty e^{-\lambda t}(\lambda t)^nG^{(n)}(x)/n!$。$\square$

复合 Poisson 过程是独立增量过程，而且有平稳增量：增量的分布只依赖区间长度。然而 $X(t)$ 的方差随 $t$ 线性增长，故它不是宽平稳过程。

## 5. 条件分布与稀疏

!!! abstract "定理 5.1（区间计数的条件二项分布）"
    设 $\{N(t)\}$ 为 Poisson 过程，$0<s<t$。给定 $N(t)=n$，则 $N(s)$ 服从参数为 $(n,s/t)$ 的二项分布：
    
    $$\Pr\{N(s)=k\mid N(t)=n\}=\binom nk\Big(\frac st\Big)^k\Big(1-\frac st\Big)^{n-k},\qquad k=0,\dots,n.$$

??? note "证明"
    **要证**：对 $k=0,\dots,n$ 有 $\Pr\{N(s)=k\mid N(t)=n\}=\binom nk(s/t)^k(1-s/t)^{n-k}$，即给定 $N(t)=n$ 时 $N(s)\sim\mathrm{Binomial}(n,s/t)$。
    
    由独立增量性，$N(s)$ 与 $N(t)-N(s)$ 相互独立，分别服从 $\mathrm{Poisson}(\lambda s)$ 与 $\mathrm{Poisson}(\lambda(t-s))$。于是
    
    $$\Pr\{N(s)=k,N(t)=n\}=\frac{e^{-\lambda s}(\lambda s)^k}{k!}\cdot\frac{e^{-\lambda(t-s)}(\lambda(t-s))^{n-k}}{(n-k)!}.$$
    
    除以 $\Pr\{N(t)=n\}=e^{-\lambda t}(\lambda t)^n/n!$，化简即得 $\binom nk(s/t)^k(1-s/t)^{n-k}$。$\square$

!!! abstract "定理 5.2（稀疏）"
    设 $\{N(t)\}$ 是强度为 $\lambda$ 的 Poisson 过程。若每个事件独立地以概率 $p$ 被“保留”，以概率 $1-p$ 被“丢弃”，则保留事件构成强度为 $\lambda p$ 的 Poisson 过程，丢弃事件构成强度为 $\lambda(1-p)$ 的 Poisson 过程，且两者相互独立。

??? note "证明"
    **要证**：$N_1(0)=N_2(0)=0$，两者都有独立增量，$N_1(t)\sim\mathrm{Poisson}(\lambda pt)$、$N_2(t)\sim\mathrm{Poisson}(\lambda(1-p)t)$，且 $N_1$ 与 $N_2$ 相互独立，即它们分别是强度 $\lambda p$、$\lambda(1-p)$ 的 Poisson 过程。
    
    记保留过程为 $N_1(t)$，丢弃过程为 $N_2(t)$。对固定 $t$，把 $N(t)=n$ 个事件逐个独立地做保留或丢弃，是 $n$ 次 Bernoulli 试验，故 $N_1(t)\sim\mathrm{Binomial}(n,p)$、$N_2(t)=n-N_1(t)$。
    
    由定理 5.1 及二项分布的性质，$N_1(t)$ 与 $N_2(t)$ 分别服从 $\mathrm{Poisson}(\lambda pt)$ 与 $\mathrm{Poisson}(\lambda(1-p)t)$。
    
    不同区间的独立性由原过程的独立增量性继承，故两者都是 Poisson 过程；它们的联合分布等于边缘分布之积，故相互独立。$\square$

稀疏是 Poisson 过程最常用的操作之一：它把“总流”按类别拆成若干独立子流。反过来，若 $N_1,N_2$ 是强度 $\lambda_1,\lambda_2$ 的独立 Poisson 过程，则 $N=N_1+N_2$ 是强度 $\lambda_1+\lambda_2$ 的 Poisson 过程（**叠加**）。

!!! example "例 5.1（叠加后的首车类型）"
    卡车按强度 $\lambda_1$ 的 Poisson 过程、小汽车按强度 $\lambda_2$ 的独立 Poisson 过程到达加油站。求总车流中第一辆车是卡车的概率。

??? note "解答"
    总车流 $N=N_1+N_2$ 是强度 $\lambda_1+\lambda_2$ 的 Poisson 过程。第一次到达来自卡车等价于在第一次到达前没有小汽车到达，即 $T_1<T_2$，其中 $T_i$ 为第 $i$ 类过程的首次到达时间。由指数分布的无记忆性与独立性，
    
    $$\Pr(T_1<T_2)=\frac{\lambda_1}{\lambda_1+\lambda_2}.$$
    
    这与构造两个指数分布随机变量取小者的标准计算一致。$\square$

## 例题

!!! example "例 6.1（保险理赔的累计赔付）"
    某保险公司每天收到的理赔申请数服从强度 $\lambda=2$ 的 Poisson 过程，每笔赔付额独立同分布，服从 $U(0,1000)$。求 30 天内累计赔付额 $X(30)$ 的均值与方差。

??? note "解答"
    设第 $i$ 笔赔付额为 $Y_i$，则 $\mathbb{E}Y_i=500$，$\operatorname{Var}Y_i=1000^2/12\approx83333$。理赔次数 $N(30)\sim\mathrm{Poisson}(60)$。由复合 Poisson 过程的矩公式，
    
    $$\mathbb{E}X(30)=\lambda\mu t=2\times500\times30=30000,$$
    
    $$\operatorname{Var}X(30)=\lambda(\tau^2+\mu^2)t=2\times(83333+250000)\times30\approx1.999998\times10^7.$$
    
    标准差约为 $4472$，相对于均值 $30000$ 并不算大。$\square$


## 习题

1. 设 $\{N(t)\}$ 是强度 $\lambda=2$ 的 Poisson 过程。求 (i) $\Pr\{N(1)\le2\}$；(ii) $\Pr\{N(1)=1,N(2)=3\}$；(iii) $\Pr\{N(1)\ge2\mid N(1)\ge1\}$。
2. 设 $0<s<t$，$\{N(t)\}$ 为 Poisson 过程。求条件概率 $\Pr\{N(s)=k\mid N(t)=n\}$，并说明其分布名称。
3. 设 $\{N(t)\}$ 是强度为 $\lambda$ 的 Poisson 过程，每个事件独立地以概率 $p$ 被记录。证明记录过程 $\{N_1(t)\}$ 是强度为 $\lambda p$ 的 Poisson 过程，且 $N(t)-N_1(t)$ 与 $N_1(t)$ 独立。
4. 设 $\{N(t)\}$ 是非齐次 Poisson 过程，强度函数 $\lambda(t)$ 恒正，$m(t)=\int_0^t\lambda(u)\,du$ 的反函数为 $\ell(t)$。证明 $N_1(t)=N(\ell(t))$ 是强度为 $1$ 的齐次 Poisson 过程。

??? note "习题答案"
    **1.** (i) $e^{-2}(1+2+2)=5e^{-2}\approx0.677$。(ii) $\Pr\{N(1)=1\}\Pr\{N(2)-N(1)=2\}=2e^{-2}\cdot\frac{2^2e^{-2}}{2!}=4e^{-4}\approx0.073$。(iii) $\frac{\Pr\{N(1)\ge2\}}{\Pr\{N(1)\ge1\}}=\frac{1-3e^{-2}}{1-e^{-2}}\approx0.687$。
    
    **2.** $\Pr\{N(s)=k\mid N(t)=n\}=\binom nk(s/t)^k(1-s/t)^{n-k}$，即二项分布 $\mathrm{Binomial}(n,s/t)$。
    
    **3.** 同定理 5.2：把 $N(t)$ 的每个事件看作一次独立 Bernoulli 试验，$N_1(t)$ 与 $N(t)-N_1(t)$ 的边缘分布分别为 $\mathrm{Poisson}(\lambda pt)$ 与 $\mathrm{Poisson}(\lambda(1-p)t)$，且联合分布等于乘积，故独立。
    
    **4.** 对 $0\le s<t$，$N_1(t)-N_1(s)=N(\ell(t))-N(\ell(s))$ 服从均值为 $\int_{\ell(s)}^{\ell(t)}\lambda(u)\,du=t-s$ 的 Poisson 分布，且增量独立，故 $N_1$ 是强度 $1$ 的齐次 Poisson 过程。

## 相关页面

- 先修：[随机过程引论](basics.md)
- 后续：[Markov 链](markov-chain.md)、[连续时间 Markov 链与生灭过程](continuous-markov.md)
- 对照：[Brown 运动](brownian.md)、[平稳过程](stationary.md)

## 教材出处

教材：*随机过程*（第三版），第 2 章“Poisson 过程”，PDF p.25–37。
