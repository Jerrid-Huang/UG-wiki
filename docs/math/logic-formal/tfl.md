# 真值函数逻辑

判断论证是否有效，不能只看句子在事实上的真假，而要看前提为真时结论是否可能为假。真值函数逻辑（truth-functional logic，TFL）研究只由联结词真值条件决定的推理。本页给出 TFL 的句子与符号化，用真值指派和真值表定义重言式与语义蕴涵，再给出真值表判定流程与功能完备性。

!!! tip "前置与后续"
    前置：无（集合与归纳法背景见[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)）；后续：[一阶逻辑与自然演绎](fol.md)；形式系统与元定理见[命题演算](../logic/propositional.md)与[不完备性定理](../logic/incompleteness.md)。

## 1. 对象语言与符号化

论证“外面在下雨；如果外面在下雨，那么 Jenny 很痛苦；所以 Jenny 很痛苦”中，各句的真假只由句字母的真值与联结词的搭配决定，与句子内容无关。先把整句拆成句字母和五个联结词，才能写出精确的形式。

!!! abstract "定义 1.1（TFL 的句子）"
    TFL 的符号包括**句字母**（sentence letter）$A,B,C,\dots$（可带数字下标）、五个联结词 $\neg,\land,\lor,\to,\leftrightarrow$ 与括号。**句子**（sentence）由以下归纳规则生成：
    
    - 每个句字母是句子；
    - 若 $A$ 是句子，则 $\neg A$ 是句子；
    - 若 $A,B$ 是句子，则 $(A\land B)$、$(A\lor B)$、$(A\to B)$、$(A\leftrightarrow B)$ 是句子；
    - 除此之外没有别的句子。
    
    构造句子时最后引入的联结词称为**主逻辑运算符**（main logical operator，简称主运算符）。$A$ 的构造过程中出现的句子称为 $A$ 的**子句**（subformula）；一个联结词所支配的子句称为它的**辖域**（scope）。

符号化需要一个**符号化键**（symbolization key），例如 $A$：外面在下雨；$B$：Jenny 很痛苦。上述论证即 $A,A\to B\therefore B$，其中 $\therefore$ 读作“所以”，是元语言符号，不属于 TFL 句子。“除非 $A$，否则 $B$”译为 $\neg A\to B$。

## 2. 真值指派与真值表

TFL 句子的真假由句字母的取值与联结词的真值条件逐层决定。

!!! abstract "定义 2.1（真值指派）"
    给每个句字母指派真值 T 或 F 的函数称为一个**真值指派**（valuation）。

!!! abstract "定义 2.2（五个联结词的真值条件）"
    **否定**（negation）的规则是：$\neg A$ 真当且仅当 $A$ 假。四个二元联结词**合取**（conjunction）、**析取**（disjunction）、**条件句**（conditional）、**双条件句**（biconditional）的真值条件如下表：
    
    | $A$ | $B$ | $A\land B$ | $A\lor B$ | $A\to B$ | $A\leftrightarrow B$ |
    | :--: | :--: | :--: | :--: | :--: | :--: |
    | T | T | T | T | T | T |
    | T | F | F | T | F | F |
    | F | T | F | T | T | F |
    | F | F | F | F | T | T |

$\lor$ 是**相容或**（inclusive or）：$A,B$ 都真时 $A\lor B$ 仍真；排他或须另行定义为 $(A\lor B)\land\neg(A\land B)$。

!!! abstract "定义 2.3（真值函数性与实质条件句）"
    一个联结词是**真值函数**（truth-functional）的，当且仅当以它为主运算符的复合句的真值被其子句的真值唯一决定。由真值函数联结词构成的条件句 $A\to B$ 称为**实质条件句**（material conditional），其真值只由前后件真值决定，不表示因果或反事实依赖。

实质条件句只断言“并非 $A$ 真而 $B$ 假”，故 $A$ 假时一律为真。这是真值函数条件句的约定；反事实条件句（counterfactual conditional）的真假不由前后件真值决定，超出 TFL。

## 3. 语义概念

有了真值指派，论证的有效性与句子的恒真性都可表述为对一切指派的断言。

!!! abstract "定义 3.1（论证与有效性）"
    一个**论证**（argument）由若干**前提**（premise）与一个**结论**（conclusion）组成。若不存在使所有前提为真而结论为假的真值指派，则称该论证**有效**（valid），否则称**无效**（invalid）；使前提全真而结论假的真值指派称为该论证的**反例**（counterexample）。

