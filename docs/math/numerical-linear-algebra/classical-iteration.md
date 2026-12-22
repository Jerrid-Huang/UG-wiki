# 古典迭代法

直接法对系数矩阵作三角分解，往往会破坏大型稀疏方程组的稀疏结构；古典迭代法只使用原矩阵，从初值出发按固定格式生成逼近 $A^{-1}\boldsymbol{b}$ 的序列。本页以单步线性定常迭代为统一框架，给出 Jacobi 迭代、Gauss-Seidel（G-S）迭代与逐次超松弛（SOR）迭代的格式、收敛判据、误差估计、收敛速度及松弛因子的选取；Krylov 子空间加速见[Krylov 子空间方法与共轭梯度法](krylov-cg.md)。

!!! tip "前置与后续"
    前置：[向量范数与矩阵范数](norms.md)、[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)。
    后续：[Krylov 子空间方法与共轭梯度法](krylov-cg.md)、[特征值问题的数值方法](eigenvalue.md)。

## 1. 单步线性定常迭代与 Jacobi、Gauss-Seidel 格式

设 $A\in\mathbb{R}^{n\times n}$ 非奇异，解 $A\boldsymbol{x}=\boldsymbol{b}$。把它改写为不动点形式 $\boldsymbol{x}=M\boldsymbol{x}+\boldsymbol{g}$，再按 $\boldsymbol{x}^{(k)}=M\boldsymbol{x}^{(k-1)}+\boldsymbol{g}$ 迭代。对 $A$ 作分裂 $A=D-L-U$，其中 $D$ 为对角部分、$-L$、$-U$ 分别为严格下、上三角部分，让 $D$ 承担容易求逆的角色，就得到最古典的两种格式。

!!! abstract "定义 1.1（单步线性定常迭代与相容性）"
    设 $A\in\mathbb{R}^{n\times n}$ 非奇异，$M\in\mathbb{R}^{n\times n}$、$\boldsymbol{g}\in\mathbb{R}^n$。由初值 $\boldsymbol{x}^{(0)}$ 产生

    $$\boldsymbol{x}^{(k)}=M\boldsymbol{x}^{(k-1)}+\boldsymbol{g},\qquad k=1,2,\dots$$

    这称为**单步线性定常迭代**，$M$ 为迭代矩阵，$\boldsymbol{g}$ 为常数项；若对任意初值迭代序列都收敛，则称迭代法收敛。若存在非奇异矩阵 $G$ 使

    $$G(I-M)=A,\qquad G\boldsymbol{g}=\boldsymbol{b},$$

    则称迭代法与 $A\boldsymbol{x}=\boldsymbol{b}$ **相容**；此时 $I-M$ 非奇异，迭代若收敛，其极限必为 $A^{-1}\boldsymbol{b}$。

!!! abstract "定义 1.2（Jacobi 迭代与 Gauss-Seidel 迭代）"
    设 $A$ 非奇异且 $a_{ii}\ne0$（$i=1,\dots,n$），$A=D-L-U$，其中 $D=\operatorname{diag}(a_{11},\dots,a_{nn})$，$-L$、$-U$ 分别为 $A$ 的严格下、上三角部分。**Jacobi 迭代**取 $M=B:=D^{-1}(L+U)$、$\boldsymbol{g}=D^{-1}\boldsymbol{b}$：

    $$x_i^{(k)}=\frac{1}{a_{ii}}\left(b_i-\sum_{j\ne i}a_{ij}x_j^{(k-1)}\right),\qquad i=1,\dots,n.$$

    **Gauss-Seidel 迭代**取 $M=L_1:=(D-L)^{-1}U$、$\boldsymbol{g}=(D-L)^{-1}\boldsymbol{b}$：

    $$x_i^{(k)}=\frac{1}{a_{ii}}\left(b_i-\sum_{j<i}a_{ij}x_j^{(k)}-\sum_{j>i}a_{ij}x_j^{(k-1)}\right),\qquad i=1,\dots,n.$$

    两者均相容：Jacobi 取 $G=D$，G-S 取 $G=D-L$。

