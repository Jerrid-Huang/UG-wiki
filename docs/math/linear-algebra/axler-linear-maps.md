# 线性映射与矩阵

向量空间之间的合格映射是「保持加法与标量乘法」的映射，一旦选好两端的基，它就等价于一个矩阵。本页定义线性映射，用零空间与值域刻画单射与满射，证明秩–零化度定理，再把线性映射翻译成矩阵、把复合翻译成矩阵乘法，最后给出可逆性、同构与线性映射空间维数的完整判定。

!!! tip "前置与后续"
    前置：[向量空间与基](axler-vector-spaces.md)（基、维数、直和）。后续：[特征值与上三角化](axler-eigenvalues.md)研究 $V\to V$ 的线性映射（算子）；计算层面落到[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)与[正交变换与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)。

## 1. 线性映射与线性映射引理

!!! abstract "定义 1.1（线性映射）"
    设 $V,W$ 是 $\mathbb{F}$ 上的向量空间。函数 $T:V\to W$ 称为**线性映射**（linear map），若对一切 $u,v\in V$ 与 $\lambda\in\mathbb{F}$ 有**可加性** $T(u+v)=Tu+Tv$ 与**齐次性** $T(\lambda v)=\lambda Tv$。$V$ 到 $W$ 的全体线性映射记作 $\mathcal{L}(V,W)$，并记 $\mathcal{L}(V)=\mathcal{L}(V,V)$，其中元素称为**算子**（operator）。

零映射、恒等算子 $I$ 是线性映射；微分 $Dp=p'$ 与积分 $Tp=\int_0^1p$ 也是，这两句话分别就是「$(f+g)'=f'+g'$」与「积分的线性性」。平方映射 $x\mapsto x^2$ 与 $\cos$ 都不是：$\cos(x+y)\ne\cos x+\cos y$ 说明可加性一败涂地。$\mathbb{F}^n\to\mathbb{F}^m$ 的每个线性映射都形如

$$T(x_1,\dots,x_n)=(A_{1,1}x_1+\dots+A_{1,n}x_n,\ \dots,\ A_{m,1}x_1+\dots+A_{m,n}x_n),$$

即一个矩阵乘向量——这是第 4 节「矩阵」的出发点。

!!! abstract "定理 1.1（线性映射引理）"
    设 $v_1,\dots,v_n$ 是 $V$ 的基，$w_1,\dots,w_n\in W$ 任意。则存在唯一的 $T\in\mathcal{L}(V,W)$ 使 $Tv_k=w_k$（$k=1,\dots,n$）。

??? note "证明"
    **要证**：这样的 $T$ 存在且唯一。
    
    **已知**：基的定义（$V$ 中每个向量唯一写成 $c_1v_1+\dots+c_nv_n$）；线性映射的定义 1.1。
    
    **第一步（定义 $T$）**：对 $v=c_1v_1+\dots+c_nv_n$ 令 $Tv=c_1w_1+\dots+c_nw_n$。由于 $v$ 的坐标 $(c_1,\dots,c_n)$ 唯一，$T$ 确实是一个函数，且取 $c_k=1$、其余为 $0$ 得 $Tv_k=w_k$。
    
    **第二步（$T$ 线性）**：若 $u=a_1v_1+\dots+a_nv_n$，则 $u+v=(a_1+c_1)v_1+\dots+(a_n+c_n)v_n$，于是
    
    $$T(u+v)=\sum_k(a_k+c_k)w_k=\sum_ka_kw_k+\sum_kc_kw_k=Tu+Tv,$$
    
    而 $T(\lambda v)=\sum_k\lambda c_kw_k=\lambda Tv$，故 $T$ 是线性映射。
    
    **第三步（唯一性）**：设 $S\in\mathcal{L}(V,W)$ 也满足 $Sv_k=w_k$。对任意 $v=\sum_kc_kv_k$，由 $S$ 的线性得 $Sv=\sum_kc_kSv_k=\sum_kc_kw_k=Tv$，故 $S=T$。
    
    **结论**：这样的线性映射存在且唯一，即线性映射被它在基上的取值完全决定。$\square$

