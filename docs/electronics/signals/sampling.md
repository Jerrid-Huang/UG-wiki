# 采样与重建

连续时间信号在每一点都有定义，而等间隔样本只记录离散时刻上的值。要让样本唯一决定原信号，信号必须带限且采样足够密；满足条件时理想低通内插可精确恢复，否则高频会折叠成低频，产生不可逆的混叠（aliasing）。本页按“冲激串采样—采样定理—内插—混叠—连续到离散与离散到连续转换—抽取与内插”展开；量化与数模/模数转换电路见[数模与模数转换](../digital/adc-dac.md)。

!!! tip "前置与后续"
    前置：[连续时间傅里叶变换](ctft.md)（频域卷积与冲激串频谱）、[LTI 系统与卷积](lti-convolution.md)；离散时间一侧先读[离散时间傅里叶变换](dtft.md)。后续：[z 变换](z-transform.md)（离散系统函数）与[拉普拉斯变换](laplace.md)；硬件接口见[数模与模数转换](../digital/adc-dac.md)、[系统函数与频率响应](../analog/system-functions.md)。

## 1. 冲激串采样

要把“等间隔取样”写成可用傅里叶工具处理的运算，就用周期冲激串去乘连续信号：冲激的采样性质把每个样本值变成冲激强度，得到的频谱则是原频谱的周期重复。

!!! abstract "定义 1.1（冲激串采样）"
    设 $x(t)$ 为连续时间信号，采样周期 $T>0$。定义周期冲激串与采样信号

    $$p(t)=\sum_{n=-\infty}^{\infty}\delta(t-nT),\qquad x_p(t)=x(t)p(t)=\sum_{n=-\infty}^{\infty}x(nT)\delta(t-nT).$$

    其中 $\delta(t)$ 为单位冲激，$\omega_s=2\pi/T$ 为采样频率（sampling frequency），单位 $\mathrm{rad/s}$；$x_p(t)$ 称冲激串采样（impulse-train sampling）信号。

!!! abstract "定理 1.1（采样信号的频谱）"
    若 $x(t)$ 的傅里叶变换为 $X(\mathrm{j}\omega)$，则

    $$X_p(\mathrm{j}\omega)=\frac{1}{T}\sum_{k=-\infty}^{\infty}X\!\left(\mathrm{j}(\omega-k\omega_s)\right),$$

    即采样信号的频谱是原频谱以 $\omega_s$ 为间隔、幅度乘以 $1/T$ 的周期重复。

??? note "推导"
    **要证**：$X_p(\mathrm{j}\omega)=\frac1T\sum_kX(\mathrm{j}(\omega-k\omega_s))$。

    **已知**：频域卷积 $X_p=\frac1{2\pi}(X*P)$；周期冲激串的傅里叶变换 $P(\mathrm{j}\omega)=\frac{2\pi}{T}\sum_k\delta(\omega-k\omega_s)$；$X(\mathrm{j}\omega)*\delta(\omega-\omega_0)=X(\mathrm{j}(\omega-\omega_0))$。

    **第一步（代入）**：把 $P$ 代入频域卷积，得 $X_p(\mathrm{j}\omega)=\frac1T\sum_k\big[X(\mathrm{j}\omega)*\delta(\omega-k\omega_s)\big]$。

    **第二步（平移叠加）**：每个冲激把 $X$ 平移 $k\omega_s$，故 $X_p(\mathrm{j}\omega)=\frac1T\sum_kX(\mathrm{j}(\omega-k\omega_s))$。

    **结论**：采样频谱是原频谱以 $\omega_s$ 为间隔、幅度乘 $1/T$ 的周期重复。$\square$

若 $|\omega|>\omega_M$ 时 $X(\mathrm{j}\omega)=0$，称 $x(t)$ 带限（bandlimited），$\omega_M$ 为最高角频率。此时第 $k$ 个副本占据 $[k\omega_s-\omega_M,k\omega_s+\omega_M]$：$\omega_s>2\omega_M$ 时相邻副本之间有空隙，可用低通取出基带副本；$\omega_s<2\omega_M$ 时副本重叠，产生混叠。

