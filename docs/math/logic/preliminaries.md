# 预备知识：集合、Peano 公理与可数集

数理逻辑把“证明”变成可以机械检查的符号操作，而符号串、公式集与证明序列本身都是集合与自然数上的对象。以下用 $\mathbb{N}=\{0,1,2,\dots\}$ 记自然数集。本页为“形式化—算术化—界限”的整条链条准备集合与映射、Peano 公理与递归定义、可数性、选择公理与良序等工具，将证明递归定义定理、强归纳法与 Cantor 定理；这些结论支撑后续页面中的语言构造、递归定义与集合论证。

!!! tip "前置与后续"
    本页无前置知识，只需高中阶段的集合与函数直观。后续：[命题演算](propositional.md)、[谓词演算](predicate.md)、[形式算术与递归函数](formal-arithmetic.md)、[递归论：递归函数与可计算性](recursion-theory.md)、[不完备性定理](incompleteness.md)。

## 1. 集合、关系与映射

!!! abstract "定义 1.1（集合、有序对与等价关系）"
    设 $A,B$ 为集合。$a\in A$ 表示 $a$ 是 $A$ 的元素，$A\subseteq B$ 表示 $A$ 的每个元素都属于 $B$；$A\cup B$、$A\cap B$、$A\setminus B$ 分别为并、交、差。$A$ 的全体子集构成的集合称为**幂集**（power set），记作 $\mathcal{P}(A)$。
    
    由 $a\in A$ 与 $b\in B$ 组成的**有序对**（ordered pair）记作 $(a,b)$，其特征是 $(a,b)=(a',b')\iff a=a'\wedge b=b'$；$A\times B=\{(a,b):a\in A,\ b\in B\}$ 称为**笛卡儿积**（Cartesian product）。
    
    若 $R\subseteq A\times A$ 且 $R$ 自反、对称、传递，则称 $R$ 为 $A$ 上的**等价关系**（equivalence relation）；$[a]=\{b\in A:aRb\}$ 称为 $a$ 的**等价类**（equivalence class），全体等价类构成的集合 $A/R$ 称为**商集**（quotient set）。

有序对把两个对象打包成一个对象，是书写公式串与证明序列的技术前提；商集把表示不同但等价的对象合并为一个对象。

