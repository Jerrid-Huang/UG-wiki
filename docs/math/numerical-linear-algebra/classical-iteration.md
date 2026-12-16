# 古典迭代法

直接法对系数矩阵做三角分解，往往会破坏大型稀疏方程组的稀疏结构；古典迭代法只使用原矩阵，从初值出发按固定格式生成序列逼近 $A^{-1}\boldsymbol{b}$。本页以单步线性定常迭代为统一框架，介绍 Jacobi、Gauss-Seidel（G-S）与逐次超松弛（SOR）迭代的格式、收敛判据、误差估计、收敛速度以及松弛因子的选取。

!!! tip "前置与后续"
    需要[向量范数与矩阵范数](norms.md)、[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)的基础；读完后可进入[Krylov 子空间方法与共轭梯度法](krylov-cg.md)与[特征值问题的数值方法](eigenvalue.md)。直接法的对比见[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)。

## 1. 单步线性定常迭代与 Jacobi、Gauss-Seidel 格式

把 $A\boldsymbol{x}=\boldsymbol{b}$ 改写成不动点形式 $\boldsymbol{x}=M\boldsymbol{x}+\boldsymbol{g}$，再用 $\boldsymbol{x}^{(k)}=M\boldsymbol{x}^{(k-1)}+\boldsymbol{g}$ 迭代。对 $A$ 作分裂 $A=D-L-U$，让 $D$ 承担容易求逆的对角部分，就得到最古典的两种格式。

!!! abstract "定义 1.1（单步线性定常迭代与相容性）"
    设 $M\in\mathbb{R}^{n\times n}$、$\boldsymbol{g}\in\mathbb{R}^n$，由初值 $\boldsymbol{x}^{(0)}$ 产生

    $$\boldsymbol{x}^{(k)}=M\boldsymbol{x}^{(k-1)}+\boldsymbol{g},\qquad k=1,2,\dots$$

    这称为**单步线性定常迭代**，$M$ 为迭代矩阵，$\boldsymbol{g}$ 为常数项。若对任意初值迭代序列都收敛，则称迭代法收敛。若存在非奇异矩阵 $G$ 使

    $$G(I-M)=A,\qquad G\boldsymbol{g}=\boldsymbol{b},$$

    则称迭代法与 $A\boldsymbol{x}=\boldsymbol{b}$ **相容**；此时迭代收敛的极限必为 $A^{-1}\boldsymbol{b}$。

!!! abstract "定义 1.2（Jacobi 迭代与 Gauss-Seidel 迭代）"
    设 $A$ 非奇异，$A=D-L-U$，其中 $D=\operatorname{diag}(a_{11},\dots,a_{nn})$，$-L$、$-U$ 分别为 $A$ 的严格下、上三角部分。**Jacobi 迭代**取 $M=D^{-1}(L+U)$、$\boldsymbol{g}=D^{-1}\boldsymbol{b}$：

    $$x_i^{(k)}=\frac{1}{a_{ii}}\left(b_i-\sum_{j\ne i}a_{ij}x_j^{(k-1)}\right).$$

    **Gauss-Seidel 迭代**取 $M=(D-L)^{-1}U$、$\boldsymbol{g}=(D-L)^{-1}\boldsymbol{b}$：

    $$x_i^{(k)}=\frac{1}{a_{ii}}\left(b_i-\sum_{j<i}a_{ij}x_j^{(k)}-\sum_{j>i}a_{ij}x_j^{(k-1)}\right).$$

两者都相容：Jacobi 取 $G=D$，G-S 取 $G=D-L$。Jacobi 各分量彼此独立、可并行，而 G-S 必须按 $i=1,\dots,n$ 依次更新。实际计算常以 $\|\boldsymbol{x}^{(k)}-\boldsymbol{x}^{(k-1)}\|$ 或用残量 $\|\boldsymbol{b}-A\boldsymbol{x}^{(k)}\|$ 作为停止准则。

## 2. 收敛性理论与误差估计

设 $\boldsymbol{x}^*=A^{-1}\boldsymbol{b}$，误差向量 $\boldsymbol{y}^{(k)}=\boldsymbol{x}^{(k)}-\boldsymbol{x}^*$ 满足 $\boldsymbol{y}^{(k)}=M\boldsymbol{y}^{(k-1)}=M^k\boldsymbol{y}^{(0)}$。因此收敛性完全由 $M^k$ 是否趋于零决定，与右端、初值无关。

