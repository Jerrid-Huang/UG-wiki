# 信号与系统基本概念

信号是携带信息的函数，系统则把输入信号变换成输出信号。连续时间与离散时间两条线索并行展开，却共用同一套语言：复指数、冲激、阶跃与叠加。本页先把两类信号的自变量、周期性与对称性讲清，再定义能量、功率与基本信号，最后用记忆、因果、稳定、时不变与线性刻画系统。

!!! tip "前置与后续"
    前置：复数的极坐标与欧拉公式见[复变函数](../../math/math-physics/complex.md)，一阶微分方程见[常微分方程组](../../math/ode/ode-systems.md)。后续：[LTI 系统与卷积](lti-convolution.md) 用冲激响应表示系统，[周期信号的傅里叶级数](fourier-series.md) 把周期信号展开为复指数之和，[采样与重建](sampling.md) 把连续与离散连接起来；电路侧可对照[动态电路的 s 域分析](../circuits/s-domain.md)与[正弦稳态与相量法](../circuits/ac-phasors.md)。

## 1. 连续时间与离散时间信号

**动机.** 物理量随时间连续变化，但测量、存储与计算通常只在离散时刻进行。把两类信号写在同一种记号体系里，才能看清哪些结论并行成立、哪些只在其中一类成立。连续信号记作 $x(t)$，离散信号记作 $x[n]$；圆括号与方括号不是书写偏好，而是提醒自变量取值的不同。

!!! abstract "定义 1.1（连续时间信号与离散时间信号）"
    若信号对每一个实数 $t$ 都有定义，称**连续时间信号** $x(t)$；若信号只对整数 $n$ 有定义，称**离散时间信号**或**序列** $x[n]$。离散序列既可以描述本来就离散的数据，也可以是对连续信号的等间隔采样。对离散序列问“第 $3.5$ 个样本”没有意义，因为自变量只取整数值。

!!! abstract "定义 1.2（周期信号与基波周期）"
    若存在正数 $T$，使对全部 $t$ 有

    $$x(t)=x(t+T),$$

    则称 $x(t)$ 是**周期信号**，$T$ 为一个周期；使上式成立的最小正 $T$ 称为**基波周期** $T_0$。离散情形相应地要求存在正整数 $N$ 使 $x[n]=x[n+N]$ 对全部 $n$ 成立，最小正整数 $N_0$ 为基波周期。若 $T$ 是周期，则任意正整数倍 $mT$ 也是周期。常数信号对任意 $T$ 都满足周期条件，因此其基波周期无定义（基波频率约定为 $0$）。

!!! abstract "定义 1.3（偶信号、奇信号与奇偶分解）"
    若 $x(-t)=x(t)$（离散时 $x[-n]=x[n]$），称 $x$ 为**偶信号**；若 $x(-t)=-x(t)$（离散时 $x[-n]=-x[n]$），称 $x$ 为**奇信号**，奇信号在原点的值必为零。任何信号都可写成

    $$x(t)=\operatorname{Ev}\{x(t)\}+\operatorname{Od}\{x(t)\},\qquad \operatorname{Ev}\{x(t)\}=\frac{x(t)+x(-t)}{2},\quad \operatorname{Od}\{x(t)\}=\frac{x(t)-x(-t)}{2},$$

    两式分别称**偶部**与**奇部**；离散时间把 $t$ 换成 $n$ 即可。

??? note "证明"
    **要证**：$\operatorname{Ev}\{x\}$ 是偶信号，$\operatorname{Od}\{x\}$ 是奇信号，二者之和为 $x$，且这种分解唯一。

    **已知**：(i) 定义 1.3 中偶、奇信号的判别式；(ii) 把 $t$ 换成 $-t$ 两次回到原变量（离散同理）。

    **第一步**：计算反转后的偶部，

    $$\operatorname{Ev}\{x\}(-t)=\frac{x(-t)+x(t)}{2}=\operatorname{Ev}\{x\}(t),$$

    故偶部为偶；同理 $\operatorname{Od}\{x\}(-t)=[x(-t)-x(t)]/2=-\operatorname{Od}\{x\}(t)$，故奇部为奇；相加即得 $x(t)$。

    **第二步**：设有偶信号 $E$ 与奇信号 $O$ 满足 $x=E+O$。把 $t$ 换成 $-t$ 得 $x(-t)=E(t)-O(t)$；两式相加、相减分别得 $E=[x(t)+x(-t)]/2$、$O=[x(t)-x(-t)]/2$，即 $E=\operatorname{Ev}\{x\}$、$O=\operatorname{Od}\{x\}$。

    **结论**：每个信号都唯一地分解为偶部与奇部之和。$\square$

## 2. 信号能量与功率

**动机.** 电阻上的电压与电流相乘给出瞬时功率，能量则是功率对时间的积分。去掉物理常数，用 $|x(t)|^2$ 作为“瞬时功率”的通用度量，就能对任何实值或复值信号讨论能量与功率；这一分类决定了信号应当用能量谱还是功率谱描述。

