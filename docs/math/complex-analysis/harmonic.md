# 调和函数与多复变

调和函数是 Laplace 方程的解，也是全纯函数的实部与虚部；平均值公式和极值原理把这种全纯性与边值问题联系起来。进入多个复变数后，全纯函数的零点、积分表示和自同构都出现本质变化，其中 Hartogs 现象与 Poincaré 定理最能说明单复变与多复变的差别。

!!! tip "前置与后续"
    前置：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[全纯函数的积分表示](cauchy-integral.md)、[Taylor 展开、辐角原理与最大模](taylor.md)与[共形映射与 Riemann 映射定理](conformal.md)。后续：[多复变函数浅引](several-complex-variables.md) 给出多复变专题的详细展开，[Fourier 变换与 Paley–Wiener 定理](fourier-transform.md) 延续 Poisson 积分与边值观点；本页的 Poisson 积分也可与[全纯开拓与整函数构造](continuation.md)中的对称原理互为对照。

!!! info "页面分工"
    本页以调和函数、Dirichlet 问题与次调和函数为前半主线，第 4–6 节对多复变作 $\mathbb C^n$ 框架下的一般表述；[多复变函数浅引](several-complex-variables.md)是课程的多复变专题详页，以 $\mathbb C^2$ 为框架给出更细的证明、例题与习题。两页在多复变部分重叠，初读可先看本页第 1–3 节的调和函数，再由[多复变函数浅引](several-complex-variables.md)展开第 4–6 节的内容。

## 1. 平均值公式与极值原理

调和函数满足二阶偏微分方程，因此比全纯函数更难直接操作；但全纯函数的 Cauchy 积分公式立刻给出它在圆周上的平均值。这个平均值公式既是极值原理的来源，也是后面求解 Dirichlet 问题的出发点。

!!! abstract "定义 1.1（调和函数）"
    设 $D\subset\mathbb C$ 为域，$u\in C^2(D)$ 为实值函数。若 $\Delta u=u_{xx}+u_{yy}=0$，则称 $u$ 为 $D$ 上的**调和函数**。
    全纯函数 $f=u+\mathrm iv$ 的实部与虚部都是调和函数；在单连通域上，每个调和函数都是某个全纯函数的实部。

!!! abstract "定理 1.1（平均值公式）"
    设 $u$ 在圆盘 $B(a,R)$ 中调和，$0<r<R$（若 $u$ 在闭圆盘上连续，则 $r=R$ 也成立），则

    $$u(a)=\frac{1}{2\pi}\int_0^{2\pi}u(a+re^{\mathrm i\theta})\,d\theta.$$

??? note "证明"
    **要证**：对任意 $0<r<R$，有 $u(a)=\frac1{2\pi}\int_0^{2\pi}u(a+re^{\mathrm i\theta})\,d\theta$。
    **已知**：定义 1.1；单连通圆盘上存在全纯函数 $f$ 使 $u=\operatorname{Re}f$；全纯函数的 Cauchy 积分公式。
    **第一步**：对 $f$ 在圆盘 $|z-a|\le r$ 上用 Cauchy 积分公式，得 $f(a)=\frac1{2\pi}\int_0^{2\pi}f(a+re^{\mathrm i\theta})\,d\theta$。
    **第二步**：对上式两端取实部，左边为 $u(a)$，右边为 $\frac1{2\pi}\int_0^{2\pi}u(a+re^{\mathrm i\theta})\,d\theta$。
    **结论**：平均值公式成立。$\square$

!!! abstract "定理 1.2（最大值与最小值原理）"
    设 $u$ 是域 $D$ 上的非常数调和函数，则 $u$ 在 $D$ 中不能在内点取得最大值，也不能在内点取得最小值。

??? note "证明"
    **要证**：非常数调和函数在域的内点既不能取到最大值也不能取到最小值。
    **已知**：定义 1.1、定理 1.1；$u$ 连续；域 $D$ 连通。
    **第一步**：若 $u(a)=M=\max_Du$，由平均值公式，任意小圆周上的平均值都等于 $M$；若该圆周上有某段弧使 $u<M$，连续性使这段弧上的积分贡献严格小于 $M$，与平均值公式矛盾。故 $u$ 在 $a$ 的某个邻域内恒等于 $M$。
    **第二步**：令 $E=\{z\in D:u(z)=M\}$。$E$ 非空且由连续性为闭集，第一步又说明 $E$ 为开集；由 $D$ 连通得 $E=D$，这与 $u$ 非常数矛盾，故最大值不能在内部取得。对 $-u$ 重复上述论证得最小值也不能在内部取得。
    **结论**：定理成立。$\square$

