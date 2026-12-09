# 正交变换与 QR 分解

正交变换不改变向量的 2 范数，因而不会放大舍入误差，是数值线性代数中最可靠的变换类。本页介绍 Householder 变换、Givens 变换与 Gram-Schmidt 正交化，证明 QR 分解的存在唯一性，并比较这些算法的数值稳定性。

!!! tip "前置与后续"
    前置：[向量范数与矩阵范数](norms.md)、[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)。后续阅读：[最小二乘问题](least-squares.md)、[奇异值分解与低秩逼近](svd.md)；正交化的算法视角见[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)。

## 1. 正交矩阵与正交变换

!!! abstract "定义 1.1（正交矩阵）"
    设 $Q\in\mathbb{R}^{n\times n}$。若
    
    $$Q^TQ=QQ^T=I,$$
    
    则称 $Q$ 为**正交矩阵**（orthogonal matrix）。正交矩阵的列（或行）构成 $\mathbb{R}^n$ 的一组标准正交基。

正交矩阵满足 $Q^{-1}=Q^T$，因此求逆不需要任何运算。若 $Q$ 还是对称的，则 $Q^2=I$，这种正交变换称为**对合**（involution），Householder 变换就是典型例子。正交矩阵的行列式只能为 $\pm 1$，因为 $\det(Q)^2=\det(Q^TQ)=1$。行列式为 $1$ 的正交矩阵对应旋转，为 $-1$ 的对应反射；Givens 变换是旋转，Householder 变换是反射，两者可以组合生成任意正交矩阵。

正因为正交变换保持 2 范数，基于它的算法不会把误差放大；这也是正交三角化在数值线性代数中处于中心地位的根本原因。

!!! abstract "定理 1.1（正交变换保持内积与范数）"
    设 $Q$ 是正交矩阵，则对任意 $\boldsymbol{x},\boldsymbol{y}\in\mathbb{R}^n$ 有
    
    $$(Q\boldsymbol{x})^T(Q\boldsymbol{y})=\boldsymbol{x}^T\boldsymbol{y},\qquad \|Q\boldsymbol{x}\|_2=\|\boldsymbol{x}\|_2.$$
    
    从而 $\|Q\|_2=1$，$\operatorname{cond}_2(Q)=1$。

??? note "证明"
    **要证**：对任意 $\boldsymbol{x},\boldsymbol{y}$ 有 $(Q\boldsymbol{x})^T(Q\boldsymbol{y})=\boldsymbol{x}^T\boldsymbol{y}$ 与 $\|Q\boldsymbol{x}\|_2=\|\boldsymbol{x}\|_2$，并由此得出 $\|Q\|_2=1$、$\operatorname{cond}_2(Q)=1$。

    由正交性 $Q^TQ=I$，直接计算
    
    $$(Q\boldsymbol{x})^T(Q\boldsymbol{y})=\boldsymbol{x}^TQ^TQ\boldsymbol{y}=\boldsymbol{x}^T\boldsymbol{y}.$$
    
    取 $\boldsymbol{y}=\boldsymbol{x}$ 得 $\|Q\boldsymbol{x}\|_2^2=\|\boldsymbol{x}\|_2^2$，即 $\|Q\boldsymbol{x}\|_2=\|\boldsymbol{x}\|_2$。由定义 $\|Q\|_2=\max_{\|\boldsymbol{x}\|_2=1}\|Q\boldsymbol{x}\|_2=1$，又 $Q^{-1}=Q^T$ 也是正交矩阵，故 $\operatorname{cond}_2(Q)=\|Q\|_2\|Q^{-1}\|_2=1$。$\square$

!!! example "例 1.1"
    验证 $Q=\frac{1}{\sqrt{2}}\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ 是正交矩阵，并求 $\operatorname{cond}_2(Q)$。

??? note "解答"
    直接计算
    
    $$Q^TQ=\frac{1}{2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}\begin{pmatrix}1&1\\1&-1\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}.$$
    
    故 $Q$ 正交。由定理 1.1，$\|Q\|_2=\|Q^{-1}\|_2=1$，所以 $\operatorname{cond}_2(Q)=1$。

## 2. Householder 变换

### 2.1 Householder 变换的定义与消元

!!! abstract "定义 2.1（Householder 变换）"
    设 $\boldsymbol{v}\in\mathbb{R}^n$ 非零，定义
    
    $$H=I-2\frac{\boldsymbol{v}\boldsymbol{v}^T}{\boldsymbol{v}^T\boldsymbol{v}}.$$
    
    称 $H$ 为 **Householder 变换**（Householder transformation），$\boldsymbol{v}$ 为**反射向量**。

