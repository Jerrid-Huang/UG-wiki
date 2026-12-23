# λ-矩阵、最小多项式与 Jordan 标准形

设 $A$ 是数域 $F$ 上的 $n$ 阶方阵。特征多项式 $\varphi_A(\lambda)=\det(\lambda I-A)$ 给出全部特征值，Cayley–Hamilton 定理说明 $\varphi_A$ 零化 $A$，而次数最小的首一零化多项式——极小多项式——是相似不变量。本页用特征方阵 $\lambda I-A$ 的 Smith 标准形把相似化为相抵分类，再经根子空间与循环子空间分解证明 Jordan 标准形的存在唯一性，并说明实方阵的实 Jordan 形。

!!! tip "前置与后续"
    前置：[向量空间与基](axler-vector-spaces.md)、[线性映射与矩阵](axler-linear-maps.md)、[线性变换、基变换与对偶空间](linear-transformations-matrix.md)、[特征值与上三角化](axler-eigenvalues.md)、[体积、可逆性与特征多项式](axler-determinant-volume.md)、[多项式与代数基础](polynomials-basics.md)、[模与代数结构](roman-modules.md)。后续：[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md)、[正交矩阵与 QR 分解](orthogonal-matrix-qr.md)。

## 1. 特征多项式与 Cayley–Hamilton 定理

相似不改变特征多项式与关于 $A$ 的多项式关系，所以多项式恒等式可先在上三角矩阵上验证。

!!! abstract "定义 1.1（特征多项式与重数）"
    设 $A\in F^{n\times n}$，$I$ 为 $n$ 阶单位矩阵，$O$ 为零矩阵。$\varphi_A(\lambda)=\det(\lambda I-A)$ 称为 $A$ 的**特征多项式**（characteristic polynomial）；其根 $\lambda_i$ 是特征值，重数 $e_i$ 是**代数重数**（algebraic multiplicity）。$\varphi_A$ 是首一 $n$ 次多项式。

特征多项式相同未必相似，需要更细的不变量。

!!! abstract "定理 1.1（Cayley–Hamilton 定理）"
    设 $A\in F^{n\times n}$，则 $\varphi_A(A)=O$。

??? note "证明"
    **要证**：$\varphi_A(A)=O$。

    **已知**：在 $F$ 的代数闭包上，$A$ 可上三角化，即有可逆矩阵 $P$ 使 $B=P^{-1}AP$ 为上三角矩阵，对角元为 $\lambda_1,\dots,\lambda_n$（[特征值与上三角化](axler-eigenvalues.md)的定理 5.2、推论 5.1）；相似保持特征多项式与多项式关系，$f(A)=Pf(B)P^{-1}$。

    **第一步（乘积消去三角矩阵）**：记 $\boldsymbol e_1,\dots,\boldsymbol e_n$ 为标准基，$U_k=\operatorname{span}(\boldsymbol e_1,\dots,\boldsymbol e_k)$。由上三角性，$B\boldsymbol e_j\in U_j$ 且 $(B-\lambda_jI)\boldsymbol e_j\in U_{j-1}$。对 $k$ 归纳：$k=1$ 时 $(B-\lambda_1I)\boldsymbol e_1=0$；设 $Q_{k-1}=(B-\lambda_1I)\cdots(B-\lambda_{k-1}I)$ 在 $U_{k-1}$ 上为零，则对 $w=u+c\boldsymbol e_k\in U_k$（$u\in U_{k-1}$），$(B-\lambda_kI)w\in U_{k-1}$，且各因子交换，故 $Q_{k-1}(B-\lambda_kI)w=0$，即 $Q_k=(B-\lambda_1I)\cdots(B-\lambda_kI)$ 在 $U_k$ 上为零。

    **第二步（取 $k=n$）**：$Q_n=\varphi_B(B)=O$；由相似性，$\varphi_A(A)=P\varphi_A(B)P^{-1}=P\varphi_B(B)P^{-1}=O$。

    **结论**：Cayley–Hamilton 定理成立。$\square$

## 2. 极小多项式与零化多项式

极小多项式是次数最小的零化多项式，在相似下不变；它比特征多项式更精确地记录 $A$ 的结构。

!!! abstract "定义 2.1（零化多项式与极小多项式）"
    设 $F[\lambda]$ 为 $F$ 上的一元多项式环。$f\in F[\lambda]$ 称为 $A$ 的**零化多项式**（annihilating polynomial），若 $f(A)=O$；次数最小的首一零化多项式称为 $A$ 的**极小多项式**（minimal polynomial），记作 $d_A$，其存在唯一性见[特征值与上三角化](axler-eigenvalues.md)的定理 4.1。

由 $f(P^{-1}AP)=P^{-1}f(A)P$ 知相似矩阵有相同的极小多项式。

