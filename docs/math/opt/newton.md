# 牛顿法

无约束优化的一阶方法每步只用梯度，在病态二次问题上迭代次数随条件数增长；**牛顿法**（Newton method）额外使用**海瑟矩阵**（Hessian）提供的曲率信息，在当前点构造二次模型，经典情形下以该模型的最小点作为下一步。本页是牛顿法这一组三页的入口：统一问题设定与记号，给出三张子页的分工、代价与速率对照、阅读路线，并用一道题把三页的核心结论串起来；定义、证明与习题留在各主题页。

!!! tip "前置与后续"
    前置：一阶与二阶最优性条件见[最优性条件](optimality.md)，海瑟矩阵的正定性与二阶判别见[凸函数](convex-functions.md)，步长、线搜索与条件数见[梯度下降法](gradient-descent.md)。
    后续：一阶方法的加速见[梯度类方法与加速](gradient-accelerated.md)，大规模数据上的替代方法见[随机优化算法](sgd.md) 与[方差缩减与前沿](variance-reduction.md)，解方程背景见[非线性方程求根](../numerical-analysis/nonlinear-equations.md)。

## 1. 这一组页面讨论的问题

本组讨论无约束问题

$$\min_{\boldsymbol{x}\in\mathbb{R}^n} f(\boldsymbol{x}),$$

其中 $f:\mathbb{R}^n\to\mathbb{R}$ 二阶连续可微。记第 $k$ 个迭代点为 $\boldsymbol{x}_k$（$k=0,1,\dots$），搜索方向为 $\boldsymbol{d}_k$，步长为 $\alpha_k$。梯度法取 $\boldsymbol{d}_k=-\nabla f(\boldsymbol{x}_k)$；牛顿法取 $\nabla^2f(\boldsymbol{x}_k)$，把 $f$ 在 $\boldsymbol{x}_k$ 处的二次模型极小化，得到**牛顿方程**（Newton equation）

$$\nabla^2f(\boldsymbol{x}_k)\boldsymbol{d}_k=-\nabla f(\boldsymbol{x}_k),$$

再令 $\boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\alpha_k\boldsymbol{d}_k$。$\alpha_k\equiv1$ 时是**经典牛顿法**（classical Newton method）；允许 $\alpha_k<1$、由线搜索确定时是**阻尼牛顿法**（damped Newton method）；不精确求解牛顿方程得到**非精确牛顿法**（inexact Newton method）；把 $\nabla^2f(\boldsymbol{x}_k)$ 换成只由梯度差更新的矩阵，则是**拟牛顿法**（quasi-Newton method），其中有 **BFGS**（Broyden–Fletcher–Goldfarb–Shanno）与有限内存的 **L-BFGS**（limited-memory BFGS）。

三张子页沿着这条链条分工：先证明牛顿法的二次模型与局部二阶收敛，再补上「初值太远、海瑟矩阵不正定、方程只能近似求解」的对策，最后用梯度差累积近似矩阵，把每步求解线性方程组换成低阶更新。

## 2. 记号

三张子页都用下标记迭代点，共用下表记号。

