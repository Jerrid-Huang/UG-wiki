# 高斯消去、LU 分解与灵敏度分析

求解 $A\boldsymbol{x}=\boldsymbol{b}$ 的直接法通常分两步：先把系数矩阵化为三角形矩阵的乘积，再用前代法与回代法求解。本页介绍 Gauss 变换与 Gauss 消去法、LU 分解与选主元三角分解、对称正定情形的 Cholesky 分解，并用条件数与向后误差分析刻画解对数据的敏感程度。

!!! tip "前置与后续"
    前置：[向量范数与矩阵范数](norms.md)（条件数与误差分析需要范数语言），并熟悉线性代数中的初等变换、顺序主子式与对称正定矩阵。后续阅读：[正交变换与 QR 分解](orthogonal-qr.md)、[最小二乘问题](least-squares.md)、[古典迭代法](classical-iteration.md)；工程视角的消元实现见[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)。

## 1. 三角形方程组与 Gauss 变换

下三角方程组 $L\boldsymbol{y}=\boldsymbol{b}$ 的前代法从第一个分量开始逐次求出 $y_i$；上三角方程组 $U\boldsymbol{x}=\boldsymbol{y}$ 的回代法从最后一个分量开始。两者均只需 $n^2$ 量级的运算。

$$y_i=\frac{1}{l_{ii}}\left(b_i-\sum_{j=1}^{i-1}l_{ij}y_j\right),\quad i=1,2,\dots,n.$$

$$x_i=\frac{1}{u_{ii}}\left(y_i-\sum_{j=i+1}^{n}u_{ij}x_j\right),\quad i=n,n-1,\dots,1.$$

于是求解一般方程组的关键化为：把 $A$ 分解成下三角阵与上三角阵的乘积。最自然的工具是如下初等下三角阵。

!!! abstract "定义 1.1（Gauss 变换）"
    设 $\boldsymbol{l}_k=(0,\dots,0,l_{k+1,k},\dots,l_{nk})^T$ 的前 $k$ 个分量为零，$\boldsymbol{e}_k$ 是第 $k$ 个单位向量。称 $L_k=I-\boldsymbol{l}_k\boldsymbol{e}_k^T$ 为第 $k$ 个 **Gauss 变换**，$\boldsymbol{l}_k$ 为 **Gauss 向量**，分量 $l_{ik}$ 称为**乘数**。

!!! abstract "定理 1.1（Gauss 变换的性质）"
    对上述 $L_k$ 与任意 $\boldsymbol{x}\in\mathbb{R}^n$：$L_k^{-1}=I+\boldsymbol{l}_k\boldsymbol{e}_k^T$；$(L_k\boldsymbol{x})_i=x_i$（$i\le k$），$(L_k\boldsymbol{x})_i=x_i-l_{ik}x_k$（$i>k$）；若 $x_k\ne0$，取 $l_{ik}=x_i/x_k$（$i=k+1,\dots,n$），则 $L_k\boldsymbol{x}$ 的后 $n-k$ 个分量为零。

??? note "证明"
    **要证**：三条性质同时成立，其中乘数取 $l_{ik}=x_i/x_k$（$i>k$）时 $L_k\boldsymbol{x}$ 的第 $k+1$ 至第 $n$ 个分量为零。
    **已知**：$\boldsymbol{l}_k$ 的前 $k$ 个分量为零，故 $\boldsymbol{e}_k^T\boldsymbol{l}_k=0$；且 $\boldsymbol{e}_k^T\boldsymbol{x}=x_k$。
    **第一步**：由 $(I-\boldsymbol{l}_k\boldsymbol{e}_k^T)(I+\boldsymbol{l}_k\boldsymbol{e}_k^T)=I-\boldsymbol{l}_k(\boldsymbol{e}_k^T\boldsymbol{l}_k)\boldsymbol{e}_k^T=I$，得 $L_k^{-1}=I+\boldsymbol{l}_k\boldsymbol{e}_k^T$，它是单位下三角阵。
    **第二步**：$L_k\boldsymbol{x}=\boldsymbol{x}-\boldsymbol{l}_k(\boldsymbol{e}_k^T\boldsymbol{x})=\boldsymbol{x}-x_k\boldsymbol{l}_k$，比较分量即得第 $i\le k$ 个分量不变、第 $i>k$ 个分量为 $x_i-l_{ik}x_k$。
    **第三步**：取 $l_{ik}=x_i/x_k$ 时 $x_i-l_{ik}x_k=0$（$i>k$），故后 $n-k$ 个分量全为零。
    **结论**：三条性质均成立。$\square$

## 2. Gauss 消去法与 LU 分解

