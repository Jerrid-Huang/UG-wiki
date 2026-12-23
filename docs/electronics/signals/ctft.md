# 连续时间傅里叶变换

非周期信号无法用离散谐波表示，但把周期信号的周期 $T$ 拉长，谱线间隔 $\omega_0=2\pi/T$ 趋于零，级数求和过渡为连续积分，便得到连续时间傅里叶变换（continuous-time Fourier transform，CTFT）。本页从周期极限出发，给出变换对、收敛条件与基本变换对，然后依次讨论性质、卷积与相乘、周期信号与对偶性，最后由微分方程读出频率响应、群时延与滤波。离散时间情形、采样与重建以及复频率推广在相邻页面处理，本页不涉及量化与电路实现。

!!! tip "前置与后续"
    前置：[LTI 系统与卷积](lti-convolution.md)（卷积）与[周期信号的傅里叶级数](fourier-series.md)（周期极限）。后续：[离散时间傅里叶变换](dtft.md) 与[采样与重建](sampling.md)。

## 1. 从周期信号到非周期信号

**动机.** 周期为 $T$ 的信号，其傅里叶级数只含 $\omega=k\omega_0$ 的谐波。周期增大时谱线间距 $\omega_0$ 变密，系数乘以 $T$ 后趋于稳定包络；取极限，离散谐波求和变成连续频率的积分。

!!! abstract "定理 1.1（由周期延拓导出傅里叶变换对）"
    设 $T_0>0$，$x(t)$ 在 $|t|>T_0$ 时为零；取 $T>2T_0$，以 $T$ 为周期延拓为 $\tilde x(t)$，$\omega_0=2\pi/T$，$\tilde x$ 的傅里叶级数系数为
    
    $$a_k=\frac{1}{T}\int_{-T/2}^{T/2}x(t)\mathrm{e}^{-\mathrm{j}k\omega_0t}\,\mathrm{d}t.$$
    
    若 $x$ 绝对可积且分段光滑，则对每个固定 $\omega$，取整数 $k$ 使 $k\omega_0\to\omega$，有
    
    $$T a_k\to X(\mathrm{j}\omega)=\int_{-\infty}^{\infty}x(t)\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t,$$
    
    且 $\tilde x$ 的综合式在 $x$ 的连续点趋于 $x(t)=\frac{1}{2\pi}\int_{-\infty}^{\infty}X(\mathrm{j}\omega)\mathrm{e}^{\mathrm{j}\omega t}\,\mathrm{d}\omega$。

??? note "推导"
    **要证**：$\tilde x$ 的级数在 $T\to\infty$ 时给出上述分析与综合两式（综合式在 $x$ 的连续点）。
    
    **已知**：$|t|<T/2$ 时 $\tilde x(t)=x(t)$，区间外为零；$\tilde x(t)=\sum_k a_k\mathrm{e}^{\mathrm{j}k\omega_0t}$。
    
    **第一步（把系数配成变换值）**：$T a_k=\int_{-T/2}^{T/2}x(t)\mathrm{e}^{-\mathrm{j}k\omega_0t}\,\mathrm{d}t$，绝对可积与控制收敛使该积分趋于 $X(\mathrm{j}\omega)$。
    
    **第二步（把综合式写成黎曼和）**：$\tilde x(t)=\frac{1}{2\pi}\sum_k(T a_k)\mathrm{e}^{\mathrm{j}k\omega_0t}\omega_0$，右端是 $\frac{1}{2\pi}\int X(\mathrm{j}\omega)\mathrm{e}^{\mathrm{j}\omega t}\,\mathrm{d}\omega$ 的黎曼和；固定连续点 $t$ 并令 $T>2|t|$ 时，$\tilde x$ 的级数收敛于 $x(t)$。
    
    **结论**：离散谐波求和过渡为连续积分。$\square$

## 2. 定义、收敛与基本变换对

第 1 节的极限给出分析式与综合式。积分是否存在、反变换在何种意义下收敛，决定后面的性质与卷积定理能否直接使用，因此先固定定义和条件。

!!! abstract "定义 2.1（连续时间傅里叶变换对）"
    对信号 $x(t)$，若下面积分收敛，称
    
    $$X(\mathrm{j}\omega)=\int_{-\infty}^{\infty}x(t)\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t,\qquad x(t)=\frac{1}{2\pi}\int_{-\infty}^{\infty}X(\mathrm{j}\omega)\mathrm{e}^{\mathrm{j}\omega t}\,\mathrm{d}\omega$$
    
    为**连续时间傅里叶变换**（CTFT）对；$X(\mathrm{j}\omega)$ 称**频谱**，左式是分析式，右式是综合式，记 $x(t)\leftrightarrow X(\mathrm{j}\omega)$。综合式的 $1/(2\pi)$ 来自 $\omega_0=2\pi/T$；不满足绝对可积时，含 $\delta(\omega)$ 的式子按广义函数理解。

