# Krylov 子空间方法与共轭梯度法

大型稀疏对称正定（symmetric positive definite, SPD）方程组 $A\boldsymbol{x}=\boldsymbol{b}$ 若直接作 LU 或 Cholesky 分解会破坏稀疏性，而 Jacobi、Gauss-Seidel 等古典迭代法在条件数大时收敛缓慢（见[古典迭代法](classical-iteration.md)）。共轭梯度法（conjugate gradient method, CG）无需预先估计参数，每步只作一次矩阵–向量乘法，在由 $A$ 与初始残差生成的 Krylov 子空间中极小化 $A$ 范数误差，是迭代与谱主线的核心方法。本页由二次泛函与最速下降导出 CG，区分精确算术的有限终止与有限精度的实用收敛，并说明预处理本质上是变换谱；非对称 Krylov 方法只作概述，最小二乘视角见[最小二乘问题](least-squares.md)。

!!! tip "前置与后续"
    前置：[古典迭代法](classical-iteration.md)、[向量范数与矩阵范数](norms.md)。
    后续：[特征值问题的数值方法](eigenvalue.md)、[奇异值分解与低秩逼近](svd.md)；最小二乘视角见[最小二乘问题](least-squares.md)。

## 1. 问题形式与二次泛函

!!! abstract "定义 1.1（对称正定方程组与 $A$ 范数）"
    设 $A\in\mathbb{R}^{n\times n}$ 对称正定，$\boldsymbol{b}\in\mathbb{R}^n$，$\boldsymbol{x}_*=A^{-1}\boldsymbol{b}$。对近似解 $\boldsymbol{x}$，称 $\boldsymbol{r}=\boldsymbol{b}-A\boldsymbol{x}$ 为**残差**（residual），$\boldsymbol{e}=\boldsymbol{x}-\boldsymbol{x}_*$ 为**误差**，并定义

    $$\|\boldsymbol{x}\|_A=\sqrt{\boldsymbol{x}^TA\boldsymbol{x}},\qquad \kappa_2(A)=\|A\|_2\|A^{-1}\|_2=\frac{\lambda_n}{\lambda_1},$$

    其中 $0<\lambda_1\le\cdots\le\lambda_n$ 为 $A$ 的特征值。CG 及其收敛分析默认 $A$ 为 SPD；非对称正定矩阵不能直接套用。

求解 $A\boldsymbol{x}=\boldsymbol{b}$ 等价于极小化二次泛函 $\varphi(\boldsymbol{x})=\boldsymbol{x}^TA\boldsymbol{x}-2\boldsymbol{b}^T\boldsymbol{x}$，这把线性方程组问题化为最优化问题，使沿下降方向搜索的迭代构造有了依据。

!!! abstract "定理 1.1（二次泛函极小点与方程组的解）"
    设 $A$ 对称正定，$\boldsymbol{x}_*=A^{-1}\boldsymbol{b}$。则 $\boldsymbol{x}_*$ 是 $\varphi$ 的唯一极小点，且对一切 $\boldsymbol{x}\in\mathbb{R}^n$ 有

    $$\varphi(\boldsymbol{x})+\boldsymbol{x}_*^TA\boldsymbol{x}_*=\|\boldsymbol{x}-\boldsymbol{x}_*\|_A^2.$$

    反之，$\varphi$ 的任意极小点满足 $A\boldsymbol{x}=\boldsymbol{b}$。

??? note "证明"
    **要证**：恒等式成立，且 $\varphi$ 的极小点恰为 $\boldsymbol{x}_*$。
    **已知**：$A=A^T\succ0$，$A\boldsymbol{x}_*=\boldsymbol{b}$，$\varphi(\boldsymbol{x})=\boldsymbol{x}^TA\boldsymbol{x}-2\boldsymbol{b}^T\boldsymbol{x}$。
    **第一步**：由 $A\boldsymbol{x}_*=\boldsymbol{b}$ 展开

    $$\|\boldsymbol{x}-\boldsymbol{x}_*\|_A^2=\boldsymbol{x}^TA\boldsymbol{x}-2\boldsymbol{x}^T\boldsymbol{b}+\boldsymbol{x}_*^TA\boldsymbol{x}_*=\varphi(\boldsymbol{x})+\boldsymbol{x}_*^TA\boldsymbol{x}_*.$$

    **第二步**：因 $A\succ0$，右端 $\ge0$ 且等号仅当 $\boldsymbol{x}=\boldsymbol{x}_*$，故 $\boldsymbol{x}_*$ 为极小点；若 $\boldsymbol{x}$ 为极小点，则 $\nabla\varphi(\boldsymbol{x})=2(A\boldsymbol{x}-\boldsymbol{b})=\boldsymbol{0}$，即 $\boldsymbol{x}=\boldsymbol{x}_*$。
    **结论**：恒等式与极小点刻画成立。 $\square$

