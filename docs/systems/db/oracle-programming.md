# Oracle 数据库及编程

Oracle 既是关系数据库产品，也是一套把过程逻辑放进服务器的编程环境：表、视图、索引等模式对象规定了数据放在哪里，PL/SQL 则用块、游标和触发器把集合操作拆成逐行过程。本页回答三个问题：Oracle 的逻辑与物理存储如何对应；PL/SQL 的块、变量、控制流与游标如何工作；存储过程、存储函数与触发器如何被创建、调用和授权。

!!! tip "前置与后续"
    前置：[关系模型与查询](relational-model.md) 的 SQL 与约束、[SQL 与关系代数](sql-relational-algebra.md) 的视图定义、[存储引擎与索引](storage-index.md) 的数据块与索引、[数据库完整性与安全性](integrity-security.md) 的触发器与授权。后续：[事务、并发与新型架构](transactions-architectures.md) 看行锁与并发控制，[数据库恢复技术](recovery.md) 看触发器失败后如何随事务回滚；数据文件与日志文件的系统层视角见[操作系统](../os/index.md)。

## 1. Oracle 数据库的结构与模式对象

Oracle 把逻辑组织与物理存储分开：用户看到的是模式对象，服务器负责把它们的数据放到数据文件里。理解了这层对应关系，才能明白为什么给表空间加一个数据文件就能扩容，而不用改表定义。

!!! abstract "定义 1.1（模式与模式对象）"
    **模式**（schema，也称方案）是与某个数据库用户关联的一组对象的集合；一个用户对应一个同名模式，它同时是该用户的默认模式，对象的完整名称写作“模式名.对象名”。模式对象包括表、视图、索引、聚簇、序列、同义词、数据库链接、存储过程与函数、包和触发器，分别承担存数据、逻辑表、加速查询、生成序列号、对象别名、远程访问通道与事件处理等职责。

!!! abstract "定义 1.2（逻辑存储层级）"
    Oracle 的逻辑存储自大到小为表空间、段、区、数据块。**表空间**是最大的逻辑单位，每个数据库至少有一个 SYSTEM 系统表空间；**段**是表空间中为某个对象分配的空间，由一个或多个**区**组成，段内空间用尽时系统自动分配新区；**区**由若干连续数据块组成；**数据块**是服务器分配、读取或写入的最小单位。段按用途分为数据段、索引段、回退段和临时段。

$$\text{数据库} \supset \text{表空间} \supset \text{段} \supset \text{区} \supset \text{数据块}$$

逻辑层级只描述空间如何分配，物理层级只描述信息由哪些文件承载，两者通过“表空间由数据文件组成”这一对应联系起来。

!!! abstract "定理 1.1（区不跨文件、段可跨文件）"
    一个区只能落在同一个数据文件中；同一个表空间内的一个段可以分布在多个数据文件中。

??? note "证明"
    **要证**：区不跨数据文件，而段可以跨数据文件。

    **已知**：(1) 数据块是服务器分配、读取或写入的最小单位；(2) 区由若干连续数据块组成，且只能存在于一个数据文件中；(3) 段由区组成，段内空间用完时系统自动为它分配新区；(4) 一个表空间可以由多个数据文件承载。

    **第一步（区与块不跨文件）**：由 (2) 直接得到区只属于一个数据文件；数据块是区的组成部分，故块也不能跨文件。

    **第二步（段可以跨文件）**：由 (3)，段满后新分配的区由系统在表空间内选取；由 (4)，同一表空间可能含多个数据文件，新选中的区可以落在与旧区不同的文件中。

    **结论**：逻辑规则只要求“区在文件内连续”，并不要求“段在单文件内连续”；因此扩充表空间只需增加数据文件，表与索引的逻辑定义保持不变。$\square$

物理结构由三类文件组成：**数据文件**存放数据库的实际数据，**日志文件**记录更改，**控制文件**记录数据库的结构与状态；表空间由数据文件承载。数据库管理员可以新建表空间、为表空间增加或删除数据文件、设置默认的段存储位置；把不同类型的数据分放在不同表空间中，便于分别管理与备份。数据库服务器由 Oracle 数据库与实例构成，启动后至少有 sys（权限最大）、system、internal 等 DBA 用户；客户端由应用、工具和 SQL*NET 组成，访问远程数据库须建立数据库链路。

