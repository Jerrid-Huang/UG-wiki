# 谓词演算

命题演算只分析联结词的组合，无法表达“所有”“存在”，因而不能刻画数学中的全称与存在句式。本页建立谓词演算 $\mathrm{K}$：在带个体变元、函数符号与谓词符号的语言上加入量词，先归纳定义项与公式，再给出公理系统并定义解释与语义，证明演绎定理、反证律、对偶律与前束范式定理，最后建立 $\mathrm{K}$ 的可靠性与完全性。这些结论是后续[形式算术与递归函数](formal-arithmetic.md) 与[不完备性定理](incompleteness.md) 的共同基础。

!!! tip "前置与后续"
    前置：[命题演算](propositional.md)（公理系统、演绎定理、可靠性与完全性）、[预备知识：集合、Peano 公理与可数集](preliminaries.md)（映射与可数集）。后续：[形式算术与递归函数](formal-arithmetic.md)（在 $\mathrm{K}$ 上加等词与算术公理）、[不完备性定理](incompleteness.md)（依赖 $\mathrm{K}$ 的完全性）。

## 1. 语言、项与公式

谓词演算的语言由符号表确定；符号本身没有意义，意义要由解释赋予。

!!! abstract "定义 1.1（项与原子公式）"
    一个**符号表**（signature）包含可数个个体变元 $x_0,x_1,\dots$、可数个个体常元 $c_0,c_1,\dots$，对每个 $n\ge 1$ 可数个 $n$ 元函数符号 $f^n_0,f^n_1,\dots$ 与 $n$ 元谓词符号 $P^n_0,P^n_1,\dots$，以及 $\neg,\to,\forall$ 和括号。常元、函数符号与谓词符号合称**非逻辑符号**。

    **项**（term）集是满足下列条件的最小集合：

    1. 每个个体变元与每个个体常元是项；
    2. 若 $t_1,\dots,t_n$ 是项、$f$ 是 $n$ 元函数符号，则 $f(t_1,\dots,t_n)$ 是项；
    3. 只有有限次使用 (1)(2) 得到的符号串才是项。

    若 $t_1,\dots,t_n$ 是项、$P$ 是 $n$ 元谓词符号，则 $P(t_1,\dots,t_n)$ 称为**原子公式**（atomic formula）；不含变元的项称为**闭项**（closed term）。

项是“名字”，原子公式是“断言”；公式还要由联结词与量词生成。

!!! abstract "定义 1.2（公式、自由变元与闭式）"
    公式集是满足下列条件的最小集合：

    1. 每个原子公式是公式；
    2. 若 $A$ 是公式，则 $\neg A$ 是公式；
    3. 若 $A,B$ 是公式，则 $(A\to B)$ 是公式；
    4. 若 $A$ 是公式、$x$ 是变元，则 $\forall xA$ 是公式；
    5. 只有有限次使用 (1)–(4) 得到的符号串才是公式。

    在 $\forall xA$ 中，$A$ 称为量词的**辖域**（scope），$x$ 在其中的出现称为**约束出现**（bound occurrence）；不是约束出现的变元出现称为**自由出现**（free occurrence）。若 $x$ 在 $A$ 中有自由出现，称 $x$ 为 $A$ 的**自由变元**（free variable）；没有自由变元的公式称为**闭式**（closed formula）。约定缩写

    $$\exists xA:=\neg\forall x\neg A,\qquad A\lor B:=\neg A\to B,\qquad A\land B:=\neg(A\to\neg B),\qquad A\leftrightarrow B:=(A\to B)\land(B\to A).$$

!!! abstract "定义 1.3（可代入与换名）"
    设 $t$ 是项、$x$ 是变元。若把 $A$ 中 $x$ 的每个自由出现替换为 $t$ 后，$t$ 的任一变元都不被 $A$ 中的量词意外约束，则称 $t$ 对 $A$ 中的 $x$ **可代入**（substitutable）。若不可代入，可先把 $A$ 中与 $t$ 的变元冲突的约束变元换为 $A$ 中不出现的变元 $y$，称为**换名**（renaming）。记 $A(t)$ 为把 $A$ 中 $x$ 的自由出现替换为 $t$ 所得的公式。

