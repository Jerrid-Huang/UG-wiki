# Krylov 子空间方法与共轭梯度法

对大型稀疏对称正定方程组，直接法会破坏稀疏性，古典迭代法又往往太慢。Krylov 子空间方法只在“由矩阵与初始残差生成的子空间”中寻找近似解，其中共轭梯度法是求解对称正定问题的代表算法。本页从最速下降法出发，推导共轭梯度法，讨论其收敛性与预处理，最后给出 Krylov 子空间的一般框架。

!!! tip "前置与后续"
    前置：[古典迭代法](classical-iteration.md)、[向量范数与矩阵范数](norms.md)。后续阅读：[特征值问题的数值方法](eigenvalue.md)、[奇异值分解与低秩逼近](svd.md)；稀疏方程组的工程背景见[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)。

## 1. 最速下降法

### 1.1 二次泛函与精确线搜索

设 $A\in\mathbb{R}^{n\times n}$ 对称正定，$\boldsymbol{b}\in\mathbb{R}^n$。求解 $A\boldsymbol{x}=\boldsymbol{b}$ 等价于最小化二次泛函

$$\varphi(\boldsymbol{x})=\frac12\boldsymbol{x}^TA\boldsymbol{x}-\boldsymbol{b}^T\boldsymbol{x}.$$

因为 $\nabla\varphi(\boldsymbol{x})=A\boldsymbol{x}-\boldsymbol{b}=-\boldsymbol{r}(\boldsymbol{x})$，驻点就是方程组的解。把 $\boldsymbol{x}$ 写成 $\boldsymbol{x}^*+\boldsymbol{e}$（$\boldsymbol{x}^*=A^{-1}\boldsymbol{b}$），则

$$\varphi(\boldsymbol{x})=\frac12\|\boldsymbol{e}\|_A^2+\text{常数},\qquad \|\boldsymbol{e}\|_A=\sqrt{\boldsymbol{e}^TA\boldsymbol{e}}.$$

因此最小化 $\varphi$ 等价于最小化误差的 **$A$ 范数** $\|\cdot\|_A$。$A$ 范数把“误差大小”按矩阵 $A$ 的尺度加权：在 $A$ 的特征值较大的方向上，同样的坐标误差会被放大得更多。

**最速下降法**（steepest descent method）沿负梯度方向（即残差方向）前进，步长取使 $\varphi$ 最小的精确线搜索值：

$$\boldsymbol{x}^{(k+1)}=\boldsymbol{x}^{(k)}+\alpha_k\boldsymbol{r}^{(k)},\qquad \alpha_k=\frac{(\boldsymbol{r}^{(k)})^T\boldsymbol{r}^{(k)}}{(\boldsymbol{r}^{(k)})^TA\boldsymbol{r}^{(k)}}.$$

!!! abstract "定理 1.1（最速下降法的收敛性）"
    设 $A$ 对称正定，$\kappa=\operatorname{cond}_2(A)$。则最速下降法产生的迭代满足
    
    $$\|\boldsymbol{x}^{(k)}-\boldsymbol{x}^*\|_A\le\left(\frac{\kappa-1}{\kappa+1}\right)^k\|\boldsymbol{x}^{(0)}-\boldsymbol{x}^*\|_A.$$

