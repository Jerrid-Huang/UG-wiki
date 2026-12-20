# 采样与重建

连续时间信号在每一点上都有定义，而一组等间隔样本只记录 $0,T,2T,\dots$ 时刻的值。要让这些样本唯一决定整个信号，信号必须是带限的且采样足够密；满足条件时理想低通滤波器用 $\mathrm{sinc}$ 函数把样本精确插回原信号，不满足条件时高频会折叠成低频，产生无法消除的混叠。本页讨论采样、重建与多采样率变换的数学机制；量化与 ADC/DAC 电路见[数模与模数转换](../../electronics/digital/adc-dac.md)。

!!! tip "前置与后续"
    前置：[连续时间傅里叶变换](ctft.md)（频域卷积与冲激串频谱）、[LTI 系统与卷积](lti-convolution.md)、[周期信号的傅里叶级数](fourier-series.md)；离散时间一侧先读[离散时间傅里叶变换](dtft.md)。后续：[z 变换](z-transform.md)与[拉普拉斯变换](laplace.md)（离散与连续系统的系统函数）、[动态电路的 s 域分析](../circuits/s-domain.md)；硬件接口见[数模与模数转换](../../electronics/digital/adc-dac.md)与[系统函数与频率响应](../../electronics/analog/system-functions.md)。

## 1. 冲激串采样

为了把“等间隔取样”写成一个可用傅里叶工具处理的运算，用周期为 $T$ 的冲激串去乘连续信号：冲激的采样性质自动把每个时刻的信号值提取为冲激的强度。由此得到的采样信号是一个冲激串，它的频谱由原频谱的周期重复给出。

!!! abstract "定义 1.1（冲激串采样）"
    设 $x(t)$ 为连续时间信号，取采样周期 $T>0$，定义采样函数与采样信号

    $$p(t)=\sum_{n=-\infty}^{\infty}\delta(t-nT),\qquad x_p(t)=x(t)p(t)=\sum_{n=-\infty}^{\infty}x(nT)\delta(t-nT).$$

    称 $T$ 为**采样周期**，$\omega_s=2\pi/T$ 为**采样频率**。

!!! abstract "定理 1.1（采样信号的频谱）"
    若 $X(j\omega)$ 是 $x(t)$ 的傅里叶变换，则

    $$X_p(j\omega)=\frac{1}{T}\sum_{k=-\infty}^{\infty}X\!\big(j(\omega-k\omega_s)\big),$$

    即采样的频谱是原频谱以 $\omega_s$ 为间隔、幅度乘以 $1/T$ 的无限周期重复。

??? note "推导"
    **要证**：采样信号 $x_p(t)=x(t)p(t)$ 的频谱为上式。

    **已知**：(1) 频域卷积性质 $X_p(j\omega)=\frac1{2\pi}[X(j\omega)*P(j\omega)]$；(2) 周期冲激串 $p(t)$ 的傅里叶变换 $P(j\omega)=\frac{2\pi}{T}\sum_k\delta(\omega-k\omega_s)$；(3) $X(j\omega)*\delta(\omega-\omega_0)=X(j(\omega-\omega_0))$。

    **第一步**：写出 $P$ 的冲激串（周期为 $T$ 的冲激串傅里叶系数均为 $1/T$），代入频域卷积。

    **第二步**：每个冲激把 $X$ 平移 $k\omega_s$ 并乘 $2\pi/T$，再除以 $2\pi$ 得 $X_p(j\omega)=\frac1T\sum_kX(j(\omega-k\omega_s))$。

    **结论**：采样使频谱以 $\omega_s$ 为周期重复。$\square$

若 $x(t)$ 的最高角频率为 $\omega_M$，则第 $k$ 个副本占据 $[k\omega_s-\omega_M,k\omega_s+\omega_M]$；当 $\omega_s>2\omega_M$ 时相邻副本之间留有空隙，可用低通滤波器单独取出基带副本；当 $\omega_s<2\omega_M$ 时副本重叠，这就是下一节讨论的混叠。

