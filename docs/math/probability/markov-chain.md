# Markov 链

Markov 链把“给定现在、未来与过去无关”的独立试验推广为只依赖当前状态的随机过程，是随机过程课程的中心模型。本页在离散时间、有限或可列状态空间下讨论转移概率与 C–K 方程、状态分类、平稳分布与极限分布，以及吸收链的基本矩阵。

!!! tip "前置与后续"
    前置：[随机过程引论](basics.md)的随机过程与条件期望；[概率空间与条件概率](foundations-axioms.md)的条件概率。
    后续：[连续时间 Markov 链与生灭过程](continuous-markov.md)、[鞅过程](martingale.md)。

## 1. Markov 链与转移概率

!!! abstract "定义 1.1（离散时间 Markov 链）"
    设 $S$ 为有限或可列状态空间，$\{X_n,n\ge0\}$ 是取值于 $S$ 的随机过程，初始分布为 $p_i=\Pr\{X_0=i\}$，$i\in S$。

    (i) 若对任意 $n\ge0$ 与使条件概率有定义的 $i_0,\dots,i_n,j\in S$，有

    $$\Pr\{X_{n+1}=j\mid X_0=i_0,\dots,X_n=i_n\}=\Pr\{X_{n+1}=j\mid X_n=i_n\},$$

    则称 $\{X_n\}$ 为**离散时间 Markov 链**（discrete-time Markov chain），上式称为 Markov 性。

    (ii) 若 $\Pr\{X_{n+1}=j\mid X_n=i\}=P_{ij}$ 与 $n$ 无关，则称链**时齐**（time-homogeneous），$P=(P_{ij})$ 称为**转移矩阵**（transition matrix）；它满足 $P_{ij}\ge0$ 与 $\sum_{j\in S}P_{ij}=1$，称为随机矩阵（stochastic matrix）。

Markov 性不要求各步独立，只要求下一步只依赖当前状态；时齐性使转移概率不随时间变化。初始分布 $p=(p_i)$ 与转移矩阵 $P$ 完全确定链的有限维分布。

!!! abstract "定理 1.1（路径概率）"
    设 $\{X_n,n\ge0\}$ 为时齐 Markov 链，初始分布为 $p$，转移矩阵为 $P$。则对任意 $n\ge0$ 与 $i_0,\dots,i_n\in S$，

    $$\Pr\{X_0=i_0,\dots,X_n=i_n\}=p_{i_0}P_{i_0i_1}\cdots P_{i_{n-1}i_n}.$$

??? note "证明"
    **要证**：对一切 $n\ge0$ 及 $i_0,\dots,i_n\in S$，上式成立。

    **第一步**（$n=0$）：由初始分布的定义，左端为 $\Pr\{X_0=i_0\}=p_{i_0}$。

    **第二步**（归纳）：设结论对 $n$ 成立。若 $\Pr\{X_0=i_0,\dots,X_n=i_n\}=0$，则由归纳假设右边也为零，两边同为零；否则由乘法公式、Markov 性与时齐性，

    $$\Pr\{X_0=i_0,\dots,X_{n+1}=i_{n+1}\}=\Pr\{X_0=i_0,\dots,X_n=i_n\}\,\Pr\{X_{n+1}=i_{n+1}\mid X_n=i_n\},$$

    后一因子为 $P_{i_ni_{n+1}}$，故结论对 $n+1$ 成立。

    **结论**：有限维分布由初始分布与转移概率连乘给出。$\square$

## 2. C–K 方程与 n 步转移

!!! abstract "定义 2.1（n 步转移概率）"
    设 $\{X_n,n\ge0\}$ 为 $S$ 上的时齐 Markov 链，转移矩阵为 $P$。对 $n\ge0$ 与 $i,j\in S$，记

    $$P_{ij}^{(n)}=\Pr\{X_{m+n}=j\mid X_m=i\},\qquad P^{(n)}=(P_{ij}^{(n)}),$$

    称 $P_{ij}^{(n)}$ 为 $n$ 步转移概率，$P^{(n)}$ 为 $n$ 步转移矩阵；约定 $P^{(0)}=I$。由时齐性，定义与 $m$ 无关。

