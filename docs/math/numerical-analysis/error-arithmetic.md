# 误差分析与计算机算术

数值计算只能使用有限精度算术，故须回答误差如何度量、传播与控制。本页先建立绝对误差、相对误差与有效数字，再描述浮点数系统与 IEEE 算术的边界行为，最后区分问题病态性与算法稳定性。

!!! tip "前置与后续"
    前置：微积分（Taylor 展开、中值定理）、[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)；浮点表示见[信息表示：补码、浮点与编码](../../cs/systems/ics/representation.md)，范数与条件数见[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)。后续：本页的误差与条件数语言用于[非线性方程求根](nonlinear-equations.md)、[线性方程组直接解法](linear-systems-direct.md)、[插值法](interpolation.md)。

## 1. 误差的度量与有效数字

!!! abstract "定义 1.1（绝对误差与相对误差，absolute error and relative error）"
    设 $x\neq0$ 为精确值，$\bar x$ 为其近似值，称

    $$e=\bar x-x,\qquad e_r=\frac{\bar x-x}{x}$$

    分别为**绝对误差**（absolute error）与**相对误差**（relative error）。满足 $|e|\le\varepsilon$ 的 $\varepsilon$ 称为**绝对误差限**，满足 $|e_r|\le\varepsilon_r$ 的 $\varepsilon_r$ 称为**相对误差限**。

绝对误差与 $x$ 同量纲，相对误差无量纲，故精度用相对误差衡量。

!!! abstract "定义 1.2（有效数字，significant digits）"
    设近似值 $\bar x$ 的十进制规格化形式为 $\bar x=\pm0.d_1d_2\cdots d_t\cdots\times10^{p}$，其中 $d_1\neq0$。若

    $$|\bar x-x|\le\tfrac12\times10^{p-t},$$

    则称 $\bar x$ 作为 $x$ 的近似有 $t$ 位**有效数字**（significant digits）。

!!! abstract "定理 1.3（有效数字与相对误差）"
    若 $\bar x=\pm0.d_1d_2\cdots\times10^{p}$（$d_1\neq0$）有 $t$ 位有效数字，则

    $$|e_r|\le\frac{10^{1-t}}{2d_1-10^{1-t}}\le\frac{10^{1-t}}{2d_1-1}.$$

    特别地，$d_1$ 不太小时 $|e_r|\lesssim\frac{1}{2d_1}10^{1-t}$；反之不成立，由相对误差界不能反推有效数字的位数。

??? note "证明"
    **要证**：$|e_r|\le\dfrac{10^{1-t}}{2d_1-10^{1-t}}\le\dfrac{10^{1-t}}{2d_1-1}$。

    由定义 1.2 得 $|e|\le\frac12\times10^{p-t}$，又 $|\bar x|\ge d_1\times10^{p-1}$，故 $|x|\ge|\bar x|-|e|\ge\big(d_1-\tfrac12\times10^{1-t}\big)10^{p-1}$。于是

    $$|e_r|=\frac{|e|}{|x|}\le\frac{\tfrac12\times10^{p-t}}{\big(d_1-\tfrac12\times10^{1-t}\big)10^{p-1}}=\frac{10^{1-t}}{2d_1-10^{1-t}}.$$

    由 $t\ge1$ 得 $10^{1-t}\le1$，故分母 $\ge2d_1-1$，第二个不等式成立。$\square$

!!! abstract "定义 1.4（截断误差与舍入误差，truncation error and rounding error）"
    用有限过程代替无限过程产生的误差称为**截断误差**（truncation error），有限精度算术产生的误差称为**舍入误差**（rounding error）。

## 2. 浮点数与计算机算术

!!! abstract "定义 2.1（浮点数系统，floating-point number system）"
    给定基数 $\beta\ge2$、精度 $t$、指数范围 $L<U$，

    $$\mathbb{F}(\beta,t,L,U)=\{0\}\cup\big\{\pm(0.d_1d_2\cdots d_t)_\beta\times\beta^{q}:\ L\le q\le U,\ 1\le d_1\le\beta-1\big\}.$$

    满足 $d_1\neq0$ 的数称为**规格化数**（normalized number）；$\varepsilon_{\mathrm{mach}}=\beta^{1-t}$ 称为**机器精度**（machine epsilon），即 $1$ 与下一个机器数之差。

