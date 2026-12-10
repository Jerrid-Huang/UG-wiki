# 复数与平面点集

复变函数研究以复数为自变量的函数。复数既有代数结构，又可看作平面上的点与向量，这种“数”与“形”的双重身份贯穿整个复变函数课程。本页从复数运算与共轭出发，介绍模的不等式、复平面上的乘方与开方、复数序列的极限与无穷远点，最后给出区域与曲线这一套描述解析函数定义域的点集语言。

!!! tip "前置与后续"
    前置：实数系与平面解析几何的基本知识。后续：[解析函数](analytic.md)；本页的几何观点将在[保形变换](conformal.md)中系统使用，点集语言则是[复积分与 Cauchy 定理](integration.md)的基础。

## 1. 复数与代数运算

!!! abstract "定义 1.1（复数集）"
    引进**虚单位**（imaginary unit）$\mathrm{i}$，规定 $\mathrm{i}^2=-1$。由有序实数对 $(x,y)$ 确定的数
    
    $$z=x+\mathrm{i}y$$
    
    称为**复数**（complex number），$x$ 与 $y$ 分别称为 $z$ 的**实部**（real part）与**虚部**（imaginary part），记作 $x=\operatorname{Re}z$，$y=\operatorname{Im}z$。全体复数组成的集合记作 $\mathbb{C}$，称为**复数集**。
    
    当 $\operatorname{Im}z=0$ 时 $z$ 为实数；当 $\operatorname{Re}z=0$ 且 $\operatorname{Im}z\ne0$ 时 $z$ 称为**纯虚数**（pure imaginary number）。两个复数相等当且仅当实部与虚部分别相等。

复数的加法与减法按分量进行：

$$(x_1+\mathrm{i}y_1)\pm(x_2+\mathrm{i}y_2)=(x_1\pm x_2)+\mathrm{i}(y_1\pm y_2).$$

乘法按多项式法则展开，再用 $\mathrm{i}^2=-1$ 化简：

$$(x_1+\mathrm{i}y_1)(x_2+\mathrm{i}y_2)=(x_1x_2-y_1y_2)+\mathrm{i}(x_1y_2+x_2y_1).$$

除法通过分母实数化实现：

$$\frac{z_1}{z_2}=\frac{z_1\bar z_2}{z_2\bar z_2}=\frac{z_1\bar z_2}{|z_2|^2}\qquad(z_2\ne0).$$

以上运算满足交换律、结合律与分配律，因此 $\mathbb{C}$ 是一个域：加乘运算与实数域中的规则完全一致，唯一的新规则是 $\mathrm{i}^2=-1$。

!!! abstract "定义 1.2（共轭复数）"
    设 $z=x+\mathrm{i}y$，则 $x-\mathrm{i}y$ 称为 $z$ 的**共轭复数**（conjugate），记作 $\bar z$。显然 $\overline{\bar z}=z$，$z+\bar z=2\operatorname{Re}z$，$z-\bar z=2\mathrm{i}\operatorname{Im}z$。
    
    共轭运算与四则运算可交换：$\overline{z_1\pm z_2}=\bar z_1\pm\bar z_2$，$\overline{z_1z_2}=\bar z_1\bar z_2$，$\overline{z_1/z_2}=\bar z_1/\bar z_2$（$z_2\ne0$）。

$\bar z$ 与 $z$ 关于实轴对称。由定义可直接看出：$z$ 为实数的充要条件是 $z=\bar z$；$z$ 为纯虚数的充要条件是 $z=-\bar z$ 且 $z\ne0$。共轭把“虚部反号”这一几何操作代数化，是后面求模与讨论实系数多项式根的基础。

!!! abstract "定义 1.3（模）"
    对 $z=x+\mathrm{i}y$，非负实数 $\sqrt{x^2+y^2}$ 称为 $z$ 的**模**（modulus），记作 $|z|$。由定义得
    
    $$|z|^2=z\bar z=x^2+y^2,$$
    
    且 $|z|=0$ 当且仅当 $z=0$。

