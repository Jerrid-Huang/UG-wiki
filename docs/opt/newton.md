# 牛顿法

无约束优化的一阶方法只看梯度，牛顿法（Newton method）则同时使用海瑟矩阵（Hessian）提供曲率信息：它在当前点构造二次模型，并以该模型的最小点作为下一步。本页是这组三页的入口，交代三页的分工、依赖顺序与统一记号；定义、证明、例题与习题都在各主题页里。

!!! tip "前置与后续"
    本组三页：[经典牛顿法与局部二次收敛](newton-classical.md)、[阻尼、线搜索与非精确牛顿法](newton-damped-inexact.md)、[拟牛顿条件与 BFGS/L-BFGS](newton-quasinewton.md)。前置：[最优性条件](optimality.md)（$\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$ 与二阶充分条件）、[凸函数](convex-functions.md)（海瑟矩阵正定与二阶判别），以及多元微积分中的二阶 Taylor 展开；线搜索与步长的细节见[梯度下降法](gradient-descent.md)。后续：[梯度类方法与加速](gradient-accelerated.md)（一阶方法的加速与邻近算子）、[随机优化算法](sgd.md)（大规模数据下的一阶替代）与[方差缩减与前沿](variance-reduction.md)；解方程背景见[非线性方程求根](../math/numerical-analysis/nonlinear-equations.md)。
    
## 1. 二阶信息值什么钱

梯度法每步只花 $\mathcal{O}(n)$ 次运算，速率却被条件数卡住：在正定二次目标上，最优固定步长的最坏收缩率是 $(\kappa-1)/(\kappa+1)$：$\kappa=100$ 时把误差压三个数量级就要 300 多步（例 1.1 算过），$\kappa=10^3$ 时是数千步。牛顿法每步多花一次 $n$ 阶分解（$\mathcal{O}(n^3)$），换来迭代次数几乎与条件数无关——这就是整组页面反复出现的取舍：用每步的代价换迭代的次数。

代价的量级也不一样：解一个 $n$ 阶方程组是 $\mathcal{O}(n^3)$，而拟牛顿法更新一个近似矩阵只要 $\mathcal{O}(n^2)$，这就是第三页要省下来的东西。

三个主题页把这条取舍拆开讲：第一页回答「二次模型从哪里来、为什么收敛得快」，第二页回答「初值不好或海瑟不正定时怎么救」，第三页回答「干脆不算海瑟矩阵行不行」。

## 2. 本页内容

| 主题页 | 主要内容 |
| :--- | :--- |
| [经典牛顿法与局部二次收敛](newton-classical.md) | 梯度法在二次模型上的条件数依赖、牛顿方向与经典牛顿法、正定二次函数上一步到达最优点、仿射不变性、局部 Q-二次收敛定理 |
| [阻尼、线搜索与非精确牛顿法](newton-damped-inexact.md) | 牛顿方向的下降性、阻尼牛顿法与步长限制、海瑟矩阵不正定时的二次正则化、非精确牛顿法与强迫序列、Newton–CG |
| [拟牛顿条件与 BFGS/L-BFGS](newton-quasinewton.md) | 割线方程、曲率条件与 Wolfe 线搜索、SR1 与 BFGS 公式、变分解释、正定性、Q-超线性收敛、L-BFGS 与三类方法的对比 |

## 3. 三类方法的代价与速率

| 方法 | 每步代价 | 存储 | 速率 | 前提 |
| :--- | :--- | :--- | :--- | :--- |
| 梯度法 | $\mathcal{O}(n)$ | $\mathcal{O}(n)$ | Q-线性，因子由 $\kappa$ 决定 | $f$ 光滑且（强）凸 |
| 经典牛顿法 | $\mathcal{O}(n^3)$ | $\mathcal{O}(n^2)$ | 局部 Q-二次 | 初值足够近、海瑟矩阵正定 |
| 阻尼牛顿法 | $\mathcal{O}(n^3)$ 再加一次线搜索 | $\mathcal{O}(n^2)$ | 函数值单调不增，靠近后恢复 Q-二次 | 海瑟矩阵正定（或正则化后正定） |
| 非精确牛顿法 | 若干次海瑟矩阵—向量积 | $\mathcal{O}(n)$ | 由强迫序列 $\eta_k$ 决定，可为线性、超线性或二次 | 有高效的线性求解器 |
| BFGS | $\mathcal{O}(n^2)$ | $\mathcal{O}(n^2)$ | 全局收敛，渐近 Q-超线性 | 曲率条件（Wolfe 线搜索可保证） |
| L-BFGS | $\mathcal{O}(mn)$ | $\mathcal{O}(mn)$ | 同上 | 同上 |

