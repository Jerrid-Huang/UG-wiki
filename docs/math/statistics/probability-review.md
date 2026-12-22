# 概率论回顾

统计学用概率模型描述数据如何产生，估计与检验的论证最终都要回到样本空间、概率公理与条件概率。这一页把推断所需的基础结论串成一条线：先建立事件与概率，再用条件概率把新信息写进模型，最后把事件语言翻译成随机变量及其分布函数、概率质量函数与密度函数。阅读时把每条性质都当作三条公理的推论，就不必死记公式。

!!! tip "前置与后续"
    前置：[概率空间与条件概率](../probability/foundations-axioms.md)、[随机变量与常见分布](../probability/foundations-random-variables.md)给出公理、条件概率与分布的完整讲述；本页只保留推断所需结论。
    后续：[变换与期望](transformations-expectations.md)、[常见分布族](distribution-families.md)按阅读顺序接着展开分布变换与常见分布族。

## 1. 样本空间、事件与概率公理

统计推断的原始材料是样本，而样本必须落在某个概率空间上才有意义。这一节把一次试验的结果组织成事件，给事件族加上可列运算的封闭性，并用三条公理固定概率。后面所有性质、条件概率与分布函数都只是这三条公理的推论。

!!! abstract "定义 1.1（样本空间与事件）"
    一次试验全部可能结果构成的集合 $S$ 称为样本空间（sample space），$S$ 的子集 $A$ 称为事件（event）；$A\cup B$、$A\cap B$、$A^c$ 分别表示 $A$ 与 $B$ 至少一个发生、同时发生、$A$ 不发生。若 $A_1,A_2,\dots$ 两两不交且 $\bigcup_iA_i=S$，则称它们为 $S$ 的一个划分（partition）。

!!! abstract "定义 1.2（$\sigma$ 代数）"
    设 $\mathcal B$ 是 $S$ 的一族子集。若 (i) $\varnothing\in\mathcal B$；(ii) $A\in\mathcal B\Rightarrow A^c\in\mathcal B$；(iii) $A_1,A_2,\dots\in\mathcal B\Rightarrow\bigcup_iA_i\in\mathcal B$，则称 $\mathcal B$ 为 $\sigma$ 代数（$\sigma$-algebra）。由 DeMorgan 律，它对可列交也封闭，且 $S\in\mathcal B$。

!!! abstract "定义 1.3（概率公理）"
    定义在 $\sigma$ 代数 $\mathcal B$ 上的函数 $P$ 若满足 (1) 对任意 $A\in\mathcal B$，$P(A)\ge0$；(2) $P(S)=1$；(3) 对两两不交的 $A_1,A_2,\dots\in\mathcal B$，$P\big(\bigcup_iA_i\big)=\sum_iP(A_i)$，则称 $P$ 为概率函数（probability function），其中 (3) 称为可列可加性。

!!! abstract "定理 1.1（离散样本空间上的概率构造）"
    设 $S=\{s_1,s_2,\dots\}$ 可数，$p_1,p_2,\dots\ge0$ 且 $\sum_ip_i=1$。对 $A\subset S$ 令 $P(A)=\sum_{\{i:s_i\in A\}}p_i$（空和取 $0$），则 $P$ 是 $S$ 的全部子集上的概率函数。

??? note "证明"
    **要证**：上述 $P$ 满足定义 1.3 的三条公理。
    
    **已知**：(1) 各 $p_i\ge0$ 且 $\sum_ip_i=1$；(2) 非负项级数的值与求和次序无关。
    
    **第一步**（非负性）：$P(A)$ 是非负项之和，故 $P(A)\ge0$。
    
    **第二步**（规范性）：取 $A=S$，求和遍及全部指标，$P(S)=\sum_ip_i=1$。
    
    **第三步**（可列可加）：若 $A_1,A_2,\dots$ 两两不交，则指标集 $I_k=\{i:s_i\in A_k\}$ 两两不交且 $\bigcup_kI_k=\{i:s_i\in\bigcup_kA_k\}$，于是
    
    $$P\Big(\bigcup_kA_k\Big)=\sum_k\sum_{i\in I_k}p_i=\sum_kP(A_k).$$
    
    **结论**：三条公理成立，$P$ 是概率函数。$\square$

