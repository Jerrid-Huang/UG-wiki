# 一元函数积分学

微分回答「变化率是多少」，积分回答反过来的问题：**变化率给定之后，总量是多少**。不定积分是求原函数的代数技术，定积分是分割、求和、取极限的分析概念，Newton–Leibniz 公式把两者接起来；最后一节把工具落到面积、体积、弧长、形心与做功。

!!! tip "前置与后续"
    前置：极限与连续见[极限与连续](single-variable-differential-limits.md)，导数与微分见[导数与中值定理](single-variable-differential-derivative.md)，用数列极限语言描述「任意分割都趋同」见[实数、序列与级数](../real-analysis/lebl-reals-sequences.md)。

    后续：多元与多重版本见[多元函数微分学](multivariable-differential.md) 与[重积分与场论公式](multiple-integrals.md)，逐项积分与 Fourier 展开见[无穷级数与傅里叶展开](series.md)，数值近似见[数值积分与数值微分](../numerical-analysis/numerical-integration.md)，把累积量当未知函数即[一阶方程](../ode/ode-first-order.md)。

## 1. 原函数与不定积分

求导表从右向左读就是积分表；唯一要小心的是求导丢掉常数，反读时必须把常数补回来。

!!! abstract "定义 1.1（原函数与不定积分）"
    设 $f$ 在区间 $I$ 上有定义。若存在函数 $F$，使 $F'(x)=f(x)$ 对一切 $x\in I$ 成立，则称 $F$ 是 $f$ 在 $I$ 上的一个**原函数**；$f$ 的全体原函数记作

    $$\int f(x)\,\mathrm{d}x=F(x)+C,$$

    称为 $f$ 的**不定积分**，其中 $C$ 为任意常数。不定积分是一族函数，不是数。

同一区间上两个原函数之差必为常数（导数恒零的函数为常数，见[导数与中值定理](single-variable-differential-derivative.md)）。由求导的线性性反读，得 $\int[\alpha f(x)+\beta g(x)]\,\mathrm{d}x=\alpha\int f(x)\,\mathrm{d}x+\beta\int g(x)\,\mathrm{d}x$，右端常数合并为一个 $C$。基本积分表是求导公式的倒写，其余形状靠换元与分部化归到表内：

| 基本积分 | 基本积分 |
| :--- | :--- |
| $\int x^{\alpha}\,\mathrm{d}x=\dfrac{x^{\alpha+1}}{\alpha+1}+C\ (\alpha\ne-1)$ | $\int\dfrac{\mathrm{d}x}{x}=\ln\lvert x\rvert+C$ |
| $\int e^{x}\,\mathrm{d}x=e^{x}+C$ | $\int a^{x}\,\mathrm{d}x=\dfrac{a^{x}}{\ln a}+C$ |
| $\int\sin x\,\mathrm{d}x=-\cos x+C$ | $\int\cos x\,\mathrm{d}x=\sin x+C$ |
| $\int\dfrac{\mathrm{d}x}{1+x^{2}}=\arctan x+C$ | $\int\dfrac{\mathrm{d}x}{\sqrt{1-x^{2}}}=\arcsin x+C$ |
| $\int\dfrac{\mathrm{d}x}{a^{2}+x^{2}}=\dfrac1a\arctan\dfrac xa+C$ | $\int\dfrac{\mathrm{d}x}{\sqrt{x^{2}\pm a^{2}}}=\ln\bigl\lvert x+\sqrt{x^{2}\pm a^{2}}\bigr\rvert+C$ |

## 2. 换元法与分部积分

求导有链式法则与乘积法则，把它们反用就得到换元法与分部积分；绝大多数初等积分由此化归到基本积分表。

