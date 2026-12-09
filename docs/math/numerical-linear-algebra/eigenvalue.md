# 特征值问题的数值方法

特征值与特征向量决定矩阵的谱、稳定性与振动模态，但五次以上多项式的根没有求根公式，特征值必须用迭代法计算。本页介绍幂法与反幂法、Hessenberg 化与 QR 算法、对称矩阵的 Jacobi 方法，并讨论特征值对扰动的敏感性。

!!! tip "前置与后续"
    前置：[正交变换与 QR 分解](orthogonal-qr.md)、[向量范数与矩阵范数](norms.md)。后续阅读：[奇异值分解与低秩逼近](svd.md)、[Krylov 子空间方法与共轭梯度法](krylov-cg.md)；谱方法的应用见[图矩阵与图空间](../../graph/graph-matrix.md)。

## 1. 特征值问题与基本理论

!!! abstract "定义 1.1（特征值与特征向量）"
    设 $A\in\mathbb{C}^{n\times n}$。若存在 $\lambda\in\mathbb{C}$ 与非零向量 $\boldsymbol{x}\in\mathbb{C}^n$，使
    
    $$A\boldsymbol{x}=\lambda\boldsymbol{x},$$
    
    则称 $\lambda$ 为 $A$ 的**特征值**（eigenvalue），$\boldsymbol{x}$ 为对应的**特征向量**（eigenvector）。特征值是特征多项式 $\det(\lambda I-A)=0$ 的根，其重数称为**代数重数**；对应特征子空间的维数称为**几何重数**，几何重数不超过代数重数。

数值方法通常不展开特征多项式，而是通过相似变换把矩阵逐步化为容易读出特征值的形式。若 $A=X B X^{-1}$，则 $A$ 与 $B$ 有相同的特征值；若 $X$ 还是酉矩阵，则相似变换保持 2 范数与条件数，数值上最稳定。

!!! abstract "定理 1.1（Schur 分解）"
    设 $A\in\mathbb{C}^{n\times n}$，则存在酉矩阵 $Q$ 与上三角矩阵 $T$，使
    
    $$A=QTQ^*,$$
    
    且 $T$ 的对角元恰为 $A$ 的特征值。若 $A$ 是 Hermite 矩阵，则 $T$ 可取为实对角矩阵。

??? note "证明"
    **要证**：任何 $A\in\mathbb{C}^{n\times n}$ 都可写成 $A=QTQ^*$，其中 $Q$ 取酉矩阵、$T$ 取上三角矩阵，且 $T$ 的对角元恰为 $A$ 的全部特征值；当 $A$ 是 Hermite 矩阵时 $T$ 还可取为实对角矩阵。

    对阶数 $n$ 归纳。$n=1$ 显然。设结论对 $n-1$ 阶成立。取 $A$ 的一个单位特征向量 $\boldsymbol{q}_1$（对应特征值 $\lambda_1$），把它扩充为酉矩阵 $Q_1=(\boldsymbol{q}_1,V)$。则
    
    $$Q_1^*AQ_1=\begin{pmatrix}\lambda_1&\boldsymbol{w}^*\\0&A_1\end{pmatrix},$$
    
    其中 $A_1$ 是 $n-1$ 阶矩阵。由归纳假设，存在酉矩阵 $Q_2$ 使 $Q_2^*A_1Q_2=T_1$ 为上三角。令 $Q=Q_1\operatorname{diag}(1,Q_2)$，则 $Q^*AQ$ 为上三角，对角元为 $\lambda_1$ 与 $A_1$ 的特征值，即 $A$ 的全部特征值。$\square$

Schur 分解说明：任何矩阵都可通过酉相似变换化为上三角，特征值位于对角线上。但上三角化本身仍是迭代过程，实际算法通常先化为 Hessenberg 形，再用 QR 迭代求对角元。