在有限或可数样本空间上，只要权重非负且总和为 $1$，概率就自动满足三条公理。不可数样本空间上每个样本点的概率通常为零，不能逐点赋权，必须先在 $\sigma$ 代数上给定概率；这正是定义 1.2 引入 $\sigma$ 代数的原因。

## 2. 概率的基本性质与不等式

三条公理本身不含计算法则，事件的加法、补运算与上界都要从它们推出。这一节先给出单个与两个事件的运算性质，再处理任意多事件并的概率上界；这些不等式也是统计中控制错误概率的工具。

!!! abstract "定义 2.1（递增与递减事件列）"
    若事件列满足 $E_1\subset E_2\subset\cdots$，称 $\{E_n\}$ 为递增事件列，记 $\lim_nE_n=\bigcup_nE_n$；若 $E_1\supset E_2\supset\cdots$，称为递减事件列，记 $\lim_nE_n=\bigcap_nE_n$。

!!! abstract "定理 2.1（概率的基本性质）"
    设 $P$ 是概率函数，$A,B\in\mathcal B$，则 (a) $P(\varnothing)=0$；(b) $P(A^c)=1-P(A)$，从而 $P(A)\le1$；(c) $P(B\cap A^c)=P(B)-P(A\cap B)$；(d) $P(A\cup B)=P(A)+P(B)-P(A\cap B)$；(e) 若 $A\subset B$，则 $P(A)\le P(B)$。

??? note "证明"
    **要证**：(a)–(e) 五条性质。
    
    **已知**：(1) 定义 1.3 的三条公理；(2) $S=A\cup A^c$ 且 $A\cap A^c=\varnothing$，$S=S\cup\varnothing$。
    
    **第一步**（空事件）：由 $S=S\cup\varnothing$ 且不交，$1=P(S)=P(S)+P(\varnothing)$，故 $P(\varnothing)=0$。
    
    **第二步**（补事件）：由 $S=A\cup A^c$ 且不交，$1=P(A)+P(A^c)$，故 $P(A^c)=1-P(A)$；再由 $P(A^c)\ge0$ 得 $P(A)\le1$。
    
    **第三步**（差事件）：$B=(B\cap A)\cup(B\cap A^c)$ 为不交并，故 $P(B)=P(B\cap A)+P(B\cap A^c)$，移项得 (c)。
    
    **第四步**（加法公式）：$A\cup B=A\cup(B\cap A^c)$ 为不交并，代入第三步得 $P(A\cup B)=P(A)+P(B)-P(A\cap B)$。
    
    **第五步**（单调性）：若 $A\subset B$，则 $A\cap B=A$，由第三步得 $P(B\cap A^c)=P(B)-P(A)\ge0$，即 $P(A)\le P(B)$。
    
    **结论**：五条性质均成立。$\square$

!!! abstract "定理 2.2（Boole 不等式）"
    对任意事件 $A_1,A_2,\dots$，有
    
    $$P\Big(\bigcup_iA_i\Big)\le\sum_iP(A_i).$$

??? note "证明"
    **要证**：可列并的概率不超过各事件概率之和。
    
    **已知**：定理 2.1 (e) 的单调性与定义 1.3 的可列可加性。
    
    **第一步**（不交化）：令 $A_1^*=A_1$，$A_i^*=A_i\cap\big(\bigcup_{j<i}A_j\big)^c$（$i\ge2$），则各 $A_i^*$ 两两不交且 $\bigcup_iA_i^*=\bigcup_iA_i$。
    
    **第二步**（可列可加）：$P\big(\bigcup_iA_i\big)=P\big(\bigcup_iA_i^*\big)=\sum_iP(A_i^*)$。
    
    **第三步**（逐项比较）：$A_i^*\subset A_i$，由定理 2.1 (e) 得 $P(A_i^*)\le P(A_i)$，求和即得结论。
    
    **结论**：Boole 不等式成立。$\square$

对补事件使用 Boole 不等式，并注意 $\bigcup_{i=1}^nA_i^c=\big(\bigcap_{i=1}^nA_i\big)^c$，即得 Bonferroni 不等式

$$P\Big(\bigcap_{i=1}^nA_i\Big)\ge\sum_{i=1}^nP(A_i)-(n-1).$$

当各 $P(A_i)$ 远离 $1$ 时右边可能为负，不等式仍正确但信息变弱；多个事件的精确概率还需要交的概率，Boole 与 Bonferroni 只给界。

