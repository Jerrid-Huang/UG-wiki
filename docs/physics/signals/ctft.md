# 连续时间傅里叶变换

周期信号的频谱是一条条离散的谐波谱线；把周期 $T$ 无限增大，基波频率 $\omega_0\to0$，谱线间距趋于零，求和就变成积分。这一页由这一极限建立连续时间傅里叶变换，给出它的收敛条件、基本性质、卷积与相乘两条核心定理，最后回到微分方程描述的 LTI 系统，说明频率响应、群时延、波特图与理想/实际滤波器。

!!! tip "前置与后续"
    前置：[周期信号的傅里叶级数](fourier-series.md)（级数对与收敛）、[LTI 系统与卷积](lti-convolution.md)、[信号与系统基本概念](basic-concepts.md)；数学工具见[积分变换方法](../../math/math-physics/integral-transform.md)。后续：[离散时间傅里叶变换](dtft.md)、[采样与重建](sampling.md)、[拉普拉斯变换](laplace.md)、[动态电路的 s 域分析](../circuits/s-domain.md) 与 [系统函数与频率响应](../../electronics/analog/system-functions.md)。

## 1. 从周期信号到非周期信号

**动机.** 傅里叶级数把周期信号拆成等间隔的谐波，系数 $a_k$ 乘以周期 $T$ 正好是某个包络在 $\omega=k\omega_0$ 处的样本。固定这一包络而让 $T\to\infty$，采样点越来越密，求和就过渡为对连续频率的积分。

!!! abstract "定理 1.1（由周期极限得到傅里叶变换对）"
    设 $x(t)$ 有有限持续期，以 $T$ 周期延拓为 $\tilde x(t)$，在 $|t|<T/2$ 内 $\tilde x=x$。记 $X(\mathrm{j}\omega)=\int_{-\infty}^{+\infty}x(t)\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t$、$\omega_0=2\pi/T$，则 $T\to\infty$ 时 $\tilde x$ 的级数过渡为

    $$x(t)=\frac1{2\pi}\int_{-\infty}^{+\infty}X(\mathrm{j}\omega)\mathrm{e}^{\mathrm{j}\omega t}\,\mathrm{d}\omega,\qquad X(\mathrm{j}\omega)=\int_{-\infty}^{+\infty}x(t)\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t.$$

??? note "推导"
    **要证**：周期延拓的级数在 $T\to\infty$ 时变成上述积分表示。

    **已知**：(i) 周期信号合成公式 $\tilde x(t)=\sum_ka_k\mathrm{e}^{\mathrm{j}k\omega_0t}$；(ii) $a_k=\frac1T\int_T\tilde x(t)\mathrm{e}^{-\mathrm{j}k\omega_0t}\,\mathrm{d}t$；(iii) $x$ 有限持续期，$T$ 大于持续期时在 $|t|<T/2$ 内 $\tilde x=x$，区间外 $x=0$。

    **第一步**：由 (iii)，$T$ 足够大时把分析公式的积分延拓到全直线：

    $$a_k=\frac1T\int_{-\infty}^{+\infty}x(t)\mathrm{e}^{-\mathrm{j}k\omega_0t}\,\mathrm{d}t=\frac1TX(\mathrm{j}k\omega_0).$$

    **第二步**：代入合成公式并利用 $\omega_0=2\pi/T$，

    $$\tilde x(t)=\frac1{2\pi}\sum_{k=-\infty}^{+\infty}X(\mathrm{j}k\omega_0)\mathrm{e}^{\mathrm{j}k\omega_0t}\omega_0.$$

    令 $T\to\infty$，$\omega_0\to0$、$k\omega_0\to\omega$，右端成为 Riemann 和，极限为 $\frac1{2\pi}\int X(\mathrm{j}\omega)\mathrm{e}^{\mathrm{j}\omega t}\,\mathrm{d}\omega$；对任意有限 $t$，当 $T>2|t|$ 时 $\tilde x(t)=x(t)$。

    **结论**：连续频谱上的积分是离散谐波求和的极限，傅里叶变换把周期与非周期信号纳入同一框架。$\square$

## 2. 连续时间傅里叶变换与收敛

**动机.** 极限给出了一对积分公式，把信号与连续谱一一对应。与级数一样，积分是否存在取决于绝对可积或平方可积，逆变换的收敛也分能量意义与逐点意义。

