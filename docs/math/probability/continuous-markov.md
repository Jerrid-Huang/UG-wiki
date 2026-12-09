# 连续时间 Markov 链与生灭过程

把 Markov 链的时间参数从整数改为连续实数，就得到连续时间 Markov 链。它在状态之间跳跃，并在每个状态停留一段随机时间；Q 矩阵、Kolmogorov 前进/后退方程描述了这种跳跃规律，生灭过程与 M/M/1 排队是其主要应用。

!!! tip "前置与后续"
    前置：[Markov 链](markov-chain.md)的转移矩阵与状态分类；[Poisson 过程](poisson.md)是连续时间 Markov 链最简单的例子。后续：[Brown 运动](brownian.md)是连续状态、连续时间的 Markov 过程；[平稳过程](stationary.md)讨论相关函数的频域性质。

## 1. 连续时间 Markov 链与 Q 矩阵

!!! abstract "定义 1.1（连续时间 Markov 链）"
    设 $\{X(t),t\ge0\}$ 是取值于有限集或可列集 $S$ 的随机过程。若对任意 $s,t\ge0$ 与状态 $i,j$，
    
    $$\Pr\{X(t+s)=j\mid X(s)=i,\ X(u)=x(u),0\le u<s\}=\Pr\{X(t+s)=j\mid X(s)=i\},$$
    
    则称其为**连续时间 Markov 链**（continuous-time Markov chain）。若右端与 $s$ 无关，则称有**平稳转移概率**，记为 $P_{ij}(t)$；矩阵 $P(t)=(P_{ij}(t))$ 称为**转移函数矩阵**，满足 $P_{ij}(t)\ge0$、$\sum_jP_{ij}(t)=1$ 与 $P(0)=I$。
    
    此外要求 $\lim_{t\downarrow0}P_{ii}(t)=1$，即过程不会在进入状态的瞬间又跳走（无瞬即转移）。

由 Markov 性，连续时间链的转移函数满足连续形式的 Chapman–Kolmogorov 方程

$$P_{ij}(t+\tau)=\sum_{k\in S}P_{ik}(\tau)P_{kj}(t).$$

!!! abstract "定义 1.2（Q 矩阵）"
    设过程在状态 $i$ 的逗留时间服从参数为 $\nu_i$ 的指数分布，离开 $i$ 后转到 $j$ 的概率为 $P_{ij}$（$j\ne i$）。称
    
    $$q_{ij}=\nu_iP_{ij}\ (i\ne j),\qquad q_{ii}=-\nu_i=-\sum_{j\ne i}q_{ij}$$
    
    为**转移速率**，矩阵 $Q=(q_{ij})$ 称为 **Q 矩阵**（rate matrix）。它满足 $q_{ij}\ge0$（$i\ne j$）与行和为零：$\sum_jq_{ij}=0$。$\nu_i$ 是离开状态 $i$ 的总速率，$q_{ij}$ 是单位时间内从 $i$ 转到 $j$ 的平均次数。

对有限状态链，$P(t)=e^{Qt}$（矩阵指数）；Q 矩阵完全决定了转移函数。$q_{ii}$ 为负、非对角元非负、行和为零，这三条也是 Q 矩阵的判别准则。

Q 矩阵的构造可按三步进行：先确定每个状态的离开速率 $\nu_i$；再确定跳跃链的转移概率 $P_{ij}$；最后令 $q_{ij}=\nu_iP_{ij}$、$q_{ii}=-\nu_i$。验证时只需检查非对角元非负与行和为零。

从跳跃的角度看，连续时间链由两部分组成：嵌入的跳跃链给出“下一步去哪个状态”，指数逗留时间给出“何时跳”。这一分解不仅解释了 Q 矩阵的构造，也给出了模拟算法：按指数分布抽样逗留时间，再按转移概率抽样下一状态，逐步推进。

!!! example "例 1.1（Poisson 过程的 Q 矩阵）"
    设 $\{N(t)\}$ 是强度为 $\lambda$ 的 Poisson 过程，状态空间为 $\{0,1,2,\dots\}$。求其 Q 矩阵并说明转移速率。

