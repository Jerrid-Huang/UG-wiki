# 数列极限理论

数列极限的 $\varepsilon$-$N$ 定义只能验证已经猜到的极限，不能回答「极限是否存在、如何计算」。本页把数列极限的工具箱系统化：用子列、单调性与有界性判定收敛，用单调有界原理构造 $e$，用 Cauchy 准则在不预先知道极限值的情况下判断收敛，用上、下极限处理振荡与发散，最后用 Stolz 定理把商式极限化为差分极限，并给出常见反例。

!!! tip "前置与后续"
    前置：[实数理论](real-numbers.md) 的确界原理、区间套与完备性，以及 [极限与连续](../calculus/single-variable-differential-limits.md) 的 $\varepsilon$-$N$ 入门。后续：[连续性与收敛性](continuity-convergence.md) 把这里的语言换成函数极限与级数，[度量空间上的连续函数](metric-spaces.md) 把子列、Cauchy 性与紧性推广到一般度量空间。

## 1. 收敛数列、子列与 Bolzano–Weierstrass

极限的定义要求预先知道极限值 $a$，而判断收敛时往往既猜不出 $a$，也无法逐项验证。子列提供了一条绕开「猜值」的路线：把原数列拆成若干条更简单的子列，再由它们的极限合成原列。另一方面，有界性虽然不保证收敛，却保证至少有一条收敛子列，这是紧性的数列版本。

!!! abstract "定义 1.1（子列与极限点）"
    设 $\{a_n\}$ 为实数列，$n_1<n_2<\cdots$ 为严格递增的正整数列，则 $\{a_{n_k}\}_{k\ge1}$ 称为 $\{a_n\}$ 的**子列**。若某个子列收敛于 $l$，则称 $l$ 为 $\{a_n\}$ 的**极限点**；若子列趋于 $+\infty$ 或 $-\infty$，也把 $\pm\infty$ 看作极限点（在扩充实数中讨论）。

!!! abstract "定理 1.1（子列判别法）"
    若 $a_n\to a$，则 $\{a_n\}$ 的每个子列都收敛于 $a$；反过来，若 $a_{2k}\to a$ 且 $a_{2k+1}\to a$，则 $a_n\to a$。因此，若两条子列收敛到不同的数，则 $\{a_n\}$ 发散。

??? note "证明"
    **要证**：两个方向以及发散判据。
    
    **已知**：定义 1.1；极限的 $\varepsilon$-$N$ 定义；$n_k\ge k$。
    
    **第一步（收敛传到子列）**：设 $a_n\to a$，任给 $\varepsilon>0$，取 $N$ 使 $n\ge N$ 时 $|a_n-a|<\varepsilon$。则 $k\ge N$ 时 $n_k\ge k\ge N$，故 $|a_{n_k}-a|<\varepsilon$，即 $a_{n_k}\to a$。
    
    **第二步（奇偶两条子列合成原列）**：设 $a_{2k}\to a$、$a_{2k+1}\to a$。任给 $\varepsilon>0$，取 $K_0$ 使 $k\ge K_0$ 时 $|a_{2k}-a|<\varepsilon$，取 $K_1$ 使 $k\ge K_1$ 时 $|a_{2k+1}-a|<\varepsilon$。令 $N=\max\{2K_0,2K_1+1\}$。
    
    **第三步（按奇偶核对下标）**：若 $n\ge N$ 为偶数，写 $n=2k$，由 $2k\ge2K_0$ 得 $k\ge K_0$；若 $n=2k+1$ 为奇数，由 $2k+1\ge2K_1+1$ 得 $k\ge K_1$。两种情形都有 $|a_n-a|<\varepsilon$。
    
    **结论**：$a_n\to a$；两条子列极限不同时，若原列收敛则每条子列都收敛到同一极限，矛盾，故原列发散。$\square$

!!! abstract "定理 1.2（Bolzano–Weierstrass）"
    有界数列必有收敛子列。

