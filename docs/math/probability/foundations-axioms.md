# 概率空间与条件概率

概率论把「在重复观察中稳定出现的比例」变成可计算的对象，只需要三样东西：装下全部可能结果的样本空间、可以谈论概率的事件域、把事件映成数值的三条公理。这一页给出这三样东西，并由公理推出事件的运算规则与连续性；随后把样本空间按「已知 $B$ 发生」缩小，得到条件概率、全概率公式与 Bayes 公式，最后用独立性刻画「一个事件的发生不改变另一个事件的概率」。

!!! tip "前置与后续"
    前置：集合运算与映射（[集合与映射](../logic/preliminaries.md)）；级数收敛与求和（[数项级数](../calculus/series.md)）；测度与可列可加性（[测度与积分](../real-analysis/measure-integral.md)）。
    后续：把事件翻译成实数的语言见[随机变量与常见分布](foundations-random-variables.md)；期望、方差与极限定理见[矩、大数律与中心极限定理](foundations-moments-limits.md)；全组概览见[概率论基础](foundations.md)。

## 1. 样本空间、事件域与概率

把「可能性」组织成集合，是为了能用集合运算表达「或」「且」「非」：$A\cup B$ 表示至少一个发生，$AB$（即 $A\cap B$）表示同时发生，$A^c$ 表示不发生。有了这套翻译，概率就只是一个从事件到 $[0,1]$ 的函数。

!!! abstract "定义 1.1（样本空间、事件域与概率）"
    一次试验全部可能结果的集合 $\Omega$ 称为**样本空间**（sample space），元素 $\omega$ 称为**样本点**。$\Omega$ 的一族子集 $\mathcal{F}$ 若包含 $\Omega$、对取补封闭、对可列并封闭，则称为**事件域**（$\sigma$ 代数，$\sigma$-algebra），其中的集合称为**事件**。定义在 $\mathcal{F}$ 上的集函数 $P$ 若满足
    
    (i) 非负性 $P(A)\ge0$；(ii) 规范性 $P(\Omega)=1$；(iii) 可列可加性：当 $A_1,A_2,\dots$ 两两不交时 $P\big(\bigcup_{i\ge1}A_i\big)=\sum_{i\ge1}P(A_i)$，
    
    则称 $P$ 为**概率**，三元组 $(\Omega,\mathcal{F},P)$ 称为**概率空间**（probability space）。

要求对**可列**并封闭，是为了让「极限事件」（如 $\limsup_nA_n$、单调列的并 $\bigcup_nA_n$）也有概率；这正是第 2 节连续性与[矩、大数律与中心极限定理](foundations-moments-limits.md)中大数律的技术前提。

## 2. 概率的基本性质与连续性

公理只有三条，事件的运算规则却全部可以由它们读出。

!!! abstract "定理 2.1（概率的基本性质）"
    设 $P$ 为概率，则 (i) $P(\varnothing)=0$；(ii) 有限可加性：$A_1,\dots,A_n$ 两两不交时 $P\big(\bigsqcup_{i\le n}A_i\big)=\sum_{i\le n}P(A_i)$；(iii) $P(A^c)=1-P(A)$；(iv) $A\subset B$ 时 $P(B\setminus A)=P(B)-P(A)$，特别 $P(A)\le P(B)$；(v) $P(A\cup B)=P(A)+P(B)-P(AB)$。

