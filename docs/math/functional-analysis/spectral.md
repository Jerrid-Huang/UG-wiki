# 紧算子与谱

有限维矩阵总有特征值，且可化为 Jordan 标准形；无穷维中有界算子的谱可以非常复杂。紧算子是把「矩阵」搬到 Banach 空间后仍保持良好性质的一类算子：它的谱只可能以 $0$ 为聚点，非零谱点全是特征值，算子方程满足 Fredholm 二择一；在 Hilbert 空间上，自伴紧算子还可以用一列正交特征向量完全对角化。本页从谱的定义讲到 Hilbert–Schmidt 定理。

!!! tip "前置与后续"
    前置：[赋范线性空间与 Banach 空间](banach-spaces.md) 的算子范数与 Riesz 引理，[Banach 空间三大定理](banach-theorems.md) 的开映射定理与闭图像定理，[Hilbert 空间](hilbert.md) 的正交投影与伴随算子，[度量空间与完备化](metric-complete.md) 的列紧性与 Arzelà–Ascoli 定理。后续：紧算子的弱收敛刻画见 [共轭空间、弱收敛与自反空间](weak-convergence.md)。

## 1. 预解集、谱与谱的分类

把 $(A-\lambda I)^{-1}$ 看作矩阵 $(A-\lambda I)^{-1}$ 的推广，立刻遇到一个问题：在无穷维中，「逆不存在」有多种原因——不是单射、不是满射、或值域不闭。谱论就是把这几种失败方式分开研究。

!!! abstract "定义 1.1（预解集与谱）"
    设 $X$ 是复 Banach 空间，$A:D(A)\subset X\to X$ 是闭线性算子。称

    $$\rho(A)=\{\lambda\in\mathbb{C}:(\lambda I-A)^{-1}\in\mathcal{B}(X)\}$$

    为 $A$ 的**预解集**，其补集 $\sigma(A)=\mathbb{C}\setminus\rho(A)$ 称为**谱**。进一步：

    (i) $\sigma_p(A)=\{\lambda:\lambda I-A$ 不是单射$\}$，称为**点谱**，其元素是**特征值**；

    (ii) $\sigma_c(A)=\{\lambda:\lambda I-A$ 是单射、值域稠密但不等于 $X\}$，称为**连续谱**；

    (iii) $\sigma_r(A)=\{\lambda:\lambda I-A$ 是单射、值域不稠密$\}$，称为**剩余谱**。

于是 $\sigma(A)=\sigma_p(A)\cup\sigma_c(A)\cup\sigma_r(A)$，三者互不相交。有限维时只有前两种可能；无穷维时连续谱与剩余谱都会出现。

!!! abstract "定理 1.1（Gelfand）"
    设 $A\in\mathcal{B}(X)$，则 $\sigma(A)$ 是非空紧集，且

    $$r_\sigma(A)=\sup_{\lambda\in\sigma(A)}|\lambda|=\lim_{n\to\infty}\|A^n\|^{1/n}.$$

数 $r_\sigma(A)$ 称为**谱半径**。

??? note "证明（要点）"
    **要证**：$\sigma(A)$ 是非空紧集，且 $r_\sigma(A)=\lim_{n\to\infty}\|A^n\|^{1/n}$。

    把预解式 $\lambda\mapsto(\lambda I-A)^{-1}$ 看成算子值解析函数，在 $|\lambda|>\|A\|$ 时展开为 Neumann 级数 $\sum_k A^k/\lambda^{k+1}$；再用 Liouville 定理证明谱不能为空。

    **结论**：谱非空紧，谱半径公式成立。$\square$

谱的分类在乘法算子上看得最清楚。

!!! example "例 1.1（乘法算子的谱）"
    在 $C[0,1]$ 上取 $(Au)(t)=tu(t)$，在 $L^2[0,1]$ 上取同样的乘法算子。分别求谱。

