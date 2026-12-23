# 数列极限理论

极限的 $\varepsilon$-$N$ 定义只能验证已猜到的极限，不能回答极限是否存在、如何计算。本页先借子列与单调性建立收敛判据，再用 Cauchy 准则把收敛改写成只涉及数列自身尾部的性质，随后用上、下极限记录振荡并导出 Stolz 定理，最后用反例标出各判据的适用边界。

!!! tip "前置与后续"
    前置：[实数理论](real-numbers.md) 中的确界原理与区间套定理，以及[极限与连续](../calculus/single-variable-differential-limits.md) 中的 $\varepsilon$-$N$ 定义。后续：子列与 Cauchy 性的推广见[连续性与收敛性](continuity-convergence.md) 与[度量空间上的连续函数](metric-spaces.md)。

## 1. 子列与 Bolzano–Weierstrass

极限定义要求预先知道极限值 $a$，而判断收敛时往往既猜不出 $a$，也无法逐项验证。子列把原数列拆成下标更稀疏、更易处理的部分；有界性不保证收敛，却保证至少有一条收敛子列，这是实数完备性在“有界”方向上的体现。

!!! abstract "定义 1.1（子列与极限点）"
    设 $\{a_n\}$ 为实数列，$n_1<n_2<\cdots$ 为严格递增的正整数列，则 $\{a_{n_k}\}_{k\ge1}$ 称为 $\{a_n\}$ 的**子列**。若某子列收敛于 $l\in\mathbb{R}$，称 $l$ 为 $\{a_n\}$ 的**极限点**；若某子列趋于 $+\infty$ 或 $-\infty$，相应地把 $\pm\infty$ 也视为极限点（在扩充实数 $\mathbb{R}\cup\{-\infty,+\infty\}$ 中讨论）。

子列的下标必须保持原顺序；删去有限项不改变极限点集合，而一个数列可以有多个极限点。

!!! abstract "定理 1.1（子列判别法）"
    若 $a_n\to a$，则 $\{a_n\}$ 的每个子列都收敛于 $a$。反之，若 $a_{2k}\to a$ 且 $a_{2k+1}\to a$，则 $a_n\to a$。因此，若存在两条极限不同的子列，则 $\{a_n\}$ 发散。

??? note "证明"
    **要证**：收敛传到子列；奇偶子列反过来控制原数列；两条子列极限不同则发散。
    
    **已知**：定义 1.1，极限的 $\varepsilon$-$N$ 定义，$n_k\ge k$。
    
    **第一步（收敛传到子列）**：设 $a_n\to a$。任给 $\varepsilon>0$，取 $N$ 使 $n>N$ 时 $|a_n-a|<\varepsilon$。当 $k>N$ 时 $n_k\ge k>N$，故 $|a_{n_k}-a|<\varepsilon$。
    
    **第二步（奇偶子列合成原列）**：设 $a_{2k}\to a$、$a_{2k+1}\to a$。任给 $\varepsilon>0$，取 $K_0$ 使 $k>K_0$ 时 $|a_{2k}-a|<\varepsilon$，取 $K_1$ 使 $k>K_1$ 时 $|a_{2k+1}-a|<\varepsilon$。令 $N=\max\{2K_0,2K_1+1\}$，则 $n>N$ 时按奇偶分别得 $|a_n-a|<\varepsilon$。
    
    **结论**：$a_n\to a$ 蕴含每个子列收敛于 $a$；奇偶子列都趋于 $a$ 时原列也趋于 $a$；两条子列极限不同则原列发散。$\square$

!!! abstract "定理 1.2（Bolzano–Weierstrass）"
    有界实数列必有收敛子列。

??? note "证明"
    **要证**：有界数列 $\{a_n\}$ 有收敛子列。
    
    **已知**：$|a_n|\le M$ 对一切 $n$ 成立；[实数理论](real-numbers.md) 的区间套定理与二分法。
    
    **第一步（二分造区间套）**：令 $I_1=[-M,M]$。对 $I_j$ 二等分，必有一半含 $\{a_n\}$ 的无穷多项，取它为 $I_{j+1}$。则 $I_1\supset I_2\supset\cdots$ 且 $|I_j|=2M/2^{j-1}$。
    
    **第二步（公共点与子列）**：由区间套定理存在 $x\in\bigcap_j I_j$。因每个 $I_j$ 含无穷多项，可依次取 $n_1<n_2<\cdots$ 使 $a_{n_j}\in I_j$，于是 $|a_{n_j}-x|\le |I_j|\to0$。
    
    **结论**：该子列收敛于 $x$。$\square$