令 $A^{(0)}=A$。第 $k$ 步取主元 $a_{kk}^{(k-1)}$，令乘数 $l_{ik}=a_{ik}^{(k-1)}/a_{kk}^{(k-1)}$（$i>k$），做 $A^{(k)}=L_kA^{(k-1)}$。由 $L_kA=A-\boldsymbol{l}_k(\boldsymbol{e}_k^TA)$ 只需更新右下块：

$$a_{ij}^{(k)}=a_{ij}^{(k-1)}-l_{ik}a_{kj}^{(k-1)},\quad i,j=k+1,\dots,n,$$

而 $a_{ik}^{(k)}=0$（$i>k$）。乘数 $l_{ik}$ 可存入零元所在位置，因此原地计算便同时得到 $L$ 与 $U$。经过 $n-1$ 步后 $U=A^{(n-1)}$，且

$$A=L_1^{-1}\cdots L_{n-1}^{-1}U=LU,\qquad L=I+\sum_{k=1}^{n-1}\boldsymbol{l}_k\boldsymbol{e}_k^T.$$

最后一步成立是因为 $j<i$ 时 $\boldsymbol{e}_j^T\boldsymbol{l}_i=0$，故交叉项全为零。$L$ 是单位下三角阵，其第 $(i,k)$ 元（$i>k$）恰为第 $k$ 步乘数。消元阶段运算量为 $\frac{2}{3}n^3+O(n^2)$，两个三角方程组的求解各约 $n^2$。

!!! abstract "定理 2.1（主元判据与 LU 分解）"
    对 $A\in\mathbb{R}^{n\times n}$，主元 $a_{ii}^{(i-1)}$（$i=1,\dots,k$）均不为零的充要条件是各阶顺序主子阵 $A_i$（$i=1,\dots,k$）非奇异。若 $A_i$（$i=1,\dots,n$）均非奇异，则存在唯一的单位下三角阵 $L$ 与上三角阵 $U$ 使 $A=LU$。

??? note "证明"
    **要证**：主元判据，以及顺序主子阵全非奇异时 $LU$ 分解的存在唯一性。
    **已知**：$A^{(k-1)}=L_{k-1}\cdots L_1A$，每个 $L_i$ 是单位下三角阵，其顺序主子阵的行列式均为 $1$。
    **第一步（归纳）**：$k=1$ 时 $a_{11}^{(0)}=\det A_1$。设结论对 $k-1$ 成立；若 $A_1,\dots,A_{k-1}$ 中有奇异者，则由归纳假设相应主元为零，两侧结论同时不成立。故只需设 $A_1,\dots,A_{k-1}$ 均非奇异，此时前 $k-1$ 步可做，分块写 $A^{(k-1)}=\begin{pmatrix}A_{11}^{(k-1)}&A_{12}^{(k-1)}\\0&A_{22}^{(k-1)}\end{pmatrix}$，其中 $A_{11}^{(k-1)}$ 是上三角阵、对角元为 $a_{ii}^{(i-1)}$（$i<k$）。于是 $A^{(k-1)}$ 的 $k$ 阶顺序主子阵形如 $\begin{pmatrix}A_{11}^{(k-1)}&*\\0&a_{kk}^{(k-1)}\end{pmatrix}$。
    **第二步**：该 $k$ 阶子阵等于 $(L_{k-1})_k\cdots(L_1)_kA_k$。取行列式得 $\Delta_k=\Delta_{k-1}a_{kk}^{(k-1)}$（$\Delta_{k-1}$ 是 $A_{11}^{(k-1)}$ 的对角元之积，由归纳假设成立）。因 $\Delta_{k-1}\ne0$，故 $\Delta_k\ne0$ 当且仅当 $a_{kk}^{(k-1)}\ne0$，归纳得主元判据。
    **第三步**：若 $\Delta_k\ne0$（$k=1,\dots,n$），则所有主元非零，消去可进行到底并得 $A=LU$。若 $L_1U_1=L_2U_2$，则 $L_2^{-1}L_1=U_2U_1^{-1}$；左端为单位下三角阵，右端为上三角阵（$\Delta_n\ne0$ 保证 $U_1,U_2$ 可逆），故两者均为 $I$，从而 $L_1=L_2$、$U_1=U_2$。
    **结论**：主元判据与 $LU$ 分解的唯一性得证。$\square$

## 3. 选主元三角分解

