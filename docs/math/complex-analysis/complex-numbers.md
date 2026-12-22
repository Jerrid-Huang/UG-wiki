# 复数与复变函数

复数既是代数对象，又是平面上的点与向量；复变函数的研究同时依赖这两重身份。本页从有序实数对出发定义复数，梳理代数运算、几何表示与扩充复平面，再建立复数列、平面点集与曲线的基本语言，最后给出复变函数极限与连续性的定义及紧集上的基本性质。这些内容是后续全纯函数与复积分理论的共同基础。

!!! tip "前置与后续"
    前置：无（需实数域的极限、连续性与平面几何基础）。后续：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)从复导数出发研究全纯函数；[全纯函数的积分表示](cauchy-integral.md)、[Taylor 展开、辐角原理与最大模](taylor.md)与[共形映射与 Riemann 映射定理](conformal.md)会反复使用本页的曲线、域与紧集语言。

## 1. 复数与代数运算

把复数定义成有序实数对，可以避免直接假设 $\sqrt{-1}$ 存在带来的含混；运算规则则保证它与实数系相容。这样得到的集合是一个域，但不再是有序域。

!!! abstract "定义 1.1（复数与复数域）"
    记

    $$\mathbb C=\{(a,b)\mid a,b\in\mathbb R\},$$

    在 $\mathbb C$ 上定义

    $$(a,b)+(c,d)=(a+c,b+d),\qquad (a,b)(c,d)=(ac-bd,\ ad+bc).$$

    在这两种运算下 $\mathbb C$ 构成一个域，称为**复数域**。记 $\mathrm i=(0,1)$，则 $\mathrm i^2=-1$，每个元素可唯一写成 $z=(a,b)=a+b\mathrm i$（$a,b\in\mathbb R$）。$a$ 与 $b$ 分别称为 $z$ 的**实部**与**虚部**，记作 $a=\operatorname{Re}z$、$b=\operatorname{Im}z$；$\{(a,0)\}$ 与实数域同构，故把 $(a,0)$ 写成 $a$。非零复数 $z=a+b\mathrm i$ 的除法为

    $$\frac{a+b\mathrm i}{c+d\mathrm i}=\frac{(a+b\mathrm i)(c-d\mathrm i)}{c^2+d^2}\qquad(c+d\mathrm i\ne0).$$

复数域不能成为有序域：若规定满足序公理的序，由 $\mathrm i\ne0$ 必有 $\mathrm i>0$ 或 $\mathrm i<0$，二者都推出 $\mathrm i^2>0$ 即 $-1>0$ 的矛盾。因此复数之间只使用“相等”关系，不使用大小关系。

!!! abstract "定义 1.2（共轭与模）"
    设 $z=a+b\mathrm i$。称 $a-b\mathrm i$ 为 $z$ 的**共轭**，记作 $\bar z$；称 $\sqrt{a^2+b^2}$ 为 $z$ 的**模**，记作 $|z|$。它们满足

    $$z+\bar z=2\operatorname{Re}z,\qquad z-\bar z=2\mathrm i\operatorname{Im}z,\qquad z\bar z=|z|^2,$$

    且共轭与四则运算可交换：

    $$\overline{z_1\pm z_2}=\bar z_1\pm\bar z_2,\quad \overline{z_1z_2}=\bar z_1\bar z_2,\quad \overline{\left(\frac{z_1}{z_2}\right)}=\frac{\bar z_1}{\bar z_2}\quad(z_2\ne0),$$

    此外 $|z_1z_2|=|z_1||z_2|$、$|z_1/z_2|=|z_1|/|z_2|$（$z_2\ne0$）。

!!! abstract "定理 1.1（模的不等式）"
    对任意 $z,z_1,z_2\in\mathbb C$，有

    $$|\operatorname{Re}z|\le|z|,\qquad |\operatorname{Im}z|\le|z|,$$

    $$|z_1+z_2|\le|z_1|+|z_2|,\qquad \bigl||z_1|-|z_2|\bigr|\le|z_1-z_2|.$$

    第二行左式称为**三角不等式**，等号成立当且仅当 $z_1,z_2$ 中至少一个为零，或存在 $t>0$ 使 $z_1=tz_2$；右式称为**反向三角不等式**。