## 2. 单调有界原理与 $e$

有界性本身不保证收敛（$(-1)^n$ 在两点间往返）；单调性排除往返，使极限由确界唯一决定。这一节先证这一存在性原理，再用它同时构造数 $e$ 的两种表示。

!!! abstract "定义 2.1（单调数列）"
    若 $a_n\le a_{n+1}$ 对一切 $n$ 成立，称 $\{a_n\}$ **递增**；若 $a_n\ge a_{n+1}$，称**递减**；递增或递减的数列统称**单调数列**。将 $\le$、$\ge$ 改为 $<$、$>$ 即得严格单调。

单调性把收敛问题化归为有界问题，并把极限值锁定为上确界或下确界。

!!! abstract "定理 2.1（单调有界原理）"
    单调数列收敛当且仅当它有界。若递增且有上界，则 $\lim a_n=\sup_{n\ge1}a_n$；若递减且有下界，则 $\lim a_n=\inf_{n\ge1}a_n$。

??? note "证明"
    **要证**：递增有上界时收敛于上确界；递减情形化归；有界性必要。
    
    **已知**：确界原理（[实数理论](real-numbers.md)）；上确界的 $\varepsilon$ 刻画：若 $b=\sup\{a_n:n\ge1\}$，则对任意 $\varepsilon>0$ 存在下标 $N$ 使 $a_N>b-\varepsilon$（见[实数、绝对值与上确界](../real-analysis/lebl-reals-sequences-supremum.md)）。
    
    **第一步（递增情形）**：设 $\{a_n\}$ 递增且有上界，令 $b=\sup\{a_n:n\ge1\}$。任给 $\varepsilon>0$，取 $N$ 使 $a_N>b-\varepsilon$；当 $n>N$ 时 $b-\varepsilon<a_N\le a_n\le b$，故 $|a_n-b|<\varepsilon$。
    
    **第二步（递减与必要性）**：递减有下界时对 $\{-a_n\}$ 用递增结论；收敛数列由 $\varepsilon$-$N$ 定义（取 $\varepsilon=1$）立即有界。
    
    **结论**：单调数列收敛当且仅当有界，极限为相应的上、下确界。$\square$

!!! abstract "定理 2.2（$e$ 的两种构造）"
    令 $e_n=(1+\frac1n)^n$，$s_n=\sum_{k=0}^n\frac1{k!}$（约定 $0!=1$）。则 $\{e_n\}$、$\{s_n\}$ 都严格递增且有界，收敛于同一极限 $e$，且 $e_n\le s_n$ 对一切 $n$ 成立。

??? note "证明"
    **要证**：两列严格递增有界，且极限相同。
    
    **已知**：定理 2.1；二项式定理；$k!\ge2^{k-1}$（$k\ge1$）；几何级数求和。
    
    **第一步（$s_n$ 的单调与有界）**：$s_{n+1}-s_n=\frac1{(n+1)!}>0$，故 $\{s_n\}$ 严格递增；由 $k!\ge2^{k-1}$ 得 $s_n\le1+\sum_{j=0}^{n-1}2^{-j}<3$，由定理 2.1，$s=\lim s_n$ 存在。
    
    **第二步（$e_n$ 的单调与上界）**：二项式定理给出 $e_n=1+\sum_{k=1}^n\frac1{k!}\prod_{j=1}^{k-1}(1-\frac jn)$。各因子随 $n$ 增大而增大，且 $e_{n+1}$ 比 $e_n$ 多一个正项，故 $e_n<e_{n+1}$；各因子 $\le1$，故 $e_n\le s_n<3$，于是 $e'=\lim e_n$ 存在且 $e'\le s$。
    
    **第三步（两极限相等）**：固定 $m$，当 $n\ge m$ 时 $e_n\ge\sum_{k=0}^m\frac1{k!}\prod_{j=1}^{k-1}(1-\frac jn)$；先令 $n\to\infty$ 得 $e'\ge s_m$，再令 $m\to\infty$ 得 $e'\ge s$。与 $e'\le s$ 合并得 $e'=s$。
    
    **结论**：两列都收敛于同一数 $e$。$\square$

