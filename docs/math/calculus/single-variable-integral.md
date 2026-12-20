# 一元函数积分学

微分回答「变化率是多少」，积分回答反过来的问题：**变化率给定之后，总量是多少**。于是这一页有两条线索：不定积分是求原函数的代数技术，定积分是分割、求和、取极限的分析概念；Newton–Leibniz 公式把两者接起来，让「求面积」退化成「找原函数」。最后一节再把这三件工具落到面积、体积、弧长、形心与做功上。

!!! tip "前置与后续"
    前置：极限、连续与导数（[微积分](index.md)）；用数列收敛的语言描述「任意分割都趋同」见[无穷级数与傅里叶展开](series.md)。

    后续：多元与多重版本见[多元函数微分学](multivariable-differential.md) 与[重积分与场论公式](multiple-integrals.md)；数值近似见[数值积分](../numerical-analysis/numerical-integration.md)；把「累积量」当成待求函数反解就是微分方程，见[一阶常微分方程](../ode/ode-first-order.md)。

## 1. 原函数、不定积分与基本积分表

求导表是现成的，把它从右向左读一遍，就得到了积分表。这里唯一需要小心的是：求导丢掉了常数，所以反过来读时必须把常数补回来。

!!! abstract "定义 1.1（原函数与不定积分）"
    设 $f$ 在区间 $I$ 上有定义。若存在函数 $F$，使 $F'(x)=f(x)$ 对一切 $x\in I$ 成立，则称 $F$ 是 $f$ 在 $I$ 上的一个**原函数**；$f$ 的全体原函数记作

    $$\int f(x)\,\mathrm{d}x=F(x)+C,$$

    称为 $f$ 的**不定积分**：$C$ 是任意常数，$\mathrm{d}x$ 指明积分变量。不定积分是一族函数，不是数。

同一区间上两个原函数之差必为常数，因为导数恒为零的函数只能是常数。这条事实后面两次要用：一次在分部积分的推导里，一次在 Newton–Leibniz 公式的证明里。

!!! abstract "命题 1.1（线性性）"
    若 $f,g$ 的原函数存在，$\alpha,\beta$ 为常数，则 $\int[\alpha f(x)+\beta g(x)]\,\mathrm{d}x=\alpha\int f(x)\,\mathrm{d}x+\beta\int g(x)\,\mathrm{d}x$（右端的常数合并成一个 $C$）。这正是求导线性性的反读：把两端分别求导，得到的是同一个函数 $\alpha f+\beta g$。

基本积分表只列求导公式的倒写，其余形状靠下面的换元与分部化归到表内：

| 基本积分 | 基本积分 |
| :--- | :--- |
| $\int x^{\alpha}\,\mathrm{d}x=\dfrac{x^{\alpha+1}}{\alpha+1}+C\ (\alpha\ne-1)$ | $\int\dfrac{\mathrm{d}x}{x}=\ln\lvert x\rvert+C$ |
| $\int e^{x}\,\mathrm{d}x=e^{x}+C$ | $\int a^{x}\,\mathrm{d}x=\dfrac{a^{x}}{\ln a}+C$ |
| $\int\sin x\,\mathrm{d}x=-\cos x+C$ | $\int\cos x\,\mathrm{d}x=\sin x+C$ |
| $\int\dfrac{\mathrm{d}x}{\cos^{2}x}=\tan x+C$ | $\int\dfrac{\mathrm{d}x}{\sin^{2}x}=-\cot x+C$ |
| $\int\dfrac{\mathrm{d}x}{1+x^{2}}=\arctan x+C$ | $\int\dfrac{\mathrm{d}x}{\sqrt{1-x^{2}}}=\arcsin x+C$ |
| $\int\dfrac{\mathrm{d}x}{a^{2}+x^{2}}=\dfrac1a\arctan\dfrac xa+C$ | $\int\dfrac{\mathrm{d}x}{\sqrt{x^{2}\pm a^{2}}}=\ln\bigl\lvert x+\sqrt{x^{2}\pm a^{2}}\bigr\rvert+C$ |
| $\int\tan x\,\mathrm{d}x=-\ln\lvert\cos x\rvert+C$ | $\int\sec x\,\mathrm{d}x=\ln\lvert\sec x+\tan x\rvert+C$ |

