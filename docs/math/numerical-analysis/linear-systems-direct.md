# 线性方程组直接解法

解 $A\boldsymbol x=\boldsymbol b$ 的直接法在有限次算术内给出精确解（不计舍入），但有限精度下结果是否可信取决于主元选择、矩阵结构与条件数。本页从带主元的 Gauss 消去出发，整理出 LU 与 Cholesky 分解以及三对角系统的追赶法。最后分析舍入误差、残差与误差的区别、迭代改进和稀疏矩阵的填充问题。

!!! tip "前置与后续"
    前置：线性代数（行列式、对称正定矩阵、顺序主子式）、[误差分析与计算机算术](error-arithmetic.md)（舍入与相对误差）、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)（条件数）。后续：[Hermite 插值与三次样条](interpolation-hermite-spline.md)（弯矩方程组为三对角系统）、[常微分方程数值解](ode.md)（隐式方法每步解线性方程组）。

## 1. Gauss 消去与主元策略

设 $A=(a_{ij})\in\mathbb{R}^{n\times n}$ 非奇异，$\boldsymbol b\in\mathbb{R}^{n}$。Gauss 消去分**消元**与**回代**：第 $k$ 步用第 $k$ 行消去第 $k$ 列下方的元素，把 $A$ 化为上三角阵 $U$，再从最后一个方程倒推。记第 $k$ 步消元后的元素为 $a_{ij}^{(k)}$，乘子与更新为

$$m_{ik}=\frac{a_{ik}^{(k)}}{a_{kk}^{(k)}},\qquad a_{ij}^{(k+1)}=a_{ij}^{(k)}-m_{ik}a_{kj}^{(k)},\quad b_i^{(k+1)}=b_i^{(k)}-m_{ik}b_k^{(k)}.$$

消元约需 $\sum_{k=1}^{n-1}(n-k)^2\approx n^3/3$ 次乘法，回代约 $n^2/2$ 次，合计约 $\frac23n^3$ 次浮点运算，即 $\mathcal{O}(n^3)$：$n$ 翻倍时工作量约为 8 倍。

消元能否进行取决于主元 $a_{kk}^{(k)}$ 是否非零，结果是否可信还取决于它是否足够大。

!!! abstract "定理 1.1（主元非零的判定）"
    设 $A\in\mathbb{R}^{n\times n}$，$A_k$ 为其 $k$ 阶顺序主子阵。若 $\det A_k\neq0$（$k=1,\dots,n-1$），则不换行的 Gauss 消去可进行到底，且 $U$ 的对角元满足

    $$u_{kk}=\frac{\det A_k}{\det A_{k-1}}\qquad(\det A_0:=1).$$

    因此严格对角占优（$|a_{ii}|>\sum_{j\neq i}|a_{ij}|$）或对称正定的矩阵无需选主元。

??? note "证明"
    **要证**：若 $\det A_k\neq0$（$k=1,\dots,n-1$），则不换行消去可进行到底且 $u_{kk}=\det A_k/\det A_{k-1}$；严格对角占优或对称正定矩阵满足该条件。

    每步初等行变换 $R_i\leftarrow R_i-m_{ik}R_k$（$R_i$ 为第 $i$ 行）不改变行列式，故 $\det A_k=\det U_k=\prod_{i=1}^{k}u_{ii}$（$U_k$ 为 $U$ 的 $k$ 阶顺序主子阵），两式相除即得 $u_{kk}$ 的公式；$\det A_k\neq0$ 保证 $u_{kk}\neq0$，消元可行。

    若 $A$ 严格对角占优，则其每个顺序主子阵 $A_k$ 仍严格对角占优。若 $A_k$ 奇异，取非零 $\boldsymbol y$ 使 $A_k\boldsymbol y=\boldsymbol 0$，令 $|y_s|=\max_i|y_i|$，则

    $$|a_{ss}||y_s|=\Big|\sum_{j\neq s}a_{sj}y_j\Big|\le\sum_{j\neq s}|a_{sj}||y_s|<|a_{ss}||y_s|,$$

    矛盾，故 $\det A_k\neq0$。对称正定时 $A_k$ 正定，由 Sylvester 判据 $\det A_k>0$。$\square$