## 2. 采样定理

频谱副本互不重叠是“只留基带”的前提；若重叠，任何低通都无法判断基带内的频谱来自原信号还是某个高频副本。本节把这一条件写成定理，并明确重建滤波器的增益与截止范围。

!!! abstract "定义 2.1（奈奎斯特率与折叠频率）"
    对最高角频率为 $\omega_M$ 的带限信号，所需的最低采样率 $2\omega_M$ 称**奈奎斯特率**（Nyquist rate）；采样频率的一半 $\omega_s/2$ 称**折叠频率**（folding frequency），任何 $|\omega|>\omega_s/2$ 的分量采样后都会被折叠回 $|\omega|<\omega_s/2$ 内。以频率（单位 $\mathrm{Hz}$）表示时记 $f_s=\omega_s/(2\pi)$、$f_M=\omega_M/(2\pi)$，奈奎斯特率即 $2f_M$。

!!! abstract "定理 2.1（采样定理）"
    设 $x(t)$ 带限，最高角频率为 $\omega_M$。若 $\omega_s>2\omega_M$（即 $T<\pi/\omega_M$），则 $x(t)$ 由样本 $x(nT)$（$n\in\mathbb{Z}$）唯一确定；把样本组成冲激串 $x_p(t)$，通过通带增益为 $T$、截止频率满足 $\omega_M<\omega_c<\omega_s-\omega_M$ 的理想低通滤波器，输出就是 $x(t)$。

??? note "证明"
    **要证**：在 $\omega_s>2\omega_M$ 时样本唯一确定 $x(t)$，且所述理想低通可恢复 $x(t)$。

    **已知**：(1) $|\omega|>\omega_M$ 时 $X(\mathrm{j}\omega)=0$；(2) $\omega_s>2\omega_M$；(3) $X_p(\mathrm{j}\omega)=\frac1T\sum_kX(\mathrm{j}(\omega-k\omega_s))$；(4) 理想低通 $H_r(\mathrm{j}\omega)=T$（$|\omega|<\omega_c$），其余为零，且 $\omega_M<\omega_c<\omega_s-\omega_M$。

    **第一步（检查副本不重叠）**：第 $k$ 个副本支撑为 $[k\omega_s-\omega_M,k\omega_s+\omega_M]$，相邻副本不重叠当且仅当 $\omega_s>2\omega_M$，由 (2) 成立。

    **第二步（取出基带）**：由 $\omega_c>\omega_M$ 与 $\omega_c<\omega_s-\omega_M$，$H_r$ 只覆盖 $k=0$ 的副本；输出频谱为 $X_r(\mathrm{j}\omega)=T\cdot\frac1TX(\mathrm{j}\omega)=X(\mathrm{j}\omega)$，故时域输出为 $x(t)$。

    **第三步（唯一性）**：若带限信号 $x_1,x_2$ 的样本相同，则 $z=x_1-x_2$ 也带限且 $z(nT)=0$，其采样信号为零；由前两步 $z$ 可按同一低通重建，输出为零，故 $z(t)=0$。

    **结论**：严格不等式下样本唯一确定信号，重建滤波器通带增益 $T$、截止取在 $(\omega_M,\omega_s-\omega_M)$ 内即可恢复原信号。$\square$

条件必须是严格不等式。若 $\omega_s=2\omega_M$，相邻副本在 $\pm\omega_M$ 处相接；对实常数 $\phi$，取 $x(t)=\cos(\omega_Mt+\phi)$，则 $T=\pi/\omega_M$、$x(nT)=(-1)^n\cos\phi$。当 $\phi=\pi/2$ 时样本全为零而 $x(t)\not\equiv0$，故等号处不能唯一重建。

## 3. 用内插重建

从时域看，低通重建就是卷积：每个样本变成一个以该时刻为中心的脉冲，所有脉冲叠加成连续信号。因此重建公式也可写成对样本的加权内插（interpolation），权重就是理想低通的单位冲激响应。

