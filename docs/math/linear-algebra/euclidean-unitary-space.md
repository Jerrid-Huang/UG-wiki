# 欧氏空间与酉空间

实数域上内积是对称、正定的二元函数，它给出长度与夹角；复数域上必须把对称性换成共轭对称，长度才保持为正，于是得到酉空间。本页以矩阵语言整理内积、标准正交基与伴随，证明复 Schur 三角化与正规矩阵的谱定理，并由此得到 Hermite 矩阵的正定性判别与奇异值分解。

!!! tip "前置与后续"
    前置：[内积空间与谱定理](axler-inner-product.md)（内积、Gram–Schmidt 与谱定理）与[线性映射与矩阵](axler-linear-maps.md)（矩阵表示）。后续：实矩阵的正交形式见[正交矩阵与 QR 分解](orthogonal-matrix-qr.md)；Hermite 型的一般理论见[双线性函数、辛形式与 Hermite 型](bilinear-forms.md)。

## 1. 欧氏空间与酉空间

内积把长度与正交关系抽象出来，实、复两种情形只差一条共轭。

!!! abstract "定义 1.1（内积、欧氏空间与酉空间）"
    设 $V$ 是 $\mathbb{F}$（$\mathbb{F}=\mathbb{R}$ 或 $\mathbb{C}$）上的向量空间，$\langle\cdot,\cdot\rangle:V\times V\to\mathbb{F}$ 满足：

    - 对第一变量线性：$\langle\lambda\boldsymbol{u}+\boldsymbol{v},\boldsymbol{w}\rangle=\lambda\langle\boldsymbol{u},\boldsymbol{w}\rangle+\langle\boldsymbol{v},\boldsymbol{w}\rangle$；
    - 共轭对称：$\langle\boldsymbol{u},\boldsymbol{v}\rangle=\overline{\langle\boldsymbol{v},\boldsymbol{u}\rangle}$；
    - 正定：$\langle\boldsymbol{v},\boldsymbol{v}\rangle\ge0$，且 $\langle\boldsymbol{v},\boldsymbol{v}\rangle=0$ 当且仅当 $\boldsymbol{v}=\boldsymbol{0}$。

    则称它为 $V$ 上的**内积**（inner product），称 $(V,\langle\cdot,\cdot\rangle)$ 为**欧氏空间**（Euclidean space，$\mathbb{F}=\mathbb{R}$）或**酉空间**（unitary space，$\mathbb{F}=\mathbb{C}$）。由前两条得 $\langle\boldsymbol{u},\lambda\boldsymbol{v}\rangle=\bar\lambda\langle\boldsymbol{u},\boldsymbol{v}\rangle$。定义范数 $\|\boldsymbol{v}\|=\sqrt{\langle\boldsymbol{v},\boldsymbol{v}\rangle}$；若 $\langle\boldsymbol{u},\boldsymbol{v}\rangle=0$，称 $\boldsymbol{u},\boldsymbol{v}$ **正交**（orthogonal）。

实情形共轭对称即对称性，内积对两个变量都线性。$\mathbb{R}^n$ 的标准内积 $\sum x_iy_i$、$\mathbb{C}^n$ 的 $\sum x_i\bar y_i$、$[a,b]$ 上连续函数空间的内积 $\int_a^b f\bar g$ 与 $\mathbb{C}^{m\times n}$ 上取 $\langle\boldsymbol{X},\boldsymbol{Y}\rangle=\operatorname{tr}(\boldsymbol{Y}^*\boldsymbol{X})$（$\boldsymbol{Y}^*$ 为共轭转置）都是内积；内积取定后，正交与范数才有确定含义。

!!! abstract "定理 1.1（Cauchy–Schwarz 不等式）"
    对 $V$ 中任意 $\boldsymbol{u},\boldsymbol{v}$，有 $|\langle\boldsymbol{u},\boldsymbol{v}\rangle|\le\|\boldsymbol{u}\|\|\boldsymbol{v}\|$，等号成立当且仅当 $\boldsymbol{u},\boldsymbol{v}$ 线性相关。

