# 实数、序列与级数

分析学只在 $\mathbb{R}$ 上做三件事：比较大小、做四则运算、取上确界；前两件由有序域打包，第三件由确界原理给出，而后者正是 $\mathbb{R}$ 与 $\mathbb{Q}$ 的分界。本页先把这三件事固定成公理，导出绝对值与三角不等式，再把「靠近」改写成 $\varepsilon$ 与 $N$ 的语言，用单调收敛定理与 Cauchy 判据刻画收敛，最后把级数化归为部分和序列并给出四类判别法。

!!! tip "前置与后续"
    前置：[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md) 中的集合语言与归纳法。后续：[连续与导数](lebl-continuity-derivative.md) 把 $\varepsilon$-$N$ 换成 $\varepsilon$-$\delta$，[Riemann 积分](lebl-integral.md) 继续使用上、下确界；范数形式的不等式见[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)。

## 1. 实数公理与确界原理

比较大小与四则运算由「有序域」一次给出；真正让分析学成为可能的是第三条：任何有上界的非空数集都有最小上界。$\mathbb{Q}$ 满足前两条而不满足第三条。

!!! abstract "定义 1.1（有序域）"
    设 $F$ 是域，$<$ 是 $F$ 上的全序。若对任意 $x,y,z\in F$ 有 (i) $x<y$ 蕴含 $x+z<y+z$；(ii) $x>0$ 且 $y>0$ 蕴含 $xy>0$，则称 $F$ 为**有序域**（ordered field），$x>0$ 的 $x$ 称为**正数**。$\mathbb{Q}$ 与 $\mathbb{R}$ 都是有序域；$\mathbb{Z}$ 不是域，因为 $2x=1$ 在 $\mathbb{Z}$ 中无解。

!!! abstract "定义 1.2（上确界、下确界与确界原理）"
    设 $E\subset S$，$S$ 为有序集。若存在 $b\in S$ 使 $x\le b$ 对一切 $x\in E$ 成立，称 $E$ **有上界**，$b$ 为**上界**；若上界 $b_0$ 还满足 $b_0\le b$ 对一切上界 $b$ 成立，称 $b_0$ 为 $E$ 的**上确界**（supremum），记作 $\sup E$。把 $\le$ 反向即得**下界**与**下确界** $\inf E$。
    
    若有序域 $F$ 的每个非空有上界子集都有上确界，称 $F$ 满足**确界原理**（least-upper-bound property），也称**完备性**。

上确界若存在必唯一：两个上确界互相 $\le$，故相等；但它不必属于 $E$，例如 $E=\{x\in\mathbb{Q}:x<1\}$ 的 $\sup$ 是 $1\notin E$。分析中每次「取到足够靠近上确界的点」都依赖下面这条判据。

!!! abstract "命题 1.1（$\varepsilon$ 判据）"
    (i) 若 $x\le\varepsilon$ 对一切 $\varepsilon>0$ 成立，则 $x\le0$。
    (ii) 若 $S\subset\mathbb{R}$ 非空且有上界 $b=\sup S$，则对每个 $\varepsilon>0$ 存在 $x\in S$ 使 $b-\varepsilon<x\le b$。

??? note "证明"
    **要证**：两条 $\varepsilon$ 判据。
    
    **已知**：$\mathbb{R}$ 是有序域；$b$ 是 $S$ 的上界且是最小上界（定义 1.2）。
    
    **第一步（(i) 反证）**：设 $x>0$，取 $\varepsilon=x/2>0$，则假设给出 $x\le x/2$，两边加 $-x/2$ 得 $x/2\le0$，与 $x>0$ 矛盾。
    
    **第二步（(ii) 用最小性）**：设 $\varepsilon>0$，则 $b-\varepsilon<b$，由 $b$ 最小知 $b-\varepsilon$ 不是 $S$ 的上界。
    
    **第三步（翻译成存在性）**：故存在 $x\in S$ 使 $x>b-\varepsilon$；又 $b$ 是上界，故 $x\le b$。
    
    **结论**：(i)(ii) 都成立；(ii) 是后文判断级数收敛的标准手段。$\square$

