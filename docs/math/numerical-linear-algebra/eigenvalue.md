# 特征值问题的数值方法

求矩阵特征值等价于求特征多项式的根，而五次以上多项式一般没有根式解，因而大型矩阵的特征值与特征向量只能迭代计算。幂法、反幂法分别用矩阵—向量乘法与 LU 分解后的方程组求解提取模最大、模最小（或距位移最近）的特征值；QR 算法先用正交相似把矩阵化为上 Hessenberg 形，再迭代化为实 Schur 形，是计算全部特征值并累积正交特征向量的标准途径；对称矩阵还可利用三对角化、对称 QR 迭代与 Jacobi 旋转。本页最后讨论特征值、特征向量对扰动的灵敏度。

!!! tip "前置与后续"
    前置：[正交变换与 QR 分解](orthogonal-qr.md)、[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)。
    后续：[奇异值分解与低秩逼近](svd.md)、[Krylov 子空间方法与共轭梯度法](krylov-cg.md)。

## 1. 基本概念与相似约化

设 $A\in\mathbb{C}^{n\times n}$，$M^*$ 表示共轭转置（实矩阵时 $M^*=M^T$）。以下用 $\|\cdot\|_2,\|\cdot\|_\infty,\|\cdot\|_F$ 分别表示 2 范数、无穷范数与 Frobenius 范数，$\rho(M)$ 表示谱半径，$\kappa_2(A)=\|A\|_2\|A^{-1}\|_2$ 表示 2 条件数（$A$ 可逆时），$\boldsymbol e_i$ 表示第 $i$ 个单位坐标向量。特征值是特征多项式 $p_A(\lambda)=\det(\lambda I-A)$ 的根；数值算法不展开 $p_A$，而是用相似变换把 $A$ 化为特征值容易读出的标准形，并尽量保持变换的正交性以减少舍入放大。

!!! abstract "定义 1.1（特征值、重数与半单性）"
    若存在 $\lambda\in\mathbb{C}$ 与非零向量 $\boldsymbol{x}\in\mathbb{C}^n$ 使 $A\boldsymbol{x}=\lambda\boldsymbol{x}$，则分别称 $\lambda$ 为特征值、$\boldsymbol{x}$ 为右特征向量；满足 $\boldsymbol{y}^*A=\lambda\boldsymbol{y}^*$ 的 $\boldsymbol{y}$ 称为左特征向量。设 $p_A$ 的不同根为 $\lambda_1,\dots,\lambda_p$，重数为 $n_1,\dots,n_p$，则 $n_i$ 称为**代数重数**，$m_i=n-\operatorname{rank}(\lambda_i I-A)$ 称为**几何重数**，且 $m_i\le n_i$。若 $n_i=m_i$ 则称 $\lambda_i$ 为**半单**特征值；若所有特征值都半单，则称 $A$ 为**非亏损**的，这等价于 $A$ 有 $n$ 个线性无关的特征向量。

数值方法依赖两种标准形。Jordan 形 $P^{-1}AP=\operatorname{diag}(J(\lambda_1),\dots,J(\lambda_r))$ 使用一般相似变换，Jordan 块 $J(\lambda)$ 的主对角元为 $\lambda$、次对角元为 $1$，块结构反映亏损；Schur 形 $U^*AU=T$ 使用酉相似，$T$ 为上三角阵且对角元恰为 $A$ 的特征值。与 Jordan 形相比，Schur 形只用酉（正交）变换，不放大 2 范数与条件数，因而更适合数值计算。

## 2. 幂法与反幂法

幂法只做矩阵—向量乘法，适合大型稀疏矩阵的模最大特征值；反幂法把幂法用于 $(A-\mu I)^{-1}$，在已有特征值近似 $\mu$ 时求对应特征向量，每步只需解一个已经 LU 分解好的方程组。

**算法 2.1（幂法）** 输入 $A$ 与非零初始向量 $\boldsymbol{u}_0$（常取 $\|\boldsymbol{u}_0\|_\infty=1$）。对 $k=1,2,\dots$ 计算 $\boldsymbol{y}_k=A\boldsymbol{u}_{k-1}$，取 $\boldsymbol{y}_k$ 的模最大分量 $\zeta_j^{(k)}$，令 $\mu_k=\zeta_j^{(k)}$、$\boldsymbol{u}_k=\boldsymbol{y}_k/\mu_k$；当 $|\mu_k-\mu_{k-1}|$ 小于给定容差时停止。每步的矩阵—向量乘法约需 $2n^2$ 次运算。

!!! abstract "定理 2.1（幂法的收敛性）"
    设 $A$ 的互异特征值满足 $|\lambda_1|>|\lambda_2|\ge\cdots\ge|\lambda_p|$（$\lambda_1$ 为唯一模最大特征值），且 $\lambda_1$ 半单；若 $\boldsymbol{u}_0$ 在 $\lambda_1$ 的特征子空间上的投影非零，则算法 2.1 产生的 $\boldsymbol{u}_k$ 趋于 $\lambda_1$ 的特征向量，且 $\mu_k\to\lambda_1$。