主元策略处理“主元非零却很小”的情形：小主元使乘子 $m_{ik}$ 很大，舍入误差被同步放大。**列主元**（partial pivoting）在第 $k$ 列剩余元素中选绝对值最大者换到对角位置，只需 $\mathcal{O}(n^2)$ 次比较并保证 $|m_{ik}|\le1$；**全主元**（complete pivoting）在剩余子阵中选最大元，更稳但比较代价 $\mathcal{O}(n^3)$；**行尺度主元**先按行范数归一化，适合各行量纲差异大的问题。实际计算中最常用列主元。

换行只改变方程的顺序，不改变解向量；列主元所需的 $\mathcal{O}(n^2)$ 次比较相对于消元的 $\mathcal{O}(n^3)$ 可忽略。

!!! example "例 1.1（小主元的灾难）"
    在 3 位有效数字算术下，分别用不选主元与列主元解

    $$10^{-4}x_1+x_2=1,\qquad x_1+x_2=2.$$

??? note "解答"
    **解**：精确解为 $x_1=\frac{1}{1-10^{-4}}\approx1.0001$、$x_2\approx0.99990$。

    不选主元：$m_{21}=10^{4}$，更新得 $a_{22}=1-10^{4}=-9999\approx-1.00\times10^{4}$，$b_2=2-10^{4}\approx-1.00\times10^{4}$。回代得 $x_2=1.00$，再代回 $x_1=(1-1.00)/10^{-4}=0$，相对误差约 $100\%$。

    列主元：交换两行后 $m_{21}=10^{-4}$，$a_{22}=1-10^{-4}\approx1.00$，$b_2=1-2\times10^{-4}\approx1.00$，回代得 $x_2=1.00$、$x_1=1.00$，与真值相符到 3 位。

    根因是乘子 $10^{4}$ 放大了第一步的舍入误差；选主元把乘子限制在 $|m_{ik}|\le1$，消去过程稳定。

## 2. LU 分解与 Cholesky 分解

消元只作用于 $A$、与右端无关，故可把消元的乘法部分写成 $A=LU$：同一系数矩阵、多个右端时只需分解一次，每个右端再花 $\mathcal{O}(n^2)$，分解本身为 $\mathcal{O}(n^3)$。

!!! abstract "定理 2.1（LU 分解的存在唯一性）"
    设 $A\in\mathbb{R}^{n\times n}$ 的各阶顺序主子式 $\det A_k\neq0$（$k=1,\dots,n-1$）。则存在唯一的单位下三角阵 $L$（对角元全为 $1$）与上三角阵 $U$，使 $A=LU$；对任意非奇异 $A$，存在置换阵 $P$ 使 $PA=LU$。

??? note "证明"
    **要证**：存在单位下三角阵 $L$ 与上三角阵 $U$ 使 $A=LU$ 且分解唯一；非奇异 $A$ 经行交换后可作此分解。

    由定理 1.1，不换行消去可进行到底。第 $k$ 步消元相当于左乘单位下三角阵 $L_k$（其第 $k$ 列对角元下方为 $-m_{ik}$），故

    $$L_{n-1}\cdots L_1A=U,\qquad A=L_1^{-1}\cdots L_{n-1}^{-1}U.$$

    单位下三角阵的逆与乘积仍是单位下三角阵，取 $L=L_1^{-1}\cdots L_{n-1}^{-1}$ 即得存在性。若 $L_1U_1=L_2U_2$，则 $L_2^{-1}L_1=U_2U_1^{-1}$ 既是单位下三角阵又是上三角阵，只能为单位阵，故 $L_1=L_2$、$U_1=U_2$。

    带行交换时，第 $k$ 步在第 $k$ 列剩余元素中取绝对值最大者为主元；$A$ 非奇异保证该主元非零，否则该步剩余子阵的第一列全为零、子阵奇异，从而 $A$ 奇异。把各步换行合记为 $P$，即得 $PA=LU$。$\square$

