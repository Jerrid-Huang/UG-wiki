# 连续时间傅里叶变换

周期信号的傅里叶级数把频谱限制在等间隔谐波上；让周期 $T\to\infty$，离散谐波求和过渡为连续积分，得到连续时间傅里叶变换（continuous-time Fourier transform，CTFT）。本页给出收敛条件、基本变换对、性质、卷积与相乘、周期信号变换与对偶性，最后讨论频率响应、群时延与滤波；离散时间与采样见相邻页面。

!!! tip "前置与后续"
    前置：[信号与系统基本概念](basic-concepts.md)（能量与冲激）、[LTI 系统与卷积](lti-convolution.md)（卷积）与[周期信号的傅里叶级数](fourier-series.md)（周期极限）。后续：[离散时间傅里叶变换](dtft.md)、[采样与重建](sampling.md)与[拉普拉斯变换](laplace.md)；电路与模拟实现见[动态电路的 s 域分析](../circuits/s-domain.md)与[系统函数与频率响应](../analog/system-functions.md)。

## 1. 从周期信号到非周期信号

**动机.** 周期为 $T$ 的信号只有 $\omega=k\omega_0$ 上的谐波；把 $T$ 拉长，谱线间隔 $\omega_0=2\pi/T$ 变密，而 $T$ 乘系数给出稳定包络，极限得到连续频谱。

!!! abstract "定理 1.1（由周期极限得到傅里叶变换对）"
    设 $x(t)$ 仅在有限区间内非零，以周期 $T$ 延拓为 $\tilde x$，在 $|t|<T/2$ 内 $\tilde x=x$，$\omega_0=2\pi/T$。当 $T\to\infty$ 时，$\tilde x$ 的傅里叶级数过渡为

    $$x(t)=\frac1{2\pi}\int_{-\infty}^{\infty}X(\mathrm{j}\omega)\mathrm{e}^{\mathrm{j}\omega t}\,\mathrm{d}\omega,\qquad X(\mathrm{j}\omega)=\int_{-\infty}^{\infty}x(t)\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t.$$

??? note "推导"
    **要证**：$\tilde x$ 的级数在 $T\to\infty$ 时成为上述积分表示。

    **已知**：$|t|<T/2$ 时 $\tilde x=x$，区间外 $x=0$；$\tilde x$ 的级数系数 $a_k=\frac1T\int_{-T/2}^{T/2}\tilde x(t)\mathrm{e}^{-\mathrm{j}k\omega_0t}\,\mathrm{d}t$。

    **第一步（延拓并配成黎曼和）**：$a_k=\frac1TX(\mathrm{j}k\omega_0)$，代入级数得 $\tilde x(t)=\frac1{2\pi}\sum_kX(\mathrm{j}k\omega_0)\mathrm{e}^{\mathrm{j}k\omega_0t}\omega_0$。

    **第二步（取极限）**：$T\to\infty$ 时 $\omega_0\to0$，右端趋于 $\frac1{2\pi}\int X(\mathrm{j}\omega)\mathrm{e}^{\mathrm{j}\omega t}\,\mathrm{d}\omega$；固定 $t$ 且 $T>2|t|$ 时 $\tilde x(t)=x(t)$。

    **结论**：离散谐波求和过渡为连续积分。$\square$

## 2. 定义、收敛与基本变换对

积分是否存在取决于可积性，反变换又有逐点与能量两种收敛；先写清这些条件，后面的性质定理才有依据。

!!! abstract "定义 2.1（连续时间傅里叶变换对）"
    对信号 $x(t)$，称

    $$X(\mathrm{j}\omega)=\int_{-\infty}^{\infty}x(t)\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t,\qquad x(t)=\frac1{2\pi}\int_{-\infty}^{\infty}X(\mathrm{j}\omega)\mathrm{e}^{\mathrm{j}\omega t}\,\mathrm{d}\omega$$

    为**傅里叶变换对**；$X(\mathrm{j}\omega)$ 称频谱，前式分析、后式综合，记 $x(t)\leftrightarrow X(\mathrm{j}\omega)$。综合式的 $1/(2\pi)$ 来自 $\omega_0=2\pi/T$。

