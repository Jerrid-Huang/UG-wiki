# 拉普拉斯变换

傅里叶变换只在虚轴上考察信号，对指数增长的信号没有定义；把复指数 $\mathrm{e}^{st}$ 中的 $s$ 从 $j\omega$ 推广为任意复数 $\sigma+j\omega$，就得到拉普拉斯变换。它通过乘以实指数 $\mathrm{e}^{-\sigma t}$ 把更广的一类信号纳入统一框架，并把卷积、微分与系统互联化成 $s$ 域中的代数运算。本页讨论双边与单边拉普拉斯变换、收敛域及其对反变换和系统性质的约束、零极点的几何求值，以及 LTI 系统的因果性与稳定性判据。

!!! tip "前置与后续"
    需要[信号与系统基本概念](basic-concepts.md)、[LTI 系统与卷积](lti-convolution.md)中的卷积与复指数特征函数，以及[连续时间傅里叶变换](ctft.md)的反演与频率响应。数学侧的同一变换从复积分和留数切入，见[拉普拉斯变换（数学物理）](../../math/math-physics/laplace-transform.md)，本页侧重信号、收敛域与系统。读完可继续[z 变换](z-transform.md)或[线性反馈系统与状态空间](feedback.md)；电路中的 s 域建模见[动态电路的 s 域分析](../circuits/s-domain.md)。

## 1. 双边拉普拉斯变换与收敛域

对 LTI 系统，输入 $\mathrm{e}^{st}$ 时输出为 $H(s)\mathrm{e}^{st}$，其中 $H(s)=\int_{-\infty}^{\infty}h(t)\mathrm{e}^{-st}\,\mathrm{d}t$。当 $s=j\omega$ 时它就是频率响应；允许 $s$ 取任意复数，等于先给信号乘上实指数 $\mathrm{e}^{-\sigma t}$ 再看傅里叶变换，因此傅里叶变换不收敛的增长信号也可能有拉普拉斯变换。

!!! abstract "定义 1.1（双边拉普拉斯变换与收敛域）"
    连续时间信号 $x(t)$ 的双边拉普拉斯变换定义为

    $$X(s)=\int_{-\infty}^{\infty}x(t)\mathrm{e}^{-st}\,\mathrm{d}t,\qquad s=\sigma+j\omega.$$

    使该积分收敛的 $s$ 的集合称为**收敛域**（region of convergence，ROC）；对普通函数，这一收敛可按绝对收敛判断。把 $s$ 取作 $\sigma+j\omega$ 后，

    $$X(\sigma+j\omega)=\int_{-\infty}^{\infty}\left[x(t)\mathrm{e}^{-\sigma t}\right]\mathrm{e}^{-j\omega t}\,\mathrm{d}t=\mathcal{F}\{x(t)\mathrm{e}^{-\sigma t}\}.$$

    若 $j\omega$ 位于 ROC 内，则 $X(j\omega)$ 就是 $x(t)$ 的傅里叶变换。

!!! abstract "定理 1.1（ROC 的带状结构）"
    若 $X(s)$ 在 $s_0=\sigma_0+j\omega_0$ 处绝对收敛，则整条竖线 $\operatorname{Re}s=\sigma_0$ 都包含在 ROC 中。因此 ROC 只由实部决定，是若干条平行于虚轴的竖带之并。

??? note "证明"
    **要证**：若 $X(s_0)$ 绝对收敛，则对任意实数 $\omega$，$s=\sigma_0+j\omega$ 也属于 ROC，从而 ROC 沿竖直方向成带。

    **已知**：(1) $s_0=\sigma_0+j\omega_0$ 在 ROC 内；(2) ROC 是使 $\int_{-\infty}^{\infty}|x(t)|\mathrm{e}^{-\sigma t}\,\mathrm{d}t<\infty$ 的 $s=\sigma+j\omega$ 的集合。

    **第一步**：计算 $s=\sigma_0+j\omega$ 时被积函数的绝对值，以检查 ROC 条件是否依赖 $\omega$：

    $$\left|x(t)\mathrm{e}^{-\sigma_0 t}\mathrm{e}^{-j\omega t}\right|=|x(t)|\mathrm{e}^{-\sigma_0 t}.$$

    **第二步**：上式右端与 $\omega$ 无关，由 (1) 它可积；由 (2) 可知 $s$ 属于 ROC。

    **结论**：ROC 中任意一点的整条竖直平移线仍在 ROC 内，故 ROC 由与 $j\omega$ 轴平行的竖带组成。 $\square$