!!! abstract "定理 2.1（收敛的充要条件）"
    单步定常迭代收敛的充分必要条件是迭代矩阵满足

    $$\rho(M)<1.$$

??? note "证明"
    **要证**：对任意 $\boldsymbol{y}^{(0)}$ 有 $M^k\boldsymbol{y}^{(0)}\to\boldsymbol{0}$，当且仅当 $\rho(M)<1$。

    **已知**：$\boldsymbol{y}^{(k)}=M^k\boldsymbol{y}^{(0)}$，$M$ 为 $n$ 阶实方阵。

    **第一步**：设 $M$ 的 Jordan 标准形为 $J=\operatorname{diag}(J_1,\dots,J_s)$，其中 $J_i=\lambda_i I+N_i$、$N_i$ 幂零。则 $J_i^k=\sum_{j=0}^{m_i-1}\binom{k}{j}\lambda_i^{k-j}N_i^j$，其元素由 $k^{m_i-1}|\lambda_i|^k$ 控制。

    **第二步**：若 $\rho(M)<1$，则每个 $|\lambda_i|<1$，故 $J_i^k\to0$、$M^k\to0$；反之，若某个 $|\lambda_i|\ge1$，取对应特征向量 $\boldsymbol{v}$，则 $M^k\boldsymbol{v}=\lambda_i^k\boldsymbol{v}$ 不趋于零，迭代发散。

    **结论**：$M^k\to0$ 当且仅当 $\rho(M)<1$。 $\square$

!!! abstract "定理 2.2（误差估计）"
    若 $\|M\|=q<1$，则对 $k\ge1$ 有先验估计与后验估计

    $$\|\boldsymbol{x}^{(k)}-\boldsymbol{x}^*\|\le\frac{q^k}{1-q}\|\boldsymbol{x}^{(1)}-\boldsymbol{x}^{(0)}\|,\qquad \|\boldsymbol{x}^{(k)}-\boldsymbol{x}^*\|\le\frac{q}{1-q}\|\boldsymbol{x}^{(k-1)}-\boldsymbol{x}^{(k)}\|.$$

??? note "证明"
    **要证**：上述两个误差界。

    **已知**：$\|\boldsymbol{y}^{(k)}\|\le q\|\boldsymbol{y}^{(k-1)}\|$，$q<1$。

    **第一步**：$\|\boldsymbol{y}^{(k)}\|\le q^k\|\boldsymbol{y}^{(0)}\|$；又 $\|\boldsymbol{y}^{(0)}\|\le\|\boldsymbol{x}^{(0)}-\boldsymbol{x}^{(1)}\|+\|\boldsymbol{x}^{(1)}-\boldsymbol{x}^*\|\le\|\boldsymbol{x}^{(1)}-\boldsymbol{x}^{(0)}\|+q\|\boldsymbol{y}^{(0)}\|$，故 $\|\boldsymbol{y}^{(0)}\|\le\|\boldsymbol{x}^{(1)}-\boldsymbol{x}^{(0)}\|/(1-q)$，代入得第一式。

    **第二步**：$\|\boldsymbol{y}^{(k)}\|\le q\|\boldsymbol{y}^{(k-1)}\|\le q\|\boldsymbol{x}^{(k-1)}-\boldsymbol{x}^{(k)}\|+q\|\boldsymbol{y}^{(k)}\|$，移项得第二式。

    **结论**：两式成立。 $\square$

后验估计把未知的 $\boldsymbol{x}^*$ 换成了可计算的相邻两次差。$q$ 不接近 $1$ 时，相邻两次迭代很接近即可保证误差很小；例如 $\|M\|=0.9$、$\|\boldsymbol{x}^{(k-1)}-\boldsymbol{x}^{(k)}\|=10^{-8}$ 时误差不超过 $9\times10^{-8}$。若 $\|M\|=1-10^{-12}$，该估计只给出上界 $1-10^{-12}$，不能据此判定精度。

求谱半径并不容易，而 1 范数与 $\infty$ 范数容易计算，因此常用 $\|M\|<1$ 作为充分判据。对 G-S 迭代，若 Jacobi 矩阵 $B$ 满足 $\|B\|_\infty<1$，则 $\|L_1\|_\infty\le\mu<1$，其中 $\mu=\max_i\frac{\sum_{j>i}|b_{ij}|}{1-\sum_{j<i}|b_{ij}|}$，故 G-S 也收敛且可用定理 2.2 估计误差；$\|B\|_1<1$ 时也有类似结论。

