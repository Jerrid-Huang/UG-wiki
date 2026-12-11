# 特征值与上三角化

算子把空间映到自身，于是可以问：哪些方向在算子作用下只是被拉伸，而不改变？本页定义不变子空间、特征值与特征向量，按 Axler 的路线——只用基与多项式、不碰行列式——证明复向量空间上的算子必有特征值，再引入极小多项式，最后说明复空间上每个算子都能化成上三角矩阵，且对角线正好列出全部特征值。

!!! tip "前置与后续"
    前置：[向量空间与基](axler-vector-spaces.md)（基、维数、直和）与 [线性映射与矩阵](axler-linear-maps.md)（秩–零化度定理、矩阵表示）。后续：[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md)讨论幂法、QR 算法等近似手段；谱在图论中的应用见[图矩阵与图空间](../../graph/graph-matrix.md)。

## 1. 不变子空间

!!! abstract "定义 1.1（算子与不变子空间）"
    $\mathcal{L}(V)$ 中的元素称为**算子**（operator）。子空间 $U\le V$ 称为在 $T$ 下**不变**（invariant）的，若 $u\in U$ 蕴涵 $Tu\in U$，即 $T(U)\subseteq U$；此时 $T|_U:U\to U$ 仍是算子，称为 $T$ 在 $U$ 上的**限制**。

$\{0\}$ 与 $V$ 在任何算子下都不变。一维不变子空间与特征向量的关系最要紧：$\mathrm{span}(v)$（$v\ne0$）不变，意味着 $Tv=\lambda v$，即 $v$ 是被算子「拉长」的方向。把算子限制到不变子空间上，就把大问题拆成小问题，这也是后面归纳法证明的支点。

!!! abstract "命题 1.1（$p(T)$ 的零空间与值域在 $T$ 下不变）"
    设 $T\in\mathcal{L}(V)$，$p\in\mathcal{P}(\mathbb{F})$，则 $\mathrm{null}\,p(T)$ 与 $\mathrm{range}\,p(T)$ 都在 $T$ 下不变。

??? note "证明"
    **要证**：$u\in\mathrm{null}\,p(T)$ 时 $Tu\in\mathrm{null}\,p(T)$；$v\in\mathrm{range}\,p(T)$ 时 $Tv\in\mathrm{range}\,p(T)$。
    
    **已知**：$p(T)$ 是 $T$ 的幂的线性组合，故 $p(T)T=Tp(T)$（$T$ 与每个 $T^k$ 都交换）。
    
    **第一步（零空间）**：若 $p(T)u=0$，则 $p(T)(Tu)=T(p(T)u)=T0=0$，故 $Tu\in\mathrm{null}\,p(T)$。
    
    **第二步（值域）**：若 $v=p(T)w$，则 $Tv=Tp(T)w=p(T)(Tw)$，仍是 $p(T)$ 的某个像，故 $Tv\in\mathrm{range}\,p(T)$。
    
    **结论**：两者的像都留在自身之内，故都在 $T$ 下不变。$\square$

## 2. 特征值与特征向量

!!! abstract "定义 2.1（特征值与特征向量）"
    设 $T\in\mathcal{L}(V)$。数 $\lambda\in\mathbb{F}$ 称为 $T$ 的**特征值**（eigenvalue），若存在 $v\in V$ 满足 $v\ne0$ 且 $Tv=\lambda v$；这样的 $v$ 称为对应 $\lambda$ 的**特征向量**（eigenvector）。

要求 $v\ne0$ 是必要的：$T0=\lambda0$ 对每个 $\lambda$ 都成立，若允许零向量则一切数都是特征值。$Tv=\lambda v$ 等价于 $(T-\lambda I)v=0$，于是特征值问题被翻译成「$T-\lambda I$ 的零空间非平凡」。

!!! abstract "定理 2.1（特征值的等价刻画）"
    设 $V$ 有限维，$T\in\mathcal{L}(V)$，$\lambda\in\mathbb{F}$。则下列条件等价：$\lambda$ 是 $T$ 的特征值；$T-\lambda I$ 不是单射；$T-\lambda I$ 不是满射；$T-\lambda I$ 不可逆。

