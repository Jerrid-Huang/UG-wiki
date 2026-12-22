# 解析函数的级数表示

解析函数在一点附近可以展开为幂级数，这是它与实函数最深刻的不同之一。本页从幂级数的收敛圆出发，先证明 Taylor 展开与 Laurent 展开，再按 Laurent 级数的主部分类孤立奇点，最后用唯一性定理刻画解析延拓。这些展开是后续计算留数与拉普拉斯反演的基础。

!!! tip "前置与后续"
    前置：[解析函数](analytic.md)中的解析性与[复积分与 Cauchy 定理](integration.md)中的 Cauchy 积分公式、高阶导数公式。后续：[留数及其应用](residue.md)用本页的 Laurent 展开定义留数；[拉普拉斯变换](laplace-transform.md)的反演也依赖级数展开。本区目录是[数学物理方法](index.md)。

## 1. 幂级数的收敛圆

复数项级数的收敛归结为部分和的极限，实数级数的判别法可以逐条移植。本节先定义复数项级数与幂级数，再确定幂级数的收敛范围。

!!! abstract "定义 1.1（复数项级数与幂级数）"
    设 $\{z_n\}$ 为复数列。若部分和 $S_N=\sum_{n=0}^{N}z_n$ 当 $N\to\infty$ 时的极限存在，记为 $S$，则称级数 $\sum_{n=0}^{\infty}z_n$ **收敛**（convergent）于 $S$；否则称**发散**。若 $\sum_{n=0}^{\infty}|z_n|$ 收敛，则称原级数**绝对收敛**（absolutely convergent）；绝对收敛必收敛。设 $\{c_n\}$ 为复数列、$a\in\mathbb{C}$，称形如

    $$\sum_{n=0}^{\infty}c_n(z-a)^n$$

    的级数为以 $a$ 为中心的**幂级数**（power series）。

!!! abstract "定理 1.1（幂级数的收敛圆，Abel 定理）"
    对幂级数 $\sum_{n=0}^{\infty}c_n(z-a)^n$，存在唯一的 $R\in[0,+\infty]$（称为**收敛半径**，radius of convergence），使得：

    - 当 $|z-a|<R$ 时级数绝对收敛，且在任何闭圆 $|z-a|\le\rho<R$ 上一致收敛；
    - 当 $|z-a|>R$ 时级数发散；
    - 在圆周 $|z-a|=R$ 上的收敛性需具体判断。

    收敛半径由 $R=\dfrac{1}{\limsup_{n\to\infty}|c_n|^{1/n}}$ 给出（约定 $1/0=+\infty$、$1/+\infty=0$）；若 $\lim_{n\to\infty}\left|\dfrac{c_{n+1}}{c_n}\right|$ 存在，则 $R$ 等于该极限的倒数。

??? note "证明"
    **要证**：取 $L=\limsup_{n\to\infty}|c_n|^{1/n}$、$R=1/L$（约定 $1/0=+\infty$、$1/+\infty=0$），则级数在 $|z-a|<R$ 内绝对收敛、在 $|z-a|>R$ 外发散，且在任意闭圆 $|z-a|\le\rho<R$ 上一致收敛。

    **已知**：$\{c_n\}$ 为复数列，$L=\limsup_{n\to\infty}|c_n|^{1/n}$；根值判别法对非负项级数成立。

    **第一步（根值判别）**：对固定的 $z$，由 $\limsup_{n\to\infty}|c_n(z-a)^n|^{1/n}=L|z-a|$ 与根值判别法，$|z-a|<1/L$ 时 $\sum|c_n(z-a)^n|$ 收敛，$|z-a|>1/L$ 时通项不趋于零、级数发散。

    **第二步（一致收敛）**：在 $|z-a|\le\rho<R$ 上 $|c_n(z-a)^n|\le|c_n|\rho^n$，而 $\sum|c_n|\rho^n$ 收敛，由 Weierstrass 判别法得一致收敛。

    **结论**：$R=1/L$ 满足定理各条；收敛与发散的分界由 $|z-a|$ 与 $R$ 的比较唯一确定。$\square$