!!! abstract "定理 2.1（换元积分法）"
    设 $f$ 连续。若 $\varphi$ 可导，则（第一类，凑微分）

    $$\int f(\varphi(x))\,\varphi'(x)\,\mathrm{d}x=\Bigl.\int f(u)\,\mathrm{d}u\Bigr|_{u=\varphi(x)}.$$

    若 $x=\psi(t)$ 在区间上单调、可导且 $\psi'(t)\ne0$，则反函数 $t=\psi^{-1}(x)$ 存在，且（第二类）

    $$\int f(x)\,\mathrm{d}x=\Bigl.\int f(\psi(t))\,\psi'(t)\,\mathrm{d}t\Bigr|_{t=\psi^{-1}(x)}.$$

??? note "推导"
    **要证**：两类换元公式都给出左端被积函数的原函数。

    **已知**：链式法则，以及 $\int f(u)\,\mathrm{d}u=F(u)+C$（其中 $F'=f$）。

    **第一步（第一类）**：由链式法则 $(F\circ\varphi)'(x)=f(\varphi(x))\varphi'(x)$，故 $F(\varphi(x))$ 是左端被积函数的一个原函数，第一类公式成立。

    **第二步（第二类）**：同理 $\dfrac{\mathrm{d}}{\mathrm{d}t}F(\psi(t))=f(\psi(t))\psi'(t)$；单调可导且 $\psi'\ne0$ 保证反函数存在，把 $t=\psi^{-1}(x)$ 代回即得第二类公式。

    **结论**：两式成立。 $\square$

常见配对：$\sqrt{a^{2}-x^{2}}$ 用 $x=a\sin t$，$\sqrt{a^{2}+x^{2}}$ 用 $x=a\tan t$，$\sqrt{x^{2}-a^{2}}$ 用 $x=a\sec t$。第二类换元的单调与 $\psi'\ne0$ 条件不能省；高维换元的 Jacobi 行列式取绝对值见[重积分与场论公式](multiple-integrals.md)。

!!! abstract "定理 2.2（分部积分法）"
    设 $u,v$ 可导，则

    $$\int u(x)\,\mathrm{d}v(x)=u(x)v(x)-\int v(x)\,\mathrm{d}u(x),$$

    即 $\int u(x)v'(x)\,\mathrm{d}x=u(x)v(x)-\int u'(x)v(x)\,\mathrm{d}x$。被积函数含求导后变简单的因子（对数、反三角）与容易积分的因子（幂、指数、三角）时适用。

??? note "推导"
    **要证**：$\int u(x)v'(x)\,\mathrm{d}x=u(x)v(x)-\int u'(x)v(x)\,\mathrm{d}x$。

    **已知**：乘积法则 $(uv)'=u'v+uv'$。

    **第一步（两端积分）**：$\int(uv)'\,\mathrm{d}x=uv+C_0$，右端拆成 $\int u'v\,\mathrm{d}x+\int uv'\,\mathrm{d}x$。

    **第二步（移项）**：把 $\int u'v\,\mathrm{d}x$ 移到左边并吸收常数，得 $\int uv'\,\mathrm{d}x=uv-\int u'v\,\mathrm{d}x$。

    **结论**：公式成立。 $\square$

有理函数经部分分式分解后总能积成初等函数，具体技巧见[不定积分技巧](../analysis/indefinite-integrals.md)。

## 3. 定积分：Riemann 和与可积条件

曲边梯形的面积不能用「看上去近似」来定义。正确做法是把分割、取点、求和、让分割无限变细写成极限，并要求这个极限与怎么分割、怎么取点都无关。

!!! abstract "定义 3.1（定积分）"
    设 $f$ 在 $[a,b]$ 上有界。插入分点 $a=x_0<x_1<\cdots<x_n=b$，记 $\Delta x_i=x_i-x_{i-1}$，在第 $i$ 个小区间上任取 $\xi_i\in[x_{i-1},x_i]$，作 **Riemann 和** $\sum_{i=1}^{n}f(\xi_i)\,\Delta x_i$，并令 $\lambda=\max_i\Delta x_i$。若 $\lambda\to0$ 时该和式有与分点插入方式、$\xi_i$ 取法都无关的极限，则称 $f$ 在 $[a,b]$ 上**可积**，此极限记作 $\int_{a}^{b}f(x)\,\mathrm{d}x$，并约定 $\int_{b}^{a}=-\int_{a}^{b}$、$\int_{a}^{a}=0$。