??? note "证明"
    **要证**：四条等价。
    
    **已知**：特征值的定义 2.1；线性映射单射当且仅当其零空间为 $\{0\}$；有限维空间上等维线性映射的单射、满射、可逆三者等价（秩–零化度定理的推论，见[线性映射与矩阵](axler-linear-maps.md)）；$I$ 是恒等算子，故 $T-\lambda I\in\mathcal{L}(V)$。
    
    **第一步（特征值等价于不单射）**：$Tv=\lambda v$ 与 $(T-\lambda I)v=0$ 是同一方程，故存在非零解 $v$ 当且仅当 $\mathrm{null}(T-\lambda I)\ne\{0\}$，由「单射等价于零空间平凡」即 $T-\lambda I$ 不单射。
    
    **第二步（后三条等价）**：$V$ 有限维且定义域与目标空间相同，由「等维线性映射的单射、满射、可逆三者等价」，$T-\lambda I$ 满足其中一条即满足全部，取否定即得「不单射、不满射、不可逆」三者等价。
    
    **结论**：四条条件等价，故判断特征值可以任选其一。$\square$

!!! abstract "命题 2.1（不同特征值的特征向量线性无关）"
    设 $T\in\mathcal{L}(V)$，$v_1,\dots,v_m$ 分别是属于互不相同的特征值 $\lambda_1,\dots,\lambda_m$ 的特征向量，则 $v_1,\dots,v_m$ 线性无关。由此，有限维空间上的算子至多有 $\dim V$ 个互不相同的特征值。

??? note "证明"
    **要证**：属于不同特征值的特征向量构成的列表线性无关。
    
    **已知**：特征向量非零；$Tv_k=\lambda_kv_k$；$\lambda_1,\dots,\lambda_m$ 两两不同；$(T-\lambda_mI)v_k=(\lambda_k-\lambda_m)v_k$。
    
    **第一步（反设最短相关列表）**：若结论不成立，取元素个数 $m\ge2$ 最小的相关列表，则存在不全为零的 $a_1,\dots,a_m$ 使 $\sum_ka_kv_k=0$；由 $m$ 的最小性，每个 $a_k$ 都不为 $0$（否则已有更短的相关列表）。
    
    **第二步（作用 $T-\lambda_mI$）**：两边作用 $T-\lambda_mI$，得 $\sum_{k<m}a_k(\lambda_k-\lambda_m)v_k=0$。由于 $\lambda_k\ne\lambda_m$ 且 $a_k\ne0$，系数 $a_k(\lambda_k-\lambda_m)$ 全不为零，于是 $v_1,\dots,v_{m-1}$ 是更短的相关列表，与 $m$ 的最小性矛盾。
    
    **结论**：列表线性无关；又无关列表长度不超过 $\dim V$（替换定理），故特征值个数不超过 $\dim V$。$\square$

## 3. 复向量空间上特征值的存在性

实空间上没有特征值的算子比比皆是（旋转 $90^\circ$），复空间则不同。课本不用行列式，而是把「$v,Tv,\dots,T^nv$ 必相关」翻译成一个零化多项式，再用代数基本定理把它拆出一个一次因式——这个一次因式就给出特征值。

!!! abstract "定理 3.1（复向量空间上算子必有特征值）"
    设 $V$ 是非零有限维复向量空间，$T\in\mathcal{L}(V)$，则 $T$ 有特征值。

