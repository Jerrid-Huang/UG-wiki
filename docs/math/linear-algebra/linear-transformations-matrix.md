# 线性变换、基变换与对偶空间

[向量空间与基](axler-vector-spaces.md)给出基与维数，[线性映射与矩阵](axler-linear-maps.md)给出线性映射、矩阵表示与秩–零化度定理。本页补上换基所需的坐标语言：过渡矩阵如何同时改变坐标与矩阵、对偶空间如何把坐标写成泛函取值、不变子空间与商空间如何把算子拆成更小的作用。这些构造是后续特征值与 Jordan 标准形的公共基础。

!!! tip "前置与后续"
    前置：[向量空间与基](axler-vector-spaces.md)、[线性映射与矩阵](axler-linear-maps.md)。后续：[特征值与上三角化](axler-eigenvalues.md)、[λ-矩阵、最小多项式与 Jordan 标准形](jordan-lambda-matrix.md)。

## 1. 过渡矩阵与坐标变换

取定基后向量由坐标唯一表示；换基时矩阵与坐标同时变化，且方向相反。

!!! abstract "定义 1.1（过渡矩阵）"
    设 $\{\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n\}$ 与 $\{\boldsymbol{\eta}_1,\dots,\boldsymbol{\eta}_n\}$ 是域 $\mathbb{F}$ 上有限维向量空间 $V$ 的两组基，且

    $$(\boldsymbol{\eta}_1,\dots,\boldsymbol{\eta}_n)=(\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n)\boldsymbol{P}.$$

    称 $\boldsymbol{P}$ 为**从 $\{\boldsymbol{\varepsilon}_i\}$ 到 $\{\boldsymbol{\eta}_i\}$ 的过渡矩阵**（transition matrix）；$\boldsymbol{P}$ 的第 $j$ 列是 $\boldsymbol{\eta}_j$ 在旧基下的坐标，即 $\boldsymbol{\eta}_j=\sum_iP_{ij}\boldsymbol{\varepsilon}_i$。

!!! abstract "命题 1.1（过渡矩阵可逆与坐标变换）"
    上述 $\boldsymbol{P}$ 可逆；若 $\boldsymbol{v}$ 在两组基下的坐标分别为 $\boldsymbol{x}$、$\boldsymbol{y}$，则 $\boldsymbol{x}=\boldsymbol{P}\boldsymbol{y}$、$\boldsymbol{y}=\boldsymbol{P}^{-1}\boldsymbol{x}$。

??? note "证明"
    **要证**：$\boldsymbol{P}$ 可逆，且 $\boldsymbol{x}=\boldsymbol{P}\boldsymbol{y}$。

    **已知**：两组基都是 $V$ 的基；基下坐标唯一（[向量空间与基](axler-vector-spaces.md)的定义 4.1）。

    **第一步（可逆）**：反解两组基的关系，存在矩阵 $\boldsymbol{Q}$ 使 $(\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n)=(\boldsymbol{\eta}_1,\dots,\boldsymbol{\eta}_n)\boldsymbol{Q}$；代入得 $(\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n)=(\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n)\boldsymbol{P}\boldsymbol{Q}$。由坐标唯一性，$\boldsymbol{P}\boldsymbol{Q}$ 必为单位矩阵，故 $\boldsymbol{P}$ 可逆。

    **第二步（坐标）**：$\boldsymbol{v}=\sum_jy_j\boldsymbol{\eta}_j=\sum_jy_j\sum_iP_{ij}\boldsymbol{\varepsilon}_i=\sum_i(\boldsymbol{P}\boldsymbol{y})_i\boldsymbol{\varepsilon}_i$。由坐标唯一，$\boldsymbol{x}=\boldsymbol{P}\boldsymbol{y}$；左乘 $\boldsymbol{P}^{-1}$ 得 $\boldsymbol{y}=\boldsymbol{P}^{-1}\boldsymbol{x}$。

    **结论**：$\boldsymbol{P}$ 可逆，坐标按 $\boldsymbol{x}=\boldsymbol{P}\boldsymbol{y}$ 变换。$\square$

