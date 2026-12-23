# 双线性函数、辛形式与 Hermite 型

设 $V$ 是域 $F$ 上的有限维向量空间，双线性函数把一对向量送到 $F$；选定一组基后，它由一个方阵完全决定，换基时该方阵按合同变化。本页以矩阵语言处理一般（不必对称）的双线性函数及其复推广：先建立合同与对偶同构，再分类斜对称型（辛基）与复空间上的 Hermite 型；对称型与二次型的惯性理论见[二次型、合同变换与惯性定理](quadratic-forms-inertia.md)。

!!! tip "前置与后续"
    前置：[向量空间与基](axler-vector-spaces.md)（基与维数）、[线性变换、基变换与对偶空间](linear-transformations-matrix.md)（过渡矩阵与对偶空间）。后续：[欧氏空间与酉空间](euclidean-unitary-space.md)与[内积空间与谱定理](axler-inner-product.md)讨论正定情形下的正交化、伴随与谱定理。

## 1. 双线性函数与矩阵

双线性函数对两个变量分别线性。固定一组基后它由 $n^2$ 个数决定；换基时这些数按合同变化，合同是分类双线性型的一般等价关系。

!!! abstract "定义 1.1（双线性函数）"
    设 $V$ 是域 $F$ 上的有限维向量空间。映射 $\beta:V\times V\to F$ 称为**双线性函数**（bilinear form），若对一切 $\boldsymbol{x},\boldsymbol{x}',\boldsymbol{y},\boldsymbol{y}'\in V$ 与 $\lambda,\mu\in F$ 有

    $$\beta(\lambda\boldsymbol{x}+\mu\boldsymbol{x}',\boldsymbol{y})=\lambda\beta(\boldsymbol{x},\boldsymbol{y})+\mu\beta(\boldsymbol{x}',\boldsymbol{y}),\qquad \beta(\boldsymbol{x},\lambda\boldsymbol{y}+\mu\boldsymbol{y}')=\lambda\beta(\boldsymbol{x},\boldsymbol{y})+\mu\beta(\boldsymbol{x},\boldsymbol{y}').$$

实内积空间的内积、矩阵空间上的 $\operatorname{tr}(\boldsymbol{X}^{\mathrm T}\boldsymbol{A}\boldsymbol{Y})$，以及 $\beta(\boldsymbol{x},\boldsymbol{y})=f(\boldsymbol{x})g(\boldsymbol{y})$（$f,g$ 为线性泛函）都是双线性函数；固定基后，$V$ 上双线性函数的全体是 $n^2$ 维线性空间。

!!! abstract "定义 1.2（矩阵与合同）"
    设 $\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n$ 是 $V$ 的基，$\boldsymbol{G}=(\beta(\boldsymbol{\varepsilon}_i,\boldsymbol{\varepsilon}_j))$ 称为 $\beta$ 在这组基下的**矩阵**（matrix）。若 $\boldsymbol{x},\boldsymbol{y}$ 分别是向量 $\boldsymbol{u},\boldsymbol{v}$ 的坐标列向量，则

    $$\beta(\boldsymbol{u},\boldsymbol{v})=\boldsymbol{x}^{\mathrm T}\boldsymbol{G}\boldsymbol{y}.$$

    同阶矩阵 $\boldsymbol{G},\boldsymbol{H}$ 若满足 $\boldsymbol{H}=\boldsymbol{P}^{\mathrm T}\boldsymbol{G}\boldsymbol{P}$（$\boldsymbol{P}$ 可逆），则称 $\boldsymbol{G}$ 与 $\boldsymbol{H}$ **合同**（congruence）。

!!! abstract "定理 1.1（基变换下的合同变换）"
    设 $\beta$ 在基 $(\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n)$ 下的矩阵为 $\boldsymbol{G}$，新基由 $(\boldsymbol{\eta}_1,\dots,\boldsymbol{\eta}_n)=(\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n)\boldsymbol{P}$ 给出，其中 $\boldsymbol{P}$ 可逆。则 $\beta$ 在新基下的矩阵为 $\boldsymbol{P}^{\mathrm T}\boldsymbol{G}\boldsymbol{P}$；特别地，合同矩阵有相同的秩，故 $\operatorname{rank}\boldsymbol{G}$ 与基无关，称为 $\beta$ 的**秩**（rank）。