生成规则使每个项与公式的顶层构造唯一（唯一读法），极小性条件保证可按生成规则作结构归纳；量词使结构多出 $\forall xA$ 一类，故涉及量词时还必须检查自由变元与可代入条件。

## 2. 公理系统与推理规则

语法只规定哪些符号串可以证明，不涉及意义。

!!! abstract "定义 2.1（谓词演算 $\mathrm{K}$）"
    $\mathrm{K}$ 的**公理模式**（axiom schema）为，对任意公式 $A,B,C$、变元 $x$ 与项 $t$：

    - (K1) $A\to(B\to A)$；
    - (K2) $\bigl(A\to(B\to C)\bigr)\to\bigl((A\to B)\to(A\to C)\bigr)$；
    - (K3) $(\neg B\to\neg A)\to(A\to B)$；
    - (K4) $\forall xA\to A(t)$，其中 $t$ 对 $A$ 中的 $x$ 可代入；
    - (K5) $\forall x(A\to B)\to(A\to\forall xB)$，其中 $x$ 不是 $A$ 的自由变元。

    推理规则有两条：**分离规则**（modus ponens，MP）：由 $A$ 与 $A\to B$ 得 $B$；**概括规则**（generalization，Gen）：由 $A$ 得 $\forall xA$。若存在公式序列 $A_1,\dots,A_n$，其中每项或是公理模式实例、或属于公式集 $\Gamma$、或由前面各项经 MP 或 Gen 得到，且 $A_n=A$，则称 $A$ 是 $\Gamma$ 的**语法推论**，记作 $\Gamma\vdash A$；$\varnothing\vdash A$ 简记 $\vdash A$。若不存在公式 $C$ 使 $\Gamma\vdash C$ 且 $\Gamma\vdash\neg C$，则称 $\Gamma$ **相容**（consistent）。

两条附加条件都不可省：(K4) 的可代入条件防止代入的项被量词意外约束；(K5) 的自由变元条件防止把 $A$ 的自由变元错误地约束。Gen 使演绎定理在 $\mathrm{K}$ 中必须附加限制。又因 (K1)–(K3) 正是命题演算 $\mathrm{L}$ 的公理模式 (A1)–(A3)，$\mathrm{L}$ 的每条定理也是 $\mathrm{K}$ 的定理，下文直接引用[命题演算](propositional.md) 的结论。

## 3. 解释与语义

语法与语义是两条独立的道路：$\vdash$ 只看符号如何重写，$\models$ 只看真值如何分布。

!!! abstract "定义 3.1（解释、赋值与满足）"
    一个**解释**（interpretation）由非空集合 $D$（**论域**，domain）与映射 $I$ 组成：$I$ 把每个常元 $c$ 映为 $I(c)\in D$，把每个 $n$ 元函数符号 $f$ 映为函数 $I(f):D^n\to D$，把每个 $n$ 元谓词符号 $P$ 映为 $I(P):D^n\to\{0,1\}$。

    给定解释 $(D,I)$，**赋值**（assignment）是映射 $\sigma$ 把每个变元映为 $D$ 的元素。$\sigma$ 递归扩张为项上的映射 $\bar\sigma$：

    $$\bar\sigma(x)=\sigma(x),\qquad \bar\sigma(c)=I(c),\qquad \bar\sigma\bigl(f(t_1,\dots,t_n)\bigr)=I(f)\bigl(\bar\sigma(t_1),\dots,\bar\sigma(t_n)\bigr).$$

    满足关系 $\models_{I,\sigma}$ 递归定义为：

    - $\models_{I,\sigma}P(t_1,\dots,t_n)$ 当且仅当 $I(P)(\bar\sigma(t_1),\dots,\bar\sigma(t_n))=1$；
    - $\models_{I,\sigma}\neg A$ 当且仅当并非 $\models_{I,\sigma}A$；
    - $\models_{I,\sigma}(A\to B)$ 当且仅当 $\models_{I,\sigma}A$ 不成立或 $\models_{I,\sigma}B$ 成立；
    - $\models_{I,\sigma}\forall xA$ 当且仅当对每个 $d\in D$ 有 $\models_{I,\sigma[x\mapsto d]}A$，其中 $\sigma[x\mapsto d]$ 表示只把 $x$ 的值改为 $d$ 的赋值。

