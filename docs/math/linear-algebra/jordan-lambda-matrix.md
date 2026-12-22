# λ-矩阵、最小多项式与 Jordan 标准形

设 $A$ 是数域 $F$ 上的 $n$ 阶方阵，特征多项式 $\varphi_A(\lambda)=\det(\lambda I-A)$ 的零点给出全部特征值。Cayley–Hamilton 定理说明 $\varphi_A$ 还是一个零化多项式，而次数最小的首一零化多项式——极小多项式——在相似变换下不变，并决定 Jordan 块的最大尺寸。本页由特征多项式与极小多项式出发，用 $\lambda$-矩阵的 Smith 标准形刻画相似，再证明根子空间与循环子空间分解，得到 Jordan 标准形的存在唯一性与实相似标准形。

!!! tip "前置与后续"
    前置：[向量空间与基](axler-vector-spaces.md)与[线性映射与矩阵](axler-linear-maps.md)（基、矩阵表示）、[特征值与上三角化](axler-eigenvalues.md)（特征值、上三角化与极小多项式的存在唯一性）、[体积、可逆性与特征多项式](axler-determinant-volume.md)（特征多项式的行列式定义）、[多项式与代数基础](polynomials-basics.md)（最大公因式与唯一析因）、[模与代数结构](roman-modules.md)（主理想整环上有限生成模的结构定理）。后续：Jordan 形与特征值的数值计算见[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md)，实 Schur 形式见[正交矩阵与 QR 分解](orthogonal-matrix-qr.md)。

## 1. 特征多项式与 Cayley–Hamilton 定理

相似变换不改变特征多项式，也不改变关于 $A$ 的多项式关系；因此多项式恒等式总可以先在三角矩阵上验证。最先把特征多项式变成算子恒等式的是 Cayley–Hamilton 定理。

!!! abstract "定义 1.1（特征多项式与重数）"
    设 $A\in F^{n\times n}$。多项式 $\varphi_A(\lambda)=\det(\lambda I-A)$ 称为 $A$ 的**特征多项式**；它在 $F$ 的代数闭包中的根 $\lambda_i$ 是特征值，根的重数 $e_i$ 称为**代数重数**，$n-\operatorname{rank}(\lambda_iI-A)$ 称为**几何重数**。$\varphi_A$ 是首一 $n$ 次多项式，$\varphi_A(0)=(-1)^n\det A$，$\lambda^{n-1}$ 的系数为 $-\operatorname{tr}A$。

特征多项式包含迹与行列式，但两个矩阵有相同的特征多项式未必相似；后面会看到，缺少的信息正藏在 Jordan 块的结构中。

!!! abstract "定理 1.1（Cayley–Hamilton 定理）"
    设 $A\in F^{n\times n}$，则 $\varphi_A(A)=O$。

??? note "证明"
    **要证**：$\varphi_A(A)=O$。

    **已知**：在 $F$ 的代数闭包上，$A$ 可上三角化：存在可逆矩阵 $P$ 使 $B=P^{-1}AP$ 为上三角矩阵，对角元为 $\lambda_1,\dots,\lambda_n$（[特征值与上三角化](axler-eigenvalues.md)定理 5.2、推论 5.1）；相似保持多项式关系，$f(A)=Pf(B)P^{-1}$。

    **第一步（乘积消去三角矩阵）**：记 $U_k=\operatorname{span}(\boldsymbol e_1,\dots,\boldsymbol e_k)$。由上三角性 $B\boldsymbol e_j\in U_j$ 且 $(B-\lambda_jI)\boldsymbol e_j\in U_{j-1}$。对 $k$ 归纳：$k=1$ 时 $(B-\lambda_1I)\boldsymbol e_1=0$；设 $Q_{k-1}=(B-\lambda_1I)\cdots(B-\lambda_{k-1}I)$ 在 $U_{k-1}$ 上为零，则对 $w=u+c\boldsymbol e_k\in U_k$（$u\in U_{k-1}$），$(B-\lambda_kI)w\in U_{k-1}$，且各因子交换，故 $Q_{k-1}(B-\lambda_kI)w=0$，即 $Q_k=(B-\lambda_1I)\cdots(B-\lambda_kI)$ 在 $U_k$ 上为零。

    **第二步（取 $k=n$）**：$Q_n=\varphi_B(B)=O$；由相似性 $\varphi_A(A)=P\varphi_A(B)P^{-1}=O$。

    **结论**：Cayley–Hamilton 定理成立。$\square$

## 2. 最小多项式与零化多项式

特征多项式是一个零化多项式，但次数不是最小的；例如数量矩阵 $\lambda_0I$ 的极小多项式是一次式 $\lambda-\lambda_0$。最小多项式在相似下不变，它比特征多项式更精确地记录算子在各特征值上的“最长链”。

!!! abstract "定义 2.1（零化多项式与极小多项式）"
    $f\in F[\lambda]$ 称为 $A$ 的**零化多项式**，若 $f(A)=O$。次数最小的首一零化多项式称为 $A$ 的**极小多项式**（minimal polynomial），记作 $d_A$；其存在唯一性见[特征值与上三角化](axler-eigenvalues.md)定理 4.1。

!!! abstract "定理 2.1（零化多项式的整除刻画）"
    设 $q\in F[\lambda]$，则 $q(A)=O$ 当且仅当 $d_A\mid q$。特别地，$d_A\mid\varphi_A$，且 $d_A$ 与 $\varphi_A$ 在代数闭包中有相同的根集；并且 $\varphi_A\mid d_A^n$。

