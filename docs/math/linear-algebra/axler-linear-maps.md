# 线性映射与矩阵

向量空间之间保持加法与标量乘法的映射称为线性映射；选定两端的基后，线性映射完全由它在基向量上的取值决定，并可写成一个矩阵。以下固定标量域 $\mathbb{F}$ 为 $\mathbb{R}$ 或 $\mathbb{C}$；本页先证明线性映射引理，用零空间与值域刻画单射与满射并证明秩–零化度定理，再建立矩阵表示、复合的矩阵乘法，最后给出可逆性、同构与线性映射空间维数的判定。

!!! tip "前置与后续"
    前置：[向量空间与基](axler-vector-spaces.md)（基、维数、直和）。后续：[特征值与上三角化](axler-eigenvalues.md)研究 $V\to V$ 的线性映射（算子）；数值实现落到[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)与[正交变换与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)。

## 1. 线性映射与线性映射引理

!!! abstract "定义 1.1（线性映射）"
    设 $V,W$ 是 $\mathbb{F}$ 上的向量空间。函数 $T:V\to W$ 称为**线性映射**（linear map），若对一切 $u,v\in V$ 与 $\lambda\in\mathbb{F}$ 有**可加性** $T(u+v)=Tu+Tv$ 与**齐次性** $T(\lambda v)=\lambda Tv$。$V$ 到 $W$ 的全体线性映射记作 $\mathcal{L}(V,W)$，并记 $\mathcal{L}(V)=\mathcal{L}(V,V)$，其元素称为**算子**（operator）。

零映射与恒等映射都是线性映射；多项式空间上的微分与积分也是，这正是求导与积分的线性性。平方映射 $x\mapsto x^2$ 与 $\cos$ 不是线性映射：$\cos(x+y)\ne\cos x+\cos y$ 已违反可加性。

!!! abstract "定理 1.1（线性映射引理）"
    设 $v_1,\dots,v_n$ 是 $V$ 的基，$w_1,\dots,w_n\in W$ 任意。则存在唯一的 $T\in\mathcal{L}(V,W)$ 使 $Tv_k=w_k$（$k=1,\dots,n$）。

??? note "证明"
    **要证**：满足 $Tv_k=w_k$ 的线性映射存在且唯一。

    **已知**：定义 1.1；基的定义（每个 $v\in V$ 唯一写成 $\sum_kc_kv_k$，见[向量空间与基](axler-vector-spaces.md)的定义 4.1）。

    **第一步（构造）**：对 $v=\sum_kc_kv_k$ 令 $Tv=\sum_kc_kw_k$。坐标唯一保证 $T$ 是函数，取 $c_k=1$、其余为 $0$ 得 $Tv_k=w_k$。

    **第二步（线性与唯一性）**：若 $u=\sum_ka_kv_k$，则 $T(u+v)=\sum_k(a_k+c_k)w_k=Tu+Tv$，$T(\lambda v)=\lambda Tv$，故 $T\in\mathcal{L}(V,W)$。若 $S\in\mathcal{L}(V,W)$ 也满足 $Sv_k=w_k$，则 $Sv=\sum_kc_kSv_k=\sum_kc_kw_k=Tv$，故 $S=T$。

    **结论**：线性映射由它在基上的取值唯一决定。$\square$

## 2. 零空间与值域

!!! abstract "定义 2.1（零空间与值域）"
    设 $T\in\mathcal{L}(V,W)$。集合 $\mathrm{null}\,T=\{v\in V:Tv=0\}$ 称为 $T$ 的**零空间**（null space），集合 $\mathrm{range}\,T=\{Tv:v\in V\}$ 称为 $T$ 的**值域**（range）。$T$ 称为**单射**（injective）的，若 $Tu=Tv$ 蕴涵 $u=v$；称为**满射**（surjective）的，若 $\mathrm{range}\,T=W$。

