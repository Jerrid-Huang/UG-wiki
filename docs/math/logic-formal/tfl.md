# 真值函数逻辑

真值函数逻辑（truth-functional logic，TFL）研究只依赖联结词真值条件的推理：一个论证是否有效，往往与句子内容的含义无关，只取决于其中“并且”“或者”“并非”“如果……那么”的搭配方式。本页从论证与有效性出发，引入 TFL 的句子与五个联结词，用真值表定义重言式与语义推论，最后讨论功能完备性：为什么少数几个联结词就足以表达一切真值函数。

!!! tip "前置与后续"
    前置：命题逻辑的基本概念与真值指派，见[数理逻辑：预备知识](../logic/preliminaries.md)。后续：[一阶逻辑与自然演绎](fol.md)；形式系统与元定理见[命题逻辑](../logic/propositional.md)与[形式算术与哥德尔不完备性](../logic/incompleteness.md)。

## 1. 论证、形式有效性与 TFL 语言

### 1.1 有效性、反例与符号化

!!! abstract "定义 1.1（论证与有效性）"
    一个**论证**（argument）由若干**前提**（premises）与一个**结论**（conclusion）组成。若不存在使所有前提为真而结论为假的情形，则称该论证**有效**（valid），否则称**无效**（invalid）。使前提全真而结论为假的情形称为该论证的**反例**（counterexample）。

有效性的核心是“前提真则结论真”这一不可能性，它与前提事实上真假无关：无效论证可以有真前提和真结论，有效论证也可以有假前提。因此判断有效性不能只看事实，必须考察一切可能情形。

!!! abstract "定义 1.2（TFL 的句子）"
    TFL 的符号包括**句字母**（sentence letters）$A,B,C,\dots$（可带数字下标）、五个联结词 $\neg,\land,\lor,\to,\leftrightarrow$ 与括号。**句子**（sentence）由以下归纳规则生成：
    
    - 每个句字母是句子；
    - 若 $A$ 是句子，则 $\neg A$ 是句子；
    - 若 $A,B$ 是句子，则 $(A\land B)$、$(A\lor B)$、$(A\to B)$、$(A\leftrightarrow B)$ 是句子；
    - 除此之外没有别的句子。
    
    构造句子时最后引入的联结词称为**主逻辑运算符**（main logical operator）；以某联结词为主运算符的子句称为该联结词的**辖域**（scope）。

符号化需要一个**符号化键**（symbolization key），例如 $A$：外面在下雨；$C$：Jenny 很痛苦。于是论证“外面在下雨；如果外面在下雨，那么 Jenny 很痛苦；所以 Jenny 很痛苦”可写成 $A,A\to C\therefore C$。这里的 $\therefore$ 读作“所以”，是元语言符号，不属于 TFL。

形式有效性并不等于一切有效性。“Juanita 是雌狐，所以 Juanita 是狐狸”有效，但依赖词义而非形式；“雕塑通体绿色，所以它不是通体红色”同样如此，因为与它同形的“雕塑通体绿色，所以它不是通体发亮”无效。TFL 只刻画由联结词决定的推理，这既是它的能力，也是它的边界。

### 1.2 真值指派与结构的唯一性

!!! abstract "定义 1.3（真值指派）"
    给每个句字母指派真值 T 或 F 的函数称为一个**真值指派**（valuation）。若两个句子含有相同的句字母，则同一个真值指派同时决定它们的真值。

!!! abstract "定理 1.1（真值的唯一确定性）"
    设 $v$ 是一个真值指派，$A$ 是任意 TFL 句子。则 $A$ 在 $v$ 下的真值由 $v$ 与 $A$ 的构造唯一确定。