!!! abstract "推论 1.1（边界形式）"
    设 $u$ 在有界域 $D$ 内调和、在 $\overline D$ 上连续，则 $u$ 的最大值与最小值都在 $\partial D$ 上取得；若 $u$ 在 $\partial D$ 上为常数，则 $u$ 在 $D$ 上为常数。

## 2. Dirichlet 问题：圆盘与上半平面

调和函数由边界值唯一决定这一事实，引出了最经典的边值问题。圆盘上可以用 Poisson 核把边值直接积分出来；上半平面则通过 Möbius 变换化归到圆盘。

!!! abstract "定义 2.1（Dirichlet 问题与 Poisson 核）"
    给定圆周上的逐段连续函数 $u$，求圆盘内的有界调和函数 $U$，使 $U$ 在 $u$ 的连续点处趋于 $u$，称为**Dirichlet 问题**。圆盘 $B(0,R)$ 的 **Poisson 核**为

    $$P(a,Re^{\mathrm i\phi})=\frac{1}{2\pi}\frac{R^2-|a|^2}{|Re^{\mathrm i\phi}-a|^2}.$$

    它满足 $P>0$、$\int_0^{2\pi}P(a,Re^{\mathrm i\phi})\,d\phi=1$，且 $P(\cdot,Re^{\mathrm i\phi})$ 在 $B(0,R)$ 内调和。

!!! abstract "定理 2.1（Poisson 积分公式）"
    若 $u$ 在 $B(0,R)$ 中调和、在闭圆盘上连续，则对 $a\in B(0,R)$，

    $$u(a)=\int_0^{2\pi}P(a,Re^{\mathrm i\phi})u(Re^{\mathrm i\phi})\,d\phi.$$

    若 $u$ 在上半平面有界调和、在实轴上连续且在 $\pm\infty$ 处有有限极限，则对 $z_0=x_0+\mathrm iy_0$（$y_0>0$），

    $$u(z_0)=\frac1\pi\int_{-\infty}^{\infty}\frac{y_0}{(t-x_0)^2+y_0^2}\,u(t)\,dt.$$

??? note "证明"
    **要证**：上述圆盘与上半平面的 Poisson 积分公式。
    **已知**：定理 1.1；圆盘自同构 $\varphi_a(z)=\frac{R^2(z-a)}{R^2-\bar az}$；映射 $\psi(z)=\frac{z-z_0}{z-\bar z_0}$ 将上半平面映为单位圆盘、将实轴映为圆周。
    **第一步**：令 $U=u\circ\varphi_a^{-1}$，则 $U$ 在圆盘内调和且 $U(0)=u(a)$。对 $U$ 用平均值公式，并作变量代换：写 $\varphi_a(Re^{\mathrm i\phi})=Re^{\mathrm i\theta}$，由 $\varphi_a$ 把圆周映为圆周且 $d\theta=\frac{R^2-|a|^2}{|Re^{\mathrm i\phi}-a|^2}\,d\phi$，代入即得圆盘公式。
    **第二步**：令 $V(w)=u(\psi^{-1}(w))$，则 $V$ 在单位圆盘内调和且 $V(0)=u(z_0)$。对 $V$ 用平均值公式，令 $w=e^{\mathrm i\theta}=\frac{t-z_0}{t-\bar z_0}$（$t\in\mathbb R$），由 $d\theta=\frac{2y_0}{(t-x_0)^2+y_0^2}\,dt$ 代入，得到上半平面的积分公式。
    **结论**：两个公式均成立。$\square$

!!! abstract "定理 2.2（圆盘上的 Dirichlet 问题）"
    若 $\varphi$ 是圆周 $|z|=R$ 上的连续函数，则 $U=P[\varphi]$ 是 $B(0,R)$ 中调和、在闭圆盘上连续且以 $\varphi$ 为边值的函数；在有界调和函数类中这个解唯一。对逐段连续边值，结论在边值的连续点处仍成立。

!!! abstract "定理 2.3（带状域上的 Dirichlet 问题）"
    设 $\Omega=\{z\in\mathbb C:0<\operatorname{Im}z<1\}$，$f_0,f_1$ 是 $\mathbb R$ 上连续且在无穷远趋于 $0$ 的函数。则 $\Omega$ 内存在唯一有界调和函数 $u$，使 $u(x,0^+)=f_0(x)$、$u(x,1^-)=f_1(x)$，且

    $$u(x,y)=\frac{\sin\pi y}{2}\left[\int_{-\infty}^{\infty}\frac{f_0(x-t)}{\cosh\pi t-\cos\pi y}\,dt+\int_{-\infty}^{\infty}\frac{f_1(x-t)}{\cosh\pi t+\cos\pi y}\,dt\right].$$

