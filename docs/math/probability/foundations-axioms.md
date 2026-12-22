# 概率空间与条件概率

概率论把「在重复观察中稳定出现的比例」变成可计算的对象，只需要三样东西：装下全部可能结果的样本空间、可以谈论概率的事件域、把事件映成数值的三条公理。这一页给出这三样东西，并推出事件的运算规则与连续性；然后把样本空间按「已知 $B$ 发生」缩小，得到条件概率、全概率公式、Bayes 公式与独立性。

!!! tip "前置与后续"
    前置：集合运算与映射（[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)）；级数收敛与求和（[无穷级数与傅里叶展开](../calculus/series.md)）。
    后续：把事件翻译成实数的语言见[随机变量与常见分布](foundations-random-variables.md)；期望、方差与极限定理见[矩、大数律与中心极限定理](foundations-moments-limits.md)。

## 1. 样本空间、事件域与概率

把「可能性」组织成集合，是为了用集合运算表达「或」「且」「非」：$A\cup B$ 表示至少一个发生，$AB$（即 $A\cap B$）表示同时发生，$A^c$ 表示不发生，$\sqcup$ 与 $\bigsqcup$ 专记不交并。

!!! abstract "定义 1.1（样本空间、事件域与概率）"
    一次试验全部可能结果的集合 $\Omega$ 称为**样本空间**（sample space），元素 $\omega$ 称为**样本点**。$\Omega$ 的一族子集 $\mathcal{F}$ 若包含 $\Omega$、对取补封闭、对可列并封闭，则称为**事件域**（$\sigma$ 代数，$\sigma$-algebra），其中的集合称为**事件**。定义在 $\mathcal{F}$ 上的集函数 $P$ 若满足
    
    (i) 非负性 $P(A)\ge0$；(ii) 规范性 $P(\Omega)=1$；(iii) 可列可加性：当 $A_1,A_2,\dots$ 两两不交时 $P\big(\bigcup_{i\ge1}A_i\big)=\sum_{i\ge1}P(A_i)$，
    
    则称 $P$ 为**概率**，三元组 $(\Omega,\mathcal{F},P)$ 称为**概率空间**（probability space）。

有了这套翻译，概率就只是从事件到 $[0,1]$ 的函数。要求对**可列**并封闭，是为了让单调列的并这类极限事件也有概率；若只要求有限并封闭，极限事件就可能落在事件域之外。

!!! abstract "命题 1.1（事件域的封闭性）"
    若 $\mathcal{F}$ 是 $\Omega$ 上的事件域，则 $\varnothing\in\mathcal{F}$，且 $\mathcal{F}$ 对可列交与差封闭：$A_1,A_2,\dots\in\mathcal{F}$ 时 $\bigcap_{i\ge1}A_i\in\mathcal{F}$；$A,B\in\mathcal{F}$ 时 $B\setminus A\in\mathcal{F}$。

??? note "证明"
    **要证**：空集属于 $\mathcal{F}$，且 $\mathcal{F}$ 对可列交、差封闭。
    
    **已知**：定义 1.1：$\Omega\in\mathcal{F}$，$\mathcal{F}$ 对取补与可列并封闭；$B\setminus A=B\cap A^c$。
    
    **第一步**（空集与有限并）：$\varnothing=\Omega^c\in\mathcal{F}$；若 $A,B\in\mathcal{F}$，把 $A\cup B$ 写成 $A,B,\varnothing,\varnothing,\dots$ 的可列并，故 $A\cup B\in\mathcal{F}$。
    
    **第二步**（可列交）：由 De Morgan 律 $\bigcap_{i\ge1}A_i=\big(\bigcup_{i\ge1}A_i^c\big)^c$；每个 $A_i^c\in\mathcal{F}$，可列并仍在 $\mathcal{F}$，再取补即得 $\bigcap_iA_i\in\mathcal{F}$。
    
    **第三步**（差）：由第二步，$B,A^c\in\mathcal{F}$，把 $B,A^c$ 重复排列取可列交得 $B\cap A^c\in\mathcal{F}$，所以 $B\setminus A\in\mathcal{F}$。
    
    **结论**：$\varnothing\in\mathcal{F}$，且 $\mathcal{F}$ 对可列交与差封闭。$\square$

事件域在可列交与差下封闭，说明补与可列并这两条生成规则已经覆盖了事件运算的全部需要。

## 2. 概率的基本性质与连续性

公理只有三条，事件的运算规则却全部可以由它们读出。

