# 周期信号的傅里叶级数

周期信号可看成若干成谐波关系的复指数之和，而每个复指数都是线性时不变（LTI）系统的特征函数，系统对它的响应只是乘一个与频率有关的复增益。本页给出连续时间与离散时间傅里叶级数（Fourier series）的定义、收敛条件、性质与帕斯瓦尔定理，并用频率响应说明周期输入通过 LTI 系统时的滤波与一阶微分/差分方程。非周期信号的连续谱与复频域推广分别由相邻的变换页接手。

!!! tip "前置与后续"
    前置：[信号与系统基本概念](basic-concepts.md)（周期信号、复指数、冲激）与 [LTI 系统与卷积](lti-convolution.md)（卷积（convolution）积分/和、微分/差分方程）。后续：[连续时间傅里叶变换](ctft.md) 把周期推广到非周期，[离散时间傅里叶变换](dtft.md) 与 [采样与重建](sampling.md) 展开离散频率的 $2\pi$ 周期性，[拉普拉斯变换](laplace.md) 把频率推广到复平面；数学侧的积分变换见[积分变换方法](../../math/math-physics/integral-transform.md)。

## 1. 复指数是 LTI 系统的特征函数

**动机.** 要把任意信号拆成简单信号的叠加，这些简单信号应能拼出足够广的一类信号，而且通过 LTI 系统后形状不变。复频率 $s$ 下的指数信号 $\mathrm{e}^{st}$ 与复变量 $z$ 下的序列 $z^n$ 正具有这种性质，于是“分解—逐个乘复增益—再合成”成为频域分析的基本路线。

!!! abstract "定义 1.1（特征函数与特征值）"
    设 LTI 系统的零状态响应为 $y(t)$（离散为 $y[n]$）。若输入 $x(t)$ 满足 $y(t)=\lambda x(t)$，其中 $\lambda$ 为与 $t$ 无关的复数，则称 $x(t)$ 为系统的**特征函数**（eigenfunction），$\lambda$ 为对应的**特征值**（eigenvalue）；离散情形同理，$y[n]=\lambda x[n]$。特征函数通过系统后只被缩放，形状不变。

!!! abstract "定理 1.1（复指数通过 LTI 系统的响应）"
    设连续时间 LTI 系统的单位冲激响应（impulse response）为 $h(t)$，离散时间系统的单位脉冲响应为 $h[n]$。在相应积分或求和收敛时，

    $$\mathrm{e}^{st}\longmapsto H(s)\mathrm{e}^{st},\qquad H(s)=\int_{-\infty}^{+\infty}h(t)\mathrm{e}^{-st}\,\mathrm{d}t,$$

    $$z^n\longmapsto H(z)z^n,\qquad H(z)=\sum_{n=-\infty}^{+\infty}h[n]z^{-n}.$$

    因此复指数是特征函数，特征值分别为 $H(s)$ 与 $H(z)$。

??? note "证明"
    **要证**：复指数通过 LTI 系统后仍是自身，只乘以由冲激响应决定的复常数。

    **已知**：LTI 系统的零状态响应由卷积给出，$y(t)=\int_{-\infty}^{+\infty}h(\tau)x(t-\tau)\,\mathrm{d}\tau$、$y[n]=\sum_{k=-\infty}^{+\infty}h[k]x[n-k]$；相关积分与求和收敛。

    **第一步（代入卷积）**：取 $x(t)=\mathrm{e}^{st}$，利用 $\mathrm{e}^{s(t-\tau)}=\mathrm{e}^{st}\mathrm{e}^{-s\tau}$，把 $\mathrm{e}^{st}$ 提出积分号：

    $$y(t)=\mathrm{e}^{st}\int_{-\infty}^{+\infty}h(\tau)\mathrm{e}^{-s\tau}\,\mathrm{d}\tau=H(s)\mathrm{e}^{st}.$$

    **第二步（离散情形）**：取 $x[n]=z^n$，由 $z^{n-k}=z^nz^{-k}$ 得 $y[n]=z^n\sum_kh[k]z^{-k}=H(z)z^n$。

    **结论**：$\mathrm{e}^{st}$ 与 $z^n$ 都是特征函数，特征值由 $h$ 的变换给出；推导只要求相应积分或求和收敛。$\square$

