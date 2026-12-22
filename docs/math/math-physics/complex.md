# 复数与平面点集

复变函数以复数为自变量，而复数既是代数对象又是平面上的点与向量，这种“数”与“形”的双重身份贯穿复变函数课程。本页从复数运算与共轭出发，给出模的不等式、复平面上的乘方与开方、复数序列的极限与无穷远点，最后建立区域与曲线这套描述解析函数定义域的点集语言。

!!! tip "前置与后续"
    前置：[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)中的集合运算与归纳法。后续：[解析函数](analytic.md)把本页的复数运算与区域概念用于定义解析性；[复积分与 Cauchy 定理](integration.md)使用本页的曲线、区域与单连通概念；另一链的[积分变换方法与 Green 函数](integral-transform.md)在 Fourier 与 Laplace 变换中使用本页的复指数与辐角。本区目录是[数学物理方法](index.md)。

## 1. 复数与代数运算

本页先从代数运算与共轭、模出发，建立后面讨论极限与几何表示所需的记号。

!!! abstract "定义 1.1（复数集）"
    引进**虚单位**（imaginary unit）$\mathrm{i}$，规定 $\mathrm{i}^2=-1$。由有序实数对 $(x,y)$ 确定的数

    $$z=x+\mathrm{i}y$$

    称为**复数**（complex number），$x$ 与 $y$ 分别称为 $z$ 的**实部**（real part）与**虚部**（imaginary part），记作 $x=\operatorname{Re}z$，$y=\operatorname{Im}z$。全体复数的集合记作 $\mathbb{C}$，称为**复数集**。当 $\operatorname{Im}z=0$ 时 $z$ 为实数；当 $\operatorname{Re}z=0$ 且 $\operatorname{Im}z\ne0$ 时 $z$ 称为**纯虚数**（pure imaginary number）。两个复数相等当且仅当实部与虚部分别相等。

!!! abstract "定义 1.2（共轭复数）"
    设 $z=x+\mathrm{i}y$，则 $x-\mathrm{i}y$ 称为 $z$ 的**共轭复数**（conjugate），记作 $\bar z$。有 $\overline{\bar z}=z$，$z+\bar z=2\operatorname{Re}z$，$z-\bar z=2\mathrm{i}\operatorname{Im}z$，且共轭与四则运算可交换：$\overline{z_1\pm z_2}=\bar z_1\pm\bar z_2$，$\overline{z_1z_2}=\bar z_1\bar z_2$（$z_2\ne0$ 时还有 $\overline{z_1/z_2}=\bar z_1/\bar z_2$）。$z$ 为实数当且仅当 $z=\bar z$。

!!! abstract "定义 1.3（模）"
    对 $z=x+\mathrm{i}y$，非负实数 $\sqrt{x^2+y^2}$ 称为 $z$ 的**模**（modulus），记作 $|z|$。由定义得

    $$|z|^2=z\bar z=x^2+y^2,$$

    且 $|z|=0$ 当且仅当 $z=0$。

复数的加法、减法与乘法按分量或多项式法则进行，并用 $\mathrm{i}^2=-1$ 化简；除法通过分母实数化实现：

$$(x_1+\mathrm{i}y_1)\pm(x_2+\mathrm{i}y_2)=(x_1\pm x_2)+\mathrm{i}(y_1\pm y_2),$$

$$(x_1+\mathrm{i}y_1)(x_2+\mathrm{i}y_2)=(x_1x_2-y_1y_2)+\mathrm{i}(x_1y_2+x_2y_1),$$

$$\frac{z_1}{z_2}=\frac{z_1\bar z_2}{z_2\bar z_2}=\frac{z_1\bar z_2}{|z_2|^2}\qquad(z_2\ne0).$$

以上运算满足交换律、结合律与分配律，因此 $\mathbb{C}$ 是一个域：除 $\mathrm{i}^2=-1$ 外，运算规则与实数域一致。

## 2. 模的不等式

模是复数“大小”的度量，但不等式不能随意拆开。下面的三角不等式及其推论是估计复积分与证明收敛性的基本工具。

!!! abstract "定理 2.1（模的不等式）"
    对任意复数 $z_1,z_2$，有

    $$|z_1+z_2|\le|z_1|+|z_2|,$$

    以及

    $$\bigl||z_1|-|z_2|\bigr|\le|z_1\pm z_2|.$$

    第一式称为**三角不等式**（triangle inequality），等号当且仅当 $z_1,z_2$ 之一为零或存在正实数 $\lambda$ 使 $z_1=\lambda z_2$；此外还有

    $$\max\{|\operatorname{Re}z|,|\operatorname{Im}z|\}\le|z|\le|\operatorname{Re}z|+|\operatorname{Im}z|.$$