??? note "证明"
    **要证**：对任意事件 $A,B$，(i)–(v) 成立。

    **已知**：(1) 定义 1.1 的 (i)(ii)(iii)；(2) 当 $A\subset B$ 时 $B=A\sqcup(B\setminus A)$，其中 $B\setminus A=B\cap A^c$。

    **第一步**（算 $P(\varnothing)$）：把 $\Omega$ 写成不交并 $\Omega=\Omega\sqcup\varnothing\sqcup\varnothing\sqcup\cdots$，用可列可加性得 $1=P(\Omega)=P(\Omega)+\sum_{i\ge1}P(\varnothing)$。右端是一个有限数加上若干非负数之和，故 $P(\varnothing)=0$。

    **第二步**（有限可加）：把 $A_1,\dots,A_n$ 后面补上可列多个 $\varnothing$，得到的族仍两两不交且并为 $\bigsqcup_{i\le n}A_i$，用可列可加性与第一步：$P\big(\bigsqcup_{i\le n}A_i\big)=\sum_{i\le n}P(A_i)+\sum_{i>n}P(\varnothing)=\sum_{i\le n}P(A_i)$，这就是 (ii)。

    **第三步**（补与差）：由 $\Omega=A\sqcup A^c$ 与 (ii) 得 $1=P(A)+P(A^c)$，即 (iii)；再由 (2) 与 (ii) 得 $P(B)=P(A)+P(B\setminus A)$，移项即 (iv)，非负性给 $P(A)\le P(B)$。

    **第四步**（加法公式）：把 $A\cup B$ 拆成不交并 $A\sqcup(B\setminus A)$，用 (ii) 与第三步的 (iv)：$P(A\cup B)=P(A)+P(B)-P(AB)$。

    **结论**：(i)–(v) 成立。$\square$

可列可加性还送出一件礼物：概率沿单调列取极限。这条性质不写在公理里，却是后面每一处「$h\downarrow0$」「$n\to\infty$」的技术依据。

!!! abstract "定理 2.2（概率的连续性）"
    若 $A_1\subset A_2\subset\cdots$ 且 $\bigcup_{n\ge1}A_n=A$，则 $P(A_n)\to P(A)$；若 $A_1\supset A_2\supset\cdots$ 且 $\bigcap_{n\ge1}A_n=A$，同样有 $P(A_n)\to P(A)$。

??? note "证明"
    **要证**：递增列与递减列的极限式。

    **已知**：(1) 定义 1.1 的可列可加性与定理 2.1 的有限可加性；(2) 非负项级数的尾和随下标增大趋于 $0$。

    **第一步**（把并拆成不交并）：令 $A_0=\varnothing$、$B_n=A_n\setminus A_{n-1}$，则各 $B_n$ 两两不交，且 $A=\bigsqcup_{n\ge1}B_n$、$A_n=\bigsqcup_{k\le n}B_k$。

    **第二步**（可列可加）：由定义 1.1 得 $P(A)=\sum_{n\ge1}P(B_n)$，由定理 2.1 (ii) 得 $P(A_n)=\sum_{k\le n}P(B_k)$，后者是前者的部分和，故 $P(A_n)\to P(A)$。

    **第三步**（递减列取补）：若 $A_n\downarrow A$，则 $A_n^c\uparrow A^c$，对 $A_n^c$ 用第二步得 $P(A_n^c)\to P(A^c)$，再用定理 2.1 (iii) 换成 $1-P(A_n)\to1-P(A)$，即 $P(A_n)\to P(A)$。

    **结论**：概率对单调列连续。$\square$

## 3. 古典概型、几何概型与容斥

落到具体模型上，最常用的两条路是数个数与量面积。两者都是合法概率：前者的公理性来自求和的分配律与交换律，后者的公理性直接是 Lebesgue 测度的可列可加性（测度论的基础见[测度与积分](../real-analysis/measure-integral.md)）。

!!! abstract "定义 3.1（古典概型与几何概型）"
    **古典概型**假定样本点有限且等可能，于是 $P(A)=|A|/|\Omega|$，公理性就是计数时求和可交换。**几何概型**假定 $\Omega$ 是 $\mathbb{R}^d$ 中测度有限的区域、样本点等可能地落在任何位置，于是
    
    $$P(A)=\frac{m(A)}{m(\Omega)},\qquad m\ \text{为 Lebesgue 测度}.$$
    
    几何概型中概率为零的事件不必是空集：在正方形内投一点，落在一条给定直线上的概率为 $0$，而该事件非空。「零概率」与「不可能」只在有限等可能情形下才重合。

数个数时最常用的工具是容斥。

!!! abstract "定理 3.1（容斥公式）"
    对任意事件 $A_1,\dots,A_n$ 有
    
    $$P\Big(\bigcup_{i=1}^{n}A_i\Big)=\sum_iP(A_i)-\sum_{i<j}P(A_iA_j)+\cdots+(-1)^{n-1}P(A_1\cdots A_n).$$

