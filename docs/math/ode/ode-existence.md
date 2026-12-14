# 解的存在唯一性

一阶方程、高阶线性方程、方程组三页都默认「初值问题有解」这件事，然后动手去求。可是绝大多数方程写不出闭式解，右端函数往往也只保证连续。本页把存在性本身当作研究对象：先把微分方程改写成等价的积分方程，用 Picard 迭代逼近解，用 Lipschitz 条件换取唯一性；再去掉 Lipschitz 条件，说明存在性仍然成立（Peano 定理）而唯一性会失效；最后回答解能延伸到何处，以及解怎样连续依赖于初值与参数。

!!! tip "前置与后续"
    前置：[一阶方程](ode-first-order.md) 中的积分法与初值问题提法、[线性方程组](ode-systems.md) 中的向量记法，以及[度量空间](../analysis/metric-spaces.md) 中关于紧性与一致收敛的语言。后续：初值连续依赖是[稳定性与相平面](ode-stability.md) 中一切结论的出发点；延伸定理解释了[边值问题](ode-boundary-value.md) 为什么必须引入参数 $\lambda$ 才有解；数值上如何逼近这里的解见[常微分方程数值解](../numerical-analysis/ode.md)。

## 1. 把微分方程改写成积分方程

设 $f(x,y)$ 在矩形闭区域 $D:|x-x_0|\le a,\ |y-y_0|\le b$ 上连续。直接对 $y'=f(x,y)$ 做估计是别扭的：估计只用到积分，却要求解本身可导。把方程从 $x_0$ 到 $x$ 积分一次，问题就变成寻找连续函数 $\varphi$ 使

$$\varphi(x)=y_0+\int_{x_0}^{x}f(s,\varphi(s))\,ds .$$

右端对 $\varphi$ 是良定义的，只要 $\varphi$ 连续。于是原问题等价于积分算子 $T$ 的不动点问题，$T\varphi$ 由上式右端给出。若能证明 $T$ 在某度量下是压缩的，不动点就唯一存在，而且可以从任意初值出发迭代得到——这就是 Picard 迭代的全部想法。积分形式的估计工具是下面这个不等式。

!!! abstract "引理 1.1（Gronwall 不等式）"
    设 $f,g$ 在 $[a,b]$ 上连续，$g(x)\ge 0$，$c$ 为常数。若

    $$f(x)\le c+\int_a^x g(s)f(s)\,ds,\qquad a\le x\le b,$$

    则 $f(x)\le c\,\mathrm{e}^{\int_a^x g(s)\,ds}$。

??? note "证明"
    **要证**：$f(x)\le c\,\mathrm{e}^{\int_a^x g(s)ds}$ 对一切 $x\in[a,b]$ 成立。

    **已知**：$f,g$ 连续，$g\ge0$，且 $f(x)\le c+\Phi(x)$，其中 $\Phi(x)=\int_a^x g(s)f(s)\,ds$。

    **第一步（把积分不等式化成微分不等式）**：$\Phi$ 可导，$\Phi(a)=0$，且 $\Phi'(x)=g(x)f(x)\le g(x)\bigl(c+\Phi(x)\bigr)$。两边乘 $\mathrm{e}^{-\int_a^x g}$ 得

    $$\Bigl(\Phi(x)\,\mathrm{e}^{-\int_a^x g}\Bigr)'\le c\,g(x)\,\mathrm{e}^{-\int_a^x g}.$$

    **第二步（从 $a$ 到 $x$ 积分）**：左端积分为 $\Phi(x)\mathrm{e}^{-\int_a^x g}$，右端积分为 $c\bigl(\mathrm{e}^{\int_a^x g}-1\bigr)$，故 $\Phi(x)\le c\bigl(\mathrm{e}^{\int_a^x g}-1\bigr)$。

    **结论**：$f(x)\le c+\Phi(x)\le c\,\mathrm{e}^{\int_a^x g(s)ds}$。特别地取 $c=0$ 得 $f\equiv 0$，这是后面证明唯一性的钥匙。 $\square$

## 2. Lipschitz 条件

压缩性来自右端关于 $y$ 变化得不快。定量刻画这一点需要一个比连续性更强的假设：$f$ 关于 $y$ 的变化率有界。

