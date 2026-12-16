# 正交变换与 QR 分解

正交变换保持向量的 2 范数，因而不会放大舍入误差，是构造数值稳定算法的核心工具。本页从最小二乘问题出发，介绍 Householder 变换、Givens 变换与 Gram-Schmidt 正交化，建立 QR 分解的存在唯一性，并用正交变换法求解最小二乘问题。

!!! tip "前置与后续"
    前置：[向量范数与矩阵范数](norms.md)、[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)。后续阅读：[最小二乘问题](least-squares.md)、[奇异值分解与低秩逼近](svd.md)、[特征值问题的数值方法](eigenvalue.md)。

## 1. 最小二乘问题与正交变换

测量与拟合中常遇到方程个数多于未知数的超定方程组 $A\boldsymbol{x}=\boldsymbol{b}$。此时一般没有精确解，只能要求残向量 $\boldsymbol{r}(\boldsymbol{x})=\boldsymbol{b}-A\boldsymbol{x}$ 的 2 范数尽可能小。几何上，这就是把 $\boldsymbol{b}$ 正交投影到 $A$ 的列空间 $\mathcal{R}(A)$ 上。

!!! abstract "定义 1.1（线性最小二乘问题）"
    设 $A\in\mathbb{R}^{m\times n}$，$\boldsymbol{b}\in\mathbb{R}^m$。求 $\boldsymbol{x}\in\mathbb{R}^n$，使

    $$\|\boldsymbol{b}-A\boldsymbol{x}\|_2=\min_{\boldsymbol{y}\in\mathbb{R}^n}\|\boldsymbol{b}-A\boldsymbol{y}\|_2.$$

    称此问题为**线性最小二乘问题**（linear least squares problem），$\boldsymbol{r}(\boldsymbol{x})=\boldsymbol{b}-A\boldsymbol{x}$ 称为**残向量**。

!!! abstract "定理 1.1（法方程组）"
    $\boldsymbol{x}$ 是最小二乘问题的解，当且仅当

    $$A^TA\boldsymbol{x}=A^T\boldsymbol{b}.$$

    若 $A$ 列满秩，则 $A^TA$ 对称正定，解唯一。

??? note "证明"
    **要证**：$\boldsymbol{x}$ 是最小二乘问题的解，当且仅当 $A^TA\boldsymbol{x}=A^T\boldsymbol{b}$；且 $A$ 列满秩时解唯一。

    **已知**：$\boldsymbol{r}=\boldsymbol{b}-A\boldsymbol{x}$。

    **第一步**：若 $\boldsymbol{x}$ 是解，则对任意 $\boldsymbol{h}\in\mathbb{R}^n$ 和实数 $t$，函数 $f(t)=\|\boldsymbol{b}-A(\boldsymbol{x}+t\boldsymbol{h})\|_2^2$ 在 $t=0$ 取极小，故 $f'(0)=-2\boldsymbol{h}^TA^T\boldsymbol{r}=0$。令 $\boldsymbol{h}$ 取遍标准基即得 $A^T\boldsymbol{r}=0$，即 $A^TA\boldsymbol{x}=A^T\boldsymbol{b}$。

    **第二步**：反之，若 $A^T\boldsymbol{r}=0$，则对任意 $\boldsymbol{h}$，

    $$\|\boldsymbol{b}-A(\boldsymbol{x}+\boldsymbol{h})\|_2^2=\|\boldsymbol{r}-A\boldsymbol{h}\|_2^2=\|\boldsymbol{r}\|_2^2+\|A\boldsymbol{h}\|_2^2\ge\|\boldsymbol{r}\|_2^2,$$

    故 $\boldsymbol{x}$ 是解。

    **结论**：两条等价关系成立；当 $A$ 列满秩时 $A^TA$ 正定，法方程有唯一解，故最小二乘解唯一。 $\square$

若直接形成法方程组再作 Cholesky 分解，条件数会被平方。最小二乘问题的条件数为 $\kappa_2(A)=\|A\|_2\|A^\dagger\|_2$，其中 $A^\dagger=(A^TA)^{-1}A^T$。

