# 特征值问题的数值方法

求矩阵的特征值与特征向量，本质上是求特征多项式的根，而五次以上多项式一般没有根式解，所以数值方法只能是迭代的。幂法、反幂法分别用矩阵—向量乘法与线性方程组求解提取模最大、模最小的特征值；QR 方法通过正交相似变换把矩阵逐步化为上三角或拟上三角形式，是计算全部特征值的标准途径；对称矩阵还可利用三对角化、对称 QR 迭代与 Jacobi 旋转。本页最后讨论特征值、特征向量对扰动的敏感性。

!!! tip "前置与后续"
    前置：[正交变换与 QR 分解](orthogonal-qr.md)、[向量范数与矩阵范数](norms.md)、[线性代数：特征值与特征向量](../linear-algebra/axler-eigenvalues.md)。后续：[奇异值分解与低秩逼近](svd.md)、[Krylov 子空间方法与共轭梯度法](krylov-cg.md)；谱方法的应用见[图矩阵与图空间](../../graph/graph-matrix.md)。

## 1. 基本概念与相似约化

特征值是特征多项式 $\det(\lambda I-A)=0$ 的根，代数重数与几何重数刻画重根的分裂方式。数值方法不展开多项式，而是用相似变换把 $A$ 化到特征值易读的形式，并尽量保持变换的正交性。

!!! abstract "定义 1.1（特征值、重数与半单性）"
    若存在 $\lambda\in\mathbb{C}$ 与非零 $\boldsymbol{x}\in\mathbb{C}^n$ 使 $A\boldsymbol{x}=\lambda\boldsymbol{x}$，则分别称它们为特征值与特征向量。设 $p_A(\lambda)=\det(\lambda I-A)$ 的不同根为 $\lambda_1,\dots,\lambda_p$，对应指数为 $n_1,\dots,n_p$，则 $n_i$ 为**代数重数**，$m_i=n-\operatorname{rank}(\lambda_i I-A)$ 为**几何重数**，且 $m_i\le n_i$。若 $n_i=m_i$，则称 $\lambda_i$ 为**半单**特征值；若所有特征值都半单，则称 $A$ 为**非亏损**的，这等价于 $A$ 有 $n$ 个线性无关的特征向量。

!!! abstract "定理 1.1（Jordan 标准形与 Schur 分解）"
    Jordan：存在非奇异矩阵 $P$ 使 $P^{-1}AP=\operatorname{diag}(J(\lambda_1),\dots,J(\lambda_r))$，其中 $J(\lambda_i)$ 是主对角元为 $\lambda_i$、次对角元为 $1$ 的若干 Jordan 块之直和。Schur：存在酉矩阵 $U$ 使 $U^*AU=T$ 为上三角矩阵，$T$ 的对角元恰为 $A$ 的特征值，且排列次序可预先指定。

Jordan 形用一般相似变换，块结构反映亏损；Schur 形只用酉相似，虽仅保证上三角，却保证 2 范数与条件数不被放大。实际算法多追求酉相似下的中间形式，例如上 Hessenberg 形与实 Schur 形。

!!! abstract "定理 1.2（Gerschgorin 圆盘）"
    设 $A=[a_{ij}]\in\mathbb{C}^{n\times n}$，令 $G_i(A)=\{z\in\mathbb{C}\colon |z-a_{ii}|\le\sum_{j\ne i}|a_{ij}|\}$，则 $\lambda(A)\subset\bigcup_{i=1}^{n}G_i(A)$。若某个圆盘与其余圆盘互不相交，则它恰含一个特征值。

Gerschgorin 圆盘给出特征值位置的廉价界，也可用于检查 QR 迭代中的位移是否落在合理区域。

## 2. 幂法与反幂法

幂法只做矩阵—向量乘法，适合大型稀疏矩阵的模最大特征值；反幂法把幂法用于 $(A-\mu I)^{-1}$，在已知特征值近似值后求对应特征向量。

!!! abstract "定义 2.1（幂法）"
    取初始向量 $\boldsymbol{u}_0\ne\boldsymbol{0}$（通常令 $\|\boldsymbol{u}_0\|_\infty=1$），迭代

    $$\boldsymbol{y}_k=A\boldsymbol{u}_{k-1},\qquad \mu_k=\zeta_j^{(k)},\qquad \boldsymbol{u}_k=\boldsymbol{y}_k/\mu_k,$$

    其中 $\zeta_j^{(k)}$ 是 $\boldsymbol{y}_k$ 的模最大分量。

!!! abstract "定理 2.1（幂法的收敛性）"
    设 $A$ 有 $p$ 个互异特征值，$|\lambda_1|>|\lambda_2|\ge\cdots\ge|\lambda_p|$，且 $\lambda_1$ 半单。若 $\boldsymbol{u}_0$ 在 $\lambda_1$ 的特征子空间上的投影非零，则幂法产生的 $\boldsymbol{u}_k$ 收敛到 $\lambda_1$ 的一个特征向量，且 $\mu_k\to\lambda_1$。

