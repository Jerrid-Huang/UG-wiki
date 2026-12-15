# 概率论回顾

统计学用概率模型描述数据如何产生，估计与检验的论证最终都要回到样本空间、概率公理与条件概率。这一页把推断所需的基础结论串成一条线：先把试验结果组织成事件并赋以概率，再用条件概率把新信息写进模型，最后把事件语言翻译成随机变量及其分布函数、概率质量函数或密度函数。

!!! tip "前置与后续"
    前置：[概率空间与条件概率](../probability/foundations-axioms.md)与[随机变量与常见分布](../probability/foundations-random-variables.md)给出了这些概念的完整讲述；本页按推断的线索重新回顾，并补上计数、不等式与分布函数的判定。
    后续：逻辑上紧接本页的是[常见分布族](distribution-families.md)、[多维随机变量](multiple-random-variables.md)与[变换与期望](transformations-expectations.md)；再往后是[极大似然估计](estimation-mle.md)与[充分性与 Cramér–Rao 下界](sufficiency-crlb.md)。

## 1. 样本空间、事件与概率公理

一次试验的全部可能结果构成样本空间，事件是其中的子集。把“至少一个发生”“同时发生”“不发生”分别翻译为并、交、补，概率就变成定义在事件族上的函数；为了让取极限后的集合仍是事件，这个事件族还必须对可列并封闭。

!!! abstract "定义 1.1（样本空间与事件）"
    一次试验全部可能结果构成的集合 $S$ 称为**样本空间**（sample space），$S$ 的任一子集 $A$ 称为**事件**（event）。$A\cup B$、$A\cap B$、$A^{c}$ 分别表示 $A$ 与 $B$ 至少一个发生、同时发生、$A$ 不发生。若 $A_1,A_2,\dots$ 两两不交且 $\bigcup_{i}A_i=S$，则称它们构成 $S$ 的一个**划分**（partition）。

!!! abstract "定义 1.2（$\sigma$ 代数）"
    设 $\mathcal B$ 是 $S$ 的一族子集。若 (i) $\varnothing\in\mathcal B$；(ii) $A\in\mathcal B\Rightarrow A^{c}\in\mathcal B$；(iii) $A_1,A_2,\dots\in\mathcal B\Rightarrow\bigcup_{i}A_i\in\mathcal B$，则称 $\mathcal B$ 为**$\sigma$ 代数**或 **Borel 域**。由 DeMorgan 律，$\mathcal B$ 对可列交也封闭，且 $S\in\mathcal B$。

!!! abstract "定义 1.3（概率函数）"
    定义在 $\sigma$ 代数 $\mathcal B$ 上的函数 $P$ 若满足：(1) 对任意 $A\in\mathcal B$，$P(A)\ge0$；(2) $P(S)=1$；(3) 当 $A_1,A_2,\dots\in\mathcal B$ 两两不交时，$P\big(\bigcup_{i}A_i\big)=\sum_{i}P(A_i)$，则称 $P$ 为**概率函数**（probability function）。其中 (3) 称为可列可加性。

在有限或可数样本空间上，概率可直接由每个样本点的权重给出；只要权重非负且总和为 $1$，得到的函数自动满足三条公理。

!!! abstract "定理 1.1（离散样本空间上的概率构造）"
    设 $S=\{s_1,s_2,\dots\}$ 可数，$p_1,p_2,\dots\ge0$ 且 $\sum_{i}p_i=1$。对任意 $A\subset S$ 定义 $P(A)=\sum_{\{i:s_i\in A\}}p_i$（空和为 $0$），则 $P$ 是 $2^{S}$ 上的概率函数。

??? note "证明"
    **要证**：上述 $P$ 满足概率公理 (1)–(3)。

    **已知**：(1) 各 $p_i\ge0$ 且 $\sum_i p_i=1$；(2) 定义中的级数各项非负，故其值与求和次序无关。

    **第一步**（公理 1）：$P(A)$ 是非负项之和，故 $P(A)\ge0$。

    **第二步**（公理 2）：取 $A=S$，求和遍及全部样本点，$P(S)=\sum_i p_i=1$。

    **第三步**（公理 3）：若 $A_1,A_2,\dots$ 两两不交，则指标集 $\{i:s_i\in A_k\}$ 随 $k$ 两两不交，其并恰为 $\{i:s_i\in\bigcup_k A_k\}$。按这些指标集分组求和，得

    $$P\Big(\bigcup_{k}A_k\Big)=\sum_k\sum_{\{i:s_i\in A_k\}}p_i=\sum_{k}P(A_k).$$

    **结论**：三条公理均成立，$P$ 确为概率函数。$\square$