!!! abstract "定理 1.2（法方程的条件数）"
    设 $A$ 列满秩，则

    $$\kappa_2(A^TA)=\kappa_2(A)^2.$$

??? note "证明"
    **要证**：$\kappa_2(A^TA)=\kappa_2(A)^2$。

    **已知**：$A$ 列满秩，$A^\dagger=(A^TA)^{-1}A^T$，且 $\|A^TA\|_2=\|A\|_2^2$。

    **第一步**：由 $A^\dagger(A^\dagger)^T=(A^TA)^{-1}$ 得 $\|(A^TA)^{-1}\|_2=\|A^\dagger(A^\dagger)^T\|_2=\|A^\dagger\|_2^2$。

    **第二步**：于是

    $$\kappa_2(A^TA)=\|A^TA\|_2\|(A^TA)^{-1}\|_2=\|A\|_2^2\|A^\dagger\|_2^2=\kappa_2(A)^2.$$

    **结论**：$\kappa_2(A^TA)=\kappa_2(A)^2$。 $\square$

## 2. Householder 变换

高斯变换可以用初等下三角阵把给定向量的若干分量化为零；其正交版本是 Householder 变换，它用一次镜像反射把向量变为沿第一个坐标轴的方向。

!!! abstract "定义 2.1（Householder 变换）"
    设 $\boldsymbol{w}\in\mathbb{R}^n$ 且 $\|\boldsymbol{w}\|_2=1$，定义

    $$H=I-2\boldsymbol{w}\boldsymbol{w}^T.$$

    称 $H$ 为**Householder 变换**（Householder transformation），也称初等反射矩阵或镜像变换。

!!! abstract "定理 2.1（Householder 变换的性质）"
    设 $H=I-2\boldsymbol{w}\boldsymbol{w}^T$ 且 $\|\boldsymbol{w}\|_2=1$，则：

    1. 对称性：$H^T=H$；
    2. 正交性：$H^TH=I$；
    3. 对合性：$H^2=I$；
    4. 反射性：$H\boldsymbol{x}$ 是 $\boldsymbol{x}$ 关于 $\operatorname{span}\{\boldsymbol{w}\}^\perp$ 的镜像反射。

??? note "证明"
    **要证**：$H$ 对称、正交、对合，并且 $H\boldsymbol{x}$ 是 $\boldsymbol{x}$ 关于 $\operatorname{span}\{\boldsymbol{w}\}^\perp$ 的镜像反射。

    **已知**：$\|\boldsymbol{w}\|_2=1$，即 $\boldsymbol{w}^T\boldsymbol{w}=1$。

    **第一步**：由 $(\boldsymbol{w}\boldsymbol{w}^T)^T=\boldsymbol{w}\boldsymbol{w}^T$ 得 $H^T=H$。

    **第二步**：由 $H^TH=H^2$ 以及 $\boldsymbol{w}^T\boldsymbol{w}=1$，

    $$H^2=(I-2\boldsymbol{w}\boldsymbol{w}^T)^2=I-4\boldsymbol{w}\boldsymbol{w}^T+4\boldsymbol{w}\boldsymbol{w}^T\boldsymbol{w}\boldsymbol{w}^T=I,$$

    故 $H$ 正交且对合。

    **第三步**：把 $\boldsymbol{x}$ 写成 $\boldsymbol{x}=\boldsymbol{u}+\alpha\boldsymbol{w}$，其中 $\boldsymbol{u}\perp\boldsymbol{w}$，则 $H\boldsymbol{x}=\boldsymbol{u}-\alpha\boldsymbol{w}$，这正是关于 $\operatorname{span}\{\boldsymbol{w}\}^\perp$ 的镜像反射。

    **结论**：四条性质全部成立。 $\square$