这里 $\mathrm{null}\,T$ 与 $\mathrm{range}\,T$ 也就是矩阵理论中的**核**（kernel）$\operatorname{Ker}T$ 与**像**（image）$\operatorname{Im}T$，见[线性变换、基变换与对偶空间](linear-transformations-matrix.md)的定义 3.1。

!!! abstract "命题 2.1（零空间与值域都是子空间）"
    设 $T\in\mathcal{L}(V,W)$，则 $\mathrm{null}\,T\le V$ 且 $\mathrm{range}\,T\le W$。

??? note "证明"
    **要证**：$\mathrm{null}\,T$ 与 $\mathrm{range}\,T$ 各自含 $0$、对加法与标量乘法封闭。

    **已知**：子空间的判别法（[向量空间与基](axler-vector-spaces.md)的定理 1.1）；$T$ 线性，故 $T0=0$。

    **第一步（含 $0$）**：$T0=0$ 给出 $0\in\mathrm{null}\,T$；$0=T0\in\mathrm{range}\,T$。

    **第二步（封闭性）**：若 $Tu=Tv=0$，则 $T(u+v)=0$、$T(\lambda u)=0$；若 $x=Tu$、$y=Tv$，则 $x+y=T(u+v)$、$\lambda x=T(\lambda u)$。故两者都是子空间。

    **结论**：$\mathrm{null}\,T\le V$，$\mathrm{range}\,T\le W$。$\square$

!!! abstract "命题 2.2（单射与零空间）"
    设 $T\in\mathcal{L}(V,W)$，则 $T$ 是单射当且仅当 $\mathrm{null}\,T=\{0\}$。

??? note "证明"
    **要证**：$T$ 单射，当且仅当只有零向量被送到 $0$。

    **已知**：定义 2.1；$T0=0$，且 $T$ 线性给出 $T(u-v)=Tu-Tv$。

    **第一步（单射蕴涵零空间平凡）**：设 $T$ 单射且 $Tv=0=T0$，则 $v=0$，故 $\mathrm{null}\,T=\{0\}$。

    **第二步（零空间平凡蕴涵单射）**：设 $\mathrm{null}\,T=\{0\}$ 且 $Tu=Tv$，则 $T(u-v)=0$，故 $u-v=0$，即 $u=v$。

    **结论**：$T$ 单射当且仅当 $\mathrm{null}\,T=\{0\}$。$\square$

## 3. 秩–零化度定理

零空间的维数叫**零化度**（nullity），值域的维数叫**秩**（rank）。下面的定理把这两个数与定义域的维数锁在一起。

!!! abstract "定理 3.1（秩–零化度定理）"
    设 $V$ 有限维，$T\in\mathcal{L}(V,W)$，则 $\mathrm{range}\,T$ 有限维，且

    $$\dim V=\dim\mathrm{null}\,T+\dim\mathrm{range}\,T.$$

??? note "证明"
    **要证**：$\dim V=\dim\mathrm{null}\,T+\dim\mathrm{range}\,T$。

    **已知**：$\mathrm{null}\,T\le V$（命题 2.1）；线性无关列表可扩充为基（[向量空间与基](axler-vector-spaces.md)的定理 4.2）。

    **第一步（取零空间基并扩充）**：设 $u_1,\dots,u_m$ 是 $\mathrm{null}\,T$ 的基，扩充为 $V$ 的基 $u_1,\dots,u_m,v_1,\dots,v_n$。则 $\dim V=m+n$，$\dim\mathrm{null}\,T=m$。

    **第二步（$Tv_k$ 张成值域）**：对 $v=\sum_ia_iu_i+\sum_kb_kv_k$，有 $Tv=\sum_kb_kTv_k$，故 $Tv_1,\dots,Tv_n$ 张成 $\mathrm{range}\,T$，特别地值域有限维。

    **第三步（$Tv_k$ 线性无关）**：若 $\sum_kc_kTv_k=0$，则 $\sum_kc_kv_k\in\mathrm{null}\,T$，可写成 $\sum_id_iu_i$；由基 $u_1,\dots,u_m,v_1,\dots,v_n$ 的无关性，所有 $c_k$ 与 $d_i$ 为 $0$。

    **结论**：$Tv_1,\dots,Tv_n$ 是 $\mathrm{range}\,T$ 的基，故 $\dim\mathrm{range}\,T=n$，从而 $\dim V=m+n=\dim\mathrm{null}\,T+\dim\mathrm{range}\,T$。$\square$

