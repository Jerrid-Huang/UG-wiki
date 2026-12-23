# 增广拉格朗日函数法

二次罚函数法把约束违反度写进目标函数，却要求罚因子趋于无穷才得到可行解；罚因子一大，子问题的条件数也随之恶化。增广拉格朗日函数法（augmented Lagrangian method，ALM）在拉格朗日函数上加上同样的二次罚项，再用子问题的解更新乘子：罚因子取有限值，约束违反度仍然收敛到零。本页是这一组三页的入口，给出统一问题、记号、三页分工与核心结论对照。

!!! tip "前置与后续"
    前置：[最优性条件](optimality.md) 中的 KKT 条件与二阶充分条件，[对偶理论](duality.md) 中的对偶函数与 Slater 条件，[梯度类方法与加速](gradient-accelerated.md) 中的邻近算子。
    后续：[交替方向乘子法](admm.md) 把 ALM 与变量分裂结合成分块迭代，[对偶算法](dual-algorithms.md) 讨论对偶问题的近似点方法，[牛顿法](newton.md) 提供子问题的二阶解法。

## 1. 本组页面讨论的问题

本组三页都在同一类约束问题上工作：

$$\min_{x\in\mathbb{R}^n}\ f(x)\quad\text{s.t.}\quad c_i(x)=0,\ i\in E;\qquad c_i(x)\le0,\ i\in I,$$

其中 $E$ 与 $I$ 分别是等式约束与不等式约束的下标集，$f$ 与 $c_i$ 至少连续可微；等式约束的乘子记 $\lambda_i$（无符号限制），不等式约束的乘子记 $\mu_i\ge0$。

先看等式约束。**增广拉格朗日函数**（augmented Lagrangian function）在拉格朗日函数上再加二次罚项，其中 $\lambda$ 是乘子向量、$\sigma>0$ 是罚因子：

$$L_\sigma(x,\lambda)=f(x)+\sum_{i\in E}\lambda_i c_i(x)+\frac{\sigma}{2}\sum_{i\in E}c_i^2(x).$$

每一步做两件事：求子问题的近似极小点 $x^{k+1}\approx\arg\min_x L_{\sigma_k}(x,\lambda^k)$，再更新乘子（$i\in E$，上标 $k$ 标记外层迭代）：

$$\lambda_i^{k+1}=\lambda_i^k+\sigma_kc_i(x^{k+1}),\qquad i\in E.$$

不等式约束先用松弛变量（slack variable）$s_i\ge0$ 把 $c_i(x)\le0$ 写成 $c_i(x)+s_i=0$，消元后乘子更新变成

$$\mu_i^{k+1}=\max\{\mu_i^k+\sigma_k c_i(x^{k+1}),0\},\qquad i\in I.$$

把 $L_\sigma$ 的每个约束项配方：$\lambda_i c_i(x)+\frac{\sigma}{2}c_i^2(x)=\frac{\sigma}{2}\big(c_i(x)+\lambda_i/\sigma\big)^2-\frac{\lambda_i^2}{2\sigma}$。乘子把罚项中心从 $c_i=0$ 平移到 $c_i=-\lambda_i/\sigma$，更新式恰好把这个中心推回去；$\lambda\equiv0$ 时退回二次罚函数法，只更新乘子而不加罚项是拉格朗日对偶上升，ALM 介于两者之间：罚项保证子问题有极小点，乘子承担可行性的责任。

## 2. 记号

| 记号 | 含义 |
| :--- | :--- |
| $E,\ I$ | 等式约束与不等式约束的下标集 |
| $f,\ c_i$ | 目标函数与约束函数，至少连续可微 |
| $\lambda_i$ | 等式约束 $c_i(x)=0$ 的乘子，无符号限制 |
| $\mu_i$ | 不等式约束 $c_i(x)\le0$ 的乘子，$\mu_i\ge0$ |
| $s_i\ge0$ | 松弛变量，把 $c_i(x)\le0$ 写成 $c_i(x)+s_i=0$ |
| $\sigma>0$ | 罚因子，即增广拉格朗日函数的二次项系数 |
| $\rho$ | 罚因子的增长倍数，$\sigma_{k+1}=\rho\sigma_k$；实用取 $\rho\in[2,10]$ |
| $x^k$ | 第 $k$ 步子问题的近似极小点；上标 $k$ 标记外层迭代 |
| $x^\ast,\ \lambda^\ast$ | 原问题的最优解与其乘子 |
| $L_\sigma$ | 增广拉格朗日函数，见第 1 节 |
| $\mathcal{T}(z)$ | $\ell_1$ 范数的邻近算子（proximal operator），$\mathcal{T}(z)=\operatorname{sign}(z)\max\{\lvert z\rvert-1,0\}$ |

