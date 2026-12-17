# 运筹学

运筹学（Operations Research）用数学模型帮助决策：把「有限资源下怎样安排最好」写成规划、网络、排队或对策模型，再用算法求解并分析结果。本区 12 个知识点页面取自《运筹学》本科版（第 5 版，清华大学出版社），覆盖线性规划、对偶、运输、目标规划、整数规划、非线性规划、动态规划、网络计划、排队论、存储论、对策论与决策分析。

## 阅读顺序

**线性规划主干**：[线性规划](linear-programming.md) → [对偶理论与敏感性分析](lp-duality.md) → [运输问题](transportation.md) → [目标规划](goal-programming.md)

**离散与非线性**：[整数规划](integer-programming.md) → [非线性规划（运筹视角）](nonlinear-programming.md) → [动态规划（多阶段决策）](dynamic-programming-or.md) → [网络计划](network-planning.md)

**随机与决策**：[排队论](queueing.md) → [存储论](inventory.md) → [对策论](game-theory.md) → [决策分析](decision-analysis.md)

前四页是连续规划的基础：不理解单纯形法与对偶，后面的整数规划、目标规划和运输问题都无从下手。中间四页讲离散与多阶段决策；最后四页面向随机环境下的等待、库存、对抗与不确定性决策。

## 本区页面

| 页面 | 主要内容 |
| :--- | :--- |
| [线性规划](linear-programming.md) | 数学模型与标准型、图解法、解的性质、单纯形法与人工变量法、管理应用 |
| [对偶理论与敏感性分析](lp-duality.md) | 对偶线性规划、对偶基本性质、影子价格、对偶单纯形法、敏感性分析 |
| [运输问题](transportation.md) | 运输模型、表上作业法（西北角/最小元素/位势法）、产销不平衡与转运 |
| [目标规划](goal-programming.md) | 目标规划的数学模型、图解法、序贯式单纯形法、偏差变量 |
| [整数规划](integer-programming.md) | 分支定界、割平面、0-1 规划、指派问题与匈牙利法 |
| [非线性规划（运筹视角）](nonlinear-programming.md) | 无约束与约束最优性条件、可行方向、罚函数与序列二次规划概览 |
| [动态规划（多阶段决策）](dynamic-programming-or.md) | 状态与阶段、最优性原理、逆序解法、资源分配与背包应用 |
| [网络计划](network-planning.md) | 双代号网络图、关键路线法、PERT 三点估计、工期与费用优化 |
| [排队论](queueing.md) | 排队系统的基本概念、泊松到达与指数服务、M/M/1、M/M/c、M/G/1、经济分析 |
| [存储论](inventory.md) | 确定型库存模型（EOQ、折扣、缺货）、随机型库存模型与安全库存 |
| [对策论](game-theory.md) | 矩阵对策、鞍点、混合策略、von Neumann 定理、矩阵对策求解 |
| [决策分析](decision-analysis.md) | 风险型决策、不确定型决策、效用函数、层次分析法 |

## 与站内其他区的衔接

图与网络（最短路、最小生成树、最大流、最小费用流、中国邮递员问题）见[图论](../graph/index.md)；连续凸优化的凸分析、KKT、对偶与内点法见[最优化](../opt/index.md)；动态规划的一般讨论见[动态规划](../algo/dp.md)。
