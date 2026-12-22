# 数据库系统

本区共 14 个知识点页面，按认知顺序排列。

## 阅读顺序

主线按「概论 → 代数与 SQL → 关系模型 → 设计与规范化 → 存储 → 查询优化 → 事务 → 完整性 → 恢复 → 分布式」推进，最后以对象关系与工程应用收束。其中 [SQL 与关系代数](sql-relational-algebra.md)、[关系模型与查询](relational-model.md) 与 [查询处理与优化](query-processing.md) 是一条递进线：前者负责代数与 SQL 语义的形式化，中者负责关系模型、连接算法与代价模型的入门主线，后者负责优化器的进阶专题（下推、外部排序、索引选择、连接顺序与物化视图）。

[数据库系统概论](db-overview.md) → [SQL 与关系代数](sql-relational-algebra.md) → [关系模型与查询](relational-model.md) → [数据库设计与规范化](design-normalization.md) → [存储引擎与索引](storage-index.md) → [查询处理与优化](query-processing.md) → [事务、并发与新型架构](transactions-architectures.md) → [数据库完整性与安全性](integrity-security.md) → [数据库恢复技术](recovery.md) → [分布式数据与一致性](distributed-data.md) → [对象关系数据库](object-relational.md) → [Oracle 数据库及编程](oracle-programming.md) → [Oracle 数据库应用](oracle-applications.md) → [现代数据库技术及发展](modern-database.md)

前六页建立单机基础（概论、SQL 代数、关系模型、规范化、存储、查询优化），接下来四页讨论运行期的正确性与扩展（事务、完整性、恢复、分布式一致），最后四页是对象关系与工程应用（对象关系、Oracle 编程、Oracle 应用、现代技术）。底层数据结构（B 树、散列）见[数据结构](../../ds/index.md)；文件系统与 I/O 见[操作系统](../os/index.md)；一致性模型在分布式系统里的另一面见[计算机网络](../network/index.md)。

## 本区页面

| 页面 | 主要内容 |
| :--- | :--- |
| [数据库系统概论](db-overview.md) | 数据/数据库/DBMS/DBS、数据模型三要素、三种基本数据模型、三级模式与两级映像、DBMS 体系结构 |
| [SQL 与关系代数](sql-relational-algebra.md) | 关系代数六种基本运算、元组与域演算、SQL 四类语句与求值次序、连接与除法、分组聚集、视图与授权 |
| [关系模型与查询](relational-model.md) | 关系与关系代数、SQL 到查询计划、连接算法与 I/O 代价、选择率与动态规划搜索、优化器的近似性 |
| [数据库设计与规范化](design-normalization.md) | 函数依赖与 Armstrong 公理、属性闭包与候选键、1NF–BCNF 与 4NF、无损连接与保持依赖、分解算法、E-R 图到关系模式 |
| [存储引擎与索引](storage-index.md) | 页与缓冲池、B+ 树与散列索引、列式存储、LSM 树 |
| [查询处理与优化](query-processing.md) | SQL 标准翻译、逻辑计划与物理计划、选择与投影下推、连接算法、代价模型与基数估计、外部排序、索引选择与连接顺序、物化视图 |
| [事务、并发与新型架构](transactions-architectures.md) | 事务与 ACID、可串行化、两阶段锁与多粒度锁、MVCC 与隔离级别、WAL 与 ARIES、2PC 与 NewSQL |
| [数据库完整性与安全性](integrity-security.md) | 实体/参照完整性、断言与触发器、GRANT/REVOKE 与角色、视图与强制存取控制、审计与 SQL 注入 |
| [数据库恢复技术](recovery.md) | 三类故障、日志与 WAL、延迟更新与立即更新、检查点、撤销与重做、介质恢复与双机热备 |
| [分布式数据与一致性](distributed-data.md) | 复制与分区、一致性模型分级、CAP/PACELC、quorum、共识与 2PC、时钟因果与 CRDT、隔离级别对照 |
| [对象关系数据库](object-relational.md) | 对象模型与类继承、UML 建模、复杂类型与集合、对象引用与对象视图、查询改写 |
| [Oracle 数据库及编程](oracle-programming.md) | Oracle 体系结构与模式对象、PL/SQL 块与控制流、游标、存储过程/函数、触发器 |
| [Oracle 数据库应用](oracle-applications.md) | 应用开发流程、学生成绩管理系统、新闻发布后台、触发器与事务原子性 |
| [现代数据库技术及发展](modern-database.md) | XML 数据库、数据仓库与 OLAP、数据挖掘、云数据库与 NoSQL、物联网数据库 |