Jacobi 迭代各分量只依赖上一步，可并行计算；G-S 迭代按 $i=1,\dots,n$ 依次更新。实际计算以 $\|\boldsymbol{x}^{(k)}-\boldsymbol{x}^{(k-1)}\|$ 或残差向量 $\boldsymbol{r}^{(k)}=\boldsymbol{b}-A\boldsymbol{x}^{(k)}$ 的范数作为停止准则。

## 2. 收敛性理论与误差估计

设 $\boldsymbol{x}^*=A^{-1}\boldsymbol{b}$，误差向量 $\boldsymbol{y}^{(k)}=\boldsymbol{x}^{(k)}-\boldsymbol{x}^*$ 满足 $\boldsymbol{y}^{(k)}=M\boldsymbol{y}^{(k-1)}=M^k\boldsymbol{y}^{(0)}$。故收敛性与右端、初值无关，完全由 $M$ 的谱决定。

!!! abstract "定理 2.1（收敛的充要条件）"
    单步线性定常迭代收敛的充分必要条件是迭代矩阵满足

    $$\rho(M)<1.$$

??? note "证明"
    **要证**：对任意 $\boldsymbol{y}^{(0)}$ 有 $M^k\boldsymbol{y}^{(0)}\to\boldsymbol{0}$，当且仅当 $\rho(M)<1$。

    **已知**：$\boldsymbol{y}^{(k)}=M^k\boldsymbol{y}^{(0)}$，$M$ 为 $n$ 阶实方阵。

    **第一步**：设 $M$ 的 Jordan 标准形为 $J=\operatorname{diag}(J_1,\dots,J_s)$，其中 $J_i=\lambda_i I+N_i$、$N_i$ 幂零。则 $J_i^k=\sum_{j=0}^{m_i-1}\binom{k}{j}\lambda_i^{k-j}N_i^j$，其元素由 $k^{m_i-1}|\lambda_i|^k$ 控制。

    **第二步**：若 $\rho(M)<1$，则每个 $|\lambda_i|<1$，故 $J_i^k\to0$、$M^k\to0$；反之，若某个 $|\lambda_i|\ge1$，取对应特征向量 $\boldsymbol{v}$，则 $M^k\boldsymbol{v}=\lambda_i^k\boldsymbol{v}$ 不趋于零，迭代发散。

    **结论**：$M^k\to0$ 当且仅当 $\rho(M)<1$。 $\square$

因此谱半径判据是充要条件；实际计算中 $\rho(M)$ 不易求得，$\|M\|<1$ 是便于验证的充分条件，对角占优等系数矩阵判据也只是充分条件，而非必要条件。

!!! abstract "定理 2.2（误差估计）"
    若某个算子范数使 $\|M\|=q<1$，则对 $k\ge1$ 有先验估计与后验估计

    $$\|\boldsymbol{x}^{(k)}-\boldsymbol{x}^*\|\le\frac{q^k}{1-q}\|\boldsymbol{x}^{(1)}-\boldsymbol{x}^{(0)}\|,\qquad \|\boldsymbol{x}^{(k)}-\boldsymbol{x}^*\|\le\frac{q}{1-q}\|\boldsymbol{x}^{(k-1)}-\boldsymbol{x}^{(k)}\|.$$

??? note "证明"
    **要证**：上述两个误差界。

    **已知**：$\|\boldsymbol{y}^{(k)}\|\le q\|\boldsymbol{y}^{(k-1)}\|$，$q<1$。

    **第一步**：$\|\boldsymbol{y}^{(k)}\|\le q^k\|\boldsymbol{y}^{(0)}\|$；又 $\|\boldsymbol{y}^{(0)}\|\le\|\boldsymbol{x}^{(0)}-\boldsymbol{x}^{(1)}\|+\|\boldsymbol{x}^{(1)}-\boldsymbol{x}^*\|\le\|\boldsymbol{x}^{(1)}-\boldsymbol{x}^{(0)}\|+q\|\boldsymbol{y}^{(0)}\|$，故 $\|\boldsymbol{y}^{(0)}\|\le\|\boldsymbol{x}^{(1)}-\boldsymbol{x}^{(0)}\|/(1-q)$，代入得第一式。

    **第二步**：$\|\boldsymbol{y}^{(k)}\|\le q\|\boldsymbol{y}^{(k-1)}\|\le q\|\boldsymbol{x}^{(k-1)}-\boldsymbol{x}^{(k)}\|+q\|\boldsymbol{y}^{(k)}\|$，移项得第二式。

    **结论**：两式成立。 $\square$