??? note "证明"
    **要证**：$\boldsymbol{u}_k$ 趋于 $\lambda_1$ 的一个特征向量，且 $\mu_k\to\lambda_1$。

    **已知**：Jordan 分解 $A=X\operatorname{diag}(J_1,\dots,J_p)X^{-1}$ 中，因 $\lambda_1$ 半单有 $J_1=\lambda_1 I_{n_1}$；记 $X=[X_1,\dots,X_p]$，$X^{-1}\boldsymbol{u}_0=(y_1^T,\dots,y_p^T)^T$，投影条件给出 $X_1y_1\ne0$。

    **第一步**：展开

    $$A^k\boldsymbol{u}_0=\lambda_1^k\left(X_1y_1+\sum_{i=2}^p X_i(J_i/\lambda_1)^k y_i\right).$$

    因 $\rho(J_i/\lambda_1)=|\lambda_i|/|\lambda_1|<1$（$i\ge2$），故 $A^k\boldsymbol{u}_0/\lambda_1^k\to X_1y_1\ne0$。

    **第二步**：由 $\boldsymbol{u}_k=A^k\boldsymbol{u}_0/(\mu_k\cdots\mu_1)$ 与 $\|\boldsymbol{u}_k\|_\infty=1$，乘积 $\zeta_k=\mu_k\cdots\mu_1$ 是 $A^k\boldsymbol{u}_0$ 的一个模最大分量，于是 $\zeta_k/\lambda_1^k$ 趋于 $X_1y_1$ 的某个模最大分量 $\zeta$，从而 $\boldsymbol{u}_k\to X_1y_1/\zeta$，其模最大分量为 $1$ 且为 $A$ 的特征向量。再由 $A\boldsymbol{u}_{k-1}=\mu_k\boldsymbol{u}_k$ 取极限得 $\mu_k\to\lambda_1$。

    **结论**：$\boldsymbol{u}_k$ 趋于 $\lambda_1$ 的特征向量，$\mu_k\to\lambda_1$。$\square$

收敛速度由比值 $|\lambda_2/\lambda_1|$ 控制；模最大特征值不唯一或第二特征值接近时收敛很慢。对 $A-\mu I$ 使用幂法即**位移加速**，适当选取 $\mu$ 可让关心的特征值成为模最大。求得单位特征向量 $\boldsymbol{x}_1$ 后，取正交（酉）矩阵 $P$ 使 $P\boldsymbol{x}_1=\boldsymbol{e}_1$，则

$$PAP^*=\begin{pmatrix}\lambda_1&*\\0&B_1\end{pmatrix},$$

其中 $B_1$ 的特征值为 $\lambda_2,\dots,\lambda_n$；对 $B_1$ 重复幂法即**收缩**，可求下一个特征值。

**算法 2.2（带位移的反幂法）** 给定位移 $\mu$ 与初始单位向量 $\boldsymbol{z}_0$；先作 $A-\mu I$ 的 LU 分解，之后对 $k=1,2,\dots$ 解 $(A-\mu I)\boldsymbol{v}_k=\boldsymbol{z}_{k-1}$，并令 $\boldsymbol{z}_k=\boldsymbol{v}_k/\|\boldsymbol{v}_k\|_2$。

!!! abstract "定理 2.2（带位移反幂法的收敛性）"
    设 $A$ 的特征值按重数计为 $\lambda_1,\dots,\lambda_n$，按 $|\lambda_i-\mu|$ 递增排列，且 $0<|\lambda_1-\mu|<|\lambda_2-\mu|\le\cdots\le|\lambda_n-\mu|$。则算法 2.2 产生的 $\boldsymbol{z}_k$ 趋于 $\lambda_1$ 的特征向量，收敛速度由 $|\lambda_1-\mu|/|\lambda_2-\mu|$ 控制。

??? note "证明"
    **要证**：$\boldsymbol{z}_k$ 趋于 $\lambda_1$ 的特征向量，且速度比为 $|\lambda_1-\mu|/|\lambda_2-\mu|$。

    **已知**：$\lambda_1$ 是距 $\mu$ 最近的唯一特征值，故 $\mu$ 不是 $A$ 的特征值、$A-\mu I$ 可逆；$(A-\mu I)^{-1}$ 的特征值为 $1/(\lambda_i-\mu)$。

    **第一步**：模最大的特征值为 $1/(\lambda_1-\mu)$，且因 $|\lambda_1-\mu|$ 最小且唯一而为单特征值，故半单。

    **第二步**：由 $(A-\mu I)\boldsymbol{v}_k=\boldsymbol{z}_{k-1}$ 得 $\boldsymbol{v}_k=(A-\mu I)^{-1}\boldsymbol{z}_{k-1}$，其归一化步骤正是以 $(A-\mu I)^{-1}$ 为迭代矩阵的幂法。应用定理 2.1 得 $\boldsymbol{z}_k$ 趋于 $\lambda_1$ 的特征向量，速度比为 $\frac{|\lambda_2-\mu|^{-1}}{|\lambda_1-\mu|^{-1}}=\frac{|\lambda_1-\mu|}{|\lambda_2-\mu|}$。

    **结论**：结论成立。$\square$

