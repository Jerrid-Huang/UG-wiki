# 高斯消去、LU 分解与灵敏度分析

求解非奇异线性方程组 $A\boldsymbol{x}=\boldsymbol{b}$（$A\in\mathbb{R}^{n\times n}$）的直接法，先把系数矩阵化为三角形矩阵的乘积，再用前代、回代求解。本页给出 Gauss 变换、LU 分解与 Cholesky 分解，并用条件数、向后误差与迭代改进说明有限精度下的误差行为；它属于课程的直接法主线，范数与条件数的完整性质见[向量范数与矩阵范数](norms.md)，正交变换见[正交变换与 QR 分解](orthogonal-qr.md)。

!!! tip "前置与后续"
    前置：[向量范数与矩阵范数](norms.md)、[误差分析与计算机算术](../numerical-analysis/error-arithmetic.md)；线性代数中的初等变换、顺序主子式与对称正定矩阵。
    后续：[正交变换与 QR 分解](orthogonal-qr.md)、[最小二乘问题](least-squares.md)、[古典迭代法](classical-iteration.md)。

## 1. 三角形方程组与 Gauss 变换

下三角方程组 $L\boldsymbol{y}=\boldsymbol{b}$ 用前代法、上三角方程组 $U\boldsymbol{x}=\boldsymbol{y}$ 用回代法，各约 $\frac12n^2$ 次乘除：

$$y_i=\frac{1}{l_{ii}}\left(b_i-\sum_{j=1}^{i-1}l_{ij}y_j\right),\quad i=1,\dots,n,$$

$$x_i=\frac{1}{u_{ii}}\left(y_i-\sum_{j=i+1}^{n}u_{ij}x_j\right),\quad i=n,n-1,\dots,1.$$

于是问题归结为把 $A$ 分解为下三角阵与上三角阵的乘积；工具是初等下三角阵。

!!! abstract "定义 1.1（Gauss 变换）"
    设 $\boldsymbol{l}_k=(0,\dots,0,l_{k+1,k},\dots,l_{nk})^T$ 的前 $k$ 个分量为零，$\boldsymbol{e}_k$ 为第 $k$ 个单位基向量。称 $L_k=I-\boldsymbol{l}_k\boldsymbol{e}_k^T$ 为第 $k$ 个 **Gauss 变换**，$\boldsymbol{l}_k$ 为 **Gauss 向量**，分量 $l_{ik}$ 为**乘数**（$i>k$，$k=1,\dots,n-1$）。

!!! abstract "定理 1.1（Gauss 变换的性质）"
    对上述 $L_k$ 与任意 $\boldsymbol{x}\in\mathbb{R}^n$：$L_k^{-1}=I+\boldsymbol{l}_k\boldsymbol{e}_k^T$；$L_k\boldsymbol{x}$ 的前 $k$ 个分量不变，第 $i>k$ 个分量为 $x_i-l_{ik}x_k$；当 $x_k\ne0$ 时取 $l_{ik}=x_i/x_k$（$i>k$），可使后 $n-k$ 个分量为零。

??? note "证明"
    **要证**：三条性质成立，且取 $l_{ik}=x_i/x_k$（$i>k$）时 $L_k\boldsymbol{x}$ 的后 $n-k$ 个分量为零。
    **已知**：$\boldsymbol{l}_k$ 的前 $k$ 个分量为零，故 $\boldsymbol{e}_k^T\boldsymbol{l}_k=0$，且 $\boldsymbol{e}_k^T\boldsymbol{x}=x_k$。
    **第一步**：$(I-\boldsymbol{l}_k\boldsymbol{e}_k^T)(I+\boldsymbol{l}_k\boldsymbol{e}_k^T)=I-\boldsymbol{l}_k(\boldsymbol{e}_k^T\boldsymbol{l}_k)\boldsymbol{e}_k^T=I$，故 $L_k^{-1}=I+\boldsymbol{l}_k\boldsymbol{e}_k^T$。
    **第二步**：$L_k\boldsymbol{x}=\boldsymbol{x}-x_k\boldsymbol{l}_k$，故 $i\le k$ 时分量不变、$i>k$ 时为 $x_i-l_{ik}x_k$；取 $l_{ik}=x_i/x_k$ 即消去后 $n-k$ 个分量。
    **结论**：三条性质均成立。 $\square$

