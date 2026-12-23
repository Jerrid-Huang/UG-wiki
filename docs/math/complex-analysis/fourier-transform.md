# Fourier 变换与 Paley–Wiener 定理

实轴上的连续函数若全纯延拓到包含实轴的带状域，其 Fourier 变换就在无穷远处指数衰减；反过来，$\hat f$ 在紧区间外为零迫使 $f$ 延拓为具有指数增长界的整函数。本页以移动围道为主线证明 Fourier 反演公式、Poisson 求和公式与 Paley–Wiener 定理，并刻画单边带 Fourier 变换与上半平面有界全纯函数的对应。

!!! tip "前置与后续"
    前置：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[全纯函数的积分表示](cauchy-integral.md)、[Taylor 展开、辐角原理与最大模](taylor.md)、[Laurent 展开与残数定理](laurent-residue.md)。后续：[Gamma 函数与 Riemann Zeta 函数](gamma-zeta.md)、[椭圆函数与 Theta 函数](elliptic-theta.md)、[Zeta 函数的零点与素数定理](prime-number-theorem.md)。

## 1. 适度衰减与全纯带类

Fourier 变换只依赖实轴上的衰减，围道移动却需要复平面中的增长控制。下面选取同时满足二者的函数类，并先看清全纯延拓如何转成频率方向的指数衰减。

!!! abstract "定义 1.1（适度衰减与 Fourier 变换）"
    设 $f$ 是 $\mathbb R$ 上的连续函数。若存在 $A>0$ 使

    $$|f(x)|\le\frac{A}{1+x^2}\qquad(x\in\mathbb R),$$

    则称 $f$ **适度衰减**。此时 $f$ 可积，定义其 **Fourier 变换**

    $$\hat f(\xi)=\int_{-\infty}^{\infty}f(x)\mathrm e^{-2\pi\mathrm i x\xi}\,dx,\qquad\xi\in\mathbb R.$$

!!! abstract "定义 1.2（全纯带类 $\mathfrak F_a$）"
    对 $a>0$，记 $S_a=\{z\in\mathbb C:|\operatorname{Im}z|<a\}$。若 $f$ 在 $S_a$ 上全纯，且存在 $A>0$ 使

    $$|f(x+\mathrm iy)|\le\frac{A}{1+x^2}\qquad(x\in\mathbb R,\ |y|<a),$$

    则记 $f\in\mathfrak F_a$，并令 $\mathfrak F=\bigcup_{a>0}\mathfrak F_a$。

!!! abstract "定理 1.1（全纯延拓带来指数衰减）"
    设 $f\in\mathfrak F_a$，$0\le b<a$。则存在 $B>0$ 使

    $$|\hat f(\xi)|\le B\mathrm e^{-2\pi b|\xi|}\qquad(\xi\in\mathbb R).$$

??? note "证明"
    **要证**：对 $0\le b<a$ 与一切 $\xi\in\mathbb R$ 有 $|\hat f(\xi)|\le B\mathrm e^{-2\pi b|\xi|}$。

    **已知**：$f$ 在 $S_a$ 上全纯，$|f(x+\mathrm iy)|\le A/(1+x^2)$（$|y|<a$）；Cauchy 定理。

    **第一步**：$b=0$ 时由 $|\hat f(\xi)|\le\int_{\mathbb R}|f|\le A\pi$ 直接成立；以下设 $b>0$、$\xi>0$。取矩形围道，上边为 $[-R,R]$，下边为 $[-R,R]-\mathrm ib$，竖边连接对应端点。竖边上 $|f|\le A/(1+R^2)$ 且 $|\mathrm e^{-2\pi\mathrm iz\xi}|\le1$，故竖边积分随 $R\to\infty$ 趋于零；由 Cauchy 定理，

    $$\hat f(\xi)=\int_{-\infty}^{\infty}f(x-\mathrm ib)\mathrm e^{-2\pi\mathrm i(x-\mathrm ib)\xi}\,dx.$$

    于是 $|\hat f(\xi)|\le \mathrm e^{-2\pi b\xi}\int_{\mathbb R}|f(x-\mathrm ib)|\,dx\le B\mathrm e^{-2\pi b\xi}$。

    **第二步**：若 $\xi<0$，把围道上移 $b$，此时 $|\mathrm e^{-2\pi\mathrm iz\xi}|=\mathrm e^{-2\pi b|\xi|}$；$\xi=0$ 时 $\hat f$ 有界。

    **结论**：估计对一切 $\xi$ 成立。$\square$