!!! abstract "收敛条件与基本变换对"
    绝对可积 $\int|x(t)|\,\mathrm{d}t<\infty$ 时 $X$ 有界连续；平方可积 $\int|x(t)|^2\,\mathrm{d}t<\infty$ 时逆变换按能量收敛；满足狄利克雷（Dirichlet）条件（绝对可积、每个有限区间内只有有限个极值点与间断点）时，逆变换在连续点等于 $x$、跳变点取左右极限平均。常用变换对（$u(t)$ 为单位阶跃，$\delta(t)$ 为单位冲激）：
    - $\delta(t)\leftrightarrow1$，$1\leftrightarrow2\pi\delta(\omega)$，$u(t)\leftrightarrow\frac1{\mathrm{j}\omega}+\pi\delta(\omega)$；
    - $\mathrm{e}^{-at}u(t)\leftrightarrow\frac1{a+\mathrm{j}\omega}$（$\operatorname{Re}a>0$）；
    - 矩形脉冲（$|t|<T_1$ 为 $1$）$\leftrightarrow\frac{2\sin(\omega T_1)}{\omega}$；
    - $\mathrm{e}^{\mathrm{j}\omega_0t}\leftrightarrow2\pi\delta(\omega-\omega_0)$，$\cos\omega_0t\leftrightarrow\pi[\delta(\omega-\omega_0)+\delta(\omega+\omega_0)]$。
    含 $\delta(\omega)$ 的项来自不绝对可积的直流或周期分量，变换按广义函数理解；平方可积只保证能量收敛。

## 3. 傅里叶变换的性质

把信号拆成移位、伸缩、微分、共轭的组合后，频谱可由已知变换读出；这些规则也保证后面卷积与微分方程结论的合法性。

!!! abstract "基本性质"
    设 $x(t)\leftrightarrow X(\mathrm{j}\omega)$、$y(t)\leftrightarrow Y(\mathrm{j}\omega)$，各变换存在，则
    - 线性：$Ax(t)+By(t)\leftrightarrow AX(\mathrm{j}\omega)+BY(\mathrm{j}\omega)$；
    - 时移：$x(t-t_0)\leftrightarrow\mathrm{e}^{-\mathrm{j}\omega t_0}X(\mathrm{j}\omega)$；
    - 共轭与实信号：$x^*(t)\leftrightarrow X^*(-\mathrm{j}\omega)$，实信号满足 $X(-\mathrm{j}\omega)=X^*(\mathrm{j}\omega)$；
    - 微分：$x'(t)\leftrightarrow\mathrm{j}\omega X(\mathrm{j}\omega)$；
    - 尺度：$x(at)\leftrightarrow\frac1{|a|}X(\mathrm{j}\omega/a)$（$a\ne0$）。
    其中 $A,B,t_0,a$ 为实常数。

!!! abstract "定理 3.1（帕斯瓦尔定理）"
    若 $x$ 平方可积，则

    $$\int_{-\infty}^{\infty}|x(t)|^2\,\mathrm{d}t=\frac1{2\pi}\int_{-\infty}^{\infty}|X(\mathrm{j}\omega)|^2\,\mathrm{d}\omega,$$

    即总能量等于 $|X(\mathrm{j}\omega)|^2$ 对频率的积分除以 $2\pi$；$|X(\mathrm{j}\omega)|^2$ 称**能量谱密度**。

