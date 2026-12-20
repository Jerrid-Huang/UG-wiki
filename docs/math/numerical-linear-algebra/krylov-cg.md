# Krylov 子空间方法与共轭梯度法

对大型稀疏对称正定方程组，矩阵分解代价高且会破坏稀疏性，而 Jacobi、Gauss–Seidel 等古典迭代法在条件数大时收敛缓慢。共轭梯度法无需预先估计参数，每步只需一次矩阵–向量乘法，在由矩阵与初始残差生成的 Krylov 子空间中逐步逼近解。本页从最速下降法出发，推导共轭梯度法及其收敛性，讨论预优（预处理）与一般 Krylov 子空间方法。

!!! tip "前置与后续"
    前置：[古典迭代法](classical-iteration.md)、[向量范数与矩阵范数](norms.md)、[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)。后续阅读：[特征值问题的数值方法](eigenvalue.md)、[奇异值分解与低秩逼近](svd.md)、[最小二乘问题](least-squares.md)；稀疏方程组的直接解法见[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)。

## 1. 最速下降法

设 $A\in\mathbb{R}^{n\times n}$ 对称正定，$\boldsymbol{b}\in\mathbb{R}^n$。求解 $A\boldsymbol{x}=\boldsymbol{b}$ 等价于极小化二次泛函 $\varphi(\boldsymbol{x})=\boldsymbol{x}^TA\boldsymbol{x}-2\boldsymbol{b}^T\boldsymbol{x}$，这一转化把线性方程组问题变成最优化问题，从而可以按“下山”的直觉构造迭代法。

!!! abstract "定理 1.1（二次泛函极小点与方程组的解）"
    设 $A$ 对称正定，$\varphi(\boldsymbol{x})=\boldsymbol{x}^TA\boldsymbol{x}-2\boldsymbol{b}^T\boldsymbol{x}$。则 $\boldsymbol{x}_*$ 是 $A\boldsymbol{x}=\boldsymbol{b}$ 的解，当且仅当 $\boldsymbol{x}_*$ 是 $\varphi$ 的极小点。

??? note "证明"
    **要证**：$A\boldsymbol{x}_*=\boldsymbol{b}$ 当且仅当 $\varphi(\boldsymbol{x}_*)\le\varphi(\boldsymbol{x})$ 对一切 $\boldsymbol{x}\in\mathbb{R}^n$ 成立。
    **已知**：$A=A^T\succ0$，$\varphi$ 如上定义。
    **第一步**：求驻点。由 $\nabla\varphi(\boldsymbol{x})=2(A\boldsymbol{x}-\boldsymbol{b})$，极小点必满足 $A\boldsymbol{x}_*=\boldsymbol{b}$。
    **第二步**：验证解必为极小点。若 $A\boldsymbol{x}_*=\boldsymbol{b}$，对任意 $\boldsymbol{y}\in\mathbb{R}^n$ 有

    $$\varphi(\boldsymbol{x}_*+\boldsymbol{y})=\varphi(\boldsymbol{x}_*)+\boldsymbol{y}^TA\boldsymbol{y}\ge\varphi(\boldsymbol{x}_*).$$

    **结论**：两个方向都成立，故命题得证。 $\square$

给定下降方向 $\boldsymbol{p}_k$，从 $\boldsymbol{x}_k$ 沿直线 $\boldsymbol{x}_k+\alpha\boldsymbol{p}_k$ 作精确线搜索。记 $\boldsymbol{r}_k=\boldsymbol{b}-A\boldsymbol{x}_k$，则

$$\varphi(\boldsymbol{x}_k+\alpha\boldsymbol{p}_k)=\alpha^2\boldsymbol{p}_k^TA\boldsymbol{p}_k-2\alpha\boldsymbol{r}_k^T\boldsymbol{p}_k+\varphi(\boldsymbol{x}_k),$$

令导数为零得步长 $\alpha_k=\boldsymbol{r}_k^T\boldsymbol{p}_k/(\boldsymbol{p}_k^TA\boldsymbol{p}_k)$，且 $\varphi(\boldsymbol{x}_{k+1})-\varphi(\boldsymbol{x}_k)=-(\boldsymbol{r}_k^T\boldsymbol{p}_k)^2/(\boldsymbol{p}_k^TA\boldsymbol{p}_k)$。只要 $\boldsymbol{r}_k^T\boldsymbol{p}_k\ne0$，泛函就严格下降。取负梯度方向 $\boldsymbol{p}_k=\boldsymbol{r}_k$ 即得**最速下降法**：

$$\alpha_k=\frac{\boldsymbol{r}_k^T\boldsymbol{r}_k}{\boldsymbol{r}_k^TA\boldsymbol{r}_k},\qquad \boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\alpha_k\boldsymbol{r}_k,\qquad \boldsymbol{r}_{k+1}=\boldsymbol{b}-A\boldsymbol{x}_{k+1}.$$

每步只需一次矩阵–向量乘法；当 $\boldsymbol{r}_k=\boldsymbol{0}$ 时已得解。为估计其收敛速度，先给出一个多项式估计。

!!! abstract "引理 1.1（多项式算子的 $A$ 范数估计）"
    设 $A$ 的特征值为 $0<\lambda_1\le\cdots\le\lambda_n$，$P$ 为多项式。则对任意 $\boldsymbol{x}\in\mathbb{R}^n$，

    $$\|P(A)\boldsymbol{x}\|_A\le\max_{1\le i\le n}|P(\lambda_i)|\,\|\boldsymbol{x}\|_A.$$

