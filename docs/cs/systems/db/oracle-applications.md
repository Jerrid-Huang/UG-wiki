# Oracle 数据库应用

数据库设计完成之后，真正要回答的是：这些表怎样运行在一个可维护的系统里？一个数据库应用把需求变成 E-R 图，把 E-R 图变成表与约束，把反复出现的业务动作和完整性检查放进存储过程与触发器，再由客户端通过连接调用它们。本页以两个 Oracle 11g 应用为例——C# 编写的学生成绩管理系统和 PHP 编写的新闻发布后台——串起开发流程、模式设计、数据库端编程、层次栏目、BLOB 与事务边界。

!!! tip "前置与后续"
    前置：[数据库设计与规范化](design-normalization.md) 的 E-R 图与关系模式转换，[关系模型与查询](relational-model.md) 与 [SQL 与关系代数](sql-relational-algebra.md) 的主码、外码与 DDL，[数据库完整性与安全性](integrity-security.md) 的触发器与授权。后续：[事务、并发与新型架构](transactions-architectures.md) 的提交与回滚语义，[数据库恢复技术](recovery.md) 的日志；想了解底层支撑可看 [操作系统](../os/index.md) 与 [数据结构](../../ds/index.md)。

## 1. 从需求到可运行系统

数据库应用系统不只是若干张表的集合：服务器端的数据库负责数据存储、约束、存储过程与触发器，客户机端的程序负责界面、业务逻辑与连接管理。本页两个系统都采用客户机/服务器模式，学生成绩管理系统用 C# 和 Oracle 11g，新闻后台用 PHP 和 Oracle 11g。

!!! abstract "定义 1.1（数据库应用系统的开发过程）"
    开发分五个阶段：① 需求分析，确定功能需求与性能需求；② 划分功能模块并做数据库结构设计，包括概念结构、逻辑结构与必要的物理、安全、完整性考虑；③ 建立数据库并创建数据库连接；④ 应用程序设计与编码，实现界面与业务；⑤ 装入数据、测试与维护。前一阶段的产物是后一阶段的输入。

!!! abstract "定义 1.2（数据库连接）"
    数据库连接是客户程序与数据库服务器之间的会话。客户端用数据库名、用户名和口令建立连接，之后的 SQL 都在这个会话中执行；.NET 的 Oracle 驱动用 `OracleConnection` 打开连接，PHP 的 OCI8 用 `OCILogon` 或 `OCIPLogon` 打开连接。

| 阶段 | 关键产物 | 两个系统中的落点 |
| :--- | :--- | :--- |
| 需求分析 | 用户角色、功能与性能清单 | 三类用户及其权限；三个后台管理模块 |
| 结构与设计 | E-R 图、关系模式、约束 | 五张基本表；栏目表、用户组与权限表 |
| 建库与连接 | DDL、连接类或封装类 | `CREATE TABLE`；`database.cs` 与 `func.php` |
| 应用编码 | 界面、查询与更新逻辑 | 登录、学生信息管理；新闻提交与审核 |
| 测试维护 | 测试用例、运行数据 | 管理员建学生账号并登录验证 |

下面的命题说明为什么约束不能只写在客户端，它决定了后文所有触发器与存储过程的位置。

!!! abstract "命题 1.1（应用层校验不能替代数据库约束）"
    设同一数据库被两个以上相互独立的客户端或批处理通道写入；若完整性规则只在其中一个客户端的程序代码里检查，数据库本身没有声明相应的约束、触发器或权限，则存在一条执行路径使数据库进入违反规则的状态。

??? note "证明"
    **要证**：在该设定下，存在一条提交序列留下违反约束的数据库状态。

    **已知**：(1) 通道 $A$ 在写入前检查规则，通道 $B$ 不检查；(2) 数据库端没有为规则声明主码、外码、CHECK 或触发器；(3) 两个通道都能独立提交写入。

    **第一步**：让通道 $B$ 提交一个违反规则的元组。由 (2)，数据库没有可回退的约束定义；由 (3)，这次提交不被 $A$ 的代码拦截，只能成功。

    **第二步**：这个状态不会自动消失。之后即使 $A$ 读出它，也最多在应用层报错，而数据库已经接受；下一个合法的 $A$ 提交仍与那个坏元组共存。

    **结论**：要覆盖所有写入通道，规则必须下沉到数据库端（约束、触发器、存储过程或权限），这正是应用系统把完整性控制放进数据库层的原因。$\square$

