# 周期信号的傅里叶级数

周期信号由哪些频率成分组成、每个成分多大？这一页把周期信号写成成谐波关系的复指数的线性组合，并说明 LTI 系统对每个频点的作用只是乘一个复数。由此得到连续时间与离散时间傅里叶级数、收敛条件与性质，以及用频率响应实现滤波的基本语言。

!!! tip "前置与后续"
    前置：[信号与系统基本概念](basic-concepts.md)（周期信号、复指数、冲激）与 [LTI 系统与卷积](lti-convolution.md)（卷积积分/和、微分方程）。后续：[连续时间傅里叶变换](ctft.md) 把周期推广到非周期；[离散时间傅里叶变换](dtft.md) 与 [采样与重建](sampling.md) 展开离散情形；[拉普拉斯变换](laplace.md) 把 $s=\mathrm{j}\omega$ 推广到复平面；数学侧的积分变换见[积分变换方法](../../math/math-physics/integral-transform.md)。

## 1. LTI 系统对复指数信号的响应

**动机.** 要把任意信号拆成简单信号的叠加，需要简单信号满足两点：能拼出足够广的一类信号，且 LTI 系统对它的响应仍然简单。复指数 $\mathrm{e}^{st}$ 与 $z^n$ 正好同时满足：通过 LTI 系统后形状不变，只多一个与频率有关的复增益。于是“分解—逐个乘增益—再合成”就成了频域分析的全部套路。

!!! abstract "定义 1.1（特征函数与特征值）"
    对 LTI 系统，若输入 $x$ 的零状态响应满足 $y(t)=\lambda x(t)$（$\lambda$ 为与 $t$ 无关的复数），则称 $x$ 为系统的**特征函数**，$\lambda$ 为对应的**特征值**。特征函数意味着输入只被缩放、形状不变。

!!! abstract "定理 1.1（复指数是 LTI 系统的特征函数）"
    设连续时间 LTI 系统的单位冲激响应为 $h(t)$，离散时间系统的单位脉冲响应为 $h[n]$。则

    $$\mathrm{e}^{st}\longmapsto H(s)\mathrm{e}^{st},\qquad H(s)=\int_{-\infty}^{+\infty}h(\tau)\mathrm{e}^{-s\tau}\,\mathrm{d}\tau;$$

    $$z^n\longmapsto H(z)z^n,\qquad H(z)=\sum_{k=-\infty}^{+\infty}h[k]z^{-k},$$

    只要相应的积分或求和收敛。

??? note "证明"
    **要证**：复指数通过 LTI 系统后仍是自身，只乘以由冲激响应决定的复常数。

    **已知**：(i) LTI 系统的零状态响应由卷积给出，$y(t)=\int_{-\infty}^{+\infty}h(\tau)x(t-\tau)\,\mathrm{d}\tau$、$y[n]=\sum_{k=-\infty}^{+\infty}h[k]x[n-k]$；(ii) 积分 $\int h(\tau)\mathrm{e}^{-s\tau}\,\mathrm{d}\tau$ 与求和 $\sum h[k]z^{-k}$ 收敛。

    **第一步**：把 $x(t)=\mathrm{e}^{st}$ 代入卷积，利用 $\mathrm{e}^{s(t-\tau)}=\mathrm{e}^{st}\mathrm{e}^{-s\tau}$，把与 $\tau$ 无关的 $\mathrm{e}^{st}$ 提出积分号：

    $$y(t)=\mathrm{e}^{st}\int_{-\infty}^{+\infty}h(\tau)\mathrm{e}^{-s\tau}\,\mathrm{d}\tau=H(s)\mathrm{e}^{st}.$$

    **第二步**：离散情形同样处理，$z^{n-k}=z^n z^{-k}$，提出 $z^n$ 后剩下的求和恰为 $H(z)$。

    **结论**：$\mathrm{e}^{st}$ 与 $z^n$ 都是特征函数，特征值由 $h$ 的变换给出；推导不依赖 $s$ 或 $z$ 取何值，只要相应积分或求和收敛。$\square$

