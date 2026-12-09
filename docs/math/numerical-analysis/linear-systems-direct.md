# 线性方程组直接解法

解 $A\boldsymbol x=\boldsymbol b$ 的直接法在有限步算术内给出精确解（不计舍入）。本页以 Gauss 消去为主线，说明主元策略为何必需，再把它组织成 LU 与 Cholesky 分解，给出三对角系统的 $O(n)$ 追赶法，最后讨论舍入误差、迭代改进与稀疏存储——这四点决定了一个直接解法能否在真实问题上可用。

!!! tip "前置与后续"
    前置：线性代数（行列式、正定性、分块矩阵）与 [误差分析与计算机算术](error-arithmetic.md)（舍入、相对误差）。后续：[非线性方程求根](nonlinear-equations.md)（Newton 法每步解一个线性方程组）、[插值法](interpolation.md)（三次样条的弯矩方程是三对角系统）、[常微分方程数值解](ode.md)（隐式方法每步解线性方程组）。更系统的理论见 [高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md) 与 [向量范数与矩阵范数](../numerical-linear-algebra/norms.md)。
    
## 1. Gauss 消去与主元策略

Gauss 消去分两阶段：**消元**用第 $k$ 行消去第 $k$ 列下方元素，把 $A$ 化为上三角 $U$；**回代**从最后一个方程倒推。消元第 $k$ 步的乘子与更新为

$$m_{ik}=\frac{a_{ik}^{(k)}}{a_{kk}^{(k)}},\qquad a_{ij}^{(k+1)}=a_{ij}^{(k)}-m_{ik}a_{kj}^{(k)},\quad b_i^{(k+1)}=b_i^{(k)}-m_{ik}b_k^{(k)}.$$

消元阶段约需 $\sum_{k=1}^{n-1}(n-k)^{2}\approx\frac{n^{3}}{3}$ 次乘法，回代约需 $\frac{n^{2}}{2}$ 次，合计约 $\frac23n^{3}$ 次浮点运算。这个 $\mathcal{O}(n^{3})$ 的量级是直接法的本质代价：$n$ 翻倍，工作量变为 8 倍。

消元能否进行取决于主元 $a_{kk}^{(k)}$ 是否非零，而主元能否信赖取决于它是否足够大。

!!! abstract "定理 1.1（主元非零的判定）"
    设 $A\in\mathbb{R}^{n\times n}$，$A_k$ 表示其 $k$ 阶顺序主子阵。若 $\det A_k\neq0$（$k=1,\dots,n-1$），则不换行的 Gauss 消去可进行到底，且消元后 $U$ 的对角元满足
    
    $$u_{kk}=\frac{\det A_k}{\det A_{k-1}}\qquad(\det A_0:=1).$$
    
    特别地，若 $A$ 严格对角占优（$|a_{ii}|>\sum_{j\neq i}|a_{ij}|$）或对称正定，则无需选主元。
    
??? note "证明"
    **要证**：若 $\det A_k\neq0$（$k=1,\dots,n-1$），则不换行的消去可进行到底，且 $u_{kk}=\det A_k/\det A_{k-1}$；并且严格对角占优或对称正定蕴含各 $\det A_k\neq0$，从而无需选主元。
    
    消元的每一步都是行变换 $R_i\leftarrow R_i-m_{ik}R_k$（$i>k$），这种变换不改变任何行列式的值。故消元结束后对每个 $k$ 仍有 $\det A_k=\det U_k$，而 $U_k$ 是上三角阵，其行列式等于对角元之积：
    
    $$\det A_k=\prod_{i=1}^{k}u_{ii}.$$
    
    两式相除即得 $u_{kk}=\det A_k/\det A_{k-1}$。若所有 $\det A_k\neq0$，则所有 $u_{kk}\neq0$，消元可行。
    
    再证对角占优蕴含顺序主子式非零。若某个 $A_k$ 奇异，存在 $\boldsymbol y\neq\boldsymbol 0$ 使 $A_k\boldsymbol y=\boldsymbol 0$。取 $|y_s|=\max_i|y_i|>0$，比较第 $s$ 个方程：
    
    $$|a_{ss}||y_s|=\Big|\sum_{j\neq s}a_{sj}y_j\Big|\le\sum_{j\neq s}|a_{sj}||y_s|<|a_{ss}||y_s|,$$
    
    矛盾。故 $\det A_k\neq0$，结论成立。$\square$
    
