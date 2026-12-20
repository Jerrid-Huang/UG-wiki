# 双线性函数、辛形式与 Hermite 型

[张量积与双线性型](roman-tensor.md)把双线性映射放进张量积的泛性质，[多线性形式、交错形式与置换](axler-determinant-multilinear.md)已经处理对称双线性形式与矩阵。本页不再重复这些长证明，而是系统处理一般（不必对称）的双线性函数：基变换下的合同关系、非退化性与对偶同构、斜对称型的标准形与辛基，以及在复空间上把第二变量共轭化得到的 Hermite 型。主线是「选基后看矩阵」，分类问题依次归结为合同、复相合与惯性指数。

!!! tip "前置与后续"
    前置：[向量空间与基](axler-vector-spaces.md)（基与维数）、[线性变换、基变换与对偶空间](linear-transformations-matrix.md)（过渡矩阵、对偶空间）、[张量积与双线性型](roman-tensor.md)（双线性映射与张量积）与[多线性形式、交错形式与置换](axler-determinant-multilinear.md)（对称双线性形式）。后续：[欧氏空间与酉空间](euclidean-unitary-space.md)与[内积空间与谱定理](axler-inner-product.md)讨论正定情形下的正交化、Hermite 型与伴随，二次型的惯性理论见[二次型、合同变换与惯性定理](quadratic-forms-inertia.md)；最优化中的正定二次型见[凸函数](../../opt/convex-functions.md)。

## 1. 双线性函数与矩阵

双线性函数对两个变量分别线性。与线性映射不同，它吃一对向量，因此固定一组基后由 $n^2$ 个数决定；换基时这 $n^2$ 个数按合同变化，合同关系是分类双线性型的正确等价关系。

!!! abstract "定义 1.1（双线性函数）"
    设 $V$ 是域 $\mathbb{F}$ 上的有限维向量空间。映射 $\beta:V\times V\to\mathbb{F}$ 称为**双线性函数**（双线性型），若对一切 $\boldsymbol{x},\boldsymbol{x}',\boldsymbol{y},\boldsymbol{y}'\in V$ 与 $\lambda,\mu\in\mathbb{F}$ 有

    $$\beta(\lambda\boldsymbol{x}+\mu\boldsymbol{x}',\boldsymbol{y})=\lambda\beta(\boldsymbol{x},\boldsymbol{y})+\mu\beta(\boldsymbol{x}',\boldsymbol{y}),$$

    $$\beta(\boldsymbol{x},\lambda\boldsymbol{y}+\mu\boldsymbol{y}')=\lambda\beta(\boldsymbol{x},\boldsymbol{y})+\mu\beta(\boldsymbol{x},\boldsymbol{y}').$$

实内积空间的内积、矩阵空间上的 $\operatorname{tr}(X^{\mathrm T}AY)$，以及 $\beta(\boldsymbol{x},\boldsymbol{y})=f(\boldsymbol{x})g(\boldsymbol{y})$（$f,g$ 为线性泛函）都是双线性函数。固定基后，$V$ 上双线性函数的全体是一个线性空间，维数为 $n^2$。

!!! abstract "定义 1.2（矩阵、合同与秩）"
    设 $\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n$ 是 $V$ 的基，$G=(\beta(\boldsymbol{\varepsilon}_i,\boldsymbol{\varepsilon}_j))$ 称为 $\beta$ 在这组基下的**矩阵**。若 $\boldsymbol{x},\boldsymbol{y}$ 是 $\boldsymbol{u},\boldsymbol{v}$ 的坐标列向量，则

    $$\beta(\boldsymbol{u},\boldsymbol{v})=\boldsymbol{x}^{\mathrm T}G\boldsymbol{y}.$$

    若新基满足 $(\boldsymbol{\eta}_1,\dots,\boldsymbol{\eta}_n)=(\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n)P$，则新矩阵为 $G'=P^{\mathrm T}GP$；称 $G$ 与 $G'$ **合同**。合同保持秩，故 $\operatorname{rank}G$ 与基无关，称为 $\beta$ 的**秩**。

!!! abstract "定理 1.1（基变换下的合同变换）"
    若 $\beta$ 在旧基下的矩阵为 $G$，新基由过渡矩阵 $P$ 给出，则 $\beta$ 在新基下的矩阵是 $P^{\mathrm T}GP$。