??? note "证明"
    **要证**：不等式成立，且等号条件为 $\boldsymbol{u},\boldsymbol{v}$ 线性相关。

    **已知**：定义 1.1；$\|\boldsymbol{v}\|^2=\langle\boldsymbol{v},\boldsymbol{v}\rangle$。

    **第一步（$\boldsymbol{v}=\boldsymbol{0}$）**：两端都为 $0$，且 $\boldsymbol{0}$ 与任意向量线性相关。

    **第二步（正交分解）**：设 $\boldsymbol{v}\ne\boldsymbol{0}$，令 $t=\langle\boldsymbol{u},\boldsymbol{v}\rangle/\|\boldsymbol{v}\|^2$、$\boldsymbol{w}=\boldsymbol{u}-t\boldsymbol{v}$。则 $\langle\boldsymbol{w},\boldsymbol{v}\rangle=\langle\boldsymbol{u},\boldsymbol{v}\rangle-t\|\boldsymbol{v}\|^2=0$。

    **第三步（展开范数）**：由 $\boldsymbol{u}=t\boldsymbol{v}+\boldsymbol{w}$ 与 $\boldsymbol{w}\perp\boldsymbol{v}$，

    $$\|\boldsymbol{u}\|^2=|t|^2\|\boldsymbol{v}\|^2+\|\boldsymbol{w}\|^2=\frac{|\langle\boldsymbol{u},\boldsymbol{v}\rangle|^2}{\|\boldsymbol{v}\|^2}+\|\boldsymbol{w}\|^2\ge\frac{|\langle\boldsymbol{u},\boldsymbol{v}\rangle|^2}{\|\boldsymbol{v}\|^2}.$$

    **结论**：两边乘 $\|\boldsymbol{v}\|^2$ 再开方即得不等式；等号成立当且仅当 $\boldsymbol{w}=\boldsymbol{0}$，即 $\boldsymbol{u}=t\boldsymbol{v}$，两者线性相关。$\square$

由 Cauchy–Schwarz 不等式可得三角不等式 $\|\boldsymbol{u}+\boldsymbol{v}\|\le\|\boldsymbol{u}\|+\|\boldsymbol{v}\|$；实情形由极化恒等式 $\|\boldsymbol{u}+\boldsymbol{v}\|^2-\|\boldsymbol{u}-\boldsymbol{v}\|^2=4\langle\boldsymbol{u},\boldsymbol{v}\rangle$，内积由范数唯一确定。

## 2. 标准正交基与 Gram–Schmidt

标准正交基使坐标计算化为内积计算。

!!! abstract "定义 2.1（标准正交基）"
    若 $V$ 中的向量组 $\boldsymbol{e}_1,\dots,\boldsymbol{e}_n$ 两两正交且 $\|\boldsymbol{e}_i\|=1$，则称它为标准正交组；若它还是 $V$ 的一组基，则称为**标准正交基**（orthonormal basis）。

在标准正交基 $\boldsymbol{e}_1,\dots,\boldsymbol{e}_n$ 下，每个 $\boldsymbol{v}\in V$ 唯一写成

$$\boldsymbol{v}=\sum_{i=1}^n\langle\boldsymbol{v},\boldsymbol{e}_i\rangle\boldsymbol{e}_i,\qquad\|\boldsymbol{v}\|^2=\sum_{i=1}^n|\langle\boldsymbol{v},\boldsymbol{e}_i\rangle|^2.$$

对线性无关组 $\boldsymbol{v}_1,\dots,\boldsymbol{v}_m$，Gram–Schmidt 正交化令 $\boldsymbol{f}_1=\boldsymbol{v}_1$，对 $k\ge2$ 令 $\boldsymbol{f}_k=\boldsymbol{v}_k-\sum_{i<k}\frac{\langle\boldsymbol{v}_k,\boldsymbol{f}_i\rangle}{\|\boldsymbol{f}_i\|^2}\boldsymbol{f}_i$、$\boldsymbol{e}_k=\boldsymbol{f}_k/\|\boldsymbol{f}_k\|$，得到的标准正交组与 $\boldsymbol{v}_1,\dots,\boldsymbol{v}_m$ 张成同一子空间，证明见[内积空间与谱定理](axler-inner-product.md)的定理 2.1。取 $m=n=\dim V$ 即得标准正交基，故有限维内积空间必有标准正交基；有限维空间中任意标准正交组都可扩充为标准正交基。

## 3. 伴随、自伴与正规算子

