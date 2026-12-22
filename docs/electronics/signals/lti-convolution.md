# LTI 系统与卷积

线性时不变（LTI）系统的输出由它对单位脉冲或单位冲激的响应完全决定：任意输入都能分解为移位基本信号的叠加，叠加原理与时不变性把输出写成卷积和（convolution sum）或卷积积分（convolution integral）。本页从脉冲与冲激分解出发建立两类卷积，讨论卷积的性质、由微分与差分方程描述的系统及其方框图，最后用卷积刻画冲激及其各阶导数与积分。变换域中卷积化为乘积的结论见后续链接，本页只处理时域机制。

!!! tip "前置与后续"
    前置：[信号与系统基本概念](basic-concepts.md) 中的信号表示、单位脉冲与单位冲激、单位阶跃及 LTI 概念。后续：[周期信号的傅里叶级数](fourier-series.md)与[连续时间傅里叶变换](ctft.md) 把卷积化为乘积；系统函数与稳定性见[拉普拉斯变换](laplace.md)与[z 变换](z-transform.md)，反馈结构见[线性反馈系统与状态空间](feedback.md)。

## 1. 用脉冲与冲激表示信号

离散信号可看作各时刻单位脉冲的加权和，连续信号则是短脉冲的积分极限。只要知道系统对单个移位基本信号的响应，线性与时不变性就足以确定对任意输入的响应。

沿用[信号与系统基本概念](basic-concepts.md)的记号：$\delta[n]$、$\delta(t)$ 分别为单位脉冲与单位冲激，$u[n]$、$u(t)$ 分别为单位阶跃。

!!! abstract "定义 1.1（离散时间脉冲分解）"
    对任意离散时间序列 $x[n]$，有筛选性质

    $$x[n]=\sum_{k=-\infty}^{+\infty}x[k]\delta[n-k].$$

    因为 $\delta[n-k]$ 仅在 $k=n$ 时非零，右边只剩 $x[n]$ 一项。

!!! abstract "定义 1.2（连续时间冲激分解）"
    对连续时间信号 $x(t)$（这里 $x(t)$ 关于 $t$ 连续），有筛选性质

    $$x(t)=\int_{-\infty}^{+\infty}x(\tau)\delta(t-\tau)\,\mathrm{d}\tau,$$

    右端按广义函数意义理解。

??? note "推导"
    **要证**：$x(t)=\int_{-\infty}^{+\infty}x(\tau)\delta(t-\tau)\,\mathrm{d}\tau$。

    **已知**：$\delta_\Delta(t)=1/\Delta$（$0\le t<\Delta$），其余为零；$x(t)$ 连续；$\delta(t)=\lim_{\Delta\to0}\delta_\Delta(t)$。

    **第一步（阶梯近似）**：用宽度 $\Delta$、面积为 $1$ 的 $\delta_\Delta$ 构造 $x_\Delta(t)=\sum_k x(k\Delta)\delta_\Delta(t-k\Delta)\Delta$；对给定 $t$，只有满足 $t\in[k\Delta,(k+1)\Delta)$ 的那项非零，故 $x_\Delta(t)=x(k\Delta)$。

    **第二步（取极限）**：令 $\Delta\to0$，加权和变为积分、$\delta_\Delta$ 变为 $\delta$，即得所求积分表示。

    **结论**：连续时间信号可分解为加权移位冲激的积分叠加。$\square$

## 2. 离散时间 LTI 系统：卷积和

离散情形把线性与时不变性各用一次：线性给出各移位脉冲响应的加权叠加，时不变性把这些移位响应统一为同一响应的移位，于是输出只由系统对单位脉冲的响应决定。

!!! abstract "定义 2.1（单位脉冲响应）"
    离散时间 LTI 系统对单位脉冲 $\delta[n]$ 的响应记为 $h[n]$，称为单位脉冲响应（impulse response）；对移位脉冲 $\delta[n-k]$ 的响应是 $h[n-k]$。

!!! abstract "定理 2.1（卷积和表示）"
    设 LTI 系统的单位脉冲响应为 $h[n]$。对任意输入 $x[n]$，当 $\sum_{k=-\infty}^{+\infty}|x[k]h[n-k]|<\infty$ 对给定 $n$ 成立（例如二者均绝对可和，或二者之一仅有限项非零）时，输出存在且

    $$y[n]=\sum_{k=-\infty}^{+\infty}x[k]h[n-k]=(x*h)[n],$$

    称为卷积和（convolution sum）。