??? note "证明"
    **要证**：有界数列 $\{a_n\}$ 有收敛子列。
    
    **已知**：$|a_n|\le M$ 对一切 $n$ 成立；[实数理论](real-numbers.md) 的区间套定理与二分法。
    
    **第一步（二分造区间套）**：令 $I_1=[-M,M]$。对 $I_j$ 二等分，至少有一半含 $\{a_n\}$ 的无穷多项（否则总项数有限），取这一半为 $I_{j+1}$；则 $I_1\supset I_2\supset\cdots$，且 $|I_j|=2M/2^{j-1}$。
    
    **第二步（公共点与子列）**：由区间套定理，存在唯一 $x\in\bigcap_j I_j$。依次取 $n_1<n_2<\cdots$ 使 $a_{n_j}\in I_j$（每步可行，因为 $I_j$ 含无穷多项）。于是 $|a_{n_j}-x|\le|I_j|=2M/2^{j-1}\to0$。
    
    **结论**：$\{a_{n_j}\}$ 是收敛到 $x$ 的子列。$\square$

## 2. 单调有界原理与 $e$ 的两种构造

有界性本身不足以推出收敛，因为数列可以在两个值之间来回跳动。单调性恰好排除这种来回：若数列只朝一个方向走而又被界限卡住，它的极限就被上、下确界唯一决定。这一节先把这一存在性原理写严格，再用它造出自然对数的底 $e$。

!!! abstract "定义 2.1（单调数列）"
    若 $a_n\le a_{n+1}$ 对一切 $n$ 成立，称 $\{a_n\}$ **递增**；若 $a_n\ge a_{n+1}$ 对一切 $n$ 成立，称**递减**；递增或递减的数列统称**单调数列**。把 $\le$ 换成 $<$（或 $>$）即得严格单调。

!!! abstract "定理 2.1（单调有界原理）"
    单调数列收敛当且仅当它有界；若 $\{a_n\}$ 递增且有上界，则 $\lim_{n\to\infty}a_n=\sup_{n\ge1}a_n$；若递减且有下界，则 $\lim_{n\to\infty}a_n=\inf_{n\ge1}a_n$。

??? note "证明"
    **要证**：递增有上界时收敛于上确界；递减情形化归；有界性必要。
    
    **已知**：确界原理（[实数理论](real-numbers.md) 的定理 4.1）；上确界的 $\varepsilon$ 刻画：$b=\sup\{a_n\}$ 时，对任意 $\varepsilon>0$ 存在 $N$ 使 $a_N>b-\varepsilon$。
    
    **第一步（先做递增情形）**：设 $\{a_n\}$ 递增且有上界，令 $b=\sup\{a_n:n\ge1\}$，则 $a_n\le b$ 对一切 $n$ 成立。
    
    **第二步（用确界的逼近性顶住尾部）**：任给 $\varepsilon>0$，由上确界定义取 $N$ 使 $a_N>b-\varepsilon$；当 $n\ge N$ 时，由递增性 $b-\varepsilon<a_N\le a_n\le b$，故 $|a_n-b|<\varepsilon$，即 $a_n\to b$。
    
    **第三步（递减与必要性）**：递减有下界时对 $\{-a_n\}$ 用递增结论，注意 $\sup\{-a_n\}=-\inf\{a_n\}$；收敛数列由极限定义（取 $\varepsilon=1$）立即有界。
    
    **结论**：单调有界等价于收敛，且极限就是相应的上、下确界。$\square$

!!! abstract "定理 2.2（$e$ 的两种构造）"
    令 $e_n=(1+\frac1n)^n$，$s_n=\sum_{k=0}^n\frac1{k!}$（约定 $0!=1$）。则 $\{e_n\}$、$\{s_n\}$ 都严格递增且有界，且收敛于同一极限 $e$；并且 $e_n\le s_n$。

??? note "证明"
    **要证**：两列都严格递增有界，且极限相同。
    
    **已知**：定理 2.1（单调有界原理）；二项式定理；$k!\ge2^{k-1}$（$k\ge1$）与几何级数求和。
    
    **第一步（$s_n$ 的单调与有界）**：$s_{n+1}-s_n=\frac1{(n+1)!}>0$，故 $\{s_n\}$ 严格递增；又 $k!\ge2^{k-1}$ 给出 $s_n\le1+\sum_{j=0}^{n-1}2^{-j}<3$。由定理 2.1，$s=\lim s_n$ 存在。
    
    **第二步（$e_n$ 的单调与上界）**：由二项式定理 $e_n=1+\sum_{k=1}^n\frac1{k!}\prod_{j=1}^{k-1}(1-\frac jn)$。每个因子 $1-\frac jn$ 随 $n$ 增大而增大，且 $e_{n+1}$ 比 $e_n$ 多一个正项，故 $e_n<e_{n+1}$；又各因子 $\le1$，故 $e_n\le s_n<3$。由定理 2.1，$e'=\lim e_n$ 存在且 $e'\le s$。
    
    **第三步（两个极限相等）**：固定 $m$，当 $n\ge m$ 时 $e_n\ge\sum_{k=0}^m\frac1{k!}\prod_{j=1}^{k-1}(1-\frac jn)$；先令 $n\to\infty$ 得 $e'\ge s_m$，再令 $m\to\infty$ 得 $e'\ge s$。于是 $e'=s$。
    
    **结论**：两个数列都收敛于同一数 $e$。$\square$

