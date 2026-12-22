# 线性变换、基变换与对偶空间

[向量空间与基](axler-vector-spaces.md)与[线性映射与矩阵](axler-linear-maps.md)已经给出线性映射、矩阵表示与秩–零化度定理。本页处理换基与结构问题：用过渡矩阵刻画坐标与矩阵的变换，引入对偶空间、不变子空间与商空间，并把像、核、单射与满射放进同一条分解链条。这里不重复具体计算，而是补充坐标变换、对偶基、特征子空间与诱导映射这些后续标准形理论反复使用的语言。

!!! tip "前置与后续"
    前置：[向量空间与基](axler-vector-spaces.md)（基、维数、直和、基扩张）与[线性映射与矩阵](axler-linear-maps.md)（核、像、矩阵表示、秩–零化度）。后续：[特征值与上三角化](axler-eigenvalues.md)与[λ-矩阵、最小多项式与 Jordan 标准形](jordan-lambda-matrix.md)用不变子空间与根子空间推动标准形，[线性方程组、消元与矩阵的相抵](linear-systems-equivalence.md)讨论消元；计算方向见[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)。

## 1. 线性映射与线性变换

设 $U,V$ 是域 $\mathbb{F}$ 上的有限维向量空间。线性映射只要求保持加法与标量乘法；当定义域与值域相同，它常被称为线性变换，而复合结构使 $L(V)$ 成为一个代数。

!!! abstract "定义 1.1（线性映射与线性变换）"
    设 $\mathcal{A}:U\to V$ 是映射。若对一切 $\boldsymbol{u},\boldsymbol{v}\in U$、$\lambda\in\mathbb{F}$ 有

    $$\mathcal{A}(\boldsymbol{u}+\boldsymbol{v})=\mathcal{A}\boldsymbol{u}+\mathcal{A}\boldsymbol{v},\qquad \mathcal{A}(\lambda\boldsymbol{u})=\lambda\mathcal{A}\boldsymbol{u},$$

    则称 $\mathcal{A}$ 为 $U$ 到 $V$ 的**线性映射**（线性算子）。当 $U=V$ 时称为 $V$ 上的**线性变换**。全体记作 $L(U,V)$ 与 $L(V)$。

恒等映射 $\mathcal{I}$、零映射 $\mathcal{O}$ 都是线性映射；微商 $p(x)\mapsto p'(x)$ 与积分 $p(x)\mapsto\int_0^x p(t)\,\mathrm{d}t$ 也是，因为求导与积分都保持线性组合。线性映射在基上的像决定整个映射：取定 $U$ 的基 $\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n$，任给 $V$ 中 $n$ 个向量 $\boldsymbol{w}_1,\dots,\boldsymbol{w}_n$，就存在唯一的 $\mathcal{A}\in L(U,V)$ 使 $\mathcal{A}\boldsymbol{\varepsilon}_j=\boldsymbol{w}_j$。

!!! abstract "定义 1.2（线性映射的运算与复合）"
    对 $\mathcal{A},\mathcal{B}\in L(U,V)$ 与 $\lambda\in\mathbb{F}$，定义

    $$(\mathcal{A}+\mathcal{B})\boldsymbol{u}=\mathcal{A}\boldsymbol{u}+\mathcal{B}\boldsymbol{u},\qquad (\lambda\mathcal{A})\boldsymbol{u}=\lambda(\mathcal{A}\boldsymbol{u}).$$

    若 $\mathcal{B}\in L(V,W)$，复合 $\mathcal{B}\mathcal{A}:U\to W$ 定义为 $(\mathcal{B}\mathcal{A})\boldsymbol{u}=\mathcal{B}(\mathcal{A}\boldsymbol{u})$。复合一般不交换，但满足结合律；若存在 $\mathcal{B}:V\to U$ 与 $\mathcal{C}:V\to U$ 使 $\mathcal{B}\mathcal{A}=\mathcal{I}_U$、$\mathcal{A}\mathcal{C}=\mathcal{I}_V$，则称 $\mathcal{A}$ **可逆**，此时 $\mathcal{B}=\mathcal{C}$，记作 $\mathcal{A}^{-1}$。

!!! abstract "定理 1.1（左逆、右逆与单满射）"
    设 $\mathcal{A}\in L(U,V)$。则 $\mathcal{A}$ 有左逆当且仅当 $\mathcal{A}$ 是单射；有右逆当且仅当 $\mathcal{A}$ 是满射。

