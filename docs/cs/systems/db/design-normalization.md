# 数据库设计与规范化

数据一旦被重复存放，更新时就会自相矛盾、存储也随行数膨胀；关系模型对模式只有「分量不可再分」一条硬要求，并不足以阻止这种冗余。判断模式好坏，先得说清它承诺了哪些约束——这正是函数依赖的位置。本页由依赖与异常出发，用 Armstrong 公理与属性闭包把「隐含依赖」化为可计算的判定；再排出 1NF 到 4NF 的层级，给出无损连接与保持函数依赖两条准则及判定，落到合成法与分解法，最后接回 E-R 图到关系模式的转换。

!!! tip "前置与后续"
    前置：[关系模型与查询](relational-model.md) 中的关系、元组、超键/候选键与关系代数记号；子集、幂集与有序对的约定见[预备知识：集合、Peano 公理与可数集](../../../math/logic/preliminaries.md)。
    后续：分解后的模式要落到页与索引上，见[存储引擎与索引](storage-index.md)；连接代价见[查询处理与优化](query-processing.md)。
    分工：本页只负责函数依赖、范式与分解；SQL 的运算语义见[SQL 与关系代数](sql-relational-algebra.md)，键与约束的强制手段见[数据库完整性与安全性](integrity-security.md)。

## 1. 异常从哪里来

一个关系常同时描述几个概念，同一事实于是被存多遍；判断模式好坏，就是判断这种「多义」还剩多少，而把它说精确的第一个工具是函数依赖。

设 $U=\{\mathrm{Sno},\mathrm{School},\mathrm{Mname},\mathrm{Cno},\mathrm{Grade}\}$，语义给出 $F=\{\mathrm{Sno}\to\mathrm{School},\ \mathrm{School}\to\mathrm{Mname},\ (\mathrm{Sno},\mathrm{Cno})\to\mathrm{Grade}\}$：一个学生只属于一个学院，一个学院只有一名院长，一个学生学一门课有一个成绩。三条约束塞进同一模式会同时招来三种毛病：新学院还没有学生时院长无处存放（插入异常）；学生退掉最后一门课，删掉选课行会连带抹去学院与院长的唯一记录（删除异常）；学生转院时，每行选课记录的 $\mathrm{School}$ 都要改，漏改一行就自相矛盾（修改复杂）。

!!! abstract "定义 1.1（函数依赖）"
    设 $R(U,F)$ 是关系模式，$X,Y\subseteq U$。若对 $R$ 的**任意**满足 $F$ 的关系 $r$ 与任意 $t_1,t_2\in r$，由 $t_1[X]=t_2[X]$ 都能推出 $t_1[Y]=t_2[Y]$，则称 $X$ **函数决定** $Y$（$Y$ **函数依赖**于 $X$，functional dependency，FD），记 $X\to Y$，$X$ 称**决定因素**（determinant）。若 $Y\subseteq X$，称 $X\to Y$ **平凡**（trivial），否则非平凡；若不成立记 $X\nrightarrow Y$。

    「任意」二字是要害：它是模式级断言，只能由语义声明、由系统强制；SQL 中主键与唯一约束直接强制函数依赖，更一般的依赖靠断言、触发器或应用代码维护。

!!! abstract "定义 1.2（完全、部分与传递依赖）"
    在 $R(U,F)$ 中，若 $X\to Y$ 且对每个真子集 $X'\subset X$ 都有 $X'\nrightarrow Y$，则称 $Y$ **完全函数依赖**于 $X$，否则称**部分函数依赖**；若 $X\to Y$、$Y\to Z$、$Y\nrightarrow X$ 且 $Z\not\subseteq Y$，则称 $Z$ **传递函数依赖**于 $X$。出现在某个候选键中的属性称**主属性**（prime attribute），其余称非主属性。

三类异常同源：一个语义单元被复制进每个元组——学院与院长的搭配本应只出现一次。规范化就是「一事一地」：判据判断是否违反，算法负责拆。有限数据只能证伪不能证实，所以设计时要先写 $F$ 再看数据。

## 2. Armstrong 公理、属性闭包与候选键

$F$ 只是语义的生成元，暗含的依赖远多于 $F$ 本身：由 $\mathrm{Sno}\to\mathrm{School}$ 与 $\mathrm{School}\to\mathrm{Mname}$ 立刻得到 $\mathrm{Sno}\to\mathrm{Mname}$。把暗含依赖全列出来不现实，所以需要规则把「$F$ 是否蕴含 $X\to Y$」化成有限步判定。

