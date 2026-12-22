# 模与代数结构

向量空间的标量取自域，于是每个非零向量都能除以系数，线性无关、基与维数的理论都非常整齐。把域换成一般的交换环就得到**模**（module）：除法不再可行，许多熟悉的结论随之失效或需要附加条件。本页讨论模与子模、商模与同构定理、自由模与秩、正合列与分裂，最后给出主理想整环上有限生成模的结构定理，它是线性算子 Jordan 型与有理标准形的代数根源。

!!! tip "前置与后续"
    前置：[向量空间与基](axler-vector-spaces.md)中的基与维数、[线性映射与矩阵](axler-linear-maps.md)中的同态与矩阵。后续：主理想整环上的模分解在算子理论中的应用见[λ-矩阵、最小多项式与 Jordan 标准形](jordan-lambda-matrix.md)；集合与等价关系的语言见[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)。

## 1. 模与子模

把标量从域换成环，第一个变化是「除法」消失：在 $\mathbb{Z}/6\mathbb{Z}$ 中 $2\cdot\bar3=\bar0$，但不能由此推出 $\bar3=\bar0$。因此模的线性无关、基与自由等概念都要重新定义。

!!! abstract "定义 1.1（模）"
    设 $R$ 是含幺交换环。一个 **$R$-模**（$R$-module）是阿贝尔群 $(M,+)$，连同标量乘法 $R\times M\to M$、$(r,m)\mapsto rm$，满足对一切 $r,s\in R$ 与 $m,n\in M$：

    $$r(m+n)=rm+rn,\qquad (r+s)m=rm+sm,\qquad (rs)m=r(sm),\qquad 1m=m.$$

    当 $R$ 是域时，$R$-模就是 $R$ 上的向量空间；当 $R=\mathbb{Z}$ 时，$\mathbb{Z}$-模就是阿贝尔群。

模公理与向量空间公理逐条相同，差别只在标量集合未必是域。例如 $\mathbb{Z}/6\mathbb{Z}$ 是 $\mathbb{Z}$-模，作用为 $k\cdot\bar x=\overline{kx}$，且 $6\cdot\bar x=\bar0$ 对一切 $\bar x$ 成立；这正是绕开「除以 $6$」的例子。更一般地，每个 $n$ 元组空间 $R^n$ 与每个矩阵空间 $M_{m\times n}(R)$ 都是 $R$-模。

!!! abstract "定义 1.2（子模）"
    设 $M$ 是 $R$-模，$N\subseteq M$ 非空。若 $N$ 对加法与标量乘法封闭，即 $x,y\in N$、$r\in R$ 蕴涵 $x+y\in N$ 与 $rx\in N$，则称 $N$ 是 $M$ 的**子模**（submodule），记作 $N\le M$。

环 $R$ 作为自身的 $R$-模，其子模恰好是 $R$ 的理想：子模对 $R$ 中元素的乘法封闭，正是理想的定义。因此 $\mathbb{Z}$ 的子模都是 $n\mathbb{Z}$，$\mathbb{Z}/6\mathbb{Z}$ 的子模则对应它的理想 $(0)$、$(2)$、$(3)$、$(1)$。这是「模是环上的线性代数」最直接的证据。

!!! abstract "定理 1.1（子模判据）"
    设 $M$ 是 $R$-模，$N\subseteq M$ 非空。则 $N\le M$ 当且仅当对一切 $r,s\in R$ 与 $x,y\in N$，有 $rx+sy\in N$。

??? note "证明"
    **要证**：非空子集 $N$ 对任意 $R$-线性组合封闭，当且仅当 $N$ 是 $M$ 的子模。

    **已知**：$M$ 是 $R$-模，$N\subseteq M$ 非空。

    **第一步（必要性）**：若 $N\le M$，则由加法与标量乘法封闭，$rx\in N$、$sy\in N$，故 $rx+sy\in N$。

    **第二步（充分性）**：取 $r=s=1$，得 $x+y\in N$；取 $r=-1,s=0$，得 $-x\in N$；取 $r=0$，得 $0\in N$。于是 $N$ 是含零元的加法子群，且对乘法封闭。结合律、交换律与分配律在 $M$ 中成立，限制到 $N$ 仍成立，故 $N$ 是子模。

    **结论**：$N\le M$ 与「对 $R$-线性组合封闭」等价。$\square$