由定理 3.1 立即得到维数障碍：当 $V,W$ 有限维时，$\dim V>\dim W$ 迫使 $T$ 不单射，$\dim V<\dim W$ 迫使 $T$ 不满射；例如 $T\in\mathcal{L}(\mathbb{F}^4,\mathbb{F}^3)$ 必不单射。

## 4. 线性映射的矩阵

选定两端的基后，$T\in\mathcal{L}(V,W)$ 被它在基向量上的取值唯一决定，可以用一个矩阵记录这些取值。

!!! abstract "定义 4.1（线性映射的矩阵）"
    设 $T\in\mathcal{L}(V,W)$，$v_1,\dots,v_n$ 是 $V$ 的基，$w_1,\dots,w_m$ 是 $W$ 的基。$T$ 关于这两组基的**矩阵**（matrix）$\mathcal{M}(T)$ 是 $m\times n$ 矩阵，其第 $(j,k)$ 元 $A_{j,k}$ 由

    $$Tv_k=A_{1,k}w_1+\dots+A_{m,k}w_m$$

    定义；第 $k$ 列恰是 $Tv_k$ 在基 $w_1,\dots,w_m$ 下的坐标。这里 $m=\dim W$ 行、$n=\dim V$ 列。

!!! abstract "定理 4.1（矩阵乘法就是复合）"
    设 $U,V,W$ 是 $\mathbb{F}$ 上的向量空间，$u_1,\dots,u_p$、$v_1,\dots,v_q$、$w_1,\dots,w_r$ 分别是它们的基，$T\in\mathcal{L}(U,V)$、$S\in\mathcal{L}(V,W)$，记 $ST$ 为复合 $S\circ T$，且所有 $\mathcal{M}$ 都关于这些基取。则

    $$\mathcal{M}(ST)=\mathcal{M}(S)\,\mathcal{M}(T).$$

??? note "证明"
    **要证**：$\mathcal{M}(ST)_{j,k}=\sum_l\mathcal{M}(S)_{j,l}\mathcal{M}(T)_{l,k}$。

    **已知**：定义 4.1；矩阵乘法 $(AB)_{j,k}=\sum_lA_{j,l}B_{l,k}$。

    **第一步（展开 $T$）**：记 $B=\mathcal{M}(T)$、$A=\mathcal{M}(S)$，则 $Tu_k=\sum_lB_{l,k}v_l$，$Sv_l=\sum_jA_{j,l}w_j$。

    **第二步（再作用 $S$）**：由 $S$ 的线性，

    $$S(Tu_k)=\sum_lB_{l,k}Sv_l=\sum_j\Big(\sum_lA_{j,l}B_{l,k}\Big)w_j.$$

    **第三步（读坐标）**：上式在基 $w$ 下的第 $j$ 个坐标正是 $(AB)_{j,k}$，按定义 4.1 它就是 $\mathcal{M}(ST)_{j,k}$。

    **结论**：对一切 $j,k$ 有 $\mathcal{M}(ST)=\mathcal{M}(S)\mathcal{M}(T)$。$\square$

!!! abstract "定理 4.2（值域维数等于列秩）"
    设 $V,W$ 有限维，$T\in\mathcal{L}(V,W)$。对任意选定的基，$\dim\mathrm{range}\,T$ 等于 $\mathcal{M}(T)$ 的**列秩**（column rank，列向量张成空间的维数）。

