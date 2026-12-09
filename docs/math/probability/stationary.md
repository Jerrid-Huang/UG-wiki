# 平稳过程

平稳过程的概率性质在时间平移下不变，因此特别适合描述没有固定起点的物理信号与噪声。本页讨论严平稳与宽平稳、相关函数的性质、遍历性（各态历经定理），以及功率谱密度与线性滤波的频域描述。

!!! tip "前置与后续"
    前置：[随机过程引论](basics.md)的均值、协方差函数与 Gauss 过程；[Poisson 过程](poisson.md)提供了独立增量的直观。后续：[Brown 运动](brownian.md)的增量具有平稳性；[鞅过程](martingale.md)给出另一类时间相依结构。算法中的随机分析见[概率分析与随机化算法](../../algo/probabilistic.md)。

## 1. 严平稳与宽平稳

!!! abstract "定义 1.1（严平稳过程）"
    设 $\{X(t),t\in T\}$ 为随机过程。若对任意 $k$、任意 $t_1<\dots<t_k$ 与任意 $h$（使 $t_i+h\in T$），都有
    
    $$(X(t_1),\dots,X(t_k))\stackrel{d}{=}(X(t_1+h),\dots,X(t_k+h)),$$
    
    则称 $\{X(t)\}$ 为**严平稳过程**（strictly stationary process），简称严平稳。这里 $\stackrel{d}{=}$ 表示同分布。

严平稳要求所有有限维分布在时间平移下不变，条件很强。若二阶矩存在，则严平稳过程的均值函数为常数、协方差函数只依赖于时间差。实际中往往只需前两阶矩的信息，于是引入较弱的定义。

!!! abstract "定义 1.2（宽平稳过程与相关函数）"
    设 $\{X(t),t\in T\}$ 为实值过程，$\mathbb{E}X^2(t)<\infty$。若 $\mathbb{E}X(t)=m$ 为常数，且协方差函数 $\operatorname{Cov}(X(t),X(s))$ 只依赖于 $t-s$，则称 $\{X(t)\}$ 为**宽平稳过程**（wide-sense stationary process），也称二阶矩平稳过程。
    
    此时记 $R(\tau)=\operatorname{Cov}(X(t+\tau),X(t))$，称为**协方差函数**（自相关函数）；标准化得 $\rho(\tau)=R(\tau)/R(0)$，称为**标准自相关函数**。$R(0)=\operatorname{Var}X(t)$ 是过程的方差；当均值为零时，它也就是平均功率。

严平稳与宽平稳互不包含：严平稳过程可能没有二阶矩；宽平稳过程的高阶分布未必平移不变。但只要二阶矩存在，严平稳必宽平稳；对 Gauss 过程，两者等价（因为多元正态分布由均值与协方差完全决定）。

!!! example "例 1.1（随机振幅简谐振动）"
    设 $A,B$ 为零均值、方差 $\sigma^2$ 的不相关随机变量，$\omega\ne0$ 为固定频率，定义 $X(t)=A\cos\omega t+B\sin\omega t$。证明 $\{X(t)\}$ 宽平稳并求 $R(\tau)$。

??? note "解答"
    $\mathbb{E}X(t)=\cos\omega t\,\mathbb{E}A+\sin\omega t\,\mathbb{E}B=0$。又 $\mathbb{E}A^2=\mathbb{E}B^2=\sigma^2$，$\mathbb{E}AB=0$，故
    
    $$R(t+\tau,t)=\sigma^2\cos\omega(t+\tau)\cos\omega t+\sigma^2\sin\omega(t+\tau)\sin\omega t=\sigma^2\cos\omega\tau.$$
    
    它与 $t$ 无关，只依赖 $\tau$，故过程宽平稳。$R(0)=\sigma^2$。$\square$

## 2. 相关函数的性质

!!! abstract "定理 2.1（协方差函数的三条基本性质）"
    设 $\{X(t)\}$ 为宽平稳过程，$R(\tau)$ 为其协方差函数，则
    
    (i) **偶函数**：$R(-\tau)=R(\tau)$，且 $R(0)=\operatorname{Var}X(t)\ge0$；
    
    (ii) **有界性**：$|R(\tau)|\le R(0)$；
    
    (iii) **非负定性**：对任意 $t_1,\dots,t_n$ 与实数 $a_1,\dots,a_n$，有 $\sum_{i,j}a_ia_jR(t_i-t_j)\ge0$。