主元策略解决的是“主元虽非零却很小”的情形：小主元使乘子 $m_{ik}$ 很大，舍入误差被同步放大。**列主元**（partial pivoting）在第 $k$ 列中挑选绝对值最大的元素换到对角位置，只需 $O(n^{2})$ 次比较，代价极小却几乎总能避免灾难；**全主元**（complete pivoting）在剩余子阵中找最大元，更稳但比较代价 $O(n^{3})$；**行尺度主元**先按行范数归一化再选主元，适合各行量纲差异很大的问题。

!!! example "例 1.1（小主元的灾难）"
    在 3 位有效数字算术下，用不选主元与列主元两种方式解
    
    $$10^{-4}x_1+x_2=1,\qquad x_1+x_2=2.$$
    
??? note "解答"
    精确解为 $x_1=\frac{1}{1-10^{-4}}\approx1.0001$、$x_2\approx0.99990$。
    
    不选主元：$m_{21}=1/10^{-4}=10^{4}$，更新得 $a_{22}=1-10^{4}=-9999\to-1.00\times10^{4}$，$b_2=2-10^{4}\to-1.00\times10^{4}$。回代 $x_2=1.00$，再代回得 $x_1=(1-1.00)/10^{-4}=0$，相对误差 $100\%$。
    
    选主元：交换两行后 $m_{21}=10^{-4}$，$a_{22}=1-10^{-4}\to1.00$，$b_2=1-2\times10^{-4}\to1.00$，回代得 $x_2=1.00$、$x_1=1.00$，与真值相符到 3 位。
    
    根因是乘子 $10^{4}$ 把第一步的舍入误差放大了 $10^{4}$ 倍。选主元把乘子限制在 $|m_{ik}|\le1$，从而消去过程稳定。$\square$
    
## 2. LU 分解与 Cholesky 分解

消元只作用于 $A$、与右端 $\boldsymbol b$ 无关，因此可以把消元的“乘法部分”提取出来：$A=LU$。这样同一系数矩阵、多个右端时只需分解一次，之后每次求解只花 $\mathcal{O}(n^{2})$。若需解 $m$ 个右端，分解一次的总代价为 $\frac23n^{3}+2mn^{2}$，而每次重新消元需 $\frac23mn^{3}$；当 $m\gg n$ 时前者约便宜 $n$ 倍，这就是实际程序总把分解与求解分离的原因。

!!! abstract "定理 2.1（LU 分解的存在唯一性）"
    设 $A\in\mathbb{R}^{n\times n}$ 的各阶顺序主子式 $\det A_k\neq0$（$k=1,\dots,n-1$）。则存在唯一的单位下三角阵 $L$（对角元全为 $1$）与上三角阵 $U$，使 $A=LU$。对任意非奇异 $A$，存在置换阵 $P$ 使 $PA=LU$。
    
??? note "证明"
    **要证**：存在单位下三角阵 $L$ 与上三角阵 $U$ 使 $A=LU$，且这样的 $(L,U)$ 唯一。
    
    由定理 1.1，不换行的消去可进行到底。第 $k$ 步消元是左乘单位下三角阵 $L_k$（其第 $k$ 列对角元下方为 $-m_{ik}$），故
    
    $$L_{n-1}L_{n-2}\cdots L_{1}A=U,$$
    
    即 $A=L_1^{-1}L_2^{-1}\cdots L_{n-1}^{-1}U$。单位下三角阵之逆仍为单位下三角阵，且两个单位下三角阵之积仍为单位下三角阵，故 $L=L_1^{-1}\cdots L_{n-1}^{-1}$ 是单位下三角阵，存在性得证。
    
    唯一性：设 $L_1U_1=L_2U_2$ 且 $L_i$ 单位下三角、$U_i$ 上三角。则 $L_2^{-1}L_1=U_2U_1^{-1}$：左端是单位下三角阵，右端是上三角阵且对角元为 $1$，同时成立只能是单位阵，故 $L_1=L_2$、$U_1=U_2$。
    
    带行交换的情形：按第 1 节的列主元策略，每步把第 $k$ 列中绝对值最大者换到对角位置；$A$ 非奇异保证该主元非零（否则消元 $k-1$ 步后第 $k$ 列在对角线下方全为零，第 $k$ 行到第 $n$ 行全为零，与 $A$ 非奇异矛盾）。消元过程与上述相同，把各步换行合记为置换阵 $P$，即得 $PA=LU$。$\square$
    