后验估计把未知的 $\boldsymbol{x}^*$ 换成可计算的相邻两步差。注意 $q$ 接近 $1$ 时因子 $q/(1-q)$ 很大：当 $q=0.9$、$\|\boldsymbol{x}^{(k-1)}-\boldsymbol{x}^{(k)}\|=10^{-8}$ 时误差不超过 $9\times10^{-8}$；当 $q=1-10^{-12}$ 时因子约为 $10^{12}$，同样的步差只给出误差上界 $10^{4}$，不能据此判定精度。有限精度下步差还可能因舍入停滞，残差或步差小都不等于误差小。

求谱半径不易，而 $\|B\|_\infty$ 易算。对 G-S 迭代，若 Jacobi 矩阵 $B$ 满足 $\|B\|_\infty<1$，则

$$\|L_1\|_\infty\le\mu:=\max_i\frac{\sum_{j>i}|a_{ij}|}{|a_{ii}|-\sum_{j<i}|a_{ij}|}<1,$$

故 G-S 迭代收敛，并可用定理 2.2 取 $q=\mu$ 估计误差；这同样是充分条件。

## 3. 系数矩阵的判别：对角占优、可约性与正定性

谱半径难求时，从 $A$ 本身的元素结构出发可以得到便于检验的充分条件。

!!! abstract "定义 3.1（对角占优与可约性）"
    若 $|a_{ii}|\ge\sum_{j\ne i}|a_{ij}|$ 对所有 $i$ 成立，称 $A$ **弱对角占优**；若所有 $i$ 的不等号严格，称 $A$ **严格对角占优**。若 $A$ 不可约、弱对角占优且至少一行严格，称 $A$ **不可约对角占优**。若存在排列矩阵 $P$ 使

    $$PAP^T=\begin{pmatrix}A_{11}&0\\A_{12}&A_{22}\end{pmatrix},$$

    其中 $A_{11}$、$A_{22}$ 为非空方阵，则称 $A$ **可约**，否则称**不可约**；等价地，存在非空不交的 $S,T$ 覆盖 $\{1,\dots,n\}$ 且 $a_{ij}=0$（$i\in S,j\in T$）。

!!! abstract "定理 3.1（对角占优矩阵的非奇异性与收敛性）"
    若 $A$ 严格对角占优或不可约对角占优，则 $A$ 非奇异，并且 Jacobi 迭代与 G-S 迭代都收敛。

??? note "证明"
    **要证**：$A$ 非奇异，且 $\rho(B)<1$、$\rho(L_1)<1$。

    **已知**：$A$ 严格对角占优或不可约对角占优，$A=D-L-U$ 且 $D$ 可逆。

    **第一步**：反设 $A\boldsymbol{x}=\boldsymbol{0}$ 有非零解，归一化 $\|\boldsymbol{x}\|_\infty=1$。若 $A$ 严格对角占优，取 $|x_i|=1$，则

    $$|a_{ii}|=|a_{ii}x_i|=\Big|\sum_{j\ne i}a_{ij}x_j\Big|\le\sum_{j\ne i}|a_{ij}|,$$

    与严格占优矛盾。若 $A$ 不可约对角占优，令 $S=\{i:|x_i|=1\}$、$T=\{i:|x_i|<1\}$；$T=\varnothing$ 时严格行同样给出矛盾，否则由不可约性存在 $i\in S,k\in T$ 使 $a_{ik}\ne0$，于是

    $$|a_{ii}|\le\sum_{j\in S\setminus\{i\}}|a_{ij}|+\sum_{j\in T}|a_{ij}||x_j|<\sum_{j\ne i}|a_{ij}|\le|a_{ii}|,$$

    仍矛盾。故 $A$ 非奇异。

    **第二步**：设 $|\lambda|\ge1$ 是 $B$ 的特征值。则 $\lambda D-L-U$ 仍为严格或不可约对角占优矩阵，由第一步非奇异，但

    $$\det(\lambda I-B)=\det(D^{-1})\det(\lambda D-L-U)=0,$$

    矛盾，故 $\rho(B)<1$。同理，若 $|\lambda|\ge1$ 是 $L_1$ 的特征值，则 $\lambda D-\lambda L-U$ 也是严格或不可约对角占优矩阵，且 $\det(\lambda I-L_1)=\det((D-L)^{-1})\det(\lambda D-\lambda L-U)=0$，矛盾，故 $\rho(L_1)<1$。

    **结论**：$A$ 非奇异，由定理 2.1 知 Jacobi 与 G-S 迭代均收敛。 $\square$

