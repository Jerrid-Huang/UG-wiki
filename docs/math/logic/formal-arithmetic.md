# 形式算术与递归函数

谓词演算 $\mathrm{K}$ 只规定推理形式，不提供任何数学对象。本页先在 $\mathrm{K}$ 中加入等词与算术公理，得到形式算术 $\mathrm{KN}$；再定义“可表示”，证明可表示函数恰好是递归函数；最后用 Gödel 编码把公式与证明变成自然数，为[不完备性定理](incompleteness.md) 的自指构造提供技术准备。

!!! tip "前置与后续"
    前置：[谓词演算](predicate.md)（$\mathrm{K}$ 的公理、解释与语义）、[预备知识：集合、Peano 公理与可数集](preliminaries.md)（Peano 公理与可数性）。后续：[递归论：递归函数与可计算性](recursion-theory.md)（递归关系、递归可枚举集与 Turing 机）、[不完备性定理](incompleteness.md)（可证性谓词与自指）。

本页与[递归论：递归函数与可计算性](recursion-theory.md)分工：可表示性的定义与完整证明在本页（定义 3.1、定理 5.1、定理 5.2）；递归论页只复述这些结论并交叉引用，重点展开递归关系、递归可枚举集、算术层级与 Turing 可计算性。

## 1. 带等词的谓词演算

$\mathrm{K}$ 的语言不能表达“两个个体相同”。加入等词后得到 $\mathrm{K}_=$；它既是形式算术的语言基础，也让我们能在系统内书写数字等式。

本页沿用[谓词演算](predicate.md) 定义 1.2 的缩写：$\exists xA:=\neg\forall x\neg A$、$A\lor B:=\neg A\to B$、$A\land B:=\neg(A\to\neg B)$、$A\leftrightarrow B:=(A\to B)\land(B\to A)$。

!!! abstract "定义 1.1（等词公理与 $\mathrm{K}_=$）"
    $\mathrm{K}_=$ 的语言在 $\mathrm{K}$ 的语言上增加二元谓词符号 $\approx$，写成 $t_1\approx t_2$。对任意 $n\ge1$、项 $t,t_1,\dots,t_n,u$ 与 $1\le k\le n$，下列公式称为**等词公理模式**：

    - (E1) $t\approx t$；
    - (E2) $t_k\approx u\to\bigl(f^n_i(t_1,\dots,t_k,\dots,t_n)\approx f^n_i(t_1,\dots,u,\dots,t_n)\bigr)$；
    - (E3) $t_k\approx u\to\bigl(R^n_i(t_1,\dots,t_k,\dots,t_n)\to R^n_i(t_1,\dots,u,\dots,t_n)\bigr)$。

    其中 $f^n_i$、$R^n_i$ 分别是 $\mathrm{K}$ 的 $n$ 元函数符号与谓词符号；全部等词公理实例组成集合 $E$。$\mathrm{K}_=$ 的公理由 $\mathrm{K}$ 的全部公理模式连同 $E$ 组成；推理规则仍为分离规则（MP）与概括规则（Gen）。若解释中 $\approx$ 恰为论域上的相等，则所有等词公理恒真，称该解释为**正规解释**；等词公理本身不强迫 $\approx$ 是相等。

!!! abstract "定理 1.1（等词替换）"
    对任意项 $s,t$ 与公式 $A$，若 $A'$ 由 $A$ 把若干处 $s$ 替换为 $t$ 所得，则 $\vdash_{\mathrm{K}_=}s\approx t\to(A\to A')$。

??? note "证明"
    **要证**：记 $H:=s\approx t$，对 $A$ 的结构归纳证明 $H\vdash A\to A'$，同时证明 $H\vdash A'\to A$，最后用演绎定理脱去 $H$。

    **已知**：定义 1.1 的 (E1)–(E3)；[谓词演算](predicate.md) 定义 2.1 的 (K1)(K2)(K4)(K5) 与 MP、Gen，定义 1.3 的换名，定理 4.1 的演绎定理；[命题演算](propositional.md) 的重言式。

    **第一步（项与原子公式）**：先对项归纳，用 (E2) 得：若 $u'$ 由项 $u$ 替换若干处 $s$ 为 $t$ 所得，则 $H\vdash u\approx u'$；再对原子公式用 (E3) 与 (K4) 得两个方向。公式的 $\neg$ 情形用归纳假设与假言易位，$\to$ 情形用归纳假设与重言式三段论，$\forall$ 情形先换名再用 (K4)(K5) 与 Gen。归纳步中 Gen 只作用于不在 $s,t$ 中的新变元，故 $H$ 的自由变元不被概括。

    **第二步（多处替换与脱去假设）**：对替换次数归纳，用 (K1)(K2) 拼接各步，得 $H\vdash A\to A'$；由演绎定理（限制条件已满足）得 $\vdash_{\mathrm{K}_=}s\approx t\to(A\to A')$。$\square$