??? note "证明"
    **要证**：整除刻画、两个多项式的整除与根的关系。

    **已知**：$d_A$ 是次数最小的首一零化多项式；带余除法；Cayley–Hamilton 定理；特征值即 $\varphi_A$ 的根，也即 $d_A$ 的根（[特征值与上三角化](axler-eigenvalues.md)定理 4.2）。

    **第一步（整除刻画）**：若 $q=d_As$，则 $q(A)=0$。反之写 $q=d_As+r$，$\deg r<\deg d_A$，则 $r(A)=0$；若 $r\ne0$，除以其首项系数便得到次数更小的首一零化多项式，矛盾，故 $r=0$。

    **第二步（整除关系、同根与次数上界）**：由 Cayley–Hamilton 定理 $\varphi_A(A)=0$，用第一步得 $d_A\mid\varphi_A$。设 $A\boldsymbol v=\lambda\boldsymbol v$（$\boldsymbol v\ne0$），则 $d_A(A)\boldsymbol v=d_A(\lambda)\boldsymbol v=0$，故每个特征值都是 $d_A$ 的根；反之 $d_A$ 的根是特征值（[特征值与上三角化](axler-eigenvalues.md)定理 4.2），故根集相同。再在代数闭包中写 $\varphi_A=\prod_{i=1}^t(\lambda-\lambda_i)^{e_i}$，其中 $\sum e_i=n$；每个 $\lambda_i$ 都是 $d_A$ 的根，故 $d_A^n$ 含因子 $(\lambda-\lambda_i)^n$，而 $e_i\le n$，因此 $\varphi_A\mid d_A^n$。

    **结论**：两条整除关系与同根性成立。$\square$

!!! abstract "定理 2.2（分块对角与相似不变性）"
    设 $A=\operatorname{diag}(A_1,\dots,A_s)$，则 $d_A=\operatorname{lcm}(d_{A_1},\dots,d_{A_s})$。特别地，相似矩阵有相同的极小多项式。

??? note "证明"
    **要证**：$d_A=\operatorname{lcm}(d_{A_1},\dots,d_{A_s})$，且相似矩阵有相同的极小多项式。

    **已知**：$A=\operatorname{diag}(A_1,\dots,A_s)$；极小多项式的定义。

    **第一步（分块对角）**：对多项式 $f$ 有 $f(A)=\operatorname{diag}(f(A_1),\dots,f(A_s))$，故 $f$ 零化 $A$ 当且仅当它零化每个 $A_j$，即每个 $d_{A_j}\mid f$。

    **第二步（取最小公倍式）**：满足「每个 $d_{A_j}\mid f$」的最小次数首一多项式正是 $\operatorname{lcm}(d_{A_1},\dots,d_{A_s})$。

    **第三步（相似不变性）**：$f(P^{-1}AP)=P^{-1}f(A)P$，故 $f(A)=0$ 当且仅当 $f(P^{-1}AP)=0$，两者有相同的极小多项式。

    **结论**：$d_A=\operatorname{lcm}(d_{A_1},\dots,d_{A_s})$，极小多项式是相似不变量。$\square$

在代数闭包上写 $d_A=\prod_{i=1}^t(\lambda-\lambda_i)^{m_i}$，则 $1\le m_i\le e_i$。第 5 节的定理 5.2 将证明 $m_i$ 恰是 $A$ 的 Jordan 标准形中属于 $\lambda_i$ 的**最大** Jordan 块的阶数；因此 $d_A$ 控制每一个特征值上的最长 Jordan 链，而 $A$ 可对角化当且仅当所有 $m_i=1$，即 $d_A$ 无重根（定理 4.2 之后给出这一等价性）。

## 3. λ-矩阵与 Smith 标准形

相似要求同一个常数矩阵 $P$ 同时作左右变换，而 $\lambda I-A$ 的相抵允许左右乘不同的可逆 $\lambda$-矩阵。在 $F[\lambda]$ 上，每个矩阵都有唯一的 Smith 标准形，它把相抵分类化为初等因子组的分类。

!!! abstract "定义 3.1（λ-矩阵、秩与相抵）"
    元素属于 $F[\lambda]$ 的 $m\times n$ 矩阵称为 $\lambda$-矩阵；其**秩**是最高阶非零子式的阶数。若存在可逆 $\lambda$-矩阵 $P(\lambda),Q(\lambda)$ 使 $B(\lambda)=P(\lambda)A(\lambda)Q(\lambda)$，称 $A(\lambda)$ 与 $B(\lambda)$ **相抵**。可逆 $\lambda$-方阵恰是行列式为非零常数的方阵；初等 $\lambda$-变换（交换两行或列、乘非零常数、把一行或列的非零多项式倍加到另一行或列）生成相抵。

!!! abstract "定义 3.2（行列式因子、不变因子与初等因子）"
    设 $\operatorname{rank}A(\lambda)=r$。对 $1\le k\le r$，令 $D_k(\lambda)$ 为 $A(\lambda)$ 的全部 $k$ 阶非零子式的首一最大公因式（若不存在非零 $k$ 阶子式则约定 $D_k=0$），称为**行列式因子**。令 $d_k=D_k/D_{k-1}$（$D_0=1$），称为**不变因子**，满足 $d_1\mid d_2\mid\cdots\mid d_r$。在代数闭域上把各 $d_k$ 分解为一次因式之积，所有出现的 $(\lambda-\lambda_i)^m$ 按重数计构成**初等因子组**。

