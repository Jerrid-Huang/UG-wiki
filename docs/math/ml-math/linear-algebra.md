# 线性代数与矩阵分解

机器学习里的对象几乎都是向量与矩阵：样本按行叠成矩阵，参数按列排成向量，训练、压缩与降维多半是「换一组更合适的基」。这一页按「基与矩阵 → 内积与正交 → 正交投影 → 特征值与谱定理 → 奇异值分解（singular value decomposition，SVD）与低秩近似 → 分解速查」走一遍：先固定基与矩阵，再用内积得到投影与谱分解，最后用 SVD 解释低秩近似。这里只保留机器学习用到的形式，严格处理见[向量空间与基](../linear-algebra/axler-vector-spaces.md)、[线性映射与矩阵](../linear-algebra/axler-linear-maps.md)与[内积空间与谱定理](../linear-algebra/axler-inner-product.md)。

!!! tip "前置与后续"
    前置：向量空间与基见[向量空间与基](../linear-algebra/axler-vector-spaces.md)；矩阵运算与线性方程组见[线性映射与矩阵](../linear-algebra/axler-linear-maps.md)；本子模块的地图见[机器学习数学基础](index.md)。
    后续：范数、旋转与行列式见[解析几何与几何变换](analytic-geometry.md)；SVD 算法与伪逆见[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)；协方差谱分解见[概率、分布与推断](probability-distributions.md)；二次型见[凸函数](../opt/convex-functions.md)。

## 1. 向量空间、基与线性映射的矩阵表示

有限维线性代数都在坐标里计算，而坐标只有选定基才有意义。把线性映射写成矩阵后，换基就是左右乘；同一映射在不同基下的矩阵只差一次相似变换。

!!! abstract "定义 1.1（向量空间与基）"
    实向量空间（vector space）是集合 $V$ 连同满足向量空间公理的加法与数乘。向量组**线性无关**（linearly independent）指 $\sum_i c_i\boldsymbol{v}_i=\boldsymbol{0}$ 只有零解；张成 $V$ 的线性无关组称为**基**（basis），其元素个数 $n$ 称为 $V$ 的**维数**（dimension）。$\boldsymbol{x}=\sum_{i=1}^{n}x_i\boldsymbol{b}_i$ 中的 $(x_1,\dots,x_n)^{\top}$ 是 $\boldsymbol{x}$ 在基 $B=(\boldsymbol{b}_1,\dots,\boldsymbol{b}_n)$ 下的**坐标**（coordinate）。

向量与坐标是两个层次。

!!! abstract "定义 1.2（线性映射的矩阵表示）"
    设线性映射（linear map）$\Phi:V\to W$，$B=(\boldsymbol{b}_1,\dots,\boldsymbol{b}_n)$ 与 $C=(\boldsymbol{c}_1,\dots,\boldsymbol{c}_m)$ 是两空间的有序基。把 $\Phi(\boldsymbol{b}_j)=\sum_{i=1}^{m}a_{ij}\boldsymbol{c}_i$ 的系数按列排成 $A_\Phi\in\mathbb{R}^{m\times n}$；记 $\boldsymbol{x}_B$ 为 $\boldsymbol{x}$ 在 $B$ 下的坐标，则 $\Phi(\boldsymbol{x})$ 在 $C$ 下的坐标等于 $A_\Phi\boldsymbol{x}_B$。映射的合成对应矩阵乘法，$\Phi$ 可逆当且仅当 $A_\Phi$ 为可逆方阵。

矩阵是映射在给定基下的坐标表示。

!!! abstract "定理 1.1（基变换与相似矩阵）"
    设 $\tilde B=(\tilde{\boldsymbol{b}}_1,\dots,\tilde{\boldsymbol{b}}_n)$、$\tilde C=(\tilde{\boldsymbol{c}}_1,\dots,\tilde{\boldsymbol{c}}_m)$ 分别是 $V$、$W$ 的另一组有序基；$S$ 的第 $j$ 列是 $\tilde{\boldsymbol{b}}_j$ 在 $B$ 下的坐标，$T$ 的第 $k$ 列是 $\tilde{\boldsymbol{c}}_k$ 在 $C$ 下的坐标。则 $\Phi$ 关于 $(\tilde B,\tilde C)$ 的矩阵是

    $$\tilde A_\Phi=T^{-1}A_\Phi S .$$

    特别地，当 $V=W$ 且 $S=T$ 时 $\tilde A=S^{-1}AS$，此时称 $A$ 与 $\tilde A$ **相似**（similar）。