??? note "证明"
    **要证**：存在 $\lambda\in\mathbb{C}$ 与非零 $v\in V$ 使 $Tv=\lambda v$。
    
    **已知**：$\dim V=n$，故任何长度超过 $n$ 的列表线性相关（替换定理）；代数基本定理：非常数复系数多项式必有零点，且 $p(\lambda)=0$ 时可写 $p(z)=(z-\lambda)q(z)$；对多项式有 $p(T)v=(T-\lambda I)\big(q(T)v\big)$。
    
    **第一步（造一个零化多项式）**：取 $v\ne0$，列表 $v,Tv,\dots,T^nv$ 长度为 $n+1$，故存在不全为零的 $c_0,\dots,c_n$ 使 $c_0v+c_1Tv+\dots+c_nT^nv=0$。取次数最小的非常数多项式 $p$ 使 $p(T)v=0$，则 $p$ 存在。
    
    **第二步（拆出一次因式）**：由代数基本定理取 $p$ 的零点 $\lambda$，写 $p(z)=(z-\lambda)q(z)$。于是
    
    $$0=p(T)v=(T-\lambda I)\big(q(T)v\big).$$
    
    **第三步（验证 $q(T)v\ne0$）**：$q$ 的次数小于 $p$ 的最小次数，故 $q(T)v\ne0$——否则 $q$ 就是次数更小的零化多项式。于是 $q(T)v$ 是非零向量，且被 $T-\lambda I$ 送到 $0$，即 $T\big(q(T)v\big)=\lambda\,q(T)v$。
    
    **结论**：$\lambda$ 是 $T$ 的特征值，$q(T)v$ 是对应的特征向量。$\square$

定理中的「复」与「有限维」两个假设都不能删。$\mathbb{F}=\mathbb{R}$ 时 $T(w,z)=(-z,w)$ 没有特征值；有限维也不能删——在无限维的 $\mathcal{P}(\mathbb{C})$ 上，$(Tp)(z)=zp(z)$ 把 $p$ 的次数抬高一次，$Tp$ 永远不是 $p$ 的标量倍，故没有特征值。存在性失效的根源都是「代数基本定理不再保证一次因式落在 $\mathbb{F}$ 内」或「多项式不再有最小次数」。

## 4. 极小多项式

!!! abstract "定理 4.1（极小多项式的存在唯一与次数界）"
    设 $V$ 有限维，$T\in\mathcal{L}(V)$。则存在唯一的次数最小的**首一**多项式 $p$（最高次项系数为 $1$）使 $p(T)=0$，且 $\deg p\le\dim V$。

??? note "证明"
    **要证**：存在次数不超过 $\dim V$ 的首一零化多项式，且次数最小者唯一。
    
    **已知**：对 $\dim V$ 作归纳（$\dim V=0$ 时 $I=0$，取 $p=1$ 即可）；线性相关引理（相关列表中必有一个向量落在前面诸向量的张成里）；命题 1.1（$\mathrm{range}\,q(T)$ 在 $T$ 下不变）。
    
    **第一步（对一个向量造零化多项式）**：取 $v\ne0$。列表 $v,Tv,\dots,T^{\dim V}v$ 长 $\dim V+1$，必相关；由线性相关引理，存在最小的 $m\le\dim V$ 与 $c_0,\dots,c_{m-1}$ 使 $c_0v+\dots+c_{m-1}T^{m-1}v+T^mv=0$。令 $q(z)=c_0+\dots+c_{m-1}z^{m-1}+z^m$，则 $q(T)v=0$，且 $v,Tv,\dots,T^{m-1}v$ 线性无关。
    
    **第二步（$q(T)$ 的核与像）**：对任意 $k$ 有 $q(T)(T^kv)=T^k(q(T)v)=0$，故 $\mathrm{span}(v,\dots,T^{m-1}v)\subseteq\mathrm{null}\,q(T)$，于是 $\dim\mathrm{range}\,q(T)=\dim V-\dim\mathrm{null}\,q(T)\le\dim V-m$。
    
    **第三步（对限制算子归纳）**：$\mathrm{range}\,q(T)$ 在 $T$ 下不变，故 $T$ 在其上有定义。若 $\dim\mathrm{range}\,q(T)<\dim V$，由归纳假设存在首一 $s$ 使 $s\big(T|_{\mathrm{range}\,q(T)}\big)=0$ 且 $\deg s\le\dim V-m$。对任意 $u$ 有 $(sq)(T)u=s(T)\big(q(T)u\big)=0$，故 $sq$ 是首一零化多项式，次数不超过 $\dim V$。
    
    **结论**：次数最小的首一零化多项式存在。若 $p,r$ 都取到最小次数且首一，则 $(p-r)(T)=0$ 而 $\deg(p-r)<\deg p$；若 $p-r\ne0$，除以首项系数就得到次数更小的首一零化多项式，矛盾，故 $p=r$。$\square$