??? note "证明"
    **要证**：对任意多项式 $P$ 与 $\boldsymbol{x}\in\mathbb{R}^n$，有 $\|P(A)\boldsymbol{x}\|_A\le\max_i|P(\lambda_i)|\|\boldsymbol{x}\|_A$。
    **已知**：$A$ 对称正定，特征值 $\lambda_i$ 对应的特征向量 $\boldsymbol{y}_i$ 构成标准正交基。
    **第一步**：写 $\boldsymbol{x}=\sum_{i=1}^n\beta_i\boldsymbol{y}_i$。由 $P(A)\boldsymbol{y}_i=P(\lambda_i)\boldsymbol{y}_i$ 及 $\boldsymbol{y}_i^TA\boldsymbol{y}_j=\lambda_i\delta_{ij}$，得

    $$\|P(A)\boldsymbol{x}\|_A^2=\sum_{i=1}^n\lambda_i\beta_i^2P^2(\lambda_i).$$

    **第二步**：放缩得 $\sum_{i=1}^n\lambda_i\beta_i^2P^2(\lambda_i)\le\max_iP^2(\lambda_i)\sum_{i=1}^n\lambda_i\beta_i^2=\max_iP^2(\lambda_i)\|\boldsymbol{x}\|_A^2$。
    **结论**：两边开方即得 $\|P(A)\boldsymbol{x}\|_A\le\max_i|P(\lambda_i)|\|\boldsymbol{x}\|_A$。 $\square$

!!! abstract "定理 1.2（最速下降法的收敛性）"
    设 $A$ 的特征值为 $0<\lambda_1\le\cdots\le\lambda_n$，$\boldsymbol{x}_*=A^{-1}\boldsymbol{b}$。则最速下降法满足

    $$\|\boldsymbol{x}_k-\boldsymbol{x}_*\|_A\le\left(\frac{\lambda_n-\lambda_1}{\lambda_n+\lambda_1}\right)^k\|\boldsymbol{x}_0-\boldsymbol{x}_*\|_A.$$

??? note "证明"
    **要证**：上式对一切 $k\ge0$ 成立。
    **已知**：$A$ 对称正定，$\boldsymbol{e}_k=\boldsymbol{x}_k-\boldsymbol{x}_*$，$\boldsymbol{r}_k=-A\boldsymbol{e}_k$。
    **第一步**：由精确线搜索，对任意 $\alpha\in\mathbb{R}$ 有 $\varphi(\boldsymbol{x}_k)\le\varphi(\boldsymbol{x}_{k-1}+\alpha\boldsymbol{r}_{k-1})$。利用恒等式

    $$\varphi(\boldsymbol{x})+\boldsymbol{x}_*^TA\boldsymbol{x}_*=\|\boldsymbol{x}-\boldsymbol{x}_*\|_A^2,$$

    得 $\|\boldsymbol{e}_k\|_A^2\le\|(I-\alpha A)\boldsymbol{e}_{k-1}\|_A^2$。
    **第二步**：由引理 1.1，取 $P(t)=1-\alpha t$，得 $\|\boldsymbol{e}_k\|_A\le\max_i|1-\alpha\lambda_i|\|\boldsymbol{e}_{k-1}\|_A$。取 $\alpha=2/(\lambda_1+\lambda_n)$，则 $\max_i|1-\alpha\lambda_i|\le\max_{[\lambda_1,\lambda_n]}|1-\alpha t|=(\lambda_n-\lambda_1)/(\lambda_n+\lambda_1)$。
    **结论**：递推 $k$ 次即得所述估计。 $\square$

定理 1.2 表明收敛因子由特征值跨度控制；当 $\lambda_1\ll\lambda_n$ 时因子接近 $1$，收敛很慢。最速下降法只考虑当前点的局部最速下降，在狭长椭球上会在长轴方向来回摆动。下一节的共轭梯度法保留二次泛函框架，但用共轭方向消除这种重复。

## 2. 共轭梯度法及其基本性质

最速下降法每步都沿当前负梯度，下一步又会修正旧方向。共轭梯度法的想法是：第 $k$ 步不直接沿负梯度前进，而在由当前残差与上一步方向张成的二维平面内寻找使 $\varphi$ 下降最快的方向，并使新方向与此前方向关于 $A$ 共轭。

!!! abstract "引理 2.1（二维极小化与共轭方向）"
    设 $\boldsymbol{r}_k=\boldsymbol{b}-A\boldsymbol{x}_k\ne\boldsymbol{0}$，$\boldsymbol{p}_{k-1}$ 为已有方向且 $\boldsymbol{r}_k^T\boldsymbol{p}_{k-1}=0$。在平面

    $$\Pi=\{\boldsymbol{x}_k+\xi\boldsymbol{r}_k+\eta\boldsymbol{p}_{k-1}:\xi,\eta\in\mathbb{R}\}$$

    上极小化 $\varphi$，则极小点 $\widetilde{\boldsymbol{x}}=\boldsymbol{x}_k+\xi_0\boldsymbol{r}_k+\eta_0\boldsymbol{p}_{k-1}$ 满足 $\xi_0\ne0$，且

    $$\boldsymbol{p}_k=\frac1{\xi_0}(\widetilde{\boldsymbol{x}}-\boldsymbol{x}_k)=\boldsymbol{r}_k+\beta_{k-1}\boldsymbol{p}_{k-1},\qquad \beta_{k-1}=-\frac{\boldsymbol{r}_k^TA\boldsymbol{p}_{k-1}}{\boldsymbol{p}_{k-1}^TA\boldsymbol{p}_{k-1}}$$

    与 $\boldsymbol{p}_{k-1}$ 关于 $A$ 共轭。