??? note "证明"
    **要证**：上述四个不等式成立，并给出三角不等式的等号条件。

    **已知**：定义 1.2 中的 $|z|^2=z\bar z$、$w+\bar w=2\operatorname{Re}w$ 以及共轭与四则运算可交换。

    **第一步**（实部与虚部）：写 $z=x+\mathrm iy$。由 $|z|^2=x^2+y^2\ge x^2$ 与 $|z|^2\ge y^2$，开平方得 $|\operatorname{Re}z|\le|z|$、$|\operatorname{Im}z|\le|z|$；特别地，对任意 $w$ 有 $\operatorname{Re}w\le|w|$。

    **第二步**（三角不等式）：展开

    $$|z_1+z_2|^2=(z_1+z_2)(\bar z_1+\bar z_2)=|z_1|^2+|z_2|^2+2\operatorname{Re}(z_1\bar z_2).$$

    由第一步及 $|z_1\bar z_2|=|z_1||z_2|$ 得 $\operatorname{Re}(z_1\bar z_2)\le|z_1||z_2|$，故 $|z_1+z_2|^2\le(|z_1|+|z_2|)^2$，开平方即得三角不等式。等号当且仅当 $z_1\bar z_2=|z_1||z_2|\ge0$，即二者之一为零或二者同向（存在 $t>0$ 使 $z_1=tz_2$）。

    **第三步**（反向不等式）：由三角不等式，$|z_1|\le|z_1-z_2|+|z_2|$ 且 $|z_2|\le|z_1-z_2|+|z_1|$，移项得 $\bigl||z_1|-|z_2|\bigr|\le|z_1-z_2|$。

    **结论**：四个不等式均成立，三角不等式的等号条件如上。$\square$

## 2. 几何表示、乘方与开方

复数乘法在三角形式下化为模相乘、辐角相加，旋转、伸缩、乘方与开方由此得到直观解释。

!!! abstract "定义 2.1（复平面与辐角）"
    把 $z=x+\mathrm iy$ 对应到平面点 $(x,y)$（或从原点指向该点的向量），所得平面称为**复平面**，$x$ 轴与 $y$ 轴分别称为**实轴**与**虚轴**；$|z_2-z_1|$ 就是两点间的距离。

    对 $z\ne0$，从正实轴到向量 $z$ 的有向角称为 $z$ 的**辐角**，记作 $\operatorname{Arg}z$。它是多值的：

    $$\operatorname{Arg}z=\arg z+2k\pi,\qquad k\in\mathbb Z,$$

    其中满足 $-\pi<\arg z\le\pi$ 的值称为**主辐角**，记作 $\arg z$。若 $r=|z|$、$\theta=\operatorname{Arg}z$，则

    $$z=r(\cos\theta+\mathrm i\sin\theta)=r\mathrm e^{\mathrm i\theta},$$

    后式用 Euler 公式 $\mathrm e^{\mathrm i\theta}=\cos\theta+\mathrm i\sin\theta$，称为 $z$ 的**指数形式**。规定 $0$ 的辐角无意义。

设 $z_1,z_2\ne0$，写 $z_j=r_j(\cos\theta_j+\mathrm i\sin\theta_j)$（$j=1,2$）。由三角形式可得

$$z_1z_2=r_1r_2\bigl(\cos(\theta_1+\theta_2)+\mathrm i\sin(\theta_1+\theta_2)\bigr),$$

因此 $|z_1z_2|=|z_1||z_2|$、$\operatorname{Arg}(z_1z_2)=\operatorname{Arg}z_1+\operatorname{Arg}z_2$（理解为集合相等）。几何上，乘 $w$ 相当于旋转 $\arg w$、再伸缩 $|w|$ 倍；除以 $z_2$ 则旋转 $-\arg z_2$ 并伸缩 $1/|z_2|$ 倍。

!!! abstract "定理 2.1（De Moivre 公式与开方）"
    设 $z=r(\cos\theta+\mathrm i\sin\theta)$，$n$ 为正整数，则

    $$z^n=r^n(\cos n\theta+\mathrm i\sin n\theta).$$

    当 $z\ne0$ 时，方程 $w^n=z$ 恰有 $n$ 个不同的根

    $$w_k=\sqrt[n]{r}\left(\cos\frac{\theta+2k\pi}{n}+\mathrm i\sin\frac{\theta+2k\pi}{n}\right),\qquad k=0,1,\dots,n-1,$$

    它们是以原点为中心、$\sqrt[n]{r}$ 为半径的圆的内接正 $n$ 边形顶点。特别地，$1$ 的全部 $n$ 次根 $1,\omega,\omega^2,\dots,\omega^{n-1}$（$\omega=\mathrm e^{2\pi\mathrm i/n}$）称为 **$n$ 次单位根**；若 $w_0$ 是 $w$ 的一个 $n$ 次根，则全部根为 $w_0\omega^k$（$k=0,\dots,n-1$）。

