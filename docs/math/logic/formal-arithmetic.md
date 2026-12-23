# 形式算术与递归函数

谓词演算 $\mathrm{K}$ 只规定推理形式，本身不提供算术对象。本页在 $\mathrm{K}$ 中加入等词与算术公理，得到形式算术 $\mathrm{KN}$；再定义 $\mathrm{KN}$ 中的可表示性，证明递归函数都可表示，并在 $\mathrm{KN}$ 无矛盾时证明可表示函数都是递归函数；最后用 Gödel 编码把公式与证明变成自然数，使语法性质成为递归关系。这些结果把“形式系统”与“可计算性”接在一起，是[不完备性定理](incompleteness.md) 自指构造的技术前提。

!!! tip "前置与后续"
    前置：[谓词演算](predicate.md)（$\mathrm{K}$ 的公理、解释与语义、演绎定理）、[预备知识：集合、Peano 公理与可数集](preliminaries.md)（Peano 公理与可数性）。后续：[递归论：递归函数与可计算性](recursion-theory.md)（递归关系、递归可枚举集与 Turing 机）、[不完备性定理](incompleteness.md)（可证性谓词与自指）。

本页与[递归论：递归函数与可计算性](recursion-theory.md) 分工：可表示性的定义与两条定理的完整证明在本页（定义 3.1、定理 5.1、定理 5.2），递归函数的生成与过程值递归也在本页（定义 4.1、定理 6.2）；递归论页只复述可表示性的结论并交叉引用，重点展开递归关系、递归可枚举集、算术层级与 Turing 机。

## 1. 带等词的谓词演算

$\mathrm{K}$ 的语言不能直接表达“两个个体相同”。加入等词后得到 $\mathrm{K}_=$；它既是形式算术的语言基础，也使系统内部能书写数字等式。本页沿用[谓词演算](predicate.md) 定义 1.2 的缩写：$\exists xA:=\neg\forall x\neg A$，$A\lor B:=\neg A\to B$，$A\land B:=\neg(A\to\neg B)$，$A\leftrightarrow B:=(A\to B)\land(B\to A)$。

!!! abstract "定义 1.1（等词公理与 $\mathrm{K}_=$）"
    $\mathrm{K}_=$ 的语言在 $\mathrm{K}$ 的语言上增加二元谓词符号 $\approx$，写成 $t_1\approx t_2$。对任意 $n\ge1$、项 $t,t_1,\dots,t_n,u$、$1\le k\le n$ 与 $n$ 元函数符号 $f^n_i$、$n$ 元谓词符号 $P^n_i$（$P^n_i$ 也允许取 $\approx$），下列公式称为**等词公理模式**：

    - (E1) $t\approx t$；
    - (E2) $t_k\approx u\to\bigl(f^n_i(t_1,\dots,t_k,\dots,t_n)\approx f^n_i(t_1,\dots,u,\dots,t_n)\bigr)$；
    - (E3) $t_k\approx u\to\bigl(P^n_i(t_1,\dots,t_k,\dots,t_n)\to P^n_i(t_1,\dots,u,\dots,t_n)\bigr)$。

    全部等词公理实例组成集合 $E$。$\mathrm{K}_=$ 的公理由 $\mathrm{K}$ 的全部公理模式连同 $E$ 组成，推理规则仍为 MP 与 Gen。若解释中 $\approx$ 恰为论域上的相等，则所有等词公理恒真，称该解释为**正规解释**；等词公理本身不强迫 $\approx$ 是相等。

!!! abstract "定理 1.2（等词替换）"
    对任意项 $s,t$ 与公式 $A$，若 $A'$ 由 $A$ 把若干处 $s$ 替换为 $t$ 所得，则 $\vdash_{\mathrm{K}_=}s\approx t\to(A\to A')$。

