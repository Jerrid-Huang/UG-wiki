# z 变换

离散时间傅里叶变换只在单位圆 $|z|=1$ 上观察序列；把复指数 $z^n$ 中的 $z$ 放宽为任意复数 $re^{j\omega}$，就得到 z 变换。z 变换可以看成序列先乘以实指数 $r^{-n}$ 后的离散时间傅里叶变换，因而能处理傅里叶变换不收敛的指数序列，并把差分方程、卷积与系统互联化为 $z$ 域中的代数运算。本页讨论双边与单边 z 变换、收敛域的圆环结构、反变换、单位圆上的几何求值，以及 LTI 系统的因果性与稳定性判据。

!!! tip "前置与后续"
    前置：[信号与系统基本概念](basic-concepts.md)、[离散时间傅里叶变换](dtft.md)与[采样与重建](sampling.md)中的离散时间序列与频率响应。连续时间的平行理论见[拉普拉斯变换](laplace.md)，数学侧的拉普拉斯变换见[拉普拉斯变换（数学物理）](../../math/math-physics/laplace-transform.md)。读完可继续[线性反馈系统与状态空间](feedback.md)、[多项式与快速傅里叶变换](../../algo/fft.md)；电路中的 s 域建模见[动态电路的 s 域分析](../circuits/s-domain.md)。

## 1. z 变换与收敛域

对离散时间 LTI 系统，输入 $z^n$ 时输出为 $H(z)z^n$，其中 $H(z)=\sum_{n=-\infty}^{\infty}h[n]z^{-n}$。当 $z=\mathrm{e}^{j\omega}$ 时它就是频率响应；允许 $z$ 取任意复数，相当于先对序列作实指数加权 $z^{-n}=r^{-n}\mathrm{e}^{-j\omega n}$ 再看离散时间傅里叶变换。

!!! abstract "定义 1.1（双边 z 变换与收敛域）"
    离散时间序列 $x[n]$ 的双边 z 变换定义为

    $$X(z)=\sum_{n=-\infty}^{\infty}x[n]z^{-n},\qquad z=re^{j\omega}.$$

    使该级数绝对收敛的 $z$ 的集合称为**收敛域**（region of convergence，ROC）。由于

    $$X(re^{j\omega})=\sum_{n=-\infty}^{\infty}\left\{x[n]r^{-n}\right\}\mathrm{e}^{-j\omega n}=\mathcal{F}\{x[n]r^{-n}\},$$

    当 $r=1$、即 $z=\mathrm{e}^{j\omega}$ 时，若 $|z|=1$ 在 ROC 内，则 $X(\mathrm{e}^{j\omega})$ 就是 $x[n]$ 的离散时间傅里叶变换。

!!! abstract "定理 1.1（ROC 的圆环结构）"
    若 $X(z)$ 在 $|z|=r_0$ 上绝对收敛，则整个圆周 $|z|=r_0$ 都在 ROC 内；ROC 由以原点为中心的圆环组成，只取决于 $|z|$。

??? note "证明"
    **要证**：若级数在 $|z|=r_0$ 上绝对收敛，则对任意 $\omega$，$z=r_0\mathrm{e}^{j\omega}$ 也在 ROC 内；ROC 的半径集合是区间，故 ROC 为圆环。

    **已知**：(1) $\sum_{n=-\infty}^{\infty}|x[n]|r_0^{-n}<\infty$；(2) ROC 是使 $\sum_n|x[n]|r^{-n}<\infty$ 的 $z=r\mathrm{e}^{j\omega}$ 的集合。

    **第一步**：对任意 $\omega$ 计算绝对和的被加项，以检查 ROC 条件是否与 $\omega$ 无关：

    $$\left|x[n]r_0^{-n}\mathrm{e}^{-j\omega n}\right|=|x[n]|r_0^{-n}.$$

    **第二步**：上式与 $\omega$ 无关，由 (1) 收敛，故整个圆周属于 ROC。若 $r_1<r_2<r_3$ 且 $r_1,r_3$ 都在 ROC 中，则把级数在 $n=0$ 处分开：$n\ge0$ 的部分用 $r_1$ 控制，$n<0$ 的部分用 $r_3$ 控制，可知 $r_2$ 也在 ROC 中。

    **结论**：ROC 是以原点为中心的圆环（可退化为圆盘或圆外区域）。 $\square$