??? note "解答"
    在状态 $i$，下一个事件到达前逗留时间服从参数 $\lambda$ 的指数分布，且到达后必转到 $i+1$，故 $\nu_i=\lambda$，$P_{i,i+1}=1$。因此
    
    $$q_{i,i+1}=\lambda,\qquad q_{ii}=-\lambda,\qquad\text{其余 }q_{ij}=0.$$
    
    即 Poisson 过程是纯生过程，Q 矩阵只在超对角与对角线上非零。$\square$

## 2. Kolmogorov 前进与后退方程

!!! abstract "定理 2.1（Kolmogorov 前进/后退方程）"
    设 $P(t)$ 为连续时间 Markov 链的转移矩阵，Q 为其 Q 矩阵。则对 $t>0$，
    
    $$\text{后退方程：}\quad P'_{ij}(t)=\sum_{k}q_{ik}P_{kj}(t),$$
    
    $$\text{前进方程：}\quad P'_{ij}(t)=\sum_{k}P_{ik}(t)q_{kj},$$
    
    写成矩阵形式即 $P'(t)=QP(t)$ 与 $P'(t)=P(t)Q$。

??? note "证明"
    **要证**：$P'_{ij}(t)=\sum_kq_{ik}P_{kj}(t)$（后退方程）与 $P'_{ij}(t)=\sum_kP_{ik}(t)q_{kj}$（前进方程），即矩阵形式 $P'(t)=QP(t)$ 与 $P'(t)=P(t)Q$。
    
    由 C–K 方程 $P(t+h)=P(h)P(t)$，把 $P(h)$ 在 $h=0$ 展开：当 $h\downarrow0$ 时，$P_{ii}(h)=1-\nu_ih+o(h)$，$P_{ij}(h)=q_{ij}h+o(h)$（$i\ne j$），故
    
    $$P_{ij}(t+h)=\sum_kP_{ik}(h)P_{kj}(t)=P_{ij}(t)+h\sum_kq_{ik}P_{kj}(t)+o(h).$$
    
    移项除以 $h$ 并令 $h\downarrow0$，得后退方程。若改用 $P(t+h)=P(t)P(h)$，同理得前进方程。$\square$

!!! abstract "定理 2.2（矩阵指数表示）"
    若状态空间有限，则初值问题 $P'(t)=QP(t)$、$P(0)=I$ 的唯一解为
    
    $$P(t)=e^{Qt}=\sum_{n=0}^{\infty}\frac{(Qt)^n}{n!}.$$

??? note "证明"
    **要证**：有限状态时 $P(t)=e^{Qt}=\sum_{n=0}^{\infty}(Qt)^n/n!$ 是初值问题 $P'(t)=QP(t)$、$P(0)=I$ 的唯一解。
    
    逐项求导得 $\frac{d}{dt}e^{Qt}=Qe^{Qt}=e^{Qt}Q$，故 $e^{Qt}$ 满足微分方程 $P'(t)=QP(t)$。
    
    又 $e^{Q\cdot0}=I$，故 $e^{Qt}$ 满足初值条件。
    
    有限维线性常微分方程组的初值问题解唯一，故 $P(t)=e^{Qt}$。$\square$

前进方程与后退方程描述的是同一族转移概率，只是求导的变量不同：后退方程固定终点 $j$、对起点 $i$ 求导，适合分析“从何处出发”；前进方程固定起点 $i$、对终点 $j$ 求导，适合分析“最终落到何处”。在生灭过程中，前者涉及 $\lambda_i,\mu_i$，后者涉及 $\lambda_j,\mu_j$。

!!! example "例 2.1（两状态连续时间链）"
    设状态 $\{0,1\}$，从 $0$ 转到 $1$ 的速率为 $\alpha$，从 $1$ 转到 $0$ 的速率为 $\beta$。求 $P_{00}(t)$ 与 $P_{01}(t)$。

