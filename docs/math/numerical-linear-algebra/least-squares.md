# 最小二乘问题

当方程个数多于未知数时，$Ax=b$ 通常无解。最小二乘把“求解”改为“使残差 $|b-Ax|_2$ 最小”，是数据拟合与线性模型的基本工具。本页从几何与代数两条线索刻画最小二乘解，介绍法方程组、Householder 与 Givens 初等正交变换以及基于 QR 分解的正交变换法，并分析解对右端扰动的敏感性。

!!! tip "前置与后续"
    前置：[向量范数与矩阵范数](norms.md)、[正交变换与 QR 分解](orthogonal-qr.md)。后续阅读：[奇异值分解与低秩逼近](svd.md)、[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)；函数逼近视角见[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)。

## 1. 最小二乘问题与解的存在唯一性

给定 $m$ 个取样点 $t_1,\dots,t_m$、观测值 $y_1,\dots,y_m$ 及已知函数 $\psi_1,\dots,\psi_n$，用线性组合 $f(x;t)=\sum_{j=1}^n x_j\psi_j(t)$ 拟合数据。记残量

$$r_i(x)=y_i-\sum_{j=1}^n x_j\psi_j(t_i),\qquad i=1,\dots,m,$$

并令 $A=(\psi_j(t_i))_{m\times n}$、$b=(y_i)_{i=1}^m$，则 $r(x)=b-Ax$。当 $m>n$ 时一般不能让所有残量为零，转而要求残向量的 2 范数最小。

!!! abstract "定义 1.1（线性最小二乘问题）"
    给定 $A\in\mathbb{R}^{m\times n}$ 与 $b\in\mathbb{R}^m$，求 $x\in\mathbb{R}^n$ 使

    $$\min_{x\in\mathbb{R}^n}\|b-Ax\|_2.$$

    称其为**线性最小二乘问题**（least squares problem），$r(x)=b-Ax$ 称为**残向量**。若 $m>n$，称 $Ax=b$ 为**超定方程组**；若 $m<n$，称为**欠定方程组**。本页主要讨论 $m>n$ 且 $\operatorname{rank}(A)=n$ 的列满秩情形。

记 $A$ 的值域 $\mathcal{R}(A)=\{Ax:x\in\mathbb{R}^n\}$ 与零空间 $\mathcal{N}(A)=\{x:Ax=0\}$，两者满足 $\mathbb{R}^m=\mathcal{R}(A)\oplus\mathcal{R}(A)^\perp$。

!!! abstract "定理 1.1（最小二乘解的存在性与唯一性）"
    对任意 $A\in\mathbb{R}^{m\times n}$、$b\in\mathbb{R}^m$，线性最小二乘问题总有解；其解唯一的充分必要条件是 $\mathcal{N}(A)=\{0\}$。记全部解的集合为 $\mathcal{X}_{LS}$。

??? note "证明"
    **要证**：最小二乘问题总有解，且 $\mathcal{X}_{LS}$ 为单点集当且仅当 $\mathcal{N}(A)=\{0\}$。

    **已知**：$\mathbb{R}^m=\mathcal{R}(A)\oplus\mathcal{R}(A)^\perp$，$b$ 唯一分解为 $b=b_1+b_2$，其中 $b_1\in\mathcal{R}(A)$、$b_2\in\mathcal{R}(A)^\perp$。

    **第一步**：对任意 $x$，$b_1-Ax\in\mathcal{R}(A)$ 且与 $b_2$ 正交，故

    $$\|b-Ax\|_2^2=\|b_1-Ax\|_2^2+\|b_2\|_2^2.$$

    达到极小当且仅当 $Ax=b_1$；因 $b_1\in\mathcal{R}(A)$，这样的 $x$ 存在。

    **第二步**：若 $x_0$ 是一个解，则任意解 $x$ 满足 $A(x-x_0)=0$，即 $\mathcal{X}_{LS}=x_0+\mathcal{N}(A)$，故解集为单点集当且仅当 $\mathcal{N}(A)=\{0\}$。

    **结论**：最小二乘问题总有解，唯一性等价于 $\mathcal{N}(A)=\{0\}$。$\square$