## 2. PL/SQL 块、变量与控制流

PL/SQL = 标准 SQL + 过程控制与功能扩充语句。SQL 回答“要什么”，PL/SQL 回答“分几步做”：它支持条件、循环、异常处理和子程序，并能在服务器端直接执行，把多次客户端—服务器往返压缩为一次调用。

!!! abstract "定义 2.1（PL/SQL 块）"
    PL/SQL 程序由块组成，块可以嵌套。每个块分三部分：可选的声明部分 `DECLARE`（变量、常量、游标等）、必需的执行部分 `BEGIN … END`（至少一条可执行语句，`NULL` 也算一条）、可选的异常处理部分 `EXCEPTION`。语句以分号结束，SQL 语句可跨多行。块分两类：匿名块每次执行都重新编译，不能存入数据库、不能被其他块调用；命名块可独立编译并保存在数据库中，可被反复调用，包括存储过程、函数、触发器和包。

!!! abstract "定义 2.2（类型、变量与属性）"
    数据类型分标量、复合、引用、大对象四类。标量中，`CHAR(n)` 定长、不足补空格，`VARCHAR2(n)` 按实际长度存储；`NUMBER(m,n)` 指定总位数与小数位；`DATE` 固定 7 字节，含年、月、日、时、分、秒；`TIMESTAMP` 可带小数秒与时区；`CLOB`、`BLOB`、`NCLOB` 存于库内，`BFILE` 指向库外操作系统文件；`BOOLEAN` 只能作 PL/SQL 变量，不能作表的列。常量用 `CONSTANT` 声明并立即初始化，`NOT NULL` 变量必须带初值；`%TYPE` 让变量与某表列同型，`%ROWTYPE` 让变量与整行同构，表结构改变时声明不必跟着改。

块也是名字作用域的单位：声明部分定义的名字在本块及其嵌套块内可见，块外用 `块名.变量名` 访问。变量用 `:=` 或 `DEFAULT` 赋值；`SELECT … INTO` 把查询结果写入变量，要求恰好返回一行：零行引发 `NO_DATA_FOUND`，多行引发 `TOO_MANY_ROWS`。`DBMS_OUTPUT.PUT_LINE` 负责输出，在 SQL*Plus 中要先执行 `SET SERVEROUTPUT ON`。条件控制有 `IF-THEN`、`IF-THEN-ELSE` 和 `CASE` 多分支；循环有 `LOOP … END LOOP`、`WHILE … LOOP` 和 `FOR 变量 IN 下界..上界 LOOP` 三种，前者与 WHILE 循环须自行更新计数器，均可配合 `EXIT WHEN` 提前退出。块内还可定义局部过程或函数，参数模式分 IN（默认，调用时必须给值）、OUT（执行时回填）与 IN OUT（既读又写）。

!!! abstract "定理 2.1（未捕获异常沿块向外传播）"
    执行部分引发的异常若在本块的 `EXCEPTION` 部分没有匹配处理器，就向外传播到直接外层块；外层仍无匹配则继续向外，直到被某层处理，或传到调用者使该语句失败。被穿越的块中，异常点之后的语句不再执行。

??? note "证明"
    **要证**：异常沿块嵌套链逐层向外查找处理器，在第一个匹配层被捕获；被穿越层的后续语句被跳过。

    **已知**：(1) 处理器的作用范围限于其所属块；(2) 异常在执行部分引发后，同块中异常点之后的语句被跳过；(3) 外层块把内层块视作自己的一条语句来执行。

    **第一步（局部不捕获即外传）**：若本块有匹配处理器，由 (1) 在本层处理，内层块作为一条语句正常结束；若无匹配处理器，本块无其他机制消化该异常，按 (3) 该语句异常终止，控制权回到外层。

    **第二步（逐层重复）**：在每一层重复第一步；由 (2)，被穿透层中异常点之后的语句不执行。块嵌套深度有限，故传播必然终止于某个匹配处理器，或到达最外层。

    **结论**：异常处理的匹配边界就是块边界，而不是“异常之后的剩余代码”；每层要么显式捕获自己关心的异常，要么承担它继续上抛的后果。$\square$

## 3. 游标与复合数据结构