## 2. 采样定理

频谱副本互不重叠是能够“只留下基带”的关键；若重叠，任何低通滤波都无法判断基带内某段频谱来自原信号还是某个高频副本。下面把这一条件写成定理，并给出重建滤波器的增益与截止范围。

!!! abstract "定义 2.1（奈奎斯特率与折叠频率）"
    带宽为 $\omega_M$ 的信号（$|\omega|>\omega_M$ 时 $X(j\omega)=0$）所需的最低采样率 $2\omega_M$ 称为**奈奎斯特率**，$\omega_M$ 称为**奈奎斯特频率**。采样频率的一半 $\omega_s/2$ 称为**折叠频率**，超过它的频率分量会折叠回 $|\omega|<\omega_s/2$。

!!! abstract "定理 2.1（采样定理）"
    设 $x(t)$ 带限：$X(j\omega)=0$ 对 $|\omega|>\omega_M$。若 $\omega_s>2\omega_M$（即 $T<\pi/\omega_M$），则 $x(t)$ 由样本 $x(nT)$，$n=0,\pm1,\pm2,\dots$ 唯一确定；把样本做成冲激串 $x_p(t)$ 后通过增益为 $T$、截止频率满足 $\omega_M<\omega_c<\omega_s-\omega_M$ 的理想低通滤波器，输出就是 $x(t)$。

??? note "证明"
    **要证**：$\omega_s>2\omega_M$ 时样本唯一确定 $x(t)$，且上述低通滤波器可恢复 $x(t)$。

    **已知**：(1) $X(j\omega)=0$ 对 $|\omega|>\omega_M$；(2) $\omega_s=2\pi/T>2\omega_M$；(3) $X_p(j\omega)=\frac1T\sum_kX(j(\omega-k\omega_s))$。

    **第一步**：第 $k$ 个副本的支撑为 $[k\omega_s-\omega_M,k\omega_s+\omega_M]$；相邻副本不重叠的条件是 $\omega_s>2\omega_M$，由 (2) 成立。

    **第二步**：理想低通在 $|\omega|<\omega_c$ 内增益 $T$、其余为零。它只保留 $k=0$ 的基带副本，输出频谱为 $T\cdot\frac1TX(j\omega)=X(j\omega)$，故输出时域信号为 $x(t)$。

    **第三步**：若两个带限信号有相同样本，它们差信号的采样信号为零，频谱的互不重叠副本之和恒为零，每个副本都为零，故差信号为零，唯一性成立。

    **结论**：采样定理成立。$\square$

条件是严格不等式。若 $\omega_s=2\omega_M$，两个副本在 $\pm\omega_M$ 处相接；以 $x(t)=\cos(\omega_Mt+\phi)$ 为例，$x(nT)=(-1)^n\cos\phi$，当 $\phi=\pi/2$ 时样本全为零而原信号不为零，因此等号不足以保证重建。

## 3. 用内插重建

从时域看，低通重建就是卷积：每个样本变成一个以该时刻为中心的 $\mathrm{sinc}$ 脉冲，所有脉冲叠加成连续信号。因此重建公式也可写成对样本的加权内插，权重就是理想低通的单位冲激响应。

!!! abstract "定理 3.1（带限内插公式）"
    在定理 2.1 的条件下，取截止频率 $\omega_c\in(\omega_M,\omega_s-\omega_M)$、通带增益 $T$ 的理想低通，其单位冲激响应为

    $$h(t)=\frac{T}{2\pi}\int_{-\omega_c}^{\omega_c}e^{j\omega t}\,\mathrm{d}\omega=\frac{T\sin(\omega_ct)}{\pi t}=\frac{\omega_cT}{\pi}\frac{\sin(\omega_ct)}{\omega_ct}.$$

    于是

    $$x(t)=x_p(t)*h(t)=\sum_{n=-\infty}^{\infty}x(nT)\frac{T\sin[\omega_c(t-nT)]}{\pi(t-nT)}.$$

    取 $\omega_c=\omega_s/2=\pi/T$ 时，$h(t)=\frac{\sin(\pi t/T)}{\pi t/T}$，公式化为

    $$x(t)=\sum_{n=-\infty}^{\infty}x(nT)\frac{\sin[\pi(t-nT)/T]}{\pi(t-nT)/T}.$$

