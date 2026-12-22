# z 变换

离散时间傅里叶变换只在单位圆 $|z|=1$ 上观察序列；把复指数 $z^n$ 中的 $z$ 放宽为复数 $r\mathrm{e}^{\mathrm{j}\omega}$，就得到 z 变换。它相当于序列先乘实指数 $r^{-n}$ 再作离散时间傅里叶变换，因而能处理傅里叶变换不收敛的指数序列，并把差分方程、卷积与系统互联化为代数运算。本页讨论双边与单边 z 变换、收敛域的圆环结构、反变换、单位圆上的几何求值，以及线性时不变（LTI）系统的因果性与稳定性判据。

!!! tip "前置与后续"
    前置：[信号与系统基本概念](basic-concepts.md)、[离散时间傅里叶变换](dtft.md)与[采样与重建](sampling.md)中的离散序列与频率响应。连续时间对照见[拉普拉斯变换](laplace.md)，数学侧见[拉普拉斯变换（数学物理）](../../math/math-physics/laplace-transform.md)。后续：[线性反馈系统与状态空间](feedback.md)、[多项式与快速傅里叶变换](../../cs/algo/fft.md)；电路 s 域见[动态电路的 s 域分析](../circuits/s-domain.md)。

## 1. 双边 z 变换与收敛域

对单位脉冲响应（impulse response）为 $h[n]$ 的离散时间 LTI 系统，若 $z$ 使 $H(z)=\sum_{n=-\infty}^{\infty}h[n]z^{-n}$ 收敛，则输入 $z^n$ 时输出为 $H(z)z^n$。若单位圆在收敛域内，取 $z=\mathrm{e}^{\mathrm{j}\omega}$ 得频率响应（frequency response）；让 $z$ 取任意复数，相当于先对序列乘实指数 $r^{-n}$ 再看离散时间傅里叶变换。

!!! abstract "定义 1.1（双边 z 变换与收敛域）"
    离散时间序列 $x[n]$ 的双边 z 变换定义为

    $$X(z)=\sum_{n=-\infty}^{\infty}x[n]z^{-n},\qquad z=r\mathrm{e}^{\mathrm{j}\omega},$$

    其中 $r=|z|>0$，$\omega=\arg z$ 为离散频率（单位 $\mathrm{rad}$）。使级数绝对收敛的 $z$ 的集合称为**收敛域**（region of convergence，ROC）。取 $z=r\mathrm{e}^{\mathrm{j}\omega}$ 后，

    $$X(r\mathrm{e}^{\mathrm{j}\omega})=\sum_{n=-\infty}^{\infty}\left\{x[n]r^{-n}\right\}\mathrm{e}^{-\mathrm{j}\omega n},$$

    这正是序列 $x[n]r^{-n}$ 的离散时间傅里叶变换。当 $r=1$（即 $|z|=1$）时，若该圆在 ROC 内，则 $X(\mathrm{e}^{\mathrm{j}\omega})$ 就是 $x[n]$ 的离散时间傅里叶变换。

!!! abstract "定理 1.1（ROC 的圆环结构）"
    若 $X(z)$ 在 $|z|=r_0$ 上绝对收敛，则整个圆周 $|z|=r_0$ 都在 ROC 内；ROC 由以原点为中心的圆环组成，只取决于 $|z|$。

??? note "证明"
    **要证**：ROC 只取决于 $|z|$，且其半径集合为区间。

    **已知**：$\sum_{n=-\infty}^{\infty}|x[n]|r_0^{-n}<\infty$；ROC 为使 $\sum_n|x[n]|r^{-n}<\infty$ 的 $z=r\mathrm{e}^{\mathrm{j}\omega}$ 的集合。

    **第一步**：对任意 $\omega$，$\left|x[n]r_0^{-n}\mathrm{e}^{-\mathrm{j}\omega n}\right|=|x[n]|r_0^{-n}$ 与 $\omega$ 无关，故整圆 $|z|=r_0$ 在 ROC 内。

    **第二步**：若 $r_1<r_2<r_3$ 且 $r_1,r_3$ 在 ROC 内，把级数按 $n\ge0$ 与 $n<0$ 拆分：前者由 $r_1$ 控制，后者由 $r_3$ 控制，故 $r_2$ 也在 ROC 内；ROC 的半径集合是区间。

    **结论**：ROC 是以原点为中心的圆环（可退化为圆盘或圆外区域）。 $\square$

