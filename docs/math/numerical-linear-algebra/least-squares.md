# 最小二乘问题

超定方程组 $A\boldsymbol{x}=\boldsymbol{b}$ 在 $m>n$ 时一般无解，最小二乘改为最小化残向量 $\boldsymbol{b}-A\boldsymbol{x}$ 的 2 范数，是数据拟合与线性模型的基本工具。本页沿直接法主线建立最小二乘解的存在唯一性，比较法方程组与 QR 两种解法，并用条件数平方效应、有限精度现象和右端扰动界说明其数值行为；QR 分解的构造见[正交变换与 QR 分解](orthogonal-qr.md)。

!!! tip "前置与后续"
    前置：[向量范数与矩阵范数](norms.md)、[正交变换与 QR 分解](orthogonal-qr.md)。
    后续：[奇异值分解与低秩逼近](svd.md)、[古典迭代法](classical-iteration.md)；函数逼近视角见[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)。

## 1. 问题形式与存在唯一性

!!! abstract "定义 1.1（线性最小二乘问题）"
    给定 $A\in\mathbb{R}^{m\times n}$ 与 $\boldsymbol{b}\in\mathbb{R}^m$，求 $\boldsymbol{x}\in\mathbb{R}^n$ 使

    $$\min_{\boldsymbol{x}\in\mathbb{R}^n}\|\boldsymbol{b}-A\boldsymbol{x}\|_2.$$

    称其为**线性最小二乘问题**（linear least squares problem），$\boldsymbol{r}(\boldsymbol{x})=\boldsymbol{b}-A\boldsymbol{x}$ 称为**残向量**（residual vector）。$m>n$ 时 $A\boldsymbol{x}=\boldsymbol{b}$ 称为**超定方程组**（overdetermined system），$m<n$ 时称为**欠定方程组**（underdetermined system）；本页主要讨论 $m>n$ 且 $\operatorname{rank}(A)=n$ 的列满秩情形。

以下设 $A\in\mathbb{R}^{m\times n}$、$\boldsymbol{b}\in\mathbb{R}^m$。记值域 $\mathcal{R}(A)=\{A\boldsymbol{x}:\boldsymbol{x}\in\mathbb{R}^n\}$ 与零空间 $\mathcal{N}(A)=\{\boldsymbol{x}:A\boldsymbol{x}=\boldsymbol{0}\}$，则 $\mathbb{R}^m=\mathcal{R}(A)\oplus\mathcal{R}(A)^\perp$；把 $\boldsymbol{b}$ 唯一分解为 $\boldsymbol{b}=\boldsymbol{b}_1+\boldsymbol{b}_2$，其中 $\boldsymbol{b}_1\in\mathcal{R}(A)$、$\boldsymbol{b}_2\in\mathcal{R}(A)^\perp$。记 $\|A\|_2=\max_{\boldsymbol{x}\ne\boldsymbol{0}}\|A\boldsymbol{x}\|_2/\|\boldsymbol{x}\|_2$；记 $A^\dagger$ 为 Moore–Penrose 伪逆（广义逆），当 $A$ 列满秩时 $A^\dagger=(A^TA)^{-1}A^T$，并定义条件数 $\kappa_2(A)=\|A\|_2\|A^\dagger\|_2$。

!!! abstract "定理 1.1（最小二乘解的存在性与唯一性）"
    对任意 $A\in\mathbb{R}^{m\times n}$、$\boldsymbol{b}\in\mathbb{R}^m$，线性最小二乘问题总有解；其解唯一的充分必要条件是 $\mathcal{N}(A)=\{\boldsymbol{0}\}$（即 $\operatorname{rank}(A)=n$）。记全部解的集合为 $\mathcal{X}_{LS}$。