## 3. 系数矩阵的判别：对角占优、可约性与正定性

既然谱半径难求，就从系数矩阵本身的结构出发，寻找便于检验的收敛判据。

!!! abstract "定义 3.1（对角占优与可约性）"
    若 $|a_{ii}|\ge\sum_{j\ne i}|a_{ij}|$ 对所有 $i$ 成立且至少一个严格，称 $A$ **弱严格对角占优**；若所有 $i$ 都严格，称 $A$ **严格对角占优**。若 $A$ 不可约且弱严格对角占优，称 $A$ **不可约对角占优**。若存在排列矩阵 $P$ 使

    $$PAP^{\mathrm{T}}=\begin{pmatrix}A_{11}&0\\A_{12}&A_{22}\end{pmatrix},$$

    其中 $A_{11}$、$A_{22}$ 为非空方阵，则称 $A$ **可约**，否则称**不可约**；等价地，存在非空不交的 $S,T$ 覆盖 $\{1,\dots,n\}$ 且 $a_{ij}=0$（$i\in S,j\in T$）。

!!! abstract "定理 3.1（对角占优矩阵的非奇异性与收敛性）"
    若 $A$ 严格对角占优或不可约对角占优，则 $A$ 非奇异，并且 Jacobi 迭代与 G-S 迭代都收敛。

??? note "证明"
    **要证**：$A$ 非奇异，且 $\rho(B)<1$、$\rho(L_1)<1$，其中 $B=D^{-1}(L+U)$、$L_1=(D-L)^{-1}U$。

    **已知**：$A$ 严格对角占优或不可约对角占优，$A=D-L-U$。

    **第一步**：反设 $A\boldsymbol{x}=\boldsymbol{0}$ 有非零解，归一化使 $\|\boldsymbol{x}\|_\infty=1$ 并取 $|x_i|=1$。若 $A$ 严格对角占优，则

    $$|a_{ii}|=|a_{ii}x_i|=\Big|\sum_{j\ne i}a_{ij}x_j\Big|\le\sum_{j\ne i}|a_{ij}|,$$

    矛盾。若 $A$ 不可约对角占优，令 $S=\{i:|x_i|=1\}$、$T=\{i:|x_i|<1\}$；$T=\varnothing$ 时同上矛盾，否则由不可约性存在 $a_{ik}\ne0$（$i\in S,k\in T$），于是

    $$|a_{ii}|\le\sum_{j\in S, j\ne i}|a_{ij}|+\sum_{j\in T}|a_{ij}||x_j|<\sum_{j\ne i}|a_{ij}|,$$

    仍矛盾。故 $A$ 非奇异。

    **第二步**：设 $|\lambda|\ge1$ 是 $B$ 的特征值。由第一步同样的论证，$\lambda D-L-U$ 仍是非奇异的对角占优型矩阵，但

    $$\det(\lambda I-B)=\det(D^{-1})\det(\lambda D-L-U)=0,$$

    矛盾，故 $\rho(B)<1$。同理，若 $|\lambda|\ge1$ 是 $L_1$ 的特征值，则 $\lambda D-\lambda L-U$ 也是非奇异的对角占优型矩阵，且 $\det(\lambda I-L_1)=\det((D-L)^{-1})\det(\lambda D-\lambda L-U)=0$，矛盾，故 $\rho(L_1)<1$。

    **结论**：$A$ 非奇异，由定理 2.1 知 Jacobi 与 G-S 迭代均收敛。 $\square$

若 $A$ 对称、对角元全为正且严格（或不可约）对角占优，则 $A$ 正定：对任意 $\lambda\le0$，$A-\lambda I$ 仍为同类矩阵而非奇异，故 $A$ 无特征值 $\le0$。

!!! abstract "定理 3.2（对称矩阵的 Jacobi 判据）"
    设 $A$ 对称且 $a_{ii}>0$。则 Jacobi 迭代收敛当且仅当 $A$ 与 $2D-A$ 都正定。