选择酉相似而非一般相似，是因为酉变换不放大 2 范数，不会把舍入误差放大；而一般相似变换的变换矩阵可能非常病态，即使理论上保持特征值，数值上也可能完全失真。

## 2. 幂法与反幂法

### 2.1 幂法

**幂法**（power method）用于求模最大的特征值及其特征向量，其每步只需一次矩阵与向量乘法，特别适合稀疏矩阵。设 $A$ 可对角化，特征值满足

$$|\lambda_1|>|\lambda_2|\ge\cdots\ge|\lambda_n|,$$

对应特征向量 $\boldsymbol{v}_1,\dots,\boldsymbol{v}_n$。取初始向量 $\boldsymbol{x}^{(0)}$，只要它在 $\boldsymbol{v}_1$ 方向上的分量不为零，就令

$$\boldsymbol{y}^{(k)}=A\boldsymbol{x}^{(k-1)},\qquad \boldsymbol{x}^{(k)}=\frac{\boldsymbol{y}^{(k)}}{\|\boldsymbol{y}^{(k)}\|_2}.$$

则 $\boldsymbol{x}^{(k)}$ 的方向趋于 $\pm\boldsymbol{v}_1$。特征值可用**Rayleigh 商**（Rayleigh quotient）估计：

$$\lambda^{(k)}=\frac{(\boldsymbol{x}^{(k)})^TA\boldsymbol{x}^{(k)}}{(\boldsymbol{x}^{(k)})^T\boldsymbol{x}^{(k)}}.$$

!!! abstract "定理 2.1（幂法的收敛性）"
    设 $A$ 可对角化且 $|\lambda_1|>|\lambda_2|\ge\cdots\ge|\lambda_n|$，初始向量在 $\boldsymbol{v}_1$ 方向的分量非零。则 $\boldsymbol{x}^{(k)}\to\pm\boldsymbol{v}_1/\|\boldsymbol{v}_1\|_2$，Rayleigh 商满足
    
    $$|\lambda^{(k)}-\lambda_1|\le C\left|\frac{\lambda_2}{\lambda_1}\right|^{k},$$
    
    其中 $C$ 与初始向量有关。

??? note "证明"
    **要证**：$\boldsymbol{x}^{(k)}$ 的方向收敛到 $\pm\boldsymbol{v}_1/\|\boldsymbol{v}_1\|_2$，且 Rayleigh 商满足 $|\lambda^{(k)}-\lambda_1|\le C\left|\frac{\lambda_2}{\lambda_1}\right|^k$。

    设 $\boldsymbol{x}^{(0)}=\sum_i c_i\boldsymbol{v}_i$，$c_1\ne0$。则
    
    $$A^k\boldsymbol{x}^{(0)}=c_1\lambda_1^k\boldsymbol{v}_1+\sum_{i=2}^{n}c_i\lambda_i^k\boldsymbol{v}_i=\lambda_1^k\left(c_1\boldsymbol{v}_1+\sum_{i=2}^{n}c_i\left(\frac{\lambda_i}{\lambda_1}\right)^k\boldsymbol{v}_i\right).$$
    
    由于 $|\lambda_i/\lambda_1|<1$（$i\ge2$），括号内第二项趋于零，故归一化后的 $\boldsymbol{x}^{(k)}$ 趋于 $\pm\boldsymbol{v}_1/\|\boldsymbol{v}_1\|_2$。对 Rayleigh 商作一阶展开，偏差的主项为 $\mathcal{O}(|\lambda_2/\lambda_1|^k)$，即存在只依赖 $c_i$ 与 $\lambda_i$ 的常数 $C$ 使 $|\lambda^{(k)}-\lambda_1|\le C\left|\frac{\lambda_2}{\lambda_1}\right|^k$。$\square$

幂法的收敛速度由比值 $|\lambda_2/\lambda_1|$ 决定。当两个最大特征值模接近时收敛很慢，此时可用**原点平移**（shift）加速：对 $A-\sigma I$ 用幂法，收敛比变为 $|\lambda_2-\sigma|/|\lambda_1-\sigma|$。