!!! abstract "定义 2.1（连续时间信号的能量与功率）"
    在有限区间 $[t_1,t_2]$ 上定义能量 $E=\int_{t_1}^{t_2}|x(t)|^2\mathrm{d}t$ 与平均功率 $P=E/(t_2-t_1)$；令区间趋于整个实轴，得总能量与平均功率

    $$E_\infty=\int_{-\infty}^{\infty}|x(t)|^2\mathrm{d}t,\qquad P_\infty=\lim_{T\to\infty}\frac{1}{2T}\int_{-T}^{T}|x(t)|^2\mathrm{d}t.$$

!!! abstract "定义 2.2（离散时间信号的能量与功率）"
    在有限区间 $[n_1,n_2]$ 上定义能量 $E=\sum_{n=n_1}^{n_2}|x[n]|^2$ 与平均功率 $P=E/(n_2-n_1+1)$；令区间趋于整个整数集，得

    $$E_\infty=\sum_{n=-\infty}^{\infty}|x[n]|^2,\qquad P_\infty=\lim_{N\to\infty}\frac{1}{2N+1}\sum_{n=-N}^{N}|x[n]|^2.$$

!!! abstract "定义 2.3（能量信号与功率信号）"
    若 $0<E_\infty<\infty$，称**能量信号**；若 $0<P_\infty<\infty$，称**功率信号**；两者都不有限时两类都不是，例如 $x(t)=t$。有限能量与有限非零平均功率不可能同时成立（定理 2.1）。例如常数序列 $x[n]=4$ 的 $E_\infty=\infty$、$P_\infty=16$。

!!! abstract "定理 2.1（有限能量的信号平均功率为零）"
    若 $E_\infty<\infty$，则 $P_\infty=0$。

??? note "证明"
    **要证**：有限能量推出平均功率为零，连续与离散两种情形都成立。

    **已知**：(i) 定义 2.1 与定义 2.2 的能量、功率定义；(ii) $|x|^2\ge0$，故在任意有限区间上的积分或求和不超过总能量。

    **第一步**：连续情形，对任意 $T>0$，

    $$0\le\frac{1}{2T}\int_{-T}^{T}|x(t)|^2\mathrm{d}t\le\frac{E_\infty}{2T}\xrightarrow[T\to\infty]{}0,$$

    由夹逼得 $P_\infty=0$。

    **第二步**：离散情形同理，$0\le\frac{1}{2N+1}\sum_{n=-N}^{N}|x[n]|^2\le\frac{E_\infty}{2N+1}\to0$，故 $P_\infty=0$。其逆否命题为：若 $P_\infty>0$，则 $E_\infty=\infty$。

    **结论**：两类信号互斥，能量信号的平均功率必为零。$\square$

!!! abstract "定理 2.2（周期信号的平均功率）"
    设 $x(t)$ 是周期为 $T_0$ 的周期信号，且一个周期内能量有限，则

    $$P_\infty=\frac{1}{T_0}\int_{0}^{T_0}|x(t)|^2\mathrm{d}t;$$

    离散周期序列（基波周期 $N_0$）相应为 $P_\infty=\frac{1}{N_0}\sum_{n=0}^{N_0-1}|x[n]|^2$。例如 $\mathrm{e}^{\mathrm{j}\omega_0t}$ 的平均功率为 $1$，$A\cos(\omega_0t+\phi)$ 的平均功率为 $A^2/2$。

## 3. 自变量的变换

**动机.** 示波器上的延时、录音带的倒放与快放，都是把 $x(t)$ 的自变量换成另一个线性函数。时移不改变波形，反转改变左右方向，尺度变换改变快慢；三者可以复合，但复合的顺序决定结果，必须明确“先做什么、再做什么”。

!!! abstract "定义 3.1（时移、时间反转与尺度变换）"
    对连续时间信号 $x(t)$：

    - **时移**：$x(t-t_0)$ 是 $x(t)$ 的平移。$t_0>0$ 时波形右移（延时），$t_0<0$ 时左移（超前）；离散情形为 $x[n-n_0]$。
    - **时间反转**：$x(-t)$ 是把 $x(t)$ 关于纵轴翻转；离散情形为 $x[-n]$。
    - **尺度变换**：$x(\alpha t)$，$|\alpha|>1$ 时波形在时间上压缩为原来的 $1/|\alpha|$，$0<|\alpha|<1$ 时展宽为 $1/|\alpha|$ 倍。离散时间一般不定义非整数的尺度变换，抽取与内插放在[采样与重建](sampling.md)中讨论。

