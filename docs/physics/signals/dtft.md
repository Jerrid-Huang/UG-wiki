# 离散时间傅里叶变换

离散时间信号的频率轴是周期的：$\omega$ 与 $\omega+2\pi$ 对应同一个复指数 $e^{j\omega n}$，因此频谱必然以 $2\pi$ 为周期。这一约束使 DTFT 与连续时间傅里叶变换共享线性、时移、卷积等大部分性质，又让周期信号的频谱表示成周期冲激串。本页由周期延拓的极限导出 DTFT，讨论收敛、基本变换对与运算性质，最后落到周期信号、对偶性以及差分方程系统的频率响应。

!!! tip "前置与后续"
    前置：[周期信号的傅里叶级数](fourier-series.md)、[LTI 系统与卷积](lti-convolution.md)、[连续时间傅里叶变换](ctft.md)。后续：[采样与重建](sampling.md)、[z 变换](z-transform.md)、[拉普拉斯变换](laplace.md)；快速算法见[多项式与快速傅里叶变换](../../algo/fft.md)。

## 1. 从周期极限导出 DTFT

设 $x[n]$ 只在有限区间内非零。把它以 $N$ 为周期延拓成 $\tilde x[n]$，则 $\tilde x[n]$ 的离散时间傅里叶级数只有 $N$ 项，系数 $a_k$ 也是周期的；当 $N\to\infty$ 时，在任意固定 $n$ 上有 $\tilde x[n]\to x[n]$，而谱线间隔 $\omega_0=2\pi/N\to0$，有限项和过渡为积分。这正是把离散谱“加密”成连续谱的过程。

!!! abstract "定义 1.1（离散时间傅里叶变换）"
    对满足收敛条件的序列 $x[n]$，其**离散时间傅里叶变换**（DTFT）与**反变换**定义为

    $$X(e^{j\omega})=\sum_{n=-\infty}^{\infty}x[n]e^{-j\omega n},\qquad x[n]=\frac{1}{2\pi}\int_{2\pi}X(e^{j\omega})e^{j\omega n}\,\mathrm{d}\omega,$$

    其中积分区间是任意长度为 $2\pi$ 的区间。$X(e^{j\omega})$ 称为频谱，$x[n]\leftrightarrow X(e^{j\omega})$ 表示一对变换。

??? note "推导"
    **要证**：周期延拓的傅里叶级数在 $N\to\infty$ 时过渡为上述分析公式与综合公式。

    **已知**：(1) $\tilde x[n]=\sum_{k=(N)}a_ke^{jk(2\pi/N)n}$，$a_k=\frac1N\sum_{n=(N)}\tilde x[n]e^{-jk(2\pi/N)n}$；(2) $x[n]$ 有限支撑，一个周期内 $\tilde x[n]=x[n]$；(3) $\omega_0=2\pi/N$。

    **第一步**：把 $a_k$ 的求和区间扩到全整数轴。有限支撑使区间外的项为零，故 $a_k=\frac1N\sum_n x[n]e^{-jk\omega_0n}=\frac1N X(e^{jk\omega_0})$。

    **第二步**：把 $a_k$ 代回综合公式：$\tilde x[n]=\frac1{2\pi}\sum_k X(e^{jk\omega_0})e^{jk\omega_0n}\omega_0$。当 $N\to\infty$ 时 $\omega_0\to0$，右端是函数 $X(e^{j\omega})e^{j\omega n}$ 在长度为 $2\pi$ 的区间上的和式，趋于该积分；同时 $\tilde x[n]\to x[n]$。

    **结论**：得到定义 1.1 中的一对公式。$\square$

!!! abstract "定理 1.1（频谱的周期性）"
    若 $X(e^{j\omega})$ 是 $x[n]$ 的 DTFT，则 $X(e^{j(\omega+2\pi)})=X(e^{j\omega})$；因此综合公式只需在任一长度为 $2\pi$ 的区间上积分。