!!! abstract "收敛条件与狄利克雷条件"
    - 绝对可积：$\int_{-\infty}^{\infty}|x(t)|\,\mathrm{d}t<\infty$ 时，$X(\mathrm{j}\omega)$ 有界连续。
    - 平方可积：$\int_{-\infty}^{\infty}|x(t)|^2\,\mathrm{d}t<\infty$ 时，综合式按均方意义收敛，个别点上的改变不影响频谱。
    - 狄利克雷（Dirichlet）条件：绝对可积，且每个有限区间内只有有限个极值点和间断点时，综合式在连续点等于 $x(t)$，在跳变点等于左右极限的平均。

!!! abstract "基本变换对"
    记 $\delta(t)$ 为单位冲激、$u(t)$ 为单位阶跃（定义见[信号与系统基本概念](basic-concepts.md)）；常用变换对（$\omega_0$ 为实常数，$a$ 为复数且 $\operatorname{Re}a>0$，$T_1>0$）为：
    - $\delta(t)\leftrightarrow1$，$1\leftrightarrow2\pi\delta(\omega)$，$u(t)\leftrightarrow\frac{1}{\mathrm{j}\omega}+\pi\delta(\omega)$；
    - $\mathrm{e}^{-at}u(t)\leftrightarrow\frac{1}{a+\mathrm{j}\omega}$；
    - $\mathrm{e}^{\mathrm{j}\omega_0t}\leftrightarrow2\pi\delta(\omega-\omega_0)$，$\cos\omega_0t\leftrightarrow\pi[\delta(\omega-\omega_0)+\delta(\omega+\omega_0)]$；
    - 矩形脉冲 $p_{T_1}(t)=1$（$|t|<T_1$）、$0$（$|t|>T_1$）满足 $p_{T_1}(t)\leftrightarrow\frac{2\sin(\omega T_1)}{\omega}$。
    
    含 $\delta(\omega)$ 的项来自不绝对可积的直流或周期分量。

## 3. 傅里叶变换的性质

性质把时移、缩放、微分等时域操作改写为频谱上的乘法与缩放，使复杂信号可由基本变换对拼出；这些规则同时支撑卷积定理与微分方程的分析。

!!! abstract "基本性质"
    设 $x(t)\leftrightarrow X(\mathrm{j}\omega)$、$y(t)\leftrightarrow Y(\mathrm{j}\omega)$ 且各变换存在，$A,B,t_0,a$ 为实常数，$a\ne0$。则
    - 线性：$Ax(t)+By(t)\leftrightarrow AX(\mathrm{j}\omega)+BY(\mathrm{j}\omega)$；
    - 时移：$x(t-t_0)\leftrightarrow\mathrm{e}^{-\mathrm{j}\omega t_0}X(\mathrm{j}\omega)$；
    - 尺度：$x(at)\leftrightarrow\frac{1}{|a|}X(\mathrm{j}\omega/a)$；
    - 共轭：$x^*(t)\leftrightarrow X^*(-\mathrm{j}\omega)$；若 $x$ 为实信号，则 $X(-\mathrm{j}\omega)=X^*(\mathrm{j}\omega)$；
    - 微分：$x'(t)\leftrightarrow\mathrm{j}\omega X(\mathrm{j}\omega)$（要求 $x$ 可微且导数的变换存在）。

!!! abstract "定理 3.1（帕斯瓦尔定理）"
    若 $x(t)$ 平方可积，则下式成立；先在 $x$ 与 $X$ 都绝对可积时证明，再对一般平方可积情形取均方极限：
    
    $$\int_{-\infty}^{\infty}|x(t)|^2\,\mathrm{d}t=\frac{1}{2\pi}\int_{-\infty}^{\infty}|X(\mathrm{j}\omega)|^2\,\mathrm{d}\omega,$$
    
    即信号能量等于 $|X(\mathrm{j}\omega)|^2$ 对频率积分再除以 $2\pi$；$|X(\mathrm{j}\omega)|^2$ 称**能量谱密度**。