## 3. Cauchy 收敛准则

单调有界原理只覆盖单调数列；对一般数列，收敛定义仍要求先说出极限值。Cauchy 准则改为只涉及数列自身的尾部：任意两项在充分靠后时都接近，无需预知极限；在实数中它是完备性的等价表述。

!!! abstract "定义 3.1（Cauchy 列）"
    若对任意 $\varepsilon>0$ 存在 $N$，使 $m,n>N$ 时 $|a_m-a_n|<\varepsilon$，称 $\{a_n\}$ 为 **Cauchy 列**（基本列）。等价地，对任意 $\varepsilon>0$ 存在 $N$，使 $n>N$ 时 $|a_{n+p}-a_n|<\varepsilon$ 对一切 $p\ge1$ 成立。

定义只比较列内两项，不出现极限值，这正是它能判断存在性的原因。

!!! abstract "定理 3.1（Cauchy 收敛准则）"
    实数列收敛当且仅当它是 Cauchy 列。

??? note "证明"
    **要证**：非平凡方向为 Cauchy 列必收敛。
    
    **已知**：定义 3.1；定理 1.2（Bolzano–Weierstrass）；三角不等式。
    
    **第一步（必要性）**：设 $a_n\to a$。任给 $\varepsilon>0$，取 $N$ 使 $n>N$ 时 $|a_n-a|<\frac\varepsilon2$；则 $m,n>N$ 时 $|a_m-a_n|\le|a_m-a|+|a-a_n|<\varepsilon$。
    
    **第二步（Cauchy 列有界并取子列）**：取 $\varepsilon=1$ 得 $N$，则 $n>N$ 时 $|a_n|\le|a_n-a_{N+1}|+|a_{N+1}|<1+|a_{N+1}|$；令 $M=\max\{|a_1|,\dots,|a_N|,|a_{N+1}|+1\}$，则 $|a_n|\le M$ 对所有 $n$ 成立，由定理 1.2 取子列 $a_{n_k}\to a$。
    
    **第三步（用子列锁定极限）**：任给 $\varepsilon>0$，取 $N_1$ 使 $m,n>N_1$ 时 $|a_m-a_n|<\frac\varepsilon2$，再取 $k$ 使 $n_k>N_1$ 且 $|a_{n_k}-a|<\frac\varepsilon2$。则 $n>N_1$ 时 $|a_n-a|\le|a_n-a_{n_k}|+|a_{n_k}-a|<\varepsilon$。
    
    **结论**：Cauchy 列必收敛，两个方向合起来即为准则。$\square$

!!! abstract "定理 3.2（压缩条件）"
    若存在 $q\in[0,1)$ 与正整数 $N_0$，使 $n>N_0$ 时 $|a_{n+1}-a_n|\le q|a_n-a_{n-1}|$，则 $\{a_n\}$ 收敛。

??? note "证明"
    **要证**：$\{a_n\}$ 是 Cauchy 列。
    
    **已知**：定理 3.1；几何级数的尾项估计；$q\in[0,1)$。
    
    **第一步（差分被几何级数控制）**：记 $d_j=|a_{j+1}-a_j|$。若 $q=0$，则 $n>N_0$ 时 $d_n=0$，数列从某项起恒定，结论成立；以下设 $q>0$。由归纳法，$d_j\le q^{j-N_0}d_{N_0}$ 对 $j\ge N_0$ 成立。
    
    **第二步（远处两项之差）**：$m>n\ge N_0$ 时 $|a_m-a_n|\le\sum_{j=n}^{m-1}d_j\le d_{N_0}\sum_{j=n}^{m-1}q^{j-N_0}\le\frac{d_{N_0}q^{n-N_0}}{1-q}$。
    
    **第三步（选 $N$）**：任给 $\varepsilon>0$，由 $q^{n-N_0}\to0$ 取 $N>N_0$ 使 $\frac{d_{N_0}q^{N-N_0}}{1-q}<\varepsilon$，则 $m>n>N$ 时 $|a_m-a_n|<\varepsilon$。
    
    **结论**：$\{a_n\}$ 是 Cauchy 列，由定理 3.1 收敛。$\square$

