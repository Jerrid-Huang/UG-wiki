# 最小二乘问题

超定方程组通常无解，最小二乘的思想是寻找使残差 2 范数最小的近似解。本页给出最小二乘问题的几何解释与正规方程，介绍 QR 分解解法，讨论秩亏情形的 SVD 与正则化处理，并分析最小二乘解的摄动敏感性。

!!! tip "前置与后续"
    前置：[正交变换与 QR 分解](orthogonal-qr.md)、[向量范数与矩阵范数](norms.md)。后续阅读：[奇异值分解与低秩逼近](svd.md)、[特征值问题的数值方法](eigenvalue.md)；函数逼近视角见[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)。

## 1. 最小二乘问题与几何解释

### 1.1 问题的提出

!!! abstract "定义 1.1（线性最小二乘问题）"
    设 $A\in\mathbb{R}^{m\times n}$（$m\ge n$），$\boldsymbol{b}\in\mathbb{R}^m$。称
    
    $$\min_{\boldsymbol{x}\in\mathbb{R}^n}\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2$$
    
    为**线性最小二乘问题**（linear least squares problem），$\boldsymbol{r}=A\boldsymbol{x}-\boldsymbol{b}$ 称为**残差**（residual）。若 $A$ 列满秩，称问题为**满秩**的；否则称为**秩亏**的。

当 $m>n$ 时，方程个数多于未知数，$A\boldsymbol{x}=\boldsymbol{b}$ 一般无解。最小二乘退而求其次：在所有可能的 $A\boldsymbol{x}$ 中找离 $\boldsymbol{b}$ 最近的一个。几何上，这就是把 $\boldsymbol{b}$ 正交投影到 $A$ 的列空间 $\mathcal{R}(A)$ 上，投影点对应的系数就是最小二乘解。

!!! abstract "定理 1.1（正规方程）"
    向量 $\boldsymbol{x}$ 是最小二乘问题的解，当且仅当
    
    $$A^TA\boldsymbol{x}=A^T\boldsymbol{b}.$$
    
    这组方程称为**正规方程**（normal equations）。若 $A$ 列满秩，则 $A^TA$ 正定，最小二乘解存在且唯一。

??? note "证明"
    **要证**：$\boldsymbol{x}$ 是最小二乘解的充要条件是正规方程 $A^TA\boldsymbol{x}=A^T\boldsymbol{b}$ 成立，且当 $A$ 列满秩时这样的 $\boldsymbol{x}$ 唯一。

    设 $\boldsymbol{x}$ 是解，令 $\boldsymbol{r}=\boldsymbol{b}-A\boldsymbol{x}$。对任意 $\boldsymbol{v}\in\mathbb{R}^n$ 与实数 $t$，考虑
    
    $$f(t)=\|A(\boldsymbol{x}+t\boldsymbol{v})-\boldsymbol{b}\|_2^2=\|\boldsymbol{r}-tA\boldsymbol{v}\|_2^2=\|\boldsymbol{r}\|_2^2-2t\boldsymbol{r}^TA\boldsymbol{v}+t^2\|A\boldsymbol{v}\|_2^2.$$
    
    因 $f$ 在 $t=0$ 取最小值，故 $f'(0)=-2\boldsymbol{r}^TA\boldsymbol{v}=0$ 对一切 $\boldsymbol{v}$ 成立，即 $A^T\boldsymbol{r}=A^T(\boldsymbol{b}-A\boldsymbol{x})=0$，这就是正规方程。
    
    反之，若 $A^T\boldsymbol{r}=0$，则对任意 $\boldsymbol{y}$，
    
    $$\|A\boldsymbol{y}-\boldsymbol{b}\|_2^2=\|A(\boldsymbol{y}-\boldsymbol{x})\|_2^2+\|\boldsymbol{r}\|_2^2\ge\|\boldsymbol{r}\|_2^2,$$
    
    故 $\boldsymbol{x}$ 是解。若 $A$ 列满秩，$A^TA$ 正定，解唯一。$\square$

几何上，正规方程等价于残差 $\boldsymbol{r}$ 与列空间 $\mathcal{R}(A)$ 正交：$A^T\boldsymbol{r}=0$ 表示 $\boldsymbol{r}\perp\mathcal{R}(A)$。最小二乘解就是投影系数，残差是投影误差。

