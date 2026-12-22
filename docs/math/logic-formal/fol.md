# 一阶逻辑与自然演绎

真值函数逻辑（truth-functional logic，TFL）把整句当作不可分析的句字母，无法表达“所有人都会死”“有人喜欢每个人”这类句子的内部结构。一阶逻辑（first-order logic，FOL）加入名称、谓词与量词，并用解释而非真值表刻画语义；自然演绎（natural deduction）则把“由前提推出结论”写成逐行可检查的规则证明。本页给出一阶语言、解释与 FOL 语义概念，再建立 TFL 与 FOL 的自然演绎、量词规则及证明策略。

!!! tip "前置与后续"
    前置：[真值函数逻辑](tfl.md)；后续：[形式算术与递归函数](../logic/formal-arithmetic.md)、[不完备性定理](../logic/incompleteness.md)。

## 1. 一阶语言与符号化

要表达“所有”“有些”以及句子的主谓结构，必须把整句拆开。一阶逻辑把句子拆成**名称**（names）、**谓词**（predicates）与**量词**（quantifiers），量词总相对于一个非空**域**（domain）而言，即当前讨论对象的集合：$F(a)$ 说名称 $a$ 所指对象具有性质 $F$，$\forall xF(x)$ 说域中每个对象都具有 $F$。

!!! abstract "定义 1.1（FOL 的词汇、公式与句子）"
    FOL 的符号表包括：**名称** $a,b,c,\dots$（可带数字下标）；**变量** $s,t,u,v,w,x,y,z$（可带下标）；每个带**元数**（arity）的**谓词** $F,G,H,\dots$，元数为 $n\ge 1$；五个联结词 $\neg,\land,\lor,\to,\leftrightarrow$；量词 $\forall,\exists$；恒假句 $\bot$；括号。**项**（term）是名称或变量。

    **原子公式**（atomic formula）是形如 $R(t_1,\dots,t_n)$ 的公式（$R$ 是 $n$ 元谓词，$t_1,\dots,t_n$ 是项）、$t_1=t_2$ 或 $\bot$。**公式**（formula）由以下规则生成：

    - 每个原子公式是公式；
    - 若 $A$ 是公式，则 $\neg A$ 是公式；
    - 若 $A,B$ 是公式，则 $(A\land B)$、$(A\lor B)$、$(A\to B)$、$(A\leftrightarrow B)$ 是公式；
    - 若 $A$ 是公式且 $x$ 是变量，则 $\forall xA$ 与 $\exists xA$ 是公式；
    - 除此之外没有别的公式。

    变量 $x$ 的一次出现称为**约束出现**（bound occurrence），若它落在某个 $\forall x$ 或 $\exists x$ 的辖域内；否则称为**自由出现**（free occurrence）。不含自由变量的公式称为**句子**（sentence）。只有句子才谈得上真假，公式本身不是断言。

例如在 $(\forall x(E(x)\lor D(y))\to\exists z(E(x)\to L(z,x)))$ 中，第一个 $x$ 被 $\forall x$ 约束，后两个 $x$ 与 $y$ 自由，$z$ 被 $\exists z$ 约束；FOL 也允许**空量化**（vacuous quantification），如 $\exists xF(a)$ 中的量词不约束任何变量。谓词的元数必须与跟随的项数一致（如 $F^1(a)$、$R^2(a,b)$），必要时用上标标明。

符号化时先列**符号化键**（symbolization key）：FOL 的键先写“域：……”，再逐项写谓词与名称的条目，项目间用分号；例如“域：人；$L(x,y)$：$x$ 喜欢 $y$”。

每个名称恰好指称域中一个对象，但一个对象可以没有名称，也可以有多个名称；因此 $\forall xH(x)$ 读作“域中每个对象都 $H$”，而不是“世界上每个人都 $H$”。

符号化有两条基本搭配：全称量词通常接条件句，$\forall x(P(x)\to Q(x))$ 表示“所有 $P$ 都是 $Q$”，若写成 $\forall x(P(x)\land Q(x))$ 则强得多；存在量词通常接合取，$\exists x(P(x)\land Q(x))$ 表示“有的 $P$ 是 $Q$”，若写成 $\exists x(P(x)\to Q(x))$，只要域中有一个不是 $P$ 的对象就为真。“没有 $P$ 是 $Q$”可译为 $\forall x(P(x)\to\neg Q(x))$ 或 $\neg\exists x(P(x)\land Q(x))$。