几何上，$H$ 把向量关于与 $\boldsymbol{v}$ 垂直的超平面作镜面反射。它满足 $H=H^T$ 与 $H^2=I$，因而是对称正交矩阵，且 $\det H=-1$。

!!! abstract "定理 2.1（Householder 消元）"
    设 $\boldsymbol{x}\in\mathbb{R}^n$，$\boldsymbol{x}\ne\boldsymbol{0}$，记 $\alpha=\|\boldsymbol{x}\|_2$，$\boldsymbol{e}_1=(1,0,\dots,0)^T$ 是第一个单位向量。取 $\boldsymbol{v}=\boldsymbol{x}+\alpha\boldsymbol{e}_1$（当 $x_1\ge 0$）或 $\boldsymbol{v}=\boldsymbol{x}-\alpha\boldsymbol{e}_1$（当 $x_1<0$），则相应的 Householder 矩阵 $H=I-2\boldsymbol{v}\boldsymbol{v}^T/(\boldsymbol{v}^T\boldsymbol{v})$ 满足
    
    $$H\boldsymbol{x}=-\alpha\boldsymbol{e}_1\quad\text{或}\quad H\boldsymbol{x}=\alpha\boldsymbol{e}_1.$$
    
    即一次 Householder 变换可把 $\boldsymbol{x}$ 除第一个分量外的所有分量消为零。

??? note "证明"
    **要证**：当 $x_1\ge0$ 时，取 $\boldsymbol{v}=\boldsymbol{x}+\alpha\boldsymbol{e}_1$ 的 Householder 矩阵满足 $H\boldsymbol{x}=-\alpha\boldsymbol{e}_1$（$x_1<0$ 时取 $\boldsymbol{v}=\boldsymbol{x}-\alpha\boldsymbol{e}_1$，则 $H\boldsymbol{x}=\alpha\boldsymbol{e}_1$）。

    只证 $x_1\ge 0$ 的情形，取 $\boldsymbol{v}=\boldsymbol{x}+\alpha\boldsymbol{e}_1$。由 $\|\boldsymbol{x}\|_2=\alpha$，
    
    $$\boldsymbol{v}^T\boldsymbol{v}=\|\boldsymbol{x}\|^2+2\alpha x_1+\alpha^2=2\alpha(\alpha+x_1),$$
    
    $$\boldsymbol{v}^T\boldsymbol{x}=\|\boldsymbol{x}\|^2+\alpha x_1=\alpha(\alpha+x_1).$$
    
    因此 $2\boldsymbol{v}^T\boldsymbol{x}/\boldsymbol{v}^T\boldsymbol{v}=1$，从而
    
    $$H\boldsymbol{x}=\boldsymbol{x}-\frac{2\boldsymbol{v}^T\boldsymbol{x}}{\boldsymbol{v}^T\boldsymbol{v}}\boldsymbol{v}=\boldsymbol{x}-\boldsymbol{v}=-\alpha\boldsymbol{e}_1.$$
    
    另一情形同理。$\square$

选择 $\boldsymbol{v}=\boldsymbol{x}+\operatorname{sgn}(x_1)\|\boldsymbol{x}\|\boldsymbol{e}_1$ 是为了避免 $x_1$ 与 $\alpha$ 相消造成的精度损失；若 $x_1<0$ 仍取加号，$\boldsymbol{v}$ 的第一个分量可能接近于零，导致灾难性抵消。

### 2.2 Householder QR 算法

对 $j=1,2,\dots,n$ 依次执行：

1. 取当前矩阵第 $j$ 列的第 $j$ 至 $m$ 个分量组成向量 $\boldsymbol{x}$；
2. 构造 Householder 矩阵 $H_j$，使 $H_j\boldsymbol{x}=\alpha\boldsymbol{e}_1$；
3. 把 $H_j$ 作用到当前矩阵的第 $j$ 至 $m$ 行；
4. 记录 $H_j$，供最后形成 $Q$ 使用。

最终 $R$ 为上三角矩阵，$Q=H_1H_2\cdots H_n$ 的列正交，且 $A=QR$。由于每一步只更新右下角子块，Householder QR 的总运算量约为 $2mn^2-2n^3/3$。

!!! example "例 2.1（消去向量尾部）"
    求 Householder 变换把 $\boldsymbol{x}=(3,4,0)^T$ 变为 $\alpha\boldsymbol{e}_1$ 的形式。

