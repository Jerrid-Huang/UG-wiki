# 高斯消去、LU 分解与灵敏度分析

求解线性方程组 $A\boldsymbol{x}=\boldsymbol{b}$ 是数值线性代数最核心的问题。本页从三角形方程组出发，介绍 Gauss 变换与消元过程，导出 LU 分解与 Cholesky 分解；随后讨论列主元策略如何控制舍入误差，并用条件数定量刻画方程组解的敏度。

!!! tip "前置与后续"
    前置：[向量范数与矩阵范数](norms.md)。后续阅读：[正交变换与 QR 分解](orthogonal-qr.md)、[最小二乘问题](least-squares.md)、[古典迭代法](classical-iteration.md)；工程视角的消元实现见[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)。

## 1. 三角形方程组与 Gauss 变换

### 1.1 前代法与回代法

设 $L$ 是下三角矩阵且对角元非零，则 $L\boldsymbol{y}=\boldsymbol{b}$ 可由前代法求解：从第一个方程开始，依次算出

$$y_i=\frac{1}{l_{ii}}\left(b_i-\sum_{j=1}^{i-1}l_{ij}y_j\right),\qquad i=1,2,\dots,n.$$

若 $U$ 是上三角矩阵，则 $U\boldsymbol{x}=\boldsymbol{y}$ 可由回代法求解，从最后一个方程开始：

$$x_i=\frac{1}{u_{ii}}\left(y_i-\sum_{j=i+1}^{n}u_{ij}x_j\right),\qquad i=n,n-1,\dots,1.$$

两种算法的运算量均为 $n^2$ 量级，这是所有直接法的基础。因三角形方程组易解，求解一般方程组的关键就化为“把 $A$ 分解成三角形矩阵的乘积”。

### 1.2 Gauss 变换

!!! abstract "定义 1.1（Gauss 变换）"
    设 $\boldsymbol{\tau}_k=(0,\dots,0,\tau_{k+1},\dots,\tau_n)^T$ 且前 $k$ 个分量为零，定义
    
    $$M_k=I-\boldsymbol{\tau}_k\boldsymbol{e}_k^T,$$
    
    其中 $\boldsymbol{e}_k$ 是第 $k$ 个单位向量。称 $M_k$ 为第 $k$ 个**Gauss 变换**（Gauss transformation），其分量 $\tau_i$ 称为**乘数**（multiplier）。

!!! abstract "定理 1.1（Gauss 变换的性质）"
    设 $\boldsymbol{\tau}_k=(0,\dots,0,\tau_{k+1},\dots,\tau_n)^T$ 是前 $k$ 个分量为零的向量，$M_k=I-\boldsymbol{\tau}_k\boldsymbol{e}_k^T$ 是定义 1.1 中的第 $k$ 个 Gauss 变换（$\boldsymbol{e}_k$ 为第 $k$ 个单位向量）。则：
    
    1. $M_k$ 是单位下三角矩阵，且 $M_k^{-1}=I+\boldsymbol{\tau}_k\boldsymbol{e}_k^T$；
    2. 对任意向量 $\boldsymbol{x}$，$(M_k\boldsymbol{x})_i=x_i$（$i\le k$），而 $(M_k\boldsymbol{x})_i=x_i-\tau_ix_k$（$i>k$）；
    3. 若 $x_k\ne 0$，取 $\tau_i=x_i/x_k$（$i>k$），则 $M_k\boldsymbol{x}$ 的前 $k$ 个分量不变，第 $k+1$ 至 $n$ 个分量全为零。

