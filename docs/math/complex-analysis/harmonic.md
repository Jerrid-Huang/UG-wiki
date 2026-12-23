# 调和函数与多复变

调和函数是 Laplace 方程 $\Delta u=0$ 的实值解，而全纯函数的实部与虚部都是调和函数；平均值公式、极值原理与 Poisson 积分把局部方程的解与边值问题联系起来。进入 $\mathbb C^n$ 后，积分表示、零点与自同构出现本质变化，Hartogs 现象与 Poincaré 定理最能说明单复变与多复变的差别。本页先讲调和函数与 Dirichlet 问题，再讨论次调和函数与多复变。

!!! tip "前置与后续"
    前置：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[全纯函数的积分表示](cauchy-integral.md)、[Taylor 展开、辐角原理与最大模](taylor.md)，以及 Green 公式与单变量 Cauchy 积分公式。后续：[多复变函数浅引](several-complex-variables.md)、[Fourier 变换与 Paley–Wiener 定理](fourier-transform.md)。

!!! info "页面分工"
    本页第 1–3 节讲调和函数、Dirichlet 问题与次调和函数，第 4–6 节在 $\mathbb C^n$ 框架下概述多复变；[多复变函数浅引](several-complex-variables.md)以 $\mathbb C^2$ 为框架给出更细的证明与例题。两页在多复变部分重叠，可按需对照。

## 1. 平均值公式与极值原理

调和函数满足二阶椭圆方程；它在圆周上的平均值等于圆心值，这导出极值原理，也为 Poisson 积分提供起点。

!!! abstract "定义 1.1（调和函数）"
    设 $D\subset\mathbb C$ 为域，$u:D\to\mathbb R$ 且 $u\in C^2(D)$，记 $B(a,r)=\{z:|z-a|<r\}$。若 $\Delta u:=u_{xx}+u_{yy}=0$ 在 $D$ 上处处成立（$\Delta$ 为 Laplace 算子），则称 $u$ 为 $D$ 上的**调和函数**。

!!! abstract "定理 1.1（平均值公式）"
    设 $u$ 在 $B(a,R)$ 内调和，$0<r<R$。则
    
    $$ u(a)=\frac{1}{2\pi}\int_0^{2\pi}u(a+r\mathrm e^{\mathrm i\theta})\,d\theta. $$
    
    若 $u$ 在闭圆盘上连续，则 $r=R$ 时上式也成立。

??? note "证明"
    **要证**：对 $0<r<R$，$u(a)$ 等于 $u$ 在圆周 $|z-a|=r$ 上的平均值；$u$ 在闭圆盘上连续时 $r=R$ 也成立；**已知**：$u\in C^2$，$\Delta u=0$；平面 Green 公式。
    
    **第一步**：令 $M(r)=\frac1{2\pi}\int_0^{2\pi}u(a+r\mathrm e^{\mathrm i\theta})\,d\theta$。由 $u\in C^2$ 可在积分号下求导，得
    
    $$ M'(r)=\frac1{2\pi r}\int_{|z-a|=r}\frac{\partial u}{\partial n}\,ds, $$
    
    其中 $ds$ 为弧长元，$\partial u/\partial n$ 为外法向导数。
    
    **第二步**：由 Green 公式，$\int_{|z-a|=r}\partial u/\partial n\,ds=\iint_{B(a,r)}\Delta u\,dA=0$，故 $M'(r)=0$；于是 $M$ 在 $(0,R)$ 上为常数。
    
    **第三步**：$u$ 连续，故 $r\to0^+$ 时 $M(r)\to u(a)$，从而 $M(r)=u(a)$。若 $u$ 在闭圆盘上连续，令 $r\to R^-$ 即得 $r=R$ 的情形。
    
    **结论**：平均值公式成立。$\square$

!!! abstract "定理 1.2（最大值与最小值原理）"
    设 $u$ 是域 $D$ 上的调和函数。若 $u$ 非常数，则 $u$ 不能在 $D$ 的内点取得最大值，也不能在内点取得最小值。若 $D$ 有界、$u$ 在 $\overline D$ 上连续，则 $u$ 的最大值与最小值都在 $\partial D$ 上取得，且 $u|_{\partial D}=0$ 时 $u\equiv0$。