!!! abstract "定理 3.1（$x(\alpha t+\beta)$ 的变换顺序）"
    设 $\alpha\ne0$。要从 $x(t)$ 得到 $x(\alpha t+\beta)$，可先把自变量换成 $t+\beta$（平移 $\beta$），再把新的自变量换成 $\alpha t$（按 $\alpha$ 伸缩，$\alpha<0$ 时兼有反转）；也可先换成 $\alpha t$，再平移 $\beta/\alpha$。两种顺序不可随意交换：先平移 $\beta$ 再伸缩得到 $x(\alpha t+\beta)$，而先伸缩再平移 $\beta$ 得到的是 $x(\alpha(t+\beta))=x(\alpha t+\alpha\beta)$。

??? note "证明"
    **要证**：$[x(t+\beta)]_{t\to\alpha t}=x(\alpha t+\beta)$，且 $[x(\alpha t)]_{t\to t+\beta/\alpha}=x(\alpha t+\beta)$；两种操作次序不可交换。

    **已知**：(i) 定义 3.1 中三种变换的定义；(ii) $\alpha\ne0$，故 $\beta/\alpha$ 有意义。

    **第一步**：记先平移后的信号为 $y(t)=x(t+\beta)$，再把 $y$ 的自变量换成 $\alpha t$，得 $y(\alpha t)=x(\alpha t+\beta)$。这里伸缩作用于已平移的信号，所以 $\beta$ 不被 $\alpha$ 缩放。

    **第二步**：若先做 $z(t)=x(\alpha t)$，再取 $z(t+\beta/\alpha)=x(\alpha(t+\beta/\alpha))=x(\alpha t+\beta)$，结果相同，但平移量变成 $\beta/\alpha$；若仍平移 $\beta$，得到 $x(\alpha t+\alpha\beta)$，除非 $\alpha=1$ 或 $\beta=0$，否则与目标不同。

    **结论**：处理 $x(\alpha t+\beta)$ 时推荐“先平移 $\beta$，再按 $\alpha$ 伸缩”，公式总成立且不易弄错平移量。$\square$

## 4. 复指数与正弦信号

**动机.** 复指数在微分与差分作用下只乘以常数，是线性时不变系统最自然的输入；正弦是复指数的实部，因而与复指数共享周期与频率的性质。连续时间与离散时间在这里分道扬镳：连续频率不混叠，离散频率相差 $2\pi$ 就不可区分，而且并非每个离散复指数都周期。

!!! abstract "定义 4.1（连续时间复指数与正弦信号）"
    连续时间复指数信号为 $x(t)=C\mathrm{e}^{at}$，其中 $C,a$ 一般为复数。若 $C,a$ 为实数：$a>0$ 时指数增长，$a<0$ 时指数衰减，$a=0$ 时为常数。取 $C=1$、$a=\mathrm{j}\omega_0$ 得周期复指数

    $$x(t)=\mathrm{e}^{\mathrm{j}\omega_0t}=\cos\omega_0t+\mathrm{j}\sin\omega_0t,\qquad T_0=\frac{2\pi}{|\omega_0|}\ (\omega_0\ne0).$$

    正弦信号 $A\cos(\omega_0t+\phi)=\frac{A}{2}\mathrm{e}^{\mathrm{j}\phi}\mathrm{e}^{\mathrm{j}\omega_0t}+\frac{A}{2}\mathrm{e}^{-\mathrm{j}\phi}\mathrm{e}^{-\mathrm{j}\omega_0t}$ 与它共享基波周期。写成 $C=|C|\mathrm{e}^{\mathrm{j}\theta}$、$a=r+\mathrm{j}\omega_0$，则 $C\mathrm{e}^{at}=|C|\mathrm{e}^{rt}\mathrm{e}^{\mathrm{j}(\omega_0t+\theta)}$，实部与虚部都是包络为 $\pm|C|\mathrm{e}^{rt}$ 的正弦振荡；$r<0$ 时称阻尼正弦振荡。

!!! abstract "定理 4.1（连续时间复指数的周期与谐波）"
    设 $\omega_0\ne0$。$\mathrm{e}^{\mathrm{j}\omega_0t}$ 的基波周期为 $T_0=2\pi/|\omega_0|$；若 $\omega=k\omega_0$ 且 $k$ 为非零整数，则 $\mathrm{e}^{\mathrm{j}\omega t}$ 的基波周期为 $T_0/|k|$，且都是 $T_0$-周期的。对任意 $\omega$，$\mathrm{e}^{\mathrm{j}\omega t}$ 以 $T_0$ 为周期的充要条件是 $\omega T_0=2\pi k$，即 $\omega$ 是 $2\pi/T_0$ 的整数倍。

