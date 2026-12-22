# 信号与系统基本概念

信号是携带信息的函数，系统则把输入信号变换成输出信号。本页把连续时间信号 $x(t)$ 与离散时间信号 $x[n]$ 并列处理，依次建立周期与对称性、能量与功率、自变量变换、复指数与正弦、阶跃与冲激，最后用系统性质收束；卷积与系统函数见后续页面。

!!! tip "前置与后续"
    前置：[复数与平面点集](../../math/math-physics/complex.md) 中的复指数与欧拉公式，[线性方程组](../../math/ode/ode-systems.md) 中的一阶微分方程。后续：[LTI 系统与卷积](lti-convolution.md) 用本页的冲激与阶跃建立卷积，[采样与重建](sampling.md) 把连续与离散连接起来；电路侧对照[正弦稳态与相量法](../circuits/ac-phasors.md)。

## 1. 连续时间与离散时间信号

**动机.** 物理量随时间连续变化，但测量与计算通常只在离散时刻进行。把两类信号放在同一套记号下，才能看清哪些结论并行成立、哪些只在其中一类成立。

!!! abstract "定义 1.1（连续时间信号与离散时间信号）"
    若信号对每个实数 $t$ 都有定义，称**连续时间信号**（continuous-time signal）$x(t)$；若只对整数 $n$ 有定义，称**离散时间信号**（discrete-time signal）或**序列**（sequence）$x[n]$。离散序列既可描述本来就离散的数据，也可由连续信号等间隔采样得到。

!!! abstract "定义 1.2（周期信号与基波周期）"
    若存在正数 $T$，使对全部 $t$ 有

    $$x(t)=x(t+T),$$

    则称 $x(t)$ 为**周期信号**（periodic signal），$T$ 为一个周期；最小正 $T$ 称为**基波周期**（fundamental period）$T_0$。离散情形要求存在正整数 $N$ 使 $x[n]=x[n+N]$ 对全部 $n$ 成立，最小正整数称为基波周期 $N_0$。常数信号对任意 $T$ 都满足周期条件，其基波周期无定义（基波频率约定为 $0$）。

!!! abstract "定义 1.3（偶信号、奇信号与奇偶分解）"
    若 $x(-t)=x(t)$（离散时 $x[-n]=x[n]$），称 $x$ 为**偶信号**（even signal）；若 $x(-t)=-x(t)$（离散时 $x[-n]=-x[n]$），称 $x$ 为**奇信号**（odd signal），奇信号在原点的值必为零。任何信号可写成

    $$x(t)=\operatorname{Ev}\{x(t)\}+\operatorname{Od}\{x(t)\},\qquad \operatorname{Ev}\{x(t)\}=\frac{x(t)+x(-t)}{2},\quad \operatorname{Od}\{x(t)\}=\frac{x(t)-x(-t)}{2},$$

    两式分别称**偶部**与**奇部**；离散时间把 $t$ 换成 $n$ 即可。

??? note "证明"
    **要证**：$\operatorname{Ev}\{x\}$ 是偶信号，$\operatorname{Od}\{x\}$ 是奇信号，二者之和为 $x$，且分解唯一。

    **已知**：定义 1.3 的偶、奇判别式，以及把 $t$ 换成 $-t$ 两次回到原变量。

    **第一步**：$\operatorname{Ev}\{x\}(-t)=[x(-t)+x(t)]/2=\operatorname{Ev}\{x\}(t)$，故偶部为偶；同理 $\operatorname{Od}\{x\}(-t)=[x(-t)-x(t)]/2=-\operatorname{Od}\{x\}(t)$，故奇部为奇；相加即得 $x(t)$。

    **第二步**：若 $x=E+O$ 且 $E$ 偶、$O$ 奇，则 $x(-t)=E(t)-O(t)$；与原式相加、相减得 $E=[x(t)+x(-t)]/2$、$O=[x(t)-x(-t)]/2$。

    **结论**：每个信号都唯一地分解为偶部与奇部之和。$\square$

## 2. 信号能量与功率