??? note "证明"
    **要证**：非常数调和函数不在内点取得最大值或最小值；有界域且连续到边界时最值在边界取得，边界为零则恒为零；**已知**：定理 1.1；$D$ 连通；$u$ 连续。
    
    **第一步**：设 $u(a)=M=\max_D u$（最小值情形对 $-u$ 同理）。任取 $r>0$ 使 $\overline{B}(a,r)\subset D$，定理 1.1 给出 $M=\frac1{2\pi}\int_0^{2\pi}u(a+r\mathrm e^{\mathrm i\theta})\,d\theta$。由于 $u\le M$，上式迫使 $u(a+r\mathrm e^{\mathrm i\theta})=M$ 对所有 $\theta$ 成立；否则由连续性，圆周上有一段弧上 $u<M$，平均值将严格小于 $M$，矛盾。
    
    **第二步**：故 $u$ 在 $a$ 的某个邻域内恒为 $M$。令 $E=\{z\in D:u(z)=M\}$；$E$ 非空，由 $u$ 连续为闭集，第一步说明 $E$ 为开集。$D$ 连通，故 $E=D$，与 $u$ 非常数矛盾。
    
    **第三步**：当 $D$ 有界且 $u$ 在 $\overline D$ 上连续时，若 $u$ 为常数则结论显然；否则最大值在紧集 $\overline D$ 上取得，由第一步它不可能在 $D$ 内取得，故在 $\partial D$ 上取得；最小值同理。若 $u|_{\partial D}=0$，则最大值与最小值均为 $0$，故 $u\equiv0$。
    
    **结论**：定理成立。$\square$

## 2. Dirichlet 问题：圆盘与上半平面

调和函数由边界值唯一确定，这引出边值问题；圆盘上 Poisson 核把边值直接积分出来，上半平面则通过共形映射化归到圆盘。

!!! abstract "定义 2.1（Dirichlet 问题与 Poisson 核）"
    给定圆周上的连续函数 $\varphi$（逐段连续时在连续点处理解），求圆盘内以 $\varphi$ 为边值的有界调和函数，称为 **Dirichlet 问题**。圆盘 $B(0,R)$ 上的 **Poisson 核**为
    
    $$ P(a,R\mathrm e^{\mathrm i\phi})=\frac1{2\pi}\frac{R^2-|a|^2}{|R\mathrm e^{\mathrm i\phi}-a|^2},\qquad a\in B(0,R). $$
    
    它满足 $P>0$、$\int_0^{2\pi}P(a,R\mathrm e^{\mathrm i\phi})\,d\phi=1$，且作为 $a$ 的函数在 $B(0,R)$ 内调和。

!!! abstract "定理 2.1（Poisson 积分公式）"
    设 $u$ 在 $B(0,R)$ 内调和且在 $\overline{B}(0,R)$ 上连续，则对 $a\in B(0,R)$，
    
    $$ u(a)=\int_0^{2\pi}P(a,R\mathrm e^{\mathrm i\phi})u(R\mathrm e^{\mathrm i\phi})\,d\phi. $$
    
    若 $u$ 在上半平面 $\mathbb H=\{z:\operatorname{Im}z>0\}$ 内调和且有界，在 $\mathbb R$ 上连续，并在 $t\to\pm\infty$ 时有有限极限，则对 $z_0=x_0+\mathrm iy_0\in\mathbb H$，
    
    $$ u(z_0)=\frac1\pi\int_{-\infty}^{\infty}\frac{y_0}{(t-x_0)^2+y_0^2}u(t)\,dt. $$

??? note "证明"
    **要证**：圆盘与上半平面的 Poisson 积分公式；**已知**：定理 1.1；圆盘全纯自同构 $\varphi_a(z)=\frac{R^2(z-a)}{R^2-\bar a z}$ 把 $B(0,R)$ 映到自身并把 $a$ 送到 $0$；映射 $\psi(z)=\frac{z-z_0}{z-\bar z_0}$ 把 $\mathbb H$ 映为单位圆盘、把实轴映为单位圆周。
    
    **第一步（圆盘）**：令 $U=u\circ\varphi_a^{-1}$，则 $U$ 在 $B(0,R)$ 内调和且 $U(0)=u(a)$。对 $U$ 用定理 1.1，并令 $R\mathrm e^{\mathrm i\theta}=\varphi_a(R\mathrm e^{\mathrm i\phi})$；直接计算得 $d\theta=\frac{R^2-|a|^2}{|R\mathrm e^{\mathrm i\phi}-a|^2}\,d\phi$，代入即得圆盘公式。
    
    **第二步（上半平面）**：令 $V(w)=u(\psi^{-1}(w))$，则 $V$ 在单位圆盘内调和且 $V(0)=u(z_0)$。对 $V$ 在半径 $\rho<1$ 的圆周上用定理 1.1，再令 $\rho\to1^-$；边界上 $\mathrm e^{\mathrm i\theta}=\psi(t)=\frac{t-z_0}{t-\bar z_0}$（$t\in\mathbb R$），且 $d\theta=\frac{2y_0}{(t-x_0)^2+y_0^2}\,dt$，由 $u$ 有界可用控制收敛取极限，得 $u(z_0)=\frac1{2\pi}\int_0^{2\pi}V(\mathrm e^{\mathrm i\theta})\,d\theta=\frac1\pi\int_{\mathbb R}\frac{y_0}{(t-x_0)^2+y_0^2}u(t)\,dt$。
    
    **结论**：两个公式均成立。$\square$

