# 增广拉格朗日函数法

二次罚函数法把约束违反度写进目标函数，却要求罚因子趋于无穷才得到可行解；而罚因子一大，子问题就变得病态。增广拉格朗日函数法（augmented Lagrangian method，ALM）在拉格朗日函数上加上同样的二次罚项，再用子问题的解更新乘子：罚因子取有限值，约束违反度仍然收敛到零。本页是这一组三页的入口，给出统一记号、核心循环与一张内容表。

!!! tip "前置与后续"
    前置：[最优性条件](./optimality.md) 中的 KKT 条件与二阶充分条件、[对偶理论](./duality.md) 中的对偶函数与 Slater 条件、[梯度类方法与加速](./gradient-accelerated.md) 中的邻近算子。后续：[交替方向乘子法](./admm.md) 把 ALM 与变量分裂结合成分块迭代，[对偶算法](./dual-algorithms.md) 讨论对偶问题的近似点方法，[牛顿法](./newton.md) 提供子问题的二阶解法。

## 1. 本组页面讨论的问题

$$\min_{x\in\mathbb{R}^n}\ f(x)\quad\text{s.t.}\quad c_i(x)=0,\ i\in E;\qquad c_i(x)\le0,\ i\in I,$$

其中 $E$ 与 $I$ 分别是等式约束与不等式约束的下标集，$f$ 与 $c_i$ 至少连续可微。**增广拉格朗日函数**在拉格朗日函数上再加二次罚项（这里写等式约束的情形）：

$$L_\sigma(x,\lambda)=f(x)+\sum_{i\in E}\lambda_ic_i(x)+\frac{\sigma}{2}\sum_{i\in E}c_i^2(x).$$

每一步做两件事：求子问题的（近似）极小点 $x^{k+1}\approx\arg\min_x L_{\sigma_k}(x,\lambda^k)$，再用违反度更新乘子 $\lambda^{k+1}=\lambda^k+\sigma_kc(x^{k+1})$。罚项让 $L_\sigma$ 光滑、子问题有极小点，乘子把违反度压到零；分工明确，所以 $\sigma$ 不必趋于无穷。

## 2. 乘子项在做什么

把每个约束项配方：$\lambda_ic_i(x)+\frac{\sigma}{2}c_i^2(x)=\frac{\sigma}{2}\big(c_i(x)+\frac{\lambda_i}{\sigma}\big)^2-\frac{\lambda_i^2}{2\sigma}$。罚项的中心从 $c_i=0$ 平移到 $c_i=-\lambda_i/\sigma$，而更新式 $\lambda^{k+1}=\lambda^k+\sigma_kc(x^{k+1})$ 恰好把这个中心往回推。于是只要 $\lambda^k$ 接近最优乘子，有限的罚因子就能把极小点按在可行域上；这也是为什么 ALM 不必像二次罚函数法那样把 $\sigma$ 推向无穷。

三种方法因此排成一条线：取 $\lambda\equiv0$ 就是二次罚函数法；只更新 $\lambda$ 而不加罚项（$\sigma\to0$）是拉格朗日对偶上升，它的子问题可能没有下界；ALM 介于两者之间，罚项保证子问题有极小点，乘子保证违反度不必靠大罚因子来压。

把 $\sigma$ 一味取大是二次罚函数法的做法，代价是 $\nabla^2P_E$ 里的 $\sigma\sum_{i\in E}\nabla c_i\nabla c_i^\top$ 让子问题的条件数与 $\sigma$ 同阶恶化；ALM 把这份代价换成了乘子的一次更新。

## 3. 记号

| 记号 | 含义 |
| :--- | :--- |
| $E,\ I$ | 等式约束与不等式约束的下标集 |
| $\lambda_i$ | 等式约束 $c_i(x)=0$ 的乘子 |
| $\mu_i$ | 不等式约束 $c_i(x)\le0$ 的乘子，且 $\mu_i\ge0$ |
| $s_i\ge0$ | 把 $c_i(x)\le0$ 写成 $c_i(x)+s_i=0$ 时引入的松弛变量 |
| $\sigma>0$ | 罚因子，即增广拉格朗日函数二次项的系数 |
| $\mathcal{T}(z)$ | $\ell_1$ 范数的邻近算子，软阈值 |

约定：上标 $k$ 标记外层迭代，$x^{k+1}$ 是第 $k$ 步子问题的近似极小点，$x^\ast$ 与 $\lambda^\ast$ 是原问题的最优解与乘子。

三页都沿用这张表；把 $s$ 消掉之后只剩 $\lambda$ 与 $\mu$，把 $\mu$ 也取零就退回二次罚函数。

## 4. 本页内容

| 页面 | 主要内容 |
| :--- | :--- |
| [二次罚函数与乘子更新](alm-penalty-multiplier.md) | 罚因子为何必须趋于无穷、增广拉格朗日函数与罚函数/乘子法的关系、乘子一致性条件、乘子精确时 $x^\ast$ 的严格局部极小性、$\sigma$ 的增长节奏 |
| [一般约束与收敛性](alm-general-constraints.md) | 松弛变量与消元、只含 $\max$ 的乘子更新、纯不等式问题的紧凑形式、可检查的不精确条件、Slater 条件下的收敛性 |
| [基追踪与对偶视角](alm-basis-pursuit-dual.md) | 基追踪问题与其有限步终止、乘子的次梯度刻画、ALM 与对偶近似点算法的等价、盒投影与软阈值 |

建议顺序：第一篇回答「乘子为什么能替代无限大的罚因子」，第二篇把等式约束推广到一般约束并补上收敛性，第三篇用基追踪与对偶近似点算法把前两篇的结论用足。每页都有 1–2 个例题与 2–3 道习题，习题答案折叠在页末；子问题通常交给[牛顿法](./newton.md) 或共轭梯度法，所以本组页面反复讨论「子问题解得准不准」。

## 5. 一个短例题

!!! example "例 1.1（同一罚因子下乘子项的作用）"
    考虑 $\min -x$ s.t. $x\le1$，取 $\sigma=1$，比较 $\mu=0$（二次罚函数）与 $\mu=1$（乘子接近最优）时 $L_1(\cdot,\mu)$ 的极小点。

??? note "解答"
    KKT 条件给出 $x^\ast=1$、$\mu^\ast=1$。写 $L_1(x,\mu)=-x+\mu(x-1)+\frac12(x-1)^2$，梯度条件 $-1+\mu+(x-1)=0$ 给出 $x=2-\mu$。

    $\mu=0$ 时 $x=2$、违反度 $c=1$；$\mu=1$ 时 $x=1$、违反度 $c=0$。同一个 $\sigma=1$，把乘子换成最优值就让极小点从不可行变成可行：罚因子不必增大，缺的只是那个平移量。

## 6. 相关页面

- 子页：[二次罚函数与乘子更新](alm-penalty-multiplier.md)、[一般约束与收敛性](alm-general-constraints.md)、[基追踪与对偶视角](alm-basis-pursuit-dual.md)
- 先修：[最优性条件](./optimality.md)、[对偶理论](./duality.md)、[凸函数](convex-functions.md)
- 后续：[交替方向乘子法](./admm.md)、[对偶算法](./dual-algorithms.md)、[牛顿法](./newton.md)
- 求解子问题：[Krylov 子空间方法与共轭梯度法](../math/numerical-linear-algebra/krylov-cg.md)、[非线性方程求根](../math/numerical-analysis/nonlinear-equations.md)
- 相关：[最小二乘问题](../math/numerical-linear-algebra/least-squares.md)、[梯度类方法与加速](./gradient-accelerated.md)