!!! abstract "定理 1.2（ROC 的形状与极点）"
    (1) 有限长序列的 ROC 为整个 $z$ 平面，至多除去 $z=0$ 或 $z=\infty$；(2) 右边序列的 ROC 在某个圆外，左边序列的在某个圆内，双边序列的 ROC 为圆环 $r_1<|z|<r_2$；(3) 有理 $X(z)$ 的 ROC 不包含极点，边界由极点或 $0,\infty$ 决定；右边有理序列的 ROC 在最外层极点之外（因果序列还包含 $\infty$），左边有理序列的 ROC 在最内层非零极点之内（反因果序列还包含 $0$）。

例如 $a^nu[n]$ 的变换为 $1/(1-az^{-1})$、ROC 为 $|z|>|a|$；而 $-a^nu[-n-1]$ 的变换代数式相同，ROC 却是 $|z|<|a|$。因此有理 z 变换必须同时给出零极点图与 ROC 才能确定序列。

## 2. z 变换的性质

z 变换的性质与拉普拉斯变换既有平行也有差别：时移会在 $z=0$ 或 $z=\infty$ 处加入或除去零极点，时间反转与时间扩展则对应褶积和零值插入。下表仍用 $R$ 表示 ROC。

!!! abstract "定理 2.1（基本性质）"
    设 $x[n]\leftrightarrow X(z)$、$x_k[n]\leftrightarrow X_k(z)$，ROC 分别为 $R$、$R_k$。则：(1) 线性 $ax_1+bx_2\leftrightarrow aX_1+bX_2$，ROC 包含 $R_1\cap R_2$；(2) 时移 $x[n-n_0]\leftrightarrow z^{-n_0}X(z)$，ROC 为 $R$，但 $z=0$ 或 $\infty$ 可能被加入或除去；(3) $z$ 域尺度 $z_0^nx[n]\leftrightarrow X(z/z_0)$，ROC 为 $|z_0|R=\{|z_0|z:z\in R\}$；(4) 时间反转 $x[-n]\leftrightarrow X(1/z)$，ROC 为 $1/R=\{1/z:z\in R\}$；(5) 时间扩展 $x_{(k)}[n]\leftrightarrow X(z^k)$，ROC 为 $R^{1/k}=\{z:z^k\in R\}$，其中 $x_{(k)}[n]$ 在 $n$ 为 $k$ 的整数倍时取 $x[n/k]$，其余为零；(6) 共轭 $x^*[n]\leftrightarrow X^*(z^*)$，实序列的零极点共轭成对；(7) 卷积 $x_1*x_2\leftrightarrow X_1X_2$，ROC 包含 $R_1\cap R_2$。

!!! abstract "定理 2.2（差分、累加、$z$ 域微分与初值定理）"
    (1) $z$ 域微分：$nx[n]\leftrightarrow -z\frac{\mathrm{d}X(z)}{\mathrm{d}z}$，ROC 为 $R$；(2) 一次差分：$x[n]-x[n-1]\leftrightarrow(1-z^{-1})X(z)$，ROC 至少是 $R\cap\{|z|>0\}$；(3) 累加：$\sum_{k=-\infty}^{n}x[k]\leftrightarrow\frac{X(z)}{1-z^{-1}}$，ROC 至少是 $R\cap\{|z|>1\}$；(4) 初值定理：若 $n<0$ 时 $x[n]=0$，则 $x[0]=\lim_{z\to\infty}X(z)$。

一次差分与累加分别是微分与积分的离散对应；卷积性质把 LTI 系统的输入输出关系变成 $Y(z)=H(z)X(z)$。初值定理直接来自定义：$n<0$ 为零时 $X(z)=\sum_{n\ge0}x[n]z^{-n}$，$z\to\infty$ 只留下 $x[0]$；因此因果有理序列的分子阶数不能高于分母阶数。

## 3. z 反变换

z 反变换可以从围线积分、部分分式或幂级数展开求得。与拉普拉斯反变换一样，真正决定序列是左边还是右边的是 ROC，而不是代数式本身。

