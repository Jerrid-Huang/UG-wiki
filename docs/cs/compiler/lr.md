# 自底向上语法分析

自底向上分析从输入串出发，反复把句柄归约为产生式左部，最终归约到开始符号，它是最右推导的逆过程。本页先刻画移进-归约分析与句柄，再构造 LR(0) 项目集规范族与 ACTION/GOTO 表，然后沿 SLR(1)、LALR(1)、LR(1) 比较分析能力，最后讨论冲突消解与 yacc 约定。

!!! tip "前置与后续"
    前置：[文法和语言](grammar.md) 中的最右推导、短语与句柄，[自顶向下语法分析](ll.md) 中的 FIRST 集与 FOLLOW 集。后续：[语法制导翻译与中间代码](sdt.md)、[代码优化与目标代码生成](optimize.md)。

## 1. 移进-归约分析与句柄

设 $G=(V_N,V_T,P,S)$ 为上下文无关文法，$V_N\cap V_T=\varnothing$，空串记作 $\varepsilon$，输入结束符记作 $\#$。自底向上分析反向执行最右推导，关键是在每一步找出当前句型的句柄。

!!! abstract "定义 1.1（规范归约、活前缀与移进-归约）"
    从输入串 $w\in V_T^*$ 出发，反复把当前句型的句柄替换为相应产生式左部，直到得到 $S$，称这一过程为**规范归约**（canonical reduction）；以规范归约为主线的分析方式称**自底向上分析**（bottom-up parsing）。句柄是该句型的最左直接短语，也是规范归约的第一步（定义见 [文法和语言](grammar.md)）。
    
    若 $S\Rightarrow^*_{rm}\alpha$，称 $\alpha$ 为**规范句型**（canonical sentential form）；若 $\gamma$ 是某个规范句型的前缀且右端不超过该句型句柄的右端，称 $\gamma$ 为**活前缀**（viable prefix）。
    
    分析器用栈保存已读入的符号，栈中内容始终是活前缀；比较栈顶与输入，决定以下动作：**移进**（shift）把下一个输入记号压栈；**归约**（reduce）把栈顶的某条产生式右部替换为左部；**接受**（accept）在栈中只剩 $S$ 且输入读完时发生；**出错**（error）在无法移进也无法归约时发生。

LR(k)（left-to-right, rightmost derivation）表示从左到右扫描输入、按最右推导的逆序归约、向前看至多 $k$ 个符号。下面用项目记录当前已识别到产生式的哪个位置，用项目集表示一个分析状态。

## 2. 项目、CLOSURE/GOTO 与项目集规范族

为了在每一步确定句柄，需要记录每条产生式已识别到哪个位置；项目与项目集给出这一记录。

!!! abstract "定义 2.1（增广文法、LR(0) 项目、闭包与 GOTO）"
    在 $G$ 上增加新开始符号 $S'$ 与产生式 $S'\to S$，得到**增广文法** $G'$；$S'\to S\cdot$ 成为专门的接受项目，使「归约到 $S$」与「整个输入已接受」可以区分。
    
    在 $G'$ 每条产生式右部某位置加一个圆点，得 **LR(0) 项目**（item），如 $A\to\alpha\cdot\beta$ 表示已识别 $\alpha$、期望识别 $\beta$。圆点后是终结符的称**移进项目**，圆点后是非终结符的称**待约项目**，圆点在右部末尾的称**归约项目**，$S'\to S\cdot$ 称**接受项目**。
    
    对项目集 $I$，$\text{CLOSURE}(I)$ 是包含 $I$ 且对规则「若 $A\to\alpha\cdot B\beta\in I$，则对每条 $G'$ 的产生式 $B\to\lambda$ 加入 $B\to\cdot\lambda$」封闭的最小集合；$\text{GOTO}(I,X)=\text{CLOSURE}(\{A\to\alpha X\cdot\beta\mid A\to\alpha\cdot X\beta\in I\})$，其中 $X$ 为文法符号。
    
    设 $\gamma$ 为活前缀。若存在最右推导 $S'\Rightarrow^*_{rm}\delta A w\Rightarrow_{rm}\delta\alpha\beta w$（$w\in V_T^*$，$\delta\in(V_N\cup V_T)^*$）且 $\gamma=\delta\alpha$，称项目 $A\to\alpha\cdot\beta$ 对 $\gamma$ **有效**（valid）；若 $I$ 中每个项目都对 $\gamma$ 有效，称 $I$ 为 $\gamma$ 的有效项目集。以下假定 $G'$ 已删去无用符号。