## 2. 学生成绩管理系统：模式与约束

学生成绩管理面向系统管理员、教师和学生三类用户：管理员查询、增加和删除学生、教师、课程的基本信息；教师查询学生、课程和选课信息；学生只能查询个人信息、全部课程和个人选课信息。概念结构中，学生与课程通过选课形成多对多联系，教师与课程按 1:1 授课处理；转换成关系模式后得到五张表。系统功能可划分为用户登录、用户信息管理、学生个人信息管理、选课信息管理、课程信息管理五个模块，登录成功后按 `userinfo.type` 转向不同界面。

!!! abstract "定义 2.1（学生成绩库的五表模式）"
    `student(sno, sname, ssex, sbirthday, sclass)`、`teacher(tno, tname, tsex, tbirthday, prof, depart)`、`course(cno, cname, tno)`、`score(sno, cno, grade)`、`userinfo(userid, password, type)`。主码分别是 sno、tno、cno、(sno, cno)、userid；course.tno 引用 teacher.tno，score 的两列分别引用 student.sno 与 course.cno，student.sno 还引用 userinfo.userid。score.grade 的合法范围是 0 到 100。

把模式落成 Oracle DDL 时，主码、外码与 CHECK 都写进建表语句。学生表把登录账号与学籍绑定在同一主码上，并用 `ON DELETE CASCADE` 让删账号时自动删学籍；反过来删学籍不会删账号，这一点需要在应用层或另一个触发器中显式处理。

```sql
CREATE TABLE student (
    sno       VARCHAR2(20) NOT NULL,
    sname     VARCHAR2(20) NOT NULL,
    ssex      VARCHAR2(4),
    sbirthday DATE,
    sclass    VARCHAR2(25),
    CONSTRAINT student_pk PRIMARY KEY (sno),
    CONSTRAINT student_ck_sex CHECK (ssex IN ('男', '女')),
    CONSTRAINT student_fk_user FOREIGN KEY (sno)
        REFERENCES userinfo (userid) ON DELETE CASCADE
);
```

课程表的 tno 若要真正保证教师与课程 1:1，还需在 tno 上加 UNIQUE，否则外码只保证“授课教师存在”，仍允许一位教师教多门课。约束不是注释：主码、外码与 CHECK 都会在每条 DML 上由数据库自动检查。

客户端程序把用户管理与学籍维护绑在一起：登录时把 userinfo 读入 DataTable，逐行比对学号或工号与口令，再按 type 取值转向管理员、学生或教师界面；新增学生时先向 userinfo 写入默认口令和 stu 类型，再向 student 写学籍；删除学生时只删 userinfo，学籍由外键级联删除。这也说明 student.sno 与 userinfo.userid 为什么必须保持 1:1。

## 3. 存储过程与触发器

学生插入、成绩录入、班级人数限制等操作会在客户端反复出现。把 SQL 分散写在每个窗口里，既重复又容易漏检；Oracle 的存储过程把 PL/SQL 块存进数据字典由服务端执行，触发器把检查绑定到表的 INSERT、UPDATE、DELETE 事件上，客户端仍然只发一条 DML 或一次过程调用。

!!! abstract "定义 3.1（存储过程）"
    存储过程是存于数据库中的命名 PL/SQL 块，可声明输入、输出参数，由客户端或另一个 PL/SQL 块调用。下面把插入学生信息的动作封装成过程：客户端只对过程名传参，不必重复书写列清单，表结构变化时也只需修改过程。

```sql
CREATE OR REPLACE PROCEDURE ins_student (
    p_sno   student.sno%TYPE,
    p_name  student.sname%TYPE,
    p_sex   student.ssex%TYPE,
    p_birth student.sbirthday%TYPE,
    p_class student.sclass%TYPE
) AS
BEGIN
    INSERT INTO student (sno, sname, ssex, sbirthday, sclass)
    VALUES (p_sno, p_name, p_sex, p_birth, p_class);
END ins_student;
```

!!! abstract "定义 3.2（触发器与复合触发器）"
    触发器是定义在表上的事件—条件—动作规则。`FOR EACH ROW` 的行级触发器每条受影响的行激活一次，用 `:NEW`、`:OLD` 引用修改前后的行；不加该子句的语句级触发器每条语句激活一次。Oracle 11g 的**复合触发器**（compound trigger）允许在同一个对象里定义 BEFORE EACH ROW、AFTER STATEMENT 等时点，把行级信息和语句级判定组合起来。

