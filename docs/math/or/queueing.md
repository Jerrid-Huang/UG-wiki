# 排队论

排队论（随机服务系统理论）研究顾客随机到达、随机服务时队长的概率规律，以及服务台数量与服务水平的经济决策。本页从 Kendall 记号出发，推导泊松到达、M/M/1、M/M/c 与 M/G/1 的稳态指标，最后讨论最优服务率、最优服务台数和随机模拟。

!!! tip "前置与后续"
    - 需要概率论中的泊松过程、指数分布、期望与方差，以及级数和简单微分方程；连续变量寻优可参考[最优化](../opt/index.md)。
    - 后续可读[存储论](inventory.md)（库存与订货策略）、[决策分析](decision-analysis.md)（风险与不确定性下的决策）；把决策分阶段处理可对照[动态规划（多阶段决策）](dynamic-programming-or.md)，图论背景见[图论](../graph/index.md)。

## 1. 排队系统与 Kendall 记号

一个排队系统由输入过程、排队规则和服务机构三部分组成。顾客到达时若服务台全忙，可以立即离开（损失制）或排队等待（等待制）；等待时的次序通常有先到先服务（FCFS）、后到先服务（LCFS）、随机服务与优先权服务。系统的状态是系统中的顾客数 $n$，其稳态概率 $P_n$ 是计算一切性能指标的基础。

!!! abstract "定义 1.1（排队系统的 Kendall 记号）"
    排队模型用 $X/Y/Z/A/B/C$ 表示：$X$ 为相继到达间隔的分布，$Y$ 为服务时间分布，$Z$ 为并列服务台数，$A$ 为系统容量，$B$ 为顾客源规模，$C$ 为服务规则。常用记号有 $M$（无记忆，即泊松到达或指数服务）、$D$（确定型）、$E_k$（$k$ 阶爱尔朗分布）、$GI$（一般独立间隔）、$G$（一般服务时间）。省略后三项时默认 $A=\infty$、$B=\infty$、$C=\mathrm{FCFS}$，例如 $M/M/1$ 与 $M/M/c$。

!!! abstract "定义 1.2（系统的性能指标）"
    记 $\lambda$ 为平均到达率、$\mu$ 为单个服务台的平均服务率、$c$ 为服务台数、$\rho=\lambda/(c\mu)$ 为服务强度。$L_s$ 为系统中的平均顾客数，$L_q$ 为队列中的平均等待顾客数，$W_s$ 为平均逗留时间，$W_q$ 为平均等待时间；$P_0$ 为空闲概率，$1-P_0$ 为服务台利用率。无容量限制时有 Little 公式

    $$ L_s = \lambda W_s, \qquad L_q = \lambda W_q. $$

!!! abstract "定理 1.1（Little 公式）"
    在稳态下，若平均到达率为 $\lambda_e$，则系统中的平均顾客数 $L_s=\lambda_e W_s$，队列中的平均等待顾客数 $L_q=\lambda_e W_q$；对无容量限制的系统 $\lambda_e=\lambda$。

??? note "证明"
    **要证**：稳态下 $L_s=\lambda_e W_s$，$L_q=\lambda_e W_q$。
    **已知**：（1）系统处于稳态，到达率与平均停留时间的极限存在；（2）$[0,T]$ 内进入系统的顾客数为 $N(T)$，第 $i$ 个顾客在系统中的停留时间为 $W_i$；（3）忽略区间端点处至多一个顾客的边界项。
    **第一步**：记 $A(T)=\int_0^T N(t)\,\mathrm dt$，其中 $N(t)$ 为 $t$ 时刻系统内顾客数。从顾客视角累加的逗留时间 $\sum_{i=1}^{N(T)}W_i$ 与 $A(T)$ 相等（差一个 $O(1)$ 边界项），因为二者都等于顾客在系统中存在的时间长度；这一步把个体等待转成时间平均，使队长与到达率可以比较。
    **第二步**：两边除以 $T$，左端写成 $\frac{N(T)}{T}\cdot\frac{1}{N(T)}\sum_{i=1}^{N(T)}W_i$，右端 $\frac1T\int_0^T N(t)\,\mathrm dt$ 是 $N(t)$ 的时间平均；这一步为取极限做准备。
    **第三步**：令 $T\to\infty$。由大数定律与稳态假设，$N(T)/T\to\lambda_e$、$\frac{1}{N(T)}\sum W_i\to W_s$、时间平均 $\to L_s$，故 $L_s=\lambda_e W_s$；把系统换成队列，对 $N_q(t)$ 与等待时间 $W_{q,i}$ 重复论证，得 $L_q=\lambda_e W_q$。
    **结论**：$L_s=\lambda_e W_s$，$L_q=\lambda_e W_q$。 $\square$