给定下降方向 $\boldsymbol{p}$，沿 $\boldsymbol{x}+\alpha\boldsymbol{p}$ 作精确线搜索：

$$\varphi(\boldsymbol{x}+\alpha\boldsymbol{p})=\varphi(\boldsymbol{x})-2\alpha\boldsymbol{r}^T\boldsymbol{p}+\alpha^2\boldsymbol{p}^TA\boldsymbol{p},\qquad \alpha=\frac{\boldsymbol{r}^T\boldsymbol{p}}{\boldsymbol{p}^TA\boldsymbol{p}}.$$

当 $\boldsymbol{r}^T\boldsymbol{p}\ne0$ 时泛函严格下降；取 $\boldsymbol{p}=\boldsymbol{r}$ 得最速下降法：

$$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\alpha_k\boldsymbol{r}_k,\qquad \alpha_k=\frac{\boldsymbol{r}_k^T\boldsymbol{r}_k}{\boldsymbol{r}_k^TA\boldsymbol{r}_k}.$$

用定理 1.1 的恒等式与特征基展开可得其误差因子不超过 $(\lambda_n-\lambda_1)/(\lambda_n+\lambda_1)=(\kappa_2-1)/(\kappa_2+1)$；$\kappa_2$ 大时因子接近 $1$，最速下降在狭长椭球上沿长轴来回摆动。

## 2. 共轭梯度法

最速下降每步只看当前残差，下一步又会修正旧方向。CG 保持一组 $A$ 共轭方向：若 $\boldsymbol{p}_0,\dots,\boldsymbol{p}_{k-1}$ 两两 $A$ 共轭，则依次精确线搜索时新方向不破坏旧方向的极小性，$k$ 步后在 $\operatorname{span}\{\boldsymbol{p}_0,\dots,\boldsymbol{p}_{k-1}\}$ 上达到最优。CG 用当前残差与上一方向构造新的 $A$ 共轭方向，不必存储全部旧方向。

!!! abstract "定义 2.1（Krylov 子空间）"
    设 $A\in\mathbb{R}^{n\times n}$、$\boldsymbol{r}_0\in\mathbb{R}^n$，$k\ge1$。由 $\boldsymbol{r}_0$ 与 $A$ 生成的 **Krylov 子空间**（Krylov subspace）为

    $$\mathcal{K}_k(A,\boldsymbol{r}_0)=\operatorname{span}\{\boldsymbol{r}_0,A\boldsymbol{r}_0,\dots,A^{k-1}\boldsymbol{r}_0\},$$

    并约定 $\mathcal{K}_0(A,\boldsymbol{r}_0)=\{\boldsymbol{0}\}$。

**算法 2.1（共轭梯度法）** 输入 $A,\boldsymbol{b},\boldsymbol{x}_0$、容差 $\varepsilon$ 与最大迭代次数 $k_{\max}$；令 $\boldsymbol{r}_0=\boldsymbol{b}-A\boldsymbol{x}_0$、$\boldsymbol{p}_0=\boldsymbol{r}_0$、$\rho_0=\boldsymbol{r}_0^T\boldsymbol{r}_0$、$k=0$。当 $\|\boldsymbol{r}_k\|_2>\varepsilon\|\boldsymbol{b}\|_2$ 且 $k<k_{\max}$ 时循环：

$$\boldsymbol{w}_k=A\boldsymbol{p}_k,\quad \alpha_k=\frac{\rho_k}{\boldsymbol{p}_k^T\boldsymbol{w}_k},\quad \boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\alpha_k\boldsymbol{p}_k,\quad \boldsymbol{r}_{k+1}=\boldsymbol{r}_k-\alpha_k\boldsymbol{w}_k,$$

$$\rho_{k+1}=\boldsymbol{r}_{k+1}^T\boldsymbol{r}_{k+1},\quad \beta_k=\frac{\rho_{k+1}}{\rho_k},\quad \boldsymbol{p}_{k+1}=\boldsymbol{r}_{k+1}+\beta_k\boldsymbol{p}_k,$$

并令 $k\leftarrow k+1$。每步一次矩阵–向量乘法、两次内积与三次向量更新；稠密 $A$ 时分别为约 $2n^2$ 次与 $10n$ 次浮点运算，合计 $2n^2+O(n)$ 次，稀疏时每步 $O(\operatorname{nnz}(A)+n)$ 次（$\operatorname{nnz}$ 为非零元数）。只需存储 $A$ 与若干 $n$ 维向量，存储 $O(n)$；$A$ 只通过 $\boldsymbol{p}\mapsto A\boldsymbol{p}$ 参与计算，适合稀疏与并行。

