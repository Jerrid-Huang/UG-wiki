# 度量空间上的连续函数

$\mathbb{R}^n$ 上的多变量函数、$C[a,b]$ 上的函数、矩阵空间上的映射，其连续性都只用到“两点有多远”。把距离公理化即得度量空间；极限、开集、紧致与连续只用距离表述，便在这些场合成立。

本页由内积、范数抽象出度量与完备性，再引入开集、闭集与紧性，证明连续映射的等价刻画与压缩映射原理，最后讨论紧致性、连通性的整体性质。

!!! tip "前置与后续"
    前置：[R 的拓扑与连续函数](../real-analysis/hunter-topology.md) 中的开集、紧性与一致连续，[多元函数微分学](../calculus/multivariable-differential.md) 中的范数与坐标收敛，本区[连续性与收敛性](continuity-convergence.md) 的一维讨论，以及[数列极限理论](sequence-limits.md) 的子列与 Cauchy 性。后续：压缩映射原理的动力系统应用见[迭代与混沌](iteration-chaos.md)。

## 1. 从内积、范数到度量

$\mathbb{R}^n$ 上有三层结构：内积给出夹角，范数给出长度，距离只记录远近。度量只保留三角不等式，不要求线性结构，故函数空间、矩阵空间以至任意集合都可成为度量空间；连续性只需这一层。

!!! abstract "定义 1.1（度量空间）"
    设 $M$ 是非空集合，$d:M\times M\to[0,+\infty)$。若对任意 $x,y,z\in M$ 有

    $$d(x,y)=0\iff x=y,\qquad d(x,y)=d(y,x),\qquad d(x,z)\le d(x,y)+d(y,z),$$

    则称 $d$ 是 $M$ 上的**度量**，$(M,d)$ 是**度量空间**；三条性质依次称为正定性、对称性与三角不等式。

$\mathbb{R}^n$ 的 Euclid 度量由范数给出：$d(x,y)=\|x-y\|=\left(\sum_{i=1}^n(x_i-y_i)^2\right)^{1/2}$。$C[a,b]$ 配 $\|f\|_\infty=\sup_{x\in[a,b]}|f(x)|$ 也是度量空间。此外有子空间（子集上的限制）与离散度量（$x\ne y$ 取 $1$、$x=y$ 取 $0$）。

!!! abstract "定义 1.2（收敛、Cauchy 列、完备）"
    称点列 $\{x_k\}$ **收敛**于 $x\in M$，是指 $d(x_k,x)\to0$。称 $\{x_k\}$ 为 **Cauchy 列**，是指对任意 $\varepsilon>0$ 存在 $N\in\mathbb{N}$，使 $j,k\ge N$ 时 $d(x_j,x_k)<\varepsilon$。若每个 Cauchy 列都收敛于 $M$ 中的点，称 $(M,d)$ **完备**。

!!! abstract "定理 1.1（$\mathbb{R}^n$ 完备）"
    $\mathbb{R}^n$（配 Euclid 度量）中点列收敛等价于每个坐标收敛；从而 $\mathbb{R}^n$ 是完备度量空间。

??? note "证明"
    **要证**：$x^{(k)}\to x$ 当且仅当每个分量 $x_i^{(k)}\to x_i$；且 $\mathbb{R}^n$ 中 Cauchy 列必收敛。

    **已知**：Euclid 度量的定义与不等式 $\max_i|a_i|\le\left(\sum_i a_i^2\right)^{1/2}\le\sqrt n\max_i|a_i|$，$\mathbb{R}$ 的完备性。

    **第一步（坐标判据）**：由上述不等式，$|x_i^{(k)}-x_i|\le d(x^{(k)},x)\le\sqrt n\max_i|x_i^{(k)}-x_i|$ 对每个 $i$ 成立，故 $d(x^{(k)},x)\to0$ 与所有坐标收敛等价。

    **第二步（完备性）**：Cauchy 列 $\{x^{(k)}\}$ 的每个坐标序列是实数的 Cauchy 列，故收敛于某个 $x_i$；令 $x=(x_1,\dots,x_n)$，由第一步知 $x^{(k)}\to x\in\mathbb{R}^n$。

    **结论**：$\mathbb{R}^n$ 完备。$\square$