??? note "证明"
    **要证**：对每个 TFL 句子 $A$ 与每个真值指派 $v$，$A$ 在 $v$ 下的真值存在且唯一。
    **已知**：$v$ 已给每个句字母指派唯一的 T 或 F，五个联结词的真值条件固定。
    
    对 $A$ 的构造作结构归纳。**第一步（基础）**：若 $A$ 是句字母，则 $v$ 直接给出唯一的真值。**第二步（归纳）**：设 $A=\neg B$，且 $B$ 的真值唯一；按否定规则，$B$ 真时 $\neg B$ 假、$B$ 假时 $\neg B$ 真，故 $\neg B$ 的真值唯一。设 $A=(B\circ C)$，其中 $\circ$ 是二元联结词，且 $B,C$ 的真值唯一；每个二元联结词的特征真值表对 $B,C$ 的四种组合各给出唯一输出，故 $A$ 的真值唯一。
    
    **结论**：由归纳原理，一切 TFL 句子的真值都被 $v$ 唯一确定，因此可以逐行计算真值表。$\square$

## 2. 五个真值函数联结词

!!! abstract "定义 2.1（五个联结词）"
    TFL 有五个**真值函数联结词**（truth-functional connectives），真值条件如下：
    
    - **否定**（negation）：$\neg A$ 真当且仅当 $A$ 假；
    - **合取**（conjunction）：$A\land B$ 真当且仅当 $A,B$ 都真；
    - **析取**（disjunction）：$A\lor B$ 真当且仅当 $A,B$ 至少一个真；
    - **条件句**（conditional）：$A\to B$ 假当且仅当 $A$ 真且 $B$ 假；
    - **双条件句**（biconditional）：$A\leftrightarrow B$ 真当且仅当 $A,B$ 真值相同。

前四个二元联结词的特征真值表可以并列写出：

| $A$ | $B$ | $A\land B$ | $A\lor B$ | $A\to B$ | $A\leftrightarrow B$ |
| :--: | :--: | :--: | :--: | :--: | :--: |
| T | T | T | T | T | T |
| T | F | F | T | F | F |
| F | T | F | T | T | F |
| F | F | F | F | T | T |

$\lor$ 表达的是**相容或**（inclusive or）：$A,B$ 都真时 $A\lor B$ 仍真。日常英语的“要么……要么……”常带排他意味，但排他或可以用 $\lor,\land,\neg$ 组合表达。

!!! abstract "定义 2.2（真值函数性与实质条件句）"
    一个联结词是**真值函数**（truth-functional）的，当且仅当以它为主运算符的复合句真值被成分句真值唯一决定。由真值函数联结词构成的 $A\to B$ 称为**实质条件句**（material conditional），它只断言“并非前提真而结论假”，不表示因果联系或反事实依赖。

实质条件句在 $A$ 假时一律为真，这常令人不适。教材用 Lara 在纸上画形状的例子为它辩护：若“任何灰色形状都是圆的”没有反例，它便为真；而反例只能出现在“灰且不圆”的情形，故条件句只在 $A$ 真 $B$ 假时为假。但这只是“最好的真值函数条件句”，反事实条件句（“如果 Hillary 当选，她会变成气球”）的真假不由前后件真值决定，因而超出 TFL。

符号化时有几个常见对应：$A$ only if $B$ 译为 $A\to B$；$A$ if $B$ 译为 $B\to A$；“unless $A$, $B$”译为 $\neg A\to B$，它与 $A\lor B$ 等价；排他或译为 $(A\lor B)\land\neg(A\land B)$；$A\leftrightarrow B$ 等价于 $(A\to B)\land(B\to A)$。

!!! abstract "命题 2.1（条件句的析取表示）"
    对任意 TFL 句子 $A,B$，$A\to B$ 与 $\neg A\lor B$ 逻辑等价。

??? note "证明"
    **要证**：对每个真值指派，$A\to B$ 与 $\neg A\lor B$ 的真值相同。
    **已知**：$A,B$ 的四种真值组合穷尽了所有可能。
    
    按四种组合逐一检查。**第一步**：$A$ 真、$B$ 真时，$A\to B$ 真，$\neg A$ 假而 $\neg A\lor B$ 真。**第二步**：$A$ 真、$B$ 假时，$A\to B$ 假，$\neg A$ 假且 $B$ 假，故 $\neg A\lor B$ 假。**第三步**：$A$ 假时，无论 $B$ 真假，$A\to B$ 都真，而 $\neg A$ 真，故 $\neg A\lor B$ 也真。
    
    **结论**：四种组合下两式真值完全一致，故它们等价。$\square$