!!! abstract "定理 2.2（Householder 消元）"
    设 $0\ne\boldsymbol{x}\in\mathbb{R}^n$，取 $\alpha=\pm\|\boldsymbol{x}\|_2$ 使 $\boldsymbol{x}-\alpha\boldsymbol{e}_1\ne\boldsymbol{0}$，并令

    $$\boldsymbol{w}=\frac{\boldsymbol{x}-\alpha\boldsymbol{e}_1}{\|\boldsymbol{x}-\alpha\boldsymbol{e}_1\|_2}.$$

    则 $H=I-2\boldsymbol{w}\boldsymbol{w}^T$ 满足 $H\boldsymbol{x}=\alpha\boldsymbol{e}_1$。

??? note "证明"
    **要证**：$H\boldsymbol{x}=\alpha\boldsymbol{e}_1$。

    **已知**：$\alpha^2=\|\boldsymbol{x}\|_2^2$，$\boldsymbol{v}=\boldsymbol{x}-\alpha\boldsymbol{e}_1\ne\boldsymbol{0}$，$\boldsymbol{w}=\boldsymbol{v}/\|\boldsymbol{v}\|_2$。

    **第一步**：计算

    $$\boldsymbol{v}^T\boldsymbol{x}=\|\boldsymbol{x}\|_2^2-\alpha x_1=\alpha(\alpha-x_1),$$

    且

    $$\|\boldsymbol{v}\|_2^2=\|\boldsymbol{x}\|_2^2-2\alpha x_1+\alpha^2=2\alpha(\alpha-x_1)=2\boldsymbol{v}^T\boldsymbol{x}.$$

    **第二步**：于是

    $$H\boldsymbol{x}=\boldsymbol{x}-2\frac{\boldsymbol{v}^T\boldsymbol{x}}{\|\boldsymbol{v}\|_2^2}\boldsymbol{v}=\boldsymbol{x}-\boldsymbol{v}=\alpha\boldsymbol{e}_1.$$

    **结论**：$H\boldsymbol{x}=\alpha\boldsymbol{e}_1$。 $\square$

为得到正的 $\alpha=\|\boldsymbol{x}\|_2$，应取 $\boldsymbol{v}=\boldsymbol{x}-\|\boldsymbol{x}\|_2\boldsymbol{e}_1$。但当 $x_1>0$ 且 $\boldsymbol{x}$ 接近 $\boldsymbol{e}_1$ 方向时，直接计算 $v_1=x_1-\|\boldsymbol{x}\|_2$ 会损失有效数字，应改用

$$v_1=\frac{x_1^2-\|\boldsymbol{x}\|_2^2}{x_1+\|\boldsymbol{x}\|_2}=-\frac{x_2^2+\cdots+x_n^2}{x_1+\|\boldsymbol{x}\|_2}.$$

实际计算时令 $H=I-\beta\boldsymbol{v}\boldsymbol{v}^T$，$\beta=2/(\boldsymbol{v}^T\boldsymbol{v})$，无需单位化 $\boldsymbol{w}$；为避免上溢、下溢，可先按 $\|\boldsymbol{x}\|_\infty$ 缩放 $\boldsymbol{x}$，再构造 $\boldsymbol{v}$。

## 3. Givens 变换

当只需消去向量的一个分量时，Givens 变换只作用于两个坐标；左乘（右乘）矩阵只改变两行（两列），因而运算量小、能保持稀疏性，适合稀疏矩阵与并行计算。

!!! abstract "定义 3.1（Givens 变换）"
    设 $1\le i<k\le n$，$c=\cos\theta$，$s=\sin\theta$。定义

    $$G(i,k,\theta)=I+s(\boldsymbol{e}_i\boldsymbol{e}_k^T-\boldsymbol{e}_k\boldsymbol{e}_i^T)+(c-1)(\boldsymbol{e}_i\boldsymbol{e}_i^T+\boldsymbol{e}_k\boldsymbol{e}_k^T).$$

    称 $G(i,k,\theta)$ 为**Givens 变换**（Givens transformation），也称平面旋转。