伴随把算子的作用转移到内积的另一个变量上；自伴、斜自伴与正规性由伴随的等式定义。

!!! abstract "定义 3.1（伴随）"
    设 $V,W$ 是有限维内积空间，$T\in\mathcal{L}(V,W)$。存在唯一 $T^*\in\mathcal{L}(W,V)$ 使

    $$\langle T\boldsymbol{v},\boldsymbol{w}\rangle=\langle\boldsymbol{v},T^*\boldsymbol{w}\rangle\qquad(\boldsymbol{v}\in V,\ \boldsymbol{w}\in W),$$

    称 $T^*$ 为 $T$ 的**伴随**（adjoint）。在标准正交基下，$T^*$ 的矩阵是 $T$ 的矩阵的共轭转置；实情形即转置。矩阵的共轭转置也记作 $\boldsymbol{A}^*$。

对同空间的线性映射 $S,T$ 有 $(S+T)^*=S^*+T^*$，且 $(\lambda T)^*=\bar\lambda T^*$、$(T^*)^*=T$，对可复合的 $S,T$ 有 $(ST)^*=T^*S^*$。

!!! abstract "定义 3.2（自伴、斜自伴与正规算子）"
    设 $T\in\mathcal{L}(V)$。若 $T^*=T$，称 $T$ **自伴**（self-adjoint）；若 $T^*=-T$，称**斜自伴**（skew-adjoint）；若 $T^*T=TT^*$，称**正规**（normal）。在标准正交基下，这三类算子的矩阵分别满足 $\boldsymbol{A}^*=\boldsymbol{A}$、$\boldsymbol{A}^*=-\boldsymbol{A}$、$\boldsymbol{A}^*\boldsymbol{A}=\boldsymbol{A}\boldsymbol{A}^*$。满足 $\boldsymbol{A}^*=\boldsymbol{A}$ 的复矩阵称为**Hermite 矩阵**（Hermitian matrix），实情形即对称矩阵；满足 $\boldsymbol{A}^*=-\boldsymbol{A}$ 的复矩阵称为**反 Hermite 矩阵**；满足 $\boldsymbol{A}^*\boldsymbol{A}=\boldsymbol{A}\boldsymbol{A}^*$ 的矩阵称为**正规矩阵**（normal matrix）。

## 4. 正交变换与酉算子

保持内积（等价地保持长度）的算子给出内积空间的自同构；实情形是正交变换，复情形是酉算子。

!!! abstract "定义 4.1（正交变换、酉算子与酉矩阵）"
    设 $V$ 为欧氏空间或酉空间，$T\in\mathcal{L}(V)$。若 $T^*T=TT^*=I$，则称 $T$ 为**酉算子**（unitary operator）；实情形称为**正交变换**（orthogonal transformation）。在标准正交基下，它们的矩阵满足 $\boldsymbol{U}^*\boldsymbol{U}=\boldsymbol{I}$（实情形 $\boldsymbol{U}^{\mathrm T}\boldsymbol{U}=\boldsymbol{I}$），分别称为**酉矩阵**（unitary matrix）与**正交矩阵**（orthogonal matrix）；这等价于矩阵的列（行）向量构成标准正交基。

由定义，$T$ 为酉算子当且仅当 $\langle T\boldsymbol{u},T\boldsymbol{v}\rangle=\langle\boldsymbol{u},\boldsymbol{v}\rangle$ 对一切 $\boldsymbol{u},\boldsymbol{v}$ 成立，也当且仅当 $\|T\boldsymbol{v}\|=\|\boldsymbol{v}\|$ 对一切 $\boldsymbol{v}$ 成立。酉矩阵可逆且 $\boldsymbol{U}^{-1}=\boldsymbol{U}^*$，$|\det\boldsymbol{U}|=1$；正交矩阵的完整刻画与实对称谱定理见[正交矩阵与 QR 分解](orthogonal-matrix-qr.md)。