### 1.2 正交投影

把到列空间的正交投影记为 $P=A(A^TA)^{-1}A^T$（$A$ 列满秩时）。它满足 $P^2=P$ 与 $P^T=P$，是幂等的对称矩阵。最小二乘解满足 $A\boldsymbol{x}=P\boldsymbol{b}$，残差为 $\boldsymbol{r}=(I-P)\boldsymbol{b}$，二者正交。投影矩阵把 $\boldsymbol{b}$ 唯一地分成列空间内的分量与垂直于列空间的分量，这一分解与基的选取无关。

由此，最小二乘问题可以完全用几何语言表述：求 $\boldsymbol{b}$ 在子空间 $\mathcal{R}(A)$ 上的正交投影。这也解释了为什么残差与解对扰动的敏感程度不同。

!!! example "例 1.1（直线拟合）"
    用直线 $y=c+dt$ 拟合数据 $(0,1),(1,2),(2,4)$，求最小二乘意义下的 $c,d$。

??? note "解答"
    把三点代入得超定方程组
    
    $$\begin{pmatrix}1&0\\1&1\\1&2\end{pmatrix}\begin{pmatrix}c\\d\end{pmatrix}=\begin{pmatrix}1\\2\\4\end{pmatrix}.$$
    
    计算 $A^TA=\begin{pmatrix}3&3\\3&5\end{pmatrix}$，$A^T\boldsymbol{b}=\begin{pmatrix}7\\10\end{pmatrix}$。解正规方程
    
    $$3c+3d=7,\qquad 3c+5d=10,$$
    
    得 $d=1.5$，$c=5/6\approx0.833$。拟合直线为 $y=0.833+1.5t$。

## 2. 正规方程与数值解法

### 2.1 计算步骤

正规方程把最小二乘问题化为 $n$ 阶线性方程组。当 $A$ 列满秩时 $A^TA$ 对称正定，可用 Cholesky 分解求解：先算 $A^TA$（约 $mn^2/2$ 次运算）与 $A^T\boldsymbol{b}$，再做 Cholesky 分解与两次三角代，总运算量约为 $mn^2/2+n^3/6$。

具体的计算步骤为：

1. 计算 $C=A^TA$ 与 $\boldsymbol{d}=A^T\boldsymbol{b}$；
2. 对 $C$ 作 Cholesky 分解 $C=LL^T$；
3. 前代解 $L\boldsymbol{y}=\boldsymbol{d}$；
4. 回代解 $L^T\boldsymbol{x}=\boldsymbol{y}$。

这种做法的隐患在于条件数：

!!! abstract "定理 2.1（正规方程的条件数）"
    设 $A\in\mathbb{R}^{m\times n}$ 列满秩，则
    
    $$\operatorname{cond}_2(A^TA)=\operatorname{cond}_2(A)^2.$$

??? note "证明"
    **要证**：对列满秩的 $A$ 有 $\operatorname{cond}_2(A^TA)=\operatorname{cond}_2(A)^2$。

    设 $A$ 的奇异值为 $\sigma_1\ge\cdots\ge\sigma_n>0$（即 $A^TA$ 的 $n$ 个特征值的非负平方根）。矩阵 $A^TA$ 是对称正定矩阵，其特征值为 $\sigma_1^2,\dots,\sigma_n^2$。于是
    
    $$\operatorname{cond}_2(A^TA)=\frac{\lambda_{\max}(A^TA)}{\lambda_{\min}(A^TA)}=\frac{\sigma_1^2}{\sigma_n^2}=\left(\frac{\sigma_1}{\sigma_n}\right)^2=\operatorname{cond}_2(A)^2.\qquad\square$$

条件数被平方意味着有效数字大约损失一半。例如 $\operatorname{cond}_2(A)=10^4$ 时，正规方程的条件数达到 $10^8$，在双精度下已相当危险。因此正规方程只适用于良态问题，实际计算更常用 QR 分解或 SVD。

## 3. QR 分解解法

### 3.1 化归为上三角方程组