## 2. 商模与同构定理

向量空间的商空间构造逐字搬到模上：把相差一个子模的元素粘在一起，再把运算下降到商集。

!!! abstract "定义 2.1（商模）"
    设 $N\le M$。在 $M$ 上定义 $x\sim y\iff x-y\in N$。等价类记作 $x+N$，全体记作 $M/N$，并在其上定义

    $$(x+N)+(y+N)=(x+y)+N,\qquad r(x+N)=rx+N.$$

    则 $M/N$ 构成 $R$-模，称为 $M$ 对 $N$ 的**商模**（quotient module），零元是 $N$。

这两个运算与代表元的选取无关：若 $x'-x,\ y'-y\in N$，则 $(x'+y')-(x+y)\in N$ 且 $rx'-rx=r(x'-x)\in N$。于是商模良定义。与向量空间不同，$M/N$ 不必同构于 $M$ 的某个子模：$\mathbb{Z}/2\mathbb{Z}$ 是 $\mathbb{Z}$ 的商模，却不是 $\mathbb{Z}$ 的子模，因为 $\mathbb{Z}$ 的非零子模都没有 $2$ 阶元。

设 $M,M'$ 是 $R$-模。映射 $\varphi:M\to M'$ 若满足 $\varphi(rx+y)=r\varphi(x)+\varphi(y)$，称为 **$R$-模同态**（$R$-module homomorphism）；双射的同态称为**同构**。同态的**核** $\ker\varphi=\{x\in M:\varphi(x)=0\}$ 与**像** $\operatorname{im}\varphi=\{\varphi(x):x\in M\}$ 分别是 $M$ 与 $M'$ 的子模。

!!! abstract "定理 2.1（第一同构定理）"
    设 $\varphi:M\to M'$ 是 $R$-模同态。则 $\ker\varphi\le M$、$\operatorname{im}\varphi\le M'$，且

    $$M/\ker\varphi\cong\operatorname{im}\varphi.$$

??? note "证明"
    **要证**：映射 $\Phi:M/\ker\varphi\to\operatorname{im}\varphi$，$\Phi(x+\ker\varphi)=\varphi(x)$ 是良定义的 $R$-模同构。

    **已知**：$\varphi:M\to M'$ 是 $R$-模同态。

    先证核与像都是子模：由 $\varphi$ 线性，$\ker\varphi$ 与 $\operatorname{im}\varphi$ 都对 $R$-线性组合封闭，故由定理 1.1 分别是子模。

    良定义：若 $x-y\in\ker\varphi$，则 $\varphi(x)=\varphi(y)$，故 $\Phi$ 的值与代表元无关。同态性由 $\varphi$ 的线性直接得到。

    单射：若 $\Phi(x+\ker\varphi)=0$，则 $x\in\ker\varphi$，故 $x+\ker\varphi=\ker\varphi$ 是商模的零元。

    满射：$\operatorname{im}\varphi$ 的定义就是 $\{\varphi(x):x\in M\}$，每个元素都有原像。

    **结论**：$\Phi$ 是 $R$-模同构，故 $M/\ker\varphi\cong\operatorname{im}\varphi$。$\square$

## 3. 自由模与基

!!! abstract "定义 3.1（线性无关、基与自由模）"
    设 $M$ 是 $R$-模，$B\subseteq M$。若对互不相同的 $b_1,\dots,b_k\in B$，$\sum_{i=1}^k r_i b_i=0$ 蕴涵所有 $r_i=0$，则称 $B$ **线性无关**（linearly independent）。若每个 $m\in M$ 都能写成 $B$ 中有限个元素的 $R$-线性组合，则称 $B$ **生成** $M$。既线性无关又生成的子集称为**基**（basis）；有基的模称为**自由模**（free module）。