??? note "证明"
    **要证**：上式对一切 $n\ge2$ 成立。

    **已知**：(1) 定理 2.1 (v) 给出的 $n=2$ 情形；(2) 归纳假设：公式对 $n-1$ 个事件成立。

    **第一步**（拆出 $A_n$）：记 $U=\bigcup_{i\le n-1}A_i$，则 $\bigcup_{i\le n}A_i=U\sqcup\big(A_n\setminus U\big)$，由定理 2.1 (ii) 与 (iv) 得
    
    $$P\Big(\bigcup_{i\le n}A_i\Big)=P(U)+P(A_n)-P(A_nU).$$

    **第二步**（对交集用归纳假设）：$A_nU=\bigcup_{i\le n-1}(A_nA_i)$，故
    
    $$P(A_nU)=\sum_{i<n}P(A_nA_i)-\sum_{i<j<n}P(A_nA_iA_j)+\cdots+(-1)^{n-2}P(A_nA_1\cdots A_{n-1}).$$

    **第三步**（合并同类项）：把归纳假设代入 $P(U)$，再与第二步的结果相加：不含 $A_n$ 的项正是 $n-1$ 情形的公式，含 $A_n$ 的项按所含下标个数 $k$ 分组后符号为 $(-1)^{k-1}$，与所求公式一致。

    **结论**：公式对 $n$ 成立，归纳完成。$\square$

把它用在「第 $i$ 个人取回自己的帽子」这 $n$ 个事件上：指定 $k$ 个人都取对的概率是 $(n-k)!/n!$，代入容斥得「无人取对」的概率 $\sum_{k=0}^{n}(-1)^k/k!$，随 $n\to\infty$ 趋于 $\mathrm{e}^{-1}$（级数写法见[数项级数](../calculus/series.md)）。

## 4. 条件概率、乘法公式与全概率公式

**动机**：一旦知道 $B$ 已经发生，样本空间的有效范围就从 $\Omega$ 缩小到 $B$，概率必须在这块缩小后的范围上重新归一化。

!!! abstract "定义 4.1（条件概率）"
    设 $P(B)>0$，对任意事件 $A$ 称 $P(A\mid B)=P(AB)/P(B)$ 为 $B$ 发生条件下 $A$ 的**条件概率**（conditional probability）。固定 $B$ 后 $P(\cdot\mid B)$ 仍是概率：可列可加性只需把每个 $P$ 换成 $P(\cdot\mid B)$，公分母 $P(B)>0$ 可以整体提出，非负性与规范性分别来自 $P(AB)\ge0$ 与 $P(\Omega B)/P(B)=1$。

!!! abstract "定理 4.1（乘法公式与全概率公式）"
    设 $P(A)>0$，则 (i) $P(AB)=P(A)P(B\mid A)$；(ii) 若 $B_1,B_2,\dots$ 两两不交、$\bigcup_iB_i=\Omega$ 且各 $P(B_i)>0$，则 $P(A)=\sum_iP(B_i)P(A\mid B_i)$。

??? note "证明"
    **要证**：乘法公式 (i) 与全概率公式 (ii)。

    **已知**：(1) 定义 4.1；(2) 定理 2.1 的有限与可列可加性；(3) $B_i$ 两两不交、并为 $\Omega$，且各 $P(B_i)>0$。

    **第一步**（乘法公式）：$P(\cdot\mid A)$ 的定义式是 $P(B\mid A)=P(AB)/P(A)$，两边同乘正数 $P(A)$ 得 $P(AB)=P(A)P(B\mid A)$。

    **第二步**（按划分拆开 $A$）：$A=A\cap\Omega=A\cap\bigcup_iB_i=\bigsqcup_i(A\cap B_i)$，交集保持不交，故由可列可加性 $P(A)=\sum_iP(AB_i)$。

    **第三步**（换成乘法公式）：对每一项以 $B_i$ 为主事件使用第一步：$P(AB_i)=P(B_i)P(A\mid B_i)$，这里要求 $P(B_i)>0$，正对应 (3) 中列出的假设。

    **结论**：$P(A)=\sum_iP(B_i)P(A\mid B_i)$。$\square$

## 5. Bayes 公式与独立性