!!! abstract "定理 1.1（Archimedean 性质与稠密性）"
    设 $x,y\in\mathbb{R}$。(i) 若 $x>0$，则存在 $n\in\mathbb{N}$ 使 $nx>y$；(ii) 若 $x<y$，则存在 $r\in\mathbb{Q}$ 使 $x<r<y$。

??? note "证明"
    **要证**：$\mathbb{N}$ 无上界，且任意两个实数之间有一个有理数。
    
    **已知**：确界原理（定义 1.2）；$\mathbb{N}$ 的良序性（非空子集有最小元）；$\mathbb{Q}$ 对四则运算封闭。
    
    **第一步（反设 $\mathbb{N}$ 有上界）**：设 $b=\sup\mathbb{N}$。因 $b-1<b$ 且 $b$ 最小，$b-1$ 不是上界，故有 $m\in\mathbb{N}$ 使 $m>b-1$。
    
    **第二步（加一得矛盾）**：于是 $m+1>b$，而 $m+1\in\mathbb{N}$，与 $b$ 是上界矛盾；故 $\mathbb{N}$ 无上界，即 (i)（对 $y/x$ 用一次即可）。
    
    **第三步（(ii) 先设 $x\ge0$）**：由 $y-x>0$ 与 (i) 取 $n$ 使 $n(y-x)>1$；再由 (i) 知 $A=\{k\in\mathbb{N}:k>nx\}$ 非空，取其最小元 $m$，则 $m>nx$ 即 $x<m/n$；而 $m-1\notin A$，故 $m-1\le nx$，即 $m\le nx+1<nx+ny$，于是 $m/n<y$。
    
    **第四步（负数情形）**：若 $x<0<y$ 取 $r=0$；若 $y\le0$，则 $0\le-y<-x$，由第三步取有理数 $q$ 使 $-y<q<-x$，令 $r=-q$。
    
    **结论**：$\mathbb{N}$ 无上界，且区间 $(x,y)$ 内必含有理数。$\square$

因此 $\sqrt2$ 可以用 $\sup\{x\in\mathbb{R}:x^2<2\}$ 造出来（教材 §1.2 的完整论证）；把同一构造限制在 $\mathbb{Q}$ 上，可见 $\{x\in\mathbb{Q}:x^2<2\}$ 若有有理上确界 $q$ 就必有 $q^2=2$，而这是不可能的：若有理数 $m/n$（最简）满足 $m^2=2n^2$，则 $2\mid m$ 与 $2\mid n$ 同时成立，矛盾。

## 2. 绝对值与不等式

绝对值把「大小」从「符号」中剥出来，$|x-y|$ 就是数轴上的距离；全页的 $\varepsilon$-接近都由它度量，而估计十有八九始于三角不等式。

!!! abstract "定义 2.1（绝对值）"
    对 $x\in\mathbb{R}$ 定义
    
    $$|x|=\begin{cases}x,&x\ge0,\\ -x,&x<0.\end{cases}$$
    
    它等于到原点的距离，且 $|x|=\max\{x,-x\}$。

!!! abstract "命题 2.1（绝对值的基本性质）"
    对任意 $x,y\in\mathbb{R}$：(i) $|x|\ge0$，且 $|x|=0$ 当且仅当 $x=0$；(ii) $|-x|=|x|$；(iii) $|xy|=|x||y|$；(iv) $|x|^2=x^2$；(v) $|x|\le y$ 当且仅当 $-y\le x\le y$；(vi) $-|x|\le x\le|x|$。