!!! abstract "定理 1.2（$C[a,b]$ 在 sup 度量下完备）"
    设 $a<b$，$C[a,b]$ 上配 $d(f,g)=\sup_{x\in[a,b]}|f(x)-g(x)|$，则它是完备度量空间。

??? note "证明"
    **要证**：sup 度量下的 Cauchy 列必一致收敛到连续函数。

    **已知**：该度量下的收敛就是一致收敛；一致收敛保持连续性。

    **第一步（逐点定义极限）**：Cauchy 列 $\{f_k\}$ 满足：对任意 $\varepsilon>0$ 存在 $N$，使 $k,j\ge N$ 时 $|f_k(x)-f_j(x)|\le\varepsilon$ 对一切 $x\in[a,b]$ 成立。固定 $x$，$\{f_k(x)\}$ 是实数的 Cauchy 列，令 $f(x)=\lim_k f_k(x)$。

    **第二步（极限是一致收敛的）**：在第一步的估计中令 $j\to\infty$，得 $|f_k(x)-f(x)|\le\varepsilon$ 对一切 $x$ 与一切 $k\ge N$ 成立，即 $\sup_x|f_k-f|\le\varepsilon$。

    **第三步（极限连续）**：一致收敛的连续函数列的极限连续，故 $f\in C[a,b]$，且 $d(f_k,f)\to0$。

    **结论**：$C[a,b]$ 完备。$\square$

完备性依赖度量而非集合：同一个 $C[0,1]$ 换成 $d_1(f,g)=\int_0^1|f-g|\,\mathrm{d}x$ 就不完备，例如 $f_k(x)=\min\{1,\max\{0,k(x-\tfrac12)\}\}$ 在 $d_1$ 下是 Cauchy 列，却只能收敛到不连续的阶跃函数。

## 2. 开集、闭集与相对拓扑

开集只说“每个点周围还留有余地”，用球把这个余地写出来。所有拓扑概念只用距离，故 $\mathbb{R}^n$ 的结论照搬即可；唯一的新情况是子空间的“开”与全空间的“开”不同。

!!! abstract "定义 2.1（开球、开集、邻域、内部）"
    设 $x\in M$，$r>0$。称 $B_r(x)=\{y\in M:d(x,y)<r\}$ 为以 $x$ 为中心的**开球**。若 $A\subset M$ 的每点 $x$ 都有 $r>0$ 使 $B_r(x)\subset A$，称 $A$ 为**开集**，这样的 $x$ 称为 $A$ 的**内点**；若存在 $r>0$ 使 $B_r(x)\subset U$，称 $U$ 为 $x$ 的**邻域**；全体内点构成 $A$ 的**内部** $A^\circ$，它是含于 $A$ 的最大开集，$A$ 开当且仅当 $A=A^\circ$。

!!! abstract "命题 2.1（球与开集的运算）"
    开球是其每点的邻域；任意多个开集的并是开集，有限多个开集的交是开集。

??? note "证明"
    **要证**：$y\in B_r(x)$ 时存在 $\rho>0$ 使 $B_\rho(y)\subset B_r(x)$；并对开集族验证并、有限交仍开。

    **已知**：度量公理（定义 1.1）与开集的定义 2.1。

    **第一步（球）**：取 $\rho=r-d(x,y)>0$。若 $z\in B_\rho(y)$，则 $d(x,z)\le d(x,y)+d(y,z)<d(x,y)+\rho=r$。

    **第二步（并）**：若 $x\in\bigcup_iA_i$，则 $x\in A_{i_0}$，取 $r>0$ 使 $B_r(x)\subset A_{i_0}\subset\bigcup_iA_i$。

    **第三步（有限交）**：若 $x\in\bigcap_{k\le n}A_k$，取 $B_{r_k}(x)\subset A_k$，令 $r=\min_k r_k>0$，则 $B_r(x)\subset\bigcap_{k\le n}A_k$；有限性保证 $r$ 仍为正。

    **结论**：命题成立；无限交不一定开，如 $\mathbb{R}$ 中 $\bigcap_n(-1/n,1/n)=\{0\}$ 不是开集。$\square$