??? note "证明"
    **要证**：$\int|x(t)|^2\,\mathrm{d}t=\frac{1}{2\pi}\int|X(\mathrm{j}\omega)|^2\,\mathrm{d}\omega$。
    
    **已知**：$x$ 与 $X$ 都绝对可积，故综合式与共轭综合式绝对收敛，积分次序可交换。
    
    **第一步（用共轭综合式）**：由 $|x|^2=xx^*$，
    
    $$\int|x(t)|^2\,\mathrm{d}t=\frac{1}{2\pi}\int x(t)\Big[\int X^*(\mathrm{j}\omega)\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}\omega\Big]\mathrm{d}t.$$
    
    **第二步（交换次序并识别）**：交换积分次序，内层为 $X(\mathrm{j}\omega)$，得 $\int|x|^2\,\mathrm{d}t=\frac{1}{2\pi}\int X^*(\mathrm{j}\omega)X(\mathrm{j}\omega)\,\mathrm{d}\omega$。
    
    **结论**：时域能量等于频域能量，因子 $1/(2\pi)$ 不可漏。$\square$

## 4. 卷积性质与相乘性质

线性时不变（LTI）系统的输出是输入 $x$ 与冲激响应（impulse response）$h$ 的卷积；卷积定理把求卷积化为频域乘法，相乘定理则解释调制为何产生频谱搬移。

!!! abstract "定理 4.1（卷积性质）"
    设 $y(t)=(x*h)(t)=\int_{-\infty}^{\infty}x(\tau)h(t-\tau)\,\mathrm{d}\tau$，且 $x,h$ 绝对可积。则 $y$ 绝对可积，且
    
    $$Y(\mathrm{j}\omega)=X(\mathrm{j}\omega)H(\mathrm{j}\omega),$$
    
    其中 $H(\mathrm{j}\omega)$ 是 $h$ 的傅里叶变换，称**频率响应**（frequency response）。

??? note "推导"
    **要证**：$Y(\mathrm{j}\omega)=X(\mathrm{j}\omega)H(\mathrm{j}\omega)$。
    
    **已知**：$y=x*h$，$x,h$ 绝对可积，故积分可交换；时移性质 $h(t-\tau)\leftrightarrow\mathrm{e}^{-\mathrm{j}\omega\tau}H(\mathrm{j}\omega)$。
    
    **第一步（代入并交换次序）**：$Y(\mathrm{j}\omega)=\int x(\tau)\Big[\int h(t-\tau)\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t\Big]\mathrm{d}\tau$。
    
    **第二步（用时移并识别）**：内层为 $\mathrm{e}^{-\mathrm{j}\omega\tau}H(\mathrm{j}\omega)$，故 $Y(\mathrm{j}\omega)=H(\mathrm{j}\omega)\int x(\tau)\mathrm{e}^{-\mathrm{j}\omega\tau}\,\mathrm{d}\tau=X(\mathrm{j}\omega)H(\mathrm{j}\omega)$。
    
    **结论**：时域卷积化为频域乘积。$\square$

!!! abstract "定理 4.2（相乘性质）"
    设 $s,p$ 的变换分别为 $S,P$，$s$ 与 $P$ 绝对可积，$r(t)=s(t)p(t)$。则 $r$ 绝对可积，且
    
    $$R(\mathrm{j}\omega)=\frac{1}{2\pi}\int_{-\infty}^{\infty}S(\mathrm{j}(\omega-\eta))P(\mathrm{j}\eta)\,\mathrm{d}\eta.$$
    
    当 $p(t)=\cos\omega_0t$ 时，在广义函数意义下 $P(\mathrm{j}\eta)=\pi[\delta(\eta-\omega_0)+\delta(\eta+\omega_0)]$，代入得
    
    $$s(t)\cos\omega_0t\leftrightarrow\frac{1}{2}[S(\mathrm{j}(\omega-\omega_0))+S(\mathrm{j}(\omega+\omega_0))].$$