$A$ 非奇异并不能保证各阶顺序主子阵非奇异，顺序消元可能中断；即使主元非零，过小的主元也会使乘数很大并放大舍入误差。选主元的基本做法是交换行或列，把较大的元素换到主元位置。记 $I_{pq}$ 为单位阵交换第 $p,q$ 列所得的初等置换矩阵；左乘 $I_{pq}$ 交换第 $p,q$ 行，右乘则交换第 $p,q$ 列。

全主元法在第 $k$ 步于右下子块中选

$$|a_{pq}^{(k-1)}|=\max\{|a_{ij}^{(k-1)}|:k\le i,j\le n\}.$$

若该最大值为零，则剩余子块为零、消去终止（此时秩为 $k-1$）；否则交换第 $k,p$ 行（$P_k=I_{kp}$）与第 $k,q$ 列（$Q_k=I_{kq}$），再用新的主元消元。终止于 $r$ 步并置 $P=P_r\cdots P_1$、$Q=Q_1\cdots Q_r$、$L=P(L_rP_r\cdots L_1P_1)^{-1}$ 即得 $PAQ=LU$。

!!! abstract "定理 3.1（全主元三角分解）"
    设 $A\in\mathbb{R}^{n\times n}$，则存在排列矩阵 $P,Q$、单位下三角阵 $L$ 与上三角阵 $U$ 使 $PAQ=LU$，$|l_{ij}|\le1$，且 $U$ 的非零对角元个数等于 $\operatorname{rank}(A)$。

??? note "证明"
    **要证**：$PAQ=LU$、$|l_{ij}|\le1$，且 $U$ 的非零对角元数等于 $\operatorname{rank}(A)$。
    **已知**：(1) 第 $k$ 步乘数由右下子块第 $k$ 列除以模最大的主元得到，故 $|l_{ik}|\le1$；(2) $P_k=I_{kp}$、$Q_k=I_{kq}$ 且 $p,q\ge k$；(3) $L_i^{-1}=I+\boldsymbol{l}_i\boldsymbol{e}_i^T$。
    **第一步**：消元终止于 $r$ 步时得 $L_rP_r\cdots L_1P_1AQ_1\cdots Q_r=U$，取题设的 $P,Q,L$ 即得 $PAQ=LU$。
    **第二步**：将 $L$ 展开为 $P_r\cdots P_2L_1^{-1}P_2L_2^{-1}\cdots P_rL_r^{-1}$，令 $L^{(1)}=L_1^{-1}$、$L^{(k)}=P_kL^{(k-1)}P_kL_k^{-1}$。因 $P_k$ 只交换第 $k$ 行（列）与其下方某行（列），$L_k^{-1}$ 只把模不超过 $1$ 的乘数放在第 $k$ 列对角线以下，直接分块相乘并对 $k$ 归纳可得

    $$L^{(k)}=\begin{pmatrix}L_{11}^{(k)}&0\\L_{21}^{(k)}&I_{n-k}\end{pmatrix},$$

    其中 $L_{11}^{(k)}$ 是元素模不超过 $1$ 的 $k$ 阶单位下三角阵，$L_{21}^{(k)}$ 的元素模不超过 $1$。取 $k=r$ 即得 $L$ 是单位下三角阵且 $|l_{ij}|\le1$。
    **第三步**：$P,Q$ 可逆且 $L$ 非奇异，故 $\operatorname{rank}(U)=\operatorname{rank}(A)$。全主元过程在剩余子块全为零时停止，此前选出的 $r$ 个主元均非零、其后对角元均为零，因此 $U$ 的非零对角元数等于 $\operatorname{rank}(U)=\operatorname{rank}(A)$。
    **结论**：定理成立。$\square$

列主元法只在第 $k$ 列对角线以下选主元：

$$|a_{pk}^{(k-1)}|=\max\{|a_{ik}^{(k-1)}|:k\le i\le n\},$$

只做行交换（$P_k=I_{kp}$）。由 $A$ 非奇异，第 $k$ 列残余部分不可能全为零（否则消去后的矩阵奇异），故过程总能进行到底，最终得 $PA=LU$ 且 $|l_{ij}|\le1$。全主元法需约 $\frac13n^3$ 次比较，列主元法只需 $O(n^2)$ 次比较，数值稳定性却与全主元法相当，因此成为中小型稠密方程组最常用的方法。求解步骤为：分解 $PA=LU$；前代解 $L\boldsymbol{y}=P\boldsymbol{b}$；回代解 $U\boldsymbol{x}=\boldsymbol{y}$。

## 4. 平方根法

当 $A$ 对称正定时，全部顺序主子阵正定，消元过程无需选主元，且分解的运算量减半。

