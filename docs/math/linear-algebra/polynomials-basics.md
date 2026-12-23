# 多项式与代数基础

线性代数中常要把多项式 $f(T)$ 代入算子；特征多项式、极小多项式与 Jordan 标准形都依赖多项式环的整除理论。本页把多项式环与整数环平行对照，先建立带余除法、最大公因式与唯一析因定理，再给出实、复、整系数多项式的不可约判别，以及多元多项式与对称多项式。

!!! tip "前置与后续"
    前置：[向量空间与基](axler-vector-spaces.md)、[特征值与上三角化](axler-eigenvalues.md)。后续：[λ-矩阵、最小多项式与 Jordan 标准形](jordan-lambda-matrix.md)、[模与代数结构](roman-modules.md)。

## 1. 数域与一元多项式环

多项式环与整数环 $\mathbb Z$ 的平行性质来自两者都有带余除法；先明确系数域与基本记号。

!!! abstract "定义 1.1（数域）"
    设 $F$ 是 $\mathbb C$ 的非空子集，若 $F$ 对复数加法、乘法、减法与除法（除数非零）封闭，则称 $F$ 为**数域**（number field）。有理数域 $\mathbb Q$、实数域 $\mathbb R$、复数域 $\mathbb C$ 及 $\mathbb Q[\sqrt2]=\{a+b\sqrt2:a,b\in\mathbb Q\}$ 都是数域。

!!! abstract "定义 1.2（一元多项式环）"
    设 $F$ 为数域、$x$ 为未定元。形如 $f(x)=a_nx^n+\cdots+a_1x+a_0$（$a_i\in F$，$a_n\ne0$）的表达式称为 $F$ 上的**一元多项式**（polynomial in one variable），$n$ 为**次数**（degree），记作 $\deg f$，$a_n$ 称为**首项系数**（leading coefficient）；$a_n=1$ 时称**首一多项式**（monic polynomial），零多项式的次数约定为 $-\infty$。全体多项式在逐项加法与卷积乘法下构成交换环 $F[x]$，称为**一元多项式环**（polynomial ring in one variable）。

!!! abstract "定理 1.1（次数公式与无零因子性）"
    设 $f,g\in F[x]$ 都非零，则 $\deg(fg)=\deg f+\deg g$；特别地，$F[x]$ 没有零因子。

??? note "证明"
    **要证**：$\deg(fg)=\deg f+\deg g$，且 $fg=0$ 仅当 $f=0$ 或 $g=0$。

    **已知**：$f,g$ 的首项分别为 $a_nx^n$、$b_mx^m$，$a_n,b_m\ne0$；$F$ 是域。

    **第一步**：$fg$ 中 $x^{n+m}$ 的系数为 $a_nb_m\ne0$，次数高于 $n+m$ 的项全为零，故 $\deg(fg)=n+m$，且 $fg\ne0$。

    **结论**：次数公式与无零因子性成立。$\square$

## 2. 带余除法与最大公因式

带余除法是一元多项式的核心算法。

!!! abstract "定理 2.1（带余除法定理）"
    设 $f,g\in F[x]$，$g\ne0$。则存在唯一的一对 $q,r\in F[x]$，使

    $$f=qg+r,\qquad \deg r<\deg g$$

    （约定 $\deg0=-\infty$）。$q$ 称为商式，$r$ 称为余式。

