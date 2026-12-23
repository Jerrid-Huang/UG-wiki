# 命题演算

命题演算是数理逻辑的第一个形式系统：它把“由已知命题推出新命题”抽成符号串的重写，只关心联结词的组合方式，不分析命题内部的主语与谓语。本页建立公理系统 $\mathrm{L}$，证明演绎定理与反证律，再用赋值定义语义，证明 $\mathrm{L}$ 的可靠性与完全性，得到 $\Gamma\vdash A\iff\Gamma\models A$（特别地，定理与重言式一致）。末节用范式与运算的完全组讨论联结词的表达力。

!!! tip "前置与后续"
    前置：[预备知识：集合、Peano 公理与可数集](preliminaries.md)（归纳定义与公式集的可数性）。后续：[谓词演算](predicate.md)（把命题拆成项与量词）、[不完备性定理](incompleteness.md)（反证律与完全性的直接使用）。

本页与[真值函数逻辑](../logic-formal/tfl.md)分工：联结词的真值条件与真值表判定在彼页展开；本页只把这些真值条件用作语义定义，重点在公理系统与元定理。

## 1. 命题语言与公式

!!! abstract "定义 1.1（公式集 $\mathrm{Form}(\mathrm{L})$）"
    设 $\mathcal{P}=\{p_0,p_1,p_2,\dots\}$ 是**命题变元**（propositional variable）之集。公式集 $\mathrm{Form}(\mathrm{L})$ 是满足下列条件的最小集合：

    1. 每个命题变元是公式；
    2. 若 $A$ 是公式，则 $\neg A$ 是公式；
    3. 若 $A,B$ 是公式，则 $(A\to B)$ 是公式；
    4. 只有有限次使用 (1)–(3) 得到的符号串才是公式。

    **否定**（negation）$\neg$ 与**蕴涵**（implication）$\to$ 是初始联结词；在 $A\to B$ 中，$A$ 称为**前件**，$B$ 称为**后件**。约定缩写

    $$A\lor B:=\neg A\to B,\qquad A\land B:=\neg(A\to\neg B),\qquad A\leftrightarrow B:=(A\to B)\land(B\to A),$$

    分别称为**析取**（disjunction）、**合取**（conjunction）与**等值**（equivalence）；约定 $\neg$ 结合最紧、$\to$ 右结合，最外层括号省略。以下 $A,B,C$ 为任意公式，$\Gamma,\Delta$ 为公式集。

第 4 条是**极小性条件**，保证可对公式作**结构归纳**：要证一切公式都有性质 $P$，只需证命题变元有 $P$，并证“$A,B$ 有 $P$”蕴含 $\neg A$ 与 $(A\to B)$ 有 $P$。括号约定使顶层联结词唯一（**唯一读法**），故“最后一个联结词”与“子公式”有定义；$\lor,\land,\leftrightarrow$ 只是缩写。

## 2. 公理系统 $\mathrm{L}$

!!! abstract "定义 2.1（命题演算 $\mathrm{L}$）"
    $\mathrm{L}$ 的**公理模式**（axiom schema）为，对任意公式 $A,B,C$：

    - (A1) $A\to(B\to A)$；
    - (A2) $\bigl(A\to(B\to C)\bigr)\to\bigl((A\to B)\to(A\to C)\bigr)$；
    - (A3) $(\neg B\to\neg A)\to(A\to B)$。

    唯一的**推理规则**是分离规则（modus ponens，MP）：由 $A$ 与 $A\to B$ 得 $B$。设 $\Gamma$ 为公式集。若存在公式序列 $A_1,\dots,A_n$，其中每个 $A_i$ 是公理、属于 $\Gamma$、或由前面两个公式经 MP 得到，且 $A_n=A$，则称 $A$ 是 $\Gamma$ 的**语法推论**，记作 $\Gamma\vdash A$；该序列称为 $A$ 从 $\Gamma$ 的一个**证明**（proof）。空公式集上的情形简记：$\varnothing\vdash A$ 写作 $\vdash A$，此时称 $A$ 为**定理**（theorem）。

