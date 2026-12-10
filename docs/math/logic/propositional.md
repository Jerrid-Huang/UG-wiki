# 命题演算

命题演算是数理逻辑的第一个形式系统：它把“由已知命题推出新命题”这件事抽成符号串的重写，只关心联结词的组合方式，不关心命题内部的主语与谓语。本页从真值表出发，建立公理系统 $\mathrm{L}$，证明演绎定理与反证律，再用赋值给出语义，最后证明 $\mathrm{L}$ 的可靠性与完全性——即“可证”与“重言”是同一件事。

!!! tip "前置与后续"
    前置：[预备知识：集合、Peano 公理与可数集](preliminaries.md)（归纳定义与选择公理）。后续：[谓词演算](predicate.md)（把命题拆成项与谓词）、[形式算术与递归函数](formal-arithmetic.md)、[不完备性定理](incompleteness.md)；计算视角见 [NP 完全性](../../misc/np.md)（SAT 问题）。

## 1. 命题联结词与真值表

### 1.1 五个联结词

!!! abstract "定义 1.1（命题联结词与真值表）"
    设命题变元取真值 $0$（假）或 $1$（真）。五个基本**联结词**（connective）由下表唯一确定真值：

    | $A$ | $B$ | $\neg A$ | $A\land B$ | $A\lor B$ | $A\to B$ | $A\leftrightarrow B$ |
    | :-: | :-: | :------: | :--------: | :-------: | :------: | :-----------------: |
    | 1 | 1 | 0 | 1 | 1 | 1 | 1 |
    | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
    | 0 | 1 | 1 | 0 | 1 | 1 | 0 |
    | 0 | 0 | 1 | 0 | 0 | 1 | 1 |
    
    其中 $\neg$ 称为**否定**（negation），$\land$ 为**合取**（conjunction），$\lor$ 为**析取**（disjunction），$\to$ 为**蕴涵**（implication），$\leftrightarrow$ 为**等值**（equivalence）。$A\to B$ 中 $A$ 称为**前件**，$B$ 称为**后件**。

蕴涵的真值表是五个联结词里最需要解释的一个：它规定 $A\to B$ 只在“前件真而后件假”时为假，其余情形一律为真。这种**实质蕴涵**（material implication）不等于日常语言的“因果推出”——“若 $2+2=5$，则雪是黑的”为真，因为前件永假。逻辑关心的是“从 $A$ 能否必然得到 $B$”，只要不存在 $A$ 真而 $B$ 假的情形，蕴涵就算成立。

### 1.2 真值函数

给定 $n$ 个变元的真值，联结词组合出的公式的真值就唯一确定，因此每个公式都定义一个**真值函数**（truth function）$f:\{0,1\}^n\to\{0,1\}$。$n$ 元真值函数共有 $2^{2^n}$ 个：一元有 $4$ 个，二元有 $16$ 个。五个联结词远不足以穷尽它们，但通过复合可以造出全部（§6 的运算完全组）。

若公式 $A$ 在一切赋值下都取真值 $1$，称 $A$ 为**重言式**（tautology）或**有效式**。判定重言式最朴素的办法是列真值表：$n$ 个变元共 $2^n$ 行。

## 2. 公式集与公理系统 L

### 2.1 公式的归纳定义

!!! abstract "定义 2.1（公式集 $\mathrm{Form}(\mathrm{L})$）"
    设 $\mathcal{P}=\{p_0,p_1,p_2,\dots\}$ 是**命题变元**（propositional variable）之集。公式集是满足下列条件的最小集合：
    
    1. 每个命题变元是公式；
    2. 若 $A$ 是公式，则 $\neg A$ 是公式；
    3. 若 $A,B$ 是公式，则 $(A\to B)$ 是公式；
    4. 只有有限次使用 (1)–(3) 得到的符号串才是公式。
    
    为书写方便引入缩写：$A\lor B:=\neg A\to B$，$A\land B:=\neg(A\to\neg B)$，$A\leftrightarrow B:=(A\to B)\land(B\to A)$，并约定 $\neg$ 结合最紧、$\to$ 右结合，最外层括号可省。

第 4 条是**极小性条件**，它保证可以对公式作**结构归纳**：要证一切公式都有性质 $P$，只需证命题变元有 $P$，并证“$A$ 有 $P$ 且 $B$ 有 $P$”能推出 $\neg A$ 与 $(A\to B)$ 有 $P$。与此配套的是**唯一读法**：每个公式只有一种方式由 (1)–(3) 生成，所以“$A$ 的最后一个联结词”“$A$ 的子公式”都是有定义的。本课程把 $\lor,\land,\leftrightarrow$ 当作缩写处理，正是为了让唯一读法只涉及 $\neg$ 与 $\to$ 两个构造。

### 2.2 公理与推理规则