## 2. 矩阵表示与基变换

取定基后，线性映射由基向量的像唯一记录；换基时矩阵按过渡矩阵作左右乘。

!!! abstract "定义 2.1（线性映射的矩阵）"
    设 $\mathcal{A}:U\to V$ 是域 $\mathbb{F}$ 上有限维向量空间之间的线性映射，$\{\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n\}$ 与 $\{\boldsymbol{\eta}_1,\dots,\boldsymbol{\eta}_m\}$ 分别是 $U,V$ 的基。令 $\boldsymbol{A}=(a_{ij})$ 满足 $\mathcal{A}\boldsymbol{\varepsilon}_j=\sum_{i=1}^m a_{ij}\boldsymbol{\eta}_i$，即 $\mathcal{A}(\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n)=(\boldsymbol{\eta}_1,\dots,\boldsymbol{\eta}_m)\boldsymbol{A}$，称 $\boldsymbol{A}$ 为 $\mathcal{A}$ 在这两组基下的矩阵。

当 $U=V$ 时，称 $\mathcal{A}$ 为 $V$ 上的**线性变换**（linear transformation），也常称**算子**（operator）；下文用 $\mathcal{T}$ 记算子。

!!! abstract "定义 2.2（相似）"
    设 $\boldsymbol{A},\boldsymbol{B}$ 为 $n$ 阶矩阵。若存在可逆矩阵 $\boldsymbol{P}$ 使 $\boldsymbol{B}=\boldsymbol{P}^{-1}\boldsymbol{A}\boldsymbol{P}$，则称 $\boldsymbol{A}$ 与 $\boldsymbol{B}$ **相似**（similar），记作 $\boldsymbol{A}\sim\boldsymbol{B}$。

!!! abstract "定理 2.1（基变换下的矩阵变换）"
    设 $U,V$ 是 $\mathbb{F}$ 上的有限维向量空间，$\mathcal{A}:U\to V$ 线性，$\boldsymbol{P}$ 是 $U$ 的基从 $\{\boldsymbol{\varepsilon}_i\}$ 到 $\{\boldsymbol{\varepsilon}'_i\}$ 的过渡矩阵，$\boldsymbol{Q}$ 是 $V$ 的基从 $\{\boldsymbol{\eta}_i\}$ 到 $\{\boldsymbol{\eta}'_i\}$ 的过渡矩阵；$\mathcal{A}$ 在旧基下的矩阵为 $\boldsymbol{A}$，在新基下为 $\boldsymbol{A}'$。则

    $$\boldsymbol{A}'=\boldsymbol{Q}^{-1}\boldsymbol{A}\boldsymbol{P}.$$

    当 $U=V$ 且新旧基相同（$\boldsymbol{Q}=\boldsymbol{P}$）时 $\boldsymbol{A}'=\boldsymbol{P}^{-1}\boldsymbol{A}\boldsymbol{P}$，即 $\boldsymbol{A}$ 与 $\boldsymbol{A}'$ 相似。