表中 $\kappa$ 是条件数，$m$ 是 L-BFGS 保留的点差—梯度差对数。每一行的结论都在主题页里证明；这里只提示一件事：速率与代价是成对出现的，换更快的速率就要付更高的每步代价，而拟牛顿类方法用「近似矩阵」把两者折中。

## 4. 阅读路线

1. 先读[经典牛顿法与局部二次收敛](newton-classical.md)：它从「梯度法为什么在病态问题上慢」出发，导出牛顿方程，证明正定二次函数上一步到达最优点与换基不变性，再给出局部 Q-二次收敛定理。
2. 再读[阻尼、线搜索与非精确牛顿法](newton-damped-inexact.md)：它处理局部定理管不到的两处缺口——海瑟矩阵不正定时牛顿方向可能上升，初始点太远时纯牛顿步可能循环；对策是线搜索、二次正则化与近似求解牛顿方程。
3. 最后读[拟牛顿条件与 BFGS/L-BFGS](newton-quasinewton.md)：它把海瑟矩阵换成用梯度差累积出来的正定近似矩阵，代价从 $\mathcal{O}(n^3)$ 降到 $\mathcal{O}(n^2)$，截断记忆后降到 $\mathcal{O}(mn)$。

三页记号统一：$\boldsymbol{x}_k$ 是第 $k$ 个迭代点，$f$ 二阶连续可微，$\nabla f$ 与 $\nabla^2f$ 是梯度与海瑟矩阵，$\alpha_k$ 是步长，$\boldsymbol{d}_k$ 是搜索方向；拟牛顿部分另外用点差 $\boldsymbol{s}_k=\boldsymbol{x}_{k+1}-\boldsymbol{x}_k$ 与梯度差 $\boldsymbol{y}_k=\nabla f(\boldsymbol{x}_{k+1})-\nabla f(\boldsymbol{x}_k)$。

## 5. 一个入口例题

下面的小例子把整组的动机算成数字：同一个二次目标，梯度法要几百步，牛顿法只要一步。

!!! example "例 1.1（同一目标上的两种迭代）"
    设 $f(\boldsymbol{x})=\frac12\boldsymbol{x}^TQ\boldsymbol{x}+\boldsymbol{b}^T\boldsymbol{x}$，$Q=\operatorname{diag}(1,100)$，$\boldsymbol{b}=(-1,-100)^T$。取梯度法的最优固定步长 $\alpha=2/(\lambda_1+\lambda_n)$，问把误差降低 $10^3$ 倍需要多少步；再问经典牛顿法需要几步。
    
??? note "解答"
    极小点是 $\boldsymbol{x}^*=-Q^{-1}\boldsymbol{b}=(1,1)^T$，条件数 $\kappa=100$。梯度法的最坏收缩率是 $(\kappa-1)/(\kappa+1)=99/101\approx0.9802$，要 $0.9802^k\le10^{-3}$ 需 $k\ge\ln10^3/\ln(101/99)\approx346$ 步。
    
    经典牛顿法在正定二次函数上第一步就到达 $\boldsymbol{x}^*$（见[经典牛顿法与局部二次收敛](newton-classical.md) 的命题 3.1）：牛顿方向由 $Q$ 与 $\nabla f$ 直接定出，与条件数无关。这就是「二阶信息值钱」的最直接证据。
    
## 6. 相关页面

- 子页：[经典牛顿法与局部二次收敛](newton-classical.md)、[阻尼、线搜索与非精确牛顿法](newton-damped-inexact.md)、[拟牛顿条件与 BFGS/L-BFGS](newton-quasinewton.md)
- 栏目索引：[最优化](index.md)
- 先修：[最优性条件](optimality.md)、[凸函数](convex-functions.md)、[梯度下降法](gradient-descent.md)
- 一阶对照：[梯度类方法与加速](gradient-accelerated.md)、[随机优化算法](sgd.md)、[方差缩减与前沿](variance-reduction.md)
- 线性代数工具：[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)、[高斯消去、LU 分解与灵敏度分析](../math/numerical-linear-algebra/gauss-lu.md)
- 解方程与应用：[非线性方程求根](../math/numerical-analysis/nonlinear-equations.md)、[机器学习与最优化](intro.md)