??? note "证明"
    **要证**：$\beta(\boldsymbol{\eta}_i,\boldsymbol{\eta}_j)=(\boldsymbol{P}^{\mathrm T}\boldsymbol{G}\boldsymbol{P})_{ij}$，且合同矩阵的秩相同。

    **已知**：$\boldsymbol{\eta}_k=\sum_{l}p_{lk}\boldsymbol{\varepsilon}_l$，其中 $p_{lk}$ 是 $\boldsymbol{P}$ 的第 $(l,k)$ 元；$\beta$ 双线性；$g_{kl}=\beta(\boldsymbol{\varepsilon}_k,\boldsymbol{\varepsilon}_l)$。

    **第一步（代入双线性性）**：$\beta(\boldsymbol{\eta}_i,\boldsymbol{\eta}_j)=\beta\big(\sum_k p_{ki}\boldsymbol{\varepsilon}_k,\sum_l p_{lj}\boldsymbol{\varepsilon}_l\big)=\sum_{k,l}p_{ki}p_{lj}g_{kl}$。

    **第二步（识别矩阵元）**：右端为 $\sum_{k,l}p_{ki}g_{kl}p_{lj}=(\boldsymbol{P}^{\mathrm T}\boldsymbol{G}\boldsymbol{P})_{ij}$；因 $\boldsymbol{P}$ 可逆，$\operatorname{rank}(\boldsymbol{P}^{\mathrm T}\boldsymbol{G}\boldsymbol{P})=\operatorname{rank}\boldsymbol{G}$。

    **结论**：新矩阵为 $\boldsymbol{P}^{\mathrm T}\boldsymbol{G}\boldsymbol{P}$，秩与基无关。$\square$

!!! abstract "定义 1.3（对称、斜对称与交替）"
    对一切 $\boldsymbol{x},\boldsymbol{y}\in V$，若 $\beta(\boldsymbol{y},\boldsymbol{x})=\beta(\boldsymbol{x},\boldsymbol{y})$，称 $\beta$ **对称**（symmetric）；若 $\beta(\boldsymbol{y},\boldsymbol{x})=-\beta(\boldsymbol{x},\boldsymbol{y})$，称**斜对称**（skew-symmetric）；若 $\beta(\boldsymbol{x},\boldsymbol{x})=0$，称**交替**（alternating）。

!!! abstract "命题 1.1（交替性与对称—斜对称分解）"
    设 $\operatorname{char}F\ne2$。则 $\beta$ 交替当且仅当它斜对称；并且 $\beta$ 唯一地写成 $\beta=\beta_s+\beta_a$，其中 $\beta_s$ 对称、$\beta_a$ 斜对称，且

    $$\beta_s(\boldsymbol{x},\boldsymbol{y})=\frac{\beta(\boldsymbol{x},\boldsymbol{y})+\beta(\boldsymbol{y},\boldsymbol{x})}{2},\qquad \beta_a(\boldsymbol{x},\boldsymbol{y})=\frac{\beta(\boldsymbol{x},\boldsymbol{y})-\beta(\boldsymbol{y},\boldsymbol{x})}{2}.$$

??? note "证明"
    **要证**：交替等价于斜对称；上述分解存在且唯一。

    **已知**：$\operatorname{char}F\ne2$，故 $2\ne0$；$\beta$ 双线性。

    **第一步（交替 $\Rightarrow$ 斜对称）**：对任意 $\boldsymbol{x},\boldsymbol{y}$，$0=\beta(\boldsymbol{x}+\boldsymbol{y},\boldsymbol{x}+\boldsymbol{y})=\beta(\boldsymbol{x},\boldsymbol{y})+\beta(\boldsymbol{y},\boldsymbol{x})$，故 $\beta(\boldsymbol{y},\boldsymbol{x})=-\beta(\boldsymbol{x},\boldsymbol{y})$。

    **第二步（斜对称 $\Rightarrow$ 交替）**：取 $\boldsymbol{y}=\boldsymbol{x}$ 得 $\beta(\boldsymbol{x},\boldsymbol{x})=-\beta(\boldsymbol{x},\boldsymbol{x})$，即 $2\beta(\boldsymbol{x},\boldsymbol{x})=0$，故 $\beta(\boldsymbol{x},\boldsymbol{x})=0$。

    **第三步（分解与唯一性）**：按定义，$\beta_s=\frac12(\beta(\boldsymbol{x},\boldsymbol{y})+\beta(\boldsymbol{y},\boldsymbol{x}))$ 对称，$\beta_a=\frac12(\beta(\boldsymbol{x},\boldsymbol{y})-\beta(\boldsymbol{y},\boldsymbol{x}))$ 斜对称，且 $\beta_s+\beta_a=\beta$。若另有 $\beta=\gamma_s+\gamma_a$，交换两变量得 $\gamma_s=\frac{\beta(\boldsymbol{x},\boldsymbol{y})+\beta(\boldsymbol{y},\boldsymbol{x})}{2}=\beta_s$，从而 $\gamma_a=\beta_a$。

    **结论**：交替与斜对称等价，分解存在且唯一。$\square$