!!! abstract "定理 3.1（反演公式）"
    若 $r$ 位于 $X(z)$ 的 ROC 内，则

    $$x[n]=\frac{1}{2\pi j}\oint_{|z|=r}X(z)z^{n-1}\,\mathrm{d}z,$$

    积分沿逆时针方向绕圆 $|z|=r$ 一周。

!!! abstract "定理 3.2（部分分式与幂级数法）"
    (1) 若 $X(z)=\sum_{i=1}^{m}\frac{A_i}{1-a_iz^{-1}}$，则当 ROC 在第 $i$ 项极点 $z=a_i$ 的外边时该项对应 $A_ia_i^nu[n]$，在极点里边时对应 $-A_ia_i^nu[-n-1]$；(2) 幂级数展开 $X(z)=\sum_{n=-\infty}^{\infty}x[n]z^{-n}$ 中 $z^{-n}$ 的系数就是 $x[n]$，故可按 ROC 选择长除方向：$|z|$ 较大时展开成 $z^{-1}$ 的非负幂，较小时展开成 $z$ 的正幂；(3) 非有理函数也可由已知级数展开直接读出系数。

例如 $1/(1-az^{-1})$ 在 $|z|>|a|$ 时展开为 $1+az^{-1}+a^2z^{-2}+\cdots$，对应 $a^nu[n]$；在 $|z|<|a|$ 时展开为 $-a^{-1}z-a^{-2}z^2-\cdots$，对应 $-a^nu[-n-1]$。若 ROC 不包含单位圆，序列的离散时间傅里叶变换不收敛，但 z 变换仍存在。

## 4. 由零极点图求频率响应

单位圆就是 z 平面中的“虚轴”。有理函数在单位圆上求值时，每个因子对应从零点或极点指向 $e^{j\omega}$ 的向量，向量长度的商与角度的差给出频率响应的模和相位。

!!! abstract "定理 4.1（单位圆上的几何求值）"
    设 $X(z)=M\frac{\prod_i(z-\beta_i)}{\prod_j(z-a_j)}$，重零极点按阶数重复计入。则在 $z=z_1$ 处

    $$|X(z_1)|=|M|\frac{\prod_i|z_1-\beta_i|}{\prod_j|z_1-a_j|},\qquad \arg X(z_1)=\arg M+\sum_i\arg(z_1-\beta_i)-\sum_j\arg(z_1-a_j).$$

    取 $z_1=e^{j\omega}$，$z_1-\beta_i$ 是从零点 $\beta_i$ 指向单位圆上 $e^{j\omega}$ 的向量，$z_1-a_j$ 同理。若 ROC 包含单位圆，这一求值就是离散时间傅里叶变换。

!!! abstract "定理 4.2（一阶与二阶系统的频率响应形态）"
    (1) 实系数因果一阶系统 $H(z)=\frac{1}{1-az^{-1}}$（$|a|<1$）在原点有一个零点、在 $z=a$ 有一个极点；零点到单位圆的向量长度恒为 $1$，故 $|H(e^{j\omega})|=1/|e^{j\omega}-a|$，当 $0<a<1$ 时在 $\omega=0$ 处最大，$a$ 越接近 $1$ 峰越尖锐；$a<0$ 时峰移到 $\omega=\pi$ 附近；(2) 二阶系统 $H(z)=\frac{1}{1-2r\cos\theta z^{-1}+r^2z^{-2}}$ 的极点为 $re^{\pm j\theta}$、原点有二阶零点，当 $0<r<1$ 时频率响应在 $\omega\approx\theta$ 附近有峰，$r$ 越接近 $1$ 峰越窄；(3) 若 $|a|\ge1$ 或 $r\ge1$，因果系统的极点不在单位圆内，因而系统不稳定。

极点靠近单位圆的角度决定峰的位置，极点到原点的距离决定峰的尖锐程度；极点越靠近原点，单位脉冲响应衰减越快，频率响应越平坦。几何法适合作定性估计，精确设计仍需数值计算。

## 5. 用 z 变换表征 LTI 系统

离散时间卷积性质给出 $Y(z)=H(z)X(z)$，于是差分方程、系统互联和频率响应都可以在 $z$ 域中处理；单位圆是否在 ROC 内、极点是否在单位圆内，分别回答稳定性和因果性问题。