!!! abstract "定理 1.2（ROC 的形状与极点）"
    对绝对收敛的拉普拉斯变换：(1) 有限持续期信号（绝对可积）的 ROC 为整个 $s$ 平面；(2) 右边信号的 ROC 是某个右半平面，左边信号的是某个左半平面，双边信号的是夹在两条竖线之间的带状区域；(3) 有理 $X(s)$ 的 ROC 不包含任何极点，边界由极点或无限远点决定；(4) 对有理变换，右边信号的 ROC 在最右极点右侧，左边信号的 ROC 在最左极点左侧。

例如 $\mathrm{e}^{-at}u(t)$ 与 $-\mathrm{e}^{-at}u(-t)$ 的变换代数式都是 $1/(s+a)$，但前者的 ROC 为 $\operatorname{Re}s>-a$，后者为 $\operatorname{Re}s<-a$。因此一个有理变换必须同时给出零极点图与 ROC 才能唯一确定信号，代数表示式本身会丢失左右边的信息。若 ROC 包含 $j\omega$ 轴，则信号的傅里叶变换存在；否则 $X(j\omega)$ 虽可由代数式延拓计算，却不再等于傅里叶变换。

## 2. 拉普拉斯变换的性质

拉普拉斯变换的价值在于把时域运算代数化；与此同时，每条性质都说明 ROC 如何变化。下面的 ROC 记为 $R$，线性组合与乘积的 ROC 至少是相应 ROC 的交集，零极点相消时交集还可能扩大。

!!! abstract "定理 2.1（基本运算性质）"
    设 $x(t)\leftrightarrow X(s)$、$x_k(t)\leftrightarrow X_k(s)$，ROC 分别为 $R$、$R_k$。则：(1) 线性 $ax_1+bx_2\leftrightarrow aX_1+bX_2$，ROC 包含 $R_1\cap R_2$；(2) 时移 $x(t-t_0)\leftrightarrow \mathrm{e}^{-st_0}X(s)$，ROC 为 $R$；(3) $s$ 域平移 $\mathrm{e}^{s_0t}x(t)\leftrightarrow X(s-s_0)$，ROC 为 $R+\operatorname{Re}s_0$；(4) 时域尺度 $x(at)\leftrightarrow \frac{1}{|a|}X(s/a)$，ROC 为 $\{s:s/a\in R\}$（$a$ 为负时还关于虚轴反转）；(5) 共轭 $x^*(t)\leftrightarrow X^*(s^*)$，实信号的零极点共轭成对；(6) 卷积 $x_1*x_2\leftrightarrow X_1X_2$，ROC 包含 $R_1\cap R_2$。

!!! abstract "定理 2.2（时域微分与积分）"
    设 $x(t)\leftrightarrow X(s)$，ROC 为 $R$。则 $\frac{\mathrm{d}x(t)}{\mathrm{d}t}\leftrightarrow sX(s)$，ROC 包含 $R$；$\frac{\mathrm{d}^n x(t)}{\mathrm{d}t^n}\leftrightarrow s^nX(s)$，ROC 包含 $R$；且 $\int_{-\infty}^{t}x(\tau)\,\mathrm{d}\tau\leftrightarrow X(s)/s$，ROC 包含 $R\cap\{\operatorname{Re}s>0\}$。微分后的 ROC 可因 $s=0$ 处极点被抵消而扩大；积分后的 ROC 还需与 $\operatorname{Re}s>0$ 相交。