当 $A$ 列满秩时最小二乘解唯一；若列不满秩，解集含无穷多个向量。可以证明解集中存在唯一的 2 范数最小者，记作 $x_{LS}$；秩亏情形它由 Moore–Penrose 广义逆给出，见[奇异值分解与低秩逼近](svd.md)。

## 2. 法方程组与条件数

由定理 1.1 的证明，最优残向量 $r=b-Ax=b_2$ 落在 $\mathcal{R}(A)^\perp$，即与 $A$ 的每一列正交。这给出最小二乘解满足的代数方程。

!!! abstract "定理 2.1（法方程组）"
    $x\in\mathcal{X}_{LS}$ 当且仅当

    $$A^TAx=A^Tb.$$

    若 $A$ 列满秩，则 $A^TA$ 对称正定，法方程组有唯一解 $x=(A^TA)^{-1}A^Tb$。

??? note "证明"
    **要证**：$x$ 是最小二乘解当且仅当它满足 $A^TAx=A^Tb$；列满秩时 $A^TA$ 对称正定。

    **已知**：$r(x)=b-Ax$；定理 1.1 证明中的分解 $b=b_1+b_2$，$b_1\in\mathcal{R}(A)$、$b_2\in\mathcal{R}(A)^\perp$。

    **第一步**：若 $x$ 为最小二乘解，则 $Ax=b_1$、$r(x)=b_2$，于是 $A^Tr(x)=A^Tb_2=0$，即 $A^TAx=A^Tb$。

    **第二步**：反之设 $A^Tr(x)=0$。对任意 $y\in\mathbb{R}^n$，

    $$\|b-A(x+y)\|_2^2=\|r(x)\|_2^2-2y^TA^Tr(x)+\|Ay\|_2^2=\|r(x)\|_2^2+\|Ay\|_2^2\ge\|r(x)\|_2^2,$$

    故 $x\in\mathcal{X}_{LS}$。

    **第三步**：若 $A$ 列满秩，$x^TA^TAx=\|Ax\|_2^2=0$ 推出 $x=0$，故 $A^TA$ 正定；它又对称，因此对称正定，解唯一。

    **结论**：法方程组刻画全部最小二乘解，列满秩时解唯一。$\square$

**算法 2.1（法方程组方法）**：计算 $C=A^TA$ 与 $d=A^Tb$；作 Cholesky 分解 $C=LL^T$；求解 $Ly=d$ 与 $L^Tx=y$。形成 $A^TA$ 却可能丢失 $A$ 的信息：取

$$A=\begin{pmatrix}1&1&1\\ \varepsilon&0&0\\0&\varepsilon&0\\0&0&\varepsilon\end{pmatrix},\qquad A^TA=\begin{pmatrix}1+\varepsilon^2&1&1\\1&1+\varepsilon^2&1\\1&1&1+\varepsilon^2\end{pmatrix}.$$

若 $\varepsilon=10^{-3}$ 且在 6 位十进制浮点数上计算，$1+\varepsilon^2=1+10^{-6}$ 被舍入为 $1$，$A$ 后三行的信息全部丧失。条件数的变化定量地说明了这一现象。

!!! abstract "定理 2.2（法方程组的条件数）"
    设 $A$ 列满秩，$A^\dagger=(A^TA)^{-1}A^T$，$\kappa_2(A)=\|A\|_2\|A^\dagger\|_2$。则

    $$\kappa_2(A^TA)=\kappa_2(A)^2.$$