## 3. 真值表与语义概念

### 3.1 完备真值表

含 $n$ 个句字母的句子，其**完备真值表**（complete truth table）有 $2^n$ 行，每行对应一个真值指派；列按子句由内向外排列，最后标出主运算符那一列。例如 $(H\land I)\to H$ 有四行：

| $H$ | $I$ | $H\land I$ | $(H\land I)\to H$ |
| :--: | :--: | :--: | :--: |
| T | T | T | T |
| T | F | F | T |
| F | T | F | T |
| F | F | F | T |

最后一列全为 T，所以它是重言式。若只想推翻“某句是重言式”，不必列全表：找出使它为假的一行即可；这类只列部分行的表称为**部分真值表**（partial truth table）。

### 3.2 语义概念

!!! abstract "定义 3.1（重言式、矛盾式与偶然句）"
    设 $A$ 是 TFL 句子。若 $A$ 在每个真值指派下都真，则称 $A$ 为**重言式**（tautology）；若 $A$ 在每个真值指派下都假，则称 $A$ 为**矛盾式**（contradiction）；若 $A$ 既非重言式也非矛盾式，则称 $A$ 为**偶然句**（contingent sentence）。

!!! abstract "定义 3.2（语义推论与等价）"
    设 $A_1,\dots,A_n,C$ 是 TFL 句子。若不存在真值指派使所有 $A_i$ 真而 $C$ 假，则称 $A_1,\dots,A_n$ **语义蕴涵**（semantically entail）$C$，记作
    
    $$A_1,\dots,A_n\models C.$$
    
    若 $A$ 与 $B$ 在每一真值指派下真值相同，则称 $A,B$ **逻辑等价**（logically equivalent），记作 $A\equiv B$。左侧为空的 $\models C$ 表示 $C$ 是重言式。

注意 $\models$ 与 $\to$ 分属不同层次：$\to$ 是 TFL 的联结词，$A\to B$ 仍是 TFL 句子；$\models$ 是元语言符号，$A\models B$ 是关于句子的断言。混淆二者是初学时的典型错误：$A\models B$ 成立时 $A\to B$ 是重言式，但“$A\models B$”本身不是 TFL 句子。

!!! abstract "定理 3.1（重言式与语义推论）"
    对任意 $n\ge 1$ 与 TFL 句子 $A_1,\dots,A_n,C$，$A_1,\dots,A_n\models C$ 当且仅当 $(A_1\land\cdots\land A_n)\to C$ 是重言式。

??? note "证明"
    **要证**：两个方向——前提蕴涵结论时相应条件句是重言式，反之亦然。
    **已知**：$\models$ 与重言式都只涉及真值指派，$n\ge 1$。
    
    **第一步（必要性）**：设 $A_1,\dots,A_n\models C$。任取指派 $v$。若 $v$ 使所有 $A_i$ 真，则由蕴涵定义 $v$ 使 $C$ 真，条件句真；若 $v$ 使某个 $A_i$ 假，则合取 $A_1\land\cdots\land A_n$ 假，条件句仍真。故条件句在一切指派下真。
    
    **第二步（充分性）**：设 $(A_1\land\cdots\land A_n)\to C$ 是重言式。任取使所有 $A_i$ 真的指派 $v$。此时合取真，而条件句真，故 $C$ 不可能假，只能真。于是使前提全真的指派都使结论真，即 $A_1,\dots,A_n\models C$。
    
    **结论**：两个方向都成立，故等价。$\square$

!!! abstract "定理 3.2（真值表判定法）"
    设前提 $A_1,\dots,A_n$ 与结论 $C$ 共含 $m$ 个句字母。论证 $A_1,\dots,A_n\therefore C$ 有效，当且仅当其完备真值表的 $2^m$ 行中没有一行使所有前提真而结论假。