??? note "证明"
    **要证**：$X(e^{j(\omega+2\pi)})=X(e^{j\omega})$ 对一切 $\omega$ 成立。

    **已知**：(1) 定义 $X(e^{j\omega})=\sum_n x[n]e^{-j\omega n}$ 且级数收敛；(2) $e^{-j2\pi n}=1$ 对每个整数 $n$ 成立。

    **第一步**：把 $\omega+2\pi$ 代入分析公式，逐项提因子 $e^{-j2\pi n}$。

    **第二步**：由 (2) 得 $e^{-j(\omega+2\pi)n}=e^{-j\omega n}$，逐项相等；收敛性保证两边级数可比较。

    **结论**：$X$ 以 $2\pi$ 为周期；$X(e^{j\omega})e^{j\omega n}$ 也以 $2\pi$ 为周期，故反变换可在任意 $2\pi$ 区间积分。$\square$

频谱在 $\omega=0$（及其 $2\pi$ 整数倍）附近的集中对应慢变化序列，在 $\omega=\pm\pi$（及其奇倍）附近对应每步变号的快变化成分，分析时只需观察一个 $2\pi$ 区间。

## 2. 收敛与基本变换对

傅里叶级数的表示是有限和，而 DTFT 的分析公式是无穷级数，必须先说明它何时收敛。最常用的两类条件是绝对可和与平方可和。

!!! abstract "定义 2.1（绝对可和与平方可和）"
    序列 $x[n]$ 称为**绝对可和**，若 $\sum_{n=-\infty}^{\infty}|x[n]|<\infty$；称为**平方可和**（有限能量），若 $\sum_{n=-\infty}^{\infty}|x[n]|^2<\infty$。

!!! abstract "定理 2.1（DTFT 的存在性）"
    若 $x[n]$ 绝对可和，则 $X(e^{j\omega})$ 对所有 $\omega$ 一致收敛且连续；若 $x[n]$ 平方可和，则分析公式在均方意义下收敛。反变换只涉及有限区间，不存在收敛问题。

??? note "证明"
    **要证**：绝对可和序列的 DTFT 一致收敛且连续；平方可和序列的 DTFT 均方收敛。

    **已知**：(1) $\sum_n|x[n]|<\infty$ 或 $\sum_n|x[n]|^2<\infty$；(2) $|e^{-j\omega n}|=1$。

    **第一步**：绝对可和时，由三角不等式 $|X(e^{j\omega})|\le\sum_n|x[n]|<\infty$，故对每个 $\omega$ 绝对收敛。尾项 $\sum_{|n|>N}|x[n]e^{-j\omega n}|\le\sum_{|n|>N}|x[n]|$ 与 $\omega$ 无关且趋于零，故收敛一致。

    **第二步**：每一项 $x[n]e^{-j\omega n}$ 连续，一致收敛的连续函数项级数之和连续。平方可和时，截断和均方误差 $\sum_{|n|>N}|x[n]|^2\to0$，故在 $L^2([-\pi,\pi])$ 中收敛，由帕斯瓦尔恒等式得到 $X$ 的平方可积性。

    **结论**：两类条件下 DTFT 都良定义；收敛方式分别为一致收敛与均方收敛。$\square$

常见变换对汇总如下（设 $|a|<1$、$0<\omega_c<\pi$，变换只在 $|\omega|<\pi$ 的一周期内指定）：

| 序列 $x[n]$ | 变换 $X(e^{j\omega})$ |
| :--- | :--- |
| $\delta[n]$ | $1$ |
| $\delta[n-n_0]$ | $e^{-j\omega n_0}$ |
| $a^n u[n]$ | $\frac{1}{1-ae^{-j\omega}}$ |
| $a^{\lvert n\rvert}$ | $\frac{1-a^2}{1-2a\cos\omega+a^2}$ |
| $1,\ \lvert n\rvert\le N_1$ | $\frac{\sin[\omega(N_1+1/2)]}{\sin(\omega/2)}$ |
| $\frac{\sin\omega_c n}{\pi n}$ | $1,\ \lvert\omega\rvert<\omega_c$ |

双边指数序列的变换是实函数；矩形脉冲的变换是离散时间 $\mathrm{sinc}$ 形式，与连续情形不同，它仍以 $2\pi$ 为周期。

## 3. 运算性质

时域的平移、差分、相乘都会在频域留下痕迹；把这些对应整理出来，可以不做求和就得到许多 DTFT，也能从频率响应读出系统行为。离散与连续的性质大体平行，例外是尺度变换：序列只在整数点有定义，$x[2n]$ 与 $x_{(2)}[n]$ 是两回事。

