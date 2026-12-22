# 欧氏空间与酉空间

实数域上的内积是正定对称双线性型，它给出长度与夹角；复数域上则必须把对称性改成共轭对称，才能保证长度为正，这就引出酉空间。本页从内积、标准正交基与伴随出发，讨论正规算子的谱定理、Hermite 型与正定 Hermite 矩阵，最后把奇异值分解写成酉矩阵的形式。

!!! tip "前置与后续"
    前置：[向量空间与基](axler-vector-spaces.md)、[线性映射与矩阵](axler-linear-maps.md)与[内积空间与谱定理](axler-inner-product.md)。后续：实矩阵的正交形式见[正交矩阵与 QR 分解](orthogonal-matrix-qr.md)；数值应用见[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)、[正交变换与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)与[最小二乘问题](../numerical-linear-algebra/least-squares.md)；最优化中的正定性见[凸函数](../opt/convex-functions.md)。

## 1. 欧氏空间与内积

实向量空间上的内积是坐标点积的抽象：它不要求空间预先带有标准基，只要求长度与角度的公理。不同的内积会给出不同的正交关系，因此讨论几何性质时必须先固定内积。

!!! abstract "定义 1.1（欧氏空间）"
    设 $V$ 是实向量空间。二元函数 $\langle\cdot,\cdot\rangle:V\times V\to\mathbb{R}$ 若满足对称性 $\langle\boldsymbol{u},\boldsymbol{v}\rangle=\langle\boldsymbol{v},\boldsymbol{u}\rangle$、双线性（对两个变量分别线性）与正定性（$\boldsymbol{v}\ne\boldsymbol{0}$ 时 $\langle\boldsymbol{v},\boldsymbol{v}\rangle>0$），则称它为 $V$ 上的**内积**，称 $(V,\langle\cdot,\cdot\rangle)$ 为**欧氏空间**。定义 $\|\boldsymbol{v}\|=\sqrt{\langle\boldsymbol{v},\boldsymbol{v}\rangle}$；非零向量的夹角由 $\cos\theta=\langle\boldsymbol{u},\boldsymbol{v}\rangle/(\|\boldsymbol{u}\|\|\boldsymbol{v}\|)$ 确定；$\langle\boldsymbol{u},\boldsymbol{v}\rangle=0$ 时称 $\boldsymbol{u},\boldsymbol{v}$ **正交**。

典型例子有 $\mathbb{R}^n$ 的标准内积 $\sum x_iy_i$、区间 $[a,b]$ 上连续函数空间的 $\int_a^b fg$、以及 $\mathbb{R}^{m\times n}$ 上的 $\operatorname{tr}(\boldsymbol{X}^{\mathrm T}\boldsymbol{Y})$。

!!! abstract "定理 1.1（Cauchy–Schwarz 不等式）"
    对欧氏空间中任意 $\boldsymbol{u},\boldsymbol{v}$，有 $|\langle\boldsymbol{u},\boldsymbol{v}\rangle|\le\|\boldsymbol{u}\|\|\boldsymbol{v}\|$；等号成立当且仅当 $\boldsymbol{u},\boldsymbol{v}$ 线性相关。

??? note "证明"
    **要证**：不等式的成立与等号条件。

    **已知**：内积的双线性、对称性与正定性。

    **第一步**：若 $\boldsymbol{v}=\boldsymbol{0}$，不等式显然，且 $\boldsymbol{u},\boldsymbol{v}$ 线性相关；以下设 $\boldsymbol{v}\ne\boldsymbol{0}$。

    **第二步**：令 $t=\langle\boldsymbol{u},\boldsymbol{v}\rangle/\|\boldsymbol{v}\|^2$，由正定性

    $$0\le\|\boldsymbol{u}-t\boldsymbol{v}\|^2=\|\boldsymbol{u}\|^2-2t\langle\boldsymbol{u},\boldsymbol{v}\rangle+t^2\|\boldsymbol{v}\|^2=\|\boldsymbol{u}\|^2-\frac{\langle\boldsymbol{u},\boldsymbol{v}\rangle^2}{\|\boldsymbol{v}\|^2}.$$

    移项即得不等式。

    **第三步**：上式取等号当且仅当 $\boldsymbol{u}-t\boldsymbol{v}=\boldsymbol{0}$，即 $\boldsymbol{u},\boldsymbol{v}$ 线性相关；反之若线性相关，两边显然相等。

    **结论**：不等式及等号条件得证。$\square$

