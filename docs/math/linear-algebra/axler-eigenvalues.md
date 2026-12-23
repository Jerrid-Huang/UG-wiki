# 特征值与上三角化

算子把空间映到自身，可以问哪些方向在它作用下只被伸缩。本页固定标量域 $\mathbb{F}$ 为 $\mathbb{R}$ 或 $\mathbb{C}$，如无特别说明，$V$ 是 $\mathbb{F}$ 上的有限维向量空间，$T\in\mathcal{L}(V)$ 为算子。我们先由不变子空间定义特征值与特征向量，只用基与多项式（不借助行列式）证明复空间上的算子必有特征值，再引入极小多项式，最后证明复空间上的算子都可上三角化且对角元恰为全部特征值。

!!! tip "前置与后续"
    前置：[向量空间与基](axler-vector-spaces.md)（基、维数与线性相关）和[线性映射与矩阵](axler-linear-maps.md)（零空间、秩–零化度定理、矩阵表示）。后续：[内积空间与谱定理](axler-inner-product.md)；特征值的近似计算见[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md)。

## 1. 不变子空间

!!! abstract "定义 1.1（不变子空间）"
    设 $T\in\mathcal{L}(V)$。子空间 $U\le V$ 称为在 $T$ 下**不变**（invariant）的，若 $u\in U$ 蕴涵 $Tu\in U$，即 $T(U)\subseteq U$；此时 $T|_U:U\to U$ 仍是算子，称为 $T$ 在 $U$ 上的**限制**（restriction）。

$\{0\}$ 与 $V$ 在任何算子下不变；一维子空间 $\operatorname{span}(v)$（$v\ne0$）不变，当且仅当 $Tv$ 是 $v$ 的标量倍。记 $I$ 为恒等算子，$\mathcal{P}(\mathbb{F})$ 为 $\mathbb{F}$ 上全体多项式；对 $p(z)=a_0+a_1z+\dots+a_mz^m$ 记 $p(T)=a_0I+a_1T+\dots+a_mT^m$。

!!! abstract "命题 1.1（$p(T)$ 的零空间与值域在 $T$ 下不变）"
    设 $T\in\mathcal{L}(V)$，$p\in\mathcal{P}(\mathbb{F})$，则 $\mathrm{null}\,p(T)$ 与 $\mathrm{range}\,p(T)$ 都在 $T$ 下不变。

??? note "证明"
    **要证**：$Tu\in\mathrm{null}\,p(T)$ 对 $u\in\mathrm{null}\,p(T)$ 成立，$Tv\in\mathrm{range}\,p(T)$ 对 $v\in\mathrm{range}\,p(T)$ 成立。
    
    **已知**：$p(T)$ 是 $T$ 的多项式，故 $p(T)T=Tp(T)$。
    
    **第一步（零空间）**：若 $p(T)u=0$，则 $p(T)(Tu)=T(p(T)u)=T0=0$，故 $Tu\in\mathrm{null}\,p(T)$。
    
    **第二步（值域）**：若 $v=p(T)w$，则 $Tv=Tp(T)w=p(T)(Tw)$，故 $Tv\in\mathrm{range}\,p(T)$。
    
    **结论**：两者的元素在 $T$ 下仍留在自身之内，故都在 $T$ 下不变。$\square$

## 2. 特征值与特征向量

!!! abstract "定义 2.1（特征值与特征向量）"
    设 $T\in\mathcal{L}(V)$。数 $\lambda\in\mathbb{F}$ 称为 $T$ 的**特征值**（eigenvalue），若存在 $v\in V$ 满足 $v\ne0$ 且 $Tv=\lambda v$；这样的 $v$ 称为属于 $\lambda$ 的**特征向量**（eigenvector）。

零向量不是特征向量：$T0=\lambda0$ 对每个 $\lambda$ 成立。由 $Tv=\lambda v$ 等价于 $(T-\lambda I)v=0$，特征值就是使 $\mathrm{null}(T-\lambda I)$ 非平凡的 $\lambda$。

