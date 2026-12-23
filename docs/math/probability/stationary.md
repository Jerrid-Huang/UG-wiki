# 平稳过程

平稳过程的概率性质在时间平移下不变，适合描述没有固定起点的信号、噪声与长期运行系统。本页先区分严平稳与宽平稳，再研究协方差函数的基本性质、遍历性、功率谱密度以及线性滤波下的谱变换，建立平稳过程的时域—频域工具。

!!! tip "前置与后续"
    前置：[随机过程引论](basics.md)（均值、协方差函数与 Gauss 过程）；[Poisson 过程](poisson.md)（独立、平稳增量的直观）。
    后续：[Brown 运动](brownian.md)（平稳增量）、[鞅过程](martingale.md)（另一类时间相依结构）；对照：[Markov 链](markov-chain.md)（平稳分布与极限分布）。

## 1. 严平稳与宽平稳

!!! abstract "定义 1.1（严平稳过程）"
    设 $\{X(t),t\in T\}$ 为实值随机过程，其中 $T=\mathbb{R}$ 或 $\mathbb{Z}$。若对任意 $k\ge1$、任意 $t_1<\cdots<t_k$ 与任意 $h$（使 $t_i+h\in T$），都有

    $$(X(t_1),\dots,X(t_k))\stackrel{d}{=}(X(t_1+h),\dots,X(t_k+h)),$$

    则称 $\{X(t)\}$ 为**严平稳过程**（strictly stationary process），其中 $\stackrel{d}{=}$ 表示同分布。

严平稳要求全部有限维分布在时间平移下不变，因此对概率结构的要求很强。

!!! abstract "定义 1.2（宽平稳过程与协方差函数）"
    设 $\{X(t),t\in T\}$ 为实值过程且 $\mathbb{E}X^2(t)<\infty$。若

    (i) $\mathbb{E}X(t)=m$ 与 $t$ 无关；

    (ii) $\operatorname{Cov}(X(t+\tau),X(t))$ 只依赖 $\tau$，与 $t$ 无关，

    则称 $\{X(t)\}$ 为**宽平稳过程**（wide-sense stationary process），记 $R(\tau)=\operatorname{Cov}(X(t+\tau),X(t))$ 为**协方差函数**（自协方差函数）；当 $R(0)>0$ 时，$\rho(\tau)=R(\tau)/R(0)$ 称为**标准自相关函数**。

宽平稳只约束前两阶矩；$R(0)=\operatorname{Var}X(t)$，均值为零时它也等于平均功率。

!!! abstract "定理 1.1（严平稳与宽平稳的关系）"
    设 $\{X(t),t\in T\}$（$T=\mathbb{R}$ 或 $\mathbb{Z}$）严平稳且 $\mathbb{E}X^2(t)<\infty$。则 $\{X(t)\}$ 是宽平稳过程。

??? note "证明"
    **要证**：严平稳且二阶矩有限时，均值函数为常数，协方差函数只依赖时间差。

    **第一步**：取任意 $t,t'\in T$，令 $h=t'-t$。由定义 1.1 的一维情形，$X(t')\stackrel{d}{=}X(t)$，故 $\mathbb{E}X(t')=\mathbb{E}X(t)$，均值与 $t$ 无关。

    **第二步**：对 $\tau\ge0$（使 $t,t+\tau\in T$）与任意 $t$，由定义 1.1 的二维情形并平移 $-t$，$(X(t+\tau),X(t))\stackrel{d}{=}(X(\tau),X(0))$，故 $\operatorname{Cov}(X(t+\tau),X(t))$ 只依赖 $\tau$；当 $\tau<0$ 时交换两坐标并由协方差对称性得同样结论。结合第一步即得宽平稳。$\square$

