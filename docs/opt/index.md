# 最优化

本区收录 16 个知识点页面，取自中国科学技术大学《优化理论基础》课程讲义（陈景润，11 讲、590 页）：从凸集与凸函数出发，经最优性条件与对偶理论，讲到梯度法、牛顿法、增广拉格朗日、ADMM 与随机优化。

## 阅读顺序

**基础与理论**：[机器学习与最优化](intro.md) → [凸集](convex-sets.md) → [凸函数](convex-functions.md) → [最优性条件](optimality.md) → [对偶理论](duality.md)

**一阶方法**：[梯度下降法](gradient-descent.md) → [梯度类方法与加速](gradient-accelerated.md)

**二阶与分解方法**：[牛顿法](newton.md) → [对偶算法](dual-algorithms.md) → [增广拉格朗日函数法](alm.md) → [交替方向乘子法](admm.md)

**大规模与随机方法**：[随机优化算法](sgd.md) → [方差缩减与前沿](variance-reduction.md)

前五页是理论主干：不知道什么是凸、不知道 KKT 条件，后面所有算法的收敛性都无从谈起。中间四页是确定性算法，最后两页面向机器学习的大规模场景。

## 本区页面

| 页面 | 主要内容 |
| :--- | :--- |
| [机器学习与最优化](intro.md) | 优化问题的标准形式与分类、机器学习中的典型优化问题、算法评价指标与课程地图 |
| [凸集](convex-sets.md) | 范数复习、凸集定义、重要凸集、保凸运算、广义不等式与对偶锥、分离超平面定理 |
| [凸函数](convex-functions.md) | 凸函数定义与一阶/二阶判别、保凸运算、Jensen 不等式、拟凸与对数凸 |
| [最优性条件](optimality.md) | 解的存在性、无约束一阶与二阶条件、约束问题的 KKT 条件、凸问题的最优性 |
| [对偶理论](duality.md) | Lagrange 对偶函数、弱对偶、Slater 条件与强对偶、鞍点刻画、敏感性分析 |
| [梯度下降法](gradient-descent.md) | 梯度下降与步长、线搜索（Armijo/Wolfe）、光滑强凸收敛、PL 条件、非凸收敛 |
| [梯度类方法与加速](gradient-accelerated.md) | 次梯度法、投影梯度、邻近算子与近似点梯度、重球法、Nesterov 加速 |
| [牛顿法](newton.md) | 经典牛顿法与局部二次收敛、阻尼牛顿、拟牛顿（BFGS/L-BFGS）、与梯度法的对比 |
| [对偶算法](dual-algorithms.md) | 对偶近似点梯度法、原始–对偶混合梯度算法、收敛性与应用 |
| [增广拉格朗日函数法](alm.md) | 增广拉格朗日函数、等式与不等式约束的 ALM、与罚函数的关系、收敛性 |
| [交替方向乘子法](admm.md) | ADMM 的推导与迭代格式、常见变形与技巧、收敛性、Douglas–Rachford 分裂 |
| [随机优化算法](sgd.md) | SGD 格式与无放回采样、动量、强凸与凸问题的收敛、自适应步长、学习率与批大小 |
| [方差缩减与前沿](variance-reduction.md) | SAG/SAGA、SVRG、非凸降方差方法、优化器与泛化、自动优化器搜索 |
| [凸优化建模](boyd-modeling.md) | Boyd：LP/QP/SOCP/SDP 的建模范式与技巧 |
| [内点法](boyd-interior-point.md) | Boyd：障碍函数、中心路径、原始–对偶内点法 |
| [几何规划与凸松弛](boyd-gp-relaxation.md) | Boyd：几何规划的对数变换、凸松弛与拉格朗日松弛 |