!!! abstract "定理 2.1（特征值的等价刻画）"
    设 $V$ 有限维，$T\in\mathcal{L}(V)$，$\lambda\in\mathbb{F}$。下列条件等价：$\lambda$ 是 $T$ 的特征值；$T-\lambda I$ 不是单射；$T-\lambda I$ 不是满射；$T-\lambda I$ 不可逆。

??? note "证明"
    **要证**：这四条条件等价。
    
    **已知**：定义 2.1；[线性映射与矩阵](axler-linear-maps.md)的命题 2.2（单射与零空间）与定理 5.2（等维时单射、满射、可逆等价）。
    
    **第一步（特征值等价于不单射）**：$(T-\lambda I)v=0$ 有非零解，当且仅当 $\mathrm{null}(T-\lambda I)\ne\{0\}$，即 $T-\lambda I$ 不单射。
    
    **第二步（后三条等价）**：$T-\lambda I$ 是 $V$ 上的算子，而 $V$ 有限维，由[线性映射与矩阵](axler-linear-maps.md)的定理 5.2，其单射、满射、可逆三者等价；取否定即得后三条等价。
    
    **结论**：四条条件等价。$\square$

!!! abstract "命题 2.1（不同特征值的特征向量线性无关）"
    设 $T\in\mathcal{L}(V)$，$v_1,\dots,v_m$ 分别是属于互不相同的特征值 $\lambda_1,\dots,\lambda_m$ 的特征向量，则 $v_1,\dots,v_m$ 线性无关；特别地，$T$ 至多有 $\dim V$ 个互不相同的特征值。

??? note "证明"
    **要证**：属于互不相同特征值的这些特征向量线性无关。
    
    **已知**：$v_k\ne0$，$Tv_k=\lambda_kv_k$，$\lambda_k$ 两两不同。
    
    **第一步（取最短反例）**：若结论不成立，取长度 $r\ge2$ 最小的相关列表 $v_1,\dots,v_r$（对应特征值 $\lambda_1,\dots,\lambda_r$），则存在不全为零的 $a_1,\dots,a_r$ 使 $\sum_ka_kv_k=0$；由 $r$ 的最小性，每个 $a_k\ne0$。
    
    **第二步（作用 $T-\lambda_rI$）**：两边作用 $T-\lambda_rI$；由 $Tv_k=\lambda_kv_k$ 得 $(T-\lambda_rI)v_k=(\lambda_k-\lambda_r)v_k$，故 $\sum_{k<r}a_k(\lambda_k-\lambda_r)v_k=0$；系数 $a_k(\lambda_k-\lambda_r)\ne0$，于是 $v_1,\dots,v_{r-1}$ 是更短的相关列表，矛盾。
    
    **结论**：列表线性无关；又由[向量空间与基](axler-vector-spaces.md)的定理 3.1（替换定理），无关列表长度不超过 $\dim V$，故不同特征值的个数不超过 $\dim V$。$\square$

## 3. 复向量空间上特征值的存在性

实空间上可以没有特征值（例如平面上的旋转），复空间则必有。下面不用行列式：把 $v,Tv,\dots,T^nv$ 的线性相关写成 $p(T)v=0$，再用代数基本定理拆出一次因式。

!!! abstract "定理 3.1（复向量空间上算子必有特征值）"
    设 $V$ 是非零有限维复向量空间，$T\in\mathcal{L}(V)$，则 $T$ 有特征值。

??? note "证明"
    **要证**：存在 $\lambda\in\mathbb{C}$ 与非零 $v\in V$ 使 $Tv=\lambda v$。
    
    **已知**：$\dim V=n$，故对任意 $v$，$v,Tv,\dots,T^nv$ 线性相关（[向量空间与基](axler-vector-spaces.md)的定理 3.1）；代数基本定理：非常数复系数多项式有零点，且可写 $p(z)=(z-\lambda)q(z)$。
    
    **第一步（造零化多项式）**：取 $v\ne0$。由 $v,Tv,\dots,T^nv$ 线性相关，存在次数至少为 $1$ 的多项式 $r$ 使 $r(T)v=0$；在所有满足 $p(T)v=0$ 的非常数多项式中取次数最小者 $p$。
    
    **第二步（拆出一次因式）**：取 $p$ 的零点 $\lambda$，写 $p(z)=(z-\lambda)q(z)$，则 $(T-\lambda I)(q(T)v)=p(T)v=0$。
    
    **第三步（验证 $q(T)v\ne0$）**：若 $q(T)v=0$，则 $q$ 是次数更小且满足 $q(T)v=0$ 的多项式（$q$ 为常数时，由 $q\ne0$ 与 $v\ne0$ 矛盾），与 $p$ 的最小性矛盾。故 $q(T)v\ne0$，且 $T(q(T)v)=\lambda q(T)v$。
    
    **结论**：$\lambda$ 是 $T$ 的特征值，$q(T)v$ 是对应的特征向量。$\square$