设 $A=QR$ 是 $A$ 的 QR 分解（$Q$ 列正交，$R$ 为上三角）。由正交变换保持 2 范数，最小二乘残差可分解为与 $\boldsymbol{x}$ 有关和无关的两个正交部分，因此问题化为求解上三角方程组 $R\boldsymbol{x}=\boldsymbol{c}$，其中 $\boldsymbol{c}=Q^T\boldsymbol{b}$（$Q$ 为 $m\times n$ 的列正交阵，故 $\boldsymbol{c}$ 已是 $n$ 维）；具体分解式见定理 3.1 的证明。

!!! abstract "定理 3.1（QR 方法解最小二乘）"
    设 $A\in\mathbb{R}^{m\times n}$ 列满秩，$A=QR$ 为其 QR 分解，其中 $Q\in\mathbb{R}^{m\times n}$ 列正交，$R\in\mathbb{R}^{n\times n}$ 为上三角且对角元为正。令 $\boldsymbol{c}=Q^T\boldsymbol{b}$，则最小二乘解由回代 $R\boldsymbol{x}=\boldsymbol{c}$ 唯一确定，且最小残差为
    
    $$\|A\boldsymbol{x}-\boldsymbol{b}\|_2=\|(I-QQ^T)\boldsymbol{b}\|_2.$$

??? note "证明"
    **要证**：$\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2$ 可拆成只依赖 $\boldsymbol{x}$ 的项 $\|R\boldsymbol{x}-Q^T\boldsymbol{b}\|_2^2$ 与不含 $\boldsymbol{x}$ 的项 $\|(I-QQ^T)\boldsymbol{b}\|_2^2$ 之和，故最小值在 $R\boldsymbol{x}=Q^T\boldsymbol{b}$ 处取得，最小残差为 $\|(I-QQ^T)\boldsymbol{b}\|_2$。

    由 $A=QR$ 与 $Q^TQ=I$，对任意 $\boldsymbol{x}$ 有
    
    $$\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2=\|QR\boldsymbol{x}-\boldsymbol{b}\|_2^2=\|R\boldsymbol{x}-Q^T\boldsymbol{b}\|_2^2+\|(I-QQ^T)\boldsymbol{b}\|_2^2.$$
    
    这里用到正交分解 $\boldsymbol{b}=QQ^T\boldsymbol{b}+(I-QQ^T)\boldsymbol{b}$，两项互相正交。第二项不含 $\boldsymbol{x}$，故只需使第一项为零，即 $R\boldsymbol{x}=Q^T\boldsymbol{b}$。$R$ 非奇异，回代得唯一解。$\square$

QR 方法的运算量约为 $2mn^2-2n^3/3$，略多于正规方程，但只涉及正交变换，误差不被 $\operatorname{cond}(A)^2$ 放大，因此是满秩最小二乘问题的首选解法。

Householder QR 的一个实践优点是：无需显式形成 $Q$，只需把 $\boldsymbol{b}$ 依次作用同样的 Householder 变换，再回代即可；这使存储量与运算量都保持在 $O(mn)$ 与 $O(mn^2)$ 量级。

由于 $A^TA=R^TR$，$R$ 与 $A$ 的奇异值相同，$\operatorname{cond}_2(R)=\operatorname{cond}_2(A)$；这正是 QR 方法不放大条件数的原因。

需要注意，QR 方法并不显式求出 $A^TA$，而是直接对 $A$ 作 Householder 变换；回代只需求解 $n$ 阶上三角方程组 $R\boldsymbol{x}=\boldsymbol{c}$，其中 $\boldsymbol{c}=Q^T\boldsymbol{b}$。

!!! example "例 3.1（QR 解最小二乘）"
    设 $A=\begin{pmatrix}1&1\\1&-1\\1&0\end{pmatrix}$，$\boldsymbol{b}=(2,0,1)^T$，用 QR 分解求最小二乘解。

