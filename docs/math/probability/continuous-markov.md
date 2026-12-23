# 连续时间 Markov 链与生灭过程

把 Markov 链的时间参数由整数改为连续实数，就得到连续时间 Markov 链：它在状态间跳跃，并在每个状态停留一段随机时间。本页用生成矩阵 $Q$ 与转移矩阵 $P(t)$ 刻画这种跳跃，建立 Kolmogorov 前进/后退方程，讨论生灭过程与 M/M/1 排队，并区分平稳分布与极限分布。

!!! tip "前置与后续"
    前置：[Poisson 过程](poisson.md)的独立增量与无穷小刻画；[Markov 链](markov-chain.md)的转移矩阵与极限定理。
    后续：[Brown 运动](brownian.md)；对照：[平稳过程](stationary.md)。

## 1. 连续时间 Markov 链与生成矩阵

!!! abstract "定义 1.1（连续时间 Markov 链）"
    设 $\{X(t),t\ge0\}$ 是取值于有限集或可列集 $S$ 的随机过程。若满足以下条件，则称其为**连续时间 Markov 链**（continuous-time Markov chain）：

    (i) 时间参数 $t\ge0$，状态空间为 $S$；

    (ii) 对任意 $0\le u_1<\cdots<u_n<s$、$t>0$ 与 $i,j,x_1,\dots,x_n\in S$，

    $$\Pr\{X(s+t)=j\mid X(s)=i,X(u_1)=x_1,\dots,X(u_n)=x_n\}=\Pr\{X(s+t)=j\mid X(s)=i\};$$

    (iii) 时齐性与初始条件：上式右端与 $s$ 无关，记为 $P_{ij}(t)$，且 $P(0)=I$；初始分布 $\pi(0)$ 给定，它与 $P(t)=(P_{ij}(t))$ 决定过程的所有有限维分布；

    (iv) 标准性：$\lim_{h\downarrow0}P_{ii}(h)=1$ 对一切 $i\in S$。

    称 $P(t)$ 为**转移矩阵**，它满足 $P_{ij}(t)\ge0$ 与 $\sum_{j\in S}P_{ij}(t)=1$。

条件 (ii) 是 Markov 性的连续时间版本：给定现在 $X(s)=i$，未来与过去条件独立。给定 $\pi(0)$ 后 $X(t)$ 的分布为 $\pi(0)P(t)$。

!!! abstract "定义 1.2（生成矩阵 Q）"
    设 $\{X(t),t\ge0\}$ 为连续时间 Markov 链。若对 $i\ne j$ 极限

    $$q_{ij}=\lim_{h\downarrow0}\frac{P_{ij}(h)}{h}$$

    存在，且 $q_{ii}=-\sum_{j\ne i}q_{ij}$，则称 $Q=(q_{ij})$ 为**生成矩阵**（generator matrix）。等价地，当 $h\downarrow0$ 时

    $$P_{ii}(h)=1+q_{ii}h+o(h),\qquad P_{ij}(h)=q_{ij}h+o(h)\quad(i\ne j).$$

    $Q$ 满足 $q_{ij}\ge0$（$i\ne j$）与 $\sum_{j\in S}q_{ij}=0$。

    无穷小条件合写为 $P_{ik}(h)=\delta_{ik}+q_{ik}h+o(h)$，其中 $\delta_{ik}$ 为 Kronecker 记号（$i=k$ 时为 $1$，否则为 $0$）。

$q_{ij}$ 是单位时间从 $i$ 跳到 $j$ 的速率，$\nu_i=-q_{ii}=\sum_{j\ne i}q_{ij}$ 是离开 $i$ 的总速率。

!!! abstract "定理 1.1（有限状态链的矩阵指数表示）"
    设 $S$ 有限，$P(t)$ 为转移矩阵，$Q$ 为生成矩阵。则

    $$P'(t)=P(t)Q,\qquad P(0)=I$$

    的唯一解为 $P(t)=\mathrm{e}^{Qt}=\sum_{n=0}^{\infty}\frac{(Qt)^n}{n!}$。