??? note "证明"
    **要证**：$\boldsymbol{u}_k$ 收敛到 $\lambda_1$ 的特征向量，且 $\mu_k\to\lambda_1$。

    **已知**：$A=X\operatorname{diag}(J_1,\dots,J_p)X^{-1}$ 为 Jordan 分解，$\lambda_1$ 半单故 $J_1=\lambda_1 I_{n_1}$；记 $X=[X_1,\dots,X_p]$，$X^{-1}\boldsymbol{u}_0=(y_1^T,\dots,y_p^T)^T$，且 $X_1y_1\ne0$。

    **第一步**：展开 $A^k\boldsymbol{u}_0=\lambda_1^k\big(X_1y_1+\sum_{i=2}^p X_i(J_i/\lambda_1)^k y_i\big)$。由于 $\rho(J_i/\lambda_1)=|\lambda_i|/|\lambda_1|<1$（$i\ge2$），故 $A^k\boldsymbol{u}_0/\lambda_1^k\to X_1y_1\ne0$。

    **第二步**：由 $\boldsymbol{u}_k=A^k\boldsymbol{u}_0/(\mu_k\cdots\mu_1)$ 与 $\|\boldsymbol{u}_k\|_\infty=1$，乘积 $\zeta_k=\mu_k\cdots\mu_1$ 是 $A^k\boldsymbol{u}_0$ 的模最大分量，于是 $\zeta_k/\lambda_1^k$ 收敛到 $X_1y_1$ 的某一模最大分量 $\zeta$，从而 $\boldsymbol{u}_k\to X_1y_1/\zeta$。该极限的模最大分量为 $1$，并与 $A$ 的特征向量共线；又 $A\boldsymbol{u}_{k-1}=\mu_k\boldsymbol{u}_k$，取极限得 $\mu_k\to\lambda_1$。

    **结论**：$\boldsymbol{u}_k$ 收敛到 $\lambda_1$ 的单位模最大分量特征向量，$\mu_k\to\lambda_1$。$\square$

收敛速度由 $|\lambda_2/\lambda_1|$ 决定，两个模最大特征值接近时收敛很慢。对 $A-\mu I$ 使用幂法即**位移加速**，适当选取 $\mu$ 可让关心的特征值成为模最大；例如最大特征值为 $\pm3$ 时取 $\mu=3$，迭代会转到 $-3$ 的特征向量。求得 $\lambda_1,\boldsymbol{x}_1$ 后，取酉矩阵 $P$ 使 $P\boldsymbol{x}_1=\alpha\boldsymbol{e}_1$，则

$$PAP^*=\begin{pmatrix}\lambda_1& *\\ 0&B_1\end{pmatrix},$$

其中 $B_1$ 的特征值为 $\lambda_2,\dots,\lambda_n$；对 $B_1$ 重复幂法即可求下一个特征值，这称为**收缩**。

!!! abstract "定理 2.2（带位移的反幂法）"
    给定位移 $\mu$，迭代 $(A-\mu I)\boldsymbol{v}_k=\boldsymbol{z}_{k-1}$、$\boldsymbol{z}_k=\boldsymbol{v}_k/\|\boldsymbol{v}_k\|_2$。若 $0<|\lambda_1-\mu|<|\lambda_2-\mu|\le\cdots\le|\lambda_n-\mu|$，则 $\boldsymbol{z}_k$ 收敛到 $\lambda_1$ 的特征向量，速度由 $|\lambda_1-\mu|/|\lambda_2-\mu|$ 决定。

每步都解同一系数矩阵的线性方程组，故可先作列主元 LU 分解，此后每步只解两个三角形方程组；实际计算时用 $\|\cdot\|_\infty$ 归一化。$\mu$ 越靠近特征值收敛越快，$A-\mu I$ 接近奇异也不妨碍：求解误差主要落在 $\operatorname{span}\{\boldsymbol{x}\}$ 方向，而在正交补方向的误差由 $\operatorname{cond}(\boldsymbol{x})$ 控制，因此一次迭代就可能得到很好的特征向量方向。

若存在 $\|E\|_2=O(\mathbf{u})$ 使 $\det(A+E-\mu I)=0$，称 $\mu$ 为达到机器精度的近似特征值；若存在 $\|F\|_2=O(\mathbf{u})$ 使 $\boldsymbol{x}$ 是 $A+F$ 的特征向量，则称 $\boldsymbol{x}$ 为达到机器精度的近似特征向量。若 $\mu$ 已达到机器精度，取单位向量 $\boldsymbol{y}$ 使 $(A+E-\mu I)\boldsymbol{y}=0$，则 $(A+E)\boldsymbol{y}=\mu\boldsymbol{y}$；取 $\boldsymbol{z}_0=(A-\mu I)\boldsymbol{y}$ 时，反幂法在精确算术下一步就返回 $\boldsymbol{y}$。