??? note "解答"
    $Q=\begin{pmatrix}-\alpha&\alpha\\\beta&-\beta\end{pmatrix}$。由前进方程 $P'_{00}(t)=-\alpha P_{00}(t)+\beta P_{01}(t)$ 及 $P_{00}+P_{01}=1$，得
    
    $$P'_{00}(t)=-(\alpha+\beta)P_{00}(t)+\beta.$$
    
    解此一阶方程并用 $P_{00}(0)=1$，得
    
    $$P_{00}(t)=\frac{\beta}{\alpha+\beta}+\frac{\alpha}{\alpha+\beta}e^{-(\alpha+\beta)t},\qquad P_{01}(t)=1-P_{00}(t).$$
    
    当 $t\to\infty$ 时 $P_{00}(\infty)=\beta/(\alpha+\beta)$，即平稳分布。$\square$

## 3. 生灭过程

!!! abstract "定义 3.1（生灭过程）"
    若连续时间 Markov 链的状态空间为 $\{0,1,2,\dots\}$，且当处于状态 $i$ 时只能转到 $i+1$（**生**）或 $i-1$（**灭**），转移速率分别为
    
    $$q_{i,i+1}=\lambda_i\ (i\ge0),\qquad q_{i,i-1}=\mu_i\ (i\ge1),\qquad q_{ii}=-(\lambda_i+\mu_i),$$
    
    其中 $\lambda_i>0$、$\mu_i>0$（约定 $\mu_0=0$），则称其为**生灭过程**（birth and death process）。$\lambda_i$ 与 $\mu_i$ 分别称为**出生率**与**死亡率**。

生灭过程在状态 $i$ 的逗留时间服从参数 $\lambda_i+\mu_i$ 的指数分布；发生转移时，转向 $i+1$ 的概率为 $\lambda_i/(\lambda_i+\mu_i)$，转向 $i-1$ 的概率为 $\mu_i/(\lambda_i+\mu_i)$。它是最常用来描述种群、队列与设备状态的模型。

纯生过程还有一个技术问题：若 $\sum_{n=0}^{\infty}1/\lambda_n<\infty$，则群体规模可能在有限时间内增长到无穷（**爆炸**）；反之，若该级数发散，则对每个有限 $t$，$X(t)$ 以概率 $1$ 有限。生灭过程也有类似的爆炸判别条件。

!!! abstract "定理 3.1（线性增长与线性死亡模型的期望）"
    设 $\lambda_n=\lambda n+a$，$\mu_n=\mu n$（$\lambda,\mu,a>0$），记 $m(t)=\mathbb{E}[X(t)]$。若 $X(0)=i$，则 $m(t)$ 满足
    
    $$m'(t)=a+(\lambda-\mu)m(t),\qquad m(0)=i,$$
    
    其解为：当 $\lambda=\mu$ 时 $m(t)=at+i$；当 $\lambda\ne\mu$ 时
    
    $$m(t)=\frac{a}{\lambda-\mu}\left(e^{(\lambda-\mu)t}-1\right)+ie^{(\lambda-\mu)t}.$$

??? note "证明"
    **要证**：当 $X(0)=i$ 时 $m(t)=\mathbb{E}X(t)$ 满足 $m'(t)=a+(\lambda-\mu)m(t)$、$m(0)=i$，从而 $\lambda\ne\mu$ 时 $m(t)=\frac{a}{\lambda-\mu}\big(e^{(\lambda-\mu)t}-1\big)+ie^{(\lambda-\mu)t}$，$\lambda=\mu$ 时 $m(t)=at+i$。
    
    由生灭过程的向前方程，对 $j\ge1$，
    
    $$P'_{ij}(t)=[\lambda(j-1)+a]P_{i,j-1}(t)-[(\lambda+\mu)j+a]P_{ij}(t)+\mu(j+1)P_{i,j+1}(t).$$
    
    两边乘以 $j$ 并对 $j$ 求和，中间项按 $j-1$ 与 $j+1$ 重新指标，得
    
    $$m'(t)=a\sum_jP_{ij}(t)+(\lambda-\mu)\sum_jjP_{ij}(t)=a+(\lambda-\mu)m(t).$$
    
    解此线性方程并代入 $m(0)=i$：当 $\lambda\ne\mu$ 时 $m(t)=\frac{a}{\lambda-\mu}\big(e^{(\lambda-\mu)t}-1\big)+ie^{(\lambda-\mu)t}$，当 $\lambda=\mu$ 时 $m(t)=at+i$。$\square$