!!! abstract "定理 1.1（原函数的存在性）"
    区间 $I$ 上的连续函数必在 $I$ 上有原函数。但初等函数的原函数未必仍是初等函数：$e^{-x^{2}}$、$\dfrac{\sin x}{x}$、$\dfrac{1}{\ln x}$ 的原函数都写不成有限次初等运算的组合，只能靠数值积分或幂级数逐项积分（见[无穷级数与傅里叶展开](series.md)）。

存在性的证明放在第 4 节：那里构造的 $\Phi(x)=\int_{a}^{x}f(t)\,\mathrm{d}t$ 本身就是一个原函数。

## 2. 换元法与分部积分

求导有链式法则和乘积法则，把这两条反过来用，就是换元法与分部积分。绝大多数初等积分都靠这两条把被积函数化成基本积分表里的形状。

!!! abstract "定理 2.1（第一类换元法，凑微分）"
    设 $f$ 连续、$\varphi$ 可导，则

    $$\int f(\varphi(x))\,\varphi'(x)\,\mathrm{d}x=\Bigl.\int f(u)\,\mathrm{d}u\Bigr|_{u=\varphi(x)}.$$

    用法是反着的：先把 $\varphi'(x)\,\mathrm{d}x$ 认出来写成 $\mathrm{d}\varphi(x)$，再整体换成 $u=\varphi(x)$。

??? note "推导"
    **要证**：右端把 $u$ 换回 $\varphi(x)$ 之后，对 $x$ 求导等于左端的被积函数 $f(\varphi(x))\varphi'(x)$。

    **已知**：(i) 链式法则 $(F\circ\varphi)'(x)=F'(\varphi(x))\varphi'(x)$；(ii) $\int f(u)\,\mathrm{d}u=F(u)+C$，即 $F'=f$。

    **第一步**（写候选原函数）：右端关于 $u$ 的原函数是 $F(u)$，代回 $u=\varphi(x)$ 得 $F(\varphi(x))$。这一步只需计算，不涉及任何估计。

    **第二步**（求导检验）：由链式法则 $\dfrac{\mathrm{d}}{\mathrm{d}x}F(\varphi(x))=F'(\varphi(x))\varphi'(x)=f(\varphi(x))\varphi'(x)$，恰是左端的被积函数。

    **结论**：$F(\varphi(x))$ 是左端被积函数的一个原函数，两个原函数只差常数，公式成立。$\square$

!!! abstract "定理 2.2（第二类换元法）"
    设 $x=\psi(t)$ 在区间上单调、可导且 $\psi'(t)\ne0$，则 $\int f(x)\,\mathrm{d}x=\Bigl.\int f(\psi(t))\,\psi'(t)\,\mathrm{d}t\Bigr|_{t=\psi^{-1}(x)}$。单调且导数非零保证反函数 $t=\psi^{-1}(x)$ 存在，这是第二类换元合法性的全部内容。常见配对：$\sqrt{a^{2}-x^{2}}$ 用 $x=a\sin t$，$\sqrt{a^{2}+x^{2}}$ 用 $x=a\tan t$，$\sqrt{x^{2}-a^{2}}$ 用 $x=a\sec t$，三角有理式用万能代换 $t=\tan\frac x2$。

!!! abstract "定理 2.3（分部积分法）"
    
    $$\int u(x)\,\mathrm{d}v(x)=u(x)v(x)-\int v(x)\,\mathrm{d}u(x),$$
    
    即 $\int u(x)v'(x)\,\mathrm{d}x=u(x)v(x)-\int u'(x)v(x)\,\mathrm{d}x$。它的作用是把积分「挪」到另一个函数上：被积函数里既有求导后变简单的因子（对数、反三角），又有容易积分的因子（幂、指数、三角），就适合分部。

??? note "推导"
    **要证**：$\int u(x)v'(x)\,\mathrm{d}x=u(x)v(x)-\int u'(x)v(x)\,\mathrm{d}x$。

    **已知**：(i) 乘积法则 $(uv)'=u'v+uv'$；(ii) 不定积分的线性性（命题 1.1）。

    **第一步**（对乘积法则两端积分）：左端积出 $\int(uv)'\,\mathrm{d}x=uv+C_0$，右端拆成 $\int u'v\,\mathrm{d}x+\int uv'\,\mathrm{d}x$。这一步合法，因为 $u,v$ 可导，$(uv)'$ 连续。

    **第二步**（移项）：把 $\int u'v\,\mathrm{d}x$ 移到左边，两端各自吸收一个常数，得 $uv=\int uv'\,\mathrm{d}x+\int u'v\,\mathrm{d}x$。

    **结论**：$\int uv'\,\mathrm{d}x=uv-\int u'v\,\mathrm{d}x$，即 $\int u\,\mathrm{d}v=uv-\int v\,\mathrm{d}u$。$\square$

