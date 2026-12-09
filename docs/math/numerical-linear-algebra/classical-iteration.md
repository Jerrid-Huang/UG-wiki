# 古典迭代法

直接法之外的另一种思路是迭代：从初值出发，按固定格式逐步逼近解。本页介绍 Jacobi、Gauss-Seidel 与 SOR 三种古典迭代法，给出收敛的充要条件与常用充分条件，并讨论收敛速度与最佳松弛因子的选取。

!!! tip "前置与后续"
    前置：[向量范数与矩阵范数](norms.md)、[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)。后续阅读：[Krylov 子空间方法与共轭梯度法](krylov-cg.md)、[特征值问题的数值方法](eigenvalue.md)；方程组迭代解法概览见[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)。

## 1. 迭代法的基本框架

!!! abstract "定义 1.1（单步定常迭代）"
    设 $A\in\mathbb{R}^{n\times n}$ 非奇异，$A=M-N$ 且 $M$ 可逆。给定初值 $\boldsymbol{x}^{(0)}$，按
    
    $$M\boldsymbol{x}^{(k+1)}=N\boldsymbol{x}^{(k)}+\boldsymbol{b},\qquad k=0,1,2,\dots$$
    
    产生的序列称为**单步定常迭代**（one-step stationary iteration）。若 $G=M^{-1}N$，则
    
    $$\boldsymbol{x}^{(k+1)}=G\boldsymbol{x}^{(k)}+M^{-1}\boldsymbol{b}.$$
    
    称 $G$ 为**迭代矩阵**（iteration matrix）。

设 $\boldsymbol{x}^*=A^{-1}\boldsymbol{b}$ 是精确解，则 $\boldsymbol{x}^*$ 是不动点：$\boldsymbol{x}^*=G\boldsymbol{x}^*+M^{-1}\boldsymbol{b}$。两式相减得误差递推 $\boldsymbol{e}^{(k+1)}=G\boldsymbol{e}^{(k)}$，于是

$$\boldsymbol{e}^{(k)}=G^k\boldsymbol{e}^{(0)}.$$

可见迭代是否收敛完全由 $G$ 的幂是否趋于零决定，而与右端 $\boldsymbol{b}$ 无关。实际计算中还需给出停止准则，常用相邻两次迭代的差 $\|\boldsymbol{x}^{(k+1)}-\boldsymbol{x}^{(k)}\|\le\varepsilon$ 或残差 $\|\boldsymbol{b}-A\boldsymbol{x}^{(k)}\|\le\varepsilon$ 来控制。由于 $\boldsymbol{x}^{(k+1)}-\boldsymbol{x}^{(k)}=(G-I)\boldsymbol{e}^{(k)}$，停止准则与误差之间还差一个与 $\|G-I\|$ 有关的因子。

!!! abstract "定理 1.1（收敛的充要条件）"
    设 $G$ 是定义 1.1 中的迭代矩阵，$\boldsymbol{f}=M^{-1}\boldsymbol{b}$。则对任意初值 $\boldsymbol{x}^{(0)}$，迭代 $\boldsymbol{x}^{(k+1)}=G\boldsymbol{x}^{(k)}+\boldsymbol{f}$ 收敛（即 $\boldsymbol{x}^{(k)}\to\boldsymbol{x}^*=A^{-1}\boldsymbol{b}$）的充要条件是
    
    $$\rho(G)<1.$$
    
    此时迭代矩阵的谱半径越小，收敛越快。