**动机.** 电阻上电压与电流相乘给出瞬时功率，能量是功率对时间的积分。把 $|x(t)|^2$ 作为瞬时功率的通用度量，就能对实值或复值信号统一讨论能量与功率；这一分类决定信号用能量谱还是功率谱描述。

!!! abstract "定义 2.1（连续与离散信号的能量、平均功率）"
    在有限区间 $[t_1,t_2]$ 上，连续信号能量为 $E=\int_{t_1}^{t_2}|x(t)|^2\,\mathrm{d}t$；令区间趋于整个实轴（取对称区间 $[-T,T]$，$T\to\infty$），得

    $$E_\infty=\int_{-\infty}^{\infty}|x(t)|^2\,\mathrm{d}t,\qquad P_\infty=\lim_{T\to\infty}\frac{1}{2T}\int_{-T}^{T}|x(t)|^2\,\mathrm{d}t.$$

    离散情形把积分换成求和、区间长度换成点数，得

    $$E_\infty=\sum_{n=-\infty}^{\infty}|x[n]|^2,\qquad P_\infty=\lim_{N\to\infty}\frac{1}{2N+1}\sum_{n=-N}^{N}|x[n]|^2.$$

    周期信号的平均功率可在一个周期上求得：$P_\infty=\frac{1}{T_0}\int_{0}^{T_0}|x(t)|^2\,\mathrm{d}t$，离散周期序列为 $P_\infty=\frac{1}{N_0}\sum_{n=0}^{N_0-1}|x[n]|^2$。

!!! abstract "定义 2.2（能量信号与功率信号）"
    若 $0<E_\infty<\infty$，称**能量信号**（energy signal）；若 $0<P_\infty<\infty$，称**功率信号**（power signal）；两者都不有限时两类都不是，例如 $x(t)=t$。常数序列 $x[n]=4$ 有 $E_\infty=\infty$、$P_\infty=16$，是功率信号。

!!! abstract "定理 2.1（有限能量信号的平均功率为零）"
    若 $E_\infty<\infty$，则 $P_\infty=0$；因此能量信号与功率信号互斥。

??? note "证明"
    **要证**：$E_\infty<\infty$ 推出 $P_\infty=0$，连续与离散情形都成立。

    **已知**：定义 2.1 的能量、平均功率定义，以及 $|x|^2\ge0$。

    **第一步**：对任意 $T>0$，

    $$0\le\frac{1}{2T}\int_{-T}^{T}|x(t)|^2\,\mathrm{d}t\le\frac{E_\infty}{2T}\xrightarrow[T\to\infty]{}0,$$

    由夹逼得 $P_\infty=0$。

    **第二步**：离散情形同理，$0\le\frac{1}{2N+1}\sum_{n=-N}^{N}|x[n]|^2\le\frac{E_\infty}{2N+1}\to0$，故 $P_\infty=0$。

    **结论**：能量信号的平均功率必为零，两类信号互斥。$\square$

## 3. 自变量的变换

**动机.** 示波器延时、录音倒放与快放，都是把 $x(t)$ 的自变量换成另一个线性函数。时移不改变波形，反转改变左右方向，尺度变换改变快慢；三者复合时次序决定结果。

!!! abstract "定义 3.1（时移、时间反转与尺度变换）"
    对连续时间信号 $x(t)$：

    - **时移**（time shift）：$x(t-t_0)$ 是 $x(t)$ 的平移，$t_0>0$ 时右移（延时），$t_0<0$ 时左移（超前）；离散情形为 $x[n-n_0]$。
    - **时间反转**（time reversal）：$x(-t)$ 是把 $x(t)$ 关于纵轴翻转；离散情形为 $x[-n]$。
    - **尺度变换**（time scaling）：$x(\alpha t)$ 在 $|\alpha|>1$ 时压缩为原来的 $1/|\alpha|$，在 $0<|\alpha|<1$ 时展宽为 $1/|\alpha|$ 倍；离散时间不定义非整数尺度变换，抽取与内插见[采样与重建](sampling.md)。