| 记号 | 含义 |
| :--- | :--- |
| $f,\ \nabla f,\ \nabla^2f$ | 目标函数（二阶连续可微）、其梯度与海瑟矩阵 |
| $\boldsymbol{x}_k,\ \boldsymbol{d}_k,\ \alpha_k$ | 第 $k$ 个迭代点、搜索方向与步长，$k=0,1,\dots$ |
| $\boldsymbol{x}^*,\ f^*$ | 极小点与最优值 $f^*=f(\boldsymbol{x}^*)$ |
| $\boldsymbol{g}_k$ | 第 $k$ 步的梯度，$\boldsymbol{g}_k=\nabla f(\boldsymbol{x}_k)$ |
| $\boldsymbol{s}_k,\ \boldsymbol{y}_k$ | 点差 $\boldsymbol{s}_k=\boldsymbol{x}_{k+1}-\boldsymbol{x}_k$ 与梯度差 $\boldsymbol{y}_k=\nabla f(\boldsymbol{x}_{k+1})-\nabla f(\boldsymbol{x}_k)$ |
| $\boldsymbol{B}_k$ | 拟牛顿矩阵，近似 $\nabla^2f(\boldsymbol{x}_k)$，初始矩阵 $\boldsymbol{B}_0$ 取对称正定 |
| $\eta_k$ | 非精确牛顿法的**强迫序列**（forcing sequence），控制牛顿方程的相对残差 |
| $Q,\ \boldsymbol{b}$ | 正定二次函数 $f(\boldsymbol{x})=\frac12\boldsymbol{x}^{\top}Q\boldsymbol{x}+\boldsymbol{b}^{\top}\boldsymbol{x}$ 的数据，$Q$ 对称正定 |
| $\lambda_1,\ \lambda_n$ | $Q$ 的最小、最大特征值；正定二次函数上 $\kappa=\lambda_n/\lambda_1$ |
| $L,\ \mu$ | 梯度 Lipschitz 常数与强凸常数，$0<\mu\le L$；一般情形 $\kappa=L/\mu$ |
| $m$ | L-BFGS 保留的点差—梯度差对数 |
| $\boldsymbol{I}$ | $n$ 阶单位矩阵 |
| $\operatorname{diag}(d_1,\dots,d_n)$ | 以 $d_1,\dots,d_n$ 为对角元的对角矩阵 |
| $\boldsymbol{A}\succ0$ | 对称矩阵 $\boldsymbol{A}$ 正定，即 $\boldsymbol{z}^{\top}\boldsymbol{A}\boldsymbol{z}>0$ 对一切 $\boldsymbol{z}\ne\boldsymbol{0}$ |
| $\mathcal{O}(\cdot)$ | 渐近上界 |

约定：收敛速率未特别说明时按 $Q$-阶理解（以迭代误差或梯度范数衡量），次线性情形直接写 $\mathcal{O}(\cdot)$；跨页引用一律写成「目标页标题 的定理 X.Y」，三页各自从 1 起编号。

## 3. 本页内容

三张子页按「为什么快 → 不满足条件时怎么办 → 不算海瑟矩阵行不行」分工：

| 页面 | 主要内容 |
| :--- | :--- |
| [经典牛顿法与局部二次收敛](newton-classical.md) | 梯度法在二次模型上的条件数依赖、牛顿方程与经典牛顿法、正定二次函数上一步到达最优点、仿射不变性、局部 $Q$-二次收敛定理 |
| [阻尼、线搜索与非精确牛顿法](newton-damped-inexact.md) | 牛顿方向的下降性、阻尼牛顿法与步长限制、海瑟矩阵不正定时的二次正则化、非精确牛顿法与强迫序列、Newton–CG（用共轭梯度法解牛顿方程） |
| [拟牛顿条件、BFGS 与 L-BFGS](newton-quasinewton.md) | 割线方程（secant equation）、曲率条件（curvature condition）与 Wolfe 线搜索、秩一修正与 BFGS 公式、变分解释、正定性、$Q$-超线性收敛、L-BFGS 与三类方法的对比 |

三页是一条直线，不是三个可跳读的话题：第一页只回答「牛顿法为什么快、局部在什么条件下保证二次收敛」；第二页处理[经典牛顿法与局部二次收敛](newton-classical.md) 的定理 4.1 管不到的情形——初始点远、海瑟矩阵不正定、牛顿方程只能近似求解；第三页放弃显式海瑟矩阵，用梯度差更新正定近似矩阵。每一行的假设都要按出处页核对后再使用。

## 4. 核心结论与代价速查

第一张表把三张子页的方法与作为对照的梯度法并排，第二张表给出每条关键结论的出处；误差口径与完整假设以出处页为准。

