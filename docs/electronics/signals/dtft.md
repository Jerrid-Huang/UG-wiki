# 离散时间傅里叶变换

离散时间复指数 $\mathrm{e}^{\mathrm{j}\omega n}$ 中 $\omega$ 与 $\omega+2\pi$ 给出同一序列，离散时间信号的频谱因此以 $2\pi$ 为周期。本页由周期延拓的极限导出离散时间傅里叶变换（discrete-time Fourier transform，DTFT），给出收敛条件、基本变换对与性质，讨论卷积（convolution）、相乘和周期序列，最后由差分方程得到离散时间频率响应（frequency response）。连续时间情形与采样见相邻页面。

!!! tip "前置与后续"
    前置：[周期信号的傅里叶级数](fourier-series.md) 中的离散时间傅里叶级数，[LTI 系统与卷积](lti-convolution.md) 中的卷积和。后续：[采样与重建](sampling.md)、[z 变换](z-transform.md)。

## 1. 从周期延拓导出 DTFT

设 $x[n]$ 仅在有限区间内非零，取 $N$ 大于其支撑长度并以 $N$ 为周期延拓为 $\tilde x[n]$，则其离散时间傅里叶级数只有 $N$ 个独立系数。当 $N\to\infty$ 时，谱线间隔 $2\pi/N\to0$，有限和过渡为积分。下文 $\sum_{n=(N)}$ 表示在一个周期上的求和。

!!! abstract "定义 1.1（离散时间傅里叶变换对）"
    对序列 $x[n]$，定义**离散时间傅里叶变换**与**反变换**

    $$X(\mathrm{e}^{\mathrm{j}\omega})=\sum_{n=-\infty}^{\infty}x[n]\mathrm{e}^{-\mathrm{j}\omega n},\qquad x[n]=\frac{1}{2\pi}\int_{2\pi}X(\mathrm{e}^{\mathrm{j}\omega})\mathrm{e}^{\mathrm{j}\omega n}\,\mathrm{d}\omega,$$

    其中 $\omega$ 以 $\mathrm{rad}$ 计，前式为分析式、后式为综合式，积分可在任意长度为 $2\pi$ 的区间上进行；记 $x[n]\leftrightarrow X(\mathrm{e}^{\mathrm{j}\omega})$，$X(\mathrm{e}^{\mathrm{j}\omega})$ 称频谱。

??? note "推导"
    **要证**：周期延拓的离散时间傅里叶级数在 $N\to\infty$ 时过渡为定义 1.1 的一对公式。

    **已知**：$\tilde x[n]=\sum_{k=(N)}a_k\mathrm{e}^{\mathrm{j}k(2\pi/N)n}$，$a_k=\frac1N\sum_{n=(N)}\tilde x[n]\mathrm{e}^{-\mathrm{j}k(2\pi/N)n}$；$x[n]$ 有限支撑，一个周期内 $\tilde x[n]=x[n]$。

    **第一步（扩展求和区间）**：有限支撑使 $a_k=\frac1N\sum_nx[n]\mathrm{e}^{-\mathrm{j}k(2\pi/N)n}=\frac1NX(\mathrm{e}^{\mathrm{j}k2\pi/N})$。

    **第二步（取极限）**：代回综合式得 $\tilde x[n]=\frac1{2\pi}\sum_kX(\mathrm{e}^{\mathrm{j}k2\pi/N})\mathrm{e}^{\mathrm{j}k(2\pi/N)n}\frac{2\pi}{N}$；$N\to\infty$ 时右端为 $\frac1{2\pi}\int_{2\pi}X(\mathrm{e}^{\mathrm{j}\omega})\mathrm{e}^{\mathrm{j}\omega n}\,\mathrm{d}\omega$ 的黎曼和，且 $\tilde x[n]\to x[n]$。

    **结论**：得定义 1.1 的一对公式。$\square$

!!! abstract "定理 1.1（频谱的 $2\pi$ 周期性）"
    若 $x[n]\leftrightarrow X(\mathrm{e}^{\mathrm{j}\omega})$，则 $X(\mathrm{e}^{\mathrm{j}(\omega+2\pi)})=X(\mathrm{e}^{\mathrm{j}\omega})$。