??? note "证明"
    **要证**：$\tilde A_\Phi=T^{-1}A_\Phi S$，且 $V=W$、$S=T$ 时化为 $\tilde A=S^{-1}AS$。

    **已知**：$A_\Phi$ 的第 $j$ 列是 $\Phi(\boldsymbol{b}_j)$ 在 $C$ 下的坐标；$\tilde{\boldsymbol{b}}_j=\sum_i s_{ij}\boldsymbol{b}_i$；$\boldsymbol{w}_C=T\boldsymbol{w}_{\tilde C}$。

    **第一步（在 $C$ 下计算）**：由线性性，$\Phi(\tilde{\boldsymbol{b}}_j)=\sum_i s_{ij}\Phi(\boldsymbol{b}_i)$，而 $\Phi(\boldsymbol{b}_i)$ 在 $C$ 下的坐标是 $A_\Phi$ 的第 $i$ 列，故 $\Phi(\tilde{\boldsymbol{b}}_j)$ 在 $C$ 下的坐标是 $A_\Phi S$ 的第 $j$ 列。

    **第二步（换到 $\tilde C$ 下并逐列读出）**：由 $\boldsymbol{w}_C=T\boldsymbol{w}_{\tilde C}$，取 $\boldsymbol{w}=\Phi(\tilde{\boldsymbol{b}}_j)$ 得 $\tilde A_\Phi$ 的第 $j$ 列等于 $T^{-1}A_\Phi S$ 的第 $j$ 列；对每个 $j$ 成立，故 $\tilde A_\Phi=T^{-1}A_\Phi S$；$S=T$ 时即 $\tilde A=S^{-1}AS$。

    **结论**：换基就是左乘 $T^{-1}$、右乘 $S$；矩阵不是映射的不变量，但相似关系把同一映射的所有矩阵串成一类。$\square$

相似矩阵是同一条线性映射在不同基下的表示；降维与白化就是选一组让协方差近似对角的基。

## 2. 内积、长度、夹角与正交补

只有线性结构时，「垂直」与「最近」都无处定义。内积把长度、夹角与正交装进同一个双线性函数；正交补把与子空间垂直的方向收成一个子空间。

!!! abstract "定义 2.1（内积、长度、距离与夹角）"
    内积（inner product）$\langle\cdot,\cdot\rangle:V\times V\to\mathbb{R}$ 双线性、对称且正定（$\langle\boldsymbol{x},\boldsymbol{x}\rangle>0$ 对 $\boldsymbol{x}\neq\boldsymbol{0}$）。它导出**范数**（norm）$\|\boldsymbol{x}\|=\sqrt{\langle\boldsymbol{x},\boldsymbol{x}\rangle}$、距离 $d(\boldsymbol{x},\boldsymbol{y})=\|\boldsymbol{x}-\boldsymbol{y}\|$；$\boldsymbol{x}\perp\boldsymbol{y}$ 指 $\langle\boldsymbol{x},\boldsymbol{y}\rangle=0$；夹角 $\omega\in[0,\pi]$ 由 $\cos\omega=\langle\boldsymbol{x},\boldsymbol{y}\rangle/(\|\boldsymbol{x}\|\,\|\boldsymbol{y}\|)$ 确定。

由 Cauchy–Schwarz 不等式 $|\langle\boldsymbol{x},\boldsymbol{y}\rangle|\le\|\boldsymbol{x}\|\,\|\boldsymbol{y}\|$，夹角良定义。

!!! abstract "定理 2.1（正交分解与正交补的维数）"
    设 $U\subseteq V$ 是维数为 $M$ 的子空间（subspace），$U^{\perp}=\{\boldsymbol{v}\in V:\langle\boldsymbol{v},\boldsymbol{u}\rangle=0,\ \forall\boldsymbol{u}\in U\}$ 是它的正交补（orthogonal complement），$\dim V=D$。则 $V=U\oplus U^{\perp}$：每个 $\boldsymbol{x}$ 有唯一分解 $\boldsymbol{x}=\boldsymbol{u}+\boldsymbol{w}$（$\boldsymbol{u}\in U$，$\boldsymbol{w}\in U^{\perp}$），称 $\boldsymbol{u}$ 为 $\boldsymbol{x}$ 在 $U$ 上的**正交投影**（orthogonal projection），且 $\dim U^{\perp}=D-M$。

