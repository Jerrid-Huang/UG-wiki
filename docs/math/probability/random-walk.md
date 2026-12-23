# 随机游走与分支过程

随机游走是独立同分布增量之和，分支过程是逐代繁衍的种群。前者问「能否回到原点、多久到达某点」，后者问「家族会不会灭绝」；本页用路径计数与概率母函数把这两个问题化为组合恒等式与函数方程，并给出常返性的维数判据与灭绝概率的最小根判别，这是母函数与独立增量工具在具体模型上的综合应用。

!!! tip "前置与后续"
    前置：独立增量（[随机过程引论](basics.md)）；概率母函数（[母函数、特征函数与极限定理](generating-functions.md)第 1 节）。
    后续：常返性的状态分类（[Markov 链](markov-chain.md)）；灭绝概率的鞅判别（[鞅过程](martingale.md)）；对照：连续时间极限（[Brown 运动](brownian.md)）。

## 1. 路径计数与反射原理

**动机**：每条路径的概率只由上升步数决定，概率问题先化为计数问题。

!!! abstract "定义 1.1（简单随机游走）"
    设 $X_1,X_2,\dots$ 独立同分布，$\Pr\{X_i=1\}=p$、$\Pr\{X_i=-1\}=q=1-p$。令 $S_0=a$、$S_n=a+X_1+\cdots+X_n$，称 $\{S_n,n\ge0\}$ 为从 $a$ 出发的**简单随机游走**（simple random walk），$p=q=\frac12$ 时称为**对称**的；把点 $(n,S_n)$ 顺次连成的折线称为它的**路径**。

固定总步数与净位移后，上升步数也被固定，故每条路径的概率只由它上升的步数决定：事件概率等于路径条数乘单条路径概率。

!!! abstract "命题 1.1（路径计数）"
    记 $r=\frac12(n+b-a)$。若 $r$ 是 $[0,n]$ 中的整数，则

    $$\Pr\{S_n=b\mid S_0=a\}=\binom nr p^rq^{n-r};$$

    若 $r$ 不是 $[0,n]$ 中的整数，则该概率为 $0$。

??? note "证明"
    **要证**：$S_0=a$ 时 $S_n=b$ 的概率由上式给出，不可达时为 $0$。

    **已知**：若一条路径向上 $r$ 步、向下 $l$ 步，则 $r+l=n$、$r-l=b-a$；满足这组步数的路径共 $\binom nr$ 条，每条概率为 $p^rq^l$。

    **第一步（解出两类步数）**：由 $r+l=n$ 与 $r-l=b-a$ 解得 $r=\frac12(n+b-a)$、$l=\frac12(n-b+a)$。$r$ 不在 $[0,n]$ 中或不是整数时不存在这样的路径。

    **第二步（计数并求和）**：$r$ 固定后，一条路径由「哪 $r$ 步向上」唯一确定，故共有 $\binom nr$ 条互不相交的路径，每条概率为 $p^rq^l$，相加即得。$\square$

!!! abstract "命题 1.2（反射原理）"
    记 $N_n(a,b)$ 为从 $(0,a)$ 到 $(n,b)$ 的 $n$ 步路径数，$N_n^0(a,b)$ 为其中至少一次落在 $x$ 轴（即某个 $S_k=0$）的路径数。若 $a,b>0$，则

    $$N_n^0(a,b)=N_n(-a,b).$$

??? note "证明"
    **要证**：$a,b>0$ 时，从 $(0,a)$ 出发、中途触及 $0$、$n$ 步到达 $b$ 的路径数与从 $(0,-a)$ 到 $(n,b)$ 的路径数相等。

    **已知**：从 $0$ 之下出发、终点在 $0$ 之上的路径必在某个时刻首次到达 $0$。

    **第一步（构造映射）**：取一条从 $(0,-a)$ 到 $(n,b)$ 的路径，设 $k$ 为其首次到达 $0$ 的时刻；把 $0\le j\le k$ 一段的纵坐标 $S_j$ 改为 $-S_j$。起点因此变为 $a$，终点不变，并在 $k$ 时刻触及 $0$。

    **第二步（验证互逆）**：反过来，任何从 $(0,a)$ 出发并触及 $0$ 的路径都有唯一的最早触及时刻 $k$，把前 $k$ 段再翻转一次就回到从 $(0,-a)$ 出发的路径；两次翻转互为逆运算，故两类路径一一配对。$\square$

