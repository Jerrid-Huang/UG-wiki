# 实数理论

$\mathbb{Q}$ 中四则运算与大小比较齐备，但“越来越接近”的有理数列未必有有理极限。本页先用 Cauchy 列的等价类补上这个缺口，再证明完备性、稠密性与确界原理，最后用邻域语言整理开集、闭集与紧集。

!!! tip "前置与后续"
    前置：[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md) 中的等价关系、集合运算与可数性，以及有理数的序与绝对值。后续：Cauchy 准则与确界原理用于[数列极限理论](sequence-limits.md)，邻域、完备性与紧性用于[度量空间上的连续函数](metric-spaces.md)；本区入口见[本区索引](index.md)。

## 1. 有理数的不完备与 Cauchy 列

数轴应当连成一片，但 $\mathbb{Q}$ 中“越来越挤”的数列未必有极限。Newton 迭代 $x_1=2$、$x_{n+1}=(x_n+2/x_n)/2$ 的各项都是有理数，且尾部任意两项之差随下标增大而任意小；若它有有理极限 $q$，由 $x_n^2-2=2x_n(x_n-x_{n+1})\to0$ 得 $q^2=2$，而 $\sqrt2\notin\mathbb{Q}$，矛盾。所以 $\mathbb{Q}$ 不完备，补缺口只用到“任意小”这一信息。

!!! abstract "定义 1.1（有理数 Cauchy 列）"
    有理数列 $\{x_n\}$ 称为**有理数 Cauchy 列**，若对每个 $m\in\mathbb{N}$ 存在 $N\in\mathbb{N}$，使当 $k,l>N$ 时
    
    $$|x_k-x_l|<\frac{1}{m}.$$
    
用 $1/m$ 而非 $\varepsilon$，是因为此刻只承认有理数；在有理数范围内两者等价。

!!! abstract "命题 1.1（Cauchy 列有界）"
    有理数 Cauchy 列必有界：存在有理数 $M$，使 $|x_n|\le M$ 对一切 $n$ 成立。

??? note "证明"
    **要证**：存在一个有理界统一控制全部项。
    
    **已知**：定义 1.1；有理数的三角不等式；有限个数总有最大者。
    
    **第一步（尾部被一项控制）**：取 $m=1$，得 $N$ 使 $k,l>N$ 时 $|x_k-x_l|<1$。固定 $l_0=N+1$，则 $k>N$ 时 $|x_k|\le|x_{l_0}|+1$。
    
    **第二步（并上前 $N$ 项）**：令 $M=\max\{|x_1|,\dots,|x_N|,|x_{l_0}|+1\}$，它是有理数，且对一切 $k$ 有 $|x_k|\le M$。
    
    **结论**：$\{x_n\}$ 被有理数 $M$ 界住。$\square$

## 2. 实数：Cauchy 列的等价类

同一个数可以由许多有理数列逼近：$1,1.4,1.41,\dots$ 与 Newton 迭代都指向它。先规定两个列何时指向同一点，再把等价的列黏成一类，类就是数。

!!! abstract "定义 2.1（等价）"
    两个有理数 Cauchy 列 $\{x_n\},\{y_n\}$ 称为**等价**，记作 $\{x_n\}\sim\{y_n\}$，若对每个 $m\in\mathbb{N}$ 存在 $N\in\mathbb{N}$，使当 $k>N$ 时
    
    $$|x_k-y_k|<\frac{1}{m}.$$
    
取商集之前先验证 $\sim$ 确是等价关系。

!!! abstract "引理 2.1（$\sim$ 是等价关系）"
    $\sim$ 满足自反性、对称性与传递性。