!!! abstract "定义 2.1（连续时间傅里叶变换对）"
    称

    $$X(\mathrm{j}\omega)=\int_{-\infty}^{+\infty}x(t)\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t,\qquad x(t)=\frac1{2\pi}\int_{-\infty}^{+\infty}X(\mathrm{j}\omega)\mathrm{e}^{\mathrm{j}\omega t}\,\mathrm{d}\omega$$

    为**傅里叶变换对**：$X(\mathrm{j}\omega)$ 称频谱，前式为分析式、后式为综合式；记 $x(t)\leftrightarrow X(\mathrm{j}\omega)$。与级数不同，综合式对连续频率积分，因子 $1/(2\pi)$ 来自 $\omega_0=2\pi/T$。

!!! abstract "定理 2.1（存在性、收敛与基本变换对）"
    若 $x$ 绝对可积，$\int_{-\infty}^{+\infty}|x(t)|\,\mathrm{d}t<\infty$，则 $X$ 有界且连续；若 $x$ 平方可积，则逆变换按能量收敛，误差能量为零。满足 Dirichlet 条件时，逆变换在连续点等于 $x$，在跳变点等于左右极限的平均。基本变换对：
    - $\delta(t)\leftrightarrow1$，$1\leftrightarrow2\pi\delta(\omega)$；
    - $\mathrm{e}^{-at}u(t)\leftrightarrow\dfrac{1}{a+\mathrm{j}\omega}$（$\operatorname{Re}a>0$）；
    - $\mathrm{e}^{-a|t|}\leftrightarrow\dfrac{2a}{a^2+\omega^2}$（$a>0$）；
    - 矩形脉冲（$|t|<T_1$ 时为 $1$）$\leftrightarrow\dfrac{2\sin(\omega T_1)}{\omega}$；
    - $\cos\omega_0t\leftrightarrow\pi[\delta(\omega-\omega_0)+\delta(\omega+\omega_0)]$，$u(t)\leftrightarrow\dfrac1{\mathrm{j}\omega}+\pi\delta(\omega)$。

## 3. 傅里叶变换的性质

**动机.** 积分定义计算慢；把信号拆成已知信号的组合（移位、伸缩、微分、共轭）后，频谱可逐条读出。这些性质也给出时域操作与频域操作的对应，是卷积与调制分析的基础。

!!! abstract "定理 3.1（基本性质）"
    设 $x(t)\leftrightarrow X(\mathrm{j}\omega)$、$y(t)\leftrightarrow Y(\mathrm{j}\omega)$，则
    - 线性：$ax+by\leftrightarrow aX+bY$；
    - 时移：$x(t-t_0)\leftrightarrow\mathrm{e}^{-\mathrm{j}\omega t_0}X(\mathrm{j}\omega)$，只改变相位，模不变；
    - 共轭：$x^*(t)\leftrightarrow X^*(-\mathrm{j}\omega)$；若 $x$ 为实，则 $X(-\mathrm{j}\omega)=X^*(\mathrm{j}\omega)$，即 $|X|$ 偶、$\arg X$ 奇；
    - 微分：$x'(t)\leftrightarrow\mathrm{j}\omega X(\mathrm{j}\omega)$；
    - 积分：$\int_{-\infty}^{t}x(\tau)\,\mathrm{d}\tau\leftrightarrow\dfrac{X(\mathrm{j}\omega)}{\mathrm{j}\omega}+\pi X(0)\delta(\omega)$；
    - 尺度：$x(at)\leftrightarrow\dfrac{1}{|a|}X(\mathrm{j}\omega/a)$，$a\ne0$；特别地 $x(-t)\leftrightarrow X(-\mathrm{j}\omega)$；
    - 对偶：若 $x(t)\leftrightarrow X(\mathrm{j}\omega)$，则 $X(\mathrm{j}t)\leftrightarrow2\pi x(-\omega)$。

!!! abstract "定理 3.2（帕斯瓦尔定理）"

    $$\int_{-\infty}^{+\infty}|x(t)|^2\,\mathrm{d}t=\frac1{2\pi}\int_{-\infty}^{+\infty}|X(\mathrm{j}\omega)|^2\,\mathrm{d}\omega,$$

    即总能量等于 $|X(\mathrm{j}\omega)|^2/(2\pi)$ 对频率的积分，$|X|^2$ 称为**能量谱密度**。