## 2. Fourier 反演与 Poisson 求和

$f$ 与 $\hat f$ 都适度衰减时，实分析已有反演公式；本页关心的是 $f\in\mathfrak F$ 时如何用围道移动重新证明它，以及同一类围道如何给出 Poisson 求和公式。

!!! abstract "事实 2.1（一般反演公式）"
    若 $f$ 与 $\hat f$ 都适度衰减，则对一切 $x\in\mathbb R$，

    $$f(x)=\int_{-\infty}^{\infty}\hat f(\xi)\mathrm e^{2\pi\mathrm i x\xi}\,d\xi.$$

    这里直接引用实分析的 Fourier 反演定理。

!!! abstract "定理 2.1（Fourier 反演公式）"
    设 $f\in\mathfrak F$。则对一切 $x\in\mathbb R$，

    $$f(x)=\int_{-\infty}^{\infty}\hat f(\xi)\mathrm e^{2\pi\mathrm i x\xi}\,d\xi.$$

??? note "证明"
    **要证**：上式对一切 $x\in\mathbb R$ 成立。

    **已知**：取 $a>b>0$ 使 $f\in\mathfrak F_a$；定理 1.1；$\int_0^\infty \mathrm e^{-(\alpha+\mathrm i\beta)\xi}\,d\xi=1/(\alpha+\mathrm i\beta)$（$\alpha>0$）。

    **第一步**：对 $\xi>0$ 用定理 1.1 的围道下移 $b$，得 $\hat f(\xi)=\int_{\mathbb R}f(u-\mathrm ib)\mathrm e^{-2\pi\mathrm i(u-\mathrm ib)\xi}\,du$。由 $|\hat f(\xi)|\le B\mathrm e^{-2\pi b\xi}$，交换积分次序合法，并利用已知积分公式得

    $$\int_0^\infty\hat f(\xi)\mathrm e^{2\pi\mathrm i x\xi}\,d\xi=\frac{1}{2\pi\mathrm i}\int_{L_1}\frac{f(\zeta)}{\zeta-x}\,d\zeta,\qquad L_1=\{u-\mathrm ib:u\in\mathbb R\}.$$

    **第二步**：对 $\xi<0$ 把围道上移 $b$，同法得 $\int_{-\infty}^0\hat f(\xi)\mathrm e^{2\pi\mathrm i x\xi}\,d\xi=-\frac{1}{2\pi\mathrm i}\int_{L_2}\frac{f(\zeta)}{\zeta-x}\,d\zeta$，其中 $L_2=\{u+\mathrm ib:u\in\mathbb R\}$。

    **第三步**：$L_1$、$L_2$ 与两条竖边围成矩形，内部只有单极点 $\zeta=x$，残数为 $f(x)$。由 $f$ 的适度衰减，竖边积分当 $R\to\infty$ 时趋于零，于是

    $$f(x)=\frac{1}{2\pi\mathrm i}\left(\int_{L_1}-\int_{L_2}\right)\frac{f(\zeta)}{\zeta-x}\,d\zeta.$$

    **结论**：代入第一、二步即得反演公式。$\square$

!!! abstract "定理 2.2（Poisson 求和公式）"
    设 $f\in\mathfrak F$。则

    $$\sum_{n\in\mathbb Z}f(n)=\sum_{n\in\mathbb Z}\hat f(n).$$

