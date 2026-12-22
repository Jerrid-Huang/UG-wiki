# 正交变换与 QR 分解

正交变换保持向量的 2 范数，因而不会放大舍入误差，是直接法主线中与 Gauss 消去并列的稳定工具。本页用 Householder 变换、Givens 变换与 Gram-Schmidt 正交化构造 QR 分解并证明其存在唯一性，再分析有限精度下的稳定性；QR 用于最小二乘的建模与灵敏度由[最小二乘问题](least-squares.md)处理。

!!! tip "前置与后续"
    前置：[向量范数与矩阵范数](norms.md)、[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)。
    后续：[最小二乘问题](least-squares.md)、[奇异值分解与低秩逼近](svd.md)、[特征值问题的数值方法](eigenvalue.md)（QR 算法）。

## 1. 问题形式与正交变换

给定 $A\in\mathbb{R}^{m\times n}$（$m\ge n$），目标是用正交变换把 $A$ 化为上三角形式。记 $\boldsymbol{e}_i$ 为 $\mathbb{R}^n$ 的第 $i$ 个标准基向量，$I$ 为单位矩阵，$\boldsymbol{0}$ 为零向量，$\|A\|_2=\max_{\boldsymbol{x}\ne\boldsymbol{0}}\|A\boldsymbol{x}\|_2/\|\boldsymbol{x}\|_2$ 为由向量 2 范数诱导的矩阵范数。与 Gauss 变换不同，正交变换在精确算术下不改变向量长度，因此不会放大误差。

!!! abstract "定义 1.1（正交矩阵）"
    设 $Q\in\mathbb{R}^{n\times n}$。若 $Q^TQ=I$，称 $Q$ 为**正交矩阵**（orthogonal matrix），此时 $Q^T=Q^{-1}$。

!!! abstract "定理 1.1（正交变换保 2 范数）"
    设 $Q\in\mathbb{R}^{m\times m}$、$P\in\mathbb{R}^{n\times n}$ 为正交矩阵，$A\in\mathbb{R}^{m\times n}$、$\boldsymbol{x}\in\mathbb{R}^m$，则

    $$\|Q\boldsymbol{x}\|_2=\|\boldsymbol{x}\|_2,\qquad \|QAP\|_2=\|A\|_2.$$

??? note "证明"
    **要证**：正交左乘与右乘不改变向量的 2 范数，也不改变矩阵的 2 范数。

    **已知**：$Q^TQ=I$、$P^TP=I$，以及 $\|A\|_2=\max_{\boldsymbol{x}\ne\boldsymbol{0}}\|A\boldsymbol{x}\|_2/\|\boldsymbol{x}\|_2$。

    **第一步**：由 $\boldsymbol{x}^TQ^TQ\boldsymbol{x}=\boldsymbol{x}^T\boldsymbol{x}$ 得 $\|Q\boldsymbol{x}\|_2=\|\boldsymbol{x}\|_2$；同理 $\|P\boldsymbol{x}\|_2=\|\boldsymbol{x}\|_2$。

    **第二步**：令 $\boldsymbol{y}=P\boldsymbol{x}$，则 $\|QAP\boldsymbol{x}\|_2=\|A\boldsymbol{y}\|_2$，且 $\boldsymbol{x}\mapsto\boldsymbol{y}$ 是单位球面上的双射，故最大值不变。

    **结论**：$\|Q\boldsymbol{x}\|_2=\|\boldsymbol{x}\|_2$，$\|QAP\|_2=\|A\|_2$。 $\square$

## 2. Householder 变换

Gauss 变换用初等下三角阵把给定向量的若干分量化为零；其正交版本是 Householder 变换，用一次镜像反射把向量变为沿第一个坐标轴的方向。

!!! abstract "定义 2.1（Householder 变换）"
    设 $\boldsymbol{w}\in\mathbb{R}^n$ 且 $\|\boldsymbol{w}\|_2=1$，定义

    $$H=I-2\boldsymbol{w}\boldsymbol{w}^T.$$

    称 $H$ 为**Householder 变换**（Householder transformation），也称初等反射矩阵。