??? note "证明"
    **要证**：平面上的极小点唯一且 $\xi_0\ne0$，按上式取 $\boldsymbol{p}_k$ 时 $\boldsymbol{p}_k^TA\boldsymbol{p}_{k-1}=0$。
    **已知**：$A\succ0$，$\boldsymbol{r}_k\ne0$，$\boldsymbol{r}_k^T\boldsymbol{p}_{k-1}=0$。
    **第一步**：记 $\psi(\xi,\eta)=\varphi(\boldsymbol{x}_k+\xi\boldsymbol{r}_k+\eta\boldsymbol{p}_{k-1})$。求偏导并令其为零，得

    $$\xi_0\boldsymbol{r}_k^TA\boldsymbol{r}_k+\eta_0\boldsymbol{r}_k^TA\boldsymbol{p}_{k-1}=\boldsymbol{r}_k^T\boldsymbol{r}_k,\qquad \xi_0\boldsymbol{r}_k^TA\boldsymbol{p}_{k-1}+\eta_0\boldsymbol{p}_{k-1}^TA\boldsymbol{p}_{k-1}=0.$$

    **第二步**：若 $\xi_0=0$，第二式给出 $\eta_0=0$，第一式就变成 $0=\boldsymbol{r}_k^T\boldsymbol{r}_k>0$，矛盾，故 $\xi_0\ne0$。又 $\boldsymbol{r}_k$ 与 $\boldsymbol{p}_{k-1}$ 不能共线（否则由 $\boldsymbol{r}_k^T\boldsymbol{p}_{k-1}=0$ 得 $\boldsymbol{r}_k=0$），故 $\psi$ 的 Hessian 正定，驻点唯一且为极小点。由第二式得 $\eta_0/\xi_0=-\boldsymbol{r}_k^TA\boldsymbol{p}_{k-1}/(\boldsymbol{p}_{k-1}^TA\boldsymbol{p}_{k-1})$。
    **第三步**：取 $\boldsymbol{p}_k=(\widetilde{\boldsymbol{x}}-\boldsymbol{x}_k)/\xi_0$ 即得所给表达式；于是 $\boldsymbol{p}_k^TA\boldsymbol{p}_{k-1}=\boldsymbol{r}_k^TA\boldsymbol{p}_{k-1}+\beta_{k-1}\boldsymbol{p}_{k-1}^TA\boldsymbol{p}_{k-1}=0$，且 $\boldsymbol{p}_k^T\boldsymbol{r}_k=\boldsymbol{r}_k^T\boldsymbol{r}_k>0$，故 $\boldsymbol{p}_k$ 是下降方向。
    **结论**：引理成立。 $\square$

由此得到 CG 的原始迭代格式：初始 $\boldsymbol{p}_0=\boldsymbol{r}_0$，且

$$\alpha_k=\frac{\boldsymbol{r}_k^T\boldsymbol{p}_k}{\boldsymbol{p}_k^TA\boldsymbol{p}_k},\quad \boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\alpha_k\boldsymbol{p}_k,\quad \boldsymbol{r}_{k+1}=\boldsymbol{r}_k-\alpha_kA\boldsymbol{p}_k,$$

$$\beta_k=-\frac{\boldsymbol{r}_{k+1}^TA\boldsymbol{p}_k}{\boldsymbol{p}_k^TA\boldsymbol{p}_k},\quad \boldsymbol{p}_{k+1}=\boldsymbol{r}_{k+1}+\beta_k\boldsymbol{p}_k.$$

!!! abstract "定义 2.1（Krylov 子空间）"
    设 $A\in\mathbb{R}^{n\times n}$，$\boldsymbol{r}_0\in\mathbb{R}^n$。由 $\boldsymbol{r}_0$ 与 $A$ 生成的 **Krylov 子空间** 定义为 $\mathcal{K}_k(A,\boldsymbol{r}_0)=\operatorname{span}\{\boldsymbol{r}_0,A\boldsymbol{r}_0,\dots,A^{k-1}\boldsymbol{r}_0\}$。

!!! abstract "定理 2.1（共轭梯度法的基本性质）"
    由 CG 产生的 $\{\boldsymbol{r}_i\}$ 与 $\{\boldsymbol{p}_i\}$ 满足：
    (1) $\boldsymbol{p}_i^T\boldsymbol{r}_j=0$（$0\le i<j\le k$）；
    (2) $\boldsymbol{r}_i^T\boldsymbol{r}_j=0$（$i\ne j$）；
    (3) $\boldsymbol{p}_i^TA\boldsymbol{p}_j=0$（$i\ne j$）；
    (4) $\operatorname{span}\{\boldsymbol{r}_0,\dots,\boldsymbol{r}_k\}=\operatorname{span}\{\boldsymbol{p}_0,\dots,\boldsymbol{p}_k\}=\mathcal{K}_{k+1}(A,\boldsymbol{r}_0)$。
    因而 $\{\boldsymbol{r}_i\}$ 是 $\mathcal{K}_{k+1}(A,\boldsymbol{r}_0)$ 的正交基，$\{\boldsymbol{p}_i\}$ 是其 $A$ 共轭基；在精确算术下 CG 至多 $n$ 步终止。