??? note "解答"
    两列已正交：$\boldsymbol{a}_1=(1,1,1)^T$，$\boldsymbol{a}_2=(1,-1,0)^T$，且 $\boldsymbol{a}_1^T\boldsymbol{a}_2=0$。故
    
    $$Q=\begin{pmatrix}\frac1{\sqrt3}&\frac1{\sqrt2}\\[2pt]\frac1{\sqrt3}&-\frac1{\sqrt2}\\[2pt]\frac1{\sqrt3}&0\end{pmatrix},\qquad R=\begin{pmatrix}\sqrt3&0\\0&\sqrt2\end{pmatrix}.$$
    
    $\boldsymbol{c}=Q^T\boldsymbol{b}=(\sqrt3,\sqrt2)^T$，回代得 $x_1=1$，$x_2=1$。此时 $A\boldsymbol{x}=(2,0,1)^T=\boldsymbol{b}$，残差为零。

## 4. 秩亏情形、SVD 与正则化

当 $A$ 列不满秩时，$A^TA$ 奇异，正规方程有无穷多解，QR 分解也不再唯一。此时通常要求在这些解中取 2 范数最小的一个，称为**最小范数解**（minimum norm solution）。

!!! abstract "定理 4.1（SVD 与最小范数解）"
    设 $A\in\mathbb{R}^{m\times n}$ 的奇异值分解为 $A=U\Sigma V^T$，$\operatorname{rank}(A)=r$。对任意 $\boldsymbol{b}\in\mathbb{R}^m$，最小二乘问题的所有解中唯一的最小范数解为
    
    $$\boldsymbol{x}^+=A^+\boldsymbol{b}=V\Sigma^+U^T\boldsymbol{b},$$
    
    其中 $A^+$ 是**Moore–Penrose 伪逆**（pseudoinverse），$\Sigma^+$ 把 $\Sigma$ 中非零奇异值取倒数后转置得到。

??? note "证明"
    **要证**：最小二乘问题的全部解中，2 范数最小者唯一，且恰为 $\boldsymbol{x}^+=V\Sigma^+U^T\boldsymbol{b}$。

    把 $\boldsymbol{x}$ 按 $V$ 的列分解为 $\boldsymbol{x}=V\boldsymbol{z}$，则 $\|A\boldsymbol{x}-\boldsymbol{b}\|_2=\|\Sigma\boldsymbol{z}-U^T\boldsymbol{b}\|_2$。记 $\boldsymbol{c}=U^T\boldsymbol{b}$，问题化为逐分量最小化 $(\sigma_i z_i-c_i)^2$：当 $i\le r$ 时取 $z_i=c_i/\sigma_i$；当 $i>r$ 时 $z_i$ 任意。要使 $\|\boldsymbol{x}\|_2=\|\boldsymbol{z}\|_2$ 最小，取 $z_i=0$（$i>r$），即 $\boldsymbol{x}=V\Sigma^+U^T\boldsymbol{b}$。$\square$

秩亏时还可以使用**截断 SVD**（truncated SVD）：只保留前 $k$ 个最大的奇异值，把 $A_k=U_k\Sigma_kV_k^T$ 当作 $A$ 的近似，再按 $\boldsymbol{x}_k=V_k\Sigma_k^{-1}U_k^T\boldsymbol{b}$ 求解。截断丢弃了由小奇异值对应的噪声方向，因而在信号处理与反问题中很常用。

秩亏时另一种常用手段是**Tikhonov 正则化**（Tikhonov regularization）：求解

$$\min_{\boldsymbol{x}}\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2+\mu\|\boldsymbol{x}\|_2^2,$$

其正规方程为 $(A^TA+\mu I)\boldsymbol{x}=A^T\boldsymbol{b}$。参数 $\mu>0$ 把 $A^TA$ 的最小特征值抬高到 $\mu$，从而改善条件数并在解的分量过大时施加惩罚；$\mu$ 的选择需要在拟合精度与稳定性之间权衡。

!!! example "例 4.1（秩亏最小二乘）"
    设 $A=\begin{pmatrix}1&1\\1&1\end{pmatrix}$，$\boldsymbol{b}=(2,0)^T$，求最小二乘解与最小范数解。

??? note "解答"
    正规方程为 $\begin{pmatrix}2&2\\2&2\end{pmatrix}\boldsymbol{x}=\begin{pmatrix}2\\2\end{pmatrix}$，即 $x_1+x_2=1$，全部解为 $(t,1-t)^T$。对任一这样的解 $A\boldsymbol{x}=(1,1)^T$，残差 $\boldsymbol{r}=A\boldsymbol{x}-\boldsymbol{b}=(1,1)^T-(2,0)^T=(-1,1)^T$，与 $t$ 无关，其 2 范数为 $\sqrt2$ 而非零；$A^T\boldsymbol{r}=(0,0)^T$ 验证了正规方程。最小范数解由 $t^2+(1-t)^2$ 最小得 $t=1/2$，即 $\boldsymbol{x}^+=(1/2,1/2)^T$。