!!! abstract "定义 3.2（语义推论与有效式）"
    设 $\Gamma$ 为公式集。若对一切解释 $(D,I)$ 与赋值 $\sigma$，只要 $\models_{I,\sigma}C$ 对每个 $C\in\Gamma$ 成立就有 $\models_{I,\sigma}A$，则称 $A$ 是 $\Gamma$ 的**语义推论**（semantic consequence），记作 $\Gamma\models A$。若 $A$ 是闭式且 $\varnothing\models A$，则称 $A$ 为**有效式**（valid formula），记作 $\models A$。若对一切解释与赋值都有 $\models_{I,\sigma}(A\leftrightarrow B)$，则称 $A$ 与 $B$ **等值**，记作 $A\simeq B$。

!!! abstract "定理 3.3（项与公式的真值只依赖自由变元）"
    设 $(D,I)$ 是解释。若赋值 $\sigma,\sigma^{\prime}$ 在项 $t$ 的变元上一致，则 $\bar\sigma(t)=\bar\sigma^{\prime}(t)$；若它们在公式 $A$ 的自由变元上一致，则 $\models_{I,\sigma}A\iff\models_{I,\sigma^{\prime}}A$。

??? note "证明"
    **要证**：两个赋值在项 $t$ 的变元上一致时 $\bar\sigma(t)=\bar\sigma^{\prime}(t)$；在公式 $A$ 的自由变元上一致时 $\models_{I,\sigma}A\iff\models_{I,\sigma^{\prime}}A$。

    **已知**：定义 3.1 的递归定义；对项与公式的结构归纳。

    **第一步（项）**：若 $t$ 是变元 $x$，由 $\bar\sigma(x)=\sigma(x)=\sigma^{\prime}(x)$ 得结论；若 $t$ 是常元 $c$，则 $\bar\sigma(c)=I(c)=\bar\sigma^{\prime}(c)$；若 $t=f(t_1,\dots,t_n)$，由归纳假设 $\bar\sigma(t_i)=\bar\sigma^{\prime}(t_i)$ 与 $\bar\sigma\bigl(f(t_1,\dots,t_n)\bigr)=I(f)\bigl(\bar\sigma(t_1),\dots,\bar\sigma(t_n)\bigr)$ 得到。

    **第二步（公式）**：原子公式由第一步得到；$\neg$ 与 $\to$ 的情形由归纳假设直接传递。量词情形：$\models_{I,\sigma}\forall xA$ 意为对一切 $d\in D$ 有 $\models_{I,\sigma[x\mapsto d]}A$。对 $A$ 的每个自由变元，若它是 $x$，则 $\sigma[x\mapsto d]$ 与 $\sigma^{\prime}[x\mapsto d]$ 都取 $d$；否则它是 $\forall xA$ 的自由变元，两个赋值按假设一致。故 $\sigma[x\mapsto d]$ 与 $\sigma^{\prime}[x\mapsto d]$ 在 $A$ 的自由变元上一致，由归纳假设两者真值相同；于是“对一切 $d$”对 $\sigma$ 与 $\sigma^{\prime}$ 同时成立或同时不成立。

    **结论**：两种一致情形下结论成立，故闭式的真值与赋值无关。$\square$

因此对闭式 $A$，可记 $I\models A$ 表示任一赋值 $\sigma$ 下 $\models_{I,\sigma}A$；由定理 3.3 这与 $\sigma$ 无关，若对一切解释 $I$ 都有 $I\models A$，则 $A$ 有效。

## 4. 演绎定理与反证律