??? note "证明"
    **要证**：四条性质对一切 $k$ 成立。
    **已知**：$A$ 对称正定，$\boldsymbol{p}_0=\boldsymbol{r}_0$，迭代按上述原始格式进行。
    **第一步**：$k=1$ 时，由 $\boldsymbol{r}_1=\boldsymbol{r}_0-\alpha_0A\boldsymbol{r}_0$ 与 $\alpha_0=\boldsymbol{r}_0^T\boldsymbol{r}_0/(\boldsymbol{r}_0^TA\boldsymbol{r}_0)$ 得 $\boldsymbol{r}_1^T\boldsymbol{r}_0=0$；由 $\beta_0$ 的定义得 $\boldsymbol{p}_1^TA\boldsymbol{p}_0=0$。假设性质对 $k$ 成立。
    **第二步**：对 $0\le i\le k$，$\boldsymbol{p}_i^T\boldsymbol{r}_{k+1}=\boldsymbol{p}_i^T\boldsymbol{r}_k-\alpha_k\boldsymbol{p}_i^TA\boldsymbol{p}_k=0$（$i<k$ 用归纳假设，$i=k$ 用 $\alpha_k$ 的定义），故 (1) 成立。于是 $\boldsymbol{r}_{k+1}$ 与 $\operatorname{span}\{\boldsymbol{p}_0,\dots,\boldsymbol{p}_k\}=\operatorname{span}\{\boldsymbol{r}_0,\dots,\boldsymbol{r}_k\}$ 正交，得 (2)。
    **第三步**：对 $i<k$，由 $\boldsymbol{p}_i^TA\boldsymbol{r}_{k+1}=\alpha_i^{-1}(\boldsymbol{r}_i-\boldsymbol{r}_{i+1})^T\boldsymbol{r}_{k+1}=0$（性质 (2)）及 $\boldsymbol{p}_i^TA\boldsymbol{p}_k=0$，得 $\boldsymbol{p}_i^TA\boldsymbol{p}_{k+1}=0$；又 $\boldsymbol{p}_{k+1}^TA\boldsymbol{p}_k=\boldsymbol{r}_{k+1}^TA\boldsymbol{p}_k+\beta_k\boldsymbol{p}_k^TA\boldsymbol{p}_k=0$，故 (3) 成立。
    **第四步**：由归纳假设 $\boldsymbol{r}_k,\boldsymbol{p}_k\in\mathcal{K}_{k+1}(A,\boldsymbol{r}_0)$，递推式表明 $\boldsymbol{r}_{k+1},\boldsymbol{p}_{k+1}\in\mathcal{K}_{k+2}(A,\boldsymbol{r}_0)$；又由 (2)(3) 它们线性无关，故 (4) 对 $k+1$ 成立。 $\square$

利用定理 2.1 中的正交关系，可把原始格式化简为常用的对称形式（残差仍用 $\boldsymbol{r}_{k+1}=\boldsymbol{r}_k-\alpha_kA\boldsymbol{p}_k$ 更新）；给定 $\boldsymbol{x}_0$，令 $\boldsymbol{r}_0=\boldsymbol{b}-A\boldsymbol{x}_0$、$\boldsymbol{p}_0=\boldsymbol{r}_0$，按以下公式迭代至 $\boldsymbol{r}_k=\boldsymbol{0}$ 即得算法：

$$\alpha_k=\frac{\boldsymbol{r}_k^T\boldsymbol{r}_k}{\boldsymbol{p}_k^TA\boldsymbol{p}_k},\quad \beta_k=\frac{\boldsymbol{r}_{k+1}^T\boldsymbol{r}_{k+1}}{\boldsymbol{r}_k^T\boldsymbol{r}_k},\quad \boldsymbol{p}_{k+1}=\boldsymbol{r}_{k+1}+\beta_k\boldsymbol{p}_k.$$

!!! abstract "定理 2.2（Krylov 子空间上的极小化性质）"
    设 CG 运行到第 $k$ 步，$\boldsymbol{x}_*=A^{-1}\boldsymbol{b}$。则

    $$\|\boldsymbol{x}_k-\boldsymbol{x}_*\|_A=\min\{\|\boldsymbol{x}-\boldsymbol{x}_*\|_A:\boldsymbol{x}\in\boldsymbol{x}_0+\mathcal{K}_k(A,\boldsymbol{r}_0)\},$$

    等价地，$\varphi(\boldsymbol{x}_k)=\min\{\varphi(\boldsymbol{x}):\boldsymbol{x}\in\boldsymbol{x}_0+\mathcal{K}_k(A,\boldsymbol{r}_0)\}$。

??? note "证明"
    **要证**：上述两个极小化等式成立。
    **已知**：$A$ 对称正定，CG 在 $l$ 步终止（$\boldsymbol{r}_l=\boldsymbol{0}$）；若 $k\ge l$ 则 $\boldsymbol{x}_k=\boldsymbol{x}_*$，结论显然，以下设 $k<l$。
    **第一步**：由 $\boldsymbol{x}_k=\boldsymbol{x}_0+\sum_{i=0}^{k-1}\alpha_i\boldsymbol{p}_i$ 及定理 2.1(4)，仿射空间 $\boldsymbol{x}_0+\mathcal{K}_k(A,\boldsymbol{r}_0)$ 中的任意元素可写成 $\boldsymbol{x}=\boldsymbol{x}_0+\sum_{i=0}^{k-1}\gamma_i\boldsymbol{p}_i$，于是

    $$\boldsymbol{x}_*-\boldsymbol{x}=\sum_{i=0}^{k-1}(\alpha_i-\gamma_i)\boldsymbol{p}_i+\sum_{i=k}^{l-1}\alpha_i\boldsymbol{p}_i.$$

    **第二步**：由 $\boldsymbol{p}_i$ 两两 $A$ 共轭，右侧两组向量在 $A$ 内积下正交，故

    $$\|\boldsymbol{x}_*-\boldsymbol{x}\|_A^2=\left\|\sum_{i=0}^{k-1}(\alpha_i-\gamma_i)\boldsymbol{p}_i\right\|_A^2+\|\boldsymbol{x}_*-\boldsymbol{x}_k\|_A^2\ge\|\boldsymbol{x}_*-\boldsymbol{x}_k\|_A^2.$$

    **结论**：取 $\boldsymbol{x}$ 遍及仿射空间，下界在 $\boldsymbol{x}=\boldsymbol{x}_k$ 处取到；再由恒等式 $\varphi(\boldsymbol{x})+\boldsymbol{x}_*^TA\boldsymbol{x}_*=\|\boldsymbol{x}-\boldsymbol{x}_*\|_A^2$，两种极小化等价。 $\square$

定理 2.1 说明理论上 CG 是直接法，至多 $n$ 步可精确求解；定理 2.2 则说明它是 Krylov 子空间上的最优投影方法。实际计算中舍入误差会破坏正交性，且 $n$ 往往很大，因此通常把 CG 当作迭代法使用。

