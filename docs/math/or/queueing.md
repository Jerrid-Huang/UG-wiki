# 排队论

排队论（queueing theory）研究顾客随机到达、随机服务时队长的概率规律，以及服务台数量、服务率与容量的经济决策。本页按“系统要素 → 到达与服务过程 → 稳态指标 → 服务时间一般化 → 经济分析与模拟”的路线，给出 Kendall 记号与 Little 公式，再建立 $M/M/1$、$M/M/c$ 与 $M/G/1$ 的稳态结果。结论是稳态概率、$L_s,L_q,W_s,W_q$ 等平均指标及最优服务率与最优服务台数；一切公式以稳态存在为前提：无限容量时要求 $\rho<1$，有限容量时任何 $\rho$ 都有稳态分布。

!!! tip "前置与后续"
    前置：[Poisson 过程](../probability/poisson.md)中的泊松流、指数分布与无记忆性，[最优化](../opt/index.md)中的一元极值。后续：[存储论](inventory.md)与[决策分析](decision-analysis.md)分别承接等待费用与风险决策；多阶段决策对照[动态规划（多阶段决策）](dynamic-programming-or.md)，算法视角见[动态规划](../../cs/algo/dp.md)，图论背景见[图论](../graph/index.md)。本区目录见[运筹学](index.md)。

## 1. 排队系统要素与 Kendall 记号

排队系统由输入过程、排队规则和服务机构三部分组成：顾客到达时若服务台全忙，可立即离开（损失制）或排队等待（等待制），等待次序常见先到先服务（FCFS）、后到先服务与优先权服务。

!!! abstract "定义 1.1（排队系统的 Kendall 记号）"
    模型记为 $X/Y/Z/A/B/C$：$X$ 为到达间隔分布，$Y$ 为服务时间分布，$Z$ 为并列服务台数，$A$ 为系统容量，$B$ 为顾客源规模，$C$ 为服务规则。常用 $M$（无记忆，即泊松到达或指数服务）、$D$（确定型）、$E_k$（$k$ 阶爱尔朗分布）、$GI$（一般独立间隔）、$G$（一般服务时间）。省略后三项时默认 $A=\infty$、$B=\infty$、$C=\mathrm{FCFS}$，如 $M/M/1$ 与 $M/M/c$。

!!! abstract "定义 1.2（系统状态与性能指标）"
    系统状态为系统中的顾客数，记随机变量 $N$ 为当前顾客数，稳态概率为 $P_n=P\{N=n\}$（$n=0,1,2,\dots$）。$\lambda$ 为平均到达率，$\mu$ 为单个服务台的平均服务率，$c$ 为服务台数，$\rho=\lambda/(c\mu)$ 为服务强度（$c=1$ 时 $\rho=\lambda/\mu$），$\lambda_e$ 为有效到达率（单位时间实际进入并被服务的平均顾客数；无容量限制时 $\lambda_e=\lambda$）。$L_s$ 为系统内平均顾客数，$L_q$ 为队列中平均等待顾客数，$W_s$ 为平均逗留时间，$W_q$ 为平均等待时间，$P_0$ 为系统空闲概率；无限容量时服务台的平均利用率等于 $\rho$。

!!! abstract "定理 1.1（Little 公式，Little's law）"
    在稳态下，若平均到达率为 $\lambda_e$，则 $L_s=\lambda_e W_s$，$L_q=\lambda_e W_q$；对无容量限制的系统 $\lambda_e=\lambda$。