??? note "证明"
    **要证**：对任意复数 $z_1,z_2$，三角不等式 $|z_1+z_2|\le|z_1|+|z_2|$、反向三角不等式 $\bigl||z_1|-|z_2|\bigr|\le|z_1\pm z_2|$，以及 $\max\{|\operatorname{Re}z|,|\operatorname{Im}z|\}\le|z|\le|\operatorname{Re}z|+|\operatorname{Im}z|$，并给出三角不等式的等号条件。

    **已知**：定义 1.3 的 $|z|^2=z\bar z=x^2+y^2$ 与 $|z|\ge0$；定义 1.2 的 $w+\bar w=2\operatorname{Re}w$ 及共轭与加、乘可交换。

    **第一步（实部与虚部的估计）**：记 $z=x+\mathrm{i}y$。由定义 1.3，$x^2\le x^2+y^2=|z|^2$ 与 $y^2\le|z|^2$，开平方得

    $$|\operatorname{Re}z|\le|z|,\qquad |\operatorname{Im}z|\le|z|,$$

    故 $\max\{|\operatorname{Re}z|,|\operatorname{Im}z|\}\le|z|$；特别地 $\operatorname{Re}w\le|\operatorname{Re}w|\le|w|$。

    **第二步（展开模的平方）**：由定义 1.3 与共轭可加、可乘，

    $$\begin{aligned}
    |z_1+z_2|^2&=(z_1+z_2)(\bar z_1+\bar z_2)\\
    &=|z_1|^2+|z_2|^2+z_1\bar z_2+\bar z_1z_2\\
    &=|z_1|^2+|z_2|^2+2\operatorname{Re}(z_1\bar z_2).
    \end{aligned}$$

    由定义 1.3 直接算得 $|z_1\bar z_2|^2=|z_1|^2|z_2|^2$，故 $|z_1\bar z_2|=|z_1||z_2|$。结合第一步，

    $$|z_1+z_2|^2\le|z_1|^2+|z_2|^2+2|z_1||z_2|=(|z_1|+|z_2|)^2,$$

    两边非负，开平方得 $|z_1+z_2|\le|z_1|+|z_2|$。

    **第三步（反向三角不等式）**：把 $z_1$ 写成 $(z_1+z_2)+(-z_2)$，用三角不等式得

    $$|z_1|\le|z_1+z_2|+|-z_2|=|z_1+z_2|+|z_2|,$$

    移项得 $|z_1|-|z_2|\le|z_1+z_2|$；交换 $z_1,z_2$ 得 $|z_2|-|z_1|\le|z_1+z_2|$，合起来即 $\bigl||z_1|-|z_2|\bigr|\le|z_1+z_2|$。再把 $z_2$ 换成 $-z_2$（$|-z_2|=|z_2|$）得 $\bigl||z_1|-|z_2|\bigr|\le|z_1-z_2|$。

    **第四步（右半估计）**：由定义 1.3，

    $$|z|^2=x^2+y^2\le x^2+y^2+2|x||y|=(|x|+|y|)^2=(|\operatorname{Re}z|+|\operatorname{Im}z|)^2,$$

    开平方得 $|z|\le|\operatorname{Re}z|+|\operatorname{Im}z|$。

    **第五步（等号条件）**：若 $|z_1+z_2|=|z_1|+|z_2|$，则第二步中两处放缩同时取等，故 $\operatorname{Re}(z_1\bar z_2)=|z_1\bar z_2|$，从而

    $$z_1\bar z_2=|z_1||z_2|\ge0.$$

    若 $z_1,z_2$ 中有一个为零，则等号条件已满足；当二者都非零时，$z_1/z_2=z_1\bar z_2/|z_2|^2>0$ 为正实数，即存在正实数 $\lambda$ 使 $z_1=\lambda z_2$；反之，$z_1=0$、$z_2=0$ 或 $z_1=\lambda z_2$（$\lambda>0$）时直接代入即得等号。

    **结论**：定理中各不等式及三角不等式的等号条件全部成立。$\square$

例如 $z_1=1$、$z_2=-1$ 时 $|z_1+z_2|=0<2=|z_1|+|z_2|$，可见等号条件不能省略。