ROC 的形状由支撑决定：有限长序列的 ROC 为整个 $z$ 平面（至多除去 $0,\infty$）；右边序列在某个圆外，左边序列在某个圆内，双边序列为圆环 $r_1<|z|<r_2$。有理 $X(z)$ 的 ROC 不含极点，边界由极点或 $0,\infty$ 决定；右边有理序列的 ROC 在最外层（模最大）极点之外，左边在最内层（模最小）非零极点之内，因果序列（$n<0$ 时为零）还包含 $\infty$。

例如 $a^nu[n]\leftrightarrow 1/(1-az^{-1})$、ROC 为 $|z|>|a|$（$a$ 为复数，$u[n]$ 为单位阶跃序列），而 $-a^nu[-n-1]$ 代数式相同、ROC 为 $|z|<|a|$；故必须同时给出代数式与 ROC。

## 2. z 变换的性质

z 变换的性质与拉普拉斯变换既有平行也有差别：时移会在 $z=0$ 或 $z=\infty$ 处加入或除去零极点，时间反转对应 ROC 取倒数。下面用 $R$ 表示 ROC；线性组合与乘积的 ROC 至少是相应 ROC 的交集。

!!! abstract "性质（基本运算与 ROC 变化）"
    设 $x[n]\leftrightarrow X(z)$、$x_k[n]\leftrightarrow X_k(z)$，ROC 分别为 $R$、$R_k$。则：
    - 线性：对常数 $a,b$，$ax_1+bx_2\leftrightarrow aX_1+bX_2$，ROC 包含 $R_1\cap R_2$；
    - 时移：对整数 $n_0$，$x[n-n_0]\leftrightarrow z^{-n_0}X(z)$，ROC 为 $R$，但 $z=0$ 或 $\infty$ 可能被加入或除去；
    - $z$ 域尺度：对 $z_0\ne0$，$z_0^nx[n]\leftrightarrow X(z/z_0)$，ROC 为 $|z_0|R=\{|z_0|z:z\in R\}$；
    - 时间反转：$x[-n]\leftrightarrow X(1/z)$，ROC 为 $1/R=\{1/z:z\in R\}$；
    - 共轭：$x^*[n]\leftrightarrow X^*(z^*)$，ROC 为 $R$（$^*$ 表示复共轭），实序列的零极点共轭成对；
    - 卷积：$x_1*x_2\leftrightarrow X_1X_2$（$*$ 表示卷积），ROC 包含 $R_1\cap R_2$；
    - 差分与累加：$x[n]-x[n-1]\leftrightarrow(1-z^{-1})X(z)$，ROC 至少为 $R\cap\{|z|>0\}$；$\sum_{k=-\infty}^{n}x[k]\leftrightarrow X(z)/(1-z^{-1})$，ROC 至少为 $R\cap\{|z|>1\}$；
    - $z$ 域微分：$nx[n]\leftrightarrow -z\,\mathrm{d}X(z)/\mathrm{d}z$，ROC 为 $R$；
    - 初值定理：若 $n<0$ 时 $x[n]=0$，则 $x[0]=\lim_{z\to\infty}X(z)$。

一次差分与累加分别是微分与积分的离散对应；卷积性质给出 $Y(z)=H(z)X(z)$（$Y$ 为输出 $y[n]$ 的 z 变换）。

初值定理直接来自定义：$n<0$ 为零时 $X(z)=\sum_{n\ge0}x[n]z^{-n}$，$z\to\infty$ 只留下 $x[0]$；因此因果有理序列的分子阶数不能高于分母阶数。

## 3. z 反变换与选边规则

z 反变换的理论形式是围线积分

$$x[n]=\frac{1}{2\pi \mathrm{j}}\oint_{|z|=r}X(z)z^{n-1}\,\mathrm{d}z,$$

积分沿逆时针方向绕圆 $|z|=r$ 一周，且 $r$ 在 ROC 内；对有理函数，实际做法是部分分式展开或长除法，再由 ROC 决定每一项取左向还是右向。代数式只给出零极点，ROC 才决定序列的方向。