!!! abstract "定义 2.2（命题演算 $\mathrm{L}$）"
    $\mathrm{L}$ 的**公理模式**（axiom schema）为，对任意公式 $A,B,C$：
    
    - (A1) $A\to(B\to A)$；
    - (A2) $\bigl(A\to(B\to C)\bigr)\to\bigl((A\to B)\to(A\to C)\bigr)$；
    - (A3) $(\neg B\to\neg A)\to(A\to B)$。
    
    唯一的**推理规则**是分离规则（modus ponens，MP）：由 $A$ 与 $A\to B$ 得 $B$。
    
    设 $\Gamma$ 是公式集。若存在公式序列 $A_1,\dots,A_n$，其中每个 $A_i$ 或是公理、或属于 $\Gamma$、或由前面两项经 MP 得到，且 $A_n=A$，则称 $A$ 是 $\Gamma$ 的**语法推论**，记作 $\Gamma\vdash A$，该序列称为 $A$ 从 $\Gamma$ 的一个**证明**（proof）。$\varnothing\vdash A$ 简记 $\vdash A$，此时称 $A$ 为**定理**（theorem）。

注意公理是**模式**而不是有限条公式：每个模式都代表无穷多条公理，具体取哪一条由代入的公式决定。这与“公理越多越强”的直觉无关——$\mathrm{L}$ 的三条模式已经足够推出全部重言式（定理 5.2）。

!!! example "例 2.1（$\vdash A\to A$）"
    证明 $\mathrm{L}$ 中 $A\to A$ 是定理，即恒等律成立。

??? note "解答"
    取 (A2) 的实例 $X:=A$、$Y:=(A\to A)$、$Z:=A$：

    $$\bigl(A\to((A\to A)\to A)\bigr)\to\bigl((A\to(A\to A))\to(A\to A)\bigr),$$

    再取 (A1) 的两个实例 $A\to((A\to A)\to A)$ 与 $A\to(A\to A)$，把它们与上面这条 (A2) 实例按 MP 拼起来，即得证明序列：

    1. $\bigl(A\to((A\to A)\to A)\bigr)\to\bigl((A\to(A\to A))\to(A\to A)\bigr)$，取自 (A2)；
    2. $A\to((A\to A)\to A)$，取自 (A1)；
    3. $(A\to(A\to A))\to(A\to A)$，由 1、2 经 MP 得到；
    4. $A\to(A\to A)$，取自 (A1)；
    5. $A\to A$，由 3、4 经 MP 得到。

    故 $\vdash A\to A$。$\square$

## 3. 演绎定理与反证律

### 3.1 演绎定理

直接写证明序列非常笨拙。**演绎定理**（deduction theorem）把“假设 $A$ 推出 $B$”换成“证明 $A\to B$”，从此可以像数学证明一样临时引入假设。

!!! abstract "定理 3.1（演绎定理）"
    对任意公式集 $\Gamma$ 与公式 $A,B$：若 $\Gamma\cup\{A\}\vdash B$，则 $\Gamma\vdash A\to B$。

??? note "证明"
    **要证**：对每个 $i=1,\dots,n$ 都有 $\Gamma\vdash A\to B_i$；取 $i=n$ 即得 $\Gamma\vdash A\to B$。
    
    **已知**：公理模式 (A1)(A2) 与规则 MP（定义 2.2）；例 2.1 的 $\vdash A\to A$；设 $B_1,\dots,B_n=B$ 是从 $\Gamma\cup\{A\}$ 推出 $B$ 的一个证明序列。
    
    **第一步（把目标定成对下标 $i$ 的强归纳）**：要证的是“把 $A$ 塞进每个 $B_i$ 的后件”这件事对序列的每个位置都成立，即对每个 $i$ 有 $\Gamma\vdash A\to B_i$。处理 $B_i$ 时只会引用 $j<i$ 的项，所以归纳假设要取强形式“对一切 $j<i$ 都有 $\Gamma\vdash A\to B_j$”；若只假设前一项，MP 步里的 $B_j,B_k$ 未必是紧邻的前一项，递推就断了。
    
    **第二步（$B_i$ 是公理或属于 $\Gamma$）**：此时 $\Gamma\vdash B_i$。取 (A1) 的实例 $B_i\to(A\to B_i)$，与 $\Gamma\vdash B_i$ 经 MP 得 $\Gamma\vdash A\to B_i$。这一步的道理是：$B_i$ 若不依赖假设 $A$，就可以用 (A1) 把 $A$ 塞进后件。
    
    **第三步（$B_i=A$）**：此时要证的正是 $\Gamma\vdash A\to A$，即例 2.1 的结论；$\vdash A\to A$ 不依赖 $\Gamma$，故它在 $\Gamma$ 下也成立。
    
    **第四步（$B_i$ 由 MP 得到）**：设 $B_i$ 由 $B_j$ 与 $B_k=(B_j\to B_i)$ 经 MP 得到，$j,k<i$。强归纳假设给出 $\Gamma\vdash A\to B_j$ 与 $\Gamma\vdash A\to(B_j\to B_i)$。这两项不能直接作 MP：前者的后件是 $B_j$，不是 $B_j\to B_i$。必须插入 (A2) 的实例

    $$\bigl(A\to(B_j\to B_i)\bigr)\to\bigl((A\to B_j)\to(A\to B_i)\bigr),$$

    先与 $\Gamma\vdash A\to(B_j\to B_i)$ 作 MP 得 $\Gamma\vdash(A\to B_j)\to(A\to B_i)$，再与 $\Gamma\vdash A\to B_j$ 作 MP 得 $\Gamma\vdash A\to B_i$。这是 (A2) 在整段证明中唯一被用到的地方；把 (A2) 换成更弱的模式，这一步就闭合不了（对比习题 2）。
    
    **第五步（收尾）**：归纳完成，故对每个 $i$ 都有 $\Gamma\vdash A\to B_i$，特别地 $i=n$ 时 $\Gamma\vdash A\to B_n$，即 $\Gamma\vdash A\to B$。
    
    **结论**：若 $\Gamma\cup\{A\}\vdash B$，则 $\Gamma\vdash A\to B$。$\square$