定义中「与分割、取点无关」把所有和式压到同一个数上，因此积分是函数本身的性质。由达布和（上、下和）的夹逼可得——证明见 [Riemann 积分与重积分](../analysis/riemann-integral.md)——$f$ 在 $[a,b]$ 上可积当且仅当对任意 $\varepsilon>0$ 存在分割使振幅和 $\sum_{i=1}^{n}\omega_i\,\Delta x_i<\varepsilon$，其中 $\omega_i=\sup_{[x_{i-1},x_i]}f-\inf_{[x_{i-1},x_i]}f$。无界函数必不可积。

!!! abstract "定理 3.1（连续函数可积）"
    闭区间 $[a,b]$ 上的连续函数可积。

??? note "证明"
    **要证**：$[a,b]$ 上的连续函数 $f$ 满足上面的振幅判据。

    **已知**：振幅判据；Cantor 定理，即闭区间上的连续函数一致连续：对任意 $\varepsilon>0$ 存在 $\delta>0$，当 $\lvert x-y\rvert<\delta$ 时 $\lvert f(x)-f(y)\rvert<\dfrac{\varepsilon}{b-a}$。

    **第一步（取细分割）**：任取分割使 $\lambda<\delta$，则每个小区间上任意两点距离都小于 $\delta$。

    **第二步（估计振幅）**：在第 $i$ 个小区间上取两点分别逼近上、下确界，由一致连续得 $\omega_i<\dfrac{\varepsilon}{b-a}$。

    **第三步（求和）**：$\sum_{i=1}^{n}\omega_i\,\Delta x_i<\dfrac{\varepsilon}{b-a}(b-a)=\varepsilon$，由振幅判据，$f$ 可积。 $\square$

同样的振幅判据还给出：有界且只有有限个第一类间断点的函数可积；单调有界函数可积。

## 4. Newton–Leibniz 公式与变上限积分

按定义算积分要算极限，实际不可行。本节把定积分变成原函数之差，代价是先承认连续函数的变上限积分就是它自己的原函数。

!!! abstract "定理 4.1（微积分第一基本定理）"
    设 $f$ 在 $[a,b]$ 上连续，$\Phi(x)=\int_{a}^{x}f(t)\,\mathrm{d}t$。则 $\Phi$ 在 $[a,b]$ 上可导，且 $\Phi'(x)=f(x)$；即 $\Phi$ 是 $f$ 的一个原函数，故连续函数必有原函数。

??? note "证明"
    **要证**：$\lim_{h\to0}\dfrac{\Phi(x+h)-\Phi(x)}{h}=f(x)$。

    **已知**：积分区间可加性 $\Phi(x+h)-\Phi(x)=\int_{x}^{x+h}f(t)\,\mathrm{d}t$；积分中值定理，即存在 $\xi$ 介于 $x$ 与 $x+h$ 之间使 $\int_{x}^{x+h}f(t)\,\mathrm{d}t=f(\xi)h$；$f$ 在 $x$ 处连续。

    **第一步（化简差商）**：$\dfrac{\Phi(x+h)-\Phi(x)}{h}=\dfrac1h\int_{x}^{x+h}f(t)\,\mathrm{d}t=f(\xi)$。

    **第二步（取极限）**：$h\to0$ 时 $\lvert\xi-x\rvert\le\lvert h\rvert\to0$，由连续性得 $f(\xi)\to f(x)$。

    **结论**：$\Phi'(x)=f(x)$，$\Phi$ 是 $f$ 的原函数。 $\square$