!!! abstract "定理 3.1（带限内插公式）"
    在定理 2.1 的条件下，取截止频率 $\omega_c\in(\omega_M,\omega_s-\omega_M)$、通带增益 $T$ 的理想低通，其单位冲激响应为

    $$h(t)=\frac{T}{2\pi}\int_{-\omega_c}^{\omega_c}\mathrm{e}^{\mathrm{j}\omega t}\,\mathrm{d}\omega=\frac{T\sin(\omega_ct)}{\pi t}.$$

    记 $\mathrm{sinc}(u)=\sin(\pi u)/(\pi u)$（$\mathrm{sinc}(0)=1$），则重建信号为

    $$x(t)=\sum_{n=-\infty}^{\infty}x(nT)\frac{T\sin[\omega_c(t-nT)]}{\pi(t-nT)}$$

    （$t=nT$ 处取极限）；取 $\omega_c=\omega_s/2=\pi/T$ 时化为

    $$x(t)=\sum_{n=-\infty}^{\infty}x(nT)\,\mathrm{sinc}\!\left(\frac{t-nT}{T}\right).$$

??? note "推导"
    **要证**：$x_p(t)$ 经上述理想低通后等于样本的 $\mathrm{sinc}$ 加权和。

    **已知**：(1) $x_p(t)=\sum_nx(nT)\delta(t-nT)$；(2) 低通输出为卷积 $x_p*h$；(3) $h(t)$ 是通带 $|\omega|<\omega_c$、增益 $T$ 的矩形频谱的反变换。

    **第一步（求冲激响应）**：$h(t)=\frac1{2\pi}\int_{-\omega_c}^{\omega_c}T\mathrm{e}^{\mathrm{j}\omega t}\,\mathrm{d}\omega=\frac{T\sin(\omega_ct)}{\pi t}$，$t=0$ 时取极限 $T\omega_c/\pi$。

    **第二步（卷积与叠加）**：$x_p*h=\sum_nx(nT)h(t-nT)$，代入 $h$ 得中间公式；$\omega_c=\pi/T$ 时 $\frac{T\sin[\pi(t-nT)/T]}{\pi(t-nT)}=\mathrm{sinc}\big((t-nT)/T\big)$。

    **结论**：$t=mT$ 处只有 $n=m$ 项留下 $x(mT)$，内插曲线经过每个样本；理想内插需要无限长、非因果的 $h$。$\square$

理想内插器 $h(t)$ 无限长且非因果，不能精确因果实现；实际方案用有限长近似滤波器，或用零阶保持等较低阶的保持方式。

## 4. 欠采样与混叠

若 $\omega_s\le2\omega_M$，频谱副本重叠，低通输出不再等于原信号。时域上，同一个样本序列可以由不同频率的余弦产生，仅凭样本无法区分来源；这种高频“冒充”低频的现象就是混叠。

!!! abstract "定理 4.1（混叠的频率折叠）"
    设 $x(t)=\cos(\omega_0t+\phi)$，以 $\omega_s$ 采样。

    - 若 $0<\omega_0<\omega_s/2$，理想低通重建给出原信号；
    - 若 $\omega_s/2<\omega_0<\omega_s$，重建为频率 $\omega_s-\omega_0$、相位反号的余弦 $x_r(t)=\cos[(\omega_s-\omega_0)t-\phi]$。

??? note "推导"
    **要证**：当 $\omega_s/2<\omega_0<\omega_s$ 时，$\cos(\omega_0nT+\phi)$ 等于 $\cos[(\omega_s-\omega_0)nT-\phi]$，故重建输出为后一频率的余弦。

    **已知**：(1) $\omega_s/2<\omega_0<\omega_s$；(2) $\omega_sT=2\pi$。

    **第一步（改写样本相位）**：记 $\theta=\omega_0T$，则 $\pi<\theta<2\pi$，且 $(\omega_s-\omega_0)T=2\pi-\theta$。

    **第二步（比较两组余弦）**：$\cos[n(2\pi-\theta)-\phi]=\cos[2\pi n-(n\theta+\phi)]=\cos(n\theta+\phi)$，故两信号样本相同；截止为 $\omega_s/2$ 的理想低通只保留这一频率，重建为 $\cos[(\omega_s-\omega_0)t-\phi]$。

    **结论**：高频折叠到 $\omega_s-\omega_0$，并伴随相位倒置。$\square$