??? note "证明"
    **要证**：$\int|x(t)|^2\,\mathrm{d}t=\frac1{2\pi}\int|X(\mathrm{j}\omega)|^2\,\mathrm{d}\omega$。

    **已知**：$x(t)=\frac1{2\pi}\int X(\mathrm{j}\omega)\mathrm{e}^{\mathrm{j}\omega t}\,\mathrm{d}\omega$ 及其共轭；$x$ 平方可积，积分次序可交换。

    **第一步（用共轭表示并交换次序）**：由 $|x|^2=xx^*$，

    $$\int|x(t)|^2\,\mathrm{d}t=\frac1{2\pi}\int x(t)\Big[\int X^*(\mathrm{j}\omega)\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}\omega\Big]\mathrm{d}t.$$

    **第二步（合并）**：内层对 $t$ 的积分正是 $X(\mathrm{j}\omega)$，故 $\int|x|^2\,\mathrm{d}t=\frac1{2\pi}\int X^*(\mathrm{j}\omega)X(\mathrm{j}\omega)\,\mathrm{d}\omega=\frac1{2\pi}\int|X|^2\,\mathrm{d}\omega$。

    **结论**：时域能量等于频域能量，因子 $1/(2\pi)$ 必须保留。$\square$

## 4. 卷积性质与相乘性质

LTI 系统的输出是输入与冲激响应（impulse response）$h(t)$ 的卷积；频域中卷积化为逐频点乘法，而时域相乘对应频域卷积，这正是调制与频谱搬移的来源。

!!! abstract "定理 4.1（卷积性质）"
    设 $y(t)=(x*h)(t)=\int_{-\infty}^{\infty}x(\tau)h(t-\tau)\,\mathrm{d}\tau$，$x,h$ 的变换存在，则

    $$Y(\mathrm{j}\omega)=X(\mathrm{j}\omega)H(\mathrm{j}\omega),$$

    其中 $H(\mathrm{j}\omega)$ 是 $h$ 的傅里叶变换，称**频率响应**（frequency response）。

??? note "推导"
    **要证**：$y=x*h$ 的傅里叶变换等于 $X(\mathrm{j}\omega)H(\mathrm{j}\omega)$。

    **已知**：$y(t)=\int x(\tau)h(t-\tau)\,\mathrm{d}\tau$；时移性质 $h(t-\tau)\leftrightarrow\mathrm{e}^{-\mathrm{j}\omega\tau}H(\mathrm{j}\omega)$；积分可交换次序。

    **第一步（代入并交换次序）**：$Y(\mathrm{j}\omega)=\int x(\tau)\Big[\int h(t-\tau)\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t\Big]\mathrm{d}\tau$。

    **第二步（用时移并识别）**：内层为 $\mathrm{e}^{-\mathrm{j}\omega\tau}H(\mathrm{j}\omega)$，故 $Y(\mathrm{j}\omega)=H(\mathrm{j}\omega)\int x(\tau)\mathrm{e}^{-\mathrm{j}\omega\tau}\,\mathrm{d}\tau=X(\mathrm{j}\omega)H(\mathrm{j}\omega)$。

    **结论**：卷积化为乘积。$\square$

!!! abstract "定理 4.2（相乘/调制性质）"
    设 $r(t)=s(t)p(t)$，$S,P,R$ 分别为 $s,p,r$ 的变换且绝对可积，则

    $$R(\mathrm{j}\omega)=\frac1{2\pi}\int_{-\infty}^{\infty}S(\mathrm{j}(\omega-\eta))P(\mathrm{j}\eta)\,\mathrm{d}\eta.$$

    特别地，$s(t)\cos\omega_0t\leftrightarrow\frac12[S(\mathrm{j}(\omega-\omega_0))+S(\mathrm{j}(\omega+\omega_0))]$。

??? note "推导"
    **要证**：时域相乘对应频域卷积，且余弦调制使频谱平移。

    **已知**：$S(\mathrm{j}\omega)=\int s(t)\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t$，$P$ 同理，$r=sp$；$S,P$ 绝对可积，积分可交换次序。

    **第一步（代入并交换次序）**：$R(\mathrm{j}\omega)=\frac1{2\pi}\int P(\mathrm{j}\eta)\Big[\int s(t)\mathrm{e}^{-\mathrm{j}(\omega-\eta)t}\,\mathrm{d}t\Big]\mathrm{d}\eta=\frac1{2\pi}\int P(\mathrm{j}\eta)S(\mathrm{j}(\omega-\eta))\,\mathrm{d}\eta$。

    **第二步（取余弦特例）**：$p(t)=\cos\omega_0t$ 时 $P(\mathrm{j}\eta)=\pi[\delta(\eta-\omega_0)+\delta(\eta+\omega_0)]$，代入得 $R(\mathrm{j}\omega)=\frac12[S(\mathrm{j}(\omega-\omega_0))+S(\mathrm{j}(\omega+\omega_0))]$。

    **结论**：时域相乘对应频域卷积，因子 $1/(2\pi)$ 不可漏。$\square$