在向量空间中，线性相关等价于某个向量是其余向量的线性组合；在模中这一等价失效，因为从 $\sum r_i b_i=0$ 解出 $b_k$ 需要除以 $r_k$。例如在 $\mathbb{Z}$-模 $\mathbb{Z}/6\mathbb{Z}$ 中，$2\cdot\bar3=\bar0$，但 $\bar3$ 不是 $\bar0$ 的整数倍。

$\mathbb{Z}^n$ 是自由 $\mathbb{Z}$-模，标准基为 $e_1,\dots,e_n$；$\mathbb{Z}[x]$ 是自由 $\mathbb{Z}$-模，基为 $1,x,x^2,\dots$。但自由模的子模不必自由：理想 $(2,x)\subseteq\mathbb{Z}[x]$ 作为子模不是自由的。其中任意两个非零元素 $a,b$ 满足 $b\cdot a-a\cdot b=0$，故秩不能大于 $1$；而秩为 $1$ 的自由模是主理想，$(2,x)$ 却不是主理想。

!!! abstract "定理 3.1（基上的延拓）"
    设 $M$ 是自由 $R$-模，$B$ 是 $M$ 的一组基，$N$ 是任意 $R$-模。则每个映射 $f:B\to N$ 都唯一地延拓为 $R$-模同态 $F:M\to N$。

??? note "证明"
    **要证**：存在唯一的 $R$-模同态 $F:M\to N$ 使 $F(b)=f(b)$ 对一切 $b\in B$ 成立。

    **已知**：$M$ 是自由 $R$-模，$B$ 是 $M$ 的基，$N$ 是 $R$-模，$f:B\to N$。

    存在性：每个 $m\in M$ 有唯一的有限表示 $m=\sum_{i=1}^k r_i b_i$（$b_i\in B$ 互异），定义 $F(m)=\sum_{i=1}^k r_i f(b_i)$。表示唯一保证 $F$ 良定义，逐项相加保证 $F$ 是 $R$-线性的。

    唯一性：若 $G:M\to N$ 也满足 $G|_B=f$，则对 $m=\sum r_i b_i$ 有 $G(m)=\sum r_i G(b_i)=\sum r_i f(b_i)=F(m)$。

    **结论**：$F$ 存在且唯一。$\square$

自由模的「维数」称为秩。它对交换环仍然良定义，这是交换性假设的一个实质用途。

!!! abstract "定理 3.2（自由模的秩）"
    设 $R$ 是含幺交换环，$M$ 是自由 $R$-模。则 $M$ 的任意两组基等势；这个公共基数称为 $M$ 的**秩**（rank），记作 $\operatorname{rk}M$。

??? note "证明"
    **要证**：若 $B,B'$ 都是 $M$ 的基，则 $|B|=|B'|$；更强地，$|B|=\dim_{R/\mathfrak m}(M/\mathfrak mM)$，其中 $\mathfrak m$ 是 $R$ 的极大理想。

    **已知**：$R$ 是含幺交换环，$M$ 是自由 $R$-模，$B,B'$ 是两组基。

    取极大理想 $\mathfrak m\triangleleft R$（由 Zorn 引理存在），记 $\mathfrak mM=\{\sum r_i x_i:r_i\in\mathfrak m,\ x_i\in M\}$，则 $k=R/\mathfrak m$ 是域，$M/\mathfrak mM$ 以 $(r+\mathfrak m)(x+\mathfrak mM)=rx+\mathfrak mM$ 成为 $k$-向量空间。若 $B$ 是 $M$ 的基，则 $\{b+\mathfrak mM:b\in B\}$ 是 $M/\mathfrak mM$ 的基：生成显然；若 $\sum(r_i+\mathfrak m)(b_i+\mathfrak mM)=0$，则 $\sum r_i b_i\in\mathfrak mM$，写成 $\sum m_j x_j$ 并把每个 $x_j$ 用 $B$ 展开，得 $\sum r_i b_i=\sum_i\left(\sum_j m_j s_{ji}\right)b_i$，故 $r_i=\sum_j m_j s_{ji}\in\mathfrak m$，所有系数为零。

    于是 $|B|=\dim_k(M/\mathfrak mM)$，右边只依赖 $M$，故 $|B|=|B'|$。

    **结论**：自由模的秩良定义。$\square$

## 4. 正合列与分裂