!!! abstract "定义 2.1（逻辑蕴涵、$F^{+}$ 与 Armstrong 公理）"
    若 $R(U,F)$ 的每个满足 $F$ 的关系都满足 $X\to Y$，称 $F$ **逻辑蕴涵** $X\to Y$，记 $F\models X\to Y$；全体被蕴涵者构成 $F$ 的**闭包** $F^{+}=\{X\to Y:\ F\models X\to Y\}$。若 $F^{+}=G^{+}$，称 $F$ 与 $G$ **等价**（互为覆盖）。

    **Armstrong 公理系统**是三条推理规则（$YZ$ 记 $Y\cup Z$）：$\mathrm{A1}$ 自反律 $Y\subseteq X\Rightarrow X\to Y$；$\mathrm{A2}$ 增广律 $X\to Y\Rightarrow XZ\to YZ$；$\mathrm{A3}$ 传递律 $X\to Y,\ Y\to Z\Rightarrow X\to Z$。记 $F\vdash X\to Y$ 表示由 $F$ 出发经有限次 $\mathrm{A1}$–$\mathrm{A3}$ 导出；两条常用推论是合并 $X\to Y,\ X\to Z\Rightarrow X\to YZ$ 与分解 $X\to YZ\Rightarrow X\to Y,\ X\to Z$。

!!! abstract "定义 2.2（属性闭包）"
    设 $X\subseteq U$。$X$ 关于 $F$ 的**属性闭包** $X^{+}$ 由迭代算出：$X^{(0)}=X$，$X^{(t+1)}=X^{(t)}\cup\{A:\ \exists\,W\to A\in F,\ W\subseteq X^{(t)}\}$，到 $X^{(t+1)}=X^{(t)}$ 停止，取终值为 $X^{+}$。每轮扫一遍 $F$，至多 $|U|$ 轮，共 $O(|U|^{2}|F|)$ 次属性检查。

!!! abstract "引理 2.1（闭包引理）"
    对任意 $X,Y\subseteq U$，$F\vdash X\to Y\iff Y\subseteq X^{+}$。

??? note "证明"
    **要证**：两个方向。

    **已知**：定义 2.2 的迭代；单调性 $X\subseteq X'\Rightarrow X^{+}\subseteq X'^{+}$；幂等性 $(X^{+})^{+}=X^{+}$。

    **第一步**（$\impliedby$）：对轮数归纳证 $F\vdash X\to X^{(t)}$。$t=0$ 由 $\mathrm{A1}$ 得 $X\to X$。若 $A$ 在第 $t+1$ 轮因 $W\to A\in F$、$W\subseteq X^{(t)}$ 加入，则 $F\vdash X\to X^{(t)}$，由 $\mathrm{A1}$ 得 $X^{(t)}\to W$，两次 $\mathrm{A3}$ 得 $F\vdash X\to A$；合并新属性得 $F\vdash X\to X^{(t+1)}$。终止时 $F\vdash X\to X^{+}$，分解得 $F\vdash X\to Y$。

    **第二步**（$\implies$）：对导出步数归纳。$\mathrm{A1}$ 给出 $Y\subseteq X^{+}$；$\mathrm{A2}$ 的 $XZ\to YZ$ 由 $Y\subseteq X^{+}\subseteq(XZ)^{+}$ 与 $Z\subseteq(XZ)^{+}$ 保持；$\mathrm{A3}$ 的 $X\to Z$ 由 $Y\subseteq X^{+}$ 与 $Z\subseteq Y^{+}\subseteq(X^{+})^{+}=X^{+}$ 保持。故导出的每个依赖，右部都落在左部闭包里。

    **结论**：由两步得 $F\vdash X\to Y\iff Y\subseteq X^{+}$；判定蕴含只需一次 $O(|U|^{2}|F|)$ 的迭代。$\square$

!!! abstract "定理 2.1（Armstrong 系统的可靠性与完备性）"
    $F\vdash X\to Y\iff F\models X\to Y$：三条公理既保真，又足以导出全部被蕴涵的依赖。

??? note "证明"
    **要证**：可靠性（$F\vdash$ 推出 $F\models$）与完备性（$F\models$ 推出 $F\vdash$）。

    **已知**：引理 2.1；定义 1.1、定义 2.1。

    **第一步**（可靠性）：语义侧重复同一迭代：若 $A$ 在第 $t+1$ 轮由 $W\to A\in F$、$W\subseteq X^{(t)}$ 加入，则归纳给 $F\models X\to X^{(t)}$，故 $F\models X\to W$，与 $F\models W\to A$ 传递得 $F\models X\to A$；$t=0$ 时 $F\models X\to X$ 平凡。故 $F\models X\to X^{+}$；由引理 2.1，$F\vdash X\to Y$ 给出 $Y\subseteq X^{+}$，弱化得 $F\models X\to Y$。

    **第二步**（完备性）：反设 $F\models X\to Y$ 而 $F\not\vdash X\to Y$，则由引理 2.1，$Y\not\subseteq X^{+}$。构造 $r=\{t_1,t_2\}$：$t_1$ 在 $X^{+}$ 上取 $1$、$U\setminus X^{+}$ 上取 $0$，$t_2$ 在 $X^{+}$ 上取 $1$、$U\setminus X^{+}$ 上取 $2$。对任一 $W\to A\in F$，若 $t_1[W]=t_2[W]$ 则 $W\subseteq X^{+}$，由不动点性质 $A\in X^{+}$，故 $t_1[A]=t_2[A]$，即 $r$ 满足 $F$；但 $Y\not\subseteq X^{+}$ 使两元组在 $Y$ 的某属性上不同，$r$ 违反 $X\to Y$，矛盾。

    **结论**：$F\vdash X\to Y\iff Y\subseteq X^{+}\iff F\models X\to Y$。$\square$