??? note "证明"
    **要证**：$G^k\boldsymbol{e}^{(0)}\to\boldsymbol{0}$ 对任意误差初值 $\boldsymbol{e}^{(0)}$ 成立，当且仅当 $\rho(G)<1$；等价地说，迭代对任意初值收敛的充要条件是一切特征值的模都小于 $1$。

    由误差表达式 $\boldsymbol{e}^{(k)}=G^k\boldsymbol{e}^{(0)}$，对任意 $\boldsymbol{e}^{(0)}$ 都有 $G^k\boldsymbol{e}^{(0)}\to\boldsymbol{0}$，等价于 $G^k\to 0$。
    
    设 $G$ 的 Jordan 标准形为 $J$，则 $G^k\to0$ 当且仅当 $J^k\to0$。每个 Jordan 块 $J_i=\lambda_iI+N_i$ 满足
    
    $$J_i^k=\sum_{j=0}^{m_i-1}\binom{k}{j}\lambda_i^{k-j}N_i^j,$$
    
    其中 $N_i$ 是幂零矩阵。当 $|\lambda_i|<1$ 时，$k^{m_i-1}|\lambda_i|^k\to0$，故 $J_i^k\to0$；当某个 $|\lambda_i|\ge1$ 时，$\lambda_i^k$ 不趋于零，$J_i^k$ 也不趋于零。因此 $G^k\to0$ 当且仅当所有特征值模小于 $1$，即 $\rho(G)<1$。$\square$

定理 1.1 把收敛性问题化归为谱半径的计算。实际中精确谱半径难以求出，因此还需要只依赖矩阵元素的充分条件（见 §3）。与直接法不同，迭代法在有限步内一般得不到精确解，但它只需存储原矩阵，特别适合大型稀疏问题。

## 2. Jacobi、Gauss-Seidel 与 SOR

设 $A=D+L+U$，其中 $D$ 为对角部分，$L$ 与 $U$ 分别为严格下三角与严格上三角部分。对三种经典分裂 $A=M-N$，得到三种迭代法。

!!! abstract "定义 2.1（三种古典迭代法）"
    设 $A=D+L+U$ 且 $D$ 可逆。
    
    **Jacobi 迭代**：取 $M=D$、$N=-(L+U)$，迭代矩阵 $G_J=-D^{-1}(L+U)$，分量形式为
    
    $$x_i^{(k+1)}=\frac{1}{a_{ii}}\left(b_i-\sum_{j\ne i}a_{ij}x_j^{(k)}\right).$$
    
    **Gauss-Seidel 迭代**：取 $M=D+L$、$N=-U$，迭代矩阵 $G_{GS}=-(D+L)^{-1}U$，分量形式为
    
    $$x_i^{(k+1)}=\frac{1}{a_{ii}}\left(b_i-\sum_{j<i}a_{ij}x_j^{(k+1)}-\sum_{j>i}a_{ij}x_j^{(k)}\right).$$
    
    **逐次超松弛迭代（SOR）**：取 $M=(D+\omega L)/\omega$、$N=((1-\omega)D-\omega U)/\omega$，其中 $\omega>0$ 称为**松弛因子**（relaxation parameter），迭代矩阵为
    
    $$G_\omega=(D+\omega L)^{-1}\big((1-\omega)D-\omega U\big),$$
    
    分量形式为
    
    $$x_i^{(k+1)}=(1-\omega)x_i^{(k)}+\frac{\omega}{a_{ii}}\left(b_i-\sum_{j<i}a_{ij}x_j^{(k+1)}-\sum_{j>i}a_{ij}x_j^{(k)}\right).$$

当 $\omega=1$ 时 SOR 退化为 Gauss-Seidel 迭代；$0<\omega<1$ 称为**低松弛**，$1<\omega<2$ 称为**超松弛**。Gauss-Seidel 与 SOR 在计算新分量时立即使用已更新的值，因此通常比 Jacobi 收敛更快，但也更难并行。

三者的每步运算量都约为 $O(n^2)$（稀疏矩阵可降到 $O(n)$），远小于 LU 分解的 $O(n^3)$；它们的优势在于保持矩阵的稀疏性，不需要存储分解因子。Jacobi 迭代的各个分量可以同时更新，天然适合并行；Gauss-Seidel 与 SOR 则必须按分量顺序推进。

!!! example "例 2.1（Jacobi 迭代两步）"
    设 $A=\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$，$\boldsymbol{b}=(1,1)^T$，取 $\boldsymbol{x}^{(0)}=\boldsymbol{0}$，计算 Jacobi 迭代的前两步。