把上限换成可导函数再复合一次链式法则：$\dfrac{\mathrm{d}}{\mathrm{d}x}\int_{\varphi(x)}^{\psi(x)}f(t)\,\mathrm{d}t=f(\psi(x))\psi'(x)-f(\varphi(x))\varphi'(x)$。连续函数的原函数虽总存在，但未必是初等函数：$e^{-x^{2}}$、$\dfrac{\sin x}{x}$、$\dfrac{1}{\ln x}$ 的原函数都写不成有限次初等运算，只能靠数值积分或幂级数逐项积分（见[无穷级数与傅里叶展开](series.md)）。

!!! abstract "定理 4.2（Newton–Leibniz 公式）"
    设 $f$ 在 $[a,b]$ 上连续，$F$ 是 $f$ 在 $[a,b]$ 上的任一原函数，则

    $$\int_{a}^{b}f(x)\,\mathrm{d}x=F(b)-F(a)=:\Bigl[F(x)\Bigr]_{a}^{b}.$$

??? note "证明"
    **要证**：$\int_{a}^{b}f(x)\,\mathrm{d}x=F(b)-F(a)$。

    **已知**：定理 4.1 给出 $\Phi(x)=\int_{a}^{x}f(t)\,\mathrm{d}t$ 是 $f$ 的原函数；同一区间上两个原函数之差为常数，即 $F(x)-\Phi(x)\equiv C$。

    **第一步（定常数）**：取 $x=a$，此时 $\Phi(a)=\int_{a}^{a}f=0$，得 $C=F(a)$，于是 $\Phi(x)=F(x)-F(a)$。

    **第二步（取 $x=b$）**：$\int_{a}^{b}f(x)\,\mathrm{d}x=\Phi(b)=F(b)-F(a)$。

    **结论**：公式成立，且与所选原函数无关（不同原函数只差常数，相减相消）。 $\square$

## 5. 定积分的换元、分部与反常积分

定积分算出来是数，换元时上下限跟着换且不必把变量换回去；反常积分把「区间趋于无穷」或「被积函数趋于无穷」写进极限，收敛与否成为独立问题。

!!! abstract "定理 5.1（定积分换元公式）"
    设 $\varphi$ 在 $[\alpha,\beta]$ 上有连续导数，$\varphi(\alpha)=a$、$\varphi(\beta)=b$ 且 $\varphi([\alpha,\beta])\subset[a,b]$，$f$ 在 $[a,b]$ 上连续，则 $\int_{a}^{b}f(x)\,\mathrm{d}x=\int_{\alpha}^{\beta}f(\varphi(t))\,\varphi'(t)\,\mathrm{d}t$。这里不要求 $\varphi$ 单调，只要求它把端点送到端点。

??? note "推导"
    **要证**：两端积分相等。

    **已知**：定理 4.2；链式法则（若 $F'=f$，则 $\dfrac{\mathrm{d}}{\mathrm{d}t}F(\varphi(t))=f(\varphi(t))\varphi'(t)$）。

    **第一步（认出原函数）**：右端被积函数的原函数是 $F(\varphi(t))$，其中 $F$ 是 $f$ 的任一原函数。

    **第二步（两次用 N–L 公式）**：右端 $=F(\varphi(\beta))-F(\varphi(\alpha))=F(b)-F(a)=$ 左端。

    **结论**：两端相等。 $\square$

由定理 2.2 与 N–L 公式得定积分分部公式 $\int_{a}^{b}u(x)v'(x)\,\mathrm{d}x=\Bigl[u(x)v(x)\Bigr]_{a}^{b}-\int_{a}^{b}u'(x)v(x)\,\mathrm{d}x$（$u,v$ 在 $[a,b]$ 上有连续导数）。另有对称性：$f$ 为奇函数时 $\int_{-a}^{a}f=0$，为偶函数时 $\int_{-a}^{a}f=2\int_{0}^{a}f$；以 $T$ 为周期的函数在任意长为 $T$ 的区间上积分相同。

