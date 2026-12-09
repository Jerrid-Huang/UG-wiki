# 误差分析与计算机算术

数值分析的一切结论都建立在**有限精度**之上：计算机只能精确表示有限多个实数，每次运算都要舍入。本页先建立误差的度量语言——绝对误差、相对误差与有效数字，再描述浮点数系统与 IEEE 算术的边界行为（上溢、下溢、NaN），最后给出两条贯穿全书的判据：问题的**病态性**（conditioning）与算法的**数值稳定性**（stability）。

!!! tip "前置与后续"
    前置：微积分（Taylor 展开、中值定理）与 [预备知识](../logic/preliminaries.md)。后续：[非线性方程求根](nonlinear-equations.md)、[线性方程组直接解法](linear-systems-direct.md)、[插值法](interpolation.md)、[数值积分与数值微分](numerical-integration.md)。浮点数的机器表示见 [信息表示](../../systems/ics/representation.md)，范数与条件数的系统讨论见 [向量范数与矩阵范数](../numerical-linear-algebra/norms.md)。
    
## 1. 误差的度量与有效数字

!!! abstract "定义 1.1（绝对误差与相对误差）"
    设 $x\neq0$ 为精确值，$\bar x$ 为其近似值。称 $e=\bar x-x$ 为**绝对误差**（absolute error），称下式为**相对误差**（relative error）：
    
    $$e_r=\frac{\bar x-x}{x}$$
    
    若 $|e|\le\varepsilon$，称 $\varepsilon$ 为**绝对误差限**；若 $|e_r|\le\varepsilon_r$，称 $\varepsilon_r$ 为**相对误差限**。
    
绝对误差带量纲，相对误差无量纲。$1$ 厘米的误差对 $1$ 米的距离是灾难，对 $1$ 千米的距离却可忽略——所以衡量精度的是相对误差。浮点舍入天然控制的也正是相对误差（见定理 2.1），这使相对误差成为数值分析的基本尺度。

!!! abstract "定义 1.2（有效数字）"
    设近似值 $\bar x$ 的十进制规格化形式为 $\bar x=\pm0.d_1d_2\cdots d_t\cdots\times10^{p}$，其中 $d_1\neq0$。若
    
    $$|\bar x-x|\le\tfrac12\times10^{p-t},$$
    
    则称 $\bar x$ 作为 $x$ 的近似有 $t$ 位**有效数字**（significant digits），并称 $d_1d_2\cdots d_t$ 为有效数字位。
    
有效数字把“绝对误差”翻译成“可信的十进制位数”：$p$ 决定数量级，$p-t$ 决定最后一位可信的位置。

!!! abstract "定理 1.1（有效数字与相对误差）"
    若 $\bar x=\pm0.d_1d_2\cdots\times10^{p}$（$d_1\neq0$）有 $t$ 位有效数字，则
    
    $$|e_r|\le\frac{10^{1-t}}{2d_1-10^{1-t}}\le\frac{10^{1-t}}{2d_1-1}.$$
    
    特别地，$d_1$ 不太小时 $|e_r|\lesssim\frac{1}{2d_1}10^{1-t}$：有效数字每多一位，相对误差约缩小到 $\frac{1}{10}$。
    
??? note "证明"
    **要证**：$|e_r|\le\dfrac{10^{1-t}}{2d_1-10^{1-t}}$，并由此推出较粗的界 $|e_r|\le\dfrac{10^{1-t}}{2d_1-1}$。
    
    由定义 1.2 有 $|e|\le\frac12\times10^{p-t}$。另一方面 $\bar x$ 首位非零，故 $|\bar x|\ge d_1\times10^{p-1}$，于是
    
    $$|x|\ge|\bar x|-|\bar x-x|\ge d_1\times10^{p-1}-\tfrac12\times10^{p-t}=\Big(d_1-\tfrac12\times10^{1-t}\Big)10^{p-1}.$$
    
    两式相除，得
    
    $$|e_r|=\frac{|e|}{|x|}\le\frac{\tfrac12\times10^{p-t}}{\big(d_1-\tfrac12\times10^{1-t}\big)10^{p-1}}=\frac{10^{1-t}}{2d_1-10^{1-t}}.$$
    
    又 $t\ge1$ 时 $10^{1-t}\le1$，故分母 $2d_1-10^{1-t}\ge2d_1-1$，第二个不等式得证。$\square$
    
推导中不能用 $|x|\ge|\bar x|$ 代替 $|x|\ge|\bar x|-|e|$：$x$ 与 $\bar x$ 可以相差半个末位，忽略这一点会低估误差。