!!! abstract "命题 2.1（候选键的闭包判别）"
    $K\subseteq U$ 是 $R(U,F)$ 的候选键，当且仅当 $K^{+}=U$ 且对每个 $A\in K$ 有 $(K\setminus\{A\})^{+}\ne U$。

??? note "证明"
    **要证**：候选键（超键且极小）与上述判据等价。

    **已知**：候选键是不含多余属性的超键；超键即 $K\to U$；引理 2.1；单调性。

    **第一步**（$K^{+}=U$ 即超键）：$K\to U$ 等价于 $U\subseteq K^{+}$，而 $K^{+}\subseteq U$，故等价于 $K^{+}=U$。

    **第二步**（极小性）：若每个 $K\setminus\{A\}$ 都不是超键，则任真子集 $K'\subsetneq K$ 都含于某个 $K\setminus\{A\}$，由单调性 $K'^{+}\subseteq(K\setminus\{A\})^{+}\ne U$，故 $K'$ 不是超键；反之若有 $K\setminus\{A\}$ 是超键，$K$ 不极小。

    **结论**：对每个属性试删一次、各算一次闭包即可判定候选键；不在任何依赖任一位置出现的属性必在每个候选键中，只出现在右部的属性必不在任何候选键中。$\square$

## 3. 范式的层级：从 1NF 到 BCNF 与 4NF

范式按「还剩哪些决定关系」排成包含链：每上一级只消灭一类冗余。

!!! abstract "定义 3.1（1NF、2NF、3NF）"
    $R(U,F)\in1\mathrm{NF}$ 指每个属性值都不可再分——这是关系模型的先天要求，本节讨论的模式默认满足。$R\in2\mathrm{NF}$ 指 $R\in1\mathrm{NF}$ 且每个非主属性都完全函数依赖于每个候选键。$R\in3\mathrm{NF}$ 指 $R\in1\mathrm{NF}$ 且每个非平凡依赖 $X\to A\in F^{+}$ 都满足：$X$ 是超键，或 $A$ 是主属性。

    3NF 等价于：不存在非主属性对候选键的部分依赖与传递依赖。

!!! abstract "定义 3.2（BCNF）"
    $R(U,F)\in\mathrm{BCNF}$ 指每个非平凡依赖 $X\to A\in F^{+}$ 的左部 $X$ 都是超键，也就是每个决定因素都包含某个候选键。

!!! abstract "定理 3.1（$\mathrm{BCNF}$ 严格强于 $3\mathrm{NF}$）"
    $\mathrm{BCNF}\subseteq3\mathrm{NF}$，且包含是严格的。

??? note "证明"
    **要证**：$\mathrm{BCNF}$ 的模式必属 $3\mathrm{NF}$，并给出一个属于 $3\mathrm{NF}$ 而不属于 $\mathrm{BCNF}$ 的模式。

    **已知**：定义 3.1、定义 3.2；超键即 $X^{+}=U$。

    **第一步**（包含）：设 $R\in\mathrm{BCNF}$ 且 $X\to A$ 非平凡；若 $X$ 不是超键则 $R\notin\mathrm{BCNF}$，矛盾，故 3NF 条件中「$X$ 是超键」一支成立。

    **第二步**（严格性）：取 $R(S,T,J)$、$F=\{SJ\to T,\ T\to J\}$（学生选课 $SJ$ 固定教师，每位教师只教一门课）。$(S,J)^{+}=(S,T)^{+}=STJ$、$T^{+}=TJ$，故候选键为 $SJ$、$ST$，三个属性全是主属性，$R\in3\mathrm{NF}$；但 $T\to J$ 的左部不是超键，$R\notin\mathrm{BCNF}$。

    **结论**：BCNF 比 3NF 多要求的只有主属性之间的决定关系：$T\to J$ 的右部 $J$ 是主属性。$\square$