!!! abstract "定理 2.3（$s$ 域微分、初值与终值定理）"
    设 $x(t)\leftrightarrow X(s)$，ROC 为 $R$。则 $-tx(t)\leftrightarrow X'(s)$，ROC 为 $R$；一般 $t^nx(t)\leftrightarrow(-1)^nX^{(n)}(s)$。若 $t<0$ 时 $x(t)=0$ 且 $t=0$ 处不含冲激或高阶奇异函数，则 $x(0^+)=\lim_{s\to\infty}sX(s)$；若 $sX(s)$ 除原点可能的一阶极点外全部极点都在左半平面，则 $\lim_{t\to\infty}x(t)=\lim_{s\to0}sX(s)$。

初值定理与终值定理常用于检验部分分式结果。时移性质给出 $\delta(t-T)\leftrightarrow \mathrm{e}^{-sT}$，$s$ 域微分给出 $t\mathrm{e}^{-at}u(t)\leftrightarrow 1/(s+a)^2$，这些都是部分分式展开时的基本变换对。

## 3. 拉普拉斯反变换

给定 $X(s)$ 与 ROC 后，反变换在理论上是一条复平面上的围线积分；对有理函数，实际做法是部分分式展开并让 ROC 决定每一项取左向还是右向。数学物理中的同一公式通常从留数计算出发，而这里的重点是 ROC 如何把同一个代数式分成不同的时域信号。

!!! abstract "定理 3.1（反演公式）"
    设 $\sigma$ 位于 $X(s)$ 的 ROC 内，则

    $$x(t)=\frac{1}{2\pi j}\int_{\sigma-j\infty}^{\sigma+j\infty}X(s)\mathrm{e}^{st}\,\mathrm{d}s.$$

    积分沿平行于虚轴的直线进行，且可在 ROC 内平移，结果不变。

??? note "推导"
    **要证**：上述围线积分等于 $x(t)$。

    **已知**：(1) $X(\sigma+j\omega)=\mathcal{F}\{x(t)\mathrm{e}^{-\sigma t}\}$；(2) $\sigma+j\omega$ 属于 ROC；(3) 傅里叶反演公式。

    **第一步**：令 $g(t)=x(t)\mathrm{e}^{-\sigma t}$，把 $X(\sigma+j\omega)$ 认作 $g$ 的傅里叶变换，再用傅里叶反演

    $$g(t)=\frac{1}{2\pi}\int_{-\infty}^{\infty}X(\sigma+j\omega)\mathrm{e}^{j\omega t}\,\mathrm{d}\omega.$$

    **第二步**：两边乘以 $\mathrm{e}^{\sigma t}$，合并指数得 $\mathrm{e}^{(\sigma+j\omega)t}=\mathrm{e}^{st}$，再作代换 $s=\sigma+j\omega$，$\mathrm{d}s=j\,\mathrm{d}\omega$，即得结论。

    **结论**：沿 ROC 内任一条竖直直线积分都能恢复 $x(t)$；移动积分线不改变结果。 $\square$

!!! abstract "定理 3.2（部分分式与 ROC 的选边规则）"
    设 $X(s)=\sum_{i=1}^{m}\frac{A_i}{s+a_i}$ 为互异一阶极点展开。若第 $i$ 项极点在 $s=-a_i$，则：ROC 在 $-a_i$ 右侧时该项反变换为 $A_i\mathrm{e}^{-a_it}u(t)$；ROC 在 $-a_i$ 左侧时为 $-A_i\mathrm{e}^{-a_it}u(-t)$。重极点项 $A/(s+a)^k$ 在右侧 ROC 下反变换为 $A\frac{t^{k-1}}{(k-1)!}\mathrm{e}^{-at}u(t)$，左侧 ROC 下为负的对应左向信号。若分子次数不小于分母次数，先做多项式除法，多项式部分对应 $t=0$ 处的冲激及其导数。

当 ROC 为带状区域时，同一个展开式中右边极点项取右向信号、左边极点项取左向信号，反变换是双边信号。部分分式系数只由代数式决定，ROC 只决定每一项的方向；两者缺一不可。

## 4. 由零极点图对傅里叶变换进行几何求值

有理变换可以因式分解为零极点因子的乘积。把 $s$ 取在虚轴上，每个因子就是一个从零点或极点指向 $j\omega$ 的向量；向量的长度与角度把频率响应的模与相位直接画出来，适合判断通带、峰值和衰减趋势。