!!! abstract "定理 3.1（部分分式的选边规则）"
    设 $X(z)=\sum_{i=1}^{m}\frac{A_i}{1-a_iz^{-1}}$，极点为 $z=a_i$。若 ROC 位于该极点圆外（即 ROC 中 $|z|>|a_i|$），第 $i$ 项反变换为 $A_ia_i^nu[n]$；若 ROC 位于该极点圆内（即 ROC 中 $|z|<|a_i|$），则为 $-A_ia_i^nu[-n-1]$。因此：ROC 在最外层（模最大）极点之外（右边、因果系统）时全部项取右向，在最内层（模最小）非零极点之内（左边、反因果）时全部项取左向；圆环 ROC 中，模不超过内半径的极点项取右向，模不小于外半径的取左向。

??? note "证明"
    **要证**：当 $|z|>|a_i|$ 时，$1/(1-a_iz^{-1})\leftrightarrow a_i^nu[n]$；当 $|z|<|a_i|$ 时，其反变换为 $-a_i^nu[-n-1]$。

    **已知**：几何级数 $\sum_{n=0}^{\infty}(a_iz^{-1})^n$ 在 $|a_iz^{-1}|<1$ 即 $|z|>|a_i|$ 时收敛；$\sum_{n=1}^{\infty}(a_i^{-1}z)^n$ 在 $|z|<|a_i|$ 时收敛。

    **第一步**：在 $|z|>|a_i|$ 的 ROC 内按几何级数展开

    $$\frac{1}{1-a_iz^{-1}}=\sum_{n=0}^{\infty}a_i^n z^{-n},$$

    由 $z^{-n}$ 的系数读出 $x[n]=a_i^nu[n]$。

    **第二步**：在 $|z|<|a_i|$ 的 ROC 内改用正向幂展开：

    $$\frac{1}{1-a_iz^{-1}}=-\sum_{n=1}^{\infty}a_i^{-n}z^n,$$

    令 $m=-n$ 得系数 $x[n]=-a_i^nu[-n-1]$。

    **结论**：同一代数式的方向由 ROC 决定；各项相加即得部分分式规则。 $\square$

长除法直接读出系数：$X(z)=\sum_{n=-\infty}^{\infty}x[n]z^{-n}$ 中 $z^{-n}$ 的系数就是 $x[n]$。ROC 在 $|z|$ 较大处时按 $z^{-1}$ 的非负幂展开，在 $|z|$ 较小时按 $z$ 的正幂展开。例如 $1/(1-az^{-1})$ 在 $|z|>|a|$ 时为 $1+az^{-1}+\cdots$，对应 $a^nu[n]$；在 $|z|<|a|$ 时为 $-a^{-1}z-\cdots$，对应 $-a^nu[-n-1]$。若 ROC 不含单位圆，离散时间傅里叶变换不收敛，但 z 变换仍存在。

## 4. 零极点与频率响应：单位圆几何

离散频率响应只在单位圆上取值：$z=r\mathrm{e}^{\mathrm{j}\omega}$ 中取 $r=1$ 得 $z=\mathrm{e}^{\mathrm{j}\omega}$。由于 $\mathrm{e}^{-\mathrm{j}(\omega+2\pi)n}=\mathrm{e}^{-\mathrm{j}\omega n}$，离散频率响应以 $2\pi$ 为周期，与连续时间不同；$r$ 记录实指数加权后的收敛情况，只有 ROC 含单位圆时 $H(\mathrm{e}^{\mathrm{j}\omega})$ 才是频率响应。

!!! abstract "公式（单位圆上的几何求值）"
    设 $X(z)=M\frac{\prod_i(z-\beta_i)}{\prod_j(z-a_j)}$，重零极点按阶数重复计入。在 $z=z_1$ 处

    $$|X(z_1)|=|M|\frac{\prod_i|z_1-\beta_i|}{\prod_j|z_1-a_j|},\qquad \arg X(z_1)=\arg M+\sum_i\arg(z_1-\beta_i)-\sum_j\arg(z_1-a_j).$$

    取 $z_1=\mathrm{e}^{\mathrm{j}\omega}$，$z_1-\beta_i$ 与 $z_1-a_j$ 分别是从零点、极点指向单位圆上 $\mathrm{e}^{\mathrm{j}\omega}$ 的向量；若 ROC 包含单位圆，该式给出离散时间频率响应的模与相位。