!!! abstract "定义 4.2（极小多项式）"
    设 $V$ 有限维，$T\in\mathcal{L}(V)$。定理 4.1 中唯一的最小次数首一零化多项式称为 $T$ 的**极小多项式**（minimal polynomial）。

!!! abstract "定理 4.2（特征值恰为极小多项式的零点）"
    设 $V$ 有限维，$T\in\mathcal{L}(V)$，$p$ 为极小多项式。则 (a) $p$ 的零点恰为 $T$ 的特征值；(b) 若 $V$ 是复向量空间，则 $p(z)=(z-\lambda_1)\cdots(z-\lambda_m)$，其中 $\lambda_1,\dots,\lambda_m$ 列出 $T$ 的全部特征值（允许重复）。

??? note "证明"
    **要证**：(a) 零点与特征值互相包含；(b) 由 (a) 与代数基本定理得到分解。
    
    **已知**：极小多项式是次数最小的首一零化多项式；若 $p(\lambda)=0$ 则 $p(z)=(z-\lambda)q(z)$，$q$ 首一且次数更小；$T^kv=\lambda^kv$ 当 $Tv=\lambda v$。
    
    **第一步（零点给出特征值）**：设 $p(\lambda)=0$，$p(z)=(z-\lambda)q(z)$。因 $\deg q<\deg p$ 且 $q$ 首一，$q(T)\ne0$，故存在 $v$ 使 $q(T)v\ne0$。于是
    
    $$(T-\lambda I)\big(q(T)v\big)=p(T)v=0,$$
    
    非零向量 $q(T)v$ 属于 $\mathrm{null}(T-\lambda I)$，$\lambda$ 是特征值。
    
    **第二步（特征值给出零点）**：设 $Tv=\lambda v$ 且 $v\ne0$，则对每个 $k$ 有 $T^kv=\lambda^kv$，故 $p(T)v=p(\lambda)v$；由 $p(T)=0$ 与 $v\ne0$ 得 $p(\lambda)=0$。
    
    **第三步（复情形的分解）**：代数基本定理把 $p$ 分解为一次因式之积，由第一步这些一次因式的零点恰是全部特征值，故 (b) 成立。
    
    **结论**：特征值集等于极小多项式的零点集；在复情形下极小多项式被特征值完全刻画。$\square$

!!! abstract "命题 4.1（$q(T)=0$ 当且仅当 $q$ 是极小多项式的倍式）"
    设 $V$ 有限维，$T\in\mathcal{L}(V)$，$p$ 为极小多项式，$q\in\mathcal{P}(\mathbb{F})$。则 $q(T)=0$ 当且仅当存在 $s\in\mathcal{P}(\mathbb{F})$ 使 $q=ps$。

由多项式的带余除法 $q=ps+r$（$\deg r<\deg p$）得 $r(T)=q(T)-p(T)s(T)=0$；若 $r\ne0$，除以首项系数就得到次数小于 $\deg p$ 的首一零化多项式，与极小性矛盾，故 $r=0$。反方向只需 $q(T)=p(T)s(T)=0$。

## 5. 上三角矩阵

称方阵为上三角矩阵，若主对角线以下的元素全为 $0$。上三角矩阵的好处是：对角元就是全部特征值，而且它等价于存在一条逐步扩张的不变子空间链。

!!! abstract "定理 5.1（上三角矩阵的等价刻画）"
    设 $T\in\mathcal{L}(V)$，$v_1,\dots,v_n$ 是 $V$ 的基。则下列等价：(a) $T$ 关于这组基的矩阵是上三角矩阵；(b) 每个 $\mathrm{span}(v_1,\dots,v_k)$ 都在 $T$ 下不变；(c) $Tv_k\in\mathrm{span}(v_1,\dots,v_k)$ 对每个 $k$ 成立。