!!! abstract "定义 2.1（对 $y$ 的 Lipschitz 条件）"
    设 $f(x,y)$ 在区域 $G$ 上有定义。若存在常数 $L>0$，使对任意 $(x,y_1),(x,y_2)\in G$ 都有

    $$|f(x,y_1)-f(x,y_2)|\le L|y_1-y_2|,$$

    则称 $f$ 在 $G$ 上对 $y$ 满足 **Lipschitz 条件**，$L$ 称为 Lipschitz 常数。

可微时 $L$ 就是偏导数的上界，不可微时也常能直接验证：$f(x,y)=|y|$ 在 $y=0$ 处不可微，却仍满足 Lipschitz 条件（$L=1$）；$f(x,y)=y^{2/3}$ 在 $y=0$ 处不满足，这正是例 7.1 中唯一性失效的原因。

!!! abstract "命题 2.1（连续偏导数给出 Lipschitz 常数）"
    设 $f$ 在闭矩形 $D$ 上对 $y$ 有连续偏导数，则 $f$ 在 $D$ 上对 $y$ 满足 Lipschitz 条件，可取

    $$L=\max_{(x,y)\in D}\Bigl|\frac{\partial f}{\partial y}(x,y)\Bigr| .$$

??? note "证明"
    **要证**：存在常数 $L$ 使 $|f(x,y_1)-f(x,y_2)|\le L|y_1-y_2|$。

    **已知**：$\partial f/\partial y$ 在紧集 $D$ 上连续，故其模取到最大值 $L$；$D$ 关于 $y$ 是凸的（矩形）。

    **第一步（用中值公式把差写成积分）**：固定 $x$，令 $g(t)=f(x,y_2+t(y_1-y_2))$，$t\in[0,1]$。则

    $$f(x,y_1)-f(x,y_2)=g(1)-g(0)=\int_0^1\frac{\partial f}{\partial y}\bigl(x,y_2+t(y_1-y_2)\bigr)\,dt\cdot(y_1-y_2).$$

    **第二步（估计）**：因 $(x,y_2+t(y_1-y_2))\in D$，被积函数的模不超过 $L$，故差的模不超过 $L|y_1-y_2|$。

    **结论**：$L=\max_D|\partial f/\partial y|$ 就是所求的 Lipschitz 常数。 $\square$

## 3. Picard 定理

有了 Lipschitz 条件，积分算子 $T$ 在其定义域上把两点的距离按 $L|x-x_0|$ 缩小，只要区间足够短就成了压缩映射。这就同时给出了唯一性和构造性的求法。

!!! abstract "定理 3.1（Picard 存在唯一性定理）"
    设 $f(x,y)$ 在闭矩形 $D:|x-x_0|\le a,\ |y-y_0|\le b$ 上连续，并对 $y$ 满足 Lipschitz 条件（常数 $L$）。记 $M=\max_D|f|$，$h=\min\{a,\,b/M\}$。则初值问题

    $$y'=f(x,y),\qquad y(x_0)=y_0$$

    在区间 $|x-x_0|\le h$ 上有且只有一个解。

??? note "证明"
    **要证**：积分方程 $y(x)=y_0+\int_{x_0}^{x}f(s,y(s))ds$ 在 $|x-x_0|\le h$ 上恰有一个连续解。

    **已知**：$f$ 在 $D$ 上连续，$|f|\le M$，$|f(x,y_1)-f(x,y_2)|\le L|y_1-y_2|$；$Lh$ 不要求小于 $1$，定理的结论靠逐次逼近的级数得到。

    **第一步（构造 Picard 序列）**：令 $y_0(x)\equiv y_0$，

    $$y_n(x)=y_0+\int_{x_0}^{x}f\bigl(s,y_{n-1}(s)\bigr)\,ds,\qquad |x-x_0|\le h .$$

    由归纳法，$|y_n(x)-y_0|\le M|x-x_0|\le Mh\le b$，故每个 $y_n$ 都在 $D$ 的定义范围内，序列有定义且连续。

    **第二步（相邻两项的差被阶乘控制）**：归纳可得

    $$|y_n(x)-y_{n-1}(x)|\le\frac{ML^{n-1}}{n!}|x-x_0|^{n}\le\frac{ML^{n-1}h^{n}}{n!}.$$

    数值级数 $\sum_n ML^{n-1}h^n/n!$ 收敛（其和为 $\frac{M}{L}(\mathrm{e}^{Lh}-1)$），由 Weierstrass 判别法，$y_n=y_0+\sum_{k=1}^{n}(y_k-y_{k-1})$ 在 $|x-x_0|\le h$ 上一致收敛到某连续函数 $\varphi$。

    **第三步（极限满足积分方程）**：$f$ 在紧集 $D$ 上一致连续，$y_n\to\varphi$ 一致，故 $f(s,y_{n-1}(s))\to f(s,\varphi(s))$ 一致，可在积分号下取极限，得 $\varphi(x)=y_0+\int_{x_0}^{x}f(s,\varphi(s))ds$。

    **第四步（唯一性）**：设 $\varphi,\psi$ 都是解。令 $F(x)=|\varphi(x)-\psi(x)|$，则

    $$F(x)\le L\Bigl|\int_{x_0}^{x}F(s)\,ds\Bigr|.$$

    对右侧（例如 $x\ge x_0$）用引理 1.1，取 $c=0$、$g\equiv L$，得 $F\equiv 0$，即 $\varphi\equiv\psi$。

    **结论**：解在 $|x-x_0|\le h$ 上存在且唯一；$h=\min\{a,b/M\}$ 只依赖矩形的尺寸与 $f$ 在 $D$ 上的界，与迭代过程无关。 $\square$