!!! abstract "定理 3.1（DTFT 的基本性质）"
    设 $x[n]\leftrightarrow X(e^{j\omega})$、$x_1[n]\leftrightarrow X_1(e^{j\omega})$、$x_2[n]\leftrightarrow X_2(e^{j\omega})$，则

    - 线性：$ax_1[n]+bx_2[n]\leftrightarrow aX_1(e^{j\omega})+bX_2(e^{j\omega})$；
    - 时移与频移：$x[n-n_0]\leftrightarrow e^{-j\omega n_0}X(e^{j\omega})$，$e^{j\omega_0 n}x[n]\leftrightarrow X(e^{j(\omega-\omega_0)})$；
    - 共轭：$x^*[n]\leftrightarrow X^*(e^{-j\omega})$；若 $x[n]$ 为实序列，则 $X(e^{j\omega})=X^*(e^{-j\omega})$，模为偶函数、相位为奇函数；
    - 差分：$x[n]-x[n-1]\leftrightarrow(1-e^{-j\omega})X(e^{j\omega})$；
    - 累加：$\sum_{m=-\infty}^{n}x[m]\leftrightarrow\frac{1}{1-e^{-j\omega}}X(e^{j\omega})+\pi X(e^{j0})\sum_{k=-\infty}^{\infty}\delta(\omega-2\pi k)$；
    - 时间反转：$x[-n]\leftrightarrow X(e^{-j\omega})$；
    - 频域微分：$nx[n]\leftrightarrow j\frac{\mathrm{d}}{\mathrm{d}\omega}X(e^{j\omega})$；
    - 帕斯瓦尔：$\sum_{n=-\infty}^{\infty}|x[n]|^2=\frac{1}{2\pi}\int_{2\pi}|X(e^{j\omega})|^2\,\mathrm{d}\omega$。

!!! abstract "定理 3.2（时域扩展）"
    对正整数 $k$，令 $x_{(k)}[n]=x[n/k]$（当 $n$ 为 $k$ 的整数倍）且其余 $n$ 处为零，则 $x_{(k)}[n]\leftrightarrow X(e^{jk\omega})$；时域插入 $k-1$ 个零使频谱压缩为以 $2\pi/k$ 为周期。

??? note "证明"
    **要证**：$X_{(k)}(e^{j\omega})=X(e^{jk\omega})$。

    **已知**：(1) $x_{(k)}[rk]=x[r]$，$n$ 非 $k$ 的整数倍时 $x_{(k)}[n]=0$；(2) DTFT 的定义。

    **第一步**：只保留 $n=rk$ 的项，$X_{(k)}(e^{j\omega})=\sum_r x_{(k)}[rk]e^{-j\omega rk}$。

    **第二步**：代入 $x_{(k)}[rk]=x[r]$ 得 $\sum_r x[r]e^{-j(k\omega)r}=X(e^{jk\omega})$。

    **结论**：时域拉开 $k$ 倍使频谱压缩 $k$ 倍；注意 $x[2n]$ 只取偶数样本，并不是这里的 $x_{(2)}[n]$。$\square$

## 4. 卷积性质与相乘性质

LTI 系统的输出是输入与单位脉冲响应的卷积和；DTFT 最有价值的用途，就是把这个卷积和变成频域乘法。反过来，时域相乘以一个复指数进行调制，会在频域产生周期卷积与频谱搬移。

!!! abstract "定理 4.1（卷积性质）"
    若 $y[n]=x[n]*h[n]=\sum_{k=-\infty}^{\infty}x[k]h[n-k]$ 且各 DTFT 存在，则

    $$Y(e^{j\omega})=X(e^{j\omega})H(e^{j\omega}).$$

    对 LTI 系统，$H(e^{j\omega})$ 是单位脉冲响应 $h[n]$ 的 DTFT，称为**频率响应**；它也是系统对复指数 $e^{j\omega n}$ 的增益。