??? note "推导"
    **要证**：$y[n]=\sum_{k=-\infty}^{+\infty}x[k]h[n-k]$。

    **已知**：系统线性、时不变；$h[n]$ 是 $\delta[n]$ 的响应；由定义 1.1，$x[n]=\sum_k x[k]\delta[n-k]$。

    **第一步（用线性）**：设 $h_k[n]$ 是 $\delta[n-k]$ 的响应，则线性给出 $y[n]=\sum_k x[k]h_k[n]$。

    **第二步（用时不变性）**：$h_k[n]=h[n-k]$，代入得卷积和；绝对收敛条件保证求和合法。

    **结论**：LTI 系统由 $h[n]$ 完全表征。$\square$

计算卷积和时把 $x[k]$ 与 $h[n-k]$ 看作 $k$ 的函数：先将 $h[k]$ 反转并平移 $n$，再与 $x[k]$ 相乘求和。图解法只看非零区间：$n$ 每增 $1$，$h[n-k]$ 右移一格，按两区间端点交错的位置分段；有限长序列的输出长度为两序列长度之和减一。

## 3. 连续时间 LTI 系统：卷积积分

连续情形把脉冲换成冲激、求和换成积分，线性与时不变性的作用不变，因此可逐条对应地得到卷积积分。

!!! abstract "定义 3.1（单位冲激响应）"
    连续时间 LTI 系统对单位冲激 $\delta(t)$ 的响应记为 $h(t)$，称为单位冲激响应（impulse response）；对移位冲激 $\delta(t-\tau)$ 的响应是 $h(t-\tau)$。

!!! abstract "定理 3.1（卷积积分表示）"
    设 LTI 系统的单位冲激响应为 $h(t)$。对任意输入 $x(t)$，当 $\int_{-\infty}^{+\infty}|x(\tau)h(t-\tau)|\,\mathrm{d}\tau<\infty$ 对给定 $t$ 成立（例如二者均平方可积，或二者之一仅在有限区间非零且另一个有界）时，输出存在且

    $$y(t)=\int_{-\infty}^{+\infty}x(\tau)h(t-\tau)\,\mathrm{d}\tau=(x*h)(t),$$

    称为卷积积分（叠加积分，convolution integral）。

??? note "推导"
    **要证**：$y(t)=\int_{-\infty}^{+\infty}x(\tau)h(t-\tau)\,\mathrm{d}\tau$。

    **已知**：由定义 1.2，$x(t)=\int_{-\infty}^{+\infty}x(\tau)\delta(t-\tau)\,\mathrm{d}\tau$；系统线性、时不变；$h(t)$ 是 $\delta(t)$ 的响应。

    **第一步（用线性）**：设 $h_\tau(t)$ 是 $\delta(t-\tau)$ 的响应，把输入写成移位冲激的加权积分，线性给出 $y(t)=\int_{-\infty}^{+\infty}x(\tau)h_\tau(t)\,\mathrm{d}\tau$。

    **第二步（用时不变性）**：$h_\tau(t)=h(t-\tau)$，代入得卷积积分；收敛条件保证积分存在。

    **结论**：连续时间 LTI 系统由 $h(t)$ 完全表征。$\square$

分段计算时先比较 $x(\tau)$ 与 $h(t-\tau)$ 的非零区间，按二者端点交错的位置把 $t$ 轴分段，每段的积分限随 $t$ 变化，不能一条式子写到底；算完可用分界点处的连续性与两端极限检验结果。

## 4. 卷积的性质

卷积的代数性质把系统互联对应到冲激响应的运算：并联对应相加、级联对应卷积；因果性、有界输入有界输出（bounded-input bounded-output，BIBO）稳定性与可逆性也可写成对 $h$ 的条件。

!!! abstract "性质（卷积的代数运算）"
    对任意信号 $x_1,x_2,x_3$，在相应卷积和或卷积积分存在的条件下，

    $$x_1*x_2=x_2*x_1,\qquad x_1*(x_2+x_3)=x_1*x_2+x_1*x_3,\qquad (x_1*x_2)*x_3=x_1*(x_2*x_3).$$

    交换律允许交换输入与冲激响应的角色；分配律说明并联的等效冲激响应为两子系统冲激响应之和；结合律说明级联的等效冲激响应为两子系统冲激响应的卷积，故 LTI 系统级联次序可交换。非线性系统一般不满足，例如对输入信号 $x$，先乘 $2$ 再平方与先平方再乘 $2$ 分别给出 $4x^2$ 与 $2x^2$。