## 3. Hessenberg 化与 QR 基本迭代

QR 迭代把 $A$ 逐步正交相似于上三角阵；直接对一般矩阵每步需 $O(n^3)$，标准做法是先作一次上 Hessenberg 化，使后续每步降至 $O(n^2)$。以下约定 QR 分解中 $R$ 的对角元为正，以保证唯一性。

!!! abstract "定理 3.1（QR 基本迭代的收敛性）"
    设 $A$ 的特征值满足 $|\lambda_1|>|\lambda_2|>\cdots>|\lambda_n|>0$，且 $Y$ 的第 $i$ 行是 $\lambda_i$ 的左特征向量；若 $Y$ 有 LU 分解，则迭代 $A_{m-1}=Q_mR_m$、$A_m=R_mQ_m$ 产生的 $A_m=[\alpha_{ij}^{(m)}]$ 的对角线以下元素趋于零，且 $\alpha_{ii}^{(m)}\to\lambda_i$。

??? note "证明"
    **要证**：$A_m$ 的对角线以下元素趋于 $0$，$\alpha_{ii}^{(m)}\to\lambda_i$。

    **已知**：$|\lambda_1|>\cdots>|\lambda_n|>0$；$Y=LU$，$L$ 为单位下三角阵、$U$ 为上三角阵；记 $\Lambda=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$、$X=Y^{-1}$，则 $A=X\Lambda Y$。

    **第一步**：$A^m=X\Lambda^mLU=X(I+E_m)\Lambda^mU$，其中 $I+E_m=\Lambda^mL\Lambda^{-m}$。由于 $i>j$ 时 $|\lambda_i|<|\lambda_j|$，$(E_m)_{ij}=l_{ij}(\lambda_i/\lambda_j)^m\to0$，故 $E_m\to0$。

    **第二步**：写 $X=QR$（$R$ 上三角且对角元为正），则 $A^m=Q(I+RE_mR^{-1})(R\Lambda^mU)$。令 $I+RE_mR^{-1}=\widehat Q_m\widehat R_m$ 为其对角元为正的 QR 分解，则 $\widehat Q_m\to I$、$\widehat R_m\to I$。追踪 $A^m$ 两种 QR 分解中对角元符号的差异，由 $A^m=\widetilde Q_m\widetilde R_m$ 的唯一性得

    $$A_m=D_2^*(D_1^*)^m\widehat Q_m^*(R\Lambda R^{-1})\widehat Q_mD_1^mD_2,$$

    其中 $D_1=\operatorname{diag}(\lambda_i/|\lambda_i|)$，$D_2=\operatorname{diag}(u_{ii}/|u_{ii}|)$，$u_{ii}$ 为 $U$ 的对角元。

    **第三步**：$R\Lambda R^{-1}$ 为上三角阵，故 $\widehat Q_m^*(R\Lambda R^{-1})\widehat Q_m$ 的下三角元趋于零，乘上模为 $1$ 的对角元因子后仍有 $A_m$ 的对角线以下元素趋于零。$A_m$ 的第 $i$ 个对角元趋于 $(|u_{ii}|/u_{ii})(|\lambda_i|/\lambda_i)^m\lambda_i(\lambda_i/|\lambda_i|)^m(u_{ii}/|u_{ii}|)=\lambda_i$。

    **结论**：下三角元素趋于零，对角元收敛到 $\lambda_i$。$\square$

注意 $A_m$ 的上三角部分不一定收敛，因为 $D_1^m$ 的相位会振荡；实际只利用对角元与次对角元的收敛性。

!!! abstract "定义 3.1（上 Hessenberg 形）"
    若 $h_{ij}=0$（$i>j+1$），称 $H=[h_{ij}]$ 为上 Hessenberg 矩阵；若还满足 $h_{i+1,i}\ne0$（$i=1,\dots,n-1$），则称其不可约。

对上 Hessenberg 矩阵，QR 分解可用 $n-1$ 个 Givens 旋转完成，一次迭代只需 $O(n^2)$。对一般 $A$，取 $n-2$ 个 Householder 变换 $H_k=\operatorname{diag}(I_k,\widetilde H_k)$，其中 $\widetilde H_k$ 为 $n-k$ 阶、作用在 $(k+1,\dots,n)$ 上，使

$$H_{n-2}\cdots H_1AH_1\cdots H_{n-2}=H$$

为上 Hessenberg 形，求得 $Q_0=H_1\cdots H_{n-2}$ 使 $Q_0^TAQ_0=H$。运算量约为 $10n^3/3$，累积 $Q_0$ 另加 $4n^3/3$；Givens 实现约多一倍，列主元 Gauss 化运算少但不稳定。