!!! abstract "定理 3.1（Smith 标准形）"
    设 $\lambda$-矩阵 $A(\lambda)$ 的秩为 $r$。则 $A(\lambda)$ 相抵于唯一的标准形

    $$\operatorname{diag}(d_1(\lambda),\dots,d_r(\lambda),0,\dots,0),$$

    其中 $d_k$ 是 $A$ 的不变因子。两个同型 $\lambda$-矩阵相抵当且仅当它们有相同的行列式因子，也当且仅当它们有相同的不变因子。

??? note "证明"
    **要证**：Smith 标准形的存在与唯一性，以及相抵判据。

    **已知**：$F[\lambda]$ 是主理想整环，有多项式带余除法；初等变换不改变各阶子式的最大公因式（子式在相抵下按 Binet–Cauchy 公式作线性组合）。

    **第一步（对角化并整理整除链）**：若 $A\ne0$，取次数最小的非零元素，经交换置于 $(1,1)$；用带余除法消去第一行与第一列的其他元素，每次把余式放到 $(1,1)$ 使次数严格下降；重复后 $(1,1)$ 元整除矩阵的全部元素，再用初等变换清空第一行与第一列，得到 $\operatorname{diag}(a_1,A_1)$。对 $A_1$ 归纳即得对角形。若相邻对角元 $a_i\nmid a_{i+1}$，对二阶块 $\operatorname{diag}(a_i,a_{i+1})$ 作带余除法会产生次数更小的非零元素，回到上述步骤；反复后可使 $d_1\mid\cdots\mid d_r$。

    **第二步（唯一性）**：若 $A$ 相抵于 $\operatorname{diag}(d_1,\dots,d_r,0,\dots,0)$，则该对角矩阵的 $k$ 阶行列式因子正是 $d_1\cdots d_k$，故 $d_k=D_k/D_{k-1}$ 由 $A$ 的行列式因子唯一确定；而行列式因子在相抵下不变（第一步已知）。因此标准形唯一，且相抵类由不变因子完全刻画。

    **结论**：存在性、唯一性与相抵判据成立。$\square$

!!! abstract "定理 3.2（特征方阵相抵与相似）"
    设 $A,B\in F^{n\times n}$。则 $A$ 与 $B$ 相似当且仅当特征方阵 $\lambda I-A$ 与 $\lambda I-B$ 在 $F[\lambda]$ 上相抵。

??? note "证明"
    **要证**：相似当且仅当特征方阵在 $F[\lambda]$ 上相抵。

    **已知**：$F[\lambda]$ 是主理想整环；$A,B$ 分别给出 $F^n$ 上的 $F[\lambda]$-模结构 $\lambda\cdot\boldsymbol v=A\boldsymbol v$、$\lambda\cdot\boldsymbol v=B\boldsymbol v$；两特征方阵相抵即存在可逆 $\lambda$-矩阵 $P,Q$ 使 $\lambda I-B=P(\lambda)(\lambda I-A)Q(\lambda)$。

    **第一步（相似给出相抵）**：若 $B=P^{-1}AP$ 且 $P$ 为可逆常数矩阵，则 $\lambda I-B=P^{-1}(\lambda I-A)P$，而 $P$ 也是可逆 $\lambda$-矩阵，故两特征方阵相抵。

    **第二步（特征方阵的商模）**：令 $M_A=F[\lambda]^n/(\lambda I-A)F[\lambda]^n$。特征方阵 $\lambda I-A$ 正是这个商模的表示矩阵（$\lambda$ 的作用为 $A$）；具体地，记商模中标准基的像仍为 $\boldsymbol e_j$，则 $\lambda\boldsymbol e_j=\sum_iA_{ij}\boldsymbol e_i$，把 $\boldsymbol e_j$ 映到 $F^n$ 的标准基，得到 $F[\lambda]$-模同构 $M_A\cong F^n$（$\lambda$ 作用为 $A$）。同理 $M_B\cong F^n$（$\lambda$ 作用为 $B$）。由 $\lambda I-B=P(\lambda)(\lambda I-A)Q(\lambda)$ 及 $Q$ 可逆，$P$ 把 $(\lambda I-A)F[\lambda]^n$ 映满 $(\lambda I-B)F[\lambda]^n$，故诱导商模同构 $M_A\to M_B$。

    **第三步（模同构给出相似）**：把 $M_A\cong F^n$、$P$ 诱导的商模同构 $M_A\to M_B$ 与 $M_B\cong F^n$ 复合，得 $F[\lambda]$-模同构 $S:F^n\to F^n$（源上 $\lambda$ 作用为 $A$，目标上为 $B$）。$S$ 是 $F$-线性可逆映射且 $S(A\boldsymbol v)=B(S\boldsymbol v)$，即 $SA=BS$，故 $B=SAS^{-1}$，$A$ 与 $B$ 相似。

    **结论**：$A$ 与 $B$ 相似当且仅当特征方阵在 $F[\lambda]$ 上相抵。$\square$

## 4. 根子空间与循环子空间分解

定理 3.2 把相似问题转化为特征方阵的相抵分类；接下来把初等因子还原成不变子空间。根子空间分离不同特征值，循环子空间把同一特征值的部分拆成 Jordan 块的基本单元。