**圆盘 Dirichlet 问题的解。** 对连续边值 $\varphi$，令 $U(a)=\int_0^{2\pi}P(a,R\mathrm e^{\mathrm i\phi})\varphi(R\mathrm e^{\mathrm i\phi})\,d\phi$。由于 Poisson 核关于 $a$ 调和，积分号下求导得 $U$ 在 $B(0,R)$ 内调和；核的近似恒等性给出 $U$ 在闭圆盘连续且以 $\varphi$ 为边值；由定理 1.2 的边界形式，解唯一。

## 3. 次调和函数

把“等于圆周平均”放宽为“不超过圆周平均”，得到比调和函数更宽的函数类；它保留极值原理，并与全纯函数的模有关。

!!! abstract "定义 3.1（次调和函数）"
    设 $u:D\to\mathbb R\cup\{-\infty\}$，$u\not\equiv-\infty$，且 $u$ 上半连续，即 $\limsup_{z\to a}u(z)\le u(a)$。若对任意满足 $\overline{B}(a,r)\subset D$ 的圆盘都有
    
    $$ u(a)\le\frac1{2\pi}\int_0^{2\pi}u(a+r\mathrm e^{\mathrm i\theta})\,d\theta, $$
    
    则称 $u$ 为 $D$ 上的**次调和函数**。调和函数满足等号，故是次调和的；由全纯函数的平均值公式取模可知，$|f|$ 也满足定义中的均值不等式。

!!! abstract "定理 3.1（次调和函数的极值原理）"
    设 $u$ 是域 $D$ 上的次调和函数。若 $u$ 在 $D$ 的内点取得最大值，则 $u$ 在 $D$ 上恒等于该最大值。

??? note "证明"
    **要证**：若次调和函数 $u$ 在内点 $a$ 取得最大值 $M$，则 $u\equiv M$；**已知**：定义 3.1 的上半连续性与均值不等式；$D$ 连通。
    
    **第一步**：设 $u(a)=M$ 为最大值。任取 $r>0$ 使 $\overline{B}(a,r)\subset D$，均值不等式给出 $M=u(a)\le\frac1{2\pi}\int_0^{2\pi}u(a+r\mathrm e^{\mathrm i\theta})\,d\theta$。由于 $u\le M$，上式迫使等号成立；由上半连续性，若圆周上有一点使 $u<M$，则在该点附近 $u<M-\delta$，均值将严格小于 $M$，矛盾。因此 $u=M$ 在该圆周上。
    
    **第二步**：故 $u$ 在 $a$ 的一个邻域内恒为 $M$。令 $E=\{z\in D:u(z)=M\}$；$E$ 非空，由上半连续性 $\{u<M\}$ 为开集，故 $E$ 为闭集；第一步又说明 $E$ 为开集。由 $D$ 连通得 $E=D$。
    
    **结论**：$u\equiv M$。$\square$

!!! abstract "定理 3.2（$C^2$ 判别法）"
    设 $u\in C^2(D)$ 为实值函数。则 $u$ 在 $D$ 上次调和当且仅当 $\Delta u\ge0$ 在 $D$ 上处处成立。

??? note "证明"
    **要证**：$u\in C^2(D)$ 次调和当且仅当 $\Delta u\ge0$；**已知**：定义 3.1；Green 公式；$u$ 连续。
    
    **第一步（$\Leftarrow$）**：设 $\Delta u\ge0$。对任意 $B(a,r)\subset\subset D$，令 $M(s)=\frac1{2\pi}\int_0^{2\pi}u(a+s\mathrm e^{\mathrm i\theta})\,d\theta$（$0<s\le r$）。由积分号下求导与 Green 公式，
    
    $$ M'(s)=\frac1{2\pi s}\int_{|z-a|=s}\frac{\partial u}{\partial n}\,ds_z=\frac1{2\pi s}\iint_{B(a,s)}\Delta u\,dA\ge0. $$
    
    故 $M$ 非减；又 $M(s)\to u(a)$（$s\to0^+$），所以 $u(a)\le M(r)$。
    
    **第二步（$\Rightarrow$）**：设 $u$ 次调和而 $\Delta u(a)<0$。由连续性，$\Delta u<0$ 在某个 $B(a,r_0)$ 内成立；第一步的同一计算给出 $M'(s)<0$（$0<s<r_0$），于是 $M(s)<\lim_{t\to0^+}M(t)=u(a)$，与定义 3.1 矛盾。故 $\Delta u\ge0$。
    
    **结论**：判别法成立。$\square$

