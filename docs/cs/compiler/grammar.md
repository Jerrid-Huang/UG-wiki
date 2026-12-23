# 文法和语言

语法分析紧接词法分析，需要一个精确回答「什么样的符号串是合法程序」的形式工具，这就是文法。本页给出符号串与语言、文法四元组与推导、Chomsky 四类文法、语法树与二义性，以及短语、直接短语与句柄。全页先固定记号与推导，再按产生式限制分类，最后用语法树把推导结构固定下来，为后继的识别与构造页提供术语。

!!! tip "前置与后续"
    前置：[编译程序与编译过程](intro.md) 中语法分析阶段的定位，以及 [预备知识：集合、Peano 公理与可数集](../../math/logic/preliminaries.md) 的集合与关系记号。后续：[词法分析与有穷自动机](lexer.md) 用本页的正规文法与定理 3.1 建立识别工具，[自底向上语法分析](lr.md) 用本页的推导、语法树、短语与句柄定义分析过程。

## 1. 符号串与语言

文法与自动机都在「符号串—符号串集合」两个层次上工作；本节固定字母表、串与语言及其运算的记号。

!!! abstract "定义 1.1（字母表与符号串）"
    字母表（alphabet）$\Sigma$ 是非空有限符号集；$\Sigma$ 中符号的有限序列称为**符号串**（string），空序列记作 $\varepsilon$，称为**空串**。设 $x,y$ 为串，$xy$ 为它们的**连接**（concatenation），$x^0=\varepsilon$、$x^n=xx^{n-1}$；$\Sigma$ 上全体符号串的集合记作 $\Sigma^*$，称为 **Kleene 闭包**（Kleene closure），$\Sigma^+=\Sigma^*\setminus\{\varepsilon\}$ 称为**正闭包**。

    若 $w=xy$，称 $x$ 为 $w$ 的**前缀**（prefix）、$y$ 为 $w$ 的**后缀**（suffix）；若 $w=xyz$，称 $y$ 为 $w$ 的**子串**（substring）。

!!! abstract "定义 1.2（语言及其运算）"
    $\Sigma^*$ 的子集 $L\subseteq\Sigma^*$ 称为 $\Sigma$ 上的**语言**（language）。语言的**并** $L\cup M$、**连接** $LM=\{xy\mid x\in L,\ y\in M\}$ 与**闭包** $L^*=\bigcup_{i\ge0}L^i$（其中 $L^0=\{\varepsilon\}$，$L^i=LL^{i-1}$）都定义在 $\Sigma^*$ 上，并记 $L^+=LL^*$。

注意 $\{\varepsilon\}\ne\varnothing$：前者含一个空串，后者不含任何串；$L^*$ 总含 $\varepsilon$，而 $L^+$ 是否含 $\varepsilon$ 取决于 $L$，如 $\{a\}^+=\{a,aa,\ldots\}$。语言的并、连接、闭包将分别对应正规式的选择、连接与星号（见 [词法分析与有穷自动机](lexer.md)）。每个符号串长度有限，而语言可含任意长的串，故下一节用有限条产生式给出语言的有限描述。

## 2. 文法的形式定义

语言可能是无穷集，需要一个有限描述；文法用有限条产生式生成语言，核心概念是产生式与推导。

!!! abstract "定义 2.1（文法、推导与语言）"
    文法（grammar）是四元组 $G=(V_N,V_T,P,S)$：$V_N$ 为**非终结符**（nonterminal）的非空有限集，$V_T$ 为**终结符**（terminal）的非空有限集，$V_N\cap V_T=\varnothing$；$P$ 为**产生式**（production）的有限集，每条产生式形如 $\alpha\to\beta$，其中 $\alpha,\beta\in(V_N\cup V_T)^*$、$\alpha\ne\varepsilon$ 且 $\alpha$ 至少含一个非终结符；$S\in V_N$ 为**开始符号**（start symbol）。

    若 $\alpha\to\beta\in P$ 且 $\gamma,\delta\in(V_N\cup V_T)^*$，称 $\gamma\alpha\delta\Rightarrow\gamma\beta\delta$ 为一次**直接推导**（direct derivation）；$\Rightarrow^*$ 与 $\Rightarrow^+$ 分别是 $\Rightarrow$ 的自反传递闭包与传递闭包。若 $S\Rightarrow^*\alpha$，称 $\alpha$ 为**句型**（sentential form）；若进一步 $\alpha\in V_T^*$，称 $\alpha$ 为**句子**（sentence）。$L(G)=\{\alpha\in V_T^*\mid S\Rightarrow^*\alpha\}$ 称为 $G$ 生成的**语言**。句子一定是句型，反之不然。

    书写用 **BNF**（Backus–Naur form）：第一条产生式左部默认是开始符号，右部相同的产生式合写为 $A\to\alpha_1\mid\cdots\mid\alpha_n$；大写字母表示非终结符，小写字母与运算符表示终结符。