对角占优是充分条件而不是必要条件：$\rho(M)<1$ 才是充要条件，非对角占优的矩阵也可能收敛。又若 $A$ 对称、对角元为正且严格（或不可约）对角占优，则 $A$ 正定：对任意 $\lambda\le0$，$A-\lambda I$ 仍为同类非奇异矩阵，故 $A$ 无特征值 $\le0$。

## 4. 收敛速度与模型问题

收敛性只回答是否收敛，收敛速度回答每步缩小多少。设迭代矩阵为 $M$，误差满足 $\|\boldsymbol{y}^{(k)}\|\le\|M^k\|\|\boldsymbol{y}^{(0)}\|$。

!!! abstract "定义 4.1（平均与渐近收敛速度）"
    在给定算子范数下，称 $R_k(M)=-\frac1k\ln\|M^k\|$ 为 $k$ 次迭代的**平均收敛速度**，称 $R_\infty(M)=\lim_{k\to\infty}R_k(M)$ 为**渐近收敛速度**。若迭代收敛，则 $R_k>0$ 对充分大的 $k$ 成立，误差每次迭代平均缩小 $e^{-R_k}$ 倍；若 $M$ 对称，则 $\|M^k\|_2=\rho(M)^k$，此时 $R_k(M)=-\ln\rho(M)$ 与 $k$ 无关。

!!! abstract "定理 4.1（渐近收敛速度的谱半径表示）"
    若迭代矩阵满足 $0<\rho(M)<1$，则

    $$R_\infty(M)=-\ln\rho(M).$$

??? note "证明"
    **要证**：$\lim_{k\to\infty}\|M^k\|^{1/k}=\rho(M)$。

    **已知**：$\rho(M^k)=\rho(M)^k\le\|M^k\|\le\|M\|^k$，$0<\rho(M)<1$。

    **第一步**：由下界得 $\rho(M)\le\|M^k\|^{1/k}$。

    **第二步**：任给 $\varepsilon>0$，令 $B_\varepsilon=M/(\rho(M)+\varepsilon)$。则 $\rho(B_\varepsilon)<1$，由定理 2.1 得 $M^k/(\rho(M)+\varepsilon)^k\to0$，故 $k$ 充分大时 $\|M^k\|\le(\rho(M)+\varepsilon)^k$，即 $\|M^k\|^{1/k}\le\rho(M)+\varepsilon$。

    **结论**：令 $\varepsilon\to0$ 得 $\lim_{k\to\infty}\|M^k\|^{1/k}=\rho(M)$，取负对数即得。 $\square$

考虑单位正方形上的 Poisson 方程 $-\Delta u=f$、$u|_{\partial\Omega}=0$。取步长 $h=1/n$，在内部节点用五点差分

$$4u_{ij}-(u_{i+1,j}+u_{i-1,j}+u_{i,j+1}+u_{i,j-1})=h^2f_{ij},\qquad 1\le i,j\le n-1.$$

按自然顺序排列节点得到矩阵 $A=T_{n-1}\otimes I+I\otimes T_{n-1}$（$T_{n-1}$ 为对角元 $2$、次对角元 $-1$ 的三对角阵），其特征值为

$$\lambda_{pq}=2\left(2-\cos\frac{p\pi}{n}-\cos\frac{q\pi}{n}\right),\qquad 1\le p,q\le n-1.$$

