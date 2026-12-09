# 解析函数的级数表示

解析函数在一点附近可以展开成幂级数，这是它与实函数最深刻的不同之一。Taylor 展开把解析函数写成“无限次多项式”，使逐项求导、积分与估值成为可能；在圆环上，Laurent 展开还允许出现负幂次，从而把孤立奇点按主部结构分成可去奇点、极点与本性奇点。本页最后介绍解析延拓的唯一性定理，说明解析函数由局部信息完全决定。

!!! tip "前置与后续"
    前置：[解析函数](analytic.md)与[复积分与 Cauchy 定理](integration.md)，特别是 Cauchy 积分公式与高阶导数公式。后续：[留数及其应用](residue.md)直接以 Laurent 展开定义留数；[拉普拉斯变换](laplace-transform.md)中的反演计算也依赖级数展开。

## 1. 复数项级数与幂级数

!!! abstract "定义 1.1（复数项级数）"
    设 $\{z_n\}$ 为复数列，称形式无穷和 $\sum_{n=0}^{\infty}z_n$ 为**复数项级数**（series of complex terms）。若部分和 $S_N=\sum_{n=0}^{N}z_n$ 当 $N\to\infty$ 时收敛于 $S$，则称级数**收敛**（convergent）于 $S$，记作 $\sum_{n=0}^{\infty}z_n=S$；否则称**发散**。若 $\sum_{n=0}^{\infty}|z_n|$ 收敛，则称原级数**绝对收敛**（absolutely convergent）。绝对收敛必收敛。

复数项级数的收敛与实部、虚部两个实级数的收敛等价；绝对收敛级数可以任意交换项的顺序。这些性质与实数情形完全平行，后面不再重复。

幂级数在收敛圆内还可以逐项相加、相乘，其和函数在收敛圆内解析。特别地，若两个幂级数在某个圆内具有相同的和函数，则它们的系数逐项相等；这是待定系数法求展开式的依据。

级数的收敛半径与函数奇点位置的对应关系，使得求 Taylor 展开时可以先用代数变形求出系数，再由最近的奇点直接写出收敛范围，两种方法互相校验。

此外，幂级数在收敛圆内确定的和函数一定是解析函数，因此“能写成幂级数”与“在圆内解析”是等价的，这一等价性是解析函数理论的一个基本特征。

!!! abstract "定理 1.1（幂级数的收敛圆，Abel 定理）"
    对幂级数 $\sum_{n=0}^{\infty}c_n(z-a)^n$（$c_n,a\in\mathbb{C}$），存在唯一的 $R\in[0,+\infty]$（称为**收敛半径**），使得
    - 当 $|z-a|<R$ 时级数绝对收敛，且在任何闭圆 $|z-a|\le\rho<R$ 上一致收敛；
    - 当 $|z-a|>R$ 时级数发散；
    - 在圆周 $|z-a|=R$ 上，收敛性需具体判断。
    
    收敛半径可由 $R=\dfrac{1}{\limsup_{n\to\infty}|c_n|^{1/n}}$ 计算；若极限 $\lim_{n\to\infty}\left|\dfrac{c_{n+1}}{c_n}\right|$ 存在，则 $R$ 等于该极限的倒数。

??? note "证明"
    **要证**：设 $R=1/\limsup_{n\to\infty}|c_n|^{1/n}$（约定 $1/0=+\infty$、$1/+\infty=0$），则级数在 $|z-a|<R$ 内绝对收敛、在任何闭圆 $|z-a|\le\rho<R$ 上一致收敛、在 $|z-a|>R$ 外发散。

    记 $L=\limsup_{n\to\infty}|c_n|^{1/n}$。由根值判别法，对固定的 $z$，$\sum|c_n(z-a)^n|$ 与 $\sum\bigl(|c_n|^{1/n}|z-a|\bigr)^n$ 同敛散，故当 $|z-a|<1/L$ 时绝对收敛，当 $|z-a|>1/L$ 时通项不趋于零而发散。取 $R=1/L$（约定 $1/0=+\infty$、$1/+\infty=0$），则级数在 $|z-a|<R$ 内绝对收敛、在 $|z-a|>R$ 外发散，故 $R$ 就是收敛半径。一致收敛性由 Weierstrass 判别法：在 $|z-a|\le\rho<R$ 上，$|c_n(z-a)^n|\le|c_n|\rho^n$ 且 $\sum|c_n|\rho^n$ 收敛。$\square$