!!! abstract "定义 4.2（离散时间复指数与正弦序列）"
    离散时间复指数序列为 $x[n]=C\alpha^n$，其中 $C,\alpha$ 一般为复数。若 $C,\alpha$ 为实数：$|\alpha|>1$ 时指数增长，$|\alpha|<1$ 时指数衰减；$\alpha>0$ 时各项同号，$\alpha<0$ 时符号交替；$\alpha=1$ 为常数，$\alpha=-1$ 在 $C$ 与 $-C$ 之间交替。取 $\alpha=\mathrm{e}^{\mathrm{j}\omega_0}$ 得

    $$x[n]=\mathrm{e}^{\mathrm{j}\omega_0n}=\cos\omega_0n+\mathrm{j}\sin\omega_0n,\qquad x[n]=A\cos(\omega_0n+\phi),$$

    这里 $\omega_0$ 与 $\phi$ 的单位是弧度。更一般地，写 $C=|C|\mathrm{e}^{\mathrm{j}\theta}$、$\alpha=|\alpha|\mathrm{e}^{\mathrm{j}\omega_0}$，则

    $$C\alpha^n=|C||\alpha|^n\cos(\omega_0n+\theta)+\mathrm{j}|C||\alpha|^n\sin(\omega_0n+\theta).$$

!!! abstract "定理 4.2（离散时间复指数的周期条件与 $2\pi$ 混叠）"
    对任意整数 $k$，$\mathrm{e}^{\mathrm{j}(\omega_0+2\pi k)n}=\mathrm{e}^{\mathrm{j}\omega_0n}$；因此只需在任一长度为 $2\pi$ 的区间（如 $-\pi\le\omega_0<\pi$）内取频率。进一步，设 $\omega_0\ne0$，则 $\mathrm{e}^{\mathrm{j}\omega_0n}$ 是周期序列当且仅当 $\omega_0/(2\pi)$ 为有理数；若将其写成既约分数 $\omega_0/(2\pi)=m/N$（$N>0$，$\gcd(m,N)=1$），则基波周期为 $N$。成谐波关系的序列 $\phi_k[n]=\mathrm{e}^{\mathrm{j}k(2\pi/N)n}$ 只有 $N$ 个互不相同，且 $\phi_{k+N}[n]=\phi_k[n]$。

??? note "证明"
    **要证**：$2\pi$ 整数倍的频率给出相同序列；周期性的充要条件是 $\omega_0/(2\pi)$ 为有理数；既约分数下的 $N$ 是最小正周期；谐波以 $N$ 为周期重复。

    **已知**：(i) 定义 1.2 的周期定义；(ii) 整数 $k,n$ 满足 $\mathrm{e}^{\mathrm{j}2\pi kn}=1$；(iii) 若 $\mathrm{e}^{\mathrm{j}\theta}=1$，则 $\theta=2\pi m$（$m$ 为整数）。

    **第一步**：混叠。$\mathrm{e}^{\mathrm{j}(\omega_0+2\pi k)n}=\mathrm{e}^{\mathrm{j}\omega_0n}\mathrm{e}^{\mathrm{j}2\pi kn}=\mathrm{e}^{\mathrm{j}\omega_0n}$，故频率只在模 $2\pi$ 意义下有意义，任取一个 $2\pi$ 区间即可代表全部频率。

    **第二步**：周期性。对正整数 $N$，$\mathrm{e}^{\mathrm{j}\omega_0(n+N)}=\mathrm{e}^{\mathrm{j}\omega_0n}$ 等价于 $\mathrm{e}^{\mathrm{j}\omega_0N}=1$，等价于存在整数 $m$ 使 $\omega_0N=2\pi m$，即 $\omega_0/(2\pi)=m/N$ 为有理数；若为无理数，则不存在这样的 $N$。把分数化为既约形式 $m/N$，任何其他满足条件的 $N'$ 必满足 $m/N=m'/N'$，由 $\gcd(m,N)=1$ 得 $N\mid N'$，故 $N$ 为最小正周期。

    **第三步**：谐波。$\phi_{k+N}[n]=\mathrm{e}^{\mathrm{j}(k+N)(2\pi/N)n}=\mathrm{e}^{\mathrm{j}k(2\pi/N)n}\mathrm{e}^{\mathrm{j}2\pi n}=\phi_k[n]$，故只需 $k=0,1,\dots,N-1$；若 $0\le k<l<N$ 且 $\phi_k=\phi_l$，取 $n=1$ 得 $\mathrm{e}^{\mathrm{j}2\pi(k-l)/N}=1$，即 $(k-l)/N$ 为整数，与 $0<l-k<N$ 矛盾，故这 $N$ 个互不相同。

    **结论**：离散频率以 $2\pi$ 为周期，常取 $0\le\omega_0<2\pi$ 或 $-\pi\le\omega_0<\pi$；振荡最快的频率在 $\omega_0=\pi$ 处，此时 $\mathrm{e}^{\mathrm{j}\pi n}=(-1)^n$。周期性不是自动的，必须有 $\omega_0/\pi$ 为有理数。$\square$

## 5. 单位阶跃与单位冲激