PL/SQL 块不能把 `SELECT` 的结果直接回显，所以查询结果只有两条出路：恰好一行时用 `INTO` 交给变量，可能返回多行时用游标逐行处理。游标是系统为用户开辟的、存放查询结果的数据缓冲区，也可以看作指向内存工作区的指针，它把对集合的操作转换为对单条记录的处理。显式游标由程序员定义；隐式游标由 PL/SQL 为 DML 语句和只返回一行的查询自动管理。

!!! abstract "定义 3.1（显式游标、属性与带参游标）"
    游标在 `DECLARE` 中定义：`CURSOR 游标名 IS SELECT …;`，使用分三步：`OPEN` 打开、`FETCH` 取一行到变量、`CLOSE` 关闭。四个属性由系统赋值、用户只读：`%ISOPEN` 判断是否已打开；`%FOUND` 与 `%NOTFOUND` 表示最近一次 `FETCH` 是否取到行；`%ROWCOUNT` 是截至当前成功取出的行数（初值为 0）。带参数游标在声明时定义形参，`OPEN` 时传入实参；游标 FOR 循环自动完成打开、取数与关闭，循环中的记录变量由系统隐式声明且只在循环内可见。

!!! abstract "定理 3.1（游标遍历的终止与完备）"
    对返回 $N$ 行的显式游标，采用“先 `FETCH`、再 `EXIT WHEN %NOTFOUND`、最后处理”的循环，恰好执行 $N+1$ 次 `FETCH`，处理语句执行 $N$ 次，且每行恰好被处理一次。

??? note "证明"
    **要证**：循环在第 $N+1$ 次 `FETCH` 后退出，前 $N$ 行各被处理一次。

    **已知**：(1) 查询结果有 $N$ 行，打开后游标位于第一行之前；(2) 每次 `FETCH` 取下一行并前移，成功时 `%ROWCOUNT` 加 1、`%NOTFOUND` 为假，无行可取时 `%NOTFOUND` 为真、`%ROWCOUNT` 不变；(3) `EXIT WHEN` 紧跟 `FETCH`，处理语句排在退出判断之后。

    **第一步（前 $N$ 次取到行）**：由 (1)(2)，第 $k$ 次 `FETCH`（$1 \le k \le N$）取到第 $k$ 行，`%NOTFOUND` 为假，`%ROWCOUNT` 等于 $k$，循环不退出，处理语句执行。

    **第二步（第 $N+1$ 次退出）**：结果集取尽后，由 (2) 第 $N+1$ 次 `FETCH` 失败，`%NOTFOUND` 为真；由 (3) 立即退出，处理语句不执行，`%ROWCOUNT` 保持 $N$。

    **结论**：循环不重不漏地覆盖全部 $N$ 行；退出判断必须先于对取回值的任何使用，否则最后一次取回的“空行”会被当作数据。$\square$

隐式游标由 PL/SQL 自动管理，其属性写作 `SQL%ROWCOUNT`、`SQL%FOUND`、`SQL%NOTFOUND`，用来读取最近一条 DML 或单行查询影响了多少行；它无需打开和关闭，也不能被 `FETCH`。显式游标的属性则写在游标名之后，二者语义相同、管辖对象不同。

游标还可带锁：`SELECT … FOR UPDATE [OF 列] [NOWAIT]` 在打开时对结果行加行级排它锁，锁已被其他会话占用时 `NOWAIT` 立即报错而不等待；此后 `UPDATE … WHERE CURRENT OF 游标名` 或 `DELETE … WHERE CURRENT OF 游标名` 才能针对当前行修改，游标定义中缺少 `FOR UPDATE` 会报错。这种“先锁定、后逐行改”的写法适合工资普调一类的逐行计算，但锁持有到事务结束，事务越长并发度越低。

!!! abstract "定义 3.2（记录、集合与动态 SQL）"
    记录类型（`RECORD`）把若干个类型不同的字段组合成一个值，可用 `%ROWTYPE` 直接把变量声明成表或游标的一行。集合类型有三类：可变数组 `VARRAY` 有长度上限，使用前必须初始化，添加元素用 `EXTEND`；嵌套表同样受下标定界；关联数组用键访问，类似哈希表。集合支持 `COUNT`、`LIMIT`、`FIRST`、`LAST` 等成员方法。动态 SQL 在运行时才拼出完整语句，由 `EXECUTE IMMEDIATE` 执行，`USING` 传入绑定变量；`CREATE TABLE` 这类 DDL 无法静态写在 PL/SQL 中，只能用动态 SQL 执行。

