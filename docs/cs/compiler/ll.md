# 自顶向下语法分析

自顶向下分析从开始符号出发，按最左推导（leftmost derivation）为输入串构造语法树（syntax tree），是语法分析中最直观的路线。本页给出消除左递归、提取左公因子、首符号集与后继符号集、LL(1) 判别与预测分析表的构造，并说明栈驱动分析、递归下降与错误恢复。全页先刻画任务与接口，再改写文法、计算集合、填表并跟踪分析栈，最后讨论实现与适用边界。

!!! tip "前置与后续"
    前置：[文法和语言](grammar.md) 中的推导、语法树与产生式，以及 [词法分析与有穷自动机](lexer.md) 产生的记号流。后续：[自底向上语法分析](lr.md) 使用本页的首符号集与后继符号集构造分析表，[语法制导翻译与中间代码](sdt.md) 把语义动作接入分析过程。

## 1. 任务与接口

语法分析（syntax analysis）接在词法分析之后，把记号流组织成语法树。自顶向下路线从开始符号出发构造最左推导；若每个非终结符处只看一个记号就能选定产生式，分析就不需要回溯。以下固定文法 $G=(V_N,V_T,P,S)$，其中 $V_N\cap V_T=\varnothing$，$S\in V_N$，$L(G)$ 表示 $G$ 生成的句子集合，空串记作 $\varepsilon$；输入串 $w$ 后附加结束符 $\#$，记作 $w\#$，$\#$ 不属于 $V_T$。

!!! abstract "定义 1.1（自顶向下分析与 LL(1) 分析）"
    从开始符号 $S$ 出发，反复用产生式替换当前句型中的最左非终结符，得到输入串 $w$ 的最左推导，这一过程称为**自顶向下分析**（top-down parsing）。若分析器每一步只向前看一个输入记号就能唯一确定所用产生式而不回溯，称为**确定的自顶向下分析**；这种分析方式记作 **LL(1)**：第一个 L 表示从左到右扫描输入，第二个 L 表示构造最左推导，1 表示向前看一个记号。

    实现确定的自顶向下分析有两条等价路线：为每个非终结符编写一个递归子程序的**递归下降分析**（recursive descent），以及用栈和一张表驱动的**预测分析**（predictive parsing）。两者使用同一组判定条件，差别只在条件写进代码还是写进表。

朴素回溯（backtracking）先在多个候选中任选一个，失败后退回重试。它有两个代价：最坏情况下尝试次数随文法规模指数增长；已经执行的语义动作必须在回溯时撤销。确定的自顶向下分析要消除三类障碍：左递归使最左展开无限循环；候选式共享前缀或首符号相同，使一个记号不足以区分；候选式能推出空串时，还要看该非终结符后面可能跟哪些符号。本页第 2 节处理前两类文法障碍，第 3 节定义首符号集与后继符号集，第 4 节给出 LL(1) 判据与分析表，第 5 节讨论递归下降与错误恢复。

## 2. 消除左递归与提取左公因子

左递归与公共前缀都会让「只看一个记号」失效；它们不改变语言，但必须先改写成适合自顶向下分析的形式。以下假设 $G$ 已化简：每个非终结符都可达且能推出某个终结符串，因而不含无用产生式。

!!! abstract "定义 2.1（左递归）"
    若存在 $A\in V_N$ 与串 $\alpha\in(V_N\cup V_T)^*$ 使 $A\Rightarrow^+A\alpha$，称文法含**左递归**（left recursion）。若该推导只用一步，即存在产生式 $A\to A\alpha$，称为**直接左递归**（immediate left recursion）；否则称为**间接左递归**（indirect left recursion）。$A\to A$ 不贡献新句子，可先删去；下文定理按 $\alpha\ne\varepsilon$ 处理。直接左递归使最左展开一直停在 $A$ 上，分析器无法前进。

!!! abstract "定理 2.1（消除直接左递归）"
    设 $A\in V_N$ 的产生式为 $A\to A\alpha_1\mid\cdots\mid A\alpha_m\mid\beta_1\mid\cdots\mid\beta_n$，其中 $m\ge1$、$n\ge1$，$\alpha_i,\beta_j\in(V_N\cup V_T)^*$，$\alpha_i\ne\varepsilon$，每个 $\beta_j$ 都不以 $A$ 开头。用新非终结符 $A'$ 把关于 $A$ 的产生式替换为

    $$A\to\beta_1A'\mid\cdots\mid\beta_nA',\qquad A'\to\alpha_1A'\mid\cdots\mid\alpha_mA'\mid\varepsilon,$$

    其余产生式不变，得到 $G'$。则 $L(G')=L(G)$，且 $G'$ 不含关于 $A$ 的直接左递归。