??? note "证明"
    **要证**：$X(\mathrm{e}^{\mathrm{j}(\omega+2\pi)})=X(\mathrm{e}^{\mathrm{j}\omega})$。

    **已知**：$X(\mathrm{e}^{\mathrm{j}\omega})=\sum_nx[n]\mathrm{e}^{-\mathrm{j}\omega n}$ 收敛，且 $\mathrm{e}^{-\mathrm{j}2\pi n}=1$ 对每个整数 $n$ 成立。

    **第一步（代入）**：$X(\mathrm{e}^{\mathrm{j}(\omega+2\pi)})=\sum_nx[n]\mathrm{e}^{-\mathrm{j}\omega n}\mathrm{e}^{-\mathrm{j}2\pi n}$。

    **第二步（逐项比较）**：由 $\mathrm{e}^{-\mathrm{j}2\pi n}=1$ 得右端等于 $X(\mathrm{e}^{\mathrm{j}\omega})$；收敛性保证比较合法。

    **结论**：频谱以 $2\pi$ 为周期，故只需在一个长度为 $2\pi$ 的区间上指定。$\square$

## 2. 收敛条件与基本变换对

分析式是无穷级数，收敛性取决于 $x[n]$ 的绝对值或能量是否可和；先明确这两类条件，再汇总本页反复使用的变换对。

!!! abstract "定义 2.1（绝对可和与平方可和）"
    序列 $x[n]$ 称**绝对可和**，若 $\sum_{n=-\infty}^{\infty}|x[n]|<\infty$；称**平方可和**，若 $\sum_{n=-\infty}^{\infty}|x[n]|^2<\infty$。

!!! abstract "定理 2.1（DTFT 的存在性与收敛）"
    若 $x[n]$ 绝对可和，则 $X(\mathrm{e}^{\mathrm{j}\omega})$ 对所有 $\omega$ 绝对收敛、一致收敛，并关于 $\omega$ 连续。若 $x[n]$ 平方可和，则截断和 $X_N(\mathrm{e}^{\mathrm{j}\omega})=\sum_{|n|\le N}x[n]\mathrm{e}^{-\mathrm{j}\omega n}$ 按均方收敛到平方可积函数，定义 1.1 的级数按该意义理解。

??? note "证明"
    **要证**：绝对可和给出一致收敛与连续性，平方可和给出均方收敛。

    **已知**：$\sum_n|x[n]|<\infty$ 或 $\sum_n|x[n]|^2<\infty$；$|\mathrm{e}^{-\mathrm{j}\omega n}|=1$。

    **第一步（一致收敛与连续）**：绝对可和时 $|X(\mathrm{e}^{\mathrm{j}\omega})|\le\sum_n|x[n]|<\infty$，且 $\sum_{|n|>N}|x[n]\mathrm{e}^{-\mathrm{j}\omega n}|\le\sum_{|n|>N}|x[n]|\to0$ 与 $\omega$ 无关；每项连续，故和连续。

    **第二步（均方收敛）**：由复指数在长度 $2\pi$ 区间上的正交性，$\frac1{2\pi}\int_{2\pi}|X_N-X_M|^2\,\mathrm{d}\omega=\sum_{M<|n|\le N}|x[n]|^2\to0$，故 $X_N$ 为均方柯西列，收敛到平方可积函数。

    **结论**：两类条件分别保证一致收敛与均方收敛。$\square$

常用变换对如下；频谱只在一个长度为 $2\pi$ 的区间内列出。其中 $a$ 是满足 $\lvert a\rvert<1$ 的实数，$u[n]$ 为单位阶跃，$n_0$ 为整数，$N_1\ge0$ 为整数，$0<\omega_c<\pi$。

!!! abstract "常用 DTFT 变换对"
    | 序列 $x[n]$ | 变换 $X(\mathrm{e}^{\mathrm{j}\omega})$ | 条件 |
    | :--- | :--- | :--- |
    | $\delta[n]$ | $1$ |  |
    | $\delta[n-n_0]$ | $\mathrm{e}^{-\mathrm{j}\omega n_0}$ |  |
    | $a^nu[n]$ | $\frac{1}{1-a\mathrm{e}^{-\mathrm{j}\omega}}$ | $\lvert a\rvert<1$ |
    | $a^{\lvert n\rvert}$ | $\frac{1-a^2}{1-2a\cos\omega+a^2}$ | $\lvert a\rvert<1$ |
    | $1,\ \lvert n\rvert\le N_1$ | $\frac{\sin[\omega(N_1+1/2)]}{\sin(\omega/2)}$ | $N_1\ge0$ |
    | $\frac{\sin(\omega_c n)}{\pi n}$ | $1$（$\lvert\omega\rvert<\omega_c$），否则 $0$ | $0<\omega_c<\pi$ |

    矩形脉冲的变换在 $\omega=2\pi k$ 处按连续延拓取值；理想低通对应的序列无限长且非因果，说明理想选频须以非因果响应为代价。表中 $\frac{\sin(\omega_cn)}{\pi n}$ 在 $n=0$ 取 $\omega_c/\pi$。