公理是**模式**而非有限条公式：每条模式代表无穷多条公理，具体取哪一条由代入的公式决定。

!!! example "例 2.1（$\vdash A\to A$）"
    证明 $\mathrm{L}$ 中 $A\to A$ 是定理，即恒等律成立。

??? note "解答"
    取 (A2) 的实例与 (A1) 的两个实例，按 MP 拼出证明序列：

    1. $\bigl(A\to((A\to A)\to A)\bigr)\to\bigl((A\to(A\to A))\to(A\to A)\bigr)$，取自 (A2)；
    2. $A\to((A\to A)\to A)$，取自 (A1)；
    3. $(A\to(A\to A))\to(A\to A)$，由 1、2 经 MP 得到；
    4. $A\to(A\to A)$，取自 (A1)；
    5. $A\to A$，由 3、4 经 MP 得到。

    故 $\vdash A\to A$。$\square$

## 3. 赋值与语义

语法与语义是两条独立的道路：$\vdash$ 只看符号如何重写，$\models$ 只看真值如何分布。

!!! abstract "定义 3.1（真值表与赋值）"
    命题变元取真值 $0$（假）或 $1$（真）。初始联结词 $\neg$ 与 $\to$ 的真值由下表确定；$\lor,\land,\leftrightarrow$ 的真值由定义 1.1 的缩写展开求得：

    | $A$ | $B$ | $\neg A$ | $A\to B$ | $A\lor B$ | $A\land B$ | $A\leftrightarrow B$ |
    | :-: | :-: | :------: | :------: | :-------: | :--------: | :-----------------: |
    | 1 | 1 | 0 | 1 | 1 | 1 | 1 |
    | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
    | 0 | 1 | 1 | 1 | 1 | 0 | 0 |
    | 0 | 0 | 1 | 1 | 0 | 0 | 1 |

    **赋值**（valuation）是映射 $v:\mathcal{P}\to\{0,1\}$。

蕴涵只在“前件真而后件假”时为假，其余情形为真；这种**实质蕴涵**（material implication）不同于日常的因果推出。

!!! abstract "定理 3.2（赋值的唯一扩张）"
    每个赋值 $v:\mathcal{P}\to\{0,1\}$ 都有唯一的扩张 $\bar v:\mathrm{Form}(\mathrm{L})\to\{0,1\}$，满足 $\bar v(p)=v(p)$、$\bar v(\neg A)=1-\bar v(A)$ 与 $\bar v(A\to B)=\max\{1-\bar v(A),\bar v(B)\}$。

??? note "证明"
    **要证**：满足三条等式的扩张 $\bar v$ 存在且唯一。

    **已知**：公式集的生成规则、极小性条件与唯一读法（定义 1.1）；赋值 $v$（定义 3.1）。

    **第一步（存在性）**：对公式作结构归纳：变元处令 $\bar v(p)=v(p)$；若在 $A$ 上已定，令 $\bar v(\neg A)=1-\bar v(A)$；若在 $A,B$ 上已定，令 $\bar v(A\to B)=\max\{1-\bar v(A),\bar v(B)\}$。极小性条件保证这覆盖全部公式。

    **第二步（唯一性）**：设 $\bar v_1,\bar v_2$ 都满足三条等式且在变元上与 $v$ 一致。对公式作结构归纳：变元处相等；在 $\neg A$ 与 $A\to B$ 处由归纳假设与递归等式得到相等。故二者在一切公式上相同。

    **结论**：$\bar v$ 存在且唯一。$\square$

!!! abstract "定义 3.3（重言式与语义推论）"
    以下把扩张 $\bar v$ 简记作 $v$。若对一切赋值 $v$ 都有 $v(A)=1$，称 $A$ 为**重言式**（tautology），记作 $\models A$；若对一切使用 $\Gamma$ 中公式全真的赋值 $v$ 都有 $v(A)=1$，称 $A$ 是 $\Gamma$ 的**语义推论**（semantic consequence），记作 $\Gamma\models A$。

## 4. 演绎定理与反证律

直接写证明序列非常笨拙。**演绎定理**（deduction theorem）把“假设 $A$ 推出 $B$”换成“证明 $A\to B$”，从此可以像数学证明一样临时引入假设。