??? note "证明"
    **要证**：真值表没有“前提真、结论假”的行，当且仅当论证有效。
    **已知**：完备表对 $m$ 个句字母枚举全部 $2^m$ 个真值指派，每行恰对应一个指派。
    
    **第一步**：由定理 1.1，每行中每个前提与结论的真值都被该行指派唯一确定，故“表中存在前提全真而结论假的行”等价于“存在使前提全真结论假的真值指派”，即存在反例。**第二步**：表中没有这样的行，等价于不存在反例；“不存在反例”正是有效性的定义。
    
    **结论**：真值表的行与指派一一对应，故判定条件与有效性定义等价。$\square$

## 4. 判定流程与反例

判定论证是否有效，通常先写出符号化键并把论证译成 TFL；再找出全部句字母，列完备真值表；最后检查是否存在“前提真、结论假”的行。若存在，该行就是反例；若不存在，论证有效。这里有一个不对称：**证明无效只需一个反例，证明有效必须覆盖全部指派**。

教材的例子是：前提 $\neg L\to(J\lor L)$ 与 $\neg L$，结论 $J$。由 $\neg L$ 真知 $L$ 假，此时 $\neg L\to(J\lor L)$ 的真值等于 $J$；两前提同时为真只在 $J$ 真、$L$ 假这一行，而该行结论 $J$ 也真，故论证有效。若论证是 $A\to B,B\therefore A$，则取 $A$ 假、$B$ 真即得反例，故无效。

含 $n$ 个句字母的句子已有 $2^n$ 行，论证的句字母一多，真值表就急剧膨胀。这既是形式证明（自然演绎）的动机，也提示另一个问题：究竟需要多少个联结词，才能表达全部真值表？下一节给出回答。

## 5. 功能完备性

!!! abstract "定义 5.1（功能完备）"
    一组联结词**联合功能完备**（jointly functionally complete），当且仅当对任意 $n$ 元真值函数（任意 $2^n$ 行的真值表），都存在只含这些联结词与句字母的句子，其真值表与该函数一致。

!!! abstract "定理 5.1（功能完备性定理）"
    TFL 的五个联结词联合功能完备；更强地，$\{\neg,\land,\lor\}$ 已经联合功能完备。

??? note "证明"
    **要证**：任给 $n\ge 1$ 元真值函数 $f$，都能用只含 $\neg,\land,\lor$ 的句子表达。
    **已知**：$f$ 的真值表有 $2^n$ 行，每行是一个真值指派。
    
    **第一步**：若 $f$ 在所有行取 F，则取 $A\land\neg A$（$A$ 为任一句字母），它在一切指派下假，与 $f$ 一致。**第二步**：否则，对每一行使 $f$ 取 T 的行 $r$ 构造**合取子句** $D_r$：对该行中每个句字母 $X$，若 $X$ 取 T 则写入 $X$，若取 F 则写入 $\neg X$，再把所有文字用 $\land$ 连接。$D_r$ 恰在指派 $r$ 下真：每个文字都按 $r$ 的取值取真，而合取真当且仅当所有合取项真。**第三步**：把所有 $D_r$ 用 $\lor$ 连接得 $D$。任取指派 $v$：若 $v$ 是使 $f$ 取 T 的行，则相应的 $D_r$ 真，故 $D$ 真；若 $v$ 使 $f$ 取 F，则 $v$ 与每个使 $f$ 取 T 的行至少在一个句字母上不同，相应 $D_r$ 必假，所有 $D_r$ 都假，故 $D$ 假。
    
    **结论**：$D$ 的真值表恰为 $f$，故 $\{\neg,\land,\lor\}$ 功能完备，五个联结词也联合功能完备。$\square$

!!! abstract "定理 5.2（$\{\neg,\land\}$ 的功能完备性）"
    仅用 $\neg$ 与 $\land$ 就能表达一切真值函数。