??? note "证明"
    **要证**：$\rho(B)<1$ 当且仅当 $A$、$2D-A$ 正定。

    **已知**：$B=I-D^{-1}A$，$D=\operatorname{diag}(a_{ii})>0$，$A$ 对称。

    **第一步**：$B=D^{-1/2}(I-D^{-1/2}AD^{-1/2})D^{1/2}$ 与对称矩阵相似，故 $B$ 的特征值全为实数。

    **第二步**：$\rho(B)<1$ 等价于 $I-B$ 与 $I+B$ 的特征值全正，而 $I-B=D^{-1/2}(D^{-1/2}AD^{-1/2})D^{1/2}$、$I+B=D^{-1/2}(2I-D^{-1/2}AD^{-1/2})D^{1/2}$，故等价于 $A$ 与 $2D-A$ 正定。

    **结论**：判据成立。 $\square$

若 $A$ 对称正定，则 G-S 迭代也收敛，这是定理 5.1 中 SOR 取 $\omega=1$ 的特例。

## 4. 收敛速度与模型问题

收敛性只回答“是否收敛”，还需比较“多快”。设迭代矩阵为 $M$，误差满足 $\|\boldsymbol{y}^{(k)}\|\le\|M^k\|\|\boldsymbol{y}^{(0)}\|$。

!!! abstract "定义 4.1（平均与渐近收敛速度）"
    称 $R_k(M)=-\frac1k\ln\|M^k\|$ 为 $k$ 次迭代的**平均收敛速度**，称 $R_\infty(M)=\lim_{k\to\infty}R_k(M)$ 为**渐近收敛速度**。迭代收敛时 $R_k>0$ 对充分大的 $k$ 成立，误差每次迭代平均缩小 $e^{-R_k}$ 倍。若 $M$ 对称，则 $\|M^k\|_2=\rho(M)^k$，此时 $R_k(M)=-\ln\rho(M)$ 与 $k$ 无关。

!!! abstract "定理 4.1（渐近收敛速度的谱半径表示）"
    对任意迭代矩阵 $M$，

    $$R_\infty(M)=-\ln\rho(M).$$

??? note "证明"
    **要证**：$\lim_{k\to\infty}\|M^k\|^{1/k}=\rho(M)$。

    **已知**：$\rho(M^k)\le\|M^k\|\le\|M\|^k$。

    **第一步**：由 $\rho(M)^k=\rho(M^k)\le\|M^k\|$ 得 $\rho(M)\le\|M^k\|^{1/k}$。

    **第二步**：任给 $\varepsilon>0$，令 $B_\varepsilon=M/(\rho(M)+\varepsilon)$，则 $\rho(B_\varepsilon)<1$，故 $B_\varepsilon^k\to0$；于是 $k$ 充分大时 $\|M^k\|\le(\rho(M)+\varepsilon)^k$，即 $\|M^k\|^{1/k}\le\rho(M)+\varepsilon$。

    **结论**：令 $\varepsilon\to0$ 得极限为 $\rho(M)$，取负对数即得。 $\square$

考虑单位正方形上的 Poisson 方程 $-\Delta u=f$、$u|_{\partial\Omega}=0$。取步长 $h=1/n$，在内部节点用五点差分

$$4u_{ij}-(u_{i+1,j}+u_{i-1,j}+u_{i,j+1}+u_{i,j-1})=h^2f_{ij},\qquad 1\le i,j\le n-1.$$

按自然顺序排列节点得到矩阵 $A=T_{n-1}\otimes I+I\otimes T_{n-1}$（$T_{n-1}$ 为对角元 $2$、次对角元 $-1$ 的三对角阵），其特征值为

$$\lambda_{pq}=2\left(2-\cos\frac{p\pi}{n}-\cos\frac{q\pi}{n}\right),\qquad 1\le p,q\le n-1.$$

!!! abstract "命题 4.1（模型问题的收敛速度）"
    对上述五点差分矩阵，Jacobi 迭代矩阵 $B=I-\frac14A$ 满足

    $$\rho(B)=\cos\frac{\pi}{n},\qquad R_\infty(B)=-\ln\cos h\pi\sim\frac{\pi^2h^2}{2}\ (h\to0),$$

    G-S 迭代矩阵 $L_1$ 满足 $\rho(L_1)=\rho(B)^2$，从而

    $$R_\infty(L_1)=2R_\infty(B)\sim\pi^2h^2\quad(h\to0).$$

