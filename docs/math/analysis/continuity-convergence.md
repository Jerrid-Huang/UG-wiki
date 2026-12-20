# 连续性与收敛性

连续性是「$x$ 靠近 $x_0$ 时 $f(x)$ 靠近 $f(x_0)$」，收敛性是「$n$ 变大时部分和靠近它的和」，两句话都由 $\varepsilon$-$\delta$ 或 $\varepsilon$-$N$ 写出，因此可以互相翻译：函数连续当且仅当它把收敛数列映成收敛数列，级数收敛当且仅当部分和数列是 Cauchy 列。真正需要额外用力的是「一致性」——把 $\delta$ 从具体的点上解放出来、把逐点收敛升级为 $\sup$ 范数下的收敛，才能合法地交换连续、积分与极限的次序；而 Fourier 级数在一点的收敛性甚至只取决于函数在该点附近的取值。

!!! tip "前置与后续"
    - 前置：[极限与连续](../calculus/single-variable-differential-limits.md)的 $\varepsilon$-$\delta$ 语言与左右极限，[无穷级数与傅里叶展开](../calculus/series.md)中的比较判别与绝对收敛，[函数列与度量空间](../real-analysis/lebl-function-sequences.md)中的 Cauchy 列与完备性，[$\mathbb{R}$ 的拓扑与连续函数](../real-analysis/hunter-topology.md)中的开集、开覆盖与紧集。
    - 后续：用一般核代替 Dirichlet 核的讨论见 [$L^{p}$ 空间与 Fourier 变换](../real-analysis/lp-fourier.md)，把收敛定理直接用于分离变量见 [Fourier 级数与偏微分方程](../ode/ode-fourier-pde.md)，逼近的数值版本见[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)。

## 1. 连续的两种刻画

$\varepsilon$-$\delta$ 定义把「接近」交给距离。若把点换成逼近它的数列，得到的是序列刻画；若把 $\varepsilon$-邻域换成开集，得到的是拓扑刻画。两种说法等价，但分别适合判断具体函数与判断原像的几何性质；而振幅给出一把可以比较大小的尺子。

!!! abstract "定义 1.1（在一点连续）"
    设 $D\subseteq\mathbb{R}$ 非空，$f:D\to\mathbb{R}$，$x_0\in D$。称 $f$ 在 $x_0$ 连续，是指对任意 $\varepsilon>0$ 存在 $\delta>0$，使得对任意 $x\in D$ 满足 $\lvert x-x_0\rvert<\delta$ 都有 $\lvert f(x)-f(x_0)\rvert<\varepsilon$；若 $f$ 在 $D$ 的每一点连续，就称 $f$ 在 $D$ 上连续。

!!! abstract "定理 1.1（连续的序列刻画）"
    设 $f:D\to\mathbb{R}$。则 $f$ 在 $D$ 上连续当且仅当对 $D$ 中任意满足 $x_n\to x$（$x\in D$）的数列都有 $f(x_n)\to f(x)$。

??? note "证明"
    **要证**：两种刻画互为等价。

    **已知**：定义 1.1；数列极限的定义，即对每个 $\delta>0$ 存在 $N$，使 $n>N$ 时 $\lvert x_n-x\rvert<\delta$。

    **第一步（必要性）**：设 $f$ 在 $x$ 连续、$x_n\to x$。任给 $\varepsilon>0$，取连续性给出的 $\delta$，再由 $x_n\to x$ 取 $N$，则 $n>N$ 时 $\lvert x_n-x\rvert<\delta$，故 $\lvert f(x_n)-f(x)\rvert<\varepsilon$。

    **第二步（充分性用反证）**：设 $f$ 保收敛数列却不连续，则在某点 $x$ 存在 $\varepsilon_0>0$，使对每个 $k$ 都能选到 $x_k\in D$ 满足 $\lvert x_k-x\rvert<1/k$ 而 $\lvert f(x_k)-f(x)\rvert\ge\varepsilon_0$。数列 $\{x_k\}$ 满足 $x_k\to x\in D$，按假设应得 $f(x_k)\to f(x)$，与 $\varepsilon_0$ 的分离矛盾。

    **结论**：两种刻画等价。第二步把「对每个 $\delta$ 都有反例」压成了一条数列，这一手法在本页每个一致性命题的反证中都会重演。$\square$

!!! abstract "定理 1.2（连续与开集）"
    设 $D\subseteq\mathbb{R}$ 为开集，$f:D\to\mathbb{R}$。则 $f$ 在 $D$ 上连续当且仅当每个开集 $V\subseteq\mathbb{R}$ 的原像 $f^{-1}(V)=\{x\in D: f(x)\in V\}$ 都是开集。