!!! abstract "定义 1.2（映射与等势）"
    映射 $f:A\to B$ 满足每个 $a\in A$ 对应唯一 $f(a)\in B$；$A$ 称为**定义域**（domain），$\mathrm{ran}(f)=\{f(a):a\in A\}$ 称为**值域**（range）。若 $f(a)=f(a')$ 蕴含 $a=a'$，称 $f$ 为**单射**（injection）；若 $\mathrm{ran}(f)=B$，称 $f$ 为**满射**（surjection）；既单又满的映射称为**双射**（bijection）。
    
    当存在双射 $A\to B$ 时，称 $A$ 与 $B$ **等势**（equipotent），记作 $|A|=|B|$；当存在单射 $A\to B$ 时记作 $|A|\le|B|$，若 $|A|\le|B|$ 且 $A,B$ 不等势，记作 $|A|<|B|$。

等势只要求能一一配对，不要求元素相同：$n\mapsto2n$ 给出 $\mathbb{N}$ 与其真子集 $\{0,2,4,\dots\}$ 的双射。

!!! abstract "定理 1.1（Cantor–Bernstein）"
    若存在单射 $A\to B$ 与单射 $B\to A$，则 $|A|=|B|$。

??? note "证明"
    **要证**：存在双射 $h:A\to B$。
    
    **已知**：单射 $f:A\to B$ 与 $g:B\to A$（定理假设）；定义 1.1、1.2。令 $A_0=A\setminus\mathrm{ran}(g)$，并令
    
    $$A_*=\bigcap\{X\subseteq A:A_0\subseteq X,\ g(f(X))\subseteq X\}.$$
    
    这里 $X=A$ 属于该族，故交集有定义；并且 $A_0\subseteq A_*$、$g(f(A_*))\subseteq A_*$，因为对族中每个 $X$ 都有 $A_*\subseteq X$，从而 $g(f(A_*))\subseteq g(f(X))\subseteq X$。
    
    **第一步（计算 $A_*\setminus A_0$）**：由 $g(f(A_*))\subseteq\mathrm{ran}(g)$ 与 $A_0$ 不交，得 $g(f(A_*))\subseteq A_*\setminus A_0$。反过来令 $Y=A_0\cup g(f(A_*))$，则
    
    $$g(f(Y))=g(f(A_0))\cup g(f(g(f(A_*))))\subseteq g(f(A_*))\subseteq Y,$$
    
    故 $Y$ 属于上述族，$A_*\subseteq Y$，于是 $A_*\setminus A_0\subseteq g(f(A_*))$，即 $A_*\setminus A_0=g(f(A_*))$。
    
    **第二步（拼接 $h$）**：令 $h(a)=f(a)$（$a\in A_*$），$h(a)=g^{-1}(a)$（$a\notin A_*$）。因为 $A\setminus A_*\subseteq A\setminus A_0=\mathrm{ran}(g)$，所以 $g^{-1}(a)$ 存在，$h$ 是 $A$ 上的函数。
    
    **第三步（$h$ 是双射）**：两片各自单射，且值域不交：若 $f(a)=g^{-1}(c)$，其中 $a\in A_*$、$c\notin A_*$，则 $g(f(a))=c\notin A_*$，但 $g(f(a))\in g(f(A_*))=A_*\setminus A_0\subseteq A_*$，矛盾，故 $h$ 单射。任取 $b\in B$：若 $g(b)\in A_*$，则 $g(b)\notin A_0$，故 $g(b)\in g(f(A_*))$，写 $g(b)=g(f(a))$、$a\in A_*$，由 $g$ 单射得 $b=f(a)=h(a)$；若 $g(b)\notin A_*$，则 $h(g(b))=b$。故 $h$ 满射。
    
    **结论**：$h$ 是双射，故 $|A|=|B|$。$\square$

## 2. Peano 公理、递归定义与归纳

日常使用自然数靠的是“一直数下去”，公理化的目标是把这种直观压缩成可以逐条检查的条件。

!!! abstract "定义 2.1（Peano 系统）"
    一个 **Peano 系统**（Peano system）是一个三元组 $(N,0,S)$，其中 $N$ 是集合，$0\in N$，$S:N\to N$ 是映射，且满足：

    1. $0\notin\mathrm{ran}(S)$；
    2. $S$ 是单射，即 $S(m)=S(n)\Rightarrow m=n$；
    3. **归纳原理**（principle of induction）：若 $M\subseteq N$ 满足 $0\in M$ 且 $\forall n\,(n\in M\to S(n)\in M)$，则 $M=N$。

    $N$ 的元素称为**自然数**（natural number），$S(n)$ 称为 $n$ 的**后继**（successor）；约定 $1=S(0)$，$2=S(1)$，依此类推。

三条公理各排除一种情形：第 1 条禁止“绕回起点”，第 2 条禁止“两条链合并”，第 3 条排除挂在 $0$ 之外的链。本页在标准 Peano 系统 $(\mathbb{N},0,S)$（$S(n)=n+1$）上工作。

!!! abstract "定理 2.1（递归定义定理）"
    设 $(N,0,S)$ 是 Peano 系统，$X$ 是集合，$x_0\in X$，$F:X\to X$ 是映射。则存在唯一映射 $h:N\to X$ 使
    
    $$h(0)=x_0,\qquad h\bigl(S(n)\bigr)=F\bigl(h(n)\bigr).$$

??? note "证明"
    **要证**：存在唯一映射 $h:N\to X$ 使 $h(0)=x_0$ 且 $h\bigl(S(n)\bigr)=F\bigl(h(n)\bigr)$ 对一切 $n\in N$ 成立。
    
    **已知**：定义 2.1 的三条公理；$x_0\in X$ 与 $F:X\to X$ 是定理假设。对每个 $m\in N$，记 $S^m(0)$ 为 $S$ 在 $0$ 上的 $m$ 次迭代，$D_m=\{0,S(0),\dots,S^m(0)\}$。若 $S^i(0)=S^j(0)$ 而 $i<j$（这里 $i,j$ 是自然数下标），对 $i$ 归纳：$i=0$ 用公理 1，$i>0$ 用公理 2 化归；故 $S(m)=S^{m+1}(0)\notin D_m$。又 $\bigcup_mD_m=N$：该并集含 $0$ 且对 $S$ 封闭，用公理 3。
    
    **第一步（有限段上定义）**：先在有限初始段上满足递归，因为直接对 $N$ 定义 $h$ 是循环的。称 $m$ **可定义**，若存在 $h_m:D_m\to X$ 满足 $h_m(0)=x_0$，且对每个 $k\in D_m$，只要 $S(k)\in D_m$ 就有 $h_m\bigl(S(k)\bigr)=F\bigl(h_m(k)\bigr)$。
    
    **第二步（对 $m$ 归纳）**：$m=0$ 时取 $h_0(0)=x_0$，没有递归条件要验。设 $h_m$ 已给出，令 $h_{S(m)}$ 在 $D_m$ 上等于 $h_m$，并令 $h_{S(m)}\bigl(S(m)\bigr)=F\bigl(h_m(m)\bigr)$；由 $S(m)\notin D_m$，这是 $D_{S(m)}$ 上的函数。验证递归条件：对 $k\in D_m$，若 $S(k)=S(m)$，由 $S$ 单射得 $k=m$，正是新设的一条；若 $S(k)\ne S(m)$，则 $S(k)\in D_m$，由 $h_m$ 的递归条件成立。由归纳原理，每个 $m$ 可定义。
    
    **第三步（拼合与唯一性）**：若 $h_m,h'_m$ 都满足第一步的条件，则 $h_m=h'_m$：对 $k\in D_m$ 按其到 $0$ 的步数归纳，$k=0$ 处都取 $x_0$，$k=S(j)$ 处都等于 $F\bigl(h_m(j)\bigr)=F\bigl(h'_m(j)\bigr)$。故 $h=\bigcup_mh_m$ 是以 $\bigcup_mD_m=N$ 为定义域的函数，且满足两式。若 $h'$ 也满足两式，令 $M=\{n\in N:h(n)=h'(n)\}$，则 $0\in M$，且 $n\in M$ 推出 $S(n)\in M$，由归纳原理 $M=N$，即 $h'=h$。
    
    **结论**：存在唯一的 $h$ 满足递归式。$\square$

!!! abstract "定义 2.2（加法、乘法与序）"
    在 $(\mathbb{N},0,S)$ 上，对每个固定的 $a$，在定理 2.1 中取 $X=\mathbb{N}$、$x_0=a$、$F=S$，得到唯一的函数 $b\mapsto a+b$ 满足
    
    $$a+0=a,\qquad a+S(b)=S(a+b).$$
    
    对同一固定的 $a$，再取 $x_0=0$、$F(b)=a+b$ 得乘法
    
    $$a\cdot0=0,\qquad a\cdot S(b)=a\cdot b+a.$$
    
    对 $m,n\in\mathbb{N}$，$m\le n$ 表示存在 $k\in\mathbb{N}$ 使 $m+k=n$；$m<n$ 表示 $m\le n$ 且 $m\ne n$。
    
    若 $B\subseteq\mathbb{N}$ 非空且存在 $a\in B$ 使 $a\le x$ 对一切 $x\in B$ 成立，则称 $a$ 为 $B$ 的**最小元**（least element）。

两个 Peano 系统之间保 $0$ 与后继的双射称为**同构**（isomorphism）；下面的定理说明这种双射存在且唯一。

!!! abstract "定理 2.2（Peano 系统在同构意义下唯一）"
    设 $(N,0,S)$ 与 $(N',0',S')$ 都是 Peano 系统，则存在唯一的双射 $h:N\to N'$ 使 $h(0)=0'$ 且 $h(S(n))=S'(h(n))$ 对一切 $n\in N$ 成立，即任意两个 Peano 系统同构。

??? note "证明（Peano 系统在同构意义下唯一）"
    **要证**：存在唯一的双射 $h:N\to N'$ 使 $h(0)=0'$ 且 $h(S(n))=S'(h(n))$ 对一切 $n\in N$ 成立。
    
    **已知**：$(N,0,S)$ 与 $(N',0',S')$ 都是 Peano 系统；定义 2.1 的三条公理对两者成立；定理 2.1。由公理 3 得 $\{0\}\cup\mathrm{ran}(S)=N$：该集合含 $0$ 且对 $S$ 封闭，故每个非零元都是后继。
    
    **第一步（存在性）**：在定理 2.1 中取 $X=N'$、$x_0=0'$、$F=S'$，得 $h:N\to N'$ 满足 $h(0)=0'$ 且 $h(S(n))=S'(h(n))$。
    
    **第二步（$h$ 单射）**：令 $M=\{n\in N:\forall m\in N\,(h(n)=h(m)\to n=m)\}$。先证 $0\in M$：若 $h(m)=h(0)=0'$ 而 $m\ne0$，写 $m=S(k)$，则 $h(m)=S'(h(k))\ne0'$（公理 1），矛盾。设 $n\in M$ 且 $h(S(n))=h(m)$：若 $m=0$，则 $S'(h(n))=0'$ 与公理 1 矛盾；故 $m\ne0$，写 $m=S(k)$，由 $S'$ 单射得 $h(n)=h(k)$，由 $n\in M$ 得 $n=k$，于是 $S(n)=m$。故 $S(n)\in M$，由归纳原理 $M=N$，$h$ 单射。
    
    **第三步（$h$ 满射）**：$0'=h(0)\in h(N)$；若 $n'\in h(N)$，写 $n'=h(n)$，则 $S'(n')=h(S(n))\in h(N)$。由 $N'$ 上的归纳原理 $h(N)=N'$。
    
    **第四步（唯一性）**：若 $h'$ 也满足两式，则 $h'$ 满足定理 2.1 的定义条件，由那里的唯一性 $h'=h$。
    
    **结论**：$h$ 是唯一的同时保持 $0$ 与后继的双射，即任意两个 Peano 系统同构。$\square$

!!! abstract "定理 2.3（强归纳法）"
    设 $P$ 是 $(\mathbb{N},0,S)$ 上的性质。若对每个 $n\in\mathbb{N}$，从“一切 $m<n$ 都满足 $P(m)$”能推出 $P(n)$，则一切 $n\in\mathbb{N}$ 都满足 $P(n)$。

??? note "证明"
    **要证**：$\forall n\,P(n)$。
    
    **已知**：定义 2.1 的归纳原理；定义 2.2 的加法与序。先记三条事实：每个非零元都是后继（由公理 3 得 $\{0\}\cup\mathrm{ran}(S)=\mathbb{N}$）；$n\ne S(n)$（对 $n$ 归纳：$n=0$ 用公理 1，$n$ 到 $S(n)$ 用公理 2）；若 $m<S(n)$，则 $m\le n$（写 $m+k=S(n)$，由 $m\ne S(n)$ 得 $k\ne0$，写 $k=S(j)$，则 $S(m+j)=m+S(j)=m+k=S(n)$，由 $S$ 单射得 $m+j=n$）。
    
    **第一步（改写为累积性质）**：令 $Q(n)$ 表示“一切 $m<n$ 满足 $P(m)$”。由定理假设，$Q(n)$ 成立时 $P(n)$ 成立。
    
    **第二步（对 $n$ 归纳）**：$n=0$ 时不存在 $m<0$，故 $Q(0)$ 是空条件。设 $Q(n)$ 成立，则 $P(n)$ 成立；由上面第三条事实，任一 $m<S(n)$ 满足 $m\le n$，即 $m<n$ 或 $m=n$，两种情况都有 $P(m)$，故 $Q(S(n))$ 成立。由归纳原理 $\forall n\,Q(n)$。
    
    **结论**：由 $n+S(0)=S(n)$ 与 $n\ne S(n)$ 得 $n<S(n)$，故 $Q(S(n))$ 给出 $P(n)$，从而一切 $n\in\mathbb{N}$ 都满足 $P(n)$。$\square$

强归纳法给出最小元原理：$\mathbb{N}$ 的每个非空子集都有最小元。事实上，若 $B\subseteq\mathbb{N}$ 非空且无最小元，对 $n$ 用强归纳可证 $n\notin B$：若 $n\in B$，则它比 $B$ 中其余元素都小，即是最小元，矛盾；于是 $B=\varnothing$，与 $B$ 非空矛盾。

## 3. 可数集与不可数集

无穷集合也分大小，而“大小”的可操作标准就是等势；把集合的元素排成一列的能力，则是可计算性理论的起点。

!!! abstract "定义 3.1（有限、可数与不可数）"
    集合 $A$ 称为**有限的**（finite），若存在 $n\in\mathbb{N}$ 使 $A$ 与 $\{0,1,\dots,n-1\}$ 等势；否则称为**无限的**（infinite）。$A$ 称为**可数的**（countable），若 $A$ 有限，或者存在双射 $\mathbb{N}\to A$；后者等价于能把 $A$ 的元素不重不漏地排成无穷序列 $a_0,a_1,a_2,\dots$。不是可数集的集合称为**不可数的**（uncountable）。

可数性只保证存在枚举，不保证枚举可计算；判断公式集大小时会反复用到它，见[命题演算](propositional.md) 与[递归论：递归函数与可计算性](recursion-theory.md)。

!!! abstract "命题 3.1（可数个可数集之并可数）"
    设 $A_0,A_1,A_2,\dots$ 是一列**非空**可数集，每个 $A_i$ 可排成 $a_{i,0},a_{i,1},\dots$（有限时允许重复），则并集 $A=\bigcup_{i\in\mathbb{N}}A_i$ 可数。

??? note "证明（可数个可数集之并可数）"
    **要证**：$A=\bigcup_{i\in\mathbb{N}}A_i$ 可数，即 $A$ 有限或存在双射 $\mathbb{N}\to A$。
    
    **已知**：定义 3.1、定理 2.1（用于递归定义 $h$）；定理 2.3（强归纳法，并由其推出 $\mathbb{N}$ 的每个非空子集有最小元）；$\pi(m,n)=2^m(2n+1)-1$ 是双射 $\mathbb{N}\times\mathbb{N}\to\mathbb{N}$（任一正整数唯一写成 $2^m$ 与奇数之积，而奇数即 $2n+1$）。
    
    **第一步（化归）**：若 $A$ 有限，按定义 3.1 已可数，故设 $A$ 无限。
    
    **第二步（先造满射）**：令 $\sigma:\mathbb{N}\to\mathbb{N}\times\mathbb{N}$ 为 $\pi$ 的逆，记 $\sigma(n)=(i_n,j_n)$，定义 $g(n)=a_{i_n,j_n}\in A$。对任意 $a\in A$，有 $a=a_{i,j}$ 对某个 $i,j$ 成立，而 $\pi$ 满射，故存在 $n$ 使 $\sigma(n)=(i,j)$，于是 $g(n)=a$；$g$ 是满射。
    
    **第三步（去重）**：递归地令 $h(0)=g(0)$；设 $h(0),\dots,h(n)$ 已取定，令 $h(n+1)=g(k)$，其中 $k$ 是使 $g(k)\notin\{h(0),\dots,h(n)\}$ 的最小下标。这样的 $k$ 存在：否则 $A=\mathrm{ran}(g)$ 至多有 $n+1$ 个元素，与 $A$ 无限矛盾。故 $h$ 对一切 $n$ 有定义，且由构造是单射。
    
    **第四步（双射）**：若某 $a=g(k)$ 不在 $\mathrm{ran}(h)$ 中，取这样的最小 $k$。因 $h(0)=g(0)$，有 $k\ge1$；由 $k$ 的最小性，$g(0),\dots,g(k-1)\in\mathrm{ran}(h)$，取 $L$ 使它们都在 $\{h(0),\dots,h(L)\}$ 中。第 $L+1$ 步选出的下标 $m$ 满足 $g(m)\notin\{h(0),\dots,h(L)\}$，故 $m\le k$（$g(k)$ 也不在该集合中）。若 $m<k$，则 $g(m)$ 是 $g(0),\dots,g(k-1)$ 之一，按 $L$ 的取法 $g(m)\in\{h(0),\dots,h(L)\}$，与 $m$ 的取法矛盾；故 $m=k$，即 $a=g(k)=h(L+1)\in\mathrm{ran}(h)$，矛盾。因此 $\mathrm{ran}(h)=A$。
    
    **结论**：$h:\mathbb{N}\to A$ 是双射（或 $A$ 有限），故 $A$ 可数。$\square$

由命题 3.1 的配对函数可得 $\mathbb{N}\times\mathbb{N}$ 可数，进而 $\mathbb{Z}$ 与 $\mathbb{Q}$ 也都可数。

!!! abstract "定理 3.1（Cantor 定理）"
    对任意集合 $A$，不存在从 $A$ 到其幂集 $\mathcal{P}(A)$ 的满射。特别地，$|A|<|\mathcal{P}(A)|$。

??? note "证明"
    **要证**：对任意 $g:A\to\mathcal{P}(A)$ 都存在 $D\subseteq A$ 使 $D\notin\mathrm{ran}(g)$，故 $g$ 不是满射。
    
    **已知**：定义 1.1 的幂集、定义 1.2 的满射与 $|A|\le|B|$。
    
    **第一步（造对角集）**：设 $g:A\to\mathcal{P}(A)$ 是任意映射，令
    
    $$D=\{a\in A:a\notin g(a)\}\subseteq A.$$
    
    则 $D\in\mathcal{P}(A)$。
    
    **第二步（反证）**：若 $D=g(a_0)$ 对某个 $a_0\in A$ 成立，则 $a_0\in D$ 时由 $D$ 的定义得 $a_0\notin g(a_0)=D$，矛盾；$a_0\notin D=g(a_0)$ 时 $a_0$ 满足 $D$ 的定义中的条件，得 $a_0\in D$，同样矛盾。故 $D\notin\mathrm{ran}(g)$，$g$ 不是满射。
    
    **第三步（换算成严格小于）**：$a\mapsto\{a\}$ 是 $A\to\mathcal{P}(A)$ 的单射，故 $|A|\le|\mathcal{P}(A)|$；第二步说明不存在满射，特别地不存在双射，故 $A$ 与 $\mathcal{P}(A)$ 不等势。
    
    **结论**：不存在 $A$ 到 $\mathcal{P}(A)$ 的满射，且 $|A|<|\mathcal{P}(A)|$。$\square$

由定理 3.1，$\mathcal{P}(\mathbb{N})$ 不可数；把实数写成二进制展开可与 $\mathcal{P}(\mathbb{N})$ 配对（可数个双重表示不影响等势），故 $\mathbb{R}$ 也不可数。

## 4. 选择公理与良序

对任意集合族同时选取元素的存在性断言依赖选择公理；本页把选择公理与良序定理列为工具。

!!! abstract "定义 4.1（选择公理与良序）"
    **选择公理**（Axiom of Choice，AC）：若 $\{A_i\}_{i\in I}$ 是一族非空集合，则存在定义在 $I$ 上的函数 $f$，使 $f(i)\in A_i$ 对每个 $i\in I$ 成立；这样的 $f$ 称为**选择函数**（choice function）。
    
    集合 $A$ 上的二元关系 $\preceq$ 若满足自反性、反对称性、传递性，且对每个非空 $B\subseteq A$，都存在 $a\in B$ 使 $a\preceq x$ 对一切 $x\in B$ 成立（称 $a$ 为 $B$ 的 $\preceq$-最小元），则称 $\preceq$ 为 $A$ 上的**良序**（well-ordering），$(A,\preceq)$ 称为**良序集**。**良序定理**（well-ordering theorem）：每个集合都可以被良序化。

!!! abstract "定理 4.1（良序定理推出选择公理）"
    设每个集合都可以被良序化（良序定理）。若 $\{A_i\}_{i\in I}$ 是一族非空集合，则存在 $I$ 上的选择函数 $f$，即 $f(i)\in A_i$ 对每个 $i\in I$ 成立。

??? note "证明"
    **要证**：存在函数 $f:I\to\bigcup_{i\in I}A_i$ 使 $f(i)\in A_i$ 对一切 $i\in I$ 成立。
    
    **已知**：良序定理（定义 4.1）；每个 $A_i$ 非空。对 $A=\bigcup_{i\in I}A_i$ 取良序 $\preceq$，并令 $\preceq_i$ 为 $\preceq$ 在 $A_i$ 上的限制：$A_i$ 的非空子集也是 $A$ 的非空子集，其 $\preceq$-最小元属于 $A_i$，故 $\preceq_i$ 是 $A_i$ 上的良序。
    
    **第一步（写下候选）**：定义 $f(i)=\min_{\preceq_i}A_i$。
    
    **第二步（说明是函数并取值于 $A_i$）**：因 $A_i$ 非空，最小元存在；若 $x,y$ 都是最小元，则 $x\preceq_i y$ 与 $y\preceq_i x$ 同时成立，由反对称性 $x=y$，故 $f$ 良定义；最小元属于 $A_i$，故 $f(i)\in A_i$。
    
    **结论**：$f$ 是 $I$ 上的选择函数，故良序定理推出选择公理。$\square$

选择公理与良序定理在通常的集合论中等价；本页只证良序定理推出选择公理这一方向。

## 例题

!!! example "例 5.1（Peano 公理下证明加法结合律）"
    在 $(\mathbb{N},0,S)$ 中，加法由定义 2.2 的递归式给出。证明 $(a+b)+c=a+(b+c)$ 对一切自然数 $a,b,c$ 成立。

??? note "解答"
    对 $c$ 作归纳。$c=0$ 时 $(a+b)+0=a+b=a+(b+0)$，两端都由加法的递归式得到。
    
    设 $(a+b)+c=a+(b+c)$，则
    
    $$(a+b)+S(c)=S\bigl((a+b)+c\bigr)=S\bigl(a+(b+c)\bigr)=a+S(b+c)=a+\bigl(b+S(c)\bigr),$$
    
    其中第一步与最后一步用 $x+S(y)=S(x+y)$，中间一步用归纳假设。由归纳原理，结论对一切 $c$ 成立。$\square$

!!! example "例 5.2（用商集从 $\mathbb{N}$ 造出 $\mathbb{Z}$）"
    在 $\mathbb{N}\times\mathbb{N}$ 上定义 $(a,b)\sim(c,d)\iff a+d=c+b$。验证 $\sim$ 是等价关系，并说明 $\mathbb{N}\times\mathbb{N}/\sim$ 与整数集 $\mathbb{Z}$ 一一对应。

??? note "解答"
    自反性：$a+b=a+b$。对称性：若 $a+d=c+b$，则 $c+b=a+d$。
    
    传递性：若 $(a,b)\sim(c,d)$ 且 $(c,d)\sim(e,f)$，即 $a+d=c+b$ 与 $c+f=e+d$，两式相加得
    
    $$a+d+c+f=c+b+e+d.$$
    
    由交换律（同样由归纳原理证明）与例 5.1 的结合律，此式即 $(a+f)+(c+d)=(e+b)+(c+d)$；再由消去律（对第三个加数归纳：$c+d=0$ 时平凡，$c+d=S(x)$ 时由 $S$ 单射化归）得 $a+f=e+b$，故 $(a,b)\sim(e,f)$。
    
    映射 $[(a,b)]\mapsto a-b$（把 $a-b$ 理解为 $\mathbb{Z}$ 中的差）与代表元无关：若 $(a,b)\sim(c,d)$，则 $a+d=c+b$，故 $a-b=c-d$。反过来，任意整数 $n$ 在 $n\ge0$ 时取 $(a,b)=(n,0)$，在 $n<0$ 时取 $(a,b)=(0,-n)$，于是 $[(a,b)]\mapsto a-b$ 满射；若 $a-b=c-d$，则 $a+d=c+b$，故 $(a,b)\sim(c,d)$，于是它单射。因此 $\mathbb{N}\times\mathbb{N}/\sim$ 与 $\mathbb{Z}$ 一一对应。$\square$

## 习题

1. 判定 $S(n)\ne n$ 在任意 Peano 系统 $(N,0,S)$ 中是否对一切 $n\in N$ 成立，并给出证明。
2. 举例说明定义 4.1 中“每个非空子集有最小元”不能由自反、反对称、传递推出：在 $\mathbb{Z}$ 上取通常的 $\le$，验证前三条成立，并指出失败的非空子集。
3. 命题 3.1 中“每个 $A_i$ 非空”能否去掉？若允许出现空集，结论是否仍成立？说明理由。

??? note "习题答案"
    **1.** 令 $M=\{n\in N:S(n)\ne n\}$。$S(0)\ne0$ 由定义 2.1 的公理 1 给出，故 $0\in M$。设 $n\in M$，即 $S(n)\ne n$；若 $S(S(n))=S(n)$，由 $S$ 是单射得 $S(n)=n$，与 $n\in M$ 矛盾，故 $S(S(n))\ne S(n)$，即 $S(n)\in M$。由归纳原理 $M=N$。
    
    **2.** 在 $\mathbb{Z}$ 上取通常的 $\le$。自反性由 $x\le x$，反对称性由 $x\le y$ 且 $y\le x$ 推出 $x=y$，传递性由序的定义直接验证。但非空子集 $\{-1,-2,-3,\dots\}$ 没有最小元：任取其中元素 $-n$，$-n-1$ 也在其中且 $-n-1<-n$。故 $\le$ 不是 $\mathbb{Z}$ 上的良序，最小元条件独立于前三条。
    
    **3.** 能去掉。空集不影响并集，可先删去；若删后没有非空集，并集为空，按定义 3.1 可数。若删后只剩有限个非空集，把其中一个集重复可数次，补成命题 3.1 所需的一列非空可数集，并集不变，故可数；若删后仍有可数无限多个非空集，直接用命题 3.1。

## 相关页面

- 前置：本页无前置知识。
- 后续：[命题演算](propositional.md)、[谓词演算](predicate.md)、[形式算术与递归函数](formal-arithmetic.md)、[递归论：递归函数与可计算性](recursion-theory.md)、[不完备性定理](incompleteness.md)
- 本区目录：[数理逻辑](index.md)
- 相关：[图的基本概念](../graph/basics.md)（集合、映射与等价关系的直接应用）
- 附录：[术语表（中英对照）](../../appendix/glossary.md)、[学习路线图](../../appendix/roadmap.md)
