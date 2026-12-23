# Oracle 数据库应用

数据库设计完成之后，真正要回答的是：表怎样运行在一个可维护的系统里？本页以两个 Oracle 11g 应用——C# 的学生成绩管理系统与 PHP 的新闻发布后台——串起从实体—联系（E-R）图到模式、数据库端程序、大对象（BLOB，Binary Large Object）存储与事务（transaction）边界的完整工程路径。全页的主轴是：一组相关写入放进同一事务，要么全部提交、要么全部回滚，完整性规则要下沉到数据库端。

!!! tip "前置与后续"
    前置：[数据库设计与规范化](design-normalization.md) 的 E-R 图与关系模式转换，[关系模型与查询](relational-model.md) 的主码、外码与 SQL，[数据库完整性与安全性](integrity-security.md) 的触发器与授权。
    后续：[事务、并发与新型架构](transactions-architectures.md) 的提交与回滚语义，[数据库恢复技术](recovery.md) 的日志。
    分工：本页只负责两个完整应用案例与工程要点，Oracle 的存储层级、PL/SQL（Procedural Language/SQL）语法与触发器机制见[Oracle 数据库及编程](oracle-programming.md)。

## 1. 开发流程与数据库边界

服务器端的数据库负责数据存储、约束、存储过程与触发器，客户机端的程序负责界面、业务逻辑与连接管理；本页两个系统都采用客户机/服务器模式。开发按五个阶段推进，完整性规则必须落在数据库端，因为客户端挡不住所有写入通道。

!!! abstract "定义 1.1（数据库应用系统的开发过程）"
    开发分五个阶段：① 需求分析，确定功能与性能需求；② 划分功能模块并做数据库结构设计，含概念结构、逻辑结构与必要的物理、安全、完整性考虑；③ 建立数据库并创建数据库连接；④ 应用程序设计与编码，实现界面与业务；⑤ 装入数据、测试与维护。前一阶段的产物是后一阶段的输入。

!!! abstract "命题 1.1（应用层校验不能替代数据库约束）"
    若同一数据库被两个以上相互独立的客户端或批处理通道写入，完整性规则又只在其中一个客户端的程序代码里检查，数据库端没有声明相应的约束、触发器或权限，则存在一条执行路径使数据库进入违反规则的状态。

??? note "证明"
    **要证**：在该设定下，存在一条提交序列留下违反约束的状态。
    
    **已知**：通道 $A$ 写入前检查规则，通道 $B$ 不检查；数据库未声明该规则；两通道都能独立提交。
    
    **第一步**：让 $B$ 提交一个违反规则的元组；数据库端没有约束可回退，$A$ 的代码也拦不住 $B$，提交成功。
    
    **第二步**：该状态不会自动消失；此后 $A$ 读出它最多在应用层报错，下一个合法提交仍与坏元组共存。
    
    **结论**：规则必须下沉到数据库端（约束、触发器或权限），才能覆盖所有写入通道。$\square$

应用的其它写入还要按同样的事务边界组织：一组相关 DML（Data Manipulation Language）要么全部提交、要么全部回滚，否则其它会话会看到只完成一半的状态；后文的存储过程、触发器与授权都是把规则下沉到数据库端的机制。

## 2. 学生成绩管理系统：五表模式与数据库端程序

系统有三类用户：管理员查询、增加和删除学生、教师、课程的基本信息，教师查询学生、课程与选课，学生只能查询个人信息、全部课程与个人选课；功能分为用户登录、用户信息、学生信息、选课与课程五个模块，登录成功后按 `userinfo.type` 转向不同界面。E-R 图中学生与课程通过选课形成多对多联系，教师与课程按一对一（1:1）授课，转换得到五张表。

!!! abstract "定义 2.1（学生成绩库的五表模式）"
    `student(sno, sname, ssex, sbirthday, sclass)`、`teacher(tno, tname, tsex, tbirthday, prof, depart)`、`course(cno, cname, tno)`、`score(sno, cno, grade)`、`userinfo(userid, password, type)`。主码分别是 sno、tno、cno、(sno, cno)、userid；`course.tno` 引用 `teacher.tno`，`score` 的两列分别引用 `student.sno` 与 `course.cno`，`student.sno` 还引用 `userinfo.userid`；`score.grade` 的合法范围是 0 到 100。