由此得三角不等式 $\|\boldsymbol{u}+\boldsymbol{v}\|\le\|\boldsymbol{u}\|+\|\boldsymbol{v}\|$ 与平行四边形等式 $\|\boldsymbol{u}+\boldsymbol{v}\|^2+\|\boldsymbol{u}-\boldsymbol{v}\|^2=2\|\boldsymbol{u}\|^2+2\|\boldsymbol{v}\|^2$。极化恒等式 $\|\boldsymbol{u}+\boldsymbol{v}\|^2-\|\boldsymbol{u}-\boldsymbol{v}\|^2=4\langle\boldsymbol{u},\boldsymbol{v}\rangle$ 表明实内积由范数完全确定。

## 2. 标准正交基与正交化

标准正交基使内积计算化为坐标计算：坐标是内积，范数平方是坐标模平方之和。

!!! abstract "定义 2.1（标准正交基）"
    两两正交且长度均为 $1$ 的向量组称为**标准正交组**；若它还是 $V$ 的一组基，则称为**标准正交基**。

!!! abstract "定理 2.1（Gram–Schmidt 正交化）"
    设 $\boldsymbol{v}_1,\dots,\boldsymbol{v}_m$ 线性无关。令 $\boldsymbol{f}_1=\boldsymbol{v}_1$，并对 $k\ge2$ 令

    $$\boldsymbol{f}_k=\boldsymbol{v}_k-\sum_{i=1}^{k-1}\frac{\langle\boldsymbol{v}_k,\boldsymbol{f}_i\rangle}{\|\boldsymbol{f}_i\|^2}\boldsymbol{f}_i,\qquad \boldsymbol{e}_k=\frac{\boldsymbol{f}_k}{\|\boldsymbol{f}_k\|}.$$

    则 $\boldsymbol{e}_1,\dots,\boldsymbol{e}_m$ 是标准正交组，且与 $\boldsymbol{v}_1,\dots,\boldsymbol{v}_m$ 张成相同的子空间。有限维内积空间必有标准正交基。

证明见[内积空间与谱定理](axler-inner-product.md)，实、复内积空间同样适用。在标准正交基 $\boldsymbol{e}_1,\dots,\boldsymbol{e}_n$ 下，

$$\boldsymbol{v}=\sum\langle\boldsymbol{v},\boldsymbol{e}_i\rangle\boldsymbol{e}_i,\qquad \langle\boldsymbol{u},\boldsymbol{v}\rangle=\sum\langle\boldsymbol{u},\boldsymbol{e}_i\rangle\overline{\langle\boldsymbol{v},\boldsymbol{e}_i\rangle},\qquad \|\boldsymbol{v}\|^2=\sum|\langle\boldsymbol{v},\boldsymbol{e}_i\rangle|^2.$$

两组标准正交基之间的过渡矩阵保持内积：实情形为[正交矩阵](orthogonal-matrix-qr.md)，复情形为酉矩阵。

## 3. 伴随变换与自伴、规范变换

借助内积可以把算子的作用转移到另一个变量上，这就是伴随；自伴、斜自伴与正规算子由伴随的等式关系定义。

!!! abstract "定义 3.1（伴随变换）"
    设 $V,W$ 是有限维内积空间，$T\in\mathcal{L}(V,W)$。存在唯一 $T^*\in\mathcal{L}(W,V)$ 使

    $$\langle T\boldsymbol{v},\boldsymbol{w}\rangle=\langle\boldsymbol{v},T^*\boldsymbol{w}\rangle\qquad(\boldsymbol{v}\in V,\ \boldsymbol{w}\in W),$$

    称 $T^*$ 为 $T$ 的**伴随**。在标准正交基下，$T^*$ 的矩阵是 $T$ 的矩阵的共轭转置；实情形即转置。

基本性质：$(S+T)^*=S^*+T^*$、$(\lambda T)^*=\bar\lambda T^*$、$(ST)^*=T^*S^*$、$(T^*)^*=T$。

!!! abstract "定义 3.2（自伴、斜自伴、正规算子）"
    设 $T\in\mathcal{L}(V)$。若 $T^*=T$，称 $T$ **自伴**；若 $T^*=-T$，称**斜自伴**；若 $TT^*=T^*T$，称**正规**。若 $T^*T=TT^*=I$，则称 $T$ 为**酉算子**。在标准正交基下，这四类算子分别对应 Hermite 矩阵、反 Hermite 矩阵、正规矩阵与酉矩阵；实情形分别对应对称、反对称、正规与正交矩阵。

