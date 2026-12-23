# 模与代数结构

向量空间的标量取自域，非零系数总能相除，基与维数的理论因此十分整齐。把域换成交换环就得到**模**（module）：除法不再可行，线性无关、基与秩都要重新处理。本页从子模、商模与同构定理走到自由模与正合列，最后给出主理想整环（principal ideal domain, PID）上有限生成模的结构定理，它是后续算子分类与标准形理论的代数基础。

!!! tip "前置与后续"
    前置：[向量空间与基](axler-vector-spaces.md)的基与维数、[线性映射与矩阵](axler-linear-maps.md)的同态与核。后续：结构定理在算子分类中的应用见[λ-矩阵、最小多项式与 Jordan 标准形](jordan-lambda-matrix.md)，整数矩阵情形见[线性方程组、消元与矩阵的相抵](linear-systems-equivalence.md)。

## 1. 模与子模

把标量从域换成环，第一个变化是「除法」消失：在 $\mathbb{Z}/6\mathbb{Z}$ 中 $2\cdot\bar3=\bar0$，但不能由此推出 $\bar3=\bar0$。因此下面只用加法与标量乘法定义模。

!!! abstract "定义 1.1（模）"
    设 $R$ 是含幺交换环。一个 **$R$-模**（$R$-module）是阿贝尔群 $(M,+)$，连同标量乘法 $R\times M\to M$、$(r,m)\mapsto rm$，满足对一切 $r,s\in R$ 与 $m,n\in M$：

    $$r(m+n)=rm+rn,\qquad (r+s)m=rm+sm,\qquad (rs)m=r(sm),\qquad 1m=m.$$

    当 $R$ 是域时，$R$-模就是 $R$ 上的向量空间；当 $R=\mathbb{Z}$ 时，$\mathbb{Z}$-模就是阿贝尔群。

模公理与向量空间公理逐条相同，差别只在标量集合未必是域。例如 $\mathbb{Z}/6\mathbb{Z}$ 是 $\mathbb{Z}$-模，作用为 $k\cdot\bar x=\overline{kx}$，且 $6\cdot\bar x=\bar0$ 对一切 $\bar x$ 成立；这正是绕开除法的例子。每个 $n$ 元组空间 $R^n$ 与每个矩阵空间 $M_{m\times n}(R)$ 都是 $R$-模。

!!! abstract "定义 1.2（子模）"
    设 $M$ 是 $R$-模，$N\subseteq M$ 非空。若对一切 $x,y\in N$、$r\in R$ 有 $x+y\in N$ 与 $rx\in N$，则称 $N$ 是 $M$ 的**子模**（submodule），记作 $N\le M$。

环 $R$ 作为自身的 $R$-模，其子模正是 $R$ 的理想（对加法及 $R$ 中元素的乘法封闭的子集）。因此 $\mathbb{Z}$ 的子模都是 $n\mathbb{Z}$，而 $\mathbb{Z}/6\mathbb{Z}$ 的子模对应理想 $(0),(2),(3),(1)$。

对子模 $U,V\le M$，$U+V=\{u+v:u\in U,\ v\in V\}$ 也是子模；当 $U\cap V=0$ 时每个 $u+v$ 的表示唯一，此时称 $U+V$ 为**直和**（direct sum），记作 $U\oplus V$。

!!! abstract "定理 1.1（子模判据）"
    设 $M$ 是 $R$-模，$N\subseteq M$ 非空。则 $N\le M$ 当且仅当对一切 $r,s\in R$ 与 $x,y\in N$，有 $rx+sy\in N$。