??? note "证明"
    **要证**：乘方公式成立；当 $z\ne0$ 时 $w^n=z$ 恰有上述 $n$ 个根，它们等角分布在半径为 $\sqrt[n]{r}$ 的圆上。

    **已知**：定义 2.1 的三角形式与辐角多值性；乘法法则 $|z_1z_2|=|z_1||z_2|$、$\operatorname{Arg}(z_1z_2)=\operatorname{Arg}z_1+\operatorname{Arg}z_2$；两角和的正弦、余弦公式。

    **第一步**（乘方）：对 $n$ 归纳。$n=1$ 时显然；若 $z^{n-1}=r^{n-1}(\cos(n-1)\theta+\mathrm i\sin(n-1)\theta)$，再乘 $z$ 并用两角和公式，即得 $z^n=r^n(\cos n\theta+\mathrm i\sin n\theta)$。

    **第二步**（根的模与辐角）：设 $w=\rho(\cos\varphi+\mathrm i\sin\varphi)$ 满足 $w^n=z\ne0$。比较模得 $\rho^n=r$，故 $\rho=\sqrt[n]{r}$；比较辐角得 $n\varphi=\theta+2k\pi$，即 $\varphi=(\theta+2k\pi)/n$，$k\in\mathbb Z$。

    **第三步**（计数）：$k$ 与 $k+n$ 给出相差 $2\pi$ 的辐角，对应同一个 $w$，故只需取 $k=0,1,\dots,n-1$。若其中两个相同，则二者辐角之差 $2(k-l)\pi/n$ 是 $2\pi$ 的整数倍，推出 $n\mid(k-l)$，与 $0<|k-l|<n$ 矛盾；逐个代入验证都是根，故恰有 $n$ 个。

    **结论**：乘方公式与根公式成立，$n$ 个根等角分布，构成内接正 $n$ 边形的顶点。$\square$

## 3. 扩充复平面与球面表示

研究无界点集与函数在无穷远处的性态时，把 $\infty$ 当作一个点补进复平面会方便得多。球极投影又使 $\infty$ 与有限点处于平等地位，从而把扩充复平面看成一个紧致的球面。

在 $\mathbb C$ 上添加一个**无穷远点** $\infty$，得到**扩充复平面** $\mathbb C_\infty=\mathbb C\cup\{\infty\}$（$\mathbb C$ 称为开平面）。对 $z\in\mathbb C$，规定 $z\pm\infty=\infty$，$z\cdot\infty=\infty$（$z\ne0$），$z/\infty=0$，$z/0=\infty$（$z\ne0$），而 $0\cdot\infty$、$\infty-\infty$ 与 $\infty/\infty$ 不定义。对 $R>0$，$\infty$ 的邻域规定为

$$B(\infty,R)=\{z\in\mathbb C:|z|>R\}\cup\{\infty\};$$

于是复数列 $\{z_n\}$ 满足 $\lim_{n\to\infty}z_n=\infty$ 当且仅当对任意 $R>0$，$n$ 充分大时 $|z_n|>R$。

!!! abstract "定义 3.1（Riemann 球面与球极投影）"
    设 $\Sigma=\{(x_1,x_2,x_3)\in\mathbb R^3:x_1^2+x_2^2+x_3^2=1\}$ 为单位球面，北极 $N=(0,0,1)$。把复平面等同于赤道平面 $\{(x_1,x_2,0)\}$。对 $z=x+\mathrm iy$，联结 $N$ 与 $z$ 的直线交 $\Sigma$ 于另一点 $P$，称为 $z$ 的**球面像**；这一映射称为**球极投影**（stereographic projection）。其坐标为

    $$x_1=\frac{2x}{x^2+y^2+1},\quad x_2=\frac{2y}{x^2+y^2+1},\quad x_3=\frac{x^2+y^2-1}{x^2+y^2+1}.$$

    反过来，从球面上的点 $(x_1,x_2,x_3)\ne N$ 可得平面上的点

    $$z=\frac{x_1+\mathrm i x_2}{1-x_3}.$$

    球极投影把 $\mathbb C$ 一一映到 $\Sigma\setminus\{N\}$，并把 $\infty$ 对应 $N$，从而给出 $\mathbb C_\infty$ 到 $\Sigma$ 的双射；$\Sigma$ 称为 **Riemann 球面**。$|z|<1$ 的像在南半球，$|z|>1$ 的像在北半球，$|z|=1$ 的像落在赤道圆上。