## 5. 周期信号的变换与对偶性

周期信号不绝对可积，没有通常意义的傅里叶变换；但其傅里叶级数是复指数的线性组合，每个复指数对应频域的一根冲激，因此可在广义函数意义下写出变换。对偶性则把时域与频域的角色互换。

!!! abstract "定理 5.1（周期信号的傅里叶变换）"
    设 $x(t)=\sum_{k=-\infty}^{\infty}a_k\mathrm{e}^{\mathrm{j}k\omega_0t}$ 是周期为 $T$ 的信号，$\omega_0=2\pi/T$，$a_k=\frac1T\int_Tx(t)\mathrm{e}^{-\mathrm{j}k\omega_0t}\,\mathrm{d}t$。则

    $$X(\mathrm{j}\omega)=2\pi\sum_{k=-\infty}^{\infty}a_k\delta(\omega-k\omega_0).$$

    特别地，周期冲激串 $\sum_k\delta(t-kT)$ 的系数都是 $a_k=1/T$，故其变换为 $\omega_0\sum_k\delta(\omega-k\omega_0)$。

??? note "推导"
    **要证**：周期信号的傅里叶变换是位于谐波频率的冲激串，强度为 $2\pi a_k$。

    **已知**：基本变换对 $\mathrm{e}^{\mathrm{j}\omega_0t}\leftrightarrow2\pi\delta(\omega-\omega_0)$ 与线性性。

    **第一步（分解）**：把 $x$ 写成级数 $\sum_ka_k\mathrm{e}^{\mathrm{j}k\omega_0t}$，逐项取变换得 $\mathrm{e}^{\mathrm{j}k\omega_0t}\leftrightarrow2\pi\delta(\omega-k\omega_0)$。

    **第二步（叠加）**：由线性性，$X(\mathrm{j}\omega)=2\pi\sum_ka_k\delta(\omega-k\omega_0)$。

    **结论**：周期信号的频谱是离散冲激串，而非连续谱。$\square$

!!! abstract "对偶性"
    若 $x(t)\leftrightarrow X(\mathrm{j}\omega)$，则

    $$X(\mathrm{j}t)\leftrightarrow2\pi x(-\omega).$$

    即频谱函数作为时域信号时，其变换为原信号反转的 $2\pi$ 倍。

## 6. 微分方程、频率响应、群时延与滤波

把 $x(t)=\mathrm{e}^{\mathrm{j}\omega t}$、$y(t)=H(\mathrm{j}\omega)\mathrm{e}^{\mathrm{j}\omega t}$ 代入常系数线性微分方程，微分方程化为代数方程；再由 $H(\mathrm{j}\omega)$ 的模与相位可读出增益、时延与失真。

!!! abstract "定理 6.1（由微分方程得到频率响应）"
    设稳定 LTI 系统满足 $\sum_{k=0}^{N}\alpha_ky^{(k)}(t)=\sum_{k=0}^{M}\beta_kx^{(k)}(t)$（$\alpha_N\ne0$），则

    $$H(\mathrm{j}\omega)=\frac{Y(\mathrm{j}\omega)}{X(\mathrm{j}\omega)}=\frac{\sum_{k=0}^{M}\beta_k(\mathrm{j}\omega)^k}{\sum_{k=0}^{N}\alpha_k(\mathrm{j}\omega)^k}.$$

    分母的根（极点）全在左半平面时系统稳定，此时 $H(\mathrm{j}\omega)$ 在虚轴上处处有定义。