??? note "推导"
    **要证**：时域相乘对应频域卷积，且余弦调制使频谱平移。
    
    **已知**：$s,P$ 绝对可积，故 $p(t)=\frac{1}{2\pi}\int P(\mathrm{j}\eta)\mathrm{e}^{\mathrm{j}\eta t}\,\mathrm{d}\eta$ 与 $S(\mathrm{j}\nu)=\int s(t)\mathrm{e}^{-\mathrm{j}\nu t}\,\mathrm{d}t$ 都绝对收敛，积分可交换。
    
    **第一步（把 $p$ 的综合式代入分析式）**：$R(\mathrm{j}\omega)=\int s(t)\Big[\frac{1}{2\pi}\int P(\mathrm{j}\eta)\mathrm{e}^{\mathrm{j}\eta t}\,\mathrm{d}\eta\Big]\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t=\frac{1}{2\pi}\int P(\mathrm{j}\eta)S(\mathrm{j}(\omega-\eta))\,\mathrm{d}\eta$。
    
    **第二步（取余弦特例）**：$p(t)=\cos\omega_0t$ 时 $P(\mathrm{j}\eta)=\pi[\delta(\eta-\omega_0)+\delta(\eta+\omega_0)]$，代入上式得 $R(\mathrm{j}\omega)=\frac{1}{2}[S(\mathrm{j}(\omega-\omega_0))+S(\mathrm{j}(\omega+\omega_0))]$。
    
    **结论**：时域相乘对应频域卷积，因子 $1/(2\pi)$ 不可漏。$\square$

## 5. 周期信号的变换与对偶性

周期信号不绝对可积，没有通常意义的傅里叶变换；但它的傅里叶级数是复指数之和，每个复指数在频域对应一根冲激，因此可在广义函数意义下写出变换。对偶性则交换时域与频域的角色。下文 $\int_T$ 表示任意一个周期上的积分。

!!! abstract "定理 5.1（周期信号的傅里叶变换）"
    设 $x(t)$ 以 $T$ 为周期且满足狄利克雷条件，$\omega_0=2\pi/T$，其傅里叶级数为
    
    $$x(t)=\sum_{k=-\infty}^{\infty}a_k\mathrm{e}^{\mathrm{j}k\omega_0t},\qquad a_k=\frac{1}{T}\int_T x(t)\mathrm{e}^{-\mathrm{j}k\omega_0t}\,\mathrm{d}t.$$
    
    则 $X(\mathrm{j}\omega)=2\pi\sum_{k=-\infty}^{\infty}a_k\delta(\omega-k\omega_0)$。特别地，周期冲激串 $\sum_k\delta(t-kT)$ 的系数 $a_k=1/T$，其变换为 $\omega_0\sum_k\delta(\omega-k\omega_0)$。

??? note "推导"
    **要证**：周期信号的变换是位于谐波频率的冲激串，强度为 $2\pi a_k$。
    
    **已知**：基本变换对 $\mathrm{e}^{\mathrm{j}\omega_0t}\leftrightarrow2\pi\delta(\omega-\omega_0)$ 与线性性。
    
    **第一步（逐项变换）**：把 $x$ 写成级数，由 $\mathrm{e}^{\mathrm{j}k\omega_0t}\leftrightarrow2\pi\delta(\omega-k\omega_0)$ 逐项取变换。
    
    **第二步（叠加并取冲激串）**：由线性性得 $X(\mathrm{j}\omega)=2\pi\sum_k a_k\delta(\omega-k\omega_0)$；对周期冲激串，一个周期内只有一个 $\delta(t)$，故 $a_k=\frac{1}{T}\int_{-T/2}^{T/2}\delta(t)\,\mathrm{d}t=\frac{1}{T}$，代入得 $\omega_0\sum_k\delta(\omega-k\omega_0)$。
    
    **结论**：周期信号的频谱是离散冲激串。$\square$

!!! abstract "对偶性"
    若 $x(t)\leftrightarrow X(\mathrm{j}\omega)$，则
    
    $$X(\mathrm{j}t)\leftrightarrow2\pi x(-\omega).$$
    
    即把频谱函数当作时域信号时，其变换是原信号反转后的 $2\pi$ 倍。

## 6. 微分方程、频率响应、群时延与滤波

对常系数线性微分方程两边取傅里叶变换，微分化为乘以 $\mathrm{j}\omega$，于是能直接解出频率响应；再由 $H(\mathrm{j}\omega)$ 的模与相位读出增益、时延与失真。

!!! abstract "定理 6.1（由微分方程得到频率响应）"
    设稳定的 LTI 系统（即冲激响应 $h$ 绝对可积）满足
    
    $$\sum_{k=0}^{N}\alpha_k y^{(k)}(t)=\sum_{k=0}^{M}\beta_k x^{(k)}(t),\qquad \alpha_N\ne0,\ M\le N,$$
    
    其中 $\alpha_k,\beta_k$ 为实常数。则
    
    $$H(\mathrm{j}\omega)=\frac{\sum_{k=0}^{M}\beta_k(\mathrm{j}\omega)^k}{\sum_{k=0}^{N}\alpha_k(\mathrm{j}\omega)^k}.$$