## 3. 实用共轭梯度法与收敛性

在有限精度下，$\boldsymbol{r}_i$ 之间的正交性会逐渐丢失，有限步终止性不再可靠；同时迭代 $n$ 步的代价也常不可接受。于是用残差范数与最大迭代次数控制停止，得到实用 CG。

**算法 3.1（实用共轭梯度法）** 给定 $\boldsymbol{x}$，令 $\boldsymbol{r}=\boldsymbol{b}-A\boldsymbol{x}$、$\rho=\boldsymbol{r}^T\boldsymbol{r}$、$k=0$。当 $\sqrt{\rho}>\varepsilon\|\boldsymbol{b}\|_2$ 且 $k<k_{\max}$ 时：$k\leftarrow k+1$；若 $k=1$ 则 $\boldsymbol{p}=\boldsymbol{r}$，否则取 $\beta=\rho/\widetilde{\rho}$、$\boldsymbol{p}=\boldsymbol{r}+\beta\boldsymbol{p}$（$\widetilde{\rho}$ 为上一轮的 $\rho$）；然后计算 $\boldsymbol{w}=A\boldsymbol{p}$、$\alpha=\rho/(\boldsymbol{p}^T\boldsymbol{w})$、$\boldsymbol{x}\leftarrow\boldsymbol{x}+\alpha\boldsymbol{p}$、$\boldsymbol{r}\leftarrow\boldsymbol{r}-\alpha\boldsymbol{w}$，并令 $\widetilde{\rho}\leftarrow\rho$、$\rho\leftarrow\boldsymbol{r}^T\boldsymbol{r}$。

CG 作为实用迭代法的优点有三：系数矩阵只通过 $\boldsymbol{p}\mapsto A\boldsymbol{p}$ 参与计算，能利用稀疏性并适用于只提供矩阵–向量乘法的场景；无需像 SOR 那样预先估计松弛因子等参数；每次迭代以向量运算为主，便于并行化。

!!! abstract "定理 3.1（$A=I+B$ 情形的有限终止）"
    设 $A=I+B$，$\operatorname{rank}(B)=r$。则 CG 至多 $r+1$ 步得到 $A\boldsymbol{x}=\boldsymbol{b}$ 的精确解。

??? note "证明"
    **要证**：CG 在至多 $r+1$ 步内使残差为零。
    **已知**：$A$ 对称正定，$A=I+B$，$\operatorname{rank}(B)=r$。
    **第一步**：对任意 $k$，$\operatorname{span}\{\boldsymbol{r}_0,A\boldsymbol{r}_0,\dots,A^k\boldsymbol{r}_0\}=\operatorname{span}\{\boldsymbol{r}_0,B\boldsymbol{r}_0,\dots,B^k\boldsymbol{r}_0\}$：由 $A\boldsymbol{v}=\boldsymbol{v}+B\boldsymbol{v}$、$B\boldsymbol{v}=A\boldsymbol{v}-\boldsymbol{v}$ 可互相线性表示。
    **第二步**：$B^j\boldsymbol{r}_0\in\operatorname{range}(B)$（$j\ge1$），故上式子空间含于 $\operatorname{span}\{\boldsymbol{r}_0\}+\operatorname{range}(B)$，维数不超过 $r+1$。
    **第三步**：若 CG 在第 $l$ 步首次出现 $\boldsymbol{r}_l=\boldsymbol{0}$，则非零残差 $\boldsymbol{r}_0,\dots,\boldsymbol{r}_{l-1}$ 两两正交且都在 $\mathcal{K}_l(A,\boldsymbol{r}_0)$ 中；后者维数不超过 $r+1$，故 $l\le r+1$。
    **结论**：CG 至多 $r+1$ 步终止。 $\square$

!!! abstract "定理 3.2（共轭梯度法的误差估计）"
    设 $\kappa_2=\|A\|_2\|A^{-1}\|_2=\lambda_n/\lambda_1$。CG 满足

    $$\|\boldsymbol{x}_k-\boldsymbol{x}_*\|_A\le2\left(\frac{\sqrt{\kappa_2}-1}{\sqrt{\kappa_2}+1}\right)^k\|\boldsymbol{x}_0-\boldsymbol{x}_*\|_A.$$

??? note "证明"
    **要证**：上述误差估计对一切 $k$ 成立。
    **已知**：$A$ 对称正定，特征值 $0<a=\lambda_1\le\cdots\le\lambda_n=b$，$\kappa_2=b/a$。
    **第一步**：任取 $\boldsymbol{x}=\boldsymbol{x}_0+\sum_{j=0}^{k-1}a_jA^j\boldsymbol{r}_0\in\boldsymbol{x}_0+\mathcal{K}_k(A,\boldsymbol{r}_0)$，令 $Q_k(t)=1-\sum_{j=0}^{k-1}a_jt^{j+1}$，则 $Q_k(0)=1$ 且

    $$\boldsymbol{x}_*-\boldsymbol{x}=A^{-1}Q_k(A)\boldsymbol{r}_0=Q_k(A)(\boldsymbol{x}_*-\boldsymbol{x}_0).$$

    由定理 2.2 与引理 1.1（其中 $\mathcal{P}_k$ 是满足 $P_k(0)=1$ 且次数不超过 $k$ 的实系数多项式全体），得

    $$\|\boldsymbol{x}_*-\boldsymbol{x}_k\|_A\le\min_{P_k\in\mathcal{P}_k}\max_{a\le\lambda\le b}|P_k(\lambda)|\|\boldsymbol{x}_*-\boldsymbol{x}_0\|_A.$$

    **第二步**：取 $P_k(t)=T_k\!\left(\frac{b+a-2t}{b-a}\right)\big/T_k\!\left(\frac{b+a}{b-a}\right)$，其中 $T_k$ 为第一类 Chebyshev 多项式。它在 $[a,b]$ 上满足 $|T_k|\le1$，故最大值为 $1/T_k\!\left(\frac{b+a}{b-a}\right)$。
    **第三步**：令 $q=(\sqrt{\kappa_2}-1)/(\sqrt{\kappa_2}+1)$，则 $\frac{b+a}{b-a}=\frac12(q+q^{-1})$，于是 $T_k\!\left(\frac{b+a}{b-a}\right)=\frac12(q^k+q^{-k})\ge\frac12q^{-k}$，从而该最大值不超过 $2q^k$。
    **结论**：合并以上各步即得估计。 $\square$