!!! abstract "定理 2.2（Cholesky 分解）"
    设 $A$ 对称正定，则存在唯一的下三角阵 $L$（对角元全为正）使 $A=LL^{T}$，其元素由
    
    $$l_{jj}=\Big(a_{jj}-\sum_{k=1}^{j-1}l_{jk}^{2}\Big)^{1/2},\qquad l_{ij}=\frac{1}{l_{jj}}\Big(a_{ij}-\sum_{k=1}^{j-1}l_{ik}l_{jk}\Big)\ (i>j)$$
    
    逐列算出。运算量约 $\frac13n^{3}$，是 LU 的一半，且无需选主元。
    
??? note "证明"
    **要证**：存在唯一的对角元全正的下三角阵 $L$ 使 $A=LL^{T}$，且其元素恰由命题中两个递推式逐列给出。
    
    比较 $A=LL^{T}$ 两端的元素，$a_{ij}=\sum_{k=1}^{\min(i,j)}l_{ik}l_{jk}$。当 $i=j$ 时，
    
    $$a_{jj}=l_{j1}^{2}+\cdots+l_{j,j-1}^{2}+l_{jj}^{2},$$
    
    解出 $l_{jj}$；当 $i>j$ 时，和式中除 $l_{ij}l_{jj}$ 外都已知，解出 $l_{ij}$。这给出按列递推的算法。
    
    关键是根号内恒正：由定理 1.1 的结论 $\det A_k=\prod_{i\le k}l_{ii}^{2}$，正定性给出 $\det A_k>0$，故 $l_{kk}^{2}=\det A_k/\det A_{k-1}>0$，$l_{kk}$ 是正实数，分解存在；唯一性来自每步都只能取正根。$\square$
    
Cholesky 分解在统计、有限元与最优化中出现频率极高。$A=LL^{T}$ 还给出了正定性的数值判据：若递推中出现 $l_{jj}^{2}\le0$，说明矩阵不是正定的。

## 3. 三对角方程组的追赶法

差分方程离散化后常得到**三对角方程组**（tridiagonal system）：只有主对角线与上下相邻对角线非零。此时不必做 $\mathcal{O}(n^{3})$ 的完整消去，**追赶法**（Thomas algorithm）把第 $i$ 个方程用第 $i-1$ 个消去一个未知量，正推一次、回代一次，总运算量 $\mathcal{O}(n)$。

设第 $i$ 个方程为 $a_ix_{i-1}+b_ix_i+c_ix_{i+1}=d_i$（端点项按 $a_1=c_n=0$ 处理）。正推阶段消去 $x_{i-1}$：

$$c'_i=\frac{c_i}{b_i-a_ic'_{i-1}},\qquad d'_i=\frac{d_i-a_id'_{i-1}}{b_i-a_ic'_{i-1}}\qquad(i=2,\dots,n),$$

回代阶段 $x_n=d'_n$，$x_i=d'_i-c'_ix_{i+1}$（$i=n-1,\dots,1$）。共约 $8n$ 次浮点运算。

!!! abstract "定理 3.1（追赶法的稳定性）"
    若三对角矩阵严格对角占优，即 $|b_i|>|a_i|+|c_i|$（端点处相应取 $|b_1|>|c_1|$、$|b_n|>|a_n|$），则追赶法可进行，且所有 $|c'_i|<1$，误差不被放大，无需选主元。
    
??? note "证明"
    **要证**：对每个 $i$ 有 $b_i-a_ic'_{i-1}\neq0$ 且 $|c'_i|<1$，故追赶法可进行、正推与回代都不放大误差。
    
    对 $i$ 归纳证明 $|c'_i|<1$ 且 $b_i-a_ic'_{i-1}\neq0$。$i=1$ 时 $|c'_1|=|c_1|/|b_1|<1$。
    
    设 $|c'_{i-1}|<1$。由对角占优与三角不等式，
    
    $$|b_i-a_ic'_{i-1}|\ge|b_i|-|a_i||c'_{i-1}|>|b_i|-|a_i|>|c_i|>0,$$
    
    故分母非零且
    
    $$|c'_i|=\frac{|c_i|}{|b_i-a_ic'_{i-1}|}<1.$$
    
    又分母绝对值有正下界 $|b_i|-|a_i|$，正推中 $d'_i$ 的误差至多按几何级数累积，$|c'_i|<1$ 保证回代不放大误差。$\square$
    