??? note "推导"
    **要证**：上述有理式是系统的频率响应。
    
    **已知**：系统稳定，$h$ 绝对可积，$H(\mathrm{j}\omega)$ 有界；在各项导数的变换存在时，微分性质 $y^{(k)}(t)\leftrightarrow(\mathrm{j}\omega)^kY(\mathrm{j}\omega)$；$\delta(t)\leftrightarrow1$。
    
    **第一步（取输入 $x=\delta$）**：此时输出 $y=h$，对方程两边取傅里叶变换得 $\sum_k\alpha_k(\mathrm{j}\omega)^kH(\mathrm{j}\omega)=\sum_k\beta_k(\mathrm{j}\omega)^k$。
    
    **第二步（相除并补全）**：在分母不为零的频点相除即得所示有理式；分母的零点若存在，由 $H(\mathrm{j}\omega)$ 的有界性按连续延拓补上。
    
    **结论**：微分方程的系数直接给出频率响应的分子与分母。$\square$

稳定系统对复指数输入的稳态响应为 $H(\mathrm{j}\omega)\mathrm{e}^{\mathrm{j}\omega t}$，这是频率响应的特征函数解释。

!!! abstract "定义 6.1（幅度响应、相位响应与群时延）"
    把 $H(\mathrm{j}\omega)=|H(\mathrm{j}\omega)|\mathrm{e}^{\mathrm{j}\phi(\omega)}$ 中的 $|H(\mathrm{j}\omega)|$ 称**幅度响应**（magnitude response），$\phi(\omega)$ 称**相位响应**（phase response）。若在信号频带内 $|H|$ 为常数且 $\phi(\omega)=-\omega t_0$（$t_0$ 为常数），输出是输入延时 $t_0$ 的副本，无失真；**群时延**（group delay）定义为
    
    $$\tau_g(\omega)=-\frac{\mathrm{d}\phi(\omega)}{\mathrm{d}\omega},$$
    
    它是窄带信号的公共延时；相位非线性时不同频率分量延时不同，波形失真。

!!! abstract "定义 6.2（理想低通滤波器）"
    理想低通滤波器（ideal low-pass filter）的 $H(\mathrm{j}\omega)=1$（$|\omega|\le\omega_c$）、$H(\mathrm{j}\omega)=0$（$|\omega|>\omega_c$），$\omega_c$ 为截止频率；其冲激响应为 $h(t)=\frac{\sin(\omega_ct)}{\pi t}$。

!!! abstract "一阶与二阶系统（要点）"
    一阶系统 $\tau y'(t)+y(t)=x(t)$（$\tau>0$ 为时间常数）有
    
    $$H(\mathrm{j}\omega)=\frac{1}{1+\mathrm{j}\omega\tau},\qquad h(t)=\frac{1}{\tau}\mathrm{e}^{-t/\tau}u(t).$$
    
    $\omega=1/\tau$ 为转折频率，在该点 $|H|=1/\sqrt{2}$（$-3\,\mathrm{dB}$，分贝按 $20\log_{10}|H|$ 计），高频每十倍频程下降约 $20\,\mathrm{dB}$。二阶系统 $y''(t)+2\zeta\omega_ny'(t)+\omega_n^2y(t)=\omega_n^2x(t)$（$\zeta$ 为阻尼比，$\omega_n$ 为自然频率）有
    
    $$H(\mathrm{j}\omega)=\frac{\omega_n^2}{(\mathrm{j}\omega)^2+2\zeta\omega_n(\mathrm{j}\omega)+\omega_n^2},$$
    
    $0<\zeta<1$ 欠阻尼（振铃）、$\zeta=1$ 临界阻尼、$\zeta>1$ 过阻尼；高频每十倍频程衰减约 $40\,\mathrm{dB}$。

理想低通的 $h(t)$ 非因果，不能实时实现；实际滤波器只能截断或低阶近似，截止附近出现振铃，波纹、过渡带宽度与延时不能同时压小。系统不稳定时 $h$ 不绝对可积，$H(\mathrm{j}\omega)$ 不在通常意义下存在，只能按广义函数或极限理解。电路中的 s 域模型见[动态电路的 s 域分析](../circuits/s-domain.md)，系统函数与频率响应的模拟实现见[系统函数与频率响应](../analog/system-functions.md)。

## 例题