**动机.** 把任意信号表示为一串延迟脉冲或延迟冲激的叠加，是卷积与系统分析的出发点。离散时间用单位样本 $\delta[n]$ 与单位阶跃 $u[n]$；连续时间把脉冲宽度压到零，得到有面积、无宽度的 $\delta(t)$。$\delta$ 不是普通函数，而是矩形脉冲在宽度趋于零时的极限，因此只能通过它与测试函数的乘积和积分来使用。

!!! abstract "定义 5.1（离散时间单位脉冲与单位阶跃）"
    单位脉冲（单位样本）与单位阶跃序列定义为

    $$\delta[n]=\begin{cases}1,&n=0,\\0,&n\ne0,\end{cases}\qquad u[n]=\begin{cases}0,&n<0,\\1,&n\ge0,\end{cases}$$

    它们满足 $\delta[n]=u[n]-u[n-1]$、$u[n]=\sum_{m=-\infty}^{n}\delta[m]=\sum_{k=0}^{\infty}\delta[n-k]$；单位脉冲还有采样性质 $x[n]\delta[n-n_0]=x[n_0]\delta[n-n_0]$，特别地 $x[n]\delta[n]=x[0]\delta[n]$。

!!! abstract "定义 5.2（连续时间单位阶跃与单位冲激）"
    单位阶跃 $u(t)=0$（$t<0$）、$u(t)=1$（$t>0$），在 $t=0$ 处不连续，该点的取值不影响积分与变换。用宽度 $\Delta$、高度 $1/\Delta$ 的矩形脉冲逼近单位冲激：

    $$\delta_\Delta(t)=\begin{cases}1/\Delta,&0<t<\Delta,\\0,&\text{其他},\end{cases}\qquad \delta(t)=\lim_{\Delta\to0^+}\delta_\Delta(t).$$

    极限 $\delta(t)$ 没有通常的函数值，但保持单位面积 $\int_{-\infty}^{\infty}\delta(t)\mathrm{d}t=1$，$k\delta(t)$ 的面积为 $k$；并满足 $u(t)=\int_{-\infty}^{t}\delta(\tau)\mathrm{d}\tau$、$\delta(t)=\frac{\mathrm{d}u(t)}{\mathrm{d}t}$（$t=0$ 处为广义导数）。若实际脉宽远小于系统的最快响应时间，系统只“看到”脉冲面积，$\delta$ 正是这一理想化的极限。

!!! abstract "定理 5.1（冲激的采样性质）"
    若 $x(t)$ 在 $t_0$ 处连续，则

    $$x(t)\delta(t-t_0)=x(t_0)\delta(t-t_0),\qquad \int_{-\infty}^{\infty}x(t)\delta(t-t_0)\mathrm{d}t=x(t_0).$$

    离散情形只需把积分换成求和：$x[n]\delta[n-n_0]=x[n_0]\delta[n-n_0]$。

??? note "证明"
    **要证**：连续信号的冲激采样性质，以及离散情形的对应式。

    **已知**：(i) 定义 5.2 中 $\delta=\lim_{\Delta\to0^+}\delta_\Delta$ 及 $\delta_\Delta$ 面积为 $1$；(ii) $x$ 在 $t_0$ 处连续；(iii) 离散情形直接由定义 5.1。

    **第一步**：对 $0<t-t_0<\Delta$，有 $x(t)\delta_\Delta(t-t_0)=x(t)/\Delta$。由 $x$ 在 $t_0$ 连续，当 $\Delta$ 足够小时该区间内 $x(t)\approx x(t_0)$，故 $x(t)\delta_\Delta(t-t_0)\approx x(t_0)\delta_\Delta(t-t_0)$。令 $\Delta\to0^+$，两边都只在 $t=t_0$ 附近有非零“面积”，得到 $x(t)\delta(t-t_0)=x(t_0)\delta(t-t_0)$。

    **第二步**：对乘积积分，$\int x(t)\delta_\Delta(t-t_0)\mathrm{d}t\approx x(t_0)\int\delta_\Delta(t-t_0)\mathrm{d}t=x(t_0)$；取极限即得第二式。离散时 $\delta[n-n_0]$ 仅在 $n=n_0$ 为 $1$，其余为零，故乘积在该点取 $x[n_0]$，其余点为零。

    **结论**：冲激像“采样器”一样把连续函数在冲激位置的值取出；这也是把任意信号写成冲激叠加的基础。$\square$

!!! abstract "定理 5.2（分段光滑信号的导数含冲激）"
    设 $x(t)$ 除有限个点 $t_i$ 外连续可导，且在 $t_i$ 有跃变 $\Delta_i=x(t_i^+)-x(t_i^-)$，则

    $$\frac{\mathrm{d}x(t)}{\mathrm{d}t}=x'_{\mathrm{reg}}(t)+\sum_i \Delta_i\delta(t-t_i),$$

    其中 $x'_{\mathrm{reg}}$ 是各连续段上的普通导数。

## 6. 系统的基本性质