!!! abstract "定理 2.1（零化多项式的整除刻画）"
    设 $q\in F[\lambda]$，则 $q(A)=O$ 当且仅当 $d_A\mid q$。特别地，$d_A\mid \varphi_A$，且 $d_A$ 与 $\varphi_A$ 在代数闭包中有相同的根集。

??? note "证明"
    **要证**：$q(A)=O\iff d_A\mid q$，且 $d_A\mid \varphi_A$、$d_A$ 与 $\varphi_A$ 同根。

    **已知**：$d_A$ 是次数最小的首一零化多项式；多项式带余除法；Cayley–Hamilton 定理；定义 1.1；[特征值与上三角化](axler-eigenvalues.md)的定理 4.2（特征值恰为极小多项式的零点）。

    **第一步（整除刻画）**：若 $q=d_As$，则 $q(A)=0$。反之写 $q=d_As+r$，$\deg r<\deg d_A$，则 $r(A)=0$；若 $r\ne0$，除以其首项系数得到次数更小的首一零化多项式，矛盾，故 $r=0$。

    **第二步（整除与同根）**：由 Cayley–Hamilton 定理 $\varphi_A(A)=O$，用第一步得 $d_A\mid \varphi_A$。若 $A\boldsymbol v=\lambda\boldsymbol v$（$\boldsymbol v\ne0$），则 $d_A(A)\boldsymbol v=d_A(\lambda)\boldsymbol v=0$，故特征值都是 $d_A$ 的根；反向由[特征值与上三角化](axler-eigenvalues.md)的定理 4.2 得，故根集相同。

    **结论**：整除刻画与根集相同成立。$\square$

## 3. λ-矩阵与 Smith 标准形

相似是同一个常数矩阵同时作左右变换，而 $\lambda I-A$ 的相抵允许左右乘不同的可逆 $\lambda$-矩阵。在 $F[\lambda]$ 上每个矩阵都有唯一的 Smith 标准形，它把相抵分类化为初等因子组的分类。

!!! abstract "定义 3.1（λ-矩阵、秩与相抵）"
    元素属于 $F[\lambda]$ 的 $m\times n$ 矩阵称为**$\lambda$-矩阵**（$\lambda$-matrix）；其**秩**是最高阶非零子式的阶数。若存在可逆 $\lambda$-矩阵 $P(\lambda),Q(\lambda)$ 使 $B(\lambda)=P(\lambda)A(\lambda)Q(\lambda)$，称 $A(\lambda)$ 与 $B(\lambda)$ **相抵**（equivalent）。可逆 $\lambda$-方阵恰是行列式为非零常数的方阵；交换两行或两列、某行或列乘非零常数、把一行或列的非零多项式倍加到另一行或列，这些初等 $\lambda$-变换生成相抵。

!!! abstract "定义 3.2（行列式因子、不变因子与初等因子）"
    设 $\operatorname{rank}A(\lambda)=r$。对 $1\le k\le r$，令 $D_k(\lambda)$ 为 $A(\lambda)$ 的全部 $k$ 阶非零子式的首一最大公因式，称为**行列式因子**（determinantal divisor）。令 $d_k=D_k/D_{k-1}$（$D_0=1$），称为**不变因子**（invariant factor），满足 $d_1\mid d_2\mid\cdots\mid d_r$。把各 $d_k$ 在代数闭包中分解为一次因式之积，所有出现的 $(\lambda-\lambda_i)^m$ 按重数计构成**初等因子组**（elementary divisors）。

!!! abstract "定理 3.1（Smith 标准形）"
    设 $\lambda$-矩阵 $A(\lambda)$ 的秩为 $r$。则 $A(\lambda)$ 相抵于唯一的标准形

    $$\operatorname{diag}(d_1(\lambda),\dots,d_r(\lambda),0,\dots,0),$$

    其中 $d_k$ 是 $A$ 的不变因子。两个同型 $\lambda$-矩阵相抵当且仅当它们有相同的行列式因子，也当且仅当有相同的不变因子。