求出 $L$、$U$ 后，解 $A\boldsymbol x=\boldsymbol b$ 化为前代 $L\boldsymbol y=\boldsymbol b$ 与回代 $U\boldsymbol x=\boldsymbol y$，各需 $\mathcal{O}(n^2)$。

!!! abstract "定理 2.2（Cholesky 分解）"
    设 $A$ 对称正定，则存在唯一的下三角阵 $L$（对角元全为正）使 $A=LL^{T}$，其元素由

    $$l_{jj}=\Big(a_{jj}-\sum_{k=1}^{j-1}l_{jk}^{2}\Big)^{1/2},\qquad l_{ij}=\frac{1}{l_{jj}}\Big(a_{ij}-\sum_{k=1}^{j-1}l_{ik}l_{jk}\Big)\quad(i>j)$$

    逐列算出。运算量约 $\frac13n^3$，约为 LU 的一半，且无需选主元。

??? note "证明"
    **要证**：存在唯一的对角元全正的下三角阵 $L$ 使 $A=LL^T$，其元素由上述两式逐列给出。

    比较 $a_{ij}=\sum_{k=1}^{\min(i,j)}l_{ik}l_{jk}$：$i=j$ 时和式除 $l_{jj}^2$ 外均已知，$i>j$ 时除 $l_{ij}l_{jj}$ 外均已知，故可按列确定 $L$。

    根号内恒正：正定矩阵的顺序主子式 $\det A_k>0$，而逐列比较给出 $\det A_k=\prod_{i=1}^{k}l_{ii}^2$，故 $l_{kk}^2=\det A_k/\det A_{k-1}>0$；每个 $l_{kk}$ 取正根即唯一。$\square$

Cholesky 分解广泛用于统计、有限元与最优化；$A=LL^T$ 同时给出正定性判据：若递推中出现 $l_{jj}^2\le0$，则 $A$ 不正定。

## 3. 三对角方程组的追赶法

差分方程离散化常得到**三对角方程组**（tridiagonal system）：仅主对角线及上下相邻对角线非零。此时不必承受完整消元的 $\mathcal{O}(n^3)$ 代价，**追赶法**（Thomas algorithm）逐行消元再回代，总运算量 $\mathcal{O}(n)$。

设第 $i$ 个方程为 $a_ix_{i-1}+b_ix_i+c_ix_{i+1}=d_i$（端点取 $a_1=c_n=0$）。令 $c'_1=c_1/b_1$、$d'_1=d_1/b_1$，对 $i=2,\dots,n$ 正推：

$$c'_i=\frac{c_i}{b_i-a_ic'_{i-1}},\qquad d'_i=\frac{d_i-a_id'_{i-1}}{b_i-a_ic'_{i-1}},$$

再回代 $x_n=d'_n$、$x_i=d'_i-c'_ix_{i+1}$（$i=n-1,\dots,1$）。每步只有一次除法与数次乘法，总计约 $8n$ 次浮点运算。

!!! abstract "定理 3.1（追赶法的稳定性）"
    若三对角阵严格对角占优，即 $|b_i|>|a_i|+|c_i|$（端点相应取 $|b_1|>|c_1|$、$|b_n|>|a_n|$），则追赶法可进行且所有 $|c'_i|<1$，无需选主元。

??? note "证明"
    **要证**：对每个 $i$ 有 $b_i-a_ic'_{i-1}\neq0$ 且 $|c'_i|<1$，故追赶法可进行且无需选主元。

    对 $i$ 归纳。$i=1$ 时 $|c'_1|=|c_1|/|b_1|<1$。设 $|c'_{i-1}|<1$，由对角占优与三角不等式，

    $$|b_i-a_ic'_{i-1}|\ge|b_i|-|a_i||c'_{i-1}|>|b_i|-|a_i|>|c_i|>0,$$

    故分母非零且

    $$|c'_i|=\frac{|c_i|}{|b_i-a_ic'_{i-1}|}<1.$$

    因此正推与回代均可进行，无需选主元。$\square$