??? note "证明"
    **要证**：$\dim\mathrm{range}\,T$ 等于 $\mathcal{M}(T)$ 的列秩。

    **已知**：定义 4.1；取 $V$ 的基 $v_1,\dots,v_n$ 与 $W$ 的基 $w_1,\dots,w_m$。

    **第一步（写出值域）**：$\mathrm{range}\,T=\mathrm{span}(Tv_1,\dots,Tv_n)$。

    **第二步（取坐标）**：坐标映射 $\Phi:W\to\mathbb{F}^m$、$\Phi(\sum_jb_jw_j)=(b_1,\dots,b_m)$ 是双射并把基映成基，故保持维数；由第一步得 $\Phi(\mathrm{range}\,T)=\mathrm{span}(\Phi(Tv_1),\dots,\Phi(Tv_n))$，而 $\Phi(Tv_k)$ 正是 $\mathcal{M}(T)$ 的第 $k$ 列，故维数等于这些列张成空间的维数，即列秩。

    **结论**：$\dim\mathrm{range}\,T$ 等于 $\mathcal{M}(T)$ 的列秩。$\square$

矩阵的列秩与行秩相等，见[线性方程组、消元与矩阵的相抵](linear-systems-equivalence.md)的定理 3.1；故 $\dim\mathrm{range}\,T$ 就是 $\mathcal{M}(T)$ 的秩。

## 5. 可逆性与同构

!!! abstract "定义 5.1（可逆、逆与同构）"
    线性映射 $T\in\mathcal{L}(V,W)$ 称为**可逆**（invertible）的，若存在 $S\in\mathcal{L}(W,V)$ 使 $ST=I_V$ 且 $TS=I_W$，其中 $I_V,I_W$ 是相应空间上的恒等算子；这样的 $S$ 叫 $T$ 的**逆**（inverse），可逆线性映射也叫**同构**（isomorphism）。两个存在同构的向量空间称为**同构的**（isomorphic）。

!!! abstract "定理 5.1（可逆等价于单射且满射）"
    设 $T\in\mathcal{L}(V,W)$。则 $T$ 可逆当且仅当它既单射又满射。

??? note "证明"
    **要证**：$T$ 可逆当且仅当 $T$ 单射且满射。

    **已知**：定义 1.1、定义 5.1；$I_V,I_W$ 是恒等算子。

    **第一步（可逆推出单射与满射）**：设 $S$ 是 $T$ 的逆。若 $Tu=Tv$，则 $u=S(Tu)=S(Tv)=v$；对任意 $w\in W$，$w=T(Sw)$，故满射。

    **第二步（构造逆）**：设 $T$ 单射且满射。对每个 $w\in W$，满射给 $v$ 使 $Tv=w$，单射使 $v$ 唯一，令 $S(w)=v$；则 $TS=I_W$、$ST=I_V$。

    **第三步（$S$ 线性）**：由 $T$ 单射与 $T(Sw_1+Sw_2)=w_1+w_2$ 得 $S(w_1+w_2)=Sw_1+Sw_2$，同法 $S(\lambda w)=\lambda Sw$。

    **结论**：$S\in\mathcal{L}(W,V)$ 且 $ST=I_V$、$TS=I_W$，故 $T$ 可逆。$\square$

!!! abstract "定理 5.2（等维时单射、满射、可逆三者等价）"
    设 $V,W$ 有限维且 $\dim V=\dim W$，$T\in\mathcal{L}(V,W)$。则 $T$ 可逆、$T$ 单射、$T$ 满射三者等价。