??? note "证明"
    **要证**：Smith 标准形的存在与唯一性，以及相抵判据。

    **已知**：$F[\lambda]$ 是主理想整环，有多项式带余除法；初等变换不改变各阶子式的最大公因式（子式在相抵下按[矩阵运算与行列式计算](matrix-operations-determinants.md)的定理 4.1（Binet–Cauchy 公式）作线性组合）。

    **第一步（对角化并整理整除链）**：若 $A\ne0$，取次数最小的非零元素，经交换置于 $(1,1)$；用带余除法消去第一行与第一列的其他元素，每次把余式放到 $(1,1)$ 使次数严格下降；重复后 $(1,1)$ 元整除矩阵的全部元素，再用初等变换清空第一行与第一列，得到 $\operatorname{diag}(a_1,A_1)$。对 $A_1$ 归纳即得对角形。若相邻对角元 $a_i\nmid a_{i+1}$，对二阶块 $\operatorname{diag}(a_i,a_{i+1})$ 作带余除法会产生次数更小的非零元素，回到上述步骤；反复后可使 $d_1\mid\cdots\mid d_r$。

    **第二步（唯一性）**：若 $A$ 相抵于 $\operatorname{diag}(d_1,\dots,d_r,0,\dots,0)$，则该对角矩阵的 $k$ 阶行列式因子正是 $d_1\cdots d_k$，故 $d_k=D_k/D_{k-1}$ 由 $A$ 的行列式因子唯一确定；而行列式因子在相抵下不变（已知）。因此标准形唯一，且相抵类由不变因子完全刻画。

    **结论**：存在性、唯一性与相抵判据成立。$\square$

!!! abstract "定理 3.2（特征方阵相抵与相似）"
    设 $A,B\in F^{n\times n}$。则 $A$ 与 $B$ 相似当且仅当特征方阵 $\lambda I-A$ 与 $\lambda I-B$ 在 $F[\lambda]$ 上相抵。

??? note "证明"
    **要证**：$A$ 与 $B$ 相似当且仅当 $\lambda I-A$ 与 $\lambda I-B$ 在 $F[\lambda]$ 上相抵。

    **已知**：$F[\lambda]$ 是主理想整环；$A,B$ 分别给出 $F^n$ 上的 $F[\lambda]$-模结构 $\lambda\cdot\boldsymbol v=A\boldsymbol v$、$\lambda\cdot\boldsymbol v=B\boldsymbol v$；两特征方阵相抵即存在可逆 $\lambda$-矩阵 $P,Q$ 使 $\lambda I-B=P(\lambda)(\lambda I-A)Q(\lambda)$。

    **第一步（相似给出相抵）**：若 $B=P^{-1}AP$ 且 $P$ 为可逆常数矩阵，则 $\lambda I-B=P^{-1}(\lambda I-A)P$，故两特征方阵相抵。

    **第二步（相抵给出相似）**：反之，令 $M_A=F[\lambda]^n/(\lambda I-A)F[\lambda]^n$；由关系 $\lambda\boldsymbol e_j=\sum_iA_{ij}\boldsymbol e_i$，商模 $M_A$ 同构于 $F^n$（$\lambda$ 作用为 $A$），同理 $M_B$ 同构于 $F^n$（$\lambda$ 作用为 $B$）。若两特征方阵相抵，则 $\lambda I-B=P(\lambda)(\lambda I-A)Q(\lambda)$，故 $P$ 诱导商模同构 $M_A\to M_B$，复合两端同构得 $F$-线性可逆映射 $S$ 满足 $S(A\boldsymbol v)=B(S\boldsymbol v)$，即 $B=SAS^{-1}$。

    **结论**：$A$ 与 $B$ 相似当且仅当特征方阵在 $F[\lambda]$ 上相抵。$\square$

## 4. 根子空间与循环子空间分解

定理 3.2 把相似问题化为特征方阵的相抵分类；下面把初等因子还原成不变子空间。记 $V=F^n$，把 $A$ 看作 $V$ 上的线性算子。

!!! abstract "定义 4.1（根子空间、循环子空间与向量极小多项式）"
    设 $A\in F^{n\times n}$，$\lambda\in F$。子空间 $W_\lambda=\bigcup_{k\ge1}\ker(A-\lambda I)^k$ 称为属于 $\lambda$ 的**根子空间**（root subspace），其元素称为**根向量**。对 $\boldsymbol v\in V$，$C(\boldsymbol v)=\operatorname{span}\{\boldsymbol v,A\boldsymbol v,A^2\boldsymbol v,\dots\}$ 称为由 $\boldsymbol v$ 生成的**循环子空间**（cyclic subspace）。使 $f(A)\boldsymbol v=0$ 的最低次首一多项式记为 $d_{A,\boldsymbol v}$，称为 $\boldsymbol v$ 的**极小多项式**。

!!! abstract "引理 4.1（互素零化多项式的核分解）"
    设 $p,q\in F[\lambda]$ 互素，且 $p(A)q(A)=O$。则 $V=\ker p(A)\oplus\ker q(A)$。