!!! abstract "定义 4.2（正交相似与酉相似）"
    设 $\boldsymbol{A},\boldsymbol{B}\in\mathbb{R}^{n\times n}$。若存在正交矩阵 $\boldsymbol{Q}$ 使 $\boldsymbol{B}=\boldsymbol{Q}^{\mathrm T}\boldsymbol{A}\boldsymbol{Q}$，称 $\boldsymbol{A},\boldsymbol{B}$ **正交相似**（orthogonally similar）。设 $\boldsymbol{A},\boldsymbol{B}\in\mathbb{C}^{n\times n}$。若存在酉矩阵 $\boldsymbol{U}$ 使 $\boldsymbol{B}=\boldsymbol{U}^*\boldsymbol{A}\boldsymbol{U}$，称**酉相似**（unitarily similar）。同一线性变换在两组标准正交基下的矩阵是一个正交相似或酉相似关系。

## 5. 复 Schur 三角化与正规矩阵的谱定理

酉相似保持特征值，但一般复矩阵不能酉对角化；Schur 三角化把任意复矩阵化为上三角，其对角元恰为特征值。正规矩阵恰是能酉对角化的矩阵。

!!! abstract "定理 5.1（复 Schur 三角化）"
    设 $\boldsymbol{A}\in\mathbb{C}^{n\times n}$。则存在酉矩阵 $\boldsymbol{U}$ 使 $\boldsymbol{U}^*\boldsymbol{A}\boldsymbol{U}$ 为上三角矩阵，其对角元恰为 $\boldsymbol{A}$ 的特征值。

??? note "证明"
    **要证**：存在酉矩阵 $\boldsymbol{U}$ 使 $\boldsymbol{U}^*\boldsymbol{A}\boldsymbol{U}$ 上三角，且对角元为 $\boldsymbol{A}$ 的特征值。

    **已知**：$\mathbb{C}$ 上特征多项式分裂，故 $\boldsymbol{A}$ 有特征值；由第 2 节，任意标准正交组可扩充为标准正交基；相似矩阵特征值相同，上三角矩阵的对角元即特征值。

    **第一步（降为低阶块）**：取单位特征向量 $\boldsymbol{u}_1$，$\boldsymbol{A}\boldsymbol{u}_1=\lambda_1\boldsymbol{u}_1$，扩充为标准正交基并令 $\boldsymbol{U}_1=(\boldsymbol{u}_1\ \cdots\ \boldsymbol{u}_n)$。对 $i\ge2$，$\boldsymbol{u}_i^*\boldsymbol{A}\boldsymbol{u}_1=\lambda_1\boldsymbol{u}_i^*\boldsymbol{u}_1=0$，故

    $$\boldsymbol{U}_1^*\boldsymbol{A}\boldsymbol{U}_1=\begin{pmatrix}\lambda_1&*\\\boldsymbol{0}&\boldsymbol{B}\end{pmatrix}.$$

    **第二步（归纳）**：$n=1$ 时无需操作。设结论对 $n-1$ 阶成立，对 $\boldsymbol{B}$ 取 $n-1$ 阶酉矩阵 $\boldsymbol{V}$ 使 $\boldsymbol{V}^*\boldsymbol{B}\boldsymbol{V}$ 上三角。令 $\boldsymbol{U}=\boldsymbol{U}_1\operatorname{diag}(1,\boldsymbol{V})$，则 $\boldsymbol{U}$ 酉且 $\boldsymbol{U}^*\boldsymbol{A}\boldsymbol{U}$ 上三角。

    **结论**：对角元依次为 $\lambda_1$ 与 $\boldsymbol{B}$ 的特征值，合起来恰为 $\boldsymbol{A}$ 的特征值。$\square$

!!! abstract "定理 5.2（正规矩阵的谱定理）"
    设 $\boldsymbol{A}\in\mathbb{C}^{n\times n}$。则 $\boldsymbol{A}$ 正规当且仅当存在酉矩阵 $\boldsymbol{U}$ 使 $\boldsymbol{U}^*\boldsymbol{A}\boldsymbol{U}$ 为对角矩阵，且对角元恰为 $\boldsymbol{A}$ 的特征值。

