# 解的存在唯一性

一阶方程、高阶线性方程与方程组都默认「初值问题有解」，然后动手去求；但多数方程写不出闭式解，右端也往往只保证连续。本页把存在性本身当作研究对象：先把微分方程改写成等价的积分方程，用 Picard 迭代逼近解、用 Lipschitz 条件换取唯一性，再确定唯一性的边界与解的延伸范围，最后讨论解对初值与参数的连续依赖。结论是局部存在只依赖连续性，局部唯一性依赖更强的 Lipschitz 或 Osgood 条件，整体存在区间由右端函数与区域的走向决定。

!!! tip "前置与后续"
    前置：[一阶方程](ode-first-order.md) 的初值问题提法与[度量空间上的连续函数](../analysis/metric-spaces.md) 中的压缩映射、Ascoli–Arzelà 引理。后续：[稳定性与相平面](ode-stability.md) 把初值连续依赖放到无穷区间，[常微分方程数值解](../numerical-analysis/ode.md) 用 Euler 折线与 Picard 迭代构造数值格式；本区目录是[常微分方程](index.md)。

## 1. 把微分方程改写成积分方程

设 $f(x,y)$ 在闭矩形 $D:|x-x_0|\le a$、$|y-y_0|\le b$ 上连续。直接对 $y'=f(x,y)$ 作估计不方便：估计只用到积分，却要求解本身可导。把方程从 $x_0$ 到 $x$ 积分一次，问题就变成寻找连续函数 $\varphi$ 使

$$\varphi(x)=y_0+\int_{x_0}^{x} f(s,\varphi(s))\,\mathrm{d}s .$$

右端对连续函数 $\varphi$ 有定义。于是原问题等价于积分算子 $T$ 的不动点问题，$(T\varphi)(x)$ 即上式右端；若 $T$ 在某个度量下是压缩映射，不动点就唯一存在，并可从任意初值迭代得到——这就是 Picard 迭代的想法。积分形式下的估计工具是下面的不等式。

!!! abstract "引理 1.1（Gronwall 不等式）"
    设 $f,g$ 在 $[a,b]$ 上连续，$g(x)\ge0$，$c$ 为常数。若对 $a\le x\le b$ 有

    $$f(x)\le c+\int_a^x g(s)f(s)\,\mathrm{d}s,$$

    则 $f(x)\le c\,\mathrm{e}^{\int_a^x g(s)\,\mathrm{d}s}$。

??? note "证明"
    **要证**：$f(x)\le c\,\mathrm{e}^{\int_a^x g(s)\,\mathrm{d}s}$ 对一切 $x\in[a,b]$ 成立。

    **已知**：$f,g$ 连续，$g\ge0$，$f(x)\le c+\Phi(x)$，其中 $\Phi(x)=\int_a^x g(s)f(s)\,\mathrm{d}s$。

    **第一步（化为微分不等式）**：$\Phi$ 可导，$\Phi(a)=0$，且 $\Phi'(x)=g(x)f(x)\le g(x)(c+\Phi(x))$。乘 $\mathrm{e}^{-\int_a^x g}$ 得

    $$\bigl(\Phi(x)\mathrm{e}^{-\int_a^x g}\bigr)'\le c\,g(x)\mathrm{e}^{-\int_a^x g}.$$

    **第二步（积分求解）**：从 $a$ 积到 $x$，左端为 $\Phi(x)\mathrm{e}^{-\int_a^x g}$，右端为 $c(\mathrm{e}^{\int_a^x g}-1)$，故 $\Phi(x)\le c(\mathrm{e}^{\int_a^x g}-1)$。

    **结论**：$f(x)\le c+\Phi(x)\le c\,\mathrm{e}^{\int_a^x g(s)\,\mathrm{d}s}$。特别地 $c=0$ 时 $f\equiv0$，这是后面证明唯一性的钥匙。$\square$

## 2. Lipschitz 条件

压缩性来自右端关于 $y$ 变化得不快；连续还不足以保证这一点，需要一个更强的定量假设。