??? note "证明"
    **要证**：$\mathcal{A}$ 有左逆 $\mathcal{B}$（$\mathcal{B}\mathcal{A}=\mathcal{I}_U$）当且仅当 $\mathcal{A}$ 单射；有右逆 $\mathcal{C}$（$\mathcal{A}\mathcal{C}=\mathcal{I}_V$）当且仅当 $\mathcal{A}$ 满射。

    **已知**：线性映射的定义；线性映射由基上的像唯一决定；每个线性无关组都可扩充为基（见[向量空间与基](axler-vector-spaces.md)）。

    **第一步（左逆）**：若 $\mathcal{B}\mathcal{A}=\mathcal{I}_U$ 且 $\mathcal{A}\boldsymbol{u}=\mathcal{A}\boldsymbol{v}$，则 $\boldsymbol{u}=\mathcal{B}\mathcal{A}\boldsymbol{u}=\mathcal{B}\mathcal{A}\boldsymbol{v}=\boldsymbol{v}$，故 $\mathcal{A}$ 单射。反之设 $\mathcal{A}$ 单射，取 $U$ 的基 $\boldsymbol{u}_1,\dots,\boldsymbol{u}_n$，则 $\mathcal{A}\boldsymbol{u}_1,\dots,\mathcal{A}\boldsymbol{u}_n$ 线性无关，扩充为 $V$ 的基。令 $\mathcal{B}(\mathcal{A}\boldsymbol{u}_i)=\boldsymbol{u}_i$、其余基向量映为零，便得 $\mathcal{B}\mathcal{A}=\mathcal{I}_U$。

    **第二步（右逆）**：若 $\mathcal{A}\mathcal{C}=\mathcal{I}_V$，则对任意 $\boldsymbol{v}\in V$ 有 $\boldsymbol{v}=\mathcal{A}(\mathcal{C}\boldsymbol{v})$，故 $\mathcal{A}$ 满射。反之设 $\mathcal{A}$ 满射，对 $V$ 的每组基向量选一个原像，令 $\mathcal{C}$ 把该基向量映到这个原像；由基上的像唯一决定 $\mathcal{C}\in L(V,U)$，且 $\mathcal{A}\mathcal{C}=\mathcal{I}_V$。

    **结论**：左逆存在等价于单射，右逆存在等价于满射。有限维且 $\dim U=\dim V$ 时，两者又都等价于可逆。$\square$

特别地，$L(U,V)$ 与 $\mathbb{F}^{m\times n}$ 同构，故 $\dim L(U,V)=mn$；当 $U=V$ 且 $\dim U<\infty$ 时，$\mathcal{A}$ 单射、满射与可逆三者等价。

## 2. 矩阵表示与基变换

固定两组基后，线性映射被矩阵完全记录。换基时坐标按过渡矩阵的逆变换；同一映射换两端的基时，矩阵按「左乘逆、右乘过渡」变化；当映射是线性变换且两端用同一组新基，这正是相似关系。

!!! abstract "定义 2.1（过渡矩阵与坐标变换）"
    设 $\{\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n\}$ 与 $\{\boldsymbol{\eta}_1,\dots,\boldsymbol{\eta}_n\}$ 都是 $V$ 的基，且

    $$(\boldsymbol{\eta}_1,\dots,\boldsymbol{\eta}_n)=(\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n)P.$$

    称 $P$ 为从旧基到新基的**过渡矩阵**。它的列向量是新基在旧基下的坐标，故 $P$ 可逆。若 $\boldsymbol{v}$ 在两组基下的坐标分别为 $\boldsymbol{x}$ 与 $\boldsymbol{y}$，则

    $$\boldsymbol{x}=P\boldsymbol{y},\qquad \boldsymbol{y}=P^{-1}\boldsymbol{x}.$$

!!! abstract "定义 2.2（线性映射的矩阵）"
    设 $\mathcal{A}:U\to V$ 线性，$\{\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n\}$ 与 $\{\boldsymbol{\eta}_1,\dots,\boldsymbol{\eta}_m\}$ 分别是 $U,V$ 的基。令 $A=(a_{ij})$ 满足 $\mathcal{A}\boldsymbol{\varepsilon}_j=\sum_{i=1}^m a_{ij}\boldsymbol{\eta}_i$，即

    $$\mathcal{A}(\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n)=(\boldsymbol{\eta}_1,\dots,\boldsymbol{\eta}_m)A,$$

    称 $A$ 为 $\mathcal{A}$ 在这两组基下的矩阵。若 $\boldsymbol{x}$ 是 $\boldsymbol{u}$ 在 $U$ 的基下的坐标，则 $\mathcal{A}\boldsymbol{u}$ 在 $V$ 的基下的坐标是 $A\boldsymbol{x}$。

!!! abstract "定理 2.1（基变换下的矩阵变换）"
    设 $U$ 的基过渡矩阵为 $P$，$V$ 的基过渡矩阵为 $Q$，$\mathcal{A}:U\to V$ 在旧基下的矩阵为 $A$，在新基下的矩阵为 $A'$。则

    $$A'=Q^{-1}AP.$$

    特别地，当 $U=V$ 且两端取同一组新基时 $Q=P$，得到 $A'=P^{-1}AP$；这说明线性变换在不同基下的矩阵彼此**相似**。