!!! abstract "定理 2.1（有效项目集在闭包与 GOTO 下保持有效）"
    设 $I$ 是活前缀 $\gamma$ 的有效项目集。则 $\text{CLOSURE}(I)$ 也是 $\gamma$ 的有效项目集，且对每个文法符号 $X$，$\text{GOTO}(I,X)$ 是活前缀 $\gamma X$ 的有效项目集。

??? note "证明"
    **要证**：闭包新加入的项目对 $\gamma$ 有效；圆点移过 $X$ 所得项目对 $\gamma X$ 有效，再取闭包仍有效。
    
    若 $A\to\alpha\cdot B\beta$ 对 $\gamma=\delta\alpha$ 有效，则有 $S'\Rightarrow^*_{rm}\delta A w\Rightarrow_{rm}\delta\alpha B\beta w$。把 $B$ 右侧的符号继续作最右推导，得到终结符串 $w'$，使 $S'\Rightarrow^*_{rm}\delta\alpha B w'$；再按 $G'$ 中的某条 $B\to\lambda$ 一步展开 $B$，得 $S'\Rightarrow^*_{rm}\delta\alpha B w'\Rightarrow_{rm}\delta\alpha\lambda w'$，故 $B\to\cdot\lambda$ 对 $\gamma=\delta\alpha$ 有效；对闭包中新出现的项目重复此论证，即得闭包中所有项目都对 $\gamma$ 有效。
    
    若 $A\to\alpha\cdot X\beta$ 对 $\gamma=\delta\alpha$ 有效，则 $S'\Rightarrow^*_{rm}\delta A w\Rightarrow_{rm}\delta\alpha X\beta w$，故 $A\to\alpha X\cdot\beta$ 对 $\gamma X=\delta\alpha X$ 有效；再取闭包由上一段知仍有效。$\square$

构造项目集规范族的输入是增广文法 $G'$，输出是项目集族 $C$ 与 GOTO 函数；按下列步骤执行：