正规格化数共 $(\beta-1)\beta^{t-1}(U-L+1)$ 个。

!!! abstract "定理 2.2（浮点舍入的相对误差界）"
    设 $x\neq0$ 在规格化范围内，$\mathrm{fl}(x)$ 为按最近舍入所得的机器数。则存在 $\delta$ 使

    $$\mathrm{fl}(x)=x(1+\delta),\qquad|\delta|\le u:=\tfrac12\beta^{1-t},$$

    称 $u$ 为**单位舍入误差**（unit roundoff）。

??? note "证明"
    **要证**：存在满足 $|\delta|\le u=\tfrac12\beta^{1-t}$ 的 $\delta$，使 $\mathrm{fl}(x)=x(1+\delta)$。

    设 $x$ 落在相邻机器数 $x_1<x<x_2$ 之间，$x\in[\beta^{q-1},\beta^{q})$。区间内机器数间距为 $\beta^{q-t}$，故最近舍入误差不超过半个间距：

    $$|\mathrm{fl}(x)-x|\le\tfrac12\beta^{q-t}.$$

    又 $x\ge x_1\ge\beta^{q-1}$，于是

    $$\left|\frac{\mathrm{fl}(x)-x}{x}\right|\le\frac{\tfrac12\beta^{q-t}}{\beta^{q-1}}=\tfrac12\beta^{1-t}=u.\qquad\square$$

一次舍入即乘以 $1+\delta$（$|\delta|\le u$），相对误差在一阶意义下相加。

**常见系统。** Marc-32 取 $\beta=2,t=24,L=-126,U=127$，得 $\varepsilon_{\mathrm{mach}}=2^{-23}\approx1.19\times10^{-7}$、$u=2^{-24}\approx5.96\times10^{-8}$；IEEE 754 双精度取 $t=53$、$L=-1022$、$U=1023$，得 $\varepsilon_{\mathrm{mach}}=2^{-52}\approx2.22\times10^{-16}$、$u=2^{-53}\approx1.11\times10^{-16}$。$\varepsilon_{\mathrm{mach}}$ 与 $u$ 是两个量，不能互换。

有效数字、机器精度与单位舍入误差的对照：

| 量 | 定义与要点 |
| :--- | :--- |
| 有效数字 $t$ | 十进制近似满足 $\lvert\bar x-x\rvert\le\frac12\times10^{p-t}$ 时的位数 |
| 机器精度 $\varepsilon_{\mathrm{mach}}$ | $\beta^{1-t}$，$1$ 与下一个机器数之差 |
| 单位舍入误差 $u$ | $\frac12\beta^{1-t}$，一次舍入的相对误差界 |

!!! abstract "定义 2.3（上溢、下溢与 NaN）"
    在 $\mathbb{F}(\beta,t,L,U)$ 中：

    - 绝对值超过 $(1-\beta^{-t})\beta^{U}$ 时称**上溢**（overflow），返回 $\pm\infty$ 或终止；
    - 支持非规格化数时，$|x|<\beta^{L-1}$ 进入**次正规数**（subnormal）区间，最小正次正规数为 $\beta^{L-t}$，再小则**下溢**（underflow）为 $0$；
    - $0/0$、$\infty-\infty$ 等无定义运算返回 **NaN**（not a number），且 NaN 与包括自身在内的任何数都不相等。

!!! example "例 2.1（结合律失效）"
    在十进制三位舍入系统 $\mathbb{F}(10,3,-9,9)$ 中比较 $(1-1)+0.0004$ 与 $1+(-1+0.0004)$。