C–K 方程把 $n$ 步转移写成一步矩阵的幂，因而求分布演化化为矩阵乘法。

!!! abstract "定理 2.1（Chapman–Kolmogorov 方程）"
    对任意 $m,n\ge0$ 与 $i,j\in S$，

    $$P_{ij}^{(m+n)}=\sum_{k\in S}P_{ik}^{(m)}P_{kj}^{(n)},\qquad\text{即}\quad P^{(m+n)}=P^{(m)}P^{(n)}.$$

    特别地 $P^{(n)}=P^n$。

??? note "证明"
    **要证**：对任意 $m,n\ge0$ 与 $i,j\in S$，有 $P^{(m+n)}=P^{(m)}P^{(n)}$，从而 $P^{(n)}=P^n$。

    **第一步**（按第 $m$ 步状态分解）：事件 $\{X_m=k\}$（$k\in S$）两两不交且穷尽全部可能。由全概率公式、Markov 性与时齐性，

    $$P_{ij}^{(m+n)}=\sum_{k\in S}\Pr\{X_m=k\mid X_0=i\}\Pr\{X_{m+n}=j\mid X_m=k\}=\sum_{k\in S}P_{ik}^{(m)}P_{kj}^{(n)}.$$

    **第二步**（矩阵形式）：上式即 $P^{(m+n)}=P^{(m)}P^{(n)}$；由 $P^{(1)}=P$ 对 $n$ 归纳得 $P^{(n)}=P^n$。

    **结论**：$P^{(m+n)}=P^{(m)}P^{(n)}$ 且 $P^{(n)}=P^n$。$\square$

!!! example "例 2.1（两状态链的 n 步转移）"
    设

    $$P=\begin{pmatrix}1-\alpha&\alpha\\ \beta&1-\beta\end{pmatrix},\qquad 0<\alpha,\beta<1.$$

    求 $P^n$，并讨论 $n\to\infty$ 时 $P^n$ 是否收敛。

??? note "解答"
    矩阵 $P$ 可对角化，特征值为 $1$ 与 $1-\alpha-\beta$，计算得

    $$P^n=\frac{1}{\alpha+\beta}\begin{pmatrix}\beta&\alpha\\ \beta&\alpha\end{pmatrix}+\frac{(1-\alpha-\beta)^n}{\alpha+\beta}\begin{pmatrix}\alpha&-\alpha\\ -\beta&\beta\end{pmatrix}.$$

    由 $0<\alpha,\beta<1$ 知 $|1-\alpha-\beta|<1$，故第二项趋于零，$P^n$ 收敛到第一项；极限矩阵两行相同，与初始状态无关。$\square$

## 3. 状态分类

!!! abstract "定义 3.1（互达、周期、常返与暂留）"
    设 $\{X_n,n\ge0\}$ 为 $S$ 上的时齐 Markov 链，转移矩阵为 $P$。

    (i) 若存在 $n\ge0$ 使 $P_{ij}^{(n)}>0$，称 $j$ 从 $i$ **可达**（accessible），记 $i\to j$；若 $i\to j$ 且 $j\to i$，称 $i$ 与 $j$ **互达**（communicate），记 $i\leftrightarrow j$。互达关系把 $S$ 分成互达类；若全链只有一个类，称链**不可约**（irreducible）；若从类 $C$ 中的状态出发不能到达 $C$ 外的状态，称 $C$ 为**闭类**（closed class）。

    (ii) 若存在 $n\ge1$ 使 $P_{ii}^{(n)}>0$，定义状态 $i$ 的**周期**（period）为

    $$d(i)=\gcd\{n\ge1:P_{ii}^{(n)}>0\};$$

    $d(i)=1$ 时称 $i$ **非周期**（aperiodic）。

    (iii) 记 $f_{ij}^{(n)}=\Pr\{X_n=j,\ X_k\ne j,\ 1\le k<n\mid X_0=i\}$，$f_{ij}=\sum_{n\ge1}f_{ij}^{(n)}$。若 $f_{ii}=1$，称 $i$ **常返**（recurrent），否则称**暂留**（transient）；常返状态按平均返回时间 $\mu_i=\sum_{n\ge1}nf_{ii}^{(n)}$ 是否有限分为**正常返**与**零常返**。