??? note "证明"
    **要证**：(a) 蕴涵 (b)，(b) 蕴涵 (c)，(c) 蕴涵 (a)。
    
    **已知**：矩阵 $\mathcal{M}(T)$ 的第 $k$ 列是 $Tv_k$ 在基 $v_1,\dots,v_n$ 下的坐标；上三角即这些坐标中下标大于 $k$ 的分量为 $0$。
    
    **第一步（(a) $\Rightarrow$ (b)）**：若矩阵上三角，则 $Tv_j=A_{1,j}v_1+\dots+A_{j,j}v_j\in\mathrm{span}(v_1,\dots,v_j)$。对 $j\le k$ 有 $\mathrm{span}(v_1,\dots,v_j)\subseteq\mathrm{span}(v_1,\dots,v_k)$，故后者的每个基向量的像仍在其中，即它不变。
    
    **第二步（(b) $\Rightarrow$ (c)）**：取 $k$，由 $\mathrm{span}(v_1,\dots,v_k)$ 不变直接得 $Tv_k$ 属于它。
    
    **第三步（(c) $\Rightarrow$ (a)）**：$Tv_k$ 只能用前 $k$ 个基向量，故它在基下的坐标从第 $k+1$ 位起全为 $0$，即第 $k$ 列在对角线下方全为 $0$；对每个 $k$ 成立，故矩阵上三角。
    
    **结论**：三条互相蕴涵，故等价。$\square$

!!! abstract "命题 5.1（上三角矩阵满足的多项式方程）"
    设 $T\in\mathcal{L}(V)$ 关于某组基有上三角矩阵，对角元为 $\lambda_1,\dots,\lambda_n$，则
    
    $$(T-\lambda_1I)(T-\lambda_2I)\cdots(T-\lambda_nI)=0.$$

??? note "证明"
    **要证**：上述算子是零算子，即它把每个基向量 $v_k$ 送到 $0$。
    
    **已知**：由定理 5.1，$(T-\lambda_kI)v_k\in\mathrm{span}(v_1,\dots,v_{k-1})$；各个 $T-\lambda_jI$ 两两交换，故乘积的因子可以重排。
    
    **第一步（$k=1$）**：$Tv_1=\lambda_1v_1$，故 $(T-\lambda_1I)v_1=0$，于是任意包含因子 $T-\lambda_1I$ 的乘积都把 $v_1$ 送到 $0$。
    
    **第二步（归纳）**：设 $P_k=(T-\lambda_1I)\cdots(T-\lambda_kI)$ 把 $\mathrm{span}(v_1,\dots,v_k)$ 送到 $0$。对 $v_{k+1}$，令 $u=(T-\lambda_{k+1}I)v_{k+1}\in\mathrm{span}(v_1,\dots,v_k)$，则 $P_k u=0$；由交换性，$P_{k+1}v_{k+1}=P_k(T-\lambda_{k+1}I)v_{k+1}=P_ku=0$。又若 $w\in\mathrm{span}(v_1,\dots,v_k)$，则 $(T-\lambda_{k+1}I)w$ 仍在此空间中（定理 5.1），故 $P_{k+1}w=P_k(T-\lambda_{k+1}I)w=0$。
    
    **结论**：取 $k=n$ 得乘积把每个基向量送到 $0$，故它是零算子。$\square$

!!! abstract "定理 5.2（对角元即全部特征值）"
    设 $T\in\mathcal{L}(V)$ 关于某组基有上三角矩阵，对角元为 $\lambda_1,\dots,\lambda_n$，则 $T$ 的特征值恰为 $\lambda_1,\dots,\lambda_n$（可能有重复）。