!!! abstract "定义 1.2（频率响应）"
    取 $s=\mathrm{j}\omega$、$z=\mathrm{e}^{\mathrm{j}\omega}$，得到系统对单位振幅复指数的增益

    $$H(\mathrm{j}\omega)=\int_{-\infty}^{+\infty}h(t)\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t,\qquad H(\mathrm{e}^{\mathrm{j}\omega})=\sum_{n=-\infty}^{+\infty}h[n]\mathrm{e}^{-\mathrm{j}\omega n},$$

    称**频率响应**（frequency response）。$|H|$ 为幅度增益，$\arg H$ 为相移；连续时间频率 $\omega$ 的单位为 $\mathrm{rad/s}$，离散时间频率 $\omega$ 的单位为 $\mathrm{rad}$。

## 2. 连续时间傅里叶级数

**动机.** 对周期为 $T$ 的信号，$\omega_0=2\pi/T$ 是基波角频率，而 $\mathrm{e}^{\mathrm{j}k\omega_0t}$（$k\in\mathbb{Z}$）既与 $x(t)$ 同周期，又在每个长度为 $T$ 的区间上相互正交。把 $x(t)$ 展开到这组基上，系数就由投影唯一确定。

!!! abstract "定义 2.1（连续时间谐波与系数）"
    设 $x(t)$ 周期为 $T$，$\omega_0=2\pi/T$。称 $\phi_k(t)=\mathrm{e}^{\mathrm{j}k\omega_0t}$（$k\in\mathbb{Z}$）为第 $k$ 次谐波；若 $x(t)=\sum_{k=-\infty}^{+\infty}a_k\mathrm{e}^{\mathrm{j}k\omega_0t}$，则复数 $a_k$ 称**傅里叶级数系数**（频谱系数）。

!!! abstract "定理 2.1（连续时间傅里叶级数对）"
    在收敛且可逐项积分的条件下，$x(t)$ 的系数由分析公式给出，合成与分析互为逆运算：

    $$x(t)=\sum_{k=-\infty}^{+\infty}a_k\mathrm{e}^{\mathrm{j}k\omega_0t},\qquad a_k=\frac1T\int_Tx(t)\mathrm{e}^{-\mathrm{j}k\omega_0t}\,\mathrm{d}t.$$

    前者为合成公式，后者为分析公式，积分可在任意长度为 $T$ 的区间上进行；分析式的 $1/T$ 来自周期平均，$1/(2\pi)$ 只出现在连续时间傅里叶变换的综合式，二者不可混用。

??? note "推导"
    **要证**：若级数可逐项积分（例如一致收敛），则展开系数由分析公式给出且唯一。

    **已知**：正交性 $\int_T\mathrm{e}^{\mathrm{j}m\omega_0t}\,\mathrm{d}t=T\delta_{m0}$（$m$ 为整数）；假定逐项积分合法（例如一致收敛）。

    **第一步（投影）**：合成式两边乘以 $\mathrm{e}^{-\mathrm{j}n\omega_0t}$ 并在一个周期上积分，得

    $$\int_Tx(t)\mathrm{e}^{-\mathrm{j}n\omega_0t}\,\mathrm{d}t=\sum_{k=-\infty}^{+\infty}a_k\int_T\mathrm{e}^{\mathrm{j}(k-n)\omega_0t}\,\mathrm{d}t.$$

    **第二步（用正交性）**：右边只保留 $k=n$ 项，其值为 $Ta_n$，除以 $T$ 即得分析公式；把分析公式代回合成式，由同一正交性可还原 $x(t)$，故系数唯一。

    **结论**：合成与分析互为逆运算，$a_0$ 为直流分量，$a_k$ 描述第 $k$ 次谐波的复振幅。$\square$