??? note "证明"
    **要证**：一般线性映射换两端基时矩阵为 $\boldsymbol{Q}^{-1}\boldsymbol{A}\boldsymbol{P}$；同一空间换基时矩阵为 $\boldsymbol{P}^{-1}\boldsymbol{A}\boldsymbol{P}$。

    **已知**：$(\boldsymbol{\varepsilon}'_1,\dots,\boldsymbol{\varepsilon}'_n)=(\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n)\boldsymbol{P}$，$(\boldsymbol{\eta}'_1,\dots,\boldsymbol{\eta}'_m)=(\boldsymbol{\eta}_1,\dots,\boldsymbol{\eta}_m)\boldsymbol{Q}$；定义 2.1 的矩阵表示。

    **第一步（用旧基计算）**：由线性性，$\mathcal{A}(\boldsymbol{\varepsilon}'_1,\dots,\boldsymbol{\varepsilon}'_n)=\mathcal{A}(\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n)\boldsymbol{P}=(\boldsymbol{\eta}_1,\dots,\boldsymbol{\eta}_m)\boldsymbol{A}\boldsymbol{P}$。

    **第二步（用新基表示）**：另一方面 $\mathcal{A}(\boldsymbol{\varepsilon}'_1,\dots,\boldsymbol{\varepsilon}'_n)=(\boldsymbol{\eta}'_1,\dots,\boldsymbol{\eta}'_m)\boldsymbol{A}'=(\boldsymbol{\eta}_1,\dots,\boldsymbol{\eta}_m)\boldsymbol{Q}\boldsymbol{A}'$。比较两式，由坐标唯一性得 $\boldsymbol{A}\boldsymbol{P}=\boldsymbol{Q}\boldsymbol{A}'$，故 $\boldsymbol{A}'=\boldsymbol{Q}^{-1}\boldsymbol{A}\boldsymbol{P}$。

    **结论**：换两端基时矩阵为 $\boldsymbol{Q}^{-1}\boldsymbol{A}\boldsymbol{P}$，同一空间换基时为 $\boldsymbol{P}^{-1}\boldsymbol{A}\boldsymbol{P}$。$\square$

## 3. 像、核与秩–零化度

像记录“能到达什么”，核记录“什么被压成零”；秩–零化度定理把两者与定义域的维数配平。

!!! abstract "定义 3.1（像、核、秩与零度）"
    设 $U$ 有限维，$\mathcal{A}:U\to V$ 线性。集合 $\operatorname{Im}\mathcal{A}=\{\mathcal{A}\boldsymbol{u}:\boldsymbol{u}\in U\}$ 称为 $\mathcal{A}$ 的**像**（image），$\operatorname{Ker}\mathcal{A}=\{\boldsymbol{u}\in U:\mathcal{A}\boldsymbol{u}=0\}$ 称为 $\mathcal{A}$ 的**核**（kernel）；二者分别是 $V,U$ 的子空间，$\dim\operatorname{Im}\mathcal{A}$ 与 $\dim\operatorname{Ker}\mathcal{A}$ 分别称为**秩**（rank）与**零度**（nullity）。

这里 $\operatorname{Ker}\mathcal{A}$ 与 $\operatorname{Im}\mathcal{A}$ 就是[线性映射与矩阵](axler-linear-maps.md)中的零空间 $\mathrm{null}\,\mathcal{A}$ 与值域 $\mathrm{range}\,\mathcal{A}$，两种记法含义相同。

!!! abstract "定理 3.1（秩–零化度定理）"
    设 $U$ 有限维，$\mathcal{A}:U\to V$ 线性，则 $\dim U=\dim\operatorname{Ker}\mathcal{A}+\dim\operatorname{Im}\mathcal{A}$。

??? note "证明"
    **要证**：像的维数加核的维数等于定义域的维数。

    **已知**：$\operatorname{Ker}\mathcal{A}$、$\operatorname{Im}\mathcal{A}$ 是子空间；线性无关组可扩充为基（[向量空间与基](axler-vector-spaces.md)的定理 4.2）。

    **第一步（扩张核的基）**：取核的一组基 $\boldsymbol{u}_1,\dots,\boldsymbol{u}_r$，扩充为 $U$ 的基 $\boldsymbol{u}_1,\dots,\boldsymbol{u}_r,\boldsymbol{w}_1,\dots,\boldsymbol{w}_s$，则 $\dim U=r+s$。

    **第二步（像由后半组生成）**：任意 $\boldsymbol{u}=\sum_{i=1}^r a_i\boldsymbol{u}_i+\sum_{j=1}^s b_j\boldsymbol{w}_j$ 满足 $\mathcal{A}\boldsymbol{u}=\sum_{j=1}^s b_j\mathcal{A}\boldsymbol{w}_j$，故 $\operatorname{Im}\mathcal{A}=\operatorname{span}\{\mathcal{A}\boldsymbol{w}_1,\dots,\mathcal{A}\boldsymbol{w}_s\}$。

    **第三步（后半组的像线性无关）**：若 $\sum_{j=1}^s c_j\mathcal{A}\boldsymbol{w}_j=0$，则 $\sum_{j=1}^s c_j\boldsymbol{w}_j\in\operatorname{Ker}\mathcal{A}$，于是它可写成 $\boldsymbol{u}_1,\dots,\boldsymbol{u}_r$ 的组合；由基的线性无关性得所有 $c_j=0$。

    **结论**：$\mathcal{A}\boldsymbol{w}_1,\dots,\mathcal{A}\boldsymbol{w}_s$ 是像的基，故 $\dim\operatorname{Im}\mathcal{A}=s$，从而 $\dim U=r+s=\dim\operatorname{Ker}\mathcal{A}+\dim\operatorname{Im}\mathcal{A}$。$\square$