## 2. 泊松到达、指数服务与生灭过程

许多排队模型把输入取为泊松流：不相交时间区间内的到达数相互独立（无后效性），$\Delta t$ 内恰到一个顾客的概率约与 $\Delta t$ 成正比，到达两个及以上可以忽略。由此可推出计数分布，并进一步得到间隔时间的指数分布；服务时间同样常用指数分布刻画。

!!! abstract "定理 2.1（泊松到达的计数分布）"
    设 $N(t)$ 为 $[0,t)$ 内的到达数，$N(0)=0$，且满足：不相交区间内的到达数独立；$P_1(t,t+\Delta t)=\lambda\Delta t+o(\Delta t)$；$\sum_{n\ge2}P_n(t,t+\Delta t)=o(\Delta t)$。则对 $t>0$、$n\ge0$，

    $$ P_n(t)=\frac{(\lambda t)^n}{n!}\mathrm{e}^{-\lambda t}, \qquad E[N(t)]=\operatorname{Var}[N(t)]=\lambda t. $$

??? note "证明"
    **要证**：$P_n(t)=\frac{(\lambda t)^n}{n!}\mathrm{e}^{-\lambda t}$，其中 $P_n(t)=P\{N(t)=n\}$。
    **已知**：（1）无后效性，即 $[0,t)$ 与 $[t,t+\Delta t)$ 两段的到达数独立；（2）$\Delta t$ 内恰有 1 个到达的概率为 $\lambda\Delta t+o(\Delta t)$，无到达的概率为 $1-\lambda\Delta t+o(\Delta t)$；（3）$\Delta t$ 内到达 2 个及以上的概率为 $o(\Delta t)$；初值 $P_0(0)=1$、$P_n(0)=0$（$n\ge1$）。
    **第一步**：把 $[0,t+\Delta t)$ 分成 $[0,t)$ 与 $[t,t+\Delta t)$。恰有 $n$ 个到达只可能来自「前段 $n$ 个、后段 0 个」「前段 $n-1$ 个、后段 1 个」或后段至少 2 个（概率 $o(\Delta t)$），所以 $P_n(t+\Delta t)=P_n(t)(1-\lambda\Delta t)+P_{n-1}(t)\lambda\Delta t+o(\Delta t)$；这一步把不同时刻的概率联系起来，从而可以取差分。
    **第二步**：令 $\Delta t\to0$，得 $\frac{\mathrm d}{\mathrm dt}P_0(t)=-\lambda P_0(t)$ 与 $\frac{\mathrm d}{\mathrm dt}P_n(t)=-\lambda P_n(t)+\lambda P_{n-1}(t)$（$n\ge1$）。第一式给出 $P_0(t)=\mathrm e^{-\lambda t}$；它是递推起点，因为 $P_n$ 的方程只依赖 $P_{n-1}$。
    **第三步**：在 $n\ge1$ 的方程两边乘积分因子 $\mathrm e^{\lambda t}$，得 $\frac{\mathrm d}{\mathrm dt}[P_n(t)\mathrm e^{\lambda t}]=\lambda P_{n-1}(t)\mathrm e^{\lambda t}$；从 $0$ 到 $t$ 积分并用 $P_n(0)=0$，逐次代入 $P_{n-1}(s)=\frac{(\lambda s)^{n-1}}{(n-1)!}\mathrm e^{-\lambda s}$，得 $P_n(t)\mathrm e^{\lambda t}=\frac{(\lambda t)^n}{n!}$。这一步用归纳法逐一确定 $P_n$。
    **结论**：$P_n(t)=\frac{(\lambda t)^n}{n!}\mathrm e^{-\lambda t}$；由泊松分布得 $E[N(t)]=\operatorname{Var}[N(t)]=\lambda t$。 $\square$