??? note "证明"
    **要证**：上述带状域 Dirichlet 问题有唯一有界解，且解由所示卷积公式给出。
    **已知**：圆盘上的 Poisson 公式与有界调和函数的最大模原理；映射 $G(z)=\dfrac{i-e^{\pi z}}{i+e^{\pi z}}$ 把 $\Omega$ 共形映到单位圆盘，并把 $y=0$ 与 $y=1$ 两条边界分别映到圆周的上、下半圆；全纯映射与调和函数的复合仍调和。
    **第一步（化归到圆盘）**：把边界数据经 $G$ 搬到圆周上，在圆周与实轴、直线 $\operatorname{Im}z=1$ 对应的两个连接点处补 $0$，得到圆周上的连续函数 $\varphi$。由圆盘上的 Dirichlet 问题，存在唯一有界调和函数 $U$ 以 $\varphi$ 为边值。
    **第二步（拉回）**：令 $u(z)=U(G(z))$。由于 $G$ 全纯，$u$ 在 $\Omega$ 内调和；$U(P)$ 的边界值与 $f_0,f_1$ 一致，故 $u$ 在两条边界上分别趋于 $f_0,f_1$；两解之差为有界调和函数且在边界上为零，由最大模原理为零，故唯一。
    **第三步（计算核）**：把圆盘的 Poisson 积分经 $w=G(z)$ 换元到 $\Omega$。直接计算 $re^{i\theta}=G(x+iy)$ 后，圆盘 Poisson 核在两条边界的贡献分别化为 $\dfrac{\sin\pi y}{2}\dfrac{1}{\cosh\pi t\mp\cos\pi y}$，相加即得所示公式。
    **结论**：定理成立。$\square$

## 3. 次调和函数

如果把“等于圆周平均”放宽为“不超过圆周平均”，就得到比调和函数更宽的一类函数；它保留了极值原理，并且与全纯函数的模直接相关。

!!! abstract "定义 3.1（次调和函数）"
    设 $u:D\to\mathbb R\cup\{-\infty\}$，$u\not\equiv-\infty$，且 $u$ 上半连续（即 $\limsup_{z\to a}u(z)\le u(a)$）。若对任意满足 $\overline{B}(a,r)\subset D$ 的闭圆盘，

    $$u(a)\le\frac1{2\pi}\int_0^{2\pi}u(a+re^{\mathrm i\theta})\,d\theta,$$

    则称 $u$ 为 $D$ 上的**次调和函数**。

!!! abstract "定理 3.1（次调和函数的极值原理）"
    设 $u$ 是域 $D$ 上的次调和函数。若 $u$ 在 $D$ 的内点达到最大值，则 $u$ 在 $D$ 上恒等于该最大值。

??? note "证明"
    **要证**：若次调和函数 $u$ 在内点 $a$ 取得最大值 $M$，则 $u\equiv M$。
    **已知**：定义 3.1 的上半连续性与均值不等式；$D$ 连通。
    **第一步**：若 $a$ 的任意邻域内都有点使 $u<M$，取 $z_n\to a$ 使 $u(z_n)<M$，并令 $r_n=|z_n-a|$。由上半连续性集合 $\{u<M\}$ 为开集，故在圆周 $|z-a|=r_n$ 上有一段弧使 $u<M$；均值不等式给出 $M=u(a)<M$，矛盾。因此 $u$ 在 $a$ 的某邻域内恒等于 $M$。
    **第二步**：集合 $E=\{z\in D:u(z)=M\}$ 非空，且由上半连续性为闭集；第一步表明 $E$ 中每点都有邻域含于 $E$，所以 $E$ 为开集。由 $D$ 连通，$E=D$。
    **结论**：$u$ 恒等于 $M$。$\square$

!!! abstract "定理 3.2（$C^2$ 判别法）"
    设 $u\in C^2(D)$ 为实值函数，则 $u$ 在 $D$ 上次调的充分必要条件是 $\Delta u\ge0$ 在 $D$ 上处处成立。