| 方法 | 假设 | 速率 | 步长 | 每步代价与存储 |
| :--- | :--- | :--- | :--- | :--- |
| [梯度下降法](gradient-descent.md)（对照） | $f$ 凸且 $L$-光滑；强凸时另需 $\mu$-强凸 | 凸：$\mathcal{O}(1/k)$ 函数值差；强凸：$Q$-线性，因子由 $\kappa$ 决定 | 常数步长 | $\mathcal{O}(n)$，存储 $\mathcal{O}(n)$ |
| 经典牛顿法 | 初值足够近、$\nabla^2f(\boldsymbol{x}^*)\succ0$、海瑟矩阵在 $\boldsymbol{x}^*$ 邻域 Lipschitz | 迭代距离局部 $Q$-二次 | $\alpha_k\equiv1$ | 解 $n$ 阶方程组 $\mathcal{O}(n^3)$，存储 $\mathcal{O}(n^2)$ |
| 阻尼牛顿法 | $\nabla^2f(\boldsymbol{x}_k)\succ0$（或二次正则化后正定） | 函数值单调不增，靠近后恢复局部 $Q$-二次 | $\alpha_k\in(0,1]$，由线搜索定 | 同经典牛顿法，再加一次线搜索 |
| 非精确牛顿法 | $\nabla^2f(\boldsymbol{x}^*)\succ0$，线性求解的相对精度为 $\eta_k$ | 梯度范数的收敛阶由 $\eta_k$ 决定：$Q$-线性、$Q$-超线性或 $Q$-二次 | 牛顿方向由近似解给出 | 若干次海瑟矩阵—向量积，存储 $\mathcal{O}(n)$ |
| BFGS | 初始 $\boldsymbol{B}_0\succ0$、曲率条件 $\boldsymbol{s}_k^{\top}\boldsymbol{y}_k>0$（Wolfe 线搜索保证）；全局收敛另需下水平集凸与海瑟矩阵一致正定有界 | 全局收敛；局部迭代距离 $Q$-超线性（需海瑟矩阵在 $\boldsymbol{x}^*$ 处 Lipschitz） | Wolfe 线搜索 | 秩二更新 $\mathcal{O}(n^2)$，存储 $\mathcal{O}(n^2)$ |
| L-BFGS | 同 BFGS，保留最近 $m$ 组点差—梯度差 | 同 BFGS | Wolfe 线搜索 | $\mathcal{O}(mn)$，存储 $\mathcal{O}(mn)$ |

同一行的速率与代价是成对的：经典牛顿法每步解一个 $\mathcal{O}(n^3)$ 的方程组，换来局部 $Q$-二次；拟牛顿类把每步降到 $\mathcal{O}(n^2)$（L-BFGS 为 $\mathcal{O}(mn)$），收敛阶相应退到 $Q$-超线性。速度对照表中条件数 $\kappa$ 只出现在梯度法这一行：局部 $Q$-二次定理的常数依赖 $\nabla^2f(\boldsymbol{x}^*)$ 及其逆的范数，初始点邻域随 $\kappa$ 增大而缩小。

| 关键结论 | 内容 | 出处 |
| :--- | :--- | :--- |
| 梯度法的条件数依赖 | 正定二次函数上最优固定步长的最坏收缩率为 $(\kappa-1)/(\kappa+1)$ | [经典牛顿法与局部二次收敛](newton-classical.md) 的命题 1.1 |
| 二次函数上的一步 | 正定二次函数上经典牛顿法第一步即到达唯一极小点 | 同页的命题 3.1 |
| 局部 Q-二次收敛 | 初值足够近时，迭代距离与梯度范数都按平方缩小 | 同页的定理 4.1 |
| 牛顿方向的下降性 | $\boldsymbol{g}_k^{\top}\boldsymbol{d}_k=-\boldsymbol{g}_k^{\top}\nabla^2f(\boldsymbol{x}_k)^{-1}\boldsymbol{g}_k$，海瑟矩阵正定时为下降方向 | [阻尼、线搜索与非精确牛顿法](newton-damped-inexact.md) 的命题 2.1 |
| 非精确牛顿法 | 强迫序列 $\eta_k$ 控制线性求解精度，从而控制梯度范数的收敛阶 | 同页的定理 5.1 |
| 割线方程 | $\boldsymbol{B}_{k+1}\boldsymbol{s}_k=\boldsymbol{y}_k$ | [拟牛顿条件、BFGS 与 L-BFGS](newton-quasinewton.md) 的命题 1.1 |
| BFGS 保持正定 | 曲率条件成立且 $\boldsymbol{B}_k$ 正定时，BFGS 更新后 $\boldsymbol{B}_{k+1}$ 仍正定 | 同页的命题 4.1 |
| BFGS 的收敛 | 下水平集凸、海瑟矩阵一致正定有界，且需 Wolfe 线搜索与 $\boldsymbol{x}^*$ 处海瑟矩阵 Lipschitz 时，全局收敛并局部 $Q$-超线性 | 同页的定理 5.1 |
| L-BFGS 的代价 | 只保留最近 $m$ 组更新，存储与每步计算量都为 $\mathcal{O}(mn)$ | 同页的定义 5.1 |

## 5. 阅读路线

三页按「经典牛顿法 → 补缺口 → 拟牛顿」的顺序读最省力：