!!! abstract "定义 4.1（根子空间、循环子空间与向量极小多项式）"
    设 $A\in F^{n\times n}$，$\lambda\in F$。子空间 $W_\lambda=\bigcup_{k\ge1}\ker(A-\lambda I)^k$ 称为属于 $\lambda$ 的**根子空间**，其元素称为**根向量**。对 $\boldsymbol v\in V$，$C(\boldsymbol v)=\operatorname{span}\{\boldsymbol v,A\boldsymbol v,A^2\boldsymbol v,\dots\}$ 称为由 $\boldsymbol v$ 生成的**循环子空间**。使 $f(A)\boldsymbol v=0$ 的最低次首一多项式记为 $d_{A,\boldsymbol v}$，称为 $\boldsymbol v$ 的**极小多项式**。

!!! abstract "定理 4.1（互素零化多项式的核分解）"
    设 $p,q\in F[\lambda]$ 互素，且 $p(A)q(A)=O$。则 $V=\ker p(A)\oplus\ker q(A)$。

??? note "证明"
    **要证**：$V$ 是 $\ker p(A)$ 与 $\ker q(A)$ 的直和。

    **已知**：由 Bézout 等式存在 $u,v\in F[\lambda]$ 使 $up+vq=1$；$p(A)q(A)=O$。

    **第一步（分解与交为零）**：对任意 $\boldsymbol x\in V$，$\boldsymbol x=u(A)p(A)\boldsymbol x+v(A)q(A)\boldsymbol x$；由 $p(A)q(A)=0$，第一项属于 $\ker q(A)$，第二项属于 $\ker p(A)$，故两核之和为 $V$。若 $\boldsymbol x\in\ker p(A)\cap\ker q(A)$，则 $\boldsymbol x=u(A)p(A)\boldsymbol x+v(A)q(A)\boldsymbol x=0$。

    **结论**：$V=\ker p(A)\oplus\ker q(A)$。$\square$

!!! abstract "定理 4.2（根子空间分解与限制算子）"
    设 $F$ 代数闭，$A\in F^{n\times n}$ 的不同特征值为 $\lambda_1,\dots,\lambda_t$，代数重数为 $e_1,\dots,e_t$，并设 $d_A=\prod_{i=1}^t(\lambda-\lambda_i)^{m_i}$。则

    $$V=W_{\lambda_1}\oplus\cdots\oplus W_{\lambda_t},\qquad \dim W_{\lambda_i}=e_i,$$

    且 $A|_{W_{\lambda_i}}$ 的最小多项式为 $(\lambda-\lambda_i)^{m_i}$、特征多项式为 $(\lambda-\lambda_i)^{e_i}$。

??? note "证明"
    **要证**：直和分解、各根子空间的维数与限制算子的特征、极小多项式。

    **已知**：$d_A(A)=0$，$p_i=(\lambda-\lambda_i)^{m_i}$ 两两互素，$\varphi_A=\prod_i(\lambda-\lambda_i)^{e_i}$；定理 4.1；$\ker p_i(A)\subseteq W_{\lambda_i}$。

    **第一步（核分解）**：反复用定理 4.1 得 $V=\bigoplus_i\ker p_i(A)$。

    **第二步（核就是根子空间）**：若 $\boldsymbol x\in\ker p_i(A)$，则 $(A-\lambda_iI)^{m_i}\boldsymbol x=0$，故 $\boldsymbol x\in W_{\lambda_i}$。反之若 $(A-\lambda_iI)^k\boldsymbol x=0$，写 $\boldsymbol x=\sum_j\boldsymbol x_j$，$\boldsymbol x_j\in\ker p_j(A)$；对 $j\ne i$，$A-\lambda_iI$ 在 $\ker p_j(A)$ 上可逆（因 $(A-\lambda_jI)^{m_j}=0$ 且 $\lambda_i\ne\lambda_j$），故 $(A-\lambda_iI)^k\boldsymbol x_j=0$ 给出 $\boldsymbol x_j=0$，于是 $\boldsymbol x\in\ker p_i(A)$。故 $W_{\lambda_i}=\ker p_i(A)$。

    **第三步（限制的极小多项式与维数）**：令 $A_i=A|_{W_{\lambda_i}}$。$p_i(A_i)=0$，故 $d_{A_i}=(\lambda-\lambda_i)^{r_i}$ 且 $r_i\le m_i$；若某个 $r_i<m_i$，把 $d_A$ 中的 $p_i$ 换成 $(\lambda-\lambda_i)^{r_i}$ 所得多项式在每个直和分量上为零，次数却更小，与 $d_A$ 的极小性矛盾，故 $r_i=m_i$。又 $A_i$ 只有特征值 $\lambda_i$，故 $\varphi_{A_i}=(\lambda-\lambda_i)^{\dim W_{\lambda_i}}$；由 $\varphi_A=\prod_i\varphi_{A_i}$ 比较 $(\lambda-\lambda_i)$ 的指数得 $\dim W_{\lambda_i}=e_i$。

    **结论**：分解、维数与限制性质成立。$\square$

由定理 4.2，$A$ 可对角化当且仅当每个根子空间都是其特征子空间，等价于所有 $m_i=1$，即 $d_A$ 在代数闭包上无重根。这也补上了第 2 节留下的双向结论。