??? note "证明"
    **要证**：$V=\ker p(A)\oplus\ker q(A)$。

    **已知**：由[多项式与代数基础](polynomials-basics.md)的定理 2.2（Euclid 算法与 Bézout 等式），存在 $u,v\in F[\lambda]$ 使 $up+vq=1$；$p(A)q(A)=O$。

    **第一步（和为 $V$）**：对任意 $\boldsymbol x\in V$，$\boldsymbol x=u(A)p(A)\boldsymbol x+v(A)q(A)\boldsymbol x$；由 $p(A)q(A)=O$，第一项属于 $\ker q(A)$，第二项属于 $\ker p(A)$。

    **第二步（交为零）**：若 $\boldsymbol x\in\ker p(A)\cap\ker q(A)$，则 $\boldsymbol x=u(A)p(A)\boldsymbol x+v(A)q(A)\boldsymbol x=0$。

    **结论**：$V=\ker p(A)\oplus\ker q(A)$。$\square$

!!! abstract "定理 4.1（根子空间分解与限制算子）"
    设 $F$ 代数闭，$A\in F^{n\times n}$ 的不同特征值为 $\lambda_1,\dots,\lambda_t$，代数重数为 $e_1,\dots,e_t$，并设 $d_A=\prod_{i=1}^t(\lambda-\lambda_i)^{m_i}$。则

    $$V=W_{\lambda_1}\oplus\cdots\oplus W_{\lambda_t},\qquad \dim W_{\lambda_i}=e_i,$$

    且 $A|_{W_{\lambda_i}}$ 的极小多项式为 $(\lambda-\lambda_i)^{m_i}$、特征多项式为 $(\lambda-\lambda_i)^{e_i}$。

??? note "证明"
    **要证**：直和分解、各根子空间的维数与限制算子的特征、极小多项式。

    **已知**：$d_A(A)=O$，$p_i=(\lambda-\lambda_i)^{m_i}$ 两两互素，$\varphi_A=\prod_i(\lambda-\lambda_i)^{e_i}$；引理 4.1；$\ker p_i(A)\subseteq W_{\lambda_i}$。

    **第一步（核分解）**：反复用引理 4.1 得 $V=\bigoplus_i\ker p_i(A)$。

    **第二步（核就是根子空间）**：若 $\boldsymbol x\in\ker p_i(A)$，则由定义 $\boldsymbol x\in W_{\lambda_i}$。反之若 $(A-\lambda_iI)^k\boldsymbol x=0$，写 $\boldsymbol x=\sum_j\boldsymbol x_j$，$\boldsymbol x_j\in\ker p_j(A)$；对 $j\ne i$，$A-\lambda_iI$ 在 $\ker p_j(A)$ 上可逆（因 $(A-\lambda_jI)^{m_j}=0$ 且 $\lambda_i\ne\lambda_j$），故 $(A-\lambda_iI)^k\boldsymbol x_j=0$ 给出 $\boldsymbol x_j=0$，于是 $\boldsymbol x\in\ker p_i(A)$。故 $W_{\lambda_i}=\ker p_i(A)$。

    **第三步（限制的极小多项式与维数）**：令 $A_i=A|_{W_{\lambda_i}}$。$p_i(A_i)=0$，故 $d_{A_i}=(\lambda-\lambda_i)^{r_i}$ 且 $r_i\le m_i$；若某个 $r_i<m_i$，把 $d_A$ 中的 $p_i$ 换成 $(\lambda-\lambda_i)^{r_i}$ 所得多项式在每个直和分量上为零，次数却更小，与 $d_A$ 的极小性矛盾，故 $r_i=m_i$。又 $A_i$ 只有特征值 $\lambda_i$，故 $\varphi_{A_i}=(\lambda-\lambda_i)^{\dim W_{\lambda_i}}$；由 $\varphi_A=\prod_i\varphi_{A_i}$ 比较 $(\lambda-\lambda_i)$ 的指数得 $\dim W_{\lambda_i}=e_i$。

    **结论**：分解、维数与限制性质成立。$\square$

!!! abstract "命题 4.1（循环子空间的基）"
    设 $\boldsymbol v\ne0$，$d_{A,\boldsymbol v}$ 的次数为 $k$。则 $\boldsymbol v,A\boldsymbol v,\dots,A^{k-1}\boldsymbol v$ 线性无关，$C(\boldsymbol v)=\operatorname{span}\{\boldsymbol v,\dots,A^{k-1}\boldsymbol v\}$，$\dim C(\boldsymbol v)=k$。若 $d_{A,\boldsymbol v}(\lambda)=\lambda^k+a_{k-1}\lambda^{k-1}+\cdots+a_0$，则 $A|_{C(\boldsymbol v)}$ 在这组基下的矩阵为

    $$\begin{pmatrix}0&0&\cdots&0&-a_0\\1&0&\cdots&0&-a_1\\0&1&\cdots&0&-a_2\\\vdots&&\ddots&&\vdots\\0&0&\cdots&1&-a_{k-1}\end{pmatrix}.$$