由 $\mathrm{e}^{\mathrm{j}(\omega_0+k\omega_s)nT}=\mathrm{e}^{\mathrm{j}\omega_0nT}$ 及余弦的偶对称性，任意频率折叠进 $[0,\omega_s/2]$ 后与原来的余弦有相同样本，因此样本无法区分它原来来自哪个高频分量。

工程上的**抗混叠前置滤波**（anti-aliasing filter）在采样前用模拟低通把 $|\omega|>\omega_s/2$ 的分量衰减到可忽略。它只能防止高频混入，不能恢复已经丢失的信息；一旦欠采样发生，混叠不可逆。

## 5. 零阶保持、C/D 与 D/C、等效连续滤波器

冲激串在物理上难以产生和传输；实际采样保持电路在采样瞬间取值并保持到下一瞬间，形成阶梯输出。另一方面，把“采样—离散处理—重建”三级串起来，可以在采样定理条件下用离散时间系统实现连续时间滤波。

!!! abstract "定义 5.1（零阶保持）"
    零阶保持（zero-order hold）在 $nT$ 取 $x(nT)$ 并保持到 $(n+1)T$。它等效于 $x_p(t)$ 通过矩形冲激响应

    $$h_0(t)=\mathrm{u}(t)-\mathrm{u}(t-T),\qquad H_0(\mathrm{j}\omega)=\mathrm{e}^{-\mathrm{j}\omega T/2}\frac{2\sin(\omega T/2)}{\omega},$$

    其中 $\mathrm{u}(t)$ 为单位阶跃。$H_0$ 在 $\omega=2\pi k/T$（$k=\pm1,\pm2,\dots$）处为零，幅度按 $\mathrm{sinc}$ 型衰减，并带固定延迟 $T/2$；它不是理想低通。

??? note "推导"
    **要证**：$h_0(t)=\mathrm{u}(t)-\mathrm{u}(t-T)$ 的傅里叶变换为 $H_0(\mathrm{j}\omega)=\mathrm{e}^{-\mathrm{j}\omega T/2}\frac{2\sin(\omega T/2)}{\omega}$。

    **已知**：$h_0$ 是宽度为 $T$、起始于 $0$ 的矩形脉冲，等于宽 $T$、中心在原点的矩形 $r(t)$ 右移 $T/2$；$r(t)$ 的傅里叶变换为 $\frac{2\sin(\omega T/2)}{\omega}$；傅里叶变换的时移性质。

    **第一步（移位分解）**：$h_0(t)=r(t-T/2)$，其中 $r(t)=1$（$|t|<T/2$），其余为零。

    **第二步（时移性质）**：$R(\mathrm{j}\omega)=\frac{2\sin(\omega T/2)}{\omega}$，乘以 $\mathrm{e}^{-\mathrm{j}\omega T/2}$ 得 $H_0(\mathrm{j}\omega)$。

    **结论**：$H_0$ 具有 $T/2$ 的相位延迟与 $\mathrm{sinc}$ 型幅度，且在 $\omega=2\pi k/T$ 处为零。$\square$

!!! abstract "定义 5.2（C/D 与 D/C 转换）"
    以 $\Omega$ 记离散时间角频率（单位 $\mathrm{rad}$，与连续频率 $\omega$ 区分）。连续到离散（**C/D**）转换把连续信号变为序列 $x_d[n]=x_c(nT)$（先采样，再把冲激强度映射为序列值）；离散到连续（**D/C**）转换把序列 $y_d[n]$ 变为冲激串 $\sum_ny_d[n]\delta(t-nT)$，再经通带增益 $T$、截止 $\omega_s/2$ 的理想低通重建为 $y_c(t)$。无混叠采样下，D/C 就是带限内插，且 $y_c(nT)=y_d[n]$。