实系数因果一阶系统 $H(z)=1/(1-az^{-1})$（$|a|<1$）的极点为 $z=a$、零点为 $z=0$；$|H(\mathrm{e}^{\mathrm{j}\omega})|=1/|\mathrm{e}^{\mathrm{j}\omega}-a|$，$0<a<1$ 时在 $\omega=0$ 处最大，$a$ 越接近 $1$ 峰越尖锐，$a<0$ 时峰移到 $\omega=\pi$ 附近。因果二阶系统 $H(z)=1/(1-2r\cos\theta\,z^{-1}+r^2z^{-2})$（$0<r<1$）的极点为 $r\mathrm{e}^{\pm\mathrm{j}\theta}$；此时在 $\omega\approx\theta$ 附近出现峰值，$r$ 越接近 $1$ 峰越窄，峰以 $2\pi$ 为周期重复。

极点越靠近原点，单位脉冲响应衰减越快、频率响应越平坦；几何法只作定性估计，精确设计仍需数值计算。

## 5. 系统函数、因果性与稳定性

卷积性质给出 $Y(z)=H(z)X(z)$，于是差分方程、系统互联和频率响应都可以在 $z$ 域中处理。单位圆是否在 ROC 内回答稳定性，ROC 是否在最外层极点之外回答因果性；“极点全在单位圆内”只在已确认因果时才给出稳定性，前提不能混用。

!!! abstract "定义 5.1（系统函数）"
    对单位脉冲响应为 $h[n]$ 的 LTI 系统，其系统函数（system function）定义为 $H(z)=\sum_{n=-\infty}^{\infty}h[n]z^{-n}$，输入输出满足 $Y(z)=H(z)X(z)$（ROC 至少含 $H$ 与 $X$ 的 ROC 交集）。若 $z$ 在 ROC 内，$z^n$ 是特征函数，输出为 $H(z)z^n$；ROC 含单位圆时 $H(\mathrm{e}^{\mathrm{j}\omega})$ 为频率响应。

!!! abstract "判据（因果性与稳定性）"
    (1) 因果性：LTI 系统因果当且仅当 $h[n]=0$（$n<0$），这等价于 $H(z)$ 的 ROC 是某圆外部且含 $z=\infty$。若 $H(z)$ 是有理的（先约去公因子），写成 $z$ 的多项式之比后，因果性等价于 ROC 在最外层极点之外且分子阶数不大于分母阶数；反因果对应 ROC 在最内层极点之内且含 $z=0$。
    (2) 稳定性：LTI 系统有界输入有界输出（BIBO）稳定当且仅当 $h[n]$ 绝对可和，也当且仅当 $H(z)$ 的 ROC 包含单位圆 $|z|=1$。
    (3) 因果系统的稳定性：对具有有理系统函数的因果系统，BIBO 稳定等价于全部极点 $p_i$ 满足 $|p_i|<1$。未确认因果性时，仅知极点全在单位圆内或仅知 ROC 含单位圆，都不足以单独判定稳定或极点位置。

边界情形：因果系统有极点 $|p_i|=1$ 时，单位圆落在 ROC 边界而非 ROC 内，系统不稳定；有极点 $|p_i|>1$ 时，因果 ROC 不含单位圆。非因果系统即使有 $|p_i|>1$ 的极点也可能稳定（见例 7.2）。

!!! abstract "公式（由差分方程求系统函数）"
    若 LTI 系统由 $\sum_{k=0}^{N}a_ky[n-k]=\sum_{k=0}^{M}b_kx[n-k]$ 在初始松弛条件下描述，则

    $$H(z)=\frac{\sum_{k=0}^{M}b_kz^{-k}}{\sum_{k=0}^{N}a_kz^{-k}}.$$

    差分方程本身不确定 ROC，必须由因果性、稳定性或初始松弛等附加条件确定；零点、极点是 $H(z)$ 写成 $z$ 的多项式之比后的分子、分母根，还要留意 $z=0$ 或 $z=\infty$ 处的零极点。

反馈与状态空间的进一步讨论见[线性反馈系统与状态空间](feedback.md)，连续时间对照见[拉普拉斯变换](laplace.md)；离散滤波器的实现见[系统函数与频率响应](../analog/system-functions.md)。

## 6. 单边 z 变换与初值问题

双边变换包含全部 $n$。分析在 $n=0$ 之前已有初始状态的因果系统时，单边 z 变换只对 $n\ge0$ 求和，它在时移性质中留下初始值项，因此适合求解带初始条件的差分方程。