??? note "证明"
    **要证**：线性无关、张成循环子空间与矩阵形式。

    **已知**：$d_{A,\boldsymbol v}$ 是零化 $\boldsymbol v$ 的最低次首一多项式，次数为 $k$。

    **第一步（线性无关）**：若 $\sum_{i=0}^{k-1}c_iA^i\boldsymbol v=0$ 且系数不全为零，则 $\sum c_i\lambda^i$ 是零化 $\boldsymbol v$ 且次数小于 $k$ 的多项式，矛盾。

    **第二步（张成与矩阵）**：由 $d_{A,\boldsymbol v}(A)\boldsymbol v=0$ 得 $A^k\boldsymbol v=-\sum_{i=0}^{k-1}a_iA^i\boldsymbol v$，两边再作用 $A$ 并归纳知所有 $A^m\boldsymbol v$ 都在前 $k$ 个向量的张成中；对 $j<k-1$ 有 $A(A^j\boldsymbol v)=A^{j+1}\boldsymbol v$，最后一条基向量的像是 $A^k\boldsymbol v$，正好给出所给矩阵的各列。

    **结论**：命题成立。$\square$

!!! abstract "定理 4.2（循环分解）"
    设 $F$ 代数闭，$A\in F^{n\times n}$。则存在循环子空间 $C_1,\dots,C_s$ 使 $V=C_1\oplus\cdots\oplus C_s$，且每个 $C_j$ 的最小多项式为某个一次幂 $(\lambda-\lambda_i)^{h_j}$。

??? note "证明"
    **要证**：$V$ 有循环直和分解，且各块最小多项式为一次幂。

    **已知**：把 $V$ 通过 $\lambda\cdot\boldsymbol v=A\boldsymbol v$ 看作 $F[\lambda]$-模，它被非零多项式 $d_A$ 零化，故是有限生成挠模；$F[\lambda]$ 是主理想整环；[模与代数结构](roman-modules.md)的定理 5.3（PID 上有限生成模的结构定理）；循环子模 $F[\lambda]\boldsymbol v$ 正是 $C(\boldsymbol v)$。

    **第一步（结构定理）**：由结构定理与准素分解，$V\cong\bigoplus_{i,j}F[\lambda]/((\lambda-\lambda_i)^{h_{ij}})$，每个直和项由 $1+(q_{ij})$ 生成，是循环子模，其中 $q_{ij}=(\lambda-\lambda_i)^{h_{ij}}$。

    **第二步（回到线性空间）**：取直和项生成元对应的向量 $\boldsymbol v_j$，则该直和项就是 $C(\boldsymbol v_j)$。在 $F[\lambda]$-模中 $1+(q_{ij})$ 的零化理想是 $(q_{ij})$，故 $d_{A,\boldsymbol v_j}=q_{ij}$；由命题 4.1，$\dim C(\boldsymbol v_j)=\deg q_{ij}=h_{ij}$。

    **结论**：循环分解存在，且各块最小多项式为一次幂。$\square$

## 5. Jordan 标准形及其唯一性

根子空间把不同特征值分开，循环分解把每个根子空间拆成循环块；把循环基按合适次序排列，就得到 Jordan 块。

!!! abstract "定义 5.1（Jordan 块与 Jordan 标准形）"
    对 $\lambda\in F$ 与 $m\ge1$，$m$ 阶矩阵

    $$J_m(\lambda)=\begin{pmatrix}\lambda&1&&\\&\lambda&\ddots&\\&&\ddots&1\\&&&\lambda\end{pmatrix}$$

    （空白处为 $0$）称为 **Jordan 块**（Jordan block）。若 $A$ 相似于若干个 $J_{m_j}(\lambda_j)$ 的直和，则称该直和矩阵为 $A$ 的 **Jordan 标准形**（Jordan canonical form）。

!!! abstract "定理 5.1（Jordan 标准形的存在性）"
    设 $F$ 代数闭，$A\in F^{n\times n}$。则 $A$ 有 Jordan 标准形。