!!! abstract "推论 1.1（投票定理）"
    $b>0$ 时，从 $(0,0)$ 到 $(n,b)$ 且对 $1\le k\le n$ 有 $S_k\ne0$ 的路径数为

    $$\frac bnN_n(0,b).$$

??? note "证明"
    **要证**：所求路径数为 $\frac bnN_n(0,b)$。

    **已知**：命题 1.1、命题 1.2；这类路径的第一步必到 $1$——若第一步到 $-1$，则从 $0$ 之下出发而终点 $b>0$，路径必再经过 $0$。

    **第一步（扣除触及 $0$ 的路径）**：第一步固定后，路径数为 $N_{n-1}(1,b)-N_{n-1}^0(1,b)$；由命题 1.2，$N_{n-1}^0(1,b)=N_{n-1}(-1,b)$。

    **第二步（代入组合数）**：记 $m=\frac12(n+b)$，则 $N_n(0,b)=\binom nm$，且

    $$N_{n-1}(1,b)=\binom{n-1}{m-1},\qquad N_{n-1}(-1,b)=\binom{n-1}{m}.$$

    **第三步（合并）**：由 $\binom{n-1}{m-1}=\frac mn\binom nm$ 与 $\binom{n-1}{m}=\frac{n-m}{n}\binom nm$，两者之差为 $\frac{2m-n}{n}\binom nm=\frac bnN_n(0,b)$。$\square$

投票定理的名字来自如下解释：若甲得 $\alpha$ 票、乙得 $\beta$ 票且 $\alpha>\beta$，把甲、乙的票分别记作 $+1$ 与 $-1$，全程严格领先即路径不回到 $0$；总路径数为 $\binom{\alpha+\beta}{\alpha}$，由推论 1.1，不回到 $0$ 的路径占比为 $(\alpha-\beta)/(\alpha+\beta)$，即所求概率。

## 2. 首达时间与最大值

!!! abstract "定义 2.1（首达时间与首返时间）"
    设 $S_0=0$。称

    $$T_b=\min\{n\ge0:S_n=b\},\qquad T_0^+=\min\{n\ge1:S_n=0\}$$

    为到达 $b$ 的**首达时间**（hitting time）与回到原点的**首返时间**（first return time），约定集合为空时取 $+\infty$。

两者都可能取 $+\infty$；$T_0^+$ 排除 $n=0$，从而非平凡地度量「返回」。

!!! abstract "定理 2.1（首达时间定理）"
    设 $S_0=0$、$b,n\ge1$，则

    $$\Pr\{T_b=n\}=\frac bn\Pr\{S_n=b\}.$$

??? note "证明"
    **要证**：首次在 $n$ 步到达 $b$ 的概率等于 $\frac bn\Pr\{S_n=b\}$。

    **已知**：命题 1.1 的路径计数；推论 1.1；路径反转与平移不改变路径数。

    **第一步（时间反演）**：$T_b=n$ 等价于 $S_n=b$ 且 $S_k<b$（$k<n$）。令 $R_j=S_{n-j}$，则 $R_0=b$、$R_n=0$ 且 $R_j<b$（$j\ge1$）；把这条路径向下平移 $b$，得到从 $0$ 到 $-b$、且不回到 $0$ 的路径。反之亦然，故所求路径数等于从 $0$ 到 $-b$、不回到 $0$ 的路径数。

    **第二步（用推论 1.1）**：把上述路径上下翻转，终点 $-b$ 变为 $b$，不回到 $0$ 不变；由推论 1.1，其条数为 $\frac bnN_n(0,b)$。

    **第三步（乘上单条概率）**：这些路径的上升步数都是 $\frac{n+b}{2}$，故 $\Pr\{T_b=n\}=\frac bnN_n(0,b)p^{\frac{n+b}{2}}q^{\frac{n-b}{2}}=\frac bn\Pr\{S_n=b\}$。$\square$