??? note "证明"
    **要证**：总能量可用频谱模平方在频域积分表示。

    **已知**：(i) 反变换 $x(t)=\frac1{2\pi}\int X(\mathrm{j}\omega)\mathrm{e}^{\mathrm{j}\omega t}\,\mathrm{d}\omega$；(ii) $x$ 平方可积，允许交换积分次序。

    **第一步**：写

    $$\int|x(t)|^2\,\mathrm{d}t=\int x(t)\left[\frac1{2\pi}\int X^*(\mathrm{j}\omega)\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}\omega\right]\mathrm{d}t.$$

    **第二步**：交换次序，内层对 $t$ 的积分正是 $X(\mathrm{j}\omega)$，故

    $$\int|x|^2\,\mathrm{d}t=\frac1{2\pi}\int X(\mathrm{j}\omega)X^*(\mathrm{j}\omega)\,\mathrm{d}\omega.$$

    **结论**：能量在时域与频域的计算一致；$|X|^2/(2\pi)$ 表示单位频率的能量，频谱模方因此称为能量谱密度。$\square$

## 4. 卷积性质与滤波

**动机.** LTI 系统把输入变成卷积，频域里却只是相乘；这使求响应从积分变成代数，也让滤波有了“乘一个频率函数”的直观解释。

!!! abstract "定理 4.1（卷积性质）"
    若 $y(t)=(x*h)(t)$，则 $Y(\mathrm{j}\omega)=X(\mathrm{j}\omega)H(\mathrm{j}\omega)$，其中 $H(\mathrm{j}\omega)=\mathcal{F}\{h\}$ 是系统的**频率响应**。级联系统对应 $H=H_1H_2$；理想滤波器则是在频域对 $X$ 截断或加权。

??? note "推导"
    **要证**：时域卷积的傅里叶变换等于两信号傅里叶变换的乘积。

    **已知**：(i) $y(t)=\int x(\tau)h(t-\tau)\,\mathrm{d}\tau$；(ii) 时移性质 $h(t-\tau)\leftrightarrow\mathrm{e}^{-\mathrm{j}\omega\tau}H(\mathrm{j}\omega)$；(iii) 交换积分次序合法。

    **第一步**：对卷积式取变换，

    $$Y(\mathrm{j}\omega)=\int\left[\int x(\tau)h(t-\tau)\,\mathrm{d}\tau\right]\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t.$$

    **第二步**：交换次序并用 (ii)，

    $$Y(\mathrm{j}\omega)=\int x(\tau)\mathrm{e}^{-\mathrm{j}\omega\tau}H(\mathrm{j}\omega)\,\mathrm{d}\tau=X(\mathrm{j}\omega)H(\mathrm{j}\omega).$$

    **结论**：卷积变成乘积，系统的作用就是逐频点乘以频率响应；当 $X\ne0$ 时 $H=Y/X$。$\square$

## 5. 相乘性质与周期信号的傅里叶变换

**动机.** 用实正弦乘一个信号（调制）会把频谱搬到载频附近；周期信号本身是离散的频率分量，其变换是一串冲激。两条性质合起来处理调制、采样与周期信号通过滤波器。

!!! abstract "定理 5.1（相乘/调制性质）"
    若 $r(t)=s(t)p(t)$，则

    $$R(\mathrm{j}\omega)=\frac1{2\pi}\int_{-\infty}^{+\infty}S(\mathrm{j}\eta)P(\mathrm{j}(\omega-\eta))\,\mathrm{d}\eta=\frac1{2\pi}[S(\mathrm{j}\omega)*P(\mathrm{j}\omega)].$$

    特别地，$s(t)\cos\omega_0t\leftrightarrow\frac12[S(\mathrm{j}(\omega-\omega_0))+S(\mathrm{j}(\omega+\omega_0))]$。

??? note "推导"
    **要证**：时域相乘对应频域卷积（差 $1/(2\pi)$ 因子）。

    **已知**：(i) $S(\mathrm{j}\omega)=\int s(t)\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t$，$P$ 同理；(ii) $r(t)=s(t)p(t)$；(iii) 绝对可积保证可交换积分次序。

    **第一步**：把 $p(t)=\frac1{2\pi}\int P(\mathrm{j}\eta)\mathrm{e}^{\mathrm{j}\eta t}\,\mathrm{d}\eta$ 代入

    $$R(\mathrm{j}\omega)=\int s(t)\left[\frac1{2\pi}\int P(\mathrm{j}\eta)\mathrm{e}^{\mathrm{j}\eta t}\,\mathrm{d}\eta\right]\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t.$$

    **第二步**：交换次序，内层 $\int s(t)\mathrm{e}^{-\mathrm{j}(\omega-\eta)t}\,\mathrm{d}t=S(\mathrm{j}(\omega-\eta))$，故

    $$R(\mathrm{j}\omega)=\frac1{2\pi}\int S(\mathrm{j}(\omega-\eta))P(\mathrm{j}\eta)\,\mathrm{d}\eta.$$

    **结论**：调制把频谱作卷积；当 $p=\cos\omega_0t$ 时 $P$ 是两根冲激，结果就是两份平移后的 $S$，各带因子 $\frac12$。$\square$