!!! abstract "定理 3.2（不可约 Hessenberg 分解的唯一性）"
    若 $U^TAU=H$、$V^TAV=G$ 均为上 Hessenberg 分解，$U,V$ 正交且 $u_1=v_1$，$H$ 不可约，则存在对角元为 $\pm1$ 的对角矩阵 $D$，使 $U=VD$、$H=DGD$。

因此不可约上 Hessenberg 化由 $Q$ 的第一列完全确定（相差符号），这是隐式 QR 的理论基础：只需把 $Q\boldsymbol{e}_1$ 用 Householder 变换实现出来，再以保持 Hessenberg 形的方式约化，即可复现同一个 $H_2$。

## 4. 位移 QR、实 Schur 形与隐式算法

基本 QR 迭代线性收敛且每步都要全 QR 分解；实际用位移加速，并用双重步位移在实数域内完成收敛。

!!! abstract "定理 4.1（实 Schur 分解）"
    对 $A\in\mathbb{R}^{n\times n}$，存在正交矩阵 $Q$ 使 $Q^TAQ$ 为块上三角阵，对角块为 $1\times1$ 实数块或 $2\times2$ 实块，每个 $2\times2$ 块有一对复共轭特征值。该块上三角阵称为实 Schur 标准形。

对上 Hessenberg 阵 $H_m$，带位移迭代为 $H_m-\mu_mI=Q_mR_m$、$H_{m+1}=R_mQ_m+\mu_mI$。取 $\mu_m=h_{nn}^{(m)}$ 时，若 $\varepsilon=h_{n,n-1}^{(m)}$ 很小，则 $H_m-h_{nn}^{(m)}I$ 的右下块经前 $n-2$ 个旋转化为 $\begin{pmatrix}\alpha&\beta\\\varepsilon&0\end{pmatrix}$；最后一个旋转取 $c=\alpha/\sigma$、$s=\varepsilon/\sigma$、$\sigma=\sqrt{\alpha^2+\varepsilon^2}$，于是

$$h_{n,n-1}^{(m+1)}=-s^2\beta=-\frac{\beta\varepsilon^2}{\sigma^2}=O(\varepsilon^2).$$

故渐近收敛速度从线性升为二次。实矩阵有复特征值时，实位移不能加速；此时取尾部 $2\times2$ 块 $G=\begin{pmatrix}h_{mm}&h_{mn}\\ h_{nm}&h_{nn}\end{pmatrix}$ 的两个共轭特征值 $\mu_1,\mu_2$ 连续作两次位移，合并得 $M=(H-\mu_1I)(H-\mu_2I)=H^2-sH+tI$，其中 $s=\mu_1+\mu_2=h_{mm}+h_{nn}$、$t=\mu_1\mu_2=\det G$。当 $\mu_1,\mu_2$ 均非 $H$ 的特征值并取两次 QR 分解的对角元为正时，$Q$ 与 $H_2$ 都是实的；又由后面的定理 4.2，$H_2$ 由 $Q$ 的第一列决定，故只需用三阶 Householder 变换把 $M\boldsymbol{e}_1=(\xi_1,\xi_2,\xi_3,0,\dots)^T$ 化为 $\alpha\boldsymbol{e}_1$，再按上 Hessenberg 形逐列追逐，总代价为 $O(n^2)$。其中

$$\xi_1=h_{11}^2+h_{12}h_{21}-sh_{11}+t,\quad \xi_2=h_{21}(h_{11}+h_{22}-s),\quad \xi_3=h_{21}h_{32}.$$

!!! abstract "定理 4.2（双重步位移保持不可约性）"
    若 $H$ 不可约且 $\mu_1,\mu_2$ 均非 $H$ 的特征值，则上述 $H_2$ 仍不可约；由定理 3.2，只要 $\widetilde Q\boldsymbol e_1=Q\boldsymbol e_1$，就有对角元为 $\pm1$ 的对角阵 $D$ 使 $\widetilde Q=QD$、$\widetilde H_2=DH_2D$。

不可约 Hessenberg 矩阵的 QR 迭代结果由 $Q\boldsymbol{e}_1$ 决定，这是**隐式 QR 算法**的核心。算法先作 Hessenberg 化得 $H=U_0^TAU_0$ 并令 $Q=U_0$；迭代中把满足

$$|h_{i,i-1}|\le(|h_{ii}|+|h_{i-1,i-1}|)\mathbf{u}$$

的次对角元置零（$\mathbf{u}$ 为机器精度），把 $H$ 分成已准上三角块 $H_{33}$ 与不可约 Hessenberg 块 $H_{22}$，对 $H_{22}$ 作一次双重步位移迭代并更新 $Q$。平均每分离一个 $1\times1$ 或 $2\times2$ 块约需两次迭代；只求特征值约需 $10n^3$ 次运算，同时累积 $Q$ 约需 $25n^3$ 次。计算出的 $\widehat T$ 满足 $Q^T(A+E)Q=\widehat T$、$\|E\|_2\approx\|A\|_2\mathbf{u}$。