??? note "证明"
    **要证**：$\beta(\boldsymbol{\eta}_i,\boldsymbol{\eta}_j)=(P^{\mathrm T}GP)_{ij}$。

    **已知**：$\boldsymbol{\eta}_k=\sum_{l=1}^n p_{lk}\boldsymbol{\varepsilon}_l$；$\beta$ 双线性；$G=(\beta(\boldsymbol{\varepsilon}_k,\boldsymbol{\varepsilon}_l))$。

    **第一步**：由双线性性，$\beta(\boldsymbol{\eta}_i,\boldsymbol{\eta}_j)=\beta\big(\sum_k p_{ki}\boldsymbol{\varepsilon}_k,\sum_l p_{lj}\boldsymbol{\varepsilon}_l\big)=\sum_{k,l}p_{ki}p_{lj}\beta(\boldsymbol{\varepsilon}_k,\boldsymbol{\varepsilon}_l)$。

    **第二步**：右端等于 $\sum_{k,l}p_{ki}g_{kl}p_{lj}$，这正是 $(P^{\mathrm T}GP)_{ij}$。

    **结论**：换基后矩阵变为 $P^{\mathrm T}GP$。$\square$

!!! abstract "定义 1.3（正交、根基与非退化）"
    若 $\beta(\boldsymbol{x},\boldsymbol{y})=0$，称 $\boldsymbol{x}$ **左正交**于 $\boldsymbol{y}$（等价地 $\boldsymbol{y}$ 右正交于 $\boldsymbol{x}$）；若 $\beta$ 对称或斜对称，两者一致，简称为正交。集合

    $$V^{\perp_L}=\{\boldsymbol{x}\in V:\beta(\boldsymbol{x},\boldsymbol{y})=0\ \forall\boldsymbol{y}\in V\},\qquad V^{\perp_R}=\{\boldsymbol{y}\in V:\beta(\boldsymbol{x},\boldsymbol{y})=0\ \forall\boldsymbol{x}\in V\}$$

    分别称为**左根基**与**右根基**。若两者都为零，称 $\beta$ **非退化**；否则称退化。对子空间 $W\le V$，类似地定义 $W^{\perp_L}$ 与 $W^{\perp_R}$。

$\beta$ 非退化当且仅当 $\operatorname{rank}\beta=n$，即任一基下的矩阵 $G$ 可逆；$\dim V^{\perp_L}=\dim V^{\perp_R}=n-\operatorname{rank}\beta$。对非退化 $\beta$，$\dim W^{\perp_L}=\dim W^{\perp_R}=n-\dim W$；若 $\beta$ 对称或斜对称，则左右正交子空间相等，记作 $W^\perp$，且 $(W^\perp)^\perp=W$。

!!! abstract "定义 1.4（对称与斜对称）"
    若 $\beta(\boldsymbol{y},\boldsymbol{x})=\beta(\boldsymbol{x},\boldsymbol{y})$，称 $\beta$ **对称**；若 $\beta(\boldsymbol{y},\boldsymbol{x})=-\beta(\boldsymbol{x},\boldsymbol{y})$，称 $\beta$ **斜对称**（反对称）；若 $\beta(\boldsymbol{x},\boldsymbol{x})=0$ 对一切 $\boldsymbol{x}$ 成立，称 $\beta$ **交替**。当 $\operatorname{char}\mathbb{F}\ne2$ 时，斜对称与交替等价，且每个双线性型唯一分解为

    $$\beta=\beta_s+\beta_a,\qquad \beta_s(\boldsymbol{x},\boldsymbol{y})=\frac{\beta(\boldsymbol{x},\boldsymbol{y})+\beta(\boldsymbol{y},\boldsymbol{x})}{2},\quad \beta_a(\boldsymbol{x},\boldsymbol{y})=\frac{\beta(\boldsymbol{x},\boldsymbol{y})-\beta(\boldsymbol{y},\boldsymbol{x})}{2}.$$

## 2. 对称双线性函数与二次型

对称双线性型由对称矩阵表示，二次型 $q(\boldsymbol{v})=\beta(\boldsymbol{v},\boldsymbol{v})$ 把它的对角信息压缩成一个函数。特征不等于 $2$ 时二次型与对称双线性型一一对应；分类的结果是对角标准形，其惯性指数完全决定实对称型。

!!! abstract "定义 2.1（对称型与二次型）"
    若 $\beta$ 对称，则它在任意基下的矩阵满足 $G^{\mathrm T}=G$，称为对称矩阵。函数 $q(\boldsymbol{v})=\beta(\boldsymbol{v},\boldsymbol{v})$ 称为 $\beta$ 的**二次型**。若 $\operatorname{char}\mathbb{F}\ne2$，则

    $$\beta_q(\boldsymbol{u},\boldsymbol{v})=\frac12\big(q(\boldsymbol{u}+\boldsymbol{v})-q(\boldsymbol{u})-q(\boldsymbol{v})\big)$$

    给出由二次型到对称型、由对称型到二次型的互逆对应。