??? note "解答"
    在 $C[0,1]$ 中：若 $\lambda\notin[0,1]$，则 $((\lambda-t)^{-1}u)(t)$ 是有界乘法算子，故 $\lambda\in\rho(A)$。若 $\lambda\in[0,1]$，则 $(\lambda I-A)u=0$ 只有 $u=0$，且值域中的函数 $v$ 必满足 $v(\lambda)=0$，值域不稠密，故 $\lambda\in\sigma_r(A)$。于是 $\sigma(A)=\sigma_r(A)=[0,1]$。

    在 $L^2[0,1]$ 中：$\lambda\in[0,1]$ 时 $\lambda I-A$ 仍是单射；值域是「在 $\lambda$ 的邻域外任意」的函数全体，故稠密；但 $v\equiv1$ 不在值域中（$1/(\lambda-t)\notin L^2$），故 $\lambda\in\sigma_c(A)$。于是 $\sigma(A)=\sigma_c(A)=[0,1]$。$\square$

## 2. 紧算子的定义与基本性质

紧算子把有界集压成列紧集，这正是「矩阵」在无穷维中的残余性质：单位球不再紧，但紧算子把它映成相对紧集。

!!! abstract "定义 2.1（紧算子）"
    设 $X,Y$ 是 Banach 空间，$A\in\mathcal{B}(X,Y)$。若单位球 $B_X=\{x:\|x\|\le1\}$ 的像 $A(B_X)$ 在 $Y$ 中列紧（即闭包紧），称 $A$ 为**紧算子**；紧算子全体记作 $\mathcal{K}(X,Y)$。

等价地：$X$ 中任何有界点列 $\{x_n\}$，像列 $\{Ax_n\}$ 有收敛子列。

!!! abstract "命题 2.1（紧算子的基本性质）"
    (1) $\mathcal{K}(X,Y)\subset\mathcal{B}(X,Y)$；

    (2) $\mathcal{K}(X,Y)$ 是 $\mathcal{B}(X,Y)$ 的闭线性子空间；

    (3) 若 $A\in\mathcal{B}(X,Y)$、$B\in\mathcal{K}(Y,Z)$ 或 $B\in\mathcal{B}(Y,Z)$、$A\in\mathcal{K}(X,Y)$，则 $BA\in\mathcal{K}(X,Z)$；

    (4) 紧算子的值域可分；有穷秩算子（值域有限维）是紧算子，且紧算子可有穷秩逼近（Hilbert 空间与有 Schauder 基的 Banach 空间）。

??? note "证明（要点）"
    **要证**：$\mathcal{K}(X,Y)$ 是闭线性子空间，且与有界算子的复合仍紧。

    (2) 的证明只用「相对紧集有有穷 $\varepsilon$-网」：若 $\|A_n-A\|\to0$、$A_n$ 紧，则 $A(B_X)$ 被 $A_n(B_X)$ 的 $\varepsilon$-网覆盖。连续线性算子把紧集映为紧集，给出 (3)。

    **结论**：(2) 与 (3) 成立。$\square$

!!! example "例 2.1（积分算子是紧算子）"
    设 $\Omega\subset\mathbb{R}^n$ 是有界闭集，$K\in C(\Omega\times\Omega)$，在 $C(\Omega)$ 上定义

    $$(Tu)(x)=\int_\Omega K(x,y)u(y)\,dy.$$

    求证：$T$ 是紧算子。

??? note "解答"
    令 $M=\max|K|$，则 $\|Tu\|\le M\,\mathrm{mes}(\Omega)\|u\|$，故 $T$ 有界且 $T(B_1)$ 一致有界。又

    $$|(Tu)(x)-(Tu)(x')|\le\max_{y\in\Omega}|K(x,y)-K(x',y)|\,\mathrm{mes}(\Omega)\|u\|,$$

    由 $K$ 在紧集 $\Omega\times\Omega$ 上一致连续，右端对 $\|u\|\le1$ 一致地随 $|x-x'|\to0$ 趋于 $0$，故 $T(B_1)$ 等度连续。由 Arzelà–Ascoli 定理，$T(B_1)$ 列紧。$\square$

## 3. 紧算子的谱结构