## 2. 形式算术 $\mathrm{KN}$

在 $\mathrm{K}_=$ 中加入算术专有符号与公理，得到能计算具体数字并表达归纳原理的形式算术；它把[预备知识](preliminaries.md) 中的 Peano 公理形式化。

!!! abstract "定义 2.1（形式算术 $\mathrm{KN}$）"
    $\mathrm{KN}$ 的语言只含常元 $\mathbf{0}$、一元函数符号 $S$（后继）、二元函数符号 $+$ 与 $\cdot$，以及等词 $\approx$（以下写作 $=$）；没有其他非逻辑符号。记 $\overline{n}$ 为项 $\underbrace{S\cdots S}_{n}\mathbf{0}$，称为**数字**。

    $\mathrm{KN}$ 的公理由 $\mathrm{K}_=$ 的全部公理模式与下列各条组成：

    - (N1) $\forall x\,Sx\neq\mathbf{0}$；(N2) $\forall x\forall y\,(Sx=Sy\to x=y)$；
    - (N3) $\forall x\,x+\mathbf{0}=x$；(N4) $\forall x\forall y\,(x+Sy=S(x+y))$；
    - (N5) $\forall x\,x\cdot\mathbf{0}=\mathbf{0}$；(N6) $\forall x\forall y\,(x\cdot Sy=x\cdot y+x)$；
    - (N7) **归纳模式**：$A(\mathbf{0})\to\bigl(\forall x(A(x)\to A(Sx))\to\forall xA(x)\bigr)$，其中 $A(x)$ 是任意公式。

    这里 $Sx\neq\mathbf{0}$ 是 $\neg(Sx=\mathbf{0})$ 的缩写，$x\cdot y+x$ 理解为 $(x\cdot y)+x$；推理规则仍为 MP 与 Gen。

(N7) 必须写成公理模式，因为它要对每个公式 $A$ 成立，而“对每个公式”是元语言的说法。把 $\mathbf{0},S,+,\cdot$ 解释为通常的自然数、后继、加法与乘法，得到**标准模型**（standard model）；$\mathrm{KN}$ 另有论域含非标准个体的非标准模型。$\mathrm{KN}$ 能证明每个具体的数字等式，但并非每个标准模型中的真闭式都可证，其边界见[不完备性定理](incompleteness.md)。

## 3. 可表示函数与关系

可表示性把“$\mathrm{KN}$ 能证明某个具体数字等式”与元语言中的“函数能计算”联系起来。

!!! abstract "定义 3.1（可表示函数与可表示关系）"
    设 $f:\mathbb{N}^k\to\mathbb{N}$ 是（全）函数。若存在公式 $A(x_1,\dots,x_k,y)$，使对任意 $n_1,\dots,n_k\in\mathbb{N}$ 都有

    $$\mathrm{KN}\vdash\forall y\Bigl(A(\overline{n_1},\dots,\overline{n_k},y)\leftrightarrow y=\overline{f(n_1,\dots,n_k)}\Bigr),$$

    则称 $f$ 在 $\mathrm{KN}$ 中**可表示**（representable），$A$ 称为其表示公式。

    设 $R\subseteq\mathbb{N}^k$。若存在公式 $A(x_1,\dots,x_k)$，使 $R(n_1,\dots,n_k)$ 成立时 $\mathrm{KN}\vdash A(\overline{n_1},\dots,\overline{n_k})$，不成立时 $\mathrm{KN}\vdash\neg A(\overline{n_1},\dots,\overline{n_k})$，则称 $R$ **可表示**。

可表示不是可计算：前者是 $\mathrm{KN}$ 内部的语法性质，要求对每个具体输入都能证明唯一的值；后者是元语言层面的可计算性。可表示性包含三层要求：能算出、不乱说、不遗漏。

## 4. 递归函数与 $\mu$ 算子

能行可计算的函数类由三个初始函数和三种生成运算给出。

