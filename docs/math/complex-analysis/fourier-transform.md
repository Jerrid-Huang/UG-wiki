# Fourier 变换与 Paley–Wiener 定理

实轴上的函数若能全纯延拓到包含实轴的带状域，它的 Fourier 变换就会在无穷远处指数衰减；反之，Fourier 变换在紧区间外为零，也迫使函数延拓为具有指数增长界的整函数。本页以移动围道为主线证明 Fourier 反演、Poisson 求和与 Paley–Wiener 定理，并说明单边带 Fourier 变换与上半平面有界全纯函数的对应。

!!! tip "前置与后续"
    前置：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[全纯函数的积分表示](cauchy-integral.md)与 [Laurent 展开与残数定理](laurent-residue.md)，特别是 Cauchy 积分公式、残数公式与 Weierstrass 收敛定理。后续：[Gamma 函数与 Riemann Zeta 函数](gamma-zeta.md) 用 Poisson 求和导出 theta 恒等式，[椭圆函数与 Theta 函数](elliptic-theta.md) 使用 Theta 的变换律，[Zeta 函数的零点与素数定理](prime-number-theorem.md) 中的围道估计与本页方法同源。

## 1. 适度衰减与全纯带类

在实轴上，Fourier 变换的定义只需要可积性；要让复变方法发挥作用，需要选取一个同时控制实轴衰减与复平面延拓的函数类。

!!! abstract "定义 1.1（适度衰减与 Fourier 变换）"
    设 $f$ 是 $\mathbb R$ 上的连续函数。若存在 $A>0$ 使 $|f(x)|\le A/(1+x^2)$ 对一切 $x\in\mathbb R$ 成立，则称 $f$ **适度衰减**。此时定义

    $$\hat f(\xi)=\int_{-\infty}^{\infty}f(x)e^{-2\pi i x\xi}\,dx,\qquad \xi\in\mathbb R.$$

    若 $f$ 与 $\hat f$ 都适度衰减，则 Fourier 反演公式为 $f(x)=\int_{-\infty}^{\infty}\hat f(\xi)e^{2\pi i x\xi}\,d\xi$；本页定理 2.1 将在更强的全纯带条件下重新证明它。

!!! abstract "定义 1.2（全纯带类 $\mathfrak F_a$）"
    对 $a>0$，记 $S_a=\{z\in\mathbb C:|\operatorname{Im}z|<a\}$。若 $f$ 在 $S_a$ 上全纯，且存在 $A>0$ 使

    $$|f(x+iy)|\le\frac{A}{1+x^2}\qquad(x\in\mathbb R,\ |y|<a),$$

    则称 $f\in\mathfrak F_a$；再令 $\mathfrak F=\bigcup_{a>0}\mathfrak F_a$。例如 $e^{-\pi z^2}$ 属于所有 $\mathfrak F_a$，$\frac{1}{\pi}\frac{c}{c^2+z^2}$ 属于 $a<c$ 的 $\mathfrak F_a$，$1/\cosh\pi z$ 属于 $a<1/2$ 的 $\mathfrak F_a$。

!!! abstract "定理 1.1（全纯延拓带来指数衰减）"
    设 $f\in\mathfrak F_a$，$0\le b<a$。则存在 $B>0$ 使

    $$|\hat f(\xi)|\le B e^{-2\pi b|\xi|}\qquad(\xi\in\mathbb R).$$

??? note "证明"
    **要证**：对任意 $0<b<a$ 有 $|\hat f(\xi)|\le B e^{-2\pi b|\xi|}$。
    **已知**：$f$ 在 $S_a$ 上全纯，且 $|f(x+iy)|\le A/(1+x^2)$ 对 $|y|<a$ 一致成立。
    **第一步**：先设 $\xi>0$。取 $g(z)=f(z)e^{-2\pi i z\xi}$ 与大矩形，上边在实轴、下边在 $\operatorname{Im}z=-b$。两条竖边上 $|f|\le A/(1+x^2)$ 且 $|e^{-2\pi iz\xi}|\le1$，故竖边积分趋于零；由 Cauchy 定理

    $$\hat f(\xi)=\int_{-\infty}^{\infty}f(x-ib)e^{-2\pi i(x-ib)\xi}\,dx.$$

    于是 $|\hat f(\xi)|\le e^{-2\pi b\xi}\int_{-\infty}^{\infty}|f(x-ib)|\,dx\le B e^{-2\pi b\xi}$。
    **第二步**：若 $\xi<0$，把实轴上移 $b$，此时 $|e^{-2\pi iz\xi}|=e^{2\pi b\xi}=e^{-2\pi b|\xi|}$，同理得估计；$\xi=0$ 时 $\hat f$ 有界。
    **结论**：估计对一切 $\xi$ 成立。$\square$