演绎定理的一个常用副产品是**三段论**（传递律），也就是下面的定理；它把演绎定理的用法演示得最清楚：只需把“假设”逐层剥掉。

!!! abstract "定理 3.3（三段论）"
    对任意公式 $A,B,C$，$\vdash(A\to B)\to\bigl((B\to C)\to(A\to C)\bigr)$。

??? note "证明（三段论）"
    **要证**：$\vdash(A\to B)\to\bigl((B\to C)\to(A\to C)\bigr)$。
    
    **已知**：演绎定理（定理 3.1）；规则 MP（定义 2.2）。
    
    **第一步（把目标换成三次演绎定理）**：演绎定理的方向是“由 $\Gamma\cup\{X\}\vdash Y$ 得 $\Gamma\vdash X\to Y$”。若能证 $\{A\to B,\ B\to C,\ A\}\vdash C$，则依次脱去 $A$、$B\to C$、$A\to B$：先得 $\{A\to B,\ B\to C\}\vdash A\to C$，再得 $\{A\to B\}\vdash(B\to C)\to(A\to C)$，最后得 $\vdash(A\to B)\to\bigl((B\to C)\to(A\to C)\bigr)$。所以只需证 $C$ 从这组假设的语法推论——这正是“演绎定理可以反向使用”的意思。
    
    **第二步（写出这五行的证明序列）**：在 $\Gamma=\{A\to B,\ B\to C,\ A\}$ 下依次写：

    1. $A$，属于 $\Gamma$；
    2. $A\to B$，属于 $\Gamma$；
    3. $B$，由 1、2 经 MP 得到；
    4. $B\to C$，属于 $\Gamma$；
    5. $C$，由 3、4 经 MP 得到。

    序列中每一项或是公理、或属于 $\Gamma$、或由前两项经 MP 得到，故它是 $C$ 从 $\Gamma$ 的一个证明。
    
    **结论**：$\Gamma\vdash C$，再按第一步三次使用演绎定理，得 $\vdash(A\to B)\to\bigl((B\to C)\to(A\to C)\bigr)$。$\square$

### 3.2 反证律与归谬律

!!! abstract "定理 3.2（反证律与归谬律）"
    **反证律**：若 $\Gamma\cup\{\neg A\}\vdash B$ 且 $\Gamma\cup\{\neg A\}\vdash\neg B$，则 $\Gamma\vdash A$。
    
    **归谬律**：若 $\Gamma\cup\{A\}\vdash B$ 且 $\Gamma\cup\{A\}\vdash\neg B$，则 $\Gamma\vdash\neg A$。
    
    等价地（用演绎定理）：$\vdash(\neg A\to B)\to\bigl((\neg A\to\neg B)\to A\bigr)$ 与 $\vdash(A\to B)\to\bigl((A\to\neg B)\to\neg A\bigr)$。