??? note "证明"
    **要证**：在 $\dim V=\dim W$ 下，单射、满射、可逆等价。

    **已知**：定理 3.1、定理 5.1、命题 2.2；子空间维数等于全空间维数时两者相等（[向量空间与基](axler-vector-spaces.md)的命题 5.1）。

    **第一步（单射推出满射）**：单射由命题 2.2 给出 $\dim\mathrm{null}\,T=0$，由定理 3.1 得 $\dim\mathrm{range}\,T=\dim V=\dim W$，故 $\mathrm{range}\,T=W$。

    **第二步（满射推出单射）**：满射给出 $\dim\mathrm{range}\,T=\dim W=\dim V$，由定理 3.1 得 $\dim\mathrm{null}\,T=0$，再由命题 2.2 得 $T$ 单射。

    **第三步（与可逆互推）**：既单射又满射的 $T$ 由定理 5.1 可逆；可逆当然既单射又满射。

    **结论**：在等维条件下三者等价。$\square$

!!! abstract "定理 5.3（同构当且仅当维数相同）"
    两个有限维 $\mathbb{F}$-向量空间同构，当且仅当它们的维数相同。

??? note "证明"
    **要证**：两个有限维空间同构等价于维数相等。

    **已知**：定理 1.1、定理 3.1、定理 5.1。

    **第一步（同构推出等维）**：若 $T:V\to W$ 是同构，则 $T$ 单射且满射，故 $\mathrm{null}\,T=\{0\}$、$\mathrm{range}\,T=W$，由定理 3.1 得 $\dim V=\dim W$。

    **第二步（等维推出同构）**：取基 $v_1,\dots,v_n$ 与 $w_1,\dots,w_n$，由定理 1.1 定义 $Tv_k=w_k$。这些 $w_k$ 张成 $W$，故 $T$ 满射；若 $Tv=0$，写 $v=\sum_kc_kv_k$ 得 $\sum_kc_kw_k=0$，由无关性所有 $c_k=0$，故 $T$ 单射。由定理 5.1，$T$ 是同构。

    **结论**：有限维空间由维数分类；特别地 $V\cong\mathbb{F}^{\dim V}$。$\square$

!!! abstract "定理 5.4（线性映射空间的维数）"
    设 $V,W$ 有限维，则 $\mathcal{L}(V,W)$ 有限维且 $\dim\mathcal{L}(V,W)=(\dim V)(\dim W)$。

??? note "证明"
    **要证**：取基后 $\mathcal{M}$ 给出 $\mathcal{L}(V,W)$ 与全体 $m\times n$ 矩阵之间的同构，其中 $m=\dim W$、$n=\dim V$。

    **已知**：定义 4.1、定理 1.1、定理 5.3；全体 $m\times n$ 矩阵的空间维数为 $mn$。

    **第一步（取基与线性）**：取 $V$ 的基 $v_1,\dots,v_n$ 与 $W$ 的基 $w_1,\dots,w_m$；由定义 4.1，$\mathcal{M}$ 保持加法与标量乘法，故线性。

    **第二步（单射）**：若 $\mathcal{M}(T)=0$，则 $T$ 在各基向量上的像为 $0$，由线性 $T=0$。

    **第三步（满射）**：任给 $m\times n$ 矩阵 $A=(A_{j,k})$，由定理 1.1 定义 $Tv_k=\sum_jA_{j,k}w_j$，则 $\mathcal{M}(T)=A$。

    **结论**：$\mathcal{M}$ 是同构，故 $\dim\mathcal{L}(V,W)=mn$。$\square$

## 例题

!!! example "例 1（矩阵、零空间与值域）"
    设 $T\in\mathcal{L}(\mathbb{F}^2,\mathbb{F}^3)$ 由 $T(x,y)=(x+3y,\ 2x+5y,\ 7x+9y)$ 定义。求 $\mathcal{M}(T)$（标准基）、$\dim\mathrm{null}\,T$ 与 $\dim\mathrm{range}\,T$。

??? note "解答"
    $T(1,0)=(1,2,7)$，$T(0,1)=(3,5,9)$，故

    $$\mathcal{M}(T)=\begin{pmatrix}1&3\\2&5\\7&9\end{pmatrix}.$$

    由第一式 $x=-3y$ 代入第二式得 $-y=0$，故 $y=0$、$x=0$，$\mathrm{null}\,T=\{0\}$。由定理 3.1，$\dim\mathrm{range}\,T=2-0=2$。故 $T$ 单射但不满射，由定理 5.1 不可逆。$\square$