!!! example "例 1.1"
    设 $z=\dfrac{1+\mathrm{i}}{1-\mathrm{i}}$，求 $\operatorname{Re}z$、$\operatorname{Im}z$ 与 $|z|$。

??? note "解答"
    分子分母同乘 $1+\mathrm{i}$：
    
    $$z=\frac{(1+\mathrm{i})^2}{(1-\mathrm{i})(1+\mathrm{i})}=\frac{1+2\mathrm{i}+\mathrm{i}^2}{2}=\frac{2\mathrm{i}}{2}=\mathrm{i}.$$
    
    故 $\operatorname{Re}z=0$，$\operatorname{Im}z=1$，$|z|=1$。

## 2. 模的不等式

模是复数“大小”的度量，但它不像实数的绝对值那样可以随意拆开。下面两个不等式是估计复积分、证明极限与讨论收敛性的基本工具。

!!! abstract "定理 2.1（模的不等式）"
    对任意复数 $z_1,z_2$，有
    
    $$|z_1+z_2|\le|z_1|+|z_2|,$$
    
    以及
    
    $$\bigl||z_1|-|z_2|\bigr|\le|z_1\pm z_2|.$$
    
    第一式称为**三角不等式**（triangle inequality），等号成立当且仅当 $z_1,z_2$ 中有一个为零，或二者辐角相同。此外还有 $\max\{ |\operatorname{Re}z|,|\operatorname{Im}z| \}\le|z|\le|\operatorname{Re}z|+|\operatorname{Im}z|$。