!!! abstract "定理 3.1（正规算子的等价刻画）"
    设 $T\in\mathcal{L}(V)$。则 $T$ 正规当且仅当 $\|T\boldsymbol{v}\|=\|T^*\boldsymbol{v}\|$ 对一切 $\boldsymbol{v}$ 成立；这又等价于 $\langle T\boldsymbol{u},T\boldsymbol{v}\rangle=\langle T^*\boldsymbol{u},T^*\boldsymbol{v}\rangle$ 对一切 $\boldsymbol{u},\boldsymbol{v}$ 成立。

??? note "证明"
    **要证**：三个条件等价。

    **已知**：伴随的定义 $\langle T\boldsymbol{u},\boldsymbol{w}\rangle=\langle\boldsymbol{u},T^*\boldsymbol{w}\rangle$。

    **第一步**：若 $T$ 正规，则

    $$\|T\boldsymbol{v}\|^2=\langle\boldsymbol{v},T^*T\boldsymbol{v}\rangle=\langle\boldsymbol{v},TT^*\boldsymbol{v}\rangle=\|T^*\boldsymbol{v}\|^2.$$

    **第二步**：由范数相等，将 $\boldsymbol{v}$ 换成 $\boldsymbol{u}+\boldsymbol{v}$ 与 $\boldsymbol{u}-\boldsymbol{v}$，复情形再以 $i\boldsymbol{u}$ 替换 $\boldsymbol{u}$，展开后得到 $\langle T\boldsymbol{u},T\boldsymbol{v}\rangle=\langle T^*\boldsymbol{u},T^*\boldsymbol{v}\rangle$。

    **第三步**：由第二步，

    $$\langle T^*T\boldsymbol{v},\boldsymbol{w}\rangle=\langle T\boldsymbol{v},T\boldsymbol{w}\rangle=\langle T^*\boldsymbol{v},T^*\boldsymbol{w}\rangle=\langle TT^*\boldsymbol{v},\boldsymbol{w}\rangle$$

    对一切 $\boldsymbol{w}$ 成立，故 $T^*T=TT^*$。

    **结论**：三者等价。$\square$

## 4. 正交变换与正交相似

欧氏空间上的正交变换是保持内积（等价地保持长度）的可逆线性变换，它是酉变换的实特例；同一个算子在不同标准正交基下的矩阵相差一个正交相似。

!!! abstract "定义 4.1（正交变换）"
    设 $V$ 为欧氏空间。$T\in\mathcal{L}(V)$ 若可逆且对一切 $\boldsymbol{u},\boldsymbol{v}$ 满足 $\langle T\boldsymbol{u},T\boldsymbol{v}\rangle=\langle\boldsymbol{u},\boldsymbol{v}\rangle$，则称 $T$ 为**正交变换**。等价地 $\|T\boldsymbol{v}\|=\|\boldsymbol{v}\|$ 对一切 $\boldsymbol{v}$ 成立。在标准正交基下，正交变换的矩阵是正交矩阵，且 $T^*=T^{-1}$。

!!! abstract "定理 4.1（正交相似与标准正交基）"
    同一线性变换在两组标准正交基下的矩阵正交相似；反之，两个实矩阵若正交相似，则它们表示同一个线性变换在两组标准正交基下的矩阵。正交变换的复特征值满足 $|\lambda|=1$，实特征值只能是 $1$ 或 $-1$。

证明与完整分类见[正交矩阵与 QR 分解](orthogonal-matrix-qr.md)；那里还讨论了实对称矩阵的正交相似对角化、实 Schur 形式与正规矩阵的标准形。

## 5. 酉空间与酉矩阵

对复向量空间，若仍要求内积对称，则 $\|z\|^2=z_1^2+\dots+z_n^2$ 可能不是实数。把对称性改为共轭对称，就得到保持正定性的 Hermite 内积。复 Schur 三角化在本页给出完整证明；实矩阵的实 Schur 形式见[正交矩阵与 QR 分解](orthogonal-matrix-qr.md)的定理 6.1。