## 2. 非退化双线性型与对偶同构

非退化性使每个向量通过 $\beta$ 定义一个线性泛函，从而把 $V$ 与对偶空间 $V^*$ 联系起来；左右根基衡量退化程度。

!!! abstract "定义 2.1（左右正交、根基与非退化）"
    对 $\boldsymbol{x},\boldsymbol{y}\in V$，若 $\beta(\boldsymbol{x},\boldsymbol{y})=0$，称 $\boldsymbol{x}$ **左正交**于 $\boldsymbol{y}$，$\boldsymbol{y}$ **右正交**于 $\boldsymbol{x}$。集合

    $$V^{\perp_L}=\{\boldsymbol{x}\in V:\beta(\boldsymbol{x},\boldsymbol{y})=0\ \forall\boldsymbol{y}\in V\},\qquad V^{\perp_R}=\{\boldsymbol{y}\in V:\beta(\boldsymbol{x},\boldsymbol{y})=0\ \forall\boldsymbol{x}\in V\}$$

    分别称为**左根基**与**右根基**。若两者都为零，称 $\beta$ **非退化**（non-degenerate）；否则称退化。对子空间 $W\le V$，用同样条件定义 $W^{\perp_L}$ 与 $W^{\perp_R}$。

!!! abstract "定义 2.2（由 $\beta$ 诱导的映射）"
    定义线性映射 $L_\beta:V\to V^*$ 与 $R_\beta:V\to V^*$ 为

    $$L_\beta(\boldsymbol{x})(\boldsymbol{y})=\beta(\boldsymbol{x},\boldsymbol{y}),\qquad R_\beta(\boldsymbol{y})(\boldsymbol{x})=\beta(\boldsymbol{x},\boldsymbol{y}).$$

    则 $\ker L_\beta=V^{\perp_L}$，$\ker R_\beta=V^{\perp_R}$。

!!! abstract "定理 2.1（非退化与对偶同构）"
    设 $\dim V=n<\infty$。则 $\beta$ 非退化、$L_\beta$ 与 $R_\beta$ 都是同构、$\beta$ 在任意基下的矩阵 $\boldsymbol{G}$ 可逆，这三个条件等价；并且 $\dim V^{\perp_L}=\dim V^{\perp_R}=n-\operatorname{rank}\boldsymbol{G}$。

??? note "证明"
    **要证**：三个条件等价，且左右根基的维数都是 $n-\operatorname{rank}\boldsymbol{G}$。

    **已知**：$\ker L_\beta=V^{\perp_L}$、$\ker R_\beta=V^{\perp_R}$；$\dim V=\dim V^*=n$；由[线性变换、基变换与对偶空间](linear-transformations-matrix.md)的定理 3.1（秩–零化度定理），线性映射的核的维数等于 $n$ 减去它的秩。

    **第一步（同构判据）**：等维空间之间的线性映射是同构当且仅当它的核为零，故 $L_\beta$ 同构当且仅当 $V^{\perp_L}=0$，$R_\beta$ 同构当且仅当 $V^{\perp_R}=0$；于是 $\beta$ 非退化与两者都是同构等价。

    **第二步（坐标矩阵）**：取基 $\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n$ 及其对偶基 $\boldsymbol{\varepsilon}^1,\dots,\boldsymbol{\varepsilon}^n$（$\boldsymbol{\varepsilon}^i(\boldsymbol{\varepsilon}_j)=\delta_{ij}$，其中 $\delta_{ij}$ 在 $i=j$ 时为 $1$、否则为 $0$）。$L_\beta$ 在该基下的矩阵为 $\boldsymbol{G}^{\mathrm T}$，$R_\beta$ 的矩阵为 $\boldsymbol{G}$，故二者可逆当且仅当 $\boldsymbol{G}$ 可逆。

    **第三步（维数）**：由秩–零化度定理，$\dim V^{\perp_L}=\dim\ker L_\beta=n-\operatorname{rank}\boldsymbol{G}$，对 $R_\beta$ 同理。

    **结论**：三个条件等价，且两个根基的维数均为 $n-\operatorname{rank}\boldsymbol{G}$。$\square$