!!! abstract "定理 5.2（周期信号的傅里叶变换）"
    若周期信号 $x(t)=\sum_{k=-\infty}^{+\infty}a_k\mathrm{e}^{\mathrm{j}k\omega_0t}$，则

    $$X(\mathrm{j}\omega)=2\pi\sum_{k=-\infty}^{+\infty}a_k\delta(\omega-k\omega_0).$$

    特别地，周期冲激串 $\sum_k\delta(t-kT)\leftrightarrow\omega_0\sum_k\delta(\omega-k\omega_0)$（$\omega_0=2\pi/T$）；$\cos\omega_0t\leftrightarrow\pi[\delta(\omega-\omega_0)+\delta(\omega+\omega_0)]$。这由 $\mathrm{e}^{\mathrm{j}\omega_0t}\leftrightarrow2\pi\delta(\omega-\omega_0)$ 与线性性直接得到。

## 6. 微分方程、频率响应与滤波

**动机.** 物理系统常由线性常系数微分方程给出；把 $x=\mathrm{e}^{\mathrm{j}\omega t}$、$y=H\mathrm{e}^{\mathrm{j}\omega t}$ 代入，微分方程立刻变成代数方程。由 $H(\mathrm{j}\omega)$ 的模与相位可读出增益、时延与失真，并用波特图的渐近线快速估算。

!!! abstract "定理 6.1（由微分方程得到频率响应）"
    设稳定 LTI 系统满足 $\sum_{k=0}^{N}a_ky^{(k)}=\sum_{k=0}^{M}b_kx^{(k)}$，则

    $$H(\mathrm{j}\omega)=\frac{\sum_{k=0}^{M}b_k(\mathrm{j}\omega)^k}{\sum_{k=0}^{N}a_k(\mathrm{j}\omega)^k}=\frac{Y(\mathrm{j}\omega)}{X(\mathrm{j}\omega)}.$$

    分母是特征多项式在 $s=\mathrm{j}\omega$ 处的值；稳定的条件是分母的根全在左半平面且最高阶系数非零。

??? note "推导"
    **要证**：频率响应是两个 $(\mathrm{j}\omega)$ 多项式之比，系数直接取自微分方程。

    **已知**：(i) 系统稳定，$H$ 存在；(ii) $Y=HX$；(iii) 微分性质 $y^{(k)}\leftrightarrow(\mathrm{j}\omega)^kY(\mathrm{j}\omega)$，$x$ 同理；(iv) 系统满足上述方程。

    **第一步**：对方程两边取傅里叶变换，由 (iii) 与线性性，

    $$\sum_{k=0}^{N}a_k(\mathrm{j}\omega)^kY(\mathrm{j}\omega)=\sum_{k=0}^{M}b_k(\mathrm{j}\omega)^kX(\mathrm{j}\omega).$$

    **第二步**：代入 $Y=HX$，在 $X\ne0$ 的频点消去 $X$ 得比值式；个别 $X=0$ 的点由连续延拓补上。

    **结论**：系数就是频率响应分子、分母多项式的系数；$H(\mathrm{j}\omega)$ 是系统函数在虚轴上的取值。$\square$

!!! abstract "定义 6.1（幅度响应、相位响应与群时延）"
    写 $H(\mathrm{j}\omega)=|H(\mathrm{j}\omega)|\mathrm{e}^{\mathrm{j}\phi(\omega)}$，称 $|H|$ 为**幅度响应**（增益）、$\phi$ 为**相位响应**。若 $\phi(\omega)=-\omega t_0$，输出是输入延时 $t_0$ 的副本，无失真；定义**群时延**

    $$\tau(\omega)=-\frac{\mathrm{d}\phi(\omega)}{\mathrm{d}\omega},$$

    它是以 $\omega$ 为中心的窄带信号所受的公共延时。$|H|=1$ 的系统称全通系统，只改变相位；非线性相位会让不同频率延时不同，造成波形失真。

