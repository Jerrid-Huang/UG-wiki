# 递归论：递归函数与可计算性

前几页把“可表示”当作 $\mathrm{KN}$ 内部的概念，把“可证性”当作待分析的对象。本页把这些线索集中成递归论的主线：从初始函数生成递归函数，经递归关系、递归可枚举集与算术集，最后到达 Turing 机与 Turing 论题。它们共同回答同一个问题——“能行可计算”究竟是什么意思。

!!! tip "前置与后续"
    前置：[形式算术与递归函数](formal-arithmetic.md)（可表示性、Gödel 编码）、[谓词演算](predicate.md)（语义与解释）。后续：[不完备性定理](incompleteness.md)（递归可枚举性与可表示性用于自指论证）、[NP 完全性](../../misc/np.md)（可判定性的复杂度视角）。

本页只使用可数语言：所有对象都可以用自然数编号，这正是 Gödel 配数能施行的前提。

可按“初始函数 → 递归关系 → 可表示性 → 递归可枚举集 → Turing 机”的顺序阅读。

## 1. 递归函数

“能行可计算”的严格化是从三个谁都会算的函数开始的：谁都能把 $0$ 算出来，谁都能加一，谁都能在有限个输入中挑出第 $i$ 个。由它们出发反复套用三种运算，就得到递归函数。

!!! abstract "定义 1.1（初始函数与递归函数）"
    下列三个函数称为**初始函数**：零函数 $Z(n)=0$；后继函数 $S(n)=n+1$；投影 $P^k_i(n_1,\dots,n_k)=n_i$（$1\le i\le k$）。

    由初始函数出发，经有限次使用下面三种运算得到的函数称为**递归函数**：1. **复合** $h(\vec n)=f\bigl(g_1(\vec n),\dots,g_m(\vec n)\bigr)$；2. **原始递归** $h(\vec n,0)=f(\vec n)$，$h(\vec n,n+1)=g(\vec n,n,h(\vec n,n))$；3. **μ 算子** $h(\vec n)=\mu y\,R(\vec n,y)$（取最小使 $R$ 成立的 $y$，无此 $y$ 则无定义）。

    只用前两种运算得到的函数称为**原始递归函数**（primitive recursive function）。

!!! abstract "定理 1.1（过程值递归）"
    设 $h$ 为 $k+2$ 元递归函数，$f$ 满足 $f(\vec n,n)=h\bigl(\vec n,n,f^{\sharp}(\vec n,n)\bigr)$，其中 $f^{\sharp}(\vec n,n)=\prod_{x<n}p_x^{f(\vec n,x)}$。则 $f$ 是递归函数。

??? note "证明（过程值递归）"
    **要证**：满足过程值递归条件的 $f$ 是递归函数。

    **已知**：$h$ 递归；定义 1.1 的三种运算；$f^{\sharp}(\vec n,0)=1$，$f^{\sharp}(\vec n,n+1)=f^{\sharp}(\vec n,n)\cdot p_n^{h(\vec n,n,f^{\sharp}(\vec n,n))}$。

    **第一步**：对 $n$ 用原始递归可算出 $f^{\sharp}$：上式右边是 $f^{\sharp}(\vec n,n)$ 与 $h$ 的复合。**第二步**：$f(\vec n,n)=h(\vec n,n,f^{\sharp}(\vec n,n))$ 是复合，故 $f$ 是递归函数。$\square$

例 1.1（Fibonacci 函数）说明了原始递归能做什么：$f(0)=1$，$f(1)=2$，$f(n+2)=f(n)+f(n+1)$。用原始递归的变形（对 $n$ 归纳时同时保留两个值）即可算出它，故 Fibonacci 函数是原始递归的。μ 算子把函数类扩大到“部分函数”：搜索可能永不终止，于是函数可能无定义。

不是所有可计算函数都是原始递归的：Ackermann 函数 $A(0,n)=n+1$，$A(m+1,0)=A(m,1)$，$A(m+1,n+1)=A(m,A(m+1,n))$ 是递归的，却不是原始递归的。这说明 μ 算子不能省。

!!! abstract "定理 1.2（原始递归函数的闭包性质）"
    原始递归函数对复合与原始递归封闭；加法、乘法、$n^m$、$n!$ 与符号函数 $\operatorname{sg}$ 都是原始递归函数。

??? note "证明"
    **要证**：上述函数都是原始递归函数。

    **已知**：定义 1.1 的原始递归运算。

    **第一步**：加法由 $a+0=a$、$a+S(b)=S(a+b)$ 原始递归定义；乘法同理。**第二步**：$n^m$、$n!$ 用嵌套的原始递归定义；$\operatorname{sg}(0)=0$、$\operatorname{sg}(n+1)=1$ 亦然。$\square$