同一原理还说明：$\{1+\frac12+\cdots+\frac1n\}$ 单调增且无界（$a_{2^k}\ge1+\frac k2$），故发散；而 $\{1+\frac1{2^2}+\cdots+\frac1{n^2}\}$ 单调增且有界 $2$，故收敛。

## 3. Cauchy 收敛准则

单调有界原理只能处理单调数列；对一般数列，「收敛」的定义仍要求先说出极限值。Cauchy 准则把收敛改写成一个只涉及数列自身的性质：尾部任意两项之差都可任意小。在实数中它还是完备性的等价表述。

!!! abstract "定义 3.1（Cauchy 列）"
    若对任意 $\varepsilon>0$ 存在 $N$，使 $m,n>N$ 时 $|a_m-a_n|<\varepsilon$，称 $\{a_n\}$ 为 **Cauchy 列**（基本列）。等价地，要求 $n>N$ 时 $|a_{n+p}-a_n|<\varepsilon$ 对一切 $p\ge1$ 成立。

!!! abstract "定理 3.1（Cauchy 收敛准则）"
    实数列收敛当且仅当它是 Cauchy 列。

??? note "证明"
    **要证**：两个方向，非平凡的是「Cauchy 列必收敛」。
    
    **已知**：定义 3.1；定理 1.2（Bolzano–Weierstrass）；三角不等式。
    
    **第一步（必要性）**：设 $a_n\to a$。任给 $\varepsilon>0$，取 $N$ 使 $n>N$ 时 $|a_n-a|<\frac\varepsilon2$；则 $m,n>N$ 时 $|a_m-a_n|\le|a_m-a|+|a-a_n|<\varepsilon$。
    
    **第二步（Cauchy 列有界）**：取 $\varepsilon=1$ 得 $N$，则 $n>N$ 时 $|a_n|\le|a_n-a_{N+1}|+|a_{N+1}|<1+|a_{N+1}|$；令 $M=\max\{|a_1|,\dots,|a_N|,|a_{N+1}|+1\}$，则 $|a_n|\le M$ 对一切 $n$ 成立。
    
    **第三步（用子列锁定极限）**：由定理 1.2 取子列 $a_{n_k}\to a$。任给 $\varepsilon>0$，取 $N_1$ 使 $m,n>N_1$ 时 $|a_m-a_n|<\frac\varepsilon2$，再取 $k$ 使 $n_k>N_1$ 且 $|a_{n_k}-a|<\frac\varepsilon2$。则 $n>N_1$ 时 $|a_n-a|\le|a_n-a_{n_k}|+|a_{n_k}-a|<\varepsilon$。
    
    **结论**：Cauchy 列必收敛，两个方向合起来即为准则。$\square$

!!! abstract "定理 3.2（压缩条件）"
    若存在 $q\in[0,1)$ 与 $N_0$，使 $n\ge N_0$ 时 $|a_{n+1}-a_n|\le q|a_n-a_{n-1}|$，则 $\{a_n\}$ 收敛。

??? note "证明"
    **要证**：$\{a_n\}$ 是 Cauchy 列。
    
    **已知**：定理 3.1；几何级数的尾项估计；条件中的 $q\in[0,1)$。
    
    **第一步（差分被几何级数控制）**：记 $d_j=|a_{j+1}-a_j|$。由归纳法，$d_j\le q^{j-N_0}d_{N_0}$ 对 $j\ge N_0$ 成立。
    
    **第二步（远处两项之差）**：$m>n\ge N_0$ 时，由三角不等式 $|a_m-a_n|\le\sum_{j=n}^{m-1}d_j\le d_{N_0}\sum_{j=n}^{m-1}q^{j-N_0}\le\frac{d_{N_0}q^{n-N_0}}{1-q}$。
    
    **第三步（选 $N$）**：任给 $\varepsilon>0$，因 $q^{n-N_0}\to0$，取 $N\ge N_0$ 使 $\frac{d_{N_0}q^{N-N_0}}{1-q}<\varepsilon$；则 $m>n>N$ 时 $|a_m-a_n|<\varepsilon$。
    
    **结论**：$\{a_n\}$ 是 Cauchy 列，由定理 3.1 收敛。$\square$