它只改变第 $i$、$k$ 个坐标，其余坐标不变；在 $(i,k)$ 坐标平面上的 $2\times2$ 子块为 $\begin{pmatrix}c&s\\-s&c\end{pmatrix}$，由此可知 $G$ 是正交矩阵。

!!! abstract "定理 3.1（Givens 消元）"
    设 $\boldsymbol{x}\in\mathbb{R}^n$ 且 $x_i^2+x_k^2\ne0$，取

    $$c=\frac{x_i}{\sqrt{x_i^2+x_k^2}},\qquad s=\frac{x_k}{\sqrt{x_i^2+x_k^2}}.$$

    则由定义 3.1 构造的 $G$ 满足 $(G\boldsymbol{x})_i=\sqrt{x_i^2+x_k^2}$，$(G\boldsymbol{x})_k=0$。

??? note "证明"
    **要证**：$(G\boldsymbol{x})_i=\sqrt{x_i^2+x_k^2}$，$(G\boldsymbol{x})_k=0$。

    **已知**：$c^2+s^2=1$，$r=\sqrt{x_i^2+x_k^2}$，$y=G\boldsymbol{x}$。

    **第一步**：由定义 3.1，$y_i=cx_i+sx_k$，$y_k=-sx_i+cx_k$，其余分量不变。

    **第二步**：代入 $c,x$ 的表达式得

    $$y_i=\frac{x_i^2+x_k^2}{r}=r,\qquad y_k=\frac{-x_kx_i+x_ix_k}{r}=0.$$

    **结论**：定理结论成立。 $\square$

直接按定义计算 $c,s$ 可能发生上溢，通常按如下方式稳定计算：若 $b=0$ 取 $c=1,s=0$；若 $|b|>|a|$，令 $\tau=a/b$，$s=1/\sqrt{1+\tau^2}$，$c=s\tau$；否则令 $\tau=b/a$，$c=1/\sqrt{1+\tau^2}$，$s=c\tau$。于是 $ca+sb=\pm\sqrt{a^2+b^2}$，$-sa+cb=0$。

## 4. QR 分解定理与 Householder 算法

2 范数在正交变换下不变，所以如果能把 $A$ 用正交矩阵化为上三角形式，最小二乘问题就会容易许多。这样的分解称为 QR 分解。

!!! abstract "定理 4.1（QR 分解定理）"
    设 $A\in\mathbb{R}^{m\times n}$ 且 $m\ge n$。则存在正交矩阵 $Q\in\mathbb{R}^{m\times m}$ 与对角元非负的上三角矩阵 $R\in\mathbb{R}^{n\times n}$，使

    $$A=Q\begin{pmatrix}R\\\boldsymbol{0}\end{pmatrix}.$$

    当 $m=n$ 且 $A$ 非奇异时，此分解唯一。

??? note "证明"
    **要证**：QR 分解存在；当 $m=n$ 且 $A$ 非奇异时分解唯一。

    **已知**：$A$ 的列向量为 $\boldsymbol{a}_1,\dots,\boldsymbol{a}_n$；定理 2.2 保证可用 Householder 变换把任意非零向量化为其 2 范数乘以 $\boldsymbol{e}_1$。

    **第一步**（存在性）：对 $n$ 归纳。$n=1$ 时由定理 2.2 直接成立。设命题对 $n-1$ 成立，取正交矩阵 $Q_1$ 使 $Q_1^T\boldsymbol{a}_1=\|\boldsymbol{a}_1\|_2\boldsymbol{e}_1$，则

    $$Q_1^TA=\begin{pmatrix}\|\boldsymbol{a}_1\|_2&\boldsymbol{v}^T\\\boldsymbol{0}&A_1\end{pmatrix}.$$

    对 $(m-1)\times(n-1)$ 矩阵 $A_1$ 应用归纳假设，设 $A_1=Q_2\begin{pmatrix}R_2\\\boldsymbol{0}\end{pmatrix}$，令

    $$Q=Q_1\begin{pmatrix}1&\boldsymbol{0}^T\\\boldsymbol{0}&Q_2\end{pmatrix},\qquad R=\begin{pmatrix}\|\boldsymbol{a}_1\|_2&\boldsymbol{v}^T\\\boldsymbol{0}&R_2\end{pmatrix},$$

    则 $A=Q\binom{R}{\boldsymbol{0}}$，且 $Q$ 正交、$R$ 的对角元非负。

    **第二步**（唯一性）：设 $m=n$、$A$ 非奇异且 $A=QR=\tilde Q\tilde R$，则 $\tilde Q^TQ=\tilde RR^{-1}$ 既是正交矩阵又是对角元为正的上三角矩阵。正交的上三角矩阵只能是对角元为 $\pm1$ 的对角阵，再由正性得 $\tilde Q^TQ=I$，故 $Q=\tilde Q$、$R=\tilde R$。

    **结论**：分解存在，且所给条件下唯一。 $\square$