!!! abstract "定理 2.1（对称型的标准形与惯性）"
    设 $\operatorname{char}\mathbb{F}\ne2$。对称双线性型总能在某组基下写成对角矩阵。若 $\mathbb{F}=\mathbb{R}$，存在基使

    $$G=\operatorname{diag}(I_p,-I_q,0_{n-p-q}),$$

    其中正、负惯性指数 $p,q$ 与基的选取无关；若 $\mathbb{F}=\mathbb{C}$，可化成 $\operatorname{diag}(I_r,0_{n-r})$，其中 $r=\operatorname{rank}\beta$。

??? note "证明"
    **要证**：对称型在某组基下的矩阵为对角形；实数域时可化为 $\operatorname{diag}(I_p,-I_q,0)$，复数域时可化为 $\operatorname{diag}(I_r,0)$，且 $p,q,r$ 与基无关。

    **已知**：$\operatorname{char}\mathbb{F}\ne2$，$\beta$ 对称；有限维空间中的线性无关组可扩充为基；正交补 $\boldsymbol{v}^\perp=\{\boldsymbol{x}:\beta(\boldsymbol{x},\boldsymbol{v})=0\}$。

    **第一步（有非零对角元时）**：若存在 $\boldsymbol{v}$ 使 $\beta(\boldsymbol{v},\boldsymbol{v})\ne0$，则任一 $\boldsymbol{x}$ 可写成 $\boldsymbol{x}-\frac{\beta(\boldsymbol{x},\boldsymbol{v})}{\beta(\boldsymbol{v},\boldsymbol{v})}\boldsymbol{v}$ 与 $\boldsymbol{v}$ 的倍数之和，故 $V=\operatorname{span}(\boldsymbol{v})\oplus\boldsymbol{v}^\perp$。在 $\boldsymbol{v}^\perp$ 上对维数归纳，拼上 $\boldsymbol{v}$ 即得对角形。

    **第二步（所有对角值为零时）**：若 $\beta(\boldsymbol{y},\boldsymbol{y})=0$ 对一切 $\boldsymbol{y}$ 成立且 $\beta\ne0$，取 $\beta(\boldsymbol{u},\boldsymbol{v})\ne0$，则 $\beta(\boldsymbol{u}+\boldsymbol{v},\boldsymbol{u}+\boldsymbol{v})=2\beta(\boldsymbol{u},\boldsymbol{v})\ne0$，回到第一步。

    **第三步（化到标准形）**：把非零对角元按绝对值开方缩放成 $\pm1$（复数域中缩放到 $1$），再把正、负、零项集中排列即得所述对角形；惯性指数的唯一性论证与定理 5.1 证明的第三步相同。

    **结论**：对称型可对角化，并在实数域与复数域分别化为 $\operatorname{diag}(I_p,-I_q,0)$ 与 $\operatorname{diag}(I_r,0)$。$\square$

在这组基下 $q(\boldsymbol{x})=x_1^2+\dots+x_p^2-x_{p+1}^2-\dots-x_{p+q}^2$，且 $\beta$ 正定当且仅当 $q(\boldsymbol{v})>0$（$\boldsymbol{v}\ne0$），当且仅当 $p=n$，也等价于 $G$ 的所有顺序主子式为正。二次型与正定性的系统讨论见[二次型、合同变换与惯性定理](quadratic-forms-inertia.md)与[凸函数](../../opt/convex-functions.md)；张量积观点见[张量积与双线性型](roman-tensor.md)。

## 3. 非退化双线性型与对偶同构

非退化性使每个向量通过 $\beta$ 定义一个线性泛函，而且这个对应是同构：$V$ 与 $V^*$ 之间没有自然同构，但一组非退化双线性型给出一个。于是双线性型把线性映射的伴随、等距与矩阵方程联系起来。

!!! abstract "定义 3.1（由 $\beta$ 诱导的映射）"
    定义 $L_\beta:V\to V^*$ 与 $R_\beta:V\to V^*$ 为

    $$L_\beta(\boldsymbol{x})(\boldsymbol{y})=\beta(\boldsymbol{x},\boldsymbol{y}),\qquad R_\beta(\boldsymbol{y})(\boldsymbol{x})=\beta(\boldsymbol{x},\boldsymbol{y}).$$

    两者都是线性映射，$\operatorname{Ker}L_\beta=V^{\perp_L}$，$\operatorname{Ker}R_\beta=V^{\perp_R}$。