!!! example "例 3.1（追赶法求解四阶三对角系统）"
    用追赶法解

    $$\begin{pmatrix}2&-1&0&0\\-1&2&-1&0\\0&-1&2&-1\\0&0&-1&2\end{pmatrix}\begin{pmatrix}x_1\\x_2\\x_3\\x_4\end{pmatrix}=\begin{pmatrix}1\\0\\0\\1\end{pmatrix}.$$

??? note "解答"
    **解**：正推：$c'_1=-\frac12=-0.5$，$d'_1=\frac12=0.5$；随后按分母 $b_i-a_ic'_{i-1}$（$i=2$ 时为 $2-0.5=1.5$）递推

    $$c'_2=\frac{-1}{1.5}=-\frac23,\qquad d'_2=\frac{0-(-1)(0.5)}{1.5}=\frac13,$$

    同理 $c'_3=-\frac{1}{2-\frac23}=-\frac34$、$d'_3=\frac{\frac13}{4/3}=\frac14$，$d'_4=\frac{1+\frac14}{2-\frac34}=1$。

    回代：$x_4=1$，$x_3=\frac14+\frac34\cdot1=1$，$x_2=\frac13+\frac23\cdot1=1$，$x_1=0.5+0.5\cdot1=1$。得 $\boldsymbol x=(1,1,1,1)^{T}$。

## 4. 舍入误差与迭代改进

直接法在浮点算术下得到的 $\hat{\boldsymbol x}$ 并不精确满足 $A\boldsymbol x=\boldsymbol b$。**残差**（residual）$\boldsymbol r=\boldsymbol b-A\hat{\boldsymbol x}$ 衡量方程被满足的程度，**误差** $\boldsymbol e=\boldsymbol x-\hat{\boldsymbol x}$ 衡量到真值的距离；二者之间隔着条件数 $\kappa(A)=\|A\|\,\|A^{-1}\|$（$\|\cdot\|$ 为所选矩阵范数）。带主元的 Gauss 消去（增长因子可控时）是**向后稳定**的：$\hat{\boldsymbol x}$ 是某个微小扰动方程组 $(A+\Delta A)\hat{\boldsymbol x}=\boldsymbol b$（$\Delta A$ 为微小扰动矩阵）的精确解；但**向后稳定不等于向前误差小**，病态矩阵会把 $\Delta A$ 的影响放大 $\kappa(A)$ 倍。

这里增长因子指消元过程中出现元素的最大绝对值与 $A$ 的元素最大绝对值之比；列主元通常使它较小，但最坏情形仍可指数增长。

!!! abstract "定理 4.1（误差与残差的界）"
    设 $A$ 非奇异、$\boldsymbol b\neq\boldsymbol 0$，$\hat{\boldsymbol x}$ 是 $A\boldsymbol x=\boldsymbol b$ 的近似解，$\boldsymbol r=\boldsymbol b-A\hat{\boldsymbol x}\neq\boldsymbol 0$。则

    $$\frac{\|\boldsymbol x-\hat{\boldsymbol x}\|}{\|\boldsymbol x\|}\le\kappa(A)\frac{\|\boldsymbol r\|}{\|\boldsymbol b\|},$$

    其中 $\kappa(A)=\|A\|\,\|A^{-1}\|$ 为 $A$ 的条件数。