??? note "证明"
    **要证**：最小二乘问题总有解，且 $\mathcal{X}_{LS}$ 为单点集当且仅当 $\mathcal{N}(A)=\{\boldsymbol{0}\}$。
    **已知**：$\boldsymbol{b}=\boldsymbol{b}_1+\boldsymbol{b}_2$，$\boldsymbol{b}_1\in\mathcal{R}(A)$、$\boldsymbol{b}_2\in\mathcal{R}(A)^\perp$。
    **第一步**：对任意 $\boldsymbol{x}$，$\boldsymbol{b}_1-A\boldsymbol{x}\in\mathcal{R}(A)$ 且与 $\boldsymbol{b}_2$ 正交，故

    $$\|\boldsymbol{b}-A\boldsymbol{x}\|_2^2=\|\boldsymbol{b}_1-A\boldsymbol{x}\|_2^2+\|\boldsymbol{b}_2\|_2^2.$$

    达到极小当且仅当 $A\boldsymbol{x}=\boldsymbol{b}_1$，而 $\boldsymbol{b}_1\in\mathcal{R}(A)$ 保证这样的 $\boldsymbol{x}$ 存在。
    **第二步**：若 $\boldsymbol{x}_0$ 是一个解，则任意解 $\boldsymbol{x}$ 满足 $A(\boldsymbol{x}-\boldsymbol{x}_0)=\boldsymbol{0}$，即 $\mathcal{X}_{LS}=\boldsymbol{x}_0+\mathcal{N}(A)$，故其为单点集当且仅当 $\mathcal{N}(A)=\{\boldsymbol{0}\}$。
    **结论**：最小二乘问题总有解，唯一性等价于 $\mathcal{N}(A)=\{\boldsymbol{0}\}$。 $\square$

当 $A$ 列满秩时最小二乘解唯一；列不满秩时 $\mathcal{X}_{LS}$ 是含无穷多个向量的仿射子空间，其中唯一的 2 范数最小解为 $\boldsymbol{x}_{LS}=A^\dagger\boldsymbol{b}$，秩亏时 $A^\dagger$ 由 SVD 计算（见[奇异值分解与低秩逼近](svd.md)）。

## 2. 法方程组

由定理 1.1 的证明，最优残向量 $\boldsymbol{r}=\boldsymbol{b}_2$ 落在 $\mathcal{R}(A)^\perp$，即与 $A$ 的每一列正交。这给出最小二乘解满足的代数方程。

!!! abstract "定理 2.1（法方程组）"
    $\boldsymbol{x}\in\mathcal{X}_{LS}$ 当且仅当

    $$A^TA\boldsymbol{x}=A^T\boldsymbol{b}.$$

    若 $A$ 列满秩，则 $A^TA$ 对称正定，法方程组有唯一解 $\boldsymbol{x}=(A^TA)^{-1}A^T\boldsymbol{b}$。

??? note "证明"
    **要证**：$\boldsymbol{x}$ 是最小二乘解当且仅当它满足 $A^TA\boldsymbol{x}=A^T\boldsymbol{b}$；列满秩时 $A^TA$ 对称正定。
    **已知**：$\boldsymbol{r}(\boldsymbol{x})=\boldsymbol{b}-A\boldsymbol{x}$；定理 1.1 证明中的分解 $\boldsymbol{b}=\boldsymbol{b}_1+\boldsymbol{b}_2$。
    **第一步**：若 $\boldsymbol{x}$ 为最小二乘解，则 $A\boldsymbol{x}=\boldsymbol{b}_1$、$\boldsymbol{r}(\boldsymbol{x})=\boldsymbol{b}_2$，于是 $A^T\boldsymbol{r}(\boldsymbol{x})=A^T\boldsymbol{b}_2=\boldsymbol{0}$，即 $A^TA\boldsymbol{x}=A^T\boldsymbol{b}$。
    **第二步**：反之设 $A^T\boldsymbol{r}(\boldsymbol{x})=\boldsymbol{0}$。对任意 $\boldsymbol{y}\in\mathbb{R}^n$，

    $$\|\boldsymbol{b}-A(\boldsymbol{x}+\boldsymbol{y})\|_2^2=\|\boldsymbol{r}(\boldsymbol{x})\|_2^2-2\boldsymbol{y}^TA^T\boldsymbol{r}(\boldsymbol{x})+\|A\boldsymbol{y}\|_2^2=\|\boldsymbol{r}(\boldsymbol{x})\|_2^2+\|A\boldsymbol{y}\|_2^2\ge\|\boldsymbol{r}(\boldsymbol{x})\|_2^2,$$

    故 $\boldsymbol{x}\in\mathcal{X}_{LS}$。
    **第三步**：若 $A$ 列满秩，$\boldsymbol{x}^TA^TA\boldsymbol{x}=\|A\boldsymbol{x}\|_2^2=0$ 推出 $\boldsymbol{x}=\boldsymbol{0}$，故 $A^TA$ 正定；它又对称，因此对称正定，解唯一。
    **结论**：法方程组刻画全部最小二乘解，列满秩时解唯一。 $\square$

