# 微积分

本区 11 个页面从一元微积分出发，覆盖一整套高维与几何造型工具：空间中的向量与曲面、多元函数的微分、重积分与三大场论公式、微分形式与向量场、无穷级数与傅里叶展开，以及自由曲线曲面的 Bernstein–Bézier 工具。它们把「一维的直觉」推广到高维，并补上几何造型的多项式方法。

| 页面 | 主要内容 |
| :--- | :--- |
| [一元函数微分学](single-variable-differential.md) | 概览：从极限到 Taylor 的三条线索与三页的阅读顺序 |
| [极限与连续](single-variable-differential-limits.md) | ε-δ 定义与四则运算、夹逼准则、两个重要极限、等价无穷小替换、连续与间断点分类、闭区间上的整体性质 |
| [导数与中值定理](single-variable-differential-derivative.md) | 导数与微分、链式法则、高阶导数、Fermat–Rolle–Lagrange–Cauchy 四个定理、洛必达法则 |
| [Taylor 展开与极值](single-variable-differential-taylor.md) | Taylor 公式与两种余项、常用展开、单调性与极值判别、凹凸与拐点 |
| [一元函数积分学](single-variable-integral.md) | 不定积分、换元与分部、Riemann 和、Newton–Leibniz、反常积分、应用 |
| [空间解析几何与向量代数](space-analytic-geometry.md) | 向量运算、数量积/向量积/混合积、平面与直线、二次曲面、坐标变换 |
| [多元函数微分学](multivariable-differential.md) | 偏导与全微分、方向导数与梯度、隐函数、Taylor 展开、Lagrange 乘子、最小二乘 |
| [重积分与场论公式](multiple-integrals.md) | 二重/三重积分、换元与 Jacobi 因子、曲线与曲面积分、Green/Gauss/Stokes、散度与旋度 |
| [向量场与微分形式](vector-fields-forms.md) | 微分形式与楔积、外微分与广义 Stokes 公式、梯度/散度/旋度、有势场与向量势、Poincaré 引理、Maxwell 方程组与等周问题 |
| [无穷级数与傅里叶展开](series.md) | 正项级数判别、绝对与条件收敛、幂级数与 Taylor 级数、Fourier 级数与 Parseval 等式 |
| [Bernstein 多项式与 Bézier 曲线](bernstein-bezier.md) | Lagrange/Hermite 插值与样条、Bernstein 基与 Weierstrass 逼近、Bézier 曲线、曲面与三角曲面、Coons 曲面 |

## 阅读顺序

一元部分：先读 [一元函数微分学](single-variable-differential.md) 这张地图，再按 [极限与连续](single-variable-differential-limits.md) → [导数与中值定理](single-variable-differential-derivative.md) → [Taylor 展开与极值](single-variable-differential-taylor.md) 的顺序读——前一页的结论是后一页的已知条件——最后读 [一元函数积分学](single-variable-integral.md)。

多元与场论：按 [空间解析几何与向量代数](space-analytic-geometry.md) → [多元函数微分学](multivariable-differential.md) → [重积分与场论公式](multiple-integrals.md) 的顺序读，场论线可继续读 [向量场与微分形式](vector-fields-forms.md)；级数线读 [无穷级数与傅里叶展开](series.md)；逼近与几何造型线读 [Bernstein 多项式与 Bézier 曲线](bernstein-bezier.md)。

场论公式是这一组的顶点：Green、Gauss、Stokes 三个公式把「区域内的积分」换成「边界上的积分」，也是 Maxwell 方程组的数学外壳；级数则是把函数拆成幂或三角函数的工具，直接通向[数学物理方法](../math-physics/index.md)的分离变量与[数值分析](../numerical-analysis/index.md)的逼近。
