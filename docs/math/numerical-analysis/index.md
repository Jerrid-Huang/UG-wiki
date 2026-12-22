# 数值分析

本区共 10 个知识点页面，按认知顺序排列。

## 阅读顺序

按“误差分析 → 非线性方程求根 → 线性方程组直接解法 → 插值法 → 函数逼近 → 数值积分与数值微分 → 常微分方程数值解”推进；插值部分已拆成“概览 → Lagrange/Newton 形式 → 误差与节点选择 → 样条”四个页面，可按此顺序读，也可先跳过误差页直接看样条；插值部分与函数逼近互为参照，可先读插值。

[误差分析与计算机算术](error-arithmetic.md) → [非线性方程求根](nonlinear-equations.md) → [线性方程组直接解法](linear-systems-direct.md) → [插值法](interpolation.md)（概览）→ [多项式插值：Lagrange 与 Newton](interpolation-lagrange-newton.md) → [插值余项、Runge 现象与插值矩阵](interpolation-error-runge.md) → [Hermite 插值与三次样条](interpolation-hermite-spline.md) → [函数逼近与最小二乘拟合](approximation.md) → [数值积分与数值微分](numerical-integration.md) → [常微分方程数值解](ode.md)

## 本区页面

| 页面 | 主要内容 |
| :--- | :--- |
| [误差分析与计算机算术](error-arithmetic.md) | 绝对/相对误差与有效数字；浮点数与舍入；误差传播；算法稳定性与问题病态；计算机算术（规格化、上溢下溢、NaN） |
| [非线性方程求根](nonlinear-equations.md) | 二分法；不动点迭代与收敛阶；Newton 法及其变形；割线法与 Müller 法；多项式求根与 Bairstow 法；非线性方程组 |
| [线性方程组直接解法](linear-systems-direct.md) | Gauss 消去与主元策略；LU 与 Cholesky；三对角追赶法；舍入误差与迭代改进；稀疏存储 |
| [插值法](interpolation.md) | 插值问题总览：统一记号与四条主线、常见误区、三点插值例题、三页分页导读 |
| [多项式插值：Lagrange 与 Newton](interpolation-lagrange-newton.md) | 插值多项式的存在唯一性；Lagrange 基函数；差商与 Newton 公式；Neville 算法；差商与高阶导数 |
| [插值余项、Runge 现象与插值矩阵](interpolation-error-runge.md) | 插值余项；Runge 现象与节点选择；Chebyshev 节点与 Lebesgue 常数；Vandermonde 行列式与插值矩阵病态；多元插值 |
| [Hermite 插值与三次样条](interpolation-hermite-spline.md) | Hermite 插值及其余项；三次样条与自然/夹持边界；自由度计数；弯矩方程与三对角方程组；样条精度 |
| [函数逼近与最小二乘拟合](approximation.md) | 最佳一致逼近与 Chebyshev 多项式；正交多项式与 Legendre；最小二乘拟合；离散/连续情形；有理逼近 |
| [数值积分与数值微分](numerical-integration.md) | Newton–Cotes 公式；复合求积与误差；Romberg 积分；Gauss 求积；自适应求积；数值微分与 Richardson 外推 |
| [常微分方程数值解](ode.md) | Euler 与 Taylor 方法；Runge–Kutta 方法；线性多步法（Adams）；收敛性与稳定性；刚性方程；边值问题打靶法 |