??? note "解答"
    $\alpha=\|\boldsymbol{x}\|_2=5$，取 $\boldsymbol{v}=\boldsymbol{x}+5\boldsymbol{e}_1=(8,4,0)^T$。于是
    
    $$H=I-2\frac{\boldsymbol{v}\boldsymbol{v}^T}{\boldsymbol{v}^T\boldsymbol{v}}=I-\frac{1}{40}\begin{pmatrix}64&32&0\\32&16&0\\0&0&0\end{pmatrix}=\begin{pmatrix}-0.6&-0.8&0\\-0.8&0.6&0\\0&0&1\end{pmatrix}.$$
    
    直接计算 $H\boldsymbol{x}=(-5,0,0)^T$，符合定理。

## 3. Givens 变换

### 3.1 平面旋转

!!! abstract "定义 3.1（Givens 变换）"
    设 $1\le i<k\le n$，$c^2+s^2=1$。在单位矩阵的第 $i$、$k$ 行与第 $i$、$k$ 列交叉位置填入
    
    $$G(i,k)=\begin{pmatrix}c&s\\-s&c\end{pmatrix},$$
    
    其余位置与单位矩阵相同，称 $G(i,k)$ 为 **Givens 变换**（Givens transformation）或**平面旋转**（plane rotation）。

Givens 变换只作用于两个坐标，其余分量不变，因此适合稀疏矩阵和并行计算。对向量 $\boldsymbol{x}$，为把第 $k$ 个分量消为零，取

$$c=\frac{x_i}{\sqrt{x_i^2+x_k^2}},\qquad s=\frac{x_k}{\sqrt{x_i^2+x_k^2}}.$$

则 $(G\boldsymbol{x})_i=\sqrt{x_i^2+x_k^2}$，$(G\boldsymbol{x})_k=0$。每次旋转只引入 $O(1)$ 个运算，但逐列消元的总运算量仍为 $O(n^3)$ 量级。

### 3.2 Givens QR 的消元顺序

按列从左到右处理：对第 $j$ 列，依次用 $G(j,k)$（$k=j+1,\dots,m$）把对角线以下的元素消为零。每消去一个元素只需计算 $c,s$ 并更新两行，因而特别适合按行分块并行，也适合只消去少数非零元的稀疏情形。

## 4. Gram-Schmidt 正交化与 QR 分解

**Gram-Schmidt 正交化**（Gram-Schmidt orthogonalization）把线性无关的列向量 $\boldsymbol{a}_1,\dots,\boldsymbol{a}_n$ 逐列化为标准正交向量：

$$\boldsymbol{q}_j=\frac{\boldsymbol{a}_j-\sum_{i=1}^{j-1}(\boldsymbol{q}_i^T\boldsymbol{a}_j)\boldsymbol{q}_i}{\|\boldsymbol{a}_j-\sum_{i=1}^{j-1}(\boldsymbol{q}_i^T\boldsymbol{a}_j)\boldsymbol{q}_i\|_2}.$$

把每步的系数 $r_{ij}=\boldsymbol{q}_i^T\boldsymbol{a}_j$ 与 $r_{jj}$ 收集起来，就得到 $A=QR$。实际计算中按列更新的顺序不同，分为**经典 Gram-Schmidt**（CGS）与**修正 Gram-Schmidt**（MGS）；后者先算 $\boldsymbol{q}_1$ 并从后续所有列中减去其分量，再处理 $\boldsymbol{q}_2$，数值上更稳定。

CGS 与 MGS 的数学公式完全相同，差别在于舍入误差的累积方式：CGS 先算全部内积再统一相减，误差在投影系数中累积；MGS 每得到一个新正交向量就立即从剩余列中扣除其分量，使后续内积的计算基于已更新的列，正交性误差通常小一个数量级。

!!! abstract "定理 4.1（QR 分解的存在唯一性）"
    设 $A\in\mathbb{R}^{m\times n}$（$m\ge n$）列满秩，则存在列正交（即 $Q^TQ=I_n$）的 $Q\in\mathbb{R}^{m\times n}$ 与对角元全正的上三角矩阵 $R\in\mathbb{R}^{n\times n}$，使
    
    $$A=QR.$$
    
    若规定 $R$ 的对角元为正，则分解是唯一的。