## 2. Gauss 消去法与 LU 分解

令 $A^{(0)}=A$。第 $k$ 步以 $a_{kk}^{(k-1)}$ 为主元，取乘数 $l_{ik}=a_{ik}^{(k-1)}/a_{kk}^{(k-1)}$（$i>k$），作 $A^{(k)}=L_kA^{(k-1)}$。由 $A^{(k)}=A^{(k-1)}-\boldsymbol{l}_k(\boldsymbol{e}_k^TA^{(k-1)})$，每步只需更新右下子块：

$$a_{ij}^{(k)}=a_{ij}^{(k-1)}-l_{ik}a_{kj}^{(k-1)},\quad i,j=k+1,\dots,n,$$

且 $a_{ik}^{(k)}=0$（$i>k$）。乘数存入零元位置，原地计算便同时得到 $L$ 与 $U$：$n-1$ 步后 $U=A^{(n-1)}$，且

$$A=L_1^{-1}\cdots L_{n-1}^{-1}U=LU,\qquad L=I+\sum_{k=1}^{n-1}\boldsymbol{l}_k\boldsymbol{e}_k^T.$$

最后一步因 $j<i$ 时 $\boldsymbol{e}_j^T\boldsymbol{l}_i=0$ 而成立；$L$ 是单位下三角阵，其第 $(i,k)$ 元（$i>k$）恰为第 $k$ 步乘数。

!!! abstract "定义 2.1（LU 分解）"
    若 $A=LU$，其中 $L$ 为单位下三角阵、$U$ 为上三角阵，则称其为 $A$ 的 **LU 分解**。

**算法 2.1（顺序 Gauss 消去与 LU 分解）** 输入 $A\in\mathbb{R}^{n\times n}$；对 $k=1,\dots,n-1$，若 $a_{kk}^{(k-1)}=0$ 则停止，否则令 $l_{ik}=a_{ik}^{(k-1)}/a_{kk}^{(k-1)}$ 并存入 $a_{ik}$（$i>k$），再按上式更新右下子块；输出 $L$（单位下三角，乘数存于原位）与 $U=A^{(n-1)}$。消元阶段运算量 $\frac23n^3+O(n^2)$，原地存储只需 $A$ 的空间。

!!! abstract "定理 2.1（主元判据与 LU 分解的存在唯一性）"
    设 $A_i$ 为 $A$ 的 $i$ 阶顺序主子阵，$\Delta_i=\det A_i$。对 $A\in\mathbb{R}^{n\times n}$，主元 $a_{ii}^{(i-1)}$（$i=1,\dots,k$）均不为零的充要条件是 $\Delta_i\ne0$（$i=1,\dots,k$）；若 $\Delta_i\ne0$（$i=1,\dots,n$），则 $A$ 的 LU 分解存在且唯一。

??? note "证明"
    **要证**：对每个 $k$，$a_{ii}^{(i-1)}\ne0$（$i\le k$）当且仅当 $\Delta_i\ne0$（$i\le k$）；全部 $\Delta_i\ne0$ 时 LU 分解存在唯一。
    **已知**：$A^{(k-1)}=L_{k-1}\cdots L_1A$，各 $L_i$ 为单位下三角阵；记 $(M)_i$ 为 $M$ 的左上 $i\times i$ 子块。
    **第一步**：对 $k$ 归纳。$k=1$ 时 $a_{11}^{(0)}=\Delta_1$；若某个 $A_i$（$i<k$）奇异，由归纳假设相应主元为零，两边同时不成立，故设前 $k-1$ 步可做且 $\Delta_1,\dots,\Delta_{k-1}\ne0$，此时 $A^{(k-1)}$ 的左上 $k\times k$ 块为上三角阵，对角元为 $a_{11}^{(0)},\dots,a_{kk}^{(k-1)}$。
    **第二步**：由 $(A^{(k-1)})_k=(L_{k-1})_k\cdots(L_1)_kA_k$ 取行列式得 $\Delta_k=\Delta_{k-1}a_{kk}^{(k-1)}$；因 $\Delta_{k-1}\ne0$，故 $\Delta_k\ne0$ 当且仅当 $a_{kk}^{(k-1)}\ne0$，全部 $\Delta_i\ne0$ 时消元进行到底得 $A=LU$。
    **第三步**：若 $L_1U_1=L_2U_2$，则 $L_2^{-1}L_1=U_2U_1^{-1}$，左端为单位下三角阵、右端为上三角阵，故均为 $I$，从而 $L_1=L_2$、$U_1=U_2$。
    **结论**：主元判据与存在唯一性均成立。 $\square$