!!! abstract "定理 2.1（Householder 变换的性质）"
    设 $H=I-2\boldsymbol{w}\boldsymbol{w}^T$ 且 $\|\boldsymbol{w}\|_2=1$，则：

    1. 对称性：$H^T=H$；
    2. 正交性：$H^TH=I$；
    3. 对合性：$H^2=I$；
    4. 反射性：$H\boldsymbol{x}$ 是 $\boldsymbol{x}$ 关于 $\operatorname{span}\{\boldsymbol{w}\}^\perp$ 的镜像反射。

??? note "证明"
    **要证**：$H$ 对称、正交、对合且是镜像反射。

    **已知**：$\boldsymbol{w}^T\boldsymbol{w}=1$。

    **第一步**：$(\boldsymbol{w}\boldsymbol{w}^T)^T=\boldsymbol{w}\boldsymbol{w}^T$ 给出 $H^T=H$。

    **第二步**：$H^2=I-4\boldsymbol{w}\boldsymbol{w}^T+4\boldsymbol{w}(\boldsymbol{w}^T\boldsymbol{w})\boldsymbol{w}^T=I$，故 $H$ 正交且对合。

    **第三步**：把 $\boldsymbol{x}$ 写成 $\boldsymbol{x}=\boldsymbol{u}+\alpha\boldsymbol{w}$，其中 $\boldsymbol{u}\perp\boldsymbol{w}$、$\alpha\in\mathbb{R}$，则 $H\boldsymbol{x}=\boldsymbol{u}-\alpha\boldsymbol{w}$，这正是关于 $\operatorname{span}\{\boldsymbol{w}\}^\perp$ 的镜像反射。

    **结论**：四条性质全部成立。 $\square$

!!! abstract "定理 2.2（Householder 消元）"
    设 $0\ne\boldsymbol{x}\in\mathbb{R}^n$，取 $\alpha=\pm\|\boldsymbol{x}\|_2$ 使 $\boldsymbol{v}=\boldsymbol{x}-\alpha\boldsymbol{e}_1\ne\boldsymbol{0}$，并令

    $$H=I-\frac{2}{\boldsymbol{v}^T\boldsymbol{v}}\boldsymbol{v}\boldsymbol{v}^T.$$

    则 $H\boldsymbol{x}=\alpha\boldsymbol{e}_1$。

??? note "证明"
    **要证**：$H\boldsymbol{x}=\alpha\boldsymbol{e}_1$。

    **已知**：$\alpha^2=\|\boldsymbol{x}\|_2^2$，$\boldsymbol{v}\ne\boldsymbol{0}$。

    **第一步**：$\boldsymbol{v}^T\boldsymbol{x}=\|\boldsymbol{x}\|_2^2-\alpha x_1=\alpha(\alpha-x_1)$，且

    $$\boldsymbol{v}^T\boldsymbol{v}=\|\boldsymbol{x}\|_2^2-2\alpha x_1+\alpha^2=2\alpha(\alpha-x_1)=2\boldsymbol{v}^T\boldsymbol{x}.$$

    **第二步**：于是 $H\boldsymbol{x}=\boldsymbol{x}-\frac{2\boldsymbol{v}^T\boldsymbol{x}}{\boldsymbol{v}^T\boldsymbol{v}}\boldsymbol{v}=\boldsymbol{x}-\boldsymbol{v}=\alpha\boldsymbol{e}_1$。

    **结论**：$H\boldsymbol{x}=\alpha\boldsymbol{e}_1$。 $\square$

实现时取 $\alpha=\|\boldsymbol{x}\|_2$；当 $x_1>0$ 且 $\boldsymbol{x}$ 接近 $\boldsymbol{e}_1$ 方向时，$v_1=x_1-\|\boldsymbol{x}\|_2$ 会损失有效数字，改用

$$v_1=-\frac{x_2^2+\cdots+x_n^2}{x_1+\|\boldsymbol{x}\|_2}.$$

实际计算保存 $\boldsymbol{v}$ 与 $\beta=2/(\boldsymbol{v}^T\boldsymbol{v})$，无需单位化 $\boldsymbol{w}$，并可先缩放 $\boldsymbol{x}$ 防止上溢或下溢。

## 3. Givens 变换

当只需消去向量的一个分量时，Givens 变换只作用于两个坐标；左乘矩阵只改变两行，因此运算量小、能保持稀疏性，适合稀疏矩阵与并行计算。