??? note "证明"
    **要证**：六条性质，其中 (v) 把绝对值不等式翻译成双边夹。
    
    **已知**：定义 2.1；有序域中 $x\ge0$ 与 $-x\le0$ 等价（定义 1.1）。
    
    **第一步（(i)–(iv) 分类讨论）**：$x\ge0$ 时 $|x|=x\ge0$；$x<0$ 时 $|x|=-x>0$，故 (i)。又 $|-x|$ 与 $|x|$ 在 $x$ 变号时互换，得 (ii)。对 (iii)：同号时 $|xy|=xy=|x||y|$，异号时 $|xy|=-xy=(-x)y=|x||y|$。(iv) 由 $|x|=\pm x$ 平方得到。
    
    **第二步（(v) 的必要性）**：设 $|x|\le y$。若 $x\ge0$，则 $x\le y$ 且 $-y\le0\le x$；若 $x<0$，则 $-x\le y$，乘以 $-1$ 得 $x\ge-y$，且 $x<0\le y$。
    
    **第三步（(v) 的充分性）**：设 $-y\le x\le y$。$x\ge0$ 时 $|x|=x\le y$；$x<0$ 时由 $-y\le x$ 得 $-x\le y$，即 $|x|\le y$。
    
    **结论**：(i)–(v) 成立，(vi) 是 (v) 取 $y=|x|$；(v) 是第 3、4 节全部估计的枢纽。$\square$

!!! abstract "定理 2.1（三角不等式）"
    对任意 $x,y\in\mathbb{R}$，$|x+y|\le|x|+|y|$。

??? note "证明"
    **要证**：和的绝对值不超过绝对值之和。
    
    **已知**：命题 2.1 的 (vi) 与 (v)。
    
    **第一步（各自夹住）**：$-|x|\le x\le|x|$，$-|y|\le y\le|y|$。
    
    **第二步（相加）**：两式相加得 $-(|x|+|y|)\le x+y\le|x|+|y|$。
    
    **第三步（翻译回绝对值）**：在命题 2.1 (v) 中把界取作 $|x|+|y|$，即得结论。
    
    **结论**：三角不等式成立，等号当且仅当 $x,y$ 同号或其中之一为零。$\square$

!!! abstract "推论 2.1（反向三角不等式）"
    对任意 $x,y\in\mathbb{R}$，$\big||x|-|y|\big|\le|x-y|\le|x|+|y|$。

??? note "证明"
    **要证**：两个不等式。
    
    **已知**：定理 2.1；命题 2.1 的 (ii) 与 (v)。
    
    **第一步（拆 $x$）**：$|x|=|(x-y)+y|\le|x-y|+|y|$，故 $|x|-|y|\le|x-y|$。
    
    **第二步（交换 $x,y$）**：同理 $|y|-|x|\le|x-y|$，故 $-|x-y|\le|x|-|y|\le|x-y|$。
    
    **第三步（第二式）**：$|x-y|=|x+(-y)|\le|x|+|-y|=|x|+|y|$。
    
    **结论**：由命题 2.1 (v) 得 $\big||x|-|y|\big|\le|x-y|$，与第三步的第二式合并即得。$\square$

## 3. 数列极限与单调收敛

数列是 $\mathbb{N}$ 到 $\mathbb{R}$ 的函数。收敛的定义把「越来越近」换成一列可以逐项验证的不等式，其中 $M$ 允许依赖 $\varepsilon$，这是每个证明的用力点。

!!! abstract "定义 3.1（数列与极限）"
    数列是函数 $x:\mathbb{N}\to\mathbb{R}$，第 $n$ 项记作 $x_n$。若存在 $x\in\mathbb{R}$，使对每个 $\varepsilon>0$ 都有 $M\in\mathbb{N}$ 满足
    
    $$|x_n-x|<\varepsilon\quad\text{对一切 } n\ge M,$$
    
    则称 $\{x_n\}$ **收敛**于 $x$，$x$ 称为**极限**，记作 $\lim_{n\to\infty}x_n=x$；否则称**发散**。若存在 $B$ 使 $|x_n|\le B$ 对一切 $n$ 成立，称数列**有界**。

!!! abstract "命题 3.1（极限唯一）"
    收敛数列的极限唯一。

??? note "证明"
    **要证**：若 $\{x_n\}$ 同时收敛到 $x$ 与 $y$，则 $x=y$。
    
    **已知**：定义 3.1；三角不等式；命题 1.1 (i)。
    
    **第一步（各取一半精度）**：任给 $\varepsilon>0$，取 $M_1$ 使 $n\ge M_1$ 时 $|x_n-x|<\varepsilon/2$，取 $M_2$ 使 $n\ge M_2$ 时 $|x_n-y|<\varepsilon/2$。
    
    **第二步（公共下标处估计）**：取 $n\ge\max\{M_1,M_2\}$，则 $|x-y|=|(x_n-y)-(x_n-x)|\le|x_n-y|+|x_n-x|<\varepsilon$。
    
    **结论**：$\varepsilon$ 任意，由命题 1.1 (i) 得 $|x-y|\le0$，即 $x=y$。$\square$