??? note "证明"
    **要证**：$A'=Q^{-1}AP$；同一线性变换在不同基下的矩阵满足 $A'=P^{-1}AP$。

    **已知**：新基满足 $(\boldsymbol{\varepsilon}'_1,\dots,\boldsymbol{\varepsilon}'_n)=(\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n)P$ 与 $(\boldsymbol{\eta}'_1,\dots,\boldsymbol{\eta}'_m)=(\boldsymbol{\eta}_1,\dots,\boldsymbol{\eta}_m)Q$；$\mathcal{A}(\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n)=(\boldsymbol{\eta}_1,\dots,\boldsymbol{\eta}_m)A$ 与 $\mathcal{A}(\boldsymbol{\varepsilon}'_1,\dots,\boldsymbol{\varepsilon}'_n)=(\boldsymbol{\eta}'_1,\dots,\boldsymbol{\eta}'_m)A'$。

    **第一步**：由线性性 $\mathcal{A}(\boldsymbol{\varepsilon}'_1,\dots,\boldsymbol{\varepsilon}'_n)=\mathcal{A}(\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n)P=(\boldsymbol{\eta}_1,\dots,\boldsymbol{\eta}_m)AP$。

    **第二步**：另一方面 $\mathcal{A}(\boldsymbol{\varepsilon}'_1,\dots,\boldsymbol{\varepsilon}'_n)=(\boldsymbol{\eta}'_1,\dots,\boldsymbol{\eta}'_m)A'=(\boldsymbol{\eta}_1,\dots,\boldsymbol{\eta}_m)QA'$。比较表达式，由基向量坐标的唯一性得 $AP=QA'$，即 $A'=Q^{-1}AP$。

    **第三步（线性变换情形）**：取 $U=V$、两端用同一组新基，则 $Q=P$，上式化为 $A'=P^{-1}AP$。这正是相似的定义，故同一线性变换在不同基下的矩阵彼此相似。

    **结论**：一般线性映射换两端基的矩阵为 $Q^{-1}AP$，线性变换换基的矩阵为 $P^{-1}AP$。$\square$

矩阵表示给出双射 $L(U,V)\to\mathbb{F}^{m\times n}$；换基只把矩阵换成相抵的 $Q^{-1}AP$，因此秩保持不变。取定一组旧基后，$V$ 的所有基与 $GL_n(\mathbb{F})$ 一一对应。

## 3. 像、核与秩–零化度

线性映射把子空间送到子空间，也把原点拉回一个子空间。像记录「能到达什么」，核记录「什么被压成零」；维数关系把这两件事精确地配平。

!!! abstract "定义 3.1（像、核、秩与零度）"
    设 $\mathcal{A}\in L(U,V)$。集合 $\operatorname{Im}\mathcal{A}=\{\mathcal{A}\boldsymbol{u}:\boldsymbol{u}\in U\}$ 称为 $\mathcal{A}$ 的**像**，$\operatorname{Ker}\mathcal{A}=\{\boldsymbol{u}\in U:\mathcal{A}\boldsymbol{u}=0\}$ 称为 $\mathcal{A}$ 的**核**。两者分别是 $V,U$ 的子空间；$\dim\operatorname{Im}\mathcal{A}$ 称为**秩**，$\dim\operatorname{Ker}\mathcal{A}$ 称为**零度**。

这里 $\operatorname{Ker}\mathcal{A}$ 与 $\operatorname{Im}\mathcal{A}$ 也就是[线性映射与矩阵](axler-linear-maps.md)中的零空间与值域，两种记法含义相同。

!!! abstract "定理 3.1（秩–零化度定理）"
    设 $U$ 有限维，则

    $$\dim U=\dim\operatorname{Ker}\mathcal{A}+\dim\operatorname{Im}\mathcal{A}.$$

??? note "证明"
    **要证**：像的维数加核的维数等于定义域的维数。

    **已知**：$\operatorname{Ker}\mathcal{A}$ 与 $\operatorname{Im}\mathcal{A}$ 是子空间；有限维空间的任意线性无关组可以扩充为基；线性映射由基上的像唯一决定。

    **第一步（扩张核的基）**：取核的一组基 $\boldsymbol{u}_1,\dots,\boldsymbol{u}_r$，由基扩张定理扩充为 $U$ 的基 $\boldsymbol{u}_1,\dots,\boldsymbol{u}_r,\boldsymbol{w}_1,\dots,\boldsymbol{w}_s$，则 $\dim U=r+s$。

    **第二步（像由后半组生成）**：任意 $\boldsymbol{u}=\sum_{i=1}^r a_i\boldsymbol{u}_i+\sum_{j=1}^s b_j\boldsymbol{w}_j$ 满足 $\mathcal{A}\boldsymbol{u}=\sum_{j=1}^s b_j\mathcal{A}\boldsymbol{w}_j$，故 $\operatorname{Im}\mathcal{A}=\operatorname{span}\{\mathcal{A}\boldsymbol{w}_1,\dots,\mathcal{A}\boldsymbol{w}_s\}$。

    **第三步（后半组的像线性无关）**：若 $\sum_{j=1}^s c_j\mathcal{A}\boldsymbol{w}_j=0$，则 $\sum_{j=1}^s c_j\boldsymbol{w}_j\in\operatorname{Ker}\mathcal{A}$，于是它可写成 $\boldsymbol{u}_1,\dots,\boldsymbol{u}_r$ 的组合。由 $\boldsymbol{u}_1,\dots,\boldsymbol{u}_r,\boldsymbol{w}_1,\dots,\boldsymbol{w}_s$ 线性无关得所有 $c_j=0$。

    **结论**：$\mathcal{A}\boldsymbol{w}_1,\dots,\mathcal{A}\boldsymbol{w}_s$ 是像的基，故 $\dim\operatorname{Im}\mathcal{A}=s$，从而 $\dim U=r+s=\dim\operatorname{Ker}\mathcal{A}+\dim\operatorname{Im}\mathcal{A}$。$\square$

