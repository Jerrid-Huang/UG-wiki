# 概率与随机过程

本区共 14 个知识点页面，按认知顺序排列。

## 阅读顺序

概率基础分三层，按如下顺序读：[概率空间与条件概率](foundations-axioms.md) → [随机变量与常见分布](foundations-random-variables.md) → [矩、大数律与中心极限定理](foundations-moments-limits.md)，三页的总览与速查表在[概率论基础](foundations.md)。

先建立随机过程的语言（引论），再沿 Poisson → Markov → 连续时间 Markov 的离散—连续对照学习；平稳过程、Brown 运动、鞅是三条相对独立的进阶线。

[随机过程引论](basics.md) → [Poisson 过程](poisson.md) → [Markov 链](markov-chain.md) → [连续时间 Markov 链与生灭过程](continuous-markov.md) → [平稳过程](stationary.md) → [Brown 运动](brownian.md) → [鞅过程](martingale.md)

[母函数、特征函数与极限定理](generating-functions.md) 与 [随机游走与分支过程](random-walk.md) 是贯穿全区的两条计算线：前者给出母函数、特征函数、更新定理与极限定理，后者把路径计数与分支繁衍化为函数方程。

## 本区页面

| 页面 | 主要内容 |
| :--- | :--- |
| [概率论基础](foundations.md) | 全组入口：三层结构（公理与条件概率 / 随机变量与分布 / 矩与极限定理）、常用结论速查、三个易错点 |
| [概率空间与条件概率](foundations-axioms.md) | 样本空间、事件域与概率公理；基本性质与连续性；古典概型、几何概型与容斥公式；条件概率、全概率公式、Bayes 公式与独立性 |
| [随机变量与常见分布](foundations-random-variables.md) | 随机变量与分布函数；离散型、连续型与密度；单调变换的密度公式；二项、泊松、均匀、指数、正态五个分布；二项到泊松与正态标准化 |
| [矩、大数律与中心极限定理](foundations-moments-limits.md) | 期望与 LOTUS；方差、协方差与相关系数；Chebyshev 不等式；弱大数律；中心极限定理 |
| [统计推断](statistical-inference.md) | 点估计与 MLE、无偏与相合、置信区间、假设检验、贝叶斯视角 |
| [随机过程引论](basics.md) | 随机过程的定义与有限维分布；均值、协方差函数；独立增量过程；Gauss 过程；条件期望 |
| [Poisson 过程](poisson.md) | Poisson 过程的定义与等价刻画；到达时间间隔与等待时间；非齐次 Poisson 过程；复合 Poisson 过程；条件分布与稀疏 |
| [Markov 链](markov-chain.md) | 转移概率与 C–K 方程；状态分类（常返、周期、遍历）；平稳分布与极限分布；吸收链与基本矩阵 |
| [连续时间 Markov 链与生灭过程](continuous-markov.md) | Q 矩阵；Kolmogorov 前进/后退方程；生灭过程；排队论初步（M/M/1） |
| [平稳过程](stationary.md) | 宽平稳与严平稳；相关函数与功率谱密度；遍历性；线性滤波与谱分解；各态历经定理 |
| [Brown 运动](brownian.md) | Brown 运动的定义与性质；样本轨道；反射原理与首次击中时间；马氏性与鞅性；随机积分初步 |
| [鞅过程](martingale.md) | 鞅、下鞅、上鞅；停时与可选抽样定理；鞅收敛定理；应用（Wald 方程、分支过程） |
| [母函数、特征函数与极限定理](generating-functions.md) | 概率母函数与卷积；特征函数、反转公式与连续性定理；更新过程与更新定理、检验悖论；大数律的四种收敛；中心极限定理 |
| [随机游走与分支过程](random-walk.md) | 路径计数与反射原理；首达时间与投票定理；一维与二维的常返性；Galton–Watson 过程的母函数与灭绝概率 |