!!! abstract "定理 4.1（零极点图的几何求值）"
    设 $X(s)=M\frac{\prod_i(s-\beta_i)}{\prod_j(s-a_j)}$，重零极点按阶数重复计入。则在 $s=s_1$ 处

    $$|X(s_1)|=|M|\frac{\prod_i|s_1-\beta_i|}{\prod_j|s_1-a_j|},\qquad \arg X(s_1)=\arg M+\sum_i\arg(s_1-\beta_i)-\sum_j\arg(s_1-a_j).$$

    $s_1-\beta_i$ 是从零点 $\beta_i$ 指向 $s_1$ 的向量；$s_1-a_j$ 是从极点 $a_j$ 指向 $s_1$ 的向量。取 $s_1=j\omega$ 即可由零极点图读出频率响应的模与相位。

!!! abstract "定理 4.2（一阶、二阶与全通系统的频率响应形态）"
    (1) 一阶系统 $H(s)=\frac{1}{s\tau+1}$ 的极点在 $s=-1/\tau$，其频率响应模随 $|\omega|$ 单调下降，在 $\omega=1/\tau$ 处降为低频值的 $1/\sqrt{2}$，相位趋于 $-\pi/2$；(2) 二阶系统 $H(s)=\frac{\omega_n^2}{s^2+2\zeta\omega_ns+\omega_n^2}$ 在 $0<\zeta<1$ 时有一对共轭极点；当 $0<\zeta<1/\sqrt2$ 时模在 $\omega_{\max}=\omega_n\sqrt{1-2\zeta^2}$ 处出现峰，峰值 $1/(2\zeta\sqrt{1-\zeta^2})$，相对带宽约为 $2\zeta$，$\zeta$ 越小峰越尖锐；(3) 全通系统 $H(s)=\frac{s-a}{s+a}$（$a>0$）的零点与极点关于虚轴镜像，对任意 $\omega$ 有 $|H(j\omega)|=1$，只改变相位。

极点到虚轴的距离控制响应速度：极点越靠左，冲激响应衰减越快，转折频率越高；极点越靠近虚轴，频率响应在对应频率处越尖锐。几何法主要用于看出趋势和估计峰值、带宽，精细数值仍由代数式计算。

## 5. 用拉普拉斯变换分析与表征 LTI 系统

卷积性质把时域卷积化为 $s$ 域乘法，于是 LTI 系统可以用系统函数表示。系统函数的零极点与 ROC 同时编码了频率响应、因果性和稳定性，这是拉普拉斯方法在系统分析中的核心。

!!! abstract "定义 5.1（系统函数）"
    对单位冲激响应为 $h(t)$ 的 LTI 系统，其系统函数定义为 $H(s)=\mathcal{L}\{h(t)\}$，输入输出满足 $Y(s)=H(s)X(s)$（ROC 至少包含 $H$ 与 $X$ 的 ROC 的交集）。若 $s$ 在 ROC 内，$\mathrm{e}^{st}$ 是特征函数，输出为 $H(s)\mathrm{e}^{st}$；当 $j\omega$ 在 ROC 内时 $H(j\omega)$ 为频率响应。

!!! abstract "定理 5.1（因果性判据）"
    因果 LTI 系统满足 $h(t)=0$（$t<0$），因此 $h$ 为右边信号，其 ROC 是某个右半平面。反过来，ROC 在右半平面只保证 $h$ 为右边信号，不保证因果。若 $H(s)$ 是有理的，则因果性等价于 ROC 位于最右极点的右侧（无有限极点时 ROC 为整个平面）；反因果对应 ROC 位于最左极点左侧。

!!! abstract "定理 5.2（稳定性判据）"
    LTI 系统 BIBO 稳定当且仅当 $h(t)$ 绝对可积，也当且仅当 $H(s)$ 的 ROC 包含 $j\omega$ 轴。对具有有理系统函数的因果系统，这等价于全部极点位于左半平面 $\operatorname{Re}s<0$。