定理 3.2 的界通常偏保守，实际收敛常更快；关键在于 $A$ 的谱越集中、条件数越小，CG 收敛越快。若特征值聚集在少数点附近，多项式在这些点取零即可快速减小误差。这提示我们：与其直接求解病态方程组，不如先把它变成谱性质更好的等价方程组。

## 4. 预优共轭梯度法

为提高收敛速度，取对称正定矩阵 $C$，把 $A\boldsymbol{x}=\boldsymbol{b}$ 变为 $\widetilde A\widetilde{\boldsymbol{x}}=\widetilde{\boldsymbol{b}}$，其中

$$\widetilde A=C^{-1}AC^{-1},\qquad \widetilde{\boldsymbol{x}}=C\boldsymbol{x},\qquad \widetilde{\boldsymbol{b}}=C^{-1}\boldsymbol{b}.$$

!!! abstract "定义 4.1（预优矩阵与预优共轭梯度法）"
    设 $C$ 对称正定，$M=C^2$。将 CG 应用于 $\widetilde A=C^{-1}AC^{-1}$（其中 $\widetilde{\boldsymbol{x}}=C\boldsymbol{x}$、$\widetilde{\boldsymbol{b}}=C^{-1}\boldsymbol{b}$）所得的迭代称为**预优共轭梯度法**（preconditioned conjugate gradient method, PCG），$M$ 称为**预优矩阵**（preconditioner）。

!!! abstract "定理 4.1（预优共轭梯度法的迭代格式）"
    设 $C$ 对称正定，$M=C^2$。对 $\widetilde A=C^{-1}AC^{-1}$、$\widetilde{\boldsymbol{x}}=C\boldsymbol{x}$、$\widetilde{\boldsymbol{b}}=C^{-1}\boldsymbol{b}$ 应用 CG，并记 $\widetilde{\boldsymbol{x}}_k=C\boldsymbol{x}_k$、$\widetilde{\boldsymbol{r}}_k=C^{-1}\boldsymbol{r}_k$、$\widetilde{\boldsymbol{p}}_k=C\boldsymbol{p}_k$，则迭代等价于

    $$\boldsymbol{w}_k=A\boldsymbol{p}_k,\quad \alpha_k=\frac{\rho_k}{\boldsymbol{p}_k^T\boldsymbol{w}_k},\quad \boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\alpha_k\boldsymbol{p}_k,\quad \boldsymbol{r}_{k+1}=\boldsymbol{r}_k-\alpha_k\boldsymbol{w}_k,$$

    $$\boldsymbol{z}_{k+1}=M^{-1}\boldsymbol{r}_{k+1},\quad \rho_{k+1}=\boldsymbol{r}_{k+1}^T\boldsymbol{z}_{k+1},\quad \beta_k=\frac{\rho_{k+1}}{\rho_k},\quad \boldsymbol{p}_{k+1}=\boldsymbol{z}_{k+1}+\beta_k\boldsymbol{p}_k,$$

    初值 $\boldsymbol{r}_0=\boldsymbol{b}-A\boldsymbol{x}_0$、$\boldsymbol{z}_0=M^{-1}\boldsymbol{r}_0$、$\rho_0=\boldsymbol{r}_0^T\boldsymbol{z}_0$、$\boldsymbol{p}_0=\boldsymbol{z}_0$。

??? note "证明"
    **要证**：变换后的 CG 迭代可只用 $A$ 与 $M=C^2$ 表示，且公式如上。
    **已知**：$A,C$ 对称正定，$M=C^2$，$\widetilde{\boldsymbol{r}}_k=\widetilde{\boldsymbol{b}}-\widetilde A\widetilde{\boldsymbol{x}}_k=C^{-1}\boldsymbol{r}_k$。
    **第一步**：变换后 CG 的步长与残差递推为

    $$\widetilde\alpha_k=\frac{\widetilde{\boldsymbol{r}}_k^T\widetilde{\boldsymbol{r}}_k}{\widetilde{\boldsymbol{p}}_k^T\widetilde A\widetilde{\boldsymbol{p}}_k},\quad \widetilde{\boldsymbol{x}}_{k+1}=\widetilde{\boldsymbol{x}}_k+\widetilde\alpha_k\widetilde{\boldsymbol{p}}_k,\quad \widetilde{\boldsymbol{r}}_{k+1}=\widetilde{\boldsymbol{r}}_k-\widetilde\alpha_k\widetilde A\widetilde{\boldsymbol{p}}_k.$$

    **第二步**：代入变量代换。$\widetilde{\boldsymbol{p}}_k^T\widetilde A\widetilde{\boldsymbol{p}}_k=\boldsymbol{p}_k^TA\boldsymbol{p}_k$，$\widetilde{\boldsymbol{r}}_k^T\widetilde{\boldsymbol{r}}_k=\boldsymbol{r}_k^TM^{-1}\boldsymbol{r}_k=\boldsymbol{r}_k^T\boldsymbol{z}_k=\rho_k$，而 $\widetilde A\widetilde{\boldsymbol{p}}_k=C^{-1}A\boldsymbol{p}_k$；对 $\widetilde{\boldsymbol{r}}_{k+1}$ 的递推左乘 $C$、对 $\widetilde{\boldsymbol{x}}_{k+1}$ 的递推左乘 $C^{-1}$，得 $\boldsymbol{r}_{k+1}=\boldsymbol{r}_k-\widetilde\alpha_kA\boldsymbol{p}_k$、$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\widetilde\alpha_k\boldsymbol{p}_k$，故 $\alpha_k=\widetilde\alpha_k=\rho_k/(\boldsymbol{p}_k^T\boldsymbol{w}_k)$。
    **第三步**：方向递推 $\widetilde{\boldsymbol{p}}_{k+1}=\widetilde{\boldsymbol{r}}_{k+1}+\widetilde\beta_k\widetilde{\boldsymbol{p}}_k$ 两边左乘 $C^{-1}$，用 $C^{-2}=M^{-1}$ 得 $\boldsymbol{p}_{k+1}=M^{-1}\boldsymbol{r}_{k+1}+\widetilde\beta_k\boldsymbol{p}_k=\boldsymbol{z}_{k+1}+\beta_k\boldsymbol{p}_k$，其中 $\beta_k=\widetilde\beta_k=\rho_{k+1}/\rho_k$。
    **结论**：所得格式即定理所列。 $\square$