!!! abstract "定义 1.2（频率响应）"
    取 $s=\mathrm{j}\omega$（$z=\mathrm{e}^{\mathrm{j}\omega}$），得到系统对单位振幅复指数的增益

    $$H(\mathrm{j}\omega)=\int_{-\infty}^{+\infty}h(t)\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t,\qquad H(\mathrm{e}^{\mathrm{j}\omega})=\sum_{n=-\infty}^{+\infty}h[n]\mathrm{e}^{-\mathrm{j}\omega n},$$

    称为**频率响应**；$|H|$ 是幅度增益，$\arg H$ 是相移。傅里叶分析只用到单位圆上的取值，复平面上的 $H(s)$、$H(z)$ 留给拉普拉斯与 z 变换。

## 2. 连续时间傅里叶级数

**动机.** 对周期为 $T$ 的信号，基本频率 $\omega_0=2\pi/T$，哪些复指数能与之同周期？只有 $\mathrm{e}^{\mathrm{j}k\omega_0t}$（$k\in\mathbb{Z}$）：每个都是系统特征函数，且在周期 $T$ 上相互正交。于是把 $x(t)$ 投影到这组基上，就得到唯一的系数公式。

!!! abstract "定义 2.1（谐波与频谱系数）"
    称 $\phi_k(t)=\mathrm{e}^{\mathrm{j}k\omega_0t}$ 为第 $k$ 次谐波（$k=0$ 为直流，$k=\pm1$ 合称基波）。若周期信号能写成

    $$x(t)=\sum_{k=-\infty}^{+\infty}a_k\mathrm{e}^{\mathrm{j}k\omega_0t},$$

    则复数 $a_k$ 称为**傅里叶级数系数**（频谱系数）。对实信号有 $a_{-k}=a_k^*$，于是还可写成 $x(t)=a_0+2\sum_{k=1}^{\infty}|a_k|\cos(k\omega_0t+\angle a_k)$。

!!! abstract "定理 2.1（连续时间傅里叶级数对）"
    设 $x(t)$ 周期为 $T$、$\omega_0=2\pi/T$ 且满足下文的收敛条件，则

    $$x(t)=\sum_{k=-\infty}^{+\infty}a_k\mathrm{e}^{\mathrm{j}k\omega_0t},\qquad a_k=\frac{1}{T}\int_{T}x(t)\mathrm{e}^{-\mathrm{j}k\omega_0t}\,\mathrm{d}t.$$

    前者称合成公式，后者称分析公式；积分可在任意长度为 $T$ 的区间上进行。

??? note "推导"
    **要证**：若 $x(t)=\sum_k a_k\mathrm{e}^{\mathrm{j}k\omega_0t}$ 一致收敛，则系数由上述积分给出且唯一。

    **已知**：(i) 对任意整数 $m$，$\int_T\mathrm{e}^{\mathrm{j}m\omega_0t}\,\mathrm{d}t$ 在 $m=0$ 时为 $T$，否则为 $0$；(ii) 一致收敛保证逐项积分合法。

    **第一步**：合成公式两边乘以 $\mathrm{e}^{-\mathrm{j}n\omega_0t}$ 并在一个周期上积分，得

    $$\int_T x(t)\mathrm{e}^{-\mathrm{j}n\omega_0t}\,\mathrm{d}t=\sum_{k=-\infty}^{+\infty}a_k\int_T\mathrm{e}^{\mathrm{j}(k-n)\omega_0t}\,\mathrm{d}t.$$

    **第二步**：由已知 (i)，右边只保留 $k=n$ 的项，其值为 $T$，故左式等于 $Ta_n$，除以 $T$ 即得分析公式。把分析公式代回合成公式，由同一正交性可核验还原，故系数唯一。

    **结论**：合成与分析互为逆运算；$a_0=(1/T)\int_Tx\,\mathrm{d}t$ 就是直流分量，$a_k$ 描述第 $k$ 次谐波的复振幅。$\square$

## 3. 傅里叶级数的收敛