### 2.2 反幂法

**反幂法**（inverse power method）对 $(A-\sigma I)^{-1}$ 用幂法。若 $\sigma$ 接近某个特征值 $\lambda_j$，则 $(A-\sigma I)^{-1}$ 的模最大特征值为 $1/(\lambda_j-\sigma)$，迭代收敛到 $\lambda_j$ 对应的特征向量，收敛比约为

$$\frac{|\lambda_j-\sigma|}{\min_{i\ne j}|\lambda_i-\sigma|}.$$

每步需要解一个线性方程组 $(A-\sigma I)\boldsymbol{y}=\boldsymbol{x}$，可先作 LU 分解反复使用。反幂法常用于已知特征值近似后求特征向量，精度很高。

!!! example "例 2.1（幂法两步）"
    设 $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$，$\boldsymbol{x}^{(0)}=(1,0)^T$，计算幂法的前两步与 Rayleigh 商。

??? note "解答"
    $A\boldsymbol{x}^{(0)}=(2,1)^T$，归一化得 $\boldsymbol{x}^{(1)}=(2,1)^T/\sqrt5$，Rayleigh 商
    
    $$\lambda^{(1)}=\frac{(2,1)A(2,1)^T}{5}=\frac{14}{5}=2.8.$$
    
    再算 $A(2,1)^T=(5,4)^T$，故 $\boldsymbol{x}^{(2)}=(5,4)^T/\sqrt{41}$，Rayleigh 商 $\lambda^{(2)}=(5,4)A(5,4)^T/41=(5\cdot14+4\cdot13)/41=122/41\approx2.976$，已接近最大特征值 $3$。

## 3. Hessenberg 化与 QR 算法

直接对稠密矩阵做 QR 迭代每步需要 $O(n^3)$ 次运算，代价过高。标准做法是先用正交相似变换把 $A$ 化为**上 Hessenberg 形**（upper Hessenberg form）：

$$h_{ij}=0\quad(i>j+1),$$

即对角线以下只有次对角线可能非零。利用 Householder 变换逐列消去，运算量约为 $10n^3/3$；此后每步 QR 迭代只需 $O(n^2)$ 次运算。若 $A$ 对称，则 Hessenberg 形是三对角形，每步只需 $O(n)$。

Hessenberg 化是一次性的预处理，它的代价与一次矩阵乘法同阶，却使后续成百上千步 QR 迭代的代价降低一个数量级，因此是特征值计算中不可或缺的一步。

!!! abstract "定理 3.1（QR 迭代保特征值）"
    设 $A_k$ 非奇异，作 QR 分解 $A_k=Q_kR_k$，令
    
    $$A_{k+1}=R_kQ_k.$$
    
    则 $A_{k+1}$ 与 $A_k$ 相似，故特征值完全相同；若 $A_k$ 是上 Hessenberg 形，则 $A_{k+1}$ 也是上 Hessenberg 形。

??? note "证明"
    **要证**：$A_{k+1}=R_kQ_k$ 与 $A_k$ 正交相似，因而特征值完全相同；并且当 $A_k$ 是上 Hessenberg 形时，$A_{k+1}$ 也是上 Hessenberg 形。

    由 $A_k=Q_kR_k$ 得 $R_k=Q_k^TA_k$，于是
    
    $$A_{k+1}=R_kQ_k=Q_k^TA_kQ_k,$$
    
    即 $A_{k+1}$ 与 $A_k$ 正交相似，特征值不变。若 $A_k$ 为上 Hessenberg 形，由 $A_k=Q_kR_k$ 知 $Q_k$ 的第 $j$ 列是 $A_k$ 前 $j$ 列的组合，故当 $i>j+1$ 时 $(Q_k)_{ij}=0$，即 $Q_k$ 也是上 Hessenberg 形。又 $R_k$ 为上三角阵，$A_{k+1}=R_kQ_k$ 的第 $i$ 行是 $Q_k$ 第 $i$ 行及其后各行的组合；对 $j<i-1$，这些行的第 $j$ 列全为零，故 $A_{k+1}$ 保持上 Hessenberg 形。$\square$