多个量词的顺序至关重要：$\forall x\exists yL(x,y)$ 说“每个人都被某个人爱”（所爱者可以因人而异），$\exists y\forall xL(x,y)$ 说“有某个人被所有人爱”（同一个人）；后者要求同一个对象被所有人爱，强于前者，反之不然。

常见结构也有固定译法：“只有 $P$ 才 $Q$”与“$Q$ only if $P$”同义，译为 $Q\to P$；“除非 $P$，$Q$”译为 $\neg P\to Q$，也可写作 $P\lor Q$；“有的 $P$ 不是 $Q$”译为 $\exists x(P(x)\land\neg Q(x))$。这些对应与 TFL 中的规则一致，只是把句字母换成了带变元的谓词公式。

## 2. 解释与模型

句子真假不再只由句字母的指派决定，还需要说明名称与谓词在域中指称什么。

!!! abstract "定义 2.1（解释、满足与量词的真值条件）"
    一个**解释**（interpretation），也称**模型**（model）或**结构**（structure），由三部分组成：

    1. 一个非空的**域**（domain）；
    2. 每个名称所指称的域中对象；
    3. 每个 $n$ 元谓词（$=$ 除外）的**外延**（extension），即域中 $n$ 元组的集合，表示该谓词对哪些对象按顺序成立。

    $=$ 的含义固定为同一性：每个对象只等于自身。设 $I$ 是一个解释，$A(x)$ 是自由变量只有 $x$ 的公式，$c$ 是不在 $A(x)$ 中出现的新名称，$d$ 是 $I$ 的域中对象。记 $I[d/c]$ 为把 $c$ 指派给 $d$、其余与 $I$ 相同的解释，称 $d$ **满足**（satisfies）$A(x)$，当且仅当 $A(c)$ 在 $I[d/c]$ 中真。于是 $\forall xA(x)$ 在 $I$ 中真当且仅当域中每个对象都满足 $A(x)$；$\exists xA(x)$ 在 $I$ 中真当且仅当至少一个对象满足 $A(x)$。原子句 $R(a_1,\dots,a_n)$ 真，当且仅当各名称所指对象按顺序属于 $R$ 的外延；$a=b$ 真当且仅当两名称指称同一对象；$\bot$ 恒假。联结词的真值条件与 TFL 完全相同。

量词的真值不能只靠“已命名的对象”定义：域中可能有许多对象没有名称，因此必须借助 $I[d/c]$ 量化到全部对象。要推翻 $\forall xA(x)$，只需在域中找出一个不满足 $A(x)$ 的对象。

若域恰有对象 $d_1,\dots,d_n$ 且新名称 $c_i$ 分别指称它们，则 $\forall xA(x)$ 在 $I$ 中真当且仅当 $A(c_1)\land\cdots\land A(c_n)$ 真，$\exists xA(x)$ 在 $I$ 中真当且仅当 $A(c_1)\lor\cdots\lor A(c_n)$ 真。这给出量词的直观，但只在有限域上成立；无限域无法这样展开，这也是 FOL 不能用真值表判定语义的原因。

解释通常写成清单：先写“域：……”，再列出名称指称与谓词外延；例如域取 $\{1,2,3\}$、$R(x,y)$ 的外延取 $\{\langle 1,2\rangle,\langle 2,3\rangle\}$，就确定了一个解释。做题时应把域、名称与谓词外延写全，否则无法判断句子的真假。

## 3. FOL 的语义概念

在解释的基础上，可以定义句子在一切解释下如何，以及**前提**（premise）与**结论**（conclusion）之间的语义关系。