!!! abstract "定理 2.1（CG 的正交性与有限终止）"
    在算法终止前且 $\boldsymbol{r}_k\ne\boldsymbol{0}$ 的精确算术步上，算法 2.1 产生的残差与方向满足：
    (1) $\boldsymbol{p}_i^T\boldsymbol{r}_j=0$（$0\le i<j$）；
    (2) $\boldsymbol{r}_i^T\boldsymbol{r}_j=0$（$i\ne j$）；
    (3) $\boldsymbol{p}_i^TA\boldsymbol{p}_j=0$（$i\ne j$）；
    (4) $\operatorname{span}\{\boldsymbol{r}_0,\dots,\boldsymbol{r}_k\}=\operatorname{span}\{\boldsymbol{p}_0,\dots,\boldsymbol{p}_k\}=\mathcal{K}_{k+1}(A,\boldsymbol{r}_0)$。

    故非零残差至多 $n$ 个，精确算术下至多 $n$ 步出现 $\boldsymbol{r}_k=\boldsymbol{0}$。

??? note "证明"
    **要证**：上述四条性质对一切终止前的 $k$ 成立，且非零残差至多 $n$ 个。
    **已知**：$A$ 对称正定，$\boldsymbol{p}_0=\boldsymbol{r}_0$，迭代按算法 2.1 进行，$\boldsymbol{p}_k=\boldsymbol{r}_k+\beta_{k-1}\boldsymbol{p}_{k-1}$（$k\ge1$）。
    **第一步**：由 $\boldsymbol{r}_{k+1}=\boldsymbol{r}_k-\alpha_kA\boldsymbol{p}_k$ 及 $\alpha_k=\rho_k/(\boldsymbol{p}_k^TA\boldsymbol{p}_k)$ 得 $\boldsymbol{p}_k^T\boldsymbol{r}_{k+1}=\boldsymbol{p}_k^T\boldsymbol{r}_k-\rho_k=0$（$\boldsymbol{p}_k^T\boldsymbol{r}_k=\boldsymbol{r}_k^T\boldsymbol{r}_k=\rho_k$，这里用了 $\boldsymbol{p}_{k-1}^T\boldsymbol{r}_k=0$）；对 $i<k$，$\boldsymbol{p}_i^T\boldsymbol{r}_{k+1}=\boldsymbol{p}_i^T\boldsymbol{r}_k-\alpha_k\boldsymbol{p}_i^TA\boldsymbol{p}_k=0$，得 (1)。
    **第二步**：由归纳假设 $\operatorname{span}\{\boldsymbol{p}_0,\dots,\boldsymbol{p}_k\}=\operatorname{span}\{\boldsymbol{r}_0,\dots,\boldsymbol{r}_k\}$，(1) 表明 $\boldsymbol{r}_{k+1}$ 与 $\operatorname{span}\{\boldsymbol{r}_0,\dots,\boldsymbol{r}_k\}$ 正交，得 (2)。
    **第三步**：对 $i<k$，由 $\boldsymbol{p}_i^TA\boldsymbol{r}_{k+1}=\alpha_i^{-1}(\boldsymbol{r}_i-\boldsymbol{r}_{i+1})^T\boldsymbol{r}_{k+1}=0$（用 (2)）及归纳的 $\boldsymbol{p}_i^TA\boldsymbol{p}_k=0$，得 $\boldsymbol{p}_i^TA\boldsymbol{p}_{k+1}=0$；对 $i=k$，$\boldsymbol{p}_k^TA\boldsymbol{p}_{k+1}=\boldsymbol{p}_k^TA\boldsymbol{r}_{k+1}+\beta_k\boldsymbol{p}_k^TA\boldsymbol{p}_k=-\rho_{k+1}/\alpha_k+\beta_k\rho_k/\alpha_k=0$，故 (3) 成立。
    **第四步**：由 $\boldsymbol{p}_i=\boldsymbol{r}_i+\beta_{i-1}\boldsymbol{p}_{i-1}$ 知两族向量张成同一空间；递推式给出该空间包含于 $\mathcal{K}_{k+2}(A,\boldsymbol{r}_0)$。若非零，由 (2) 残差线性无关，张成空间维数为 $k+2$，而 $\mathcal{K}_{k+2}(A,\boldsymbol{r}_0)$ 由 $k+2$ 个向量张成、维数不超过 $k+2$，故两者相等，得 (4)。非零残差在 $\mathbb{R}^n$ 中两两正交，至多 $n$ 个，故最迟 $k=n$ 时 $\boldsymbol{r}_k=\boldsymbol{0}$。
    **结论**：四条性质与精确算术下至多 $n$ 步终止成立。 $\square$