实际使用的是**带位移的 QR 算法**（shifted QR algorithm）：每步选取位移 $\mu_k$（常取右下角元素或 Wilkinson 位移），对 $A_k-\mu_kI$ 作 QR 分解，再令

$$A_{k+1}=R_kQ_k+\mu_kI.$$

位移使收敛速度从线性提高到二次甚至三次；当次对角线元素足够小时将其置零（**收缩**，deflation），把问题分解为更小的子问题。

最常用的是 **Wilkinson 位移**：取 $A_k$ 右下角 $2\times2$ 子块的两个特征值中离 $a_{nn}^{(k)}$ 较近者。它几乎总能使收敛加速，且不会引入复数位移的额外开销。对称情形下 QR 算法等价于对三对角矩阵的隐式位移迭代，是计算全部特征值的标准方法。

## 4. Jacobi 方法

对对称矩阵，**Jacobi 方法**（Jacobi method）用一系列平面旋转逐个消去非对角元。设 $A$ 对称，选取 $p<q$，令 $G$ 为在 $(p,q)$ 平面内旋转 $\theta$ 的正交矩阵，则 $G^TAG$ 仍对称，且可选择 $\theta$ 使新矩阵的 $(p,q)$ 元为零：

$$\tan 2\theta=\frac{2a_{pq}}{a_{pp}-a_{qq}}.$$

每次旋转只改变第 $p,q$ 行与第 $p,q$ 列，运算量为 $O(n)$。

!!! abstract "定理 4.1（Jacobi 方法的收敛性）"
    设 $A$ 对称，Jacobi 方法每步消去一个非对角元。则非对角元平方和单调下降，且循环扫描充分多次后 $A$ 收敛到对角矩阵，对角元即全部特征值。

??? note "证明"
    **要证**：每次旋转使非对角元的平方和严格下降，循环扫描充分多次后它趋于零，$A$ 化为对角矩阵，其对角元即全部特征值。

    正交相似变换保持 Frobenius 范数，故 $\|A\|_F^2=\sum_i a_{ii}^2+\sum_{i\ne j}a_{ij}^2$ 不变。每次旋转把选定的 $a_{pq}=a_{qp}$ 变为零，同时只改变第 $p,q$ 行与列的其他元素。直接计算可验证非对角元平方和减少 $2a_{pq}^2$，故它单调下降且极限存在。
    
    设极限的非对角元平方和为 $S>0$。由于每次循环都选取当前最大的非对角元，旋转后总和至少减少 $2S/n^2$，与极限存在矛盾。故 $S=0$，矩阵趋于对角形。正交相似保持特征值，极限对角元即特征值。$\square$

进一步的分析表明，Jacobi 方法的非对角元范数在若干次扫描后按平方速度下降，因此通常只需 $O(\log n)$ 次扫描即可达到机器精度，是求对称矩阵全部特征值的高效方法。

Jacobi 方法特别适合并行计算：同一轮中互不重叠的 $(p,q)$ 对可以同时旋转。经典 Jacobi 每轮按固定顺序扫描，循环 Jacobi 则每轮选取最大的非对角元；后者收敛更快，但选择最大元需要额外开销。

!!! example "例 4.1（一次 Jacobi 旋转）"
    设 $A=\begin{pmatrix}1&2\\2&1\end{pmatrix}$，求一次 Jacobi 旋转使非对角元为零。