误差按来源分两类：**截断误差**（truncation error）来自用有限过程代替无限过程（例如用 Taylor 多项式代替函数），**舍入误差**（rounding error）来自有限精度算术。数值分析的核心任务就是估计这两类误差并控制其在计算过程中的增长。

## 2. 浮点数与计算机算术

!!! abstract "定义 2.1（浮点数系统）"
    给定基数 $\beta\ge2$、精度 $t$、指数范围 $L<U$，**浮点数系统**（floating-point number system）为
    
    $$\mathbb{F}(\beta,t,L,U)=\{0\}\cup\big\{\pm(0.d_1d_2\cdots d_t)_\beta\times\beta^{e}:\ L\le e\le U,\ 1\le d_1\le\beta-1\big\}.$$
    
    满足 $d_1\neq0$ 的数称为**规格化数**（normalized number）；$\varepsilon_{\mathrm{mach}}=\beta^{1-t}$ 称为**机器精度**（machine epsilon），即 $1$ 与下一个机器数之差。
    
$\mathbb{F}$ 是有限集：尾数有 $(\beta-1)\beta^{t-1}$ 种，指数有 $U-L+1$ 种，故正规格化数共 $(\beta-1)\beta^{t-1}(U-L+1)$ 个。实数到 $\mathbb{F}$ 的映射 $\mathrm{fl}$ 称为**舍入**（rounding）；若舍入到最近者，则一次运算的相对误差有统一上界，这正是浮点误差分析的公理。

!!! abstract "定理 2.1（浮点舍入的相对误差界）"
    设 $x\neq0$ 在正规化范围内，$\mathrm{fl}(x)$ 为 $x$ 按最近舍入所得的机器数，则存在 $\delta$ 使
    
    $$\mathrm{fl}(x)=x(1+\delta),\qquad|\delta|\le u:=\tfrac12\beta^{1-t}.$$
    
    称 $u$ 为**单位舍入误差**（unit roundoff）。
    
??? note "证明"
    **要证**：存在满足 $|\delta|\le u=\tfrac12\beta^{1-t}$ 的 $\delta$，使 $\mathrm{fl}(x)=x(1+\delta)$。
    
    设 $x$ 落在相邻机器数 $x_1<x<x_2$ 之间。两数指数同为 $e$，尾数相差 $\beta^{e-t}$，故最近舍入的误差不超过半个间距：
    
    $$|\mathrm{fl}(x)-x|\le\tfrac12\beta^{e-t}.$$
    
    又 $x\ge x_1\ge\beta^{e-1}$（规格化尾数首位非零），于是
    
    $$\left|\frac{\mathrm{fl}(x)-x}{x}\right|\le\frac{\tfrac12\beta^{e-t}}{\beta^{e-1}}=\tfrac12\beta^{1-t}=u.\qquad\square$$
    
定理 2.1 是浮点误差分析的“公理”：一次舍入相当于把精确值乘以 $1+\delta$，$|\delta|\le u$。串联 $k$ 次运算时，诸因子 $(1+\delta_i)$ 相乘，一阶近似下相对误差相加，这就是后文误差传播公式的来源。

**Marc-32 与 IEEE 754。** 教材讨论的 Marc-32 是 $\beta=2,t=24,L=-126,U=127$ 的二进制系统：$\varepsilon_{\mathrm{mach}}=2^{-23}\approx1.19\times10^{-7}$，$u=2^{-24}\approx5.96\times10^{-8}$。IEEE 754 双精度取 $t=53$、$L=-1022$、$U=1023$，$\varepsilon_{\mathrm{mach}}=2^{-52}\approx2.22\times10^{-16}$。十进制手算时可取 $\beta=10$，$u=5\times10^{-t}$。

**边界行为。** 结果超出最大机器数称为**上溢**（overflow），系统返回 $\pm\infty$ 或终止；绝对值小于最小正规数 $\beta^{L-1}$ 时进入**次正规数**（subnormal）区间，有效位数逐位减少，再小则**下溢**（underflow）为 $0$。$0/0$、$\infty-\infty$、$\sqrt{-1}$ 等无定义运算返回 **NaN**（not a number），且 NaN 参与的任何比较都为假。这些都是算术在极限处失效的显式信号，程序必须显式处理而不能依赖“数值自然合理”。

!!! example "例 2.1（结合律失效）"
    在十进制三位舍入系统 $\mathbb{F}(10,3,-9,9)$ 中比较 $(1-1)+0.0004$ 与 $1+(-1+0.0004)$。
    