## 4. 对偶空间与对偶映射

把线性映射的值域取成数域，得到线性泛函；它们组成对偶空间，取基后可用对偶基写坐标。

!!! abstract "定义 4.1（对偶空间与对偶基）"
    设 $V$ 是 $\mathbb{F}$ 上有限维向量空间。线性映射 $f:V\to\mathbb{F}$ 称为**线性泛函**（linear functional），全体线性泛函构成的空间 $V^*$ 称为 $V$ 的**对偶空间**（dual space）。若 $\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n$ 是 $V$ 的基，令 $\boldsymbol{\varepsilon}_i^*\in V^*$ 由 $\boldsymbol{\varepsilon}_i^*(\boldsymbol{\varepsilon}_j)=\delta_{ij}$ 确定（$i=j$ 时为 $1$，$i\ne j$ 时为 $0$），则 $\{\boldsymbol{\varepsilon}_1^*,\dots,\boldsymbol{\varepsilon}_n^*\}$ 称为该基的**对偶基**（dual basis）。

!!! abstract "命题 4.1（对偶基是基）"
    设 $\dim V=n<\infty$，则 $\boldsymbol{\varepsilon}_1^*,\dots,\boldsymbol{\varepsilon}_n^*$ 是 $V^*$ 的基，$\dim V^*=n$；任意 $f\in V^*$ 满足 $f=\sum_{i=1}^n f(\boldsymbol{\varepsilon}_i)\boldsymbol{\varepsilon}_i^*$，即 $f$ 在对偶基下的坐标是 $(f(\boldsymbol{\varepsilon}_1),\dots,f(\boldsymbol{\varepsilon}_n))$。

??? note "证明"
    **要证**：$\boldsymbol{\varepsilon}_1^*,\dots,\boldsymbol{\varepsilon}_n^*$ 线性无关、张成 $V^*$，且后一式给出坐标。

    **已知**：$\boldsymbol{\varepsilon}_i^*(\sum_jx_j\boldsymbol{\varepsilon}_j)=x_i$；线性泛函由基上的取值唯一决定。

    **第一步（线性无关）**：若 $\sum_i\lambda_i\boldsymbol{\varepsilon}_i^*=0$，两边作用到 $\boldsymbol{\varepsilon}_k$ 得 $\lambda_k=0$（$k=1,\dots,n$），故线性无关。

    **第二步（张成与坐标）**：任取 $f\in V^*$，令 $g=\sum_if(\boldsymbol{\varepsilon}_i)\boldsymbol{\varepsilon}_i^*$。对每个基向量 $\boldsymbol{\varepsilon}_k$ 有 $g(\boldsymbol{\varepsilon}_k)=f(\boldsymbol{\varepsilon}_k)$，由线性性 $g=f$。

    **结论**：对偶基是 $V^*$ 的基，故 $\dim V^*=n$；上式也给出 $f$ 在对偶基下的坐标。$\square$