!!! abstract "定理 2.2（最大值的分布）"
    设 $S_0=0$、$p=q=\frac12$，$M_n=\max\{S_k:0\le k\le n\}$。则对 $r,n\ge1$ 有

    $$\Pr\{M_n\ge r\}=2\Pr\{S_n\ge r\}-\Pr\{S_n=r\}.$$

??? note "证明"
    **要证**：对称游走的 $M_n$ 满足上式。

    **已知**：命题 1.1 与对称性；终点 $b<r$ 的路径若触及水平 $r$，则在首次触及 $r$ 后关于 $y=r$ 翻转，与从 $(0,0)$ 到 $(n,2r-b)$ 的路径一一对应。

    **第一步（终点不低于 $r$）**：$S_n=b\ge r$ 时自然有 $M_n\ge r$，这部分概率为 $\Pr\{S_n\ge r\}$。

    **第二步（终点低于 $r$）**：$b<r$ 时 $\{M_n\ge r\}$ 等价于路径触及 $r$；由已知，这类路径的条数为 $N_n(0,2r-b)$，故这部分概率为 $\sum_{b<r}\Pr\{S_n=2r-b\}=\sum_{b'>r}\Pr\{S_n=b'\}=\Pr\{S_n\ge r+1\}$（$b\mapsto2r-b$ 在可达格点上双射）。

    **第三步（相加）**：$\Pr\{M_n\ge r\}=\Pr\{S_n\ge r\}+\Pr\{S_n\ge r+1\}=2\Pr\{S_n\ge r\}-\Pr\{S_n=r\}$。$\square$

「走到过某高度」的概率约为「终点在该高度之上」的两倍，多出的部分正是先上去又落回的路径。

## 3. 常返性与维数

!!! abstract "定义 3.1（常返与暂留）"
    设 $S_0=0$。若 $\Pr\{T_0^+<\infty\}=1$，称游走**常返**（recurrent）；若该概率小于 $1$，称**暂留**（transient）。常返但 $\mathbb{E}T_0^+=+\infty$ 时，称它**零常返**（null recurrent）。

记 $f=\Pr\{T_0^+<\infty\}$；$f=1$ 即每次出发都几乎必然返回，$f<1$ 则有正概率一去不回。

!!! abstract "命题 3.1（访问次数判据）"
    记 $u_n=\Pr\{S_n=0\}$。游走常返当且仅当

    $$\sum_{n\ge0}u_n=+\infty .$$

??? note "证明"
    **要证**：$\sum_nu_n=\infty$ 与 $\Pr\{T_0^+<\infty\}=1$ 等价。

    **已知**：记 $V=\#\{n\ge0:S_n=0\}$、$f=\Pr\{T_0^+<\infty\}$；由独立增量与平移性，每次返回 $0$ 后过程重新开始，故 $\Pr\{V\ge k\}=f^{k-1}$（$k\ge1$）。

    **第一步（期望的两种算法）**：由非负项可交换求和与期望，$\sum_{n\ge0}u_n=\mathbb{E}V$；另一方面 $\mathbb{E}V=\sum_{k\ge1}\Pr\{V\ge k\}=\sum_{k\ge1}f^{k-1}$，它等于 $1/(1-f)$（$f<1$）或 $+\infty$（$f=1$）。

    **第二步（比较）**：$\sum_nu_n$ 有限当且仅当 $f<1$，故发散当且仅当 $f=1$。$\square$