直接写证明序列很笨拙。演绎定理把“假设 $A$ 推出 $B$”换成“证明 $A\to B$”，但在 $\mathrm{K}$ 中必须附加限制。

!!! abstract "定理 4.1（$\mathrm{K}$ 的演绎定理）"
    设 $\Gamma$ 为公式集，$A,B$ 为公式。若 $A$ 是闭式且 $\Gamma\cup\{A\}\vdash B$，则 $\Gamma\vdash A\to B$。更一般地，若在 $B$ 从 $\Gamma\cup\{A\}$ 的某个证明中不对 $\Gamma\cup\{A\}$ 的自由变元使用 Gen，则同样有 $\Gamma\vdash A\to B$。

??? note "证明"
    **要证**：设 $B_1,\dots,B_n=B$ 是 $B$ 从 $\Gamma\cup\{A\}$ 的证明，则 $\Gamma\vdash A\to B$；在两种假设下分别对下标 $i$ 强归纳。

    **已知**：公理模式 (K1)(K2)(K3)(K5) 与规则 MP、Gen（定义 2.1）；$\vdash A\to A$（[命题演算](propositional.md) 例 2.1，其证明只用 (A1)(A2) 与 MP，故在 $\mathrm{K}$ 中也成立）。

    **第一步（对下标 $i$ 强归纳）**：设对一切 $j<i$ 有 $\Gamma\vdash A\to B_j$，按 $B_i$ 的来源分情形。

    **第二步（公理、假设与 MP）**：若 $B_i$ 是公理或属于 $\Gamma$，则 $\Gamma\vdash B_i$，由 (K1) 与 MP 得 $\Gamma\vdash A\to B_i$；若 $B_i=A$，由 $\vdash A\to A$ 得结论；若 $B_i$ 由 $B_j$ 与 $B_j\to B_i$ 经 MP 得到，由归纳假设与 (K2) 两次 MP 得 $\Gamma\vdash A\to B_i$。

    **第三步（Gen 步）**：若 $B_i=\forall xC$ 由 $C=B_j$ 经 Gen 得到，则归纳假设给出 $\Gamma\vdash A\to C$，再加一步 Gen 得 $\Gamma\vdash\forall x(A\to C)$。两种假设都保证该步的 $x$ 不是 $A$ 的自由变元：第一种情形因 $A$ 是闭式，第二种情形由“不对 $\Gamma\cup\{A\}$ 的自由变元使用 Gen”。取 (K5) 的实例 $\forall x(A\to C)\to(A\to\forall xC)$，经 MP 得 $\Gamma\vdash A\to\forall xC$。

    **结论**：取 $i=n$ 得 $\Gamma\vdash A\to B$。$\square$

!!! abstract "命题 4.2（反证律）"
    设 $\Gamma$ 为公式集，$A$ 为闭式。若存在公式 $B$ 使 $\Gamma\cup\{\neg A\}\vdash B$ 且 $\Gamma\cup\{\neg A\}\vdash\neg B$，则 $\Gamma\vdash A$。

??? note "证明"
    **要证**：若 $\Gamma\cup\{\neg A\}$ 能推出同一公式 $B$ 及其否定，则 $\Gamma\vdash A$。

    **已知**：定理 4.1（$A$ 为闭式时 $\neg A$ 也为闭式）；[命题演算](propositional.md) 定理 4.2（反证律）与定理 4.1（演绎定理）；命题演算的定理只用 (A1)–(A3) 与 MP，故也是 $\mathrm{K}$ 的定理。

    **第一步（剥去假设）**：由定理 4.1 两次得 $\Gamma\vdash\neg A\to B$ 与 $\Gamma\vdash\neg A\to\neg B$。

    **第二步（用命题演算的反证律）**：命题演算的反证律与其演绎定理给出

    $$\vdash(\neg A\to B)\to\bigl((\neg A\to\neg B)\to A\bigr),$$

    而该式的证明只用 (A1)–(A3) 与 MP，故它在 $\mathrm{K}$ 中也是定理。与第一步的两个结论作两次 MP，得 $\Gamma\vdash A$。

    **结论**：$\Gamma\vdash A$。$\square$