!!! abstract "定义 4.2（对偶映射）"
    设 $U,V$ 有限维，$\mathcal{A}:U\to V$ 线性。它的**对偶映射**（dual map，也称转置）$\mathcal{A}^t:V^*\to U^*$ 定义为

    $$(\mathcal{A}^tf)(\boldsymbol{u})=f(\mathcal{A}\boldsymbol{u})\qquad(f\in V^*,\ \boldsymbol{u}\in U).$$

    由定义可直接验证 $\mathcal{A}^t$ 保持加法与数乘，故是线性映射。

!!! abstract "定理 4.1（对偶映射的矩阵）"
    设 $U,V$ 有限维，$\mathcal{A}:U\to V$ 线性，关于基 $\{\boldsymbol{\varepsilon}_j\}$ 与 $\{\boldsymbol{\eta}_i\}$ 的矩阵为 $\boldsymbol{A}=(a_{ij})$，即 $\mathcal{A}\boldsymbol{\varepsilon}_j=\sum_{i=1}^m a_{ij}\boldsymbol{\eta}_i$；对应的对偶基为 $\{\boldsymbol{\varepsilon}_j^*\}$ 与 $\{\boldsymbol{\eta}_i^*\}$。则 $\mathcal{A}^t\boldsymbol{\eta}_i^*=\sum_{j=1}^n a_{ij}\boldsymbol{\varepsilon}_j^*$，故 $\mathcal{A}^t$ 在对偶基下的矩阵是 $\boldsymbol{A}^{\mathrm T}$。

??? note "证明"
    **要证**：$\mathcal{A}^t$ 在对偶基下的矩阵等于 $\boldsymbol{A}^{\mathrm T}$。

    **已知**：$\mathcal{A}\boldsymbol{\varepsilon}_j=\sum_{k=1}^m a_{kj}\boldsymbol{\eta}_k$；$\boldsymbol{\eta}_i^*(\boldsymbol{\eta}_k)=\delta_{ik}$、$\boldsymbol{\varepsilon}_j^*(\boldsymbol{\varepsilon}_l)=\delta_{jl}$。

    **第一步（系数）**：$(\mathcal{A}^t\boldsymbol{\eta}_i^*)(\boldsymbol{\varepsilon}_j)=\boldsymbol{\eta}_i^*(\mathcal{A}\boldsymbol{\varepsilon}_j)=\boldsymbol{\eta}_i^*(\sum_k a_{kj}\boldsymbol{\eta}_k)=a_{ij}$。

    **第二步（读矩阵）**：若 $\mathcal{A}^t\boldsymbol{\eta}_i^*=\sum_l c_{li}\boldsymbol{\varepsilon}_l^*$，两边作用 $\boldsymbol{\varepsilon}_j$ 得 $c_{ji}=a_{ij}$，故 $\mathcal{A}^t$ 的矩阵为 $\boldsymbol{A}^{\mathrm T}$。

    **结论**：$\mathcal{A}$ 的对偶映射的矩阵为 $\boldsymbol{A}^{\mathrm T}$。$\square$

## 5. 不变子空间与商空间

把子空间 $W$ 中的向量视为零，剩余信息由陪集承载；当 $W$ 在算子下不变时，算子在商空间上仍有作用。

!!! abstract "定义 5.1（不变子空间与限制）"
    设 $\mathcal{T}:V\to V$ 线性，$U$ 是 $V$ 的子空间。若对一切 $\boldsymbol{u}\in U$ 有 $\mathcal{T}\boldsymbol{u}\in U$，即 $\mathcal{T}(U)\subseteq U$，则称 $U$ 是 $\mathcal{T}$ 的**不变子空间**（invariant subspace）。此时 $\mathcal{T}|_U:U\to U$，$\boldsymbol{u}\mapsto\mathcal{T}\boldsymbol{u}$ 仍是线性变换，称为 $\mathcal{T}$ 在 $U$ 上的**限制**（restriction）。