!!! example "例 3.1（追赶法求解四阶三对角系统）"
    用追赶法解
    
    $$\begin{pmatrix}2&-1&0&0\\-1&2&-1&0\\0&-1&2&-1\\0&0&-1&2\end{pmatrix}\begin{pmatrix}x_1\\x_2\\x_3\\x_4\end{pmatrix}=\begin{pmatrix}1\\0\\0\\1\end{pmatrix}.$$
    
??? note "解答"
    正推：$c'_1=-\frac12=-0.5$，$d'_1=\frac12=0.5$；随后每个 $b_i-a_ic'_{i-1}=2-0.5=1.5$ 起递推
    
    $$c'_2=\frac{-1}{1.5}=-\frac23,\qquad d'_2=\frac{0-(-1)(0.5)}{1.5}=\frac13,$$
    
    同理 $c'_3=-\frac{1}{2-\frac23}=-\frac34$、$d'_3=\frac{\frac13}{4/3}=\frac14$，$d'_4=\frac{1+\frac14}{2-\frac34}=1$。
    
    回代：$x_4=1$，$x_3=\frac14+\frac34\cdot1=1$，$x_2=\frac13+\frac23\cdot1=1$，$x_1=0.5+0.5\cdot1=1$。得 $\boldsymbol x=(1,1,1,1)^{T}$，正是该 1 维 Poisson 离散系统的已知解。$\square$
    
## 4. 舍入误差与迭代改进

直接法在浮点算术下求得的 $\hat{\boldsymbol x}$ 并不精确满足 $A\boldsymbol x=\boldsymbol b$。两种误差必须分开看：**残差**（residual）$\boldsymbol r=\boldsymbol b-A\hat{\boldsymbol x}$ 是“方程被满足的程度”，**误差** $\boldsymbol e=\boldsymbol x-\hat{\boldsymbol x}$ 是“离真值多远”。残差小不蕴含误差小，二者之间隔着一个条件数。

!!! abstract "定理 4.1（误差与残差的界）"
    设 $A$ 非奇异，$\hat{\boldsymbol x}$ 是 $A\boldsymbol x=\boldsymbol b$ 的近似解，$\boldsymbol r=\boldsymbol b-A\hat{\boldsymbol x}\neq\boldsymbol 0$。则
    
    $$\frac{\|\boldsymbol x-\hat{\boldsymbol x}\|}{\|\boldsymbol x\|}\le\kappa(A)\frac{\|\boldsymbol r\|}{\|\boldsymbol b\|},$$
    
    其中 $\kappa(A)=\|A\|\|A^{-1}\|$ 为 $A$ 的条件数。
    
??? note "证明"
    **要证**：$\dfrac{\|\boldsymbol x-\hat{\boldsymbol x}\|}{\|\boldsymbol x\|}\le\kappa(A)\dfrac{\|\boldsymbol r\|}{\|\boldsymbol b\|}$，其中 $\kappa(A)=\|A\|\,\|A^{-1}\|$。
    
    由 $A(\boldsymbol x-\hat{\boldsymbol x})=\boldsymbol b-A\hat{\boldsymbol x}=\boldsymbol r$ 得 $\boldsymbol x-\hat{\boldsymbol x}=A^{-1}\boldsymbol r$，取范数
    
    $$\|\boldsymbol x-\hat{\boldsymbol x}\|\le\|A^{-1}\|\,\|\boldsymbol r\|.$$
    
    另一方面 $\|\boldsymbol b\|=\|A\boldsymbol x\|\le\|A\|\,\|\boldsymbol x\|$，即 $\frac{1}{\|\boldsymbol x\|}\le\frac{\|A\|}{\|\boldsymbol b\|}$。两式相乘：
    
    $$\frac{\|\boldsymbol x-\hat{\boldsymbol x}\|}{\|\boldsymbol x\|}\le\|A^{-1}\|\,\|\boldsymbol r\|\cdot\frac{\|A\|}{\|\boldsymbol b\|}=\kappa(A)\frac{\|\boldsymbol r\|}{\|\boldsymbol b\|}.\qquad\square$$
    
这个界说明：条件数 $\kappa(A)$ 是“残差小但误差大”的放大倍数。对 $\kappa=10^{10}$ 的病态矩阵，残差 $10^{-12}$ 仍可能对应 $1\%$ 的误差。

**迭代改进**（iterative refinement）利用这一观察：既然残差可以算得比误差准，就把它当作新的右端再解一次。步骤为