!!! abstract "定义 4.1（递归函数）"
    记 $\vec n=(n_1,\dots,n_k)$。下列函数称为**初始函数**：零函数 $Z(n)=0$；后继函数 $S(n)=n+1$；投影 $P^k_i(n_1,\dots,n_k)=n_i$（$1\le i\le k$）。

    由初始函数出发，经有限次使用下列三种运算得到的函数称为**递归函数**（recursive function）：

    1. **复合**：$h(\vec n)=f\bigl(g_1(\vec n),\dots,g_m(\vec n)\bigr)$；
    2. **原始递归**：$h(\vec n,0)=f(\vec n)$，$h(\vec n,k+1)=g\bigl(\vec n,k,h(\vec n,k)\bigr)$；
    3. **$\mu$ 算子**：$h(\vec n)=\mu y\,R(\vec n,y)$，即最小使 $R(\vec n,y)$ 成立的 $y$，若不存在则无定义。

    只有有限次使用上述三种运算得到的函数才是递归函数；只用前两种运算得到的函数称为**原始递归函数**（primitive recursive function）。关系 $R$ 的**特征函数** $\chi_R$ 在 $R$ 成立时取 $1$、否则取 $0$；当 $\chi_R$ 递归时，称 $R$ 为**递归关系**，一元情形称 $R$ 为**递归集**。

!!! abstract "定义 4.2（有限序列编码）"
    设 $p_0=2,p_1=3,\dots$ 为素数序列（$p_k$ 是第 $k+1$ 个素数）。对有限序列 $a_0,\dots,a_{k-1}$，定义其编码为

    $$\langle a_0,\dots,a_{k-1}\rangle=\prod_{i=0}^{k-1}p_i^{a_i+1},$$

    空序列编码为 $1$。由算术基本定理，$n$ 至多编码一个有限序列；编码、长度与第 $i$ 项取出函数（$0\le i<k$）都是原始递归的。

前两种运算只产生全函数；$\mu$ 算子既引入部分函数，也扩大全函数类（Ackermann 函数可计算但非原始递归，见[递归论](recursion-theory.md)）。

!!! example "例 4.1（μ 算子的全函数情形）"
    用 μ 算子表示 $h(n)=\lfloor\sqrt n\rfloor$，并说明该搜索为何终止。

??? note "解答"
    先由原始递归造出 $g(n,y)=(y+1)^2$（乘法与后继复合），再取

    $$h(n)=\mu y\,\bigl(g(n,y)>n\bigr).$$

    对每个 $n$，取 $y=n$ 时 $(n+1)^2>n$，故搜索总有结果；最小值正是 $\lfloor\sqrt n\rfloor$，因为 $\lfloor\sqrt n\rfloor^2\le n<\bigl(\lfloor\sqrt n\rfloor+1\bigr)^2$。这里 μ 的搜索有界（$y\le n$），所以 $h$ 其实仍是原始递归函数；这个例子演示的是 μ 算子的全函数用法。$\square$

递归定义的算法含义见[递归式与主定理](../../cs/algo/recurrences.md)；能行可计算与复杂性的界线见[NP 完全性](../../cs/algo/topics/np.md)。

## 5. 可表示性两定理

第 3 节的定义与第 4 节的函数类在此重合。

!!! abstract "定理 5.1（递归函数都可表示）"
    每个处处有定义的递归函数都在 $\mathrm{KN}$ 中可表示；每个递归关系也在 $\mathrm{KN}$ 中可表示。