??? note "证明"
    **要证**：非空子集 $N$ 对任意 $R$-线性组合封闭，当且仅当 $N$ 是子模。

    **已知**：定义 1.1、定义 1.2，$M$ 是 $R$-模且 $N\subseteq M$ 非空。

    **第一步（必要性）**：若 $N\le M$，则由加法与标量乘法封闭，$rx,sy\in N$，故 $rx+sy\in N$。

    **第二步（充分性）**：取 $r=s=1$ 得 $x+y\in N$；取 $r=-1,s=0$ 得 $-x\in N$；取 $r=0$ 得 $0\in N$。于是 $N$ 是加法子群，并对乘法封闭；$M$ 的结合律、交换律与分配律限制到 $N$ 仍成立，故 $N\le M$。

    **结论**：$N\le M$ 与对 $R$-线性组合封闭等价。$\square$

## 2. 商模与同构定理

向量空间的商空间构造逐字搬到模上：把相差一个子模的元素粘在一起，再把运算下降到商集。

!!! abstract "定义 2.1（商模）"
    设 $N\le M$。在 $M$ 上定义 $x\sim y\iff x-y\in N$，等价类记作 $x+N$，全体记作 $M/N$，并在其上定义

    $$(x+N)+(y+N)=(x+y)+N,\qquad r(x+N)=rx+N.$$

    则 $M/N$ 构成 $R$-模，称为 $M$ 对 $N$ 的**商模**（quotient module），其零元是 $N$。

这两个运算与代表元的选取无关：若 $x'-x,\ y'-y\in N$，则 $(x'+y')-(x+y)\in N$ 且 $rx'-rx=r(x'-x)\in N$。与向量空间不同，$M/N$ 不必同构于 $M$ 的某个子模：$\mathbb{Z}/2\mathbb{Z}$ 是 $\mathbb{Z}$ 的商模，却不是 $\mathbb{Z}$ 的子模，因为 $\mathbb{Z}$ 的非零子模都没有 $2$ 阶元。

!!! abstract "定义 2.2（模同态、核与像）"
    设 $M,M'$ 是 $R$-模。映射 $\varphi:M\to M'$ 若满足 $\varphi(rx+y)=r\varphi(x)+\varphi(y)$ 对一切 $r\in R$、$x,y\in M$ 成立，则称为 **$R$-模同态**（$R$-module homomorphism）；双射的同态称为**同构**（isomorphism）。同态的**核** $\ker\varphi=\{x\in M:\varphi(x)=0\}$ 与**像** $\operatorname{im}\varphi=\{\varphi(x):x\in M\}$ 分别是 $M$ 与 $M'$ 的子模。

!!! abstract "定理 2.1（第一同构定理）"
    设 $\varphi:M\to M'$ 是 $R$-模同态。则 $\ker\varphi\le M$、$\operatorname{im}\varphi\le M'$，且

    $$M/\ker\varphi\cong\operatorname{im}\varphi.$$

??? note "证明"
    **要证**：$\Phi:M/\ker\varphi\to\operatorname{im}\varphi$，$\Phi(x+\ker\varphi)=\varphi(x)$ 是良定义的 $R$-模同构。

    **已知**：$\varphi:M\to M'$ 是 $R$-模同态，定义 2.1、定义 2.2。

    **第一步（子模与良定义）**：由 $\varphi$ 线性，$\ker\varphi$ 与 $\operatorname{im}\varphi$ 都对 $R$-线性组合封闭，故由定理 1.1 都是子模。若 $x-y\in\ker\varphi$，则 $\varphi(x)=\varphi(y)$，故 $\Phi$ 与代表元无关；其同态性由 $\varphi$ 的线性直接得到。

    **第二步（单射与满射）**：若 $\Phi(x+\ker\varphi)=0$，则 $x\in\ker\varphi$，即 $x+\ker\varphi$ 是商模的零元；而 $\operatorname{im}\varphi=\{\varphi(x):x\in M\}$，故 $\Phi$ 满射。

    **结论**：$\Phi$ 是 $R$-模同构，故 $M/\ker\varphi\cong\operatorname{im}\varphi$。$\square$

## 3. 自由模、基与秩

把基与线性无关的概念搬到模上时，「线性相关等价于某个元素是其余元素的线性组合」不再成立，因为消去系数需要除法。自由模保留的正是「每个元素有唯一有限表示」这一性质。

