# 数学

本模块收录 5 个领域、18 个方向、234 个知识点页面：从分析、代数与离散基础，到概率统计、计算数学与运筹，再到数学物理与机器学习交叉。它们共享集合与映射、线性代数、极限与连续这套语言，只是关注的对象不同。

## 分析与方程（71）

| 方向 | 页面数 | 主要内容 |
| :--- | ---: | :--- |
| [数学分析](analysis/index.md) | 16 | 实数与极限、连续与收敛、导数与微分、积分与级数、Fourier 分析、含参量积分、迭代与混沌、度量空间、多元微分 |
| [微积分](calculus/index.md) | 11 | 一元微积分、空间解析几何、多元函数微分、重积分与场论公式、无穷级数与 Fourier 展开、微分形式、Bézier 曲线 |
| [实分析](real-analysis/index.md) | 14 | 实数与序列、连续与导数、积分、函数列与度量空间、拓扑与测度、L^p 与 Fourier |
| [复变函数](complex-analysis/index.md) | 17 | 复数与全纯函数、Cauchy 积分、Taylor 展开、Laurent 与残数、全纯开拓、共形映射、调和函数、整函数增长、Gamma 与 Zeta、素数定理、椭圆函数、多复变 |
| [常微分方程](ode/index.md) | 7 | 一阶方程、高阶线性方程、线性方程组、存在唯一性、稳定性与相平面、边值问题、Fourier 级数与偏微分方程 |
| [泛函分析](functional-analysis/index.md) | 6 | 度量空间与完备化、范数与 Banach 空间、Hilbert 空间、三大定理、弱收敛与自反、紧算子与谱 |

数学分析、微积分、实分析同属分析基础，分别偏重理论主线、计算与应用主线、测度与 Lebesgue 积分主线；初学择一读完，横向对读使用各页的「相关页面」。

## 代数与离散（38）

| 方向 | 页面数 | 主要内容 |
| :--- | ---: | :--- |
| [线性代数](linear-algebra/index.md) | 19 | 向量空间与线性映射、特征值与 Jordan 标准形、内积与行列式、二次型与双线性型、模与张量积 |
| [数理逻辑](logic/index.md) | 6 | 集合与可数集、命题演算、谓词演算、形式算术与递归函数、不完备性定理 |
| [形式逻辑](logic-formal/index.md) | 2 | 真值函数逻辑、一阶逻辑与自然演绎 |
| [图论](graph/index.md) | 11 | 图的基本概念、树、连通性、平面图、匹配、Euler/Hamilton、着色、有向图、图矩阵、无标度图；图算法见[计算机·算法](../cs/algo/index.md) |

## 概率与统计（24）

| 方向 | 页面数 | 主要内容 |
| :--- | ---: | :--- |
| [概率与随机过程](probability/index.md) | 13 | 概率空间、随机变量、矩与极限定理、Poisson 过程、Markov 链、生灭过程、平稳过程、Brown 运动、鞅 |
| [数理统计](statistics/index.md) | 11 | 点估计与 MLE、充分性与 CRLB、假设检验、区间估计、渐近理论、统计推断 |

## 计算数学与运筹（84）

| 方向 | 页面数 | 主要内容 |
| :--- | ---: | :--- |
| [数值分析](numerical-analysis/index.md) | 10 | 浮点误差与条件数、非线性方程求根、线性方程组直接法、插值、函数逼近、数值积分、ODE 数值解 |
| [数值线性代数](numerical-linear-algebra/index.md) | 8 | 向量与矩阵范数、LU 与灵敏度、QR、最小二乘、古典迭代、Krylov 与 CG、特征值、SVD |
| [最优化](opt/index.md) | 49 | 凸集与凸函数、最优性条件与对偶、梯度法与牛顿法、对偶算法、ALM/ADMM、随机优化 |
| [运筹学](or/index.md) | 17 | 线性规划与单纯形法、对偶与敏感性、运输问题、目标规划、整数规划、非线性规划、动态规划、网络计划、排队论、存储论、对策论、决策分析、多目标规划 |

## 交叉与应用（17）

| 方向 | 页面数 | 主要内容 |
| :--- | ---: | :--- |
| [数学物理方法](math-physics/index.md) | 11 | 复变函数 7 页（复数、解析、积分、级数、留数、保形、拉普拉斯变换）、数学物理方程 4 页 |
| [机器学习数学基础](ml-math/index.md) | 6 | 线性代数与矩阵分解、解析几何与几何变换、向量微积分与反向传播、概率、分布与推断、机器学习的连续优化、从数据到模型 |

## 阅读顺序

四条彼此独立的主线，可按需选读：

- **数值计算线**：[向量范数与矩阵范数](numerical-linear-algebra/norms.md) → [高斯消去](numerical-linear-algebra/gauss-lu.md) → [正交变换与 QR](numerical-linear-algebra/orthogonal-qr.md) → [最小二乘](numerical-linear-algebra/least-squares.md) → [古典迭代法](numerical-linear-algebra/classical-iteration.md) → [Krylov 与 CG](numerical-linear-algebra/krylov-cg.md) → [特征值](numerical-linear-algebra/eigenvalue.md) → [SVD](numerical-linear-algebra/svd.md)；误差背景先读[误差分析](numerical-analysis/error-arithmetic.md)。
- **随机性线**：[随机过程引论](probability/basics.md) → [Poisson 过程](probability/poisson.md) → [Markov 链](probability/markov-chain.md) → [连续时间 Markov 链](probability/continuous-markov.md) → [平稳过程](probability/stationary.md) → [Brown 运动](probability/brownian.md) → [鞅过程](probability/martingale.md)。
- **逻辑线**：[预备知识](logic/preliminaries.md) → [命题演算](logic/propositional.md) → [谓词演算](logic/predicate.md) → [形式算术](logic/formal-arithmetic.md) → [不完备性定理](logic/incompleteness.md)。
- **优化线**：[机器学习与最优化](opt/intro.md) → [凸集](opt/convex-sets.md) → [凸函数](opt/convex-functions.md) → [最优性条件](opt/optimality.md) → [对偶理论](opt/duality.md) → [梯度下降法](opt/gradient-descent.md) → [梯度类方法与加速](opt/gradient-accelerated.md) → [牛顿法](opt/newton.md) → [对偶算法](opt/dual-algorithms.md) → [增广拉格朗日函数法](opt/alm.md) → [交替方向乘子法](opt/admm.md) → [随机优化算法](opt/sgd.md) → [方差缩减与前沿](opt/variance-reduction.md)。

数学物理方法自成体系，从[复数与平面点集](math-physics/complex.md)读到[积分变换方法与 Green 函数](math-physics/integral-transform.md)；图论从[图的基本概念](graph/basics.md)读到[无标度图](graph/scale-free.md)，其算法部分（最短路、最小生成树、网络流）已归入[计算机·算法](../cs/algo/index.md)。