定理中的「复」与「有限维」都不可删：$\mathbb{R}$ 上旋转 $R(w,z)=(-z,w)$ 没有特征值；无限维的 $\mathcal{P}(\mathbb{C})$ 上 $(Sp)(z)=zp(z)$ 使 $Sp$ 的次数比 $p$ 大 $1$（$p\ne0$），故也没有特征值。

## 4. 极小多项式

满足 $p(T)=0$ 的多项式 $p$ 称为 $T$ 的**零化多项式**（annihilating polynomial）；最高次项系数为 $1$ 的多项式称为**首一**（monic）的，$\deg p$ 表示次数。下面的定理说明有限维空间上零化多项式总存在，并找出其中次数最小者。

!!! abstract "定理 4.1（首一零化多项式的存在唯一与次数界）"
    设 $V$ 有限维，$T\in\mathcal{L}(V)$。则存在唯一的次数最小的首一零化多项式 $p$，且 $\deg p\le\dim V$。

??? note "证明"
    **要证**：存在次数不超过 $\dim V$ 的首一零化多项式，且次数最小者唯一。
    
    **已知**：对 $\dim V$ 归纳（$\dim V=0$ 时取 $p=1$）；线性相关引理（[向量空间与基](axler-vector-spaces.md)的命题 3.1）；命题 1.1（$\mathrm{range}\,q(T)$ 在 $T$ 下不变）。
    
    **第一步（对一个向量造零化多项式）**：取 $v\ne0$，取最小的 $m\le\dim V$ 使 $v,\dots,T^mv$ 线性相关，则 $v,\dots,T^{m-1}v$ 线性无关，且存在 $c_0,\dots,c_{m-1}$ 使 $c_0v+\dots+c_{m-1}T^{m-1}v+T^mv=0$。令 $q(z)=c_0+\dots+c_{m-1}z^{m-1}+z^m$，则 $q(T)v=0$。
    
    **第二步（$q(T)$ 的零空间与值域）**：对每个 $k$ 有 $q(T)(T^kv)=T^k(q(T)v)=0$，故 $\operatorname{span}(v,\dots,T^{m-1}v)\subseteq\mathrm{null}\,q(T)$；由秩–零化度定理（[线性映射与矩阵](axler-linear-maps.md)的定理 3.1）得 $\dim\mathrm{range}\,q(T)\le\dim V-m<\dim V$。
    
    **第三步（对限制算子归纳）**：$\mathrm{range}\,q(T)$ 在 $T$ 下不变（命题 1.1），故对 $T|_{\mathrm{range}\,q(T)}$ 用归纳假设，得首一多项式 $s$ 使 $s\big(T|_{\mathrm{range}\,q(T)}\big)=0$ 且 $\deg s\le\dim V-m$。于是对任意 $u$ 有 $(sq)(T)u=s(T)(q(T)u)=0$，故 $sq$ 是次数不超过 $\dim V$ 的首一零化多项式。
    
    **结论**：首一零化多项式存在。若 $p,r$ 都取最小次数且首一，则 $(p-r)(T)=0$ 且 $\deg(p-r)<\deg p$；若 $p-r\ne0$，除以首项系数得次数更小的首一零化多项式，矛盾，故 $p=r$。$\square$

!!! abstract "定义 4.1（极小多项式）"
    设 $V$ 有限维，$T\in\mathcal{L}(V)$。定理 4.1 中唯一的次数最小的首一零化多项式称为 $T$ 的**极小多项式**（minimal polynomial）。

极小多项式是 $T$ 所满足的最短多项式方程。