!!! abstract "定义 5.1（Hermite 内积与酉空间）"
    设 $V$ 为复向量空间。函数 $\langle\cdot,\cdot\rangle:V\times V\to\mathbb{C}$ 若满足共轭对称 $\langle\boldsymbol{u},\boldsymbol{v}\rangle=\overline{\langle\boldsymbol{v},\boldsymbol{u}\rangle}$、对第一变量线性 $\langle\lambda\boldsymbol{u}+\boldsymbol{v},\boldsymbol{w}\rangle=\lambda\langle\boldsymbol{u},\boldsymbol{w}\rangle+\langle\boldsymbol{v},\boldsymbol{w}\rangle$ 与正定性（$\boldsymbol{v}\ne\boldsymbol{0}$ 时 $\langle\boldsymbol{v},\boldsymbol{v}\rangle>0$），则称它为**Hermite 内积**，称 $(V,\langle\cdot,\cdot\rangle)$ 为**酉空间**。由共轭对称，$\langle\boldsymbol{u},\lambda\boldsymbol{v}\rangle=\bar\lambda\langle\boldsymbol{u},\boldsymbol{v}\rangle$。定义 $\|\boldsymbol{v}\|=\sqrt{\langle\boldsymbol{v},\boldsymbol{v}\rangle}$；$\langle\boldsymbol{u},\boldsymbol{v}\rangle=0$ 时称 $\boldsymbol{u},\boldsymbol{v}$ 正交。

例如 $\mathbb{C}^n$ 的标准内积为 $\langle\boldsymbol{x},\boldsymbol{y}\rangle=\sum x_i\bar y_i$，而 $[a,b]$ 上连续复值函数空间的 $\int_a^b f\bar g$ 与 $\mathbb{C}^{m\times n}$ 上的 $\operatorname{tr}(\boldsymbol{X}^*\boldsymbol{Y})$ 也给出 Hermite 内积。复情形的 Cauchy–Schwarz 不等式与定理 1.1 相同。

!!! abstract "定义 5.2（酉矩阵）"
    设 $\boldsymbol{U}\in\mathbb{C}^{n\times n}$。若 $\boldsymbol{U}^*\boldsymbol{U}=\boldsymbol{U}\boldsymbol{U}^*=\boldsymbol{I}$，则称 $\boldsymbol{U}$ 为**酉矩阵**；全体记作 $U(n)$，其中 $\det\boldsymbol{U}=1$ 的部分记作 $SU(n)$。酉矩阵可逆且 $\boldsymbol{U}^{-1}=\boldsymbol{U}^*$，其列（行）向量构成 $\mathbb{C}^n$ 的标准正交基，且 $|\det\boldsymbol{U}|=1$。

!!! abstract "定义 5.3（酉相似）"
    设 $\boldsymbol{A},\boldsymbol{B}\in\mathbb{C}^{n\times n}$。若存在酉矩阵 $\boldsymbol{U}$ 使 $\boldsymbol{B}=\boldsymbol{U}^*\boldsymbol{A}\boldsymbol{U}$，则称 $\boldsymbol{A}$ 与 $\boldsymbol{B}$ **酉相似**。酉相似保持特征值；对正规矩阵，特征值（计重数）是其酉相似类的完全不变量。

!!! abstract "定理 5.1（复 Schur 三角化）"
    设 $\boldsymbol{A}\in\mathbb{C}^{n\times n}$。则存在酉矩阵 $\boldsymbol{U}$ 使 $\boldsymbol{U}^*\boldsymbol{A}\boldsymbol{U}$ 为上三角矩阵，其对角元恰为 $\boldsymbol{A}$ 的特征值。

??? note "证明"
    **要证**：任意复方阵可酉相似于上三角矩阵。

    **已知**：复方阵必有特征值；$\mathbb{C}^n$ 中任意标准正交组都可扩充为标准正交基。

    **第一步**：取单位特征向量 $\boldsymbol{u}_1$（$\boldsymbol{A}\boldsymbol{u}_1=\lambda_1\boldsymbol{u}_1$），扩充为标准正交基 $\boldsymbol{U}_1=(\boldsymbol{u}_1\ \dots\ \boldsymbol{u}_n)$，则

    $$\boldsymbol{U}_1^*\boldsymbol{A}\boldsymbol{U}_1=\begin{pmatrix}\lambda_1&*\\ \boldsymbol{0}&\boldsymbol{B}\end{pmatrix}.$$

    **第二步**：对 $\boldsymbol{B}$ 归纳，存在 $n-1$ 阶酉矩阵 $\boldsymbol{V}$ 使 $\boldsymbol{V}^*\boldsymbol{B}\boldsymbol{V}$ 上三角。令 $\boldsymbol{U}=\boldsymbol{U}_1\operatorname{diag}(1,\boldsymbol{V})$，则 $\boldsymbol{U}^*\boldsymbol{A}\boldsymbol{U}$ 上三角，对角元为 $\lambda_1$ 及其余特征值。

    **结论**：$\boldsymbol{U}$ 即为所求。$\square$