!!! abstract "命题 4.1（循环子空间的基）"
    设 $\boldsymbol v\ne0$，$d_{A,\boldsymbol v}$ 的次数为 $k$。则 $\boldsymbol v,A\boldsymbol v,\dots,A^{k-1}\boldsymbol v$ 线性无关，且 $C(\boldsymbol v)=\operatorname{span}\{\boldsymbol v,\dots,A^{k-1}\boldsymbol v\}$、$\dim C(\boldsymbol v)=k$。若 $d_{A,\boldsymbol v}(\lambda)=\lambda^k+a_{k-1}\lambda^{k-1}+\cdots+a_0$，则 $A|_{C(\boldsymbol v)}$ 在这组基下的矩阵为

    $$\begin{pmatrix}0&0&\cdots&0&-a_0\\1&0&\cdots&0&-a_1\\0&1&\cdots&0&-a_2\\\vdots&&\ddots&&\vdots\\0&0&\cdots&1&-a_{k-1}\end{pmatrix}.$$

??? note "证明"
    **要证**：线性无关、张成循环子空间与矩阵形式。

    **已知**：$d_{A,\boldsymbol v}$ 是零化 $\boldsymbol v$ 的最低次首一多项式，次数为 $k$。

    **第一步（线性无关）**：若 $\sum_{i=0}^{k-1}c_iA^i\boldsymbol v=0$ 且系数不全为零，则 $\sum c_i\lambda^i$ 是零化 $\boldsymbol v$ 且次数小于 $k$ 的多项式，矛盾。

    **第二步（张成与矩阵）**：由 $d_{A,\boldsymbol v}(A)\boldsymbol v=0$ 得 $A^k\boldsymbol v=-\sum_{i=0}^{k-1}a_iA^i\boldsymbol v$，两边再作用 $A$ 并归纳知所有 $A^m\boldsymbol v$ 都在前 $k$ 个向量的张成中；对 $j<k-1$ 有 $A(A^j\boldsymbol v)=A^{j+1}\boldsymbol v$，最后一条基向量的像是 $A^k\boldsymbol v$，正好给出所给矩阵的各列。

    **结论**：命题成立。$\square$

!!! abstract "定理 4.3（循环分解）"
    设 $F$ 代数闭，$A\in F^{n\times n}$。则存在循环子空间 $C_1,\dots,C_s$ 使 $V=C_1\oplus\cdots\oplus C_s$，且 $A|_{C_j}$ 的最小多项式为某个 $(\lambda-\lambda_{i(j)})^{m_j}$；各指数 $m_j$ 的多重集由 $A$ 唯一确定，因而 $d_A$ 是这些最小多项式的最小公倍式。

??? note "证明"
    **要证**：循环直和分解、各块最小多项式为一次幂、指数多重集唯一。

    **已知**：把 $V$ 通过 $\lambda\cdot\boldsymbol v=A\boldsymbol v$ 看作 $F[\lambda]$-模，它被非零多项式 $d_A$ 零化，故是有限生成挠模；$F[\lambda]$ 是主理想整环；[模与代数结构](roman-modules.md)定理 5.3（PID 上有限生成模的结构定理）；循环子模 $F[\lambda]\boldsymbol v$ 正是 $C(\boldsymbol v)$。

    **第一步（结构定理）**：由结构定理，$V\cong\bigoplus_j F[\lambda]/(q_j)$，其中每个 $q_j$ 是准素因子 $(\lambda-\lambda_i)^{m_j}$，每个直和项由 $1+(q_j)$ 生成，是循环子模。

    **第二步（回到线性空间）**：取直和项生成元对应的向量 $\boldsymbol v_j$，则该直和项就是 $C(\boldsymbol v_j)$。在 $F[\lambda]$-模中 $1+(q_j)$ 的零化理想是 $(q_j)$，故 $d_{A,\boldsymbol v_j}=q_j$；由命题 4.1，$\dim C(\boldsymbol v_j)=\deg q_j=m_j$，且 $\{\boldsymbol v_j,A\boldsymbol v_j,\dots,A^{m_j-1}\boldsymbol v_j\}$ 是它的基。

    **第三步（唯一性）**：PID 上有限生成模的结构定理中，各准素直和项 $F[\lambda]/((\lambda-\lambda_i)^{m_{ij}})$ 的指数 $m_{ij}$ 及其重数由模同构类唯一确定，故 $A$ 的循环块阶数多重集唯一；$d_A$ 作为各块最小多项式的最小公倍式，其第 $i$ 个指数就是该特征值的最大块阶数。

    **结论**：循环分解存在、块的极小多项式为一次幂且指数多重集唯一。$\square$

## 5. Jordan 标准形及其唯一性

根子空间把不同特征值分开，循环分解把每个根子空间拆成循环块；把循环基排列成合适的次序，就得到 Jordan 块。

!!! abstract "定义 5.1（Jordan 块与 Jordan 标准形）"
    对 $\lambda\in F$ 与 $m\ge1$，$m$ 阶矩阵

    $$J_m(\lambda)=\begin{pmatrix}\lambda&1&&\\&\lambda&\ddots&\\&&\ddots&1\\&&&\lambda\end{pmatrix}$$

    （空白处为 $0$）称为 **Jordan 块**。若 $A$ 相似于若干个 $J_{m_j}(\lambda_j)$ 的直和，则称该直和矩阵为 $A$ 的 **Jordan 标准形**（Jordan canonical form）。

!!! abstract "定理 5.1（Jordan 标准形的存在性）"
    设 $F$ 代数闭，$A\in F^{n\times n}$。则 $A$ 有 Jordan 标准形。