**算法 2.1（法方程组方法）** 输入列满秩 $A\in\mathbb{R}^{m\times n}$ 与 $\boldsymbol{b}$；计算 $C=A^TA$、$\boldsymbol{d}=A^T\boldsymbol{b}$；作 Cholesky 分解 $C=LL^T$（见[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)）；解 $L\boldsymbol{y}=\boldsymbol{d}$ 与 $L^T\boldsymbol{x}=\boldsymbol{y}$。形成 $C$ 与 $\boldsymbol{d}$ 约需 $mn^2+2mn$ 次浮点运算，Cholesky 分解约 $\frac13n^3$ 次，回代约 $2n^2$ 次，总运算量为 $mn^2+\frac13n^3+O(mn+n^2)$，除 $A$ 外约需 $n^2/2$ 个存储单元。

## 3. QR 解法

QR 分解的构造见[正交变换与 QR 分解](orthogonal-qr.md)：任意 $A\in\mathbb{R}^{m\times n}$（$m\ge n$）可写成 $A=Q\binom{R}{0}$，其中 $Q\in\mathbb{R}^{m\times m}$ 正交、$R\in\mathbb{R}^{n\times n}$ 上三角且对角元非负。正交变换保持 2 范数，即 $\|A\boldsymbol{x}-\boldsymbol{b}\|_2=\|Q^T(A\boldsymbol{x}-\boldsymbol{b})\|_2$；把 $A$ 化为上三角后，最小二乘问题就化为回代求解。

!!! abstract "定理 3.1（QR 方法求解最小二乘问题）"
    设 $A\in\mathbb{R}^{m\times n}$ 列满秩，$m\ge n$，$A=Q\binom{R}{0}$。把 $Q$ 分块为 $Q=(Q_1\ Q_2)$，其中 $Q_1$ 有 $n$ 列，并令

    $$Q^T\boldsymbol{b}=\binom{Q_1^T\boldsymbol{b}}{Q_2^T\boldsymbol{b}}=\binom{\boldsymbol{c}_1}{\boldsymbol{c}_2}.$$

    则 $\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2=\|R\boldsymbol{x}-\boldsymbol{c}_1\|_2^2+\|\boldsymbol{c}_2\|_2^2$，$\boldsymbol{x}$ 是最小二乘解当且仅当 $R\boldsymbol{x}=\boldsymbol{c}_1$。此时解唯一，最小残差为 $\|\boldsymbol{c}_2\|_2$。