??? note "证明"
    **要证**：分解的存在性、唯一性，以及 $\dim U^{\perp}=D-M$。

    **已知**：$U$ 有标准正交基 $(\boldsymbol{b}_1,\dots,\boldsymbol{b}_M)$，并可扩充为 $V$ 的标准正交基 $(\boldsymbol{b}_1,\dots,\boldsymbol{b}_D)$（正交化与扩充见[内积空间与谱定理](../linear-algebra/axler-inner-product.md)）。

    **第一步（存在性）**：令 $\boldsymbol{u}=\sum_{m=1}^{M}\langle\boldsymbol{x},\boldsymbol{b}_m\rangle\boldsymbol{b}_m\in U$、$\boldsymbol{w}=\boldsymbol{x}-\boldsymbol{u}$，则 $\langle\boldsymbol{w},\boldsymbol{b}_m\rangle=0$ 对 $m\le M$ 成立，故 $\boldsymbol{w}\perp U$。

    **第二步（唯一性与维数）**：若 $\boldsymbol{x}=\boldsymbol{u}+\boldsymbol{w}=\boldsymbol{u}'+\boldsymbol{w}'$，则 $\boldsymbol{u}-\boldsymbol{u}'=\boldsymbol{w}'-\boldsymbol{w}\in U\cap U^{\perp}$；由正定，$\|\boldsymbol{u}-\boldsymbol{u}'\|^2=\langle\boldsymbol{u}-\boldsymbol{u}',\boldsymbol{w}'-\boldsymbol{w}\rangle=0$，故 $\boldsymbol{u}=\boldsymbol{u}'$、$\boldsymbol{w}=\boldsymbol{w}'$。又第一步给出 $U+U^{\perp}=V$，故 $D=\dim U+\dim U^{\perp}=M+\dim U^{\perp}$。

    **结论**：空间被正交地劈成两半；正交投影 $\boldsymbol{u}$ 存在且唯一，且 $\dim U^{\perp}=D-M$。$\square$

正交分解是最小二乘的起点。

## 3. 正交投影与投影矩阵

给定 $U$ 与 $\boldsymbol{x}$，最近点由「误差与 $U$ 垂直」给出（定理 2.1）；写成矩阵就得到投影矩阵。

!!! abstract "定理 3.1（正交投影矩阵的刻画）"
    设 $P\in\mathbb{R}^{n\times n}$。$P$ 是到某子空间 $U$ 的正交投影当且仅当 $P^{\top}=P$ 且 $P^2=P$；此时 $U=\operatorname{Im}P$、$\ker P=(\operatorname{Im}P)^{\perp}$，且 $\operatorname{tr}P=\dim U$。

??? note "证明"
    **要证**：正交投影必满足 $P^{\top}=P$、$P^2=P$，反之满足两条的矩阵必是到 $\operatorname{Im}P$ 的正交投影，且像、核互为正交补。

    **已知**：定理 2.1 的正交分解；$P$ 在 $\operatorname{Im}P$ 上取恒等。

    **第一步（投影 $\Rightarrow$ 对称与幂等）**：设 $P$ 把 $\boldsymbol{x}=\boldsymbol{u}+\boldsymbol{w}$ 送到 $\boldsymbol{u}$。对任意 $\boldsymbol{y}=\boldsymbol{u}_y+\boldsymbol{w}_y$（$\boldsymbol{u}_y\in U$，$\boldsymbol{w}_y\in U^{\perp}$），$\langle P\boldsymbol{x},\boldsymbol{y}\rangle=\langle\boldsymbol{u},\boldsymbol{u}_y\rangle=\langle\boldsymbol{x},P\boldsymbol{y}\rangle$，故 $P^{\top}=P$；又 $P\boldsymbol{x}\in U$ 而 $P$ 在 $U$ 上取恒等，故 $P^2\boldsymbol{x}=P\boldsymbol{x}$。

    **第二步（反向）**：设 $P^{\top}=P$、$P^2=P$。对 $\boldsymbol{z}\in\ker P$ 与任意 $\boldsymbol{y}$，$\langle P\boldsymbol{y},\boldsymbol{z}\rangle=\langle\boldsymbol{y},P\boldsymbol{z}\rangle=0$，故 $\ker P\subseteq(\operatorname{Im}P)^{\perp}$；反之若 $\boldsymbol{v}\perp\operatorname{Im}P$，则对任意 $\boldsymbol{y}$ 有 $\langle P\boldsymbol{v},\boldsymbol{y}\rangle=\langle\boldsymbol{v},P\boldsymbol{y}\rangle=0$，故 $P\boldsymbol{v}=0$，即 $\boldsymbol{v}\in\ker P$，于是 $\ker P=(\operatorname{Im}P)^{\perp}$。对任意 $\boldsymbol{x}$，$P\boldsymbol{x}\in\operatorname{Im}P$ 且 $\boldsymbol{x}-P\boldsymbol{x}\in\ker P=(\operatorname{Im}P)^{\perp}$，故 $P$ 是到 $\operatorname{Im}P$ 的正交投影。取 $\operatorname{Im}P$ 与 $\ker P$ 的标准正交基，$P$ 在这组基下的对角元为 $1$ 与 $0$，故 $\operatorname{tr}P=\dim\operatorname{Im}P$。

    **结论**：对称性刻画「垂直」，幂等性刻画「投影」；验证投影只需两个代数恒等式。$\square$