??? note "证明"
    **要证**：三条性质，其中传递性要把一份误差对半劈开。
    
    **已知**：定义 2.1；有理数的三角不等式；$\frac{1}{2m}+\frac{1}{2m}=\frac{1}{m}$。
    
    **第一步（自反与对称）**：取 $y_n=x_n$ 得 $|x_k-y_k|=0<\frac{1}{m}$；交换两支时 $|x_k-y_k|$ 不变。
    
    **第二步（传递性，各取一半误差）**：设 $\{x_n\}\sim\{y_n\}$、$\{y_n\}\sim\{z_n\}$ 并给定 $m$。取 $N_1,N_2$ 使 $k>N_1$ 时 $|x_k-y_k|<\frac{1}{2m}$，$k>N_2$ 时 $|y_k-z_k|<\frac{1}{2m}$。
    
    **第三步（合并）**：令 $N=\max\{N_1,N_2\}$，则 $k>N$ 时 $|x_k-z_k|\le|x_k-y_k|+|y_k-z_k|<\frac{1}{m}$，即 $\{x_n\}\sim\{z_n\}$。
    
    **结论**：$\sim$ 是全体有理数 Cauchy 列上的等价关系，可以取商集。$\square$

!!! abstract "定义 2.2（实数）"
    记 $\mathcal{C}$ 为全体有理数 Cauchy 列的集合。商集 $\mathbb{R}=\mathcal{C}/{\sim}$ 的元素称为**实数**；代表实数 $x$ 的列 $\{x_n\}$ 称为 $x$ 的**代表元**，记作 $x\sim\{x_n\}$。有理数 $r$ 等同于常数列 $r,r,r,\dots$ 所在的类。

常数列把 $\mathbb{Q}$ 嵌入 $\mathbb{R}$；同一实数的不同代表元只相差等价关系。

!!! abstract "定义 2.3（运算与序）"
    设 $x,y\in\mathbb{R}$ 分别由 $\{x_n\},\{y_n\}$ 代表。把 $\{x_n\pm y_n\}$ 与 $\{x_ny_n\}$ 所在的等价类规定为 $x\pm y$ 与 $xy$；由 Cauchy 性与命题 1.1，这个规定与代表元的选取无关。称 $x$ 是**正的**，记 $x>0$，若存在 $m_0\in\mathbb{N}$ 与 $N\in\mathbb{N}$，使 $n>N$ 时 $x_n>\frac{1}{m_0}$；该判定同样与代表元无关。规定 $x>y$ 当且仅当 $x-y>0$，$x\ge y$ 当且仅当 $x>y$ 或 $x=y$，并记 $x<y$ 当且仅当 $y>x$；再规定 $|x|=x$（$x\ge0$）、$|x|=-x$（$x<0$）。

由定义 2.3，每个实数恰为正数、零或负数之一，两个正数之和与积仍为正，且 $x<y$ 时 $x+z<y+z$，故 $\mathbb{R}$ 是有序域；由有理数的 Archimedes 性质（任意有理数都被某个自然数超过），$\mathbb{N}$ 在 $\mathbb{R}$ 中无上界。

!!! abstract "定理 2.1（有理数的稠密性）"
    设 $x,y\in\mathbb{R}$ 且 $x<y$，则存在 $r\in\mathbb{Q}$ 使 $x<r<y$。

??? note "证明"
    **要证**：任意两个实数之间夹着一个有理数。
    
    **已知**：定义 2.1–2.3 与逐项定义的运算；$y-x>0$ 的正性判定；有理数的三角不等式。
    
    **第一步（放大间隔）**：设 $x\sim\{x_n\}$、$y\sim\{y_n\}$。由 $y-x>0$，存在 $m_0,N_0$ 使 $n>N_0$ 时 $y_n-x_n>\frac{1}{m_0}$。
    
    **第二步（取中间的有理数并比较）**：取定 $n_0>N_0$，令 $r=x_{n_0}+\frac{1}{2m_0}\in\mathbb{Q}$。$n$ 充分大时 $|x_n-x_{n_0}|<\frac{1}{4m_0}$，于是
    
    $$r-x_n>\frac{1}{4m_0}>0,\qquad y_n-r>\frac{1}{m_0}-\frac{1}{4m_0}-\frac{1}{2m_0}=\frac{1}{4m_0}>0,$$
    
    即 $x<r<y$。
    
    **结论**：$\mathbb{Q}$ 在 $\mathbb{R}$ 中稠密。$\square$