泊松流与指数到达间隔等价：$P\{T\le t\}=1-P_0(t)=1-\mathrm e^{-\lambda t}$，故 $T$ 服从参数 $\lambda$ 的指数分布，均值 $1/\lambda$、方差 $1/\lambda^2$。其无记忆性 $P\{T>t+s\mid T>s\}=P\{T>t\}$ 表示「从现在起还要等多久」与已等多久无关，这也是 $M$ 记号的来源。服务时间取参数 $\mu$ 的指数分布时，$E[T]=1/\mu$、$\operatorname{Var}[T]=1/\mu^2$。若 $T$ 是 $k$ 个独立同分布、参数为 $k\mu$ 的指数变量之和，则称 $T$ 服从 $k$ 阶爱尔朗分布，$E[T]=1/\mu$、$\operatorname{Var}[T]=1/(k\mu^2)$；$k=1$ 回到指数分布，$k\to\infty$ 时方差趋于 0、退化为定长分布。

!!! abstract "定义 2.1（生灭过程）"
    若状态取 $n=0,1,2,\dots$，在 $\Delta t$ 内只能从 $n$ 跳到 $n+1$（转移率 $\lambda_n$）或 $n-1$（转移率 $\mu_n$），其余转移概率为 $o(\Delta t)$，则称该状态过程为生灭过程。对 $M/M/1$，$\lambda_n=\lambda$、$\mu_n=\mu$（$n\ge1$）。稳态下各状态的进入率等于离开率，即

    $$ \lambda_n P_n=\mu_{n+1}P_{n+1}\quad(n\ge0), $$

    这称为细致平衡方程；由它递推得 $P_n=P_0\prod_{i=0}^{n-1}\lambda_i/\mu_{i+1}$，再用 $\sum_nP_n=1$ 定出 $P_0$。

## 3. M/M/1 与 M/M/c 模型

标准 $M/M/1$ 假定顾客按泊松流单个到达、顾客源无限、单队且队长不限、单服务台、服务时间独立且服从指数分布，并且到达过程与服务时间相互独立。为避免队列无限增长，需要 $\rho=\lambda/\mu<1$；此时系统存在稳态分布。$M/M/c$ 是单队、$c$ 个独立同率服务台的情形，记 $\rho=\lambda/(c\mu)<1$。

!!! abstract "定理 3.1（M/M/1 的稳态分布）"
    在标准 $M/M/1$ 模型中，$\lambda,\mu>0$ 且 $\rho=\lambda/\mu<1$，则稳态概率存在，且

    $$ P_0=1-\rho,\qquad P_n=(1-\rho)\rho^n\quad(n\ge1). $$

??? note "证明"
    **要证**：$P_0=1-\rho$，且 $P_n=(1-\rho)\rho^n$（$n\ge1$）。
    **已知**：（1）到达为参数 $\lambda$ 的泊松流，服务时间为参数 $\mu$ 的指数分布，两者独立；（2）状态 $n$ 的出生率为 $\lambda_n=\lambda$、死亡率为 $\mu_n=\mu$（$n\ge1$），$\Delta t$ 内发生两次及以上转移的概率为 $o(\Delta t)$；（3）稳态下 $P_n$ 不随时间变化，$\sum_{n\ge0}P_n=1$，且 $\rho<1$。
    **第一步**：由定义 2.1 的细致平衡，$\lambda P_n=\mu P_{n+1}$（$n\ge0$）。这等价于 $n\ge1$ 的平衡方程 $\lambda P_{n-1}+\mu P_{n+1}=(\lambda+\mu)P_n$ 与 $n=0$ 的 $\lambda P_0=\mu P_1$；这一步把稳态条件变成一阶递推。
    **第二步**：由 $\lambda P_0=\mu P_1$ 得 $P_1=\rho P_0$；再由递推 $P_{n+1}=\rho P_n$，归纳得 $P_n=\rho^nP_0$。这一步说明 $P_n$ 只需由 $P_0$ 决定。
    **第三步**：用归一化确定 $P_0$。因 $\rho<1$，$\sum_{n\ge0}\rho^n=1/(1-\rho)$，故 $P_0(1+\rho+\rho^2+\cdots)=P_0/(1-\rho)=1$，于是 $P_0=1-\rho$，代回即可。这一步保证概率总和为 1 并给出唯一常数。
    **结论**：$P_0=1-\rho$，$P_n=(1-\rho)\rho^n$；其中 $P_0$ 是空闲概率，故 $\rho=1-P_0$ 是服务台忙碌（被利用）的概率。 $\square$