!!! abstract "定理 3.1（单调收敛定理）"
    单调数列有界当且仅当收敛。若 $\{x_n\}$ 单调递增且有上界，则 $\lim x_n=\sup\{x_n:n\in\mathbb{N}\}$；若单调递减且有下界，则 $\lim x_n=\inf\{x_n:n\in\mathbb{N}\}$。

??? note "证明"
    **要证**：单调递增且有上界的数列收敛到其上确界。
    
    **已知**：确界原理（定义 1.2）；命题 1.1 (ii)；单调递增即 $x_n\le x_{n+1}$ 对一切 $n$ 成立。
    
    **第一步（上确界存在）**：设 $\{x_n\}$ 单调递增且有上界，令 $b=\sup\{x_n:n\in\mathbb{N}\}$。
    
    **第二步（用 $\varepsilon$ 找到突破项）**：任给 $\varepsilon>0$，由命题 1.1 (ii) 存在 $M$ 使 $x_M>b-\varepsilon$。
    
    **第三步（单调性顶住尾部）**：$n\ge M$ 时 $x_n\ge x_M>b-\varepsilon$，又 $x_n\le b$，故 $|x_n-b|=b-x_n\le b-x_M<\varepsilon$。
    
    **结论**：$\{x_n\}$ 收敛到 $b$；递减情形对 $\{-x_n\}$ 使用同一结论。$\square$

!!! abstract "引理 3.1（夹逼引理）"
    设 $a_n\le x_n\le b_n$ 对一切 $n$ 成立，且 $\{a_n\}$、$\{b_n\}$ 都收敛到 $x$，则 $\{x_n\}$ 收敛到 $x$。

??? note "证明"
    **要证**：对任意 $\varepsilon>0$，充分大之后 $x_n\in(x-\varepsilon,x+\varepsilon)$。
    
    **已知**：$a_n\to x$、$b_n\to x$（定义 3.1）；$a_n\le x_n\le b_n$。
    
    **第一步（两条边各进 $\varepsilon$）**：取 $M_1$ 使 $n\ge M_1$ 时 $|a_n-x|<\varepsilon$，取 $M_2$ 使 $n\ge M_2$ 时 $|b_n-x|<\varepsilon$。
    
    **第二步（夹住）**：$n\ge\max\{M_1,M_2\}$ 时 $x-\varepsilon<a_n\le x_n\le b_n<x+\varepsilon$。
    
    **结论**：故 $|x_n-x|<\varepsilon$，$\{x_n\}$ 收敛到 $x$。$\square$

## 4. 子列、Cauchy 列与完备性

定义 3.1 要用到极限值本身，而许多数列我们只知道「应该收敛」却说不出极限。Cauchy 列把收敛写成数列内部的性质，再由 $\mathbb{R}$ 的完备性保证它真的收敛；中间的桥梁是有界数列必有收敛子列。

!!! abstract "定义 4.1（子列）"
    设 $n_1<n_2<\cdots$ 是严格递增的自然数序列，则 $\{x_{n_k}\}_{k=1}^\infty$ 称为 $\{x_n\}$ 的**子列**（subsequence）；若子列收敛到 $L$，称 $L$ 为原数列的**极限点**（cluster point）。

!!! abstract "定义 4.2（Cauchy 列）"
    若对每个 $\varepsilon>0$ 存在 $M\in\mathbb{N}$，使 $n,k\ge M$ 时 $|x_n-x_k|<\varepsilon$，称 $\{x_n\}$ 为 **Cauchy 列**。

!!! abstract "定理 4.1（Bolzano–Weierstrass）"
    有界数列必有收敛子列。