??? note "证明"
    **要证**：对递归函数的生成过程作归纳，造出定义 3.1 所需的表示公式；递归关系的情形相同。

    **已知**：定义 3.1、定义 4.1、定义 4.2、定理 1.1；(N1)–(N7)；[谓词演算](predicate.md) 定义 2.1 的 (K4)(K5) 与 Gen；[命题演算](propositional.md) 的重言式。

    **第一步（初始函数）**：零函数取 $A(x,y):=(y=\mathbf{0})$，后继函数取 $A(x,y):=(y=Sx)$，投影取 $A(\vec x,y):=(y=x_i)$。由数字的定义，定义 3.1 中的等价式在每种情形都化为 $y=\overline{f(\vec n)}\leftrightarrow y=\overline{f(\vec n)}$。

    **第二步（复合）**：若 $f(\vec n)=h(g_1(\vec n),\dots,g_m(\vec n))$，设 $g_i,h$ 的表示公式分别为 $A_{g_i},A_h$，取 $A(\vec x,y):=\exists y_1\cdots\exists y_m(A_{g_1}(\vec x,y_1)\land\cdots\land A_{g_m}(\vec x,y_m)\land A_h(y_1,\dots,y_m,y))$。正向由各 $A_{g_i}$ 的 $\forall y_i$ 等价式取出见证，反向取 $y_i:=\overline{g_i(\vec n)}$，两个方向都用定理 1.1 代入等式。

    **第三步（原始递归）**：设 $h(\vec n,0)=f(\vec n)$、$h(\vec n,k+1)=g(\vec n,k,h(\vec n,k))$，$f,g$ 已可表示。取 $A(\vec n,k,y)$ 为“存在一个 $w$，它按定义 4.2 编码长度 $k+1$ 的序列 $z_0,\dots,z_k$，其中 $z_0=\overline{f(\vec n)}$、每个 $i<k$ 有 $z_{i+1}=g(\vec n,i,z_i)$、且 $z_k=y$”。对 $k$ 用 (N7) 归纳可证这样的序列存在且唯一，于是 $A$ 满足定义 3.1。

    **第四步（μ 算子）**：设 $R$ 已可表示，其表示公式记为 $A_R$，且 $h(\vec n)=\mu y\,R(\vec n,y)$ 处处有定义；记 $m=h(\vec n)$。取 $A(\vec n,y):=A_R(\vec n,y)\land\forall z(z<y\to\neg A_R(\vec n,z))$，其中 $z<y$ 是 $\exists u(z+Su=y)$ 的缩写。对固定 $\vec n$，由 $R$ 的可表示性得到 $A_R(\vec n,\overline m)$ 及每个 $z<m$ 的否定式，再用 (N1)(N2)(N7) 的序性质合并为 $z<\overline m\to\neg A_R$。于是 $y<\overline m$ 时由合并式得 $\neg A_R(\vec n,y)$，与第一个合取项矛盾；$y>\overline m$ 时第二个合取项给出 $\neg A_R(\vec n,\overline m)$，与 $R$ 的可表示性矛盾；$y=\overline m$ 时两个合取项都成立。

    **结论**：初始函数、复合、原始递归与 μ 算子四类都可表示；把公式换成关系 $R$ 的判定公式，同一归纳给出递归关系的可表示性。$\square$

!!! abstract "定理 5.2（可表示函数的递归性）"
    若 $f:\mathbb{N}^k\to\mathbb{N}$ 在 $\mathrm{KN}$ 中可表示，则 $f$ 是递归函数。

??? note "证明"
    **要证**：若 $f$ 在 $\mathrm{KN}$ 中可表示，则 $f$ 是递归函数。

    **已知**：定义 3.1；$\mathrm{KN}$ 的证明是有限符号串，检查一个给定符号串是否为合法证明只需按公理模式、MP 与 Gen 逐行核对。

    **第一步（把可表示性变成搜索）**：设 $f$ 由 $A$ 表示。对给定的 $\vec n$，依次枚举 $m=0,1,2,\dots$，并在所有有限证明中寻找末项为 $A(\overline{\vec n},\overline m)$ 的证明。由定义 3.1 的 $\forall y$ 等价式，搜索恰在 $m=f(\vec n)$ 时成功，且只有一个 $m$ 成功。

    **第二步（递归性）**：上述枚举与核对只涉及有限符号串，重复执行即可算出 $f(\vec n)$，故 $f$ 是递归函数。

    **结论**：在 $\mathrm{KN}$ 中可表示的函数必为递归函数；与定理 5.1 合起来，可表示函数类与递归函数类重合。$\square$

## 6. Gödel 编码与语法集的递归性

把符号串编码成自然数后，关于公式与证明的语法性质都成为自然数上的关系。

!!! abstract "定义 6.1（Gödel 编码）"
    给 $\mathrm{KN}$ 的每个符号指定一个正整数 $c(a)$（例如 $\mathbf{0}\mapsto1$、$S\mapsto2$、$=\mapsto3$、$+\mapsto4$、$\cdot\mapsto5$、变元 $x_i\mapsto7+2i$，其余符号各取互不相同的正整数）。对符号串 $a_1\cdots a_k$，定义其 **Gödel 数**为

    $$\ulcorner a_1\cdots a_k\urcorner=\langle c(a_1),\dots,c(a_k)\rangle,$$

    其中 $\langle\cdot\rangle$ 是定义 4.2 的序列编码。公式 $A$ 的 Gödel 数记作 $\ulcorner A\urcorner$；公式序列（即证明）的 Gödel 数同理。