!!! abstract "定义 2.1（Lipschitz 条件）"
    设 $f(x,y)$ 在区域 $G$ 上有定义。若存在常数 $L>0$，使对任意 $(x,y_1),(x,y_2)\in G$ 都有

    $$|f(x,y_1)-f(x,y_2)|\le L|y_1-y_2|,$$

    则称 $f$ 在 $G$ 上对 $y$ 满足 **Lipschitz 条件**（Lipschitz condition），$L$ 称为 Lipschitz 常数。

可微时 $L$ 可取偏导数的上界；不可微时也常能直接验证：$f(x,y)=|y|$ 在 $y=0$ 处不可微，却满足 Lipschitz 条件（$L=1$）；$f(x,y)=y^{2/3}$ 在 $y=0$ 处不满足。

!!! abstract "命题 2.1（连续偏导数给出 Lipschitz 常数）"
    设 $f$ 在闭矩形 $D$ 上对 $y$ 有连续偏导数，则 $f$ 在 $D$ 上对 $y$ 满足 Lipschitz 条件，可取

    $$L=\max_{(x,y)\in D}\Bigl|\frac{\partial f}{\partial y}(x,y)\Bigr| .$$

??? note "证明"
    **要证**：上述 $L$ 使 $|f(x,y_1)-f(x,y_2)|\le L|y_1-y_2|$ 对一切 $(x,y_1),(x,y_2)\in D$ 成立。

    **已知**：$\partial f/\partial y$ 在紧集 $D$ 上连续，故其模取到最大值 $L$；固定 $x$ 时 $D$ 在 $y$ 方向是区间。

    **第一步（把差写成积分）**：令 $g(t)=f(x,y_2+t(y_1-y_2))$，$t\in[0,1]$，则

    $$f(x,y_1)-f(x,y_2)=\int_0^1\frac{\partial f}{\partial y}\bigl(x,y_2+t(y_1-y_2)\bigr)\,\mathrm{d}t\cdot(y_1-y_2).$$

    **第二步（估计）**：因 $(x,y_2+t(y_1-y_2))\in D$，被积函数的模不超过 $L$，故差不超过 $L|y_1-y_2|$。

    **结论**：$L=\max_D|\partial f/\partial y|$ 就是所求的 Lipschitz 常数。$\square$

## 3. Picard 定理

有了 Lipschitz 条件，积分算子 $T$ 在足够短的区间上成为压缩映射，于是既得唯一性，也得到可计算的逼近序列。

!!! abstract "定理 3.1（Picard 存在唯一性定理）"
    设 $f(x,y)$ 在闭矩形 $D:|x-x_0|\le a$、$|y-y_0|\le b$ 上连续，并对 $y$ 满足 Lipschitz 条件（常数 $L$）。记 $M=\max_D|f|$，$h=\min\{a,\,b/M\}$。则初值问题

    $$y'=f(x,y),\qquad y(x_0)=y_0$$

    在区间 $|x-x_0|\le h$ 上有且只有一个解。