??? note "证明"
    **要证**：存在 $V$ 的一组基使 $A$ 的矩阵为 Jordan 块之直和。

    **已知**：根子空间分解（定理 4.2）与循环分解（定理 4.3），以及定理 4.2 中限制算子的极小多项式 $(\lambda-\lambda_i)^{m_i}$；Jordan 块定义。

    **第一步（根子空间上的循环分解）**：由定理 4.2，$V=\bigoplus_iW_{\lambda_i}$，且 $W_{\lambda_i}$ 上 $A-\lambda_iI$ 幂零。由定理 4.3，$W_{\lambda_i}=\bigoplus_jC_{ij}$，每个 $C_{ij}$ 的维数为 $m_{ij}$，$d_{A|_{C_{ij}}}=(\lambda-\lambda_i)^{m_{ij}}$。取反序基 $\{(A-\lambda_iI)^{m_{ij}-1}\boldsymbol v_{ij},\dots,(A-\lambda_iI)\boldsymbol v_{ij},\boldsymbol v_{ij}\}$，$A-\lambda_iI$ 的矩阵超对角线全为 $1$、其余为 $0$，故 $A$ 的矩阵为 $J_{m_{ij}}(\lambda_i)$。

    **第二步（拼成整体）**：把所有根子空间的基合并成 $V$ 的基，$A$ 的矩阵为各 $J_{m_{ij}}(\lambda_i)$ 的直和。

    **结论**：Jordan 标准形存在。$\square$

!!! abstract "定理 5.2（Jordan 块个数与唯一性）"
    设 $F$ 代数闭，$A\in F^{n\times n}$。对 $\lambda\in F$ 与 $k\ge0$，令 $r_k(\lambda)=\operatorname{rank}(A-\lambda I)^k$（约定 $r_0=n$）。则 $A$ 的 Jordan 标准形中属于 $\lambda$ 的 $k$ 阶 Jordan 块个数为

    $$b_k(\lambda)=r_{k-1}(\lambda)-2r_k(\lambda)+r_{k+1}(\lambda)\qquad(k\ge1).$$

    因此 Jordan 标准形除 Jordan 块的排列次序外唯一；$d_A=\prod_i(\lambda-\lambda_i)^{m_i}$ 中的 $m_i$ 是最大的属于 $\lambda_i$ 的 Jordan 块阶数；$A$ 可对角化当且仅当 $d_A$ 无重根（即所有 Jordan 块均为一阶）。

??? note "证明"
    **要证**：块数公式、唯一性、极小多项式与最大块阶数的关系。

    **已知**：对单个 Jordan 块 $J_m(\mu)$，$\operatorname{rank}(J_m(\mu)-\lambda I)^k=m$（$\mu\ne\lambda$），而 $\mu=\lambda$ 时为 $\max\{m-k,0\}$；直和的秩等于各块秩之和；相似保持每个秩。

    **第一步（求和与二阶差分）**：对 Jordan 标准形求和得 $r_k(\lambda)=\sum_{\mu\ne\lambda}m+\sum_{\mu=\lambda,\text{块长 }m_j}\max\{m_j-k,0\}$。前一项在 $r_{k-1}-2r_k+r_{k+1}$ 中为 $m-2m+m=0$；每个块长为 $m_j$ 的 $\lambda$-块贡献 1 当且仅当 $m_j=k$，故该差分恰是 $k$ 阶块数。

    **第二步（唯一性与极小多项式）**：$b_k(\lambda)$ 由 $A$ 的秩唯一决定，故各阶块数唯一，Jordan 标准形除排列外唯一；单个 $J_m(\lambda_i)$ 的极小多项式为 $(\lambda-\lambda_i)^m$，互异特征值的块之间极小多项式互素，由定理 2.2 的直和公式，$A$ 的极小多项式为各特征值最大块阶数对应的幂次之积。

    **结论**：公式、唯一性与对角化判据成立。$\square$

!!! abstract "定理 5.3（特征方阵的初等因子与 Jordan 块）"
    设 $F$ 代数闭，$A\in F^{n\times n}$。则 $\lambda I-A$ 的初等因子组恰为 $\{(\lambda-\lambda_i)^{m}\}$，其中 $m$ 遍历 $A$ 的 Jordan 标准形中各 Jordan 块的阶数；因而由 $\lambda I-A$ 的 Smith 标准形可直接读出 Jordan 标准形。

??? note "证明"
    **要证**：$\lambda I-A$ 的初等因子组与 Jordan 块的阶数一致。

    **已知**：相似等价于特征方阵相抵（定理 3.2），初等因子组是相抵不变量（定理 3.1），故可设 $A$ 已是 Jordan 标准形；块对角矩阵的初等因子组是各块初等因子组之并。

    **第一步（单个 Jordan 块）**：$\lambda I_m-J_m(\lambda_0)$ 的对角元为 $\lambda-\lambda_0$、超对角元为 $-1$，其右上角的 $m-1$ 阶子式为 $\pm1$，故 $D_1=\cdots=D_{m-1}=1$，而 $D_m=\det=(\lambda-\lambda_0)^m$；因此不变因子为 $1,\dots,1,(\lambda-\lambda_0)^m$，初等因子只有 $(\lambda-\lambda_0)^m$。

    **第二步（直和合并）**：Jordan 标准形的特征方阵是各 Jordan 块的特征方阵的直和；块直和的初等因子组是各块初等因子组的不交并，故共得到 $\{(\lambda-\lambda_i)^{m}\}$。

    **第三步（读出 Jordan 形）**：每个初等因子 $(\lambda-\lambda_i)^m$ 对应一个 $m$ 阶 Jordan 块 $J_m(\lambda_i)$，把这些块按直和排列即还原 Jordan 标准形；由定理 5.2，其唯一性也一致。

    **结论**：命题成立。$\square$