对紧算子来说，非零谱点全是特征值，且特征值只能向 $0$ 堆积。这使得紧算子的谱像「无限维矩阵的特征值表」：孤立点、有限重、趋于零。

!!! abstract "定理 3.1（Riesz–Schauder 谱定理）"
    设 $X$ 是无穷维 Banach 空间，$A\in\mathcal{K}(X)$。则

    (1) $0\in\sigma(A)$；

    (2) $\sigma(A)\setminus\{0\}=\sigma_p(A)\setminus\{0\}$；

    (3) $\sigma_p(A)$ 至多以 $0$ 为聚点；每个非零特征值的特征子空间有限维。

??? note "证明"
    **要证**：非零谱点都是特征值，且特征值只能以 $0$ 为聚点。

    **已知**：紧算子的有界集像列紧；Riesz 引理；定理 4.2（在第 4 节证明，其论证不依赖本定理）。

    **第一步（(2) 的化归）**：设 $\lambda\ne0$。若 $\lambda I-A$ 是单射，则 $T=\lambda I-A=\lambda(I-A/\lambda)$ 满足 Riesz–Fredholm 定理的条件（$A/\lambda$ 紧），由定理 4.2 得 $T$ 满射，故 $\lambda\in\rho(A)$。因此非零谱点必是特征值。

    **第二步（特征值不堆积于非零值）**：若 $\lambda_n\to\lambda\ne0$ 是互异特征值，取特征向量 $x_n$，则 $\{x_1,\dots,x_n\}$ 线性无关。令 $E_n=\operatorname{span}\{x_1,\dots,x_n\}$，由 Riesz 引理取 $y_{n+1}\in E_{n+1}$，$\|y_{n+1}\|=1$，$\operatorname{dist}(y_{n+1},E_n)\ge1/2$。

    **第三步（造无收敛子列的像列）**：对 $n>m$，

    $$Ay_n-Ay_m=\lambda_ny_n-\big(\lambda_ny_n-Ay_n+Ay_m\big),$$

    括号内的项属于 $E_{n-1}$，故 $\|Ay_n-Ay_m\|\ge|\lambda_n|/2\ge\delta/2$（$\lambda_n$ 有正下界）。这与 $A$ 紧矛盾。

    **结论**：非零特征值只能以 $0$ 为聚点；有限重由单位球在有限维特征子空间中的紧性得到。$\square$

## 4. Riesz–Fredholm 理论：Fredholm 二择一

矩阵方程 $Tx=y$ 的可解性只有两种结局：要么对每个 $y$ 都有唯一解，要么齐次方程有非零解、且右端须满足正交条件。紧算子的方程完全继承这一格局。

!!! abstract "定理 4.1（Riesz–Fredholm）"
    设 $X$ 是 Banach 空间，$A\in\mathcal{K}(X)$，$T=I-A$。则

    (1) $\sigma(T)=\sigma(T^*)$；

    (2) $\dim N(T)=\dim N(T^*)<\infty$；

    (3) $R(T)=N(T^*)^\perp$，$R(T^*)=^\perp N(T)$。

其中 $N(T)=\{x:Tx=0\}$，$R(T)=T(X)$，而 $N(T^*)^\perp=\{x:f(x)=0,\ \forall f\in N(T^*)\}$。

!!! abstract "定理 4.2（Fredholm 二择一）"
    设 $A\in\mathcal{K}(X)$，$T=I-A$。则恰有下列两种情形之一：

    (i) $N(T)=\{0\}$，此时 $R(T)=X$，且 $T^{-1}\in\mathcal{B}(X)$，方程 $Tx=y$ 对每个 $y$ 有唯一解；

    (ii) $\dim N(T)=\dim N(T^*)=n>0$，此时 $Tx=y$ 有解当且仅当 $y\perp N(T^*)$，即 $f(y)=0$ 对一切满足 $T^*f=0$ 的 $f$ 成立。