??? note "证明"
    **要证**：$\kappa_2(A^TA)=\kappa_2(A)^2$。

    **已知**：$A$ 列满秩，$A^\dagger=(A^TA)^{-1}A^T$，且 $\|A\|_2^2=\|A^TA\|_2$、$\|A^\dagger\|_2^2=\|(A^TA)^{-1}\|_2$。

    **第一步**：由范数恒等式，

    $$\kappa_2(A)^2=\|A\|_2^2\|A^\dagger\|_2^2=\|A^TA\|_2\|(A^TA)^{-1}\|_2.$$

    **第二步**：右端正是 $\kappa_2(A^TA)$ 的定义。

    **结论**：$\kappa_2(A^TA)=\kappa_2(A)^2$，故化为法方程组会使条件数平方，增大误差敏感度。$\square$

在列满秩情形，$A^\dagger=(A^TA)^{-1}A^T$ 满足 $AA^\dagger A=A$、$A^\dagger AA^\dagger=A^\dagger$、$(AA^\dagger)^T=AA^\dagger$、$(A^\dagger A)^T=A^\dagger A$，它就是 $A$ 的 Moore–Penrose 广义逆，且 $x_{LS}=A^\dagger b$。

## 3. 初等正交变换

避免条件数平方的办法是不显式形成 $A^TA$，而用正交变换把 $A$ 化为上三角。正交变换保持 2 范数，因此不会放大舍入误差。最常用的两种是 Householder 变换与 Givens 变换。

!!! abstract "定义 3.1（Householder 变换）"
    设 $w\in\mathbb{R}^n$ 满足 $\|w\|_2=1$，称 $H=I-2ww^T$ 为 **Householder 变换**（初等反射矩阵、镜像变换）。

!!! abstract "定理 3.1（Householder 变换的性质）"
    Householder 变换满足：

    1. 对称性 $H^T=H$；
    2. 正交性 $H^TH=I$；
    3. 对合性 $H^2=I$；
    4. 对任意 $x\in\mathbb{R}^n$，$Hx$ 是 $x$ 关于超平面 $\operatorname{span}\{w\}^\perp$ 的镜像反射。

??? note "证明"
    **要证**：上述四条性质。

    **已知**：$w^Tw=1$，$H=I-2ww^T$。

    **第一步**：$H^T=H$ 显然。于是

    $$H^TH=H^2=(I-2ww^T)^2=I-4ww^T+4w(w^Tw)w^T=I,$$

    故 $H$ 正交且 $H^2=I$。

    **第二步**：把 $x$ 写成 $x=u+\alpha w$，其中 $u\perp w$。利用 $w^Tu=0$ 与 $w^Tw=1$，得

    $$Hx=u+\alpha w-2w(w^Tu)-2\alpha w(w^Tw)=u-\alpha w,$$

    即 $w$ 方向分量反号、垂直分量不变，正是镜像反射。

    **结论**：四条性质均成立。$\square$

!!! abstract "定理 3.2（Householder 消元）"
    设 $0\ne x\in\mathbb{R}^n$，取使 $x-\alpha e_1\ne0$ 的符号 $\alpha=\pm\|x\|_2$，并令 $w=(x-\alpha e_1)/\|x-\alpha e_1\|_2$，则 $\|w\|_2=1$ 且

    $$Hx=\alpha e_1.$$

    因此一次 Householder 变换能把 $x$ 的第 $2$ 至第 $n$ 个分量全部消为零。

??? note "证明"
    **要证**：按上式定义的 $H=I-2ww^T$ 满足 $Hx=\alpha e_1$。

    **已知**：$w=(x-\alpha e_1)/\|x-\alpha e_1\|_2$，$\|x\|_2=|\alpha|$，$w^Tw=1$。

    **第一步**：记 $v=x-\alpha e_1$，则 $Hx=x-2w(w^Tx)$，且

    $$v^Tv=2(\alpha^2-\alpha x_1),\qquad v^Tx=\alpha(\alpha-x_1).$$

    **第二步**：于是 $2v^Tx/(v^Tv)=1$，故 $Hx=x-v=\alpha e_1$。

    **结论**：$H$ 把 $x$ 化为仅含第一个分量的向量。$\square$