球面像之间的弦长给出 $\mathbb C_\infty$ 上的球面距离：对 $z,w\in\mathbb C_\infty$，

$$d(z,w)=\frac{2|z-w|}{\sqrt{(1+|z|^2)(1+|w|^2)}}$$

（当 $w=\infty$ 时约定 $d(z,\infty)=2/\sqrt{1+|z|^2}$）。它满足三角不等式，且 $z_n\to z$ 于 $\mathbb C_\infty$ 当且仅当 $d(z_n,z)\to0$；因 $\Sigma$ 紧致，$\mathbb C_\infty$ 是紧致度量空间。球极投影还把平面上的圆周与直线统一为球面上的圆周：直线对应过 $N$ 的圆周，圆周对应不过 $N$ 的圆周。

## 4. 复数列极限与平面点集

要谈复变函数的极限与连续性，先要有收敛的语言和描述定义域的拓扑语言。复数列问题可以化归为两个实数列的问题；开集、闭集与紧集则把“局部可控”和“有限覆盖”精确化。

!!! abstract "定义 4.1（复数列的极限与 Cauchy 列）"
    设 $\{z_n\}$ 是复数列。若对任意 $\varepsilon>0$，存在 $N\in\mathbb N$，使 $n>N$ 时 $|z_n-z_0|<\varepsilon$，则称 $\{z_n\}$ **收敛**于 $z_0$，记作 $\lim_{n\to\infty}z_n=z_0$。若对任意 $\varepsilon>0$，存在 $N$，使 $m,n>N$ 时 $|z_n-z_m|<\varepsilon$，则称 $\{z_n\}$ 为 **Cauchy 列**。

写 $z_n=x_n+\mathrm iy_n$、$z_0=x_0+\mathrm iy_0$。由 $|x_n-x_0|\le|z_n-z_0|\le|x_n-x_0|+|y_n-y_0|$ 及 $|y_n-y_0|\le|z_n-z_0|$ 可得：$z_n\to z_0$ 当且仅当 $x_n\to x_0$、$y_n\to y_0$；$\{z_n\}$ 是 Cauchy 列也当且仅当两个分量数列都是实 Cauchy 列。极限的四则运算法则与实数列相同。

!!! abstract "定理 4.1（Cauchy 收敛准则）"
    $\{z_n\}$ 收敛于某个 $z_0\in\mathbb C$ 当且仅当 $\{z_n\}$ 是 Cauchy 列；因此 $\mathbb C$ 是完备的。

??? note "证明"
    **要证**：复数列收敛到复数的充要条件为它是 Cauchy 列，从而 $\mathbb C$ 完备。

    **已知**：定义 4.1；分量估计 $|x_n-x_m|\le|z_n-z_m|$、$|y_n-y_m|\le|z_n-z_m|$ 与 $|z_n-z_m|\le|x_n-x_m|+|y_n-y_m|$；实数系的 Cauchy 收敛准则。

    **第一步**（分量化）：由上述估计，$z_n\to z_0$ 当且仅当 $x_n\to x_0$ 且 $y_n\to y_0$；同样，$\{z_n\}$ 是 Cauchy 列当且仅当 $\{x_n\}$、$\{y_n\}$ 都是 Cauchy 列。

    **第二步**（应用实数准则）：若 $\{z_n\}$ 收敛，则 $\{x_n\}$、$\{y_n\}$ 收敛，因而是 Cauchy 列，故 $\{z_n\}$ 是 Cauchy 列。反之，若 $\{z_n\}$ 是 Cauchy 列，则 $\{x_n\}$、$\{y_n\}$ 都是实 Cauchy 列，由实数 Cauchy 收敛准则分别收敛于 $x_0,y_0$；再由第一步，$z_n\to x_0+\mathrm iy_0$。

    **结论**：复数列收敛当且仅当它是 Cauchy 列，从而每个 Cauchy 列在 $\mathbb C$ 中收敛，即 $\mathbb C$ 完备。$\square$