!!! abstract "命题 4.1（模型问题的收敛速度）"
    对上述五点差分矩阵，Jacobi 迭代矩阵 $B=I-\frac14A$ 满足

    $$\rho(B)=\cos\frac{\pi}{n},\qquad R_\infty(B)=-\ln\cos(\pi h)\sim\frac{\pi^2h^2}{2}\quad(h\to0),$$

    而 G-S 迭代矩阵 $L_1$ 满足 $\rho(L_1)=\rho(B)^2$，从而

    $$R_\infty(L_1)=2R_\infty(B)\sim\pi^2h^2\quad(h\to0).$$

??? note "推导"
    **要证**：$\rho(B)=\cos\frac{\pi}{n}$、$\rho(L_1)=\rho(B)^2$ 及两个渐近式。

    **已知**：$\lambda_{pq}$ 如上式，$B=I-\frac14A$，$L_1=(D-L)^{-1}U$。

    **第一步**：$B$ 的特征值为 $\mu_{pq}=1-\frac14\lambda_{pq}=\frac12\left(\cos\frac{p\pi}{n}+\cos\frac{q\pi}{n}\right)$，模最大者在 $p=q=1$ 取到，故 $\rho(B)=\cos\frac{\pi}{n}$。

    **第二步**：在 G-S 特征方程中作变换 $\xi_{ij}=\lambda^{(i+j)/2}V_{ij}$，约化为 $\sqrt{\lambda}\,V_{ij}=\frac14(V_{i-1,j}+V_{i+1,j}+V_{i,j-1}+V_{i,j+1})$，即 $\sqrt{\lambda}$ 是 $B$ 的特征值，故非零的 $\lambda$ 为 $B$ 特征值的平方，$\rho(L_1)=\rho(B)^2$。

    **结论**：由 $-\ln\cos t\sim t^2/2$ 得两个渐近式。 $\square$

于是 G-S 的渐近收敛速度约为 Jacobi 的两倍，但两者同为 $O(h^2)$。对稠密 $n$ 阶矩阵，Jacobi 与 G-S 每步约需 $n^2$ 次乘法与 $n$ 次除法（约 $2n^2$ 次浮点运算），稀疏时每步只需 $\operatorname{nnz}(A)$ 量级的运算，且都不需对 $A$ 做分解。

## 5. 逐次超松弛迭代法

G-S 迭代相当于在当前向量上加上 G-S 修正 $\Delta\boldsymbol{x}$：$\boldsymbol{x}^{(k+1)}=\boldsymbol{x}^{(k)}+\Delta\boldsymbol{x}$。把修正乘以松弛因子 $\omega$，得到逐次超松弛（SOR）方法；它以 $\omega=1$ 包含 G-S，并可通过调节 $\omega$ 加速。

!!! abstract "定义 5.1（SOR 迭代）"
    设 $A=D-L-U$、$D$ 可逆，$\omega>0$ 称为**松弛因子**。逐次超松弛迭代为

    $$\boldsymbol{x}^{(k+1)}=(1-\omega)\boldsymbol{x}^{(k)}+\omega\left(D^{-1}L\boldsymbol{x}^{(k+1)}+D^{-1}U\boldsymbol{x}^{(k)}+D^{-1}\boldsymbol{b}\right).$$

    它可写成

    $$\boldsymbol{x}^{(k+1)}=L_\omega\boldsymbol{x}^{(k)}+\omega(D-\omega L)^{-1}\boldsymbol{b},\qquad L_\omega=(D-\omega L)^{-1}\big[(1-\omega)D+\omega U\big],$$

    其中 $L_\omega$ 为 SOR 迭代矩阵。分量形式为

    $$x_i^{(k+1)}=(1-\omega)x_i^{(k)}+\frac{\omega}{a_{ii}}\left(b_i-\sum_{j<i}a_{ij}x_j^{(k+1)}-\sum_{j>i}a_{ij}x_j^{(k)}\right).$$

    $\omega=1$ 时退化为 G-S，$\omega>1$ 为超松弛，$0<\omega<1$ 为低松弛。取 $G=(D-\omega L)/\omega$ 可知 SOR 与 $A\boldsymbol{x}=\boldsymbol{b}$ 相容。

!!! abstract "定理 5.1（SOR 的收敛性）"
    (1) SOR 迭代收敛当且仅当 $\rho(L_\omega)<1$；(2) SOR 迭代收敛的必要条件是 $0<\omega<2$；(3) 若 $A$ 对称正定，则对任意 $0<\omega<2$，SOR 迭代收敛；取 $\omega=1$ 得 G-S 收敛。