!!! abstract "定义 3.1（线性无关、基与自由模）"
    设 $M$ 是 $R$-模，$B\subseteq M$。若对互不相同的 $b_1,\dots,b_k\in B$，由 $\sum_{i=1}^k r_i b_i=0$ 总能推出所有 $r_i=0$，则称 $B$ **线性无关**（linearly independent）。若每个 $m\in M$ 都能写成 $B$ 中有限个元素的 $R$-线性组合，则称 $B$ **生成** $M$。既线性无关又生成的子集称为**基**（basis），有基的模称为**自由模**（free module）。

在 $\mathbb{Z}$-模 $\mathbb{Z}/6\mathbb{Z}$ 中 $2\cdot\bar3=\bar0$，但 $\bar3$ 不是 $\bar0$ 的整数倍，可见上述等价在模中失效。$\mathbb{Z}^n$ 是自由 $\mathbb{Z}$-模，标准基为 $e_1,\dots,e_n$；整系数多项式环 $\mathbb{Z}[x]$（见[多项式与代数基础](polynomials-basics.md)）是自由 $\mathbb{Z}$-模，基为 $1,x,x^2,\dots$。自由模的子模一般不必自由：$\mathbb{Z}[x]$ 中的理想 $(2,x)$ 不是自由 $\mathbb{Z}[x]$-模，因为任意两个非零元 $a,b$ 都满足 $b\cdot a-a\cdot b=0$，故不可能线性无关；而若基只有一个元素，则 $(2,x)$ 应是主理想（由一个元素生成的理想），矛盾。

!!! abstract "定理 3.1（基上的延拓）"
    设 $M$ 是自由 $R$-模，$B$ 是 $M$ 的一组基，$N$ 是任意 $R$-模。则每个映射 $f:B\to N$ 都唯一地延拓为 $R$-模同态 $F:M\to N$。

??? note "证明"
    **要证**：存在唯一的 $R$-模同态 $F:M\to N$ 使 $F(b)=f(b)$ 对一切 $b\in B$ 成立。

    **已知**：定义 3.1，$M$ 是以 $B$ 为基的自由 $R$-模，$N$ 是 $R$-模，$f:B\to N$。

    **第一步（存在性）**：每个 $m\in M$ 有唯一的有限表示 $m=\sum_{i=1}^k r_i b_i$（$b_i\in B$ 互异），定义 $F(m)=\sum_{i=1}^k r_i f(b_i)$。表示唯一保证 $F$ 良定义，逐项相加保证 $F$ 是 $R$-线性的。

    **第二步（唯一性）**：若 $G:M\to N$ 也满足 $G(b)=f(b)$ 对一切 $b\in B$，则对 $m=\sum r_i b_i$ 有 $G(m)=\sum r_i G(b_i)=\sum r_i f(b_i)=F(m)$。

    **结论**：$F$ 存在且唯一。$\square$

交换环上自由模的基未必唯一，但任意两组基等势，因此维数概念仍然可用。

!!! abstract "定理 3.2（自由模的秩）"
    设 $R$ 是含幺交换环，$M$ 是自由 $R$-模。则 $M$ 的任意两组基等势；这个公共基数称为 $M$ 的**秩**（rank），记作 $\operatorname{rk}M$。

??? note "证明"
    **要证**：若 $B,B'$ 都是 $M$ 的基，则 $|B|=|B'|$。

    **已知**：$R$ 是含幺交换环，$M$ 是以 $B$ 和 $B'$ 为基的自由 $R$-模。

    **第一步（约化到域）**：取 $R$ 的一个极大理想 $\mathfrak m$（真理想中按包含关系极大者），则 $k=R/\mathfrak m$ 是域。记 $\mathfrak mM=\{\sum r_i x_i:r_i\in\mathfrak m,\ x_i\in M\}$，则 $M/\mathfrak mM$ 以 $(r+\mathfrak m)(x+\mathfrak mM)=rx+\mathfrak mM$ 成为 $k$-向量空间。

    **第二步（基的像仍是基）**：$\{b+\mathfrak mM:b\in B\}$ 是 $M/\mathfrak mM$ 的基：生成显然；若 $\sum(r_i+\mathfrak m)(b_i+\mathfrak mM)=0$，则 $\sum r_i b_i\in\mathfrak mM$，把其中的元素用 $B$ 展开并比较系数，得所有 $r_i\in\mathfrak m$。于是 $|B|=\dim_k(M/\mathfrak mM)$，右边只依赖 $M$，故 $|B|=|B'|$。

    **结论**：自由模的秩与基的选取无关。$\square$