!!! abstract "定义 2.2（等价文法）"
    若 $L(G_1)=L(G_2)$，称文法 $G_1$ 与 $G_2$ **等价**（equivalent）。

推导只规定用哪条产生式替换哪个非终结符，不规定替换次序。例如文法 $G=(\{S,A,B\},\{a,b\},\{S\to AB,\ A\to aA\mid a,\ B\to bB\mid b\},S)$ 有推导：

$$S\Rightarrow AB\Rightarrow aAB\Rightarrow aaB\Rightarrow aabB\Rightarrow aabb.$$

若先展开 $B$ 再展开 $A$，得到的是同一棵语法树，可见推导次序与语法结构不同。文法能用有限条产生式描述无穷语言，靠的是递归：$A\to aA$ 让 $A$ 在自己的右部出现，从而允许任意多个 $a$；把每个非终结符看作未知语言集合，产生式构成方程组，$L(G)$ 是该方程组的最小解。同一语言可由无穷多个文法生成（添加永不使用的非终结符与产生式不改变语言），因此语法分析关心的是文法的等价而非写法相同。

!!! example "例 2.1（生成 $\{a^nb^n\mid n\ge1\}$）"
    设 $G=(\{S\},\{a,b\},\{S\to aSb,\ S\to ab\},S)$，求 $L(G)$。

??? note "解答"
    **目标**：证明 $L(G)=\{a^nb^n\mid n\ge1\}$。

    **生成方向**：对 $n$ 归纳。$n=1$ 时 $S\Rightarrow ab$；设 $S\Rightarrow^*a^{n-1}b^{n-1}$，则 $S\Rightarrow aSb\Rightarrow^*aa^{n-1}b^{n-1}b=a^nb^n$。

    **包含方向**：对推导步数归纳，证明每个句型或为 $a^nSb^n$（$n\ge0$），或为句子 $a^{n+1}b^{n+1}$（$n\ge0$）。初始 $S=a^0Sb^0$；$S\to aSb$ 把 $a^nSb^n$ 变为 $a^{n+1}Sb^{n+1}$，$S\to ab$ 把它变为 $a^{n+1}b^{n+1}$。故 $L(G)\subseteq\{a^nb^n\mid n\ge1\}$。

    两个方向合起来即得 $L(G)=\{a^nb^n\mid n\ge1\}$。$\square$

## 3. 文法的类型

不同产生式限制刻画不同复杂度的语言；Chomsky 分类按限制从宽到严给出四类文法，是词法层与语法层分层的依据。

!!! abstract "定义 3.1（Chomsky 四类文法）"
    按产生式限制从宽到严，文法分为四型：

    - **0 型**（无限制文法，unrestricted）：产生式形如 $\alpha\to\beta$，其中 $\alpha\ne\varepsilon$，即定义 2.1 的一般形式；
    - **1 型**（上下文有关文法，context-sensitive grammar）：产生式满足 $|\beta|\ge|\alpha|$；其语言类也可等价地用 $\gamma A\delta\to\gamma\beta\delta$ 形式的产生式刻画，其中 $A\in V_N$、$\gamma,\delta\in(V_N\cup V_T)^*$、$\beta\ne\varepsilon$；
    - **2 型**（上下文无关文法，context-free grammar，CFG）：产生式形如 $A\to\beta$，其中 $A\in V_N$、$\beta\in(V_N\cup V_T)^*$；
    - **3 型**（正规文法，regular grammar）：产生式形如 $A\to aB$ 或 $A\to a$（**右线性**，right-linear），或 $A\to Ba$ 或 $A\to a$（**左线性**，left-linear），其中 $A,B\in V_N$、$a\in V_T$；同一文法中所有产生式须同为右线性或同为左线性，且约定允许开始符号有 $S\to\varepsilon$。

    1 型的产生式只在 $A$ 的左右分别是 $\gamma,\delta$ 时才能改写 $A$，故称上下文有关；2 型没有这种左右上下文限制，故称上下文无关。左线性与右线性生成同一类正规语言，但同一文法必须统一方向：$A\to aB$ 与 $B\to Ca$ 混用会产生交叉嵌套，可能生成非正规语言。

