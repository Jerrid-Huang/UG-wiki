# 数据库系统

本区 3 个页面整理自 Bailis、Hellerstein、Stonebraker 编的《Readings in Database Systems》（红皮书，第 5 版）——它把数据库领域的经典论文按主题编成三部分，因此本区按「关系模型 → 存储与索引 → 事务与架构」组织。

| 页面 | 主要内容 |
| :--- | :--- |
| [关系模型与查询](relational-model.md) | 关系代数、SQL、查询优化、执行计划 |
| [存储引擎与索引](storage-index.md) | 页与缓冲池、B+ 树与哈希索引、列存、LSM 树 |
| [事务、并发与新型架构](transactions-architectures.md) | ACID、并发控制、恢复、分布式与 NewSQL |

## 阅读顺序

[关系模型与查询](relational-model.md) → [存储引擎与索引](storage-index.md) → [事务、并发与新型架构](transactions-architectures.md)。

底层数据结构（B 树、散列）见[数据结构](../../ds/index.md)；文件系统与 I/O 见[操作系统](../os/index.md)。

## 教材来源

Bailis, Hellerstein, Stonebraker (eds.), Readings in Database Systems, 5th ed.（redbook.io，免费）。