## 2. 概率的基本性质与不等式

公理只有三条，但事件的概率运算全部由它们推出。以下结论分别处理单个事件、两个事件的加减法以及任意多事件的并的上界，是估计与检验中常用的不等式来源。

!!! abstract "定理 2.1（概率的基本性质）"
    设 $P$ 是概率函数，$A,B\in\mathcal B$，则 (a) $P(\varnothing)=0$；(b) $P(A^{c})=1-P(A)$，从而 $P(A)\le1$；(c) $P(B\cap A^{c})=P(B)-P(A\cap B)$；(d) $P(A\cup B)=P(A)+P(B)-P(A\cap B)$；(e) 若 $A\subset B$，则 $P(A)\le P(B)$。

??? note "证明"
    **要证**：(a)–(e) 五条性质。

    **已知**：(1) 定义 1.3 的三条公理；(2) 对任意 $A$，$S=A\cup A^{c}$ 且 $A\cap A^{c}=\varnothing$。

    **第一步**（零事件）：由 $S=S\cup\varnothing$ 且不交，$1=P(S)=P(S)+P(\varnothing)$，故 $P(\varnothing)=0$。

    **第二步**（补事件）：由 $S=A\cup A^{c}$，$1=P(A)+P(A^{c})$，即 $P(A^{c})=1-P(A)$；再由 $P(A^{c})\ge0$ 得 $P(A)\le1$。

    **第三步**（差事件）：$B=(B\cap A)\cup(B\cap A^{c})$ 为不交并，故 $P(B)=P(B\cap A)+P(B\cap A^{c})$，移项得 (c)。

    **第四步**（加法公式）：$A\cup B=A\cup(B\cap A^{c})$，右边不交，故 $P(A\cup B)=P(A)+P(B\cap A^{c})=P(A)+P(B)-P(A\cap B)$。

    **第五步**（单调性）：若 $A\subset B$，则 $A\cap B=A$，由 (c) 得 $P(B\cap A^{c})=P(B)-P(A)\ge0$，即 $P(A)\le P(B)$。

    **结论**：五条性质均成立。$\square$

!!! abstract "定理 2.2（Boole 不等式）"
    对任意事件 $A_1,A_2,\dots$，有

    $$P\Big(\bigcup_{i}A_i\Big)\le\sum_{i}P(A_i).$$

??? note "证明"
    **要证**：可列并的概率不超过概率之和。

    **已知**：定理 2.1 的单调性与可列可加性。

    **第一步**（不交化）：令 $A_1^{*}=A_1$，$A_i^{*}=A_i\setminus\bigcup_{j<i}A_j=A_i\cap\big(\bigcup_{j<i}A_j\big)^{c}$（$i\ge2$）。则各 $A_i^{*}$ 两两不交，且 $\bigcup_i A_i^{*}=\bigcup_i A_i$。

    **第二步**（可列可加）：$P(\bigcup_i A_i)=P(\bigcup_i A_i^{*})=\sum_i P(A_i^{*})$。

    **第三步**（逐项比较）：由 $A_i^{*}\subset A_i$ 与定理 2.1 (e) 得 $P(A_i^{*})\le P(A_i)$，求和即得结论。

    **结论**：Boole 不等式成立。$\square$

由 Boole 不等式还可得到交集的下界：对补事件使用它，并利用 $\bigcup_iA_i^{c}=(\bigcap_iA_i)^{c}$，得 Bonferroni 不等式

$$P\Big(\bigcap_{i=1}^{n}A_i\Big)\ge\sum_{i=1}^{n}P(A_i)-(n-1).$$

当各 $P(A_i)$ 远离 $1$ 时，右边可能是负数；不等式仍然正确，只是信息变弱。

## 3. 计数与等可能样本空间

当样本空间有限且每个样本点等可能时，事件的概率归结为计数。计数时先判断“是否允许重复”与“是否区分顺序”，再用乘法原理与组合数拼装。

!!! abstract "定理 3.1（计数原理与组合数）"
    若一项任务分成 $k$ 个依次完成的子任务，第 $i$ 步有 $n_i$ 种做法，则整项任务有 $n_1n_2\cdots n_k$ 种做法。从 $n$ 个不同对象中不放回地取 $r$ 个，计顺序有 $\frac{n!}{(n-r)!}$ 种，不计顺序有 $\binom nr=\frac{n!}{r!(n-r)!}$ 种；允许重复时，计顺序有 $n^{r}$ 种，不计顺序有 $\binom{n+r-1}{r}$ 种。