??? note "推导"
    **要证**：$\rho(B)=\cos\frac{\pi}{n}$、$\rho(L_1)=\rho(B)^2$ 及两个渐近式。

    **已知**：$\lambda_{pq}$ 如上式，$B=I-\frac14A$，$L_1=(D-L)^{-1}U$。

    **第一步**：$B$ 的特征值为 $\mu_{pq}=1-\frac14\lambda_{pq}=\frac12\left(\cos\frac{p\pi}{n}+\cos\frac{q\pi}{n}\right)$，模最大者在 $p=q=1$ 取到，故 $\rho(B)=\cos\frac{\pi}{n}$。

    **第二步**：在 G-S 特征方程中作变换 $\xi_{ij}=\lambda^{(i+j)/2}V_{ij}$，约化为 $\sqrt{\lambda}\,V_{ij}=\frac14(V_{i-1,j}+V_{i+1,j}+V_{i,j-1}+V_{i,j+1})$，即 $\sqrt{\lambda}$ 是 $B$ 的特征值，故非零的 $\lambda$ 为 $B$ 特征值的平方，$\rho(L_1)=\rho(B)^2$。

    **结论**：由 $-\ln\cos t\sim t^2/2$ 得两个渐近式。 $\square$

于是 G-S 的渐近收敛速度约为 Jacobi 的两倍，但两者同为 $O(h^2)$；SOR 可把量级提高到 $O(h)$（见下节）。每步运算量与存储量也是评价迭代法的重要指标：Jacobi 与 G-S 每步约 $O(N^2)$ 次乘除（$N$ 为方程组阶数），稀疏情形还可更低，且都不需对 $A$ 做分解。

## 5. 逐次超松弛迭代法

G-S 迭代可写成 $\boldsymbol{x}^{(k+1)}=\boldsymbol{x}^{(k)}+\Delta\boldsymbol{x}$，其中 $\Delta\boldsymbol{x}$ 是 G-S 对当前向量的修正。在修正前乘以松弛因子 $\omega$，得到逐次超松弛（SOR）方法；它以 $\omega=1$ 包含 G-S，并可通过调节 $\omega$ 加速。

!!! abstract "定义 5.1（SOR 迭代）"
    设 $A=D-L-U$、$D$ 可逆，$\omega>0$ 称为松弛因子。逐次超松弛迭代为

    $$\boldsymbol{x}^{(k+1)}=(1-\omega)\boldsymbol{x}^{(k)}+\omega\left(D^{-1}L\boldsymbol{x}^{(k+1)}+D^{-1}U\boldsymbol{x}^{(k)}+D^{-1}\boldsymbol{b}\right).$$

    由于 $(I-\omega D^{-1}L)^{-1}$ 存在，可写成 $\boldsymbol{x}^{(k+1)}=L_\omega\boldsymbol{x}^{(k)}+\omega(D-\omega L)^{-1}\boldsymbol{b}$，其中

    $$L_\omega=(D-\omega L)^{-1}\big[(1-\omega)D+\omega U\big]$$

    为 SOR 迭代矩阵。分量形式为

    $$x_i^{(k+1)}=(1-\omega)x_i^{(k)}+\frac{\omega}{a_{ii}}\left(b_i-\sum_{j<i}a_{ij}x_j^{(k+1)}-\sum_{j>i}a_{ij}x_j^{(k)}\right).$$

    $\omega=1$ 时退化为 G-S，$\omega>1$ 为超松弛，$0<\omega<1$ 为低松弛。取 $G=(D-\omega L)/\omega$ 可知 SOR 迭代与 $A\boldsymbol{x}=\boldsymbol{b}$ 相容。

!!! abstract "定理 5.1（SOR 的收敛性）"
    (1) SOR 迭代收敛当且仅当 $\rho(L_\omega)<1$；(2) SOR 迭代收敛的必要条件是 $0<\omega<2$；(3) 若 $A$ 对称正定，则对任意 $0<\omega<2$，SOR 迭代收敛；取 $\omega=1$ 得 G-S 收敛。