把模式落成 Oracle 的数据定义语言（Data Definition Language，DDL）语句时，主码、外码与 CHECK 都写进建表语句。先建 `userinfo` 再建 `student`；`ON DELETE CASCADE` 让删账号时自动删学籍，但删学籍不会删账号，反向动作要在应用层显式处理。课程表 `tno` 若不另加 UNIQUE，只保证授课教师存在，不能保证一名教师只教一门课。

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

反复出现的学生插入封装成存储过程：参数用 `%TYPE` 与列同型，表结构变化时不必重写参数声明，客户端也不必重抄列清单。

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
END;
```

成绩范围与班级人数这类规则用触发器（trigger）兜底。行级触发器每条受影响的行激活一次，用 `:OLD`、`:NEW` 引用修改前后的值；只在 `DBMS_OUTPUT.PUT_LINE` 里写提示而不抛异常，语句仍会成功，要拒绝非法值必须 `RAISE_APPLICATION_ERROR`（或直接写 CHECK）。复合触发器（compound trigger）把 BEFORE EACH ROW 与 AFTER STATEMENT 等计时点放进同一个对象，声明部分的变量在各计时点之间保持其值。

!!! abstract "命题 2.1（集合约束必须在语句级时点检查）"
    若要求每条语句执行后每个班的学生数都不超过 40，而一次 INSERT 或 UPDATE 可以影响多行，则仅靠 `FOR EACH ROW` 触发器读取 `:NEW` 无法保证该约束；必须在语句结束后的时点统计整个班，才能得到语句生效后的计数。

??? note "证明"
    **要证**：行级时点不能判定语句后的班级总人数，语句级时点可以。
    
    **已知**：行级触发器每处理一行激活一次，此时同一条语句尚未影响其余行；行级触发器查询自己正在修改的表会报 ORA-04091（变异表错误）；复合触发器的 AFTER STATEMENT 在整条语句所有行处理完后执行。
    
    **第一步**：某班原有 39 人，一条 INSERT 一次加入两人；第一行写入后行级触发器看到 40 人并放行，第二行写入后总数变成 41，约束已被突破。
    
    **第二步**：若在行级触发器里用 `SELECT COUNT(*)` 补救也不行：由 ORA-04091 该查询被拒绝，而且即使允许查也看不到同一条语句的后续行。
    
    **第三步**：在 BEFORE EACH ROW 记下班号，在 AFTER STATEMENT 统计整班人数，此时全部插入已经生效，超过 40 就抛错，整条语句回滚。
    
    **结论**：集合约束需要语句级观察；复合触发器把逐行采集与语句后判定分开，才能同时拿到 `:NEW` 的值与完整的计数。$\square$

下面的触发器在 BEFORE EACH ROW 中把 `:NEW.sclass` 存进 `v_sclass`，在 AFTER STATEMENT 中统计该班人数并拒绝超限：

```sql
CREATE OR REPLACE TRIGGER st_limit
FOR INSERT OR UPDATE ON student
COMPOUND TRIGGER
    v_sclass student.sclass%TYPE;
    BEFORE EACH ROW IS
    BEGIN
        v_sclass := :NEW.sclass;
    END BEFORE EACH ROW;
    AFTER STATEMENT IS
        v_num NUMBER;
    BEGIN
        SELECT COUNT(*) INTO v_num FROM student WHERE sclass = v_sclass;
        IF v_num > 40 THEN
            RAISE_APPLICATION_ERROR(-20000, '班级人数超过 40');
        END IF;
    END AFTER STATEMENT;