!!! abstract "定义 3.3（多值依赖）"
    设 $X,Y\subseteq U$、$Z=U\setminus XY$。称 $X\twoheadrightarrow Y$ 成立（$Y$ **多值依赖**于 $X$，multivalued dependency，MVD），若对 $R$ 的任意满足 $F$ 的关系 $r$ 与任意 $t_1,t_2\in r$ 且 $t_1[X]=t_2[X]$，都存在 $t_3,t_4\in r$ 使 $t_3[X]=t_1[X]$、$t_3[Y]=t_1[Y]$、$t_3[Z]=t_2[Z]$，且 $t_4[X]=t_1[X]$、$t_4[Y]=t_2[Y]$、$t_4[Z]=t_1[Z]$。

    直白地说：$X$ 确定后 $Y$ 配上一整块取值，且与 $Z$ 无关——两个本不相干的集合被同一个 $X$ 拉进一张表。

!!! abstract "定义 3.4（4NF）"
    $R(U,F)\in4\mathrm{NF}$ 指每个非平凡的多值依赖 $X\twoheadrightarrow Y$ 的左部 $X$ 都是超键。

!!! abstract "定理 3.2（函数依赖是多值依赖的特例）"
    若 $X\to Y$ 成立，则 $X\twoheadrightarrow Y$ 成立；因此 $4\mathrm{NF}\subseteq\mathrm{BCNF}$，且包含是严格的。

??? note "证明"
    **要证**：$X\to Y\Rightarrow X\twoheadrightarrow Y$；由此得 $4\mathrm{NF}\Rightarrow\mathrm{BCNF}$，并给出严格性反例。

    **已知**：定义 1.1、定义 3.3、定义 3.4。

    **第一步**（见证元组就在 $r$ 里）：设 $t_1,t_2\in r$、$t_1[X]=t_2[X]$，由 $X\to Y$ 得 $t_1[Y]=t_2[Y]$。取 $t_3=t_2$、$t_4=t_1$，则定义 3.3 的 $X$ 等式与 $Y$ 等式由 $t_1[X]=t_2[X]$、$t_1[Y]=t_2[Y]$ 成立，$Z$ 分量分别取自 $t_2$ 与 $t_1$，故 $X\twoheadrightarrow Y$。

    **第二步**（$4\mathrm{NF}\Rightarrow\mathrm{BCNF}$）：对非平凡 $X\to A$，第一步给出非平凡 $X\twoheadrightarrow A$，$4\mathrm{NF}$ 使 $X$ 成为超键，正是 $\mathrm{BCNF}$ 的要求。

    **第三步**（严格性）：取全码模式 $\mathrm{Teaching}(C,T,B)$（课程—教师—参考书），它没有非平凡函数依赖，故属 $\mathrm{BCNF}$；而 $C\twoheadrightarrow T$ 非平凡、$C$ 不是超键，故不属 $4\mathrm{NF}$。

    **结论**：多值依赖刻画「两个独立集合被同一决定因素拉到一起」，函数依赖是其中一翼退化的情形；消除这类冗余须到 4NF。$\square$

## 4. 无损连接与保持函数依赖

分解要「等价」，但模式拆开可能丢两样东西：投影连接回去多出行（无损连接），某条依赖没有子模式能检查（保持函数依赖）。两者都有机械判定，却常不能兼得。

!!! abstract "定义 4.1（分解与投影）"
    $\rho=\{R_1,\dots,R_k\}$ 是 $R(U,F)$ 的**分解**，若 $\bigcup_i R_i=U$。$F$ 在 $R_i$ 上的**投影**是 $\pi_{R_i}(F)=\{X\to Y\in F^{+}:\ XY\subseteq R_i\}$。

!!! abstract "定义 4.2（无损连接分解）"
    $\rho$ 具有**无损连接性**（lossless-join），若对 $R$ 的每个满足 $F$ 的关系 $r$ 都有 $r=\pi_{R_1}(r)\bowtie\cdots\bowtie\pi_{R_k}(r)$。左边恒含于右边（每个元组投影后能拼回自己），所以「无损」即不许连接结果多出行。

!!! abstract "定理 4.1（二元分解的无损判据）"
    设 $\rho=\{R_1,R_2\}$、$C=R_1\cap R_2$。$\rho$ 无损，当且仅当 $C\to R_1\setminus R_2$ 或 $C\to R_2\setminus R_1$ 属于 $F^{+}$。

??? note "证明"
    **要证**：若 $C$ 能决定任一侧的差属性则无损；两侧都决定不了则存在反例。

    **已知**：定义 4.2；$r\subseteq\pi_{R_1}(r)\bowtie\pi_{R_2}(r)$ 恒成立。

    **第一步**（$C$ 能决定一侧就无损）：设 $C\to R_1\setminus R_2$。取 $t\in\pi_{R_1}(r)\bowtie\pi_{R_2}(r)$，有 $t_1,t_2\in r$ 使 $t_1[R_1]=t[R_1]$、$t_2[R_2]=t[R_2]$。由 $t_1[C]=t[C]=t_2[C]$ 与 $C\to R_1\setminus R_2$ 得 $t_1[R_1\setminus R_2]=t_2[R_1\setminus R_2]$，于是 $t=t_2\in r$。另一侧对称。

    **第二步**（两侧都决定不了就有反例）：取 $U=\{A,B,C\}$、$R_1=\{A,B\}$、$R_2=\{B,C\}$、$F=\varnothing$，则 $B\to A,B\to C\notin F^{+}$；$r=\{(1,1,1),(2,1,2)\}$ 满足 $F$，而 $\pi_{R_1}(r)=\{(1,1),(2,1)\}$、$\pi_{R_2}(r)=\{(1,1),(1,2)\}$ 的连接多出 $(1,1,2)$ 与 $(2,1,1)$。一般情形同样构造：两行在交属性上相同、在两侧差属性上各取两个不同值。

    **结论**：二元分解的无损性完全由交属性集能否决定任一侧的差属性集判定。$\square$