记录常用于把一行数据作为整体在子程序间传递；集合适合缓存一批码值或行，再在循环中按键读取。动态 SQL 把标识符拼进语句时**不能**用绑定变量代替表名、列名，这类位置只能从白名单取值；能绑定的只有值。

## 4. 存储过程、存储函数与权限模式

存储过程和存储函数是经编译后保存在数据库中的命名 PL/SQL 块，有权限的用户可在全局调用，且在服务器端执行；与之相对，块内定义的局部子程序只在该块内可用。过程完成一个操作、没有返回值；函数必须通过 `RETURN` 返回一个值。两者都在首部列出参数，参数模式为 IN、OUT 或 IN OUT；调用时可用位置表示法、名称表示法（`参数名 => 值`）或混合表示法传参。

!!! abstract "定义 4.1（定义者权限与调用者权限）"
    创建过程或函数时可用 `AUTHID DEFINER`（默认）或 `AUTHID CURRENT_USER` 指定权限模式。`AUTHID DEFINER` 下过程以创建者的权限执行，创建者须拥有过程体所引用对象的权限，而被授予 EXECUTE 的调用者不必拥有这些对象权限；`AUTHID CURRENT_USER` 下过程以调用者的权限执行，调用者必须拥有过程体所引用对象的权限。

!!! abstract "定理 4.1（DEFINER 过程是受控的权限放大通道）"
    设用户 $U$ 对过程 $P$ 拥有 EXECUTE 权限，$P$ 以 `AUTHID DEFINER` 创建且创建者对表 $T$ 拥有 UPDATE 权限，则即使 $U$ 对 $T$ 没有任何权限，$U$ 也能通过调用 $P$ 修改 $T$。

??? note "证明"
    **要证**：$U$ 调用 $P$ 时，$P$ 中对 $T$ 的更新能够成功执行。

    **已知**：(1) `AUTHID DEFINER` 下，过程体内的对象权限以创建者的权限为准；(2) $U$ 拥有 $P$ 的 EXECUTE 权限；(3) 创建者对 $T$ 拥有 UPDATE 权限。

    **第一步（权限检查的主体）**：调用到达 $P$ 中引用 $T$ 的语句时，由 (1) 检查的是创建者对 $T$ 的 UPDATE 权限，而不是 $U$ 的；由 (3) 该检查通过。

    **第二步（调用与效果）**：由 (2)，$U$ 可以调用 $P$；修改在服务器端执行，$U$ 没有直接写 $T$，却经 $P$ 完成了写。若 $P$ 改用 `AUTHID CURRENT_USER`，同一次调用改为检查 $U$ 对 $T$ 的权限，$U$ 无权限则失败。

    **结论**：DEFINER 过程把安全边界落在“谁被授予了 EXECUTE”上，授权时必须逐过程审查其动作体；需要按调用者裁剪对象访问时，应使用 CURRENT_USER。$\square$

存储函数可以直接出现在 SQL 表达式中（例如 `SELECT sal_rank(empno) FROM emp`），存储过程则要用 `BEGIN … END` 块或 `EXECUTE` 调用；两者的区别在函数有且必有 `RETURN` 子句，且调用时函数值可以参与运算。函数体内至少有一个 `RETURN` 语句，执行到它时立即返回。

创建语句为 `CREATE [OR REPLACE] PROCEDURE 名(参数…) AS … END;` 与 `CREATE [OR REPLACE] FUNCTION 名(参数…) RETURN 类型 AS … RETURN 值; END;`。在自模式下创建需 `CREATE PROCEDURE` 权限，替他模式创建需 `CREATE ANY PROCEDURE`，带 `OR REPLACE` 修改他模式对象需 `ALTER ANY PROCEDURE`。修改过程或函数没有独立的 ALTER 语句可用，实际做法是带 `OR REPLACE` 重建；删除用 `DROP PROCEDURE` 或 `DROP FUNCTION`。

## 5. 触发器