??? note "证明"
    **要证**：每个对角元都是特征值，且 $T$ 没有别的特征值。
    
    **已知**：定理 5.1（$\mathrm{span}(v_1,\dots,v_k)$ 不变）；命题 5.1（$(T-\lambda_1I)\cdots(T-\lambda_nI)=0$）；命题 4.1（零化多项式是极小多项式的倍式）；定理 4.2（特征值即极小多项式的零点）。
    
    **第一步（对角元都是特征值）**：$Tv_1=\lambda_1v_1$ 给出 $\lambda_1$。对 $k\ge2$，$(T-\lambda_kI)v_k\in\mathrm{span}(v_1,\dots,v_{k-1})$，即 $T-\lambda_kI$ 把 $k$ 维空间 $\mathrm{span}(v_1,\dots,v_k)$ 映入 $(k-1)$ 维空间 $\mathrm{span}(v_1,\dots,v_{k-1})$，限制映射不单射，故存在其中的非零 $v$ 使 $Tv=\lambda_kv$。
    
    **第二步（没有别的特征值）**：令 $q(z)=(z-\lambda_1)\cdots(z-\lambda_n)$，由命题 5.1 得 $q(T)=0$，故 $q$ 是极小多项式的倍式，极小多项式的每个零点都是 $q$ 的零点；由定理 4.2，特征值都是 $q$ 的零点，即都在 $\lambda_1,\dots,\lambda_n$ 之中。
    
    **结论**：特征值的集合恰为对角元的集合。$\square$

!!! abstract "定理 5.3（上三角化的充要条件）"
    设 $V$ 有限维，$T\in\mathcal{L}(V)$。则 $T$ 关于某组基有上三角矩阵，当且仅当 $T$ 的极小多项式可写成 $(z-\lambda_1)\cdots(z-\lambda_m)$（$\lambda_k\in\mathbb{F}$），即它分解为一次因式之积。

??? note "证明"
    **要证**：$T$ 有上三角矩阵，当且仅当极小多项式分解为一次因式之积。
    
    **已知**：命题 5.1（上三角矩阵满足 $(T-\alpha_1I)\cdots(T-\alpha_nI)=0$）；命题 4.1（零化多项式是极小多项式的倍式）；命题 1.1（$\mathrm{range}(T-\lambda I)$ 在 $T$ 下不变）；定理 5.1（$Tv_k\in\mathrm{span}(v_1,\dots,v_k)$ 等价于矩阵上三角）。
    
    **第一步（$\Rightarrow$）**：设 $T$ 关于某组基有上三角矩阵，对角元 $\alpha_1,\dots,\alpha_n$，令 $q(z)=\prod_k(z-\alpha_k)$。由命题 5.1 得 $q(T)=0$，故 $q$ 是极小多项式的倍式，即极小多项式是 $q$ 的因式；而 $q$ 的因式必分解为一次因式之积。
    
    **第二步（$\Leftarrow$，对极小多项式的次数 $m$ 归纳）**：设极小多项式 $p(z)=(z-\lambda_1)\cdots(z-\lambda_m)$。$m=1$ 时 $p=z-\lambda_1$，故 $T=\lambda_1I$，任何基下的矩阵都是对角阵，自然上三角。设 $m>1$ 且结论对更小的次数成立。令 $U=\mathrm{range}(T-\lambda_mI)$，由命题 1.1，$U$ 在 $T$ 下不变，且 $(T-\lambda_1I)\cdots(T-\lambda_{m-1}I)$ 在 $U$ 上为零；对 $T|_U$ 应用命题 4.1，其极小多项式整除 $(z-\lambda_1)\cdots(z-\lambda_{m-1})$，次数至多 $m-1$，故由归纳假设 $U$ 有上三角基 $u_1,\dots,u_M$。
    
    **第三步（扩充到 $V$）**：把 $u_1,\dots,u_M$ 扩充为 $V$ 的基 $u_1,\dots,u_M,v_1,\dots,v_N$。对每个 $j$ 有 $(T|_U)u_j\in\mathrm{span}(u_1,\dots,u_j)$，即 $Tu_j\in U$ 且只用前 $j$ 个 $u$；对每个 $k$，$Tv_k=(T-\lambda_mI)v_k+\lambda_mv_k$，其中第一项属于 $U$、第二项是 $v_k$ 的倍数，故 $Tv_k\in\mathrm{span}(u_1,\dots,u_M,v_1,\dots,v_k)$。由定理 5.1，$T$ 关于这组基的矩阵上三角。
    
    **结论**：极小多项式分裂为一次因式之积，当且仅当 $T$ 可上三角化。$\square$

