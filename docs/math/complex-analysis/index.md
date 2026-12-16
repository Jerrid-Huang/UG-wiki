# 复变函数

本目录用 8 个页面系统整理复变函数：从复数与平面点集出发，经过全纯函数、Cauchy 积分理论、Taylor 与 Laurent 展开、残数理论、全纯开拓与共形映射，最后介绍调和函数、次调和函数与多复变的基础。8 个页面按单复变（Cauchy 的积分理论、Weierstrass 的级数理论、Riemann 的几何理论）到多复变的线索排列，彼此交叉引用。

## 本目录页面

| 页面 | 主要内容 |
| :--- | :--- |
| [复数与复变函数](complex-numbers.md) | 复数域与模的不等式；复平面、辐角与开方；扩充复平面与 Riemann 球面；复数列极限与平面点集；曲线、域与 Jordan 曲线定理；复变函数的极限与连续 |
| [全纯函数与 Cauchy–Riemann 方程](holomorphic.md) | 复导数与全纯函数；Cauchy–Riemann 方程、极坐标形式与调和函数；导数的几何意义与保角性；指数、对数、幂、三角与双曲函数；分式线性变换、保圆性与交比 |
| [全纯函数的积分表示](cauchy-integral.md) | 复积分与长大不等式；Cauchy–Goursat 定理、多连通区域与同伦形式；原函数存在定理；Cauchy 积分公式与任意阶导数公式；Cauchy 不等式、Liouville 定理、代数学基本定理、Morera 定理；复 Green 公式与一维 $\bar\partial$ 问题 |
| [Taylor 展开、辐角原理与最大模](taylor.md) | 内闭一致收敛与 Weierstrass 定理；幂级数的 Cauchy–Hadamard 公式与 Abel 定理；Taylor 展开、零点阶与唯一性定理；辐角原理、Rouché 定理与代数学基本定理；最大模原理、Schwarz 引理与 Schwarz–Pick 不等式 |
| [Laurent 展开与残数定理](laurent-residue.md) | 圆环域上的 Laurent 展开；可去奇点、极点与本性奇点（Weierstrass–Casorati、Picard）；整函数与亚纯函数；残数、残数定理与残数总和定理；用残数与围道计算定积分、Jordan 引理 |
| [全纯开拓与整函数构造](continuation.md) | 一般域上的 Mittag–Leffler 定理、Weierstrass 因子分解定理与插值定理；Blaschke 乘积；全纯开拓与 Schwarz 对称原理；幂级数的全纯开拓、自然边界；多值函数与单值性定理 |
| [共形映射与 Riemann 映射定理](conformal.md) | 双全纯映射与全纯等价；正规族、Arzelà–Ascoli 与 Montel 定理；Riemann 映射定理及唯一性；Carathéodory 边界对应定理；Schwarz–Christoffel 公式 |
| [调和函数与多复变](harmonic.md) | 调和函数的平均值公式与极值原理；圆盘与上半平面的 Dirichlet 问题、Poisson 积分；次调和函数；多复变全纯函数、多圆柱上的 Cauchy 公式、Reinhardt 域展开与 Hartogs 现象；Cartan 定理、球的全纯自同构与 Poincaré 定理 |

## 阅读顺序

主线按“基础—积分—级数—奇点与残数—构造与开拓—几何—边值与多复变”推进：

[复数与复变函数](complex-numbers.md) → [全纯函数与 Cauchy–Riemann 方程](holomorphic.md) → [全纯函数的积分表示](cauchy-integral.md) → [Taylor 展开、辐角原理与最大模](taylor.md) → [Laurent 展开与残数定理](laurent-residue.md) → [全纯开拓与整函数构造](continuation.md) → [共形映射与 Riemann 映射定理](conformal.md) → [调和函数与多复变](harmonic.md)

若只关心几何理论，可在读完 Taylor 展开后直接跳到[共形映射与 Riemann 映射定理](conformal.md)；若只关心边值问题，可把[调和函数与多复变](harmonic.md)与[全纯函数的积分表示](cauchy-integral.md)对照阅读。[Laurent 展开与残数定理](laurent-residue.md)与[全纯开拓与整函数构造](continuation.md)合起来构成级数理论的两半：前者讨论给定函数的局部展开与积分，后者讨论如何构造具有指定零点、极点的函数。

本站另有一组面向数学物理方法的复变函数页面，与这里偏纯数学的推导互为补充：[复数与平面点集](../math-physics/complex.md)、[解析函数](../math-physics/analytic.md)、[复积分与 Cauchy 定理](../math-physics/integration.md)、[解析函数的级数表示](../math-physics/series.md)、[留数及其应用](../math-physics/residue.md)、[保形变换](../math-physics/conformal.md)、[拉普拉斯变换](../math-physics/laplace-transform.md)。

## 相关页面

- [数学模块总览](../index.md)
- [数学物理方法](../math-physics/index.md)：应用取向的复变函数与数学物理方程页面
- [实分析](../real-analysis/index.md)：测度、收敛与积分理论，可与 Cauchy 积分理论对照
- [泛函分析](../functional-analysis/index.md)：Hilbert 空间与算子理论，是进一步学习解析函数空间与算子理论的入口