## 2. 零空间与值域

!!! abstract "定义 2.1（零空间与值域）"
    设 $T\in\mathcal{L}(V,W)$。集合 $\mathrm{null}\,T=\{v\in V:Tv=0\}$ 称为 $T$ 的**零空间**（null space），集合 $\mathrm{range}\,T=\{Tv:v\in V\}$ 称为 $T$ 的**值域**（range）。$T$ 称为**单射**（injective）的，若 $Tu=Tv$ 蕴涵 $u=v$；称为**满射**（surjective）的，若 $\mathrm{range}\,T=W$。

!!! abstract "命题 2.1（零空间与值域都是子空间）"
    设 $T\in\mathcal{L}(V,W)$，则 $\mathrm{null}\,T\le V$ 且 $\mathrm{range}\,T\le W$。

??? note "证明"
    **要证**：$\mathrm{null}\,T$ 与 $\mathrm{range}\,T$ 各自含 $0$、对加法与标量乘法封闭。
    
    **已知**：子空间的判别法（子集含 $0$ 且对加法与标量乘法封闭，见[向量空间与基](axler-vector-spaces.md)）；$T$ 线性，故 $T0=0$。
    
    **第一步（零空间）**：$T0=0$ 给出 $0\in\mathrm{null}\,T$。若 $Tu=Tv=0$，则 $T(u+v)=Tu+Tv=0$；若 $Tu=0$，则 $T(\lambda u)=\lambda Tu=0$。故 $\mathrm{null}\,T\le V$。
    
    **第二步（值域）**：$0=T0\in\mathrm{range}\,T$。若 $x=Tu$、$y=Tv$，则 $x+y=T(u+v)$；若 $x=Tu$，则 $\lambda x=T(\lambda u)$。故 $\mathrm{range}\,T\le W$。
    
    **结论**：两者都满足子空间判别法，因而是子空间。$\square$

!!! abstract "命题 2.2（单射与零空间）"
    设 $T\in\mathcal{L}(V,W)$，则 $T$ 是单射当且仅当 $\mathrm{null}\,T=\{0\}$。

??? note "证明"
    **要证**：$T$ 单射，当且仅当只有零向量被送到 $0$。
    
    **已知**：单射的定义 2.1；$T0=0$；$T$ 线性，故 $T(u-v)=Tu-Tv$。
    
    **第一步（单射蕴涵零空间平凡）**：设 $T$ 单射，取 $v\in\mathrm{null}\,T$，则 $Tv=0=T0$，故 $v=0$，即 $\mathrm{null}\,T=\{0\}$。
    
    **第二步（零空间平凡蕴涵单射）**：设 $\mathrm{null}\,T=\{0\}$ 且 $Tu=Tv$，则 $T(u-v)=Tu-Tv=0$，故 $u-v\in\mathrm{null}\,T=\{0\}$，即 $u=v$。
    
    **结论**：$T$ 单射当且仅当 $\mathrm{null}\,T=\{0\}$。$\square$

## 3. 秩–零化度定理

零空间的维数叫**零化度**（nullity），值域的维数叫**秩**（rank）。下面的定理是本页的中枢：它把「定义域被压缩掉多少」与「像有多大」这一对量用定义域的维数锁在一起。

!!! abstract "定理 3.1（线性映射基本定理）"
    设 $V$ 有限维，$T\in\mathcal{L}(V,W)$，则 $\mathrm{range}\,T$ 有限维，且
    
    $$\dim V=\dim\mathrm{null}\,T+\dim\mathrm{range}\,T.$$

