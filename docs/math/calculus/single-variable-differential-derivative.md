# 导数与中值定理

导数把「一点附近的斜率」变成差商极限这一可计算的对象。要把一点的局部信息换成整段结论，需要 Fermat–Rolle–Lagrange–Cauchy 中值定理链；最后一步把 $\frac{0}{0}$ 型极限化为导数之比，就是洛必达法则。

!!! tip "前置与后续"
    前置：[极限与连续](single-variable-differential-limits.md) 给出极限的四则运算、连续的定义与闭区间上的最值定理，本页的证明会引用那里的定理 1.1 与定理 5.1。后续：[Taylor 展开与极值](single-variable-differential-taylor.md) 把一次线性替代升级到 $n$ 次多项式，[一元函数积分学](single-variable-integral.md) 把求导反过来得到原函数。

## 1. 导数与微分

差商过 $(x_0,f(x_0))$ 与 $(x_0+\Delta x,f(x_0+\Delta x))$ 两点，让第二点滑向第一点，割线便变成切线；把增量拆成线性主部与高阶小量，则得到微分。一元情形两者等价。

!!! abstract "定义 1.1（导数与单侧导数）"
    若 $f'(x_0)=\lim_{\Delta x\to0}\dfrac{f(x_0+\Delta x)-f(x_0)}{\Delta x}$ 存在，称 $f$ 在 $x_0$ **可导**，该极限为**导数**。差商过 $(x_0,f(x_0))$ 与 $(x_0+\Delta x,f(x_0+\Delta x))$ 两点，故导数是割线斜率的极限。把差商限制在 $\Delta x>0$ 与 $\Delta x<0$ 上分别取极限，得右导数 $f'_+(x_0)$ 与左导数 $f'_-(x_0)$；可导等价于二者存在且相等。

!!! abstract "定义 1.2（微分）"
    若增量可写成 $\Delta y=f(x_0+\Delta x)-f(x_0)=A\,\Delta x+o(\Delta x)$，其中 $A$ 与 $\Delta x$ 无关，称 $f$ 在 $x_0$ **可微**，主部 $\mathrm{d}y=A\,\Delta x$ 称为**微分**。记号 $o(g)$ 表示当 $g\to0$ 时与 $g$ 之比趋于 $0$ 的量，这里 $g=\Delta x$。取 $y=x$ 时 $\Delta y=\Delta x$，故 $\mathrm{d}x=\Delta x$。

!!! abstract "定理 1.1（可导蕴含连续）"
    若 $f$ 在 $x_0$ 可导，则 $f$ 在 $x_0$ 连续。反之不成立：$f(x)=\lvert x\rvert$ 在 $0$ 连续但不可导。

??? note "证明"
    **要证**：可导 $\Rightarrow$ 连续，且连续 $\not\Rightarrow$ 可导。

    **已知**：$f'(x_0)$ 存在（定义 1.1）；乘积的极限法则（[极限与连续](single-variable-differential-limits.md) 的定理 1.1）与 $\lim_{x\to x_0}(x-x_0)=0$。

    **第一步（增量写成差商乘增量）**：对 $x\ne x_0$ 有 $f(x)-f(x_0)=\dfrac{f(x)-f(x_0)}{x-x_0}\cdot(x-x_0)$。

    **第二步（两边取极限）**：右端两个因子分别趋于 $f'(x_0)$ 与 $0$，乘积法则给出 $f(x)-f(x_0)\to0$，即 $f(x)\to f(x_0)$。

    **第三步（逆命题的反例）**：$f(x)=\lvert x\rvert$ 在 $0$ 连续，但 $f'_+(0)=1$、$f'_-(0)=-1$，由定义 1.1 不可导。

    **结论**：可导推出连续，逆命题不成立。$\square$

!!! abstract "定理 1.2（可微与可导等价）"
    一元函数 $f$ 在 $x_0$ 可微当且仅当在 $x_0$ 可导；此时 $A=f'(x_0)$，且 $\mathrm{d}y=f'(x_0)\mathrm{d}x$。

