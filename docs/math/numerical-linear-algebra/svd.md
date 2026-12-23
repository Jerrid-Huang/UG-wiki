# 奇异值分解与低秩逼近

奇异值分解（singular value decomposition, SVD）把任意矩阵化为“旋转—拉伸—旋转”的标准形，位于迭代与谱主线末端，把谱分解从方阵推广到一般矩阵，也是 2 范数、最小二乘、数值秩与低秩逼近的共同来源。本页证明 SVD 的存在性，给出 Moore–Penrose 伪逆与最小二乘的最小范数解、Eckart–Young 低秩逼近，并整理二对角化与隐式 QR 迭代的算法路线；QR 分解的构造与最小二乘的 QR 解法分别见[正交变换与 QR 分解](orthogonal-qr.md)与[最小二乘问题](least-squares.md)。

!!! tip "前置与后续"
    前置：[向量范数与矩阵范数](norms.md)、[正交变换与 QR 分解](orthogonal-qr.md)。
    后续：低秩逼近的应用见[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)与[图矩阵与图空间](../graph/graph-matrix.md)。

## 1. 奇异值分解与基本性质

对一般矩形矩阵，对称矩阵的谱分解不再适用；但允许左右各乘一个正交矩阵，仍可把矩阵化为对角形。设 $A\in\mathbb{R}^{m\times n}$，$\operatorname{rank}(A)=r$，$p=\min(m,n)$，$\|\cdot\|_2$ 为向量 2 范数诱导的矩阵范数；记值域 $\mathcal R(A)=\{A\boldsymbol x:\boldsymbol x\in\mathbb{R}^n\}$ 与零空间 $\mathcal N(A)=\{\boldsymbol x:A\boldsymbol x=\boldsymbol 0\}$，$\boldsymbol e_i$ 为标准基向量；对可逆方阵记 $\kappa_2(A)=\|A\|_2\|A^{-1}\|_2$。

!!! abstract "定理 1.1（奇异值分解的存在性）"
    设 $A\in\mathbb{R}^{m\times n}$，$\operatorname{rank}(A)=r$。则存在正交矩阵 $U\in\mathbb{R}^{m\times m}$、$V\in\mathbb{R}^{n\times n}$ 及 $\Sigma\in\mathbb{R}^{m\times n}$，使

    $$U^TAV=\Sigma=\begin{pmatrix}\Sigma_r&0\\0&0\end{pmatrix},\qquad \Sigma_r=\operatorname{diag}(\sigma_1,\dots,\sigma_r),$$

    其中 $\sigma_1\ge\cdots\ge\sigma_r>0$，零块大小使 $\Sigma$ 与 $A$ 同型。等价地 $A=U\Sigma V^T$。

??? note "证明"
    **要证**：存在正交矩阵 $U,V$ 与上述 $\Sigma$，使 $U^TAV=\Sigma$。

    **已知**：$A^TA$ 对称半正定，存在正交矩阵 $V=(\boldsymbol v_1,\dots,\boldsymbol v_n)$ 使 $V^TA^TAV=\operatorname{diag}(\sigma_1^2,\dots,\sigma_r^2,0,\dots,0)$，其中 $\sigma_1\ge\cdots\ge\sigma_r>0$ 且 $r=\operatorname{rank}(A)$。

    **第一步**：对 $i>r$，由 $\|A\boldsymbol v_i\|_2^2=\boldsymbol v_i^TA^TA\boldsymbol v_i=0$ 得 $A\boldsymbol v_i=\boldsymbol 0$；对 $i\le r$ 令 $\boldsymbol u_i=A\boldsymbol v_i/\sigma_i$，则

    $$\boldsymbol u_i^T\boldsymbol u_j=\frac{\boldsymbol v_i^TA^TA\boldsymbol v_j}{\sigma_i\sigma_j}=\frac{\sigma_j^2\boldsymbol v_i^T\boldsymbol v_j}{\sigma_i\sigma_j}=\delta_{ij},$$

    其中 $\delta_{ij}$ 为 Kronecker 记号，故 $\boldsymbol u_1,\dots,\boldsymbol u_r$ 两两正交且单位长。

    **第二步**：把 $\boldsymbol u_1,\dots,\boldsymbol u_r$ 扩充为 $\mathbb{R}^m$ 的标准正交基 $\boldsymbol u_1,\dots,\boldsymbol u_m$，令 $U=(\boldsymbol u_1,\dots,\boldsymbol u_m)$。对 $j\le r$ 有 $U^TA\boldsymbol v_j=\sigma_j\boldsymbol e_j$，对 $j>r$ 有 $U^TA\boldsymbol v_j=\boldsymbol 0$，故 $U^TAV=\Sigma$。

    **结论**：$A=U\Sigma V^T$。 $\square$