??? note "证明"
    **要证**：上述两个级数绝对收敛且相等。

    **已知**：取 $a>b>0$ 使 $f\in\mathfrak F_a$；定理 1.1；残数定理。

    **第一步**：$g(z)=f(z)/(\mathrm e^{2\pi\mathrm iz}-1)$ 在整数 $n$ 处有单极点，残数为 $f(n)/(2\pi\mathrm i)$。取顶点为 $\pm N\pm\mathrm ib$ 的矩形 $\gamma_N$（$N$ 取半整数），由残数定理

    $$\sum_{|n|\le N}f(n)=\int_{\gamma_N}\frac{f(z)}{\mathrm e^{2\pi\mathrm iz}-1}\,dz.$$

    竖边上 $|f|\le A/(1+N^2)$，且 $|\mathrm e^{2\pi\mathrm iz}-1|$ 有与 $N$ 无关的正下界，故竖边积分随 $N\to\infty$ 趋于零。

    **第二步**：记 $L_1=\mathbb R-\mathrm ib$、$L_2=\mathbb R+\mathrm ib$。在 $L_1$ 上 $|\mathrm e^{2\pi\mathrm iz}|=\mathrm e^{2\pi b}>1$，故 $\frac{1}{\mathrm e^{2\pi\mathrm iz}-1}=\sum_{m=1}^{\infty}\mathrm e^{-2\pi\mathrm imz}$；在 $L_2$ 上 $|\mathrm e^{2\pi\mathrm iz}|=\mathrm e^{-2\pi b}<1$，故 $\frac{1}{\mathrm e^{2\pi\mathrm iz}-1}=-\sum_{m=0}^{\infty}\mathrm e^{2\pi\mathrm imz}$。

    **第三步**：把水平边上的积分移回实轴。由定理 1.1 的围道移动，$\int_{L_1}f(z)\mathrm e^{-2\pi\mathrm imz}\,dz=\hat f(m)$（$m\ge1$），$\int_{L_2}f(z)\mathrm e^{2\pi\mathrm imz}\,dz=\hat f(-m)$（$m\ge0$）。令 $N\to\infty$ 得

    $$\sum_{n\in\mathbb Z}f(n)=\sum_{m\ge1}\hat f(m)+\sum_{m\ge0}\hat f(-m)=\sum_{n\in\mathbb Z}\hat f(n).$$

    **结论**：求和公式成立。$\square$

!!! abstract "推论 2.1（Theta 变换律）"
    设 $t>0$，$a\in\mathbb R$。则

    $$\sum_{n\in\mathbb Z}\mathrm e^{-\pi t(n+a)^2}=\sum_{n\in\mathbb Z}t^{-1/2}\mathrm e^{-\pi n^2/t}\mathrm e^{2\pi\mathrm i na}.$$

    特别地，令 $\vartheta(t)=\sum_{n\in\mathbb Z}\mathrm e^{-\pi n^2t}$，则 $\vartheta(t)=t^{-1/2}\vartheta(1/t)$。

??? note "推导"
    **要证**：上面两式成立。

    **已知**：定理 2.2；$\int_{\mathbb R}\mathrm e^{-\pi u^2}\,du=1$。

    **第一步**：令 $f(x)=\mathrm e^{-\pi t(x+a)^2}$。对 $\eta\in\mathbb R$ 配方并平移围道：

    $$\int_{\mathbb R}\mathrm e^{-\pi v^2}\mathrm e^{-2\pi\mathrm i v\eta}\,dv=\mathrm e^{-\pi\eta^2}\int_{\mathbb R}\mathrm e^{-\pi(v+\mathrm i\eta)^2}\,dv=\mathrm e^{-\pi\eta^2},$$

    平移由 $\mathrm e^{-\pi v^2}$ 在水平带中的一致衰减保证。代换 $v=\sqrt t\,u$ 得 $\hat f(\xi)=t^{-1/2}\mathrm e^{-\pi\xi^2/t}\mathrm e^{2\pi\mathrm ia\xi}$；又 $f$ 是整函数且在实轴上二次衰减，故 $f\in\mathfrak F$。

    **第二步**：对 $f$ 用定理 2.2 即得第一式。

    **第三步**：取 $a=0$，左端为 $\vartheta(t)$，右端为 $t^{-1/2}\vartheta(1/t)$。

    **结论**：两式成立。$\square$

## 3. Paley–Wiener 定理

定理 1.1 反过来问：$\hat f$ 的指数衰减能否迫使 $f$ 全纯延拓？若 $\hat f$ 在 $[-M,M]$ 外为零，结论加强为整函数。证明的关键是把 $|z|$ 型增长压成 $|y|$ 型增长，再沿频率方向移动围道消去高频。

!!! abstract "定理 3.1（指数衰减的逆命题）"
    设 $f$ 连续且适度衰减，$\hat f(\xi)=O(\mathrm e^{-2\pi a|\xi|})$（$|\xi|\to\infty$，$a>0$）。则对任意 $0<b<a$，$f$ 可全纯延拓到 $S_b$。