??? note "证明"
    **要证**：积分方程 $y(x)=y_0+\int_{x_0}^{x} f(s,y(s))\,\mathrm{d}s$ 在 $|x-x_0|\le h$ 上恰有一个连续解。

    **已知**：$f$ 在 $D$ 上连续，$|f|\le M$，$|f(x,y_1)-f(x,y_2)|\le L|y_1-y_2|$；不需要假设 $Lh<1$。

    **第一步（构造 Picard 序列）**：令 $y_0(x)\equiv y_0$，

    $$y_n(x)=y_0+\int_{x_0}^{x} f\bigl(s,y_{n-1}(s)\bigr)\,\mathrm{d}s,\qquad |x-x_0|\le h .$$

    归纳可得 $|y_n(x)-y_0|\le M|x-x_0|\le Mh\le b$，故每个 $y_n$ 的定义不越出 $D$，且 $y_n$ 连续。

    **第二步（相邻项之差被阶乘控制）**：归纳可得

    $$|y_n(x)-y_{n-1}(x)|\le\frac{ML^{n-1}}{n!}|x-x_0|^n\le\frac{ML^{n-1}h^n}{n!}.$$

    数值级数 $\sum_{n\ge1}ML^{n-1}h^n/n!$ 收敛，故由 Weierstrass 判别法，$y_n=y_0+\sum_{k=1}^{n}(y_k-y_{k-1})$ 在 $|x-x_0|\le h$ 上一致收敛到某连续函数 $\varphi$。

    **第三步（极限满足积分方程）**：$f$ 在紧集 $D$ 上一致连续，$y_n\to\varphi$ 一致，故 $f(s,y_{n-1}(s))\to f(s,\varphi(s))$ 一致，可在积分号下取极限，得 $\varphi(x)=y_0+\int_{x_0}^{x} f(s,\varphi(s))\,\mathrm{d}s$。

    **第四步（唯一性）**：设 $\varphi,\psi$ 都是解，令 $F(x)=|\varphi(x)-\psi(x)|$，则

    $$F(x)\le L\Bigl|\int_{x_0}^{x} F(s)\,\mathrm{d}s\Bigr|.$$

    在 $x\ge x_0$ 上对引理 1.1 取 $c=0$、$g\equiv L$，得 $F\equiv0$；$x\le x_0$ 时把区间反向重做一次，同样得 $F\equiv0$，故 $\varphi\equiv\psi$。

    **结论**：解在 $|x-x_0|\le h$ 上存在且唯一；$h=\min\{a,b/M\}$ 只取决于矩形尺寸与 $f$ 在 $D$ 上的界。$\square$

对线性方程组不必使用本定理：矩阵指数直接给出解（见[线性方程组](ode-systems.md)），其叠加原理依赖解的唯一性。

## 4. 唯一性失效与 Peano 存在定理

Lipschitz 条件只是唯一性的充分条件。去掉它后唯一性可能失效，但存在性仍然成立。本节先证明仅用连续性的 Peano 存在定理，再把 Lipschitz 换成更弱的可积性条件。

!!! abstract "定理 4.1（Peano 存在定理）"
    设 $f(x,y)$ 在闭矩形 $D:|x-x_0|\le a$、$|y-y_0|\le b$ 上连续，$M=\max_D|f|$，$h=\min\{a,b/M\}$。则初值问题 $y'=f(x,y)$、$y(x_0)=y_0$ 在 $|x-x_0|\le h$ 上至少有一个解。