??? note "推导"
    **要证**：$x_p(t)$ 经理想低通后得到上述样本的 $\mathrm{sinc}$ 加权和。

    **已知**：(1) $x_p(t)=\sum_nx(nT)\delta(t-nT)$；(2) 低通输出为卷积 $x_p*h$；(3) $h$ 是通带 $|\omega|<\omega_c$、增益 $T$ 的矩形频谱的反变换。

    **第一步**：计算 $h(t)$：$\frac1{2\pi}\int_{-\omega_c}^{\omega_c}Te^{j\omega t}\mathrm{d}\omega=\frac{T}{2\pi}\cdot\frac{2\sin(\omega_ct)}{t}=\frac{T\sin(\omega_ct)}{\pi t}$（$t=0$ 处取极限 $T\omega_c/\pi$）。

    **第二步**：把 $x_p$ 代入卷积，交换求和与积分，得 $x_p*h=\sum_nx(nT)h(t-nT)$，即所述公式；代入 $\omega_c=\pi/T$ 化简为 $\mathrm{sinc}$ 形式。

    **结论**：内插公式成立；在 $t=mT$ 处只有 $n=m$ 一项贡献 $x(mT)$，故插值确实经过每个样本点。$\square$

理想带限内插的 $h(t)$ 无限延伸且非因果，无法精确因果实现；实用方案用有限长近似滤波器，或采用零阶保持、线性内插等较低阶的保持方式。

## 4. 欠采样与混叠

若 $\omega_s\le2\omega_M$，频谱副本重叠，低通重建输出不再等于原信号。时域上，同一个采样序列可以由无穷多个不同频率的余弦产生，因此仅凭样本无法区分它们。这种高频分量“冒充”低频分量的现象称为混叠。

!!! abstract "定理 4.1（混叠的频率折叠）"
    设 $x(t)=\cos(\omega_0t+\phi)$，以 $\omega_s$ 采样：

    - 若 $\omega_s>2\omega_0$，理想低通重建给出原信号；
    - 若 $\omega_s/2<\omega_0<\omega_s$，重建频率为 $\omega_s-\omega_0$，且相位反号，即 $x_r(t)=\cos[(\omega_s-\omega_0)t-\phi]$。

    一般地，频率 $\omega_0$ 的样本与频率 $\omega_s-\omega_0$ 及 $\omega_0\pm k\omega_s$ 的样本相同，只能保留落在 $[0,\omega_s/2]$ 内的那个混叠频率。

??? note "推导"
    **要证**：当 $\omega_s/2<\omega_0<\omega_s$ 时，$\cos(\omega_0nT+\phi)$ 等于 $\cos[(\omega_s-\omega_0)nT-\phi]$，故重建输出为后一频率的余弦。

    **已知**：(1) $\omega_s/2<\omega_0<\omega_s$；(2) $\omega_sT=2\pi$。

    **第一步**：记 $\theta=\omega_0T$，则 $\pi<\theta<2\pi$；用 (2) 得 $(\omega_s-\omega_0)T=2\pi-\theta$。

    **第二步**：$\cos[n(2\pi-\theta)-\phi]=\cos[2\pi n-(n\theta+\phi)]=\cos(n\theta+\phi)$，故两组样本相同；截止为 $\omega_s/2$ 的理想低通只保留这一频率，重建为 $\cos[(\omega_s-\omega_0)t-\phi]$。

    **结论**：高频被折叠到 $\omega_s-\omega_0$，并伴随相位倒置。$\square$