!!! abstract "定理 2.4（有理函数的积分）"
    设 $R(x)=\dfrac{P(x)}{Q(x)}$，先做多项式除法使 $\deg P<\deg Q$。把 $Q$ 分解成一次因子 $(x-a)^{k}$ 与不可约二次因子 $(x^{2}+px+q)^{m}$（$p^{2}-4q<0$）的乘积，则 $R$ 唯一地分解成四类基本项：$\dfrac{A}{x-a}$、$\dfrac{A}{(x-a)^{k}}$、$\dfrac{Bx+C}{x^{2}+px+q}$、$\dfrac{Bx+C}{(x^{2}+px+q)^{m}}$。四类都能积出来：前两类给出对数与幂，后两类配方后化为 $\ln$ 与 $\arctan$。

于是得到一条干净的结论：**有理函数的不定积分一定是初等函数**。这正好把「积不出」的名单限定在非有理函数上，也说明定理 1.1 里举的三个例子不是巧合。

## 3. 定积分：Riemann 和与可积条件

曲边梯形的面积不能用「看上去近似」来定义。正确的做法是把「分割、取点、求和、让分割无限变细」写成极限，再要求这个极限与怎么分割、怎么取点都无关。

!!! abstract "定义 3.1（定积分）"
    设 $f$ 在 $[a,b]$ 上有界。在 $[a,b]$ 中插入分点 $a=x_0<x_1<\cdots<x_n=b$，记 $\Delta x_i=x_i-x_{i-1}$，在第 $i$ 个小区间上任取 $\xi_i\in[x_{i-1},x_i]$，作 **Riemann 和**

    $$\sum_{i=1}^{n}f(\xi_i)\,\Delta x_i,$$

    并令 $\lambda=\max_i\Delta x_i$。若 $\lambda\to0$ 时该和式有极限，且极限与分点的插入方式、$\xi_i$ 的取法都无关，则称 $f$ 在 $[a,b]$ 上**可积**，此极限记作 $\int_{a}^{b}f(x)\,\mathrm{d}x$，并约定 $\int_{b}^{a}=-\int_{a}^{b}$、$\int_{a}^{a}=0$。

定义里「与分割、取点无关」这一句是关键：它把无穷多个和式压到同一个数上，因此积分是函数本身的性质，而不是某种近似方案的产物。

!!! abstract "定理 3.1（可积的必要条件）"
    可积函数必有界。$[a,b]$ 上的无界函数必不可积：以 $f(x)=\dfrac1x$（$x\ne0$）、$f(0)=0$ 为例，任何分割里含 $0$ 的那个小区间上，只要把 $\xi_i$ 取得足够靠近 $0$，和式就能任意大，极限不存在。

!!! abstract "定理 3.2（可积的充要条件）"
    记 $\omega_i=\sup_{[x_{i-1},x_i]}f-\inf_{[x_{i-1},x_i]}f$ 为 $f$ 在第 $i$ 个小区间上的振幅。则 $f$ 在 $[a,b]$ 上可积，当且仅当对任意 $\varepsilon>0$ 存在分割使振幅和 $\sum_{i=1}^{n}\omega_i\,\Delta x_i<\varepsilon$；等价地说，达布上和与达布下和之差可以任意小。

!!! abstract "定理 3.3（三类可积函数）"
    闭区间上连续的函数可积；有界且只有有限个第一类间断点的函数可积；单调有界的函数可积。

??? note "证明"
    **要证**：$[a,b]$ 上的连续函数 $f$ 满足定理 3.2 的振幅判据，从而可积。

    **已知**：(i) 定理 3.2 的振幅判据；(ii) Cantor 定理——闭区间上的连续函数一致连续，即对任意 $\varepsilon>0$ 存在 $\delta>0$，当 $\lvert x-y\rvert<\delta$ 时 $\lvert f(x)-f(y)\rvert<\dfrac{\varepsilon}{b-a}$。

    **第一步**（取足够细的分割）：任取一个分割，使最大区间长 $\lambda<\delta$。这样做是为了让每个小区间上任意两点的距离都小于 $\delta$，才能对振幅用一致连续。

    **第二步**（估计单个振幅）：在第 $i$ 个小区间上各取一点，使函数值分别接近上确界与下确界，这两点相距小于 $\delta$，故 $\omega_i<\dfrac{\varepsilon}{b-a}$。这里用到一致连续的 $\delta$ 不依赖于位置。

    **第三步**（放大振幅和）：$\sum_{i=1}^{n}\omega_i\,\Delta x_i<\dfrac{\varepsilon}{b-a}\sum_{i=1}^{n}\Delta x_i=\dfrac{\varepsilon}{b-a}(b-a)=\varepsilon$。

    **结论**：振幅和可任意小，由定理 3.2，$f$ 可积。$\square$