## 5. 对偶律与前束范式

否定与量词相遇时，对偶律把否定推进量词内部；配合命题演算的等值变形，就能把任意公式化为量词全在前的形式。

!!! abstract "命题 5.1（对偶律）"
    对任意公式 $A$ 与变元 $x$，$\neg\forall xA\simeq\exists x\neg A$ 且 $\neg\exists xA\simeq\forall x\neg A$。

??? note "证明"
    **要证**：两条对偶律。

    **已知**：定义 1.2 中 $\exists xA:=\neg\forall x\neg A$；定义 3.1 的满足关系；定义 3.2 的等值。

    **第一步（第一式）**：任取解释 $(D,I)$ 与赋值 $\sigma$。由定义 3.1，$\models_{I,\sigma}\neg\forall xA$ 当且仅当存在 $d\in D$ 使 $\models_{I,\sigma[x\mapsto d]}A$ 不成立，即 $\models_{I,\sigma[x\mapsto d]}\neg A$ 成立；按 $\exists$ 的缩写与定义 3.1，这正是 $\models_{I,\sigma}\exists x\neg A$。

    **第二步（第二式）**：由 $\exists xA$ 的缩写，$\neg\exists xA$ 就是 $\neg\neg\forall x\neg A$；由定义 3.1 的满足关系，$\neg\neg B$ 与 $B$ 在一切 $(I,\sigma)$ 下同真同假，故 $\neg\exists xA\simeq\forall x\neg A$。

    **结论**：两式成立。$\square$

否定经过量词时量词翻转；这正是把否定逐层下推到原子公式前的工具。

!!! abstract "定理 5.2（前束范式定理）"
    每个公式 $A$ 都等值于一个**前束范式**（prenex normal form）$Q_1x_1\cdots Q_nx_nB$，其中每个 $Q_i$ 是 $\forall$ 或 $\exists$（$n\ge 0$），$B$ 中不再有量词。

??? note "证明"
    **要证**：对任意公式 $A$，存在量词前缀 $Q_1x_1\cdots Q_nx_n$ 与不含量词的公式 $B$，使 $A\simeq Q_1x_1\cdots Q_nx_nB$。

    **已知**：定义 1.2、1.3、3.1；命题 5.1（对偶律）；对公式的结构归纳。

    **第一步（换名不改变真值）**：对公式结构归纳：原子公式与联结词情形由定义 3.1 直接得到；量词情形中，新变元 $y$ 不在公式中出现，换名只改动被约束的出现，自由变元的取值不变，故按赋值定义，$\models_{I,\sigma}\forall xC$ 与换名后的 $\models_{I,\sigma}\forall yC^{\prime}$ 等价。于是可把约束变元换名为彼此不冲突的新变元，使 $A$ 的约束变元不在 $B$ 中自由出现、$B$ 的约束变元不在 $A$ 中自由出现。

    **第二步（原子与否定）**：原子公式已是前束范式；若 $C$ 已化为前束范式，则用对偶律把 $\neg$ 逐个推入量词（$\forall$ 与 $\exists$ 互换），得 $\neg C$ 的前束范式。

    **第三步（蕴涵）**：设 $A\simeq Q_1y_1\cdots Q_my_mA_0$、$B\simeq Q_1^{\prime}z_1\cdots Q_n^{\prime}z_nB_0$，且已按第一步换名，使各 $y_i$ 不在 $B_0$ 中自由、各 $z_j$ 不在 $A_0$ 中自由。由

    $$(QyA_0)\to B_0\simeq\overline Qy(A_0\to B_0),\qquad A_0\to(Q^{\prime}zB_0)\simeq Q^{\prime}z(A_0\to B_0)$$

    （其中 $\overline\forall=\exists$、$\overline\exists=\forall$），逐个把量词移到最前面，得 $A\to B$ 的前束范式。

    **结论**：每个公式都等值于前束范式。$\square$