??? note "证明"
    **要证**：三角不等式 $|z_1+z_2|\le|z_1|+|z_2|$、反向三角不等式 $\bigl||z_1|-|z_2|\bigr|\le|z_1\pm z_2|$，以及 $\max\{|\operatorname{Re}z|,|\operatorname{Im}z|\}\le|z|\le|\operatorname{Re}z|+|\operatorname{Im}z|$；最后还给出三角不等式等号成立的条件（定理陈述的后半）。
    
    **已知**：定义 1.3 的 $|z|^2=z\bar z=x^2+y^2$ 与 $|z|\ge0$；定义 1.2 的 $w+\bar w=2\operatorname{Re}w$，以及共轭与加、减、乘可交换。
    
    **第一步**（第三式的左半）：先拿到“实部与虚部都不超过模”这条估计，因为后面控制交叉项 $2\operatorname{Re}(z_1\bar z_2)$ 全靠它；它的证明比三角不等式本身简单，先做可以避免循环论证。记 $z=x+\mathrm{i}y$，由定义 1.3 得 $x^2\le x^2+y^2=|z|^2$ 与 $y^2\le x^2+y^2=|z|^2$，再由 $|z|\ge0$ 开平方：
    
    $$|\operatorname{Re}z|=|x|\le|z|,\qquad |\operatorname{Im}z|=|y|\le|z|,$$
    
    即有 $\max\{|\operatorname{Re}z|,|\operatorname{Im}z|\}\le|z|$。特别地，对任何复数 $w$ 成立 $\operatorname{Re}w\le|\operatorname{Re}w|\le|w|$。
    
    **第二步**（展开 $|z_1+z_2|^2$）：这一步把“两个复数相加”化归为实数的比较，因为模长只能与实数比大小。由 $|w|^2=w\bar w$ 与定义 1.2 的共轭可加、可乘（$\overline{z_1+z_2}=\bar z_1+\bar z_2$），
    
    $$\begin{aligned}
    |z_1+z_2|^2&=(z_1+z_2)(\bar z_1+\bar z_2)\\
    &=|z_1|^2+|z_2|^2+z_1\bar z_2+\bar z_1z_2\\
    &=|z_1|^2+|z_2|^2+2\operatorname{Re}(z_1\bar z_2),
    \end{aligned}$$
    
    末行在 $w=z_1\bar z_2$ 上用 $w+\bar w=2\operatorname{Re}w$，其中 $\bar z_1z_2=\overline{z_1\bar z_2}$ 来自共轭可乘。
    
    **第三步**（估计交叉项）：这一步是三角不等式的核心，也是原文“即得”掩盖的全部内容。由第一步，$\operatorname{Re}(z_1\bar z_2)\le|\operatorname{Re}(z_1\bar z_2)|\le|z_1\bar z_2|$；而由定义 1.3 直接算得 $|z_1\bar z_2|^2=(z_1\bar z_2)\overline{(z_1\bar z_2)}=|z_1|^2|z_2|^2$，故 $|z_1\bar z_2|=|z_1||z_2|$。代入第二步：
    
    $$|z_1+z_2|^2\le|z_1|^2+|z_2|^2+2|z_1||z_2|=(|z_1|+|z_2|)^2 .$$
    
    两边都是非负实数，而 $t\mapsto t^2$ 在 $[0,+\infty)$ 上严格增，故开平方保序，得 $|z_1+z_2|\le|z_1|+|z_2|$。
    
    **第四步**（反向三角不等式）：这里要证的 $|z_1|-|z_2|$ 可能为负，不能直接开平方，只能靠移项。把 $z_1$ 拆成 $(z_1+z_2)+(-z_2)$，对这两个加数用第三步的不等式：
    
    $$|z_1|\le|z_1+z_2|+|-z_2|=|z_1+z_2|+|z_2|,$$
    
    移项得 $|z_1|-|z_2|\le|z_1+z_2|$；交换 $z_1,z_2$ 的角色又得 $|z_2|-|z_1|\le|z_1+z_2|$。两式合起来即 $\bigl||z_1|-|z_2|\bigr|\le|z_1+z_2|$。再把 $z_2$ 换成 $-z_2$（注意 $|-z_2|=|z_2|$），得 $\bigl||z_1|-|z_2|\bigr|\le|z_1-z_2|$。
    
    **第五步**（第三式的右半）：这一步方向与第一步相反，要说明模不会超过实部与虚部之和。仍由定义 1.3，
    
    $$|z|^2=x^2+y^2\le x^2+y^2+2|x||y|=(|x|+|y|)^2=(|\operatorname{Re}z|+|\operatorname{Im}z|)^2,$$
    
    开平方即得 $|z|\le|\operatorname{Re}z|+|\operatorname{Im}z|$。
    
    **第六步**（等号条件，即定理陈述的后半）：若 $|z_1+z_2|=|z_1|+|z_2|$，则第三步里两处不等号同时取等，于是 $z_1\bar z_2$ 是实数且等于 $|z_1||z_2|\ge0$。若 $z_1,z_2$ 都不为零，则 $z_1/z_2=z_1\bar z_2/|z_2|^2>0$ 是正实数，即 $z_1=\lambda z_2$（$\lambda>0$），按定义 3.1 的说法就是 $\operatorname{Arg}z_1\equiv\operatorname{Arg}z_2\pmod{2\pi}$，二者同向。反之，$z_1=0$ 或 $z_2=0$ 时等号显然；$z_1=\lambda z_2$（$\lambda>0$）时 $|z_1+z_2|=(\lambda+1)|z_2|=|z_1|+|z_2|$ 也成立。
    
    **结论**：三角不等式、反向三角不等式与 $\max\{|\operatorname{Re}z|,|\operatorname{Im}z|\}\le|z|\le|\operatorname{Re}z|+|\operatorname{Im}z|$ 全部成立；其中三角不等式的等号当且仅当 $z_1,z_2$ 之一为零或二者同向。$\square$

!!! example "例 2.1"
    设 $|z-3|\le2$，求 $|z|$ 的最大值与最小值。

??? note "解答"
    点 $z$ 位于以 $3$ 为圆心、$2$ 为半径的闭圆盘内。由定理 2.1 的第二式，
    
    $$\bigl||z|-3\bigr|\le|z-3|\le2,$$
    
    即 $1\le|z|\le5$。$|z|=1$ 在 $z=1$ 处达到，$|z|=5$ 在 $z=5$ 处达到。故最小值为 $1$，最大值为 $5$。

## 3. 几何表示、乘方与开方