成绩限制是一个典型例子。若只能靠触发器检查 0 到 100 的范围，要特别注意“提示”不等于“拒绝”。

!!! abstract "命题 3.1（输出缓冲不能代替异常来拒绝非法成绩）"
    若成绩触发器只在 `:NEW.grade < 0` 或 `:NEW.grade > 100` 时调用 `DBMS_OUTPUT.PUT_LINE`，而不抛出异常，则对应的 INSERT 或 UPDATE 仍会成功，非法成绩可以留在 score 表中。

??? note "证明"
    **要证**：仅把错误信息写入输出缓冲，不改变语句的成功与否。

    **已知**：(1) 触发器在 score 的插入或更新后逐行执行；(2) 违反范围时动作体只调用 `DBMS_OUTPUT.PUT_LINE`；(3) 该调用不向调用者抛出异常。

    **第一步**：由 (2)(3)，触发器的动作体正常结束，Oracle 没有收到错误信号，继续完成当前行与后续行的写入。

    **第二步**：由 (1)，写入已经发生；输出缓冲里的文本只在会话取回时显示，不参与事务裁决，也不会阻止提交。

    **结论**：要拒绝非法成绩，触发器必须用 `RAISE_APPLICATION_ERROR` 抛出异常，使语句中止并回滚该语句；更声明式的做法是直接在表上写 CHECK 约束。$\square$

```sql
CREATE OR REPLACE TRIGGER grade_change
AFTER INSERT OR UPDATE OF grade ON score
FOR EACH ROW
BEGIN
    IF :NEW.grade < 0 OR :NEW.grade > 100 THEN
        RAISE_APPLICATION_ERROR(-20001, '成绩必须在 0 到 100 之间');
    END IF;
END;
```

!!! abstract "命题 3.2（集合约束必须在语句级时点检查）"
    若要求每条语句执行后每个班的学生数都不超过 40，而一次 INSERT 或 UPDATE 可以影响多行，则仅靠 `FOR EACH ROW` 触发器读取 `:NEW` 无法保证该约束；必须在语句结束后的时点统计整个班，才能得到语句生效后的计数。

??? note "证明"
    **要证**：单行时点不能判定语句后的班级总人数，而语句级时点可以。

    **已知**：(1) 行级触发器每处理一行激活一次，此时同一条语句尚未影响其余行；(2) Oracle 不允许行级触发器查询自己所在的 mutating 表，否则抛出 ORA-04091；(3) 复合触发器的 AFTER STATEMENT 在整条语句所有行处理完后执行。

    **第一步**：设某班原有 39 人，一条 INSERT 一次加入两人。第一行写入后行级触发器若看到 40 人并放行，第二行写入后总数变成 41 人；逐行判断只看当前的部分结果，看不到语句结束后的总数。

    **第二步**：想在某一行触发器里直接 `SELECT COUNT(*)` 补救也行不通：由 (2)，触发器所在表正在变，查询被 mutating 表限制拒绝；即便换个时点，也仍会漏掉后续行。

    **第三步**：由 (3)，把班号在 BEFORE EACH ROW 记下，在 AFTER STATEMENT 执行 `SELECT COUNT(*)`，此时全部插入已经生效，得到的是语句结束后的真实人数，超过 40 就抛错。

    **结论**：集合约束需要语句级观察；复合触发器把“逐行采集”和“语句后判定”分开，才同时拿到 `:NEW` 的值与完整的计数。$\square$

```sql
CREATE OR REPLACE TRIGGER st_limit
FOR INSERT OR UPDATE ON student
COMPOUND TRIGGER
    v_sclass student.sclass%TYPE;
    v_num    NUMBER;
    BEFORE EACH ROW IS
    BEGIN
        v_sclass := :NEW.sclass;
    END BEFORE EACH ROW;
    AFTER STATEMENT IS
    BEGIN
        SELECT COUNT(*) INTO v_num FROM student WHERE sclass = v_sclass;
        IF v_num > 40 THEN
            RAISE_APPLICATION_ERROR(-20000, '班级 ' || v_sclass || ' 人数超过 40');
        END IF;
    END AFTER STATEMENT;
END st_limit;
```

上例只用一个标量保存班号，一条语句若向多个班插入学生，最终只能检查最后碰到的那一个班号；例 3.1 给出按集合去重的修复版本。

## 4. 新闻发布后台：栏目树、权限与 BLOB