??? note "证明"
    **要证**：当 $A$ 对称正定、$\kappa=\operatorname{cond}_2(A)$ 时，最速下降法的误差满足

    $$\|\boldsymbol{x}^{(k)}-\boldsymbol{x}^*\|_A\le\left(\frac{\kappa-1}{\kappa+1}\right)^k\|\boldsymbol{x}^{(0)}-\boldsymbol{x}^*\|_A.$$

    记 $\boldsymbol{e}^{(k)}=\boldsymbol{x}^{(k)}-\boldsymbol{x}^*$，则 $\boldsymbol{r}^{(k)}=-A\boldsymbol{e}^{(k)}$。由精确线搜索，
    
    $$\|\boldsymbol{e}^{(k+1)}\|_A^2=\|\boldsymbol{e}^{(k)}\|_A^2-\frac{\big((\boldsymbol{e}^{(k)})^TA^2\boldsymbol{e}^{(k)}\big)^2}{(\boldsymbol{e}^{(k)})^TA^3\boldsymbol{e}^{(k)}}.$$
    
    对对称正定矩阵应用 Kantorovich 不等式
    
    $$\frac{(\boldsymbol{r}^T\boldsymbol{r})^2}{(\boldsymbol{r}^TA\boldsymbol{r})(\boldsymbol{r}^TA^{-1}\boldsymbol{r})}\ge\frac{4\lambda_{\min}\lambda_{\max}}{(\lambda_{\min}+\lambda_{\max})^2},$$
    
    可得 $\|\boldsymbol{e}^{(k+1)}\|_A^2\le\left(\frac{\kappa-1}{\kappa+1}\right)^2\|\boldsymbol{e}^{(k)}\|_A^2$。把此式递推 $k$ 步并开方，得

    $$\|\boldsymbol{e}^{(k)}\|_A\le\left(\frac{\kappa-1}{\kappa+1}\right)^k\|\boldsymbol{e}^{(0)}\|_A,$$

    代回 $\boldsymbol{e}^{(k)}=\boldsymbol{x}^{(k)}-\boldsymbol{x}^*$ 即得定理 1.1 的估计。$\square$

### 1.2 收敛速度的直觉

这个界说明：条件数越大，最速下降法越慢；当 $\kappa$ 很大时收敛因子接近 $1$，误差几乎不下降。几何上，二次泛函的等值线是狭长的椭球，负梯度方向在长轴附近来回摆动，每步只走很小的一步。后面的共轭梯度法通过选取 $A$ 共轭方向显著改善了这一情形。

!!! example "例 1.1（最速下降法两步）"
    设 $A=\operatorname{diag}(1,10)$，$\boldsymbol{b}=(1,1)^T$，$\boldsymbol{x}^{(0)}=\boldsymbol{0}$，计算最速下降法的前两步。

??? note "解答"
    $\boldsymbol{r}^{(0)}=(1,1)^T$，$\alpha_0=(1+1)/(1+10)=2/11$，故 $\boldsymbol{x}^{(1)}=(2/11,2/11)^T$。此时
    
    $$\boldsymbol{r}^{(1)}=\left(\frac{9}{11},-\frac{9}{11}\right)^T,\qquad \alpha_1=\frac{162/121}{81/121+810/121}=\frac{2}{11},$$
    
    于是 $\boldsymbol{x}^{(2)}=(40/121,4/121)^T$。精确解为 $(1,0.1)^T$，两步后仍有明显误差，说明最速下降法在 $\kappa=10$ 时收敛并不快。

## 2. 共轭梯度法

### 2.1 共轭方向

最速下降法每步都在同一方向上“重复劳动”。共轭梯度法（conjugate gradient method, CG）要求搜索方向关于 $A$ 共轭：

$$\boldsymbol{p}_i^TA\boldsymbol{p}_j=0\qquad(i\ne j).$$

在 $n$ 维空间中，最多 $n$ 个非零的 $A$ 共轭方向就张成整个空间，因此 CG 在精确算术下至多 $n$ 步得到精确解。共轭方向可以看作正交性在 $A$ 内积 $\langle\boldsymbol{u},\boldsymbol{v}\rangle_A=\boldsymbol{u}^TA\boldsymbol{v}$ 下的推广，正是这一点使各步的极小化互不干扰。

若没有共轭性，沿新方向极小化会破坏此前各步已经达到的最优性，算法就必须反复修正旧方向；共轭性保证每步只需沿一个新方向前进一次。

从 $\boldsymbol{x}^{(0)}$、$\boldsymbol{r}^{(0)}=\boldsymbol{b}-A\boldsymbol{x}^{(0)}$、$\boldsymbol{p}^{(0)}=\boldsymbol{r}^{(0)}$ 出发，CG 的迭代格式为

$$\alpha_k=\frac{(\boldsymbol{r}^{(k)})^T\boldsymbol{r}^{(k)}}{(\boldsymbol{p}^{(k)})^TA\boldsymbol{p}^{(k)}},\qquad \boldsymbol{x}^{(k+1)}=\boldsymbol{x}^{(k)}+\alpha_k\boldsymbol{p}^{(k)},$$