??? note "证明"
    **要证**：$\dim V=\dim\mathrm{null}\,T+\dim\mathrm{range}\,T$。
    
    **已知**：无关列表可扩充为基（把无关列表放在张成列表之前，再按线性相关引理删去多余向量）；线性映射引理 1.1。
    
    **第一步（取零空间的基并扩充）**：设 $u_1,\dots,u_m$ 是 $\mathrm{null}\,T$ 的基，故 $\dim\mathrm{null}\,T=m$。这组无关向量可扩充为 $V$ 的基 $u_1,\dots,u_m,v_1,\dots,v_n$，于是 $\dim V=m+n$。
    
    **第二步（$Tv_1,\dots,Tv_n$ 张成值域）**：对 $v\in V$ 写 $v=\sum_ia_iu_i+\sum_kb_kv_k$，作用 $T$ 得 $Tv=\sum_kb_kTv_k$，因为 $Tu_i=0$。故 $Tv_1,\dots,Tv_n$ 张成 $\mathrm{range}\,T$，特别地值域有限维。
    
    **第三步（它们线性无关）**：设 $\sum_kc_kTv_k=0$，则 $T(\sum_kc_kv_k)=0$，故 $\sum_kc_kv_k\in\mathrm{null}\,T=\mathrm{span}(u_1,\dots,u_m)$，可写成 $\sum_id_iu_i$；由 $u_1,\dots,u_m,v_1,\dots,v_n$ 的无关性，所有 $c_k$ 与 $d_i$ 为 $0$。
    
    **结论**：$Tv_1,\dots,Tv_n$ 是 $\mathrm{range}\,T$ 的基，故 $\dim\mathrm{range}\,T=n$，从而 $\dim V=m+n=\dim\mathrm{null}\,T+\dim\mathrm{range}\,T$。$\square$

!!! abstract "推论 3.1（维数决定单射与满射的可行性）"
    设 $V,W$ 有限维，$T\in\mathcal{L}(V,W)$。若 $\dim V>\dim W$，则 $T$ 不是单射；若 $\dim V<\dim W$，则 $T$ 不是满射。

??? note "证明"
    **要证**：定义域维数较大时零空间非平凡；目标空间维数较大时值域比 $W$ 小。
    
    **已知**：定理 3.1（秩–零化度）；值域是 $W$ 的子空间，故 $\dim\mathrm{range}\,T\le\dim W$；命题 2.2。
    
    **第一步**：若 $\dim V>\dim W$，则 $\dim\mathrm{null}\,T=\dim V-\dim\mathrm{range}\,T\ge\dim V-\dim W>0$，零空间含非零向量，由命题 2.2，$T$ 不单射。
    
    **第二步**：若 $\dim V<\dim W$，则 $\dim\mathrm{range}\,T=\dim V-\dim\mathrm{null}\,T\le\dim V<\dim W$，故 $\mathrm{range}\,T\ne W$，$T$ 不满射。
    
    **结论**：秩–零化度直接给出两个「维数障碍」，无需计算 $T$ 的具体表达式。$\square$

例如，$T\in\mathcal{L}(\mathbb{F}^4,\mathbb{F}^3)$，$T(z_1,z_2,z_3,z_4)=(z_1+\pi z_2+z_4,\ 97z_1+3z_2+2z_3,\ z_2+6z_3+7z_4)$ 一定不是单射——不必解方程，$4>3$ 就够了。同理，齐次线性方程组 $Ax=0$ 在未知数多于方程时必有非零解。

## 4. 线性映射的矩阵

!!! abstract "定义 4.1（线性映射的矩阵）"
    设 $T\in\mathcal{L}(V,W)$，$v_1,\dots,v_n$ 是 $V$ 的基，$w_1,\dots,w_m$ 是 $W$ 的基。$T$ 关于这两组基的**矩阵**（matrix）$\mathcal{M}(T)$ 是 $m\times n$ 矩阵，其第 $(j,k)$ 元 $A_{j,k}$ 由
    
    $$Tv_k=A_{1,k}w_1+\dots+A_{m,k}w_m$$
    
    定义。于是第 $k$ 列恰是 $Tv_k$ 在基 $w_1,\dots,w_m$ 下的坐标，而 $\mathcal{M}(T)$ 是 $m\times n$ 矩阵：$n=\dim V$ 列、$m=\dim W$ 行。