## 3. 斜对称双线性型与辛形式

设 $\operatorname{char}F\ne2$。由命题 1.1，斜对称与交替等价；交替型没有对角项，只能以 $2\times2$ 的面积块成对出现，因此秩必为偶数。非退化交替型只存在于偶数维空间，这正是辛几何的起点。

!!! abstract "定理 3.1（斜对称型的标准形）"
    设 $\operatorname{char}F\ne2$，$\dim V=n<\infty$，$\beta$ 是 $V$ 上的斜对称双线性型。则存在 $V$ 的基使

    $$\boldsymbol{G}=\operatorname{diag}(\boldsymbol{J},\dots,\boldsymbol{J},\boldsymbol{0}_{n-2s}),\qquad \boldsymbol{J}=\begin{pmatrix}0&1\\-1&0\end{pmatrix},$$

    其中 $\boldsymbol{J}$ 出现 $s$ 次，零块共 $n-2s$ 个，且 $2s=\operatorname{rank}\beta$。特别地，$\operatorname{rank}\beta$ 是偶数；$\beta$ 非退化时 $\dim V=2s$。

??? note "证明"
    **要证**：存在基使矩阵化为 $s$ 个 $\boldsymbol{J}$ 块与 $n-2s$ 个零块，且 $2s=\operatorname{rank}\beta$。

    **已知**：$\beta$ 斜对称，故 $\beta(\boldsymbol{x},\boldsymbol{x})=0$；由命题 1.1，它也交替。

    **第一步（标准二维块）**：若 $\beta=0$ 则结论显然。否则取 $\boldsymbol{x},\boldsymbol{y}$ 使 $b=\beta(\boldsymbol{x},\boldsymbol{y})\ne0$，令 $\boldsymbol{e}_1=\boldsymbol{x}$、$\boldsymbol{e}_2=b^{-1}\boldsymbol{y}$，则 $\beta(\boldsymbol{e}_1,\boldsymbol{e}_2)=1$，$\beta(\boldsymbol{e}_1,\boldsymbol{e}_1)=\beta(\boldsymbol{e}_2,\boldsymbol{e}_2)=0$。令 $W=\operatorname{span}(\boldsymbol{e}_1,\boldsymbol{e}_2)$，则 $\beta|_W$ 的矩阵为 $\boldsymbol{J}$，特别地非退化。

    **第二步（正交分解）**：斜对称时左、右正交子空间相等，记作 $W^\perp$。对任意 $\boldsymbol{v}\in V$，令 $\boldsymbol{w}=-\beta(\boldsymbol{e}_2,\boldsymbol{v})\boldsymbol{e}_1+\beta(\boldsymbol{e}_1,\boldsymbol{v})\boldsymbol{e}_2$，则 $\beta(\boldsymbol{e}_i,\boldsymbol{v}-\boldsymbol{w})=0$（$i=1,2$）；由斜对称得 $\beta(\boldsymbol{v}-\boldsymbol{w},\boldsymbol{e}_i)=0$，故 $\boldsymbol{v}-\boldsymbol{w}\in W^\perp$，于是 $V=W+W^\perp$。又 $\beta|_W$ 非退化，故 $W\cap W^\perp=0$，从而 $V=W\oplus W^\perp$，且 $\dim W^\perp=n-2$。

    **第三步（归纳）**：$\beta|_{W^\perp}$ 仍为斜对称型；对维数 $n-2$ 用归纳假设，得 $s-1$ 个 $\boldsymbol{J}$ 块与零块，再与 $W$ 的基拼接，即得标准形，且 $\operatorname{rank}\beta=2s$。

    **结论**：标准形如定理所述，秩为 $2s$。$\square$