??? note "证明"
    **要证**：(i) $R(-\tau)=R(\tau)$ 且 $R(0)=\operatorname{Var}X(t)\ge0$；(ii) $|R(\tau)|\le R(0)$；(iii) 对任意 $t_1,\dots,t_n$ 与实数 $a_1,\dots,a_n$ 有 $\sum_{i,j}a_ia_jR(t_i-t_j)\ge0$。
    
    (i) 由协方差的对称性，$R(-\tau)=\operatorname{Cov}(X(t-\tau),X(t))=\operatorname{Cov}(X(t),X(t-\tau))=R(\tau)$。
    
    (ii) 对 $X(t+\tau)-m$ 与 $X(t)-m$ 用 Cauchy–Schwarz 不等式，得 $|R(\tau)|^2\le R(0)R(0)$。
    
    (iii) 考虑随机变量 $\sum_ia_i(X(t_i)-m)$，其方差非负：
    
    $$0\le\operatorname{Var}\Big(\sum_ia_i\big(X(t_i)-m\big)\Big)=\sum_{i,j}a_ia_jR(t_i-t_j).$$
    
    这正是非负定性。$\square$

相关函数在 $\tau=0$ 处的连续性会传播到整个定义域：若 $R$ 在 $0$ 连续，则由 Cauchy–Schwarz 不等式，$|R(\tau+h)-R(\tau)|\le\sqrt{2R(0)\big(R(0)-R(h)\big)}\to0$，故 $R$ 一致连续。这一性质保证了谱密度定义中的 Fourier 变换有意义。

## 3. 遍历性

!!! abstract "定义 3.1（遍历性）"
    设 $\{X(t)\}$ 为宽平稳过程。若时间平均
    
    $$\bar X_T=\frac{1}{2T}\int_{-T}^{T}X(t)\,dt$$
    
    当 $T\to\infty$ 时在均方意义下收敛于常数 $m=\mathbb{E}X(0)$，即 $\mathbb{E}(\bar X_T-m)^2\to0$，则称过程的**均值有遍历性**（ergodic in the mean）。类似地，若
    
    $$\frac{1}{2T}\int_{-T}^{T}(X(t)-m)(X(t+\tau)-m)\,dt\xrightarrow{L^2}R(\tau),$$
    
    则称**协方差函数有遍历性**。两者都有时，称过程有遍历性（各态历经性）。

遍历性的实际意义在于：通常我们只能观测到过程的一条样本轨道，却希望估计均值与相关函数。遍历性保证“时间平均”可以代替“集合平均”，从而用一条足够长的轨道估计总体参数。

!!! abstract "定理 3.1（均值遍历性定理）"
    设 $\{X(t)\}$ 为宽平稳过程，$R(\tau)$ 为其协方差函数。则均值有遍历性的充要条件是
    
    $$\lim_{T\to\infty}\frac1T\int_0^{2T}\Big(1-\frac{\tau}{2T}\Big)R(\tau)\,d\tau=0.$$
    
    对平稳序列 $\{X_n\}$，相应条件为 $\lim_{N\to\infty}\frac1N\sum_{\tau=0}^{N-1}R(\tau)=0$。

??? note "证明"
    **要证**：设 $m=\mathbb{E}X(t)$、$\bar X_T=\frac{1}{2T}\int_{-T}^T X(t)dt$，则 $\mathbb{E}(\bar X_T-m)^2\to0$ 当且仅当 $\lim_{T\to\infty}\frac1T\int_0^{2T}\big(1-\frac{\tau}{2T}\big)R(\tau)d\tau=0$。
    
    记 $\bar X_T=\frac{1}{2T}\int_{-T}^T X(t)dt$。由 $\mathbb{E}X(t)=m$ 得 $\mathbb{E}\bar X_T=m$。计算方差：
    
    $$\operatorname{Var}\bar X_T=\frac{1}{4T^2}\int_{-T}^T\int_{-T}^T R(t-s)\,dt\,ds.$$
    
    令 $\tau=t-s$、$v=t+s$，变换的 Jacobi 行列式为 $1/2$，积分区域化为 $\{|\tau|\le2T,\ |v|\le2T-|\tau|\}$，故
    
    $$\operatorname{Var}\bar X_T=\frac{1}{8T^2}\int_{-2T}^{2T}(2T-|\tau|)R(\tau)\,d\tau=\frac{1}{2T}\int_0^{2T}\Big(1-\frac{\tau}{2T}\Big)R(\tau)\,d\tau.$$
    
    均方收敛 $\mathbb{E}(\bar X_T-m)^2=\operatorname{Var}\bar X_T\to0$ 等价于上式右端趋于 $0$。定理中的条件写成 $1/T$ 或 $1/(2T)$ 只差常数因子，不影响极限是否为零。$\square$