$$\boldsymbol{r}^{(k+1)}=\boldsymbol{r}^{(k)}-\alpha_kA\boldsymbol{p}^{(k)},\qquad \beta_k=\frac{(\boldsymbol{r}^{(k+1)})^T\boldsymbol{r}^{(k+1)}}{(\boldsymbol{r}^{(k)})^T\boldsymbol{r}^{(k)}},\qquad \boldsymbol{p}^{(k+1)}=\boldsymbol{r}^{(k+1)}+\beta_k\boldsymbol{p}^{(k)}.$$

每个新方向由当前残差与前一个方向组合而成，这种三项递推使 CG 只需存储少量向量，每步运算量为 $O(n)$（稀疏矩阵）或 $O(n^2)$（稠密矩阵）。与 GMRES 不同，CG 不需要保存历史方向，因此内存占用是常数级的。

!!! abstract "定理 2.1（CG 的有限终止性）"
    设 $A$ 对称正定。CG 在精确算术下产生的残差满足
    
    $$(\boldsymbol{r}^{(i)})^T\boldsymbol{r}^{(j)}=0\quad(i\ne j),\qquad (\boldsymbol{p}^{(i)})^TA\boldsymbol{p}^{(j)}=0\quad(i\ne j),$$
    
    且至多 $n$ 步得到精确解。

??? note "证明"
    **要证**：CG 的残差两两正交 $(\boldsymbol{r}^{(i)})^T\boldsymbol{r}^{(j)}=0$、搜索方向两两 $A$ 共轭 $(\boldsymbol{p}^{(i)})^TA\boldsymbol{p}^{(j)}=0$（$i\ne j$），因而在精确算术下至多 $n$ 步即得精确解。

    由 CG 的递推关系可以归纳证明：$\boldsymbol{r}^{(k)}$ 与 $\boldsymbol{p}^{(k)}$ 都属于 Krylov 子空间 $\mathcal{K}_{k+1}(A,\boldsymbol{r}^{(0)})=\operatorname{span}\{\boldsymbol{r}^{(0)},A\boldsymbol{r}^{(0)},\dots,A^k\boldsymbol{r}^{(0)}\}$；并且 $\boldsymbol{x}^{(k)}$ 在 $\boldsymbol{x}^{(0)}+\mathcal{K}_k$ 上最小化 $\|\boldsymbol{x}-\boldsymbol{x}^*\|_A$。
    
    设 $\boldsymbol{x}^{(k)}=\boldsymbol{x}^{(0)}+q_{k-1}(A)\boldsymbol{r}^{(0)}$，则误差 $\boldsymbol{e}^{(k)}=p_k(A)\boldsymbol{e}^{(0)}$，其中 $p_k$ 是满足 $p_k(0)=1$ 的 $k$ 次多项式。CG 的构造保证 $p_k$ 使 $\|p_k(A)\boldsymbol{e}^{(0)}\|_A$ 最小。
    
    当 $k=n$ 时，取 $p_n(t)=\prod_{i=1}^{n}(1-t/\lambda_i)$，由 Cayley–Hamilton 定理 $p_n(A)=0$，故 $\boldsymbol{e}^{(n)}=0$。有限终止性得证。$\square$

!!! example "例 2.1（CG 两步精确）"
    对例 1.1 的 $A=\operatorname{diag}(1,10)$、$\boldsymbol{b}=(1,1)^T$，用 CG 求解。

??? note "解答"
    $\boldsymbol{r}^{(0)}=\boldsymbol{p}^{(0)}=(1,1)^T$，$\alpha_0=2/11$，$\boldsymbol{x}^{(1)}=(2/11,2/11)^T$，$\boldsymbol{r}^{(1)}=(9/11,-9/11)^T$。
    
    $$\beta_0=\frac{162/121}{2}=\frac{81}{121},\qquad \boldsymbol{p}^{(1)}=\left(\frac{180}{121},-\frac{18}{121}\right)^T.$$
    
    计算 $\alpha_1=11/20$，于是
    
    $$\boldsymbol{x}^{(2)}=\boldsymbol{x}^{(1)}+\alpha_1\boldsymbol{p}^{(1)}=(1,0.1)^T=\boldsymbol{x}^*.$$
    
    二维问题两步收敛，与定理 2.1 一致。

