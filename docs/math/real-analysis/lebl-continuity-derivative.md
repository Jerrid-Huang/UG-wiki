# 连续与导数

连续把「函数值随自变量一起变」写成 $\varepsilon$-$\delta$ 语言，$[a,b]$ 上的连续函数因此有界、取到最值、取遍中间值；导数刻画「局部像直线」，中值定理把局部信息升级为整体结论，Taylor 定理再推到高阶。本页先讲函数极限、连续与闭区间上的整体性质，再讲一致连续，最后讲导数、中值定理与 Taylor 展开。

!!! tip "前置与后续"
    - 前置：[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的 $\varepsilon$-$N$ 语言、Bolzano–Weierstrass 定理与单调收敛定理。
    - 后续：[Riemann 积分](lebl-integral.md) 用连续性与介值定理证明可积；[非线性方程求根](../numerical-analysis/nonlinear-equations.md) 的二分法与 Newton 法分别来自介值定理与 Taylor 展开。

## 1. 函数极限与连续

数列的极限只关心下标趋于无穷，函数的极限还要说明 $x$ 从何处靠近 $c$；先排除「$x$ 根本无法靠近 $c$」的情形。

!!! abstract "定义 1.1（聚点与函数极限）"
    设 $S\subset\mathbb{R}$、$x\in\mathbb{R}$。若对每个 $\varepsilon>0$ 有 $(x-\varepsilon,x+\varepsilon)\cap(S\setminus\{x\})\ne\varnothing$，称 $x$ 为 $S$ 的**聚点**（cluster point）。设 $f:S\to\mathbb{R}$、$c$ 是 $S$ 的聚点；若存在 $L\in\mathbb{R}$，使对每个 $\varepsilon>0$ 存在 $\delta>0$，当 $x\in S$、$0<|x-c|<\delta$ 时 $|f(x)-L|<\varepsilon$，则称 $f$ 在 $c$ 处有**极限** $L$，记作 $\lim_{x\to c}f(x)=L$。

!!! abstract "定义 1.2（连续）"
    设 $S\subset\mathbb{R}$、$c\in S$、$f:S\to\mathbb{R}$。若对每个 $\varepsilon>0$ 存在 $\delta>0$，使 $x\in S$ 且 $|x-c|<\delta$ 时 $|f(x)-f(c)|<\varepsilon$，称 $f$ 在 $c$ **连续**；若 $f$ 在 $S$ 的每一点连续，称 $f$ 在 $S$ 上连续。它只要求 $x=c$ 处的取值与邻近取值相容，不要求 $c$ 是聚点。

!!! abstract "命题 1.1（连续性的序列刻画）"
    设 $f:S\to\mathbb{R}$、$c\in S$。$f$ 在 $c$ 连续，当且仅当对每个满足 $x_n\in S$、$\lim_{n\to\infty}x_n=c$ 的数列都有 $\lim_{n\to\infty}f(x_n)=f(c)$。

??? note "证明"
    **要证**：等价性。

    **已知**：定义 1.2；[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的定义 1.1。

    **第一步（连续推出数列）**：任给 $\varepsilon>0$，取定义 1.2 的 $\delta>0$；由 $x_n\to c$ 取 $N$ 使 $n\ge N$ 时 $|x_n-c|<\delta$，故 $|f(x_n)-f(c)|<\varepsilon$。

    **第二步（逆否）**：若 $f$ 在 $c$ 不连续，则存在 $\varepsilon>0$，对每个 $\delta>0$ 有 $x\in S$ 使 $|x-c|<\delta$ 且 $|f(x)-f(c)|\ge\varepsilon$；取 $\delta=1/n$ 得 $x_n\in S$，则 $x_n\to c$ 而 $f(x_n)\not\to f(c)$。

    **结论**：等价性成立。$\square$

## 2. 闭区间上的整体性质

开区间上的连续函数可以无界、可以不取最值；$[a,b]$ 的「有界闭」把这两种病都治好。三条定理的证明同出一辙：造一列点，用 Bolzano–Weierstrass 抽出收敛子列，再由命题 1.1 取极限。

!!! abstract "定理 2.1（有界性定理）"
    设 $f:[a,b]\to\mathbb{R}$ 连续，则 $f$ 在 $[a,b]$ 上有界。

??? note "证明"
    **要证**：$f$ 有界。

    **已知**：[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的定理 3.1；命题 1.1。

    **第一步（反设无界）**：对每个 $n$ 取 $x_n\in[a,b]$ 使 $|f(x_n)|\ge n$。

    **第二步（抽收敛子列）**：由 Bolzano–Weierstrass 定理有子列 $x_{n_i}\to x$；又 $a\le x_{n_i}\le b$，故 $x\in[a,b]$。

    **第三步（连续性给出矛盾）**：由命题 1.1，$f(x_{n_i})\to f(x)$，故 $\{f(x_{n_i})\}$ 有界；但 $|f(x_{n_i})|\ge n_i\ge i$ 无界，矛盾。

    **结论**：$f$ 在 $[a,b]$ 上有界。$\square$

!!! abstract "定理 2.2（最值定理）"
    设 $f:[a,b]\to\mathbb{R}$ 连续，则 $f$ 在 $[a,b]$ 上取到最大值与最小值，即存在 $x,y\in[a,b]$ 使 $f(x)=\inf f([a,b])$、$f(y)=\sup f([a,b])$。

??? note "证明"
    **要证**：最值被取到。

    **已知**：定理 2.1；[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的定理 3.1；命题 1.1。

    **第一步（造逼近上确界的数列）**：令 $M=\sup f([a,b])$。对每个 $n$，$M-1/n$ 不是上界，故有 $y_n\in[a,b]$ 使 $f(y_n)>M-1/n$。

    **第二步（抽子列）**：由 Bolzano–Weierstrass 定理有子列 $y_{n_i}\to y\in[a,b]$。

    **第三步（连续性取极限）**：由命题 1.1，$f(y)=\lim_i f(y_{n_i})\ge M$；又 $f(y)\le M$，故 $f(y)=M$。对 $\inf$ 同理。

    **结论**：最值均被取到。$\square$

!!! abstract "定理 2.3（介值定理）"
    设 $f:[a,b]\to\mathbb{R}$ 连续，$y$ 严格介于 $f(a)$ 与 $f(b)$ 之间，则存在 $c\in(a,b)$ 使 $f(c)=y$。

??? note "证明"
    **要证**：方程 $f(c)=y$ 在 $(a,b)$ 内有解。

    **已知**：[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的定理 2.1（单调收敛定理）；命题 1.1。

    **第一步（化归到变号）**：令 $g(x)=f(x)-y$，必要时用 $-g$ 代替 $g$，可设 $g(a)<0<g(b)$。

    **第二步（二分构造区间套）**：令 $a_1=a$、$b_1=b$。若 $g\big(\frac{a_n+b_n}{2}\big)\ge0$，令 $a_{n+1}=a_n$、$b_{n+1}=\frac{a_n+b_n}{2}$；否则令 $a_{n+1}=\frac{a_n+b_n}{2}$、$b_{n+1}=b_n$。归纳得 $g(a_n)<0\le g(b_n)$ 且 $b_n-a_n=\frac{b-a}{2^{n-1}}$。

    **第三步（取极限）**：$\{a_n\}$ 单调递增有上界，由单调收敛定理收敛到 $c$，且 $b_n\to c$、$c\in[a,b]$；由命题 1.1，$g(a_n)<0$ 与 $g(b_n)\ge0$ 给出 $g(c)\le0$ 与 $g(c)\ge0$，故 $g(c)=0$。

    **结论**：$f(c)=y$。$\square$

有界闭与连续都不能去掉：$(0,1)$ 上 $1/x$ 连续但无界、不取 $1/2$；$[0,1]$ 上 $f(0)=0$、$f(x)=1/x$ 不连续且无界。

!!! abstract "推论 2.1（奇次多项式有实根）"
    设 $p$ 是奇次实系数多项式，则存在 $x\in\mathbb{R}$ 使 $p(x)=0$。

??? note "证明"
    **要证**：存在零点。

    **第一步（两端异号）**：设 $p(x)=a_nx^n+\cdots+a_0$、$n$ 为奇数、$a_n\ne0$；则 $x\to\pm\infty$ 时 $p(x)$ 的符号由 $a_nx^n$ 决定，两端符号相反。

    **第二步（用介值定理）**：取 $R>0$ 充分大使 $p(-R)$ 与 $p(R)$ 异号，在 $[-R,R]$ 上用定理 2.3。

    **结论**：奇次多项式必有实根。$\square$

## 3. 一致连续

连续性的 $\delta$ 可以依赖点 $c$；一致连续要求同一个 $\delta$ 对所有点有效。这个区别在 $[a,b]$ 上消失，在开区间或 $\mathbb{R}$ 上却是本质的。

!!! abstract "定义 3.1（一致连续）"
    设 $S\subset\mathbb{R}$、$f:S\to\mathbb{R}$。若对每个 $\varepsilon>0$ 存在 $\delta>0$，使 $x,c\in S$ 且 $|x-c|<\delta$ 时 $|f(x)-f(c)|<\varepsilon$，称 $f$ 在 $S$ 上**一致连续**（uniformly continuous）。

!!! abstract "命题 3.1（连续不蕴含一致连续）"
    $f(x)=1/x$ 在 $(0,1)$ 上连续，但不一致连续。

??? note "证明"
    **要证**：$f$ 连续，且不一致连续。

    **第一步（连续性）**：任给 $\varepsilon>0$、$c\in(0,1)$。当 $|x-c|<c/2$ 时 $|1/x-1/c|<\frac{2|x-c|}{c^2}$，取 $\delta=\min\{\frac c2,\frac{c^2\varepsilon}{2}\}$ 得连续。

    **第二步（造两列）**：取 $n\ge2$，$x_n=1/n$、$y_n=1/(n+1)$：$|x_n-y_n|=\frac1{n(n+1)}\to0$，而 $|f(x_n)-f(y_n)|=1$。

    **第三步（否定一致连续）**：取 $\varepsilon=1$。任何 $\delta>0$ 都有 $n\ge2$ 使 $|x_n-y_n|<\delta$，而函数值差为 $1$，故不存在定义 3.1 中的 $\delta$。

    **结论**：连续不蕴含一致连续。$\square$

!!! abstract "定理 3.1（闭区间上连续即一致连续）"
    设 $f:[a,b]\to\mathbb{R}$ 连续，则 $f$ 在 $[a,b]$ 上一致连续。

??? note "证明"
    **要证**：存在只依赖 $\varepsilon$ 的 $\delta$。

    **已知**：[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的定理 3.1；命题 1.1。

    **第一步（反设并取两列）**：反设存在 $\varepsilon>0$，对每个 $n$ 取 $x_n,y_n\in[a,b]$ 使 $|x_n-y_n|<1/n$ 且 $|f(x_n)-f(y_n)|\ge\varepsilon$。

    **第二步（抽子列并夹住另一列）**：由 Bolzano–Weierstrass 定理有子列 $x_{n_k}\to c\in[a,b]$，且 $|y_{n_k}-c|\le|y_{n_k}-x_{n_k}|+|x_{n_k}-c|$ 故 $y_{n_k}\to c$。

    **第三步（连续性矛盾）**：由命题 1.1，$f(x_{n_k})$、$f(y_{n_k})\to f(c)$，故 $|f(x_{n_k})-f(y_{n_k})|\to0$，与 $\ge\varepsilon$ 矛盾。

    **结论**：$f$ 在 $[a,b]$ 上一致连续。$\square$

## 4. 导数与中值定理

导数把「局部像直线」写成差商的极限；中值定理把导数在某点的值与被比较的两点之差绑在一起，是本页最有用的桥梁。

!!! abstract "定义 4.1（导数）"
    设 $I$ 为区间、$f:I\to\mathbb{R}$、$c\in I$。若极限 $\lim_{x\to c}\frac{f(x)-f(c)}{x-c}$ 存在，称 $f$ 在 $c$ **可导**，该极限称为**导数**，记作 $f'(c)$；若 $f$ 在 $I$ 上每点可导，称 $f$ 在 $I$ 上可导。

!!! abstract "命题 4.1（可导蕴含连续）"
    若 $f:I\to\mathbb{R}$ 在 $c\in I$ 可导，则 $f$ 在 $c$ 连续。

??? note "证明"
    **要证**：$f$ 在 $c$ 连续。

    **第一步（改写增量）**：对 $x\ne c$ 有 $f(x)-f(c)=\frac{f(x)-f(c)}{x-c}\cdot(x-c)$。

    **第二步（取极限）**：由定义 4.1，右端两个因子分别趋于 $f'(c)$ 与 $0$，故 $f(x)-f(c)\to0$。

    **结论**：$f$ 在 $c$ 连续。$\square$

!!! abstract "定理 4.1（Rolle 定理）"
    设 $f:[a,b]\to\mathbb{R}$ 连续、在 $(a,b)$ 上可导且 $f(a)=f(b)$，则存在 $c\in(a,b)$ 使 $f'(c)=0$。

??? note "证明"
    **要证**：区间内部有导数为零的点。

    **第一步（最值的位置）**：由定理 2.2，$f$ 取到最大值 $M$ 与最小值 $m$。若 $f$ 非常数，则 $M>f(a)$ 或 $m<f(a)$，相应极值点在内部；若 $f$ 为常数，任取 $c\in(a,b)$。

    **第二步（内部极值点导数为零）**：设 $c$ 为内部最大值点。$x>c$ 时差商 $\le0$，$x<c$ 时差商 $\ge0$，令 $x\to c^\pm$ 得 $f'(c)\le0$ 与 $f'(c)\ge0$，故 $f'(c)=0$；最小值点同理。

    **结论**：$f'$ 在 $(a,b)$ 内有零点。$\square$

端点相等与内部可导都不可省：$f(x)=x$ 在 $[0,1]$ 上 $f'\equiv1$；$f(x)=|x|$ 在 $[-1,1]$ 上端点相等但 $0$ 处不可导。

!!! abstract "定理 4.2（中值定理）"
    设 $f:[a,b]\to\mathbb{R}$ 连续、在 $(a,b)$ 上可导，则存在 $c\in(a,b)$ 使 $f(b)-f(a)=f'(c)(b-a)$。

??? note "证明"
    **要证**：存在 $c$ 使导数等于割线斜率。

    **第一步（减去割线）**：令 $g(x)=f(x)-f(a)-\frac{f(b)-f(a)}{b-a}(x-a)$，则 $g(a)=g(b)=0$，且 $g$ 连续、在 $(a,b)$ 上可导。

    **第二步（用 Rolle）**：由定理 4.1 得 $c\in(a,b)$ 使 $g'(c)=0$；又 $g'(c)=f'(c)-\frac{f(b)-f(a)}{b-a}$，即得结论。

    **结论**：$f(b)-f(a)=f'(c)(b-a)$。$\square$

于是 $f'=0$ 时 $f$ 为常数，$f'>0$ 时严格递增。

## 5. Taylor 定理

中值定理可以读成「$n=0$ 的 Taylor 定理」：用 $0$ 次多项式近似，误差恰是 $f'(c)$ 乘上距离。Taylor 定理把这件事推到 $n$ 阶，「用多项式模仿函数」于是有了可计算的误差项。

!!! abstract "定义 5.1（Taylor 多项式）"
    设 $f$ 在 $x_0$ 处 $n$ 次可导，称

    $$P_n(x)=\sum_{k=0}^{n}\frac{f^{(k)}(x_0)}{k!}(x-x_0)^k$$

    为 $f$ 在 $x_0$ 处的 $n$ 次 **Taylor 多项式**；它在 $x_0$ 处与 $f$ 有相同的 $0,1,\dots,n$ 阶导数。

!!! abstract "定理 5.1（Taylor 定理）"
    设 $f$ 在 $[a,b]$ 上有 $n$ 个连续导数、在 $(a,b)$ 上 $n+1$ 阶可导，$x_0\ne x$ 且都属于 $[a,b]$，则存在介于 $x_0$ 与 $x$ 之间的 $c$ 使

    $$f(x)=P_n(x)+\frac{f^{(n+1)}(c)}{(n+1)!}(x-x_0)^{n+1}.$$

    右端第二项称为 **Lagrange 余项**。

??? note "证明"
    **要证**：余项可以写成 $\frac{f^{(n+1)}(c)}{(n+1)!}(x-x_0)^{n+1}$。

    **第一步（用 $M$ 参数化）**：取 $M$ 使 $f(x)=P_n(x)+M(x-x_0)^{n+1}$，并令 $g(s)=f(s)-P_n(s)-M(s-x_0)^{n+1}$。

    **第二步（$g$ 的零点）**：由定义 5.1，$g(x_0)=g'(x_0)=\cdots=g^{(n)}(x_0)=0$，又 $g(x)=0$。

    **第三步（反复用 Rolle）**：在 $x_0$ 与 $x$ 之间对 $g,g',\dots,g^{(n)}$ 依次用定理 4.1，得 $c$ 使 $g^{(n+1)}(c)=0$；而 $g^{(n+1)}(s)=f^{(n+1)}(s)-(n+1)!M$，故 $M=\frac{f^{(n+1)}(c)}{(n+1)!}$。

    **结论**：Taylor 公式成立。$\square$

!!! abstract "命题 5.1（二阶导数判别法）"
    设 $f:(a,b)\to\mathbb{R}$ 二阶连续可导、$x_0\in(a,b)$、$f'(x_0)=0$、$f''(x_0)>0$，则 $f$ 在 $x_0$ 取严格极小值。

??? note "证明"
    **要证**：$x_0$ 为严格极小点。

    **第一步（保号）**：由 $f''$ 连续，存在 $\delta>0$ 使 $|x-x_0|<\delta$ 时 $f''(x)>0$。

    **第二步（Taylor 展开）**：由定理 5.1（$n=1$），存在 $c$ 介于 $x_0$ 与 $x$ 之间使 $f(x)=f(x_0)+\frac{f''(c)}{2}(x-x_0)^2$。

    **第三步（判号）**：$f''(c)>0$ 且 $(x-x_0)^2>0$，故 $f(x)>f(x_0)$。

    **结论**：$x_0$ 为严格极小点；$f''(x_0)<0$ 时同理。$\square$

## 例题

!!! example "例 1（介值定理、Rolle 定理与二分法）"
    证明 $x^3+x-1=0$ 在 $(0,1)$ 内恰有一个根，并用二分法给出误差小于 $0.1$ 的近似。

??? note "解答"
    **目标**：证明根存在唯一，并求误差小于 $0.1$ 的近似。

    **第一步（存在性）**：令 $f(x)=x^3+x-1$。$f(0)=-1<0<f(1)=1$，由定理 2.3 在 $(0,1)$ 内有根。

    **第二步（唯一性）**：若有两根 $x_1<x_2$，由定理 4.1 存在 $c\in(x_1,x_2)$ 使 $f'(c)=0$；但 $f'(x)=3x^2+1>0$，矛盾。

    **第三步（二分与误差）**：由 $f(0.5)=-0.375$、$f(0.75)=0.171875$、$f(0.625)=-0.130859$ 知根在 $(0.625,0.75)$。取中点 $0.6875$，误差不超过半区间长 $0.0625<0.1$。$\square$

!!! example "例 2（中值定理证一致连续）"
    证明对一切 $x,y\in\mathbb{R}$ 有 $|\sin x-\sin y|\le|x-y|$，并由此说明 $\sin$ 在 $\mathbb{R}$ 上一致连续。

??? note "解答"
    **目标**：用中值定理验证定义 3.1。

    **第一步（$\sin$ 的情形）**：$x=y$ 时两边为 $0$；设 $x<y$，由定理 4.2 存在 $c\in(x,y)$ 使 $\sin y-\sin x=\cos c\,(y-x)$，故 $|\sin y-\sin x|\le|y-x|$。

    **第二步（一致连续）**：给定 $\varepsilon>0$ 取 $\delta=\varepsilon$，当 $|x-y|<\delta$ 时 $|\sin x-\sin y|<\varepsilon$，正是定义 3.1。$\square$

!!! example "例 3（Taylor 余项估计数值误差）"
    用三次 Taylor 多项式估计 $e^{0.1}$，并给出误差上界。

??? note "解答"
    **目标**：写出 $P_3$，用 Lagrange 余项估计误差。

    **第一步（写出多项式）**：取 $x_0=0$、$x=0.1$，$f(x)=e^x$ 的各阶导数都是 $e^x$，故 $P_3(0.1)=1+0.1+\frac{0.1^2}{2}+\frac{0.1^3}{6}=1.1051666\ldots$。

    **第二步（估计余项）**：由定理 5.1，存在 $c\in(0,0.1)$ 使余项 $R_3=f(0.1)-P_3(0.1)=\frac{e^c}{24}(0.1)^4$；因 $e^c<e^{0.1}<1.11$，得 $|R_3|<\frac{1.11\times10^{-4}}{24}<4.7\times10^{-6}$。$\square$

## 习题

1. 证明 $f(x)=x^2$ 在 $[-1,1]$ 上一致连续，但在 $\mathbb{R}$ 上不一致连续。
2. 对 $f(x)=x^3$ 在 $[0,2]$ 上求中值定理中的 $c$，并解释为什么定理只断言 $c$ 存在而不断言唯一。
3. 用 Taylor 定理证明：对一切 $x\ge0$ 有 $e^x\ge1+x+\frac{x^2}{2}$。

??? note "习题答案"
    **1.** 在 $[-1,1]$ 上 $|x^2-y^2|\le2|x-y|$，取 $\delta=\varepsilon/2$；在 $\mathbb{R}$ 上取 $x_n=n$、$y_n=n+1/n$，则 $|x_n-y_n|\to0$ 而 $|x_n^2-y_n^2|\ge2$，故不一致连续。

    **2.** $\frac{f(2)-f(0)}{2}=4$，$f'(c)=3c^2=4$ 得 $c=2/\sqrt3\in(0,2)$；一般函数同一割线斜率可能在多处取到，定理只断言存在。

    **3.** 在 $[0,x]$ 上用定理 5.1（$n=2$，$x_0=0$）：$e^x=1+x+\frac{x^2}{2}+\frac{e^c}{6}x^3$，$c\in(0,x)$；余项非负，故得结论。

## 相关页面

- [实数、序列与级数](lebl-reals-sequences.md)：实数与数列线的入口。
- [数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md)：Bolzano–Weierstrass 与单调收敛定理。
- [Riemann 积分](lebl-integral.md)：用连续性与介值定理证明可积。
- [R 的拓扑与连续函数](hunter-topology.md)：连续性与整体性质按开集、紧性重讲。
- [非线性方程求根](../numerical-analysis/nonlinear-equations.md)：二分法与 Newton 法。
- [牛顿法](../opt/newton.md)：一阶 Taylor 迭代。
- [梯度下降法](../opt/gradient-descent.md)：导数与中值定理型估计的应用。