??? note "证明"
    **要证**：最小二乘问题等价于上三角方程组 $R\boldsymbol{x}=\boldsymbol{c}_1$，且最小残差为 $\|\boldsymbol{c}_2\|_2$。
    **已知**：$Q$ 正交，$A=Q\binom{R}{0}$，$R$ 非奇异，$\|Q\boldsymbol{z}\|_2=\|\boldsymbol{z}\|_2$。
    **第一步**：由正交不变性，

    $$\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2=\left\|Q^T(A\boldsymbol{x}-\boldsymbol{b})\right\|_2^2=\left\|\binom{R}{0}\boldsymbol{x}-\binom{\boldsymbol{c}_1}{\boldsymbol{c}_2}\right\|_2^2=\|R\boldsymbol{x}-\boldsymbol{c}_1\|_2^2+\|\boldsymbol{c}_2\|_2^2.$$

    **第二步**：$\|\boldsymbol{c}_2\|_2^2$ 与 $\boldsymbol{x}$ 无关，只需使 $\|R\boldsymbol{x}-\boldsymbol{c}_1\|_2^2$ 最小；$R$ 非奇异使 $R\boldsymbol{x}=\boldsymbol{c}_1$ 有唯一解，此时第一项为零。
    **结论**：最小二乘解由 $R\boldsymbol{x}=\boldsymbol{c}_1$ 唯一确定，最小残差为 $\|\boldsymbol{c}_2\|_2$。 $\square$

**算法 3.1（Householder QR 求最小二乘解）** 输入列满秩 $A\in\mathbb{R}^{m\times n}$ 与 $\boldsymbol{b}$；用 Householder 变换作 $A=Q\binom{R}{0}$（构造见[正交变换与 QR 分解](orthogonal-qr.md)），同时把同一串变换作用到 $\boldsymbol{b}$ 得 $\boldsymbol{c}=Q^T\boldsymbol{b}$，取前 $n$ 个分量 $\boldsymbol{c}_1$；回代解 $R\boldsymbol{x}=\boldsymbol{c}_1$。QR 分解的运算量为 $2mn^2-\frac23n^3$，作用到右端与回代合计 $O(mn)$，总运算量为 $2mn^2-\frac23n^3+O(mn)$；存储约 $mn$ 个浮点数，不必显式形成 $Q$。

## 4. 条件数、有限精度与误差分析

法方程组把问题化为 $A^TA$ 的求解，但 $A^TA$ 的条件数是 $A$ 的平方。以下先证明这一平方关系，再给有限精度现象。

!!! abstract "定理 4.1（法方程组的条件数）"
    设 $A\in\mathbb{R}^{m\times n}$ 列满秩，$A^\dagger=(A^TA)^{-1}A^T$，$\kappa_2(A)=\|A\|_2\|A^\dagger\|_2$。则

    $$\kappa_2(A^TA)=\kappa_2(A)^2.$$

??? note "证明"
    **要证**：$\kappa_2(A^TA)=\kappa_2(A)^2$。
    **已知**：$A$ 列满秩，$A^\dagger=(A^TA)^{-1}A^T$；对任意矩阵 $M$ 有 $\|M\|_2^2=\|M^TM\|_2=\|MM^T\|_2$。
    **第一步**：取 $M=A$ 得 $\|A\|_2^2=\|A^TA\|_2$；取 $M=A^\dagger$，利用 $A^\dagger(A^\dagger)^T=(A^TA)^{-1}$ 得 $\|A^\dagger\|_2^2=\|(A^TA)^{-1}\|_2$。
    **第二步**：于是

    $$\kappa_2(A)^2=\|A\|_2^2\|A^\dagger\|_2^2=\|A^TA\|_2\|(A^TA)^{-1}\|_2=\kappa_2(A^TA).$$

    **结论**：$\kappa_2(A^TA)=\kappa_2(A)^2$，故化为法方程组会使条件数平方，增大误差敏感程度。 $\square$

取

$$A=\begin{pmatrix}1&1&1\\ \varepsilon&0&0\\0&\varepsilon&0\\0&0&\varepsilon\end{pmatrix},\qquad A^TA=\begin{pmatrix}1+\varepsilon^2&1&1\\1&1+\varepsilon^2&1\\1&1&1+\varepsilon^2\end{pmatrix}.$$