正合列把「核等于像」压缩成一行，适合比较不同模之间的同态。

!!! abstract "定义 4.1（正合列）"
    设 $\cdots\to M_{i-1}\xrightarrow{f_i}M_i\xrightarrow{f_{i+1}}M_{i+1}\to\cdots$ 是 $R$-模同态序列。若 $\operatorname{im}f_i=\ker f_{i+1}$，则称序列在 $M_i$ 处**正合**（exact）。形如

    $$0\to A\xrightarrow{f}B\xrightarrow{g}C\to0$$

    的正合列称为**短正合列**（short exact sequence）。

短正合列等价于三条信息：$f$ 单射（在 $A$ 处正合）、$g$ 满射（在 $C$ 处正合）、$\operatorname{im}f=\ker g$（在 $B$ 处正合）。于是 $C\cong B/f(A)$，这正是第一同构定理的内容。

!!! abstract "定理 4.1（分裂蕴涵直和）"
    对短正合列 $0\to A\xrightarrow{f}B\xrightarrow{g}C\to0$，若存在同态 $s:C\to B$ 使 $g\circ s=\operatorname{id}_C$，则 $B=f(A)\oplus s(C)\cong A\oplus C$。

??? note "证明"
    **要证**：$B=f(A)\oplus s(C)$，且 $f(A)\cong A$、$s(C)\cong C$。

    **已知**：$0\to A\xrightarrow{f}B\xrightarrow{g}C\to0$ 正合，$s:C\to B$ 满足 $g\circ s=\operatorname{id}_C$。

    先证交集为零：若 $f(a)=s(c)$，两边作用 $g$，得 $0=g(f(a))=g(s(c))=c$，故 $s(c)=0$，再由 $f$ 单射得 $a=0$。

    再证张成：对任意 $b\in B$，令 $c=g(b)$，则 $g(b-s(c))=c-c=0$，故 $b-s(c)\in\ker g=\operatorname{im}f=f(A)$，可写成 $b=f(a)+s(c)$。

    最后，$f$ 单射给出 $f(A)\cong A$；$s$ 有左逆 $g$ 故单射，给出 $s(C)\cong C$。

    **结论**：$B=f(A)\oplus s(C)\cong A\oplus C$。$\square$

反过来，若 $f(A)$ 是 $B$ 的直和项，取投影 $B\to f(A)$ 并用 $g$ 在补子模上的同构取右逆，就得到 $s$；故「分裂」与「子模有补」等价。在向量空间范畴中每个子空间都有补，所以每个短正合列都分裂；在一般模范畴中并非如此。这些结论也可以用同构定理而非正合列来表述，把核、像与商模排成序列只是同一组事实的范畴化写法。

## 5. 主理想整环上的模

整环上的挠现象是模区别于向量空间的核心。主理想整环（PID）上的有限生成模虽然不一定自由，却可以被完全分类。

!!! abstract "定义 5.1（零化子与阶）"
    设 $M$ 是 $R$-模。对 $m\in M$，称 $\operatorname{ann}(m)=\{r\in R:rm=0\}$ 为 $m$ 的**零化子**（annihilator）；它是 $R$ 的理想。若 $R$ 是主理想整环且 $\operatorname{ann}(m)=(a)$，称 $a$ 为 $m$ 的一个**阶**（order），记作 $\operatorname{ord}(m)$（差一个单位）。若存在非零 $r\in R$ 使 $rm=0$，称 $m$ 为**挠元**（torsion element）；无挠元的模称**无挠**（torsion-free），全由挠元组成的模称**挠模**。

由 $m$ 生成的子模 $\langle m\rangle=Rm=\{rm:r\in R\}$ 称为**循环子模**（cyclic submodule）；若 $M=\langle m\rangle$，称 $M$ 为**循环模**（cyclic module）。

!!! abstract "定理 5.1（循环模的结构）"
    设 $R$ 是主理想整环，$M=\langle m\rangle$ 是循环 $R$-模，$\operatorname{ann}(m)=(a)$。则 $M\cong R/(a)$，且 $M$ 的每个子模仍是循环的。