??? note "证明"
    **要证**：存在 $V$ 的一组基使 $A$ 的矩阵为 Jordan 块之直和。

    **已知**：根子空间分解（定理 4.1）与循环分解（定理 4.2）；定理 4.1 中限制算子的极小多项式 $(\lambda-\lambda_i)^{m_i}$；Jordan 块定义。

    **第一步（根子空间上的循环分解）**：由定理 4.1，$V=\bigoplus_iW_{\lambda_i}$，且 $A|_{W_{\lambda_i}}$ 只有特征值 $\lambda_i$、极小多项式为 $(\lambda-\lambda_i)^{m_i}$。对 $A|_{W_{\lambda_i}}$ 用定理 4.2，$W_{\lambda_i}=\bigoplus_jC_{ij}$，$\dim C_{ij}=h_{ij}$，$d_{A|_{C_{ij}}}=(\lambda-\lambda_i)^{h_{ij}}$。设 $\boldsymbol v_{ij}$ 为 $C_{ij}$ 的循环生成元，取基 $\{(A-\lambda_iI)^{h_{ij}-1}\boldsymbol v_{ij},\dots,\boldsymbol v_{ij}\}$，记为 $\boldsymbol u_1,\dots,\boldsymbol u_{h_{ij}}$；令 $N=A-\lambda_iI$，则 $N\boldsymbol u_1=0$、$N\boldsymbol u_r=\boldsymbol u_{r-1}$（$r\ge2$），故 $A|_{C_{ij}}$ 的矩阵为 $J_{h_{ij}}(\lambda_i)$。

    **第二步（拼成整体）**：把所有根子空间的这些基合并成 $V$ 的基，$A$ 的矩阵为各 $J_{h_{ij}}(\lambda_i)$ 的直和。

    **结论**：Jordan 标准形存在。$\square$

!!! abstract "定理 5.2（Jordan 块个数与唯一性）"
    设 $F$ 代数闭，$A\in F^{n\times n}$。对 $\lambda\in F$ 与 $k\ge0$，令 $r_k(\lambda)=\operatorname{rank}(A-\lambda I)^k$（约定 $r_0=n$）。则 $A$ 的 Jordan 标准形中属于 $\lambda$ 的 $k$ 阶 Jordan 块个数为

    $$b_k(\lambda)=r_{k-1}(\lambda)-2r_k(\lambda)+r_{k+1}(\lambda)\qquad(k\ge1).$$

    因此 Jordan 标准形除块的排列次序外唯一；$d_A=\prod_i(\lambda-\lambda_i)^{m_i}$ 中的 $m_i$ 是最大的属于 $\lambda_i$ 的 Jordan 块阶数；$A$ 可对角化当且仅当 $d_A$ 无重根。

??? note "证明"
    **要证**：块数公式、唯一性、极小多项式的指数与最大块阶数一致，以及可对角化判据。

    **已知**：对单个 Jordan 块 $J_m(\mu)$，若 $\mu\ne\lambda$，则 $(J_m(\mu)-\lambda I)^k$ 的秩为 $m$；若 $\mu=\lambda$，则其秩为 $\max\{m-k,0\}$；相似保持秩；直和的秩为各块秩之和。

    **第一步（求和与二阶差分）**：对 Jordan 标准形求和得 $r_k(\lambda)=\sum_{\mu\ne\lambda}m+\sum_{\mu=\lambda,\text{块长 }m_j}\max\{m_j-k,0\}$。前一项在 $r_{k-1}-2r_k+r_{k+1}$ 中贡献 $0$；每个块长 $m_j$ 的 $\lambda$-块贡献 $1$ 当且仅当 $m_j=k$，故该差分恰是 $k$ 阶块数。

    **第二步（唯一性与极小多项式）**：$b_k(\lambda)$ 由各 $r_k(\lambda)$ 唯一决定，故各阶块数唯一，Jordan 标准形除排列外唯一。单个 $J_m(\lambda_i)$ 的极小多项式为 $(\lambda-\lambda_i)^m$；对分块对角矩阵 $B=\operatorname{diag}(B_1,\dots,B_s)$，$f(B)=O$ 当且仅当每个 $f(B_j)=O$，故 $d_B$ 是各 $d_{B_j}$ 的最小公倍式。对 Jordan 标准形应用此式，$A$ 的极小多项式为各特征值最大块阶数对应的幂次之积。

    **第三步（对角化判据）**：$A$ 可对角化当且仅当其 Jordan 标准形没有 $k\ge2$ 的块；由第二步这等价于所有 $m_i=1$，即 $d_A$ 无重根。

    **结论**：公式、唯一性、极小多项式与对角化判据成立。$\square$

!!! abstract "定理 5.3（特征方阵的初等因子与 Jordan 块）"
    设 $F$ 代数闭，$A\in F^{n\times n}$。则 $\lambda I-A$ 的初等因子组恰为 $\{(\lambda-\lambda_i)^{m}\}$，其中 $m$ 遍历 $A$ 的 Jordan 标准形中各 Jordan 块的阶数；因而由 $\lambda I-A$ 的 Smith 标准形可直接读出 Jordan 标准形。