## 3. 收敛性分析

### 3.1 多项式逼近视角

CG 的误差满足 $\boldsymbol{e}^{(k)}=p_k(A)\boldsymbol{e}^{(0)}$，其中 $p_k$ 取遍满足 $p_k(0)=1$ 的 $k$ 次多项式。因此收敛速度取决于用多项式在 $A$ 的谱上逼近零的能力。

!!! abstract "定理 3.1（CG 的收敛率）"
    设 $A$ 对称正定，$\kappa=\operatorname{cond}_2(A)$。则
    
    $$\|\boldsymbol{x}^{(k)}-\boldsymbol{x}^*\|_A\le2\left(\frac{\sqrt{\kappa}-1}{\sqrt{\kappa}+1}\right)^k\|\boldsymbol{x}^{(0)}-\boldsymbol{x}^*\|_A.$$

??? note "证明"
    **要证**：对对称正定的 $A$ 与 $\kappa=\operatorname{cond}_2(A)$，

    $$\|\boldsymbol{x}^{(k)}-\boldsymbol{x}^*\|_A\le2\left(\frac{\sqrt{\kappa}-1}{\sqrt{\kappa}+1}\right)^k\|\boldsymbol{x}^{(0)}-\boldsymbol{x}^*\|_A.$$

    由 CG 的最小化性质，$\|\boldsymbol{e}^{(k)}\|_A\le\|p_k(A)\boldsymbol{e}^{(0)}\|_A$ 对任意满足 $p_k(0)=1$ 的多项式成立。取 $p_k$ 为缩放后的 Chebyshev 多项式，使它在区间 $[\lambda_{\min},\lambda_{\max}]$ 上尽可能小。Chebyshev 多项式在该区间上的最大值满足
    
    $$\max_{t\in[\lambda_{\min},\lambda_{\max}]}|p_k(t)|\le2\left(\frac{\sqrt{\kappa}-1}{\sqrt{\kappa}+1}\right)^k.$$
    
    由于 $A$ 的特征值都落在该区间内，$\|p_k(A)\|_2$ 不超过上式右端；再结合 $\|\cdot\|_A$ 与 $\|\cdot\|_2$ 的等价性，得

    $$\|\boldsymbol{e}^{(k)}\|_A\le\|p_k(A)\boldsymbol{e}^{(0)}\|_A\le2\left(\frac{\sqrt{\kappa}-1}{\sqrt{\kappa}+1}\right)^k\|\boldsymbol{e}^{(0)}\|_A,$$

    这正是定理 3.1 的估计。$\square$

与最速下降法的 $\frac{\kappa-1}{\kappa+1}$ 相比，CG 的收敛因子是 $\frac{\sqrt{\kappa}-1}{\sqrt{\kappa}+1}$，相当于把条件数开方。例如 $\kappa=10^4$ 时，最速下降法的因子约为 $0.9998$，而 CG 约为 $0.980$，差距巨大。

当 $A$ 的特征值聚成少数几簇时，CG 的实际收敛往往快于上述最坏界：多项式只需在几个特征值附近取小值，不需要在整个区间上一致逼近零。这种**超线性收敛**现象是 CG 在实际问题中表现优异的重要原因。

## 4. 预处理共轭梯度法

### 4.1 预处理的思路

CG 的收敛速度由条件数决定，因此若能找到一个容易求逆的矩阵 $M$ 使 $M^{-1}A$ 的条件数远小于 $A$，就能显著加速。

!!! abstract "定义 4.1（预处理）"
    设 $M$ 对称正定且易于求解 $M\boldsymbol{z}=\boldsymbol{r}$。称 $M$ 为**预处理矩阵**（preconditioner），称在 $M^{-1}A$ 上运行 CG 的方法为**预处理共轭梯度法**（preconditioned conjugate gradient method, PCG）。

PCG 的迭代格式为