!!! abstract "定义 3.1（辛形式、辛空间与辛基）"
    设 $\operatorname{char}F\ne2$。$V$ 上非退化的斜对称双线性型 $\omega$ 称为**辛形式**（symplectic form）或**辛内积**，$(V,\omega)$ 称为**辛空间**（symplectic space）；由定理 3.1，$\dim V=2m$ 为偶数。基 $\boldsymbol{\alpha}_1,\dots,\boldsymbol{\alpha}_m,\boldsymbol{\beta}_1,\dots,\boldsymbol{\beta}_m$ 若满足

    $$\omega(\boldsymbol{\alpha}_i,\boldsymbol{\alpha}_j)=\omega(\boldsymbol{\beta}_i,\boldsymbol{\beta}_j)=0,\qquad \omega(\boldsymbol{\alpha}_i,\boldsymbol{\beta}_j)=\delta_{ij},$$

    则称为**辛基**（symplectic basis）；按该次序，其矩阵为 $\boldsymbol{J}_0=\begin{pmatrix}\boldsymbol{0}&\boldsymbol{I}_m\\-\boldsymbol{I}_m&\boldsymbol{0}\end{pmatrix}$。满足 $\omega(\mathcal{A}\boldsymbol{x},\mathcal{A}\boldsymbol{y})=\omega(\boldsymbol{x},\boldsymbol{y})$ 的可逆线性映射称为**辛变换**（symplectic transformation），其矩阵 $\boldsymbol{A}$ 满足 $\boldsymbol{A}^{\mathrm T}\boldsymbol{J}_0\boldsymbol{A}=\boldsymbol{J}_0$。

由定理 3.1，两个同阶斜对称矩阵合同当且仅当它们的秩相同，故秩是斜对称矩阵在合同下的完全不变量。

## 4. 共轭双线性函数与 Hermite 型

复空间上内积对第二变量共轭，这一半线性推广就是共轭双线性函数。若它满足 Hermite 对称性，就得到 Hermite 型；其规范形与实对称型一样由 $+1$、$-1$、$0$ 的个数决定，而正定条件正是复内积的公理。

!!! abstract "定义 4.1（共轭双线性函数）"
    设 $V$ 是 $\mathbb{C}$ 上的有限维向量空间。映射 $f:V\times V\to\mathbb{C}$ 若对第一变量线性、对第二变量共轭线性，即

    $$f(\lambda\boldsymbol{x}+\mu\boldsymbol{x}',\boldsymbol{y})=\lambda f(\boldsymbol{x},\boldsymbol{y})+\mu f(\boldsymbol{x}',\boldsymbol{y}),\qquad f(\boldsymbol{x},\lambda\boldsymbol{y}+\mu\boldsymbol{y}')=\bar\lambda f(\boldsymbol{x},\boldsymbol{y})+\bar\mu f(\boldsymbol{x},\boldsymbol{y}'),$$

    则称 $f$ 为**共轭双线性函数**（sesquilinear form）。若还满足 $\overline{f(\boldsymbol{y},\boldsymbol{x})}=f(\boldsymbol{x},\boldsymbol{y})$，则称 $f$ 为 **Hermite 的**（Hermitian）。

!!! abstract "定义 4.2（矩阵与复相合）"
    在基 $\boldsymbol{\varepsilon}_1,\dots,\boldsymbol{\varepsilon}_n$ 下令 $\boldsymbol{G}=(f(\boldsymbol{\varepsilon}_i,\boldsymbol{\varepsilon}_j))$。若 $\boldsymbol{x},\boldsymbol{y}$ 为坐标列向量，则

    $$f(\boldsymbol{u},\boldsymbol{v})=\boldsymbol{x}^{\mathrm T}\boldsymbol{G}\bar{\boldsymbol{y}},$$

    其中 $\bar{\boldsymbol{y}}$ 表示逐分量取共轭。记 $\boldsymbol{G}^*=\bar{\boldsymbol{G}}^{\mathrm T}$（共轭转置）；则 $f$ 是 Hermite 的当且仅当 $\boldsymbol{G}^*=\boldsymbol{G}$，此时称 $\boldsymbol{G}$ 为 **Hermite 矩阵**（Hermitian matrix）。若新基由可逆矩阵 $\boldsymbol{P}$ 给出，则新矩阵为 $\boldsymbol{P}^{\mathrm T}\boldsymbol{G}\bar{\boldsymbol{P}}$；若同阶矩阵 $\boldsymbol{G},\boldsymbol{H}$ 满足 $\boldsymbol{H}=\boldsymbol{P}^{\mathrm T}\boldsymbol{G}\bar{\boldsymbol{P}}$，则称 $\boldsymbol{G}$ 与 $\boldsymbol{H}$ **复相合**（等价于常见的 $\boldsymbol{H}=\boldsymbol{Q}^*\boldsymbol{G}\boldsymbol{Q}$：取 $\boldsymbol{Q}=\bar{\boldsymbol{P}}$ 即得）。