END;
```

上例只用一个标量保存班号，一条语句若向多个班插入学生就会漏检；用按班号索引的集合去重保存并在语句末逐班计数，见例 2.1。

## 3. 新闻发布后台：栏目树、权限与 BLOB

新闻后台分用户管理、栏目管理与新闻内容管理三块，后两块执行前先由用户管理模块判断当前用户权限；栏目可增加同层栏目、增加下级、修改与删除，新闻可提交、修改、删除与审核发布，只有通过审核的新闻才能在前台显示。

!!! abstract "定义 3.1（新闻后台的五表模式）"
    `t_groups(group_id, group_name, section_right, operate_right, description)`、`t_users(user_id, login_name, password, group_id, real_name, email, section_right, operate_right)`、`t_operations(operation_id, operation_name, operation_description)`、`t_sections(section_id, section_name, parent_id, description, img, tabindex, visible)`、`t_news(news_id, title, contents, section_id, pub_date, author, audit_user, audit_status, pub_status, click)`。主键由各自序列（如 `news_seq`）取 `nextval`；`t_news.contents` 为 BLOB；`t_sections.parent_id` 为 0 或 NULL 表示顶级栏目，`visible` 取 0/1；操作权限分新闻管理、新闻审核、栏目管理、用户管理与日志管理。

!!! abstract "定义 3.2（栏目树的邻接表表示）"
    用 `t_sections` 的 `parent_id` 列表示父子关系：每个栏目至多一个父栏目，`parent_id` 为 0 或 NULL 的是根，这种在表内保存父引用的表示称为邻接表。读出全部栏目并按 `parent_id`、`tabindex` 排序，从根开始以“层级加一、父标识等于当前栏目”为条件递归展开，就是栏目树的遍历。父引用若有环，从根出发会漏掉环上的栏目，因此 `parent_id` 只能指向已存在的栏目，且不能挂到自身或后代。

!!! abstract "定义 3.3（用户组与有效权限）"
    用户隶属于用户组，组权限由组内用户默认继承；管理员还可以给单个用户追加权限。`t_groups` 与 `t_users` 用逗号分隔的文本在 `section_right`、`operate_right` 中保存栏目权限与操作权限清单。记 $g(u)$ 为用户 $u$ 所属的用户组，$R(g(u))$ 为该组的权限集合，$R(u)$ 为单独追加给 $u$ 的权限集合，则有效权限为 $R_{\text{eff}}(u)=R(g(u))\cup R(u)$。这种存法输出方便，但无法用外码保证清单中的标识都存在，也难以按权限列建索引做关系查询；若经常按权限过滤，应拆成用户组权限与用户权限两张关联表。

新闻正文含图片，用 BLOB 存储。Oracle 的大对象（LOB）列保存定位器（locator），真实数据可以放在行外；插入时用 `EMPTY_BLOB()` 生成空定位器，以 `RETURNING contents INTO :contents` 取回，再用 PHP 的 OCI8 扩展（Oracle Call Interface）按 `OCI_B_LOB` 绑定，执行后调用定位器的 `save` 写入正文。

```php
$blob = OCINewDescriptor($conn, OCI_D_LOB);
$sql = "INSERT INTO t_news (news_id, title, contents, section_id, author, audit_status)"
        . " VALUES (news_seq.NEXTVAL, :title, EMPTY_BLOB(), :sid, :author, '未审核')"
        . " RETURNING contents INTO :contents";