新闻后台功能分用户管理、新闻栏目管理和新闻内容管理三块；栏目管理与内容管理执行前先由用户管理模块判断当前用户权限。栏目管理包括增加同层栏目、为栏目增加下级、修改与删除栏目；新闻内容管理包括提交、修改、删除与审核发布。栏目按层次分级，每个栏目只有一个父栏目、可以有多个子栏目；新闻提交后经审核，只有通过审核的新闻才能在前台显示。系统需要五张表：t_groups、t_users、t_operations、t_sections、t_news。

!!! abstract "定义 4.1（新闻后台的五表模式）"
    `t_groups(group_id, group_name, section_right, operate_right, description)`、`t_users(user_id, login_name, password, group_id, real_name, email, section_right, operate_right)`、`t_operations(operation_id, operation_name, operation_description)`、`t_sections(section_id, section_name, parent_id, description, img, tabindex, visible)`、`t_news(news_id, title, contents, section_id, pub_date, author, audit_user, audit_statues, pub_statues, click)`。主键均由序列取 nextval；t_news.contents 为 BLOB；t_sections.parent_id 为 0 或 NULL 表示顶级栏目，visible 取 0/1；操作权限分为新闻管理、新闻审核、栏目管理、用户管理和日志管理。

!!! abstract "定义 4.2（栏目树的邻接表表示）"
    用表自身的 parent_id 列表示父子关系：每个栏目至多一个父栏目，parent_id 为 0 或 NULL 的是根，这种表示称为**邻接表**。页面读出全部栏目并按 parent_id、tabindex 排序，把每行拼成“标识/名称/层级/父标识”，再从根递归展开：对节点输出链接，并以层级加一、父标识等于当前节点为条件继续查找子栏目。

!!! abstract "命题 4.1（栏目树递归遍历的完备性）"
    设 t_sections 中每个栏目至多有一个父栏目，且父引用无环；从根（parent_id 为 0 或 NULL）开始，按层级加一、父标识匹配当前节点递归展开。则该过程恰好输出树中每个栏目一次，且父栏目先于其子栏目输出。

??? note "证明"
    **要证**：树中每个栏目被输出恰好一次，输出顺序满足父先于子。

    **已知**：(1) 每个非根节点恰有一个父节点；(2) 根节点的 parent_id 为 0 或 NULL；(3) 递归从根开始，访问一个节点后枚举其子节点并继续。

    **第一步（可达）**：从任意节点沿父指针上行，因节点有限且无环，必在有限步到达某个根；所以该节点从根出发按“枚举子节点”可到达。

    **第二步（不重不漏）**：父节点唯一保证该节点只出现在其父节点的子节点列表里一次；根只出现一次；因此每个节点在遍历中恰被访问一次。递归先输出自身再展开子节点，所以父先于子。

    **结论**：在“至多一个父、无环”的前提下，递归树遍历完备且无重复。若父引用成环，从根出发会漏掉环上节点，所以 parent_id 应指向已存在栏目，并禁止把栏目挂到自身或后代。$\square$

!!! abstract "定义 4.3（用户组与用户级权限）"
    用户隶属于用户组，用户组拥有默认权限，组内用户默认继承这些权限；管理员还可以给单个用户追加权限。表中用 `section_right`、`operate_right` 以逗号分隔的文本保存栏目标识与操作权限清单。若记 $R(g)$ 为组权限、$R(u)$ 为用户单独追加的权限，则有效权限为

    $$R_{\text{eff}}(u) = R(g(u)) \cup R(u)$$

    这种逗号拼接的存法便于直接输出，但无法用外码保证清单里的标识都存在，也难以按权限列建索引做关系查询；若要频繁按权限过滤，通常拆成用户组权限、用户权限两张关联表。

!!! abstract "定义 4.4（BLOB 定位器与提交）"
    新闻正文包含图片等多媒体信息，用 BLOB 存储。Oracle 的大对象列保存**定位器**（locator），真实数据可以放在行外。插入时先用 `EMPTY_BLOB()` 生成空定位器，用 `RETURNING contents INTO :contents` 取回定位器，绑定为 `OCI_D_LOB` 后执行，再调用定位器的 `save` 写入正文。