??? note "证明"
    **要证**：$y[n]=x[n]*h[n]$ 的 DTFT 等于 $X(e^{j\omega})H(e^{j\omega})$。

    **已知**：(1) $y[n]=\sum_k x[k]h[n-k]$；(2) $x,h$ 绝对可和，故二重级数可重排；(3) DTFT 定义。

    **第一步**：把 $y$ 的卷积和代入 $Y(e^{j\omega})=\sum_n y[n]e^{-j\omega n}$，交换求和次序并令 $m=n-k$。

    **第二步**：$Y=\sum_k x[k]e^{-j\omega k}\sum_m h[m]e^{-j\omega m}=X(e^{j\omega})H(e^{j\omega})$。

    **结论**：卷积化为乘法；$h[n]=\delta[n-n_0]$ 给出 $H=e^{-j\omega n_0}$，对应纯延时。$\square$

理想低通滤波器 $H(e^{j\omega})=1$（$|\omega|<\omega_c$）的 $h[n]=\sin(\omega_c n)/(\pi n)$ 无限延伸且非因果，说明理想频率选择性要用非因果的无限长脉冲响应换取。

!!! abstract "定理 4.2（相乘性质）"
    若 $y[n]=x_1[n]x_2[n]$，则

    $$Y(e^{j\omega})=\frac{1}{2\pi}\int_{2\pi}X_1(e^{j\theta})X_2(e^{j(\omega-\theta)})\,\mathrm{d}\theta,$$

    右端是频谱的周期卷积，积分可在任意长度 $2\pi$ 的区间上进行。

??? note "推导"
    **要证**：乘积 $x_1[n]x_2[n]$ 的 DTFT 等于上式定义的周期卷积。

    **已知**：(1) $x_1[n]=\frac{1}{2\pi}\int_{2\pi}X_1(e^{j\theta})e^{j\theta n}\,\mathrm{d}\theta$；(2) 绝对可和保证可交换求和与积分。

    **第一步**：把 $x_1[n]$ 的积分表示代入 $Y(e^{j\omega})=\sum_n x_1[n]x_2[n]e^{-j\omega n}$ 并交换次序，得 $\frac{1}{2\pi}\int X_1(e^{j\theta})\left[\sum_n x_2[n]e^{-j(\omega-\theta)n}\right]\mathrm{d}\theta$。

    **第二步**：方括号内是 $X_2(e^{j(\omega-\theta)})$，于是得到周期卷积公式。

    **结论**：时域相乘对应频域周期卷积。取 $x_2[n]=e^{j\omega_0n}$ 时 $X_2$ 为周期冲激串，结论退化为频移性质。$\square$

作为相乘与频移特例，$(-1)^n=e^{j\pi n}$ 把低通频率响应搬到 $\pi$ 附近，故 $H_{\mathrm{hp}}(e^{j\omega})=H_{\mathrm{lp}}(e^{j(\omega-\pi)})$，$h_{\mathrm{hp}}[n]=(-1)^nh_{\mathrm{lp}}[n]$。

## 5. 周期信号的傅里叶变换与对偶性

周期序列不绝对可和，不能直接代入分析公式；但把它的离散时间傅里叶级数看成基本信号 $e^{j\omega_0n}$ 的线性组合，并把这些基本信号的变换用频域冲激表示，就能把周期信号纳入同一框架。这种表示也揭示了 DTFT 与连续时间傅里叶级数之间的对偶关系。

!!! abstract "定理 5.1（周期序列的 DTFT）"
    设 $x[n]$ 的周期为 $N$，离散时间傅里叶级数系数为 $a_k$（$a_k$ 以 $N$ 为周期）。则

    $$X(e^{j\omega})=\sum_{k=-\infty}^{\infty}2\pi a_k\,\delta\!\left(\omega-\frac{2\pi k}{N}\right).$$

    特别地，$e^{j\omega_0 n}\leftrightarrow\sum_{l=-\infty}^{\infty}2\pi\delta(\omega-\omega_0-2\pi l)$，因此 $\cos\omega_0n\leftrightarrow\pi\sum_l[\delta(\omega-\omega_0-2\pi l)+\delta(\omega+\omega_0-2\pi l)]$。