有效性只关乎“前提真则结论真”的不可能性，与事实真假无关：无效论证可以有真前提和真结论，有效论证也可以有假前提。形式有效性也不等于一切日常有效推理——“雕塑通体绿色，所以它不是通体红色”依赖词义，不由形式保证。

!!! abstract "定义 3.2（重言式、语义蕴涵与逻辑等价）"
    设 $A,B,A_1,\dots,A_n,C$ 是 TFL 句子：
    
    - **重言式**（tautology）：$A$ 在每个真值指派下都真；
    - **矛盾式**（contradiction）：$A$ 在每个真值指派下都假；
    - **偶然句**（contingent sentence）：$A$ 既非重言式也非矛盾式；
    - **语义蕴涵**（semantically entail）：$A_1,\dots,A_n\models C$，即不存在使所有 $A_i$ 真而 $C$ 假的真值指派；
    - **逻辑等价**（logically equivalent）：$A\equiv B$，即 $A,B$ 在每一真值指派下真值相同。
    
    约定左侧为空的 $\models C$ 表示 $C$ 是重言式。

$\to$ 是 TFL 的联结词，$A\to B$ 仍是 TFL 句子；$\models$ 是元语言符号，$A\models B$ 是关于句子的断言。$A\models B$ 成立时 $A\to B$ 是重言式，但“$A\models B$”本身不是 TFL 句子。

!!! abstract "命题 3.1（条件句的析取表示）"
    对任意 TFL 句子 $A,B$，$A\to B$ 与 $\neg A\lor B$ 逻辑等价。

??? note "证明"
    **要证**：对每个真值指派，$A\to B$ 与 $\neg A\lor B$ 的真值相同。
    **已知**：$A,B$ 的四种真值组合穷尽所有可能。
    
    按四种组合逐一检查。**第一步**：$A$ 真、$B$ 真时，$A\to B$ 真，$\neg A$ 假而 $\neg A\lor B$ 真。**第二步**：$A$ 真、$B$ 假时，两式都假。**第三步**：$A$ 假时，无论 $B$ 真假，$A\to B$ 与 $\neg A\lor B$ 都真。
    
    **结论**：四种组合下两式真值完全一致，故它们等价。$\square$

所以条件句可以改写成只含 $\neg,\lor$ 的句子。

!!! abstract "定理 3.1（重言式与语义蕴涵）"
    对任意 $n\ge 1$ 与 TFL 句子 $A_1,\dots,A_n,C$，$A_1,\dots,A_n\models C$ 当且仅当 $(A_1\land\cdots\land A_n)\to C$ 是重言式。

??? note "证明"
    **要证**：上述两个断言等价，即 $A_1,\dots,A_n\models C$ 成立当且仅当 $(A_1\land\cdots\land A_n)\to C$ 在一切指派下真。
    **已知**：$\models$ 与重言式都只涉及真值指派。
    
    **第一步（必要性）**：设 $A_1,\dots,A_n\models C$。若指派 $v$ 使所有 $A_i$ 真，则由定义 $v$ 使 $C$ 真，条件句真；若某个 $A_i$ 假，则合取假，条件句仍真。故条件句在一切指派下真。
    
    **第二步（充分性）**：设 $(A_1\land\cdots\land A_n)\to C$ 是重言式。若 $v$ 使所有 $A_i$ 真，则合取真，由条件句真得 $C$ 真，即 $A_1,\dots,A_n\models C$。
    
    **结论**：两个方向都成立，故等价。$\square$

这把语义蕴涵的判定归约为重言式的判定。

## 4. 真值表判定与反例

一个论证只含有限个句字母，语义概念可以机械化检查：枚举它们的全部真值指派即可。

!!! abstract "定义 4.1（完备真值表与部分真值表）"
    含 $n$ 个句字母的句子或论证，其**完备真值表**（complete truth table）有 $2^n$ 行，每行对应一个真值指派；每个句子的列按子句由内向外排列，主运算符所在列居后。只列部分行的表称为**部分真值表**（partial truth table），推翻重言式或有效性时找出相应一行即可。

例如 $(A\land B)\to A$ 的完备真值表有四行：