??? note "证明"
    **要证**：$\boldsymbol{A}$ 正规当且仅当可酉对角化，且对角元为特征值。

    **已知**：定理 5.1；$\boldsymbol{A}$ 正规即 $\boldsymbol{A}^*\boldsymbol{A}=\boldsymbol{A}\boldsymbol{A}^*$；相似矩阵特征值相同。

    **第一步（可酉对角化推出正规）**：若 $\boldsymbol{U}^*\boldsymbol{A}\boldsymbol{U}=\boldsymbol{D}$ 为对角矩阵，则 $\boldsymbol{D}^*\boldsymbol{D}=\boldsymbol{D}\boldsymbol{D}^*$，且

    $$\boldsymbol{U}^*\boldsymbol{A}^*\boldsymbol{A}\boldsymbol{U}=\boldsymbol{D}^*\boldsymbol{D}=\boldsymbol{D}\boldsymbol{D}^*=\boldsymbol{U}^*\boldsymbol{A}\boldsymbol{A}^*\boldsymbol{U},$$

    左乘 $\boldsymbol{U}$、右乘 $\boldsymbol{U}^*$ 得 $\boldsymbol{A}^*\boldsymbol{A}=\boldsymbol{A}\boldsymbol{A}^*$。

    **第二步（正规推出可酉对角化）**：由定理 5.1 取 $\boldsymbol{U}$ 使 $\boldsymbol{T}=\boldsymbol{U}^*\boldsymbol{A}\boldsymbol{U}$ 上三角。由 $\boldsymbol{A}$ 正规得 $\boldsymbol{T}^*\boldsymbol{T}=\boldsymbol{T}\boldsymbol{T}^*$，比较 $(1,1)$ 元：$(\boldsymbol{T}^*\boldsymbol{T})_{11}=|t_{11}|^2$，$(\boldsymbol{T}\boldsymbol{T}^*)_{11}=\sum_{k=1}^n|t_{1k}|^2$，故 $t_{12}=\dots=t_{1n}=0$。于是 $\boldsymbol{T}=\operatorname{diag}(t_{11},\boldsymbol{T}_1)$，其中 $\boldsymbol{T}_1$ 仍上三角且正规；对 $\boldsymbol{T}_1$ 重复论证，最终 $\boldsymbol{T}$ 为对角矩阵。

    **结论**：两个方向成立，且对角元为特征值。$\square$

由定理 5.2，Hermite 矩阵的特征值全为实数，反 Hermite 矩阵的特征值为纯虚数，酉矩阵的特征值为单位复数；它们分别在酉相似下对角化为实对角、纯虚对角与单位模对角矩阵。实对称矩阵的正交相似对角化见[正交矩阵与 QR 分解](orthogonal-matrix-qr.md)，实正规矩阵的正交标准形同理。

## 6. Hermite 型、正定性与奇异值分解

Hermite 矩阵是实对称矩阵在复域上的对应，它给出 Hermite 型；正定 Hermite 矩阵定义内积，而 $\boldsymbol{A}^*\boldsymbol{A}$ 的正特征值给出奇异值。

!!! abstract "定义 6.1（Hermite 型与正定性）"
    设 $\boldsymbol{H}\in\mathbb{C}^{n\times n}$ 为 Hermite 矩阵。函数 $h(\boldsymbol{x})=\boldsymbol{x}^*\boldsymbol{H}\boldsymbol{x}$ 称为 $\boldsymbol{H}$ 的 **Hermite 型**（Hermitian form），它取值于 $\mathbb{R}$。若 $h(\boldsymbol{x})\ge0$ 对一切 $\boldsymbol{x}$ 成立，称 $\boldsymbol{H}$（及 $h$）**半正定**（positive semidefinite）；若 $\boldsymbol{x}\ne\boldsymbol{0}$ 时 $h(\boldsymbol{x})>0$，称其**正定**（positive definite）。

对酉空间的一组基 $\boldsymbol{e}_1,\dots,\boldsymbol{e}_n$，Gram 矩阵 $(\langle\boldsymbol{e}_i,\boldsymbol{e}_j\rangle)$ 是正定 Hermite 矩阵；反之任一正定 Hermite 矩阵都可以作为某个内积在给定基下的 Gram 矩阵。

!!! abstract "定理 6.1（正定 Hermite 矩阵的刻画）"
    设 $\boldsymbol{H}\in\mathbb{C}^{n\times n}$ 为 Hermite 矩阵。下列条件等价：
    (1) $\boldsymbol{H}$ 正定；
    (2) $\boldsymbol{H}$ 的全部特征值都是正数；
    (3) 存在可逆矩阵 $\boldsymbol{P}$ 使 $\boldsymbol{H}=\boldsymbol{P}^*\boldsymbol{P}$。

