# 统计推断

本子模块收录 5 个知识点页面，按「估计 → 检验 → 渐近」的顺序组织：从充分性与极大似然出发，到区间估计与假设检验，最后是大样本理论。

| 页面 | 主要内容 |
| :--- | :--- |
| [极大似然估计](estimation-mle.md) | 似然函数、MLE 的求解、不变性、正则条件下的相合与渐近正态 |
| [充分性与 Cramér–Rao 下界](sufficiency-crlb.md) | 充分统计量、因子分解定理、Fisher 信息、Cramér–Rao 不等式与有效估计 |
| [区间估计](interval-estimation.md) | 枢轴量法、置信区间与置信限、正态与二项情形的精确区间、Wald 与 bootstrap 区间 |
| [假设检验](hypothesis-testing.md) | 两类错误、功效函数、Neyman–Pearson 引理、似然比检验、p 值与多重检验 |
| [大样本理论](asymptotic-theory.md) | 依概率/依分布收敛、LLN 与 CLT、Slutsky 定理、delta 方法、渐近效率与 bootstrap |

## 阅读顺序

[极大似然估计](estimation-mle.md) → [充分性与 Cramér–Rao 下界](sufficiency-crlb.md) → [区间估计](interval-estimation.md) → [假设检验](hypothesis-testing.md) → [大样本理论](asymptotic-theory.md)

前两页讲「怎么估」与「能估到多准」，中间两页把估计变成区间与判决，最后一页给出大样本下的统一语言。概率基础（期望、方差、条件分布）见[概率与随机过程](../probability/index.md)。

## 教材来源

统计推断（Casella & Berger，第 2 版）与概率论教材相关章节；本站正文按标准主题重写，公式与定理编号为本站自编。