特别地，若 $|a_{n+1}-a_n|\le c_n$ 且 $\sum c_n$ 收敛，则同样由三角不等式与 Cauchy 准则可得 $\{a_n\}$ 收敛；但仅有 $|a_{n+1}-a_n|\to0$ 不够，见习题 3。

## 4. 上极限与下极限

有界数列不一定收敛，但 Bolzano–Weierstrass 定理保证它至少有一条收敛子列。把所有子列的极限收集起来，其中最大与最小的两个就是上、下极限；它们对任意数列（在扩充实数中）都存在，因而在没有极限时仍能记录数列的最终振荡范围与极端趋势。

!!! abstract "定义 4.1（极限点、上极限与下极限）"
    设 $\{a_n\}$ 为实数列，记 $E$ 为它的全部极限点组成的集合（在 $\mathbb{R}\cup\{-\infty,+\infty\}$ 中理解）。称 $a^*=\sup E$ 与 $a_*=\inf E$ 分别为 $\{a_n\}$ 的**上极限**与**下极限**，记作 $\limsup_{n\to\infty}a_n=a^*$、$\liminf_{n\to\infty}a_n=a_*$。

!!! abstract "定理 4.1（上极限的刻画）"
    记 $a^*=\limsup a_n$。则：(i) $a^*$ 是极限点，即有子列 $a_{n_k}\to a^*$；(ii) 对任意 $x>a^*$，存在 $N$ 使 $n>N$ 时 $a_n<x$；(iii) 满足 (i)(ii) 的数是唯一的。对下极限有对称的刻画：$a_*$ 是极限点，且对任意 $y<a_*$，充分大时 $a_n>y$。

??? note "证明"
    **要证**：$a^*$ 满足 (i)(ii)，并说明唯一性；无穷情形同理。
    
    **已知**：定义 4.1；定理 1.2（Bolzano–Weierstrass）；上确界的 $\varepsilon$ 刻画；子列的定义。
    
    **第一步（(i)：构造子列）**：先设 $a^*$ 有限。由 $a^*=\sup E$，对每个 $k$ 取 $l_k\in E$ 使 $a^*-\frac1k<l_k\le a^*$；$l_k$ 是某子列的极限，故可取 $n_k>n_{k-1}$ 使 $|a_{n_k}-l_k|<\frac1k$。于是 $|a_{n_k}-a^*|<\frac2k\to0$，即 $a^*\in E$。
    
    **第二步（(ii)：尾部上界）**：若 $x>a^*$ 而有无穷多个 $n$ 使 $a_n\ge x$，取这些下标组成子列。它若有界，则由定理 1.2 再抽收敛子列，极限 $y\ge x$ 且 $y\in E$，与 $a^*=\sup E$ 矛盾；若它无界，则再抽子列趋于 $+\infty$，同样与 $a^*$ 是 $E$ 的上界矛盾。故只有有限多个这样的 $n$。
    
    **第三步（唯一性）**：若 $p<q$ 都满足 (i)(ii)，取 $x$ 使 $p<x<q$。由 $p$ 满足 (ii)，充分大时 $a_n<x$；但 $q$ 满足 (i)，存在子列趋于 $q>x$，充分靠后的项应大于 $x$，矛盾。$a^*=+\infty$ 的情形由「无界时存在无穷大子列」直接得到；$a^*=-\infty$ 时同理由极限点定义可得 $a_n\to-\infty$。
    
    **结论**：上极限是 $E$ 的最大元，并被性质 (i)(ii) 唯一确定。$\square$

!!! abstract "定理 4.2（尾上确界与尾下确界表示）"
    对每个 $n$ 令 $\beta_n=\sup_{k\ge n}a_k$、$\alpha_n=\inf_{k\ge n}a_k$（在扩充实数中取）。则 $\{\beta_n\}$ 递减、$\{\alpha_n\}$ 递增，且 $\lim_{n\to\infty}\beta_n=\limsup_{n\to\infty}a_n$，$\lim_{n\to\infty}\alpha_n=\liminf_{n\to\infty}a_n$。