由此立刻得到：$\mathcal{A}$ 单射当且仅当 $\operatorname{Ker}\mathcal{A}=\{0\}$；当 $\dim U=\dim V$ 时，单射、满射与可逆三者等价。再取核的补空间 $W$（$U=\operatorname{Ker}\mathcal{A}\oplus W$），限制 $\mathcal{A}|_W:W\to\operatorname{Im}\mathcal{A}$ 既是单射又是满射，故为同构；这说明核之外的部分正好「无重复地」覆盖像。

## 4. 对偶空间与对偶映射

线性映射的值在域 $\mathbb{F}$ 中时称为线性泛函。所有线性泛函按函数的加法与数乘构成 $V$ 的对偶空间；取一组基后，对偶空间有一组与之配对的**对偶基**，它把「坐标」写成「泛函取值」。

!!! abstract "定义 4.1（对偶空间与对偶基）"
    设 $V$ 是 $\mathbb{F}$ 上的有限维向量空间，$V^*=L(V,\mathbb{F})$ 称为它的**对偶空间**，其元素称为线性泛函。若 $\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n$ 是 $V$ 的基，令 $\boldsymbol{\varepsilon}_i^*\in V^*$ 由 $\boldsymbol{\varepsilon}_i^*(\boldsymbol{\varepsilon}_j)=\delta_{ij}$ 确定，则 $\{\boldsymbol{\varepsilon}_1^*,\dots,\boldsymbol{\varepsilon}_n^*\}$ 称为该基的**对偶基**。

!!! abstract "定理 4.1（对偶基是基）"
    设 $\dim V=n<\infty$，则 $\boldsymbol{\varepsilon}_1^*,\dots,\boldsymbol{\varepsilon}_n^*$ 是 $V^*$ 的基，$\dim V^*=n$；任意 $f\in V^*$ 满足 $f=\sum_{i=1}^n f(\boldsymbol{\varepsilon}_i)\boldsymbol{\varepsilon}_i^*$，即 $f$ 在对偶基下的坐标是 $(f(\boldsymbol{\varepsilon}_1),\dots,f(\boldsymbol{\varepsilon}_n))$。

??? note "证明"
    **要证**：$\boldsymbol{\varepsilon}_1^*,\dots,\boldsymbol{\varepsilon}_n^*$ 线性无关且张成 $V^*$。

    **已知**：$\boldsymbol{\varepsilon}_i^*(\sum_{j=1}^n x_j\boldsymbol{\varepsilon}_j)=x_i$；线性泛函由基上的取值唯一决定。

    **第一步（线性无关）**：若 $\sum_{i=1}^n\lambda_i\boldsymbol{\varepsilon}_i^*=0$，两边作用到 $\boldsymbol{\varepsilon}_k$ 得 $\lambda_k=0$（$k=1,\dots,n$），故线性无关。

    **第二步（张成）**：任取 $f\in V^*$，令 $g=\sum_{i=1}^n f(\boldsymbol{\varepsilon}_i)\boldsymbol{\varepsilon}_i^*$。对每个基向量 $\boldsymbol{\varepsilon}_k$ 有 $g(\boldsymbol{\varepsilon}_k)=f(\boldsymbol{\varepsilon}_k)$，由线性性 $g=f$。

    **结论**：对偶基是 $V^*$ 的基，故 $\dim V^*=n$；上式也给出 $f$ 在对偶基下的坐标。$\square$

若新基由 $(\boldsymbol{\eta}_1,\dots,\boldsymbol{\eta}_n)=(\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n)P$ 给出，则由 $\boldsymbol{\eta}_j^*(\boldsymbol{\eta}_k)=\delta_{jk}$ 解得 $\boldsymbol{\eta}_j^*=\sum_{i=1}^n(P^{-1})_{ji}\boldsymbol{\varepsilon}_i^*$，即对偶基的过渡矩阵为 $P^{-T}$。

!!! abstract "定义 4.2（对偶映射）"
    设 $\mathcal{A}\in L(U,V)$。它的**对偶映射（转置）** $\mathcal{A}^t:V^*\to U^*$ 定义为

    $$(\mathcal{A}^t f)(\boldsymbol{u})=f(\mathcal{A}\boldsymbol{u})\qquad(f\in V^*,\ \boldsymbol{u}\in U).$$

    $\mathcal{A}^t$ 是线性映射；若 $\mathcal{A}$ 在 $U,V$ 的基下的矩阵为 $A$，则 $\mathcal{A}^t$ 在对应的对偶基下的矩阵是 $A^{\mathrm T}$。

!!! abstract "定理 4.2（对偶映射的矩阵）"
    设 $U,V$ 的基对对偶基分别为 $\{\boldsymbol{\varepsilon}_i^*\}$、$\{\boldsymbol{\eta}_i^*\}$，$\mathcal{A}\boldsymbol{\varepsilon}_j=\sum_{i=1}^m a_{ij}\boldsymbol{\eta}_i$。则 $\mathcal{A}^t\boldsymbol{\eta}_i^*=\sum_{j=1}^n a_{ij}\boldsymbol{\varepsilon}_j^*$，故 $\mathcal{A}^t$ 的矩阵是 $A^{\mathrm T}$。