??? note "证明"
    **要证**：记 $H:=s\approx t$，对 $A$ 的结构同时证明 $H\vdash A\to A'$ 与 $H\vdash A'\to A$，最后用演绎定理去掉 $H$。

    **已知**：定义 1.1 的 (E1)–(E3)；[谓词演算](predicate.md) 定义 1.3（换名）、定义 2.1（(K1)–(K5)、MP、Gen）与定理 4.1（演绎定理）；[命题演算](propositional.md) 的重言式。

    **第一步（项与原子公式）**：由 (E1)(E2) 对项 $u$ 归纳，得：若 $u'$ 由 $u$ 把若干处 $s$ 替换为 $t$ 所得，则 $H\vdash u\approx u'$。对原子公式 $P^n_i(u_1,\dots,u_n)$，由 (E3) 与这些项等式得两个方向的蕴含；等号原子是 $P^2_i$ 取 $\approx$ 的情形。多处替换用 (K1)(K2) 拼接。

    **第二步（联结词与量词）**：$\neg$ 与 $\to$ 情形用归纳假设、[命题演算](propositional.md) 的重言式（如假言易位、三段论）与 MP 得到。$\forall$ 情形先把约束变元换名成不在该公式与 $s,t$ 中出现的新变元，再用 (K4)(K5) 与 Gen；Gen 只作用于新变元，故不对 $H$ 的自由变元使用 Gen。

    **第三步（脱去假设）**：由前两步得 $H\vdash A\to A'$。由演绎定理（上述证明未对 $H$ 的自由变元使用 Gen）得 $\vdash_{\mathrm{K}_=}s\approx t\to(A\to A')$。

    **结论**：$\vdash_{\mathrm{K}_=}s\approx t\to(A\to A')$ 成立。$\square$

## 2. 形式算术 $\mathrm{KN}$

在 $\mathrm{K}_=$ 中加入算术专有符号与公理，就得到能讨论具体数字、并形式化归纳原理的形式算术；它把[预备知识：集合、Peano 公理与可数集](preliminaries.md) 中的 Peano 公理搬进一阶语言。

!!! abstract "定义 2.1（形式算术 $\mathrm{KN}$ 与标准模型）"
    $\mathrm{KN}$ 的语言只含常元 $\mathbf{0}$、一元函数符号 $S$（后继）、二元函数符号 $+$ 与 $\cdot$，以及等词 $\approx$（以下写作 $=$）；没有其他非逻辑符号。记 $\overline{n}=\underbrace{S\cdots S}_{n}\mathbf{0}$，并记 $\overline{\vec n}=(\overline{n_1},\dots,\overline{n_k})$。

    $\mathrm{KN}$ 的公理由 $\mathrm{K}_=$ 的全部公理与下列各条组成：

    - (N1) $\forall x\,Sx\neq\mathbf{0}$；(N2) $\forall x\forall y\,(Sx=Sy\to x=y)$；
    - (N3) $\forall x\,x+\mathbf{0}=x$；(N4) $\forall x\forall y\,(x+Sy=S(x+y))$；
    - (N5) $\forall x\,x\cdot\mathbf{0}=\mathbf{0}$；(N6) $\forall x\forall y\,(x\cdot Sy=x\cdot y+x)$；
    - (N7) **归纳模式**：$A(\mathbf{0})\to\bigl(\forall x(A(x)\to A(Sx))\to\forall xA(x)\bigr)$，其中 $A(x)$ 是任意公式。

    这里 $Sx\neq\mathbf{0}$ 是 $\neg(Sx=\mathbf{0})$ 的缩写，$x\cdot y+x$ 理解为 $(x\cdot y)+x$；推理规则仍为 MP 与 Gen。把 $\mathbf{0},S,+,\cdot$ 分别解释为通常的自然数 $0$、后继、加法与乘法，并把 $\approx$ 解释为相等，所得解释称为**标准模型**（standard model）。

(N7) 必须写成公理模式，因为它要对每个公式 $A$ 成立，而“对每个公式”是元语言的说法。$\mathrm{KN}$ 还有含非标准个体的非标准模型；标准模型的真值与 $\mathrm{KN}$ 的可证性必须分开陈述，其边界见[不完备性定理](incompleteness.md)。

## 3. 可表示函数与关系

可表示性把“$\mathrm{KN}$ 能证明某个具体数字等式”与元语言中的“函数能计算”联系起来：它谈的是 $\vdash$，不是标准模型中的真值。

!!! abstract "定义 3.1（可表示函数与可表示关系）"
    记 $\vec n=(n_1,\dots,n_k)$、$\vec x=(x_1,\dots,x_k)$。设 $f:\mathbb{N}^k\to\mathbb{N}$ 是处处有定义的函数。若存在公式 $A(x_1,\dots,x_k,y)$，使对任意 $n_1,\dots,n_k\in\mathbb{N}$ 都有

    $$\mathrm{KN}\vdash\forall y\Bigl(A(\overline{n_1},\dots,\overline{n_k},y)\leftrightarrow y=\overline{f(n_1,\dots,n_k)}\Bigr),$$

    则称 $f$ 在 $\mathrm{KN}$ 中**可表示**（representable），$A$ 称为它的表示公式。

    设 $R\subseteq\mathbb{N}^k$。若存在公式 $A(x_1,\dots,x_k)$，使 $R(n_1,\dots,n_k)$ 成立时 $\mathrm{KN}\vdash A(\overline{n_1},\dots,\overline{n_k})$，不成立时 $\mathrm{KN}\vdash\neg A(\overline{n_1},\dots,\overline{n_k})$，则称 $R$ 在 $\mathrm{KN}$ 中**可表示**。

定义 3.1 的 $\forall y$ 等价式要求输出值在 $\mathrm{KN}$ 中可证且唯一：仅证明 $A(\overline{\vec n},\overline{f(\vec n)})$ 不能排除系统对另一个值也证明 $A$；关系情形还要求能证明否定。可表示不是“可计算”的同义词：前者是 $\mathrm{KN}$ 内部的语法性质，后者是元语言层面的可计算性，两者的重合由定理 5.1 与定理 5.2 给出。

## 4. 递归函数与 $\mu$ 算子

能行可计算的函数类由三个初始函数与三种生成运算给出；$\mu$ 算子还会引入部分函数。

!!! abstract "定义 4.1（递归函数）"
    下列函数称为**初始函数**：零函数 $Z(n)=0$；后继函数 $S(n)=n+1$；投影 $P^k_i(n_1,\dots,n_k)=n_i$（$1\le i\le k$）。

    由初始函数出发，经有限次使用下列三种运算得到的函数称为**递归函数**（recursive function）；除此之外没有别的递归函数。

    1. **复合**：$h(\vec n)=f\bigl(g_1(\vec n),\dots,g_m(\vec n)\bigr)$；
    2. **原始递归**：$h(\vec n,0)=f(\vec n)$，$h(\vec n,k+1)=g\bigl(\vec n,k,h(\vec n,k)\bigr)$；
    3. **$\mu$ 算子**：$h(\vec n)=\mu y\,R(\vec n,y)$，即最小的 $y$ 使 $R(\vec n,y)$ 成立；若不存在这样的 $y$，则 $h(\vec n)$ 无定义。

    只用复合与原始递归得到的函数称为**原始递归函数**（primitive recursive function），它们都是全函数；使用 $\mu$ 算子后得到的一般是部分函数。关系 $R\subseteq\mathbb{N}^k$ 的**特征函数** $\chi_R$ 在 $R$ 成立时取 $1$、否则取 $0$；若 $\chi_R$ 递归，称 $R$ 为**递归关系**，一元情形称为**递归集**。

!!! abstract "定义 4.2（有限序列编码）"
    设 $p_0=2,p_1=3,\dots$ 为素数序列（$p_k$ 是第 $k+1$ 个素数）。对有限序列 $a_0,\dots,a_{k-1}$，定义

    $$\langle a_0,\dots,a_{k-1}\rangle=\prod_{i=0}^{k-1}p_i^{a_i+1},$$

    空序列编码为 $1$。由算术基本定理，一个正整数至多编码一个有限序列；解码与第 $i$ 项取值可由有界试除完成，因而是原始递归的。

!!! example "例 4.1（μ 算子的全函数情形）"
    用 $\mu$ 算子表示 $h(n)=\lfloor\sqrt n\rfloor$，并说明该搜索为何终止。

??? note "解答"
    加法与乘法都可由对第二变元原始递归定义，故是原始递归函数。先取 $g(n,y)=(y+1)^2$，再令

    $$h(n)=\mu y\,\bigl(g(n,y)>n\bigr).$$

    对每个 $n$，$y=n$ 时 $(n+1)^2>n$，故搜索总有结果；最小值正是 $\lfloor\sqrt n\rfloor$，因为 $\lfloor\sqrt n\rfloor^2\le n<\bigl(\lfloor\sqrt n\rfloor+1\bigr)^2$。这里搜索有界（$y\le n$），所以 $h$ 其实仍是原始递归函数；本例演示的是 $\mu$ 算子的全函数用法。$\square$

## 5. 可表示性两定理

第 3 节的可表示性与第 4 节的递归函数在此重合：在 $\mathrm{KN}$ 无矛盾时，可表示的全函数类恰是递归函数类。

!!! abstract "定理 5.1（递归函数都可表示）"
    每个处处有定义的递归函数都在 $\mathrm{KN}$ 中可表示；每个递归关系也在 $\mathrm{KN}$ 中可表示。

??? note "证明"
    **要证**：对定义 4.1 的生成过程作归纳，为每个递归函数造出定义 3.1 的表示公式；递归关系的情形相同。

    **已知**：定义 3.1、4.1、4.2、定理 1.2；(N1)–(N7)；[谓词演算](predicate.md) 定义 2.1 的 (K4)(K5) 与 Gen；[命题演算](propositional.md) 的重言式。

    **第一步（初始函数）**：零函数取 $A(x,y):=(y=\mathbf{0})$，后继函数取 $A(x,y):=(y=Sx)$，投影取 $A(\vec x,y):=(y=x_i)$。由数字的定义，定义 3.1 中的等价式化为 $y=\overline{f(\vec n)}\leftrightarrow y=\overline{f(\vec n)}$。

    **第二步（复合）**：若 $f(\vec n)=h\bigl(g_1(\vec n),\dots,g_m(\vec n)\bigr)$，设 $g_i,h$ 的表示公式为 $A_{g_i},A_h$，取

    $$A(\vec x,y):=\exists y_1\cdots\exists y_m\Bigl(A_{g_1}(\vec x,y_1)\land\cdots\land A_{g_m}(\vec x,y_m)\land A_h(y_1,\dots,y_m,y)\Bigr).$$

    正向由各 $A_{g_i}$ 的 $\forall y_i$ 等价式取出见证，反向令 $y_i:=\overline{g_i(\vec n)}$，再用定理 1.2 代入等式。

    **第三步（原始递归）**：设 $f(\vec n,0)=u(\vec n)$、$f(\vec n,k+1)=v\bigl(\vec n,k,f(\vec n,k)\bigr)$，$u,v$ 已可表示，表示公式分别为 $A_u,A_v$。取 $A(\vec x,x,y)$ 为：存在 $w$ 按定义 4.2 编码序列 $z_0,\dots,z_x$，使 $A_u(\vec x,z_0)$、每个 $i<x$ 有 $A_v(\vec x,i,z_i,z_{i+1})$、且 $z_x=y$；这里 $z<y$ 是 $\exists r\,(z+Sr=y)$ 的缩写。对 $x$ 用 (N7) 归纳可证这样的序列存在且唯一，于是 $A$ 满足定义 3.1。

    **第四步（$\mu$ 算子）**：设 $R(\vec n,y)$ 由 $A_R$ 表示，且 $h(\vec n)=\mu y\,R(\vec n,y)$ 处处有定义；记 $m=h(\vec n)$。取

    $$A(\vec x,y):=A_R(\vec x,y)\land\forall z\bigl(z<y\to\neg A_R(\vec x,z)\bigr).$$

    由 $R$ 的可表示性，$A_R(\vec n,\overline m)$ 与每个 $z<m$ 的 $\neg A_R(\vec n,\overline z)$ 可证；再由 (N1)(N2)(N7) 的序性质合并，$A$ 在 $y=\overline m$ 时为真，在 $y<\overline m$ 与 $\overline m<y$ 时可证为假，故 $A$ 满足定义 3.1。

    **结论**：初始函数、复合、原始递归与 $\mu$ 算子四类均可表示；关系情形对特征函数 $\chi_R$ 的函数表示公式取 $y=\overline1$ 的实例即可。$\square$

!!! abstract "定理 5.2（可表示函数的递归性）"
    若 $\mathrm{KN}$ 无矛盾（即不存在公式 $C$ 使 $\mathrm{KN}\vdash C$ 且 $\mathrm{KN}\vdash\neg C$），且 $f:\mathbb{N}^k\to\mathbb{N}$ 在 $\mathrm{KN}$ 中可表示，则 $f$ 是递归函数。

??? note "证明"
    **要证**：在 $\mathrm{KN}$ 无矛盾的前提下，可表示的全函数是递归函数。

    **已知**：定义 3.1；假设 $\mathrm{KN}$ 无矛盾；$\mathrm{KN}$ 的证明是有限公式序列，按公理模式、MP 与 Gen 逐行核对即可。

    **第一步（把输出值变成搜索）**：设 $f$ 由 $A$ 表示。给定 $\vec n$，按总长度递增枚举一切有序对 $(m,\pi)$，其中 $m\in\mathbb{N}$、$\pi$ 是有限公式序列，并检查 $\pi$ 是否为末项 $A(\overline{\vec n},\overline m)$ 的证明。由定义 3.1，$m=f(\vec n)$ 时会找到这样的证明，故搜索终止。

    **第二步（唯一性）**：若搜索找到 $m$，则 $\mathrm{KN}\vdash A(\overline{\vec n},\overline m)$。若 $m\ne f(\vec n)$，则由 (N1)(N2) 归纳可得：当 $a\ne b$ 时 $\mathrm{KN}\vdash\overline a\ne\overline b$，于是 $\mathrm{KN}\vdash\overline m\ne\overline{f(\vec n)}$；再由定义 3.1 的等价式得 $\mathrm{KN}\vdash\neg A(\overline{\vec n},\overline m)$，与 $\mathrm{KN}$ 无矛盾冲突。故必有 $m=f(\vec n)$。

    **第三步（递归性）**：上述枚举与核对只涉及有限符号串，重复执行即可算出 $f(\vec n)$，故 $f$ 是递归函数。

    **结论**：与定理 5.1 合起来，在 $\mathrm{KN}$ 无矛盾的条件下，可表示的全函数类与递归函数类重合。$\square$

## 6. Gödel 编码与语法集的递归性

把符号串编码成自然数后，关于公式与证明的语法性质就成为自然数上的关系；这是自指论证把“证明”算术化的入口。

!!! abstract "定义 6.1（Gödel 编码）"
    给 $\mathrm{KN}$ 的每个符号指定一个正整数 $c(a)$，例如 $\mathbf{0}\mapsto1$、$S\mapsto2$、$=\mapsto3$、$+\mapsto4$、$\cdot\mapsto5$、变元 $x_i\mapsto7+2i$（$i=0,1,2,\dots$），其余符号各取与上述数不同的正整数。对符号串 $a_1\cdots a_k$，定义其 **Gödel 数**为

    $$\ulcorner a_1\cdots a_k\urcorner=\langle c(a_1),\dots,c(a_k)\rangle,$$

    其中 $\langle\cdot\rangle$ 是定义 4.2 的序列编码。公式 $A$ 的 Gödel 数记作 $\ulcorner A\urcorner$；证明（公式序列）的 Gödel 数同理。

!!! abstract "定理 6.1（唯一读法引理）"
    每个正整数至多是一个符号串的 Gödel 数；由 $\ulcorner A\urcorner$ 可以能行地恢复 $A$。进一步，“$n$ 是公式的 Gödel 数”与“$n$ 是证明的 Gödel 数”都是原始递归关系。

??? note "证明"
    **要证**：编码的唯一性、能行恢复与两个语法关系的原始递归性。

    **已知**：定义 6.1、定义 4.2（序列编码与算术基本定理）；[谓词演算](predicate.md) 定义 1.1、1.2（项与公式的生成规则）；定义 2.1（公理、MP 与 Gen）。

    **第一步（唯一性与恢复）**：若 $n$ 是符号串的编码，则其素因子分解的指数 $e_i=c(a_i)+1$ 唯一；由 $e_i\ge2$ 可判定第 $i$ 位有效，且 $c(a_i)=e_i-1$ 唯一确定符号 $a_i$。试除到余数为 $1$ 为止是有界循环，故可恢复该串。

    **第二步（语法关系）**：“是公式”按生成规则逐层检查；“是证明”对序列的每一项检查它是否为公理实例、由前面的某项经 Gen 得到或由前面的某两项经 MP 得到。两处都只用有界循环，故为原始递归关系。

    **结论**：每个正整数至多编码一个符号串且能恢复；“是公式”“是证明”都是原始递归关系。$\square$

!!! abstract "定理 6.2（过程值递归）"
    设 $h$ 是 $k+2$ 元递归函数。若 $f$ 满足（$\vec n\in\mathbb{N}^k$，$n\in\mathbb{N}$）

    $$f(\vec n,n)=h\bigl(\vec n,n,f^{\sharp}(\vec n,n)\bigr),\qquad f^{\sharp}(\vec n,n)=\prod_{x<n}p_x^{f(\vec n,x)},$$

    则 $f$ 是递归函数。

??? note "证明"
    **要证**：满足上述过程值递归条件的 $f$ 是递归函数。

    **已知**：$h$ 递归；定义 4.1 的三种运算；定义 4.2 的素数序列 $p_x$。

    **第一步（先算 $f^{\sharp}$）**：由 $f^{\sharp}(\vec n,0)=1$ 与 $f^{\sharp}(\vec n,n+1)=f^{\sharp}(\vec n,n)\cdot p_n^{h(\vec n,n,f^{\sharp}(\vec n,n))}$，对 $n$ 用原始递归（步函数调用 $h$）可算出 $f^{\sharp}$，故 $f^{\sharp}$ 递归。

    **第二步（回代得到 $f$）**：$f(\vec n,n)=h\bigl(\vec n,n,f^{\sharp}(\vec n,n)\bigr)$ 是递归函数的复合，故 $f$ 递归。

    **结论**：过程值递归可由通常的递归定义实现。$\square$

!!! abstract "定理 6.3（$\mathrm{KN}$ 的递归性质）"
    变元、项、公式与公理（$\mathrm{K}_=$ 的逻辑与等词公理、(N1)–(N7) 的实例）的 Gödel 数集，以及证明的 Gödel 数集，都是递归集。记 $\mathrm{num}(n)=\ulcorner\overline n\urcorner$，$\mathrm{sub}(m,i,n)$ 为把编码为 $m$ 的公式中变元 $x_i$ 的自由出现替换成数字 $\overline n$ 后所得公式的 Gödel 数（$m$ 不是公式时约定取 $0$）；则 $\mathrm{num}$、$\mathrm{sub}$ 是递归函数，$\mathrm{prf}(m,n)$（$m$ 编码一个末项为 $n$ 的证明）是递归关系。

??? note "证明"
    **要证**：上述语法集、$\mathrm{num}$、$\mathrm{sub}$ 与 $\mathrm{prf}$ 都是递归的。

    **已知**：定理 6.1、定义 6.1、定义 4.2、定义 2.1；[谓词演算](predicate.md) 定义 1.1、1.2 与定义 2.1。

    **第一步（词法层）**：由定理 6.1，给定 $n$ 先译码成符号串；按生成规则检查它是否为变元、项或公式，只需按串长作有界检查，故相应 Gödel 数集递归。

    **第二步（公理与替换）**：逻辑与等词公理模式、(N1)–(N7) 的实例判定是形状匹配，(K4)(K5) 的可代入与“$x$ 不自由”条件是有限符号串检查；故公理集递归。$\mathrm{num}$ 由 $n$ 构造数字项再编码；$\mathrm{sub}$ 译码、逐符号重写、重编码，都是有界过程，故二者递归。

    **第三步（证明关系）**：判定 $\mathrm{prf}(m,n)$ 只需译码 $m$ 的公式序列，逐项核对它是公理、由前面的某项经 Gen 得到或由前面的某两项经 MP 得到，并核对末项为 $n$；这些是按定理 6.1 的有界检查，故 $\mathrm{prf}$ 递归。

    **结论**：所列语法集都是递归集，$\mathrm{num}$、$\mathrm{sub}$ 是递归函数，$\mathrm{prf}$ 是递归关系。$\square$

递归集、递归可枚举集与算术层级的进一步展开见[递归论：递归函数与可计算性](recursion-theory.md)；由可证性谓词出发的自指论证见[不完备性定理](incompleteness.md)。

## 例题

!!! example "例 7.1（(N3) 与归纳模式）"
    说明为什么 $\forall x(x+\mathbf{0}=x)$ 由 (N3) 直接得到，而 $\forall x(\mathbf{0}+x=x)$ 需要 (N7)。

??? note "解答"
    $\forall x(x+\mathbf{0}=x)$ 就是 (N3)。对 $\forall x(\mathbf{0}+x=x)$ 用 (N7)，取 $A(x):=(\mathbf{0}+x=x)$：基础情形 $\mathbf{0}+\mathbf{0}=\mathbf{0}$ 由 (N3)；设 $\mathbf{0}+x=x$，则 $\mathbf{0}+Sx=S(\mathbf{0}+x)=Sx$（先用 (N4)，再用归纳假设与定理 1.2 的等词替换），故 $\forall x(\mathbf{0}+x=x)$。$\square$

!!! example "例 7.2（计算一个 Gödel 数）"
    按定义 6.1 的编号，计算 $\ulcorner S\mathbf{0}=\mathbf{0}\urcorner$，并说明如何由它恢复原符号串。

??? note "解答"
    取 $S\mapsto2$、$\mathbf{0}\mapsto1$、$=\mapsto3$。由定义 6.1 与定义 4.2，

    $$\ulcorner S\mathbf{0}=\mathbf{0}\urcorner=\langle2,1,3,1\rangle=2^{3}\cdot3^{2}\cdot5^{4}\cdot7^{2}=2205000.$$

    反过来，对 $2205000$ 作素因子分解得指数 $3,2,4,2$，各减 $1$ 得 $2,1,3,1$，查表恢复 $S,\mathbf{0},=,\mathbf{0}$。$\square$

## 习题

1. 用 (N3)(N4) 与定理 1.2 证明 $\mathrm{KN}\vdash\overline{2}+\overline{2}=\overline{4}$。
2. 等词公理本身并不强迫 $\approx$ 是相等。给一个 $\mathrm{K}_=$ 的解释，使 (E1)–(E3) 为真但 $\approx$ 不是论域上的相等。
3. 定理 5.2 的证明用到“搜索恰在 $m=f(\vec n)$ 时成功”。说明定义 3.1 中 $\forall y$ 的等价要求与无矛盾假设分别排除了什么失效情形。

??? note "习题答案"
    **1.** 由 (N4)，$\overline{2}+S\overline{1}=S(\overline{2}+\overline{1})$，$\overline{2}+S\mathbf{0}=S(\overline{2}+\mathbf{0})$；由 (N3)，$\overline{2}+\mathbf{0}=\overline{2}$。逐层回代并用定理 1.2 作等词替换，得 $\overline{2}+\overline{2}=S(S\overline{2})=\overline{4}$。$\square$

    **2.** 取论域 $D=\{0,1\}$，把 $\approx$ 与每个谓词符号都解释为恒真（$\approx$ 即 $D\times D$），把每个函数符号解释为恒取 $0$ 的 $n$ 元函数。则 (E1)–(E3) 均为真，但 $0\approx1$ 为真而 $0\neq1$，故 $\approx$ 不是相等。等词公理只要求 $\approx$ 与语言中的函数、谓词符号相容；正规解释才要求它等于论域上的相等。$\square$

    **3.** 定义 3.1 的 $\forall y$ 等价式保证输出值不仅在 $\mathrm{KN}$ 中可证，而且对别的值也给出可证的否定；去掉它，系统可能对多个 $m$ 都证明 $A(\overline{\vec n},\overline m)$，搜索便无法确定唯一的值。无矛盾假设排除“对某个 $m\ne f(\vec n)$ 也证明 $A(\overline{\vec n},\overline m)$”的情形；没有它，搜索可能停在一个错误的值上。$\square$

## 相关页面

- 前置：[谓词演算](predicate.md)、[预备知识：集合、Peano 公理与可数集](preliminaries.md)
- 后续：[递归论：递归函数与可计算性](recursion-theory.md)、[不完备性定理](incompleteness.md)
- 本区目录：[数理逻辑](index.md)
- 计算视角：[递归式与主定理](../../cs/algo/recurrences.md)、[NP 完全性](../../cs/algo/topics/np.md)
- 附录：[术语表（中英对照）](../../appendix/glossary.md)