!!! abstract "定义 2.2（聚点、闭集、闭包、边界点）"
    若对每个 $r>0$ 有 $B_r(x)\cap(A\setminus\{x\})\ne\varnothing$，称 $x$ 为 $A$ 的**聚点**；若 $A$ 含它的全部聚点，称 $A$ 为**闭集**；$\bar A=A\cup A'$（$A'$ 为 $A$ 的聚点集）称为 $A$ 的**闭包**；若每个 $B_r(x)$ 既与 $A$ 相交又与 $M\setminus A$ 相交，称 $x$ 为 $A$ 的**边界点**，全体记作 $\partial A$。

!!! abstract "定理 2.1（闭集与开集的互补）"
    $A\subset M$ 是闭集当且仅当 $A^c=M\setminus A$ 是开集；于是任意多个闭集的交是闭集，有限多个闭集的并是闭集。

??? note "证明"
    **要证**：$A$ 含全部聚点，当且仅当 $A^c$ 的每点都有球落在 $A^c$ 内。

    **已知**：定义 2.2 与定义 2.1。

    **第一步（闭 $\Rightarrow$ 补开）**：设 $A$ 闭，$x\in A^c$。则 $x$ 不是 $A$ 的聚点，故存在 $r>0$ 使 $B_r(x)\cap(A\setminus\{x\})=\varnothing$；又 $x\notin A$，故 $B_r(x)\subset A^c$。

    **第二步（补开 $\Rightarrow$ 闭）**：设 $A^c$ 开而 $x\notin A$，则 $x\in A^c$，取 $B_r(x)\subset A^c$，于是 $B_r(x)\cap A=\varnothing$，$x$ 不是 $A$ 的聚点。

    **结论**：互补成立，对偶运算律由 De Morgan 律得到。$\square$

!!! abstract "定理 2.2（子空间的相对开集）"
    设 $A\subset M$ 配子空间度量，$U\subset A$。则 $U$ 在 $A$ 中开，当且仅当存在 $M$ 的开集 $V$ 使 $U=A\cap V$。

??? note "证明"
    **要证**：$U$ 在子空间 $A$ 中开 $\iff$ 存在 $M$ 的开集 $V$ 使 $U=A\cap V$。

    **已知**：定义 2.1 与命题 2.1；$A$ 中的球满足 $B_r^A(x)=A\cap B_r^M(x)$。

    **第一步（交表示 $\Rightarrow$ 相对开）**：设 $U=A\cap V$，$V$ 在 $M$ 中开。对每个 $x\in U$，取 $r>0$ 使 $B_r^M(x)\subset V$，则 $B_r^A(x)=A\cap B_r^M(x)\subset A\cap V=U$，故 $U$ 在 $A$ 中开。

    **第二步（相对开 $\Rightarrow$ 交表示）**：若 $U$ 在 $A$ 中开，对每个 $x\in U$ 取 $r_x>0$ 使 $B_{r_x}^A(x)\subset U$。令 $V=\bigcup_{x\in U}B_{r_x}^M(x)$，由命题 2.1 它是 $M$ 的开集，且 $A\cap V=U$。

    **结论**：相对开集正是 $M$ 的开集与 $A$ 之交。$\square$

特别地，若 $A$ 是 $M$ 的开集，则 $U\subset A$ 在 $A$ 中开与在 $M$ 中开等价；而 $[0,2]$ 中的 $[0,1)=[0,2]\cap(-1,1)$ 在子空间里开，在 $\mathbb{R}$ 中却不是开集。

## 3. 紧性：序列紧与 Heine–Borel

紧致是“有限性”的替身：在有限集上显而易见的答案，在紧致集上照样成立。它有两种等价写法——点列跑不掉，或开覆盖能瘦身——二者等价就是 Heine–Borel 定理；在 $\mathbb{R}^n$ 中它们又都等价于“有界闭”。

!!! abstract "定义 3.1（紧致集）"
    设 $A\subset M$。若 $A$ 中每个点列都有收敛子列，且该子列的极限属于 $A$，称 $A$ **紧致**（$A=M$ 时称 $M$ 为紧致度量空间）。点列 $\{x_k\}$ 的**极限点**指某个子列的极限。

紧致立即推出完备：若 Cauchy 列有子列 $x_{k_j}\to x$，则充分大的 $j$ 与 $k$ 使 $d(x_k,x)\le d(x_k,x_{k_j})+d(x_{k_j},x)<\varepsilon$。反之不成立：$\mathbb{R}$ 完备却不紧致。