!!! abstract "定理 3.2（M/M/1 的运行指标）"
    在定理 3.1 的条件下（$\rho=\lambda/\mu<1$），

    $$ L_s=\frac{\lambda}{\mu-\lambda},\quad L_q=\frac{\rho\lambda}{\mu-\lambda},\quad W_s=\frac{1}{\mu-\lambda},\quad W_q=\frac{\rho}{\mu-\lambda}. $$

??? note "证明"
    **要证**：上述四个运行指标公式。
    **已知**：（1）$P_n=(1-\rho)\rho^n$，$\rho<1$；（2）定理 1.1 的 Little 公式 $L_s=\lambda W_s$、$L_q=\lambda W_q$；（3）平均服务时间为 $1/\mu$，且 $W_s=W_q+1/\mu$。
    **第一步**：计算 $L_s=\sum_{n\ge0}nP_n=(1-\rho)\sum_{n\ge1}n\rho^n$，利用 $\sum_{n\ge1}n\rho^n=\rho/(1-\rho)^2$，得 $L_s=\rho/(1-\rho)=\lambda/(\mu-\lambda)$；这一步直接由分布求期望。
    **第二步**：队列中的顾客数等于系统中顾客数减去正在接受服务的顾客数。服务台忙时有 1 个顾客在服务、空闲时 0 个，故平均在服务人数为 $P\{N\ge1\}=\rho$，于是 $L_q=L_s-\rho=\rho^2/(1-\rho)=\rho\lambda/(\mu-\lambda)$；这一步避免了对 $(n-1)$ 的逐项求和。
    **第三步**：由 Little 公式 $W_s=L_s/\lambda=1/(\mu-\lambda)$；再由 $W_q=W_s-1/\mu$ 得 $W_q=\rho/(\mu-\lambda)$（也可直接用 $W_q=L_q/\lambda$）；这一步把队长换算成时间指标。
    **结论**：四个公式均成立。 $\square$

$M/M/1$ 的逗留时间 $W$ 服从参数 $\mu-\lambda$ 的指数分布，因此超时概率也可计算。容量有限 $M/M/1/N$（最多 $N$ 人，$N=1$ 即损失制）时，稳态概率为

$$ P_0=\frac{1-\rho}{1-\rho^{N+1}},\qquad P_n=\frac{1-\rho}{1-\rho^{N+1}}\rho^n\quad(0\le n\le N,\ \rho\ne1), $$

此时不再要求 $\rho<1$。运行指标为 $L_s=\frac{\rho}{1-\rho}-\frac{(N+1)\rho^{N+1}}{1-\rho^{N+1}}$，$L_q=L_s-(1-P_0)$，有效到达率 $\lambda_e=\lambda(1-P_N)$，$W_s=L_s/\lambda_e$，$W_q=W_s-1/\mu$；$P_N$ 即到达顾客被拒绝的概率（损失率）。

!!! abstract "定理 3.3（M/M/c 的稳态分布）"
    在标准 $M/M/c$ 模型中，$\lambda,\mu>0$，$c$ 个服务台独立工作且每个平均服务率为 $\mu$，令 $\rho=\lambda/(c\mu)<1$。则稳态概率为

    $$ P_0=\left[\sum_{k=0}^{c-1}\frac{(\lambda/\mu)^k}{k!}+\frac{(\lambda/\mu)^c}{c!(1-\rho)}\right]^{-1}, $$

    $$ P_n=\begin{cases}\dfrac{(\lambda/\mu)^n}{n!}P_0,& n\le c,\\[4pt] \dfrac{(\lambda/\mu)^n}{c!\,c^{\,n-c}}P_0,& n>c.\end{cases} $$