触发器是与表、视图或数据库事件相关的存储过程，一旦定义，任何用户对相关数据做更新都会自动激活它。它常用于审计、补全字段、维护汇总和多表间的消息传递；动作体可以包含过程语句与 SQL 数据操纵语句。

!!! abstract "定义 5.1（触发器的类型、时机与粒度）"
    触发器分三类：表上的 DML 触发器、视图上的 INSTEAD OF 触发器、DATABASE 或 SCHEMA 上的触发器；可响应的事件包括 DML（INSERT、UPDATE、DELETE）、DDL（CREATE、ALTER、DROP）和数据库操作（LOGON、LOGOFF）。`BEFORE`/`AFTER` 决定动作发生在触发语句执行前还是执行后；`FOR EACH ROW` 指定行级触发器，每条受影响的行触发一次，不加则为语句级触发器，整条语句只触发一次；`WHEN` 给出触发条件，条件为真才执行动作体。

行级触发器用 `:OLD.列` 访问修改前的值、`:NEW.列` 访问修改后的值：INSERT 只能访问 `:NEW`（旧值为空），DELETE 只能访问 `:OLD`（新值为空），UPDATE 两者都可访问。INSTEAD OF 只适用于视图上的行级触发器，由动作体替代原本被拒绝的 DML，从而绕过视图不可更新的限制；数据库事件触发器则只能定义在 DATABASE 或 SCHEMA 级。

!!! abstract "定理 5.1（行级触发器的执行次数）"
    一条影响 $m$ 行的 UPDATE 语句上定义了 `FOR EACH ROW` 触发器，且 `WHEN` 条件 $C$ 恰好在 $k$ 行上为真，则动作体执行 $k$ 次；去掉 `FOR EACH ROW` 后，动作体只执行一次。

??? note "证明"
    **要证**：行级触发器动作体执行 $k$ 次，语句级触发器动作体执行 1 次。

    **已知**：(1) 行级触发器对触发语句影响的每一行各引发一次；(2) 每次引发时，当且仅当 `WHEN` 条件在该行上求值为真才执行动作体；(3) 语句级触发器对整条语句只引发一次，不按行重复。

    **第一步（行级计数）**：由 (1)，行级触发器被引发 $m$ 次；由 (2)，其中恰有 $k$ 行使条件为真，故动作体执行 $k$ 次，其余 $m-k$ 行只做条件求值。

    **第二步（语句级对比）**：去掉 `FOR EACH ROW` 后，由 (3) 触发器被引发一次，动作体执行一次。

    **结论**：行级触发器的成本与受影响的行数成正比，只在必须逐行使用 `:OLD`/`:NEW` 时才用；大批量更新前可先禁用触发器。$\square$

触发器可用 `ALTER TRIGGER 名 DISABLE` 或 `ALTER TABLE 表 DISABLE ALL TRIGGERS` 暂时禁用，用对应的 `ENABLE` 语句重新启用；替换定义用 `CREATE OR REPLACE TRIGGER`，删除用 `DROP TRIGGER`。复合触发器（`COMPOUND TRIGGER`）把 BEFORE STATEMENT、BEFORE EACH ROW、AFTER EACH ROW、AFTER STATEMENT 四个计时点合并为一个对象，声明块中的变量在各计时块间保持其值；它不能用 `WHEN` 过滤事件，`:NEW`、`:OLD` 也只能在行级块中使用。按事件区分：`AFTER LOGON ON 模式` 适合记录登录审计，基于多表连接的视图则用 `INSTEAD OF` 触发器把视图上的修改翻译成对基表的修改。

同一模式内不允许同名触发器，但可以与其他模式的对象同名；为免混淆，通常不让触发器与表重名。`INSTEAD OF` 触发器只能定义在视图上、只能行级触发，对 DDL 与数据库事件无效；若删除了触发器的基表，应先删除触发器再删表。触发器的 `WHEN` 条件只能引用行级触发器可用的 `:OLD`、`:NEW` 与列，不能直接引用于语句级触发器。

## 例题