??? note "证明（思路）"
    **要证**：$N(T)=\{0\}$ 推出 $R(T)=X$；一般情形下 $R(T)$ 由 $N(T^*)$ 的正交补刻画。

    **已知**：$T=I-A$，$A$ 紧；Banach 逆算子定理；Hahn–Banach 定理；Riesz 引理。

    **第一步（单射推出满射）**：设 $N(T)=\{0\}$。若 $R(T)\ne X$，令 $X_k=T^k(X)$，则 $X_k$ 闭且严格递减。由 Riesz 引理取 $y_k\in X_k$，$\|y_k\|=1$，$\operatorname{dist}(y_k,X_{k+1})\ge1/2$，则 $Ay_n-Ay_m$ 与 $X_{m+1}$ 的距离不小于 $1/2$，与 $A$ 紧矛盾。

    **第二步（有限维核）**：$N(T)$ 的单位球是 $A$-像的紧集，故 $N(T)$ 有限维；对 $T^*$ 同理。

    **第三步（值域刻画）**：由第一步，$T$ 是单射时满射；对一般的 $T$，把 $T$ 限制在 $N(T)$ 的补空间上并用 Hahn–Banach 定理，得 $R(T)=N(T^*)^\perp$。

    **结论**：两种情形互斥且穷尽。$\square$

这个定理的现实意义是：对积分方程 $u-\int K u=y$，只需检查齐次方程有没有非零解；若有，右端还必须与共轭齐次方程的解正交。

## 5. 自伴紧算子与 Hilbert–Schmidt 定理

实对称矩阵可以用正交变换对角化。Hilbert 空间上的自伴紧算子有完全平行的结论：存在由特征向量组成的正交基，算子在这组基下是对角矩阵。

!!! abstract "定义 5.1（自伴算子）"
    设 $H$ 是 Hilbert 空间，$A\in\mathcal{B}(H)$。若 $A^*=A$，即

    $$(Ax,y)=(x,Ay)\qquad(x,y\in H),$$

    称 $A$ 为**自伴算子**（对称算子）。

!!! abstract "命题 5.1（自伴算子的基本性质）"
    (1) $(Ax,x)\in\mathbb{R}$（$x\in H$）；(2) $\sigma(A)\subset\mathbb{R}$，且 $\sigma_r(A)=\varnothing$；(3) 不同特征值的特征向量互相正交；(4) $\|A\|=\sup_{\|x\|=1}|(Ax,x)|$。

??? note "证明（要点）"
    **要证**：自伴算子满足上述四条性质。

    (1) 由 $(Ax,x)=\overline{(x,Ax)}=\overline{(Ax,x)}$ 得到；(3) 由 $\lambda(x,y)=(Ax,y)=(x,Ay)=\bar\mu(x,y)$ 得到；(4) 用平行四边形等式把 $(Ax,y)$ 用二次型表示。

    **结论**：四条性质成立。$\square$

!!! abstract "定理 5.1（极大元是特征向量）"
    设 $A\ne0$ 是自伴紧算子，则存在单位向量 $x_0$ 与实数 $\lambda$，使

    $$Ax_0=\lambda x_0,\qquad |\lambda|=\|A\|.$$

??? note "证明"
    **要证**：二次型在单位球面上的极大值点给出特征向量。

    **已知**：$\|A\|=\sup_{\|x\|=1}|(Ax,x)|$；$A$ 紧；$A$ 自伴。

    **第一步（取极大化序列）**：令 $\lambda=\sup_{\|x\|=1}(Ax,x)$（必要时用 $-A$ 代替），取 $x_n$，$\|x_n\|=1$，$(Ax_n,x_n)\to\lambda$。

    **第二步（$Ax_n-\lambda x_n\to0$）**：由自伴性，

    $$\|Ax_n-\lambda x_n\|^2=\|Ax_n\|^2-2\lambda(Ax_n,x_n)+\lambda^2\le2\lambda^2-2\lambda(Ax_n,x_n)\to0.$$

    **第三步（紧性取极限）**：$A$ 紧给出子列 $Ax_{n_k}\to y$；于是 $\lambda x_{n_k}=Ax_{n_k}-(Ax_{n_k}-\lambda x_{n_k})\to y$，令 $x_0=y/\lambda$，则 $\|x_0\|=1$ 且 $Ax_0=\lambda x_0$。

    **结论**：$|\lambda|=\|A\|$ 且 $x_0$ 是特征向量。$\square$