反向不成立：宽平稳只约束前两阶矩，不要求有限维分布平移不变。例如令 $\{X_n,n\in\mathbb{Z}\}$ 相互独立，奇数项以等概率取 $\pm1$，偶数项以概率 $3/4$ 取 $0$、各以概率 $1/8$ 取 $\pm2$；则均值均为 $0$、方差均为 $1$、互协方差均为 $0$，故宽平稳，但一维分布随 $n$ 的奇偶变化。

## 2. 相关函数的性质

!!! abstract "定义 2.1（非负定函数）"
    设 $T=\mathbb{R}$ 或 $\mathbb{Z}$，$f:T\to\mathbb{R}$。若对任意 $n\ge1$、任意 $t_1,\dots,t_n\in T$ 与任意实数 $a_1,\dots,a_n$，都有

    $$\sum_{i=1}^{n}\sum_{j=1}^{n}a_i a_j f(t_i-t_j)\ge0,$$

    则称 $f$ 为**非负定函数**（nonnegative definite function）。

当取 $n$ 个时刻时，二次型 $\sum_{i,j}a_i a_j f(t_i-t_j)$ 非负；这是协方差函数的核心结构。

!!! abstract "定理 2.1（协方差函数的基本性质）"
    设 $\{X(t),t\in T\}$（$T=\mathbb{R}$ 或 $\mathbb{Z}$）为宽平稳过程，$R$ 为其协方差函数。则

    (i) $R(-\tau)=R(\tau)$，且 $R(0)=\operatorname{Var}X(t)\ge0$；

    (ii) $|R(\tau)|\le R(0)$；

    (iii) $R$ 是非负定函数，即对任意 $t_1,\dots,t_n\in T$ 与实数 $a_1,\dots,a_n$，有 $\sum_{i,j}a_i a_jR(t_i-t_j)\ge0$。

??? note "证明"
    **要证**：$R$ 满足 (i)、(ii)、(iii)。

    **第一步**（偶性）：由协方差的对称性与平稳性，
    $$R(-\tau)=\operatorname{Cov}(X(t-\tau),X(t))=\operatorname{Cov}(X(t),X(t-\tau))=R(\tau);$$
    而 $R(0)=\operatorname{Cov}(X(t),X(t))=\operatorname{Var}X(t)\ge0$。

    **第二步**（有界性）：对 $X(t+\tau)$ 与 $X(t)$ 用 Cauchy–Schwarz 不等式，
    $$|R(\tau)|\le\sqrt{\operatorname{Var}X(t+\tau)\operatorname{Var}X(t)}=R(0).$$

    **第三步**（非负定性）：对任意 $t_1,\dots,t_n$ 与实数 $a_1,\dots,a_n$，随机变量 $\sum_{i=1}^{n}a_i(X(t_i)-m)$ 的方差非负，故
    $$0\le\operatorname{Var}\Big(\sum_{i=1}^{n}a_i(X(t_i)-m)\Big)=\sum_{i=1}^{n}\sum_{j=1}^{n}a_i a_jR(t_i-t_j).$$
    因此 $R$ 满足 (i)–(iii)。$\square$

这三条分别说明 $R$ 是偶函数、$R(0)$ 控制其全体取值、且任意有限时刻的二次型非负。

## 3. 遍历性

!!! abstract "定义 3.1（均值遍历性）"
    设 $\{X(t),t\in\mathbb{R}\}$ 为宽平稳过程，$m=\mathbb{E}X(0)$，对 $T>0$ 令 $\bar X_T=\frac1T\int_0^T X(t)\,\mathrm{d}t$。若

    $$\lim_{T\to\infty}\mathbb{E}(\bar X_T-m)^2=0,$$

    则称 $\{X(t)\}$ **均值有遍历性**（ergodic in the mean）。

遍历性把一条轨道上的长期时间平均与集合平均 $m$ 联系起来，使观测一条足够长的轨道可以估计总体均值。