该模型在人口学中称为带移民的线性增长模型：每个个体以速率 $\lambda$ 生育、以速率 $\mu$ 死亡，同时以速率 $a$ 有外来移民。当 $\lambda<\mu$ 时 $m(t)\to a/(\mu-\lambda)$，人口期望趋于稳定；当 $\lambda\ge\mu$ 时期望无限增长。

纯生过程最重要的特例是 **Yule 过程**：$\lambda_n=n\beta$，即每个个体独立地以速率 $\beta$ 生育。若 $X(0)=1$，则 $X(t)$ 服从参数为 $e^{-\beta t}$ 的几何分布：$\Pr\{X(t)=n\}=e^{-\beta t}(1-e^{-\beta t})^{n-1}$。这解释了群体规模为何呈指数增长。

## 4. 排队论初步：M/M/1

**Kendall 记号** $A/B/c$ 用三个字母描述排队系统：$A$ 表示到达间隔分布，$B$ 表示服务时间分布，$c$ 表示服务台数；$M$ 代表 Markov 型（指数分布），$D$ 代表确定性分布，$G$ 代表一般分布。因此 M/M/1 就是“指数到达、指数服务、单台”的模型。

!!! abstract "定义 4.1（M/M/1 排队模型）"
    **M/M/1 队列**指：顾客按强度为 $\lambda$ 的 Poisson 过程到达；服务时间独立同分布且服从参数为 $\mu$ 的指数分布；只有一个服务台，按先到先服务（FIFO）规则服务。以 $X(t)$ 表示时刻 $t$ 系统中的顾客数（含正在接受服务者），则 $\{X(t)\}$ 是生灭过程，$\lambda_n=\lambda$ 对一切 $n\ge0$，$\mu_n=\mu$ 对一切 $n\ge1$。
    
    称 $\rho=\lambda/\mu$ 为**服务强度**（utilization factor）。$\rho<1$ 时系统稳定，$\rho\ge1$ 时队长趋于无穷。

!!! abstract "定理 4.1（M/M/1 的平稳分布）"
    当 $\rho=\lambda/\mu<1$ 时，M/M/1 队列的平稳分布为
    
    $$\pi_n=(1-\rho)\rho^n,\qquad n=0,1,2,\dots,$$
    
    平均队长 $L=\sum_{n\ge0}n\pi_n=\rho/(1-\rho)$，平均逗留时间 $W=L/\lambda=1/(\mu-\lambda)$。

??? note "证明"
    **要证**：当 $\rho=\lambda/\mu<1$ 时平稳分布为 $\pi_n=(1-\rho)\rho^n$（$n\ge0$），并有 $L=\sum_{n\ge0}n\pi_n=\rho/(1-\rho)$ 与 $W=L/\lambda=1/(\mu-\lambda)$。
    
    对生灭过程写细致平衡方程 $\pi_n\lambda=\pi_{n+1}\mu$（$n\ge0$），得 $\pi_{n+1}=\rho\pi_n$，故 $\pi_n=\rho^n\pi_0$。
    
    由归一化 $\sum_n\pi_n=1$ 得 $\pi_0=1-\rho$，即 $\pi_n=(1-\rho)\rho^n$。
    
    平均队长为 $L=(1-\rho)\sum_{n\ge0}n\rho^n=\rho/(1-\rho)$。由 Little 公式 $L=\lambda W$ 得 $W=L/\lambda=1/(\mu-\lambda)$。$\square$

由 $L$ 与 $W$ 可继续得到排队长度 $L_q=L-\rho=\rho^2/(1-\rho)$ 与平均等待时间 $W_q=W-1/\mu=\rho/[\mu(1-\rho)]$。当 $\rho$ 接近 $1$ 时，这两个量都急剧增大，这是排队系统在饱和点附近性能恶化的数学表现。

对 M/M/1，还有几个常用指标：

- 系统繁忙（至少一名顾客）的概率为 $1-\pi_0=\rho$；
- 恰好有 $n$ 名顾客等待服务（不含正在服务者）的概率为 $\pi_{n+1}=(1-\rho)\rho^{n+1}$；
- 当 $\rho\to1$ 时，$L\sim1/(1-\rho)$ 发散，说明系统在临界负载附近极不稳定。