??? note "证明"
    **要证**：反证律——若 $\Gamma\cup\{\neg A\}\vdash B$ 且 $\Gamma\cup\{\neg A\}\vdash\neg B$，则 $\Gamma\vdash A$；归谬律——若 $\Gamma\cup\{A\}\vdash B$ 且 $\Gamma\cup\{A\}\vdash\neg B$，则 $\Gamma\vdash\neg A$。
    
    **已知**：可靠性（定理 5.1，本页后文的证明）：$\Gamma\vdash D$ 推出 $\Gamma\models D$；完全性（定理 5.2）：$\Gamma\models D$ 推出 $\Gamma\vdash D$；赋值规则（定理 4.1），特别是 $v(\neg C)=1-v(C)$；演绎定理（定理 3.1），结论里脱假设要用。
    
    **第一步（说清证明路线）**：这里走**语义**路线：由可靠性把两个语法推论翻成赋值上的断言，在赋值层面导出矛盾，得出 $\Gamma\models A$，再用完全性换回 $\Gamma\vdash A$。要留意这条链与定理 5.2 的证明互相引用（后者的第一步用了反证律）；纯语法证明要用双重否定律，见教材 1.2.4。
    
    **第二步（在赋值层面导出矛盾）**：设 $\Gamma\cup\{\neg A\}\vdash B$ 且 $\Gamma\cup\{\neg A\}\vdash\neg B$，取任一使 $\Gamma$ 中公式全真的赋值 $v$。由可靠性（取 $\Gamma_0=\Gamma\cup\{\neg A\}$），只要 $v$ 使 $\Gamma_0$ 全真，就有 $v(B)=1$ 且 $v(\neg B)=1$。而 $v(\neg B)=1$ 即 $v(B)=0$，与 $v(B)=1$ 冲突；故不存在使 $\Gamma$ 全真且 $v(\neg A)=1$ 的赋值 $v$。
    
    **第三步（得到 $\Gamma\models A$）**：第二步说明每个使 $\Gamma$ 全真的 $v$ 都满足 $v(\neg A)=0$；由 $v(\neg A)=1-v(A)$ 得 $v(A)=1$。按定义 4.1，这正是 $\Gamma\models A$。
    
    **第四步（用完全性回到语法）**：由完全性（定理 5.2），$\Gamma\models A$ 给出 $\Gamma\vdash A$，这就是反证律。
    
    **第五步（归谬律）**：设 $\Gamma\cup\{A\}\vdash B$ 与 $\Gamma\cup\{A\}\vdash\neg B$。任取使 $\Gamma$ 全真的 $v$：若 $v(A)=1$，由可靠性既有 $v(B)=1$ 又有 $v(B)=0$，不可能，故 $v(A)=0$，即 $v(\neg A)=1$。于是 $\Gamma\models\neg A$，由完全性得 $\Gamma\vdash\neg A$。
    
    **结论**：反证律与归谬律都成立。把它们取 $\Gamma=\varnothing$，用演绎定理脱去假设，就得到陈述中的两个等价形式 $\vdash(\neg A\to B)\to\bigl((\neg A\to\neg B)\to A\bigr)$ 与 $\vdash(A\to B)\to\bigl((A\to\neg B)\to\neg A\bigr)$。$\square$

有了反证律，$\mathrm{L}$ 中的证明就与通常的数学证明完全一致：想证 $A$，就假设 $\neg A$ 并推出两个互相矛盾的结论。第 4 章的不完备性定理会把这条规则用在“$A$ 与 $\neg A$ 都不可证”的讨论上。

## 4. 赋值与语义推论

!!! abstract "定义 4.1（赋值、重言式与语义推论）"
    **赋值**（valuation）是映射 $v:\mathcal{P}\to\{0,1\}$。由唯一读法，$v$ 可唯一扩张为公式上的映射 $\bar v:\mathrm{Form}(\mathrm{L})\to\{0,1\}$（两条递归等式见定理 4.1）；以下把 $\bar v$ 也写作 $v$。
    
    若对一切赋值 $v$ 都有 $v(A)=1$，称 $A$ 为**重言式**，记作 $\models A$。若对一切使 $\Gamma$ 中公式全真的赋值 $v$ 都有 $v(A)=1$，称 $A$ 是 $\Gamma$ 的**语义推论**（semantic consequence），记作 $\Gamma\models A$。

!!! abstract "定理 4.1（赋值的唯一扩张）"
    每个赋值 $v:\mathcal{P}\to\{0,1\}$ 都有唯一的扩张 $\bar v:\mathrm{Form}(\mathrm{L})\to\{0,1\}$，满足 $\bar v(p)=v(p)$、$\bar v(\neg A)=1-\bar v(A)$ 与 $\bar v(A\to B)=\max\{1-\bar v(A),\ \bar v(B)\}$。