!!! abstract "定义 3.1（有效性、语义蕴涵、逻辑等价与可满足）"
    设 $A,B,A_1,\dots,A_n,C$ 是 FOL 句子：

    - **有效式**（valid formula）：$A$ 在一切解释中真，记 $\models A$；
    - **矛盾式**（contradiction）：$A$ 在一切解释中假；
    - **可满足**（satisfiable）：存在解释使 $A$ 真；
    - **语义蕴涵**（semantically entail）：不存在解释使所有 $A_i$ 真而 $C$ 假，记 $A_1,\dots,A_n\models C$，此时**论证**（argument）$A_1,\dots,A_n\therefore C$ **有效**（valid）；
    - **逻辑等价**（logically equivalent）：$A,B$ 在每一解释下真值相同，记 $A\equiv B$；
    - **联合可满足**（jointly satisfiable）：存在解释使 $A_1,\dots,A_n$ 全真。

与 TFL 不同，FOL 没有真值表：域的选择、名称的指称与谓词的外延都有无穷多种组合，因此“在一切解释中真”不能靠穷举验证。要证明论证无效（invalid），给出一个**反例解释**（counter-interpretation）即可；要证明论证有效，则必须对任意解释进行论证。这一不对称决定了 FOL 中语义判定与语法证明的分工：前者靠构造模型，后者靠自然演绎。

构造反例解释的一般步骤是：先读结论，确定它在什么条件下为假；再据此选择尽量小的域与谓词外延；最后核对每个前提在该解释中为真。例如要推翻 $\forall x(P(x)\to Q(x))\models\exists xP(x)$，只需取域 $\{1\}$，令 $P$ 与 $Q$ 的外延都为空：前提真而结论假。

!!! abstract "命题 3.1（量词否定的对偶）"
    设 $A(x)$ 是自由变量只有 $x$ 的公式，则 $\neg\forall xA(x)$ 与 $\exists x\neg A(x)$ 等价，$\neg\exists xA(x)$ 与 $\forall x\neg A(x)$ 等价。

??? note "证明"
    **要证**：在任意解释 $I$ 下，两对句子分别具有相同的真值。
    **已知**：$I$ 的域非空；$A(x)$ 的自由变量只有 $x$；$c$ 是不出现在 $A(x)$ 中的新名称。

    **第一步**：$\neg\forall xA(x)$ 在 $I$ 中真，当且仅当 $\forall xA(x)$ 在 $I$ 中假；而全称句假当且仅当域中存在对象 $d$ 不满足 $A(x)$，即 $A(c)$ 在 $I[d/c]$ 中假。**第二步**：$A(c)$ 在 $I[d/c]$ 中假当且仅当 $\neg A(c)$ 在 $I[d/c]$ 中真，即 $d$ 满足 $\neg A(x)$，这正是 $\exists x\neg A(x)$ 在 $I$ 中真的条件。**第三步**：由 $\neg$ 的真值条件，双重否定不改真值。把第一式中的 $A$ 取作 $\neg B$（$B$ 的自由变量也只有 $x$），得 $\neg\forall x\neg B(x)$ 等价于 $\exists xB(x)$；两端同时否定并消去双重否定，得 $\forall x\neg B(x)$ 等价于 $\neg\exists xB(x)$，即第二对偶式。

    **结论**：两对对偶式在一切解释中成立，故等价。$\square$

## 4. TFL 的自然演绎

自然演绎把“从前提推出结论”形式化为逐行推理：每条规则只作用于公式最外层的联结词或量词，因此证明可以逐行机械检查。$\vdash$ 是语法概念（存在证明），$\models$ 是语义概念（在一切解释下保真）；本页分别使用这两套记号，不讨论它们的联系。

!!! abstract "定义 4.1（证明与 TFL 的基本规则）"
    **证明**（proof）是带行号的句子序列：每行或为**前提**（premise，PR）、或为临时**假设**（assumption，AS），或由前面若干行按规则得到并注明规则与行号。以假设开头的子证明结束后，该假设被**解除**（discharge），结论只依赖剩余前提。若存在以 $A_1,\dots,A_n$ 为全部未解除假设、以 $C$ 为末行的证明，则记 $A_1,\dots,A_n\vdash C$。

    TFL 的基本规则按联结词分组，括号内为规则缩写：

    - **重复**（R）：从 $A$ 得 $A$；
    - **合取**：从 $A,B$ 得 $A\land B$（$\land$I），从 $A\land B$ 得 $A$ 或 $B$（$\land$E）；
    - **条件**：从 $A\to B$ 与 $A$ 得 $B$（$\to$E）；若从假设 $A$ 推出 $B$，则解除 $A$ 得 $A\to B$（$\to$I）；
    - **析取**：从 $A$ 得 $A\lor B$ 或 $B\lor A$（$\lor$I）；若从 $A\lor B$ 及分别以 $A$、$B$ 为假设推出 $C$ 的两个子证明得 $C$，则解除这两个假设（$\lor$E）；
    - **双条件**：若分别以 $A$、$B$ 为假设证得 $B$、$A$，则解除两假设得 $A\leftrightarrow B$（$\leftrightarrow$I）；从 $A\leftrightarrow B$ 与 $A$ 得 $B$，从 $A\leftrightarrow B$ 与 $B$ 得 $A$（$\leftrightarrow$E）；
    - **否定**：从 $A$ 与 $\neg A$ 得 $\bot$（$\neg$E）；若从假设 $A$ 推出 $\bot$，则解除 $A$ 得 $\neg A$（$\neg$I）。