Gödel 编码把关于公式的命题变成关于自然数的命题，是[不完备性定理](incompleteness.md) 自指构造的技术前提。

!!! abstract "定理 6.1（唯一读法引理）"
    每个正整数至多是一个符号串的 Gödel 数；由 $\ulcorner A\urcorner$ 可以能行地恢复 $A$。进一步，“$n$ 是公式的 Gödel 数”与“$n$ 是证明的 Gödel 数”都是原始递归关系。

??? note "证明"
    **要证**：唯一性、能行恢复，以及两个语法关系的原始递归性。

    **已知**：定义 6.1、定义 4.2（序列编码与算术基本定理）；[谓词演算](predicate.md) 定义 1.2（公式的生成规则）；定义 2.1（公理、MP 与 Gen）。

    **第一步（唯一性与恢复）**：设 $n$ 是符号串的编码，则其素因子分解的素因子必为 $p_0,\dots,p_{k-1}$，其中 $p_{i-1}$ 的指数为 $e_i=c(a_i)+1\ge1$；于是 $a_i=e_i-1$ 与符号唯一确定。试除到余数为 $1$ 为止是有界过程，故由 $n$ 能行恢复该串。

    **第二步（语法关系）**：“是公式”按生成规则逐层检查；“是证明”对序列的每一项检查它是否为公理模式实例、由前一项经 Gen 得到，或由前两项经 MP 得到。两处都只用有界循环，故为原始递归关系。

    **结论**：每个正整数至多编码一个符号串且能行恢复；“是公式”“是证明”都是原始递归关系。$\square$

!!! abstract "定理 6.2（过程值递归）"
    设 $h$ 是 $k+2$ 元递归函数。若 $f$ 满足

    $$f(\vec n,n)=h\bigl(\vec n,n,f^{\sharp}(\vec n,n)\bigr),\qquad f^{\sharp}(\vec n,n)=\prod_{x<n}p_x^{f(\vec n,x)},$$

    则 $f$ 是递归函数。

??? note "证明"
    **要证**：满足过程值递归条件的 $f$ 是递归函数。

    **已知**：$h$ 递归；定义 4.1 的三种运算；$f^{\sharp}(\vec n,0)=1$，$f^{\sharp}(\vec n,n+1)=f^{\sharp}(\vec n,n)\cdot p_n^{h(\vec n,n,f^{\sharp}(\vec n,n))}$。

    **第一步**：对 $n$ 用原始递归可算出 $f^{\sharp}$，其中 $p_n$ 是定义 4.2 中的第 $n+1$ 个素数。**第二步**：$f(\vec n,n)=h(\vec n,n,f^{\sharp}(\vec n,n))$ 是递归函数的复合，故 $f$ 递归。$\square$

!!! abstract "定理 6.3（$\mathrm{KN}$ 的递归性质）"
    变元集 $\mathrm{VS}$、项集 $\mathrm{TM}$、公式集 $\mathrm{FM}$、逻辑公理集 $\mathrm{LA}$、算术公理集 $\mathrm{PA}$ 与 $\mathrm{AX}=\mathrm{LA}\cup\mathrm{PA}$ 的 Gödel 数集都是递归集。记 $\mathrm{Num}(n)=\ulcorner\overline n\urcorner$，$\mathrm{Sub}(m,i,n)$ 为把编码为 $m$ 的公式中变元 $x_i$ 的自由出现换成数字 $\overline n$ 后所得公式的 Gödel 数；则 $\mathrm{Sub}$ 与 $\mathrm{Num}$ 是递归函数，$\mathrm{PF}$（证明的 Gödel 数集）与 $\mathrm{Prf}$（证明关系，$\mathrm{Prf}(m,n)$ 表示 $m$ 编码一个末项为 $n$ 的证明）也是递归的。