1. 令 $C=\{\text{CLOSURE}(\{S'\to\cdot S\})\}$，把该唯一项目集记为 $I_0$ 并标为未处理。
2. 取一个未处理的项目集 $I$，对每个文法符号 $X$ 计算 $J=\text{GOTO}(I,X)$；若 $J\neq\varnothing$ 且 $J\notin C$，则把 $J$ 加入 $C$ 并标为未处理；记录 $\text{GOTO}(I,X)=J$。
3. 重复第 2 步直到没有未处理项目集，输出 $C$ 与 GOTO 函数。

$G'$ 的项目总数 $n$ 有限，每个项目集是这些项目的子集，故不同项目集至多 $2^{n}$ 个，算法必终止。所得 $C$ 称为**项目集规范族**（canonical collection of sets of LR(0) items）；同一项目集里的项目都对同一活前缀有效，故一个项目集可以作为一个状态而不丢失信息。

## 3. LR(0) 分析表与 SLR(1)

项目集族给出状态，接下来把项目变成「当前状态 + 输入符号 → 动作」的表。

把项目集 $I_0,\dots,I_m$ 依次编号为状态 $0,\dots,m$；分析器用状态栈记录已识别符号串对应的状态，栈顶状态就是当前状态。构造 LR(0) 分析表的输入是 $C=\{I_0,\dots,I_m\}$ 与 GOTO 函数，输出是 ACTION 与 GOTO 表。按下列步骤填表：

1. 若 $A\to\alpha\cdot a\beta\in I_k$（$a\in V_T$）且 $\text{GOTO}(I_k,a)=I_j$，置 $\text{ACTION}[k,a]=s j$。
2. 若 $A\to\alpha\cdot\in I_k$，对每个 $a\in V_T\cup\{\#\}$ 置 $\text{ACTION}[k,a]=r(A\to\alpha)$。
3. 若 $S'\to S\cdot\in I_k$，置 $\text{ACTION}[k,\#]=\text{acc}$。
4. 若 $A\in V_N$ 且 $\text{GOTO}(I_k,A)=I_j$，置 $\text{GOTO}[k,A]=j$；未填的格表示出错。

状态数与输入符号数有限，每格只填一次，故算法终止。读表时，以栈顶状态 $k$ 与当前输入 $a$ 查 ACTION：$s j$ 表示把 $a$ 移进并转入状态 $j$，$r(A\to\alpha)$ 表示按 $A\to\alpha$ 归约，$\text{acc}$ 表示接受。

!!! abstract "定义 3.1（冲突与 LR(0) 文法）"
    若某个 ACTION 格同时得到两个或更多表项，称该表有**冲突**：移进表项与归约表项同格称**移进-归约冲突**（shift-reduce conflict），两个归约表项同格称**归约-归约冲突**（reduce-reduce conflict）。ACTION 表无冲突时，称 $G$ 为 **LR(0) 文法**。

!!! abstract "定义 3.2（SLR(1) 文法）"
    **SLR(1)**（simple LR）表与 LR(0) 表的唯一区别在归约项：当 $A\to\alpha\cdot\in I_k$ 时，仅对 $a\in\text{FOLLOW}(A)$ 置 $\text{ACTION}[k,a]=r(A\to\alpha)$。若所得 ACTION 表无冲突，称 $G$ 为 **SLR(1) 文法**。FOLLOW 集按 [自顶向下语法分析](ll.md) 的定义计算。

SLR(1) 没有增加状态，只用全局的 FOLLOW 集；它比 LR(0) 强，但当同一非终结符在不同上下文后继不同时会过于粗糙，下一节用精确的向前看符号改进。

!!! example "例 3.1（构造 LR(0) 分析表）"
    对文法 $S\to A$、$A\to aA\mid b$（增广 $S'\to S$）构造项目集规范族与 LR(0) 分析表，并判断是否为 LR(0) 文法。

??? note "解答"
    **目标**：求项目集规范族与 ACTION/GOTO 表，并检验是否有冲突。
    
    $I_0=\text{CLOSURE}(\{S'\to\cdot S\})=\{S'\to\cdot S,\ S\to\cdot A,\ A\to\cdot aA,\ A\to\cdot b\}$。
    
    $\text{GOTO}(I_0,S)=I_1=\{S'\to S\cdot\}$，$\text{GOTO}(I_0,A)=I_2=\{S\to A\cdot\}$，$\text{GOTO}(I_0,a)=I_3=\{A\to a\cdot A,\ A\to\cdot aA,\ A\to\cdot b\}$，$\text{GOTO}(I_0,b)=I_4=\{A\to b\cdot\}$。
    
    $\text{GOTO}(I_3,A)=I_5=\{A\to aA\cdot\}$，$\text{GOTO}(I_3,a)=I_3$，$\text{GOTO}(I_3,b)=I_4$；其余 GOTO 为空，共 6 个状态。分析表如下（空白表示出错，$s j$ 表示移进并转到状态 $j$，$r(\cdot)$ 表示按产生式归约）：
    
    | 状态 | a | b | # | S | A |
    | :--- | :--- | :--- | :--- | :--- | :--- |
    | 0 | s3 | s4 | | 1 | 2 |
    | 1 | | | acc | | |
    | 2 | $r(S\to A)$ | $r(S\to A)$ | $r(S\to A)$ | | |
    | 3 | s3 | s4 | | | 5 |
    | 4 | $r(A\to b)$ | $r(A\to b)$ | $r(A\to b)$ | | |
    | 5 | $r(A\to aA)$ | $r(A\to aA)$ | $r(A\to aA)$ | | |
    
    任一状态都没有同时出现移进与归约或两个归约表项，故该文法是 LR(0) 的。$\square$

## 4. LR(1)、LALR(1) 与 LR 能力层级

SLR(1) 对所有上下文共用 FOLLOW 集；LR(1) 把向前看符号精确到项目，LALR(1) 再合并同核项目集以控制状态数。

!!! abstract "定义 4.1（LR(1) 项目与 LALR(1) 文法）"
    **LR(1) 项目**形如 $[A\to\alpha\cdot\beta,\ a]$，其中 $a\in V_T\cup\{\#\}$ 称为**向前看符号**（lookahead），表示圆点后为 $\beta$，且只有当下一个输入是 $a$ 时才可按 $A\to\alpha$ 归约。闭包规则：若 $[A\to\alpha\cdot B\beta,\ a]\in I$，则对每条 $B\to\lambda$ 与每个 $b\in\text{FIRST}(\beta a)$，把 $[B\to\cdot\lambda,\ b]$ 加入 $I$，反复应用至不再加入新项目；$\text{FIRST}(\beta a)$ 按 [自顶向下语法分析](ll.md) 的 FIRST 定义计算（$a$ 视作终结符，若 $\beta\Rightarrow^*\varepsilon$ 则 $a$ 在其首符号集中）。GOTO 仍按圆点移过 $X$ 后取闭包定义。
    
    两个 LR(1) 项目集若所含项目的产生式与圆点位置完全相同、仅向前看符号可不同，称它们**同心**。把同心项目集合并、向前看符号取并，再按 LR(1) 规则填表，所得表称为 **LALR(1)**（lookahead LR）分析表；表无冲突时 $G$ 为 **LALR(1) 文法**。

构造 LALR(1) 分析表的输入是增广文法 $G'$，输出是 LALR(1) 的 ACTION/GOTO 表；按下列步骤执行：

1. 按 LR(1) 的闭包与 GOTO 规则构造全部 LR(1) 项目集。
2. 把产生式与圆点位置相同的项目集（同心项目集）合并，向前看符号取并，得到以 LR(0) 项目集为核的状态集。
3. 在合并后的状态集上填表：移进与接受表项同第 3 节，归约项目 $[A\to\alpha\cdot,a]$ 仅在输入 $a$ 上填 $r(A\to\alpha)$。

LR(1) 项目总数有限，项目集族有限，合并只会减少状态，故算法终止。

!!! abstract "定理 4.1（LR 分析的能力层级）"
    记 $\text{LR}(0)$、$\text{SLR}(1)$、$\text{LALR}(1)$、$\text{LR}(1)$ 分别为按上述对应方式构造的分析表无冲突的全体文法，其中 $\text{LR}(1)$ 指不合并同心项目集的规范 LR(1) 表。则
    
    $$\text{LR}(0)\subsetneq\text{SLR}(1)\subsetneq\text{LALR}(1)\subsetneq\text{LR}(1).$$

??? note "证明"
    **要证**：三条包含关系及每处包含的严格性。
    
    **$\text{LR}(0)\subseteq\text{SLR}(1)$**：SLR(1) 表只是在 LR(0) 表上删去 $a\notin\text{FOLLOW}(A)$ 的归约表项，删表项不会产生新冲突。严格性由 $G_1$：$S\to Ab\mid ac$，$A\to a$ 给出。$\text{GOTO}(I_0,a)=\{S\to a\cdot c,\ A\to a\cdot\}$ 中，LR(0) 表在 $c$ 上同时移进和归约；$\text{FOLLOW}(A)=\{b\}$，SLR(1) 只在 $b$ 上归约，故 $G_1\in\text{SLR}(1)\setminus\text{LR}(0)$。
    
    **$\text{SLR}(1)\subseteq\text{LALR}(1)$**：圆点在末尾的 LR(1) 项目 $[A\to\alpha\cdot,a]$ 的向前看符号必在 $\text{FOLLOW}(A)$ 中（它是某个规范句型中紧跟 $A$ 的符号）；合并同心项目集只是把这些集合取并，故 LALR(1) 的每个归约表项所用向前看集合仍是相应 FOLLOW 集的子集。若 SLR(1) 表无冲突，则同一状态中移进符号不在 FOLLOW 集中、不同归约项目的 FOLLOW 集不交，取子集后仍无冲突。严格性由 $G_2$：$S\to L=R\mid R$，$L\to *R\mid \text{id}$，$R\to L$ 给出。读入 $L$ 后状态含 $S\to L\cdot=R$ 与 $R\to L\cdot$，由 $S\to L=R$ 得 $=\in\text{FOLLOW}(L)$，由 $S\to R$ 得 $\#\in\text{FOLLOW}(R)$，再由 $L\to *R$ 与 $R\to L$ 得 $\text{FOLLOW}(L)=\text{FOLLOW}(R)=\{=,\#\}$，故 SLR(1) 在 $=$ 上冲突；LR(1) 中该归约项目为 $[R\to L\cdot,\#]$，只对 $\#$ 归约，合并同心项目集后仍无冲突，故 $G_2\in\text{LALR}(1)\setminus\text{SLR}(1)$。
    
    **$\text{LALR}(1)\subseteq\text{LR}(1)$**：若某规范 LR(1) 状态有冲突，LALR(1) 合并后的状态保留该状态的全部项目及其向前看符号，冲突仍存在；故 LALR(1) 无冲突蕴含 LR(1) 无冲突。严格性由 $G_3$：$S\to aAd\mid bBd\mid aBe\mid bAe$，$A\to c$，$B\to c$ 给出。读入 $a$ 后读 $c$ 得 $\{[A\to c\cdot,d],[B\to c\cdot,e]\}$，读入 $b$ 后读 $c$ 得 $\{[A\to c\cdot,e],[B\to c\cdot,d]\}$，两个状态各自无冲突，其余状态均为单一移进或单一归约，故 $G_3$ 为 LR(1)；它们同心，LALR(1) 合并后 $A\to c\cdot$ 与 $B\to c\cdot$ 的向前看都含 $d,e$，在 $d$ 和 $e$ 上出现归约-归约冲突，故 $G_3\in\text{LR}(1)\setminus\text{LALR}(1)$。$\square$

合并同心项目集可能引入归约-归约冲突（证明中的 $G_3$ 即一例），因此 LALR(1) 严格弱于 LR(1)。LALR(1) 的状态数与 LR(0) 相同，而向前看信息接近 LR(1)，是工具常用的折中；LR(1) 不合并，状态数最多。LR(1) 也不等同于全体无二义文法：存在无二义但不是 LR(1) 的上下文无关文法；同时，LR 冲突不一定来自二义文法，二义文法也不会有无冲突的 LR(1) 表。

## 5. 冲突处理与 yacc 约定

若文法二义或项目集构造中出现冲突，就要决定如何消歧。优先级与结合性声明只对一类冲突有效，工具的默认规则则只是约定。

!!! abstract "定义 5.1（优先级与结合性）"
    对二义文法，可为终结符指定**优先级**（precedence，整数，值越大越紧）与**结合性**（associativity：左结合、右结合或非结合）。若约定移进-归约冲突时比较优先级、高者胜出，同级时左结合归约、右结合移进、非结合报错，则可用这组声明消解由算符优先级和结合性造成的冲突。该约定是工具对二义性的一种人为规定，不是 LR 分析本身的结论。

只有冲突确实来自算符优先级/结合性时，这组声明才是忠实的语义解释；结构歧义（如悬挂 else）不能靠它解决，必须改写文法或明确规定语义。优先级声明只处理移进-归约冲突，归约-归约冲突必须改写文法。yacc/bison 用 `%left`、`%right`、`%nonassoc` 声明结合性，用 `%prec` 为产生式指定优先级；产生式的优先级通常取右部最右终结符的优先级。

yacc/bison 对未消解的冲突采用两条默认规则：移进-归约冲突一律**移进**；归约-归约冲突一律选**先出现的产生式**。它们是工具约定而非理论结论，会静默掩盖文法问题；调试时应查看 `-v` 生成的 `.output` 文件中的冲突状态，并优先消除冲突而不是依赖默认规则。bison 默认构造 LALR(1) 表，可用 `%define lr.type "canonical-lr"` 切换到规范 LR(1)。

下面的 yacc 规则展示 `%left` 与 `%prec` 的用法（`UMINUS` 只用来指定一元减号的优先级）：

```yacc
%token NUM
%left '+' '-'
%left '*' '/'
%right UMINUS
%%
expr : expr '+' expr
     | expr '*' expr
     | '-' expr %prec UMINUS
     | '(' expr ')' | NUM
     ;
%%
```

去掉优先级声明时，yacc 仍会生成表，但会报告冲突并按上述默认规则消解；声明只是把消解的理由显式写进文法。

## 例题

!!! example "例 6.1（LR 分析表的移进-归约轨迹）"
    对文法 $S\to A$、$A\to aA\mid b$ 的 LR(0) 分析表（例 3.1），分析输入串 `aab#`，写出状态栈、剩余输入与动作的变化。

??? note "解答"
    **目标**：按 ACTION/GOTO 表逐步给出分析 `aab#` 的栈与输入变化。
    
    状态栈中符号与状态交替出现，栈顶为状态；每步先按栈顶状态与剩余输入查 ACTION，归约后再按 GOTO 填入左部对应的新状态。
    
    | 步骤 | 状态栈 | 剩余输入 | 动作 |
    | :--- | :--- | :--- | :--- |
    | 1 | 0 | `aab#` | s3 |
    | 2 | 0 a 3 | `ab#` | s3 |
    | 3 | 0 a 3 a 3 | `b#` | s4 |
    | 4 | 0 a 3 a 3 b 4 | `#` | r(A→b) |
    | 5 | 0 a 3 a 3 A 5 | `#` | r(A→aA) |
    | 6 | 0 a 3 A 5 | `#` | r(A→aA) |
    | 7 | 0 A 2 | `#` | r(S→A) |
    | 8 | 0 S 1 | `#` | acc |
    
    第 1 至 3 步依次移进 $a$、$a$、$b$；第 4 至 7 步依次用 $A\to b$、$A\to aA$、$A\to aA$、$S\to A$ 归约，归约后分别经 GOTO 转到状态 5、5、2、1；最后到达接受状态。$\square$

!!! example "例 6.2（用优先级消解移进-归约冲突）"
    文法 $E\to E+E\mid E*E\mid(E)\mid\text{id}$ 是二义的。指出其 LR(0) 分析表中的冲突状态，并说明声明 `+`、`*` 左结合且 `*` 优先于 `+` 后冲突如何消解。

??? note "解答"
    **目标**：找出冲突状态并说明优先级、结合性声明如何逐一选择动作。
    
    读入 $E$ 后状态含 $E'\to E\cdot$、$E\to E\cdot+E$、$E\to E\cdot*E$，故先在 $+$、$*$ 上移进；再经 $+$ 读入 $E$ 后，状态含 $E\to E+E\cdot$、$E\to E\cdot+E$、$E\to E\cdot*E$。该状态在 $+$ 与 $*$ 上都同时有移进和按 $E\to E+E$ 的归约；经 $*$ 读入 $E$ 的状态同理有按 $E\to E*E$ 的归约和 $+$、$*$ 上的移进，故不是 SLR(1) 文法（$\text{FOLLOW}(E)$ 含 $+$、$*$）。
    
    声明 $+$ 与 $*$ 左结合、$*$ 的优先级高于 $+$ 后，在 $E+E$ 的状态：若下一输入是 $+$，产生式 $E\to E+E$ 的优先级与 $+$ 相同且左结合，选择归约；若是 $*$，$*$ 优先级更高，选择移进。在 $E*E$ 的状态：若下一输入是 $+$，产生式 $E\to E*E$ 的优先级更高，选择归约；若是 $*$，同级且左结合，选择归约。这些冲突均按声明消解；优先级声明是人为约定，不改变该文法本身是二义的这一事实。$\square$

## 习题

1. 对文法 $S\to(A)\mid a$，$A\to S\mid A,S$，写出 $I_0$ 与 $\text{GOTO}(I_0,S)$ 的项目集，并判断它是否为 LR(0) 文法。
2. 判断文法 $S\to Ab\mid ac$，$A\to a$ 是 LR(0) 还是 SLR(1)，写出关键项目集并说明冲突如何被 FOLLOW 集消解。
3. 说明 yacc 的移进优先与先出现产生式优先两条默认规则的含义，并指出为什么它们不是理论结论；再说明优先级声明不能消解哪类冲突。

??? note "习题答案"
    **1.** $I_0=\text{CLOSURE}(\{S'\to\cdot S\})=\{S'\to\cdot S,\ S\to\cdot(A),\ S\to\cdot a\}$，$\text{GOTO}(I_0,S)=\{S'\to S\cdot\}$。该文法不是 LR(0) 文法：读入 `(` 后的项目集为 $I_2=\{S\to(\cdot A),\ A\to\cdot S,\ A\to\cdot A,S,\ S\to\cdot(A),\ S\to\cdot a\}$，再取 $\text{GOTO}(I_2,A)=\{S\to(A\cdot),\ A\to A\cdot,S\}$，其中 $S\to(A\cdot)$ 是归约项目，$A\to A\cdot,S$ 在逗号上移进，构成移进-归约冲突。
    
    **2.** 不是 LR(0) 而是 SLR(1)。$\text{GOTO}(I_0,a)=\{S\to a\cdot c,\ A\to a\cdot\}$：LR(0) 表在 $c$ 上既可移进 $c$ 又可按 $A\to a$ 归约；$\text{FOLLOW}(A)=\{b\}$，SLR(1) 只在 $b$ 上归约、在 $c$ 上移进，冲突消失，其余状态无冲突。
    
    **3.** 默认规则指：仍有移进-归约冲突时选移进，仍有归约-归约冲突时选书写顺序靠前的产生式。它们是工具为避免报错自行采取的消歧约定，不是 LR 理论推出的结论，可能掩盖文法歧义或错误。优先级与结合性声明只能处理移进-归约冲突（且需冲突确由算符优先级/结合性造成）；归约-归约冲突和悬挂 else 这类结构歧义必须通过改写文法或明确规定语义解决。

## 相关页面

- 先修：[文法和语言](grammar.md)、[自顶向下语法分析](ll.md)
- 后续：[语法制导翻译与中间代码](sdt.md)、[代码优化与目标代码生成](optimize.md)、[运行时存储组织与符号表](runtime.md)
- 延伸：[词法分析与有穷自动机](lexer.md)、[术语表（中英对照）](../../appendix/glossary.md)
