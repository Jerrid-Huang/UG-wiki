# Laurent 展开与残数定理

Taylor 级数只在圆盘内收敛，无法描述在圆环上全纯但在环内有奇点的函数。Laurent 展开用正幂与负幂两部分刻画圆环上的全纯函数，并用主要部分对孤立奇点分类；其系数 $c_{-1}$ 的圆周积分引出残数定理，把围道积分化为局部计算，也是计算各类定积分的系统工具。

!!! tip "前置与后续"
    前置：[解析函数](holomorphic.md)、[Cauchy 积分定理与积分公式](cauchy-integral.md)与 [Taylor 级数](taylor.md)。后续：[解析延拓](continuation.md)、[保形变换](conformal.md)与[调和函数](harmonic.md)；也可对照旧数学物理页的[残数计算](../math-physics/residue.md)与[级数](../math-physics/series.md)。

## 1. Laurent 展开

Taylor 级数的收敛域只能是圆盘，因此当函数在圆环上全纯、而环内存在奇点时，非负幂项不足以展开函数。加入负幂项后，环内的奇点由主要部分吸收，环外的奇点由全纯部分承担。

!!! abstract "定义 1.1（Laurent 级数）"
    形如

    $$\sum_{n=-\infty}^{\infty}a_n(z-z_0)^n=\sum_{n=0}^{\infty}a_n(z-z_0)^n+\sum_{n=1}^{\infty}a_{-n}(z-z_0)^{-n}$$

    的级数称为 **Laurent 级数**。右端第一个级数称为**全纯部分**，第二个称为**主要部分**。当两个级数都收敛时称该 Laurent 级数收敛；它的收敛域为圆环 $r<|z-z_0|<R$，其中 $R$ 是正幂部分的收敛半径，$r$ 由负幂部分作代换 $w=1/(z-z_0)$ 后的收敛半径确定；若 $r\ge R$，则两部分不能同时收敛。

!!! abstract "定理 1.1（Laurent 展开定理）"
    设 $f$ 在圆环 $D=\{z:r<|z-z_0|<R\}$ 内全纯，其中 $0\le r<R\le\infty$。则对每个 $z\in D$ 有

    $$f(z)=\sum_{n=-\infty}^{\infty}a_n(z-z_0)^n,$$

    其中对任意 $r<\rho<R$，

    $$a_n=\frac{1}{2\pi i}\int_{|\zeta-z_0|=\rho}\frac{f(\zeta)}{(\zeta-z_0)^{n+1}}\,d\zeta,$$

    积分沿逆时针方向。该级数在 $D$ 内绝对收敛且内闭一致收敛，并且展开式唯一。

??? note "证明"
    **要证**：$f$ 在 $D$ 内可展开为上述 Laurent 级数，级数内闭一致收敛且展开式唯一。

    **已知**：多连通域上的 Cauchy 积分公式：对 $z\in D$ 与 $r<r_1<|z-z_0|<r_2<R$ 有

    $$f(z)=\frac{1}{2\pi i}\left(\int_{|\zeta-z_0|=r_2}-\int_{|\zeta-z_0|=r_1}\right)\frac{f(\zeta)}{\zeta-z}\,d\zeta,$$

    以及 $\frac{1}{1-w}=\sum_{n=0}^{\infty}w^n$ 在 $|w|<1$ 内成立且在 $|w|\le q<1$ 上一致收敛。

    **第一步**（外圆周）：对 $\zeta$ 在 $|\zeta-z_0|=r_2$ 上，$|(z-z_0)/(\zeta-z_0)|<1$，故 $\frac{1}{\zeta-z}=\sum_{n=0}^{\infty}\frac{(z-z_0)^n}{(\zeta-z_0)^{n+1}}$；逐项积分并把圆周 $|\zeta-z_0|=r_2$ 换为 $|\zeta-z_0|=\rho$，得

    $$\frac{1}{2\pi i}\int_{|\zeta-z_0|=r_2}\frac{f(\zeta)}{\zeta-z}\,d\zeta=\sum_{n=0}^{\infty}a_n(z-z_0)^n.$$

    **第二步**（内圆周）：对 $\zeta$ 在 $|\zeta-z_0|=r_1$ 上，$|(\zeta-z_0)/(z-z_0)|<1$，故 $\frac{1}{\zeta-z}=-\sum_{n=1}^{\infty}\frac{(\zeta-z_0)^{n-1}}{(z-z_0)^n}$；同样逐项积分并换圆周，得

    $$-\frac{1}{2\pi i}\int_{|\zeta-z_0|=r_1}\frac{f(\zeta)}{\zeta-z}\,d\zeta=\sum_{n=-\infty}^{-1}a_n(z-z_0)^n.$$

    **第三步**（收敛性与唯一性）：两式中几何级数的公比在 $D$ 的任一紧集上一致小于 $1$，故展开内闭一致收敛。若 $f(z)=\sum_{n=-\infty}^{\infty}a'_n(z-z_0)^n$ 是任一展开，乘 $(z-z_0)^{-m-1}$ 后沿 $|z-z_0|=\rho$ 逐项积分，只有 $n=m$ 项留下，得 $a'_m=a_m$，故展开唯一。

    **结论**：两式相加即得定理中的 Laurent 展开与系数公式，且展开内闭一致收敛、唯一。$\square$