!!! abstract "定理 3.2（等可能样本空间）"
    设 $S=\{s_1,\dots,s_N\}$ 有限且 $P(\{s_i\})=1/N$，则对任意事件 $A\subset S$ 有 $P(A)=|A|/N$。

!!! abstract "定理 3.3（容斥恒等式）"
    对任意事件 $A_1,\dots,A_n$，记 $P_k=\sum_{i_1<\cdots<i_k}P(A_{i_1}\cap\cdots\cap A_{i_k})$，则

    $$P\Big(\bigcup_{i=1}^{n}A_i\Big)=P_1-P_2+P_3-\cdots+(-1)^{n-1}P_n.$$

容斥的前两项给出 Boole 不等式的下界改进 $P(\bigcup A_i)\ge P_1-P_2$；项数越多，上下界越接近，但计算也越贵。

## 4. 条件概率、全概率公式与 Bayes 公式

知道部分信息后，样本空间从 $S$ 缩小到已知事件。条件概率就是在缩小后的空间上重新归一化；把样本空间按互斥原因划分，再把条件概率反过来写，就是全概率公式与 Bayes 公式。

!!! abstract "定义 4.1（条件概率）"
    设 $P(B)>0$，称 $P(A\mid B)=\frac{P(A\cap B)}{P(B)}$ 为在 $B$ 发生条件下 $A$ 的**条件概率**（conditional probability）。固定 $B$ 后 $P(\cdot\mid B)$ 仍满足概率公理。

!!! abstract "定理 4.1（乘法公式与全概率公式）"
    若 $P(B)>0$，则 $P(A\cap B)=P(A\mid B)P(B)$。若 $C_1,C_2,\dots$ 是 $S$ 的划分且各 $P(C_i)>0$，则对任意事件 $A$ 有

    $$P(A)=\sum_{i}P(A\mid C_i)P(C_i).$$

??? note "证明"
    **要证**：乘法公式与按划分分解的全概率公式。

    **已知**：(1) 条件概率定义 4.1；(2) 划分的定义；(3) 概率的可列可加性。

    **第一步**（乘法公式）：由定义，$P(A\mid B)=P(A\cap B)/P(B)$，两边同乘 $P(B)>0$ 即得。

    **第二步**（拆开 $A$）：$A=A\cap\bigcup_i C_i=\bigcup_i(A\cap C_i)$，且各 $A\cap C_i$ 两两不交，故 $P(A)=\sum_iP(A\cap C_i)$。

    **第三步**（逐项用乘法公式）：$P(A\cap C_i)=P(A\mid C_i)P(C_i)$，其中 $P(C_i)>0$；代入即得全概率公式。

    **结论**：两式都成立。$\square$

!!! abstract "定理 4.2（Bayes 公式）"
    在定理 4.1 的全概率公式条件下，若 $P(A)>0$，则

    $$P(C_i\mid A)=\frac{P(A\mid C_i)P(C_i)}{\sum_j P(A\mid C_j)P(C_j)}.$$

??? note "证明"
    **要证**：由证据 $A$ 反推原因 $C_i$ 的条件概率公式。

    **已知**：条件概率定义、乘法公式与定理 4.1 的全概率公式，且 $P(A)>0$、各 $P(C_i)>0$。

    **第一步**（分子）：$P(C_i\mid A)=\frac{P(C_i\cap A)}{P(A)}$，分子用乘法公式写成 $P(A\mid C_i)P(C_i)$。

    **第二步**（分母）：$P(A)=\sum_jP(A\mid C_j)P(C_j)$，与 $i$ 无关。

    **结论**：分子除以分母即得 Bayes 公式。$\square$

!!! abstract "定义 4.2（独立性）"
    称事件 $A$ 与 $B$ **统计独立**，若 $P(A\cap B)=P(A)P(B)$。称 $A_1,\dots,A_n$ **相互独立**，若对任意 $k\ge2$ 与任意下标 $i_1<\cdots<i_k$ 都有 $P(\bigcap_{j=1}^{k}A_{i_j})=\prod_{j=1}^{k}P(A_{i_j})$；只对 $k=2$ 成立时称**两两独立**，它弱于相互独立。

