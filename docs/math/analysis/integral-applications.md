# 定积分的应用

定积分把面积、体积、弧长与功等累积量统一成 Riemann 和的极限；公式能否成立，取决于细分时误差是否消失。本页先给出平面面积、体积与弧长，再整理物理中的微元法，最后用积分估计和式并推出 Wallis 与 Stirling 公式。

!!! tip "前置与后续"
    前置：Riemann 积分的定义与可积判据见 [Riemann 积分与重积分](riemann-integral.md)；定积分的换元、分部与 Newton–Leibniz 公式见 [一元函数积分学](../calculus/single-variable-integral.md)。后续：微元法在重积分中的推广见 [重积分与场论公式](../calculus/multiple-integrals.md)，数值实现见 [数值积分与数值微分](../numerical-analysis/numerical-integration.md)。

## 1. 平面面积

面积由细条求和取极限得到：直角坐标下条高为上减下，极坐标下用扇形微元。

!!! abstract "公式（直角坐标与参数方程的面积）"
    设 $f,g\in C[a,b]$ 且 $f(x)\ge g(x)$，则由 $x=a$、$x=b$ 与 $y=f(x)$、$y=g(x)$ 围成的区域面积为

    $$A=\int_a^b\bigl(f(x)-g(x)\bigr)\,\mathrm{d}x.$$

    若 $f,g$ 的大小关系改变，取 $\int_a^b|f-g|\,\mathrm{d}x$；以 $y$ 为变量时交换 $x,y$ 的角色。若边界是分段 $C^1$ 的简单闭曲线 $x=x(t),y=y(t)$（$t\in[\alpha,\beta]$），按逆时针绕行一周时

    $$A=\frac12\int_\alpha^\beta\bigl(x(t)y'(t)-y(t)x'(t)\bigr)\,\mathrm{d}t=\int_\alpha^\beta x(t)y'(t)\,\mathrm{d}t.$$

    顺时针绕行取相反数；有角点时按段相加。

!!! abstract "定理 1.1（极坐标下的面积）"
    设 $\alpha<\beta$，$r\in C[\alpha,\beta]$ 且 $r(\theta)\ge0$，曲线 $r=r(\theta)$ 与射线 $\theta=\alpha$、$\theta=\beta$ 所围区域面积为

    $$A=\frac12\int_\alpha^\beta r^2(\theta)\,\mathrm{d}\theta.$$

??? note "推导"
    **要证**：该区域面积等于 $\frac12\int_\alpha^\beta r^2(\theta)\,\mathrm{d}\theta$。

    **已知**：半径为 $r$、圆心角为 $\Delta\theta$ 的扇形面积为 $\frac12r^2\Delta\theta$；$r$ 在 $[\alpha,\beta]$ 上连续。

    **第一步（夹逼）**：取分割 $\alpha=\theta_0<\cdots<\theta_n=\beta$，记 $\Delta\theta_i=\theta_i-\theta_{i-1}$，第 $i$ 段区域面积为 $\Delta S_i$，半径的最小值、最大值分别为 $m_i,M_i$。该段区域夹在半径 $m_i$ 与 $M_i$ 的扇形之间，故 $\frac12m_i^2\Delta\theta_i\le\Delta S_i\le\frac12M_i^2\Delta\theta_i$。

    **第二步（取极限）**：当 $\max_i\Delta\theta_i\to0$ 时，由 $r$ 一致连续，$\sum_i(M_i^2-m_i^2)\Delta\theta_i\to0$，两端的和都趋于 $\frac12\int_\alpha^\beta r^2\,\mathrm{d}\theta$。

    **结论**：夹逼得面积公式。$\square$

## 2. 体积

把立体切成薄片，每片体积近似为截面积乘厚度；旋转体的截面是圆盘或圆环。

!!! abstract "公式（截面法与旋转体的体积）"
    设立体 $\Omega$ 夹在平面 $x=a$ 与 $x=b$ 之间，截面 $x$ 处的面积为 $A(x)$。若 $A\in C[a,b]$，则

    $$V(\Omega)=\int_a^b A(x)\,\mathrm{d}x.$$

    若 $A$ 可积，则把右端定义为体积，它等于薄片体积的 Riemann 和的极限。若 $f\in C[a,b]$ 且 $f(x)\ge0$，曲边梯形 $0\le y\le f(x)$、$a\le x\le b$ 绕 $x$ 轴旋转的体积为 $V_x=\pi\int_a^b f^2(x)\,\mathrm{d}x$；若 $f,g\in C[a,b]$ 且 $0\le g\le f$，两曲线间的区域绕 $x$ 轴的体积为 $\pi\int_a^b(f^2-g^2)\,\mathrm{d}x$；若 $x,y\in C^1[\alpha,\beta]$ 且 $x'(t)\ge0$，参数曲线 $x=x(t),y=y(t)$（$t\in[\alpha,\beta]$）绕 $x$ 轴的体积为 $\pi\int_\alpha^\beta y^2(t)x'(t)\,\mathrm{d}t$。