!!! abstract "定理 3.2（列满秩矩阵的投影矩阵）"
    设 $A\in\mathbb{R}^{m\times n}$ 列满秩，$U=\operatorname{Im}A$。则 $P=A(A^{\top}A)^{-1}A^{\top}$ 是到 $U$ 的正交投影，且 $\operatorname{tr}P=n$。

??? note "证明"
    **要证**：$P$ 满足定理 3.1 的两条且 $\operatorname{Im}P=\operatorname{Im}A$。

    **已知**：$A$ 列满秩，故 $A^{\top}A$ 可逆（若 $A^{\top}A\boldsymbol{x}=\boldsymbol{0}$，则 $\|A\boldsymbol{x}\|^2=\boldsymbol{x}^{\top}A^{\top}A\boldsymbol{x}=0$，由列满秩得 $\boldsymbol{x}=\boldsymbol{0}$）；定理 3.1。

    **第一步（对称与幂等）**：$A^{\top}A$ 对称，故其逆对称，$P^{\top}=A(A^{\top}A)^{-1}A^{\top}=P$；又 $P^2=A(A^{\top}A)^{-1}(A^{\top}A)(A^{\top}A)^{-1}A^{\top}=A(A^{\top}A)^{-1}A^{\top}=P$。

    **第二步（像空间）**：显然 $\operatorname{Im}P\subseteq\operatorname{Im}A$。反之任取 $\boldsymbol{y}=A\boldsymbol{x}\in\operatorname{Im}A$，$P\boldsymbol{y}=A(A^{\top}A)^{-1}A^{\top}A\boldsymbol{x}=A\boldsymbol{x}=\boldsymbol{y}$，故 $\operatorname{Im}A\subseteq\operatorname{Im}P$，$\operatorname{Im}P=\operatorname{Im}A$。由定理 3.1，$P$ 是到 $U$ 的正交投影，且 $\operatorname{tr}P=\dim U=n$。

    **结论**：列满秩时投影矩阵有显式公式 $P=A(A^{\top}A)^{-1}A^{\top}$；它把任意 $\boldsymbol{x}$ 送到其列空间最近点，这正是最小二乘的拟合值。$\square$

最小二乘的拟合值就是 $\boldsymbol{y}$ 到设计矩阵列空间的投影；列满秩时可直接用定理 3.2 计算 $P\boldsymbol{y}=A(A^{\top}A)^{-1}A^{\top}\boldsymbol{y}$。

## 4. 特征值、谱定理与对角化

投影矩阵在 $\operatorname{Im}P$ 上是恒等、在正交补上是零。把矩阵化简为沿某组坐标轴只做伸缩，是这一节的目标；这样的坐标轴由谱定理给出。

!!! abstract "定义 4.1（特征值、代数重数与几何重数）"
    $\lambda$ 是 $A\in\mathbb{R}^{n\times n}$ 的**特征值**（eigenvalue），若存在 $\boldsymbol{x}\neq\boldsymbol{0}$ 使 $A\boldsymbol{x}=\lambda\boldsymbol{x}$，$\boldsymbol{x}$ 称为**特征向量**（eigenvector）；特征空间 $E_\lambda=\ker(A-\lambda I)$（$I$ 为单位矩阵）的维数称**几何重数**（geometric multiplicity），$\det(A-\lambda I)$ 中根的重数称**代数重数**（algebraic multiplicity）。$A$ **可对角化**（diagonalizable）当且仅当它有 $n$ 个线性无关的特征向量。

两种重数之差衡量不可对角化的程度。

!!! abstract "定理 4.1（谱定理，spectral theorem）"
    设 $A\in\mathbb{R}^{n\times n}$ 对称，则存在由 $A$ 的特征向量组成的标准正交基，且所有特征值为实数。写成矩阵即 $A=Q\Lambda Q^{\top}$，其中 $Q$ 是正交矩阵（orthogonal matrix），$\Lambda=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$。