!!! abstract "定义 5.1（系统函数）"
    对单位脉冲响应为 $h[n]$ 的 LTI 系统，其系统函数定义为 $H(z)=\mathcal{Z}\{h[n]\}$，输入输出满足 $Y(z)=H(z)X(z)$（ROC 至少包含 $H$ 与 $X$ 的 ROC 的交集）。若 $z$ 在 ROC 内，$z^n$ 是特征函数，输出为 $H(z)z^n$；当单位圆在 ROC 内时 $H(e^{j\omega})$ 为频率响应。

!!! abstract "定理 5.1（因果性判据）"
    离散时间 LTI 系统因果，当且仅当 $H(z)$ 的 ROC 是某个圆的外部且包含 $z=\infty$。若 $H(z)$ 是有理的且写成 $z$ 的多项式之比（先约去公因子），因果性等价于：ROC 在最外层极点之外，且分子阶数不大于分母阶数；反因果对应 ROC 在最内层极点之内且包含 $z=0$。

!!! abstract "定理 5.2（稳定性判据）"
    LTI 系统 BIBO 稳定当且仅当 $h[n]$ 绝对可和，也当且仅当 $H(z)$ 的 ROC 包含单位圆 $|z|=1$。对具有有理系统函数的因果系统，这等价于全部极点位于单位圆内（$|p_i|<1$）。

!!! abstract "定理 5.3（由差分方程求系统函数）"
    若 LTI 系统由 $\sum_{k=0}^{N}a_ky[n-k]=\sum_{k=0}^{M}b_kx[n-k]$ 在初始松弛条件下描述，则

    $$H(z)=\frac{\sum_{k=0}^{M}b_kz^{-k}}{\sum_{k=0}^{N}a_kz^{-k}}.$$

    差分方程本身不确定 ROC，必须由因果性、稳定性或初始松弛等附加条件确定。零点、极点是 $H(z)$ 写成 $z$ 的多项式之比后的分子、分母根，还要留意 $z=0$ 或 $z=\infty$ 处的零极点。

!!! abstract "定理 5.4（互联与方框图）"
    并联 $H=H_1+H_2$，级联 $H=H_1H_2$，负反馈 $H=H_1/(1+H_1H_2)$。由延迟单元 $z^{-1}$、加法器和乘法器可按直接型、级联型或并联型实现同一有理系统函数；不同结构对系数量化误差的灵敏度不同。

反馈系统与状态空间的进一步讨论见[线性反馈系统与状态空间](feedback.md)，连续时间对照见[拉普拉斯变换](laplace.md)；离散滤波器的实现见[系统函数与频率响应](../../electronics/analog/system-functions.md)。

## 6. 单边 z 变换及其性质与解差分方程

双边变换包含全部 $n$。分析在 $n=0$ 之前已有初始状态的因果系统时，单边 z 变换只对 $n\ge0$ 求和，它在时移性质中留下初始值项，因此适合求解带初始条件的差分方程。

!!! abstract "定义 6.1（单边 z 变换）"
    序列 $x[n]$ 的单边 z 变换定义为 $\mathcal{X}(z)=\mathcal{Z}_+\{x[n]\}=\sum_{n=0}^{\infty}x[n]z^{-n}$。它等于 $x[n]u[n]$ 的双边变换，其 ROC 必为某个圆的外部；若 $n<0$ 时 $x[n]=0$，则单边与双边变换一致。

!!! abstract "定理 6.1（时延与超前性质）"
    单边变换下：$\mathcal{Z}_+\{x[n-1]\}=z^{-1}\mathcal{X}(z)+x[-1]$；$\mathcal{Z}_+\{x[n-2]\}=z^{-2}\mathcal{X}(z)+z^{-1}x[-1]+x[-2]$；$\mathcal{Z}_+\{x[n+1]\}=z\mathcal{X}(z)-zx[0]$。因此差分方程中的位移不只是乘 $z^{-1}$，还会带出初始值。

