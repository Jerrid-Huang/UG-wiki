# Oracle 数据库及编程

Oracle 把“数据放在哪里”与“分几步处理”分开：表空间、段、区和数据块决定存储，PL/SQL（Oracle 的过程化 SQL 扩展）把集合 SQL 拆成在服务器端执行的逐行过程。本页聚焦三件事：逻辑存储与数据文件的对应、PL/SQL 的块—变量—游标—子程序模型、子程序的权限模式与触发器的时机和粒度。路线是先从模式对象落到块与文件，再看过程控制与游标，最后用权限模式与触发器把过程逻辑接入数据完整性。

!!! tip "前置与后续"
    前置：[SQL 与关系代数](sql-relational-algebra.md) 的 SQL 与视图、[存储引擎与索引](storage-index.md) 的页与数据块。后续：[事务、并发与新型架构](transactions-architectures.md) 的行锁与隔离、[Oracle 数据库应用](oracle-applications.md) 的完整案例。分工：本页只讲 Oracle 存储层级与 PL/SQL 编程，一般模型下的触发器与授权见[数据库完整性与安全性](integrity-security.md)。

## 1. Oracle 数据库的结构与模式对象

用户看到的是表、视图等模式对象，服务器负责把它们的数据放入数据文件；理解逻辑层级与物理文件的对应，才能解释扩容为何不必改表定义。

!!! abstract "定义 1.1（模式与模式对象）"
    **模式**（schema）是与数据库用户同名的对象集合，也是该用户的默认模式；对象的完整名称写作“模式名.对象名”。模式对象包括表、视图、索引、聚簇、序列（sequence）、同义词、数据库链路（database link）、存储过程（stored procedure）与函数、包（package）和触发器（trigger），分别承担存数据、逻辑表、加速查询、生成编号、对象别名、跨库访问、服务端程序与事件处理。

!!! abstract "定义 1.2（逻辑存储层级与物理文件）"
    逻辑存储层级如下，**表空间**（tablespace）是数据库之下最大的一级逻辑划分：

    $$\text{数据库} \supset \text{表空间} \supset \text{段} \supset \text{区} \supset \text{数据块}$$

    每个数据库至少有一个 SYSTEM 表空间；**段**（segment）是表空间中为对象分配的空间，由区组成，用尽时系统自动分配新区；**区**（extent）由同一数据文件内的若干连续数据块组成；**数据块**（block）是服务器分配、读取或写入的最小单位。段按用途分为数据段、索引段、回退段与临时段。物理层由数据文件、重做日志文件和控制文件组成，表空间由数据文件承载；管理员新建表空间、增删数据文件或设置默认存储位置，把不同数据分放不同表空间便于管理与备份。数据库服务器由数据库与实例构成，`SYS` 是数据字典所有者，`SYSTEM` 是常用管理用户；客户端经 Oracle Net 连接，跨库访问用数据库链路。

逻辑规则只要求区在单个数据文件内连续：一个区不能跨数据文件，而段由多个区组成，可以跨数据文件。因此给表空间增加数据文件只扩展物理容量，表与索引的定义不变。

## 2. PL/SQL 块、变量与控制流

SQL 回答要什么，PL/SQL 回答分几步做：块在服务器端执行，可用条件、循环、异常和子程序把多次客户端—服务器往返合并为一次调用。

!!! abstract "定义 2.1（PL/SQL 块与作用域）"
    PL/SQL 程序由块组成，块可以嵌套。每个块包含可选的声明部分 `DECLARE`、必需的执行部分 `BEGIN … END`（至少一条可执行语句，`NULL` 也算）和可选的异常处理部分 `EXCEPTION`，语句以分号结束。匿名块每次执行都重新编译，不能存入数据库、不能被其他块调用；命名块可独立编译并保存，包括存储过程、存储函数、触发器和包。声明部分定义的名字在本块及其嵌套块内可见。

执行部分引发的异常若在本块的 `EXCEPTION` 中没有匹配处理器，就传播到直接外层块；被穿越的块中异常点之后的语句不再执行，直到某层处理或到达调用者使语句失败。

!!! abstract "定义 2.2（数据类型、变量与属性）"
    常用标量类型有：`CHAR(n)` 定长、不足补空格，`VARCHAR2(n)` 按实际长度存储，`NUMBER(m,n)` 指定总位数与小数位，`DATE` 固定 7 字节并含年、月、日、时、分、秒，`TIMESTAMP` 可带小数秒；大对象类型中，`CLOB`、`BLOB`、`NCLOB` 存于库内，`BFILE` 指向库外操作系统文件；`BOOLEAN` 只能作 PL/SQL 变量，不能作表的列。常量用 `CONSTANT` 声明并立即初始化，`NOT NULL` 变量必须带初值；`%TYPE` 让变量与某表列同型，`%ROWTYPE` 让变量与整行同构，表结构改变时声明不必跟着改。