??? note "证明"
    **要证**：$\lambda I-A$ 的初等因子组与 Jordan 块的阶数一致。

    **已知**：相似等价于特征方阵相抵（定理 3.2），初等因子组是相抵不变量（定理 3.1），故可设 $A$ 已是 Jordan 标准形；块对角矩阵的初等因子组是各块初等因子组之并。

    **第一步（单个 Jordan 块）**：$\lambda I_m-J_m(\lambda_0)$ 的对角元为 $\lambda-\lambda_0$、超对角元为 $-1$，其右上角的 $m-1$ 阶子式为 $\pm1$，故 $D_1=\cdots=D_{m-1}=1$，$D_m=\det=(\lambda-\lambda_0)^m$；因此不变因子为 $1,\dots,1,(\lambda-\lambda_0)^m$，初等因子只有 $(\lambda-\lambda_0)^m$。

    **第二步（直和合并）**：Jordan 标准形的特征方阵是各 Jordan 块的特征方阵的直和；块直和的初等因子组是各块初等因子组的不交并，故得到 $\{(\lambda-\lambda_i)^{m}\}$。

    **第三步（读出 Jordan 形）**：每个初等因子 $(\lambda-\lambda_i)^m$ 对应一个 $m$ 阶 Jordan 块 $J_m(\lambda_i)$，把这些块按直和排列即还原 Jordan 标准形；由定理 5.2，其唯一性也一致。

    **结论**：初等因子组与 Jordan 块阶数一致。$\square$

求 Jordan 标准形有两种等价途径。秩方法：先求 $\varphi_A$ 的全部特征值，对每个 $\lambda_i$ 计算 $r_k(\lambda_i)=\operatorname{rank}(A-\lambda_iI)^k$ 直到稳定，再由定理 5.2 得各阶块数并拼出 Jordan 标准形。$\lambda$-矩阵方法：把 $\lambda I-A$ 化为 Smith 标准形，分解不变因子得初等因子，再由定理 5.3 拼出 Jordan 标准形。

## 6. 实方阵的实 Jordan 形

以上在代数闭域上分类；对实方阵，非实特征值成共轭对出现，其 Jordan 块也成对合并。

!!! abstract "定义 6.1（实 Jordan 块）"
    对 $\alpha,\beta\in\mathbb R$ 与 $\beta\ne0$，令 $K(\alpha,\beta)=\begin{pmatrix}\alpha&\beta\\-\beta&\alpha\end{pmatrix}$。$m$ 阶**实 Jordan 块**（real Jordan block）$R_m(\alpha,\beta)$ 是由 $m\times m$ 个 $2\times2$ 块组成的 $2m$ 阶矩阵：对角块为 $K(\alpha,\beta)$，上超对角块为 $I_2$（2 阶单位矩阵），其余块为 $0$。$K(\alpha,\beta)$ 的特征值为 $\alpha\pm i\beta$。

!!! abstract "定理 6.1（实 Jordan 标准形）"
    设 $A\in\mathbb R^{n\times n}$。则 $A$ 实相似于由 $J_m(\lambda)$（$\lambda\in\mathbb R$）与 $R_m(\alpha,\beta)$（$\beta>0$）直和而成的实矩阵；这种标准形除块的排列次序外唯一。

??? note "证明"
    **要证**：实 Jordan 标准形的存在性与唯一性。

    **已知**：复 Jordan 标准形的存在唯一性（定理 5.1、5.2）；$K(\alpha,\beta)$ 在 $\mathbb C$ 上相似于 $\operatorname{diag}(\alpha+i\beta,\alpha-i\beta)$。

    **第一步（实相似与复相似等价）**：若实矩阵 $A,B$ 满足 $B=P^{-1}AP$（$P$ 为可逆复矩阵），写 $P=R+iQ$（$R,Q$ 为实矩阵），则 $A(R+tQ)=(R+tQ)B$，而 $\det(R+tQ)$ 是不恒为零的实系数多项式（在 $t=i$ 处值为 $\det P\ne0$），故存在实数 $t_0$ 使 $S=R+t_0Q$ 可逆，且 $B=S^{-1}AS$。

    **第二步（合并为实块）**：若 $\lambda=\alpha+i\beta$（$\beta\ne0$）的 Jordan 块阶数多重集为 $\{m_j\}$，则由复 Jordan 标准形的唯一性，$\bar\lambda$ 的块阶数多重集也为 $\{m_j\}$。把 $K(\alpha,\beta)$ 的复特征基按上超对角 $I_2$ 的位置排列，即得 $R_{m_j}(\alpha,\beta)$ 在 $\mathbb C$ 上相似于 $\operatorname{diag}(J_{m_j}(\lambda),J_{m_j}(\bar\lambda))$。实特征值对应的 $J_m(\lambda)$ 已是实矩阵。把这些实块直和记为 $B$，则 $B$ 与 $A$ 在 $\mathbb C$ 上相似；由已知的实相似与复相似等价，$A$ 与 $B$ 实相似。

    **第三步（唯一性）**：实相似蕴涵复相似，复 Jordan 标准形的唯一性给出每个复 Jordan 块的重数；每个 $R_m(\alpha,\beta)$ 只产生一对 $J_m(\alpha+i\beta),J_m(\alpha-i\beta)$，取 $\beta>0$ 后它由 $\{\alpha,\beta,m\}$ 唯一确定，故实 Jordan 标准形除排列外唯一。

    **结论**：实 Jordan 标准形存在且唯一。$\square$