时域上，当 $\omega_0$ 接近 $\omega_s$ 时折叠出来的频率接近零，相邻样本几乎相同。频闪观测中车轮看似倒转、取样示波器利用欠采样把高频搬移到可显示频段，都是这一性质的表现。工程上的**抗混叠前置滤波**是在采样前用模拟低通把 $|\omega|>\omega_s/2$ 的分量衰减到可忽略；它只能防止高频混入，不能恢复已经丢失的信息。量化误差与 ADC 电路本身不在此列，见[数模与模数转换](../../electronics/digital/adc-dac.md)。

## 5. 零阶保持采样与连续时间信号的离散时间处理

冲激串在物理上难以产生和传输；实际的采样保持电路在采样瞬间取值并保持到下一瞬间，形成阶梯状输出。另一方面，把“采样—离散处理—重建”三级串起来，可以在采样定理条件下用离散时间系统实现连续时间滤波，这是数字信号处理的核心结构。

!!! abstract "定理 5.1（零阶保持的传递特性）"
    零阶保持把样本 $x(nT)$ 保持到下一个采样时刻，等效于 $x_p(t)$ 通过矩形冲激响应 $h_0(t)=u(t)-u(t-T)$，其频率响应为

    $$H_0(j\omega)=e^{-j\omega T/2}\frac{2\sin(\omega T/2)}{\omega}.$$

    它在 $\omega=2\pi k/T$（$k=\pm1,\pm2,\dots$）处为零，幅度随频率按 $\mathrm{sinc}$ 型下降，并带固定延迟 $T/2$。

??? note "推导"
    **要证**：$h_0(t)=u(t)-u(t-T)$ 的频率响应为上式。

    **已知**：(1) $h_0(t)$ 是宽度为 $T$ 的矩形脉冲，中心在 $T/2$；(2) 傅里叶变换的时移性质；(3) 宽为 $T$、以原点为中心的矩形脉冲变换为 $\frac{2\sin(\omega T/2)}{\omega}$。

    **第一步**：把 $h_0$ 写成以原点为中心的矩形 $r(t)$ 右移 $T/2$：$h_0(t)=r(t-T/2)$。

    **第二步**：$r$ 的变换为 $\frac{2\sin(\omega T/2)}{\omega}$，时移 $T/2$ 乘 $e^{-j\omega T/2}$，得 $H_0(j\omega)$。

    **结论**：零阶保持具有 $\mathrm{sinc}$ 幅度失真与 $T/2$ 延迟；若要精确重建，后接滤波器应取 $H_r(j\omega)=\frac{e^{j\omega T/2}H(j\omega)}{2\sin(\omega T/2)/\omega}$，其中 $H(j\omega)$ 为目标理想低通。$\square$

!!! abstract "定义 5.1（连续时间到离散时间、离散时间到连续时间的转换）"
    **C/D** 转换把连续信号变为序列 $x_d[n]=x_c(nT)$（先冲激串采样，再把冲激强度映射为序列值）；**D/C** 转换把序列 $y_d[n]$ 变成冲激串 $\sum_ny_d[n]\delta(t-nT)$，再通过增益 $T$、截止频率 $\omega_s/2$ 的理想低通得到 $y_c(t)$。在无混叠采样下，D/C 就是带限内插，且 $y_d[n]=y_c(nT)$。

!!! abstract "性质 5.1（C/D 的频谱关系）"
    以 $\Omega$ 记离散时间角频率，则

    $$X_d(e^{j\Omega})=\frac1T\sum_{k=-\infty}^{\infty}X_c\!\left(j\frac{\Omega-2\pi k}{T}\right).$$

    无混叠且只在 $|\Omega|<\pi$ 内观察时，它退化为线性尺度变换 $X_d(e^{j\Omega})=X_c(j\Omega/T)/T$。