幂级数在收敛圆内可逐项求导与逐项积分，且收敛半径不变。这一性质使它成为研究解析函数的强有力工具。

常见的例子有：$\sum_{n=0}^{\infty}\dfrac{z^n}{n!}$ 的收敛半径 $R=+\infty$；$\sum_{n=0}^{\infty}n!z^n$ 的收敛半径 $R=0$，只在 $z=0$ 收敛；$\sum_{n=0}^{\infty}z^n$ 的收敛半径 $R=1$。幂级数在收敛圆边界上的行为可以很复杂，但在边界上至少有一个奇点与收敛半径对应（见下一节 Taylor 展开）。

## 2. 解析函数的 Taylor 展开

!!! abstract "定理 2.1（Taylor 定理）"
    设 $f$ 在圆盘 $|z-a|<R$ 内解析，则 $f$ 在该圆盘内可展开为**Taylor 级数**（Taylor series）
    
    $$f(z)=\sum_{n=0}^{\infty}c_n(z-a)^n,\qquad c_n=\frac{f^{(n)}(a)}{n!}=\frac{1}{2\pi\mathrm{i}}\oint_{|\zeta-a|=\rho}\frac{f(\zeta)}{(\zeta-a)^{n+1}}\,\mathrm{d}\zeta,$$
    
    其中 $0<\rho<R$。该展开式是唯一的。

??? note "证明"
    **要证**：在 $|z-a|<R$ 内 $f(z)=\sum_{n=0}^{+\infty}c_n(z-a)^n$，其中 $c_n=\dfrac{f^{(n)}(a)}{n!}$，且这样的展开式唯一。

    任取 $z$ 满足 $|z-a|<\rho<R$，由 Cauchy 积分公式
    
    $$f(z)=\frac{1}{2\pi\mathrm{i}}\oint_{|\zeta-a|=\rho}\frac{f(\zeta)}{\zeta-z}\,\mathrm{d}\zeta.$$
    
    把被积函数写成
    
    $$\frac{1}{\zeta-z}=\frac{1}{(\zeta-a)-(z-a)}=\frac{1}{\zeta-a}\cdot\frac{1}{1-\dfrac{z-a}{\zeta-a}}.$$
    
    因为 $\left|\dfrac{z-a}{\zeta-a}\right|<1$，由几何级数展开并逐项积分（一致收敛保证可交换），
    
    $$\frac{1}{\zeta-z}=\sum_{n=0}^{\infty}\frac{(z-a)^n}{(\zeta-a)^{n+1}},\qquad f(z)=\sum_{n=0}^{\infty}(z-a)^n\cdot\frac{1}{2\pi\mathrm{i}}\oint_{|\zeta-a|=\rho}\frac{f(\zeta)}{(\zeta-a)^{n+1}}\,\mathrm{d}\zeta.$$
    
    由高阶导数公式，括号中的积分等于 $f^{(n)}(a)/n!$，故 Taylor 展开成立。唯一性由系数公式确定。$\square$

Taylor 定理的一个重要推论是：解析函数 $f$ 在 $a$ 处的 Taylor 级数的收敛半径，等于从 $a$ 到 $f$ 的最近奇点的距离。因此只要知道奇点位置，就能预判展开的适用范围，而不必逐个计算系数。

几个基本初等函数的展开式如下（指数函数与三角函数的展开式在整个复平面成立，几何级数只在单位圆盘内成立）：

$$\mathrm{e}^z=1+z+\frac{z^2}{2!}+\frac{z^3}{3!}+\cdots,$$