## 3. 选主元三角分解

$A$ 非奇异不保证各阶顺序主子阵非奇异，顺序消去可能中断；即使主元非零，过小的主元也会产生很大的乘数并放大舍入误差。选主元用行或列交换把较大的元素换到主元位置。记 $I_{pq}$ 为交换单位阵第 $p,q$ 行（列）所得的初等置换矩阵：左乘交换行，右乘交换列。

全主元法在第 $k$ 步于右下子块中选

$$|a_{pq}^{(k-1)}|=\max\{|a_{ij}^{(k-1)}|:k\le i,j\le n\}.$$

若最大值为零，则消去终止，此时 $\operatorname{rank}(A)=k-1$；否则交换第 $k,p$ 行与第 $k,q$ 列，再用新主元消元。每一步乘数满足 $|l_{ik}|\le1$，最终得到 $PAQ=LU$，$|l_{ij}|\le1$，且 $U$ 的非零对角元个数等于 $\operatorname{rank}(A)$。

列主元法只在第 $k$ 列对角线以下选主元：

$$|a_{pk}^{(k-1)}|=\max\{|a_{ik}^{(k-1)}|:k\le i\le n\},$$

只做行交换（$P_k=I_{kp}$）。$A$ 非奇异时每步第 $k$ 列残余不全为零，故过程进行到底且 $|l_{ik}|\le1$，得 $PA=LU$。全主元法需约 $\frac13n^3$ 次比较，列主元法只需 $O(n^2)$ 次比较，稳定性却相当，因此列主元法是最常用的选主元策略。

**算法 3.1（列主元三角分解与求解）** 输入 $A\in\mathbb{R}^{n\times n}$、$\boldsymbol{b}$，置 $P=I$。对 $k=1,\dots,n-1$：取 $p=\arg\max_{i\ge k}|a_{ik}^{(k-1)}|$，若最大值为零则停止（$A$ 奇异）；交换 $A$ 与 $P$ 的第 $k,p$ 行，对 $i>k$ 计算 $l_{ik}=a_{ik}^{(k-1)}/a_{kk}^{(k-1)}$ 并存入原位置，再更新右下块。最后解 $L\boldsymbol{y}=P\boldsymbol{b}$ 与 $U\boldsymbol{x}=\boldsymbol{y}$。运算量 $\frac23n^3+O(n^2)$，除 $A$ 外只另存置换。

## 4. 平方根法

当 $A$ 对称正定时，全部顺序主子阵正定，消元过程无需选主元，且分解的运算量减半。

!!! abstract "定理 4.1（Cholesky 分解）"
    设 $A\in\mathbb{R}^{n\times n}$ 对称正定，则存在唯一的对角元全为正的下三角阵 $L$ 使 $A=LL^T$。该分解称为 **Cholesky 分解**，相应的求解方法称为**平方根法**。

??? note "证明"
    **要证**：存在唯一对角元全为正的下三角阵 $L$ 使 $A=LL^T$。
    **已知**：$A$ 对称正定，各阶顺序主子阵正定；由定理 2.1 写 $A=\widetilde LU$，$\widetilde L$ 为单位下三角阵。
    **第一步**：写 $U=D\widetilde U$，$D=\operatorname{diag}(u_{11},\dots,u_{nn})$，$\widetilde U$ 为单位上三角阵。由 $A^T=A$ 得 $\widetilde LD\widetilde U=\widetilde U^TD\widetilde L^T$；两端分别是单位下三角×上三角分解，由定理 2.1 的唯一性得 $\widetilde L=\widetilde U^T$，故 $A=\widetilde LD\widetilde L^T$。
    **第二步**：取 $\boldsymbol{z}=\widetilde L^{-T}\boldsymbol{e}_i$，由 $A$ 正定得 $d_i=\boldsymbol{z}^TA\boldsymbol{z}>0$。令 $L=\widetilde L\operatorname{diag}(\sqrt{d_1},\dots,\sqrt{d_n})$，则 $A=LL^T$ 且 $l_{ii}>0$。
    **第三步**：若 $L_1L_1^T=L_2L_2^T$，写 $L_i=\overline L_iD_i^{1/2}$（$\overline L_i$ 为单位下三角阵，$D_i^{1/2}$ 的对角元为 $L_i$ 的对角元）；由定理 2.1 的唯一性得 $\overline L_1=\overline L_2$、$D_1=D_2$，再取正平方根得 $L_1=L_2$。
    **结论**：Cholesky 分解存在且唯一。 $\square$