??? note "推导"
    **要证**：可微 $\Leftrightarrow$ 可导，且 $A=f'(x_0)$。

    **已知**：定义 1.1、定义 1.2。

    **第一步（可微 $\Rightarrow$ 可导）**：把 $\Delta y=A\,\Delta x+o(\Delta x)$ 除以 $\Delta x\ne0$，得 $\dfrac{\Delta y}{\Delta x}=A+\dfrac{o(\Delta x)}{\Delta x}\to A$，故差商极限存在且为 $A$。

    **第二步（可导 $\Rightarrow$ 可微）**：令 $\varepsilon=\dfrac{\Delta y}{\Delta x}-f'(x_0)$（$\Delta x\ne0$），可导给出 $\varepsilon\to0$，于是 $\Delta y=f'(x_0)\Delta x+\varepsilon\Delta x$，而 $\varepsilon\Delta x=o(\Delta x)$。

    **结论**：$A=f'(x_0)$；取 $y=x$ 得 $\mathrm{d}x=\Delta x$，故 $\mathrm{d}y=f'(x_0)\mathrm{d}x$。$\square$

## 2. 链式法则与高阶导数

复合是函数最常见的构造方式，链式法则把「外层导数乘内层导数」合法化；四则运算法则由差商的拆分得到。高阶导数把求导反复进行，Leibniz 公式给出乘积的 $n$ 阶导数。

!!! abstract "定理 2.1（链式法则）"
    设 $u=g(x)$ 在 $x_0$ 可导、$y=f(u)$ 在 $u_0=g(x_0)$ 可导，则复合函数 $f\circ g$ 在 $x_0$ 可导，且 $(f\circ g)'(x_0)=f'(u_0)g'(x_0)$。写成微分即 $\mathrm{d}y=f'(u)\,\mathrm{d}u$：$u$ 是自变量时它就是定义 1.2，$u$ 是中间变量时它就是本定理，故复合下形状不变，称**一阶微分形式不变性**。

??? note "证明"
    **要证**：$\lim_{x\to x_0}\dfrac{f(g(x))-f(g(x_0))}{x-x_0}=f'(u_0)g'(x_0)$，其中 $u_0=g(x_0)$。

    **已知**：$f'(u_0)=\lim_{u\to u_0}\frac{f(u)-f(u_0)}{u-u_0}$ 存在（定义 1.1）；$g'(x_0)$ 存在；乘积的极限法则（[极限与连续](single-variable-differential-limits.md) 的定理 1.1）。

    **第一步（在 $u_0$ 处补定义）**：令 $\varphi(u)=\dfrac{f(u)-f(u_0)}{u-u_0}$（$u\ne u_0$）、$\varphi(u_0)=f'(u_0)$。则 $\varphi$ 在 $u_0$ 连续，且对一切 $u$ 有 $f(u)-f(u_0)=\varphi(u)(u-u_0)$（$u=u_0$ 时两端均为 $0$）。

    **第二步（代入并除以 $x-x_0$）**：取 $u=g(x)$，得 $\dfrac{f(g(x))-f(g(x_0))}{x-x_0}=\varphi(g(x))\cdot\dfrac{g(x)-g(x_0)}{x-x_0}$；补定义绕开了 $g(x)=g(x_0)$ 时分母为零的情形。

    **第三步（两因子各自收敛）**：$g$ 可导故连续（定理 1.1），于是 $g(x)\to u_0$，再由 $\varphi$ 连续得 $\varphi(g(x))\to f'(u_0)$；第二个因子趋于 $g'(x_0)$。

    **结论**：乘积的极限为 $f'(u_0)g'(x_0)$。$\square$

!!! abstract "定理 2.2（四则运算求导法则）"
    设 $u,v$ 在 $x_0$ 可导，则 $(u\pm v)'(x_0)=u'(x_0)\pm v'(x_0)$，$(uv)'(x_0)=u'(x_0)v(x_0)+u(x_0)v'(x_0)$，且当 $v(x_0)\ne0$ 时 $\left(\dfrac{u}{v}\right)'(x_0)=\dfrac{u'(x_0)v(x_0)-u(x_0)v'(x_0)}{v(x_0)^2}$。