## 2. 孤立奇点

Laurent 展开把孤立奇点附近的性态归结为主要部分。按主要部分含多少负幂项，奇点分为可去奇点、极点与本性奇点；极限行为则给出不依赖于展开式的判别。

!!! abstract "定义 2.1（孤立奇点及其分类）"
    若 $f$ 在去心圆盘 $0<|z-z_0|<R$ 内全纯，则称 $z_0$ 为 $f$ 的**孤立奇点**。按 $z\to z_0$ 时的极限行为分为三类：若 $\lim_{z\to z_0}f(z)$ 存在且有限，称 $z_0$ 为**可去奇点**；若 $\lim_{z\to z_0}f(z)=\infty$，称 $z_0$ 为**极点**；若极限不存在，称 $z_0$ 为**本性奇点**。

!!! abstract "定理 2.1（Riemann 可去奇点定理）"
    设 $z_0$ 是 $f$ 的孤立奇点。则下列三件事等价：$z_0$ 是 $f$ 的可去奇点；$f$ 在 $z_0$ 的某去心邻域内有界；$f$ 在 $z_0$ 附近的 Laurent 展开没有负幂项。

??? note "证明"
    **要证**：上述三个条件等价。

    **已知**：定义 2.1；定理 1.1 的系数公式；当圆周 $|\zeta-z_0|=\rho$ 上 $|f(\zeta)|\le M$ 时，对 $n\ge1$ 有 $|a_{-n}|\le M\rho^n$（由积分估值）。

    **第一步**（可去 $\Rightarrow$ 有界 $\Rightarrow$ 无负幂项）：可去奇点附近 $f$ 有有限极限，故有界。若去心邻域内 $|f(\zeta)|\le M$，由系数公式

    $$a_{-n}=\frac{1}{2\pi i}\int_{|\zeta-z_0|=\rho}f(\zeta)(\zeta-z_0)^{n-1}\,d\zeta$$

    得 $|a_{-n}|\le M\rho^n$。令 $\rho\to0$ 即得 $a_{-n}=0$（$n\ge1$），故主要部分为零。

    **第二步**（无负幂项 $\Rightarrow$ 可去）：若所有 $a_{-n}=0$，则 $f(z)=\sum_{n=0}^{\infty}a_n(z-z_0)^n$；令 $f(z_0)=a_0$，右端在 $|z-z_0|<R$ 内全纯，故 $z_0$ 是可去奇点。

    **结论**：三个条件等价。$\square$

!!! abstract "命题 2.1（极点与零点）"
    设 $z_0$ 是 $f$ 的孤立奇点。则 $z_0$ 是 $f$ 的极点当且仅当 $z_0$ 是 $1/f$ 的零点（约定 $1/f(z_0)=0$）。若 $1/f$ 在 $z_0$ 有 $m$ 阶零点，则 $f$ 在 $z_0$ 的 Laurent 展开的主要部分为有限项

    $$f(z)=\frac{a_{-m}}{(z-z_0)^m}+\cdots+\frac{a_{-1}}{z-z_0}+\sum_{n=0}^{\infty}a_n(z-z_0)^n,\qquad a_{-m}\ne0,$$

    此时称 $z_0$ 为 $f$ 的 $m$ 阶极点。