??? note "证明"
    **要证**：$\mathcal{Z}_+\{x[n-1]\}=z^{-1}\mathcal{X}(z)+x[-1]$。

    **已知**：(1) $\mathcal{X}(z)=\sum_{n=0}^{\infty}x[n]z^{-n}$；(2) $z$ 位于 $\mathcal{X}(z)$ 的 ROC 内，级数可逐项移项；(3) 初值 $x[-1]$ 存在。

    **第一步**：按定义把 $n=0$ 项与其余项分开，以便单独处理多出的初始值项：

    $$\mathcal{Z}_+\{x[n-1]\}=\sum_{n=0}^{\infty}x[n-1]z^{-n}=x[-1]+\sum_{n=1}^{\infty}x[n-1]z^{-n}.$$

    **第二步**：令 $m=n-1$，后一项变为 $\sum_{m=0}^{\infty}x[m]z^{-(m+1)}=z^{-1}\mathcal{X}(z)$；重复应用得二阶移位公式，反向移位同理。

    **结论**：时延在单边变换中多出初始值项 $x[-1]$，这正是求解非零初始条件差分方程的关键。 $\square$

单边变换下线性、$z$ 域尺度、时间扩展、共轭与 $z$ 域微分的形式与双边相同；单边情形没有时间反转性质。卷积性质要求两个序列在 $n<0$ 时均为零，累加性质为 $\sum_{k=0}^{n}x[k]\leftrightarrow X(z)/(1-z^{-1})$。

!!! abstract "定理 6.2（用单边变换求解差分方程）"
    对带初始条件的常系数线性差分方程取单边变换，得到 $\mathcal{Y}(z)=\mathcal{Y}_{zi}(z)+\mathcal{Y}_{zs}(z)$：**零输入响应**由初始条件产生（令输入为零），**零状态响应**由 $H(z)\mathcal{X}(z)$ 产生（令初始条件为零）；总响应为两者之和，最后对每一项按 ROC 取反变换。

## 例题

!!! example "例 7.1（双边序列的变换与收敛域）"
    求 $x[n]=\left(\frac12\right)^nu[n]-2^nu[-n-1]$ 的 z 变换与 ROC，并判断其离散时间傅里叶变换是否存在。

??? note "解答"
    第一项 $\left(\frac12\right)^nu[n]\leftrightarrow\frac{1}{1-\frac12z^{-1}}$，ROC 为 $|z|>\frac12$；第二项 $2^nu[-n-1]\leftrightarrow-\frac{1}{1-2z^{-1}}$，ROC 为 $|z|<2$。因此

    $$X(z)=\frac{1}{1-\frac12z^{-1}}+\frac{1}{1-2z^{-1}},\qquad \frac12<|z|<2.$$

    交叠的圆环包含单位圆，故 $X(\mathrm{e}^{j\omega})$ 存在，等于该序列的离散时间傅里叶变换。两个极点分别在 $z=\frac12$（内边界）和 $z=2$（外边界），与 ROC 的边界一致。

!!! example "例 7.2（部分分式与 ROC 决定的序列）"
    已知 $X(z)=\frac{3-\frac56z^{-1}}{\left(1-\frac14z^{-1}\right)\left(1-\frac13z^{-1}\right)}$。分别对 ROC $|z|>\frac13$、$\frac14<|z|<\frac13$、$|z|<\frac14$ 求反变换。

??? note "解答"
    部分分式展开为

    $$X(z)=\frac{1}{1-\frac14z^{-1}}+\frac{2}{1-\frac13z^{-1}}.$$

    ROC $|z|>\frac13$：两项都是右向，

    $$x[n]=\left(\frac14\right)^nu[n]+2\left(\frac13\right)^nu[n].$$

    ROC $\frac14<|z|<\frac13$：ROC 在极点 $z=\frac14$ 的外边、在极点 $z=\frac13$ 的里边，故第一项右向、第二项左向，

    $$x[n]=\left(\frac14\right)^nu[n]-2\left(\frac13\right)^nu[-n-1].$$

    ROC $|z|<\frac14$：两项都是左向，

    $$x[n]=-\left(\frac14\right)^nu[-n-1]-2\left(\frac13\right)^nu[-n-1].$$

!!! example "例 7.3（单边 z 变换与零状态、零输入响应）"
    差分方程 $y[n]-\frac12y[n-1]=x[n]$，输入 $x[n]=u[n]$，初始条件 $y[-1]=1$。求零状态响应、零输入响应与全响应。