!!! abstract "性质（与冲激、阶跃的卷积）"
    对任意信号 $x$ 与任意实数 $t_0$，

    $$x*\delta=x,\qquad x(t)*\delta(t-t_0)=x(t-t_0),\qquad x(t)*u(t)=\int_{-\infty}^{t}x(\tau)\,\mathrm{d}\tau.$$

    第一式说明恒等系统的冲激响应为 $\delta$，第二式说明与移位冲激卷积等于时移，第三式说明积分器的冲激响应为 $u(t)$。系统对单位阶跃的响应（阶跃响应，step response）为 $s(t)=h(t)*u(t)=\int_{-\infty}^{t}h(\tau)\,\mathrm{d}\tau$，且 $h(t)=s'(t)$；离散情形为 $s[n]=\sum_{k=-\infty}^{n}h[k]$、$h[n]=s[n]-s[n-1]$。

!!! abstract "性质（因果性判据）"
    离散时间 LTI 系统因果当且仅当 $h[n]=0$（$n<0$）；连续时间 LTI 系统因果当且仅当 $h(t)=0$（$t<0$）。此时

    $$y[n]=\sum_{k=-\infty}^{n}x[k]h[n-k]=\sum_{k=0}^{+\infty}h[k]x[n-k],\qquad y(t)=\int_{-\infty}^{t}x(\tau)h(t-\tau)\,\mathrm{d}\tau=\int_{0}^{+\infty}h(\tau)x(t-\tau)\,\mathrm{d}\tau.$$

    因为 $k>n$（或 $\tau>t$）时 $h[n-k]$（或 $h(t-\tau)$）的自变量为负，$h$ 在负自变量为零时这些项消失，输出只依赖现在和过去的输入。

!!! abstract "定理 4.1（BIBO 稳定判据）"
    LTI 系统对一切有界输入都产生有界输出（BIBO 稳定）当且仅当

    $$\sum_{k=-\infty}^{+\infty}|h[k]|<\infty\quad(\text{离散}),\qquad \int_{-\infty}^{+\infty}|h(t)|\,\mathrm{d}t<\infty\quad(\text{连续}).$$

??? note "证明"
    **要证**：离散时间 LTI 系统 BIBO 稳定当且仅当 $\sum_k|h[k]|<\infty$；连续时间把求和换成积分即可。

    **已知**：$y=x*h$；BIBO 稳定指每个满足 $|x[n]|\le B$（$B>0$）的输入都产生有界输出。

    **第一步（充分性）**：由三角不等式，

    $$|y[n]|\le\sum_k|h[k]|\,|x[n-k]|\le B\sum_k|h[k]|,$$

    故 $\sum_k|h[k]|<\infty$ 时 $|y[n]|$ 对所有 $n$ 一致有界。

    **第二步（必要性）**：若 $\sum_k|h[k]|=\infty$，取有界输入 $x[n]=\operatorname{sgn}h[-n]$（$\operatorname{sgn}$ 为符号函数，$|x[n]|\le1$），则

    $$y[0]=\sum_k h[k]x[-k]=\sum_k|h[k]|=\infty,$$

    输出无界；连续情形取 $x(t)=\operatorname{sgn}h(-t)$ 同理。

    **结论**：绝对可和（可积）与 BIBO 稳定等价。$\square$

!!! abstract "性质（可逆性判据）"
    若 LTI 系统可逆，则逆系统也是 LTI 的，其单位冲激响应 $h_1$ 满足 $h*h_1=\delta$；反之，存在满足此式的 $h_1$ 时两级联为恒等系统，故可逆。纯延时 $y(t)=x(t-t_0)$ 的 $h(t)=\delta(t-t_0)$，逆系统为超前 $h_1(t)=\delta(t+t_0)$；累加器（$x[n]\mapsto\sum_{k=-\infty}^{n}x[k]$）的 $h[n]=u[n]$，逆系统为一次差分 $h_1[n]=\delta[n]-\delta[n-1]$，因为 $u[n]*(\delta[n]-\delta[n-1])=u[n]-u[n-1]=\delta[n]$。