!!! abstract "定理 3.1（$\mathbb{R}^n$ 中的紧集）"
    配 Euclid 度量的 $\mathbb{R}^n$ 的子集是紧集，当且仅当它是有界闭集（有界指存在 $R>0$ 使 $A\subset B_R(0)$）。

??? note "证明"
    **要证**：有界闭，当且仅当每个点列有收敛于集合内点的子列。

    **已知**：Euclid 度量的坐标表达式，定理 1.1 的坐标判据，定义 2.2，$\mathbb{R}$ 上的 Bolzano–Weierstrass 定理。

    **第一步（紧 $\Rightarrow$ 有界闭）**：若 $A$ 无界，取 $x_k\in A$ 使 $d(0,x_k)>k$，则任何子列都不收敛；若 $x\notin A$ 是 $A$ 的聚点，取 $x_k\in A\setminus\{x\}$ 使 $x_k\to x$，则任何收敛子列都收敛于 $x\notin A$。两种情况都与 $A$ 是紧集矛盾。

    **第二步（有界闭 $\Rightarrow$ 紧）**：设 $A$ 有界闭，$x^{(k)}\in A$。有界性给出 $|x_i^{(k)}|\le R$，取第一个坐标的收敛子列，再在其上取使第二个坐标收敛的子列，重复 $n$ 次得子列 $y^{(j)}$，它的每个坐标收敛；由定理 1.1 得 $y^{(j)}\to x$，再由 $A$ 闭得 $x\in A$。

    **结论**：$\mathbb{R}^n$ 中紧集等价于有界闭集。$\square$

!!! abstract "定理 3.2（Heine–Borel）"
    度量空间 $M$ 紧致，当且仅当 $M$ 的每个开覆盖（覆盖 $M$ 的一族开集）都有有限子覆盖。

??? note "证明"
    **要证**：紧致与“开覆盖性质”等价。

    **已知**：定义 3.1，定义 2.1，定义 2.2，定理 2.1。

    **第一步（开覆盖性质 $\Rightarrow$ 紧致）**：设 $\{x_k\}$ 无收敛子列且各项互异。令 $S_k=\{x_j:j\ge k\}$，它没有聚点，故闭，$U_k=M\setminus S_k$ 开；又 $x_j\in U_{j+1}$，不在 $S_1$ 中的点属于每个 $U_k$，故 $\{U_k\}$ 覆盖 $M$。若有限个 $U_{k_1},\dots,U_{k_N}$ 覆盖 $M$，取 $K=\max_i k_i$，则 $x_K\in S_K\subset S_{k_i}$ 不属于任何 $U_{k_i}$，矛盾。

    **第二步（紧致 $\Rightarrow$ 可数子覆盖）**：对每个 $n$ 存在有限 $1/n$-网，即有限集 $\{y_1,\dots,y_m\}$ 使 $M=\bigcup_i B_{1/n}(y_i)$；否则可归纳取出两两距离 $\ge1/n$ 的点列，它没有收敛子列。把这些 $1/n$-网并起来得可数集 $\{x_1,x_2,\dots\}$，使对每个 $y$ 与 $n$ 存在 $x_k$ 满足 $d(x_k,y)<1/n$。给定开覆盖 $\mathcal{U}$，凡有 $U\in\mathcal{U}$ 含某个 $B_{1/n}(x_k)$ 就取定一个 $U$，得可数子族 $\mathcal{U}_1$。任取 $y$，取 $U\in\mathcal{U}$ 与 $n$ 使 $B_{2/n}(y)\subset U$，再取 $x_k$ 使 $d(x_k,y)<1/n$，则 $B_{1/n}(x_k)\subset B_{2/n}(y)\subset U$，故 $\mathcal{U}_1$ 中有成员含 $y$。

    **第三步（可数 $\Rightarrow$ 有限）**：设 $\mathcal{U}_1=\{U_1,U_2,\dots\}$ 覆盖 $M$ 却无有限子覆盖，则每个 $N$ 有 $y_N\notin U_1\cup\cdots\cup U_N$。由紧性取子列 $y_{N_j}\to y$，设 $y\in U_m$，则 $j$ 充分大时 $N_j\ge m$ 且 $y_{N_j}\in U_m\subset U_1\cup\cdots\cup U_{N_j}$，与取法矛盾。

    **结论**：紧致等价于 Heine–Borel 性质。$\square$