??? note "证明"
    **要证**：只验证 $\beta_n$ 的一侧，$\alpha_n$ 同理取负。
    
    **已知**：定理 4.1；单调有界原理；上确界与下确界的定义。
    
    **第一步（单调性）**：$k\ge n+1$ 的集合包含于 $k\ge n$ 的集合，故 $\beta_{n+1}\le\beta_n$；$\{\beta_n\}$ 递减且有下界（例如 $\inf_{k\ge1}a_k$），故极限存在。
    
    **第二步（$a^*\le\lim\beta_n$）**：对任意 $l\in E$，取子列 $a_{n_j}\to l$；给定 $n$，对充分大的 $j$ 有 $n_j\ge n$，故 $l\le\beta_n$。于是 $l\le\lim\beta_n$，对所有 $l\in E$ 取上确界得 $a^*\le\lim\beta_n$。
    
    **第三步（$\lim\beta_n\le a^*$）**：任给 $\varepsilon>0$，由定理 4.1(ii) 取 $N$ 使 $n>N$ 时 $a_n<a^*+\varepsilon$；于是 $\beta_{N+1}\le a^*+\varepsilon$，再由递减性得 $\lim\beta_n\le a^*+\varepsilon$。令 $\varepsilon\to0$ 即可。
    
    **结论**：$\lim\beta_n=a^*$；对 $\alpha_n$ 同样的论证给出 $\lim\alpha_n=a_*$。$\square$

!!! abstract "定理 4.3（上下极限的性质）"
    设 $\{a_n\},\{b_n\}$ 为实数列。(1) $\liminf a_n\le\limsup a_n$；(2) $\{a_n\}$ 收敛于有限数 $a$ 当且仅当 $\liminf a_n=\limsup a_n=a$；(3) 若充分大时 $a_n\le b_n$，则 $\liminf a_n\le\liminf b_n$ 且 $\limsup a_n\le\limsup b_n$；(4) 在各项和差均有意义时，$\liminf a_n+\liminf b_n\le\liminf(a_n+b_n)\le\liminf a_n+\limsup b_n$，且 $\liminf a_n+\limsup b_n\le\limsup(a_n+b_n)\le\limsup a_n+\limsup b_n$。

??? note "证明"
    **要证**：(1)(2)(3)，(4) 由同样的尾部估计得到。
    
    **已知**：定理 4.1 的刻画；定理 4.2；极限点集合的定义。
    
    **第一步（(1)(2)）**：$E$ 非空，故 $\inf E\le\sup E$。若 $\liminf=\limsup=a$，则对任意 $\varepsilon>0$，由定理 4.1 对下极限的刻画得充分大时 $a_n>a-\varepsilon$，对上极限得充分大时 $a_n<a+\varepsilon$，故 $a_n\to a$；反之收敛时 $E=\{a\}$。
    
    **第二步（(3)）**：设充分大时 $a_n\le b_n$，反设 $\limsup a_n>\limsup b_n$，取 $x$ 介于两者之间。由 $b_n$ 的刻画，充分大时 $b_n<x$，于是 $a_n\le b_n<x$，与 $\limsup a_n>x$ 矛盾；下极限同理（或对 $-a_n,-b_n$ 用上极限结论）。
    
    **第三步（(4) 的来源）**：固定 $n$，对一切 $k\ge n$ 有 $\inf_{j\ge n}a_j\le a_k$、$\inf_{j\ge n}b_j\le b_k$，相加并取下确界，再令 $n\to\infty$，即得左边的估计；另一侧用 $a_k=(a_k+b_k)-b_k$ 与 $\inf(-b_k)=-\sup b_k$ 同理。
    
    **结论**：四条性质成立。$\square$

## 5. Stolz 定理

Stolz 定理是离散版的洛必达法则：当分母严格单调增长到无穷（或两者都趋于零）时，商式的极限可被相邻项差的商代替。它的证明用的正是上、下极限的刻画，因此是上一节最直接的应用；对和式的极限尤其有效。

!!! abstract "定理 5.1（Stolz 定理，$\frac{\infty}{\infty}$ 型）"
    设 $\{b_n\}$ 严格递增且 $b_n\to+\infty$。若 $\lim_{n\to\infty}\frac{a_n-a_{n-1}}{b_n-b_{n-1}}=A$（$A\in\mathbb{R}\cup\{\pm\infty\}$），则 $\lim_{n\to\infty}\frac{a_n}{b_n}=A$。