??? note "证明"
    **要证**：$u\in C^2(D)$ 次调和当且仅当 $\Delta u\ge0$。
    **已知**：定义 3.1；调和函数的平均值展开式 $\frac1{2\pi}\int_0^{2\pi}u(a+re^{\mathrm i\theta})\,d\theta=u(a)+\frac{r^2}{4}\Delta u(a)+o(r^2)$。
    **第一步**（$\Leftarrow$）：若 $\Delta u\ge0$，任取 $G\Subset D$ 及其上调和函数 $h$。令 $v=u-h$，则 $\Delta v\ge0$；对任意 $\varepsilon>0$，$v_\varepsilon=v+\varepsilon|z|^2$ 满足 $\Delta v_\varepsilon>0$，故其最大值只能取在边界上。若 $u\le h$ 在 $\partial G$ 上成立，则 $v_\varepsilon\le\varepsilon\sup_{G}|z|^2$ 于 $\partial G$，令 $\varepsilon\to0$ 得 $u\le h$ 在 $G$ 内成立，这正是次调和函数的比较刻画。
    **第二步**（$\Rightarrow$）：若 $\Delta u(a)<0$，由连续性存在 $a$ 的邻域使 $\Delta u<0$。取充分小的 $r$，平均值展开式给出 $\frac1{2\pi}\int_0^{2\pi}u(a+re^{\mathrm i\theta})\,d\theta<u(a)$，与定义 3.1 的均值不等式矛盾。故 $\Delta u\ge0$。
    **结论**：判别法成立。$\square$

!!! abstract "性质 3.1（次调和函数的基本性质）"
    调和函数是次调和的；有限个次调和函数之和、递增凸函数与次调和函数的复合仍次调和；一列次调和函数的上确界若不恒为 $+\infty$ 且上半连续，则仍次调和。若 $f\in H(D)$ 不恒为零，则 $\log|f|$ 与 $|f|^p$（$0<p<1$）在 $D$ 上次调；对连续实值函数，次调和性等价于：对每个 $G\Subset D$ 及在 $\overline G$ 连续、$G$ 内调和的 $h$，由 $u\le h$ 在 $\partial G$ 上可推出 $u\le h$ 在 $G$ 上。圆盘上次调和函数的 $m(r)=\frac1{2\pi}\int_0^{2\pi}u(re^{\mathrm i\theta})\,d\theta$ 关于 $r$ 单调不减。

## 4. 多复变全纯函数与 Cauchy 积分公式

在 $\mathbb C^n$ 中，全纯性可以按每个变量分别定义；多圆柱上的 Cauchy 积分公式与幂级数展开仍然成立，但积分只沿特征边界进行，这是多复变与单复变的重要差别。

!!! abstract "定义 4.1（多圆柱、单位球与全纯函数）"
    对 $a\in\mathbb C^n$、$r_j>0$，称 $P(a,r)=\{z\in\mathbb C^n:|z_j-a_j|<r_j\}$ 为**多圆柱**；$U^n=P(0,(1,\dots,1))$ 为**单位多圆柱**，$B^n=\{z:\sum_{j=1}^n|z_j|^2<1\}$ 为**单位球**。
    域 $\Omega\subset\mathbb C^n$ 上的函数 $f$ 称为**全纯函数**，如果对每点 $a\in\Omega$ 存在 $P(a,\rho)\subset\Omega$ 及收敛多重幂级数 $\sum_{\alpha\in\mathbb N^n}c_\alpha(z-a)^\alpha$ 使 $f(z)=\sum_\alpha c_\alpha(z-a)^\alpha$ 在 $P(a,\rho)$ 中成立（$\alpha\in\mathbb N^n$，$(z-a)^\alpha=\prod_{j=1}^n(z_j-a_j)^{\alpha_j}$）；记 $H(\Omega)$ 为全纯函数全体。

!!! abstract "定理 4.1（多圆柱上的 Cauchy 积分公式）"
    设 $P(a,r)\Subset\Omega$，$f\in H(\Omega)$。则对任意 $z\in P(a,r)$，

    $$f(z)=\frac{1}{(2\pi\mathrm i)^n}\int_{|\zeta_1-a_1|=r_1}\cdots\int_{|\zeta_n-a_n|=r_n}\frac{f(\zeta_1,\dots,\zeta_n)\,d\zeta_1\cdots d\zeta_n}{(\zeta_1-z_1)\cdots(\zeta_n-z_n)}.$$

    积分只取在特征边界 $\partial_0P=\{\zeta:|\zeta_j-a_j|=r_j\}$ 上。

??? note "证明"
    **要证**：上式对 $\Omega$ 内多圆柱中的 $z$ 成立。
    **已知**：单复变数的 Cauchy 积分公式；固定其余变量时，全纯函数对每个变量分别全纯。
    **第一步**：固定 $\zeta_2,\dots,\zeta_n$ 在相应圆周上，则 $\zeta_1\mapsto f(\zeta_1,\zeta_2,\dots,\zeta_n)$ 在 $|z_1-a_1|\le r_1$ 上全纯，故对 $|z_1-a_1|<r_1$ 有 $f(z_1,\zeta_2,\dots,\zeta_n)=\frac{1}{2\pi\mathrm i}\int_{|\zeta_1-a_1|=r_1}\frac{f(\zeta_1,\zeta_2,\dots,\zeta_n)}{\zeta_1-z_1}\,d\zeta_1$。
    **第二步**：固定 $z_1$，对 $z_2,\dots,z_n$ 用归纳假设；把第一步的表达式代入所得的多重积分，交换积分次序即得结论。
    **结论**：Cauchy 积分公式成立。$\square$