## 5. 对称矩阵的 QR 方法与 Jacobi 方法

对称矩阵的特征值全为实数、特征向量可取标准正交基；Householder 上 Hessenberg 化自动变成三对角化，QR 迭代只需单步位移，另有 Jacobi 旋转等选择。

!!! abstract "定理 5.1（对称矩阵的谱分解与极小极大原理）"
    若 $A\in\mathbb{R}^{n\times n}$ 对称，则存在正交矩阵 $Q$ 使 $Q^TAQ=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$。若 $\lambda_1\ge\cdots\ge\lambda_n$，则

    $$\lambda_i=\max_{\dim\mathcal{X}=i}\min_{\boldsymbol{x}\in\mathcal{X}\setminus\{0\}}\frac{\boldsymbol{x}^TA\boldsymbol{x}}{\boldsymbol{x}^T\boldsymbol{x}}=\min_{\dim\mathcal{X}=n-i+1}\max_{\boldsymbol{x}\in\mathcal{X}\setminus\{0\}}\frac{\boldsymbol{x}^TA\boldsymbol{x}}{\boldsymbol{x}^T\boldsymbol{x}}.$$

若 $A$ 对称且有上 Hessenberg 分解 $Q^TAQ=T$，则 $T$ 必为对称三对角阵。利用 $\widetilde H_kA_{k-1}\widetilde H_k=A_{k-1}-vw^T-wv^T$（$u=\beta A_{k-1}v$，$w=u-\frac12\beta(v^Tu)v$），三对角化代价约为 $4n^3/3$，累积 $Q$ 另加 $4n^3/3$。对三对角阵做单个移位的隐式 QR 迭代，最常用 **Wilkinson 位移**：对尾部 $2\times2$ 块 $\begin{pmatrix}\alpha_{n-1}&\beta_{n-1}\\ \beta_{n-1}&\alpha_n\end{pmatrix}$，取

$$\mu=\alpha_n+\delta-\operatorname{sgn}(\delta)\sqrt{\delta^2+\beta_{n-1}^2},\qquad \delta=\frac{\alpha_{n-1}-\alpha_n}{2}.$$

每步只需 $n-1$ 个 Givens 旋转，代价约 $10n$，特征值渐近三次收敛。完整算法先三对角化，再按 $|t_{i+1,i}|\le(|t_{ii}|+|t_{i+1,i+1}|)\mathbf{u}$ 收缩后作隐式对称 QR 迭代；只求特征值平均约 $4n^3/3$，同时求特征向量约 $9n^3$。误差分析给出 $|\lambda_i-\widetilde\lambda_i|\approx\|A\|_2\mathbf{u}$，但特征向量的精度取决于特征值间隙。

!!! abstract "引理 5.1（Jacobi 旋转角的确定）"
    对 $p<q$，令 $J(p,q,\theta)=I+(\cos\theta-1)(\boldsymbol{e}_p\boldsymbol{e}_p^T+\boldsymbol{e}_q\boldsymbol{e}_q^T)+\sin\theta(\boldsymbol{e}_p\boldsymbol{e}_q^T-\boldsymbol{e}_q\boldsymbol{e}_p^T)$。记 $c=\cos\theta$、$s=\sin\theta$，取 $t=\tan\theta$ 为 $t^2+2\tau t-1=0$ 中绝对值较小的根（约定 $\operatorname{sgn}(0)=1$；若 $\alpha_{pq}=0$ 则取 $c=1,s=0$），其中 $\tau=(\alpha_{qq}-\alpha_{pp})/(2\alpha_{pq})$，即

    $$t=\frac{\operatorname{sgn}(\tau)}{|\tau|+\sqrt{1+\tau^2}},\qquad c=\frac{1}{\sqrt{1+t^2}},\qquad s=tc,$$

    则 $B=J^TAJ$ 的 $(p,q)$ 元为零，且 $|\theta|\le\pi/4$、$|t|\le1$。

!!! abstract "定理 5.2（经典 Jacobi 方法的收敛性）"
    设 $A$ 对称，$A_k$ 由每一步选取 $|\alpha_{pq}|=\max_{i<j}|\alpha_{ij}|$ 的 Jacobi 旋转产生。则存在 $A$ 的特征值的一个排列 $\lambda_1,\dots,\lambda_n$，使 $\lim_{k\to\infty}A_k=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$。