!!! abstract "定理 5.2（正规矩阵的谱定理）"
    设 $\boldsymbol{A}\in\mathbb{C}^{n\times n}$。则 $\boldsymbol{A}$ 正规当且仅当存在酉矩阵 $\boldsymbol{U}$ 使 $\boldsymbol{U}^*\boldsymbol{A}\boldsymbol{U}$ 为对角矩阵，且对角元恰为 $\boldsymbol{A}$ 的特征值。

??? note "证明"
    **要证**：正规与可酉对角化等价。

    **已知**：定理 5.1（复 Schur 三角化）。

    **第一步**：若 $\boldsymbol{U}^*\boldsymbol{A}\boldsymbol{U}=\boldsymbol{D}$ 为对角矩阵，则 $\boldsymbol{D}$ 与其共轭转置可交换，酉相似保持正规性，故 $\boldsymbol{A}$ 正规。

    **第二步**：设 $\boldsymbol{A}$ 正规，由定理 5.1 取 $\boldsymbol{U}$ 使 $\boldsymbol{T}=\boldsymbol{U}^*\boldsymbol{A}\boldsymbol{U}$ 上三角。$\boldsymbol{T}$ 正规，比较 $(1,1)$ 元：

    $$(\boldsymbol{T}\boldsymbol{T}^*)_{11}=\sum_{k=1}^n|t_{1k}|^2,\qquad(\boldsymbol{T}^*\boldsymbol{T})_{11}=|t_{11}|^2,$$

    故 $t_{12}=\dots=t_{1n}=0$。删去第一行第一列重复同样论证，得 $\boldsymbol{T}$ 为对角矩阵。

    **结论**：正规矩阵恰可酉对角化，且对角元为特征值。$\square$

由此得：Hermite 矩阵的特征值全为实数；酉矩阵的特征值为单位复数；反 Hermite 矩阵的特征值为纯虚数。它们分别可在酉相似下对角化为实对角、单位模对角与纯虚对角矩阵。实对称矩阵的情形回到[正交矩阵与 QR 分解](orthogonal-matrix-qr.md)的定理 4.1。

## 6. Hermite 型、正定 Hermite 矩阵与奇异值分解

Hermite 矩阵与 Hermite 型是实对称矩阵与二次型在复域上的对应。正定 Hermite 矩阵不仅给出 Hermite 内积，还通过 $\boldsymbol{A}^*\boldsymbol{A}$ 控制线性映射的奇异值。一般双线性形式与 Hermite 型的分类见[双线性函数、辛形式与 Hermite 型](bilinear-forms.md)；本页只取与内积算子理论相关的部分。

!!! abstract "定义 6.1（Hermite 矩阵与 Hermite 型）"
    设 $\boldsymbol{H}\in\mathbb{C}^{n\times n}$。若 $\boldsymbol{H}^*=\boldsymbol{H}$，则称 $\boldsymbol{H}$ 为**Hermite 矩阵**；函数 $h(\boldsymbol{x})=\boldsymbol{x}^*\boldsymbol{H}\boldsymbol{x}$ 称为 $\boldsymbol{H}$ 的**Hermite 型**。对任意 $\boldsymbol{x}$ 有 $h(\boldsymbol{x})\in\mathbb{R}$；若 $\boldsymbol{x}\ne\boldsymbol{0}$ 时 $h(\boldsymbol{x})>0$，则称 $\boldsymbol{H}$（及 $h$）**正定**。

若 $\boldsymbol{e}_1,\dots,\boldsymbol{e}_n$ 是酉空间的一组基，则 Gram 矩阵 $\boldsymbol{G}=(\langle\boldsymbol{e}_i,\boldsymbol{e}_j\rangle)$ 是正定 Hermite 矩阵；反之任一正定 Hermite 矩阵都可以作为某个 Hermite 内积在给定基下的 Gram 矩阵。