!!! abstract "定理 4.1（Cholesky 分解）"
    设 $A\in\mathbb{R}^{n\times n}$ 对称正定，则存在唯一的对角元全为正的下三角阵 $L$ 使 $A=LL^T$。该分解称为 **Cholesky 分解**，相应的求解方法称为**平方根法**。

??? note "证明"
    **要证**：存在唯一的下三角阵 $L$（对角元全为正）使 $A=LL^T$。
    **已知**：(1) $A$ 对称正定，故各阶顺序主子阵正定而非奇异；(2) 由定理 2.1 可写 $A=\widetilde LU$，$\widetilde L$ 为单位下三角阵；(3) 对非零 $\boldsymbol{z}$ 有 $\boldsymbol{z}^TA\boldsymbol{z}>0$。
    **第一步**：令 $D=\operatorname{diag}(u_{11},\dots,u_{nn})$，$\widetilde U=D^{-1}U$。由 $A^T=A$ 得 $\widetilde U^TD\widetilde L^T=\widetilde LD\widetilde U$，于是 $\widetilde L^T\widetilde U^{-1}=D^{-1}\widetilde U^{-T}\widetilde LD$。左端为单位上三角阵、右端为下三角阵，故两者均为 $I$，从而 $\widetilde U=\widetilde L^T$、$A=\widetilde LD\widetilde L^T$。
    **第二步**：取 $\boldsymbol{z}=\widetilde L^{-T}\boldsymbol{e}_i$ 得 $d_i=\boldsymbol{e}_i^TD\boldsymbol{e}_i=\boldsymbol{z}^TA\boldsymbol{z}>0$。令 $L=\widetilde L\operatorname{diag}(\sqrt{u_{11}},\dots,\sqrt{u_{nn}})$，则 $A=LL^T$ 且 $l_{ii}=\sqrt{u_{ii}}>0$。
    **第三步（唯一性）**：若 $L_1L_1^T=L_2L_2^T$，令 $D_i$ 为 $L_i$ 对角元平方构成的对角阵，写 $L_i=\overline L_iD_i^{1/2}$，其中 $\overline L_i$ 为单位下三角阵。则 $A=\overline L_1D_1\overline L_1^T=\overline L_2D_2\overline L_2^T$；由定理 2.1 的 $LU$ 分解唯一性得 $\overline L_1=\overline L_2$、$D_1=D_2$，再开正平方根得 $L_1=L_2$。
    **结论**：Cholesky 分解存在且唯一。$\square$

比较 $A=LL^T$ 两边对应元素，可按列递推：

$$l_{kk}=\Big(a_{kk}-\sum_{p=1}^{k-1}l_{kp}^2\Big)^{1/2},\qquad l_{ik}=\frac{1}{l_{kk}}\Big(a_{ik}-\sum_{p=1}^{k-1}l_{ip}l_{kp}\Big),\quad i>k.$$

平方根法的运算量为 $\frac13n^3$，是 Gauss 消去法的一半；由 $a_{ii}=\sum_{k=1}^i l_{ik}^2$ 得 $|l_{ik}|\le\sqrt{a_{ii}}$，因此计算过程稳定。若想避免开方，可求 $A=LDL^T$，其中 $L$ 为单位下三角阵、$D$ 为对角元为正的对角阵。令 $v_k=d_kl_{jk}$，比较元素得

$$d_j=a_{jj}-\sum_{k=1}^{j-1}l_{jk}v_k,\qquad l_{ij}=\frac{1}{d_j}\Big(a_{ij}-\sum_{k=1}^{j-1}l_{ik}v_k\Big),\quad i>j,$$

这里 $j=1,\dots,n$，且 $L$ 的严格下三角元与 $D$ 的对角元可在原矩阵位置上原地计算。此即**改进的平方根法**，运算量仍为 $\frac13n^3$；求得分解后解 $L\boldsymbol{y}=\boldsymbol{b}$ 与 $DL^T\boldsymbol{x}=\boldsymbol{y}$ 即可。

## 5. 线性方程组的敏度分析

实际问题中的 $A$ 与 $\boldsymbol{b}$ 常带有微小观测误差。设 $A$ 非奇异，$A\boldsymbol{x}=\boldsymbol{b}$ 受扰动后变为 $(A+\delta A)(\boldsymbol{x}+\delta\boldsymbol{x})=\boldsymbol{b}+\delta\boldsymbol{b}$。例如 $A=\begin{pmatrix}2.0002&1.9998\\1.9998&2.0002\end{pmatrix}$、$\boldsymbol{b}=(4,4)^T$ 的精确解为 $(1,1)^T$，右端扰动 $(2\times10^{-4},-2\times10^{-4})^T$ 使解变为 $(1.5,0.5)^T$：右端相对误差为 $1/20000$，解相对误差为 $1/2$，放大了 $10^4$ 倍。