!!! abstract "定理 3.1（右线性文法与有穷自动机等价）"
    一个语言 $L$ 能被右线性文法生成，当且仅当 $L$ 能被某有穷自动机（finite automaton）识别。有穷自动机是五元组 $M=(Q,\Sigma,\delta,q_0,F)$，其中 $\delta\subseteq Q\times\Sigma\times Q$、$q_0\in Q$ 为初态、$F\subseteq Q$ 为终态集；对转移 $\delta(q,a)\ni q'$ 记作 $q\xrightarrow{a}q'$，$M$ 识别 $w$ 指存在从 $q_0$ 出发读尽 $w$ 到达 $F$ 中状态的路径。

??? note "证明"
    **要证**：两个方向——(1) 若 $G$ 是右线性文法，则存在有穷自动机识别 $L(G)$；(2) 若 $M$ 是有穷自动机，则存在右线性文法 $G'$ 使 $L(G')=L(M)$。

    **(1)** 设 $G=(V_N,V_T,P,S)$。取字母表 $V_T$、状态集 $V_N\cup\{f\}$（$f\notin V_N$）、初态 $S$、终态集 $\{f\}$；若 $S\to\varepsilon\in P$，再把 $S$ 加入终态集。对每条 $A\to aB$ 设转移 $A\xrightarrow{a}B$，对每条 $A\to a$ 设转移 $A\xrightarrow{a}f$。对推导步数归纳，可得 $S\Rightarrow^*w$ 当且仅当存在读尽 $w$ 到达终态的路径（$w=\varepsilon$ 对应 $S$ 为终态），故该自动机识别 $L(G)$。

    **(2)** 设 $M=(Q,\Sigma,\delta,q_0,F)$。令 $V_N=Q$、$V_T=\Sigma$、$S=q_0$。对每条 $q\xrightarrow{a}q'$ 设产生式 $q\to aq'$；若 $q'\in F$，同时设 $q\to a$；若 $q_0\in F$，再设 $S\to\varepsilon$。对读入串长度归纳，$M$ 接受 $w$ 当且仅当 $q_0\Rightarrow^*w$，故 $L(G')=L(M)$。$\square$

定理 3.1 把右线性产生式与自动机转移一一对应；左线性情形把语言中的串反转后同理，故 3 型语言恰为有穷自动机识别的语言。

!!! abstract "定义 3.2（i 型语言）"
    记 $L_i$ 为 $i$ 型文法生成的语言类，$i=0,1,2,3$。

包含关系 $L_3\subsetneq L_2\subsetneq L_1\subsetneq L_0$，严格性由以下分离例子说明：

- $L_3\subsetneq L_2$：$\{a^nb^n\mid n\ge1\}$ 是 2 型（$S\to aSb\mid ab$）但不是 3 型（判定见 [词法分析与有穷自动机](lexer.md)）。
- $L_2\subsetneq L_1$：$\{a^nb^nc^n\mid n\ge1\}$ 是 1 型但不是 2 型。
- $L_1\subsetneq L_0$：0 型语言包含不可判定语言（如停机问题），而 1 型语言均可判定（可判定性背景见 [形式算术与递归函数](../../math/logic/formal-arithmetic.md)）。

下表把四类文法、语言类与识别工具对应起来：

| 类型 | 语言类 | 识别工具 |
| :--- | :--- | :--- |
| 0 型 | $L_0$ | 图灵机（Turing machine） |
| 1 型 | $L_1$ | 线性有界自动机（linear bounded automaton） |
| 2 型 | $L_2$ | 下推自动机（pushdown automaton） |
| 3 型 | $L_3$ | 有穷自动机（finite automaton） |

表按类型从宽到严排列，第三列是识别对应语言的自动机；0 型语言的识别一般不能保证停机。因此词法层用 3 型文法，语法层用 2 型文法；上下文无关文法足以描述括号配对、if 嵌套与块结构等嵌套结构。

## 4. 语法树与二义性