Householder QR 算法逐列把 $A$ 约化为上三角。设已完成 $k-1$ 步，$A_k=H_{k-1}\cdots H_1A$ 的前 $k-1$ 列已具有上三角形式；取 $A_k$ 第 $k$ 列从第 $k$ 行到第 $m$ 行的分量 $\boldsymbol{u}_k$，由定理 2.2 构造 $(m-k+1)$ 阶 $\tilde H_k$ 使 $\tilde H_k\boldsymbol{u}_k=r_{kk}\boldsymbol{e}_1$，令 $H_k=\operatorname{diag}(I_{k-1},\tilde H_k)$，更新 $A_{k+1}=H_kA_k$。做 $n$ 步后 $R=A_{11}^{(n)}$，$Q=H_1\cdots H_n$，且 $R$ 的对角元非负。

实现时不必显式形成 $Q$：对 $j=1,\dots,n$，计算 $[v,\beta]=\operatorname{house}(A(j:m,j))$，更新 $A(j:m,j:n)\leftarrow(I-\beta vv^T)A(j:m,j:n)$，把 $v$ 的后 $m-j$ 个分量存入 $A(j+1:m,j)$，把 $\beta$ 存入辅助数组。总运算量约为 $2n^2(m-n/3)$。

## 5. Gram-Schmidt 正交化

QR 分解也可由 Gram-Schmidt 正交化得到：逐列减去在已有正交向量上的投影，再单位化。

!!! abstract "定理 5.1（修正 Gram-Schmidt 与 QR 分解）"
    设 $A=(\boldsymbol{a}_1,\dots,\boldsymbol{a}_n)$ 列满秩。对 $j=1,\dots,n$ 依次令

    $$\boldsymbol{a}_j^{(1)}=\boldsymbol{a}_j,\quad r_{ij}=\boldsymbol{q}_i^T\boldsymbol{a}_j^{(i)},\quad \boldsymbol{a}_j^{(i+1)}=\boldsymbol{a}_j^{(i)}-r_{ij}\boldsymbol{q}_i\quad(i<j),$$

    $$r_{jj}=\|\boldsymbol{a}_j^{(j)}\|_2,\qquad \boldsymbol{q}_j=\frac{\boldsymbol{a}_j^{(j)}}{r_{jj}}.$$

    则 $Q=(\boldsymbol{q}_1,\dots,\boldsymbol{q}_n)$ 列正交，$R=(r_{ij})$ 是对角元为正的上三角阵，且 $A=QR$。

??? note "证明"
    **要证**：$Q$ 列正交、$R$ 上三角且对角元为正，并且 $A=QR$。

    **已知**：$A$ 列满秩，故每一步 $\boldsymbol{a}_j^{(j)}\ne\boldsymbol{0}$，$r_{jj}>0$。

    **第一步**：对 $i<j$，利用 $r_{ij}=\boldsymbol{q}_i^T\boldsymbol{a}_j^{(i)}$ 以及已有 $\boldsymbol{q}_i^T\boldsymbol{q}_l=\delta_{il}$，得 $\boldsymbol{q}_i^T\boldsymbol{a}_j^{(j)}=0$。因此 $\{\boldsymbol{q}_1,\dots,\boldsymbol{q}_n\}$ 标准正交。

    **第二步**：把更新式逐个展开，得 $\boldsymbol{a}_j=\sum_{i=1}^{j-1}r_{ij}\boldsymbol{q}_i+r_{jj}\boldsymbol{q}_j$，其中 $r_{jj}>0$。写成矩阵形式即 $A=QR$，且 $R$ 上三角。

    **结论**：结论成立。 $\square$