??? note "证明（赋值的唯一扩张）"
    **要证**：满足 $\bar v(p)=v(p)$、$\bar v(\neg A)=1-\bar v(A)$ 与 $\bar v(A\to B)=\max\{1-\bar v(A),\bar v(B)\}$ 的映射 $\bar v:\mathrm{Form}(\mathrm{L})\to\{0,1\}$ 存在且唯一。
    
    **已知**：公式集的归纳定义与唯一读法（定义 2.1）；对公式作结构归纳（§2.1）；赋值 $v:\mathcal{P}\to\{0,1\}$ 是已给的映射（定义 4.1）。
    
    **第一步（存在性：按公式的生成逐层定值）**：对公式作结构归纳，同时定出 $\bar v$ 在每一层上的值。命题变元处取 $\bar v(p)=v(p)$。若 $\bar v$ 在 $A$ 上已定，令 $\bar v(\neg A)=1-\bar v(A)$；若 $\bar v$ 在 $A,B$ 上已定，令 $\bar v(A\to B)=\max\{1-\bar v(A),\bar v(B)\}$。这三条对每个公式给出恰好一个值，理由正是唯一读法（定义 2.1）：每个公式只有一种方式由变元经 $\neg$ 与 $\to$ 生成，不会出现“同一条公式按两种读法得到两个值”。
    
    **第二步（唯一性：两个解在一切公式上相同）**：设 $\bar v_1,\bar v_2$ 都满足两条递归等式，且在命题变元上与 $v$ 一致。对公式作结构归纳：变元处 $\bar v_1(p)=v(p)=\bar v_2(p)$；若在 $A$ 上相等，则 $\bar v_1(\neg A)=1-\bar v_1(A)=1-\bar v_2(A)=\bar v_2(\neg A)$；若在 $A,B$ 上相等，则 $\max\{1-\bar v_1(A),\bar v_1(B)\}=\max\{1-\bar v_2(A),\bar v_2(B)\}$，即 $\bar v_1(A\to B)=\bar v_2(A\to B)$。故两者在一切公式上相同。
    
    **结论**：存在性由第一步的逐层定值给出，唯一性由第二步的结构归纳给出，故 $\bar v$ 存在且唯一。$\square$

!!! example "例 4.1（Peirce 律）"
    证明 $\bigl((A\to B)\to A\bigr)\to A$ 是重言式。

??? note "解答"
    用反证法。设某赋值 $v$ 使该公式为假，则 $v\bigl((A\to B)\to A\bigr)=1$ 且 $v(A)=0$。
    
    由 $v(A)=0$ 立得 $(A\to B)$ 为真。于是 $(A\to B)\to A$ 的前件真而后件假，按蕴涵的真值表它应为假，即 $v\bigl((A\to B)\to A\bigr)=0$，与假设矛盾。
    
    故不存在使其为假的赋值，该公式是重言式。$\square$

## 5. 可靠性与完全性

语法与语义是两条独立的道路：$\vdash$ 只看符号如何重写，$\models$ 只看真值如何分布。**可靠性**说语法不会越界，**完全性**说语法不会遗漏。

!!! abstract "定理 5.1（可靠性定理）"
    若 $\Gamma\vdash A$，则 $\Gamma\models A$。特别地，每个定理都是重言式。

??? note "证明"
    **要证**：若 $\Gamma\vdash A$，则对每个使 $\Gamma$ 中公式全真的赋值 $v$ 都有 $v(A)=1$；特别地每个定理都是重言式。
    
    **已知**：公理模式 (A1)(A2)(A3) 与规则 MP（定义 2.2）；赋值规则 $v(\neg C)=1-v(C)$ 与 $v(C\to D)=\max\{1-v(C),v(D)\}$（定理 4.1），即 $v(C\to D)=1$ 当且仅当 $v(C)=0$ 或 $v(D)=1$。
    
    **第一步（把目标化成对序列长度的归纳，并固定 $v$）**：设 $B_1,\dots,B_n=A$ 是 $A$ 从 $\Gamma$ 的一个证明，任取使 $\Gamma$ 全真的赋值 $v$，以下把它固定，证明“序列中每一项在这个 $v$ 下都为真”。对 $i$ 作强归纳，只需处理 $B_i$ 是公理、属于 $\Gamma$、由前两项经 MP 得到这三种情形（定义 2.2）。
    
    **第二步（三条公理的每个实例在任一赋值下都真）**：

    - (A1) $A\to(B\to A)$：若 $v(A)=1$，则 $v(B\to A)=1$，整个蕴涵为 $1$；若 $v(A)=0$，则前件假，蕴涵也为 $1$。两种情形都真。
    - (A2) $\bigl(A\to(B\to C)\bigr)\to\bigl((A\to B)\to(A\to C)\bigr)$：设前件 $v\bigl(A\to(B\to C)\bigr)=1$，要证后件为 $1$，即证“$v(A\to B)=1$ 时 $v(A\to C)=1$”。设有 $v(A\to B)=1$：若 $v(A)=0$，则 $v(A\to C)=1$ 自动成立；若 $v(A)=1$，则由 $v(A\to B)=1$ 得 $v(B)=1$，再由前件与 $v(A)=1$ 得 $v(B\to C)=1$，于是 $v(C)=1$，即 $v(A\to C)=1$。
    - (A3) $(\neg B\to\neg A)\to(A\to B)$：$v(\neg B\to\neg A)=1$ 当且仅当 $v(\neg B)=0$ 或 $v(\neg A)=1$，即当且仅当 $v(B)=1$ 或 $v(A)=0$，也就是 $v(A\to B)=1$。前件与后件在**任一**赋值下真值相同，故蕴涵的每个实例恒真。

    **第三步（$\Gamma$ 中的项与 MP 步）**：若 $B_i\in\Gamma$，由 $v$ 使 $\Gamma$ 全真得 $v(B_i)=1$。若 $B_i$ 由 $B_j$ 与 $B_k=(B_j\to B_i)$ 经 MP 得到，$j,k<i$，则强归纳假设给出 $v(B_j)=1$ 与 $v(B_j\to B_i)=1$，再由蕴涵的真值规则得 $v(B_i)=1$——这就是“MP 保真”。
    
    **第四步（收尾）**：由第一至第三步，序列的每一项在这个 $v$ 下都为 $1$，特别地末项 $A$ 如此；因 $v$ 是任取的，故 $\Gamma\models A$。当 $\Gamma=\varnothing$ 时没有假设需要满足，于是每个定理在任一赋值下都为真，即都是重言式。
    
    **结论**：若 $\Gamma\vdash A$，则 $\Gamma\models A$；特别地每个定理都是重言式。$\square$