迭代不仅给出存在性，还给出收敛速度：第 $n$ 次迭代的误差像 $1/(n+1)!$ 一样掉下去。

!!! abstract "命题 3.1（Picard 序列的误差估计）"
    在定理 3.1 的条件下，设 $\varphi$ 是解，则对 $|x-x_0|\le h$ 有

    $$|y_n(x)-\varphi(x)|\le\frac{ML^{n}}{(n+1)!}|x-x_0|^{n+1}.$$

??? note "证明"
    **要证**：上述估计对一切 $n\ge0$ 成立。

    **已知**：$|y_0(x)-\varphi(x)|\le M|x-x_0|$（因 $y_0\equiv y_0$ 而 $\varphi$ 满足积分方程）；$f$ 对 $y$ 满足 Lipschitz 条件。

    **第一步（$n=0$ 的情形）**：$|y_0-\varphi|=\bigl|\int_{x_0}^x f(s,\varphi(s))ds\bigr|\le M|x-x_0|$，正是 $n=0$ 的估计。

    **第二步（归纳步）**：设估计对 $n=m$ 成立，则

    $$|y_{m+1}(x)-\varphi(x)|\le L\Bigl|\int_{x_0}^{x}|y_m(s)-\varphi(s)|\,ds\Bigr|\le\frac{ML^{m}}{(m+1)!}\Bigl|\int_{x_0}^{x}|s-x_0|^{m+1}ds\Bigr|,$$

    右端等于 $\dfrac{ML^{m+1}}{(m+2)!}|x-x_0|^{m+2}$。

    **结论**：由归纳法，估计对所有 $n$ 成立；$|x-x_0|\le h$ 时误差不超过 $\frac{M}{L}\frac{(Lh)^{n+1}}{(n+1)!}$。 $\square$

## 4. 唯一性失效与 Peano 存在定理

Lipschitz 条件只是充分条件。$f(x,y)=y^{2/3}$ 在 $y=0$ 处不满足它，初值问题 $y'=y^{2/3}$、$y(0)=0$ 就确实有两个解（例 7.1）。要更精确地刻画「多慢才仍然唯一」，把 Lipschitz 的线性增长换成可积性条件。

!!! abstract "定义 4.1（Osgood 条件）"
    设 $f(x,y)$ 在区域 $G$ 内连续。若对任意 $(x,y_1),(x,y_2)\in G$ 有

    $$|f(x,y_1)-f(x,y_2)|\le F\bigl(|y_1-y_2|\bigr),$$

    其中 $F(r)>0$ 在 $r>0$ 上连续，且对任意 $\delta>0$ 有 $\int_0^{\delta}\dfrac{dr}{F(r)}=+\infty$，则称 $f$ 对 $y$ 满足 **Osgood 条件**。

取 $F(r)=Lr$ 可见 Lipschitz 条件是 Osgood 条件的特例（此时 $\int_0^\delta dr/r=+\infty$ 依然成立）。$F$ 增长得比线性更快也常常满足条件，$F(r)=r|\ln r|$ 就是一例。