## 3. 性质

时移、差分、共轭与调制在频域都留下简单痕迹；这些关系既用于查表求变换，也是分析线性时不变（LTI）系统的基础。以下各条在相应变换存在时成立。

!!! abstract "DTFT 的常用性质"
    设 $x[n]\leftrightarrow X(\mathrm{e}^{\mathrm{j}\omega})$、$x_1[n]\leftrightarrow X_1(\mathrm{e}^{\mathrm{j}\omega})$、$x_2[n]\leftrightarrow X_2(\mathrm{e}^{\mathrm{j}\omega})$，$a,b$ 为常数，$n_0$ 为整数，$\omega_0$ 为实数，上标 $*$ 表示复共轭。则
    - 线性：$ax_1[n]+bx_2[n]\leftrightarrow aX_1(\mathrm{e}^{\mathrm{j}\omega})+bX_2(\mathrm{e}^{\mathrm{j}\omega})$；
    - 时移与频移：$x[n-n_0]\leftrightarrow\mathrm{e}^{-\mathrm{j}\omega n_0}X(\mathrm{e}^{\mathrm{j}\omega})$，$\mathrm{e}^{\mathrm{j}\omega_0n}x[n]\leftrightarrow X(\mathrm{e}^{\mathrm{j}(\omega-\omega_0)})$；
    - 共轭：$x^*[n]\leftrightarrow X^*(\mathrm{e}^{-\mathrm{j}\omega})$，实序列满足 $X(\mathrm{e}^{-\mathrm{j}\omega})=X^*(\mathrm{e}^{\mathrm{j}\omega})$；
    - 时间反转：$x[-n]\leftrightarrow X(\mathrm{e}^{-\mathrm{j}\omega})$；
    - 差分：$x[n]-x[n-1]\leftrightarrow(1-\mathrm{e}^{-\mathrm{j}\omega})X(\mathrm{e}^{\mathrm{j}\omega})$；
    - 频域微分：$nx[n]\leftrightarrow\mathrm{j}\frac{\mathrm{d}}{\mathrm{d}\omega}X(\mathrm{e}^{\mathrm{j}\omega})$；
    - 帕斯瓦尔：若 $x$ 平方可和，则 $\sum_n|x[n]|^2=\frac{1}{2\pi}\int_{2\pi}|X(\mathrm{e}^{\mathrm{j}\omega})|^2\,\mathrm{d}\omega$。

离散时间尺度变换与连续情形不同：令 $x_{(k)}[n]=x[n/k]$（仅当 $k\mid n$ 时非零，$k$ 为正整数），则 $x_{(k)}[n]\leftrightarrow X(\mathrm{e}^{\mathrm{j}k\omega})$，即插零把频谱压缩到以 $2\pi/k$ 为周期；$x[2n]$ 只取偶数样本，与插零不同。

## 4. 卷积与相乘

LTI 系统的输出是卷积和，DTFT 把卷积和化为乘法；时域相乘（调制）对应频域的周期卷积。本节假定相关序列绝对可和，以保证变换存在。

!!! abstract "定理 4.1（卷积性质）"
    设 $y[n]=x[n]*h[n]=\sum_{k=-\infty}^{\infty}x[k]h[n-k]$，$x,h$ 绝对可和。则

    $$Y(\mathrm{e}^{\mathrm{j}\omega})=X(\mathrm{e}^{\mathrm{j}\omega})H(\mathrm{e}^{\mathrm{j}\omega}).$$

    对 LTI 系统，$H(\mathrm{e}^{\mathrm{j}\omega})$ 是单位脉冲响应（unit impulse response）$h[n]$ 的 DTFT，称**频率响应**。