??? note "推导"
    **要证**：上述和差、乘积与商的求导公式在 $x_0$ 处成立。

    **已知**：定义 1.1；定理 1.1（可导故连续）。

    **第一步（和差与乘积）**：和的差商拆成两个差商之和即得；乘积的差商加一项减一项 $u(x_0)v(x)$，得 $\dfrac{(u(x)-u(x_0))v(x)+u(x_0)(v(x)-v(x_0))}{x-x_0}$，由 $v(x)\to v(x_0)$ 取极限得 $u'(x_0)v(x_0)+u(x_0)v'(x_0)$。

    **第二步（商）**：$\dfrac{u(x)/v(x)-u(x_0)/v(x_0)}{x-x_0}=\dfrac{u(x)v(x_0)-u(x_0)v(x)}{(x-x_0)v(x)v(x_0)}$；分子加一项减一项 $u(x_0)v(x_0)$ 后拆开取极限得 $\dfrac{u'(x_0)v(x_0)-u(x_0)v'(x_0)}{v(x_0)^2}$。这里 $v(x_0)\ne0$ 且 $v$ 连续，故 $x$ 靠近 $x_0$ 时 $v(x)\ne0$。

    **结论**：三个公式成立。$\square$

!!! abstract "定义 2.1（高阶导数）"
    $f''=(f')'$，一般地 $f^{(n)}=(f^{(n-1)})'$，称为 $f$ 的 $n$ 阶导数（约定 $f^{(0)}=f$）。

!!! abstract "定理 2.3（Leibniz 公式）"
    若 $u,v$ 均 $n$ 阶可导，则 $(uv)^{(n)}=\sum_{k=0}^{n}\binom{n}{k}u^{(k)}v^{(n-k)}$，其中 $\binom{n}{k}=\dfrac{n!}{k!(n-k)!}$。

??? note "证明"
    **要证**：上式对一切正整数 $n$ 成立。

    **已知**：乘积法则（定理 2.2）；组合恒等式 $\binom{n}{k}+\binom{n}{k-1}=\binom{n+1}{k}$；$u,v$ 的相应阶导数存在。

    **第一步（奠基）**：$n=1$ 时右端为 $uv'+u'v=(uv)'$，即乘积法则。

    **第二步（归纳求导）**：设 $n$ 时成立，对 $n+1$ 求导得 $(uv)^{(n+1)}=\sum_{k=0}^{n}\binom{n}{k}\bigl(u^{(k+1)}v^{(n-k)}+u^{(k)}v^{(n-k+1)}\bigr)$。

    **第三步（合并同类项）**：按 $u$ 的求导次数合并，$u^{(j)}v^{(n+1-j)}$ 的系数为 $\binom{n}{j-1}+\binom{n}{j}=\binom{n+1}{j}$；端项 $j=0,n+1$ 的系数均为 $1$，与 $\binom{n+1}{0}=\binom{n+1}{n+1}=1$ 相符。

    **结论**：公式对一切 $n$ 成立。$\square$

## 3. 微分中值定理

导数只描述一点附近，中值定理把它变成整段的等式：某点的导数恰好等于该段的平均变化率。四个结论共用一条链，每一步都只加一个辅助函数：极值点导数为零 → Rolle → Lagrange → Cauchy。

!!! abstract "定理 3.1（Fermat 引理）"
    若 $f$ 在 $x_0$ 取到局部极值且在 $x_0$ 可导，则 $f'(x_0)=0$。

??? note "证明"
    **要证**：$f'(x_0)=0$。

    **已知**：不妨设 $x_0$ 为局部极大点（极小值情形对 $-f$ 同理）；$f'(x_0)$ 存在，故左、右导数相等（定义 1.1）。

    **第一步（单侧差商定号）**：在 $x_0$ 附近，$x>x_0$ 时 $f(x)-f(x_0)\le0$、$x-x_0>0$，差商 $\le0$；$x<x_0$ 时分子仍 $\le0$ 而分母为负，差商 $\ge0$。

    **第二步（取单侧极限）**：两段分别取极限得 $f'_+(x_0)\le0$ 与 $f'_-(x_0)\ge0$，而二者都等于 $f'(x_0)$，于是 $0\le f'(x_0)\le0$。

    **结论**：$f'(x_0)=0$；极小值情形把不等号反向，夹逼仍得 $f'(x_0)=0$。$\square$

!!! abstract "定理 3.2（Rolle 中值定理）"
    设 $f$ 在 $[a,b]$ 上连续、在 $(a,b)$ 内可导且 $f(a)=f(b)$，则存在 $\xi\in(a,b)$ 使 $f'(\xi)=0$。

??? note "证明"
    **要证**：存在 $\xi\in(a,b)$ 使 $f'(\xi)=0$。

    **已知**：闭区间上连续函数取到最大值与最小值（[极限与连续](single-variable-differential-limits.md) 的定理 5.1）；$f(a)=f(b)$；定理 3.1（Fermat）。

    **第一步（常值情形）**：若 $f$ 在 $[a,b]$ 上恒为常数，任取 $\xi\in(a,b)$ 都有 $f'(\xi)=0$。

    **第二步（非常值时找内部极值点）**：记 $M=\max f$、$m=\min f$。非常值意味着 $M>f(a)$ 或 $m<f(a)$；以 $M>f(a)$ 为例，两端点的值都是 $f(a)$ 且不等于 $M$，故 $M$ 在某个内部点 $\xi\in(a,b)$ 取到。

    **第三步（用 Fermat）**：$\xi$ 是内部极值点且 $f$ 在 $\xi$ 可导，由定理 3.1 得 $f'(\xi)=0$。

    **结论**：$\xi$ 存在。$\square$

!!! abstract "定理 3.3（Lagrange 中值定理）"
    设 $f$ 在 $[a,b]$ 上连续、在 $(a,b)$ 内可导，则存在 $\xi\in(a,b)$ 使 $f(b)-f(a)=f'(\xi)(b-a)$。

??? note "证明"
    **要证**：存在 $\xi\in(a,b)$ 使 $f'(\xi)=\dfrac{f(b)-f(a)}{b-a}$。

    **已知**：定理 3.2（Rolle）；两个可导函数的线性组合仍可导（定理 2.2）。

    **第一步（构造辅助函数）**：令 $F(x)=f(x)-\dfrac{f(b)-f(a)}{b-a}(x-a)$。减去线性项不改变连续性与可导性，目的是把问题改写成 Rolle 的形状。

    **第二步（端点等高）**：$F(a)=f(a)$，$F(b)=f(b)-[f(b)-f(a)]=f(a)$，故 $F(a)=F(b)$，Rolle 的三个条件齐备。

    **第三步（用 Rolle 并移项）**：取定理 3.2 给出的 $\xi$，有 $0=F'(\xi)=f'(\xi)-\dfrac{f(b)-f(a)}{b-a}$，移项即得结论。

    **结论**：$f(b)-f(a)=f'(\xi)(b-a)$。$\square$

!!! abstract "定理 3.4（Cauchy 中值定理）"
    设 $f,g$ 在 $[a,b]$ 上连续、在 $(a,b)$ 内可导，且 $g'(x)\ne0$，则存在 $\xi\in(a,b)$ 使 $\dfrac{f(b)-f(a)}{g(b)-g(a)}=\dfrac{f'(\xi)}{g'(\xi)}$。

??? note "证明"
    **要证**：存在 $\xi\in(a,b)$ 使上述比值等式成立。

    **已知**：定理 3.2（Rolle）；定理 3.3（Lagrange）；$g'$ 在 $(a,b)$ 内不为零。

    **第一步（先保证分母不为零）**：对 $g$ 用 Lagrange，得 $g(b)-g(a)=g'(\eta)(b-a)\ne0$，故分母合法、比值有意义。

    **第二步（构造消去两端的辅助函数）**：令 $H(x)=\bigl(f(b)-f(a)\bigr)g(x)-\bigl(g(b)-g(a)\bigr)f(x)$，它是 $f,g$ 的线性组合，连续性与可导性都继承。

    **第三步（端点等高并用 Rolle）**：直接代入得 $H(a)=H(b)$；于是存在 $\xi$ 使 $0=H'(\xi)=\bigl(f(b)-f(a)\bigr)g'(\xi)-\bigl(g(b)-g(a)\bigr)f'(\xi)$，两边除以 $\bigl(g(b)-g(a)\bigr)g'(\xi)$（第一步已保证它不为零），得 $\dfrac{f'(\xi)}{g'(\xi)}=\dfrac{f(b)-f(a)}{g(b)-g(a)}$。

    **结论**：比值等式成立。不能先分别用两次 Lagrange 再相除：那样得到的 $\eta$ 与 $\xi$ 一般不是同一个点。$\square$

## 4. 洛必达法则

Cauchy 中值定理把两个函数的差商与导数之比放在一起，取 $x\to x_0$ 就得到洛必达法则：$\frac{0}{0}$ 型极限可以先求导再算。它只是充分条件，用之前要逐条核对未定式、$g'\ne0$ 与导数比极限存在。

!!! abstract "定理 4.1（洛必达法则，0/0 型）"
    设 $x\to x_0$ 时 $f(x)\to0$、$g(x)\to0$；在 $x_0$ 的某去心邻域内 $f,g$ 可导且 $g'(x)\ne0$；若 $\lim_{x\to x_0}\dfrac{f'(x)}{g'(x)}=L$（有限），则 $\lim_{x\to x_0}\dfrac{f(x)}{g(x)}=L$。

??? note "证明"
    **要证**：$\lim_{x\to x_0}\dfrac{f(x)}{g(x)}=L$。

    **已知**：$f,g$ 在 $x_0$ 的极限均为 $0$；在去心邻域内 $f,g$ 可导且 $g'\ne0$；$\lim_{x\to x_0}\frac{f'}{g'}=L$；定理 3.3（Lagrange）、定理 3.4（Cauchy）。

    **第一步（补齐端点的值）**：把 $f,g$ 在 $x_0$ 的值补为 $0$；只改一点不影响极限，且此时 $f,g$ 在 $x_0$ 连续、在相应区间内部可导。

    **第二步（分母合法并用 Cauchy）**：对 $g$ 在 $[x_0,x]$（或 $[x,x_0]$）上用 Lagrange，得 $g(x)-g(x_0)=g'(\eta)(x-x_0)\ne0$；再用 Cauchy，存在 $\xi$ 介于 $x_0$ 与 $x$ 之间，使 $\dfrac{f(x)-f(x_0)}{g(x)-g(x_0)}=\dfrac{f'(\xi)}{g'(\xi)}$，左端就是 $\dfrac{f(x)}{g(x)}$。

    **第三步（令 $x\to x_0$）**：$\xi$ 夹在 $x_0$ 与 $x$ 之间，故 $x\to x_0$ 时 $\xi\to x_0$，右端趋于 $L$，左端也趋于 $L$。

    **结论**：法则成立；未定式、$g'\ne0$、导数比极限存在三个前提须逐条核对（反例见习题 1）。$\square$

## 例题

!!! example "例 5.1（用中值定理证不等式）"
    证明对一切 $x>0$ 有 $\dfrac{x}{1+x}<\ln(1+x)<x$，并求 $\lim_{x\to0}\dfrac{\ln(1+x)}{x}$。

??? note "解答"
    对 $f(t)=\ln(1+t)$ 在 $[0,x]$ 上用定理 3.3，得 $\ln(1+x)-\ln1=\dfrac{x}{1+\xi}$，其中 $0<\xi<x$。由 $1<1+\xi<1+x$ 取倒数再乘 $x>0$，得 $\dfrac{x}{1+x}<\ln(1+x)<x$；$x\in(-1,0)$ 时改在 $[x,0]$ 上用定理 3.3，所得不等式相同。

    三边除以 $x>0$ 得 $\dfrac{1}{1+x}<\dfrac{\ln(1+x)}{x}<1$，由夹逼准则（[极限与连续](single-variable-differential-limits.md) 的定理 1.2）得极限为 $1$；$x<0$ 时除以 $x$ 不等号反向，夹逼仍得 $1$。

!!! example "例 5.2（洛必达法则与等价替换的边界）"
    求 $\lim_{x\to0}\dfrac{\sin x-x\cos x}{x^3}$，并说明为什么不能直接对分子做等价替换。

??? note "解答"
    **洛必达**：分子、分母都趋于零，分母的导数 $3x^2\ne0$（$x\ne0$），可用定理 4.1。分子求导得 $\cos x-(\cos x-x\sin x)=x\sin x$，故原式 $=\lim_{x\to0}\dfrac{x\sin x}{3x^2}=\dfrac13\lim_{x\to0}\dfrac{\sin x}{x}=\dfrac13$（第一个重要极限，[极限与连续](single-variable-differential-limits.md) 的定理 2.1）。

    **为什么不能替换**：由[极限与连续](single-variable-differential-limits.md) 的定义 3.1，$\sin x$ 与 $x\cos x$ 都是 $x$ 的等价无穷小（与 $x$ 之比趋于 $1$），但若各自换成 $x$，分子变成 $x-x=0$，与真实极限矛盾；由上面的计算，$\sin x-x\cos x$ 与 $\frac{x^3}{3}$ 之比趋于 $1$，差的主项是三阶的。[极限与连续](single-variable-differential-limits.md) 的定理 3.1 只允许对乘除因子作等价替换，和差必须先提出主部。

## 习题

1. 求 $\lim_{x\to0}\dfrac{x^2\sin\frac1x}{x}$，并说明为什么不能直接用定理 4.1。
2. 用中值定理证明 $\lvert\arctan a-\arctan b\rvert\le\lvert a-b\rvert$，并指出等号何时成立。
3. 设 $f$ 在 $[a,b]$ 上连续、在 $(a,b)$ 内可导且 $f'(x)=0$ 于 $(a,b)$ 处处成立，证明 $f$ 在 $[a,b]$ 上为常数。

??? note "习题答案"
    **1.** 原式 $=\lim_{x\to0}x\sin\frac1x=0$，由 $\lvert\sin\frac1x\rvert\le1$ 与夹逼准则（[极限与连续](single-variable-differential-limits.md) 的定理 1.2）即得。分子、分母都趋于零，但分子在 $x\ne0$ 的导数为 $2x\sin\frac1x-\cos\frac1x$，与分母导数 $1$ 之比在 $x\to0$ 时没有极限，定理 4.1 的前提不满足，故不能直接用。

    **2.** 设 $b<a$。对 $f(t)=\arctan t$ 在 $[b,a]$ 上用定理 3.3，存在 $\xi\in(b,a)$ 使 $\arctan a-\arctan b=\dfrac{a-b}{1+\xi^2}$。由 $1+\xi^2\ge1$ 得 $\dfrac{1}{1+\xi^2}\le1$，故 $\lvert\arctan a-\arctan b\rvert\le\lvert a-b\rvert$。等号只在 $a=b$ 时成立：令 $g(x)=x-\arctan x$，则 $g'(x)=\dfrac{x^2}{1+x^2}$ 在 $x\ne0$ 处为正；若 $a>b$ 且 $b\ge0$（或 $a\le0$），在 $[b,a]$ 上用定理 3.3 得 $g(a)>g(b)$，若 $b<0<a$，分别在 $[b,0]$、$[0,a]$ 上用定理 3.3 得 $g(0)>g(b)$、$g(a)>g(0)$，同样 $g(a)>g(b)$，于是 $\arctan a-\arctan b<a-b$；$a<b$ 同理。

    **3.** 任取 $x_1<x_2$ 于 $[a,b]$，对 $f$ 在 $[x_1,x_2]$ 上用定理 3.3，存在 $\xi\in(x_1,x_2)$ 使 $f(x_2)-f(x_1)=f'(\xi)(x_2-x_1)$。由已知 $f'(\xi)=0$，故 $f(x_2)=f(x_1)$；$x_1,x_2$ 任意，故 $f$ 在 $[a,b]$ 上是常数（端点处只用连续性，不需要可导）。

## 相关页面

- [一元函数微分学](single-variable-differential.md)：整组页面的概览与阅读顺序。
- [极限与连续](single-variable-differential-limits.md)：本页的前置，极限法则、连续定义与最值定理都在那里。
- [Taylor 展开与极值](single-variable-differential-taylor.md)：把一次替代升级成 $n$ 次，并用导数符号读出图象形状。
- [一元函数积分学](single-variable-integral.md)：把求导反过来得到原函数与定积分。
- [微积分](index.md)：本区目录与全部页面的阅读顺序。