约定：$\lambda^k$ 是第 $k$ 步的乘子向量，$\lambda_i^k$ 是它的第 $i$ 个分量。三个子页都沿用这张表：消去 $s$ 后只剩 $\lambda$ 与 $\mu$，再把 $\mu$ 取零就退回二次罚函数。

## 3. 本页内容

| 页面 | 主要内容 |
| :--- | :--- |
| [二次罚函数与乘子更新](alm-penalty-multiplier.md) | 罚因子为何必须趋于无穷、增广拉格朗日函数的地位、乘子一致性条件、乘子精确时 $x^\ast$ 的严格局部极小性、罚因子的增长节奏 |
| [一般约束与收敛性](alm-general-constraints.md) | 松弛变量与消元、只含 $\max$ 的乘子更新、纯不等式问题的紧凑形式、可检查的不精确条件、Slater 条件下的收敛性 |
| [基追踪与对偶视角](alm-basis-pursuit-dual.md) | 基追踪问题与有限步终止、乘子的次梯度刻画、ALM 与对偶近似点算法的等价、盒投影与软阈值 |

下文按上表顺序称它们为子页一、子页二、子页三。三页排成一条线：子页一在等式约束下回答「乘子为什么能替代无限大的罚因子」，子页二把格式推广到一般约束并补上收敛性，子页三用基追踪问题与对偶近似点算法把前两页的结论用足。三页共用上表记号；各自的编号结论互不沿用，引用时要写全目标页。

假设强弱也不同：

- 子页一的乘子精确性结论需要 LICQ（$\{\nabla c_i(x^\ast)\}_{i\in E}$ 线性无关）与二阶充分条件。
- 子页二的收敛结论需要凸性、Slater 条件与子问题的不精确条件；原始序列的聚点结论还要求下水平集有界。
- 子页三中基追踪的有限步终止只需可行域非空，且从 $x^0=\lambda^0=0$ 出发。

## 4. 核心结论与代价速查

第一张表把三页的核心结论并排：

| 情形或方法 | 关键假设 | 速率或结论 | 罚因子与每步代价 |
| :--- | :--- | :--- | :--- |
| 二次罚函数 | 等式约束，$x^k\to x^\ast$，LICQ | 违反度 $c_i(x^k)=\lambda_i^\ast/\sigma_k+o(1/\sigma_k)$；当 $\lambda_i^\ast\ne0$ 时须 $\sigma_k\to\infty$ 才能满足约束 | 每步解一个子问题，条件数随 $\sigma$ 增大 |
| 等式约束 ALM（子页一） | LICQ、二阶充分条件、$\sigma$ 足够大 | 乘子精确时 $x^\ast$ 是 $L_\sigma(\cdot,\lambda^\ast)$ 的严格局部极小点；$x^{k+1}=x^\ast$ 时乘子满足一致性条件 | $\sigma$ 可固定；实用增长节奏 $\rho\in[2,10]$ |
| 一般约束 ALM（子页二） | 凸问题、Slater 条件、不精确条件、下水平集有界 | 乘子有界收敛到对偶最优解；原始序列的聚点为最优解 | $\sigma_k$ 有界单增；乘子通常线性收敛，定理不给速率 |
| 基追踪 ALM（子页三） | 可行域非空，$x^0=\lambda^0=0$ | 有限步后 $x^k$ 为最优解 | $\sigma$ 固定；每步解一个子问题 |

三种方法的定位也可以直接对照：

| 方法 | 目标函数 | 子问题 | 罚因子 |
| :--- | :--- | :--- | :--- |
| 二次罚函数法 | $f(x)+\frac{\sigma}{2}\sum_{i\in E}c_i^2(x)$ | 有极小点 | 必须 $\sigma\to\infty$ |
| 拉格朗日对偶上升 | $f(x)+\sum_{i\in E}\lambda_i c_i(x)$ | 可能无下界 | 无罚项 |
| ALM | $L_\sigma(x,\lambda)$ | 有极小点 | 有限 $\sigma$ 即可，可固定 |