??? note "证明"
    **要证**：(2) 的必要性，以及 $A$ 对称正定时 $0<\omega<2$ 推出 $\rho(L_\omega)<1$。

    **已知**：$L_\omega=(I-\omega D^{-1}L)^{-1}\big[(1-\omega)I+\omega D^{-1}U\big]$，$\det(I-\omega D^{-1}L)=1$，$\det\big[(1-\omega)I+\omega D^{-1}U\big]=(1-\omega)^n$；(1) 即定理 2.1。

    **第一步**：若 $\rho(L_\omega)<1$，则 $|\det L_\omega|=\prod_i|\lambda_i|<1$。由已知得 $|\det L_\omega|=|1-\omega|^n<1$，故 $|1-\omega|<1$，即 $0<\omega<2$。

    **第二步**：设 $A$ 对称正定，$\lambda$ 为 $L_\omega$ 的特征值，$L_\omega\boldsymbol{x}=\lambda\boldsymbol{x}$ 等价于 $\big[(1-\omega)D+\omega L^T\big]\boldsymbol{x}=\lambda(D-\omega L)\boldsymbol{x}$。左乘 $\boldsymbol{x}^*$，记 $\delta=\boldsymbol{x}^*D\boldsymbol{x}>0$、$\alpha+\mathrm{i}\beta=\boldsymbol{x}^*L\boldsymbol{x}$，则 $\boldsymbol{x}^*L^T\boldsymbol{x}=\alpha-\mathrm{i}\beta$，且

    $$|\lambda|^2=\frac{\big[(1-\omega)\delta+\omega\alpha\big]^2+\omega^2\beta^2}{(\delta-\omega\alpha)^2+\omega^2\beta^2}.$$

    分子减分母等于 $\omega\delta(\delta-2\alpha)(\omega-2)$，而 $\delta-2\alpha=\boldsymbol{x}^*A\boldsymbol{x}>0$，故 $0<\omega<2$ 时 $|\lambda|^2<1$，即 $\rho(L_\omega)<1$。

    **结论**：(2) 与 (3) 成立。 $\square$

为选取使谱半径最小的 $\omega$，需要 Jacobi 矩阵与 SOR 矩阵特征值之间的关系；它由“相容次序”这一结构性质保证。

!!! abstract "定义 5.2（相容次序）"
    若存在 $\{1,\dots,n\}$ 的不交分块 $S_1,\dots,S_t$（并集为全部指标），使任意非对角非零元 $a_{ij}\ne0$（$i\ne j$）满足：当 $i\in S_r$ 时，$j<i$ 蕴涵 $j\in S_{r-1}$，$j>i$ 蕴涵 $j\in S_{r+1}$，则称 $A$ **具有相容次序**。

!!! abstract "定理 5.2（相容次序下的最佳松弛因子）"
    设 $A$ 具有相容次序、对角元全不为零，且 Jacobi 矩阵 $B=D^{-1}(L+U)$ 的特征值全为实数。若 $\mu$ 是 $B$ 的特征值，则 $-\mu$ 也是；当 $\omega\ne1$ 时，$\lambda$ 是 $L_\omega$ 的特征值当且仅当存在 $B$ 的特征值 $\mu$ 使

    $$(\lambda+\omega-1)^2=\omega^2\mu^2\lambda.$$

    进而若 $\rho(B)<1$、$0<\omega<2$，则 SOR 迭代收敛，最佳松弛因子与相应谱半径为

    $$\omega_{\mathrm{opt}}=\frac{2}{1+\sqrt{1-\rho(B)^2}},\qquad \rho(L_{\omega_{\mathrm{opt}}})=\omega_{\mathrm{opt}}-1=\frac{1-\sqrt{1-\rho(B)^2}}{1+\sqrt{1-\rho(B)^2}}.$$

    并且 $\rho(L_1)=\rho(B)^2$。