!!! abstract "定理 3.1（非退化与对偶同构）"
    设 $\dim V=n<\infty$。则 $\beta$ 非退化当且仅当 $L_\beta$ 与 $R_\beta$ 都是同构；也当且仅当 $\beta$ 在任意基下的矩阵 $G$ 可逆。

??? note "证明"
    **要证**：$\beta$ 非退化 $\iff$ $L_\beta,R_\beta$ 是同构 $\iff$ $G$ 可逆。

    **已知**：$\operatorname{Ker}L_\beta=V^{\perp_L}$、$\operatorname{Ker}R_\beta=V^{\perp_R}$；$\dim V^*=\dim V=n$；等维空间上的线性映射单射等价于同构。

    **第一步**：$L_\beta$ 是同构当且仅当它单射，当且仅当 $V^{\perp_L}=0$；对 $R_\beta$ 同理，故 $\beta$ 非退化等价于两者都是同构。

    **第二步**：$L_\beta(\boldsymbol{x})(\boldsymbol{y})=\boldsymbol{x}^{\mathrm T}G\boldsymbol{y}$，故 $L_\beta$ 在对偶基下的矩阵是 $G^{\mathrm T}$；它可逆当且仅当 $G$ 可逆。

    **结论**：三个条件等价。$\square$

若 $\mathcal{A}:V\to W$ 线性，$\beta_V,\beta_W$ 分别是两空间上的非退化双线性型，且 $\mathcal{A}^*\in L(W,V)$ 满足

$$\beta_W(\mathcal{A}\boldsymbol{x},\boldsymbol{y})=\beta_V(\boldsymbol{x},\mathcal{A}^*\boldsymbol{y}),$$

则称 $\mathcal{A}^*$ 为 $\mathcal{A}$ 关于这两个型的**伴随**；非退化保证它存在且唯一。若在基下 $\beta_V,\beta_W$ 的矩阵为 $G_V,G_W$，$\mathcal{A}$ 的矩阵为 $A$，则 $\mathcal{A}^*$ 的矩阵为 $G_V^{-1}A^{\mathrm T}G_W$。这推广了内积空间的伴随；对称正定的特例见[张量积与双线性型](roman-tensor.md)与[内积空间与谱定理](axler-inner-product.md)。若 $\mathcal{A}$ 保持型，即 $\beta_W(\mathcal{A}\boldsymbol{x},\mathcal{A}\boldsymbol{y})=\beta_V(\boldsymbol{x},\boldsymbol{y})$，则称 $\mathcal{A}$ 为**等距同构**，等价于 $A^{\mathrm T}G_WA=G_V$。

## 4. 斜对称双线性函数与辛基

交替型满足 $\beta(\boldsymbol{x},\boldsymbol{x})=0$；在特征不等于 $2$ 时这正是斜对称型，且矩阵 $G$ 满足 $G^{\mathrm T}=-G$。这样的型没有对角项，只能以 $2\times2$ 的「面积块」成对出现；因此秩必为偶数，而非退化交替型只存在于偶数维空间上，这正是辛几何的起点。

!!! abstract "定义 4.1（斜对称型）"
    若 $\beta(\boldsymbol{x},\boldsymbol{x})=0$ 对一切 $\boldsymbol{x}\in V$ 成立，则称 $\beta$ 为**斜对称**或**交替**的。对 $\operatorname{char}\mathbb{F}\ne2$，这等价于 $\beta(\boldsymbol{x},\boldsymbol{y})=-\beta(\boldsymbol{y},\boldsymbol{x})$；矩阵 $G$ 满足 $G^{\mathrm T}=-G$ 且对角元为零。在特征 $2$ 时二者不等价，此时以 $\beta(\boldsymbol{x},\boldsymbol{x})=0$ 作为定义。

!!! abstract "定理 4.1（斜对称型的标准形）"
    设 $\operatorname{char}\mathbb{F}\ne2$，$\beta$ 是 $V$ 上斜对称双线性型。则存在基使

    $$G=\operatorname{diag}(J,\dots,J,0,\dots,0),\qquad J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},$$

    其中 $J$ 出现 $s$ 次、$0$ 出现 $n-2s$ 个，且 $2s=\operatorname{rank}\beta$。特别地，$\operatorname{rank}\beta$ 必为偶数；非退化时 $\dim V=2s$ 为偶数。