??? note "证明"
    **要证**：对任意 $0<b<a$，存在 $S_b$ 上的全纯函数 $F$ 使 $F(x)=f(x)$（$x\in\mathbb R$）。

    **已知**：$|\hat f(\xi)|\le A\mathrm e^{-2\pi a|\xi|}$；事实 2.1；Weierstrass 定理。

    **第一步**：令 $F(z)=\int_{-\infty}^{\infty}\hat f(\xi)\mathrm e^{2\pi\mathrm i\xi z}\,d\xi$。当 $z=x+\mathrm iy\in S_b$ 时 $|\mathrm e^{2\pi\mathrm i\xi z}|=\mathrm e^{-2\pi\xi y}\le \mathrm e^{2\pi b|\xi|}$，故被积函数由 $A\mathrm e^{-2\pi(a-b)|\xi|}$ 控制，积分在 $S_b$ 上一致收敛。取 $f_n(z)=\int_{-n}^{n}\hat f(\xi)\mathrm e^{2\pi\mathrm i\xi z}\,d\xi$，由 Weierstrass 定理 $F$ 在 $S_b$ 上全纯。

    **第二步**：对 $x\in\mathbb R$，事实 2.1 给出 $F(x)=f(x)$。

    **结论**：$F$ 是 $f$ 到 $S_b$ 的全纯延拓。$\square$

!!! abstract "定理 3.2（Phragmén–Lindelöf 原理）"
    设 $F$ 在扇形 $S=\{x+\mathrm iy:x>|y|\}$ 内全纯、在闭包上连续，在 $\partial S$ 上 $|F|\le1$，且存在 $C,c>0$ 使 $|F(z)|\le C\mathrm e^{c|z|}$（$z\in S$）。则 $|F(z)|\le1$（$z\in S$）。

??? note "证明"
    **要证**：在所述条件下 $|F(z)|\le1$ 对一切 $z\in S$ 成立。

    **已知**：$F$ 在 $S$ 内全纯、在闭包上连续；$|F|\le1$ 于 $\partial S$；$|F(z)|\le C\mathrm e^{c|z|}$；最大模原理。

    **第一步**：取 $z^{3/2}$ 在 $S$ 上的主值。对 $z=r\mathrm e^{\mathrm i\theta}\in S$ 有 $|\theta|<\pi/4$，故 $|3\theta/2|<3\pi/8$，故 $\operatorname{Re}z^{3/2}\ge c_0r^{3/2}$，其中 $c_0=\cos(3\pi/8)>0$。

    **第二步**：令 $F_\varepsilon(z)=F(z)\mathrm e^{-\varepsilon z^{3/2}}$（$\varepsilon>0$）。则 $|F_\varepsilon(z)|\le C\mathrm e^{cr-\varepsilon c_0r^{3/2}}\to0$（$r\to\infty$），且在 $\partial S$ 上 $|F_\varepsilon|\le1$。

    **第三步**：对固定 $\varepsilon$，在截断扇形 $S\cap\{\rho\le|z|\le R\}$ 上用最大模原理。两条射线上 $|F_\varepsilon|\le1$；$R$ 充分大时外弧上 $|F_\varepsilon|\le1$；$\rho\to0$ 时内弧上 $|F_\varepsilon|\to|F(0)|\le1$。故 $|F_\varepsilon|\le1$。先令 $R\to\infty$，再令 $\rho\to0$，最后令 $\varepsilon\to0$，得 $|F|\le1$（$z\in S$）。

    **结论**：原理成立。$\square$

!!! abstract "定理 3.3（Paley–Wiener 定理）"
    设 $f$ 是 $\mathbb R$ 上的连续适度衰减函数，$M>0$。则 $f$ 可延拓为整函数且存在 $A>0$ 使

    $$|f(z)|\le A\mathrm e^{2\pi M|z|}\qquad(z\in\mathbb C)$$

    的充分必要条件是 $\hat f(\xi)=0$ 对 $|\xi|>M$ 成立。