??? note "证明"
    **要证**：$P(t)=\mathrm{e}^{Qt}$ 是初值问题 $P'(t)=P(t)Q$、$P(0)=I$ 的唯一解。

    由 Markov 性与全概率公式，$P(t+h)=P(t)P(h)$；由定义 1.2，$P(h)=I+Qh+o(h)$，故 $P(t+h)-P(t)=P(t)Qh+o(h)$，令 $h\downarrow0$ 得 $P'(t)=P(t)Q$，且 $P(0)=I$。

    又 $\frac{\mathrm{d}}{\mathrm{d}t}\mathrm{e}^{Qt}=Q\mathrm{e}^{Qt}=\mathrm{e}^{Qt}Q$，且 $\mathrm{e}^{Q\cdot0}=I$；有限维线性常微分方程组的初值问题解唯一，故 $P(t)=\mathrm{e}^{Qt}$。$\square$

因此有限状态链的全部转移规律由 $Q$ 唯一决定，$P(t)$ 就是 $Q$ 的矩阵指数。

!!! example "例 1.1（Poisson 过程的生成矩阵）"
    设 $\{N(t),t\ge0\}$ 是强度为 $\lambda$（次/单位时间）的 Poisson 过程，状态空间为 $\{0,1,2,\dots\}$。写出它的生成矩阵 $Q$。

??? note "解答"
    在状态 $i$，$P_{ii}(h)=\Pr\{N(h)=0\}=\mathrm{e}^{-\lambda h}=1-\lambda h+o(h)$，$P_{i,i+1}(h)=\Pr\{N(h)=1\}=\lambda h\mathrm{e}^{-\lambda h}=\lambda h+o(h)$，而 $P_{ij}(h)=o(h)$（$j\notin\{i,i+1\}$）。由定义 1.2，$q_{i,i+1}=\lambda$、$q_{ii}=-\lambda$，其余 $q_{ij}=0$。$\square$

## 2. Kolmogorov 前进与后退方程

!!! abstract "定理 2.1（Kolmogorov 前进与后退方程）"
    设 $S$ 有限或可列，$P(t)$ 为转移矩阵，$Q$ 为生成矩阵；$S$ 可列时还设下式中的级数对每个 $i,j$ 绝对收敛且可逐项求导。则对 $t>0$，

    $$P'_{ij}(t)=\sum_{k\in S}q_{ik}P_{kj}(t),\qquad P'_{ij}(t)=\sum_{k\in S}P_{ik}(t)q_{kj}\qquad(i,j\in S),$$

    即 $P'(t)=QP(t)$（后退方程）与 $P'(t)=P(t)Q$（前进方程）。

??? note "证明"
    **要证**：$P'(t)=QP(t)$ 与 $P'(t)=P(t)Q$。

    **第一步**（后退方程）：由 Markov 性与全概率公式，$P_{ij}(t+h)=\sum_kP_{ik}(h)P_{kj}(t)$。由定义 1.2，$P_{ik}(h)=\delta_{ik}+q_{ik}h+o(h)$，代入得 $P_{ij}(t+h)=P_{ij}(t)+h\sum_kq_{ik}P_{kj}(t)+o(h)$，故 $P'_{ij}(t)=\sum_kq_{ik}P_{kj}(t)$。

    **第二步**（前进方程）：同理由 $P_{ij}(t+h)=\sum_kP_{ik}(t)P_{kj}(h)$ 与 $P_{kj}(h)=\delta_{kj}+q_{kj}h+o(h)$ 得 $P'_{ij}(t)=\sum_kP_{ik}(t)q_{kj}$。$S$ 可列时，在所述绝对收敛与可逐项求导条件下对级数取极限，论证相同。$\square$

后退方程对起点求导，前进方程对终点求导；两者与 $P(0)=I$ 共同确定同一族转移概率。

!!! example "例 2.1（两状态连续时间链的转移概率）"
    设状态空间为 $\{0,1\}$，从 $0$ 到 $1$ 的速率为 $\alpha>0$，从 $1$ 到 $0$ 的速率为 $\beta>0$。求 $P_{00}(t)$ 与 $P_{01}(t)$。

??? note "解答"
    $Q=\begin{pmatrix}-\alpha&\alpha\\\beta&-\beta\end{pmatrix}$。由定理 2.1 的前进方程，$P'_{00}(t)=-\alpha P_{00}(t)+\beta P_{01}(t)$；用 $P_{01}=1-P_{00}$ 得 $P'_{00}(t)=-(\alpha+\beta)P_{00}(t)+\beta$。结合 $P_{00}(0)=1$ 解得

    $$P_{00}(t)=\frac{\beta}{\alpha+\beta}+\frac{\alpha}{\alpha+\beta}\mathrm{e}^{-(\alpha+\beta)t},\qquad P_{01}(t)=1-P_{00}(t).$$

    当 $t\to\infty$ 时 $P_{00}(t)\to\beta/(\alpha+\beta)$。$\square$