**动机.** 系统把输入信号 $x$ 变为输出信号 $y$，记作 $x\to y$。为了判断一个系统能否用同一套 LTI 工具处理，需要把记忆、可逆、因果、稳定、时不变、线性这些性质逐一变成可检验的数学条件；这些条件互不包含，必须分别检查。最后，复杂系统由简单系统通过级联、并联与反馈连接而成，整体性质可由各部分性质推出。

!!! abstract "定义 6.1（记忆系统与无记忆系统）"
    若对每个时刻，输出只取决于该时刻的输入，称**无记忆系统**；否则称**记忆系统**。例如 $y(t)=Rx(t)$ 与 $y[n]=(2x[n]-x^2[n])^2$ 无记忆；累加器 $y[n]=\sum_{k=-\infty}^{n}x[k]$、延迟 $y[n]=x[n-1]$ 以及电容 $y(t)=\frac{1}{C}\int_{-\infty}^{t}x(\tau)\mathrm{d}\tau$ 有记忆。凡无记忆系统必为因果；反之不然。

!!! abstract "定义 6.2（可逆系统与逆系统）"
    若不同的输入产生不同的输出，称系统**可逆**；此时存在**逆系统**，与原系统级联后输出等于原输入。例如 $y(t)=2x(t)$ 的逆是 $w(t)=\frac12y(t)$；累加器的逆是差分 $w[n]=y[n]-y[n-1]$。$y[n]=0$ 与 $y(t)=x^2(t)$ 不可逆，因为不同输入（后者的 $\pm x$）给出同一输出。

!!! abstract "定义 6.3（因果系统）"
    若任意时刻的输出只取决于现在与过去的输入，称系统**因果**。等价地，若两个输入在 $t\le t_0$（或 $n\le n_0$）时相同，则对应输出在 $t\le t_0$（或 $n\le n_0$）时也相同。$y[n]=x[n]-x[n+1]$、$y(t)=x(t+1)$ 与 $y[n]=x[-n]$ 都非因果；$y[n]=\frac{1}{2M+1}\sum_{k=-M}^{M}x[n-k]$ 也非因果，因为它用到了未来样本。若自变量不是时间，或数据已经全部记录好，因果性并非总是必要的限制。

!!! abstract "定义 6.4（稳定系统）"
    若对每个输入幅度界 $B_x>0$，都存在只依赖于 $B_x$ 的 $B_y>0$，使 $|x(t)|\le B_x$ 对全部 $t$ 成立时必有 $|y(t)|\le B_y$ 对全部 $t$ 成立，称系统**稳定**（BIBO 稳定）；离散情形同理。例如 $y(t)=t x(t)$ 不稳定（取 $x(t)=1$，输出 $t$ 无界）；$y(t)=\mathrm{e}^{x(t)}$ 稳定（$|x|<B$ 时 $|y|<\mathrm{e}^B$）；累加器不稳定（输入 $u[n]$ 时 $y[n]=(n+1)u[n]$ 无界）；有限窗口平均稳定。

!!! abstract "定义 6.5（时不变系统）"
    若系统满足：输入 $x(t)$ 产生输出 $y(t)$ 时，对任意 $t_0$，输入 $x(t-t_0)$ 必产生输出 $y(t-t_0)$，称系统**时不变**；离散情形为 $x[n-n_0]\to y[n-n_0]$。换言之，输入的时移只造成输出的同样时移，波形形状不变。例如 $y(t)=\sin[x(t)]$ 时不变；$y[n]=n x[n]$ 与 $y(t)=x(2t)$ 时变，因为它们的增益或时间尺度随时刻/缩放变化。

!!! abstract "定义 6.6（线性系统）"
    对任意输入 $x_1,x_2$ 及其输出 $y_1,y_2$，若系统满足可加性 $x_1+x_2\to y_1+y_2$ 与齐次性 $a x_1\to a y_1$（$a$ 为任意复数），称系统**线性**。合并写成 $a x_1+b x_2\to a y_1+b y_2$，称**叠加性质**。例如 $y(t)=t x(t)$ 线性；$y(t)=x^2(t)$、$y(t)=\sin[x(t)]$ 与 $y[n]=2x[n]+3$ 非线性。取实部的系统 $y[n]=\operatorname{Re}\{x[n]\}$ 可加，但对复常数 $a$ 不满足齐次性，因此也不是线性系统；线性系统取 $a=0$ 还必有零输入零输出。

!!! abstract "定义 6.7（系统互联：级联、并联与反馈）"
    两个系统的**级联**（串联）是第一个的输出作为第二个的输入，整体记为 $S_2(S_1(x))$；**并联**是两系统输入相同、输出相加，整体为 $S_1(x)+S_2(x)$；**反馈**是把系统 1 的输出送入系统 2，再把系统 2 的输出与外加输入共同作为系统 1 的输入。实际系统常由这些基本连接复合而成，分析时可先求各子系统的性质，再按连接方式合成整体性质。