!!! abstract "定义 4.3（保持函数依赖）"
    $\rho$ **保持** $F$（dependency preservation），若 $F$ 与 $G=\bigcup_i\pi_{R_i}(F)$ 等价，即 $F\subseteq G^{+}$。

!!! abstract "定理 4.2（表格法）"
    构造 $k$ 行 $n$ 列的表 $T$：第 $i$ 行对应 $R_i$，属性 $A_j\in R_i$ 时填符号 $a_j$，否则填互不相同的 $b_{ij}$。反复执行以下改写直到不动：
    1. 对每个 $X\to A\in F$，把在 $X$ 各列上符号相同的行归为一组；
    2. 若组内某行的 $A$ 列为 $a_A$，把整组的 $A$ 列改为 $a_A$；
    3. 否则把整组的 $A$ 列改为组内最小行号的 $b$ 符号。

    则 $\rho$ 无损，当且仅当终止表有一行全为 $a_1,\dots,a_n$。

??? note "证明"
    **要证**：终止表出现全 $a$ 行与无损互为充要。

    **已知**：定义 4.2；$r\subseteq\bowtie_i\pi_{R_i}(r)$ 恒成立。

    **第一步**（两条不变量）：取满足 $F$ 的 $r$ 与 $t\in\bowtie_i\pi_{R_i}(r)$，为每行取 $s_i\in r$ 使 $s_i[R_i]=t[R_i]$。维持：(1) 第 $i$ 行第 $j$ 格为 $a_j$ 时 $s_i[A_j]=t[A_j]$；(2) 同列两格同号时对应两行在该属性上同值。初值成立：第 $i$ 行在 $R_i$ 上填 $a_j$，且 $s_i[R_i]=t[R_i]$。改写由某 $X\to A$ 触发：由 (2) 得 $s_p[X]=s_q[X]$，由 $X\to A$ 得 $s_p[A]=s_q[A]$，故改写后 (2) 在 $A$ 列仍成立，(1) 随之保持。

    **第二步**（全 $a$ 行给出无损）：若第 $i$ 行化为全 $a$，则每个 $j$ 由 (1) 得 $s_i[A_j]=t[A_j]$，即 $s_i=t\in r$；由 $t$ 的任意性，$\bowtie_i\pi_{R_i}(r)\subseteq r$，与恒有的反向包含合并即无损。

    **第三步**（无全 $a$ 行给出反例）：把终止表当作实例 $r_0$（各 $a_j$ 与各 $b$ 视为互不相同的值）。若两行在 $X$ 上同号而 $A$ 列不同号，还能再改一次，故 $r_0$ 满足 $F$；$r_0$ 每行含某个 $b$，故全 $a$ 元组不在 $r_0$ 中，却在每个 $\pi_{R_i}(r_0)$ 中（第 $i$ 行在 $R_i$ 上恰是相应的一段 $a$），于是它在连接结果里，$r_0$ 不是无损。

    **结论**：表格法只做「用 $F$ 对齐符号」，可机械执行；这就是追赶（chase）在函数依赖下的样子。$\square$

## 5. 分解算法：合成法与分解法

有了判据就可以问怎么拆：合成法从依赖集出发保证不丢约束、停在 3NF；分解法从违反 BCNF 的决定因素出发保证不丢信息、到达 BCNF 但可能丢约束。

!!! abstract "定义 5.1（极小覆盖）"
    $F$ 的等价依赖集 $F'$ 称**极小覆盖**（minimal cover），若 (i) 每个依赖的右部是单属性；(ii) 删去 $F'$ 中任一依赖后不再与 $F$ 等价；(iii) 每个 $X\to A$ 的左部没有可删属性：对任意 $B\in X$ 都有 $A\notin(X\setminus\{B\})^{+}$（闭包关于 $F$）。极小覆盖一般不唯一。