1. 由已有 LU 分解求得 $\hat{\boldsymbol x}$，计算残差 $\boldsymbol r=\boldsymbol b-A\hat{\boldsymbol x}$（用双倍精度累加，否则残差本身被舍入污染）；
2. 解 $A\boldsymbol\delta=\boldsymbol r$ 得修正量 $\boldsymbol\delta$；
3. 更新 $\hat{\boldsymbol x}\leftarrow\hat{\boldsymbol x}+\boldsymbol\delta$，必要时重复。

由定理 4.1，一步改进可把误差从 $\kappa(A)u$ 量级压到 $\kappa(A)^{2}u^{2}$ 量级；只要 $\kappa(A)u<1$，迭代就收敛。它不能“治好”病态问题，但能把稳定算法的剩余误差再往下压一档。

## 5. 稀疏矩阵与存储

工程问题的 $A$ 常常极大而极稀疏：$n=10^{6}$ 时稠密存储需要 $8\times10^{12}$ 字节，而每行只有几个非零元的矩阵只需 $\mathcal{O}(n)$。

!!! abstract "定义 5.1（稀疏矩阵与带宽）"
    若非零元个数 $N_z=\mathcal{O}(n)$ 远小于 $n^{2}$，称 $A$ 为**稀疏矩阵**（sparse matrix）。若 $a_{ij}=0$ 当 $|i-j|>p$，称 $A$ 具有**带宽**（bandwidth）$p$；$p=1$ 即三对角。**压缩稀疏行**（CSR）格式用三个数组存储：数值数组 val、列号数组 col_idx、行起始位置数组 row_ptr，存储量为 $2N_z+n$。
    
对稀疏矩阵，直接法面临一个新问题：**填充**（fill-in）。消去一个非零元会产生原本为零的新非零元，稀疏性在消去过程中被破坏。考察箭头矩阵

$$A=\begin{pmatrix}1&1&1&1\\1&1&0&0\\1&0&1&0\\1&0&0&1\end{pmatrix},$$

用 $(1,1)$ 作主元消去第一列时乘子全为 $1$，更新使右下 $3\times3$ 块由单位阵 $E$ 变为

$$A^{(2)}=\begin{pmatrix}0&-1&-1\\-1&0&-1\\-1&-1&0\end{pmatrix},$$

非零元由 3 个增至 6 个，填充率 $100\%$。若改按**最小度排序**（minimum degree ordering）先消去非零元最少的列，或对二维网格问题用**嵌套剖分**（nested dissection），填充可被显著抑制。对超大规模问题，填充可能使直接法的存储与时间不可接受，此时应改用迭代法（见 [古典迭代法](../numerical-linear-algebra/classical-iteration.md) 与 [Krylov 子空间方法与共轭梯度法](../numerical-linear-algebra/krylov-cg.md)）。

## 例题

!!! example "例 6.1（病态系统的迭代改进）"
    对 $H_3=\begin{pmatrix}1&\frac12&\frac13\\ \frac12&\frac13&\frac14\\ \frac13&\frac14&\frac15\end{pmatrix}$（$\kappa_\infty\approx748$），取 $\boldsymbol b=H_3\boldsymbol 1$，在 6 位有效数字下求解，再做一次迭代改进。
    
??? note "解答"
    6 位算术的 Gauss 消去给出
    
    $$\hat{\boldsymbol x}=(1.000020,\ 0.999867,\ 1.000130)^{T},$$
    
    相对误差约 $1.3\times10^{-4}$，而残差 $\|\boldsymbol r\|_\infty\approx3.2\times10^{-6}$——残差比误差小两个数量级，正是 $\kappa(A)\approx748$ 的放大效应。
    
    用双精度计算残差 $\boldsymbol r=\boldsymbol b-H_3\hat{\boldsymbol x}$，再解 $H_3\boldsymbol\delta=\boldsymbol r$ 得
    
    $$\boldsymbol\delta=(-2.0\times10^{-5},\ 1.33\times10^{-4},\ -1.30\times10^{-4})^{T},$$
    
    更新后 $\hat{\boldsymbol x}=(1.000000,1.000000,1.000000)^{T}$，6 位全部正确。一次改进即把误差压到舍入水平。$\square$
    
!!! example "例 6.2（Cholesky 分解）"
    对 $A=\begin{pmatrix}4&-2&2\\-2&5&-1\\2&-1&6\end{pmatrix}$ 作 Cholesky 分解，并判断其正定性。
    