实际计算取 $\alpha=\|x\|_2$，用 $v=x-\alpha e_1$；当 $x$ 接近 $e_1$ 时 $v_1=x_1-\alpha$ 会严重抵消，改用

$$v_1=\frac{-(x_2^2+\cdots+x_n^2)}{x_1+\alpha}.$$

为避免上溢下溢，先令 $x\leftarrow x/\|x\|_\infty$。计算时只用 $v$ 与 $\beta=2/(v^Tv)$（将 $v$ 规格化为首分量为 $1$），$H=I-\beta vv^T$；左乘矩阵时先算 $u=\beta A^Tv$，再算 $A-vu^T$，运算量为 $4mn$。

**算法 3.1（Householder 向量）**：输入 $x$ 后依次执行：$\eta=\|x\|_\infty$，$x\leftarrow x/\eta$，$\sigma=x_2^2+\cdots+x_n^2$，$v=(x_1,x_2,\dots,x_n)$；若 $\sigma=0$ 则 $\beta=0$，否则令 $\alpha=\sqrt{x_1^2+\sigma}$，当 $x_1\le0$ 取 $v_1=x_1-\alpha$，当 $x_1>0$ 取 $v_1=-\sigma/(x_1+\alpha)$，再令 $\beta=2v_1^2/(\sigma+v_1^2)$ 并把 $v$ 除以 $v_1$。

!!! abstract "定义 3.2（Givens 变换）"
    设 $1\le i<k\le n$，$c=\cos\theta$，$s=\sin\theta$。定义

    $$G(i,k,\theta)=I+s(e_ie_k^T-e_ke_i^T)+(c-1)(e_ie_i^T+e_ke_k^T).$$

    它只改变向量的第 $i,k$ 个分量：$(Gx)_i=cx_i+sx_k$，$(Gx)_k=-sx_i+cx_k$，其余分量不变。

取 $c=x_i/\sqrt{x_i^2+x_k^2}$、$s=x_k/\sqrt{x_i^2+x_k^2}$，便有 $(Gx)_i=\sqrt{x_i^2+x_k^2}$、$(Gx)_k=0$。实际计算按分母较大的分量归一化以避免溢出：若 $|x_k|>|x_i|$，置 $\tau=x_i/x_k$、$s=1/\sqrt{1+\tau^2}$、$c=s\tau$；否则置 $\tau=x_k/x_i$、$c=1/\sqrt{1+\tau^2}$、$s=c\tau$。Givens 变换左乘矩阵时只改变第 $i,k$ 两行。

## 4. QR 分解与正交变换法

对任意正交矩阵 $Q\in\mathbb{R}^{m\times m}$，$\|Ax-b\|_2=\|Q^T(Ax-b)\|_2$。于是原最小二乘问题等价于 $\min\|Q^TAx-Q^Tb\|_2$；适当选 $Q$ 把 $A$ 化为上三角，问题就变为回代求解。

!!! abstract "定理 4.1（QR 分解）"
    设 $A\in\mathbb{R}^{m\times n}$，$m\ge n$。则存在正交矩阵 $Q\in\mathbb{R}^{m\times m}$ 与对角元非负的上三角矩阵 $R\in\mathbb{R}^{n\times n}$，使

    $$A=Q\begin{pmatrix}R\\0\end{pmatrix}.$$

    当 $m=n$ 且 $A$ 非奇异时，在上述对角元非负的约定下分解唯一。