??? note "证明"
    **要证**：每个有界数列都能抽出收敛子列。
    
    **已知**：确界原理；定理 3.1；引理 3.1；二分法。
    
    **第一步（二分造区间套）**：设 $|x_n|\le B$，令 $I_0=[-B,B]$。把 $I_j$ 二等分，取含 $\{x_n\}$ 无穷多项的一半为 $I_{j+1}$，得 $I_0\supset I_1\supset\cdots$，$I_j$ 长为 $2B/2^j$。
    
    **第二步（左端点收敛）**：记 $I_j=[\alpha_j,\beta_j]$。由构造 $\{\alpha_j\}$ 单调递增有上界，由定理 3.1 收敛，记极限为 $L$。
    
    **第三步（抽子列）**：每个 $I_j$ 含无穷多项，归纳地取 $n_j>n_{j-1}$ 使 $x_{n_j}\in I_j$；则 $\alpha_j\le x_{n_j}\le\beta_j$，而 $\beta_j\le\alpha_j+2B/2^j\to L$，由引理 3.1 得 $x_{n_j}\to L$。
    
    **结论**：$\{x_{n_j}\}$ 是收敛子列。$\square$

!!! abstract "命题 4.1（Cauchy 列有界）"
    Cauchy 列必有界。

??? note "证明"
    **要证**：存在 $B$ 使 $|x_n|\le B$。
    
    **已知**：定义 4.2；反向三角不等式（推论 2.1）。
    
    **第一步（尾部有界）**：取 $M$ 使 $n,k\ge M$ 时 $|x_n-x_k|<1$，特别地 $|x_n|<1+|x_M|$ 对 $n\ge M$ 成立。
    
    **第二步（并上有限项）**：令 $B=\max\{|x_1|,\dots,|x_{M-1}|,1+|x_M|\}$。
    
    **结论**：$|x_n|\le B$ 对一切 $n$ 成立。$\square$

!!! abstract "定理 4.2（Cauchy 判据）"
    实数列收敛当且仅当它是 Cauchy 列。

??? note "证明"
    **要证**：两个方向。
    
    **已知**：定义 3.1、定义 4.2；定理 4.1；命题 4.1；三角不等式。
    
    **第一步（收敛推出 Cauchy）**：设 $x_n\to x$。任给 $\varepsilon>0$，取 $M$ 使 $n\ge M$ 时 $|x_n-x|<\varepsilon/2$，则 $n,k\ge M$ 时 $|x_n-x_k|\le|x_n-x|+|x-x_k|<\varepsilon$。
    
    **第二步（Cauchy 推出有界并抽子列）**：设 $\{x_n\}$ 是 Cauchy 列，由命题 4.1 有界，由定理 4.1 有子列 $x_{n_j}\to x$。
    
    **第三步（整个数列跟着子列走）**：任给 $\varepsilon>0$，取 $M_1$ 使 $n,k\ge M_1$ 时 $|x_n-x_k|<\varepsilon/2$，取 $j$ 使 $n_j\ge M_1$ 且 $|x_{n_j}-x|<\varepsilon/2$；则 $n\ge M_1$ 时 $|x_n-x|\le|x_n-x_{n_j}|+|x_{n_j}-x|<\varepsilon$。
    
    **结论**：$\{x_n\}$ 收敛到 $x$，Cauchy 性与收敛性等价。$\square$

## 5. 级数与收敛判别

级数不是「无限相加」，而是一列部分和；因此所有判别法最终都在证明部分和序列收敛，第 3、4 节的两件工具（单调收敛、Cauchy 判据）就是判别法的全部来源。

!!! abstract "定义 5.1（级数与部分和）"
    给定数列 $\{x_n\}$，形式对象 $\sum_{n=1}^\infty x_n$ 称为**级数**（series）。令 $s_k=\sum_{n=1}^k x_n$，若 $\{s_k\}$ 收敛，称级数**收敛**，并记 $\sum_{n=1}^\infty x_n=\lim_{k\to\infty}s_k$；否则称**发散**。

!!! abstract "命题 5.1（收敛级数的项趋于零）"
    若 $\sum_{n=1}^\infty x_n$ 收敛，则 $\lim_{n\to\infty}x_n=0$。