## 4. Newton–Leibniz 公式与变上限积分

按定义算积分要算极限，实际不可行。本节把定积分变成原函数的差，代价是先承认一件事：连续函数的变上限积分就是它自己的原函数。

!!! abstract "定理 4.1（微积分第一基本定理）"
    设 $f$ 在 $[a,b]$ 上连续，$\Phi(x)=\int_{a}^{x}f(t)\,\mathrm{d}t$。则 $\Phi$ 在 $[a,b]$ 上可导，且 $\Phi'(x)=f(x)$——即 $\Phi$ 是 $f$ 的一个原函数，定理 1.1 由此得证。

??? note "证明"
    **要证**：$\lim_{h\to0}\dfrac{\Phi(x+h)-\Phi(x)}{h}=f(x)$。

    **已知**：(i) 积分的区间可加性 $\Phi(x+h)-\Phi(x)=\int_{x}^{x+h}f(t)\,\mathrm{d}t$；(ii) 积分中值定理——连续函数在区间上取到平均值，存在 $\xi$ 介于 $x$ 与 $x+h$ 之间使 $\int_{x}^{x+h}f(t)\,\mathrm{d}t=f(\xi)h$；(iii) $f$ 在 $x$ 处连续。

    **第一步**（化简差商）：由 (i)(ii)，$\dfrac{\Phi(x+h)-\Phi(x)}{h}=\dfrac1h\int_{x}^{x+h}f(t)\,\mathrm{d}t=f(\xi)$。这一步把「积分之商」换成「函数值」，是整条证明的枢纽。

    **第二步**（取极限）：$h\to0$ 时 $\lvert\xi-x\rvert\le\lvert h\rvert\to0$，由 (iii) 得 $f(\xi)\to f(x)$。

    **结论**：$\Phi'(x)=f(x)$，$\Phi$ 是 $f$ 的原函数。$\square$

把上限换成可导函数、再复合一次链式法则，得到更常用的形式：$\dfrac{\mathrm{d}}{\mathrm{d}x}\int_{\varphi(x)}^{\psi(x)}f(t)\,\mathrm{d}t=f(\psi(x))\psi'(x)-f(\varphi(x))\varphi'(x)$。

!!! abstract "定理 4.2（Newton–Leibniz 公式）"
    设 $f$ 在 $[a,b]$ 上连续，$F$ 是 $f$ 在 $[a,b]$ 上的任一原函数，则

    $$\int_{a}^{b}f(x)\,\mathrm{d}x=F(b)-F(a)=:\Bigl[F(x)\Bigr]_{a}^{b}.$$

??? note "证明"
    **要证**：$\int_{a}^{b}f(x)\,\mathrm{d}x=F(b)-F(a)$。

    **已知**：(i) 定理 4.1：$\Phi(x)=\int_{a}^{x}f(t)\,\mathrm{d}t$ 是 $f$ 的原函数；(ii) 同一区间上两个原函数之差为常数，即 $F(x)-\Phi(x)\equiv C$。

    **第一步**（定出常数）：取 $x=a$，此时 $\Phi(a)=\int_{a}^{a}f=0$，代入 (ii) 得 $C=F(a)$，于是 $\Phi(x)=F(x)-F(a)$。

    **第二步**（取 $x=b$ 读出积分）：$\int_{a}^{b}f(x)\,\mathrm{d}x=\Phi(b)=F(b)-F(a)$。

    **结论**：公式成立，且右端与选哪个原函数无关——不同的原函数只差常数，相减时相消。$\square$

## 5. 定积分的换元、分部与反常积分

定积分算出来是数，于是换元时上下限要跟着换，而且不必把变量换回去，这是它和不定积分唯一的差别。反常积分则把「区间趋于无穷」或「被积函数趋于无穷」写进极限，收敛与否成为独立的问题。