## 3. Krylov 极小化与收敛性

定理 2.1 在精确算术下给出至多 $n$ 步终止，但这不等于实用收敛：$n$ 很大的问题不可能迭代 $n$ 步，有限精度下还会丢失正交性。CG 的实际价值在于它是 Krylov 子空间上的最优投影，误差由谱分布控制。

!!! abstract "定理 3.1（Krylov 子空间上的极小化性质）"
    设 CG 运行到第 $k$ 步，$\boldsymbol{x}_*=A^{-1}\boldsymbol{b}$。在精确算术下

    $$\|\boldsymbol{x}_k-\boldsymbol{x}_*\|_A=\min_{\boldsymbol{x}\in\boldsymbol{x}_0+\mathcal{K}_k(A,\boldsymbol{r}_0)}\|\boldsymbol{x}-\boldsymbol{x}_*\|_A,$$

    等价地，$\varphi(\boldsymbol{x}_k)=\min\{\varphi(\boldsymbol{x}):\boldsymbol{x}\in\boldsymbol{x}_0+\mathcal{K}_k(A,\boldsymbol{r}_0)\}$。

??? note "证明"
    **要证**：$\boldsymbol{x}_k$ 在仿射空间 $\boldsymbol{x}_0+\mathcal{K}_k(A,\boldsymbol{r}_0)$ 中使 $A$ 范数误差极小。
    **已知**：$A$ 对称正定，定理 2.1 给出 $\operatorname{span}\{\boldsymbol{p}_0,\dots,\boldsymbol{p}_{k-1}\}=\mathcal{K}_k(A,\boldsymbol{r}_0)$、$\boldsymbol{p}_i^TA\boldsymbol{p}_j=0$（$i\ne j$）与 $\boldsymbol{p}_i^T\boldsymbol{r}_k=0$（$i<k$）。
    **第一步**：仿射空间中任意 $\boldsymbol{x}$ 可写成 $\boldsymbol{x}_0+\sum_{i=0}^{k-1}\gamma_i\boldsymbol{p}_i$，而 $\boldsymbol{x}_k=\boldsymbol{x}_0+\sum_{i=0}^{k-1}\alpha_i\boldsymbol{p}_i$。于是

    $$\boldsymbol{x}_*-\boldsymbol{x}=(\boldsymbol{x}_*-\boldsymbol{x}_k)+\sum_{i=0}^{k-1}(\alpha_i-\gamma_i)\boldsymbol{p}_i.$$

    **第二步**：因 $\boldsymbol{x}_*-\boldsymbol{x}_k=A^{-1}\boldsymbol{r}_k$，$\boldsymbol{p}_i^TA(\boldsymbol{x}_*-\boldsymbol{x}_k)=\boldsymbol{p}_i^T\boldsymbol{r}_k=0$；又 $\boldsymbol{p}_i$ 两两 $A$ 共轭，故两项在 $A$ 内积下正交，从而

    $$\|\boldsymbol{x}_*-\boldsymbol{x}\|_A^2=\|\boldsymbol{x}_*-\boldsymbol{x}_k\|_A^2+\left\|\sum_{i=0}^{k-1}(\alpha_i-\gamma_i)\boldsymbol{p}_i\right\|_A^2\ge\|\boldsymbol{x}_*-\boldsymbol{x}_k\|_A^2.$$

    **第三步**：取 $\gamma_i=\alpha_i$ 取到等号，故最小值在 $\boldsymbol{x}=\boldsymbol{x}_k$ 处取得；再由定理 1.1 的恒等式，两种极小化等价。
    **结论**：极小化性质成立。 $\square$

!!! abstract "定理 3.2（CG 的误差估计）"
    设 $A$ 对称正定，特征值 $0<\lambda_1\le\cdots\le\lambda_n$，$\kappa_2=\lambda_n/\lambda_1$。则

    $$\|\boldsymbol{x}_k-\boldsymbol{x}_*\|_A\le2\left(\frac{\sqrt{\kappa_2}-1}{\sqrt{\kappa_2}+1}\right)^k\|\boldsymbol{x}_0-\boldsymbol{x}_*\|_A.$$

