# 词法分析与有穷自动机

词法分析（lexical analysis）把源程序的字符流切分成词法记号，是语法分析（syntax analysis）的输入。本页先规定词法分析器的任务与接口，再用正规式（regular expression）与右线性文法（right-linear grammar）描述记号模式，并给出从正规式到最小有穷自动机（finite automaton）的构造算法与最小性结论。全页沿「正规式 → Thompson 构造（Thompson construction）→ 子集构造 → 有穷自动机化简 → lex」推进。

!!! tip "前置与后续"
    前置：[文法和语言](grammar.md) 中的 Chomsky 分类、正规文法（regular grammar）与定理 3.1（右线性文法与有穷自动机等价）；[编译程序与编译过程](intro.md) 中的阶段划分。后续：[自顶向下语法分析](ll.md)、[自底向上语法分析](lr.md)；[语法制导翻译与中间代码](sdt.md) 也使用本页的记号流。

## 1. 词法分析的任务与接口

语法分析按记号工作，因此编译前端的第一遍要把字符流变成记号流；本节规定词法分析器的基本对象与接口。

!!! abstract "定义 1.1（词法单元、模式与词法记号）"
    设 $\Sigma$ 为字母表。源程序中实际出现的一段字符序列称为**词法单元**（lexeme），如标识符 `position`、整数 `60`、符号 `:=`。描述同一类词法单元形状的规则称为**模式**（pattern），通常用正规式（定义 2.1）给出，如标识符的模式为 $\text{letter}(\text{letter}\mid\text{digit})^*$，其中 letter、digit 分别表示字母类与数字类。

    词法分析程序的输出称为**词法记号**（token），是形如〈记号名, 属性值〉的二元组：记号名是同类词法单元共用的抽象名，属性值区分同类中的不同单元（如符号表指针或常数值）。例如 `position := initial + rate * 60` 的记号流为〈id,1〉〈assign〉〈id,2〉〈+〉〈id,3〉〈*〉〈num,60〉，其中 1、2、3 是标识符在符号表中的位置。空白与注释被删除，位置信息保留供报错。

!!! abstract "定义 1.2（独立扫描与调用返回两种接口）"
    **独立扫描方式**：词法分析作为单独的一遍运行，把记号写入中间文件，语法分析再从该文件读取。

    **调用返回方式**：词法分析器是一个子程序，语法分析每需要一个记号就调用它一次并立即返回；现代编译器大多采用这种方式。

    分离的理由是词法规则与语法规则的形式工具不同，而且扫描快、设备细节被隔离；词法分析器还负责跳过空白与注释、登记标识符、转换数字、统计行号并报告词法错误。

## 2. 正规式与正规文法

记号模式必须用有限描述覆盖无穷多个词法单元；正规式给出这种描述的递归语法。

!!! abstract "定义 2.1（正规式）"
    记空串为 $\varepsilon$，$|w|$ 为串 $w$ 的长度，$x^n$ 为串 $x$ 自连接 $n$ 次（$x^0=\varepsilon$）。$\Sigma^*$ 为 $\Sigma$ 上所有有限串之集；对语言 $L\subseteq\Sigma^*$，$L^*$ 为 $L$ 中串任意次连接之集（含 $\varepsilon$）。$\Sigma$ 上的**正规式**按下列规则递归定义，每个正规式 $r$ 表示语言 $L(r)\subseteq\Sigma^*$：

    - $\varepsilon$ 与 $\varnothing$ 是正规式，$L(\varepsilon)=\{\varepsilon\}$，$L(\varnothing)=\varnothing$；对每个 $a\in\Sigma$，$a$ 是正规式，$L(a)=\{a\}$；
    - 若 $r,s$ 是正规式，则 $(r)\mid(s)$、$(r)(s)$、$(r)^*$ 也是正规式，分别表示 $L(r)\cup L(s)$、$L(r)L(s)$、$L(r)^*$；
    - 有限次使用上述规则得到的表达式才是正规式。

    优先级从高到低为闭包、连接、选择；如 $(a\mid b)^*abb$ 描述所有以 $abb$ 结尾的串。