## 例题

!!! example "例 7.1（能量与功率）"
    判断下列信号属于能量信号、功率信号还是两者都不是，并求 $E_\infty$ 与 $P_\infty$：

    - $x_1(t)=\mathrm{e}^{-2t}u(t)$；
    - $x_2[n]=(1/2)^n u[n]$；
    - $x_3(t)=\mathrm{e}^{\mathrm{j}2t}$；
    - $x_4(t)=t$。

??? note "解答"
    （1）$|x_1(t)|^2=\mathrm{e}^{-4t}u(t)$，$E_\infty=\int_0^\infty\mathrm{e}^{-4t}\mathrm{d}t=1/4<\infty$，故为能量信号，$P_\infty=0$。
    （2）$|x_2[n]|^2=(1/4)^n u[n]$，$E_\infty=\sum_{n=0}^\infty(1/4)^n=4/3<\infty$，故为能量信号，$P_\infty=0$。
    （3）$|x_3(t)|^2=1$，$E_\infty$ 发散，而 $P_\infty=\lim_{T\to\infty}\frac{1}{2T}\int_{-T}^{T}1\mathrm{d}t=1$，为功率信号。
    （4）$|x_4(t)|^2=t^2$，$E_\infty$ 与 $P_\infty=\lim_{T\to\infty}\frac{1}{2T}\int_{-T}^{T}t^2\mathrm{d}t=\lim_{T\to\infty}T^2/3$ 均发散，两类都不是。

!!! example "例 7.2（周期判定与基波周期）"
    判断周期性，若是周期信号再求基波周期：

    - $x(t)=2\cos(10t+1)-\sin(4t-1)$；
    - $x[n]=\mathrm{e}^{\mathrm{j}(2\pi/3)n}+\mathrm{e}^{\mathrm{j}(3\pi/4)n}$；
    - $x[n]=\cos(n/6)$；
    - $x[n]=\cos(8\pi n/31)$。

??? note "解答"
    （1）两个分量的角频率为 $10$ 与 $4$，周期分别为 $\pi/5$ 与 $\pi/2$。公共周期 $T$ 须满足 $10T=2\pi m$ 与 $4T=2\pi n$，即 $T=\pi m/5=\pi n/2$，从而 $2m=5n$；最小正整数解为 $m=5,n=2$，故 $T_0=\pi$。
    （2）第一项 $\omega_1=2\pi/3$，$\omega_1/(2\pi)=1/3$，基波周期 $N_1=3$；第二项 $\omega_2=3\pi/4$，$\omega_2/(2\pi)=3/8$，基波周期 $N_2=8$。整个序列的周期是两者的最小公倍数 $\operatorname{lcm}(3,8)=24$，故 $N_0=24$：在 $24$ 点内第一项重复 $8$ 次、第二项重复 $3$ 次。
    （3）$x[n]=\cos(n/6)$ 的 $\omega_0=1/6$，$\omega_0/(2\pi)=1/(12\pi)$ 不是有理数，故不是周期序列。虽然连续信号 $\cos(t/6)$ 是周期的，但采样点永远踩不到其周期 $12\pi$ 的整数倍上。
    （4）$\omega_0=8\pi/31$，$\omega_0/(2\pi)=4/31$，既约分数的分母为 $31$，故 $N_0=31$。对应的连续信号 $\cos(8\pi t/31)$ 周期为 $31/4$；离散序列要等连续信号走完 $4$ 个周期、即 $t=31$ 时才回到同相位的整数样本点。

!!! example "例 7.3（系统性质判别）"
    判断下列系统的记忆性、因果性、稳定性、时不变性与线性：

    - $y(t)=t x(t)$；
    - $y[n]=x[-n]$；
    - $y(t)=\mathrm{e}^{x(t)}$；
    - $y[n]=2x[n]+3$。