??? note "解答"
    由 $\tan2\theta=2\cdot2/(1-1)=\infty$ 得 $2\theta=\pi/2$，即 $\theta=\pi/4$。取
    
    $$G=\frac{1}{\sqrt2}\begin{pmatrix}1&1\\-1&1\end{pmatrix},$$
    
    则 $G^TAG=\operatorname{diag}(-1,3)$。两个对角元正是 $A$ 的特征值 $3$ 与 $-1$。

## 5. 特征值扰动与敏感性

特征值对扰动的敏感程度取决于矩阵是否正规。对对称矩阵，特征值对扰动是 Lipschitz 连续的；对非正规矩阵，微小扰动可能引起特征值的巨大变化。

!!! abstract "定理 5.1（Weyl 扰动界）"
    设 $A,E$ 都是 $n$ 阶 Hermite 矩阵，$\lambda_1\ge\cdots\ge\lambda_n$ 与 $\mu_1\ge\cdots\ge\mu_n$ 分别为 $A$ 与 $A+E$ 的特征值。则
    
    $$|\lambda_i-\mu_i|\le\|E\|_2,\qquad i=1,2,\dots,n.$$

??? note "证明"
    **要证**：对每个 $i=1,\dots,n$ 有 $|\lambda_i-\mu_i|\le\|E\|_2$，其中 $\lambda_i$ 与 $\mu_i$ 分别是 $A$ 与 $A+E$ 按降序排列的第 $i$ 个特征值。

    由 Hermite 矩阵的变分刻画（Rayleigh 商），
    
    $$\lambda_i=\max_{\dim\mathcal{S}=i}\min_{\boldsymbol{0}\ne\boldsymbol{x}\in\mathcal{S}}\frac{\boldsymbol{x}^TA\boldsymbol{x}}{\boldsymbol{x}^T\boldsymbol{x}}.$$
    
    对任意单位向量 $\boldsymbol{x}$，有 $|\boldsymbol{x}^TE\boldsymbol{x}|\le\|E\|_2$，故 $\boldsymbol{x}^T(A+E)\boldsymbol{x}\le\boldsymbol{x}^TA\boldsymbol{x}+\|E\|_2$。对 $i$ 维子空间取极小、再取极大，得 $\mu_i\le\lambda_i+\|E\|_2$；交换 $A$ 与 $A+E$ 的角色得另一侧不等式。$\square$

对非对称矩阵，特征值的敏感度由**特征值条件数**刻画：若 $\boldsymbol{x}$、$\boldsymbol{y}$ 分别是 $\lambda$ 的右、左单位特征向量，则

$$\kappa(\lambda)=\frac{1}{|\boldsymbol{y}^*\boldsymbol{x}|}.$$

$\kappa(\lambda)$ 可以非常大（特征向量接近平行时），此时特征值问题是病态的。特征向量的敏感度还依赖于特征值之间的间隙：间隙越小，特征向量越不稳定。

对非正规矩阵，仅用特征值条件数仍不足以描述全部现象；伪谱（pseudospectrum）给出了更完整的图像：它刻画了所有可能成为某个小扰动矩阵特征值的点集，其范围可能远大于特征值的 $\varepsilon$ 邻域。

因此，在数值计算中不应盲目相信计算出的特征值，尤其当矩阵接近亏损或特征向量接近平行时，应同时检查残差与条件数。

对对称矩阵，三对角化只需约 $4n^3/3$ 次运算，比一般 Hessenberg 化更便宜；QR 迭代在三对角形上每步仅需 $O(n)$。

若只需部分特征值，可用 Lanczos 方法把问题投影到低维 Krylov 子空间，再对小矩阵作 QR 迭代。

!!! example "例 5.1（Weyl 界）"
    设 $A=\operatorname{diag}(1,2)$，$E=\begin{pmatrix}0&0.1\\0.1&0\end{pmatrix}$，验证 Weyl 界。