!!! abstract "定理 3.1（$x(\alpha t+\beta)$ 的变换顺序）"
    设 $\alpha\ne0$。由 $x(t)$ 得到 $x(\alpha t+\beta)$，可先平移 $\beta$ 得 $x(t+\beta)$，再把自变量换成 $\alpha t$；也可先伸缩得 $x(\alpha t)$，再平移 $\beta/\alpha$。两种次序不可随意交换。

??? note "证明"
    **要证**：把 $x(t+\beta)$ 的自变量 $t$ 换成 $\alpha t$ 得 $x(\alpha t+\beta)$，且把 $x(\alpha t)$ 的自变量 $t$ 换成 $t+\beta/\alpha$ 也得 $x(\alpha t+\beta)$。

    **已知**：定义 3.1 中三种变换的定义与 $\alpha\ne0$。

    **第一步**：记先平移后的信号为 $y(t)=x(t+\beta)$，把 $y$ 的自变量换成 $\alpha t$，得 $y(\alpha t)=x(\alpha t+\beta)$；这里伸缩作用于已平移的信号，所以 $\beta$ 不被 $\alpha$ 缩放。

    **第二步**：记先伸缩后的信号为 $z(t)=x(\alpha t)$，则 $z(t+\beta/\alpha)=x(\alpha(t+\beta/\alpha))=x(\alpha t+\beta)$；若仍平移 $\beta$，得到 $x(\alpha t+\alpha\beta)$，除 $\alpha=1$ 或 $\beta=0$ 外与目标不同。

    **结论**：处理 $x(\alpha t+\beta)$ 时推荐先平移 $\beta$、再按 $\alpha$ 伸缩，公式总成立且不易弄错平移量。$\square$

## 4. 复指数与正弦信号

**动机.** 复指数在微分与差分作用下只乘以常数，是线性时不变（LTI）系统最自然的输入；正弦是复指数的线性组合。连续与离散在这里分道：离散频率相差 $2\pi$ 就不可区分，而且并非每个离散复指数都周期。

!!! abstract "定义 4.1（连续时间复指数与正弦信号）"
    连续时间复指数（complex exponential）为 $x(t)=C\mathrm{e}^{at}$，其中 $C,a$ 一般为复数。若 $C,a$ 为实数：$a>0$ 时指数增长，$a<0$ 时指数衰减，$a=0$ 时为常数。取 $C=1$、$a=\mathrm{j}\omega_0$ 得

    $$x(t)=\mathrm{e}^{\mathrm{j}\omega_0t}=\cos\omega_0t+\mathrm{j}\sin\omega_0t,\qquad T_0=\frac{2\pi}{|\omega_0|}\quad(\omega_0\ne0).$$

    正弦信号 $A\cos(\omega_0t+\phi)=\frac{A}{2}\mathrm{e}^{\mathrm{j}\phi}\mathrm{e}^{\mathrm{j}\omega_0t}+\frac{A}{2}\mathrm{e}^{-\mathrm{j}\phi}\mathrm{e}^{-\mathrm{j}\omega_0t}$ 与它共享基波周期。写成 $C=|C|\mathrm{e}^{\mathrm{j}\theta}$、$a=r+\mathrm{j}\omega_0$，则 $C\mathrm{e}^{at}=|C|\mathrm{e}^{rt}\mathrm{e}^{\mathrm{j}(\omega_0t+\theta)}$，实部与虚部是包络为 $\pm|C|\mathrm{e}^{rt}$ 的正弦振荡；$r<0$ 时称阻尼正弦振荡。

!!! abstract "定义 4.2（离散时间复指数与正弦序列）"
    离散时间复指数为 $x[n]=C\alpha^n$，其中 $C,\alpha$ 一般为复数。若 $C,\alpha$ 为实数：$|\alpha|>1$ 时增长，$|\alpha|<1$ 时衰减；$\alpha>0$ 时各项同号，$\alpha<0$ 时符号交替。取 $\alpha=\mathrm{e}^{\mathrm{j}\omega_0}$ 得

    $$x[n]=\mathrm{e}^{\mathrm{j}\omega_0n}=\cos\omega_0n+\mathrm{j}\sin\omega_0n,$$

    其中 $\omega_0$ 以弧度计。正弦序列 $A\cos(\omega_0n+\phi)$ 与它共享频率记号；更一般地，写 $C=|C|\mathrm{e}^{\mathrm{j}\theta}$、$\alpha=|\alpha|\mathrm{e}^{\mathrm{j}\omega_0}$，则 $C\alpha^n=|C||\alpha|^n\mathrm{e}^{\mathrm{j}(\omega_0n+\theta)}$。

