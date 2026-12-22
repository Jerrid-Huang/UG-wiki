# 运筹学

运筹学（Operations Research）用数学模型帮助决策：把「有限资源下怎样安排最好」写成规划、网络、排队或对策模型，再用算法求解并分析结果。本区 17 个知识点页面覆盖线性规划的单纯形计算与对偶、运输问题、目标规划与多目标决策，整数规划、非线性规划及其数值算法，动态规划与应用，网络计划、排队论、存储论、对策论与决策分析。

## 阅读顺序

**线性规划主干**：[线性规划](linear-programming.md) → [单纯形表的计算与修正单纯形法](simplex-tableau.md) → [对偶理论与敏感性分析](lp-duality.md) → [运输问题](transportation.md) → [目标规划](goal-programming.md) → [多目标决策](multiobjective.md)

**离散与非线性**：[整数规划](integer-programming.md) → [非线性规划](nonlinear-programming.md) → [无约束优化方法](unconstrained-optimization.md) → [二次规划与可行方向法](quadratic-programming.md)

**多阶段与网络**：[动态规划（多阶段决策）](dynamic-programming-or.md) → [动态规划应用举例](dp-applications.md) → [网络计划](network-planning.md)

**随机与决策**：[排队论](queueing.md) → [存储论](inventory.md) → [对策论](game-theory.md) → [决策分析](decision-analysis.md)

前三页建立线性规划、表格计算与对偶理论的基础：不理解这些内容，后面的运输问题、目标规划、整数规划与多目标线性规划都无从下手。中间几页讲离散、非线性与多阶段决策；最后几页面向随机环境下的等待、库存、对抗与不确定性决策。

## 本区页面

| 页面 | 主要内容 |
| :--- | :--- |
| [线性规划](linear-programming.md) | 数学模型与标准型、图解法、解的性质、单纯形法与人工变量法、管理应用 |
| [单纯形表的计算与修正单纯形法](simplex-tableau.md) | 单纯形表结构、旋转运算、人工变量与大 $M$ 法/两阶段法、退化与 Bland 规则、矩阵描述与修正（改进）单纯形法 |
| [对偶理论与敏感性分析](lp-duality.md) | 对偶线性规划、对偶基本性质、影子价格、对偶单纯形法、敏感性分析与参数线性规划 |
| [运输问题](transportation.md) | 运输模型、表上作业法（西北角/最小元素/伏格尔法、位势法与闭回路调整）、产销不平衡与转运 |
| [目标规划](goal-programming.md) | 目标规划的数学模型、偏差变量与优先等级、图解法、分层单纯形法、序贯式算法 |
| [多目标决策](multiobjective.md) | 非劣解、化多为少的方法、分层序列法、多目标线性规划（STEM 与妥协约束法） |
| [整数规划](integer-programming.md) | 分支定界、割平面、0-1 规划、指派问题与匈牙利法 |
| [非线性规划](nonlinear-programming.md) | 无约束与约束最优性条件、可行方向、乘子与 KKT、凸规划与罚函数 |
| [无约束优化方法](unconstrained-optimization.md) | Fibonacci/0.618 一维搜索、最速下降、Newton、共轭梯度与变尺度法 |
| [二次规划与可行方向法](quadratic-programming.md) | 二次规划模型与 KKT、辅助线性规划解法、Zoutendijk 可行方向法 |
| [动态规划（多阶段决策）](dynamic-programming-or.md) | 状态与阶段、最优性原理、逆序解法、资源分配与背包应用 |
| [动态规划应用举例](dp-applications.md) | 复合系统可靠性、两台机床排序、设备更新与货郎担 |
| [网络计划](network-planning.md) | 双代号网络图、关键路线法、PERT 三点估计、工期—费用优化 |
| [排队论](queueing.md) | 排队系统的基本概念、泊松到达与指数服务、M/M/1、M/M/c、M/G/1、经济分析 |
| [存储论](inventory.md) | 确定型库存模型（EOQ、折扣、缺货）、随机型库存模型与安全库存 |
| [对策论](game-theory.md) | 矩阵对策、鞍点、混合策略、von Neumann 极小极大定理、矩阵对策求解 |
| [决策分析](decision-analysis.md) | 风险型决策与决策树、不确定型决策、效用函数、层次分析法 |

## 与站内其他区的衔接

图与网络（最短路、最小生成树、最大流、最小费用流、中国邮递员问题）见[图论](../graph/index.md)；连续凸优化的凸分析、KKT、对偶与内点法见[最优化](../opt/index.md)；动态规划的一般讨论见[动态规划](../../cs/algo/dp.md)。