## 3. 计数与等可能样本空间

有限样本空间上，若各样本点等可能，事件的概率就归结为计数。计数前先判断是否允许重复、是否区分顺序，再用乘法原理与组合数组装各步选择。这一模型是古典概型与不放回抽样计算的出发点。

!!! abstract "定义 3.1（等可能样本空间）"
    设 $S=\{s_1,\dots,s_N\}$ 有限，且 $P(\{s_i\})=1/N$（$i=1,\dots,N$），称该概率模型为等可能样本空间（equally likely sample space）。各样本点等可能是模型假设，不是公理推论。

!!! abstract "定理 3.1（等可能样本空间的概率）"
    在定义 3.1 的模型下，记 $|A|$ 为 $A$ 中样本点数，则
    
    $$P(A)=\frac{|A|}{N}.$$

??? note "证明"
    **要证**：等可能模型下 $P(A)=|A|/N$。
    
    **已知**：定义 3.1；定义 1.3 的可列可加性（补零事件后给出有限可加性）。
    
    **第一步**（分解）：$A$ 是 $|A|$ 个基本事件的不交并，故 $P(A)=\sum_{s\in A}P(\{s\})$。
    
    **第二步**（代入）：每个 $P(\{s\})=1/N$，共 $|A|$ 项，故 $P(A)=|A|/N$。
    
    **结论**：等可能模型下 $P(A)=|A|/N$。$\square$

计数公式用于求 $|A|$：分 $k$ 步完成、第 $i$ 步有 $n_i$ 种选择的任务共有 $n_1\cdots n_k$ 种做法；从 $n$ 个不同对象中不放回取 $r$ 个，计顺序有 $n!/(n-r)!$ 种，不计顺序有 $\binom nr$ 种（每个 $r$ 元子集对应 $r!$ 种排列）；允许重复且计顺序有 $n^r$ 种。若各样本点不等可能，必须回到定义 1.3 的求和，不能只数个数；$N$ 无限时 $|A|/N$ 也不适用。

## 4. 条件概率、全概率公式与 Bayes 公式

知道部分信息后，样本空间从 $S$ 缩小到已知事件，条件概率就是在缩小后的空间上重新归一化。按互斥原因划分样本空间可把未知概率分解为条件概率的加权和；反过来由观测结果反推原因，就是 Bayes 公式。

!!! abstract "定义 4.1（条件概率）"
    设 $B\in\mathcal B$ 且 $P(B)>0$，对 $A\in\mathcal B$ 定义 $P(A\mid B)=\frac{P(A\cap B)}{P(B)}$，称为在 $B$ 发生条件下 $A$ 的条件概率（conditional probability）。固定 $B$ 后，$P(\cdot\mid B)$ 仍满足定义 1.3 的三条公理。

!!! abstract "定义 4.2（独立性）"
    称事件 $A$ 与 $B$ 独立（independent），若 $P(A\cap B)=P(A)P(B)$。称 $A_1,\dots,A_n$ 相互独立，若对任意 $k\ge2$ 与任意 $1\le i_1<\cdots<i_k\le n$ 有 $P(\bigcap_{j=1}^kA_{i_j})=\prod_{j=1}^kP(A_{i_j})$；仅对 $k=2$ 成立时称两两独立，它弱于相互独立。

!!! abstract "定理 4.1（乘法公式与全概率公式）"
    若 $P(B)>0$，则 $P(A\cap B)=P(A\mid B)P(B)$。若 $C_1,C_2,\dots$ 是 $S$ 的划分且各 $P(C_i)>0$，则对任意事件 $A$ 有
    
    $$P(A)=\sum_iP(A\mid C_i)P(C_i).$$

??? note "证明"
    **要证**：乘法公式与全概率公式。
    
    **已知**：(1) 定义 4.1；(2) 定义 1.1 的划分；(3) 定义 1.3 的可列可加性。
    
    **第一步**（乘法公式）：由定义 4.1，$P(A\mid B)=P(A\cap B)/P(B)$，两边乘 $P(B)>0$ 即得 $P(A\cap B)=P(A\mid B)P(B)$。
    
    **第二步**（按划分分解）：$A=A\cap\big(\bigcup_iC_i\big)=\bigcup_i(A\cap C_i)$，且各 $A\cap C_i$ 两两不交，故 $P(A)=\sum_iP(A\cap C_i)$。
    
    **第三步**（逐项代入）：$P(A\cap C_i)=P(A\mid C_i)P(C_i)$，其中 $P(C_i)>0$；代入第二步得全概率公式。
    
    **结论**：两式均成立。$\square$