!!! abstract "定义 3.1（复平面与辐角）"
    在平面直角坐标系中，复数 $z=x+\mathrm{i}y$ 与点 $(x,y)$ 一一对应，这个平面称为**复平面**（complex plane），$x$ 轴与 $y$ 轴分别称为**实轴**与**虚轴**。$z$ 也可看作从原点指向 $(x,y)$ 的向量。
    
    从正实轴到向量 $z$ 的角称为 $z$ 的**辐角**（argument），记作 $\operatorname{Arg}z$。它是多值的，任意两个值相差 $2\pi$ 的整数倍；满足 $-\pi<\arg z\le\pi$ 的值称为**主辐角**（principal argument），记作 $\arg z$。若 $z\ne0$，$r=|z|$，$\theta=\operatorname{Arg}z$，则
    
    $$z=r(\cos\theta+\mathrm{i}\sin\theta)=r\mathrm{e}^{\mathrm{i}\theta},$$
    
    后一式用了 **Euler 公式** $\mathrm{e}^{\mathrm{i}\theta}=\cos\theta+\mathrm{i}\sin\theta$，称为 $z$ 的**指数形式**。

由指数形式立即得到乘法的几何意义：

$$|z_1z_2|=|z_1||z_2|,\qquad \operatorname{Arg}(z_1z_2)=\operatorname{Arg}z_1+\operatorname{Arg}z_2\pmod{2\pi}.$$

即两复数相乘，模相乘、辐角相加。这一规则使乘方与开方在几何上变得非常直观。

!!! abstract "定理 3.1（De Moivre 公式与开方）"
    设 $z=r(\cos\theta+\mathrm{i}\sin\theta)$，$n$ 为正整数，则
    
    $$z^n=r^n(\cos n\theta+\mathrm{i}\sin n\theta).$$
    
    若 $z\ne0$，方程 $w^n=z$ 恰有 $n$ 个不同的复根
    
    $$w_k=\sqrt[n]{r}\left(\cos\frac{\theta+2k\pi}{n}+\mathrm{i}\sin\frac{\theta+2k\pi}{n}\right),\qquad k=0,1,\dots,n-1.$$
    
    这 $n$ 个根均匀分布在以原点为圆心、$\sqrt[n]{r}$ 为半径的圆周上，构成正 $n$ 边形的顶点。