经典 Gram-Schmidt（CGS）先用原向量一次性算出全部内积 $r_{ij}$ 再相减；修正 Gram-Schmidt（MGS）每得到 $\boldsymbol{q}_i$ 就立即从后续列中减去其分量。两者代数上等价，但 MGS 的数值稳定性更好；当 $A$ 条件数很大时，两者得到的 $\hat Q$ 仍可能明显偏离正交，因此实际求解时更常用 Householder QR 或 Givens QR。

## 6. 正交变换法求解最小二乘与数值比较

有了 QR 分解，最小二乘问题就化为一个上三角方程组。

!!! abstract "定理 6.1（正交变换法）"
    设 $A\in\mathbb{R}^{m\times n}$ 列满秩，有 QR 分解 $A=Q\begin{pmatrix}R\\\boldsymbol{0}\end{pmatrix}$。把 $Q$ 分块为 $(Q_1\ Q_2)$，其中 $Q_1$ 为前 $n$ 列，并令

    $$Q^T\boldsymbol{b}=\begin{pmatrix}\boldsymbol{c}_1\\\boldsymbol{c}_2\end{pmatrix},\qquad \boldsymbol{c}_1=Q_1^T\boldsymbol{b}.$$

    则最小二乘问题的解是 $R\boldsymbol{x}=\boldsymbol{c}_1$ 的唯一解，最小残差范数为 $\|\boldsymbol{c}_2\|_2$。

??? note "证明"
    **要证**：$\boldsymbol{x}=R^{-1}\boldsymbol{c}_1$ 是最小二乘解，且最小残差范数为 $\|\boldsymbol{c}_2\|_2$。

    **已知**：$Q$ 正交，$Q^TA=\begin{pmatrix}R\\\boldsymbol{0}\end{pmatrix}$，$Q^T\boldsymbol{b}=\begin{pmatrix}\boldsymbol{c}_1\\\boldsymbol{c}_2\end{pmatrix}$，$R$ 非奇异。

    **第一步**：由正交不变性，

    $$\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2=\|Q^TA\boldsymbol{x}-Q^T\boldsymbol{b}\|_2^2=\|R\boldsymbol{x}-\boldsymbol{c}_1\|_2^2+\|\boldsymbol{c}_2\|_2^2.$$

    **第二步**：第二项与 $\boldsymbol{x}$ 无关，故极小化当且仅当 $R\boldsymbol{x}=\boldsymbol{c}_1$；此时残差平方为 $\|\boldsymbol{c}_2\|_2^2$。

    **结论**：$R\boldsymbol{x}=\boldsymbol{c}_1$ 的解即最小二乘解，最小残差范数为 $\|\boldsymbol{c}_2\|_2$。 $\square$

求解步骤为：(1) 计算 $A$ 的 QR 分解；(2) 计算 $\boldsymbol{c}_1=Q_1^T\boldsymbol{b}$；(3) 回代求解上三角方程组 $R\boldsymbol{x}=\boldsymbol{c}_1$。残差范数可直接由 $\|\boldsymbol{c}_2\|_2$ 得到。

Householder 变换满足 $\|H-\hat H\|_2=O(u)$，Givens 变换满足 $\hat c=c(1+O(u))$、$\hat s=s(1+O(u))$，其中 $u$ 为机器精度。Householder QR 的运算量约为 $2n^2(m-n/3)$；Givens QR 约为它的两倍，但在稀疏情形中灵活使用 Givens 变换可显著减少运算量。