## 3. 生灭过程

!!! abstract "定义 3.1（生灭过程）"
    设 $\{X(t),t\ge0\}$ 是状态空间 $S=\{0,1,2,\dots\}$、初始状态 $X(0)=i$ 给定的连续时间 Markov 链。若其生成矩阵除下列元素外均为零：

    $$q_{i,i+1}=\lambda_i\ (i\ge0),\qquad q_{i,i-1}=\mu_i\ (i\ge1),\qquad q_{ii}=-(\lambda_i+\mu_i),$$

    其中 $\lambda_i,\mu_i\ge0$ 且 $\mu_0=0$，则称其为**生灭过程**（birth and death process），$\lambda_i$ 与 $\mu_i$ 分别称为**出生率**与**死亡率**。

生灭过程在状态 $i$ 只能向 $i+1$（生）或 $i-1$（灭）转移；$i=0$ 时 $\mu_0=0$，故不会进入负状态。

当 $\lambda_i+\mu_i>0$ 时，从 $i$ 出发发生转移后转向 $i+1$ 的概率为 $\lambda_i/(\lambda_i+\mu_i)$，转向 $i-1$ 的概率为 $\mu_i/(\lambda_i+\mu_i)$。

!!! abstract "定理 3.1（线性生灭模型的期望）"
    设生灭过程的速率 $\lambda_n=\lambda n+a$、$\mu_n=\mu n$（$\lambda>0$，$\mu\ge0$，$a\ge0$），$X(0)=i$。记 $m(t)=\mathbb{E}X(t)$，则

    $$m'(t)=a+(\lambda-\mu)m(t),\qquad m(0)=i,$$

    故当 $\lambda=\mu$ 时 $m(t)=at+i$；当 $\lambda\ne\mu$ 时

    $$m(t)=\frac{a}{\lambda-\mu}\big(\mathrm{e}^{(\lambda-\mu)t}-1\big)+i\mathrm{e}^{(\lambda-\mu)t}.$$

??? note "证明"
    **要证**：$m(t)$ 满足上述微分方程与初值，从而有上述解。

    线性速率保证 $P_{ij}(t)$ 可导且 $X(t)$ 各阶矩有限（可与令 $\mu_n\equiv0$ 的纯生过程比较得到），故定理 2.1 的前进方程可用，且下列求和与求导合法。

    由定理 2.1 的前进方程（固定 $j$ 时右端只有 $k=j-1,j,j+1$ 三项，级数绝对收敛），对 $j\ge1$，

    $$P'_{ij}(t)=[\lambda(j-1)+a]P_{i,j-1}(t)-[(\lambda+\mu)j+a]P_{ij}(t)+\mu(j+1)P_{i,j+1}(t).$$

    两边乘 $j$ 并对 $j\ge1$ 求和（$j=0$ 项乘 $j$ 后为零），按 $j-1$ 与 $j+1$ 重新指标，得

    $$m'(t)=a\sum_{j\ge0}P_{ij}(t)+(\lambda-\mu)\sum_{j\ge0}jP_{ij}(t)=a+(\lambda-\mu)m(t).$$

    解此一阶线性方程并代入 $m(0)=i$，得 $\lambda\ne\mu$ 时 $m(t)=\frac{a}{\lambda-\mu}\big(\mathrm{e}^{(\lambda-\mu)t}-1\big)+i\mathrm{e}^{(\lambda-\mu)t}$，$\lambda=\mu$ 时 $m(t)=at+i$。$\square$

取 $a=0$、$\mu=0$ 时模型退化为纯生（Yule）过程，若 $X(0)=i>0$ 则期望为 $i\mathrm{e}^{\lambda t}$，呈指数增长。

## 4. 平稳分布与极限分布