??? note "证明"
    **要证**：先证有限 $A$，再把 $A=\pm\infty$ 化归。
    
    **已知**：$b_n$ 严格递增且 $b_n\to+\infty$；差商趋于 $A$；上、下极限的刻画（定理 4.1）。
    
    **第一步（固定 $\varepsilon$ 后的逐项比较）**：设 $A$ 有限，任给 $\varepsilon>0$，取 $N$ 使 $n>N$ 时 $A-\varepsilon<\frac{a_n-a_{n-1}}{b_n-b_{n-1}}<A+\varepsilon$。因为 $b_n-b_{n-1}>0$，对 $n>N$ 求和得 $(A-\varepsilon)(b_n-b_N)<a_n-a_N<(A+\varepsilon)(b_n-b_N)$。
    
    **第二步（除以 $b_n$ 并取上下极限）**：两边除以 $b_n>0$，得 $(A-\varepsilon)(1-\frac{b_N}{b_n})+\frac{a_N}{b_n}<\frac{a_n}{b_n}<(A+\varepsilon)(1-\frac{b_N}{b_n})+\frac{a_N}{b_n}$。令 $n\to\infty$，由 $b_N/b_n\to0$、$a_N/b_n\to0$，得 $A-\varepsilon\le\liminf\frac{a_n}{b_n}\le\limsup\frac{a_n}{b_n}\le A+\varepsilon$；再令 $\varepsilon\to0$ 得极限为 $A$。
    
    **第三步（无穷情形）**：若 $A=+\infty$，则充分大时 $\frac{a_n-a_{n-1}}{b_n-b_{n-1}}>1$，故 $a_n$ 也严格递增趋于 $+\infty$；对倒数比 $\frac{b_n-b_{n-1}}{a_n-a_{n-1}}\to0$ 用有限结论得 $b_n/a_n\to0$，故 $a_n/b_n\to+\infty$。$A=-\infty$ 时对 $\{-a_n\}$ 用此结论。
    
    **结论**：$\lim a_n/b_n=A$。$\square$

!!! abstract "定理 5.2（Stolz 定理，$\frac00$ 型）"
    设 $a_n\to0$、$b_n\to0$，且 $\{b_n\}$ 严格递减。若 $\lim_{n\to\infty}\frac{a_n-a_{n-1}}{b_n-b_{n-1}}=A$（$A$ 为有限数），则 $\lim_{n\to\infty}\frac{a_n}{b_n}=A$。

??? note "证明"
    **要证**：在 $a_n,b_n\to0$、$b_n$ 严格递减时，由差商的极限推出商的极限。
    
    **已知**：$a_n\to0$、$b_n\to0$、$b_n$ 严格递减；差商趋于有限数 $A$；极限定义。
    
    **第一步（固定起点后求和）**：任给 $\varepsilon>0$，取 $N$ 使 $n>N$ 时 $|\frac{a_n-a_{n-1}}{b_n-b_{n-1}}-A|<\varepsilon$。对 $m>N$ 与 $n>m$，写 $a_n-a_m-A(b_n-b_m)=\sum_{k=m+1}^n(\frac{a_k-a_{k-1}}{b_k-b_{k-1}}-A)(b_k-b_{k-1})$。
    
    **第二步（取 $n\to\infty$）**：记 $u_k=\frac{a_k-a_{k-1}}{b_k-b_{k-1}}-A$，则 $|u_k|<\varepsilon$。因为 $b_k-b_{k-1}<0$，$|\sum_{k=m+1}^n u_k(b_k-b_{k-1})|\le\varepsilon\sum_{k=m+1}^n|b_k-b_{k-1}|=\varepsilon(b_m-b_n)$。令 $n\to\infty$，由 $a_n,b_n\to0$ 得 $|a_m-Ab_m|\le\varepsilon b_m$。
    
    **第三步（除以 $b_m$）**：由 $b_n$ 严格递减且趋于 $0$ 知 $b_m>0$，故 $|\frac{a_m}{b_m}-A|\le\varepsilon$ 对一切 $m>N$ 成立，故 $a_m/b_m\to A$。
    
    **结论**：$\lim a_n/b_n=A$。$\square$