在 $C[0,1]$ 中这条定理的类比失效：$f_k(x)=x^k$ 满足 $d(f_k,0)=1$，而 $\{f_k\}$ 无聚点（若某子列一致收敛于连续函数 $g$，逐点极限迫使 $g=0$ 于 $[0,1)$、$g(1)=1$，与连续性矛盾），故它是有界闭集却没有收敛子列。因此 sup 度量下“有界闭”不蕴含紧致。

## 4. 连续映射的三种等价刻画

连续只是把“靠近”从 $M$ 搬到 $N$，因此有三种说法：$\varepsilon$-$\delta$ 说足够靠近的点其像也足够靠近；序列说极限可以穿过映射；开集说开集的原像仍是开集。第三种最抽象，却也最便于验证与推广。

!!! abstract "定义 4.1（连续映射）"
    设 $(M,d_M)$ 与 $(N,d_N)$ 是度量空间，$f:M\to N$。若对每个 $x_0\in M$ 与 $\varepsilon>0$ 存在 $\delta>0$，使 $d_M(x,x_0)<\delta$ 时 $d_N(f(x),f(x_0))<\varepsilon$，称 $f$ 在 $M$ 上**连续**。

!!! abstract "定理 4.1（连续的三等价刻画）"
    设 $(M,d_M)$ 与 $(N,d_N)$ 是度量空间，$f:M\to N$。以下三条等价：(1) $f$ 连续；(2) 对任意 $x\in M$，若点列 $\{x_k\}\subset M$ 满足 $x_k\to x$，则 $f(x_k)\to f(x)$；(3) $N$ 中每个开集 $V$ 的原像 $f^{-1}(V)$ 是 $M$ 的开集。

??? note "证明"
    **要证**：(1)$\Rightarrow$(2)$\Rightarrow$(3)$\Rightarrow$(1)。

    **已知**：定义 4.1、定义 1.2、定义 2.1、命题 2.1。

    **第一步（(1)$\Rightarrow$(2)）**：设 $x_k\to x$。任给 $\varepsilon>0$，取定义 4.1 中的 $\delta$，$k$ 充分大时 $d_M(x_k,x)<\delta$，故 $d_N(f(x_k),f(x))<\varepsilon$。

    **第二步（(2)$\Rightarrow$(3)）**：设 $V$ 开、$x\in f^{-1}(V)$。若每个 $B_r(x)$ 都不含于 $f^{-1}(V)$，则可取 $x_k\in B_{1/k}(x)$ 使 $f(x_k)\notin V$；由 (2) 得 $f(x_k)\to f(x)\in V$，与 $V$ 开矛盾。故 $f^{-1}(V)$ 是开集。

    **第三步（(3)$\Rightarrow$(1)）**：给定 $x_0$ 与 $\varepsilon>0$，$V=B_\varepsilon(f(x_0))$ 是开集，故 $f^{-1}(V)$ 开且含 $x_0$，取 $B_\delta(x_0)\subset f^{-1}(V)$ 即为定义 4.1 的 $\delta$。

    **结论**：三者等价。$\square$

由等价刻画得到运算性质：连续映射的复合连续；到 $\mathbb{R}^n$ 的映射连续当且仅当每个坐标函数连续，故连续函数对加法、乘法与分母非零处的取倒数封闭；限制到子空间仍连续（用定理 2.2）。对非空 $A\subset M$，$x\mapsto d(x,A)=\inf_{a\in A}d(x,a)$ 满足 $|d(x,A)-d(y,A)|\le d(x,y)$，故连续，且 $\bar A=\{x:d(x,A)=0\}$ 是闭集 $\{0\}$ 的原像；由定理 4.1 与定理 2.1，闭集的原像仍闭。

## 5. 压缩映射原理

完备性最重要的推论：把空间向自己收缩的映射必有唯一不动点。它把“解方程”变成“求迭代极限”，是不动点迭代、隐函数定理与常微分方程解存在性的共同出发点。