??? note "证明"
    **要证**：对一切 $k\ge0$ 上述上界成立。
    **已知**：$A$ 对称正定，$\mathcal{K}_k(A,\boldsymbol{r}_0)=\operatorname{span}\{\boldsymbol{r}_0,A\boldsymbol{r}_0,\dots,A^{k-1}\boldsymbol{r}_0\}$，$\boldsymbol{r}_0=A(\boldsymbol{x}_*-\boldsymbol{x}_0)$。
    **第一步**：对 $\boldsymbol{x}\in\boldsymbol{x}_0+\mathcal{K}_k(A,\boldsymbol{r}_0)$，有 $\boldsymbol{x}=\boldsymbol{x}_0+\sum_{j=0}^{k-1}c_jA^j\boldsymbol{r}_0$，于是 $\boldsymbol{x}_*-\boldsymbol{x}=P_k(A)(\boldsymbol{x}_*-\boldsymbol{x}_0)$，其中 $P_k(t)=1-\sum_{j=0}^{k-1}c_jt^{j+1}$ 满足 $P_k(0)=1$、次数不超过 $k$。由特征基展开，$\|P_k(A)\boldsymbol{v}\|_A\le\max_{\lambda_1\le\lambda\le\lambda_n}|P_k(\lambda)|\|\boldsymbol{v}\|_A$，结合定理 3.1 得

    $$\|\boldsymbol{x}_*-\boldsymbol{x}_k\|_A\le\min_{P_k(0)=1}\max_{\lambda_1\le\lambda\le\lambda_n}|P_k(\lambda)|\|\boldsymbol{x}_*-\boldsymbol{x}_0\|_A.$$

    **第二步**：取 $P_k(t)=T_k\left(\frac{\lambda_n+\lambda_1-2t}{\lambda_n-\lambda_1}\right)\big/T_k\left(\frac{\lambda_n+\lambda_1}{\lambda_n-\lambda_1}\right)$，其中 $T_k$ 为第一类切比雪夫（Chebyshev）多项式，在 $[-1,1]$ 上绝对值不超过 $1$。该 $P_k$ 满足 $P_k(0)=1$，且

    $$\max_{\lambda_1\le\lambda\le\lambda_n}|P_k(\lambda)|=\frac{1}{T_k\left(\frac{\lambda_n+\lambda_1}{\lambda_n-\lambda_1}\right)}.$$

    **第三步**：令 $q=(\sqrt{\kappa_2}-1)/(\sqrt{\kappa_2}+1)$，则 $\frac{\lambda_n+\lambda_1}{\lambda_n-\lambda_1}=\frac12(q+q^{-1})$，且 $T_k\left(\frac12(q+q^{-1})\right)=\frac12(q^k+q^{-k})\ge\frac12q^{-k}$，故最大值不超过 $2q^k$。
    **结论**：合并各步即得上界。 $\square$

数值现象：$\kappa_2=10^6$ 时 $q\approx0.9980$，按定理 3.2 的上界把相对误差降到 $10^{-3}$ 需约 $3.8\times10^3$ 步，而实际常快于这个上界；$\kappa_2=10^2$ 时 $q=9/11$，快得多。有限精度（机器精度 $u\approx1.1\times10^{-16}$，双精度）下 $\boldsymbol{r}_i^T\boldsymbol{r}_j$ 不再严格为零，残差可能停滞、迭代步数可超过 $n$，且残差小不代表误差小：取 $A=\operatorname{diag}(1,10^8)$、$\boldsymbol{b}=(0,10^8)^T$、$\boldsymbol{x}_*=(0,1)^T$，若近似解为 $(10^{-4},1)^T$，则 $\|\boldsymbol{r}\|_2=10^{-4}$（相对残差 $10^{-12}$），而相对误差为 $10^{-4}$。

实用中取 $\|\boldsymbol{r}_k\|_2\le\varepsilon\|\boldsymbol{b}\|_2$ 为停止准则，必要时采用重正交化或预处理。

## 4. 预处理共轭梯度法

定理 3.2 的收敛因子由 $\kappa_2(A)$ 控制；若先用易解的对称正定矩阵 $M$ 改善谱分布，迭代次数可大幅减少。预处理本质上是变换谱：取 $M=C^2$（$C$ 为 $M$ 的对称正定平方根），作变量代换

$$\tilde A=C^{-1}AC^{-1},\qquad \tilde{\boldsymbol{x}}=C\boldsymbol{x},\qquad \tilde{\boldsymbol{b}}=C^{-1}\boldsymbol{b},$$