??? note "证明"
    **要证**：实对称矩阵有由特征向量构成的标准正交基，且其特征值全为实数。

    **已知**：单位球面 $S^{n-1}=\{\boldsymbol{x}:\|\boldsymbol{x}\|=1\}$ 紧致，连续函数 $f(\boldsymbol{x})=\boldsymbol{x}^{\top}A\boldsymbol{x}$ 在其上取到最大值；对正交于 $\boldsymbol{x}$ 的 $\boldsymbol{y}$，$t\mapsto(\boldsymbol{x}+t\boldsymbol{y})^{\top}A(\boldsymbol{x}+t\boldsymbol{y})/\|\boldsymbol{x}+t\boldsymbol{y}\|^2$ 在 $t=0$ 的一阶导数为零时取极值。

    **第一步（极值给出特征向量）**：取单位向量 $\boldsymbol{p}_1$ 使 $f$ 最大，记 $\lambda_1=f(\boldsymbol{p}_1)$。对任意 $\boldsymbol{y}\perp\boldsymbol{p}_1$，令 $\phi(t)=(\boldsymbol{p}_1+t\boldsymbol{y})^{\top}A(\boldsymbol{p}_1+t\boldsymbol{y})/\|\boldsymbol{p}_1+t\boldsymbol{y}\|^2$；因 $\phi(0)=\lambda_1$ 是最大值，$\phi'(0)=0$ 给出 $\boldsymbol{y}^{\top}A\boldsymbol{p}_1=0$。取 $\boldsymbol{y}=A\boldsymbol{p}_1-\lambda_1\boldsymbol{p}_1$（它垂直于 $\boldsymbol{p}_1$，因为 $\boldsymbol{p}_1^{\top}(A\boldsymbol{p}_1-\lambda_1\boldsymbol{p}_1)=\lambda_1-\lambda_1=0$），得 $\|A\boldsymbol{p}_1-\lambda_1\boldsymbol{p}_1\|^2=0$，故 $A\boldsymbol{p}_1=\lambda_1\boldsymbol{p}_1$；又 $\lambda_1=\boldsymbol{p}_1^{\top}A\boldsymbol{p}_1\in\mathbb{R}$。

    **第二步（正交补不变与归纳）**：若 $\boldsymbol{y}\perp\boldsymbol{p}_1$，则 $\langle A\boldsymbol{y},\boldsymbol{p}_1\rangle=\boldsymbol{y}^{\top}A\boldsymbol{p}_1=\lambda_1\boldsymbol{y}^{\top}\boldsymbol{p}_1=0$，故 $U=\boldsymbol{p}_1^{\perp}$ 在 $A$ 下不变，限制在 $U$ 上仍对称；对限制重复第一步并归纳得 $\boldsymbol{p}_2,\dots,\boldsymbol{p}_n$，连同 $\boldsymbol{p}_1$ 构成 $\mathbb{R}^n$ 的标准正交基。令 $Q=[\boldsymbol{p}_1,\dots,\boldsymbol{p}_n]$，则 $Q^{\top}AQ=\Lambda$ 且 $Q^{\top}Q=I$，即 $A=Q\Lambda Q^{\top}$。

    **结论**：对称矩阵永远可以正交对角化，且特征向量可取为标准正交基。$\square$

这条定理把协方差矩阵写成 $Q\Lambda Q^{\top}$；取最大的若干主方向就是主成分分析（principal component analysis，PCA）。

非对称矩阵可能不可对角化，如 $A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$（特征值 $1$ 的代数重数为 $2$、几何重数为 $1$）。

## 5. SVD：旋转–缩放–旋转与低秩近似

对角化的失败源于定义域与值域共用一组基。SVD 让两边各用一组标准正交基：矩阵变成「换基 → 沿坐标轴缩放（并升降维） → 再换基」三步，缩放量就是**奇异值**（singular value）。

!!! abstract "定理 5.1（奇异值分解）"
    设 $A\in\mathbb{R}^{m\times n}$ 的秩（rank）为 $r$。则存在正交矩阵 $U\in\mathbb{R}^{m\times m}$、$V\in\mathbb{R}^{n\times n}$ 与只在 $\Sigma_{ii}=\sigma_i$（$i\le r$）处非零的 $\Sigma\in\mathbb{R}^{m\times n}$，使

    $$A=U\Sigma V^{\top}=\sum_{i=1}^{r}\sigma_i\boldsymbol{u}_i\boldsymbol{v}_i^{\top},\qquad \sigma_1\ge\sigma_2\ge\dots\ge\sigma_r>0 .$$

    $\sigma_i$ 称为**奇异值**。