## 6. 可靠性与完全性

可靠性保证语法不越界，完全性保证语法不遗漏。

!!! abstract "定理 6.1（$\mathrm{K}$ 的可靠性）"
    设 $\Gamma$ 为闭式集。若 $\Gamma\vdash A$，则 $\Gamma\models A$。特别地，每条闭定理都是有效式。

??? note "证明"
    **要证**：设 $\Gamma$ 为闭式集、$A_1,\dots,A_n=A$ 是 $A$ 从 $\Gamma$ 的证明，则每个 $A_i$ 在一切满足 $\Gamma$ 的解释与赋值下为真，故 $\Gamma\models A$。

    **已知**：定义 2.1、3.1、3.2；定理 3.3；[命题演算](propositional.md) 定理 5.1 的证明中已逐条验证 (A1)–(A3) 的实例恒真，而 (K1)–(K3) 正是 (A1)–(A3)。

    **第一步（命题部分与 MP）**：(K1)–(K3) 就是 $\mathrm{L}$ 的公理模式，其在任一 $(I,\sigma)$ 下为真；MP 保持真值：若 $\models_{I,\sigma}C$ 且 $\models_{I,\sigma}(C\to D)$，则 $\models_{I,\sigma}D$。

    **第二步（(K4)）**：设 $\models_{I,\sigma}\forall xA$。因 $t$ 对 $A$ 中的 $x$ 可代入，对 $A$ 的结构归纳（基例用 $\bar\sigma$ 的递归定义，量词步用可代入条件）得代入引理 $\models_{I,\sigma}A(t)\iff\models_{I,\sigma[x\mapsto\bar\sigma(t)]}A$。取 $d=\bar\sigma(t)$，由全称式的定义得 $\models_{I,\sigma}A(t)$。

    **第三步（(K5) 与 Gen）**：设 $x$ 不是 $A$ 的自由变元且 $\models_{I,\sigma}\forall x(A\to B)$。任取 $d$，有 $\models_{I,\sigma[x\mapsto d]}(A\to B)$；由定理 3.3，$A$ 的真值与 $d$ 无关，故若 $\models_{I,\sigma}A$，则对一切 $d$ 有 $\models_{I,\sigma[x\mapsto d]}B$，即 $\models_{I,\sigma}\forall xB$；若 $A$ 不真，则 $A\to\forall xB$ 直接为真。对 Gen：若 $A$ 在一切满足 $\Gamma$ 的 $(I,\sigma)$ 下为真，因 $\Gamma$ 是闭式集，$\sigma[x\mapsto d]$ 仍满足 $\Gamma$，故 $\models_{I,\sigma[x\mapsto d]}A$ 对一切 $d$ 成立，即 $\models_{I,\sigma}\forall xA$。

    **结论**：证明序列的每项在任一满足 $\Gamma$ 的 $(I,\sigma)$ 下为真，故 $\Gamma\models A$；取 $\Gamma=\varnothing$ 得每条定理在一切解释与赋值下为真，其中闭定理是有效式。$\square$

!!! abstract "定理 6.2（$\mathrm{K}$ 的完全性）"
    设 $\Gamma$ 为闭式集，$A$ 为闭式。若 $\Gamma\models A$，则 $\Gamma\vdash A$。