这一条把 $\varepsilon$ 换成了邻域：取 $V=(f(x)-\varepsilon,f(x)+\varepsilon)$，连续就是「$x$ 有一个含于 $f^{-1}(V)$ 的邻域」，于是连续性只用开集就能叙述，这正是它能进入一般拓扑空间的原因。

!!! abstract "定义 1.2（振幅）"
    对 $x_0\in D$ 与 $\delta>0$ 令 $\omega_f(x_0,\delta)=\sup\{\lvert f(x)-f(y)\rvert: x,y\in D,\ \lvert x-x_0\rvert<\delta,\ \lvert y-x_0\rvert<\delta\}$；它关于 $\delta$ 单调不减，故极限 $\omega_f(x_0)=\lim_{\delta\to0^+}\omega_f(x_0,\delta)$ 存在，称为 $f$ 在点 $x_0$ 的**振幅**。

!!! abstract "命题 1.1（连续等价于振幅为零）"
    $f$ 在 $x_0\in D$ 连续当且仅当 $\omega_f(x_0)=0$；因此「不连续的程度」可以用振幅的正值来度量，例如 $\sin(1/x)$ 在 $x=0$ 处（补充定义后）振幅为 $2$。

## 2. 一致连续：把 $\delta$ 从点上解放出来

逐点连续的 $\delta$ 依赖 $x_0$。若同一个 $\delta$ 对所有点通用，就得到一致连续；这一加强不是技术性的，因为失去一致性后，连续函数会把 Cauchy 列映成非 Cauchy 列。

!!! abstract "定义 2.1（一致连续）"
    设 $D\subseteq\mathbb{R}$，$f:D\to\mathbb{R}$。称 $f$ 在 $D$ 上**一致连续**，是指对任意 $\varepsilon>0$ 存在 $\delta>0$，使得任意 $x,y\in D$ 只要 $\lvert x-y\rvert<\delta$ 就有 $\lvert f(x)-f(y)\rvert<\varepsilon$。

!!! abstract "定理 2.1（紧集上连续蕴含一致连续）"
    设 $K\subseteq\mathbb{R}$ 紧致（有界闭），$f:K\to\mathbb{R}$ 连续。则 $f$ 在 $K$ 上一致连续。

??? note "证明"
    **要证**：$\delta$ 可以取得与点无关。

    **已知**：$f$ 连续；$K$ 紧致，故任一开覆盖有有限子覆盖。

    **第一步（造一个开覆盖）**：任给 $\varepsilon>0$，对每个 $x\in K$ 取 $\delta_x>0$，使 $y\in K$、$\lvert y-x\rvert<\delta_x$ 时 $\lvert f(y)-f(x)\rvert<\varepsilon/2$；令 $U_x=(x-\delta_x/2,x+\delta_x/2)$，则 $\{U_x\}_{x\in K}$ 覆盖 $K$。

    **第二步（取有限子覆盖）**：取有限子覆盖 $U_{x_1},\dots,U_{x_m}$，令 $\delta=\frac12\min_{k}\delta_{x_k}>0$。若 $y,z\in K$ 且 $\lvert y-z\rvert<\delta$，取 $k$ 使 $y\in U_{x_k}$，则 $\lvert z-x_k\rvert\le\lvert z-y\rvert+\lvert y-x_k\rvert<\delta+\frac12\delta_{x_k}\le\delta_{x_k}$。

    **第三步（两点一起估计）**：于是 $\lvert f(y)-f(z)\rvert\le\lvert f(y)-f(x_k)\rvert+\lvert f(x_k)-f(z)\rvert<\varepsilon$，其中 $\delta$ 只依赖 $\varepsilon$。

    **结论**：一致连续成立；这一步把无穷多个「局部 $\delta$」压缩成有限多个，紧致性正是允许这种压缩的条件。$\square$

!!! abstract "定理 2.2（Cauchy 列刻画一致连续）"
    设 $D$ 有界，$f:D\to\mathbb{R}$ 连续。则 $f$ 在 $D$ 上一致连续当且仅当 $f$ 把 $D$ 中的每个 Cauchy 列映成 Cauchy 列。