??? note "解答"
    **解**：小于 $1$ 的最大机器数为 $0.999$，它与 $1.00$ 的间距为 $10^{-3}$。先算括号：$1-1=0$，故 $(1-1)+0.0004=0.0004$。

    另一侧 $-1+0.0004=-0.9996$，距 $-1.00$ 为 $4\times10^{-4}$，故舍入为 $-1.00$，于是 $1+(-1.00)=0$。

    两路径结果不同，故浮点加法不满足结合律。$\square$

## 3. 误差传播与问题的病态性

!!! abstract "定理 3.1（误差传播的一阶公式）"
    设 $y=f(x_1,\dots,x_n)$ 在 $(x_1,\dots,x_n)$ 附近连续可微，$x_i\neq0$，$f\neq0$。若 $\tilde x_i=x_i(1+\delta_i)$，$|\delta_i|\ll1$，记 $\delta_y=(f(\tilde x_1,\dots,\tilde x_n)-y)/y$，则一阶近似下

    $$\delta_y\approx\sum_{i=1}^{n}c_i\delta_i,\qquad c_i=\frac{x_i}{f}\frac{\partial f}{\partial x_i},$$

    称 $c_i$ 为**相对误差放大因子**，$\kappa=\sum_{i=1}^{n}|c_i|$ 为该计算问题的**条件数**（condition number）。

??? note "证明"
    **要证**：一阶近似下 $\delta_y\approx\sum_{i=1}^{n}c_i\delta_i$，且 $|\delta_y|\lesssim\kappa\max_i|\delta_i|$。

    由 $\tilde x_i=x_i(1+\delta_i)$，一阶 Taylor 展开给出

    $$f(\tilde x)-f(x)\approx\sum_{i=1}^{n}\frac{\partial f}{\partial x_i}x_i\delta_i.$$

    两端同除以 $y=f(x)$，得 $\delta_y\approx\sum_i\frac{x_i}{f}\frac{\partial f}{\partial x_i}\delta_i$；再由三角不等式

    $$|\delta_y|\lesssim\sum_{i=1}^{n}|c_i||\delta_i|\le\kappa\max_i|\delta_i|.\qquad\square$$

$\kappa$ 只依赖问题，与算法无关；$\kappa\gg1$ 为**病态问题**（ill-conditioned problem），否则为**良态问题**（well-conditioned problem）。病态问题的最坏误差放大可达 $\kappa$ 倍，任何算法都不能挽救，只能提高输入精度或改写问题。

乘法 $y=x_1x_2$ 与除法 $y=x_1/x_2$ 的放大因子分别为 $(1,1)$、$(1,-1)$，$\kappa=2$；加法与减法的 $\kappa=\frac{|x_1|+|x_2|}{|x_1\pm x_2|}$，异号相加或相近数相减时 $\kappa$ 很大。

这里把 $x_1,x_2$ 当作彼此独立、各带相对误差的输入数据：$\kappa$ 大只说明输入误差会被放大。若两个大数只是计算中途产生的近似量（如分别算出的 $\sqrt{x+1}$ 与 $\sqrt{x}$），相减抹掉的有效数字来自算法自身，并非原问题病态；这种失精可以通过代数改写消除。

## 4. 算法的数值稳定性

!!! abstract "定义 4.1（数值稳定性，numerical stability）"
    设 $x$ 为精确数据，$f(x)\neq0$ 为问题的精确值，算法在有限精度下给出 $\tilde f(x)$，问题条件数为 $\kappa$。若计算结果的相对误差满足

    $$\frac{|\tilde f(x)-f(x)|}{|f(x)|}=\mathcal{O}\big((1+\kappa)u\big),$$

    即舍入误差没有被放大到远超问题条件数所允许的量级，则称该算法**数值稳定**（numerically stable）；若相对误差远大于 $(1+\kappa)u$，称其**不稳定**。

稳定性是算法的性质，病态性是问题的性质，不可混淆；若数据本身带相对误差 $\varepsilon$，结果相对误差中的 $\mathcal{O}(\kappa\varepsilon)$ 部分来自问题条件数，不属于算法不稳定。

