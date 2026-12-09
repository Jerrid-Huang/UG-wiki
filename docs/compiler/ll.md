# 自顶向下语法分析

自顶向下分析从开始符号出发，试图为输入串构造一棵语法树，是最符合直觉的分析方式。本页讨论确定的自顶向下分析需要克服的障碍（左递归与回溯），给出 LL(1) 文法的判别方法 FIRST 集与 FOLLOW 集，最后介绍递归下降与表驱动两种实现以及出错处理。

!!! tip "前置与后续"
    前置：[文法和语言](grammar.md) 中的推导、语法树与句柄，以及 [词法分析与有穷自动机](lexer.md) 提供的记号流。后续：[自底向上语法分析](lr.md)、[语法制导翻译与中间代码](sdt.md)。

## 1. 自顶向下分析的基本思想

!!! abstract "定义 1.1（自顶向下分析）"
    从开始符号 $S$ 出发，反复用产生式替换当前句型中的非终结符，试图得到一个与输入串 $w$ 相同的最左推导，这种分析方式称为**自顶向下分析**（top-down parsing）。若每一步都能唯一确定所用产生式而无须回溯，称为**确定的自顶向下分析**。

分析器可以看成一棵「生长中的树」：当前句型就是树的叶结点从左到右的连接，其中既有终结符又有尚未展开的非终结符。每步选择一个非终结符展开，直到叶结点全为终结符。问题是：面对多个候选产生式，选哪一个？

朴素做法是穷举加回溯：先试第一条候选，若不匹配就退回再试下一条。回溯有两个致命缺点：其一，最坏情况下要指数次尝试；其二，语义动作（如生成中间代码）在回溯时需要撤销，实现复杂。确定的自顶向下分析要求**只看下一个输入符号就能决定用哪条产生式**，这需要满足三个条件：

- 文法无左递归，否则展开会无限循环；
- 同一非终结符的各候选式所推出的串首符号集合两两不交；
- 候选式能推出空串时，还需要知道该非终结符后面可能跟哪些符号。

后两条分别引出本页的两个核心概念 FIRST 集与 FOLLOW 集，第一条则要求先对文法做等价变换。

如果文法满足这三个条件，分析器就可以实现为「向前看一个记号 + 查表」或「向前看一个记号 + 分支」，既不需要回溯，也不需要保存备选推理路径，这就是 **LL(1) 分析**。

## 2. 消除左递归与提取左公因子

!!! abstract "定义 2.1（左递归）"
    若存在推导 $A\Rightarrow^+A\alpha$（$\alpha\in(V_N\cup V_T)^*$），称文法含有**左递归**（left recursion）。若该推导只用一步，即存在产生式 $A\to A\alpha$，称为**直接左递归**；否则称为**间接左递归**。

左递归本身并不违反任何形式定义——$E\to E+T\mid T$ 是描述加减表达式最自然的方式——但它会让自顶向下的分析永远无法前进：展开 $E$ 得到 $E+T$，最左符号仍是 $E$，又展开一次，如此往复。

!!! abstract "定理 2.1（消除直接左递归）"
    设文法 $G$ 中非终结符 $A$ 的产生式为 $A\to A\alpha_1\mid\cdots\mid A\alpha_m\mid\beta_1\mid\cdots\mid\beta_n$，其中 $m\ge1$、$n\ge1$，$\alpha_i,\beta_i\in(V_N\cup V_T)^*$，且每个 $\beta_i$ 都不以 $A$ 开头。用新的非终结符 $A'$ 把这些产生式替换为
    
    $$A\to\beta_1A'\mid\cdots\mid\beta_nA',\qquad A'\to\alpha_1A'\mid\cdots\mid\alpha_mA'\mid\varepsilon,$$
    
    所得文法与原文法等价，且不再含关于 $A$ 的直接左递归。