1. 先读[经典牛顿法与局部二次收敛](newton-classical.md)：从「梯度法为什么受条件数拖累」出发，导出牛顿方程，证明正定二次函数上一步到达最优点与换基不变性，再证局部 $Q$-二次收敛。
2. 再读[阻尼、线搜索与非精确牛顿法](newton-damped-inexact.md)：处理局部定理管不到的三处缺口——海瑟矩阵不正定时牛顿方向可能上升、初始点太远时纯牛顿步可能循环、海瑟矩阵太大时只能近似求解牛顿方程；对策是线搜索、二次正则化与强迫序列。
3. 最后读[拟牛顿条件、BFGS 与 L-BFGS](newton-quasinewton.md)：把海瑟矩阵换成由梯度差累积的正定近似矩阵，每步代价从 $\mathcal{O}(n^3)$ 降到 $\mathcal{O}(n^2)$，截断记忆后降到 $\mathcal{O}(mn)$。

跳读入口：

- 只想要结论：看上一节的速查表，再按出处核对 [经典牛顿法与局部二次收敛](newton-classical.md) 的定理 4.1 与 [拟牛顿条件、BFGS 与 L-BFGS](newton-quasinewton.md) 的定理 5.1。
- 只关心怎么补救初始点与不正定：读 [阻尼、线搜索与非精确牛顿法](newton-damped-inexact.md) 第 2–4 节。
- 只关心牛顿法为什么快：读 [经典牛顿法与局部二次收敛](newton-classical.md) 的命题 1.1 与第 4 节。
- 只关心矩阵更新的公式：读 [拟牛顿条件、BFGS 与 L-BFGS](newton-quasinewton.md) 第 1–4 节。
- 只关心大规模问题的每步代价：读 [拟牛顿条件、BFGS 与 L-BFGS](newton-quasinewton.md) 第 5 节。

## 6. 一个入口例题

下面用同一个二维正定二次函数，把三张子页的核心结论各用一次。

!!! example "例 1（同一目标上的三种方法）"
    设 $f(\boldsymbol{x})=\frac12\boldsymbol{x}^{\top}Q\boldsymbol{x}+\boldsymbol{b}^{\top}\boldsymbol{x}$，$Q=\operatorname{diag}(1,100)$，$\boldsymbol{b}=(-1,-100)^{\top}$，从 $\boldsymbol{x}_0=\boldsymbol{0}$ 出发。
    (1) 梯度法取最优固定步长，把误差缩小 $10^3$ 倍需要多少步？
    (2) 写出牛顿方向并判断它是否下降，经典牛顿法几步到达极小点？
    (3) 取 $\boldsymbol{B}_0=\boldsymbol{I}$ 的 BFGS 从同一起点走一步（用精确线搜索），验证曲率条件并说明 $\boldsymbol{B}_1$ 正定。

??? note "解答"
    **第 (1) 问（用[经典牛顿法与局部二次收敛](newton-classical.md) 的命题 1.1）**：极小点 $\boldsymbol{x}^*=-Q^{-1}\boldsymbol{b}=(1,1)^{\top}$，$\lambda_1=1$、$\lambda_n=100$，故 $\kappa=100$。梯度法的最优固定步长为 $\alpha=2/(\lambda_1+\lambda_n)=2/101$，最坏收缩率是 $(\kappa-1)/(\kappa+1)=99/101$。由 $(99/101)^k\le10^{-3}$ 得 $k\ge\ln10^3/\ln(101/99)\approx346$ 步。
    
    **第 (2) 问（用[经典牛顿法与局部二次收敛](newton-classical.md) 的命题 3.1 与[阻尼、线搜索与非精确牛顿法](newton-damped-inexact.md) 的命题 2.1）**：$\nabla f(\boldsymbol{x}_0)=\boldsymbol{b}=(-1,-100)^{\top}$，$\nabla^2f=Q$，故牛顿方向
    
    $$\boldsymbol{d}_0=-Q^{-1}\nabla f(\boldsymbol{x}_0)=(1,1)^{\top}.$$
    
    于是 $\nabla f(\boldsymbol{x}_0)^{\top}\boldsymbol{d}_0=-1-100=-101<0$，它是下降方向；又 $\boldsymbol{x}_0+\boldsymbol{d}_0=(1,1)^{\top}=\boldsymbol{x}^*$，经典牛顿法一步到达极小点。
    
    **第 (3) 问（用[拟牛顿条件、BFGS 与 L-BFGS](newton-quasinewton.md) 的定义 2.1 与命题 4.1）**：取 $\boldsymbol{B}_0=\boldsymbol{I}$，第一步方向 $\boldsymbol{p}_0=-\boldsymbol{B}_0^{-1}\nabla f(\boldsymbol{x}_0)=(1,100)^{\top}$。沿它做精确线搜索，
    
    $$\alpha_0=-\frac{\boldsymbol{g}_0^{\top}\boldsymbol{p}_0}{\boldsymbol{p}_0^{\top}Q\boldsymbol{p}_0}=\frac{10001}{1000001}>0 .$$
    
    于是 $\boldsymbol{s}_0=\alpha_0\boldsymbol{p}_0$、$\boldsymbol{y}_0=Q\boldsymbol{s}_0$，且
    
    $$\boldsymbol{s}_0^{\top}\boldsymbol{y}_0=\alpha_0^2\,\boldsymbol{p}_0^{\top}Q\boldsymbol{p}_0=\frac{10001^2}{1000001}>0,$$
    
    曲率条件成立，由命题 4.1 知 $\boldsymbol{B}_1$ 正定。与经典牛顿法相比，这一步只做一次秩二修正（$\mathcal{O}(n^2)$），不必形成或分解海瑟矩阵，代价换来的收敛保证是局部 $Q$-超线性而非 $Q$-二次。