??? note "证明"
    **要证**：积分方程 $\varphi(x)=y_0+\int_{x_0}^{x} f(s,\varphi(s))\,\mathrm{d}s$ 在 $|x-x_0|\le h$ 上有连续解。

    **已知**：$f$ 在紧集 $D$ 上连续且 $|f|\le M$；Ascoli–Arzelà 引理（见前置页）。

    **第一步（构造 Euler 折线）**：把 $[x_0,x_0+h]$ 等分为 $n$ 份，记 $x_k=x_0+kh/n$，从 $y_0$ 出发按斜率 $f(x_k,y_k)$ 递推 $y_{k+1}=y_k+(h/n)f(x_k,y_k)$，并在每段 $[x_k,x_{k+1}]$ 上以该斜率作线段，得折线 $\varphi_n$；$x<x_0$ 时反向同理。

    **第二步（一致有界与等度连续）**：由递推式，$|\varphi_n(x)-y_0|\le M|x-x_0|\le Mh\le b$；各段斜率都不超过 $M$，故 $|\varphi_n(x)-\varphi_n(x')|\le M|x-x'|$。于是 $\{\varphi_n\}$ 在 $[x_0,x_0+h]$ 上一致有界且等度连续。

    **第三步（取极限）**：由 Ascoli–Arzelà 引理，存在子列 $\varphi_{n_k}$ 一致收敛到连续函数 $\varphi$。在每段上 $\varphi_n'(x)=f(x_k,y_k)$，由 $f$ 一致连续及 $h/n\to0$，$f(x_k,y_k)-f(x,\varphi_n(x))\to0$ 一致，故令 $n_k\to\infty$ 后在积分号下取极限，得 $\varphi(x)=y_0+\int_{x_0}^{x} f(s,\varphi(s))\,\mathrm{d}s$。

    **结论**：$\varphi$ 为所求的解；证明只用到 $f$ 的连续性，没有使用 Lipschitz 条件。$\square$

!!! abstract "定义 4.1（Osgood 条件）"
    设 $f(x,y)$ 在区域 $G$ 内连续。若存在连续函数 $F:(0,+\infty)\to(0,+\infty)$，使对任意 $(x,y_1),(x,y_2)\in G$ 有

    $$|f(x,y_1)-f(x,y_2)|\le F\bigl(|y_1-y_2|\bigr),$$

    且对任意 $\delta>0$ 有 $\int_0^{\delta}\dfrac{\mathrm{d}r}{F(r)}=+\infty$，则称 $f$ 关于 $y$ 满足 **Osgood 条件**（Osgood condition）。

取 $F(r)=Lr$ 可知 Lipschitz 条件是 Osgood 条件的特例；$F(r)=r|\ln r|$ 也是满足条件的例子。

!!! abstract "定理 4.2（Osgood 唯一性定理）"
    设 $f(x,y)$ 在闭矩形 $D:|x-x_0|\le a$、$|y-y_0|\le b$ 上连续，关于 $y$ 满足 Osgood 条件，$M,h$ 同定理 4.1。则初值问题 $y'=f(x,y)$、$y(x_0)=y_0$ 在 $|x-x_0|\le h$ 上有且只有一个解。

??? note "证明"
    **要证**：在定理 4.1 给出的存在性基础上，过 $(x_0,y_0)$ 的解唯一。

    **已知**：$f$ 连续并满足定义 4.1 的 Osgood 条件；两解 $\varphi_1,\varphi_2$ 均存在。

    **第一步（反设并取最后重合点）**：若 $\varphi_1\not\equiv\varphi_2$，不妨设存在 $x_1>x_0$ 使 $\varphi_1(x_1)>\varphi_2(x_1)$（差异只在左侧时把下面的区间论证反向重复）。令 $\bar x$ 为 $[x_0,x_1]$ 上使 $\varphi_1=\varphi_2$ 的最大点，则 $r=\varphi_1-\varphi_2$ 在 $(\bar x,x_1]$ 上为正，且 $r(\bar x)=0$。

    **第二步（用 Osgood 条件估计增量）**：在 $(\bar x,x_1]$ 上，

    $$r'(x)=f(x,\varphi_1(x))-f(x,\varphi_2(x))\le F\bigl(r(x)\bigr).$$

    除以 $F(r)$ 后从 $\bar x+\varepsilon$ 积到 $x_1$，得

    $$\int_{r(\bar x+\varepsilon)}^{r(x_1)}\frac{\mathrm{d}r}{F(r)}\le x_1-\bar x-\varepsilon .$$

    **第三步（令 $\varepsilon\to0^+$ 得矛盾）**：左端趋于 $+\infty$（Osgood 条件的发散性），右端趋于有限数 $x_1-\bar x$，矛盾。

    **结论**：$\varphi_1\equiv\varphi_2$，唯一性成立。$\square$

## 5. 解的延拓与最大存在区间

定理 3.1 与定理 4.1 给出的 $h=\min\{a,b/M\}$ 往往远小于 $f$ 的定义域。把局部解一段段接起来，直到不能再延伸，得到的最大开区间 $J$ 称为解的**最大存在区间**（maximal interval of existence）。能否无限延伸取决于解曲线的走向。

!!! abstract "定理 5.1（解的延拓定理）"
    设 $f(x,y)$ 在区域（开集）$G$ 内连续，$(x_0,y_0)\in G$，$\Gamma$ 是过该点的一条解曲线。则对 $G$ 内任一包含 $(x_0,y_0)$ 的有界闭区域 $G_1$，$\Gamma$ 可沿 $x$ 增大的方向延伸到 $G\setminus G_1$。

??? note "证明"
    **要证**：$\Gamma$ 能离开任一包含初值点的有界闭区域 $G_1\subset G$。

    **已知**：$G$ 是开集，$G_1\subset G$ 有界闭；$f$ 在 $G$ 上连续。

    **第一步（取一致邻域与界）**：$G_1$ 紧且 $G$ 开，故存在 $d>0$ 使 $G_1$ 的闭 $d$ 邻域 $N$ 含于 $G$；$N$ 紧，令 $M=\max_N|f|<\infty$。

    **第二步（用 Peano 定理走一小步）**：对任意 $(\xi,\eta)\in G_1$，在矩形 $|x-\xi|\le d/2$、$|y-\eta|\le d/2$ 上用定理 4.1，得解在 $|x-\xi|\le\delta$ 上存在，其中 $\delta=\min\{d/2,\,d/(2M)\}$，且该段解满足 $|y-\eta|\le d/2$，即留在 $N$ 内。

    **第三步（逐段接续）**：从 $(x_0,y_0)$ 出发反复使用第二步，只要当前点还在 $G_1$ 内就向右延伸 $\delta$。若曲线始终不离开 $G_1$，则它可定义在 $[x_0,x_0+n\delta]$ 上对一切 $n$ 成立，与 $G_1$ 有界矛盾。故曲线必进入 $G\setminus G_1$。

    **结论**：解曲线可延伸出任一包含初值点的有界闭子区域；向左同理。$\square$

若 $f$ 在 $G$ 上连续且对 $y$ 满足局部 Lipschitz 条件（每点有邻域使 Lipschitz 条件成立），则过每点 $(x_0,y_0)$ 的积分曲线存在唯一，并同样可延伸至 $G$ 的边界：在局部用定理 3.1，再用定理 5.1 逐段拼接。

延伸定理不保证存在区间是整条实轴。$y'=1+y^2$、$y(0)=0$ 的解 $y=\tan x$ 只在 $(-\pi/2,\pi/2)$ 上有定义：右端在全平面光滑，解却在有限时刻趋向无穷。而 $y'=(x^2+y^2+1)\sin\pi y$ 的解被常值解 $y=n$ 夹住，存在区间为 $(-\infty,+\infty)$。最大存在区间 $J$ 的有限端点处只有两种可能：解无界，或解曲线趋向 $G$ 的边界。把两端条件代替初值条件，就进入[边值问题与 Sturm–Liouville](ode-boundary-value.md) 的谱问题。

## 6. 对初值与参数的连续依赖

初值总带测量误差。若初值或参数变化很小时解也变化很小，模型才有预测价值；在有限时间区间上这成立。

!!! abstract "定理 6.1（解对初值与参数的连续依赖）"
    设 $f(x,y,\lambda)$ 在闭区域 $G:|x|\le a$、$|y|\le b$、$|\lambda|\le c$ 上连续，并对 $y$ 满足 Lipschitz 条件（常数 $L$）。令 $M=\max_G|f|$，$h=\min\{a,b/M\}$。则初值问题 $y'=f(x,y,\lambda)$、$y(0)=0$ 的解 $y=\varphi(x,\lambda)$ 在 $D:|x|\le h$、$|\lambda|\le c$ 上连续。

??? note "证明"
    **要证**：$\varphi(x,\lambda)$ 作为 $(x,\lambda)$ 的函数在 $D:|x|\le h$、$|\lambda|\le c$ 上连续（存在性由对每个固定 $\lambda$ 用定理 3.1 得到）。

    **已知**：$f$ 在 $G$ 上连续，对 $y$ 满足 Lipschitz 条件，$|f|\le M$。

    **第一步（构造 Picard 序列）**：对每个固定 $\lambda$，令 $\varphi_0(x,\lambda)\equiv0$，

    $$\varphi_k(x,\lambda)=\int_0^x f\bigl(s,\varphi_{k-1}(s,\lambda),\lambda\bigr)\,\mathrm{d}s,\qquad |x|\le h .$$

    归纳可得 $\varphi_k$ 在 $D$ 上连续且 $|\varphi_k|\le M|x|\le b$。

    **第二步（一致收敛）**：与定理 3.1 的估计相同，$|\varphi_k(x,\lambda)-\varphi_{k-1}(x,\lambda)|\le ML^{k-1}|x|^k/k!$，右端与 $\lambda$ 无关；故由 Weierstrass 判别法，$\varphi_k$ 在 $D$ 上一致收敛到 $\varphi$。

    **第三步（极限连续并满足方程）**：一致收敛保持连续性，故 $\varphi$ 在 $D$ 上连续；$f$ 一致连续，可在积分号下取极限，得 $\varphi$ 满足积分方程，因而是解。

    **结论**：解关于 $(x,\lambda)$ 连续；对初值的依赖通过变换 $t=x-x_0$、$u=y-y_0$ 化为参数依赖。$\square$

Lipschitz 条件在这里同样不是必需的，只要解存在且唯一即可。下面的估计给出初值误差被放大的速度，它的证明只用 Gronwall 不等式。

!!! abstract "命题 6.1（初值误差的 Gronwall 估计）"
    设 $f(x,y)$ 在含 $(x_0,\eta_0)$ 的区域上连续，对 $y$ 满足 Lipschitz 条件（常数 $L$），$\varphi(x;\eta)$ 表示满足 $\varphi(x_0)=\eta$ 的解。若两条解都在区间 $I\ni x_0$ 上有定义，则对 $x\in I$ 有

    $$|\varphi(x;\eta)-\varphi(x;\eta_0)|\le|\eta-\eta_0|\,\mathrm{e}^{L|x-x_0|}.$$

??? note "证明"
    **要证**：两条解之差被初值之差乘指数因子控制。

    **已知**：$\varphi(x;\eta)=\eta+\int_{x_0}^{x} f(s,\varphi(s;\eta))\,\mathrm{d}s$，且 $f$ 对 $y$ 满足 Lipschitz 条件。

    **第一步（差值满足积分不等式）**：令 $F(x)=|\varphi(x;\eta)-\varphi(x;\eta_0)|$，两式相减得

    $$F(x)\le|\eta-\eta_0|+L\Bigl|\int_{x_0}^{x} F(s)\,\mathrm{d}s\Bigr| .$$

    **第二步（用引理 1.1）**：在 $x\ge x_0$ 上取 $c=|\eta-\eta_0|$、$g\equiv L$，得 $F(x)\le|\eta-\eta_0|\mathrm{e}^{L(x-x_0)}$；$x\le x_0$ 时把区间反向重做一次。

    **结论**：误差按 $\mathrm{e}^{L|x-x_0|}$ 放大，$L$ 越大放大越快。$\square$

估计中的 $\mathrm{e}^{L|x-x_0|}$ 只对有限区间有用。把区间放到整条实轴，连续依赖失效：$y'=y$ 的两条解 $\mathrm{e}^x$ 与 $(1+\delta)\mathrm{e}^x$ 初值只差 $\delta$，距离却按 $\delta\mathrm{e}^x$ 增长，对固定 $\varepsilon>0$ 无法在整条实轴上保持小于 $\varepsilon$。无穷区间上的稳定性问题由[稳定性与相平面](ode-stability.md) 的 Lyapunov 稳定性接续。

## 例题

!!! example "例 7.1（去掉 Lipschitz 条件后唯一性失效）"
    讨论初值问题 $y'=y^{2/3}$、$y(0)=0$ 的解的个数。

??? note "解答"
    **解**：直接验证知 $y_1(x)\equiv0$ 是解。又当 $x\ge0$ 时 $(x/3)^3$ 满足

    $$\Bigl(\Bigl(\frac{x}{3}\Bigr)^3\Bigr)'=\frac{x^2}{3}=\Bigl(\Bigl(\frac{x}{3}\Bigr)^3\Bigr)^{2/3},$$

    令 $y_2(x)=0$（$x\le0$）、$y_2(x)=(x/3)^3$（$x\ge0$），则 $y_2$ 在 $x=0$ 处可导且 $y_2'(0)=0=y_2(0)^{2/3}$，故 $y_2$ 也是解，与 $y_1$ 不同。

    再看 Lipschitz 条件：取 $y_1=0$、$y_2=t>0$，则 $|f(0,t)-f(0,0)|/t=t^{-1/3}\to+\infty$（$t\to0^+$），故不存在常数 $L$ 使 Lipschitz 条件成立，定理 3.1 不适用。若改用 Osgood 条件，取 $F(r)=r^{2/3}$，有 $\int_0^\delta r^{-2/3}\,\mathrm{d}r=3\delta^{1/3}<\infty$，条件仍不满足。$\square$

!!! example "例 7.2（解在有限时刻爆破）"
    证明 $y'=x^2+y^2$ 的每个解的存在区间都是有界的。

??? note "解答"
    **解**：设 $y=\varphi(x)$ 是过 $(x_0,y_0)$ 的解，在 $[x_0,\beta)$ 上存在且 $x_0<\beta$。若 $\beta\le0$ 则右端点已有界；若 $\beta>0$，取 $x_1$ 使 $\max\{x_0,0\}<x_1<\beta$。当 $x_1<x<\beta$ 时 $\varphi'(x)=x^2+\varphi^2(x)\ge x_1^2+\varphi^2(x)$，于是

    $$\frac{\varphi'(x)}{x_1^2+\varphi^2(x)}\ge1 .$$

    从 $x_1$ 积分到 $x$，得

    $$\frac1{x_1}\Bigl(\arctan\frac{\varphi(x)}{x_1}-\arctan\frac{\varphi(x_1)}{x_1}\Bigr)\ge x-x_1 .$$

    因 $|\arctan t|<\pi/2$，左端小于 $\pi/x_1$，故 $x<x_1+\pi/x_1$ 对一切 $x<\beta$ 成立，从而 $\beta\le x_1+\pi/x_1<+\infty$。向左侧同理可得左端点 $\alpha>-\infty$。所以每个解的最大存在区间都是有界的，右端虽然在整个平面上光滑，解也只能活有限时间。$\square$

## 习题

1. 求初值问题 $y'=x+y+1$、$y(0)=0$ 的 Picard 序列 $y_0,y_1,y_2,y_3$，并由此取极限求出解。
2. 设 $\varphi,\psi,\chi$ 在 $[a,b]$ 上连续，$\chi(t)\ge0$，且 $\varphi(t)\le\psi(t)+\int_a^t\chi(s)\varphi(s)\,\mathrm{d}s$。证明

    $$\varphi(t)\le\psi(t)+\int_a^t\chi(s)\psi(s)\,\mathrm{e}^{\int_s^t\chi(r)\,\mathrm{d}r}\,\mathrm{d}s .$$

??? note "习题答案"
    **1.** $y_0\equiv0$，$y_1=x+\dfrac{x^2}{2}$，$y_2=x+x^2+\dfrac{x^3}{6}$，$y_3=x+x^2+\dfrac{x^3}{3}+\dfrac{x^4}{24}$。逐次积分可见 $y_n$ 的前 $n+1$ 项系数与 $2\mathrm{e}^x-x-2$ 的 Taylor 系数一致，故极限为 $y=2\mathrm{e}^x-x-2$；代回验证：$y'=2\mathrm{e}^x-1$，而 $x+y+1=x+2\mathrm{e}^x-x-2+1=2\mathrm{e}^x-1$，且 $y(0)=0$。

    **2.** 令 $\Phi(t)=\int_a^t\chi(s)\varphi(s)\,\mathrm{d}s$，则 $\Phi'=\chi\varphi\le\chi(\psi+\Phi)$，即 $(\Phi\mathrm{e}^{-\int_a^t\chi})'\le\chi\psi\mathrm{e}^{-\int_a^t\chi}$。从 $a$ 积到 $t$ 得 $\Phi(t)\le\int_a^t\chi(s)\psi(s)\mathrm{e}^{\int_s^t\chi(r)\,\mathrm{d}r}\,\mathrm{d}s$，再由 $\varphi\le\psi+\Phi$ 即得结论。取 $\psi\equiv c$ 退化为引理 1.1。

## 相关页面

- [一阶方程](ode-first-order.md)：初等积分法给出闭式解，本页回答解在什么条件下存在、唯一、能延伸多远。
- [稳定性与相平面](ode-stability.md)：把初值连续依赖放到无穷区间上考察，就得到 Lyapunov 稳定性。
- [常微分方程数值解](../numerical-analysis/ode.md)：Picard 序列与 Euler 折线的构造直接对应数值格式的收敛性分析。