## 3. 完备性与 Cauchy 收敛准则

前两节只造出了数，还没有说明它真的补齐了缺口。完备性断言：$\mathbb{R}$ 中凡是“越来越挤”的数列都收敛，极限仍是 $\mathbb{R}$ 中的数。

!!! abstract "定义 3.1（极限与 Cauchy 列）"
    设 $\{x_n\}$ 是实数列，$x\in\mathbb{R}$。若对任意 $\varepsilon>0$ 存在 $N\in\mathbb{N}$，使 $n>N$ 时 $|x_n-x|<\varepsilon$，称 $x$ 为 $\{x_n\}$ 的**极限**，记作 $\lim_{n\to\infty}x_n=x$。若对任意 $\varepsilon>0$ 存在 $N\in\mathbb{N}$，使 $k,l>N$ 时 $|x_k-x_l|<\varepsilon$，称 $\{x_n\}$ 为 **Cauchy 列**。

极限定义中的 $N$ 依赖于 $\varepsilon$；Cauchy 条件只涉及数列自身的尾部，不需要预先知道极限值。

!!! abstract "定理 3.1（Cauchy 收敛准则）"
    实数列收敛于某个实数当且仅当它是 Cauchy 列。

??? note "证明"
    **要证**：两个方向，非平凡的是“Cauchy 列必收敛”。
    
    **已知**：定义 1.1、2.2–2.3、按代表元定义的运算、定理 2.1（稠密性）；Archimedes 性质；三角不等式。
    
    **第一步（必要性）**：若 $x_n\to x$，给 $\varepsilon>0$ 取 $N$ 使 $n>N$ 时 $|x_n-x|<\frac{\varepsilon}{2}$，则 $k,l>N$ 时 $|x_k-x_l|\le|x_k-x|+|x-x_l|<\varepsilon$。
    
    **第二步（用稠密性换成有理列）**：设 $\{x_n\}$ 是 Cauchy 列。对每个 $n$ 由定理 2.1 取 $\xi_n\in\mathbb{Q}$ 使 $|x_n-\xi_n|<\frac{1}{n}$。给定 $m$，取 $N\ge3m$ 使 $k,l>N$ 时 $|x_k-x_l|<\frac{1}{3m}$，则 $k,l>N$ 时 $|\xi_k-\xi_l|<\frac{1}{k}+\frac{1}{l}+\frac{1}{3m}<\frac{1}{m}$，故 $\{\xi_n\}$ 是有理数 Cauchy 列，它代表一个实数 $x$。
    
    **第三步（把极限控制住）**：固定 $m$，取 $N$ 使 $j,k>N$ 时 $|\xi_j-\xi_k|<\frac{1}{m}$，并固定 $j>N$。若 $x-\xi_j>\frac{1}{m}$，则 $x-\xi_j-\frac{1}{m}>0$，由定义 2.3 对充分大的 $k$ 有 $\xi_k-\xi_j>\frac{1}{m}$，与上述估计矛盾；同法排除 $x-\xi_j<-\frac{1}{m}$，故 $|x-\xi_j|\le\frac{1}{m}$。
    
    **第四步（回到原列）**：任给 $\varepsilon>0$，取 $m\in\mathbb{N}$ 使 $\frac{1}{m}<\frac{\varepsilon}{2}$，并取第三步的 $N$。当 $j>\max\{N,\frac{2}{\varepsilon}\}$ 时，$\frac{1}{j}<\frac{\varepsilon}{2}$ 且 $|x-\xi_j|\le\frac{1}{m}$，故
    
    $$|x_j-x|\le|x_j-\xi_j|+|x-\xi_j|<\frac{1}{j}+\frac{1}{m}<\varepsilon.$$
    
    所以 $x_j\to x$。
    
    **结论**：$\mathbb{R}$ 中 Cauchy 列必收敛，$\mathbb{R}$ 完备。$\square$

## 4. 确界原理与区间套