## 4. 多复变全纯函数与 Cauchy 积分公式

在 $\mathbb C^n$ 中，全纯性可按每个变量分别定义；多圆柱上的 Cauchy 积分公式与幂级数展开仍成立，但积分只沿特征边界进行，这是多复变与单复变的第一处差别。

!!! abstract "定义 4.1（多圆柱、单位球与全纯函数）"
    对 $a\in\mathbb C^n$、$r_j>0$，称 $P(a,r)=\{z\in\mathbb C^n:|z_j-a_j|<r_j, j=1,\dots,n\}$ 为**多圆柱**；$U^n=P(0,(1,\dots,1))$ 为**单位多圆柱**，$B^n=\{z:\sum_{j=1}^n|z_j|^2<1\}$ 为**单位球**。记特征边界 $\partial_0P(a,r)=\{\zeta:|\zeta_j-a_j|=r_j\}$。域 $\Omega\subset\mathbb C^n$ 上的函数 $f$ 称为**全纯函数**，若对每点 $a\in\Omega$ 存在 $P(a,\rho)\subset\Omega$ 及收敛的多重幂级数
    
    $$ f(z)=\sum_{\alpha\in\mathbb N^n}c_\alpha(z-a)^\alpha $$
    
    在 $P(a,\rho)$ 中成立，其中 $(z-a)^\alpha=\prod_{j=1}^n(z_j-a_j)^{\alpha_j}$；记 $H(\Omega)$ 为全纯函数全体。

!!! abstract "定理 4.1（多圆柱上的 Cauchy 积分公式）"
    设 $P(a,r)\Subset\Omega$，$f\in H(\Omega)$。则对任意 $z\in P(a,r)$，
    
    $$ f(z)=\frac1{(2\pi\mathrm i)^n}\int_{|\zeta_1-a_1|=r_1}\cdots\int_{|\zeta_n-a_n|=r_n}\frac{f(\zeta_1,\dots,\zeta_n)}{(\zeta_1-z_1)\cdots(\zeta_n-z_n)}\,d\zeta_1\cdots d\zeta_n. $$
    
    积分只沿特征边界 $\partial_0P(a,r)$ 进行。

??? note "证明"
    **要证**：多重 Cauchy 积分公式对 $z\in P(a,r)$ 成立；**已知**：单变量 Cauchy 积分公式；固定其余变量时 $f$ 对每个变量全纯。
    
    **第一步**：固定 $z_1$ 与 $|\zeta_2-a_2|=r_2,\dots,|\zeta_n-a_n|=r_n$。由单变量 Cauchy 公式，
    
    $$ f(z_1,\zeta_2,\dots,\zeta_n)=\frac1{2\pi\mathrm i}\int_{|\zeta_1-a_1|=r_1}\frac{f(\zeta_1,\zeta_2,\dots,\zeta_n)}{\zeta_1-z_1}\,d\zeta_1. $$
    
    **第二步**：固定 $z_1$ 后，$(z_2,\dots,z_n)\mapsto f(z_1,z_2,\dots,z_n)$ 在相应的多圆柱上全纯，故可用归纳假设（$n-1$ 个变量的 Cauchy 公式）。把第一步的表达式代入并交换积分次序（被积函数在紧集上连续），即得
    
    $$ f(z)=\frac1{(2\pi\mathrm i)^n}\int_{|\zeta_1-a_1|=r_1}\cdots\int_{|\zeta_n-a_n|=r_n}\frac{f(\zeta_1,\dots,\zeta_n)}{(\zeta_1-z_1)\cdots(\zeta_n-z_n)}\,d\zeta_1\cdots d\zeta_n. $$
    
    **结论**：公式成立，积分沿特征边界进行。$\square$

## 5. Reinhardt 域上的展开与 Hartogs 现象

在关于坐标旋转不变的域上，全纯函数可按全部整数次幂展开；如果域在每个坐标方向都碰到坐标超平面，负次幂项被迫消失，于是出现单复变中不可能的 Hartogs 现象。