!!! abstract "定义 3.1（Givens 变换）"
    设 $1\le i<k\le n$，$c=\cos\theta$，$s=\sin\theta$。定义

    $$G(i,k,\theta)=I+s(\boldsymbol{e}_i\boldsymbol{e}_k^T-\boldsymbol{e}_k\boldsymbol{e}_i^T)+(c-1)(\boldsymbol{e}_i\boldsymbol{e}_i^T+\boldsymbol{e}_k\boldsymbol{e}_k^T).$$

    称 $G(i,k,\theta)$ 为**Givens 变换**（Givens transformation），也称平面旋转。

它的 $(i,k)$ 子块为 $\begin{pmatrix}c&s\\-s&c\end{pmatrix}$，由此可知 $G$ 正交，只改变第 $i$、$k$ 个坐标，其余坐标不变。

!!! abstract "定理 3.1（Givens 消元）"
    设 $\boldsymbol{x}\in\mathbb{R}^n$ 且 $x_i^2+x_k^2\ne0$，令 $r=\sqrt{x_i^2+x_k^2}$、$c=x_i/r$、$s=x_k/r$。则由定义 3.1 构造的 $G$ 满足 $(G\boldsymbol{x})_i=r$、$(G\boldsymbol{x})_k=0$。

??? note "证明"
    **要证**：$(G\boldsymbol{x})_i=r$，$(G\boldsymbol{x})_k=0$。

    **已知**：$c^2+s^2=1$，$r=\sqrt{x_i^2+x_k^2}$，$y=G\boldsymbol{x}$。

    **第一步**：由定义 3.1，$y_i=cx_i+sx_k$、$y_k=-sx_i+cx_k$，其余分量不变。

    **第二步**：代入 $c,s$ 得 $y_i=(x_i^2+x_k^2)/r=r$，$y_k=(-x_kx_i+x_ix_k)/r=0$。

    **结论**：定理结论成立。 $\square$

直接计算 $c,s$ 可能上溢；实际计算先比较 $|x_i|$ 与 $|x_k|$ 取比值 $\tau$：若 $x_k=0$ 取 $c=1,s=0$，若 $|x_k|>|x_i|$ 取 $\tau=x_i/x_k$、$s=1/\sqrt{1+\tau^2}$、$c=s\tau$，否则取 $\tau=x_k/x_i$、$c=1/\sqrt{1+\tau^2}$、$s=c\tau$。此时 $cx_i+sx_k=\pm r$，$-sx_i+cx_k=0$。

## 4. QR 分解与 Householder 算法

2 范数在正交变换下不变，所以把 $A$ 用正交矩阵化为上三角形式后，最小二乘问题就化为回代求解。这样的分解称为 QR 分解。

!!! abstract "定理 4.1（QR 分解的存在唯一性）"
    设 $A\in\mathbb{R}^{m\times n}$ 且 $m\ge n$。则存在正交矩阵 $Q\in\mathbb{R}^{m\times m}$ 与对角元非负的上三角矩阵 $R\in\mathbb{R}^{n\times n}$，使

    $$A=Q\begin{pmatrix}R\\\boldsymbol{0}\end{pmatrix}.$$

    称其为 $A$ 的 **QR 分解**（QR decomposition）。若 $\operatorname{rank}(A)=n$（列满秩），则 $Q$ 的前 $n$ 列与 $R$ 唯一。