!!! abstract "定理 4.1（演绎定理）"
    对任意公式集 $\Gamma$ 与公式 $A,B$：若 $\Gamma\cup\{A\}\vdash B$，则 $\Gamma\vdash A\to B$。

??? note "证明"
    **要证**：设 $B_1,\dots,B_n=B$ 是从 $\Gamma\cup\{A\}$ 推出 $B$ 的证明序列，则对每个 $i$ 有 $\Gamma\vdash A\to B_i$；取 $i=n$ 即得。

    **已知**：公理模式 (A1)(A2) 与规则 MP（定义 2.1）；例 2.1 的 $\vdash A\to A$。

    **第一步（对下标强归纳）**：设对一切 $j<i$ 有 $\Gamma\vdash A\to B_j$，按 $B_i$ 的来源分情形。

    **第二步（$B_i$ 是公理或属于 $\Gamma$）**：此时 $\Gamma\vdash B_i$。取 (A1) 的实例 $B_i\to(A\to B_i)$，与 $\Gamma\vdash B_i$ 经 MP 得 $\Gamma\vdash A\to B_i$。

    **第三步（$B_i=A$）**：由例 2.1 的 $\vdash A\to A$，它不依赖 $\Gamma$。

    **第四步（$B_i$ 由 MP 得到）**：设 $B_i$ 由 $B_j$ 与 $B_k=(B_j\to B_i)$ 经 MP 得到，$j,k<i$。归纳假设给出 $\Gamma\vdash A\to B_j$ 与 $\Gamma\vdash A\to(B_j\to B_i)$。后者与前者不能直接作 MP，须插入 (A2) 的实例

    $$\bigl(A\to(B_j\to B_i)\bigr)\to\bigl((A\to B_j)\to(A\to B_i)\bigr),$$

    先与 $\Gamma\vdash A\to(B_j\to B_i)$ 作 MP 得 $\Gamma\vdash(A\to B_j)\to(A\to B_i)$，再与 $\Gamma\vdash A\to B_j$ 作 MP 得 $\Gamma\vdash A\to B_i$。

    **结论**：归纳完成，取 $i=n$ 得 $\Gamma\vdash A\to B$。$\square$

!!! abstract "定理 4.2（反证律）"
    若 $\Gamma\cup\{\neg A\}\vdash B$ 且 $\Gamma\cup\{\neg A\}\vdash\neg B$，则 $\Gamma\vdash A$。

??? note "证明"
    **要证**：由 $\Gamma\cup\{\neg A\}\vdash B$ 与 $\Gamma\cup\{\neg A\}\vdash\neg B$ 推出 $\Gamma\vdash A$。

    **已知**：演绎定理（定理 4.1）；公理模式 (A1)(A3) 与规则 MP（定义 2.1）；例 2.1 的 $\vdash A\to A$。

    **第一步（爆炸律）**：对任意公式 $X,Y$，由 $X$ 与 $\neg X$ 可得 $Y$。取 (A1) 的实例 $\neg X\to(\neg Y\to\neg X)$ 与 (A3) 的实例 $(\neg Y\to\neg X)\to(X\to Y)$；由 $\neg X$ 作 MP 得 $\neg Y\to\neg X$，再作 MP 得 $X\to Y$，最后与 $X$ 作 MP 得 $Y$。

    **第二步（化归为蕴涵式）**：由演绎定理两次，只需证

    $$\vdash(\neg A\to\neg B)\to\bigl((\neg A\to B)\to A\bigr).$$

    为此在假设 $h_1=\neg A\to\neg B$、$h_2=\neg A\to B$ 下证明 $A$。

    **第三步（导出矛盾）**：在 $h_1,h_2,\neg A$ 下，由 $h_1$ 与 $\neg A$ 经 MP 得 $\neg B$，由 $h_2$ 与 $\neg A$ 得 $B$。取第一步的 $X=B$、$Y=\neg(A\to A)$，由 $B$ 与 $\neg B$ 得 $\neg(A\to A)$。联合 $\neg A$ 与演绎定理得 $h_1,h_2\vdash\neg A\to\neg(A\to A)$。

    **第四步（用 (A3) 收尾）**：取 (A3) 的实例 $(\neg A\to\neg(A\to A))\to((A\to A)\to A)$，与上一步作 MP 得 $h_1,h_2\vdash(A\to A)\to A$；再与例 2.1 的 $\vdash A\to A$ 作 MP 得 $h_1,h_2\vdash A$。两次使用演绎定理得所需蕴涵式，再与由原假设经演绎定理得到的 $\Gamma\vdash\neg A\to\neg B$、$\Gamma\vdash\neg A\to B$ 作两次 MP，得 $\Gamma\vdash A$。

    **结论**：反证律成立。$\square$