常用推论有：$a_n\to a$ 时 $\lim\frac{a_1+\cdots+a_n}{n}=a$（取 $b_n=n$）；$\lim_{n\to\infty}\frac{1+\frac12+\cdots+\frac1n}{\ln n}=1$；以及 $a_n\to a$ 时 $\lim\frac{a_1+2a_2+\cdots+na_n}{n^2}=\frac a2$。使用前必须核对类型与单调条件；$0/0$ 型的 $b_n$ 必须严格递减到 $0$，否则结论可以失败。

## 6. 典型反例与计算技巧

工具越强，误用越隐蔽。这一节列出几条最常见的错误直觉，每条都配一个最小的反例；最后把计算流程压缩成一张清单。

- **有界不等于收敛**：$(-1)^n$ 有界，但两条子列分别趋于 $1$ 与 $-1$；它的极限点集合是 $\{-1,1\}$，上、下极限分别为 $1,-1$。
- **无界不等于趋于无穷**：$1,0,2,0,3,0,\dots$ 无界，但偶数项恒为 $0$，故 $|a_n|$ 不趋于 $+\infty$，它不是无穷大；反过来，无穷大数列一定无界。
- **差分趋于 $0$ 不等于 Cauchy**：$a_n=1+\frac12+\cdots+\frac1n$ 的 $|a_{n+1}-a_n|=\frac1{n+1}\to0$，但 $a_{2n}-a_n\ge\frac12$，所以不是 Cauchy 列，发散。Cauchy 准则要求任意远的两个尾部项都接近。
- **上下极限对加法不能取等**：$a_n=1,0,1,0,\dots$、$b_n=0,1,0,1,\dots$，则 $\liminf a_n+\liminf b_n=0<1=\liminf(a_n+b_n)$，而 $\limsup(a_n+b_n)=1<2=\limsup a_n+\limsup b_n$。
- **Stolz 定理的逆命题不成立**：$a_n=(-1)^n$、$b_n=n$，则 $a_n/b_n\to0$，但 $\frac{a_n-a_{n-1}}{b_n-b_{n-1}}=2(-1)^n$ 没有极限。
- **完备性不能丢**：在 $\mathbb{Q}$ 中取 $\sqrt2$ 的十进制截断列，它是 Cauchy 列却没有有理极限；Cauchy 准则之所以在 $\mathbb{R}$ 中成立，是因为 $\mathbb{R}$ 完备。

计算流程：先判断 $a_n/b_n$ 是 $\infty/\infty$ 还是 $0/0$；再把差分商化简到可求极限的形式。求上下极限时，先找所有可能的子列极限，或直接用 $\inf_{k\ge n}$、$\sup_{k\ge n}$ 的尾表示；不要使用 $\limsup(a_n+b_n)=\limsup a_n+\limsup b_n$ 这类假等式。判断收敛时，能猜出极限就用定义或夹逼，猜不出就优先用单调有界或 Cauchy；递推式出现 $|a_{n+1}-a_n|\le q|a_n-a_{n-1}|$ 时用压缩条件。

## 例题

!!! example "例 1.1（Stolz 定理：幂和）"
    设 $k$ 为正整数，求 $\lim_{n\to\infty}\frac{1^k+2^k+\cdots+n^k}{n^{k+1}}$。

??? note "解答"
    **目标**：用 Stolz 定理把幂和之比化为相邻差分之比。
    
    令 $a_n=\sum_{j=1}^n j^k$、$b_n=n^{k+1}$，则 $\{b_n\}$ 严格递增且 $b_n\to+\infty$。由二项式定理 $b_n-b_{n-1}=n^{k+1}-(n-1)^{k+1}=(k+1)n^k+O(n^{k-1})$，而 $a_n-a_{n-1}=n^k$。于是 $\lim\frac{a_n-a_{n-1}}{b_n-b_{n-1}}=\lim\frac{n^k}{(k+1)n^k+O(n^{k-1})}=\frac1{k+1}$，由定理 5.1，所求极限为 $\frac1{k+1}$。$\square$

!!! example "例 1.2（上极限与极限点）"
    求 $\liminf_{n\to\infty}a_n$、$\limsup_{n\to\infty}a_n$ 及全部极限点，其中 $a_n=\frac{(-1)^n n}{n+1}$。