??? note "证明"
    **要证**：(2) 的必要性，以及 $A$ 对称正定时 $0<\omega<2$ 推出 $\rho(L_\omega)<1$。

    **已知**：$L_\omega=(I-\omega D^{-1}L)^{-1}\big[(1-\omega)I+\omega D^{-1}U\big]$，$\det(I-\omega D^{-1}L)=1$，$\det\big[(1-\omega)I+\omega D^{-1}U\big]=(1-\omega)^n$；(1) 即定理 2.1。

    **第一步**：若 $\rho(L_\omega)<1$，则 $|\det L_\omega|=\prod_i|\lambda_i|<1$。由已知得 $|\det L_\omega|=|1-\omega|^n<1$，故 $|1-\omega|<1$，即 $0<\omega<2$。

    **第二步**：设 $A$ 对称正定，$\lambda$ 为 $L_\omega$ 的特征值，$L_\omega\boldsymbol{x}=\lambda\boldsymbol{x}$ 等价于 $\big[(1-\omega)D+\omega L^{\mathrm{T}}\big]\boldsymbol{x}=\lambda(D-\omega L)\boldsymbol{x}$。左乘 $\boldsymbol{x}^*$，记 $\delta=\boldsymbol{x}^*D\boldsymbol{x}>0$、$\alpha+i\beta=\boldsymbol{x}^*L\boldsymbol{x}$，则 $\boldsymbol{x}^*L^{\mathrm{T}}\boldsymbol{x}=\alpha-i\beta$，且

    $$|\lambda|^2=\frac{\big[(1-\omega)\delta+\omega\alpha\big]^2+\omega^2\beta^2}{(\delta-\omega\alpha)^2+\omega^2\beta^2}.$$

    分子减分母等于 $\omega\delta(\delta-2\alpha)(\omega-2)$，而 $\delta-2\alpha=\boldsymbol{x}^*A\boldsymbol{x}>0$，故 $0<\omega<2$ 时 $|\lambda|^2<1$，即 $\rho(L_\omega)<1$。

    **结论**：(2) 与 (3) 成立。 $\square$

为选取使谱半径最小的 $\omega$，需要 Jacobi 矩阵与 SOR 矩阵特征值之间的关系；它可由“相容次序”这一结构性质保证。

!!! abstract "定义 5.2（相容次序）"
    若存在 $\{1,\dots,n\}$ 的不交分块 $S_1,\dots,S_t$（并集为全部指标），使任意非对角非零元 $a_{ij}\ne0$（$i\ne j$）满足：当 $i\in S_r$ 时，$j<i$ 蕴涵 $j\in S_{r-1}$，$j>i$ 蕴涵 $j\in S_{r+1}$，则称 $A$ **具有相容次序**。

!!! abstract "定理 5.2（相容次序下的最佳松弛因子）"
    设 $A$ 具有相容次序、对角元全不为零，且 Jacobi 矩阵 $B=D^{-1}(L+U)$ 的特征值全为实数。则若 $\mu$ 是 $B$ 的特征值，$-\mu$ 也是；当 $\omega\ne1$ 时，$\lambda$ 是 $L_\omega$ 的特征值当且仅当存在 $B$ 的特征值 $\mu$ 使

    $$(\lambda+\omega-1)^2=\omega^2\mu^2\lambda.$$

    进而若 $\rho(B)<1$、$0<\omega<2$，则 SOR 收敛，最佳松弛因子与相应谱半径为

    $$\omega_{\mathrm{opt}}=\frac{2}{1+\sqrt{1-\rho(B)^2}},\qquad \rho(L_{\omega_{\mathrm{opt}}})=\omega_{\mathrm{opt}}-1=\frac{1-\sqrt{1-\rho(B)^2}}{1+\sqrt{1-\rho(B)^2}}.$$

    并且 $\rho(L_1)=\rho(B)^2$、$R_\infty(L_1)=2R_\infty(B)$；当 $\rho(B)\to1^-$ 时 $R_\infty(L_{\omega_{\mathrm{opt}}})\sim2\sqrt{2R_\infty(B)}$。