完备性谈的是“列”，而分析里大量论证要的是集合的最优点：使不等式取到临界值的那一个数。确界原理给出这一侧的表述，区间套则把它翻译成可操作的二分法。

!!! abstract "定义 4.1（上界与上确界）"
    设 $S\subset\mathbb{R}$ 非空。若 $x\le b$ 对一切 $x\in S$ 成立，称 $b$ 为 $S$ 的**上界**；若 $b$ 是上界且对任何上界 $b'$ 都有 $b\le b'$，称 $b$ 为 $S$ 的**上确界**，记作 $\sup S$。把 $\le$ 反向即得**下界**与**下确界** $\inf S$。

上确界是“最小的上界”，本身不必属于 $S$；例如 $\sup(0,1)=1$ 而 $1\notin(0,1)$。

!!! abstract "定理 4.1（确界原理）"
    非空有上界的 $S\subset\mathbb{R}$ 必有唯一的上确界；非空有下界的集合必有唯一的下确界。

??? note "证明"
    **要证**：$\sup S$ 存在且唯一。
    
    **已知**：定义 4.1；定理 3.1（Cauchy 准则）；Archimedes 性质。
    
    **第一步（二分法）**：取 $x_1\in S$ 与 $S$ 的一个上界 $y_1$。设 $x_n\in S$ 是 $S$ 的点、$y_n$ 是上界。若中点 $z=\frac{x_n+y_n}{2}$ 是上界，令 $(x_{n+1},y_{n+1})=(x_n,z)$；否则取 $s\in S$ 使 $s>z$，令 $(x_{n+1},y_{n+1})=(s,y_n)$。
    
    **第二步（长度折半）**：按此规则 $x_n$ 非减、$y_n$ 非增，且 $0\le y_n-x_n\le\frac{y_1-x_1}{2^{n-1}}$。于是 $k>l$ 时 $x_l\le x_k\le y_k\le y_l$ 给出 $|x_k-x_l|\le y_l-x_l\to0$，故 $\{x_n\}$ 是 Cauchy 列；同理 $\{y_n\}$ 也是，且 $y_n-x_n\to0$，由定理 3.1 二者收敛到同一极限 $b$。
    
    **第三步（$b$ 是上界）**：若 $s\in S$ 满足 $s>b$，取 $n$ 使 $y_n<\frac{b+s}{2}<s$；但 $y_n$ 是上界，应有 $s\le y_n$，矛盾。
    
    **第四步（$b$ 最小）**：每个 $x_n\in S$，故对任何上界 $b'$ 有 $x_n\le b'$；令 $n\to\infty$ 得 $b\le b'$。
    
    **结论**：$b=\sup S$ 存在；两个上确界互相 $\le$，故唯一。下确界对 $-S$ 用同一结论。$\square$

!!! abstract "定理 4.2（区间套定理）"
    设闭区间列满足 $[a_{n+1},b_{n+1}]\subset[a_n,b_n]$ 且 $b_n-a_n\to0$，则存在唯一的 $L$ 属于一切 $[a_n,b_n]$。

??? note "证明"
    **要证**：交集恰好是一个点。
    
    **已知**：定理 4.1（确界原理）；定义 3.1（极限）；实数序的传递性。
    
    **第一步（取上确界）**：$\{a_n\}$ 非减且有上界 $b_1$，故 $L=\sup\{a_n\}$ 存在，且 $a_n\le L$ 对一切 $n$ 成立。
    
    **第二步（落在每个区间里）**：固定 $n$。$k<n$ 时 $a_k\le a_n\le b_n$；$k\ge n$ 时 $a_k\le b_k\le b_n$。故 $b_n$ 是 $\{a_k\}$ 的上界，于是 $L\le b_n$；合起来 $L\in[a_n,b_n]$。
    
    **第三步（唯一性）**：若 $L,M$ 都属于一切 $[a_n,b_n]$，则 $0\le|L-M|\le b_n-a_n$；任给 $\varepsilon>0$，取 $n$ 使 $b_n-a_n<\varepsilon$，得 $|L-M|<\varepsilon$，故 $L=M$。
    
    **结论**：$\bigcap_n[a_n,b_n]=\{L\}$。$\square$

