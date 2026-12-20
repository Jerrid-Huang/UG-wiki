# 导数与中值定理

导数把「一点附近的斜率」变成可计算的对象：差商取极限。可它只描述一点，要把局部信息换成整段结论，就需要中值定理——Fermat、Rolle、Lagrange、Cauchy 四个结论串成一条链，最后一步把 $\frac{0}{0}$ 型极限变成导数之比，这就是洛必达法则。

!!! tip "前置与后续"
    前置：极限的四则运算法则、连续的定义与等价无穷小都在[极限与连续](single-variable-differential-limits.md)，本页的证明会反复引用那里的定义 1.1、定理 1.1 与定理 5.1。后续：把线性替代升级成 $n$ 次多项式见[Taylor 展开与极值](single-variable-differential-taylor.md)；把求导法则反过来解方程见[一阶常微分方程](../ode/ode-first-order.md)；整组页面的地图在[一元函数微分学](single-variable-differential.md)。

## 1. 导数与微分

差商过 $(x_0,f(x_0))$ 与 $(x_0+\Delta x,f(x_0+\Delta x))$ 两点，让第二点滑向第一点，割线就变成切线。微分的说法更接近用处——把增量拆成一个线性主部加一个高阶小量，主部就是那条直线的方程；两种说法在可导处给出同一个数。

!!! abstract "定义 1.1（导数与单侧导数）"
    若 $f'(x_0)=\lim_{\Delta x\to0}\dfrac{f(x_0+\Delta x)-f(x_0)}{\Delta x}$ 存在，称 $f$ 在 $x_0$ **可导**，该极限为**导数**。差商过 $(x_0,f(x_0))$ 与 $(x_0+\Delta x,f(x_0+\Delta x))$ 两点，故导数是割线斜率的极限。把差商分别限制在 $\Delta x>0$ 与 $\Delta x<0$ 上取极限，得到右导数 $f'_+(x_0)$ 与左导数 $f'_-(x_0)$；可导等价于二者存在且相等。

!!! abstract "定理 1.1（可导蕴含连续）"
    若 $f$ 在 $x_0$ 可导，则 $f$ 在 $x_0$ 连续。

??? note "证明"
    **要证**：$\lim_{x\to x_0}f(x)=f(x_0)$。
    
    **已知**：$f'(x_0)$ 存在（定义 1.1）；乘积法则与 $\lim_{x\to x_0}(x-x_0)=0$（[极限与连续](single-variable-differential-limits.md)的定理 1.1）。
    
    **第一步（增量写成差商乘增量）**：对 $x\ne x_0$ 有恒等式 $f(x)-f(x_0)=\dfrac{f(x)-f(x_0)}{x-x_0}\cdot(x-x_0)$，这一步只做乘除，不假设任何极限。
    
    **第二步（两边取极限）**：右端两个因子分别趋于 $f'(x_0)$ 与 $0$，乘积法则给出 $f(x)-f(x_0)\to f'(x_0)\cdot0=0$，即 $f(x)\to f(x_0)$。
    
    **结论**：可导推出连续。逆命题不成立：$f(x)=\lvert x\rvert$ 在 $0$ 连续，但 $f'_-(0)=-1$、$f'_+(0)=1$ 不相等。$\square$

!!! abstract "定义 1.2（微分与一阶形式不变性）"
    若增量可写成 $\Delta y=f(x_0+\Delta x)-f(x_0)=A\,\Delta x+o(\Delta x)$，其中 $A$ 与 $\Delta x$ 无关，称 $f$ 在 $x_0$ **可微**，主部记作 $\mathrm{d}y=A\,\Delta x$。一元情形可微与可导等价且 $A=f'(x_0)$：把上式除以 $\Delta x$ 得 $\frac{\Delta y}{\Delta x}=A+o(1)\to A$，这是「可微推可导」；反向把主部取成 $f'(x_0)\Delta x$，此时 $\Delta y-f'(x_0)\Delta x=\varepsilon\Delta x$，其中 $\varepsilon=\frac{\Delta y}{\Delta x}-f'(x_0)\to0$，余项确是 $o(\Delta x)$。取 $y=x$ 得 $\mathrm{d}x=\Delta x$，于是 $\mathrm{d}y=f'(x)\mathrm{d}x$；复合时无论 $x$ 是自变量还是中间变量，这个式子形状都不变，称为**一阶微分形式不变性**。

## 2. 链式法则与高阶导数

复合是函数最常见的构造方式，链式法则说「外层导数乘内层导数」。它有一个常被写坏的证明：直接对差商做除法时，内层函数在附近取常值会让分母为零，正确的做法是在内层点上补一个连续函数，把差商改写成乘积。