两个常用的充分条件由此立得：若 $\int_0^\infty|R(\tau)|d\tau<\infty$，则均值遍历性成立；对平稳序列，若 $R(\tau)\to0$（$\tau\to\infty$），则由 Stolz 定理得 $\frac1N\sum R(\tau)\to0$，均值遍历性成立。

!!! example "例 3.1（随机相位余弦的遍历性）"
    设 $X(t)=a\cos(\omega t+\Theta)$，$\Theta\sim U(0,2\pi)$，$a\ne0$，$\omega\ne0$。证明 $X$ 宽平稳且均值有遍历性。

??? note "解答"
    由 $\Theta$ 的均匀性，$\mathbb{E}X(t)=0$，且
    
    $$R(\tau)=\mathbb{E}X(t+\tau)X(t)=\frac{a^2}{2}\cos\omega\tau.$$
    
    故宽平稳。计算 $\frac1T\int_0^{2T}(1-\tau/(2T))R(\tau)d\tau$：因子 $\cos\omega\tau$ 的积分有界（$O(1)$），乘以 $1/T$ 后趋于 $0$，由定理 3.1 知均值遍历。$\square$

## 4. 功率谱密度

!!! abstract "定义 4.1（功率谱密度）"
    设 $\{X(t)\}$ 为零均值宽平稳过程，$F_T(\omega)=\int_{-T}^{T}X(t)e^{-\mathrm{i}\omega t}dt$。若极限
    
    $$S(\omega)=\lim_{T\to\infty}\frac{1}{2T}\mathbb{E}|F_T(\omega)|^2$$
    
    存在，则称 $S(\omega)$ 为过程的**功率谱密度**（power spectral density, PSD）。$S(\omega)$ 是实的、非负的偶函数，$S(\omega)\Delta\omega$ 表示频率在 $[\omega,\omega+\Delta\omega]$ 内的成分对平均功率的贡献。
    
    平均功率满足 $R(0)=\frac{1}{2\pi}\int_{-\infty}^{\infty}S(\omega)\,d\omega$。

谱密度把过程分解到不同频率上：低频对应缓慢变化的分量，高频对应快速振荡的分量。白噪声的谱密度为常数，意味着所有频率等权；实际信号的谱密度通常随频率衰减。

!!! abstract "定理 4.1（Wiener–Khintchine 公式）"
    设 $\{X(t)\}$ 为零均值宽平稳过程，且 $\int_{-\infty}^{\infty}|R(\tau)|d\tau<\infty$。则 $R$ 与 $S$ 互为 Fourier 变换：
    
    $$S(\omega)=\int_{-\infty}^{\infty}R(\tau)e^{-\mathrm{i}\omega\tau}d\tau,\qquad R(\tau)=\frac{1}{2\pi}\int_{-\infty}^{\infty}S(\omega)e^{\mathrm{i}\omega\tau}d\omega.$$