!!! abstract "定理 4.1（矩阵乘法就是复合）"
    设 $u_1,\dots,u_p$、$v_1,\dots,v_q$、$w_1,\dots,w_r$ 分别是 $U,V,W$ 的基，$T\in\mathcal{L}(U,V)$、$S\in\mathcal{L}(V,W)$，且所有 $\mathcal{M}$ 都关于这些基取。则
    
    $$\mathcal{M}(ST)=\mathcal{M}(S)\,\mathcal{M}(T).$$

??? note "证明"
    **要证**：复合的矩阵等于矩阵的乘积，即 $\mathcal{M}(ST)_{j,k}=\sum_l\mathcal{M}(S)_{j,l}\mathcal{M}(T)_{l,k}$。
    
    **已知**：定义 4.1；矩阵乘法公式 $(AB)_{j,k}=\sum_lA_{j,l}B_{l,k}$；$ST$ 表示复合 $S\circ T$。
    
    **第一步（展开 $T$）**：记 $B=\mathcal{M}(T)$，则 $Tu_k=\sum_lB_{l,k}v_l$。
    
    **第二步（再作用 $S$）**：由 $S$ 的线性与 $Sv_l=\sum_jA_{j,l}w_j$（$A=\mathcal{M}(S)$），
    
    $$S(Tu_k)=\sum_lB_{l,k}\,Sv_l=\sum_lB_{l,k}\sum_jA_{j,l}w_j=\sum_j\Big(\sum_lA_{j,l}B_{l,k}\Big)w_j.$$
    
    **第三步（读坐标）**：按定义 4.1，$S(Tu_k)$ 在基 $w$ 下的第 $j$ 个坐标就是 $\mathcal{M}(ST)_{j,k}$，而括号里正是 $(AB)_{j,k}$。
    
    **结论**：对一切 $j,k$ 有 $\mathcal{M}(ST)_{j,k}=(AB)_{j,k}$，故 $\mathcal{M}(ST)=\mathcal{M}(S)\mathcal{M}(T)$。$\square$

!!! abstract "定理 4.2（值域维数等于列秩）"
    设 $V,W$ 有限维，$T\in\mathcal{L}(V,W)$，则 $\dim\mathrm{range}\,T$ 等于 $\mathcal{M}(T)$ 的**列秩**（column rank，列向量张成空间的维数）。

??? note "证明"
    **要证**：$\dim\mathrm{range}\,T=$ 列秩 $\mathcal{M}(T)$。
    
    **已知**：定义 4.1；坐标映射 $\Phi:W\to\mathbb{F}^m$、$\Phi(\sum_jb_jw_j)=(b_1,\dots,b_m)$ 是双射，且 $\Phi(x+y)=\Phi(x)+\Phi(y)$、$\Phi(\lambda x)=\lambda\Phi(x)$。
    
    **第一步（坐标映射保维数）**：$\Phi$ 把子空间映成子空间且是双射，故维数不变；于是 $\dim\mathrm{range}\,T=\dim\Phi(\mathrm{range}\,T)$。
    
    **第二步（像的坐标）**：$\mathrm{range}\,T=\mathrm{span}(Tv_1,\dots,Tv_n)$，故 $\Phi(\mathrm{range}\,T)=\mathrm{span}(\Phi(Tv_1),\dots,\Phi(Tv_n))$。而 $\Phi(Tv_k)$ 恰是 $\mathcal{M}(T)$ 的第 $k$ 列，故后者是列向量张成的空间。
    
    **结论**：$\dim\mathrm{range}\,T$ 等于这些列向量张成的维数，即列秩。$\square$

矩阵的列秩与行秩相等（可用列–行分解证明），故「秩」一词无歧义；结合定理 3.1，$T$ 的秩就是 $\dim\mathrm{range}\,T$。

## 5. 可逆性与同构