!!! abstract "定理 5.1（合成法给出保持依赖的无损 3NF 分解）"
    设 $F'$ 是 $F$ 的极小覆盖。按以下步骤构造 $\rho$：
    1. 把 $F'$ 中左部相同的依赖 $\{X\to A_1,\dots,X\to A_m\}$ 归为一组，生成模式 $XA_1\cdots A_m$；
    2. 若所得模式中没有一个包含 $R$ 的候选键，补一个只含某个候选键的模式；
    3. 删去属性集被其他模式包含者。

    所得 $\rho$ 保持 $F$、无损，且每个模式属于 $3\mathrm{NF}$。

??? note "证明"
    **要证**：(a) $\rho$ 保持 $F$；(b) $\rho$ 无损；(c) 每个 $R_i\in3\mathrm{NF}$。

    **已知**：$F'$ 与 $F$ 等价且极小；分组保证每个 $X\to A\in F'$ 的 $XA$ 落在某个 $R_i$ 中；定义 2.2、定义 4.3、引理 2.1、定理 4.2。

    **第一步**（保持依赖）：每个 $X\to A\in F'$ 含于某个 $\pi_{R_i}(F)$，故 $F'\subseteq G^{+}$（$G=\bigcup_i\pi_{R_i}(F)$）；又 $G\subseteq F^{+}$，故 $F^{+}=G^{+}$。

    **第二步**（无损）：设 $R_i\supseteq K$、$K$ 为候选键，故 $K^{+}=U$。按定义 2.2 的轮数归纳：$K\subseteq R_i$ 是第 $0$ 轮基底；若 $A$ 在第 $t+1$ 轮由 $W\to A\in F'$、$W\subseteq K^{(t)}$ 加入，则第 $i$ 行在 $W$ 各列已全为 $a$，而 $WA$ 落在某个 $R_j$ 中、第 $j$ 行在 $W$ 各列也全为 $a$，表格法遂把第 $i$ 行的 $A$ 列对齐为 $a_A$。终止时 $K^{(t)}=U$，第 $i$ 行全 $a$，由定理 4.2 得无损。

    **第三步**（3NF）：对分组所得 $R_i=X A_1\cdots A_m$，$X\to A_j$ 使 $X$ 为超键；若 $X$ 的真子集 $X'$ 已决定所有 $A_j$，则对 $B\in X\setminus X'$ 有 $A_j\in(X\setminus\{B\})^{+}$，与极小覆盖 (iii) 冲突，故 $X$ 是 $R_i$ 的候选键，$X$ 中属性都是主属性。再设 $W\to B$ 是 $R_i$ 上的非平凡依赖且 $B$ 非主属性；因 $B\notin X$，有 $X\to B\in F'$。由 $W\to B\in F^{+}$ 与 $F'$ 的极小性，存在 $Y\to B\in F'$ 使 $Y\subseteq W$。若 $Y\ne X$，则 $X\to W$ 与 $Y\to B$ 已蕴含 $X\to B$，与 (ii) 冲突；故 $Y=X$，于是 $X\subseteq W$，$W$ 是超键，$R_i\in3\mathrm{NF}$。

    **结论**：合成法按左部归组，没有依赖被丢到模式之外；每一步都由极小覆盖保证，故所得分解无损、保持依赖且每个模式满足 3NF。$\square$

另一条路线以 $R$ 本身为起点，反复执行：

1. 若 $\rho$ 中每个模式都属于 BCNF，停止；
2. 取某个不属于 BCNF 的 $R_j$ 与它的一条违反依赖 $X\to A$（$A\notin X$、$X$ 不是 $R_j$ 的超键）；
3. 用 $XA$ 与 $R_j\setminus\{A\}$ 替换 $R_j$，回到第 1 步。

!!! abstract "定理 5.2（分解法：无损，但不保证保持依赖）"
    上述分解法必然终止，输出的每个模式属于 BCNF 且整体无损；但它不保证保持函数依赖。

??? note "证明"
    **要证**：终止性与无损性，以及「不保证保持依赖」需要一个反例。

    **已知**：定理 4.1；自然连接满足交换律与结合律。

    **第一步**（终止）：$A\notin X$ 使 $XA\ne R_j$（否则 $X$ 已是超键），而 $R_j\setminus\{A\}$ 少一个属性，两个新模式都真含于 $R_j$；以属性数为秩归纳，递归必停。

    **第二步**（无损）：每次拆分的交是 $X$、差含 $A$，$X\to A$ 使定理 4.1 条件成立，故该次拆分无损；自然连接可结合，把无损分量换成其无损细分后整体仍无损，归纳得整体无损。

    **第三步**（反例）：取 $R(A,B,C)$、$F=\{AB\to C,\ C\to B\}$，候选键为 $AB$、$AC$；$C\to B$ 左部非超键，按它拆成 $(B,C)$、$(A,C)$，交为 $C$ 且 $C\to B$ 成立，故无损。但 $\pi_{BC}(F)=\{C\to B\}$、$\pi_{AC}(F)=\varnothing$，$(AB)^{+}_{G}=AB$，$AB\to C$ 不再被蕴涵。要保住 $AB\to C$ 只能让 $A,B,C$ 同处一个模式（即不分解），而 $(A,B,C)$ 已属 3NF，合成法原地不动。

    **结论**：分解法无损且到 BCNF，却可能丢掉某些依赖；合成法保持依赖且无损，但保证到 3NF。因而「无损 + 保持依赖」一般只能同时保证到 3NF；个别模式可同时达到 BCNF 并保持依赖，但不是普遍保证。$\square$