??? note "推导"
    **要证**：周期序列的频谱是系数 $2\pi a_k$ 在 $\omega=2\pi k/N$ 处的冲激串；特别地 $e^{j\omega_0n}$ 对应间隔 $2\pi$ 的冲激串。

    **已知**：(1) $x[n]=\sum_{k=(N)}a_ke^{jk(2\pi/N)n}$；(2) 线性性；(3) 反变换公式。

    **第一步**：验证 $e^{j\omega_0n}$ 的情形：把 $\sum_l2\pi\delta(\omega-\omega_0-2\pi l)$ 代入综合公式，任一长度为 $2\pi$ 的积分区间恰含一个冲激，贡献 $2\pi e^{j(\omega_0+2\pi l)n}=2\pi e^{j\omega_0n}$，再乘 $1/(2\pi)$ 得 $e^{j\omega_0n}$。

    **第二步**：把级数中每一项用第一步的结果，得 $\sum_{k=(N)}a_k\sum_l2\pi\delta(\omega-2\pi k/N-2\pi l)$；由于 $a_{k+N}=a_k$，同一个 $\omega$ 处的冲激并在一起，正是指标遍及全体整数的 $\sum_k2\pi a_k\delta(\omega-2\pi k/N)$。

    **结论**：周期信号的 DTFT 是冲激串，面积由傅里叶级数系数给出。$\square$

周期冲激串 $\sum_m\delta[n-mN]$ 的系数 $a_k=1/N$，故其变换为 $\frac{2\pi}{N}\sum_k\delta(\omega-2\pi k/N)$；由累加性质，$u[n]\leftrightarrow\frac{1}{1-e^{-j\omega}}+\pi\sum_k\delta(\omega-2\pi k)$。

!!! abstract "定理 5.2（DTFT 与连续时间傅里叶级数的对偶）"
    设 $x[n]$ 绝对可和，$g(t)=\sum_{k=-\infty}^{\infty}x[k]e^{jkt}$ 是其系数为 $x[k]$ 的以 $2\pi$ 为周期的连续时间函数。则在 $-\pi<\omega\le\pi$ 内

    $$X(e^{j\omega})=g(-\omega),$$

    并按 $2\pi$ 周期延拓。即 DTFT 与连续时间傅里叶级数通过“时频互换加时间反转”对应。

??? note "证明"
    **要证**：当 $g(t)=\sum_kx[k]e^{jkt}$ 时，$X(e^{j\omega})=g(-\omega)$。

    **已知**：(1) $g(t)$ 的级数表示；(2) $X(e^{j\omega})=\sum_nx[n]e^{-j\omega n}$；(3) 两个级数均绝对收敛。

    **第一步**：把 $-\omega$ 代入 $g$，得 $g(-\omega)=\sum_kx[k]e^{-jk\omega}$。

    **第二步**：把求和指标 $k$ 改写成 $n$，与 (2) 逐项一致。

    **结论**：$g(-\omega)=X(e^{j\omega})$。此外，离散时间傅里叶级数自身也有对偶：若周期序列的系数为 $a_k$，则把 $a_k$ 看成新序列时，其傅里叶系数为 $\frac1Nx[-n]$。$\square$

## 6. 由差分方程表征的系统与频率响应

连续时间系统的微分方程在频域把 $j\omega$ 的幂乘上；离散时间系统的差分方程则把 $e^{-j\omega}$ 的多项式乘上。利用时移性质，可以直接从差分方程读出频率响应，再通过分母的极点位置判断滤波特性与稳定性，而无需先求卷积和。

!!! abstract "定理 6.1（差分方程系统的频率响应）"
    设初始松弛的因果 LTI 系统满足 $\sum_{k=0}^{N}a_ky[n-k]=\sum_{k=0}^{M}b_kx[n-k]$ 且稳定。则

    $$H(e^{j\omega})=\frac{Y(e^{j\omega})}{X(e^{j\omega})}=\frac{\sum_{k=0}^{M}b_ke^{-jk\omega}}{\sum_{k=0}^{N}a_ke^{-jk\omega}}.$$