??? note "证明"
    **要证**：上述三个条件等价。

    **已知**：$\boldsymbol{H}$ 是 Hermite 矩阵，故正规；由定理 5.2 存在酉矩阵 $\boldsymbol{U}$ 与实对角矩阵 $\boldsymbol{D}=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$ 使 $\boldsymbol{H}=\boldsymbol{U}^*\boldsymbol{D}\boldsymbol{U}$。

    **第一步（正定性化为特征值符号）**：对 $\boldsymbol{x}\in\mathbb{C}^n$ 令 $\boldsymbol{y}=\boldsymbol{U}\boldsymbol{x}$，则 $\boldsymbol{x}\ne\boldsymbol{0}$ 当且仅当 $\boldsymbol{y}\ne\boldsymbol{0}$，且 $\boldsymbol{x}^*\boldsymbol{H}\boldsymbol{x}=\sum_{i=1}^n\lambda_i|y_i|^2$。故 $\boldsymbol{H}$ 正定当且仅当所有 $\lambda_i>0$，即 (1) 与 (2) 等价。

    **第二步（平方分解）**：若所有 $\lambda_i>0$，令 $\boldsymbol{P}=\boldsymbol{D}^{1/2}\boldsymbol{U}$，则 $\boldsymbol{P}$ 可逆且 $\boldsymbol{P}^*\boldsymbol{P}=\boldsymbol{U}^*\boldsymbol{D}\boldsymbol{U}=\boldsymbol{H}$，故 (2) 推出 (3)。反之若 $\boldsymbol{H}=\boldsymbol{P}^*\boldsymbol{P}$ 且 $\boldsymbol{P}$ 可逆，则 $\boldsymbol{x}^*\boldsymbol{H}\boldsymbol{x}=\|\boldsymbol{P}\boldsymbol{x}\|^2>0$ 对 $\boldsymbol{x}\ne\boldsymbol{0}$ 成立，故 (3) 推出 (1)。

    **结论**：三个条件等价。$\square$

!!! abstract "定义 6.2（奇异值）"
    设 $\boldsymbol{A}\in\mathbb{C}^{m\times n}$，$r=\operatorname{rank}\boldsymbol{A}$。矩阵 $\boldsymbol{A}^*\boldsymbol{A}$ 是半正定 Hermite 矩阵（$\boldsymbol{x}^*\boldsymbol{A}^*\boldsymbol{A}\boldsymbol{x}=\|\boldsymbol{A}\boldsymbol{x}\|^2$），由定理 5.2 它可酉对角化；又 $\operatorname{rank}(\boldsymbol{A}^*\boldsymbol{A})=\operatorname{rank}\boldsymbol{A}=r$，故其正特征值恰有 $r$ 个（计重数）。将它们记为 $s_1^2\ge\dots\ge s_r^2>0$，称 $s_i=\sqrt{s_i^2}$ 为 $\boldsymbol{A}$ 的**奇异值**（singular value）。

!!! abstract "定理 6.2（奇异值分解）"
    设 $\boldsymbol{A}\in\mathbb{C}^{m\times n}$ 的正奇异值为 $s_1\ge\dots\ge s_r>0$。则存在酉矩阵 $\boldsymbol{U}\in\mathbb{C}^{m\times m}$、$\boldsymbol{V}\in\mathbb{C}^{n\times n}$ 使

    $$\boldsymbol{A}=\boldsymbol{U}\begin{pmatrix}\boldsymbol{\Sigma}&\boldsymbol{0}\\\boldsymbol{0}&\boldsymbol{0}\end{pmatrix}\boldsymbol{V}^*,\qquad\boldsymbol{\Sigma}=\operatorname{diag}(s_1,\dots,s_r).$$