!!! abstract "定义 5.1（可逆、逆与同构）"
    线性映射 $T\in\mathcal{L}(V,W)$ 称为**可逆**（invertible）的，若存在 $S\in\mathcal{L}(W,V)$ 使 $ST=I_V$ 且 $TS=I_W$，其中 $I$ 是相应空间上的恒等算子；这样的 $S$ 叫 $T$ 的**逆**（inverse），可逆线性映射也叫**同构**（isomorphism）。两个存在同构的向量空间称为**同构的**（isomorphic）。

逆是唯一的：若 $S_1,S_2$ 都是 $T$ 的逆，则 $S_1=S_1I=S_1(TS_2)=(S_1T)S_2=IS_2=S_2$，故可记 $T^{-1}$。

!!! abstract "定理 5.1（可逆等价于单射且满射）"
    线性映射可逆当且仅当它既单射又满射。

??? note "证明"
    **要证**：$T\in\mathcal{L}(V,W)$ 可逆，当且仅当 $T$ 单射且满射。
    
    **已知**：可逆与逆的定义 5.1；命题 2.2（单射等价于零空间平凡）；线性映射的定义。
    
    **第一步（可逆蕴涵单射与满射）**：设 $T$ 可逆、逆为 $S$。若 $Tu=Tv$，则 $u=T^{-1}(Tu)=T^{-1}(Tv)=v$，故单射。对任意 $w\in W$，$w=T(T^{-1}w)$，故 $w\in\mathrm{range}\,T$，满射。
    
    **第二步（构造逆）**：设 $T$ 单射且满射。对每个 $w\in W$，由满射有 $v$ 使 $Tv=w$，由单射 $v$ 唯一，令 $S(w)=v$。则 $TS=I_W$，且 $S(Tv)=v$ 给出 $ST=I_V$。
    
    **第三步（$S$ 线性）**：对 $w_1,w_2\in W$ 有 $T(Sw_1+Sw_2)=w_1+w_2$，即 $Sw_1+Sw_2$ 是唯一被 $T$ 送到 $w_1+w_2$ 的向量，故 $S(w_1+w_2)=Sw_1+Sw_2$；同法 $S(\lambda w)=\lambda S(w)$，故 $S$ 是线性映射。
    
    **结论**：$S\in\mathcal{L}(W,V)$ 且 $ST=I_V$、$TS=I_W$，故 $T$ 可逆。$\square$

!!! abstract "定理 5.2（等维时单射、满射、可逆三者等价）"
    设 $V,W$ 有限维且 $\dim V=\dim W$，$T\in\mathcal{L}(V,W)$。则 $T$ 可逆、$T$ 单射、$T$ 满射三者等价。

??? note "证明"
    **要证**：在 $\dim V=\dim W$ 下，单射、满射、可逆是同一件事。
    
    **已知**：定理 3.1（秩–零化度）；命题 2.2；子空间维数等于全空间维数时两者相等（由基的长度决定）。
    
    **第一步（单射给出满射）**：若 $T$ 单射，由命题 2.2 得 $\dim\mathrm{null}\,T=0$，由定理 3.1 得 $\dim\mathrm{range}\,T=\dim V=\dim W$；值域是 $W$ 的子空间且维数与 $W$ 相同，故 $\mathrm{range}\,T=W$。
    
    **第二步（满射给出单射）**：若 $T$ 满射，则 $\dim\mathrm{range}\,T=\dim W=\dim V$，由定理 3.1 得 $\dim\mathrm{null}\,T=0$，再由命题 2.2 得 $T$ 单射。
    
    **第三步（合成）**：既单射又满射的线性映射由定理 5.1 可逆；反过来可逆当然既单射又满射。
    
    **结论**：三个条件在等维情形下等价。注意维数相等这一前提不可省：$\mathcal{P}(\mathbb{R})$ 上的乘以 $x^2$ 是单射但不满射，后移算子是满射但不单射。$\square$

!!! abstract "定理 5.3（同构当且仅当维数相同）"
    两个有限维 $\mathbb{F}$-向量空间同构，当且仅当它们的维数相同。