??? note "证明"
    **要证**：非对角范数 $E(A_k)\to0$，且对角元收敛到特征值的一个排列。

    **已知**：$E(A)=(\|A\|_F^2-\sum_i\alpha_{ii}^2)^{1/2}$；一次 Jacobi 旋转满足 $E(B)^2=E(A)^2-2\alpha_{pq}^2$；每步消去模最大的非对角元；令 $N=\frac12n(n-1)$。

    **第一步**：因 $E(A_{k-1})^2\le n(n-1)(\alpha_{pq}^{(k-1)})^2=2N(\alpha_{pq}^{(k-1)})^2$，故

    $$E(A_k)^2\le\Big(1-\frac1N\Big)E(A_{k-1})^2\longrightarrow0.$$

    **第二步**：设互异特征值的最小间距为 $\delta$，取 $\varepsilon<\delta/4$，当 $k_0$ 充分大时 $E(A_{k_0})<\varepsilon$。对 $A_{k_0}$ 与其对角阵 $D_{k_0}$ 用下一节的 Weyl 定理，存在特征值排列使 $|\lambda_i-\alpha_{ii}^{(k_0)}|\le\|A_{k_0}-D_{k_0}\|_2\le E(A_{k_0})<\varepsilon$。

    **第三步**：由 $|t|\le1$ 及 $t^2(\alpha_{qq}-\alpha_{pp})=t(1-t^2)\alpha_{pq}$ 得 $\alpha_{pp}^{(k+1)}=\alpha_{pp}^{(k)}-t\alpha_{pq}^{(k)}$、$\alpha_{qq}^{(k+1)}=\alpha_{qq}^{(k)}+t\alpha_{pq}^{(k)}$。对 $\lambda_j\ne\lambda_p$，

    $$|\alpha_{pp}^{(k_0+1)}-\lambda_j|\ge|\lambda_p-\lambda_j|-|\alpha_{pp}^{(k_0)}-\lambda_p|-|t||\alpha_{pq}^{(k_0)}|\ge\delta-\varepsilon-\varepsilon>2\varepsilon.$$

    而 $A_{k_0+1}$ 仍与 $A$ 相似且 $E(A_{k_0+1})<\varepsilon$，故 $\alpha_{pp}^{(k_0+1)}$ 必在某个特征值的 $\varepsilon$ 邻域内，它只能是 $\lambda_p$。对 $k$ 归纳即得 $\alpha_{ii}^{(k)}\to\lambda_i$。

    **结论**：$E(A_k)\to0$ 且对角元收敛到特征值的排列，故 $A_k\to\operatorname{diag}(\lambda_1,\dots,\lambda_n)$。$\square$

经典 Jacobi 每步要比较 $O(n^2)$ 个元素找最大元；实际多用**循环 Jacobi**，按固定顺序 $(1,2),(1,3),\dots,(1,n),(2,3),\dots,(n-1,n)$ 扫描，每扫描含 $N$ 次旋转，渐近二次收敛。**过关 Jacobi** 只对超过阈值 $\delta_k$ 的非对角元旋转，取 $\delta_0=E(A)$、$\delta_k=\delta_{k-1}/\sigma$（$\sigma\ge n$）。Jacobi 方法便于累积 $Q_k=J_1\cdots J_k$ 得到正交特征向量，也便于并行：一轮中互不重叠的 $(p,q)$ 可同时旋转。

对指定特征值，**二分法**把不可约三对角阵的顺序主子式写成 $p_0\equiv1$、$p_1=\alpha_1-\lambda$、$p_i=(\alpha_i-\lambda)p_{i-1}-\beta_i^2p_{i-2}$；在 $\mu$ 处序列的变号数恰是小于 $\mu$ 的特征值个数，从而可二分锁定任意一个特征值，再用反幂法求特征向量。**分而治之法**把三对角阵分割为两块加秩一修正 $T=\operatorname{diag}(T_1,T_2)+\rho vv^T$；胶合后在 $D+\rho zz^T$ 上解割线方程 $1+\rho z^T(D-\lambda I)^{-1}z=0$，每个零点都被 $D$ 相邻的对角元夹住，因而可用单调求根并行计算。

## 6. 特征值扰动与敏感性

计算与舍入误差相当于对矩阵施加小扰动 $E$。判断算出的特征值是否可信，需要定量估计扰动对特征值和特征向量的影响。

!!! abstract "定理 6.1（非对称特征值的条件数）"
    设 $\lambda$ 是 $A$ 的单特征值，$\boldsymbol{x}$ 是对应的单位右特征向量，$\boldsymbol{y}$ 是左特征向量（$\boldsymbol{y}^TA=\lambda\boldsymbol{y}^T$）并归一化 $\boldsymbol{y}^T\boldsymbol{x}=1$。取酉矩阵 $U=[\boldsymbol{x},U_2]$，$A_2=U_2^*AU_2$，定义 $\operatorname{cond}(\lambda)=\|\boldsymbol{y}\|_2$、$\operatorname{cond}(\boldsymbol{x})=\|U_2(\lambda I-A_2)^{-1}U_2^*\|_2$。当 $\|\widetilde A-A\|_2=\varepsilon$ 时，存在 $\widetilde A$ 的特征值 $\widetilde\lambda$ 与特征向量 $\widetilde{\boldsymbol{x}}$ 使

    $$|\widetilde\lambda-\lambda|\le\|\boldsymbol{y}\|_2\varepsilon+O(\varepsilon^2),\qquad \|\widetilde{\boldsymbol{x}}-\boldsymbol{x}\|_2\le\operatorname{cond}(\boldsymbol{x})\varepsilon+O(\varepsilon^2).$$