??? note "解答"
    相邻机器数间距为 $10^{-2}$，半个间距为 $5\times10^{-3}$。先算括号：$1-1=0$，故 $(1-1)+0.0004=0.0004$。
    
    另一侧 $-1+0.0004=-0.9996$，到三位有效数字须舍入为 $-1.00$（误差 $4\times10^{-4}$），于是 $1+(-1.00)=0$。
    
    两条路径结果不同，故浮点加法不满足结合律。双精度下同样的现象表现为 $(2^{53}+1)-2^{53}=0$。$\square$
    
## 3. 误差传播与问题的病态性

!!! abstract "定理 3.1（误差传播的一阶公式）"
    设 $y=f(x_1,\dots,x_n)$ 在 $(x_1,\dots,x_n)$ 附近连续可微且 $f\neq0$，各 $x_i$ 的相对误差为 $\delta_i$（$|\delta_i|\ll1$）。则 $y$ 的相对误差一阶近似为
    
    $$\delta_y\approx\sum_{i=1}^{n}c_i\delta_i,\qquad c_i=\frac{x_i}{f}\frac{\partial f}{\partial x_i},$$
    
    称 $c_i$ 为**相对误差放大因子**，$\kappa=\sum_{i=1}^{n}|c_i|$ 为该计算问题的**条件数**（condition number）。
    
??? note "证明"
    **要证**：一阶近似下 $\delta_y\approx\sum_{i=1}^{n}c_i\delta_i$，即相对误差按放大因子 $c_i=\frac{x_i}{f}\frac{\partial f}{\partial x_i}$ 线性传播，且相对误差的绝对值不超过 $\kappa\max_i|\delta_i|$。
    
    一阶 Taylor 展开给出
    
    $$f(\tilde x)-f(x)\approx\sum_{i=1}^{n}\frac{\partial f}{\partial x_i}(\tilde x_i-x_i)=\sum_{i=1}^{n}\frac{\partial f}{\partial x_i}x_i\delta_i,$$
    
    这里用到 $\tilde x_i-x_i=x_i\delta_i$。两端同除以 $y=f(x)$，即得 $\delta_y\approx\sum_i\frac{x_i}{f}\frac{\partial f}{\partial x_i}\delta_i$。再由三角不等式
    
    $$|\delta_y|\lesssim\sum_{i=1}^{n}|c_i||\delta_i|\le\kappa\max_i|\delta_i|.$$
    
    即相对误差最多被放大 $\kappa$ 倍。$\square$
    
条件数只依赖问题本身，与算法无关。若问题的条件数 $\kappa\gg1$，称其为**病态问题**（ill-conditioned problem），否则称为**良态问题**（well-conditioned problem）。对病态问题，输入数据的微小误差会被必然放大 $\kappa$ 倍，任何算法都无法挽救；能做的只是提高输入精度或改写问题本身。

基本运算的条件数可以直接读出：乘法 $y=x_1x_2$ 与除法 $y=x_1/x_2$ 的放大因子分别是 $(1,1)$ 与 $(1,-1)$，$\kappa$ 都是 $2$，都不放大误差；而加法的 $\kappa=\frac{|x_1|+|x_2|}{|x_1+x_2|}$ 在异号相近数相加时爆炸。相对地，绝对误差经运算后的放大规律要简单得多：加减法绝对误差相加，乘法绝对误差按 $|x_2|$、$|x_1|$ 加权。

两数相减 $y=x_1-x_2$ 的条件数为 $\kappa=\frac{|x_1|+|x_2|}{|x_1-x_2|}$：当 $x_1\approx x_2$ 时分子不变而分母趋于零，$\kappa\to\infty$。这种**相近数相减的抵消**（cancellation）会抹掉高位有效数字，是数值计算中头号误差来源，必须通过代数改写避免（见例 5.1）。

## 4. 算法的数值稳定性

!!! abstract "定义 4.1（数值稳定性）"
    设算法对精确数据给出 $f(x)$，对扰动数据给出 $\tilde f(\tilde x)$。若对任意 $|\tilde x-x|\le\varepsilon$ 都有 $|\tilde f(\tilde x)-f(x)|=\mathcal{O}(\varepsilon)$（放大因子与 $\varepsilon$ 无关），称该算法**数值稳定**（numerically stable）；若误差被放大到远大于 $\varepsilon$ 的量级，称其**不稳定**。
    
稳定性是算法的性质，可以靠换公式、换次序、换精度来改变；病态性是问题的性质，无法改变。因此数值分析的基本策略是：**对良态问题设计稳定算法，对病态问题事先识别并预警**。同一数学关系可以写出稳定与不稳定两种算法，下面的例子是这种对比的原型。