**动机.** 分析公式对任何周期信号都能算出系数，但无穷和不一定收敛到 $x(t)$。工程上关心的是有限项之和 $x_N$ 离 $x$ 有多远、跳变处会发生什么；答案由平方误差、绝对可积条件与吉布斯现象给出。

!!! abstract "定义 3.1（有限项逼近与误差能量）"
    设 $x_N(t)=\sum_{|k|\le N}a_k\mathrm{e}^{\mathrm{j}k\omega_0t}$，定义误差 $e_N(t)=x(t)-x_N(t)$ 与一个周期内的误差能量

    $$E_N=\int_T|e_N(t)|^2\,\mathrm{d}t.$$

!!! abstract "定理 3.1（截断级数是最佳平方逼近）"
    设 $x$ 在一个周期内平方可积。用 $|k|\le N$ 的复指数作任意线性组合 $\sum_{|k|\le N}c_k\mathrm{e}^{\mathrm{j}k\omega_0t}$ 逼近 $x$ 时，取 $c_k=a_k$ 使 $E_N$ 最小，且最小误差能量为

    $$E_{N,\min}=\int_T|x(t)|^2\,\mathrm{d}t-T\sum_{k=-N}^{N}|a_k|^2.$$

??? note "证明"
    **要证**：$c_k=a_k$ 使 $E_N$ 达到最小值，并给出最小值公式。

    **已知**：(i) 正交性 $\int_T\phi_k\phi_l^*\,\mathrm{d}t=T\delta_{kl}$；(ii) $E_N=\int_T|x-\sum_{|k|\le N}c_k\phi_k|^2\,\mathrm{d}t$；(iii) $a_k=\frac1T\int_T x\phi_k^*\,\mathrm{d}t$ 有限。以下 $\sum_k$ 均指 $\sum_{|k|\le N}$。

    **第一步**：把平方展开并逐项积分，

    $$E_N=\int_T|x|^2\,\mathrm{d}t-T\sum_k\big(c_ka_k^*+c_k^*a_k\big)+T\sum_k|c_k|^2.$$

    **第二步**：配方，

    $$E_N=\int_T|x|^2\,\mathrm{d}t-T\sum_k|a_k|^2+T\sum_k|c_k-a_k|^2.$$

    最后一项仅在 $c_k=a_k$ 时为零，其余项与 $c_k$ 无关，故此时 $E_N$ 最小。

    **结论**：傅里叶系数使截断逼近在均方意义下最优，误差能量等于总能量减去已包含的谐波能量；平方可积时该余量随 $N\to\infty$ 趋于零。$\square$

!!! abstract "定理 3.2（Dirichlet 收敛定理）"
    若周期信号在一个周期内满足：(1) 绝对可积 $\int_T|x(t)|\,\mathrm{d}t<\infty$；(2) 只有有限个极大值与极小值；(3) 只有有限个不连续点且在这些点取有限值，则其傅里叶级数在连续点收敛于 $x(t)$，在不连续点 $t_0$ 收敛于左右极限的平均 $\frac{x(t_0^-)+x(t_0^+)}2$。条件 (1) 还保证 $|a_k|\le\frac1T\int_T|x|\,\mathrm{d}t<\infty$。

!!! abstract "定理 3.3（吉布斯现象）"
    若 $x$ 在 $t_0$ 处有高度为 $\Delta$ 的跳变，则部分和 $x_N$ 在 $t_0$ 附近出现振荡，超量峰值约为跳变高度的 $9\%$（对称方波从 $0$ 跳到 $1$ 时峰值约为 $1.09$）；$N$ 增大时振荡向 $t_0$ 压缩，峰值不降，但振荡所占能量趋于零。

## 4. 连续时间傅里叶级数的性质

**动机.** 直接积分求系数常常繁琐；若信号由已知信号经平移、反转、尺度、相乘、微分组合而成，其系数可按简单规则从已知系数得到。这些规则还揭示了“时域相乘 = 系数卷积”这类结构。