??? note "证明"
    **要证**：$\mathcal{A}^t$ 在 $V^*,U^*$ 的对偶基下的矩阵等于 $A^{\mathrm T}$。

    **已知**：$\mathcal{A}\boldsymbol{\varepsilon}_j=\sum_{k=1}^m a_{kj}\boldsymbol{\eta}_k$；$\boldsymbol{\eta}_i^*\boldsymbol{\eta}_k=\delta_{ik}$；$\boldsymbol{\varepsilon}_j^*\boldsymbol{\varepsilon}_l=\delta_{jl}$。

    **第一步**：对 $f=\boldsymbol{\eta}_i^*$ 与 $\boldsymbol{\varepsilon}_j$，$(\mathcal{A}^t\boldsymbol{\eta}_i^*)(\boldsymbol{\varepsilon}_j)=\boldsymbol{\eta}_i^*(\mathcal{A}\boldsymbol{\varepsilon}_j)=\boldsymbol{\eta}_i^*(\sum_{k=1}^m a_{kj}\boldsymbol{\eta}_k)=a_{ij}$。

    **第二步**：若 $\mathcal{A}^t\boldsymbol{\eta}_i^*=\sum_{l=1}^n c_{li}\boldsymbol{\varepsilon}_l^*$，两边作用 $\boldsymbol{\varepsilon}_j$ 得 $c_{ji}=a_{ij}$；矩阵的元素满足 $C_{ji}=A_{ij}$，故 $C=A^{\mathrm T}$。

    **结论**：$\mathcal{A}$ 的转置矩阵为 $A^{\mathrm T}$。$\square$

对偶映射反变：$(\mathcal{B}\mathcal{A})^t=\mathcal{A}^t\mathcal{B}^t$。此外有自然映射 $j:V\to V^{**}$，$j(\boldsymbol{v})(f)=f(\boldsymbol{v})$；它总是单射，有限维时是同构，因此 $V$ 与二次对偶可以典范地等同。

## 5. 不变子空间与特征子空间

线性变换反复作用时，有些子空间被整个留在自身之内，这样的子空间可以被单独限制成更小的变换。一维不变子空间尤其重要，它对应特征向量；把不同特征值的特征子空间并列，则得到直和分解。

!!! abstract "定义 5.1（不变子空间与限制）"
    设 $\mathcal{T}\in L(V)$，$U\le V$。若对一切 $\boldsymbol{u}\in U$ 有 $\mathcal{T}\boldsymbol{u}\in U$，即 $\mathcal{T}(U)\subseteq U$，则称 $U$ 是 $\mathcal{T}$ 的**不变子空间**。此时映射 $\mathcal{T}|_U:U\to U$，$\boldsymbol{u}\mapsto\mathcal{T}\boldsymbol{u}$ 仍是线性变换，称为 $\mathcal{T}$ 在 $U$ 上的**限制**。

$\{0\}$ 与 $V$ 是任何算子的不变子空间。$\operatorname{Ker}p(\mathcal{T})$ 与 $\operatorname{Im}p(\mathcal{T})$（$p$ 为多项式）也不变；若干不变子空间的交与和仍不变。取 $U$ 的基并扩充为 $V$ 的基，算子的矩阵因此获得分块上三角形状。

!!! abstract "定理 5.1（不变子空间与分块上三角）"
    设 $\mathcal{T}\in L(V)$，$U$ 是 $\mathcal{T}$ 的 $k$ 维不变子空间。取 $U$ 的基 $\boldsymbol{u}_1,\dots,\boldsymbol{u}_k$ 并扩充为 $V$ 的基 $\boldsymbol{u}_1,\dots,\boldsymbol{u}_k,\boldsymbol{v}_1,\dots,\boldsymbol{v}_{n-k}$。则 $\mathcal{T}$ 在这组基下的矩阵形如

    $$\begin{pmatrix}A_{11}&A_{12}\\ 0&A_{22}\end{pmatrix},$$

    其中 $A_{11}$ 是 $\mathcal{T}|_U$ 的矩阵；$A_{11}$ 为 $k\times k$，$A_{22}$ 为 $(n-k)\times(n-k)$。

??? note "证明"
    **要证**：在上述基下，算子矩阵的前 $k$ 列后 $n-k$ 行为零。

    **已知**：$U=\operatorname{span}\{\boldsymbol{u}_1,\dots,\boldsymbol{u}_k\}$ 在 $\mathcal{T}$ 下不变；$\boldsymbol{u}_1,\dots,\boldsymbol{u}_k,\boldsymbol{v}_1,\dots,\boldsymbol{v}_{n-k}$ 是 $V$ 的基。

    **第一步**：对 $1\le j\le k$，$\mathcal{T}\boldsymbol{u}_j\in U$，故 $\mathcal{T}\boldsymbol{u}_j=\sum_{i=1}^k a_{ij}\boldsymbol{u}_i$，它在后 $n-k$ 个基向量上的坐标全为零。

    **第二步**：矩阵的第 $j$ 列就是 $\mathcal{T}\boldsymbol{u}_j$ 的坐标，所以前 $k$ 列的下方 $(n-k)$ 行全为零。按前 $k$ 列与后 $n-k$ 列分块，即得所述形如 $\begin{pmatrix}A_{11}&A_{12}\\ 0&A_{22}\end{pmatrix}$ 的矩阵，左上块 $A_{11}$ 正是限制的矩阵。

    **结论**：不变子空间使矩阵呈分块上三角形状。$\square$