$$\boldsymbol{z}^{(k)}=M^{-1}\boldsymbol{r}^{(k)},\qquad \alpha_k=\frac{(\boldsymbol{r}^{(k)})^T\boldsymbol{z}^{(k)}}{(\boldsymbol{p}^{(k)})^TA\boldsymbol{p}^{(k)}},$$

$$\boldsymbol{x}^{(k+1)}=\boldsymbol{x}^{(k)}+\alpha_k\boldsymbol{p}^{(k)},\qquad \boldsymbol{r}^{(k+1)}=\boldsymbol{r}^{(k)}-\alpha_kA\boldsymbol{p}^{(k)},$$

$$\beta_k=\frac{(\boldsymbol{r}^{(k+1)})^T\boldsymbol{z}^{(k+1)}}{(\boldsymbol{r}^{(k)})^T\boldsymbol{z}^{(k)}},\qquad \boldsymbol{p}^{(k+1)}=\boldsymbol{z}^{(k+1)}+\beta_k\boldsymbol{p}^{(k)}.$$

PCG 的收敛性仍可由定理 3.1 描述，只需把 $\kappa$ 换成 $\operatorname{cond}_2(M^{-1}A)$。

预处理并不改变原方程的解，只是改变了算法所“看到”的几何形状：它把狭长椭球变得更接近球，从而让共轭方向更快覆盖整个空间。每步多解一次 $M\boldsymbol{z}=\boldsymbol{r}$，但若 $M$ 是稀疏矩阵或其分解易于计算，这点额外开销远小于迭代次数的减少。常见的预处理包括对角预处理（$M=\operatorname{diag}(A)$）、不完全 Cholesky 分解与 SSOR。

预处理的关键是平衡“近似程度”与“求解代价”：$M$ 取得越接近 $A$，条件数越小，但分解 $M$ 往往越贵；$M=I$ 时 PCG 退化为 CG。实际中常通过试验比较不同预处理的迭代次数与单步时间。

!!! example "例 4.1（对角预处理）"
    设 $A=\operatorname{diag}(1,100)$，取 $M=\operatorname{diag}(1,10)$，比较预处理前后的条件数。

??? note "解答"
    $\operatorname{cond}_2(A)=100$。而
    
    $$M^{-1}A=\operatorname{diag}(1,10),\qquad \operatorname{cond}_2(M^{-1}A)=10.$$
    
    条件数从 $100$ 降到 $10$，CG 收敛因子中的 $\sqrt{\kappa}$ 从 $10$ 降到约 $3.16$，迭代次数可望减少到原来的三分之一左右。

## 5. Krylov 子空间的一般框架

### 5.1 统一视角

CG 只是 Krylov 子空间方法的一个成员。给定 $A$ 与初始残差 $\boldsymbol{r}^{(0)}$，第 $k$ 个 Krylov 子空间定义为

$$\mathcal{K}_k(A,\boldsymbol{r}^{(0)})=\operatorname{span}\{\boldsymbol{r}^{(0)},A\boldsymbol{r}^{(0)},\dots,A^{k-1}\boldsymbol{r}^{(0)}\}.$$

所有 Krylov 方法都在仿射空间 $\boldsymbol{x}^{(0)}+\mathcal{K}_k$ 中寻找近似解，区别只在于选取的优化准则。随着 $k$ 增大，子空间逐渐扩张，残差单调不增（对 GMRES）或 $A$ 范数误差单调不增（对 CG）。

Krylov 方法的优点是完全不需要矩阵分解，只需要能够计算矩阵与向量的乘积；对稀疏矩阵而言，这往往比任何分解都便宜。

GMRES 的重启策略以损失收敛性为代价控制内存：重启长度为 $m$ 时最多保存 $m$ 个基向量，但收敛可能出现停滞。

CG 每步只有一次矩阵向量乘、两次内积与三次向量更新，天然适合并行与 GPU 实现。