!!! abstract "定理 5.3（由微分方程求系统函数）"
    若 LTI 系统由 $\sum_{k=0}^{N}a_k\frac{\mathrm{d}^k y}{\mathrm{d}t^k}=\sum_{k=0}^{M}b_k\frac{\mathrm{d}^k x}{\mathrm{d}t^k}$ 描述且在初始松弛条件下，则

    $$H(s)=\frac{\sum_{k=0}^{M}b_ks^k}{\sum_{k=0}^{N}a_ks^k}.$$

    其零点为分子多项式的根，极点为分母多项式的根。微分方程本身不确定 ROC；还需因果性或稳定性等信息来选定 ROC。

!!! abstract "定理 5.4（互联与方框图）"
    两个 LTI 系统并联时 $H=H_1+H_2$，级联时 $H=H_1H_2$；负反馈互联 $H=H_1/(1+H_1H_2)$。由此可以用积分器 $1/s$、加法器和乘法器构造方框图；同一有理 $H(s)$ 可写成直接型、级联型或并联型，它们对应不同的实现结构与状态变量。

反馈公式的详细推导与稳定性分析见[线性反馈系统与状态空间](feedback.md)与[反馈放大电路](../../electronics/analog/feedback.md)；频率响应与电路网络的对应见[系统函数与频率响应](../../electronics/analog/system-functions.md)与[频率响应与谐振](../circuits/frequency-resonance.md)。

## 6. 单边拉普拉斯变换与初值问题

双边变换需要知道信号的全部历史；分析在 $t=0^-$ 带有非零初始条件的因果系统时，只关心 $t\ge0$ 的单边变换更方便。区别集中在微分性质多出的初始值项上。

!!! abstract "定义 6.1（单边拉普拉斯变换）"
    连续时间信号 $x(t)$ 的单边拉普拉斯变换定义为 $\mathcal{L}_+\{x(t)\}=\int_{0^-}^{\infty}x(t)\mathrm{e}^{-st}\,\mathrm{d}t$，积分下限取 $0^-$ 以包含 $t=0$ 处的冲激。它等于 $x(t)u(t)$ 的双边变换，因此其 ROC 必为某个右半平面；对在 $t<0$ 为零的信号，单边与双边变换一致。