??? note "解答"
    逐项对照定义 6.1–6.6：

    （1）$y(t)=t x(t)$：输出只含当前 $x(t)$，无记忆且因果；$a x_1+b x_2\to t(a x_1+b x_2)=a y_1+b y_2$，线性；增益 $t$ 随时刻变化，且 $x_1(t)=\delta(t)$ 时 $y_1\equiv0$，而 $x_2(t)=\delta(t-1)$ 时 $y_2(t)=\delta(t-1)$ 并非 $y_1$ 的时移，故时变；$x(t)=1$ 有界而 $y(t)=t$ 无界，故不稳定。

    （2）$y[n]=x[-n]$：$n<0$ 时用到未来的 $x[-n]$，有记忆且非因果；$|x|\le B$ 时 $|y|\le B$，稳定；输入 $a x_1+b x_2$ 的输出为 $a x_1[-n]+b x_2[-n]=a y_1+b y_2$，线性；输入时移 $n_0$ 后输出为 $x_1[-n-n_0]$，而原输出时移为 $x_1[-n+n_0]$，两者不同，故时变。

    （3）$y(t)=\mathrm{e}^{x(t)}$：只看当前输入，无记忆、因果；$|x|<B$ 时 $\mathrm{e}^{-B}<y<\mathrm{e}^{B}$，稳定；表达式中没有显式时间，输入时移 $\tau$ 得 $\mathrm{e}^{x(t-\tau)}=y(t-\tau)$，时不变；但 $\mathrm{e}^{x_1+x_2}\ne\mathrm{e}^{x_1}+\mathrm{e}^{x_2}$，且零输入给出 $1\ne0$，非线性。

    （4）$y[n]=2x[n]+3$：无记忆、因果、稳定、时不变；但 $x[n]=0$ 时 $y[n]=3\ne0$，不符合线性系统的零输入零输出，且 $y(x_1+x_2)=2x_1+2x_2+3$ 与 $y_1+y_2=2x_1+2x_2+6$ 不等，非线性。它是“线性系统 $2x$ 加常量 $3$”的增量线性系统，两个输入响应的差仍等于 $2$ 倍输入之差。

## 习题

1. 求下列信号的 $E_\infty$ 与 $P_\infty$，并判断属于能量信号、功率信号还是两者都不是：(a) $x(t)=\mathrm{e}^{-t}u(t)$；(b) $x[n]=u[n]$；(c) $x(t)=\cos t$。

2. 利用单位冲激的性质化简或计算：(a) $(t^2+2t+1)\delta(t-1)$；(b) $\int_{-\infty}^{\infty}\mathrm{e}^{-2t}\delta(t-1)\mathrm{d}t$；(c) $x(t)=u(t)-2u(t-1)+u(t-2)$ 的广义导数；(d) $\int_{-\infty}^{t}\delta(\tau-2)\mathrm{d}\tau$。

3. 判断下列系统的记忆性、因果性、稳定性、时不变性与线性：(a) $y[n]=x[n]\mathrm{e}^{\mathrm{j}n}$；(b) $y(t)=\int_{-\infty}^{t}x(\tau)\mathrm{d}\tau$；(c) $y[n]=x[n]x[n-1]$。

??? note "习题答案"
    **1.** (a) $E_\infty=\int_0^\infty\mathrm{e}^{-2t}\mathrm{d}t=1/2<\infty$，$P_\infty=0$，是能量信号；(b) $E_\infty=\sum_{n=0}^\infty1=\infty$，$P_\infty=\lim_{N\to\infty}(N+1)/(2N+1)=1/2$，是功率信号；(c) $P_\infty=\lim_{T\to\infty}(1/2T)\int_{-T}^{T}\cos^2t\,\mathrm{d}t=1/2$，$E_\infty=\infty$，是功率信号。

    **2.** (a) 在 $t=1$ 取因子值：$(1+2+1)\delta(t-1)=4\delta(t-1)$；(b) 冲激位于 $t=1$，值为 $\mathrm{e}^{-2}$；(c) 三个跃变分别为 $+1,-2,+1$，故 $\dot x=\delta(t)-2\delta(t-1)+\delta(t-2)$；(d) 积分从 $-\infty$ 累加到 $t$，冲激位于 $\tau=2$，故结果为 $u(t-2)$。

    **3.** (a) 无记忆、因果、稳定（$|y|=|x|$）、线性；输入时移 $n_0$ 得 $y_2[n]=x_1[n-n_0]\mathrm{e}^{\mathrm{j}n}$，而 $y_1[n-n_0]=x_1[n-n_0]\mathrm{e}^{\mathrm{j}(n-n_0)}$，二者不等，故时变。(b) 有记忆、因果、线性、时不变；但输入 $x(t)=u(t)$ 时 $y(t)=t u(t)$ 无界，故不稳定。(c) 有记忆（用到 $x[n-1]$）、因果、时不变；但乘积不满足叠加性，非线性；$|x|\le B$ 时 $|y|\le B^2$，稳定。

## 相关页面

- [LTI 系统与卷积](lti-convolution.md)：把本页的冲激与阶跃作为系统的基本单元，建立卷积和与卷积积分。
- [周期信号的傅里叶级数](fourier-series.md)：连续与离散周期信号的正弦与复指数展开。
- [采样与重建](sampling.md)：从连续到离散的采样定理与混叠。
- [拉普拉斯变换](laplace.md)、[z 变换](z-transform.md)：复频率上的系统函数与稳定性。
- [动态电路的 s 域分析](../circuits/s-domain.md)、[正弦稳态与相量法](../circuits/ac-phasors.md)：电路中的时域与频域分析。
- [系统函数与频率响应](../../electronics/analog/system-functions.md)：系统性质的电路实现。
- [复变函数](../../math/math-physics/complex.md)：复指数、极坐标与欧拉公式。