??? note "推导"
    **目标**：由 $A^{\top}A$ 的谱分解构造 $U,\Sigma,V$，并验证 $\sigma_i=\sqrt{\lambda_i(A^{\top}A)}$。

    **已知**：$A^{\top}A$ 对称半正定；由定理 4.1 有 $A^{\top}A=V\Lambda V^{\top}$，其中 $\Lambda=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$、$\lambda_1\ge\cdots\ge\lambda_n\ge0$。

    **第一步（定出 $V$ 与 $\sigma_i$）**：取 $V$ 的列为 $A^{\top}A$ 的标准正交特征向量，令 $\sigma_i=\sqrt{\lambda_i}$，并按降序把正特征值排在前 $r$ 个。

    **第二步（定出 $U$ 并验证）**：对 $i\le r$ 令 $\boldsymbol{u}_i=A\boldsymbol{v}_i/\sigma_i$，则 $\langle\boldsymbol{u}_i,\boldsymbol{u}_j\rangle=\boldsymbol{v}_i^{\top}A^{\top}A\boldsymbol{v}_j/(\sigma_i\sigma_j)=0$（$i\neq j$）或 $1$（$i=j$），故 $\{\boldsymbol{u}_1,\dots,\boldsymbol{u}_r\}$ 两两正交且为单位向量，可补全为 $\mathbb{R}^m$ 的标准正交基并作为 $U$ 的列。$U\Sigma V^{\top}\boldsymbol{v}_j=\sigma_j\boldsymbol{u}_j$（$j\le r$）或 $\boldsymbol{0}$（$j>r$）；由定义 $A\boldsymbol{v}_j=\sigma_j\boldsymbol{u}_j$，而 $j>r$ 时 $\|A\boldsymbol{v}_j\|^2=\lambda_j=0$，故两边在基 $\{\boldsymbol{v}_j\}$ 上一致。

    **结论**：$\sigma_i=\sqrt{\lambda_i(A^{\top}A)}$、$\boldsymbol{v}_i$ 是 $A^{\top}A$ 的单位特征向量、$\boldsymbol{u}_i=A\boldsymbol{v}_i/\sigma_i$。$\square$

读法：$A\boldsymbol{x}=U\Sigma V^{\top}\boldsymbol{x}$ 时，$V^{\top}$ 换到右奇异基，$\Sigma$ 缩放并补零或截断，$U$ 换到左奇异基。记 Frobenius 内积 $\langle M,N\rangle_F=\operatorname{tr}(M^{\top}N)$，对矩阵 $M$ 记 $\|M\|_F=\langle M,M\rangle_F^{1/2}$（**Frobenius 范数**，Frobenius norm）、$\|M\|_2=\max_{\boldsymbol{x}\neq\boldsymbol{0}}\|M\boldsymbol{x}\|_2/\|\boldsymbol{x}\|_2$（**谱范数**，spectral norm）。把 $\Sigma$ 的非零对角元换成倒数、其余取 $0$ 得 $\Sigma^{+}$，则 $A^{+}=V\Sigma^{+}U^{\top}$ 称为 $A$ 的**伪逆**（pseudoinverse）；列满秩时 $A^{+}=(A^{\top}A)^{-1}A^{\top}$，它给出最小二乘与最小范数解。

!!! abstract "定理 5.2（Eckart–Young 低秩近似）"
    设 $A$ 的秩为 $r$，$1\le k<r$，$\hat A_k=\sum_{i=1}^{k}\sigma_i\boldsymbol{u}_i\boldsymbol{v}_i^{\top}$。则对任意满足 $\operatorname{rank}B\le k$ 的 $B$ 有 $\|A-B\|_2\ge\sigma_{k+1}$，且

    $$\|A-\hat A_k\|_2=\sigma_{k+1},\qquad \|A-\hat A_k\|_F^2=\sum_{i=k+1}^{r}\sigma_i^2 .$$