!!! abstract "定理 3.1（一维的漂移与常返）"
    一维简单随机游走：$p\ne q$ 时暂留；$p=q=\frac12$ 时常返，并且零常返。

??? note "证明"
    **要证**：$p\ne q$ 暂留；$p=\frac12$ 常返且 $\mathbb{E}T_0^+=+\infty$。

    **已知**：命题 1.1 给出 $u_{2n}=\binom{2n}{n}(pq)^n$、$u_{2n+1}=0$；二项级数 $\sum_{n\ge0}\binom{2n}{n}x^n=(1-4x)^{-1/2}$。

    **第一步（首次返回的分解）**：记 $f_n=\Pr\{T_0^+=n\}$、$F(s)=\sum_{n\ge1}f_ns^n$、$U(s)=\sum_{n\ge0}u_ns^n$。按首次返回时刻分解 $u_n=\sum_{k=1}^nf_ku_{n-k}$（$n\ge1$），两边乘 $s^n$ 求和得 $U(s)=1+F(s)U(s)$，即 $F(s)=1-1/U(s)$。

    **第二步（母函数闭式）**：由已知，$U(s)=\sum_n\binom{2n}{n}(pqs^2)^n=(1-4pqs^2)^{-1/2}$，故 $F(s)=1-\sqrt{1-4pqs^2}$。

    **第三步（令 $s\uparrow1$）**：由各项非负与单调收敛，$f=\Pr\{T_0^+<\infty\}=\lim_{s\uparrow1}F(s)=1-\sqrt{1-4pq}=1-|p-q|$，它等于 $1$ 当且仅当 $p=q=\frac12$。

    **第四步（零常返）**：$p=\frac12$ 时 $F(s)=1-\sqrt{1-s^2}$，$F'(s)=s/\sqrt{1-s^2}\to\infty$，由各项非负与单调收敛，$\mathbb{E}T_0^+=\lim_{s\uparrow1}F'(s)=+\infty$。$\square$

!!! abstract "定理 3.2（二维与高维的常返性）"
    对 $d\ge2$，设 $\{S_n^{(d)},n\ge0\}$ 为 $\mathbb{Z}^d$ 上的对称简单随机游走：每步等概率走到 $2d$ 个最近邻之一。则 $d=2$ 时它常返，$d\ge3$ 时它暂留。

??? note "证明"
    **要证**：二维常返，三维及以上暂留。

    **已知**：命题 3.1 的判据；二维的精确式 $\Pr\{S_{2n}^{(2)}=0\}=\binom{2n}{n}^2 4^{-2n}$（两坐标独立，各自回 $0$）；三维及以上的局部极限定理 $\Pr\{S_{2n}^{(d)}=0\}\sim C_dn^{-d/2}$（$C_d>0$ 只依赖 $d$；见[母函数、特征函数与极限定理](generating-functions.md)第 5 节）。

    **第一步（二维）**：由 $\binom{2n}{n}\sim4^n/\sqrt{\pi n}$ 得 $\Pr\{S_{2n}^{(2)}=0\}\sim\frac{1}{\pi n}$，故 $\sum_n\Pr\{S_{2n}^{(2)}=0\}=\infty$，二维常返。

    **第二步（三维及以上）**：$d\ge3$ 时 $\Pr\{S_{2n}^{(d)}=0\}\sim C_dn^{-d/2}$，而 $\sum_nn^{-d/2}<\infty$，故暂留。$\square$

二维虽常返，但平均返回时间发散（零常返）；三维及以上以正概率一去不回。维数升高使返回概率从 $n^{-1}$ 的量级降到 $n^{-d/2}$，级数由发散变为收敛。

## 4. Galton–Watson 分支过程