有了反证律，$\mathrm{L}$ 中的证明就与通常的数学证明一致：想证 $A$，就假设 $\neg A$ 推出矛盾。

## 5. 可靠性与完全性

可靠性说语法不会越界，完全性说语法不会遗漏。

!!! abstract "定义 5.1（相容）"
    公式集 $\Gamma$ 称为**相容**（consistent），若不存在公式 $B$ 使 $\Gamma\vdash B$ 且 $\Gamma\vdash\neg B$；否则称 $\Gamma$ **不相容**。

!!! abstract "定理 5.2（可靠性定理）"
    若 $\Gamma\vdash A$，则 $\Gamma\models A$。特别地，每个定理都是重言式。

??? note "证明"
    **要证**：若 $\Gamma\vdash A$，则对每个使 $\Gamma$ 中公式全真的赋值 $v$ 都有 $v(A)=1$；特别地，每个定理都是重言式。

    **已知**：公理模式 (A1)(A2)(A3) 与规则 MP（定义 2.1）；赋值规则 $v(\neg C)=1-v(C)$ 与 $v(C\to D)=\max\{1-v(C),v(D)\}$（定理 3.2）。

    **第一步（固定赋值，对序列长度归纳）**：设 $B_1,\dots,B_n=A$ 是 $A$ 从 $\Gamma$ 的证明，任取使 $\Gamma$ 全真的赋值 $v$ 并固定它。对 $i$ 强归纳，按 $B_i$ 的来源验证 $v(B_i)=1$。

    **第二步（公理实例恒真）**：对任意公式 $X,Y,Z$，由赋值规则直接验证：

    - (A1) 若 $v(X)=0$，则 $v\bigl(X\to(Y\to X)\bigr)=1$；若 $v(X)=1$，则 $v(Y\to X)=1$，故整式为 $1$。
    - (A2) 设 $v\bigl(X\to(Y\to Z)\bigr)=1$ 且 $v(X\to Y)=1$。若 $v(X)=0$ 则 $v(X\to Z)=1$；若 $v(X)=1$，则 $v(Y\to Z)=1$ 且 $v(Y)=1$，故 $v(Z)=1$，于是 $v(X\to Z)=1$。两种情形下都有 $v\bigl((X\to Y)\to(X\to Z)\bigr)=1$。
    - (A3) 若 $v(X)=0$，则 $v(X\to Y)=1$；若 $v(X)=1$ 且 $v(\neg Y\to\neg X)=1$，由 $v(\neg X)=0$ 得 $v(\neg Y)=0$，即 $v(Y)=1$，故 $v(X\to Y)=1$。因此 (A3) 的实例恒真。

    **第三步（$\Gamma$ 中的项与 MP 步）**：若 $B_i\in\Gamma$，则 $v(B_i)=1$；若 $B_i$ 由 $B_j$ 与 $B_k=(B_j\to B_i)$ 经 MP 得到，$j,k<i$，由归纳假设 $v(B_j)=1$ 与 $v(B_j\to B_i)=1$ 得 $v(B_i)=1$。

    **结论**：序列每一项都为 $1$，特别地 $v(A)=1$；因 $v$ 任取，故 $\Gamma\models A$。取 $\Gamma=\varnothing$ 得每个定理都是重言式。$\square$

!!! abstract "定理 5.3（完全性定理）"
    若 $\Gamma\models A$，则 $\Gamma\vdash A$。等价地：每个重言式都是 $\mathrm{L}$ 的定理。