!!! example "例 7.1（双边指数信号的傅里叶变换）"
    求 $x(t)=\mathrm{e}^{-a|t|}$（$a>0$）的傅里叶变换，并用对称性检查结果。

??? note "解答"
    **求解**：按 $t<0$ 与 $t>0$ 分段积分，
    
    $$X(\mathrm{j}\omega)=\int_{-\infty}^{0}\mathrm{e}^{at}\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t+\int_{0}^{\infty}\mathrm{e}^{-at}\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t=\frac{1}{a-\mathrm{j}\omega}+\frac{1}{a+\mathrm{j}\omega}=\frac{2a}{a^2+\omega^2}.$$
    
    检查：$x$ 实且偶，故 $X$ 实且偶；$X(0)=2/a=\int_{-\infty}^{\infty}x(t)\,\mathrm{d}t$，与定义一致。$\square$

!!! example "例 7.2（理想低通滤波器对周期冲激串的裁剪）"
    周期冲激串 $x(t)=\sum_{k=-\infty}^{\infty}\delta(t-kT)$ 通过截止频率为 $\omega_c$ 的理想低通滤波器，设 $N$ 为非负整数且 $N\omega_0<\omega_c<(N+1)\omega_0$，$\omega_0=2\pi/T$。求输出并解释有限带宽的效果。

??? note "解答"
    **求解**：周期冲激串的系数 $a_k=1/T$，故 $X(\mathrm{j}\omega)=\omega_0\sum_k\delta(\omega-k\omega_0)$。理想低通只保留 $|k|\le N$ 的谱线，故
    
    $$Y(\mathrm{j}\omega)=\omega_0\sum_{k=-N}^{N}\delta(\omega-k\omega_0).$$
    
    反变换得 $y(t)=\frac{\omega_0}{2\pi}\sum_{k=-N}^{N}\mathrm{e}^{\mathrm{j}k\omega_0t}=\frac{1}{T}\sum_{k=-N}^{N}\mathrm{e}^{\mathrm{j}k\omega_0t}$。结果带限且以 $T$ 为周期；$N$ 越大越接近冲激串，但截断在冲激附近振荡，只在广义函数意义下收敛。理想低通需要无限带宽，实际滤波器会损失细节并振铃。$\square$

## 习题

1. 求 $x(t)=\mathrm{e}^{-2t}u(t)-\mathrm{e}^{-3t}u(t)$ 的傅里叶变换，并写出 $X(0)$。
2. 稳定 LTI 系统满足 $y'(t)+2y(t)=x(t)$。求 $H(\mathrm{j}\omega)$ 与 $h(t)$，指出转折频率；若 $x(t)=\mathrm{e}^{\mathrm{j}3t}$，求稳态输出。

??? note "习题答案"
    **1.** 由线性性与 $\mathrm{e}^{-at}u(t)\leftrightarrow\frac{1}{a+\mathrm{j}\omega}$，
    
    $$X(\mathrm{j}\omega)=\frac{1}{2+\mathrm{j}\omega}-\frac{1}{3+\mathrm{j}\omega}=\frac{1}{(2+\mathrm{j}\omega)(3+\mathrm{j}\omega)},\qquad X(0)=\frac{1}{6}.$$
    
    **2.** 对方程取傅里叶变换，$(\mathrm{j}\omega+2)Y=X$，故 $H(\mathrm{j}\omega)=\frac{1}{2+\mathrm{j}\omega}=\frac{1/2}{1+\mathrm{j}\omega/2}$。由 $\mathrm{e}^{-2t}u(t)\leftrightarrow\frac{1}{2+\mathrm{j}\omega}$ 得 $h(t)=\mathrm{e}^{-2t}u(t)$；转折频率为 $\omega=2\,\mathrm{rad/s}$（$-3\,\mathrm{dB}$）。输入 $\mathrm{e}^{\mathrm{j}3t}$ 时稳态输出为 $H(\mathrm{j}3)\mathrm{e}^{\mathrm{j}3t}=\frac{1}{2+\mathrm{j}3}\mathrm{e}^{\mathrm{j}3t}$。

## 相关页面

- [周期信号的傅里叶级数](fourier-series.md)：本页第 1 节的周期极限从这里出发，收敛条件也沿用该页。
- [拉普拉斯变换](laplace.md)：把 $\mathrm{j}\omega$ 推广到复频率与收敛域，处理不绝对可积的信号。
- [积分变换方法与 Green 函数](../../math/math-physics/integral-transform.md)：数学侧的同一变换、反演与帕斯瓦尔关系。