!!! abstract "定义 5.1（反常积分）"
    若 $f$ 在 $[a,+\infty)$ 上每段可积，定义 $\int_{a}^{+\infty}f(x)\,\mathrm{d}x=\lim_{b\to+\infty}\int_{a}^{b}f(x)\,\mathrm{d}x$；若 $f$ 在 $a$ 的右邻域无界（$a$ 为瑕点），定义 $\int_{a}^{b}f(x)\,\mathrm{d}x=\lim_{\varepsilon\to0^{+}}\int_{a+\varepsilon}^{b}f(x)\,\mathrm{d}x$。极限存在且有限时称积分**收敛**，否则称**发散**；两类可以叠加，也可以借 $x=1/t$ 互相转化。

!!! abstract "定理 5.2（$p$ 积分的收敛性）"
    $\int_{1}^{+\infty}\dfrac{\mathrm{d}x}{x^{p}}$ 当 $p>1$ 收敛、$p\le1$ 发散；$\int_{0}^{1}\dfrac{\mathrm{d}x}{x^{p}}$ 当 $p<1$ 收敛、$p\ge1$ 发散。

??? note "证明"
    **要证**：两个收敛范围。

    **已知**：定义 5.1；$\int x^{-p}\,\mathrm{d}x=\dfrac{x^{1-p}}{1-p}$（$p\ne1$）与 $\ln x$（$p=1$）。

    **第一步（$p\ne1$）**：$\int_{1}^{b}x^{-p}\,\mathrm{d}x=\dfrac{b^{1-p}-1}{1-p}$，$b\to+\infty$ 时极限有限当且仅当 $p>1$；$p<1$ 时 $b^{1-p}\to+\infty$，发散。

    **第二步（$p=1$）**：$\int_{1}^{b}\dfrac{\mathrm{d}x}{x}=\ln b\to+\infty$，发散。

    **第三步（换元到 $[0,1]$）**：令 $x=1/t$，$\int_{0}^{1}x^{-p}\,\mathrm{d}x=\int_{1}^{+\infty}t^{p-2}\,\mathrm{d}t$，由第一步，当且仅当 $2-p>1$ 即 $p<1$ 时收敛。

    **结论**：两条结论都成立。 $\square$

比较判别法（极限形式）：设 $f,g\ge0$ 在 $[a,+\infty)$ 上每段可积，$\lim_{x\to+\infty}\dfrac{f(x)}{g(x)}=L$。若 $0<L<+\infty$，两者同收敛同发散；若 $L=0$ 且 $\int^{+\infty}g$ 收敛，则 $\int^{+\infty}f$ 收敛；若 $L=+\infty$ 且 $\int^{+\infty}g$ 发散，则 $\int^{+\infty}f$ 发散；把 $x\to+\infty$ 换成 $x\to a^{+}$ 即得瑕积分的判别法。判敛就是「和谁比」：标准量尺是 $p$ 积分，遇到 $\ln x$ 这类慢因子只需比较幂次。更系统的判别与计算见[反常积分](../analysis/improper-integrals.md)。

## 6. 几何与物理应用

本节公式都来自同一件事：先把所求量切成微元，写出 $\mathrm{d}A$、$\mathrm{d}V$、$\mathrm{d}s$ 或 $\mathrm{d}W$，再沿一维参数累加；依据是局部用直线或圆替代曲线时，误差是高阶小量。

平面区域面积 $A=\int_{a}^{b}\lvert f(x)-g(x)\rvert\,\mathrm{d}x$，极坐标下 $A=\frac12\int_{\alpha}^{\beta}r^{2}(\theta)\,\mathrm{d}\theta$；体积用截面法 $V=\int_{a}^{b}A(x)\,\mathrm{d}x$，绕 $x$ 轴旋转为 $V=\pi\int_{a}^{b}y^{2}\,\mathrm{d}x$，绕 $y$ 轴用柱壳为 $V=2\pi\int_{a}^{b}x\lvert y\rvert\,\mathrm{d}x$。