!!! abstract "定理 6.1（正定 Hermite 矩阵的刻画）"
    设 $\boldsymbol{H}\in\mathbb{C}^{n\times n}$ 为 Hermite 矩阵。下列条件等价：
    (1) $\boldsymbol{H}$ 正定；
    (2) $\boldsymbol{H}$ 的全部特征值都是正数；
    (3) 存在可逆矩阵 $\boldsymbol{P}$ 使 $\boldsymbol{H}=\boldsymbol{P}^*\boldsymbol{P}$；
    (4) 存在正定 Hermite 矩阵 $\boldsymbol{H}_1$ 使 $\boldsymbol{H}=\boldsymbol{H}_1^2$。

??? note "证明"
    **要证**：四个条件等价。

    **已知**：由定理 5.2，$\boldsymbol{H}$ 可酉对角化：$\boldsymbol{H}=\boldsymbol{U}^*\boldsymbol{D}\boldsymbol{U}$，$\boldsymbol{D}=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$。

    **第一步**：对 $\boldsymbol{x}\in\mathbb{C}^n$，令 $\boldsymbol{y}=\boldsymbol{U}\boldsymbol{x}$，则 $\boldsymbol{x}^*\boldsymbol{H}\boldsymbol{x}=\boldsymbol{y}^*\boldsymbol{D}\boldsymbol{y}=\sum\lambda_i|y_i|^2$。故 (1) 等价于所有 $\lambda_i>0$，即 (2)。

    **第二步**：(2) 推出 (3)：取 $\boldsymbol{P}=\boldsymbol{D}^{1/2}\boldsymbol{U}$，则 $\boldsymbol{P}^*\boldsymbol{P}=\boldsymbol{U}^*\boldsymbol{D}^{1/2}\boldsymbol{D}^{1/2}\boldsymbol{U}=\boldsymbol{H}$。(3) 推出 (1)：$\boldsymbol{x}^*\boldsymbol{H}\boldsymbol{x}=\boldsymbol{x}^*\boldsymbol{P}^*\boldsymbol{P}\boldsymbol{x}=\|\boldsymbol{P}\boldsymbol{x}\|^2$，当 $\boldsymbol{x}\ne\boldsymbol{0}$ 且 $\boldsymbol{P}$ 可逆时为正。

    **第三步**：(2) 推出 (4)：取 $\boldsymbol{H}_1=\boldsymbol{U}^*\boldsymbol{D}^{1/2}\boldsymbol{U}$，则 $\boldsymbol{H}_1^*=\boldsymbol{H}_1$ 且 $\boldsymbol{H}_1^2=\boldsymbol{H}$。(4) 推出 (2)：$\boldsymbol{H}_1$ 正定，故 $\boldsymbol{H}=\boldsymbol{H}_1^2$ 的特征值为 $\boldsymbol{H}_1$ 特征值的平方，均为正。

    **结论**：四者等价。$\square$

!!! abstract "定义 6.2（奇异值）"
    设 $\boldsymbol{A}\in\mathbb{C}^{m\times n}$，$r=\operatorname{rank}\boldsymbol{A}$。半正定 Hermite 矩阵 $\boldsymbol{A}^*\boldsymbol{A}$ 的 $r$ 个正特征值记为 $s_1^2\ge\dots\ge s_r^2>0$，称 $s_i=\sqrt{s_i^2}$ 为 $\boldsymbol{A}$ 的**奇异值**。

称两个 $m\times n$ 复矩阵 $\boldsymbol{A}$ 与 $\boldsymbol{B}$ **酉相抵**，若存在酉矩阵 $\boldsymbol{U},\boldsymbol{V}$ 使 $\boldsymbol{B}=\boldsymbol{U}^*\boldsymbol{A}\boldsymbol{V}$；酉相抵关系是等价关系。

!!! abstract "定理 6.2（奇异值分解）"
    设 $\boldsymbol{A}\in\mathbb{C}^{m\times n}$ 的正奇异值为 $s_1\ge\dots\ge s_r>0$。则存在酉矩阵 $\boldsymbol{U}\in\mathbb{C}^{m\times m}$、$\boldsymbol{V}\in\mathbb{C}^{n\times n}$ 使

    $$\boldsymbol{A}=\boldsymbol{U}\begin{pmatrix}\boldsymbol{\Sigma}&\boldsymbol{0}\\\boldsymbol{0}&\boldsymbol{0}\end{pmatrix}\boldsymbol{V}^*,\qquad \boldsymbol{\Sigma}=\operatorname{diag}(s_1,\dots,s_r).$$

    奇异值是 $\boldsymbol{A}$ 在酉相抵（$\boldsymbol{A}\mapsto\boldsymbol{U}^*\boldsymbol{A}\boldsymbol{V}$）下的完全不变量。