$$\sin z=z-\frac{z^3}{3!}+\frac{z^5}{5!}-\cdots,\qquad \cos z=1-\frac{z^2}{2!}+\frac{z^4}{4!}-\cdots,$$

$$\frac{1}{1-z}=1+z+z^2+z^3+\cdots\qquad(|z|<1).$$

!!! example "例 2.1"
    求 $f(z)=\dfrac{1}{1+z^2}$ 在 $z=0$ 处的 Taylor 展开及收敛半径。

??? note "解答"
    由几何级数 $\dfrac{1}{1-w}=\sum_{n=0}^{\infty}w^n$（$|w|<1$），取 $w=-z^2$ 得
    
    $$\frac{1}{1+z^2}=\sum_{n=0}^{\infty}(-1)^nz^{2n}=1-z^2+z^4-z^6+\cdots.$$
    
    奇点为 $z=\pm\mathrm{i}$，离原点最近的距离为 $1$，故收敛半径为 $R=1$。这与“收敛半径等于到最近奇点的距离”这一规律相符。

## 3. Laurent 展开

在圆环 $r<|z-a|<R$ 内，解析函数可以展开成含负幂次的级数，这是研究孤立奇点的关键。实际计算 Laurent 系数时，通常不用积分公式，而是利用已知的几何级数、指数函数与三角函数的展开式做代换，再按 $z-a$ 的幂次整理。称形如

$$\sum_{n=-\infty}^{\infty}c_n(z-a)^n=\cdots+\frac{c_{-2}}{(z-a)^2}+\frac{c_{-1}}{z-a}+c_0+c_1(z-a)+\cdots$$

的级数为**Laurent 级数**（Laurent series）。它由非负幂部分与负幂部分两部分组成，前者在 $|z-a|<R$ 收敛，后者在 $|z-a|>r$ 收敛，二者公共收敛区域恰为圆环。

!!! abstract "定理 3.1（Laurent 定理）"
    设 $f$ 在圆环 $D=\{z:r<|z-a|<R\}$（$0\le r<R\le+\infty$）内解析，则 $f$ 在 $D$ 内可唯一地展开为 Laurent 级数
    
    $$f(z)=\sum_{n=-\infty}^{\infty}c_n(z-a)^n,\qquad c_n=\frac{1}{2\pi\mathrm{i}}\oint_{|\zeta-a|=\rho}\frac{f(\zeta)}{(\zeta-a)^{n+1}}\,\mathrm{d}\zeta\quad(n\in\mathbb{Z}),$$
    
    其中 $r<\rho<R$，且积分沿逆时针方向。

??? note "证明"
    **要证**：在圆环 $r<|z-a|<R$ 内 $f(z)=\sum_{n=-\infty}^{+\infty}c_n(z-a)^n$，系数由题中的积分公式给出，且展开式唯一。

    取 $\rho_1,\rho_2$ 使 $r<\rho_1<|z-a|<\rho_2<R$。由多连通区域的 Cauchy 积分公式，
    
    $$f(z)=\frac{1}{2\pi\mathrm{i}}\oint_{|\zeta-a|=\rho_2}\frac{f(\zeta)}{\zeta-z}\,\mathrm{d}\zeta-\frac{1}{2\pi\mathrm{i}}\oint_{|\zeta-a|=\rho_1}\frac{f(\zeta)}{\zeta-z}\,\mathrm{d}\zeta.$$
    
    外圆上 $|z-a|<|\zeta-a|$，把 $\dfrac{1}{\zeta-z}$ 按 $\dfrac{z-a}{\zeta-a}$ 的几何级数展开，得到非负幂部分；内圆上 $|\zeta-a|<|z-a|$，按 $\dfrac{\zeta-a}{z-a}$ 展开，得到负幂部分。两部分的系数合并后恰为
    
    $$c_n=\frac{1}{2\pi\mathrm{i}}\oint_{|\zeta-a|=\rho}\frac{f(\zeta)}{(\zeta-a)^{n+1}}\,\mathrm{d}\zeta\qquad(n\in\mathbb{Z}),$$
    
    其中 $\rho$ 可取 $(r,R)$ 内任一值（积分值与 $\rho$ 无关）。唯一性由这一系数表达式保证。$\square$