!!! abstract "定理 4.3（独立性对补运算封闭）"
    若 $A$ 与 $B$ 独立，则 $A$ 与 $B^{c}$、$A^{c}$ 与 $B$、$A^{c}$ 与 $B^{c}$ 都独立。

??? note "证明"
    **要证**：三对含补事件的独立性。

    **已知**：(1) $P(A\cap B)=P(A)P(B)$；(2) 定理 2.1 (b)(c)。

    **第一步**（$A$ 与 $B^{c}$）：$P(A\cap B^{c})=P(A)-P(A\cap B)=P(A)-P(A)P(B)=P(A)P(B^{c})$。

    **第二步**（其余两对）：第一步说明 $B^{c}$ 与 $A$ 独立；交换 $A,B$ 得 $A^{c}$ 与 $B$ 独立；对事件对 $(B^{c},A)$ 再用第一步得 $A^{c}$ 与 $B^{c}$ 独立。

    **结论**：三对事件均独立。$\square$

## 5. 随机变量与分布函数

样本空间可能很大，但很多问题只关心结果的某个数值特征。随机变量把每个样本点映成一个实数，把事件翻译成区间；累积分布函数 $F_X(x)=P(X\le x)$ 又把整个分布压缩成一个右连续不减函数。

!!! abstract "定义 5.1（随机变量与诱导概率）"
    样本空间 $S$ 上的实值函数 $X:S\to\mathbb R$ 称为**随机变量**（random variable）。对 $A\subset\mathbb R$，诱导概率为 $P_X(X\in A)=P(\{s\in S:X(s)\in A\})$；离散情形写作 $P_X(X=x)=P(\{s:X(s)=x\})$。

!!! abstract "定义 5.2（累积分布函数）"
    随机变量 $X$ 的**累积分布函数**（cumulative distribution function，cdf）为 $F_X(x)=P_X(X\le x)$，$x\in\mathbb R$。它在 $x$ 处的跃变高度等于 $P(X=x)$。

!!! abstract "定理 5.1（分布函数的判定）"
    函数 $F$ 是某个随机变量的 cdf，当且仅当 (i) $\lim_{x\to-\infty}F(x)=0$ 且 $\lim_{x\to+\infty}F(x)=1$；(ii) $F$ 单调不减；(iii) $F$ 右连续。下面验证必要性；充分性由测度在 $\sigma$ 代数上的延拓构造。

??? note "证明（必要性）"
    **要证**：若 $F=F_X$，则满足 (i)–(iii)。

    **已知**：(1) $F_X(x)=P(X\le x)$；(2) 定理 2.1 的单调性；(3) 对递增事件列 $E_n$，由可列可加性得 $P(E_n)\to P(\bigcup_nE_n)$。

    **第一步**（单调性）：若 $x\le y$，则 $\{X\le x\}\subset\{X\le y\}$，由定理 2.1 (e) 得 $F(x)\le F(y)$。

    **第二步**（两端极限）：取 $x_n\to+\infty$，则 $\{X\le x_n\}$ 递增并趋于 $S$，故 $F(x_n)\to P(S)=1$；取 $x_n\to-\infty$ 时补事件列递增趋于 $S$，故 $F(x_n)\to0$。这就是 (i)。

    **第三步**（右连续）：取 $x_n\downarrow x$，则 $\{X>x_n\}$ 递增并趋于 $\{X>x\}$，故 $P(X\le x_n)=1-P(X>x_n)\to1-P(X>x)=P(X\le x)$，即 (iii)。

    **结论**：分布函数满足三条性质。$\square$

!!! abstract "定义 5.3（连续与离散随机变量）"
    若 $F_X$ 是连续函数，称 $X$ 为**连续型**（continuous）；若 $F_X$ 是阶梯函数，称 $X$ 为**离散型**（discrete）。离散情形有 $F_X(x)=\sum_{t\le x}P(X=t)$。

!!! abstract "定理 5.2（同分布与分布函数）"
    随机变量 $X,Y$ 同分布，当且仅当对所有 $x$ 有 $F_X(x)=F_Y(x)$。

??? note "证明"
    **要证**：同分布与分布函数处处相等之间等价。

    **已知**：同分布指对任意 $A\in\mathcal B^{1}$ 有 $P(X\in A)=P(Y\in A)$；$\mathcal B^{1}$ 包含全体区间。

    **第一步**（同分布推出 cdf 相等）：取 $A=(-\infty,x]$，得 $F_X(x)=P(X\in(-\infty,x])=P(Y\in(-\infty,x])=F_Y(x)$。

    **第二步**（cdf 相等推出同分布）：若 $F_X=F_Y$，则 $X,Y$ 在所有形如 $(-\infty,x]$ 的区间上概率相同；由测度延拓唯一性，它们在 $\mathcal B^{1}$ 中每个事件上的概率也相同。

    **结论**：两命题等价。$\square$