!!! abstract "收敛条件（Dirichlet）"
    若 $x$ 在一个周期内绝对可积（$\int_T|x(t)|\,\mathrm{d}t<\infty$）且满足狄利克雷（Dirichlet）条件（一个周期内只有有限个极大值、极小值和不连续点，且在间断点取有限值），则级数在连续点收敛于 $x(t)$，在不连续点 $t_0$ 收敛于左右极限的平均 $\frac{x(t_0^-)+x(t_0^+)}{2}$；若平方可积（$\int_T|x(t)|^2\,\mathrm{d}t<\infty$），部分和按均方收敛。

## 3. 离散时间傅里叶级数

**动机.** 离散时间复指数在频率相差 $2\pi$ 时不可区分：$\mathrm{e}^{\mathrm{j}(\omega+2\pi)n}=\mathrm{e}^{\mathrm{j}\omega n}$。并且 $\mathrm{e}^{\mathrm{j}\omega_0n}$ 以 $N$ 为周期，当且仅当 $N\omega_0=2\pi m$ 对某整数 $m$ 成立，即 $\omega_0/(2\pi)$ 为有理数。因此周期为 $N$ 的序列只有 $N$ 个不同的谐波，求和是有限项，不需要连续时间级数那样的截断收敛讨论。

!!! abstract "定义 3.1（离散时间谐波族）"
    设 $x[n]$ 周期为 $N$，$\omega_0=2\pi/N$。称 $\phi_k[n]=\mathrm{e}^{\mathrm{j}k\omega_0n}$ 为第 $k$ 次谐波；由 $\phi_{k+N}=\phi_k$，不同谐波只有 $N$ 个。

!!! abstract "定理 3.1（离散时间傅里叶级数对）"
    设 $x[n]$ 周期为 $N$，$\omega_0=2\pi/N$；$\langle N\rangle$ 表示任意连续 $N$ 个整数。则

    $$x[n]=\sum_{k=\langle N\rangle}a_k\mathrm{e}^{\mathrm{j}k\omega_0n},\qquad a_k=\frac1N\sum_{n=\langle N\rangle}x[n]\mathrm{e}^{-\mathrm{j}k\omega_0n},$$

    系数以 $N$ 为周期，$a_{k+N}=a_k$，分析式的 $1/N$ 与连续情形的 $1/T$ 对应。

??? note "推导"
    **要证**：周期为 $N$ 的序列由 $N$ 个谐波合成，且系数由分析公式给出。

    **已知**：正交性 $\sum_{n=\langle N\rangle}\mathrm{e}^{\mathrm{j}(k-r)(2\pi/N)n}=N\delta_{k-r\equiv0\ (\mathrm{mod}\ N)}$；$x[n]$ 只有 $N$ 个独立样值。

    **第一步（分析公式）**：合成式两边乘以 $\mathrm{e}^{-\mathrm{j}r\omega_0n}$ 并对一个周期求和，由正交性得 $\sum_{n=\langle N\rangle}x[n]\mathrm{e}^{-\mathrm{j}r\omega_0n}=Na_r$，除以 $N$ 即得分析公式。

    **第二步（唯一性）**：把 $a_k$ 代回合成式并交换求和，正交性使每个 $x[n]$ 的右端等于自身；$N$ 个独立样值确定 $N$ 个系数，故系数唯一。

    **结论**：离散时间级数是有限的 $N$ 项合成，不需要截断收敛讨论。$\square$

## 4. 性质、相乘与帕斯瓦尔定理

**动机.** 直接积分求系数常常繁琐；若信号由已知信号经平移、反转、相乘或微分组合而成，其系数可按简单规则得到。帕斯瓦尔（Parseval）定理进一步把时域平均功率与各次谐波功率联系起来。