Laurent 展开同样具有唯一性：若 $f$ 在同一圆环内有两个 Laurent 展开，则对应系数相等。因此无论用积分公式还是用代数变形得到的展开，都是同一个展开。

计算 Laurent 展开前要先确定圆环的边界：以展开中心 $a$ 为圆心、以 $f$ 各奇点到 $a$ 的距离为半径作圆，这些圆把复平面分成若干圆环，每个圆环内展开式不同。

!!! example "例 3.1"
    把 $f(z)=\dfrac{1}{z(z-1)}$ 分别在 $0<|z|<1$ 与 $1<|z|<+\infty$ 内展开为 Laurent 级数。

??? note "解答"
    在 $0<|z|<1$ 内，$\dfrac{1}{1-z}=\sum_{n=0}^{\infty}z^n$，故
    
    $$f(z)=-\frac1z\cdot\frac{1}{1-z}=-\frac1z\sum_{n=0}^{\infty}z^n=-\sum_{n=0}^{\infty}z^{n-1}=-\frac1z-1-z-z^2-\cdots.$$
    
    在 $1<|z|<+\infty$ 内，$\left|\dfrac1z\right|<1$，故
    
    $$f(z)=\frac{1}{z^2}\cdot\frac{1}{1-\dfrac1z}=\frac{1}{z^2}\sum_{n=0}^{\infty}\frac{1}{z^n}=\sum_{n=0}^{\infty}\frac{1}{z^{n+2}}=\frac{1}{z^2}+\frac{1}{z^3}+\frac{1}{z^4}+\cdots.$$
    
    同一个函数在不同圆环内有不同的 Laurent 展开，这正是由奇点 $z=0,1$ 的位置决定的。

## 4. 孤立奇点的分类

!!! abstract "定义 4.1（孤立奇点）"
    若 $f$ 在 $z=a$ 的某个去心邻域 $0<|z-a|<\rho$ 内解析，而在 $a$ 点不解析（或无定义），则称 $a$ 为 $f$ 的**孤立奇点**（isolated singularity）。若 $f$ 在 $|z-a|<\rho$ 内除 $a$ 外处处解析，则 $f$ 在 $0<|z-a|<\rho$ 内有 Laurent 展开，其负幂部分称为 $f$ 在 $a$ 处的**主部**（principal part）。

!!! abstract "定理 4.2（孤立奇点的分类）"
    设 $a$ 是 $f$ 的孤立奇点，$f$ 在 $0<|z-a|<\rho$ 内的 Laurent 展开的主部为 $\sum_{n=1}^{\infty}c_{-n}(z-a)^{-n}$，则：
    - 若主部为零（所有 $c_{-n}=0$），称 $a$ 为**可去奇点**（removable singularity），此时 $\lim_{z\to a}f(z)$ 存在且有限，补充定义后 $f$ 在 $a$ 解析；
    - 若主部只有有限项且 $c_{-m}\ne0$（$m\ge1$），称 $a$ 为 $f$ 的 **$m$ 阶极点**（pole of order $m$），此时 $\lim_{z\to a}f(z)=\infty$；一阶极点称为**简单极点**；
    - 若主部有无穷多项，称 $a$ 为**本性奇点**（essential singularity），此时 $f$ 在 $a$ 附近无有限极限也无无穷极限（Picard 定理进一步断言其取遍几乎一切值）。