??? note "解答"
    迭代格式为 $x_1^{(k+1)}=(1+x_2^{(k)})/2$，$x_2^{(k+1)}=(1+x_1^{(k)})/2$。于是
    
    $$\boldsymbol{x}^{(1)}=(0.5,0.5)^T,\qquad \boldsymbol{x}^{(2)}=(0.75,0.75)^T.$$
    
    精确解为 $\boldsymbol{x}^*=(1,1)^T$，迭代正在向它靠近。

## 3. 收敛的充要条件与充分条件

定理 1.1 已经给出充要条件 $\rho(G)<1$。但对大规模矩阵计算谱半径并不现实，下面给出两个常用的充分条件。

!!! abstract "定理 3.1（严格对角占优的收敛性）"
    设 $A=(a_{ij})$ **严格行对角占优**（strictly row diagonally dominant），即
    
    $$|a_{ii}|>\sum_{j\ne i}|a_{ij}|,\qquad i=1,2,\dots,n.$$
    
    则 Jacobi 迭代与 Gauss-Seidel 迭代均收敛。

??? note "证明"
    **要证**：严格行对角占优推出 $\rho(G_J)<1$ 与 $\rho(G_{GS})<1$，即 Jacobi 与 Gauss-Seidel 两种迭代都收敛。

    对 Jacobi 迭代，
    
    $$\|G_J\|_\infty=\max_i\frac{1}{|a_{ii}|}\sum_{j\ne i}|a_{ij}|<1,$$
    
    由 $\rho(G_J)\le\|G_J\|_\infty<1$ 知 Jacobi 收敛。
    
    对 Gauss-Seidel 迭代，记
    
    $$\mu=\max_i\frac{\sum_{j>i}|a_{ij}|}{|a_{ii}|-\sum_{j<i}|a_{ij}|}<1.$$
    
    设 $\boldsymbol{y}=G_{GS}\boldsymbol{x}$ 且 $\|\boldsymbol{x}\|_\infty\le1$。由 $(D+L)\boldsymbol{y}=-U\boldsymbol{x}$ 得
    
    $$|a_{ii}||y_i|\le\sum_{j<i}|a_{ij}||y_j|+\sum_{j>i}|a_{ij}||x_j|.$$
    
    对 $i$ 归纳可证 $|y_i|\le\mu$，故 $\|G_{GS}\|_\infty\le\mu<1$，Gauss-Seidel 收敛。$\square$

当 $A$ 对称正定时，还有更强的结论：**Ostrowski–Reich 定理**指出，若 $A$ 对称正定且 $0<\omega<2$，则 SOR 迭代收敛。特别地，$\omega=1$ 时 Gauss-Seidel 收敛。这一结论不要求对角占优，因此在偏微分方程离散化得到的矩阵上应用很广。

SOR 收敛的一个必要条件是 $0<\omega<2$：由 Kahan 定理，$\rho(G_\omega)\ge|\omega-1|$，故 $\omega\le0$ 或 $\omega\ge2$ 时谱半径不小于 $1$，迭代不可能对任意初值收敛。

值得注意的是，对角占优只保证收敛，并不保证 Gauss-Seidel 一定快于 Jacobi；但对许多实际问题（如 Poisson 方程离散化），Gauss-Seidel 的谱半径约为 Jacobi 的平方，收敛速度明显占优。

!!! example "例 3.1（迭代矩阵的谱半径）"
    对例 2.1 的矩阵 $A$，求 $G_J$ 与 $G_{GS}$ 的谱半径，并比较收敛速度。

??? note "解答"
    $D=2I$，$L=\begin{pmatrix}0&0\\-1&0\end{pmatrix}$，$U=\begin{pmatrix}0&-1\\0&0\end{pmatrix}$。于是
    
    $$G_J=-D^{-1}(L+U)=\begin{pmatrix}0&1/2\\1/2&0\end{pmatrix},\qquad \rho(G_J)=\frac12.$$
    
    又 $(D+L)^{-1}=\begin{pmatrix}1/2&0\\1/4&1/2\end{pmatrix}$，故
    
    $$G_{GS}=-(D+L)^{-1}U=\begin{pmatrix}0&1/2\\0&1/4\end{pmatrix},\qquad \rho(G_{GS})=\frac14.$$
    
    两者都收敛，且 Gauss-Seidel 的谱半径更小，收敛更快。