读法：第一张表给出各页的前提与能拿到的结论，第二张表说明 ALM 的中间位置——罚项保子问题有极小点，乘子保违反度趋于零。逐条证明见各子页。

更细的结论与出处：

| 结论 | 内容 | 出处 |
| :--- | :--- | :--- |
| 二次罚函数的违反度 | $c_i(x^k)=\lambda_i^\ast/\sigma_k+o(1/\sigma_k)$ | [二次罚函数与乘子更新](alm-penalty-multiplier.md) 的命题 1.1 |
| 乘子一致性 | $x^{k+1}=x^\ast$ 时 $\lambda_i^\ast=\lambda_i^k+\sigma_kc_i(x^{k+1})$ | 同页命题 3.1 |
| 乘子精确时的局部极小 | $\sigma$ 足够大时 $x^\ast$ 是 $L_\sigma(\cdot,\lambda^\ast)$ 的严格局部极小点 | 同页定理 4.1 |
| 罚因子的增长节奏 | 增长太快加重子问题病态，太慢拖慢整体；实用取 $\rho\in[2,10]$ | 同页第 5 节 |
| 松弛变量的闭式极小 | $s_i=\max\{-\mu_i/\sigma-c_i(x),0\}$ | [一般约束与收敛性](alm-general-constraints.md) 的引理 2.1 |
| 消元后的乘子更新 | $\mu_i^{k+1}=\max\{\mu_i^k+\sigma_kc_i(x^{k+1}),0\}$ | 同页命题 2.1 |
| 可检查的不精确条件 | 强凸子问题用次梯度距离的判据代替不可验证的间隙 | 同页命题 4.1 |
| 一般约束的收敛性 | Slater 条件下乘子收敛到对偶最优，原始聚点为最优解 | 同页定理 5.1 |
| 基追踪有限步终止 | 从 $x^0=\lambda^0=0$ 出发，存在 $K$ 使 $k\ge K$ 的 $x^k$ 均为最优解 | [基追踪与对偶视角](alm-basis-pursuit-dual.md) 的定理 4.1 |
| 乘子的次梯度刻画 | 乘子落在 $\ell_1$ 范数在解处的次微分中，非零分量上取到符号 | 同页命题 3.1 |
| ALM 与对偶近似点算法等价 | 在恰当闭凸函数与线性映射的复合问题上，ALM 一步就是对偶问题的一步近似点迭代 | 同页定理 5.1 |
| 盒投影 | 对偶子问题关于 $s$ 的步是到无穷范数单位球的投影 | 同页第 6 节 |
| 软阈值 | 消元后的乘子更新写成 $\ell_1$ 范数邻近算子的调用 | 同页第 6 节 |

!!! note "注（罚因子不必趋于无穷）"
    二次罚函数法要靠 $\sigma\to\infty$ 把违反度压到零；ALM 把这责任交给乘子，$\sigma$ 只需足够大，子问题的误差由不精确条件控制（见子页二）。

## 5. 阅读路线

三页按顺序读最省力，跳读也不会有记号上的障碍：

1. 先读[二次罚函数与乘子更新](alm-penalty-multiplier.md)。它回答「乘子为什么能替代无限大的罚因子」：先看二次罚函数的困难，再看增广拉格朗日函数与乘子更新，最后是罚因子的增长节奏。
2. 再读[一般约束与收敛性](alm-general-constraints.md)。它把等式格式推广到不等式：松弛变量消元、$\max$ 型更新、紧凑形式、可检查的不精确条件，最后在 Slater 条件下给出收敛性。
3. 最后读[基追踪与对偶视角](alm-basis-pursuit-dual.md)。它给出基追踪问题的有限步终止，并把 ALM 的一步识别为对偶问题的一步近似点迭代。

跳读入口：

- 只想要结论：看第 4 节的三张表，再按表里的页面链接查证明。
- 只关心子问题：看[牛顿法](newton.md) 与[Krylov 子空间方法与共轭梯度法](../numerical-linear-algebra/krylov-cg.md)——三页都在意子问题解得准不准。
- 只关心对偶视角：直接读[基追踪与对偶视角](alm-basis-pursuit-dual.md) 第 5–6 节。
- 只关心基追踪：读[基追踪与对偶视角](alm-basis-pursuit-dual.md) 第 1–4 节。