??? note "证明"
    **要证**：每个只含 $\neg,\land,\lor$ 的句子都有等价的、只含 $\neg,\land$ 的句子。
    **已知**：$\lor$ 可由 $\neg,\land$ 定义：$(A\lor B)\equiv\neg(\neg A\land\neg B)$。
    
    对句子的构造作归纳。**第一步**：若 $D$ 是句字母，取 $D'=D$。**第二步**：若 $D=\neg E$，由归纳假设有只含 $\neg,\land$ 的 $E'\equiv E$，取 $D'=\neg E'$。**第三步**：若 $D=(E\land F)$，取 $D'=(E'\land F')$。**第四步**：若 $D=(E\lor F)$，由上述等价式取 $D'=\neg(\neg E'\land\neg F')$，于是 $D'\equiv D$。
    
    **结论**：每个 $\{\neg,\land,\lor\}$ 句子都能改写成 $\{\neg,\land\}$ 句子，故 $\{\neg,\land\}$ 功能完备。$\square$

!!! abstract "命题 5.1（$\{\lor\}$ 不是功能完备的）"
    设 $X$ 是句字母。不存在只含 $\lor$ 与句字母、且与 $\neg X$ 等价的句子，因此单个 $\lor$ 不能表达一切真值函数。

??? note "证明"
    **要证**：凡只含 $\lor$ 的句子都单调，而 $\neg X$ 不单调，故 $\neg X$ 不可表达。
    **已知**：称指派 $v$ 不大于 $v'$（记 $v\le v'$），若对每个句字母 $Y$，$v(Y)=T$ 蕴含 $v'(Y)=T$；只含 $\lor$ 的句子由句字母经 $\lor$ 逐层构造。
    
    **第一步（基础）**：若 $D$ 是句字母 $X$，$v\le v'$ 且 $v(X)=T$ 时 $v'(X)=T$，故 $D$ 单调。**第二步（归纳）**：设 $E,F$ 单调，$D=(E\lor F)$。若 $v(D)=T$，则 $v(E)=T$ 或 $v(F)=T$；不妨设前者，由 $E$ 单调得 $v'(E)=T$，故 $v'(D)=T$。所以 $D$ 单调。**第三步**：取句字母 $X$ 与指派 $v(X)=F$、$v'(X)=T$，则 $v\le v'$，但 $v(\neg X)=T$ 而 $v'(\neg X)=F$，故 $\neg X$ 不单调。
    
    **结论**：等价要求在所有指派上真值相同，而只含 $\lor$ 的句子不能与不单调的 $\neg X$ 等价。$\square$

单个联结词也能功能完备。**Sheffer 竖**（Sheffer stroke）$A\uparrow B$ 读作“并非二者皆真”，满足 $\neg A\equiv(A\uparrow A)$ 与 $A\lor B\equiv(A\uparrow A)\uparrow(B\uparrow B)$，因此 $\{\uparrow\}$ 单独功能完备；**Peirce 箭头**$A\downarrow B$（“二者皆假”）同样如此。这也说明 TFL 的五个联结词存在冗余。

## 例题

!!! example "例 1（unless 的两种符号化）"
    用符号化键 $J$：你穿外套；$D$：你会感冒，符号化“除非你穿外套，否则你会感冒”，并用真值表验证两种译法等价。

??? note "解答"
    **译法一**：$\neg J\to D$。**译法二**：$J\lor D$。列真值表：
    
    | $J$ | $D$ | $\neg J$ | $\neg J\to D$ | $J\lor D$ |
    | :--: | :--: | :--: | :--: | :--: |
    | T | T | F | T | T |
    | T | F | F | T | T |
    | F | T | T | T | T |
    | F | F | T | F | F |
    
    两列真值完全相同，故 $\neg J\to D\equiv J\lor D$。这说明“unless $A$, $B$”既可译为 $\neg A\to B$，也可译为 $A\lor B$。

!!! example "例 2（用真值表判定论证）"
    判定论证 $A\to B,\neg B\therefore\neg A$ 是否有效；若把结论换成 $A$，结论如何？