析取三段论（DS）、拒取式（MT）、排中律（TND）、间接证明（IP）与爆炸（X）是派生规则，为缩短证明而使用；其中 IP 从假设 $\neg A$ 推出 $\bot$ 得 $A$，X 从 $\bot$ 得任意 $B$。$\bot$ 读作“矛盾”，在语义上恒假。

!!! abstract "命题 4.1（爆炸规则与语义蕴涵一致）"
    对任意 FOL 句子 $B$，$\bot\models B$。

??? note "证明"
    **要证**：不存在使 $\bot$ 真而 $B$ 假的解释。
    **已知**：$\bot$ 在一切解释中假；FOL 的语义蕴涵要求排除“前提真、结论假”的解释。

    **第一步**：按定义 2.1，$\bot$ 在任意解释中恒假，故使 $\bot$ 真的解释一个也没有。**第二步**：因此不存在使前提 $\bot$ 真而结论 $B$ 假的解释；按定义 3.1，$\bot\models B$。

    **结论**：爆炸规则与语义蕴涵的定义一致。$\square$

证明的构造有固定顺序：从结论倒推，优先使用 $\to$I、$\neg$I、$\leftrightarrow$I 与 $\land$I；再从前提正推，使用 $\land$E、$\to$E 与 $\lor$E；最后才尝试 $\lor$I、$\neg$E 等需要“猜”的规则。每一步都要检查被解除的假设确实已关闭，子证明结束后不能残留未解除假设。

## 5. 量词规则与证明策略

联结词规则之外，量词规则还需要管理名称：全称量词消去可以用任何名称，而全称引入与存在消去必须使用“新名”。

!!! abstract "定义 5.1（量词的基本规则）"
    记 $A(x)$ 为自由变量只有 $x$ 的公式，$c$ 为名称：

    - **全称消去**（$\forall$E）：从 $\forall xA(x)$ 得任意替换实例 $A(c)$，即把 $A(x)$ 中 $x$ 的每个自由出现都换成 $c$；
    - **全称引入**（$\forall$I）：若在某个名称 $c$ 处证得 $A(c)$，且 $c$ 不出现在任何前提或未解除假设中，则得 $\forall xA(x)$；
    - **存在引入**（$\exists$I）：从 $A(c)$ 得 $\exists xA(x)$，其中用 $x$ 替换 $A(c)$ 中 $c$ 的部分或全部出现，替换后新引入的 $x$ 不得落入 $A(c)$ 中已有的 $\forall x$ 或 $\exists x$ 的辖域；
    - **存在消去**（$\exists$E）：从 $\exists xA(x)$ 出发，在子证明中以 $A(c)$ 为假设推出 $B$；若 $c$ 不出现在 $\exists xA(x)$、$B$ 及任何更早的未解除假设中，则解除该假设得 $B$。

由命题 3.1，**量词转换**（conversion of quantifiers，CQ）可作为派生规则：$\neg\forall xA(x)$ 与 $\exists x\neg A(x)$ 可互相替换，$\neg\exists xA(x)$ 与 $\forall x\neg A(x)$ 可互相替换。反复使用可以把量词移到句首，得到**前束范式**（prenex normal form）。