!!! example "例 2（微分算子的矩阵与秩–零化度）"
    记 $\mathcal{P}_n(\mathbb{R})$ 为次数不超过 $n$ 的实系数多项式空间；设 $D\in\mathcal{L}(\mathcal{P}_4(\mathbb{R}),\mathcal{P}_3(\mathbb{R}))$ 为 $Dp=p'$，定义域取标准基 $1,x,x^2,x^3,x^4$，值域取标准基 $1,x,x^2,x^3$。求 $\mathcal{M}(D)$，并验证定理 3.1。

??? note "解答"
    $D1=0$，$Dx=1$，$Dx^2=2x$，$Dx^3=3x^2$，$Dx^4=4x^3$，故

    $$\mathcal{M}(D)=\begin{pmatrix}0&1&0&0&0\\0&0&2&0&0\\0&0&0&3&0\\0&0&0&0&4\end{pmatrix}.$$

    $\mathrm{null}\,D$ 是全体常数，维数 $1$；$\mathrm{range}\,D=\mathcal{P}_3(\mathbb{R})$，维数 $4$。定义域维数 $5=1+4$，定理 3.1 成立。$D$ 不是单射但满射（例如 $x^3=(x^4/4)'$），由定理 5.1 不可逆。$\square$

## 习题

1. 设 $T\in\mathcal{L}(\mathbb{F}^3,\mathbb{F}^2)$，$T(x,y,z)=(x+y,\ y+z)$。求 $\mathcal{M}(T)$（标准基）、$\mathrm{null}\,T$、$\mathrm{range}\,T$，并验证定理 3.1。
2. 设 $V$ 有限维，$T\in\mathcal{L}(V)$ 满足 $T^2=T$。证明 $V=\mathrm{range}\,T\oplus\mathrm{null}\,T$。

??? note "习题答案"
    **1.** $T(1,0,0)=(1,0)$，$T(0,1,0)=(1,1)$，$T(0,0,1)=(0,1)$，故 $\mathcal{M}(T)=\begin{pmatrix}1&1&0\\0&1&1\end{pmatrix}$。零空间由 $x+y=0$ 与 $y+z=0$ 决定，即 $(x,y,z)=y(-1,1,-1)$，故 $\dim\mathrm{null}\,T=1$。任给 $(a,b)$ 取 $y=0$、$x=a$、$z=b$，故 $T$ 满射，$\dim\mathrm{range}\,T=2$。于是 $3=1+2$，定理 3.1 成立。

    **2.** 由命题 2.1，$\mathrm{range}\,T$ 与 $\mathrm{null}\,T$ 是子空间。对任意 $v\in V$，写 $v=Tv+(v-Tv)$，其中 $Tv\in\mathrm{range}\,T$，而 $T(v-Tv)=Tv-T^2v=0$，故 $v-Tv\in\mathrm{null}\,T$，于是 $V=\mathrm{range}\,T+\mathrm{null}\,T$。若 $w\in\mathrm{range}\,T\cap\mathrm{null}\,T$，则 $w=Tu$ 且 $Tw=0$，于是 $w=Tu=T^2u=T(Tu)=Tw=0$，交为 $\{0\}$。由[向量空间与基](axler-vector-spaces.md)的命题 2.1，$V=\mathrm{range}\,T\oplus\mathrm{null}\,T$。

## 相关页面

- 先修：[向量空间与基](axler-vector-spaces.md)
- 后续与专题：[特征值与上三角化](axler-eigenvalues.md)、[线性变换、基变换与对偶空间](linear-transformations-matrix.md)、[线性方程组、消元与矩阵的相抵](linear-systems-equivalence.md)
- 计算与数值实现：[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)、[正交变换与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)、[最小二乘问题](../numerical-linear-algebra/least-squares.md)、[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)