!!! abstract "定理 5.2（等效连续时间滤波器）"
    若 $x_c(t)$ 带限且采样无混叠，则 C/D、离散时间 LTI 系统 $H_d(e^{j\Omega})$ 与 D/C 的级联对带限输入等效于连续时间 LTI 系统，其频率响应为

    $$H_c(j\omega)=\begin{cases}H_d(e^{j\omega T}),&|\omega|<\omega_s/2,\\ 0,&|\omega|>\omega_s/2.\end{cases}$$

    也就是说，离散滤波器的一个周期被线性拉伸到连续频率轴；整个级联对任意输入并非时不变，但对带限输入等价于 LTI 滤波。

??? note "推导"
    **要证**：无混叠时 C/D→$H_d$→D/C 的等效连续频率响应为上式。

    **已知**：(1) $x_c$ 带限且 $\omega_s>2\omega_M$；(2) 性质 5.1；(3) 离散系统输出 $Y_d=X_dH_d$，D/C 用截止 $\omega_s/2$ 的理想低通重建。

    **第一步**：无混叠且在 $|\omega|<\omega_s/2$ 内有 $X_d(e^{j\omega T})=X_c(j\omega)/T$，故离散滤波给出 $Y_d(e^{j\omega T})=H_d(e^{j\omega T})X_c(j\omega)/T$。

    **第二步**：D/C 把序列变回冲激串，再乘一个通带增益为 $T$、截止为 $\omega_s/2$ 的理想低通，故 $Y_c(j\omega)=TY_d(e^{j\omega T})=H_d(e^{j\omega T})X_c(j\omega)$，带外被低通截为零。

    **结论**：等效连续频率响应为 $H_c(j\omega)=H_d(e^{j\omega T})$（$|\omega|<\omega_s/2$），带外为零。$\square$

数字微分器与半采样间隔延时是这一结构的两个标准例子。带限微分器 $H_c(j\omega)=j\omega$（$|\omega|<\omega_c$）在 $\omega_s=2\omega_c$ 时对应 $H_d(e^{j\Omega})=j\Omega/T$（$|\Omega|<\pi$），其单位脉冲响应为 $h_d[n]=(-1)^n/(nT)$（$n\ne0$）、$h_d[0]=0$；半采样间隔延时取 $H_d(e^{j\Omega})=e^{-j\Omega/2}$，对应 $h_d[n]=\frac{\sin[\pi(n-1/2)]}{\pi(n-1/2)}$。两者都是无限长且非因果的，实际实现需截断并允许近似。

## 6. 离散时间采样、抽取与内插

同一套“冲激串相乘”的机制可以直接用于序列。离散时间采样在每隔 $N$ 个样本处保留原值、其余位置补零；但补零的序列在传输与存储上浪费，于是只保留那些非零值，得到抽取（减采样）序列。反过来，为了把序列的等效采样率提高，则先插入零再低通滤波，这就是内插（增采样）。

!!! abstract "定理 6.1（离散时间脉冲串采样）"
    设 $N$ 为正整数，$x_p[n]=x[n]\sum_{k=-\infty}^{\infty}\delta[n-kN]$，则 $x_p[n]=x[n]$（$N$ 整除 $n$）且其余为零。其频谱为

    $$X_p(e^{j\omega})=\frac1N\sum_{k=0}^{N-1}X\!\left(e^{j(\omega-k\omega_s)}\right),\qquad \omega_s=\frac{2\pi}{N}.$$

    若 $X(e^{j\omega})$ 的最高频率 $\omega_M$ 满足 $\omega_s>2\omega_M$，则可用增益 $N$、截止 $\omega_s/2$ 的理想低通从 $x_p$ 恢复 $x$。