??? note "证明"
    **要证**：QR 分解的存在性；方阵非奇异时的唯一性。

    **已知**：定理 3.2（Householder 消元）；对阶数 $n$ 作归纳。

    **第一步**：$n=1$ 时由定理 3.2 即得。设结论对 $p\times(n-1)$ 矩阵成立。记 $A$ 第一列为 $a_1$，存在正交 $Q_1$ 使 $Q_1^Ta_1=\|a_1\|_2e_1$，于是

    $$Q_1^TA=\begin{pmatrix}\|a_1\|_2&v^T\\0&A_1\end{pmatrix}.$$

    **第二步**：对 $(m-1)\times(n-1)$ 矩阵 $A_1$ 用归纳假设，$A_1=Q_2\binom{R_2}{0}$。令 $Q=Q_1\operatorname{diag}(1,Q_2)$、$R=\begin{pmatrix}\|a_1\|_2&v^T\\0&R_2\end{pmatrix}$，则 $A=Q\binom{R}{0}$，且 $R$ 对角元非负。

    **第三步**：若 $m=n$、$A$ 非奇异且 $A=QR=\tilde Q\tilde R$，则 $\tilde Q^TQ=\tilde RR^{-1}$ 同时为正交矩阵与对角元全正的上三角矩阵，只能为 $I$，故 $Q=\tilde Q$、$R=\tilde R$。

    **结论**：QR 分解存在，方阵非奇异时唯一。$\square$

用 Householder 变换实现 QR 分解时，第 $j$ 步对 $A(j:m,j)$ 构造 $H_j$ 使其首列以下为零，再把 $H_j$ 作用到 $A(j:m,j:n)$。对 $j=1,\dots,n$ 做完后得到上三角 $R$ 与 $Q=H_1\cdots H_n$。总运算量约为 $2n^2(m-n/3)$；分解后可用 $A$ 的下三角部分存放 Householder 向量、另用数组存 $\beta$。用 Givens 变换也可实现 QR 分解，运算量约为 Householder 方法的两倍，但矩阵稀疏时更灵活。

!!! abstract "定理 4.2（QR 方法求解最小二乘问题）"
    设 $A\in\mathbb{R}^{m\times n}$ 列满秩，$m\ge n$，$A=Q\binom{R}{0}$。把 $Q$ 分块为 $Q=(Q_1\ Q_2)$，其中 $Q_1$ 有 $n$ 列，并令

    $$Q^Tb=\binom{Q_1^Tb}{Q_2^Tb}=\binom{c_1}{c_2}.$$

    则 $\|Ax-b\|_2^2=\|Rx-c_1\|_2^2+\|c_2\|_2^2$，$x$ 是最小二乘解当且仅当 $Rx=c_1$。此时解唯一，最小残差为 $\|c_2\|_2$。

??? note "证明"
    **要证**：最小二乘问题等价于上三角方程组 $Rx=c_1$，且最小残差为 $\|c_2\|_2$。

    **已知**：$Q$ 正交，$A=Q\binom{R}{0}$，$\|Qz\|_2=\|z\|_2$，$R$ 非奇异。

    **第一步**：由正交不变性，

    $$\|Ax-b\|_2^2=\left\|Q^T(Ax-b)\right\|_2^2=\left\|\binom{R}{0}x-\binom{c_1}{c_2}\right\|_2^2=\|Rx-c_1\|_2^2+\|c_2\|_2^2.$$

    **第二步**：$\|c_2\|_2^2$ 与 $x$ 无关，只需使 $\|Rx-c_1\|_2^2$ 最小。$R$ 非奇异使 $Rx=c_1$ 有唯一解 $x=R^{-1}c_1$，此时第一项为零。

    **结论**：最小二乘解由 $Rx=c_1$ 唯一确定，最小残差为 $\|c_2\|_2$。$\square$

**算法 4.1（QR 方法求解最小二乘）**：步骤是计算 $A$ 的 QR 分解；对 $b$ 依次作用同一串 Householder 变换得到 $c=Q^Tb$，取前 $n$ 个分量 $c_1$；回代解 $Rx=c_1$。计算中不必显式形成 $Q$，只需保存 Householder 向量与 $\beta$。

## 5. 敏感性与条件数

设右端受到扰动，$\tilde b=b+\delta b$，$x$ 与 $x+\delta x$ 分别是 $\min\|b-Ax\|_2$ 与 $\min\|\tilde b-Ax\|_2$ 的解。记 $b_1,\tilde b_1$ 分别为 $b,\tilde b$ 在 $\mathcal{R}(A)$ 上的正交投影；由定理 1.1 的证明，只有这一投影决定解。