于是可去奇点的主要部分为零，$m$ 阶极点的主要部分恰有 $m$ 项，本性奇点的主要部分有无穷多项。

!!! abstract "定理 2.2（Weierstrass–Casorati 定理）"
    设 $z_0$ 是 $f$ 的本性奇点。则对任意 $A\in\mathbb C_\infty$，存在点列 $z_n\to z_0$ 使 $\lim_{n\to\infty}f(z_n)=A$。

!!! abstract "定理 2.3（Picard 大定理）"
    全纯函数在本性奇点的邻域内无穷多次取到每个有限复值，至多有一个例外值。

例如 $e^{1/z}$ 在 $z=0$ 的本性奇点附近，对任意 $a\ne0$，取 $z_n=(\log a+2n\pi i)^{-1}\to0$ 即有 $e^{1/z_n}=a$，而 $0$ 是它唯一取不到的值。

## 3. 整函数与亚纯函数

整函数处处全纯，亚纯函数允许极点。函数在无穷远点的奇点类型决定了它的形式：整函数若在无穷远点全纯或只有极点，就分别是常数或多项式；亚纯函数若在无穷远点可去或只有极点，则必为有理函数。

!!! abstract "定义 3.1（整函数与亚纯函数）"
    在整个复平面 $\mathbb C$ 上全纯的函数称为**整函数**。在 $\mathbb C$ 上除极点外处处全纯的函数称为**亚纯函数**。整函数与有理函数都是亚纯函数；不是多项式的整函数称为**超越整函数**，如 $e^z,\sin z,\cos z$，其无穷远点必为本性奇点。

!!! abstract "性质 3.1（零点与极点的离散性）"
    非恒零全纯函数在区域内的零点没有聚点；亚纯函数在区域内的极点也没有聚点。因而在任一紧集内，非恒零亚纯函数只有有限个零点与极点，它们只能向区域的边界或无穷远点聚集。

!!! abstract "定理 3.1（无穷远点处的整函数与亚纯函数）"
    设 $f$ 是整函数。若 $\infty$ 是 $f$ 的可去奇点，则 $f$ 为常数；若 $\infty$ 是 $f$ 的 $m$ 阶极点，则 $f$ 为 $m$ 次多项式。设 $f$ 在 $\mathbb C$ 上亚纯。若 $\infty$ 是 $f$ 的可去奇点或极点，则 $f$ 是有理函数，且可分解为部分分式之和。

??? note "证明"
    **要证**：整函数在无穷远点可去时为常数、为 $m$ 阶极点时为 $m$ 次多项式；亚纯函数在无穷远点可去或为极点时为有理函数并可写成部分分式。

    **已知**：整函数的 Taylor 展开；无穷远点邻域的 Laurent 展开（定理 1.1 经 $z\mapsto1/z$），在可去时为 $\sum_{n=0}^{\infty}b_{-n}z^{-n}$，在 $m$ 阶极点时为 $b_mz^m+\cdots+b_0+\sum_{n=1}^{\infty}b_{-n}z^{-n}$；性质 3.1。

    **第一步**（整函数）：整函数的 Taylor 展开 $\sum_{n=0}^{\infty}a_nz^n$ 在 $R<|z|<\infty$ 也成立。若 $\infty$ 可去，展开只有非正幂，故 $a_n=0$（$n\ge1$），$f$ 为常数；若 $\infty$ 为 $m$ 阶极点，则 $a_n=0$（$n>m$），$f$ 为 $m$ 次多项式。

    **第二步**（亚纯函数）：取 $R>0$ 使 $f$ 在 $R<|z|<\infty$ 全纯。由性质 3.1，$f$ 在 $|z|\le R$ 内只有有限个极点 $z_1,\dots,z_n$。令 $h_j$ 为 $f$ 在 $z_j$ 的主要部分，$g$ 为 $f$ 在 $\infty$ 的主要部分（$\infty$ 可去时 $g=0$，为极点时 $g$ 是多项式）。则 $F=f-\sum_{j=1}^{n}h_j-g$ 在 $\mathbb C_\infty$ 上各奇点的主要部分均被消去，因而全纯；由第一步，$F$ 为常数 $c$。于是

    $$f(z)=c+g(z)+\sum_{j=1}^{n}h_j(z),$$

    这是有理函数，也是部分分式分解。

    **结论**：两类函数的无穷远点类型分别决定了多项式与有理函数的形式。$\square$