??? note "证明"
    **要证**：$S(\omega)=\int_{-\infty}^{\infty}R(\tau)e^{-\mathrm{i}\omega\tau}d\tau$，并由 Fourier 反演公式得 $R(\tau)=\frac{1}{2\pi}\int_{-\infty}^{\infty}S(\omega)e^{\mathrm{i}\omega\tau}d\omega$。
    
    由定义 4.1 中 $S(\omega)=\lim_{T\to\infty}\frac{1}{2T}\mathbb{E}|F_T(\omega)|^2$ 与 $F_T(\omega)$ 的定义，
    
    $$\frac{1}{2T}\mathbb{E}|F_T(\omega)|^2=\frac{1}{2T}\int_{-T}^{T}\int_{-T}^{T}R(t-s)e^{-\mathrm{i}\omega(t-s)}dt\,ds.$$
    
    令 $\tau=t-s$，内层对 $s$ 积分给出因子 $(2T-|\tau|)$，故上式等于
    
    $$\int_{-2T}^{2T}\Big(1-\frac{|\tau|}{2T}\Big)R(\tau)e^{-\mathrm{i}\omega\tau}d\tau.$$
    
    当 $\int|R|<\infty$ 时，由控制收敛定理可令 $T\to\infty$，因子趋于 $1$，得 $S(\omega)=\int R(\tau)e^{-\mathrm{i}\omega\tau}d\tau$。逆变换由 Fourier 反演公式得到。$\square$

!!! example "例 4.1（指数型相关函数的谱）"
    设 $R(\tau)=\sigma^2e^{-\alpha|\tau|}$，$\alpha>0$。求功率谱密度 $S(\omega)$。

??? note "解答"
    由 Wiener–Khintchine 公式，
    
    $$S(\omega)=\sigma^2\int_{-\infty}^{\infty}e^{-\alpha|\tau|}e^{-\mathrm{i}\omega\tau}d\tau=\sigma^2\Big(\frac{1}{\alpha+\mathrm{i}\omega}+\frac{1}{\alpha-\mathrm{i}\omega}\Big)=\frac{2\alpha\sigma^2}{\alpha^2+\omega^2}.$$
    
    这是 Lorentz 型谱：$\alpha$ 越小，相关衰减越慢，谱越集中在低频。$\square$

## 5. 线性滤波与谱分解

设 $\{X(t)\}$ 为宽平稳过程，$h$ 为平方可积的冲激响应。定义

$$Y(t)=\int_{-\infty}^{\infty}h(u)X(t-u)\,du,$$

称 $\{Y(t)\}$ 为 $X$ 经过**线性时不变滤波器**（linear time-invariant filter）的输出。其**传递函数**为 $H(\omega)=\int h(u)e^{-\mathrm{i}\omega u}du$。

!!! abstract "定理 5.1（滤波后的相关函数与谱）"
    设 $X=\{X(t)\}$ 为零均值宽平稳过程，$h$ 为平方可积的冲激响应，$Y(t)=\int_{-\infty}^{\infty}h(u)X(t-u)\,du$ 为对应滤波器的输出，$H(\omega)=\int h(u)e^{-\mathrm{i}\omega u}du$ 为其传递函数。则 $\{Y(t)\}$ 仍宽平稳，且
    
    $$R_Y(\tau)=\int\!\!\int h(u)h(v)R_X(\tau+u-v)\,du\,dv,\qquad S_Y(\omega)=|H(\omega)|^2S_X(\omega).$$

??? note "证明"
    **要证**：$R_Y(\tau)=\int\!\!\int h(u)h(v)R_X(\tau+u-v)\,du\,dv$ 且 $S_Y(\omega)=|H(\omega)|^2S_X(\omega)$，即滤波只把谱密度乘以增益 $|H(\omega)|^2$。
    
    由 $R_Y(\tau)=\mathbb{E}[Y(t+\tau)Y(t)]$ 的定义与 Fubini 定理，
    
    $$R_Y(\tau)=\mathbb{E}\Big[\int h(u)X(t+\tau-u)du\int h(v)X(t-v)dv\Big]=\int\!\!\int h(u)h(v)R_X(\tau+u-v)dudv.$$
    
    对 $\tau$ 作 Fourier 变换，令 $\theta=\tau+u-v$，得
    
    $$S_Y(\omega)=\int h(u)e^{\mathrm{i}\omega u}du\int h(v)e^{-\mathrm{i}\omega v}dv\cdot S_X(\omega)=|H(\omega)|^2S_X(\omega).$$
    
    即滤波只把谱密度乘以增益 $|H(\omega)|^2$，不改变频率成分的相位关系。$\square$

更一般地，宽平稳过程的协方差函数有**谱分解** $R(\tau)=\int_{-\infty}^{\infty}e^{\mathrm{i}\omega\tau}dF(\omega)$，其中 $F$ 为单调不减的谱分布函数；当 $F$ 可微且导数为 $S$ 时即回到 Wiener–Khintchine 公式。这一表示说明任何宽平稳过程都可看作不同频率随机振动的叠加。

