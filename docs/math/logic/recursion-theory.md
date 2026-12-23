# 递归论：递归函数与可计算性

本页承接[形式算术与递归函数](formal-arithmetic.md) 的算术化工作，用递归函数与 Turing 机两种方式刻画“能行可计算”，并引入递归可枚举集与算术层级。这些概念是[不完备性定理](incompleteness.md) 中不可判定性论证的直接工具，也划出了“能列出”与“能判定”的界线。

!!! tip "前置与后续"
    前置：[形式算术与递归函数](formal-arithmetic.md)（$\mathrm{KN}$、可表示性、Gödel 编码）；[谓词演算](predicate.md)（解释与语义）。后续：[不完备性定理](incompleteness.md)（递归可枚举性与可判定性用于不可判定性论证）；[NP 完全性](../../cs/algo/topics/np.md)（可判定性的复杂度视角）。

本页与[形式算术与递归函数](formal-arithmetic.md) 分工：递归函数的生成、可表示性的完整证明与过程值递归在该页（定义 4.1、定理 5.1–5.2、定理 6.2）；本页只复述可表示性的陈述并给出引用，重点展开递归关系、递归可枚举集、算术层级与机器模型。

## 1. 递归函数

“能行可计算”的严格化从三个直接可算的函数开始：算零、加一、取投影。把它们反复套用复合、原始递归与 μ 算子，就得到递归函数。

!!! abstract "定义 1.1（初始函数与递归函数）"
    下列函数称为**初始函数**：零函数 $Z(n)=0$，后继函数 $S(n)=n+1$，投影 $P^k_i(n_1,\dots,n_k)=n_i$（$1\le i\le k$）。

    由初始函数出发，经有限次使用下列三种运算得到的（可能部分定义的）函数称为**递归函数**（recursive function）；除此之外没有别的递归函数。

    1. **复合**（composition）：$h(\vec n)=f\bigl(g_1(\vec n),\dots,g_m(\vec n)\bigr)$；
    2. **原始递归**（primitive recursion）：$h(\vec n,0)=f(\vec n)$，$h(\vec n,k+1)=g\bigl(\vec n,k,h(\vec n,k)\bigr)$；
    3. **μ 算子**（minimalization）：对关系 $R\subseteq\mathbb{N}^{k+1}$，$h(\vec n)=\mu y\,R(\vec n,y)$，即最小的 $y$ 使 $R(\vec n,y)$ 成立；若这样的 $y$ 存在，则 $h(\vec n)$ 有定义，否则 $h(\vec n)$ **无定义**。

    只用复合与原始递归得到的函数称为**原始递归函数**（primitive recursive function）。对每个输入都有定义的函数称为**全函数**（total function）。

μ 算子允许函数在某些输入上无定义，因此递归函数可能是部分函数。Ackermann 函数由 $A(0,n)=n+1$、$A(m+1,0)=A(m,1)$、$A(m+1,n+1)=A(m,A(m+1,n))$ 定义，它处处有定义、是递归的，却不是原始递归的，这说明 μ 算子不可省。

!!! abstract "命题 1.2（原始递归的算术函数）"
    加法、乘法、截断减法 $a\dot{-}b$（$a-b$ 与 $0$ 中的较大者）、$n^m$、$n!$ 与符号函数 $\operatorname{sg}$（$\operatorname{sg}(0)=0$，$\operatorname{sg}(n+1)=1$）都是原始递归函数。

??? note "证明"
    **要证**：上述函数都能由初始函数经复合与原始递归得到。

    **已知**：定义 1.1 的初始函数、复合与原始递归。

    **第一步（加法与乘法）**：加法由 $a+0=a$、$a+S(b)=S(a+b)$ 对第二变元原始递归定义；乘法由 $a\cdot0=0$、$a\cdot S(b)=a\cdot b+a$ 定义，其中 $a$ 作为参数。

    **第二步（截断减法）**：前驱函数 $P(0)=0$、$P(n+1)=n$ 是原始递归的，因为递归式右边只用到投影与常数；再取 $a\dot{-}0=a$、$a\dot{-}S(b)=P(a\dot{-}b)$，即得截断减法。

    **第三步（幂、阶乘与符号函数）**：$n^0=1$、$n^{m+1}=n^m\cdot n$；$0!=1$、$(n+1)!=n!\cdot(n+1)$；$\operatorname{sg}(0)=0$、$\operatorname{sg}(n+1)=1$。三者都由定义 1.1 的原始递归式给出。$\square$