考虑模型 $A=USV^T$，其中 $\kappa(A)=\kappa$，取 $\boldsymbol{b}$ 使精确最小二乘解为 $\boldsymbol{x}_*=(1,\sqrt3)^T$、残差 $\|\boldsymbol{r}(\boldsymbol{x}_*)\|_2=\sqrt6\approx2.449$，这些量与 $\kappa$ 无关。分别用 Cholesky 解正则化方程（NC）、列主元 Gauss 解正则化方程（NG）和正交变换法（QR）计算，解的误差如下：

| 方法 | $\kappa=10^5$ | $\kappa=10^7$ | $\kappa=10^9$ |
| --- | --- | --- | --- |
| NC | $0.000000$ | $0.001955$ | $2.000651$ |
| NG | $0.000000$ | $0.001955$ | $2.000651$ |
| QR | $0.000000$ | $0.000000$ | $0.000000$ |

表中每项为 $\|\tilde{\boldsymbol{x}}-\boldsymbol{x}_*\|_2$。当 $\kappa=10^9$ 时，NC 与 NG 处的残差为 3.742，而 QR 保持 2.449；可见正交变换法对条件数不敏感，而正则化方程的条件数平方是精度损失的主要原因。对接近秩亏的矩阵，普通 QR 无法可靠判定数值秩，应使用列主元 QR 或 SVD。

## 例题

!!! example "例 6.1（Householder 消元）"
    设 $\boldsymbol{x}=(3,4,0)^T$，求 Householder 变换 $H$ 使 $H\boldsymbol{x}=5\boldsymbol{e}_1$。

??? note "解答"
    $\|\boldsymbol{x}\|_2=5$。按定理 2.2 取 $\alpha=5$，$\boldsymbol{v}=\boldsymbol{x}-5\boldsymbol{e}_1=(-2,4,0)^T$，$\boldsymbol{v}^T\boldsymbol{v}=20$。由 $H=I-\frac{2}{\boldsymbol{v}^T\boldsymbol{v}}\boldsymbol{v}\boldsymbol{v}^T$ 得

    $$H=I-\frac{1}{10}\begin{pmatrix}4&-8&0\\-8&16&0\\0&0&0\end{pmatrix}=\begin{pmatrix}0.6&0.8&0\\0.8&-0.6&0\\0&0&1\end{pmatrix}.$$

    直接验证 $H\boldsymbol{x}=(5,0,0)^T$。若改取 $\alpha=-5$，则 $\boldsymbol{v}=\boldsymbol{x}+5\boldsymbol{e}_1=(8,4,0)^T$，对应 $H\boldsymbol{x}=(-5,0,0)^T$。

!!! example "例 6.2（Householder QR 分解）"
    设 $A=\begin{pmatrix}3&3\\4&4\\0&1\end{pmatrix}$，用 Householder 变换求其 QR 分解。

??? note "解答"
    由例 6.1 的 $H_1$，

    $$H_1A=\begin{pmatrix}0.6&0.8&0\\0.8&-0.6&0\\0&0&1\end{pmatrix}\begin{pmatrix}3&3\\4&4\\0&1\end{pmatrix}=\begin{pmatrix}5&5\\0&0\\0&1\end{pmatrix}.$$

    对右下角子块中的向量 $(0,1)^T$ 再作 Householder 变换，得 $\tilde H_2=\begin{pmatrix}0&1\\1&0\end{pmatrix}$。令 $H_2=\operatorname{diag}(1,\tilde H_2)$，则

    $$H_2H_1A=\begin{pmatrix}5&5\\0&1\\0&0\end{pmatrix},\qquad Q=H_1H_2=\begin{pmatrix}0.6&0&0.8\\0.8&0&-0.6\\0&1&0\end{pmatrix},\qquad R=\begin{pmatrix}5&5\\0&1\end{pmatrix}.$$

    且 $A=Q\binom{R}{0}$。

!!! example "例 6.3（Givens 消元）"
    用 Givens 变换消去 $\boldsymbol{x}=(0,3,4)^T$ 的第 3 个分量。