??? note "证明"
    **要证**：$\dfrac{\|\boldsymbol x-\hat{\boldsymbol x}\|}{\|\boldsymbol x\|}\le\kappa(A)\dfrac{\|\boldsymbol r\|}{\|\boldsymbol b\|}$，其中 $\kappa(A)=\|A\|\,\|A^{-1}\|$。

    由 $A(\boldsymbol x-\hat{\boldsymbol x})=\boldsymbol b-A\hat{\boldsymbol x}=\boldsymbol r$ 得 $\boldsymbol x-\hat{\boldsymbol x}=A^{-1}\boldsymbol r$，取范数得 $\|\boldsymbol x-\hat{\boldsymbol x}\|\le\|A^{-1}\|\,\|\boldsymbol r\|$。

    又 $\|\boldsymbol b\|=\|A\boldsymbol x\|\le\|A\|\,\|\boldsymbol x\|$，即 $\|A\|/\|\boldsymbol b\|\ge1/\|\boldsymbol x\|$。两式相乘即得

    $$\frac{\|\boldsymbol x-\hat{\boldsymbol x}\|}{\|\boldsymbol x\|}\le\kappa(A)\frac{\|\boldsymbol r\|}{\|\boldsymbol b\|}.\qquad\square$$

这个界说明：**残差小不推出误差小**，放大倍数正是 $\kappa(A)$；对 $\kappa=10^{10}$ 的病态矩阵，相对残差 $10^{-12}$ 仍可能对应 $1\%$ 的相对误差。

**迭代改进**（iterative refinement）利用“残差比误差算得准”，步骤如下：

1. 由已有 LU 分解求得 $\hat{\boldsymbol x}$，用双倍精度计算残差 $\boldsymbol r=\boldsymbol b-A\hat{\boldsymbol x}$（否则残差本身被舍入污染）；
2. 解 $A\boldsymbol\delta=\boldsymbol r$ 得修正量 $\boldsymbol\delta$；
3. 更新 $\hat{\boldsymbol x}\leftarrow\hat{\boldsymbol x}+\boldsymbol\delta$，必要时重复。

一步改进可把误差从 $\kappa(A)u$ 量级降到 $\kappa(A)^2u^2$ 量级（$u$ 为单位舍入误差）；只要 $\kappa(A)u<1$ 迭代就收敛。它不能治好病态问题，只能把稳定算法的剩余误差再压低一档。

## 5. 稀疏矩阵与存储

工程问题的 $A$ 常极大而稀疏：$n=10^{6}$ 时稠密存储需约 $8\times10^{12}$ 字节，而每行只有几个非零元时只需 $\mathcal{O}(n)$ 存储。

!!! abstract "定义 5.1（稀疏矩阵与带宽）"
    若非零元个数 $N_z=\mathcal{O}(n)$ 远小于 $n^{2}$，称 $A$ 为**稀疏矩阵**（sparse matrix）。若 $a_{ij}=0$ 当 $|i-j|>p$，称 $A$ 具有**带宽**（bandwidth）$p$；$p=1$ 即三对角。**压缩稀疏行**（CSR）格式用数值数组 val、列号数组 col_idx 与行起始数组 row_ptr 存储，存储量为 $2N_z+n+1$。

带宽为 $p$ 的矩阵只需约 $(2p+1)n$ 个存储单元，消元也可限制在带宽内，运算量为 $\mathcal{O}(np^2)$。

对稀疏矩阵，直接法的新问题是**填充**（fill-in）：消去一个非零元会产生原本为零的新非零元，破坏稀疏性。考察箭头矩阵

$$A=\begin{pmatrix}1&1&1&1\\1&1&0&0\\1&0&1&0\\1&0&0&1\end{pmatrix},$$

用 $(1,1)$ 作主元消去第一列时乘子全为 $1$，右下 $3\times3$ 块由单位阵变为

$$A^{(2)}=\begin{pmatrix}0&-1&-1\\-1&0&-1\\-1&-1&0\end{pmatrix},$$

非零元由 3 个增至 6 个。按**最小度排序**（minimum degree ordering）先消去非零元最少的列，或对二维网格用**嵌套剖分**（nested dissection），可显著抑制填充；超大规模问题若填充使存储与时间不可接受，应改用[古典迭代法](../numerical-linear-algebra/classical-iteration.md)或[Krylov 子空间方法与共轭梯度法](../numerical-linear-algebra/krylov-cg.md)。