??? note "证明"
    **要证**：三条性质同时成立：(1) $M_k$ 是单位下三角阵且 $M_k^{-1}=I+\boldsymbol{\tau}_k\boldsymbol{e}_k^T$；(2) $(M_k\boldsymbol{x})_i=x_i$（$i\le k$），$(M_k\boldsymbol{x})_i=x_i-\tau_ix_k$（$i>k$）；(3) 当 $x_k\ne0$、$\tau_i=x_i/x_k$（$i>k$）时，$M_k\boldsymbol{x}$ 的第 $k+1$ 至第 $n$ 个分量全为零。

    因为 $\boldsymbol{\tau}_k$ 的前 $k$ 个分量为零，故 $\boldsymbol{e}_k^T\boldsymbol{\tau}_k=0$，于是
    
    $$(I-\boldsymbol{\tau}_k\boldsymbol{e}_k^T)(I+\boldsymbol{\tau}_k\boldsymbol{e}_k^T)=I-\boldsymbol{\tau}_k\boldsymbol{e}_k^T\boldsymbol{\tau}_k\boldsymbol{e}_k^T=I,$$
    
    这证明了 $M_k^{-1}=I+\boldsymbol{\tau}_k\boldsymbol{e}_k^T$，也说明 $M_k$ 是单位下三角阵。对任意 $\boldsymbol{x}$，
    
    $$M_k\boldsymbol{x}=\boldsymbol{x}-\boldsymbol{\tau}_k(\boldsymbol{e}_k^T\boldsymbol{x})=\boldsymbol{x}-x_k\boldsymbol{\tau}_k,$$
    
    比较分量即得第 2 条。若取 $\tau_i=x_i/x_k$，则对 $i>k$ 有 $(M_k\boldsymbol{x})_i=x_i-(x_i/x_k)x_k=0$，第 3 条成立。$\square$

Gauss 变换的作用是把一列中对角线以下的元素“消成零”。一次消元只改变第 $k$ 行以下的元素，因此若从 $k=1$ 依次做到 $n-1$，就得到上三角矩阵——这就是 Gauss 消去法。

## 2. Gauss 消去法与 LU 分解

消元的每一步都是一个单位下三角变换，因此整个消元过程可以紧凑地写成矩阵分解。下面推导这个分解的显式形式：把 $A$ 消成上三角阵 $U$ 之后，左乘的各个 Gauss 变换的逆能否合并成一个单位下三角阵 $L$，以及 $L$ 的元素与各步乘数是什么关系。

??? note "推导"
    **目标**：得到 $A=LU$ 的显式形式，其中 $U=A^{(n)}$ 是消元得到的上三角阵，$L$ 是单位下三角阵，并写出 $L$ 的元素与第 $k$ 步乘数的关系。

    设 $A^{(1)}=A$。第 $k$ 步取 $\tau_i=a_{ik}^{(k)}/a_{kk}^{(k)}$（$i>k$），令 $A^{(k+1)}=M_kA^{(k)}$。经过 $n-1$ 步后得到上三角矩阵
    
    $$U=A^{(n)}=M_{n-1}\cdots M_1A,$$
    
    于是
    
    $$A=M_1^{-1}\cdots M_{n-1}^{-1}U=LU,$$
    
    其中 $L=M_1^{-1}\cdots M_{n-1}^{-1}$ 是单位下三角矩阵，其第 $i$ 行第 $j$ 列（$i>j$）恰为第 $j$ 步的乘数 $\tau_i^{(j)}$。

    **结论**：$A=LU$，其中 $U=M_{n-1}\cdots M_1A$ 为上三角阵，$L=M_1^{-1}\cdots M_{n-1}^{-1}$ 为单位下三角阵，且 $l_{ij}=\tau_i^{(j)}=a_{ij}^{(j)}/a_{jj}^{(j)}$（$i>j$）、$l_{ii}=1$、$l_{ij}=0$（$i<j$）。

!!! abstract "定理 2.1（LU 分解的存在唯一性）"
    设 $A\in\mathbb{R}^{n\times n}$。若 $A$ 的各阶顺序主子式 $\Delta_k\ne 0$（$k=1,2,\dots,n$；其中 $\Delta_n=\det A$），则存在唯一的单位下三角矩阵 $L$ 与上三角矩阵 $U$，使 $A=LU$。