比较 $A=LL^T$ 两边对应元素，可按列递推计算：

$$l_{kk}=\Big(a_{kk}-\sum_{p=1}^{k-1}l_{kp}^2\Big)^{1/2},\qquad l_{ik}=\frac{1}{l_{kk}}\Big(a_{ik}-\sum_{p=1}^{k-1}l_{ip}l_{kp}\Big),\quad i>k.$$

平方根法的运算量为 $\frac13n^3$，是 Gauss 消去法的一半；由 $a_{ii}=\sum_{k=1}^i l_{ik}^2$ 得 $|l_{ik}|\le\sqrt{a_{ii}}$，故计算稳定。若想避免开方，可求 $A=LDL^T$，其中 $L$ 为单位下三角阵、$D$ 为对角元为正的对角阵。比较元素得

$$d_j=a_{jj}-\sum_{k=1}^{j-1}l_{jk}^2d_k,\qquad l_{ij}=\frac{1}{d_j}\Big(a_{ij}-\sum_{k=1}^{j-1}l_{ik}l_{jk}d_k\Big),\quad i>j,$$

此即**改进的平方根法**，运算量仍为 $\frac13n^3$；求得分解后解 $L\boldsymbol{y}=\boldsymbol{b}$ 与 $DL^T\boldsymbol{x}=\boldsymbol{y}$ 即可。

## 5. 线性方程组的灵敏度分析

设 $A$ 非奇异，$A\boldsymbol{x}=\boldsymbol{b}$ 受扰动后变为 $(A+\delta A)(\boldsymbol{x}+\delta\boldsymbol{x})=\boldsymbol{b}+\delta\boldsymbol{b}$。以下设 $\|\cdot\|$ 为满足 $\|I\|=1$ 的矩阵范数，记 $\kappa(A)=\|A\|\|A^{-1}\|$ 为条件数（condition number，完整定义与性质见[向量范数与矩阵范数](norms.md)）；$\kappa(A)$ 大时称问题是病态的。

对任意矩阵 $\Delta$，若 $\|\Delta\|<1$，则 $I+\Delta$ 可逆，且 $\|(I+\Delta)^{-1}\|\le(1-\|\Delta\|)^{-1}$。

!!! abstract "定理 5.1（扰动对解的影响）"
    设 $\|\cdot\|$ 满足 $\|I\|=1$，$A$ 非奇异，$\boldsymbol{b}\ne\boldsymbol{0}$，$\|A^{-1}\|\|\delta A\|<1$，且 $A\boldsymbol{x}=\boldsymbol{b}$、$(A+\delta A)(\boldsymbol{x}+\delta\boldsymbol{x})=\boldsymbol{b}+\delta\boldsymbol{b}$。则

    $$\frac{\|\delta\boldsymbol{x}\|}{\|\boldsymbol{x}\|}\le\frac{\kappa(A)}{1-\kappa(A)\|\delta A\|/\|A\|}\left(\frac{\|\delta A\|}{\|A\|}+\frac{\|\delta\boldsymbol{b}\|}{\|\boldsymbol{b}\|}\right).$$