??? note "证明"
    **要证**：上述 $P_0$ 与 $P_n$ 的表达式。
    **已知**：（1）到达为参数 $\lambda$ 的泊松流，$c$ 个服务台的服务时间独立且均服从参数 $\mu$ 的指数分布，先到先服务；（2）系统中有 $n$ 个顾客时，正在服务的顾客数为 $\min(n,c)$，总服务率为 $\mu_n=\min(n,c)\mu$；（3）稳态细致平衡 $\lambda P_{n-1}=\mu_n P_n$（$n\ge1$），且 $\sum_{n\ge0}P_n=1$。
    **第一步**：写出各状态的总服务率 $\mu_n=n\mu$（$1\le n\le c$）、$\mu_n=c\mu$（$n>c$）。将 $\lambda P_{n-1}=\mu_n P_n$ 展开，得 $P_1=(\lambda/\mu)P_0$、$P_n=\frac{\lambda}{n\mu}P_{n-1}$（$n\le c$）与 $P_n=\frac{\lambda}{c\mu}P_{n-1}$（$n>c$）；这一步把 $c$ 个服务台并联翻译成分段的服务率。
    **第二步**：由第一段递推得 $P_n=\frac{(\lambda/\mu)^n}{n!}P_0$（$n\le c$）；由第二段递推，每多一个顾客就乘 $\rho=\lambda/(c\mu)$，故 $P_n=\frac{(\lambda/\mu)^c}{c!}\rho^{n-c}P_0=\frac{(\lambda/\mu)^n}{c!c^{n-c}}P_0$（$n>c$）；这一步把全部 $P_n$ 归约到 $P_0$。
    **第三步**：对归一化式分段求和，得 $P_0\left[\sum_{k=0}^{c-1}\frac{(\lambda/\mu)^k}{k!}+\frac{(\lambda/\mu)^c}{c!}\sum_{j\ge0}\rho^j\right]=1$。因 $\rho<1$，几何级数收敛，代入 $\sum_{j\ge0}\rho^j=1/(1-\rho)$ 即得 $P_0$；这一步保证概率总和为 1 并确定常数。
    **结论**：$P_0$ 与 $P_n$ 得证。 $\square$

相应运行指标为 $L_q=\frac{(c\rho)^c\rho}{c!(1-\rho)^2}P_0$，$L_s=L_q+\lambda/\mu$，$W_q=L_q/\lambda$，$W_s=W_q+1/\mu$，等待概率 $P\{N\ge c\}=\frac{(c\rho)^c}{c!(1-\rho)}P_0$。注意 $L_s-L_q=\lambda/\mu$ 与 $c$ 无关，因为平均正在服务的顾客数为 $\rho c=\lambda/\mu$。当 $N=c$（即时制、不允许排队）时，$P_c=\frac{(\lambda/\mu)^c/c!}{\sum_{k=0}^{c}(\lambda/\mu)^k/k!}$ 称为爱尔朗损失公式，此时 $L_q=W_q=0$，$W_s=1/\mu$，$L_s=c\rho(1-P_c)$。多个服务台排成单队（$M/M/c$）比分成 $c$ 个独立 $M/M/1$ 更省等待时间：前者可共享空闲服务台，后者不能。

## 4. M/G/1 与 Pollaczek–Khinchine 公式

当服务时间不服从指数分布时，$M/M/1$ 的推导失效，但泊松到达下队长与等待时间的一阶矩仍有只依赖服务时间前两阶矩的公式。设各顾客服务时间 $T$ 独立同分布，$E[T]<\infty$、$\operatorname{Var}[T]<\infty$，$\rho=\lambda E[T]<1$；恒有 $L_s=L_q+\rho$、$W_s=W_q+E[T]$ 以及 Little 公式。

!!! abstract "定理 4.1（Pollaczek–Khinchine 公式）"
    在 $M/G/1$ 模型中，顾客按参数 $\lambda$ 的泊松流到达，服务时间 $T$ 独立同分布且 $E[T]$、$\operatorname{Var}[T]$ 有限，先到先服务，$\rho=\lambda E[T]<1$。则

    $$ L_s=\rho+\frac{\rho^2+\lambda^2\operatorname{Var}[T]}{2(1-\rho)}, $$

    且 $L_q=L_s-\rho$、$W_s=L_s/\lambda$、$W_q=W_s-E[T]$。