!!! abstract "定理 5.2（Hilbert–Schmidt 定理）"
    设 $A$ 是 Hilbert 空间 $H$ 上的自伴紧算子。则存在由 $A$ 的特征向量组成的正交规范基 $\{e_i\}$，对应特征值 $\lambda_i\in\mathbb{R}$，使

    $$Ax=\sum_i\lambda_i(x,e_i)e_i\qquad(x\in H),$$

    且非零特征值至多可数、只以 $0$ 为聚点。

??? note "证明"
    **要证**：特征向量张成整个空间，且算子在这组基下对角化。

    **已知**：定理 5.1；自伴紧算子的限制仍是自伴紧算子。

    **第一步（极大正交规范特征向量组）**：考虑由 $A$ 的特征向量组成的正交规范集，按包含关系排序；全序子集取并仍是这样的集，由 Zorn 引理取极大元 $\{e_i\}$。

    **第二步（限制到正交补）**：令 $M=\overline{\operatorname{span}}\{e_i\}$。由自伴性 $A(M)\subset M$，故 $A|_{M^\perp}$ 是自伴紧算子。

    **第三步（正交补为零）**：若 $M^\perp\ne\{0\}$ 且 $A|_{M^\perp}\ne0$，由定理 5.1 得 $M^\perp$ 中的单位特征向量，与极大性矛盾；故 $A|_{M^\perp}=0$，于是 $M^\perp$ 中每个单位向量都是 $0$ 的特征向量，仍与极大性矛盾。故 $M^\perp=\{0\}$。

    **第四步（展开）**：对 $x\in H$，$x=\sum_i(x,e_i)e_i$；由 $A$ 连续，$Ax=\sum_i\lambda_i(x,e_i)e_i$。

    **结论**：$\{e_i\}$ 是正交基，$A$ 对角化；紧性保证 $\lambda_i\to0$。$\square$

!!! example "例 5.1（矩阵算子的紧性）"
    设 $(a_{ij})$ 满足 $\sum_{i,j=1}^\infty|a_{ij}|^2<\infty$，在 $\ell^2$ 上定义 $(Ax)_i=\sum_j a_{ij}x_j$。求证：$A$ 是紧算子；若 $a_{ij}=a_{ji}$，则 $A$ 自伴。

??? note "解答"
    由 Cauchy–Schwarz，$\|Ax\|^2\le\sum_i(\sum_j|a_{ij}|^2)(\sum_j|x_j|^2)=\|(a_{ij})\|_{HS}^2\|x\|^2$，故 $A$ 有界。令 $A_N$ 为只保留 $i,j\le N$ 的截断，则 $A_N$ 有穷秩。且

    $$\|A-A_N\|^2\le\sum_{i>N\ \text{或}\ j>N}|a_{ij}|^2\to0,$$

    故 $A$ 是紧算子之极限，紧。若 $a_{ij}=a_{ji}$，则 $(Ax,y)=\sum_{i,j}a_{ij}x_j\bar y_i=\sum_{i,j}a_{ji}x_j\bar y_i=(x,Ay)$，故自伴。$\square$

## 例题

!!! example "例 6.1（Volterra 算子的谱）"
    在 $C[0,1]$ 上取 $(Tu)(t)=\int_0^t u(s)\,ds$。证明 $T$ 是紧算子，且 $\sigma(T)=\{0\}$。