!!! abstract "定理 4.2（Bayes 公式）"
    在定理 4.1 的全概率公式条件下，若 $P(A)>0$，则
    
    $$P(C_i\mid A)=\frac{P(A\mid C_i)P(C_i)}{\sum_jP(A\mid C_j)P(C_j)},\qquad i=1,2,\dots.$$

??? note "证明"
    **要证**：由观测 $A$ 反推原因 $C_i$ 的条件概率公式。
    
    **已知**：定义 4.1、定理 4.1 的乘法公式与全概率公式，且 $P(A)>0$、各 $P(C_i)>0$。
    
    **第一步**（分子）：$P(C_i\mid A)=\frac{P(C_i\cap A)}{P(A)}$，而 $P(C_i\cap A)=P(A\mid C_i)P(C_i)$。
    
    **第二步**（分母）：由定理 4.1，$P(A)=\sum_jP(A\mid C_j)P(C_j)$，与 $i$ 无关。
    
    **结论**：分子除以分母即得 Bayes 公式。$\square$

独立性的补运算推论由定义直接得到：若 $A$ 与 $B$ 独立，则 $P(A\cap B^c)=P(A)-P(A\cap B)=P(A)P(B^c)$，故 $A$ 与 $B^c$ 独立；交换 $A,B$ 并重复使用即得 $A^c$ 与 $B$、$A^c$ 与 $B^c$ 也独立。反过来，只验证一个三元组的乘积式相等不足以推出两两独立：掷两枚公平骰子，令 $A=\{\text{两骰点数相同}\}$、$B=\{\text{点数和在 }7\text{ 到 }10\text{ 之间}\}$、$C=\{\text{点数和为 }2,7,8\}$，可算得 $P(A)=1/6$、$P(B)=1/2$、$P(C)=1/3$，且 $P(A\cap B\cap C)=1/36=P(A)P(B)P(C)$，但 $P(B\cap C)=11/36\ne P(B)P(C)=6/36$。

## 5. 随机变量与分布函数

样本空间可能很大，但很多问题只关心结果的某个数值特征。随机变量把样本点映成实数，累积分布函数再把所有区间概率压缩成一个函数；分布的比较因此归结为函数的比较。

!!! abstract "定义 5.1（随机变量与诱导概率）"
    设 $X:S\to\mathbb R$。若对每个 $x\in\mathbb R$ 都有 $\{s\in S:X(s)\le x\}\in\mathcal B$，则称 $X$ 为随机变量（random variable）；对任意区间 $I\subset\mathbb R$，诱导概率为 $P_X(X\in I)=P(\{s\in S:X(s)\in I\})$。离散情形对单点写作 $P_X(X=x)=P(\{s\in S:X(s)=x\})$。

!!! abstract "定义 5.2（累积分布函数）"
    随机变量 $X$ 的累积分布函数（cumulative distribution function，cdf）定义为 $F_X(x)=P_X(X\le x)$，$x\in\mathbb R$。若 $F_X=F_Y$，则称 $X$ 与 $Y$ 同分布（identically distributed）；定义只比较分布函数，不要求 $X$ 与 $Y$ 相等。

!!! abstract "定理 5.1（分布函数的判定）"
    函数 $F:\mathbb R\to[0,1]$ 是某个随机变量的 cdf，当且仅当 (i) $\lim_{x\to-\infty}F(x)=0$ 且 $\lim_{x\to+\infty}F(x)=1$；(ii) $F$ 单调不减；(iii) $F$ 右连续。充分性需要测度延拓，这里只证必要性。