把 $\frac{1}{\zeta_j-z_j}$ 展开成几何级数并代入上式，可得 $f$ 在 $P(a,r)$ 内的幂级数展开与 Cauchy 估计（$r^\alpha=r_1^{\alpha_1}\cdots r_n^{\alpha_n}$）

$$|(D^\alpha f)(a)|\le \frac{\alpha!\,M}{r^\alpha},\qquad M=\max_{\partial_0P}|f|,\quad D^\alpha f=\frac{\partial^{|\alpha|}f}{\partial z_1^{\alpha_1}\cdots\partial z_n^{\alpha_n}}.$$

固定其余变量时每个变量全纯，因而满足 Cauchy–Riemann 方程 $\partial f/\partial\bar z_j=0$；反过来，Hartogs 定理表明分别全纯即全纯。内闭一致收敛的全纯函数列极限仍全纯（Weierstrass 定理）。

## 5. Reinhardt 域上的展开与 Hartogs 现象

在对坐标旋转不变的域上，全纯函数可以按全部整数次幂展开；一旦域在每个坐标方向都碰到坐标超平面，负次幂项就被迫消失，于是出现单复变中不可能发生的全纯开拓现象。

!!! abstract "定义 5.1（Reinhardt 域）"
    若域 $\Omega\subset\mathbb C^n$ 满足：$(z_1,\dots,z_n)\in\Omega$ 与 $\theta_1,\dots,\theta_n\in\mathbb R$ 推出 $(e^{\mathrm i\theta_1}z_1,\dots,e^{\mathrm i\theta_n}z_n)\in\Omega$，则称 $\Omega$ 为 **Reinhardt 域**。

!!! abstract "定理 5.1（Reinhardt 域上的 Laurent 展开）"
    设 $\Omega$ 是 Reinhardt 域，$f\in H(\Omega)$，则 $f$ 有唯一的 Laurent 展开

    $$f(z)=\sum_{\alpha\in\mathbb Z^n}a_\alpha z^\alpha,\qquad z^\alpha=z_1^{\alpha_1}\cdots z_n^{\alpha_n},$$

    它在 $\Omega$ 中内闭一致收敛。