!!! abstract "连续时间傅里叶级数性质"
    设 $x(t)$、$y(t)$ 周期同为 $T$，$x(t)\leftrightarrow a_k$、$y(t)\leftrightarrow b_k$，$\omega_0=2\pi/T$，则
    - 线性：$Ax(t)+By(t)\leftrightarrow Aa_k+Bb_k$；
    - 时移：$x(t-t_0)\leftrightarrow a_k\mathrm{e}^{-\mathrm{j}k\omega_0t_0}$；
    - 反转：$x(-t)\leftrightarrow a_{-k}$；
    - 共轭：$x^*(t)\leftrightarrow a_{-k}^*$，实信号满足 $a_{-k}=a_k^*$；
    - 相乘：$x(t)y(t)\leftrightarrow\sum_{l=-\infty}^{+\infty}a_lb_{k-l}$（周期卷积，periodic convolution）；
    - 微分：$x'(t)\leftrightarrow\mathrm{j}k\omega_0a_k$。

!!! abstract "离散时间傅里叶级数性质"
    设 $x[n]$、$y[n]$ 周期同为 $N$，$x[n]\leftrightarrow a_k$、$y[n]\leftrightarrow b_k$，则
    - 时移：$x[n-n_0]\leftrightarrow a_k\mathrm{e}^{-\mathrm{j}k(2\pi/N)n_0}$；
    - 反转：$x[-n]\leftrightarrow a_{-k}$；
    - 相乘：$x[n]y[n]\leftrightarrow\sum_{l=\langle N\rangle}a_lb_{k-l}$；
    - 一阶差分：$x[n]-x[n-1]\leftrightarrow\big(1-\mathrm{e}^{-\mathrm{j}k(2\pi/N)}\big)a_k$。

!!! abstract "定理 4.1（帕斯瓦尔定理）"
    设 $x(t)$ 周期为 $T$、傅里叶系数为 $a_k$，则

    $$\frac1T\int_T|x(t)|^2\,\mathrm{d}t=\sum_{k=-\infty}^{+\infty}|a_k|^2.$$

    设 $x[n]$ 周期为 $N$、系数为 $a_k$，则

    $$\frac1N\sum_{n=\langle N\rangle}|x[n]|^2=\sum_{k=\langle N\rangle}|a_k|^2.$$

    左端为平均功率；连续式带 $1/T$，离散式带 $1/N$，均无 $1/(2\pi)$。

??? note "证明"
    **要证**：连续时间平均功率等于各 $|a_k|^2$ 之和；离散式同理（积分换成求和、$T$ 换成 $N$）。

    **已知**：$x(t)=\sum_ka_k\mathrm{e}^{\mathrm{j}k\omega_0t}$ 平方可积，逐项积分合法；正交性 $\int_T\mathrm{e}^{\mathrm{j}(k-l)\omega_0t}\,\mathrm{d}t=T\delta_{kl}$。

    **第一步（展开模平方）**：$\int_T|x(t)|^2\,\mathrm{d}t=\sum_k\sum_l a_ka_l^*\int_T\mathrm{e}^{\mathrm{j}(k-l)\omega_0t}\,\mathrm{d}t$。

    **第二步（用正交性）**：只有 $k=l$ 的项保留，得 $\int_T|x|^2\,\mathrm{d}t=T\sum_k|a_k|^2$，除以 $T$ 即得；离散情形用 $\sum_{n=\langle N\rangle}\mathrm{e}^{\mathrm{j}(k-l)(2\pi/N)n}=N\delta_{kl}$ 同样得证。

    **结论**：各次谐波在一个周期内正交，平均功率为各谐波平均功率之和，没有交叉项。$\square$

## 5. 周期输入通过 LTI 系统与滤波

**动机.** 周期输入是复指数之和，而每个复指数通过 LTI 系统只乘一个频率响应值；因此输出系数等于输入系数逐频点乘以 $H$。选取 $H$ 的形状就是选择哪些谐波被保留或衰减，这就是滤波的代数含义。