位移 $\mu$ 越接近 $\lambda_1$ 收敛越快；即使 $A-\mu I$ 接近奇异，只要 $\mu$ 已有足够精度，一次反幂迭代就可能给出很好的特征向量方向。LU 分解只需做一次，代价约 $\frac{2}{3}n^3$ 次运算；此后每步解两个三角形方程组，约 $n^2$ 次乘加。

## 3. Hessenberg 化与 QR 基本迭代

QR 迭代用正交相似变换 $A_{m-1}=Q_mR_m$、$A_m=R_mQ_m$ 逐步把矩阵化为上三角，其中 $Q_m$ 正交、$R_m$ 上三角且对角元取正（以保证 QR 分解唯一）。直接对一般矩阵每步需作 $n$ 阶 QR 分解，运算量主项为 $\frac{4}{3}n^3$；故先一次性作正交相似化为上 Hessenberg 形，此后每步只需 $O(n^2)$。

!!! abstract "定义 3.1（上 Hessenberg 形）"
    若 $H=[h_{ij}]\in\mathbb{R}^{n\times n}$ 满足 $h_{ij}=0$（$i>j+1$），则称 $H$ 为**上 Hessenberg 矩阵**；若还满足 $h_{i+1,i}\ne0$（$i=1,\dots,n-1$），则称其**不可约**。

**算法 3.1（Householder 上 Hessenberg 化）** 对 $k=1,\dots,n-2$，取 $H_k=\operatorname{diag}(I_k,\widetilde H_k)$，其中 $\widetilde H_k$ 是 $n-k$ 阶 Householder 变换，作用在第 $k+1,\dots,n$ 个分量上，使 $H_kAH_k$ 的第 $k+1$ 列在第 $k+2$ 行以下为零；逐次作相似更新得 $Q_0=H_1\cdots H_{n-2}$ 与上 Hessenberg 阵 $H=Q_0^TAQ_0$。运算量主项为 $\frac{10}{3}n^3$，累积 $Q_0$ 另加 $\frac{4}{3}n^3$；用 Givens 旋转实现约多一倍，而列主元 Gauss 化虽省却破坏正交性、数值上不稳定。

**算法 3.2（QR 基本迭代）** 输入 $A_0=A$；对 $m=1,2,\dots$ 作 QR 分解 $A_{m-1}=Q_mR_m$，令 $A_m=R_mQ_m$，直至次对角元满足收敛准则。

!!! abstract "定理 3.1（QR 基本迭代的收敛性）"
    设 $A$ 的特征值满足 $|\lambda_1|>|\lambda_2|>\cdots>|\lambda_n|>0$，$Y$ 的行向量为左特征向量，满足 $YA=\Lambda Y$，$\Lambda=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$。若 $Y$ 有 LU 分解 $Y=LU$（$L$ 为单位下三角、$U$ 为上三角），则算法 3.2 产生的 $A_m=[\alpha_{ij}^{(m)}]$ 的对角线以下元素趋于零，且 $\alpha_{ii}^{(m)}\to\lambda_i$。

??? note "证明"
    **要证**：$A_m$ 的对角线以下元素趋于 $0$，且 $\alpha_{ii}^{(m)}\to\lambda_i$。

    **已知**：$|\lambda_1|>\cdots>|\lambda_n|>0$；$Y=LU$，$L$ 为单位下三角阵、$U$ 为上三角阵；记 $\Lambda=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$、$X=Y^{-1}$，则 $A=X\Lambda Y$。

    **第一步**：$A^m=X\Lambda^mLU=X(I+E_m)\Lambda^mU$，其中 $I+E_m=\Lambda^mL\Lambda^{-m}$。由于 $i>j$ 时 $|\lambda_i|<|\lambda_j|$，$(E_m)_{ij}=l_{ij}(\lambda_i/\lambda_j)^m\to0$，故 $E_m\to0$。

    **第二步**：写 $X=QR$（$R$ 上三角且对角元为正），则 $A^m=Q(I+RE_mR^{-1})(R\Lambda^mU)$。令 $I+RE_mR^{-1}=\widehat Q_m\widehat R_m$ 为其对角元为正的 QR 分解，则 $\widehat Q_m\to I$、$\widehat R_m\to I$。追踪 $A^m$ 两种 QR 分解中对角元符号的差异，由 $A^m=\widetilde Q_m\widetilde R_m$ 的唯一性得

    $$A_m=D_2^*(D_1^*)^m\widehat Q_m^*(R\Lambda R^{-1})\widehat Q_mD_1^mD_2,$$

    其中 $D_1=\operatorname{diag}(\lambda_i/|\lambda_i|)$，$D_2=\operatorname{diag}(u_{ii}/|u_{ii}|)$，$u_{ii}$ 为 $U$ 的对角元。

    **第三步**：$R\Lambda R^{-1}$ 为上三角阵，故 $\widehat Q_m^*(R\Lambda R^{-1})\widehat Q_m$ 的下三角元趋于零，乘上模为 $1$ 的对角元因子后仍有 $A_m$ 的对角线以下元素趋于零。$A_m$ 的第 $i$ 个对角元趋于 $(|u_{ii}|/u_{ii})(|\lambda_i|/\lambda_i)^m\lambda_i(\lambda_i/|\lambda_i|)^m(u_{ii}/|u_{ii}|)=\lambda_i$。

    **结论**：对角线以下元素趋于零，对角元收敛到 $\lambda_i$。$\square$