求法有两种等价途径。秩方法：先求 $\varphi_A$ 的全部特征值，对每个 $\lambda_i$ 计算 $r_k(\lambda_i)=\operatorname{rank}(A-\lambda_iI)^k$ 直到 $r_k$ 稳定，再由 $b_k(\lambda_i)$ 得到各阶块数并拼出 Jordan 标准形。$\lambda$-矩阵方法：对 $\lambda I-A$ 作初等 $\lambda$-变换化为 Smith 标准形，分解不变因子得初等因子，再由定理 5.3 拼出 Jordan 标准形；过渡矩阵可由串起循环基或由 $P(\lambda)(\lambda I-A)Q(\lambda)=\lambda I-J$ 求得。

## 6. 实方阵的实相似

以上 Jordan 标准形在复数域上存在；对实方阵，非实特征值成共轭对出现，它们的 Jordan 块也必须成对合并成实矩阵块。先说明实相似与复相似实际上等价。

!!! abstract "定理 6.1（实相似与复相似等价）"
    设 $A,B\in\mathbb R^{n\times n}$。则 $A$ 与 $B$ 在 $\mathbb R$ 上相似当且仅当它们作为复矩阵相似。

??? note "证明"
    **要证**：复相似蕴涵实相似（反之显然）。

    **已知**：存在可逆复矩阵 $P$ 使 $B=P^{-1}AP$；写 $P=R+iQ$，其中 $R,Q$ 为实矩阵，$A,B$ 为实矩阵。

    **第一步（比较实虚部并取实组合）**：由 $PB=AP$ 得 $(R+iQ)B=A(R+iQ)$，故 $RB=AR$ 且 $QB=AQ$。对任意实数 $t$，$A(R+tQ)=(R+tQ)B$。多项式 $f(t)=\det(R+tQ)$ 是实系数多项式，且 $f(i)=\det(R+iQ)=\det P\ne0$，故 $f$ 不恒为零，从而存在实数 $t_0$ 使 $f(t_0)\ne0$。令 $S=R+t_0Q$，则 $S$ 为实可逆矩阵且 $B=S^{-1}AS$。

    **结论**：实相似与复相似等价。$\square$

!!! abstract "定义 6.1（实 Jordan 块）"
    对 $\alpha,\beta\in\mathbb R$ 与 $\beta\ne0$，令 $K(\alpha,\beta)=\begin{pmatrix}\alpha&\beta\\-\beta&\alpha\end{pmatrix}$。$m$ 阶实 Jordan 块 $R_m(\alpha,\beta)$ 是由 $m\times m$ 个 $2\times2$ 块组成的 $2m$ 阶矩阵：对角块为 $K(\alpha,\beta)$，上超对角块为 $I_2$，其余块为 $0$。$K(\alpha,\beta)$ 的特征值为 $\alpha\pm i\beta$。

!!! abstract "定理 6.2（实 Jordan 标准形）"
    设 $A\in\mathbb R^{n\times n}$。则 $A$ 实相似于由 $J_m(\lambda)$（$\lambda\in\mathbb R$）与 $R_m(\alpha,\beta)$（$\beta>0$）直和而成的实矩阵；这种标准形除块的排列次序外唯一。

??? note "证明"
    **要证**：实 Jordan 标准形的存在性与唯一性。

    **已知**：复 Jordan 标准形的存在唯一性（定理 5.1、5.2）；实相似与复相似等价（定理 6.1）；实方阵的复共轭仍是自身，故复 Jordan 标准形共轭后仍为自身的 Jordan 标准形；$K(\alpha,\beta)$ 在 $\mathbb C$ 上相似于 $\operatorname{diag}(\alpha+i\beta,\alpha-i\beta)$。

    **第一步（合并为实块）**：若 $\lambda=\alpha+i\beta$（$\beta\ne0$）的 Jordan 块阶数多重集为 $\{m_j\}$，则由复 Jordan 标准形的唯一性，$\bar\lambda$ 的块阶数多重集也为 $\{m_j\}$。取 $K(\alpha,\beta)$ 的复特征向量基使其相似于 $\operatorname{diag}(\lambda,\bar\lambda)$；把 $m$ 个这样的对角块按超对角 $I_2$ 的位置排列，并在这组复基下重排坐标，即得 $R_m(\alpha,\beta)$ 在 $\mathbb C$ 上相似于 $\operatorname{diag}(J_m(\lambda),J_m(\bar\lambda))$。实特征值对应的 $J_m(\lambda)$ 已是实矩阵。把这些实块直和记为 $B$，则 $B$ 与 $A$ 在 $\mathbb C$ 上相似；由定理 6.1，$A$ 与 $B$ 实相似。

    **第二步（唯一性）**：实相似蕴涵复相似，复 Jordan 标准形的唯一性给出每个复 Jordan 块的重数；每个 $R_m(\alpha,\beta)$ 只产生一对 $J_m(\alpha+i\beta),J_m(\alpha-i\beta)$，取 $\beta>0$ 后它由 $\{\alpha,\beta,m\}$ 唯一确定，故实 Jordan 标准形除排列外唯一。

    **结论**：实 Jordan 标准形存在且唯一。$\square$

## 例题