??? note "证明"
    **要证**：同构等价于维数相等。
    
    **已知**：定理 5.1（可逆等价于单射且满射）；定理 3.1（秩–零化度）；定理 1.1（线性映射引理）。
    
    **第一步（同构蕴涵等维）**：设 $T:V\to W$ 是同构，则 $\mathrm{null}\,T=\{0\}$ 且 $\mathrm{range}\,T=W$，由定理 3.1 得 $\dim V=0+\dim W$。
    
    **第二步（等维蕴涵同构）**：设 $\dim V=\dim W=n$，取基 $v_1,\dots,v_n$ 与 $w_1,\dots,w_n$，由线性映射引理定义 $Tv_k=w_k$。$w_1,\dots,w_n$ 张成 $W$ 且无关，故 $T$ 满射、零空间平凡（即单射），由定理 5.1 同构。
    
    **结论**：有限维空间由维数这一个数完全分类；特别地每个 $n$ 维空间都同构于 $\mathbb{F}^n$。$\square$

!!! abstract "定理 5.4（线性映射空间的维数）"
    设 $V,W$ 有限维，则 $\mathcal{L}(V,W)$ 有限维且 $\dim\mathcal{L}(V,W)=(\dim V)(\dim W)$。

记 $\Phi(T)=\mathcal{M}(T)$。线性映射引理保证 $\Phi$ 既单射（在基上的值相同则 $T$ 相同）又满射（任给矩阵都能唯一造出 $T$），故 $\Phi:\mathcal{L}(V,W)\to\mathbb{F}^{m,n}$ 是同构；由定理 5.3 与 $\dim\mathbb{F}^{m,n}=mn$ 即得定理 5.4。

## 例题

!!! example "例 1（矩阵、零空间与值域）"
    设 $T\in\mathcal{L}(\mathbb{F}^2,\mathbb{F}^3)$ 由 $T(x,y)=(x+3y,\ 2x+5y,\ 7x+9y)$ 定义。求 $\mathcal{M}(T)$（标准基）、$\dim\mathrm{null}\,T$ 与 $\dim\mathrm{range}\,T$。

??? note "解答"
    $T(1,0)=(1,2,7)$，$T(0,1)=(3,5,9)$，故
    
    $$\mathcal{M}(T)=\begin{pmatrix}1&3\\2&5\\7&9\end{pmatrix}.$$
    
    零空间由 $x+3y=0$、$2x+5y=0$、$7x+9y=0$ 决定：由第一式 $x=-3y$，代入第二式得 $-y=0$，故 $y=0$、$x=0$，$\mathrm{null}\,T=\{0\}$。由定理 3.1，$\dim\mathrm{range}\,T=2-0=2$。故 $T$ 单射但不满射（像的维数 $2$ 小于 $\dim\mathbb{F}^3=3$），不可逆；对值域中的点，这三条方程唯一确定 $(x,y)$。$\square$

!!! example "例 2（微分算子的矩阵与秩–零化度）"
    设 $D\in\mathcal{L}(\mathcal{P}_4(\mathbb{R}),\mathcal{P}_3(\mathbb{R}))$ 为 $Dp=p'$，两端取标准基 $1,x,x^2,x^3$ 与 $1,x,x^2,x^3,x^4$。求 $\mathcal{M}(D)$，并验证定理 3.1。

??? note "解答"
    $D1=0$，$Dx=1$，$Dx^2=2x$，$Dx^3=3x^2$，$Dx^4=4x^3$，故
    
    $$\mathcal{M}(D)=\begin{pmatrix}0&1&0&0&0\\0&0&2&0&0\\0&0&0&3&0\\0&0&0&0&4\end{pmatrix}.$$
    
    $\mathrm{null}\,D$ 是全体常数，维数 $1$；$\mathrm{range}\,D$ 是全体次数不超过 $3$ 的多项式，维数 $4$。定义域维数 $5=1+4$，定理 3.1 成立。$D$ 不是单射（常数被压成 $0$），但它满射：每个次数不超过 $3$ 的多项式都是某个次数不超过 $4$ 的多项式的导数，例如 $x^3$ 是 $x^4/4$ 的导数。这与定理 3.1 完全一致——零化度为 $1$、定义域维数为 $5$，故值域维数为 $4$，恰等于 $\dim\mathcal{P}_3$。$\square$