??? note "推导"
    **要证**：差分方程给出上式的有理频率响应。

    **已知**：(1) 差分方程；(2) DTFT 的线性与时移性质；(3) 初始松弛使系统 LTI 且稳定，故 $H$ 存在。

    **第一步**：两边取 DTFT，$y[n-k]\leftrightarrow e^{-jk\omega}Y(e^{j\omega})$，$x[n-k]\leftrightarrow e^{-jk\omega}X(e^{j\omega})$。

    **第二步**：提出 $Y$ 与 $X$，得 $Y\sum_ka_ke^{-jk\omega}=X\sum_kb_ke^{-jk\omega}$，再由 $Y=XH$ 取出 $H$。

    **结论**：频率响应是 $e^{-j\omega}$ 的有理函数。$\square$

!!! abstract "定理 6.2（一阶系统）"
    因果系统 $y[n]-ay[n-1]=x[n]$ 在 $|a|<1$ 时稳定，且

    $$H(e^{j\omega})=\frac{1}{1-ae^{-j\omega}},\quad h[n]=a^nu[n],\quad |H(e^{j\omega})|=\frac{1}{\sqrt{1+a^2-2a\cos\omega}},\quad \angle H(e^{j\omega})=-\arctan\frac{a\sin\omega}{1-a\cos\omega}.$$

    $a>0$ 时低频增益最大（低通型），$a<0$ 时 $\omega=\pi$ 附近增益最大（高通型）；$|a|$ 越接近 $1$，峰越尖、脉冲响应衰减越慢，$|a|\ge1$ 时因果系统不稳定。

!!! abstract "定理 6.3（二阶系统）"
    设 $0<r<1$、$0<\theta<\pi$，因果系统 $y[n]-2r\cos\theta\,y[n-1]+r^2y[n-2]=x[n]$ 的频率响应为

    $$H(e^{j\omega})=\frac{1}{1-2r\cos\theta\,e^{-j\omega}+r^2e^{-j2\omega}},\quad h[n]=r^n\frac{\sin[(n+1)\theta]}{\sin\theta}u[n]\quad(\theta\ne0,\pi).$$

    分母的两个极点位于 $re^{\pm j\theta}$；$\theta$ 决定通带峰的位置，$r$ 越接近 $1$ 峰越尖锐、衰减越慢；$\theta=0,\pi$ 时出现重极点，$h[n]=(n+1)(\pm r)^nu[n]$。

!!! abstract "定义 6.1（群时延）"
    对稳定 LTI 系统写 $H(e^{j\omega})=|H(e^{j\omega})|e^{j\phi(\omega)}$（$\phi$ 取连续分支），定义**群时延** $\tau(\omega)=-\frac{\mathrm{d}\phi(\omega)}{\mathrm{d}\omega}$，单位为样本。若 $\phi(\omega)=-\omega n_0$，则 $\tau(\omega)=n_0$，所有频率延时相同；非线性相位使群时延随频率变化，造成色散。实偶对称的非递归（FIR）单位脉冲响应给出零相位（非因果），右移 $N$ 位后成为因果 FIR 滤波器，相位 $-N\omega$，群时延恒为 $N$；移动平均 $y[n]=\frac1{M+N+1}\sum_{k=-N}^{M}x[n-k]$ 的幅度具有 $\mathrm{sinc}$ 型主瓣，窗口越长主瓣越窄。

## 例题

!!! example "例 7.1（几何序列的 DTFT 与频域微分）"
    设 $x[n]=a^nu[n]$，$|a|<1$。求 $X(e^{j\omega})$ 与 $na^nu[n]$ 的 DTFT。

??? note "解答"
    由定义 $X(e^{j\omega})=\sum_{n=0}^{\infty}(ae^{-j\omega})^n=\frac{1}{1-ae^{-j\omega}}$。

    两边对 $\omega$ 求导：$\frac{\mathrm{d}X}{\mathrm{d}\omega}=\frac{-jae^{-j\omega}}{(1-ae^{-j\omega})^2}$，乘以 $j$ 得 $j\frac{\mathrm{d}X}{\mathrm{d}\omega}=\frac{ae^{-j\omega}}{(1-ae^{-j\omega})^2}$。由频域微分性质，此即 $na^nu[n]$ 的 DTFT。$\square$

!!! example "例 7.2（理想低通滤波器对余弦输入的响应）"
    系统 $h[n]=\frac{\sin(\pi n/4)}{\pi n}$，输入 $x[n]=\cos(\pi n/6)+(-1)^n$。求输出 $y[n]$。