!!! abstract "定理 2.1（链式法则）"
    设 $u=g(x)$ 在 $x_0$ 可导、$y=f(u)$ 在 $u_0=g(x_0)$ 可导，则复合函数在 $x_0$ 可导，且 $(f\circ g)'(x_0)=f'(u_0)\,g'(x_0)$。

??? note "证明"
    **要证**：$\lim_{x\to x_0}\dfrac{f(g(x))-f(g(x_0))}{x-x_0}=f'(u_0)g'(x_0)$，这里 $u_0=g(x_0)$。
    
    **已知**：$f'(u_0)=\lim_{u\to u_0}\frac{f(u)-f(u_0)}{u-u_0}$ 存在（定义 1.1）；$g'(x_0)$ 存在；[极限与连续](single-variable-differential-limits.md)的定理 1.1 给出的乘积法则。
    
    **第一步（在 $u_0$ 处补定义）**：令 $\varphi(u)=\dfrac{f(u)-f(u_0)}{u-u_0}$（$u\ne u_0$）、$\varphi(u_0)=f'(u_0)$。则 $\varphi$ 在 $u_0$ 连续，且对一切 $u$ 成立 $f(u)-f(u_0)=\varphi(u)(u-u_0)$（$u=u_0$ 时两端都是 $0$）。
    
    **第二步（代入并除 $x-x_0$）**：取 $u=g(x)$，得 $\dfrac{f(g(x))-f(g(x_0))}{x-x_0}=\varphi(g(x))\cdot\dfrac{g(x)-g(x_0)}{x-x_0}$。此处不需要假设 $g(x)\ne g(x_0)$：若直接对差商做除法，$g$ 在 $x_0$ 附近取常值时就会出现分母为零的情形，补定义正是为了绕开它。
    
    **第三步（两因子各自收敛）**：$g$ 可导故连续（定理 1.1），于是 $g(x)\to u_0$，再由 $\varphi$ 连续得 $\varphi(g(x))\to\varphi(u_0)=f'(u_0)$；第二个因子趋于 $g'(x_0)$。
    
    **结论**：乘积的极限为 $f'(u_0)g'(x_0)$。$\square$

其余法则都由定义加链式法则推出：$(uv)'=u'v+uv'$（差商加一项减一项后拆开），$\left(\frac{u}{v}\right)'=\frac{u'v-uv'}{v^2}$（把 $u/v$ 看成 $u\cdot v^{-1}$ 再用链式法则），反函数 $(f^{-1})'(y_0)=\frac{1}{f'(x_0)}$（由 $f(f^{-1}(y))=y$ 两边求导），隐函数对两边同时求导，参数方程 $\frac{\mathrm{d}y}{\mathrm{d}x}=\frac{y'(t)}{x'(t)}$（两个增量相除再取极限）。