??? note "证明"
    **要证**：特征值关系，以及最佳松弛因子、相应谱半径与 $\rho(L_1)=\rho(B)^2$。

    **已知**：$A$ 具有相容次序，$B=D^{-1}(L+U)$ 的特征值全为实数，$L_\omega=(D-\omega L)^{-1}[(1-\omega)D+\omega U]$。

    **第一步**：按相容次序重排指标，$A$ 化为对角块为对角阵的块三对角阵，重排只相当于排列相似，不改变 $L_\omega$ 的谱；记对角块为 $D_r$，$L_r$、$U_r$ 为 $L$、$U$ 的相应块。对第 $r$ 块分量作变换 $u_r=\lambda^{r/2}V_r$，代入 $[(\lambda+\omega-1)D-\lambda\omega L-\omega U]u=0$，约去公因子后得

    $$L_rV_{r-1}+U_rV_{r+1}=\frac{\lambda+\omega-1}{\omega\lambda^{1/2}}D_rV_r,$$

    与 $B$ 的特征方程比较可知 $\frac{\lambda+\omega-1}{\omega\lambda^{1/2}}$ 是 $B$ 的特征值，即得 $(\lambda+\omega-1)^2=\omega^2\mu^2\lambda$；逆推同理。

    **第二步**：把上式看作 $\lambda$ 的二次方程，判别式为 $\Delta=\omega^2\mu^2-4(\omega-1)$。令 $\omega_\mu=2/(1+\sqrt{1-\mu^2})$：当 $0<\omega\le\omega_\mu$ 时两根非负，较大者随 $\omega$ 严格递减；当 $\omega_\mu<\omega<2$ 时两根共轭，模为 $\omega-1$。固定 $\omega$ 时 $\max(|\lambda_+|,|\lambda_-|)$ 随 $|\mu|$ 不减，故取 $\mu=\rho(B)$ 最坏；在 $\omega_{\mathrm{opt}}=\omega_{\rho(B)}$ 处两根重合，谱半径为 $\omega_{\mathrm{opt}}-1$。

    **结论**：特征值关系与最佳参数公式成立；令 $\omega=1$ 得 $\rho(L_1)=\rho(B)^2$。 $\square$

若 $A$ 对称正定且具有相容次序，则 $B$ 相似于对称矩阵，其特征值全为实数；由定理 5.2 中 $-\mu$ 也是特征值及 $A$ 正定可得 $|\mu|<1$，故 $\rho(B)<1$，G-S 迭代收敛且 $\rho(L_1)=\rho(B)^2$。

对第 4 节的模型问题，$\rho(B)=\cos(\pi h)$，$\sqrt{1-\rho(B)^2}=\sin(\pi h)$，故

$$\omega_{\mathrm{opt}}=\frac{2}{1+\sin(\pi h)},\qquad \rho(L_{\omega_{\mathrm{opt}}})=\frac{1-\sin(\pi h)}{1+\sin(\pi h)},\qquad R_\infty(L_{\omega_{\mathrm{opt}}})\sim2\pi h,$$

比 Jacobi 与 G-S 的 $O(h^2)$ 高一个量级。实际计算中 $\omega_{\mathrm{opt}}$ 未知，可用不同 $\omega$ 试算、比较相同迭代次数后的残差来近似选取；谱半径曲线在最优值左侧陡降、右侧缓升，因此宁可选得稍大一些。

## 例题

!!! example "例 6.1（二阶矩阵的迭代矩阵与最佳松弛因子）"
    设 $A=\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$，$\boldsymbol{b}=(1,1)^T$。求 Jacobi、G-S 的迭代矩阵与谱半径，再求 SOR 的最佳松弛因子。

??? note "解答"
    **解**：$D=2I$，$-L=\begin{pmatrix}0&0\\-1&0\end{pmatrix}$，$-U=\begin{pmatrix}0&-1\\0&0\end{pmatrix}$。于是

    $$B=D^{-1}(L+U)=\begin{pmatrix}0&1/2\\1/2&0\end{pmatrix},\qquad \rho(B)=\frac12.$$

    又 $D-L=\begin{pmatrix}2&0\\-1&2\end{pmatrix}$，$(D-L)^{-1}=\begin{pmatrix}1/2&0\\1/4&1/2\end{pmatrix}$，故

    $$L_1=(D-L)^{-1}U=\begin{pmatrix}0&1/2\\0&1/4\end{pmatrix},\qquad \rho(L_1)=\frac14.$$

    $A$ 对称且具有相容次序，$B$ 的特征值全为实数。由定理 5.2，

    $$\omega_{\mathrm{opt}}=\frac{2}{1+\sqrt{1-1/4}}\approx1.0718,\qquad \rho(L_{\omega_{\mathrm{opt}}})=\omega_{\mathrm{opt}}-1\approx0.0718.$$

    两种迭代均收敛，G-S 的谱半径为 Jacobi 的平方，与 $\rho(L_1)=\rho(B)^2$ 一致。