!!! abstract "定义 6.1（单边 z 变换）"
    序列 $x[n]$ 的单边 z 变换定义为 $\mathcal{X}(z)=\mathcal{Z}_+\{x[n]\}=\sum_{n=0}^{\infty}x[n]z^{-n}$，其中 $\mathcal{Z}_+$ 为单边变换算子。它等于 $x[n]u[n]$ 的双边变换，ROC 必为某圆外部；若 $n<0$ 时 $x[n]=0$，则与双边变换一致。

!!! abstract "定理 6.1（单边时移性质）"
    单边变换下 $\mathcal{Z}_+\{x[n-1]\}=z^{-1}\mathcal{X}(z)+x[-1]$，$\mathcal{Z}_+\{x[n-2]\}=z^{-2}\mathcal{X}(z)+z^{-1}x[-1]+x[-2]$，以及 $\mathcal{Z}_+\{x[n+1]\}=z\mathcal{X}(z)-zx[0]$。因此差分方程中的位移不只是乘 $z^{-1}$，还会带出初始值。

??? note "证明"
    **要证**：$\mathcal{Z}_+\{x[n-1]\}=z^{-1}\mathcal{X}(z)+x[-1]$。

    **已知**：(1) $\mathcal{X}(z)=\sum_{n=0}^{\infty}x[n]z^{-n}$；(2) $z$ 位于 $\mathcal{X}(z)$ 的 ROC 内，级数可逐项移项；(3) 初值 $x[-1]$ 存在。

    **第一步**：按定义把 $n=0$ 项与其余项分开：

    $$\mathcal{Z}_+\{x[n-1]\}=\sum_{n=0}^{\infty}x[n-1]z^{-n}=x[-1]+\sum_{n=1}^{\infty}x[n-1]z^{-n}.$$

    **第二步**：令 $m=n-1$，后一项变为 $\sum_{m=0}^{\infty}x[m]z^{-(m+1)}=z^{-1}\mathcal{X}(z)$；重复应用得二阶移位公式，超前式同理。

    **结论**：时延在单边变换中多出初始值项 $x[-1]$。 $\square$

单边变换下线性、$z$ 域尺度、共轭与 $z$ 域微分的形式与双边相同，但没有时间反转性质；卷积性质要求两个序列在 $n<0$ 时均为零。

对带初始条件的常系数线性差分方程取单边变换，得 $\mathcal{Y}(z)=\mathcal{Y}_{zi}(z)+\mathcal{Y}_{zs}(z)$（$\mathcal{Y}$ 为输出 $y[n]$ 的单边 z 变换）：**零输入响应**由初始条件产生（令输入为零），**零状态响应**由 $H(z)\mathcal{X}(z)$ 产生（令初始条件为零）；最后对每一项按 ROC 取反变换。

## 例题

!!! example "例 7.1（双边序列的变换与收敛域）"
    求 $x[n]=\left(\frac12\right)^nu[n]-2^nu[-n-1]$ 的 z 变换与 ROC，并判断其离散时间傅里叶变换是否存在。

??? note "解答"
    **求解**：第一项 $\left(\frac12\right)^nu[n]\leftrightarrow\frac{1}{1-\frac12z^{-1}}$，ROC 为 $|z|>\frac12$；由 $-a^nu[-n-1]\leftrightarrow\frac{1}{1-az^{-1}}$（$|z|<|a|$）取 $a=2$，第二项对应 $\frac{1}{1-2z^{-1}}$，ROC 为 $|z|<2$。因此

    $$X(z)=\frac{1}{1-\frac12z^{-1}}+\frac{1}{1-2z^{-1}},\qquad \frac12<|z|<2.$$

    交叠的圆环包含单位圆，故 $X(\mathrm{e}^{\mathrm{j}\omega})$ 存在，等于该序列的离散时间傅里叶变换。两个极点分别在 $z=\frac12$（内边界）和 $z=2$（外边界），与 ROC 的边界一致。

!!! example "例 7.2（部分分式、ROC 与因果稳定性）"
    某 LTI 系统的系统函数为 $H(z)=\frac{1}{\left(1-\frac12z^{-1}\right)\left(1-2z^{-1}\right)}$。就 ROC $|z|>2$、$\frac12<|z|<2$、$|z|<\frac12$ 分别求单位脉冲响应 $h[n]$，并判断对应系统是否因果、是否稳定。