??? note "证明"
    **要证**：QR 分解存在；$A$ 列满秩时 $Q$ 的前 $n$ 列与 $R$ 唯一。

    **已知**：$A$ 的列向量为 $\boldsymbol{a}_1,\dots,\boldsymbol{a}_n$；定理 2.2 可由一次 Householder 变换把任意非零向量化为其 2 范数乘以 $\boldsymbol{e}_1$。

    **第一步**（存在性）：对 $n$ 归纳。$n=1$ 时由定理 2.2 直接成立（$\boldsymbol{a}_1=\boldsymbol{0}$ 或 $\boldsymbol{v}=\boldsymbol{0}$ 时取 $H_1=I$）。设命题对 $n-1$ 成立，取正交矩阵 $Q_1$ 使 $Q_1^T\boldsymbol{a}_1=\|\boldsymbol{a}_1\|_2\boldsymbol{e}_1$，则

    $$Q_1^TA=\begin{pmatrix}\|\boldsymbol{a}_1\|_2&\boldsymbol{v}^T\\\boldsymbol{0}&A_1\end{pmatrix}.$$

    对 $(m-1)\times(n-1)$ 矩阵 $A_1$ 应用归纳假设 $A_1=Q_2\binom{R_2}{\boldsymbol{0}}$，令

    $$Q=Q_1\begin{pmatrix}1&\boldsymbol{0}^T\\\boldsymbol{0}&Q_2\end{pmatrix},\qquad R=\begin{pmatrix}\|\boldsymbol{a}_1\|_2&\boldsymbol{v}^T\\\boldsymbol{0}&R_2\end{pmatrix},$$

    则 $A=Q\binom{R}{\boldsymbol{0}}$，且 $Q$ 正交、$R$ 的对角元非负。

    **第二步**（唯一性）：设 $Q_1R=\tilde Q_1\tilde R$，其中 $Q_1,\tilde Q_1$ 为 $Q,\tilde Q$ 的前 $n$ 列。由 $\operatorname{rank}(A)=n$ 知 $R,\tilde R$ 可逆且对角元为正，于是 $\tilde Q_1^TQ_1=\tilde RR^{-1}$。左边是正交矩阵，右边是对角元为正的上三角矩阵；正交的上三角矩阵只能是对角元为 $\pm1$ 的对角阵，再由正性得 $\tilde Q_1^TQ_1=I$。故 $Q_1=\tilde Q_1$ 且 $R=\tilde R$。

    **结论**：QR 分解存在，列满秩时前 $n$ 列与 $R$ 唯一。 $\square$

**算法 4.1（Householder QR）** 输入 $A\in\mathbb{R}^{m\times n}$（$m\ge n$）。对 $k=1,\dots,n$：取当前列的子向量 $\boldsymbol{u}=A_{k:m,k}$，按定理 2.2 构造 $\tilde H_k=I-\beta_k\boldsymbol{v}_k\boldsymbol{v}_k^T$（$\boldsymbol{u}=\boldsymbol{0}$ 时取 $\tilde H_k=I$），令 $H_k=\operatorname{diag}(I_{k-1},\tilde H_k)$ 并更新 $A\leftarrow H_kA$，只需修改第 $k$ 至 $n$ 列、第 $k$ 至 $m$ 行的子块。$n$ 步后 $R=A_{1:n,1:n}$、$Q=H_1\cdots H_n$；取 $\alpha_k=\|\boldsymbol{u}\|_2$ 并使用第 2 节的稳定公式可使 $R$ 的对角元非负。运算量主项为 $2mn^2-\frac23n^3$（即 $2n^2(m-\frac n3)$），存储约 $mn$ 个浮点数；实现时不必显式形成 $Q$，只需保存各 $\boldsymbol{v}_k,\beta_k$。

用 Givens 变换逐列消元时，密集情形运算量主项为 $3mn^2-n^3$，为 Householder QR 的 1.5 倍；但 Givens 每次只作用于两行，在稀疏矩阵中按需选择旋转可显著减少运算量并便于并行。

## 5. Gram-Schmidt 正交化

QR 分解也可由 Gram-Schmidt 正交化得到：逐列减去在已有正交向量上的投影，再单位化。

!!! abstract "定理 5.1（修正 Gram-Schmidt 与 QR 分解）"
    设 $A=(\boldsymbol{a}_1,\dots,\boldsymbol{a}_n)\in\mathbb{R}^{m\times n}$ 列满秩。对 $j=1,\dots,n$，令 $\boldsymbol{a}_j^{(1)}=\boldsymbol{a}_j$，依次计算

    $$r_{ij}=\boldsymbol{q}_i^T\boldsymbol{a}_j^{(i)},\qquad \boldsymbol{a}_j^{(i+1)}=\boldsymbol{a}_j^{(i)}-r_{ij}\boldsymbol{q}_i\quad(i=1,\dots,j-1),$$

    再令 $r_{jj}=\|\boldsymbol{a}_j^{(j)}\|_2$、$\boldsymbol{q}_j=\boldsymbol{a}_j^{(j)}/r_{jj}$。则 $Q=(\boldsymbol{q}_1,\dots,\boldsymbol{q}_n)$ 列正交，$R=(r_{ij})$ 是对角元为正的上三角阵，且 $A=QR$。