??? note "证明"
    **要证**：特征值关系式，以及最佳松弛因子与相应谱半径。

    **已知**：$A$ 具有相容次序，$B=D^{-1}(L+U)$ 的特征值全为实数，$L_\omega=(D-\omega L)^{-1}[(1-\omega)D+\omega U]$。

    **第一步**：按相容次序重排指标，$A$ 化为对角块为对角阵的块三对角阵，重排仅相当于排列相似，不改变 $L_\omega$ 的谱。对第 $r$ 块分量作变换 $u_r=\lambda^{r/2}V_r$，代入 $[ (\lambda+\omega-1)D-\lambda\omega L-\omega U ]u=0$，约去 $\omega\lambda^{(r+1)/2}$ 后得

    $$H_{r-1}V_{r-1}+\frac{\lambda+\omega-1}{\omega\lambda^{1/2}}D_rV_r+K_rV_{r+1}=0,$$

    与 $B$ 的特征方程比较可知 $\frac{\lambda+\omega-1}{\omega\lambda^{1/2}}$ 是 $B$ 的特征值，即得 $(\lambda+\omega-1)^2=\omega^2\mu^2\lambda$；逆推同理。

    **第二步**：把上式看作 $\lambda$ 的二次方程，判别式为 $\Delta=\omega^2\mu^2-4(\omega-1)$。令 $\omega_\mu=2/(1+\sqrt{1-\mu^2})$：当 $0<\omega\le\omega_\mu$ 时两根非负，较大者随 $\omega$ 严格递减；当 $\omega_\mu<\omega<2$ 时两根共轭，模为 $\omega-1$。固定 $\omega$ 时 $\max(|\lambda_+|,|\lambda_-|)$ 随 $|\mu|$ 不减，故取 $\mu=\rho(B)$ 最坏；在 $\omega_{\mathrm{opt}}=\omega_{\rho(B)}$ 处两根重合，谱半径为 $\omega_{\mathrm{opt}}-1$。

    **结论**：特征值关系与最佳参数公式成立，其余结论由 $R_\infty=-\ln\rho$ 得到。 $\square$

若 $A$ 对称正定且具有相容次序，则 $B$ 的特征值全为实数且 $\rho(B)<1$：$B$ 相似于对称矩阵，G-S 迭代收敛，而相容次序下 $\rho(L_1)=\rho(B)^2$。

对模型问题，$\rho(B)=\cos(\pi h)$，$\sqrt{1-\rho(B)^2}=\sin(\pi h)$，故 $\omega_{\mathrm{opt}}=2/(1+\sin\pi h)$，$\rho(L_{\omega_{\mathrm{opt}}})=(1-\sin\pi h)/(1+\sin\pi h)$，$R_\infty(L_{\omega_{\mathrm{opt}}})\sim2\pi h$，比 Jacobi 与 G-S 的 $O(h^2)$ 高一个量级。实际计算中 $\omega_{\mathrm{opt}}$ 未知，可用不同 $\omega$ 试算、比较相同次数后的残量来近似选取；谱半径曲线在最优值左侧陡降、右侧缓升，因此宁可选得稍大一些。

## 例题

!!! example "例 6.1（二阶矩阵的迭代矩阵与最佳松弛因子）"
    设 $A=\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$，$\boldsymbol{b}=(1,1)^{\mathrm{T}}$。求 Jacobi、G-S 的迭代矩阵及谱半径，再求 SOR 的最佳松弛因子。

??? note "解答"
    这里 $D=2I$，$-L=\begin{pmatrix}0&0\\-1&0\end{pmatrix}$，$-U=\begin{pmatrix}0&-1\\0&0\end{pmatrix}$。于是

    $$B=D^{-1}(L+U)=\begin{pmatrix}0&1/2\\1/2&0\end{pmatrix},\qquad \rho(B)=\frac12.$$

    又 $D-L=\begin{pmatrix}2&0\\-1&2\end{pmatrix}$，$(D-L)^{-1}=\begin{pmatrix}1/2&0\\1/4&1/2\end{pmatrix}$，故

    $$L_1=(D-L)^{-1}U=\begin{pmatrix}0&1/2\\0&1/4\end{pmatrix},\qquad \rho(L_1)=\frac14.$$

    $A$ 对称且具有相容次序，$B$ 的特征值全为实数，由定理 5.2

    $$\omega_{\mathrm{opt}}=\frac{2}{1+\sqrt{1-1/4}}\approx1.0718,\qquad \rho(L_{\omega_{\mathrm{opt}}})=\omega_{\mathrm{opt}}-1\approx0.0718.$$

    两种迭代都收敛，G-S 的谱半径为 Jacobi 的平方，与 $\rho(L_1)=\rho(B)^2$ 一致。

!!! example "例 6.2（模型问题 $h=0.1$ 的三种迭代比较）"
    对平面 Poisson 边值问题的五点差分格式取 $n=10$、$h=0.1$，求 $\rho(B)$、$\omega_{\mathrm{opt}}$ 及三种迭代的渐近收敛速度，并估计将误差缩小 $10^6$ 倍所需的步数。