??? note "证明"
    **要证**：$L_s=\rho+\frac{\rho^2+\lambda^2\operatorname{Var}[T]}{2(1-\rho)}$。
    **已知**：（1）到达为参数 $\lambda$ 的泊松流，服务时间 $T$ 独立同分布且 $E[T^2]<\infty$，$\rho=\lambda E[T]<1$；（2）PASTA 性质：泊松到达的到达时刻所见系统状态的分布等于任意时刻的稳态分布；（3）服务台忙碌的概率为 $\rho$，Little 公式 $L_q=\lambda W_q$。
    **第一步**：记 $R$ 为到达时刻正在服务顾客的剩余服务时间（空闲时取 $0$）。在服务台忙的条件下，由平衡剩余寿命公式 $E[R\mid\text{忙}]=E[T^2]/(2E[T])$；乘以忙的概率 $\rho$ 得 $E[R]=\rho E[T^2]/(2E[T])=\lambda E[T^2]/2$。这一步把「到达时还要等当前顾客多久」变成可计算的量。
    **第二步**：由 PASTA，到达顾客的等待时间为 $W_q=R+\sum_{i=1}^{Q}S_i$，其中 $Q$ 是到达时队列中等待的顾客数，$S_i$ 是这些顾客的服务时间。取期望并用独立性与 Little 公式，$E[W_q]=E[R]+E[Q]E[T]=\lambda E[T^2]/2+L_qE[T]=\lambda E[T^2]/2+\rho W_q$；这一步建立等待时间与剩余服务时间的线性关系。
    **第三步**：解出 $W_q=\lambda E[T^2]/(2(1-\rho))$，于是 $L_q=\lambda W_q=\frac{\lambda^2E[T^2]}{2(1-\rho)}=\frac{\lambda^2\operatorname{Var}[T]+\rho^2}{2(1-\rho)}$，最后 $L_s=L_q+\rho$；这一步用 $E[T^2]=\operatorname{Var}[T]+E[T]^2$ 化成题述形式。
    **结论**：$L_s=\rho+\frac{\rho^2+\lambda^2\operatorname{Var}[T]}{2(1-\rho)}$，其余指标由 $L_q=L_s-\rho$ 与 Little 公式得到。 $\square$

P-K 公式说明：平均服务时间固定时，服务时间的方差越大，队列越长。$M/D/1$ 中 $\operatorname{Var}[T]=0$，$L_s=\rho+\frac{\rho^2}{2(1-\rho)}$，在相同均值下等待最小；$M/M/1$ 中 $\operatorname{Var}[T]=1/\mu^2$，代回恰得 $L_s=\rho/(1-\rho)$。因此只比较期望而忽略方差会误判等待水平；各指标都是期望值，并不完全反映分布的尾部。

## 5. 经济分析与随机模拟

排队系统的设计分两类：静态最优指选择服务率、服务台数、容量等使长期费用最小；动态最优指在给定系统上安排服务次序、控制接入以优化目标。静态问题通常把单位时间的服务成本与顾客等待损失相加。

对标准 $M/M/1$，取 $z(\mu)=c_s\mu+c_wL_s(\mu)=c_s\mu+\frac{c_w\lambda}{\mu-\lambda}$，其中 $c_s$ 是服务成本系数、$c_w$ 是每顾客单位时间等待损失。求导并令其为零：

$$ \frac{\mathrm dz}{\mathrm d\mu}=c_s-\frac{c_w\lambda}{(\mu-\lambda)^2}=0 \quad\Longrightarrow\quad \mu^*=\lambda+\sqrt{\frac{c_w\lambda}{c_s}}, $$

取正根以保证 $\mu>\lambda$；又 $z''(\mu)>0$，故为极小点。这是一维连续优化，更多方法见[最优化](../opt/index.md)与[非线性规划](nonlinear-programming.md)。容量有限时用利润 $z=\lambda(1-P_N)G-c_s\mu$，令导数为零得关于 $\rho$ 的方程，需数值求解。

当服务台数 $c$ 为整数时用边际分析：设每台单位时间成本 $c_s'$、每顾客单位时间等待损失 $c_w$，$z(c)=c_s'c+c_wL(c)$。最小点满足