??? note "证明"
    **要证**：一致连续 $\iff$ 保 Cauchy 列。

    **已知**：定义 2.1；$D$ 有界，故 $D$ 中任何数列都有收敛子列；定义 1.1。

    **第一步（必要性）**：设 $f$ 一致连续，$\{x_n\}\subseteq D$ 是 Cauchy 列。任给 $\varepsilon>0$ 取对应的 $\delta$，再由 Cauchy 性取 $N$，使 $m,n>N$ 时 $\lvert x_m-x_n\rvert<\delta$，于是 $\lvert f(x_m)-f(x_n)\rvert<\varepsilon$。

    **第二步（充分性用反证）**：若 $f$ 不一致连续，则存在 $\varepsilon_0>0$ 与 $x_k,y_k\in D$，使 $\lvert x_k-y_k\rvert<1/k$ 而 $\lvert f(x_k)-f(y_k)\rvert\ge\varepsilon_0$。由 $D$ 有界，$\{x_k\}$ 有子列 $x_{k_j}\to x$，于是 $y_{k_j}\to x$；把 $x_{k_1},y_{k_1},x_{k_2},y_{k_2},\dots$ 排成一列它是 Cauchy 列，但它的像满足 $\lvert f(y_{k_j})-f(x_{k_j})\rvert\ge\varepsilon_0$，不是 Cauchy 列。

    **结论**：有界性不能去掉：$f(x)=x^{2}$ 在 $\mathbb{R}$ 上连续，且因 $\mathbb{R}$ 中的 Cauchy 列必收敛、像也收敛而满足条件，却不一致连续（取 $x_k=k$、$y_k=k+1/k$ 时 $\lvert f(y_k)-f(x_k)\rvert\to2$）。$\square$

!!! abstract "定理 2.3（紧集的像与最值）"
    设 $K\subseteq\mathbb{R}$ 紧致，$f:K\to\mathbb{R}$ 连续。则像 $f(K)$ 紧致，特别地 $f$ 在 $K$ 上取到最大值与最小值。

这条性质与一致连续性同源：两者都是把无穷多个局部条件压成有限个。紧致性只保证最值而不保证介值——$f(x)=1/x$ 在 $(0,1]$ 上没有最大值，正因为 $(0,1]$ 不紧致；而在 $[0,1]\cup[2,3]$ 上分别取 $0$ 与 $1$ 的函数连续却不取中间值，可见介值定理还需要定义域连通。单调函数则是另一个极端：它每点的单侧极限都存在，值域仍是区间。

## 3. 级数：从 Cauchy 准则到 Weierstrass 判别法

数项级数的收敛就是部分和数列的收敛，Cauchy 准则把它写成对尾项和的估计；而尾项和的估计可以关于参数 $x$ 一致地做下去，这就是函数项级数一致收敛的入口。

!!! abstract "定理 3.1（Cauchy 收敛准则）"
    级数 $\sum_{n\ge1}a_n$ 收敛当且仅当对任意 $\varepsilon>0$ 存在 $N$，使得任意 $m>n>N$ 都有 $\lvert a_{n+1}+\cdots+a_m\rvert<\varepsilon$。

??? note "证明"
    **要证**：级数收敛 $\iff$ 部分和数列是 Cauchy 列。

    **已知**：级数的和是部分和 $S_n=a_1+\cdots+a_n$ 的极限；$\mathbb{R}$ 完备，数列收敛当且仅当它是 Cauchy 列。

    **第一步（翻译）**：$a_{n+1}+\cdots+a_m=S_m-S_n$，故准则中的条件正是 $\{S_n\}$ 为 Cauchy 列。

    **第二步（用完备性收尾）**：$\{S_n\}$ 收敛当且仅当它是 Cauchy 列，而收敛时的极限就是级数的和。

    **结论**：准则只用到尾项，因此不必知道和就能判定收敛，并且可以把「对每个 $x$」与「对每个 $\varepsilon$」的次序安排成一致的。$\square$

!!! abstract "定义 3.1（绝对收敛与条件收敛）"
    若 $\sum_{n\ge1}\lvert a_n\rvert$ 收敛，称 $\sum a_n$ **绝对收敛**；若 $\sum a_n$ 收敛而 $\sum\lvert a_n\rvert$ 发散，称 $\sum a_n$ **条件收敛**。

由三角不等式与定理 3.1，绝对收敛蕴含收敛：$\lvert a_{n+1}+\cdots+a_m\rvert\le\lvert a_{n+1}\rvert+\cdots+\lvert a_m\rvert$；反向不成立，$\sum(-1)^{n+1}/n$ 是条件收敛的标准例子。

!!! abstract "定理 3.2（绝对收敛级数的重排）"
    设 $\sum_{n\ge1}a_n$ 绝对收敛。则它的任意重排 $\sum b_n$ 也绝对收敛，并且收敛到相同的和。