!!! abstract "定理 2.1（概率的基本性质）"
    设 $P$ 为概率，则 (i) $P(\varnothing)=0$；(ii) 有限可加性：$A_1,\dots,A_n$ 两两不交时 $P\big(\bigcup_{i\le n}A_i\big)=\sum_{i\le n}P(A_i)$；(iii) $P(A^c)=1-P(A)$；(iv) $A\subset B$ 时 $P(B\setminus A)=P(B)-P(A)$，特别 $P(A)\le P(B)$；(v) $P(A\cup B)=P(A)+P(B)-P(AB)$。

??? note "证明"
    **要证**：对任意有限个事件，(i)–(v) 成立。
    
    **已知**：(1) 定义 1.1 的 (i)(ii)(iii)；(2) 当 $A\subset B$ 时 $B=A\sqcup(B\setminus A)$，其中 $B\setminus A=B\cap A^c$。
    
    **第一步**（算 $P(\varnothing)$）：把 $\Omega$ 写成不交并 $\Omega=\Omega\sqcup\varnothing\sqcup\varnothing\sqcup\cdots$，用可列可加性得 $1=P(\Omega)=P(\Omega)+\sum_{i\ge1}P(\varnothing)$。于是 $\sum_{i\ge1}P(\varnothing)=0$，各项非负，故 $P(\varnothing)=0$。
    
    **第二步**（有限可加）：把 $A_1,\dots,A_n$ 后面补上可列多个 $\varnothing$，得到的族仍两两不交且并为 $\bigcup_{i\le n}A_i$，用可列可加性与第一步得 $P\big(\bigcup_{i\le n}A_i\big)=\sum_{i\le n}P(A_i)$，这就是 (ii)。
    
    **第三步**（补与差）：由 $\Omega=A\sqcup A^c$ 与 (ii) 得 $1=P(A)+P(A^c)$，即 (iii)；再由 (2) 与 (ii) 得 $P(B)=P(A)+P(B\setminus A)$，移项即 (iv)，非负性给 $P(A)\le P(B)$。
    
    **第四步**（加法公式）：把 $A\cup B$ 拆成不交并 $A\sqcup(B\setminus A)$，用 (ii) 与第三步的 (iv)：$P(A\cup B)=P(A)+P(B)-P(AB)$。
    
    **结论**：(i)–(v) 成立。$\square$

这五条规则把三条公理变成了可逐项拆开事件的计算工具。

!!! abstract "定理 2.2（概率的连续性）"
    若 $A_1\subset A_2\subset\cdots$ 且 $\bigcup_{n\ge1}A_n=A$，则 $P(A_n)\to P(A)$；若 $A_1\supset A_2\supset\cdots$ 且 $\bigcap_{n\ge1}A_n=A$，同样有 $P(A_n)\to P(A)$。

??? note "证明"
    **要证**：递增列与递减列的极限式。
    
    **已知**：(1) 定义 1.1 的可列可加性与定理 2.1 的有限可加性；(2) 非负项级数的尾和随下标增大趋于 $0$。
    
    **第一步**（把并拆成不交并）：令 $A_0=\varnothing$、$B_n=A_n\setminus A_{n-1}$，则各 $B_n$ 两两不交，且 $A=\bigsqcup_{n\ge1}B_n$、$A_n=\bigsqcup_{k\le n}B_k$。
    
    **第二步**（可列可加）：由定义 1.1 得 $P(A)=\sum_{n\ge1}P(B_n)$，由定理 2.1 (ii) 得 $P(A_n)=\sum_{k\le n}P(B_k)$，后者是前者的部分和，故 $P(A_n)\to P(A)$。
    
    **第三步**（递减列取补）：当 $A_1\supset A_2\supset\cdots$ 且 $\bigcap_nA_n=A$ 时，$A_1^c\subset A_2^c\subset\cdots$ 且 $\bigcup_nA_n^c=A^c$；对 $A_n^c$ 用第二步得 $P(A_n^c)\to P(A^c)$，再用定理 2.1 (iii) 换成 $1-P(A_n)\to1-P(A)$，即 $P(A_n)\to P(A)$。
    
    **结论**：概率对单调列连续。$\square$

连续性使单调列的概率极限可以直接由集合的并或交读出。

## 3. 古典概型、几何概型与容斥

落到具体模型上，最常用的两条路是数个数与量面积。