两条准则互不包含：在 $R(A,B,C)$、$F=\{A\to B,\ C\to B\}$ 上，$\rho=\{AB,BC\}$ 保持依赖（$A\to B$、$C\to B$ 都在投影中），但交为 $B$ 且 $B^{+}=\{B\}$，按定理 4.1 不无损；定理 5.2 的反例则无损却不保持依赖。

## 6. 从 E-R 图到关系模式

规范化回答「给定模式好不好」，设计流程还差前半段：模式从哪来。概念设计的 E-R 图（实体型、属性、联系）经逻辑设计改写为关系模式集合，之后才轮到规范化检查。设实体型 $E$ 的码为 $K_E$，转换规则如下：

1. 每个实体型变成一个模式，属性即实体属性，候选键即 $K_E$。
2. 一对一联系可并入任一端，把另一端的码作为外键（并加唯一约束），也可独立成模式。
3. 一对多联系把「一」端的码作为外键并入「多」端，联系自身的属性也并入「多」端。
4. 多对多联系必须独立成模式，属性为两端码加联系自己的属性，候选键为两端码的组合。
5. 多值属性与弱实体独立成模式。

!!! abstract "命题 6.1（联系的摆放由基数决定）"
    设 $A,B$ 以多对多联系相连，码分别为 $K_A,K_B$，且 $A$ 至少有一个非主属性。若把该联系并入 $A$ 的模式，所得模式不属于 $2\mathrm{NF}$。

??? note "证明"
    **要证**：该模式存在非主属性对候选键的部分函数依赖。

    **已知**：多对多语义——同一个 $K_A$ 值可对应多个 $K_B$ 值，反之亦然；定义 1.2、定义 3.1。

    **第一步**（码只能是两端码的组合）：由语义 $K_A\nrightarrow K_B$，$K_A$ 非超键；$K_A K_B$ 决定全部属性且两端都不可省，故候选键为 $K_A K_B$。

    **第二步**（部分依赖）：$A$ 的非主属性由 $K_A$ 唯一决定，而 $K_A$ 是 $K_A K_B$ 的真子集，故它们对候选键部分函数依赖。

    **结论**：把多对多联系塞进任一端都会重演第 1 节的异常——同一实体的属性被复制进它参与的每个联系元组；「选课」必须以（学号，课程号）为码独立成模式。$\square$

转换保证语义完整，规范化检查是否冗余。工程上还有第三条修正——反规范化（denormalization）：把模式并回去，用冗余换连接开销；只读历史数据也不必为更新异常付代价。判据不是禁止冗余，而是让冗余成为一次明码标价的交易。

## 例题

!!! example "例 4.1（表格法判定无损连接）"
    设 $R(A,B,C)$、$F=\{A\to B,\ B\to C\}$，分解 $\rho=\{R_1(A,B),\ R_2(B,C)\}$。判定 $\rho$ 是否无损连接、是否保持函数依赖。

??? note "解答"
    **无损**：初始表两行为 $R_1$ 行 $(a_1,a_2,b_{13})$ 与 $R_2$ 行 $(b_{21},a_2,a_3)$。$A\to B$ 的 $A$ 列异号，不改写；$B\to C$ 的 $B$ 列同为 $a_2$ 且 $R_2$ 行 $C$ 列为 $a_3$，故把 $R_1$ 行 $C$ 列改为 $a_3$，$R_1$ 行成为 $(a_1,a_2,a_3)$，出现全 $a$ 行，按定理 4.2 无损。

    **保持依赖**：$A\to B$ 落在 $\pi_{R_1}(F)$ 中，$B\to C$ 落在 $\pi_{R_2}(F)$ 中，故 $F\subseteq G^{+}$ 且 $G\subseteq F^{+}$，保持。两准则在此兼得；并非总能兼得，反例见定理 5.2 的证明。

!!! example "例 5.1（闭包、候选键与 3NF 合成分解）"
    设学生选课模式 $R(\mathrm{Sno},\mathrm{School},\mathrm{Mname},\mathrm{Cno},\mathrm{Grade})$，$F=\{\mathrm{Sno}\to\mathrm{School},\ \mathrm{School}\to\mathrm{Mname},\ (\mathrm{Sno},\mathrm{Cno})\to\mathrm{Grade}\}$。（1）求所有候选键；（2）指出 $R$ 最高属于第几范式；（3）用合成法给出一个保持函数依赖的 3NF 分解，并说明无损性。