??? note "推导"
    **要证**：$Y(\mathrm{e}^{\mathrm{j}\omega})=X(\mathrm{e}^{\mathrm{j}\omega})H(\mathrm{e}^{\mathrm{j}\omega})$。

    **已知**：$y[n]=\sum_kx[k]h[n-k]$；$x,h$ 绝对可和，故二重级数可交换次序。

    **第一步（代入与换元）**：$Y=\sum_n\sum_kx[k]h[n-k]\mathrm{e}^{-\mathrm{j}\omega n}$，令 $m=n-k$ 并交换求和得 $\sum_kx[k]\mathrm{e}^{-\mathrm{j}\omega k}\sum_mh[m]\mathrm{e}^{-\mathrm{j}\omega m}$。

    **第二步（识别）**：两个因子分别为 $X(\mathrm{e}^{\mathrm{j}\omega})$ 与 $H(\mathrm{e}^{\mathrm{j}\omega})$。

    **结论**：卷积化为乘法。$\square$

!!! abstract "定理 4.2（相乘性质）"
    设 $y[n]=x_1[n]x_2[n]$，$x_1,x_2$ 绝对可和。则

    $$Y(\mathrm{e}^{\mathrm{j}\omega})=\frac{1}{2\pi}\int_{2\pi}X_1(\mathrm{e}^{\mathrm{j}\theta})X_2(\mathrm{e}^{\mathrm{j}(\omega-\theta)})\,\mathrm{d}\theta,$$

    右端称频谱的**周期卷积**（periodic convolution），积分可在任意长度为 $2\pi$ 的区间上进行。

??? note "推导"
    **要证**：乘积 $x_1[n]x_2[n]$ 的 DTFT 等于上述周期卷积。

    **已知**：$x_1[n]=\frac1{2\pi}\int_{2\pi}X_1(\mathrm{e}^{\mathrm{j}\theta})\mathrm{e}^{\mathrm{j}\theta n}\,\mathrm{d}\theta$；绝对可和保证求和与积分可交换。

    **第一步（代入并交换）**：$Y=\sum_nx_1[n]x_2[n]\mathrm{e}^{-\mathrm{j}\omega n}=\frac1{2\pi}\int_{2\pi}X_1(\mathrm{e}^{\mathrm{j}\theta})\left[\sum_nx_2[n]\mathrm{e}^{-\mathrm{j}(\omega-\theta)n}\right]\mathrm{d}\theta$。

    **第二步（识别）**：方括号内为 $X_2(\mathrm{e}^{\mathrm{j}(\omega-\theta)})$。

    **结论**：时域相乘对应频域周期卷积，因子 $1/(2\pi)$ 来自反变换。$\square$

## 5. 周期序列与频率冲激

非零周期序列不绝对可和，不能直接代入定义 1.1 的分析式；把它写成离散时间傅里叶级数并用频率冲激表示，即可纳入同一框架。这里 $\delta(\omega)$ 是频率域冲激，按面积在积分下使用。

!!! abstract "定理 5.1（周期序列的 DTFT）"
    设 $x[n]$ 以 $N$ 为周期，其离散时间傅里叶级数系数为

    $$a_k=\frac1N\sum_{n=(N)}x[n]\mathrm{e}^{-\mathrm{j}k(2\pi/N)n}$$

    （$a_k$ 以 $N$ 为周期）。则

    $$X(\mathrm{e}^{\mathrm{j}\omega})=\sum_{k=-\infty}^{\infty}2\pi a_k\,\delta\left(\omega-\frac{2\pi k}{N}\right).$$

??? note "推导"
    **要证**：周期序列的 DTFT 是面积 $2\pi a_k$、位于 $\omega=2\pi k/N$ 的冲激串。

    **已知**：$x[n]=\sum_{k=(N)}a_k\mathrm{e}^{\mathrm{j}k(2\pi/N)n}$；DTFT 的线性；定义 1.1 的综合式。

    **第一步（单个复指数）**：取 $\omega_0=2\pi k/N$，把 $\sum_l2\pi\delta(\omega-\omega_0-2\pi l)$ 代入综合式，任一长度为 $2\pi$ 的区间恰含一个冲激，贡献 $\mathrm{e}^{\mathrm{j}\omega_0n}$，故 $\mathrm{e}^{\mathrm{j}\omega_0n}$ 对应此冲激串。

    **第二步（叠加与重新编号）**：对级数逐项使用第一步，得 $\sum_{k=(N)}2\pi a_k\sum_l\delta\left(\omega-\frac{2\pi k}{N}-2\pi l\right)$；按 $m=k+lN$ 重新编号并用 $a_{k+N}=a_k$，得 $\sum_m2\pi a_m\delta\left(\omega-\frac{2\pi m}{N}\right)$。

    **结论**：周期序列的 DTFT 是冲激串，面积由傅里叶级数系数给出。$\square$