??? note "解答"
    由命题 4.1，

    $$\rho(B)=\cos\frac{\pi}{10}\approx0.95106,\qquad R_\infty(B)=-\ln\rho(B)\approx0.0502.$$

    G-S 的渐近速度是它的两倍，$R_\infty(L_1)=2R_\infty(B)\approx0.1003$。又 $\sqrt{1-\rho(B)^2}=\sin(\pi/10)\approx0.30902$，

    $$\omega_{\mathrm{opt}}=\frac{2}{1+\sin(\pi/10)}\approx1.5279,\qquad \rho(L_{\omega_{\mathrm{opt}}})=\omega_{\mathrm{opt}}-1\approx0.5279,$$

    于是 $R_\infty(L_{\omega_{\mathrm{opt}}})=-\ln0.5279\approx0.6388$。误差按 $e^{-kR_\infty}$ 衰减，令 $kR_\infty\ge\ln10^6\approx13.82$，得 Jacobi 约 $275$ 步、G-S 约 $138$ 步、最优 SOR 约 $22$ 步，SOR 快一个量级。

## 习题

1. 设 $B\in\mathbb{R}^{n\times n}$ 满足 $\rho(B)=0$。证明：对任意 $\boldsymbol{g}$ 与初值，迭代 $\boldsymbol{x}^{(k+1)}=B\boldsymbol{x}^{(k)}+\boldsymbol{g}$ 最多迭代 $n$ 次就得到精确解。
2. 验证：对

   $$A_1=\begin{pmatrix}2&-1&1\\1&1&1\\1&1&-2\end{pmatrix},\qquad A_2=\begin{pmatrix}1&2&-2\\1&1&1\\2&2&1\end{pmatrix},$$

   $A_1$ 的 Jacobi 迭代发散而 G-S 收敛；$A_2$ 的 Jacobi 迭代收敛而 G-S 发散。
3. 对 Jacobi 迭代引入参数 $\omega>0$，得 JOR 迭代 $\boldsymbol{x}^{(k+1)}=(I-\omega D^{-1}A)\boldsymbol{x}^{(k)}+\omega D^{-1}\boldsymbol{b}$。证明：若 Jacobi 迭代收敛，则 $0<\omega\le1$ 时 JOR 迭代收敛。

??? note "习题答案"
    **1.** 由 $\rho(B)=0$ 知 $B$ 的全部特征值为零，特征多项式为 $\lambda^n$，由 Cayley–Hamilton 定理 $B^n=0$。迭代的极限 $\boldsymbol{x}^*$ 满足 $\boldsymbol{x}^*=B\boldsymbol{x}^*+\boldsymbol{g}$，故 $\boldsymbol{x}^{(n)}-\boldsymbol{x}^*=B^n(\boldsymbol{x}^{(0)}-\boldsymbol{x}^*)=\boldsymbol{0}$。

    **2.** 对 $A_1$，$D=\operatorname{diag}(2,1,-2)$，计算得 $B$ 的特征值为 $0,\pm\mathrm{i}\sqrt5/2$，故 $\rho(B)=\sqrt5/2>1$，Jacobi 发散；$L_1=(D-L)^{-1}U$ 的特征值为 $0,-\frac12,-\frac12$，故 $\rho(L_1)=\frac12<1$，G-S 收敛。对 $A_2$，$D=I$，$B=I-A_2$ 满足 $B^3=0$，故 $\rho(B)=0$；$L_1$ 的特征值为 $0,2,2$，故 $\rho(L_1)=2>1$，G-S 发散。

    **3.** Jacobi 迭代矩阵为 $B=D^{-1}(L+U)$。JOR 迭代矩阵 $M_\omega=(1-\omega)I+\omega B$，其特征值为 $1-\omega+\omega\lambda_i$，其中 $\lambda_i$ 为 $B$ 的特征值。若 Jacobi 收敛，则 $|\lambda_i|<1$。$0<\omega\le1$ 时 $1-\omega\ge0$，于是

    $$|1-\omega+\omega\lambda_i|\le1-\omega+\omega|\lambda_i|<1-\omega+\omega=1,$$

    故 $\rho(M_\omega)<1$，JOR 迭代收敛。

## 相关页面

- 先修：[向量范数与矩阵范数](norms.md)、[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)
- 后续：[Krylov 子空间方法与共轭梯度法](krylov-cg.md)、[特征值问题的数值方法](eigenvalue.md)
- 背景：[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)