证明与实情形相同（见[正交矩阵与 QR 分解](orthogonal-matrix-qr.md)定理 5.1），只须把实对称矩阵的谱定理换为定理 5.2。由 $\boldsymbol{A}^*\boldsymbol{A}$ 与 $\boldsymbol{A}\boldsymbol{A}^*$ 有相同的非零特征值，奇异值也可由 $\boldsymbol{A}\boldsymbol{A}^*$ 定义；极分解 $\boldsymbol{A}=\boldsymbol{U}\sqrt{\boldsymbol{A}^*\boldsymbol{A}}$ 见[内积空间与谱定理](axler-inner-product.md)。

## 例题

!!! example "例 1.1（复内积空间中的 Gram–Schmidt）"
    在 $\mathbb{C}^2$ 的标准内积下，将 $\boldsymbol{v}_1=(1,1)$、$\boldsymbol{v}_2=(1,i)$ 标准正交化。

??? note "解答"
    **目标**：按 $\langle\boldsymbol{x},\boldsymbol{y}\rangle=x_1\bar y_1+x_2\bar y_2$ 正交化。

    **第一步**：$\|\boldsymbol{v}_1\|^2=2$，取 $\boldsymbol{e}_1=\frac1{\sqrt2}(1,1)$；$\langle\boldsymbol{v}_2,\boldsymbol{e}_1\rangle=\frac{1+i}{\sqrt2}$。

    **第二步**：$\boldsymbol{f}_2=\boldsymbol{v}_2-\langle\boldsymbol{v}_2,\boldsymbol{e}_1\rangle\boldsymbol{e}_1=(1,i)-\frac{1+i}{2}(1,1)=\frac{1-i}{2}(1,-1)$，且 $\|\boldsymbol{f}_2\|=1$。

    **第三步**：$\boldsymbol{e}_2=\boldsymbol{f}_2=\frac{1-i}{2}(1,-1)$，并且 $\langle\boldsymbol{e}_1,\boldsymbol{e}_2\rangle=0$。

    **结论**：可取 $\boldsymbol{e}_1=\frac1{\sqrt2}(1,1)$、$\boldsymbol{e}_2=\frac{1-i}{2}(1,-1)$ 作为标准正交基。$\square$

!!! example "例 1.2（Hermite 矩阵的酉对角化）"
    求酉矩阵 $\boldsymbol{U}$ 使 $\boldsymbol{U}^*\boldsymbol{H}\boldsymbol{U}$ 为对角矩阵，其中 $\boldsymbol{H}=\begin{pmatrix}2&1-i\\1+i&1\end{pmatrix}$。

??? note "解答"
    **目标**：求 $\boldsymbol{H}$ 的一组标准正交特征基。

    **第一步**：$\operatorname{tr}\boldsymbol{H}=3$，$\det\boldsymbol{H}=2-(1-i)(1+i)=0$，故特征值为 $3,0$。

    **第二步**：对 $\lambda=3$，解 $(\boldsymbol{H}-3\boldsymbol{I})\boldsymbol{x}=\boldsymbol{0}$ 得 $\boldsymbol{x}=(1-i,1)^{\mathrm T}$，单位化 $\boldsymbol{u}_1=\frac1{\sqrt3}(1-i,1)$。

    **第三步**：对 $\lambda=0$，解 $\boldsymbol{H}\boldsymbol{x}=\boldsymbol{0}$ 得 $\boldsymbol{x}=(-1+i,2)^{\mathrm T}$，单位化 $\boldsymbol{u}_2=\frac1{\sqrt6}(-1+i,2)$；不同特征值的特征向量正交，故 $\langle\boldsymbol{u}_1,\boldsymbol{u}_2\rangle=0$。

    **第四步**：令 $\boldsymbol{U}=(\boldsymbol{u}_1\ \boldsymbol{u}_2)$，则 $\boldsymbol{U}$ 酉且 $\boldsymbol{U}^*\boldsymbol{H}\boldsymbol{U}=\operatorname{diag}(3,0)$。

    **结论**：所求酉矩阵如第四步，对角矩阵为 $\operatorname{diag}(3,0)$。$\square$

## 习题