由可算的函数可以判断自然数关系：只要关系的特征函数能算，就能对每个输入给出“是”或“否”的答案。

## 2. 递归关系与递归集

关系的递归性通过特征函数定义：把“是否满足”化归为“算出 $0$ 还是 $1$”。这一节为递归可枚举集与可判定性准备语言。

!!! abstract "定义 2.1（特征函数、递归关系与递归集）"
    设 $R\subseteq\mathbb{N}^k$，其**特征函数**（characteristic function）$\chi_R:\mathbb{N}^k\to\{0,1\}$ 由 $\chi_R(\vec n)=1\iff\vec n\in R$ 定义。若 $\chi_R$ 是递归函数，则称 $R$ 为**递归关系**（recursive relation），此时也称 $R$ **可判定**（decidable）：存在有限步内总能给出“是/否”答案的机械判定过程。一元递归关系称为 $\mathbb{N}$ 的**递归集**（recursive set）。

!!! abstract "定理 2.2（递归关系的封闭性）"
    设 $R,S\subseteq\mathbb{N}^k$ 是递归关系。则 $\overline R$、$R\cup S$、$R\cap S$ 与 $R\times S$ 是递归关系；有界量词 $\exists x<y$ 与 $\forall x<y$ 保持递归性。

??? note "证明"
    **要证**：这些运算与有界量词作用在递归关系上仍得递归关系。

    **已知**：定义 2.1；命题 1.2（加法、乘法、截断减法、$\operatorname{sg}$ 原始递归）；定义 1.1 的复合与原始递归。

    **第一步（布尔运算）**：$\chi_{\overline R}=1\dot{-}\chi_R$，$\chi_{R\cup S}=\operatorname{sg}(\chi_R+\chi_S)$，$\chi_{R\cap S}=\chi_R\cdot\chi_S$，$R\times S$ 的特征函数为 $\chi_R(\vec n)\chi_S(\vec m)$。这些都是递归函数的复合。

    **第二步（有界量词）**：$T(\vec n,y):\iff\exists x<y\,R(\vec n,x)$ 的特征函数为

    $$\chi_T(\vec n,y)=1\dot{-}\prod_{x<y}\bigl(1\dot{-}\chi_R(\vec n,x)\bigr),$$

    它是对 $y$ 原始递归定义的（$y=0$ 时为空乘积 $1$）；全称形式取 $\prod_{x<y}\chi_R(\vec n,x)$，同理。

    **结论**：所以所列关系都是递归关系。$\square$

## 3. 递归函数的可表示性

**可表示性**是 $\mathrm{KN}$ 内部的语法性质：对每个具体输入，$\mathrm{KN}$ 都能证明输出值唯一。它与元语言中“递归”的重合，使 Gödel 自指论证可以谈论“可计算性”。完整证明在[形式算术与递归函数](formal-arithmetic.md)，本页只复述结论。

称全函数 $f:\mathbb{N}^k\to\mathbb{N}$ 在 $\mathrm{KN}$ 中**可表示**，若存在公式 $A(x_1,\dots,x_k,y)$，使对每个 $\vec n$ 有

$$\mathrm{KN}\vdash\forall y\bigl(A(\overline{\vec n},y)\leftrightarrow y=\overline{f(\vec n)}\bigr);$$

关系 $R\subseteq\mathbb{N}^k$ **可表示**是指存在公式 $A(x_1,\dots,x_k)$，使 $R(\vec n)$ 成立时 $\mathrm{KN}\vdash A(\overline{\vec n})$、不成立时 $\mathrm{KN}\vdash\neg A(\overline{\vec n})$。

完整定义见[形式算术与递归函数](formal-arithmetic.md) 定义 3.1。记 $\mathrm{REC}$ 为递归函数类，$\mathrm{REP}$ 为在 $\mathrm{KN}$ 中可表示的全函数类。

!!! abstract "定理 3.1（递归函数的可表示性）"
    每个处处有定义的递归函数都在 $\mathrm{KN}$ 中可表示；每个递归关系也在 $\mathrm{KN}$ 中可表示。函数情形即 $\mathrm{REC}\subseteq\mathrm{REP}$。完整证明见[形式算术与递归函数](formal-arithmetic.md) 定理 5.1。