量词证明在联结词策略上增加名称管理：目标为 $\forall xA(x)$ 时，选一个全新名称 $c$，把 $A(c)$ 作为新目标，证得后用 $\forall$I；目标为 $\exists xA(x)$ 时，寻找见证 $c$（通常是已出现的名称），证得 $A(c)$ 后用 $\exists$I，这一步应尽量最后做。手头有 $\exists xA(x)$ 时，开子证明、用全新名称假设 $A(c)$，在其中推出目标 $B$，再用 $\exists$E；手头有 $\forall xA(x)$ 时，对有用的名称做 $\forall$E，通常也放在最后。总体顺序仍是先倒推（引入规则，含 $\forall$I），再正推（消去规则，含 $\land$E、$\to$E、$\lor$E、$\exists$E），最后才用 $\forall$E 与 $\exists$I。

$\forall$E 只能在全称量词是主运算符时使用，从 $(\forall xB(x))\to B(k)$ 不能推出 $B(b)\to B(k)$；$\exists$I 不能把名称替换到已被其他量词约束的位置，否则会从 $\forall xL(a,x)$ 错误地得到 $\exists x\forall xL(x,x)$。前者是作用域混淆，后者是变量捕获。

!!! abstract "命题 5.1（新名限制不可省略）"
    若取消 $\forall$I 的新名限制，系统能“证明”无效论证 $\forall xL(x,k)\therefore\forall xL(x,x)$；若取消 $\exists$E 的新名限制，系统能“证明”无效论证 $P(b),\exists x\neg P(x)\therefore P(b)\land\neg P(b)$。

??? note "证明"
    **要证**：上述两个论证都无效，即各自存在一个反例解释。
    **已知**：解释由域、名称指称与谓词外延组成；“有效”要求在一切解释中前提真则结论真。

    **第一步**：取域 $\{Kylie, Tim\}$，$k$ 指称 Kylie，$L(x,y)$ 的外延为 $\{\langle Kylie,Kylie\rangle,\langle Tim,Kylie\rangle\}$。两人都爱 Kylie，故 $\forall xL(x,k)$ 真；但 Tim 不爱 Tim，故 $\forall xL(x,x)$ 假。若忽略新名限制、凭 $L(k,k)$ 做全称概括（$k$ 出现在前提 $\forall xL(x,k)$ 中），就会推出假结论。
    **第二步**：取域 $\{Tim, Sue\}$，$b$ 指称 Tim，一元谓词 $P(x)$ 的外延为 $\{Tim\}$。于是 $P(b)$ 真，$\exists x\neg P(x)$ 真；但 $P(b)\land\neg P(b)$ 恒假。若忽略新名限制、用已出现在前提 $P(b)$ 中的 $b$ 作 $\exists$E 的实例名，就会推出矛盾。

    **结论**：两个反例解释分别说明 $\forall$I 与 $\exists$E 的新名限制不可省略。$\square$

## 例题

!!! example "例 1（多重量词的顺序）"
    用符号化键“域：人；$L(x,y)$：$x$ 喜欢 $y$”，符号化：(1) 每个人都喜欢某个人；(2) 某个人被所有人喜欢。并判断 (1) 是否蕴涵 (2)。

??? note "解答"
    **符号化**：(1) $\forall x\exists yL(x,y)$；(2) $\exists y\forall xL(x,y)$，这里两个量词的顺序不可交换。

    **判定**：(1) 不蕴涵 (2)。取域 $\{Ann,Bob\}$，令 $L(x,y)$ 的外延为 $\{\langle Ann,Bob\rangle,\langle Bob,Ann\rangle\}$，即 Ann 喜欢 Bob、Bob 喜欢 Ann。此时 $\forall x\exists yL(x,y)$ 真：Ann 的见证是 Bob，Bob 的见证是 Ann。但 $\exists y\forall xL(x,y)$ 假：$y=Ann$ 时 Ann 不喜欢 Ann，$y=Bob$ 时 Bob 不喜欢 Bob。故 (1) 不蕴涵 (2)，(2) 才是更强的断言。

!!! example "例 2（量词自然演绎）"
    证明 $\forall x(F(x)\to G(x)),\exists xF(x)\vdash\exists xG(x)$，并说明所选的名称为何合法。

