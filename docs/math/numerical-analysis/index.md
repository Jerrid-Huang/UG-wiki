# 数值分析

本区共 7 个知识点页面，内容取自相关教材并经统一改写与重组，按认知顺序排列。

## 阅读顺序

按“误差 → 单变量求根 → 线性方程组 → 插值逼近 → 积分微分 → 微分方程”推进；插值与逼近两页互为参照，可先读插值。

[误差分析与计算机算术](error-arithmetic.md) → [非线性方程求根](nonlinear-equations.md) → [线性方程组直接解法](linear-systems-direct.md) → [插值法](interpolation.md) → [函数逼近与最小二乘拟合](approximation.md) → [数值积分与数值微分](numerical-integration.md) → [常微分方程数值解](ode.md)

## 本区页面

| 页面 | 主要内容 |
| :--- | :--- |
| [误差分析与计算机算术](error-arithmetic.md) | 绝对/相对误差与有效数字；浮点数与舍入；误差传播；算法稳定性与问题病态；计算机算术（规格化、上溢下溢、NaN） |
| [非线性方程求根](nonlinear-equations.md) | 二分法；不动点迭代与收敛阶；Newton 法及其变形；割线法与 Müller 法；多项式求根与 Bairstow 法；非线性方程组 |
| [线性方程组直接解法](linear-systems-direct.md) | Gauss 消去与主元策略；LU 与 Cholesky；三对角追赶法；舍入误差与迭代改进；稀疏存储 |
| [插值法](interpolation.md) | Lagrange 与 Newton 插值；Neville 算法；插值误差与 Runge 现象；Hermite 插值；三次样条；插值矩阵 |
| [函数逼近与最小二乘拟合](approximation.md) | 最佳一致逼近与 Chebyshev 多项式；正交多项式与 Legendre；最小二乘拟合；离散/连续情形；有理逼近 |
| [数值积分与数值微分](numerical-integration.md) | Newton–Cotes 公式；复合求积与误差；Romberg 积分；Gauss 求积；自适应求积；数值微分与 Richardson 外推 |
| [常微分方程数值解](ode.md) | Euler 与 Taylor 方法；Runge–Kutta 方法；线性多步法（Adams）；收敛性与稳定性；刚性方程；边值问题打靶法 |

## 教材来源

数值分析.pdf（646 页，扫描版；结构见 _src/num-analysis/front_ocr.txt，Kincaid–Cheney 体系）