!!! abstract "定理 5.1（等效连续时间滤波器）"
    若 $x_c(t)$ 带限且 $\omega_s>2\omega_M$，把 C/D、离散时间线性时不变（LTI）系统 $H_d(\mathrm{e}^{\mathrm{j}\Omega})$ 与 D/C 级联，则对带限输入等效于连续时间 LTI 系统，其频率响应为

    $$H_c(\mathrm{j}\omega)=\begin{cases}H_d(\mathrm{e}^{\mathrm{j}\omega T}),&|\omega|<\omega_s/2,\\0,&|\omega|>\omega_s/2.\end{cases}$$

    级联对任意输入并非时不变，此等效只在带限输入且无混叠时成立。

??? note "推导"
    **要证**：无混叠时 C/D→$H_d$→D/C 的等效连续频率响应为上式。

    **已知**：(1) $x_c$ 带限且 $\omega_s>2\omega_M$；(2) $X_d(\mathrm{e}^{\mathrm{j}\Omega})=\sum_nx_c(nT)\mathrm{e}^{-\mathrm{j}\Omega n}$；(3) 由定义 1.1 的冲激串得 $X_p(\mathrm{j}\omega)=\sum_nx_c(nT)\mathrm{e}^{-\mathrm{j}\omega nT}$；(4) $Y_d=X_dH_d$，D/C 用增益 $T$、截止 $\omega_s/2$ 的理想低通。

    **第一步（C/D 的无混叠尺度关系）**：令 $\Omega=\omega T$，比较 (2) 与 (3) 得 $X_d(\mathrm{e}^{\mathrm{j}\omega T})=X_p(\mathrm{j}\omega)$；当 $|\omega|<\omega_s/2$ 时定理 1.1 的和中只有 $k=0$ 项落在 $x_c$ 的频带内，故 $X_d(\mathrm{e}^{\mathrm{j}\omega T})=X_c(\mathrm{j}\omega)/T$。

    **第二步（离散滤波与 D/C）**：由 (4) 得 $Y_d(\mathrm{e}^{\mathrm{j}\omega T})=H_d(\mathrm{e}^{\mathrm{j}\omega T})X_c(\mathrm{j}\omega)/T$；D/C 的冲激串频谱为 $Y_d(\mathrm{e}^{\mathrm{j}\omega T})$，再乘低通增益 $T$ 得 $Y_c(\mathrm{j}\omega)=H_d(\mathrm{e}^{\mathrm{j}\omega T})X_c(\mathrm{j}\omega)$（$|\omega|<\omega_s/2$），带外为零。

    **结论**：等效频率响应为 $H_d(\mathrm{e}^{\mathrm{j}\omega T})$（$|\omega|<\omega_s/2$），带外为零。$\square$

数字滤波器只在 $|\omega|<\omega_s/2$ 内等效于所设计的连续滤波器；输入含更高频率时会先发生混叠，不能用这一等效。

## 6. 离散时间采样、抽取与内插

同一套“冲激串相乘”的机制可以直接用于序列：离散时间采样每隔 $N$ 个样本保留原值、其余位置补零；只保留非零值就得到抽取（decimation，减采样），反过来插入零再做低通滤波则是内插（upsampling，增采样）。以下沿用离散时间傅里叶变换（DTFT）的记号，以 $\omega$ 记离散时间角频率。

!!! abstract "定理 6.1（离散时间脉冲串采样）"
    设 $N$ 为正整数，$\delta[n]$ 为离散单位脉冲，$p[n]=\sum_{k=-\infty}^{\infty}\delta[n-kN]$，$x_p[n]=x[n]p[n]$；记 $X$、$X_p$ 分别为 $x[n]$、$x_p[n]$ 的 DTFT，则 $x_p[n]$ 在 $N$ 整除 $n$ 时等于 $x[n]$，其余为零。记 $\omega_s=2\pi/N$，则

    $$X_p(\mathrm{e}^{\mathrm{j}\omega})=\frac1N\sum_{k=0}^{N-1}X\!\left(\mathrm{e}^{\mathrm{j}(\omega-k\omega_s)}\right).$$

    若在 $|\omega|\le\pi$ 内 $|\omega|>\omega_M$ 时 $X(\mathrm{e}^{\mathrm{j}\omega})=0$（$0<\omega_M<\pi$），且 $\omega_s>2\omega_M$，则通带增益 $N$、截止 $\omega_s/2$ 的理想低通可从 $x_p$ 恢复 $x$。