!!! abstract "定义 5.1（Krylov 子空间方法）"
    若近似解 $\boldsymbol{x}^{(k)}$ 取自 $\boldsymbol{x}^{(0)}+\mathcal{K}_k(A,\boldsymbol{r}^{(0)})$，则称相应算法为 **Krylov 子空间方法**（Krylov subspace method）。
    
    - CG 在 $\boldsymbol{x}^{(0)}+\mathcal{K}_k$ 上最小化 $\|\boldsymbol{x}-\boldsymbol{x}^*\|_A$；
    - GMRES 在 $\boldsymbol{x}^{(0)}+\mathcal{K}_k$ 上最小化残差 $\|\boldsymbol{b}-A\boldsymbol{x}\|_2$，适用于非对称矩阵；
    - Lanczos 与 Arnoldi 过程分别为对称与非对称情形构造 $\mathcal{K}_k$ 的标准正交基。

GMRES 需要存储全部基向量，内存随迭代步数线性增长，实际中常配合重启策略；CG 的三项递推只需常数个向量，这是对称正定情形下 CG 特别受欢迎的原因。

Krylov 方法的另一类代表是求解特征值问题的 Lanczos 与 Arnoldi 方法：它们通过投影把大矩阵的特征值问题化为小矩阵问题，见[特征值问题的数值方法](eigenvalue.md)。

## 例题

!!! example "例 6.1（CG 与最速下降法的比较）"
    设 $A$ 是条件数 $\kappa=100$ 的 $n$ 阶对称正定矩阵（$n$ 很大），比较 CG 与最速下降法达到 $\|\boldsymbol{r}\|_2\le10^{-6}$ 所需的迭代次数。

??? note "解答"
    $\kappa=100$。最速下降法的收敛因子为 $(\kappa-1)/(\kappa+1)=99/101\approx0.980$，按定理 1.1 的界约需 $\ln(10^{-6})/\ln(0.980)\approx690$ 步；CG 的因子为 $(\sqrt{100}-1)/(\sqrt{100}+1)=9/11\approx0.818$，按定理 3.1 的界约需 $\ln(10^{-6})/\ln(0.818)\approx70$ 步。CG 快约十倍，与理论界一致。$\square$

## 习题

1. 写出最速下降法应用于 $A=\begin{pmatrix}2&0\\0&8\end{pmatrix}$、$\boldsymbol{b}=(2,8)^T$ 时的第一步迭代。
2. 证明 CG 的搜索方向关于 $A$ 共轭：$\boldsymbol{p}_i^TA\boldsymbol{p}_j=0$（$i\ne j$）。
3. 设 $A$ 对称正定，$\kappa=400$，分别估计最速下降法与 CG 的收敛因子。
4. 说明为什么预处理矩阵 $M$ 应满足“$M\approx A$ 且 $M\boldsymbol{z}=\boldsymbol{r}$ 易解”这两个条件。

??? note "习题答案"
    **1.** $\boldsymbol{r}^{(0)}=\boldsymbol{b}=(2,8)^T$，$\alpha_0=(4+64)/(2\cdot4+8\cdot64)=68/520=17/130$，$\boldsymbol{x}^{(1)}=(34/130,136/130)^T$。
    
    **2.** 由 CG 的构造，$\boldsymbol{p}_k$ 是 $\boldsymbol{r}^{(k)}$ 与旧方向的线性组合，而残差两两正交；再结合三项递推关系可归纳证明 $\boldsymbol{p}_i^TA\boldsymbol{p}_j=0$。
    
    **3.** 最速下降法因子 $(400-1)/(400+1)\approx0.995$；CG 因子 $(20-1)/(20+1)\approx0.905$。
    
    **4.** $M\approx A$ 使 $M^{-1}A$ 接近单位矩阵、条件数小，从而减少迭代次数；$M\boldsymbol{z}=\boldsymbol{r}$ 易解保证每步额外开销小，否则预处理带来的收益会被求解 $M$ 的代价抵消。

## 相关页面

- 先修：[古典迭代法](classical-iteration.md)、[向量范数与矩阵范数](norms.md)
- 后续：[特征值问题的数值方法](eigenvalue.md)、[奇异值分解与低秩逼近](svd.md)
- 背景：[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)

## 教材出处

教材：*数值线性代数*（徐树方、高立、张平文，第二版，北京大学出版社），第 4–5 章。