!!! abstract "定理 3.1（均值遍历性判据）"
    设 $\{X(t),t\in\mathbb{R}\}$ 为宽平稳过程，$R$ 为其协方差函数。则 $\{X(t)\}$ 均值有遍历性当且仅当

    $$\lim_{T\to\infty}\frac1T\int_0^T\left(1-\frac{\tau}{T}\right)R(\tau)\,\mathrm{d}\tau=0.$$

??? note "证明"
    **要证**：$\mathbb{E}(\bar X_T-m)^2\to0$ 当且仅当上述条件成立。

    **第一步**：由 $\mathbb{E}X(t)=m$ 得 $\mathbb{E}\bar X_T=m$，故 $\mathbb{E}(\bar X_T-m)^2=\operatorname{Var}\bar X_T$。又由 $\mathbb{E}|(X(t)-m)(X(s)-m)|\le R(0)$，有限区间上可交换期望与积分，于是
    $$\operatorname{Var}\bar X_T=\frac{1}{T^2}\int_0^T\int_0^T R(t-s)\,\mathrm{d}t\,\mathrm{d}s.$$

    **第二步**：令 $\tau=t-s$。对固定的 $\tau\in[-T,T]$，$s$ 的允许区间长度为 $T-|\tau|$，故
    $$\int_0^T\int_0^T R(t-s)\,\mathrm{d}t\,\mathrm{d}s=\int_{-T}^T(T-|\tau|)R(\tau)\,\mathrm{d}\tau=2\int_0^T(T-\tau)R(\tau)\,\mathrm{d}\tau,$$
    其中使用了定理 2.1(i) 的 $R(-\tau)=R(\tau)$。因此
    $$\operatorname{Var}\bar X_T=\frac{2}{T^2}\int_0^T(T-\tau)R(\tau)\,\mathrm{d}\tau=\frac{2}{T}\int_0^T\left(1-\frac{\tau}{T}\right)R(\tau)\,\mathrm{d}\tau.$$

    **第三步**：$\mathbb{E}(\bar X_T-m)^2\to0$ 等价于右端趋于 $0$；去掉常数因子 $2$ 后即得判别条件。$\square$

由判据可见，即使 $R(\tau)$ 不趋于 $0$，只要加权平均趋于 $0$，均值遍历性仍可成立。

## 4. 功率谱密度

!!! abstract "定义 4.1（功率谱密度）"
    设 $\{X(t),t\in\mathbb{R}\}$ 为零均值宽平稳过程。对 $T>0$ 与 $\omega\in\mathbb{R}$，令

    $$F_T(\omega)=\int_{-T}^{T}X(t)\,\mathrm{e}^{-\mathrm{i}\omega t}\,\mathrm{d}t.$$

    若极限

    $$S(\omega)=\lim_{T\to\infty}\frac{1}{2T}\mathbb{E}|F_T(\omega)|^2$$

    存在，则称 $S(\omega)$ 为过程的**功率谱密度**（power spectral density）。

定义中的 $\mathbb{E}|F_T|^2/(2T)$ 是截断轨道在频率 $\omega$ 处的平均能量；因为 $X$ 实值，$S$ 非负且为偶函数，它描述频率 $\omega$ 附近单位频带对平均功率的贡献。

!!! abstract "定理 4.1（Wiener–Khintchine 公式）"
    设 $\{X(t),t\in\mathbb{R}\}$ 为零均值宽平稳过程，协方差函数 $R$ 满足 $\int_{-\infty}^{\infty}|R(\tau)|\,\mathrm{d}\tau<\infty$。则定义 4.1 中的极限存在，且

    $$S(\omega)=\int_{-\infty}^{\infty}R(\tau)\,\mathrm{e}^{-\mathrm{i}\omega\tau}\,\mathrm{d}\tau,\qquad R(\tau)=\frac{1}{2\pi}\int_{-\infty}^{\infty}S(\omega)\,\mathrm{e}^{\mathrm{i}\omega\tau}\,\mathrm{d}\omega.$$

    特别地，$R(0)=\frac{1}{2\pi}\int_{-\infty}^{\infty}S(\omega)\,\mathrm{d}\omega$ 是平均功率。