!!! abstract "定义 5.1（压缩映射）"
    设 $(M,d)$ 是度量空间。若存在常数 $0<r<1$ 使 $d(f(x),f(y))\le r\,d(x,y)$ 对一切 $x,y\in M$ 成立，称 $f:M\to M$ 为**压缩映射**，$r$ 为压缩比；满足 $f(x_*)=x_*$ 的点称为 $f$ 的**不动点**。

!!! abstract "定理 5.1（Banach 不动点定理）"
    设 $(M,d)$ 完备，$f:M\to M$ 为压缩映射，则 $f$ 有且只有一个不动点。

??? note "证明"
    **要证**：存在唯一的 $x_*\in M$ 使 $f(x_*)=x_*$。

    **已知**：$M$ 完备（定义 1.2），$d(f(x),f(y))\le r\,d(x,y)$ 且 $0<r<1$（定义 5.1），$f$ 连续（定义 4.1）。

    **第一步（迭代列是 Cauchy 列）**：任取 $x_0\in M$，令 $x_{k+1}=f(x_k)$。归纳得 $d(x_{k+1},x_k)\le r^k d(x_1,x_0)$，故 $m>n$ 时

    $$d(x_m,x_n)\le\sum_{j=n}^{m-1}r^j d(x_1,x_0)\le\frac{r^n}{1-r}d(x_1,x_0)\to0\quad(n\to\infty).$$

    **第二步（极限是不动点）**：由第一步与完备性，设 $x_n\to x_*$。由定义 5.1 的估计与定义 4.1，$f$ 连续，故 $f(x_*)=\lim_k f(x_k)=\lim_k x_{k+1}=x_*$；在第一步的估计中令 $m\to\infty$ 还得误差估计 $d(x_n,x_*)\le\dfrac{r^n}{1-r}d(x_1,x_0)$。

    **第三步（唯一）**：若 $f(y)=y$，则 $d(x_*,y)=d(f(x_*),f(y))\le r\,d(x_*,y)$，而 $r<1$，故 $d(x_*,y)=0$。

    **结论**：不动点存在且唯一，并有误差估计。$\square$

条件 $r<1$ 不能减弱为 $r=1$：平移 $f(x)=x+1$ 在 $\mathbb{R}$ 上无不动点；甚至 $x\ne y$ 时的严格不等式 $d(f(x),f(y))<d(x,y)$ 也不够，$f(x)=x+e^{-x}$ 在 $[0,+\infty)$ 上满足它却无不动点。

## 6. 紧致性、连通性与连续映射

三个问题把前面各节串起来：逐点连续能否升级为一致连续？连续映射是否保持紧致与最值？区间在连续映射下的介值性质在抽象空间中的对应物是什么？答案分别是：在紧致空间上可以、是、以及连通性。

!!! abstract "定理 6.1（紧致空间上的连续函数一致连续）"
    设 $(M,d_M)$ 紧致，$(N,d_N)$ 为度量空间，$f:M\to N$ 连续，则 $f$ **一致连续**：对任意 $\varepsilon>0$ 存在 $\delta>0$，使任意 $x,y\in M$ 满足 $d_M(x,y)<\delta$ 时都有 $d_N(f(x),f(y))<\varepsilon$。

??? note "证明"
    **要证**：存在与 $x,y$ 无关的 $\delta$。

    **已知**：$M$ 紧致（定义 3.1、定理 3.2），$f$ 连续（定义 4.1），开球是开集（命题 2.1）。

    **第一步（每点留出一半余地）**：固定 $\varepsilon>0$。对每个 $x$ 取 $\delta_x>0$，使 $d_M(x,x')<\delta_x$ 时 $d_N(f(x),f(x'))<\varepsilon/2$。球族 $\{B_{\delta_x/2}(x)\}$ 覆盖 $M$。

    **第二步（用紧性取有限子覆盖）**：由定理 3.2 取有限个 $x_1,\dots,x_m$ 使 $\{B_{\delta_{x_j}/2}(x_j)\}$ 覆盖 $M$，令 $\delta=\frac12\min_j\delta_{x_j}>0$。

    **第三步（估计）**：设 $d_M(x,y)<\delta$，取 $j$ 使 $d_M(x,x_j)<\delta_{x_j}/2$，则 $d_M(y,x_j)\le d_M(y,x)+d_M(x,x_j)<\delta+\delta_{x_j}/2\le\delta_{x_j}$，于是 $d_N(f(x),f(y))\le d_N(f(x),f(x_j))+d_N(f(x_j),f(y))<\varepsilon$。

    **结论**：$f$ 在 $M$ 上一致连续。$\square$