!!! example "例 1.1（按部门统计工资并处理异常）"
    编写带一个 IN 参数 `p_deptno` 的存储过程，把该部门的工资总和与人数分别写入两个 OUT 参数；若该部门不存在则抛出 `NO_DATA_FOUND`。说明为什么 `SELECT` 之后要检查空值而不是只依赖异常。

    ??? note "解答"
        先按部门号做单行查询，把两个聚集值读入局部变量，再判断是否有行。聚集函数 `SUM` 与 `COUNT` 在没有匹配行时返回单行空值，`SELECT INTO` 不会因此抛异常，所以要用 `IF p_count = 0` 主动判定部门不存在。

        ```sql
        CREATE OR REPLACE PROCEDURE dept_salary (
            p_deptno IN  NUMBER,
            p_sum    OUT NUMBER,
            p_count  OUT NUMBER
        ) AS
        BEGIN
            SELECT SUM(sal), COUNT(*) INTO p_sum, p_count
            FROM emp WHERE deptno = p_deptno;
            IF p_count = 0 THEN
                RAISE NO_DATA_FOUND;
            END IF;
        END;
        ```

        异常处理也可不写在过程内而交给调用者，但过程能显式区分“部门为空”与“真正的数据异常”。调用时 OUT 参数必须传变量，不能传常量或表达式。

!!! example "例 2.1（带参数游标与游标 FOR 循环）"
    `emp` 表含 `empno`、`ename`、`job`、`sal`、`deptno` 等列。用带参数的显式游标列出指定部门中职位以 `MAN` 或 `MGR` 结尾的职员姓名与工资，并统计行数；再说明改用游标 FOR 循环后哪些步骤被省略。

    ??? note "解答"
        带参数游标在声明时写形参、打开时传实参，使同一 SELECT 可服务不同部门。`%NOTFOUND` 必须在 `FETCH` 之后、使用数据之前检查；`%ROWCOUNT` 在循环结束后给出成功取出的总数。

        ```sql
        DECLARE
            v_deptno emp.deptno%TYPE := 20;
            v_ename  emp.ename%TYPE;
            v_sal    emp.sal%TYPE;
            v_rows   NUMBER;
            CURSOR c_emp (p_deptno emp.deptno%TYPE) IS
                SELECT ename, sal FROM emp
                WHERE deptno = p_deptno
                  AND (job LIKE '%MAN' OR job LIKE '%MGR');
        BEGIN
            OPEN c_emp(v_deptno);
            LOOP
                FETCH c_emp INTO v_ename, v_sal;
                EXIT WHEN c_emp%NOTFOUND;
                DBMS_OUTPUT.PUT_LINE(v_ename || ': ' || TO_CHAR(v_sal));
            END LOOP;
            v_rows := c_emp%ROWCOUNT;
            CLOSE c_emp;
            DBMS_OUTPUT.PUT_LINE('rows: ' || TO_CHAR(v_rows));
        END;
        ```

        游标 FOR 循环写成 `FOR r IN c_emp(v_deptno) LOOP … END LOOP;`，记录变量 `r` 由系统隐式声明，打开、取数、关闭与退出判断全部自动完成，也不必再手工读写 `%ROWCOUNT`。若改成同一查询的显式循环，上述代码是最小骨架。

!!! example "例 3.1（审计工资修改的触发器）"
    创建审计表 `e_audit(empno, up_date, new_sal, old_sal)`，并在 `emp` 表的 `sal` 列上定义一个行级 `AFTER UPDATE` 触发器，把每次工资修改前的旧值、修改后的新值、修改日期和职员号写入审计表。执行一条更新多行工资的语句后，审计表应有多少条记录？

    ??? note "解答"
        用 `AFTER UPDATE OF sal ON emp FOR EACH ROW` 限定只在 `sal` 列被更新时逐行触发，动作体用 `:OLD.sal` 与 `:NEW.sal` 取值；`UPDATE` 影响多少行就写入多少条审计记录。

        ```sql
        CREATE TABLE e_audit (
            empno    NUMBER(4),
            up_date  DATE,
            new_sal  NUMBER(7,2),
            old_sal  NUMBER(7,2)
        );

        CREATE OR REPLACE TRIGGER audit_sal
        AFTER UPDATE OF sal ON emp
        FOR EACH ROW
        BEGIN
            INSERT INTO e_audit VALUES (:OLD.empno, SYSDATE, :NEW.sal, :OLD.sal);
        END;
        ```

        若触发语句是 `UPDATE emp SET sal = sal * 1.15 WHERE mgr = 7122;` 且命中 3 行，就写入 3 条记录。注意 `AFTER UPDATE OF sal` 只在 `sal` 出现在 SET 子句中时触发；若在 `WHEN (:OLD.sal < 5000)` 上过滤，则只有旧工资低于 5000 的行才写审计表。把 `AFTER` 换成 `BEFORE` 可在写入前修改 `:NEW.sal`，但 `:NEW` 在语句级触发器中不可用。