??? note "证明"
    **要证**：改变求和次序既不改变收敛性也不改变和。

    **已知**：记 $s=\sum a_n$ 与 $\sum\lvert a_n\rvert<\infty$；定理 3.1。

    **第一步（控制尾巴）**：任给 $\varepsilon>0$，取 $N$ 使 $\sum_{n>N}\lvert a_n\rvert<\varepsilon$。

    **第二步（把前 $N$ 项放进重排的前段）**：因 $\{b_n\}$ 是重排，存在 $J$ 使 $a_1,\dots,a_N$ 都出现在 $b_1,\dots,b_J$ 之中；于是 $j>J$ 时 $\sum_{i\le j}b_i-\sum_{n\le N}a_n$ 恰是某些满足 $n>N$ 的 $a_n$ 之和，其模不超过 $\varepsilon$。

    **第三步（取极限）**：$j>J$ 时 $\lvert\sum_{i\le j}b_i-s\rvert\le\varepsilon+\lvert\sum_{n>N}a_n\rvert<2\varepsilon$，故 $\sum b_n=s$；把同样的论证用于绝对值级数即得绝对收敛。

    **结论**：绝对收敛时求和与次序无关。条件收敛时恰恰相反：正项部分与负项部分各自发散到 $+\infty$，交替取用就能把部分和推到任意事先指定的值，这就是 Riemann 重排定理。$\square$

!!! abstract "定义 3.2（一致收敛与 $\sup$ 范数）"
    设 $f_n,f$ 定义在 $D$ 上。称 $f_n$ **一致收敛**于 $f$，是指 $\lVert f_n-f\rVert_\infty=\sup_{x\in D}\lvert f_n(x)-f(x)\rvert\to0$；若函数项级数的部分和函数列一致收敛，就称该级数在 $D$ 上一致收敛。

!!! abstract "定理 3.3（Weierstrass 判别法）"
    设 $\lvert u_n(x)\rvert\le M_n$ 对一切 $x\in D$ 与一切 $n$ 成立，且正项级数 $\sum M_n$ 收敛。则 $\sum u_n(x)$ 在 $D$ 上一致且绝对收敛。

??? note "证明"
    **要证**：部分和函数列在 $\sup$ 范数下收敛。

    **已知**：$\lvert u_n(x)\rvert\le M_n$；定理 3.1（用于 $\sum M_n$）与定义 3.2。

    **第一步（逐点绝对收敛）**：固定 $x\in D$，由比较判别得 $\sum\lvert u_n(x)\rvert\le\sum M_n<\infty$，记和函数为 $S(x)$。

    **第二步（在 sup 范数下是 Cauchy 列）**：对 $m>n$ 与任意 $x\in D$ 有 $\lvert S_m(x)-S_n(x)\rvert\le\sum_{k=n+1}^{m}M_k$，右端与 $x$ 无关，取上确界得 $\lVert S_m-S_n\rVert_\infty\le\sum_{k=n+1}^{m}M_k$。

    **第三步（用准则收尾）**：$\sum M_k$ 收敛使右端随 $m,n\to\infty$ 趋于 $0$，故 $\{S_n\}$ 在 $\sup$ 范数下是 Cauchy 列，它的一致极限必是逐点极限 $S$。

    **结论**：一致收敛被归约为一个与 $x$ 无关的数项级数的收敛，这是判定函数项级数最省力的工具。$\square$

## 4. 一致收敛的刚性：极限交换、Dini 定理与等度连续

一致收敛的真正用处是让 $n\to\infty$ 与连续、积分可以交换。反过来，逐点收敛在紧致性与单调性的帮助下能升级为一致收敛（Dini 定理）；再问「函数列何时有收敛子列」，答案是一致有界加等度连续（Arzelà–Ascoli 定理），它是函数空间里的致密性定理。

!!! abstract "定理 4.1（一致收敛保持连续）"
    设 $f_n:D\to\mathbb{R}$ 连续且 $f_n$ 在 $D$ 上一致收敛于 $f$。则 $f$ 在 $D$ 上连续。

??? note "证明"
    **要证**：$f$ 在任一点 $x_0\in D$ 连续。

    **已知**：定义 2.1 与定义 3.2；每个 $f_n$ 连续。

    **第一步（用一致性固定一个 $n$）**：任给 $\varepsilon>0$，由一致收敛取 $n$ 使 $\sup_{D}\lvert f_n-f\rvert<\varepsilon/3$。

    **第二步（对这个 $f_n$ 用连续性）**：由 $f_n$ 连续取 $\delta>0$，使 $x\in D$、$\lvert x-x_0\rvert<\delta$ 时 $\lvert f_n(x)-f_n(x_0)\rvert<\varepsilon/3$。

    **第三步（三项分解）**：这时 $\lvert f(x)-f(x_0)\rvert\le\lvert f(x)-f_n(x)\rvert+\lvert f_n(x)-f_n(x_0)\rvert+\lvert f_n(x_0)-f(x_0)\rvert<\varepsilon$。

    **结论**：一致收敛把连续性传给了极限函数；逐点收敛做不到，$f_n(x)=x^{n}$ 在 $[0,1]$ 上就给出不连续的极限。$\square$