??? note "证明"
    **要证**：存在酉矩阵 $\boldsymbol{U},\boldsymbol{V}$ 使 $\boldsymbol{A}$ 有上述分解。

    **已知**：$\boldsymbol{A}^*\boldsymbol{A}$ 是半正定 Hermite 矩阵且秩为 $r$，由定理 5.2 存在酉矩阵 $\boldsymbol{V}\in\mathbb{C}^{n\times n}$ 使 $\boldsymbol{A}^*\boldsymbol{A}=\boldsymbol{V}\operatorname{diag}(s_1^2,\dots,s_r^2,0,\dots,0)\boldsymbol{V}^*$；记 $\boldsymbol{v}_1,\dots,\boldsymbol{v}_n$ 为 $\boldsymbol{V}$ 的列。

    **第一步（构造左侧标准正交组）**：对 $1\le i\le r$ 令 $\boldsymbol{u}_i=\boldsymbol{A}\boldsymbol{v}_i/s_i$。当 $i,j\le r$ 时 $\boldsymbol{u}_i^*\boldsymbol{u}_j=\frac{\boldsymbol{v}_i^*\boldsymbol{A}^*\boldsymbol{A}\boldsymbol{v}_j}{s_is_j}$ 在 $i=j$ 时为 $1$、在 $i\ne j$ 时为 $0$；当 $j>r$ 时 $\boldsymbol{A}^*\boldsymbol{A}\boldsymbol{v}_j=\boldsymbol{0}$，故 $\|\boldsymbol{A}\boldsymbol{v}_j\|^2=0$，即 $\boldsymbol{A}\boldsymbol{v}_j=\boldsymbol{0}$。

    **第二步（扩充并写出矩阵等式）**：将 $\boldsymbol{u}_1,\dots,\boldsymbol{u}_r$ 扩充为 $\mathbb{C}^m$ 的标准正交基并令 $\boldsymbol{U}=(\boldsymbol{u}_1\ \cdots\ \boldsymbol{u}_m)$，则 $\boldsymbol{U}$ 酉，且由 $\boldsymbol{A}\boldsymbol{v}_i=s_i\boldsymbol{u}_i$（$i\le r$）、$\boldsymbol{A}\boldsymbol{v}_i=\boldsymbol{0}$（$i>r$）得

    $$\boldsymbol{A}\boldsymbol{V}=\boldsymbol{U}\begin{pmatrix}\boldsymbol{\Sigma}&\boldsymbol{0}\\\boldsymbol{0}&\boldsymbol{0}\end{pmatrix}.$$

    **结论**：右乘 $\boldsymbol{V}^*$ 即得 $\boldsymbol{A}=\boldsymbol{U}\begin{pmatrix}\boldsymbol{\Sigma}&\boldsymbol{0}\\\boldsymbol{0}&\boldsymbol{0}\end{pmatrix}\boldsymbol{V}^*$。$\square$

若存在相应阶数的酉矩阵 $\boldsymbol{U},\boldsymbol{V}$ 使 $\boldsymbol{B}=\boldsymbol{U}^*\boldsymbol{A}\boldsymbol{V}$，称 $\boldsymbol{A},\boldsymbol{B}$ 酉相抵；上述标准形说明正奇异值是酉相抵下的完全不变量。

## 例题

!!! example "例 1.1（复内积空间中的 Gram–Schmidt）"
    在 $\mathbb{C}^2$ 的标准内积 $\langle\boldsymbol{x},\boldsymbol{y}\rangle=x_1\bar y_1+x_2\bar y_2$ 下，将 $\boldsymbol{v}_1=(1,1)$、$\boldsymbol{v}_2=(1,i)$ 标准正交化。

??? note "解答"
    **目标**：按定义逐步正交化。

    **第一步**：$\|\boldsymbol{v}_1\|^2=2$，取 $\boldsymbol{e}_1=\frac1{\sqrt2}(1,1)$；$\langle\boldsymbol{v}_2,\boldsymbol{e}_1\rangle=\frac{1+i}{\sqrt2}$。

    **第二步**：$\boldsymbol{f}_2=\boldsymbol{v}_2-\langle\boldsymbol{v}_2,\boldsymbol{e}_1\rangle\boldsymbol{e}_1=(1,i)-\frac{1+i}{2}(1,1)=\frac{1-i}{2}(1,-1)$，且 $\|\boldsymbol{f}_2\|=1$。

    **第三步**：取 $\boldsymbol{e}_2=\boldsymbol{f}_2=\frac{1-i}{2}(1,-1)$，容易验证 $\langle\boldsymbol{e}_1,\boldsymbol{e}_2\rangle=0$。

    **结论**：$\boldsymbol{e}_1=\frac1{\sqrt2}(1,1)$、$\boldsymbol{e}_2=\frac{1-i}{2}(1,-1)$ 即所求标准正交基。$\square$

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
2. 设 $\boldsymbol{A}\in\mathbb{C}^{m\times n}$。证明 $\boldsymbol{A}^*\boldsymbol{A}$ 与 $\boldsymbol{A}\boldsymbol{A}^*$ 的非零特征值（计重数）相同，从而奇异值也可由 $\boldsymbol{A}\boldsymbol{A}^*$ 定义。