??? note "证明（必要性）"
    **要证**：若 $F=F_X$，则 $F$ 满足 (i)–(iii)。
    
    **已知**：(1) $F_X(x)=P_X(X\le x)$；(2) 定理 2.1 的单调性；(3) 定义 2.1 的事件列极限；由定义 1.3 的可列可加性，递增事件列 $E_n$ 满足 $P(E_n)\to P(\bigcup_nE_n)$（把 $E_n$ 拆成两两不交的差事件）。
    
    **第一步**（单调性）：若 $x\le y$，则 $\{X\le x\}\subset\{X\le y\}$，由定理 2.1 (e) 得 $F_X(x)\le F_X(y)$。
    
    **第二步**（左端极限）：取 $x_n\downarrow-\infty$，事件列 $\{X>x_n\}$ 递增并趋于 $S$，故 $P(X>x_n)\to1$，于是 $F_X(x_n)=1-P(X>x_n)\to0$。
    
    **第三步**（右端极限）：取 $x_n\uparrow+\infty$，事件列 $\{X\le x_n\}$ 递增并趋于 $S$，故 $F_X(x_n)\to P(S)=1$。
    
    **第四步**（右连续）：取 $x_n\downarrow x$，事件列 $\{X>x_n\}$ 递增并趋于 $\{X>x\}$，故 $F_X(x_n)=1-P(X>x_n)\to1-P(X>x)=P(X\le x)$。
    
    **结论**：$F_X$ 满足 (i)–(iii)。$\square$

同分布只要求 $F_X=F_Y$，不要求 $X=Y$：同一枚公平硬币掷两次，“第一次正面”与“第二次正面”同分布，但在同一结果上取值不同。右连续由 $X\le x$ 中的不等号带来；若改用 $X<x$，端点处的跃变会归到左侧。

## 6. 概率质量函数与密度函数

离散随机变量把概率集中在至多可列个点上，连续型随机变量在单点的概率为零，只能用密度在区间上的积分表示概率。两类函数都非负且总和或积分为 $1$；这一节给出它们与分布函数的对应关系，并说明端点取值的处理。

!!! abstract "定义 6.1（概率质量函数与概率密度函数）"
    若随机变量 $X$ 取值至多可列个点，称其为离散型（discrete），其概率质量函数（probability mass function，pmf）为 $f_X(x)=P(X=x)$，且 $F_X(x)=\sum_{t\le x}f_X(t)$。若存在非负函数 $f_X$ 使 $F_X(x)=\int_{-\infty}^{x}f_X(t)\,\mathrm dt$，称 $X$ 为连续型（continuous），$f_X$ 为其概率密度函数（probability density function，pdf）；若 $F_X$ 可微，则 $f_X(x)=F_X'(x)$。

!!! abstract "定理 6.1（连续型的单点概率）"
    若 $X$ 为连续型，则对任意 $x\in\mathbb R$ 有 $P(X=x)=0$；从而对任意 $a<b$，端点是否包含不影响概率：
    
    $$P(a<X<b)=P(a\le X\le b)=\int_a^bf_X(t)\,\mathrm dt.$$

??? note "证明"
    **要证**：连续型随机变量在单点的概率为零，且区间端点是否包含不影响概率。
    
    **已知**：定义 6.1 的 $F_X(x)=\int_{-\infty}^{x}f_X(t)\,\mathrm dt$，故 $F_X$ 连续；定理 2.1 的单调性与加法公式。
    
    **第一步**（夹逼）：对任意 $\varepsilon>0$，有 $\{X=x\}\subset\{x-\varepsilon<X\le x\}$，故 $0\le P(X=x)\le P(x-\varepsilon<X\le x)=F_X(x)-F_X(x-\varepsilon)$。
    
    **第二步**（取极限）：$F_X$ 连续，令 $\varepsilon\downarrow0$ 得 $F_X(x)-F_X(x-\varepsilon)\to0$，于是 $P(X=x)=0$。
    
    **第三步**（端点）：由单点概率为零，$P(a<X\le b)=P(a\le X\le b)=P(a<X<b)$，而 $P(a<X\le b)=F_X(b)-F_X(a)=\int_a^bf_X(t)\,\mathrm dt$。
    
    **结论**：单点概率为零，端点是否包含不影响概率。$\square$

对离散型不能这样改写：$P(X=a)$ 可能为正，端点必须写清。pmf 与 pdf 都非负且分别满足 $\sum_xf_X(x)=1$ 与 $\int_{-\infty}^{\infty}f_X(t)\,\mathrm dt=1$；反过来，非负且总和为 $1$ 的数列可直接作 pmf（在至多可列支撑上沿用定理 1.1 的赋权构造），非负且积分为 $1$ 的函数也可用来定义 $F(x)=\int_{-\infty}^{x}f(t)\,\mathrm dt$，但把它实现为某个随机变量的 cdf 需要测度延拓，本页不展开。