!!! abstract "定理 5.1（定积分换元公式）"
    设 $\varphi$ 在 $[\alpha,\beta]$ 上有连续导数，$\varphi(\alpha)=a$、$\varphi(\beta)=b$，$f$ 在 $[a,b]$ 上连续，则 $\int_{a}^{b}f(x)\,\mathrm{d}x=\int_{\alpha}^{\beta}f(\varphi(t))\,\varphi'(t)\,\mathrm{d}t$。这里不要求 $\varphi$ 单调，只要求它把端点送到端点。

??? note "证明"
    **要证**：两端积分相等。

    **已知**：(i) 定理 4.2（Newton–Leibniz 公式）；(ii) 链式法则：若 $F'=f$，则 $\dfrac{\mathrm{d}}{\mathrm{d}t}F(\varphi(t))=f(\varphi(t))\varphi'(t)$。

    **第一步**（认出右端的原函数）：由 (ii)，右端被积函数的原函数是 $F(\varphi(t))$，其中 $F$ 是 $f$ 的任一原函数。

    **第二步**（两次用 N–L 公式）：右端 $=F(\varphi(\beta))-F(\varphi(\alpha))=F(b)-F(a)$；左端 $=F(b)-F(a)$。

    **结论**：两端相等。$\square$

两个顺手的推论：$f$ 为奇函数时 $\int_{-a}^{a}f=0$，为偶函数时 $\int_{-a}^{a}f=2\int_{0}^{a}f$；以 $T$ 为周期的函数在任意长为 $T$ 的区间上积分相同。

!!! abstract "定理 5.2（定积分分部积分）"
    $\int_{a}^{b}u(x)v'(x)\,\mathrm{d}x=\Bigl[u(x)v(x)\Bigr]_{a}^{b}-\int_{a}^{b}u'(x)v(x)\,\mathrm{d}x$，条件是 $u,v$ 在 $[a,b]$ 上有连续导数。

!!! abstract "定义 5.1（反常积分）"
    若 $f$ 在 $[a,+\infty)$ 上每段可积，定义 $\int_{a}^{+\infty}f(x)\,\mathrm{d}x=\lim_{b\to+\infty}\int_{a}^{b}f(x)\,\mathrm{d}x$；若 $f$ 在 $a$ 的右邻域无界（$a$ 为瑕点），定义 $\int_{a}^{b}f(x)\,\mathrm{d}x=\lim_{\varepsilon\to0^{+}}\int_{a+\varepsilon}^{b}f(x)\,\mathrm{d}x$。极限存在且有限时称积分**收敛**，否则称**发散**。两类可以叠加，也可以借 $x=1/t$ 互相转化。

!!! abstract "定理 5.3（$p$ 积分的收敛性）"
    $\int_{1}^{+\infty}\dfrac{\mathrm{d}x}{x^{p}}$ 当 $p>1$ 收敛、$p\le1$ 发散；$\int_{0}^{1}\dfrac{\mathrm{d}x}{x^{p}}$ 当 $p<1$ 收敛、$p\ge1$ 发散。

??? note "证明"
    **要证**：两个收敛范围。

    **已知**：(i) 定义 5.1 中的极限定义；(ii) 原函数 $\int x^{-p}\,\mathrm{d}x=\dfrac{x^{1-p}}{1-p}$（$p\ne1$）与 $\ln x$（$p=1$）。

    **第一步**（$p\ne1$ 的情形）：$\int_{1}^{b}x^{-p}\,\mathrm{d}x=\dfrac{b^{1-p}-1}{1-p}$，当 $b\to+\infty$ 时极限有限当且仅当 $1-p<0$，即 $p>1$；$p<1$ 时 $b^{1-p}\to+\infty$，积分发散。

    **第二步**（$p=1$ 的情形）：$\int_{1}^{b}\dfrac{\mathrm{d}x}{x}=\ln b\to+\infty$，发散。这一步补上了第一步漏掉的临界指数。

    **第三步**（换元过渡到 $[0,1]$）：令 $x=1/t$，则 $\mathrm{d}x=-\mathrm{d}t/t^{2}$，$\int_{0}^{1}x^{-p}\,\mathrm{d}x=\int_{1}^{+\infty}t^{p-2}\,\mathrm{d}t$，按第一步收敛当且仅当 $2-p>1$，即 $p<1$。

    **结论**：两条结论都成立。$\square$