## 2. 递归关系与递归集

关系的递归性不另起炉灶，而是看它的特征函数能不能算。特征函数把“是不是”的问题化归为“算出来是 0 还是 1”的问题，后面的“可判定”也由此而来。

!!! abstract "定义 2.1（递归关系、递归集）"
    设 $R\subseteq\mathbb N^k$，其**特征函数** $C_R:\mathbb N^k\to\{0,1\}$ 由 $C_R(\vec n)=1\iff\vec n\in R$ 定义。若 $C_R$ 是递归函数，称 $R$ 为**递归关系**；一元递归关系称为 $\mathbb N$ 的**递归集**（recursive set）。

!!! abstract "定理 2.1（递归关系的封闭性）"
    若 $R,S\subseteq\mathbb N^k$ 是递归关系，则 $\overline R$、$R\cup S$、$R\cap S$ 与 $R\times S$ 都是递归关系；有界量词 $\exists x<y$ 与 $\forall x<y$ 保持递归性。

??? note "证明"
    **要证**：上述各关系与有界量词在递归关系上封闭。

    **已知**：定义 2.1 的特征函数；定义 1.1 的复合、原始递归与 μ 算子。

    **第一步**：$C_{\overline R}=1-C_R$，$C_{R\cup S}=\max(C_R,C_S)$（或 $C_R+C_S-C_RC_S$），$C_{R\cap S}=C_R\cdot C_S$，都是把已给递归函数复合。**第二步**：$\exists x<y\,R(\vec n,x)$ 的特征函数为 $1-\prod_{x<y}(1-C_R(\vec n,x))$，是对 $y$ 原始递归定义的；全称形式取 $\prod_{x<y}C_R$ 同理。$\square$

## 3. 递归函数的可表示性

“可表示”是 $\mathrm{KN}$ 内部的语法性质：要求对每个具体输入，系统都能证明 $A(\bar n, y)$ 恰好在 $y=\overline{f(\vec n)}$ 时成立。“递归”是数论内的可计算性质。两者的重合是 Gödel 论证的基石。

!!! abstract "定理 3.1（递归函数的可表示性）"
    每个（处处有定义的）递归函数都在 $\mathrm{KN}$ 中可表示；每个递归关系也在 $\mathrm{KN}$ 中可表示（$\mathrm{REC}\subseteq\mathrm{REP}$）。

??? note "证明"
    **要证**：每个处处有定义的递归函数 $f$ 在 $\mathrm{KN}$ 中可表示，即存在 $A(\vec x,y)$ 使 $\mathrm{KN}\vdash\forall y\bigl(A(\overline{\vec n},y)\leftrightarrow y=\overline{f(\vec n)}\bigr)$。

    **已知**：可表示的定义（[形式算术与递归函数](formal-arithmetic.md) 定义 3.1）、定义 1.1 的递归函数生成方式。

    **第一步（初始函数）**：零函数取 $A(x,y):=y=0$，后继函数取 $A(x,y):=y=Sx$，投影取 $A(\vec x,y):=y=x_i$，逐一验证 $\forall y$ 等价式。**第二步（复合）**：用 $\exists y_1\cdots\exists y_m(A_{g_1}\land\cdots\land A_{g_m}\land A_h)$，从见证唯一性得等价式。**第三步（原始递归）**：用序列编码数 $w$ 编码长度 $n+1$ 的 $y_0,\dots,y_n$，再对 $n$ 用归纳模式 (N7) 证其存在唯一。**第四步（μ 算子）**：取 $A:=A_R(\vec x,y)\land\forall z<y\,\neg A_R(\vec x,z)$，由 $R$ 的表示性。</br>**结论**：递归函数与递归关系都可表示。$\square$

!!! abstract "定理 3.2（可表示函数的递归性）"
    在 $\mathrm{KN}$ 中可表示的（全）函数都是递归函数（$\mathrm{REP}\subseteq\mathrm{REC}$）。

??? note "证明"
    **要证**：可表示函数 $f$ 是递归函数。

    **已知**：可表示的定义；$\mathrm{KN}$ 的证明可机械枚举与检查。

    **第一步**：$\mathrm{KN}\vdash A(\overline{\vec n},\overline m)$ 是可判定的；逐一枚举 $m$ 并检查，由 $\forall y$ 等价式的唯一性恰在 $m=f(\vec n)$ 时停止。**第二步**：此搜索是递归过程，故 $f$ 递归。$\square$

可表示性的要求是语法性的：它只说“$\mathrm{KN}$ 能证明”，不涉及标准模型中的真假；因此可表示性与递归性的等价完全在形式系统内部可验证。

## 4. 递归可枚举集与算术集