??? note "证明"
    **要证**：$\Gamma\models A$ 蕴含 $\Gamma\vdash A$；等价地，证其逆否：若 $\Gamma\nvdash A$，则存在赋值 $v$ 使 $\Gamma$ 全真而 $v(A)=0$。

    **已知**：反证律（定理 4.2）；公理模式 (A1)(A3) 与规则 MP（定义 2.1）；公式集与命题变元集可数（[预备知识：集合、Peano 公理与可数集](preliminaries.md) 定义 3.1）；赋值规则（定理 3.2）；相容（定义 5.1）。

    **第一步（把 $\neg A$ 挂进假设集）**：若 $\Gamma\cup\{\neg A\}$ 不相容，则有 $B$ 使 $\Gamma\cup\{\neg A\}\vdash B$ 且 $\Gamma\cup\{\neg A\}\vdash\neg B$；由反证律得 $\Gamma\vdash A$，与 $\Gamma\nvdash A$ 矛盾。故 $\Gamma\cup\{\neg A\}$ 相容。

    **第二步（Lindenbaum 扩充）**：把全体公式排成 $D_0,D_1,\dots$，令 $\Delta_0=\Gamma\cup\{\neg A\}$（由第一步相容）。设 $\Delta_n$ 相容；若 $\Delta_n\cup\{D_n\}$ 相容则取 $\Delta_{n+1}=\Delta_n\cup\{D_n\}$，否则取 $\Delta_{n+1}=\Delta_n\cup\{\neg D_n\}$。第二种情形下后者必相容：否则由反证律得 $\Delta_n\vdash D_n$，于是 $\Delta_n\cup\{D_n\}$ 相容，与假设矛盾。故由归纳各 $\Delta_n$ 相容；任一证明只用有限多条假设，故 $\Delta=\bigcup_n\Delta_n$ 相容。构造保证每个公式 $D$ 与 $\neg D$ 恰有一个属于 $\Delta$。

    **第三步（用 $\Delta$ 造赋值）**：令 $v(p_i)=1$ 当且仅当 $p_i\in\Delta$，再向全体公式扩张（定理 3.2）。对 $D$ 作结构归纳证 $v(D)=1\iff D\in\Delta$：变元处由定义；否定处由 $\Delta$ 的极大性与相容性；蕴涵处先注意 $\Delta$ 对可证性封闭（若 $\Delta\vdash C$ 则 $C\in\Delta$，否则 $\neg C\in\Delta$ 与相容性冲突），于是

    - 若 $D\in\Delta$ 且 $D\to E\in\Delta$，则由 MP 得 $E\in\Delta$；
    - 若 $D\notin\Delta$，则 $\neg D\in\Delta$，由 (A1) 实例 $\neg D\to(\neg E\to\neg D)$ 与 (A3) 实例 $(\neg E\to\neg D)\to(D\to E)$ 得 $\Delta\vdash D\to E$，故 $D\to E\in\Delta$；
    - 若 $E\in\Delta$，则由 (A1) 实例 $E\to(D\to E)$ 得 $\Delta\vdash D\to E$，故 $D\to E\in\Delta$。

    由这三条，$v(D\to E)=1$ 当且仅当 $D\to E\in\Delta$。

    **第四步（读出反例）**：第三步给出 $v$ 使 $\Delta$ 中每个公式为真；$\Delta\supseteq\Gamma$，故 $v$ 使 $\Gamma$ 全真；又 $\neg A\in\Delta$，故 $v(A)=0$。于是 $\Gamma\not\models A$。

    **结论**：$\Gamma\nvdash A$ 蕴含 $\Gamma\not\models A$；取逆否即得，等价地每个重言式都是 $\mathrm{L}$ 的定理。$\square$

可靠性加完全性给出 $\Gamma\vdash A\iff\Gamma\models A$：于是判定 $\vdash A$ 只需列真值表；计算视角见 [NP 完全性](../../cs/algo/topics/np.md)。

## 6. 范式与运算的完全组