??? note "证明"
    **要证**：稳态下 $L_s=\lambda_e W_s$，$L_q=\lambda_e W_q$。
    **已知**：稳态下到达率与平均停留时间的极限存在；$[0,T]$ 内进入系统的顾客数为 $N(T)$，第 $i$ 个顾客的逗留时间为 $W_i$。
    **第一步**：记 $N(t)$ 为 $t$ 时刻系统内顾客数，则从顾客视角累加的逗留时间与 $\int_0^T N(t)\,\mathrm dt$ 相等（忽略至多一个顾客的端点项）。
    **第二步**：两边除以 $T$，左端写成 $\frac{N(T)}{T}\cdot\frac{1}{N(T)}\sum_{i=1}^{N(T)}W_i$，右端是 $N(t)$ 的时间平均。
    **第三步**：令 $T\to\infty$，由大数定律与稳态假设，$N(T)/T\to\lambda_e$、$\frac1{N(T)}\sum W_i\to W_s$、时间平均 $\to L_s$，故 $L_s=\lambda_e W_s$；对队列重复论证得 $L_q=\lambda_e W_q$。
    **结论**：两式成立，后文用它把队长换算为时间指标。 $\square$

## 2. 到达、服务与生灭过程

泊松流在不相交区间内的到达数独立，$[0,t)$ 内到达数 $N(t)$ 服从均值 $\lambda t$ 的泊松分布，间隔时间服从均值 $1/\lambda$、方差 $1/\lambda^2$ 的指数分布；无记忆性表示“还要等多久”与已等多久无关。服务时间取均值 $1/\mu$、方差 $1/\mu^2$ 的指数分布时，系统具有 Markov 性；若服务时间由 $k$ 个独立同分布、参数为 $k\mu$ 的指数阶段串联而成，则服从 $k$ 阶爱尔朗分布，均值 $1/\mu$、方差 $1/(k\mu^2)$，$k=1$ 回到指数分布，$k\to\infty$ 退化为定长。

泊松到达还有一个常用性质：PASTA（Poisson arrivals see time averages），即泊松到达时刻所见的系统状态分布等于任意时刻的稳态分布。

!!! abstract "定义 2.1（生灭过程，birth–death process）"
    若状态为 $n=0,1,2,\dots$，在 $\Delta t$ 内只能以速率 $\lambda_n$ 从 $n$ 跳到 $n+1$ 或以速率 $\mu_n$ 从 $n$ 跳到 $n-1$（$n=0$ 时只有上行），其余转移概率为 $o(\Delta t)$，则称该过程为生灭过程。对 $M/M/1$，$\lambda_n=\lambda$（$n\ge0$）、$\mu_n=\mu$（$n\ge1$）；对 $M/M/c$，$\lambda_n=\lambda$、$\mu_n=\min(n,c)\mu$（$n\ge1$）。

!!! abstract "定理 2.1（生灭过程的稳态分布）"
    设生灭过程的状态空间为 $n=0,1,2,\dots$，$\lambda_n>0$ 且 $\mu_n>0$（$n\ge1$），且过程正常返，稳态分布为 $\{P_n\}$。则细致平衡成立：

    $$ \lambda_nP_n=\mu_{n+1}P_{n+1}\quad(n\ge0), $$

    从而 $P_n=P_0\prod_{i=0}^{n-1}\lambda_i/\mu_{i+1}$，$P_0$ 由 $\sum_nP_n=1$ 确定。

??? note "证明"
    **要证**：$\lambda_nP_n=\mu_{n+1}P_{n+1}$（$n\ge0$）以及由此得到的递推与归一化。
    **已知**：稳态下每个状态的离开率等于进入率：$n=0$ 时为 $\lambda_0P_0=\mu_1P_1$，$n\ge1$ 时为 $\lambda_nP_n+\mu_nP_n=\lambda_{n-1}P_{n-1}+\mu_{n+1}P_{n+1}$。
    **第一步**：$n=0$ 的全局平衡式即细致平衡 $\lambda_0P_0=\mu_1P_1$。
    **第二步**：设 $\lambda_{n-1}P_{n-1}=\mu_nP_n$ 成立，代入 $n$ 的全局平衡式并消去 $\mu_nP_n$，得 $\lambda_nP_n=\mu_{n+1}P_{n+1}$；由归纳法对所有 $n\ge0$ 成立。
    **第三步**：反复使用细致平衡得 $P_n=P_0\prod_{i=0}^{n-1}\lambda_i/\mu_{i+1}$，再由 $\sum_nP_n=1$ 定出 $P_0$。
    **结论**：细致平衡与递推式成立，后文用它求各模型的稳态分布。 $\square$