!!! example "例 3（单侧逆在等维时自动是双侧逆）"
    设 $V$ 有限维，$S,T\in\mathcal{L}(V)$ 且 $ST=I$。证明 $TS=I$，从而 $S=T^{-1}$。

??? note "解答"
    先证 $T$ 单射：若 $Tv=0$，则 $v=Iv=(ST)v=S(Tv)=S0=0$。由定理 5.2，等维空间上的单射必可逆，故 $T^{-1}$ 存在。在 $ST=I$ 两边右乘 $T^{-1}$ 得 $S=T^{-1}$，于是 $TS=T^{-1}T=I$。$\square$

## 习题

1. 设 $T\in\mathcal{L}(\mathbb{F}^3,\mathbb{F}^2)$，$T(x,y,z)=(x+y,\ y+z)$。求 $\mathcal{M}(T)$（标准基）、$\mathrm{null}\,T$、$\mathrm{range}\,T$，并验证定理 3.1。
2. 设 $T\in\mathcal{L}(V,W)$ 是单射，$v_1,\dots,v_m\in V$ 线性无关。证明 $Tv_1,\dots,Tv_m$ 线性无关。
3. 设 $V$ 有限维，$T\in\mathcal{L}(V)$ 满足 $T^2=T$。证明 $V=\mathrm{range}\,T\oplus\mathrm{null}\,T$。

??? note "习题答案"
    **1.** $T(1,0,0)=(1,0)$，$T(0,1,0)=(1,1)$，$T(0,0,1)=(0,1)$，故 $\mathcal{M}(T)=\begin{pmatrix}1&1&0\\0&1&1\end{pmatrix}$。零空间由 $x+y=0$ 与 $y+z=0$ 决定，即 $(x,y,z)=y(-1,1,-1)$，故 $\dim\mathrm{null}\,T=1$。任给 $(a,b)$ 取 $y=0$、$x=a$、$z=b$，故 $T$ 满射，$\dim\mathrm{range}\,T=2$。于是 $3=1+2$，定理 3.1 成立。
    
    **2.** 设 $\sum_ka_kTv_k=0$，则 $T(\sum_ka_kv_k)=0$。由单射与命题 2.2，$\sum_ka_kv_k=0$；由 $v_1,\dots,v_m$ 的无关性，所有 $a_k=0$，故 $Tv_1,\dots,Tv_m$ 线性无关。
    
    **3.** 对任意 $v\in V$，写 $v=Tv+(v-Tv)$，其中 $Tv\in\mathrm{range}\,T$，而 $T(v-Tv)=Tv-T^2v=0$ 说明 $v-Tv\in\mathrm{null}\,T$，故 $V=\mathrm{range}\,T+\mathrm{null}\,T$。若 $w\in\mathrm{range}\,T\cap\mathrm{null}\,T$，则 $w=Tu$ 且 $Tw=0$，于是 $w=Tu=T^2u=T(Tu)=Tw=0$，交为 $\{0\}$。两子空间之交为 $\{0\}$ 时和是直和，故 $V=\mathrm{range}\,T\oplus\mathrm{null}\,T$。

## 相关页面

- 先修：[向量空间与基](axler-vector-spaces.md)
- 后续：[特征值与上三角化](axler-eigenvalues.md)
- 数值实现：[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)、[正交变换与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)、[最小二乘问题](../numerical-linear-algebra/least-squares.md)
- 算法视角：[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)

## 教材出处

教材：*Linear Algebra Done Right*（Axler，第 4 版，Springer 2024），第 3 章“Linear Maps”，PDF p.69–136。