!!! abstract "定理 5.1（不变子空间与分块上三角）"
    设 $\mathcal{T}:V\to V$ 线性，$U$ 是 $\mathcal{T}$ 的 $k$ 维不变子空间。取 $U$ 的基 $\boldsymbol{u}_1,\dots,\boldsymbol{u}_k$ 并扩充为 $V$ 的基 $\boldsymbol{u}_1,\dots,\boldsymbol{u}_k,\boldsymbol{v}_1,\dots,\boldsymbol{v}_{n-k}$，则 $\mathcal{T}$ 在这组基下的矩阵形如

    $$\begin{pmatrix}\boldsymbol{A}_{11}&\boldsymbol{A}_{12}\\\boldsymbol{0}&\boldsymbol{A}_{22}\end{pmatrix},$$

    其中 $\boldsymbol{A}_{11}$ 是 $\mathcal{T}|_U$ 的矩阵，阶为 $k$。

??? note "证明"
    **要证**：在上述基下算子矩阵的左下 $(n-k)\times k$ 块为零。

    **已知**：$U=\operatorname{span}\{\boldsymbol{u}_1,\dots,\boldsymbol{u}_k\}$ 在 $\mathcal{T}$ 下不变；所列向量是 $V$ 的基。

    **第一步**：对 $1\le j\le k$，$\mathcal{T}\boldsymbol{u}_j\in U$，故 $\mathcal{T}\boldsymbol{u}_j=\sum_{i=1}^k a_{ij}\boldsymbol{u}_i$，它在后 $n-k$ 个基向量上的坐标全为零。

    **第二步**：矩阵的第 $j$ 列是 $\mathcal{T}\boldsymbol{u}_j$ 的坐标，故前 $k$ 列的后 $n-k$ 行为零；按前 $k$ 列与后 $n-k$ 列分块即得所述形状，左上块为限制的矩阵。

    **结论**：不变子空间使矩阵呈分块上三角形状。$\square$

若 $V=U\oplus W$ 且 $U,W$ 都在 $\mathcal{T}$ 下不变，则取拼接基时 $\mathcal{T}$ 的矩阵是分块对角的 $\operatorname{diag}(\boldsymbol{A}_{11},\boldsymbol{A}_{22})$；这里 $\oplus$ 表示直和，定义见[向量空间与基](axler-vector-spaces.md)的定义 2.1。

!!! abstract "定义 5.2（商空间）"
    设 $W$ 是 $V$ 的子空间。对 $\boldsymbol{v}\in V$，集合 $[\boldsymbol{v}]=\boldsymbol{v}+W=\{\boldsymbol{v}+\boldsymbol{w}:\boldsymbol{w}\in W\}$ 称为 $\boldsymbol{v}$ 的**陪集**（coset）。所有陪集在 $[\boldsymbol{u}]+[\boldsymbol{v}]=[\boldsymbol{u}+\boldsymbol{v}]$、$\lambda[\boldsymbol{v}]=[\lambda\boldsymbol{v}]$ 下构成向量空间，称为 $V$ 关于 $W$ 的**商空间**（quotient space），记作 $V/W$。投影 $\pi:V\to V/W$，$\boldsymbol{v}\mapsto[\boldsymbol{v}]$ 是线性映射，$\operatorname{Ker}\pi=W$。