## 4. 正合列与分裂

正合列把「核等于像」压缩成一行，适合比较不同模之间的同态。

!!! abstract "定义 4.1（正合列）"
    设 $\cdots\to M_{i-1}\xrightarrow{f_i}M_i\xrightarrow{f_{i+1}}M_{i+1}\to\cdots$ 是 $R$-模同态序列。若 $\operatorname{im}f_i=\ker f_{i+1}$，则称序列在 $M_i$ 处**正合**（exact）。形如

    $$0\to A\xrightarrow{f}B\xrightarrow{g}C\to0$$

    的正合列称为**短正合列**（short exact sequence）。

短正合列等价于三条信息：$f$ 单射、$g$ 满射、$\operatorname{im}f=\ker g$。于是 $C\cong B/f(A)$，这正是定理 2.1 的内容。

!!! abstract "定理 4.1（分裂蕴涵直和）"
    对短正合列 $0\to A\xrightarrow{f}B\xrightarrow{g}C\to0$，若存在同态 $s:C\to B$ 使 $g\circ s=\operatorname{id}_C$，则 $B=f(A)\oplus s(C)\cong A\oplus C$。

??? note "证明"
    **要证**：$B=f(A)\oplus s(C)$，且 $f(A)\cong A$、$s(C)\cong C$。

    **已知**：定义 4.1，$0\to A\xrightarrow{f}B\xrightarrow{g}C\to0$ 正合，$s:C\to B$ 满足 $g\circ s=\operatorname{id}_C$。

    **第一步（交为零）**：若 $f(a)=s(c)$，两边作用 $g$ 得 $0=g(f(a))=g(s(c))=c$，故 $s(c)=0$，再由 $f$ 单射得 $a=0$。

    **第二步（张成）**：对任意 $b\in B$，令 $c=g(b)$，则 $g(b-s(c))=c-c=0$，故 $b-s(c)\in\ker g=\operatorname{im}f=f(A)$，可写成 $b=f(a)+s(c)$。

    **第三步（同构）**：$f$ 单射给出 $f(A)\cong A$；$s$ 有左逆 $g$ 故单射，给出 $s(C)\cong C$。

    **结论**：$B=f(A)\oplus s(C)\cong A\oplus C$。$\square$

反过来，若 $f(A)$ 是 $B$ 的直和项，取投影 $B\to f(A)$ 并用 $g$ 在补子模上的同构取右逆即得 $s$；故「分裂」与「子模有补」等价。向量空间的每个子空间都有补，所以每个短正合列都分裂；一般模中并非如此。

## 5. 主理想整环上的有限生成模

整环上的挠现象是模区别于向量空间的核心。主理想整环（PID）是每个理想都由一个元素生成的整环；它上面的有限生成模虽然不一定自由，却可以被完全分类。

!!! abstract "定义 5.1（零化子、挠元与循环模）"
    设 $M$ 是含幺交换环 $R$ 上的模。对 $m\in M$，称 $\operatorname{ann}(m)=\{r\in R:rm=0\}$ 为 $m$ 的**零化子**（annihilator），它是 $R$ 的理想；若 $R$ 是主理想整环且 $\operatorname{ann}(m)=(a)$，称 $a$ 为 $m$ 的一个**阶**（order），记作 $\operatorname{ord}(m)$（差一个可逆元）。若存在非零 $r\in R$ 使 $rm=0$，称 $m$ 为**挠元**（torsion element）；无挠元的模称**无挠**（torsion-free），全由挠元组成的模称**挠模**（torsion module）。

    由 $m$ 生成的子模 $\langle m\rangle=Rm=\{rm:r\in R\}$ 称为**循环子模**（cyclic submodule）；若 $M=\langle m\rangle$，称 $M$ 为**循环模**（cyclic module）。