!!! abstract "定理 6.1（弧长）"
    设曲线由 $y=y(x)$（$a\le x\le b$）给出且 $y'$ 连续，则 $s=\int_{a}^{b}\sqrt{1+y'^{2}}\,\mathrm{d}x$；参数式 $x=x(t),y=y(t)$ 时为 $s=\int_{\alpha}^{\beta}\sqrt{x'^{2}+y'^{2}}\,\mathrm{d}t$，极坐标 $r=r(\theta)$ 时为 $s=\int_{\alpha}^{\beta}\sqrt{r^{2}+r'^{2}}\,\mathrm{d}\theta$。

??? note "推导"
    **要证**：$\mathrm{d}s=\sqrt{1+y'^{2}}\,\mathrm{d}x$，从而弧长由上述积分给出。

    **已知**：弧长是内接折线长的极限；微分中值定理 $y(x_i)-y(x_{i-1})=y'(\eta_i)\Delta x_i$。

    **第一步（一段折线）**：第 $i$ 段长为 $\sqrt{\Delta x_i^{2}+\Delta y_i^{2}}=\sqrt{1+y'(\eta_i)^{2}}\,\Delta x_i$。

    **第二步（求和取极限）**：$\sum_i\sqrt{1+y'(\eta_i)^{2}}\,\Delta x_i$ 是连续函数 $\sqrt{1+y'^{2}}$ 的 Riemann 和，$\lambda\to0$ 时趋于 $\int_{a}^{b}\sqrt{1+y'^{2}}\,\mathrm{d}x$。

    **结论**：$s=\int_{a}^{b}\sqrt{1+y'^{2}}\,\mathrm{d}x$，对应微元 $\mathrm{d}s=\sqrt{\mathrm{d}x^{2}+\mathrm{d}y^{2}}$。 $\square$

均匀薄片的形心由「矩除以面积」定义：$\bar x=\dfrac{1}{A}\int_{a}^{b}x\lvert f-g\rvert\,\mathrm{d}x$、$\bar y=\dfrac{1}{2A}\int_{a}^{b}[f^{2}-g^{2}]\,\mathrm{d}x$，并有 Pappus 定理 $V=2\pi\bar x\,A$（面积乘形心走过的路程，要求轴不与区域相交）。做功：力沿直线 $W=\int_{a}^{b}F(x)\,\mathrm{d}x$；抽水、打桩先设坐标，再看每一层被抬多高，如 $W=\rho g\int_{0}^{H}A(y)(H-y)\,\mathrm{d}y$。更多几何应用见[定积分的应用](../analysis/integral-applications.md)，物理中的 $p\,\mathrm{d}V$ 型积分见[热力学定律与循环](../../physics/thermal/thermodynamics-laws.md)。

## 例题

!!! example "例 7.1（分部积分）"
    求 $\int x\arctan x\,\mathrm{d}x$。

??? note "解答"
    取 $u=\arctan x$、$\mathrm{d}v=x\,\mathrm{d}x$，则 $\mathrm{d}u=\dfrac{\mathrm{d}x}{1+x^{2}}$、$v=\dfrac{x^{2}}{2}$，由定理 2.2，

    $$\int x\arctan x\,\mathrm{d}x=\frac{x^{2}}{2}\arctan x-\frac12\int\frac{x^{2}}{1+x^{2}}\,\mathrm{d}x.$$

    再拆假分式 $\dfrac{x^{2}}{1+x^{2}}=1-\dfrac{1}{1+x^{2}}$，得 $\int\dfrac{x^{2}}{1+x^{2}}\,\mathrm{d}x=x-\arctan x$。代回得

    $$\int x\arctan x\,\mathrm{d}x=\frac{x^{2}+1}{2}\arctan x-\frac{x}{2}+C.$$

    求导检验：$\dfrac{\mathrm{d}}{\mathrm{d}x}\Bigl[\dfrac{x^{2}+1}{2}\arctan x\Bigr]=x\arctan x+\dfrac12$，再减 $\dfrac12$ 恰为被积函数 $x\arctan x$。

!!! example "例 7.2（反常积分判敛）"
    判断 $\int_{1}^{+\infty}\dfrac{\ln x}{x^{2}}\,\mathrm{d}x$ 的收敛性并求其值；再判断 $\int_{0}^{2}\dfrac{\mathrm{d}x}{x^{2}-1}$ 是否收敛。

??? note "解答"
    **判敛**：取 $g(x)=x^{-3/2}$，则 $\dfrac{f(x)}{g(x)}=\dfrac{\ln x}{x^{1/2}}\to0$（$x\to+\infty$）。由比较判别法与定理 5.2（$p=\frac32>1$ 收敛），原积分收敛。

    **求值**：取 $u=\ln x$、$\mathrm{d}v=x^{-2}\,\mathrm{d}x$，由分部积分得 $\int\dfrac{\ln x}{x^{2}}\,\mathrm{d}x=-\dfrac{\ln x+1}{x}$，故 $\int_{1}^{+\infty}\dfrac{\ln x}{x^{2}}\,\mathrm{d}x=\Bigl[-\dfrac{\ln x+1}{x}\Bigr]_{1}^{+\infty}=1$。

    **第二问**：$x=1$ 是瑕点，须拆成 $\int_{0}^{1}+\int_{1}^{2}$。在 $x\to1$ 时 $\dfrac{1}{x^{2}-1}=\dfrac{1}{(x-1)(x+1)}\sim\dfrac{1}{2(x-1)}$，由定理 5.2 的 $p=1$ 情形，$\int_{0}^{1}\dfrac{\mathrm{d}x}{x-1}$ 发散，故原积分发散；瑕积分一端发散即整体发散。

## 习题

1. 用 Riemann 和求 $\lim_{n\to\infty}\sum_{k=1}^{n}\dfrac{n}{n^{2}+k^{2}}$。
2. 摆线 $x=t-\sin t$、$y=1-\cos t$（$0\le t\le2\pi$）绕 $x$ 轴旋转，求一拱的弧长与旋转体体积。

??? note "习题答案"
    **1.** 把和式写成 Riemann 和：$\sum_{k=1}^{n}\dfrac{n}{n^{2}+k^{2}}=\dfrac1n\sum_{k=1}^{n}\dfrac{1}{1+(k/n)^{2}}\to\int_{0}^{1}\dfrac{\mathrm{d}x}{1+x^{2}}=\dfrac{\pi}{4}$。

    **2.** $x'=1-\cos t$、$y'=\sin t$，$x'^{2}+y'^{2}=4\sin^{2}\frac t2$；在 $[0,2\pi]$ 上 $\sin\frac t2\ge0$，故 $s=\int_{0}^{2\pi}2\sin\frac t2\,\mathrm{d}t=8$。体积 $V=\pi\int_{0}^{2\pi}y^{2}x'\,\mathrm{d}t=\pi\int_{0}^{2\pi}(1-\cos t)^{3}\,\mathrm{d}t=\pi(2\pi+3\pi)=5\pi^{2}$，其中用了 $\int_{0}^{2\pi}\cos t\,\mathrm{d}t=\int_{0}^{2\pi}\cos^{3}t\,\mathrm{d}t=0$ 与 $\int_{0}^{2\pi}\cos^{2}t\,\mathrm{d}t=\pi$。

## 相关页面

- [重积分与场论公式](multiple-integrals.md)：同一套分割求和思想在平面与空间中的版本，含换元的 Jacobi 因子。
- [无穷级数与傅里叶展开](series.md)：逐项积分，以及写不出的原函数如何用级数表示。
- [数值积分与数值微分](../numerical-analysis/numerical-integration.md)：原函数写不出来时，用有限个函数值逼近积分。
- [一阶方程](../ode/ode-first-order.md)：把积分看成解方程，累积量成为待求的函数。
- [微积分](index.md)：本区目录与全部页面的阅读顺序。