!!! abstract "定义 5.3（诱导变换）"
    设 $W$ 是 $\mathcal{T}:V\to V$ 的不变子空间。定义 $\overline{\mathcal{T}}:V/W\to V/W$ 为 $\overline{\mathcal{T}}[\boldsymbol{v}]=[\mathcal{T}\boldsymbol{v}]$。若 $[\boldsymbol{v}]=[\boldsymbol{v}']$，则 $\boldsymbol{v}-\boldsymbol{v}'\in W$，由 $W$ 的不变性得 $\mathcal{T}(\boldsymbol{v}-\boldsymbol{v}')\in W$，故定义与代表元无关；$\overline{\mathcal{T}}$ 是线性变换，称为 $\mathcal{T}$ 在 $V/W$ 上的**诱导变换**（induced map）。

!!! abstract "定理 5.2（第一同构定理）"
    设 $U$ 有限维，$\mathcal{A}:U\to V$ 线性，则 $\overline{\mathcal{A}}:U/\operatorname{Ker}\mathcal{A}\to\operatorname{Im}\mathcal{A}$，$[\boldsymbol{u}]\mapsto\mathcal{A}\boldsymbol{u}$ 是同构（即线性双射）；因此 $U/\operatorname{Ker}\mathcal{A}\cong\operatorname{Im}\mathcal{A}$，且 $\dim U=\dim\operatorname{Ker}\mathcal{A}+\dim\operatorname{Im}\mathcal{A}$。

??? note "证明"
    **要证**：$\overline{\mathcal{A}}$ 良定义、线性，并且是双射。

    **已知**：$\operatorname{Ker}\mathcal{A}$ 是子空间（[线性映射与矩阵](axler-linear-maps.md)的命题 2.1）；定义 5.2 的商空间运算；$\mathcal{A}$ 线性。

    **第一步（良定义与线性）**：若 $[\boldsymbol{u}]=[\boldsymbol{u}']$，则 $\boldsymbol{u}-\boldsymbol{u}'\in\operatorname{Ker}\mathcal{A}$，故 $\mathcal{A}\boldsymbol{u}=\mathcal{A}\boldsymbol{u}'$；线性由 $\overline{\mathcal{A}}([\boldsymbol{u}]+[\boldsymbol{v}])=\mathcal{A}(\boldsymbol{u}+\boldsymbol{v})=\mathcal{A}\boldsymbol{u}+\mathcal{A}\boldsymbol{v}$ 及数乘同理得到。

    **第二步（单射）**：若 $\overline{\mathcal{A}}([\boldsymbol{u}])=0$，则 $\mathcal{A}\boldsymbol{u}=0$，即 $\boldsymbol{u}\in\operatorname{Ker}\mathcal{A}$，故 $[\boldsymbol{u}]=0$。

    **第三步（满射）**：任意 $\boldsymbol{y}\in\operatorname{Im}\mathcal{A}$ 可写成 $\boldsymbol{y}=\mathcal{A}\boldsymbol{u}$，于是 $\boldsymbol{y}=\overline{\mathcal{A}}([\boldsymbol{u}])$。

    **结论**：$\overline{\mathcal{A}}$ 是线性双射，故为同构；两边取维数并用定理 3.1 即得维数公式。$\square$

## 例题

!!! example "例 1.1（换基把矩阵对角化）"
    设 $\mathcal{T}:\mathbb{R}^2\to\mathbb{R}^2$ 在标准基 $\boldsymbol{e}_1,\boldsymbol{e}_2$ 下的矩阵为 $\boldsymbol{A}=\begin{pmatrix}2&1\\1&2\end{pmatrix}$。取新基 $\boldsymbol{\beta}_1=(1,1)^{\mathrm T}$、$\boldsymbol{\beta}_2=(1,-1)^{\mathrm T}$，求过渡矩阵 $\boldsymbol{P}$ 与 $\mathcal{T}$ 在新基下的矩阵。

??? note "解答"
    以新基向量为列得从标准基到新基的过渡矩阵 $\boldsymbol{P}=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$，$\boldsymbol{P}^{-1}=\frac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}$。由定理 2.1，

    $$\boldsymbol{P}^{-1}\boldsymbol{A}\boldsymbol{P}=\frac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}\begin{pmatrix}2&1\\1&2\end{pmatrix}\begin{pmatrix}1&1\\1&-1\end{pmatrix}=\begin{pmatrix}3&0\\0&1\end{pmatrix}.$$

    直接验证：$\mathcal{T}\boldsymbol{\beta}_1=(3,3)^{\mathrm T}=3\boldsymbol{\beta}_1$，$\mathcal{T}\boldsymbol{\beta}_2=(1,-1)^{\mathrm T}=\boldsymbol{\beta}_2$，故新矩阵为 $\operatorname{diag}(3,1)$。

!!! example "例 1.2（核、像与直和分解）"
    设 $\mathcal{A}:\mathbb{R}^3\to\mathbb{R}^2$，$\mathcal{A}(x,y,z)=(x+y,\ y+z)$。求核与像，并取子空间 $W$ 使 $\mathbb{R}^3=\operatorname{Ker}\mathcal{A}\oplus W$。

??? note "解答"
    令 $x+y=0$、$y+z=0$，得核由 $(1,-1,1)^{\mathrm T}$ 张成，故 $\dim\operatorname{Ker}\mathcal{A}=1$。像含 $\mathcal{A}\boldsymbol{e}_1=(1,0)^{\mathrm T}$ 与 $\mathcal{A}\boldsymbol{e}_2=(1,1)^{\mathrm T}$，两者线性无关，故 $\dim\operatorname{Im}\mathcal{A}=2$，即 $\operatorname{Im}\mathcal{A}=\mathbb{R}^2$，与定理 3.1 相符（$1+2=3$）。取 $W=\operatorname{span}\{\boldsymbol{e}_1,\boldsymbol{e}_2\}$；核向量 $(1,-1,1)^{\mathrm T}$ 不在 $W$ 中，故 $W\cap\operatorname{Ker}\mathcal{A}=\{0\}$、$\mathbb{R}^3=\operatorname{Ker}\mathcal{A}\oplus W$；$\mathcal{A}|_W$ 在基 $\boldsymbol{e}_1,\boldsymbol{e}_2$ 与标准基下的矩阵为可逆的 $\begin{pmatrix}1&1\\0&1\end{pmatrix}$。

## 习题

1. 在 $\mathbb{R}^3$ 中取基 $\boldsymbol{\beta}_1=(1,0,1)^{\mathrm T}$、$\boldsymbol{\beta}_2=(0,1,1)^{\mathrm T}$、$\boldsymbol{\beta}_3=(1,1,1)^{\mathrm T}$。求它的对偶基，并求 $f(x,y,z)=x+2y+3z$ 在对偶基下的坐标。
2. 设 $\mathcal{T}:V\to V$ 线性，$W$ 是 $\mathcal{T}$ 的不变子空间。证明在商空间 $V/W$ 上 $\operatorname{Ker}\overline{\mathcal{T}}=\mathcal{T}^{-1}(W)/W$ 且 $\operatorname{Im}\overline{\mathcal{T}}=(\operatorname{Im}\mathcal{T}+W)/W$，其中 $\mathcal{T}^{-1}(W)=\{\boldsymbol{v}\in V:\mathcal{T}\boldsymbol{v}\in W\}$，$+$ 表示子空间的和。

??? note "习题答案"
    **1.** 设 $f_i=ax+by+cz$。由 $f_1(\boldsymbol{\beta}_j)=\delta_{1j}$ 得 $a+c=1$、$b+c=0$、$a+b+c=0$，解得 $f_1=-y+z$；同理解得 $f_2=-x+z$、$f_3=x+y-z$。因为 $f$ 在对偶基下的坐标是 $(f(\boldsymbol{\beta}_1),f(\boldsymbol{\beta}_2),f(\boldsymbol{\beta}_3))=(4,5,6)$，故 $f=4f_1+5f_2+6f_3$。

    **2.** $\overline{\mathcal{T}}[\boldsymbol{v}]=[\boldsymbol{0}]$ 当且仅当 $\mathcal{T}\boldsymbol{v}\in W$，即 $\boldsymbol{v}\in\mathcal{T}^{-1}(W)$；两边模掉 $W$ 得核的公式。像由所有 $[\mathcal{T}\boldsymbol{v}]$ 组成，而 $[\mathcal{T}\boldsymbol{v}]$ 的集合正是 $(\operatorname{Im}\mathcal{T}+W)/W$。

## 相关页面

- 先修：[向量空间与基](axler-vector-spaces.md)
- 先修：[线性映射与矩阵](axler-linear-maps.md)
- 后续：[特征值与上三角化](axler-eigenvalues.md)
- 后续：[λ-矩阵、最小多项式与 Jordan 标准形](jordan-lambda-matrix.md)