## 4. 上极限与下极限

有界数列未必收敛，但 Bolzano–Weierstrass 定理保证它有收敛子列。把全部极限点收集起来，其中最大者与最小者就是上、下极限；它们在扩充实数中对任意实数列都存在，因而能在极限不存在时记录振荡范围与极端趋势。

!!! abstract "定义 4.1（上极限与下极限）"
    设 $E$ 为定义 1.1 中 $\{a_n\}$ 的全部极限点组成的集合（在 $\mathbb{R}\cup\{-\infty,+\infty\}$ 中理解）。由定理 1.2 及无界时取趋于 $\pm\infty$ 的子列，$E$ 非空。称 $a^*=\sup E$、$a_*=\inf E$ 分别为 $\{a_n\}$ 的**上极限**与**下极限**，记作 $\limsup_{n\to\infty}a_n=a^*$、$\liminf_{n\to\infty}a_n=a_*$。

上、下极限总存在，而普通极限未必；$a_*=a^*$ 时两者才合并为极限。

!!! abstract "定理 4.1（上、下极限的刻画）"
    记 $a^*=\limsup a_n$、$a_*=\liminf a_n$（在扩充实数中取值）。则：(i) 存在子列 $a_{n_k}\to a^*$；(ii) 对任意实数 $x>a^*$，存在 $N$ 使 $n>N$ 时 $a_n<x$；(iii) 满足 (i)(ii) 的扩充实数唯一。对下极限有对称刻画：存在子列 $a_{n_k}\to a_*$，且对任意实数 $y<a_*$，充分大时 $a_n>y$。

??? note "证明"
    **要证**：$a^*$ 满足 (i)(ii)，且由 (i)(ii) 唯一确定；下极限对称。
    
    **已知**：定义 4.1；定理 1.2；上确界的 $\varepsilon$ 刻画。
    
    **第一步（(i)：构造子列）**：先设 $a^*$ 有限。由 $a^*=\sup E$，对每个 $k$ 取 $l_k\in E$ 使 $a^*-\frac1k<l_k\le a^*$；$l_k$ 是某子列的极限，故可取 $n_k>n_{k-1}$ 使 $|a_{n_k}-l_k|<\frac1k$。于是 $|a_{n_k}-a^*|<\frac2k\to0$，即 $a^*\in E$。
    
    **第二步（(ii)：尾部上界）**：若 $x>a^*$ 而有无穷多个 $n$ 使 $a_n\ge x$，取这些下标组成子列。它若有界，由定理 1.2 再抽收敛子列，极限 $y\ge x$ 且 $y\in E$，与 $a^*=\sup E$ 矛盾；若无界，再抽子列趋于 $+\infty$，同样与 $a^*$ 是 $E$ 的上界矛盾。故只有有限多个 $n$ 使 $a_n\ge x$。
    
    **第三步（唯一性与无穷情形）**：若扩充实数 $p<q$ 都满足 (i)(ii)，取实数 $x$ 使 $p<x<q$。由 $p$ 满足 (ii)，充分大时 $a_n<x$；但 $q$ 满足 (i)，存在子列趋于 $q>x$，充分靠后的项应大于 $x$，矛盾。若 $a^*=+\infty$，则 $E$ 无上界：若 $+\infty\in E$，(i) 直接成立；否则对每个 $k$ 取有限 $l_k\in E$ 且 $l_k>k$，按第一步的办法取子列使 $|a_{n_k}-l_k|<\frac1k$，于是 $a_{n_k}\to+\infty$，(i) 成立而 (ii) 自动成立。若 $a^*=-\infty$，则 $E=\{-\infty\}$，(i) 成立；第二步的论证对任意实数 $x$ 给出充分大时 $a_n<x$，即 $a_n\to-\infty$，于是 (ii) 成立。对 $a_*$ 的论证对称。
    
    **结论**：$a^*$ 是 $E$ 的最大元，并被 (i)(ii) 唯一确定。$\square$

