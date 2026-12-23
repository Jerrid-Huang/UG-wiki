# 交替方向乘子法

**增广拉格朗日函数法**（augmented Lagrangian method，ALM）每步要联合极小化所有原始变量，两块耦合时这个联合子问题往往不可分。**交替方向乘子法**（alternating direction method of multipliers，ADMM）把一次联合极小拆成两次交替的单块极小：固定一块、只优化另一块，每步只解一块变量。本页是这一组三页的入口：给出统一的问题设定与记号、三张子页的分工与核心结论对照，并用一道题把三页的结论串起来。

!!! tip "前置与后续"
    前置：[增广拉格朗日函数法](alm.md) 的增广拉格朗日函数与乘子更新，[对偶理论](duality.md) 的 Slater 条件与 KKT 条件，[次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 的投影算子，[梯度类方法与加速](gradient-accelerated.md) 的邻近算子。
    后续：[对偶算法](dual-algorithms.md) 的原始–对偶方法，[最小二乘问题](../numerical-linear-algebra/least-squares.md) 的正规方程视角。

## 1. 这一组页面讨论的问题

三张子页都围绕**两块可分**的等式约束凸问题

$$\min_{x_1,x_2}\ f_1(x_1)+f_2(x_2)\quad\text{s.t.}\quad A_1x_1+A_2x_2=b, \tag{1}$$

其中 $i=1,2$，$f_i:\mathbb{R}^{n_i}\to\mathbb{R}\cup\{+\infty\}$ 是闭凸真函数（可以不光滑），$A_i\in\mathbb{R}^{m\times n_i}$，$b\in\mathbb{R}^m$，$\rho>0$ 是罚因子。**变量分裂**（variable splitting）把「数据拟合项」与「正则项」分到两块：$f_1$ 光滑而 $f_2$ 非光滑时，两者所需的解法完全不同。

问题 (1) 的**增广拉格朗日函数**（augmented Lagrangian function）在拉格朗日函数上再加二次罚项 $\frac{\rho}{2}\|A_1x_1+A_2x_2-b\|_2^2$，这个二次项又把两块重新耦合起来。ADMM 的一步只有三件事：固定 $x_2$ 对 $x_1$ 极小化增广拉格朗日函数，用刚算出的 $x_1^{k+1}$ 对 $x_2$ 极小化，最后用原始残差更新乘子。

与[增广拉格朗日函数法](alm.md)相比，ADMM 只把 $x_2$ 步里的 $x_1^{k}$ 换成 $x_1^{k+1}$：两个子问题各自只含一块变量，代价是整体极小不再成立，收敛性必须另行论证（见 [ADMM 的收敛性](admm-convergence.md)）。

两步能不能算得快，取决于 $A_i$ 的结构：$A_i=I$ 时子问题是一次邻近算子，$f_i$ 为二次函数时子问题是线性方程组，其余情形要么线性化、要么交给迭代法。

## 2. 记号

| 记号 | 含义 |
| :--- | :--- |
| $x_1,\ x_2$ | 两块原始变量，$x_i\in\mathbb{R}^{n_i}$ |
| $f_1,\ f_2$ | 两块的目标函数，闭凸真函数，可以有一块不光滑 |
| $A_1,\ A_2,\ b$ | 线性耦合约束 $A_1x_1+A_2x_2=b$ 的数据 |
| $\rho>0$ | 罚因子，即增广拉格朗日函数二次项的系数 |
| $y$ | 等式约束的乘子，$y\in\mathbb{R}^m$ |
| $u=y/\rho$ | 缩放乘子，缩放形式里的状态量，等于累积的原始残差 |
| $\tau$ | 乘子更新的步长，常取 $\tau\in(0,(1+\sqrt5)/2)$ |
| $r^k,\ s^k$ | 原始残差与对偶残差，停机判据用的两个量 |
| $L_\rho$ | 增广拉格朗日函数，$L_\rho(x_1,x_2,y)=f_1(x_1)+f_2(x_2)+y^\top(A_1x_1+A_2x_2-b)+\frac{\rho}{2}\|A_1x_1+A_2x_2-b\|_2^2$ |
| $w$ | 原始残差向量 $w=A_1x_1+A_2x_2-b$，第 $k$ 步记作 $w^k$ |
| $\mathrm{prox}_{tf}$ | 函数 $f$ 的邻近算子 $\mathrm{prox}_{tf}(v)=\arg\min_u\{f(u)+\frac{1}{2t}\|u-v\|_2^2\}$ |
| $\partial f$ | $f$ 的次微分 |
| $\eta_k$ | 线性化 $x_1$ 步时的步长，取 $\eta_k\le1/(\rho\|A_1\|_2^2)$ |
| $\epsilon^{\mathrm{pri}},\ \epsilon^{\mathrm{dual}}$ | 停机判据中原始残差与对偶残差的阈值 |
| $\lambda>0$ | $\ell_1$ 范数的软阈值参数 |
| $\mathcal{O}(\cdot)$ | 渐近上界记号，如 $\mathcal{O}(1/k)$ |
| $K$ | 收敛率估计中截取的迭代步数 |

约定：上标 $k$ 标记迭代轮次，$x_i^{k+1}$ 是第 $k$ 轮算出的新点，$x_1^\ast,x_2^\ast,y^\ast$ 是原问题的最优解与乘子。三张子页都沿用这张表。

利用这些记号，ADMM 的一轮迭代写成

$$x_1^{k+1}=\arg\min_{x_1}L_\rho(x_1,x_2^k,y^k),\quad x_2^{k+1}=\arg\min_{x_2}L_\rho(x_1^{k+1},x_2,y^k),\quad y^{k+1}=y^k+\tau\rho\,(A_1x_1^{k+1}+A_2x_2^{k+1}-b). \tag{2}$$

其中 $x_1$ 步与 $x_2$ 步各自只含一块变量；推导与三个子问题的写法见 [ADMM 的推导与迭代格式](admm-derivation.md)。

## 3. 本页内容

| 页面 | 主要内容 |
| :--- | :--- |
| [ADMM 的推导与迭代格式](admm-derivation.md) | 增广拉格朗日函数与两块耦合的困难、三步交替格式、三个子问题的结构、缩放形式及其推导、与 ALM 的关系、Douglas–Rachford 分裂与等价性 |
| [ADMM 的收敛性](admm-convergence.md) | 原始残差与对偶残差、单步迭代的近似 KKT 条件、Lyapunov 下降不等式与收敛定理、多块情形的反例、收敛率与停机准则 |
| [ADMM 的应用与变体](admm-applications.md) | 线性化子问题的两条出口、缓存分解与优化转移、自适应罚因子、多块更新、LASSO 的完整迭代与对偶形式、consensus 形式 |

三页按「推导 → 收敛 → 应用」的顺序排成一条线：第一页给格式，第二页补上为什么收敛、什么时候可以停，第三页把子问题化简到能算。三页共用上表记号；各自的编号结论互不沿用，引用时要写全目标页。

三页的依赖与假设强弱：

- 第一页自足：从 [ADMM 的推导与迭代格式](admm-derivation.md) 的定义 1.1 的增广拉格朗日函数到同页定义 1.2 的交替格式，再到同页命题 3.1 的缩放形式与同页定理 5.1 的 Douglas–Rachford 等价。
- 第二页以第一页的三步格式为起点：在 [ADMM 的收敛性](admm-convergence.md) 的假设 2.1 下给出同页命题 1.1 与定理 2.1，并补上收敛率与停机准则。
- 第三页把第一页的子问题接过去：[ADMM 的应用与变体](admm-applications.md) 的命题 1.1 的线性化、同页命题 3.1 的软阈值，以及 LASSO 与 consensus 的迭代。
- 第二页的残差定义还被第三页的自适应罚因子直接使用，因此建议先读第二页的原始残差与对偶残差。

## 4. 核心结论与代价速查

下表把三张子页的核心结论并排：同一组问题，不同的假设付出不同的代价。

| 情形或方法 | 假设 | 速率 | 步长或每步代价 |
| :--- | :--- | :--- | :--- |
| 标准两块 ADMM | [ADMM 的收敛性](admm-convergence.md) 的假设 2.1（闭凸真、子问题唯一解、原始解集非空、Slater）；$A_1,A_2$ 列满秩 | 遍历 $\mathcal{O}(1/k)$；最好一步 $\mathcal{O}(k^{-1/2})$ | $\tau\in(0,(1+\sqrt5)/2)$，每步两次单块极小 |
| 强凸一块 + 梯度 Lipschitz 一块 | 同标准两块 ADMM | 线性收敛 | 同上 |
| 线性化 $x_1$ 步 | $f_1$ 可微（梯度步）或只线性化二次项（近似点梯度步） | — | $\eta_k\le1/(\rho\|A_1\|_2^2)$，每步一次梯度步或近似点梯度步 |
| 多块 ADMM（三块及以上） | — | 无收敛保证 | — |

标准两块一行的收敛结论来自 [ADMM 的收敛性](admm-convergence.md) 的定理 2.1，速率两行来自同页第 3 节，线性化一行来自 [ADMM 的应用与变体](admm-applications.md) 的命题 1.1，多块一行来自同页警告。

两条速率不矛盾：平均值是 $\mathcal{O}(1/k)$，但不对单步作保证；最好的单步只有 $\mathcal{O}(k^{-1/2})$。

其他核心结论与出处：

| 结论 | 内容 | 出处 |
| :--- | :--- | :--- |
| 增广拉格朗日函数 | 拉格朗日函数加二次罚项 $\frac{\rho}{2}\|A_1x_1+A_2x_2-b\|_2^2$，罚因子取有限值 | [ADMM 的推导与迭代格式](admm-derivation.md) 的定义 1.1 |
| 交替方向乘子法 | $x_1$ 步用 $x_2^k$，$x_2$ 步用刚算出的 $x_1^{k+1}$，与 ALM 只差这一处 | 同页定义 1.2 |
| 缩放形式 | $u=y/\rho$，$u^{k+1}=u^k+w^{k+1}$，$y^k=\rho u^k$ | 同页命题 3.1 |
| Douglas–Rachford 等价 | 对偶问题上的 DR 迭代与 ADMM 逐项一致 | 同页定理 5.1 |
| 单步近似 KKT | $\tau=1$ 时 $x_2$ 步的 KKT 条件精确成立，$x_1$ 步只差 $\rho A_1^\top A_2(x_2^{k-1}-x_2^k)$ | [ADMM 的收敛性](admm-convergence.md) 的命题 1.1 |
| 收敛定理 | 假设 2.1 下，$A_1,A_2$ 列满秩，$\tau\in(0,(1+\sqrt5)/2)$ 时序列收敛到 KKT 对 | 同页定理 2.1 |
| 收敛率 | 遍历意义 $\mathcal{O}(1/k)$，$\min_{j\le K}\|r^j\|_2=\mathcal{O}(K^{-1/2})$ | 同页第 3 节 |
| 停机准则 | $\|r^k\|\le\epsilon^{\mathrm{pri}}$ 与 $\|s^k\|\le\epsilon^{\mathrm{dual}}$ 同时成立 | 同页第 4 节 |
| 线性化 | 可微时退化为一步梯度步，否则一步近似点梯度步，$\eta_k\le1/(\rho\|A_1\|_2^2)$ | [ADMM 的应用与变体](admm-applications.md) 的命题 1.1 |
| 软阈值 | $\mathrm{prox}_{\lambda\|\cdot\|_1}(v)_i=\operatorname{sign}(v_i)\max\{|v_i|-\lambda,0\}$ | 同页命题 3.1 |
| consensus 形式 | $z$ 步是平均，$u_i$ 步累加偏离量 | 同页第 4 节 |

## 5. 阅读路线

三页按「推导 → 收敛 → 应用」的顺序读最省力，前一页的结论就是后一页的工具：

1. 先读[ADMM 的推导与迭代格式](admm-derivation.md)：从增广拉格朗日函数讲起，给出三步交替格式、三个子问题的结构、缩放形式与 Douglas–Rachford 等价性。
2. 再读[ADMM 的收敛性](admm-convergence.md)：定义原始残差与对偶残差，给出 Lyapunov 下降不等式、收敛定理、收敛率与停机准则。
3. 最后读[ADMM 的应用与变体](admm-applications.md)：线性化子问题、缓存分解与自适应罚因子，以及 LASSO 与 consensus 的完整迭代。

跳读入口：

- 只想要结论：看上一节「核心结论与代价速查」的第一张表，再核对 [ADMM 的收敛性](admm-convergence.md) 的定理 2.1。
- 只关心子问题怎么算：直接读 [ADMM 的应用与变体](admm-applications.md) 第 1–4 节。
- 只关心格式从哪来：读 [ADMM 的推导与迭代格式](admm-derivation.md) 第 1–5 节。

## 6. 一个入口例题

!!! example "例 1（LASSO 的一次 ADMM 迭代）"
    在 [ADMM 的应用与变体](admm-applications.md) 第 3 节的 LASSO 分裂 $x-z=0$ 下，取数据矩阵 $C=I_2$（子页记作 $A$）、响应 $d=(1,2)^\top$（子页记作 $b$）、正则化参数 $\mu=1$、$\rho=1$、$z^0=(0,0)^\top$、$y^0=0$。完成一步迭代，并判断能否按残差停机。

??? note "解答"
    **第一步（用 [ADMM 的推导与迭代格式](admm-derivation.md) 的定义 1.2 与 [ADMM 的应用与变体](admm-applications.md) 的式 (3)）**：把 LASSO 写成两块问题：$x_1=x$、$x_2=z$，$A_1=I$、$A_2=-I$。$x$ 步是线性方程组 $(C^\top C+\rho I)x^1=C^\top d+\rho z^0-y^0$，解得
    
    $$x^1=(C^\top C+\rho I)^{-1}(C^\top d+\rho z^0-y^0)=\tfrac12(1,2)^\top=(0.5,1)^\top.$$
    
    **第二步（用 [ADMM 的应用与变体](admm-applications.md) 的命题 3.1）**：$z$ 步是 $\ell_1$ 邻近算子，阈值 $\mu/\rho=1$，逐分量计算
    
    $$z^1_i=\operatorname{sign}(x^1_i)\max\{|x^1_i|-1,0\},\qquad i=1,2,$$
    
    得 $z^1=(0,0)^\top$。
    
    **第三步（用 [ADMM 的收敛性](admm-convergence.md) 的式 (2)）**：$y^1=y^0+\rho(x^1-z^1)=(0.5,1)^\top$；$r^1=x^1-z^1=(0.5,1)^\top$，$s^1=A_1^\top A_2(x_2^0-x_2^1)=z^1-z^0=0$。按该页第 4 节，两个残差要同时检查，$r^1\ne0$ 时不能停机。
    
    三步分别用到三张子页的结论：格式来自定义 1.2，闭式来自命题 3.1，残差来自式 (2)。

## 7. 术语速查

| 术语 | 英文 | 第一次定义或使用 |
| :--- | :--- | :--- |
| **增广拉格朗日函数** | augmented Lagrangian function | [ADMM 的推导与迭代格式](admm-derivation.md) 的定义 1.1 |
| **交替方向乘子法** | alternating direction method of multipliers，ADMM | 同页定义 1.2 |
| **缩放乘子** | scaled dual variable | 同页命题 3.1 |
| **原始残差** | primal residual | [ADMM 的收敛性](admm-convergence.md) 的式 (2) |
| **对偶残差** | dual residual | 同上 |
| **Lyapunov 函数** | Lyapunov function | 同页定理 2.1 的证明，记作 $\Phi_k$ |
| **邻近算子** | proximal operator | [ADMM 的推导与迭代格式](admm-derivation.md) 第 2 节 |
| **软阈值** | soft-thresholding | [ADMM 的应用与变体](admm-applications.md) 的命题 3.1 |
| **consensus 形式** | consensus form | 同页第 4 节 |
| **缓存分解** | cached factorization | 同页第 2 节 |
| **自适应罚因子** | adaptive penalty parameter | 同页第 2 节 |
| **Douglas–Rachford 分裂** | Douglas–Rachford splitting | [ADMM 的推导与迭代格式](admm-derivation.md) 第 5 节 |
| **变量分裂** | variable splitting | [ADMM 的推导与迭代格式](admm-derivation.md) 第 1 节 |
| **停机准则** | stopping criterion | [ADMM 的收敛性](admm-convergence.md) 第 4 节 |
| **近似 KKT 条件** | approximate KKT condition | 同页命题 1.1 |

## 8. 小结

- ADMM 只改 ALM 的一处：$x_2$ 步用刚算出的 $x_1^{k+1}$，两个子问题各自只含一块变量（[ADMM 的推导与迭代格式](admm-derivation.md) 的定义 1.2）。
- 缩放形式把乘子收进平方，$u=y/\rho$ 是累积的原始残差，$u^{k+1}=u^k+w^{k+1}$。
- 标准收敛要 $A_1,A_2$ 列满秩与 $\tau\in(0,(1+\sqrt5)/2)$；一般凸问题只有遍历 $\mathcal{O}(1/k)$，多块没有收敛保证。
- 子问题的两条出口是邻近算子与线性方程组；线性化后退化为一次梯度步或近似点梯度步。
- 从对偶侧看，ADMM 等价于在对偶问题上的 Douglas–Rachford 迭代（[ADMM 的推导与迭代格式](admm-derivation.md) 的定理 5.1）。

!!! note "注（三个易错点）"
    - **多块不能外推**：两块 ADMM 的收敛定理不能推到三块及以上，多块 ADMM 存在发散反例（[ADMM 的收敛性](admm-convergence.md) 的警告）。
    - **$\mathcal{O}(1/k)$ 不是线性收敛**：一般凸问题只有遍历意义；线性收敛要一块强凸、另一块梯度 Lipschitz。
    - **两个残差都要检查**：只查 $r^k$ 或只查 $s^k$ 都会误停（[ADMM 的收敛性](admm-convergence.md) 的例 1.1）。

## 9. 相关页面

- 子页：[ADMM 的推导与迭代格式](admm-derivation.md)、[ADMM 的收敛性](admm-convergence.md)、[ADMM 的应用与变体](admm-applications.md)
- 先修：[增广拉格朗日函数法](alm.md)、[对偶理论](duality.md)、[次梯度法与投影梯度法](gradient-accelerated-subgradient.md)、[梯度类方法与加速](gradient-accelerated.md)、[凸函数](convex-functions.md)
- 同族方法：[对偶算法](dual-algorithms.md)、[牛顿法](newton.md)
- 子问题：[最小二乘问题](../numerical-linear-algebra/least-squares.md)、[Krylov 子空间方法与共轭梯度法](../numerical-linear-algebra/krylov-cg.md)
- 栏目索引：[最优化](index.md)