!!! abstract "定义 5.1（条件数）"
    设 $A\in\mathbb{R}^{n\times n}$ 非奇异，$\|\cdot\|$ 是满足 $\|I\|=1$ 的矩阵范数。称 $\kappa(A)=\|A\|\|A^{-1}\|$ 为线性方程组 $A\boldsymbol{x}=\boldsymbol{b}$ 的**条件数**；加下标如 $\kappa_2(A)=\|A\|_2\|A^{-1}\|_2$ 表示所用范数。$\kappa(A)$ 大时称问题是病态的，小时称良态的。

讨论误差界时用到标准估计：若 $\|\Delta\|<1$，则 $I+\Delta$ 可逆，且 $\|(I+\Delta)^{-1}\|\le(1-\|\Delta\|)^{-1}$。

!!! abstract "定理 5.1（扰动对解的影响）"
    设 $\|\cdot\|$ 满足 $\|I\|=1$，$A$ 非奇异，$\boldsymbol{b}\ne\boldsymbol{0}$，$\|A^{-1}\|\|\delta A\|<1$，且 $A\boldsymbol{x}=\boldsymbol{b}$、$(A+\delta A)(\boldsymbol{x}+\delta\boldsymbol{x})=\boldsymbol{b}+\delta\boldsymbol{b}$。则 $\frac{\|\delta\boldsymbol{x}\|}{\|\boldsymbol{x}\|}\le\frac{\kappa(A)}{1-\kappa(A)\|\delta A\|/\|A\|}\left(\frac{\|\delta A\|}{\|A\|}+\frac{\|\delta\boldsymbol{b}\|}{\|\boldsymbol{b}\|}\right)$。

??? note "证明"
    **要证**：在 $\|A^{-1}\|\|\delta A\|<1$ 下，解的相对误差满足上述估计。
    **已知**：(1) $A$ 非奇异，$\boldsymbol{b}=A\boldsymbol{x}\ne\boldsymbol{0}$；(2) $(A+\delta A)(\boldsymbol{x}+\delta\boldsymbol{x})=\boldsymbol{b}+\delta\boldsymbol{b}$；(3) 令 $\Delta=A^{-1}\delta A$，则 $\|\Delta\|<1$。
    **第一步**：将两方程相减得 $(A+\delta A)\delta\boldsymbol{x}=\delta\boldsymbol{b}-\delta A\boldsymbol{x}$。写 $A+\delta A=A(I+\Delta)$，由 $\|\Delta\|<1$ 及上述标准估计知 $A+\delta A$ 可逆，故 $\delta\boldsymbol{x}=(I+\Delta)^{-1}A^{-1}(\delta\boldsymbol{b}-\delta A\boldsymbol{x})$。
    **第二步**：取范数得 $\|\delta\boldsymbol{x}\|\le\frac{\|A^{-1}\|}{1-\|A^{-1}\|\|\delta A\|}(\|\delta\boldsymbol{b}\|+\|\delta A\|\|\boldsymbol{x}\|)$。两边除以 $\|\boldsymbol{x}\|$，并利用 $\|\boldsymbol{b}\|\le\|A\|\|\boldsymbol{x}\|$ 即 $1/\|\boldsymbol{x}\|\le\|A\|/\|\boldsymbol{b}\|$，得所需不等式。
    **结论**：估计成立，其中 $\kappa(A)=\|A\|\|A^{-1}\|$。$\square$

当 $\|\delta A\|/\|A\|$ 较小时，放大倍数近似为 $\kappa(A)$，即解的相对误差约为数据相对误差乘以 $\kappa(A)$。由矩阵范数等价性，不同范数下的条件数互相等价，例如

$$\frac{1}{n}\kappa_2(A)\le\kappa_1(A)\le n\kappa_2(A),\qquad \frac{1}{n}\kappa_\infty(A)\le\kappa_2(A)\le n\kappa_\infty(A).$$

由 $\|(I+\Delta)^{-1}\|\le(1-\|\Delta\|)^{-1}$ 还可得 $A+\delta A$ 仍非奇异，且

$$\frac{\|(A+\delta A)^{-1}-A^{-1}\|}{\|A^{-1}\|}\le\frac{\kappa(A)}{1-\kappa(A)\|\delta A\|/\|A\|}\frac{\|\delta A\|}{\|A\|},$$

所以 $\kappa(A)$ 也是矩阵求逆问题的条件数。条件数还有几何意义：在谱范数下，$A$ 到全体奇异矩阵集合的相对距离恰为 $1/\kappa_2(A)$，即