!!! abstract "推论 5.1（复向量空间上的算子都能上三角化）"
    设 $V$ 是非零有限维复向量空间，$T\in\mathcal{L}(V)$，则 $T$ 关于某组基有上三角矩阵，且对角元恰为它的全部特征值。

??? note "证明"
    **要证**：复情形下定理 5.3 的条件自动满足。
    
    **已知**：定理 5.3；定理 4.2(b)（复空间上极小多项式分解为一次因式之积，因式零点即特征值）；定理 5.2（对角元即特征值）。
    
    **第一步**：$V$ 是复向量空间，由定理 4.2(b)，极小多项式等于 $(z-\lambda_1)\cdots(z-\lambda_m)$，其中 $\lambda_k$ 是全部特征值。
    
    **第二步**：由定理 5.3，$T$ 关于某组基有上三角矩阵；由定理 5.2，其对角元恰为全部特征值。
    
    **结论**：复空间上「有上三角矩阵」对每个算子都成立，且对角元就是特征值表。$\square$

复空间保证了存在性，却不保证能算出来：定理 5.3 只说明上三角基存在，并未给出可执行的构造算法，且一般算子的特征值没有精确表达式（见例 2）。另外，上三角基中的 $v_1$ 一定是特征向量，$v_2,\dots,v_n$ 却未必——$v_k$ 是特征向量当且仅当第 $k$ 列除对角元外全为 $0$。

## 例题

!!! example "例 1（特征值与特征向量）"
    设 $T\in\mathcal{L}(\mathbb{R}^2)$ 由 $T(x,y)=(2x+y,\ x+2y)$ 定义。求 $T$ 的特征值与对应的特征向量。

??? note "解答"
    $\mathcal{M}(T)=\begin{pmatrix}2&1\\1&2\end{pmatrix}$。解 $(T-\lambda I)(x,y)=0$，即
    
    $$(2-\lambda)x+y=0,\qquad x+(2-\lambda)y=0.$$
    
    两式相减得 $(2-\lambda-1)(x-y)=0$，故 $\lambda=1$ 或 $x=y$。若 $x=y\ne0$，第一式化为 $(3-\lambda)x=0$，得 $\lambda=3$。故特征值为 $3$ 与 $1$：$\lambda=3$ 时 $x=y$，特征向量为 $(t,t)$（$t\ne0$）；$\lambda=1$ 时两式给出 $x+y=0$，特征向量为 $(t,-t)$（$t\ne0$）。这两个方向正交，且 $T$ 把它们分别拉伸为 $3$ 倍与保持不变。$\square$

!!! example "例 2（极小多项式与不可精确求解的特征值）"
    设 $T\in\mathcal{L}(\mathbb{C}^5)$ 由 $Te_1=e_2$、$Te_2=e_3$、$Te_3=e_4$、$Te_4=e_5$、$Te_5=-3e_1+6e_2$ 定义。求 $T$ 的极小多项式，并说明特征值无法精确写出。

??? note "解答"
    由定义 $T^ke_1=e_{k+1}$（$k=0,\dots,4$），且 $T^5e_1=Te_5=-3e_1+6e_2=-3e_1+6Te_1$；移项得
    
    $$3e_1-6Te_1+T^5e_1=0.$$
    
    令 $q(z)=3-6z+z^5$，则 $q(T)e_1=0$。若 $r$ 是次数 $d<5$ 的首一零化多项式，则 $r(T)e_1=0$ 给出 $e_1,Te_1,\dots,T^de_1$ 的一个非平凡线性关系，与 $e_1,\dots,e_5$ 线性无关矛盾。故极小多项式是 $3-6z+z^5$。由定理 4.2，特征值就是这个五次多项式的零点；而 $z^5-6z+3$ 的零点不能用有理数、根式与四则运算表出，只能数值近似：约 $-1.67$、$0.51$、$1.40$、$-0.12\pm1.59i$。$\square$