```php
$blob = OCINewDescriptor($conn, OCI_D_LOB);
$sql = "INSERT INTO t_news
        (news_id, title, contents, section_id, pub_date, author,
         audit_user, audit_statues, pub_statues, click)
        VALUES (:news_id, :title, EMPTY_BLOB(), :section_id, :pub_date,
                :author, :audit_user, '未审核', '正常', 0)
        RETURNING contents INTO :contents";
$stmt = OCIParse($conn, $sql);
OCIBindByName($stmt, ':contents', $blob, -1, OCI_B_LOB);
OCIExecute($stmt, OCI_DEFAULT);
if (!$blob->save($content)) {
    OCIRollback($conn);
    echo '请上传新闻内容!';
    exit;
}
OCICommit($conn);
```

!!! abstract "命题 4.2（BLOB 写入必须与插入同事务）"
    若插入新闻行（分配定位器）、写入 BLOB 内容与提交不在同一事务中，则会出现只有空正文的新闻，或内容已经写入但新闻回滚消失的状态；三者必须在同一事务中完成，失败时整体回滚。

??? note "证明"
    **要证**：非单一事务存在不合法中间态，单一事务可排除。

    **已知**：(1) `EMPTY_BLOB()` 只为新行分配空定位器，正文由后续 `save` 写入；(2) Oracle 的 DML 修改在提交前只对本会话可见，提交后才持久；(3) 数据库提供原子提交与回滚。

    **第一步**：若插入后立即提交而 `save` 失败，新闻行已有标题与空 contents，读端看到一条正文为空的新闻，业务上不完整。

    **第二步**：若 `save` 成功但不提交，随后会话断开或回滚，新闻行与正文一起消失；若在这之前另有事务提交，也看不到该新闻。

    **第三步**：把插入、`save`、提交放进同一事务，回滚会撤销插入与 LOB 写入，提交则同时使二者可见，中间状态不对其它事务暴露。

    **结论**：BLOB 的两段写入必须包在一个事务里，失败分支回滚，成功后统一提交；这与“先插账号再插学籍”的双表写入是同一原则。$\square$

## 5. 应用层连接、事务与工程要点

数据库端的模式与程序就绪后，客户端要连进来。两种技术栈的访问方式不同，但边界相同：连接管会话，事务管一组 DML 的原子提交，参数化管输入进入 SQL 的方式。

!!! abstract "定义 5.1（数据库连接与会话事务边界）"
    数据库连接是客户端到数据库服务器的一个会话，带用户名、口令与数据库名；会话中的第一条 DML 隐式开启事务，直到 COMMIT 或 ROLLBACK 结束。Oracle 中未提交的修改在会话断开时回滚，提交后修改才持久并对其它会话可见；.NET 的 `OracleConnection`/`OracleCommand` 与 PHP 的 OCI8 只是驱动这条规则，不能替应用决定一组语句该不该在同一事务里。

C# 端用单例连接类封装连接：构造函数建立并打开 `OracleConnection`，各窗口通过静态实例取同一个连接。PHP 端把所有数据库访问收进 `func.php`：`db_logon` 用 `OCIPLogon` 建立连接，`db_query` 依次调用 `OCIParse`、`OCIDefineByName`、`OCIExecute`、`OCIFetchInto` 把结果填成二维数组并支持 start/end 分页，`db_change` 执行 INSERT、UPDATE、DELETE 并返回受影响行数，`db_insert`、`db_update`、`db_delete` 基于它封装，`db_commit`、`db_rollback`、`db_logoff` 分别提交、回滚和断开。文件被包含时自动实例化并连接，使页面只需调用方法。

```csharp
using System.Data.OracleClient;

public sealed class Database
{
    public static readonly Database DbCon = new Database();
    private readonly OracleConnection conn;

    private Database()
    {
        string cs = "Data Source=XE;User Id=app;Password=***";
        conn = new OracleConnection(cs);
        conn.Open();
    }

    public OracleConnection Connection => conn;
}
```

```php
$cla = new c_ora_db;   // func.php 被包含时已调用 db_logon()
$rows = $cla->db_query(
    'SELECT section_id, section_name FROM t_sections WHERE parent_id = 0 ORDER BY tabindex'
);
$cla->db_insert('INSERT INTO t_sections(section_id, section_name, parent_id, tabindex, visible) '
    . 'VALUES (section_seq.NEXTVAL, ''通知公告'', 0, 1, 1)');
$cla->db_commit();
```

!!! abstract "命题 5.1（跨表写入的事务原子性）"
    若一次业务操作需要向两张表各写一行（例如先向 userinfo 写账号，再向 student 写学籍），且两条语句不在同一事务中、失败时没有补偿，则存在第二条语句失败而第一条已经提交的状态，留下没有学籍的账号（或反过来留下无法登录的学籍）。