!!! abstract "定义 1.1（奇异值、左右奇异向量）"
    在定理 1.1 的分解中，$\sigma_1,\dots,\sigma_r$ 称为 $A$ 的**奇异值**（singular values），约定其余奇异值为零；$V$ 的列为**右奇异向量**，$U$ 的列为**左奇异向量**。通常补零写成长度 $p$ 的降序序列 $\sigma_1\ge\cdots\ge\sigma_p\ge0$。

奇异值由 $A^TA$ 的特征值唯一决定，$\sigma_i^2$ 是 $A^TA$ 的第 $i$ 个特征值，非零奇异值也是 $AA^T$ 的非零特征值的平方根；但奇异向量在奇异值重复时不唯一。紧形式（thin SVD）$A=U_r\Sigma_rV_r^T$ 只保留前 $r$ 列，$U_r\in\mathbb{R}^{m\times r}$、$V_r\in\mathbb{R}^{n\times r}$ 列标准正交，当 $r\ll p$ 时显著节省存储。

!!! abstract "定理 1.2（奇异值的基本性质）"
    设 $A=U\Sigma V^T$，$\operatorname{rank}(A)=r$。则：

    1. $\operatorname{rank}(A)=r$；
    2. $\|A\|_2=\sigma_1$，$\|A\|_F^2=\sum_{i=1}^r\sigma_i^2$；
    3. $A$ 与 $A^T$ 有相同的奇异值；
    4. 若 $A$ 可逆，则 $\kappa_2(A)=\sigma_1/\sigma_n$。

??? note "证明"
    **要证**：上述四条性质同时成立。

    **已知**：$A=U\Sigma V^T$，$U,V$ 为正交矩阵；正交变换保持秩、2 范数与 Frobenius 范数；$A^T=V\Sigma^TU^T$。

    **第一步**：$\Sigma$ 恰有 $r$ 个非零对角元，故 $\operatorname{rank}(A)=\operatorname{rank}(\Sigma)=r$。

    **第二步**：$\|A\|_2=\|\Sigma\|_2=\sigma_1$，$\|A\|_F^2=\|\Sigma\|_F^2=\sum_{i=1}^r\sigma_i^2$；转置仅交换 $U,V$ 的位置，不改变奇异值。若 $A$ 可逆，则 $r=n$ 且 $A^{-1}=V\Sigma^{-1}U^T$，故 $\kappa_2(A)=\|A\|_2\|A^{-1}\|_2=\sigma_1/\sigma_n$。

    **结论**：四条性质均成立。 $\square$

奇异值对扰动是良态的。下面的估计可由对称矩阵特征值的 Weyl 定理得到（见[特征值问题的数值方法](eigenvalue.md)）。

!!! abstract "定理 1.3（奇异值的扰动）"
    设 $A,\tilde A\in\mathbb{R}^{m\times n}$，奇异值分别为 $\sigma_1\ge\cdots\ge\sigma_p$ 与 $\tilde\sigma_1\ge\cdots\ge\tilde\sigma_p$，$p=\min(m,n)$。则

    $$|\sigma_i-\tilde\sigma_i|\le\|A-\tilde A\|_2,\qquad i=1,\dots,p.$$