## 5. 微分/差分方程与方框图

工程中的连续时间系统常用线性常系数微分方程描述，离散时间系统则用线性常系数差分方程；方程只给出输入输出的隐式关系，还需附加条件才能确定唯一响应。

!!! abstract "定义 5.1（线性常系数微分与差分方程）"
    $N$ 阶线性常系数微分方程与差分方程分别为

    $$\sum_{k=0}^{N}a_k\frac{\mathrm{d}^k y(t)}{\mathrm{d}t^k}=\sum_{k=0}^{M}b_k\frac{\mathrm{d}^k x(t)}{\mathrm{d}t^k},\qquad \sum_{k=0}^{N}a_k y[n-k]=\sum_{k=0}^{M}b_k x[n-k],$$

    其中 $a_k,b_k$ 为常数，$a_N\ne0$，$N$ 为方程的阶数，$M$ 为输入项的最高阶数。

!!! abstract "定义 5.2（初始松弛）"
    规定：若输入在 $t_0$ 之前为零，则输出在 $t_0$ 之前也为零（离散情形把 $t$ 换成 $n$），称系统满足初始松弛（initial rest）；连续情形相当于 $y(t_0)=\frac{\mathrm{d}y}{\mathrm{d}t}(t_0)=\cdots=y^{(N-1)}(t_0)=0$，差分情形取 $y[-N]=\cdots=y[-1]=0$。

满足初始松弛的上述系统是因果的 LTI 系统，其响应分解为 $y=y_p+y_h$：$y_p$ 是满足方程的一个特解，$y_h$ 是输入置零时齐次方程的解（自然响应）。

对差分方程，若 $a_0\ne0$，可解出

$$y[n]=\frac{1}{a_0}\left(\sum_{k=0}^{M}b_k x[n-k]-\sum_{k=1}^{N}a_k y[n-k]\right).$$

需要用到过去输出（$N\ge1$）时称递归方程，系统一般有无限长冲激响应（infinite impulse response，IIR）；$N=0$ 时输出只依赖当前与有限个过去输入，是非递归方程，系统为有限长冲激响应（finite impulse response，FIR），$h[n]=b_n/a_0$（$0\le n\le M$）。

方框图用三种基本单元实现上述运算：求和器、系数乘法器和单位延迟（连续时间用积分器）。设 $\alpha,\beta$ 为常数，一阶差分方程 $y[n]+\alpha y[n-1]=\beta x[n]$ 改写为 $y[n]=-\alpha y[n-1]+\beta x[n]$：$\beta x[n]$ 进入求和器，输出 $y[n]$ 经单位延迟后乘 $-\alpha$ 反馈回求和器。连续时间一阶方程 $\frac{\mathrm{d}y}{\mathrm{d}t}+\alpha y=\beta x$ 写成 $\frac{\mathrm{d}y}{\mathrm{d}t}=\beta x-\alpha y$，初始松弛下 $y(t)=\int_{-\infty}^{t}[\beta x(\tau)-\alpha y(\tau)]\,\mathrm{d}\tau$：$\beta x$ 与 $-\alpha y$ 在求和器相加，经积分器得到 $y$ 并反馈。延迟器或积分器是记忆单元，其初值就是初始条件；实际实现优先用积分器而非微分器，因为后者对噪声与误差敏感。

## 6. 奇异函数

前面的分解把 $\delta$ 当作已知基元。冲激是短脉冲的理想化极限，没有普通函数逐点的数值意义，但可由它与任意信号卷积时的作用来刻画。

!!! abstract "定义 6.1（单位冲激的卷积定义）"
    $\delta(t)$ 是满足 $x*\delta=x$（对任意连续信号 $x$）的信号；等价地，对任意在 $0$ 处连续的 $g$，

    $$\int_{-\infty}^{+\infty}g(\tau)\delta(\tau)\,\mathrm{d}\tau=g(0).$$

    取 $g(\tau)=1$ 得 $\int_{-\infty}^{+\infty}\delta(\tau)\,\mathrm{d}\tau=1$；由两式还可推出 $f(t)\delta(t)=f(0)\delta(t)$（$f$ 在 $0$ 处连续）。