## 3. M/M/1 与 M/M/c 模型

标准 $M/M/1$ 假定顾客按泊松流单个到达、顾客源无限、队长不限、单服务台、服务时间独立且服从指数分布，且到达与服务独立；为保证稳态，需要 $\rho=\lambda/\mu<1$。$M/M/c$ 为单队、$c$ 个独立同率服务台，记 $\rho=\lambda/(c\mu)<1$。

!!! abstract "定理 3.1（M/M/1 的稳态分布与运行指标）"
    在标准 $M/M/1$ 模型中，$\lambda,\mu>0$ 且 $\rho=\lambda/\mu<1$，则稳态概率与运行指标为

    $$ P_0=1-\rho,\qquad P_n=(1-\rho)\rho^n\ (n\ge1), $$

    $$ L_s=\frac{\lambda}{\mu-\lambda},\quad L_q=\frac{\rho\lambda}{\mu-\lambda},\quad W_s=\frac{1}{\mu-\lambda},\quad W_q=\frac{\rho}{\mu-\lambda}. $$

??? note "证明"
    **要证**：上述 $P_0,P_n$ 与四个运行指标。
    **已知**：到达率 $\lambda$、服务率 $\mu$，由定理 2.1 的细致平衡 $\lambda P_n=\mu P_{n+1}$（$n\ge0$），且 $\sum_{n\ge0}P_n=1$、$\rho<1$。
    **第一步**：由 $\lambda P_0=\mu P_1$ 得 $P_1=\rho P_0$，递推得 $P_n=\rho^nP_0$；由 $\sum_{n\ge0}\rho^n=1/(1-\rho)$ 与归一化得 $P_0=1-\rho$，代回得 $P_n=(1-\rho)\rho^n$。
    **第二步**：$L_s=\sum_{n\ge0}nP_n=(1-\rho)\sum_{n\ge1}n\rho^n=\rho/(1-\rho)=\lambda/(\mu-\lambda)$；平均正在服务的顾客数为 $P\{N\ge1\}=\rho$，故 $L_q=L_s-\rho=\rho^2/(1-\rho)=\rho\lambda/(\mu-\lambda)$。
    **第三步**：由定理 1.1，$W_s=L_s/\lambda=1/(\mu-\lambda)$；又 $W_q=W_s-1/\mu=\rho/(\mu-\lambda)$。
    **结论**：稳态分布与四个指标成立，$P_0$ 是空闲概率、$\rho=1-P_0$ 是服务台忙的概率。 $\square$

!!! abstract "定理 3.2（M/M/1 的逗留时间分布）"
    在定理 3.1 的条件下，顾客在系统中的逗留时间 $W$ 服从参数 $\mu-\lambda$ 的指数分布，即 $P\{W>t\}=\mathrm e^{-(\mu-\lambda)t}$（$t\ge0$），特别地 $E[W]=1/(\mu-\lambda)$。

??? note "证明"
    **要证**：$W$ 服从参数 $\mu-\lambda$ 的指数分布。
    **已知**：定理 3.1 的 $P_n=(1-\rho)\rho^n$；服务时间独立且服从参数 $\mu$ 的指数分布；PASTA 表明到达时系统内有 $n$ 人的概率为 $P_n$。
    **第一步**：到达时系统内有 $n$ 人，则该顾客的逗留时间是 $n+1$ 个独立指数服务时间之和，故对 $s>0$ 有 $E[\mathrm e^{-sW}\mid N=n]=(\mu/(\mu+s))^{n+1}$。
    **第二步**：对 $n$ 求和得 $E[\mathrm e^{-sW}]=\sum_{n\ge0}(1-\rho)\rho^n(\mu/(\mu+s))^{n+1}=\frac{(1-\rho)\mu}{\mu+s-\rho\mu}=\frac{\mu-\lambda}{\mu-\lambda+s}$。
    **第三步**：上式是参数 $\mu-\lambda$ 的指数分布的拉普拉斯变换，由唯一性得 $W$ 服从该指数分布，故 $P\{W>t\}=\mathrm e^{-(\mu-\lambda)t}$ 且 $E[W]=1/(\mu-\lambda)$。
    **结论**：$W$ 服从参数 $\mu-\lambda$ 的指数分布，与定理 3.1 的 $W_s$ 一致，可用于计算超时概率。 $\square$