每个公式在赋值下给出一个 $n$ 元**真值函数**（truth function），即映射 $\{0,1\}^n\to\{0,1\}$；$n$ 个变元的真值函数共 $2^{2^n}$ 个。范式给出统一表达，完全组讨论联结词的表达力。

!!! abstract "定义 6.1（等值、极小项与范式）"
    若对一切赋值 $v$ 都有 $v(A)=v(B)$，称 $A$ 与 $B$ **等值**（equivalent），记作 $A\simeq B$。

    设公式 $A$ 的变元恰为 $p_{i_1},\dots,p_{i_n}$。若每个 $\ell_j$ 是 $p_{i_j}$ 或 $\neg p_{i_j}$，则称 $\ell_1\land\cdots\land\ell_n$ 为 $A$ 的一个**极小项**，$\ell_1\lor\cdots\lor\ell_n$ 为 $A$ 的一个**极大项**。形如 $M_1\lor\cdots\lor M_k$（每个 $M_i$ 是极小项）的公式称为**析取范式**（disjunctive normal form），形如 $N_1\land\cdots\land N_k$（每个 $N_i$ 是极大项）的公式称为**合取范式**（conjunctive normal form）；空析取约定为 $\neg(p_0\to p_0)$，空合取约定为 $p_0\to p_0$。

!!! abstract "定理 6.2（范式存在性）"
    每个公式都等值于一个析取范式，也等值于一个合取范式。

??? note "证明"
    **要证**：对任意公式 $A$，存在析取范式 $D$ 与合取范式 $C$ 使 $A\simeq D$ 且 $A\simeq C$。

    **已知**：定义 6.1、定义 3.1；$A$ 的变元恰为 $p_{i_1},\dots,p_{i_n}$。

    **第一步（析取范式）**：对每个使 $v(A)=1$ 的赋值 $v$，令 $M_v$ 在 $v(p)=1$ 处取 $p$、在 $v(p)=0$ 处取 $\neg p$；它是极小项，恰在 $v$ 下为真。令 $D$ 为所有这样的 $M_v$ 的析取（无真赋值时取空析取）。任一赋值 $w$ 下 $D$ 真当且仅当 $w(A)=1$，故 $A\simeq D$。

    **第二步（合取范式）**：对每个使 $v(A)=0$ 的赋值 $v$，令 $N_v$ 在 $v(p)=1$ 处取 $\neg p$、在 $v(p)=0$ 处取 $p$；它是极大项，恰在 $v$ 下为假。令 $C$ 为所有这样的 $N_v$ 的合取（无假赋值时取空合取）。任一赋值 $w$ 下 $C$ 假当且仅当 $w(A)=0$，故 $A\simeq C$。

    **结论**：$A\simeq D$ 且 $A\simeq C$。$\square$

!!! abstract "定义 6.3（运算的完全组）"
    若每个真值函数都可由只含该集合中联结词的公式表示，称该集合为**运算的完全组**（functionally complete set）。

!!! abstract "命题 6.4（完全组）"
    $\{\neg,\to\}$、$\{\neg,\land\}$、$\{\neg,\lor\}$ 与 $\{\uparrow\}$（$A\uparrow B:=\neg(A\land B)$，NAND）都是运算的完全组；$\{\land,\lor\}$ 与 $\{\to\}$ 不是。

??? note "证明"
    **要证**：上述四个集合完全，另两个不完全。

    **已知**：定义 6.3、定理 6.2、定义 1.1、定理 3.2。

    **第一步（$\{\neg,\to\}$ 完全）**：对任一真值函数，按定理 6.2 证明中的极小项构造由其真值表得到只含 $\neg,\land,\lor$ 的公式表示；而 $\land,\lor$ 是 $\neg,\to$ 的缩写，故完全。

    **第二步（$\{\neg,\land\}$、$\{\neg,\lor\}$ 完全）**：由定义 1.1 与赋值规则直接验证

    $$A\lor B\simeq\neg(\neg A\land\neg B),\qquad A\to B\simeq\neg(A\land\neg B),\qquad A\land B\simeq\neg(\neg A\lor\neg B),\qquad A\to B\simeq\neg A\lor B,$$

    故两者都能表示 $\land,\lor,\to$，从而完全。

    **第三步（$\{\uparrow\}$ 完全）**：由 $\neg A\simeq A\uparrow A$、$A\to B\simeq A\uparrow(B\uparrow B)$ 得完全。

    **第四步（$\{\land,\lor\}$、$\{\to\}$ 不完全）**：只含 $\land,\lor$ 的公式在使一切变元取 $1$ 的赋值下为 $1$（结构归纳：$1\land1=1\lor1=1$）；只含 $\to$ 的公式在该赋值下也为 $1$（$1\to1=1$）。而 $\neg A$ 在 $A=1$ 时为 $0$，故两者都不能表示 $\neg A$。

    **结论**：结论如上。$\square$