!!! abstract "定理 4.2（特征值恰为极小多项式的零点）"
    设 $V$ 有限维，$T\in\mathcal{L}(V)$，$p$ 为极小多项式。则 (a) $p$ 的零点恰为 $T$ 的特征值；(b) 若 $V$ 是复向量空间，则 $p(z)=(z-\lambda_1)\cdots(z-\lambda_m)$，其中 $\lambda_1,\dots,\lambda_m$ 列出 $T$ 的全部特征值（允许重复）。

??? note "证明"
    **要证**：(a) $p$ 的零点与 $T$ 的特征值互相包含；(b) 复情形下 $p$ 分解为一次因式之积。
    
    **已知**：极小多项式的定义；若 $p(\lambda)=0$，则 $p(z)=(z-\lambda)q(z)$，其中 $q$ 首一且 $\deg q<\deg p$；$Tv=\lambda v$ 时 $T^kv=\lambda^kv$。
    
    **第一步（零点给出特征值）**：设 $p(\lambda)=0$，写 $p(z)=(z-\lambda)q(z)$。若 $q(T)=0$，则 $q$ 是次数更小的首一零化多项式，与极小性矛盾，故 $q(T)\ne0$；于是有 $v$ 使 $q(T)v\ne0$。又 $(T-\lambda I)(q(T)v)=p(T)v=0$，故非零向量 $q(T)v$ 属于 $\mathrm{null}(T-\lambda I)$，即 $\lambda$ 是特征值。
    
    **第二步（特征值给出零点）**：若 $Tv=\lambda v$（$v\ne0$），则 $p(T)v=p(\lambda)v$；由 $p(T)=0$ 与 $v\ne0$ 得 $p(\lambda)=0$。
    
    **第三步（复情形的分解）**：若 $V$ 为复空间，由代数基本定理，$p$ 分解为一次因式之积；由 (a)，这些因式的零点正是全体特征值，故 (b) 成立。
    
    **结论**：$T$ 的特征值集等于 $p$ 的零点集；复情形下极小多项式由特征值决定。$\square$

!!! abstract "命题 4.1（零化多项式是极小多项式的倍式）"
    设 $V$ 有限维，$T\in\mathcal{L}(V)$，$p$ 为极小多项式，$q\in\mathcal{P}(\mathbb{F})$。则 $q(T)=0$ 当且仅当存在 $s\in\mathcal{P}(\mathbb{F})$ 使 $q=ps$。

??? note "证明"
    **要证**：$q(T)=0$ 当且仅当 $p\mid q$。
    
    **已知**：$p$ 是极小多项式；多项式的带余除法。
    
    **第一步（$q=ps$ 的情形）**：若 $q=ps$，则 $q(T)=p(T)s(T)=0$。
    
    **第二步（$q(T)=0$ 的情形）**：写 $q=ps+r$，其中 $\deg r<\deg p$。由 $q(T)=0$ 与 $p(T)=0$ 得 $r(T)=0$；若 $r\ne0$，除以首项系数得次数小于 $\deg p$ 的首一零化多项式，与极小性矛盾，故 $r=0$。
    
    **结论**：$q(T)=0$ 当且仅当 $p\mid q$。$\square$

## 5. 上三角化

!!! abstract "定义 5.1（上三角矩阵）"
    设 $A=(A_{i,j})$ 是 $n\times n$ 矩阵。若对所有 $i>j$ 都有 $A_{i,j}=0$，则称 $A$ 为**上三角矩阵**（upper triangular matrix）。

上三角矩阵对应一条逐步扩张的不变子空间链，对角元记录特征值信息。

!!! abstract "定理 5.1（上三角矩阵的等价刻画）"
    设 $T\in\mathcal{L}(V)$，$v_1,\dots,v_n$ 是 $V$ 的基。则下列等价：(a) $T$ 关于这组基的矩阵是上三角矩阵；(b) 每个 $\operatorname{span}(v_1,\dots,v_k)$ 都在 $T$ 下不变；(c) $Tv_k\in\operatorname{span}(v_1,\dots,v_k)$ 对每个 $k$ 成立。