## 5. 开集、闭集与聚点

极限、连续、覆盖最终都只用到“附近”这一件事，而“附近”可以脱掉距离的外衣，只保留每个点的邻域。本节的结论为下一节的紧性作准备。

!!! abstract "定义 5.1（开集与邻域）"
    $A\subset\mathbb{R}$ 称为**开集**，若对每个 $x\in A$ 存在 $r>0$，使 $(x-r,x+r)\subset A$。含 $x$ 的开集称为 $x$ 的**邻域**，$(x-r,x+r)$ 称为 $x$ 的 $r$-邻域。

开区间是开集，$\varnothing$ 与 $\mathbb{R}$ 是开集，而 $[0,1)$ 不是：$0$ 的任何邻域都伸出区间之外。

!!! abstract "定义 5.2（聚点与闭集）"
    设 $B\subset\mathbb{R}$，$x\in\mathbb{R}$。若 $x$ 的每个邻域都含有 $B$ 中无限多个点，称 $x$ 为 $B$ 的**聚点**。若 $B$ 的每个聚点都属于 $B$，称 $B$ 为**闭集**。

闭区间与 $\mathbb{R}$ 是闭集；$[0,1)$ 不是，因为 $1$ 是它的聚点而不在其中。

!!! abstract "定理 5.1（闭集与开集互为余集）"
    $B\subset\mathbb{R}$ 是闭集当且仅当 $\mathbb{R}\setminus B$ 是开集。

??? note "证明"
    **要证**：两个方向。
    
    **已知**：定义 5.1（开集与邻域）；定义 5.2（聚点、闭集）。
    
    **第一步（闭蕴含余集开）**：设 $B$ 闭、$x\notin B$。因 $x$ 不是 $B$ 的聚点，存在 $x$ 的邻域 $U$ 使 $U\cap B$ 至多含有限个点。取 $r>0$ 使 $(x-r,x+r)\subset U$。若 $U\cap B=\varnothing$，取 $\delta=r$；否则令 $\delta=\min\{r,|x-b|:b\in U\cap B\}>0$。则 $(x-\delta,x+\delta)\subset U\setminus B\subset\mathbb{R}\setminus B$，故 $\mathbb{R}\setminus B$ 开。
    
    **第二步（余集开蕴含闭）**：设 $\mathbb{R}\setminus B$ 开，$x$ 为 $B$ 的聚点。若 $x\notin B$，则存在 $x$ 的邻域 $U\subset\mathbb{R}\setminus B$，与“每个邻域含 $B$ 中无限多个点”矛盾，故 $x\in B$。
    
    **结论**：$B$ 闭当且仅当它的余集开。$\square$

## 6. 紧性：有限覆盖

有界闭区间比一般集合“结实”：其上的连续函数有界、取到最值、一致连续。这些结论的共同来源不是长度，而是一条纯拓扑性质——任何开覆盖都能抽出有限个。

!!! abstract "定义 6.1（开覆盖与紧集）"
    设 $K\subset\mathbb{R}$。若一族开集 $\mathcal{A}$ 满足 $K\subset\bigcup_{A\in\mathcal{A}}A$，称 $\mathcal{A}$ 为 $K$ 的**开覆盖**；从中取出仍覆盖 $K$ 的子族称为**子覆盖**。若 $K$ 的每个开覆盖都有有限子覆盖，称 $K$ 为**紧集**，也称具有 Heine–Borel 性质。

紧性只用到开集与覆盖，因而可以原样搬到一般的拓扑空间。

!!! abstract "定理 6.1（紧性的等价刻画）"
    对 $K\subset\mathbb{R}$，以下三条等价：(i) $K$ 紧；(ii) $K$ 有界且闭；(iii) $K$ 中任意数列都有收敛到 $K$ 中点的子列。