!!! abstract "定理 3.2（可表示函数的递归性）"
    若 $f:\mathbb{N}^k\to\mathbb{N}$ 在 $\mathrm{KN}$ 中可表示，则 $f$ 是递归函数，即 $\mathrm{REP}\subseteq\mathrm{REC}$。完整证明见[形式算术与递归函数](formal-arithmetic.md) 定理 5.2。

可表示性只涉及 $\vdash$：它说的是 $\mathrm{KN}$ 能证明什么，而不是标准模型中哪些式子为真。下一节转向只能枚举而不能判定的集合。

## 4. 递归可枚举集与算术层级

**递归可枚举**（r.e.）集是“能被某个程序逐步列出”的集合。它比递归集弱：列出元素不保证对不在集合中的数给出否定回答。把量词加到递归关系上，又得到算术集与算术层级。

!!! abstract "定义 4.1（递归可枚举集）"
    集合 $A\subseteq\mathbb{N}$ 称为**递归可枚举的**（recursively enumerable, r.e.），若存在递归关系 $R\subseteq\mathbb{N}^2$ 使

    $$A=\{n:\exists y\,R(n,y)\}.$$

    等价地，$A$ 是某个部分递归函数的值域，或存在程序能逐个输出 $A$ 的元素（可能永不终止）。与可判定相比，r.e. 只保证“成员能被列出”，不保证“非成员能被判定”。

!!! abstract "定理 4.2（递归可枚举集的性质）"
    (1) 每个递归集都是递归可枚举集。(2) 若 $A$ 与 $\overline A$ 都是递归可枚举集，则 $A$ 是递归集。

??? note "证明"
    **要证**：上述两条。

    **已知**：定义 1.1、定义 2.1、定理 2.2、定义 4.1。

    **第一步（(1)）**：若 $A$ 递归，则 $n\in A\iff\exists y\,(y=1\land\chi_A(n)=1)$，括号内是递归关系，故 $A$ 是 r.e. 集。

    **第二步（(2)）**：设 $A=\{n:\exists y\,R(n,y)\}$、$\overline A=\{n:\exists y\,S(n,y)\}$，$R,S$ 递归。对给定 $n$，依次检验 $y=0,1,2,\dots$ 时 $R(n,y)$ 或 $S(n,y)$ 是否成立；因 $A\cup\overline A=\mathbb{N}$，总会在有限步内首次遇到成立的情形，据成立的是 $R$ 还是 $S$ 即可判定 $n\in A$。这个搜索由 μ 算子实现，故 $A$ 可判定，从而是递归集。

    **结论**：两条结论成立。$\square$

!!! abstract "定义 4.3（算术集与算术层级）"
    集合 $A\subseteq\mathbb{N}$ 称为**算术集**（arithmetically definable set），若存在 $\mathrm{KN}$ 的公式 $B(x)$ 使

    $$n\in A\iff(\mathbb{N},0,S,+,\cdot)\models B(\overline n),$$

    其中 $\mathbb{N}$ 是标准模型，解释与语义见[谓词演算](predicate.md)。按前束范式中量词前缀的形状分类：$\Sigma_1$ 为 $\exists x_1\cdots\exists x_k R$（$R$ 递归关系），$\Pi_1$ 为 $\Sigma_1$ 的补，$\Sigma_{n+1}$ 是 $\exists\vec x$ 后接 $\Pi_n$ 公式，$\Pi_{n+1}$ 对偶。

    递归可枚举集恰是 $\Sigma_1$ 可定义的集合；递归集恰是 $\Delta_1=\Sigma_1\cap\Pi_1$ 的集合（由定理 4.2）。

量词每增加一层，可定义的集合就更复杂。这条层级与递归可枚举性一起，为[不完备性定理](incompleteness.md) 的 Tarski 部分提供语言。

## 5. Turing 机、停机问题与 Turing 论题

递归函数从数论侧面刻画能行可计算，Turing 机从机器侧面给出另一种刻画。机器模型还有一个好处：“停机”与否可以严格地提问。

!!! abstract "定义 5.1（Turing 机）"
    一台 **Turing 机**（Turing machine）由有限字母表 $\Sigma$（含空白符号）、有限状态集 $Q$（含初始状态 $q_0$）与有限条指令组成。每条指令规定：在状态 $q$ 读到字母 $a$ 时，把 $a$ 改写为某个字母 $b$，将读写头左移或右移一格，并转入状态 $q'$。初始时带上写有有限个输入符号，读写头位于起点；机器按指令逐步运行，直到没有可执行的指令时**停机**（halts）。

