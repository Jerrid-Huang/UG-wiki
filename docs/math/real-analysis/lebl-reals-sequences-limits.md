# 数列极限、Cauchy 列与完备性

收敛的定义要用到极限值本身，而许多数列我们只知道「应该收敛」却说不出极限。本页先给出 $\varepsilon$-$N$ 语言与它的第一条推论（极限唯一），再用确界原理导出单调收敛与夹逼，最后用子列与 Cauchy 列把「收敛」改写成数列内部就能检验的性质。

!!! tip "前置与后续"
    前置：[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的确界原理、$\varepsilon$ 判据与三角不等式。后续：[级数与收敛判别](lebl-reals-sequences-series.md) 把每个判别法都化归为本页的单调收敛定理与 Cauchy 判据；[连续与导数](lebl-continuity-derivative.md) 把这套语言换成函数极限。

## 1. 数列极限与唯一性

数列是 $\mathbb{N}$ 到 $\mathbb{R}$ 的函数。收敛的定义把「越来越近」换成一列可以逐项验证的不等式，其中下标 $M$ 允许依赖 $\varepsilon$，这是每个证明的用力点。

!!! abstract "定义 1.1（数列与极限）"
    数列是函数 $x:\mathbb{N}\to\mathbb{R}$，第 $n$ 项记作 $x_n$。若存在 $x\in\mathbb{R}$，使对每个 $\varepsilon>0$ 都有 $M\in\mathbb{N}$ 满足
    
    $$|x_n-x|<\varepsilon\quad\text{对一切 } n\ge M,$$
    
    则称 $\{x_n\}$ **收敛**于 $x$，$x$ 称为**极限**，记作 $\lim_{n\to\infty}x_n=x$；否则称**发散**。若存在 $B$ 使 $|x_n|\le B$ 对一切 $n$ 成立，称数列**有界**。

!!! abstract "命题 1.1（极限唯一）"
    收敛数列的极限唯一。

??? note "证明"
    **要证**：若 $\{x_n\}$ 同时收敛到 $x$ 与 $y$，则 $x=y$。
    
    **已知**：定义 1.1；三角不等式（[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的定理 2.1）；$\varepsilon$ 判据 (i)（同一页的命题 1.1）。
    
    **第一步（各取一半精度）**：任给 $\varepsilon>0$，取 $M_1$ 使 $n\ge M_1$ 时 $|x_n-x|<\varepsilon/2$，取 $M_2$ 使 $n\ge M_2$ 时 $|x_n-y|<\varepsilon/2$。
    
    **第二步（公共下标处估计）**：取 $n\ge\max\{M_1,M_2\}$，则 $|x-y|=|(x_n-y)-(x_n-x)|\le|x_n-y|+|x_n-x|<\varepsilon$。
    
    **结论**：$\varepsilon$ 任意，由 $\varepsilon$ 判据 (i) 得 $|x-y|\le0$，即 $x=y$。$\square$

## 2. 单调收敛与夹逼

单调有界的数列一定收敛，而且极限就是它的上确界——这是确界原理最直接的后果，也是本页唯一「不靠猜测极限值就能证明收敛」的入口。

!!! abstract "定理 2.1（单调收敛定理）"
    单调数列有界当且仅当收敛。若 $\{x_n\}$ 单调递增且有上界，则 $\lim x_n=\sup\{x_n:n\in\mathbb{N}\}$；若单调递减且有下界，则 $\lim x_n=\inf\{x_n:n\in\mathbb{N}\}$。

??? note "证明"
    **要证**：单调递增且有上界的数列收敛到其上确界。
    
    **已知**：确界原理（[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的定义 1.2）；$\varepsilon$ 判据 (ii)（同一页的命题 1.1）；单调递增即 $x_n\le x_{n+1}$ 对一切 $n$ 成立。
    
    **第一步（上确界存在）**：设 $\{x_n\}$ 单调递增且有上界，令 $b=\sup\{x_n:n\in\mathbb{N}\}$。
    
    **第二步（用 $\varepsilon$ 找到突破项）**：任给 $\varepsilon>0$，由 $\varepsilon$ 判据 (ii) 存在 $M$ 使 $x_M>b-\varepsilon$。
    
    **第三步（单调性顶住尾部）**：$n\ge M$ 时 $x_n\ge x_M>b-\varepsilon$，又 $x_n\le b$，故 $|x_n-b|=b-x_n\le b-x_M<\varepsilon$。
    
    **结论**：$\{x_n\}$ 收敛到 $b$；递减情形对 $\{-x_n\}$ 使用同一结论。$\square$

!!! abstract "引理 2.1（夹逼引理）"
    设 $a_n\le x_n\le b_n$ 对一切 $n$ 成立，且 $\{a_n\}$、$\{b_n\}$ 都收敛到 $x$，则 $\{x_n\}$ 收敛到 $x$。

??? note "证明"
    **要证**：对任意 $\varepsilon>0$，充分大之后 $x_n\in(x-\varepsilon,x+\varepsilon)$。
    
    **已知**：$a_n\to x$、$b_n\to x$（定义 1.1）；$a_n\le x_n\le b_n$。
    
    **第一步（两条边各进 $\varepsilon$）**：取 $M_1$ 使 $n\ge M_1$ 时 $|a_n-x|<\varepsilon$，取 $M_2$ 使 $n\ge M_2$ 时 $|b_n-x|<\varepsilon$。
    
    **第二步（夹住）**：$n\ge\max\{M_1,M_2\}$ 时 $x-\varepsilon<a_n\le x_n\le b_n<x+\varepsilon$。
    
    **结论**：故 $|x_n-x|<\varepsilon$，$\{x_n\}$ 收敛到 $x$。$\square$

## 3. 子列与 Bolzano–Weierstrass

子列是从原数列里挑出无穷多项再按原顺序排成的数列。它的价值在于：即使原数列发散，也总能从有界数列中挑出一条收敛的子列，这使得「有界」成为可用的紧致性替代品。

!!! abstract "定义 3.1（子列与极限点）"
    设 $n_1<n_2<\cdots$ 是严格递增的自然数序列，则 $\{x_{n_k}\}_{k=1}^\infty$ 称为 $\{x_n\}$ 的**子列**（subsequence）；若子列收敛到 $L$，称 $L$ 为原数列的**极限点**（cluster point）。

!!! abstract "定理 3.1（Bolzano–Weierstrass）"
    有界数列必有收敛子列。

??? note "证明"
    **要证**：每个有界数列都能抽出收敛子列。
    
    **已知**：确界原理与 Archimedean 性质（[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的定义 1.2 与定理 1.1）；区间套定理（同一页的定理 3.1）；二分法。
    
    **第一步（二分造区间套）**：设 $|x_n|\le B$，令 $I_0=[-B,B]$。把 $I_j$ 二等分，取含 $\{x_n\}$ 无穷多项的一半作为 $I_{j+1}$，得 $I_0\supset I_1\supset\cdots$，且 $I_j$ 的长度为 $2B/2^j$。
    
    **第二步（验证区间套条件）**：任给 $\varepsilon>0$，由 Archimedean 性质取 $J$ 使 $J>2B/\varepsilon$；又 $2^j\ge j$ 可由归纳法验证，故 $j\ge J$ 时 $2B/2^j\le 2B/j<\varepsilon$。于是 $\{I_j\}$ 是区间套。
    
    **第三步（区间套定理给出唯一公共点）**：由区间套定理，存在唯一的 $L$ 属于一切 $I_j$，并且 $L\in I_j$ 与 $x_{n_j}\in I_j$ 同时成立。
    
    **第四步（抽子列）**：每个 $I_j$ 含无穷多项，故可依次取 $n_j>n_{j-1}$ 使 $x_{n_j}\in I_j$。于是 $|x_{n_j}-L|\le\beta_j-\alpha_j$，其中 $I_j=[\alpha_j,\beta_j]$，故 $j\ge J$ 时 $|x_{n_j}-L|<\varepsilon$。
    
    **结论**：$\{x_{n_j}\}$ 是收敛到 $L$ 的子列。$\square$

## 4. Cauchy 列与完备性

Cauchy 列把收敛写成数列内部的性质：只要项与项之间越来越近，就一定有极限。这个「有」正是 $\mathbb{R}$ 的完备性，在 $\mathbb{Q}$ 内不成立（取 $\sqrt2$ 的有理近似列即可）。

!!! abstract "定义 4.1（Cauchy 列）"
    若对每个 $\varepsilon>0$ 存在 $M\in\mathbb{N}$，使 $n,k\ge M$ 时 $|x_n-x_k|<\varepsilon$，称 $\{x_n\}$ 为 **Cauchy 列**（Cauchy sequence）。

!!! abstract "命题 4.1（Cauchy 列有界）"
    Cauchy 列必有界。

??? note "证明"
    **要证**：存在 $B$ 使 $|x_n|\le B$ 对一切 $n$ 成立。
    
    **已知**：定义 4.1；三角不等式（[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的定理 2.1）。
    
    **第一步（尾部有界）**：取 $M$ 使 $n,k\ge M$ 时 $|x_n-x_k|<1$。在 $n\ge M$ 时把 $k$ 取作 $M$，得 $|x_n|=|(x_n-x_M)+x_M|\le|x_n-x_M|+|x_M|<1+|x_M|$。
    
    **第二步（并上有限项）**：令 $B=\max\{|x_1|,\dots,|x_{M-1}|,1+|x_M|\}$。
    
    **结论**：$|x_n|\le B$ 对一切 $n$ 成立。$\square$

!!! abstract "定理 4.1（Cauchy 判据）"
    实数列收敛当且仅当它是 Cauchy 列。

??? note "证明"
    **要证**：两个方向。
    
    **已知**：定义 1.1、定义 4.1；Bolzano–Weierstrass（定理 3.1）；Cauchy 列有界（命题 4.1）；三角不等式（[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的定理 2.1）。
    
    **第一步（收敛推出 Cauchy）**：设 $x_n\to x$。任给 $\varepsilon>0$，取 $M$ 使 $n\ge M$ 时 $|x_n-x|<\varepsilon/2$，则 $n,k\ge M$ 时 $|x_n-x_k|\le|x_n-x|+|x-x_k|<\varepsilon$。
    
    **第二步（Cauchy 推出有界并抽子列）**：设 $\{x_n\}$ 是 Cauchy 列。由命题 4.1 它有界，由定理 3.1 存在子列 $x_{n_j}\to x$。
    
    **第三步（整个数列跟着子列走）**：任给 $\varepsilon>0$，取 $M_1$ 使 $n,k\ge M_1$ 时 $|x_n-x_k|<\varepsilon/2$；再取 $j$ 使 $n_j\ge M_1$ 且 $|x_{n_j}-x|<\varepsilon/2$。则 $n\ge M_1$ 时 $|x_n-x|\le|x_n-x_{n_j}|+|x_{n_j}-x|<\varepsilon$。
    
    **结论**：$\{x_n\}$ 收敛到 $x$，Cauchy 性与收敛性等价。$\square$

## 例题

!!! example "例 1（递归数列的极限）"
    设 $x_1=1$，$x_{n+1}=\sqrt{2+x_n}$。证明 $\{x_n\}$ 收敛并求极限。

??? note "解答"
    **目标**：先用归纳法证明 $x_n\le2$ 与单调递增，由定理 2.1 得到极限存在，最后对递推式取极限。
    
    归纳证上界：$x_1=1\le2$；若 $x_n\le2$，则 $x_{n+1}=\sqrt{2+x_n}\le\sqrt4=2$。再证递增：$x_{n+1}^2-x_n^2=(2+x_n)-x_n^2=(2-x_n)(1+x_n)\ge0$，且 $x_{n+1}$ 与 $x_n$ 都非负，故 $x_{n+1}\ge x_n$。由定理 2.1，$L=\lim x_n$ 存在且 $L=\sup\{x_n\}\ge x_1=1$；对 $x_{n+1}^2=2+x_n$ 两边用同一极限得 $L^2=2+L$，即 $(L-2)(L+1)=0$。因 $L\ge1$，故 $L=2$。$\square$

!!! example "例 2（夹逼压掉振荡）"
    求 $\lim_{n\to\infty}\dfrac{(-1)^nn}{n^2+1}$，并说明为什么不能把分子、分母的极限分别求出再相除。

??? note "解答"
    **目标**：用引理 2.1 把振荡因子 $(-1)^n$ 压掉。
    
    先确认 $1/n\to0$：任给 $\varepsilon>0$，由 Archimedean 性质取 $M>1/\varepsilon$，则 $n\ge M$ 时 $0<1/n<\varepsilon$。
    
    对一切 $n$ 有 $-n/(n^2+1)\le(-1)^nn/(n^2+1)\le n/(n^2+1)$，且 $0<n/(n^2+1)<1/n$。两端都趋于 $0$，由引理 2.1 得极限为 $0$。分子 $(-1)^nn$ 本身发散，分母的极限为无穷，故商的极限不能由两个极限相除得到；夹逼把振荡交给「两端同趋于零」来控制。$\square$

## 习题

1. 用定义证明 $\lim_{n\to\infty}\dfrac{3n+1}{n+2}=3$；再举例说明 $x_n<y_n$ 对一切 $n$ 成立不能推出 $\lim x_n<\lim y_n$。
2. 设 $x_{2k}\to x$ 且 $x_{2k+1}\to x$。证明 $x_n\to x$。
3. 设 $|x_{n+1}-x_n|<2^{-n}$ 对一切 $n$ 成立。证明 $\{x_n\}$ 是 Cauchy 列。

??? note "习题答案"
    **1.** 任给 $\varepsilon>0$，取 $M>5/\varepsilon$，则 $n\ge M$ 时 $\left|\dfrac{3n+1}{n+2}-3\right|=\dfrac{\lvert -5\rvert}{n+2}=\dfrac{5}{n+2}<\dfrac5n<\varepsilon$，故极限为 $3$。取 $x_n=-1/n$、$y_n=1/n$，则 $x_n<y_n$ 对一切 $n$ 成立，而两个极限都是 $0$。
    
    **2.** 任给 $\varepsilon>0$，取 $K_1$ 使 $k\ge K_1$ 时 $|x_{2k}-x|<\varepsilon$，取 $K_2$ 使 $k\ge K_2$ 时 $|x_{2k+1}-x|<\varepsilon$。令 $M=\max\{2K_1,2K_2+1\}$，则 $n\ge M$ 时：若 $n=2k$，则 $k\ge K_1$；若 $n=2k+1$，则 $2k+1\ge2K_2+1$ 给出 $k\ge K_2$。两种情形都有 $|x_n-x|<\varepsilon$。
    
    **3.** 设 $m>n$，把差拆成相邻项之和并用三角不等式：$|x_m-x_n|\le\sum_{k=n}^{m-1}|x_{k+1}-x_k|<\sum_{k=n}^{\infty}2^{-k}=2^{1-n}$。任给 $\varepsilon>0$，由 $2^j\ge j+1$ 与 Archimedean 性质取 $M$ 使 $2^{M-1}>1/\varepsilon$，则 $m>n\ge M$ 时 $|x_m-x_n|<2^{1-M}<\varepsilon$。

## 相关页面

- [实数、绝对值与上确界](lebl-reals-sequences-supremum.md)：本页每个证明都在用它的确界原理、$\varepsilon$ 判据与三角不等式。
- [级数与收敛判别](lebl-reals-sequences-series.md)：级数的四类判别法都是本页定理 2.1 与定理 4.1 的改写。
- [连续与导数](lebl-continuity-derivative.md)：把 $\varepsilon$-$N$ 换成 $\varepsilon$-$delta$，同一套估计原封不动地搬过去。
- [函数列与度量空间](lebl-function-sequences.md)：把 Cauchy 判据抽成「完备度量空间」，本页的 $\mathbb{R}$ 是第一个例子。
- [R 的拓扑与连续](hunter-topology.md)：有界数列必有收敛子列这件事，在拓扑语言里就是闭区间的紧性。