!!! abstract "定义 6.2（理想频率选择性滤波器）"
    连续时间理想低通滤波器是 $H(\mathrm{j}\omega)=1$（$|\omega|\le\omega_c$）、$0$（$|\omega|>\omega_c$）；通带宽度正比于 $\omega_c$，冲激响应 $h(t)=\sin(\omega_ct)/(\pi t)$ 非因果，不能实时实现。高通、带通由平移与互补得到，模关于 $\omega=0$ 对称。实际滤波器用通带波纹 $\delta_1$、阻带波纹 $\delta_2$、通带/阻带边缘 $\omega_p,\omega_s$ 与过渡带宽度描述；时域用上升时间、超量、振铃与建立时间描述。

!!! abstract "定义 6.3（分贝与波特图）"
    定义幅度增益的分贝值 $20\log_{10}|H(\mathrm{j}\omega)|$：$0\,\mathrm{dB}$ 对应增益 $1$，$20\,\mathrm{dB}$ 对应 $10$ 倍，$-20\,\mathrm{dB}$ 对应 $0.1$，$6\,\mathrm{dB}$ 约对应 $2$ 倍。把 $20\log_{10}|H(\mathrm{j}\omega)|$ 与相位 $\phi(\omega)$ 对 $\log_{10}\omega$ 作图，称为**波特图**；对数使级联系统的增益变为相加。

!!! abstract "定理 6.2（一阶与二阶连续时间系统）"
    一阶系统 $\tau y'+y=x$ 的 $H(\mathrm{j}\omega)=1/(1+\mathrm{j}\omega\tau)$、$h(t)=\frac1\tau\mathrm{e}^{-t/\tau}u(t)$、阶跃响应 $[1-\mathrm{e}^{-t/\tau}]u(t)$；$\omega=1/\tau$ 是折转频率（$-3\,\mathrm{dB}$ 点），波特图低频渐近 $0\,\mathrm{dB}$、高频每十倍频程下降 $20\,\mathrm{dB}$，相位从 $0$ 到 $-\pi/2$。
    二阶系统 $y''+2\zeta\omega_ny'+\omega_n^2y=\omega_n^2x$ 有

    $$H(\mathrm{j}\omega)=\frac{\omega_n^2}{(\mathrm{j}\omega)^2+2\zeta\omega_n(\mathrm{j}\omega)+\omega_n^2};$$

    $0<\zeta<1$ 为欠阻尼（冲激响应衰减振荡、阶跃有超量与振铃），$\zeta=1$ 临界阻尼（无超量下最快），$\zeta>1$ 过阻尼；高频按每十倍频程 $40\,\mathrm{dB}$ 衰减。$\zeta<\sqrt2/2$ 时 $|H|$ 在 $\omega_{\max}=\omega_n\sqrt{1-2\zeta^2}$ 处有峰值 $1/(2\zeta\sqrt{1-\zeta^2})$。

## 例题

!!! example "例 7.1（双边指数信号的傅里叶变换）"
    求 $x(t)=\mathrm{e}^{-a|t|}$（$a>0$）的傅里叶变换，并用对称性检查结果。

    ??? note "解答"
        按定义分两段积分：

        $$X(\mathrm{j}\omega)=\int_{-\infty}^{0}\mathrm{e}^{at}\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t+\int_{0}^{+\infty}\mathrm{e}^{-at}\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t=\frac1{a-\mathrm{j}\omega}+\frac1{a+\mathrm{j}\omega}=\frac{2a}{a^2+\omega^2}.$$

        $x$ 为实且偶，故 $X$ 应为实且偶；结果只含 $\omega^2$，符合。$\omega=0$ 时 $X(0)=\int x\,\mathrm{d}t=2/a$，也与积分面积一致。