??? note "解答"
    $A+E=\begin{pmatrix}1&0.1\\0.1&2\end{pmatrix}$，其特征值为 $1.5\pm\sqrt{0.25+0.01}=1.5\pm\sqrt{0.26}\approx2.0099,0.9901$。与 $A$ 的特征值 $1,2$ 相比，最大偏差约为 $0.0099$，而 $\|E\|_2=0.1$，Weyl 界 $0.0099\le0.1$ 成立。

## 例题

!!! example "例 6.1（反幂法求最小特征值）"
    设 $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$，用反幂法取 $\sigma=0$ 求最小特征值。

??? note "解答"
    最小特征值为 $1$。$A^{-1}=\frac13\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$，其特征值为 $1$ 与 $1/3$。对 $A^{-1}$ 用幂法，收敛到模最大的特征值 $1$，对应特征向量为 $(1,-1)^T$；再由 $\lambda=1/\mu$ 得原矩阵最小特征值 $1$。每步只需解 $A\boldsymbol{y}=\boldsymbol{x}$，可预先作 LU 分解。$\square$

## 习题

1. 设 $A=\operatorname{diag}(3,1)$，$\boldsymbol{x}^{(0)}=(1,1)^T$，写出幂法前两步并给出收敛比。
2. 证明：QR 迭代保持矩阵的上 Hessenberg 形。
3. 对 $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ 作一次 Jacobi 旋转，验证旋转后矩阵的特征值不变。
4. 设 $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$，说明它的特征值对扰动为什么可能非常敏感。

??? note "习题答案"
    **1.** $A\boldsymbol{x}^{(0)}=(3,1)^T$，$\boldsymbol{x}^{(1)}=(3,1)^T/\sqrt{10}$；$A\boldsymbol{x}^{(1)}=(9,1)^T/\sqrt{10}$，$\boldsymbol{x}^{(2)}=(9,1)^T/\sqrt{82}$。收敛比为 $|\lambda_2/\lambda_1|=1/3$。
    
    **2.** 设 $A_k$ 为上 Hessenberg 形，$A_k=Q_kR_k$。$Q_k=A_kR_k^{-1}$：$R_k^{-1}$ 为上三角，故 $Q_k$ 的第 $j$ 列是 $A_k$ 前 $j$ 列的组合，当 $i>j+1$ 时 $(Q_k)_{ij}=0$，即 $Q_k$ 也是上 Hessenberg 形。又 $R_k$ 为上三角，$(R_kQ_k)_{ij}=\sum_{l\ge i}(R_k)_{il}(Q_k)_{lj}$，与 $(Q_k)_{lj}\ne0$ 相容要求 $l\le i$ 且 $l\le j+1$，于是 $i\le j+1$，故 $A_{k+1}=R_kQ_k$ 保持上 Hessenberg 形。
    
    **3.** 取 $\theta=\pi/4$，$G^TAG=\operatorname{diag}(-1,3)$，特征值仍为 $3,-1$，与 $A$ 相同。
    
    **4.** $A$ 的特征值 $0$ 的代数重数为 $2$、几何重数为 $1$，是亏损矩阵。扰动 $E=\begin{pmatrix}0&0\\\varepsilon&0\end{pmatrix}$ 使 $A+E$ 的特征值变为 $\pm\sqrt{\varepsilon}$，当 $\varepsilon$ 很小时特征值仍发生 $O(\sqrt{\varepsilon})$ 的变化，远大于 $\|E\|$；这体现了非正规矩阵特征值问题的病态性。

## 相关页面

- 先修：[正交变换与 QR 分解](orthogonal-qr.md)、[向量范数与矩阵范数](norms.md)
- 后续：[奇异值分解与低秩逼近](svd.md)、[Krylov 子空间方法与共轭梯度法](krylov-cg.md)
- 应用：[图矩阵与图空间](../../graph/graph-matrix.md)、[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)

## 教材出处

教材：*数值线性代数*（徐树方、高立、张平文，第二版，北京大学出版社），第 5 章。