注意 $A_m$ 的上三角部分不一定收敛，因为 $D_1^m$ 的相位会振荡；实际只利用对角元与次对角元的收敛性。

!!! abstract "定理 3.2（不可约上 Hessenberg 分解的唯一性）"
    设 $U^TAU=H$、$V^TAV=G$ 都是上 Hessenberg 分解，$U,V$ 正交且第一列 $U\boldsymbol e_1=V\boldsymbol e_1$，$H$ 不可约。则存在对角元为 $\pm1$ 的对角矩阵 $D$，使 $U=VD$、$H=DGD$。

??? note "证明"
    **要证**：$U=VD$、$H=DGD$，其中 $D$ 为对角元 $\pm1$ 的对角矩阵。

    **已知**：$U,V$ 正交，记 $\boldsymbol u_j=U\boldsymbol e_j$、$\boldsymbol v_j=V\boldsymbol e_j$；$\boldsymbol u_1=\boldsymbol v_1$；$H=U^TAU$、$G=V^TAV$ 为上 Hessenberg 形且 $H$ 不可约。

    **第一步**：由 $H=U^TAU$ 得 $A\boldsymbol u_j=U H\boldsymbol e_j=\sum_{i=1}^{j+1}h_{ij}\boldsymbol u_i$，且 $h_{j+1,j}\ne0$。故 $\boldsymbol u_{j+1}$ 是 $A\boldsymbol u_j$ 在 $\operatorname{span}\{\boldsymbol u_1,\dots,\boldsymbol u_j\}$ 的正交补上投影的单位向量，只差一个符号。

    **第二步**：对 $j=1,\dots,n-1$ 归纳。若 $\boldsymbol u_i=\pm\boldsymbol v_i$（$i\le j$），则两组前 $j$ 列张成同一子空间；由 $G$ 的上 Hessenberg 形，$A\boldsymbol v_j\in\operatorname{span}\{\boldsymbol v_1,\dots,\boldsymbol v_{j+1}\}$，且 $H$ 不可约保证其在 $\operatorname{span}\{\boldsymbol v_1,\dots,\boldsymbol v_j\}$ 外有非零投影，于是 $\boldsymbol u_{j+1}=\pm\boldsymbol v_{j+1}$。逐列得 $U=VD$，代回得 $H=DGD$。$\square$

## 4. 位移 QR、实 Schur 形与隐式算法

基本 QR 迭代线性收敛且每步需完整 QR 分解；实际用位移加速，并用双重步位移在实数域内处理复特征值。实矩阵的迭代极限是实 Schur 形：正交矩阵 $Q$ 使 $Q^TAQ$ 为块上三角阵，对角块为 $1\times1$ 实块或 $2\times2$ 实块，每个 $2\times2$ 块有一对复共轭特征值。

对上 Hessenberg 阵 $H_m=[h_{ij}^{(m)}]$，带位移迭代为

$$H_m-\mu_mI=Q_mR_m,\qquad H_{m+1}=R_mQ_m+\mu_mI.$$

取 $\mu_m=h_{nn}^{(m)}$ 时，若 $\varepsilon=h_{n,n-1}^{(m)}$ 很小，尾部的 $2\times2$ 块在前 $n-2$ 个 Givens 旋转后化为 $\begin{pmatrix}\alpha&\beta\\\varepsilon&0\end{pmatrix}$；最后一个旋转取 $c=\alpha/\sigma$、$s=\varepsilon/\sigma$、$\sigma=\sqrt{\alpha^2+\varepsilon^2}$，于是

$$h_{n,n-1}^{(m+1)}=-s^2\beta=-\frac{\beta\varepsilon^2}{\sigma^2}=O(\varepsilon^2),$$