## 2. 反演公式与 Poisson 求和

定理 1.1 使反演积分绝对收敛；证明的关键是把正、负频率的积分分别化成实轴上下方两条直线上的 Cauchy 型积分，再用残数公式合拢。同一类围道作用在 $f(z)/(e^{2\pi iz}-1)$ 上就给出 Poisson 求和公式。

!!! abstract "定理 2.1（Fourier 反演公式）"
    设 $f\in\mathfrak F$。则对一切 $x\in\mathbb R$，

    $$f(x)=\int_{-\infty}^{\infty}\hat f(\xi)e^{2\pi i x\xi}\,d\xi.$$

??? note "证明"
    **要证**：上式对一切 $x\in\mathbb R$ 成立。
    **已知**：$f\in\mathfrak F_a$，取 $0<b<a$；定理 1.1；$\int_0^\infty e^{-(A+iB)\xi}\,d\xi=1/(A+iB)$（$A>0$），它由微积分基本定理直接得到。
    **第一步**：对 $\xi>0$ 把围道下移 $b$，得 $\hat f(\xi)=\int f(u-ib)e^{-2\pi i(u-ib)\xi}\,du$。交换积分次序并利用上述积分公式，

    $$\int_0^\infty\hat f(\xi)e^{2\pi i x\xi}\,d\xi=\frac{1}{2\pi i}\int_{L_1}\frac{f(\zeta)}{\zeta-x}\,d\zeta,\qquad L_1=\{u-ib:u\in\mathbb R\}.$$

    **第二步**：对 $\xi<0$ 把围道上移 $b$，同理得到 $\int_{-\infty}^0\hat f(\xi)e^{2\pi i x\xi}\,d\xi=-\frac{1}{2\pi i}\int_{L_2}\frac{f(\zeta)}{\zeta-x}\,d\zeta$，其中 $L_2=\{u+ib:u\in\mathbb R\}$。
    **第三步**：$L_1$、$L_2$ 与左右两条竖边围成矩形，内部只含 $f(\zeta)/(\zeta-x)$ 在 $\zeta=x$ 处的单极点，残数为 $f(x)$。令竖边趋于无穷，由适度衰减它们对积分的贡献为零，于是

    $$f(x)=\frac{1}{2\pi i}\left(\int_{L_1}-\int_{L_2}\right)\frac{f(\zeta)}{\zeta-x}\,d\zeta.$$

    **结论**：把第一步、第二步的表示代入第三步，即得反演公式。$\square$

!!! abstract "定理 2.2（Poisson 求和公式）"
    设 $f\in\mathfrak F$。则

    $$\sum_{n\in\mathbb Z}f(n)=\sum_{n\in\mathbb Z}\hat f(n).$$