!!! abstract "定理 4.2（Dini 定理）"
    设 $K$ 紧致，$f_n:K\to\mathbb{R}$ 连续，$f_n$ 逐点递减收敛于连续函数 $f$。则 $f_n$ 在 $K$ 上一致收敛于 $f$。

??? note "证明"
    **要证**：$\sup_K\lvert f_n-f\rvert\to0$。

    **已知**：$K$ 紧致；$f_n\downarrow f$ 逐点成立；$f_n$ 与 $f$ 连续；$K$ 上的连续函数取到最大值（最值定理）。

    **第一步（化为趋于零的非负列）**：令 $g_n=f_n-f$，则 $g_n$ 连续、非负、单调递减且逐点趋于 $0$，只需证 $\sup_K g_n\to0$。

    **第二步（取最值点并抽子列）**：设 $\sup_K g_n$ 不趋于 $0$，则存在 $\varepsilon_0>0$ 与子列 $n_k$ 使 $\sup_K g_{n_k}\ge\varepsilon_0$；由最值定理取 $x_k\in K$ 使 $g_{n_k}(x_k)=\sup_K g_{n_k}$。由 $K$ 紧致，$\{x_k\}$ 有子列 $x_{k_j}\to x^*\in K$。

    **第三步（单调性加连续性导出矛盾）**：对固定 $m$，当 $k_j\ge m$ 时 $g_m(x_{k_j})\ge g_{k_j}(x_{k_j})\ge\varepsilon_0$；令 $j\to\infty$，由 $g_m$ 连续得 $g_m(x^*)\ge\varepsilon_0$ 对一切 $m$ 成立，与 $g_m(x^*)\to0$ 矛盾。

    **结论**：紧致性与单调性一起把逐点收敛升级为一致收敛；$f_n(x)=x^{n}$ 在 $[0,1)$ 上单调递减趋于 $0$ 却一致收敛失败，正说明这里的紧致性不能换成「有界」。$\square$

!!! abstract "定义 4.1（等度连续）"
    设函数列 $f_n:D\to\mathbb{R}$ 对每个 $n$ 连续。称 $\{f_n\}$ **一致等度连续**，是指对任意 $\varepsilon>0$ 存在只依赖 $\varepsilon$ 的 $\delta>0$，使得对一切 $n$ 与一切满足 $\lvert x-y\rvert<\delta$ 的 $x,y\in D$ 都有 $\lvert f_n(x)-f_n(y)\rvert<\varepsilon$。

!!! abstract "定理 4.3（Arzelà–Ascoli 定理）"
    设 $K$ 是紧致区间，$\{f_n\}$ 在 $K$ 上一致有界（存在 $M$ 使 $\lvert f_n(x)\rvert\le M$ 对一切 $n$ 与 $x$ 成立）且一致等度连续。则 $\{f_n\}$ 有在 $\sup$ 范数下一致收敛的子列。

这个定理的骨架是对角线法：取 $K$ 的可数稠密子集，用一致有界性逐点抽取子列使它在稠密子集上处处收敛，再用等度连续性把稠密子集上的控制搬回整个 $K$。两个条件都不能去掉：$\sin(nx)$ 一致有界但不等度连续，因而没有一致收敛子列；$f_n\equiv n$ 等度连续但不一致有界，也没有收敛子列。

## 5. Fourier 级数的收敛性

Fourier 级数的部分和不是正核的加权平均：Dirichlet 核 $D_n$ 在原点取到最大值，在原点之外剧烈振荡，它的 $L^{1}$ 范数随 $n$ 像 $\ln n$ 那样发散，所以「正核加平均」的逼近论证在这里失效。出路是局部化：把 $S_n(x)-s$ 写成含 $\sin\big((n+\frac12)t\big)$ 的积分，由 Riemann–Lebesgue 引理，离 $x$ 远的那一部分自动消失。