!!! abstract "定义 6.2（单位冲激偶）"
    输出为输入导数的 LTI 系统，其单位冲激响应记为 $u_1(t)=\delta'(t)$，称为单位冲激偶（unit doublet）：

    $$\frac{\mathrm{d}x(t)}{\mathrm{d}t}=x(t)*u_1(t).$$

    对 $k$ 阶导数同样定义 $u_k(t)$。

??? note "推导"
    **要证**：对在 $0$ 处可导的 $g$，$\int_{-\infty}^{+\infty}g(\tau)u_1(\tau)\,\mathrm{d}\tau=-g'(0)$。

    **已知**：$x*u_1=x'$；卷积满足交换律；$x(t)=g(-t)$ 可导。

    **第一步（化到 $t=0$）**：取 $x(t)=g(-t)$，则 $x'(t)=-g'(-t)$，在 $t=0$ 有 $(g(-t)*u_1)(t)|_{t=0}=-g'(0)$。

    **第二步（交换卷积次序）**：用交换律把卷积写成 $\int_{-\infty}^{+\infty}g(\tau-t)u_1(\tau)\,\mathrm{d}\tau$，令 $t=0$ 即得结论。

    **结论**：取 $g=1$ 得 $\int_{-\infty}^{+\infty}u_1(\tau)\,\mathrm{d}\tau=0$，即冲激偶面积为零。$\square$

宽度为 $\Delta$、面积为 $1$ 的矩形脉冲 $\delta_\Delta(t)$ 的导数 $\frac{\mathrm{d}}{\mathrm{d}t}\delta_\Delta(t)=\frac{1}{\Delta}[\delta(t)-\delta(t-\Delta)]$ 在 $\Delta\to0$ 时趋于 $u_1(t)$。积分方向定义 $u_{-1}(t)=u(t)$，则 $u_{-2}(t)=u(t)*u(t)=tu(t)$，一般

$$u_{-k}(t)=\underbrace{u(t)*\cdots*u(t)}_{k\text{ 个}}=\frac{t^{k-1}}{(k-1)!}u(t)\quad(k\ge1),$$

且对整数 $k,r$ 有 $u_k*u_r=u_{k+r}$，约定 $u_0=\delta$；特别地 $u*u_1=\delta$，说明积分器与微分器互为逆系统。这些由单位冲激、阶跃及其各阶导数与积分组成的信号统称奇异函数（singular functions）。

## 例题

!!! example "例 7.1（两个单边指数信号的卷积积分）"
    设 $a>0$、$b>0$ 且 $a\ne b$，求 $x(t)=\mathrm{e}^{-at}u(t)$ 与 $h(t)=\mathrm{e}^{-bt}u(t)$ 的卷积积分；并写出 $a=b$ 时的结果，核对 $t=0$、$t\to+\infty$ 与峰值位置。

??? note "解答"
    **求解**：两信号的非零区间都在 $t\ge0$，故 $t<0$ 时 $y(t)=0$。对 $t\ge0$，乘积非零要求 $0\le\tau\le t$，

    $$y(t)=\int_0^t\mathrm{e}^{-a\tau}\mathrm{e}^{-b(t-\tau)}\,\mathrm{d}\tau=\mathrm{e}^{-bt}\int_0^t\mathrm{e}^{-(a-b)\tau}\,\mathrm{d}\tau=\frac{\mathrm{e}^{-at}-\mathrm{e}^{-bt}}{b-a}.$$

    当 $a=b$ 时直接积分得 $y(t)=t\mathrm{e}^{-at}$。于是 $y(t)=\dfrac{\mathrm{e}^{-at}-\mathrm{e}^{-bt}}{b-a}u(t)$（$a\ne b$）。核对：$y(0^+)=0$，$\lim_{t\to\infty}y(t)=0$；导数 $y'(t)=\dfrac{-a\mathrm{e}^{-at}+b\mathrm{e}^{-bt}}{b-a}$，令其为零得 $\mathrm{e}^{-(a-b)t}=b/a$，峰值位于 $t=\dfrac{\ln(a/b)}{a-b}$，峰值有限且为正。

!!! example "例 7.2（一阶差分方程与初始松弛）"
    系统由 $y[n]-\frac12 y[n-1]=x[n]$ 描述并满足初始松弛。求单位脉冲响应 $h[n]$，判断因果性与 BIBO 稳定性；再求输入 $x[n]=(1/3)^n u[n]$ 时的响应 $y[n]$。