!!! abstract "定理 4.1（连续时间傅里叶级数性质）"
    设 $x(t)$、$y(t)$ 周期同为 $T$，$x(t)\leftrightarrow a_k$、$y(t)\leftrightarrow b_k$，则
    - 线性：$Ax(t)+By(t)\leftrightarrow Aa_k+Bb_k$；
    - 时移：$x(t-t_0)\leftrightarrow a_k\mathrm{e}^{-\mathrm{j}k\omega_0t_0}$；
    - 反转：$x(-t)\leftrightarrow a_{-k}$；
    - 频移：$\mathrm{e}^{\mathrm{j}M\omega_0t}x(t)\leftrightarrow a_{k-M}$；
    - 尺度：$x(at)$（$a>0$）的周期为 $T/a$，系数仍为 $a_k$；
    - 相乘：$x(t)y(t)\leftrightarrow\sum_{l=-\infty}^{+\infty}a_lb_{k-l}$（周期卷积）；
    - 共轭：$x^*(t)\leftrightarrow a_{-k}^*$；
    - 微分：$x'(t)\leftrightarrow\mathrm{j}k\omega_0a_k$。

!!! abstract "定理 4.2（周期信号的帕斯瓦尔定理）"

    $$\frac1T\int_T|x(t)|^2\,\mathrm{d}t=\sum_{k=-\infty}^{+\infty}|a_k|^2,$$

    即平均功率等于各次谐波平均功率 $|a_k|^2$ 之和。

??? note "证明"
    **要证**：一个周期内的平均功率等于各 $|a_k|^2$ 之和。

    **已知**：(i) $x(t)=\sum_k a_k\mathrm{e}^{\mathrm{j}k\omega_0t}$ 且平方可积，逐项积分合法；(ii) $\int_T\mathrm{e}^{\mathrm{j}(k-l)\omega_0t}\,\mathrm{d}t=T\delta_{kl}$。

    **第一步**：写

    $$\int_T|x|^2\,\mathrm{d}t=\sum_k\sum_l a_ka_l^*\int_T\mathrm{e}^{\mathrm{j}(k-l)\omega_0t}\,\mathrm{d}t.$$

    **第二步**：由 (ii) 只留 $k=l$ 项，得 $\int_T|x|^2\,\mathrm{d}t=T\sum_k|a_k|^2$，两边除以 $T$ 即为所证。

    **结论**：各谐波相互正交，平均功率由各 $|a_k|^2$ 独立贡献，没有交叉项。$\square$

## 5. 离散时间傅里叶级数

**动机.** 离散时间复指数以 $N$ 为周期：$\mathrm{e}^{\mathrm{j}(\omega+2\pi)n}=\mathrm{e}^{\mathrm{j}\omega n}$。因此周期为 $N$ 的序列只有 $N$ 个不同的谐波，求和只需 $N$ 项；不需要无穷级数，也就没有连续时间那种收敛问题。

!!! abstract "定义 5.1（离散时间谐波族）"
    设周期为 $N$、$\omega_0=2\pi/N$，谐波族为 $\phi_k[n]=\mathrm{e}^{\mathrm{j}k\omega_0n}$。由于 $\phi_{k+N}[n]=\phi_k[n]$，不同的谐波只有 $N$ 个；系数 $a_k$ 也以 $N$ 为周期。

!!! abstract "定理 5.1（离散时间傅里叶级数对）"
    周期为 $N$ 的序列可表示为

    $$x[n]=\sum_{k=\langle N\rangle}a_k\mathrm{e}^{\mathrm{j}k(2\pi/N)n},\qquad a_k=\frac1N\sum_{n=\langle N\rangle}x[n]\mathrm{e}^{-\mathrm{j}k(2\pi/N)n},$$

    其中 $\langle N\rangle$ 表示任意连续 $N$ 个整数。系数与合成均只需 $N$ 项，且 $a_{k+N}=a_k$。