!!! abstract "定义 2.1（高阶导数与 Leibniz 公式）"
    $f''=(f')'$，一般 $f^{(n)}=(f^{(n-1)})'$。若 $u,v$ 都 $n$ 阶可导，则 $(uv)^{(n)}=\sum_{k=0}^{n}\binom{n}{k}u^{(k)}v^{(n-k)}$，结构与二项式定理逐项相同：对 $n$ 归纳，每步用一次乘积法则 $(uv)'=u'v+uv'$ 与组合恒等式 $\binom{n}{k}+\binom{n}{k-1}=\binom{n+1}{k}$。

## 3. 微分中值定理

导数只描述一点附近，中值定理把它变成整段的等式：某点的导数恰好等于该段平均变化率。三个定理共用一条链，每一步都只加一个辅助函数：极值点导数为零 → Rolle → Lagrange → Cauchy。

!!! abstract "定理 3.1（Fermat 引理）"
    若 $f$ 在 $x_0$ 取到局部极值且在 $x_0$ 可导，则 $f'(x_0)=0$。

??? note "证明"
    **要证**：$f'(x_0)=0$。
    
    **已知**：$x_0$ 为局部极大点（极小值情形在结论中说明）；$f'(x_0)$ 存在，故左、右导数相等（定义 1.1）。
    
    **第一步（单侧差商定号）**：在该极值点附近，$x>x_0$ 时 $f(x)-f(x_0)\le0$、$x-x_0>0$，差商 $\le0$；$x<x_0$ 时分子仍 $\le0$ 而分母为负，差商 $\ge0$。
    
    **第二步（取单侧极限）**：对上述两段分别取极限得 $f'_+(x_0)\le0$ 与 $f'_-(x_0)\ge0$，而二者都等于 $f'(x_0)$，于是 $0\le f'(x_0)\le0$。
    
    **结论**：$f'(x_0)=0$；极小值情形把两个不等号整体反向，夹逼的结论仍然是 $f'(x_0)=0$。$\square$

!!! abstract "定理 3.2（Rolle 中值定理）"
    设 $f$ 在 $[a,b]$ 连续、在 $(a,b)$ 可导且 $f(a)=f(b)$，则存在 $\xi\in(a,b)$ 使 $f'(\xi)=0$。

??? note "证明"
    **要证**：存在 $\xi\in(a,b)$，$f'(\xi)=0$。
    
    **已知**：闭区间上连续函数取到最大值与最小值（[极限与连续](single-variable-differential-limits.md)的定理 5.1）；定理 3.1（Fermat）；$f(a)=f(b)$。
    
    **第一步（常值情形）**：若 $f$ 在 $[a,b]$ 上恒为常数，任取 $\xi\in(a,b)$ 都有 $f'(\xi)=0$。
    
    **第二步（非常值时找内部极值点）**：记 $M=\max f$、$m=\min f$。非常值意味着 $M>f(a)$ 或 $m<f(a)$；以 $M>f(a)$ 为例，两个端点的值都是 $f(a)$，都不等于 $M$，故 $M$ 必在某个内部点 $\xi\in(a,b)$ 取到。
    
    **第三步（用 Fermat）**：$\xi$ 是内部极值点且 $f$ 在 $\xi$ 可导，由定理 3.1 得 $f'(\xi)=0$。
    
    **结论**：$\xi$ 存在。$\square$

!!! abstract "定理 3.3（Lagrange 中值定理）"
    设 $f$ 在 $[a,b]$ 连续、在 $(a,b)$ 可导，则存在 $\xi\in(a,b)$ 使 $f(b)-f(a)=f'(\xi)(b-a)$，即 $f'(\xi)=\dfrac{f(b)-f(a)}{b-a}$。

??? note "证明"
    **要证**：存在 $\xi\in(a,b)$ 使差商等于该点导数。
    
    **已知**：定理 3.2（Rolle）；两个可导函数的线性组合仍可导。
    
    **第一步（构造辅助函数）**：令 $F(x)=f(x)-\dfrac{f(b)-f(a)}{b-a}(x-a)$。减去一个线性项既不改变可导性也不影响连续性，目的是把问题改写成 Rolle 的形状。
    
    **第二步（端点等高）**：$F(a)=f(a)-0=f(a)$，$F(b)=f(b)-[f(b)-f(a)]=f(a)$，故 $F(a)=F(b)$，Rolle 的三个条件齐备。
    
    **第三步（用 Rolle 再移项）**：取定理 3.2 给出的 $\xi$，有 $0=F'(\xi)=f'(\xi)-\dfrac{f(b)-f(a)}{b-a}$；把第二项移到等号另一侧，得 $f'(\xi)=\dfrac{f(b)-f(a)}{b-a}$。
    
    **结论**：$f(b)-f(a)=f'(\xi)(b-a)$。$\square$

!!! abstract "定理 3.4（Cauchy 中值定理）"
    设 $f,g$ 在 $[a,b]$ 连续、在 $(a,b)$ 可导，且 $g'(x)\ne0$，则存在 $\xi\in(a,b)$ 使 $\dfrac{f(b)-f(a)}{g(b)-g(a)}=\dfrac{f'(\xi)}{g'(\xi)}$。

??? note "证明"
    **要证**：存在 $\xi\in(a,b)$ 使上述比值等式成立。
    
    **已知**：定理 3.2（Rolle）；定理 3.3（Lagrange）；$g'$ 在 $(a,b)$ 内不为零。
    
    **第一步（先保证分母不为零）**：对 $g$ 用 Lagrange，得 $g(b)-g(a)=g'(\eta)(b-a)\ne0$，故分母合法，比值有意义。
    
    **第二步（构造消去两端的辅助函数）**：令 $H(x)=\bigl(f(b)-f(a)\bigr)g(x)-\bigl(g(b)-g(a)\bigr)f(x)$，它是 $f,g$ 的线性组合，连续性与可导性都继承。
    
    **第三步（端点等高，用 Rolle）**：直接代入得 $H(a)=f(b)g(a)-f(a)g(b)=H(b)$；于是存在 $\xi$ 使 $0=H'(\xi)=\bigl(f(b)-f(a)\bigr)g'(\xi)-\bigl(g(b)-g(a)\bigr)f'(\xi)$，两边除以 $\bigl(g(b)-g(a)\bigr)g'(\xi)$（第一步已保证它不为零），得 $\dfrac{f'(\xi)}{g'(\xi)}=\dfrac{f(b)-f(a)}{g(b)-g(a)}$。
    
    **结论**：比值等式成立。这里不能先分别用两次 Lagrange 再相除：那样得到的 $\eta$ 与 $\xi$ 一般不是同一个点，等式就不成立；必须用一个辅助函数、一次 Rolle 把两边的比值固定下来。$\square$

## 4. 洛必达法则

Cauchy 中值定理把两个函数的差商与导数之比放在一起，取 $x\to x_0$ 就得到洛必达法则：$\frac{0}{0}$ 型极限可以先求导再算。它是充分条件，用之前要逐条核对前提，否则会得出错误结论（见习题 1）。

!!! abstract "定理 4.1（洛必达法则，0/0 型）"
    设 $x\to x_0$ 时 $f(x)\to0$、$g(x)\to0$；在 $x_0$ 的去心邻域内 $f,g$ 可导且 $g'(x)\ne0$；若 $\lim_{x\to x_0}\dfrac{f'(x)}{g'(x)}=L$（有限），则 $\lim_{x\to x_0}\dfrac{f(x)}{g(x)}=L$。

??? note "证明"
    **要证**：$\lim_{x\to x_0}\dfrac{f(x)}{g(x)}=L$。
    
    **已知**：$f(x_0)=g(x_0)=0$（补上这点的值后 $f,g$ 在 $x_0$ 连续）；定理 3.4（Cauchy）；$g'\ne0$。
    
    **第一步（补齐端点的值）**：把 $f,g$ 在 $x_0$ 的值补为 $0$。这样在 $[x_0,x]$（或 $[x,x_0]$）上它们连续、内部可导，Cauchy 中值定理的每条前提都能逐条核对上。
    
    **第二步（在 $[x_0,x]$ 上用 Cauchy）**：存在 $\xi$ 介于 $x_0$ 与 $x$ 之间，使 $\dfrac{f(x)-f(x_0)}{g(x)-g(x_0)}=\dfrac{f'(\xi)}{g'(\xi)}$；左端就是 $\dfrac{f(x)}{g(x)}$，故 $\dfrac{f(x)}{g(x)}=\dfrac{f'(\xi)}{g'(\xi)}$。
    
    **第三步（令 $x\to x_0$）**：$\xi$ 被夹在 $x_0$ 与 $x$ 之间，$x\to x_0$ 时 $\xi\to x_0$，右端趋于 $L$，于是左端也趋于 $L$。
    
    **结论**：法则成立。$\frac{\infty}{\infty}$ 型把 $f,g$ 换成 $\frac{1}{g},\frac{1}{f}$ 后同样落回 Cauchy 定理。用之前必须逐条核对三件事：分子分母同趋于零、$g'\ne0$、$\frac{f'}{g'}$ 的极限确实存在；三者缺一就会得出错误结论。$\square$

## 例题

!!! example "例 5.1（用中值定理证不等式）"
    证明对一切 $x>0$ 有 $\dfrac{x}{1+x}<\ln(1+x)<x$，并由此说明 $\ln(1+x)\sim x$。

??? note "解答"
    对 $f(t)=\ln(1+t)$ 在 $[0,x]$ 上用定理 3.3：$\ln(1+x)-\ln1=\dfrac{x}{1+\xi}$，其中 $0<\xi<x$。
    
    因为 $0<\xi<x$，有 $1<1+\xi<1+x$，取倒数得 $\dfrac{1}{1+x}<\dfrac{1}{1+\xi}<1$，三边同乘 $x>0$，得 $\dfrac{x}{1+x}<\ln(1+x)<x$。
    
    夹逼：两端都等于 $x+o(x)$（$\frac{x}{1+x}=x\cdot\frac{1}{1+x}=x(1-x+o(x))$），故 $\ln(1+x)/x\to1$，即 $\ln(1+x)\sim x$。$x<0$ 时三边同乘 $x$ 的不等号反向，结论同样成立。

!!! example "例 5.2（同一极限的两种算法）"
    求 $\lim_{x\to0}\dfrac{\sin x-x\cos x}{x^3}$，并说明为什么不能直接对分子做等价替换。

??? note "解答"
    **洛必达**：分子、分母都趋于零，$g'=3x^2\ne0$（$x\ne0$），可用定理 4.1。分子求导得 $\cos x-(\cos x-x\sin x)=x\sin x$，故原式 $=\lim_{x\to0}\dfrac{x\sin x}{3x^2}=\dfrac{1}{3}\lim_{x\to0}\dfrac{\sin x}{x}=\dfrac{1}{3}$。
    
    **Taylor 对照**：$\sin x-x\cos x=\left(x-\frac{x^3}{6}\right)-\left(x-\frac{x^3}{2}\right)+o(x^3)=\frac{x^3}{3}+o(x^3)$（展开的依据在[Taylor 展开与极值](single-variable-differential-taylor.md)的定理 1.1），除以 $x^3$ 同样得 $\frac{1}{3}$。
    
    **为什么不能替换**：$\sin x\sim x$ 且 $x\cos x\sim x$，直接替换会把分子变成 $x-x=0$。差的主部是 $O(x^3)$，被 $O(x)$ 的等价关系完全掩盖，所以[极限与连续](single-variable-differential-limits.md)的定理 3.1 只允许在乘除因子上替换；这题的正确做法是保留到三阶。

## 习题

1. 求 $\lim_{x\to\infty}\dfrac{x+\sin x}{x}$，并说明为什么这里不能用洛必达法则。
2. 用中值定理证明 $\lvert\arctan a-\arctan b\rvert\le\lvert a-b\rvert$，并指出等号何时成立。
3. 设 $f$ 在 $[a,b]$ 上连续、在 $(a,b)$ 内可导且 $f'(x)=0$ 于 $(a,b)$ 处处成立，证明 $f$ 在 $[a,b]$ 上为常数。

??? note "习题答案"
    1. 先化简 $\dfrac{x+\sin x}{x}=1+\dfrac{\sin x}{x}\to1$，答案是 $1$。分子分母都趋于无穷（属 $\frac{\infty}{\infty}$ 型），但 $\dfrac{f'(x)}{g'(x)}=1+\cos x$ 随 $x$ 在 $0$ 与 $2$ 之间摆动，$x\to\infty$ 时没有极限，定理 4.1 的前提「$\frac{f'}{g'}$ 的极限存在」不满足，法则给不出任何信息；这正好说明洛必达只是充分条件，不是判据。
    
    2. 设 $b<a$。对 $f(t)=\arctan t$ 在 $[b,a]$ 上用定理 3.3，存在 $\xi\in(b,a)$ 使 $\arctan a-\arctan b=\dfrac{a-b}{1+\xi^2}$。由 $1+\xi^2\ge1$ 得 $\dfrac{1}{1+\xi^2}\le1$，故 $\arctan a-\arctan b\le a-b$，即 $\lvert\arctan a-\arctan b\rvert\le\lvert a-b\rvert$。
    
        等号只在 $a=b$ 时出现（两端都是 $0$）。若 $a\ne b$ 而要等号成立，必须中值点满足 $\xi=0$；但令 $g(x)=x-\arctan x$，$g'(x)=\dfrac{x^2}{1+x^2}$ 在 $x\ne0$ 处严格为正：同号时直接用 Lagrange 得中值点不为零，异号（$b<0<a$）时分 $[b,0]$ 与 $[0,a]$ 两段各用一次 Lagrange，两段的中值点都不为零，于是 $g(a)>g(b)$，即 $\arctan a-\arctan b<a-b$ 严格成立。
    
    3. 任取 $x_1<x_2$ 于 $[a,b]$，对 $f$ 在 $[x_1,x_2]$ 上用定理 3.3：存在 $\xi\in(x_1,x_2)$ 使 $f(x_2)-f(x_1)=f'(\xi)(x_2-x_1)$。由已知 $f'(\xi)=0$，故 $f(x_2)=f(x_1)$；$x_1,x_2$ 任意，所以 $f$ 在 $[a,b]$ 上是常数（端点处只用连续性，不需要可导）。

## 相关页面

- [一元函数微分学](single-variable-differential.md)：整组页面的概览与阅读顺序。
- [极限与连续](single-variable-differential-limits.md)：本页的前置，极限法则、连续定义与最值定理都在那里。
- [Taylor 展开与极值](single-variable-differential-taylor.md)：把这一页的一次替代升级成 $n$ 次，并用导数符号读出图象形状。
- [连续性与导数](../real-analysis/lebl-continuity-derivative.md)：连续、可导与单调性的更一般处理。
- [一阶常微分方程](../ode/ode-first-order.md)：把求导法则反过来用，解含 $y'$ 的方程。
- [多元函数微分学](multivariable-differential.md)：把导数换成梯度，中值定理换成沿路径的估计。
- 导数的整体性质与迭代动力学见 [函数极限与连续函数](../analysis/function-limits-continuity.md)、[迭代与混沌](../analysis/iteration-chaos.md)。