??? note "证明"
    **要证**：在无事务包裹时存在只完成一部分的最终状态。

    **已知**：(1) 操作先写表 $A$，后写表 $B$；(2) 两条语句各自提交或由驱动自动提交；(3) 第二条可能因主码冲突、约束违例或网络故障失败。

    **第一步**：让第一条成功并提交，第二条失败。没有回滚点覆盖第一条，第一条的结果保留。

    **第二步**：最终状态只有 $A$ 中的行。若 $A$ 是账号、$B$ 是学籍，这个账号能登录但不能选课；若反序且 $B$ 的外码引用 $A$，第二条甚至无法先执行，说明写入顺序受外键约束。

    **第三步**：把两条语句放进一个事务，或封装进一个服务端存储过程统一提交与回滚，第二条失败就撤销第一条；两条都成功才提交。

    **结论**：跨表业务必须在同一事务中完成，或者把组合操作封装进存储过程并由数据库保证原子性；“写入顺序正确”不能替代回滚边界。$\square$

工程上还要守几条线：

- **输入进入 SQL 的方式**：拼接字符串会把用户输入变成语法，应使用绑定变量；表名、列名等标识符不能绑定，只能用白名单枚举。
- **口令与敏感数据**：登录查询只取匹配的一行并参数化，不要整表读到客户端逐行比对；口令应保存加盐哈希，连接串放配置而不是源码。
- **异常与回滚**：触发器用 `RAISE_APPLICATION_ERROR`，应用在事务失败时显式回滚；不要把数据库错误原文直接返回前端。
- **索引与授权**：为外码列和 `t_sections(parent_id, tabindex)` 建索引；用角色、视图与最小授权代替把表权限直接给每个用户。

## 例题

!!! example "例 2.1（选课表的约束选择）"
    为 score 表补写 Oracle DDL 的主码、外码与成绩 CHECK，并说明：为什么主码必须写成表级约束？若 score.sno 采用 `ON DELETE CASCADE`、course.cno 采用 `ON DELETE NO ACTION`，删学生与删课程分别会发生什么？

    ??? note "解答"
        score 的主码是 (sno, cno) 两个属性的组合，列级 PRIMARY KEY 只能声明单列，因此必须写表级约束。可写为：

        ```sql
        CREATE TABLE score (
            sno   VARCHAR2(20) NOT NULL,
            cno   VARCHAR2(20) NOT NULL,
            grade NUMBER(5,1),
            CONSTRAINT score_pk PRIMARY KEY (sno, cno),
            CONSTRAINT score_fk_student FOREIGN KEY (sno)
                REFERENCES student (sno) ON DELETE CASCADE,
            CONSTRAINT score_fk_course FOREIGN KEY (cno)
                REFERENCES course (cno) ON DELETE NO ACTION,
            CONSTRAINT score_ck_grade CHECK (grade BETWEEN 0 AND 100)
        );
        ```

        删除学生时，score 中该学生的所有选课行随外码级联删除；删除课程时，只要还有 score 引用它，语句就被拒绝，必须先删相应选课行。CHECK 对空值不报错，因此成绩尚未录入时可以留空。

!!! example "例 3.1（复合触发器检查所有受影响的班级）"
    第 3 节的 `st_limit` 用一个标量保存班号。若一条语句向多个班级插入学生，会漏检哪些班级？把触发器改为检查语句中出现的所有班级。

    ??? note "解答"
        `v_sclass` 是标量，BEFORE EACH ROW 每行覆盖一次；AFTER STATEMENT 只统计最后一个班号，其它班级即使超过 40 人也不会被拒绝。用索引表保存批内出现的班号并在语句末逐个计数：

        ```sql
        CREATE OR REPLACE TRIGGER st_limit
        FOR INSERT OR UPDATE OF sclass ON student
        COMPOUND TRIGGER
            TYPE t_class_set IS TABLE OF PLS_INTEGER INDEX BY VARCHAR2(25);
            v_classes t_class_set;
            BEFORE EACH ROW IS
            BEGIN
                v_classes(:NEW.sclass) := 1;
            END BEFORE EACH ROW;
            AFTER STATEMENT IS
                v_class VARCHAR2(25);
                v_num   NUMBER;
            BEGIN
                v_class := v_classes.FIRST;
                WHILE v_class IS NOT NULL LOOP
                    SELECT COUNT(*) INTO v_num FROM student WHERE sclass = v_class;
                    IF v_num > 40 THEN
                        RAISE_APPLICATION_ERROR(-20000,
                            '班级 ' || v_class || ' 人数超过 40');
                    END IF;
                    v_class := v_classes.NEXT(v_class);
                END LOOP;
            END AFTER STATEMENT;
        END st_limit;
        ```

        索引表按字符串键自动去重；UPDATE 把学生从一个班移到另一个班时，新班被记录，旧班人数只会减少，不会因此超限。

