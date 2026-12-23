# 连续与导数

连续把「函数值随自变量一起变」写成 $\varepsilon$-$\delta$ 语言，于是闭区间上的连续函数有界、取到最值并取遍中间值；导数刻画「局部近似为直线」，中值定理把局部信息升级为整体结论，Taylor 定理再把这一想法推到高阶。本页在[实数、序列与级数](lebl-reals-sequences.md) 的主线中承接数列极限，先建立函数极限与连续，再证明闭区间上的三条整体性质，随后讲一致连续，最后给出导数、中值定理与 Taylor 展开。

!!! tip "前置与后续"
    - 前置：[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的确界原理、区间套定理与三角不等式；[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的极限定义、子列性质与 Bolzano–Weierstrass 定理。
    - 后续：[Riemann 积分](lebl-integral.md) 用本页定理 2.2、定理 2.3、定理 3.1 与定理 4.2 证明连续函数可积、积分中值定理与微积分基本定理；[非线性方程求根](../numerical-analysis/nonlinear-equations.md) 的二分法与 Newton 法分别来自本页定理 2.3 与定理 5.1。

以下记 $\mathbb{N}=\{1,2,\ldots\}$，$\varepsilon$ 总表示正实数。

## 1. 函数极限与连续

数列的极限只关心下标趋于无穷，函数的极限还要说明 $x$ 从何处靠近 $c$。先排除「$c$ 根本无法靠近」的情形，再定义连续。

!!! abstract "定义 1.1（聚点与函数极限）"
    设 $S\subset\mathbb{R}$、$x\in\mathbb{R}$。若对每个 $\varepsilon>0$ 存在 $y\in S$ 使 $0<|y-x|<\varepsilon$，则称 $x$ 为 $S$ 的**聚点**（cluster point）。设 $f:S\to\mathbb{R}$、$c$ 是 $S$ 的聚点；若存在 $L\in\mathbb{R}$，使对每个 $\varepsilon>0$ 存在 $\delta>0$，当 $x\in S$ 且 $0<|x-c|<\delta$ 时 $|f(x)-L|<\varepsilon$，则称 $f$ 当 $x\to c$ 时有**极限**（limit）$L$，记作 $\lim_{x\to c}f(x)=L$。

!!! abstract "定义 1.2（连续）"
    设 $S\subset\mathbb{R}$、$c\in S$、$f:S\to\mathbb{R}$。若对每个 $\varepsilon>0$ 存在 $\delta>0$，使 $x\in S$ 且 $|x-c|<\delta$ 时 $|f(x)-f(c)|<\varepsilon$，则称 $f$ 在 $c$ **连续**（continuous）；若 $f$ 在 $S$ 的每一点连续，则称 $f$ 在 $S$ 上连续。这里的 $\delta$ 可以依赖 $c$ 与 $\varepsilon$。

!!! abstract "命题 1.1（连续性的序列刻画）"
    设 $f:S\to\mathbb{R}$、$c\in S$。$f$ 在 $c$ 连续，当且仅当对每个满足 $x_n\in S$、$x_n\to c$ 的数列 $\{x_n\}$，都有 $f(x_n)\to f(c)$。

??? note "证明"
    **要证**：$f$ 在 $c$ 连续当且仅当对每个 $S$ 中收敛到 $c$ 的数列 $\{x_n\}$ 都有 $f(x_n)\to f(c)$。

    **已知**：定义 1.2；极限定义（[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的定义 1.1）；Archimedean 性质（[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的定理 1.1）。

    **第一步（连续推出数列）**：任给 $\varepsilon>0$，由定义 1.2 取 $\delta>0$，使 $x\in S$、$|x-c|<\delta$ 时 $|f(x)-f(c)|<\varepsilon$。若 $x_n\to c$，则存在 $M\in\mathbb{N}$，使 $n\ge M$ 时 $|x_n-c|<\delta$，于是 $n\ge M$ 时 $|f(x_n)-f(c)|<\varepsilon$，即 $f(x_n)\to f(c)$。

    **第二步（逆否）**：若 $f$ 在 $c$ 不连续，则存在 $\varepsilon>0$，使对每个 $\delta>0$ 有 $x\in S$ 满足 $|x-c|<\delta$ 且 $|f(x)-f(c)|\ge\varepsilon$；这样的 $x$ 必不等于 $c$。取 $\delta=1/n$ 得 $x_n\in S$，满足 $|x_n-c|<1/n$ 与 $|f(x_n)-f(c)|\ge\varepsilon$。由 Archimedean 性质，$1/n\to0$，故 $x_n\to c$，但 $f(x_n)$ 不趋于 $f(c)$。

    **结论**：两种表述等价。$\square$

## 2. 闭区间上的整体性质

开区间上的连续函数可以无界，也可以不取最值；$[a,b]$ 的「有界闭」正是排除这两点的条件。三条定理的证明同一思路：先造一列点，用 Bolzano–Weierstrass 定理抽出收敛子列，再由命题 1.1 取极限。

!!! abstract "定理 2.1（有界性定理）"
    设 $a<b$，$f:[a,b]\to\mathbb{R}$ 连续，则 $f$ 在 $[a,b]$ 上有界。

??? note "证明"
    **要证**：存在 $B\in\mathbb{R}$，使 $|f(x)|\le B$ 对一切 $x\in[a,b]$ 成立。

    **已知**：定义 1.2；命题 1.1；Bolzano–Weierstrass 定理（[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的定理 3.1）。

    **第一步（反设无界）**：若 $f$ 在 $[a,b]$ 上无界，则对每个 $n\in\mathbb{N}$ 有 $x_n\in[a,b]$ 使 $|f(x_n)|\ge n$。

    **第二步（抽子列）**：由 Bolzano–Weierstrass 定理，存在子列 $x_{n_i}\to x$；由 $a\le x_{n_i}\le b$ 得 $x\in[a,b]$。

    **第三步（连续性矛盾）**：由命题 1.1，$f(x_{n_i})\to f(x)$，故 $\{f(x_{n_i})\}$ 有界；但 $|f(x_{n_i})|\ge n_i\ge i$，该子列无界，矛盾。

    **结论**：$f$ 在 $[a,b]$ 上有界。$\square$

!!! abstract "定理 2.2（最值定理）"
    设 $a<b$，$f:[a,b]\to\mathbb{R}$ 连续，记 $f([a,b])=\{f(t):t\in[a,b]\}$，则存在 $x,y\in[a,b]$ 使 $f(x)=\sup f([a,b])$、$f(y)=\inf f([a,b])$。

??? note "证明"
    **要证**：$M=\sup f([a,b])$ 与 $m=\inf f([a,b])$ 都被取到。

    **已知**：定理 2.1；命题 1.1；确界原理（[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的定义 1.2）；Bolzano–Weierstrass 定理（[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的定理 3.1）。

    **第一步（逼近上确界）**：由定理 2.1 与确界原理，$M=\sup f([a,b])$ 存在且有限。对每个 $n\in\mathbb{N}$，$M-1/n$ 不是上界，故存在 $z_n\in[a,b]$ 使 $f(z_n)>M-1/n$。

    **第二步（抽子列）**：由 Bolzano–Weierstrass 定理，存在子列 $z_{n_i}\to z$；由 $a\le z_{n_i}\le b$ 得 $z\in[a,b]$。

    **第三步（取极限）**：由命题 1.1，$f(z_{n_i})\to f(z)$。对每个 $\varepsilon>0$，当 $i$ 充分大时 $1/n_i<\varepsilon$，故 $f(z_{n_i})>M-\varepsilon$；若 $f(z)<M$，取 $\varepsilon=(M-f(z))/2$ 便与 $f(z_{n_i})\to f(z)$ 矛盾，故 $f(z)\ge M$。又 $M$ 是上界，故 $f(z)\le M$，于是 $f(z)=M$。

    **结论**：最大值被取到；对 $-f$ 用同样的论证即得最小值也被取到。$\square$

!!! abstract "定理 2.3（介值定理）"
    设 $a<b$，$f:[a,b]\to\mathbb{R}$ 连续，$y$ 严格介于 $f(a)$ 与 $f(b)$ 之间，则存在 $c\in(a,b)$ 使 $f(c)=y$。

??? note "证明"
    **要证**：$g(x):=f(x)-y$ 在 $(a,b)$ 内有零点。

    **已知**：定义 1.2；命题 1.1；区间套定理与 Archimedean 性质（[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的定理 3.1 与定理 1.1）。

    **第一步（化归到变号）**：令 $g(x)=f(x)-y$。由 $g(x)-g(c)=f(x)-f(c)$ 与定义 1.2，$g$ 在 $[a,b]$ 上连续。用 $-g$ 代替 $g$ 不改变零点，故不妨设 $g(a)<0<g(b)$。

    **第二步（二分造区间套）**：令 $I_1=[a,b]$。若 $I_n=[a_n,b_n]$ 满足 $g(a_n)<0\le g(b_n)$，取中点 $m_n=(a_n+b_n)/2$：若 $g(m_n)\ge0$，令 $I_{n+1}=[a_n,m_n]$，否则令 $I_{n+1}=[m_n,b_n]$。归纳得 $I_{n+1}\subset I_n$、$g(a_{n+1})<0\le g(b_{n+1})$，且 $b_n-a_n=(b-a)/2^{n-1}$。

    **第三步（区间套给出公共点）**：由 $2^{n-1}\ge n$ 与 Archimedean 性质，对每个 $\varepsilon>0$ 有 $N\in\mathbb{N}$ 使 $n\ge N$ 时 $b_n-a_n<\varepsilon$，故 $\{I_n\}$ 是区间套。由区间套定理，存在 $c\in\bigcap_n I_n$，且 $a_n,b_n\to c$。

    **第四步（连续性收口）**：由命题 1.1，$g(a_n)\to g(c)$ 且 $g(b_n)\to g(c)$。$g(a_n)<0$ 给出 $g(c)\le0$，$g(b_n)\ge0$ 给出 $g(c)\ge0$，故 $g(c)=0$。又 $g(a)<0<g(b)$，故 $c\ne a,b$，即 $c\in(a,b)$。

    **结论**：存在 $c\in(a,b)$ 使 $f(c)=y$。$\square$

闭区间条件与连续性都不能去掉：$1/x$ 在 $(0,1)$ 上连续但无界，也不取到最大值；在 $[0,1]$ 上令 $f(x)=0$（$x<1/2$）、$f(x)=1$（$x\ge1/2$），则 $f(0)=0$、$f(1)=1$，但 $1/2$ 不在 $f([0,1])$ 中。

## 3. 一致连续

连续性是逐点的：定义 1.2 中的 $\delta$ 可以依赖 $c$ 与 $\varepsilon$。若同一个 $\delta$ 对所有点都有效，就能在整个定义域上统一控制函数值的差；这种性质在闭区间上自动成立。

!!! abstract "定义 3.1（一致连续）"
    设 $S\subset\mathbb{R}$、$f:S\to\mathbb{R}$。若对每个 $\varepsilon>0$ 存在 $\delta>0$，使 $x,y\in S$ 且 $|x-y|<\delta$ 时 $|f(x)-f(y)|<\varepsilon$，则称 $f$ 在 $S$ 上**一致连续**（uniformly continuous）。这里的 $\delta$ 只依赖 $\varepsilon$，不依赖 $x,y$。

!!! abstract "定理 3.1（闭区间上连续即一致连续）"
    设 $a<b$，$f:[a,b]\to\mathbb{R}$ 连续，则 $f$ 在 $[a,b]$ 上一致连续。

??? note "证明"
    **要证**：对每个 $\varepsilon>0$ 存在只依赖 $\varepsilon$ 的 $\delta>0$，使 $x,y\in[a,b]$、$|x-y|<\delta$ 时 $|f(x)-f(y)|<\varepsilon$。

    **已知**：定义 3.1；命题 1.1；Bolzano–Weierstrass 定理（[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的定理 3.1）；三角不等式（[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的定理 2.1）。

    **第一步（反设）**：若 $f$ 不一致连续，则存在 $\varepsilon>0$，使对每个 $n\in\mathbb{N}$ 有 $x_n,y_n\in[a,b]$ 满足 $|x_n-y_n|<1/n$ 且 $|f(x_n)-f(y_n)|\ge\varepsilon$。

    **第二步（抽子列）**：由 Bolzano–Weierstrass 定理，有子列 $x_{n_k}\to c\in[a,b]$。由于 $n_k\ge k$，$|y_{n_k}-x_{n_k}|<1/n_k\le1/k\to0$；又 $|y_{n_k}-c|\le|y_{n_k}-x_{n_k}|+|x_{n_k}-c|$，故 $y_{n_k}\to c$。

    **第三步（连续性矛盾）**：由命题 1.1，$f(x_{n_k})\to f(c)$ 且 $f(y_{n_k})\to f(c)$，于是 $|f(x_{n_k})-f(y_{n_k})|\to0$，与 $|f(x_{n_k})-f(y_{n_k})|\ge\varepsilon$ 矛盾。

    **结论**：$f$ 在 $[a,b]$ 上一致连续。$\square$

闭区间不能换成开区间：$f(x)=1/x$ 在 $(0,1)$ 上连续，取 $x_n=1/n$、$y_n=1/(n+1)$，则 $|x_n-y_n|\to0$ 而 $|f(x_n)-f(y_n)|=1$，故 $f$ 不一致连续。

## 4. 导数与中值定理

导数把「函数在一点附近近似为直线」形式化：差商的极限。中值定理则把某点的导数与两端函数值之差联系起来，是把局部信息变成整体结论的桥梁。

!!! abstract "定义 4.1（导数）"
    设 $I$ 为区间、$f:I\to\mathbb{R}$、$c\in I$。若极限 $\lim_{x\to c}\frac{f(x)-f(c)}{x-c}$ 存在，则称 $f$ 在 $c$ **可导**（differentiable），该极限称为 $f$ 在 $c$ 的**导数**（derivative），记作 $f'(c)$；若 $f$ 在 $I$ 上每点可导，则称 $f$ 在 $I$ 上可导。$c$ 为端点时，上述极限理解为相应的单侧极限。

!!! abstract "命题 4.1（可导蕴含连续）"
    设 $I$ 为区间、$f:I\to\mathbb{R}$ 在 $c\in I$ 可导，则 $f$ 在 $c$ 连续。

??? note "证明"
    **要证**：对每个 $\varepsilon>0$ 存在 $\delta>0$，使 $x\in I$、$|x-c|<\delta$ 时 $|f(x)-f(c)|<\varepsilon$。

    **已知**：定义 1.1、定义 1.2、定义 4.1。

    **第一步（控制差商）**：记 $A=f'(c)$。由定义 4.1 与定义 1.1（取 $\varepsilon=1$），取 $\delta_1>0$，使 $x\in I$、$0<|x-c|<\delta_1$ 时 $\left|\frac{f(x)-f(c)}{x-c}-A\right|<1$，从而 $\left|\frac{f(x)-f(c)}{x-c}\right|<|A|+1$。

    **第二步（乘以距离）**：取 $\delta=\min\{\delta_1,\varepsilon/(|A|+1)\}$。当 $x\in I$、$0<|x-c|<\delta$ 时，$|f(x)-f(c)|\le(|A|+1)|x-c|<\varepsilon$；当 $x=c$ 时 $|f(x)-f(c)|=0$。

    **结论**：$f$ 在 $c$ 连续。$\square$

!!! abstract "定理 4.1（Rolle 定理）"
    设 $a<b$，$f:[a,b]\to\mathbb{R}$ 连续、在 $(a,b)$ 上可导，且 $f(a)=f(b)$，则存在 $c\in(a,b)$ 使 $f'(c)=0$。

??? note "证明"
    **要证**：存在 $c\in(a,b)$ 使 $f'(c)=0$。

    **已知**：定理 2.2；定义 4.1。

    **第一步（定位极值）**：由定理 2.2，$f$ 在 $[a,b]$ 上取到最大值 $M$ 与最小值 $m$。若 $f$ 为常数，任取 $c\in(a,b)$ 即有 $f'(c)=0$；否则 $M>m$，且 $f(a)=f(b)$ 迫使 $M>f(a)$ 或 $m<f(a)$，相应的最值点不在端点，故存在内部极值点 $c$。

    **第二步（内部极值的导数为零）**：设 $c$ 为内部最大值点，最小值点同理。当 $x>c$ 时 $\frac{f(x)-f(c)}{x-c}\le0$，令 $x\to c^+$ 得 $f'(c)\le0$；当 $x<c$ 时该差商 $\ge0$，令 $x\to c^-$ 得 $f'(c)\ge0$，故 $f'(c)=0$。

    **结论**：存在 $c\in(a,b)$ 使 $f'(c)=0$。$\square$

端点值相等与内部可导都不能省：$f(x)=x$ 在 $[0,1]$ 上 $f'\equiv1$；$f(x)=|x|$ 在 $[-1,1]$ 上 $f(-1)=f(1)$，但在 $0$ 处不可导。

!!! abstract "定理 4.2（中值定理）"
    设 $a<b$，$f:[a,b]\to\mathbb{R}$ 连续、在 $(a,b)$ 上可导，则存在 $c\in(a,b)$ 使

    $$f(b)-f(a)=f'(c)(b-a).$$

??? note "证明"
    **要证**：存在 $c\in(a,b)$ 使 $f(b)-f(a)=f'(c)(b-a)$。

    **已知**：定理 4.1；定义 4.1。

    **第一步（减去割线）**：令 $g(x)=f(x)-f(a)-\frac{f(b)-f(a)}{b-a}(x-a)$。因线性函数连续可导，$g$ 在 $[a,b]$ 连续、在 $(a,b)$ 可导，且 $g(a)=g(b)=0$。

    **第二步（用 Rolle 定理）**：由定理 4.1，存在 $c\in(a,b)$ 使 $g'(c)=0$；又 $g'(c)=f'(c)-\frac{f(b)-f(a)}{b-a}$，故 $f'(c)=\frac{f(b)-f(a)}{b-a}$，即 $f(b)-f(a)=f'(c)(b-a)$。

    **结论**：中值定理成立。$\square$

注：由定理 4.2，$f'\equiv0$ 时 $f$ 为常数；$f'>0$ 时对任意 $x<y$ 有 $f(y)-f(x)=f'(c)(y-x)>0$，故 $f$ 严格递增。

## 5. Taylor 定理

中值定理可以看成 $n=0$ 的 Taylor 定理：$f(x)=f(x_0)+f'(c)(x-x_0)$。Taylor 定理把这一展开推到 $n$ 阶，用多项式模仿函数并给出可计算的余项。

!!! abstract "定义 5.1（Taylor 多项式）"
    设 $n\ge0$，$f$ 在 $x_0$ 的某邻域内有直到 $n$ 阶的导数。记 $f^{(k)}$ 为 $k$ 阶导数，约定 $f^{(0)}=f$、$0!=1$。称

    $$P_n(x)=\sum_{k=0}^{n}\frac{f^{(k)}(x_0)}{k!}(x-x_0)^k$$

    为 $f$ 在 $x_0$ 处的 $n$ 次**Taylor 多项式**（Taylor polynomial）；直接计算得 $P_n^{(k)}(x_0)=f^{(k)}(x_0)$（$0\le k\le n$）。

!!! abstract "定理 5.1（Taylor 定理）"
    设 $a<b$，$n\ge0$，$f$ 在 $[a,b]$ 上连续且直到 $n$ 阶的导数连续、在 $(a,b)$ 上有 $n+1$ 阶导数，$x_0,x\in[a,b]$ 且 $x_0\ne x$，则存在严格介于 $x_0$ 与 $x$ 之间的 $c$ 使

    $$f(x)=P_n(x)+\frac{f^{(n+1)}(c)}{(n+1)!}(x-x_0)^{n+1}.$$

    右端第二项称为 **Lagrange 余项**（Lagrange remainder）。

??? note "证明"
    **要证**：存在 $c$ 严格介于 $x_0$ 与 $x$ 之间，使上式成立。

    **已知**：定义 5.1；定理 4.1。

    **第一步（引入参数）**：令 $M=\frac{f(x)-P_n(x)}{(x-x_0)^{n+1}}$，并定义 $g(s)=f(s)-P_n(s)-M(s-x_0)^{n+1}$，则 $g(x)=0$。

    **第二步（$x_0$ 处的高阶零点）**：由定义 5.1，$f^{(k)}(x_0)=P_n^{(k)}(x_0)$ 对 $0\le k\le n$ 成立，而 $(s-x_0)^{n+1}$ 在 $x_0$ 处的 $0,1,\ldots,n$ 阶导数都为零，故 $g(x_0)=g'(x_0)=\cdots=g^{(n)}(x_0)=0$。

    **第三步（反复用 Rolle 定理）**：由 $g(x_0)=g(x)=0$，在以 $x_0$ 与 $x$ 为端点的闭区间上用定理 4.1 得 $g'(c_1)=0$。若已得 $c_k$ 使 $g^{(k)}(c_k)=0$，则由 $g^{(k)}(x_0)=0$ 在以 $x_0$ 与 $c_k$ 为端点的闭区间上再用定理 4.1，得 $g^{(k+1)}(c_{k+1})=0$；对 $k=1,\ldots,n$ 归纳即可，其中每次所需的连续性由 $f$ 的 $n$ 阶导数连续保证，可导性由 $f^{(n+1)}$ 存在保证。最终得到 $g^{(n+1)}(c)=0$，且 $c$ 严格介于 $x_0$ 与 $x$ 之间。

    **第四步（解出 $M$）**：$g^{(n+1)}(s)=f^{(n+1)}(s)-(n+1)!M$，代入 $s=c$ 得 $M=\frac{f^{(n+1)}(c)}{(n+1)!}$，即得所求公式。

    **结论**：Taylor 公式成立。$\square$

## 例题

!!! example "例 1（介值定理、Rolle 定理与二分法）"
    证明 $x^3+x-1=0$ 在 $(0,1)$ 内恰有一个根，并用二分法给出误差小于 $0.1$ 的近似。

??? note "解答"
    **目标**：证明根存在唯一，并求误差小于 $0.1$ 的近似。

    **第一步（存在性）**：令 $f(x)=x^3+x-1$。$f(0)=-1<0<f(1)=1$，由定理 2.3 存在 $c\in(0,1)$ 使 $f(c)=0$。

    **第二步（唯一性）**：若 $0<x_1<x_2<1$ 且 $f(x_1)=f(x_2)=0$，由定理 4.1 存在 $c\in(x_1,x_2)$ 使 $f'(c)=0$；但 $f'(x)=3x^2+1>0$，矛盾。

    **第三步（二分与误差）**：由 $f(0.5)=-0.375$、$f(0.75)=0.171875$、$f(0.625)=-0.130859$ 知根在 $(0.625,0.75)$ 内。取其中点 $0.6875$，误差不超过区间长度的一半 $0.0625<0.1$。$\square$

!!! example "例 2（Taylor 余项估计）"
    用三次 Taylor 多项式估计 $e^{0.1}$，并给出误差上界。

??? note "解答"
    **目标**：写出 $P_3(0.1)$，并用 Lagrange 余项估计误差。

    **第一步（写出多项式）**：取 $x_0=0$、$x=0.1$。$f(x)=e^x$ 的各阶导数都是 $e^x$，故 $P_3(0.1)=1+0.1+\frac{0.1^2}{2}+\frac{0.1^3}{6}=1.1051666\ldots$。

    **第二步（估计余项）**：由定理 5.1，存在 $c\in(0,0.1)$ 使 $R_3=f(0.1)-P_3(0.1)=\frac{e^c}{24}(0.1)^4$。因 $e^c<e^{0.1}<1.11$，得 $|R_3|<\frac{1.11\times10^{-4}}{24}<4.7\times10^{-6}$。$\square$

## 习题

1. 证明 $f(x)=x^2$ 在 $[-1,1]$ 上一致连续，但在 $\mathbb{R}$ 上不一致连续。
2. 用 Taylor 定理证明：对一切 $x\ge0$ 有 $e^x\ge1+x+\frac{x^2}{2}$。

??? note "习题答案"
    **1.** 在 $[-1,1]$ 上，$|x^2-y^2|=|x+y|\cdot|x-y|\le2|x-y|$，取 $\delta=\varepsilon/2$ 即可。在 $\mathbb{R}$ 上取 $x_n=n$、$y_n=n+1/n$，则 $|x_n-y_n|=1/n\to0$，而 $|x_n^2-y_n^2|=2+1/n^2\ge2$，故不一致连续。

    **2.** $x=0$ 时两边都为 $1$。设 $x>0$，在 $[0,x]$ 上用定理 5.1（$n=2$、$x_0=0$），得 $e^x=1+x+\frac{x^2}{2}+\frac{e^c}{6}x^3$，其中 $c\in(0,x)$；余项非负，故 $e^x\ge1+x+\frac{x^2}{2}$。

## 相关页面

- [R 的拓扑与连续函数](hunter-topology.md)：把连续与闭区间上的整体性质按开集、紧性与连通性重讲，两页编号各自独立，可对照阅读。
- [牛顿法](../opt/newton.md)：一阶 Taylor 多项式给出的求根迭代。
- [梯度下降法](../opt/gradient-descent.md)：中值定理型估计在优化中的应用。