??? note "证明"
    **要证**：存在基使矩阵化为 $s$ 个 $J$ 块与 $n-2s$ 个零块，且秩为 $2s$。

    **已知**：$\beta$ 斜对称，故 $\beta(\boldsymbol{u},\boldsymbol{u})=0$；若 $\beta\ne0$，取 $\boldsymbol{x},\boldsymbol{y}$ 使 $b=\beta(\boldsymbol{x},\boldsymbol{y})\ne0$。

    **第一步（标准二维块）**：令 $\boldsymbol{e}_1=\boldsymbol{x}$、$\boldsymbol{e}_2=b^{-1}\boldsymbol{y}$，则 $\beta(\boldsymbol{e}_1,\boldsymbol{e}_1)=\beta(\boldsymbol{e}_2,\boldsymbol{e}_2)=0$、$\beta(\boldsymbol{e}_1,\boldsymbol{e}_2)=1$。令 $W=\operatorname{span}(\boldsymbol{e}_1,\boldsymbol{e}_2)$，则 $\beta|_W$ 的矩阵为 $J$，可逆。

    **第二步（正交分解）**：对任意 $\boldsymbol{v}\in V$，令 $\boldsymbol{w}=-\beta(\boldsymbol{e}_2,\boldsymbol{v})\boldsymbol{e}_1+\beta(\boldsymbol{e}_1,\boldsymbol{v})\boldsymbol{e}_2\in W$，则 $\beta(\boldsymbol{e}_i,\boldsymbol{v}-\boldsymbol{w})=0$（$i=1,2$），故 $\boldsymbol{v}-\boldsymbol{w}\in W^\perp$。于是 $V=W\oplus W^\perp$。

    **第三步（归纳）**：$\dim W^\perp=n-2$，$\beta|_{W^\perp}$ 仍是斜对称型；对它用归纳假设得 $s-1$ 个 $J$ 块与零块，拼上 $W$ 的基便得标准形，且 $\operatorname{rank}\beta=2s$。

    **结论**：标准形如定理所述，秩为 $2s$。$\square$

!!! abstract "定义 4.2（辛空间与辛基）"
    非退化斜对称型 $\omega$ 称为**辛内积**，$(V,\omega)$ 称为**辛空间**；由定理 4.1，$\dim V=2n$。基 $\boldsymbol{\alpha}_1,\dots,\boldsymbol{\alpha}_n,\boldsymbol{\beta}_1,\dots,\boldsymbol{\beta}_n$ 若满足

    $$\omega(\boldsymbol{\alpha}_i,\boldsymbol{\alpha}_j)=\omega(\boldsymbol{\beta}_i,\boldsymbol{\beta}_j)=0,\qquad \omega(\boldsymbol{\alpha}_i,\boldsymbol{\beta}_j)=\delta_{ij},$$

    则称为**辛基**；在辛基下矩阵为 $J_0=\begin{pmatrix}0&I_n\\-I_n&0\end{pmatrix}$。满足 $\omega(\mathcal{A}\boldsymbol{x},\mathcal{A}\boldsymbol{y})=\omega(\boldsymbol{x},\boldsymbol{y})$ 的线性同构称为**辛变换**，其矩阵满足 $A^{\mathrm T}J_0A=J_0$，且 $\det A=1$。

在特征不等于 $2$ 时，两个斜对称矩阵合同当且仅当它们的秩相同，故秩是斜对称矩阵在合同下的全系不变量。辛基之间的过渡矩阵正是辛矩阵，它给出保持辛内积的基变换。

## 5. 共轭双线性函数与 Hermite 型

复空间上内积对第二变量共轭，这一半线性推广就是共轭双线性函数。若它还是共轭对称的（Hermite 条件），就得到 Hermite 型；规范形与实对称型一样由 $+1$、$-1$、$0$ 的个数决定，而正定条件正是复内积的公理。

!!! abstract "定义 5.1（共轭双线性函数）"
    设 $V$ 是 $\mathbb{C}$ 上的有限维向量空间。映射 $f:V\times V\to\mathbb{C}$ 若对第一变量线性、对第二变量共轭线性，即

    $$f(\lambda\boldsymbol{x}+\mu\boldsymbol{x}',\boldsymbol{y})=\lambda f(\boldsymbol{x},\boldsymbol{y})+\mu f(\boldsymbol{x}',\boldsymbol{y}),\qquad f(\boldsymbol{x},\lambda\boldsymbol{y}+\mu\boldsymbol{y}')=\bar\lambda f(\boldsymbol{x},\boldsymbol{y})+\bar\mu f(\boldsymbol{x},\boldsymbol{y}'),$$

    则称为**共轭双线性函数**；若还满足 $\overline{f(\boldsymbol{y},\boldsymbol{x})}=f(\boldsymbol{x},\boldsymbol{y})$，则称为 **Hermite 的**。