??? note "解答"
    紧性：$T(B_1)$ 一致有界（$\|Tu\|\le\|u\|$）且等度连续（$|Tu(t)-Tu(t')|\le|t-t'|\|u\|$），由 Arzelà–Ascoli 定理得列紧。

    谱：若 $\lambda\ne0$ 是特征值，则 $u(t)=\lambda^{-1}\int_0^t u$，求导得 $u'=\lambda^{-1}u$，故 $u(t)=Ce^{t/\lambda}$；代入 $u(0)=0$ 得 $C=0$，故无特征值。由定理 3.1，$\sigma(T)\setminus\{0\}=\varnothing$，又 $0\in\sigma(T)$（无穷维紧算子），故 $\sigma(T)=\{0\}$。$\square$

!!! example "例 6.2（Fredholm 二择一的具体形式）"
    设 $K\in C([0,1]\times[0,1])$，$T=I-A$，其中 $(Au)(t)=\int_0^1K(t,s)u(s)\,ds$。写出 $Tu=y$ 的 Fredholm 二择一。

??? note "解答"
    由例 2.1，$A$ 在 $C[0,1]$ 上紧。于是恰有一种情形：或者 $u(t)-\int_0^1K(t,s)u(s)ds=0$ 只有零解，此时对每个 $y\in C[0,1]$ 方程有唯一连续解；或者齐次方程有 $n$ 个线性无关解，此时方程有解当且仅当

    $$\int_0^1 f(t)y(t)\,dt=0$$

    对共轭齐次方程 $f(t)-\int_0^1K(s,t)f(s)ds=0$ 的每个解 $f$ 成立。$\square$

## 习题

1. 设 $X$ 是无穷维 Banach 空间，$A\in\mathcal{K}(X)$。证明 $A$ 没有有界逆。
2. 设 $A$ 是闭线性算子，$\lambda_1,\dots,\lambda_n$ 是 $A$ 的互异特征值，$x_i$ 是对应特征向量。证明 $\{x_1,\dots,x_n\}$ 线性无关。
3. 设 $X$ 是 Banach 空间，$A\in\mathcal{K}(X)$ 且存在 $a>0$ 使 $\|Ax\|\ge a\|x\|$（$x\in X$）。证明 $\dim X<\infty$。

??? note "习题答案"
    **1.** 若 $A^{-1}\in\mathcal{B}(X)$，则 $I=A^{-1}A$ 是紧算子（紧算子与有界算子之积）。但无穷维空间中单位球不列紧：由 Riesz 引理可取 $x_n$，$\|x_n\|=1$，$\operatorname{dist}(x_n,\operatorname{span}\{x_1,\dots,x_{n-1}\})\ge1/2$，它没有收敛子列，矛盾。

    **2.** 对 $n$ 归纳。设 $\sum_{i=1}^n c_ix_i=0$，用 $A$ 作用得 $\sum_i c_i\lambda_ix_i=0$；减去 $\lambda_n$ 倍原式得 $\sum_{i<n}c_i(\lambda_i-\lambda_n)x_i=0$。由归纳假设 $c_i=0$（$i<n$），再得 $c_nx_n=0$，故 $c_n=0$。

    **3.** 由 $\|Ax\|\ge a\|x\|$ 知 $A$ 是单射且 $R(A)$ 闭：若 $Ax_n\to y$，则 $\|x_n-x_m\|\le a^{-1}\|Ax_n-Ax_m\|$，故 $x_n\to x$ 且 $y=Ax$。于是 $A^{-1}:R(A)\to X$ 有界。若 $\dim X=\infty$，则 $A(B_X)$ 的相对紧性推出 $B_X=A^{-1}(A(B_X))$ 相对紧，与 Riesz 引理矛盾（同第 1 题），故 $\dim X<\infty$。

## 相关页面

- 先修：[赋范线性空间与 Banach 空间](banach-spaces.md)——算子范数、Riesz 引理与 $C(\Omega)$、$L^p$ 等函数空间例子。
- 先修：[Banach 空间三大定理](banach-theorems.md)——开映射定理与闭图像定理是 Riesz–Fredholm 理论的工具。
- 先修：[Hilbert 空间](hilbert.md)——自伴算子、伴随算子与正交投影是 Hilbert–Schmidt 定理的语言。
- 先修：[度量空间与完备化](metric-complete.md)——积分算子的紧性由 Arzelà–Ascoli 定理判定。
- 延伸：[共轭空间、弱收敛与自反空间](weak-convergence.md)——紧算子的全连续性与弱收敛的关系。
- 上级：[数学](../index.md)。