??? note "推导"
    **要证**：离散时间脉冲串采样的频谱公式。

    **已知**：(1) $p[n]=\sum_k\delta[n-kN]$ 的 DTFT 为 $\frac{2\pi}{N}\sum_k\delta(\omega-k\omega_s)$（$p$ 的周期为 $N$，级数系数均为 $1/N$）；(2) 相乘性质 $X_p=\frac1{2\pi}(X*P)$（周期卷积）；(3) $\omega_s=2\pi/N$。

    **第一步（频域卷积）**：代入 $P$ 的冲激串，每个冲激使 $X$ 平移 $k\omega_s$，得 $X_p(\mathrm{e}^{\mathrm{j}\omega})=\frac1N\sum_{k=-\infty}^{\infty}X(\mathrm{e}^{\mathrm{j}(\omega-k\omega_s)})$。

    **第二步（按周期合并）**：$X$ 以 $2\pi$ 为周期而 $\omega_s=2\pi/N$，指标 $k$ 模 $N$ 重复，故和化为 $k=0,\dots,N-1$ 的 $N$ 项。

    **结论**：得所述公式；$\omega_s>2\omega_M$ 时副本不重叠，增益 $N$ 的低通滤出基带。$\square$

!!! abstract "定义 6.1（抽取与内插）"
    **抽取**把 $x_p$ 只保留每第 $N$ 个值：$x_b[n]=x_p[nN]=x[nN]$。**内插**在每个样本之间插入 $N-1$ 个零：$x_u[n]=x_b[n/N]$（$N$ 整除 $n$），其余位置为零。

!!! abstract "性质 6.1（抽取与内插的频谱）"
    对上述 $x_b[n]$ 与 $x_u[n]$，有

    $$X_b(\mathrm{e}^{\mathrm{j}\omega})=X_p\!\left(\mathrm{e}^{\mathrm{j}\omega/N}\right),\qquad X_u(\mathrm{e}^{\mathrm{j}\omega})=X_b(\mathrm{e}^{\mathrm{j}N\omega}).$$

??? note "推导"
    **要证**：两个频谱关系式。

    **已知**：$x_b[n]=x_p[nN]$，$x_u[n]$ 仅在 $n=mN$ 处等于 $x_b[m]$；DTFT 定义 $X(\mathrm{e}^{\mathrm{j}\omega})=\sum_nx[n]\mathrm{e}^{-\mathrm{j}\omega n}$。

    **第一步（抽取）**：在 $X_p(\mathrm{e}^{\mathrm{j}\omega/N})=\sum_lx_p[l]\mathrm{e}^{-\mathrm{j}\omega l/N}$ 中只有 $l=mN$ 的项非零，代换后等于 $\sum_mx_p[mN]\mathrm{e}^{-\mathrm{j}\omega m}=X_b(\mathrm{e}^{\mathrm{j}\omega})$。

    **第二步（内插）**：$X_u(\mathrm{e}^{\mathrm{j}\omega})=\sum_nx_u[n]\mathrm{e}^{-\mathrm{j}\omega n}$ 中只有 $n=mN$ 的项非零，故等于 $\sum_mx_b[m]\mathrm{e}^{-\mathrm{j}\omega Nm}=X_b(\mathrm{e}^{\mathrm{j}N\omega})$。

    **结论**：抽取把频率轴展宽 $N$ 倍，内插把频谱压缩 $N$ 倍并产生镜像；前者需前置限带，后者需后置低通。$\square$

抽取把频率轴展宽 $N$ 倍，因此抽取前若 $X(\mathrm{e}^{\mathrm{j}\omega})$ 在 $|\omega|\ge\pi/N$ 可能有非零分量，必须先用低通限制到 $|\omega|<\pi/N$，否则展宽后的副本会混叠；内插使频谱压缩并出现镜像，必须后接截止 $\pi/N$、通带增益 $N$ 的理想低通才能恢复平滑序列。内插并不增加原信号的信息：它只提高离散表示的等效采样率，滤除镜像后仍由原来的样本唯一决定。连续频率轴上的有理倍率转换可以级联实现：先内插 $L$ 倍、滤除镜像，再抽取 $M$ 倍，等效采样率变为原来的 $L/M$ 倍。