运算的完全组与 [数制、编码与逻辑代数](../../electronics/digital/number-systems.md) 中的逻辑代数、对偶原理相呼应。

## 例题

!!! example "例 7.1（判定重言式）"
    用赋值判定 $\bigl((A\to B)\to A\bigr)\to A$ 是否为重言式。

??? note "解答"
    用反证法。设某赋值 $v$ 使该公式为假，则 $v\bigl((A\to B)\to A\bigr)=1$ 且 $v(A)=0$。由 $v(A)=0$ 得 $v(A\to B)=1$，于是 $(A\to B)\to A$ 的前件真而后件假，应为 $0$，与假设矛盾。因此该公式是重言式。$\square$

!!! example "例 7.2（三段论）"
    证明 $\vdash(A\to B)\to\bigl((B\to C)\to(A\to C)\bigr)$。

??? note "解答"
    用演绎定理反向组织证明：只需证 $C$ 是 $\{A\to B,\ B\to C,\ A\}$ 的语法推论。在 $\Gamma=\{A\to B,\ B\to C,\ A\}$ 下：

    1. $A$，属于 $\Gamma$；
    2. $A\to B$，属于 $\Gamma$；
    3. $B$，由 1、2 经 MP 得到；
    4. $B\to C$，属于 $\Gamma$；
    5. $C$，由 3、4 经 MP 得到。

    故 $\Gamma\vdash C$；三次使用演绎定理得 $\vdash(A\to B)\to\bigl((B\to C)\to(A\to C)\bigr)$。$\square$

## 习题

1. 判断 $(A\to B)\to(\neg B\to\neg A)$ 与 $(A\to B)\to(B\to A)$ 是否为重言式；对不是的给出反例赋值。
2. 演绎定理的证明中，MP 步为什么必须插入 (A2) 的实例？若缺少 (A2)，归纳步会在哪里断开？

??? note "习题答案"
    **1.** 前者是重言式：若 $v(A\to B)=1$，则 $v(A)=0$ 或 $v(B)=1$；若 $v(A)=0$ 则 $v(\neg A)=1$，若 $v(B)=1$ 则 $v(\neg B)=0$，两种情形下 $\neg B\to\neg A$ 都为真。后者不是：取 $v(A)=0,\ v(B)=1$，则 $v(A\to B)=1$ 而 $v(B\to A)=0$，故整式为假。

    **2.** 设 $B_i$ 由 $B_j$ 与 $B_k=(B_j\to B_i)$ 经 MP 得到。归纳假设给出 $\Gamma\vdash A\to B_j$ 与 $\Gamma\vdash A\to(B_j\to B_i)$，两者不能直接作 MP（后件不匹配）；必须插入 (A2) 的实例

    $$\bigl(A\to(B_j\to B_i)\bigr)\to\bigl((A\to B_j)\to(A\to B_i)\bigr)$$

    才能拼成 $A\to B_i$。缺少 (A2) 时这一步无法闭合，$\Gamma\cup\{A\}\vdash B$ 不再蕴含 $\Gamma\vdash A\to B$。

## 相关页面

- 前置：[预备知识：集合、Peano 公理与可数集](preliminaries.md)
- 后续：[谓词演算](predicate.md)、[形式算术与递归函数](formal-arithmetic.md)、[递归论：递归函数与可计算性](recursion-theory.md)、[不完备性定理](incompleteness.md)
- 本区目录：[数理逻辑](index.md)