!!! abstract "定义 5.2（矩阵与 Hermite 矩阵）"
    在基 $\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n$ 下令 $G=(f(\boldsymbol{\varepsilon}_i,\boldsymbol{\varepsilon}_j))$。若 $\boldsymbol{x},\boldsymbol{y}$ 是坐标列向量，则

    $$f(\boldsymbol{x},\boldsymbol{y})=\boldsymbol{x}^{\mathrm T}G\bar{\boldsymbol{y}}.$$

    $f$ 为 Hermite 的当且仅当 $G^*=G$（$G^*=\bar G^{\mathrm T}$ 为共轭转置），此时称 $G$ 为 **Hermite 矩阵**。若新基由过渡矩阵 $P$ 给出，则新矩阵为 $P^{\mathrm T}G\bar P$；若存在可逆 $P$ 使 $B=P^{\mathrm T}A\bar P$，称 $A$ 与 $B$ **复相合**（等价于常见的 $B=P^*AP$，只需把 $P$ 换成 $\bar P$）。

!!! abstract "定义 5.3（Hermite 型）"
    Hermite 双线性函数 $f$ 的函数 $H(\boldsymbol{v})=f(\boldsymbol{v},\boldsymbol{v})$ 称为 **Hermite 型**。因 $G^*=G$，$H(\boldsymbol{v})$ 恒为实数。若 $H(\boldsymbol{v})>0$ 对一切 $\boldsymbol{v}\ne0$ 成立，称 $f$（及 $H$）**正定**。

!!! abstract "定理 5.1（Hermite 型的规范形）"
    存在 $V$ 的基使 Hermite 型 $f$ 的矩阵为

    $$G=\operatorname{diag}(I_p,-I_q,0_{n-p-q}),$$

    其中 $p,q$（正、负惯性指数）与基的选择无关；$f$ 正定当且仅当 $p=n$。两个 Hermite 矩阵复相合当且仅当有相同的秩与符号差 $p-q$。

??? note "证明"
    **要证**：存在基使 $G$ 为 $\operatorname{diag}(I_p,-I_q,0)$；正定等价于 $p=n$；$p,q$ 唯一。

    **已知**：$f$ 对第一变量线性、对第二变量共轭线性，且 $\overline{f(\boldsymbol{y},\boldsymbol{x})}=f(\boldsymbol{x},\boldsymbol{y})$；$H(\boldsymbol{x})=f(\boldsymbol{x},\boldsymbol{x})\in\mathbb{R}$。

    **第一步（找非零对角元）**：若 $H(\boldsymbol{x})=0$ 对一切 $\boldsymbol{x}$ 成立，则由极化恒等式得 $f=0$，标准形为零矩阵。否则存在 $\boldsymbol{v}$ 使 $H(\boldsymbol{v})\ne0$；用正实数缩放可使 $\varepsilon=\operatorname{sgn}H(\boldsymbol{v})$ 满足 $H(\boldsymbol{e}_1)=\varepsilon\in\{\pm1\}$，其中 $\boldsymbol{e}_1$ 是 $\boldsymbol{v}$ 的倍数。

    **第二步（正交分解与归纳）**：令 $W=\{\boldsymbol{z}:f(\boldsymbol{z},\boldsymbol{e}_1)=0\}$。任一 $\boldsymbol{x}$ 可写成 $\boldsymbol{x}-f(\boldsymbol{x},\boldsymbol{e}_1)\varepsilon^{-1}\boldsymbol{e}_1$ 与 $\boldsymbol{e}_1$ 的倍数之和，且第一项属于 $W$，故 $V=\operatorname{span}(\boldsymbol{e}_1)\oplus W$。$f|_W$ 仍为 Hermite 型；对 $W$ 用归纳假设，拼上 $\boldsymbol{e}_1$ 得对角形，再把正、负、零项分别排列为 $I_p,-I_q,0$。

    **第三步（惯性指数唯一）**：在标准形下记 $V^+$ 为前 $p$ 个正向量张成的子空间、$V^-\oplus V^0$ 为其余部分。$f$ 在 $V^+$ 上正定，在 $V^-\oplus V^0$ 上半负定；正定子空间与半负定子空间只能交于零。若另一标准形的正指数为 $p'$，则 $p'+(n-p)\le n$，故 $p'\le p$；交换两者得 $p'=p$，同法得 $q'=q$。

    **结论**：规范形如定理所述，且 $p,q$ 唯一。$\square$