??? note "证明"
    **要证**：$\hat A_k$ 在秩不超过 $k$ 的矩阵中最小化谱范数误差，最小值为 $\sigma_{k+1}$；且 Frobenius 误差等于被丢奇异值的平方和。

    **已知**：定理 5.1 的 SVD；$\|A\|_2=\sigma_1$；[线性映射与矩阵](../linear-algebra/axler-linear-maps.md)的定理 3.1（秩–零化度）给出 $\dim\ker B+\operatorname{rank}B=n$；$\{\boldsymbol{u}_i\}$、$\{\boldsymbol{v}_i\}$ 分别是标准正交组。

    **第一步（差矩阵的谱范数）**：$A-\hat A_k$ 把 $\boldsymbol{v}_i$（$i>k$）送成 $\sigma_i\boldsymbol{u}_i$、其余送成 $\boldsymbol{0}$。对任意 $\boldsymbol{x}=\sum_ic_i\boldsymbol{v}_i$ 有 $\|(A-\hat A_k)\boldsymbol{x}\|^2=\sum_{i>k}\sigma_i^2c_i^2\le\sigma_{k+1}^2\|\boldsymbol{x}\|^2$，在 $\boldsymbol{x}=\boldsymbol{v}_{k+1}$ 处取等，故 $\|A-\hat A_k\|_2=\sigma_{k+1}$。

    **第二步（最优性）**：反设 $\|A-B\|_2<\sigma_{k+1}$，取 $Z=\ker B\cap\operatorname{span}\{\boldsymbol{v}_1,\dots,\boldsymbol{v}_{k+1}\}$，则 $\dim Z\ge1$。取单位向量 $\boldsymbol{x}\in Z$：一方面 $\|A\boldsymbol{x}\|=\|(A-B)\boldsymbol{x}\|\le\|A-B\|_2<\sigma_{k+1}$，另一方面 $\|A\boldsymbol{x}\|^2=\sum_{i\le k+1}\sigma_i^2c_i^2\ge\sigma_{k+1}^2$，矛盾。

    **第三步（Frobenius）**：$\langle\boldsymbol{u}_i\boldsymbol{v}_i^{\top},\boldsymbol{u}_j\boldsymbol{v}_j^{\top}\rangle_F=\operatorname{tr}(\boldsymbol{v}_i\boldsymbol{u}_i^{\top}\boldsymbol{u}_j\boldsymbol{v}_j^{\top})=0$（$i\neq j$）或 $1$（$i=j$），故 $A-\hat A_k$ 的各个秩 $1$ 项两两 Frobenius 正交，$\|A-\hat A_k\|_F^2=\sum_{i>k}\sigma_i^2$。

    **结论**：截断 SVD 同时给出谱范数与 Frobenius 范数下的最优秩 $k$ 误差；丢掉的奇异值既是最优误差，也是可验证的压缩率。$\square$

SVD 截断是 PCA 的代数形式：中心化数据矩阵的最佳秩 $k$ 近似给出前 $k$ 个主方向；伪逆给出最小二乘解。

## 6. 矩阵分解速查：LU、Cholesky、QR 与 SVD

四种分解对应四种「$A$ 是什么」的判断，代价则相差常数倍到一个量级。记 $A\in\mathbb{R}^{m\times n}$ 且 $m\ge n$，主导运算量按乘加次数计：

| 分解 | 适用条件 | 分解式 | 主导运算量 | 主要用途 |
| :--- | :--- | :--- | :--- | :--- |
| LU 分解（LU factorization） | $A$ 非奇异（配部分主元）；无主元时各阶顺序主子式非零 | $PA=LU$（$P$ 为置换矩阵） | $\tfrac{2}{3}n^3$ | 解多右端的线性方程组、算行列式 |
| Cholesky 分解（Cholesky factorization） | $A$ 对称正定 | $A=LL^{\top}$，$L$ 下三角且对角为正 | $\tfrac{1}{3}n^3$ | 白化与高斯采样、判定正定性 |
| QR 分解（QR factorization） | $A$ 满列秩 | $A=QR$，$Q$ 列正交、$R$ 上三角 | $2mn^2-\tfrac{2}{3}n^3$ | 最小二乘、正交化、特征值算法 |
| 奇异值分解（SVD） | 任意矩阵 | $A=U\Sigma V^{\top}$ | $\approx4m^2n+8mn^2+9n^3$ | 伪逆、低秩近似、PCA |

选型直觉：Cholesky 只要 LU 一半的运算量且无需主元交换；QR 与 SVD 依赖正交变换，病态问题更稳定，LU 靠主元交换控制增长因子。在机器学习中，Cholesky 用于高斯采样与白化，QR/SVD 用于最小二乘与低秩近似；分解后应解方程而非显式求逆。

## 例题

!!! example "例 3.1（投影计算）"
    设 $A=\begin{pmatrix}1&0\\1&1\\0&1\end{pmatrix}$，两列张成 $U\subseteq\mathbb{R}^3$。写出投影矩阵 $P=A(A^{\top}A)^{-1}A^{\top}$，求 $\boldsymbol{x}=(1,2,3)^{\top}$ 在 $U$ 上的投影，并验证误差与 $U$ 正交。

??? note "解答"
    $A^{\top}A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$，$\det=3$，故 $(A^{\top}A)^{-1}=\tfrac13\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$；$A(A^{\top}A)^{-1}=\tfrac13\begin{pmatrix}2&-1\\1&1\\-1&2\end{pmatrix}$，于是

    $$P=\tfrac13\begin{pmatrix}2&1&-1\\1&2&1\\-1&1&2\end{pmatrix}.$$

    $P\boldsymbol{x}=\tfrac13(1,8,7)^{\top}$；误差 $\boldsymbol{x}-P\boldsymbol{x}=\tfrac13(2,-2,2)^{\top}$，与 $A$ 的两列内积分别为 $\tfrac13(2-2)=0$ 与 $\tfrac13(-2+2)=0$，确为正交。

    自检：$P$ 对称、幂等，$\operatorname{tr}P=2=\dim U$。$\square$