故渐近收敛速度从线性升为二次。实矩阵有复特征值时实位移不能加速；此时取尾部 $2\times2$ 块

$$G=\begin{pmatrix}h_{n-1,n-1}&h_{n-1,n}\\h_{n,n-1}&h_{nn}\end{pmatrix}$$

的两个共轭特征值 $\mu_1,\mu_2$ 连续作两次位移，合并得 $M=(H-\mu_1I)(H-\mu_2I)=H^2-sH+tI$，其中 $s=\mu_1+\mu_2=h_{n-1,n-1}+h_{nn}$、$t=\mu_1\mu_2=\det G$（此处 $H$ 略去上标 $m$）。当 $\mu_1,\mu_2$ 均非 $H$ 的特征值时，两次 QR 分解的对角元取正后所得正交因子记为 $Q$，结果记为 $H_2=Q^THQ$，则 $Q$ 与 $H_2$ 均为实矩阵；由定理 3.2，$H_2$ 由 $Q\boldsymbol e_1$ 决定，故只需用 $3\times3$ Householder 变换把

$$M\boldsymbol e_1=(\xi_1,\xi_2,\xi_3,0,\dots,0)^T$$

化为 $\eta\boldsymbol e_1$，再按上 Hessenberg 形逐列追逐，总代价 $O(n^2)$，其中

$$\xi_1=h_{11}^2+h_{12}h_{21}-sh_{11}+t,\quad\xi_2=h_{21}(h_{11}+h_{22}-s),\quad\xi_3=h_{21}h_{32}.$$

**算法 4.1（隐式双重步位移 QR）** 先用算法 3.1 得 $H=Q_0^TAQ_0$ 并令 $Q=Q_0$；反复执行：把满足

$$|h_{i,i-1}|\le(|h_{ii}|+|h_{i-1,i-1}|)u$$

的次对角元置零（$u$ 为机器精度），把 $H$ 分成对角块与不可约 Hessenberg 块；对尾部不可约块取 $s,t$ 并按上述追逐得到 $H_2=Q_2^THQ_2$（$Q_2$ 为追逐产生的正交矩阵），同时累积 $Q\leftarrow QQ_2$，直至所有块为 $1\times1$ 或 $2\times2$。平均每分离一个 $1\times1$ 或 $2\times2$ 块约需两次迭代；只求特征值约需 $10n^3$ 次运算，同时累积 $Q$ 约需 $25n^3$ 次。最终得到的块上三角阵 $\widehat T$ 满足 $Q^T(A+E)Q=\widehat T$、$\|E\|_2\approx\|A\|_2u$。

## 5. 对称矩阵的 QR 方法与 Jacobi 方法

对称矩阵的特征值全为实数、特征向量可取标准正交基；Householder 上 Hessenberg 化自动变成三对角化，QR 迭代只需单步位移。另有 Jacobi 旋转方法；这里的 **Jacobi 方法**指特征值旋转方法，与求解线性方程组的 [古典迭代法](classical-iteration.md) 中的 Jacobi 迭代不同，不得混称。

设 $A\in\mathbb{R}^{n\times n}$ 对称，则存在正交矩阵 $Q$ 使 $A=Q\Lambda Q^T$，其中 $\Lambda=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$ 为实对角阵；若 $\lambda_1\ge\cdots\ge\lambda_n$，则

$$\lambda_i=\max_{\dim\mathcal X=i}\min_{\boldsymbol x\in\mathcal X\setminus\{0\}}\frac{\boldsymbol x^TA\boldsymbol x}{\boldsymbol x^T\boldsymbol x}=\min_{\dim\mathcal X=n-i+1}\max_{\boldsymbol x\in\mathcal X\setminus\{0\}}\frac{\boldsymbol x^TA\boldsymbol x}{\boldsymbol x^T\boldsymbol x},$$

其中 $\mathcal X$ 取遍 $\mathbb{R}^n$ 的 $i$ 维（或 $n-i+1$ 维）子空间。Hermite 矩阵也有同样的谱分解与极小极大刻画（把 $^T$ 换为 $^*$）。

由算法 3.1 对对称矩阵作上 Hessenberg 化，所得 $Q^TAQ$ 既对称又是上 Hessenberg 形，因而是对称三对角矩阵；主对角元记为 $\alpha_i$、次对角元记为 $\beta_i$。三对角化的运算量主项为 $\frac{4}{3}n^3$，累积 $Q$ 另加 $\frac{4}{3}n^3$。对三对角矩阵 $T=[t_{ij}]$ 作单步隐式 QR 迭代常用 **Wilkinson 位移**

$$\mu=\alpha_n+\delta-\operatorname{sgn}(\delta)\sqrt{\delta^2+\beta_{n-1}^2},\qquad\delta=\frac{\alpha_{n-1}-\alpha_n}{2}.$$