有一类集合只能被“逐个列出”，未必能“在有限步内否定”：这就是递归可枚举集。把量词加到递归关系上，又得到算术可定义的集合，它刻画了算术语言能表达的总体。

!!! abstract "定义 4.1（递归可枚举集）"
    空集以及一元递归函数的值域称为**递归可枚举集**（recursively enumerable，r.e.）。等价地，$A=\{n:\exists y\,R(n,y)\}$，其中 $R$ 是递归关系。

!!! abstract "定理 4.1（递归可枚举集的性质）"
    (1) 递归集一定是递归可枚举集；其逆不成立。(2) 若 $A$ 与 $\overline A$ 都是递归可枚举集，则 $A$ 是递归集。(3) 全体 $\mathrm{KN}$ 可证公式的 Gödel 数集 $\mathrm{TH}$ 是递归可枚举集而非递归集。

??? note "证明"
    **要证**：上述三条。

    **已知**：定义 4.1；递归函数的定义 1.1；[形式算术与递归函数](formal-arithmetic.md) 的 $\mathrm{PRF}$ 递归性。

    **第一步**：$A$ 递归时 $n\in A\iff\exists y\,(y=1\land C_A(n)=1)$。**第二步**：设 $A,\overline A$ 分别为一元递归函数 $f,h$ 的值域，则 $C_A(n)=1\iff$ 最小的 $x$ 使 $f(x)=n$ 或 $h(x)=n$ 出现，由 μ 算子定义，故 $A$ 递归。**第三步**：$\mathrm{TH}=\{y:\exists x\,\mathrm{Prf}(x,y)\}$，$\mathrm{Prf}$ 是原始递归的。$\square$

!!! abstract "定义 4.2（算术集）"
    若存在 $\mathrm{KN}$ 的公式 $A(x_1,\dots,x_k)$ 使 $\vec n\in R\iff\bigl|A(\overline{\vec n})\bigr|_{\mathbb N}=1$（$\mathbb N$ 为标准模型），称 $R$ 为**算术关系**；一元情形称为**算术集**（arithmetically definable set）。

!!! abstract "定理 4.2（递归可枚举集必为算术集）"
    每个递归可枚举集都是算术集；每个递归关系都是算术关系。进一步，$\mathrm{TH}$ 与 $\overline{\mathrm{TH}}$ 都是算术集，而全体真算术语句的 Gödel 数集 $\mathrm{TR}$ 不是算术集（Tarski）。

??? note "证明"
    **要证**：递归可枚举集是算术集；$\mathrm{TR}$ 不是算术集（见[不完备性定理](incompleteness.md) 定理 5.1，此处只述）。

    **已知**：定义 4.1、4.2；可表示关系由相同公式可定义。

    **第一步**：$A$ 为 $f$ 的值域，$f$ 的表示公式为 $p(x,y)$，则 $n\in A\iff\exists x\,|p(x,\overline n)|_{\mathbb N}=1$。**第二步**：$\overline{\mathrm{TH}}$ 由 $\neg p(x)$ 定义。$\square$

!!! abstract "定义 4.3（算术层级）"
    把定义 4.2 中的公式按量词前缀分类：$\Sigma_1$ 形如 $\exists x\,R$（$R$ 递归），$\Pi_1$ 对其否定；$\Sigma_{n+1}=\exists\vec x\,\Pi_n$，$\Pi_{n+1}$ 对偶。递归可枚举集恰是 $\Sigma_1$ 可定义的集，递归集则是 $\Delta_1$（同为 $\Sigma_1$ 与 $\Pi_1$）。

量词越多，可定义的集合越复杂；这条算术层级与递归可枚举性互为表里。

## 5. Turing 机与 Turing 论题

Turing 用一台理想化的机器把“能行可计算”变成了机器概念：一条无穷带、一个读写头与有限条指令。它是独立于递归函数给出的另一种精确化，两者最终被证明等价。

!!! abstract "定义 5.1（Turing 机与 Turing 论题）"
    一台 **Turing 机**由有限字母表 $\Sigma\supseteq\{0\}$、有限内部状态集 $Q$（含初始状态 $q_0$）与有限条指令组成：每条指令说“在状态 $q$ 读到字母 $a$ 时，改写为 $b$、左移或右移、转入状态 $q'$”。

    **Turing 论题**（Turing thesis）：凡能行可计算的函数都可由一台 Turing 机计算；反之亦然。它是关于“能行可计算”这一直观概念的约定，不是证明得到的定理。

!!! abstract "定理 5.1（停机问题不可判定）"
    不存在算法 $H(e,n)$ 判定“第 $e$ 台 Turing 机在输入 $n$ 上是否停机”。