??? note "证明"
    **要证**：$z^n=r^n(\cos n\theta+\mathrm{i}\sin n\theta)$ 对一切正整数 $n$ 成立；进而当 $z\ne0$ 时，方程 $w^n=z$ 恰有 $n$ 个互不相同的根，它们恰是 $w_k=\sqrt[n]{r}\left(\cos\frac{\theta+2k\pi}{n}+\mathrm{i}\sin\frac{\theta+2k\pi}{n}\right)$（$k=0,1,\dots,n-1$）。
    
    **已知**：定义 3.1 的指数形式与 $r=|z|$、辐角的多值性；本节已证的乘法法则 $|z_1z_2|=|z_1||z_2|$ 与 $\operatorname{Arg}(z_1z_2)\equiv\operatorname{Arg}z_1+\operatorname{Arg}z_2\pmod{2\pi}$；两角和的正弦、余弦公式。归纳法取归纳原理的形式，见[预备知识](../logic/preliminaries.md)的定义 2.1：若性质在 $1$ 处成立，且它在 $n-1$ 处成立能推出在 $n$ 处成立，则它对一切正整数成立。
    
    **第一步**（$n=1$）：$z^1=r(\cos\theta+\mathrm{i}\sin\theta)$ 就是定义 3.1 的指数形式，故 $n=1$ 时等式成立——原文的“显然”只是这一步，它确实无需计算。
    
    **第二步**（归纳步）：设 $z^{n-1}=r^{n-1}\bigl(\cos(n-1)\theta+\mathrm{i}\sin(n-1)\theta\bigr)$，把它与 $z$ 按第 1 节的乘法公式 $(a+\mathrm{i}b)(c+\mathrm{i}d)=(ac-bd)+\mathrm{i}(ad+bc)$ 相乘：
    
    $$\begin{aligned}
    z^n&=z^{n-1}z=r^n(\cos(n-1)\theta+\mathrm{i}\sin(n-1)\theta)(\cos\theta+\mathrm{i}\sin\theta)\\
    &=r^n\bigl(\cos(n-1)\theta\cos\theta-\sin(n-1)\theta\sin\theta\bigr)
      +\mathrm{i}r^n\bigl(\sin(n-1)\theta\cos\theta+\cos(n-1)\theta\sin\theta\bigr)\\
    &=r^n(\cos n\theta+\mathrm{i}\sin n\theta),
    \end{aligned}$$
    
    末行正是两角和公式 $\cos(\alpha+\beta)=\cos\alpha\cos\beta-\sin\alpha\sin\beta$ 与 $\sin(\alpha+\beta)=\sin\alpha\cos\beta+\cos\alpha\sin\beta$，取 $\alpha=(n-1)\theta$、$\beta=\theta$；这与乘法法则一致：模相乘得 $r^{n-1}\cdot r=r^n$，辐角相加得 $(n-1)\theta+\theta=n\theta$。$\theta$ 的多值性不影响结论，因为 $\cos,\sin$ 以 $2\pi$ 为周期，把 $\theta$ 换成 $\theta+2m\pi$ 时两边同时不变。由归纳原理，乘方公式对一切正整数 $n$ 成立。
    
    **第三步**（根的模与辐角被唯一确定）：这一步说明每个根只能是命题列出的形状。因 $w^n=z\ne0$，故 $w\ne0$；写 $w=\rho(\cos\varphi+\mathrm{i}\sin\varphi)$，其中 $\rho=|w|>0$。由已证的乘方公式，$w^n=\rho^n(\cos n\varphi+\mathrm{i}\sin n\varphi)$。若 $w^n=z$，两边模相同：由乘法法则 $|w^n|=\rho^n$，而 $|z|=r$，故 $\rho^n=r$；因 $t\mapsto t^n$ 在 $[0,+\infty)$ 上严格增，$\rho$ 只能是 $\sqrt[n]{r}$。辐角方面，$z$ 与 $w^n$ 的辐角相差 $2\pi$ 的整数倍，即 $n\varphi=\theta+2k\pi$（$k\in\mathbb{Z}$），故 $\varphi=(\theta+2k\pi)/n$（取定 $\theta$ 的一个值即可，换别的值只是把 $k$ 平移）。又 $w\ne0$，故 $w$ 由 $\rho$ 与 $\varphi\bmod2\pi$ 唯一决定（定义 3.1）。
    
    **第四步**（这 $n$ 个值都是根且互不相同）：反过来代入验证。取 $\rho=\sqrt[n]{r}$、$\varphi=(\theta+2k\pi)/n$，则 $w_k^n$ 的模为 $(\sqrt[n]{r})^n=r$，辐角为 $\theta+2k\pi\equiv\theta\pmod{2\pi}$，与 $z$ 的模、辐角都相同，故 $w_k^n=z$——每个 $w_k$ 确实是根。互不相同：若 $w_k=w_l$（$0\le k<l\le n-1$），由第三步的论证可知二者辐角相差 $2\pi$ 的整数倍，即 $2(l-k)\pi/n=2m\pi$，得 $n\mid(l-k)$，但 $0<l-k<n$，矛盾。再取任何整数 $k=qn+r$（$q\in\mathbb{Z}$，$0\le r<n$），此时两个辐角相差 $2q\pi$，故 $w_k=w_r$，不产生新根。于是恰有 $n$ 个根。
    
    **结论**：De Moivre 公式对一切正整数 $n$ 成立；当 $z\ne0$ 时方程 $w^n=z$ 恰有 $n$ 个根 $w_k$（$k=0,1,\dots,n-1$），它们的模都是 $\sqrt[n]{r}$、辐角依次相差 $2\pi/n$，故均匀分布在以原点为圆心、$\sqrt[n]{r}$ 为半径的圆上，构成正 $n$ 边形的顶点。$\square$

## 4. 复数序列的极限与无穷远点