**Turing 论题**（Turing thesis）：凡能行可计算的函数都可由一台 Turing 机计算；反过来，Turing 机的运行只做有限步机械操作，故它计算的函数是能行的。它主张两种刻画外延相同；这是对“能行可计算”这一直观概念的约定，不是可证明的定理。

**停机问题**（halting problem）：给定 Turing 机的编号 $e$ 与输入 $n$，判定第 $e$ 台 Turing 机是否在有限步内停机。

!!! abstract "定理 5.2（停机问题不可判定）"
    不存在判定停机问题的算法；等价地，不存在 Turing 机 $H$ 对输入 $(e,n)$ 判定第 $e$ 台 Turing 机在输入 $n$ 上是否停机。

??? note "证明"
    **要证**：不存在判定停机问题的算法。

    **已知**：定义 5.1；Turing 论题（任何算法都可由 Turing 机实现）；Turing 机的指令表可按自然数编号。

    **第一步（构造对角机器）**：若算法 $H$ 判定停机问题，由 Turing 论题有一台 Turing 机计算它。构造 Turing 机 $P$：输入 $e$ 时先调用 $H(e,e)$，若 $H$ 回答“停机”，则 $P$ 进入死循环；若回答“不停机”，则 $P$ 停机。

    **第二步（对角线矛盾）**：取 $P$ 的编号 $p$，考察 $P$ 在输入 $p$ 上的行为。若 $P(p)$ 停机，则按 $P$ 的构造 $H(p,p)$ 回答“不停机”，与 $H$ 判定正确矛盾；若 $P(p)$ 不停机，则 $H(p,p)$ 回答“停机”，同样矛盾。

    **结论**：算法 $H$ 不存在，停机问题不可判定。$\square$

!!! abstract "命题 5.3（停机集是 r.e. 但不可判定）"
    集合 $K=\{e:\text{第 }e\text{ 台 Turing 机在输入 }e\text{ 上停机}\}$ 是递归可枚举集，但不是递归集。

??? note "证明"
    **要证**：$K$ 是 r.e. 集且不可判定。

    **已知**：定义 2.1、定义 4.1、定理 5.2。

    **第一步（r.e.）**：关系 $R(e,y)$：“第 $e$ 台机器在输入 $e$ 上 $y$ 步内停机”只需模拟 $y$ 步即可判定，故 $R$ 递归；于是 $K=\{e:\exists y\,R(e,y)\}$ 是 r.e. 集。

    **第二步（不可判定）**：若 $K$ 可判定，则对任意 $(e,n)$，能行地构造忽略输入、只模拟第 $e$ 台机器在输入 $n$ 上运行的 Turing 机 $e'$；第 $e$ 台机器在 $n$ 上停机当且仅当 $e'\in K$，于是停机问题可判定，与定理 5.2 矛盾。

    **结论**：$K$ 是 r.e. 集但不是递归集。$\square$

## 6. Church 论题与归约

Turing 机、递归函数、λ 演算与 Post 系统从不同侧面定义“能行”，它们的外延相同。归约则把一个判定问题转化为另一个，是不可判定性结论的搬运工具。

**Church 论题**（Church thesis）：一个函数能行可计算当且仅当它是递归函数；等价地，当且仅当它可由 Turing 机计算。与 Turing 论题一样，它是把直观概念与形式定义对应的约定，不是定理；λ 演算与 Post 系统的可计算性同样等价于递归函数，因此这个约定不依赖具体模型。

!!! abstract "定义 6.1（归约）"
    设 $A,B\subseteq\mathbb{N}$。若存在递归函数 $f$ 使对每个 $n$ 都有 $n\in A\iff f(n)\in B$，则称 $A$ **可归约到** $B$，记作 $A\le_m B$；$f$ 称为归约函数。直观上，$f$ 把判定 $A$ 的问题转换为判定 $B$ 的问题，且转换本身是能行的。

!!! abstract "定理 6.2（归约保持不可判定性）"
    若 $A\le_m B$，则 $B$ 可判定蕴含 $A$ 可判定；等价地，$A$ 不可判定蕴含 $B$ 不可判定。