!!! abstract "定义 4.3（Hermite 型与正定）"
    Hermite 双线性函数 $f$ 的函数 $H(\boldsymbol{v})=f(\boldsymbol{v},\boldsymbol{v})$ 称为 **Hermite 型**（Hermitian form）。因 $\boldsymbol{G}^*=\boldsymbol{G}$，若 $\boldsymbol{x}$ 是 $\boldsymbol{v}$ 的坐标列向量，则 $H(\boldsymbol{v})=\boldsymbol{x}^{\mathrm T}\boldsymbol{G}\bar{\boldsymbol{x}}$ 恒为实数。若 $H(\boldsymbol{v})>0$ 对一切 $\boldsymbol{v}\ne0$ 成立，称 $f$（及 $H$）**正定**（positive definite）。

!!! abstract "定理 4.1（Hermite 型的规范形）"
    设 $\dim V=n<\infty$，$f$ 是 $V$ 上的 Hermite 型。则存在 $V$ 的基使 $f$ 的矩阵为

    $$\boldsymbol{G}=\operatorname{diag}(\boldsymbol{I}_p,-\boldsymbol{I}_q,\boldsymbol{0}_{n-p-q}),$$

    其中 $p,q$ 分别为 $+1$ 与 $-1$ 的个数（正、负惯性指数），与基的选择无关；$f$ 正定当且仅当 $p=n$。同阶 Hermite 矩阵复相合当且仅当它们的秩与符号差 $p-q$ 相同。

??? note "证明"
    **要证**：存在所述规范形，且 $p,q$ 唯一；正定等价于 $p=n$；同阶 Hermite 矩阵复相合等价于秩与符号差相同。

    **已知**：$f$ 对第一变量线性、第二变量共轭线性，且 $\overline{f(\boldsymbol{y},\boldsymbol{x})}=f(\boldsymbol{x},\boldsymbol{y})$；$H(\boldsymbol{x})=f(\boldsymbol{x},\boldsymbol{x})$ 为实数。

    **第一步（找非零对角元）**：若 $H(\boldsymbol{x})=0$ 对一切 $\boldsymbol{x}$ 成立，则对任意 $\boldsymbol{x},\boldsymbol{y}$，由 $H(\boldsymbol{x}+\boldsymbol{y})=0$ 得 $2\operatorname{Re}f(\boldsymbol{x},\boldsymbol{y})=0$，由 $H(\boldsymbol{x}+i\boldsymbol{y})=0$ 得 $2\operatorname{Im}f(\boldsymbol{x},\boldsymbol{y})=0$，故 $f=0$，此时任意基即给出零矩阵。若 $f\ne0$，取 $\boldsymbol{v}$ 使 $H(\boldsymbol{v})\ne0$，令 $\boldsymbol{e}_1=|H(\boldsymbol{v})|^{-1/2}\boldsymbol{v}$，则 $H(\boldsymbol{e}_1)=\varepsilon\in\{1,-1\}$。

    **第二步（正交分解与归纳）**：令 $W=\{\boldsymbol{z}:f(\boldsymbol{z},\boldsymbol{e}_1)=0\}$，则 $\dim W=n-1$。任一 $\boldsymbol{x}$ 可写成 $\boldsymbol{x}-f(\boldsymbol{x},\boldsymbol{e}_1)\varepsilon^{-1}\boldsymbol{e}_1$ 与 $f(\boldsymbol{x},\boldsymbol{e}_1)\varepsilon^{-1}\boldsymbol{e}_1$ 之和，第一项属于 $W$，故 $V=\operatorname{span}(\boldsymbol{e}_1)\oplus W$；由 Hermite 条件，$f(\boldsymbol{e}_1,\boldsymbol{w})=0$（$\boldsymbol{w}\in W$）。$f|_W$ 仍为 Hermite 型；对 $W$ 归纳，拼上 $\boldsymbol{e}_1$ 得对角形，再把 $+1$、$-1$、$0$ 重排为 $\boldsymbol{I}_p,-\boldsymbol{I}_q,\boldsymbol{0}_{n-p-q}$。

    **第三步（惯性指数唯一）**：在规范形下，记 $V^+$ 为前 $p$ 个基向量张成的子空间，则 $f$ 在 $V^+$ 上正定；记 $V^-,V^0$ 为剩余基向量张成的子空间，则 $H\le0$ 在 $V^-\oplus V^0$ 上成立。任一满足 $H(\boldsymbol{u})>0$（$\boldsymbol{u}\in U\setminus\{0\}$）的子空间 $U$ 与 $V^-\oplus V^0$ 交于零，故 $\dim U\le p$；而 $V^+$ 达到 $p$，所以 $p$ 唯一。同理 $q$ 唯一。

    **第四步（正定与复相合）**：$p=n$ 时 $H(\boldsymbol{x})=\sum_{i=1}^n|x_i|^2>0$（$\boldsymbol{x}\ne0$）；反之若 $f$ 正定，则不能有 $q>0$ 或 $n-p-q>0$，故 $p=n$。两个同阶 Hermite 矩阵都复相合于由 $(p,q)$ 决定的标准形，故复相合等价于 $(p,q)$ 相同，也等价于秩 $p+q$ 与符号差 $p-q$ 相同。

    **结论**：规范形如定理所述，$p,q$ 唯一，正定等价于 $p=n$。$\square$

