# 预备知识：集合、Peano 公理与可数集

数理逻辑把“证明”变成可以机械检查的符号操作，而符号串、公式集、证明序列本身又都是集合与自然数上的对象。本页给出后面各章反复引用的三套语言：集合、关系与映射；作为自然数严格刻画的 Peano 公理；以及用来比较无穷集合“大小”的可数性理论。最后说明为什么选择公理在本课程中无法回避。

!!! tip "前置与后续"
    本页无前置知识，只需高中阶段的集合与函数直观。后续阅读：[命题演算](propositional.md)、[谓词演算](predicate.md)、[形式算术与递归函数](formal-arithmetic.md)、[不完备性定理](incompleteness.md)；全站符号约定见[符号表](../../appendix/notation.md)。

## 1. 集合、关系与映射

### 1.1 集合、有序对与等价关系

!!! abstract "定义 1.1（集合运算与等价关系）"
    设 $A,B$ 为集合。$A\cup B$、$A\cap B$、$A\setminus B$ 分别为并、交、差；$a\in A$ 表示 $a$ 是 $A$ 的元素；$A\subseteq B$ 表示 $A$ 的每个元素都属于 $B$。$A$ 的全体子集构成的集合称为**幂集**（power set），记作 $\mathcal{P}(A)$。
    
    由 $a\in A$ 与 $b\in B$ 组成的**有序对**（ordered pair）记作 $(a,b)$，其特征是 $(a,b)=(a',b')\iff a=a'\wedge b=b'$。**笛卡儿积**（Cartesian product）定义为 $A\times B=\{(a,b):a\in A,\ b\in B\}$。
    
    若 $R\subseteq A\times A$ 且 $R$ 自反、对称、传递，则称 $R$ 为 $A$ 上的**等价关系**（equivalence relation）。$[a]=\{b\in A:aRb\}$ 称为 $a$ 的**等价类**（equivalence class），全体等价类构成的集合 $A/R$ 称为**商集**（quotient set）。

有序对是“打包”动作的集合化：它把两个对象装成一个对象，从而可以在集合论内部谈论三元组与有限序列。递归地令 $(a_1,\dots,a_n)=((a_1,\dots,a_{n-1}),a_n)$ 便得到任意有限元组，这正是后面书写“公式串”“证明序列”的技术前提。

等价关系的用途是抹平无关的差别：商集的元素是等价类而不是原来的元素。后文把整数等同于 $\mathbb{N}\times\mathbb{N}$ 在“差相等”下取商、按“可证等值”给公式分类、按“求值相同”给项分类，用的都是同一手段。

一个典型的例子是有理数：在 $\mathbb{Z}\times(\mathbb{Z}\setminus\{0\})$ 上令 $(a,b)\sim(c,d)\iff ad=bc$，容易验证 $\sim$ 是等价关系，而商集的每个元素 $[(a,b)]$ 恰好就是我们熟悉的分数 $a/b$——不同的表示（如 $[(1,2)]$ 与 $[(2,4)]$）被商集合并成同一个对象。

### 1.2 映射与等势