与 CG 类似，PCG 的残差满足 $\boldsymbol{r}_i^TM^{-1}\boldsymbol{r}_j=0$（$i\ne j$），方向满足 $\boldsymbol{p}_i^TA\boldsymbol{p}_j=0$（$i\ne j$），误差仍满足与定理 3.2 同形的估计，只需把 $\kappa_2$ 换成 $M^{-1}A$ 的最大、最小特征值之比 $\kappa=\lambda_n/\lambda_1$。预优的目标正是让 $M^{-1}A$ 的谱集中，同时使 $M\boldsymbol{z}=\boldsymbol{r}$ 易解；实用 PCG 每步先解 $M\boldsymbol{z}=\boldsymbol{r}$，当 $\sqrt{\boldsymbol{r}^T\boldsymbol{r}}>\varepsilon\|\boldsymbol{b}\|_2$ 且迭代次数未超上限时循环。对五点差分格式离散的变系数 Poisson 方程等问题，取 $A$ 的对角元为预优矩阵即可显著减少迭代次数。

好的预优矩阵通常应满足：对称正定、稀疏、$M^{-1}A$ 仅有少数互异特征值或谱集中、$M\boldsymbol{z}=\boldsymbol{r}$ 容易求解。常见选取有对角预优 $M=\operatorname{diag}(a_{11},\dots,a_{nn})$（或当 $A$ 的对角块 $A_{ii}$ 易求逆时取块对角预优 $M=\operatorname{diag}(A_{11},\dots,A_{kk})$），不完全 Cholesky 预优 $M=LL^T$（由 $A\approx LL^T$ 保持稀疏性，但要解两个三角形方程组，见[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)），以及多项式预优 $M^{-1}=(I+G+\cdots+G^{p-1})M_1^{-1}$（由分裂 $A=M_1-N_1$、$G=M_1^{-1}N_1$ 用迭代产生 $\boldsymbol{z}$，无须显式形成 $M$，见[古典迭代法](classical-iteration.md)）。

## 5. Krylov 子空间法

CG 要求系数矩阵对称正定；对一般非奇异方程组 $A\boldsymbol{x}=\boldsymbol{b}$，仍可在 Krylov 子空间中选解，只是要改变选取准则。下面概述几条主线。

**正则化方法**：对 $A^TA\boldsymbol{x}=A^T\boldsymbol{b}$ 应用 CG。$A^TA$ 对称正定，但 $\kappa_2(A^TA)=\kappa_2(A)^2$，当 $A$ 病态时方程组更病态，CG 收敛很慢。这一思路对应于最小二乘的正规方程，见[最小二乘问题](least-squares.md)。

**残量极小化方法**：取 $\boldsymbol{x}_k\in\boldsymbol{x}_0+\mathcal{K}_k(A,\boldsymbol{r}_0)$ 使 $\|\boldsymbol{b}-A\boldsymbol{x}_k\|_2$ 极小。对称不定情形得到 MINRES，非对称情形得到 GMRES。与 CG 最小化 $A$ 范数误差不同，这类方法最小化残差的 2 范数，收敛速度由 $A$ 的条件数而不是其平方控制；GMRES 需要保存 Krylov 基，内存随步数增长，常配合重启策略。

**残量正交化方法**：当 $A$ 对称正定时，$\boldsymbol{x}_k\in\boldsymbol{x}_0+\mathcal{K}_k(A,\boldsymbol{r}_0)$ 使 $A$ 范数误差极小，当且仅当

$$\boldsymbol{r}_k=\boldsymbol{b}-A\boldsymbol{x}_k\perp\mathcal{K}_k(A,\boldsymbol{r}_0).$$

从这一正交条件出发构造的方法包括对称不定情形的 SYMMLQ 与非对称情形的 Arnoldi 方法。CG 本身是 Krylov 子空间上的 $A$ 范数极小化方法；采用不同的二次型或正交条件，就得到上述不同的 Krylov 方法。

## 例题

!!! example "例 6.1（最速下降法的两步迭代）"
    设 $A=\operatorname{diag}(1,10)$、$\boldsymbol{b}=(1,1)^T$、$\boldsymbol{x}_0=\boldsymbol{0}$。计算最速下降法的前两步，并与精确解比较。

??? note "解答"
    $\boldsymbol{r}_0=\boldsymbol{b}=(1,1)^T$，$\alpha_0=\boldsymbol{r}_0^T\boldsymbol{r}_0/(\boldsymbol{r}_0^TA\boldsymbol{r}_0)=2/11$，故 $\boldsymbol{x}_1=(2/11,2/11)^T$，$\boldsymbol{r}_1=(9/11,-9/11)^T$。
    再算 $\alpha_1=(162/121)/(891/121)=2/11$，于是 $\boldsymbol{x}_2=(40/121,4/121)^T$。
    精确解为 $\boldsymbol{x}_*=(1,0.1)^T$。两步后误差仍很大，每步 $A$ 范数误差只乘以因子 $9/11$，与定理 1.2 的估计一致。