$f$ 正定当且仅当 $G$ 是正定 Hermite 矩阵，等价于 $G$ 的特征值全为正（或所有顺序主子式为正）。在规范形下，$H(\boldsymbol{x})=|x_1|^2+\dots+|x_p|^2-|x_{p+1}|^2-\dots-|x_{p+q}|^2$。

## 6. 与实内积空间的联系

把共轭去掉，Hermite 条件退化为对称性，共轭双线性函数退化为对称双线性函数；因此实内积空间正是正定对称双线性型的空间，复内积空间正是正定 Hermite 型的空间。另一方面，Hermite 型由它的二次型通过极化恒等式还原，这使 Hermite 型、实二次型与实对称矩阵的惯性理论并排。

!!! abstract "定理 6.1（内积与正定型）"
    设 $V$ 是 $\mathbb{R}$ 或 $\mathbb{C}$ 上的有限维向量空间。$V$ 上的内积恰好是正定对称双线性型（实情形）或正定 Hermite 型（复情形）。若 $h$ 是复空间上的 Hermite 型，则把 $V$ 视为实向量空间时，$\operatorname{Re}h$ 是实对称双线性型，$\operatorname{Im}h$ 是实斜对称双线性型，且 $h(\boldsymbol{v},\boldsymbol{v})=\operatorname{Re}h(\boldsymbol{v},\boldsymbol{v})$、$\operatorname{Im}h(\boldsymbol{v},\boldsymbol{v})=0$。$h$ 由二次型 $q(\boldsymbol{v})=h(\boldsymbol{v},\boldsymbol{v})$ 通过极化恒等式唯一确定：

$$h(\boldsymbol{x},\boldsymbol{y})=\frac12\Big(q(\boldsymbol{x}+\boldsymbol{y})-q(\boldsymbol{x})-q(\boldsymbol{y})+i\big(q(\boldsymbol{x}+i\boldsymbol{y})-q(\boldsymbol{x})-q(\boldsymbol{y})\big)\Big).$$

当底域为 $\mathbb{R}$ 时，共轭就是恒等映射，上式退化为实对称双线性型的极化恒等式

$$\beta(\boldsymbol{x},\boldsymbol{y})=\frac12\big(q(\boldsymbol{x}+\boldsymbol{y})-q(\boldsymbol{x})-q(\boldsymbol{y})\big).$$

因此 $\mathbb{C}$ 上的正定 Hermite 型满足内积的公理（正性、共轭对称、第一变量线性、第二变量共轭线性），反之每个复内积都是正定 Hermite 型；正定对称双线性型则是实内积。惯性指数给出内积空间中「正、负方向」的计数，正定情形在[欧氏空间与酉空间](euclidean-unitary-space.md)与[内积空间与谱定理](axler-inner-product.md)中展开为 Gram–Schmidt 正交化、Hermite 型、伴随与谱定理；实对称型的正定性判别见[二次型、合同变换与惯性定理](quadratic-forms-inertia.md)。

## 例题

!!! example "例 1.1（矩阵、合同与对称—斜对称分解）"
    设 $V=\mathbb{R}^2$，双线性型 $\beta$ 在标准基下的矩阵为 $A=\begin{pmatrix}1&2\\0&3\end{pmatrix}$。求 $\beta$ 的对称部与斜对称部；取 $P=\begin{pmatrix}1&1\\0&1\end{pmatrix}$，求 $\beta$ 在新基下的矩阵。

??? note "解答"
    $\beta_s$ 的矩阵为 $\frac12(A+A^{\mathrm T})=\begin{pmatrix}1&1\\1&3\end{pmatrix}$，$\beta_a$ 的矩阵为 $\frac12(A-A^{\mathrm T})=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$。新基 $\boldsymbol{\eta}_1=\boldsymbol{\varepsilon}_1$、$\boldsymbol{\eta}_2=\boldsymbol{\varepsilon}_1+\boldsymbol{\varepsilon}_2$，直接代入得

    $$P^{\mathrm T}AP=\begin{pmatrix}1&0\\1&1\end{pmatrix}\begin{pmatrix}1&3\\0&3\end{pmatrix}=\begin{pmatrix}1&3\\1&6\end{pmatrix}.$$

    其行列式为 $6-3=3\ne0$，故 $\beta$ 非退化，秩为 $2$。$\square$