??? note "证明"
    **要证**：在 $\|A^{-1}\|\|\delta A\|<1$ 下，解的相对误差满足上述估计。
    **已知**：$A$ 非奇异，$\boldsymbol{b}=A\boldsymbol{x}\ne\boldsymbol{0}$，$(A+\delta A)(\boldsymbol{x}+\delta\boldsymbol{x})=\boldsymbol{b}+\delta\boldsymbol{b}$；令 $\Delta=A^{-1}\delta A$，则 $\|\Delta\|<1$，且 $\|A^{-1}\|\|\delta A\|=\kappa(A)\|\delta A\|/\|A\|$。
    **第一步**：两方程相减得 $(A+\delta A)\delta\boldsymbol{x}=\delta\boldsymbol{b}-\delta A\boldsymbol{x}$。写 $A+\delta A=A(I+\Delta)$，由 $\|\Delta\|<1$ 知 $A+\delta A$ 可逆，故 $\delta\boldsymbol{x}=(I+\Delta)^{-1}A^{-1}(\delta\boldsymbol{b}-\delta A\boldsymbol{x})$。
    **第二步**：取范数得 $\|\delta\boldsymbol{x}\|\le\frac{\|A^{-1}\|}{1-\|A^{-1}\|\|\delta A\|}(\|\delta\boldsymbol{b}\|+\|\delta A\|\|\boldsymbol{x}\|)$。两边除以 $\|\boldsymbol{x}\|$，用 $\|\boldsymbol{b}\|\le\|A\|\|\boldsymbol{x}\|$ 即得。
    **结论**：估计成立。 $\square$

例如 $A=\begin{pmatrix}2.0002&1.9998\\1.9998&2.0002\end{pmatrix}$、$\boldsymbol{b}=(4,4)^T$ 的精确解为 $(1,1)^T$，$\kappa_\infty(A)\approx1.00\times10^4$：取 $\delta\boldsymbol{b}=(2\times10^{-4},-2\times10^{-4})^T$（相对扰动 $5\times10^{-5}$），则 $\delta\boldsymbol{x}\approx(0.5,-0.5)^T$，解的相对误差达到 $1/2$。

当 $\|\delta A\|/\|A\|$ 较小时，误差放大倍数近似为 $\kappa(A)$。对 $n\times n$ 矩阵有 $\kappa_2(A)\le n\kappa_\infty(A)$ 与 $\kappa_\infty(A)\le n\kappa_2(A)$（依赖维数 $n$），故不同范数下的病态判断一致；逆矩阵扰动界与到奇异矩阵集合的距离见[向量范数与矩阵范数](norms.md)。

## 6. 列主元消去法的舍入误差与迭代改进

设浮点数系为 $(\beta,t,L,U)$，机器精度在舍入模式下为 $u=\frac12\beta^{1-t}$、截断模式下为 $u=\beta^{1-t}$。对范围内的实数 $x$ 有 $\mathrm{fl}(x)=x(1+\delta)$，对浮点数 $a,b$ 有 $\mathrm{fl}(a\circ b)=(a\circ b)(1+\delta)$（$|\delta|\le u$，$\circ\in\{+,-,\times,\div\}$）；若 $1.01nu\le0.01$，则 $\prod_{i=1}^n(1+\delta_i)=1+\delta$，$|\delta|\le1.01nu$。

!!! abstract "定理 6.1（列主元消去法的向后误差）"
    设 $A$ 为 $n\times n$ 浮点矩阵且非奇异，$1.01nu\le0.01$。用列主元 Gauss 消去法解 $A\boldsymbol{x}=\boldsymbol{b}$ 所得计算解 $\tilde{\boldsymbol{x}}$ 满足

    $$(A+\delta A)\tilde{\boldsymbol{x}}=\boldsymbol{b},\qquad \frac{\|\delta A\|_\infty}{\|A\|_\infty}\le4.09n^3\rho_g u,$$

    其中 $\widetilde L=(\tilde l_{ij})$ 与 $\widetilde U=(\tilde u_{ij})$ 为计算所得三角因子，$\rho_g=\max_{i,j}|\tilde u_{ij}|/\max_{i,j}|a_{ij}|$ 称为**增长因子**。理论上 $\rho_g\le2^{n-1}$ 且上界可达到；经验上 $\rho_g$ 通常不超过 $n$。