??? note "证明"
    **要证**：主部为零时 $\lim_{z\to a}f(z)$ 存在且有限、补充定义后 $f$ 在 $a$ 解析；主部是有限项且末项系数 $c_{-m}\ne0$ 时极限为 $\infty$；主部有无穷多项时极限既不是有限数也不是 $\infty$。

    由 Laurent 展开 $f(z)=\sum_{n=0}^{\infty}c_n(z-a)^n+\sum_{n=1}^{\infty}c_{-n}(z-a)^{-n}$。若主部为零，则右端是幂级数，在 $|z-a|<\rho$ 内定义了一个解析函数，其在 $a$ 的值就是 $c_0$，故极限存在且等于 $c_0$。若主部为 $\sum_{n=1}^{m}c_{-n}(z-a)^{-n}$ 且 $c_{-m}\ne0$，则
    
    $$f(z)=\frac{c_{-m}}{(z-a)^m}\left[1+O(z-a)\right],$$
    
    当 $z\to a$ 时模趋于 $\infty$。若主部有无穷多项而极限存在且有限，则 $a$ 是可去奇点、主部应为零，矛盾；若极限为 $\infty$，则 $1/f$ 在 $a$ 的去心邻域内解析且以 $0$ 为极限，由可去奇点的情形，$1/f$ 在 $a$ 有有限阶零点，于是 $a$ 是 $f$ 的极点、主部只有有限项，同样矛盾。故极限既不存在也不为 $\infty$；例如 $\mathrm{e}^{1/z}$ 在 $z\to0$ 时沿正实轴趋于 $+\infty$，沿负实轴趋于 $0$。$\square$

判定极点阶数有一个常用准则：若 $f(z)=\dfrac{P(z)}{Q(z)}$，$P,Q$ 在 $a$ 解析，$P(a)\ne0$，而 $Q$ 在 $a$ 有 $m$ 阶零点，则 $a$ 是 $f$ 的 $m$ 阶极点。若 $P$ 在 $a$ 也有零点，则先约去公因子再判断。

可去奇点还有一个常用的判别法（Riemann 定理）：若 $f$ 在 $0<|z-a|<\rho$ 内解析且在 $a$ 的某去心邻域内有界，则 $a$ 必是可去奇点。这一判别法说明可去奇点的“奇”只是定义上的缺口，补充定义后函数在 $a$ 解析。

!!! example "例 4.1"
    判断下列函数在 $z=0$ 处的奇点类型：$\dfrac{\sin z}{z^3}$，$z^2\mathrm{e}^{1/z}$，$\dfrac{\mathrm{e}^z-1}{z}$。

??? note "解答"
    $\dfrac{\sin z}{z^3}=\dfrac1{z^3}\left(z-\dfrac{z^3}{6}+\cdots\right)=\dfrac1{z^2}-\dfrac16+\cdots$，主部为 $1/z^2$，故 $z=0$ 是**二阶极点**。
    
    $z^2\mathrm{e}^{1/z}=z^2\left(1+\dfrac1z+\dfrac{1}{2z^2}+\dfrac{1}{6z^3}+\cdots\right)=z^2+z+\dfrac12+\dfrac{1}{6z}+\cdots$，主部有无穷多项，故 $z=0$ 是**本性奇点**。
    
    $\dfrac{\mathrm{e}^z-1}{z}=\dfrac{(1+z+z^2/2+\cdots)-1}{z}=1+\dfrac z2+\cdots$，主部为零，故 $z=0$ 是**可去奇点**（补充定义 $f(0)=1$ 后解析）。

奇点与零点有对偶关系：若 $f$ 在 $a$ 解析且 $f(a)=0$，则称 $a$ 为 $f$ 的**零点**（zero）。若 $f(z)=(z-a)^m\varphi(z)$，其中 $\varphi$ 在 $a$ 解析且 $\varphi(a)\ne0$，则称 $a$ 为 $f$ 的 **$m$ 阶零点**。此时 $1/f$ 在 $a$ 有 $m$ 阶极点；反之，$f$ 的 $m$ 阶极点对应 $1/f$ 的 $m$ 阶零点。这一对偶在留数计算中十分常用。