!!! abstract "定理 5.1（周期输入通过 LTI 系统的输出）"
    设连续时间 LTI 系统频率响应为 $H(\mathrm{j}\omega)$，输入 $x(t)=\sum_ka_k\mathrm{e}^{\mathrm{j}k\omega_0t}$，则在零状态且 $H$ 在各谐波频率处有定义时

    $$y(t)=\sum_{k=-\infty}^{+\infty}a_kH(\mathrm{j}k\omega_0)\mathrm{e}^{\mathrm{j}k\omega_0t},\qquad b_k=a_kH(\mathrm{j}k\omega_0).$$

    离散时间系统在 $H(\mathrm{e}^{\mathrm{j}\omega})$ 有定义时，输出系数为 $b_k=a_kH(\mathrm{e}^{\mathrm{j}2\pi k/N})$。

??? note "推导"
    **要证**：输出仍是同周期信号的傅里叶级数，第 $k$ 项系数为 $a_k$ 乘 $H$ 在该谐波频率处的值。

    **已知**：定理 1.1 给出 $\mathrm{e}^{\mathrm{j}k\omega_0t}\mapsto H(\mathrm{j}k\omega_0)\mathrm{e}^{\mathrm{j}k\omega_0t}$；系统线性，响应可逐项叠加；系统处于零状态且 $H$ 在这些频点有限。

    **第一步（逐项作用）**：每个谐波 $a_k\mathrm{e}^{\mathrm{j}k\omega_0t}$ 变为 $a_kH(\mathrm{j}k\omega_0)\mathrm{e}^{\mathrm{j}k\omega_0t}$。

    **第二步（叠加）**：由线性性将各分量相加，得输出表达式及 $b_k$；离散情形取 $z_k=\mathrm{e}^{\mathrm{j}2\pi k/N}$，同理。

    **结论**：LTI 系统不产生新的谐波，只改变各次谐波的复振幅；输出与输入同周期（某些系数可能为零）。$\square$

!!! abstract "定义 5.1（滤波器分类与理想低通）"
    改变各频率分量相对大小的系统称**频率成形滤波器**（frequency-shaping filter）；几乎无衰减地通过某些频带、显著衰减其余频带的系统称**频率选择性滤波器**（frequency-selective filter）。截止频率为 $\omega_c$ 的理想低通滤波器（ideal low-pass filter）定义为

    $$H(\mathrm{j}\omega)=\begin{cases}1,&|\omega|\le\omega_c,\\0,&|\omega|>\omega_c.\end{cases}$$

理想低通的冲激响应为 $h(t)=\sin(\omega_ct)/(\pi t)$，在 $t<0$ 不为零，故非因果，不能实时实现；有限带宽会使跳变处出现振铃，频带越窄越明显。实际滤波器用通带波纹、阻带波纹与过渡带宽度描述，带宽越宽，时域上升与建立越快，两者相互制约。

## 6. 微分/差分方程与频率响应

**动机.** 实际滤波器常由微分方程或差分方程给出；把复指数输入代入方程，微分与移位分别变成乘 $\mathrm{j}\omega$ 与 $\mathrm{e}^{-\mathrm{j}\omega}$，于是频率响应可由方程系数直接读出。一阶系统只有一个时间常数，带宽与响应速度由同一参数控制。

!!! abstract "定理 6.1（一阶 RC 与一阶递归滤波器的频率响应）"
    设由电阻 $R$、电容 $C$（$R,C>0$）构成的 RC 电路以电容电压 $v_c$ 为输出满足 $RC\,\mathrm{d}v_c/\mathrm{d}t+v_c=v_s$，以电阻电压 $v_r=v_s-v_c$ 为输出；离散时间一阶递归滤波器满足 $y[n]-ay[n-1]=x[n]$（$|a|<1$）。则

    $$H_c(\mathrm{j}\omega)=\frac1{1+\mathrm{j}\omega RC},\qquad G(\mathrm{j}\omega)=\frac{\mathrm{j}\omega RC}{1+\mathrm{j}\omega RC},\qquad H_d(\mathrm{e}^{\mathrm{j}\omega})=\frac1{1-a\mathrm{e}^{-\mathrm{j}\omega}}.$$

    其中 $H_c$ 为低通，$G$ 为高通；$a>0$ 时 $H_d$ 为低通，$a<0$ 时为高通。$RC$ 或 $|a|$ 越大，通带越窄而阶跃响应（step response）越慢；要得到更陡的选择性，需增加系统阶数。

