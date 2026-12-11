# 梯度类方法与加速

目标函数不可微（如 $\ell_1$ 范数、核范数）或带约束时，梯度下降不再适用，而基追踪、矩阵补全、LASSO 这类问题恰好都属于这种情况。本页是这一族方法的入口：先说明三条主线各自解决什么、彼此怎样衔接，再给出每页的阅读入口。

!!! tip "前置与后续"
    前置：[梯度下降法](gradient-descent.md)（步长与线搜索、光滑强凸下的线性收敛）、[凸函数](convex-functions.md) 的一阶条件与 $L$-光滑、$\mu$-强凸的定义、[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md) 的内积与 2 范数。后续：按下面表格的顺序读三张主题页，读完回到[最优化栏目索引](index.md) 看全区的安排；把非线性方程组改写为范数极小化见[非线性方程求根](../math/numerical-analysis/nonlinear-equations.md)。

## 本页内容

| 页面 | 解决什么问题 | 关键结论 |
| :--- | :--- | :--- |
| [次梯度法与投影梯度法](gradient-accelerated-subgradient.md) | 目标不可微；最优解受闭凸约束 $C$ | $\boldsymbol{0}\in\partial f(\boldsymbol{x}^*)$ 取代“梯度为零”；次梯度法 $O(1/\sqrt{k})$，投影只要求 $C$ 的投影好算 |
| [邻近算子与近似点梯度法](gradient-accelerated-proximal.md) | 复合问题 $\psi=f+h$，$h$ 非光滑但邻近算子好算（LASSO、矩阵补全） | 软阈值把分量置零；固定步长 $O(1/k)$ |
| [重球法与 Nesterov 加速](gradient-accelerated-momentum.md) | 光滑问题还想更快 | 重球法每步因子 $(\sqrt\kappa-1)/(\sqrt\kappa+1)$；Nesterov 加速 $O(1/k^2)$ 且已达最优阶 |

三张页的速率层层递进：$O(1/\sqrt{k})$（只用到次梯度）→ $O(1/k)$（多算一次 $h$ 的邻近算子）→ $O(1/k^2)$（多存一步历史信息）。每提高一阶，都要多付一点结构上的代价。

记号统一如下：$\boldsymbol{x}^k$ 记第 $k$ 步迭代点、$f^*$ 记最优值、$\kappa=L/\mu$ 记条件数、$\boldsymbol{e}^k=\boldsymbol{x}^k-\boldsymbol{x}^*$ 记误差；$\bar{\boldsymbol{x}}^N$ 专指前 $N$ 个迭代点中函数值最小的那个。

## 三类方法的一览

| 方法 | 每步要做的事 | 需要的前提 | 收敛率 |
| :--- | :--- | :--- | :--- |
| 次梯度法 | 取任一次梯度 $\boldsymbol{g}_k\in\partial f(\boldsymbol{x}^k)$ 做一步减法 | $f$ 凸、次梯度有界 | $O(1/\sqrt{k})$ |
| 投影梯度法 | 一次梯度步 + 一次投影 | $f$ 光滑、$C$ 闭凸且投影好算 | 强凸光滑 $(1-\mu/L)^k$；一般凸 $O(1/k)$ |
| 近似点梯度法（ISTA） | 一次梯度步 + 一次邻近算子 | $f$ 光滑、$h$ 闭凸且 prox 好算 | $O(1/k)$ |
| 重球法 | 一次梯度步 + 一次外推（动量） | 二次且预先知道 $L,\mu$ | 每步因子 $(\sqrt\kappa-1)/(\sqrt\kappa+1)$ |
| Nesterov 加速 / FISTA | 一次梯度步（复合时再加一次 prox） | $f$ 凸且 $L$-光滑 | $O(1/k^2)$，一阶方法的最优阶 |

注意“每步成本”与“迭代次数”是两笔账：次梯度法每步最便宜，但次数按 $1/\epsilon^2$ 增长；ISTA 每步多一次 prox，次数降到 $1/\epsilon$；加速法每步只多一次外推，次数再降一阶到 $1/\sqrt\epsilon$。

选哪一条只看两件事：目标里的非光滑部分能不能一次解到最优——能就用邻近算子与 ISTA，不能才退回次梯度；以及要不要动量带来的加速——要就在光滑或复合迭代上加外推，代价是步长必须对 $L$ 有估计。

## 例题

!!! example "例（一次软阈值）"
    取 $\boldsymbol{x}=(2,-1,0.5)^T$、$t=0.3$，求 $\operatorname{prox}_{t\|\cdot\|_1}(\boldsymbol{x})$；再求 $t=1.5$ 时的结果。

??? note "解答"
    软阈值把每个分量向零收缩 $t$。$t=0.3$ 时三个分量成为 $2-0.3=1.7$、$-(1-0.3)=-0.7$、$0.5-0.3=0.2$，故 $\operatorname{prox}_{0.3\|\cdot\|_1}(\boldsymbol{x})=(1.7,-0.7,0.2)^T$，没有分量被置零（三个绝对值都大于 $0.3$）。

    $t=1.5$ 时第二、第三个分量的绝对值都不超过 $1.5$，两者被精确置零，结果为 $(0.5,0,0)^T$：稀疏解就是这样产生的。逐分量的闭式公式与推导见[邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 的定理 3.1。

## 术语速查

| 术语 | 一句话 |
| :--- | :--- |
| 次梯度 / 次微分 | 让一阶近似仍是全局下界的那些“斜率”，全体构成集合 $\partial f(\boldsymbol{x})$ |
| 投影 $\operatorname{Proj}_C$ | 到闭凸集 $C$ 的最近点，$1$-Lipschitz，投影梯度法每步调用一次 |
| 邻近算子 | 把“$h$ 小”与“离 $\boldsymbol{x}$ 近”折中的一次子问题求解，见[邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 的定义 1.1 |
| 软阈值 | $\ell_1$ 范数的邻近算子的逐分量形式，LASSO 稀疏性的来源 |
| 动量 / 重球法 | 在上一步的位移上加惯性，平滑锯齿状的路径 |
| FISTA | ISTA 的加速版，把 $O(1/k)$ 提到 $O(1/k^2)$ |

## 相关页面

- 承接：[梯度下降法](gradient-descent.md)
- 栏目索引：[最优化](index.md)
- 先修：[凸函数](convex-functions.md)、[凸集](convex-sets.md)（分离超平面定理与法锥）
- 相邻主题：[牛顿法](newton.md)（二阶信息）、[对偶算法](dual-algorithms.md)（分裂方法）
- 延伸：[增广拉格朗日函数法](alm.md)、[交替方向乘子法](admm.md)（约束问题的分裂解法）
- 应用：[最小二乘问题](../math/numerical-linear-algebra/least-squares.md)、[奇异值分解与低秩逼近](../math/numerical-linear-algebra/svd.md)（核范数与矩阵补全的正则项）
- 相关：[常微分方程数值解](../math/numerical-analysis/ode.md)（连续极限的数值验证）