??? note "解答"
    **目标**：利用子列的奇偶分解求出全部极限点，再取上、下确界。
    
    偶数项 $a_{2k}=\frac{2k}{2k+1}\to1$，奇数项 $a_{2k-1}=-\frac{2k-1}{2k}\to-1$，故 $1,-1$ 都是极限点。任一收敛子列若同时含无穷多个偶数项与奇数项，则它的两个子列分别趋于 $1$ 与 $-1$，矛盾；故收敛子列的极限只能是 $\pm1$，即 $E=\{-1,1\}$。于是 $\limsup a_n=\sup E=1$，$\liminf a_n=\inf E=-1$。$\square$

!!! example "例 1.3（压缩条件与递推极限）"
    设 $a_1=0$，$a_{n+1}=\frac{a_n+2}{3}$。证明 $\{a_n\}$ 收敛并求极限。

??? note "解答"
    **目标**：先用压缩条件证明 Cauchy（从而收敛），再对递推式取极限。
    
    由递推式相减得 $a_{n+1}-a_n=\frac{a_n-a_{n-1}}3$，即 $|a_{n+1}-a_n|=\frac13|a_n-a_{n-1}|$。取 $q=\frac13$，由定理 3.2，$\{a_n\}$ 是 Cauchy 列，故由定理 3.1 收敛。设极限为 $L$，对 $a_{n+1}=\frac{a_n+2}{3}$ 两边令 $n\to\infty$ 得 $L=\frac{L+2}{3}$，故 $L=1$。$\square$

## 习题

1. 用 Stolz 定理求 $\lim_{n\to\infty}\frac{1+\frac1{\sqrt2}+\cdots+\frac1{\sqrt n}}{\sqrt n}$。
2. 求 $a_n=\frac{(-1)^n}{n}+\frac{1+(-1)^n}{2}$ 的上极限与下极限，并判断它是否收敛。
3. 举例说明 $|a_{n+1}-a_n|\to0$ 不能推出 $\{a_n\}$ 是 Cauchy 列，并说明 Cauchy 准则为何需要「任意 $p$」。

??? note "习题答案"
    **1.** 令 $a_n=\sum_{k=1}^n k^{-1/2}$、$b_n=\sqrt n$，则 $\{b_n\}$ 严格递增且趋于 $+\infty$，且 $\frac{a_n-a_{n-1}}{b_n-b_{n-1}}=\frac{1/\sqrt n}{\sqrt n-\sqrt{n-1}}=\frac{\sqrt n+\sqrt{n-1}}{\sqrt n}\to2$。由 Stolz 定理，极限为 $2$。
    
    **2.** 偶数项 $a_{2k}=1+\frac1{2k}\to1$，奇数项 $a_{2k-1}=-\frac1{2k-1}\to0$，故 $\limsup a_n=1$、$\liminf a_n=0$。两者不等，由定理 4.3(2) 知 $\{a_n\}$ 不收敛。
    
    **3.** 取 $a_n=1+\frac12+\cdots+\frac1n$。则 $|a_{n+1}-a_n|=\frac1{n+1}\to0$，但 $a_{2n}-a_n=\sum_{k=n+1}^{2n}\frac1k\ge n\cdot\frac1{2n}=\frac12$ 对一切 $n$ 成立，故取 $\varepsilon=\frac13$ 时无论 $N$ 多大都能找到 $2n>n>N$ 使差超过 $\varepsilon$，$\{a_n\}$ 不是 Cauchy 列。这说明 $p$ 可以任意大，仅看相邻两项不够。

## 相关页面

- [实数理论](real-numbers.md)：确界原理、区间套、Cauchy 完备性与紧性，是本页第 1 至 3 节的基础。
- [连续性与收敛性](continuity-convergence.md)：本页的 $\varepsilon$-$N$ 语言在这里换成函数极限、一致收敛与级数。
- [度量空间上的连续函数](metric-spaces.md)：把子列、Cauchy 列与紧性推广到一般度量空间。
- [极限与连续](../calculus/single-variable-differential-limits.md)：$\varepsilon$-$N$ 定义的入门路线，可与本页第 1、3 节对读。
- [数列极限、Cauchy 列与完备性](../real-analysis/lebl-reals-sequences-limits.md)：同一组定理的另一条讲述路线，例题侧重递归与夹逼。
- [实数、绝对值与上确界](../real-analysis/lebl-reals-sequences-supremum.md)：上确界与 $\varepsilon$ 判据的细致版本，支撑本页第 2、4 节。
- [数项级数理论](series-of-numbers.md) 与 [函数列与函数项级数](function-series.md)：本页的 Cauchy 准则与上极限在那里成为级数收敛与一致收敛的判别工具。