??? note "证明"
    **要证**：当 $\Delta_k\ne0$（$k=1,2,\dots,n$）时，存在唯一的单位下三角阵 $L$ 与上三角阵 $U$ 使 $A=LU$。

    先证存在性。由 $\Delta_1=a_{11}\ne 0$，第一步消元可行。一般地，若前 $k-1$ 步消元已完成，则 $A^{(k)}$ 的 $k$ 阶顺序主子式等于 $\Delta_k$，且
    
    $$\Delta_k=a_{kk}^{(k)}\Delta_{k-1},$$
    
    故 $a_{kk}^{(k)}=\Delta_k/\Delta_{k-1}\ne 0$，第 $k$ 步消元可行。于是可构造 $M_1,\dots,M_{n-1}$ 使 $U=M_{n-1}\cdots M_1A$ 为上三角阵，且 $A=M_1^{-1}\cdots M_{n-1}^{-1}U=LU$。
    
    再证唯一性。若 $L_1U_1=L_2U_2$，则 $L_2^{-1}L_1=U_2U_1^{-1}$。左端是单位下三角阵，右端是上三角阵，两者相等只能是对角阵；左端对角元全为 $1$，故该对角阵为 $I$，从而 $L_1=L_2$、$U_1=U_2$。$\square$

LU 分解把解方程组分为三步：分解 $A=LU$（约 $2n^3/3$ 次运算）、前代解 $L\boldsymbol{y}=\boldsymbol{b}$、回代解 $U\boldsymbol{x}=\boldsymbol{y}$。后两步各约 $n^2$ 次运算，因此总运算量由分解主导。

!!! example "例 2.1（LU 分解与求解）"
    设
    
    $$A=\begin{pmatrix}2&1&-1\\-3&-1&2\\-2&1&2\end{pmatrix},\qquad \boldsymbol{b}=\begin{pmatrix}8\\-11\\-3\end{pmatrix}.$$
    
    求 $A$ 的 LU 分解并解 $A\boldsymbol{x}=\boldsymbol{b}$。

??? note "解答"
    第一步乘数 $\tau_2=-3/2=-1.5$，$\tau_3=-2/2=-1$，消元后
    
    $$A^{(2)}=\begin{pmatrix}2&1&-1\\0&0.5&0.5\\0&2&1\end{pmatrix}.$$
    
    第二步乘数 $\tau_3=2/0.5=4$，得
    
    $$U=\begin{pmatrix}2&1&-1\\0&0.5&0.5\\0&0&-1\end{pmatrix},\qquad L=\begin{pmatrix}1&0&0\\-1.5&1&0\\-1&4&1\end{pmatrix}.$$
    
    前代 $L\boldsymbol{y}=\boldsymbol{b}$ 得 $\boldsymbol{y}=(8,1,1)^T$；回代 $U\boldsymbol{x}=\boldsymbol{y}$ 得 $x_3=-1$，$x_2=3$，$x_1=2$，即 $\boldsymbol{x}=(2,3,-1)^T$。

## 3. Cholesky 分解与平方根法

当 $A$ 对称正定时，LU 分解可以取更对称、更省运算的形式。

!!! abstract "定理 3.1（Cholesky 分解）"
    设 $A\in\mathbb{R}^{n\times n}$ 对称正定，则存在唯一的对角元全为正的下三角矩阵 $L$，使
    
    $$A=LL^T.$$
    
    该分解称为 **Cholesky 分解**（Cholesky factorization），相应的求解方法称为**平方根法**。

??? note "证明"
    **要证**：对称正定的 $A$ 可唯一地写成 $A=LL^T$，其中 $L$ 是下三角阵且对角元全为正。

    对称正定矩阵的各阶顺序主子式均为正，故由定理 2.1 存在 LU 分解。由对称性，$A=L_0DL_0^T$，其中 $L_0$ 为单位下三角阵，$D=\operatorname{diag}(d_1,\dots,d_n)$。因为 $A$ 正定，对任意非零 $\boldsymbol{y}$ 有 $\boldsymbol{y}^TA\boldsymbol{y}>0$，取 $\boldsymbol{y}=L_0^{-T}\boldsymbol{e}_i$ 得 $d_i>0$。令 $D^{1/2}=\operatorname{diag}(\sqrt{d_1},\dots,\sqrt{d_n})$，则 $A=(L_0D^{1/2})(L_0D^{1/2})^T=LL^T$，且 $L$ 对角元为正。
    
    唯一性：若 $L_1L_1^T=L_2L_2^T$，则 $L_2^{-1}L_1=L_2^TL_1^{-T}$。左端是单位下三角阵，右端是上三角阵，故两者均为 $I$，即 $L_1=L_2$。$\square$