!!! abstract "定义 5.2（特征子空间、根子空间与循环子空间）"
    设 $\mathcal{T}\in L(V)$。若 $\lambda\in\mathbb{F}$ 使 $E_\lambda=\operatorname{Ker}(\mathcal{T}-\lambda\mathcal{I})\ne\{0\}$，则称 $\lambda$ 为**特征值**，$E_\lambda$ 称为对应的**特征子空间**；其非零向量称为特征向量。对固定 $\lambda$，集合 $R_\lambda=\bigcup_{m\ge1}\operatorname{Ker}(\mathcal{T}-\lambda\mathcal{I})^m$ 称为**根子空间**；对向量 $\boldsymbol{v}\in V$，由 $\boldsymbol{v},\mathcal{T}\boldsymbol{v},\mathcal{T}^2\boldsymbol{v},\dots$ 张成的子空间称为**循环子空间**。这三个子空间都在 $\mathcal{T}$ 下不变；有限维时 $R_\lambda$ 的链最终稳定。

不同特征值的特征向量不能互相抵消；证明只需对特征向量的个数作一次归纳。

!!! abstract "定理 5.2（不同特征值的特征子空间直和）"
    设 $\lambda_1,\dots,\lambda_k$ 是 $\mathcal{T}$ 的两两不同的特征值，$\boldsymbol{v}_i\in E_{\lambda_i}$ 且 $\boldsymbol{v}_1+\dots+\boldsymbol{v}_k=0$。则每个 $\boldsymbol{v}_i=0$；从而 $E_{\lambda_1}+\dots+E_{\lambda_k}$ 是直和。

??? note "证明"
    **要证**：若 $\sum_{i=1}^k\boldsymbol{v}_i=0$ 且 $\boldsymbol{v}_i\in E_{\lambda_i}$，则每个 $\boldsymbol{v}_i=0$。

    **已知**：$\lambda_1,\dots,\lambda_k$ 两两不同；$\mathcal{T}\boldsymbol{v}_i=\lambda_i\boldsymbol{v}_i$；特征子空间的定义。

    **第一步**：对 $\sum_{i=1}^k\boldsymbol{v}_i=0$ 两边作用 $\mathcal{T}$，得 $\sum_{i=1}^k\lambda_i\boldsymbol{v}_i=0$。

    **第二步**：用第一式乘 $\lambda_k$ 减去第二式，得 $\sum_{i=1}^{k-1}(\lambda_k-\lambda_i)\boldsymbol{v}_i=0$。因 $\lambda_k\ne\lambda_i$，由对 $k-1$ 个特征值的归纳假设得 $\boldsymbol{v}_1=\dots=\boldsymbol{v}_{k-1}=0$，代回第一式得 $\boldsymbol{v}_k=0$（$k=1$ 时结论显然）。

    **结论**：每个 $\boldsymbol{v}_i=0$，故 $E_{\lambda_1}+\dots+E_{\lambda_k}$ 是直和。$\square$

若 $V=U\oplus W$ 且 $U,W$ 都在 $\mathcal{T}$ 下不变，则 $\mathcal{T}$ 在拼接基下的矩阵是分块对角的 $\operatorname{diag}(A_{11},A_{22})$。

## 6. 商空间与线性映射的诱导

把子空间 $W$ 中的向量视为「零」，剩下的信息由陪集 $\boldsymbol{v}+W$ 承载。商空间就是这样得到的向量空间；当 $W$ 不变时，线性变换在商空间上仍有余下的作用，而第一同构定理把像空间与商空间等同起来。

!!! abstract "定义 6.1（商空间）"
    设 $W\le V$。对 $\boldsymbol{v}\in V$，集合 $[\boldsymbol{v}]=\boldsymbol{v}+W=\{\boldsymbol{v}+\boldsymbol{w}:\boldsymbol{w}\in W\}$ 称为 $\boldsymbol{v}$ 的**陪集**（模 $W$ 的同余类）。所有陪集的集合记作 $V/W$，在

    $$[\boldsymbol{u}]+[\boldsymbol{v}]=[\boldsymbol{u}+\boldsymbol{v}],\qquad \lambda[\boldsymbol{v}]=[\lambda\boldsymbol{v}]$$

    下成为线性空间，称为 $V$ 关于 $W$ 的**商空间**。投影 $\pi:V\to V/W$，$\boldsymbol{v}\mapsto[\boldsymbol{v}]$ 是线性满射，$\operatorname{Ker}\pi=W$。