## 习题

!!! question "习题 1"
    说明 Oracle 的逻辑存储层级，并解释：为什么一个区不能跨数据文件，而一个表的数据却可能落在多个数据文件上？给表空间增加数据文件时，需要修改表的定义吗？

!!! question "习题 2"
    某显式游标查询返回 5 行。循环体写成 `FETCH … INTO …; EXIT WHEN c%NOTFOUND; 处理;`，问循环结束时 `c%ROWCOUNT` 的值、`FETCH` 的执行次数与处理语句的执行次数；若把 `EXIT WHEN` 移到处理语句之后会有什么后果？

!!! question "习题 3"
    要在 `emp` 表上限制每个部门的职员数不超过 90 人。为什么行级触发器里直接 `SELECT COUNT(*)` 统计同一张表会遇到问题？请用复合触发器写出方案，并说明四个计时点各自适合做什么。

??? note "习题答案"
    1. 层级为数据库—表空间—段—区—数据块。区由若干连续数据块组成且只能存在于一个数据文件，这是逻辑分配单位的定义；段由多个区组成，而同一表空间可以承载在多个数据文件上，所以一个新分配的区可以落在另一个文件，表（数据段）自然可以跨文件。增加数据文件只扩展表空间的物理容量，不需要改表定义，这正是逻辑结构与物理结构分离的好处。

    2. `c%ROWCOUNT` 为 5；`FETCH` 执行 6 次；处理语句执行 5 次。因为第 6 次 `FETCH` 取不到行，`%NOTFOUND` 为真后退出，`%ROWCOUNT` 只统计成功取到的行。若把退出判断移到处理语句之后，第 6 次取数得到的空值会被当成一行处理，可能输出空行或触发对空值的运算错误，且处理次数变成 6。

    3. Oracle 不允许行级触发器查询它正在修改的表（会报变异表错误），而逐行统计也看不到同一条语句其余行的最终效果。复合触发器把统计推迟到 `AFTER STATEMENT`：在 `BEFORE EACH ROW` 中记下 `:NEW.deptno`，在 `AFTER STATEMENT` 中按该部门 `COUNT(*)`，超过 90 时 `RAISE_APPLICATION_ERROR`。四个计时点分别是：语句前用于初始化、逐行前校验与记录新值、逐行后补记日志、语句后做整批汇总与约束检查。复合触发器中不能用 `WHEN` 过滤事件，`:NEW`/`:OLD` 只能在行级块中使用。

## 相关页面

- [关系模型与查询](relational-model.md)：关系代数与 SQL，本页所有 SELECT 与约束的语法来源。
- [SQL 与关系代数](sql-relational-algebra.md)：视图的定义与可更新性，解释 INSTEAD OF 触发器存在的理由。
- [存储引擎与索引](storage-index.md)：数据块、页与索引结构，对应本页的表空间、区与数据块层级。
- [数据库完整性与安全性](integrity-security.md)：一般模型下的触发器与授权，和本页的 PL/SQL 触发器、AUTHID 相互对照。
- [事务、并发与新型架构](transactions-architectures.md)：行锁与事务隔离，解释 FOR UPDATE 游标把锁持有到事务结束的代价。
- [数据库恢复技术](recovery.md)：日志与回滚，触发器动作随事务一起提交或回退。
- [操作系统](../os/index.md)：文件系统与 I/O 调度，数据文件、日志文件和控制文件最终都落在操作系统文件上。
- [查询处理与优化](query-processing.md)：SQL 从解析到执行计划，存储过程与触发器中的 SQL 同样经过这条路径。
- [分布式数据与一致性](distributed-data.md)：跨库访问与数据库链路背后的分布一致性问题。
- [数据结构](../../ds/index.md)：B 树与哈希表，分别是索引与关联数组的底层结构。