$$\min\left\{\frac{\|\delta A\|_2}{\|A\|_2}:A+\delta A\text{ 奇异}\right\}=\frac{1}{\kappa_2(A)}.$$

这说明 $\kappa_2(A)$ 越大，$A$ 越接近奇异矩阵。

## 6. 列主元消去法的舍入误差与迭代改进

设浮点数系为 $(\beta,t,L,U)$。在舍入模式下机器精度 $u=\frac12\beta^{1-t}$，截断模式下 $u=\beta^{1-t}$。对范围内的实数 $x$ 有 $\mathrm{fl}(x)=x(1+\delta)$（$|\delta|\le u$），对浮点数 $a,b$ 与运算 $\circ\in\{+,-,\times,\div\}$ 有 $\mathrm{fl}(a\circ b)=(a\circ b)(1+\delta)$（$|\delta|\le u$）。若 $1.01nu\le0.01$，则连乘满足 $\prod_{i=1}^n(1+\delta_i)=1+\delta$，$|\delta|\le1.01nu$。

!!! abstract "定理 6.1（列主元消去法的向后误差）"
    设 $A$ 为 $n\times n$ 浮点矩阵且非奇异，$1.01nu\le0.01$。用列主元 Gauss 消去法解 $A\boldsymbol{x}=\boldsymbol{b}$ 所得计算解 $\tilde{\boldsymbol{x}}$ 满足

    $$(A+\delta A)\tilde{\boldsymbol{x}}=\boldsymbol{b},\qquad \frac{\|\delta A\|_\infty}{\|A\|_\infty}\le4.09n^3\rho u,$$

    其中 $\rho=\max_{i,j}|\tilde u_{ij}|/\max_{i,j}|a_{ij}|$ 称为**增长因子**。理论上 $\rho\le2^{n-1}$ 且上界可达到；实际计算中 $\rho$ 通常不超过 $n$。

??? note "证明"
    **要证**：计算解满足 $(A+\delta A)\tilde{\boldsymbol{x}}=\boldsymbol{b}$，且 $\|\delta A\|_\infty/\|A\|_\infty\le4.09n^3\rho u$。
    **已知**：(1) 计算所得因子满足 $\widetilde L\widetilde U=\widetilde PA+E$，$|E|\le2.05nu|\widetilde L||\widetilde U|$；(2) 三角方程组 $S\boldsymbol{x}=\boldsymbol{b}$ 的计算解满足 $(S+H)\tilde{\boldsymbol{x}}=\boldsymbol{b}$，$|H|\le1.01nu|S|$；(3) 列主元保证 $|l_{ij}|\le1$，故 $\|\widetilde L\|_\infty\le n$；(4) $\|\widetilde U\|_\infty\le n\max|\tilde u_{ij}|=n\rho\max|a_{ij}|\le n\rho\|A\|_\infty$。
    **第一步**：对 $\widetilde L\boldsymbol{y}=\widetilde P\boldsymbol{b}$ 与 $\widetilde U\boldsymbol{x}=\boldsymbol{y}$ 连续应用 (2)，得 $(\widetilde L+F)(\widetilde U+G)\tilde{\boldsymbol{x}}=\widetilde P\boldsymbol{b}$，其中 $|F|\le1.01nu|\widetilde L|$、$|G|\le1.01nu|\widetilde U|$。
    **第二步**：代入 (1)，得 $(\widetilde PA+E+F\widetilde U+\widetilde LG+FG)\tilde{\boldsymbol{x}}=\widetilde P\boldsymbol{b}$，即 $(A+\delta A)\tilde{\boldsymbol{x}}=\boldsymbol{b}$，其中 $\delta A=\widetilde P^T(E+F\widetilde U+\widetilde LG+FG)$。由 (1) 及 $1.01nu\le0.01$ 得 $|\delta A|\le4.09nu\widetilde P^T|\widetilde L||\widetilde U|$。
    **第三步**：取无穷范数并用 (3)(4)，得 $\|\delta A\|_\infty\le4.09nu\|\widetilde L\|_\infty\|\widetilde U\|_\infty\le4.09n^3\rho u\|A\|_\infty$。
    **结论**：估计成立，列主元 Gauss 消去法在向后误差意义下稳定。$\square$

定理 6.1 将舍入误差归结为对系数矩阵的小扰动。由于 $\rho$ 通常很小，这个扰动通常比数据本身的测量误差还小。