!!! abstract "定理 3.3（M/M/1/N 的稳态分布与运行指标）"
    在容量为 $N$ 的 $M/M/1/N$ 模型中，$\lambda,\mu>0$，不要求 $\rho<1$。当 $\rho\ne1$ 时

    $$ P_0=\frac{1-\rho}{1-\rho^{N+1}},\qquad P_n=\frac{1-\rho}{1-\rho^{N+1}}\rho^n\quad(0\le n\le N), $$

    且 $\lambda_e=\lambda(1-P_N)$，$L_s=\frac{\rho}{1-\rho}-\frac{(N+1)\rho^{N+1}}{1-\rho^{N+1}}$，$L_q=L_s-\lambda_e/\mu$，$W_s=L_s/\lambda_e$，$W_q=W_s-1/\mu$；$P_N$ 是到达顾客被拒绝的概率，$\rho=1$ 时取 $\rho\to1$ 的极限。

??? note "证明"
    **要证**：上述稳态概率与运行指标。
    **已知**：系统容量为 $N$，状态 $0\le n\le N$；$n<N$ 时仍有到达率 $\lambda$，$n=N$ 时到达者被拒绝；由定理 2.1，细致平衡 $\lambda P_n=\mu P_{n+1}$（$0\le n\le N-1$），$\sum_{n=0}^NP_n=1$。
    **第一步**：由细致平衡得 $P_n=\rho^nP_0$（$0\le n\le N$），归一化 $P_0\sum_{n=0}^N\rho^n=1$ 给出 $P_0=(1-\rho)/(1-\rho^{N+1})$（$\rho\ne1$）。
    **第二步**：$L_s=\sum_{n=0}^NnP_n$ 用等比级数求和得 $L_s=\frac{\rho}{1-\rho}-\frac{(N+1)\rho^{N+1}}{1-\rho^{N+1}}$；平均正在服务的顾客数为 $1-P_0=\lambda_e/\mu$，故 $L_q=L_s-\lambda_e/\mu$。
    **第三步**：有效到达率是未被拒绝的平均到达率 $\lambda_e=\lambda(1-P_N)$，由定理 1.1 得 $W_s=L_s/\lambda_e$、$W_q=L_s/\lambda_e-1/\mu$。
    **结论**：有限容量下的概率与指标成立，$\rho=1$ 时由连续性取极限。 $\square$

!!! abstract "定理 3.4（M/M/c 的稳态分布与运行指标）"
    在标准 $M/M/c$ 模型中，$\lambda,\mu>0$，$\rho=\lambda/(c\mu)<1$，则

    $$ P_0=\left[\sum_{k=0}^{c-1}\frac{(\lambda/\mu)^k}{k!}+\frac{(\lambda/\mu)^c}{c!(1-\rho)}\right]^{-1}, $$

    $$ P_n=\begin{cases}\dfrac{(\lambda/\mu)^n}{n!}P_0,& n\le c,\\[4pt] \dfrac{(\lambda/\mu)^n}{c!\,c^{\,n-c}}P_0,& n>c,\end{cases} $$

    且 $L_q=\frac{(\lambda/\mu)^c\rho}{c!(1-\rho)^2}P_0$，$L_s=L_q+\lambda/\mu$，$W_q=L_q/\lambda$，$W_s=W_q+1/\mu$，等待概率 $P\{N\ge c\}=\frac{(c\rho)^c}{c!(1-\rho)}P_0$。