特别地，对任意实数 $\omega_0$，$\mathrm{e}^{\mathrm{j}\omega_0n}\leftrightarrow\sum_l2\pi\delta(\omega-\omega_0-2\pi l)$，$\cos(\omega_0n)\leftrightarrow\pi\sum_l[\delta(\omega-\omega_0-2\pi l)+\delta(\omega+\omega_0-2\pi l)]$。$\mathrm{e}^{\mathrm{j}\omega_0n}$ 未必是周期序列：只有当 $\omega_0/(2\pi)$ 为有理数时它才以某个有限 $N$ 重复；作为广义函数，其 DTFT 仍是上述冲激串。周期冲激串 $\sum_m\delta[n-mN]$ 的系数 $a_k=1/N$，故其变换为 $\frac{2\pi}{N}\sum_k\delta(\omega-2\pi k/N)$。

## 6. 差分方程与离散时间频率响应

离散系统的差分方程在频域给出 $\mathrm{e}^{-\mathrm{j}\omega}$ 的有理函数；由 $H(\mathrm{e}^{\mathrm{j}\omega})$ 可直接读出滤波特性。LTI 系统的稳定性等价于 $h[n]$ 绝对可和。

!!! abstract "定理 6.1（差分方程的频率响应）"
    设初始松弛的因果 LTI 系统满足 $\sum_{k=0}^{N}p_ky[n-k]=\sum_{k=0}^{M}q_kx[n-k]$（$N,M$ 为非负整数，$p_k,q_k$ 为常数，$p_0\ne0$）且稳定。则

    $$H(\mathrm{e}^{\mathrm{j}\omega})=\frac{Y(\mathrm{e}^{\mathrm{j}\omega})}{X(\mathrm{e}^{\mathrm{j}\omega})}=\frac{\sum_{k=0}^{M}q_k\mathrm{e}^{-\mathrm{j}k\omega}}{\sum_{k=0}^{N}p_k\mathrm{e}^{-\mathrm{j}k\omega}}.$$

??? note "推导"
    **要证**：差分方程给出上述有理频率响应。

    **已知**：差分方程；DTFT 的线性与时移性质；初始松弛下系统为 LTI，稳定保证 $H$ 存在。

    **第一步（取变换）**：$y[n-k]\leftrightarrow\mathrm{e}^{-\mathrm{j}k\omega}Y(\mathrm{e}^{\mathrm{j}\omega})$，$x[n-k]\leftrightarrow\mathrm{e}^{-\mathrm{j}k\omega}X(\mathrm{e}^{\mathrm{j}\omega})$。

    **第二步（求解）**：两边取 DTFT 得 $Y\sum_kp_k\mathrm{e}^{-\mathrm{j}k\omega}=X\sum_kq_k\mathrm{e}^{-\mathrm{j}k\omega}$，由定理 4.1 的关系 $Y=XH$ 解出 $H$。

    **结论**：频率响应是 $\mathrm{e}^{-\mathrm{j}\omega}$ 的有理函数。$\square$

一阶因果系统（$a$ 为实常数）$y[n]-ay[n-1]=x[n]$ 在 $|a|<1$ 时稳定，$H(\mathrm{e}^{\mathrm{j}\omega})=\frac{1}{1-a\mathrm{e}^{-\mathrm{j}\omega}}$、$h[n]=a^nu[n]$；$a>0$ 时低频增益大（低通型），$a<0$ 时 $\omega=\pi$ 附近增益大（高通型），$|a|\ge1$ 时因果系统不稳定。

!!! abstract "定义 6.1（群时延）"
    对稳定 LTI 系统写 $H(\mathrm{e}^{\mathrm{j}\omega})=|H(\mathrm{e}^{\mathrm{j}\omega})|\mathrm{e}^{\mathrm{j}\phi(\omega)}$（$\phi$ 取连续分支），定义**群时延**（group delay）

    $$\tau(\omega)=-\frac{\mathrm{d}\phi(\omega)}{\mathrm{d}\omega},$$

    单位为样本。$\phi(\omega)=-\omega n_0$ 时所有频率延时 $n_0$；非线性相位使群时延随频率变化，各频率分量的延时不同。

## 例题

!!! example "例 7.1（几何序列的 DTFT 与频域微分）"
    设 $x[n]=a^nu[n]$，$|a|<1$。求 $X(\mathrm{e}^{\mathrm{j}\omega})$ 与 $na^nu[n]$ 的 DTFT。