## 5. 摄动分析

最小二乘解的敏感性比线性方程组更复杂：既要考虑 $\boldsymbol{b}$ 的扰动，又要考虑 $A$ 的扰动，而且残差较大时 $A$ 的扰动会被条件数的平方放大。

!!! abstract "定理 5.1（最小二乘解的摄动界）"
    设 $A\in\mathbb{R}^{m\times n}$ 列满秩，$\boldsymbol{x}$ 与 $\boldsymbol{x}+\delta\boldsymbol{x}$ 分别是 $A\boldsymbol{x}\approx\boldsymbol{b}$ 与 $(A+\delta A)(\boldsymbol{x}+\delta\boldsymbol{x})\approx\boldsymbol{b}+\delta\boldsymbol{b}$ 的最小二乘解。若 $\eta=\operatorname{cond}(A)\|\delta A\|/\|A\|<1$，则
    
    $$\frac{\|\delta\boldsymbol{x}\|}{\|\boldsymbol{x}\|}\le\frac{\operatorname{cond}(A)}{1-\eta}\frac{\|\delta\boldsymbol{b}\|}{\|\boldsymbol{b}\|}+\frac{\operatorname{cond}(A)^2}{1-\eta}\frac{\|\delta A\|}{\|A\|}.$$

??? note "证明"
    **要证**：当 $\eta=\operatorname{cond}(A)\|\delta A\|/\|A\|<1$ 时，

    $$\frac{\|\delta\boldsymbol{x}\|}{\|\boldsymbol{x}\|}\le\frac{\operatorname{cond}(A)}{1-\eta}\frac{\|\delta\boldsymbol{b}\|}{\|\boldsymbol{b}\|}+\frac{\operatorname{cond}(A)^2}{1-\eta}\frac{\|\delta A\|}{\|A\|}.$$

    由正规方程 $A^TA\boldsymbol{x}=A^T\boldsymbol{b}$，扰动后展开并略去二阶小量，得
    
    $$A^TA\,\delta\boldsymbol{x}\approx A^T\delta\boldsymbol{b}+\delta A^T(\boldsymbol{b}-A\boldsymbol{x})-(\delta A^T A+A^T\delta A)\boldsymbol{x}.$$
    
    注意到 $\boldsymbol{r}=\boldsymbol{b}-A\boldsymbol{x}\perp\mathcal{R}(A)$，故 $A^T\boldsymbol{r}=0$。两边左乘 $(A^TA)^{-1}$ 并取范数，利用 $\|(A^TA)^{-1}\|_2=1/\sigma_n^2$、$\|A\|_2=\sigma_1$，得
    
    $$\|\delta\boldsymbol{x}\|\le\frac{\|\delta\boldsymbol{b}\|}{\sigma_n}+\frac{\|\delta A\|\,\|\boldsymbol{r}\|}{\sigma_n^2}+\frac{2\sigma_1\|\delta A\|\,\|\boldsymbol{x}\|}{\sigma_n^2}.$$
    
    两边除以 $\|\boldsymbol{x}\|$。由 $\|\boldsymbol{r}\|_2\le\|\boldsymbol{b}\|_2$ 与 $\sigma_1\|\delta A\|_2/\sigma_n^2=\operatorname{cond}(A)^2\|\delta A\|_2/\|A\|_2$，后两项可合并为 $\operatorname{cond}(A)^2/(1-\eta)$ 倍的 $\|\delta A\|_2/\|A\|_2$（误差常数并入 $1/(1-\eta)$ 因子），于是

    $$\frac{\|\delta\boldsymbol{x}\|}{\|\boldsymbol{x}\|}\le\frac{\operatorname{cond}(A)}{1-\eta}\frac{\|\delta\boldsymbol{b}\|}{\|\boldsymbol{b}\|}+\frac{\operatorname{cond}(A)^2}{1-\eta}\frac{\|\delta A\|}{\|A\|},$$

    这正是定理 5.1 给出的界：第二项中的 $\operatorname{cond}(A)^2$ 说明残差较大时 $A$ 的扰动被条件数的平方放大。$\square$