设计算解为 $\hat{\boldsymbol{x}}$，定义残差 $\boldsymbol{r}=\boldsymbol{b}-A\hat{\boldsymbol{x}}$。由 $\boldsymbol{r}=A(\boldsymbol{x}-\hat{\boldsymbol{x}})$ 与 $\|\boldsymbol{b}\|_\infty\le\|A\|_\infty\|\boldsymbol{x}\|_\infty$ 得

$$\frac{\|\boldsymbol{x}-\hat{\boldsymbol{x}}\|_\infty}{\|\boldsymbol{x}\|_\infty}\le\kappa_\infty(A)\frac{\|\boldsymbol{r}\|_\infty}{\|\boldsymbol{b}\|_\infty}.$$

因此只要估计 $\|A^{-1}\|_\infty$，即可用残差给出计算解的精度估计。实际中采用**盲人爬山法**估计 $\|B\|_1$：从满足 $\|\boldsymbol{x}\|_1=1$ 的初始向量出发，计算 $\boldsymbol{w}=B\boldsymbol{x}$、$\boldsymbol{v}=\operatorname{sign}(\boldsymbol{w})$、$\boldsymbol{z}=B^T\boldsymbol{v}$；若 $\|\boldsymbol{z}\|_\infty\le\boldsymbol{z}^T\boldsymbol{x}$ 则停止并取 $\|\boldsymbol{w}\|_1$，否则取使 $|z_j|=\|\boldsymbol{z}\|_\infty$ 的 $j$ 并令 $\boldsymbol{x}=\boldsymbol{e}_j$ 继续。取 $B=A^{-T}$ 时，$\|A^{-1}\|_\infty=\|A^{-T}\|_1$，而计算 $B\boldsymbol{x}$、$B^T\boldsymbol{v}$ 只需用已有的 $LU$ 分解解两个三角方程组，每轮 $O(n^2)$。于是可用 $\tilde\kappa=\tilde\nu\tilde\mu\tilde\gamma/\tilde\beta$ 估计相对误差，其中 $\tilde\nu,\tilde\mu,\tilde\gamma,\tilde\beta$ 分别是 $\|A^{-1}\|_\infty,\|A\|_\infty,\|\boldsymbol{r}\|_\infty,\|\boldsymbol{b}\|_\infty$ 的计算值。

若精度仍不足，可用**迭代改进**：先以较高精度计算 $\boldsymbol{r}=\boldsymbol{b}-A\hat{\boldsymbol{x}}$；用已有 $LU$ 分解解 $A\boldsymbol{z}=\boldsymbol{r}$；令 $\boldsymbol{x}=\hat{\boldsymbol{x}}+\boldsymbol{z}$；若 $\|\boldsymbol{x}-\hat{\boldsymbol{x}}\|_\infty/\|\boldsymbol{x}\|_\infty\le\varepsilon$ 则停止，否则令 $\hat{\boldsymbol{x}}=\boldsymbol{x}$ 重复。当 $A$ 病态不严重时，该法可使计算精度达到机器精度；若 $A$ 十分病态，改进效果有限。

## 例题

!!! example "例 7.1（LU 分解与求解）"
    设 $A=\begin{pmatrix}1&4&7\\2&5&8\\3&6&10\end{pmatrix}$，$\boldsymbol{b}=(12,15,19)^T$。求 $A$ 的 $LU$ 分解并解 $A\boldsymbol{x}=\boldsymbol{b}$。

??? note "解答"
    **解**：第一步乘数 $l_{21}=2/1=2$、$l_{31}=3/1=3$，消元后

    $$A^{(1)}=\begin{pmatrix}1&4&7\\0&-3&-6\\0&-6&-11\end{pmatrix}.$$

    第二步乘数 $l_{32}=(-6)/(-3)=2$，于是

    $$U=\begin{pmatrix}1&4&7\\0&-3&-6\\0&0&1\end{pmatrix},\qquad L=\begin{pmatrix}1&0&0\\2&1&0\\3&2&1\end{pmatrix}.$$

    前代解 $L\boldsymbol{y}=\boldsymbol{b}$ 得 $\boldsymbol{y}=(12,-9,1)^T$；回代解 $U\boldsymbol{x}=\boldsymbol{y}$ 得 $\boldsymbol{x}=(1,1,1)^T$。$\square$

!!! example "例 7.2（小主元与列主元）"
    在 3 位十进制浮点运算下解 $\begin{pmatrix}0.001&1.00\\1.00&2.00\end{pmatrix}\begin{pmatrix}x_1\\x_2\end{pmatrix}=\begin{pmatrix}1.00\\3.00\end{pmatrix}$，比较选主元前后的结果。