??? note "解答"
    **求解**：令 $x[n]=\delta[n]$。由初始松弛 $h[n]=0$（$n<0$），递推得 $h[0]=1$、$h[n]=\frac12 h[n-1]=(\frac12)^n$，故 $h[n]=(\frac12)^n u[n]$。$n<0$ 时 $h[n]=0$，系统因果；$\sum_{n=0}^{\infty}(\frac12)^n=2<\infty$，由 BIBO 判据系统稳定。对 $x[n]=(\frac13)^n u[n]$，设 $y[n]=A(\frac12)^n+B(\frac13)^n$（$n\ge0$，$A,B$ 为常数）：代入差分方程得 $B=-2$，再由 $y[0]=1$ 得 $A=3$，所以 $y[n]=[3(\frac12)^n-2(\frac13)^n]u[n]$。核对：$y[0]=1$，$n\to\infty$ 时 $y[n]\to0$。

## 习题

1. 设 $x[n]=u[n]-u[n-3]$，$h[n]=(1/2)^n u[n]$。求 $y[n]=x[n]*h[n]$，分别写出 $n<0$、$n=0$、$n=1$、$n\ge2$ 的表达式，并说明 $n$ 继续增大时的行为。
2. 设 LTI 系统的单位冲激响应为 $h(t)=\mathrm{e}^{-at}u(t)$ 或 $h(t)=\mathrm{e}^{at}u(-t)$（$a$ 为实常数）。分别讨论 $a$ 取何值时系统因果、何值时 BIBO 稳定，并给出一个非因果但稳定的例子。

??? note "习题答案"
    **求解**：

    **1.** $x[k]$ 只在 $k=0,1,2$ 为 $1$，$h[n-k]$ 要求 $k\le n$。$n<0$ 无重叠，$y[n]=0$；$y[0]=1$；$y[1]=1+\frac12=\frac32$；$n\ge2$ 时

    $$y[n]=\sum_{k=0}^{2}(\tfrac12)^{n-k}=(\tfrac12)^{n-2}\left(1+\tfrac12+\tfrac14\right)=7\cdot2^{-n}.$$

    $n=2$ 给出 $7/4$，与直接求和一致；$n$ 继续增大时输出按 $2^{-n}$ 衰减而不立即为零，因为 $h$ 是无限长序列。

    **2.** 对 $h(t)=\mathrm{e}^{-at}u(t)$：$t<0$ 时 $h(t)=0$，系统对所有 $a$ 因果；$\int_0^\infty\mathrm{e}^{-at}\,\mathrm{d}t=1/a$ 当且仅当 $a>0$ 时有限，故 $a>0$ 时 BIBO 稳定，$a\le0$ 时不稳定。对 $h(t)=\mathrm{e}^{at}u(-t)$：$t<0$ 时 $h(t)\ne0$，系统非因果；$\int_{-\infty}^0\mathrm{e}^{at}\,\mathrm{d}t=1/a$ 当且仅当 $a>0$ 时有限，故 $a>0$ 时 BIBO 稳定。例如取 $a=1$，$h(t)=\mathrm{e}^{t}u(-t)$ 非因果但稳定。

## 相关页面

- [信号与系统基本概念](basic-concepts.md)：本页用到的单位脉冲、单位冲激、单位阶跃与 LTI 概念。
- [周期信号的傅里叶级数](fourier-series.md)、[连续时间傅里叶变换](ctft.md)与[离散时间傅里叶变换](dtft.md)：卷积定理把时域卷积化为频域乘积；[拉普拉斯变换](laplace.md)与[z 变换](z-transform.md)：系统函数、因果性与稳定性的复频率判据；[线性反馈系统与状态空间](feedback.md)：方框图、反馈与状态实现。
- 相邻模块：[动态电路的 s 域分析](../circuits/s-domain.md)、[拉普拉斯变换](../../math/math-physics/laplace-transform.md)、[线性方程组](../../math/ode/ode-systems.md)；算法与实现：[多项式与快速傅里叶变换](../../cs/algo/fft.md)、[系统函数与频率响应](../analog/system-functions.md)、[数模与模数转换](../digital/adc-dac.md)。