当 $R$ 是整环时，挠元全体构成子模 $M_t$，称为**挠子模**（torsion submodule）：它对加法与数乘封闭，由定义 1.2 直接验证。

!!! abstract "定理 5.1（循环模的结构）"
    设 $R$ 是主理想整环，$M=\langle m\rangle$ 是循环 $R$-模，$\operatorname{ann}(m)=(a)$。则 $M\cong R/(a)$，且 $M$ 的每个子模仍是循环的。

??? note "证明"
    **要证**：$\varphi:R\to M$、$\varphi(r)=rm$ 诱导同构 $R/(a)\cong M$；且 $M$ 的每个子模都形如 $\langle bm\rangle$。

    **已知**：定义 5.1，$R$ 是主理想整环，$M=\langle m\rangle$ 循环，$\operatorname{ann}(m)=(a)$。

    **第一步（循环模）**：$\varphi(r)=rm$ 是满同态，其核为 $\{r:rm=0\}=\operatorname{ann}(m)=(a)$；由定理 2.1 得 $R/(a)\cong M$。

    **第二步（子模仍循环）**：设 $N\le M$。$\varphi^{-1}(N)$ 是 $R$ 的含 $(a)$ 的理想，PID 中它形如 $(b)$；于是 $N=\varphi((b))=\langle bm\rangle$。

    **结论**：$M\cong R/(a)$，且循环模的子模仍循环。$\square$

PID 上还有一条一般环不具备的性质：自由模的子模仍自由。

!!! abstract "引理 5.1（主理想整环上自由模的子模）"
    设 $R$ 是主理想整环，$F$ 是秩为 $n$ 的自由 $R$-模。则 $F$ 的每个子模 $N$ 都自由，且 $\operatorname{rk}N\le n$。

??? note "证明"
    **要证**：$N$ 有基，且基的基数不超过 $n$。

    **已知**：$R$ 是主理想整环，$F\cong R^n$，$N\le F$；PID 中每个理想形如 $(a)$。

    **第一步（$n=1$）**：此时 $N$ 是 $R$ 的理想，故 $N=(a)$。若 $a=0$ 则 $N=0$；否则 $r\mapsto ra$ 给出 $R\to N$ 的同构，故 $N$ 自由且秩为 $1$。

    **第二步（归纳）**：设 $n>1$，把 $R^n$ 写成 $R^{n-1}\oplus Re_n$，并记 $N$ 的最后一个坐标组成的理想为 $(a)$。若 $a=0$，则 $N\subseteq R^{n-1}$，用归纳假设。若 $a\ne0$，取 $y\in N$ 使其最后一个坐标为 $a$。对任意 $x\in N$，其最后一个坐标为 $ra$，故 $x-ry\in N\cap R^{n-1}$；又 $Ry\cap R^{n-1}=0$（$a\ne0$ 且 $R$ 是整环），所以 $N=Ry\oplus(N\cap R^{n-1})$。第一项是秩 $1$ 的自由模，第二项由归纳假设自由且秩不超过 $n-1$。

    **结论**：$N$ 自由且 $\operatorname{rk}N\le n$。$\square$

!!! abstract "定理 5.2（有限生成无挠模自由）"
    设 $R$ 是主理想整环，$M$ 是有限生成 $R$-模。若 $M$ 无挠，则 $M$ 自由。