??? note "证明"
    **要证**：$Q$ 列正交，$R$ 上三角且对角元为正，并且 $A=QR$。

    **已知**：$A$ 列满秩，故每步 $\boldsymbol{a}_j^{(j)}\ne\boldsymbol{0}$、$r_{jj}>0$。

    **第一步**：对 $j$ 归纳。设 $\boldsymbol{q}_1,\dots,\boldsymbol{q}_{j-1}$ 已标准正交；减去 $r_{ij}\boldsymbol{q}_i$ 使第 $i$ 个内积归零，后续只减去与 $\boldsymbol{q}_i$ 正交的 $\boldsymbol{q}_l$ 分量，故最终 $\boldsymbol{q}_i^T\boldsymbol{a}_j^{(j)}=0$（$i<j$）。于是 $\boldsymbol{q}_j$ 与前 $j-1$ 列正交且单位长。

    **第二步**：展开 $\boldsymbol{a}_j^{(j)}$ 的递推式得 $\boldsymbol{a}_j=\sum_{i=1}^{j-1}r_{ij}\boldsymbol{q}_i+r_{jj}\boldsymbol{q}_j$，写成矩阵即 $A=QR$，且 $R$ 上三角、对角元为正。

    **结论**：结论成立。 $\square$

经典 Gram-Schmidt（CGS）先用原向量一次算出全部内积 $r_{ij}$ 再相减；修正 Gram-Schmidt（MGS）每得到 $\boldsymbol{q}_i$ 就立即从后续列中减去其分量。两者代数上等价，但 MGS 的数值稳定性更好；当 $A$ 条件数很大时，两者计算出的正交向量组仍可能明显偏离正交。

## 6. 有限精度稳定性与数值现象

即使精确算法由正交变换组成，舍入仍会使计算所得的正交因子 $\hat Q$（Householder QR 取其前 $n$ 列）不再正交。设机器精度为 $u$；Householder 与 Givens 变换的构造是后向稳定的：计算出的每个反射阵与某个精确正交反射阵相差 $O(u)$，旋转参数满足 $\hat c=c(1+O(u))$、$\hat s=s(1+O(u))$。先给出正交变换对条件数的影响。

!!! abstract "定理 6.1（正交变换保持条件数）"
    设 $A\in\mathbb{R}^{m\times n}$ 列满秩，$Q\in\mathbb{R}^{m\times m}$、$P\in\mathbb{R}^{n\times n}$ 正交，定义 $\kappa_2(A)=\|A\|_2\|A^\dagger\|_2$，其中 $A^\dagger=(A^TA)^{-1}A^T$。则

    $$\kappa_2(QA)=\kappa_2(AP)=\kappa_2(A).$$

??? note "证明"
    **要证**：$\kappa_2(QA)=\kappa_2(AP)=\kappa_2(A)$。

    **已知**：$Q,P$ 正交；$(QA)^\dagger=A^\dagger Q^T$，$(AP)^\dagger=P^TA^\dagger$。

    **第一步**：由定理 1.1，$\|QA\|_2=\|AP\|_2=\|A\|_2$。

    **第二步**：再由定理 1.1，$\|(QA)^\dagger\|_2=\|A^\dagger Q^T\|_2=\|A^\dagger\|_2$，同理 $\|(AP)^\dagger\|_2=\|P^TA^\dagger\|_2=\|A^\dagger\|_2$。

    **结论**：两乘积均为 $\|A\|_2\|A^\dagger\|_2=\kappa_2(A)$。 $\square$

取

$$A=\begin{pmatrix}1&1\\ \varepsilon&0\\0&\varepsilon\end{pmatrix},\qquad \varepsilon=10^{-8},$$

在双精度（$u\approx1.1\times10^{-16}$）下计算，$\kappa_2(A)\approx1.4\times10^8$。Householder QR 满足 $\|\hat Q^T\hat Q-I\|_2\approx5.5\times10^{-16}$，而 MGS 为 $\approx7.1\times10^{-9}$。MGS 中减去 $O(1)$ 的投影后只剩 $O(\varepsilon)$ 分量，再除以 $R$ 的 $(2,2)$ 元 $r_{22}\approx\sqrt2\varepsilon$，相消把误差放大到 $u\varepsilon^{-1}\approx u\kappa_2(A)/\sqrt2$；Householder 变换每步是正交反射，正交性误差保持在 $O(u)$。

对接近秩亏的矩阵，普通 QR 的对角元不能可靠判定数值秩，应使用列主元 QR 或 SVD；SVD 中以 $\tau=\max(m,n)u\sigma_1$ 为截断阈值，其中 $\sigma_1$ 为最大奇异值。