!!! abstract "定理 5.2（完全性定理）"
    若 $\Gamma\models A$，则 $\Gamma\vdash A$。等价地：每个重言式都是 $\mathrm{L}$ 的定理。

??? note "证明"
    **要证**：$\Gamma\models A$ 蕴含 $\Gamma\vdash A$；等价地（取逆否）证：若 $\Gamma\nvdash A$，则存在赋值 $v$ 使 $\Gamma$ 全真而 $v(A)=0$。
    
    **已知**：反证律（定理 3.2，本页的语义证明）；公理模式 (A1)(A3) 与规则 MP（定义 2.2，第三步的 (ii) 要用）；公式集与命题变元集可数（[预备知识](preliminaries.md) §3）；公式上的结构归纳（§2.1）；赋值规则（定理 4.1）。
    
    **第一步（把 $\neg A$ 挂进假设集，得到相容集）**：称 $\Gamma$ **相容**（consistent），若不存在 $B$ 使 $\Gamma\vdash B$ 且 $\Gamma\vdash\neg B$。若 $\Gamma\cup\{\neg A\}$ 不相容，则有 $B$ 使 $\Gamma\cup\{\neg A\}\vdash B$ 且 $\Gamma\cup\{\neg A\}\vdash\neg B$，由反证律得 $\Gamma\vdash A$，与 $\Gamma\nvdash A$ 矛盾。故 $\Gamma\cup\{\neg A\}$ 相容。这一步把“$A$ 不可证”翻译成“$\neg A$ 可以安全地加进假设集”——后面要造的赋值就是这组假设的模型。
    
    **第二步（Lindenbaum：扩充为极大相容集）**：要造 $\Delta\supseteq\Gamma\cup\{\neg A\}$，它相容，且对任何公式 $D$，$D\in\Delta$ 与 $\neg D\in\Delta$ 恰有一个成立。做法是把全体公式排成 $D_0,D_1,\dots$（公式集可数，见 [预备知识](preliminaries.md) §3），令 $\Delta_0=\Gamma\cup\{\neg A\}$，在 $\Delta_n\cup\{D_n\}$ 相容时取 $\Delta_{n+1}=\Delta_n\cup\{D_n\}$，否则取 $\Delta_{n+1}=\Delta_n\cup\{\neg D_n\}$，最后令 $\Delta=\bigcup_n\Delta_n$。

    先看“否则”那一支为什么合法：若 $\Delta_n\cup\{\neg D_n\}$ 不相容，则由反证律得 $\Delta_n\vdash D_n$，而把一个已可推出的公式加入相容集不会破坏相容性，故 $\Delta_n\cup\{D_n\}$ 相容——与“否则”的前提矛盾，所以 $\Delta_n\cup\{\neg D_n\}$ 确实相容。再看 $\Delta$：一个证明只用有限多条假设，它们都落在某个有限的 $\Delta_N$ 里，所以矛盾会先在某个 $\Delta_N$ 中冒出，而每个 $\Delta_n$ 都相容，故 $\Delta$ 相容；极大性由构造直接给出，因为 $D=D_n$ 在第 $n+1$ 步已被决定。
    
    **第三步（用 $\Delta$ 造赋值）**：令 $v(p_i)=1$ 当且仅当 $p_i\in\Delta$。断言对一切公式 $D$ 有 $v(D)=1$ 当且仅当 $D\in\Delta$，对 $D$ 的结构归纳。变元处由 $v$ 的定义成立。否定情形用极大性：$v(\neg D)=1$ 当且仅当 $v(D)=0$，当且仅当 $D\notin\Delta$（归纳假设），当且仅当 $\neg D\in\Delta$（极大性）。蕴涵情形要极大相容集的两条性质：

    - (i) **MP 封闭**：$D\in\Delta$ 且 $D\to E\in\Delta$ 蕴含 $E\in\Delta$。否则 $\neg E\in\Delta$，由 $D$ 与 $D\to E$ 经 MP 得 $E$，与 $\Delta$ 的相容性冲突。
    - (ii) **缺前件就补后件**：$D\notin\Delta$ 时 $\neg D\in\Delta$，此时取 (A1) 的实例 $\neg D\to(\neg E\to\neg D)$ 与 $\neg D$ 经 MP 得 $\neg E\to\neg D$，再取 (A3) 的实例 $(\neg E\to\neg D)\to(D\to E)$ 经 MP 得 $D\to E\in\Delta$。

    有了 (i)(ii)，蕴涵情形就齐了。**右到左**：若 $D\to E\in\Delta$，则 $D\in\Delta$ 时由 (i) 得 $E\in\Delta$，由归纳假设 $v(E)=1$；$D\notin\Delta$ 时 $v(D)=0$。两种情形都有 $v(D\to E)=1$。**左到右**：若 $v(D\to E)=1$，则 $v(D)=0$ 或 $v(E)=1$；前者给出 $D\notin\Delta$，由 (ii) 得 $D\to E\in\Delta$；后者给出 $E\in\Delta$，再由 (A1) 的实例 $E\to(D\to E)$ 与 (i) 得 $D\to E\in\Delta$。于是 $v(D\to E)=1$ 当且仅当 $D\to E\in\Delta$。
    
    **第四步（读出反例，收尾）**：由第三步，$v$ 使 $\Delta$ 中每个公式为真；而 $\Delta\supseteq\Gamma$，故 $v$ 使 $\Gamma$ 全真；又 $\neg A\in\Delta$ 给出 $v(\neg A)=1$，即 $v(A)=0$。故 $\Gamma\not\models A$。
    
    **结论**：若 $\Gamma\nvdash A$ 则 $\Gamma\not\models A$，取逆否即得 $\Gamma\models A$ 蕴含 $\Gamma\vdash A$；等价地，每个重言式都是 $\mathrm{L}$ 的定理。$\square$