定理 5.1 提示：残差很大的最小二乘问题对 $A$ 的扰动特别敏感，此时应优先使用 QR 或 SVD 等稳定算法，并考虑正则化。

若只关心残差本身，则其相对变化由 $\operatorname{cond}(A)$ 控制而不是平方项：$\|\delta\boldsymbol{r}\|/\|\boldsymbol{r}\|$ 的量级为 $\operatorname{cond}(A)\|\delta A\|/\|A\|$。因此“解敏感”与“残差敏感”是两件不同的事，前者可能远大于后者。

## 例题

!!! example "例 6.1（正规方程与 QR 的比较）"
    设 $A=\begin{pmatrix}1&1\\1&1+10^{-8}\\1&1\end{pmatrix}$，$\boldsymbol{b}=(1,1,1)^T$。说明为什么用正规方程求解可能失败，而 QR 方法仍可给出合理结果。

??? note "解答"
    $A$ 的两列几乎相同，$\operatorname{cond}_2(A)$ 约为 $10^8$，故 $\operatorname{cond}_2(A^TA)$ 约为 $10^{16}$，已超过双精度有效位数。正规方程在形成 $A^TA$ 时把 $10^{-8}$ 的差异平方成 $10^{-16}$，该信息在舍入中完全丢失。QR 方法直接对 $A$ 作正交变换，只引入与 $\operatorname{cond}(A)$ 同阶的误差，因此尚能保留部分有效信息；若需要更高精度，应使用 SVD 或正则化。$\square$

## 习题

1. 对数据 $(1,1),(2,2),(3,4)$ 拟合直线 $y=c+dt$，写出正规方程并求解。
2. 设 $A=\begin{pmatrix}1&2\\1&2\\1&2\end{pmatrix}$，$\boldsymbol{b}=(1,2,3)^T$，求全部最小二乘解及最小范数解。
3. 证明：若 $A$ 是 $n$ 阶非奇异矩阵，则 $\operatorname{cond}_2(A^TA)=\operatorname{cond}_2(A)^2$。
4. 设 $A=QR$ 为列满秩矩阵的 QR 分解，证明最小二乘残差 $\boldsymbol{r}$ 满足 $Q^T\boldsymbol{r}=0$。

??? note "习题答案"
    **1.** $A^TA=\begin{pmatrix}3&6\\6&14\end{pmatrix}$，$A^T\boldsymbol{b}=(7,17)^T$。解得 $d=1.5$，$c=-2/3$，直线为 $y=-0.667+1.5t$。
    
    **2.** $A^TA=\begin{pmatrix}3&6\\6&12\end{pmatrix}$，$A^T\boldsymbol{b}=(6,12)^T$，方程只有 $x_1+2x_2=2$。全部解为 $(2-2t,t)^T$，$\|\boldsymbol{x}\|_2^2=(2-2t)^2+t^2=5t^2-8t+4$ 在 $t=4/5$ 取最小，即最小范数解为 $(2/5,4/5)^T$。
    
    **3.** $A^TA$ 的特征值为 $A$ 的奇异值的平方，故 $\operatorname{cond}_2(A^TA)=\sigma_{\max}^2/\sigma_{\min}^2=\operatorname{cond}_2(A)^2$。
    
    **4.** 最小二乘解满足 $A^T\boldsymbol{r}=0$，而 $A=QR$，故 $R^TQ^T\boldsymbol{r}=0$。$R$ 非奇异，$R^T$ 可逆，故 $Q^T\boldsymbol{r}=0$。

## 相关页面

- 先修：[正交变换与 QR 分解](orthogonal-qr.md)、[向量范数与矩阵范数](norms.md)
- 后续：[奇异值分解与低秩逼近](svd.md)、[特征值问题的数值方法](eigenvalue.md)
- 应用：[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)、[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)

## 教材出处

教材：*数值线性代数*（徐树方、高立、张平文，第二版，北京大学出版社），第 3 章。