Cholesky 分解的运算量约为 $n^3/3$（相当于 $n^3/6$ 次乘法再加同样多次加法），是 LU 分解 $2n^3/3$ 的一半；且计算过程无需选主元（正定性保证主元恒正），因此特别适合求解对称正定方程组。

!!! example "例 3.1（Cholesky 分解）"
    设 $A=\begin{pmatrix}4&2\\2&3\end{pmatrix}$，求其 Cholesky 分解。

??? note "解答"
    设 $L=\begin{pmatrix}l_{11}&0\\l_{21}&l_{22}\end{pmatrix}$。由 $l_{11}^2=4$ 得 $l_{11}=2$；由 $l_{11}l_{21}=2$ 得 $l_{21}=1$；由 $l_{21}^2+l_{22}^2=3$ 得 $l_{22}=\sqrt{2}$。故
    
    $$L=\begin{pmatrix}2&0\\1&\sqrt{2}\end{pmatrix}.$$

## 4. 列主元策略与舍入误差

按顺序消元时，若主元 $a_{kk}^{(k)}$ 很小，乘数会很大，舍入误差随之被放大。**列主元策略**（partial pivoting）在第 $k$ 步先在与第 $k$ 列对角线以下（含对角线）的元素中选出绝对值最大者，把它所在行与第 $k$ 行交换，再做消元。

!!! abstract "定理 4.1（列主元 LU 分解）"
    设 $A\in\mathbb{R}^{n\times n}$ 非奇异，则存在排列矩阵 $P$、单位下三角矩阵 $L$ 与上三角矩阵 $U$，使
    
    $$PA=LU,$$
    
    且 $|l_{ij}|\le 1$。

??? note "证明"
    **要证**：对非奇异的 $A$，存在排列矩阵 $P$、单位下三角阵 $L$ 与上三角阵 $U$ 使 $PA=LU$，且 $L$ 的每个元素满足 $|l_{ij}|\le1$。

    对消元步数归纳。第 $k$ 步时，前 $k-1$ 列已消成上三角形状。若第 $k$ 列从第 $k$ 行到第 $n$ 行全为零，则 $A$ 的前 $k$ 列线性相关，与 $A$ 非奇异矛盾（在已有行交换下非奇异性保持）。故该列必有一个非零元，选其中绝对值最大者所在行与第 $k$ 行交换，主元非零且所有乘数满足 $|\tau_i|=|a_{ik}^{(k)}|/|a_{kk}^{(k)}|\le 1$。把各步的初等行交换矩阵累乘，即得排列矩阵 $P$，并得到 $PA=LU$。$\square$

列主元策略保证乘数有界，但不能保证**增长因子**（growth factor）一定小。增长因子定义为

$$\rho=\frac{\max_{i,j,k}|a_{ij}^{(k)}|}{\max_{i,j}|a_{ij}|}.$$

对列主元 Gauss 消去法，可以证明计算解 $\hat{\boldsymbol{x}}$ 是某个扰动方程组 $(A+\delta A)\hat{\boldsymbol{x}}=\boldsymbol{b}$ 的精确解，且存在与 $n$ 无关的常数 $c$，使

$$\|\delta A\|_\infty\le c\,n^2u\,\|L\|_\infty\|U\|_\infty,$$

其中 $u$ 是机器精度。这就是**向后误差分析**（backward error analysis）：算法的误差被归结为对原始数据的一个小扰动。

!!! example "例 4.1（小主元的危险）"
    用两位有效数字计算
    
    $$\begin{pmatrix}10^{-4}&1\\1&1\end{pmatrix}\begin{pmatrix}x_1\\x_2\end{pmatrix}=\begin{pmatrix}1\\2\end{pmatrix}.$$
    
    比较不选主元与选主元的结果。

??? note "解答"
    精确解约为 $\boldsymbol{x}=(1.0001,0.9999)^T$。不选主元时，乘数为 $1/10^{-4}=10^4$，第二位方程变为 $(1-10^4)x_2=2-10^4$，在两位有效数字下需计算 $10^4-1\approx 10^4$，得到 $x_2\approx 1$、$x_1\approx 0$，完全失真。选主元后交换两行，乘数为 $10^{-4}$，消元稳定，得到正确结果。