??? note "证明"
    **要证**：列满秩的 $A$ 可写成 $A=QR$，其中 $Q$ 列正交、$R$ 是对角元全正的上三角阵；且在 $R$ 对角元为正的约束下 $Q$ 与 $R$ 都是唯一的。

    存在性由 Gram-Schmidt 过程给出：对 $A$ 的列向量依次正交化并单位化，得到 $\boldsymbol{q}_1,\dots,\boldsymbol{q}_n$；把 $\boldsymbol{a}_j$ 用 $\boldsymbol{q}_1,\dots,\boldsymbol{q}_j$ 展开，系数即 $r_{ij}$（$i\le j$），且 $r_{jj}=\|\boldsymbol{a}_j-\sum_{i<j}r_{ij}\boldsymbol{q}_i\|_2>0$。于是 $A=QR$。
    
    唯一性：若 $Q_1R_1=Q_2R_2$，则 $Q_2^TQ_1=R_2R_1^{-1}$。左端是正交矩阵，右端是上三角矩阵；上三角的正交矩阵必为对角矩阵，且对角元为 $\pm 1$。由 $R_1,R_2$ 对角元均为正，得 $R_2R_1^{-1}=I$，从而 $R_1=R_2$、$Q_1=Q_2$。$\square$

!!! example "例 4.1（Gram-Schmidt 求 QR）"
    设 $A=(\boldsymbol{a}_1,\boldsymbol{a}_2,\boldsymbol{a}_3)$，其中 $\boldsymbol{a}_1=(1,1,0)^T$，$\boldsymbol{a}_2=(1,0,1)^T$，$\boldsymbol{a}_3=(0,1,1)^T$，求 QR 分解。

??? note "解答"
    $\boldsymbol{q}_1=(1,1,0)^T/\sqrt{2}$。计算
    
    $$\boldsymbol{v}_2=\boldsymbol{a}_2-(\boldsymbol{q}_1^T\boldsymbol{a}_2)\boldsymbol{q}_1=\left(\tfrac12,-\tfrac12,1\right)^T,\qquad \boldsymbol{q}_2=\frac{1}{\sqrt{6}}(1,-1,2)^T.$$
    
    类似地 $\boldsymbol{v}_3=(-\tfrac23,\tfrac23,\tfrac23)^T$，$\boldsymbol{q}_3=\frac{1}{\sqrt{3}}(-1,1,1)^T$。因此
    
    $$Q=\begin{pmatrix}\frac{1}{\sqrt2}&\frac{1}{\sqrt6}&-\frac{1}{\sqrt3}\\[2pt]\frac{1}{\sqrt2}&-\frac{1}{\sqrt6}&\frac{1}{\sqrt3}\\[2pt]0&\frac{2}{\sqrt6}&\frac{1}{\sqrt3}\end{pmatrix},\qquad R=\begin{pmatrix}\sqrt2&\frac{1}{\sqrt2}&\frac{1}{\sqrt2}\\0&\sqrt{\frac32}&\frac{1}{\sqrt6}\\0&0&\frac{2}{\sqrt3}\end{pmatrix}.$$

## 5. 数值稳定性比较

三种正交化方法的舍入误差行为差别很大。判断标准是：计算得到的 $\hat Q$ 与 $\hat R$ 是否精确满足某个扰动矩阵的分解 $A+\delta A=\hat Q\hat R$，且 $\|\delta A\|$ 是否与机器精度同阶。

!!! abstract "定理 5.1（Householder QR 的向后稳定性）"
    用 Householder 变换计算 $A=QR$（$A\in\mathbb{R}^{m\times n}$ 列满秩），所得 $\hat Q,\hat R$ 满足
    
    $$A+\delta A=\hat Q\hat R,\qquad \|\delta A\|_2\le c\,n^2u\,\|A\|_2,$$
    
    其中 $u$ 是机器精度，$c$ 是与 $m,n$ 无关的常数。因此 Householder QR 是**向后稳定**的。

??? note "证明"
    **要证**：Householder QR 算出的因子满足 $A+\delta A=\hat Q\hat R$，且 $\|\delta A\|_2\le c\,n^2u\,\|A\|_2$，其中 $c$ 与 $m,n$ 无关。

    每一步 Householder 变换只涉及正交变换与一次外积更新。正交变换不放大 2 范数，而更新第 $j$ 列时的舍入误差可归结为该列的一个扰动，其 2 范数不超过 $c_1 n u$ 乘以该列范数。逐列累积 $n$ 步，得到总扰动 $\|\delta A\|_2\le c\,n^2u\|A\|_2$。由于每一步都是正交变换，误差不会像消去法那样被增长因子放大，故结论成立。$\square$

相比之下，经典 Gram-Schmidt 在 $A$ 条件数很大时会严重丢失正交性：$\|\hat Q^T\hat Q-I\|_2$ 可达 $\operatorname{cond}(A)$ 的量级；修正 Gram-Schmidt 有明显改善，但在极端病态时仍可能失效。另一条常见途径是解正规方程 $A^TA\boldsymbol{x}=A^T\boldsymbol{b}$，它把条件数平方为 $\operatorname{cond}(A)^2$，因此当 $\operatorname{cond}(A)$ 较大时极不可取。Householder QR 以约 $2mn^2-2n^3/3$ 次运算换取稳定，是求解最小二乘问题的标准方法。