??? note "证明"
    **要证**：若 $\Gamma$ 为闭式集、$A$ 为闭式且 $\Gamma\nvdash A$，则存在解释与赋值使 $\Gamma$ 全真而 $A$ 假，即 $\Gamma\not\models A$。

    **已知**：命题 4.2（反证律）；定理 6.1 证明第二步的代入引理；定义 1.2、2.1、3.1、3.2；[命题演算](propositional.md) 定理 5.2（完全性，每个重言式都是 $\mathrm{L}$ 的定理）与其中的 Lindenbaum 构造；[预备知识：集合、Peano 公理与可数集](preliminaries.md) 定义 3.1（可数集）。

    **第一步（相容性）**：由命题 4.2，$\Gamma\cup\{\neg A\}$ 相容；否则由 $\Gamma\cup\{\neg A\}\vdash B$ 与 $\Gamma\cup\{\neg A\}\vdash\neg B$ 得 $\Gamma\vdash A$，与 $\Gamma\nvdash A$ 矛盾。

    **第二步（Henkin 扩张）**：把语言扩充：对每个形如 $\neg\forall xD$ 的闭式引入新常元 $c_D$，加入公理 $\neg\forall xD\to\neg D(c_D)$，反复扩充至语言封闭，所得语言记为 $\mathcal{L}^+$。每步保持相容：若加入某条公理后产生矛盾，则旧理论可推出 $\neg\forall xD$ 与 $D(c_D)$；把不出现于旧理论的新常元 $c_D$ 换为未出现的新变元 $y$ 后泛化得 $\forall yD(y)$，它与 $\forall xD$ 仅差换名，与 $\neg\forall xD$ 矛盾。

    **第三步（Lindenbaum 与见证性质）**：由公式可数，把 $\mathcal{L}^+$ 的闭式枚举，逐次加入 $D$ 或 $\neg D$，把第二步所得相容集扩成极大相容集 $\Delta$（构造同[命题演算](propositional.md) 定理 5.2）。于是 $\Delta$ 含所有 $\mathrm{K}$ 的定理与全部 Henkin 公理、对 MP 封闭，且对每个闭式 $D$ 有 $D$ 与 $\neg D$ 恰有一个属于 $\Delta$；由 Henkin 公理，若 $\neg\forall xD\in\Delta$，则 $\neg D(c_D)\in\Delta$（见证性质）。

    **第四步（项模型与真值引理）**：取论域为全体闭项之集，令 $I(c)=c$、$I(f)(t_1,\dots,t_n)=f(t_1,\dots,t_n)$、$I(P)(t_1,\dots,t_n)=1\iff P(t_1,\dots,t_n)\in\Delta$；闭项在项模型中的解释就是它自身。对闭式中逻辑符号的个数归纳证明 $I\models D\iff D\in\Delta$：原子情形由定义；$\neg$ 与 $\to$ 用极大相容集的性质（若 $C\to D\in\Delta$ 且 $C\in\Delta$，则 $D\in\Delta$；若 $C\to D\not\in\Delta$，则 $\neg(C\to D)\in\Delta$，再由命题演算的定理 $\neg(C\to D)\to C$ 与 $\neg(C\to D)\to\neg D$ 得 $C\in\Delta$ 且 $\neg D\in\Delta$）；若 $\forall xD\in\Delta$，由 (K4)（闭项 $t$ 对 $x$ 可代入）与 $\Delta$ 对 MP 封闭，得每个闭项 $t$ 的 $D(t)\in\Delta$，再由归纳假设与定理 6.1 证明第二步的代入引理得 $I\models D(t)$ 对一切闭项 $t$ 成立，故 $I\models\forall xD$；若 $\forall xD\not\in\Delta$，则 $\neg\forall xD\in\Delta$，由见证性质得 $\neg D(c_D)\in\Delta$，故 $D(c_D)\not\in\Delta$，归纳假设给出 $I\not\models D(c_D)$，即 $I\not\models\forall xD$。

    **结论**：$I$ 使 $\Delta$ 中公式为真，故使 $\Gamma$ 全真；$\neg A\in\Delta$ 给出 $I\not\models A$，故 $\Gamma\not\models A$。取逆否即得 $\Gamma\models A$ 蕴含 $\Gamma\vdash A$。$\square$

## 例题

!!! example "例 7.1（量词的交换）"
    判断 $\exists x\forall yR(x,y)\to\forall y\exists xR(x,y)$ 是否有效；反过来是否成立？

