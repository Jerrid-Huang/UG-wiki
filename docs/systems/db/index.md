# 数据库系统

本区 9 个页面从关系模型出发，经存储与索引、查询执行，走到事务与分布式一致性：先用代数把「要什么」写清楚，再谈怎么存、怎么算、怎么在并发与故障下不变形。

| 页面 | 主要内容 |
| :--- | :--- |
| [关系模型与查询](relational-model.md) | 关系代数、SQL、连接与聚合、视图与约束 |
| [查询处理与优化](query-processing.md) | 逻辑计划到物理计划、代价模型、连接算法、数据倾斜与自适应执行 |
| [存储引擎与索引](storage-index.md) | 页与缓冲池、B+ 树与哈希索引、列存、LSM 树 |
| [事务、并发与新型架构](transactions-architectures.md) | ACID、隔离级别、并发控制、恢复、NewSQL 与 HTAP |
| [分布式数据与一致性](distributed-data.md) | 复制与分区、CAP/PACELC、quorum、共识、2PC 与 Spanner、CRDT |
| [SQL 与关系代数](sql-relational-algebra.md) | 关系代数五种基本运算、SQL 查询的等价改写、连接与聚合语义、视图与约束 |
| [完整性与安全性](integrity-security.md) | 实体/参照完整性、触发器与断言、授权与视图机制、SQL 注入与审计 |
| [数据库设计与规范化](design-normalization.md) | E-R 模型、函数依赖与公理系统、1NF–BCNF 与 4NF、分解的无损连接与保持依赖 |
| [数据库恢复技术](recovery.md) | 故障分类、日志与 WAL、检查点、undo/redo、Aries 与介质恢复 |

## 阅读顺序

[关系模型与查询](relational-model.md) → [存储引擎与索引](storage-index.md) → [查询处理与优化](query-processing.md) → [事务、并发与新型架构](transactions-architectures.md) → [分布式数据与一致性](distributed-data.md)。

前三页是单机视角（模型、存储、执行），后两页是并发与分布视角（事务、复制）。底层数据结构（B 树、散列）见[数据结构](../../ds/index.md)；文件系统与 I/O 见[操作系统](../os/index.md)；一致性模型在分布式系统里的另一面见[计算机网络](../network/index.md)。