??? note "证明"
    **要证**：这样的 $H$ 不存在。

    **已知**：Turing 机的指令表可枚举编号（定义 5.1）。

    **第一步**：若 $H$ 存在，构造 $P$：输入 $e$ 时先算 $H(e,e)$，答“停机”则 $P$ 死循环，答“不停机”则停机。**第二步**：取 $P$ 的编号 $p$，考察 $P(p)$：两种回答都与 $P$ 的行为矛盾，故 $H$ 不存在。$\square$

## 6. Church 论题与可计算性的边界

Church 论题把“能行可计算”的直观概念与递归函数等同起来：一个函数能行可计算，当且仅当它是递归函数。Turing 机、λ 演算、Post 系统给出的可计算性概念彼此等价，因此这个约定不依赖具体的模型。

!!! abstract "定理 6.1（Church–Turing 论题）"
    一个函数是能行可计算的，当且仅当它是递归函数；由 Turing 机、λ 演算、Post 系统给出的可计算性定义与递归函数等价。这是约定而非可证定理。

!!! abstract "定理 6.2（不可判定性的两个层次）"
    停机问题与“程序是否输出 0”都不可判定，而它们在递归可枚举性上属于同一层：问题的解集是递归可枚举的，其补集不是。

!!! abstract "定理 6.3（归约）"
    若 $A$ 可归约到 $B$（能用判定 $B$ 的算法判定 $A$），则 $B$ 可判定蕴含 $A$ 可判定；等价地，$A$ 不可判定蕴含 $B$ 不可判定。

归约把本章的不可能结果串起来：停机问题归约到“程序是否输出 0”，一阶逻辑的有效性判定归约到 $\mathrm{Th}(\mathrm{KN})$ 的成员判定（[不完备性定理](incompleteness.md) 定理 4.1）。这就是 Church 论题给出的“不可判定”的实际含义：不存在任何算法。

## 例题

!!! example "例 7.1（μ 算子的用法）"
    用 μ 算子写出 $h(n)=\lfloor\sqrt n\rfloor$。

??? note "解答"
    先由原始递归造 $g(n,y)=(y+1)^2$，令 $h(n)=\mu y\,(g(n,y)>n)$。最小这样的 $y$ 正是 $\lfloor\sqrt n\rfloor$；$y=n$ 时不等式成立，故 $h$ 是全函数。$\square$

!!! example "例 7.2（用停机问题作归约）"
    说明“程序是否输出 0”不可判定。

??? note "解答"
    若有一个判定“程序是否输出 0”的算法，则可把任意输入 $e$ 的 Turing 机改写为“若停机则输出 0，否则不停机”的程序，再调用该算法即能判定停机问题；与定理 5.1 矛盾。$\square$

!!! example "例 7.3（原始递归的边界）"
    说明为什么 Ackermann 函数不是原始递归的。

??? note "解答"
    Ackermann 函数满足 $A(0,n)=n+1$，$A(m+1,0)=A(m,1)$，$A(m+1,n+1)=A(m,A(m+1,n))$。它的值增长比任何原始递归函数都快；对所有原始递归函数 $f$，都存在 $n_0$ 使 $f(n)<A(n,n)$ 对 $n\ge n_0$ 成立。故 $A$ 不是原始递归的，但定义式给出递归算法。$\square$

## 习题

1. 证明：若 $R$ 是递归关系，则 $\{(\vec n,m):R(\vec n)\land m\le n\}$ 也是递归关系。
2. 证明：递归可枚举集的无限子集未必递归可枚举的（举例说明）。
3. 用过程值递归说明原始递归函数都有原始递归的 $f^{\sharp}$ 编码。

??? note "习题答案"
    **1.** 特征函数 $C(\vec n,m)=C_R(\vec n)\cdot C_{\le}(m,n)$ 是递归函数的复合。$\square$

    **2.** 例如全体可证公式的 Gödel 数集 $\mathrm{TH}$ 是递归可枚举的，而其任意子集不一定：由 $\mathrm{TH}$ 的不可递归性即可说明。

    **3.** 由 $f^{\sharp}(\vec n,0)=1$ 与 $f^{\sharp}(\vec n,n+1)=f^{\sharp}(\vec n,n)\cdot p_n^{f(\vec n,n)}$ 对 $n$ 作原始递归即可。

## 相关页面

- 递归论与[形式算术与递归函数](formal-arithmetic.md)互为一体两面的术语表可查[术语表（中英对照）](../../appendix/glossary.md)。

- 前置：[形式算术与递归函数](formal-arithmetic.md)、[谓词演算](predicate.md)、[预备知识：集合、Peano 公理与可数集](preliminaries.md)
- 后续：[不完备性定理](incompleteness.md)
- 本区目录：[数理逻辑](index.md)
- 计算视角：[NP 完全性](../../misc/np.md)、[递归式与主定理](../../algo/recurrences.md)
- 附录：[符号表](../../appendix/notation.md)