??? note "解答"
    **求解**：部分分式展开为

    $$H(z)=\frac{-\frac13}{1-\frac12z^{-1}}+\frac{\frac43}{1-2z^{-1}}.$$

    - ROC $|z|>2$：两项均取右向，$h[n]=\left[-\frac13\left(\frac12\right)^n+\frac43 2^n\right]u[n]$。ROC 在最外层极点之外且含 $\infty$，系统因果；但极点 $z=2$ 在单位圆外，系统不稳定。
    - ROC $\frac12<|z|<2$：第一项右向、第二项左向，$h[n]=-\frac13\left(\frac12\right)^nu[n]-\frac43 2^nu[-n-1]$。ROC 含单位圆，系统稳定但非因果；此例说明该判据须先确认因果性。
    - ROC $|z|<\frac12$：两项均取左向，$h[n]=\frac13\left(\frac12\right)^nu[-n-1]-\frac43 2^nu[-n-1]$。系统反因果且 ROC 不含单位圆，故不稳定。

## 习题

1. 用单边 z 变换求解差分方程 $y[n]-2y[n-1]=x[n]$，输入 $x[n]=u[n]$，初始条件 $y[-1]=1$。求零输入响应、零状态响应与全响应。
2. 某 LTI 系统的系统函数为 $H(z)=\frac{1-z^{-1}}{\left(1-\frac12z^{-1}\right)\left(1+\frac12z^{-1}\right)}$。求使其因果的 ROC，判断该系统是否因果稳定；并写出 $H(\mathrm{e}^{\mathrm{j}\omega})$ 的模在 $\omega=0$ 与 $\omega=\pi$ 处的值，说明其频率响应的周期性。

??? note "习题答案"
    **1.** 设 $\mathcal{Y}(z)$ 为 $y[n]$ 的单边 z 变换，取单边变换得 $\mathcal{Y}(z)(1-2z^{-1})=\frac{1}{1-z^{-1}}+2$。零状态响应为

    $$\mathcal{Y}_{zs}(z)=\frac{1}{\left(1-2z^{-1}\right)\left(1-z^{-1}\right)}=\frac{2}{1-2z^{-1}}-\frac{1}{1-z^{-1}},$$

    故 $y_{zs}[n]=(2^{n+1}-1)u[n]$；初始条件项给出 $y_{zi}[n]=2^{n+1}u[n]$，全响应为

    $$y[n]=(2^{n+2}-1)u[n].$$

    **2.** 极点 $z=\pm\frac12$，最外层极点模为 $\frac12$，故因果 ROC 为 $|z|>\frac12$；它包含单位圆，所以系统因果且稳定。单位圆上

    $$H(\mathrm{e}^{\mathrm{j}\omega})=\frac{1-\mathrm{e}^{-\mathrm{j}\omega}}{\left(1-\frac12\mathrm{e}^{-\mathrm{j}\omega}\right)\left(1+\frac12\mathrm{e}^{-\mathrm{j}\omega}\right)},$$

    故 $|H(\mathrm{e}^{\mathrm{j}0})|=0$，$|H(\mathrm{e}^{\mathrm{j}\pi})|=\frac{2}{1-\frac14}=\frac83$；因 $\mathrm{e}^{-\mathrm{j}(\omega+2\pi)}=\mathrm{e}^{-\mathrm{j}\omega}$，$H(\mathrm{e}^{\mathrm{j}\omega})$ 以 $2\pi$ 为周期。

## 相关页面

- 先修与平行：[拉普拉斯变换](laplace.md)、[离散时间傅里叶变换](dtft.md)、[采样与重建](sampling.md)：本页的连续时间对照、单位圆上的频率响应与离散化背景。
- 系统与实现：[LTI 系统与卷积](lti-convolution.md)、[线性反馈系统与状态空间](feedback.md)、[系统函数与频率响应](../analog/system-functions.md)、[数模与模数转换](../digital/adc-dac.md)：卷积、反馈与滤波器实现。
- 数学、电路与算法：[拉普拉斯变换（数学物理）](../../math/math-physics/laplace-transform.md)、[动态电路的 s 域分析](../circuits/s-domain.md)、[多项式与快速傅里叶变换](../../cs/algo/fft.md)：复积分视角、s 域电路模型与快速算法。