3 型文法（正规文法）与正规式、有穷自动机（定义 3.1）刻画同一类语言，这类语言称为**正规语言**（regular language）；右线性文法 $G$ 生成的语言记为 $L(G)$，右线性文法与有穷自动机的等价见 [文法和语言](grammar.md) 定理 3.1。本页随后给出正规式到有穷自动机的构造。

## 3. 有穷自动机与子集构造

正规式描述语言，有穷自动机执行识别；本节先给出两类有穷自动机的定义，再用 Thompson 构造与子集构造完成从正规式到确定的有穷自动机的转换。

!!! abstract "定义 3.1（DFA 与 NFA）"
    **确定的有穷自动机**（deterministic finite automaton，DFA）是五元组 $M=(Q,\Sigma,\delta,q_0,F)$：$Q$ 为状态集，$\Sigma$ 为输入字母表，$q_0\in Q$ 为初态，$F\subseteq Q$ 为终态集，$\delta:Q\times\Sigma\to Q$ 为**全函数**（每个状态对每个输入符号恰有一个后继）。

    **不确定的有穷自动机**（nondeterministic finite automaton，NFA）的转移函数为 $\delta:Q\times(\Sigma\cup\{\varepsilon\})\to 2^Q$，其中 $2^Q$ 是 $Q$ 的幂集。$\varepsilon\text{-}CLOSURE(q)$（$\varepsilon$ 闭包）是从 $q$ 只沿 $\varepsilon$ 边可达的状态集（含 $q$ 自身）；$\varepsilon$ 边不消耗输入。

    对任意 $w\in\Sigma^*$，扩展转移函数 $\hat\delta$ 定义为：DFA 的 $\hat\delta:Q\times\Sigma^*\to Q$ 满足 $\hat\delta(q,\varepsilon)=q$、$\hat\delta(q,wa)=\delta(\hat\delta(q,w),a)$；NFA 的 $\hat\delta:Q\times\Sigma^*\to 2^Q$ 满足 $\hat\delta(q,\varepsilon)=\varepsilon\text{-}CLOSURE(q)$、$\hat\delta(q,wa)=\varepsilon\text{-}CLOSURE\bigl(\bigcup_{p\in\hat\delta(q,w)}\delta(p,a)\bigr)$。DFA 接受 $w$ 当且仅当 $\hat\delta(q_0,w)\in F$，NFA 接受 $w$ 当且仅当 $\hat\delta(q_0,w)\cap F\neq\varnothing$；二者的差别只在下一状态是否唯一。自动机 $M$ 识别的语言记为 $L(M)$，即 $M$ 接受的全部串之集。

Thompson 构造的输入是正规式 $r$，输出是 NFA $N_r$；每步只增加常数个状态与边，$r$ 的构造树有限，故终止。按下列步骤执行（$r$ 的子式分别记为 $r_1,r_2$）：

1. 基础：$r=\varepsilon$ 取 $\varepsilon$ 边连接的初、终态；$r=a$ 取标 $a$ 的边；$r=\varnothing$ 取不连边的初、终态。
2. 并：$r_1\mid r_2$ 新建 $s,f$，从 $s$ 用 $\varepsilon$ 边连到两子初态，从两子终态用 $\varepsilon$ 边连到 $f$。
3. 连接：$r_1r_2$ 用 $\varepsilon$ 边把 $r_1$ 终态连到 $r_2$ 初态。
4. 闭包：$r_1^*$ 新建 $s,f$，加 $\varepsilon$ 边 $s\to$ 子初态、子终态$\to f$、$s\to f$、子终态$\to$ 子初态。

最易错的是并、闭包处漏画 $\varepsilon$ 边或把子终态直接当成新终态；这些边决定后续的 $\varepsilon$ 闭包，漏画会改变识别语言。

!!! abstract "定理 3.1（Thompson 构造的正确性）"
    设 $r$ 是正规式，$N_r$ 是按上述步骤构造的 NFA。则 $L(N_r)=L(r)$，且 $N_r$ 的状态数与边数均为 $O(|r|)$，其中 $|r|$ 为 $r$ 中符号数。