$$ L(c^*)-L(c^*+1)\le \frac{c_s'}{c_w}\le L(c^*-1)-L(c^*), $$

其中 $L(c)$ 取 $L_s(c)$ 或 $L_q(c)$。逐个计算相邻差并定位阈值即可。例如若 $\lambda/\mu=1.92$、$c_s'/c_w=0.667$，查表得 $L_s(2)=21.61$、$L_s(3)=2.68$、$L_s(4)=2.07$、$L_s(5)=1.95$；由 $L_s(3)-L_s(4)=0.61\le0.667\le L_s(2)-L_s(3)=18.93$，得 $c^*=3$。

若到达间隔或服务时间的分布无法写成解析形式，或模型不具备泊松/指数的 Markov 性，就要用随机模拟。核心是逆变换抽样：若 $U\sim U(0,1)$、$F$ 为某随机变量的分布函数，则 $X=F^{-1}(U)$ 有分布 $F$；离散情形按累积概率把 $[0,1)$ 分成区间，随机数落入哪段就取哪段对应的值。例如到达数 $0,1,2,3,4,5$ 的概率为 $0.23,0.30,0.30,0.10,0.05,0.02$ 时，累积概率为 $0.23,0.53,0.83,0.93,0.98,1.00$，随机数 66 对应到达 2 车、96 对应 4 车。

模拟时先设若干天为预热期（warm-up），丢弃这段以消除初始状态的影响；再记录所需指标（如每天推迟卸货车数）并取长期平均。模拟运行越长，结果越准确，但结果只是数值估计，不能给出解析表达式。相关工具分通用软件与专用软件两类，也可在电子表格中用随机数函数与公式表实现。

## 例题

!!! example "例 3.1（M/M/1 手术室）"
    某手术室只有一台手术台，病人按参数 $\lambda=2.1$ 人/小时的泊松流到达，手术时间服从参数 $\mu=2.5$ 人/小时的指数分布。求空闲率、队长、排队长、逗留时间与等待时间，并解释 $\rho$。

    ??? note "解答"
        $\rho=\lambda/\mu=2.1/2.5=0.84$，即手术室有 $84\%$ 的时间在忙、$16\%$ 空闲。
        由定理 3.2，$L_s=\frac{2.1}{2.5-2.1}=5.25$（人），$L_q=0.84\times5.25=4.41$（人）；
        $W_s=\frac{1}{2.5-2.1}=2.5$（小时），$W_q=\frac{0.84}{2.5-2.1}=2.1$（小时）。

!!! example "例 3.2（M/M/3 售票处）"
    售票处有 3 个窗口，顾客按 $\lambda=0.9$ 人/分钟的泊松流到达，排成一队依次向空闲窗口购票；每窗口服务率 $\mu=0.4$ 人/分钟，服务时间为指数分布。求 $P_0$、$L_q$、$L_s$、$W_q$、$W_s$ 和到达后需等待的概率。

    ??? note "解答"
        $c=3$，$\lambda/\mu=2.25$，$\rho=0.9/(3\times0.4)=0.75<1$。由定理 3.3，

        $$ P_0=\left[1+2.25+\frac{2.25^2}{2!}+\frac{2.25^3}{3!(1-0.75)}\right]^{-1}=0.0748. $$

        $L_q=\frac{(2.25)^3\times0.75}{3!\times(0.25)^2}\times0.0748=1.70$，$L_s=1.70+2.25=3.95$；
        $W_q=1.70/0.9=1.89$ 分钟，$W_s=1.89+1/0.4=4.39$ 分钟；
        需等待即 $n\ge3$，概率 $P\{N\ge3\}=\frac{(2.25)^3}{3!\times0.25}\times0.0748=0.57$。
        若改成 3 个各自成队的 $M/M/1$（每个 $\lambda/3=0.3$），则每个子系统 $W_q=0.75/(0.4-0.3)=7.5$ 分钟，远大于单队时的 $1.89$ 分钟，可见单队共享服务台更优。

!!! example "例 4.1（M/G/1 的平移指数服务时间）"
    顾客按 $\lambda=0.4$ 人/分钟的泊松流到达一个服务台，服务时间 $T=1+X$，其中 $X$ 服从均值为 1 分钟的指数分布。求平均逗留时间与平均等待时间。

    ??? note "解答"
        $E[T]=1+E[X]=2$（分钟），$\operatorname{Var}[T]=\operatorname{Var}[X]=1$，故 $\rho=0.4\times2=0.8$。由定理 4.1，

        $$ L_s=0.8+\frac{0.8^2+0.4^2\times1}{2(1-0.8)}=0.8+2=2.8, $$

        $L_q=L_s-\rho=2$，$W_s=L_s/\lambda=7$ 分钟，$W_q=L_q/\lambda=5$ 分钟。
        若误用 $M/M/1$（取同均值 $\mu=0.5$），会得 $W_s=1/(0.5-0.4)=10$ 分钟，偏高；差异来自两种服务时间方差不同。

## 习题

1. 某单人理发店顾客按 $\lambda=3$ 人/小时的泊松流到达，理发时间服从均值为 15 分钟的指数分布。求 $P_0$、$L_s$、$W_s$；若店主希望平均逗留时间不超过 1.25 小时且 $\mu$ 不变，$\lambda$ 至多能提高多少？
2. 单人理发馆有 6 把等待椅，加上理发椅共可容纳 7 人，满员后到达的顾客离开。取 $\lambda=3$ 人/小时、$\mu=4$ 人/小时，即 $M/M/1/7$。求 $P_0$、$L_s$、$L_q$、有效到达率 $\lambda_e$、$W_s$ 与损失率 $P_7$。
3. 某检验中心顾客按 $\lambda=48$ 次/天的泊松流到达，每次检验停工损失 $c_w=6$ 元，每设 1 名检验员每天成本 $c_s'=4$ 元，每名检验员平均服务率 $\mu=25$ 次/天。已知 $c=2,3,4,5$ 时 $L_s$ 分别为 $21.61,2.68,2.07,1.95$，用边际分析决定最优检验员数 $c^*$。
4. 某服务台顾客按 $\lambda=4$ 人/小时到达，平均服务时间为 6 分钟。分别就（a）定长服务时间 $M/D/1$ 与（b）指数服务时间 $M/M/1$ 求 $L_s$、$L_q$、$W_s$、$W_q$，并比较。

??? note "习题答案"
    1. $\mu=4$，$\rho=3/4=0.75$，$P_0=0.25$，$L_s=\rho/(1-\rho)=3$，$W_s=1/(4-3)=1$ 小时。要使 $W_s\le1.25$，需 $1/(4-\lambda)\le1.25$，即 $\lambda\le3.2$，故 $\lambda$ 至多提高 $0.2$ 人/小时。
    2. $N=7$，$\rho=0.75$；$P_0=(1-0.75)/(1-0.75^8)=0.2778$；$L_s=\frac{0.75}{0.25}-\frac{8\times0.75^8}{1-0.75^8}=2.11$；$L_q=2.11-(1-0.2778)=1.39$；$\lambda_e=\mu(1-P_0)=4\times0.7222=2.89$ 人/小时；$W_s=L_s/\lambda_e=0.73$ 小时（约 $43.8$ 分钟）；$P_7=0.75^7P_0\approx0.037$，损失率约 $3.7\%$。
    3. 阈值 $c_s'/c_w=4/6\approx0.667$。相邻差为 $L_s(2)-L_s(3)=18.93$、$L_s(3)-L_s(4)=0.61$、$L_s(4)-L_s(5)=0.12$；因 $0.61\le0.667\le18.93$，落在 $c^*=3$ 对应的区间，故最优检验员数为 $3$。
    4. $\rho=4\times0.1=0.4$。（a）$\operatorname{Var}[T]=0$，$L_s=0.4+\frac{0.4^2}{2\times0.6}=0.533$，$L_q=0.133$，$W_s=0.533/4$ 小时 $=8$ 分钟，$W_q=2$ 分钟。（b）$\operatorname{Var}[T]=1/10^2=0.01$，$L_s=0.4+\frac{0.16+16\times0.01}{2\times0.6}=0.667$，$L_q=0.267$，$W_s=10$ 分钟，$W_q=4$ 分钟。服务时间越有规律，等待越短。

## 相关页面

- [运筹学总览](index.md)
- [动态规划（多阶段决策）](dynamic-programming-or.md)
- [决策分析](decision-analysis.md)
- [最优化](../opt/index.md)
- [非线性规划](nonlinear-programming.md)
- [图论](../graph/index.md)
- [动态规划](../../cs/algo/dp.md)