每步只需 $n-1$ 个 Givens 旋转，代价约 $10n$，特征值渐近三次收敛。完整算法先三对角化，再按

$$|t_{i+1,i}|\le(|t_{ii}|+|t_{i+1,i+1}|)u$$

收缩后作隐式对称 QR 迭代；只求特征值平均约 $\frac{4}{3}n^3$ 次运算，同时求特征向量约 $9n^3$ 次。记计算得到的特征值为 $\widetilde\lambda_i$，误差分析给出 $|\lambda_i-\widetilde\lambda_i|\approx\|A\|_2u$，但特征向量的精度取决于特征值间隙。

**Jacobi 旋转** 取 $p<q$，令

$$J(p,q,\theta)=I+(\cos\theta-1)(\boldsymbol e_p\boldsymbol e_p^T+\boldsymbol e_q\boldsymbol e_q^T)+\sin\theta(\boldsymbol e_p\boldsymbol e_q^T-\boldsymbol e_q\boldsymbol e_p^T).$$

记 $c=\cos\theta$、$s=\sin\theta$，对当前对称阵 $A=[\alpha_{ij}]$ 取 $t=\tan\theta$ 为 $t^2+2\tau t-1=0$ 中绝对值较小的根，其中 $\tau=(\alpha_{qq}-\alpha_{pp})/(2\alpha_{pq})$；即（约定 $\operatorname{sgn}(0)=1$；$\alpha_{pq}=0$ 时取 $c=1,s=0$）

$$t=\frac{\operatorname{sgn}(\tau)}{|\tau|+\sqrt{1+\tau^2}},\qquad c=\frac{1}{\sqrt{1+t^2}},\qquad s=tc.$$

则 $B=J^TAJ$ 的 $(p,q)$ 元为零，且 $|t|\le1$、$|\theta|\le\pi/4$。每步只改动第 $p,q$ 行与列，约 $4n$ 次乘加。

!!! abstract "定理 5.1（经典 Jacobi 方法的收敛性）"
    设 $A$ 对称，$A_0=A$，$A_k$ 由每步选取 $|\alpha_{pq}|=\max_{i<j}|\alpha_{ij}|$ 的 Jacobi 旋转产生。则存在 $A$ 的特征值的一个排列 $\lambda_1,\dots,\lambda_n$，使 $\lim_{k\to\infty}A_k=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$。

??? note "证明"
    **要证**：非对角范数 $E(A_k)\to0$，且对角元按特征值重数收敛到特征值的一个排列。

    **已知**：$E(A)=(\|A\|_F^2-\sum_i\alpha_{ii}^2)^{1/2}$；一次 Jacobi 旋转满足 $E(B)^2=E(A)^2-2|\alpha_{pq}|^2$；每步取模最大的非对角元；旋转是正交相似，故 $A_k$ 与 $A$ 的特征多项式相同；记 $N=n(n-1)/2$。

    **第一步**：由 $E(A_{k-1})^2\le 2N|\alpha_{pq}^{(k-1)}|^2$ 得 $E(A_k)^2\le(1-1/N)E(A_{k-1})^2$，故 $E(A_k)\to0$。

    **第二步**：由旋转公式 $|t|\le1$ 得 $|\alpha_{pp}^{(k+1)}-\alpha_{pp}^{(k)}|=|t||\alpha_{pq}^{(k)}|\le|\alpha_{pq}^{(k)}|$；而 $|\alpha_{pq}^{(k)}|\le E(A_k)/\sqrt{2}$ 且 $E(A_k)$ 按几何级数趋于零，故各对角元序列收敛，记极限为 $\ell_1,\dots,\ell_n$。

    **第三步**：由 $E(A_k)\to0$ 得 $A_k\to\operatorname{diag}(\ell_1,\dots,\ell_n)$；又旋转保持特征多项式，取极限得 $\prod_i(\lambda-\ell_i)=p_A(\lambda)$，故 $\{\ell_i\}$ 是 $A$ 的特征值（按重数）。取相应排列即得结论。$\square$

经典 Jacobi 每步要比较 $O(n^2)$ 个元素找最大元；实用多采用**循环 Jacobi**，按固定顺序 $(1,2),(1,3),\dots,(1,n),(2,3),\dots,(n-1,n)$ 扫描，每轮 $n(n-1)/2$ 次旋转，渐近二次收敛。**过关 Jacobi** 只对模超过阈值 $\delta_k$ 的非对角元旋转，取 $\delta_0=E(A)$、$\delta_k=\delta_{k-1}/\sigma$（$\sigma\ge n$）。Jacobi 方法便于累积 $Q_k=J_1\cdots J_k$ 得到正交特征向量，也便于并行：一轮中互不重叠的 $(p,q)$ 可同时旋转。