!!! abstract "定义 6.2（诱导映射）"
    设 $W$ 是 $\mathcal{T}\in L(V)$ 的不变子空间。定义 $\overline{\mathcal{T}}:V/W\to V/W$ 为

    $$\overline{\mathcal{T}}[\boldsymbol{v}]=[\mathcal{T}\boldsymbol{v}].$$

    若 $[\boldsymbol{v}]=[\boldsymbol{v}']$，则 $\boldsymbol{v}-\boldsymbol{v}'\in W$；由 $W$ 不变得 $\mathcal{T}(\boldsymbol{v}-\boldsymbol{v}')\in W$，故 $[\mathcal{T}\boldsymbol{v}]=[\mathcal{T}\boldsymbol{v}']$，定义与代表元无关。$\overline{\mathcal{T}}$ 是线性变换，且在定理 5.1 的分块中，它的矩阵正是右下块 $A_{22}$。

!!! abstract "定理 6.1（第一同构定理）"
    设 $\mathcal{A}\in L(U,V)$，则映射

    $$\overline{\mathcal{A}}:U/\operatorname{Ker}\mathcal{A}\to\operatorname{Im}\mathcal{A},\qquad [\boldsymbol{u}]\mapsto\mathcal{A}\boldsymbol{u}$$

    是同构；因此 $U/\operatorname{Ker}\mathcal{A}\cong\operatorname{Im}\mathcal{A}$，且 $\dim U=\dim\operatorname{Ker}\mathcal{A}+\dim\operatorname{Im}\mathcal{A}$。

??? note "证明"
    **要证**：$\overline{\mathcal{A}}$ 良定义、线性，并且是双射。

    **已知**：$\operatorname{Ker}\mathcal{A}$ 是子空间；商空间的加法与数乘定义；$\mathcal{A}$ 线性。

    **第一步（良定义与线性）**：若 $[\boldsymbol{u}]=[\boldsymbol{u}']$，则 $\boldsymbol{u}-\boldsymbol{u}'\in\operatorname{Ker}\mathcal{A}$，故 $\mathcal{A}\boldsymbol{u}=\mathcal{A}\boldsymbol{u}'$。线性由 $\overline{\mathcal{A}}([\boldsymbol{u}]+[\boldsymbol{v}])=\mathcal{A}(\boldsymbol{u}+\boldsymbol{v})=\mathcal{A}\boldsymbol{u}+\mathcal{A}\boldsymbol{v}$ 与数乘同理得到。

    **第二步（单射）**：若 $\overline{\mathcal{A}}([\boldsymbol{u}])=0$，则 $\mathcal{A}\boldsymbol{u}=0$，即 $\boldsymbol{u}\in\operatorname{Ker}\mathcal{A}$，故 $[\boldsymbol{u}]=0$。

    **第三步（满射）**：任意 $\boldsymbol{y}\in\operatorname{Im}\mathcal{A}$ 都可写成 $\boldsymbol{y}=\mathcal{A}\boldsymbol{u}$，于是 $\boldsymbol{y}=\overline{\mathcal{A}}([\boldsymbol{u}])$。

    **结论**：$\overline{\mathcal{A}}$ 是线性双射，故为同构；两边取维数并用定理 3.1 即得维数公式。$\square$

取 $W$ 的补空间 $W'$（$V=W\oplus W'$），自然映射 $\boldsymbol{w}'\mapsto[\boldsymbol{w}']$ 是 $W'$ 到 $V/W$ 的同构，因此 $\dim(V/W)=\dim V-\dim W$。若把 $V$ 拆成两个不变子空间的直和 $V=U\oplus W$，则 $V$ 与外部直积 $U\times W$ 同构（映射 $(\boldsymbol{u},\boldsymbol{w})\mapsto\boldsymbol{u}+\boldsymbol{w}$）；商空间与补空间的这一对比，正是「先模掉 $W$，再看剩下的部分」的精确表述。

## 例题

!!! example "例 1.1（换基把矩阵对角化）"
    设 $\mathcal{T}\in L(\mathbb{R}^2)$ 在标准基 $\boldsymbol{e}_1,\boldsymbol{e}_2$ 下的矩阵为 $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$。取新基 $\boldsymbol{\beta}_1=(1,1)^{\mathrm T}$、$\boldsymbol{\beta}_2=(1,-1)^{\mathrm T}$，求过渡矩阵 $P$ 与 $\mathcal{T}$ 在新基下的矩阵。

??? note "解答"
    以新基向量为列得 $P=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$，$P^{-1}=\frac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}$。于是

    $$P^{-1}AP=\frac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}\begin{pmatrix}3&1\\3&-1\end{pmatrix}=\begin{pmatrix}3&0\\0&1\end{pmatrix}.$$

    直接验证：$\mathcal{T}\boldsymbol{\beta}_1=(3,3)^{\mathrm T}=3\boldsymbol{\beta}_1$，$\mathcal{T}\boldsymbol{\beta}_2=(1,-1)^{\mathrm T}=\boldsymbol{\beta}_2$。因此新矩阵为 $\operatorname{diag}(3,1)$，两个新基向量正是特征向量。$\square$

!!! example "例 1.2（核、像与直和分解）"
    设 $\mathcal{A}:\mathbb{R}^3\to\mathbb{R}^2$，$\mathcal{A}(x,y,z)=(x+y,y+z)$。求核与像，并取核的补空间 $W$ 使 $\mathbb{R}^3=\operatorname{Ker}\mathcal{A}\oplus W$。