推导只记录改写次序，不直接显示句子的层次结构；语法树把结构固定下来，是二义性与后续语义分析的基础。

!!! abstract "定义 4.1（语法树、最左/最右推导与二义性）"
    设 $G$ 为上下文无关文法。一棵**语法树**（parse tree）是满足下列条件的树：根标记为开始符号 $S$；每个内部结点标记为非终结符 $A$，其子结点从左到右依次标记为某条产生式 $A\to X_1X_2\cdots X_n$ 的右部（$A\to\varepsilon$ 时约定该结点有一个标记为 $\varepsilon$ 的子结点）；叶结点标记为终结符或 $\varepsilon$。叶结点从左到右的连接称为该树的**结果**（yield）。

    每一步都替换当前句型中最左非终结符的推导称为**最左推导**（leftmost derivation），每一步都替换最右非终结符的推导称为**最右推导**（rightmost derivation），记作 $\Rightarrow_{rm}$，又称**规范推导**。若某句子存在两棵不同的语法树，则称该文法具有**二义性**（ambiguity）；同一棵语法树的不同推导次序不构成二义性。

!!! abstract "定理 4.1（语法树与最左推导一一对应）"
    设 $G$ 为上下文无关文法，$w$ 为 $G$ 的句子。$w$ 的每一棵语法树对应 $w$ 的唯一一个最左推导，反之 $w$ 的每一个最左推导对应 $w$ 的唯一一棵语法树，两个对应互为逆过程。

??? note "证明"
    **要证**：语法树与最左推导之间存在一一对应，且由树读出推导、由推导构造树互为逆操作。

    由树到推导：从根 $S$ 开始，每次取当前句型中最左的非终结符，用它在树中对应内部结点的产生式展开，直到所有叶结点都是终结符。树的结点次序固定，每一步所选产生式唯一，故读出的是唯一的最左推导。

    由推导到树：初始只有根 $S$；每步对当前句型中最左的非终结符 $A$ 应用 $A\to X_1\cdots X_n$，就在树中对应的 $A$ 结点上挂 $n$ 个子结点。推导结束时叶结点全为终结符，其连接恰为 $w$。两个构造互为逆操作，故一一对应。$\square$

语法树不只记录推导：语义分析在语法树上做类型检查，中间代码生成把语法树翻译为三地址码，见 [语法制导翻译与中间代码](sdt.md)。编译程序常用的**抽象语法树**（abstract syntax tree）省略括号、分号等只起分隔作用的终结符与单产生式链，只保留运算与操作数的结构。

同一棵语法树唯一确定其最左推导与最右推导，但其他推导次序可以有很多种；判断二义性只看语法树是否唯一，不看推导步数或次序。例如 $E\to E+E\mid E*E\mid(E)\mid\text{id}$（其中 $\text{id}$ 表示标识符）对 $\text{id}+\text{id}*\text{id}$ 有两棵语法树：一棵根取 $E\to E+E$、右子树取 $E\to E*E$，另一棵根取 $E\to E*E$、左子树取 $E\to E+E$；二者叶连接相同而结构不同，故该文法二义。

二义性是文法而不是语言的性质：同一语言可既有二义文法又有无二义文法；但存在固有二义的语言（inherently ambiguous），如 $\{a^ib^jc^k\mid i=j\lor j=k\}$，不存在生成它的无二义文法。判定任意上下文无关文法是否二义是不可判定的（背景见 [形式算术与递归函数](../../math/logic/formal-arithmetic.md)），工程上只能针对具体文法消歧：

- **改写文法**：按优先级分层，把表达式文法写成 $E\to E+T\mid T$、$T\to T*F\mid F$、$F\to(E)\mid\text{id}$；
- **声明优先级与结合性**：让分析器在冲突时按声明选择动作，见 [自底向上语法分析](lr.md)；
- **限定上下文**：把悬挂 else 的 if 语句改写为配对形式，强制 else 与最近的 if 结合。

## 5. 短语、直接短语与句柄

自底向上分析要在句型中确定下一步归约的位置；短语、直接短语与句柄给出这个位置的精确描述，也是规范归约的操作对象。