??? note "推导"
    **要证**：任意周期为 $N$ 的序列可用 $N$ 个谐波合成，且系数由分析公式给出。

    **已知**：(i) 周期为 $N$ 的序列由 $x[0],\dots,x[N-1]$ 完全决定；(ii) 正交性 $\sum_{n=\langle N\rangle}\mathrm{e}^{\mathrm{j}(k-r)(2\pi/N)n}=N\delta_{k-r\equiv0\ (\mathrm{mod}\ N)}$；(iii) 只有 $N$ 个不同谐波。

    **第一步**：把合成公式两边乘以 $\mathrm{e}^{-\mathrm{j}r(2\pi/N)n}$ 并在一周期上求和，由 (ii) 得

    $$\sum_{n=\langle N\rangle}x[n]\mathrm{e}^{-\mathrm{j}r(2\pi/N)n}=Na_r.$$

    **第二步**：除以 $N$ 得分析公式。反过来，把分析公式代回合成式，交换求和并利用 (ii)，右端只剩 $N$ 个系数与对应谐波的乘积，正是 $x[n]$。由 (i)，$N$ 个方程与 $N$ 个未知系数构成满秩线性系统，故系数唯一。

    **结论**：与连续时间不同，这里求和是有限的，$N$ 项代入即精确重建原序列；系数以 $N$ 为周期。$\square$

!!! abstract "定理 5.2（离散时间傅里叶级数性质）"
    设 $x[n]$、$y[n]$ 周期同为 $N$，$x[n]\leftrightarrow a_k$、$y[n]\leftrightarrow b_k$，则
    - 线性：$Ax[n]+By[n]\leftrightarrow Aa_k+Bb_k$；
    - 时移：$x[n-n_0]\leftrightarrow a_k\mathrm{e}^{-\mathrm{j}k(2\pi/N)n_0}$；
    - 反转：$x[-n]\leftrightarrow a_{-k}$；
    - 相乘：$x[n]y[n]\leftrightarrow\sum_{l=\langle N\rangle}a_lb_{k-l}$（周期卷积）；
    - 一阶差分：$x[n]-x[n-1]\leftrightarrow\big(1-\mathrm{e}^{-\mathrm{j}k(2\pi/N)}\big)a_k$；
    - 帕斯瓦尔：$\frac1N\sum_{n=\langle N\rangle}|x[n]|^2=\sum_{k=\langle N\rangle}|a_k|^2$。

## 6. 傅里叶级数与 LTI 系统及滤波

**动机.** 输入是复指数之和、系统对每个复指数只乘 $H$，所以输出系数就是输入系数逐频点乘以频率响应。于是“滤波”有了精确的代数含义：选取 $H(\mathrm{j}\omega)$ 的形状，就是选取哪些谐波被放大、哪些被衰减。

!!! abstract "定理 6.1（周期输入通过 LTI 系统的输出）"
    若连续时间 LTI 系统频率响应为 $H(\mathrm{j}\omega)$，周期输入 $x(t)=\sum_ka_k\mathrm{e}^{\mathrm{j}k\omega_0t}$，则在零状态且 $H$ 有定义的条件下

    $$y(t)=\sum_{k=-\infty}^{+\infty}a_kH(\mathrm{j}k\omega_0)\mathrm{e}^{\mathrm{j}k\omega_0t},$$

    即输出系数为 $b_k=a_kH(\mathrm{j}k\omega_0)$。离散时间有 $b_k=a_kH(\mathrm{e}^{\mathrm{j}2\pi k/N})$。

??? note "推导"
    **要证**：输出仍是同周期信号的傅里叶级数，第 $k$ 项系数等于 $a_k$ 乘以 $H$ 在该谐波频率处的值。

    **已知**：(i) $\mathrm{e}^{\mathrm{j}\omega t}$ 通过系统变为 $H(\mathrm{j}\omega)\mathrm{e}^{\mathrm{j}\omega t}$（定理 1.1）；(ii) 系统线性，线性组合的响应可逐项相加；(iii) 系统稳定，$H$ 在虚轴上处处有限。

    **第一步**：取 $s_k=\mathrm{j}k\omega_0$，每个谐波满足 $a_k\mathrm{e}^{\mathrm{j}k\omega_0t}\mapsto a_kH(\mathrm{j}k\omega_0)\mathrm{e}^{\mathrm{j}k\omega_0t}$。

    **第二步**：由 (ii) 逐项叠加得输出表达式；与合成公式比较，输出系数即为 $b_k=a_kH(\mathrm{j}k\omega_0)$。离散情形取 $z_k=\mathrm{e}^{\mathrm{j}2\pi k/N}$，完全类似。

    **结论**：LTI 系统不产生新的谐波，只改变各次谐波的复振幅；输出与输入同周期（某些系数可能被抵消为零）。$\square$