??? note "证明"
    **要证**：记原文法为 $G$、新文法为 $G'$，则 $L(G')=L(G)$，并且 $G'$ 中所有以 $A$ 为左部的产生式都不以 $A$ 开头。

    若原文法中 $A$ 的推导依次使用了 $A\to A\alpha_{i_1},\dots,A\to A\alpha_{i_k}$，最后使用 $A\to\beta_j$。每次替换的是当前句型最左的 $A$，故

    $$A\Rightarrow A\alpha_{i_1}\Rightarrow A\alpha_{i_2}\alpha_{i_1}\Rightarrow\cdots\Rightarrow A\alpha_{i_k}\cdots\alpha_{i_1}\Rightarrow\beta_j\alpha_{i_k}\cdots\alpha_{i_1}.$$

    新文法先用 $A\to\beta_jA'$，再依次用 $A'\to\alpha_{i_k}A',\dots,A'\to\alpha_{i_1}A'$，最后用 $A'\to\varepsilon$，得到同一串；$k=0$ 时对应 $A\Rightarrow\beta_jA'\Rightarrow\beta_j$。其余产生式未变，故 $L(G)\subseteq L(G')$。

    反过来，$A'$ 的任意推导依次生成某个 $\alpha_{l_1},\dots,\alpha_{l_t}$ 后以 $\varepsilon$ 结束；把它接在 $\beta_j$ 后的串，在原文法中依次用 $A\to A\alpha_{l_t},\dots,A\to A\alpha_{l_1}$ 再用 $A\to\beta_j$ 即可得到。对 $A'$ 的展开次数归纳，得 $L(G')\subseteq L(G)$，故 $L(G')=L(G)$。改写后 $A$ 的候选都以 $\beta_j$ 开头，而 $\beta_j$ 不以 $A$ 开头，故不含关于 $A$ 的直接左递归。$\square$

对间接左递归，先把非终结符排序，再让每个 $A_i$ 的左递归化为直接左递归。输入为化简、不含 $\varepsilon$ 产生式且不含回路（不存在 $A\Rightarrow^+A$）的文法 $G$，输出为等价且无左递归的文法；排序、展开与替换都只在有限个非终结符和产生式上进行，新引入的辅助非终结符不参与后续排序，因此算法终止。步骤如下：

1. 将 $V_N$ 中非终结符任意排序为 $A_1,\dots,A_n$，令 $i=1$。
2. 对每个 $j<i$，把形如 $A_i\to A_j\gamma$ 的候选用 $A_j$ 的当前产生式 $A_j\to\delta_1\mid\cdots\mid\delta_k$ 展开为 $A_i\to\delta_1\gamma\mid\cdots\mid\delta_k\gamma$，直到 $A_i$ 的候选都不以 $A_j$ 开头。
3. 若 $A_i$ 有直接左递归，按定理 2.1 引入 $A_i'$ 改写；否则保留原产生式。
4. 令 $i\gets i+1$。若 $i\le n$ 返回第 2 步，否则输出文法。

第 2 步把下标更小的前导非终结符换成下标更大的非终结符串，第 3 步消去唯一可能仍以 $A_i$ 开头的候选；原非终结符的前导下标沿推导严格上升，新引入的 $A_i'$ 只出现在右部且其前面总有非空串，不会成为最左符号，故输出文法无左递归。这里每一步都保持语言：代入只把 $A_j$ 换成它的等价候选，直接左递归改写由定理 2.1 保证等价。例如 $S\to Aa\mid b$、$A\to Sc\mid d$：按 $S,A$ 排序，$A\to Sc$ 先用 $S$ 的候选展开为 $A\to Aac\mid bc$，再按定理 2.1 得 $A\to bcA'\mid dA'$、$A'\to acA'\mid\varepsilon$，而 $S\to Aa\mid b$ 不变。

公共前缀也造成选择困难：若 $A\to\alpha\beta_1\mid\cdots\mid\alpha\beta_k$（$\alpha\ne\varepsilon$、$k\ge2$），读到 $\alpha$ 之前无法决定走哪个分支。提取左公因子（left factoring）按下述步骤改写。输入为文法 $G$，输出为语言相同且任意两条候选都没有非空公共前缀的文法；候选数有限，每次合并都缩短或消去公共前缀，故终止。