??? note "证明"
    **要证**：有限生成无挠模 $M$ 有一组基，从而自由。

    **已知**：$R$ 是主理想整环，$M$ 由 $x_1,\dots,x_n$ 生成且无挠；引理 5.1。

    **第一步（极大线性无关子集）**：若 $M=0$ 则已自由；以下设 $M\ne0$。从生成元中选出极大线性无关子集 $S=\{x_1,\dots,x_k\}$，令 $F=\langle S\rangle$。无挠性保证 $k\ge1$，且由定义 3.1，$S$ 是 $F$ 的基。

    **第二步（用公倍数拉回）**：若 $k=n$，则 $M=F$ 已自由；以下设 $k<n$。对每个 $j>k$，$S\cup\{x_j\}$ 线性相关，故存在 $a_j\ne0$ 与 $r_{ij}\in R$ 使 $a_jx_j+\sum_{i=1}^k r_{ij}x_i=0$。取 $a=a_{k+1}\cdots a_n\ne0$，则 $aM\subseteq F$：对 $j>k$，上式乘以 $\prod_{\ell\ne j}a_\ell$ 即得 $a x_j\in F$，而 $x_i\in F$（$i\le k$）也给出 $a x_i\in F$。

    **第三步（回到自由模）**：$m\mapsto am$ 是单射（无挠：$am=0$ 且 $a\ne0$ 推出 $m=0$），故 $M\cong aM$；而 $aM$ 是自由模 $F$ 的子模，由引理 5.1 自由。

    **结论**：$M$ 自由。$\square$

!!! abstract "定理 5.3（主理想整环上有限生成模的结构定理）"
    设 $R$ 是主理想整环，$M$ 是有限生成 $R$-模。则存在唯一的整数 $r\ge0$ 与非单位元 $d_1\mid d_2\mid\cdots\mid d_s$（$s\ge0$，差可逆元意义下唯一），使

    $$M\cong R^r\oplus R/(d_1)\oplus\cdots\oplus R/(d_s).$$

    这里 $R^r$ 是自由部分，$d_i$ 称为 $M$ 的**不变因子**（invariant factors）；等价地，把各 $d_i$ 分解为素因子幂，所得 $R/(p^{e})$ 的直和中的 $p^{e}$ 称为**初等因子**（elementary divisor）。

??? note "证明"
    **要证**：$M$ 有上述分解，且 $r$ 与 $d_i$ 在差可逆元的意义下唯一。

    **已知**：$R$ 是主理想整环，$M$ 由 $x_1,\dots,x_n$ 生成；定理 2.1、引理 5.1、定理 5.2；Smith 标准形的存在唯一性（[线性方程组、消元与矩阵的相抵](linear-systems-equivalence.md)的定理 6.1 的论证对任意 PID 同样适用）。

    **第一步（自由表示）**：映射 $\varphi:R^n\to M$、$e_i\mapsto x_i$ 是满同态，由定理 2.1 得 $M\cong R^n/K$，其中 $K=\ker\varphi$。由引理 5.1，$K$ 自由，设其基为 $y_1,\dots,y_m$，则 $m\le n$。

    **第二步（Smith 化）**：取 $R^n$ 的标准基，把 $y_j$ 的坐标排成 $n\times m$ 矩阵 $A$。对 $A$ 作可逆行、列变换（即换 $R^n$ 与 $K$ 的基），可化为

    $$UAV=\begin{pmatrix}\operatorname{diag}(d_1,\dots,d_m)\\O\end{pmatrix},\qquad d_1\mid\cdots\mid d_m,$$

    其中 $U,V$ 可逆；于是 $M\cong R^n/AR^m\cong R^{n-m}\oplus R/(d_1)\oplus\cdots\oplus R/(d_m)$，去掉 $d_i$ 为单位元的项即得所述分解。

    **第三步（唯一性）**：换生成元或换 $K$ 的基只对 $A$ 作可逆行、列变换并可能增删单位对角元，故非单位的不变因子 $d_i$ 与 $n-m$ 不变（Smith 标准形的唯一性），因此 $r$ 与 $d_i$ 只依赖 $M$；此外 $r$ 也是 $M/M_t$ 的秩，由定理 5.2 该商模自由，秩良定义。

    **结论**：结构定理成立。$\square$