!!! abstract "定义 4.2（向后误差与向后稳定，backward error and backward stability）"
    **向后误差分析**（backward error analysis）问的是结果是否恰为某个微小扰动数据的精确解；所需扰动量级为 $\mathcal{O}(u)$ 时称算法**向后稳定**（backward stable）。结果与精确解之差称为**向前误差**（forward error）。

带主元的 Gauss 消去法向后稳定，但向前误差仍会被条件数放大——稳定算法也救不了病态问题。

!!! abstract "定理 4.3（不稳定递推的误差放大）"
    设递推 $I_n=1-nI_{n-1}$ 由精确初值 $I_0$ 产生 $I_n$，$\tilde I_n$ 由初值 $I_0+\epsilon_0$ 产生。则第 $n$ 步误差为

    $$\tilde I_n-I_n=(-1)^{n}n!\,\epsilon_0,$$

    即误差按阶乘增长，该递推不稳定。

??? note "证明"
    **要证**：第 $n$ 步的绝对误差满足 $\epsilon_n=(-1)^{n}n!\,\epsilon_0$，从而 $|\epsilon_n|=n!\,|\epsilon_0|$ 按阶乘增长。

    记 $\epsilon_n=\tilde I_n-I_n$。把 $\tilde I_n=1-n\tilde I_{n-1}$ 与 $I_n=1-nI_{n-1}$ 相减，得 $\epsilon_n=-n\epsilon_{n-1}$。

    对 $n$ 归纳：$n=1$ 时 $\epsilon_1=-\epsilon_0$，符合 $(-1)^1 1!\,\epsilon_0$；设 $\epsilon_{n-1}=(-1)^{n-1}(n-1)!\epsilon_0$，则

    $$\epsilon_n=-n\epsilon_{n-1}=-n\cdot(-1)^{n-1}(n-1)!\,\epsilon_0=(-1)^{n}n!\,\epsilon_0.\qquad\square$$

!!! example "例 4.1（同一递推的两个方向）"
    设 $I_n=\int_0^1x^{n}e^{x-1}\,dx$（$n\ge0$）。证明 $n\ge1$ 时 $I_n=1-nI_{n-1}$ 且 $I_n\to0$，并说明正向递推不稳定而反向递推稳定。

??? note "解答"
    **解**：分部积分（取 $u=x^n$、$\mathrm{d}v=e^{x-1}\mathrm{d}x$）：

    $$I_n=\Big[x^{n}e^{x-1}\Big]_0^1-n\int_0^1x^{n-1}e^{x-1}\mathrm{d}x=1-nI_{n-1}.$$

    因 $e^{x-1}\le1$，有 $0<I_n\le\int_0^1x^n\mathrm{d}x=\frac{1}{n+1}$，故 $I_n\to0$。

    正向：由定理 4.3，误差放大 $n!$ 倍。双精度下 $\epsilon_0\sim10^{-16}$，$n=20$ 时 $20!\approx2.43\times10^{18}$，放大量已超过 $I_{20}$ 本身，结果完全失真。

    反向：由 $I_{n-1}=(1-I_n)/n$，误差满足 $|\epsilon_{n-1}|=|\epsilon_n|/n$。从 $I_{30}=0$ 起算（$I_{30}<1/31$，起始误差 $<0.032$），经 30 步该误差缩小 $30!\approx2.65\times10^{32}$ 倍、传播到 $I_0$ 的部分约 $1.2\times10^{-34}$；各步新引入的舍入误差不会被放大，故总误差保持 $O(u)\approx10^{-16}$ 量级。$\square$

## 例题

!!! example "例 5.1（相近数相减的抵消）"
    在 7 位十进制有效数字下计算 $\sqrt{10^6+1}-\sqrt{10^6}$，再与恒等式 $\sqrt{x+1}-\sqrt{x}=\frac{1}{\sqrt{x+1}+\sqrt{x}}$ 比较。