!!! abstract "定义 4.2（点集的内部、边界与闭包）"
    对 $a\in\mathbb C$ 与 $r>0$，$B(a,r)=\{z:|z-a|<r\}$ 称为 $a$ 的 $r$-**邻域**。设 $E\subseteq\mathbb C$，记 $E^c=\mathbb C\setminus E$。若存在 $r>0$ 使 $B(a,r)\subseteq E$，称 $a$ 为 $E$ 的**内点**；若存在 $r>0$ 使 $B(a,r)\cap E=\varnothing$，称 $a$ 为**外点**；若对任意 $r>0$，$B(a,r)$ 中既有 $E$ 的点又有 $E^c$ 的点，称 $a$ 为**边界点**。内点、外点、边界点的全体分别记为 $E^\circ$、$(E^c)^\circ$、$\partial E$。

    若 $E=E^\circ$，称 $E$ 为**开集**；若 $E^c$ 是开集，称 $E$ 为**闭集**。若对任意 $r>0$，$(B(a,r)\setminus\{a\})\cap E\ne\varnothing$，称 $a$ 为 $E$ 的**聚点**；聚点全体记为 $E'$，$E\cup E'$ 称为 $E$ 的**闭包**，记作 $\bar E$；$E\setminus E'$ 中的点称为**孤立点**。

例如 $B(a,r)$ 是开集，闭圆盘 $\{z:|z-a|\le r\}$ 是闭集；由定义可得 $E$ 闭当且仅当 $E=\bar E$ 当且仅当 $E'\subseteq E$，且 $\mathbb C=E^\circ\cup(E^c)^\circ\cup\partial E$，三部分互不相交。

!!! abstract "定义 4.3（紧集）"
    设 $E\subseteq\mathbb C$，$\mathcal F$ 是开集族。若 $E\subseteq\bigcup_{G\in\mathcal F}G$，称 $\mathcal F$ 为 $E$ 的**开覆盖**；若从 $E$ 的任一开覆盖中总能选出有限个开集 $G_1,\dots,G_m$ 使 $E\subseteq\bigcup_{j=1}^m G_j$，则称 $E$ 为**紧集**。若存在 $R>0$ 使 $E\subseteq B(0,R)$，称 $E$ **有界**。

在 $\mathbb C$ 中，$E$ 紧当且仅当 $E$ 是有界闭集；在 $\mathbb C_\infty$ 中，$E$ 紧当且仅当 $E$ 是闭集。这里直接引用 Heine–Borel 定理。由此，紧集上的点列必有收敛于集内点的子列（Bolzano–Weierstrass 定理）。

## 5. 曲线、连通性与域

全纯函数的定义域通常取为域：开性保证每点有邻域，连通性保证任意两点可用折线相连。曲线是复积分的载体，其长度与光滑性决定线积分能否定义。

!!! abstract "定义 5.1（曲线与 Jordan 曲线）"
    设 $\gamma:[a,b]\to\mathbb C$ 是连续函数，写 $z(t)=\gamma(t)=x(t)+\mathrm iy(t)$（$a\le t\le b$），称 $\gamma$ 为**连续曲线**，参数 $t$ 增加的方向为曲线方向，$\gamma(a)$ 与 $\gamma(b)$ 分别为起点与终点；像集记为 $\Gamma=\gamma([a,b])$。若 $\gamma(a)=\gamma(b)$，称 $\gamma$ 为**闭曲线**；若闭曲线在 $[a,b)$ 上单射（即 $t_1\ne t_2$ 且 $\{t_1,t_2\}\ne\{a,b\}$ 时 $\gamma(t_1)\ne\gamma(t_2)$），称 $\gamma$ 为**简单闭曲线**（Jordan 曲线、围道）；若 $\gamma$ 在 $[a,b]$ 上单射，称 $\gamma$ 为**简单曲线**。