!!! abstract "定理 6.2（紧致集的连续像）"
    设 $(M,d_M)$、$(N,d_N)$ 为度量空间，$A\subset M$ 紧致，$f:M\to N$ 连续。则 $f(A)$ 紧致；特别地，当 $N=\mathbb{R}$、$A=M$ 且 $M$ 紧致时，$f$ 在 $M$ 上取到最大值与最小值。

??? note "证明"
    **要证**：$f(A)$ 中每个点列有收敛于 $f(A)$ 内点的子列；当 $N=\mathbb{R}$ 且 $M$ 紧致时得出最值。

    **已知**：$A$ 紧致（定义 3.1），$f$ 连续（定义 4.1），定理 3.1 与定理 4.1。

    **第一步（抽子列）**：设 $y_k\in f(A)$，写 $y_k=f(x_k)$，$x_k\in A$。由 $A$ 紧致取子列 $x_{k_j}\to x\in A$。

    **第二步（连续性给极限）**：由定理 4.1 的序列刻画，$f(x_{k_j})\to f(x)\in f(A)$，故 $f(A)$ 紧致。

    **第三步（最值）**：若 $N=\mathbb{R}$ 且 $A\neq\varnothing$，由定理 3.1，紧集 $f(A)$ 是有界闭集，故其上下确界属于 $f(A)$。特别取 $A=M$ 即得 $f$ 在 $M$ 上取到最大值与最小值。

    **结论**：紧致集的连续像紧致，连续函数在紧致集上取到最值。$\square$

!!! abstract "定义 6.1（连通与道路连通）"
    设 $M$ 为度量空间。若不存在两个不相交的非空开集 $A,B\subset M$ 使 $M=A\cup B$，称 $M$ **连通**；若对任意 $x,y\in M$ 存在连续映射 $\lambda:[0,1]\to M$ 使 $\lambda(0)=x$、$\lambda(1)=y$，称 $M$ **道路连通**。子集连通指它作为子空间连通。

!!! abstract "定理 6.3（连通性的保持与介值性质）"
    设 $(M,d_M)$、$(N,d_N)$ 为度量空间，$f:M\to N$ 连续。若 $M$ 连通，则 $f(M)$ 连通；若 $M$ 道路连通且 $N=\mathbb{R}$，则对任意 $x,y\in M$ 与任意介于 $f(x)$、$f(y)$ 之间的 $c\in\mathbb{R}$，存在 $z\in M$ 使 $f(z)=c$。

??? note "证明"
    **要证**：连通性的连续像连通；道路连通时必取到中间值。

    **已知**：定义 6.1、定理 2.2、定理 4.1，以及 $\mathbb{R}$ 上闭区间连续函数的介值定理。

    **第一步（连通像）**：若 $f(M)$ 不连通，存在 $f(M)$ 中不交非空开集 $A,B$ 使 $f(M)=A\cup B$。由定理 2.2，存在 $N$ 中开集 $U,V$ 使 $A=f(M)\cap U$、$B=f(M)\cap V$。于是 $f^{-1}(U)=f^{-1}(A)$ 与 $f^{-1}(V)=f^{-1}(B)$ 是 $M$ 中不交非空开集且覆盖 $M$（由定理 4.1），与 $M$ 连通矛盾。

    **第二步（介值性质）**：设 $x,y\in M$，$c$ 介于 $f(x)$ 与 $f(y)$ 之间。由道路连通取连续 $\lambda:[0,1]\to M$ 使 $\lambda(0)=x$、$\lambda(1)=y$。则 $f\circ\lambda$ 在 $[0,1]$ 上连续，且 $c$ 介于 $f(\lambda(0))$ 与 $f(\lambda(1))$ 之间，由介值定理存在 $t\in[0,1]$ 使 $f(\lambda(t))=c$。

    **结论**：连通性保持，且道路连通空间中连续函数取介值。$\square$

道路连通必连通，反之不成立：$\{(x,\sin(1/x)):0<x\le1\}\cup(\{0\}\times[-1,1])$ 在 $\mathbb{R}^2$ 中连通却非道路连通。