由截面法取 $A(x)=\pi f^2(x)$ 即得旋转体公式；$x(t)$ 不单调时须按单调段拆分。

## 3. 弧长与旋转曲面面积

弧长是内接折线长的极限。中值定理对三个坐标给出的中间点未必相同，须用一致连续性说明误差在细分下消失；旋转曲面则要用圆台侧面积。

!!! abstract "定理 3.1（弧长公式）"
    设 $\alpha<\beta$，曲线 $\Gamma$ 的参数方程为 $\boldsymbol r(t)=(x(t),y(t),z(t))$，$t\in[\alpha,\beta]$，$x,y,z$ 在 $[\alpha,\beta]$ 上连续可导，则

    $$s(\Gamma)=\int_\alpha^\beta\sqrt{x'^2(t)+y'^2(t)+z'^2(t)}\,\mathrm{d}t.$$

    平面曲线去掉 $z$ 项；$y=f(x)$ 时为 $\int_a^b\sqrt{1+f'^2(x)}\,\mathrm{d}x$；极坐标 $r=r(\theta)$ 时为 $\int_\alpha^\beta\sqrt{r^2+r'^2}\,\mathrm{d}\theta$。

??? note "证明"
    **要证**：分割宽度趋于零时，内接折线长之和趋于上述积分。

    **已知**：取分割 $\alpha=t_0<\cdots<t_n=\beta$，$\Delta t_i=t_i-t_{i-1}$；折线长为 $\sum_i|A_{i-1}A_i|$，$A_i=\boldsymbol r(t_i)$；中值定理给出 $x(t_i)-x(t_{i-1})=x'(\xi_i)\Delta t_i$，$y,z$ 分别在 $\eta_i,\zeta_i$ 处取到，其中 $\xi_i,\eta_i,\zeta_i\in[t_{i-1},t_i]$；$x',y',z'$ 连续从而一致连续。

    **第一步（写折线长）**：$|A_{i-1}A_i|=\sqrt{x'^2(\xi_i)+y'^2(\eta_i)+z'^2(\zeta_i)}\,\Delta t_i$，它与 Riemann 和 $\sum_i\sqrt{x'^2(\xi_i)+y'^2(\xi_i)+z'^2(\xi_i)}\,\Delta t_i$ 的差别仅在中间点不同。

    **第二步（估计误差）**：由三角不等式，

    $$\left|\sqrt{x'^2(\xi_i)+y'^2(\eta_i)+z'^2(\zeta_i)}-\sqrt{x'^2(\xi_i)+y'^2(\xi_i)+z'^2(\xi_i)}\right|\le|y'(\xi_i)-y'(\eta_i)|+|z'(\xi_i)-z'(\zeta_i)|,$$

    一致连续性使细分割下每个差小于 $\varepsilon/(4(\beta-\alpha))$。

    **第三步（求和）**：误差项之和不超过 $\varepsilon/2$，Riemann 和与积分之差小于 $\varepsilon/2$，总误差小于 $\varepsilon$。

    **结论**：极限为所列积分。$\square$

!!! abstract "公式（旋转曲面的面积）"
    设 $\Gamma:x=x(t),y=y(t)$（$t\in[\alpha,\beta]$）是上半平面内不自交的 $C^1$ 曲线，且 $y(t)\ge0$。它绕 $x$ 轴旋转一周所得曲面的面积为

    $$S=2\pi\int_\alpha^\beta y(t)\sqrt{x'^2(t)+y'^2(t)}\,\mathrm{d}t.$$

    当 $y=f(x)$ 时，$S=2\pi\int_a^b f(x)\sqrt{1+f'^2(x)}\,\mathrm{d}x$；$y$ 可取负值时半径用 $|y|$。半径 $y(t)$ 随 $t$ 变化，不能提到积分号外。

## 4. 物理应用

物理应用共用微元法：在坐标微元上把变化的量冻结为常量，写出微元再积分；冻结合法的前提是被积函数连续。

!!! abstract "公式（变力做功与静水压力）"
    设物体沿 $x$ 轴从 $x=a$ 移到 $x=b$，所受的力沿 $x$ 轴、大小为 $F(x)$，$F\in C[a,b]$，则该力做的功为

    $$W=\int_a^b F(x)\,\mathrm{d}x.$$

    位移与力同向时取正号，反向时 $F$ 本身取负值；力与位移不共线时取切向分量。设液体密度为 $\rho$、重力加速度为 $g$，竖直平板浸在液面下，深度 $h$ 处水平条的长为 $w(h)$，$w\in C[h_1,h_2]$，则平板一侧所受的总压力为

    $$P=\rho g\int_{h_1}^{h_2}h\,w(h)\,\mathrm{d}h.$$

    深度 $h$ 处的压强为 $\rho gh$，条带面积约为 $w(h)\,\mathrm{d}h$，故微元为 $\mathrm{d}P=\rho gh\,w(h)\,\mathrm{d}h$。

## 5. 面积原理：用积分估计和式

把 $f(k)$ 换成 $\int_{k-1}^k f(x)\,\mathrm{d}x$，误差就是函数在小段上的变化量；对单调函数，矩形面积把积分夹在中间，积分便能反过来控制离散和式。

!!! abstract "定理 5.1（递增函数的和式估计）"
    设 $f$ 在 $[m,+\infty)$ 上非负递增（$m\in\mathbb N$）。记 $[\xi]$ 为不超过 $\xi$ 的最大整数。则对任意 $\xi\ge m$，

    $$\left|\sum_{k=m}^{[\xi]}f(k)-\int_m^\xi f(x)\,\mathrm{d}x\right|\le f(\xi).$$

??? note "证明"
    **要证**：上述绝对值不等式。

    **已知**：记 $n=[\xi]$；对 $k=m+1,\dots,n$ 有 $f(k-1)\le\int_{k-1}^k f(x)\,\mathrm{d}x\le f(k)$。

    **第一步（夹住 $\int_m^n$）**：求和得 $\sum_{k=m}^{n-1}f(k)\le\int_m^n f\le\sum_{k=m+1}^n f(k)$。

    **第二步（补尾段）**：由 $0\le\int_n^\xi f\le f(\xi)(\xi-n)\le f(\xi)$，得 $\sum_{k=m}^{n-1}f(k)\le\int_m^\xi f\le\sum_{k=m+1}^nf(k)+f(\xi)$。

    **第三步（移项）**：记 $S=\sum_{k=m}^n f(k)$、$I=\int_m^\xi f$，则 $S-f(n)\le I\le S-f(m)+f(\xi)$。于是 $S-I\le f(n)\le f(\xi)$，且 $S-I\ge f(m)-f(\xi)\ge-f(\xi)$。

    **结论**：$|S-I|\le f(\xi)$。$\square$

对非负递减的 $f$，令 $g(n)=\sum_{k=m}^n f(k)-\int_m^n f(x)\,\mathrm{d}x$，则 $g$ 非负递减，故 $\alpha=\lim_{n\to\infty}g(n)$ 存在且 $0\le\alpha\le f(m)$；取 $f(x)=1/x$、$m=1$ 得 Euler 常数 $\gamma=\lim_{n\to\infty}\bigl(\sum_{k=1}^n\frac1k-\ln n\bigr)$。

!!! abstract "定理 5.2（对数差的两侧估计）"
    设 $0<a<b$，则

    $$\frac{2}{a+b}<\frac{\ln b-\ln a}{b-a}<\frac12\left(\frac1a+\frac1b\right).$$

    取 $a=n$、$b=n+1$ 得 $\frac1{n+1/2}<\ln\bigl(1+\frac1n\bigr)<\frac12\bigl(\frac1n+\frac1{n+1}\bigr)$。

??? note "推导"
    **要证**：上述两个不等式。

    **已知**：$\int_a^b\frac{\mathrm{d}x}{x}=\ln b-\ln a$；$1/x$ 在 $(0,+\infty)$ 上凸（$2/x^3>0$），两点间的弦在曲线上方、切线在曲线下方。

    **第一步（弦的面积较大）**：连接 $(a,1/a)$ 与 $(b,1/b)$ 的弦下梯形面积为 $\frac{b-a}{2}\bigl(\frac1a+\frac1b\bigr)$，它大于曲线下面积 $\ln b-\ln a$，除以 $b-a$ 得右不等式。

    **第二步（切线的面积较小）**：在 $x_0=(a+b)/2$ 处作切线，它与 $x=a,x=b$ 围成的梯形面积为 $(b-a)\cdot\frac1{x_0}=\frac{2(b-a)}{a+b}$，由凸性小于曲线下面积，除以 $b-a$ 得左不等式。

    **结论**：代入 $a=n,b=n+1$ 得特殊形式。$\square$

## 6. Wallis 公式与 Stirling 公式

记 $n!=1\cdot2\cdots n$，分部积分的递推见[不定积分技巧](indefinite-integrals.md)。$\sin$ 的幂在 $(0,\pi/2)$ 上随指数增大而减小，积分后夹出 Wallis 公式；再把上一节的对数估计用在 $a_n=\frac{n!e^n}{n^{n+1/2}}$ 的相邻比上，控制住 $n!$ 的渐近常数。

!!! abstract "定理 6.1（Wallis 公式）"
    记 $(2n)!!=2\cdot4\cdots(2n)$、$(2n-1)!!=1\cdot3\cdots(2n-1)$。对 $n\ge1$，

    $$\lim_{n\to\infty}\frac{1}{2n+1}\left(\frac{(2n)!!}{(2n-1)!!}\right)^2=\frac{\pi}{2},$$

    等价地，$\sqrt{\pi}=\lim_{n\to\infty}\frac{(n!)^2\,2^{2n}}{(2n)!\sqrt n}$。

??? note "证明"
    **要证**：两个极限等式。

    **已知**：记 $I_m=\int_0^{\pi/2}\sin^m x\,\mathrm{d}x$。在 $(0,\pi/2)$ 上 $0<\sin x<1$，故 $\sin^{2n+1}x<\sin^{2n}x<\sin^{2n-1}x$；分部积分给出 $I_m=\frac{m-1}{m}I_{m-2}$（$m\ge2$），结合 $I_0=\frac\pi2$、$I_1=1$ 得 $I_{2n}=\frac{(2n-1)!!}{(2n)!!}\frac{\pi}{2}$、$I_{2n+1}=\frac{(2n)!!}{(2n+1)!!}$、$I_{2n-1}=\frac{(2n-2)!!}{(2n-1)!!}$。

    **第一步（积分幂不等式）**：得 $\frac{(2n)!!}{(2n+1)!!}<\frac{(2n-1)!!}{(2n)!!}\frac{\pi}{2}<\frac{(2n-2)!!}{(2n-1)!!}$。

    **第二步（整理）**：记 $M_n=\frac{((2n)!!)^2}{(2n+1)((2n-1)!!)^2}$。将第一步的不等式同乘 $\frac{(2n)!!}{(2n-1)!!}$，由 $(2n+1)!!=(2n+1)(2n-1)!!$ 得 $M_n<\frac\pi2<\frac{(2n)!!(2n-2)!!}{((2n-1)!!)^2}=\frac{2n+1}{2n}M_n$，于是 $\frac{2n}{2n+1}\frac\pi2<M_n<\frac\pi2$。

    **第三步（夹逼）**：左端趋于 $\pi/2$，故 $M_n\to\pi/2$。由 $(2n)!!=2^nn!$、$(2n-1)!!=\frac{(2n)!}{2^nn!}$ 得 $M_n=\frac{n}{2n+1}L_n^2$，其中 $L_n=\frac{(n!)^2 2^{2n}}{(2n)!\sqrt n}$；于是 $L_n^2=\frac{2n+1}{n}M_n\to\pi$，开方即得第二式。

    **结论**：Wallis 公式成立。$\square$

!!! abstract "定理 6.2（Stirling 公式）"
    当 $n\to\infty$ 时，

    $$n!\sim\sqrt{2\pi n}\left(\frac ne\right)^n.$$

??? note "证明"
    **要证**：上述渐近等价式。

    **已知**：定理 5.2 的特殊形式 $\frac1{n+1/2}<\ln(1+\frac1n)<\frac12(\frac1n+\frac1{n+1})$；定理 6.1 的第二式；单调有界数列收敛。

    **第一步（比值）**：令 $a_n=\frac{n!e^n}{n^{n+1/2}}$，则 $\frac{a_n}{a_{n+1}}=\frac1e(1+\frac1n)^{n+1/2}$；取对数，并将已知不等式乘 $n+\frac12$ 再减 1，得 $0<\ln\frac{a_n}{a_{n+1}}<\frac14(\frac1n-\frac1{n+1})$。

    **第二步（极限存在）**：于是 $1<\frac{a_n}{a_{n+1}}<e^{\frac14(\frac1n-\frac1{n+1})}$，故 $\{a_n\}$ 递减有下界，极限 $\alpha$ 存在；令 $b_n=a_ne^{-1/(4n)}$，右半边表明 $\{b_n\}$ 递增且 $b_n\to\alpha$，故 $\alpha>0$。

    **第三步（定出 $\alpha$）**：由 $a_n\to\alpha$，$\alpha=\lim_{n\to\infty}\frac{a_n^2}{a_{2n}}=\lim_{n\to\infty}\frac{(n!)^2 2^{2n}\sqrt2}{(2n)!\sqrt n}=\sqrt{2\pi}$，末步用定理 6.1 的第二式。所以 $n!\sim\sqrt{2\pi}n^{n+1/2}e^{-n}=\sqrt{2\pi n}(n/e)^n$。

    **结论**：Stirling 公式成立。$\square$

## 例题

!!! example "例 1.1（心脏线的面积）"
    求心脏线 $r=a(1+\cos\theta)$（$a>0$）所围区域的面积。

??? note "解答"
    **解**：由定理 1.1，求 $A=\frac12\int_0^{2\pi}a^2(1+\cos\theta)^2\,\mathrm{d}\theta$。展开得

    $$A=\frac{a^2}{2}\int_0^{2\pi}(1+2\cos\theta+\cos^2\theta)\,\mathrm{d}\theta.$$

    周期上 $\int_0^{2\pi}\cos\theta\,\mathrm{d}\theta=0$、$\int_0^{2\pi}\cos^2\theta\,\mathrm{d}\theta=\pi$，故 $A=\frac{a^2}{2}(2\pi+\pi)=\frac{3\pi a^2}{2}$。

!!! example "例 4.1（半圆形闸门上的水压力）"
    半径 $1\,\mathrm{m}$ 的半圆形竖直闸门，直径与水面齐平，半圆全部浸在水中，求一侧所受的水压力（$\rho=1000\,\mathrm{kg/m^3}$，$g=9.8\,\mathrm{m/s^2}$）。

??? note "解答"
    **解**：取水面为 $x=0$、$x$ 轴竖直向下，闸门为 $x^2+y^2\le1$、$x\ge0$。深度 $x$ 处水平条宽 $2\sqrt{1-x^2}$，面积 $2\sqrt{1-x^2}\,\mathrm{d}x$，压强为 $\rho gx$。所以

    $$P=\rho g\int_0^1 2x\sqrt{1-x^2}\,\mathrm{d}x=\rho g\int_0^1\sqrt u\,\mathrm{d}u=\frac{2\rho g}{3},$$

    其中令 $u=1-x^2$。代入 $\rho=1000\,\mathrm{kg/m^3}$、$g=9.8\,\mathrm{m/s^2}$，得 $P=\frac{19600}{3}\,\mathrm N$。

## 习题

1. 旋轮线 $x=a(t-\sin t)$、$y=a(1-\cos t)$（$0\le t\le2\pi$，$a>0$）的一拱绕 $x$ 轴旋转，求该拱的弧长与旋转曲面的面积。
2. 定理 5.1 中把 $f$ 非负递增改为仅非负，结论是否仍成立？说明理由。

??? note "习题答案"
    **1.** $x'=a(1-\cos t)$、$y'=a\sin t$，故 $\sqrt{x'^2+y'^2}=a\sqrt{2-2\cos t}=2a\sin\frac t2$。由定理 3.1，$s=\int_0^{2\pi}2a\sin\frac t2\,\mathrm{d}t=8a$；由旋转曲面公式，$S=2\pi\int_0^{2\pi}a(1-\cos t)\cdot2a\sin\frac t2\,\mathrm{d}t=16\pi a^2\int_0^\pi\sin^3u\,\mathrm{d}u=\frac{64\pi a^2}{3}$。

    **2.** 不成立。取 $f(x)=1+\sin2\pi x$、$m=1$；$f\ge0$ 但不递增。令 $\xi=n+\frac34$（$n\ge1$），则 $[\xi]=n$，$\sum_{k=1}^n f(k)=n$，而 $\int_1^\xi f(x)\,\mathrm{d}x=n-\frac14+\frac1{2\pi}$，差为 $\frac14-\frac1{2\pi}>0$，但 $f(\xi)=0$。

## 相关页面

- [反常积分](improper-integrals.md)：无界区间与无界被积函数上的积分收敛判别，是积分计算的后续。
- [Riemann 积分](../real-analysis/lebl-integral.md)：用 Darboux 和与积分中值定理重看积分。
- [本区索引](index.md)：本区页面分工与积分线的阅读顺序。