!!! abstract "定义 5.1（Reinhardt 域）"
    设 $\Omega\subset\mathbb C^n$ 为域。若 $(z_1,\dots,z_n)\in\Omega$ 与 $\theta_1,\dots,\theta_n\in\mathbb R$ 推出 $(\mathrm e^{\mathrm i\theta_1}z_1,\dots,\mathrm e^{\mathrm i\theta_n}z_n)\in\Omega$，则称 $\Omega$ 为 **Reinhardt 域**。

!!! abstract "定理 5.1（Reinhardt 域上的 Laurent 展开）"
    设 $\Omega\subset\mathbb C^n$ 为 Reinhardt 域，$f\in H(\Omega)$。则 $f$ 有唯一的 Laurent 展开
    
    $$ f(z)=\sum_{\alpha\in\mathbb Z^n}a_\alpha z^\alpha,\qquad z^\alpha=z_1^{\alpha_1}\cdots z_n^{\alpha_n}, $$
    
    且该级数在 $\Omega$ 上内闭一致收敛。

??? note "证明"
    **要证**：展开存在、内闭一致收敛且系数唯一；**已知**：单变量 Laurent 定理；$\Omega$ 为连通 Reinhardt 域；Laurent 系数由圆周积分唯一确定。
    
    **第一步**：任取 $w\in\Omega$。由 $\Omega$ 为开集及 Reinhardt 性，存在 $\varepsilon>0$ 使乘积区域
    
    $$ \{z:|w_j|-\varepsilon<|z_j|<|w_j|+\varepsilon, j=1,\dots,n\}\subset\Omega $$
    
    （当 $|w_j|<\varepsilon$ 时把左端理解为 $0$，相应变量用 Taylor 展开）。在此乘积区域上逐变量应用单变量 Laurent 定理，得 $f(z)=\sum_{\alpha\in\mathbb Z^n}a_\alpha(w)z^\alpha$，且在局部一致收敛。
    
    **第二步**：若 $w'$ 充分接近 $w$，则 $w'$ 对应的乘积区域含于第一步的乘积区域；由 Laurent 系数的唯一性，$a_\alpha(w')=a_\alpha(w)$。于是每个 $a_\alpha$ 在 $\Omega$ 上局部常值；由 $\Omega$ 连通，$a_\alpha$ 为常数。
    
    **结论**：$f$ 有唯一 Laurent 展开，且在每个点的邻域内一致收敛，从而内闭一致收敛。$\square$

!!! abstract "定理 5.2（Hartogs 开拓定理）"
    设 $n\ge2$，$\Omega\subset\mathbb C^n$ 为 Reinhardt 域，且对每个 $j$ 都存在 $z\in\Omega$ 使 $z_j=0$。则每个 $f\in H(\Omega)$ 都有幂级数展开
    
    $$ f(z)=\sum_{\alpha\in\mathbb N^n}a_\alpha z^\alpha, $$
    
    并可全纯开拓到
    
    $$ \Omega'=\{\lambda\cdot z:z\in\Omega, 0\le\lambda_j\le1\},\qquad \lambda\cdot z=(\lambda_1z_1,\dots,\lambda_nz_n). $$

??? note "证明"
    **要证**：负次幂项全部消失，且幂级数给出到 $\Omega'$ 的全纯开拓；**已知**：定理 5.1；$\Omega$ 为 Reinhardt 域且每个坐标可取零。
    
    **第一步**：由定理 5.1，$f(z)=\sum_{\alpha\in\mathbb Z^n}a_\alpha z^\alpha$ 在 $\Omega$ 内内闭一致收敛。固定 $z^0\in\Omega$ 使 $z^0_j=0$、其余坐标非零，按 $z_j$ 的幂次把级数分组为 $f(z_j,z')=\sum_{m\in\mathbb Z}z_j^m g_m(z')$。若某个 $a_\alpha\ne0$ 且 $\alpha_j<0$，则某个 $g_m$（$m<0$）不恒为零，$f$ 在 $z_j=0$ 处有极点，与 $f$ 在 $z^0$ 的邻域全纯矛盾。故所有负次幂系数为零。
    
    **第二步**：于是 $f(z)=\sum_{\alpha\in\mathbb N^n}a_\alpha z^\alpha$。任取 $w=\lambda\cdot z\in\Omega'$（$z\in\Omega$，$0\le\lambda_j\le1$），取 $z'\in\Omega$ 使 $|z'_j|>|z_j|$ 对所有 $j$ 成立（由 $\Omega$ 为开集可做到）。幂级数在 $z'$ 处收敛，且 $|w_j|\le|z_j|<|z'_j|$，故它在 $w$ 的邻域内绝对一致收敛，其和 $F$ 全纯且 $F|_\Omega=f$。
    
    **结论**：$f$ 全纯开拓到 $\Omega'$。$\square$

取 $n\ge2$、$0<r<R$，球壳 $\Omega=\{z:r<|z_1|^2+\cdots+|z_n|^2<R^2\}$ 是 Reinhardt 域，且每个坐标可取零；由定理 5.2，每个 $f\in H(\Omega)$ 都可全纯开拓到 $\Omega'=\{z:\sum_{j=1}^n|z_j|^2<R^2\}$。这就是 **Hartogs 现象**：在 $\mathbb C$ 中，圆环 $r<|z|<R$ 没有这种性质，因为 $1/z$ 不能越过 $0$ 开拓。

## 6. 全纯映射、Cartan 定理与 Poincaré 定理

全纯映射把域映到域；研究它们的导数、自同构与全纯等价，能揭示多复变与单复变最本质的差异。以下用 $I_n$ 表示 $n$ 阶单位矩阵。单位球与单位多圆柱不全纯等价，这使 Riemann 映射定理在高维失效。

!!! abstract "定义 6.1（全纯映射与复 Jacobian）"
    若 $F=(f_1,\dots,f_n):\Omega\to\mathbb C^n$ 的每个分量都全纯，则称 $F$ 为**全纯映射**。它在 $z\in\Omega$ 处的复 Jacobian 记为 $F'(z)=(\partial f_i/\partial z_j)_{1\le i,j\le n}$，满足 $F(z+h)-F(z)=F'(z)h+o(|h|)$（$h\to0$），且对复合映射 $H=G\circ F$ 有 $H'(z)=G'(F(z))F'(z)$。

!!! abstract "定理 6.1（Cartan 唯一性定理）"
    设 $\Omega\subset\mathbb C^n$ 是有界域，$F:\Omega\to\Omega$ 全纯，$F(0)=0$，$F'(0)=I_n$。则 $F(z)\equiv z$。

??? note "证明"
    **要证**：在所述条件下 $F$ 恒等于恒等映射；**已知**：$\Omega$ 有界，设 $\Omega\subset B(0,R)$；$F(0)=0$，$F'(0)=I_n$；$F$ 全纯。
    
    **第一步**：在原点展开 $F(z)=z+\sum_{s\ge2}F_s(z)$（$F_s$ 为 $s$ 次齐次多项式）。若所有 $F_s\equiv0$ 则结论成立；否则设 $m\ge2$ 是使 $F_m\not\equiv0$ 的最小指标。记 $F^k$ 为 $F$ 的 $k$ 次迭代，比较展开得 $F^k(z)=z+kF_m(z)+O(|z|^{m+1})$（$z\to0$）。
    
    **第二步**：$F^k$ 仍把 $\Omega$ 映入 $\Omega$，故 $|F^k|\le R$。对充分小的 $z$（使 $|w|\le|z|$ 的圆盘含于 $\Omega$），由 Cauchy 积分公式提取 $m$ 次齐次项：
    
    $$ kF_m(z)=\frac1{2\pi}\int_0^{2\pi}F^k(\mathrm e^{\mathrm i\theta}z)\mathrm e^{-\mathrm im\theta}\,d\theta. $$
    
    右端的模不超过 $R$，而左端为 $k|F_m(z)|$；令 $k\to\infty$ 得 $F_m(z)=0$。这对充分小的 $z$ 成立，故 $F_m\equiv0$，与 $F_m\not\equiv0$ 矛盾。
    
    **结论**：不存在这样的 $m$，故 $F(z)=z$。$\square$

!!! abstract "定义 6.2（圆型域与双全纯映射）"
    若域 $\Omega\subset\mathbb C^n$ 满足 $z\in\Omega$、$\theta\in\mathbb R$ 推出 $\mathrm e^{\mathrm i\theta}z\in\Omega$，则称 $\Omega$ 为**圆型域**。若全纯映射 $F$ 有全纯逆映射，则称 $F$ 为**双全纯映射**；存在双全纯映射把 $\Omega_1$ 映为 $\Omega_2$ 时，称它们**全纯等价**。

!!! abstract "定理 6.2（圆型域上的线性化）"
    设 $\Omega_1,\Omega_2\subset\mathbb C^n$ 为含原点的圆型域，$\Omega_1$ 有界。若 $F:\Omega_1\to\Omega_2$ 是双全纯映射且 $F(0)=0$，则 $F$ 是线性映射。

??? note "证明"
    **要证**：满足条件的双全纯映射 $F$ 必为线性；**已知**：定理 6.1；$F$ 有全纯逆映射 $G$；$\Omega_1,\Omega_2$ 为含原点的圆型域，$\Omega_1$ 有界。
    
    **第一步**：对任意 $\theta\in\mathbb R$，令 $H(z)=G(\mathrm e^{-\mathrm i\theta}F(\mathrm e^{\mathrm i\theta}z))$。由圆型性，$H$ 把 $\Omega_1$ 映入 $\Omega_1$；且 $H(0)=0$，$H'(0)=G'(0)\mathrm e^{-\mathrm i\theta}F'(0)\mathrm e^{\mathrm i\theta}=I_n$。由定理 6.1，$H(z)=z$，即 $F(\mathrm e^{\mathrm i\theta}z)=\mathrm e^{\mathrm i\theta}F(z)$。
    
    **第二步**：在原点展开 $F(z)=F'(0)z+\sum_{m\ge2}F_m(z)$。把 $z$ 换成 $\mathrm e^{\mathrm i\theta}z$ 并比较 $m$ 次齐次项，得 $\mathrm e^{\mathrm im\theta}F_m(z)=\mathrm e^{\mathrm i\theta}F_m(z)$ 对所有 $\theta$ 成立；$m\ne1$ 时这迫使 $F_m\equiv0$。故 $F(z)=F'(0)z$ 在原点的一个邻域内成立。
    
    **第三步**：$F(z)-F'(0)z$ 在 $\Omega_1$ 上全纯，且在非空开集上为零；由全纯函数的唯一性定理，它在 $\Omega_1$ 上恒为零。
    
    **结论**：$F$ 是线性映射。$\square$

!!! abstract "定理 6.3（单位球的全纯自同构）"
    记 $\langle z,a\rangle=\sum_{j=1}^nz_j\bar a_j$。对 $a\ne0$ 令 $P_az=\frac{\langle z,a\rangle}{|a|^2}a$、$Q_az=z-P_az$，并定义
    
    $$ \varphi_a(z)=\frac{a-P_az-\sqrt{1-|a|^2}\,Q_az}{1-\langle z,a\rangle},\qquad \varphi_0(z)=z. $$
    
    则 $\varphi_a$ 是 $B^n$ 的全纯自同构，满足 $\varphi_a(0)=a$、$\varphi_a^{-1}=\varphi_a$，且
    
    $$ 1-|\varphi_a(z)|^2=\frac{(1-|a|^2)(1-|z|^2)}{|1-\langle z,a\rangle|^2}. $$
    
    特别地，$B^n$ 是可递域。

??? note "证明"
    **要证**：$\varphi_a$ 是 $B^n$ 的全纯自同构且满足所列恒等式；$B^n$ 可递；**已知**：定义 6.2；直接计算；$\langle Q_az,a\rangle=0$。
    
    **第一步**：以下设 $a\ne0$（$a=0$ 时 $\varphi_0$ 为恒等映射，结论显然）。由 $|\langle z,a\rangle|<1$，分母不为零。利用 $\langle P_az,a\rangle=\langle z,a\rangle$、$\langle Q_az,a\rangle=0$ 与 $|Q_az|^2=|z|^2-\frac{|\langle z,a\rangle|^2}{|a|^2}$，直接计算得
    
    $$ 1-|\varphi_a(z)|^2=\frac{(1-|a|^2)(1-|z|^2)}{|1-\langle z,a\rangle|^2}. $$
    
    故 $|z|<1$ 时 $|\varphi_a(z)|<1$，即 $\varphi_a$ 把 $B^n$ 映入自身；同理 $\varphi_a(\varphi_a(z))=z$，故 $\varphi_a$ 是双全纯自同构，逆映射为自身。
    
    **第二步**：由 $\varphi_a(0)=a$ 及 $\varphi_a^{-1}=\varphi_a$ 得 $\varphi_a(a)=0$。于是 $\varphi_a\circ\varphi_b$ 把 $b$ 送到 $a$，故 $B^n$ 可递。
    
    **结论**：$\varphi_a$ 满足所述性质，$B^n$ 可递。$\square$

!!! abstract "定理 6.4（Poincaré 定理）"
    当 $n>1$ 时，单位多圆柱 $U^n$ 与单位球 $B^n$ 不全纯等价。

??? note "证明"
    **要证**：不存在从 $B^n$ 到 $U^n$ 的双全纯映射；**已知**：定理 6.2、定理 6.3；$B^n$ 与 $U^n$ 都是含原点的有界圆型域，$B^n$ 可递。
    
    **第一步**：反设存在双全纯映射 $F:B^n\to U^n$。取 $a=F^{-1}(0)$，并取 $B^n$ 的自同构 $\varphi_a$ 使 $\varphi_a(0)=a$；则 $G=F\circ\varphi_a$ 是 $B^n\to U^n$ 的双全纯映射且 $G(0)=0$。
    
    **第二步**：由定理 6.2，$G$ 是线性映射。于是 $U^n=G(B^n)$ 是欧氏球体在线性映射下的像，因而是椭球。
    
    **第三步**：但 $n>1$ 时 $\partial U^n$ 含线段（例如固定 $|z_1|=1$、让 $z_2$ 在圆盘内变动），故 $U^n$ 的边界不是严格凸的；椭球的边界不含线段，矛盾。
    
    **结论**：$U^n$ 与 $B^n$ 不全纯等价。$\square$

## 例题

!!! example "例 7.1"
    求 $B(0,1)$ 内的调和函数 $U$，使 $U(\mathrm e^{\mathrm i\theta})=\cos2\theta$。

??? note "解答"
    取 $U(z)=\operatorname{Re}(z^2)$。由于 $z^2$ 全纯，$U$ 在圆盘内调和；在边界 $z=\mathrm e^{\mathrm i\theta}$ 上，$U(\mathrm e^{\mathrm i\theta})=\cos2\theta$。由上述 Poisson 积分构造的唯一性，$U$ 就是 Poisson 积分给出的解。

!!! example "例 7.2"
    讨论 $u(z)=|z|^2$ 与 $v(z)=\operatorname{Re}(z^2)$ 在 $\mathbb C$ 上的调和性与次调和性。

??? note "解答"
    $v$ 是调和函数，因而也是次调和的。$u$ 满足 $\Delta u=4>0$，由定理 3.2 知 $u$ 是次调和函数，但不是调和函数。对任意圆心 $a$ 与半径 $r$，$\frac1{2\pi}\int_0^{2\pi}|a+r\mathrm e^{\mathrm i\theta}|^2\,d\theta=|a|^2+r^2\ge|a|^2$，且 $r>0$ 时严格大于，这与判别法一致。

## 习题

1. 设 $u$ 在上半平面内调和且有界，在 $\mathbb R$ 上连续，边值 $u(t)=\frac{1}{1+t^2}$。用定理 2.1 写出 Poisson 积分并化简。
2. 设 $n>1$，$f\in H(B^n)$，$f(0)=0$ 且 $f\not\equiv0$。证明 $0$ 不是 $f$ 的孤立零点，并说明一般的零点也不是孤立的。

??? note "习题答案"
    **1.** 由定理 2.1，$u(x,y)=\frac1\pi\int_{-\infty}^{\infty}\frac{y}{(t-x)^2+y^2}\frac{dt}{1+t^2}$。取 $F(z)=\frac1{1-\mathrm iz}$，则 $\operatorname{Re}F$ 在 $\mathbb H$ 内调和且有界、在 $\mathbb R$ 上连续、$t\to\pm\infty$ 时趋于 $0$，边值为 $\frac1{1+t^2}$；故该 Poisson 积分为 $\operatorname{Re}F(x+\mathrm iy)=\frac{1+y}{x^2+(1+y)^2}$。
    **2.** 若 $0$ 是孤立零点，取 $\varepsilon>0$ 使 $f$ 在 $B(0,\varepsilon)\setminus\{0\}$ 上无零点，则 $1/f$ 在去心球上全纯。去心球是 Reinhardt 域，且 $n>1$ 时每个坐标可取零；由定理 5.2，$1/f$ 全纯开拓到 $B(0,\varepsilon)$，设开拓为 $g$。在去心球上 $fg=1$，令 $z\to0$ 得 $f(0)g(0)=0\ne1$，矛盾。对一般零点 $a$，考虑 $f(a+z)$ 即可。

## 相关页面

- 先修：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[全纯函数的积分表示](cauchy-integral.md)、[Taylor 展开、辐角原理与最大模](taylor.md)、[共形映射与 Riemann 映射定理](conformal.md)
- 后续：[多复变函数浅引](several-complex-variables.md)、[Fourier 变换与 Paley–Wiener 定理](fourier-transform.md)
- 相关：[全纯开拓与整函数构造](continuation.md)、[Laurent 展开与残数定理](laurent-residue.md)
- 对照：[复数与平面点集](../math-physics/complex.md)、[数学物理方法](../math-physics/index.md)
- 返回：[复变函数目录](index.md)