!!! abstract "定理 4.1（离散时间复指数的周期条件与 $2\pi$ 混叠）"
    对任意整数 $k$，

    $$\mathrm{e}^{\mathrm{j}(\omega_0+2\pi k)n}=\mathrm{e}^{\mathrm{j}\omega_0n},$$

    故只需在长度为 $2\pi$ 的区间（如 $-\pi\le\omega_0<\pi$）内取频率。设 $\omega_0\ne0$，则 $\mathrm{e}^{\mathrm{j}\omega_0n}$ 是周期序列当且仅当 $\omega_0/(2\pi)$ 为有理数；若把分数写成既约形式 $\omega_0/(2\pi)=m/N$（$N>0$，$\gcd(m,N)=1$），则基波周期为 $N$。

??? note "证明"
    **要证**：$2\pi$ 整数倍的频率给出相同序列；$\mathrm{e}^{\mathrm{j}\omega_0n}$ 周期当且仅当 $\omega_0/(2\pi)$ 为有理数；既约分母 $N$ 是最小正周期。

    **已知**：定义 1.2 的周期定义，以及整数 $k,n$ 满足 $\mathrm{e}^{\mathrm{j}2\pi kn}=1$。

    **第一步**：$\mathrm{e}^{\mathrm{j}(\omega_0+2\pi k)n}=\mathrm{e}^{\mathrm{j}\omega_0n}\mathrm{e}^{\mathrm{j}2\pi kn}=\mathrm{e}^{\mathrm{j}\omega_0n}$，故频率只在模 $2\pi$ 意义下有意义。

    **第二步**：$\mathrm{e}^{\mathrm{j}\omega_0(n+N)}=\mathrm{e}^{\mathrm{j}\omega_0n}$ 等价于 $\mathrm{e}^{\mathrm{j}\omega_0N}=1$，等价于存在整数 $m$ 使 $\omega_0N=2\pi m$，即 $\omega_0/(2\pi)=m/N$ 为有理数；若 $\omega_0/(2\pi)=m/N$ 已经既约，任何满足条件的 $N'$ 都有 $m/N=m'/N'$，由 $\gcd(m,N)=1$ 得 $N\mid N'$，故 $N$ 是最小正周期。

    **结论**：离散频率以 $2\pi$ 为周期，常取 $-\pi\le\omega_0<\pi$；周期性要求 $\omega_0/(2\pi)$ 为有理数，振荡最快的频率在 $\omega_0=\pi$，此时 $\mathrm{e}^{\mathrm{j}\pi n}=(-1)^n$。$\square$

**边界.** 连续信号 $\cos(t/6)$ 是周期的，但采样后的序列 $\cos(n/6)$ 不是，因为 $\omega_0/(2\pi)=1/(12\pi)$ 为无理数；离散周期性不是连续周期性的自动继承。

## 5. 单位阶跃与单位冲激

**动机.** 把任意信号表示成延迟脉冲或延迟冲激的叠加，是卷积与系统分析的出发点。离散时间用单位样本 $\delta[n]$ 与单位阶跃 $u[n]$；连续时间把脉冲宽度压到零，得到有面积、无宽度的 $\delta(t)$。

!!! abstract "定义 5.1（离散时间单位脉冲与单位阶跃）"
    单位脉冲（unit sample）与单位阶跃（unit step）序列定义为

    $$\delta[n]=\begin{cases}1,&n=0,\\0,&n\ne0,\end{cases}\qquad u[n]=\begin{cases}0,&n<0,\\1,&n\ge0.\end{cases}$$

    它们满足 $\delta[n]=u[n]-u[n-1]$、$u[n]=\sum_{m=-\infty}^{n}\delta[m]$；采样性质 $x[n]\delta[n-n_0]=x[n_0]\delta[n-n_0]$。