幂级数在收敛圆内可逐项求导与逐项积分，收敛半径不变，和函数在收敛圆内解析；在收敛圆周上这些逐项运算未必成立。例如 $\sum z^n/n!$ 的收敛半径 $R=+\infty$，$\sum n!z^n$ 的 $R=0$，$\sum z^n$ 的 $R=1$。绝对收敛的级数可以任意重排，这是逐项运算能够交换求和顺序的依据。

## 2. Taylor 展开

在圆盘内解析的函数可以由 Cauchy 积分公式写成幂级数，其系数由各阶导数给出。

!!! abstract "定理 2.1（Taylor 定理）"
    设 $f$ 在圆盘 $|z-a|<R$ 内解析，则 $f$ 在该圆盘内可唯一地展开为 **Taylor 级数**（Taylor series）

    $$f(z)=\sum_{n=0}^{\infty}c_n(z-a)^n,\qquad c_n=\frac{f^{(n)}(a)}{n!}=\frac{1}{2\pi\mathrm{i}}\oint_{|\zeta-a|=\rho}\frac{f(\zeta)}{(\zeta-a)^{n+1}}\,\mathrm{d}\zeta,$$

    其中 $0<\rho<R$，积分沿逆时针方向。

??? note "证明"
    **要证**：在 $|z-a|<R$ 内 $f(z)=\sum_{n=0}^{\infty}c_n(z-a)^n$，其中 $c_n=\dfrac{f^{(n)}(a)}{n!}$，且这样的展开式唯一。

    **已知**：$f$ 在 $|z-a|<R$ 内解析，$0<\rho<R$，$|z-a|<\rho$；Cauchy 积分公式与高阶导数公式见[复积分与 Cauchy 定理](integration.md)。

    **第一步（Cauchy 积分公式）**：任取 $z$ 与 $\rho$ 使 $|z-a|<\rho<R$，则

    $$f(z)=\frac{1}{2\pi\mathrm{i}}\oint_{|\zeta-a|=\rho}\frac{f(\zeta)}{\zeta-z}\,\mathrm{d}\zeta.$$

    **第二步（几何级数展开）**：由 $\left|\dfrac{z-a}{\zeta-a}\right|<1$，

    $$\frac{1}{\zeta-z}=\frac{1}{\zeta-a}\cdot\frac{1}{1-\dfrac{z-a}{\zeta-a}}=\sum_{n=0}^{\infty}\frac{(z-a)^n}{(\zeta-a)^{n+1}},$$

    该级数关于 $\zeta$ 一致收敛，故可逐项积分，得 $f(z)=\sum_{n=0}^{\infty}(z-a)^n\cdot\dfrac{1}{2\pi\mathrm{i}}\oint_{|\zeta-a|=\rho}\dfrac{f(\zeta)}{(\zeta-a)^{n+1}}\,\mathrm{d}\zeta$。

    **第三步（高阶导数公式）**：由高阶导数公式，上式括号中的积分等于 $f^{(n)}(a)/n!$；展开系数由函数唯一确定。$\square$

由此可知，$f$ 在 $a$ 处 Taylor 级数的收敛半径等于从 $a$ 到 $f$ 的最近奇点（使 $f$ 不解析的点）的距离。由唯一性，两个幂级数若在同一圆盘内有相同的和函数，则系数逐项相等，这是待定系数法的依据。几个基本展开式是

$$\mathrm{e}^z=\sum_{n=0}^{\infty}\frac{z^n}{n!},\qquad \sin z=\sum_{n=0}^{\infty}\frac{(-1)^nz^{2n+1}}{(2n+1)!},\qquad \cos z=\sum_{n=0}^{\infty}\frac{(-1)^nz^{2n}}{(2n)!}\qquad(z\in\mathbb{C}),$$

$$\frac{1}{1-z}=\sum_{n=0}^{\infty}z^n\qquad(|z|<1).$$