!!! abstract "定义 4.1（Galton–Watson 过程）"
    设 $\{X_{n,i}:n\ge0,i\ge1\}$ 独立同分布、取非负整数值；以 $X$ 表示与 $X_{0,1}$ 同分布的随机变量，记 $f_k=\Pr\{X=k\}$、$G(s)=\mathbb{E}s^X$（$0\le s\le1$）、$\mu=\mathbb{E}X$、$\sigma^2=\operatorname{Var}X$（约定可为 $+\infty$）。令 $Z_0=1$，并递归定义

    $$Z_{n+1}=\sum_{i=1}^{Z_n}X_{n,i},\qquad n\ge0$$

    （空和取 $0$）。称 $\{Z_n,n\ge0\}$ 为 **Galton–Watson 分支过程**，$Z_n$ 为第 $n$ 代个体数，$f_k$ 为**后代分布**，$G$ 为概率母函数。

不同个体的后代相互独立；给定 $Z_{n-1}=m$，$Z_n$ 是 $m$ 个独立同分布的后代分布之和，这是下文母函数迭代的依据。

!!! abstract "定理 4.1（第 n 代母函数的迭代）"
    记 $G_n(s)=\mathbb{E}s^{Z_n}$。则 $G_0(s)=s$，且 $G_n=G_{n-1}\circ G$（$n\ge1$），故 $G_n$ 是 $G$ 的 $n$ 次复合。

??? note "证明"
    **要证**：$G_0(s)=s$，且 $G_n(s)=G_{n-1}(G(s))$ 对一切 $n\ge1$ 成立。

    **已知**：定义 4.1 的独立同分布假设；$G_Y(s)=\mathbb{E}s^Y$。

    **第一步（初始值）**：$Z_0=1$ 给出 $G_0(s)=\mathbb{E}s^{Z_0}=s$。

    **第二步（条件于上一代）**：对 $m\ge0$，给定 $Z_{n-1}=m$ 时 $Z_n=\sum_{i=1}^mX_{n-1,i}$ 是 $m$ 个独立同分布变量之和，故 $\mathbb{E}[s^{Z_n}\mid Z_{n-1}=m]=G(s)^m$。

    **第三步（再取期望）**：$G_n(s)=\sum_{m\ge0}\Pr\{Z_{n-1}=m\}G(s)^m=G_{n-1}(G(s))$。反复使用得 $G_n$ 是 $G$ 的 $n$ 次复合。$\square$

!!! abstract "命题 4.1（前两阶矩）"
    设 $0<\mu<\infty$、$\sigma^2<\infty$。则 $\mathbb{E}Z_n=\mu^n$，且

    $$\operatorname{Var}Z_n=\sigma^2\mu^{n-1}\frac{\mu^n-1}{\mu-1}\ (\mu\ne1),\qquad \operatorname{Var}Z_n=n\sigma^2\ (\mu=1).$$

??? note "证明"
    **要证**：均值与方差的上述表达式。

    **已知**：条件方差公式（对随机变量 $W$ 与 $N$）$\operatorname{Var}W=\mathbb{E}[\operatorname{Var}(W\mid N)]+\operatorname{Var}(\mathbb{E}[W\mid N])$；给定 $Z_n=m$ 时 $\mathbb{E}[Z_{n+1}\mid Z_n=m]=m\mu$、$\operatorname{Var}(Z_{n+1}\mid Z_n=m)=m\sigma^2$。

    **第一步（均值）**：由条件期望 $\mathbb{E}Z_{n+1}=\mu\mathbb{E}Z_n$ 与 $\mathbb{E}Z_0=1$ 得 $\mathbb{E}Z_n=\mu^n$。

    **第二步（方差的递推）**：记 $v_n=\operatorname{Var}Z_n$，条件方差公式给出 $v_{n+1}=\sigma^2\mathbb{E}Z_n+\mu^2v_n=\sigma^2\mu^n+\mu^2v_n$，且 $v_0=0$。

    **第三步（解递推）**：逐次代入得 $v_n=\sigma^2\sum_{k=0}^{n-1}\mu^{n-1+k}=\sigma^2\mu^{n-1}\frac{\mu^n-1}{\mu-1}$（$\mu\ne1$）；$\mu=1$ 时每一项都是 $\sigma^2$，故 $v_n=n\sigma^2$。$\square$