!!! abstract "定义 5.2（连续时间单位阶跃与单位冲激）"
    单位阶跃 $u(t)$ 在 $t<0$ 时为 $0$、在 $t>0$ 时为 $1$，$t=0$ 处的取值不影响积分与变换。用宽度 $\Delta$、高度 $1/\Delta$ 的矩形脉冲逼近单位冲激（unit impulse）：

    $$\delta_\Delta(t)=\begin{cases}1/\Delta,&0<t<\Delta,\\0,&\text{其他},\end{cases}\qquad \delta(t)=\lim_{\Delta\to0^+}\delta_\Delta(t).$$

    极限 $\delta(t)$ 没有通常的函数值，但保持单位面积 $\int_{-\infty}^{\infty}\delta(t)\,\mathrm{d}t=1$，且 $u(t)=\int_{-\infty}^{t}\delta(\tau)\,\mathrm{d}\tau$、$\delta(t)=\frac{\mathrm{d}u(t)}{\mathrm{d}t}$（$t=0$ 处为广义导数）。若实际脉宽远小于系统的最快响应时间，系统只“看到”脉冲面积；分段光滑信号在跃变点 $t_i$ 的跃变量 $\Delta_i=x(t_i^+)-x(t_i^-)$ 贡献 $\Delta_i\delta(t-t_i)$。

!!! abstract "定理 5.1（冲激的采样性质）"
    若 $x(t)$ 在 $t_0$ 处连续，则

    $$x(t)\delta(t-t_0)=x(t_0)\delta(t-t_0),\qquad \int_{-\infty}^{\infty}x(t)\delta(t-t_0)\,\mathrm{d}t=x(t_0).$$

    离散情形把积分换成求和，即定义 5.1 的采样性质。

??? note "证明"
    **要证**：连续时间冲激的采样性质；离散情形由定义 5.1 直接得到。

    **已知**：定义 5.2 中 $\delta_\Delta$ 的面积为 $1$，以及 $x$ 在 $t_0$ 处连续。

    **第一步**：当 $0<t-t_0<\Delta$ 时 $x(t)\delta_\Delta(t-t_0)=x(t)/\Delta$；$\Delta$ 足够小时该区间内 $x(t)\approx x(t_0)$，故乘积近似为 $x(t_0)\delta_\Delta(t-t_0)$，令 $\Delta\to0^+$ 得 $x(t)\delta(t-t_0)=x(t_0)\delta(t-t_0)$。

    **第二步**：对乘积积分，$\int x(t)\delta_\Delta(t-t_0)\,\mathrm{d}t\approx x(t_0)\int\delta_\Delta(t-t_0)\,\mathrm{d}t=x(t_0)$，取极限即得第二式。

    **结论**：冲激像采样器一样取出 $x$ 在 $t_0$ 处的值，这是把任意信号写成冲激叠加的基础。$\square$

## 6. 系统的基本性质

**动机.** 系统把输入信号 $x$ 变为输出信号 $y$，记作 $x\to y$。为判断系统能否用同一套 LTI 工具处理，需要把记忆、可逆、因果、稳定、时不变与线性逐一化成可检验的条件；这些条件互不包含，必须分别检查。

!!! abstract "定义 6.1（记忆系统与无记忆系统；因果系统）"
    若对每个时刻，输出只取决于该时刻的输入，称**无记忆系统**（memoryless system）；否则称**记忆系统**（memory system）。例如 $y(t)=2x(t)$ 无记忆，延迟 $y[n]=x[n-1]$ 与累加器 $y[n]=\sum_{k=-\infty}^{n}x[k]$ 有记忆。若任意时刻的输出只取决于现在与过去的输入，称**因果系统**（causal system）；等价地，两个输入在 $t\le t_0$（离散为 $n\le n_0$）时相同，则对应输出在这些时刻也相同。无记忆系统必为因果，反之不然；$y[n]=x[n]-x[n+1]$ 与 $y[n]=x[-n]$ 都非因果。