这个例子说明：主元过小会把“本可忽略的舍入误差”放大 $10^4$ 倍。列主元策略用行交换把大元素换到主元位置，是实际计算中的标准做法。

## 5. 线性方程组的敏度分析

即使算法没有舍入误差，原始数据 $A$、$\boldsymbol{b}$ 的微小扰动也会引起解的变化。刻画这种敏感程度的是条件数。

!!! abstract "定理 5.1（扰动对解的影响）"
    设 $A$ 非奇异，$A\boldsymbol{x}=\boldsymbol{b}$，且 $\boldsymbol{b}\ne\boldsymbol{0}$（否则 $\boldsymbol{x}=\boldsymbol{0}$，相对误差无意义），$(A+\delta A)(\boldsymbol{x}+\delta\boldsymbol{x})=\boldsymbol{b}+\delta\boldsymbol{b}$。若 $\|\delta A\|<1/\|A^{-1}\|$，则
    
    $$\frac{\|\delta\boldsymbol{x}\|}{\|\boldsymbol{x}\|}\le\frac{\operatorname{cond}(A)}{1-\operatorname{cond}(A)\|\delta A\|/\|A\|}\left(\frac{\|\delta\boldsymbol{b}\|}{\|\boldsymbol{b}\|}+\frac{\|\delta A\|}{\|A\|}\right).$$
    
    其中 $\operatorname{cond}(A)=\|A\|\,\|A^{-1}\|$。

??? note "证明"
    **要证**：在 $\|\delta A\|<1/\|A^{-1}\|$ 下，

    $$\frac{\|\delta\boldsymbol{x}\|}{\|\boldsymbol{x}\|}\le\frac{\operatorname{cond}(A)}{1-\operatorname{cond}(A)\|\delta A\|/\|A\|}\left(\frac{\|\delta\boldsymbol{b}\|}{\|\boldsymbol{b}\|}+\frac{\|\delta A\|}{\|A\|}\right),$$

    其中 $\operatorname{cond}(A)=\|A\|\,\|A^{-1}\|$。

    将两个方程相减，得
    
    $$A\,\delta\boldsymbol{x}=\delta\boldsymbol{b}-\delta A\,(\boldsymbol{x}+\delta\boldsymbol{x}).$$
    
    左乘 $A^{-1}$ 并取范数，利用 $\|\delta A\|<1/\|A^{-1}\|$ 把含 $\delta\boldsymbol{x}$ 的项移到左边，得
    
    $$\left(1-\|A^{-1}\|\,\|\delta A\|\right)\|\delta\boldsymbol{x}\|\le\|A^{-1}\|\left(\|\delta\boldsymbol{b}\|+\|\delta A\|\,\|\boldsymbol{x}\|\right).$$
    
    由 $\|\delta A\|<1/\|A^{-1}\|$ 知左端系数 $1-\|A^{-1}\|\,\|\delta A\|>0$。两边除以 $(1-\|A^{-1}\|\,\|\delta A\|)\|\boldsymbol{x}\|$，并利用 $\|\boldsymbol{b}\|\le\|A\|\,\|\boldsymbol{x}\|$，即 $1/\|\boldsymbol{x}\|\le\|A\|/\|\boldsymbol{b}\|$，得

    $$\frac{\|\delta\boldsymbol{x}\|}{\|\boldsymbol{x}\|}\le\frac{\operatorname{cond}(A)}{1-\operatorname{cond}(A)\|\delta A\|/\|A\|}\left(\frac{\|\delta\boldsymbol{b}\|}{\|\boldsymbol{b}\|}+\frac{\|\delta A\|}{\|A\|}\right),$$

    其中最后一步代入了 $\operatorname{cond}(A)=\|A\|\,\|A^{-1}\|$ 与 $\|A^{-1}\|\,\|\delta A\|=\operatorname{cond}(A)\|\delta A\|/\|A\|$。这正是定理 5.1 所需的估计。$\square$

定理 5.1 表明：解的相对误差大致被条件数放大。若 $\operatorname{cond}(A)=10^k$，则数据有 $t$ 位有效数字时，解通常只剩 $t-k$ 位有效数字。这就是“病态问题”的实际含义。另一方面，**残差** $\boldsymbol{r}=\boldsymbol{b}-A\hat{\boldsymbol{x}}$ 很小并不等于误差小：