则 $\tilde A\tilde{\boldsymbol{x}}=\tilde{\boldsymbol{b}}$ 与 $A\boldsymbol{x}=\boldsymbol{b}$ 等价，且 $\tilde A$ 与 $M^{-1}A$ 相似（$C^{-1}\tilde AC=M^{-1}A$），特征值相同。

**算法 4.1（预处理共轭梯度法，PCG）** 输入 $A,M,\boldsymbol{b},\boldsymbol{x}_0$、容差 $\varepsilon$ 与 $k_{\max}$；令 $\boldsymbol{r}_0=\boldsymbol{b}-A\boldsymbol{x}_0$、$\boldsymbol{z}_0=M^{-1}\boldsymbol{r}_0$、$\boldsymbol{p}_0=\boldsymbol{z}_0$、$\rho_0=\boldsymbol{r}_0^T\boldsymbol{z}_0$、$k=0$。当 $\|\boldsymbol{r}_k\|_2>\varepsilon\|\boldsymbol{b}\|_2$ 且 $k<k_{\max}$ 时循环：

$$\boldsymbol{w}_k=A\boldsymbol{p}_k,\quad \alpha_k=\frac{\rho_k}{\boldsymbol{p}_k^T\boldsymbol{w}_k},\quad \boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\alpha_k\boldsymbol{p}_k,\quad \boldsymbol{r}_{k+1}=\boldsymbol{r}_k-\alpha_k\boldsymbol{w}_k,$$

$$\boldsymbol{z}_{k+1}=M^{-1}\boldsymbol{r}_{k+1},\quad \rho_{k+1}=\boldsymbol{r}_{k+1}^T\boldsymbol{z}_{k+1},\quad \beta_k=\frac{\rho_{k+1}}{\rho_k},\quad \boldsymbol{p}_{k+1}=\boldsymbol{z}_{k+1}+\beta_k\boldsymbol{p}_k,$$

并令 $k\leftarrow k+1$。每步比算法 2.1 多解一次 $M\boldsymbol{z}=\boldsymbol{r}$；$M$ 为对角矩阵时额外代价 $O(n)$，稠密 $A$ 时总运算量仍为 $2n^2+O(n)$ 次。适用条件为 $A,M$ 均对称正定。

!!! abstract "定理 4.1（PCG 与变换后 CG 的等价性）"
    设 $A,M$ 对称正定，$M=C^2$，$\tilde A=C^{-1}AC^{-1}$、$\tilde{\boldsymbol{b}}=C^{-1}\boldsymbol{b}$、$\tilde{\boldsymbol{x}}_0=C\boldsymbol{x}_0$。对 $(\tilde A,\tilde{\boldsymbol{b}})$ 应用算法 2.1，记 $\tilde{\boldsymbol{r}}_k=C^{-1}\boldsymbol{r}_k$、$\tilde{\boldsymbol{p}}_k=C\boldsymbol{p}_k$，则所得迭代与算法 4.1 等价；误差因子为 $2q^k$，其中 $q=(\sqrt{\kappa}-1)/(\sqrt{\kappa}+1)$、$\kappa=\lambda_{\max}(M^{-1}A)/\lambda_{\min}(M^{-1}A)$。

??? note "证明"
    **要证**：变量代换把变换后 CG 的递推化为算法 4.1，且收敛因子由 $\kappa(M^{-1}A)$ 控制。
    **已知**：$A,M$ 对称正定，$M=C^2$，$\tilde A=C^{-1}AC^{-1}$，$\tilde{\boldsymbol{r}}_k=C^{-1}\boldsymbol{r}_k$，$\tilde{\boldsymbol{p}}_k=C\boldsymbol{p}_k$，$\boldsymbol{z}_k=M^{-1}\boldsymbol{r}_k$。
    **第一步**：$\tilde{\boldsymbol{r}}_k^T\tilde{\boldsymbol{r}}_k=\boldsymbol{r}_k^TM^{-1}\boldsymbol{r}_k=\boldsymbol{r}_k^T\boldsymbol{z}_k=\rho_k$，$\tilde{\boldsymbol{p}}_k^T\tilde A\tilde{\boldsymbol{p}}_k=\boldsymbol{p}_k^TA\boldsymbol{p}_k$，故 $\tilde\alpha_k=\rho_k/(\boldsymbol{p}_k^TA\boldsymbol{p}_k)$；由 $\tilde{\boldsymbol{x}}_{k+1}=\tilde{\boldsymbol{x}}_k+\tilde\alpha_k\tilde{\boldsymbol{p}}_k$ 得 $\boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\tilde\alpha_k\boldsymbol{p}_k$，由 $\tilde{\boldsymbol{r}}_{k+1}=\tilde{\boldsymbol{r}}_k-\tilde\alpha_k\tilde A\tilde{\boldsymbol{p}}_k$ 得 $\boldsymbol{r}_{k+1}=\boldsymbol{r}_k-\tilde\alpha_kA\boldsymbol{p}_k$，与算法 4.1 的步长及残差更新一致。
    **第二步**：把 $\tilde{\boldsymbol{p}}_{k+1}=\tilde{\boldsymbol{r}}_{k+1}+\tilde\beta_k\tilde{\boldsymbol{p}}_k$ 左乘 $C^{-1}$，用 $C^{-2}=M^{-1}$ 得 $\boldsymbol{p}_{k+1}=\boldsymbol{z}_{k+1}+\tilde\beta_k\boldsymbol{p}_k$，且 $\tilde\beta_k=\rho_{k+1}/\rho_k=\beta_k$，方向递推一致；初值 $\tilde{\boldsymbol{p}}_0=C\boldsymbol{p}_0=C\boldsymbol{z}_0=C^{-1}\boldsymbol{r}_0=\tilde{\boldsymbol{r}}_0$ 也一致。
    **第三步**：$\tilde A$ 与 $M^{-1}A$ 相似（$C^{-1}\tilde AC=M^{-1}A$），特征值相同；对 $\tilde A$ 用定理 3.2 即得所述因子。
    **结论**：算法 4.1 是变换后 CG 的回代，有效条件数为 $\kappa(M^{-1}A)$。 $\square$