可靠性加完全性把语法与语义焊在一起：$\Gamma\vdash A\iff\Gamma\models A$。它有两个立竿见影的用途——判定 $\vdash A$ 只需列真值表（有限步），而寻找证明可以完全交给语义直觉。

## 6. 范式与运算的完全组

两个公式若在一切赋值下真值相同，称**等值**（equivalent），记作 $A\simeq B$。等值关系是公式集上的等价关系，且对代入封闭：若 $A\simeq A'$，把 $A$ 在公式 $C$ 中的出现替换为 $A'$ 所得公式与 $C$ 等值（**替换定理**，对 $C$ 结构归纳即得）。由此，**对偶律**（duality）可写为

$$\neg(A\land B)\simeq\neg A\lor\neg B,\qquad \neg(A\lor B)\simeq\neg A\land\neg B,\qquad \neg(A\to B)\simeq A\land\neg B,$$

它们不过是把 $\land,\lor,\to$ 按缩写展开并化简的结果。

**析取范式**（disjunctive normal form）是形如 $M_1\lor M_2\lor\cdots\lor M_k$ 的公式，其中每个 $M_i$ 是若干命题变元或其否定的合取（称为**极小项**）；**合取范式**（conjunctive normal form）对偶地定义为极大项的合取。

可以证明：每个公式都等值于一个析取范式，也等值于一个合取范式。理由是真值表本身给出了答案——对每个使 $A$ 为真的赋值，写下恰好在该赋值下为真的极小项，把这些极小项析取起来，所得公式只在 $A$ 真的那些赋值下为真。若 $A$ 是矛盾式，则约定其析取范式为 $\neg(p_0\to p_0)$。

若一个联结词集合能复合出所有真值函数，称它为**运算的完全组**（functionally complete set）。$\{\neg,\to\}$ 完全，因为 $\land,\lor,\leftrightarrow$ 都可由它表示；$\{\neg,\land\}$、$\{\neg,\lor\}$ 也完全。单独一个联结词 $\uparrow$（NAND，$A\uparrow B:=\neg(A\land B)$）就完全：

$$\neg A\simeq A\uparrow A,\qquad A\to B\simeq A\uparrow(B\uparrow B).$$