??? note "证明"
    **要证**：上述估计对 $i=1,\dots,p$ 成立。

    **已知**：对称矩阵的 Weyl 定理：若对称矩阵 $H_1,H_2$ 的特征值降序为 $\lambda_i,\mu_i$，则 $|\lambda_i-\mu_i|\le\|H_1-H_2\|_2$；对 $E\in\mathbb{R}^{m\times n}$，$H_E=\begin{pmatrix}0&E\\E^T&0\end{pmatrix}$ 的特征值为 $\pm\sigma_i(E)$ 及可能的零。

    **第一步**：令 $H_A=\begin{pmatrix}0&A\\A^T&0\end{pmatrix}$、$H_{\tilde A}=\begin{pmatrix}0&\tilde A\\\tilde A^T&0\end{pmatrix}$。$H_A$ 的前 $p$ 个特征值正是 $\sigma_1,\dots,\sigma_p$，$H_{\tilde A}$ 的前 $p$ 个为 $\tilde\sigma_1,\dots,\tilde\sigma_p$，且 $H_A-H_{\tilde A}=H_{A-\tilde A}$。

    **第二步**：对 $\boldsymbol x\in\mathbb{R}^m$、$\boldsymbol y\in\mathbb{R}^n$ 且 $\|\boldsymbol x\|_2^2+\|\boldsymbol y\|_2^2=1$，有 $\|H_E(\boldsymbol x,\boldsymbol y)\|_2^2=\|E\boldsymbol y\|_2^2+\|E^T\boldsymbol x\|_2^2\le\|E\|_2^2$；当 $E\ne0$ 时取 $\boldsymbol x,\boldsymbol y$ 为 $E$ 的首个左右单位奇异向量并同除以 $\sqrt2$，上式取等号，故 $\|H_{A-\tilde A}\|_2=\|A-\tilde A\|_2$。代入 Weyl 定理即得。

    **结论**：奇异值按降序对应时满足 Lipschitz 估计。 $\square$

几何上，$V^T$ 旋转输入、$\Sigma$ 沿坐标轴拉伸、$U$ 旋转到输出空间，单位球在 $A$ 下的像是半轴长为 $\sigma_1,\dots,\sigma_r$ 的椭球。

## 2. Moore–Penrose 伪逆与最小二乘

线性最小二乘问题 $\min_{\boldsymbol x}\|A\boldsymbol x-\boldsymbol b\|_2$ 在 $A$ 列满秩时唯一可解；秩亏或欠定时解不唯一。SVD 给出伪逆的统一表达式，并挑出 2 范数最小的解；QR 解法与条件数分析见[最小二乘问题](least-squares.md)。

!!! abstract "定义 2.1（Moore–Penrose 伪逆）"
    设 $A\in\mathbb{R}^{m\times n}$。若 $X\in\mathbb{R}^{n\times m}$ 满足 $AXA=A$、$XAX=X$、$(AX)^T=AX$、$(XA)^T=XA$，则称 $X$ 为 $A$ 的 **Moore–Penrose 伪逆**（广义逆），记作 $A^\dagger$。

!!! abstract "定理 2.1（伪逆的 SVD 表示与最小范数解）"
    设 $A=U\Sigma V^T$，$\operatorname{rank}(A)=r$，并记 $\Sigma^\dagger=\operatorname{diag}(1/\sigma_1,\dots,1/\sigma_r,0,\dots)\in\mathbb{R}^{n\times m}$。则 $A^\dagger=V\Sigma^\dagger U^T$ 满足四条 Penrose 条件；对任意 $\boldsymbol b\in\mathbb{R}^m$，$\boldsymbol x^\dagger=A^\dagger\boldsymbol b$ 是最小二乘问题的解，并且在所有最小二乘解中 2 范数最小。