注：上述指标均以稳定条件 $\rho<1$ 为前提；若 $\rho\ge1$，队长没有平稳分布。

## 5. 平稳分布与极限分布

连续时间链的**平稳分布**是满足

$$\pi Q=0,\qquad \sum_j\pi_j=1,\ \pi_j\ge0$$

的概率向量 $\pi$。由 $P(t)=e^{Qt}$ 可知，若初始分布为 $\pi$，则 $\pi P(t)=\pi$ 对一切 $t\ge0$ 成立，过程是严平稳的。

对不可约、正常返的连续时间链，极限 $\lim_{t\to\infty}P_{ij}(t)=\pi_j$ 存在且与初始状态 $i$ 无关；有限状态不可约链必为正常返，因此极限分布就是唯一的平稳分布。与离散情形不同，连续时间链没有周期性障碍：只要链不可约，对每个 $t>0$，$P_{ij}(t)$ 都可能为正。

计算平稳分布通常解线性方程组 $\pi Q=0$（再加归一化）。对生灭过程，这等价于解细致平衡方程 $\pi_iq_{i,i+1}=\pi_{i+1}q_{i+1,i}$；M/M/1 的几何分布解正是这一方程的直接结果。

平稳分布有三点需要记住：

- 存在性：有限状态不可约链必有平稳分布；无限状态链需要正常返条件。
- 唯一性：不可约链的平稳分布若存在则唯一；可约链的平稳分布由各闭类的平稳分布混合而成。
- 极限性：连续时间不可约链的极限分布等于平稳分布，无须额外的非周期条件。

## 例题

!!! example "例 6.1（M/M/1 数值计算）"
    某窗口顾客按 $\lambda=4$ 人/小时到达，服务台平均每小时服务 $\mu=6$ 人，均为指数分布。求服务强度、空闲概率、平均队长与平均逗留时间。

??? note "解答"
    $\rho=4/6=2/3<1$，系统稳定。空闲概率 $\pi_0=1-\rho=1/3$。平均队长
    
    $$L=\frac{\rho}{1-\rho}=\frac{2/3}{1/3}=2\ (\text{人}),$$
    
    平均逗留时间 $W=1/(\mu-\lambda)=1/2$ 小时，即 30 分钟。平均排队等待时间（不含服务）为 $W_q=W-1/\mu=1/2-1/6=1/3$ 小时，即 20 分钟。$\square$

## 习题

1. 写出两状态连续时间链（速率 $\alpha,\beta$）的 Q 矩阵，并验证 $P(t)=e^{Qt}$ 的行和为 $1$。
2. 设生灭过程的 $\lambda_n=\lambda$、$\mu_n=\mu$（$n\ge1$），$\mu_0=0$。求其平稳分布存在的条件与表达式。
3. 在 M/M/1 队列中，若 $\lambda=3$、$\mu=5$，求平均队长与平均等待时间（不含服务）。
4. 证明：连续时间 Markov 链的转移函数满足 $P(t+s)=P(t)P(s)$。

??? note "习题答案"
    **1.** $Q=\begin{pmatrix}-\alpha&\alpha\\\beta&-\beta\end{pmatrix}$，每行和为 $0$，故 $e^{Qt}$ 每行和为 $e^{0}=1$。
    
    **2.** 由细致平衡 $\lambda\pi_n=\mu\pi_{n+1}$ 得 $\pi_n=(1-\rho)\rho^n$，存在条件为 $\rho=\lambda/\mu<1$。
    
    **3.** $\rho=3/5$，$L=\rho/(1-\rho)=1.5$ 人；$W=1/(5-3)=0.5$ 小时，$W_q=0.5-0.2=0.3$ 小时。
    
    **4.** 由 C–K 方程 $P_{ij}(t+s)=\sum_kP_{ik}(t)P_{kj}(s)$，写成矩阵即 $P(t+s)=P(t)P(s)$。

## 相关页面

- 先修：[Markov 链](markov-chain.md)、[Poisson 过程](poisson.md)
- 后续：[Brown 运动](brownian.md)、[平稳过程](stationary.md)
- 应用：[随机过程引论](basics.md)

## 教材出处

教材：*随机过程*（第三版），第 3 章“Markov 过程”3.5–3.6 节，PDF p.58–66。