!!! example "例 4.1（栏目子树的层次查询）"
    不用 PHP 递归，直接用 Oracle 的层次查询列出 `section_id = :root_id` 的栏目及其全部后代，并按显示顺序输出。写出 SQL 并解释 `PRIOR` 的指向。

    ??? note "解答"
        ```sql
        SELECT section_id, section_name, LEVEL AS lvl,
               SYS_CONNECT_BY_PATH(section_name, '/') AS path
        FROM t_sections
        START WITH section_id = :root_id
        CONNECT BY PRIOR section_id = parent_id
        ORDER SIBLINGS BY tabindex;
        ```

        `START WITH` 指定根行；`CONNECT BY PRIOR section_id = parent_id` 表示父行的 section_id 等于子行的 parent_id，因此每一行挂到自己的父行下。`LEVEL` 是层级，`SYS_CONNECT_BY_PATH` 给出从根到当前节点的路径，`ORDER SIBLINGS BY` 保证同一父节点下的孩子按 tabindex 排序。若历史数据可能存在环，在 `CONNECT BY` 上加 `NOCYCLE` 防止无限展开，再用 `CONNECT_BY_ISYCLE` 标出成环行。

## 习题

!!! question "习题 1"
    写出 Oracle 数据库应用开发的五个阶段，并把它们与两个案例中的具体产物对应起来。

!!! question "习题 2"
    为公司人事管理设计数据库：部门（名称、编号、负责人编号、电话），员工（姓名、编号、联系电话、地址、身份证号、薪水、入职日期、部门编号），奖惩（奖惩日期、内容、部门）。要求人事经理可对员工与奖惩信息增删改，其他人员只能查询；能按姓名查某员工全部信息与奖惩、按不同条件查员工、查某时间段奖惩、按部门查员工并给指定员工加薪。给出关系模式、授权、存储过程与触发器方案。

!!! question "习题 3"
    新闻后台中，某用户属于用户组 G，组默认拥有新闻管理和栏目管理权限，管理员另给该用户新闻审核权限。写出有效权限集合，说明用逗号分隔字符串保存权限的两个问题；若新闻提交先 `EMPTY_BLOB()` 插入、再 `save`、最后 `OCICommit`，哪一步失败会留下什么状态，应如何组织事务？