??? note "证明"
    **要证**：上述两条件等价。

    **已知**：事实 2.1；定理 3.2；Cauchy 定理；控制收敛定理。

    **第一步（充分性）**：若 $\hat f(\xi)=0$ 对 $|\xi|>M$ 成立，令 $g(z)=\int_{-M}^{M}\hat f(\xi)\mathrm e^{2\pi\mathrm i\xi z}\,d\xi$。则 $g$ 为整函数，且对 $z=x+\mathrm iy$，

    $$|g(z)|\le\int_{-M}^{M}|\hat f(\xi)|\mathrm e^{-2\pi\xi y}\,d\xi\le A\mathrm e^{2\pi M|y|}\le A\mathrm e^{2\pi M|z|}.$$

    在实轴上由事实 2.1 得 $g(x)=f(x)$，故 $g$ 是 $f$ 的整函数延拓。

    **第二步（把 $|z|$ 增长压成 $|y|$ 增长）**：设 $f$ 整且 $|f(z)|\le A\mathrm e^{2\pi M|z|}$。取 $A_1\ge\max(A,\sup_{x\in\mathbb R}|f(x)|)$，则 $|f(x)|\le A_1$。上半平面取 $F(z)=f(z)\mathrm e^{2\pi\mathrm iMz}$，下半平面取 $F(z)=f(z)\mathrm e^{-2\pi\mathrm iMz}$；在每个象限的两条边界射线上 $|F|\le A_1$，且 $|F(z)|\le A_1\mathrm e^{4\pi M|z|}$。把象限旋转为定理 3.2 的扇形，得 $|F|\le A_1$，从而 $|f(x+\mathrm iy)|\le A_1\mathrm e^{2\pi M|y|}$。

    **第三步（消去高频）**：设 $\xi>M$，令 $f_\varepsilon(z)=f(z)/(1+\mathrm i\varepsilon z)^2$（$0<\varepsilon\le1$）。在闭下半平面 $|1+\mathrm i\varepsilon z|^2\ge1+\varepsilon^2x^2$，故对 $z=x-\mathrm iy$（$y>0$）有 $|f_\varepsilon(z)|\le(A_1\mathrm e^{2\pi My})/(\varepsilon^2(1+x^2))$。把 $\hat f_\varepsilon(\xi)$ 的围道下移 $y$，得

    $$|\hat f_\varepsilon(\xi)|\le C \mathrm e^{2\pi y(M-\xi)}\to0\qquad(y\to\infty),$$

    故 $\hat f_\varepsilon(\xi)=0$。令 $\varepsilon\to0$，由 $|f_\varepsilon(x)|\le|f(x)|$ 与控制收敛得 $\hat f(\xi)=0$。对 $\xi<-M$ 用 $f(z)/(1-\mathrm i\varepsilon z)^2$ 向上移动围道，同理。

    **结论**：结合第一、二、三步，两条件等价。$\square$

## 4. 单边带与上半平面

本节考察单边带情形：$\hat f(\xi)=0$ 对 $\xi<0$ 成立。正频率对应上半平面的指数因子，这一条件等价于 $f$ 有上半平面全纯延拓，也与单位圆盘中 Fourier 级数只出现非负频率的现象平行。

!!! abstract "定理 4.1（单边带与上半平面）"
    设 $f$ 连续适度衰减且 $\hat f$ 也适度衰减。则 $\hat f(\xi)=0$（$\xi<0$）当且仅当 $f$ 可延拓为闭上半平面上的连续有界函数，并在开上半平面全纯。

??? note "证明"
    **要证**：两个条件的等价性。

    **已知**：事实 2.1；$\hat f$ 适度衰减；Cauchy 定理；控制收敛定理。

    **第一步（$\Rightarrow$）**：若 $\hat f$ 在负半轴为零，对 $\operatorname{Im}z\ge0$ 定义 $F(z)=\int_0^\infty\hat f(\xi)\mathrm e^{2\pi\mathrm i\xi z}\,d\xi$。由 $|\mathrm e^{2\pi\mathrm i\xi z}|=\mathrm e^{-2\pi\xi\operatorname{Im}z}\le1$ 与 $\hat f$ 的适度衰减，积分在闭上半平面一致收敛；故 $F$ 在闭上半平面连续、在开上半平面全纯，且 $|F(z)|\le\int_0^\infty|\hat f(\xi)|\,d\xi<\infty$。在实轴上由事实 2.1，$F(x)=f(x)$。

    **第二步（$\Leftarrow$）**：设 $F$ 是 $f$ 的上半平面有界全纯延拓且在闭上半平面连续。对 $\varepsilon,\delta>0$，令 $h_{\varepsilon,\delta}(z)=F(z+\mathrm i\delta)/(1-\mathrm i\varepsilon z)^2$。它在开上半平面全纯（极点 $-\mathrm i/\varepsilon$ 在下半平面），且 $|h_{\varepsilon,\delta}|\le M/(1+\varepsilon^2x^2)$（$\operatorname{Im}z\ge0$），其中 $M=\sup|F|$。

    **第三步**：对 $\xi<0$，把 $\hat h_{\varepsilon,\delta}(\xi)$ 的围道上移到高度 $Y$。$h_{\varepsilon,\delta}$ 在开上半平面全纯、在闭上半平面连续，且 $|\mathrm e^{-2\pi\mathrm iz\xi}|=\mathrm e^{2\pi\xi Y}\to0$（$Y\to\infty$），故 $\hat h_{\varepsilon,\delta}(\xi)=0$。由 $F$ 有界与 $f$ 的适度衰减，控制收敛对 $\delta\to0$ 与 $\varepsilon\to0$ 都适用，故 $\hat f(\xi)=0$（$\xi<0$）。

    **结论**：等价性成立。$\square$