## 3. 几何表示、乘方与开方

把复数看作平面上的点与向量，可以引入辐角、指数形式以及乘法的几何意义，并由此得到乘方与开方的公式。

!!! abstract "定义 3.1（复平面与辐角）"
    在平面直角坐标系中，复数 $z=x+\mathrm{i}y$ 与点 $(x,y)$ 一一对应，这个平面称为**复平面**（complex plane），$x$ 轴与 $y$ 轴分别称为**实轴**与**虚轴**。对 $z\ne0$，从正实轴到向量 $z$ 的角称为 $z$ 的**辐角**（argument），记作 $\operatorname{Arg}z$；它多值，任意两个值相差 $2\pi$ 的整数倍，其中满足 $-\pi<\arg z\le\pi$ 的值称为**主辐角**（principal argument），记作 $\arg z$。若 $r=|z|$、$\theta=\operatorname{Arg}z$，则

    $$z=r(\cos\theta+\mathrm{i}\sin\theta)=r\mathrm{e}^{\mathrm{i}\theta},$$

    后一式用了 **Euler 公式** $\mathrm{e}^{\mathrm{i}\theta}=\cos\theta+\mathrm{i}\sin\theta$，称为 $z$ 的**指数形式**。

由指数形式与两角和公式可得乘法的几何意义：

$$|z_1z_2|=|z_1||z_2|,\qquad \operatorname{Arg}(z_1z_2)\equiv\operatorname{Arg}z_1+\operatorname{Arg}z_2\pmod{2\pi}.$$

即两复数相乘，模相乘、辐角相加，这使乘方与开方变得直观。注意辐角等式须在模 $2\pi$ 意义下理解：主辐角 $\arg(z_1z_2)$ 未必等于 $\arg z_1+\arg z_2$。

!!! abstract "定理 3.1（De Moivre 公式与开方）"
    设 $z=r(\cos\theta+\mathrm{i}\sin\theta)\ne0$，$n$ 为正整数。则

    $$z^n=r^n(\cos n\theta+\mathrm{i}\sin n\theta).$$

    方程 $w^n=z$ 恰有 $n$ 个不同的复根

    $$w_k=\sqrt[n]{r}\left(\cos\frac{\theta+2k\pi}{n}+\mathrm{i}\sin\frac{\theta+2k\pi}{n}\right),\qquad k=0,1,\dots,n-1,$$

    它们均匀分布在以原点为圆心、$\sqrt[n]{r}$ 为半径的圆周上，构成正 $n$ 边形的顶点。

??? note "证明"
    **要证**：$z^n=r^n(\cos n\theta+\mathrm{i}\sin n\theta)$ 对一切正整数 $n$ 成立；当 $z\ne0$ 时方程 $w^n=z$ 恰有 $n$ 个不同复根 $w_k$（$k=0,1,\dots,n-1$）。

    **已知**：定义 3.1 的指数形式与辐角的多值性；本节已证的乘法法则 $|z_1z_2|=|z_1||z_2|$、$\operatorname{Arg}(z_1z_2)\equiv\operatorname{Arg}z_1+\operatorname{Arg}z_2\pmod{2\pi}$；两角和的正弦、余弦公式；归纳法原理见[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)。

    **第一步（乘方公式）**：$n=1$ 时就是定义 3.1。设 $z^{n-1}=r^{n-1}(\cos(n-1)\theta+\mathrm{i}\sin(n-1)\theta)$，由乘法法则（模相乘、辐角相加）与两角和公式，

    $$z^n=z^{n-1}z=r^n\bigl(\cos((n-1)\theta+\theta)+\mathrm{i}\sin((n-1)\theta+\theta)\bigr)=r^n(\cos n\theta+\mathrm{i}\sin n\theta),$$

    由归纳法它对一切正整数 $n$ 成立。

    **第二步（根的形状）**：设 $w=\rho(\cos\varphi+\mathrm{i}\sin\varphi)$ 满足 $w^n=z$。取模得 $\rho^n=r$，故 $\rho=\sqrt[n]{r}$；取辐角得 $n\varphi\equiv\theta\pmod{2\pi}$，即 $\varphi=(\theta+2k\pi)/n$（$k\in\mathbb{Z}$）。于是每个根必为某个 $w_k$ 的形状。

    **第三步（个数与互异性）**：把 $\rho=\sqrt[n]{r}$、$\varphi=(\theta+2k\pi)/n$ 代回，由乘法法则与三角函数的 $2\pi$ 周期性，

    $$w_k^n=\left(\sqrt[n]{r}\right)^n\bigl(\cos(\theta+2k\pi)+\mathrm{i}\sin(\theta+2k\pi)\bigr)=z,$$

    故每个 $w_k$ 都是根。若 $0\le k<l\le n-1$ 时 $w_k=w_l$，则二者辐角相差 $2(l-k)\pi/n$ 是 $2\pi$ 的整数倍，即 $n\mid(l-k)$，与 $0<l-k<n$ 矛盾。$k$ 模 $n$ 取值只产生这 $n$ 个根。

    **结论**：De Moivre 公式成立；$z\ne0$ 时 $w^n=z$ 恰有 $n$ 个根 $w_k$，均匀分布在以原点为圆心、$\sqrt[n]{r}$ 为半径的圆上。$\square$