??? note "证明"
    **要证**：$A^\dagger=V\Sigma^\dagger U^T$ 满足四条 Penrose 条件，且 $\boldsymbol x^\dagger=A^\dagger\boldsymbol b$ 最小化 $\|A\boldsymbol x-\boldsymbol b\|_2$ 并在最小化点中范数最小。

    **已知**：$A=U\Sigma V^T$，$U,V$ 正交；$\Sigma\Sigma^\dagger\Sigma=\Sigma$、$\Sigma^\dagger\Sigma\Sigma^\dagger=\Sigma^\dagger$，且 $\Sigma\Sigma^\dagger$、$\Sigma^\dagger\Sigma$ 为对称对角阵。

    **第一步**：由 $\Sigma\Sigma^\dagger\Sigma=\Sigma$ 得 $AA^\dagger A=U\Sigma\Sigma^\dagger\Sigma V^T=A$，同理 $A^\dagger AA^\dagger=A^\dagger$；又 $AA^\dagger=U\Sigma\Sigma^\dagger U^T$ 与 $A^\dagger A=V\Sigma^\dagger\Sigma V^T$ 均对称，故四条 Penrose 条件成立。

    **第二步**：对任意 $\boldsymbol b$，令 $\boldsymbol x=V\boldsymbol z$、$\boldsymbol c=U^T\boldsymbol b$，则

    $$\|A\boldsymbol x-\boldsymbol b\|_2^2=\|\Sigma\boldsymbol z-\boldsymbol c\|_2^2=\sum_{i=1}^r(\sigma_i z_i-c_i)^2+\sum_{i=r+1}^m c_i^2.$$

    前 $r$ 项要求 $z_i=c_i/\sigma_i$ 才取极小；$z_{r+1},\dots,z_n$ 可任意，为使 $\|\boldsymbol x\|_2=\|\boldsymbol z\|_2$ 最小应全取零。于是 $\boldsymbol z=\Sigma^\dagger\boldsymbol c$，即 $\boldsymbol x^\dagger=V\Sigma^\dagger U^T\boldsymbol b$。

    **结论**：$A^\dagger$ 为伪逆且 $\boldsymbol x^\dagger$ 为最小范数最小二乘解。 $\square$

当 $A$ 可逆时 $A^\dagger=A^{-1}$；列满秩时 $A^\dagger=(A^TA)^{-1}A^T$，行满秩时 $A^\dagger=A^T(AA^T)^{-1}$。直接用 SVD 计算最小二乘解比形成法方程组更稳定：对列满秩的 $A$ 记 $\kappa_2(A)=\|A\|_2\|A^\dagger\|_2$，则 $\kappa_2(A^TA)=\kappa_2(A)^2$，而 SVD 不形成乘积，避免了条件数被平方；法方程组在有限精度下的失效数值例见[最小二乘问题](least-squares.md)。

## 3. 低秩逼近与数值秩

保留前 $k$ 个奇异值及其奇异向量，得到秩不超过 $k$ 的 $A_k$；Eckart–Young 定理说明这是所有秩不超过 $k$ 的矩阵中在 2 范数意义下对 $A$ 的最佳逼近。

!!! abstract "定理 3.1（Eckart–Young，2 范数）"
    设 $A=U\Sigma V^T$，$\operatorname{rank}(A)=r$，对 $1\le k<r$ 令 $A_k=\sum_{i=1}^k\sigma_i\boldsymbol u_i\boldsymbol v_i^T$。则对任意满足 $\operatorname{rank}(C)\le k$ 的 $C\in\mathbb{R}^{m\times n}$，有 $\|A-C\|_2\ge\sigma_{k+1}$，且 $\|A-A_k\|_2=\sigma_{k+1}$。