!!! abstract "定义 5.2（可求长曲线与光滑曲线）"
    对 $[a,b]$ 作分割 $a=t_0<t_1<\cdots<t_n=b$，记折线长度为 $\sum_{k=1}^n|\gamma(t_k)-\gamma(t_{k-1})|$。若不论如何分割，这些长度都有界，称 $\gamma$ 为**可求长曲线**，其**长度**为这些长度关于所有分割的上确界。若 $\gamma'(t)=x'(t)+\mathrm iy'(t)$ 存在、连续且 $\gamma'(t)\ne0$，称 $\gamma$ 为**光滑曲线**，此时长度为 $\int_a^b|\gamma'(t)|\,dt$；由有限段光滑曲线首尾相接、分点处左右导数存在而得的曲线称为**逐段光滑曲线**。

以下直接引用 Jordan 曲线定理：若 $\gamma$ 是简单闭曲线，则 $\mathbb C\setminus\Gamma$ 恰有两个连通分支——有界的**内部** $\operatorname{Int}\Gamma$ 与无界的**外部** $\operatorname{Ext}\Gamma$；$\Gamma$ 是二者的共同边界，且二者都是域。复积分中约定沿 $\Gamma$ 的逆时针方向（内部始终在左侧）为正方向；若 $D$ 由简单闭曲线 $\Gamma$ 围成，则 $\partial D=\Gamma$。

!!! abstract "定义 5.3（连通集与域）"
    设 $E\ne\varnothing$。若对 $E$ 的任意分解 $E=E_1\cup E_2$（$E_1,E_2$ 互不相交且非空），总有 $E_1\cap\bar E_2\ne\varnothing$ 或 $\bar E_1\cap E_2\ne\varnothing$，则称 $E$ **连通**；当 $E$ 是开集时，这等价于 $E$ 不能表示为两个互不相交的非空开集之并。非空连通开集称为**域**。若域 $D$ 内任意简单闭曲线的内部都含于 $D$，称 $D$ 为**单连通域**，否则称为**多连通域**；若 $D$ 是由 $n$ 条简单闭曲线围成的域（允许退化），则称其为 **$n$ 连通域**。

!!! abstract "定理 5.1（开集连通性的折线刻画）"
    设 $E$ 是非空开集，则 $E$ 连通当且仅当 $E$ 中任意两点可用完全位于 $E$ 中的折线连接。

??? note "证明"
    **要证**：非空开集 $E$ 连通与“任意两点可用 $E$ 内折线连接”等价。

    **已知**：定义 5.3 的连通定义，以及开集连通等价于不能写成两个互不相交的非空开集之并。

    **第一步**（必要性）：任取 $a\in E$，令 $E_1$ 为能用 $E$ 内折线与 $a$ 相连的点集，$E_2=E\setminus E_1$。对 $z_0\in E_1$，取 $B(z_0,\delta)\subseteq E$；圆盘内每点先用线段连到 $z_0$ 再连到 $a$，故 $B(z_0,\delta)\subseteq E_1$，即 $E_1$ 开。对 $z_0'\in E_2$，同样取 $B(z_0',\delta)\subseteq E$；若其中有 $E_1$ 的点，则该点可连到 $a$ 再沿线段连到 $z_0'$，矛盾，故 $B(z_0',\delta)\subseteq E_2$，即 $E_2$ 也开。由连通性，$E_1,E_2$ 之一为空；因 $a\in E_1$，故 $E_2=\varnothing$。

    **第二步**（充分性）：若 $E$ 不连通，则可写成两个互不相交的非空开集 $E_1,E_2$ 之并。取 $z_1\in E_1$、$z_2\in E_2$，按假设有 $E$ 内折线连接它们，其中某条线段的两端分别落在 $E_1,E_2$ 中；把这两端记为 $p\in E_1$、$q\in E_2$，令 $z(t)=p+t(q-p)$（$0\le t\le1$）。由于该线段含于 $E$，集合 $T_j=\{t\in(0,1):z(t)\in E_j\}$（$j=1,2$）是不相交的开集且 $T_1\cup T_2=(0,1)$；由 $p\in E_1$、$q\in E_2$ 及 $E_1,E_2$ 的开性，$T_1,T_2$ 均非空，与 $(0,1)$ 连通矛盾。

    **结论**：非空开集连通当且仅当其中任意两点可用 $E$ 内折线连接。$\square$

## 6. 复变函数的极限与连续性

复变函数 $f:E\to\mathbb C$ 可分解为实部与虚部两个二元实函数，但在讨论可导性之前，先要像实分析那样建立极限与连续性的语言；紧集上的连续性会带来有界性、最值可达与一致连续等强结论。