!!! example "例 2.2（斜对称型的秩与辛基）"
    设 $V=\mathbb{R}^4$，$\beta$ 在标准基下的矩阵为

    $$G=\operatorname{diag}(J,2J),\qquad J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.$$

    求 $\operatorname{rank}\beta$，并给出一组辛基。

??? note "解答"
    对角块均可逆，故 $\operatorname{rank}\beta=4=2s$，$s=2$。取 $\boldsymbol{\alpha}_1=\boldsymbol{e}_1$、$\boldsymbol{\beta}_1=\boldsymbol{e}_2$、$\boldsymbol{\alpha}_2=\boldsymbol{e}_3$、$\boldsymbol{\beta}_2=\frac12\boldsymbol{e}_4$。则 $\beta(\boldsymbol{\alpha}_1,\boldsymbol{\beta}_1)=1$、$\beta(\boldsymbol{\alpha}_2,\boldsymbol{\beta}_2)=2\cdot\frac12=1$，其余基向量对的内积均为零，故这是一组辛基；在这组基下矩阵为 $\operatorname{diag}(J,J)$。$\square$

!!! example "例 2.3（Hermite 型的正定性）"
    设 $h$ 是 $\mathbb{C}^2$ 上的 Hermite 型，在标准基下的矩阵为 $H=\begin{pmatrix}2&1-i\\1+i&2\end{pmatrix}$。求惯性指数并判断是否正定。

??? note "解答"
    $H^*=H$。顺序主子式为 $2>0$ 与 $\det H=4-|1-i|^2=4-2=2>0$，故 $H$ 正定，惯性指数为 $(2,0)$，规范形为 $\operatorname{diag}(1,1)$。也可直接算出特征值 $2\pm\sqrt2$，都为正。$\square$

## 习题

1. 设 $\beta$ 是 $\mathbb{R}^2$ 上的对称双线性型，在标准基下的矩阵为 $G=\begin{pmatrix}1&2\\2&1\end{pmatrix}$。求一组关于 $\beta$ 的正交基、正负惯性指数与对角标准形。
2. 设 $\beta$ 是 $n$ 维空间 $V$ 上的非退化双线性型，$W\le V$。证明 $\dim W^{\perp_L}=\dim W^{\perp_R}=n-\dim W$。
3. 设 $h$ 是 $\mathbb{C}^2$ 上的 Hermite 型，在标准基下的矩阵为 $H=\begin{pmatrix}1&i\\-i&2\end{pmatrix}$。判断 $h$ 是否正定，并求正、负惯性指数。

??? note "习题答案"
    **1.** 取 $\boldsymbol{u}_1=(1,1)^{\mathrm T}$、$\boldsymbol{u}_2=(1,-1)^{\mathrm T}$。由 $G\boldsymbol{u}_2=(-1,1)^{\mathrm T}$ 得 $\boldsymbol{u}_1^{\mathrm T}G\boldsymbol{u}_2=0$，故正交。又 $\beta(\boldsymbol{u}_1,\boldsymbol{u}_1)=6$、$\beta(\boldsymbol{u}_2,\boldsymbol{u}_2)=-2$，缩放后 $\operatorname{diag}(1,-1)$，惯性指数为 $(1,1)$。

    **2.** 令 $W^0=\{f\in V^*:f(\boldsymbol{w})=0\ \forall\boldsymbol{w}\in W\}$ 为零化子。由定义 1.3，$W^{\perp_L}=\{\boldsymbol{x}\in V:L_\beta(\boldsymbol{x})\in W^0\}$；因 $L_\beta$ 是同构且 $\dim W^0=n-\dim W$，故 $\dim W^{\perp_L}=n-\dim W$。对 $R_\beta$ 同理得 $W^{\perp_R}$。

    **3.** 顺序主子式为 $1>0$ 与 $\det H=2-|i|^2=1>0$，故 $h$ 正定；正、负惯性指数为 $(2,0)$。

## 相关页面

- 先修：[向量空间与基](axler-vector-spaces.md)
- 先修：[线性变换、基变换与对偶空间](linear-transformations-matrix.md)
- 先修：[张量积与双线性型](roman-tensor.md)
- 先修：[多线性形式、交错形式与置换](axler-determinant-multilinear.md)
- 后续：[欧氏空间与酉空间](euclidean-unitary-space.md)
- 后续：[内积空间与谱定理](axler-inner-product.md)
- 后续：[二次型、合同变换与惯性定理](quadratic-forms-inertia.md)
- 相关：[凸函数](../../opt/convex-functions.md)