??? note "推导"
    **要证**：上述有理式是系统的频率响应。

    **已知**：系统稳定，故 $Y(\mathrm{j}\omega)=H(\mathrm{j}\omega)X(\mathrm{j}\omega)$；微分性质 $y^{(k)}(t)\leftrightarrow(\mathrm{j}\omega)^kY(\mathrm{j}\omega)$，$x$ 同理。

    **第一步（取变换）**：对方程两边取傅里叶变换，得 $\sum_k\alpha_k(\mathrm{j}\omega)^kY(\mathrm{j}\omega)=\sum_k\beta_k(\mathrm{j}\omega)^kX(\mathrm{j}\omega)$。

    **第二步（相除并补全）**：在 $X(\mathrm{j}\omega)\ne0$ 处相除得 $H(\mathrm{j}\omega)=Y(\mathrm{j}\omega)/X(\mathrm{j}\omega)$；$X=0$ 的孤立频点由连续延拓补上，稳定保证分母在虚轴上不为零。

    **结论**：微分方程的系数直接给出 $H(\mathrm{j}\omega)$ 的分子与分母。$\square$

!!! abstract "定义 6.1（幅度响应、相位响应与群时延）"
    写 $H(\mathrm{j}\omega)=|H(\mathrm{j}\omega)|\mathrm{e}^{\mathrm{j}\phi(\omega)}$，$|H|$ 为**幅度响应**（magnitude response，即增益），$\phi(\omega)$ 为**相位响应**（phase response）。若 $\phi(\omega)=-\omega t_0$，输出是输入延时 $t_0$ 的副本、无失真；**群时延**（group delay）定义为

    $$\tau_g(\omega)=-\frac{\mathrm{d}\phi(\omega)}{\mathrm{d}\omega},$$

    即窄带信号的公共延时；非线性相位造成波形失真。

!!! abstract "定义 6.2（理想频率选择性滤波器）"
    理想低通滤波器（ideal low-pass filter）是 $H(\mathrm{j}\omega)=1$（$|\omega|\le\omega_c$）、$H(\mathrm{j}\omega)=0$（$|\omega|>\omega_c$），$\omega_c$ 为截止频率；其冲激响应为 $h(t)=\sin(\omega_ct)/(\pi t)$。实际滤波器用通带/阻带波纹与过渡带描述。

!!! abstract "一阶与二阶连续时间系统（要点）"
    一阶系统 $\tau y'(t)+y(t)=x(t)$（$\tau>0$ 为时间常数）有 $H(\mathrm{j}\omega)=1/(1+\mathrm{j}\omega\tau)$、$h(t)=\mathrm{e}^{-t/\tau}u(t)/\tau$，$\omega=1/\tau$ 为折转频率（$-3\,\mathrm{dB}$，分贝按 $20\log_{10}|H|$ 计），高频每十倍频程下降 $20\,\mathrm{dB}$；二阶系统 $y''(t)+2\zeta\omega_ny'(t)+\omega_n^2y(t)=\omega_n^2x(t)$（$\zeta$ 为阻尼比、$\omega_n$ 为自然频率）有

    $$H(\mathrm{j}\omega)=\frac{\omega_n^2}{(\mathrm{j}\omega)^2+2\zeta\omega_n(\mathrm{j}\omega)+\omega_n^2},$$

    $0<\zeta<1$ 欠阻尼（振铃）、$\zeta=1$ 临界阻尼、$\zeta>1$ 过阻尼；高频每十倍频程衰减 $40\,\mathrm{dB}$。

理想低通的 $h(t)$ 非因果，不能实时实现；实际滤波器只能截断或低阶近似，在截止附近产生振铃，波纹、过渡带与延时不能同时压小。虚轴上有极点时 $H(\mathrm{j}\omega)$ 只在广义函数意义下存在。

## 例题

!!! example "例 7.1（双边指数信号的傅里叶变换）"
    求 $x(t)=\mathrm{e}^{-a|t|}$（$a>0$）的傅里叶变换，并用对称性检查结果。