## 例题

!!! example "例 6.1（病态系统的迭代改进）"
    对 $H_3=\begin{pmatrix}1&\frac12&\frac13\\ \frac12&\frac13&\frac14\\ \frac13&\frac14&\frac15\end{pmatrix}$（$\kappa(H_3)\approx748$，$\infty$-范数下），记 $\boldsymbol 1=(1,1,1)^T$、$\boldsymbol b=H_3\boldsymbol 1$，在 6 位有效数字下求解，再做一次迭代改进。

??? note "解答"
    **解**：6 位算术的 Gauss 消去给出

    $$\hat{\boldsymbol x}=(1.000020,\ 0.999867,\ 1.000130)^{T},$$

    相对误差约 $1.3\times10^{-4}$，而残差 $\|\boldsymbol r\|_\infty\approx3.2\times10^{-6}$——残差比误差小两个数量级，正是 $\kappa(A)\approx748$ 的放大效应。

    用双精度计算残差 $\boldsymbol r=\boldsymbol b-H_3\hat{\boldsymbol x}$，再解 $H_3\boldsymbol\delta=\boldsymbol r$ 得

    $$\boldsymbol\delta=(-2.0\times10^{-5},\ 1.33\times10^{-4},\ -1.30\times10^{-4})^{T},$$

    更新后 $\hat{\boldsymbol x}=(1.000000,1.000000,1.000000)^{T}$，6 位全部正确：一次改进即把误差压到舍入水平。

## 习题

1. 用列主元 Gauss 消去解 $\begin{cases}2x_1+x_2-x_3=8\\ -3x_1-x_2+2x_3=-11\\ -2x_1+x_2+2x_3=-3\end{cases}$，写出每步乘子。
2. 证明严格对角占优矩阵非奇异，并说明这类矩阵作 Gauss 消去时为何无需选主元。
3. 把三对角系统 $a_ix_{i-1}+b_ix_i+c_ix_{i+1}=d_i$ 的追赶法写成矩阵形式，说明它等价于不带换行的 LU 分解，并给出 $L$、$U$ 的元素。

??? note "习题答案"
    **1.** 首列 $|a_{i1}|$ 最大为 $3$（第 2 行），交换第 1、2 行。于是 $m_{21}=\frac{2}{-3}=-\frac23$、$m_{31}=\frac{-2}{-3}=\frac23$；消去第一列后第二列剩下 $\frac13$（第 2 行）与 $\frac53$（第 3 行），再交换第 2、3 行，第二主元为 $\frac53$、$m_{32}=\frac{1/3}{5/3}=\frac15$。回代得 $\boldsymbol x=(2,3,-1)^{T}$，代回三式均成立。

    **2.** 设 $A\boldsymbol x=\boldsymbol 0$、$\boldsymbol x\neq\boldsymbol 0$，取 $|x_s|=\max_i|x_i|$，则 $|a_{ss}||x_s|=\big|\sum_{j\neq s}a_{sj}x_j\big|\le\sum_{j\neq s}|a_{sj}||x_s|<|a_{ss}||x_s|$，矛盾，故 $A$ 非奇异。严格对角占优的每个顺序主子阵仍严格对角占优且非奇异，故 $\det A_k\neq0$，由定理 1.1 无需选主元。

    **3.** 令 $L$ 为单位下三角阵，仅 $l_{i,i-1}=a_i/u_{i-1,i-1}$（$i=2,\dots,n$）非零；$U$ 为上三角阵，$u_{11}=b_1$、$u_{i,i+1}=c_i$、$u_{ii}=b_i-a_ic'_{i-1}$。比较 $LU$ 与原三对角矩阵的元素即得，正推公式正是 $u_{ii}$ 与 $c'_i=u_{i,i+1}/u_{ii}$ 的递推。

## 相关页面

- 先修：[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)
- 后续：[插值法](interpolation.md)
- 对照：[非线性方程求根](nonlinear-equations.md)、[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)、[正交变换与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)