!!! abstract "定义 5.1（短语、直接短语与句柄）"
    设 $G$ 为上下文无关文法。若 $S\Rightarrow^*\alpha A\delta$ 且 $A\Rightarrow^+\beta$，则称 $\beta$ 是句型 $\alpha\beta\delta$ 相对于非终结符 $A$ 的**短语**（phrase）；若 $A\Rightarrow\beta$ 仅一步（即 $A\to\beta\in P$），则称 $\beta$ 是**直接短语**（simple phrase）。一个句型的最左直接短语称为该句型的**句柄**（handle）。若从一个句子出发，每一步都把当前句型的句柄替换为相应产生式的左部，直到得到 $S$，则称该归约序列为**规范归约**（canonical reduction），一步归约记作 $\rightsquigarrow$。

!!! abstract "定理 5.1（最右推导与规范归约的对偶性）"
    对 $G$ 的任意句子 $w$，$w$ 的一个最右推导（规范推导）与一个从 $w$ 到 $S$ 的规范归约序列一一对应，且互为逆过程。

??? note "证明"
    **要证**：最右推导 $S=\gamma_0\Rightarrow_{rm}\gamma_1\Rightarrow_{rm}\cdots\Rightarrow_{rm}\gamma_n=w$ 与规范归约 $w=\gamma_n\rightsquigarrow\gamma_{n-1}\rightsquigarrow\cdots\rightsquigarrow\gamma_0=S$ 一一对应，且由 $\gamma_i$ 归约到 $\gamma_{i-1}$ 的一步归约的是 $\gamma_i$ 的句柄。

    设最右推导的某一步把 $\gamma_{i-1}$ 中最右非终结符 $A$ 用 $A\to\beta$ 展开为 $\gamma_i$。由于 $A$ 右侧已全是终结符、左侧的非终结符尚未展开，新挂上的 $\beta$ 子树在 $\gamma_i$ 中是高度为 1 的直接短语，并且其左边没有别的直接短语，故它是 $\gamma_i$ 的句柄。

    于是从 $w=\gamma_n$ 出发，依次对 $\gamma_n,\gamma_{n-1},\dots,\gamma_1$ 的句柄作归约，得到 $\gamma_0=S$，这正是上述推导的逆序；反之，把任一规范归约序列反向读出，每步都展开最右非终结符，得到最右推导。故一一对应。$\square$

求句柄的输入是一个句型及其语法树，输出是句柄；语法树结点有限，故下列步骤必终止：

1. 画出该句型的语法树，未展开的非终结符也画成叶结点；
2. 找出全部高度为 1 的内部结点，其子树结果构成全部直接短语；
3. 取这些直接短语中最左边的一个，即为句柄。

自底向上分析器采用移进-归约（shift-reduce parsing）结构：用栈保存已读入的符号，比较栈顶与输入的下一个记号，决定移进（shift）还是按某条产生式归约（reduce）。栈中内容总是某个最右推导所得句型的前缀，称为**活前缀**（viable prefix），其精确刻画见 [自底向上语法分析](lr.md)。

若文法二义，同一句子可能有多棵语法树，从而句柄可能不唯一，分析器会在某些状态上无法决定动作，这就是**冲突**；解决方式包括改写文法或声明优先级，见 [自底向上语法分析](lr.md)。

## 例题

!!! example "例 6.1（最右推导、规范归约与句柄）"
    文法 $G$：$E\to E+T\mid T$，$T\to T*F\mid F$，$F\to(E)\mid\text{id}$。对句子 $\text{id}+\text{id}*\text{id}$：(1) 写出一个最右推导；(2) 写出对应的规范归约序列并指出每步归约的句柄；(3) 求句型 $E+T*F$ 的全部短语、直接短语与句柄。

??? note "解答"
    **目标**：写出 $\text{id}+\text{id}*\text{id}$ 的最右推导与规范归约序列，并求出 $E+T*F$ 的短语、直接短语与句柄。

    **(1)** 最右推导：

    $$E\Rightarrow_{rm}E+T\Rightarrow_{rm}E+T*F\Rightarrow_{rm}E+T*\text{id}\Rightarrow_{rm}E+F*\text{id}\Rightarrow_{rm}E+\text{id}*\text{id}\Rightarrow_{rm}T+\text{id}*\text{id}\Rightarrow_{rm}F+\text{id}*\text{id}\Rightarrow_{rm}\text{id}+\text{id}*\text{id}.$$

    **(2)** 规范归约：

    $$\text{id}+\text{id}*\text{id}\rightsquigarrow F+\text{id}*\text{id}\rightsquigarrow T+\text{id}*\text{id}\rightsquigarrow E+\text{id}*\text{id}\rightsquigarrow E+F*\text{id}\rightsquigarrow E+T*\text{id}\rightsquigarrow E+T*F\rightsquigarrow E+T\rightsquigarrow E.$$

    每步所用产生式依次为 $F\to\text{id}$、$T\to F$、$E\to T$、$F\to\text{id}$、$T\to F$、$F\to\text{id}$、$T\to T*F$、$E\to E+T$；由定理 5.1，归约对象依次是当前句型的句柄。

    **(3)** $E+T*F$ 的短语为 $T*F$（相对右子 $T$）与 $E+T*F$（相对根 $E$）；高度为 1 的直接短语只有 $T*F$，故句柄为 $T*F$。$\square$