!!! abstract "定义 4.1（复数列的极限）"
    设 $\{z_n\}$ 为复数列。若存在复数 $z_0$，使得对任意 $\varepsilon>0$，存在正整数 $N$，当 $n>N$ 时都有 $|z_n-z_0|<\varepsilon$，则称 $\{z_n\}$ **收敛**（convergent）于 $z_0$，记作 $\lim_{n\to\infty}z_n=z_0$；否则称 $\{z_n\}$ **发散**（divergent）。若存在 $M>0$ 使所有 $|z_n|\le M$，则称数列**有界**。

设 $z_n=x_n+\mathrm{i}y_n$，$z_0=x_0+\mathrm{i}y_0$。由不等式

$$|x_n-x_0|\le|z_n-z_0|,\qquad |y_n-y_0|\le|z_n-z_0|\le|x_n-x_0|+|y_n-y_0|$$

可知 $z_n\to z_0$ 当且仅当 $x_n\to x_0$ 且 $y_n\to y_0$。因此复数列极限的四则运算法则与实数列完全相同；实数列的 Cauchy 收敛准则也照搬过来。

**无穷远点。** 在复平面上附加一个**无穷远点**（point at infinity）$\infty$，得到**扩充复平面**（extended complex plane）$\mathbb{C}_\infty=\mathbb{C}\cup\{\infty\}$。对 $M>0$，集合 $\{z\in\mathbb{C}:|z|>M\}\cup\{\infty\}$ 称为 $\infty$ 的**邻域**。若 $\lim_{n\to\infty}|z_n|=+\infty$，则称 $z_n$ 趋于 $\infty$，记作 $\lim_{n\to\infty}z_n=\infty$。

通过**球极投影**（stereographic projection），扩充复平面与单位球面（Riemann 球面）一一对应：复平面上的点对应球面上除北极以外的点，$\infty$ 对应北极。

引入无穷远点后，“平面上的圆”与“直线”统一为扩充复平面上的圆：直线可视为经过 $\infty$ 的圆。这一观点在[保形变换](conformal.md)中处理分式线性变换时特别方便。

## 5. 区域与曲线

复变函数只在“区域”上讨论解析性。区域必须既是开集（每点都有邻域）又是连通的，这样才能在每一点谈极限、在任意两点之间沿曲线积分。

!!! abstract "定义 5.1（区域与曲线）"
    设 $D\subseteq\mathbb{C}$，$z_0\in\mathbb{C}$。集合 $N(z_0,\delta)=\{z:|z-z_0|<\delta\}$ 称为 $z_0$ 的**邻域**（neighborhood），去掉 $z_0$ 后称为**去心邻域**。若 $z_0$ 的某个邻域含于 $D$，称 $z_0$ 为 $D$ 的**内点**；若 $D$ 的每一点都是内点，称 $D$ 为**开集**（open set）。若 $D$ 中任意两点可用完全含于 $D$ 的折线连接，称 $D$ **连通**（connected）。连通开集称为**区域**（domain）；区域连同其边界称为**闭区域**。若区域 $D$ 内任一条简单闭曲线的内部都含于 $D$，称 $D$ 为**单连通区域**（simply connected domain），否则称为多连通区域。
    
    设 $z(t)=x(t)+\mathrm{i}y(t)$（$a\le t\le b$）是连续函数，其像集称为**连续曲线**；若 $t_1\ne t_2$ 时 $z(t_1)\ne z(t_2)$，称为**简单曲线**；若还有 $z(a)=z(b)$，称为**简单闭曲线**（Jordan 曲线）。若 $x(t),y(t)$ 有连续导数且 $z'(t)\ne0$，称为**光滑曲线**；由有限条光滑曲线首尾相接而成的曲线称为**逐段光滑曲线**。

**Jordan 曲线定理**（Jordan curve theorem）指出：任一简单闭曲线把复平面分成两个互不相交的区域——**内部**与**外部**，曲线本身是二者的公共边界。这个直观上显然的结论证明并不初等，本课程直接使用。

约定简单闭曲线的**正方向**为逆时针方向：沿曲线前进时，内部始终在左侧。复积分与留数定理中的“沿边界正向积分”都按此约定。

## 例题

!!! example "例 6.1"
    计算 $(1+\mathrm{i})^8$，并求方程 $w^3=1$ 的全部根。