## 例题

!!! example "例 7.1（Householder QR 分解）"
    设 $A=\begin{pmatrix}3&3\\4&4\\0&1\end{pmatrix}$，用 Householder 变换求其 QR 分解。

??? note "解答"
    **解**：对第一列 $\boldsymbol{x}=(3,4,0)^T$，$\|\boldsymbol{x}\|_2=5$，取 $\alpha=5$、$\boldsymbol{v}=\boldsymbol{x}-5\boldsymbol{e}_1=(-2,4,0)^T$，$\boldsymbol{v}^T\boldsymbol{v}=20$，得

    $$H_1=I-\frac{1}{10}\boldsymbol{v}\boldsymbol{v}^T=\begin{pmatrix}0.6&0.8&0\\0.8&-0.6&0\\0&0&1\end{pmatrix}.$$

    于是

    $$H_1A=\begin{pmatrix}5&5\\0&0\\0&1\end{pmatrix}.$$

    对右下角子向量 $(0,1)^T$ 再作 Householder 变换，得 $\tilde H_2=\begin{pmatrix}0&1\\1&0\end{pmatrix}$。令 $H_2=\operatorname{diag}(1,\tilde H_2)$，则

    $$H_2H_1A=\begin{pmatrix}5&5\\0&1\\0&0\end{pmatrix},\qquad Q=H_1H_2=\begin{pmatrix}0.6&0&0.8\\0.8&0&-0.6\\0&1&0\end{pmatrix},\qquad R=\begin{pmatrix}5&5\\0&1\end{pmatrix}.$$

    验算 $Q\binom{R}{0}$ 得原矩阵 $A$。

!!! example "例 7.2（Givens 消元）"
    用 Givens 变换消去 $\boldsymbol{x}=(0,3,4)^T$ 的第 3 个分量。

??? note "解答"
    **解**：取 $i=2,k=3$，$r=\sqrt{3^2+4^2}=5$，$c=3/5$，$s=4/5$。则

    $$G(2,3,\theta)=\begin{pmatrix}1&0&0\\0&3/5&4/5\\0&-4/5&3/5\end{pmatrix},\qquad G\boldsymbol{x}=\begin{pmatrix}0\\5\\0\end{pmatrix}.$$

## 习题

1. 设 $\boldsymbol{x}=(1,0,4,6,3,4)^T$，求 Householder 变换 $H$ 和 $\alpha>0$，使 $H\boldsymbol{x}=(1,\alpha,4,6,0,0)^T$。
2. 确定 $c=\cos\theta$ 与 $s=\sin\theta$，使 $\begin{pmatrix}c&s\\-s&c\end{pmatrix}\begin{pmatrix}5\\12\end{pmatrix}=\alpha\begin{pmatrix}1\\1\end{pmatrix}$，其中 $\alpha\in\mathbb{R}$。

??? note "习题答案"
    **1.** $\|\boldsymbol{x}\|_2^2=1+16+36+9+16=78$，故 $\alpha=5$。令 $\boldsymbol{y}=(1,5,4,6,0,0)^T$，$\boldsymbol{v}=\boldsymbol{x}-\boldsymbol{y}=(0,-5,0,0,3,4)^T$，则 $\|\boldsymbol{v}\|_2^2=50$，取

    $$H=I-\frac{1}{25}\boldsymbol{v}\boldsymbol{v}^T,$$

    由 $\|\boldsymbol{x}\|_2=\|\boldsymbol{y}\|_2$ 可得 $H\boldsymbol{x}=\boldsymbol{x}-\boldsymbol{v}=\boldsymbol{y}$。

    **2.** 由 $5c+12s=\alpha$ 与 $-5s+12c=\alpha$ 得 $17s=7c$。取 $c=17/\sqrt{338}$，$s=7/\sqrt{338}$，则

    $$\alpha=\frac{5\cdot17+12\cdot7}{\sqrt{338}}=\frac{169}{\sqrt{338}}=\frac{13}{\sqrt2}.$$

## 相关页面

- 先修：[向量范数与矩阵范数](norms.md)、[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)
- 后续：[最小二乘问题](least-squares.md)、[奇异值分解与低秩逼近](svd.md)
- 相关：[特征值问题的数值方法](eigenvalue.md)（QR 算法）、[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)