常返意味着从 $i$ 出发以概率 $1$ 返回 $i$，暂留意味着以正概率从此不再返回。有限状态链的常返状态必为正常返，零常返只出现在无限状态链；判定时先由转移图分出互达类，再计算返回步数的最大公约数与级数 $\sum_{n\ge1}P_{ii}^{(n)}$ 的敛散性。

!!! abstract "定理 3.1（常返的级数判别）"
    状态 $i$ 常返当且仅当

    $$\sum_{n=1}^{\infty}P_{ii}^{(n)}=\infty;$$

    状态 $i$ 暂留当且仅当该级数收敛。

??? note "证明"
    **要证**：$i$ 常返（$f_{ii}=1$）当且仅当 $\sum_{n\ge1}P_{ii}^{(n)}=\infty$；$i$ 暂留（$f_{ii}<1$）时该级数收敛。

    **第一步**（返回次数）：令 $K=\sum_{n\ge1}\mathbf{1}_{\{X_n=i\}}$ 为从 $i$ 出发返回 $i$ 的次数（不计第 $0$ 步）。由 Markov 性，每次返回后过程重新开始，故 $\Pr\{K\ge k\mid X_0=i\}=f_{ii}^k$，$k\ge1$。

    **第二步**（期望与级数）：非负随机变量的尾和公式给出

    $$\mathbb{E}[K\mid X_0=i]=\sum_{k\ge1}f_{ii}^k=\frac{f_{ii}}{1-f_{ii}}\quad(f_{ii}<1),$$

    而 $f_{ii}=1$ 时该期望为 $+\infty$。另一方面，由非负项求和可交换，

    $$\sum_{n\ge1}P_{ii}^{(n)}=\sum_{n\ge1}\mathbb{E}[\mathbf{1}_{\{X_n=i\}}\mid X_0=i]=\mathbb{E}[K\mid X_0=i].$$

    **结论**：$f_{ii}=1$ 时级数发散；$f_{ii}<1$ 时级数等于 $f_{ii}/(1-f_{ii})<\infty$。$\square$

定理 3.1 在对称随机游走中的具体判据（含维数依赖）见[随机游走与分支过程](random-walk.md)第 3 节。

## 4. 平稳分布与极限分布

!!! abstract "定义 4.1（平稳分布）"
    设 $\{X_n,n\ge0\}$ 为 $S$ 上的时齐 Markov 链，转移矩阵为 $P$。若概率分布 $\pi=(\pi_j,j\in S)$ 满足

    $$\pi_j=\sum_{i\in S}\pi_iP_{ij},\qquad\sum_{j\in S}\pi_j=1\quad(\text{即 }\pi=\pi P),$$

    则称 $\pi$ 为**平稳分布**（stationary distribution）。若初始分布为 $\pi$，则每个 $X_n$ 的分布都是 $\pi$。

平稳分布是 $\pi=\pi P$ 的不动点，只依赖转移矩阵，不要求 $P^n$ 收敛。

!!! abstract "定义 4.2（极限分布）"
    若存在概率分布 $\pi=(\pi_j,j\in S)$ 使对一切 $i,j\in S$ 有

    $$\lim_{n\to\infty}P_{ij}^{(n)}=\pi_j,$$

    则称 $\pi$ 为链的**极限分布**（limiting distribution）。这里要求极限与起始状态 $i$ 无关。

极限分布刻画 $P^{(n)}$ 的逐点极限，它与平稳分布的定义不同，存在性也由不同条件保证。