??? note "解答"
    **解**：直接计算：7 位有效数字下 $\sqrt{1000001}=1000.000$、$\sqrt{1000000}=1000.000$，相减得 $0$，有效数字全部丢失；而真值为 $4.99999875\times10^{-4}$。

    改用恒等式：

    $$\sqrt{1000001}-\sqrt{1000000}=\frac{1}{\sqrt{1000001}+\sqrt{1000000}}\approx\frac{1}{2000.000}=5.000000\times10^{-4},$$

    与真值的相对误差约 $2.5\times10^{-7}$，精度基本恢复。

    这里问题本身良态：$f(x)=\sqrt{x+1}-\sqrt{x}$ 满足 $\frac{xf'(x)}{f(x)}=-\frac12\sqrt{\frac{x}{x+1}}\approx-0.5$，条件数 $\kappa\approx0.5$。失精完全来自中间量 $\sqrt{10^6+1}$ 与 $\sqrt{10^6}$ 的相减，是算法不稳定；改写公式即消除抵消。$\square$

!!! example "例 5.2（二次方程求根的稳定化）"
    在 4 位有效数字算术下解 $x^{2}-1000x+1=0$，并给出稳定的求根方法。

??? note "解答"
    **解**：求根公式给出 $x_{1,2}=500\pm\sqrt{250000-1}$。4 位算术下 $\sqrt{249999}=500.0$，于是

    $$x_1=1000,\qquad x_2=500-500.0=0,$$

    $x_2$ 完全失真，而真值为 $x_2=0.001000001$。

    由韦达定理 $x_1x_2=1$，改用 $x_2=\frac{1}{x_1}=\frac{1}{1000}=0.001000$，4 位有效数字全部保住。

    这里问题本身良态，失精来自求根公式中的相近数相减；一般地，对 $ax^2+bx+c=0$，先用公式算出绝对值较大的那个根，另一个根由 $x_1x_2=c/a$ 得到，可完全避开相近数相减。$\square$

## 习题

1. 设 $\bar x=2.718$ 是 $\mathrm{e}$ 的近似值。求绝对误差限与相对误差限，并判断 $\bar x$ 有几位有效数字。
2. 写出 $\mathbb{F}(10,3,-2,2)$ 中正规格化数的个数，并给出最大数、最小正规格化数与机器精度。
3. 设 $y=\frac{x_1x_2}{x_3}$（$x_i\neq0$）。求相对误差传播的一阶公式与该问题的条件数。

??? note "习题答案"
    **1.** $|e|\le\frac12\times10^{-3}=5\times10^{-4}$；又 $\bar x=0.2718\times10^1$，$p=1$，由 $0.5\times10^{1-t}=5\times10^{-4}$ 得 $t=4$，即 4 位有效数字。相对误差限为 $\frac{5\times10^{-4}}{2.718}\approx1.8\times10^{-4}$。

    **2.** 尾数有 $9\times10\times10=900$ 种，指数 $q\in\{-2,-1,0,1,2\}$ 有 5 种，故正规格化数 $4500$ 个。最大数 $0.999\times10^{2}=99.9$，最小正规格化数 $0.100\times10^{-2}=10^{-3}$，机器精度 $\varepsilon_{\mathrm{mach}}=10^{1-3}=10^{-2}$（单位舍入误差 $u=5\times10^{-3}$）。

    **3.** 取对数 $\ln y=\ln x_1+\ln x_2-\ln x_3$，微分得 $\delta_y\approx\delta_1+\delta_2-\delta_3$，放大因子为 $(1,1,-1)$，条件数 $\kappa=1+1+1=3$。

## 相关页面

- 先修：[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)、[信息表示：补码、浮点与编码](../../cs/systems/ics/representation.md)
- 后续：[非线性方程求根](nonlinear-equations.md)、[线性方程组直接解法](linear-systems-direct.md)、[插值法](interpolation.md)、[函数逼近与最小二乘拟合](approximation.md)、[数值积分与数值微分](numerical-integration.md)、[常微分方程数值解](ode.md)
- 对照：[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)、[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)