若 $\varepsilon=10^{-3}$，则 $A^TA$ 的特征值为 $3+\varepsilon^2$ 与 $\varepsilon^2$（二重），故 $\kappa_2(A)\approx1.7\times10^3$、$\kappa_2(A^TA)\approx3.0\times10^6$。在 6 位十进制浮点数（$u=5\times10^{-6}$，$\mathrm{fl}(\cdot)$ 表示浮点舍入结果）下，$1+\varepsilon^2=1+10^{-6}$ 被舍入为 $1$，于是

$$\mathrm{fl}(A^TA)=\begin{pmatrix}1&1&1\\1&1&1\\1&1&1\end{pmatrix},$$

其秩为 $1$，$A$ 后三行的信息全部丧失；Householder QR 不形成 $A^TA$，能保留 $\varepsilon$ 的信息，误差约为 $u\kappa_2(A)$ 量级。这也说明当 $\kappa_2(A)\gtrsim u^{-1/2}$ 时，$\kappa_2(A^TA)\gtrsim u^{-1}$，法方程组在浮点下几乎不保留有效数字。

残差小不等于误差小：$\|\boldsymbol{r}(\tilde{\boldsymbol{x}})\|_2$ 接近最小值只说明 $\mathcal{R}(A)$ 内的最小化已完成；当 $A$ 病态时，$\tilde{\boldsymbol{x}}$ 与真解的相对误差仍可被 $\kappa_2(A)$ 放大。实际计算应优先采用 Householder QR 或 SVD，避免显式形成 $A^TA$。

尽管法方程组的主项 $mn^2$ 低于 QR 的 $2mn^2$，条件数平方使其在病态时不可靠，实际计算通常优先 Householder QR。

## 5. 灵敏度、秩亏与正则化

设 $\boldsymbol{b}$ 受扰动变为 $\tilde{\boldsymbol{b}}=\boldsymbol{b}+\delta\boldsymbol{b}$，对应解为 $\tilde{\boldsymbol{x}}=\boldsymbol{x}+\delta\boldsymbol{x}$，并记 $\tilde{\boldsymbol{b}}_1$ 为 $\tilde{\boldsymbol{b}}$ 在 $\mathcal{R}(A)$ 上的正交投影。由定理 1.1 的证明，只有投影分量决定最小二乘解。

!!! abstract "定理 5.1（右端扰动下的误差界）"
    设 $A$ 列满秩，$A^\dagger=(A^TA)^{-1}A^T$，$\kappa_2(A)=\|A\|_2\|A^\dagger\|_2$。若 $\boldsymbol{b}_1\ne\boldsymbol{0}$，则

    $$\frac{\|\delta\boldsymbol{x}\|_2}{\|\boldsymbol{x}\|_2}\le\kappa_2(A)\frac{\|\boldsymbol{b}_1-\tilde{\boldsymbol{b}}_1\|_2}{\|\boldsymbol{b}_1\|_2}.$$

??? note "证明"
    **要证**：上述相对误差界。
    **已知**：$\boldsymbol{x}=A^\dagger\boldsymbol{b}$，$\boldsymbol{x}+\delta\boldsymbol{x}=A^\dagger\tilde{\boldsymbol{b}}$；$\boldsymbol{b}=\boldsymbol{b}_1+\boldsymbol{b}_2$，$\boldsymbol{b}_2\in\mathcal{R}(A)^\perp$，故 $A^T\boldsymbol{b}_2=\boldsymbol{0}$，从而 $A^\dagger\boldsymbol{b}_2=\boldsymbol{0}$；同理 $A^\dagger\tilde{\boldsymbol{b}}=A^\dagger\tilde{\boldsymbol{b}}_1$。
    **第一步**：$A^\dagger\boldsymbol{b}=A^\dagger\boldsymbol{b}_1$，因此

    $$\|\delta\boldsymbol{x}\|_2=\|A^\dagger(\boldsymbol{b}_1-\tilde{\boldsymbol{b}}_1)\|_2\le\|A^\dagger\|_2\|\boldsymbol{b}_1-\tilde{\boldsymbol{b}}_1\|_2.$$

    **第二步**：由 $A\boldsymbol{x}=\boldsymbol{b}_1$ 得 $\|\boldsymbol{b}_1\|_2\le\|A\|_2\|\boldsymbol{x}\|_2$。两式相除即得

    $$\frac{\|\delta\boldsymbol{x}\|_2}{\|\boldsymbol{x}\|_2}\le\frac{\|A^\dagger\|_2\|A\|_2\|\boldsymbol{b}_1-\tilde{\boldsymbol{b}}_1\|_2}{\|\boldsymbol{b}_1\|_2}=\kappa_2(A)\frac{\|\boldsymbol{b}_1-\tilde{\boldsymbol{b}}_1\|_2}{\|\boldsymbol{b}_1\|_2}.$$

    **结论**：误差仅由投影变化与 $\kappa_2(A)$ 控制，界成立。 $\square$