## 例题

!!! example "例 7.1（采样率选择与混叠判断）"
    设 $x(t)=\cos(2\pi\cdot1.2\times10^3t)+0.5\cos(2\pi\cdot2.6\times10^3t)$。求无混叠采样所需的最低采样率，判断 $f_s=8\,\mathrm{kHz}$ 是否充分，并指出 $f_s=5\,\mathrm{kHz}$ 时哪个分量会混叠。

??? note "解答"
    **求解**：最高频率 $f_M=2.6\,\mathrm{kHz}$，奈奎斯特率为 $2f_M=5.2\,\mathrm{kHz}$，故采样率必须严格大于 $5.2\,\mathrm{kHz}$。

    $f_s=8\,\mathrm{kHz}>5.2\,\mathrm{kHz}$，充分；此时折叠频率 $4\,\mathrm{kHz}$ 高于两个分量。若 $f_s=5\,\mathrm{kHz}$，折叠频率为 $2.5\,\mathrm{kHz}$，$2.6\,\mathrm{kHz}$ 分量折叠到 $|5-2.6|=2.4\,\mathrm{kHz}$，重建信号中出现 $2.4\,\mathrm{kHz}$ 的假分量，故不能无失真重建。$\square$

!!! example "例 7.2（sinc 内插求样本间的值）"
    带限信号 $x(t)$ 的最高频率为 $500\,\mathrm{Hz}$，以 $f_s=2\,\mathrm{kHz}$ 采样，样本为 $x[n]=\cos(\pi n/2)$。写出 $\omega_c=\pi/T$ 时的内插公式，并求 $t=T/8$ 处的重建值。

??? note "解答"
    **求解**：$f_s=2\,\mathrm{kHz}>2\times500\,\mathrm{Hz}$，采样定理适用。由样本得 $x(t)=\cos(2\pi\cdot500t)$，因为 $t=nT$（$T=0.5\,\mathrm{ms}$）时 $2\pi\cdot500\cdot nT=\pi n/2$。

    内插公式为 $x_r(t)=\sum_n\cos(\pi n/2)\,\mathrm{sinc}\big((t-nT)/T\big)$；由采样定理 $x_r=x$，故 $x_r(T/8)=\cos(2\pi\cdot500\cdot T/8)=\cos(\pi/16)\approx0.981$。$\square$

## 习题

1. 信号 $x(t)=\cos(2\pi\cdot800t)+\cos(2\pi\cdot1200t)$ 以 $f_s=2\,\mathrm{kHz}$ 采样，判断是否混叠，并求混叠后的频率。
2. 序列 $x[n]$ 的频谱在 $|\omega|>\pi/3$ 处为零，但在 $\omega=\pm\pi/3$ 处非零。求抽取而不产生混叠的最大整数因子 $N$。

??? note "习题答案"
    **1.** 最高频率 $f_M=1.2\,\mathrm{kHz}$，奈奎斯特率 $2.4\,\mathrm{kHz}>2\,\mathrm{kHz}$，故混叠；$1.2\,\mathrm{kHz}$ 折叠到 $|2-1.2|=0.8\,\mathrm{kHz}$，与原有的 $0.8\,\mathrm{kHz}$ 分量在重建时重合。

    **2.** 抽取因子 $N$ 对应离散采样频率 $\omega_s=2\pi/N$；不混叠需 $\omega_s>2\omega_M=2\pi/3$（等号时 $\pm\omega_M$ 处的分量会折叠到同一频率），即 $N<3$，故 $N_{\max}=2$。

## 相关页面

- [连续时间傅里叶变换](ctft.md)：本页的频域卷积与冲激串频谱来自该页，采样频谱是它的直接应用。
- [离散时间傅里叶变换](dtft.md)：离散时间采样、抽取与内插的周期频谱在该页的频率记号下描述。
- [数模与模数转换](../digital/adc-dac.md)：量化、抗混叠滤波器与数模/模数转换的硬件实现，与本页的数学机制分工。