??? note "证明"
    **要证**：按 (i) $\Rightarrow$ (ii) $\Rightarrow$ (iii) $\Rightarrow$ (i) 绕一圈。
    
    **已知**：定义 6.1；定理 2.1（有理数稠密性）；定理 4.2（区间套）；定理 5.1（闭与余开）。
    
    **第一步（(i) $\Rightarrow$ (ii)）**：开集族 $\{(-n,n):n\ge1\}$ 覆盖 $\mathbb{R}$，故也覆盖 $K$；有限子覆盖给出 $K\subset(-N,N)$，即 $K$ 有界。若 $y\notin K$，则开集族 $\{(-\infty,y-\frac{1}{n})\cup(y+\frac{1}{n},\infty):n\ge1\}$ 覆盖 $K$；若它有有限子覆盖，令 $N$ 为所用下标的最大者，则 $K$ 与 $(y-\frac{1}{N},y+\frac{1}{N})$ 不交，故 $y$ 不是 $K$ 的聚点。于是 $\mathbb{R}\setminus K$ 开，由定理 5.1，$K$ 闭。
    
    **第二步（(ii) $\Rightarrow$ (iii)）**：若 $K=\varnothing$ 则 (iii) 显然成立；下设 $K\ne\varnothing$。$K$ 有界，取闭区间 $[a,b]\supset K$ 与 $K$ 中的数列 $\{x_n\}$。二分 $[a,b]$，每次取含 $\{x_n\}$ 中无穷多项的一半，得闭区间套 $I_n$ 与子列 $x_{n_j}\in I_j$，且 $|I_j|\to0$。由定理 4.2，$L\in\bigcap_n I_n$，于是 $|x_{n_j}-L|\le|I_j|\to0$，即 $x_{n_j}\to L$。若 $L\notin K$，由定理 5.1，$L$ 有邻域与 $K$ 不交，与 $x_{n_j}\in K$、$x_{n_j}\to L$ 矛盾；故 $L\in K$。
    
    **第三步（(iii) $\Rightarrow$ (i)）**：设 $\mathcal{A}$ 是 $K$ 的开覆盖。对每个 $x\in K$，取 $A\in\mathcal{A}$ 与有理数 $p<q$ 使 $x\in(p,q)\subset A$（由定理 2.1）。有理端点的开区间只有可数多个；对其中每个包含于某个 $A\in\mathcal{A}$ 的区间选一个这样的 $A$，便得到覆盖 $K$ 的可数子族 $\{A_1,A_2,\dots\}$。若 $\mathcal{A}$ 没有有限子覆盖，则每个初始并 $\bigcup_{n\le N}A_n$ 都不覆盖 $K$，取 $x_N\in K\setminus\bigcup_{n\le N}A_n$；由 (iii) 有子列 $x_{N_j}\to x\in K$。设 $x\in A_{n_0}$，则充分大的 $j$ 有 $x_{N_j}\in A_{n_0}$，而当 $N_j\ge n_0$ 时 $x_{N_j}\notin A_{n_0}$，矛盾。故 $\mathcal{A}$ 有有限子覆盖，$K$ 紧。
    
    **结论**：三条描述等价。$\square$

## 例题

!!! example "例 1.1（用确界原理造 $\sqrt{a}$）"
    设 $a>0$，证明存在唯一的 $x>0$ 使 $x^2=a$。

??? note "解答"
    **目标**：把 $x$ 取成上确界，再排除 $x^2<a$ 与 $x^2>a$ 两种情形。
    
    令 $S=\{t\ge0:t^2<a\}$。它非空（$0\in S$）且有上界 $1+a$（$t>1+a$ 时 $t^2>t>a$），故由定理 4.1，$x=\sup S$ 存在且 $x\ge0$。
    
    若 $x^2<a$：取 $0<h<\min\{1,(a-x^2)/(2x+1)\}$，则 $(x+h)^2=x^2+h(2x+h)<x^2+(a-x^2)=a$，故 $x+h\in S$，与 $x$ 是上界矛盾。
    
    若 $x^2>a$：取 $0<h<\min\{x,(x^2-a)/(2x)\}$，则 $(x-h)^2=x^2-h(2x-h)>x^2-(x^2-a)=a$；于是 $t\in S$ 时 $t^2<a<(x-h)^2$ 推出 $t<x-h$，即 $x-h$ 也是 $S$ 的上界且小于 $x$，与 $x$ 最小矛盾。
    
    于是 $x^2=a$。唯一性：$0<u<v$ 时 $u^2<v^2$，故解唯一。$\square$