??? note "推导"
    **要证**：离散时间脉冲串采样的频谱公式。

    **已知**：(1) $p[n]=\sum_k\delta[n-kN]$ 的 DTFT 为 $\frac{2\pi}{N}\sum_k\delta(\omega-k\omega_s)$（它的周期为 $N$，级数系数 $a_k=1/N$）；(2) 相乘性质；(3) $\omega_s=2\pi/N$。

    **第一步**：由相乘性质 $X_p(e^{j\omega})=\frac1{2\pi}\int_{2\pi}P(e^{j\theta})X(e^{j(\omega-\theta)})\mathrm{d}\theta$，把 $P$ 的冲激串代入，得 $\frac1N\sum_{k=-\infty}^{\infty}X(e^{j(\omega-k\omega_s)})$。

    **第二步**：$X$ 以 $2\pi$ 为周期，而 $\omega_s=2\pi/N$，所以指标 $k$ 只需取 $0,1,\dots,N-1$。

    **结论**：得到上式；无混叠时与连续时间采样定理平行。$\square$

!!! abstract "定义 6.1（抽取与内插）"
    **抽取**（decimation，减采样）把已采样的 $x_p$ 只保留每第 $N$ 个值：$x_b[n]=x_p[nN]=x[nN]$，其频谱为 $X_b(e^{j\omega})=X_p(e^{j\omega/N})$。**内插**（upsampling，增采样）则在每个样本之间插入 $N-1$ 个零得到 $x_u[n]$，其频谱为 $X_u(e^{j\omega})=X_b(e^{jN\omega})$，再通过截止 $\pi/N$、增益 $N$ 的低通滤波器恢复平滑的内插序列。

抽取前若 $X(e^{j\omega})$ 在 $|\omega|>\pi/N$ 可能有非零分量，就必须先用低通滤波器限制到 $|\omega|<\pi/N$ 再抽取，否则被展宽的频谱会混叠；能直接抽取意味着原采样率相对带宽是过采样的。增采样则相反：补零使频谱压缩并出现镜像，低通滤波只保留中心周期。连续频率轴上的有理倍率转换可以把二者级联：先内插 $L$ 倍，再滤波，再抽取 $M$ 倍。

## 例题

!!! example "例 7.1（采样频率的选择与奈奎斯特判断）"
    设 $x(t)=\cos(2\pi\cdot1.2\times10^3t)+0.5\cos(2\pi\cdot2.6\times10^3t)$。求无混叠采样所需的最低采样率；判断 $f_s=8\,\mathrm{kHz}$ 是否充分，并指出 $f_s=5\,\mathrm{kHz}$ 时哪个分量会混叠。

??? note "解答"
    最高频率 $f_M=2.6\,\mathrm{kHz}$，奈奎斯特率为 $2f_M=5.2\,\mathrm{kHz}$，故采样率必须严格大于 $5.2\,\mathrm{kHz}$。

    $f_s=8\,\mathrm{kHz}>5.2\,\mathrm{kHz}$，充分；折叠频率 $4\,\mathrm{kHz}$ 高于两个分量。若 $f_s=5\,\mathrm{kHz}$，折叠频率 $2.5\,\mathrm{kHz}$，$2.6\,\mathrm{kHz}$ 分量折叠到 $|5-2.6|=2.4\,\mathrm{kHz}$，落在重建频段之内而无法与真实的 $2.4\,\mathrm{kHz}$ 分量区分，故不能无失真重建。$\square$

!!! example "例 7.2（混叠频率与相位反转）"
    $x(t)=\cos(2\pi\cdot3\,\mathrm{kHz}\,t+0.4)$，以 $f_s=5\,\mathrm{kHz}$ 采样。求重建信号。