??? note "证明"
    **要证**：(a) $\Rightarrow$ (b) $\Rightarrow$ (c) $\Rightarrow$ (a)。
    
    **已知**：记 $A=\mathcal{M}(T)$（[线性映射与矩阵](axler-linear-maps.md)的定义 4.1，关于基 $v_1,\dots,v_n$），其第 $k$ 列是 $Tv_k$ 的坐标；$A$ 上三角即这些坐标中下标大于列号的分量为 $0$。
    
    **第一步（(a) $\Rightarrow$ (b)）**：若 $A$ 上三角，则 $Tv_j=A_{1,j}v_1+\dots+A_{j,j}v_j\in\operatorname{span}(v_1,\dots,v_j)$；对 $j\le k$ 它属于 $\operatorname{span}(v_1,\dots,v_k)$，由线性性该子空间在 $T$ 下不变。
    
    **第二步（(b) $\Rightarrow$ (c)）**：由 $v_k\in\operatorname{span}(v_1,\dots,v_k)$ 与不变性直接得 $Tv_k\in\operatorname{span}(v_1,\dots,v_k)$。
    
    **第三步（(c) $\Rightarrow$ (a)）**：$Tv_k$ 只用前 $k$ 个基向量，故 $A$ 的第 $k$ 列从第 $k+1$ 位起全为 $0$；对每个 $k$ 成立，故 $A$ 上三角。
    
    **结论**：三条条件等价。$\square$

!!! abstract "命题 5.1（上三角矩阵满足的多项式方程）"
    设 $T\in\mathcal{L}(V)$ 关于基 $v_1,\dots,v_n$ 的矩阵为上三角，对角元为 $\lambda_1,\dots,\lambda_n$，则
    
    $$(T-\lambda_1I)(T-\lambda_2I)\cdots(T-\lambda_nI)=0.$$

??? note "证明"
    **要证**：上述乘积是零算子。
    
    **已知**：由上三角且对角元为 $\lambda_k$，对 $k\ge2$ 有 $(T-\lambda_kI)v_k\in\operatorname{span}(v_1,\dots,v_{k-1})$；各 $T-\lambda_jI$ 两两交换，故因子可重排。
    
    **第一步（$k=1$）**：$Tv_1=\lambda_1v_1$ 给出 $(T-\lambda_1I)v_1=0$，故含因子 $T-\lambda_1I$ 的乘积把 $v_1$ 送到 $0$。
    
    **第二步（归纳）**：设 $P_k=(T-\lambda_1I)\cdots(T-\lambda_kI)$ 把 $\operatorname{span}(v_1,\dots,v_k)$ 送到 $0$。对 $v_{k+1}$，令 $u=(T-\lambda_{k+1}I)v_{k+1}\in\operatorname{span}(v_1,\dots,v_k)$，由交换性 $P_{k+1}v_{k+1}=P_ku=0$；对 $w\in\operatorname{span}(v_1,\dots,v_k)$，$(T-\lambda_{k+1}I)w$ 仍在其中（定理 5.1），故 $P_{k+1}w=P_k(T-\lambda_{k+1}I)w=0$。
    
    **结论**：取 $k=n$，乘积把每个基向量送到 $0$，故为零算子。$\square$

!!! abstract "定理 5.2（对角元即全部特征值）"
    设 $T\in\mathcal{L}(V)$ 关于基 $v_1,\dots,v_n$ 的矩阵为上三角，对角元为 $\lambda_1,\dots,\lambda_n$，则 $T$ 的特征值恰为 $\lambda_1,\dots,\lambda_n$（可能有重复）。

??? note "证明"
    **要证**：每个对角元都是特征值，且 $T$ 没有别的特征值。
    
    **已知**：定理 5.1（$\operatorname{span}(v_1,\dots,v_k)$ 不变）；命题 5.1；命题 4.1；定理 4.2；秩–零化度定理（[线性映射与矩阵](axler-linear-maps.md)的定理 3.1）。
    
    **第一步（对角元都是特征值）**：$Tv_1=\lambda_1v_1$。对 $k\ge2$，由上三角性，$T-\lambda_kI$ 把 $\operatorname{span}(v_1,\dots,v_k)$ 映入 $\operatorname{span}(v_1,\dots,v_{k-1})$；从 $k$ 维到 $k-1$ 维的线性映射不可能单射，故存在非零 $v\in\operatorname{span}(v_1,\dots,v_k)$ 使 $Tv=\lambda_kv$。
    
    **第二步（没有别的特征值）**：令 $q(z)=(z-\lambda_1)\cdots(z-\lambda_n)$，由命题 5.1 得 $q(T)=0$，故极小多项式 $p$ 整除 $q$；由定理 4.2，$T$ 的特征值是 $p$ 的零点，从而是 $q$ 的零点，即都在 $\lambda_1,\dots,\lambda_n$ 之中。
    
    **结论**：特征值集合恰为对角元集合。$\square$