??? note "解答"
    证明如下：

    1. $\forall x(F(x)\to G(x))$（PR）
    2. $\exists xF(x)$（PR）
    3. $F(a)$（AS）
    4. $F(a)\to G(a)$（$\forall$E 1）
    5. $G(a)$（$\to$E 4, 3）
    6. $\exists xG(x)$（$\exists$I 5）
    7. $\exists xG(x)$（$\exists$E 2, 3–6）

    第 3 行以新名 $a$ 假设 $F(a)$；$a$ 不出现在前提 1、2 中，也不出现在结论 $\exists xG(x)$ 中，故第 7 行用 $\exists$E 消去子证明合法。若 $a$ 已出现在前提中，结论就只对那个特定对象成立，不能推广。

!!! example "例 3（用解释判定无效）"
    判断以下论证是否有效，并给出反例解释：

    (a) $\exists xP(x)\land\exists xQ(x)\therefore\exists x(P(x)\land Q(x))$；(b) $\forall x(P(x)\lor Q(x))\therefore\forall xP(x)\lor\forall xQ(x)$。

??? note "解答"
    **判定**：两个论证都无效。

    对 (a)，取域 $\{1,2\}$，$P(x)$ 的外延为 $\{1\}$，$Q(x)$ 的外延为 $\{2\}$：确实有 $P$ 也有 $Q$，但没有对象同时是 $P$ 和 $Q$，故前提真而结论假。

    对 (b)，取同一解释：$\forall x(P(x)\lor Q(x))$ 真（1 是 $P$，2 是 $Q$），而 $\forall xP(x)$ 假且 $\forall xQ(x)$ 假，故结论的析取为假。

## 习题

1. 用符号化键“域：学生与书；$S(x)$：$x$ 是学生；$B(x)$：$x$ 是书；$R(x,y)$：$x$ 读 $y$”，符号化“每个学生都读某本书”与“有的书被所有学生读”，并判断前者是否蕴涵后者。
2. 证明 $\forall x(A(x)\to B(x)),\forall x(B(x)\to C(x))\vdash\forall x(A(x)\to C(x))$。
3. 用解释说明 $\forall x\exists yR(x,y)\to\exists y\forall xR(x,y)$ 不是有效式。

??? note "习题答案"
    **1.** 前者为 $\forall x(S(x)\to\exists y(B(y)\land R(x,y)))$，后者为 $\exists y(B(y)\land\forall x(S(x)\to R(x,y)))$。前者不蕴涵后者：取域 $\{s_1,s_2,b_1,b_2\}$，$S$ 的外延为 $\{s_1,s_2\}$，$B$ 的外延为 $\{b_1,b_2\}$，$R$ 的外延为 $\{\langle s_1,b_1\rangle,\langle s_2,b_2\rangle\}$。每个学生都读了书，但没有一本书被所有学生同时读，故后者假。

    **2.** 证明如下：

    1. $\forall x(A(x)\to B(x))$（PR）
    2. $\forall x(B(x)\to C(x))$（PR）
    3. $A(a)$（AS）
    4. $A(a)\to B(a)$（$\forall$E 1）
    5. $B(a)$（$\to$E 4, 3）
    6. $B(a)\to C(a)$（$\forall$E 2）
    7. $C(a)$（$\to$E 6, 5）
    8. $A(a)\to C(a)$（$\to$I 3–7）
    9. $\forall x(A(x)\to C(x))$（$\forall$I 8）

    第 8 行解除假设 3 后，$a$ 未出现在前提或未解除假设中，故第 9 行的全称引入合法。

    **3.** 取域 $\{1,2\}$，$R(x,y)$ 的外延为 $\{\langle 1,2\rangle,\langle 2,1\rangle\}$。此时 $\forall x\exists yR(x,y)$ 真（各自喜欢对方），但 $\exists y\forall xR(x,y)$ 假（无人被两人都喜欢），故蕴涵式本身为假，不是有效式。

## 相关页面

- 先修：[真值函数逻辑](tfl.md)
- 后续：[形式算术与递归函数](../logic/formal-arithmetic.md)、[不完备性定理](../logic/incompleteness.md)
- 同区：[形式逻辑](index.md)
- 对照：[命题演算](../logic/propositional.md)、[谓词演算](../logic/predicate.md)
- 基础：[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)