??? note "证明"
    **要证**：$S(\omega)=\int_{-\infty}^{\infty}R(\tau)\mathrm{e}^{-\mathrm{i}\omega\tau}\,\mathrm{d}\tau$，并由 Fourier 反演得第二式与平均功率等式。

    **第一步**：因 $\mathbb{E}X(t)=0$，有 $\mathbb{E}X(t)X(s)=R(t-s)$。由 $\mathbb{E}|X(t)X(s)|\le R(0)$，有限区间上可交换期望与积分，故
    $$\frac{1}{2T}\mathbb{E}|F_T(\omega)|^2=\frac{1}{2T}\int_{-T}^{T}\int_{-T}^{T}R(t-s)\,\mathrm{e}^{-\mathrm{i}\omega(t-s)}\,\mathrm{d}t\,\mathrm{d}s.$$

    **第二步**：令 $\tau=t-s$。对固定的 $\tau\in[-2T,2T]$，$s$ 的允许区间长度为 $2T-|\tau|$，于是上式等于
    $$\int_{-2T}^{2T}\left(1-\frac{|\tau|}{2T}\right)R(\tau)\,\mathrm{e}^{-\mathrm{i}\omega\tau}\,\mathrm{d}\tau.$$

    **第三步**：因为 $\int|R|\,\mathrm{d}\tau<\infty$，被积函数被 $|R|$ 控制，且 $\left(1-\frac{|\tau|}{2T}\right)\mathbf{1}_{\{|\tau|\le2T\}}\to1$，由控制收敛定理得 $S(\omega)=\int_{-\infty}^{\infty}R(\tau)\mathrm{e}^{-\mathrm{i}\omega\tau}\,\mathrm{d}\tau$。第二式由 Fourier 反演公式得到，令 $\tau=0$ 即得平均功率等式。$\square$

由此可见，时域上较宽的相关对应频域上较窄的谱。

## 5. 线性滤波与谱分解

!!! abstract "定义 5.1（线性时不变滤波器）"
    设 $\{X(t),t\in\mathbb{R}\}$ 为宽平稳过程，$h:\mathbb{R}\to\mathbb{R}$ 满足 $\int_{-\infty}^{\infty}|h(u)|\,\mathrm{d}u<\infty$。定义

    $$Y(t)=\int_{-\infty}^{\infty}h(u)X(t-u)\,\mathrm{d}u,\qquad H(\omega)=\int_{-\infty}^{\infty}h(u)\,\mathrm{e}^{-\mathrm{i}\omega u}\,\mathrm{d}u.$$

    称 $\{Y(t),t\in\mathbb{R}\}$ 为 $X$ 经过**线性时不变滤波器**（linear time-invariant filter）的输出，$h$ 为冲激响应，$H$ 为传递函数。

由 $\int|h|<\infty$ 与 $\mathbb{E}X^2(t)<\infty$，上述积分在均方意义下绝对可积；$H$ 是 $h$ 的 Fourier 变换。

!!! abstract "定理 5.1（滤波后的协方差函数与功率谱密度）"
    设 $\{X(t),t\in\mathbb{R}\}$ 为零均值宽平稳过程且 $\int|R_X(\tau)|\,\mathrm{d}\tau<\infty$，$h$ 满足 $\int|h(u)|\,\mathrm{d}u<\infty$，$Y$ 与 $H$ 如定义 5.1。则 $\{Y(t)\}$ 为零均值宽平稳过程，且

    $$R_Y(\tau)=\int_{-\infty}^{\infty}\int_{-\infty}^{\infty}h(u)h(v)R_X(\tau+u-v)\,\mathrm{d}u\,\mathrm{d}v,\qquad S_Y(\omega)=|H(\omega)|^2S_X(\omega).$$