??? note "证明"
    **要证**：计算解满足 $(A+\delta A)\tilde{\boldsymbol{x}}=\boldsymbol{b}$，且 $\|\delta A\|_\infty/\|A\|_\infty\le4.09n^3\rho_gu$。
    **已知**：$\widetilde P$ 为列主元产生的排列矩阵；(i) 计算所得因子满足 $\widetilde L\widetilde U=\widetilde PA+E$，$|E|\le2.05nu|\widetilde L||\widetilde U|$；(ii) 三角方程组 $S\boldsymbol{x}=\boldsymbol{b}$ 的计算解满足 $(S+H)\tilde{\boldsymbol{x}}=\boldsymbol{b}$，$|H|\le1.01nu|S|$；列主元给出 $|\tilde l_{ij}|\le1$，故 $\|\widetilde L\|_\infty\le n$，且 $\|\widetilde U\|_\infty\le n\rho_g\|A\|_\infty$。
    **第一步**：对 $\widetilde L\boldsymbol{y}=\widetilde P\boldsymbol{b}$ 与 $\widetilde U\boldsymbol{x}=\boldsymbol{y}$ 连续应用 (ii)，得 $(\widetilde L+F)(\widetilde U+G)\tilde{\boldsymbol{x}}=\widetilde P\boldsymbol{b}$，其中 $|F|\le1.01nu|\widetilde L|$、$|G|\le1.01nu|\widetilde U|$。
    **第二步**：代入 (i) 得 $(A+\delta A)\tilde{\boldsymbol{x}}=\boldsymbol{b}$，其中 $\delta A=\widetilde P^T(E+F\widetilde U+\widetilde LG+FG)$；由 $1.01nu\le0.01$ 得 $|\delta A|\le4.09nu\widetilde P^T|\widetilde L||\widetilde U|$。
    **第三步**：取无穷范数并用已知界，得 $\|\delta A\|_\infty\le4.09nu\|\widetilde L\|_\infty\|\widetilde U\|_\infty\le4.09n^3\rho_gu\|A\|_\infty$。
    **结论**：列主元 Gauss 消去法在向后误差意义下稳定。 $\square$

设计算解为 $\hat{\boldsymbol{x}}$，残差向量 $\boldsymbol{r}=\boldsymbol{b}-A\hat{\boldsymbol{x}}$。由 $\boldsymbol{r}=A(\boldsymbol{x}-\hat{\boldsymbol{x}})$ 与 $\|\boldsymbol{b}\|_\infty\le\|A\|_\infty\|\boldsymbol{x}\|_\infty$ 得

$$\frac{\|\boldsymbol{x}-\hat{\boldsymbol{x}}\|_\infty}{\|\boldsymbol{x}\|_\infty}\le\kappa_\infty(A)\frac{\|\boldsymbol{r}\|_\infty}{\|\boldsymbol{b}\|_\infty}.$$

因此残差小并不保证误差小，二者相差因子 $\kappa_\infty(A)$；估计出 $\|A^{-1}\|_\infty$ 后可用残差给出精度估计，实际中可用**盲人爬山法**等迭代法估计它，每轮只需用已有 LU 分解解两个三角方程组，代价 $O(n^2)$。

若精度仍不足，可用如下迭代改进；$A$ 病态不严重时它可使计算精度达到机器精度，$A$ 十分病态时改进效果有限。

**算法 6.1（迭代改进）** 输入计算解 $\hat{\boldsymbol{x}}$、已有 LU 分解与容差 $\varepsilon$。循环：以较高精度计算 $\boldsymbol{r}=\boldsymbol{b}-A\hat{\boldsymbol{x}}$；解 $A\boldsymbol{z}=\boldsymbol{r}$；令 $\boldsymbol{x}=\hat{\boldsymbol{x}}+\boldsymbol{z}$；若 $\|\boldsymbol{x}-\hat{\boldsymbol{x}}\|_\infty/\|\boldsymbol{x}\|_\infty\le\varepsilon$ 则停止并输出 $\boldsymbol{x}$，否则令 $\hat{\boldsymbol{x}}\leftarrow\boldsymbol{x}$ 继续。每步代价 $O(n^2)$。

## 例题

!!! example "例 7.1（LU 分解与求解）"
    设 $A=\begin{pmatrix}1&4&7\\2&5&8\\3&6&10\end{pmatrix}$，$\boldsymbol{b}=(12,15,19)^T$。求 $A$ 的 LU 分解并解 $A\boldsymbol{x}=\boldsymbol{b}$。