## 6. 一个入口例题

!!! example "例 1（同一罚因子下乘子项的作用）"
    用 ALM 解 $\min -x$（约束 $x=1$），取 $\sigma=1$、$\lambda^0=0$。写出前两步，并说明二次罚函数法为什么停在不可行点。

??? note "解答"
    KKT 条件给出 $x^\ast=1$、$\lambda^\ast=1$。写 $L_1(x,\lambda)=-x+\lambda(x-1)+\frac12(x-1)^2$，梯度条件 $-1+\lambda+(x-1)=0$ 给出 $x=2-\lambda$。
    
    $\lambda^0=0$ 时 $x^1=2$、违反度 $c(x^1)=1$，于是 $\lambda^1=0+1\cdot1=1$；再解子问题得 $x^2=1$、违反度 $0$，此时 $\lambda^2=1$。若坚持 $\lambda\equiv0$（二次罚函数法），每步都解出 $x=2$，违反度停在 $\lambda^\ast/\sigma=1$，不随迭代下降。
    
    同一个 $\sigma=1$，把乘子换成最优值就让极小点从不可行变成可行：罚因子不必增大，缺的只是那个平移量。子问题与更新式正是[二次罚函数与乘子更新](alm-penalty-multiplier.md) 第 3 节的格式。

## 7. 术语速查

| 术语 | 英文 | 出处 |
| :--- | :--- | :--- |
| **增广拉格朗日函数** | augmented Lagrangian function | 本页第 1 节 |
| **增广拉格朗日函数法** | augmented Lagrangian method，ALM | 本页导语 |
| **二次罚函数** | quadratic penalty function | [二次罚函数与乘子更新](alm-penalty-multiplier.md) 定义 1.1 |
| **乘子法** | multiplier method | 同页第 2 节 |
| **松弛变量** | slack variable | [一般约束与收敛性](alm-general-constraints.md) 第 1 节 |
| **不精确条件** | inexact condition | 同页定义 4.1 |
| **基追踪** | basis pursuit | [基追踪与对偶视角](alm-basis-pursuit-dual.md) 定义 1.1 |
| **软阈值** | soft-thresholding | 同页第 6 节 |
| **近似点算法** | proximal point algorithm，PPA | 同页定理 5.1 |
| **对偶上升** | dual ascent | [二次罚函数与乘子更新](alm-penalty-multiplier.md) 第 2 节 |
| **邻近算子** | proximal operator | 本页第 2 节 |
| **LICQ** | linear independence constraint qualification | 本页第 3 节 |
| **次梯度** | subgradient | [基追踪与对偶视角](alm-basis-pursuit-dual.md) 命题 3.1 |

## 8. 小结

- ALM 在拉格朗日函数上加二次罚项，每步先求子问题再更新乘子；罚项保证子问题有极小点，乘子保证违反度趋于零。
- 二次罚函数的违反度按 $1/\sigma$ 衰减；在 LICQ 与二阶充分条件成立、$\sigma$ 足够大时，乘子精确的 $x^\ast$ 是严格局部极小点。
- 一般约束先用松弛变量化归，消元得到 $\max$ 型更新；可检查的不精确条件配合 Slater 条件给出收敛性。
- 基追踪问题固定罚因子即可有限步终止；从对偶看，ALM 的一步就是一步近似点迭代，因此可以对偶加速。
- 罚因子的作用是把违反度换算成代价；ALM 把可行性的任务交给乘子，子问题精度则用不精确条件控制。

## 9. 相关页面

- 子页：[二次罚函数与乘子更新](alm-penalty-multiplier.md)、[一般约束与收敛性](alm-general-constraints.md)、[基追踪与对偶视角](alm-basis-pursuit-dual.md)
- 前置：[最优性条件](optimality.md)、[对偶理论](duality.md)、[凸函数](convex-functions.md)
- 后续：[交替方向乘子法](admm.md)、[对偶算法](dual-algorithms.md)、[牛顿法](newton.md)
- 求解子问题与相关：[Krylov 子空间方法与共轭梯度法](../numerical-linear-algebra/krylov-cg.md)、[非线性方程求根](../numerical-analysis/nonlinear-equations.md)、[最小二乘问题](../numerical-linear-algebra/least-squares.md)、[梯度类方法与加速](gradient-accelerated.md)
- 栏目索引：[最优化](index.md)