## 例题

!!! example "例 1（$\mathbb{Z}/6\mathbb{Z}$ 不是自由模）"
    设 $M=\mathbb{Z}/6\mathbb{Z}$ 是 $\mathbb{Z}$-模。判断 $M$ 是否自由，并用结构定理分解 $M$。

??? note "解答"
    若 $M$ 自由，则因 $M\ne0$，它有一组非空基，取基元 $b$。基元满足 $\operatorname{ann}(b)=0$，但 $6b=0$，矛盾。故 $M$ 不自由。

    另一方面，$\Phi(\bar x)=(x\bmod2,\ x\bmod3)$ 是 $\mathbb{Z}/6\mathbb{Z}\to\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/3\mathbb{Z}$ 的双射（两边各有 $6$ 个元素），故为同构；由定理 5.3，$M$ 的不变因子为 $6$，初等因子为 $2$ 与 $3$。

!!! example "例 2（不分裂的短正合列）"
    证明 $0\to2\mathbb{Z}\to\mathbb{Z}\xrightarrow{g}\mathbb{Z}/2\mathbb{Z}\to0$ 不分裂，其中第一个映射是包含、第二个映射 $g$ 是模 $2$ 取余。

??? note "解答"
    若分裂，由定理 4.1 得 $\mathbb{Z}\cong2\mathbb{Z}\oplus\mathbb{Z}/2\mathbb{Z}$。右端含非零挠元 $(0,\bar1)$，因为 $2(0,\bar1)=0$；而 $\mathbb{Z}$ 无挠，矛盾。

    等价地，不存在同态 $s:\mathbb{Z}/2\mathbb{Z}\to\mathbb{Z}$ 使 $g\circ s=\operatorname{id}$：$\mathbb{Z}$ 无挠，任何从 $2$ 阶群出发的同态都只能把 $\bar1$ 送到 $0$，于是 $g(s(\bar1))=0\ne\bar1$。故正合列不分裂。

## 习题

1. 证明：$\mathbb{Q}$ 作为 $\mathbb{Z}$-模无挠，但不自由。
2. 设 $M=\mathbb{Z}^2/N$，其中 $N=\langle(4,0),(0,6)\rangle$。求 $M$ 的不变因子与同构型。

??? note "习题答案"
    **1.** 无挠：若 $n\cdot\frac pq=0$ 且 $n\ne0$，则 $q\ne0$ 给出 $p=0$。不自由：$\mathbb{Q}$ 中任意两个非零元素 $\frac pq,\frac rs$ 满足 $(rq)\frac pq-(sp)\frac rs=0$，故任何基至多一个元素；若基只有一个元素，则 $\mathbb{Q}\cong\mathbb{Z}$，但 $\mathbb{Z}$ 中 $1$ 不是 $2$ 的倍数，而 $\mathbb{Q}$ 中每个元素都是 $2$ 的倍数，矛盾。

    **2.** 矩阵 $A=\operatorname{diag}(4,6)$ 的 Smith 标准形为 $\operatorname{diag}(2,12)$：$d_1=\gcd(4,6)=2$，$d_2=\det A/d_1=12$，且 $2\mid12$。商模由 $A$ 的列生成的子模决定，故 $M\cong\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/12\mathbb{Z}$，不变因子为 $2\mid12$。

## 相关页面

- 先修：[向量空间与基](axler-vector-spaces.md)、[线性映射与矩阵](axler-linear-maps.md)
- 后续与对照：[特征值与上三角化](axler-eigenvalues.md)、[λ-矩阵、最小多项式与 Jordan 标准形](jordan-lambda-matrix.md)、[线性方程组、消元与矩阵的相抵](linear-systems-equivalence.md)、[张量积与双线性型](roman-tensor.md)
- 基础与背景：[多项式与代数基础](polynomials-basics.md)、[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)、[数论算法](../../cs/algo/topics/number-theory.md)