??? note "解答"
    取 $i=2,k=3$，$r=\sqrt{3^2+4^2}=5$，$c=3/5$，$s=4/5$。则

    $$G(2,3,\theta)=\begin{pmatrix}1&0&0\\0&3/5&4/5\\0&-4/5&3/5\end{pmatrix},\qquad G\boldsymbol{x}=\begin{pmatrix}0\\5\\0\end{pmatrix}.$$

## 习题

1. 设 $\boldsymbol{x}=(1,0,4,6,3,4)^T$，求 Householder 变换 $H$ 和 $\alpha>0$，使 $H\boldsymbol{x}=(1,\alpha,4,6,0,0)^T$。
2. 确定 $c=\cos\theta$ 与 $s=\sin\theta$，使 $\begin{pmatrix}c&s\\-s&c\end{pmatrix}\begin{pmatrix}5\\12\end{pmatrix}=\alpha\begin{pmatrix}1\\1\end{pmatrix}$，其中 $\alpha\in\mathbb{R}$。
3. 设 $A\in\mathbb{R}^{m\times n}$，且存在 $X\in\mathbb{R}^{n\times m}$，使对每个 $\boldsymbol{b}\in\mathbb{R}^m$，$\boldsymbol{x}=X\boldsymbol{b}$ 都极小化 $\|A\boldsymbol{x}-\boldsymbol{b}\|_2$。证明 $AXA=A$ 且 $(AX)^T=AX$。

??? note "习题答案"
    **1.** $\|\boldsymbol{x}\|_2^2=1+16+36+9+16=78$，故 $\alpha=5$。令 $\boldsymbol{y}=(1,5,4,6,0,0)^T$，$\boldsymbol{v}=\boldsymbol{x}-\boldsymbol{y}=(0,-5,0,0,3,4)^T$，则 $\|\boldsymbol{v}\|_2^2=50$，取

    $$H=I-\frac{2}{\boldsymbol{v}^T\boldsymbol{v}}\boldsymbol{v}\boldsymbol{v}^T=I-\frac{1}{25}\boldsymbol{v}\boldsymbol{v}^T,$$

    由 $\|\boldsymbol{x}\|_2=\|\boldsymbol{y}\|_2$ 可得 $H\boldsymbol{x}=\boldsymbol{x}-\boldsymbol{v}=\boldsymbol{y}$。

    **2.** 由 $5c+12s=\alpha$ 与 $-5s+12c=\alpha$ 得 $17s=7c$。取 $c=17/\sqrt{338}$，$s=7/\sqrt{338}$，则

    $$\alpha=\frac{5\cdot17+12\cdot7}{\sqrt{338}}=\frac{169}{\sqrt{338}}=\frac{13}{\sqrt2}.$$

    **3.** 对任意 $\boldsymbol{b}$，残差 $\boldsymbol{b}-AX\boldsymbol{b}$ 与 $\mathcal{R}(A)$ 正交，故 $A^T(\boldsymbol{b}-AX\boldsymbol{b})=0$，即 $A^TAX=A^T$。令 $\boldsymbol{b}=A\boldsymbol{y}$，得 $A^T(AXA\boldsymbol{y}-A\boldsymbol{y})=0$；而 $AXA\boldsymbol{y}-A\boldsymbol{y}\in\mathcal{R}(A)$ 且与 $\mathcal{R}(A)$ 正交，故为零，于是 $AXA=A$。又 $AX\boldsymbol{b}$ 是 $\boldsymbol{b}$ 在 $\mathcal{R}(A)$ 上的正交投影，正交投影矩阵对称，故 $(AX)^T=AX$。

## 相关页面

- 先修：[向量范数与矩阵范数](norms.md)、[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)
- 后续：[最小二乘问题](least-squares.md)、[奇异值分解与低秩逼近](svd.md)、[特征值问题的数值方法](eigenvalue.md)（QR 算法）
- 相关：[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)