??? note "证明"
    **要证**：上述两个和相等。
    **已知**：$f\in\mathfrak F_a$，取 $0<b<a$；残数公式；定理 2.1 中的围道移动技术。
    **第一步**：函数 $g(z)=f(z)/(e^{2\pi iz}-1)$ 在整数 $n$ 处有单极点，残数为 $f(n)/(2\pi i)$。取高 $2b$、宽 $2N$ 的矩形围道 $\gamma_N$，由残数公式

    $$\sum_{|n|\le N}f(n)=\int_{\gamma_N}\frac{f(z)}{e^{2\pi iz}-1}\,dz;$$

    竖边在 $x=\pm N$ 上由 $f$ 的适度衰减与分母的下界估计趋于零。
    **第二步**：记 $L_1=\mathbb R-ib$、$L_2=\mathbb R+ib$。在 $L_1$ 上 $|e^{2\pi iz}|>1$，故 $\frac{1}{e^{2\pi iz}-1}=\sum_{m=1}^{\infty}e^{-2\pi imz}$；在 $L_2$ 上 $|e^{2\pi iz}|<1$，故 $\frac{1}{e^{2\pi iz}-1}=-\sum_{m=0}^{\infty}e^{2\pi imz}$。
    **第三步**：令 $N\to\infty$，将 $L_1,L_2$ 上的积分分别移回实轴，得

    $$\sum_{n\in\mathbb Z}f(n)=\sum_{m\ge1}\hat f(m)+\sum_{m\ge0}\hat f(-m)=\sum_{n\in\mathbb Z}\hat f(n).$$

    **结论**：Poisson 求和公式成立。$\square$

!!! abstract "推论 2.1（Theta 变换律）"
    设 $t>0$，$a\in\mathbb R$。则

    $$\sum_{n\in\mathbb Z}e^{-\pi t(n+a)^2}=\sum_{n\in\mathbb Z}t^{-1/2}e^{-\pi n^2/t}e^{2\pi i n a}.$$

    特别地，令 $\vartheta(t)=\sum_{n\in\mathbb Z}e^{-\pi n^2t}$，则 $\vartheta(t)=t^{-1/2}\vartheta(1/t)$。

??? note "推导"
    **要证**：上述 theta 恒等式。
    **已知**：定理 2.2；$e^{-\pi x^2}$ 的 Fourier 变换仍是 $e^{-\pi\xi^2}$（见习题 1），平移与伸缩给出 $f(x)=e^{-\pi t(x+a)^2}$ 的变换 $\hat f(\xi)=t^{-1/2}e^{-\pi\xi^2/t}e^{2\pi i a\xi}$。
    **第一步**：$f$ 是整函数且在实轴上二次衰减，故 $f\in\mathfrak F$；对 $f$ 用 Poisson 求和即得第一式。
    **第二步**：取 $a=0$，右端成为 $t^{-1/2}\sum_{n\in\mathbb Z}e^{-\pi n^2/t}=t^{-1/2}\vartheta(1/t)$，左端为 $\vartheta(t)$。
    **结论**：恒等式成立。$\square$

## 3. Paley–Wiener 定理

现在反过来考察：$\hat f$ 的衰减或支集能迫使 $f$ 具有怎样的全纯开拓？定理 1.1 的逆命题给出带状域中的全纯延拓；若 $\hat f$ 的支集紧，则 $f$ 能延拓为整函数。必要方向的关键技术是把 $|z|$ 型增长压成 $|y|$ 型增长，这正是 Phragmén–Lindelöf 原理。

!!! abstract "定理 3.1（指数衰减的逆命题）"
    设 $f$ 连续且适度衰减，且 $\hat f(\xi)=O(e^{-2\pi a|\xi|})$ 对某个 $a>0$ 成立；假设 Fourier 反演公式成立。则对任意 $0<b<a$，$f$ 可全纯延拓到 $S_b$。

??? note "证明"
    **要证**：对任意 $0<b<a$，存在 $F\in H(S_b)$ 使 $F(x)=f(x)$ 于 $\mathbb R$。
    **已知**：反演公式；$|\hat f(\xi)|\le Ae^{-2\pi a|\xi|}$；内闭一致收敛的全纯函数列极限仍全纯。
    **第一步**：令 $f_n(z)=\int_{-n}^{n}\hat f(\xi)e^{2\pi i\xi z}\,d\xi$。每个 $f_n$ 是整函数，且由反演 $F(z)=\int_{-\infty}^{\infty}\hat f(\xi)e^{2\pi i\xi z}\,d\xi$ 在 $z\in S_b$ 时有定义。对 $z=x+iy\in S_b$，

    $$|F(z)-f_n(z)|\le A\int_{|\xi|\ge n}e^{-2\pi a|\xi|}e^{2\pi b|\xi|}\,d\xi\to0,$$

    且估计与 $z$ 无关，故在 $S_b$ 上一致收敛。
    **第二步**：由 Weierstrass 定理，$F$ 在 $S_b$ 内全纯；在实轴上由反演公式 $F(x)=f(x)$。
    **结论**：$F$ 是 $f$ 到 $S_b$ 的全纯延拓。$\square$