## 例题

!!! example "例 5.1"
    求 Poisson 核 $P_y(x)=\frac{1}{\pi}\frac{y}{x^2+y^2}$（$y>0$）的 Fourier 变换。

??? note "解答"
    $P_y(z)=\frac{1}{\pi}\frac{y}{(z-\mathrm iy)(z+\mathrm iy)}$ 在上、下半平面各有单极点 $\pm\mathrm iy$。对 $\xi>0$ 向下闭合，只有 $z=-\mathrm iy$，其残数为 $\mathrm i/(2\pi)$，故

    $$\hat P_y(\xi)=-2\pi\mathrm i\cdot\frac{\mathrm i}{2\pi}\mathrm e^{-2\pi\mathrm i(-\mathrm iy)\xi}=\mathrm e^{-2\pi y\xi}.$$

    对 $\xi<0$ 向上闭合，得 $\mathrm e^{2\pi y\xi}$。合并即 $\hat P_y(\xi)=\mathrm e^{-2\pi y|\xi|}$；$\xi=0$ 由连续延拓成立。

!!! example "例 5.2"
    设 $f$ 连续适度衰减，$\hat f(\xi)=O(\mathrm e^{-2\pi a|\xi|})$（$a>0$），且 $f$ 在某个非空开区间上为零。证明 $f\equiv0$。

??? note "解答"
    由定理 3.1，$f$ 可全纯延拓到某个带域 $S_b$（$0<b<a$）。该延拓在 $S_b$ 内的一段非空开区间上为零，由唯一性定理它在 $S_b$ 上恒为零；特别地 $f$ 在实轴上为零。

## 习题

1. 用 Poisson 求和公式计算 $\sum_{n\in\mathbb Z}\frac{1}{n^2+a^2}$（$a>0$）。
2. 设 $f\in\mathfrak F_a$。证明 $f'\in\mathfrak F_b$（$0<b<a$），且 $\widehat{f'}(\xi)=2\pi\mathrm i\xi\hat f(\xi)$。

??? note "习题答案"
    **1.** 由例 5.1，$\hat P_a(\xi)=\mathrm e^{-2\pi a|\xi|}$。对 $P_a$ 用 Poisson 求和公式：

    $$\sum_{n\in\mathbb Z}\frac{1}{\pi}\frac{a}{n^2+a^2}=\sum_{n\in\mathbb Z}\mathrm e^{-2\pi a|n|}=1+2\sum_{n\ge1}\mathrm e^{-2\pi an}=\coth(\pi a).$$

    故 $\sum_{n\in\mathbb Z}\frac{1}{n^2+a^2}=\frac{\pi}{a}\coth(\pi a)$。

    **2.** 由 Cauchy 导数估计，$f'$ 在 $S_b$ 上全纯；且 $f'$ 在每个水平线上仍有 $x^{-2}$ 衰减，故 $f'\in\mathfrak F_b$。对积分分部积分，边界项由衰减消失，得 $\widehat{f'}(\xi)=2\pi\mathrm i\xi\hat f(\xi)$。

## 相关页面

- 先修：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[全纯函数的积分表示](cauchy-integral.md)、[Taylor 展开、辐角原理与最大模](taylor.md)、[Laurent 展开与残数定理](laurent-residue.md)
- 后续：[Gamma 函数与 Riemann Zeta 函数](gamma-zeta.md)、[椭圆函数与 Theta 函数](elliptic-theta.md)、[Zeta 函数的零点与素数定理](prime-number-theorem.md)
- 对照：[调和函数与多复变](harmonic.md)、[拉普拉斯变换](../math-physics/laplace-transform.md)
- 返回：[复变函数目录](index.md)