!!! abstract "定理 4.1（Osgood 唯一性定理）"
    设 $f(x,y)$ 在闭矩形 $D$ 内对 $y$ 满足 Osgood 条件，则对任意 $(x_0,y_0)\in D$，初值问题 $y'=f(x,y)$、$y(x_0)=y_0$ 的解是唯一的。

??? note "证明"
    **要证**：若 $\varphi_1,\varphi_2$ 都满足同一初值，则 $\varphi_1\equiv\varphi_2$。

    **已知**：$f$ 在 $D$ 内对 $y$ 满足 Osgood 条件；两解的存在性已由后面的定理 4.2 保证。

    **第一步（反设并取最后一个重合点）**：设存在 $x_1>x_0$ 使 $\varphi_1(x_1)>\varphi_2(x_1)$，令 $\bar x$ 为 $[x_0,x_1]$ 上使两解相等的最大点，则 $r(x)=\varphi_1(x)-\varphi_2(x)$ 在 $(\bar x,x_1]$ 上为正，且 $r(\bar x)=0$。

    **第二步（用 Osgood 条件估计增长率）**：

    $$r'(x)\le|f(x,\varphi_1(x))-f(x,\varphi_2(x))|\le F\bigl(r(x)\bigr).$$

    在 $(\bar x,x_1]$ 上除以后积分，得

    $$\int_{r(\bar x+\varepsilon)}^{r(x_1)}\frac{dr}{F(r)}\le x_1-\bar x-\varepsilon .$$

    **第三步（导出矛盾）**：令 $\varepsilon\to0^+$，左端趋于 $+\infty$（这正是 Osgood 条件中的发散性），右端却有界，矛盾。

    **结论**：$\varphi_1\equiv\varphi_2$，唯一性成立。 $\square$

丢掉 Lipschitz 条件只丢掉唯一性，存在性还在。

!!! abstract "定理 4.2（Peano 存在定理）"
    设 $f(x,y)$ 在闭矩形 $D:|x-x_0|\le a,\ |y-y_0|\le b$ 上连续，$M=\max_D|f|$，$h=\min\{a,b/M\}$。则初值问题 $y'=f(x,y)$、$y(x_0)=y_0$ 在 $|x-x_0|\le h$ 上至少有一个解。