!!! abstract "定义 3.1（古典概型与几何概型）"
    **古典概型**假定样本点有限且等可能，记 $|A|$ 为 $A$ 中样本点个数，于是 $P(A)=|A|/|\Omega|$。**几何概型**取 $\Omega\subset\mathbb{R}^d$（$d\ge1$）为测度有限的区域（$0<m(\Omega)<\infty$），事件域为 $\Omega$ 中的 Lebesgue 可测子集，样本点等可能地落在任何位置，于是
    
    $$P(A)=\frac{m(A)}{m(\Omega)},\qquad m\ \text{为 Lebesgue 测度}.$$

两者都是合法概率：古典概型取事件域为 $\Omega$ 的全部子集，可加性来自计数的可加性；几何概型把概率取为归一化 Lebesgue 测度，其可列可加性正是定义 1.1 (iii)（测度论基础见[测度与积分](../real-analysis/measure-integral.md)）。几何概型中概率为零的事件不必是空集：在正方形内投一点，落在给定直线上的概率为 $0$ 而该事件非空；「零概率」与「不可能」只在有限等可能情形下才重合。

数个数时最常用的工具是容斥。

!!! abstract "定理 3.1（容斥公式）"
    对任意 $n\ge2$ 与事件 $A_1,\dots,A_n$ 有
    
    $$P\Big(\bigcup_{i=1}^{n}A_i\Big)=\sum_iP(A_i)-\sum_{i<j}P(A_iA_j)+\cdots+(-1)^{n-1}P(A_1\cdots A_n)$$

??? note "证明"
    **要证**：上式对一切 $n\ge2$ 成立。
    
    **已知**：(1) 定理 2.1 (v) 给出的 $n=2$ 情形；(2) 归纳假设：公式对 $n-1$ 个事件成立。
    
    **第一步**（拆出 $A_n$）：记 $U=\bigcup_{i\le n-1}A_i$，则 $\bigcup_{i\le n}A_i=U\sqcup\big(A_n\setminus U\big)$，由定理 2.1 (ii) 与 (iv) 得
    
    $$P\Big(\bigcup_{i\le n}A_i\Big)=P(U)+P(A_n)-P(A_nU).$$
    
    **第二步**（对交集用归纳假设）：$A_nU=\bigcup_{i\le n-1}(A_nA_i)$，故
    
    $$P(A_nU)=\sum_{i<n}P(A_nA_i)-\sum_{i<j<n}P(A_nA_iA_j)+\cdots+(-1)^{n-2}P(A_nA_1\cdots A_{n-1}).$$
    
    **第三步**（合并同类项）：把归纳假设代入 $P(U)$，再与第二步的结果相加：不含 $A_n$ 的项正是 $n-1$ 情形的公式，含 $A_n$ 的项按所含下标个数 $k$ 分组后符号为 $(-1)^{k-1}$，与所求公式一致。
    
    **结论**：公式对 $n$ 成立，归纳完成。$\square$

把它用在「第 $i$ 个人取回自己的帽子」这 $n$ 个事件上：指定 $k$ 个人都取对的概率是 $(n-k)!/n!$，代入容斥得「无人取对」的概率 $\sum_{k=0}^{n}(-1)^k/k!$，随 $n\to\infty$ 趋于 $\mathrm{e}^{-1}$（级数写法见[无穷级数与傅里叶展开](../calculus/series.md)）。

## 4. 条件概率、乘法公式与全概率公式

**动机**：一旦知道 $B$ 已经发生，样本空间的有效范围就从 $\Omega$ 缩小到 $B$，概率必须在这块缩小后的范围上重新归一化。

!!! abstract "定义 4.1（条件概率）"
    设 $P(B)>0$，对任意事件 $A$ 称 $P(A\mid B)=P(AB)/P(B)$ 为 $B$ 发生条件下 $A$ 的**条件概率**（conditional probability）。

固定 $B$ 后 $P(\cdot\mid B)$ 仍是概率：可列可加性只需把每个 $P$ 换成 $P(\cdot\mid B)$，公分母 $P(B)>0$ 可以整体提出；非负性与规范性分别来自 $P(AB)\ge0$ 与 $P(\Omega B)/P(B)=1$。所以条件概率不是新公理，只是在缩小后的样本空间上重新归一化。

!!! abstract "定理 4.1（乘法公式与全概率公式）"
    设 $P(A)>0$，则 $P(AB)=P(A)P(B\mid A)$；若 $B_1,B_2,\dots$ 两两不交、$\bigcup_iB_i=\Omega$ 且各 $P(B_i)>0$，则 $P(A)=\sum_iP(B_i)P(A\mid B_i)$。