!!! example "例 7.2（由微分方程求频率响应与冲激响应）"
    稳定 LTI 系统满足 $y''+4y'+3y=x'+2x$。求 $H(\mathrm{j}\omega)$ 与 $h(t)$。

    ??? note "解答"
        对两边取傅里叶变换，

        $$[(\mathrm{j}\omega)^2+4\mathrm{j}\omega+3]Y(\mathrm{j}\omega)=(\mathrm{j}\omega+2)X(\mathrm{j}\omega),$$

        故

        $$H(\mathrm{j}\omega)=\frac{\mathrm{j}\omega+2}{(\mathrm{j}\omega)^2+4\mathrm{j}\omega+3}=\frac{\mathrm{j}\omega+2}{(\mathrm{j}\omega+1)(\mathrm{j}\omega+3)}=\frac{1/2}{\mathrm{j}\omega+1}+\frac{1/2}{\mathrm{j}\omega+3}.$$

        由 $\mathrm{e}^{-at}u(t)\leftrightarrow1/(a+\mathrm{j}\omega)$ 逐项反变换，

        $$h(t)=\frac12(\mathrm{e}^{-t}+\mathrm{e}^{-3t})u(t).$$

!!! example "例 7.3（理想低通滤波器对周期冲激串的频谱裁剪）"
    周期冲激串 $x(t)=\sum_k\delta(t-kT)$ 通过截止频率为 $\omega_c$ 的理想低通滤波器，设 $N\omega_0<\omega_c<(N+1)\omega_0$，$\omega_0=2\pi/T$。求输出。

    ??? note "解答"
        由定理 5.2，$X(\mathrm{j}\omega)=\omega_0\sum_k\delta(\omega-k\omega_0)$。理想低通只保留 $|k\omega_0|<\omega_c$ 的谱线，故

        $$Y(\mathrm{j}\omega)=\omega_0\sum_{k=-N}^{N}\delta(\omega-k\omega_0).$$

        反变换得 $y(t)=\frac{\omega_0}{2\pi}\sum_{k=-N}^{N}\mathrm{e}^{\mathrm{j}k\omega_0t}=\frac1T\sum_{k=-N}^{N}\mathrm{e}^{\mathrm{j}k\omega_0t}$，即有限项指数和，是一条带限周期信号。$N\to\infty$ 时带宽趋于无穷，这些有限和重新逼近冲激串；有限带宽下的部分和正是截断的傅里叶级数，跳变附近出现超冲与振铃。

## 习题

1. 求 $x(t)=\mathrm{e}^{-2t}u(t)-\mathrm{e}^{-3t}u(t)$ 的傅里叶变换，并写出 $X(0)$。
2. 求 $X(\mathrm{j}\omega)=\dfrac{1}{(1+\mathrm{j}\omega)(2+\mathrm{j}\omega)}$ 的反变换。
3. 设 $x(t)$ 带限于 $|\omega|<\omega_m$，令 $r(t)=x(t)\cos\omega_0t$。写出 $R(\mathrm{j}\omega)$，说明如何用理想低通从 $r(t)$ 恢复 $x(t)$。

??? note "习题答案"
    1. 由线性性

        $$X(\mathrm{j}\omega)=\frac1{2+\mathrm{j}\omega}-\frac1{3+\mathrm{j}\omega}=\frac{1}{(2+\mathrm{j}\omega)(3+\mathrm{j}\omega)},\qquad X(0)=\frac16.$$
    2. 部分分式 $\dfrac1{(1+\mathrm{j}\omega)(2+\mathrm{j}\omega)}=\dfrac1{1+\mathrm{j}\omega}-\dfrac1{2+\mathrm{j}\omega}$，故 $x(t)=(\mathrm{e}^{-t}-\mathrm{e}^{-2t})u(t)$。
    3. 由相乘性质（取 $p=\cos\omega_0t$）

        $$R(\mathrm{j}\omega)=\frac12\big[S(\mathrm{j}(\omega-\omega_0))+S(\mathrm{j}(\omega+\omega_0))\big],$$

        它是中心在 $\pm\omega_0$、宽度 $2\omega_m$ 的两份 $S$ 的平移；若 $\omega_0>\omega_m$，两份不重叠。把 $r$ 再乘 $2\cos\omega_0t$ 得 $x(t)+x(t)\cos2\omega_0t$，其频谱在 $\pm2\omega_0$ 处多出两份；用截止频率 $\omega_m$ 的理想低通保留零频附近那一份，即恢复 $x(t)$（通带增益取 $1$）。

## 相关页面

- [周期信号的傅里叶级数](fourier-series.md)
- [离散时间傅里叶变换](dtft.md)
- [采样与重建](sampling.md)
- [拉普拉斯变换](laplace.md)
- [LTI 系统与卷积](lti-convolution.md)
- [积分变换方法](../../math/math-physics/integral-transform.md)
- [系统函数与频率响应](../../electronics/analog/system-functions.md)
- [动态电路的 s 域分析](../circuits/s-domain.md)