!!! abstract "定理 5.3（上三角化的充要条件）"
    设 $V$ 有限维，$T\in\mathcal{L}(V)$。则 $T$ 关于某组基有上三角矩阵，当且仅当 $T$ 的极小多项式可写成 $(z-\lambda_1)\cdots(z-\lambda_m)$（$\lambda_k\in\mathbb{F}$），即分解为一次因式之积。

??? note "证明"
    **要证**：$T$ 可上三角化，当且仅当极小多项式分解为一次因式之积。
    
    **已知**：命题 5.1、命题 4.1、命题 1.1、定理 5.1。
    
    **第一步（$\Rightarrow$）**：设 $T$ 关于某组基的矩阵上三角，对角元为 $\alpha_1,\dots,\alpha_n$，并令 $q(z)=\prod_k(z-\alpha_k)$。由命题 5.1 得 $q(T)=0$，故极小多项式整除 $q$，从而分解为一次因式之积。
    
    **第二步（$\Leftarrow$，对极小多项式的次数 $m$ 归纳）**：设 $p(z)=(z-\lambda_1)\cdots(z-\lambda_m)$。$m=1$ 时 $T=\lambda_1I$，任何基下矩阵都是对角阵。设 $m>1$，令 $U=\mathrm{range}(T-\lambda_mI)$。因 $m>1$ 时 $U\ne\{0\}$，由命题 1.1 它在 $T$ 下不变，且由 $p(T)=0$ 与因子的交换性，$(T-\lambda_1I)\cdots(T-\lambda_{m-1}I)$ 在 $U$ 上为零；由命题 4.1，$T|_U$ 的极小多项式整除 $(z-\lambda_1)\cdots(z-\lambda_{m-1})$，因而也分解为一次因式之积，次数至多 $m-1$；由归纳假设，$U$ 有上三角基 $u_1,\dots,u_M$。
    
    **第三步（扩充到 $V$）**：将 $u_1,\dots,u_M$ 扩充为 $V$ 的基 $u_1,\dots,u_M,v_1,\dots,v_N$。对每个 $j$ 有 $Tu_j\in\operatorname{span}(u_1,\dots,u_j)$；对每个 $k$ 有 $Tv_k=(T-\lambda_mI)v_k+\lambda_mv_k$，第一项在 $U$ 中、第二项是 $v_k$ 的倍数，故 $Tv_k\in\operatorname{span}(u_1,\dots,u_M,v_1,\dots,v_k)$。由定理 5.1，$T$ 关于这组基的矩阵上三角。
    
    **结论**：极小多项式分解为一次因式之积，当且仅当 $T$ 可上三角化。$\square$

!!! abstract "推论 5.1（复向量空间上的算子都能上三角化）"
    设 $V$ 是非零有限维复向量空间，$T\in\mathcal{L}(V)$，则 $T$ 关于某组基有上三角矩阵，且对角元恰为它的全部特征值。

??? note "证明"
    **要证**：复情形下定理 5.3 的条件自动满足。
    
    **已知**：定理 5.3、定理 4.2(b)、定理 5.2。
    
    **第一步（极小多项式分解）**：由定理 4.2(b)，极小多项式 $p(z)=(z-\lambda_1)\cdots(z-\lambda_m)$，其中 $\lambda_k$ 是 $T$ 的全部特征值。
    
    **第二步（上三角化与对角元）**：由定理 5.3，$T$ 关于某组基有上三角矩阵；由定理 5.2，其对角元正是全部特征值。
    
    **结论**：复空间上每个算子都可上三角化，且对角元列出全部特征值。$\square$