??? note "证明"
    **要证**：对任意正规式 $r$，$N_r$ 识别且仅识别 $L(r)$，且其规模为 $O(|r|)$。

    对 $r$ 的结构归纳。基础 $r=\varepsilon,a,\varnothing$ 时，首尾状态间的 $\varepsilon$ 边、$a$ 边或无边恰好识别 $L(r)$。

    并情形：从新初态经 $\varepsilon$ 边只能进入 $N_{r_1}$ 或 $N_{r_2}$，且只能经其终态的 $\varepsilon$ 边到新终态，故接受串集为 $L(r_1)\cup L(r_2)$。连接情形：$N_{r_1}$ 的终态经新增 $\varepsilon$ 边进入 $N_{r_2}$，任一接受计算在连接处把输入串切成 $xy$，其中 $x\in L(r_1)$、$y\in L(r_2)$，反之亦然。

    闭包情形：新初态可经 $\varepsilon$ 边直接到新终态（对应空串），也可进入 $N_{r_1}$；每从 $N_{r_1}$ 终态经 $\varepsilon$ 边回到子初态即可再走一遍，故恰好识别有限次连接 $L(r_1)^*$。规模上每步只增加常数个状态与边，归纳得 $O(|r|)$。$\square$

子集构造的输入是 NFA $N=(Q_N,\Sigma,\delta_N,q_0,F_N)$，输出是 DFA $D=(Q_D,\Sigma,\delta_D,q_D,F_D)$；子集最多 $2^{|Q_N|}$ 个，故终止。按下列步骤执行：

1. 令 $T_0=\varepsilon\text{-}CLOSURE(q_0)$，以 $T_0$ 为初态 $q_D$，把 $T_0$ 加入状态表并置未标记。
2. 取一个未标记子集 $T$，对每个 $a\in\Sigma$ 算 $U=\varepsilon\text{-}CLOSURE\bigl(\bigcup_{p\in T}\delta_N(p,a)\bigr)$；若 $U$ 不在状态表中则加入并置未标记；无论 $U$ 是否已在表中，都置 $\delta_D(T,a)=U$。
3. 重复第 2 步直到没有未标记子集；状态表中出现的子集构成 $Q_D$，含 $F_N$ 中状态的子集为终态，构成 $F_D$。

状态表最多有 $2^{|Q_N|}$ 个子集，故终止；最易错的是漏掉转移后的 $\varepsilon$ 闭包。

!!! abstract "定理 3.2（子集构造，NFA 与 DFA 等价）"
    设 $N=(Q_N,\Sigma,\delta_N,q_0,F_N)$ 是 NFA。按上述步骤构造的 DFA $D=(Q_D,\Sigma,\delta_D,q_D,F_D)$ 满足 $L(D)=L(N)$，且 $|Q_D|\le 2^{|Q_N|}$。这个构造称为**子集构造**（subset construction）。

??? note "证明"
    **要证**：按上述步骤得到的 $D$ 满足 $L(D)=L(N)$，且 $|Q_D|\le 2^{|Q_N|}$。

    对 $|w|$ 归纳证 $\hat\delta_D(q_D,w)=\hat\delta_N(q_0,w)$，其中 $\hat\delta_D,\hat\delta_N$ 分别为 $D,N$ 的扩展转移函数。$|w|=0$ 时两边都是 $\varepsilon\text{-}CLOSURE(q_0)=q_D$。

    归纳步中，记 $T=\hat\delta_D(q_D,w)$，则 $\hat\delta_D(q_D,wa)=\delta_D(T,a)=\varepsilon\text{-}CLOSURE\bigl(\bigcup_{p\in T}\delta_N(p,a)\bigr)$（步骤 2），再由归纳假设 $T=\hat\delta_N(q_0,w)$ 与 $\hat\delta_N$ 的递归式，右端等于 $\hat\delta_N(q_0,wa)$。故 $w\in L(D)$ 当且仅当 $\hat\delta_N(q_0,w)\cap F_N\neq\varnothing$，即 $w\in L(N)$；$Q_D$ 由 $Q_N$ 的子集组成，故 $|Q_D|\le 2^{|Q_N|}$。$\square$