!!! abstract "定义 6.1（频率成形、频率选择性与理想低通滤波器）"
    若系统用于改变各频率分量的相对大小，称为**频率成形滤波器**；若几乎无衰减地通过某些频带、显著衰减或消除其余频带，称为**频率选择性滤波器**。截止频率为 $\omega_c$ 的连续时间**理想低通滤波器**定义为

    $$H(\mathrm{j}\omega)=\begin{cases}1,&|\omega|\le\omega_c,\\0,&|\omega|>\omega_c.\end{cases}$$

    高通、带通由平移与互补得到；理想滤波器的 $|H|$ 关于 $\omega=0$ 对称，因为要同时通过 $\mathrm{e}^{\mathrm{j}\omega t}$ 与 $\mathrm{e}^{-\mathrm{j}\omega t}$ 才能无失真地通过实正弦。理想低通的冲激响应为 $h(t)=\sin(\omega_ct)/(\pi t)$，在 $t<0$ 不为零，故非因果；其阶跃响应有过冲与振铃。实际滤波器用通带波纹、阻带波纹与过渡带宽度描述频域指标，用上升时间与建立时间描述时域指标，两者通过带宽相互制约。

!!! abstract "定理 6.2（一阶 RC 与一阶递归滤波器的频率响应）"
    RC 电路以电容电压 $v_c$ 为输出时满足 $RC\,\mathrm{d}v_c/\mathrm{d}t+v_c=v_s$，其频率响应为

    $$H(\mathrm{j}\omega)=\frac1{1+\mathrm{j}\omega RC},\qquad |H(\mathrm{j}\omega)|=\frac1{\sqrt{1+(\omega RC)^2}},$$

    这是低通；若以电阻电压 $v_r=v_s-v_c$ 为输出，则 $G(\mathrm{j}\omega)=\mathrm{j}\omega RC/(1+\mathrm{j}\omega RC)$，为高通。离散时间一阶递归滤波器 $y[n]-ay[n-1]=x[n]$（$|a|<1$）的 $H(\mathrm{e}^{\mathrm{j}\omega})=1/(1-a\mathrm{e}^{-\mathrm{j}\omega})$：$a>0$ 为低通，$a<0$ 为高通。$RC$ 或 $|a|$ 越大，通带越窄，而阶跃响应越慢。

??? note "推导"
    **要证**：RC 低通与一阶递归滤波器的频率响应如上式。

    **已知**：(i) 输入复指数 $\mathrm{e}^{\mathrm{j}\omega t}$ 的稳态输出为 $H(\mathrm{j}\omega)\mathrm{e}^{\mathrm{j}\omega t}$；(ii) 线性常系数方程在零状态下定义 LTI 系统；(iii) 递归系统 $|a|<1$ 稳定，故其 $H$ 存在。

    **第一步**：将 $v_s=\mathrm{e}^{\mathrm{j}\omega t}$、$v_c=H\mathrm{e}^{\mathrm{j}\omega t}$ 代入 $RC\,\mathrm{d}v_c/\mathrm{d}t+v_c=v_s$，

    $$(\mathrm{j}\omega RC+1)H(\mathrm{j}\omega)\mathrm{e}^{\mathrm{j}\omega t}=\mathrm{e}^{\mathrm{j}\omega t},$$

    消去指数得 $H(\mathrm{j}\omega)=1/(1+\mathrm{j}\omega RC)$；对电阻电压方程 $RC\,\mathrm{d}v_r/\mathrm{d}t+v_r=RC\,\mathrm{d}v_s/\mathrm{d}t$ 重复同样步骤得 $G$。

    **第二步**：对差分方程取 $x[n]=\mathrm{e}^{\mathrm{j}\omega n}$、$y[n]=H\mathrm{e}^{\mathrm{j}\omega n}$，利用 $y[n-1]=H\mathrm{e}^{\mathrm{j}\omega n}\mathrm{e}^{-\mathrm{j}\omega}$，得 $(1-a\mathrm{e}^{-\mathrm{j}\omega})H\mathrm{e}^{\mathrm{j}\omega n}=\mathrm{e}^{\mathrm{j}\omega n}$，故 $H=1/(1-a\mathrm{e}^{-\mathrm{j}\omega})$。

    **结论**：一阶系统只有一个时间常数，频域带宽与时域响应速度由同一个参数控制；要同时得到陡峭选择性和快速响应，必须增加系统阶数。$\square$

