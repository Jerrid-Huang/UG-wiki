# 概率与随机过程

本区共 13 个知识点页面，按认知顺序排列。统计推断内容已并入[数理统计](../statistics/index.md)模块。

## 阅读顺序

概率基础先以[概率论基础](foundations.md)为入口，再按三层顺序读：[概率空间与条件概率](foundations-axioms.md) → [随机变量与常见分布](foundations-random-variables.md) → [矩、大数律与中心极限定理](foundations-moments-limits.md)；该页同时给出全组速查表与常见易错点。

先建立随机过程的语言，再沿 Poisson → Markov → 连续时间 Markov 的离散—连续对照学习：[随机过程引论](basics.md) → [Poisson 过程](poisson.md) → [Markov 链](markov-chain.md) → [连续时间 Markov 链与生灭过程](continuous-markov.md)。在此之上，[平稳过程](stationary.md)、[Brown 运动](brownian.md)、[鞅过程](martingale.md)是三条相对独立的进阶线，可按兴趣选读。

两条贯穿全区的计算线按先母函数、后游走的顺序读：[母函数、特征函数与极限定理](generating-functions.md) 给出母函数、特征函数、更新定理与极限定理，[随机游走与分支过程](random-walk.md)再用它们把路径计数与分支繁衍化为函数方程。

## 本区页面

| 页面 | 主要内容 |
| :--- | :--- |
| [概率论基础](foundations.md) | 全组入口：三层结构（公理与条件概率 / 随机变量与分布 / 矩与极限定理）、常用结论速查、四个易错点 |
| [概率空间与条件概率](foundations-axioms.md) | 样本空间、事件域与概率公理；基本性质与连续性；古典概型、几何概型与容斥公式；条件概率、全概率公式、Bayes 公式与独立性 |
| [随机变量与常见分布](foundations-random-variables.md) | 随机变量与分布函数；离散型、连续型与密度；单调变换的密度公式；二项、泊松、均匀、指数、正态五个分布；二项到泊松与正态标准化 |
| [矩、大数律与中心极限定理](foundations-moments-limits.md) | 期望与 LOTUS；方差、协方差与相关系数；Chebyshev 不等式；弱大数律；中心极限定理 |
| [随机过程引论](basics.md) | 随机过程的定义与有限维分布；均值、协方差函数；独立增量过程；Gauss 过程；条件期望 |
| [Poisson 过程](poisson.md) | Poisson 过程的定义与等价刻画；到达时间间隔与等待时间；非齐次 Poisson 过程；复合 Poisson 过程；条件分布与稀疏 |
| [Markov 链](markov-chain.md) | 转移概率与 C–K 方程；状态分类（常返、暂留、周期）；平稳分布与极限分布；吸收链与基本矩阵 |
| [连续时间 Markov 链与生灭过程](continuous-markov.md) | Q 矩阵；Kolmogorov 前进/后退方程；生灭过程；排队论初步（M/M/1） |
| [平稳过程](stationary.md) | 宽平稳与严平稳；相关函数的性质；遍历性与遍历定理；功率谱密度；线性滤波与谱分解 |
| [Brown 运动](brownian.md) | Brown 运动的定义与性质；样本轨道；反射原理与首达时间；Markov 性与鞅性；随机积分初步 |
| [鞅过程](martingale.md) | 鞅、下鞅、上鞅；停时与可选抽样定理；鞅收敛定理；应用（Wald 方程、分支过程） |
| [母函数、特征函数与极限定理](generating-functions.md) | 概率母函数与卷积；特征函数、反转公式与连续性定理；更新过程与更新定理、检验悖论；大数律的四种收敛；中心极限定理 |
| [随机游走与分支过程](random-walk.md) | 路径计数与反射原理；首达时间与投票定理；一维、二维的常返性与高维的暂留性；Galton–Watson 过程的母函数与灭绝概率 |
