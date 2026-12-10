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
    
    **已知**：单射 $f:A\to B$ 与单射 $g:B\to A$（定理的假设）；单射、满射的定义 1.2，它保证 $g$ 在 $\mathrm{ran}(g)$ 上有反函数 $g^{-1}$，且 $g(f(c))=g(f(c'))$ 蕴含 $c=c'$。
    
    **第一步**（把 $A$ 分层）：这一步决定每个元素走哪条路去 $B$：$g$ 够不到的元素只能经 $f$ 送出，被送出的像再沿 $g$ 回来，如此往复。令 $A_0=A\setminus\mathrm{ran}(g)$、$A_{n+1}=g\bigl(f(A_n)\bigr)$、$A_*=\bigcup_{n\ge0}A_n$。这些层必须两两不交：若 $a\in A_m\cap A_n$ 且 $m<n$，取这样的 $n$ 最小；由 $n\ge1$ 得 $a\in\mathrm{ran}(g)$，故 $m\ge1$，且存在 $c\in A_{n-1}$、$c'\in A_{m-1}$ 使 $g(f(c))=g(f(c'))=a$，由单射性 $c=c'\in A_{m-1}\cap A_{n-1}$，与 $n$ 的最小性矛盾。又由分层式
    
    $$A_*\setminus A_0=\bigcup_{n\ge1}A_n=\bigcup_{n\ge0}g\bigl(f(A_n)\bigr)=g\bigl(f(A_*)\bigr),$$
    
    这条等式在第四步要用。
    
    **第二步**（拼接 $h$）：这一步把两条互不相交的路缝成一个映射。令
    
    $$h(a)=\begin{cases}f(a), & a\in A_*,\\ g^{-1}(a), & a\notin A_*.\end{cases}$$
    
    $h$ 良定义：$A_*$ 与 $A\setminus A_*$ 划分 $A$；而 $a\notin A_*$ 时 $a\notin A_0=A\setminus\mathrm{ran}(g)$，故 $a\in\mathrm{ran}(g)$，$g^{-1}(a)$ 存在。
    
    **第三步**（$h$ 单射）：这一步排除“两个不同元素被送到同一点”。在 $A_*$ 内部 $h$ 就是 $f$，在余集内部 $h$ 是 $g^{-1}$ 的限制，两者各自单射；关键在两片值域不交：若 $b=f(a)$，$a\in A_n$，同时 $b\in g^{-1}(A\setminus A_*)$，则 $g(b)=g\bigl(f(a)\bigr)\in A_{n+1}\subseteq A_*$，与 $g(b)\in A\setminus A_*$ 矛盾。故 $h$ 单射。
    
    **第四步**（$h$ 满射）：这一步说明 $B$ 中每点都有原像。任取 $b\in B$。若 $g(b)\in A_*$：由 $g(b)\in\mathrm{ran}(g)$ 得 $g(b)\notin A_0$，故 $g(b)\in A_*\setminus A_0=g\bigl(f(A_*)\bigr)$，取 $a\in A_*$ 使 $g(b)=g\bigl(f(a)\bigr)$，由 $g$ 单射得 $b=f(a)=h(a)$。若 $g(b)\notin A_*$：则 $g(b)\in A\setminus A_*$，故 $h\bigl(g(b)\bigr)=g^{-1}\bigl(g(b)\bigr)=b$。两类情形穷尽 $B$，故 $h$ 满射。
    
    **结论**：$h:A\to B$ 既单又满，从而是双射，故 $|A|=|B|$。$\square$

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
    
    **已知**：$(N,0,S)$ 是 Peano 系统，$x_0\in X$，$F:X\to X$（定理假设）；定义 2.1 的三条公理。先记两个预备事实：记 $D_m=\{0,S(0),\dots,S^m(0)\}$，则 $S(m)\notin D_m$（若 $S^i(0)=S^j(0)$ 而 $i<j$，对 $i$ 归纳：$i=0$ 与公理 1 矛盾，$i>0$ 时由 $S$ 单射化归到 $i-1$），且 $\bigcup_mD_m=N$（该并集含 $0$ 且对 $S$ 封闭，用公理 3）。
    
    **第一步**（局部定义）：这一步先只要求“在有限初始段上满足递归”。直接对 $N$ 定义 $h$ 是循环的，因为我们还不知道 $h$ 存在。称 $m$ **可定义**，若存在函数 $h_m:D_m\to X$ 满足 $h_m(0)=x_0$，且对每个 $k\in D_m$，只要 $S(k)\in D_m$ 就有 $h_m\bigl(S(k)\bigr)=F\bigl(h_m(k)\bigr)$。
    
    **第二步**（对 $m$ 归纳：每个 $m$ 可定义）：这一步是构造的主体，也给出 $h_m$ 的具体做法。$m=0$ 时取 $h_0(0)=x_0$：$D_0=\{0\}$，而 $S(0)\notin D_0$，没有递归条件要验证。设 $h_m$ 已给出，令 $h_{S(m)}$ 在 $D_m$ 上等于 $h_m$，并令 $h_{S(m)}\bigl(S(m)\bigr)=F\bigl(h_m(m)\bigr)$；由预备 $S(m)\notin D_m$，故这是 $D_{S(m)}=D_m\cup\{S(m)\}$ 上的函数。验证条件（$k=S(m)$ 时 $S(k)\notin D_{S(m)}$，没有条件要验）：若 $k\in D_m$、$S(k)\in D_{S(m)}$ 且 $S(k)\ne S(m)$，则 $S(k)\in D_m$，得 $h_{S(m)}\bigl(S(k)\bigr)=h_m\bigl(S(k)\bigr)=F\bigl(h_m(k)\bigr)=F\bigl(h_{S(m)}(k)\bigr)$；若 $S(k)=S(m)$，由 $S$ 单射 $k=m$，正是新设的那一条。故 $S(m)$ 可定义，由归纳原理每个 $m$ 可定义。
    
    **第三步**（局部解相容）：这一步保证拼接时不出现两个值。若 $h_m,h'_m$ 都满足第一步的条件，则 $h_m=h'_m$：对 $k\in D_m$ 按它到 $0$ 的步数归纳，$k=0$ 处两者都取 $x_0$，$k=S(j)$ 处两者都等于 $F\bigl(h_m(j)\bigr)=F\bigl(h'_m(j)\bigr)$。于是可令 $h=\bigcup_mh_m$：由相容性 $h$ 是函数，由 $\bigcup_mD_m=N$ 它的定义域是 $N$。
    
    **第四步**（$h$ 满足递归式）：这一步验证拼出来的 $h$ 正是所要的解。对每个 $m$，$m$ 与 $S(m)$ 都在 $D_{S(m)}$ 中，故
    
    $$h\bigl(S(m)\bigr)=h_{S(m)}\bigl(S(m)\bigr)=F\bigl(h_{S(m)}(m)\bigr)=F\bigl(h(m)\bigr),$$
    
    且 $h(0)=h_0(0)=x_0$。
    
    **第五步**（唯一性）：这一步只说明满足递归的映射由 $0$ 处的值与 $F$ 唯一决定。设 $h'$ 也满足两式，令 $M=\{n\in N:h(n)=h'(n)\}$。$0\in M$；若 $n\in M$，则 $h\bigl(S(n)\bigr)=F\bigl(h(n)\bigr)=F\bigl(h'(n)\bigr)=h'\bigl(S(n)\bigr)$，故 $S(n)\in M$。由归纳原理 $M=N$，即 $h'=h$。
    
    **结论**：存在唯一的 $h:N\to X$ 满足 $h(0)=x_0$ 与 $h\bigl(S(n)\bigr)=F\bigl(h(n)\bigr)$。$\square$

两个 Peano 系统之间唯一的保结构双射称为**同构**（isomorphism）；下面的定理 2.2 说明这种双射一定存在，并且唯一。

!!! abstract "定理 2.2（Peano 系统在同构意义下唯一）"
    设 $(N,0,S)$ 与 $(N',0',S')$ 都是 Peano 系统，则存在唯一的双射 $h:N\to N'$ 使 $h(0)=0'$ 且 $h(S(n))=S'(h(n))$ 对一切 $n\in N$ 成立，即任意两个 Peano 系统同构。

??? note "证明（Peano 系统在同构意义下唯一）"
    **要证**：存在唯一的双射 $h:N\to N'$ 使 $h(0)=0'$ 且 $h\bigl(S(n)\bigr)=S'\bigl(h(n)\bigr)$ 对一切 $n\in N$ 成立。
    
    **已知**：$(N,0,S)$ 与 $(N',0',S')$ 都是 Peano 系统（定理假设）；定义 2.1 的三条公理对两者都成立；定理 2.1。还用到一条由公理导出的事实：**每个非零元都是后继**，即 $m\ne0$ 时 $m=S(k)$ 对某个 $k$ 成立——集合 $\{0\}\cup\mathrm{ran}(S)$ 含 $0$ 且对 $S$ 封闭，由公理 3 就是全体 $N$。
    
    **第一步**（存在性）：这一步只是把定理 2.1 用在 $(N',0',S')$ 上。在定理 2.1 中取 $X=N'$、$x_0=0'$、$F=S'$，得唯一的 $h:N\to N'$ 满足 $h(0)=0'$ 且 $h\bigl(S(n)\bigr)=S'\bigl(h(n)\bigr)$。
    
    **第二步**（$h$ 单射）：这一步要证 $h$ 不合并元素，对“像相同则原像相同”作归纳。令 $M=\{n\in N:\forall m\in N\,(h(n)=h(m)\to n=m)\}$。先证 $0\in M$：若 $h(m)=h(0)=0'$ 而 $m\ne0$，由预备写 $m=S(k)$，则 $h(m)=S'\bigl(h(k)\bigr)$，与公理 1（$0'\notin\mathrm{ran}(S')$）矛盾。再设 $n\in M$ 且 $h\bigl(S(n)\bigr)=h(m)$：若 $m=0$ 则 $S'\bigl(h(n)\bigr)=h\bigl(S(n)\bigr)=0'$ 同样与公理 1 矛盾，故 $m\ne0$，写 $m=S(k)$，得 $S'\bigl(h(n)\bigr)=S'\bigl(h(k)\bigr)$，由 $S'$ 单射得 $h(n)=h(k)$，由 $n\in M$ 得 $n=k$，于是 $S(n)=S(k)=m$。故 $S(n)\in M$，由归纳原理 $M=N$，$h$ 单射。
    
    **第三步**（$h$ 满射）：这一步用归纳原理把像集补齐。$0'=h(0)\in h(N)$；若 $n'\in h(N)$，写 $n'=h(n)$，则 $S'(n')=S'\bigl(h(n)\bigr)=h\bigl(S(n)\bigr)\in h(N)$。于是 $h(N)$ 含 $0'$ 且对 $S'$ 封闭，由 $N'$ 上的归纳原理（公理 3）$h(N)=N'$。
    
    **第四步**（唯一性）：这一步补齐“同构”的资格。若有双射 $h'$ 也满足两式，则 $h'$ 满足定理 2.1 中 $h$ 的定义条件，由那里的唯一性 $h'=h$。
    
    **结论**：$h:N\to N'$ 是唯一的同时保持 $0$ 与后继的双射，即任意两个 Peano 系统同构。$\square$

由递归定义定理，加法与乘法在 $\mathbb{N}$ 上唯一存在：加法由 $a+0=a$、$a+S(b)=S(a+b)$ 定义，乘法由 $a\cdot 0=0$、$a\cdot S(b)=a\cdot b+a$ 定义。归纳原理则用来证明它们满足结合律、交换律与分配律（见例 5.1）。这两件事合起来说明：**递归定义给出运算，归纳原理给出运算的性质**。

由归纳原理还能导出**强归纳法**（strong induction），即下面的定理；它在处理“证明长度”“公式复杂度”这类逐层下降的论证时比普通归纳更方便。

!!! abstract "定理 2.3（强归纳法）"
    设 $P$ 是 Peano 系统 $(N,0,S)$ 上的性质，$m<n$ 表示 $m\neq n$ 且存在 $k\in N$ 使 $m+k=n$。若对每个 $n\in N$，从“一切 $m<n$ 都满足 $P(m)$”能推出 $P(n)$，则一切 $n\in N$ 都满足 $P(n)$。

??? note "证明（强归纳法）"
    **要证**：$\forall n\,P(n)$，即从“$\forall m\,(m<n\Rightarrow P(m))\Rightarrow P(n)$”推出全体自然数都满足 $P$。
    
    **已知**：定理陈述中的假设；定义 2.1 的归纳原理；序关系的定义 $m<n\iff m\ne n\wedge\exists k\,(m+k=n)$。以下用 $m\le n$ 简记“$m<n$ 或 $m=n$”，用 $Q(n)$ 记“所有 $m<n$ 都满足 $P(m)$”。还要备用一条小事实：**$x+i\ne x$ 对一切 $i\ne0$**——对 $x$ 归纳可得：$x=0$ 时 $0+i=i\ne0$；$x=S(x')$ 时 $S(x')+i=S(x'+i)$，若它等于 $S(x')$，由 $S$ 单射得 $x'+i=x'$，与归纳假设矛盾。
    
    **第一步**（把结论改写成累积性质）：这一步的目的是把“逐个证 $P$”换成“逐个证 $Q$”，因为归纳原理只认从 $0$ 出发的链。由假设，$Q(n)$ 成立时 $P(n)$ 成立——$Q(n)$ 正是该假设的前提。
    
    **第二步**（两条序事实）：下一步要把 $Q(S(n))$ 翻译成“$Q(n)$ 且 $P(n)$”。(i) 若 $m<S(n)$ 则 $m\le n$：设 $m+k=S(n)$ 且 $k\ne0$，写 $k=S(j)$，则 $S(m+j)=m+S(j)=m+k=S(n)$，由 $S$ 单射得 $m+j=n$；若 $j=0$ 则 $m=n$，若 $j\ne0$ 则 $m\ne n$（否则 $n+j=n$，与上述小事实矛盾），此时 $m<n$。(ii) $n<S(n)$：$n+S(0)=S(n)$，且 $n\ne S(n)$（见本页习题 2 的答案）。
    
    **第三步**（对 $n$ 归纳）：这一步完成主体。$n=0$ 时不存在 $m<0$（设 $m+k=0$：$k=0$ 时 $m=0$，与 $m\ne0$ 矛盾；$k\ne0$ 时写 $k=S(j)$，得 $m+k=S(m+j)\ne0$，也矛盾），故 $Q(0)$ 是空条件，成立。设 $Q(n)$ 成立，则 $P(n)$ 成立，于是“所有 $m<n$ 满足 $P$”与 $P(n)$ 合起来正是“所有 $m<S(n)$ 满足 $P$”（用第二步 (i)），即 $Q(S(n))$ 成立。由归纳原理 $\forall n\,Q(n)$。
    
    **结论**：因 $n<S(n)$（第二步 (ii)），由 $Q(S(n))$ 得 $P(n)$；故一切 $n\in N$ 都满足 $P(n)$。$\square$

## 3. 可数集与不可数集

无穷集合也分大小，而“大小”唯一可操作的标准就是等势；把集合的元素排成一列的能力，则是整个可计算性理论的起点。

!!! abstract "定义 3.1（有限、可数与不可数）"
    集合 $A$ 称为**有限的**（finite），若 $A$ 与某个 $\{0,1,\dots,n-1\}$ 等势；否则称为**无限的**（infinite）。
    
    $A$ 称为**可数的**（countable），若 $A$ 有限，或者存在双射 $\mathbb{N}\to A$——后者等价于能把 $A$ 的元素不重不漏地排成一个无穷序列 $a_0,a_1,a_2,\dots$。不是可数集的集合称为**不可数的**（uncountable）。

“可数”之所以重要，是因为它与“能被算法枚举”是同一件事：若 $A$ 可数，就有一个程序逐个输出 $A$ 的元素，且每个元素最终都会出现。第 3、4 章会把“公式集可数”“可证公式集可数”“递归可枚举”这些概念都归到这条线索上。

可数集有两条基本封闭性：可数集的子集可数；可数个可数集之并可数（把第 $i$ 个集合的第 $j$ 个元素对应到有序对 $(i,j)$，再用例 5.2 的配对函数即可）。由此立即得到 $\mathbb{N}\times\mathbb{N}$、$\mathbb{Z}$、$\mathbb{Q}$ 都可数。

!!! abstract "命题 3.1（可数个可数集之并可数）"
    设 $A_0,A_1,A_2,\dots$ 是一列**非空**可数集，即每个 $A_i$ 都可排成 $a_{i,0},a_{i,1},\dots$（有限时允许重复），则并集 $A=\bigcup_{i\in\mathbb{N}}A_i$ 可数。
    
    空集的情形可先从族中删去（$arnothing$ 不影响并集），故上述「非空」限制不失一般性。

??? note "证明（可数个可数集之并可数）"
    **要证**：$A=\bigcup_{i\in\mathbb{N}}A_i$ 可数，即 $A$ 有限或存在双射 $\mathbb{N}\to A$。
    
    **已知**：每个 $A_i$ 可数，且如命题所述可排成 $a_{i,0},a_{i,1},\dots$（有限时允许重复）；定义 3.1；例 5.2 的配对函数 $\pi(m,n)=2^m(2n+1)-1$ 给出双射 $\mathbb{N}\times\mathbb{N}\to\mathbb{N}$；定理 2.3（强归纳法，用来取最小反例）。
    
    **第一步**（化归）：这一步去掉退化情形，免得递归中途断掉。空集从族中删去不影响并，故设每个 $A_i$ 非空；若 $A$ 有限，按定义 3.1 它已经可数，故以下设 $A$ 无限。
    
    **第二步**（先造满射）：这一步只求覆盖 $A$，重复暂不管。令 $\sigma:\mathbb{N}\to\mathbb{N}\times\mathbb{N}$ 为 $\pi$ 的逆，记 $\sigma(n)=(i_n,j_n)$，定义 $g(n)=a_{i_n,j_n}\in A$。$g$ 是满射：任取 $a\in A$，则 $a\in A_i$，即 $a=a_{i,j}$ 对某个 $i,j$ 成立；由 $\pi$ 满射存在 $n$ 使 $\pi(i,j)=n$，即 $\sigma(n)=(i,j)$，于是 $g(n)=a$。
    
    **第三步**（去重）：这一步把满射修成单射而保持满射。递归地令 $h(0)=g(0)$；设 $h(0),\dots,h(n)$ 已取定，令 $h(n+1)=g(k)$，其中 $k$ 是使 $g(k)\notin\{h(0),\dots,h(n)\}$ 的最小下标。这样的 $k$ 存在：否则 $A=\mathrm{ran}(g)$ 至多 $n+1$ 个元素，与 $A$ 无限矛盾；$\mathbb{N}$ 的良序性给出最小者。故 $h$ 对一切 $n$ 有定义。
    
    **第四步**（$h$ 是双射）：单射由构造直接得来：新取的值 $g(k)$ 不在已取的值中。满射还需论证：若某 $a=g(k)$ 不在 $\mathrm{ran}(h)$ 中，取这样的最小 $k$（用定理 2.3）。因 $h(0)=g(0)$，有 $k\ge1$；由 $k$ 的最小性，$g(0),\dots,g(k-1)\in\mathrm{ran}(h)$，取 $N$ 使它们都在 $\{h(0),\dots,h(N)\}$ 中。第 $N+1$ 步选出的下标 $m$ 满足 $g(m)\notin\{h(0),\dots,h(N)\}$，故 $m\le k$；若 $m<k$，由 $k$ 的最小性 $g(m)\in\mathrm{ran}(h)$，与 $g(m)\notin\{h(0),\dots,h(N)\}\subseteq\mathrm{ran}(h)$ 矛盾；故 $m=k$，即 $a=g(k)=h(N+1)\in\mathrm{ran}(h)$，仍矛盾。因此 $\mathrm{ran}(h)=A$。
    
    **结论**：$h:\mathbb{N}\to A$ 是双射（或 $A$ 有限），故 $A$ 可数。$\square$

!!! abstract "定理 3.1（Cantor 定理）"
    对任意集合 $A$，不存在从 $A$ 到其幂集 $\mathcal{P}(A)$ 的满射。特别地，$|A|<|\mathcal{P}(A)|$。

??? note "证明"
    **要证**：对任意 $g:A\to\mathcal{P}(A)$ 都存在 $D\subseteq A$ 使 $D\notin\mathrm{ran}(g)$，故 $g$ 不是满射。
    
    **已知**：定义 1.1 的幂集、定义 1.2 的满射。记号约定（本页前面没有引入）：写 $|A|\le|B|$ 表示存在单射 $A\to B$，写 $|A|<|B|$ 表示 $|A|\le|B|$ 且 $A,B$ 不等势。
    
    **第一步**（造对角集）：这一步用 $g$ 自己造出一个“处处与它相反”的子集，这是把“不存在满射”变成具体反例的常用手法。设 $g:A\to\mathcal{P}(A)$ 是任意映射，令
    
    $$D=\{a\in A: a\notin g(a)\}\subseteq A,$$
    
    则 $D\subseteq A$ 给出 $D\in\mathcal{P}(A)$，即 $D$ 是 $\mathcal{P}(A)$ 的元素。
    
    **第二步**（反证）：这一步说明 $D$ 不可能是任何 $g(a_0)$。假设 $D=g(a_0)$ 对某个 $a_0\in A$ 成立。若 $a_0\in D$，由 $D$ 的定义得 $a_0\notin g(a_0)=D$，矛盾；若 $a_0\notin D=g(a_0)$，则 $a_0$ 满足 $D$ 的定义中的条件，得 $a_0\in D$，同样矛盾。$a_0\in D$ 与否穷尽一切可能，故 $D\notin\mathrm{ran}(g)$，$g$ 不是满射。
    
    **第三步**（换算成严格小于）：这一步把“不存在满射”翻译成 $|A|<|\mathcal{P}(A)|$。$a\mapsto\{a\}$ 是 $A\to\mathcal{P}(A)$ 的单射（$\{a\}=\{a'\}$ 蕴含 $a=a'$），故按上述约定 $|A|\le|\mathcal{P}(A)|$；而第二步说明不存在满射，特别地不存在双射，故 $A$ 与 $\mathcal{P}(A)$ 不等势。
    
    **结论**：不存在 $A$ 到 $\mathcal{P}(A)$ 的满射，且 $|A|<|\mathcal{P}(A)|$。$\square$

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
    
    **已知**：每个 $A_i$ 非空，且 $\preceq_i$ 是 $A_i$ 上的良序（定理假设）；定义 4.1 的良序（自反、反对称、传递，且每个非空子集有最小元）。
    
    **第一步**（写下候选）：这一步给出选择函数的具体形式，把“存在一个函数”变成“检查一个显式定义的函数”。定义 $f:I\to\bigcup_{i\in I}A_i$ 为
    
    $$f(i)=\min_{\preceq_i}A_i .$$
    
    **第二步**（右端存在且唯一）：这一步说明第一步的写法确实定义一个函数。存在性：$A_i$ 是 $A_i$ 的非空子集，良序保证它有 $\preceq_i$-最小元。唯一性：若 $x,y$ 都是 $A_i$ 的最小元，则 $x\preceq_i y$ 与 $y\preceq_i x$ 同时成立，由反对称性 $x=y$。
    
    **第三步**（取值落在 $A_i$ 中）：最小元当然属于 $A_i$，故 $f(i)\in A_i$ 对一切 $i\in I$ 成立，$f$ 就是所需的选择函数。这里把各 $A_i$ 上的良序当作已知数据；若只以定义 4.1 的良序定理为前提，可先对 $\bigcup_{i\in I}A_i$ 取一个良序再限制到每个 $A_i$（良序的限制仍是良序），然后同样取最小元。
    
    **结论**：$f(i)=\min_{\preceq_i}A_i$ 是 $I$ 上的选择函数，故在“每个 $A_i$ 都有良序”的前提下选择公理成立。$\square$

!!! abstract "定理 4.2（选择公理推出良序定理）"
    设 $A$ 是任意集合，则存在 $A$ 上的良序 $\preceq$，即 $A$ 的每个非空子集都有 $\preceq$-最小元。特别地，每个集合都可以被良序化。

??? note "证明（选择公理推出良序定理）"
    **要证**：存在 $A$ 上的良序 $\preceq$，使 $A$ 的每个非空子集都有 $\preceq$-最小元。
    
    **已知**：选择公理（定义 4.1）；关于序数的两条事实——全体序数按 $\in$ 良序，且全体序数不构成集合（Hartogs 定理：对任意集合 $A$ 存在不能单射进 $A$ 的序数）；超限递归定理（在良序集上按前驱递归地定义函数，形式与定理 2.1 相同，此处直接使用）。这里“序数”指按 $\in$ 良序的传递集合，可以理解为“可以一直数下去的长度”。
    
    **第一步**（取选择函数）：这一步把“从非空集合里挑一个元素”变成函数，因为超限递归每一步都要挑。由 AC 取 $c:\mathcal{P}(A)\setminus\{\varnothing\}\to A$，满足 $c(B)\in B$。
    
    **第二步**（沿序数递归）：这一步逐个挑出 $A$ 中尚未选过的元素。只要右端非空就继续，令
    
    $$a_\xi=c\bigl(A\setminus\{a_\eta:\eta<\xi\}\bigr).$$
    
    由构造，$a_\xi$ 不在 $\{a_\eta:\eta<\xi\}$ 中，故 $\xi\mapsto a_\xi$ 是单射。
    
    **第三步**（过程必然停止）：这一步把“一直挑下去”排除掉，是整个论证的关键。若对所有序数都继续，则 $\{a_\xi\}$ 是 $A$ 的与全体序数等势的子集；而全体序数不构成集合，与 $A$ 是集合矛盾（Hartogs 的说法是：存在不能单射进 $A$ 的序数 $\alpha$，挑到 $\alpha$ 时右端必空）。故存在最小的序数 $\alpha$ 使 $A\setminus\{a_\eta:\eta<\alpha\}=\varnothing$，即 $\{a_\xi:\xi<\alpha\}=A$。
    
    **第四步**（把序搬回 $A$）：这一步用双射 $\xi\mapsto a_\xi$ 把序数上的顺序搬到 $A$ 上。令 $a_\xi\preceq a_\eta\iff\xi\le\eta$：由该双射，$\preceq$ 良定义，自反、反对称、传递性由 $\le$ 直接继承。任取非空 $B\subseteq A$，序数集 $S_B=\{\xi<\alpha:a_\xi\in B\}$ 非空，取 $\xi_0=\min S_B$：则 $a_{\xi_0}\in B$，且对任意 $a_\eta\in B$ 有 $\xi_0\le\eta$，即 $a_{\xi_0}\preceq a_\eta$。故 $a_{\xi_0}$ 是 $B$ 的最小元，$\preceq$ 是 $A$ 上的良序。
    
    **结论**：每个集合都能被良序化，即选择公理推出良序定理。$\square$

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