!!! example "例 1.1（由秩求 Jordan 标准形）"
    设 $A=\begin{pmatrix}2&1&1\\0&2&1\\0&0&2\end{pmatrix}$。求 $A$ 的 Jordan 标准形、极小多项式，并判断 $A$ 是否可对角化。

??? note "解答"
    $\varphi_A(\lambda)=(\lambda-2)^3$，故唯一特征值为 $2$。令 $N=A-2I=\begin{pmatrix}0&1&1\\0&0&1\\0&0&0\end{pmatrix}$，则 $N^2=\begin{pmatrix}0&0&1\\0&0&0\\0&0&0\end{pmatrix}$，$N^3=O$，且 $\operatorname{rank}N=2$、$\operatorname{rank}N^2=1$。于是 $b_1=3-2\cdot2+1=0$，$b_2=2-2\cdot1+0=0$，$b_3=1-0+0=1$，Jordan 标准形为 $J_3(2)$。$J_3(2)$ 的极小多项式为 $(\lambda-2)^3$，且不是对角形，故 $A$ 不可对角化。$\square$

!!! example "例 1.2（Smith 标准形求 Jordan 形）"
    设 $A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$。用 $\lambda$-矩阵方法求 $A$ 的 Smith 标准形与 Jordan 标准形。

??? note "解答"
    $\lambda I-A=\begin{pmatrix}\lambda-1&-1\\0&\lambda-1\end{pmatrix}$。$1$ 阶行列式因子是各元素的最大公因式，为 $D_1=1$；$D_2=\det=(\lambda-1)^2$。故不变因子为 $d_1=1$、$d_2=(\lambda-1)^2$，Smith 标准形为 $\operatorname{diag}(1,(\lambda-1)^2)$。初等因子只有 $(\lambda-1)^2$，由定理 5.3，Jordan 标准形为 $J_2(1)$。$\square$

!!! example "例 1.3（实 Jordan 形）"
    设 $A=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$。求 $A$ 在 $\mathbb C$ 上与 $\mathbb R$ 上的 Jordan 标准形，并说明两者的关系。

??? note "解答"
    $\varphi_A(\lambda)=\lambda^2+1$，特征值为 $\pm i$，互不相同，故 $A$ 在 $\mathbb C$ 上可对角化，复 Jordan 标准形为 $\operatorname{diag}(i,-i)$。在 $\mathbb R$ 上，共轭对 $i,-i$ 合并为 $R_1(0,1)=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$；由定理 6.1，$\operatorname{diag}(i,-i)$ 的实形式正是 $R_1(0,1)$。$\square$

## 习题

1. 设 $A=\begin{pmatrix}0&1&0\\0&0&1\\0&0&0\end{pmatrix}$。求 $\varphi_A$、$d_A$ 与 Jordan 标准形，并判断 $A$ 是否可对角化。
2. 设 $A\in\mathbb C^{n\times n}$，$\varphi_A(\lambda)=(\lambda-1)^3(\lambda+2)^2$，且 $\operatorname{rank}(A-I)=3$、$\operatorname{rank}(A+2I)=4$。求 $A$ 的极小多项式与 Jordan 标准形。
3. 设 $A\in\mathbb R^{4\times4}$ 的特征多项式为 $(\lambda^2+1)^2$。证明 $A$ 实相似于 $R_2(0,1)$ 或 $\operatorname{diag}(R_1(0,1),R_1(0,1))$ 之一，并说明两者的极小多项式有何不同。

??? note "习题答案"
    **1.** $\varphi_A(\lambda)=\lambda^3$。$A^2\ne0$、$A^3=0$，故 $d_A(\lambda)=\lambda^3$。由 $b_3$ 公式或直接看出 Jordan 标准形为 $J_3(0)$；极小多项式有重根，故 $A$ 不可对角化。

    **2.** $\operatorname{rank}(A-I)=3$：在其他特征值 $\lambda=-2$ 的二维根子空间上 $A-I$ 可逆，贡献秩 $2$，故在 $\lambda=1$ 的根子空间上贡献秩 $1$，得 $J_2(1)\oplus J_1(1)$。$\operatorname{rank}(A+2I)=4$：在 $\lambda=1$ 的三维根子空间上贡献秩 $3$，故在 $\lambda=-2$ 的二维根子空间上贡献秩 $1$，得 $J_2(-2)$。因此 Jordan 标准形为 $\operatorname{diag}(J_2(1),J_1(1),J_2(-2))$，极小多项式为 $(\lambda-1)^2(\lambda+2)^2$。

    **3.** 在 $\mathbb C$ 上特征值为 $i,-i$ 各二重，Jordan 标准形只能是 $\operatorname{diag}(J_2(i),J_2(-i))$ 或 $\operatorname{diag}(i,i,-i,-i)$。第一种情形实化后得到 $R_2(0,1)$，其极小多项式为 $(\lambda^2+1)^2$；第二种情形实化后得到两个 $R_1(0,1)$ 的直和，其极小多项式为 $\lambda^2+1$。两者正是所有可能，故结论成立。

## 相关页面

- 先修：[向量空间与基](axler-vector-spaces.md)、[线性映射与矩阵](axler-linear-maps.md)
- 先修：[特征值与上三角化](axler-eigenvalues.md)、[体积、可逆性与特征多项式](axler-determinant-volume.md)
- 相关：[多项式与代数基础](polynomials-basics.md)、[模与代数结构](roman-modules.md)
- 后续：[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md)、[正交矩阵与 QR 分解](orthogonal-matrix-qr.md)
- 术语：[术语表（中英对照）](../../appendix/glossary.md)