## 5. 灭绝概率

!!! abstract "定义 5.1（灭绝概率）"
    设 $Z_0=1$。由于 $Z_n=0$ 蕴含 $Z_{n+1}=0$，事件 $\{Z_n=0\}$ 随 $n$ 递增；称

    $$\rho=\Pr\{\exists n\ge1:Z_n=0\}=\lim_{n\to\infty}\Pr\{Z_n=0\}$$

    为**灭绝概率**（extinction probability）。

$\rho=1$ 表示几乎必然灭绝，$\rho<1$ 表示有正概率延续无穷代。

!!! abstract "定理 5.1（灭绝概率是最小根）"
    设 $p_0=\Pr\{X=0\}>0$、$\mu<\infty$。则灭绝概率 $\rho$ 是方程 $s=G(s)$ 在 $[0,1]$ 上的最小非负根，且 $\rho=1$ 当且仅当 $\mu\le1$。

??? note "证明"
    **要证**：$\rho=G(\rho)$，$\rho$ 最小，且 $\rho=1\iff\mu\le1$。

    **已知**：由定义 5.1 与定理 4.1，$q_n=\Pr\{Z_n=0\}=G_n(0)\uparrow\rho$，且 $G_n$ 是 $G$ 的 $n$ 次迭代，故 $q_{n+1}=G(q_n)$；$G$ 在 $[0,1]$ 上连续、单调不减、凸（在 $(0,1)$ 上 $G''(s)=\mathbb{E}[X(X-1)s^{X-2}]\ge0$），$G(1)=1$、$G'(1^-)=\mu$。

    **第一步（极限满足方程）**：在 $q_{n+1}=G(q_n)$ 中令 $n\to\infty$，由 $G$ 连续与 $q_n\uparrow\rho$ 得 $\rho=G(\rho)$。

    **第二步（最小性）**：设 $r\in[0,1]$ 也满足 $G(r)=r$。由 $q_1=G(0)\le G(r)=r$ 与 $G$ 单调，归纳得 $q_n\le r$，取极限得 $\rho\le r$。

    **第三步（$\mu\le1$ 时 $\rho=1$）**：凸性给出 $G(s)\ge G(1)+G'(1^-)(s-1)=1+\mu(s-1)$。若 $\mu<1$ 且 $s<1$，右端大于 $s$，故 $[0,1)$ 内无根；若 $\mu=1$，由 $p_0>0$ 知 $G$ 在 $(0,1)$ 上严格凸（否则 $X$ 只取 $0,1$，将有 $\mu<1$），同样得 $G(s)>s$ 对 $s<1$ 成立。因此两种情形都有 $\rho=1$。

    **第四步（$\mu>1$ 时 $\rho<1$）**：令 $\varphi(s)=G(s)-s$，则 $\varphi(1)=0$、$\varphi(0)=p_0>0$、$\varphi'(1)=\mu-1>0$，故 $s$ 略小于 $1$ 时 $\varphi(s)<0$。由介值定理，$\varphi$ 在 $(0,1)$ 内有零点 $r$，再由第二步得 $\rho\le r<1$。$\square$

临界情形 $\mu=1$ 中 $\mathbb{E}Z_n\equiv1$，群体却仍以概率 $1$ 灭绝：均值不反映几乎必然的灭绝。相关鞅论证见[鞅过程](martingale.md)。

## 例题

!!! example "例 6.1（首达时间的期望）"
    设 $p=\frac35$、$q=\frac25$。求 $\Pr\{T_2<\infty\}$ 与 $\mathbb{E}T_2$。