## 例题

!!! example "例 1.1（由秩求 Jordan 标准形）"
    设 $A=\begin{pmatrix}2&1&1\\0&2&1\\0&0&2\end{pmatrix}$。求 $A$ 的 Jordan 标准形与极小多项式，并判断 $A$ 是否可对角化。

??? note "解答"
    $\varphi_A(\lambda)=(\lambda-2)^3$，故唯一特征值为 $2$。令 $N=A-2I=\begin{pmatrix}0&1&1\\0&0&1\\0&0&0\end{pmatrix}$，则 $N^2=\begin{pmatrix}0&0&1\\0&0&0\\0&0&0\end{pmatrix}$，$N^3=O$，且 $\operatorname{rank}N=2$、$\operatorname{rank}N^2=1$。由定理 5.2，$b_1=3-2\cdot2+1=0$，$b_2=2-2\cdot1+0=0$，$b_3=1-0+0=1$，故 Jordan 标准形为 $J_3(2)$；其极小多项式为 $(\lambda-2)^3$，所以 $A$ 不可对角化。

!!! example "例 1.2（Smith 标准形求 Jordan 形）"
    设 $A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$。求 $\lambda I-A$ 的 Smith 标准形与 $A$ 的 Jordan 标准形。

??? note "解答"
    $\lambda I-A=\begin{pmatrix}\lambda-1&-1\\0&\lambda-1\end{pmatrix}$。$1$ 阶行列式因子是各元素的最大公因式，故 $D_1=1$；$D_2=\det=(\lambda-1)^2$。不变因子为 $d_1=1$、$d_2=(\lambda-1)^2$，Smith 标准形为 $\operatorname{diag}(1,(\lambda-1)^2)$。初等因子只有 $(\lambda-1)^2$，由定理 5.3，Jordan 标准形为 $J_2(1)$。

## 习题

1. 设 $A\in\mathbb C^{5\times5}$，$\varphi_A(\lambda)=(\lambda-1)^3(\lambda+2)^2$，且 $\operatorname{rank}(A-I)=3$、$\operatorname{rank}(A+2I)=4$。求 $A$ 的极小多项式与 Jordan 标准形。
2. 设 $A\in\mathbb R^{4\times4}$ 的特征多项式为 $(\lambda^2+1)^2$。证明 $A$ 实相似于 $R_2(0,1)$ 或 $\operatorname{diag}(R_1(0,1),R_1(0,1))$ 之一，并说明两者的极小多项式有何不同。

??? note "习题答案"
    **1.** 其他特征值 $-2$ 的根子空间为二维，其上 $A-I$ 可逆；由 $\operatorname{rank}(A-I)=3$ 得 $\lambda=1$ 的根子空间上 $A-I$ 的秩为 $1$，故 $\lambda=1$ 有两个 Jordan 块。因代数重数为 $3$，这两块为 $J_2(1)\oplus J_1(1)$。同理 $\operatorname{rank}(A+2I)=4$ 得 $\lambda=-2$ 的根子空间上 $A+2I$ 的秩为 $1$，故该二维根子空间只有一个 $J_2(-2)$。因此 Jordan 标准形为 $\operatorname{diag}(J_2(1),J_1(1),J_2(-2))$，极小多项式为 $(\lambda-1)^2(\lambda+2)^2$。

    **2.** 在 $\mathbb C$ 上特征值为 $i,-i$ 各二重，Jordan 标准形只能是 $\operatorname{diag}(J_2(i),J_2(-i))$ 或 $\operatorname{diag}(i,i,-i,-i)$。第一种情形对应实块 $R_2(0,1)$，其极小多项式为 $(\lambda^2+1)^2$；第二种情形对应两个 $R_1(0,1)$ 的直和，其极小多项式为 $\lambda^2+1$。两者正是所有可能，故结论成立。

## 相关页面

- 先修：[向量空间与基](axler-vector-spaces.md)、[线性映射与矩阵](axler-linear-maps.md)、[线性变换、基变换与对偶空间](linear-transformations-matrix.md)、[特征值与上三角化](axler-eigenvalues.md)、[体积、可逆性与特征多项式](axler-determinant-volume.md)、[多项式与代数基础](polynomials-basics.md)、[模与代数结构](roman-modules.md)
- 后续：[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md)、[正交矩阵与 QR 分解](orthogonal-matrix-qr.md)
- 术语：[术语表（中英对照）](../../appendix/glossary.md)