非正规矩阵可能非常敏感：例如 $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ 的特征值 $0$ 代数重数为 $2$、几何重数为 $1$，扰动 $E=\begin{pmatrix}0&0\\ \varepsilon&0\end{pmatrix}$ 使 $A+E$ 的特征值变为 $\pm\sqrt{\varepsilon}$，变化远大于 $\|E\|_2$。

!!! abstract "定理 6.2（Weyl 扰动定理）"
    设 $A,B$ 为 $n$ 阶 Hermite 矩阵，特征值分别为 $\lambda_1\ge\cdots\ge\lambda_n$ 与 $\mu_1\ge\cdots\ge\mu_n$，则 $|\lambda_i-\mu_i|\le\|A-B\|_2$（$i=1,\dots,n$）。

??? note "证明"
    **要证**：$|\lambda_i-\mu_i|\le\|A-B\|_2$ 对 $i=1,\dots,n$ 成立。

    **已知**：$A,B$ 为 Hermite 矩阵，$\lambda_i$、$\mu_i$ 按降序排列；由定理 5.1 的极小极大刻画，$\lambda_i=\max_{\dim\mathcal X=i}\min_{\boldsymbol{x}\in\mathcal X\setminus\{0\}}\boldsymbol{x}^*A\boldsymbol{x}/\boldsymbol{x}^*\boldsymbol{x}$。

    **第一步**：对任意非零 $\boldsymbol{x}$，$|\boldsymbol{x}^*(A-B)\boldsymbol{x}|\le\|A-B\|_2\boldsymbol{x}^*\boldsymbol{x}$，故 $\boldsymbol{x}^*B\boldsymbol{x}/\boldsymbol{x}^*\boldsymbol{x}\le\boldsymbol{x}^*A\boldsymbol{x}/\boldsymbol{x}^*\boldsymbol{x}+\|A-B\|_2$。

    **第二步**：对每个 $i$ 维子空间先取极小，再在 $i$ 维子空间上取极大，得 $\mu_i\le\lambda_i+\|A-B\|_2$；交换 $A$ 与 $B$ 得 $\lambda_i\le\mu_i+\|A-B\|_2$。

    **结论**：$|\lambda_i-\mu_i|\le\|A-B\|_2$。$\square$

!!! abstract "定理 6.3（对称矩阵特征向量的扰动）"
    设 $A$ 与 $A+E$ 实对称，$\boldsymbol{q}_1$ 是 $A$ 的单位特征向量，$Q=[\boldsymbol{q}_1,Q_2]$ 正交，$Q^TAQ=\operatorname{diag}(\lambda,D_2)$，$Q^TEQ=\begin{pmatrix}\varepsilon&\boldsymbol{e}^T\\ \boldsymbol{e}&E_{22}\end{pmatrix}$。若 $d=\min_{\mu\in\lambda(D_2)}|\lambda-\mu|>0$ 且 $\|E\|_2\le d/4$，则存在 $A+E$ 的单位特征向量 $\widetilde{\boldsymbol{q}}_1$，使

    $$\sin\theta=\sqrt{1-|\boldsymbol{q}_1^T\widetilde{\boldsymbol{q}}_1|^2}\le\frac4d\|\boldsymbol{e}\|_2\le\frac4d\|E\|_2,$$

    其中 $\theta=\arccos|\boldsymbol{q}_1^T\widetilde{\boldsymbol{q}}_1|$。

对称矩阵的特征值总是良态的，但其特征向量是否稳定取决于相应特征值与其他特征值的间隙；间隙越小，特征向量越不稳定。非对称矩阵若亏损或接近亏损，特征值与特征向量都可能高度病态，计算时应同时检查残量 $\|A\boldsymbol{x}-\lambda\boldsymbol{x}\|_2$ 与条件数。

## 例题

!!! example "例 1.1（幂法两步）"
    设 $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$，$\boldsymbol{u}_0=(1,0)^T$，用模最大分量归一化计算幂法前两步。

??? note "解答"
    $\boldsymbol{y}_1=(2,1)^T$，模最大分量为 $2$，故 $\mu_1=2$、$\boldsymbol{u}_1=(1,1/2)^T$。再算 $\boldsymbol{y}_2=A\boldsymbol{u}_1=(5/2,2)^T$，模最大分量为 $5/2$，故 $\mu_2=5/2$、$\boldsymbol{u}_2=(1,4/5)^T$。$A$ 的特征值为 $3,1$，收敛比 $|\lambda_2/\lambda_1|=1/3$，继续迭代有 $\mu_k\to3$。

!!! example "例 1.2（病态矩阵的反幂法）"
    设 $A=\begin{pmatrix}1&1\\10^{-10}&1\end{pmatrix}$，取 $\mu=1$、$\boldsymbol{z}_0=(0,1)^T$，考察反幂法。