??? note "证明"
    **要证**：$Y$ 零均值宽平稳，且 $R_Y(\tau)=\int\int h(u)h(v)R_X(\tau+u-v)\,\mathrm{d}u\,\mathrm{d}v$、$S_Y=|H|^2S_X$。

    **第一步**：由 $\mathbb{E}X(t)=0$ 得 $\mathbb{E}Y(t)=0$；由 $\mathbb{E}X^2(t)=R_X(0)$ 与 Cauchy–Schwarz 不等式，
    $$\mathbb{E}|Y(t)|^2\le\left(\int_{-\infty}^{\infty}|h(u)|\,\mathrm{d}u\right)\int_{-\infty}^{\infty}|h(u)|\,\mathbb{E}X^2(t-u)\,\mathrm{d}u=R_X(0)\left(\int_{-\infty}^{\infty}|h(u)|\,\mathrm{d}u\right)^2<\infty,$$
    故 $Y(t)$ 在均方意义下存在。

    **第二步**：由 $\mathbb{E}|X(t+\tau-u)X(t-v)|\le R_X(0)$ 与 $\int|h|<\infty$，二重积分绝对可积，Fubini 定理给出
    $$R_Y(\tau)=\int\!\!\int h(u)h(v)R_X(\tau-u+v)\,\mathrm{d}u\,\mathrm{d}v=\int\!\!\int h(u)h(v)R_X(\tau+u-v)\,\mathrm{d}u\,\mathrm{d}v,$$
    其中最后一步交换了哑变量 $u,v$。因此 $R_Y$ 只依赖 $\tau$，$Y$ 宽平稳。

    **第三步**：由 $\int|R_X|<\infty$ 与 $\int|h|<\infty$，有 $\int|R_Y(\tau)|\,\mathrm{d}\tau\le(\int|h|)^2\int|R_X|<\infty$。对 $\tau$ 作 Fourier 变换并交换积分次序，得
    $$S_Y(\omega)=S_X(\omega)\int h(u)\mathrm{e}^{\mathrm{i}\omega u}\,\mathrm{d}u\int h(v)\mathrm{e}^{-\mathrm{i}\omega v}\,\mathrm{d}v=|H(\omega)|^2S_X(\omega),$$
    其中使用了 $h$ 实值时的 $H(-\omega)=\overline{H(\omega)}$，故滤波后的功率谱密度只把 $S_X$ 乘以 $|H|^2$。$\square$

可见滤波器对频率 $\omega$ 的功率按增益 $|H(\omega)|^2$ 加权，$H$ 的零点会完全抑制相应频率。

更一般地，宽平稳过程的协方差函数有谱分解

$$R(\tau)=\int_{-\infty}^{\infty}\mathrm{e}^{\mathrm{i}\omega\tau}\,\mathrm{d}F(\omega),$$

其中 $F$ 为单调不减、右连续的有界函数（谱分布函数）；当 $F$ 可微且其导数为 $S$ 时，就回到定理 4.1。这一表示把过程刻画为不同频率随机振动的叠加。

## 例题

!!! example "例 6.1（指数型相关函数的谱与时间平均）"
    设 $\{X(t),t\in\mathbb{R}\}$ 为零均值宽平稳过程，$R(\tau)=\sigma^2\mathrm{e}^{-\alpha|\tau|}$，其中 $\sigma>0$、$\alpha>0$。(i) 求 $S(\omega)$；(ii) 验证定理 4.1 的平均功率等式；(iii) 判断均值遍历性。取 $\sigma=1$、$\alpha=1$ 时给出数值。