??? note "解答"
    因为 $1+\mathrm{i}=\sqrt2\,\mathrm{e}^{\mathrm{i}\pi/4}$，由 De Moivre 公式
    
    $$(1+\mathrm{i})^8=(\sqrt2)^8\mathrm{e}^{2\pi\mathrm{i}}=16.$$
    
    方程 $w^3=1$ 的根为
    
    $$w_k=\cos\frac{2k\pi}{3}+\mathrm{i}\sin\frac{2k\pi}{3},\qquad k=0,1,2,$$
    
    即 $w_0=1$，$w_1=-\dfrac12+\dfrac{\sqrt3}{2}\mathrm{i}$，$w_2=-\dfrac12-\dfrac{\sqrt3}{2}\mathrm{i}$。三根构成内接于单位圆的正三角形。

!!! example "例 6.2"
    设 $D=\{z:\operatorname{Im}z>0,\ |z|<2\}$。判断 $D$ 是否为区域，求其边界，并说明它是否单连通。

??? note "解答"
    $D$ 是上半平面与开圆盘的交，两个开集的交集仍为开集；且 $D$ 中任意两点可用折线连接（先在同一个小半圆盘内调整，再沿上半平面走），故 $D$ 是区域。
    
    边界由实轴线段 $[-2,2]$ 与上半圆弧 $\{|z|=2,\ \operatorname{Im}z\ge0\}$ 组成。$D$ 内任一条简单闭曲线的内部仍在 $D$ 内，因此 $D$ 是单连通区域。

## 习题

1. 证明平行四边形恒等式：对任意复数 $z_1,z_2$，有 $|z_1+z_2|^2+|z_1-z_2|^2=2(|z_1|^2+|z_2|^2)$。
2. 求所有满足 $z^2=\bar z$ 的复数 $z$。
3. 求 $\sqrt[4]{-1}$ 的全部值，并在复平面上画出它们。
4. 判断集合 $D=\{z:|z|<1\}\cup\{z:|z-2|<1\}$ 是否为区域，并说明理由。

??? note "习题答案"
    **1.** 由 $|z|^2=z\bar z$ 展开：$|z_1+z_2|^2=(z_1+z_2)(\bar z_1+\bar z_2)=|z_1|^2+|z_2|^2+z_1\bar z_2+\bar z_1z_2$，$|z_1-z_2|^2=|z_1|^2+|z_2|^2-z_1\bar z_2-\bar z_1z_2$，两式相加即得。
    
    **2.** 设 $z=r\mathrm{e}^{\mathrm{i}\theta}$。由 $z^2=\bar z$ 得 $r^2\mathrm{e}^{2\mathrm{i}\theta}=r\mathrm{e}^{-\mathrm{i}\theta}$。若 $r=0$ 则 $z=0$；若 $r\ne0$，则 $r=1$ 且 $3\theta\equiv0\pmod{2\pi}$，故 $z=1,\ \mathrm{e}^{2\pi\mathrm{i}/3},\ \mathrm{e}^{4\pi\mathrm{i}/3}$。
    
    **3.** $-1=\mathrm{e}^{\mathrm{i}\pi}$，故四个根为 $\mathrm{e}^{\mathrm{i}(\pi+2k\pi)/4}$，$k=0,1,2,3$，即 $\dfrac{\sqrt2}{2}(1+\mathrm{i})$、$\dfrac{\sqrt2}{2}(-1+\mathrm{i})$、$\dfrac{\sqrt2}{2}(-1-\mathrm{i})$、$\dfrac{\sqrt2}{2}(1-\mathrm{i})$，它们是内接于单位圆的正方形的顶点。
    
    **4.** 不是区域。$D$ 是两个互不相交的开圆盘的并集，不连通；区域要求连通开集。

## 相关页面

- 先修：[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)
- 后续：[解析函数](analytic.md)、[复积分与 Cauchy 定理](integration.md)、[解析函数的级数表示](series.md)、[保形变换](conformal.md)
- 后续课程：[数学物理方程与定解问题](pde-modeling.md)

## 教材出处

教材：*数学物理方法*（严镇军，中国科学技术大学出版社），第 1 章“复数和平面点集”，PDF p.13–40。