??? note "解答"
    两边取单边 z 变换，利用时延性质：

    $$\mathcal{Y}(z)-\frac12\left(z^{-1}\mathcal{Y}(z)+y[-1]\right)=\frac{1}{1-z^{-1}}.$$

    代入 $y[-1]=1$，得 $\mathcal{Y}(z)\left(1-\frac12z^{-1}\right)=\frac{1}{1-z^{-1}}+\frac12$。式中 $\frac{1}{1-z^{-1}}$ 与系统因子结合给出零状态响应。部分分式：

    $$\frac{1}{\left(1-\frac12z^{-1}\right)\left(1-z^{-1}\right)}=\frac{-1}{1-\frac12z^{-1}}+\frac{2}{1-z^{-1}},$$

    所以 $y_{zs}[n]=\left[2-\left(\frac12\right)^n\right]u[n]$。初始条件项 $\frac12/\left(1-\frac12z^{-1}\right)$ 给出 $y_{zi}[n]=\left(\frac12\right)^{n+1}u[n]$。全响应为

    $$y[n]=\left[2-\left(\frac12\right)^{n+1}\right]u[n].$$

## 习题

!!! question "习题 1"
    求 $x[n]=\left(\frac13\right)^nu[n]+\left(\frac12\right)^nu[-n-1]$ 的 z 变换与 ROC，并说明其离散时间傅里叶变换是否存在。

??? note "习题答案"
    第一项 ROC 为 $|z|>\frac13$；第二项 $\left(\frac12\right)^nu[-n-1]\leftrightarrow-\frac{1}{1-\frac12z^{-1}}$，ROC 为 $|z|<\frac12$。因此

    $$X(z)=\frac{1}{1-\frac13z^{-1}}-\frac{1}{1-\frac12z^{-1}}=\frac{-\frac16z^{-1}}{\left(1-\frac13z^{-1}\right)\left(1-\frac12z^{-1}\right)},\qquad \frac13<|z|<\frac12.$$

    该 ROC 不包含单位圆，所以离散时间傅里叶变换不存在。

!!! question "习题 2"
    已知 $X(z)=\frac{1}{\left(1-\frac12z^{-1}\right)\left(1-2z^{-1}\right)}$，分别求 ROC 为 $|z|>2$ 与 $\frac12<|z|<2$ 时的反变换。

??? note "习题答案"
    部分分式展开为 $X(z)=\frac{-1/3}{1-\frac12z^{-1}}+\frac{4/3}{1-2z^{-1}}$。

    ROC $|z|>2$：两项都右向，$x[n]=\left[-\frac13\left(\frac12\right)^n+\frac43 2^n\right]u[n]$；

    ROC $\frac12<|z|<2$：第一项右向、第二项左向，$x[n]=-\frac13\left(\frac12\right)^nu[n]-\frac43 2^nu[-n-1]$。

!!! question "习题 3"
    求差分方程 $y[n]-2y[n-1]=x[n]$ 在输入 $x[n]=u[n]$、初始条件 $y[-1]=1$ 下的全响应，并指出零输入响应。

??? note "习题答案"
    单边 z 变换给出 $\mathcal{Y}(z)(1-2z^{-1})=\frac{1}{1-z^{-1}}+2$。零状态响应为 $\left[2^{n+1}-1\right]u[n]$；由初始条件产生的零输入响应为 $2^{n+1}u[n]$。全响应为

    $$y[n]=\left[2^{n+2}-1\right]u[n].$$

## 相关页面

- 连续时间与数学工具：[拉普拉斯变换](laplace.md)、[拉普拉斯变换（数学物理）](../../math/math-physics/laplace-transform.md)、[离散时间傅里叶变换](dtft.md)、[采样与重建](sampling.md)；
- 离散系统与实现：[LTI 系统与卷积](lti-convolution.md)、[线性反馈系统与状态空间](feedback.md)、[数模与模数转换](../../electronics/digital/adc-dac.md)；
- 快速算法与电路：[多项式与快速傅里叶变换](../../algo/fft.md)、[动态电路的 s 域分析](../circuits/s-domain.md)、[系统函数与频率响应](../../electronics/analog/system-functions.md)。