对指定特征值，还可对实数 $\mu$ 把三对角阵的顺序主子式写成 $p_0\equiv1$、$p_1=\alpha_1-\mu$、$p_i=(\alpha_i-\mu)p_{i-1}-\beta_i^2p_{i-2}$，在 $\mu$ 处该序列的变号数恰是小于 $\mu$ 的特征值个数，据此二分锁定任一特征值，再用反幂法求特征向量；分而治之法把三对角阵分割为两块加秩一修正并联立求解，便于并行。

## 6. 特征值扰动与灵敏度

计算与舍入误差相当于对矩阵施加小扰动 $E$。判断算出的特征值是否可信，需要估计 $A+E$ 的特征值、特征向量相对 $A$ 的变化。

!!! abstract "定理 6.1（非对称特征值的条件数）"
    设 $\lambda$ 是 $A$ 的单特征值，$\boldsymbol x$ 是对应的单位右特征向量，$\boldsymbol y$ 是左特征向量并归一化 $\boldsymbol y^*\boldsymbol x=1$。若 $\|E\|_2=\varepsilon$ 充分小，则 $A+E$ 中存在靠近 $\lambda$ 的特征值 $\widetilde\lambda$，满足

    $$|\widetilde\lambda-\lambda|\le\kappa(\lambda)\varepsilon+O(\varepsilon^2),\qquad\kappa(\lambda)=\|\boldsymbol y\|_2.$$

??? note "证明"
    **要证**：$|\widetilde\lambda-\lambda|\le\|\boldsymbol y\|_2\varepsilon+O(\varepsilon^2)$。

    **已知**：$A\boldsymbol x=\lambda\boldsymbol x$、$\boldsymbol y^*A=\lambda\boldsymbol y^*$、$\boldsymbol y^*\boldsymbol x=1$、$\|\boldsymbol x\|_2=1$；令 $A(t)=A+tE$，其靠近 $\lambda$ 的特征值 $\lambda(t)$ 与特征向量 $\boldsymbol x(t)$ 在 $t=0$ 附近解析，且 $\lambda(0)=\lambda$、$\boldsymbol x(0)=\boldsymbol x$。

    **第一步**：对 $A(t)\boldsymbol x(t)=\lambda(t)\boldsymbol x(t)$ 关于 $t$ 求导并左乘 $\boldsymbol y^*$，利用 $\boldsymbol y^*A=\lambda\boldsymbol y^*$ 得 $\lambda'(0)=\boldsymbol y^*E\boldsymbol x/(\boldsymbol y^*\boldsymbol x)=\boldsymbol y^*E\boldsymbol x$。

    **第二步**：$|\lambda'(0)|\le\|\boldsymbol y\|_2\|\boldsymbol x\|_2\|E\|_2=\kappa(\lambda)\varepsilon$；由 $\lambda(t)=\lambda+t\lambda'(0)+O(t^2)$ 取 $t=1$ 得结论。

    **结论**：$|\widetilde\lambda-\lambda|\le\kappa(\lambda)\varepsilon+O(\varepsilon^2)$。$\square$

非正规矩阵可能非常敏感：亏损或接近亏损时左右特征向量近乎正交，条件数可以非常大，扰动可使重特征值分裂为 $O(\sqrt{\varepsilon})$；此时定理 6.1 的单特征值条件不成立，因此计算时应检查残量 $\|A\boldsymbol x-\lambda\boldsymbol x\|_2$ 与条件数。

!!! abstract "定理 6.2（Weyl 扰动定理）"
    设 $A,B$ 为 $n$ 阶 Hermite 矩阵（即 $A^*=A$、$B^*=B$），特征值分别为 $\lambda_1\ge\cdots\ge\lambda_n$ 与 $\mu_1\ge\cdots\ge\mu_n$，则 $|\lambda_i-\mu_i|\le\|A-B\|_2$（$i=1,\dots,n$）。

??? note "证明"
    **要证**：$|\lambda_i-\mu_i|\le\|A-B\|_2$ 对 $i=1,\dots,n$ 成立。

    **已知**：$A,B$ 为 Hermite 矩阵，特征值按降序排列；Hermite 矩阵满足第 5 节的极小极大刻画（$^T$ 换为 $^*$）。

    **第一步**：对任意非零 $\boldsymbol x$，有 $|\boldsymbol x^*(A-B)\boldsymbol x|\le\|A-B\|_2\boldsymbol x^*\boldsymbol x$，故

    $$\frac{\boldsymbol x^*B\boldsymbol x}{\boldsymbol x^*\boldsymbol x}\le\frac{\boldsymbol x^*A\boldsymbol x}{\boldsymbol x^*\boldsymbol x}+\|A-B\|_2.$$

    **第二步**：对每个 $i$ 维子空间先取极小、再在 $i$ 维子空间上取极大，得 $\mu_i\le\lambda_i+\|A-B\|_2$；交换 $A$ 与 $B$ 得反向不等式。

    **结论**：$|\lambda_i-\mu_i|\le\|A-B\|_2$。$\square$