??? note "解答"
    **解**：第一步乘数 $l_{21}=2$、$l_{31}=3$，消元得

    $$A^{(1)}=\begin{pmatrix}1&4&7\\0&-3&-6\\0&-6&-11\end{pmatrix}.$$

    第二步乘数 $l_{32}=2$，于是

    $$U=\begin{pmatrix}1&4&7\\0&-3&-6\\0&0&1\end{pmatrix},\qquad L=\begin{pmatrix}1&0&0\\2&1&0\\3&2&1\end{pmatrix}.$$

    前代解 $L\boldsymbol{y}=\boldsymbol{b}$ 得 $\boldsymbol{y}=(12,-9,1)^T$；回代解 $U\boldsymbol{x}=\boldsymbol{y}$ 得 $\boldsymbol{x}=(1,1,1)^T$。

!!! example "例 7.2（小主元与列主元）"
    在 3 位有效数字的十进制浮点运算下解 $\begin{pmatrix}0.0001&3\\2&4\end{pmatrix}\begin{pmatrix}x_1\\x_2\end{pmatrix}=\begin{pmatrix}4\\1\end{pmatrix}$，比较不选主元与列主元的结果。

??? note "解答"
    **解**：精确解 $\boldsymbol{x}_*\approx(-2.167,1.333)^T$。

    不选主元：$l_{21}=2.00\times10^4$，$\mathrm{fl}(4-2.00\times10^4\cdot3)=-6.00\times10^4$，$\mathrm{fl}(1-2.00\times10^4\cdot4)=-8.00\times10^4$，故 $x_2=1.33$，$x_1=\mathrm{fl}((4-3\times1.33)/0.0001)=100$，得 $\hat{\boldsymbol{x}}\approx(100,1.33)^T$。

    列主元：交换两行后 $l_{21}=5.00\times10^{-5}$，$\mathrm{fl}(3-5.00\times10^{-5}\cdot4)=3.00$，$\mathrm{fl}(4-5.00\times10^{-5})=4.00$，故 $x_2=1.33$，$x_1=\mathrm{fl}((1-4\times1.33)/2)=-2.16$，得 $\hat{\boldsymbol{x}}\approx(-2.16,1.33)^T$。

## 习题

1. 用前代法解 $L\boldsymbol{y}=\boldsymbol{b}$，其中 $L=\begin{pmatrix}1&0&0\\2&1&0\\-1&3&1\end{pmatrix}$，$\boldsymbol{b}=(1,3,6)^T$。
2. 设 $A=\begin{pmatrix}A_{11}&A_{12}\\A_{21}&A_{22}\end{pmatrix}$，$A_{11}$ 非奇异，$S=A_{22}-A_{21}A_{11}^{-1}A_{12}$ 称为 Schur 补。证明：若 $A_{11}$ 有 LU 分解，则经过 $k$ 步 Gauss 消去后，$S$ 正好等于 $A_{22}^{(k)}$（$k$ 为 $A_{11}$ 的阶数）。

??? note "习题答案"
    **1.** $y_1=1$，$y_2=3-2=1$，$y_3=6-(-1)-3=4$，即 $\boldsymbol{y}=(1,1,4)^T$。

    **2.** 将 $A$ 作分块 LU 分解：$A_{11}=L_{11}U_{11}$，$L_{21}U_{11}=A_{21}$，$L_{11}U_{12}=A_{12}$。$k$ 步消去后上三角块为 $U_{11},U_{12}$，右下块更新为 $A_{22}-L_{21}U_{12}=A_{22}-A_{21}U_{11}^{-1}L_{11}^{-1}A_{12}=A_{22}-A_{21}A_{11}^{-1}A_{12}=S$，这正是 $A_{22}^{(k)}$。

## 相关页面

- 先修：[向量范数与矩阵范数](norms.md)、[误差分析与计算机算术](../numerical-analysis/error-arithmetic.md)
- 后续：[正交变换与 QR 分解](orthogonal-qr.md)、[最小二乘问题](least-squares.md)、[古典迭代法](classical-iteration.md)
- 相关：[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)、[奇异值分解与低秩逼近](svd.md)、[特征值问题的数值方法](eigenvalue.md)