## 5. 与内积空间的联系

在实向量空间上，共轭双线性函数退化为双线性函数；把 Hermite 型限制到实向量上，它的实部与虚部分别为实对称型与实斜对称型（由 Hermite 条件直接验证）。正定 Hermite 型与正定对称型分别满足复、实内积的公理，而 Hermite 型由它的二次型唯一确定。

!!! abstract "定理 5.1（极化恒等式）"
    设 $h$ 是复向量空间 $V$ 上的 Hermite 型，$q(\boldsymbol{v})=h(\boldsymbol{v},\boldsymbol{v})$。则 $q$ 取实值，且对一切 $\boldsymbol{x},\boldsymbol{y}\in V$ 有

    $$h(\boldsymbol{x},\boldsymbol{y})=\frac12\Big(q(\boldsymbol{x}+\boldsymbol{y})-q(\boldsymbol{x})-q(\boldsymbol{y})+i\big(q(\boldsymbol{x}+i\boldsymbol{y})-q(\boldsymbol{x})-q(\boldsymbol{y})\big)\Big).$$

    在实情形（$h$ 为对称双线性型）下，$q$ 为实二次型，上式退化为

    $$h(\boldsymbol{x},\boldsymbol{y})=\frac12\big(q(\boldsymbol{x}+\boldsymbol{y})-q(\boldsymbol{x})-q(\boldsymbol{y})\big).$$

??? note "证明"
    **要证**：$q$ 取实值，且上述两式成立。

    **已知**：$h$ 对第一变量线性、第二变量共轭线性，且 $\overline{h(\boldsymbol{y},\boldsymbol{x})}=h(\boldsymbol{x},\boldsymbol{y})$。

    **第一步（$q$ 为实数）**：$\overline{q(\boldsymbol{v})}=\overline{h(\boldsymbol{v},\boldsymbol{v})}=h(\boldsymbol{v},\boldsymbol{v})=q(\boldsymbol{v})$。

    **第二步（展开）**：直接展开得 $q(\boldsymbol{x}+\boldsymbol{y})-q(\boldsymbol{x})-q(\boldsymbol{y})=2\operatorname{Re}h(\boldsymbol{x},\boldsymbol{y})$，$q(\boldsymbol{x}+i\boldsymbol{y})-q(\boldsymbol{x})-q(\boldsymbol{y})=2\operatorname{Im}h(\boldsymbol{x},\boldsymbol{y})$。

    **第三步（合并）**：将两式代入定理中的括号，得 $\frac12\big(2\operatorname{Re}h(\boldsymbol{x},\boldsymbol{y})+2i\operatorname{Im}h(\boldsymbol{x},\boldsymbol{y})\big)=h(\boldsymbol{x},\boldsymbol{y})$。实情形 $h(\boldsymbol{x},\boldsymbol{y})=h(\boldsymbol{y},\boldsymbol{x})$，此时第一式即给出实极化恒等式。

    **结论**：极化恒等式成立。$\square$

内积空间中的正交化、伴随与谱理论见[欧氏空间与酉空间](euclidean-unitary-space.md)与[内积空间与谱定理](axler-inner-product.md)；实二次型的惯性理论见[二次型、合同变换与惯性定理](quadratic-forms-inertia.md)。

## 例题

!!! example "例 1.1（对称—斜对称分解与合同变换）"
    设 $V=\mathbb{R}^2$，双线性型 $\beta$ 在标准基下的矩阵为 $\boldsymbol{A}=\begin{pmatrix}1&2\\0&3\end{pmatrix}$。求 $\beta$ 的对称部与斜对称部；取 $\boldsymbol{P}=\begin{pmatrix}1&1\\0&1\end{pmatrix}$，求 $\beta$ 在新基下的矩阵。