## 7. 术语速查

| 术语 | 英文 | 第一次出现或定义 |
| :--- | :--- | :--- |
| **牛顿方程** | Newton equation | [经典牛顿法与局部二次收敛](newton-classical.md) 的定义 2.1 |
| **牛顿方向** | Newton direction | 同页的定义 2.1 |
| **经典牛顿法** | classical Newton method | 同页的定义 2.1 |
| **仿射不变性** | affine invariance | 同页的命题 3.2 |
| **阻尼牛顿法** | damped Newton method | [阻尼、线搜索与非精确牛顿法](newton-damped-inexact.md) 的定义 3.1 |
| **二次正则化** | quadratic regularization | 同页第 4 节 |
| **非精确牛顿法** | inexact Newton method | 同页的定义 5.1 |
| **强迫序列** | forcing sequence | 同页的定义 5.1 |
| **Newton–CG** | Newton–conjugate gradient | 同页第 5 节 |
| **拟牛顿法** | quasi-Newton method | [拟牛顿条件、BFGS 与 L-BFGS](newton-quasinewton.md) 第 1 节 |
| **割线方程** | secant equation | 同页的命题 1.1 |
| **曲率条件** | curvature condition | 同页的定义 2.1 |
| **BFGS** | Broyden–Fletcher–Goldfarb–Shanno | 同页的定义 3.1 |
| **L-BFGS** | limited-memory BFGS | 同页的定义 5.1 |
| **秩二修正** | rank-two update | 同页的定义 3.1 |
| **Wolfe 线搜索** | Wolfe line search | 同页第 2 节 |

## 8. 小结

- 二阶信息的价值在于把局部模型变成二次：正定二次函数上经典牛顿法一步到达极小点，一般函数在 $\nabla^2f(\boldsymbol{x}^*)\succ0$ 且初值足够近时局部 $Q$-二次收敛。
- 局部定理的前提不可省：初值近、海瑟矩阵正定、海瑟矩阵 Lipschitz；不满足时用线搜索、二次正则化与非精确求解补上缺口。
- 拟牛顿法用割线方程与曲率条件累积正定近似矩阵，代价降到 $\mathcal{O}(n^2)$（L-BFGS 为 $\mathcal{O}(mn)$），速率变为局部 $Q$-超线性。
- 代价与速率成对：把每步代价降下来，就要用收敛阶的下降来换；选方法时要同时看每步能承受的代价与所需的收敛阶。

## 9. 相关页面

- 子页：[经典牛顿法与局部二次收敛](newton-classical.md)、[阻尼、线搜索与非精确牛顿法](newton-damped-inexact.md)、[拟牛顿条件、BFGS 与 L-BFGS](newton-quasinewton.md)
- 先修：[最优性条件](optimality.md)、[凸函数](convex-functions.md)、[梯度下降法](gradient-descent.md)、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)
- 后续：[梯度类方法与加速](gradient-accelerated.md)、[随机优化算法](sgd.md)、[方差缩减与前沿](variance-reduction.md)
- 对照与应用：[非线性方程求根](../numerical-analysis/nonlinear-equations.md)、[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)、[机器学习与最优化](intro.md)
- 栏目索引：[最优化](index.md)
