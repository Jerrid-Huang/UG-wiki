# 数据库系统

本区 14 个页面从数据库系统概论与关系模型出发，经存储与索引、查询执行，走到事务与分布式一致性：先用代数把「要什么」写清楚，再谈怎么存、怎么算、怎么在并发与故障下不变形。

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
| [数据库系统概论](db-overview.md) | 数据/数据库/DBMS/DBS、数据模型三要素、三级模式与两级映像、DBMS 体系结构 |
| [对象关系数据库](object-relational.md) | 对象模型、类与继承、UML 建模、复杂类型与集合、Oracle 对象类型、对象视图 |
| [Oracle 数据库及编程](oracle-programming.md) | Oracle 体系结构、PL/SQL 与控制流、游标、存储过程/函数、触发器 |
| [Oracle 数据库应用](oracle-applications.md) | 应用开发阶段、学生成绩管理系统、新闻后台、触发器与事务原子性 |
| [现代数据库技术及发展](modern-database.md) | XML 数据库、数据仓库与 OLAP、数据挖掘、云数据库与 NoSQL、物联网数据 |

## 阅读顺序

[数据库系统概论](db-overview.md) → [关系模型与查询](relational-model.md) → [存储引擎与索引](storage-index.md) → [查询处理与优化](query-processing.md) → [事务、并发与新型架构](transactions-architectures.md) → [分布式数据与一致性](distributed-data.md)。

前五页是单机视角（概论、模型、存储、执行、事务），中间四页是设计与实现视角（SQL 代数、完整性、规范化、恢复），后五页是对象关系与工程应用视角（对象关系、Oracle 编程与应用、现代技术）。底层数据结构（B 树、散列）见[数据结构](../../ds/index.md)；文件系统与 I/O 见[操作系统](../os/index.md)；一致性模型在分布式系统里的另一面见[计算机网络](../network/index.md)。