??? note "推导"
    **要证**：上述三个频率响应，以及它们对应的滤波类型。

    **已知**：定理 1.1，复指数输入 $\mathrm{e}^{\mathrm{j}\omega t}$ 的稳态输出为 $H(\mathrm{j}\omega)\mathrm{e}^{\mathrm{j}\omega t}$；离散系统 $|a|<1$ 稳定，故频率响应存在。

    **第一步（连续）**：设 $v_c=H_c\mathrm{e}^{\mathrm{j}\omega t}$、$v_s=\mathrm{e}^{\mathrm{j}\omega t}$，代入 $RC\,\mathrm{d}v_c/\mathrm{d}t+v_c=v_s$ 得 $(1+\mathrm{j}\omega RC)H_c\mathrm{e}^{\mathrm{j}\omega t}=\mathrm{e}^{\mathrm{j}\omega t}$，消去指数得 $H_c=1/(1+\mathrm{j}\omega RC)$；由 $v_r=v_s-v_c$ 得 $G=1-H_c=\mathrm{j}\omega RC/(1+\mathrm{j}\omega RC)$。

    **第二步（离散）**：设 $y[n]=H_d\mathrm{e}^{\mathrm{j}\omega n}$，利用 $y[n-1]=H_d\mathrm{e}^{\mathrm{j}\omega n}\mathrm{e}^{-\mathrm{j}\omega}$，代入差分方程得 $(1-a\mathrm{e}^{-\mathrm{j}\omega})H_d\mathrm{e}^{\mathrm{j}\omega n}=\mathrm{e}^{\mathrm{j}\omega n}$，故 $H_d=1/(1-a\mathrm{e}^{-\mathrm{j}\omega})$。

    **结论**：由方程可直接读出频率响应；$RC$ 或 $|a|$ 增大使通带变窄、时域响应变慢，单一参数同时决定两者。$\square$

## 例题

!!! example "例 7.1（对称方波的傅里叶级数系数）"
    周期为 $T$ 的信号在一个周期内满足 $x(t)=1$（$|t|<T/4$）、$x(t)=0$（$T/4<|t|<T/2$），其余按 $T$ 周期延拓。求其傅里叶级数系数，并写出前几项。

    ??? note "解答"
        **求解**：取 $T_1=T/4$，$\omega_0=2\pi/T$。$x$ 为偶信号，$a_0=\frac1T\cdot2T_1=1/2$。对 $k\ne0$，

        $$a_k=\frac1T\int_{-T_1}^{T_1}\mathrm{e}^{-\mathrm{j}k\omega_0t}\,\mathrm{d}t=\frac{\sin(k\omega_0T_1)}{k\pi}=\frac{\sin(k\pi/2)}{k\pi}.$$

        偶数 $k\ne0$ 时 $a_k=0$，奇数 $k$ 时 $a_k$ 正负交替且按 $1/k$ 衰减。由 $x$ 实且偶，$a_k$ 为实数且 $a_{-k}=a_k$，合成式为

        $$x(t)=\frac12+\frac{2}{\pi}\cos\omega_0t-\frac{2}{3\pi}\cos3\omega_0t+\frac{2}{5\pi}\cos5\omega_0t-\cdots .$$

        跳变处系数只按 $1/k$ 衰减，截断部分和出现过冲与振铃。$\square$