!!! abstract "定理 5.1（Bayes 公式）"
    在定理 4.1 (ii) 的条件下，若 $P(A)>0$，则对每个 $j\ge1$ 有
    
    $$P(B_j\mid A)=\frac{P(B_j)P(A\mid B_j)}{\sum_iP(B_i)P(A\mid B_i)}.$$

??? note "证明"
    **要证**：后验概率的上述表达式。

    **已知**：定义 4.1；定理 4.1 的乘法公式与全概率公式；$P(A)>0$ 与各 $P(B_i)>0$。

    **第一步**（写分子）：由定义 4.1，$P(B_j\mid A)=P(AB_j)/P(A)$，再用乘法公式把分子换成 $P(B_j)P(A\mid B_j)$。

    **第二步**（写分母）：分母 $P(A)$ 与下标 $j$ 无关，用全概率公式展开为 $\sum_iP(B_i)P(A\mid B_i)$。

    **结论**：分子除以分母，与 $j$ 无关的公共因子约去，得到所需公式。$\square$

分母是**证据**的边缘概率，分子是「先验 $\times$ 似然」，所以 Bayes 公式不是新原理，只是把同一个联合概率 $P(AB_j)$ 沿两条不同的链式路径写出来。它的实际价值在于：$P(A\mid B_j)$（从原因推结果）通常可以直接建模或测量，而我们想要的 $P(B_j\mid A)$ 是反方向。

!!! abstract "定义 5.1（独立性）"
    若 $P(AB)=P(A)P(B)$，称事件 $A$ 与 $B$ **相互独立**（independent）。称 $A_1,\dots,A_n$ **相互独立**，若对任意 $k\ge2$ 与任意 $1\le i_1<\cdots<i_k\le n$ 都有 $P(A_{i_1}\cdots A_{i_k})=P(A_{i_1})\cdots P(A_{i_k})$；只对 $k=2$ 成立时称**两两独立**（pairwise independent）。

!!! abstract "定理 5.2（独立性对补运算封闭）"
    若 $A$ 与 $B$ 独立，则 $A$ 与 $B^c$ 独立，进而 $A^c$ 与 $B^c$ 独立。

??? note "证明"
    **要证**：$P(AB^c)=P(A)P(B^c)$ 与 $P(A^cB^c)=P(A^c)P(B^c)$。

    **已知**：(1) 定义 5.1 的 $P(AB)=P(A)P(B)$；(2) 定理 2.1 (iii)(iv) 的补与差性质；(3) $B^c=\Omega\setminus B$。

    **第一步**（拆 $A$）：$A=(A\cap B)\sqcup(A\cap B^c)$ 是不交并，由定理 2.1 (ii) 得 $P(AB^c)=P(A)-P(AB)$。

    **第二步**（代入独立性）：$P(AB^c)=P(A)-P(A)P(B)=P(A)\big(1-P(B)\big)=P(A)P(B^c)$，第一段成立。

    **第三步**（换角色再用一次）：上式说明 $B^c$ 与 $A$ 也独立，把第一步到第二步用于事件对 $(B^c,A)$，得到 $P(B^cA^c)=P(B^c)P(A^c)$。

    **结论**：两段结论都成立，故独立性在取补下封闭。$\square$

独立严格强于两两独立：掷两枚均匀硬币，取 $A=\{\text{第一枚正面}\}$、$B=\{\text{第二枚正面}\}$、$C=\{\text{两枚同面}\}$，则 $P(A)=P(B)=P(C)=1/2$，且 $P(AB)=P(AC)=P(BC)=1/4$ 三对都满足乘法式，但 $P(ABC)=1/4$ 而 $P(A)P(B)P(C)=1/8$，故三者只是两两独立。

## 例题

!!! example "例 6.1（Bayes 公式与基础率谬误）"
    某地区某病的患病率为 $0.5\%$。检测的灵敏度为 $99\%$（有病者检出阳性），特异度为 $97\%$（无病者检出阴性）。求：(1) 一次检测阳性者真正患病的概率；(2) 若独立复检仍为阳性，患病概率变为多少。