## 例题

!!! example "例 1（求特征值与特征向量）"
    设 $T\in\mathcal{L}(\mathbb{R}^2)$ 由 $T(x,y)=(2x+y,\ x+2y)$ 定义。求 $T$ 的特征值与对应的特征向量。

??? note "解答"
    关于标准基的矩阵为 $\begin{pmatrix}2&1\\1&2\end{pmatrix}$，故特征值由 $(T-\lambda I)(x,y)=0$ 决定，即
    
    $$(2-\lambda)x+y=0,\qquad x+(2-\lambda)y=0.$$
    
    两式相减得 $(1-\lambda)(x-y)=0$。若 $x=y$，第一式给出 $(3-\lambda)x=0$，由 $(x,y)\ne(0,0)$ 得 $x\ne0$，故 $\lambda=3$，对应特征向量为 $t(1,1)$（$t\ne0$）；若 $x\ne y$，则 $\lambda=1$，第一式给出 $x+y=0$，对应特征向量为 $t(1,-1)$（$t\ne0$）。

!!! example "例 2（上三角矩阵直接读出特征值）"
    设 $T\in\mathcal{L}(\mathbb{R}^3)$ 由 $T(x,y,z)=(2x+y,\ 5y+3z,\ 8z)$ 定义。求 $T$ 的全部特征值与特征向量。

??? note "解答"
    $T$ 关于标准基的矩阵 $\begin{pmatrix}2&1&0\\0&5&3\\0&0&8\end{pmatrix}$ 已上三角，由定理 5.2，特征值为 $2,5,8$。分别解 $(T-\lambda I)v=0$：$\lambda=2$ 时 $(y,\ 3y+3z,\ 6z)=0$，得 $y=z=0$，特征向量可取 $(1,0,0)$；$\lambda=5$ 时 $(-3x+y,\ 3z,\ 3z)=0$，得 $z=0$、$y=3x$，可取 $(1,3,0)$；$\lambda=8$ 时 $(-6x+y,\ -3y+3z,\ 0)=0$，得 $y=6x$、$z=6x$，可取 $(1,6,6)$。

## 习题

1. 设 $T\in\mathcal{L}(\mathbb{R}^2)$，$T(w,z)=(-z,w)$。证明 $T$ 在 $\mathbb{R}$ 上没有特征值；再把 $T$ 看作 $\mathbb{C}^2$ 上的算子，求它的特征值与特征向量。
2. 设 $V$ 有限维，$T\in\mathcal{L}(V)$，$p$ 是 $T$ 的极小多项式。证明 $T$ 不可逆当且仅当 $p$ 的常数项为 $0$。

??? note "习题答案"
    **1.** 在 $\mathbb{R}$ 上，$T(w,z)=\lambda(w,z)$ 给出 $-z=\lambda w$、$w=\lambda z$，故 $\lambda^2z=-z$；由 $(w,z)\ne(0,0)$ 得 $z\ne0$（否则 $w=0$），于是 $\lambda^2=-1$，无实数解。在 $\mathbb{C}$ 上 $\lambda=\pm i$：$\lambda=i$ 时 $w=iz$，特征向量为 $(i,1)$ 的非零倍数；$\lambda=-i$ 时 $w=-iz$，特征向量为 $(-i,1)$ 的非零倍数。
    
    **2.** 由定理 4.2，$0$ 是 $p$ 的零点当且仅当 $0$ 是 $T$ 的特征值；由定理 2.1，$0$ 是特征值当且仅当 $T$ 不可逆。而 $p(0)$ 正是 $p$ 的常数项。

## 相关页面

- 先修：[向量空间与基](axler-vector-spaces.md)、[线性映射与矩阵](axler-linear-maps.md)
- 后续：[内积空间与谱定理](axler-inner-product.md)、[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md)、[图矩阵与图空间](../graph/graph-matrix.md)
- 数值与专题：[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)（谱半径）、[古典迭代法](../numerical-linear-algebra/classical-iteration.md)、[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)、[λ-矩阵、最小多项式与 Jordan 标准形](jordan-lambda-matrix.md)、[术语表（中英对照）](../../appendix/glossary.md)