??? note "证明"
    **要证**：记原文法为 $G$、新文法为 $G'$，则 $L(G')=L(G)$，并且 $G'$ 中关于 $A$ 的每条产生式都不以 $A$ 开头（$A$ 的新产生式形如 $\beta_iA'$，$A'$ 的产生式形如 $\alpha_iA'$ 或 $\varepsilon$）。

    记原产生式集为 $P$、新产生式集为 $P'$。先证 $L(G)\subseteq L(G')$：原文法中任何用到 $A$ 的推导，形如 $A\Rightarrow A\alpha_{i_1}\Rightarrow\cdots\Rightarrow A\alpha_{i_1}\cdots\alpha_{i_k}\Rightarrow\beta_j\alpha_{i_1}\cdots\alpha_{i_k}$，即 $A$ 最终推出 $\beta_j\alpha_{i_1}\cdots\alpha_{i_k}$。
    
    在新文法中先用 $A\to\beta_jA'$，再用 $A'\to\alpha A'$ 依次生成 $\alpha_{i_k},\dots,\alpha_{i_1}$（注意 $A'$ 是右递归，生成顺序与左递归相反），最后用 $A'\to\varepsilon$ 收尾，同样得到 $\beta_j\alpha_{i_1}\cdots\alpha_{i_k}$。故 $L(G)\subseteq L(G')$。
    
    反向包含对 $A'$ 推出的串长归纳可证：$A'$ 只能推出 $\alpha$ 序列的某个逆序，拼到 $\beta_j$ 后面恰是原文法中 $A$ 能推出的串。故 $L(G')=L(G)$，且 $A$ 的所有候选都不以 $A$ 开头。$\square$

对间接左递归，可以先把非终结符按 $A_1,\dots,A_n$ 排序，依次把 $A_i\to A_j\gamma$（$j<i$）中的 $A_j$ 用其产生式代入，使所有产生式要么以终结符开头、要么以 $A_k$（$k\ge i$）开头，最后对每个 $A_i$ 消除直接左递归。

消除左递归的代价是文法变得不直观：原本一眼能看出的「左结合」结构，被改写成了右递归的 $A'$；语法树也多出一层只生成空串的结点。因此在自底向上分析中，人们宁可保留左递归，让 LR 分析器去处理它（见 [自底向上语法分析](lr.md)）。

另一类障碍是多个候选式有公共前缀：$A\to\alpha\beta_1\mid\alpha\beta_2$ 时，读到 $\alpha$ 之后仍无法决定。**提取左公因子**（left factoring）把它改写为 $A\to\alpha A'$、$A'\to\beta_1\mid\beta_2$，把决策推迟到读完公共前缀之后。这一变换同样保持语言不变，因为两种写法对应同一组语法树，只是把树中「同名前缀」的结点合并了一层。

## 3. FIRST 集与 FOLLOW 集

!!! abstract "定义 3.1（FIRST 集）"
    设 $\alpha\in(V_N\cup V_T)^*$，$\alpha$ 的**首符号集** $\text{FIRST}(\alpha)$ 定义为
    
    $$\text{FIRST}(\alpha)=\{a\in V_T\mid \alpha\Rightarrow^*a\cdots\}\cup\{\varepsilon\mid\alpha\Rightarrow^*\varepsilon\}.$$
    
    即 $\alpha$ 能推出的所有串的首终结符之集；若 $\alpha$ 能推出空串，则 $\varepsilon$ 也属于 $\text{FIRST}(\alpha)$。

FIRST 与 FOLLOW 都是对整条文法定义的量：增删一条产生式往往会同时改变多个非终结符的集合，因此实践中总是对整条文法重新做不动点迭代，而不是只修补受影响的几项。

计算 FIRST 集是一个不动点过程：终结符 $a$ 的 FIRST 是 $\{a\}$；对 $X\to Y_1Y_2\cdots Y_k$，先把 $\text{FIRST}(Y_1)\setminus\{\varepsilon\}$ 并入，若 $\varepsilon\in\text{FIRST}(Y_1)$ 再并入 $\text{FIRST}(Y_2)\setminus\{\varepsilon\}$，依此类推；若所有 $Y_i$ 都能推出 $\varepsilon$，则把 $\varepsilon$ 并入。反复扫描产生式直到集合不再变化即可终止。

!!! abstract "定义 3.2（FOLLOW 集）"
    设 $A\in V_N$，$A$ 的**后继符号集** $\text{FOLLOW}(A)$ 定义为
    
    $$\text{FOLLOW}(A)=\{a\in V_T\mid S\Rightarrow^*\cdots Aa\cdots\}\cup\{\#\mid S\Rightarrow^*\cdots A\}.$$
    
    即所有句型中紧跟在 $A$ 之后的终结符之集；若 $A$ 可以是某句型的最右符号，则结束符 $\#$ 属于 $\text{FOLLOW}(A)$。

FIRST 集回答「这个候选式能以什么开头」，FOLLOW 集回答「这个非终结符后面可能出现什么」。前者用于在多个候选之间选择，后者用于在「候选能推出空串」时判断是否可以直接跳过该非终结符。

FOLLOW 集的三条计算规则是：$\#\in\text{FOLLOW}(S)$；对 $A\to\alpha B\beta$，把 $\text{FIRST}(\beta)\setminus\{\varepsilon\}$ 并入 $\text{FOLLOW}(B)$；若 $\beta\Rightarrow^*\varepsilon$（或 $B$ 已是产生式最右符号），把 $\text{FOLLOW}(A)$ 并入 $\text{FOLLOW}(B)$。同样用不动点迭代求到稳定为止。

!!! example "例 3.1（计算 FIRST 与 FOLLOW）"
    文法：$E\to TE'$，$E'\to+TE'\mid\varepsilon$，$T\to FT'$，$T'\to*FT'\mid\varepsilon$，$F\to(E)\mid\text{id}$。求各非终结符的 FIRST 与 FOLLOW。

??? note "解答"
    **目标**：算出 $E,E',T,T',F$ 五个非终结符的 FIRST 集与 FOLLOW 集。

    FIRST：$\text{FIRST}(F)=\{(,\text{id}\}$；$\text{FIRST}(T)=\text{FIRST}(F)=\{(,\text{id}\}$；$\text{FIRST}(E)=\{(,\text{id}\}$；$\text{FIRST}(E')=\{+,\varepsilon\}$；$\text{FIRST}(T')=\{*,\varepsilon\}$。
    
    FOLLOW：$\#$ 属于 $\text{FOLLOW}(E)$；由 $F\to(E)$ 得 $)\in\text{FOLLOW}(E)$，故 $\text{FOLLOW}(E)=\{\#,)\}$。由 $E\to TE'$ 得 $\text{FOLLOW}(E')\supseteq\text{FOLLOW}(E)=\{\#,)\}$。
    
    由 $E\to TE'$、$E'\to+TE'$ 得 $+\in\text{FOLLOW}(T)$，又 $\text{FOLLOW}(E')\subseteq\text{FOLLOW}(T)$（因 $E'$ 可空），故 $\text{FOLLOW}(T)=\{+,),\#\}$，于是 $\text{FOLLOW}(T')=\{+,),\#\}$。由 $T\to FT'$ 得 $*\in\text{FOLLOW}(F)$，又 $\text{FOLLOW}(T')\subseteq\text{FOLLOW}(F)$，故 $\text{FOLLOW}(F)=\{*,+,),\#\}$。$\square$

## 4. LL(1) 文法与预测分析表

!!! abstract "定义 4.1（LL(1) 文法）"
    若文法 $G$ 的每个非终结符 $A$ 的任意两个不同候选 $\alpha,\beta$ 都满足：
    
    (1) $\text{FIRST}(\alpha)\cap\text{FIRST}(\beta)=\varnothing$；
    
    (2) 若 $\alpha\Rightarrow^*\varepsilon$，则 $\text{FIRST}(\beta)\cap\text{FOLLOW}(A)=\varnothing$；对称地，若 $\beta\Rightarrow^*\varepsilon$，则 $\text{FIRST}(\alpha)\cap\text{FOLLOW}(A)=\varnothing$，
    
    则称 $G$ 为 **LL(1) 文法**。第一个 L 表示从左到右扫描输入，第二个 L 表示产生最左推导，1 表示向前看一个记号。

!!! abstract "定理 4.1（LL(1) 与预测分析表）"
    设 $G$ 是文法，$M$ 是行标为非终结符、列标为终结符或 $\#$ 的预测分析表，$M[A,a]$ 表示第 $A$ 行、第 $a$ 列的格子，其中的内容是一条候选产生式或空白。按规则「对每个 $A\to\alpha$，把 $A\to\alpha$ 填入 $M[A,a]$（$a\in\text{FIRST}(\alpha)$）；若 $\varepsilon\in\text{FIRST}(\alpha)$，再对每个 $b\in\text{FOLLOW}(A)$ 填入 $M[A,b]$」填出的表 $M$ 不存在多重入口，当且仅当 $G$ 是 LL(1) 文法。

??? note "证明"
    **要证**：两个方向——(1) 若 $M$ 中某个格子被填入两条产生式，则定义 4.1 的条件 (1) 或 (2) 被破坏，即 $G$ 不是 LL(1)；(2) 若 $G$ 不是 LL(1)，则 $M$ 中必有某个格子被填入两条产生式。

    若表中有多重入口，则存在 $A$ 的两个候选 $\alpha\neq\beta$ 与某个 $a$ 同时填入 $M[A,a]$。若 $a$ 都在两者的 FIRST 集中，则条件 (1) 被破坏；若 $a\in\text{FIRST}(\alpha)$ 而 $a\in\text{FOLLOW}(A)$（$\beta\Rightarrow^*\varepsilon$），则条件 (2) 被破坏。这就是必要性：表中有冲突则文法不是 LL(1)。
    
    充分性：若表无多重入口，分析器每步只需看当前输入符号 $a$ 与栈顶非终结符 $A$，就能唯一确定 $M[A,a]$ 中的产生式。对输入串长度归纳可证：若输入串属于 $L(G)$，分析器只会走出唯一一条最左推导，不会走错。
    
    该定理把 LL(1) 判别完全机械化了：先用不动点迭代算出各非终结符的 FIRST 与 FOLLOW（都是有限集合，多项式时间可得），再按规则填表，最后检查是否有格子被填入两条产生式——三步都是纯计算，不需要任何试错。$\square$

LL(1) 的能力有明显边界：它要求文法无左递归、候选首符号集不交，而许多语言的自然文法并不满足这些条件；即使满足，改写后的文法也往往远离程序员熟悉的形式。这就是工业界更多采用 LR 分析的原因之一。

表的大小是 $|V_N|\times(|V_T|+1)$，与文法规模成正比；实现时把「空」格子编码为出错，把候选产生式的编号存入，于是一步查表就是一次数组访问。

表驱动分析器用一个栈保存「待匹配的符号」，初始为 $\#S$。每步取栈顶 $X$ 与当前输入 $a$：若 $X=a=\#$ 则接受；若 $X=a$ 则弹出并推进输入；若 $X$ 是非终结符则查 $M[X,a]$，把所用产生式右部**逆序**压栈；否则报错。

!!! example "例 4.1（构造预测分析表并分析句子）"
    对例 3.1 的文法构造预测分析表，并用它分析 id+id*id。

??? note "解答"
    **目标**：填出该文法的预测分析表，并说明分析 id+id*id 时每一步取了哪个候选。

    用 FIRST 与 FOLLOW 填表，得到（空白表示出错）：
    
    | 非终结符 | id | + | * | ( | ) | # |
    | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
    | $E$ | $E\to TE'$ | | | $E\to TE'$ | | |
    | $E'$ | | $E'\to+TE'$ | | | $E'\to\varepsilon$ | $E'\to\varepsilon$ |
    | $T$ | $T\to FT'$ | | | $T\to FT'$ | | |
    | $T'$ | | $T'\to\varepsilon$ | $T'\to*FT'$ | | $T'\to\varepsilon$ | $T'\to\varepsilon$ |
    | $F$ | $F\to\text{id}$ | | | $F\to(E)$ | | |
    
    分析 id+id*id 的前几步：栈 $\#E$、输入 id+id*id，查 $M[E,\text{id}]$ 得 $E\to TE'$，压栈后为 $\#E'T$；栈顶 $T$ 查表得 $T\to FT'$；栈顶 $F$ 查表得 $F\to\text{id}$，与输入匹配并推进。
    
    随后遇到 $+$，$T'$ 用 $\varepsilon$ 弹出，$E'$ 用 $E'\to+TE'$ 展开，继续处理余下的 id*id。整个过程每步只看一个输入记号。判断 LL(1) 的依据是上表没有任何格子被填入两条产生式，由定理 4.1 即得该文法是 LL(1) 的，上面的分析过程只是验证。$\square$

## 5. 递归下降分析与错误恢复

!!! abstract "定义 5.1（递归下降分析程序）"
    为每个非终结符编写一个递归子程序，子程序的名字即非终结符，函数体按该非终结符的候选式分支：读入记号、调用其他非终结符对应的子程序、匹配终结符。这样一组相互调用的子程序称为**递归下降分析程序**（recursive-descent parser）。

两种实现都先算出每个非终结符各候选的预测集合（由 FIRST 与 FOLLOW 组合而成），差别只在这组集合写进代码里的 if 条件，还是写进一张表。

递归下降是 LL(1) 文法最自然的实现：子程序调用栈恰好对应分析栈，代码结构与文法结构同构，便于插入语义动作。与表驱动方式相比，它不需要预先计算并存储整张表，适合文法较小或需要频繁改动的场合；表驱动方式则把文法与程序分离，便于用工具自动生成。

!!! example "例 5.1（一段递归下降程序）"
    为例 3.1 的文法编写递归下降分析程序的核心部分（伪代码，look 为当前记号）。

    ```c
    void E(void)  { T();  Eprime(); }
    void Eprime(void) {
        if (look == '+') { match('+'); T(); Eprime(); }
    }
    void T(void)  { F();  Tprime(); }
    void Tprime(void) {
        if (look == '*') { match('*'); F(); Tprime(); }
    }
    void F(void) {
        if (look == 'id') match('id');
        else if (look == '(') { match('('); E(); match(')'); }
        else error("expected id or (");
    }
    ```

??? note "解答"
    **目标**：说明每个子程序凭什么只看一个记号就选定候选，以及空串候选在代码中如何体现。

    $E'$ 的两个候选是 $+TE'$ 与 $\varepsilon$：由于 $\text{FOLLOW}(E')=\{\#,)\}$ 不含 $+$，看到 $+$ 就选第一个候选，否则选空串——函数体中「if 判断之后自然返回」正是空串分支。$T'$ 同理。
    
    $F$ 的两个候选首符号集为 $\{\text{id}\}$ 与 $\{(\}$，互不相交，故用一次比较即可分支。错误分支 error 只在两个集合之外的记号出现时触发，说明该记号不可能出现在这个位置。
    
    注意 $E'$、$T'$ 的递归调用都是尾递归，编译器可以把它优化成循环，避免长表达式导致栈溢出。$\square$

LL(1) 分析器的报错位置有明确判据：$M[A,a]$ 为空白，说明「栈顶要求 $A$、下一个输入是 $a$」这个组合在文法中不可能出现，错误就发生在 $a$ 处；若 $a\in\text{FOLLOW}(A)$，则通常先弹出 $A$ 而不消耗输入，相当于认定这里缺了一个可由 $\varepsilon$ 补足的短语。

出错处理有两条常用策略。**应急恢复**（panic-mode recovery）在发现错误后丢弃输入记号，直到遇到属于「同步集合」的记号为止——同步集合通常取 $\text{FOLLOW}(A)$ 或设计者指定的分隔符（如分号、end），然后弹出栈顶继续分析。**短语层恢复**（phrase-level recovery）则在出错处插入或删除少量符号，使当前短语能够分析完，例如缺少右括号时补一个再继续。

两种策略可以组合使用：先用应急恢复把分析拉回同步点，再用短语层恢复处理局部缺失。错误恢复的品质主要由同步集合的设计决定——同步集合选得太窄会漏掉后续错误，选得太宽则会把一个错误报成一片。

PL/0 的语法分析程序采用的就是应急恢复：语句的同步集合是分号与 end，表达式出错时跳到下一个运算符或右括号。恢复的目标不是「纠正」程序，而是尽量只报告一次错误、并保证后续分析不被连锁错误淹没。

## 例题

!!! example "例 6.1（悬挂 else 文法不是 LL(1)）"
    文法 $S\to\text{if } E \text{ then } S \text{ else } S\mid \text{if } E \text{ then } S\mid a$。提取左公因子后判断它是否为 LL(1)。

??? note "解答"
    原文法中两个候选的首符号集都是 $\{\text{if}\}$，交集非空，故不是 LL(1)，而且它本身是二义的（else 可以配外层 if 或内层 if）。
    
    提取左公因子得 $S\to\text{if } E \text{ then } S S'\mid a$，$S'\to\text{else } S\mid\varepsilon$。此时 $S$ 的两个候选首符号集为 $\{\text{if}\}$ 与 $\{a\}$，已不相交。
    
    但 $S'$ 的候选是 $\text{else } S$ 与 $\varepsilon$，$\text{FIRST}(\text{else } S)=\{\text{else}\}$，而 $\text{FOLLOW}(S')=\text{FOLLOW}(S)\supseteq\{\text{else},\#\}$，交集非空，违反定义 4.1 的条件 (2)。故文法仍不是 LL(1)：看到 else 时，分析器既可以认为 $S'$ 该展开为 else 分支，也可以认为 $S'$ 该取空串。要确定地分析这种语言，需要更强的分析技术，见 [自底向上语法分析](lr.md)。$\square$

## 习题

1. 消除文法 $E\to E+T\mid E-T\mid T$、$T\to T*F\mid T/F\mid F$ 中的直接左递归。
2. 对文法 $S\to aS\mid bS\mid c$，求各非终结符的 FIRST 与 FOLLOW，并判断它是否为 LL(1)。
3. 判断文法 $A\to aB\mid\varepsilon$，$B\to bA\mid c$ 是否为 LL(1)，若不是请说明冲突出现在哪一步。
4. 说明为什么「提取左公因子」能推迟决策却不能消除一切冲突：以例 6.1 为例说明。

??? note "习题答案"
    **1.** $E\to TE'$，$E'\to+TE'\mid-TE'\mid\varepsilon$；$T\to FT'$，$T'\to*FT'\mid/FT'\mid\varepsilon$。
    
    **2.** $\text{FIRST}(S)=\{a,b,c\}$，$\text{FOLLOW}(S)=\{\#\}$。唯一候选以终结符开头且不能推出空串，两个条件都满足，故是 LL(1)。
    
    **3.** $\text{FIRST}(A)=\{a,\varepsilon\}$，$\text{FIRST}(B)=\{b,c\}$，$\text{FOLLOW}(A)=\text{FOLLOW}(B)=\{\#\}$。检查 $A\to aB\mid\varepsilon$：$\varepsilon$ 分支要求 $\text{FIRST}(aB)\cap\text{FOLLOW}(A)=\{a\}\cap\{\#\}=\varnothing$，成立；检查 $B\to bA\mid c$：$\text{FIRST}(bA)=\{b\}$、$\text{FIRST}(c)=\{c\}$，不交，成立。故该文法是 LL(1)。
    
    **4.** 提取左公因子只能消除「同一非终结符的多个候选共享前缀」这一种冲突，它把决策点后移；而例 6.1 的冲突来自「空串候选与后继符号集相交」，即 else 既可能是 $S'$ 的真前缀，也可能是 $S'$ 之后才出现的符号。要消除它必须改变语言或改用能处理更多上下文的分析方法。

## 相关页面

- 先修：[文法和语言](grammar.md)、[词法分析与有穷自动机](lexer.md)
- 后续：[自底向上语法分析](lr.md)、[语法制导翻译与中间代码](sdt.md)、[运行时存储组织与符号表](runtime.md)
- 相关工具：[编译程序与编译过程](intro.md) 中的构造工具一节
- 术语对照：[术语表（中英对照）](../appendix/glossary.md)

## 教材出处

教材：*编译原理*（陈意云，清华大学出版社），第 4 章“自顶向下语法分析方法”，PDF p.80–114。