!!! abstract "定义 4.1（平稳分布与极限分布）"
    设 $\{X(t),t\ge0\}$ 的转移矩阵为 $P(t)$。若概率分布 $\pi=(\pi_i,i\in S)$ 满足

    $$\pi Q=0,\qquad \pi_i\ge0,\qquad \sum_{i\in S}\pi_i=1,$$

    则称 $\pi$ 为**平稳分布**（stationary distribution）；有限状态时，由定理 1.1 的级数展开可得 $\pi Q=0$ 与 $\pi P(t)=\pi$（$t\ge0$）等价。若对每个 $j\in S$，极限 $\pi_j=\lim_{t\to\infty}P_{ij}(t)$ 存在、与初始状态 $i$ 无关且 $\sum_j\pi_j=1$，则称 $\pi=(\pi_j)$ 为**极限分布**（limiting distribution）。若对任意 $i,j\in S$ 存在 $t>0$ 使 $P_{ij}(t)>0$，则称链**不可约**（irreducible）。

平稳分布刻画分布本身不随时间变化，极限分布刻画从任意初始状态出发的长时收敛；二者一般不必相同。

!!! abstract "定理 4.1（有限状态不可约链的极限分布）"
    设 $S$ 有限且链不可约。则极限分布存在，且等于唯一的平稳分布 $\pi$。

??? note "证明"
    **要证**：$\lim_{t\to\infty}P_{ij}(t)=\pi_j$ 对一切 $i,j$ 成立，且 $\pi$ 为唯一平稳分布。

    **第一步**（均匀化）：取 $\nu>\max_i(-q_{ii})$，令 $R=I+Q/\nu$。则 $R_{ij}\ge0$、$\sum_jR_{ij}=1$，且 $R_{ii}=1+q_{ii}/\nu>0$；由链的不可约性以及 $R$ 的非对角非零元与 $Q$ 的非对角非零元一致，$R$ 也不可约，故 $R$ 有限、不可约、非周期。由 [Markov 链](markov-chain.md)的定理 4.1，存在唯一概率向量 $\pi$ 使 $R^n\to\mathbf1\pi$（$\mathbf1$ 为全 1 向量）、$\pi R=\pi$。

    **第二步**（平稳性）：由 $\pi R=\pi$ 得 $\pi Q=\nu\pi(R-I)=0$，故 $\pi$ 是平稳分布；若 $\tilde\pi Q=0$，则 $\tilde\pi R=\tilde\pi$，从而 $\tilde\pi=\tilde\pi R^n\to\tilde\pi\mathbf1\pi=\pi$，故唯一。

    **第三步**（极限）：由 $P(t)=\mathrm{e}^{Qt}=\mathrm{e}^{-\nu t}\sum_{n\ge0}\frac{(\nu t)^n}{n!}R^n$，

    $$P_{ij}(t)-\pi_j=\mathrm{e}^{-\nu t}\sum_{n\ge0}\frac{(\nu t)^n}{n!}\big(R^n_{ij}-\pi_j\big).$$

    给定 $\varepsilon>0$，取 $N$ 使 $n\ge N$ 时 $|R^n_{ij}-\pi_j|<\varepsilon$；前 $N$ 项随 $t\to\infty$ 趋于零，余项绝对值不超过 $\varepsilon$，故 $P_{ij}(t)\to\pi_j$。$\square$

平稳分布回答“分布何时不变”，极限分布回答“从何处出发是否收敛”；有限不可约连续时间链没有周期障碍，两者因而一致。

## 5. 排队论初步：M/M/1

!!! abstract "定义 5.1（M/M/1 排队模型）"
    顾客按强度 $\lambda$（人/单位时间）的 Poisson 过程到达，服务时间独立同分布且服从参数 $\mu$（人/单位时间）的指数分布，只有一个服务台并按先到先服务（FIFO）规则服务。以 $X(t)$ 表示时刻 $t$ 系统中的顾客数（含正在服务者），给定初始状态 $X(0)=i$；按 Kendall 记号 $A/B/c$：$A$、$B$ 分别为到达间隔与服务时间的分布，$c$ 为服务台数，$M$ 表示指数分布，该模型记为 **M/M/1**。

    $\{X(t),t\ge0\}$ 是状态空间 $\{0,1,2,\dots\}$ 的生灭过程，其速率为 $\lambda_n=\lambda$（$n\ge0$）、$\mu_0=0$、$\mu_n=\mu$（$n\ge1$）。称 $\rho=\lambda/\mu$ 为**服务强度**（utilization factor）。

$\rho$ 是平均到达率与服务率之比，衡量服务台的负载程度。