证明思路是把 Picard 迭代换成 Euler 折线：将 $[x_0,x_0+h]$ 等分成 $n$ 份，从 $(x_0,y_0)$ 出发，在每一小段取斜率 $f(x_k,y_k)$ 画出线段，得到一条折线 $y=\varphi_n(x)$。折线族一致有界（$|\varphi_n-y_0|\le b$）且等度连续（$|\varphi_n(x)-\varphi_n(x')|\le M|x-x'|$），由 Ascoli–Arzelà 引理存在一致收敛子列，其极限满足积分方程，即为所求的解。两种情形都只用到 $f$ 连续，差别在于 Lipschitz 条件让极限唯一。

## 5. 解的延拓与最大存在区间

定理 3.1 与定理 4.2 给出的 $h=\min\{a,b/M}$ 往往远小于 $f$ 的定义域。把局部的解一段段接起来，可以得到最大的存在区间，但能否无限延伸取决于解曲线的走向。

!!! abstract "定理 5.1（解的延伸定理）"
    设 $f(x,y)$ 在区域（开集）$G$ 内连续，$(x_0,y_0)\in G$，$\Gamma$ 是初值问题的一条解曲线。则 $\Gamma$ 可以延伸至 $G$ 的边界：对 $G$ 内任一有界闭区域 $G_1$ 且 $(x_0,y_0)\in G_1$，$\Gamma$ 可延伸到 $G\setminus G_1$。

??? note "证明"
    **要证**：对任意有界闭的 $G_1\subset G$，解曲线 $\Gamma$ 能沿 $x$ 增加的方向走到 $G\setminus G_1$ 中。

    **已知**：$G$ 是开集，$G_1\subset G$ 有界闭；$f$ 在 $G$ 上连续。

    **第一步（在 $G_1$ 的邻域上控制 $f$）**：由 $G_1$ 紧且 $G$ 开，存在 $\delta_0>0$ 使 $G_1$ 的 $\delta_0$ 邻域含于 $G$；令 $M=\max_{G_1}|f|+1<\infty$。

    **第二步（一步走多远）**：在矩形 $|x-a|\le\delta_0$、$|y-b|\le\delta_0$（$(a,b)\in G_1$）上用定理 4.2，可把解向右侧延伸一步，步长 $\bar\delta=\delta_0/M<\delta_0$。

    **第三步（无限次接续）**：由归纳法，只要 $(x_0+n\bar\delta,\ \varphi(x_0+n\bar\delta))\in G_1$，解就能延伸到 $[x_0,x_0+(n+1)\bar\delta]$。因 $n\bar\delta\to+\infty$ 而 $G_1$ 有界，必存在 $n$ 使该点落在 $G\setminus G_1$ 中。

    **结论**：解曲线一定穿出 $G_1$，即延伸到 $G$ 的边界。 $\square$

!!! abstract "推论 5.1（局部 Lipschitz 情形的整体结论）"
    设 $f$ 在区域 $G$ 上连续、对 $y$ 满足局部 Lipschitz 条件（每点有邻域使 Lipschitz 条件成立），则对任一点 $(x_0,y_0)\in G$，存在唯一的过该点的积分曲线，且它可延伸至 $G$ 的边界。

延伸定理不保证存在区间是整条实轴。$y'=1+y^2$、$y(0)=0$ 的解是 $y=\tan x$，它只在 $(-\pi/2,\pi/2)$ 上有定义：右端在整个平面上光滑，解却在有限时刻趋向无穷。$y'=x^2+y^2$ 的每个解都是这样（例 7.2）；而 $y'=(x^2+y^2+1)\sin\pi y$ 的解被两条常值解 $y=n$ 夹住，存在区间就是 $(-\infty,+\infty)$。所以解的存在区间由右端函数的具体形式决定，最大存在区间 $J$ 的端点只可能出现两种情形：解在端点处无界，或解曲线趋向 $G$ 的边界。

## 6. 对初值与参数的连续依赖

初值总带测量误差。若初值变化很小时解也变化很小，模型才有预测价值。在有限时间区间上这是成立的。

!!! abstract "定理 6.1（解对初值与参数的连续依赖）"
    设 $f(x,y,\lambda)$ 在闭区域 $G:|x|\le a,\ |y|\le b,\ |\lambda|\le c$ 上连续，并对 $y$ 满足 Lipschitz 条件（常数 $L$）。令 $M=\max_G|f|$，$h=\min\{a,b/M\}$。则初值问题 $y'=f(x,y,\lambda)$、$y(0)=0$ 的解 $y=\varphi(x,\lambda)$ 在 $D:|x|\le h,\ |\lambda|\le c$ 上连续。

证明与定理 3.1 平行：对每个固定 $\lambda$ 构造 Picard 序列 $\varphi_k(x,\lambda)$，它们关于 $(x,\lambda)$ 连续，且由命题 3.1 的估计关于 $(x,\lambda)\in D$ 一致收敛，故极限函数连续。也就是说，解关于参数的一致收敛性把连续依赖一并给了出来。对初值的依赖可以化为对参数的依赖：作变换 $t=x-x_0$、$u=y-y_0$，初值 $(x_0,y_0)$ 就变成方程中的参数。

Lipschitz 条件在这里同样不是必需的，只要解存在且唯一即可。下面的估计给出误差被放大的速度，它的证明只用 Gronwall 不等式。

!!! abstract "命题 6.1（初值误差的 Gronwall 估计）"
    设 $f$ 在 $D$ 上连续且对 $y$ 满足 Lipschitz 条件（常数 $L$），$\varphi(x;\eta)$ 表示满足 $\varphi(x_0)=\eta$ 的解。只要两条解都在 $[x_0,x_0+h]$ 上有定义，就有

    $$|\varphi(x;\eta)-\varphi(x;\eta_0)|\le|\eta-\eta_0|\,\mathrm{e}^{L|x-x_0|}.$$

??? note "证明"
    **要证**：两条解之差被初值之差乘指数因子控制。

    **已知**：$\varphi(x;\eta)=\eta+\int_{x_0}^{x}f(s,\varphi(s;\eta))ds$，且 $f$ 对 $y$ 满足 Lipschitz 条件。

    **第一步（差值满足积分不等式）**：令 $F(x)=|\varphi(x;\eta)-\varphi(x;\eta_0)|$，两式相减得

    $$F(x)\le|\eta-\eta_0|+L\Bigl|\int_{x_0}^{x}F(s)\,ds\Bigr| .$$

    **第二步（用引理 1.1）**：在 $x\ge x_0$ 上取 $c=|\eta-\eta_0|$、$g\equiv L$，得 $F(x)\le|\eta-\eta_0|\mathrm{e}^{L(x-x_0)}$；$x\le x_0$ 时把区间反向重做一次。

    **结论**：误差按 $\mathrm{e}^{L|x-x_0|}$ 放大，$L$ 越大放大越快。 $\square$

估计里的 $\mathrm{e}^{L|x-x_0|}$ 只对有限区间有用。把区间放到 $(-\infty,+\infty)$，连续依赖就失效：$x'=x$ 的两条解 $\mathrm{e}^t$ 与 $(1+\delta)\mathrm{e}^t$ 的初值只差 $\delta$，距离却按 $\delta\mathrm{e}^t$ 增长，对任何固定 $\varepsilon$ 都无法在整条实轴上保持在 $\varepsilon$ 以内。要把这种失效说清楚，就需要[稳定性与相平面](ode-stability.md) 中关于 Lyapunov 稳定性的讨论。

## 例题

!!! example "例 7.1（去掉 Lipschitz 条件后唯一性失效）"
    讨论初值问题 $y'=y^{2/3}$、$y(0)=0$ 的解的个数。

??? note "解答"
    直接验证知 $y_1(x)\equiv0$ 是解。又因当 $x\ge0$ 时 $(x/3)^3$ 满足

    $$\Bigl(\Bigl(\frac{x}{3}\Bigr)^3\Bigr)'=\frac{x^2}{3}=\Bigl(\Bigl(\frac{x}{3}\Bigr)^3\Bigr)^{2/3},$$

    令 $y_2(x)=0$（$x\le0$）、$y_2(x)=(x/3)^3$（$x\ge0$），则 $y_2$ 在 $x=0$ 处可导且 $y_2'(0)=0=y_2(0)^{2/3}$，故 $y_2$ 也是解，与 $y_1$ 不同。

    再看 Lipschitz 条件：取 $y_1=0$、$y_2=t>0$，则 $|f(0,t)-f(0,0)|/t=t^{-1/3}\to+\infty$（$t\to0^+$），故不存在常数 $L$ 使条件成立，定理 3.1 不适用。若改用 Osgood 条件，取 $F(r)=r^{2/3}$，有 $\int_0^\delta r^{-2/3}dr=3\delta^{1/3}<\infty$，条件仍不满足，唯一性确实可以不成立。

!!! example "例 7.2（解在有限时刻爆破）"
    证明 $y'=x^2+y^2$ 的每个解的存在区间都是有界的。

??? note "解答"
    设 $y=\varphi(x)$ 是过 $(x_0,y_0)$ 的解，在 $[x_0,\beta)$ 上存在，且 $\beta>0$、$x_0<\beta$；取 $x_1>0$ 使 $x_0<x_1<\beta$，则当 $x_1<x<\beta$ 时 $\varphi'(x)=x^2+\varphi^2(x)\ge x_1^2+\varphi^2(x)$，于是

    $$\frac{\varphi'(x)}{x_1^2+\varphi^2(x)}\ge1 .$$

    从 $x_1$ 积分到 $x$，得

    $$\frac1{x_1}\Bigl(\arctan\frac{\varphi(x)}{x_1}-\arctan\frac{\varphi(x_1)}{x_1}\Bigr)\ge x-x_1 .$$

    因 $|\arctan t|<\pi/2$，左端小于 $\pi/x_1$，故 $x<x_1+\pi/x_1$ 对一切 $x<\beta$ 成立，从而 $\beta\le x_1+\pi/x_1<+\infty$。向左侧同理可得 $\alpha>-\infty$。所以每个解的最大存在区间都是有界的，右端虽然在整个平面上有定义，解也只能活有限时间。

!!! example "例 7.3（线性单摆：对初值与参数的连续依赖）"
    讨论 $x''+\omega^2x=0$（参数 $\omega>0$）满足 $x(t_0)=x_0$、$x'(t_0)=x_0'$ 的解对 $(x_0,x_0',\omega)$ 的依赖。

??? note "解答"
    解是 $x=x_0\cos\omega(t-t_0)+\dfrac{x_0'}{\omega}\sin\omega(t-t_0)$，它关于 $(x_0,x_0',\omega)$ 连续可微，故解对初值与参数连续依赖。定量地，在任意固定区间 $|t-t_0|\le T$ 上有

    $$|x(t)|\le|x_0|+\frac{|x_0'|}{\omega},\qquad \bigl|\Delta x(t)\bigr|\le|\Delta x_0|+\frac{|\Delta x_0'|}{\omega},$$

    误差的量级由 $|x_0'|T$ 控制，与 $\omega$ 无关；而 $\omega$ 的误差只通过 $\cos\omega T$、$\sin\omega T/\omega$ 进入，在 $\omega$ 有正下界时也是一致小的。这正是命题 6.1 的具体形态，也是「测量有小误差时，预测的运动与真实运动相差很小」的数学表达。

## 习题

1. 求初值问题 $y'=x+y+1$、$y(0)=0$ 的 Picard 序列 $y_0,y_1,y_2,y_3$，并由此取极限求出解。
2. 设 $\varphi,\psi,\chi$ 在 $[a,b]$ 上连续，$\chi(t)\ge0$，且 $\varphi(t)\le\psi(t)+\int_a^t\chi(s)\varphi(s)ds$。证明

    $$\varphi(t)\le\psi(t)+\int_a^t\chi(s)\psi(s)\,\mathrm{e}^{\int_s^t\chi(r)dr}\,ds .$$

3. 证明：若函数序列在有界区间 $I$ 上一致有界且等度连续，则它在 $I$ 上至少有一个一致收敛的子序列。这个结论在无限区间上成立吗？

??? note "习题答案"
    **1.** $y_0\equiv0$，$y_1=x+\dfrac{x^2}{2}$，$y_2=x+x^2+\dfrac{x^3}{6}$，$y_3=x+x^2+\dfrac{x^3}{3}+\dfrac{x^4}{24}$。逐次积分可见 $y_n$ 的前 $n+1$ 项系数与 $2\mathrm{e}^x-x-2$ 的 Taylor 系数一致，故极限为 $y=2\mathrm{e}^x-x-2$；代回验证：$y'=2\mathrm{e}^x-1$ 而 $x+y+1=x+2\mathrm{e}^x-x-2+1=2\mathrm{e}^x-1$，且 $y(0)=0$。

    **2.** 令 $\Phi(t)=\int_a^t\chi(s)\varphi(s)ds$，则 $\Phi'=\chi\varphi\le\chi(\psi+\Phi)$，即 $(\Phi\mathrm{e}^{-\int_a^t\chi})'\le\chi\psi\mathrm{e}^{-\int_a^t\chi}$。从 $a$ 积分到 $t$ 得 $\Phi(t)\le\int_a^t\chi(s)\psi(s)\mathrm{e}^{\int_s^t\chi(r)dr}ds$，再由 $\varphi\le\psi+\Phi$ 即得结论。取 $\psi\equiv c$ 退化为引理 1.1。

    **3.** 有界区间上成立，这就是 Ascoli–Arzelà 引理：等度连续给出一致连续，紧区间可被有限个 $\delta$ 邻域覆盖，再用对角线法取子列。无限区间上不成立：$f_n(x)=\sin(x/n)$ 在 $[0,+\infty)$ 上一致有界且等度连续（$|f_n|\le1$，$|f_n'|\le1/n\le1$），任何子列都逐点趋于 $0$，但 $\sup_{x\ge0}|\sin(x/n)|=1$，故不存在的子列在 $[0,+\infty)$ 上一致收敛。

## 相关页面

- [一阶方程](ode-first-order.md)：初等积分法给出闭式解，本页则回答解在什么条件下存在、唯一、能延伸多远。
- [线性方程组](ode-systems.md)：线性方程组用矩阵指数直接写出解，这正是不需要存在性定理的情形；其叠加原理依赖本页的唯一性。
- [稳定性与相平面](ode-stability.md)：把初值连续依赖放到无穷区间上考察，就得到 Lyapunov 稳定性。
- [边值问题](ode-boundary-value.md)：两端条件取代初值条件后，可解性变成关于参数的特征值问题。
- [常微分方程数值解](../numerical-analysis/ode.md)：Picard 序列与 Euler 折线的构造直接对应数值格式的收敛性分析。
- [度量空间](../analysis/metric-spaces.md)：压缩映射原理与 Ascoli–Arzelà 引理是存在性定理的两块基石。