注意同分布不等于相等：同一枚公平硬币掷两次，“第一次正面”与“第二次正面”同分布，但在同一结果上取值不同。

## 6. 概率质量函数与密度函数

对离散随机变量，每一点的概率可以直接累加；对连续随机变量，单点概率为零，只能把概率看成密度在区间上的积分。两类函数都满足“非负且总和为 $1$”，这也是从零构造分布的常用方式。

!!! abstract "定义 6.1（概率质量函数与概率密度函数）"
    离散随机变量 $X$ 的**概率质量函数**（pmf）为 $f_X(x)=P(X=x)$，满足 $F_X(x)=\sum_{t\le x}f_X(t)$。连续随机变量 $X$ 的**概率密度函数**（pdf）是满足 $F_X(x)=\int_{-\infty}^{x}f_X(t)\,\mathrm dt$ 的函数；若 $F_X$ 可微，则 $f_X(x)=F_X'(x)$。

!!! abstract "定理 6.1（质量函数与密度函数的判定）"
    函数 $f$ 是某个离散随机变量的 pmf，当且仅当 $f\ge0$ 且 $\sum_x f(x)=1$；$f$ 是某个连续随机变量的 pdf，当且仅当 $f\ge0$ 且 $\int_{-\infty}^{\infty}f(x)\,\mathrm dx=1$。

??? note "证明"
    **要证**：非负且积分为 $1$ 的 $f$ 必是某个连续随机变量的 pdf；反向结论由定义直接推出。

    **已知**：定理 5.1 的分布函数判定条件；微积分基本定理（要求 $F$ 可微）。

    **第一步**（定义分布函数）：令 $F(x)=\int_{-\infty}^{x}f(t)\,\mathrm dt$。由 $f\ge0$，$F$ 单调不减；由总积分为 $1$，$\lim_{x\to\pm\infty}F(x)$ 分别为 $0$ 与 $1$。

    **第二步**（右连续）：积分关于上限连续，故 $F$ 连续，从而右连续。

    **第三步**（构造随机变量）：由定理 5.1 的充分性，$F$ 是某个随机变量的 cdf，按定义 $f$ 是它的 pdf。

    **结论**：判定条件成立；pmf 情形把积分换成求和完全平行。$\square$

连续随机变量在单点的概率为零：对任意 $\varepsilon>0$ 有 $\{X=x\}\subset\{x-\varepsilon<X\le x\}$，故 $0\le P(X=x)\le F_X(x)-F_X(x-\varepsilon)$，令 $\varepsilon\downarrow0$ 并用 $F_X$ 连续即得。于是 $P(a<X<b)=P(a\le X\le b)$，区间的端点是否包含不影响概率。

## 例题

!!! example "例 1.1（四张 A）"
    从洗匀的 $52$ 张扑克牌中自上而下发四张牌。分别用组合计数与乘法公式求四张都是 A 的概率，并说明两者一致的原因。

??? note "解答"
    **组合计数**：四张牌的无序组合共有 $\binom{52}{4}=270725$ 种，其中只有一种含全部四张 A，故概率为 $1/270725$。

    **乘法公式**：第一张是 A 的概率为 $4/52$；若第一张已经确定是 A，第二张是 A 的条件概率为 $3/51$，依次为 $2/50$、$1/49$。由定理 4.1 连乘得

    $$\frac{4}{52}\cdot\frac{3}{51}\cdot\frac{2}{50}\cdot\frac{1}{49}=\frac{1}{270725}.$$

    两种算法一致：不计顺序的每个组合恰好对应 $4!$ 个有序结果，分子分母同除 $4!$，比值不变。$\square$

!!! example "例 2.1（三个囚犯）"
    三名囚犯 A、B、C 中恰有一人获赦，狱长把赦免对象告诉看守，但不让看守直接告诉囚犯。A 问看守“B 与 C 中谁将被处死”，看守回答“B 将被处死”。若被赦者是 A 时看守在 B、C 中任选其一告知，求 $P(A\mid W)$，其中 $W$ 表示看守说“B 将被处死”。