!!! abstract "定理 4.1（有限不可约链的平稳分布与极限定理）"
    设 $\{X_n,n\ge0\}$ 为有限状态空间 $S$ 上的时齐 Markov 链，转移矩阵为 $P$，且链不可约。则：

    (i) 存在唯一平稳分布 $\pi=(\pi_j)$，且 $\pi_j>0$ 对一切 $j\in S$；

    (ii) 若 $d(i)=1$ 对一切 $i\in S$（链非周期），则 $\lim_{n\to\infty}P_{ij}^{(n)}=\pi_j$ 对一切 $i,j\in S$，即极限分布存在且等于 $\pi$。

??? note "证明"
    **要证**：不可约有限链有唯一平稳分布且各分量严格为正；非周期时 $P^{(n)}$ 逐点收敛到该平稳分布。

    先设链非周期。**第一步**（全正性）：对固定 $i$，返回步数集合 $R_i=\{n\ge1:P_{ii}^{(n)}>0\}$ 对加法封闭（由 C–K 方程），其最大公约数为 $d(i)=1$，故存在 $N_i$ 使 $n\ge N_i$ 时 $P_{ii}^{(n)}>0$（取有限个步数使其最大公约数为 $1$，它们模最小步数的非负组合覆盖所有剩余类）。由不可约性，对每对 $i,j$ 取 $m_{ij}$ 使 $P_{ij}^{(m_{ij})}>0$，再取足够大的 $N$ 使 $N-m_{ij}\ge N_i$，则

    $$P_{ij}^{(N)}=\sum_{k\in S}P_{ik}^{(N-m_{ij})}P_{kj}^{(m_{ij})}\ge P_{ii}^{(N-m_{ij})}P_{ij}^{(m_{ij})}>0.$$

    令 $\delta=\min_{i,j}P_{ij}^{(N)}>0$。

    **第二步**（耦合）：取两条独立同链 $X_n,Y_n$，分别从 $i,k$ 出发，首次相遇后同步演化，记首遇时刻为 $\tau$。若 $mN$ 时刻尚未相遇，则再走 $N$ 步后至少以 $\delta^2$ 的概率落入同一状态，故 $\Pr\{\tau>mN\}\le(1-\delta^2)^m\to0$；又对 $n\ge N$，$P_{ij}^{(n)}=\sum_lP_{il}^{(n-N)}P_{lj}^{(N)}\ge\delta$。

    **第三步**（收敛与平稳性）：在 $\{\tau\le n\}$ 上两链同步，故

    $$\big|P_{ij}^{(n)}-P_{kj}^{(n)}\big|=\big|\mathbb{E}[\mathbf{1}_{\{X_n=j\}}-\mathbf{1}_{\{Y_n=j\}}]\big|\le2\Pr\{\tau>n\}\to0.$$

    因此 $\pi_j=\lim_{n\to\infty}P_{ij}^{(n)}$ 存在且与 $i$ 无关；由 $\sum_jP_{ij}^{(n)}=1$ 得 $\sum_j\pi_j=1$，由第二步得 $\pi_j\ge\delta>0$。在 $P_{ij}^{(n+1)}=\sum_lP_{il}^{(n)}P_{lj}$ 中令 $n\to\infty$（有限和）得 $\pi=\pi P$；若 $\nu$ 平稳，则 $\nu_j=\sum_i\nu_iP_{ij}^{(n)}\to\sum_i\nu_i\pi_j=\pi_j$，故唯一。

    **第四步**（周期情形）：对一般有限不可约 $P$，令 $P'=(I+P)/2$。$P'$ 仍为转移矩阵、不可约，且 $P'_{ii}\ge1/2>0$，故非周期；由前三步 $P'$ 有唯一平稳分布 $\pi$。而 $\nu P'=\nu$ 当且仅当 $\nu P=\nu$，故 $P$ 也有唯一平稳分布 $\pi$。

    **结论**：不可约有限链有唯一平稳分布且各分量严格为正；非周期时极限分布存在并等于该平稳分布。$\square$