??? note "证明"
    **要证**：乘法公式与全概率公式。
    
    **已知**：定义 4.1；定理 2.1 的有限与可列可加性；$P(A)>0$，$B_i$ 两两不交、并为 $\Omega$，各 $P(B_i)>0$。
    
    **第一步**（乘法公式）：$P(\cdot\mid A)$ 的定义式是 $P(B\mid A)=P(AB)/P(A)$，两边同乘正数 $P(A)$ 得 $P(AB)=P(A)P(B\mid A)$。
    
    **第二步**（按划分拆开 $A$）：$A=A\cap\Omega=A\cap\bigcup_iB_i=\bigsqcup_i(A\cap B_i)$，交集保持不交，故由可列可加性 $P(A)=\sum_iP(AB_i)$。
    
    **第三步**（换成乘法公式）：对每一项以 $B_i$ 为主事件使用第一步：$P(AB_i)=P(B_i)P(A\mid B_i)$，这一步要求 $P(B_i)>0$，正是定理中列出的条件。
    
    **结论**：$P(AB)=P(A)P(B\mid A)$，且 $P(A)=\sum_iP(B_i)P(A\mid B_i)$。$\square$

全概率公式把「先按穷尽的不交情形分组、再在每组内求概率」的直觉写成了可列可加性。

## 5. Bayes 公式

Bayes 公式把全概率公式反过来用：由结果 $A$ 反推原因 $B_j$ 的概率。

!!! abstract "定理 5.1（Bayes 公式）"
    设 $B_1,B_2,\dots$ 两两不交、$\bigcup_iB_i=\Omega$、各 $P(B_i)>0$，且 $P(A)>0$，则对每个 $j\ge1$ 有
    
    $$P(B_j\mid A)=\frac{P(B_j)P(A\mid B_j)}{\sum_iP(B_i)P(A\mid B_i)}.$$

??? note "证明"
    **要证**：后验概率的上述表达式。
    
    **已知**：定义 4.1；定理 4.1 的乘法公式与全概率公式；$P(A)>0$ 与各 $P(B_i)>0$。
    
    **第一步**（写分子）：由定义 4.1，$P(B_j\mid A)=P(AB_j)/P(A)$，再用乘法公式把分子换成 $P(B_j)P(A\mid B_j)$。
    
    **第二步**（写分母）：分母 $P(A)$ 与下标 $j$ 无关，用全概率公式展开为 $\sum_iP(B_i)P(A\mid B_i)$。
    
    **第三步**（合并）：把第一步的分子与第二步的分母代回 $P(B_j\mid A)=P(AB_j)/P(A)$，即得所求表达式。
    
    **结论**：Bayes 公式成立。$\square$

分母是证据 $A$ 的边缘概率，分子是「先验 $\times$ 似然」，Bayes 公式只是把同一个 $P(AB_j)$ 沿两条链式路径写出来。

## 6. 独立性

独立性刻画「一个事件的发生不改变另一个事件的概率」，是条件概率最重要的特殊情形。

!!! abstract "定义 6.1（独立性）"
    若 $P(AB)=P(A)P(B)$，称事件 $A$ 与 $B$ **相互独立**（independent）。称 $A_1,\dots,A_n$ **相互独立**，若对任意 $k\ge2$ 与任意 $1\le i_1<\cdots<i_k\le n$ 都有 $P(A_{i_1}\cdots A_{i_k})=P(A_{i_1})\cdots P(A_{i_k})$；只对 $k=2$ 成立时称**两两独立**（pairwise independent）。

当 $P(A)>0$ 时，$A$ 与 $B$ 相互独立等价于 $P(B\mid A)=P(B)$；独立性说的是「知道一个事件发生不改变另一个事件的概率」，而不是「两事件不相交」。

!!! abstract "定理 6.1（独立性对补运算封闭）"
    若 $A$ 与 $B$ 相互独立，则 $A$ 与 $B^c$ 相互独立，进而 $A^c$ 与 $B^c$ 相互独立。