??? note "解答"
    令 $x+y=0$、$y+z=0$，得核由 $(1,-1,1)^{\mathrm T}$ 张成，故 $\dim\operatorname{Ker}\mathcal{A}=1$。矩阵为 $\begin{pmatrix}1&1&0\\0&1&1\end{pmatrix}$，秩为 $2$，故 $\operatorname{Im}\mathcal{A}=\mathbb{R}^2$，$\dim\operatorname{Im}\mathcal{A}=2$。取 $W=\operatorname{span}\{\boldsymbol{e}_1,\boldsymbol{e}_2\}$；$\mathcal{A}\boldsymbol{e}_1=(1,0)^{\mathrm T}$、$\mathcal{A}\boldsymbol{e}_2=(1,1)^{\mathrm T}$ 线性无关，故 $W\cap\operatorname{Ker}\mathcal{A}=\{0\}$、$\mathbb{R}^3=\operatorname{Ker}\mathcal{A}\oplus W$。$\mathcal{A}|_W$ 在这两组基下的矩阵为 $\begin{pmatrix}1&1\\0&1\end{pmatrix}$，可逆。$\square$

!!! example "例 1.3（商空间上的诱导变换）"
    设 $\mathcal{T}\in L(\mathbb{R}^2)$，$\mathcal{T}(x,y)=(x+y,y)$。取 $W=\operatorname{span}\{\boldsymbol{e}_1\}$，验证 $W$ 不变，并求 $\overline{\mathcal{T}}$ 在商空间 $\mathbb{R}^2/W$ 上的矩阵。

??? note "解答"
    $\mathcal{T}\boldsymbol{e}_1=\boldsymbol{e}_1\in W$，故 $W$ 不变。$\mathcal{T}$ 在基 $\boldsymbol{e}_1,\boldsymbol{e}_2$ 下的矩阵为 $\begin{pmatrix}1&1\\0&1\end{pmatrix}$；$W$ 对应前 $1$ 维不变子空间，右下块为 $[1]$。具体地，$\overline{\mathcal{T}}([\boldsymbol{e}_2])=[\boldsymbol{e}_1+\boldsymbol{e}_2]=[\boldsymbol{e}_2]$，故 $\overline{\mathcal{T}}$ 是 $1$ 维商空间上的恒等变换，矩阵为 $(1)$。$\square$

## 习题

1. 设 $\mathcal{T}\in L(\mathbb{R}^2)$ 在标准基下的矩阵为 $A=\begin{pmatrix}1&2\\0&3\end{pmatrix}$，新基由过渡矩阵 $P=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ 给出。求 $\mathcal{T}$ 在新基下的矩阵 $B=P^{-1}AP$。
2. 在 $\mathbb{R}^3$ 中取基 $\boldsymbol{\beta}_1=(1,0,1)^{\mathrm T}$、$\boldsymbol{\beta}_2=(0,1,1)^{\mathrm T}$、$\boldsymbol{\beta}_3=(1,1,1)^{\mathrm T}$。求它的对偶基，并求 $f(x,y,z)=x+2y+3z$ 在对偶基下的坐标。
3. 设 $\mathcal{T}\in L(V)$，$W$ 是 $\mathcal{T}$ 的不变子空间。证明在商空间上 $\operatorname{Ker}\overline{\mathcal{T}}=\mathcal{T}^{-1}(W)/W$ 且 $\operatorname{Im}\overline{\mathcal{T}}=(\operatorname{Im}\mathcal{T}+W)/W$。

??? note "习题答案"
    **1.** $P^{-1}=\frac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}$，$AP=\begin{pmatrix}3&-1\\3&-3\end{pmatrix}$，故

    $$B=P^{-1}AP=\frac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}\begin{pmatrix}3&-1\\3&-3\end{pmatrix}=\begin{pmatrix}3&-2\\0&1\end{pmatrix}.$$

    **2.** 设 $f_i=ax+by+cz$。由 $f_1(\boldsymbol{\beta}_j)=\delta_{1j}$ 得 $a+c=1$、$b+c=0$、$a+b+c=0$，解得 $f_1=-y+z$；同理解得 $f_2=-x+z$、$f_3=x+y-z$。因为 $f$ 在对偶基下的坐标是 $(f(\boldsymbol{\beta}_1),f(\boldsymbol{\beta}_2),f(\boldsymbol{\beta}_3))=(4,5,6)$，故 $f=4f_1+5f_2+6f_3$。

    **3.** $\overline{\mathcal{T}}[\boldsymbol{v}]=[\boldsymbol{0}]$ 当且仅当 $\mathcal{T}\boldsymbol{v}\in W$，即 $\boldsymbol{v}\in\mathcal{T}^{-1}(W)$；两边模掉 $W$ 得核的公式。像由所有 $[\mathcal{T}\boldsymbol{v}]$ 组成，而 $[\mathcal{T}\boldsymbol{v}]$ 的集合正是 $(\operatorname{Im}\mathcal{T}+W)/W$。

## 相关页面

- 先修：[向量空间与基](axler-vector-spaces.md)
- 先修：[线性映射与矩阵](axler-linear-maps.md)
- 后续：[特征值与上三角化](axler-eigenvalues.md)
- 后续：[λ-矩阵、最小多项式与 Jordan 标准形](jordan-lambda-matrix.md)
- 相关：[线性方程组、消元与矩阵的相抵](linear-systems-equivalence.md)
- 相关：[双线性函数、辛形式与 Hermite 型](bilinear-forms.md)
- 计算：[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)