!!! abstract "定理 4.2（上、下极限与收敛）"
    $\liminf a_n\le\limsup a_n$ 恒成立；实数列 $\{a_n\}$ 收敛于有限数 $a$ 当且仅当 $\liminf a_n=\limsup a_n=a$。

??? note "证明"
    **要证**：不等式，以及收敛的充要条件。
    
    **已知**：定义 4.1；定理 1.1；定理 4.1。
    
    **第一步（不等式）**：$E$ 非空，故 $\inf E\le\sup E$。
    
    **第二步（两边夹住）**：若 $\liminf=\limsup=a$，任给 $\varepsilon>0$，由定理 4.1 得充分大时 $a-\varepsilon<a_n<a+\varepsilon$，故 $a_n\to a$。反之若 $a_n\to a$，每条子列也趋于 $a$，故 $E=\{a\}$，上、下确界都为 $a$。
    
    **结论**：上、下极限相等且等于 $a$ 是收敛于 $a$ 的充要条件。$\square$

## 5. Stolz 定理

Stolz 定理是离散版洛必达法则：分母严格递增到无穷（或分子、分母都趋于零且分母严格递减）时，商式的极限可由相邻项差之商代替。其证明以上、下极限的刻画为工具，是上一节结论的直接应用。

!!! abstract "定理 5.1（Stolz 定理，$\frac{\infty}{\infty}$ 型）"
    设 $\{b_n\}$ 严格递增且 $b_n\to+\infty$。若 $\lim_{n\to\infty}\frac{a_n-a_{n-1}}{b_n-b_{n-1}}=A$（$n\ge2$，$A\in\mathbb{R}\cup\{\pm\infty\}$），则 $\lim_{n\to\infty}\frac{a_n}{b_n}=A$。

??? note "证明"
    **要证**：先证有限 $A$，再将 $A=\pm\infty$ 化归。
    
    **已知**：$b_n$ 严格递增且 $b_n\to+\infty$；差商趋于 $A$；定理 4.1、定理 4.2。
    
    **第一步（固定 $\varepsilon$ 后的逐项比较）**：设 $A$ 有限。任给 $\varepsilon>0$，取 $N$ 使 $n>N$ 时 $b_n>0$ 且 $A-\varepsilon<\frac{a_n-a_{n-1}}{b_n-b_{n-1}}<A+\varepsilon$。因 $b_n-b_{n-1}>0$，对 $n>N$ 求和得 $(A-\varepsilon)(b_n-b_N)<a_n-a_N<(A+\varepsilon)(b_n-b_N)$。
    
    **第二步（除以 $b_n$ 取上、下极限）**：除以 $b_n>0$ 得 $(A-\varepsilon)(1-\frac{b_N}{b_n})+\frac{a_N}{b_n}<\frac{a_n}{b_n}<(A+\varepsilon)(1-\frac{b_N}{b_n})+\frac{a_N}{b_n}$。令 $n\to\infty$，由 $b_N/b_n\to0$、$a_N/b_n\to0$ 与定理 4.2 得 $A-\varepsilon\le\liminf\frac{a_n}{b_n}\le\limsup\frac{a_n}{b_n}\le A+\varepsilon$；再令 $\varepsilon\to0$，极限为 $A$。
    
    **第三步（无穷情形）**：若 $A=+\infty$，则充分大时差商 $>1$，由 $b_n-b_{n-1}>0$ 得 $a_n-a_N>b_n-b_N\to\infty$，故 $a_n\to+\infty$ 且最终严格递增；对倒数比 $\frac{b_n-b_{n-1}}{a_n-a_{n-1}}\to0$ 用有限结论（$\{a_n\}$ 最终严格递增且趋于 $+\infty$，删去有限项即可）得 $b_n/a_n\to0$，即 $a_n/b_n\to+\infty$。$A=-\infty$ 时对 $\{-a_n\}$ 用此结论。
    
    **结论**：$\lim a_n/b_n=A$。$\square$