## 3. Laurent 展开

在圆环内解析的函数可以展开为含负幂次的级数，这是研究奇点与留数的基础。

!!! abstract "定理 3.1（Laurent 定理）"
    设 $f$ 在圆环 $D=\{z:r<|z-a|<R\}$（$0\le r<R\le+\infty$）内解析，则 $f$ 在 $D$ 内可唯一地展开为 **Laurent 级数**（Laurent series）

    $$f(z)=\sum_{n=-\infty}^{\infty}c_n(z-a)^n,\qquad c_n=\frac{1}{2\pi\mathrm{i}}\oint_{|\zeta-a|=\rho}\frac{f(\zeta)}{(\zeta-a)^{n+1}}\,\mathrm{d}\zeta\quad(n\in\mathbb{Z}),$$

    其中 $r<\rho<R$ 任取，积分沿逆时针方向。非负幂部分在 $|z-a|<R$ 内收敛，负幂部分在 $|z-a|>r$ 内收敛。

??? note "证明"
    **要证**：在圆环 $r<|z-a|<R$ 内 $f(z)=\sum_{n=-\infty}^{\infty}c_n(z-a)^n$，系数由上面的积分给出，且展开唯一。

    **已知**：$f$ 在 $r<|z-a|<R$ 内解析，$r<\rho_1<|z-a|<\rho_2<R$；多连通区域的 Cauchy 积分公式见[复积分与 Cauchy 定理](integration.md)。

    **第一步（多连通区域的 Cauchy 积分公式）**：取 $\rho_1,\rho_2$ 使 $r<\rho_1<|z-a|<\rho_2<R$，则

    $$f(z)=\frac{1}{2\pi\mathrm{i}}\oint_{|\zeta-a|=\rho_2}\frac{f(\zeta)}{\zeta-z}\,\mathrm{d}\zeta-\frac{1}{2\pi\mathrm{i}}\oint_{|\zeta-a|=\rho_1}\frac{f(\zeta)}{\zeta-z}\,\mathrm{d}\zeta.$$

    **第二步（分别作几何级数展开）**：外圆上 $|z-a|<|\zeta-a|$，按 $\dfrac{z-a}{\zeta-a}$ 展开得非负幂部分；内圆上 $|\zeta-a|<|z-a|$，按 $\dfrac{\zeta-a}{z-a}$ 展开得负幂部分。

    **第三步（合并系数）**：两部分的系数合并即得 $c_n=\frac{1}{2\pi\mathrm{i}}\oint_{|\zeta-a|=\rho}\frac{f(\zeta)}{(\zeta-a)^{n+1}}\,\mathrm{d}\zeta$，其中 $\rho\in(r,R)$；积分值与 $\rho$ 无关，系数由积分唯一确定，故展开唯一。$\square$

实际计算 Laurent 展开时通常不用积分公式：先以 $a$ 为圆心、以各奇点到 $a$ 的距离为半径把平面分成若干圆环，再利用已知的几何级数展开式按 $z-a$ 的幂次整理。

例如 $\dfrac{1}{z-1}$ 在 $|z|<1$ 内为 $-\sum_{n=0}^{\infty}z^n$，在 $|z|>1$ 内为 $\sum_{n=1}^{\infty}z^{-n}$；同一个函数在不同圆环内展开不同。

Laurent 系数中的 $c_{-1}$ 就是[留数及其应用](residue.md)中所定义的留数。

## 4. 孤立奇点的分类

孤立奇点的类型由 Laurent 展开的主部决定，这使奇点的判定归结为级数计算。

!!! abstract "定义 4.1（孤立奇点与主部）"
    若 $f$ 在 $a$ 的某个去心邻域 $0<|z-a|<\rho$ 内解析而在 $a$ 不解析（或无定义），则称 $a$ 为 $f$ 的**孤立奇点**（isolated singularity）。此时 $f$ 在 $0<|z-a|<\rho$ 内的 Laurent 展开中，负幂部分 $\sum_{n=1}^{\infty}c_{-n}(z-a)^{-n}$ 称为 $f$ 在 $a$ 处的**主部**（principal part）。