变量用 `:=` 或 `DEFAULT` 赋值；`SELECT … INTO` 把查询结果写入变量，要求恰好返回一行：零行引发 `NO_DATA_FOUND`，多行引发 `TOO_MANY_ROWS`。`DBMS_OUTPUT.PUT_LINE` 负责输出，在 SQL*Plus 中要先执行 `SET SERVEROUTPUT ON`。条件控制有 `IF-THEN`、`IF-THEN-ELSE` 与 `CASE`；循环有 `LOOP … END LOOP`、`WHILE … LOOP`、`FOR 变量 IN 下界..上界 LOOP` 三种，前两者须自行更新计数器，均可配合 `EXIT WHEN` 提前退出。块内还可定义局部过程或函数，只在该块内可见。

## 3. 游标与复合数据结构

查询返回多行时，`SELECT … INTO` 只能取一行，因此需要游标逐行处理。游标（cursor）是保存查询结果、供用户逐行取数的数据缓冲区，它把对集合的操作转换为对单条记录的处理。

!!! abstract "定义 3.1（显式游标、属性与带参游标）"
    显式游标在 `DECLARE` 中定义：`CURSOR 游标名 IS SELECT …;`，使用分三步：`OPEN` 打开、`FETCH` 取一行到变量、`CLOSE` 关闭。四个由系统赋值、用户只读的属性是：`%ISOPEN` 判断是否已打开；`%FOUND` 与 `%NOTFOUND` 表示最近一次 `FETCH` 是否取到行；`%ROWCOUNT` 是截至当前成功取出的行数（初值为 0）。带参数游标在声明时定义形参，`OPEN` 时传入实参；游标 FOR 循环自动完成打开、取数与关闭，循环中的变量由系统隐式声明且只在循环内可见。

!!! abstract "定理 3.1（游标遍历的终止与完备）"
    对返回 $N$ 行的显式游标，采用“先 `FETCH`、再 `EXIT WHEN %NOTFOUND`、最后处理”的循环，恰好执行 $N+1$ 次 `FETCH`，处理语句执行 $N$ 次，且每行恰好被处理一次。

??? note "证明"
    **要证**：循环在第 $N+1$ 次 `FETCH` 后退出，前 $N$ 行各被处理一次。

    **已知**：(1) 查询结果有 $N$ 行，打开后游标位于第一行之前；(2) 每次 `FETCH` 取下一行并前移，成功时 `%ROWCOUNT` 加 1、`%NOTFOUND` 为假，无行可取时 `%NOTFOUND` 为真、`%ROWCOUNT` 不变且不覆盖目标变量；(3) `EXIT WHEN` 紧跟 `FETCH`，处理语句排在退出判断之后。

    **第一步（前 $N$ 次取到行）**：由 (1)(2)，第 $k$ 次 `FETCH`（$1 \le k \le N$）取到第 $k$ 行，`%NOTFOUND` 为假，`%ROWCOUNT` 等于 $k$，循环不退出，处理语句执行。

    **第二步（第 $N+1$ 次退出）**：结果集取尽后，由 (2) 第 $N+1$ 次 `FETCH` 失败，`%NOTFOUND` 为真；由 (3) 立即退出，处理语句不执行，`%ROWCOUNT` 保持 $N$。

    **结论**：循环不重不漏地覆盖全部 $N$ 行；`EXIT WHEN` 必须先于对取回值的使用，否则第 $N+1$ 次取数后仍会再处理一次（`FETCH` 失败不覆盖目标变量）。$\square$

隐式游标由 PL/SQL 自动管理，属性写作 `SQL%ROWCOUNT`、`SQL%FOUND`、`SQL%NOTFOUND`：`%ROWCOUNT` 记录最近一条 DML 或单行查询处理的行数，`%FOUND` 与 `%NOTFOUND` 表示是否处理到行；它无需打开和关闭，也不能被 `FETCH`。游标可带锁：`SELECT … FOR UPDATE [OF 列] [NOWAIT]` 在打开时对结果行加行级排它锁，锁已被其他会话占用时 `NOWAIT` 立即报错；此后 `UPDATE … WHERE CURRENT OF 游标名` 或 `DELETE … WHERE CURRENT OF 游标名` 才能针对当前行修改，定义中缺少 `FOR UPDATE` 会报错。这种写法适合工资普调一类的逐行计算，但锁持有到事务结束，事务越长并发度越低。