??? note "解答"
    (i) 由定理 4.1，
    $$S(\omega)=\sigma^2\int_{-\infty}^{\infty}\mathrm{e}^{-\alpha|\tau|}\mathrm{e}^{-\mathrm{i}\omega\tau}\,\mathrm{d}\tau=\sigma^2\left(\frac{1}{\alpha+\mathrm{i}\omega}+\frac{1}{\alpha-\mathrm{i}\omega}\right)=\frac{2\alpha\sigma^2}{\alpha^2+\omega^2}.$$

    (ii) $R(0)=\sigma^2$，而
    $$\frac{1}{2\pi}\int_{-\infty}^{\infty}\frac{2\alpha\sigma^2}{\alpha^2+\omega^2}\,\mathrm{d}\omega=\frac{\alpha\sigma^2}{\pi}\cdot\frac{\pi}{\alpha}=\sigma^2=R(0),$$
    故平均功率等式成立。

    (iii) $\int_0^\infty|R(\tau)|\,\mathrm{d}\tau=\sigma^2/\alpha<\infty$，故
    $$\left|\frac{1}{T}\int_0^T\left(1-\frac{\tau}{T}\right)R(\tau)\,\mathrm{d}\tau\right|\le\frac{1}{T}\int_0^\infty|R(\tau)|\,\mathrm{d}\tau\to0,$$
    由定理 3.1 知均值有遍历性。取 $\sigma=1$、$\alpha=1$ 时，$R(\tau)=\mathrm{e}^{-|\tau|}$，$S(\omega)=2/(1+\omega^2)$，$R(0)=1$，且 $\int_0^\infty R(\tau)\,\mathrm{d}\tau=1<\infty$，结论不变。$\square$

## 习题

1. 设 $X(t)=A\cos\omega t+B\sin\omega t$，其中 $A,B$ 为零均值、方差均为 $\sigma^2$ 且 $\operatorname{Cov}(A,B)=0$ 的随机变量，$\omega\ne0$。证明 $\{X(t),t\in\mathbb{R}\}$ 宽平稳，写出 $R(\tau)$，并判断均值是否有遍历性。
2. 设 $\{X(t),t\in\mathbb{R}\}$ 为零均值宽平稳过程，$h(u)=\mathbf{1}_{[0,1]}(u)$。求传递函数 $H(\omega)$，并在 $R_X(\tau)=\sigma^2\mathrm{e}^{-\alpha|\tau|}$（$\sigma,\alpha>0$）时写出 $S_Y(\omega)$。

??? note "习题答案"
    **1.** 由 $\mathbb{E}A=\mathbb{E}B=0$ 得 $\mathbb{E}X(t)=0$；由 $\mathbb{E}A^2=\mathbb{E}B^2=\sigma^2$、$\mathbb{E}AB=0$ 得 $R(\tau)=\sigma^2\cos\omega\tau$，只依赖 $\tau$，故宽平稳。又
    $$\frac1T\int_0^T\left(1-\frac{\tau}{T}\right)\cos\omega\tau\,\mathrm{d}\tau=\frac{1-\cos\omega T}{T^2\omega^2}\to0,$$
    由定理 3.1 知均值有遍历性；这里 $R(\tau)$ 不趋于 $0$，但时间平均仍收敛。

    **2.** $H(\omega)=\int_0^1\mathrm{e}^{-\mathrm{i}\omega u}\,\mathrm{d}u=\mathrm{e}^{-\mathrm{i}\omega/2}\frac{2\sin(\omega/2)}{\omega}$（$\omega\ne0$），$H(0)=1$，故 $|H(\omega)|^2=4\sin^2(\omega/2)/\omega^2$（$\omega\ne0$）。于是
    $$S_Y(\omega)=\frac{8\alpha\sigma^2\sin^2(\omega/2)}{\omega^2(\alpha^2+\omega^2)}\quad(\omega\ne0),\qquad S_Y(0)=\frac{2\sigma^2}{\alpha}.$$

## 相关页面

- 先修：[随机过程引论](basics.md)、[Poisson 过程](poisson.md)
- 后续：[Brown 运动](brownian.md)、[鞅过程](martingale.md)
- 对照：[Markov 链](markov-chain.md)
- 应用：[概率分析与随机化算法](../../cs/algo/probabilistic.md)