??? note "解答"
    $f_s=5\,\mathrm{kHz}$，折叠频率 $2.5\,\mathrm{kHz}$；$3\,\mathrm{kHz}$ 超出折叠频率，混叠频率为 $|3-5|=2\,\mathrm{kHz}$。由定理 4.1，相位反号，故重建为 $x_r(t)=\cos(2\pi\cdot2\,\mathrm{kHz}\,t-0.4)$。

    直接验证：$T=0.2\,\mathrm{ms}$ 时 $\omega_0nT+0.4=2\pi\frac35n+0.4\equiv-2\pi\frac25n+0.4$（模 $2\pi$），其余弦等于 $\cos(2\pi\frac25n-0.4)$，与重建信号在样本点上的值一致。$\square$

!!! example "例 7.3（sinc 内插求样本间的值）"
    带限信号 $x(t)$ 的最高频率为 $500\,\mathrm{Hz}$，以 $f_s=2\,\mathrm{kHz}$ 采样，样本为 $x[n]=\cos(\pi n/2)$。写出 $\omega_c=\pi/T$ 时的内插公式，并求 $t=T/8$ 处的重建值。

??? note "解答"
    因为 $2\,\mathrm{kHz}>2\times500\,\mathrm{Hz}$，采样定理适用，$x_r(t)=x(t)$。由样本得原信号 $x(t)=\cos(2\pi\cdot500t)$。

    内插公式为 $x_r(t)=\sum_n\cos(\pi n/2)\frac{\sin[\pi(t-nT)/T]}{\pi(t-nT)/T}$，在 $t=T/8$ 处即 $\sum_n\cos(\pi n/2)\frac{\sin[\pi(1/8-n)]}{\pi(1/8-n)}$，其值等于 $\cos(2\pi\cdot500\cdot T/8)=\cos(\pi/16)$。$\square$

## 习题

1. 信号 $x(t)=\cos(2\pi\cdot800t)+\cos(2\pi\cdot1200t)$ 以 $f_s=2\,\mathrm{kHz}$ 采样，判断是否混叠，并求混叠后的频率。
2. 序列 $x[n]$ 的频谱在 $|\omega|<\pi/3$ 外为零。求抽取而不产生混叠的最大整数因子 $N$。
3. 零阶保持的传递函数为 $H_0(j\omega)=e^{-j\omega T/2}\frac{2\sin(\omega T/2)}{\omega}$。求它在 $\omega=\omega_s/4$ 处相对通带增益 $T$ 的幅度，并指出其固有延迟。

??? note "习题答案"
    1. $f_M=1.2\,\mathrm{kHz}$，奈奎斯特率 $2.4\,\mathrm{kHz}>2\,\mathrm{kHz}$，故混叠；$1.2\,\mathrm{kHz}$ 折叠到 $|2-1.2|=0.8\,\mathrm{kHz}$。
    2. 需 $\omega_s=2\pi/N>2\cdot\pi/3=2\pi/3$，即 $N<3$，故 $N_{\max}=2$。
    3. 相位因子模为 $1$，幅度为 $\frac{2\sin(\pi/4)}{\omega_s/4}$；除以通带增益 $T$ 后为 $\frac{2\sin(\pi/4)}{\pi/2}=\frac{2\sqrt2}{\pi}\approx0.900$；延迟为 $T/2$。

## 相关页面

- 同模块：[信号与系统基本概念](basic-concepts.md)、[LTI 系统与卷积](lti-convolution.md)、[周期信号的傅里叶级数](fourier-series.md)、[连续时间傅里叶变换](ctft.md)、[离散时间傅里叶变换](dtft.md)、[z 变换](z-transform.md)、[拉普拉斯变换](laplace.md)。
- 数学工具：[积分变换方法与 Green 函数](../../math/math-physics/integral-transform.md)、[连续性与收敛性](../../math/analysis/continuity-convergence.md)、[复数与平面点集](../../math/math-physics/complex.md)。
- 电路与实现：[数模与模数转换](../../electronics/digital/adc-dac.md)、[系统函数与频率响应](../../electronics/analog/system-functions.md)、[动态电路的 s 域分析](../circuits/s-domain.md)、[一阶与二阶电路的暂态分析](../circuits/transient-analysis.md)。