??? note "证明"
    **要证**：$x_n=s_n-s_{n-1}\to0$。
    
    **已知**：定义 5.1；收敛数列的减法法则（第 3 节）。
    
    **第一步（部分和收敛）**：设 $s_n\to s$。
    
    **第二步（相邻部分和之差）**：$x_n=s_n-s_{n-1}$，而 $s_{n-1}\to s$，故 $x_n\to s-s=0$。
    
    **结论**：项的极限必为零；逆命题不真，调和级数即反例（定理 5.2）。$\square$

!!! abstract "定理 5.1（几何级数）"
    设 $r\in\mathbb{R}$。若 $|r|<1$，则 $\sum_{n=0}^\infty r^n$ 收敛且 $\sum_{n=0}^\infty r^n=\dfrac{1}{1-r}$；若 $|r|\ge1$，则发散。

??? note "证明"
    **要证**：$|r|<1$ 时部分和趋于 $1/(1-r)$，$|r|\ge1$ 时项不趋于零。
    
    **已知**：定义 5.1；$(1-r)\sum_{n=0}^{k-1}r^n=1-r^k$；Bernoulli 不等式；命题 5.1。
    
    **第一步（闭式）**：$k\ge1$ 时 $s_k=\dfrac{1-r^k}{1-r}$。
    
    **第二步（$r^k\to0$）**：写 $|r|=1/(1+t)$，$t>0$，由 $(1+t)^k\ge1+kt$ 得 $|r|^k\le1/(1+kt)\to0$。
    
    **第三步（取极限）**：故 $s_k\to\dfrac{1}{1-r}$。
    
    **第四步（$|r|\ge1$）**：此时 $|r^n|\ge1$，项不趋于零，由命题 5.1 发散。
    
    **结论**：几何级数当 $|r|<1$ 时收敛到 $1/(1-r)$，否则发散。$\square$

!!! abstract "命题 5.2（比较判别法）"
    设 $0\le x_n\le y_n$ 对一切 $n$ 成立。若 $\sum y_n$ 收敛，则 $\sum x_n$ 收敛；若 $\sum x_n$ 发散，则 $\sum y_n$ 发散。

??? note "证明"
    **要证**：两个方向的比较。
    
    **已知**：定义 5.1；非负项级数的部分和单调递增；定理 3.1。
    
    **第一步（部分和的大小关系）**：$0\le x_n\le y_n$ 给出 $\sum_{n=1}^k x_n\le\sum_{n=1}^k y_n$ 对一切 $k$ 成立，且两个部分和序列都单调递增。
    
    **第二步（收敛一侧）**：若 $\sum y_n$ 收敛，其部分和有上界 $B$，故 $\sum_{n=1}^k x_n\le B$，由定理 3.1 知 $\sum x_n$ 收敛。
    
    **第三步（发散一侧）**：若 $\sum x_n$ 发散，其部分和无上界，由第一步的不等式 $\sum y_n$ 的部分和也无上界。
    
    **结论**：两个方向都成立；判别法只给出收敛性，不给出和的值。$\square$

!!! abstract "定理 5.2（$p$ 级数）"
    对 $p\in\mathbb{R}$，$\sum_{n=1}^\infty n^{-p}$ 收敛当且仅当 $p>1$。其中实数幂 $n^{-p}$ 按 $e^{-p\ln n}$ 理解（指数与对数在教材 §5.4 才定义），证明实际只用到 $2^{1-p}<1$ 这一比较。