??? note "证明"
    **要证**：若 $A\le_m B$ 且 $B$ 可判定，则 $A$ 可判定。

    **已知**：定义 6.1（归约函数 $f$ 递归）；定义 2.1（可判定即特征函数递归）。

    **第一步（判定过程）**：设 $\mathcal B$ 是判定 $B$ 的算法，它对任意 $m$ 在有限步内回答 $m\in B$ 是否成立。

    **第二步（复合）**：判定 $A$ 时，先计算 $f(n)$，再对 $f(n)$ 运行 $\mathcal B$，按其回答输出 $n\in A$ 的答案。因 $n\in A\iff f(n)\in B$，答案正确；计算 $f$ 用递归算法，故全过程有限步终止，$A$ 可判定。

    **结论**：取逆否即得 $A$ 不可判定蕴含 $B$ 不可判定。$\square$

有了归约，[不完备性定理](incompleteness.md) §4–§5 把停机问题、全体 $\mathrm{KN}$ 定理的判定问题与一阶逻辑有效性串成一条不可判定性链条；本页建立的概念在那里直接使用。

## 例题

!!! example "例 7.1（μ 算子与部分函数）"
    设 $R(n,y)$ 表示“第 $n$ 台 Turing 机在输入 $n$ 上 $y$ 步内停机”。说明 $h(n)=\mu y\,R(n,y)$ 是否递归、是否全函数。（μ 算子的全函数情形见[形式算术与递归函数](formal-arithmetic.md) 例 4.1。）

??? note "解答"
    “第 $n$ 台机器在输入 $n$ 上 $y$ 步内停机”只需模拟 $y$ 步即可判定，故 $R$ 是递归关系，$h(n)=\mu y\,R(n,y)$ 是递归函数。但若第 $n$ 台机器在输入 $n$ 上永不停机，就不存在这样的 $y$，$h(n)$ 无定义。因此 $h$ 只是部分递归函数：μ 算子把函数类从全函数扩大到部分函数，这正是停机问题中“停机时间”函数的来源。$\square$

!!! example "例 7.2（用停机问题作归约）"
    说明“程序是否输出 $0$”不可判定（即使只考虑 Turing 机在自己的编号上运行的情形）。

??? note "解答"
    把“程序是否输出 $0$”形式化为 $Z=\{e:\text{第 }e\text{ 台 Turing 机在输入 }e\text{ 上最终输出 }0\}$。若 $Z$ 可判定，则对任意 $e$，先能行地构造 Turing 机 $Q_e$：它忽略自己的输入，只模拟第 $e$ 台机器在输入 $e$ 上的运行，若停机则输出 $0$，否则继续运行；再判定 $Q_e$ 的编号是否属于 $Z$，就得出第 $e$ 台机器在输入 $e$ 上是否停机。这判定停机集 $K$，与命题 5.3 矛盾。故 $Z$ 不可判定。$\square$

## 习题

1. 设 $R\subseteq\mathbb{N}$ 递归，证明 $A=\{n:\exists y\le n\,R(y)\}$ 是递归集。
2. 举例说明递归可枚举集不一定递归，并说明 μ 算子得到的函数为什么未必是全函数。

??? note "习题答案"
    **1.** $A$ 由有界量词 $\exists y<n+1$ 从递归关系 $R$ 得到，由定理 2.2 保持递归，故 $A$ 是递归集。$\square$

    **2.** 停机集 $K$ 是 r.e. 集但不是递归集（命题 5.3），故 r.e. 不蕴含递归。μ 算子定义 $h(\vec n)=\mu y\,R(\vec n,y)$，若没有 $y$ 使 $R(\vec n,y)$ 成立，则 $h(\vec n)$ 无定义；例如取 $R$ 表示“机器在 $y$ 步内停机”，不停机时就没有这样的 $y$。$\square$

## 相关页面

- 前置：[形式算术与递归函数](formal-arithmetic.md)、[谓词演算](predicate.md)、[预备知识：集合、Peano 公理与可数集](preliminaries.md)
- 后续：[不完备性定理](incompleteness.md)
- 本区目录：[数理逻辑](index.md)；计算视角：[NP 完全性](../../cs/algo/topics/np.md)、[递归式与主定理](../../cs/algo/recurrences.md)；附录：[术语表（中英对照）](../../appendix/glossary.md)