??? note "习题答案"
    1. 五个阶段是需求分析、模块划分与数据库结构设计、建立数据库与连接、应用程序设计与编码、装入数据与测试维护。对应产物：学生系统先确定管理员/教师/学生三类权限与五张表，再写 `student`、`score` 等 DDL 与 `database.cs`，最后实现登录和学生信息管理并测试；新闻后台先确定三个模块与五类操作权限，再建五张表，编写 `func.php` 的连接与查询封装，最后实现栏目树与新闻提交。

    2. 关系模式为 department(deptno, dname, manager_empno, phone)、employee(empno, ename, phone, address, idcard, salary, hiredate, deptno)、reward(empno, reward_date, content, deptno)。department 与 employee 互相引用，先建两表再用 ALTER TABLE 添加负责人外码；idcard 加 UNIQUE，salary 加 CHECK。核心 DDL 如下：

       ```sql
       CREATE TABLE department (
           deptno        NUMBER(6) PRIMARY KEY,
           dname         VARCHAR2(40) NOT NULL,
           manager_empno NUMBER(6),
           phone         VARCHAR2(20)
       );
       CREATE TABLE employee (
           empno    NUMBER(6) PRIMARY KEY,
           ename    VARCHAR2(40) NOT NULL,
           phone    VARCHAR2(20),
           address  VARCHAR2(100),
           idcard   CHAR(18) UNIQUE NOT NULL,
           salary   NUMBER(10,2) NOT NULL CHECK (salary > 0),
           hiredate DATE NOT NULL,
           deptno   NUMBER(6) NOT NULL,
           CONSTRAINT emp_fk_dept FOREIGN KEY (deptno) REFERENCES department(deptno)
       );
       CREATE TABLE reward (
           empno       NUMBER(6),
           reward_date DATE,
           content     VARCHAR2(200) NOT NULL,
           deptno      NUMBER(6),
           CONSTRAINT reward_pk PRIMARY KEY (empno, reward_date),
           CONSTRAINT reward_fk_emp FOREIGN KEY (empno) REFERENCES employee(empno),
           CONSTRAINT reward_fk_dept FOREIGN KEY (deptno) REFERENCES department(deptno)
       );
       ALTER TABLE department ADD CONSTRAINT dept_fk_mgr
           FOREIGN KEY (manager_empno) REFERENCES employee(empno);
       ```

       权限用两个角色控制：hr_manager 拥有 employee、reward、department 的 SELECT、INSERT、UPDATE、DELETE 以及加薪过程的 EXECUTE；hr_query 只有各表的 SELECT（或只暴露去掉身份证号与薪水的视图）。人事经理授 hr_manager，其他人员授 hr_query。查询按姓名、时间段、部门写成带绑定变量的 SELECT。加薪用过程执行，并在 employee 的薪水上建 BEFORE UPDATE 触发器阻止非正值、写入审计表：

       ```sql
       CREATE OR REPLACE PROCEDURE raise_salary (
           p_empno  IN employee.empno%TYPE,
           p_amount IN NUMBER
       ) AS
       BEGIN
           IF p_amount <= 0 THEN
               RAISE_APPLICATION_ERROR(-20010, '加薪额必须为正');
           END IF;
           UPDATE employee SET salary = salary + p_amount WHERE empno = p_empno;
           IF SQL%ROWCOUNT = 0 THEN
               RAISE_APPLICATION_ERROR(-20011, '员工不存在');
           END IF;
       END;
       ```

       ```sql
       CREATE OR REPLACE TRIGGER emp_salary_audit
       BEFORE UPDATE OF salary ON employee
       FOR EACH ROW
       BEGIN
           IF :NEW.salary <= 0 THEN
               RAISE_APPLICATION_ERROR(-20012, '薪水必须大于 0');
           END IF;
           INSERT INTO salary_audit(empno, old_salary, new_salary, changed_at)
           VALUES (:OLD.empno, :OLD.salary, :NEW.salary, SYSDATE);
       END;
       ```

       这样，增删改的权限只给人事经理，普通用户只能通过授予 SELECT 的表或视图读取；“按部门查员工并给指定员工加薪”拆成两步：查询用 SELECT，加薪只通过过程，过程内的报错与审计触发器共同保证数据完整和可追溯。

    3. 有效权限为 $R(g(u)) \cup R(u) = \{\text{新闻管理},\ \text{栏目管理},\ \text{新闻审核}\}$。逗号字符串的两个问题：一是无法用外码保证每个栏目标识与操作权限都真实存在，二是无法建索引或写关系查询来做权限过滤；它把集合塞进一个字段，违反第一范式的原子性。事务方面：若 `save` 失败后代码仍继续提交（缺少回滚分支），会留下空正文新闻；若 `save` 成功但提交前会话断开或回滚，新闻与正文一起消失。因此插入、`save`、提交必须在一个事务中，失败时 `OCIRollback`，成功后统一 `OCICommit`。

## 相关页面

- [数据库设计与规范化](design-normalization.md)：E-R 图到关系模式的转换、函数依赖与范式，是五表模式与新闻后台表的来源。
- [关系模型与查询](relational-model.md)：主码、外码、关系代数与 SQL，本页 DDL 与查询的基础。
- [SQL 与关系代数](sql-relational-algebra.md)：DDL、查询、视图与约束的系统化写法。
- [数据库完整性与安全性](integrity-security.md)：CHECK、触发器、授权与审计的理论版本，与本页的数据库端程序对照。
- [事务、并发与新型架构](transactions-architectures.md)：提交/回滚与隔离级别，解释 BLOB 与跨表写入为何必须同一事务。
- [数据库恢复技术](recovery.md)：日志与故障恢复，联系应用层的事务边界。
- [查询处理与优化](query-processing.md)：应用发出的 SQL 如何在数据库内被解析、优化与执行。
- [操作系统](../os/index.md)：文件系统与 I/O，BLOB 与数据文件最终落到磁盘。
- [数据结构](../../ds/index.md)：树与散列等结构，支撑本页的栏目树与索引。