??? note "解答"
    $h[n]$ 的变换在一个周期内为 $H(e^{j\omega})=1$（$|\omega|<\pi/4$），其余为零，是截止频率 $\pi/4$ 的理想低通滤波器。输入两部分分别位于 $\omega_1=\pi/6$ 与 $\omega_2=\pi$。

    通带内有 $H(e^{j\pi/6})=1$，而在 $\omega=\pi$ 处 $H(e^{j\pi})=0$，故 $y[n]=\cos(\pi n/6)$。$\square$

!!! example "例 7.3（由差分方程求频率响应与脉冲响应）"
    因果系统满足 $y[n]-\frac34y[n-1]+\frac18y[n-2]=2x[n]$。求 $H(e^{j\omega})$、$h[n]$，以及输入 $x[n]=(1/4)^nu[n]$ 时的零状态响应。

??? note "解答"
    由定理 6.1，$H(e^{j\omega})=\frac{2}{(1-\frac12e^{-j\omega})(1-\frac14e^{-j\omega})}=\frac{4}{1-\frac12e^{-j\omega}}-\frac{2}{1-\frac14e^{-j\omega}}$。逐项取反变换得 $h[n]=\left[4(1/2)^n-2(1/4)^n\right]u[n]$。

    此时 $X(e^{j\omega})=\frac{1}{1-\frac14e^{-j\omega}}$，故 $Y(e^{j\omega})=\frac{2}{(1-\frac12z)(1-\frac14z)^2}$（$z=e^{-j\omega}$）。部分分式展开得

    $$Y(e^{j\omega})=\frac{8}{1-\frac12z}-\frac{4}{1-\frac14z}-\frac{2}{(1-\frac14z)^2},$$

    取反变换得 $y[n]=\left[8(1/2)^n-4(1/4)^n-2(n+1)(1/4)^n\right]u[n]$。$\square$

## 习题

1. 求 $x[n]=(1/3)^nu[n]$ 的 DTFT，并用帕斯瓦尔恒等式求 $\sum_n|x[n]|^2$。
2. 判断：若 $X(e^{j\omega})=X(e^{j2\omega})$ 对一切 $\omega$ 成立，是否必有 $x[n]=0$（$n\ne0$）？说明理由。
3. 因果系统 $y[n]-\frac12y[n-1]=x[n]$，输入 $x[n]=\cos(\pi n/2)$，求稳态输出。

??? note "习题答案"
    1. $X(e^{j\omega})=\frac{1}{1-\frac13e^{-j\omega}}$；$\sum_n|x[n]|^2=\sum_{n\ge0}(1/9)^n=\frac98$，与帕斯瓦尔积分一致。
    2. 是。把 $X(e^{j\omega})$ 与 $X(e^{j2\omega})$ 都按 $e^{-jk\omega}$ 展开比较系数：奇数 $k$ 的系数为零；偶数 $k=2m$ 有 $x[2m]=x[m]$，反复使用即得 $x[n]=0$（$n\ne0$），只有常数项 $x[0]$ 可留下。
    3. $H(e^{j\pi/2})=\frac{1}{1-\frac12e^{-j\pi/2}}=\frac{1}{1+j/2}$，故 $|H|=2/\sqrt5$、$\angle H=-\arctan(1/2)$，稳态输出 $y[n]=\frac{2}{\sqrt5}\cos\!\left(\frac{\pi n}{2}-\arctan\frac12\right)$。

## 相关页面

- 同模块：[信号与系统基本概念](basic-concepts.md)、[LTI 系统与卷积](lti-convolution.md)、[周期信号的傅里叶级数](fourier-series.md)、[连续时间傅里叶变换](ctft.md)、[采样与重建](sampling.md)、[z 变换](z-transform.md)、[拉普拉斯变换](laplace.md)。
- 数学工具：[复数与平面点集](../../math/math-physics/complex.md)、[积分变换方法与 Green 函数](../../math/math-physics/integral-transform.md)、[连续性与收敛性](../../math/analysis/continuity-convergence.md)。
- 应用与算法：[多项式与快速傅里叶变换](../../algo/fft.md)、[系统函数与频率响应](../../electronics/analog/system-functions.md)、[动态电路的 s 域分析](../circuits/s-domain.md)。