!!! abstract "定理 5.1（右端扰动下的误差界）"
    设 $A$ 列满秩，$A^\dagger=(A^TA)^{-1}A^T$，$\kappa_2(A)=\|A\|_2\|A^\dagger\|_2$。若 $b_1\ne0$，则

    $$\frac{\|\delta x\|_2}{\|x\|_2}\le\kappa_2(A)\frac{\|b_1-\tilde b_1\|_2}{\|b_1\|_2}.$$

??? note "证明"
    **要证**：上述相对误差界。

    **已知**：$x=A^\dagger b$，$x+\delta x=A^\dagger\tilde b$；$b=b_1+b_2$，$b_2\in\mathcal{R}(A)^\perp$，故 $A^Tb_2=0$。

    **第一步**：$A^\dagger b=A^\dagger b_1+A^\dagger b_2=A^\dagger b_1$，同理 $A^\dagger\tilde b=A^\dagger\tilde b_1$。因此

    $$\|\delta x\|_2=\|A^\dagger(b_1-\tilde b_1)\|_2\le\|A^\dagger\|_2\|b_1-\tilde b_1\|_2.$$

    **第二步**：由 $Ax=b_1$ 得 $\|b_1\|_2\le\|A\|_2\|x\|_2$。两式相除即得

    $$\frac{\|\delta x\|_2}{\|x\|_2}\le\frac{\|A^\dagger\|_2\|A\|_2\|b_1-\tilde b_1\|_2}{\|b_1\|_2}=\kappa_2(A)\frac{\|b_1-\tilde b_1\|_2}{\|b_1\|_2}.$$

    **结论**：误差仅由投影变化与 $\kappa_2(A)$ 控制，界成立。$\square$

称 $\kappa_2(A)$ 为最小二乘问题的条件数，它同时衡量解对右端扰动的敏感程度。$\kappa_2(A)$ 很大时问题病态；此处只讨论 $b$ 的扰动，$A$ 与 $b$ 同时扰动的情形更复杂。秩亏时法方程组奇异，常取 2 范数最小的解 $x_{LS}=A^\dagger b$（$A^\dagger$ 为 Moore–Penrose 广义逆，可由 SVD 计算）；在反问题中还可用 Tikhonov 正则化 $\min(\|Ax-b\|_2^2+\mu\|x\|_2^2)$ 稳定求解。

## 例题

!!! example "例 6.1（直线拟合）"
    用直线 $y=c+dt$ 拟合数据 $(0,1),(1,2),(2,4)$，求最小二乘意义下的 $c,d$。

??? note "解答"
    代入三点得 $A=\begin{pmatrix}1&0\\1&1\\1&2\end{pmatrix}$、$b=\begin{pmatrix}1\\2\\4\end{pmatrix}$。计算 $A^TA=\begin{pmatrix}3&3\\3&5\end{pmatrix}$、$A^Tb=\begin{pmatrix}7\\10\end{pmatrix}$。法方程组为 $3c+3d=7$、$3c+5d=10$，相减得 $d=3/2$，回代得 $c=5/6$。拟合直线为 $y=5/6+(3/2)t$。

!!! example "例 6.2（病态问题的三种方法）"
    令 $\kappa>1$ 且

    $$A=\begin{pmatrix}\frac{\kappa}{\sqrt2}+\frac12&-\frac{\kappa}{\sqrt6}+\frac{\sqrt3}{2}\\-\frac{\kappa}{\sqrt2}&\frac{\kappa}{\sqrt6}\\\frac{\kappa}{\sqrt2}-\frac12&-\frac{\kappa}{\sqrt6}-\frac{\sqrt3}{2}\end{pmatrix},\qquad b=\begin{pmatrix}3\\2\\-1\end{pmatrix}.$$

    $A$ 的奇异值为 $\sqrt2\kappa$ 与 $\sqrt2$，条件数为 $\kappa$；其唯一最小二乘解为 $x_*=(1,\sqrt3)^T$，且 $r(x_*)=\sqrt6$ 与 $\kappa$ 无关。