??? note "解答"
    前者有效。设 $(I,\sigma)$ 使前件真，则存在 $d_0\in D$ 使对一切 $d\in D$ 有 $I(R)(d_0,d)=1$。任取 $d\in D$，取 $x=d_0$，即得存在 $x$ 使 $R(x,d)$ 成立，故后件真。

    反过来不成立。取 $D=\{0,1\}$，令 $I(R)(u,v)=1$ 当且仅当 $u\ne v$。对每个 $y$，取 $x$ 为另一个元素即得 $R(x,y)$，故 $\forall y\exists xR(x,y)$ 真；但无论 $x$ 取 $0$ 还是 $1$，都有 $R(x,x)$ 假，故 $\exists x\forall yR(x,y)$ 假。$\square$

!!! example "例 7.2（求前束范式）"
    求 $\neg\forall x\bigl(P(x)\to\exists yQ(x,y)\bigr)$ 的前束范式。

??? note "解答"
    先用对偶律 $\neg\forall xA\simeq\exists x\neg A$，再用命题逻辑的等值式 $\neg(B\to C)\simeq B\land\neg C$（按赋值定义直接验证），得 $\exists x\bigl(P(x)\land\neg\exists yQ(x,y)\bigr)$。继续用对偶律 $\neg\exists yQ(x,y)\simeq\forall y\neg Q(x,y)$，得

    $$\exists x\bigl(P(x)\land\forall y\neg Q(x,y)\bigr).$$

    因 $y$ 不在 $P(x)$ 中自由，按满足关系有 $P(x)\land\forall y\neg Q(x,y)\simeq\forall y\bigl(P(x)\land\neg Q(x,y)\bigr)$，于是

    $$\exists x\forall y\bigl(P(x)\land\neg Q(x,y)\bigr).$$

    这已是前束范式。$\square$

## 习题

1. 判断 $\forall x\bigl(P(x)\lor Q(x)\bigr)\to\bigl(\forall xP(x)\lor\forall xQ(x)\bigr)$ 是否有效，并给出证明或反例。
2. 说明为什么 $\mathrm{K}$ 的演绎定理必须要求 $A$ 是闭式（或附加 Gen 限制），并举出一个反例说明去掉该条件后结论不成立。

??? note "习题答案"
    **1.** 无效。取 $D=\{0,1\}$，令 $I(P)(0)=1$、$I(P)(1)=0$、$I(Q)(0)=0$、$I(Q)(1)=1$。则对 $d=0$ 有 $P(0)$ 真，对 $d=1$ 有 $Q(1)$ 真，故前件 $\forall x\bigl(P(x)\lor Q(x)\bigr)$ 真；但 $I(P)(1)=0$ 使 $\forall xP(x)$ 假，$I(Q)(0)=0$ 使 $\forall xQ(x)$ 假，故后件假，该式非有效。$\square$

    **2.** 取 $A=P(x_0)$（不是闭式）、$B=\forall x_0P(x_0)$、$\Gamma=\varnothing$。由 Gen 得 $\{A\}\vdash B$；若演绎定理无条件成立，就有 $\vdash A\to B$。在解释 $D=\{0,1\}$、$I(P)(0)=1$、$I(P)(1)=0$ 与赋值 $\sigma(x_0)=0$ 下，前件 $P(x_0)$ 真而后件 $\forall x_0P(x_0)$ 假；但 $A\to B$ 是定理时，由可靠性（定理 6.1）应在一切解释与赋值下为真，矛盾。限制 $A$ 为闭式，或限制证明中不对 $\Gamma\cup\{A\}$ 的自由变元用 Gen，就排除了这种把自由变元普遍化的用法。$\square$

## 相关页面

- 前置：[命题演算](propositional.md)、[预备知识：集合、Peano 公理与可数集](preliminaries.md)
- 后续：[形式算术与递归函数](formal-arithmetic.md)、[递归论：递归函数与可计算性](recursion-theory.md)、[不完备性定理](incompleteness.md)
- 本区目录：[数理逻辑](index.md)
- 应用：[图的基本概念](../graph/basics.md)（同构、连通性都是一阶语句）、[NP 完全性](../../cs/algo/topics/np.md)（命题逻辑的可满足性问题对应 SAT）