??? note "解答"
    **第一步（对称部与斜对称部）**：按命题 1.1，

    $$\boldsymbol{G}_s=\frac12(\boldsymbol{A}+\boldsymbol{A}^{\mathrm T})=\begin{pmatrix}1&1\\1&3\end{pmatrix},\qquad \boldsymbol{G}_a=\frac12(\boldsymbol{A}-\boldsymbol{A}^{\mathrm T})=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.$$

    **第二步（换基）**：新基的过渡矩阵为 $\boldsymbol{P}$，由定理 1.1，

    $$\boldsymbol{P}^{\mathrm T}\boldsymbol{A}\boldsymbol{P}=\begin{pmatrix}1&0\\1&1\end{pmatrix}\begin{pmatrix}1&3\\0&3\end{pmatrix}=\begin{pmatrix}1&3\\1&6\end{pmatrix}.$$

    **第三步（秩）**：$\det(\boldsymbol{P}^{\mathrm T}\boldsymbol{A}\boldsymbol{P})=3\ne0$，故 $\beta$ 非退化，$\operatorname{rank}\beta=2$。$\square$

!!! example "例 1.2（斜对称矩阵的秩与辛基）"
    设 $V=\mathbb{R}^4$，斜对称双线性型 $\beta$ 在标准基 $\boldsymbol{e}_1,\dots,\boldsymbol{e}_4$ 下的矩阵为

    $$\boldsymbol{G}=\operatorname{diag}(\boldsymbol{J},2\boldsymbol{J}),\qquad \boldsymbol{J}=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.$$

    求 $\operatorname{rank}\beta$，并给出一组辛基。

??? note "解答"
    两个对角块都可逆，故 $\operatorname{rank}\beta=4=2s$，$s=2$。取

    $$\boldsymbol{\alpha}_1=\boldsymbol{e}_1,\quad \boldsymbol{\alpha}_2=\boldsymbol{e}_3,\quad \boldsymbol{\beta}_1=\boldsymbol{e}_2,\quad \boldsymbol{\beta}_2=\frac12\boldsymbol{e}_4.$$

    则 $\beta(\boldsymbol{\alpha}_1,\boldsymbol{\beta}_1)=1$、$\beta(\boldsymbol{\alpha}_2,\boldsymbol{\beta}_2)=2\cdot\frac12=1$，其余 $\boldsymbol{\alpha}$ 之间、$\boldsymbol{\beta}$ 之间及非对应的 $\boldsymbol{\alpha}_i$ 与 $\boldsymbol{\beta}_j$ 之间的值均为零，故这是辛基；按此次序矩阵为 $\boldsymbol{J}_0$。$\square$

## 习题

1. 设 $\beta$ 是 $n$ 维空间 $V$ 上的非退化双线性型，$W\le V$。证明 $\dim W^{\perp_L}=\dim W^{\perp_R}=n-\dim W$。
2. 设 $h$ 是 $\mathbb{C}^2$ 上的 Hermite 型，在标准基下的矩阵为 $\boldsymbol{H}=\begin{pmatrix}1&i\\-i&2\end{pmatrix}$。判断 $h$ 是否正定，并求正、负惯性指数。

??? note "习题答案"
    **1.** 令 $W^0=\{f\in V^*:f(\boldsymbol{w})=0\ \forall\boldsymbol{w}\in W\}$。由定义 2.1，$W^{\perp_L}=\{\boldsymbol{x}\in V:L_\beta(\boldsymbol{x})\in W^0\}$；因 $\beta$ 非退化，由定理 2.1 知 $L_\beta$ 是同构，且 $\dim W^0=n-\dim W$，故 $\dim W^{\perp_L}=n-\dim W$。对 $R_\beta$ 同理得 $\dim W^{\perp_R}=n-\dim W$。

    **2.** 取 $\boldsymbol{Q}=\begin{pmatrix}1&-i\\0&1\end{pmatrix}$，则 $\boldsymbol{Q}^*\boldsymbol{H}\boldsymbol{Q}=\boldsymbol{I}_2$，故 $\boldsymbol{H}$ 复相合于单位矩阵；由定理 4.1，$h$ 正定，正、负惯性指数为 $(2,0)$。

## 相关页面

- 对照：[张量积与双线性型](roman-tensor.md)、[多线性形式、交错形式与置换](axler-determinant-multilinear.md)
- 对照：[二次型、合同变换与惯性定理](quadratic-forms-inertia.md)
- 应用：[凸函数](../opt/convex-functions.md)