??? note "解答"
    $A-I=\begin{pmatrix}0&1\\10^{-10}&0\end{pmatrix}$，解 $(A-I)\boldsymbol{v}_1=\boldsymbol{z}_0$ 得 $\boldsymbol{v}_1=(1,0)^T$，故 $\boldsymbol{z}_1=(1,0)^T$，残量 $\|A\boldsymbol{z}_1-\boldsymbol{z}_1\|_2=10^{-10}$。再迭代一次得到 $\boldsymbol{z}_2=(0,1)^T$，残量 $\|A\boldsymbol{z}_2-\boldsymbol{z}_2\|_2=1$。该矩阵两个特征值的条件数都约为 $10^5$：第一次迭代方向已接近达到机器精度，但病态时多做一次迭代并不会改善近似特征向量。

!!! example "例 1.3（一次 Jacobi 旋转）"
    对 $A=\begin{pmatrix}1&2\\2&1\end{pmatrix}$ 作一次 Jacobi 旋转使非对角元为零。

??? note "解答"
    这里 $\alpha_{11}=\alpha_{22}=1$、$\alpha_{12}=2$，故 $\tau=0$，取 $t=1$、$c=s=1/\sqrt2$，即 $\theta=\pi/4$。于是

    $$J^TAJ=\operatorname{diag}(-1,3),$$

    对角元正是 $A$ 的两个特征值。

## 习题

1. 对非零 $\boldsymbol{x}\in\mathbb{C}^n$，定义 Rayleigh 商 $R(\boldsymbol{x})=\boldsymbol{x}^*A\boldsymbol{x}/(\boldsymbol{x}^*\boldsymbol{x})$。证明 $\|A\boldsymbol{x}-R(\boldsymbol{x})\boldsymbol{x}\|_2=\inf_{\mu\in\mathbb{C}}\|A\boldsymbol{x}-\mu\boldsymbol{x}\|_2$。
2. 设 $A=\begin{pmatrix}\alpha&\gamma\\0&\beta\end{pmatrix}$，$\alpha\ne\beta$。求特征值 $\alpha,\beta$ 的条件数。
3. 证明：若 $H$ 为上 Hessenberg 阵，则一次 QR 迭代得到的 $\widetilde H$ 仍为上 Hessenberg 阵。

??? note "习题答案"
    **1.** $R(\boldsymbol{x})\boldsymbol{x}$ 是 $A\boldsymbol{x}$ 到 $\operatorname{span}\{\boldsymbol{x}\}$ 的正交投影，因为 $\langle A\boldsymbol{x},\boldsymbol{x}\rangle/\|\boldsymbol{x}\|_2^2=\boldsymbol{x}^*A\boldsymbol{x}/\|\boldsymbol{x}\|_2^2=R(\boldsymbol{x})$。距离一点的直线距离由垂足达到，故在 $\mu=R(\boldsymbol{x})$ 处取到最小值。
    **2.** $\lambda=\alpha$ 的单位右特征向量为 $(1,0)^T$，左特征向量取 $(1,\gamma/(\alpha-\beta))^T$，故 $\operatorname{cond}(\alpha)=\sqrt{1+|\gamma/(\alpha-\beta)|^2}$。对 $\lambda=\beta$，单位右特征向量为 $(\gamma/(\beta-\alpha),1)^T/\sqrt{1+|\gamma/(\alpha-\beta)|^2}$；为使 $\boldsymbol{y}^T\boldsymbol{x}=1$ 需将左特征向量 $(0,1)^T$ 放大 $\sqrt{1+|\gamma/(\alpha-\beta)|^2}$ 倍，故条件数相同。
    **3.** 由 $H=QR$ 得 $Q=HR^{-1}$，$R^{-1}$ 为上三角阵，故 $Q$ 的第 $j$ 列是 $H$ 前 $j$ 列的线性组合；$H$ 为上 Hessenberg 阵，故 $Q$ 的第 $j$ 列在第 $j+1$ 行以下为零，即 $Q$ 本身也是上 Hessenberg 阵。于是 $(RQ)_{ij}=\sum_l R_{il}Q_{lj}$，非零项要求 $l\ge i$ 且 $l\le j+1$，因此 $i>j+1$ 时 $(RQ)_{ij}=0$，$\widetilde H=RQ$ 仍为上 Hessenberg 阵。

## 相关页面

- 先修：[正交变换与 QR 分解](orthogonal-qr.md)、[向量范数与矩阵范数](norms.md)、[线性代数：特征值与特征向量](../linear-algebra/axler-eigenvalues.md)
- 后续：[奇异值分解与低秩逼近](svd.md)、[Krylov 子空间方法与共轭梯度法](krylov-cg.md)
- 应用：[图矩阵与图空间](../../graph/graph-matrix.md)、[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)