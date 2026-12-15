# 统计推断

本子模块收录 10 个知识点页面，按 Casella & Berger《统计推断》（第 2 版）的章节顺序组织：概率与变换（1–2）→ 分布族（3）→ 多维与样本（4–5）→ 数据简化（6）→ 点估计（7）→ 假设检验（8）→ 区间估计（9）→ 渐近评价（10）。

| 页面 | 主要内容 |
| :--- | :--- |
| [概率论回顾](probability-review.md) | 样本空间与概率公理、概率性质与不等式、计数、条件概率与 Bayes、随机变量与分布函数、pmf/pdf |
| [变换与期望](transformations-expectations.md) | 随机变量函数的分布、概率积分变换、期望与矩、矩母函数、积分号下求导与逐项求导 |
| [常见分布族](distribution-families.md) | 离散与连续分布族、指数族、位置-尺度族、Chebyshev/Stein 等概率不等式 |
| [多维随机变量](multiple-random-variables.md) | 联合/边缘/条件分布、独立性与因子分解、变量变换、条件期望与方差分解、协方差与相关、多项分布 |
| [随机样本的性质](random-sample.md) | 样本统计量、抽样分布、正态样本、样本均值的性质 |
| [数据简化原理](sufficiency-crlb.md) | 充分统计量、因子分解定理、极小充分、辅助统计量、完备性与 Basu 定理、似然原理 |
| [点估计](estimation-mle.md) | 矩估计、极大似然、EM 算法、无偏性与 MSE、Cramér–Rao 下界、充分性 |
| [假设检验](hypothesis-testing.md) | 拒绝域与功效、Neyman–Pearson 引理、单调似然比、无偏检验、似然比检验、p 值与损失 |
| [区间估计](interval-estimation.md) | 枢轴量法、置信区间与置信限、正态与二项区间、置信集对偶 |
| [大样本理论](asymptotic-theory.md) | 收敛概念、LLN 与 CLT、Slutsky 定理、delta 方法、渐近效率 |

## 阅读顺序

[概率论回顾](probability-review.md) → [变换与期望](transformations-expectations.md) → [常见分布族](distribution-families.md) → [多维随机变量](multiple-random-variables.md) → [随机样本的性质](random-sample.md) → [数据简化原理](sufficiency-crlb.md) → [点估计](estimation-mle.md) → [假设检验](hypothesis-testing.md) → [区间估计](interval-estimation.md) → [大样本理论](asymptotic-theory.md)

前五页是概率准备（原书第 1–5 章），第六页起进入统计推断本体：数据简化（第 6 章）→ 怎么估（第 7 章）→ 怎么判（第 8 章）→ 估成区间（第 9 章）→ 大样本（第 10 章）。概率基础（随机过程等）另见[概率与随机过程](../probability/index.md)。

## 教材来源

Casella & Berger《统计推断》第 2 版（中文译本）第 1–10 章；第 11–12 章（方差分析、回归）待补。