!!! abstract "定义 6.2（可逆系统与逆系统）"
    若不同的输入产生不同的输出，称系统**可逆**（invertible）；此时存在**逆系统**（inverse system），与原系统级联后输出等于原输入。例如 $y(t)=2x(t)$ 的逆是 $w(t)=y(t)/2$，累加器的逆是差分 $w[n]=y[n]-y[n-1]$；$y(t)=x^2(t)$ 不可逆，因为 $\pm x$ 给出同一输出。

!!! abstract "定义 6.3（稳定系统）"
    若对每个 $B_x>0$ 都存在只依赖于 $B_x$ 的 $B_y>0$，使 $|x(t)|\le B_x$ 对全部 $t$ 成立时必有 $|y(t)|\le B_y$ 对全部 $t$ 成立，称系统**稳定**（BIBO，bounded-input bounded-output）；离散情形同理。例如 $y(t)=t x(t)$ 不稳定（取 $x(t)=1$ 时输出无界），$y(t)=\mathrm{e}^{x(t)}$ 稳定，累加器不稳定，有限窗口平均 $y[n]=\frac{1}{2M+1}\sum_{k=-M}^{M}x[n-k]$（$M$ 为非负整数）稳定。

!!! abstract "定义 6.4（时不变系统与线性系统）"
    若输入 $x(t)$ 产生输出 $y(t)$ 时，对任意 $t_0$，输入 $x(t-t_0)$ 必产生输出 $y(t-t_0)$，称系统**时不变**（time-invariant）；离散情形为 $x[n-n_0]\to y[n-n_0]$。例如 $y(t)=\sin[x(t)]$ 时不变，$y[n]=n x[n]$ 与 $y(t)=x(2t)$ 时变。若对任意输入 $x_1,x_2$ 与复数 $a,b$ 有 $a x_1+b x_2\to a y_1+b y_2$，称系统**线性**（linear）；$y(t)=t x(t)$ 线性，$y(t)=x^2(t)$、$y(t)=\sin[x(t)]$、$y[n]=2x[n]+3$ 非线性。取实部系统 $y[n]=\operatorname{Re}\{x[n]\}$ 可加但不满足复齐次性，故非线性；线性系统必满足零输入零输出。

!!! abstract "定义 6.5（系统互联：级联、并联与反馈）"
    两个系统的**级联**（cascade）是第一个的输出作为第二个的输入，整体记为 $S_2(S_1(x))$；**并联**（parallel）是两系统输入相同、输出相加，整体为 $S_1(x)+S_2(x)$；**反馈**（feedback）是把系统 1 的输出送入系统 2，再把系统 2 的输出与外加输入共同作为系统 1 的输入。分析复杂系统时，可先求各子系统的性质，再按连接方式合成整体性质。

## 例题

!!! example "例 7.1（能量与功率分类）"
    判断下列信号属于能量信号、功率信号还是两者都不是，并求 $E_\infty$ 与 $P_\infty$：

    - $x_1(t)=\mathrm{e}^{-2t}u(t)$；
    - $x_2[n]=(1/2)^n u[n]$；
    - $x_3(t)=\mathrm{e}^{\mathrm{j}2t}$；
    - $x_4(t)=t$。

??? note "解答"
    **求解**：逐项按定义 2.1 计算。

    （1）$|x_1(t)|^2=\mathrm{e}^{-4t}u(t)$，$E_\infty=\int_0^\infty\mathrm{e}^{-4t}\,\mathrm{d}t=1/4<\infty$，故为能量信号，$P_\infty=0$。

    （2）$|x_2[n]|^2=(1/4)^n u[n]$，$E_\infty=\sum_{n=0}^\infty(1/4)^n=4/3<\infty$，故为能量信号，$P_\infty=0$。

    （3）$|x_3(t)|^2=1$，$E_\infty$ 发散，而 $P_\infty=\lim_{T\to\infty}\frac{1}{2T}\int_{-T}^{T}1\,\mathrm{d}t=1$，为功率信号。

    （4）$|x_4(t)|^2=t^2$，$E_\infty$ 与 $P_\infty=\lim_{T\to\infty}T^2/3$ 均发散，两类都不是。$\square$