!!! example "例 6.2（模型问题 $h=0.1$ 的三种迭代比较）"
    对平面 Poisson 边值问题的五点差分格式取 $n=10$、$h=0.1$，求 $\rho(B)$、$\omega_{\mathrm{opt}}$ 及三种迭代的渐近收敛速度，并估计将误差缩小 $10^6$ 倍所需的步数。

??? note "解答"
    **解**：由命题 4.1，

    $$\rho(B)=\cos\frac{\pi}{10}\approx0.95106,\qquad R_\infty(B)=-\ln\rho(B)\approx0.0502.$$

    G-S 的渐近速度是它的两倍，$R_\infty(L_1)=2R_\infty(B)\approx0.1003$。又 $\sqrt{1-\rho(B)^2}=\sin\frac{\pi}{10}\approx0.30902$，

    $$\omega_{\mathrm{opt}}=\frac{2}{1+\sin(\pi/10)}\approx1.5279,\qquad \rho(L_{\omega_{\mathrm{opt}}})=\omega_{\mathrm{opt}}-1\approx0.5279,$$

    于是 $R_\infty(L_{\omega_{\mathrm{opt}}})=-\ln0.5279\approx0.6388$。误差按 $e^{-kR_\infty}$ 衰减，令 $kR_\infty\ge\ln10^6\approx13.82$，得 Jacobi 约 $275$ 步、G-S 约 $138$ 步、最优 SOR 约 $22$ 步，SOR 快一个量级。

## 习题

1. 设 $B\in\mathbb{R}^{n\times n}$ 满足 $\rho(B)=0$。证明：对任意 $\boldsymbol{g}$ 与初值，迭代 $\boldsymbol{x}^{(k+1)}=B\boldsymbol{x}^{(k)}+\boldsymbol{g}$ 最多迭代 $n$ 次就得到精确解。
2. 设

   $$A_1=\begin{pmatrix}2&-1&1\\1&1&1\\1&1&-2\end{pmatrix},\qquad A_2=\begin{pmatrix}1&2&-2\\1&1&1\\2&2&1\end{pmatrix}.$$

   验证：$A_1$ 的 Jacobi 迭代发散而 G-S 收敛；$A_2$ 的 Jacobi 迭代收敛而 G-S 发散。

??? note "习题答案"
    **1.** 由 $\rho(B)=0$ 知 $B$ 的全部特征值为零，特征多项式为 $\lambda^n$，由 Cayley–Hamilton 定理 $B^n=0$。迭代极限 $\boldsymbol{x}^*$ 满足 $\boldsymbol{x}^*=B\boldsymbol{x}^*+\boldsymbol{g}$，故 $\boldsymbol{x}^{(n)}-\boldsymbol{x}^*=B^n(\boldsymbol{x}^{(0)}-\boldsymbol{x}^*)=\boldsymbol{0}$。

    **2.** 对 $A_1$，$B$ 的特征值为 $0,\pm\mathrm{i}\sqrt5/2$，故 $\rho(B)=\sqrt5/2>1$，Jacobi 发散；$L_1$ 的特征值为 $0,-\frac12,-\frac12$，故 $\rho(L_1)=\frac12<1$，G-S 收敛。对 $A_2$，$B=I-A_2$ 满足 $B^3=0$，故 $\rho(B)=0$；$L_1$ 的特征值为 $0,2,2$，故 $\rho(L_1)=2>1$，G-S 发散。

## 相关页面

- 先修：[向量范数与矩阵范数](norms.md)、[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)
- 后续：[Krylov 子空间方法与共轭梯度法](krylov-cg.md)、[特征值问题的数值方法](eigenvalue.md)
- 背景：[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)