对称矩阵的特征值总是良态的（定理 6.2），但特征向量的稳定性取决于相应特征值与其他特征值的间隙；间隙越小，特征向量越不稳定。非对称矩阵若亏损或接近亏损，特征值与特征向量都可能高度病态，因此计算时应同时检查残量与条件数。

## 例题

!!! example "例 7.1（幂法两步）"
    设 $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$，$\boldsymbol u_0=(1,0)^T$，用模最大分量归一化计算幂法前两步。

??? note "解答"
    **解**：$\boldsymbol y_1=A\boldsymbol u_0=(2,1)^T$，模最大分量为 $2$，故 $\mu_1=2$、$\boldsymbol u_1=(1,1/2)^T$。再算 $\boldsymbol y_2=A\boldsymbol u_1=(5/2,2)^T$，模最大分量为 $5/2$，故 $\mu_2=5/2$、$\boldsymbol u_2=(1,4/5)^T$。$A$ 的特征值为 $3,1$，收敛比 $|\lambda_2/\lambda_1|=1/3$，继续迭代有 $\mu_k\to3$。

!!! example "例 7.2（Jordan 块的扰动敏感性）"
    设 $A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$，取扰动 $E=\begin{pmatrix}0&0\\\varepsilon&0\end{pmatrix}$，其中 $\varepsilon=u=10^{-16}$ 为双精度机器精度。求 $A+E$ 的特征值与偏移量。

??? note "解答"
    **解**：$A+E=\begin{pmatrix}1&1\\\varepsilon&1\end{pmatrix}$，特征多项式为 $(1-\lambda)^2-\varepsilon=0$，故特征值为 $1\pm\sqrt{\varepsilon}=1\pm10^{-8}$。数据扰动的量级为 $10^{-16}$，特征值偏移却为 $10^{-8}$，放大了约 $10^8$ 倍。$A$ 的特征值 $1$ 代数重数为 $2$、几何重数为 $1$，是亏损矩阵；定理 6.1 只适用于单特征值，此处扰动使重特征值分裂为 $\pm\sqrt{\varepsilon}$，说明亏损矩阵的特征值问题可以病态到没有线性扰动界。

## 习题

1. 设 $A=\begin{pmatrix}\alpha&\gamma\\0&\beta\end{pmatrix}$，$\alpha\ne\beta$。求特征值 $\alpha,\beta$ 的条件数（按定理 6.1 的定义，左右特征向量归一化使 $\boldsymbol y^*\boldsymbol x=1$）。
2. 证明：若 $H$ 为上 Hessenberg 阵，则一次 QR 迭代得到的 $\widetilde H$ 仍为上 Hessenberg 阵。

??? note "习题答案"
    **1.** 对 $\lambda=\alpha$，单位右特征向量为 $\boldsymbol x=(1,0)^T$，由 $\boldsymbol y^TA=\alpha\boldsymbol y^T$ 得 $\boldsymbol y=(1,\gamma/(\alpha-\beta))^T$ 且 $\boldsymbol y^T\boldsymbol x=1$，故 $\kappa(\alpha)=\sqrt{1+|\gamma/(\alpha-\beta)|^2}$。对 $\lambda=\beta$，单位右特征向量为

    $$\boldsymbol x=\frac{1}{\sqrt{1+|\gamma/(\alpha-\beta)|^2}}\begin{pmatrix}-\gamma/(\alpha-\beta)\\1\end{pmatrix},$$

    左特征向量 $(0,1)^T$ 需放大 $\sqrt{1+|\gamma/(\alpha-\beta)|^2}$ 倍才满足 $\boldsymbol y^T\boldsymbol x=1$，故 $\kappa(\beta)=\sqrt{1+|\gamma/(\alpha-\beta)|^2}$，两者相同。

    **2.** 由 $H=QR$ 得 $Q=HR^{-1}$；因 $R^{-1}$ 为上三角阵，$Q$ 的第 $j$ 列是 $H$ 前 $j$ 列的线性组合，故 $Q$ 的第 $j$ 列在第 $j+1$ 行以下为零，即 $Q$ 也是上 Hessenberg 阵。于是 $(RQ)_{ij}=\sum_l R_{il}Q_{lj}$，非零项要求 $l\ge i$ 且 $l\le j+1$，因此 $i>j+1$ 时 $(RQ)_{ij}=0$，$\widetilde H=RQ$ 仍为上 Hessenberg 阵。

## 相关页面

- 先修：[向量范数与矩阵范数](norms.md)、[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)、[正交变换与 QR 分解](orthogonal-qr.md)、[特征值与上三角化](../linear-algebra/axler-eigenvalues.md)
- 后续：[奇异值分解与低秩逼近](svd.md)
- 相关：[Krylov 子空间方法与共轭梯度法](krylov-cg.md)、[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)、[图矩阵与图空间](../graph/graph-matrix.md)