??? note "解答"
    列四行真值表：
    
    | $A$ | $B$ | $A\to B$ | $\neg B$ | $\neg A$ | $A$ |
    | :--: | :--: | :--: | :--: | :--: | :--: |
    | T | T | T | F | F | T |
    | T | F | F | T | F | T |
    | F | T | T | F | T | F |
    | F | F | T | T | T | F |
    
    两前提同时为真的行只有 $A$ 假、$B$ 假一行，该行 $\neg A$ 真，故原论证有效，这正是**拒取式**（modus tollens）。若结论换成 $A$，同一行前提真而 $A$ 假，故新论证无效，反例为 $A$ 假、$B$ 假。

!!! example "例 3（用 $\{\neg,\land\}$ 表达异或）"
    把排他或 $A\oplus B$ 表达为只含 $\neg,\land$ 的句子，并说明它为何符合“二者恰有一个为真”。

??? note "解答"
    先写成 $A\oplus B\equiv(A\lor B)\land\neg(A\land B)$，再用 $A\lor B\equiv\neg(\neg A\land\neg B)$ 消去 $\lor$，得
    
    $$A\oplus B\equiv\neg(\neg A\land\neg B)\land\neg(A\land B).$$
    
    验证：$A,B$ 同真时 $\neg(A\land B)$ 假；$A,B$ 同假时 $\neg(\neg A\land\neg B)$ 假；两种情况下合取都假。$A,B$ 一真一假时两个因子都真，合取真。故该式恰在二者之一为真时为真，即排他或。

## 习题

1. 用真值表判定论证 $(P\lor Q)\to R,\neg R\therefore\neg P\land\neg Q$ 是否有效。
2. 证明 $\{\neg,\to\}$ 联合功能完备（提示：用命题 2.1 与 $\neg(A\to\neg B)\equiv A\land B$）。
3. 判定 $(A\to B)\lor(B\to A)$ 是否为重言式，并说明 $(A\to B)\land(B\to A)$ 与 $A\leftrightarrow B$ 是否等价。

??? note "习题答案"
    **1.** 由 $\neg R$ 真知 $R$ 假。若 $(P\lor Q)\to R$ 真而 $R$ 假，则 $P\lor Q$ 必须假，故 $P,Q$ 都假，于是 $\neg P\land\neg Q$ 真。所以不存在前提真而结论假的行，论证有效；满足两前提的行只有 $P,Q,R$ 全假一行。
    
    **2.** 由定理 5.1，只需把 $\lor,\land,\leftrightarrow$ 消去。由命题 2.1，$A\lor B\equiv\neg A\to B$；对 $A\to\neg B$ 用命题 2.1 得 $\neg A\lor\neg B$，否定之得 $A\land B\equiv\neg(A\to\neg B)$；又 $A\leftrightarrow B\equiv(A\to B)\land(B\to A)$。对句子结构归纳，即得任意真值函数都可由 $\{\neg,\to\}$ 表达。
    
    **3.** 是重言式：若 $A\to B$ 假，则 $A$ 真 $B$ 假，此时 $B\to A$ 真，析取为真；若 $A\to B$ 真，析取也为真。第二问：两式等价，因为 $A\leftrightarrow B$ 的定义就是双向条件句的合取，两列真值表逐行相同。

## 相关页面

- 后续：[一阶逻辑与自然演绎](fol.md)
- 同区：[形式逻辑（forallx）](index.md)
- 概念对照：[命题逻辑](../logic/propositional.md)、[谓词逻辑](../logic/predicate.md)
- 元理论：[形式算术与哥德尔不完备性](../logic/incompleteness.md)
- 基础：[数理逻辑：预备知识](../logic/preliminaries.md)

## 教材出处

教材：*forallx: An Introduction to Formal Logic*（Magnus、Button、Trueman、Zach 等，Calgary 版，CC BY 4.0），第 II–III 部分（第 4–15 章），PDF p.36–118。
教材：同上，第 IX 部分第 46 章（功能完备性），PDF p.385–390。