!!! abstract "定理 5.4（比较判别法，极限形式）"
    设 $f,g\ge0$ 且在 $[a,+\infty)$ 上每段可积，$\lim_{x\to+\infty}\dfrac{f(x)}{g(x)}=L$。若 $0<L<+\infty$，则 $\int^{+\infty}f$ 与 $\int^{+\infty}g$ 同时收敛或同时发散；若 $L=0$ 且 $\int^{+\infty}g$ 收敛，则 $\int^{+\infty}f$ 收敛；若 $L=+\infty$ 且 $\int^{+\infty}g$ 发散，则 $\int^{+\infty}f$ 发散。把 $x\to+\infty$ 换成 $x\to a^{+}$，同一套判别法逐字适用于瑕积分。

判敛的全部技术就是「和谁比」：标准量尺是定理 5.3 的 $p$ 积分，遇到 $\ln x$ 这类慢因子只需比较幂次，因为 $\dfrac{\ln x}{x^{\alpha}}\to0$ 对任意 $\alpha>0$ 成立。

## 6. 几何与物理应用

这一节所有公式都来自同一件事：先把所求量切成微元、写出 $\mathrm{d}A$、$\mathrm{d}V$、$\mathrm{d}s$ 或 $\mathrm{d}W$，再让微元沿一维参数累加。写微元的依据是「局部用直线或圆替代曲线后，误差是高阶小量」。

面积：两曲线之间 $A=\int_{a}^{b}\lvert f(x)-g(x)\rvert\,\mathrm{d}x$；极坐标下扇形 $A=\frac12\int_{\alpha}^{\beta}r^{2}(\theta)\,\mathrm{d}\theta$，因为小扇形面积 $\frac12r^{2}\,\mathrm{d}\theta$ 本身就是二阶微元。体积：截面法 $V=\int_{a}^{b}A(x)\,\mathrm{d}x$；绕 $x$ 轴旋转得 $\pi\int_{a}^{b}y^{2}\,\mathrm{d}x$，绕 $y$ 轴用柱壳得 $2\pi\int_{a}^{b}x\lvert y\rvert\,\mathrm{d}x$。