!!! example "例 5.1（SVD 与秩 1 近似）"
    求 $A=\begin{pmatrix}2&2\\-1&1\end{pmatrix}$ 的 SVD，并给出最优秩 $1$ 近似及其误差。

??? note "解答"
    $A^{\top}A=\begin{pmatrix}5&3\\3&5\end{pmatrix}$ 的特征值为 $8,2$，故 $\sigma_1=2\sqrt2$、$\sigma_2=\sqrt2$，对应单位特征向量 $\boldsymbol{v}_1=\tfrac1{\sqrt2}(1,1)^{\top}$、$\boldsymbol{v}_2=\tfrac1{\sqrt2}(1,-1)^{\top}$。

    由 $\boldsymbol{u}_i=A\boldsymbol{v}_i/\sigma_i$：$A\boldsymbol{v}_1=(2\sqrt2,0)^{\top}$ 给出 $\boldsymbol{u}_1=(1,0)^{\top}$；$A\boldsymbol{v}_2=(0,-\sqrt2)^{\top}$ 给出 $\boldsymbol{u}_2=(0,-1)^{\top}$。于是

    $$A=\begin{pmatrix}1&0\\0&-1\end{pmatrix}\begin{pmatrix}2\sqrt2&0\\0&\sqrt2\end{pmatrix}\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}.$$

    自检：$|\det A|=4=\sigma_1\sigma_2=2\sqrt2\cdot\sqrt2$。秩 $1$ 近似 $\hat A_1=\sigma_1\boldsymbol{u}_1\boldsymbol{v}_1^{\top}=\begin{pmatrix}2&2\\0&0\end{pmatrix}$，误差 $A-\hat A_1=\begin{pmatrix}0&0\\-1&1\end{pmatrix}$ 的谱范数与 Frobenius 范数都等于 $\sqrt2=\sigma_2$。$\square$

## 习题

1. 用 SVD 证明：对任意 $A\in\mathbb{R}^{m\times n}$，$AA^{+}$ 是到 $\operatorname{Im}A$ 的正交投影，$A^{+}A$ 是到 $\operatorname{Im}A^{\top}$ 的正交投影；并说明何时 $A^{+}=A^{\top}$。
2. 对 $A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ 求特征值、代数重数与几何重数，判断能否对角化；再求两个奇异值，并解释为什么 SVD 不受缺陷影响。

??? note "习题答案"
    **1.** 记 $A=U\Sigma V^{\top}$ 的秩为 $r$，$A^{+}=V\Sigma^{+}U^{\top}$，并记 $U_r$、$V_r$ 为 $U$、$V$ 的前 $r$ 列。则 $AA^{+}=U\Sigma\Sigma^{+}U^{\top}=U_rU_r^{\top}$、$A^{+}A=V\Sigma^{+}\Sigma V^{\top}=V_rV_r^{\top}$；由 $U_r^{\top}U_r=I$、$V_r^{\top}V_r=I$，两者分别对称、幂等，像空间分别是 $\operatorname{Im}A$ 与 $\operatorname{Im}A^{\top}$，定理 3.1 给出两条投影。又 $A^{+}=A^{\top}$ 当且仅当 $\Sigma^{+}=\Sigma^{\top}$，即 $A$ 的非零奇异值全为 $1$；特别地，$A$ 的列标准正交时 $A^{\top}A=I$，有 $A^{+}=A^{\top}$。

    **2.** 特征多项式 $(1-\lambda)^2$，故 $\lambda=1$ 代数重数为 $2$；$A-I=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ 秩为 $1$，$E_1=\operatorname{span}\{(1,0)^{\top}\}$ 几何重数为 $1<2$，不可对角化。奇异值由 $A^{\top}A=\begin{pmatrix}1&1\\1&2\end{pmatrix}$ 的特征值 $(3\pm\sqrt5)/2$ 开方得 $\sigma_{1,2}=\sqrt{(3\pm\sqrt5)/2}\approx1.6180,\ 0.6180$，且 $\sigma_1\sigma_2=|\det A|=1$。SVD 只要求两组正交基而不要求特征向量本身构成基，故对不可对角化矩阵依然存在。

## 相关页面

- 先修：[内积空间与谱定理](../linear-algebra/axler-inner-product.md)：正交投影与谱定理的严格版本（第 2–4 节）。
- 同模块：[概率、分布与推断](probability-distributions.md)：协方差矩阵的谱分解与白化（第 4 节落点）。
- 数值实现：[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)：SVD 算法与最小范数解（第 5 节）。