??? note "证明"
    **要证**：$p\le1$ 时发散，$p>1$ 时收敛。
    
    **已知**：定理 3.1；定理 5.1；命题 5.2；按 $2$ 的幂分组的估计。
    
    **第一步（调和级数发散）**：$s_{2^j}=1+\frac12+\left(\frac13+\frac14\right)+\cdots\ge1+\frac j2\to\infty$，故 $\sum1/n$ 发散。
    
    **第二步（$p\le1$）**：$n^{-p}\ge1/n$，由命题 5.2 知级数发散。
    
    **第三步（$p>1$ 分组估计）**：第 $i$ 组有 $2^i$ 项且每项不超过 $(2^i)^{-p}$，故 $\sum_{m=2^i}^{2^{i+1}-1}m^{-p}\le(2^{1-p})^i$。
    
    **第四步（几何级数压住）**：$p>1$ 时 $2^{1-p}<1$，由定理 5.1 得
    
    $$s_{2^{j+1}-1}\le1+\sum_{i=0}^{j}\left(2^{1-p}\right)^i\le1+\frac{1}{1-2^{1-p}},$$
    
    故部分和单调递增且有界。
    
    **结论**：由定理 3.1 级数收敛；结合第二步得充要条件。$\square$

!!! abstract "命题 5.3（比值判别法与根值判别法）"
    设 $x_n\ne0$ 且 $L=\lim_{n\to\infty}|x_{n+1}|/|x_n|$ 存在。若 $L<1$，则 $\sum x_n$ 绝对收敛；若 $L>1$，则 $\sum x_n$ 发散。把 $L$ 换成 $\limsup_{n\to\infty}|x_n|^{1/n}$，结论不变。
    
    证明思路：$L<1$ 时取 $r$ 使 $L<r<1$，则充分大之后 $|x_{n+1}|\le r|x_n|$，尾部被几何级数控制（定理 5.1 与命题 5.2）；$L>1$ 时 $|x_n|$ 最终递增，项不趋于零（命题 5.1）。$L=1$ 时 $\sum1/n$ 与 $\sum1/n^2$ 给出两种结果，判别法失效。

!!! abstract "命题 5.4（交错级数判别法）"
    设 $\{x_n\}$ 单调递减、$x_n>0$ 且 $\lim_{n\to\infty}x_n=0$，则 $\sum_{n=1}^\infty(-1)^nx_n$ 收敛。

??? note "证明"
    **要证**：部分和序列收敛。
    
    **已知**：$\{x_n\}$ 单调递减趋于零；定理 3.1；引理 3.1。
    
    **第一步（偶数项部分和递减）**：$s_{2k}=\sum_{\ell=1}^k(-x_{2\ell-1}+x_{2\ell})$，每个括号 $\le0$，故 $\{s_{2k}\}$ 递减；又 $s_{2k}=-x_1+(x_2-x_3)+\cdots+x_{2k}\ge-x_1$。
    
    **第二步（偶数子列收敛）**：由定理 3.1，$s_{2k}\to a$。
    
    **第三步（奇数项贴着偶数项）**：$s_{2k+1}=s_{2k}-x_{2k+1}\to a$；而 $s_m$ 总夹在相邻的 $s_{2k}$ 与 $s_{2k+1}$ 之间，由引理 3.1 得 $s_m\to a$。
    
    **结论**：级数收敛，且和落在 $[-x_1,0]$ 内。$\square$

## 例题

!!! example "例 1（递归数列的极限）"
    设 $x_1=1$，$x_{n+1}=\sqrt{2+x_n}$。证明 $\{x_n\}$ 收敛并求极限。

??? note "解答"
    **目标**：先用归纳法证明 $x_n\le2$ 与单调递增，由定理 3.1 得极限存在，最后对递推式取极限。
    
    归纳证上界：$x_1=1\le2$；若 $x_n\le2$，则 $x_{n+1}=\sqrt{2+x_n}\le2$。再证递增：$x_{n+1}^2-x_n^2=(2-x_n)(1+x_n)\ge0$，且两边皆正，故 $x_{n+1}\ge x_n$。由定理 3.1，$L=\lim x_n$ 存在；对 $x_{n+1}^2=2+x_n$ 取极限得 $L^2=2+L$，即 $(L-2)(L+1)=0$。因 $x_n\ge1$ 故 $L\ge1$，从而 $L=2$。$\square$

!!! example "例 2（夹逼压掉振荡）"
    求 $\lim_{n\to\infty}\dfrac{(-1)^nn}{n^2+1}$，并说明为什么不能直接对分子取极限。