??? note "解答"
    分别对 $\kappa=10^5,10^7,10^9$ 用三种方法求解：NC 为 Cholesky 求解法方程组，NG 为列主元 Gauss 求解法方程组，QR 为正交变换法。下表每格为 $r(\tilde x)/\|\tilde x-x_*\|_2$：

    | $\kappa$ | NC | NG | QR |
    |---|---|---|---|
    | $10^5$ | $2.449/0.000000$ | $2.449/0.000000$ | $2.449/0.000000$ |
    | $10^7$ | $2.449/0.001955$ | $2.449/0.001955$ | $2.449/0.000000$ |
    | $10^9$ | $3.742/2.000651$ | $3.742/2.000651$ | $2.449/0.000000$ |

    随 $\kappa$ 增大，法方程组方法的误差显著增大，QR 方法的解却基本不受影响，正反映了定理 2.2 中条件数平方的作用。

!!! example "例 6.3（QR 方法求最小二乘解）"
    设 $A=\begin{pmatrix}1&1\\1&-1\\1&0\end{pmatrix}$、$b=\begin{pmatrix}2\\0\\1\end{pmatrix}$，用 QR 分解求最小二乘解。

??? note "解答"
    两列 $a_1=(1,1,1)^T$、$a_2=(1,-1,0)^T$ 已正交且长度分别为 $\sqrt3$、$\sqrt2$，故

    $$Q=\begin{pmatrix}\frac1{\sqrt3}&\frac1{\sqrt2}\\\frac1{\sqrt3}&-\frac1{\sqrt2}\\\frac1{\sqrt3}&0\end{pmatrix},\qquad R=\begin{pmatrix}\sqrt3&0\\0&\sqrt2\end{pmatrix}.$$

    $c_1=Q^Tb=(\sqrt3,\sqrt2)^T$，回代 $Rx=c_1$ 得 $x=(1,1)^T$。此时 $Ax=(2,0,1)^T=b$，残差为零。

## 习题

1. 设 $A=\begin{pmatrix}1&2\\3&4\\5&6\end{pmatrix}$、$b=(1,1,1)^T$，用法方程组求对应最小二乘问题的解。
2. 设 $A=\begin{pmatrix}1&3&1&1\\2&0&0&0\\1&0&0&0\end{pmatrix}$、$b=(1,1,1)^T$，求最小二乘问题的全部解。
3. 设 $x=(1,0,4,6,3,4)^T$，求一个 Householder 变换 $H$ 和正数 $\alpha$，使 $Hx=(1,\alpha,4,6,0,0)^T$。

??? note "习题答案"
    **1.** $A^TA=\begin{pmatrix}35&44\\44&56\end{pmatrix}$，$A^Tb=(9,12)^T$。解得 $x=(-1,1)^T$，此时 $Ax=b$，残差为零。

    **2.** 法方程组为 $6x_1+3x_2+x_3+x_4=4$、$3x_1+9x_2+3x_3+3x_4=3$、$x_1+3x_2+x_3+x_4=1$。消元得 $x_1=3/5$、$3x_2+x_3+x_4=2/5$，故全部解为 $(3/5,\;2/15-(x_3+x_4)/3,\;x_3,\;x_4)^T$，其中 $x_3,x_4$ 任意。

    **3.** 只作用于第 $2,5,6$ 个分量。令 $v=(0,-5,0,0,3,4)^T$，则 $H=I-2vv^T/(v^Tv)$，且 $v^Tx=25$、$v^Tv=50$，于是 $Hx=x-v=(1,5,4,6,0,0)^T$，故 $\alpha=5$。

## 相关页面

- 先修：[向量范数与矩阵范数](norms.md)、[正交变换与 QR 分解](orthogonal-qr.md)
- 后续：[奇异值分解与低秩逼近](svd.md)、[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)
- 应用：[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)、[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)