对无穷远点，令 $w=1/z$，研究 $g(w)=f(1/w)$ 在 $w=0$ 的奇点类型即可：若 $g$ 在 $w=0$ 可去、有 $m$ 阶极点或本性奇点，则称 $f$ 在 $z=\infty$ 有相应类型的奇点。例如 $z^2$ 在 $\infty$ 有二阶极点，$\mathrm{e}^z$ 在 $\infty$ 有本性奇点。

## 5. 解析延拓初步

!!! abstract "定义 5.1（解析延拓）"
    设 $f$ 在区域 $D$ 内解析，$G$ 是包含 $D$ 的区域。若存在 $G$ 内解析的函数 $F$，使 $F(z)=f(z)$ 对一切 $z\in D$ 成立，则称 $F$ 是 $f$ 从 $D$ 到 $G$ 的**解析延拓**（analytic continuation）。

!!! abstract "定理 5.1（唯一性定理）"
    设 $f,g$ 在区域 $D$ 内解析。若存在 $D$ 内一个具有聚点的点集 $E\subseteq D$（例如 $D$ 内的一条小弧、一个收敛点列），使 $f(z)=g(z)$ 对一切 $z\in E$ 成立，则 $f\equiv g$ 于 $D$。特别地，解析延拓若存在，必唯一。

??? note "证明"
    **要证**：若 $h=f-g$ 在 $D$ 内解析，且在 $D$ 内具有聚点的集合 $E$ 上恒为零，则 $h$ 在 $D$ 内恒为零。

    令 $h=f-g$，则 $h$ 在 $D$ 内解析且在 $E$ 上为零。设 $a\in D$ 是 $E$ 的聚点。若 $h$ 在 $a$ 的某邻域内不恒为零，把 $h$ 在 $a$ 处展开为 Taylor 级数，设 $c_m$ 是第一个非零系数（$m\ge0$），则 $h(z)=(z-a)^m\varphi(z)$，其中 $\varphi$ 在 $a$ 连续且 $\varphi(a)=c_m\ne0$。于是在 $a$ 的某去心邻域内 $h(z)\ne0$，与 $a$ 是 $h$ 的零点聚点矛盾。故 $h$ 在 $a$ 的某邻域内恒为零。
    
    用连通性把“$h$ 恒为零”的集合同时证明为既开又闭：由上面的论证它是开集，由连续性它是闭集，且非空，故等于整个区域 $D$。于是 $f\equiv g$。$\square$

解析延拓可以沿曲线逐段进行：从一个幂级数的收敛圆盘出发，在圆内取新中心再展开，把收敛圆盘“滚动”到更大范围。沿不同路径延拓可能得到不同的单值分支，这正是多值函数（如 $\operatorname{Ln}z$、$z^\alpha$）的来源：绕原点一周延拓 $\operatorname{Ln}z$，函数值增加 $2\pi\mathrm{i}$。若一条闭路径上的解析延拓回到起点时函数值不变，则称该延拓是单值的。

解析延拓与幂级数的收敛边界有密切联系：若幂级数在收敛圆周上处处可以解析延拓，则收敛半径本可以更大，矛盾。因此幂级数在收敛圆周上至少有一个奇点。这个奇点可能是极点、本性奇点，也可能是延拓路径上的分支点。

!!! example "例 5.1"
    说明 $\sum_{n=0}^{\infty}z^n$ 的解析延拓，并求该延拓在 $z=2\mathrm{i}$ 处的值。

??? note "解答"
    级数在 $|z|<1$ 内收敛于 $\dfrac{1}{1-z}$。函数 $F(z)=\dfrac{1}{1-z}$ 在 $\mathbb{C}\setminus\{1\}$ 内解析，且在 $|z|<1$ 上与级数相同，故它是该级数从单位圆盘到 $\mathbb{C}\setminus\{1\}$ 的解析延拓；由唯一性定理，这样的延拓唯一。
    
    在 $z=2\mathrm{i}$ 处，$F(2\mathrm{i})=\dfrac{1}{1-2\mathrm{i}}=\dfrac{1+2\mathrm{i}}{5}=\dfrac15+\dfrac25\mathrm{i}$。注意原幂级数在 $z=2\mathrm{i}$（$|z|=2>1$）处发散，但解析延拓仍赋予它一个确定值。