$\kappa_2(A)$ 因而控制解对右端投影扰动的灵敏度；此处只讨论了 $\boldsymbol{b}$ 的扰动，$A$ 与 $\boldsymbol{b}$ 同时扰动时问题更复杂。

当 $\operatorname{rank}(A)=r<n$ 时，$\mathcal{N}(A)\ne\{\boldsymbol{0}\}$，最小二乘解不唯一，解集为 $(n-r)$ 维仿射子空间；其中唯一的 2 范数最小解为 $\boldsymbol{x}_{LS}=A^\dagger\boldsymbol{b}$，$A^\dagger$ 为 Moore–Penrose 伪逆（可由 SVD 计算）。此时法方程组奇异，Cholesky 分解失效；普通 QR 的 $R$ 出现零或近零对角元，单凭它判定数值秩并不可靠。

数值秩依赖容差：设 $\sigma_1\ge\cdots\ge\sigma_r>0$ 为 $A$ 的非零奇异值，取 $\tau=\max(m,n)u\sigma_1$，把 $\sigma_j\le\tau$ 视为零，并观察相邻奇异值的间隙。实际中可用列主元 QR 或 SVD 作秩判定；对病态或秩亏问题也可用 Tikhonov 正则化

$$\min_{\boldsymbol{x}\in\mathbb{R}^n}\big(\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2+\mu\|\boldsymbol{x}\|_2^2\big),\qquad\mu>0,$$

其最优性方程为 $(A^TA+\mu I)\boldsymbol{x}=A^T\boldsymbol{b}$，以引入偏差换取对扰动与秩亏的稳定性。

## 例题

!!! example "例 6.1（直线拟合）"
    用直线 $y=c+dt$ 拟合数据 $(0,1),(1,2),(2,4)$，求最小二乘意义下的 $c,d$。

??? note "解答"
    **解**：代入三点得 $A=\begin{pmatrix}1&0\\1&1\\1&2\end{pmatrix}$、$\boldsymbol{b}=\begin{pmatrix}1\\2\\4\end{pmatrix}$。计算

    $$A^TA=\begin{pmatrix}3&3\\3&5\end{pmatrix},\qquad A^T\boldsymbol{b}=\begin{pmatrix}7\\10\end{pmatrix}.$$

    法方程组为 $3c+3d=7$、$3c+5d=10$，相减得 $2d=3$，故 $d=3/2$，回代得 $c=5/6$；拟合直线为 $y=5/6+(3/2)t$。

    验算 $A\boldsymbol{x}$ 与残差：

    $$A\boldsymbol{x}=\begin{pmatrix}5/6\\7/3\\23/6\end{pmatrix},\qquad \boldsymbol{r}=\boldsymbol{b}-A\boldsymbol{x}=\begin{pmatrix}1/6\\-1/3\\1/6\end{pmatrix},\qquad \|\boldsymbol{r}\|_2^2=\frac16.$$