!!! abstract "定理 5.2（Stolz 定理，$\frac00$ 型）"
    设 $a_n\to0$、$b_n\to0$，$\{b_n\}$ 严格递减（因而 $b_n>0$）。若 $\lim_{n\to\infty}\frac{a_n-a_{n-1}}{b_n-b_{n-1}}=A$（$A\in\mathbb{R}$），则 $\lim_{n\to\infty}\frac{a_n}{b_n}=A$。

??? note "证明"
    **要证**：由差商的极限推出商的极限。
    
    **已知**：$a_n\to0$、$b_n\to0$、$b_n$ 严格递减且 $b_n>0$；差商趋于 $A$。
    
    **第一步（固定起点后求差）**：任给 $\varepsilon>0$，取 $N$ 使 $n>N$ 时 $\left|\frac{a_n-a_{n-1}}{b_n-b_{n-1}}-A\right|<\varepsilon$。对 $m>N$ 与 $n>m$，写 $a_n-a_m-A(b_n-b_m)=\sum_{k=m+1}^n\left(\frac{a_k-a_{k-1}}{b_k-b_{k-1}}-A\right)(b_k-b_{k-1})$。
    
    **第二步（取 $n\to\infty$）**：记 $u_k=\frac{a_k-a_{k-1}}{b_k-b_{k-1}}-A$，则 $|u_k|<\varepsilon$。因 $b_k-b_{k-1}<0$，$\left|\sum_{k=m+1}^nu_k(b_k-b_{k-1})\right|\le\varepsilon\sum|b_k-b_{k-1}|=\varepsilon(b_m-b_n)$。令 $n\to\infty$，由 $a_n,b_n\to0$ 得 $|a_m-Ab_m|\le\varepsilon b_m$。
    
    **第三步（除以 $b_m$）**：$b_m>0$，故 $|a_m/b_m-A|\le\varepsilon$ 对一切 $m>N$ 成立，即 $a_m/b_m\to A$。
    
    **结论**：$\lim a_n/b_n=A$。$\square$

由定理 5.1 取 $b_n=n$，并对 $A_n=a_1+\cdots+a_n$ 应用该定理，得：若 $a_n\to a$，则 $\frac{A_n}{n}\to a$。使用 $0/0$ 型时必须核对 $b_n$ 严格递减到 $0$，否则结论可以失败。

## 6. 典型反例与判别法选择

工具越强，误用越隐蔽。下面每条都给出最小反例并标明失效的假设，最后给出选择判别法的顺序。

- **有界不等于收敛**：$a_n=(-1)^n$ 有界，奇偶子列分别趋于 $-1$ 与 $1$，故发散；其极限点集为 $\{-1,1\}$，$\limsup a_n=1$、$\liminf a_n=-1$。
- **无界不等于趋于无穷**：$1,0,2,0,3,0,\dots$ 无界，但偶数项恒为 $0$，故 $|a_n|$ 不趋于 $+\infty$；反过来，趋于 $+\infty$ 的数列必无界。
- **相邻项差趋于 $0$ 不够**：$a_n=1+\frac12+\cdots+\frac1n$ 满足 $|a_{n+1}-a_n|=\frac1{n+1}\to0$，但 $a_{2n}-a_n\ge\frac12$，不是 Cauchy 列；Cauchy 准则要求任意远的尾部两项都接近，而不只是相邻两项。
- **上、下极限对加法不能取等**：$a_n$ 取 $1,0,1,0,\dots$、$b_n$ 取 $0,1,0,1,\dots$，则 $\liminf a_n+\liminf b_n=0<1=\liminf(a_n+b_n)$，且 $\limsup(a_n+b_n)=1<2=\limsup a_n+\limsup b_n$。
- **Stolz 的逆命题不成立**：$a_n=(-1)^n$、$b_n=n$ 时 $a_n/b_n\to0$，但 $\frac{a_n-a_{n-1}}{b_n-b_{n-1}}=2(-1)^n$ 无极限。
- **完备性不能丢**：在 $\mathbb{Q}$ 中取 $\sqrt2$ 的十进制截断列，它是 Cauchy 列却没有有理极限；实数的 Cauchy 准则正依赖完备性。