!!! abstract "定理 4.1（孤立奇点的分类）"
    设 $a$ 是 $f$ 的孤立奇点，其在 $a$ 处的主部为 $\sum_{n=1}^{\infty}c_{-n}(z-a)^{-n}$，则：

    - 若主部为零，称 $a$ 为**可去奇点**（removable singularity），此时 $\lim_{z\to a}f(z)$ 存在且有限，补充定义后 $f$ 在 $a$ 解析；
    - 若主部只有有限项且 $c_{-m}\ne0$（$m\ge1$），称 $a$ 为 **$m$ 阶极点**（pole of order $m$），此时 $\lim_{z\to a}f(z)=\infty$；$m=1$ 时称为**简单极点**；
    - 若主部有无穷多项，称 $a$ 为**本性奇点**（essential singularity），此时 $f$ 在 $a$ 附近既无有限极限也无无穷极限。

??? note "证明"
    **要证**：可去奇点处极限存在且有限，$m$ 阶极点处极限为 $\infty$，本性奇点处极限既不为有限值也不为 $\infty$。

    **已知**：$a$ 是 $f$ 的孤立奇点，$f$ 在 $0<|z-a|<\rho$ 内的 Laurent 展开由定理 3.1 给出，主部为 $\sum_{n=1}^{\infty}c_{-n}(z-a)^{-n}$。

    **第一步（可去奇点）**：主部为零时，$f(z)=\sum_{n=0}^{\infty}c_n(z-a)^n$ 在 $|z-a|<\rho$ 内是幂级数，在 $a$ 的值为 $c_0$，故 $\lim_{z\to a}f(z)=c_0$。

    **第二步（极点）**：主部为 $\sum_{n=1}^{m}c_{-n}(z-a)^{-n}$ 且 $c_{-m}\ne0$ 时，

    $$(z-a)^mf(z)=c_{-m}+c_{-m+1}(z-a)+c_{-m+2}(z-a)^2+\cdots,$$

    右端在 $a$ 解析且取非零值 $c_{-m}$，故 $|f(z)|\to\infty$（$z\to a$）。

    **第三步（本性奇点）**：若主部有无穷多项而 $\lim_{z\to a}f(z)$ 有限，则 $f$ 在 $a$ 附近有界；由定理 3.1 的系数公式，$|c_{-n}|\le M\rho^n$（$n\ge1$），令 $\rho\to0$ 得一切 $c_{-n}=0$，与主部有无穷多项矛盾。若 $\lim_{z\to a}f(z)=\infty$，则 $1/f$ 在 $a$ 的去心邻域解析且趋于 $0$，补充定义后解析，其 Taylor 展开首个非零项为 $b_m(z-a)^m$（$b_m\ne0$，$m\ge1$），于是 $f(z)=(z-a)^{-m}/[b_m+b_{m+1}(z-a)+\cdots]$，主部只有有限项，矛盾。

    **结论**：三种情形分别对应可去奇点、极点与本性奇点，极限行为如上。$\square$

因此判定奇点类型的方法是：写出 $a$ 处的 Laurent 展开并检查主部，而不必直接研究极限。

!!! abstract "定义 4.2（零点）"
    若 $f$ 在 $a$ 解析且 $f(a)=0$，则称 $a$ 为 $f$ 的**零点**（zero）。若 $f(z)=(z-a)^m\varphi(z)$，其中 $\varphi$ 在 $a$ 解析且 $\varphi(a)\ne0$，则称 $a$ 为 $f$ 的 **$m$ 阶零点**。

    此时 $1/f$ 在 $a$ 有 $m$ 阶极点；反之，$f$ 的 $m$ 阶极点对应 $1/f$ 的 $m$ 阶零点。