!!! abstract "定理 5.1（M/M/1 的平稳分布）"
    当 $\rho=\lambda/\mu<1$ 时，M/M/1 的平稳分布为

    $$\pi_n=(1-\rho)\rho^n,\qquad n=0,1,2,\dots,$$

    平均队长为 $L=\sum_{n\ge0}n\pi_n=\rho/(1-\rho)$。

??? note "证明"
    **要证**：$\pi_n=(1-\rho)\rho^n$ 满足 $\pi Q=0$ 与 $\sum_n\pi_n=1$，且 $L=\rho/(1-\rho)$。

    **第一步**：设 $\pi$ 为平稳分布。由 $(\pi Q)_n=0$ 得 $\lambda\pi_{n-1}-(\lambda+\mu)\pi_n+\mu\pi_{n+1}=0$（$n\ge1$）与 $\mu\pi_1=\lambda\pi_0$，归纳得 $\pi_{n+1}=\rho\pi_n$，即 $\pi_n=\rho^n\pi_0$。

    **第二步**：由归一化与 $\rho<1$ 得 $\pi_0=1-\rho$，故 $\pi_n=(1-\rho)\rho^n$。代回得：对 $n\ge1$，$\lambda\rho^{n-1}-(\lambda+\mu)\rho^n+\mu\rho^{n+1}=0$；对 $n=0$，$\mu\pi_1=\lambda\pi_0$，故 $\pi Q=0$。递推又说明任一平稳分布由 $\pi_0$ 决定，归一化后唯一。

    **第三步**：$L=(1-\rho)\sum_{n\ge0}n\rho^n=\rho/(1-\rho)$，其中 $\sum_{n\ge1}n\rho^n=\rho/(1-\rho)^2$。$\square$

由证明中的递推，平稳分布只能是 $\pi_n\propto\rho^n$；当 $\rho\ge1$ 时不能归一化，故不存在平稳分布。由 Little 公式 $L=\lambda W$，平均逗留时间为 $W=1/(\mu-\lambda)$，平均等待时间为 $W_q=W-1/\mu=\rho/[\mu(1-\rho)]$；$\rho\to1$ 时 $L$ 与 $W_q$ 均发散。

## 例题

!!! example "例 6.1（M/M/1 窗口的队长与等待时间）"
    某窗口顾客按 $\lambda=4$ 人/小时到达，服务台平均每小时服务 $\mu=6$ 人，均为指数分布，单服务台。求服务强度、空闲概率、平均队长与平均等待时间（不含服务）。

??? note "解答"
    $\rho=4/6=2/3<1$，系统有平稳分布。由定理 5.1，$\pi_0=1-\rho=1/3$，平均队长

    $$L=\frac{\rho}{1-\rho}=2\ \text{人}.$$

    平均逗留时间 $W=1/(\mu-\lambda)=1/2$ 小时，故平均等待时间 $W_q=W-1/\mu=1/2-1/6=1/3$ 小时，即 20 分钟。这里 $\rho=2/3$，系统尚稳定；由表达式可见 $\rho\to1$ 时 $L$ 与 $W_q$ 均发散。$\square$

## 习题

1. 设生灭过程的速率 $\lambda_n=2n+1$、$\mu_n=n$，$X(0)=3$。用定理 3.1 求 $\mathbb{E}X(2)$。
2. 在 M/M/1 队列中，$\lambda=3$ 人/小时、$\mu=5$ 人/小时。求 $\rho$、空闲概率 $\pi_0$、平均队长 $L$ 与平均等待时间 $W_q$（不含服务）。

??? note "习题答案"
    **1.** 这里 $\lambda=2$、$\mu=1$、$a=1$，由定理 3.1 得 $m(t)=\mathrm{e}^{t}-1+3\mathrm{e}^{t}=4\mathrm{e}^{t}-1$，故 $\mathbb{E}X(2)=4\mathrm{e}^{2}-1\approx28.556$。

    **2.** $\rho=3/5$，$\pi_0=2/5$，$L=\rho/(1-\rho)=3/2$ 人；$W=1/(5-3)=1/2$ 小时，$W_q=1/2-1/5=3/10$ 小时，即 18 分钟。

## 相关页面

- 先修：[随机过程引论](basics.md)、[Poisson 过程](poisson.md)、[Markov 链](markov-chain.md)
- 后续：[Brown 运动](brownian.md)
- 对照：[平稳过程](stationary.md)