!!! abstract "定理 3.2（Phragmén–Lindelöf 原理）"
    设 $F$ 在扇形 $S=\{-\pi/4<\arg z<\pi/4\}$ 内全纯、在闭包上连续，在 $\partial S$ 上 $|F|\le1$，且存在 $C,c>0$ 使 $|F(z)|\le Ce^{c|z|}$ 对一切 $z\in S$ 成立。则 $|F(z)|\le1$ 对一切 $z\in S$ 成立。

??? note "证明"
    **要证**：在所述条件下 $|F|\le1$ 于 $S$。
    **已知**：$F$ 在 $S$ 内全纯、在闭包上连续；边界模不超过 $1$；$|F(z)|\le Ce^{c|z|}$。
    **第一步**：取 $z^{3/2}$ 的主值（$z=re^{i\theta}$，$-\pi<\theta<\pi$）。令 $F_\varepsilon(z)=F(z)e^{-\varepsilon z^{3/2}}$（$\varepsilon>0$）。在 $S$ 内有 $-\pi/4<\theta<\pi/4$，故 $|\arg z^{3/2}|=|3\theta/2|<3\pi/8<\pi/2$，于是 $\operatorname{Re}z^{3/2}=r^{3/2}\cos(3\theta/2)\ge c_0r^{3/2}$（$c_0>0$）。
    **第二步**：$|F_\varepsilon(z)|\le Ce^{c|z|-\varepsilon c_0|z|^{3/2}}$ 在 $S$ 中趋于零，故 $F_\varepsilon$ 在闭扇形上在无穷远点也趋于零，模的最大值在边界上取得且不超过 $1$。
    **第三步**：令 $\varepsilon\to0$，得 $|F(z)|\le1$ 于 $S$。
    **结论**：原理成立。$\square$

!!! abstract "定理 3.3（Paley–Wiener 定理）"
    设 $f$ 是 $\mathbb R$ 上的连续适度衰减函数。则 $f$ 可延拓为整函数且满足 $|f(z)|\le Ae^{2\pi M|z|}$（$A>0$）的充分必要条件是：$\hat f$ 的支集含于 $[-M,M]$。

??? note "证明"
    **要证**：上述两个条件的等价性。
    **已知**：$f$ 连续且适度衰减；反演公式；定理 3.2（Phragmén–Lindelöf 原理）；定理 3.1 中的围道移动与取极限论证。
    **第一步（充分性）**：若 $\hat f$ 支集含于 $[-M,M]$，令 $g(z)=\int_{-M}^{M}\hat f(\xi)e^{2\pi i\xi z}\,d\xi$。有限区间上的积分给出整函数 $g$；对 $z=x+iy$，

    $$|g(z)|\le\int_{-M}^{M}|\hat f(\xi)|e^{-2\pi\xi y}\,d\xi\le Ae^{2\pi M|y|}\le Ae^{2\pi M|z|};$$

    在实轴上由反演公式 $g(x)=f(x)$。
    **第二步（必要性，先加 $x$ 方向衰减）**：设另有 $|f(x+iy)|\le A'e^{2\pi M|y|}/(1+x^2)$。对 $\xi>M$ 把实轴下移 $y>0$，

    $$|\hat f(\xi)|\le A'e^{2\pi My-2\pi\xi y}\int_{-\infty}^{\infty}\frac{dx}{1+x^2}\le C e^{-2\pi y(\xi-M)}\to0\quad(y\to\infty);$$

    故 $\hat f(\xi)=0$。对 $\xi<-M$ 把实轴上移同理；把实轴上、下各作一次便得 $\operatorname{supp}\hat f\subset[-M,M]$。
    **第三步（去掉 $x$ 方向衰减）**：对 $\xi>M$，令 $f_\varepsilon(z)=f(z)/(1+i\varepsilon z)^2$。在下半平面 $|1+i\varepsilon z|\ge1$，故 $f_\varepsilon$ 仍满足第二步的增长条件，且在实轴上有一段 $x^{-2}$ 衰减；由第二步 $\hat f_\varepsilon(\xi)=0$。由控制收敛 $\hat f_\varepsilon(\xi)\to\hat f(\xi)$，故 $\hat f(\xi)=0$；$\xi<-M$ 时在上半平面用 $f(z)/(1-i\varepsilon z)^2$。
    **第四步（把 $|z|$ 型增长降为 $|y|$ 型）**：由假设 $|f(x)|\le A$（适度衰减给连续有界）及 $|f(z)|\le Ae^{2\pi M|z|}$。在每个象限考虑 $F(z)=f(z)e^{\pm2\pi iMz}$（上、下各取一号），在两条边界射线上有 $|F|\le A$，且有 $|F(z)|\le Ae^{2\pi M|z|}$；由定理 3.2 得 $|F|\le A$，即 $|f(x+iy)|\le Ae^{2\pi M|y|}$。
    **结论**：结合第二、三、四步，必要性成立；充分性已在第一步证明。$\square$