设 $E\subseteq\mathbb C$。若对每个 $z\in E$ 按某规则对应一个确定的 $w\in\mathbb C$，称 $f:E\to\mathbb C$ 为单值复变函数，$E$ 为定义域，$f(E)$ 为值域；若对应的值不唯一，称多值函数，如 $z$ 的 $n$ 次根与 $\operatorname{Arg}z$。本页只讨论单值函数。写 $z=x+\mathrm iy$，并记 $f(z)=u(x,y)+\mathrm iv(x,y)$，其中 $u=\operatorname{Re}f$、$v=\operatorname{Im}f$。

!!! abstract "定义 6.1（复变函数的极限）"
    设 $f:E\to\mathbb C$，$z_0$ 是 $E$ 的聚点（允许 $z_0=\infty$，此时 $E$ 无界）。若存在 $a\in\mathbb C$，使得对任意 $\varepsilon>0$ 存在 $\delta>0$，当 $z\in E$ 且 $0<|z-z_0|<\delta$ 时总有 $|f(z)-a|<\varepsilon$，则称 $f$ 当 $z\to z_0$ 时以 $a$ 为极限，记作 $\lim_{z\to z_0}f(z)=a$。若 $z_0$ 或极限为 $\infty$，把 $|z-z_0|<\delta$ 与 $|f(z)-a|<\varepsilon$ 换成相应的邻域条件。

若写 $z_0=x_0+\mathrm iy_0$、$a=\alpha+\mathrm i\beta$，则 $\lim_{z\to z_0}f(z)=a$ 当且仅当 $\lim_{(x,y)\to(x_0,y_0)}u(x,y)=\alpha$ 且 $\lim v(x,y)=\beta$；因此实函数极限的四则运算法则、夹逼与复合运算法则对复变函数同样成立。

!!! abstract "定义 6.2（连续与一致连续）"
    若 $z_0\in E$ 且 $\lim_{z\to z_0}f(z)=f(z_0)$，称 $f$ 在 $z_0$ 连续；若 $f$ 在 $E$ 的每点连续，称 $f$ 在 $E$ 上连续。若对任意 $\varepsilon>0$，存在仅依赖于 $\varepsilon$ 的 $\delta>0$，使得对任意 $z_1,z_2\in E$，只要 $|z_1-z_2|<\delta$ 就有 $|f(z_1)-f(z_2)|<\varepsilon$，则称 $f$ 在 $E$ 上**一致连续**。由分量刻画，$f=u+\mathrm iv$ 在 $z_0$ 连续当且仅当 $u,v$ 作为二元函数在 $(x_0,y_0)$ 连续。

!!! abstract "定理 6.1（紧集上连续函数的性质）"
    设 $E\subseteq\mathbb C$ 是非空紧集，$f:E\to\mathbb C$ 在 $E$ 上连续。则

    (1) $f$ 在 $E$ 上有界；

    (2) $|f|$ 在 $E$ 上取得最大值与最小值，即存在 $a,b\in E$ 使 $|f(z)|\le|f(a)|$、$|f(z)|\ge|f(b)|$ 对所有 $z\in E$ 成立；

    (3) $f$ 在 $E$ 上一致连续。

??? note "证明"
    **要证**：紧集 $E$ 上连续函数 $f$ 有界，$|f|$ 在 $E$ 上取得最大值与最小值，且 $f$ 在 $E$ 上一致连续。

    **已知**：$E$ 是非空紧集；由 Heine–Borel 定理 $E$ 是有界闭集，紧集上的点列必有收敛于 $E$ 中点的子列（Bolzano–Weierstrass 定理）；$f$ 在 $E$ 上连续。

    **第一步**（最大值与有界性）：记 $M=\sup_{z\in E}|f(z)|$，取 $z_n\in E$ 使 $|f(z_n)|\to M$（$M=+\infty$ 时取 $|f(z_n)|\to+\infty$）。由紧性可取子列 $z_{n_k}\to a\in E$，连续性给出 $f(z_{n_k})\to f(a)$，故 $|f(z_{n_k})|\to|f(a)|<\infty$；而 $|f(z_{n_k})|\to M$，于是 $M=|f(a)|$，上确界可达，同时得到 $|f|$ 有界。

    **第二步**（最小值）：令 $m=\inf_{z\in E}|f(z)|$，取 $w_n\in E$ 使 $|f(w_n)|\to m$，同理取子列 $w_{n_k}\to b\in E$，得 $m=|f(b)|$，下确界也可达。

    **第三步**（一致连续）：若不一致连续，则存在 $\varepsilon_0>0$ 及 $E$ 中点列 $z_n,w_n$，使 $|z_n-w_n|<1/n$ 但 $|f(z_n)-f(w_n)|\ge\varepsilon_0$。由紧性取子列 $z_{n_k}\to a\in E$，则 $w_{n_k}\to a$；连续性给出 $f(z_{n_k}),f(w_{n_k})\to f(a)$，于是 $|f(z_{n_k})-f(w_{n_k})|\to0$，与 $\ge\varepsilon_0$ 矛盾。

    **结论**：$f$ 有界，$|f|$ 在 $E$ 上取得最大值与最小值，且 $f$ 在 $E$ 上一致连续。$\square$