注意：平稳分布与极限分布不是同一个概念。有限不可约链不论周期如何都有唯一平稳分布（定理 4.1(i)）；只有当链非周期时极限分布才存在并等于它（定理 4.1(ii)），有限不可约周期链的 $P^n$ 不收敛。对有限可约链，平稳分布一般不唯一（可把各闭类的平稳分布按权重混合），极限分布也可能依赖初始状态或不存在。

## 5. 吸收链与基本矩阵

!!! abstract "定义 5.1（吸收链与基本矩阵）"
    设 $\{X_n,n\ge0\}$ 为有限状态空间 $S$ 上的时齐 Markov 链，转移矩阵为 $P$。若 $P_{ii}=1$，称 $i$ 为**吸收态**（absorbing state）；记 $A$ 为吸收态的集合。若从每个状态出发最终以概率 $1$ 进入 $A$，则称该链为**吸收链**（absorbing chain）。将状态排为暂留态 $T=S\setminus A$ 在前、$A$ 在后，则

    $$P=\begin{pmatrix}Q&R\\0&I\end{pmatrix},$$

    其中 $Q$ 为 $T$ 内的转移矩阵，$R$ 为 $T$ 到 $A$ 的转移矩阵。称 $N=(I-Q)^{-1}$ 为**基本矩阵**（fundamental matrix）。

$Q^n$ 记录走 $n$ 步后仍在暂留态的概率，故级数 $\sum_{n\ge0}Q^n$ 累积了吸收前的全部访问；基本矩阵把它写成一个可解的逆矩阵。

!!! abstract "定理 5.1（基本矩阵的性质）"
    对吸收链，$N=(I-Q)^{-1}=I+Q+Q^2+\cdots$，并且：

    (i) $N_{ij}$ 是从暂留态 $i$ 出发访问暂留态 $j$ 的期望次数（含第 $0$ 步）；

    (ii) 从 $i$ 出发最终被吸收态 $j$ 吸收的概率为 $(NR)_{ij}$；

    (iii) 从 $i$ 出发到被吸收的期望步数为 $(N\mathbf{1})_i$，其中 $\mathbf{1}$ 为全 $1$ 列向量。

??? note "证明"
    **要证**：$N=\sum_{n\ge0}Q^n$，且 (i)–(iii) 中的三条期望与概率公式成立。

    **第一步**（级数与逆矩阵）：由吸收性，对任意 $i\in T$，$\Pr\{X_n\in T\mid X_0=i\}=\sum_{j\in T}(Q^n)_{ij}\to0$，故 $Q^n\to0$（逐元素非负且行和趋于零）。于是 $(I-Q)\sum_{n=0}^{m}Q^n=I-Q^{m+1}\to I$，故 $\sum_{n\ge0}Q^n=(I-Q)^{-1}$。

    **第二步**（期望访问次数）：从 $i$ 出发第 $n$ 步处于暂留态 $j$ 的概率为 $(Q^n)_{ij}$，对 $n\ge0$ 求和即 $\mathbb{E}[\sum_{n\ge0}\mathbf{1}_{\{X_n=j\}}\mid X_0=i]=N_{ij}$，得 (i)。

    **第三步**（吸收概率与时间）：设 $b_{ij}$ 为从暂留态 $i$ 最终被吸收态 $j$ 吸收的概率，按第一步到达的状态分解得 $b_{ij}=R_{ij}+\sum_{k\in T}Q_{ik}b_{kj}$，即 $B=R+QB$，解得 $B=NR$，得 (ii)。设 $t_i$ 为期望吸收步数，同理 $t_i=1+\sum_{k\in T}Q_{ik}t_k$，即 $\mathbf{t}=\mathbf{1}+Q\mathbf{t}$，故 $\mathbf{t}=N\mathbf{1}$，得 (iii)。

    **结论**：$N=\sum_{n\ge0}Q^n=(I-Q)^{-1}$，三条结论均成立。$\square$