| $A$ | $B$ | $A\land B$ | $(A\land B)\to A$ |
| :--: | :--: | :--: | :--: |
| T | T | T | T |
| T | F | F | T |
| F | T | F | T |
| F | F | F | T |

最后一列全为 T，故它是重言式。

!!! abstract "定理 4.1（真值表判定法）"
    设前提 $A_1,\dots,A_n$ 与结论 $C$ 共含 $m$ 个句字母。论证 $A_1,\dots,A_n\therefore C$ 有效，当且仅当其完备真值表的 $2^m$ 行中没有一行使所有前提真而结论假。

??? note "证明"
    **要证**：真值表没有“前提真、结论假”的行，当且仅当论证有效。
    **已知**：完备表对 $m$ 个句字母枚举全部 $2^m$ 个真值指派，每行恰对应一个指派。
    
    **第一步**：由定义 2.1 与 2.2，每行唯一确定每个前提与结论的真值，故表中有“前提全真而结论假”的行当且仅当存在反例。**第二步**：没有这样的行即不存在反例，这正是有效性的定义。
    
    **结论**：真值表的行与指派一一对应，故判定条件与有效性定义等价。$\square$

判定时先符号化、找出全部句字母，列出完备真值表，检查是否存在“前提真、结论假”的行：存在则是反例、论证无效，否则论证有效。这里有一个不对称：**证明无效只需一个反例，证明有效必须覆盖全部指派**。

例如前提 $\neg A\to(B\lor A)$ 与 $\neg A$、结论 $B$ 的论证有效：$\neg A$ 真时 $A$ 假，另一前提要真必须 $B$ 真；而 $A\to B,B\therefore A$ 取 $A$ 假、$B$ 真即为反例。句字母一多，完备真值表就有 $2^n$ 行（$n$ 为句字母数），穷举判定因此有实际限制。

## 5. 功能完备性

除了穷举判定的规模，还有一个表达力问题：能否只用少数联结词写出与任意真值表一致的句子？

!!! abstract "定义 5.1（功能完备）"
    一组联结词**功能完备**（functionally complete），当且仅当对任意 $n\ge1$ 元真值函数（任意 $2^n$ 行的真值表），都存在只含这些联结词与句字母的句子，其真值表与该函数一致。

!!! abstract "定理 5.1（功能完备性定理）"
    TFL 的五个联结词功能完备；更强地，$\{\neg,\land,\lor\}$ 已功能完备。

??? note "证明"
    **要证**：任给 $n\ge 1$ 元真值函数 $f$，都能用只含 $\neg,\land,\lor$ 的句子表达。
    **已知**：$f$ 的真值表有 $2^n$ 行。
    
    **第一步**：若 $f$ 在所有行取假，取 $D=A\land\neg A$（$A$ 为任一句字母），它在一切指派下假，与 $f$ 一致。**第二步**：否则，对每一使 $f$ 取真的行 $r$ 构造**合取子句** $D_r$：行中句字母 $X$ 取 T 写 $X$，取 F 写 $\neg X$，用 $\land$ 连接；$D_r$ 恰在 $r$ 下真。**第三步**：把所有 $D_r$ 用 $\lor$ 连接得 $D$。使 $f$ 取真的指派使相应 $D_r$ 真，故 $D$ 真；使 $f$ 取假的指派与每个使 $f$ 取真的行至少在一个句字母上不同，故所有 $D_r$ 假，$D$ 假。
    
    **结论**：$D$ 的真值表恰为 $f$，故 $\{\neg,\land,\lor\}$ 功能完备，五个联结词也功能完备。$\square$

这说明任何真值函数都能用 $\neg,\land,\lor$ 从真值表逐行构造。

!!! abstract "定理 5.2（$\{\neg,\land\}$ 的功能完备性）"
    仅用 $\neg$ 与 $\land$ 就能表达一切真值函数。

??? note "证明"
    **要证**：由定理 5.1，只需证每个 $\{\neg,\land,\lor\}$ 句子都有等价的 $\{\neg,\land\}$ 句子。
    **已知**：由定义 2.2 的真值表可验证 $(A\lor B)\equiv\neg(\neg A\land\neg B)$。
    
    对句子 $D$ 的构造作归纳，设归纳假设对子句 $E,F$ 分别给出 $E'\equiv E$、$F'\equiv F$：若 $D$ 是句字母，取 $D'=D$；若 $D=\neg E$，取 $D'=\neg E'$；若 $D=(E\land F)$，取 $D'=(E'\land F')$；若 $D=(E\lor F)$，取 $D'=\neg(\neg E'\land\neg F')$。各情形都有 $D'\equiv D$。
    
    **结论**：每个 $\{\neg,\land,\lor\}$ 句子都能改写成 $\{\neg,\land\}$ 句子，故 $\{\neg,\land\}$ 功能完备。$\square$