??? note "习题答案"
    **1.** 若 $\boldsymbol{H}=\boldsymbol{H}^*$，则 $\overline{\boldsymbol{x}^*\boldsymbol{H}\boldsymbol{x}}=\boldsymbol{x}^*\boldsymbol{H}^*\boldsymbol{x}=\boldsymbol{x}^*\boldsymbol{H}\boldsymbol{x}$，故为实数。反之设 $\boldsymbol{x}^*\boldsymbol{H}\boldsymbol{x}\in\mathbb{R}$ 对一切 $\boldsymbol{x}$ 成立，写 $\boldsymbol{H}=\boldsymbol{A}+i\boldsymbol{B}$，其中 $\boldsymbol{A}=(\boldsymbol{H}+\boldsymbol{H}^*)/2$、$\boldsymbol{B}=(\boldsymbol{H}-\boldsymbol{H}^*)/(2i)$ 都是 Hermite 矩阵，则 $0=\operatorname{Im}(\boldsymbol{x}^*\boldsymbol{H}\boldsymbol{x})=\boldsymbol{x}^*\boldsymbol{B}\boldsymbol{x}$ 对一切 $\boldsymbol{x}$ 成立；对 $\boldsymbol{x}$ 与 $\boldsymbol{x}+\boldsymbol{y}$ 使用极化恒等式得 $\boldsymbol{B}=\boldsymbol{0}$，故 $\boldsymbol{H}=\boldsymbol{A}=\boldsymbol{H}^*$。

    **2.** 设 $\boldsymbol{A}^*\boldsymbol{A}\boldsymbol{x}=\lambda\boldsymbol{x}$，$\lambda\ne0$。则 $\boldsymbol{x}\ne\boldsymbol{0}$，令 $\boldsymbol{y}=\boldsymbol{A}\boldsymbol{x}\ne\boldsymbol{0}$，则 $\boldsymbol{A}\boldsymbol{A}^*\boldsymbol{y}=\boldsymbol{A}(\boldsymbol{A}^*\boldsymbol{A}\boldsymbol{x})=\lambda\boldsymbol{A}\boldsymbol{x}=\lambda\boldsymbol{y}$，故 $\lambda$ 也是 $\boldsymbol{A}\boldsymbol{A}^*$ 的特征值。映射 $\boldsymbol{x}\mapsto\boldsymbol{A}\boldsymbol{x}$ 是 $\boldsymbol{A}^*\boldsymbol{A}$ 的 $\lambda$-特征子空间到 $\boldsymbol{A}\boldsymbol{A}^*$ 的 $\lambda$-特征子空间的单射（若 $\boldsymbol{A}\boldsymbol{x}=\boldsymbol{0}$，则 $\lambda\boldsymbol{x}=\boldsymbol{A}^*\boldsymbol{A}\boldsymbol{x}=\boldsymbol{0}$），映射 $\boldsymbol{y}\mapsto\boldsymbol{A}^*\boldsymbol{y}$ 反之亦然，故两个特征子空间维数相同；把 $\boldsymbol{A}$ 换成 $\boldsymbol{A}^*$ 得反向包含，从而非零特征值（计重数）相同。

## 相关页面

- 先修：[向量空间与基](axler-vector-spaces.md)、[线性映射与矩阵](axler-linear-maps.md)、[内积空间与谱定理](axler-inner-product.md)
- 本页对照：[正交矩阵与 QR 分解](orthogonal-matrix-qr.md)、[双线性函数、辛形式与 Hermite 型](bilinear-forms.md)
- 数值实现：[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)、[正交变换与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)、[最小二乘问题](../numerical-linear-algebra/least-squares.md)
- 推广与应用：[凸函数](../opt/convex-functions.md)