!!! example "例 6.2（判断 Chomsky 类型）"
    判断下列文法的 Chomsky 类型：(a) $S\to aB,\ B\to bB\mid b$；(b) $S\to aSb\mid ab$；(c) $S\to aSBC\mid aBC,\ CB\to BC,\ aB\to ab,\ bB\to bb,\ bC\to bc,\ cC\to cc$。

??? note "解答"
    **目标**：判断三个文法的最严格 Chomsky 类型并说明依据。

    (a) 每条产生式都是 $A\to aB$ 或 $A\to a$ 的右线性形式，故为 3 型，生成 $\{ab^n\mid n\ge1\}$。

    (b) 产生式左部都是单个非终结符，故为 2 型；它生成 $\{a^nb^n\mid n\ge1\}$，该语言不是正规语言（判定见 [词法分析与有穷自动机](lexer.md)），结合定理 3.1 知它不是 3 型。

    (c) $CB\to BC$ 与 $aB\to ab$ 等产生式左部含两个符号，故不是 2 型；每条产生式都满足 $|\beta|\ge|\alpha|$，故为 1 型；它生成 $\{a^nb^nc^n\mid n\ge1\}$。$\square$

## 习题

1. 构造生成下列语言的文法，并指出各属于 Chomsky 哪一型：$L_1=\{a^ib^j\mid i,j\ge1\}$、$L_2=\{a^nb^n\mid n\ge1\}$、$L_3=\{a^nb^nc^n\mid n\ge1\}$。
2. 判断文法 $S\to SS\mid a\mid b$ 是否二义；若是，写出同一句子的两棵不同语法树，并给出一个等价的无二义文法。
3. 证明文法 $S\to aSb\mid\varepsilon$ 生成的语言是 $\{a^nb^n\mid n\ge0\}$。

??? note "习题答案"
    **1.** $L_1$：$S\to aS\mid aA$，$A\to bA\mid b$，右线性，3 型；$L_2$：$S\to aSb\mid ab$，2 型但非 3 型；$L_3$：同例 6.2(c) 的文法，1 型。

    **2.** 是二义的；句子 $aba$ 有两棵语法树：根 $S\to SS$ 分别分成 $(ab)a$ 与 $a(ba)$，两个子串都可由 $S$ 生成。等价的无二义文法可取 $S\to aS\mid bS\mid a\mid b$，它生成 $\{a,b\}^+$ 且每个句子的推导唯一。

    **3.** 对 $n$ 归纳：$n=0$ 时 $S\Rightarrow\varepsilon$；若 $S\Rightarrow^*a^nb^n$，则 $S\Rightarrow aSb\Rightarrow^*aa^nb^nb=a^{n+1}b^{n+1}$，故 $\{a^nb^n\mid n\ge0\}\subseteq L(G)$。

    反之，对推导步数归纳，含 $S$ 的句型都形如 $a^nSb^n$，代入 $S\to\varepsilon$ 后得到 $a^nb^n$，故 $L(G)\subseteq\{a^nb^n\mid n\ge0\}$。$\square$

## 相关页面

- 先修：[编译程序与编译过程](intro.md)、[预备知识：集合、Peano 公理与可数集](../../math/logic/preliminaries.md)
- 后续：[词法分析与有穷自动机](lexer.md)、[自顶向下语法分析](ll.md)、[自底向上语法分析](lr.md)、[语法制导翻译与中间代码](sdt.md)
- 延伸：[形式算术与递归函数](../../math/logic/formal-arithmetic.md)、[术语表（中英对照）](../../appendix/glossary.md)