!!! abstract "定义 3.2（记录、集合与动态 SQL）"
    记录类型（`RECORD`）与集合是 PL/SQL 的复合类型：记录把若干类型不同的字段组合成一个值；集合类型有三类，可变数组（`VARRAY`）有长度上限，嵌套表无预设长度但下标可不连续，两者使用前必须用构造器初始化，关联数组用字符串或整数键访问且无需初始化，但不能作表的列。集合支持 `COUNT`、`FIRST`、`LAST` 等成员方法（`LIMIT` 用于可变数组）。动态 SQL 在运行时才拼出完整语句，由 `EXECUTE IMMEDIATE` 执行，`USING` 传入绑定变量；`CREATE TABLE` 这类 DDL 不能静态写在 PL/SQL 中，只能用动态 SQL 执行。拼进语句的标识符（表名、列名）不能用绑定变量代替，只能从白名单取值；能绑定的只有值。

## 4. 存储过程、存储函数与权限模式

把反复调用的 PL/SQL 逻辑保存为命名块，客户端只需一次调用；权限模式决定块内的对象检查按谁的身份进行，是数据库端程序的安全边界。

!!! abstract "定义 4.1（存储子程序与参数模式）"
    存储过程与存储函数在首部列出参数，参数模式为 IN（默认，调用者提供并只读）、OUT（调用时传变量，执行后回填）与 IN OUT（既读又写）；调用时可用位置表示法、名称表示法（`参数名 => 值`）或混合表示法传参。存储函数必须用 `RETURN` 返回一个值，执行到 `RETURN` 立即返回，也可以直接出现在 SQL 表达式中；存储过程没有返回值，用 `BEGIN … END` 块、`CALL` 或 SQL*Plus 的 `EXECUTE` 调用。

!!! abstract "定义 4.2（定义者权限与调用者权限）"
    创建过程或函数时可用 `AUTHID DEFINER`（默认）或 `AUTHID CURRENT_USER` 指定权限模式。`AUTHID DEFINER` 下过程以创建者的权限执行，创建者须拥有过程体所引用对象的权限，而被授予 EXECUTE 权限的调用者不必拥有这些对象权限；此外 `AUTHID DEFINER` 过程内角色不生效，靠角色获得的对象权限不可用。`AUTHID CURRENT_USER` 下过程以调用者的权限执行，调用者必须拥有过程体所引用对象的权限。

!!! abstract "定理 4.1（DEFINER 过程是受控的权限放大通道）"
    设用户 $U$ 对过程 $P$ 拥有 EXECUTE 权限，$P$ 以 `AUTHID DEFINER` 创建且创建者对表 $T$ 拥有 UPDATE 权限，则即使 $U$ 对 $T$ 没有任何权限，$U$ 也能通过调用 $P$ 修改 $T$。

??? note "证明"
    **要证**：$U$ 调用 $P$ 时，$P$ 中对 $T$ 的更新能够成功执行。

    **已知**：(1) `AUTHID DEFINER` 下，过程体内的对象权限以创建者的权限为准；(2) $U$ 拥有 $P$ 的 EXECUTE 权限；(3) 创建者对 $T$ 拥有 UPDATE 权限。

    **第一步（权限检查的主体）**：调用到达 $P$ 中引用 $T$ 的语句时，由 (1) 检查的是创建者对 $T$ 的 UPDATE 权限，而不是 $U$ 的；由 (3) 该检查通过。

    **第二步（调用与效果）**：由 (2)，$U$ 可以调用 $P$；修改在服务器端执行，$U$ 没有直接写 $T$，却经 $P$ 完成了写。若 $P$ 改用 `AUTHID CURRENT_USER`，同一次调用改为检查 $U$ 对 $T$ 的权限，$U$ 无权限则失败。

    **结论**：DEFINER 过程把安全边界落在“谁被授予了 EXECUTE”上，授权时必须逐过程审查动作体；需要按调用者裁剪对象访问时，应使用 CURRENT_USER。$\square$

在自身模式下创建过程或函数需 `CREATE PROCEDURE` 权限，在其他用户模式下创建或替换需 `CREATE ANY PROCEDURE`；修改过程体不能用 ALTER，得用 `CREATE OR REPLACE` 重建，删除用 `DROP PROCEDURE` 或 `DROP FUNCTION`。

## 5. 触发器、变异表与工程边界