## 例题

!!! example "例 7.1（对称方波的傅里叶级数系数）"
    周期为 $T$ 的方波在一个周期内满足 $x(t)=1$（$|t|<T/4$）、$x(t)=0$（$T/4<|t|<T/2$），以 $T$ 周期延拓。求其傅里叶级数系数，并写出前几项。

    ??? note "解答"
        记 $T_1=T/4$；$x$ 为偶信号。$a_0=2T_1/T=1/2$。对 $k\ne0$，

        $$a_k=\frac1T\int_{-T_1}^{T_1}\mathrm{e}^{-\mathrm{j}k\omega_0t}\,\mathrm{d}t=\frac{\sin(k\omega_0T_1)}{k\pi}=\frac{\sin(k\pi/2)}{k\pi}.$$

        偶数 $k\ne0$ 时系数为零，奇数时正负交替。由实信号的 $a_{-k}=a_k^*$，合成式化为

        $$x(t)=\frac12+\frac{2}{\pi}\cos\omega_0t-\frac{2}{3\pi}\cos3\omega_0t+\frac{2}{5\pi}\cos5\omega_0t-\cdots,$$

        其中 $\omega_0=2\pi/T$；系数按 $1/k$ 衰减，正是跳变处谐波缓慢收敛的原因。

!!! example "例 7.2（用性质求平移与微分后的系数）"
    设 $x(t)$ 周期为 $4$，$a_0=1/2$，$a_k=\sin(k\pi/2)/(k\pi)$（$k\ne0$）。求 $g(t)=x(t-1)-\frac12$ 与 $h(t)=x'(t)$ 的傅里叶系数。

    ??? note "解答"
        由时移性质，$x(t-1)$ 的系数为 $a_k\mathrm{e}^{-\mathrm{j}k(\pi/2)}$（$\omega_0=2\pi/4=\pi/2$）。常数 $-\frac12$ 只在 $k=0$ 处贡献 $-1/2$，与 $a_0=1/2$ 抵消，故

        $$d_k=\begin{cases}a_k\mathrm{e}^{-\mathrm{j}k\pi/2},&k\ne0,\\0,&k=0.\end{cases}$$

        由微分性质，$h(t)=x'(t)$ 的系数为

        $$c_k=\mathrm{j}k\omega_0a_k=\mathrm{j}k\frac{\pi}{2}\frac{\sin(k\pi/2)}{k\pi}=\frac{\mathrm{j}}{2}\sin\frac{k\pi}{2},\qquad c_0=0.$$

        平移不改变系数模，故 $|d_k|=|a_k|$；$d_0=0$ 说明 $g$ 在一个周期内均值为零，$c_0=0$ 说明周期信号导数的直流分量必为零。