## 例题

!!! example "例 1.1（有界化度量）"
    设 $(M,d)$ 是度量空间。证明 $\tilde d(x,y)=\dfrac{d(x,y)}{1+d(x,y)}$ 是度量，并证明 $\tilde d$ 与 $d$ 有相同的收敛点列与 Cauchy 列。

??? note "解答"
    **目标**：证明 $\tilde d$ 是 $M$ 上的度量，且它与 $d$ 有相同的收敛点列与 Cauchy 列。正定性与对称性直接验证。三角不等式用 $\varphi(t)=\dfrac{t}{1+t}$ 在 $[0,\infty)$ 上单调递增：由 $d(x,z)\le d(x,y)+d(y,z)$ 得

    $$\tilde d(x,z)\le\frac{d(x,y)+d(y,z)}{1+d(x,y)+d(y,z)}\le\frac{d(x,y)}{1+d(x,y)}+\frac{d(y,z)}{1+d(y,z)}.$$

    又 $\tilde d\le d$ 而 $d=\dfrac{\tilde d}{1-\tilde d}$（$\tilde d<1$），故 $\tilde d(x_k,x)\to0\iff d(x_k,x)\to0$，对 Cauchy 列同理。于是两度量的收敛点列与 Cauchy 列一致，但 $\tilde d<1$ 使 $M$ 有界（$\sup_{x,y\in M}\tilde d(x,y)\le1$）：有界性依赖度量的选取。

!!! example "例 1.2（压缩映射的数值迭代）"
    设 $g(x)=\frac12\left(x+\frac2x\right)$，$M=[1,2]$。验证定理 5.1 的条件，求不动点，并估计第 $k$ 步的误差。

??? note "解答"
    **解**：$g'(x)=\frac12\left(1-\frac{2}{x^2}\right)$，在 $[1,2]$ 上 $|g'|\le\frac12$，故 $g$ 是压缩比为 $\frac12$ 的压缩映射，且 $g([1,2])=[\sqrt2,3/2]\subset[1,2]$；$M=[1,2]$ 紧致，故由第 3 节知 $M$ 完备。不动点满足 $2x=x+2/x$，即 $x_*=\sqrt2$。取 $x_0=2$，则 $x_1=3/2$，由定理 5.1 的误差估计

    $$|x_k-\sqrt2|\le\frac{(1/2)^k}{1/2}|x_1-x_0|=2^{-k},$$

    故 $k\ge10$ 时误差小于 $10^{-3}$。这是求 $\sqrt2$ 的 Newton 迭代。

## 习题

1. 设 $F_1\supset F_2\supset\cdots$ 是紧致度量空间 $M$ 中的一列非空闭集，证明 $\bigcap_{n\ge1}F_n\ne\varnothing$。
2. 定理 5.1 中的完备性假设若去掉，结论是否仍成立？若成立请证明，否则给出反例。

??? note "习题答案"
    **1.** 若交为空，则 $\{M\setminus F_n\}$ 是 $M$ 的开覆盖；由定理 3.2 取有限子覆盖 $M\setminus F_{n_1},\dots,M\setminus F_{n_m}$。令 $N=\max_i n_i$，由降链 $F_N\subset F_{n_i}$，故 $M\setminus F_N$ 已覆盖 $M$，即 $F_N=\varnothing$，矛盾。

    **2.** 结论不成立。取 $M=(0,1]$（通常度量），$f(x)=x/2$。则 $M$ 不完备（$1/n$ 是 Cauchy 列而 $0\notin M$），$f(M)=(0,1/2]\subset M$，且 $|f(x)-f(y)|=\frac12|x-y|$，故 $f$ 是压缩比为 $\frac12$ 的压缩映射；但不动点 $0\notin M$，所以 $f$ 在 $M$ 上无不动点。

## 相关页面

- [本区索引](index.md)：本区页面定位与阅读顺序。
- [非线性方程求根](../numerical-analysis/nonlinear-equations.md)：不动点迭代与收敛阶，是压缩映射原理（定理 5.1）的算法版本。
- [测度与积分](../real-analysis/measure-integral.md)：积分距离下 $C[a,b]$ 的不完备性及其完备化，对应本页完备性对度量的依赖。