??? note "证明"
    **要证**：$\varphi:R\to M$、$\varphi(r)=rm$ 诱导同构 $R/(a)\cong M$；且 $M$ 的子模都形如 $\langle bm\rangle$。

    **已知**：$R$ 是主理想整环，$M=\langle m\rangle$ 循环，$\operatorname{ann}(m)=(a)$。

    第一部分的核为 $\{r:rm=0\}=\operatorname{ann}(m)=(a)$。$\varphi$ 显然满射，故由第一同构定理得 $R/(a)\cong M$。

    第二部分：设 $N\le M$。$\varphi^{-1}(N)$ 是含 $\ker\varphi=(a)$ 的理想，PID 中它形如 $(b)$；于是 $N=\varphi((b))=(b)m=\langle bm\rangle$，仍是循环模。

    **结论**：$M\cong R/(a)$，且循环模的子模仍循环。$\square$

PID 上还有一条基本事实：自由模的子模仍自由，且其秩不超过原模的秩；这是一般环上不具备的强性质。

!!! abstract "定理 5.2（有限生成无挠模自由）"
    设 $R$ 是主理想整环，$M$ 是有限生成 $R$-模。若 $M$ 无挠，则 $M$ 自由。

??? note "证明"
    **要证**：有限生成无挠模 $M$ 有一组基，从而自由。

    **已知**：$R$ 是主理想整环，$M$ 有限生成且无挠，$x_1,\dots,x_n$ 是生成元。

    若 $M=0$ 则显然自由；以下设 $M\ne0$。取生成元 $x_1,\dots,x_n$，并从中选出极大线性无关子集 $S=\{x_1,\dots,x_k\}$。无挠性保证 $k\ge1$。令 $F=\langle S\rangle$，则 $F$ 是自由模。

    对每个 $j>k$，集合 $S\cup\{x_j\}$ 线性相关，故存在 $a_j\ne0$ 与 $r_{ij}\in R$ 使 $a_jx_j+\sum_{i=1}^k r_{ij}x_i=0$。取 $a=a_{k+1}\cdots a_n\ne0$，则 $aM\subseteq F$：每个生成元的 $a$ 倍都在 $F$ 中。

    乘法 $m\mapsto am$ 是单射（无挠：$am=0$ 且 $a\ne0$ 蕴涵 $m=0$），故 $M\cong aM$。而 $aM$ 是自由模 $F$ 的子模，由上述事实自由。

    **结论**：$M$ 自由。$\square$

!!! abstract "定理 5.3（PID 上有限生成模的结构定理）"
    设 $R$ 是主理想整环，$M$ 是有限生成 $R$-模。则存在唯一的整数 $r\ge0$ 与非单位元 $d_1\mid d_2\mid\cdots\mid d_s$（在相伴意义下唯一），使

    $$M\cong R^r\oplus R/(d_1)\oplus\cdots\oplus R/(d_s).$$

    这里 $R^r$ 是自由部分，$d_i$ 称为 $M$ 的**不变因子**（invariant factors）；等价地，$M$ 可分解为若干 $R/(p^{e})$ 的直和，$p^{e}$ 称为初等因子。

??? note "证明"
    **要证**：$M\cong R^r\oplus R/(d_1)\oplus\cdots\oplus R/(d_s)$，且 $r$ 与 $d_i$ 在相伴意义下唯一。

    **已知**：$R$ 是主理想整环，$M$ 是有限生成 $R$-模。

    **第一步（自由部分与挠部分）**：先把 $M$ 拆成自由部分与挠部分。

    **第二步（挠模的准素分解）**：再对挠模作准素分解。

    **第三步（合并为不变因子）**：最后把准素分解合并为不变因子 $d_1\mid\cdots\mid d_s$。

    **结论**：结构定理成立。$\square$

结构定理把「模的分类」化为「理想中元素的分类」，这正是它在算子理论中如此有用的原因。

## 例题

!!! example "例 1（$\mathbb{Z}/6\mathbb{Z}$ 不是自由模）"
    设 $M=\mathbb{Z}/6\mathbb{Z}$ 是 $\mathbb{Z}$-模。判断 $M$ 是否自由，并用结构定理分解 $M$。