??? note "证明"
    **要证**：上述 $P_0$、$P_n$ 与运行指标。
    **已知**：到达率 $\lambda$，$c$ 个服务台各自服务率 $\mu$，故 $\mu_n=n\mu$（$1\le n\le c$）、$\mu_n=c\mu$（$n>c$）；由定理 2.1，细致平衡 $\lambda P_{n-1}=\mu_nP_n$（$n\ge1$），$\sum_nP_n=1$，$\rho<1$。
    **第一步**：由递推得 $P_n=\frac{(\lambda/\mu)^n}{n!}P_0$（$n\le c$），以及 $P_n=\frac{(\lambda/\mu)^c}{c!}\rho^{n-c}P_0=\frac{(\lambda/\mu)^n}{c!c^{n-c}}P_0$（$n>c$）。
    **第二步**：归一化分段求和得 $P_0\left[\sum_{k=0}^{c-1}\frac{(\lambda/\mu)^k}{k!}+\frac{(\lambda/\mu)^c}{c!}\sum_{j\ge0}\rho^j\right]=1$，用 $\sum_{j\ge0}\rho^j=1/(1-\rho)$ 得 $P_0$ 的表达式。
    **第三步**：$L_q=\sum_{n>c}(n-c)P_n=P_0\frac{(\lambda/\mu)^c}{c!}\sum_{j\ge1}j\rho^j=\frac{(\lambda/\mu)^c\rho}{c!(1-\rho)^2}P_0$；平均正在服务的顾客数为 $c\rho=\lambda/\mu$，故 $L_s=L_q+\lambda/\mu$，再由定理 1.1 得 $W_q,W_s$，而 $P\{N\ge c\}=\sum_{n\ge c}P_n=\frac{(c\rho)^c}{c!(1-\rho)}P_0$。
    **结论**：各概率与指标成立；$L_s-L_q=\lambda/\mu$ 与 $c$ 无关。 $\square$

当容量 $N=c$（不允许排队）时，$P_c=\frac{(\lambda/\mu)^c/c!}{\sum_{k=0}^{c}(\lambda/\mu)^k/k!}$ 称为爱尔朗损失公式，此时 $L_q=W_q=0$、$W_s=1/\mu$、$L_s=c\rho(1-P_c)$。单队共享 $c$ 个服务台（$M/M/c$）比分成 $c$ 个独立 $M/M/1$ 更省等待时间，因为前者可共享空闲服务台。

## 4. M/G/1 与 Pollaczek–Khinchine 公式

服务时间不服从指数分布时，$M/M/1$ 的推导失效，但泊松到达下队长与等待时间的一阶矩只依赖服务时间前两阶矩。设各顾客服务时间 $T$ 独立同分布，$E[T]<\infty$、$\operatorname{Var}[T]<\infty$，$\rho=\lambda E[T]<1$；恒有 $L_s=L_q+\rho$、$W_s=W_q+E[T]$ 与 Little 公式。

!!! abstract "定理 4.1（Pollaczek–Khinchine 公式）"
    在 $M/G/1$ 模型中，顾客按参数 $\lambda$ 的泊松流到达，服务时间 $T$ 独立同分布且 $E[T]$、$\operatorname{Var}[T]$ 有限，先到先服务，$\rho=\lambda E[T]<1$。则

    $$ L_s=\rho+\frac{\rho^2+\lambda^2\operatorname{Var}[T]}{2(1-\rho)}, $$

    且 $L_q=L_s-\rho$、$W_s=L_s/\lambda$、$W_q=W_s-E[T]$。

