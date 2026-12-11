# 梯度下降法

最朴素的极小化策略是「沿着下坡走」：每步取负梯度作方向，再决定沿着它走多远。这个策略本身只有一行公式，围绕它的两个问题却撑起了整个一阶方法——步长怎么选，速率怎么证。本页是这组页面的入口，交代三个主题页的分工、依赖顺序与统一记号。

!!! tip "前置与后续"
    前置：多元微积分中的梯度与 Hessian，以及[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)中的谱范数与条件数。后续：[非线性方程求根](../math/numerical-analysis/nonlinear-equations.md)中的 Newton 法（二阶收敛，可与本组的一阶方法对照）；[梯度类方法与加速](gradient-accelerated.md)把梯度下降推广到非光滑项与加速；[最小二乘问题](../math/numerical-linear-algebra/least-squares.md)是 PŁ 条件的标准实例。

## 迭代格式与两个问题

迭代法的一般格式是 $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k+\alpha_k\boldsymbol{d}^k$：方向 $\boldsymbol{d}^k$ 决定往哪走，步长 $\alpha_k$ 决定走多远。取 $\boldsymbol{d}^k=-\nabla f(\boldsymbol{x}^k)$ 就得到全部的讨论对象

$$\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\alpha_k\nabla f(\boldsymbol{x}^k).$$

公式只有一行，难点在它后面：$\alpha_k$ 取常数、取精确一维极小、还是按准则试探，直接决定了所要求解的一维问题；而一旦步长定下来，能证明的收敛速率就只由 $f$ 的曲率（即条件数）决定。本组页面按这两个问题分工。

## 本页内容

| 主题页 | 主要内容 |
| :--- | :--- |
| [梯度下降的迭代格式与步长](gradient-descent-stepsize.md) | 下降方向与迭代格式、局部二次模型、二次目标上的最优常数步长、精确线搜索、Armijo 与回溯法、Goldstein 与 Wolfe 准则 |
| [光滑与强凸假设下的收敛率](gradient-descent-convergence.md) | $L$-光滑与 $m$-强凸、二次上界引理、凸情形的 $O(1/k)$、强凸情形的 $Q$-线性收敛与条件数的作用 |
| [结构性条件与非凸收敛](gradient-descent-nonconvex.md) | 局部强凸性、PŁ 条件与规则性条件、过参数化线性回归的隐式正则、非凸情形下降到稳定点、随机初始化与鞍点 |

三页的假设是逐层放松的：第 2 页要 $f$ 强凸，第 3 页只要 PŁ 条件或规则性条件，第 1 页则完全不谈 $f$ 的形状、只谈一步怎么迈。

## 三页的核心结论

| 情形 | 假设 | 速率 | 步长 |
| :--- | :--- | :--- | :--- |
| 凸 | $f$ 凸且 $L$-光滑 | $f(\boldsymbol{x}^k)-f^*\le L\lvert\boldsymbol{x}^0-\boldsymbol{x}^*\rvert^2/(2k)$ | $\alpha=1/L$ |
| 强凸 | $mI\preceq\nabla^2f\preceq LI$ | $Q$-线性，因子 $\left((\kappa-1)/(\kappa+1)\right)^2$ | $\alpha=2/(m+L)$ |
| PŁ | 不要求 $f$ 凸 | 线性，因子 $1-\mu/L$ | $\alpha=1/L$ |
| 非凸 | $f$ 下方有界 | 轨迹中出现 $\varepsilon$-稳定点，$O(1/\varepsilon^2)$ 步 | $\alpha=1/L$ |

表中 $\kappa=L/m$ 为条件数：第一行只有次线性的 $O(1/k)$，第二、三行的线性收敛都要靠条件数好，第四行连「迭代点序列收敛」都不再保证。逐条证明见各主题页。

## 阅读路线

三页是一条直线，按顺序读最省力，跳读也不会有记号上的障碍：