??? note "证明"
    **要证**：对任意秩不超过 $k$ 的 $C$ 有 $\|A-C\|_2\ge\sigma_{k+1}$，而 $C=A_k$ 时取到等号。

    **已知**：$A=U\Sigma V^T$ 为奇异值分解；$\operatorname{rank}(C)\le k$ 时 $\dim\mathcal N(C)\ge n-k$；$\boldsymbol v_1,\dots,\boldsymbol v_{k+1}$ 标准正交。

    **第一步**：$\operatorname{span}\{\boldsymbol v_1,\dots,\boldsymbol v_{k+1}\}$ 与 $\mathcal N(C)$ 的维数之和为 $(k+1)+(n-k)>n$，故交非平凡。取交中的单位向量 $\boldsymbol x$，则 $C\boldsymbol x=\boldsymbol 0$ 且 $\boldsymbol x=\sum_{i=1}^{k+1}(\boldsymbol v_i^T\boldsymbol x)\boldsymbol v_i$。

    **第二步**：于是

    $$\|(A-C)\boldsymbol x\|_2^2=\|A\boldsymbol x\|_2^2=\sum_{i=1}^{k+1}\sigma_i^2(\boldsymbol v_i^T\boldsymbol x)^2\ge\sigma_{k+1}^2,$$

    故 $\|A-C\|_2\ge\sigma_{k+1}$。另一方面 $A-A_k=\sum_{i=k+1}^r\sigma_i\boldsymbol u_i\boldsymbol v_i^T$ 的非零奇异值为 $\sigma_{k+1},\dots,\sigma_r$，其 2 范数为 $\sigma_{k+1}$。

    **结论**：截断 SVD 在 2 范数下最优。 $\square$

类似地，Frobenius 范数下有 $\|A-A_k\|_F=\bigl(\sum_{i=k+1}^r\sigma_i^2\bigr)^{1/2}$，且它也是所有秩不超过 $k$ 的矩阵中的最小值（由奇异值的 Mirsky 不等式得到）。

!!! abstract "定义 3.1（数值秩）"
    给定容差 $\tau>0$，$A$ 的奇异值中大于 $\tau$ 的个数称为 $A$ 在容差 $\tau$ 下的**数值秩**（numerical rank）。常用取法为 $\tau=\max(m,n)u\sigma_1$，其中 $u$ 是机器精度。

数值秩依赖容差与浮点精度。取 $A=\operatorname{diag}(1,10^{-8})$（$m=n=2$）：在双精度 $u\approx1.1\times10^{-16}$ 下 $\tau\approx2.2\times10^{-16}$，两奇异值都超过 $\tau$，数值秩为 $2$；改用单精度 $u\approx6.0\times10^{-8}$ 时 $\tau\approx1.2\times10^{-7}$，$\sigma_2=10^{-8}<\tau$，数值秩降为 $1$，尽管 $A$ 非奇异且 $\kappa_2(A)=10^8$。因此不能只看奇异值是否严格为零，应同时检查相邻奇异值的间隙。低秩逼近用于图像压缩、去噪、主成分分析与模型降阶：截断到前 $k$ 项相当于保留主要能量、丢弃次要方向。

## 4. 二对角化与隐式 QR 迭代

实际计算 SVD 通常不显式形成 $A^TA$，因为会把条件数平方。标准路线是先用正交变换把 $A$ 化为上二对角阵 $B$，再隐式地对三对角阵 $B^TB$ 做带位移的对称 QR 迭代，使奇异值在对角线上收敛出来；以下用 $G(i,j)$ 表示作用在第 $i,j$ 个坐标上的 Givens 变换。

**算法 4.1（Householder 二对角化）** 输入 $A\in\mathbb{R}^{m\times n}$（$m\ge n$）。交替进行左右 Householder 变换：

1. 对 $k=1,\dots,n$，取 Householder 变换 $P_k$，使左乘 $P_k^T$ 后第 $k$ 列在 $k+1:m$ 行为零；
2. 若 $k<n-1$，取 Householder 变换 $H_k$，使右乘 $H_k$ 后第 $k$ 行在 $k+2:n$ 列为零；
3. 继续交替，最终得到正交矩阵 $U,V$ 及上二对角阵 $B$：

$$U^TAV=\begin{pmatrix}B\\0\end{pmatrix},\qquad B=\begin{pmatrix}\delta_1&\gamma_1&&\\&\ddots&\ddots&\\&&\ddots&\gamma_{n-1}\\&&&\delta_n\end{pmatrix}.$$