??? note "证明"
    **要证**：满足条件的商式 $q$ 与余式 $r$ 存在且唯一。

    **已知**：$F$ 是域，$g$ 的首项系数 $b_m$ 可逆，$\deg g=m$。

    **第一步（存在性）**：对 $\deg f$ 归纳。若 $\deg f<\deg g$，取 $q=0$、$r=f$；否则设 $f$ 的首项为 $a_nx^n$，令 $f_1=f-a_nb_m^{-1}x^{n-m}g$，则 $\deg f_1<n$，由归纳假设 $f_1=q_1g+r$，于是 $f=(a_nb_m^{-1}x^{n-m}+q_1)g+r$。

    **第二步（唯一性）**：若 $f=qg+r=q'g+r'$，则 $(q-q')g=r'-r$。若 $q\ne q'$，左端次数至少为 $\deg g$，右端次数小于 $\deg g$，矛盾；故 $q=q'$，进而 $r=r'$。

    **结论**：商式与余式存在唯一。$\square$

!!! abstract "定义 2.1（整除、最大公因式与互素）"
    设 $f,g,h\in F[x]$。若存在 $q\in F[x]$ 使 $f=qg$，则称 $g$ **整除** $f$（divisibility），记作 $g\mid f$。若 $g\mid f$ 且 $g\mid h$，则称 $g$ 是 $f,h$ 的公因式。$f,g$ 的首一公因式中能被每个公因式整除者称为**最大公因式**（greatest common divisor），记作 $\gcd(f,g)$；当 $\gcd(f,g)=1$ 时称 $f,g$ **互素**（coprime）。

!!! abstract "定理 2.2（Euclid 算法与 Bézout 等式）"
    设 $f,g\in F[x]$ 不全为零。则 $\gcd(f,g)$ 存在唯一；且存在 $u,v\in F[x]$ 使

    $$fu+gv=\gcd(f,g).$$

    特别地，$\gcd(f,g)=1$ 当且仅当存在 $u,v$ 使 $fu+gv=1$。

??? note "证明"
    **要证**：最大公因式存在唯一，且可写成 $fu+gv$ 的形式。

    **已知**：定理 2.1；$f,g$ 不全为零，不妨设 $g\ne0$（否则交换 $f,g$）。

    **第一步（辗转相除）**：反复用定理 2.1 作除法，余式次数严格下降，有限步后必出现零余式；设最后一个非零余式为 $r$（若首次余式即为零，则取 $r=g$）。此时 $r$ 整除此前所有余式及 $g,f$；反之任一公因式逐式整除所有余式，特别整除 $r$。故 $r$ 首一化后即为最大公因式 $d$。

    **第二步（Bézout 等式）**：把上述除法等式逐个回代，可把 $r$ 写成 $fu+gv$；首一化后得 $fu+gv=d$。取 $d=1$ 得互素时 Bézout 等式的存在性；反之若存在 $u,v$ 使 $fu+gv=1$，则任一公因式整除 $1$，故 $\gcd(f,g)=1$。

    **结论**：$\gcd(f,g)$ 存在唯一，Bézout 等式成立。$\square$

## 3. 不可约多项式与唯一析因

把一个多项式分解为不能再分的因式之积，其唯一性相当于整数的算术基本定理；能否继续分解依赖系数域：$x^2+1$ 在 $\mathbb R$ 上不能分解，在 $\mathbb C$ 上等于 $(x-i)(x+i)$。

!!! abstract "定义 3.1（可约与不可约）"
    设 $f\in F[x]$ 且 $\deg f=n\ge1$。若存在 $g,h\in F[x]$ 使 $f=gh$ 且 $\deg g,\deg h<n$，则称 $f$ 在 $F$ 上**可约**（reducible），否则称它在 $F$ 上**不可约**（irreducible）。

!!! abstract "定理 3.1（唯一析因定理）"
    任意 $n\ge1$ 次多项式 $f\in F[x]$ 都可写成

    $$f=a_np_1^{k_1}\cdots p_l^{k_l},$$

    其中 $a_n$ 是 $f$ 的首项系数，$p_1,\dots,p_l$ 是两两不同的首一不可约多项式，$k_i\ge1$。除因式次序外，这种分解唯一。

??? note "证明"
    **要证**：不可约分解存在，且不计次序与首一化后唯一。

    **已知**：定义 3.1；定理 2.2；$F[x]$ 无零因子（定理 1.1）。

    **第一步（不可约因子的整除性质）**：设不可约 $p\mid gh$ 且 $p\nmid g$。$\gcd(p,g)$ 是 $p$ 的首一因式，因 $p\nmid g$ 只能为 $1$；由定理 2.2 有 $up+vg=1$。两端乘 $h$ 得 $h=uph+vgh$，右端被 $p$ 整除，故 $p\mid h$。

    **第二步（存在性）**：对次数归纳。若 $f$ 不可约则它自身即分解；若 $f$ 可约，写 $f=gh$，$\deg g,\deg h<n$，分别对 $g,h$ 用归纳假设即得。

    **第三步（唯一性）**：两边除以首项系数化归为首一情形，设 $p_1\cdots p_s=q_1\cdots q_t$。由第一步，$q_1$ 整除某个 $p_i$，调整次序后可设 $q_1\mid p_1$；二者首一不可约故 $q_1=p_1$。消去后对次数小于 $n$ 的多项式用归纳假设，得 $s=t$ 且对应因式相同。

    **结论**：首一不可约分解存在且唯一。$\square$

## 4. 实系数与复系数多项式

代数基本定理断言每个次数不小于 $1$ 的复系数多项式在 $\mathbb C$ 中至少有一个根；反复提取一次因式，可知复系数多项式在 $\mathbb C$ 上分解为一次因式之积，故 $\mathbb C[x]$ 的不可约多项式恰为一次多项式。

!!! abstract "定理 4.1（实系数多项式的分解）"
    设 $f\in\mathbb R[x]$ 为 $n$ 次多项式，首项系数为 $a_n$。其非实根成共轭对出现，且

    $$f(x)=a_n\prod_{j=1}^{s}(x-c_j)^{k_j}\prod_{j=1}^{t}(x^2+p_jx+q_j)^{e_j},$$

    其中 $c_j,p_j,q_j\in\mathbb R$，$p_j^2-4q_j<0$。因此 $\mathbb R[x]$ 的不可约多项式只能是一次式或判别式为负的二次式。

??? note "证明"
    **要证**：实系数多项式的非实根成共轭对，且不可约因式只有一次式与判别式为负的二次式。

    **已知**：代数基本定理；实数的共轭保持加法与乘法；实二次式不可约当且仅当判别式为负。

    **第一步**：若 $f(c)=0$，记 $\bar c$ 为 $c$ 的共轭，由系数为实数得 $f(\bar c)=\overline{f(c)}=0$，故 $\bar c$ 也是根。

    **第二步**：由代数基本定理，$f$ 在 $\mathbb C$ 中分解为一次因式之积；把共轭根配对，$(x-c)(x-\bar c)=x^2-2\operatorname{Re}(c)x+|c|^2$ 是实系数二次式，其判别式为 $-4(\operatorname{Im}c)^2<0$，故不可约；实根对应的一次因式也不可约。

    **结论**：实系数多项式有上述一次与二次不可约分解。$\square$

## 5. 整系数多项式与不可约判别

有理系数问题常可化归为整系数：乘以公分母不改变可约性，因此只需研究整系数多项式的分解。

!!! abstract "定义 5.1（本原多项式）"
    设 $f(x)=a_0+a_1x+\cdots+a_nx^n\in\mathbb Z[x]$。若 $\gcd(a_0,\dots,a_n)=1$，则称 $f$ 为**本原多项式**（primitive polynomial）。任意非零 $f\in\mathbb Z[x]$ 可唯一写成 $f=df_0$，其中 $d\in\mathbb Z_{>0}$、$f_0$ 本原。

!!! abstract "引理 5.1（Gauss 引理）"
    两个本原多项式的乘积仍是本原多项式。

??? note "证明"
    **要证**：本原多项式的乘积的系数最大公因子为 $1$。

    **已知**：$f,g\in\mathbb Z[x]$ 本原。

    **第一步**：反设 $fg$ 非本原，取素数 $p$ 整除 $fg$ 的全部系数。取 $f$ 中第一个不被 $p$ 整除的系数 $a_i$，$g$ 中第一个不被 $p$ 整除的系数 $b_j$；本原性保证二者存在。

    **第二步**：考察 $x^{i+j}$ 的系数 $c_{i+j}=\sum_{r+s=i+j}a_rb_s$。除 $a_ib_j$ 外，每项中 $a_r$（$r<i$）或 $b_s$（$s<j$）都被 $p$ 整除；又 $p\mid c_{i+j}$，故 $p\mid a_ib_j$，于是 $p\mid a_i$ 或 $p\mid b_j$，矛盾。

    **结论**：$fg$ 本原。$\square$

!!! abstract "定理 5.1（Eisenstein 判别准则）"
    设 $f(x)=a_0+a_1x+\cdots+a_nx^n\in\mathbb Z[x]$，$\deg f=n\ge1$。若存在素数 $p$ 使

    $$p\mid a_i\ (0\le i\le n-1),\qquad p\nmid a_n,\qquad p^2\nmid a_0,$$

    则 $f$ 在 $\mathbb Q[x]$ 上不可约。

??? note "证明"
    **要证**：在所述条件下 $f$ 在 $\mathbb Q[x]$ 上不可约。

    **已知**：引理 5.1；由此，本原多项式在 $\mathbb Q[x]$ 中可约时可在 $\mathbb Z[x]$ 中写成两个正次数因式之积。

    **第一步**：写 $f=df_0$，$d\in\mathbb Z_{>0}$、$f_0$ 本原。由 $p\nmid a_n$ 得 $p\nmid d$，故 $f_0$ 的系数仍满足上述条件；又乘以非零常数不改变不可约性，故不妨设 $f$ 本原，以下仍以 $a_i$ 记其系数。反设 $f=gh$，由 Gauss 引理可取 $g,h\in\mathbb Z[x]$ 正次数，写 $g=\sum_{i=0}^{k}b_ix^i$、$h=\sum_{j=0}^{l}c_jx^j$（$k,l\ge1$，$k+l=n$）。由 $a_0=b_0c_0$、$p\mid a_0$ 且 $p^2\nmid a_0$，可设 $p\mid b_0$、$p\nmid c_0$；由 $p\nmid a_n=b_kc_l$ 得 $p\nmid b_k$。

    **第二步**：取最小的 $i_0$ 使 $p\nmid b_{i_0}$，则 $1\le i_0\le k<n$。考察

    $$a_{i_0}=b_0c_{i_0}+b_1c_{i_0-1}+\cdots+b_{i_0}c_0.$$

    前 $i_0$ 项都被 $p$ 整除，而 $p\mid a_{i_0}$，故 $p\mid b_{i_0}c_0$；又 $p\nmid b_{i_0}$，得 $p\mid c_0$，矛盾。

    **结论**：$f$ 在 $\mathbb Q[x]$ 上不可约。$\square$

## 6. 多元多项式与对称多项式

特征多项式的根与系数关系具有对称性，下面把它放进多元多项式环中讨论。设 $F[x_1,\dots,x_n]$ 是 $F$ 上 $n$ 元多项式环（把单项式换成多重指标单项式即得）。

!!! abstract "定义 6.1（对称多项式与基本对称多项式）"
    设 $f\in F[x_1,\dots,x_n]$。若对 $(1,\dots,n)$ 的任意排列 $(i_1,\dots,i_n)$ 都有 $f(x_{i_1},\dots,x_{i_n})=f(x_1,\dots,x_n)$，则称 $f$ 为**对称多项式**（symmetric polynomial）。称

    $$\sigma_k=\sum_{1\le i_1<\cdots<i_k\le n}x_{i_1}\cdots x_{i_k}\qquad(1\le k\le n)$$

    为**基本对称多项式**（elementary symmetric polynomial）。

!!! abstract "定理 6.1（对称多项式基本定理）"
    任意对称多项式 $f\in F[x_1,\dots,x_n]$ 都可唯一写成

    $$f(x_1,\dots,x_n)=g(\sigma_1,\dots,\sigma_n)$$

    的形式，其中 $g\in F[y_1,\dots,y_n]$。

??? note "证明"
    **要证**：对称多项式可由基本对称多项式多项式地表示，且表示唯一。

    **已知**：定义 6.1；$F$ 是数域，可按字典序（$x_1>x_2>\cdots>x_n$）比较单项式。

    **第一步（消去首项）**：按字典序取 $f$ 的首项（即字典序最大的项）$ax_1^{k_1}\cdots x_n^{k_n}$；由对称性必有 $k_1\ge\cdots\ge k_n$（否则交换 $x_i,x_{i+1}$ 会得到更大的项）。注意 $\sigma_j$ 的首项为 $x_1\cdots x_j$，令

    $$\varphi=a\,\sigma_1^{k_1-k_2}\sigma_2^{k_2-k_3}\cdots\sigma_{n-1}^{k_{n-1}-k_n}\sigma_n^{k_n},$$

    则 $\varphi$ 的首项恰为 $ax_1^{k_1}\cdots x_n^{k_n}$，故 $f-\varphi$ 仍对称且首项严格变小。

    **第二步（存在性）**：每一步总次数有界且首项在字典序下严格下降，故有限步后首项完全消去，得到 $f=g(\sigma_1,\dots,\sigma_n)$。

    **第三步（唯一性）**：若 $g(\sigma)=h(\sigma)$，令 $r=g-h\ne0$。不同指数向量 $(e_1,\dots,e_n)$ 代入 $\sigma_i$ 后的首项分别为互不相同的 $x_1^{e_1+\cdots+e_n}x_2^{e_2+\cdots+e_n}\cdots x_n^{e_n}$（指数逐差即恢复 $e_i$），故 $r(\sigma)$ 的首项系数非零，$r(\sigma)\ne0$，矛盾。

    **结论**：表示存在且唯一。$\square$

!!! abstract "推论 6.1（Vieta 公式）"
    设 $f(t)=a_nt^n+\cdots+a_0\in\mathbb C[t]$，$a_n\ne0$，其根为 $x_1,\dots,x_n$（计重数）。则

    $$\sigma_k(x_1,\dots,x_n)=(-1)^k\frac{a_{n-k}}{a_n},\qquad k=1,\dots,n.$$

??? note "证明"
    **要证**：根的基本对称多项式满足上述等式。

    **已知**：代数基本定理（第 4 节）；定义 6.1。

    **第一步**：由代数基本定理，$f(t)=a_n\prod_{j=1}^n(t-x_j)$。

    **第二步**：展开右端，$t^{n-k}$ 的系数为 $(-1)^ka_n\sigma_k(x_1,\dots,x_n)$；与左端系数 $a_{n-k}$ 比较，除以 $a_n\ne0$ 即得。

    **结论**：Vieta 公式成立。$\square$

## 例题

!!! example "例 1.1"
    求 $f(x)=x^4-1$ 与 $g(x)=x^3-1$ 的最大公因式，并求 $u,v$ 使 $uf+vg=\gcd(f,g)$。

??? note "解答"
    用定理 2.1 作除法：$f-xg=(x^4-1)-(x^4-x)=x-1$。又 $g=(x^2+x+1)(x-1)$ 且 $f=xg+(x-1)$，故 $x-1$ 是公因式；任一公因式整除 $f-xg=x-1$，因此 $\gcd(f,g)=x-1$。由 $f-xg=x-1$ 取 $u=1$、$v=-x$ 即可。

!!! example "例 1.2"
    证明 $f(x)=x^4+2x^3+6x^2+4x+2$ 在 $\mathbb Q$ 上不可约。

??? note "解答"
    取 $p=2$。低次系数 $2,6,4,2$ 都被 $2$ 整除而首项系数 $1$ 不被 $2$ 整除；常数项 $a_0=2$ 不被 $4$ 整除。由定理 5.1（Eisenstein 判别准则），$f$ 在 $\mathbb Q$ 上不可约。

## 习题

1. 证明：在 $F[x]$ 中，若 $f\mid gh$ 且 $\gcd(f,g)=1$，则 $f\mid h$。
2. 设 $x_1,x_2,x_3$ 是 $t^3-t^2-2t-3$ 的三个根，求 $\sigma_1,\sigma_2,\sigma_3$ 与 $x_1^2+x_2^2+x_3^2$。

??? note "习题答案"
    **1.** 由定理 2.2，存在 $u,v\in F[x]$ 使 $uf+vg=1$。两端乘 $h$ 得 $h=(uh)f+(vh)(gh)$；因 $f\mid gh$，右端两项都被 $f$ 整除，故 $f\mid h$。

    **2.** 由推论 6.1（Vieta 公式），比较 $t^3-t^2-2t-3$ 与 $t^3-\sigma_1t^2+\sigma_2t-\sigma_3$ 得 $\sigma_1=1$、$\sigma_2=-2$、$\sigma_3=3$。又

    $$x_1^2+x_2^2+x_3^2=\sigma_1^2-2\sigma_2=1+4=5.$$

## 相关页面

- 先修：[向量空间与基](axler-vector-spaces.md)、[特征值与上三角化](axler-eigenvalues.md)
- 后续：[λ-矩阵、最小多项式与 Jordan 标准形](jordan-lambda-matrix.md)、[模与代数结构](roman-modules.md)
- 本页对照：[线性变换、基变换与对偶空间](linear-transformations-matrix.md)