判定极点阶数有一个常用准则：若 $f=P/Q$，$P,Q$ 在 $a$ 解析，$P(a)\ne0$，而 $Q$ 在 $a$ 有 $m$ 阶零点，则 $a$ 是 $f$ 的 $m$ 阶极点；若 $P$ 在 $a$ 也有零点，则先约去公因子再判断。

可去奇点还有有界判别法（Riemann 定理）：若 $f$ 在 $0<|z-a|<\rho$ 内解析且在 $a$ 的某去心邻域内有界，则同定理 4.1 证明第三步中的估计 $|c_{-n}|\le M\rho^n$，令 $\rho\to0$ 得主部为零，故 $a$ 是可去奇点。

对无穷远点，令 $w=1/z$，按 $g(w)=f(1/w)$ 在 $w=0$ 的奇点类型定义 $f$ 在 $z=\infty$ 的类型；例如 $z^2$ 在 $\infty$ 为二阶极点，$\mathrm{e}^z$ 在 $\infty$ 为本性奇点。

## 5. 解析延拓与唯一性定理

解析函数由它在一点附近的局部信息唯一决定，因此可以把定义域沿曲线逐步扩大。

!!! abstract "定义 5.1（解析延拓）"
    设 $f$ 在区域 $D$ 内解析，$G$ 是包含 $D$ 的区域。若存在 $G$ 内解析的函数 $F$，使 $F(z)=f(z)$ 对一切 $z\in D$ 成立，则称 $F$ 是 $f$ 从 $D$ 到 $G$ 的**解析延拓**（analytic continuation）。

!!! abstract "定理 5.1（唯一性定理）"
    设 $f,g$ 在区域 $D$ 内解析。若存在 $D$ 内具有聚点的点集 $E\subseteq D$，使 $f(z)=g(z)$ 对一切 $z\in E$ 成立，则 $f\equiv g$ 于 $D$。特别地，解析延拓若存在，必唯一。

??? note "证明"
    **要证**：若 $h=f-g$ 在 $D$ 内解析且在具有聚点的点集 $E\subseteq D$ 上为零，则 $h$ 在 $D$ 内恒为零。

    **已知**：$h=f-g$ 在 $D$ 内解析，$E\subseteq D$ 有聚点 $a\in D$，且 $h(z)=0$ 对一切 $z\in E$ 成立。

    **第一步（局部恒零）**：设 $a\in D$ 是 $E$ 的聚点。若 $h$ 在 $a$ 的某邻域内不恒为零，把 $h$ 在 $a$ 处展开为 Taylor 级数（定理 2.1），设 $c_m$ 是首个非零系数，则 $h(z)=(z-a)^m\varphi(z)$，其中 $\varphi$ 在 $a$ 连续且 $\varphi(a)=c_m\ne0$。于是在 $a$ 的某去心邻域内 $h(z)\ne0$，与 $a$ 是 $h$ 零点的聚点矛盾。故 $h$ 在 $a$ 的某邻域内恒为零。

    **第二步（连通性）**：令 $U=\{z\in D:h(z)=0\}$。由第一步，$U$ 是开集；由 $h$ 连续，$U$ 是闭集；又 $U\ne\varnothing$，而 $D$ 连通，故 $U=D$。

    **结论**：$h\equiv0$，即 $f\equiv g$，解析延拓若存在必唯一。$\square$

解析延拓可以沿曲线逐段进行：在收敛圆内取新中心再展开，把收敛圆盘一步步移出原区域。沿不同路径延拓可能得到不同的单值分支，例如绕原点一周延拓 $\operatorname{Ln}z$ 时函数值增加 $2\pi\mathrm{i}$。

解析延拓也是定义特殊函数的出发点：例如 Gamma 函数 $\Gamma(z)=\int_0^{\infty}t^{z-1}\mathrm{e}^{-t}\,\mathrm{d}t$ 先在 $\operatorname{Re}z>0$ 定义，再由函数方程 $\Gamma(z+1)=z\Gamma(z)$ 逐步延拓到除 $0,-1,-2,\dots$ 外的复平面。同样，Riemann ζ 函数 $\zeta(s)=\sum_{n=1}^{\infty}n^{-s}$ 先由 $\operatorname{Re}s>1$ 中的收敛级数定义，再解析延拓到除 $s=1$ 外的整个复平面。