1. 对每个非终结符，检查其候选之间是否存在非空公共前缀 $\alpha$。
2. 若存在，把 $A\to\alpha\beta_1\mid\cdots\mid\alpha\beta_k$ 改写为 $A\to\alpha A'$、$A'\to\beta_1\mid\cdots\mid\beta_k$。
3. 重复第 1–2 步，直到任意两条候选都没有非空公共前缀。

!!! abstract "命题 2.2（提取左公因子保持语言）"
    设 $G$ 含产生式 $A\to\alpha\beta_1\mid\cdots\mid\alpha\beta_k$（$\alpha\ne\varepsilon$、$k\ge2$），$G'$ 将其替换为 $A\to\alpha A'$、$A'\to\beta_1\mid\cdots\mid\beta_k$ 而其余产生式不变，则 $L(G')=L(G)$。

??? note "证明"
    **要证**：上述改写不改变文法生成的语言，即 $L(G')=L(G)$。

    在 $G$ 中，凡使用 $A\to\alpha\beta_i$ 的推导，在 $G'$ 中先把这一步换成 $A\Rightarrow\alpha A'$，再按原顺序展开 $\alpha$ 中的非终结符，最后用 $A'\Rightarrow\beta_i$；反之，$G'$ 中凡使用 $A\to\alpha A'$ 且随后用 $A'\to\beta_i$ 的推导，在 $G$ 中把这两步合并为 $A\to\alpha\beta_i$，$\alpha$ 中各非终结符的展开顺序不变。两文法的其余产生式相同，故推导可逐项对应，$L(G')=L(G)$。$\square$

消除左递归的代价是文法变得不直观：原本一眼能看出的左结合结构被改写成右递归的 $A'$，语法树也多出一层只生成空串的结点。因此在自底向上分析中可以保留左递归（见 [自底向上语法分析](lr.md)），而自顶向下分析必须先完成上述改写。

## 3. 首符号集与后继符号集

改写后的文法仍需回答两个问题：一个候选式能由哪些终结符开头；某个非终结符后面可能紧跟哪些符号。前者决定了「看到记号 $a$ 时能否选这条候选」，后者决定「候选推出空串时能否跳过该非终结符」。

!!! abstract "定义 3.1（首符号集）"
    设 $\alpha\in(V_N\cup V_T)^*$，$\alpha$ 的**首符号集**（first set）$\text{FIRST}(\alpha)$ 定义为

    $$\text{FIRST}(\alpha)=\{a\in V_T\mid \alpha\Rightarrow^*a\beta,\ \beta\in(V_N\cup V_T)^*\}\cup\{\varepsilon\mid\alpha\Rightarrow^*\varepsilon\}.$$

    即 $\alpha$ 能推出的所有串的首终结符之集；若 $\alpha$ 能推出空串，则 $\varepsilon$ 也属于 $\text{FIRST}(\alpha)$，并约定 $\text{FIRST}(\varepsilon)=\{\varepsilon\}$。

!!! abstract "定义 3.2（后继符号集）"
    设 $A\in V_N$，$A$ 的**后继符号集**（follow set）$\text{FOLLOW}(A)$ 定义为

    $$\text{FOLLOW}(A)=\{a\in V_T\mid S\Rightarrow^*\alpha Aa\beta,\ \alpha,\beta\in(V_N\cup V_T)^*\}\cup\{\#\mid S\Rightarrow^*\alpha A\}.$$

    即所有句型中紧跟在 $A$ 之后的终结符之集；若 $A$ 可以是某句型的最右符号，则结束符 $\#$ 属于 $\text{FOLLOW}(A)$。

首符号集按下列步骤计算。输入为文法 $G$，输出为每个 $X\in V_N$ 的 $\text{FIRST}(X)$ 与每个候选式右部的 $\text{FIRST}$；终止理由：$V_N$ 与 $V_T$ 有限，每轮只向集合并入已有元素，集合单调增大，至多 $|V_N|(|V_T|+1)$ 个元素，因此有限轮后稳定。

1. 对每个 $a\in V_T$ 置 $\text{FIRST}(a)=\{a\}$，置 $\text{FIRST}(\varepsilon)=\{\varepsilon\}$；对每个 $A\in V_N$ 先置 $\text{FIRST}(A)=\varnothing$。
2. 对每条产生式 $A\to Y_1Y_2\cdots Y_k$，从左到右依次处理 $Y_i$：把 $\text{FIRST}(Y_i)\setminus\{\varepsilon\}$ 并入 $\text{FIRST}(A)$；若 $\varepsilon\notin\text{FIRST}(Y_i)$，停止扫描这条产生式，否则继续看 $Y_{i+1}$。
3. 若右部为空，或第 2 步一直扫描到 $Y_k$ 且每个 $Y_i$ 都能推出空串，把 $\varepsilon$ 并入 $\text{FIRST}(A)$。
4. 重复第 2–3 步，直到所有 $\text{FIRST}$ 集不再变化。

$\varepsilon$ 的传播是这一步最容易错的地方：只有当前缀 $Y_1\cdots Y_{i-1}$ 都能推出空串时，$Y_i$ 的首终结符才能进入 $\text{FIRST}(A)$；若漏掉这个条件，后继符号的首终结符会被错误并入。对一般串 $\alpha=Y_1\cdots Y_k$，同样按第 2–3 步扫描即得 $\text{FIRST}(\alpha)$。

后继符号集按下列步骤计算。输入为 $G$，输出为每个 $A\in V_N$ 的 $\text{FOLLOW}(A)$；终止理由同前，规则只向集合并入元素而全集有限。

1. 置 $\text{FOLLOW}(S)=\{\#\}$，其余非终结符的 FOLLOW 集置为 $\varnothing$。
2. 对每条产生式 $A\to\alpha B\beta$（$B\in V_N$），把 $\text{FIRST}(\beta)\setminus\{\varepsilon\}$ 并入 $\text{FOLLOW}(B)$；若 $\beta\Rightarrow^*\varepsilon$（包括 $\beta$ 为空串的情形），再把 $\text{FOLLOW}(A)$ 并入 $\text{FOLLOW}(B)$。
3. 重复第 2 步，直到所有 FOLLOW 集不再变化。

规则 2 的 $\varepsilon$ 分支表示「$A$ 的后面」向上传播：$\beta$ 可空时，$B$ 的后继符号与 $A$ 的后继符号相同。$\#$ 只由步骤 1 进入，但会沿这条传播链到达 $S$ 右侧所有可空后缀的非终结符；若漏写步骤 1 或漏掉 $\varepsilon$ 分支，句尾的 $\#$ 就会丢失。首符号集与后继符号集都是对整条文法定义的量（不动点），增删产生式时要对整条文法重新计算，不能只修补受影响的几项。

!!! example "例 3.1（计算 FIRST 与 FOLLOW）"
    文法：$E\to TE'$，$E'\to+TE'\mid\varepsilon$，$T\to FT'$，$T'\to*FT'\mid\varepsilon$，$F\to(E)\mid\text{id}$。求各非终结符的 FIRST 与 FOLLOW 集。

??? note "解答"
    **目标**：算出 $E,E',T,T',F$ 五个非终结符的 FIRST 集与 FOLLOW 集。

    **FIRST**：由 $F\to(E)\mid\text{id}$ 得 $\text{FIRST}(F)=\{(,\text{id}\}$；$T\to FT'$ 的 $F$ 不能推出空串，故 $\text{FIRST}(T)=\{(,\text{id}\}$；同理 $\text{FIRST}(E)=\{(,\text{id}\}$。由 $E'\to+TE'\mid\varepsilon$ 得 $\text{FIRST}(E')=\{+,\varepsilon\}$，由 $T'\to*FT'\mid\varepsilon$ 得 $\text{FIRST}(T')=\{*,\varepsilon\}$。

    **FOLLOW**：$\#\in\text{FOLLOW}(E)$，又由 $F\to(E)$ 得 $)\in\text{FOLLOW}(E)$，故 $\text{FOLLOW}(E)=\{),\#\}$。由 $E\to TE'$ 得 $\text{FOLLOW}(E')\supseteq\text{FOLLOW}(E)=\{),\#\}$；由 $E'\to+TE'$ 得 $+\in\text{FOLLOW}(T)$，又因 $E'$ 可空，$\text{FOLLOW}(E')\subseteq\text{FOLLOW}(T)$，故 $\text{FOLLOW}(T)=\{+,),\#\}$。由 $T\to FT'$ 与 $T'\to*FT'$ 同理得 $\text{FOLLOW}(T')=\{+,),\#\}$ 与 $\text{FOLLOW}(F)=\{*,+,),\#\}$。$\square$

## 4. LL(1) 判别与预测分析表

有了首符号集与后继符号集，就能把「一个记号决定候选」写成可检查的条件，并把条件落成预测分析表（predictive parsing table）。表同时给出两种实现共用的动作：栈顶是非终结符 $A$、当前输入是 $a$ 时，查 $M[A,a]$。

!!! abstract "定义 4.1（LL(1) 文法）"
    设 $G$ 是已化简文法。若对每个 $A\in V_N$ 的任意两条不同候选 $\alpha,\beta$，都满足：

    (1) $\text{FIRST}(\alpha)\cap\text{FIRST}(\beta)=\varnothing$；

    (2) 若 $\alpha\Rightarrow^*\varepsilon$，则 $\text{FIRST}(\beta)\cap\text{FOLLOW}(A)=\varnothing$；对称地，若 $\beta\Rightarrow^*\varepsilon$，则 $\text{FIRST}(\alpha)\cap\text{FOLLOW}(A)=\varnothing$，

    则称 $G$ 为 **LL(1) 文法**。条件 (1) 禁止两个候选以同一终结符开头；条件 (2) 禁止可空候选与另一候选在后继符号上重叠。

!!! abstract "定理 4.1（LL(1) 与预测分析表）"
    设 $G$ 是化简文法。令 $M$ 的行标为 $V_N$、列标为 $V_T\cup\{\#\}$，初值全为空白。按规则填入：对每条 $A\to\alpha$，对每个 $a\in\text{FIRST}(\alpha)\setminus\{\varepsilon\}$ 令 $M[A,a]$ 含 $A\to\alpha$；若 $\varepsilon\in\text{FIRST}(\alpha)$，再对每个 $b\in\text{FOLLOW}(A)$ 令 $M[A,b]$ 含 $A\to\alpha$。则每个格子至多含一条候选（不存在多重入口）当且仅当 $G$ 是 LL(1) 文法。

??? note "证明"
    **要证**：两个方向——(1) 若某格 $M[A,a]$ 含两条不同候选，则 $G$ 不是 LL(1)；(2) 若 $G$ 不是 LL(1)，则某格含两条不同候选。

    先证 (1)。设 $M[A,a]$ 同时含 $A\to\alpha$ 与 $A\to\beta$。每条候选进入该格有两种理由：$a\in\text{FIRST}(\cdot)\setminus\{\varepsilon\}$，或该候选可空且 $a\in\text{FOLLOW}(A)$。若两条都属第一种，则 $a\in\text{FIRST}(\alpha)\cap\text{FIRST}(\beta)$，违反条件 (1)；若一条属第一种、另一条属第二种，不妨设 $a\in\text{FIRST}(\alpha)$、$\beta\Rightarrow^*\varepsilon$、$a\in\text{FOLLOW}(A)$，则 $\text{FIRST}(\alpha)\cap\text{FOLLOW}(A)\ne\varnothing$，违反条件 (2)；若两条都属第二种，则 $\alpha,\beta$ 都可空，于是 $\varepsilon\in\text{FIRST}(\alpha)\cap\text{FIRST}(\beta)$，仍违反条件 (1)。故 $G$ 不是 LL(1)。

    再证 (2)。设 $G$ 不是 LL(1)，则存在 $A$ 的两条不同候选 $\alpha,\beta$ 违反条件 (1) 或 (2)。若违反 (1)，取 $a\in\text{FIRST}(\alpha)\cap\text{FIRST}(\beta)$。当 $a\in V_T$ 时，两条候选都经第一种理由进入 $M[A,a]$；当 $a=\varepsilon$ 时，$\alpha,\beta$ 都可空，由于 $G$ 已化简，$A$ 可达且 $\text{FOLLOW}(A)\ne\varnothing$（否则 $A$ 之后的符号串全可推出空串，$\#$ 会进入 $\text{FOLLOW}(A)$），任取 $b\in\text{FOLLOW}(A)$，两条候选都经第二种理由进入 $M[A,b]$。若违反 (2)，不妨设 $\alpha\Rightarrow^*\varepsilon$ 且存在 $a\in\text{FIRST}(\beta)\cap\text{FOLLOW}(A)$，则 $\alpha$ 经第二种理由、$\beta$ 经第一种理由进入 $M[A,a]$。两种情形都出现多重入口。$\square$

由定理 4.1，判别一个文法是否 LL(1) 只需三步：求首符号集与后继符号集、按规则填表、检查是否有格子被填入两条产生式。注意「表能填出来」并不等于「文法是 LL(1)」：填表对任何化简文法都能进行，一格出现两条产生式正是失败的判据；若为避免冲突而删去其中一条，得到的表也不再与原文法等价。

预测分析表的构造按下列步骤进行。输入为化简文法 $G$ 与各首符号集、后继符号集，输出为表 $M$；步骤 2–3 各扫描产生式一次，故在有限步内结束。

1. 画出 $|V_N|$ 行、$|V_T|+1$ 列的空表，行标为 $V_N$，列标为 $V_T\cup\{\#\}$。
2. 对每条产生式 $A\to\alpha$ 与每个 $a\in\text{FIRST}(\alpha)\setminus\{\varepsilon\}$，把 $A\to\alpha$ 写入 $M[A,a]$。
3. 若 $\varepsilon\in\text{FIRST}(\alpha)$，对每个 $b\in\text{FOLLOW}(A)$ 把 $A\to\alpha$ 写入 $M[A,b]$。
4. 若某格出现两条不同产生式，报告冲突并判定文法不是 LL(1)；否则按定理 4.1 判定为 LL(1)。

这张表的读法是：行 $A$ 与列 $a$ 的交点给出栈顶为 $A$、当前输入为 $a$ 时应选的产生式；空白表示出错；$\#$ 列处理输入结束的情形。候选 $A\to\alpha$ 对应的列集合是 $\text{FIRST}(\alpha)\setminus\{\varepsilon\}$，若 $\alpha$ 可空再并上 $\text{FOLLOW}(A)$，称为该候选的**预测集合**（predict set）。表的大小是 $|V_N|(|V_T|+1)$，与文法规模成正比；实现时把空白编码为错误码，把产生式编号存入格子，一步查表就是一次数组访问。

栈驱动分析器按下列步骤工作。输入为已填好的 LL(1) 表 $M$ 与输入串 $w\#$，输出为接受或出错；每一步要么消耗一个输入记号，要么按产生式展开一个非终结符，按第 2 节改写后文法无左递归，且分析表无冲突时同一非终结符不会在同一输入位置被反复展开，因此展开次数有限，分析必在有限步内接受或报错。初始栈为 $\#S$（$\#$ 在栈底，$S$ 在栈顶），每一步比较栈顶 $X$ 与当前输入记号 $a$。

1. 若 $X=a=\#$，接受输入，分析结束。
2. 若 $X=a\in V_T$，弹出 $X$ 并读入下一个记号，继续。
3. 若 $X\in V_N$，查 $M[X,a]$：若为空白，报错；否则设表项为 $X\to Y_1\cdots Y_k$，弹出 $X$ 后把 $Y_k,\dots,Y_1$ 依次压栈（使 $Y_1$ 位于栈顶），继续。
4. 若 $X$ 与 $a$ 不匹配（包括 $X=\#$ 而 $a\ne\#$，或 $X\in V_T$ 而 $X\ne a$），报错。

栈按从栈底到栈顶书写时，$X$ 是右端符号；把 $X\to Y_1\cdots Y_k$ 的右部反序压栈，正是为了让 $Y_1$ 先与输入比较。

## 5. 递归下降、错误恢复与 LL(1) 的边界

把第 4 节的表换成代码，就是递归下降分析；两者都使用同一组由首符号集与后继符号集决定的预测集合。分析失败时，表项的空白直接给出错误位置，接下来要决定如何恢复并继续分析。

!!! abstract "定义 5.1（递归下降分析程序）"
    为每个非终结符 $A$ 编写一个以 $A$ 为名的递归子程序。子程序查看当前记号 $a$，在 $A$ 的候选中选择预测集合包含 $a$ 的那一条，然后按所选候选 $A\to Y_1\cdots Y_k$ 的右部从左到右处理：$Y_i\in V_T$ 时与当前记号匹配并读入下一个记号，$Y_i\in V_N$ 时调用 $Y_i$ 对应的子程序；若选中 $\varepsilon$，子程序直接返回。这样一组相互调用的子程序称为**递归下降分析程序**（recursive-descent parser）。

递归下降分析程序的构造按下列步骤进行。输入为 LL(1) 文法 $G$ 与记号流，输出为语法树或错误；每个非终结符对应一个子程序，子程序个数有限，由于文法无左递归，同一非终结符的递归调用之间必先消耗输入记号，故分析终止。

1. 对每个 $A\in V_N$ 建立一个子程序，名字为 $A$。
2. 在 $A$ 的子程序中，按候选的预测集合分支：当前记号属于哪个集合就选择哪条候选。
3. 对选中候选 $A\to Y_1\cdots Y_k$ 的右部从左到右：终结符与当前记号匹配并读入下一个记号，非终结符调用对应子程序。
4. 若当前记号不属于任何候选的预测集合，报错；若同一记号属于两个候选的预测集合，说明文法不是 LL(1)，应先按第 2–4 节改写文法。

递归下降不需要预先计算并存储整张表，代码结构与文法结构同构，便于插入语义动作；但文法修改后必须同步修改代码。表驱动把文法与程序分离，表的大小为 $|V_N|(|V_T|+1)$，便于由工具从文法自动生成分析器。两种实现都要求文法是 LL(1)，遇到左递归或公共前缀时必须先按第 2 节改写。

LL(1) 分析器在表项为空白时报错，错误位置就是当前输入记号 $a$；若 $a\in\text{FOLLOW}(A)$，说明栈顶 $A$ 本应在此结束，可以先弹出 $A$ 而不消耗输入，再继续分析。常用的恢复策略有两种：

- **应急恢复**（panic-mode recovery）：发现错误后丢弃输入记号，直到遇到同步集合中的记号；同步集合通常取 $A$ 的 $\text{FOLLOW}(A)$，再加上设计者指定的分隔符（如分号、end），然后弹出栈顶继续分析。
- **短语层恢复**（phrase-level recovery）：在出错处插入或删除少量记号，使当前短语能继续分析；例如缺少右括号时补一个再继续。

两种策略可以组合：先用应急恢复把分析拉回同步点，再用短语层恢复处理局部缺失。同步集合太窄会漏报，太宽会把一个错误报成一片；恢复的目标不是「纠正」程序，而是尽量只报告一次错误并保证后续分析不被连锁错误淹没。例如 PL/0 的语法分析程序把语句的同步集合取为分号与 end，表达式出错时跳到下一个运算符或右括号。

LL(1) 的能力边界也很清楚：它要求文法无左递归、各候选的预测集合两两不交，而许多程序设计语言的自然文法并不直接满足这些条件；改写虽然能消除左递归与公共前缀，却可能改变结合性、增加非终结符，并仍可能留下无法由改写消除的冲突。遇到这类文法，自底向上分析（见 [自底向上语法分析](lr.md)）通常更自然，它能处理含左递归的文法并把冲突的消解放在构造分析表时处理。

## 例题

!!! example "例 6.1（构造预测分析表并分析句子）"
    对文法 $E\to TE'$，$E'\to+TE'\mid\varepsilon$，$T\to FT'$，$T'\to*FT'\mid\varepsilon$，$F\to(E)\mid\text{id}$，构造预测分析表，并用它分析输入串 $\text{id}+\text{id}*\text{id}$。

??? note "解答"
    **目标**：填出该文法的预测分析表，并给出分析该串的栈、剩余输入与动作序列。

    由例 3.1 的 FIRST 与 FOLLOW，按第 4 节的规则填表（空白表示出错）：

    | 非终结符 | id | + | * | ( | ) | # |
    | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
    | $E$ | $E\to TE'$ | | | $E\to TE'$ | | |
    | $E'$ | | $E'\to+TE'$ | | | $E'\to\varepsilon$ | $E'\to\varepsilon$ |
    | $T$ | $T\to FT'$ | | | $T\to FT'$ | | |
    | $T'$ | | $T'\to\varepsilon$ | $T'\to*FT'$ | | $T'\to\varepsilon$ | $T'\to\varepsilon$ |
    | $F$ | $F\to\text{id}$ | | | $F\to(E)$ | | |

    表中没有一格被填入两条产生式，故由定理 4.1 该文法是 LL(1) 的。分析 $\text{id}+\text{id}*\text{id}$ 时，栈按从栈底到栈顶书写，轨迹如下：

    | 栈（栈底→栈顶） | 剩余输入 | 动作 |
    | :--- | :--- | :--- |
    | $\#E$ | $\text{id}+\text{id}*\text{id}\#$ | 初始 |
    | $\#E'T$ | $\text{id}+\text{id}*\text{id}\#$ | $E\to TE'$ |
    | $\#E'T'F$ | $\text{id}+\text{id}*\text{id}\#$ | $T\to FT'$ |
    | $\#E'T'\text{id}$ | $\text{id}+\text{id}*\text{id}\#$ | $F\to\text{id}$ |
    | $\#E'T'$ | $+\text{id}*\text{id}\#$ | 匹配 id |
    | $\#E'$ | $+\text{id}*\text{id}\#$ | $T'\to\varepsilon$ |
    | $\#E'T+$ | $+\text{id}*\text{id}\#$ | $E'\to+TE'$ |
    | $\#E'T$ | $\text{id}*\text{id}\#$ | 匹配 + |
    | $\#E'T'F$ | $\text{id}*\text{id}\#$ | $T\to FT'$ |
    | $\#E'T'\text{id}$ | $\text{id}*\text{id}\#$ | $F\to\text{id}$ |
    | $\#E'T'$ | $*\text{id}\#$ | 匹配 id |
    | $\#E'T'F*$ | $*\text{id}\#$ | $T'\to*FT'$ |
    | $\#E'T'F$ | $\text{id}\#$ | 匹配 * |
    | $\#E'T'\text{id}$ | $\text{id}\#$ | $F\to\text{id}$ |
    | $\#E'T'$ | $\#$ | 匹配 id |
    | $\#E'$ | $\#$ | $T'\to\varepsilon$ |
    | $\#$ | $\#$ | $E'\to\varepsilon$ |
    | $\#$ | $\#$ | 接受 |

    每一步都只查看当前输入记号与栈顶符号；最后的接受条件为栈顶与输入同时到达 $\#$。$\square$

!!! example "例 6.2（悬挂 else 文法不是 LL(1)）"
    文法 $S\to\text{if }E\text{ then }S\text{ else }S\mid\text{if }E\text{ then }S\mid a$。先提取左公因子，再判断改写后的文法是否为 LL(1)，并指出冲突。

??? note "解答"
    **目标**：说明提取左公因子后的文法仍不是 LL(1)，并指出分析表冲突的位置。

    原文法的前两个候选都以 if 开头，它本身有二义性（ambiguity）：else 可匹配内层 if，也可匹配外层 if。提取左公因子得

    $$S\to\text{if }E\text{ then }S S'\mid a,\qquad S'\to\text{else }S\mid\varepsilon.$$

    此时 $S$ 的两个候选首符号集分别为 $\{\text{if}\}$ 与 $\{a\}$，已不相交；但 $S'$ 的两条候选为 $\text{else }S$ 与 $\varepsilon$。由于 $S$ 为开始符号，且 $S$ 后面可跟 $S'$ 的首符号 else，$\text{FOLLOW}(S)\supseteq\{\#,\text{else}\}$；又 $S'$ 在 $S\to\text{if }E\text{ then }S S'$ 末尾而 $S$ 在 $S'\to\text{else }S$ 末尾，故 $\text{FOLLOW}(S')=\text{FOLLOW}(S)\supseteq\{\text{else},\#\}$。对 $\varepsilon$ 候选使用定义 4.1 的条件 (2)，要求 $\text{FIRST}(\text{else }S)\cap\text{FOLLOW}(S')=\varnothing$，而该交集含 else，违反条件 (2)。等价地，在预测分析表中 $M[S',\text{else}]$ 会同时填入 $S'\to\text{else }S$（由 FIRST）与 $S'\to\varepsilon$（由 FOLLOW），一格出现两条产生式，因此改写后的文法仍不是 LL(1)。看到 else 时，确定的自顶向下分析无法判断它是当前 $S'$ 的分支还是外层结构的一部分；要确定地分析这种语言，需要更强的分析技术，见 [自底向上语法分析](lr.md)。$\square$

## 习题

1. 消除文法 $S\to Aa\mid b$，$A\to Sc\mid d$ 的左递归，写出改写后的文法（$S$ 为开始符号）。
2. 判断文法 $A\to aB\mid\varepsilon$，$B\to bA\mid c$ 是否为 LL(1)，若不是请指出冲突；若是，写出判定依据（$A$ 为开始符号）。

??? note "习题答案"
    **1.** 按 $S,A$ 排序。$S\to Aa\mid b$ 没有左递归；$A\to Sc\mid d$ 先用 $S$ 的候选展开为 $A\to Aac\mid bc\mid d$，再按定理 2.1 得

    $$S\to Aa\mid b,\qquad A\to bcA'\mid dA',\qquad A'\to acA'\mid\varepsilon.$$

    **2.** $\text{FIRST}(A)=\{a,\varepsilon\}$，$\text{FIRST}(B)=\{b,c\}$，$\text{FOLLOW}(A)=\text{FOLLOW}(B)=\{\#\}$（$A$ 为开始符号；$B$ 在 $A\to aB$ 的末尾，$A$ 在 $B\to bA$ 的末尾，两者互相传播，且只有开始符号带来 $\#$）。对 $A\to aB\mid\varepsilon$：两个候选的 FIRST 集为 $\{a\}$ 与 $\{\varepsilon\}$，交为空；$\varepsilon$ 候选还要求 $\text{FIRST}(aB)\cap\text{FOLLOW}(A)=\{a\}\cap\{\#\}=\varnothing$，成立。对 $B\to bA\mid c$：$\{b\}\cap\{c\}=\varnothing$，且都不可空。故该文法是 LL(1) 的。

## 相关页面

- 先修：[文法和语言](grammar.md)、[词法分析与有穷自动机](lexer.md)
- 后续：[自底向上语法分析](lr.md)、[语法制导翻译与中间代码](sdt.md)
- 同一流水线：[编译程序与编译过程](intro.md)、[运行时存储组织与符号表](runtime.md)；术语对照见 [术语表（中英对照）](../../appendix/glossary.md)