!!! abstract "定义 5.1（Fourier 系数、部分和与 Dirichlet 核）"
    设 $f$ 是周期 $2\pi$ 且在 $[-\pi,\pi]$ 上 Riemann 可积的函数，令 $a_n=\frac{1}{\pi}\int_{-\pi}^{\pi}f(t)\cos nt\,dt$、$b_n=\frac{1}{\pi}\int_{-\pi}^{\pi}f(t)\sin nt\,dt$。它的 Fourier 级数的部分和与 Dirichlet 核为

    $$S_n(x)=\frac{a_0}{2}+\sum_{k=1}^{n}\big(a_k\cos kx+b_k\sin kx\big)=\frac{1}{\pi}\int_{-\pi}^{\pi}f(x+t)D_n(t)\,dt,$$

    $$D_n(t)=\frac12+\sum_{k=1}^{n}\cos kt=\frac{\sin\big((n+\frac12)t\big)}{2\sin(t/2)},\qquad \frac{1}{\pi}\int_{-\pi}^{\pi}D_n(t)\,dt=1.$$

!!! abstract "引理 5.1（Riemann–Lebesgue 引理）"
    设 $f$ 在 $[a,b]$ 上 Riemann 可积。则 $\lim_{\lambda\to\infty}\int_a^b f(t)\sin\lambda t\,dt=0$ 且 $\lim_{\lambda\to\infty}\int_a^b f(t)\cos\lambda t\,dt=0$。

??? note "证明"
    **要证**：高频振荡乘上可积函数的积分趋于零。

    **已知**：$f$ Riemann 可积，故对任意 $\eta>0$ 存在分段常值函数 $g$ 使 $\int_a^b\lvert f-g\rvert<\eta$。

    **第一步（用阶梯函数逼近）**：$\big\lvert\int f\sin\lambda t\,dt\big\rvert\le\int\lvert f-g\rvert+\big\lvert\int g\sin\lambda t\,dt\big\rvert<\eta+\big\lvert\int g\sin\lambda t\,dt\big\rvert$。

    **第二步（对阶梯函数直接算）**：设 $g=\sum_{i=1}^{p}c_i\mathbf{1}_{[t_{i-1},t_i]}$，则 $\int g\sin\lambda t\,dt=\sum_i c_i\frac{\cos\lambda t_{i-1}-\cos\lambda t_i}{\lambda}$，其模不超过 $\frac{2}{\lambda}\sum_i\lvert c_i\rvert\longrightarrow0$。

    **第三步（先令 $\lambda\to\infty$ 再令 $\eta\downarrow0$）**：故上极限不超过 $\eta$，而 $\eta$ 是任意的。

    **结论**：$f$ 的 Fourier 系数满足 $a_n,b_n\to0$；这一步只用到可积性，比平方可积情形下由 Bessel 不等式推出的结论假设更宽，代价是只得到系数趋于零，而得不到平方和的控制。$\square$

!!! abstract "定理 5.1（局部化定理）"
    设 $f$ 周期 $2\pi$ 且在 $[-\pi,\pi]$ 上可积，$x\in\mathbb{R}$，$\delta>0$。则 $S_n(x)$ 是否收敛以及收敛到什么，只由 $f$ 在 $(x-\delta,x+\delta)$ 上的取值决定。

??? note "证明"
    **要证**：$S_n(x)$ 与 $f$ 在远处的取值只相差一个趋于零的量。

    **已知**：定义 5.1 的积分表示；$D_n$ 是偶函数；引理 5.1。

    **第一步（用偶性合并两侧）**：$S_n(x)=\frac{1}{\pi}\int_0^{\pi}\big[f(x+t)+f(x-t)\big]D_n(t)\,dt$。

    **第二步（拆成近处与远处）**：对给定的 $\delta$ 把积分区间拆成 $[0,\delta]$ 与 $[\delta,\pi]$，在后者上 $\frac{1}{2\sin(t/2)}$ 有界，故

    $$S_n(x)=\frac{1}{\pi}\int_0^{\delta}\big[f(x+t)+f(x-t)\big]D_n(t)\,dt+\frac{1}{\pi}\int_{\delta}^{\pi}\frac{f(x+t)+f(x-t)}{2\sin(t/2)}\sin\big((n+\tfrac12)t\big)\,dt.$$

    **第三步（远处那项用引理 5.1 归零）**：被积函数是 $[\delta,\pi]$ 上的可积函数乘上 $\sin\big((n+\frac12)t\big)$，故第二项当 $n\to\infty$ 时趋于 $0$，收敛性与极限只由第一项决定。

    **结论**：Fourier 级数在一点的收敛是局部性质，尽管 $S_n(x)$ 的积分遍历整个周期。$\square$

!!! abstract "定理 5.2（Dirichlet 收敛定理）"
    设 $f$ 周期 $2\pi$ 且在 $[-\pi,\pi]$ 上分段可微。则对每个 $x$，$f$ 的 Fourier 级数收敛于 $\dfrac{f(x+0)+f(x-0)}{2}$；特别地，在 $f$ 连续的点收敛于 $f(x)$。