## 例题

!!! example "例 6.1（Taylor 展开与收敛半径）"
    求 $f(z)=\dfrac{1}{1+z^2}$ 在 $z=0$ 处的 Taylor 展开，并求收敛半径。

??? note "解答"
    由几何级数 $\dfrac{1}{1-w}=\sum_{n=0}^{\infty}w^n$（$|w|<1$），取 $w=-z^2$ 得

    $$\frac{1}{1+z^2}=\sum_{n=0}^{\infty}(-1)^nz^{2n}=1-z^2+z^4-z^6+\cdots\qquad(|z|<1).$$

    $f$ 的奇点为 $z=\pm\mathrm{i}$，到原点的距离均为 $1$，故收敛半径 $R=1$，与“收敛半径等于到最近奇点的距离”一致。

!!! example "例 6.2（孤立奇点的判定）"
    判断 $z=0$ 是下列函数的何种奇点：$\dfrac{\sin z}{z^3}$，$z^2\mathrm{e}^{1/z}$，$\dfrac{\mathrm{e}^z-1}{z}$。

??? note "解答"
    - $\dfrac{\sin z}{z^3}=\dfrac1{z^3}\left(z-\dfrac{z^3}{6}+\cdots\right)=\dfrac1{z^2}-\dfrac16+\cdots$，主部为 $1/z^2$，故 $z=0$ 是二阶极点。
    - $z^2\mathrm{e}^{1/z}=z^2\left(1+\dfrac1z+\dfrac{1}{2z^2}+\dfrac{1}{6z^3}+\cdots\right)=z^2+z+\dfrac12+\dfrac{1}{6z}+\cdots$，主部有无穷多项，故 $z=0$ 是本性奇点。
    - $\dfrac{\mathrm{e}^z-1}{z}=\dfrac{(1+z+z^2/2+\cdots)-1}{z}=1+\dfrac z2+\cdots$，主部为零，故 $z=0$ 是可去奇点（补充定义 $f(0)=1$ 后解析）。

## 习题

1. 在圆环 $1<|z|<2$ 内把 $\dfrac{1}{(z-1)(z-2)}$ 展开为 Laurent 级数。
2. 设 $f$ 在 $|z|<1$ 内解析，且 $f\left(\dfrac1n\right)=0$（$n=2,3,\dots$）。证明 $f\equiv0$。

??? note "习题答案"
    **1.** $\dfrac{1}{(z-1)(z-2)}=\dfrac{1}{z-2}-\dfrac{1}{z-1}=-\dfrac{1}{2}\cdot\dfrac{1}{1-z/2}-\dfrac1z\cdot\dfrac{1}{1-1/z}$。当 $1<|z|<2$ 时 $|z/2|<1$、$|1/z|<1$，故

    $$\frac{1}{(z-1)(z-2)}=-\sum_{n=0}^{\infty}\frac{z^n}{2^{n+1}}-\sum_{n=1}^{\infty}\frac{1}{z^n}.$$

    **2.** 令 $E=\{1/n:n=2,3,\dots\}$，则 $E\subseteq\{|z|<1\}$ 且以 $0$ 为聚点。$f$ 在 $E$ 上为零，由定理 5.1 得 $f\equiv0$。

## 相关页面

- 先修：[解析函数](analytic.md)、[复积分与 Cauchy 定理](integration.md)：解析性与 Cauchy 积分公式、高阶导数公式。
- 后续：[留数及其应用](residue.md)、[保形变换](conformal.md)、[拉普拉斯变换](laplace-transform.md)：Laurent 展开、解析延拓与级数计算在后续方法中的使用。
- 应用：[特殊函数](special-functions.md)：幂级数方法用于定义和展开特殊函数。