??? note "证明"
    **要证**：上述各语法集合、函数与关系都是递归的。

    **已知**：定理 6.1、定义 6.1、定义 4.2、定义 2.1；[谓词演算](predicate.md) 定义 1.1、1.2 与 2.1（项、公式与 (K4)(K5)）。

    **第一步（变元、项、公式）**：$\mathrm{VS}$、$\mathrm{TM}$、$\mathrm{FM}$ 按生成规则逐层检查，所需界为串长，故都是递归集。

    **第二步（公理与替换）**：$\mathrm{LA}$、$\mathrm{PA}$ 是固定公理模式的实例判定，只需按形状匹配；(K4)(K5) 的可代入与“$x$ 不自由”条件也是有限符号串检查。$\mathrm{Num}$ 对 $n$ 原始递归；$\mathrm{Sub}$ 先解码再逐符号重写并重新编码，是有界机械过程。故 $\mathrm{AX}$、$\mathrm{Sub}$、$\mathrm{Num}$ 递归。

    **第三步（证明集与证明关系）**：判定 $\mathrm{PF}(m)$ 与 $\mathrm{Prf}(m,n)$ 只需按定理 6.1 第二步给出的有界检查，核对 $m$ 编码的序列每项是公理、由前一项经 Gen 得到或由前两项经 MP 得到，并检查末项是否为 $n$。故两者递归。

    **结论**：所列语法集合都是递归集，$\mathrm{Sub}$、$\mathrm{Num}$ 是递归函数，$\mathrm{PF}$、$\mathrm{Prf}$ 是递归关系。$\square$

递归集、递归可枚举集与算术层级的进一步展开见[递归论](recursion-theory.md)。

## 例题

!!! example "例 7.1（(N3) 与归纳模式）"
    说明为什么 $\forall x(x+\mathbf{0}=x)$ 由 (N3) 直接得到，而 $\forall x(\mathbf{0}+x=x)$ 需要 (N7)。

??? note "解答"
    $\forall x(x+\mathbf{0}=x)$ 就是 (N3)。对 $\forall x(\mathbf{0}+x=x)$ 用 (N7)：基础情形 $\mathbf{0}+\mathbf{0}=\mathbf{0}$ 由 (N3)；设 $\mathbf{0}+x=x$，则 $\mathbf{0}+Sx=S(\mathbf{0}+x)=Sx$（先用 (N4)，再用归纳假设与等词替换），故 $\forall x(\mathbf{0}+x=x)$。$\square$

!!! example "例 7.2（计算一个 Gödel 数）"
    按定义 6.1 的编号，计算 $\ulcorner S\mathbf{0}=\mathbf{0}\urcorner$，并说明如何由它恢复原符号串。

??? note "解答"
    取编号 $S\mapsto2$、$\mathbf{0}\mapsto1$、$=\mapsto3$。由定义 6.1 与定义 4.2，

    $$\ulcorner S\mathbf{0}=\mathbf{0}\urcorner=\langle 2,1,3,1\rangle=2^{3}\cdot3^{2}\cdot5^{4}\cdot7^{2}=2205000.$$

    反过来，对 $2205000$ 作素因子分解得指数 $3,2,4,2$，各减 $1$ 得 $2,1,3,1$，查表恢复 $S,\mathbf{0},=,\mathbf{0}$。$\square$

## 习题

1. 用 (N3)(N4) 证明 $\mathrm{KN}\vdash\overline{2}+\overline{2}=\overline{4}$。
2. 解释为什么 Gödel 编码选用素数幂而不是简单的二进制拼接。

??? note "习题答案"
    **1.** 由 (N4)，$\overline{2}+S\overline{1}=S(\overline{2}+\overline{1})$、$\overline{2}+S\mathbf{0}=S(\overline{2}+\mathbf{0})$；由 (N3)，$\overline{2}+\mathbf{0}=\overline{2}$。逐层回代得 $\overline{2}+\overline{2}=S(S\overline{2})=\overline{4}$，每步都用等词替换。$\square$

    **2.** 算术基本定理保证素因子分解唯一，因而编码可逆；二进制拼接会丢失分段信息，例如编码 $1,23$ 与 $12,3$ 可能给出同一个数，除非另加分隔符或长度前缀。素数幂编码还使第 $i$ 项可由第 $i$ 个素数的指数直接读出。$\square$

## 相关页面

- 前置：[谓词演算](predicate.md)、[预备知识：集合、Peano 公理与可数集](preliminaries.md)
- 后续：[递归论：递归函数与可计算性](recursion-theory.md)、[不完备性定理](incompleteness.md)
- 本区目录与附录：[数理逻辑](index.md)、[术语表（中英对照）](../../appendix/glossary.md)