!!! example "例 7.2（系统性质判别）"
    判断下列系统的记忆性、因果性、稳定性、时不变性与线性：

    - $y(t)=t x(t)$；
    - $y[n]=x[-n]$；
    - $y[n]=2x[n]+3$。

??? note "解答"
    **求解**：逐项对照定义 6.1–6.5。

    （1）$y(t)=t x(t)$：输出只含当前 $x(t)$，无记忆且因果；对任意 $a,b$ 有 $a x_1+b x_2\to t(a x_1+b x_2)=a y_1+b y_2$，线性；但增益 $t$ 随时间变化，输入 $\delta(t)$ 时输出恒为零，而输入 $\delta(t-1)$ 时输出为 $\delta(t-1)$，不是零的时移，故时变；$x(t)=1$ 有界而 $y(t)=t$ 无界，故不稳定。

    （2）$y[n]=x[-n]$：$n<0$ 时用到未来的 $x[-n]$，有记忆且非因果；对任意 $B>0$，$|x|\le B$ 时 $|y|\le B$，稳定；线性；输入 $x[n-n_0]$ 的输出为 $x[-n-n_0]$，而原输出的时移为 $x[-n+n_0]$，二者不同，故时变。

    （3）$y[n]=2x[n]+3$：无记忆、因果、稳定、时不变；但 $x[n]=0$ 时 $y[n]=3\ne0$，不满足线性系统的零输入零输出，且 $y(x_1+x_2)=2x_1+2x_2+3$ 与 $y_1+y_2=2x_1+2x_2+6$ 不等，故非线性。$\square$

## 习题

1. 判断下列信号是否周期，若是周期信号再求基波周期：(a) $x(t)=2\cos(10t+1)-\sin(4t-1)$；(b) $x[n]=\mathrm{e}^{\mathrm{j}(2\pi/3)n}+\mathrm{e}^{\mathrm{j}(3\pi/4)n}$；(c) $x[n]=\cos(n/6)$。
2. 利用单位冲激的性质化简或计算：(a) $(t^2+2t+1)\delta(t-1)$；(b) $\int_{-\infty}^{\infty}\mathrm{e}^{-2t}\delta(t-1)\,\mathrm{d}t$；(c) $x(t)=u(t)-2u(t-1)+u(t-2)$ 的广义导数。

??? note "习题答案"
    **1.** (a) 两分量的角频率为 $10$ 与 $4$，周期分别为 $\pi/5$ 与 $\pi/2$；公共周期满足 $10T=2\pi m$ 与 $4T=2\pi n$，即 $T=\pi m/5=\pi n/2$，最小正整数解为 $m=5,n=2$，故 $T_0=\pi$。(b) 第一项 $\omega_1=2\pi/3$，$\omega_1/(2\pi)=1/3$，周期 $N_1=3$；第二项 $\omega_2=3\pi/4$，$\omega_2/(2\pi)=3/8$，周期 $N_2=8$；总周期 $N_0=\operatorname{lcm}(3,8)=24$。(c) $\omega_0=1/6$，$\omega_0/(2\pi)=1/(12\pi)$ 为无理数，故不是周期序列。

    **2.** (a) 在 $t=1$ 取因子值，得 $4\delta(t-1)$；(b) 冲激位于 $t=1$，取值为 $\mathrm{e}^{-2}$；(c) 三个跃变分别为 $+1,-2,+1$，故 $\frac{\mathrm{d}x(t)}{\mathrm{d}t}=\delta(t)-2\delta(t-1)+\delta(t-2)$。

## 相关页面

- [LTI 系统与卷积](lti-convolution.md)、[周期信号的傅里叶级数](fourier-series.md)：后续，用本页的冲激与系统性质建立卷积，并把周期信号展开为复指数之和。
- [采样与重建](sampling.md)、[拉普拉斯变换](laplace.md)、[z 变换](z-transform.md)：后续，从连续到离散的采样定理，以及含收敛域的系统函数与稳定性。
- [动态电路的 s 域分析](../circuits/s-domain.md)、[正弦稳态与相量法](../circuits/ac-phasors.md)、[系统函数与频率响应](../analog/system-functions.md)：交叉，电路与模拟侧的时域、频域分析。