单个联结词也已足够：**Sheffer 竖**（Sheffer stroke，NAND）$A\uparrow B$ 读作“并非二者皆真”，由 $\neg A\equiv A\uparrow A$、$A\land B\equiv(A\uparrow B)\uparrow(A\uparrow B)$ 及定理 5.2 知 $\{\uparrow\}$ 功能完备；**Peirce 箭头**（Peirce arrow，NOR）$A\downarrow B$ 同理。

## 例题

!!! example "例 1（unless 的两种符号化）"
    用符号化键 $A$：你穿外套；$B$：你会感冒，符号化“除非你穿外套，否则你会感冒”，并用真值表验证两种译法等价。

??? note "解答"
    **符号化**：译法一为 $\neg A\to B$，译法二为 $A\lor B$。
    **判定**：句字母为 $A,B$，列四行真值表：
    
    | $A$ | $B$ | $\neg A$ | $\neg A\to B$ | $A\lor B$ | $(\neg A\to B)\leftrightarrow(A\lor B)$ |
    | :--: | :--: | :--: | :--: | :--: | :--: |
    | T | T | F | T | T | T |
    | T | F | F | T | T | T |
    | F | T | T | T | T | T |
    | F | F | T | F | F | T |
    
    最后一列全为 T，故 $\neg A\to B\equiv A\lor B$，两种译法等价。

!!! example "例 2（用真值表判定论证）"
    用符号化键 $A$：下雨；$B$：地湿，判定论证“如果下雨，地湿；地不湿，所以没下雨”是否有效；若把结论换成“下雨”，论证是否仍有效？

??? note "解答"
    **符号化**：原论证为 $A\to B,\neg B\therefore\neg A$；把结论换成“下雨”后为 $A\to B,\neg B\therefore A$。
    **判定**：句字母为 $A,B$，列四行真值表：
    
    | $A$ | $B$ | $A\to B$ | $\neg B$ | $\neg A$ |
    | :--: | :--: | :--: | :--: | :--: |
    | T | T | T | F | F |
    | T | F | F | T | F |
    | F | T | T | F | T |
    | F | F | T | T | T |
    
    两前提同时为真的行只有 $A,B$ 都假一行，该行 $\neg A$ 真，故原论证有效。若结论换成 $A$，该行前提真而 $A$ 假，故新论证无效，反例为 $A,B$ 都假（没下雨且地不湿）。

## 习题

1. 用真值表判定论证 $A\leftrightarrow B,\neg A\therefore\neg B$ 是否有效。
2. 证明 $\{\neg,\to\}$ 功能完备（提示：用命题 3.1、双重否定与 $\neg(A\to\neg B)\equiv A\land B$）。

??? note "习题答案"
    **1.** 句字母为 $A,B$，列四行真值表：
    
    | $A$ | $B$ | $A\leftrightarrow B$ | $\neg A$ | $\neg B$ |
    | :--: | :--: | :--: | :--: | :--: |
    | T | T | T | F | F |
    | T | F | F | F | T |
    | F | T | F | T | F |
    | F | F | T | T | T |
    
    两前提同时为真的行只有 $A,B$ 都假一行，该行结论 $\neg B$ 真，故论证有效。
    
    **2.** 由定理 5.1，任一真值函数都由只含 $\neg,\land,\lor$ 的句子表达。由命题 3.1 与双重否定 $A\equiv\neg\neg A$，$A\lor B\equiv\neg A\to B$；由定义 2.2 的真值表，$A\land B\equiv\neg(A\to\neg B)$。对句子构造作归纳，逐层消去 $\lor,\land$，即得只含 $\neg,\to$ 的等价句子，故 $\{\neg,\to\}$ 功能完备。

## 相关页面

- 后续：[一阶逻辑与自然演绎](fol.md)
- 同区：[形式逻辑](index.md)
- 对照：[命题演算](../logic/propositional.md)、[谓词演算](../logic/predicate.md)
- 基础：[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)