实际选择可归纳为：$A$ 稠密且条件数可能较大时首选 Householder QR；矩阵稀疏或需要并行时用 Givens QR；迭代求解大型最小二乘问题常用 MGS 或其变体；CGS 只适合教学与极良态问题。所有正交化方法都优于显式形成并求解正规方程，后者在 $\operatorname{cond}(A)>10^4$ 时通常已不可信。

后向稳定性只说明算法等价于对 $A$ 的小扰动做精确 QR，并不直接保证最小二乘解的误差小；解的精度还取决于 $\operatorname{cond}(A)$。

对接近秩亏的矩阵，普通 QR 无法可靠判断数值秩，此时应使用列主元 QR（rank-revealing QR）或 SVD。

## 例题

!!! example "例 6.1（Householder QR 一列）"
    设 $A=\begin{pmatrix}3&1\\4&2\\0&1\end{pmatrix}$。用一次 Householder 变换把第一列化为 $(5,0,0)^T$，写出变换后的矩阵。

??? note "解答"
    第一列 $\boldsymbol{x}=(3,4,0)^T$，由例 2.1 的 $H$，
    
    $$HA=\begin{pmatrix}-0.6&-0.8&0\\-0.8&0.6&0\\0&0&1\end{pmatrix}\begin{pmatrix}3&1\\4&2\\0&1\end{pmatrix}=\begin{pmatrix}-5&-2.2\\0&0.4\\0&1\end{pmatrix}.$$
    
    第一列已变为 $(-5,0,0)^T$，再对右下角子块继续做 Householder 变换即可完成 QR 分解。

## 习题

1. 证明：若 $Q$ 是正交矩阵，则 $\|QA\|_2=\|A\|_2$、$\|QA\|_F=\|A\|_F$。
2. 设 $\boldsymbol{x}=(1,2,2)^T$，求 Householder 向量 $\boldsymbol{v}$ 与矩阵 $H$，使 $H\boldsymbol{x}=\pm\|\boldsymbol{x}\|_2\boldsymbol{e}_1$。
3. 用 Givens 变换消去 $\boldsymbol{x}=(3,4)^T$ 的第二个分量，写出旋转矩阵并验证结果。
4. 说明为什么用正规方程求解最小二乘问题会损失精度，而 QR 方法不会。

??? note "习题答案"
    **1.** $\|QA\boldsymbol{x}\|_2=\|A\boldsymbol{x}\|_2$ 对一切 $\boldsymbol{x}$ 成立，故 $\|QA\|_2=\max_{\|\boldsymbol{x}\|=1}\|QA\boldsymbol{x}\|_2=\|A\|_2$。Frobenius 范数在正交变换下不变，因为 $\|QA\|_F^2=\operatorname{tr}(A^TQ^TQA)=\operatorname{tr}(A^TA)=\|A\|_F^2$。
    
    **2.** $\|\boldsymbol{x}\|_2=3$，取 $x_1\ge 0$ 对应的 $\boldsymbol{v}=\boldsymbol{x}+3\boldsymbol{e}_1=(4,2,2)^T$，$\boldsymbol{v}^T\boldsymbol{v}=24$，$H=I-\frac{1}{12}\boldsymbol{v}\boldsymbol{v}^T$。由定理 2.1，$H\boldsymbol{x}=-\|\boldsymbol{x}\|_2\boldsymbol{e}_1=(-3,0,0)^T$；若改取 $\boldsymbol{v}=\boldsymbol{x}-3\boldsymbol{e}_1=(-2,2,2)^T$，则 $H\boldsymbol{x}=(3,0,0)^T$。
    
    **3.** $c=3/5$，$s=4/5$，$G=\begin{pmatrix}3/5&4/5\\-4/5&3/5\end{pmatrix}$，$G\boldsymbol{x}=(5,0)^T$。
    
    **4.** 正规方程的系数矩阵为 $A^TA$，其条件数是 $\operatorname{cond}(A)^2$，右端扰动与舍入误差都被平方放大；QR 方法只涉及正交变换，条件数为 $\operatorname{cond}(A)$，且 Householder QR 向后稳定。

## 相关页面

- 先修：[向量范数与矩阵范数](norms.md)、[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)
- 后续：[最小二乘问题](least-squares.md)、[奇异值分解与低秩逼近](svd.md)
- 相关：[特征值问题的数值方法](eigenvalue.md)（QR 算法）、[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)

## 教材出处

教材：*数值线性代数*（徐树方、高立、张平文，第二版，北京大学出版社），第 3 章。