## 4. 复数序列的极限与无穷远点

复数列的极限可以归结为其实部与虚部两个实数列的极限；为了统一处理无界情形与平面上的直线、圆，再引入无穷远点。

!!! abstract "定义 4.1（复数列的极限）"
    设 $\{z_n\}$ 为复数列。若存在复数 $z_0$，使得对任意 $\varepsilon>0$，存在正整数 $N$，当 $n>N$ 时都有 $|z_n-z_0|<\varepsilon$，则称 $\{z_n\}$ **收敛**（convergent）于 $z_0$，记作 $\lim_{n\to\infty}z_n=z_0$；否则称 $\{z_n\}$ **发散**（divergent）。若存在 $M>0$ 使所有 $|z_n|\le M$，则称 $\{z_n\}$ **有界**。

设 $z_n=x_n+\mathrm{i}y_n$，$z_0=x_0+\mathrm{i}y_0$。由

$$|x_n-x_0|\le|z_n-z_0|,\qquad |y_n-y_0|\le|z_n-z_0|\le|x_n-x_0|+|y_n-y_0|$$

可知 $z_n\to z_0$ 当且仅当 $x_n\to x_0$ 且 $y_n\to y_0$。因此复数列极限的四则运算法则与实数列相同，Cauchy 收敛准则也照搬过来。由定义 4.1 与 $|z_n|\le|z_n-z_0|+|z_0|$（$n>N$）可知收敛复数列必有界；反之不然，例如 $z_n=(-1)^n$ 有界但不收敛。

**无穷远点。** 在复平面上附加一个**无穷远点**（point at infinity）$\infty$，得到**扩充复平面**（extended complex plane）$\mathbb{C}_\infty=\mathbb{C}\cup\{\infty\}$。对 $M>0$，集合 $\{z\in\mathbb{C}:|z|>M\}\cup\{\infty\}$ 称为 $\infty$ 的**邻域**；若 $\lim_{n\to\infty}|z_n|=+\infty$，则称 $z_n$ 趋于 $\infty$，记作 $\lim_{n\to\infty}z_n=\infty$。通过**球极投影**（stereographic projection），$\mathbb{C}_\infty$ 与单位球面（Riemann sphere）一一对应，$\infty$ 对应北极。于是平面上的圆与直线在 $\mathbb{C}_\infty$ 上统一为圆（直线视为经过 $\infty$ 的圆），这一观点在[保形变换](conformal.md)中处理分式线性变换时使用。

## 5. 区域与曲线

复变函数只在“区域”上讨论解析性。区域既是开集又连通，才能在每一点谈极限、在任意两点间沿曲线积分。

!!! abstract "定义 5.1（区域与点集）"
    设 $D\subseteq\mathbb{C}$，$z_0\in\mathbb{C}$。集合 $N(z_0,\delta)=\{z:|z-z_0|<\delta\}$ 称为 $z_0$ 的**邻域**（neighborhood），去掉 $z_0$ 后称为**去心邻域**。若 $z_0$ 的某个邻域含于 $D$，称 $z_0$ 为 $D$ 的**内点**；若 $D$ 的每一点都是内点，称 $D$ 为**开集**（open set）；若 $z_0$ 的每个邻域既含 $D$ 中的点又含不属于 $D$ 的点，称 $z_0$ 为 $D$ 的**边界点**（boundary point），边界点的全体称为 $D$ 的**边界**（boundary），记作 $\partial D$。若 $D$ 中任意两点可用完全含于 $D$ 的折线连接，称 $D$ **连通**（connected）。连通开集称为**区域**（domain）；区域连同其边界称为**闭区域**。