??? note "证明"
    **要证**：$S_n(x)$ 收敛于 $s=\frac{f(x+0)+f(x-0)}{2}$。

    **已知**：定理 5.1（局部化）；$\frac{1}{\pi}\int_{-\pi}^{\pi}D_n=1$ 与 $D_n$ 的偶性；引理 5.1；分段可微给出的单侧展开 $f(x\pm t)=f(x\pm0)\pm tf'_{\pm}(x)+o(t)$。

    **第一步（把常数写成积分）**：由 $\frac{1}{\pi}\int_0^{\pi}2D_n(t)\,dt=1$ 得 $s=\frac{1}{\pi}\int_0^{\pi}2s\,D_n(t)\,dt$，于是

    $$S_n(x)-s=\frac{1}{\pi}\int_0^{\pi}\varphi_x(t)\sin\big((n+\tfrac12)t\big)\,dt,\qquad \varphi_x(t)=\frac{f(x+t)+f(x-t)-2s}{2\sin(t/2)}.$$

    **第二步（验证 $\varphi_x$ 可积）**：由单侧展开，分子为 $t\big(f'_{+}(x)-f'_{-}(x)\big)+o(t)$，而 $2\sin(t/2)\sim t$，故 $t\to0^+$ 时 $\varphi_x(t)$ 有界，它在 $[0,\pi]$ 上 Riemann 可积。

    **第三步（用引理 5.1）**：于是 $S_n(x)-s\to0$；$f$ 在 $x$ 连续时 $f(x+0)=f(x-0)=f(x)$，故极限就是 $f(x)$。

    **结论**：逐点收敛只需要函数在一点处的分段可微性。若进一步要求一致收敛，则需要更强的整体条件：$f$ 是周期的 $C^{2}$ 函数时，对上式一次分部积分即得 $\lVert S_n-f\rVert_\infty=O(1/n)$，特别地一致收敛。$\square$

## 例题

!!! example "例 1.1（连续但不一致连续）"
    设 $f(x)=\sin\frac1x$（$0<x\le1$）。证明 $f$ 在 $(0,1]$ 上连续但不一致连续，并指出这与定理 2.2 的关系。

??? note "解答"
    **第一步（连续性）**：$x\mapsto1/x$ 与 $\sin$ 都在各自定义域上连续，复合仍连续。

    **第二步（两列靠拢的点）**：取 $x_k=\dfrac{1}{2k\pi}$、$y_k=\dfrac{1}{2k\pi+\pi/2}$，则 $\lvert x_k-y_k\rvert=\dfrac{\pi/2}{(2k\pi)(2k\pi+\pi/2)}\to0$，而 $\lvert f(y_k)-f(x_k)\rvert=1$，故取 $\varepsilon_0=1/2$ 即知 $f$ 不一致连续。

    **第三步（与定理 2.2 的关系）**：交错排列 $x_1,y_1,x_2,y_2,\dots$ 是 $(0,1]$ 中的 Cauchy 列，它的像不是 Cauchy 列，于是定理 2.2 中「保 Cauchy 列」这一条件确实不能由连续性推出。$\square$

!!! example "例 3.1（用 Weierstrass 判别法）"
    证明 $\sum_{n\ge1}\dfrac{\sin nx}{n^{2}}$ 在 $\mathbb{R}$ 上一致收敛，并说明为什么同一手法判定不了 $\sum_{n\ge1}\dfrac{\sin nx}{n}$ 的一致收敛。

??? note "解答"
    **第一步（取控制级数）**：$\big\lvert\sin nx/n^{2}\big\rvert\le1/n^{2}$，而 $\sum n^{-2}$ 收敛，故由定理 3.3 得该级数在 $\mathbb{R}$ 上一致且绝对收敛。

    **第二步（第二个级数失效之处）**：对 $\sum\sin nx/n$ 而言，$\sup_{x}\lvert\sin nx/n\rvert=1/n$，而 $\sum1/n$ 发散，选不出与 $x$ 无关的收敛控制级数 $M_n$。

    **第三步（但结论仍成立）**：$\sum\sin nx/n$ 的收敛要用「系数单调趋于零乘以部分和有界」的 Abel–Dirichlet 结构，它是比定理 3.3 更精细的判别法，也说明 Weierstrass 判别法的条件是充分而非必要的。$\square$

!!! example "例 5.1（用 Dirichlet 收敛定理算级数）"
    设 $f(x)=x$（$-\pi<x<\pi$）并以 $2\pi$ 为周期。求它的 Fourier 级数，并算出 $\sum_{k\ge0}\dfrac{(-1)^{k}}{2k+1}$。