解析延拓不仅用于把函数定义域扩大，也是定义许多特殊函数的出发点：例如 Gamma 函数 $\Gamma(z)$ 先由积分 $\int_0^{\infty}t^{z-1}\mathrm{e}^{-t}\,\mathrm{d}t$ 在 $\operatorname{Re}z>0$ 定义，再利用函数方程 $\Gamma(z+1)=z\Gamma(z)$ 逐次延拓到整个复平面（除 $z=0,-1,-2,\dots$ 的极点外）。

同理，Riemann ζ 函数 $\zeta(s)=\sum_{n=1}^{\infty}n^{-s}$ 最初只在 $\operatorname{Re}s>1$ 收敛，通过解析延拓可以定义到除 $s=1$ 以外的整个复平面，这是数论中研究素数分布的核心工具。

## 习题

1. 求 $\dfrac{1}{1-z}$ 在 $z=0$ 处的 Taylor 展开及收敛半径，并求 $\dfrac{1}{(1-z)^2}$ 的展开。
2. 把 $\dfrac{1}{(z-1)(z-2)}$ 在 $1<|z|<2$ 内展开为 Laurent 级数。
3. 判断 $z=0$ 是下列函数的何种奇点：$\dfrac{1-\cos z}{z^2}$，$\dfrac{1}{z^2}\sin\dfrac1z$，$z^3\mathrm{e}^{1/z^2}$。
4. 设 $f$ 在 $|z|<1$ 内解析且 $f\left(\dfrac1n\right)=0$（$n=2,3,\dots$），证明 $f\equiv0$。

??? note "习题答案"
    **1.** $\dfrac{1}{1-z}=\sum_{n=0}^{\infty}z^n$（$|z|<1$）。两边求导得 $\dfrac{1}{(1-z)^2}=\sum_{n=1}^{\infty}nz^{n-1}=\sum_{n=0}^{\infty}(n+1)z^n$。
    
    **2.** $\dfrac{1}{(z-1)(z-2)}=\dfrac{1}{z-2}-\dfrac{1}{z-1}=-\dfrac{1}{2}\cdot\dfrac{1}{1-z/2}-\dfrac1z\cdot\dfrac{1}{1-1/z}$。当 $1<|z|<2$ 时，前者按 $z/2$ 展开，后者按 $1/z$ 展开，得 $-\sum_{n=0}^{\infty}\dfrac{z^n}{2^{n+1}}-\sum_{n=0}^{\infty}\dfrac{1}{z^{n+1}}$。
    
    **3.** $\dfrac{1-\cos z}{z^2}=\dfrac{1-(1-z^2/2+z^4/24-\cdots)}{z^2}=\dfrac12-\dfrac{z^2}{24}+\cdots$，可去奇点；$\dfrac1{z^2}\sin\dfrac1z=\dfrac1{z^3}-\dfrac1{6z^5}+\cdots$，本性奇点（主部无穷多项）；$z^3\mathrm{e}^{1/z^2}=z^3+z+\dfrac1{2z}+\cdots$，本性奇点。
    
    **4.** $E=\{1/n:n=2,3,\dots\}$ 以 $0$ 为聚点，$0$ 属于定义域 $|z|<1$。$f$ 在 $E$ 上为零，由定理 5.1 得 $f\equiv0$。

## 相关页面

- 先修：[解析函数](analytic.md)、[复积分与 Cauchy 定理](integration.md)
- 后续：[留数及其应用](residue.md)、[保形变换](conformal.md)、[拉普拉斯变换](laplace-transform.md)
- 应用：[特殊函数](special-functions.md)

## 教材出处

教材：*数学物理方法*（严镇军，中国科学技术大学出版社），第 4 章“解析函数的级数表示”，PDF p.121–160。