!!! example "例 3.1（由正规式构造 DFA）"
    用 Thompson 构造与子集构造，构造识别 $(a\mid b)^*abb$ 的 DFA。

??? note "解答"
    **目标**：给出识别 $(a\mid b)^*abb$ 的 DFA 及其转移表，并用输入串检验。

    取识别该正规式的 NFA（Thompson 构造的等价简化）：状态 $0$ 为初态，读 $a,b$ 自环回 $0$，另有 $0\xrightarrow{a}1$、$1\xrightarrow{b}2$、$2\xrightarrow{b}3$，终态为 $3$。

    子集构造：$T_0=\varepsilon\text{-}CLOSURE(0)=\{0\}$，逐个计算转移得 $A=\{0\}$、$B=\{0,1\}$、$C=\{0,2\}$、$D=\{0,3\}$（$A,B,C,D$ 依次由空前缀、$a$、$ab$、$abb$ 首次到达）。这张表是 DFA 的转移函数，行是状态、列是输入符号：

    | 状态 | a | b |
    | :--- | :--- | :--- |
    | $A$ | $B$ | $A$ |
    | $B$ | $B$ | $C$ |
    | $C$ | $B$ | $D$ |
    | $D$ | $B$ | $A$ |

    表中每个状态对 $a,b$ 都有唯一后继，即 $\delta$ 为全函数；终态集为 $\{D\}$。$abab$ 沿 $A\to B\to C\to B\to C$ 停在非终态，拒绝；$aabb$ 沿 $A\to B\to B\to C\to D$，接受。$\square$

## 4. DFA 的化简

子集构造得到的自动机可能含等价状态与死状态；化简在不改变语言的条件下合并等价状态，得到状态数最少的确定的有穷自动机。

!!! abstract "定义 4.1（状态的等价、可区分与死状态）"
    设 DFA $M=(Q,\Sigma,\delta,q_0,F)$，$p,q\in Q$。记右语言 $L_p=\{w\in\Sigma^*\mid \hat\delta(p,w)\in F\}$；若 $L_p=L_q$，称 $p,q$ **等价**，否则称二者**可区分**，使二者接受性不同的串 $w$ 称为区分串。从初态读任何串都到不了的**不可达状态**可删；可达的**死状态**（永远到不了终态）只能合并为一个陷阱状态，不能删——删去会使 $\delta$ 不再是全函数，而 DFA 要求 $\delta:Q\times\Sigma\to Q$ 全定义。

!!! abstract "定理 4.1（最小 DFA 的存在性与唯一性）"
    设 $M=(Q,\Sigma,\delta,q_0,F)$ 是 DFA。则存在 DFA $M'$ 使 $L(M')=L(M)$ 且 $M'$ 的状态数不多于任何与 $M$ 等价的 DFA；这样的 $M'$ 在状态重新命名意义下唯一（即同构意义下唯一），称为 $M$ 的**最小 DFA**（minimal DFA）。