## 4. 单边带与上半平面

Fourier 变换只在正频率非零，这一条件等价于函数的全纯开拓只出现在上半平面。它与单位圆盘中 Fourier 级数只出现非负次幂的现象平行，是 Hardy 空间理论的出发点。

!!! abstract "定理 4.1（单边带与上半平面）"
    设 $f$ 与 $\hat f$ 都适度衰减，且 Fourier 反演公式成立。则 $\hat f(\xi)=0$ 对一切 $\xi<0$ 成立，当且仅当 $f$ 可延拓为闭上半平面上的连续有界函数，并在开上半平面全纯。

??? note "证明"
    **要证**：单边带条件与上半平面延拓条件的等价性。
    **已知**：Fourier 反演公式；$f$ 与 $\hat f$ 都适度衰减；定理 3.1 的围道移动方法；内闭一致收敛保持全纯。
    **第一步（$\Rightarrow$）**：若 $\hat f$ 在负半轴为零，对 $\operatorname{Im}z\ge0$ 定义 $F(z)=\int_0^\infty\hat f(\xi)e^{2\pi i\xi z}\,d\xi$。由 $\hat f$ 的适度衰减该积分绝对收敛，且 $|F(z)|\le\int_0^\infty|\hat f(\xi)|\,d\xi<\infty$；内闭一致收敛给出 $F$ 在开上半平面全纯与到边界的连续性，实轴上由反演 $F(x)=f(x)$。
    **第二步（$\Leftarrow$）**：设 $f$ 有上半平面有界全纯延拓。对 $0<\varepsilon,\delta$，令 $f_{\varepsilon,\delta}(z)=f(z+i\delta)/(1-i\varepsilon z)^2$。它在包含闭上半平面的区域上全纯，因子 $(1-i\varepsilon z)^{-2}$ 保证水平方向的平方衰减。对 $\xi<0$ 把围道上移并令高度趋于无穷，由 $e^{2\pi y\xi}\to0$ 得 $\hat f_{\varepsilon,\delta}(\xi)=0$。
    **第三步**：先令 $\delta\to0$，再令 $\varepsilon\to0$，由 $f$ 在实轴上适度衰减与控制收敛得 $\hat f(\xi)=0$ 对一切 $\xi<0$ 成立。
    **结论**：等价性成立。$\square$

## 例题

!!! example "例 5.1"
    求 Poisson 核 $P_y(x)=\frac{1}{\pi}\frac{y}{x^2+y^2}$（$y>0$）的 Fourier 变换。