触发器把事件—条件—动作规则绑定到表、视图或数据库事件上，任何用户的相关更新都会自动激活它；常用于审计、补全字段、维护汇总与多表联动。

!!! abstract "定义 5.1（触发器的类型、时机与粒度）"
    触发器分三类：表上的 DML 触发器、视图上的 INSTEAD OF 触发器、DATABASE 或 SCHEMA 级触发器；表上的 DML 触发器响应 INSERT、UPDATE、DELETE，INSTEAD OF 触发器替代视图上的 DML，系统触发器响应 DDL（CREATE、ALTER、DROP）与数据库操作（LOGON、LOGOFF）。表上 DML 触发器的 `BEFORE`/`AFTER` 决定动作发生在触发语句或行之前还是之后；`FOR EACH ROW` 指定行级触发器，每条受影响的行触发一次，不加则为语句级触发器，整条语句只触发一次；`WHEN` 用于表上 DML 行级触发器的逐行过滤，为真才执行动作体，语句级触发器与 INSTEAD OF 触发器不能带 `WHEN`。行级触发器用 `:OLD.列` 访问修改前的值、`:NEW.列` 访问修改后的值：INSERT 只能访问 `:NEW`，DELETE 只能访问 `:OLD`，UPDATE 两者都可访问。INSTEAD OF 只适用于视图上的行级触发器，由动作体替代原本被拒绝的 DML。

!!! abstract "定义 5.2（复合触发器与变异表）"
    复合触发器（`COMPOUND TRIGGER`）把 BEFORE STATEMENT、BEFORE EACH ROW、AFTER EACH ROW、AFTER STATEMENT 四个计时点合并为一个对象，声明部分中的变量在同一次触发语句内的各计时块之间保持其值；它不能用 `WHEN` 过滤事件，`:NEW`、`:OLD` 也只能在行级块中使用。行级触发器查询或修改它正在触发的表会抛出 ORA-04091（变异表，mutating table）；集合约束应在行级块收集受影响的键，在 `AFTER STATEMENT` 统计后判断，用 `RAISE_APPLICATION_ERROR` 中止语句，而 `DBMS_OUTPUT.PUT_LINE` 只写输出缓冲，不能阻止提交。

触发器可用 `ALTER TRIGGER 名 DISABLE` 或 `ALTER TABLE 表 DISABLE ALL TRIGGERS` 禁用，用对应的 `ENABLE` 重新启用；替换定义用 `CREATE OR REPLACE TRIGGER`，删除用 `DROP TRIGGER`。

## 例题

!!! example "例 4.1（存储过程、游标与 OUT 参数）"
    设 `emp(empno, ename, job, sal, deptno)`，`empno` 为主键、`sal` 与 `deptno` 均非空。编写 Oracle PL/SQL 存储过程 `dept_salary`：输入部门号 `p_deptno`，用显式游标遍历该部门职员的 `sal`，把工资总和与人数写入两个 OUT 参数；若该部门没有职员则抛出 `NO_DATA_FOUND`。说明为什么不能只依赖 `SELECT SUM(sal), COUNT(*) INTO …` 的异常来判空。

    ??? note "解答"
        用显式游标逐行累加，循环结束后按 `p_count` 判断是否存在该部门；计数为 0 时主动 `RAISE NO_DATA_FOUND`。聚合查询在没有匹配行时仍返回一行，`SUM` 为 NULL，`SELECT … INTO` 不会抛 `NO_DATA_FOUND`，所以必须显式判断。Oracle PL/SQL 过程如下：

        ```sql
        CREATE OR REPLACE PROCEDURE dept_salary (
            p_deptno IN  emp.deptno%TYPE,
            p_sum    OUT NUMBER,
            p_count  OUT NUMBER
        ) AS
            CURSOR c_emp IS
                SELECT sal FROM emp WHERE deptno = p_deptno;
            v_sal emp.sal%TYPE;
        BEGIN
            p_sum := 0;
            p_count := 0;
            OPEN c_emp;
            LOOP
                FETCH c_emp INTO v_sal;
                EXIT WHEN c_emp%NOTFOUND;
                p_sum := p_sum + v_sal;
                p_count := p_count + 1;
            END LOOP;
            CLOSE c_emp;
            IF p_count = 0 THEN
                RAISE NO_DATA_FOUND;
            END IF;
        END dept_salary;
        ```

        调用时 OUT 参数必须传变量，不能传常量或表达式。若把循环改成游标 FOR 循环，打开、取数、关闭与退出判断都由系统完成。