!!! abstract "定义 5.2（曲线）"
    设 $z(t)=x(t)+\mathrm{i}y(t)$（$a\le t\le b$）连续，其像集称为**连续曲线**；若 $t_1\ne t_2$ 时 $z(t_1)\ne z(t_2)$，称为**简单曲线**；若还有 $z(a)=z(b)$，称为**简单闭曲线**（Jordan 曲线）。若 $x(t),y(t)$ 有连续导数且 $z'(t)\ne0$，称为**光滑曲线**；由有限条光滑曲线首尾相接而成的曲线称为**逐段光滑曲线**。

!!! abstract "定义 5.3（单连通区域）"
    若区域 $D$ 内任一条简单闭曲线的内部都含于 $D$，称 $D$ 为**单连通区域**（simply connected domain），否则称为**多连通区域**。

**Jordan 曲线定理**（Jordan curve theorem）指出：任一简单闭曲线把复平面分成两个互不相交的区域——内部与外部，曲线本身是二者的公共边界；其证明超出本课程范围，直接使用。

约定简单闭曲线的**正方向**为逆时针方向：沿曲线前进时内部始终在左侧；复积分与留数定理中的“沿边界正向积分”都按此约定。

## 例题

!!! example "例 6.1（De Moivre 公式：乘方与开方）"
    计算 $(1+\mathrm{i})^8$，并求方程 $w^3=1$ 的全部根。

??? note "解答"
    因为 $1+\mathrm{i}=\sqrt2\,\mathrm{e}^{\mathrm{i}\pi/4}$，由定理 3.1，

    $$(1+\mathrm{i})^8=(\sqrt2)^8\mathrm{e}^{2\pi\mathrm{i}}=16.$$

    方程 $w^3=1$ 的根为 $w_k=\cos\frac{2k\pi}{3}+\mathrm{i}\sin\frac{2k\pi}{3}$（$k=0,1,2$），即 $w_0=1$，$w_1=-\dfrac12+\dfrac{\sqrt3}{2}\mathrm{i}$，$w_2=-\dfrac12-\dfrac{\sqrt3}{2}\mathrm{i}$，三根构成内接于单位圆的正三角形。

!!! example "例 6.2（区域与单连通性：判断）"
    设 $D=\{z:\operatorname{Im}z>0,\ |z|<2\}$。判断 $D$ 是否为区域，求其边界，并说明它是否单连通。

??? note "解答"
    $D$ 是上半平面与开圆盘的交，两个开集的交仍为开集；且 $D$ 中任意两点可用折线连接，故 $D$ 是区域。边界由实轴线段 $[-2,2]$ 与上半圆弧 $\{|z|=2,\ \operatorname{Im}z\ge0\}$ 组成。$D$ 内任一条简单闭曲线的内部仍含于 $D$，因此 $D$ 是单连通区域。

## 习题

1. 证明平行四边形恒等式：对任意复数 $z_1,z_2$，有 $|z_1+z_2|^2+|z_1-z_2|^2=2(|z_1|^2+|z_2|^2)$。
2. 求所有满足 $z^2=\bar z$ 的复数 $z$。

??? note "习题答案"
    **1.** 由 $|z|^2=z\bar z$ 展开：$|z_1+z_2|^2=|z_1|^2+|z_2|^2+z_1\bar z_2+\bar z_1z_2$，$|z_1-z_2|^2=|z_1|^2+|z_2|^2-z_1\bar z_2-\bar z_1z_2$，两式相加即得。

    **2.** 设 $z=r\mathrm{e}^{\mathrm{i}\theta}$。由 $z^2=\bar z$ 得 $r^2\mathrm{e}^{2\mathrm{i}\theta}=r\mathrm{e}^{-\mathrm{i}\theta}$。若 $r=0$ 则 $z=0$；若 $r\ne0$，则 $r=1$ 且 $3\theta\equiv0\pmod{2\pi}$，故 $z=1,\ \mathrm{e}^{2\pi\mathrm{i}/3},\ \mathrm{e}^{4\pi\mathrm{i}/3}$。

## 相关页面

- 先修：[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)：集合运算与归纳法，本页的证明与极限语言用到。
- 后续：[解析函数](analytic.md)、[复积分与 Cauchy 定理](integration.md)、[解析函数的级数表示](series.md)、[保形变换](conformal.md)：本页的复数运算、模、区域与曲线为这些页面提供基础。
- 延伸：[数学物理方程与定解问题](pde-modeling.md)：复变工具进入方程链的起点。