1. 先读[迭代格式与步长](gradient-descent-stepsize.md)。它只回答「一步怎么走」：把方向与步长拆成两个独立的选择，用局部二次模型说明步长必须与曲率匹配，再给出三种可计算的线搜索准则（精确线搜索、Armijo 回溯、Wolfe 与 Goldstein）。
2. 再读[光滑与强凸假设下的收敛率](gradient-descent-convergence.md)。它回答「走 $k$ 步之后有多近」：用二次上界把每步的下降量算成梯度的函数，在凸情形得到 $O(1/k)$，在强凸情形得到 $Q$-线性收敛，速率全部由条件数决定。
3. 最后读[结构性条件与非凸收敛](gradient-descent-nonconvex.md)。它把强凸性换成 PŁ 条件与规则性条件（不要求 $f$ 凸），并把视野放到没有全局最优保证的非凸问题——那里唯一能保的只是轨迹中出现近似稳定点。

三页记号统一：$\boldsymbol{x}^k$ 是第 $k$ 个迭代点，$\boldsymbol{x}^*$ 是一个极小点，$f^*=f(\boldsymbol{x}^*)$，$\alpha_k$ 是步长，$\kappa$ 是条件数。若只想要结论，第 1 页的命题 4.1 保证回溯法必在有限步内停下，第 2 页的定理 3.1 与定理 4.1 给出全部的速率估计。

## 一个入口例题

梯度下降在非凸目标上会走到哪里？下面的小例子说明：极限点由初值决定，而「函数值单调下降」本身提供不了任何保证。

!!! example "例 1（非凸目标的初值依赖）"
    设 $f(x)=\frac14x^4-\frac12x^2$，取 $x^0=0.1$、步长 $\alpha=0.1$，按 $x^{k+1}=x^k-\alpha\nabla f(x^k)$ 迭代。问序列往哪个方向走、极限是什么；再把初值换成 $x^0=-0.1$ 比较。

??? note "解答"
    $\nabla f(x)=x^3-x=x(x^2-1)$。驻点是 $x=0,\pm1$：$f(0)=0$ 是极大值，$f(\pm1)=-\frac14$ 是两个等值的全局极小值，故 $0$ 是鞍点型的驻点、$\pm1$ 才是极小点。
    
    $x^0=0.1$ 时 $\nabla f(0.1)=0.001-0.1=-0.099$，故 $x^1=0.1+0.0099=0.1099$，$x^2\approx0.1208$。只要 $0<x^k<1$ 就有 $\nabla f(x^k)<0$，所以序列单调递增、一直朝 $1$ 爬。$x=1$ 处 $f''(1)=2$，$|1-\alpha f''(1)|=0.8<1$，故 $x^k\to1$。
    
    换成 $x^0=-0.1$ 则一切取反：$\nabla f(-0.1)=0.099>0$，$x^k$ 单调递减到 $-1$。两个初值只差一个符号，极限却是两个不同的极小点，而它们的函数值相等：非凸时梯度法只保证下降到稳定点，落在哪个稳定点由初值决定。这一现象与鞍点的处理见[结构性条件与非凸收敛](gradient-descent-nonconvex.md)第 5 节。

## 相关页面

- 栏目索引：[最优化](index.md)
- 前置：[凸函数](convex-functions.md)、[最优性条件](optimality.md)、[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)
- 后续：[梯度类方法与加速](gradient-accelerated.md)、[随机优化算法](sgd.md)、[方差缩减与前沿](variance-reduction.md)
- 对照：[非线性方程求根](../math/numerical-analysis/nonlinear-equations.md)、[古典迭代法](../math/numerical-linear-algebra/classical-iteration.md)、[牛顿法](newton.md)
- 应用：[最小二乘问题](../math/numerical-linear-algebra/least-squares.md)、[特征值问题的数值方法](../math/numerical-linear-algebra/eigenvalue.md)