??? note "证明"
    **要证**：$L_s=\rho+\frac{\rho^2+\lambda^2\operatorname{Var}[T]}{2(1-\rho)}$。
    **已知**：到达为参数 $\lambda$ 的泊松流，服务时间 $T$ 独立同分布且 $E[T^2]<\infty$，$\rho=\lambda E[T]<1$；PASTA；服务台忙的概率为 $\rho$，Little 公式 $L_q=\lambda W_q$。
    **第一步**：记到达时正在服务顾客的剩余服务时间为 $R$（空闲取 $0$）。忙时由平衡剩余寿命公式 $E[R\mid\text{忙}]=E[T^2]/(2E[T])$，故 $E[R]=\rho\cdot E[T^2]/(2E[T])=\lambda E[T^2]/2$。
    **第二步**：由 PASTA，到达顾客等待时间等于 $R$ 加上队列中 $Q$ 个顾客的服务时间；取期望并用独立性，$E[W_q]=E[R]+L_qE[T]=\lambda E[T^2]/2+\rho W_q$。
    **第三步**：解出 $W_q=\lambda E[T^2]/(2(1-\rho))$，于是 $L_q=\lambda W_q=\frac{\lambda^2\operatorname{Var}[T]+\rho^2}{2(1-\rho)}$，$L_s=L_q+\rho$，其中用了 $E[T^2]=\operatorname{Var}[T]+E[T]^2$。
    **结论**：P–K 公式成立，其余指标由 $L_q=L_s-\rho$ 与 Little 公式得到。 $\square$

P–K 公式表明：平均服务时间固定时，服务时间方差越大，队列越长。$M/D/1$ 中 $\operatorname{Var}[T]=0$，$L_s=\rho+\rho^2/[2(1-\rho)]$，等待最小；$M/M/1$ 中 $\operatorname{Var}[T]=1/\mu^2$，代回恰得 $L_s=\rho/(1-\rho)$。只比较期望而忽略方差会误判等待水平；且各指标都是期望值，不完全反映尾部。

## 5. 经济分析与随机模拟

静态设计选择服务率、服务台数或容量使长期费用最小；动态设计在给定系统上安排服务次序、控制接入。静态问题通常把单位时间的服务成本与顾客等待损失相加。

对标准 $M/M/1$，取 $z(\mu)=c_s\mu+c_wL_s(\mu)=c_s\mu+\frac{c_w\lambda}{\mu-\lambda}$，其中 $c_s$ 为服务成本系数、$c_w$ 为每顾客单位时间等待损失。求导得

$$ \mu^*=\lambda+\sqrt{\frac{c_w\lambda}{c_s}}, $$

取正根以保证 $\mu^*>\lambda$；又 $z''(\mu)>0$，故为极小点。容量有限时用利润 $z=\lambda(1-P_N)G-c_s\mu$（$G$ 为每服务一个顾客的收益），令导数为零得关于 $\rho$ 的方程，需数值求解；连续寻优的方法见[非线性规划](nonlinear-programming.md)。

服务台数 $c$ 为整数时用边际分析。设每台单位时间成本 $c_s'$、每顾客单位时间等待损失 $c_w$，$z(c)=c_s'c+c_wL(c)$（$L$ 取 $L_s$ 或 $L_q$），最小点满足