1. 证明：复矩阵 $\boldsymbol{H}$ 为 Hermite 矩阵当且仅当 $\boldsymbol{x}^*\boldsymbol{H}\boldsymbol{x}$ 对一切 $\boldsymbol{x}\in\mathbb{C}^n$ 都是实数。
2. 设 $\boldsymbol{U}$ 为酉矩阵。证明 $|\det\boldsymbol{U}|=1$ 且 $\boldsymbol{U}$ 的特征值都在单位圆上；若 $\boldsymbol{U}$ 还是 Hermite 矩阵，则 $\boldsymbol{U}^2=\boldsymbol{I}$，特征值只能是 $\pm1$。
3. 设 $\boldsymbol{A}\in\mathbb{C}^{m\times n}$。证明 $\boldsymbol{A}^*\boldsymbol{A}$ 与 $\boldsymbol{A}\boldsymbol{A}^*$ 的非零特征值相同，从而奇异值也可由 $\boldsymbol{A}\boldsymbol{A}^*$ 定义。

??? note "习题答案"
    **1.** 若 $\boldsymbol{H}=\boldsymbol{H}^*$，则 $\overline{\boldsymbol{x}^*\boldsymbol{H}\boldsymbol{x}}=\boldsymbol{x}^*\boldsymbol{H}^*\boldsymbol{x}=\boldsymbol{x}^*\boldsymbol{H}\boldsymbol{x}$，故为实数。反之设 $\boldsymbol{x}^*\boldsymbol{H}\boldsymbol{x}\in\mathbb{R}$ 对一切 $\boldsymbol{x}$ 成立。写 $\boldsymbol{H}=\boldsymbol{A}+i\boldsymbol{B}$，其中 $\boldsymbol{A}=(\boldsymbol{H}+\boldsymbol{H}^*)/2$、$\boldsymbol{B}=(\boldsymbol{H}-\boldsymbol{H}^*)/(2i)$ 都是 Hermite 矩阵，则 $0=\operatorname{Im}(\boldsymbol{x}^*\boldsymbol{H}\boldsymbol{x})=\boldsymbol{x}^*\boldsymbol{B}\boldsymbol{x}$ 对一切 $\boldsymbol{x}$ 成立；由极化恒等式取 $\boldsymbol{x}$ 与 $\boldsymbol{x}+\boldsymbol{y}$ 得 $\boldsymbol{B}=0$，故 $\boldsymbol{H}=\boldsymbol{A}=\boldsymbol{H}^*$。

    **2.** 由 $\boldsymbol{U}^*\boldsymbol{U}=\boldsymbol{I}$ 得 $|\det\boldsymbol{U}|^2=1$。若 $\boldsymbol{U}\boldsymbol{x}=\lambda\boldsymbol{x}$，则 $\|\boldsymbol{x}\|^2=|\lambda|^2\|\boldsymbol{x}\|^2$，故 $|\lambda|=1$。若 $\boldsymbol{U}^*=\boldsymbol{U}$，则 $\boldsymbol{U}^2=\boldsymbol{U}^*\boldsymbol{U}=\boldsymbol{I}$；此时特征值满足 $\lambda^2=1$，故为 $\pm1$。

    **3.** 设 $\boldsymbol{A}^*\boldsymbol{A}\boldsymbol{x}=\lambda\boldsymbol{x}$，$\lambda\ne0$。因 $\lambda\ne0$ 知 $\boldsymbol{x}\ne\boldsymbol{0}$，令 $\boldsymbol{y}=\boldsymbol{A}\boldsymbol{x}\ne\boldsymbol{0}$，则 $\boldsymbol{A}\boldsymbol{A}^*\boldsymbol{y}=\boldsymbol{A}(\boldsymbol{A}^*\boldsymbol{A}\boldsymbol{x})=\lambda\boldsymbol{A}\boldsymbol{x}=\lambda\boldsymbol{y}$，故 $\lambda$ 也是 $\boldsymbol{A}\boldsymbol{A}^*$ 的特征值。把 $\boldsymbol{A}$ 换成 $\boldsymbol{A}^*$ 即得反向包含，故结论成立。

## 相关页面

- 前置基础：[向量空间与基](axler-vector-spaces.md)、[线性映射与矩阵](axler-linear-maps.md)、[内积空间与谱定理](axler-inner-product.md)
- 实矩阵形式：[正交矩阵与 QR 分解](orthogonal-matrix-qr.md)
- Hermite 型一般理论：[双线性函数、辛形式与 Hermite 型](bilinear-forms.md)
- 数值应用：[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)、[正交变换与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)、[最小二乘问题](../numerical-linear-algebra/least-squares.md)
- 正定性与最优化：[凸函数](../opt/convex-functions.md)