!!! abstract "定理 6.1（弧长）"
    设曲线由 $y=y(x)$（$a\le x\le b$）给出且 $y'$ 连续，则弧长 $s=\int_{a}^{b}\sqrt{1+y'^{2}}\,\mathrm{d}x$；参数式 $x=x(t),y=y(t)$ 时为 $s=\int_{\alpha}^{\beta}\sqrt{x'^{2}+y'^{2}}\,\mathrm{d}t$；极坐标 $r=r(\theta)$ 时为 $s=\int_{\alpha}^{\beta}\sqrt{r^{2}+r'^{2}}\,\mathrm{d}\theta$。

??? note "推导"
    **要证**：$\mathrm{d}s=\sqrt{1+y'^{2}}\,\mathrm{d}x$，从而弧长由上面的积分给出。

    **已知**：(i) 弧长是内接折线长的极限，折线由分割 $x_0<\cdots<x_n$ 的端点连成；(ii) 微分中值定理：$y(x_i)-y(x_{i-1})=y'(\eta_i)\Delta x_i$。

    **第一步**（写一段折线）：第 $i$ 段长为 $\sqrt{\Delta x_i^{2}+\Delta y_i^{2}}=\sqrt{1+y'(\eta_i)^{2}}\,\Delta x_i$，这是把曲线段换成弦。

    **第二步**（求和取极限）：$\sum_i\sqrt{1+y'(\eta_i)^{2}}\,\Delta x_i$ 是连续函数 $\sqrt{1+y'^{2}}$ 的 Riemann 和，$\lambda\to0$ 时趋于 $\int_{a}^{b}\sqrt{1+y'^{2}}\,\mathrm{d}x$。这一步用到 $y'$ 连续，也说明弦长近似在极限中不带误差。

    **结论**：$s=\int_{a}^{b}\sqrt{1+y'^{2}}\,\mathrm{d}x$，对应微元 $\mathrm{d}s=\sqrt{\mathrm{d}x^{2}+\mathrm{d}y^{2}}$。$\square$

形心（均匀薄片的质心）按「矩除以面积」定义：$\bar x=\dfrac{1}{A}\int_{a}^{b}x\lvert f-g\rvert\,\mathrm{d}x$、$\bar y=\dfrac{1}{2A}\int_{a}^{b}[f^{2}-g^{2}]\,\mathrm{d}x$。由此还能读出 Pappus 定理：绕 $y$ 轴旋转所得体积 $V=2\pi\bar x\,A$，即「面积乘形心走过的路程」。

做功：力沿直线 $W=\int_{a}^{b}F(x)\,\mathrm{d}x$（力与位移同向取正号）；一般地写成 $\boldsymbol F\cdot\mathrm{d}\boldsymbol r$ 的积分，沿 $x$ 轴的分量就是上式。抽水、打桩这类问题先设坐标，再看「每一层被抬多高」：$W=\rho g\int_{0}^{H}A(y)(H-y)\,\mathrm{d}y$，其中 $A(y)$ 是深度 $y$ 处的截面面积。

## 例题

!!! example "例 7.1（分部积分）"
    求 $\int x\arctan x\,\mathrm{d}x$。

??? note "解答"
    取 $u=\arctan x$、$\mathrm{d}v=x\,\mathrm{d}x$，则 $\mathrm{d}u=\dfrac{\mathrm{d}x}{1+x^{2}}$、$v=\dfrac{x^{2}}{2}$，由定理 2.3

    $$\int x\arctan x\,\mathrm{d}x=\frac{x^{2}}{2}\arctan x-\frac12\int\frac{x^{2}}{1+x^{2}}\,\mathrm{d}x.$$

    再用多项式除法把假分式拆开：$\dfrac{x^{2}}{1+x^{2}}=1-\dfrac{1}{1+x^{2}}$，于是 $\int\dfrac{x^{2}}{1+x^{2}}\,\mathrm{d}x=x-\arctan x$。代回得

    $$\int x\arctan x\,\mathrm{d}x=\frac{x^{2}+1}{2}\arctan x-\frac{x}{2}+C.$$

    求导检验：$\dfrac{\mathrm{d}}{\mathrm{d}x}\Bigl[\dfrac{x^{2}+1}{2}\arctan x\Bigr]=x\arctan x+\dfrac{x^{2}+1}{2}\cdot\dfrac{1}{1+x^{2}}=x\arctan x+\dfrac12$，再减去 $\dfrac12$ 恰剩 $x\arctan x$，与被积函数一致。

!!! example "例 7.2（定积分的几何应用）"
    求由 $y=x^{2}$ 与 $y=2x$ 围成的区域 $D$ 的面积、$D$ 绕 $x$ 轴旋转所得体积，以及 $D$ 的形心横坐标。

??? note "解答"
    两曲线交于 $2x=x^{2}$ 的根 $x=0$ 与 $x=2$，且当 $0<x<2$ 时 $2x>x^{2}$。

    面积：$A=\int_{0}^{2}(2x-x^{2})\,\mathrm{d}x=\Bigl[x^{2}-\dfrac{x^{3}}{3}\Bigr]_{0}^{2}=4-\dfrac83=\dfrac43$。

    体积用垫圈法，外半径 $2x$、内半径 $x^{2}$：

    $$V=\pi\int_{0}^{2}[(2x)^{2}-(x^{2})^{2}]\,\mathrm{d}x=\pi\Bigl[\frac{4x^{3}}{3}-\frac{x^{5}}{5}\Bigr]_{0}^{2}=\pi\Bigl(\frac{32}{3}-\frac{32}{5}\Bigr)=\frac{64\pi}{15}.$$

    形心横坐标：$\bar x=\dfrac{1}{A}\int_{0}^{2}x(2x-x^{2})\,\mathrm{d}x=\dfrac34\Bigl[\dfrac{2x^{3}}{3}-\dfrac{x^{4}}{4}\Bigr]_{0}^{2}=\dfrac34\Bigl(\dfrac{16}{3}-4\Bigr)=1$。结果落在 $0<x<2$ 内；由于曲线 $x^{2}$ 把质量压向左侧，形心确实偏向 $x=1$ 的左边。

!!! example "例 7.3（反常积分判敛）"
    判断 $\int_{1}^{+\infty}\dfrac{\ln x}{x^{2}}\,\mathrm{d}x$ 的收敛性并求其值；再判断 $\int_{0}^{2}\dfrac{\mathrm{d}x}{x^{2}-1}$ 是否收敛。

??? note "解答"
    **判敛**：取 $g(x)=x^{-3/2}$，则 $\dfrac{f(x)}{g(x)}=\dfrac{\ln x}{x^{1/2}}\to0$（$x\to+\infty$）。由定理 5.4 的 $L=0$ 情形与定理 5.3（$p=\frac32>1$ 收敛），原积分收敛。

    **求值**：分部，取 $u=\ln x$、$\mathrm{d}v=x^{-2}\,\mathrm{d}x$，得 $\int\dfrac{\ln x}{x^{2}}\,\mathrm{d}x=-\dfrac{\ln x}{x}-\dfrac1x$，故 $\int_{1}^{+\infty}\dfrac{\ln x}{x^{2}}\,\mathrm{d}x=\Bigl[-\dfrac{\ln x+1}{x}\Bigr]_{1}^{+\infty}=0+1=1$。

    **第二问**：$x=1$ 是瑕点（分母为零），必须拆成 $\int_{0}^{1}+\int_{1}^{2}$。在 $x\to1$ 处 $\dfrac{1}{x^{2}-1}=\dfrac{1}{(x-1)(x+1)}\sim\dfrac{1}{2(x-1)}$，而 $\int_{0}^{1}\dfrac{\mathrm{d}x}{x-1}$ 是 $p=1$ 的瑕积分，按定理 5.3 发散，故整个积分发散。注意不能只看 $\int_{1}^{2}$ 的部分：瑕积分在任何一端发散就整体发散。

## 习题

1. 求 $\int\dfrac{x+1}{x^{2}-3x+2}\,\mathrm{d}x$。
2. 用 Riemann 和求 $\lim_{n\to\infty}\sum_{k=1}^{n}\dfrac{n}{n^{2}+k^{2}}$。
3. 摆线 $x=t-\sin t$、$y=1-\cos t$（$0\le t\le2\pi$）绕 $x$ 轴旋转。求一拱的弧长与旋转体体积。

??? note "习题答案"
    1. 分母分解为 $(x-1)(x-2)$，设 $\dfrac{x+1}{(x-1)(x-2)}=\dfrac{A}{x-1}+\dfrac{B}{x-2}$，通分得 $A(x-2)+B(x-1)=x+1$，比较系数得 $A+B=1$、$-2A-B=1$，解得 $A=-2$、$B=3$。故积分 $=-2\ln\lvert x-1\rvert+3\ln\lvert x-2\rvert+C$。
    2. 把和式写成 Riemann 和：$\sum_{k=1}^{n}\dfrac{n}{n^{2}+k^{2}}=\dfrac1n\sum_{k=1}^{n}\dfrac{1}{1+(k/n)^{2}}\to\int_{0}^{1}\dfrac{\mathrm{d}x}{1+x^{2}}=\dfrac{\pi}{4}$。
    3. $x'=1-\cos t$、$y'=\sin t$，$x'^{2}+y'^{2}=2-2\cos t=4\sin^{2}\frac t2$，在 $[0,2\pi]$ 上 $\sin\frac t2\ge0$，故 $s=\int_{0}^{2\pi}2\sin\frac t2\,\mathrm{d}t=\Bigl[-4\cos\frac t2\Bigr]_{0}^{2\pi}=8$。体积按 $V=\pi\int_{0}^{2\pi}y^{2}x'\,\mathrm{d}t=\pi\int_{0}^{2\pi}(1-\cos t)^{3}\,\mathrm{d}t$，展开 $(1-\cos t)^{3}=1-3\cos t+3\cos^{2}t-\cos^{3}t$，在整周期上 $\cos t$ 与 $\cos^{3}t$ 的积分为零，而 $\int_{0}^{2\pi}\cos^{2}t\,\mathrm{d}t=\pi$，故 $V=\pi(2\pi+3\pi)=5\pi^{2}$。

## 相关页面

- [多元函数微分学](multivariable-differential.md)：把导数推广到多元，是重积分的预备。
- [重积分与场论公式](multiple-integrals.md)：同一套分割求和思想在平面与空间中的版本。
- [无穷级数与傅里叶展开](series.md)：逐项积分，以及写不出的原函数如何用级数表示。
- [数值积分](../numerical-analysis/numerical-integration.md)：原函数写不出来时，用有限个函数值逼近积分。
- [一阶常微分方程](../ode/ode-first-order.md)：把积分看成解方程，累积量成为待求的函数。
- [热力学定律与循环](../../physics/thermal/thermodynamics-laws.md)：$\int p\,\mathrm{d}V$ 这类积分在物理中的典型用法。
- 更系统的主题见 [不定积分技巧](../analysis/indefinite-integrals.md)、[定积分的应用](../analysis/integral-applications.md)、[反常积分](../analysis/improper-integrals.md)。