## 例题

!!! example "例 6.1（AR(1) 序列的谱密度）"
    设 $X_n=\varphi X_{n-1}+\varepsilon_n$，其中 $|\varphi|<1$，$\{\varepsilon_n\}$ 为零均值、方差 $\sigma^2$ 的白噪声。求 $\{X_n\}$ 的协方差函数与谱密度；取 $\varphi=0.5$、$\sigma^2=1$ 给出数值。

??? note "解答"
    由平稳性 $R(\tau)=\mathbb{E}X_{n+\tau}X_n$，在递推式两边乘以 $X_n$ 取期望，得 Yule–Walker 方程 $R(1)=\varphi R(0)$，且 $R(0)=\varphi R(1)+\sigma^2$，解得 $R(0)=\sigma^2/(1-\varphi^2)$，$R(\tau)=\sigma^2\varphi^{|\tau|}/(1-\varphi^2)$。
    
    代入 Wiener–Khintchine 公式（离散形式）得
    
    $$S(\omega)=\frac{\sigma^2}{1-2\varphi\cos\omega+\varphi^2}.$$
    
    当 $\varphi=0.5$、$\sigma^2=1$ 时 $R(0)=4/3$，$S(\omega)=1/(1.25-\cos\omega)$；$\varphi$ 越接近 $1$，谱在 $\omega=0$ 附近越尖锐。$\square$


谱密度的物理单位是“功率/频率”，其积分给出平均功率，这也是“功率谱”名称的由来。

离散时间平稳序列的谱密度定义为 $S(\omega)=\sum_{\tau\in\mathbb{Z}}R(\tau)e^{-\mathrm{i}\omega\tau}$，$\omega\in[-\pi,\pi]$，Wiener–Khintchine 公式与连续情形完全平行。AR(1) 的谱在 $\varphi>0$ 时于 $\omega=0$ 处取峰值，说明序列以低频成分为主。

## 习题

1. 设 $X_n=\sum_{j=1}^{k}a_j\varepsilon_{n-j}$，其中 $\{\varepsilon_n\}$ 为零均值、方差 $\sigma^2$ 的不相关序列。证明 $\{X_n\}$ 宽平稳并求其相关函数。
2. 设 $R(\tau)=\sigma^2e^{-\alpha|\tau|}$。验证 $R$ 满足非负定性，并求标准自相关函数 $\rho(\tau)$。
3. 证明：若 $\int_{-\infty}^{\infty}|R(\tau)|d\tau<\infty$，则宽平稳过程的均值有遍历性。
4. 设 $Y(t)=X(t)-X(t-1)$（一阶差分滤波器）。求传递函数 $H(\omega)$，并说明它抑制哪些频率。

??? note "习题答案"
    **1.** $\mathbb{E}X_n=0$，$R(\tau)=\sigma^2\sum_{j}a_ja_{j+\tau}$（超出范围取 $0$），只依赖 $\tau$，故宽平稳。
    
    **2.** $\rho(\tau)=e^{-\alpha|\tau|}$。非负定性可由 $R(\tau)$ 是概率密度 $\frac{\alpha}{\pi(\alpha^2+\omega^2)}$ 的特征函数（或由例 4.1 的谱密度非负）得到。
    
    **3.** 由 $\big|\frac1T\int_0^{2T}(1-\tau/(2T))R(\tau)d\tau\big|\le\frac1T\int_0^{\infty}|R(\tau)|d\tau\to0$，再用定理 3.1。
    
    **4.** $H(\omega)=1-e^{-\mathrm{i}\omega}$，其模为 $2|\sin(\omega/2)|$，在 $\omega=0$ 处为零，故抑制直流与低频，是一类高通滤波器。


## 相关页面

- 先修：[随机过程引论](basics.md)、[Poisson 过程](poisson.md)
- 后续：[Brown 运动](brownian.md)、[鞅过程](martingale.md)
- 应用：[概率分析与随机化算法](../../algo/probabilistic.md)

## 教材出处

教材：*随机过程*（第三版），第 4 章“平稳过程”，PDF p.72–119。