??? note "解答"
    若 $M$ 自由，则因 $M\ne0$，它有一组非空基，取基元 $b$。自由模的基元满足 $\operatorname{ann}(b)=0$，但 $6b=0$，矛盾。故 $M$ 不自由。

    另一方面，$\Phi(\bar x)=(x\bmod2,\ x\bmod3)$ 是 $\mathbb{Z}/6\mathbb{Z}\to\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/3\mathbb{Z}$ 的同构（中国剩余定理）。于是 $M$ 的不变因子为 $6$，初等因子为 $2$ 与 $3$。$\square$

!!! example "例 2（不分裂的短正合列）"
    证明 $0\to2\mathbb{Z}\to\mathbb{Z}\to\mathbb{Z}/2\mathbb{Z}\to0$ 不分裂，其中第一个映射是包含、第二个是模 $2$ 取余。

??? note "解答"
    若分裂，由定理 4.1 得 $\mathbb{Z}\cong2\mathbb{Z}\oplus\mathbb{Z}/2\mathbb{Z}$。右端有非零挠元 $(0,\bar1)$，因为 $2(0,\bar1)=0$；而 $\mathbb{Z}$ 无挠。矛盾。

    等价地，不存在同态 $s:\mathbb{Z}/2\mathbb{Z}\to\mathbb{Z}$ 使 $g\circ s=\operatorname{id}$：$\mathbb{Z}$ 无挠，任何从 $2$ 阶群出发的同态都只能把 $\bar1$ 送到 $0$，于是 $g(s(\bar1))=0\ne\bar1$。故正合列不分裂。$\square$

## 习题

1. 证明：$\mathbb{Q}$ 作为 $\mathbb{Z}$-模无挠，但不自由。
2. 设 $M=\mathbb{Z}^2/N$，其中 $N=\langle(4,0),(0,6)\rangle$。求 $M$ 的不变因子与同构型。
3. 证明：若 $C$ 是自由 $R$-模，则任何短正合列 $0\to A\to B\to C\to0$ 都分裂。

??? note "习题答案"
    **1.** 无挠：若 $n\cdot\frac pq=0$ 且 $n\ne0$，则 $q\ne0$ 给出 $p=0$。不自由：$\mathbb{Q}$ 中任意两个非零元素 $\frac pq,\frac rs$ 满足 $(rq)\frac pq-(sp)\frac rs=0$，故任何基至多一个元素。若秩为 $1$，则 $\mathbb{Q}\cong\mathbb{Z}$，但 $\mathbb{Q}$ 可除（每个元素都能被 $2$ 整除），$\mathbb{Z}$ 不可除，矛盾。

    **2.** 矩阵 $A=\operatorname{diag}(4,6)$ 的 Smith 标准形为 $\operatorname{diag}(2,12)$：先对 $A$ 作初等行、列变换，$d_1=\gcd(4,6)=2$，$d_2=\det A/d_1=12$，且 $2\mid12$。商模由列格 $A\mathbb{Z}^2$ 决定，故 $M\cong\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/12\mathbb{Z}$，不变因子为 $2\mid12$。

    **3.** 取 $C$ 的一组基 $\{c_i\}$。因 $g$ 满射，对每个 $i$ 选 $b_i\in B$ 使 $g(b_i)=c_i$。由定理 3.1（基上的延拓），存在同态 $s:C\to B$ 使 $s(c_i)=b_i$。则 $g(s(c_i))=g(b_i)=c_i$，故 $g\circ s=\operatorname{id}_C$，由定理 4.1 正合列分裂。

## 相关页面

- 先修：[向量空间与基](axler-vector-spaces.md)
- 先修：[线性映射与矩阵](axler-linear-maps.md)
- 后续：[特征值与上三角化](axler-eigenvalues.md)、[λ-矩阵、最小多项式与 Jordan 标准形](jordan-lambda-matrix.md)
- 相关：[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)
- 相关：[数论算法](../../cs/algo/topics/number-theory.md)
- 矩阵与空间专题：[多项式与代数基础](polynomials-basics.md)、[λ-矩阵、最小多项式与 Jordan 标准形](jordan-lambda-matrix.md)