此时 $B^TB$ 是对称三对角阵，对角元为 $\delta_i^2+\gamma_{i-1}^2$、非对角元为 $\delta_i\gamma_i$（约定 $\gamma_0=0$）；二对角化因此是 $A^TA$ 三对角化的隐式实现，却没有真正形成乘积。这一阶段约需 $4mn^2-\frac43n^3$ 次运算；若同时累积 $U$ 和 $V$，分别再加 $4m^2n-\frac43n^3$ 与 $\frac43n^3$ 次运算。

**算法 4.2（带 Wilkinson 位移的 SVD 迭代）** 设 $n\ge2$。对 $T=B^TB$ 的右下 $2\times2$ 块

$$T_2=\begin{pmatrix}\delta_{n-1}^2+\gamma_{n-2}^2&\delta_{n-1}\gamma_{n-1}\\\delta_{n-1}\gamma_{n-1}&\delta_n^2+\gamma_{n-1}^2\end{pmatrix}$$

取靠近 $\delta_n^2+\gamma_{n-1}^2$ 的特征值作位移 $\mu$。为在不形成 $T$ 的前提下完成一步隐式 QR 迭代，先由 $(\delta_1^2-\mu,\delta_1\gamma_1)^T$ 确定首个 Givens 变换，再在 $B$ 上左右交替追赶产生的非对角元：左乘 $G(1,2)$ 消去 $(2,1)$ 会在 $(1,3)$ 产生非零元，右乘 $G(2,3)$ 消去 $(1,3)$ 又会在 $(3,2)$ 产生非零元，如此交替直至恢复上二对角形。一般一步约需 $30n$ 次四则运算与 $2n$ 次开方。

迭代前要处理可约情形：$B^TB$ 不可约当且仅当 $\delta_j\gamma_j\ne0$（$j=1,\dots,n-1$）。若 $\gamma_j=0$，则 $B$ 分块对角，问题裂为两个低阶二对角阵；若 $\delta_j=0$ 而 $\gamma_j\ne0$，可用 Givens 变换把 $B$ 的第 $j$ 行化为零后再分裂。

## 5. SVD 算法、收敛准则与计算代价

把二对角化与迭代配合收敛判定，即得完整的 SVD 算法。记 $B=(b_{ij})$，令 $\varepsilon$ 略大于机器精度 $u$，当 $|b_{i,i+1}|\le\varepsilon(|b_{ii}|+|b_{i+1,i+1}|)$ 或 $|b_{ii}|\le\varepsilon\|B\|_\infty$ 时把该元视为零。

**算法 5.1（SVD 算法）** 输入 $A\in\mathbb{R}^{m\times n}$（$m\ge n$）。

1. 二对角化：用算法 4.1 得到 $U^TAV=\begin{pmatrix}B\\0\end{pmatrix}$。
2. 收敛判定：把满足 $|b_{i,i+1}|\le\varepsilon(|b_{ii}|+|b_{i+1,i+1}|)$ 的超对角元置零，把满足 $|b_{ii}|\le\varepsilon\|B\|_\infty$ 的对角元置零。
3. 分裂与停止：确定整数 $\ell,q$（$0\le\ell$，$q\le n$，$\ell+q\le n$）使 $B=\operatorname{diag}(B_{11},B_{22},B_{33})$，其中 $B_{11}$ 为 $\ell$ 阶、$B_{33}$ 为 $q$ 阶对角阵、$B_{22}$ 的超对角元均非零。若 $q=n$ 则输出结果并停止。
4. 迭代：若 $B_{22}$ 有零对角元（最后一个除外），用 Givens 变换把对应行化为零并累积到 $U$，回到步骤 2；否则对 $B_{22}$ 施行算法 4.2，把变换累积到 $U,V$，回到步骤 2。