!!! example "例 5.1（三状态吸收链）"
    设 $S=\{0,1,2\}$，

    $$P=\begin{pmatrix}1&0&0\\ p&q&r\\ 0&0&1\end{pmatrix},\qquad p,q,r>0,\quad p+q+r=1.$$

    从状态 $1$ 出发，求最终被状态 $0$ 吸收的概率与平均吸收时间。

??? note "解答"
    暂留态集 $T=\{1\}$，故 $Q=(q)$、$R=(p\ \ r)$，于是 $N=(1-q)^{-1}$。由定理 5.1，被状态 $0$ 吸收的概率为 $(NR)_{1,0}=p/(1-q)=p/(p+r)$，平均吸收步数为 $(N\mathbf{1})_1=1/(1-q)=1/(p+r)$。$q$ 越大，在暂留态停留越久，平均吸收时间越长。$\square$

## 例题

!!! example "例 6.1（三状态周期链的平稳分布）"
    设链的转移矩阵为

    $$P=\begin{pmatrix}0&1&0\\ 0&0&1\\ 1&0&0\end{pmatrix}.$$

    求平稳分布，判断链是否不可约、是否非周期，并说明极限分布是否存在。

??? note "解答"
    解 $\pi=\pi P$ 得 $\pi_0=\pi_2$、$\pi_1=\pi_0$、$\pi_2=\pi_1$，归一化得 $\pi=(1/3,1/3,1/3)$。由 $0\to1\to2\to0$ 知三个状态互达，链不可约；从每个状态出发的返回步数都是 $3$ 的倍数且 $3$ 可达，故各状态周期均为 $3$，链是周期的。又 $P^3=I$，所以 $P^{3k}=I$、$P^{3k+1}=P$、$P^{3k+2}=P^2$，$P^n$ 不收敛，极限分布不存在；但由定理 4.1(i)，平稳分布存在且唯一。$\square$

## 习题

1. 设两状态链的转移矩阵为 $P=\begin{pmatrix}1-\alpha&\alpha\\ \beta&1-\beta\end{pmatrix}$，$0<\alpha,\beta<1$。求其平稳分布，并说明极限分布是否存在、是否等于该平稳分布。
2. 证明：若状态 $i$ 常返且 $i\leftrightarrow j$，则 $j$ 也常返。

??? note "习题答案"
    **1.** 由 $\pi=\pi P$ 得 $\pi_0(1-\alpha)+\pi_1\beta=\pi_0$，即 $\pi_1=\pi_0\alpha/\beta$；归一化得

    $$\pi=\left(\frac{\beta}{\alpha+\beta},\ \frac{\alpha}{\alpha+\beta}\right).$$

    两状态互达，链不可约；又 $P_{00}=1-\alpha>0$、$P_{11}=1-\beta>0$，各状态周期为 $1$，链非周期。由定理 4.1，极限分布存在并等于上述平稳分布。

    **2.** 由 $i\leftrightarrow j$，存在 $m,n\ge0$ 使 $P_{ji}^{(m)}>0$、$P_{ij}^{(n)}>0$。对任意 $s\ge1$，由 C–K 方程

    $$P_{jj}^{(m+s+n)}\ge P_{ji}^{(m)}P_{ii}^{(s)}P_{ij}^{(n)}.$$

    因 $i$ 常返，定理 3.1 给出 $\sum_{s\ge1}P_{ii}^{(s)}=\infty$，故上式对 $s$ 求和后 $\sum_tP_{jj}^{(t)}=\infty$；再由定理 3.1 知 $j$ 常返。$\square$

## 相关页面

- 先修：[随机过程引论](basics.md)、[Poisson 过程](poisson.md)
- 后续：[连续时间 Markov 链与生灭过程](continuous-markov.md)
- 对照：[平稳过程](stationary.md)、[随机游走与分支过程](random-walk.md)