## 4. 收敛速度与最佳松弛因子

### 4.1 渐近收敛速度

迭代法的快慢由迭代矩阵的谱半径刻画。称

$$R(G)=-\ln\rho(G)$$

为**渐近收敛速度**（asymptotic convergence rate）。若要使误差缩小 $10^{-t}$ 倍，所需迭代次数约为 $t\ln10/R(G)$。谱半径越接近 $1$，收敛越慢。

更一般地，第 $k$ 步的**平均收敛速度**定义为 $R_k=-\frac{1}{k}\ln\|G^k\|$。由 $\|G^k\|^{1/k}\to\rho(G)$ 可知 $R_k\to R(G)$，即渐近速度刻画的是长期平均收敛快慢。

### 4.2 相容次序与最优参数

对 SOR 迭代，松弛因子 $\omega$ 的选择直接影响谱半径。存在一类称为**相容次序**（consistently ordered）的矩阵，其 Jacobi 矩阵与 SOR 矩阵的特征值有明确关系。典型的例子是二维 Poisson 方程的五点差分矩阵：它的 Jacobi 矩阵特征值为 $\mu_{pq}=\frac{1}{2}(\cos p\pi h+\cos q\pi h)$，取 $p=q=1$ 得谱半径 $\rho(G_J)=\cos(\pi h)<1$，恰好满足定理 4.1 的条件。

!!! abstract "定理 4.1（最佳松弛因子）"
    设 $A$ 是相容次序矩阵，$G_J$ 的特征值全为实数且 $\rho(G_J)<1$。则 SOR 迭代对 $0<\omega<2$ 收敛，且使谱半径最小的松弛因子为
    
    $$\omega_{\mathrm{opt}}=\frac{2}{1+\sqrt{1-\rho(G_J)^2}},$$
    
    此时 $\rho(G_{\omega_{\mathrm{opt}}})=\omega_{\mathrm{opt}}-1$。

??? note "证明"
    **要证**：相容次序矩阵的 SOR 迭代矩阵谱半径在 $\omega=\omega_{\mathrm{opt}}=2/(1+\sqrt{1-\rho(G_J)^2})$ 处取到最小，且此时 $\rho(G_{\omega_{\mathrm{opt}}})=\omega_{\mathrm{opt}}-1$。

    对相容次序矩阵，SOR 迭代矩阵的特征值 $\lambda$ 与 Jacobi 矩阵的特征值 $\mu$ 满足
    
    $$(\lambda+\omega-1)^2=\lambda\omega^2\mu^2.$$
    
    固定 $\mu$，上式是 $\lambda$ 的二次方程。当 $\omega$ 增大时，$|\lambda|$ 随 $|\mu|$ 增大而增大，故最坏情形出现在 $|\mu|=\rho(G_J)$。在最优情形，二次方程有重根，判别式为零：
    
    $$\omega^2\rho(G_J)^2+4(1-\omega)=0,$$
    
    解得 $\omega_{\mathrm{opt}}=2/(1+\sqrt{1-\rho(G_J)^2})$。代回特征值关系得 $\lambda=\omega_{\mathrm{opt}}-1$，即 $\rho(G_{\omega_{\mathrm{opt}}})=\omega_{\mathrm{opt}}-1$。$\square$

!!! example "例 4.1（模型问题的收敛速度）"
    对二维 Poisson 方程在 $100\times100$ 网格上离散得到的矩阵，Jacobi 迭代矩阵的谱半径约为 $\rho(G_J)=\cos(\pi/101)\approx0.9995$。求最佳松弛因子与所需的迭代次数。

??? note "解答"
    由定理 4.1，
    
    $$\omega_{\mathrm{opt}}=\frac{2}{1+\sqrt{1-0.9995^2}}\approx\frac{2}{1+0.0316}\approx1.939,$$
    
    且 $\rho(G_{\omega_{\mathrm{opt}}})\approx0.939$。若要求误差缩小 $10^{-6}$，Jacobi 约需 $\ln(10^{-6})/\ln(0.9995)\approx2.8\times10^4$ 步，而最优 SOR 约需 $\ln(10^{-6})/\ln(0.939)\approx2.2\times10^2$ 步，快了约两个数量级。