好的预处理矩阵 $M$ 应满足：对称正定、稀疏且 $M\boldsymbol{z}=\boldsymbol{r}$ 易解、$M^{-1}A$ 的谱集中。常见选择有对角预处理 $M=\operatorname{diag}(a_{11},\dots,a_{nn})$、块对角预处理（$A$ 的对角块 $A_{ii}$ 易求逆时取 $M=\operatorname{diag}(A_{11},\dots,A_{kk})$）、不完全 Cholesky 预处理 $M=LL^T$（由 $A\approx LL^T$ 保持稀疏性，但每步要解两个三角形方程组，见[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)），以及多项式预处理 $M^{-1}=(I+G+\cdots+G^{p-1})M_1^{-1}$（由分裂 $A=M_1-N_1$、$G=M_1^{-1}N_1$ 迭代产生 $\boldsymbol{z}$，见[古典迭代法](classical-iteration.md)）。对五点差分离散的变系数 Poisson 方程，取 $A$ 的对角元作预处理即可显著减少迭代次数。

## 5. Krylov 子空间方法概述

CG 要求 $A$ 对称正定。对非对称或对称不定方程组，仍可在仿射 Krylov 空间 $\boldsymbol{x}_0+\mathcal{K}_k(A,\boldsymbol{r}_0)$ 中选解，只是更换极小化准则，得到不同的 Krylov 子空间方法。

**残量（残差）极小化方法**：取 $\boldsymbol{x}_k\in\boldsymbol{x}_0+\mathcal{K}_k(A,\boldsymbol{r}_0)$ 使 $\|\boldsymbol{b}-A\boldsymbol{x}_k\|_2$ 极小；对称不定情形为 MINRES（minimal residual method），非对称情形为 GMRES（generalized minimal residual method）。GMRES 需要保存 Krylov 基，内存随步数增长，常配合重启策略；其收敛由 $\kappa_2(A)$ 控制，而非像法方程那样取平方。

**法方程方法**：对 $A^TA\boldsymbol{x}=A^T\boldsymbol{b}$ 应用 CG。$A^TA$ 对称正定，但 $\kappa_2(A^TA)=\kappa_2(A)^2$，$A$ 病态时方程组更病态、CG 收敛很慢，见[最小二乘问题](least-squares.md)。

**残量正交化方法**：当 $A$ 对称正定时，$\boldsymbol{x}_k\in\boldsymbol{x}_0+\mathcal{K}_k(A,\boldsymbol{r}_0)$ 使 $A$ 范数误差极小的充要条件是

$$\boldsymbol{r}_k=\boldsymbol{b}-A\boldsymbol{x}_k\perp\mathcal{K}_k(A,\boldsymbol{r}_0),$$

由此可构造对称不定情形的 SYMMLQ（symmetric LQ method）与非对称情形的 Arnoldi 方法。CG 本身正是 Krylov 子空间上的 $A$ 范数极小化方法；换用不同的二次型或正交条件，就得到上述各类 Krylov 方法。

## 例题

!!! example "例 6.1（CG 两步精确求解）"
    设 $A=\operatorname{diag}(1,10)$、$\boldsymbol{b}=(1,1)^T$、$\boldsymbol{x}_0=\boldsymbol{0}$，用算法 2.1 求解。