!!! example "例 1.2（$[0,1]$ 紧而 $(0,1)$ 不紧）"
    用开覆盖直接验证 $(0,1)$ 不是紧集，并说明 $[0,1]$ 是紧集。

??? note "解答"
    **目标**：为 $(0,1)$ 造一个没有有限子覆盖的开覆盖。
    
    取 $\mathcal{A}=\{(1/n,1):n\ge2\}$，它覆盖 $(0,1)$。若有限个 $(1/n_1,1),\dots,(1/n_k,1)$ 就覆盖 $(0,1)$，令 $N=\max\{n_1,\dots,n_k\}$，则 $\frac{1}{2N}\in(0,1)$ 却不在任何 $(1/n_i,1)$ 中（因为 $\frac{1}{2N}<\frac{1}{N}\le\frac{1}{n_i}$），矛盾。故 $\mathcal{A}$ 无有限子覆盖，$(0,1)$ 不紧。
    
    $[0,1]$ 有界且闭，由定理 6.1 它是紧集。$\square$

## 习题

1. 设 $\{x_n\}$ 是实数列，且有子列 $\{x_{n_j}\}$ 满足 $x_{n_j}\to x$。证明：若 $\{x_n\}$ 是 Cauchy 列，则 $x_n\to x$。
2. 举例说明：$\mathbb{Q}$ 中的 Cauchy 列未必在 $\mathbb{Q}$ 中收敛；并指出失效的是哪条性质。

??? note "习题答案"
    **1.** 给 $\varepsilon>0$，取 $N_1$ 使 $k,l>N_1$ 时 $|x_k-x_l|<\frac{\varepsilon}{2}$，取 $J$ 使 $j>J$ 时 $n_j>N_1$ 且 $|x_{n_j}-x|<\frac{\varepsilon}{2}$。则 $k>N_1$ 时取一个 $j>J$，有 $|x_k-x|\le|x_k-x_{n_j}|+|x_{n_j}-x|<\varepsilon$。
    
    **2.** 记例 1.1 中 $a=2$ 的正根为 $\sqrt2$。由定理 2.1 取 $x_n\in\mathbb{Q}$ 使 $|x_n-\sqrt2|<\frac{1}{n}$。任给 $\varepsilon>0$，取 $N\in\mathbb{N}$ 使 $\frac{1}{N}<\frac{\varepsilon}{2}$；当 $k,l>N$ 时 $|x_k-x_l|<\frac{1}{k}+\frac{1}{l}<\varepsilon$，故 $\{x_n\}$ 是 $\mathbb{Q}$ 中的 Cauchy 列。若它在 $\mathbb{Q}$ 中收敛到 $q$，则 $|q-\sqrt2|\le|q-x_n|+|x_n-\sqrt2|\to0$，故 $q=\sqrt2$；但 $\sqrt2$ 不是有理数（若 $\sqrt2=m/n$ 最简，则 $m^2=2n^2$ 推出 $2\mid m$ 且 $2\mid n$，矛盾）。失效的是完备性：$\mathbb{Q}$ 中的 Cauchy 列不必有有理极限。

## 相关页面

- [数列极限理论](sequence-limits.md)：本页的 Cauchy 准则、确界原理与区间套在那里展开为子列、上下极限与 Stolz 定理。
- [实数、绝对值与上确界](../real-analysis/lebl-reals-sequences-supremum.md)：实分析中另一条从有序域与确界出发的路线，可与本页第 2、4 节对读。
- [本区索引](index.md)：本区十六页的定位与阅读顺序。