??? note "证明"
    **要证**：(1) 从终态／非终态出发反复按后继所在类细分，重建的 DFA 与 $M$ 等价且状态数最少；(2) 任意两个与 $M$ 等价的最小 DFA 同构。

    存在性与最小性：先删去不可达状态，故每个状态都可由某个串到达。从划分 $\Pi_0=\{F,\ Q\setminus F\}$ 的非空类出发，若某个类 $G$ 中有 $p,q$ 及 $a\in\Sigma$ 使 $\delta(p,a)$ 与 $\delta(q,a)$ 落在不同类，就把 $G$ 按每个 $a$ 的后继所在类细分。划分每轮至少多一类，类数不超过 $|Q|$，故终止。终止时同类状态对每个 $a$ 的后继仍在同一类，由串长归纳得 $\hat\delta(p,w)\in F$ 与 $\hat\delta(q,w)\in F$ 同真同假，故同类状态等价；不同类在细分来源上已有区分串，故是 $M$ 的全体等价类。把每类并成一个状态，按代表元定义转移，得到与 $M$ 等价的 $M'$。若等价 DFA $N$ 把两个不同等价类送到同一状态，由于每类均可由某串到达，$N$ 无法用相应的区分串区分它们，与 $L(N)=L(M)$ 矛盾；故 $N$ 的状态数至少为类数，$M'$ 的状态数最少。

    唯一性：设 $M_1=(Q_1,\Sigma,\delta_1,q_{01},F_1)$ 与 $M_2=(Q_2,\Sigma,\delta_2,q_{02},F_2)$ 是两个与 $M$ 等价的最小 DFA。它们的状态都由其右语言 $L_p$ 唯一决定，不同右语言不能合并，否则可再化简。对每个右语言，把 $M_1,M_2$ 中表示它的状态配对；则 $\delta_1(p,a)$ 与 $\delta_2(p',a)$ 的右语言相同，且配对保持初态与终态，故该配对是同构。$\square$

DFA 化简的输入是 DFA $D=(Q,\Sigma,\delta,q_0,F)$，输出是等价的最小 DFA；每轮细分至少增加一个类，类数不超过 $|Q|$，故终止。按下列步骤执行：

1. 删除不可达状态；若存在可达的死状态，把它们合并为一个陷阱状态（保留不删）。
2. 初始划分取 $\{F,\ Q\setminus F\}$ 中的非空类。
3. 对每个类 $G$，按「每个 $a\in\Sigma$ 的后继所在类」细分：若 $p,q\in G$ 存在 $a$ 使 $\delta(p,a)$ 与 $\delta(q,a)$ 分属不同类，则 $p,q$ 分到不同子类；重复直到没有类可再分。
4. 每类并成一个状态，类间转移按代表元定义；含 $q_0$ 的类为初态，含 $F$ 中状态的类为终态类。输出所得 DFA。

最易错的是只按单个符号检查后继；必须对全部 $a\in\Sigma$ 的后继类组合都相同，两个状态才能留在同一子类。

!!! example "例 4.1（化简一个 DFA）"
    初态为 $0$、状态集为 $\{0,1,2,3,4\}$、终态集为 $\{2,3\}$ 的 DFA：$0\xrightarrow{a}1$、$1\xrightarrow{b}2$、$1\xrightarrow{c}3$，其余转移（包括状态 $4$ 对三个符号的转移）都指向死状态 $4$。化简该 DFA。

??? note "解答"
    **目标**：求等价类划分并重建最小 DFA。

    初始划分为 $\{2,3\}$（终态）与 $\{0,1,4\}$（非终态）。$\{2,3\}$ 中两状态对每个符号都转到 $4$，不可再分。考察 $\{0,1,4\}$：读 $b$ 时 $0\to4$、$1\to2$、$4\to4$，$2$ 与 $4$ 分属终态类与非终态类，故 $1$ 分出；再看 $\{0,4\}$：读 $a$ 时 $0\to1$、$4\to4$，$1$ 已单列，故 $0$ 与 $4$ 可区分。

    最终划分为 $\{0\},\{1\},\{2,3\},\{4\}$；合并 $2,3$ 后得到 $4$ 个状态的最小 DFA，仍识别 $\{ab,ac\}$；状态 $4$ 是死状态，保留为陷阱状态。$\square$

## 5. 词法分析程序的自动构造与错误处理

`lex`（自由软件版本为 `flex`）把「正规式 + 动作」自动变成识别 DFA 与 C 函数 `yylex`。描述文件用 `%%` 分成定义段（常量、头文件、正规式宏）、规则段（正规式与动作）和用户子程序段（`main`、`yyerror`）。

规则段按两条原则匹配：

- **最长匹配**：取能匹配的最长前缀，而不是第一条能匹配的规则；
- **优先级**：长度相同时，取书写顺序最靠前的规则。

这是工具约定而非理论定理。

下面是一段 lex 文件的定义段与规则段（`c`），数字与标识符各成记号：

```c
%{
#include <stdio.h>
#include <stdlib.h>
int lines = 0;
%}
%%
[0-9]+    { printf("NUM %d\n", atoi(yytext)); }
[a-z]+    { printf("ID %s\n", yytext); }
\n        { lines++; }
.         { }
%%
```

输入 `1234` 时，`[0-9]+` 按最长匹配一次吃掉四位，`yytext` 指向匹配串；单个数字时 `[0-9]+` 与 `.` 都只匹配一位，按书写顺序前者胜出；`\n` 统计行数，`.` 匹配除换行外的字符并丢弃。lex 把正规式编译成 DFA 转移表，`yylex` 循环「读字符、查表、前进」，接受时回退到最长匹配处执行动作。

词法分析器的 `yylval` 向 yacc 传属性值、`%token` 声明记号名（见 [自底向上语法分析](lr.md)）；lex 的**开始条件**（start condition）可按上下文切换规则集。词法错误通常不终止编译：删去或插入字符、在下一个空白处重新同步后继续扫描（与 [自顶向下语法分析](ll.md) 的恢复同理）。

## 例题

!!! example "例 6.1（从正规文法到正规式）"
    右线性文法 $G$：$S\to aS\mid bS\mid aA$，$A\to bB\mid b$，$B\to a$。求 $L(G)$ 的正规式。

??? note "解答"
    **目标**：写出 $L(G)$ 的正规式。

    $S\to aS$ 与 $S\to bS$ 生成任意长的 $\{a,b\}$ 前缀；出口只能走 $S\to aA$。由 $A\to bB$、$B\to a$ 得后缀 $aba$，由 $A\to b$ 得后缀 $ab$。故 $L(G)$ 的正规式为 $(a\mid b)^*a(b\mid ba)$。$\square$

!!! example "例 6.2（正规语言的边界）"
    证明 $L=\{a^nb^n\mid n\ge1\}$ 不能由任何有穷自动机识别。

??? note "解答"
    **目标**：说明 $L$ 不是正规语言。

    若存在识别 $L$ 的 NFA，由定理 3.2 可设识别 $L$ 的 DFA 有 $k$ 个状态。$k+1$ 个串 $a^1,\dots,a^{k+1}$ 中必有两个 $a^i,a^j$（$i<j$）停在同一个状态；续上 $b^i$ 后接受性相同，但 $a^ib^i\in L$，$a^jb^i\notin L$，矛盾。$\square$

## 习题

1. 对正规式 $(a\mid b)^*a(a\mid b)$，用子集构造求等价的 DFA，并指出哪些状态对应「倒数第二个符号为 $a$」。
2. 说明 lex 为什么采用最长匹配而不是最先匹配：以输入 `12ab` 与规则 `[0-9]+`、`[0-9]+[a-z]+` 为例。

??? note "习题答案"
    **1.** 取 NFA：$0$ 为初态，读 $a,b$ 自环回 $0$，$0\xrightarrow{a}1$，$1\xrightarrow{a}2$、$1\xrightarrow{b}2$，终态 $2$。子集构造得 $A=\{0\}$、$B=\{0,1\}$、$C=\{0,1,2\}$、$D=\{0,2\}$，转移为 $A\xrightarrow{a}B$、$A\xrightarrow{b}A$、$B\xrightarrow{a}C$、$B\xrightarrow{b}D$、$C\xrightarrow{a}C$、$C\xrightarrow{b}D$、$D\xrightarrow{a}B$、$D\xrightarrow{b}A$；终态为 $C,D$，分别对应末两符号 $aa$ 与 $ab$，即倒数第二个符号为 $a$。这 $4$ 个状态两两可区分，故已最小。

    **2.** 输入 `12ab` 时，`[0-9]+[a-z]+` 能匹配四位 `12ab`，而 `[0-9]+` 只能匹配 `12`，故最长匹配选前者。若按最先匹配，`[0-9]+` 先出现就把输入切成 `12` 与 `ab`，本应整体匹配的串被拆成两个记号；词法规则通常按最长前缀确定记号边界，长度不同时书写顺序不应改变这一边界。

## 相关页面

- 先修：[文法和语言](grammar.md)、[编译程序与编译过程](intro.md)
- 后续：[自顶向下语法分析](ll.md)、[自底向上语法分析](lr.md)、[语法制导翻译与中间代码](sdt.md)
- 延伸：[字符串匹配](../algo/topics/string.md)
- 术语对照：[术语表（中英对照）](../../appendix/glossary.md)