## 4. 残数定理

Laurent 展开中只有 $c_{-1}$ 对沿闭曲线的积分有贡献：对圆周逐项积分时，只有 $n=-1$ 项留下 $2\pi i$。这个系数因而称为残数；残数定理把边界上的积分化为内部有限个残数之和。

!!! abstract "定义 4.1（残数）"
    设 $z_0$ 是 $f$ 的孤立奇点，$f$ 在 $z_0$ 附近的 Laurent 展开为 $f(z)=\sum_{n=-\infty}^{\infty}c_n(z-z_0)^n$。称 $c_{-1}$ 为 $f$ 在 $z_0$ 的**残数**，记作 $\operatorname{Res}(f,z_0)$。对 $0<\rho<R$，沿圆周逆时针积分有

    $$\int_{|z-z_0|=\rho}f(z)\,dz=2\pi i\operatorname{Res}(f,z_0).$$

!!! abstract "定义 4.2（无穷远点的残数）"
    若 $f$ 在 $R<|z|<\infty$ 内全纯，定义以下积分（沿圆周逆时针方向）：

    $$\operatorname{Res}(f,\infty)=-\frac{1}{2\pi i}\int_{|z|=\rho}f(z)\,dz,\qquad \rho>R.$$

    若该区域内的 Laurent 展开为 $f(z)=\sum_{n=-\infty}^{\infty}b_nz^n$，则 $\operatorname{Res}(f,\infty)=-b_{-1}$。

!!! abstract "命题 4.1（极点处的残数）"
    设 $z_0$ 是 $f$ 的 $m$ 阶极点，则

    $$\operatorname{Res}(f,z_0)=\frac{1}{(m-1)!}\lim_{z\to z_0}\frac{d^{m-1}}{dz^{m-1}}\bigl[(z-z_0)^mf(z)\bigr].$$

    特别地，$m=1$ 时 $\operatorname{Res}(f,z_0)=\lim_{z\to z_0}(z-z_0)f(z)$。

??? note "证明"
    **要证**：$m$ 阶极点处的残数公式，以及 $m=1$ 时的特例。

    **已知**：$z_0$ 为 $m$ 阶极点时 $f(z)=g(z)/(z-z_0)^m$，其中 $g$ 在 $z_0$ 全纯且 $g(z_0)\ne0$；Taylor 展开。

    **第一步**：把 $g$ 在 $z_0$ 展开，

    $$f(z)=\sum_{n=0}^{\infty}\frac{g^{(n)}(z_0)}{n!}(z-z_0)^{n-m}.$$

    **第二步**：这是 $f$ 在 $z_0$ 的 Laurent 展开，$(z-z_0)^{-1}$ 的系数对应 $n=m-1$，故 $\operatorname{Res}(f,z_0)=g^{(m-1)}(z_0)/(m-1)!$。又 $g(z)=(z-z_0)^mf(z)$，求导取极限即得公式；$m=1$ 时化为 $\lim_{z\to z_0}(z-z_0)f(z)$。

    **结论**：公式及特例成立。$\square$