!!! example "例 6.2（病态问题的三种方法）"
    令 $\kappa>1$ 且

    $$A=\begin{pmatrix}\frac{\kappa}{\sqrt2}+\frac12&-\frac{\kappa}{\sqrt6}+\frac{\sqrt3}{2}\\-\frac{\kappa}{\sqrt2}&\frac{\kappa}{\sqrt6}\\\frac{\kappa}{\sqrt2}-\frac12&-\frac{\kappa}{\sqrt6}-\frac{\sqrt3}{2}\end{pmatrix},\qquad \boldsymbol{b}=\begin{pmatrix}3\\2\\-1\end{pmatrix}.$$

    $A$ 的奇异值为 $\sqrt2\kappa$ 与 $\sqrt2$，条件数为 $\kappa$；其唯一最小二乘解为 $\boldsymbol{x}_*=(1,\sqrt3)^T$。直接代入验证：

    $$A\boldsymbol{x}_*=\begin{pmatrix}2\\0\\-2\end{pmatrix},\qquad \boldsymbol{r}(\boldsymbol{x}_*)=\boldsymbol{b}-A\boldsymbol{x}_*=\begin{pmatrix}1\\2\\1\end{pmatrix},\qquad \|\boldsymbol{r}(\boldsymbol{x}_*)\|_2=\sqrt6,$$

    残差的 2 范数与 $\kappa$ 无关。

??? note "解答"
    **解**：分别对 $\kappa=10^5,10^7,10^9$ 用三种方法求解：NC 为 Cholesky 求解法方程组，NG 为列主元 Gauss 求解法方程组，QR 为正交变换法。下表每格为 $\|\boldsymbol{r}(\tilde{\boldsymbol{x}})\|_2/\|\tilde{\boldsymbol{x}}-\boldsymbol{x}_*\|_2$：

    | $\kappa$ | NC | NG | QR |
    |---|---|---|---|
    | $10^5$ | $2.449/0.000000$ | $2.449/0.000000$ | $2.449/0.000000$ |
    | $10^7$ | $2.449/0.001955$ | $2.449/0.001955$ | $2.449/0.000000$ |
    | $10^9$ | $3.742/2.000651$ | $3.742/2.000651$ | $2.449/0.000000$ |

    随 $\kappa$ 增大，法方程组方法的误差显著增大，QR 方法的解却基本不受影响；$\kappa=10^7$ 时法方程组残差已是最优值 $\sqrt6$，解却有 $1.955\times10^{-3}$ 的误差，说明小残差不等于小误差；$\kappa=10^9$ 时法方程组给出的解几乎为零，正反映条件数平方的放大作用。

## 习题

1. 设 $A=\begin{pmatrix}1&2\\3&4\\5&6\end{pmatrix}$、$\boldsymbol{b}=(1,1,1)^T$，用法方程组求对应最小二乘问题的解。
2. 设 $A=\begin{pmatrix}1&3&1&1\\2&0&0&0\\1&0&0&0\end{pmatrix}$、$\boldsymbol{b}=(1,1,1)^T$，求最小二乘问题的全部解。

??? note "习题答案"
    **1.** $A^TA=\begin{pmatrix}35&44\\44&56\end{pmatrix}$，$A^T\boldsymbol{b}=(9,12)^T$。解得 $\boldsymbol{x}=(-1,1)^T$，此时 $A\boldsymbol{x}=\boldsymbol{b}$，残差为零。

    **2.** 法方程组为 $6x_1+3x_2+x_3+x_4=4$、$3x_1+9x_2+3x_3+3x_4=3$、$x_1+3x_2+x_3+x_4=1$。消元得 $x_1=3/5$、$3x_2+x_3+x_4=2/5$，故全部解为 $(3/5,\;2/15-(x_3+x_4)/3,\;x_3,\;x_4)^T$，其中 $x_3,x_4$ 任意。

## 相关页面

- 先修：[向量范数与矩阵范数](norms.md)、[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)、[正交变换与 QR 分解](orthogonal-qr.md)
- 后续：[奇异值分解与低秩逼近](svd.md)、[古典迭代法](classical-iteration.md)
- 应用：[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)、[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)