!!! example "例 6.2（CG 两步精确求解）"
    对例 6.1 的 $A,\boldsymbol{b},\boldsymbol{x}_0$ 用共轭梯度法求解。

??? note "解答"
    $\boldsymbol{r}_0=\boldsymbol{p}_0=(1,1)^T$，$\alpha_0=2/11$，$\boldsymbol{x}_1=(2/11,2/11)^T$，$\boldsymbol{r}_1=(9/11,-9/11)^T$。

    $$\beta_0=\frac{\boldsymbol{r}_1^T\boldsymbol{r}_1}{\boldsymbol{r}_0^T\boldsymbol{r}_0}=\frac{162/121}{2}=\frac{81}{121},\qquad \boldsymbol{p}_1=\boldsymbol{r}_1+\beta_0\boldsymbol{p}_0=\left(\frac{180}{121},-\frac{18}{121}\right)^T.$$

    由 $\alpha_1=\boldsymbol{r}_1^T\boldsymbol{r}_1/(\boldsymbol{p}_1^TA\boldsymbol{p}_1)=11/20$，得

    $$\boldsymbol{x}_2=\boldsymbol{x}_1+\alpha_1\boldsymbol{p}_1=(1,0.1)^T=\boldsymbol{x}_*.$$

    二维问题两步精确，符合定理 2.1 的有限终止结论。

!!! example "例 6.3（对角预优的效果）"
    设 $A=\operatorname{diag}(1,100)$、$\boldsymbol{b}=(1,1)^T$、$\boldsymbol{x}_0=\boldsymbol{0}$，取预优矩阵 $M=\operatorname{diag}(1,100)$。计算 PCG 的第一步并说明预优的作用。

??? note "解答"
    $\boldsymbol{r}_0=(1,1)^T$，$\boldsymbol{z}_0=M^{-1}\boldsymbol{r}_0=(1,0.01)^T$，$\rho_0=\boldsymbol{r}_0^T\boldsymbol{z}_0=1.01$，$\boldsymbol{p}_0=\boldsymbol{z}_0$。于是 $\boldsymbol{w}_0=A\boldsymbol{p}_0=(1,1)^T$，

    $$\alpha_0=\frac{\rho_0}{\boldsymbol{p}_0^T\boldsymbol{w}_0}=\frac{1.01}{1+0.01}=1,\qquad \boldsymbol{x}_1=\boldsymbol{x}_0+\alpha_0\boldsymbol{p}_0=(1,0.01)^T=\boldsymbol{x}_*.$$

    因为 $M^{-1}A=I$，预优后一次迭代即终止；不加预优时 $\operatorname{cond}_2(A)=100$，CG 的收敛因子为 $(\sqrt{100}-1)/(\sqrt{100}+1)=9/11$，速度慢得多。

## 习题

1. 证明恒等式 $\varphi(\boldsymbol{x})+\boldsymbol{x}_*^TA\boldsymbol{x}_*=\|\boldsymbol{x}-\boldsymbol{x}_*\|_A^2$，其中 $\boldsymbol{x}_*=A^{-1}\boldsymbol{b}$。
2. 设 $A$ 对称正定，非零向量 $\boldsymbol{p}_1,\dots,\boldsymbol{p}_k$ 两两 $A$ 共轭。证明它们线性无关。
3. 设 $A$ 至多有 $l$ 个互不相同的特征值，证明 CG 至多 $l$ 步得到精确解。

??? note "习题答案"
    **1.** 由 $A\boldsymbol{x}_*=\boldsymbol{b}$ 得 $\boldsymbol{x}_*^TA\boldsymbol{x}_*=\boldsymbol{b}^T\boldsymbol{x}_*$，展开

    $$\varphi(\boldsymbol{x})+\boldsymbol{x}_*^TA\boldsymbol{x}_*=\boldsymbol{x}^TA\boldsymbol{x}-2\boldsymbol{b}^T\boldsymbol{x}+\boldsymbol{x}_*^TA\boldsymbol{x}_*=\|\boldsymbol{x}-\boldsymbol{x}_*\|_A^2.$$

    **2.** 设 $\sum_{i=1}^k c_i\boldsymbol{p}_i=\boldsymbol{0}$。两边左乘 $\boldsymbol{p}_j^TA$ 得 $c_j\boldsymbol{p}_j^TA\boldsymbol{p}_j=0$；由 $A$ 正定且 $\boldsymbol{p}_j\ne\boldsymbol{0}$ 知 $\boldsymbol{p}_j^TA\boldsymbol{p}_j>0$，故 $c_j=0$。对每个 $j$ 如此，全部系数为零，故线性无关。
    **3.** 设 $A$ 的不同特征值为 $\mu_1,\dots,\mu_l$，取 $P_l(t)=\prod_{i=1}^l(1-t/\mu_i)$，则 $P_l(0)=1$ 且 $P_l(A)=0$。将定理 2.2 的多项式刻画用于 $P_l$，得 $\|\boldsymbol{x}_l-\boldsymbol{x}_*\|_A\le\|P_l(A)(\boldsymbol{x}_0-\boldsymbol{x}_*)\|_A=0$，故 $\boldsymbol{x}_l=\boldsymbol{x}_*$。

## 相关页面

- 先修：[古典迭代法](classical-iteration.md)、[向量范数与矩阵范数](norms.md)、[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)
- 后续：[特征值问题的数值方法](eigenvalue.md)、[奇异值分解与低秩逼近](svd.md)、[最小二乘问题](least-squares.md)
- 背景：[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)