$stmt = OCIParse($conn, $sql);
OCIBindByName($stmt, ':title', $title, -1);
OCIBindByName($stmt, ':sid', $sid, -1);
OCIBindByName($stmt, ':author', $author, -1);
OCIBindByName($stmt, ':contents', $blob, -1, OCI_B_LOB);
OCIExecute($stmt, OCI_DEFAULT);
if (!$blob->save($content)) { OCIRollback($conn); exit; }
OCICommit($conn);
```

代码中的标题、栏目号、作者与正文来自表单；`save` 失败时回滚，成功才提交。

!!! abstract "命题 3.1（BLOB 写入必须与插入同事务）"
    若插入新闻行与写入 BLOB 内容不在同一事务中，或其中任一步成功后立即提交，则会出现只有空正文的新闻，或内容已经写入但新闻行回滚消失的状态；二者必须放进同一事务，成功后再提交，失败时整体回滚。

??? note "证明"
    **要证**：非单一事务存在不完整中间态，单一事务可以排除。
    
    **已知**：`EMPTY_BLOB()` 只为新行分配空定位器，正文由后续 `save` 写入；Oracle 的 DML 修改在提交前只对本会话可见，提交后才持久；数据库提供原子提交与回滚。
    
    **第一步**：插入后立即提交、随后 `save` 失败，新闻行已有标题与空 contents，后台查询会看到正文为空的新闻。
    
    **第二步**：`save` 成功但不提交，会话异常终止或回滚则新闻行与正文一起消失；在此之前其它事务看不到该行。
    
    **第三步**：把插入与 `save` 放进同一事务，回滚会撤销插入与 LOB 写入，成功后再提交；中间状态不对其它事务暴露。
    
    **结论**：BLOB 的两段写入必须包在一个事务里，失败分支回滚，成功后统一提交。$\square$

## 4. 连接、事务与工程要点

数据库端的模式与程序就绪后，客户端要连进来。两种技术栈的访问方式不同，但边界相同：连接管会话，事务管一组 DML 的原子提交，绑定变量管输入进入 SQL 的方式。

!!! abstract "定义 4.1（数据库连接与会话事务边界）"
    数据库连接是客户程序与数据库服务器之间的会话，带数据库名、用户名与口令；.NET 的 `OracleConnection` 与 PHP 的 `OCIPLogon` 都用于打开这个会话。会话中的第一条 DML 隐式开启事务，直到 COMMIT 或 ROLLBACK 结束；未提交的修改在会话异常终止时回滚，提交后才持久并对其它会话可见；一个业务动作该不该放在同一事务，由应用决定。

学生成绩系统用单例连接类封装 `OracleConnection`：构造函数打开连接，各窗口通过静态实例取同一个连接。

```csharp
public sealed class Database
{
    public static readonly Database DbCon = new Database();
    private readonly OracleConnection conn;
    private Database() {
        conn = new OracleConnection("Data Source=XE;User Id=app;Password=***");
        conn.Open();
    }
    public OracleConnection Connection => conn;
}
```

新闻后台把数据库访问收进 `func.php`：`db_logon` 用 `OCIPLogon` 建连，`db_query` 依次调用 `OCIParse`、`OCIDefineByName`、`OCIExecute`、`OCIFetchInto` 把结果填成二维数组并支持分页，`db_change` 执行 DML 并返回受影响行数，`db_insert`、`db_update`、`db_delete` 基于它封装，`db_commit`、`db_rollback`、`db_logoff` 分别提交、回滚和断开。

!!! warning "写入顺序不替代回滚边界"
    一次业务操作若向两张表各写一行（例如先向 `userinfo` 写账号，再向 `student` 写学籍），且两条语句各自提交，则第二条因主码冲突、约束违例或网络故障失败时，第一条已经留下——数据库里出现能登录却没有学籍的账号。把两条语句放进同一事务，或封装进一个服务端过程由数据库统一提交与回滚，失败时撤销第一条；外码只保证引用完整性，不提供跨语句的原子性。

- **输入进入 SQL**：拼接字符串会把用户输入变成语法，应使用绑定变量；表名、列名等标识符不能绑定，只能从白名单取值。
- **口令与敏感数据**：登录只取匹配的一行并参数化，不要把整表读到客户端逐行比对；口令保存加盐哈希，连接串放配置而不是源码。
- **异常与回滚**：触发器用 `RAISE_APPLICATION_ERROR` 拒绝非法值，应用在事务失败时显式回滚；不把数据库错误原文直接返回前端。
- **索引与授权**：为外码列与 `t_sections(parent_id, tabindex)` 建索引；用角色、视图与最小授权代替把表权限直接授给每个用户。

## 例题

!!! example "例 2.1（语句涉及多个班级时的检查）"
    正文中的 `st_limit` 触发器用一个标量 `v_sclass` 保存班号。现有 A 班 39 人、B 班 40 人，一条 INSERT 一次向 A、B 各加 1 人。语句结束后 A、B 各有多少人，是否应被拒绝？标量版在什么情况下会漏检？应怎样改写？

??? note "解答"
    **人数**：A 变为 40 人，B 变为 41 人，B 超过 40，整条语句应被拒绝。
    
    **漏检**：`BEFORE EACH ROW` 每行覆盖一次 `v_sclass`，`AFTER STATEMENT` 只统计最后一个被处理的班号；只要一条语句涉及多个班，就至少漏检其中一个，B 的超限可能被放行。
    
    **改写**：用按班号索引的关联数组（PL/SQL 中按键访问的集合），在 `BEFORE EACH ROW` 中把 `:NEW.sclass` 置 1 去重保存；`AFTER STATEMENT` 遍历每个班号并用 `SELECT COUNT(*) INTO v_num` 计数，超过 40 就 `RAISE_APPLICATION_ERROR`，整条语句回滚。UPDATE 把学生改到新班时旧班人数只减不增，无需检查旧班。

!!! example "例 4.1（新闻提交的事务边界）"
    新闻提交代码先插入带 `EMPTY_BLOB()` 定位器的 `t_news` 行并提交，再 `save` 正文并提交；权限检查通过后还要更新 `audit_status` 与 `pub_status`。若 `save` 失败（代码没有回滚），数据库留下什么？若 `save` 成功但第二次提交前会话异常断开，又会怎样？应怎样组织事务？

??? note "解答"
    **save 失败**：第一次提交已让带标题、空 contents 的 `t_news` 行持久化，后台查询会看到正文为空的新闻，该行还占着新闻编号。
    
    **会话异常断开**：未提交的正文与状态修改随会话回滚，新闻行存在而内容为空；若没有第一次提交，新闻行与正文会一起消失。
    
    **事务组织**：插入、`save` 与状态更新放进同一事务，`save` 失败时 `OCIRollback`，全部成功后一次 `OCICommit`；这就是命题 3.1 的要求。

## 习题

!!! question "习题 1"
    写出数据库应用开发的五个阶段，并说明它们分别对应两个案例中的哪些产物。

!!! question "习题 2"
    为公司人事管理设计数据库：部门（名称、编号、负责人编号、电话），员工（姓名、编号、联系电话、地址、身份证号、薪水、入职日期、部门编号），奖惩（奖惩日期、内容、部门）。要求人事经理可对员工与奖惩信息增删改，其他人员只能查询；能按姓名查某员工全部信息与奖惩、按不同条件查员工、查某时间段奖惩、按部门查员工并给指定员工加薪。给出关系模式、授权、存储过程与触发器方案。

??? note "习题答案"
    **1.** 五个阶段是需求分析、模块划分与数据库结构设计、建立数据库与连接、应用程序设计与编码、装入数据、测试与维护。学生成绩系统对应三类用户与五张表、`student` 等 DDL、`ins_student` 过程与 `database.cs` 连接类；新闻后台对应三个模块、五类操作权限、五张表、`func.php` 访问封装与栏目树、BLOB 提交。
    
    **2.** 关系模式为 `department(deptno, dname, manager_empno, phone)`、`employee(empno, ename, phone, address, idcard, salary, hiredate, deptno)`、`reward(empno, reward_date, content, deptno)`。部门与员工互相引用，先建两表再用 `ALTER TABLE` 添加负责人外码；`idcard` 加 UNIQUE，`salary` 加 CHECK。授权建 hr_manager 与 hr_query 两个角色，前者可增删改部门、员工与奖惩三表并执行加薪过程，后者只读查询所需的视图。加薪过程检查加薪额为正，执行 UPDATE 后没有更新到行就报错；`BEFORE UPDATE OF salary` 触发器拦截非正薪水并写入审计表。

## 相关页面

- 先修：[SQL 与关系代数](sql-relational-algebra.md)：DDL、查询、视图与约束的系统写法。
- 相关：[查询处理与优化](query-processing.md)：应用发出的 SQL 如何被解析、优化与执行，存储过程与触发器中的 SQL 同样走这条路径。
- 对照：[操作系统](../os/index.md)：文件系统与 I/O，数据文件与 BLOB 最终落在磁盘。
- 相关：[数据结构](../../ds/index.md)：树与散列，支撑栏目树与索引。