??? note "解答"
    **候选键**：$\mathrm{Sno}$ 与 $\mathrm{Cno}$ 都不出现在任何右部，故每个候选键必含二者；又 $(\mathrm{Sno},\mathrm{Cno})^{+}=U$，故唯一候选键为 $(\mathrm{Sno},\mathrm{Cno})$。

    **范式**：$\mathrm{Sno}$ 只是候选键的真子集而 $\mathrm{School}$ 是非主属性，故 $R$ 不满足 2NF，最高为 1NF（另有 $\mathrm{Sno}\to\mathrm{School}\to\mathrm{Mname}$ 的传递依赖）。

    **合成**：$F$ 已是极小覆盖：三个右部均为单属性，删去任一依赖都不能由其余两条推出，左部 $\{\mathrm{Sno},\mathrm{Cno}\}$ 也不能再缩。按左部分组得 $\mathrm{Student}(\mathrm{Sno},\mathrm{School})$、$\mathrm{College}(\mathrm{School},\mathrm{Mname})$、$\mathrm{Grade}(\mathrm{Sno},\mathrm{Cno},\mathrm{Grade})$；候选键 $(\mathrm{Sno},\mathrm{Cno})$ 已包含在 $\mathrm{Grade}$ 中，无需补键模式。三个模式分别以 $\mathrm{Sno}$、$\mathrm{School}$、$(\mathrm{Sno},\mathrm{Cno})$ 为键，均属 3NF；三条依赖各落在一个投影中，故保持依赖，由定理 5.1 无损。

## 习题

1. 关系 $R(A,B,C,D)$ 上 $F=\{A\to B,\ B\to C,\ CD\to A\}$。（1）求所有候选键；（2）求最高范式；（3）用合成法给出一个 3NF 分解。
2. 关系 $R(A,B,C)$ 上 $F=\{AB\to C,\ C\to B\}$，求候选键与最高范式，并沿 $C\to B$ 做 BCNF 分解，说明它是否保持函数依赖。

??? note "习题答案"
    **1.** （1）$AD^{+}=CD^{+}=U$，$BD^{+}=U$（$B\to C$ 后由 $CD\to A$ 得 $A$）；而 $A^{+}=\{A,B,C\}$、$B^{+}=\{B,C\}$、$C^{+}=\{C\}$、$D^{+}=\{D\}$、$AB^{+}=\{A,B,C\}$、$AC^{+}=\{A,B,C\}$、$BC^{+}=\{B,C\}$ 均非超键，且 $AD$、$BD$、$CD$ 互不包含，故候选键为 $AD$、$BD$、$CD$，主属性为 $A,B,C,D$，无非主属性。

    （2）所有属性都是主属性，故 $R\in3\mathrm{NF}$；但 $A\to B$、$B\to C$ 的左部不是超键，故 $R\notin\mathrm{BCNF}$，最高为 3NF。

    （3）$F$ 已是极小覆盖（右部均为单属性，删去任一依赖不能由其余两条推出，$CD\to A$ 左部也不可缩）。按左部分组得 $AB$、$BC$、$ACD$；$ACD$ 含候选键 $CD$，无需补键模式。分解 $\{AB,BC,ACD\}$ 保持依赖且无损，三个模式分别以 $A$、$B$、$CD$ 为键，均属 BCNF。

    **2.** $AB^{+}=AC^{+}=U$，而 $A^{+}=\{A\}$、$B^{+}=\{B\}$、$C^{+}=\{C,B\}$ 非超键，故候选键为 $AB$、$AC$。$C\to B$ 左部非超键、右部为主属性，故 $R\in3\mathrm{NF}$ 但 $\notin\mathrm{BCNF}$。沿 $C\to B$ 分解为 $(B,C)$、$(A,C)$：交为 $C$ 且 $C\to B$，故无损；但 $G=\pi_{BC}(F)\cup\pi_{AC}(F)=\{C\to B\}$，$(AB)^{+}_{G}=AB$，$AB\to C$ 不再被蕴涵，故不保持依赖——在这个模式上到 BCNF 与保持依赖只能二选一。

## 相关页面

- 先修：[关系模型与查询](relational-model.md)（关系、键与代数记号）、[预备知识：集合、Peano 公理与可数集](../../../math/logic/preliminaries.md)（子集、幂集与有序对）。
- 后续：[存储引擎与索引](storage-index.md)（分解后的模式落到页与索引）、[查询处理与优化](query-processing.md)（连接代价与规划搜索）、[事务、并发与新型架构](transactions-architectures.md)（并发约束）。
- 相关：[数据库完整性与安全性](integrity-security.md)（键与约束的强制）、[对象关系数据库](object-relational.md)（1NF 与嵌套类型）、[数据库系统](index.md)、[命题演算](../../../math/logic/propositional.md)（可靠性与完备性的同构）。