## 例题

!!! example "例 3.1（四张 A）"
    从洗匀的 $52$ 张扑克牌中自上而下发四张牌。分别用组合计数与乘法公式求四张都是 A 的概率，并说明两者一致的原因。

??? note "解答"
    **组合计数**：四张牌的无序组合共有 $\binom{52}{4}=270725$ 种，其中只有一种含全部四张 A，故概率为 $1/270725$。
    
    **乘法公式**：第一张是 A 的概率为 $4/52$；若第一张已是 A，第二张是 A 的条件概率为 $3/51$，依次为 $2/50$、$1/49$。由定理 4.1 连乘得
    
    $$\frac4{52}\cdot\frac3{51}\cdot\frac2{50}\cdot\frac1{49}=\frac1{270725}.$$
    
    两种算法一致：不计顺序的每个组合恰好对应 $4!$ 个有序结果，分子分母同除 $4!$，比值不变。$\square$

!!! example "例 4.1（三个囚犯）"
    三名囚犯 A、B、C 中恰有一人获赦，狱长把赦免对象告诉看守，但不让看守直接告诉囚犯。A 问看守“B 与 C 中谁将被处死”，看守回答“B 将被处死”。若被赦者是 A 时看守在 B、C 中等概率任选其一告知，求 $P(A\mid W)$，其中 $W$ 表示看守说“B 将被处死”。

??? note "解答"
    记 $A,B,C$ 分别为三人获赦的事件，则 $P(A)=P(B)=P(C)=1/3$。若赦免 A，则 B、C 都会被处死，看守以各 $1/2$ 的概率说出 B 或 C；若赦免 B，则看守不会说“B 将被处死”；若赦免 C，看守必说“B 将被处死”。于是
    
    $$P(W)=\frac13\cdot\frac12+\frac13\cdot0+\frac13\cdot1=\frac12,\qquad P(A\cap W)=\frac13\cdot\frac12=\frac16.$$
    
    由定义 4.1，$P(A\mid W)=\frac{P(A\cap W)}{P(W)}=\frac{1/6}{1/2}=\frac13$。
    
    囚犯 A 把事件 $W$ 误当成 $B^c=\{\text{赦免者不是 }B\}$；$P(A\mid B^c)=1/2$ 并不等于 $P(A\mid W)$，因为看守说哪一个名字还带有选择机制。$\square$

## 习题

1. 从 $5$ 双不同的鞋中任取 $4$ 只，求恰好抽到一双配对的概率。
2. 设 $X$ 的分布函数为 $F(x)=0$（$x<1$），$F(x)=\frac{x-1}{2}$（$1\le x<3$），$F(x)=1$（$x\ge3$）。求 $X$ 的 pdf 以及 $P(1<X\le2)$、$P(X=2)$。

??? note "习题答案"
    **1.** 总取法为 $\binom{10}{4}=210$。恰有一双配对：先选哪双配对有 $5$ 种；余下两只要来自其余 $4$ 双中的不同两双，选法 $\binom42=6$，每双各取一只有 $2^2=4$ 种，共 $5\cdot6\cdot4=120$ 种。概率 $120/210=4/7$。
    
    **2.** 在 $1<x<3$ 上 $f(x)=F'(x)=1/2$，其余处 $f(x)=0$。$P(1<X\le2)=F(2)-F(1)=1/2-0=1/2$；$X$ 连续，故 $P(X=2)=0$。

## 相关页面

- 先修：[概率空间与条件概率](../probability/foundations-axioms.md)、[随机变量与常见分布](../probability/foundations-random-variables.md)：本页结论的完整讲述与更多例子。
- 后续：[变换与期望](transformations-expectations.md)、[常见分布族](distribution-families.md)、[多维随机变量](multiple-random-variables.md)、[随机样本的性质](random-sample.md)：从分布变换、常见分布族走向多维与样本。
- 工具：[矩、大数律与中心极限定理](../probability/foundations-moments-limits.md)：期望、方差与极限理论，也是后面推断的工具。
- 延伸：[数据简化原理（充分性、极小充分、辅助统计量、完备性与指数族）](sufficiency-crlb.md)、[点估计](estimation-mle.md) 与 [数理统计](index.md)：进入推断本体及全课程总览。