??? note "证明"
    **要证**：展开式存在、内闭一致收敛且系数唯一。
    **已知**：单变量 Laurent 定理；$\Omega$ 为连通 Reinhardt 域；Laurent 系数由圆周积分唯一确定。
    **第一步**：任取 $w\in\Omega$。取 $\varepsilon>0$ 使所有满足 $|w_j|-\varepsilon<|z_j|<|w_j|+\varepsilon$ 的点 $z$ 都在 $\Omega$ 中（把各坐标相位旋转到 $w$ 的相位后用 Reinhardt 性）。在该乘积区域（坐标为零时该因子取圆盘）上逐变量用 Laurent 定理或 Taylor 定理，得 $f(z)=\sum_{\alpha\in\mathbb Z^n}a_\alpha(w)z^\alpha$，且在局部一致收敛。
    **第二步**：当 $w'$ 充分接近 $w$ 时，$w'$ 对应的乘积圆环含于前一个圆环，由 Laurent 系数的唯一性得 $a_\alpha(w')=a_\alpha(w)$；因此 $a_\alpha$ 在 $\Omega$ 上局部常值，由连通性为常数 $a_\alpha$。
    **结论**：$f$ 有唯一 Laurent 展开且内闭一致收敛。$\square$

!!! abstract "定理 5.2（Hartogs 开拓定理）"
    设 $\Omega\subset\mathbb C^n$ 是 Reinhardt 域，且对每个 $j$ 都存在 $z\in\Omega$ 使 $z_j=0$。则每个 $f\in H(\Omega)$ 都有幂级数展开 $f(z)=\sum_{\alpha\in\mathbb N^n}a_\alpha z^\alpha$，并可全纯开拓到

    $$\Omega'=\{\lambda\cdot z:z\in\Omega,\ 0\le\lambda_j\le1\}.$$

??? note "证明"
    **要证**：负次幂项全部消失，并且该幂级数给出到 $\Omega'$ 的全纯开拓。
    **已知**：定理 5.1；$\Omega$ 是域；$f$ 在 $\Omega$ 内局部有界。
    **第一步**：设 $\alpha_j<0$。取 $z^0\in\Omega$ 使 $z^0_j=0$ 且其余坐标非零（由 $\Omega$ 为开集可微调得到）。取 $w^{(m)}\to z^0$ 且 $w^{(m)}_j\ne0$。由 Laurent 系数公式对圆周积分估计，$a_\alpha(w^{(m)})^\alpha$ 有界；但 $|(w^{(m)}_j)^{\alpha_j}|\to\infty$，其余因子趋于非零常数，故 $a_\alpha=0$。
    **第二步**：于是 $f(z)=\sum_{\alpha\in\mathbb N^n}a_\alpha z^\alpha$。对 $w=\lambda\cdot z\in\Omega'$，有 $|w_j|\le|z_j|$；由非负次幂级数在 $z$ 处的绝对收敛性，$\sum_\alpha a_\alpha w^\alpha$ 收敛，并由 Abel 引理在 $\Omega'$ 内闭一致收敛，故其和 $F$ 全纯且 $F|_\Omega=f$。
    **结论**：$f$ 全纯开拓到 $\Omega'$。$\square$

取 $n\ge2$、$0<r<R$，环壳 $\Omega=\{z:r^2<|z_1|^2+\cdots+|z_n|^2<R^2\}$ 是 Reinhardt 域，且每个坐标都可取零；由定理 5.2，每个 $f\in H(\Omega)$ 都全纯开拓到 $\Omega'=B(0,R)$。这就是 **Hartogs 现象**：在 $\mathbb C$ 中圆环 $r<|z|<R$ 没有这种性质，因为 $1/z$ 不能越过 $0$ 开拓。

!!! abstract "定义 5.2（全纯域）"
    若域 $\Omega\subset\mathbb C^n$ 不存在更大的域 $\Omega'\supsetneq\Omega$ 使 $H(\Omega)$ 中每个函数都能全纯开拓到 $\Omega'$，则称 $\Omega$ 为**全纯域**。

由 Hartogs 现象，上述环壳不是全纯域；而在 $\mathbb C$ 中每个域都是全纯域（边界点 $a$ 处的 $1/(z-a)$ 不能越过 $a$ 开拓），$\mathbb C^n$ 中的凸域都是全纯域（利用支撑超平面可以构造在边界点处不能全纯开拓的函数），但全纯域不必是凸域。另一个重要推论是：$n>1$ 时非零全纯函数的零点一定不是孤立的（若 $a$ 是孤立零点，则 $1/f$ 在去心球上全纯，由 Hartogs 开拓得到它在 $a$ 处全纯，矛盾）。

## 6. 全纯映射、Cartan 定理与 Poincaré 定理

全纯映射可以把一个域映到另一个域；研究它们的导数、自同构与全纯等价性，能揭示多复变与单复变最本质的差异。事实上，单位球与单位多圆柱不全纯等价，这使 Riemann 映射定理在高维失效。

!!! abstract "定义 6.1（全纯映射与复 Jacobian）"
    若 $F=(f_1,\dots,f_n):\Omega\to\mathbb C^n$ 的每个分量都是全纯函数，则称 $F$ 为**全纯映射**。它在 $z\in\Omega$ 处的导数（复 Jacobian）为

    $$F'(z)=\begin{pmatrix}\frac{\partial f_1}{\partial z_1}&\cdots&\frac{\partial f_1}{\partial z_n}\\ \vdots&&\vdots\\ \frac{\partial f_n}{\partial z_1}&\cdots&\frac{\partial f_n}{\partial z_n}\end{pmatrix},$$

    满足 $F(z+h)-F(z)=F'(z)h+o(|h|)$，且对复合映射 $H=G\circ F$ 有 $H'(z)=G'(F(z))F'(z)$。

!!! abstract "定理 6.1（Cartan 唯一性定理）"
    设 $\Omega\subset\mathbb C^n$ 是有界域，$F:\Omega\to\Omega$ 全纯，$F(0)=0$，$F'(0)=I_n$。则 $F(z)\equiv z$。

??? note "证明"
    **要证**：在所述条件下 $F$ 恒等于恒等映射。
    **已知**：$F$ 全纯；$\Omega$ 有界，设 $\Omega\subset B(0,R)$；$F(0)=0$，$F'(0)=I_n$。
    **第一步**：在原点把 $F$ 展开为齐次多项式之和 $F(z)=z+\sum_{s\ge2}F_s(z)$。设 $m\ge2$ 是使 $F_m\not\equiv0$ 的最小指标，记 $F^k$ 为 $F$ 的 $k$ 次迭代，则 $F^k$ 的 $m$ 次齐次项恰为 $kF_m$。
    **第二步**：$F^k$ 仍把 $\Omega$ 映入 $\Omega$，故 $|F^k|\le R$。取足够小的 $z$ 使闭圆盘 $|w|\le|z|$ 含于 $\Omega$，由 Cauchy 积分公式提取 $m$ 次齐次项得 $kF_m(z)=\frac1{2\pi}\int_0^{2\pi}F^k(e^{\mathrm i\theta}z)e^{-\mathrm im\theta}\,d\theta$。令 $k\to\infty$，右端绝对值不超过 $R$，左端为 $k|F_m(z)|$，故 $F_m(z)=0$。
    **结论**：不存在这样的 $m$，故 $F(z)=z$。$\square$

!!! abstract "定义 6.2（圆型域与双全纯映射）"
    若域 $\Omega\subset\mathbb C^n$ 满足 $z\in\Omega$、$\theta\in\mathbb R$ 推出 $e^{\mathrm i\theta}z\in\Omega$，则称 $\Omega$ 为**圆型域**。若全纯映射 $F$ 有全纯逆映射，则称 $F$ 为**双全纯映射**；存在双全纯映射把 $\Omega_1$ 映为 $\Omega_2$ 时，称它们**全纯等价**。

!!! abstract "定理 6.2（圆型域上的线性化）"
    设 $\Omega_1,\Omega_2\subset\mathbb C^n$ 是含原点的圆型域，$\Omega_1$ 有界。若 $F:\Omega_1\to\Omega_2$ 是双全纯映射且 $F(0)=0$，则 $F$ 是线性映射。

??? note "证明"
    **要证**：双全纯映射 $F$ 在 $F(0)=0$ 时必为线性。
    **已知**：定理 6.1；$F$ 有全纯逆映射 $G$；$\Omega_1,\Omega_2$ 为含原点的圆型域，$\Omega_1$ 有界。
    **第一步**：固定 $\theta\in\mathbb R$，令 $H(z)=G(e^{-\mathrm i\theta}F(e^{\mathrm i\theta}z))$。由圆型性，$H$ 把 $\Omega_1$ 映入 $\Omega_1$；且 $H(0)=0$，$H'(0)=G'(0)e^{-\mathrm i\theta}F'(0)e^{\mathrm i\theta}=I_n$。由定理 6.1，$H(z)=z$，即 $F(e^{\mathrm i\theta}z)=e^{\mathrm i\theta}F(z)$。
    **第二步**：在原点展开 $F(z)=F'(0)z+\sum_{m\ge2}F_m(z)$（$F_m$ 为 $m$ 次齐次项）。将 $z$ 换成 $e^{\mathrm i\theta}z$ 比较各次齐次项，若某个 $F_m\not\equiv0$（$m\ge2$），则需 $e^{\mathrm im\theta}=e^{\mathrm i\theta}$ 对所有 $\theta$ 成立，不可能。故 $F_m=0$，$F(z)=F'(0)z$。
    **结论**：$F$ 是线性映射。$\square$

!!! abstract "定理 6.3（单位球的全纯自同构）"
    记 $\langle z,a\rangle=\sum_{j=1}^nz_j\bar a_j$，并对 $a\ne0$ 令 $P_az=\frac{\langle z,a\rangle}{|a|^2}a$、$Q_az=z-P_az$（$a=0$ 时令 $P_0=0$）。则

    $$\varphi_a(z)=\frac{a-P_az-\sqrt{1-|a|^2}\,Q_az}{1-\langle z,a\rangle}$$

    是 $B^n$ 的全纯自同构，满足 $\varphi_a(0)=a$、$\varphi_a(a)=0$、$\varphi_a^{-1}=\varphi_a$，且

    $$1-|\varphi_a(z)|^2=\frac{(1-|a|^2)(1-|z|^2)}{|1-\langle z,a\rangle|^2}.$$

    $B^n$ 的每个全纯自同构都可唯一写成 $z\mapsto U\varphi_a(z)$（$U$ 为酉矩阵，$a=\Phi^{-1}(0)$）；特别地，$B^n$ 是可递域。

公式中的恒等式直接计算可得；分类由先将 $\Phi\circ\varphi_a$ 化为固定原点的自同构，再用定理 6.2 与范数比较得到线性部分为酉矩阵。可递性即任取 $a,b$，映射 $\varphi_b\circ\varphi_a$ 把 $a$ 送到 $b$。

!!! abstract "定理 6.4（Poincaré 定理）"
    当 $n>1$ 时，单位多圆柱 $U^n$ 与单位球 $B^n$ 不全纯等价。

??? note "证明"
    **要证**：不存在从 $B^n$ 到 $U^n$ 的双全纯映射。
    **已知**：定理 6.2、定理 6.3；$B^n$ 可递，$B^n$ 与 $U^n$ 都是圆型域且 $B^n$ 有界。
    **第一步**：若 $F:B^n\to U^n$ 双全纯，令 $a=F^{-1}(0)$。取 $\Phi\in\operatorname{Aut}(B^n)$ 使 $\Phi(0)=a$，则 $G=F\circ\Phi$ 是 $B^n\to U^n$ 的双全纯映射且 $G(0)=0$。
    **第二步**：由定理 6.2，$G$ 是线性映射。于是 $U^n=G(B^n)$ 是欧氏球在线性映射下的像，即某个椭球；但 $n>1$ 时 $U^n$ 的边界含有线段，不是严格凸的，不可能是椭球。
    **结论**：$U^n$ 与 $B^n$ 不全纯等价。$\square$

## 例题

!!! example "例 7.1"
    求单位圆盘 $B(0,1)$ 内的调和函数 $U$，使它的边界值为 $U(e^{\mathrm i\theta})=\cos2\theta$。

??? note "解答"
    取 $U(z)=\operatorname{Re}(z^2)$。由于 $z^2$ 全纯，$U$ 在圆盘内调和；在边界 $z=e^{\mathrm i\theta}$ 上，$U(e^{\mathrm i\theta})=\cos2\theta$。由定理 2.2（圆盘上 Dirichlet 问题解的唯一性），$U$ 就是 Poisson 积分给出的解。

!!! example "例 7.2"
    讨论 $u(z)=|z|^2$ 与 $v(z)=\operatorname{Re}(z^2)$ 在 $\mathbb C$ 上的调和性与次调和性。

??? note "解答"
    $v$ 是调和函数（也是次调和的）。$u$ 满足 $\Delta u=4>0$，由定理 3.2 知 $u$ 是次调和函数，但不是调和函数。对任意圆心 $a$ 与半径 $r$，$\frac1{2\pi}\int_0^{2\pi}|a+re^{\mathrm i\theta}|^2\,d\theta=|a|^2+r^2\ge |a|^2$，等号仅当 $r=0$，这与判别法一致。

## 习题

1. 设 $u$ 在 $B(0,R)$ 内调和、在闭圆盘上连续，且 $u=0$ 在 $|z|=R$ 上。证明 $u\equiv0$。
2. 求上半平面中的有界调和函数 $u$，使其在实轴上的边值为 $u(t)=1$（$|t|<1$）与 $u(t)=0$（$|t|>1$），并写出 Poisson 积分表达式。
3. 设 $n>1$，$f\in H(B^n)$，$f(0)=0$ 且 $f\not\equiv0$。证明 $0$ 不是 $f$ 的孤立零点，并说明一般的零点也不是孤立的。

??? note "习题答案"
    **1.** 由推论 1.1，$u$ 的最大值、最小值都在圆周上取得，而圆周上 $u=0$，故 $u\equiv0$。
    **2.** 由定理 2.1 的上半平面公式，$u(x,y)=\frac1\pi\int_{-1}^{1}\frac{y}{(t-x)^2+y^2}\,dt=\frac1\pi\left[\arctan\frac{1-x}{y}+\arctan\frac{1+x}{y}\right]$（$y>0$），且在 $t=\pm1$ 处趋于 $1/2$。
    **3.** 若 $0$ 是孤立零点，取 $\varepsilon>0$ 使 $f$ 在 $B(0,\varepsilon)\setminus\{0\}$ 上无零点，则在圆环 $B(0,\varepsilon)\setminus\overline{B}(0,\varepsilon/2)$ 上 $1/f$ 全纯。由 $n>1$ 的 Hartogs 现象，$1/f$ 全纯开拓到 $B(0,\varepsilon)$，与 $f(0)=0$ 矛盾。对一般零点 $a$，考虑 $f(a+z)$ 即可。

## 相关页面

- 先修：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[全纯函数的积分表示](cauchy-integral.md)、[Taylor 展开、辐角原理与最大模](taylor.md)、[共形映射与 Riemann 映射定理](conformal.md)
- 后续：[多复变函数浅引](several-complex-variables.md)、[Fourier 变换与 Paley–Wiener 定理](fourier-transform.md)
- 相关：[全纯开拓与整函数构造](continuation.md)、[Laurent 展开与残数定理](laurent-residue.md)
- 对照：[复数与平面点集](../math-physics/complex.md)、[数学物理方法](../math-physics/index.md)
- 返回：[复变函数目录](index.md)