!!! example "例 7.3（周期冲激串通过一阶 RC 低通）"
    周期冲激串 $x(t)=\sum_{k=-\infty}^{\infty}\delta(t-kT)$ 通过 $H(\mathrm{j}\omega)=1/(1+\mathrm{j}\omega RC)$ 的系统，求输出及其直流分量。

    ??? note "解答"
        在 $(-T/2,T/2)$ 内 $x(t)=\delta(t)$，故 $a_k=\frac1T\int_{-T/2}^{T/2}\delta(t)\mathrm{e}^{-\mathrm{j}k\omega_0t}\,\mathrm{d}t=\frac1T$，全部系数相等。由定理 6.1，

        $$y(t)=\frac1T\sum_{k=-\infty}^{\infty}\frac{\mathrm{e}^{\mathrm{j}k\omega_0t}}{1+\mathrm{j}k\omega_0RC},\qquad b_0=\frac1T.$$

        输出仍周期为 $T$，每个谐波被乘以低通增益 $1/\sqrt{1+(k\omega_0RC)^2}$ 并附加相移。$RC\to0$ 时 $H\to1$，$y\to x$；$RC\to\infty$ 时除 $k=0$ 外全部衰减，$y\to1/T$，只剩直流。

## 习题

1. 周期为 $T$ 的矩形波 $x(t)=1$（$|t|<T/6$）、$x(t)=0$（$T/6<|t|<T/2$），以 $T$ 周期延拓。求 $a_0$ 与 $a_k$，并写出前三个非零谐波的频率与合成幅度。
2. 周期为 $T$ 的信号 $x(t)$ 的傅里叶系数为 $a_k$。求 $x(2t)$ 的基波周期与系数（以 $\omega_0=2\pi/T$ 为基准），再求 $g(t)=x(t-T/4)+x(-t)$ 的系数。
3. 周期为 $N=6$ 的序列在 $0\le n\le2$ 取 $1$、在 $3\le n\le5$ 取 $0$，其余周期延拓。求 $a_k$（$k=0,\dots,5$），并用帕斯瓦尔核对平均功率。

??? note "习题答案"
    1. $T_1=T/6$，$\omega_0T_1=\pi/3$。$a_0=2T_1/T=1/3$；$k\ne0$ 时

        $$a_k=\frac{\sin(k\pi/3)}{k\pi}.$$

        $k=3,6,\dots$ 时系数为零；前三个非零谐波在 $\omega_0,2\omega_0,4\omega_0$，对应的余弦合成幅度 $2|a_k|$ 为 $\sqrt3/\pi,\ \sqrt3/(2\pi),\ \sqrt3/(4\pi)$。
    2. $x(2t)$ 的周期为 $T/2$，基波频率为 $2\omega_0$，按自身基频的系数仍为 $a_k$；若用周期 $T$ 的基频 $\omega_0$ 表示，则偶数项为 $a_{k/2}$、奇数项为 $0$。$g$ 的两个分量周期都是 $T$ 或 $T$ 的因数，公共周期为 $T$，故

        $$c_k=a_k\mathrm{e}^{-\mathrm{j}k\omega_0T/4}+a_{-k}=a_k\mathrm{e}^{-\mathrm{j}k\pi/2}+a_{-k}.$$
    3. $a_0=3/6=1/2$。对 $k\ne0$，由几何级数

        $$a_k=\frac16\sum_{n=0}^{2}\mathrm{e}^{-\mathrm{j}k\pi n/3}=\frac{\mathrm{e}^{-\mathrm{j}k\pi/3}}{6}\frac{\sin(\pi k/2)}{\sin(\pi k/6)}.$$

        具体为 $a_1=\frac13\mathrm{e}^{-\mathrm{j}\pi/3}$、$a_2=0$、$a_3=\frac16$、$a_4=0$、$a_5=\frac13\mathrm{e}^{\mathrm{j}\pi/3}$。平均功率 $(1/6)\cdot3=1/2$；系数侧 $|a_0|^2+|a_1|^2+|a_3|^2+|a_5|^2=1/4+1/9+1/36+1/9=1/2$，两者一致。

## 相关页面

- [信号与系统基本概念](basic-concepts.md)
- [LTI 系统与卷积](lti-convolution.md)
- [连续时间傅里叶变换](ctft.md)
- [离散时间傅里叶变换](dtft.md)
- [采样与重建](sampling.md)
- [拉普拉斯变换](laplace.md)
- [积分变换方法](../../math/math-physics/integral-transform.md)
- [动态电路的 s 域分析](../circuits/s-domain.md)、[系统函数与频率响应](../../electronics/analog/system-functions.md)：RC 滤波与频率响应的电路实现