这一例子说明：对大型稀疏方程组，选择适当的松弛因子可以把迭代次数从 $O(n^2)$ 降到 $O(n)$，这也是 SOR 在古典迭代法中占据重要地位的原因。

因此，评价一个迭代法不能只看迭代次数，还要同时考虑每步运算量、存储需求与并行性；这三者共同决定了实际求解时间。

最古老的 Richardson 迭代取 $M=I$、$N=I-A$，是最简单的定常迭代；通过选择不同的分裂 $M$，可以把 Jacobi、Gauss-Seidel 与 SOR 纳入同一框架。

实际计算中精确谱半径往往难以获得，因此常结合残差下降曲线与迭代矩阵范数估计来判断是否收敛。

## 例题

!!! example "例 5.1（SOR 的一步计算）"
    对 $A=\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$，$\boldsymbol{b}=(1,1)^T$，取 $\omega=1.5$、$\boldsymbol{x}^{(0)}=\boldsymbol{0}$，计算 SOR 迭代的第一步。

??? note "解答"
    由 SOR 分量公式，
    
    $$x_1^{(1)}=(1-1.5)\cdot0+\frac{1.5}{2}(1-0)=0.75,$$
    
    $$x_2^{(1)}=(1-1.5)\cdot0+\frac{1.5}{2}(1-(-1)\cdot0.75)=0.75\times1.75=1.3125.$$
    
    即 $\boldsymbol{x}^{(1)}=(0.75,1.3125)^T$。与例 2.1 的 Jacobi 一步相比，SOR 在第二个分量上利用了刚更新的 $x_1^{(1)}$，推进更快，但可能出现超调。

## 习题

1. 对 $A=\begin{pmatrix}4&-1&0\\-1&4&-1\\0&-1&4\end{pmatrix}$，写出 Jacobi 与 Gauss-Seidel 的迭代矩阵。
2. 证明：若 $A$ 严格列对角占优，则 Jacobi 迭代收敛。
3. 设 $A=\begin{pmatrix}1&2\\2&1\end{pmatrix}$，求 $G_J$ 与 $G_{GS}$ 的谱半径，判断两种迭代是否收敛。
4. 设 $\rho(G_J)=0.9$，求 SOR 的最佳松弛因子与对应的谱半径，并估计迭代次数减少的倍数。

??? note "习题答案"
    **1.** $D=4I$，$L=\begin{pmatrix}0&0&0\\-1&0&0\\0&-1&0\end{pmatrix}$，$U=\begin{pmatrix}0&-1&0\\0&0&-1\\0&0&0\end{pmatrix}$，故 $G_J=-D^{-1}(L+U)$，$G_{GS}=-(D+L)^{-1}U$。
    
    **2.** 列对角占优等价于 $A^T$ 行对角占优；$G_J$ 与 $G_J^T$ 有相同特征值，故 $\rho(G_J)=\rho(G_J^T)\le\|G_J^T\|_\infty<1$。
    
    **3.** $G_J=\begin{pmatrix}0&-2\\-2&0\end{pmatrix}$，$\rho(G_J)=2>1$，Jacobi 发散。$G_{GS}=\begin{pmatrix}0&-2\\0&4\end{pmatrix}$，$\rho(G_{GS})=4>1$，Gauss-Seidel 也发散。
    
    **4.** $\omega_{\mathrm{opt}}=2/(1+\sqrt{1-0.81})=2/(1+\sqrt{0.19})\approx1.393$，$\rho=0.393$。迭代次数比约为 $\ln(0.9)/\ln(0.393)\approx0.105/0.933\approx0.11$，即约减少到原来的 $1/9$。

## 相关页面

- 先修：[向量范数与矩阵范数](norms.md)、[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)
- 后续：[Krylov 子空间方法与共轭梯度法](krylov-cg.md)、[特征值问题的数值方法](eigenvalue.md)
- 背景：[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)

## 教材出处

教材：*数值线性代数*（徐树方、高立、张平文，第二版，北京大学出版社），第 4 章。