??? note "解答"
    **解**：$\boldsymbol{r}_0=\boldsymbol{p}_0=(1,1)^T$，$\rho_0=2$，$\boldsymbol{p}_0^TA\boldsymbol{p}_0=11$，故 $\alpha_0=2/11$，$\boldsymbol{x}_1=(2/11,2/11)^T$，$\boldsymbol{r}_1=(9/11,-9/11)^T$，$\rho_1=162/121$。于是

    $$\beta_0=\frac{\rho_1}{\rho_0}=\frac{81}{121},\qquad \boldsymbol{p}_1=\boldsymbol{r}_1+\beta_0\boldsymbol{p}_0=\left(\frac{180}{121},-\frac{18}{121}\right)^T,$$

    $\boldsymbol{p}_1^TA\boldsymbol{p}_1=35640/14641$，$\alpha_1=11/20$，故

    $$\boldsymbol{x}_2=\boldsymbol{x}_1+\alpha_1\boldsymbol{p}_1=(1,0.1)^T=\boldsymbol{x}_*.$$

    二维情形两步精确终止，符合定理 2.1。

!!! example "例 6.2（对角预处理的效果）"
    设 $A=\operatorname{diag}(1,100)$、$\boldsymbol{b}=(1,1)^T$、$\boldsymbol{x}_0=\boldsymbol{0}$，取 $M=A$。比较 PCG 与未预处理 CG 的收敛。

??? note "解答"
    **解**：对算法 4.1，$\boldsymbol{r}_0=(1,1)^T$，$\boldsymbol{z}_0=M^{-1}\boldsymbol{r}_0=(1,0.01)^T$，$\rho_0=1.01$，$\boldsymbol{p}_0=\boldsymbol{z}_0$，$\boldsymbol{w}_0=A\boldsymbol{p}_0=(1,1)^T$，故 $\alpha_0=1.01/(1+0.01)=1$，

    $$\boldsymbol{x}_1=\boldsymbol{x}_0+\alpha_0\boldsymbol{p}_0=(1,0.01)^T=\boldsymbol{x}_*.$$

    这里 $M^{-1}A=I$，预处理后一步即终止。未预处理时 $\kappa_2(A)=100$，定理 3.2 的因子为 $9/11$，按上界需约 $38$ 步才能降到 $10^{-3}$；取 $M=A$ 则 $\kappa(M^{-1}A)=1$，一步终止。

## 习题

1. 证明恒等式 $\varphi(\boldsymbol{x})+\boldsymbol{x}_*^TA\boldsymbol{x}_*=\|\boldsymbol{x}-\boldsymbol{x}_*\|_A^2$，其中 $\boldsymbol{x}_*=A^{-1}\boldsymbol{b}$。
2. 设 $A$ 对称正定，非零向量 $\boldsymbol{p}_1,\dots,\boldsymbol{p}_k$ 两两 $A$ 共轭。证明它们线性无关。

??? note "习题答案"
    **1.** 由 $A\boldsymbol{x}_*=\boldsymbol{b}$ 得 $\boldsymbol{x}_*^TA\boldsymbol{x}_*=\boldsymbol{b}^T\boldsymbol{x}_*$，展开

    $$\varphi(\boldsymbol{x})+\boldsymbol{x}_*^TA\boldsymbol{x}_*=\boldsymbol{x}^TA\boldsymbol{x}-2\boldsymbol{b}^T\boldsymbol{x}+\boldsymbol{x}_*^TA\boldsymbol{x}_*=\|\boldsymbol{x}-\boldsymbol{x}_*\|_A^2.$$

    **2.** 设 $\sum_{i=1}^k c_i\boldsymbol{p}_i=\boldsymbol{0}$。两边左乘 $\boldsymbol{p}_j^TA$ 得 $c_j\boldsymbol{p}_j^TA\boldsymbol{p}_j=0$；由 $A$ 正定且 $\boldsymbol{p}_j\ne\boldsymbol{0}$ 知 $\boldsymbol{p}_j^TA\boldsymbol{p}_j>0$，故 $c_j=0$。对每个 $j$ 如此，全部系数为零，故线性无关。

## 相关页面

- 先修：[古典迭代法](classical-iteration.md)、[向量范数与矩阵范数](norms.md)、[高斯消去、LU 分解与灵敏度分析](gauss-lu.md)
- 后续：[特征值问题的数值方法](eigenvalue.md)、[奇异值分解与低秩逼近](svd.md)、[最小二乘问题](least-squares.md)
- 背景：[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)