??? note "解答"
    $P_y(z)=\frac{1}{\pi}\frac{y}{(z-iy)(z+iy)}$ 在上、下半平面各有一个单极点。对 $\xi\ge0$，把积分围道向下闭合，取 $z=-iy$，残数为 $\frac{1}{\pi}\frac{y}{-2iy}=\frac{i}{2\pi}$，顺时针方向给出

    $$\hat P_y(\xi)=-2\pi i\cdot\frac{i}{2\pi}e^{-2\pi i(-iy)\xi}=e^{-2\pi y\xi}.$$

    对 $\xi<0$，向上闭合，取 $z=iy$，残数为 $-\frac{i}{2\pi}$，得 $e^{2\pi y\xi}=e^{-2\pi y|\xi|}$。故

    $$\hat P_y(\xi)=e^{-2\pi y|\xi|}.$$

!!! example "例 5.2"
    用 Poisson 求和公式计算 $\sum_{n\in\mathbb Z}\frac{1}{n^2+a^2}$（$a>0$）。

??? note "解答"
    由例 5.1，$\hat P_a(\xi)=e^{-2\pi a|\xi|}$。对 $P_a$ 用 Poisson 求和公式，

    $$\sum_{n\in\mathbb Z}\frac{1}{\pi}\frac{a}{n^2+a^2}=\sum_{n\in\mathbb Z}e^{-2\pi a|n|}=1+2\sum_{n\ge1}e^{-2\pi an}=\coth(\pi a).$$

    故 $\sum_{n\in\mathbb Z}\frac{1}{n^2+a^2}=\frac{\pi}{a}\coth(\pi a)$。

!!! example "例 5.3"
    设 $f$ 连续适度衰减，$\hat f(\xi)=O(e^{-2\pi a|\xi|})$（$a>0$），且 $f$ 在某个非空开区间上为零。证明 $f\equiv0$。

??? note "解答"
    由定理 3.1，$f$ 可全纯延拓到包含实轴的开带域 $S_b$（$0<b<a$）。$f$ 在 $S_b$ 内的一个非空开区间上为零，由唯一性定理 $f$ 在整个 $S_b$ 上为零，特别在实轴上为零。

## 习题

1. 证明 $e^{-\pi x^2}$ 的 Fourier 变换是 $e^{-\pi\xi^2}$。
2. 设 $f\in\mathfrak F_a$。证明导函数 $f'\in\mathfrak F_b$（$0<b<a$），且 $\widehat{f'}(\xi)=2\pi i\xi\hat f(\xi)$。
3. 设 $f\in\mathfrak F$ 且 $\hat f\equiv0$。利用反演公式证明 $f\equiv0$。

??? note "习题答案"
    **1.** 令 $F(\xi)=\int e^{-\pi x^2}e^{-2\pi ix\xi}\,dx$。在积分号下求导并分部积分：$F'(\xi)=-2\pi i\int x e^{-\pi x^2}e^{-2\pi ix\xi}\,dx$，由 $\frac{d}{dx}e^{-\pi x^2}=-2\pi x e^{-\pi x^2}$ 得 $F'(\xi)=-2\pi\xi F(\xi)$。于是 $F(\xi)=F(0)e^{-\pi\xi^2}$，而 $F(0)=\int e^{-\pi x^2}dx=1$，故 $F(\xi)=e^{-\pi\xi^2}$。
    **2.** 由 Cauchy 导数估计，$f'$ 在 $S_b$ 上全纯；且 $f'$ 在每个水平线上仍有 $x^{-2}$ 衰减，故 $f'\in\mathfrak F_b$。对积分分部积分，边界项由衰减消失，得 $\widehat{f'}(\xi)=2\pi i\xi\hat f(\xi)$。
    **3.** 反演公式给出 $f(x)=\int\hat f(\xi)e^{2\pi ix\xi}d\xi=0$ 对一切 $x\in\mathbb R$ 成立。

## 相关页面

- 先修：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[全纯函数的积分表示](cauchy-integral.md)、[Laurent 展开与残数定理](laurent-residue.md)
- 后续：[Gamma 函数与 Riemann Zeta 函数](gamma-zeta.md)、[椭圆函数与 Theta 函数](elliptic-theta.md)、[Zeta 函数的零点与素数定理](prime-number-theorem.md)
- 对照：[调和函数与多复变](harmonic.md)、[拉普拉斯变换](../math-physics/laplace-transform.md)
- 目录：[复变函数目录](index.md)