??? note "解答"
    **求解**：由定义与几何级数求和，

    $$X(\mathrm{e}^{\mathrm{j}\omega})=\sum_{n=0}^{\infty}(a\mathrm{e}^{-\mathrm{j}\omega})^n=\frac{1}{1-a\mathrm{e}^{-\mathrm{j}\omega}}.$$

    对 $\omega$ 求导得 $\frac{\mathrm{d}X}{\mathrm{d}\omega}=\frac{-\mathrm{j}a\mathrm{e}^{-\mathrm{j}\omega}}{(1-a\mathrm{e}^{-\mathrm{j}\omega})^2}$，由频域微分性质，$\mathrm{j}\frac{\mathrm{d}X}{\mathrm{d}\omega}=\frac{a\mathrm{e}^{-\mathrm{j}\omega}}{(1-a\mathrm{e}^{-\mathrm{j}\omega})^2}$ 即 $na^nu[n]$ 的 DTFT。$\square$

!!! example "例 7.2（由差分方程求频率响应与脉冲响应）"
    初始松弛的因果系统满足 $y[n]-\frac34y[n-1]+\frac18y[n-2]=2x[n]$。求 $H(\mathrm{e}^{\mathrm{j}\omega})$ 与 $h[n]$。

??? note "解答"
    **求解**：由定理 6.1，部分分式展开得

    $$H(\mathrm{e}^{\mathrm{j}\omega})=\frac{2}{(1-\frac12\mathrm{e}^{-\mathrm{j}\omega})(1-\frac14\mathrm{e}^{-\mathrm{j}\omega})}=\frac{4}{1-\frac12\mathrm{e}^{-\mathrm{j}\omega}}-\frac{2}{1-\frac14\mathrm{e}^{-\mathrm{j}\omega}}.$$

    逐项反变换得 $h[n]=\left[4(1/2)^n-2(1/4)^n\right]u[n]$。代回 $n=0$ 得 $h[0]=2$，与差分方程在初始松弛下的 $y[0]=2x[0]$ 一致。$\square$

## 习题

1. 设 $x[n]$ 绝对可和。判断：若 $X(\mathrm{e}^{\mathrm{j}\omega})=X(\mathrm{e}^{\mathrm{j}2\omega})$ 对一切 $\omega$ 成立，是否必有 $x[n]=0$（$n\ne0$）？说明理由。
2. 初始松弛的因果系统 $y[n]-\frac12y[n-1]=x[n]$，输入 $x[n]=\cos(\frac{\pi n}{2})$，求稳态输出。

??? note "习题答案"
    **1.** 是。把两边按 $\mathrm{e}^{-\mathrm{j}k\omega}$ 展开并比较系数：奇数下标为零，偶数下标满足 $x[2m]=x[m]$。反复使用可得 $x[n]=0$（$n\ne0$），只余常数项 $x[0]$。

    **2.** 因 $|1/2|<1$，系统稳定，$H(\mathrm{e}^{\mathrm{j}\omega})=\frac{1}{1-\frac12\mathrm{e}^{-\mathrm{j}\omega}}$。在 $\omega=\frac{\pi}{2}$ 处 $H=\frac{1}{1+\mathrm{j}/2}$，故 $|H|=\frac{2}{\sqrt5}$、$\angle H=-\arctan\frac12$，稳态输出 $y[n]=\frac{2}{\sqrt5}\cos(\frac{\pi n}{2}-\arctan\frac12)$。

## 相关页面

- 同模块：[信号与系统基本概念](basic-concepts.md)、[LTI 系统与卷积](lti-convolution.md)、[周期信号的傅里叶级数](fourier-series.md)、[连续时间傅里叶变换](ctft.md)、[采样与重建](sampling.md)、[z 变换](z-transform.md)、[拉普拉斯变换](laplace.md)：本页的时域先修、连续时间对照与频域后续。
- 数学工具：[复数与平面点集](../../math/math-physics/complex.md)、[积分变换方法与 Green 函数](../../math/math-physics/integral-transform.md)、[连续性与收敛性](../../math/analysis/continuity-convergence.md)：复指数、积分变换与收敛性背景。
- 应用与算法：[多项式与快速傅里叶变换](../../cs/algo/fft.md)、[系统函数与频率响应](../analog/system-functions.md)、[动态电路的 s 域分析](../circuits/s-domain.md)：频谱的快速计算与电路、模拟系统中的频率响应。