更精细的判据来自**向后误差分析**（backward error analysis）：不问计算结果离真值多远，而问它是否恰好是某个微小扰动数据的精确解。若扰动量级为 $\mathcal{O}(u)$，称算法**向后稳定**。带主元的 Gauss 消去法是向后稳定的，但它的向前误差仍会被条件数放大——这正是“稳定算法 + 病态问题”仍可能给出坏结果的根源。

!!! abstract "定理 4.1（不稳定递推的误差放大）"
    设递推 $I_n=1-nI_{n-1}$ 由精确初值 $I_0$ 产生 $I_n$。若初值带误差 $\epsilon_0$，则第 $n$ 步误差为
    
    $$\tilde I_n-I_n=(-1)^{n}n!\,\epsilon_0,$$
    
    即误差按阶乘增长，该递推不稳定。
    
??? note "证明"
    **要证**：第 $n$ 步的绝对误差满足 $\epsilon_n=(-1)^{n}n!\,\epsilon_0$，从而 $|\epsilon_n|=n!\,|\epsilon_0|$ 按阶乘增长。
    
    记 $\epsilon_n=\tilde I_n-I_n$。把 $\tilde I_n=1-n\tilde I_{n-1}$ 与 $I_n=1-nI_{n-1}$ 相减得 $\epsilon_n=-n\epsilon_{n-1}$。
    
    对 $n$ 归纳：$n=1$ 时 $\epsilon_1=-\epsilon_0$，符合 $(-1)^1 1!\,\epsilon_0$。设 $\epsilon_{n-1}=(-1)^{n-1}(n-1)!\epsilon_0$，则
    
    $$\epsilon_n=-n\epsilon_{n-1}=-n\cdot(-1)^{n-1}(n-1)!\,\epsilon_0=(-1)^{n}n!\,\epsilon_0.$$
    
    故 $|\epsilon_n|=n!\,|\epsilon_0|$，放大因子随 $n$ 阶乘增长。$\square$
    
!!! example "例 4.1（同一递推的两个方向）"
    设 $I_n=\int_0^1x^{n}e^{x-1}\,dx$。证明 $I_n=1-nI_{n-1}$ 且 $I_n\to0$，并说明正向递推不稳定而反向递推稳定。
    
??? note "解答"
    分部积分（取 $u=x^n$、$\mathrm{d}v=e^{x-1}\mathrm{d}x$）：
    
    $$I_n=\Big[x^{n}e^{x-1}\Big]_0^1-n\int_0^1x^{n-1}e^{x-1}\mathrm{d}x=1-nI_{n-1}.$$
    
    因 $e^{x-1}\le1$，有 $0<I_n\le\int_0^1x^n\mathrm{d}x=\frac{1}{n+1}$，故 $I_n\to0$。
    
    正向：由定理 4.1，误差放大 $n!$ 倍。双精度下 $\epsilon_0\sim10^{-16}$，$n=20$ 时 $20!\approx2.43\times10^{18}$，放大量已超过 $I_{20}$ 本身，结果完全失真。
    
    反向：改写为 $I_{n-1}=\frac{1-I_n}{n}$，误差满足 $\epsilon_{n-1}=-\epsilon_n/n$，即 $|\epsilon_{n-1}|=|\epsilon_n|/n$。从 $I_{30}=0$ 起算（真值 $I_{30}<1/31\approx0.032$，故起始误差不超过 $0.032$），经 30 步反向递推误差被缩小 $30!\approx2.65\times10^{32}$ 倍，$I_0$ 的误差小于 $10^{-34}$，完全可忽略。
    
    同一个数学恒等式，正反向的稳定性截然相反。$\square$
    
实际程序中常用**补偿求和**（Kahan summation）抑制累加误差：维护一个“补偿量” $c$，每次把舍入损失记入 $c$ 并在下一步补回，可把 $n$ 项求和的误差从 $\mathcal{O}(nu)$ 降到 $\mathcal{O}(u)$，代价是每项多三次浮点运算。

## 例题

!!! example "例 5.1（相近数相减的抵消）"
    在 7 位十进制有效数字下计算 $\sqrt{10^6+1}-\sqrt{10^6}$，再与恒等式 $\sqrt{x+1}-\sqrt{x}=\frac{1}{\sqrt{x+1}+\sqrt{x}}$ 比较。
    