??? note "解答"
    按定理 2.2 逐列计算：$l_{11}=\sqrt4=2$；$l_{21}=-2/2=-1$，$l_{31}=2/2=1$。
    
    第二列：$l_{22}=\sqrt{5-(-1)^{2}}=2$；$l_{32}=\frac{-1-(1)(-1)}{2}=0$。
    
    第三列：$l_{33}=\sqrt{6-1^{2}-0^{2}}=\sqrt5\approx2.2361$。于是
    
    $$L=\begin{pmatrix}2&0&0\\-1&2&0\\1&0&\sqrt5\end{pmatrix},\qquad LL^{T}=\begin{pmatrix}4&-2&2\\-2&5&-1\\2&-1&6\end{pmatrix}.$$
    
    三个主元 $2,2,\sqrt5$ 全为正，与顺序主子式 $4,16,80$ 全正一致，$A$ 正定。$\square$
    
## 习题

1. 用列主元 Gauss 消去解 $\begin{cases}2x_1+x_2-x_3=8\\ -3x_1-x_2+2x_3=-11\\ -2x_1+x_2+2x_3=-3\end{cases}$，写出每步乘子。
2. 证明严格对角占优矩阵非奇异，并举例说明“顺序主子式全非零”只是不选主元消去可行的充分而非必要条件。
3. 设 $A$ 对称正定，证明 $\kappa_2(A)=\lambda_{\max}/\lambda_{\min}$，并说明 $A$ 的条件数等于其 Cholesky 因子 $L$ 的条件数的平方。
4. 把三对角系统 $a_ix_{i-1}+b_ix_i+c_ix_{i+1}=d_i$ 的追赶法写成矩阵形式，说明它等价于不带换行的 LU 分解，并给出 $L$、$U$ 的元素。

??? note "习题答案"
    **1.** 首列 $|a_{i1}|$ 最大为 $3$（第 2 行），交换第 1、2 行。于是 $m_{21}=\frac{2}{-3}=-\frac23$、$m_{31}=\frac{-2}{-3}=\frac23$；消去第一列后第二列剩下 $\frac13$（第 2 行）与 $\frac53$（第 3 行），故再交换第 2、3 行，第二主元为 $\frac53$、$m_{32}=\frac{1/3}{5/3}=\frac15$。回代得 $\boldsymbol x=(2,3,-1)^{T}$，代回三式均成立。
    
    **2.** 非奇异性：设 $A\boldsymbol x=\boldsymbol 0$、$\boldsymbol x\neq\boldsymbol 0$，取 $|x_s|$ 最大得 $|a_{ss}||x_s|\le\sum_{j\neq s}|a_{sj}||x_s|<|a_{ss}||x_s|$，矛盾。反例：$A=\begin{pmatrix}1&1\\1&1\end{pmatrix}$ 的 $\det A_1=1\neq0$ 但 $\det A_2=0$，可见条件不是必要；而 $A=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ 的 $\det A_1=0$，换行后消去却顺利进行。
    
    **3.** 对对称阵 $\|A\|_2=\lambda_{\max}$、$\|A^{-1}\|_2=1/\lambda_{\min}$，故 $\kappa_2(A)=\lambda_{\max}/\lambda_{\min}$。由 $A=LL^{T}$ 得 $\|A\|_2=\|L\|_2^{2}$、$\|A^{-1}\|_2=\|L^{-1}\|_2^{2}$，故 $\kappa_2(A)=\kappa_2(L)^{2}$。
    
    **4.** 令 $L$ 为单位下三角，仅 $l_{i+1,i}=a_{i+1}/u_{ii}$ 非零；$U$ 为上三角且 $u_{11}=b_1$、$u_{i,i+1}=c_i$、$u_{ii}=b_i-a_iu_{i-1,i}/u_{i-1,i-1}=b_i-a_ic'_{i-1}$。比较 $LU$ 与原三对角矩阵的元素即得，正推公式正是 $u_{ii}$ 与 $c'_i=u_{i,i+1}/u_{ii}$ 的递推。
    
## 相关页面

- 先修：[误差分析与计算机算术](error-arithmetic.md)
- 后续：[非线性方程求根](nonlinear-equations.md)、[插值法](interpolation.md)、[常微分方程数值解](ode.md)
- 线性代数：[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)、[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)、[正交变换与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)、[古典迭代法](../numerical-linear-algebra/classical-iteration.md)

## 教材出处

教材：*数值分析*（Kincaid–Cheney，中文版），第 4 章“解线性方程组”（矩阵与行列式、LU 分解与楚列斯基分解、选主元与构造算法、三对角方程组、范数和误差分析、高斯算法中的舍入误差分析、迭代法）。扫描版无文本层，只标注章号。