!!! example "例 5.1（限制部门人数的复合触发器）"
    设 `emp(empno, ename, job, sal, deptno)`，`empno` 为主键、`deptno` 非空。要求每个部门的职员数不超过 90，为什么行级触发器里不能直接 `SELECT COUNT(*) FROM emp` 统计本部门？用复合触发器写出方案，并说明四个计时点各自适合做什么。

    ??? note "解答"
        行级触发器只看到当前行，语句尚未处理完其余行；而且 Oracle 不允许它用 SQL 查询正在被修改的表，否则报 ORA-04091。复合触发器在 `BEFORE EACH ROW` 记录受影响的部门键，在 `AFTER STATEMENT` 统一计数并抛错。

        ```sql
        CREATE OR REPLACE TRIGGER dept_limit
        FOR INSERT OR UPDATE OF deptno ON emp
        COMPOUND TRIGGER
            TYPE t_depts IS TABLE OF PLS_INTEGER INDEX BY VARCHAR2(20);
            v_depts t_depts;
            v_dept  VARCHAR2(20);
            v_num   NUMBER;
            BEFORE EACH ROW IS
            BEGIN
                v_depts(TO_CHAR(:NEW.deptno)) := 1;
            END BEFORE EACH ROW;
            AFTER STATEMENT IS
            BEGIN
                v_dept := v_depts.FIRST;
                WHILE v_dept IS NOT NULL LOOP
                    SELECT COUNT(*) INTO v_num
                    FROM emp WHERE deptno = TO_NUMBER(v_dept);
                    IF v_num > 90 THEN
                        RAISE_APPLICATION_ERROR(-20001,
                            '部门 ' || v_dept || ' 人数超过 90');
                    END IF;
                    v_dept := v_depts.NEXT(v_dept);
                END LOOP;
            END AFTER STATEMENT;
        END dept_limit;
        ```

        `AFTER STATEMENT` 才有整条语句生效后的完整计数；若一次 INSERT 涉及多个部门，关联数组按键去重并逐个检查，不会只检查最后一个部门。DELETE 只会减少人数，不需要检查。`RAISE_APPLICATION_ERROR` 中止语句并回滚该语句的修改，`DBMS_OUTPUT.PUT_LINE` 不会。四个计时点：`BEFORE STATEMENT` 做初始化，`BEFORE EACH ROW` 保存 `:NEW` 值或做单行校验，`AFTER EACH ROW` 补记日志，`AFTER STATEMENT` 做整批汇总与集合约束检查。

## 习题

1. 说明 Oracle 的逻辑存储层级，并解释：为什么一个区不能跨数据文件，而一个表的数据却可能落在多个数据文件上？给表空间增加数据文件时，需要修改表的定义吗？
2. 某显式游标 `c` 查询返回 5 行。循环体写成 `FETCH … INTO …; EXIT WHEN c%NOTFOUND; 处理;`，问循环结束时 `c%ROWCOUNT` 的值、`FETCH` 的执行次数与处理语句的执行次数；若把 `EXIT WHEN` 移到处理语句之后会有什么后果？

??? note "习题答案"
    **1.** 层级为数据库、表空间、段、区、数据块。区由若干连续数据块组成且只能存在于一个数据文件，这是逻辑分配单位的定义；段由多个区组成，而同一表空间可以承载在多个数据文件上，所以一个新分配的区可以落在另一个文件，表（数据段）自然可以跨文件。增加数据文件只扩展表空间的物理容量，不需要改表定义，这正是逻辑结构与物理结构分离的好处。

    **2.** `c%ROWCOUNT` 为 5，`FETCH` 执行 6 次，处理语句执行 5 次。第 6 次 `FETCH` 取不到行，`%NOTFOUND` 为真后退出，`%ROWCOUNT` 只统计成功取到的行。若把退出判断移到处理语句之后，第 6 次失败后仍会再执行一次处理；`FETCH` 失败不覆盖目标变量，所以处理的是上一行的值，处理次数变成 6，可能重复写入或重复统计。

## 相关页面

- 先修：[SQL 与关系代数](sql-relational-algebra.md)（关系代数、SQL 与视图定义）、[存储引擎与索引](storage-index.md)（页、数据块与索引结构）。
- 后续：[Oracle 数据库应用](oracle-applications.md)（两个完整应用案例）、[事务、并发与新型架构](transactions-architectures.md)（行锁与隔离）。
- 相关：[数据库完整性与安全性](integrity-security.md)（一般模型下的触发器与授权，与本页的 PL/SQL 触发器、AUTHID 对照）。