$$ L(c^*)-L(c^*+1)\le \frac{c_s'}{c_w}\le L(c^*-1)-L(c^*), $$

逐个计算相邻差并定位阈值即可。

分布无法解析或模型不具 Markov 性时用随机模拟。核心是逆变换抽样（inverse transform sampling）：若 $U\sim U(0,1)$、$F$ 为分布函数，则 $X=F^{-1}(U)$ 有分布 $F$；离散情形按累积概率把 $[0,1)$ 分成区间，随机数落入哪段就取哪段对应的值。模拟时先设预热期（warm-up），丢弃这段以消除初始状态影响，再记录指标并取长期平均；运行越长估计越准，但只给出数值估计而非解析表达式。

## 例题

!!! example "例 3.1（M/M/3 售票处）"
    售票处有 3 个窗口，顾客按 $\lambda=0.9$ 人/分钟的泊松流到达，排成一队依次向空闲窗口购票；每窗口服务率 $\mu=0.4$ 人/分钟，服务时间为指数分布。求 $P_0$、$L_q$、$L_s$、$W_q$、$W_s$ 和到达后需等待的概率。

??? note "解答"
    $c=3$，$\lambda/\mu=2.25$，$\rho=0.9/(3\times0.4)=0.75<1$。由定理 3.4，

    $$ P_0=\left[1+2.25+\frac{2.25^2}{2!}+\frac{2.25^3}{3!(1-0.75)}\right]^{-1}=0.0748. $$

    $L_q=\frac{2.25^3\times0.75}{3!\times0.25^2}\times0.0748=1.70$，$L_s=1.70+2.25=3.95$；$W_q=1.70/0.9=1.89$ 分钟，$W_s=1.89+1/0.4=4.39$ 分钟；需等待概率 $P\{N\ge3\}=\frac{2.25^3}{3!\times0.25}\times0.0748=0.57$。若改成 3 个各自成队的 $M/M/1$（每个 $\lambda/3=0.3$），每个子系统 $W_q=0.75/(0.4-0.3)=7.5$ 分钟，远大于单队时的 $1.89$ 分钟，可见单队共享服务台更优。

!!! example "例 4.1（M/G/1 的平移指数服务时间）"
    顾客按 $\lambda=0.4$ 人/分钟的泊松流到达一个服务台，服务时间 $T=1+X$，其中 $X$ 服从均值为 1 分钟的指数分布。求平均逗留时间与平均等待时间。

??? note "解答"
    $E[T]=1+E[X]=2$ 分钟，$\operatorname{Var}[T]=\operatorname{Var}[X]=1$，故 $\rho=0.4\times2=0.8$。由定理 4.1，

    $$ L_s=0.8+\frac{0.8^2+0.4^2\times1}{2(1-0.8)}=2.8, $$

    $L_q=L_s-\rho=2$，$W_s=L_s/\lambda=7$ 分钟，$W_q=L_q/\lambda=5$ 分钟。若误用同均值的 $M/M/1$（$\mu=0.5$），得 $W_s=1/(0.5-0.4)=10$ 分钟，偏高；差异来自两种服务时间的方差不同。

## 习题

1. 单人理发馆有 6 把等待椅，加上理发椅共可容纳 7 人，满员后到达的顾客离开。取 $\lambda=3$ 人/小时、$\mu=4$ 人/小时，即 $M/M/1/7$。求 $P_0$、$L_s$、$L_q$、有效到达率 $\lambda_e$、$W_s$ 与损失率 $P_7$。
2. 某检验中心顾客按 $\lambda=48$ 次/天的泊松流到达，每次检验停工损失 $c_w=6$ 元，每设 1 名检验员每天成本 $c_s'=4$ 元，每名检验员平均服务率 $\mu=25$ 次/天。已知 $c=2,3,4,5$ 时 $L_s$ 分别为 $21.61,2.68,2.07,1.95$，用边际分析决定最优检验员数 $c^*$。

??? note "习题答案"
    **1.** $N=7$，$\rho=0.75$；$P_0=(1-0.75)/(1-0.75^8)=0.2778$；$L_s=\frac{0.75}{0.25}-\frac{8\times0.75^8}{1-0.75^8}=2.11$；$L_q=2.11-(1-0.2778)=1.39$；$\lambda_e=\mu(1-P_0)=4\times0.7222=2.89$ 人/小时；$W_s=L_s/\lambda_e=0.73$ 小时（约 $43.8$ 分钟）；$P_7=0.75^7P_0\approx0.037$，损失率约 $3.7\%$。

    **2.** 阈值 $c_s'/c_w=4/6\approx0.667$。相邻差为 $L_s(2)-L_s(3)=18.93$、$L_s(3)-L_s(4)=0.61$、$L_s(4)-L_s(5)=0.12$；因 $0.61\le0.667\le18.93$，落在 $c^*=3$ 对应的区间，故最优检验员数为 $3$。

## 相关页面

- [运筹学](index.md)：本区目录与阅读顺序。
- [存储论](inventory.md)：后续，等待费用与库存/订货策略可对照。
- [决策分析](decision-analysis.md)：后续，风险与不确定性下的决策。
- [最优化](../opt/index.md)：先修，一元极值与连续寻优工具。