??? note "解答"
    取 $P(A)=P(B)=P(C)=1/3$。若赦免 A，则 B、C 都会被处死，看守以各 $1/2$ 的概率说出 B 或 C；若赦免 B，则看守不会说“B 将被处死”；若赦免 C，则看守必说“B 将被处死”。于是

    $$P(W)=\frac13\cdot\frac12+\frac13\cdot0+\frac13\cdot1=\frac12,\qquad P(A\cap W)=\frac13\cdot\frac12=\frac16.$$

    由定义 4.1，

    $$P(A\mid W)=\frac{P(A\cap W)}{P(W)}=\frac{1/6}{1/2}=\frac13.$$

    A 的推理把事件 $W$ 误当成 $B^{c}=\{\text{赦免者不是 }B\}$；$P(A\mid B^{c})=1/2$ 并不等于 $P(A\mid W)$，因为看守说哪一个名字还带有选择机制。$\square$

!!! example "例 3.1（掷双骰）"
    掷两枚公平骰子，样本空间为 $36$ 个等可能的有序数对。令 $A=\{\text{两骰点数相同}\}$、$B=\{\text{点数和在 }7\text{ 到 }10\text{ 之间}\}$、$C=\{\text{点数和为 }2,7,8\}$。验证 $P(A\cap B\cap C)=P(A)P(B)P(C)$，但 $A,B,C$ 并不两两独立。

??? note "解答"
    数点可得 $P(A)=6/36=1/6$、$P(B)=18/36=1/2$、$P(C)=12/36=1/3$。三者同时发生仅当两骰都是 $4$ 点，故 $P(A\cap B\cap C)=1/36=P(A)P(B)P(C)$。

    再看 $B\cap C=\{\text{点数和为 }7\text{ 或 }8\}$，其概率为 $(6+5)/36=11/36$，而 $P(B)P(C)=1/6=6/36$，二者不等，所以 $B$ 与 $C$ 不独立。可见只检查一个三元组乘法式不足以推出两两独立，更不足以按定义 4.2 推出相互独立。$\square$

## 习题

1. 从 $5$ 双不同的鞋中任取 $4$ 只，求恰好抽到一双配对的概率。
2. 甲、乙、丙三台机器生产同一零件，产量分别占 $50\%$、$30\%$、$20\%$，废品率分别为 $1\%$、$2\%$、$4\%$。随机取一件发现是废品，求它来自甲机器的概率。
3. 设 $X$ 的分布函数为 $F(x)=0$（$x<1$），$F(x)=\frac{x-1}{2}$（$1\le x<3$），$F(x)=1$（$x\ge3$）。求 $X$ 的 pdf 以及 $P(1<X\le2)$、$P(X=2)$。

??? note "习题答案"
    **1.** 总取法为 $\binom{10}{4}=210$。恰有一双配对：先选哪双配对有 $5$ 种；余下两只要来自其余 $4$ 双中的不同两双，选法 $\binom42=6$，每双各取一只有 $2^2=4$ 种，共 $5\cdot6\cdot4=120$ 种。概率 $120/210=4/7$。

    **2.** 记 $D$ 为“取到废品”，$A,B,C$ 为“来自甲、乙、丙机器”。全概率公式给出

    $$P(D)=0.5\cdot0.01+0.3\cdot0.02+0.2\cdot0.04=0.019.$$

    Bayes 公式给出 $P(A\mid D)=\frac{0.5\cdot0.01}{0.019}=\frac5{19}\approx0.263$。

    **3.** 在 $1<x<3$ 上 $f(x)=F'(x)=1/2$，其余处 $f(x)=0$。$P(1<X\le2)=F(2)-F(1)=1/2-0=1/2$；$X$ 连续，故 $P(X=2)=0$。

## 相关页面

- [概率空间与条件概率](../probability/foundations-axioms.md)：概率公理、条件概率与独立性的展开。
- [随机变量与常见分布](../probability/foundations-random-variables.md)：随机变量、分布函数与常见分布。
- [矩、大数律与中心极限定理](../probability/foundations-moments-limits.md)：期望、方差与极限理论。
- [统计推断概览](index.md) 与[极大似然估计](estimation-mle.md)：从本页的基础走向推断。
- [常见分布族](distribution-families.md)：常用离散与连续分布族、指数族与位置-尺度族。
- [多维随机变量](multiple-random-variables.md)：联合分布、边缘分布、条件分布与多维独立。
- [变换与期望](transformations-expectations.md)：随机变量变换的密度公式、期望运算与矩母函数。