!!! example "例 3（上三角矩阵直接读出特征值）"
    设 $T\in\mathcal{L}(\mathbb{R}^3)$ 由 $T(x,y,z)=(2x+y,\ 5y+3z,\ 8z)$ 定义。求 $T$ 的全部特征值与特征向量。

??? note "解答"
    $T$ 关于标准基的矩阵 $\begin{pmatrix}2&1&0\\0&5&3\\0&0&8\end{pmatrix}$ 已上三角，由定理 5.2 特征值为 $2,5,8$。逐一解 $(T-\lambda I)v=0$：$\lambda=2$ 时 $(y,\ 3y+3z,\ 6z)=0$ 给出 $y=z=0$，特征向量 $(1,0,0)$；$\lambda=5$ 时 $(-3x+y,\ 3z,\ 3z)=0$ 给出 $z=0$、$y=3x$，特征向量 $(1,3,0)$；$\lambda=8$ 时 $(-6x+y,\ -3y+3z,\ 0)=0$ 给出 $y=6x$、$z=6x$，特征向量 $(1,6,6)$。$\square$

## 习题

1. 设 $T\in\mathcal{L}(\mathbb{R}^2)$，$T(w,z)=(-z,w)$。证明 $T$ 没有特征值；再把 $T$ 看成 $\mathbb{C}^2$ 上的算子，求它的特征值与特征向量。
2. 设 $p$ 是 $T\in\mathcal{L}(V)$ 的极小多项式。证明 $T$ 不可逆当且仅当 $p$ 的常数项为 $0$。
3. 设 $T\in\mathcal{L}(\mathbb{C}^4)$ 的极小多项式为 $(z-2)^2(z-5)$。写出 $T$ 的全部特征值，并说明 $T$ 必有上三角矩阵。

??? note "习题答案"
    **1.** 在 $\mathbb{R}$ 上，$T(w,z)=\lambda(w,z)$ 即 $-z=\lambda w$、$w=\lambda z$；代入得 $-z=\lambda^2z$，而 $(w,z)\ne(0,0)$ 迫使 $z\ne0$（否则 $w=0$），故 $\lambda^2=-1$，实数 $\lambda$ 不存在。在 $\mathbb{C}$ 上 $\lambda=\pm i$：$\lambda=i$ 时 $w=iz$，特征向量 $z(i,1)$；$\lambda=-i$ 时 $w=-iz$，特征向量 $z(-i,1)$（$z\ne0$）。
    
    **2.** 由定理 4.2，$0$ 是 $p$ 的零点当且仅当 $0$ 是 $T$ 的特征值；由定理 2.1，$0$ 是特征值当且仅当 $T-0I=T$ 不可逆。而 $p(0)$ 就是 $p$ 的常数项，故 $T$ 不可逆当且仅当常数项为 $0$。
    
    **3.** 由定理 4.2，特征值是极小多项式的零点，即 $2$ 与 $5$（其中 $2$ 出现两次）。极小多项式已分解为一次因式之积，由定理 5.3，$T$ 关于某组基有上三角矩阵，对角元恰为这些特征值（计重数）。

## 相关页面

- 先修：[向量空间与基](axler-vector-spaces.md)、[线性映射与矩阵](axler-linear-maps.md)
- 后续：[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md)、[图矩阵与图空间](../../graph/graph-matrix.md)
- 数值视角：[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)（谱半径）、[古典迭代法](../numerical-linear-algebra/classical-iteration.md)、[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)
- 术语：[术语表（中英对照）](../../appendix/glossary.md)

## 教材出处

教材：*Linear Algebra Done Right*（Axler，第 4 版，Springer 2024），第 5 章“Eigenvalues and Eigenvectors”，PDF p.150–198；代数基本定理与多项式分解见第 4 章“Polynomials”，PDF p.137–149。