??? note "解答"
    **解**：不选主元时 $l_{21}=1.00/0.001=1000$，算得 $\hat L=\begin{pmatrix}1&0\\1000&1\end{pmatrix}$、$\hat U=\begin{pmatrix}0.001&1.00\\0&-1000\end{pmatrix}$，从而 $\hat{\boldsymbol{x}}=(0,1)^T$，与精确解 $(1.002\cdots,0.998\cdots)^T$ 相差甚远。交换两行后 $l_{21}=0.001$，$\hat L=\begin{pmatrix}1&0\\0.001&1\end{pmatrix}$、$\hat U=\begin{pmatrix}1.00&2.00\\0&1.00\end{pmatrix}$，计算解为 $(1.00,1.00)^T$，已相当接近精确解。$\square$

!!! example "例 7.3（改进的平方根法）"
    用改进的平方根法求 $A=\begin{pmatrix}4&-2&4&2\\-2&10&-2&-7\\4&-2&8&4\\2&-7&4&7\end{pmatrix}$ 的 $LDL^T$ 分解，并解 $A\boldsymbol{x}=\boldsymbol{b}$，其中 $\boldsymbol{b}=(8,2,16,6)^T$。

??? note "解答"
    **解**：依次算得 $d_1=4$，$l_{21}=-1/2,l_{31}=1,l_{41}=1/2$；$d_2=9,l_{32}=0,l_{42}=-2/3$；$d_3=4,l_{43}=1/2$；$d_4=1$。故

    $$L=\begin{pmatrix}1&0&0&0\\-1/2&1&0&0\\1&0&1&0\\1/2&-2/3&1/2&1\end{pmatrix},\qquad D=\operatorname{diag}(4,9,4,1).$$

    解 $L\boldsymbol{z}=\boldsymbol{b}$ 得 $\boldsymbol{z}=(8,6,8,2)^T$，解 $D\boldsymbol{y}=\boldsymbol{z}$ 得 $\boldsymbol{y}=(2,2/3,2,2)^T$，再解 $L^T\boldsymbol{x}=\boldsymbol{y}$ 得 $\boldsymbol{x}=(1,2,1,2)^T$。$\square$

## 习题

1. 用前代法解 $L\boldsymbol{y}=\boldsymbol{b}$，其中 $L=\begin{pmatrix}1&0&0\\2&1&0\\-1&3&1\end{pmatrix}$，$\boldsymbol{b}=(1,3,6)^T$。
2. 求一个 $3\times3$ Gauss 变换 $L_1$，使 $L_1(2,3,4)^T=(2,7,8)^T$。
3. 设 $A=\begin{pmatrix}A_{11}&A_{12}\\A_{21}&A_{22}\end{pmatrix}$，$A_{11}$ 非奇异，$S=A_{22}-A_{21}A_{11}^{-1}A_{12}$ 称为 Schur 补。证明：若 $A_{11}$ 有 $LU$ 分解，则经过 $k$ 步 Gauss 消去后，$S$ 正好等于 $A_{22}^{(k)}$（$k$ 为 $A_{11}$ 的阶数）。

??? note "习题答案"
    **1.** $y_1=1$，$y_2=3-2=1$，$y_3=6-(-1)-3=4$，即 $\boldsymbol{y}=(1,1,4)^T$。
    **2.** 取 $L_1=I-\boldsymbol{l}_1\boldsymbol{e}_1^T$。由 $(L_1\boldsymbol{x})_2=3-2l_{21}=7$、$(L_1\boldsymbol{x})_3=4-2l_{31}=8$ 得 $l_{21}=-2$、$l_{31}=-2$，故

    $$L_1=\begin{pmatrix}1&0&0\\2&1&0\\2&0&1\end{pmatrix}.$$

    **3.** 将 $A$ 作分块 $LU$ 分解：$A_{11}=L_{11}U_{11}$，$L_{21}U_{11}=A_{21}$，$L_{11}U_{12}=A_{12}$。$k$ 步消去后上三角块为 $U_{11},U_{12}$，右下块更新为 $A_{22}-L_{21}U_{12}=A_{22}-A_{21}U_{11}^{-1}L_{11}^{-1}A_{12}=A_{22}-A_{21}A_{11}^{-1}A_{12}=S$，这正是 $A_{22}^{(k)}$。

## 相关页面

- 先修：[向量范数与矩阵范数](norms.md)、[误差分析与计算机算术](../numerical-analysis/error-arithmetic.md)
- 后续：[正交变换与 QR 分解](orthogonal-qr.md)、[最小二乘问题](least-squares.md)、[古典迭代法](classical-iteration.md)
- 算法实现：[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)
- 专题：[奇异值分解与低秩逼近](svd.md)、[特征值问题的数值方法](eigenvalue.md)