相反，$\{\land,\lor\}$ 不完全——它保持“全 1 赋值下为 1”这一性质，造不出否定；$\{\to\}$ 也不完全，它同样保持“全 1 赋值下为 1”这一性质（因 $1\to1=1$）。

## 例题

!!! example "例 7.1（求析取范式）"
    把 $A\leftrightarrow B$ 化为析取范式，并说明它在什么赋值下为真。

??? note "解答"
    按缩写展开：$A\leftrightarrow B$ 即 $(A\to B)\land(B\to A)$，而 $A\to B\simeq\neg A\lor B$，故

    $$A\leftrightarrow B\simeq(\neg A\lor B)\land(\neg B\lor A)\simeq(\neg A\land\neg B)\lor(A\land B).$$

    右端就是析取范式，两个极小项 $\neg A\land\neg B$ 与 $A\land B$ 分别对应“$A,B$ 同假”与“$A,B$ 同真”两种赋值。这也说明等值的语义就是“真值相同”。$\square$

!!! example "例 7.2（证明的机械化）"
    设 $\Gamma=\{A\to B,\ \neg B\}$。证明 $\Gamma\vdash\neg A$。

??? note "解答"
    用归谬律：在 $\Gamma\cup\{A\}$ 下，由 $A$ 与 $A\to B$ 经 MP 得 $B$，又 $\Gamma$ 给出 $\neg B$，于是得到一对矛盾 $B,\neg B$。
    
    故 $\Gamma\cup\{A\}\vdash B$ 且 $\Gamma\cup\{A\}\vdash\neg B$，由归谬律（定理 3.2）得 $\Gamma\vdash\neg A$。这正是“否定后件”推理（modus tollens）。$\square$

## 习题

1. 判断 $\bigl(A\to(B\to C)\bigr)\to\bigl((A\to B)\to(A\to C)\bigr)$ 是否为重言式，并指出它就是哪条公理。
2. 叙述演绎定理证明中“MP 步骤”的处理方式，并说明为什么这一步必须用到 (A2)；若把 (A2) 换成更弱的模式，演绎定理会失去什么？
3. 把 $\neg(A\land B)\lor C$ 化为合取范式。
4. 证明 $\{\land,\lor\}$ 不是运算的完全组，即不存在只含这两个联结词的公式等值于 $\neg A$。

??? note "习题答案"
    **1.** 是重言式：若前件 $(A\to(B\to C))$ 真而 $(A\to B)$ 真，则由 $A$ 可得 $B$，再由前件可得 $B\to C$，故 $C$ 真。它正是公理模式 (A2)，因此也是定理。
    
    **2.** 设 $B_i$ 由 $B_j$ 与 $B_k=B_j\to B_i$ 经 MP 得到。归纳假设给出 $\Gamma\vdash A\to B_j$ 与 $\Gamma\vdash A\to(B_j\to B_i)$，而这两项本身不能直接 MP（前者的后件是 $B_j$，不是 $B_j\to B_i$）；必须插入 (A2) 的实例

    $$\bigl(A\to(B_j\to B_i)\bigr)\to\bigl((A\to B_j)\to(A\to B_i)\bigr)$$

    才能把它们拼成 $A\to B_i$。若削弱 (A2)，演绎定理的归纳步骤就无法闭合，$\Gamma\cup\{A\}\vdash B$ 将不再蕴含 $\Gamma\vdash A\to B$。
    
    **3.** 先按对偶律展开：$\neg(A\land B)\simeq\neg A\lor\neg B$，故原式等值于 $\neg A\lor\neg B\lor C$。合取范式是若干析取式（极大项）的合取，此处只有一个极大项 $\neg A\lor\neg B\lor C$，故合取范式就是它本身。
    
    **4.** 对公式作结构归纳可证：只含 $\land,\lor$ 的公式在“全 1 赋值”下取值为 $1$，因为 $1\land1=1$、$1\lor1=1$，命题变元在该赋值下也取 $1$。而 $\neg A$ 在全 1 赋值下为 $0$，故不可能等值。

## 相关页面

- 前置：[预备知识：集合、Peano 公理与可数集](preliminaries.md)
- 后续：[谓词演算](predicate.md)、[形式算术与递归函数](formal-arithmetic.md)、[不完备性定理](incompleteness.md)
- 本区目录：[数理逻辑](index.md)
- 计算视角：[NP 完全性](../../misc/np.md)（SAT 与可满足性）、[数字逻辑的布尔代数](../../electronics/digital/number-systems.md)（逻辑代数与对偶原理）
- 附录：[符号表](../../appendix/notation.md)

## 教材出处

教材：*数理逻辑*（214 页扫描版），第 1 章“命题演算”，PDF p.17–68（1.1 命题联结词与真值表、1.2 命题演算的建立、1.3 命题演算的语义、1.4 可靠性与完全性、1.5 其他课题）。