??? note "解答"
    **求解**：按 $t<0$ 与 $t>0$ 分段积分，

    $$X(\mathrm{j}\omega)=\int_{-\infty}^{0}\mathrm{e}^{at}\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t+\int_{0}^{\infty}\mathrm{e}^{-at}\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t=\frac1{a-\mathrm{j}\omega}+\frac1{a+\mathrm{j}\omega}=\frac{2a}{a^2+\omega^2}.$$

    检查：$x$ 实且偶，故 $X$ 实且偶；$X(0)=2/a=\int x(t)\,\mathrm{d}t$，与定义一致。$\square$

!!! example "例 7.2（理想低通滤波器对周期冲激串的频谱裁剪）"
    周期冲激串 $x(t)=\sum_k\delta(t-kT)$ 通过截止频率为 $\omega_c$ 的理想低通滤波器，设 $N\omega_0<\omega_c<(N+1)\omega_0$，$\omega_0=2\pi/T$。求输出并解释有限带宽的效果。

??? note "解答"
    **求解**：由定理 5.1 及 $a_k=1/T$，$X(\mathrm{j}\omega)=\omega_0\sum_k\delta(\omega-k\omega_0)$。理想低通只保留 $|k|\le N$ 的谱线，故 $Y(\mathrm{j}\omega)=\omega_0\sum_{k=-N}^{N}\delta(\omega-k\omega_0)$，反变换得

    $$y(t)=\frac{\omega_0}{2\pi}\sum_{k=-N}^{N}\mathrm{e}^{\mathrm{j}k\omega_0t}=\frac1T\sum_{k=-N}^{N}\mathrm{e}^{\mathrm{j}k\omega_0t}.$$

    结果带限且以 $T$ 为周期；带宽越大越接近冲激串，但截断在冲激附近振荡，只在广义函数意义下收敛。理想低通需无限带宽，实际滤波器会损失细节并振铃。$\square$

## 习题

1. 求 $x(t)=\mathrm{e}^{-2t}u(t)-\mathrm{e}^{-3t}u(t)$ 的傅里叶变换，并写出 $X(0)$。
2. 稳定 LTI 系统满足 $y'(t)+2y(t)=x(t)$。求 $H(\mathrm{j}\omega)$ 与 $h(t)$，指出其 $-3\,\mathrm{dB}$ 折转频率；若 $x(t)=\mathrm{e}^{\mathrm{j}3t}$，求稳态输出。

??? note "习题答案"
    **1.** 由线性性与 $\mathrm{e}^{-at}u(t)\leftrightarrow1/(a+\mathrm{j}\omega)$，

    $$X(\mathrm{j}\omega)=\frac1{2+\mathrm{j}\omega}-\frac1{3+\mathrm{j}\omega}=\frac{1}{(2+\mathrm{j}\omega)(3+\mathrm{j}\omega)},\qquad X(0)=\frac16.$$

    **2.** 对方程取傅里叶变换，$(\mathrm{j}\omega+2)Y=X$，故 $H(\mathrm{j}\omega)=\frac1{2+\mathrm{j}\omega}=\frac{1/2}{1+\mathrm{j}\omega/2}$。由 $\mathrm{e}^{-2t}u(t)\leftrightarrow1/(2+\mathrm{j}\omega)$ 得 $h(t)=\mathrm{e}^{-2t}u(t)$；折转频率为 $\omega=2\,\mathrm{rad/s}$（$-3\,\mathrm{dB}$）。输入 $\mathrm{e}^{\mathrm{j}3t}$ 时稳态输出为 $H(\mathrm{j}3)\mathrm{e}^{\mathrm{j}3t}=\frac{1}{2+\mathrm{j}3}\mathrm{e}^{\mathrm{j}3t}$。

## 相关页面

- [周期信号的傅里叶级数](fourier-series.md)：本页由周期极限导出变换对，收敛条件也沿用该页。
- [拉普拉斯变换](laplace.md)：把 $\mathrm{j}\omega$ 推广到复频率与收敛域，处理不满足绝对可积的信号。
- [积分变换方法](../../math/math-physics/integral-transform.md)：数学侧的同一变换、反演与帕斯瓦尔关系。