该算法的渐近收敛速度是三次的。只计算奇异值时，平均运算量约为 $4mn^2-\frac43n^3$；计算完整分解时约为 $4m^2n+8mn^2+9n^3$。除 QR 路线外，单边 Jacobi 方法反复旋转 $A$ 的列使其正交，列范数即为奇异值，对小奇异值有较高相对精度；二分法适合求指定奇异值；分而治之法便于并行计算大型矩阵的全部奇异值。

## 例题

!!! example "例 6.1（2 阶矩阵的 SVD 与秩 1 逼近）"
    设 $A=\begin{pmatrix}1&2\\2&1\end{pmatrix}$，求其奇异值分解及最佳秩 1 逼近。

??? note "解答"
    **解**：$A$ 对称，特征值为 $3,-1$，对应单位特征向量 $\boldsymbol q_1=(1,1)^T/\sqrt2$、$\boldsymbol q_2=(1,-1)^T/\sqrt2$。取

    $$U=\frac{1}{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},\quad V=\frac{1}{\sqrt2}\begin{pmatrix}1&-1\\1&1\end{pmatrix},\quad \Sigma=\operatorname{diag}(3,1),$$

    则 $A=U\Sigma V^T$，奇异值为 $3,1$。最佳秩 1 逼近为

    $$A_1=3\boldsymbol u_1\boldsymbol v_1^T=\frac{3}{2}\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad \|A-A_1\|_2=1,\quad \|A-A_1\|_F=1.$$

!!! example "例 6.2（秩亏最小二乘的最小范数解）"
    设 $A=\begin{pmatrix}1&1\\1&1\end{pmatrix}$、$\boldsymbol b=(2,0)^T$，求最小范数最小二乘解。

??? note "解答"
    **解**：$A^TA=\begin{pmatrix}2&2\\2&2\end{pmatrix}$ 的特征值为 $4,0$，故 $A$ 只有一个非零奇异值 $\sigma_1=2$，对应 $\boldsymbol u_1=\boldsymbol v_1=(1,1)^T/\sqrt2$。于是

    $$A^\dagger=\frac{1}{\sigma_1}\boldsymbol v_1\boldsymbol u_1^T=\frac14\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad \boldsymbol x^\dagger=A^\dagger\boldsymbol b=\begin{pmatrix}1/2\\1/2\end{pmatrix}.$$

    验算：$A\boldsymbol x^\dagger=(1,1)^T$，残差 $\boldsymbol b-A\boldsymbol x^\dagger=(1,-1)^T$ 与 $\mathcal R(A)$ 正交，且 $\|\boldsymbol x^\dagger\|_2=1/\sqrt2$ 在所有最小二乘解中最小。

## 习题

1. 设 $A\in\mathbb{R}^{m\times n}$。证明 $A$ 的非零奇异值的平方正好是 $A^TA$ 与 $AA^T$ 的非零特征值。
2. 证明实对称矩阵的奇异值正好是其特征值的绝对值。

??? note "习题答案"
    **1.** 写 $A=U\Sigma V^T$，则 $A^TA=V\Sigma^T\Sigma V^T$、$AA^T=U\Sigma\Sigma^TU^T$。$\Sigma^T\Sigma$ 的非零对角元正是 $\sigma_1^2,\dots,\sigma_r^2$，故结论成立。

    **2.** 由谱分解 $A=Q\Lambda Q^T$，取 $U=Q$、$\Sigma=\operatorname{diag}(|\lambda_1|,\dots,|\lambda_n|)$、$V=Q\operatorname{diag}(\operatorname{sign}\lambda_1,\dots,\operatorname{sign}\lambda_n)$（零特征值处符号任取）即得 $A=U\Sigma V^T$，故奇异值为 $|\lambda_i|$。

## 相关页面

- 先修：[最小二乘问题](least-squares.md)、[特征值问题的数值方法](eigenvalue.md)
- 相关：[Krylov 子空间方法与共轭梯度法](krylov-cg.md)、[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)
- 应用：[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)、[图矩阵与图空间](../graph/graph-matrix.md)