## 例题

!!! example "例 7.1"
    计算 $(1+\mathrm i)^8$，并求 $w^3=1$ 的全部根。

??? note "解答"
    因为 $1+\mathrm i=\sqrt2\,\mathrm e^{\mathrm i\pi/4}$，由定理 2.1，

    $$(1+\mathrm i)^8=(\sqrt2)^8\mathrm e^{2\pi\mathrm i}=16.$$

    又 $1$ 的立方根为 $w_k=\mathrm e^{2k\pi\mathrm i/3}$（$k=0,1,2$），即 $1$、$-\frac12+\frac{\sqrt3}{2}\mathrm i$、$-\frac12-\frac{\sqrt3}{2}\mathrm i$，它们是内接于单位圆的正三角形顶点。

!!! example "例 7.2"
    设 $E=\{z\in\mathbb C:1<|z|\le2\}$。求 $E^\circ$、$\partial E$、$\bar E$，并判断 $E$ 是否为开集、闭集、紧集。

??? note "解答"
    $E^\circ=\{z:1<|z|<2\}$，因为圆周 $|z|=2$ 上的点不是内点；$\partial E=\{z:|z|=1\}\cup\{z:|z|=2\}$，$\bar E=\{z:1\le|z|\le2\}$。

    $E$ 不是开集（$|z|=2$ 上的点不是内点），也不是闭集（$|z|=1$ 上的点属于 $\bar E$ 但不属于 $E$），故由 Heine–Borel 定理它不是紧集。注意 $E$ 连通但不是域，因为域还要求是开集。

## 习题

1. 证明平行四边形恒等式 $|z_1+z_2|^2+|z_1-z_2|^2=2(|z_1|^2+|z_2|^2)$，并说明其几何意义。
2. 设 $\omega=\mathrm e^{2\pi\mathrm i/n}$（$n\ge2$），证明 $1+\omega+\cdots+\omega^{n-1}=0$，并求 $\prod_{k=1}^{n-1}(1-\omega^k)$。

??? note "习题答案"
    **1.** 由 $|z|^2=z\bar z$，

    $$|z_1+z_2|^2=|z_1|^2+|z_2|^2+z_1\bar z_2+\bar z_1z_2,$$

    $$|z_1-z_2|^2=|z_1|^2+|z_2|^2-z_1\bar z_2-\bar z_1z_2,$$

    两式相加即得。它是平行四边形两条对角线平方和等于四条边平方和这一几何事实的复数表述。

    **2.** 因为 $\omega\ne1$，等比求和得 $1+\omega+\cdots+\omega^{n-1}=(\omega^n-1)/(\omega-1)=0$。多项式恒等式

    $$\frac{z^n-1}{z-1}=1+z+\cdots+z^{n-1}=\prod_{k=1}^{n-1}(z-\omega^k)$$

    对 $z=1$ 也成立（两端都是多项式），代入得 $\prod_{k=1}^{n-1}(1-\omega^k)=n$。

## 相关页面

- 先修：无（实数极限、连续性与平面几何基础）
- 后续：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[全纯函数的积分表示](cauchy-integral.md)、[Taylor 展开、辐角原理与最大模](taylor.md)、[共形映射与 Riemann 映射定理](conformal.md)
- 对照：[复数与平面点集](../math-physics/complex.md)、[解析函数](../math-physics/analytic.md)、[复积分与 Cauchy 定理](../math-physics/integration.md)
- 返回：[复变函数目录](index.md)
- 上级：[数学](../index.md)