??? note "解答"
    **第一步（系数）**：$f$ 是奇函数，故 $a_n=0$；分部积分得 $b_n=\dfrac{1}{\pi}\int_{-\pi}^{\pi}t\sin nt\,dt=\dfrac{2(-1)^{n+1}}{n}$。

    **第二步（在连续点取和）**：$f$ 分段可微，由定理 5.2 在 $x=\pi/2$ 处有 $\dfrac{\pi}{2}=\sum_{n\ge1}\dfrac{2(-1)^{n+1}}{n}\sin\dfrac{n\pi}{2}$，其中偶数项为零，$n=2k+1$ 的项为 $\dfrac{2(-1)^{k}}{2k+1}$。

    **第三步（整理与验算）**：故 $\sum_{k\ge0}\dfrac{(-1)^{k}}{2k+1}=\dfrac{\pi}{4}$；在间断点 $x=\pi$ 处定理 5.2 给出的和是 $\dfrac{f(\pi+0)+f(\pi-0)}{2}=0$，与级数每项 $\sin n\pi=0$ 相符。$\square$

## 习题

1. 证明 $f(x)=\sqrt{x}$ 在 $[0,+\infty)$ 上一致连续；注意定义域不紧致，定理 2.1 不能直接使用。
2. 说明 Dini 定理中「极限函数连续」这一假设不能去掉：在紧集 $[0,1]$ 上给出连续函数列单调递减、逐点收敛于不连续函数因而收敛不一致的例子。
3. 对 $f(x)=\lvert x\rvert$（$-\pi\le x\le\pi$，周期 $2\pi$）求 Fourier 级数，并用定理 5.2 在 $x=0$ 处导出 $\sum_{k\ge0}\dfrac{1}{(2k+1)^{2}}=\dfrac{\pi^{2}}{8}$。

??? note "习题答案"
    **1.** 对 $x,y\ge0$ 有 $\lvert\sqrt{x}-\sqrt{y}\rvert=\dfrac{\lvert x-y\rvert}{\sqrt{x}+\sqrt{y}}\le\sqrt{\lvert x-y\rvert}$，故取 $\delta=\varepsilon^{2}$ 即可；这个估计对全体点一致成立，不需要紧致性，可见定理 2.1 中的紧致性是一致连续的充分条件，而不是必要条件。

    **2.** $f_n(x)=x^{n}$ 在 $[0,1]$ 上连续且单调递减，逐点极限是 $f(x)=0$（$x<1$）与 $f(1)=1$，不连续；而 $\sup_{[0,1]}\lvert f_n-f\rvert=1$ 不趋于 $0$，故收敛不一致。这里紧致性与单调性都在，失效的恰是极限函数的连续性。

    **3.** $a_0=\dfrac{2}{\pi}\int_0^{\pi}t\,dt=\pi$，$a_n=\dfrac{2}{\pi}\int_0^{\pi}t\cos nt\,dt=\dfrac{2\big((-1)^{n}-1\big)}{\pi n^{2}}$（$n\ge1$），$b_n=0$，故 $\lvert x\rvert=\dfrac{\pi}{2}-\dfrac{4}{\pi}\sum_{k\ge0}\dfrac{\cos(2k+1)x}{(2k+1)^{2}}$；在 $x=0$ 处函数连续，得 $0=\dfrac{\pi}{2}-\dfrac{4}{\pi}\sum_{k\ge0}\dfrac{1}{(2k+1)^{2}}$。

## 相关页面

- [极限与连续](../calculus/single-variable-differential-limits.md)：一维情形的 $\varepsilon$-$\delta$ 入门、左右极限与间断点分类，本页的序列刻画与 Cauchy 列刻画是它的集合版本。
- [$\mathbb{R}$ 的拓扑与连续函数](../real-analysis/hunter-topology.md)：开集、开覆盖、紧致性与连通性，本页的定理 1.2、定理 2.1 与定理 4.2 都依赖那里的紧致性。
- [无穷级数与傅里叶展开](../calculus/series.md)：比较判别、绝对收敛与条件收敛、Fourier 系数与 Parseval 等式的计算版本。
- [函数列与度量空间](../real-analysis/lebl-function-sequences.md)：度量空间中一致收敛与极限交换的统一处理，Cauchy 列与完备性的抽象版本。
- [Fourier 级数与偏微分方程](../ode/ode-fourier-pde.md)：把本页的收敛定理直接用于分离变量。
- [函数极限与连续函数](function-limits-continuity.md)、[函数列与函数项级数](function-series.md)、[Fourier 分析](fourier-analysis.md)：本页的连续、一致收敛与 Dirichlet 核在这三页中继续展开。