!!! example "例 7.2（周期冲激串通过一阶 RC 低通）"
    周期冲激串 $x(t)=\sum_{k=-\infty}^{+\infty}\delta(t-kT)$（按广义函数理解）通过 $H(\mathrm{j}\omega)=1/(1+\mathrm{j}\omega RC)$ 的系统，求输出系数与直流分量，并说明 $RC\to0$ 和 $RC\to\infty$ 的极限。

    ??? note "解答"
        **求解**：在 $(-T/2,T/2)$ 内 $x(t)=\delta(t)$，由定义 2.1，

        $$a_k=\frac1T\int_{-T/2}^{T/2}\delta(t)\mathrm{e}^{-\mathrm{j}k\omega_0t}\,\mathrm{d}t=\frac1T,\qquad \omega_0=\frac{2\pi}{T}.$$

        由定理 5.1，$b_k=a_kH(\mathrm{j}k\omega_0)=\frac{1}{T(1+\mathrm{j}k\omega_0RC)}$，故

        $$y(t)=\frac1T\sum_{k=-\infty}^{+\infty}\frac{\mathrm{e}^{\mathrm{j}k\omega_0t}}{1+\mathrm{j}k\omega_0RC},\qquad b_0=\frac1T.$$

        输出仍以 $T$ 为周期，第 $k$ 次谐波被低通增益 $1/\sqrt{1+(k\omega_0RC)^2}$ 缩放并附加相移。$RC\to0$ 时 $H\to1$、$y\to x$；$RC\to\infty$ 时除 $k=0$ 外各次谐波全部被压到零，$y\to1/T$，只剩直流。$\square$

## 习题

1. 设 $x(t)$ 周期为 $T$、傅里叶系数为 $a_k$（$\omega_0=2\pi/T$）。求 $g(t)=x(t-T/4)+x(-t)$ 与 $p(t)=x'(t)$ 的傅里叶系数。
2. 周期为 $N=6$ 的序列 $x[n]$ 在 $0\le n\le2$ 取 $1$、在 $3\le n\le5$ 取 $0$，其余按 $N$ 周期延拓。求 $a_k$（$k=0,\dots,5$），并用帕斯瓦尔定理核对平均功率。

??? note "习题答案"
    **求解**：以下按题号给出关键步骤。

    **1.** 由时移、反转与线性性质，$x(t-T/4)$ 的系数为 $a_k\mathrm{e}^{-\mathrm{j}k\omega_0T/4}=a_k\mathrm{e}^{-\mathrm{j}k\pi/2}$，$x(-t)$ 的系数为 $a_{-k}$，记 $g$ 与 $p$ 的系数分别为 $c_k$、$d_k$，则

    $$c_k=a_k\mathrm{e}^{-\mathrm{j}k\pi/2}+a_{-k},\qquad d_k=\mathrm{j}k\omega_0a_k=\mathrm{j}k\frac{2\pi}{T}a_k.$$

    **2.** $a_0=3/6=1/2$。对 $k\ne0$，由几何级数

    $$a_k=\frac16\sum_{n=0}^{2}\mathrm{e}^{-\mathrm{j}k\pi n/3}=\frac{\mathrm{e}^{-\mathrm{j}k\pi/3}}{6}\frac{\sin(\pi k/2)}{\sin(\pi k/6)}.$$

    具体为 $a_1=\frac13\mathrm{e}^{-\mathrm{j}\pi/3}$、$a_2=0$、$a_3=\frac16$、$a_4=0$、$a_5=\frac13\mathrm{e}^{\mathrm{j}\pi/3}$。平均功率 $\frac16\sum_{n=0}^{5}|x[n]|^2=\frac12$；系数侧 $\sum_{k=0}^{5}|a_k|^2=\frac14+\frac19+\frac1{36}+\frac19=\frac12$，两者一致。

## 相关页面

- [连续时间傅里叶变换](ctft.md)、[离散时间傅里叶变换](dtft.md) 与 [采样与重建](sampling.md)：把周期级数推广到非周期，并把离散频率的 $2\pi$ 周期性用于采样频谱。
- [拉普拉斯变换](laplace.md) 与 [积分变换方法](../../math/math-physics/integral-transform.md)：把频率推广到复平面，数学侧给出同类积分变换。
- [动态电路的 s 域分析](../circuits/s-domain.md)、[系统函数与频率响应](../analog/system-functions.md)：RC 低通与频率响应的电路实现。