!!! abstract "命题 4.2（$g/h$ 型一阶极点的残数）"
    设 $f=g/h$，$g,h$ 在 $z_0$ 全纯，$g(z_0)\ne0$，$h(z_0)=0$，$h'(z_0)\ne0$。则 $z_0$ 是 $f$ 的一阶极点，且

    $$\operatorname{Res}(f,z_0)=\frac{g(z_0)}{h'(z_0)}.$$

!!! abstract "定理 4.1（残数定理）"
    设 $D$ 是有界区域，$\partial D$ 由有限条简单闭曲线组成并取正向。若 $f$ 在 $D$ 内除孤立奇点 $z_1,\dots,z_n$ 外全纯，在 $\overline D$ 上除这些点外连续，则

    $$\int_{\partial D}f(z)\,dz=2\pi i\sum_{k=1}^{n}\operatorname{Res}(f,z_k).$$

??? note "证明"
    **要证**：边界积分等于内部各奇点残数和的 $2\pi i$ 倍。

    **已知**：定义 4.1 的圆周积分公式；多连通区域上的 Cauchy 积分定理；$f$ 在 $\overline D\setminus\{z_1,\dots,z_n\}$ 上连续。

    **第一步**：在每个 $z_k$ 周围取互不相交、完全位于 $D$ 内的小圆周 $\gamma_k$，取逆时针方向。由多连通区域上的 Cauchy 积分定理，$\partial D$ 上的积分等于各 $\gamma_k$ 上积分之和。

    **第二步**：由定义 4.1，$\int_{\gamma_k}f(z)\,dz=2\pi i\operatorname{Res}(f,z_k)$；代入第一步即得。

    **结论**：公式成立。$\square$

!!! abstract "定理 4.2（残数总和定理）"
    若 $f$ 在 $\mathbb C$ 上除孤立奇点 $z_1,\dots,z_n$ 外全纯，则

    $$\sum_{k=1}^{n}\operatorname{Res}(f,z_k)+\operatorname{Res}(f,\infty)=0.$$

??? note "证明"
    **要证**：有限奇点残数与无穷远点残数之和为零。

    **已知**：定理 4.1；定义 4.2。

    **第一步**：取 $\rho$ 充分大，使所有 $z_k$ 都在 $|z|<\rho$ 内。在圆盘 $|z|<\rho$ 上用定理 4.1，得 $\int_{|z|=\rho}f(z)\,dz=2\pi i\sum_{k=1}^{n}\operatorname{Res}(f,z_k)$。

    **第二步**：由定义 4.2，$\int_{|z|=\rho}f(z)\,dz=-2\pi i\operatorname{Res}(f,\infty)$。代入第一步并除以 $2\pi i$，即得结论。

    **结论**：公式成立。$\square$

## 5. 用残数定理计算定积分

残数定理把实轴上的积分转化为辅助围道内的残数计算。关键是按被积函数的奇点位置、增长性与多值性选取复函数 $F(z)$ 与辅助曲线，使非实轴部分在极限下消失或可直接算出。

!!! abstract "定理 5.1（上半平面半圆围道）"
    设 $f$ 在上半平面 $\{\operatorname{Im}z>0\}$ 内除有限个奇点 $a_1,\dots,a_n$ 外全纯，在闭上半平面内除这些点外连续，且 $\lim_{z\to\infty}zf(z)=0$（$z$ 在上半平面内趋于无穷）。则

    $$\int_{-\infty}^{\infty}f(x)\,dx=2\pi i\sum_{k=1}^{n}\operatorname{Res}(f,a_k).$$

??? note "证明"
    **要证**：实轴上的无穷积分等于上半平面各奇点残数和的 $2\pi i$ 倍。

    **已知**：定理 4.1；条件 $\lim zf(z)=0$；曲线积分估值。

    **第一步**：取 $R$ 充分大，使 $a_k$ 都在上半圆盘 $|z|<R,\operatorname{Im}z>0$ 中；记 $C_R=\{Re^{i\theta}:0\le\theta\le\pi\}$。由定理 4.1，

    $$\int_{-R}^{R}f(x)\,dx+\int_{C_R}f(z)\,dz=2\pi i\sum_{k=1}^{n}\operatorname{Res}(f,a_k).$$

    **第二步**：记 $M(R)=\max_{C_R}|f(z)|$。由 $\lim zf(z)=0$ 得 $RM(R)\to0$，故 $\bigl|\int_{C_R}f(z)\,dz\bigr|\le\pi RM(R)\to0$。令 $R\to\infty$ 即得公式。

    **结论**：公式成立。$\square$

对既约有理函数 $P/Q$，当 $\deg Q\ge\deg P+2$ 且 $Q$ 在实轴上无零点时，条件自动满足，积分等于 $2\pi i$ 乘以上半平面各零点处的残数之和。

!!! abstract "引理 5.1（Jordan 引理）"
    设 $f$ 在 $\{z:R_0\le|z|<\infty,\operatorname{Im}z\ge0\}$ 上连续，且 $\lim_{z\to\infty,\operatorname{Im}z\ge0}f(z)=0$。则对任意 $\alpha>0$，

    $$\lim_{R\to\infty}\int_{C_R}e^{i\alpha z}f(z)\,dz=0,$$

    其中 $C_R$ 是上半圆周 $z=Re^{i\theta}$（$0\le\theta\le\pi$，逆时针）。

!!! abstract "定理 5.2（Fourier 型积分）"
    设 $f$ 在上半平面内除有限个奇点 $a_1,\dots,a_n$ 外全纯，在闭上半平面内除这些点外连续，且 $\lim_{z\to\infty,\operatorname{Im}z\ge0}f(z)=0$。则对任意 $\alpha>0$，

    $$\int_{-\infty}^{\infty}e^{i\alpha x}f(x)\,dx=2\pi i\sum_{k=1}^{n}\operatorname{Res}\bigl(e^{i\alpha z}f(z),a_k\bigr).$$

取实部或虚部，即得 $\int_{-\infty}^{\infty}f(x)\cos\alpha x\,dx$ 与 $\int_{-\infty}^{\infty}f(x)\sin\alpha x\,dx$ 的相应公式。

!!! abstract "引理 5.2（小圆弧引理）"
    设 $f$ 在扇形域 $G=\{z=a+\rho e^{i\theta}:0<\rho\le\rho_0,\theta_0\le\theta\le\theta_0+\alpha\}$ 上连续，且 $\lim_{z\to a}(z-a)f(z)=A$，则

    $$\lim_{\rho\to0}\int_{\gamma_\rho}f(z)\,dz=iA\alpha,$$

    其中 $\gamma_\rho=\{a+\rho e^{i\theta}:\theta_0\le\theta\le\theta_0+\alpha\}$ 沿辐角增加方向。

当 $f$ 在实轴上有奇点时，就用引理 5.2 计算绕过奇点的小圆弧贡献；取 $f(z)=e^{iz}/z$ 绕 $0$ 的上半小圆弧，$A=1$，弧角 $\alpha=\pi$，方向相反时贡献为 $-i\pi$。

**三角有理积分。** 对 $\int_0^{2\pi}R(\sin\theta,\cos\theta)\,d\theta$，令 $z=e^{i\theta}$，则

$$\sin\theta=\frac{z-z^{-1}}{2i},\qquad \cos\theta=\frac{z+z^{-1}}{2},\qquad d\theta=\frac{dz}{iz},$$

积分化为 $|z|=1$ 上有理函数的围道积分。例如

$$\int_0^{2\pi}\frac{d\theta}{3+\cos\theta+2\sin\theta}=\pi,$$

换元后被积函数在单位圆内只有一个一阶极点，用残数定理即可算出此值。

**多值函数与割线。** 含 $z^{p-1}$ 或 $\log z$ 的积分要先取单值分支并选择带割线的围道。例如对

$$\int_0^\infty\frac{x^{p-1}}{1+x}\,dx=\frac{\pi}{\sin p\pi}\qquad(0<p<1),$$

取在正实轴上沿取实值的单值分支 $z^{p-1}=e^{(p-1)\log z}$（取 $0<\arg z<2\pi$），以正实轴为割线取钥匙孔围道：下岸相对于上岸的分支多出因子 $e^{2\pi i(p-1)}=e^{2\pi ip}$，大、小圆周上的积分由被积函数在 $\infty$ 与 $0$ 处的增长性趋于零。围道内只有一阶极点 $z=-1$，其余数为 $e^{\pi i(p-1)}$。于是

$$(1-e^{2\pi ip})\int_0^\infty\frac{x^{p-1}}{1+x}\,dx=2\pi i\,e^{\pi i(p-1)},$$

两边化简即得所证公式。

## 例题

!!! example "例 6.1"
    将 $f(z)=\dfrac{1}{(z-1)(z-2)}$ 分别在 $1<|z|<2$ 与 $|z|>2$ 上展开为 Laurent 级数。

??? note "解答"
    先分解为部分分式 $f(z)=\dfrac{1}{z-2}-\dfrac{1}{z-1}$。

    当 $1<|z|<2$ 时，$|z/2|<1$ 且 $|1/z|<1$，故

    $$f(z)=-\sum_{n=0}^{\infty}\frac{z^n}{2^{n+1}}-\sum_{n=1}^{\infty}\frac1{z^n}.$$

    当 $|z|>2$ 时，$|2/z|<1$ 且 $|1/z|<1$，故

    $$f(z)=\sum_{n=0}^{\infty}\frac{2^n-1}{z^{n+1}}.$$

!!! example "例 6.2"
    计算 $\int_{|z|=1}\dfrac{z^2\sin^2z}{(1-e^z)^5}\,dz$。

??? note "解答"
    $1-e^z$ 的零点为 $z=2\pi ik$，在 $|z|=1$ 内只有 $z=0$。在 $z=0$ 处，分子有 $4$ 阶零点（$z^2\sin^2z\sim z^4$），分母有 $5$ 阶零点，故 $z=0$ 为一阶极点。

    利用展开

    $$\frac{z^2\sin^2z}{(1-e^z)^5}=-\frac1z\frac{(1-z^2/3!+\cdots)^2}{(1+z/2!+\cdots)^5},$$

    右端分式在 $z=0$ 等于 $1$，故 $\operatorname{Res}= -1$，积分为 $-2\pi i$。

!!! example "例 6.3"
    计算 $\int_0^\infty\dfrac{\sin x}{x}\,dx$。

??? note "解答"
    取 $f(z)=e^{iz}/z$ 与由 $[-R,-\varepsilon]$、上半小圆弧、$[\varepsilon,R]$ 和上半大圆弧组成的围道，其中大圆弧逆时针、小圆弧顺时针。由 Cauchy 定理总积分为零；由 Jordan 引理大圆弧积分趋于 $0$，由引理 5.2 小圆弧积分趋于 $-i\pi$。于是

    $$\int_{-\infty}^{\infty}\frac{e^{ix}}{x}\,dx=i\pi,$$

    取虚部得 $\int_{-\infty}^{\infty}\frac{\sin x}{x}\,dx=\pi$，再由对称性得 $\int_0^\infty\frac{\sin x}{x}\,dx=\frac\pi2$。

## 习题

1. 将 $f(z)=\dfrac{1}{z(z-1)}$ 分别在 $0<|z|<1$ 与 $|z|>1$ 上展开为 Laurent 级数。
2. 计算 $\operatorname{Res}\left(\dfrac{1}{z^2+1},i\right)$ 与 $\operatorname{Res}\left(\dfrac{e^z}{(z-1)^2},1\right)$。
3. 计算 $\int_0^{2\pi}\dfrac{d\theta}{a+b\cos\theta}$，其中 $0<b<a$。

??? note "习题答案"
    **1.** 当 $0<|z|<1$ 时 $f(z)=-\frac1z\sum_{n=0}^{\infty}z^n=-\frac1z-1-z-\cdots$；当 $|z|>1$ 时 $f(z)=\frac1{z^2}\frac{1}{1-1/z}=\sum_{n=0}^{\infty}z^{-n-2}$。

    **2.** 由命题 4.2，$\operatorname{Res}(f,i)=\frac{1}{2i}$；$z=1$ 是 $e^z/(z-1)^2$ 的二阶极点，由命题 4.1 得残数为 $(e^z)'|_{z=1}=e$。

    **3.** 令 $z=e^{i\theta}$，积分化为 $|z|=1$ 上的有理函数积分。单位圆内极点为 $z=(-a+\sqrt{a^2-b^2})/b$（取模小于 $1$ 者），由命题 4.1 算得残数 $-i/\sqrt{a^2-b^2}$，故积分值为 $2\pi/\sqrt{a^2-b^2}$。

## 相关页面

- 先修：[解析函数](holomorphic.md)、[Cauchy 积分定理与积分公式](cauchy-integral.md)、[Taylor 级数](taylor.md)
- 后续：[解析延拓](continuation.md)、[保形变换](conformal.md)、[调和函数](harmonic.md)
- 旧数学物理页对照：[残数计算](../math-physics/residue.md)、[级数](../math-physics/series.md)、[复积分与 Cauchy 定理](../math-physics/integration.md)
- 课程索引：[复变函数](../index.md)