!!! abstract "定义 1.2（映射与等势）"
    映射 $f:A\to B$ 是满足“每个 $a\in A$ 对应唯一 $f(a)\in B$”的关系，$A$ 称为**定义域**（domain），$\mathrm{ran}(f)=\{f(a):a\in A\}$ 称为**值域**（range）。
    
    若 $f(a)=f(a')$ 蕴含 $a=a'$，称 $f$ 为**单射**（injection）；若 $\mathrm{ran}(f)=B$，称 $f$ 为**满射**（surjection）；既单又满的映射称为**双射**（bijection）。当存在双射 $A\to B$ 时，称 $A$ 与 $B$ **等势**（equipotent），记作 $|A|=|B|$。

等势是“一样大”的严格化：它只要求两个集合能一一配对，不要求元素本身相同。这条标准会带来反直觉的结论——$\mathbb{N}$ 与它的真子集 $\{0,2,4,\dots\}$ 等势，因为 $n\mapsto 2n$ 是双射。无穷集合的特征恰恰在于“能与自己的一个真子集等势”。

!!! abstract "定理 1.1（Cantor–Bernstein）"
    若存在单射 $A\to B$ 与单射 $B\to A$，则 $|A|=|B|$。

??? note "证明"
    **要证**：存在双射 $h:A\to B$，从而 $|A|=|B|$。
    
    设 $f:A\to B$、$g:B\to A$ 都是单射。把 $A$ 的元素按“能否沿 $f$ 与 $g^{-1}$ 无限往返”分层：令 $A_0=A\setminus\mathrm{ran}(g)$，$A_{n+1}=g\bigl(f(A_n)\bigr)$，$A_*=\bigcup_{n\ge 0}A_n$。
    
    定义 $h:A\to B$ 为：当 $a\in A_*$ 时 $h(a)=f(a)$；当 $a\notin A_*$ 时 $h(a)=g^{-1}(a)$（此时 $a\in\mathrm{ran}(g)$，故有意义）。
    
    $h$ 是单射。每一段内部都是单射，且两段的值域不交：若 $b\in f(A_*)\cap g^{-1}(A\setminus A_*)$，则 $b=f(a)$ 且 $g(b)\notin A_*$，其中 $a\in A_*$，即 $a\in A_n$ 对某 $n$ 成立；但 $g(b)=g(f(a))\in A_{n+1}\subseteq A_*$，矛盾。
    
    $h$ 是满射。任取 $b\in B$。若 $g(b)\in A_*$，注意 $g(b)\in\mathrm{ran}(g)$ 故 $g(b)\notin A_0$，于是存在 $n$ 与 $a\in A_n$ 使 $g(b)=g(f(a))$，由 $g$ 单射得 $b=f(a)$；若 $g(b)\notin A_*$，则 $h(g(b))=g^{-1}(g(b))=b$。因此 $h$ 是双射，$|A|=|B|$。$\square$

## 2. Peano 自然数公理

日常使用自然数靠的是“一直数下去”，公理化的目标是把这种直观压缩成几条可以逐一检查的条件。

!!! abstract "定义 2.1（Peano 公理）"
    一个 **Peano 系统**（Peano system）是一个三元组 $(N,0,S)$，其中 $N$ 是集合，$0\in N$，$S:N\to N$ 是映射，且满足：
    
    1. $0\notin\mathrm{ran}(S)$，即不存在 $n\in N$ 使 $S(n)=0$；
    2. $S$ 是单射，即 $S(m)=S(n)\Rightarrow m=n$；
    3. **归纳原理**（principle of induction）：若 $M\subseteq N$ 满足 $0\in M$ 且 $\forall n\,(n\in M\to S(n)\in M)$，则 $M=N$。
    
    $N$ 的元素称为**自然数**（natural number），$S(n)$ 称为 $n$ 的**后继**（successor）。习惯上把 $S(0)$ 记作 $1$，$S(1)$ 记作 $2$，依此类推。

三条公理各管一件事：第 1 条禁止“绕回起点”，第 2 条禁止“两条链合并”，第 3 条禁止“多出挂在 $0$ 之外的链”。合起来，$\mathbb{N}$ 的形状就被钉死了——任意两个 Peano 系统之间存在唯一的保结构双射，这种性质称为**范畴性**（categoricity）。所以“自然数”不是某一种具体构造（例如 von Neumann 序数），而是这套公理的全部模型共同的样子。

!!! abstract "定理 2.1（递归定义定理）"
    设 $(N,0,S)$ 是 Peano 系统，$X$ 是集合，$x_0\in X$，$F:X\to X$ 是映射。则存在唯一映射 $h:N\to X$ 使

    $$h(0)=x_0,\qquad h\bigl(S(n)\bigr)=F\bigl(h(n)\bigr).$$

??? note "证明"
    **要证**：存在唯一的映射 $h:N\to X$ 使 $h(0)=x_0$ 且 $h\bigl(S(n)\bigr)=F\bigl(h(n)\bigr)$ 对一切 $n\in N$ 成立。
    
    称 $m\in N$ **可定义**，若存在函数 $h_m$，定义在 $D_m=\{0,S(0),\dots,m\}$ 上、取值于 $X$，满足 $h_m(0)=x_0$，且对每个 $k\in D_m$，只要 $S(k)\in D_m$ 就有 $h_m(S(k))=F(h_m(k))$。对 $m$ 用归纳原理可证每个 $m$ 都可定义，并且不同的 $h_m$ 在公共定义域上相等：若两条候选在 $D$ 上一致，则它们在 $D\cup\{S(k)\}$ 上也一致。
    
    于是 $h=\bigcup_{m\in N}h_m$ 是以 $N$ 为定义域的函数：相容性保证良定义，可定义性保证每个 $n$ 都被覆盖。它在 $0$ 处取值 $x_0$，且 $h(S(m))=h_{S(m)}(S(m))=F(h_{S(m)}(m))=F(h(m))$。
    
    唯一性：设 $h'$ 也满足两式，令 $M=\{n\in N:h(n)=h'(n)\}$。则 $0\in M$；若 $n\in M$，则 $h(S(n))=F(h(n))=F(h'(n))=h'(S(n))$，故 $S(n)\in M$。由归纳原理 $M=N$。$\square$

两个 Peano 系统之间唯一的保结构双射称为**同构**（isomorphism）；下面的定理 2.2 说明这种双射一定存在，并且唯一。

!!! abstract "定理 2.2（Peano 系统在同构意义下唯一）"
    设 $(N,0,S)$ 与 $(N',0',S')$ 都是 Peano 系统，则存在唯一的双射 $h:N\to N'$ 使 $h(0)=0'$ 且 $h(S(n))=S'(h(n))$ 对一切 $n\in N$ 成立，即任意两个 Peano 系统同构。

??? note "证明（Peano 系统在同构意义下唯一）"
    **要证**：存在唯一的双射 $h:N\to N'$ 使 $h(0)=0'$ 且 $h\bigl(S(n)\bigr)=S'\bigl(h(n)\bigr)$ 对一切 $n\in N$ 成立。
    
    设 $(N,0,S)$ 与 $(N',0',S')$ 都是 Peano 系统。在定理 2.1 中取 $X=N'$、$x_0=0'$、$F=S'$，得唯一的 $h:N\to N'$ 满足 $h(0)=0'$ 且 $h(S(n))=S'(h(n))$。
    
    $h$ 是单射。令 $M=\{n\in N:\forall m\in N\,(h(n)=h(m)\to n=m)\}$。$0\in M$：若 $h(m)=h(0)=0'$ 而 $m\neq 0$，则 $m=S(k)$ 对某 $k$，于是 $h(m)=S'(h(k))\neq 0'$，矛盾。若 $n\in M$ 且 $h(S(n))=h(m)$，则 $m\neq 0$（否则 $S'(h(n))=0'$），写 $m=S(k)$，得 $S'(h(n))=S'(h(k))$，由 $S'$ 单射得 $h(n)=h(k)$，由归纳假设 $n=k$，故 $S(n)=S(k)=m$。所以 $S(n)\in M$，由归纳原理 $M=N$。
    
    $h$ 是满射。像集 $h(N)$ 含 $0'$，且 $n'\in h(N)$ 时 $S'(n')\in h(N)$，故 $h(N)$ 满足 Peano 公理第 3 条的前提，由 $N'$ 上的归纳原理 $h(N)=N'$。
    
    唯一性即定理 2.1 的唯一性部分。故 $h$ 是唯一的同构。$\square$

由递归定义定理，加法与乘法在 $\mathbb{N}$ 上唯一存在：加法由 $a+0=a$、$a+S(b)=S(a+b)$ 定义，乘法由 $a\cdot 0=0$、$a\cdot S(b)=a\cdot b+a$ 定义。归纳原理则用来证明它们满足结合律、交换律与分配律（见例 5.1）。这两件事合起来说明：**递归定义给出运算，归纳原理给出运算的性质**。

由归纳原理还能导出**强归纳法**（strong induction），即下面的定理；它在处理“证明长度”“公式复杂度”这类逐层下降的论证时比普通归纳更方便。

!!! abstract "定理 2.3（强归纳法）"
    设 $P$ 是 Peano 系统 $(N,0,S)$ 上的性质，$m<n$ 表示 $m\neq n$ 且存在 $k\in N$ 使 $m+k=n$。若对每个 $n\in N$，从“一切 $m<n$ 都满足 $P(m)$”能推出 $P(n)$，则一切 $n\in N$ 都满足 $P(n)$。

??? note "证明（强归纳法）"
    **要证**：$\forall n\,P(n)$，即从“$\forall m\,(m<n\Rightarrow P(m))\Rightarrow P(n)$”推出全体自然数满足 $P$。
    
    令 $Q(n)$ 表示“所有 $m<n$ 都满足 $P(m)$”。由假设，$Q(n)$ 成立时 $P(n)$ 成立。
    
    对 $n$ 作普通归纳。$n=0$ 时 $Q(0)$ 是空条件，成立。设 $Q(n)$ 成立，则 $P(n)$ 成立，于是“所有 $m<n$ 满足 $P(m)$”与 $P(n)$ 合起来正是 $Q(S(n))$。由归纳原理 $\forall n\,Q(n)$，特别地 $Q(S(n))$ 蕴含 $P(n)$，故一切 $n$ 都满足 $P(n)$。$\square$

## 3. 可数集与不可数集

无穷集合也分大小，而“大小”唯一可操作的标准就是等势；把集合的元素排成一列的能力，则是整个可计算性理论的起点。

!!! abstract "定义 3.1（有限、可数与不可数）"
    集合 $A$ 称为**有限的**（finite），若 $A$ 与某个 $\{0,1,\dots,n-1\}$ 等势；否则称为**无限的**（infinite）。
    
    $A$ 称为**可数的**（countable），若 $A$ 有限，或者存在双射 $\mathbb{N}\to A$——后者等价于能把 $A$ 的元素不重不漏地排成一个无穷序列 $a_0,a_1,a_2,\dots$。不是可数集的集合称为**不可数的**（uncountable）。

“可数”之所以重要，是因为它与“能被算法枚举”是同一件事：若 $A$ 可数，就有一个程序逐个输出 $A$ 的元素，且每个元素最终都会出现。第 3、4 章会把“公式集可数”“可证公式集可数”“递归可枚举”这些概念都归到这条线索上。

可数集有两条基本封闭性：可数集的子集可数；可数个可数集之并可数（把第 $i$ 个集合的第 $j$ 个元素对应到有序对 $(i,j)$，再用例 5.2 的配对函数即可）。由此立即得到 $\mathbb{N}\times\mathbb{N}$、$\mathbb{Z}$、$\mathbb{Q}$ 都可数。

!!! abstract "命题 3.1（可数个可数集之并可数）"
    设 $A_0,A_1,A_2,\dots$ 是一列可数集，即每个 $A_i$ 都可排成 $a_{i,0},a_{i,1},\dots$（有限时允许重复），则并集 $A=\bigcup_{i\in\mathbb{N}}A_i$ 可数。

??? note "证明（可数个可数集之并可数）"
    **要证**：$A=\bigcup_{i\in\mathbb{N}}A_i$ 可数，即存在双射 $\mathbb{N}\to A$。
    
    设 $A_i=\{a_{i,0},a_{i,1},\dots\}$，有限时允许重复元素，令 $A=\bigcup_{i\in\mathbb{N}}A_i$。由例 5.2，$\mathbb{N}\times\mathbb{N}$ 与 $\mathbb{N}$ 等势，取其逆双射 $\pi^{-1}:\mathbb{N}\to\mathbb{N}\times\mathbb{N}$。定义 $g(n)=a_{\pi^{-1}(n)}$，则 $g$ 是 $\mathbb{N}\to A$ 的满射。
    
    满射只保证覆盖，还要去掉重复：递归地令 $h(0)=g(0)$，并在 $h(0),\dots,h(n)$ 已取定后，令 $h(n+1)=g(k)$，其中 $k$ 是使 $g(k)\notin\{h(0),\dots,h(n)\}$ 的最小下标（$\mathbb{N}$ 的良序性保证该最小元存在，只要 $g$ 的值域尚未取尽）。
    
    这样得到的 $h$ 是单射，其值域恰为 $A$，故 $A$ 可数。$\square$

!!! abstract "定理 3.1（Cantor 定理）"
    对任意集合 $A$，不存在从 $A$ 到其幂集 $\mathcal{P}(A)$ 的满射。特别地，$|A|<|\mathcal{P}(A)|$。

??? note "证明"
    **要证**：对任意 $g:A\to\mathcal{P}(A)$ 都存在 $D\subseteq A$ 使 $D\notin\mathrm{ran}(g)$，故 $g$ 不是满射。
    
    设 $g:A\to\mathcal{P}(A)$ 是任意映射。令

    $$D=\{a\in A: a\notin g(a)\}\subseteq A,$$

    则 $D\in\mathcal{P}(A)$。假设 $D=g(a_0)$ 对某个 $a_0\in A$ 成立。
    
    若 $a_0\in D$，由 $D$ 的定义得 $a_0\notin g(a_0)=D$，矛盾；若 $a_0\notin D=g(a_0)$，则由 $D$ 的定义又得 $a_0\in D$，同样矛盾。
    
    两种情形穷尽一切可能，故 $D\notin\mathrm{ran}(g)$，$g$ 不是满射。另一方面 $a\mapsto\{a\}$ 是 $A\to\mathcal{P}(A)$ 的单射，故 $|A|\le|\mathcal{P}(A)|$ 而两者不等势，即 $|A|<|\mathcal{P}(A)|$。$\square$

实数集 $\mathbb{R}$ 与 $\mathcal{P}(\mathbb{N})$ 等势：一个实数可由整数部分加二进制小数 $\sum_{n\ge 0}b_n2^{-n}$ 表示，只要剔除可数个“二进制双重表示”（形如 $0.0111\cdots=0.1000\cdots$）的例外，即可建立双射。由 Cantor 定理，$\mathcal{P}(\mathbb{N})$ 不可数，故 $\mathbb{R}$ 不可数——无穷集合确实分大小。

## 4. 选择公理与良序

!!! abstract "定义 4.1（选择公理与良序）"
    **选择公理**（Axiom of Choice，AC）：若 $\{A_i\}_{i\in I}$ 是一族非空集合，则存在定义在 $I$ 上的函数 $f$，使 $f(i)\in A_i$ 对每个 $i\in I$ 成立；这样的 $f$ 称为**选择函数**（choice function）。
    
    集合 $A$ 上的二元关系 $\preceq$ 若满足自反性、反对称性、传递性，且 $A$ 的每个非空子集都有 $\preceq$-最小元，则称 $\preceq$ 为 $A$ 上的**良序**（well-ordering），$(A,\preceq)$ 称为**良序集**。**良序定理**（well-ordering theorem）：每个集合都可以被良序化。

为什么这条公理躲不开？因为后文反复要做“存在一个极大的东西”这类论证：命题演算的完全性要构造极大无矛盾集，谓词演算的完全性要构造极大相容集，它们都是在无穷多个可能的扩展里一次选定一个。没有 AC，这些对象的存在性无法保证；而在 ZF 中，“每个集合可良序”与 AC 等价，二者可以互换使用。

!!! abstract "定理 4.1（良序定理推出选择公理）"
    设 $\{A_i\}_{i\in I}$ 是一族非空集合，且每个 $A_i$ 上都给定了一个良序 $\preceq_i$（见定义 4.1）。则存在 $I$ 上的选择函数 $f$，即 $f(i)\in A_i$ 对每个 $i\in I$ 成立。

??? note "证明（良序定理推出选择公理）"
    **要证**：$f(i)=\min_{\preceq_i}A_i$ 定义的 $f$ 满足 $f(i)\in A_i$ 对一切 $i\in I$ 成立，故它是所需的选择函数。
    
    设每个非空集合 $A_i$（$i\in I$）都已被良序 $\preceq_i$ 排好。定义 $f:I\to\bigcup_{i\in I}A_i$ 为

    $$f(i)=\min_{\preceq_i}A_i .$$

    因 $A_i$ 非空且 $\preceq_i$ 是良序，右端的最小元存在且唯一，故 $f(i)\in A_i$ 对一切 $i\in I$ 成立，$f$ 就是所需的选择函数。$\square$

!!! abstract "定理 4.2（选择公理推出良序定理）"
    设 $A$ 是任意集合，则存在 $A$ 上的良序 $\preceq$，即 $A$ 的每个非空子集都有 $\preceq$-最小元。特别地，每个集合都可以被良序化。

??? note "证明（选择公理推出良序定理）"
    **要证**：存在 $A$ 上的良序 $\preceq$，使 $A$ 的每个非空子集都有 $\preceq$-最小元。
    
    这里“序数”指按 $\in$ 良序的传递集合，可以理解为“可以一直数下去的长度”；论证只用到“全体序数不构成集合”这一事实（Hartogs 定理）。
    
    设 $A$ 是集合。由 AC 取选择函数 $c:\mathcal{P}(A)\setminus\{\varnothing\}\to A$，满足 $c(B)\in B$。沿序数做超限递归：

    $$a_\xi=c\bigl(A\setminus\{a_\eta:\eta<\xi\}\bigr),$$

    只要右端的集合非空就继续。这一过程不能在所有序数上持续：若能持续，则 $A$ 含有与全体序数等势的子类，而全体序数不构成集合，与 $A$ 是集合矛盾（这正是 Hartogs 定理的内容：存在无法单射进 $A$ 的序数）。
    
    故存在最小的序数 $\alpha$ 使 $A\setminus\{a_\eta:\eta<\alpha\}=\varnothing$，即 $\{a_\xi:\xi<\alpha\}=A$。令 $a_\xi\preceq a_\eta\iff\xi\le\eta$，则任一非空子集 $B\subseteq A$ 对应非空序数集 $\{\xi:a_\xi\in B\}$，取其中最小者即得 $B$ 的最小元，故 $\preceq$ 是 $A$ 上的良序。$\square$

**Zorn 引理**（Zorn's lemma）是良序定理的另一种常用形式：若偏序集 $(P,\le)$ 的每条链都有上界，则 $P$ 有极大元。命题演算与谓词演算的完全性证明都需要“把一个相容公式集扩张为极大相容集”，用的正是这一形式。选择公理、良序定理、Zorn 引理三者在 ZF 中等价，因此可以按论证方便任选其一。

良序的价值在于把归纳法从 $\mathbb{N}$ 推广到任意集合：在良序集 $(A,\preceq)$ 上，“若所有前驱都满足 $P$ 则当前元素满足 $P$”可以推出全体元素满足 $P$，这就是**超限归纳法**（transfinite induction）。第 2 章的公式复杂度归纳、第 4 章的证明长度归纳都是它的特例。

## 例题

!!! example "例 5.1（Peano 公理下证明结合律）"
    在 Peano 系统中，加法由 $a+0=a$ 与 $a+S(b)=S(a+b)$ 递归定义。证明 $(a+b)+c=a+(b+c)$ 对一切自然数 $a,b,c$ 成立。

??? note "解答"
    对 $c$ 作归纳。$c=0$ 时 $(a+b)+0=a+b=a+(b+0)$，两端都由加法的第一条递归式得到。
    
    设 $(a+b)+c=a+(b+c)$，则

    $$(a+b)+S(c)=S\bigl((a+b)+c\bigr)=S\bigl(a+(b+c)\bigr)=a+S(b+c)=a+\bigl(b+S(c)\bigr),$$

    其中第一步与最后一步用 $x+S(y)=S(x+y)$，中间一步用归纳假设。由归纳原理，结论对一切 $c$ 成立。$\square$

!!! example "例 5.2（配对函数）"
    证明 $\mathbb{N}\times\mathbb{N}$ 可数，即构造一个双射 $\mathbb{N}\times\mathbb{N}\to\mathbb{N}$。

??? note "解答"
    令 $\pi(m,n)=2^m(2n+1)-1$。任一正整数 $k$ 唯一写成 $k=2^m\cdot q$，其中 $q$ 为奇数，而奇数 $q$ 唯一写成 $2n+1$。于是

    $$\pi(m,n)+1=2^m(2n+1)\longleftrightarrow k$$

    给出的对应是一一的：给定 $(m,n)$ 得唯一的 $k$，给定 $k$ 也唯一还原出 $(m,n)$。故 $\pi$ 是 $\mathbb{N}\times\mathbb{N}$ 到 $\mathbb{N}$ 的双射，$\mathbb{N}\times\mathbb{N}$ 可数。$\square$

!!! example "例 5.3（对角线再论证）"
    设 $S$ 是全部 $0$-$1$ 无穷序列构成的集合。证明 $S$ 不可数，并指出这与“$\mathbb{R}$ 不可数”的关系。

??? note "解答"
    若 $S$ 可数，则可枚举 $S=\{s^{(0)},s^{(1)},\dots\}$，其中 $s^{(i)}=(s^{(i)}_0,s^{(i)}_1,\dots)$。定义新序列 $t=(t_0,t_1,\dots)$ 为

    $$t_n=1-s^{(n)}_n .$$

    则 $t\in S$，但对每个 $n$ 都有 $t_n\neq s^{(n)}_n$，故 $t\neq s^{(n)}$。于是 $t$ 不在枚举之中，与“枚举了全部元素”矛盾，$S$ 不可数。
    
    $\mathbb{R}$ 与 $S$ 之间存在几乎双射的对应（二进制展开），剔除可数个双重表示后再补上，即得 $|\mathbb{R}|=|S|$，故 $\mathbb{R}$ 不可数。$\square$

!!! example "例 5.4（用商集从 $\mathbb{N}$ 造出 $\mathbb{Z}$）"
    在 $\mathbb{N}\times\mathbb{N}$ 上定义 $(a,b)\sim(c,d)\iff a+d=c+b$（即“$a-b=c-d$”）。验证 $\sim$ 是等价关系，并说明商集就是整数集。

??? note "解答"
    自反性与对称性显然。传递性：若 $a+d=c+b$ 且 $c+f=e+d$，两式相加得 $a+d+c+f=c+b+e+d$，消去 $c+d$ 得 $a+f=e+b$，即 $(a,b)\sim(e,f)$。
    
    每个等价类 $[(a,b)]$ 对应整数 $a-b$：$a\ge b$ 时它就是 $a-b$ 本身，$a<b$ 时它是负的 $b-a$；反之每个整数都这样出现，且由上述传递性计算可知对应唯一。故 $\mathbb{N}\times\mathbb{N}/\sim$ 与 $\mathbb{Z}$ 一一对应，且加法 $[(a,b)]+[(c,d)]=[(a+c,b+d)]$ 良定义。$\square$

## 习题

1. 证明：可数集的任意子集可数；有限个可数集之并可数。
2. 用 Peano 公理证明 $S(n)\neq n$ 对一切 $n\in N$ 成立。
3. 设 $A$ 是全体代数数（某个非零整系数多项式的根）之集，证明 $A$ 可数，并由此说明超越数存在。
4. 证明 $(0,1)$ 与 $\mathbb{R}$ 等势，并写出两个方向上的单射。

??? note "习题答案"
    **1.** 设 $A$ 可数。若 $A$ 有限，其子集必有限；若 $\mathbb{N}\to A$ 是双射 $n\mapsto a_n$，则 $B\subseteq A$ 的元素在枚举中的下标集 $I=\{n:a_n\in B\}$ 给出双射 $I\to B$，而 $I\subseteq\mathbb{N}$ 至多可数，故 $B$ 可数。有限个可数集之并可数由配对函数逐次合并即得：$\mathbb{N}\times\mathbb{N}\to\mathbb{N}$ 可数，故二元并、进而有限并都可数。
    
    **2.** 令 $M=\{n\in N: S(n)\neq n\}$。$S(0)\neq 0$ 由 Peano 公理第 1 条给出，故 $0\in M$。设 $n\in M$，即 $S(n)\neq n$；若 $S(S(n))=S(n)$，由 $S$ 是单射得 $S(n)=n$，与 $n\in M$ 矛盾，故 $S(S(n))\neq S(n)$，即 $S(n)\in M$。由归纳原理 $M=N$。
    
    **3.** 固定 $n$，整系数 $n$ 次多项式只有可数多个（$\mathbb{Z}^{n+1}$ 可数），每个多项式至多有 $n$ 个根，故 $n$ 次代数数之集可数；于是 $A$ 是可数个可数集之并，可数。而 $\mathbb{R}$ 不可数，故 $\mathbb{R}\setminus A$ 非空——超越数存在且不可数多。
    
    **4.** 单射 $(0,1)\to\mathbb{R}$ 取恒等映射。反方向取 $f(x)=\dfrac{1}{2}+\dfrac{1}{\pi}\arctan x$，它把 $\mathbb{R}$ 单射进 $(0,1)$。由 Cantor–Bernstein 定理（定理 1.1），$|(0,1)|=|\mathbb{R}|$。

## 相关页面

- 后续：[命题演算](propositional.md)、[谓词演算](predicate.md)、[形式算术与递归函数](formal-arithmetic.md)、[不完备性定理](incompleteness.md)
- 本区目录：[数理逻辑](index.md)
- 应用：[图的基本概念](../../graph/basics.md)（集合、映射与等价关系的直接使用）
- 附录：[符号表](../../appendix/notation.md)、[术语表（中英对照）](../../appendix/glossary.md)、[学习路线图](../../appendix/roadmap.md)

## 教材出处

教材：*数理逻辑*（214 页扫描版），第 0 章“预备知识”，PDF p.11–16（0.1 集论初等概念、0.2 Peano 自然数公理、0.3 可数集）。选择公理与良序定理按标准表述补充。