??? note "解答"
    **目标**：用夹逼引理把振荡因子 $(-1)^n$ 压掉。
    
    对一切 $n$ 有 $-n/(n^2+1)\le(-1)^nn/(n^2+1)\le n/(n^2+1)$，且 $0<n/(n^2+1)<1/n\to0$。两端都趋于 $0$，由引理 3.1 得极限为 $0$。分子 $(-1)^nn$ 本身发散，故四则运算法则不能直接用；夹逼把振荡交给「两端同趋于零」来控制。$\square$

!!! example "例 3（三个级数的判别）"
    判断 $\sum_{n=1}^\infty\dfrac{n+2}{n^3+5n}$、$\sum_{n=1}^\infty\dfrac{2^n}{n!}$、$\sum_{n=1}^\infty\dfrac{(-1)^n}{\sqrt n}$ 的收敛性。

??? note "解答"
    **目标**：分别用比较判别法、比值判别法、交错级数判别法。
    
    **第一式**：$\dfrac{n+2}{n^3+5n}<\dfrac{3n}{n^3}=\dfrac3{n^2}$，而 $\sum3/n^2$ 由定理 5.2（$p=2$）收敛，故原级数收敛。
    
    **第二式**：$\dfrac{|x_{n+1}|}{|x_n|}=\dfrac{2^{n+1}/(n+1)!}{2^n/n!}=\dfrac{2}{n+1}\to0<1$，由命题 5.3 绝对收敛。
    
    **第三式**：$1/\sqrt n$ 单调递减趋于 $0$，由命题 5.4 收敛；但 $\sum1/\sqrt n$ 由定理 5.2（$p=1/2$）发散，故它条件收敛。$\square$

## 习题

1. 设 $a,b\ge0$ 且 $a\le b+\varepsilon$ 对一切 $\varepsilon>0$ 成立，证明 $a\le b$。
2. 用定义证明 $\lim_{n\to\infty}\dfrac{3n+1}{n+2}=3$；再举例说明 $x_n<y_n$ 对一切 $n$ 成立不能推出 $\lim x_n<\lim y_n$。
3. 判断 $\sum_{n=1}^\infty(\sqrt{n+1}-\sqrt n)$ 与 $\sum_{n=1}^\infty\dfrac1{n\sqrt n}$ 的收敛性，后者与 $p$ 级数有什么关系？

??? note "习题答案"
    **1.** 反设 $a>b$，取 $\varepsilon=(a-b)/2>0$，则假设给出 $a\le b+(a-b)/2=(a+b)/2<a$，矛盾。
    
    **2.** 任给 $\varepsilon>0$，取 $M>5/\varepsilon$，则 $n\ge M$ 时 $\left|\dfrac{3n+1}{n+2}-3\right|=\dfrac{5}{n+2}<\dfrac5n<\varepsilon$，故极限为 $3$。取 $x_n=-1/n$、$y_n=1/n$，则 $x_n<y_n$ 对一切 $n$ 成立，而两个极限都是 $0$。
    
    **3.** $\sum_{n=1}^k(\sqrt{n+1}-\sqrt n)=\sqrt{k+1}-1\to\infty$，故第一式发散；第二式即 $p=3/2>1$ 的 $p$ 级数，由定理 5.2 收敛。

## 相关页面

- [连续与导数](lebl-continuity-derivative.md)：把本页的数列极限换成函数极限，得到介值定理与中值定理。
- [Riemann 积分](lebl-integral.md)：Darboux 和的上、下确界正是本页 $\sup$ 与 $\inf$ 的直接应用。
- [向量范数与矩阵范数](../numerical-linear-algebra/norms.md)：三角不等式在有限维的推广，本页第 2 节的不等式成为范数公理。
- [解析函数的级数表示](../math-physics/series.md)：幂级数与收敛半径在复分析中的对应。
- [预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)：本页用到的归纳法、集合记号与可数性。

## 教材出处

教材：*Basic Analysis I: Introduction to Real Analysis, Volume I*（Jiří Lebl，version 6.3，CC BY-NC-SA），第 1 章“Real Numbers”§1.1–1.3 与第 2 章“Sequences and Series”§2.1–2.5 及 §2.6.1–2.6.2，PDF p.23–39、p.51–101。