判断收敛时，能猜出极限就用 $\varepsilon$-$N$ 定义；猜不出就优先试单调有界或 Cauchy 准则；出现 $|a_{n+1}-a_n|\le q|a_n-a_{n-1}|$ 时用定理 3.2；求商式极限前先核对 Stolz 定理的类型与单调条件。上、下极限要先找出全部子列极限再取上、下确界，不要使用 $\limsup(a_n+b_n)=\limsup a_n+\limsup b_n$ 之类的假等式。本页的 Cauchy 准则与上、下极限在[函数列与函数项级数](function-series.md) 中用于一致收敛判别。

## 例题

!!! example "例 1.1（Stolz 定理：幂和）"
    设 $k$ 为正整数，求 $\lim_{n\to\infty}\frac{1^k+2^k+\cdots+n^k}{n^{k+1}}$。

??? note "解答"
    **解**：令 $a_n=\sum_{j=1}^n j^k$、$b_n=n^{k+1}$，则 $\{b_n\}$ 严格递增且 $b_n\to+\infty$。由二项式定理，$b_n-b_{n-1}=n^{k+1}-(n-1)^{k+1}$ 的主项是 $(k+1)n^k$，其余项次数低于 $k$，故 $\lim_{n\to\infty}\frac{n^k}{b_n-b_{n-1}}=\frac1{k+1}$；而 $a_n-a_{n-1}=n^k$。由定理 5.1，所求极限为 $\frac1{k+1}$。

!!! example "例 1.2（压缩条件与递推极限）"
    设 $a_1=0$，$a_{n+1}=\frac{a_n+2}{3}$。证明 $\{a_n\}$ 收敛并求其极限。

??? note "解答"
    **目标**：用压缩条件证明 Cauchy（从而收敛），再对递推式取极限。
    
    由递推式作差得 $a_{n+1}-a_n=\frac{a_n-a_{n-1}}{3}$（$n\ge2$），即 $|a_{n+1}-a_n|=\frac13|a_n-a_{n-1}|$。取 $q=\frac13$、$N_0=1$，由定理 3.2，$\{a_n\}$ 是 Cauchy 列，再由定理 3.1 收敛。设极限为 $L$，对 $a_{n+1}=\frac{a_n+2}{3}$ 两边令 $n\to\infty$ 得 $L=\frac{L+2}{3}$，故 $L=1$。$\square$

## 习题

1. 求 $a_n=\frac{(-1)^n}{n}+\frac{1+(-1)^n}{2}$ 的上极限与下极限，并判断它是否收敛。
2. 举例说明 $|a_{n+1}-a_n|\to0$ 不能推出 $\{a_n\}$ 是 Cauchy 列，并说明 Cauchy 准则中「任意 $p$」为何必要。

??? note "习题答案"
    **1.** 偶数项 $a_{2k}=1+\frac1{2k}\to1$，奇数项 $a_{2k-1}=-\frac1{2k-1}\to0$，故极限点集 $E=\{0,1\}$，$\limsup a_n=1$、$\liminf a_n=0$。两者不等，由定理 4.2 知 $\{a_n\}$ 不收敛。
    
    **2.** 取 $a_n=1+\frac12+\cdots+\frac1n$。则 $|a_{n+1}-a_n|=\frac1{n+1}\to0$，但 $a_{2n}-a_n=\sum_{k=n+1}^{2n}\frac1k\ge n\cdot\frac1{2n}=\frac12$ 对一切 $n$ 成立，故取 $\varepsilon=\frac13$ 时无论 $N$ 多大，总可取 $2n>n>N$ 使 $|a_{2n}-a_n|\ge\frac12>\varepsilon$，不是 Cauchy 列。这里 $p=n$ 可以任意大，说明只看相邻两项（$p=1$）不够。

## 相关页面

- [本区索引](index.md)：本区页面定位与阅读顺序。
- [数列极限、Cauchy 列与完备性](../real-analysis/lebl-reals-sequences-limits.md)：同一组定理的另一条讲述路线，可与本页对读。
- [数项级数理论](series-of-numbers.md)：本页的 Cauchy 准则与上、下极限在那里成为级数收敛的判别工具。