??? note "解答"
    取 $D=\{\text{患病}\}$、$+=\{\text{检测阳性}\}$，则 $P(D)=0.005$，$P(+\mid D)=0.99$，$P(+\mid D^c)=0.03$。由定理 4.1 的全概率公式，$P(+)=0.005\times0.99+0.995\times0.03=0.00495+0.02985=0.0348$。
    
    (1) 由定理 5.1，$P(D\mid +)=0.00495/0.0348\approx0.142$。阳性者中真正患病的不足一成半——因为健康人占绝大多数，$3\%$ 的假阳性率放大出了 $0.02985$ 的绝对质量。
    
    (2) 把第一次的结果当新先验 $P(D)=0.142$，再套一次 Bayes 公式：分子 $0.142\times0.99\approx0.141$，分母 $0.141+0.858\times0.03\approx0.167$，故 $P(D\mid ++)\approx0.85$。两次独立证据把后验从 $14\%$ 抬到 $85\%$，这正是「先验被数据逐步修正」的典型图像。

!!! example "例 6.2（补事件与容斥：生日问题）"
    一年按 $365$ 天计，$40$ 人的生日相互独立且每天等可能。用补事件求至少两人生日相同的概率，并给出数值。

??? note "解答"
    设 $A=\{\text{至少两人同生日}\}$，补事件 $A^c$ 是 $40$ 人的生日两两不同。按定理 4.1 (i) 的乘法公式逐个相乘：$P(A^c)=\frac{365\cdot364\cdots326}{365^{40}}$，故 $P(A)=1-P(A^c)\approx0.891$。
    
    用「各对生日相同的次数近似服从二项分布」核对量级：$\binom{40}{2}=780$ 对比较，每对生日相同的概率是 $1/365$，各对近似独立时 $P(A)\approx1-\mathrm{e}^{-780/365}\approx0.88$，与精确值 $0.891$ 相符。

## 习题

1. 设 $P(A)=0.4$、$P(B)=0.5$、$P(A\cup B)=0.7$。求 $P(AB)$、$P(A\mid B)$ 与 $P(A^cB^c)$，并判断 $A$ 与 $B$ 是否独立。
2. 三个盒子依次装有 $2$ 红 $1$ 白、$1$ 红 $2$ 白、$3$ 红球。等可能地选一个盒子并取出一球，发现是红球，求它来自第一个盒子的概率。
3. 证明：若 $P(A)>0$、$P(B)>0$ 且 $P(A\mid B)>P(A)$，则 $P(B\mid A)>P(B)$；并说明当 $A,B$ 独立时两边都取等号。

??? note "习题答案"
    1. 由定理 2.1 (v) 得 $P(AB)=0.4+0.5-0.7=0.2$，故 $P(A\mid B)=0.2/0.5=0.4$；$A^cB^c=(A\cup B)^c$ 给出 $P(A^cB^c)=1-0.7=0.3$。又 $P(A)P(B)=0.4\times0.5=0.2=P(AB)$，故 $A$ 与 $B$ 独立。
    2. 记 $B_i=\{\text{取到第 }i\text{ 个盒子}\}$，$P(B_i)=1/3$，且 $P(R\mid B_1)=2/3$、$P(R\mid B_2)=1/3$、$P(R\mid B_3)=1$。由全概率公式 $P(R)=\frac13\big(\frac23+\frac13+1\big)=\frac23$，再由 Bayes 公式 $P(B_1\mid R)=\frac{(1/3)(2/3)}{2/3}=\frac13$。
    3. 由 Bayes 公式 $P(B\mid A)=P(B)P(A\mid B)/P(A)$。把假设 $P(A\mid B)>P(A)$ 写成 $P(A\mid B)/P(A)>1$，两边同乘正数 $P(B)$ 就得到 $P(B\mid A)>P(B)$；独立性即 $P(A\mid B)=P(A)$，此时比值为 $1$，两边都取等号。

## 相关页面

- [概率论基础](foundations.md)：本组三页的概览与阅读顺序。
- [随机变量与常见分布](foundations-random-variables.md)：把事件翻译成实数，以及五个常用分布。
- [矩、大数律与中心极限定理](foundations-moments-limits.md)：期望方差、Chebyshev 不等式与极限定理。
- [测度与积分](../real-analysis/measure-integral.md)：把「概率 = 测度」讲清楚的严格框架。
- [集合与映射](../logic/preliminaries.md)：事件运算背后的集合语言。
- [符号表](../../appendix/notation.md)：本页记号速查。
