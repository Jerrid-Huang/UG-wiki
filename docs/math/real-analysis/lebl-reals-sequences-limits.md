# 数列极限、Cauchy 列与完备性

收敛的定义直接用到极限值本身，而许多数列我们只知道「越来越近」却说不出极限。本页先用 $\varepsilon$-$N$ 语言建立极限、唯一性与有界性，再由确界原理导出单调收敛与夹逼，然后用子列与 Bolzano–Weierstrass 定理说明有界数列必有收敛子列，最后以 Cauchy 列把收敛改写成数列内部就能检验的性质，并说明这一判据正是 $\mathbb{R}$ 完备性的体现。

!!! tip "前置与后续"
    - 前置：[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的 $\varepsilon$ 判据（命题 1.1）、Archimedean 性质（定理 1.1）、三角不等式（定理 2.1）、区间套定理（定理 3.1）与确界原理（定义 1.2）。
    - 后续：[级数与收敛判别](lebl-reals-sequences-series.md) 用本页的单调收敛定理与 Cauchy 判据推出各判别法；[连续与导数](lebl-continuity-derivative.md) 把这套 $\varepsilon$-$N$ 语言换成函数极限的 $\varepsilon$-$\delta$ 语言。

以下记 $\mathbb{N}=\{1,2,\ldots\}$，$\varepsilon$ 总表示正实数。

## 1. 数列极限与唯一性

数列是 $\mathbb{N}$ 到 $\mathbb{R}$ 的函数；「越来越近」要变成可逐项验证的不等式，关键是「充分大」由一个可以依赖 $\varepsilon$ 的下标 $M$ 控制。本节固定定义，再给出极限唯一、收敛必有界这两条最基本的性质。

!!! abstract "定义 1.1（数列与极限）"
    设 $\mathbb{N}=\{1,2,\ldots\}$。函数 $x:\mathbb{N}\to\mathbb{R}$ 称为**数列**（sequence），第 $n$ 项记作 $x_n$。若存在 $x\in\mathbb{R}$，使对每个 $\varepsilon>0$ 都有 $M\in\mathbb{N}$ 满足
    
    $$|x_n-x|<\varepsilon\quad\text{对一切 } n\ge M,$$
    
    则称 $\{x_n\}$ **收敛**（converges）于 $x$，$x$ 称为它的**极限**（limit），记作 $\lim_{n\to\infty}x_n=x$；否则称**发散**（diverges）。若存在 $B\in\mathbb{R}$ 使 $|x_n|\le B$ 对一切 $n$ 成立，称 $\{x_n\}$ **有界**（bounded）；若 $x_n\le x_{n+1}$（或 $x_n\ge x_{n+1}$）对一切 $n$ 成立，称它**单调递增**（或**单调递减**）。

!!! abstract "命题 1.1（极限唯一）"
    收敛数列的极限唯一。

??? note "证明"
    **要证**：若 $\{x_n\}$ 同时收敛到 $x$ 与 $y$，则 $x=y$。
    
    **已知**：定义 1.1；三角不等式与 $\varepsilon$ 判据 (i)（[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的定理 2.1 与命题 1.1 (i)）。
    
    **第一步（各取一半精度）**：任给 $\varepsilon>0$，由 $x_n\to x$ 取 $M_1$ 使 $n\ge M_1$ 时 $|x_n-x|<\varepsilon/2$，由 $x_n\to y$ 取 $M_2$ 使 $n\ge M_2$ 时 $|x_n-y|<\varepsilon/2$。
    
    **第二步（在公共下标处估计）**：取 $n\ge\max\{M_1,M_2\}$，则
    
    $$|x-y|\le|x-x_n|+|x_n-y|<\varepsilon.$$
    
    **第三步（由 $\varepsilon$ 任意收口）**：上式对一切 $\varepsilon>0$ 成立，故 $|x-y|\le\varepsilon$ 对一切 $\varepsilon>0$ 成立，由 $\varepsilon$ 判据 (i) 得 $|x-y|\le0$，即 $x=y$。
    
    **结论**：收敛数列的极限唯一。$\square$

!!! abstract "命题 1.2（收敛数列有界）"
    收敛数列必有界。

??? note "证明"
    **要证**：存在 $B\in\mathbb{R}$ 使 $|x_n|\le B$ 对一切 $n$ 成立。
    
    **已知**：定义 1.1；三角不等式（[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的定理 2.1）。
    
    **第一步（尾部被 $\varepsilon=1$ 控制）**：设 $x_n\to x$。取 $\varepsilon=1$，存在 $M\in\mathbb{N}$ 使 $n\ge M$ 时 $|x_n-x|<1$；于是 $|x_n|\le|x_n-x|+|x|<1+|x|$。
    
    **第二步（并上有限项）**：令 $B=\max\{|x_1|,\dots,|x_M|,1+|x|\}$。对 $n\le M$ 有 $|x_n|\le B$，对 $n>M$ 由第一步有 $|x_n|<1+|x|\le B$。
    
    **结论**：$|x_n|\le B$ 对一切 $n$ 成立，即 $\{x_n\}$ 有界。$\square$

## 2. 单调收敛与夹逼

有些数列的极限值无法猜出，但只要单调且有界，极限就由确界原理保证存在，并且恰好是上确界或下确界。这是本页唯一不依赖「猜出极限值」的收敛入口；夹逼引理则把两端已知的收敛夹到中间。

!!! abstract "定理 2.1（单调收敛定理）"
    设 $\{x_n\}$ 单调。则 $\{x_n\}$ 收敛当且仅当它有界；若它单调递增且有上界，则 $\lim_{n\to\infty}x_n=\sup\{x_n:n\in\mathbb{N}\}$，若它单调递减且有下界，则 $\lim_{n\to\infty}x_n=\inf\{x_n:n\in\mathbb{N}\}$。

??? note "证明"
    **要证**：单调数列收敛当且仅当有界，且有界时递增情形的极限为上确界、递减情形的极限为下确界。
    
    **已知**：定义 1.1；命题 1.2；确界原理与 $\varepsilon$ 判据 (ii)（[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的定义 1.2 与命题 1.1 (ii)）。
    
    **第一步（必要性）**：若 $\{x_n\}$ 收敛，由命题 1.2 它有界。
    
    **第二步（递增情形：上确界存在）**：设 $\{x_n\}$ 单调递增且有上界，令 $b=\sup\{x_n:n\in\mathbb{N}\}$，由确界原理 $b$ 存在。
    
    **第三步（用 $\varepsilon$ 判据找到突破项）**：任给 $\varepsilon>0$，由 $\varepsilon$ 判据 (ii) 存在 $M\in\mathbb{N}$ 使 $x_M>b-\varepsilon$。
    
    **第四步（单调性控制尾部）**：$n\ge M$ 时由单调递增得 $b-\varepsilon<x_M\le x_n\le b$，故 $|x_n-b|<\varepsilon$；由定义 1.1，$x_n\to b$。
    
    **第五步（递减情形）**：设 $\{x_n\}$ 单调递减且有下界。由确界原理，$b'=\sup\{-x_n:n\in\mathbb{N}\}$ 存在；令 $a=-b'$，由确界的定义 $a=\inf\{x_n:n\in\mathbb{N}\}$。任给 $\varepsilon>0$，对 $\{-x_n\}$ 用 $\varepsilon$ 判据 (ii) 得 $M$ 使 $-x_M>b'-\varepsilon$，即 $x_M<a+\varepsilon$；$n\ge M$ 时由单调递减得 $a\le x_n\le x_M<a+\varepsilon$，故 $|x_n-a|<\varepsilon$，即 $x_n\to a$。
    
    **结论**：单调数列有界时收敛，递增与递减情形的极限分别为上确界与下确界；反之由第一步。$\square$

注：定理 2.1 的两个条件都不能去掉。单调性不能去掉：$x_n=(-1)^n$ 有界但不收敛——若它收敛到 $x$，则由定义 1.1 对充分大的偶数下标与奇数下标分别有 $|1-x|<1$ 与 $|-1-x|<1$，两式相加得 $|1-x|+|-1-x|<2$，而三角不等式给出 $2=|(1-x)-(-1-x)|\le|1-x|+|-1-x|$，矛盾。有界性不能去掉：$x_n=n$ 单调递增但无界，由命题 1.2 不收敛。

!!! abstract "引理 2.1（夹逼引理）"
    设 $a_n\le x_n\le b_n$ 对一切 $n\in\mathbb{N}$ 成立，且 $\{a_n\}$、$\{b_n\}$ 都收敛到 $x$，则 $\{x_n\}$ 收敛到 $x$。

??? note "证明"
    **要证**：对任意 $\varepsilon>0$，充分大之后 $|x_n-x|<\varepsilon$。
    
    **已知**：定义 1.1；$a_n\le x_n\le b_n$。
    
    **第一步（两条边各进 $\varepsilon$）**：任给 $\varepsilon>0$，取 $M_1$ 使 $n\ge M_1$ 时 $|a_n-x|<\varepsilon$，取 $M_2$ 使 $n\ge M_2$ 时 $|b_n-x|<\varepsilon$。
    
    **第二步（夹住）**：$n\ge\max\{M_1,M_2\}$ 时 $x-\varepsilon<a_n\le x_n\le b_n<x+\varepsilon$。
    
    **结论**：故 $|x_n-x|<\varepsilon$，即 $x_n\to x$。$\square$

## 3. 子列与 Bolzano–Weierstrass

即使原数列发散，也常能从中挑出收敛的部分；子列就是把这种「部分」形式化。Bolzano–Weierstrass 定理说明有界性足以保证这种部分一定存在，从而成为紧性的序列版本。本节先定义子列与极限点，再给出子列继承极限、用子列判别发散，最后证明主定理。

!!! abstract "定义 3.1（子列与极限点）"
    设 $n_1<n_2<\cdots$ 是严格递增的自然数序列。数列 $\{x_{n_k}\}_{k=1}^{\infty}$ 称为 $\{x_n\}$ 的**子列**（subsequence），这里 $x_{n_k}$ 是原数列的第 $n_k$ 项。若子列 $\{x_{n_k}\}$ 收敛到 $L$，则称 $L$ 为 $\{x_n\}$ 的**极限点**（cluster point）。

!!! abstract "命题 3.1（子列的极限）"
    设 $\{x_{n_k}\}$ 是 $\{x_n\}$ 的子列。则 $n_k\ge k$ 对一切 $k\in\mathbb{N}$ 成立；若 $x_n\to x$，则 $x_{n_k}\to x$。特别地，若 $\{x_n\}$ 收敛，则它的极限点唯一且等于它的极限。

??? note "证明"
    **要证**：先证 $n_k\ge k$，再证 $x_{n_k}\to x$，最后得收敛数列的极限点唯一且等于极限。
    
    **已知**：定义 3.1；定义 1.1；命题 1.1（极限唯一）。
    
    **第一步（下标估计）**：$n_1\ge1$；若 $n_k\ge k$，则由 $n_{k+1}>n_k\ge k$ 得 $n_{k+1}\ge k+1$，故归纳得 $n_k\ge k$。
    
    **第二步（套用收敛定义）**：设 $x_n\to x$。任给 $\varepsilon>0$，取 $M$ 使 $n\ge M$ 时 $|x_n-x|<\varepsilon$；当 $k\ge M$ 时 $n_k\ge k\ge M$，故 $|x_{n_k}-x|<\varepsilon$，即 $x_{n_k}\to x$。
    
    **第三步（极限点）**：若 $L$ 是 $\{x_n\}$ 的极限点，则存在子列 $x_{n_j}\to L$；由第二步该子列也收敛到 $x$，故由命题 1.1 得 $L=x$。
    
    **结论**：命题成立。$\square$

!!! abstract "推论 3.1（用子列判别发散）"
    若 $\{x_n\}$ 有两个子列分别收敛到不同的实数，则 $\{x_n\}$ 发散。

??? note "证明"
    **要证**：若存在子列 $x_{n_j}\to L$ 与 $x_{m_j}\to M$ 且 $L\ne M$，则 $\{x_n\}$ 不收敛。
    
    **已知**：命题 3.1；命题 1.1。
    
    **第一步（反设收敛）**：设 $x_n\to x$。
    
    **第二步（两条子列都收敛到 $x$）**：由命题 3.1，$x_{n_j}\to x$ 且 $x_{m_j}\to x$；再由命题 1.1 的唯一性得 $L=x=M$，与 $L\ne M$ 矛盾。
    
    **结论**：$\{x_n\}$ 发散。$\square$

!!! abstract "定理 3.1（Bolzano–Weierstrass）"
    有界数列必有收敛子列。

??? note "证明"
    **要证**：设 $|x_n|\le B$（$B\ge0$）对一切 $n$ 成立，则 $\{x_n\}$ 有收敛子列。
    
    **已知**：确界原理、Archimedean 性质与区间套定理（[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的定义 1.2、定理 1.1 与定理 3.1）；定义 3.1；定义 1.1。
    
    **第一步（二分造区间套）**：令 $I_0=[-B,B]$。若 $I_j$ 含 $\{x_n\}$ 的无穷多项，把 $I_j$ 二等分；两半至少有一半仍含无穷多项（否则两半合起来只含有限多项），取这一半为 $I_{j+1}$。于是 $I_0\supset I_1\supset\cdots$，且 $I_j$ 的长度为 $2B/2^j$。
    
    **第二步（验证区间套条件）**：任给 $\varepsilon>0$，由 Archimedean 性质取 $J\in\mathbb{N}$ 使 $J>2B/\varepsilon$。对 $j\ge1$ 由归纳法得 $2^j\ge j$（$2^1=2\ge1$，且 $2^j\ge j$ 推出 $2^{j+1}\ge2j\ge j+1$），故 $j\ge J$ 时 $2B/2^j\le2B/j<\varepsilon$；于是 $\{I_j\}$ 是区间套。
    
    **第三步（取公共点与子列）**：由区间套定理，存在唯一的 $L$ 属于一切 $I_j$。每个 $I_j$ 含 $\{x_n\}$ 的无穷多项，故可依次取 $n_1<n_2<\cdots$ 使 $x_{n_j}\in I_j$。
    
    **第四步（估计距离）**：写 $I_j=[a_j,b_j]$，则 $a_j\le L\le b_j$ 且 $a_j\le x_{n_j}\le b_j$，故 $|x_{n_j}-L|\le b_j-a_j<\varepsilon$ 对 $j\ge J$ 成立。
    
    **结论**：$x_{n_j}\to L$，即 $\{x_n\}$ 有收敛子列。$\square$

注：有界性不能去掉：$x_n=n$ 无界；它的任一子列满足 $n_k\ge k$（命题 3.1），故无界，若它有收敛子列，由命题 1.2 该子列应有界，矛盾。

## 4. Cauchy 列与完备性

单调收敛要先有单调性，Bolzano–Weierstrass 要先用有界性；对只由「项与项越来越近」给出的数列，两者都不便使用。Cauchy 性只比较数列内部的项差，却恰好等价于收敛；这一等价正是 $\mathbb{R}$ 完备性的核心，在 $\mathbb{Q}$ 中会失效。

!!! abstract "定义 4.1（Cauchy 列）"
    若对每个 $\varepsilon>0$ 存在 $M\in\mathbb{N}$，使 $n,k\ge M$ 时 $|x_n-x_k|<\varepsilon$，则称 $\{x_n\}$ 为**Cauchy 列**（Cauchy sequence）。

!!! abstract "命题 4.1（Cauchy 列有界）"
    Cauchy 列必有界。

??? note "证明"
    **要证**：存在 $B\in\mathbb{R}$ 使 $|x_n|\le B$ 对一切 $n$ 成立。
    
    **已知**：定义 4.1；三角不等式（[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的定理 2.1）。
    
    **第一步（尾部被 $M$ 这一项控制）**：取 $\varepsilon=1$，存在 $M\in\mathbb{N}$ 使 $n,k\ge M$ 时 $|x_n-x_k|<1$。固定 $k=M$，则 $n\ge M$ 时 $|x_n|\le|x_n-x_M|+|x_M|<1+|x_M|$。
    
    **第二步（并上有限项）**：令 $B=\max\{|x_1|,\dots,|x_M|,1+|x_M|\}$。对 $n\le M$ 有 $|x_n|\le B$，对 $n>M$ 由第一步有 $|x_n|<1+|x_M|\le B$。
    
    **结论**：Cauchy 列有界。$\square$

注：有界不是 Cauchy 的充分条件：$x_n=(-1)^n$ 有界，但 $|x_{2k}-x_{2k+1}|=2$ 对一切 $k$ 成立；若它是 Cauchy 列，取 $\varepsilon=1$ 得 $M$ 使 $n,k\ge M$ 时项差小于 $1$，取 $k$ 使 $2k\ge M$ 即与 $|x_{2k}-x_{2k+1}|=2$ 矛盾。

!!! abstract "定理 4.1（Cauchy 判据）"
    实数列 $\{x_n\}$ 收敛当且仅当它是 Cauchy 列。

??? note "证明"
    **要证**：若 $\{x_n\}$ 收敛则它是 Cauchy 列；反之，若它是 Cauchy 列则收敛。
    
    **已知**：定义 1.1、定义 4.1；命题 4.1；定理 3.1；命题 3.1；三角不等式（[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的定理 2.1）。
    
    **第一步（收敛推出 Cauchy）**：设 $x_n\to x$。任给 $\varepsilon>0$，取 $M$ 使 $n\ge M$ 时 $|x_n-x|<\varepsilon/2$；则 $n,k\ge M$ 时 $|x_n-x_k|\le|x_n-x|+|x-x_k|<\varepsilon$。
    
    **第二步（Cauchy 推出有界并抽子列）**：设 $\{x_n\}$ 是 Cauchy 列。由命题 4.1 它有界，由定理 3.1 存在子列 $x_{n_j}\to x$。
    
    **第三步（整个数列跟着子列走）**：任给 $\varepsilon>0$，取 $M_1$ 使 $n,k\ge M_1$ 时 $|x_n-x_k|<\varepsilon/2$；由 $x_{n_j}\to x$ 取 $J_1$ 使 $j\ge J_1$ 时 $|x_{n_j}-x|<\varepsilon/2$。由命题 3.1 的 $n_j\ge j$，取 $j\ge\max\{J_1,M_1\}$，则 $n_j\ge M_1$。于是 $n\ge M_1$ 时 $|x_n-x|\le|x_n-x_{n_j}|+|x_{n_j}-x|<\varepsilon$。
    
    **结论**：$\{x_n\}$ 收敛到 $x$，故 Cauchy 性等价于收敛。$\square$

注：Cauchy 判据是 $\mathbb{R}$ 完备性的序列形式，在 $\mathbb{Q}$ 内不成立。取 $\sqrt2$ 的十进制截断 $q_n=\lfloor10^n\sqrt2\rfloor/10^n\in\mathbb{Q}$，则 $0\le\sqrt2-q_n<10^{-n}$。任给 $\varepsilon>0$，取 $N$ 使 $2\cdot10^{-N}<\varepsilon$，则 $m,k\ge N$ 时

$$|q_m-q_k|\le|q_m-\sqrt2|+|\sqrt2-q_k|<2\cdot10^{-N}<\varepsilon,$$

故 $\{q_n\}$ 是 Cauchy 列。若它在 $\mathbb{Q}$ 内收敛到 $q$，由极限唯一（命题 1.1）与 $q_n\to\sqrt2$ 得 $q=\sqrt2$；但 $\sqrt2\notin\mathbb{Q}$（若 $\sqrt2=p/r$ 为最简分数，则 $p^2=2r^2$ 迫使 $p,r$ 都为偶数），矛盾，故 $\mathbb{Q}$ 不完备。

## 例题

!!! example "例 1（递归数列的极限）"
    设 $x_1=1$，$x_{n+1}=\sqrt{2+x_n}$。证明 $\{x_n\}$ 收敛并求极限。

??? note "解答"
    **目标**：证明 $\{x_n\}$ 单调递增且有上界 $2$，由定理 2.1 得到极限 $L=\sup\{x_n\}$，再证明 $L=2$。
    
    **第一步（归纳证上界与单调性）**：$x_1=1\le2$；若 $x_n\le2$，则 $x_{n+1}=\sqrt{2+x_n}\le\sqrt4=2$，故 $x_n\le2$ 对一切 $n$ 成立。由 $x_1=1$ 与 $\sqrt{\cdot}\ge0$ 归纳知 $x_n\ge0$；又 $x_{n+1}^2-x_n^2=(2-x_n)(1+x_n)\ge0$，故 $x_{n+1}\ge x_n$。
    
    **第二步（极限存在且是上确界）**：由定理 2.1，$L=\lim_{n\to\infty}x_n=\sup\{x_n:n\in\mathbb{N}\}$ 存在，且 $L\ge x_1=1$、$L\le2$。
    
    **第三步（由递推式确定 $L$）**：由 $x_{n+1}\le L$ 得 $L^2\ge x_{n+1}^2=2+x_n$；对任意 $\varepsilon>0$，由[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的命题 1.1 (ii) 取 $n$ 使 $x_n>L-\varepsilon$，代入得 $L^2>2+L-\varepsilon$。于是 $L^2\ge2+L$（$\varepsilon$ 任意，再用[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的命题 1.1 (i)），即 $(L-2)(L+1)\ge0$；结合 $L\ge1$ 得 $L\ge2$。
    
    **结论**：$\lim_{n\to\infty}x_n=2$。$\square$

!!! example "例 2（夹逼压掉振荡）"
    求 $\lim_{n\to\infty}\dfrac{(-1)^nn}{n^2+1}$，并说明为什么不能把分子、分母的极限分别求出再相除。

??? note "解答"
    **目标**：用引理 2.1 把振荡因子 $(-1)^n$ 压掉。
    
    **第一步（$1/n\to0$）**：任给 $\varepsilon>0$，由 Archimedean 性质（[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的定理 1.1 (i)）取 $M\in\mathbb{N}$ 使 $M>1/\varepsilon$，则 $n\ge M$ 时 $0<1/n<\varepsilon$。
    
    **第二步（夹住）**：对一切 $n$ 有 $-n/(n^2+1)\le(-1)^nn/(n^2+1)\le n/(n^2+1)$，且 $0<n/(n^2+1)<1/n$。右端趋于 $0$；左端是右端的相反数，由定义 1.1 也趋于 $0$。于是由引理 2.1，极限为 $0$。
    
    **结论**：极限为 $0$；分子 $(-1)^nn$ 无界，故由命题 1.2 发散，分母 $n^2+1$ 无界，故不能用两个收敛数列的极限相除来求这个商。$\square$

## 习题

1. 用定义证明 $\lim_{n\to\infty}\dfrac{3n+1}{n+2}=3$；再举例说明 $x_n<y_n$ 对一切 $n$ 成立不能推出 $\lim x_n<\lim y_n$。
2. 设 $x_{2k}\to x$ 且 $x_{2k+1}\to x$。证明 $x_n\to x$。
3. 设 $|x_{n+1}-x_n|<2^{-n}$ 对一切 $n$ 成立。证明 $\{x_n\}$ 是 Cauchy 列。

??? note "习题答案"
    **1.** 任给 $\varepsilon>0$，取 $M>5/\varepsilon$，则 $n\ge M$ 时 $\left|\dfrac{3n+1}{n+2}-3\right|=\dfrac{5}{n+2}<\dfrac5n<\varepsilon$，故极限为 $3$。取 $x_n=-1/n$、$y_n=1/n$，则 $x_n<y_n$ 对一切 $n$ 成立，而两个极限都是 $0$。
    
    **2.** 任给 $\varepsilon>0$，取 $K_1$ 使 $k\ge K_1$ 时 $|x_{2k}-x|<\varepsilon$，取 $K_2$ 使 $k\ge K_2$ 时 $|x_{2k+1}-x|<\varepsilon$。令 $M=\max\{2K_1,2K_2+1\}$，则 $n\ge M$ 时：若 $n=2k$，则由 $2k\ge M\ge2K_1$ 得 $k\ge K_1$；若 $n=2k+1$，则由 $2k+1\ge M\ge2K_2+1$ 得 $k\ge K_2$。两种情形都有 $|x_n-x|<\varepsilon$。
    
    **3.** 设 $m>n$，把差拆成相邻项之和并用三角不等式：$|x_m-x_n|\le\sum_{k=n}^{m-1}|x_{k+1}-x_k|<\sum_{k=n}^{m-1}2^{-k}=2^{1-n}-2^{1-m}<2^{1-n}$。任给 $\varepsilon>0$，由 $2^{M-1}\ge M$ 与 Archimedean 性质取 $M>1/\varepsilon$，则 $m>n\ge M$ 时 $|x_m-x_n|<2^{1-M}<\varepsilon$。

## 相关页面

- [实数、绝对值与上确界](lebl-reals-sequences-supremum.md)：本页用它的确界原理、$\varepsilon$ 判据、Archimedean 性质、三角不等式与区间套定理证明单调收敛、Bolzano–Weierstrass 与 Cauchy 判据。
- [级数与收敛判别](lebl-reals-sequences-series.md)：级数的各判别法最终都化归为本页的定理 2.1 与定理 4.1。
- [连续与导数](lebl-continuity-derivative.md)：把 $\varepsilon$-$N$ 换成 $\varepsilon$-$\delta$，用本页的定理 2.1 与定理 3.1 证明闭区间上的整体性质。
- [函数列与度量空间](lebl-function-sequences.md)：把 Cauchy 判据抽成完备度量空间，本页的 $\mathbb{R}$ 是第一个例子。
- [R 的拓扑与连续函数](hunter-topology.md)：有界数列必有收敛子列这件事，在拓扑语言里就是闭区间的紧性。