??? note "解答"
    **命中概率**：由强大数律（[母函数、特征函数与极限定理](generating-functions.md)第 4 节），$S_n/n\to p-q=\frac15$ 几乎必然，故 $S_n\to+\infty$，从而 $\Pr\{T_2<\infty\}=1$。

    **访问次数**：记 $W=\#\{n\ge1:S_n=2\}$。由定理 3.1 的证明与平移性，从 $2$ 出发再次回到 $2$ 的概率为 $f=1-|p-q|=\frac45$，故 $\Pr\{W\ge k\}=f^{k-1}$，$\mathbb{E}W=\frac1{1-f}=5$。

    **求期望**：由定理 2.1 与 $\sum_{n\ge1}\Pr\{S_n=2\}=\mathbb{E}W$（非负项求和），

    $$\mathbb{E}T_2=\sum_{n\ge1}n\cdot\frac2n\Pr\{S_n=2\}=2\mathbb{E}W=10.$$

    与[鞅过程](martingale.md)中 Wald 等式给出的 $2/(p-q)=10$ 一致。$\square$

!!! example "例 6.2（几何后代分布）"
    设后代分布为 $f_k=(1-\theta)\theta^k$（$k\ge0$），$\theta=\frac23$。求 $\mu$ 与灭绝概率。

??? note "解答"
    母函数为 $G(s)=\sum_{k\ge0}(1-\theta)\theta^ks^k=\frac{1-\theta}{1-\theta s}=\frac{1/3}{1-2s/3}$，故 $\mu=G'(1)=\frac{\theta}{1-\theta}=2$。由定理 5.1，灭绝概率是方程的最小根，解

    $$s=\frac{1-\theta}{1-\theta s}\iff2s^2-3s+1=0\iff s=1\ \text{或}\ s=\tfrac12,$$

    故 $\rho=\frac12$。这与 $\mu>1$ 时灭绝不必然发生（定理 5.1）一致。$\square$

## 习题

1. 设 $S$ 为对称简单随机游走，$S_0=0$。求 $\Pr\{T_1=3\}$ 与 $\Pr\{M_3\ge1\}$，并用长度为 $3$ 的路径枚举核对后者。
2. 设分支过程的后代分布为 $\Pr\{X=0\}=\frac14$、$\Pr\{X=2\}=\frac34$。求灭绝概率、$\mathbb{E}Z_n$ 与 $\operatorname{Var}Z_n$。

??? note "习题答案"
    **1.** 由定理 2.1，$\Pr\{T_1=3\}=\frac13\Pr\{S_3=1\}=\frac13\cdot\frac38=\frac18$。由定理 2.2，$\Pr\{M_3\ge1\}=2\Pr\{S_3\ge1\}-\Pr\{S_3=1\}=2\cdot\frac12-\frac38=\frac58$。枚举 $8$ 条等可能路径，$S_3=1$ 的有 $3$ 条，$S_3=-1$ 的有 $3$ 条，$S_3=3$ 与 $S_3=-3$ 各 $1$ 条；触及 $1$ 的有 $5$ 条，与公式一致。
    **2.** $G(s)=\frac14+\frac34s^2$，$\mu=\frac32>1$。解 $s=\frac14+\frac34s^2$ 得 $s=1$ 或 $s=\frac13$，故灭绝概率为 $\frac13$。均值 $\mathbb{E}Z_n=(\frac32)^n$；由 $\sigma^2=\mathbb{E}X^2-\mu^2=3-\frac94=\frac34$ 与命题 4.1，$\operatorname{Var}Z_n=\frac34\cdot(\frac32)^{n-1}\cdot\frac{(3/2)^n-1}{1/2}=(\frac32)^n\bigl[\,(\frac32)^n-1\,\bigr]$。

## 相关页面

- 先修：[随机过程引论](basics.md)、[母函数、特征函数与极限定理](generating-functions.md)
- 后续：[Markov 链](markov-chain.md)、[鞅过程](martingale.md)
- 对照：[Brown 运动](brownian.md)
- 延伸：[概率与随机过程](index.md)