!!! abstract "定理 6.1（单边微分性质）"
    设 $x(t)$ 的单边变换为 $\mathcal{X}(s)$。则 $\mathcal{L}_+\{x'(t)\}=s\mathcal{X}(s)-x(0^-)$；$\mathcal{L}_+\{x''(t)\}=s^2\mathcal{X}(s)-sx(0^-)-x'(0^-)$；一般地，$x^{(n)}$ 的单边变换为 $s^n\mathcal{X}(s)-\sum_{k=0}^{n-1}s^{n-1-k}x^{(k)}(0^-)$。

??? note "证明"
    **要证**：$\mathcal{L}_+\{x'(t)\}=s\mathcal{X}(s)-x(0^-)$。

    **已知**：(1) $\mathcal{X}(s)=\int_{0^-}^{\infty}x(t)\mathrm{e}^{-st}\,\mathrm{d}t$；(2) $x$ 在 $[0,\infty)$ 上分段连续可微，$x'$ 分段连续；(3) $s$ 位于单边变换的 ROC 内，故 $\mathrm{e}^{-st}x(t)\to0$（$t\to\infty$）。

    **第一步**：对 $\int_{0^-}^{\infty}x'(t)\mathrm{e}^{-st}\,\mathrm{d}t$ 分部积分，以便把导数从 $x'$ 移到 $x$ 上：

    $$\int_{0^-}^{\infty}x'(t)\mathrm{e}^{-st}\,\mathrm{d}t=\left[x(t)\mathrm{e}^{-st}\right]_{0^-}^{\infty}+s\int_{0^-}^{\infty}x(t)\mathrm{e}^{-st}\,\mathrm{d}t.$$

    **第二步**：由 (2)(3)，上边界项为零，下边界项为 $x(0^-)$；后一积分为 $\mathcal{X}(s)$。重复应用可得高阶公式。

    **结论**：$\mathcal{L}_+\{x'(t)\}=s\mathcal{X}(s)-x(0^-)$，高阶公式由迭代得到。 $\square$

单边变换的时移性质为 $\mathcal{L}_+\{x(t-t_0)u(t-t_0)\}=\mathrm{e}^{-st_0}\mathcal{X}(s)$（$t_0>0$）；卷积性质只在两个信号都在 $t<0$ 为零时成立。初值定理与终值定理对单边变换同样适用。

!!! abstract "定理 6.2（用单边变换求解初值问题）"
    对初始条件非零的常系数线性微分方程取单边变换后，$Y(s)=\mathcal{Y}_{zi}(s)+\mathcal{Y}_{zs}(s)$：**零输入响应**由初始条件产生（令输入为零），**零状态响应**由 $H(s)X(s)$ 产生（令初始条件为零）；总响应为两者叠加，最后对每一项按 ROC 取反变换。

## 例题

!!! example "例 7.1（双边信号的变换与收敛域）"
    求 $x(t)=\mathrm{e}^{-t}u(t)+\mathrm{e}^{2t}u(-t)$ 的双边拉普拉斯变换及其 ROC，并判断其傅里叶变换是否存在。

??? note "解答"
    对右边项 $\mathrm{e}^{-t}u(t)\leftrightarrow\frac{1}{s+1}$，ROC 为 $\operatorname{Re}s>-1$。对左边项，利用 $-\mathrm{e}^{-at}u(-t)\leftrightarrow\frac{1}{s+a}$（ROC $\operatorname{Re}s<-a$），取 $a=-2$ 得

    $$\mathrm{e}^{2t}u(-t)\leftrightarrow-\frac{1}{s-2},\qquad \operatorname{Re}s<2.$$

    两项 ROC 的交为 $-1<\operatorname{Re}s<2$，所以

    $$X(s)=\frac{1}{s+1}-\frac{1}{s-2}=\frac{-3}{(s+1)(s-2)},\qquad -1<\operatorname{Re}s<2.$$

    该带状区域包含 $j\omega$ 轴，故 $x(t)$ 的傅里叶变换存在。

!!! example "例 7.2（重极点与 ROC 选边）"
    已知 $X(s)=\frac{2s+5}{(s+1)^2}$。分别求 ROC 为 $\operatorname{Re}s>-1$ 与 $\operatorname{Re}s<-1$ 时的反变换。

??? note "解答"
    先作部分分式展开：

    $$\frac{2s+5}{(s+1)^2}=\frac{2}{s+1}+\frac{3}{(s+1)^2}.$$

    ROC 为 $\operatorname{Re}s>-1$ 时两项均为右向：

    $$x(t)=\left(2+3t\right)\mathrm{e}^{-t}u(t).$$

    ROC 为 $\operatorname{Re}s<-1$ 时两项均为左向，取负号并换成 $u(-t)$：

    $$x(t)=-\left(2+3t\right)\mathrm{e}^{-t}u(-t).$$

!!! example "例 7.3（零极点图、因果性与微分方程）"
    某 LTI 系统的系统函数为 $H(s)=\frac{s-1}{(s+1)(s-2)}$。就所有可能的 ROC 讨论因果性与稳定性，并用零极点图说明 $|H(j\omega)|$ 的定性形状。

??? note "解答"
    极点为 $s=-1,2$，零点为 $s=1$。三种 ROC：

    - $\operatorname{Re}s>2$：$h(t)=\left(\frac{2}{3}\mathrm{e}^{-t}+\frac{1}{3}\mathrm{e}^{2t}\right)u(t)$，因果但不稳定；
    - $-1<\operatorname{Re}s<2$：$h(t)=\frac{2}{3}\mathrm{e}^{-t}u(t)-\frac{1}{3}\mathrm{e}^{2t}u(-t)$，非因果但稳定；
    - $\operatorname{Re}s<-1$：$h(t)=-\left(\frac{2}{3}\mathrm{e}^{-t}+\frac{1}{3}\mathrm{e}^{2t}\right)u(-t)$，反因果且不稳定。

    只有中间 ROC 包含 $j\omega$ 轴，因此只有它稳定。极点 $s=2$ 在右半平面，说明无论如何选 ROC，都不能让系统同时因果且稳定。几何上，零点 $s=1$ 与极点 $s=-1$ 关于虚轴镜像，对任意 $\omega$ 二者到 $j\omega$ 的向量长度相等而抵消，剩下极点 $s=2$ 的贡献：

    $$|H(j\omega)|=\frac{1}{\sqrt{\omega^2+4}},$$

    从 $\omega=0$ 时的 $1/2$ 单调下降到零。

## 习题

!!! question "习题 1"
    求 $x(t)=\mathrm{e}^{-2t}u(t)-\mathrm{e}^{-t}u(-t)$ 的双边拉普拉斯变换与 ROC，并说明其傅里叶变换是否存在。

??? note "习题答案"
    $\mathrm{e}^{-2t}u(t)\leftrightarrow\frac{1}{s+2}$，ROC 为 $\operatorname{Re}s>-2$；$-\mathrm{e}^{-t}u(-t)\leftrightarrow\frac{1}{s+1}$，ROC 为 $\operatorname{Re}s<-1$。交集为 $-2<\operatorname{Re}s<-1$，故

    $$X(s)=\frac{1}{s+2}+\frac{1}{s+1}=\frac{2s+3}{(s+2)(s+1)},\qquad -2<\operatorname{Re}s<-1.$$

    该 ROC 不包含 $j\omega$ 轴，所以 $x(t)$ 的傅里叶变换不存在。

!!! question "习题 2"
    对 $X(s)=\frac{1}{(s+1)(s+2)}$，分别求 ROC 为 (a) $\operatorname{Re}s>-1$、(b) $-2<\operatorname{Re}s<-1$、(c) $\operatorname{Re}s<-2$ 时的反变换。

??? note "习题答案"
    $X(s)=\frac{1}{s+1}-\frac{1}{s+2}$。

    (a) $(\mathrm{e}^{-t}-\mathrm{e}^{-2t})u(t)$；

    (b) $-\mathrm{e}^{-t}u(-t)-\mathrm{e}^{-2t}u(t)$；

    (c) $(-\mathrm{e}^{-t}+\mathrm{e}^{-2t})u(-t)$。

!!! question "习题 3"
    求解初值问题 $y''(t)+3y'(t)+2y(t)=0$，$y(0^-)=1$，$y'(0^-)=-1$，并指出其零输入响应。

??? note "习题答案"
    设 $\mathcal{Y}(s)$ 为 $y(t)$ 的单边变换，对方程取单边变换：

    $$\left[s^2\mathcal{Y}-s+1\right]+3\left[s\mathcal{Y}-1\right]+2\mathcal{Y}=0,$$

    整理得 $(s^2+3s+2)\mathcal{Y}=s+2$，即 $\mathcal{Y}(s)=\frac{1}{s+1}$。所以

    $$y(t)=\mathrm{e}^{-t}u(t).$$

    输入为零，故这全部是零输入响应。

## 相关页面

- 连续时间变换与数学工具：[连续时间傅里叶变换](ctft.md)、[拉普拉斯变换（数学物理）](../../math/math-physics/laplace-transform.md)、[积分变换方法](../../math/math-physics/integral-transform.md)、[复分析](../../math/math-physics/complex.md)；
- 离散时间对应与采样：[z 变换](z-transform.md)、[离散时间傅里叶变换](dtft.md)、[采样与重建](sampling.md)、[数模与模数转换](../../electronics/digital/adc-dac.md)；
- 系统性质与实现：[LTI 系统与卷积](lti-convolution.md)、[线性反馈系统与状态空间](feedback.md)、[系统函数与频率响应](../../electronics/analog/system-functions.md)；
- 电路与算法：[动态电路的 s 域分析](../circuits/s-domain.md)、[频率响应与谐振](../circuits/frequency-resonance.md)、[暂态分析](../circuits/transient-analysis.md)、[多项式与快速傅里叶变换](../../algo/fft.md)。