$$\frac{\|\boldsymbol{x}-\hat{\boldsymbol{x}}\|}{\|\boldsymbol{x}\|}\le\operatorname{cond}(A)\frac{\|\boldsymbol{r}\|}{\|\boldsymbol{b}\|}.$$

因此评估计算质量时应同时考察残差与条件数，而不能只看残差。

## 例题

!!! example "例 6.1（条件数与有效数字）"
    设 $A=\begin{pmatrix}1&1\\1&1.0001\end{pmatrix}$，$\boldsymbol{b}=(2,2.0001)^T$。若 $\boldsymbol{b}$ 有 $10^{-4}$ 的扰动，估计解可能损失多少位有效数字。

??? note "解答"
    由 $\|A\|_\infty=2.0001$ 与 $\|A^{-1}\|_\infty=2.0001\times10^4$ 得 $\operatorname{cond}_\infty(A)\approx 4\times 10^4$。右端相对扰动为 $5\times 10^{-5}$，由定理 5.1 得解的相对误差上界约为 $4\times 10^4\times 5\times 10^{-5}=2$，即解的相对变化可达 $100\%$ 甚至更多。这说明该方程组是病态的：条件数约 $10^{4.6}$，相当于在十进制下损失约 $4.6$ 位有效数字。$\square$

## 习题

1. 用前代法解 $L\boldsymbol{y}=\boldsymbol{b}$，其中 $L=\begin{pmatrix}1&0&0\\2&1&0\\-1&3&1\end{pmatrix}$，$\boldsymbol{b}=(1,3,6)^T$。
2. 求 $A=\begin{pmatrix}1&2&3\\2&5&8\\1&3&4\end{pmatrix}$ 的 LU 分解，并说明顺序主子式非零的条件。
3. 设 $A$ 对称正定，证明 $A$ 的对角元全为正，且 Cholesky 因子 $L$ 的对角元 $l_{ii}=\sqrt{\Delta_i/\Delta_{i-1}}$（约定 $\Delta_0=1$）。
4. 说明为什么列主元 Gauss 消去法能保证 $|l_{ij}|\le 1$，并举例说明它不能保证增长因子 $\rho$ 不超过 $1$。

??? note "习题答案"
    **1.** 依次得 $y_1=1$，$2y_1+y_2=3$ 故 $y_2=1$，$-y_1+3y_2+y_3=6$ 故 $y_3=4$，即 $\boldsymbol{y}=(1,1,4)^T$。
    
    **2.** 第一步乘数 $2,1$，消元得 $\begin{pmatrix}1&2&3\\0&1&2\\0&1&1\end{pmatrix}$；第二步乘数 $1$，得 $U=\begin{pmatrix}1&2&3\\0&1&2\\0&0&-1\end{pmatrix}$，$L=\begin{pmatrix}1&0&0\\2&1&0\\1&1&1\end{pmatrix}$。条件是对应的各阶顺序主子式 $1,1,-1$ 均非零。
    
    **3.** 取 $\boldsymbol{x}=\boldsymbol{e}_i$ 得 $a_{ii}=\boldsymbol{e}_i^TA\boldsymbol{e}_i>0$。由 Cholesky 分解 $A=L_1D L_1^T$（$D$ 对角正）可知 $\Delta_i=\prod_{j=1}^{i}l_{jj}^2$，故 $l_{ii}=\sqrt{\Delta_i/\Delta_{i-1}}$。
    
    **4.** 因为第 $k$ 步选的是第 $k$ 列对角线以下绝对值最大的元素作主元，故每个乘数 $|\tau_i|=|a_{ik}^{(k)}|/|a_{kk}^{(k)}|\le 1$。但行交换后矩阵元素可能变大，增长因子可以大于 $1$；例如某些矩阵在列主元消去过程中元素逐次增大。

## 相关页面

- 先修：[向量范数与矩阵范数](norms.md)
- 后续：[正交变换与 QR 分解](orthogonal-qr.md)、[最小二乘问题](least-squares.md)、[古典迭代法](classical-iteration.md)
- 算法实现：[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)

## 教材出处

教材：*数值线性代数*（徐树方、高立、张平文，第二版，北京大学出版社），第 1–2 章。