??? note "解答"
    直接计算：$\sqrt{1000001}=1000.000$、$\sqrt{1000000}=1000.000$，相减得 $0$，有效数字全部丢失；而真值约为 $\frac{1}{2\times10^3}=5\times10^{-4}$。
    
    改用恒等式：
    
    $$\sqrt{1000001}-\sqrt{1000000}=\frac{1}{\sqrt{1000001}+\sqrt{1000000}}=\frac{1}{2000.000}=4.999999\times10^{-4},$$
    
    7 位有效数字全部保住。
    
    注意这里**问题本身是良态的**：$f(x)=\sqrt{x+1}-\sqrt{x}$ 满足 $\frac{xf'(x)}{f(x)}=-\frac12\sqrt{\frac{x}{x+1}}\approx-0.5$，条件数 $\kappa\approx0.5$。失精完全来自中间量 $\sqrt{10^6+1}$ 与 $\sqrt{10^6}$ 的相减，是**算法**不稳定；改写公式即消除抵消。$\square$
    
!!! example "例 5.2（二次方程求根的稳定化）"
    在 6 位有效数字算术下解 $x^{2}-1000x+1=0$，并给出稳定的求根方法。
    
??? note "解答"
    求根公式给出 $x_{1,2}=500\pm\sqrt{250000-1}$。6 位算术下 $\sqrt{249999}=499.999$，于是
    
    $$x_1=999.999,\qquad x_2=500-499.999=0.001,$$
    
    $x_2$ 只剩 1 位有效数字，而真值为 $x_2=0.001000001$。
    
    由韦达定理 $x_1x_2=1$，改用 $x_2=\frac{1}{x_1}=\frac{1}{999.999}=0.00100000$，6 位有效数字全部保住。
    
    一般地，对 $ax^2+bx+c=0$，先用公式算出 $|b|$ 较大一侧的那个根，另一个根由 $x_1x_2=c/a$ 得到，可完全避开相近数相减。$\square$
    
## 习题

1. 设 $\bar x=2.718$ 是 $\mathrm{e}$ 的近似值。求绝对误差限与相对误差限，并判断 $\bar x$ 有几位有效数字。
2. 证明浮点乘法满足交换律但不满足结合律，并用 $\mathbb{F}(10,3,-9,9)$ 给出反例。
3. 写出 $\mathbb{F}(10,3,-2,2)$ 中正规格化数的个数，并给出最大数、最小正规格化数与机器精度。
4. 设 $y=\frac{x_1x_2}{x_3}$（$x_i\neq0$）。求相对误差传播的一阶公式与该问题的条件数。

??? note "习题答案"
    **1.** $|e|\le\frac12\times10^{-3}=5\times10^{-4}$；又 $\bar x=0.2718\times10^1$，$p=1$，由 $0.5\times10^{1-t}=5\times10^{-4}$ 得 $t=4$，即 4 位有效数字。相对误差限为 $\frac{5\times10^{-4}}{2.718}\approx1.8\times10^{-4}$。
    
    **2.** 交换律：$xy=yx$ 作为实数的积相同，故 $\mathrm{fl}(xy)=\mathrm{fl}(yx)$。结合律：取 $a=1$、$b=-1$、$c=0.0004$，则 $(a+b)+c=0.0004$，而 $b+c=-0.9996$ 舍入为 $-1.00$，$a+(b+c)=0$，两者不等。
    
    **3.** 尾数有 $9\times10\times10=900$ 种，指数 $e\in\{-2,-1,0,1,2\}$ 有 5 种，故正规格化数 $4500$ 个。最大数 $0.999\times10^{2}=99.9$，最小正规格化数 $0.100\times10^{-2}=10^{-3}$，机器精度 $\varepsilon_{\mathrm{mach}}=10^{1-3}=10^{-2}$。
    
    **4.** 取对数 $\ln y=\ln x_1+\ln x_2-\ln x_3$，微分得 $\delta_y\approx\delta_1+\delta_2-\delta_3$，放大因子为 $(1,1,-1)$，条件数 $\kappa=1+1+1=3$。
    
## 相关页面

- 先修：[预备知识](../logic/preliminaries.md)、[信息表示](../../systems/ics/representation.md)
- 后续：[非线性方程求根](nonlinear-equations.md)、[线性方程组直接解法](linear-systems-direct.md)、[插值法](interpolation.md)、[函数逼近与最小二乘拟合](approximation.md)、[数值积分与数值微分](numerical-integration.md)、[常微分方程数值解](ode.md)
- 进阶：[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)、[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)

## 教材出处

教材：*数值分析*（Kincaid–Cheney，中文版），第 1 章“数学预备知识”（误差、相对误差与有效数字、收敛序列）与第 2 章“计算机算术运算”（浮点数、Marc-32、IEEE 标准浮点运算、机器 epsilon、上溢下溢与 NaN、相近数相减、稳定与不稳定计算、调节）。扫描版无文本层，只标注章号。