??? note "证明"
    **要证**：$P(AB^c)=P(A)P(B^c)$ 与 $P(A^cB^c)=P(A^c)P(B^c)$。
    
    **已知**：(1) 定义 6.1 的 $P(AB)=P(A)P(B)$；(2) 定理 2.1 (iii)(iv) 的补与差性质；(3) $B^c=\Omega\setminus B$。
    
    **第一步**（拆 $A$）：$A=(A\cap B)\sqcup(A\cap B^c)$ 是不交并，由定理 2.1 (ii) 得 $P(AB^c)=P(A)-P(AB)$。
    
    **第二步**（代入独立性）：$P(AB^c)=P(A)-P(A)P(B)=P(A)\big(1-P(B)\big)=P(A)P(B^c)$，第一段成立。
    
    **第三步**（换角色再用一次）：上式说明 $B^c$ 与 $A$ 也相互独立，把第一步到第二步用于事件对 $(B^c,A)$，得到 $P(B^cA^c)=P(B^c)P(A^c)$。
    
    **结论**：两段结论都成立，故独立性在取补下封闭。$\square$

取补不破坏独立性，所以判断时可以把 $A$ 或 $B$ 换成补事件。

相互独立严格强于两两独立：掷两枚均匀硬币，取 $A=\{\text{第一枚正面}\}$、$B=\{\text{第二枚正面}\}$、$C=\{\text{两枚同面}\}$，则 $P(A)=P(B)=P(C)=1/2$，且 $P(AB)=P(AC)=P(BC)=1/4$ 三对都满足乘法式，但 $P(ABC)=1/4$ 而 $P(A)P(B)P(C)=1/8$，故三者只是两两独立。

## 例题

!!! example "例 7.1（Bayes 公式与基础率谬误）"
    某地区某病的患病率为 $0.5\%$。检测的灵敏度为 $99\%$（有病者检出阳性），特异度为 $97\%$（无病者检出阴性）。求：(1) 一次检测阳性者真正患病的概率；(2) 若独立复检仍为阳性，患病概率变为多少。

??? note "解答"
    取 $D=\{\text{患病}\}$、$+=\{\text{检测阳性}\}$，则 $P(D)=0.005$，$P(+\mid D)=0.99$，$P(+\mid D^c)=0.03$。由定理 4.1 的全概率公式，$P(+)=0.005\times0.99+0.995\times0.03=0.00495+0.02985=0.0348$。
    
    (1) 由定理 5.1，$P(D\mid +)=0.00495/0.0348\approx0.142$。阳性者中真正患病的不足一成半——健康人占绝大多数，$3\%$ 的假阳性率放大出了 $0.02985$ 的绝对质量，这正是基础率谬误（base-rate fallacy）。
    
    (2) 记 $++$ 为两次检测均阳性；把第一次的结果当新先验 $P(D)=0.142$，再套一次 Bayes 公式：分子 $0.142\times0.99\approx0.141$，分母 $0.141+0.858\times0.03\approx0.167$，故 $P(D\mid ++)\approx0.85$。两次独立证据把后验从 $14\%$ 抬到 $85\%$，这正是「先验被数据逐步修正」的典型图像。

## 习题

1. 设 $P(A)=0.4$、$P(B)=0.5$、$P(A\cup B)=0.7$。求 $P(AB)$、$P(A\mid B)$ 与 $P(A^cB^c)$，并判断 $A$ 与 $B$ 是否独立。
2. 三个盒子依次装有 $2$ 红 $1$ 白、$1$ 红 $2$ 白、$3$ 红球。等可能地选一个盒子并取出一球，发现是红球，求它来自第一个盒子的概率。

??? note "习题答案"
    **1.** 由定理 2.1 (v) 得 $P(AB)=0.4+0.5-0.7=0.2$，故 $P(A\mid B)=0.2/0.5=0.4$；$A^cB^c=(A\cup B)^c$ 给出 $P(A^cB^c)=1-0.7=0.3$。又 $P(A)P(B)=0.4\times0.5=0.2=P(AB)$，故 $A$ 与 $B$ 相互独立。
    **2.** 记 $B_i=\{\text{取到第 }i\text{ 个盒子}\}$、$R=\{\text{取到红球}\}$，$P(B_i)=1/3$，且 $P(R\mid B_1)=2/3$、$P(R\mid B_2)=1/3$、$P(R\mid B_3)=1$。由全概率公式 $P(R)=\frac13\big(\frac23+\frac13+1\big)=\frac23$，再由 Bayes 公式 $P(B_1\mid R)=\frac{(1/3)(2/3)}{2/3}=\frac13$。

## 相关页面

- 先修：[测度与积分](../real-analysis/measure-integral.md)：概率公理的可列可加性来自 Lebesgue 测度。
- 后续：[随机变量与常见分布](foundations-random-variables.md)：把事件翻译成实数，给出分布函数与五个常用分布。
- 延伸：[概率论基础](foundations.md)：本组三页的概览、三层结构、易错点与速查。
