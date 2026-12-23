# 分离变量与电容矩阵

边界一半接地、一半加电压时，镜像法无从反射，只能把解展开成一族基本解，再用正交性逐个提取系数。导体不止一个时，每个导体的电量又与所有导体的电势线性相关，这组关系压缩成电容矩阵。本页回答两件事：分离常数怎么定、系数怎么算；电容矩阵的对角元与非对角元各代表什么、两导体时如何退回通常的电容。

!!! tip "前置与后续"
    - 前置：[边值问题的表述：三类边界条件与唯一性定理](boundary-value-formulation.md)（唯一性定理保证系数算完即得唯一解）；[分离变量法](../../math/math-physics/separation.md)（乘积解与分离常数）
    - 后续：[多极展开、电介质与宏观电磁场](multipoles-dielectrics.md)（偶极与介质界面）；[波导与谐振腔](waveguides.md)（横截面本征问题沿用分离变量）

## 1. 直角坐标：分离常数之和为零

Laplace 方程（Laplace equation）在直角坐标中可拆成三个一维方程；只要解写成三个单变量函数之积，求导就只作用在各自因子上，变量间的耦合被切断。剩下的工作是把一维解按系数叠加，让边界条件逐项对上。

!!! abstract "定义 1.1（分离变量解）"
    在直角坐标中，把满足 Laplace 方程的解设为乘积 $\varphi=X(x)Y(y)Z(z)$，并令

    $$\frac{X_{xx}}{X}=\alpha^2,\qquad \frac{Y_{yy}}{Y}=\beta^2,\qquad \frac{Z_{zz}}{Z}=\gamma^2,$$

    其中下标表示求导，$X_{xx}=d^2X/dx^2$；$\alpha^2,\beta^2,\gamma^2$ 称为分离常数（separation constant），$X,Y,Z$ 各满足一维常系数方程 $X_{xx}=\alpha^2X$ 等。这种把多变量方程化为若干一维方程的构造称为分离变量法（separation of variables）。

!!! abstract "定理 1.1（直角坐标的分离常数）"
    若 $\varphi=X(x)Y(y)Z(z)\not\equiv0$ 在无自由电荷区域内满足 $\nabla^2\varphi=0$（$\nabla^2$ 为 Laplace 算子），则三个商 $X_{xx}/X$、$Y_{yy}/Y$、$Z_{zz}/Z$ 都是常数，记作 $\alpha^2,\beta^2,\gamma^2$，且

    $$\alpha^2+\beta^2+\gamma^2=0 .$$

    分离常数为负时该方向取 $\sin$、$\cos$（振荡解），为正时取双曲函数或指数（衰减/增长解）；三方向的乘积按线性叠加构成通解。

??? note "推导"
    **要证**：三个商为常数且满足 $\alpha^2+\beta^2+\gamma^2=0$。

    **已知**：(1) $\nabla^2\varphi=\varphi_{xx}+\varphi_{yy}+\varphi_{zz}=0$；(2) 若 $f(x)+g(y)+h(z)=0$ 对区域内一切 $x,y,z$ 成立，则三项分别为常数。

    **第一步**（代入并相除）：$X_{xx}YZ+XY_{yy}Z+XYZ_{zz}=0$，在 $\varphi\ne0$ 处除以 $XYZ$，得 $\dfrac{X_{xx}}{X}+\dfrac{Y_{yy}}{Y}+\dfrac{Z_{zz}}{Z}=0$，再由连续性延拓到整个区域。除以乘积把耦合变成加法，这是“分离”的全部技巧。

    **第二步**（逐项取常数）：固定 $y,z$ 改变 $x$，三项之和恒为零而只有第一项随 $x$ 变，故 $X_{xx}/X$ 为常数；对 $y$、$z$ 重复同一论证，另外两个商也为常数，其和为零。

    **结论**：三个商为常数且 $\alpha^2+\beta^2+\gamma^2=0$；各方向解由分离常数的符号决定，乘积解叠加后由边界条件定系数。 $\square$

若三个分离常数不全为零，则至少一个为正、一个为负：无源三维问题必有一个方向振荡、一个方向衰减，这解释了槽中解为何在横向振荡、在纵向衰减。系数确定后解的唯一性由[边值问题的表述：三类边界条件与唯一性定理](boundary-value-formulation.md)保证。

## 2. 圆柱坐标与球坐标

换到曲线坐标后，乘积形式仍成立，但一维方程由常系数变为变系数：圆柱径向是 Bessel 方程，球角向是 Legendre 方程。它们的解与零点可由特殊函数查表。以下 $\rho$ 专指柱坐标的径向坐标，不作电荷密度使用。

!!! abstract "定理 2.1（圆柱坐标的分离）"
    设 $\varphi=R(\rho)\Phi(\phi)Z(z)$ 满足无源 Laplace 方程，取 $\Phi''/\Phi=-m^2$（$m$ 为整数，保证绕轴单值）、$Z''/Z=k^2$。则径向满足

    $$\rho^2R''+\rho R'+(k^2\rho^2-m^2)R=0 .$$

    沿轴平移不变的直圆柱取 $Z$ 为常数，即 $k=0$；轴对称（$m=0$）时 $(\rho R')'=0$，故 $\varphi=A+B\ln\rho$，给出同轴线的 $1/\rho$ 型场。

??? note "推导"
    **要证**：径向方程为 $m$ 阶 Bessel 方程，且 $m=0$、$k=0$ 时 $\varphi=A+B\ln\rho$。

    **已知**：柱坐标下 $\nabla^2\varphi=\dfrac1\rho\partial_\rho(\rho\partial_\rho\varphi)+\dfrac1{\rho^2}\partial_\phi^2\varphi+\partial_z^2\varphi=0$；乘积解与上述分离常数。

    **第一步**（代入并分离）：除以 $R\Phi Z$ 得 $\dfrac1{\rho R}(\rho R')'-\dfrac{m^2}{\rho^2}+k^2=0$，乘以 $\rho^2$ 即得所述径向方程。

    **第二步**（$k=0,m=0$）：$(\rho R')'=0$ 推出 $R'=B/\rho$，积分 $R=A+B\ln\rho$；$Z$ 为常数时 $\varphi=R$。

    **结论**：$k\ne0$ 时径向解为 $m$ 阶 Bessel 函数 $J_m(k\rho)$、$Y_m(k\rho)$；$m=0,k=0$ 给出 $\ln\rho$ 解，正是同轴电缆电容所依赖的那一支。 $\square$

!!! abstract "定理 2.2（球坐标轴对称通解）"
    在与方位角无关的球壳区域内，Laplace 方程的解可写成

    $$\varphi(r,\theta)=\sum_{l=0}^{\infty}\left(A_lr^l+B_lr^{-(l+1)}\right)P_l(\cos\theta),$$

    其中 $P_l$ 为 Legendre 多项式（Legendre polynomial），分离常数为 $l(l+1)$。系数由边界值确定；$l=0$ 项给 $A_0+B_0/r$ 的球对称库仑项。

??? note "推导"
    **要证**：径向解为 $r^l$ 与 $r^{-(l+1)}$，角向解为 $P_l(\cos\theta)$，分离常数为 $l(l+1)$。

    **已知**：(1) 轴对称 Laplace 算子 $\nabla^2\varphi=\dfrac1{r^2}\partial_r(r^2\partial_r\varphi)+\dfrac1{r^2\sin\theta}\partial_\theta(\sin\theta\,\partial_\theta\varphi)$；(2) Legendre 方程 $\dfrac{d}{dx}\big[(1-x^2)\dfrac{dP}{dx}\big]+l(l+1)P=0$。

    **第一步**（分离）：令 $\varphi=R(r)\Theta(\theta)$ 代入并乘以 $r^2/(R\Theta)$，$r$ 项与 $\theta$ 项必须各自为常数，记径向常数为 $l(l+1)$：$\dfrac{1}{R}\dfrac{d}{dr}\left(r^2\dfrac{dR}{dr}\right)=l(l+1)$，$-\dfrac{1}{\Theta\sin\theta}\dfrac{d}{d\theta}\left(\sin\theta\dfrac{d\Theta}{d\theta}\right)=l(l+1)$。后面解的正则性会迫使 $l$ 为非负整数。

    **第二步**（径向）：$r^2R_{rr}+2rR_r-l(l+1)R=0$，试解 $R=r^p$ 得 $p(p+1)=l(l+1)$，即 $p=l$ 或 $p=-(l+1)$。

    **第三步**（角向）：记 $x=\cos\theta$，角向方程化为 (2)；只有 $l$ 为非负整数时解才在 $x=\pm1$ 有界，这族有界解就是 $P_l(x)$。

    **结论**：径向两个幂次与角向 $P_l$ 相乘、按 $l$ 叠加，即为轴对称通解；$l=0$ 项给 $A_0+B_0/r$，是球对称的库仑项。 $\square$

## 3. 正交性：系数怎么被逐项提取

展开系数能逐项定出，是因为基本解族两两正交：把边界值乘上一个基函数再积分，除同阶项外全为零，剩下的比值就是系数。直角坐标用 $\sin(n\pi y/a)$，球坐标用 $P_l(\cos\theta)$，机制相同。

!!! abstract "命题 3.1（正交族定系数）"
    设 $\{u_n\}$ 是区间 $D$ 上带权 $w\ge0$ 的正交族：$\int_D w u_mu_n\,d\mu=N_n\delta_{mn}$（$N_n>0$），且 $f=\sum_nb_nu_n$ 一致收敛。则

    $$b_n=\frac{1}{N_n}\int_D w f u_n\,d\mu .$$

??? note "证明"
    **要证**：上式对每个 $n$ 成立。

    **已知**：展开式与正交性；级数可逐项积分。

    **第一步**（乘权函数再积分）：两边乘 $w u_k$，在 $D$ 上积分并逐项计算，$\int_D w f u_k\,d\mu=\sum_nb_n\int_D w u_nu_k\,d\mu=b_kN_k$。

    **第二步**（相除）：由 $N_k>0$，除以 $N_k$ 即得。

    **结论**：系数由边界值与基函数的内积唯一确定。 $\square$

三个常用族如下（正交关系与完备性见[特殊函数](../../math/math-physics/special-functions.md)）：

- **直角槽**：若 $f(y)=\sum_nb_n\sin(n\pi y/a)$，则 $\int_0^a\sin\frac{n\pi y}{a}\sin\frac{m\pi y}{a}dy=\frac a2\delta_{nm}$，故 $b_n=\frac2a\int_0^af(y)\sin\frac{n\pi y}{a}dy$。
- **球面**：若 $f(\theta)=\sum_lc_lP_l(\cos\theta)$，记 $x=\cos\theta$，则 $\int_{-1}^1P_lP_kdx=\frac2{2l+1}\delta_{lk}$，故 $c_l=\frac{2l+1}{2}\int_{-1}^1f(\arccos x)P_l(x)dx$。
- **圆柱**：$u_n=J_m(k_{mn}\rho)$，$w=\rho$，$k_{mn}R$ 取 $J_m$ 的零点；$\int_0^R\rho J_m(k_{mn}\rho)J_m(k_{ml}\rho)d\rho=N_n\delta_{nl}$，$N_n=\frac{R^2}{2}J_{m+1}(k_{mn}R)^2$。

这三行就是边界条件定系数的全部操作：槽的 $x=0$ 电位、球壳给定表面电位、柱面给定电位，都只需做一次加权积分。上述三个族都是完备的正交族，展开不是猜测；边界条件的不同只改变 $f$ 与积分区间。

## 4. 多导体系统的电容矩阵

单个导体的电容是一个数；两个以上导体时，每个导体的电量与所有导体的电势都有关。方程与边界条件都是线性的，因此这种关系只能是线性的——一组系数，也就是矩阵。

!!! abstract "定义 4.1（电容矩阵）"
    设 $n$ 个导体在真空中，各导体为等势体，电势为 $\varphi_i$，净电量为 $q_i$，取无穷远为零电势。线性性保证存在常数 $C_{ij}$ 使

    $$q_i=\sum_{j=1}^n C_{ij}\varphi_j .$$

    称 $C=(C_{ij})$ 为电容矩阵（capacitance matrix），矩阵元单位为 $\mathrm{F}$；$C_{ii}>0$，$C_{ij}\le0$（$i\ne j$）。升高导体 $j$ 的电势会把正电荷从导体 $i$ 上推走，这是非对角元非正的物理原因；$C_{ii}$ 是其余导体都接地时导体 $i$ 的电荷随自身电势的变化率。单个孤立球给出 $C=4\pi\varepsilon_0R$，其中 $\varepsilon_0=8.854\times10^{-12}\ \mathrm{C^2/(N\cdot m^2)}$ 为真空电容率（vacuum permittivity）。

把 $C_{ij}$ 改写为导体间部分电容的分解，以及超级电容器的工程应用，见[导体、电容与静电场能量](conductors-capacitors-energy.md)。

## 5. 对称性与正定性

电容矩阵的对称性来自互易，正定性来自静电能非负。两条性质使 $C$ 成为可以求逆、可以当能量二次型使用的矩阵。

!!! abstract "性质 5.1（静电互易关系）"
    设两组导体状态 $(\varphi_i,q_i)$ 与 $(\varphi_i',q_i')$ 都在真空中满足 Laplace 方程，且无穷远电势为零，则

    $$\sum_i q_i\varphi_i'=\sum_i q_i'\varphi_i .$$

??? note "证明"
    **要证**：上式。

    **已知**：(1) 导体外区域 $V$ 内 $\nabla^2\varphi=\nabla^2\varphi'=0$；(2) Green 第二恒等式 $\int_V(\varphi\nabla^2\varphi'-\varphi'\nabla^2\varphi)dV=\oint_{\partial V}(\varphi\partial_n\varphi'-\varphi'\partial_n\varphi)dS$；(3) 导体表面 $S_i$ 上 $\varphi=\varphi_i$、$\varphi'=\varphi_i'$ 为常数，$\hat{\boldsymbol n}$ 由 $V$ 指向导体，$\partial_n=\hat{\boldsymbol n}\cdot\nabla$，$q_i=\varepsilon_0\oint_{S_i}\partial_n\varphi\,dS$；(4) 无穷远边界上两电势按 $1/r$ 衰减，边界项为零。

    **第一步**（体内项消失）：由 (1)，左端体积分为零。

    **第二步**（导体面化为电荷）：把 $\varphi=\varphi_i$ 提出积分，边界项为 $\sum_i(\varphi_i\,\varepsilon_0\oint_{S_i}\partial_n\varphi'\,dS-\varphi_i'\,\varepsilon_0\oint_{S_i}\partial_n\varphi\,dS)=\sum_i(\varphi_iq_i'-\varphi_i'q_i)=0$。

    **结论**：移项得 $\sum_iq_i\varphi_i'=\sum_iq_i'\varphi_i$。 $\square$

!!! abstract "定理 5.1（电容矩阵的对称性与正定性）"
    电容矩阵满足 $C_{ij}=C_{ji}$，并且对任意不全为零的 $\boldsymbol\varphi=(\varphi_1,\dots,\varphi_n)$，记导体外全部空间为 $V$，有

    $$\frac12\sum_{i,j}C_{ij}\varphi_i\varphi_j=\frac12\sum_i q_i\varphi_i=\frac{\varepsilon_0}{2}\int_V|\boldsymbol E|^2\,dV>0 ,$$

    其中 $\boldsymbol E=-\nabla\varphi$ 为电场强度。故 $C$ 对称正定、可逆；记 $P=C^{-1}$ 为电势系数矩阵（potential coefficient matrix），则 $P$ 也对称正定，$\varphi_i=\sum_jP_{ij}q_j$。

??? note "证明"
    **要证**：$C_{ij}=C_{ji}$，且上式二次型在非零 $\boldsymbol\varphi$ 上为正。

    **已知**：(1) $q_i=\sum_jC_{ij}\varphi_j$（定义 4.1）；(2) 互易关系（性质 5.1）；(3) 静电能 $W=\frac12\sum_iq_i\varphi_i=\frac{\varepsilon_0}{2}\int_V|\boldsymbol E|^2\,dV$（见[导体、电容与静电场能量](conductors-capacitors-energy.md)）。

    **第一步**（对称性）：取状态 A 为 $\varphi_1=1$、其余为零，其电量 $q_i=C_{i1}$；状态 B 为 $\varphi_2'=1$、其余为零，其电量 $q_i'=C_{i2}$。代入互易关系得 $C_{21}=C_{12}$，对任意下标同理，故 $C_{ij}=C_{ji}$。

    **第二步**（正定性）：若 $\boldsymbol\varphi\ne0$，则至少一个导体电势非零。若 $\boldsymbol E\equiv0$，则每个无源区域中 $\varphi$ 为常数；无穷远所在区域常数为零，电势在导体面上连续把零逐层传到被包围的区域，故所有 $\varphi_i=0$，与 $\boldsymbol\varphi\ne0$ 矛盾；于是积分严格为正。

    **第三步**（求逆）：$C$ 对称正定，故可逆，$P=C^{-1}$ 存在；正定矩阵的逆仍对称正定。

    **结论**：$C$ 对称正定，$P$ 亦对称正定，电势系数矩阵满足 $\varphi_i=\sum_jP_{ij}q_j$。 $\square$

## 6. 两导体系统的互电容

只有两个导体时，对称性把 $2\times2$ 矩阵压到三个独立元素；通常所说的电容并不是 $C_{11}$，而是等量异号状态下 $Q/U$，它是三个元素的组合。下面把定义与组合式写清楚，并说明什么时候才退化为对称的 $\pm C$ 矩阵。

!!! abstract "定义 6.1（两导体系统的互电容）"
    真空中的两个导体（无第三导体与外加电场）带等量异号电量 $q_1=Q$、$q_2=-Q$，电势差为 $U=\varphi_1-\varphi_2$，定义

    $$C=\frac{Q}{U}.$$

    称 $C$ 为互电容（mutual capacitance）。真空中它只由导体几何与相对位置决定；$q_1+q_2=0$ 把无穷远参考下的共同电势固定住，因此 $C$ 与绝对电势无关。

!!! abstract "定理 6.1（两导体互电容与电容矩阵）"
    在有限的两导体系统中，记 $D=C_{11}+C_{22}+2C_{12}$，则

    $$C=\frac{C_{11}C_{22}-C_{12}^2}{C_{11}+C_{22}+2C_{12}} .$$

    由定理 5.1 的正定性，分子与分母都为正，故 $C>0$。

??? note "推导"
    **要证**：上式。

    **已知**：(1) $q_1=C_{11}\varphi_1+C_{12}\varphi_2$，$q_2=C_{12}\varphi_1+C_{22}\varphi_2$（定义 4.1 与定理 5.1）；(2) $q_1=Q$、$q_2=-Q$、$U=\varphi_1-\varphi_2$；(3) $C$ 对称正定。

    **第一步**（用 $U$ 消去 $\varphi_2$）：写 $\varphi_1=\varphi_2+U$，代入 $q_1+q_2=0$：

    $$(C_{11}+2C_{12}+C_{22})\varphi_2+(C_{11}+C_{12})U=0,$$

    得 $\varphi_2=-\dfrac{(C_{11}+C_{12})U}{D}$。

    **第二步**（求 $Q$）：$Q=q_1=(C_{11}+C_{12})\varphi_2+C_{11}U=\dfrac{C_{11}C_{22}-C_{12}^2}{D}U$，故 $Q/U$ 即定理中的 $C$。

    **第三步**（正性）：$D>0$ 且 $\det C=C_{11}C_{22}-C_{12}^2>0$（定理 5.1），故 $C>0$。

    **结论**：互电容由三个独立矩阵元按上式组合而成，且 $C>0$。 $\square$

一般 $C\ne C_{11}$：有限导体时 $C$ 正定，$D>0$，上式有效。固定 $C=Q/U$ 的两终点理想化（场全在两导体间，$C_{11}+C_{12}=C_{22}+C_{12}=0$）会使 $D=0$，此时上式成为 $0/0$，只能回到定义：$C_{11}=C_{22}=-C_{12}=:C$，矩阵的对角元为 $C$、非对角元为 $-C$，且奇异；忽略边缘效应的平行板属于这个模型。

## 例题

!!! example "例 1.1（分离变量：直角槽的电位分布）"
    两块半无限大接地平板位于 $y=0$ 与 $y=a$，张在 $x>0$；用绝缘隔板把 $x=0$ 处两板之间维持在电位 $V_0$。求槽内电位，并算出 $(x,y)=(a,a/2)$ 处的值。

??? note "解答"
    **第一步**（分离）：由定理 1.1，$y$ 方向须在 $y=0,a$ 处为零，故取振荡解；$x$ 方向须随 $x$ 衰减，故取指数解：

    $$\varphi=\sum_{n=1}^{\infty}b_n\sin\frac{n\pi y}{a}\,e^{-n\pi x/a}.$$

    **第二步**（定系数）：$x=0$ 处 $\varphi=V_0$ 的 Fourier 正弦级数为 $\dfrac{4V_0}{\pi}\big(\sin\dfrac{\pi y}{a}+\dfrac13\sin\dfrac{3\pi y}{a}+\cdots\big)$，故 $b_n=4V_0/(n\pi)$（奇数 $n$），偶数 $n$ 的系数为零。

    **第三步**（数值）：在 $x=a$、$y=a/2$ 处 $\sin(n\pi/2)$ 依次为 $1,-1,1,\ldots$，故

    $$\varphi\approx\frac{4V_0}{\pi}\left(e^{-\pi}-\frac13e^{-3\pi}\right)\approx1.273\times(0.04321-0.00003)V_0\approx0.055V_0 .$$

    **第四步**（核对）：级数在 $y=0,a$ 上逐项为零；$x\to\infty$ 时被首项主导，$\varphi\to0$；$x=0$ 处回到 $V_0$ 的 Fourier 级数。三条边界都对上，由唯一性定理这就是唯一解。 $\square$

!!! example "例 1.2（两导体互电容：同心球壳）"
    同心球壳内半径 $R_1=5.0\ \mathrm{cm}$、外半径 $R_2=10.0\ \mathrm{cm}$，外球外表面暴露在真空中。求两球间的互电容与 $2\times2$ 电容矩阵；若外球接地且内球带 $Q=1.0\ \mathrm{nC}$，求电势差。

??? note "解答"
    **第一步**（球间场与电压）：两球间取半径 $r$ 的同心球面作高斯面，得 $E=Q/(4\pi\varepsilon_0r^2)$；电势差 $U=\dfrac{Q}{4\pi\varepsilon_0}\left(\dfrac1{R_1}-\dfrac1{R_2}\right)$。由定义 6.1，

    $$C=\frac{Q}{U}=\frac{4\pi\varepsilon_0R_1R_2}{R_2-R_1}=\frac{4\pi(8.854\times10^{-12})(0.050)(0.100)}{0.050}\approx1.11\times10^{-11}\ \mathrm{F}.$$

    **第二步**（矩阵）：取无穷远为零电势。令内球电势为 $1$、外球接地，两球间场给出 $C_{11}=C$、$C_{12}=C_{21}=-C$；令内球接地、外球电势为 $1$，两球间场仍由同一 $C$ 决定，外球外表面另有电荷 $4\pi\varepsilon_0R_2$，故 $C_{22}=C+4\pi\varepsilon_0R_2\approx2.23\times10^{-11}\ \mathrm{F}$。

    **第三步**（数值）：外球接地时 $U=Q/C=(1.0\times10^{-9})/(1.11\times10^{-11})\approx89.9\ \mathrm{V}$。

    **第四步**（核对）：令 $R_2\to\infty$，$C\to4\pi\varepsilon_0R_1\approx5.56\times10^{-12}\ \mathrm{F}$，正是孤立球的电容；$R_2=2R_1$ 时互电容是孤立球的两倍，与内球靠近外球后等量异号电荷被拉近、储能减半一致。 $\square$

## 习题

1. 半径 $R$ 的导体球置于均匀外场 $\boldsymbol E_0=E_0\hat{\boldsymbol z}$ 中，球不接地、净电荷为零。用定理 2.2 求球外电势、表面电荷密度与等效偶极矩，并说明球面场强在何处最大。
2. 同轴圆柱电容器内半径 $R_1$、外半径 $R_2$、长 $L\gg R_2$，用定理 2.1 的 $\varphi=A+B\ln\rho$ 求单位长度电容，并说明它对应分离常数 $k=0$ 的那一支。

??? note "习题答案"
    **1.** 远场要求 $\varphi\to-E_0r\cos\theta$，故 $l=1$ 项 $A_1=-E_0$、其余 $A_l=0$；球面 $\varphi(R,\theta)=0$ 迫使 $B_1=E_0R^3$、其余 $B_l=0$。于是

    $$\varphi=-E_0\left(r-\frac{R^3}{r^2}\right)\cos\theta,\qquad \sigma=3\varepsilon_0E_0\cos\theta .$$

    其中 $\sigma$ 为表面电荷密度；球面径向场强 $E_r=3E_0\cos\theta$，在两极（$\theta=0,\pi$）最大、为未扰动场的三倍，在赤道等于零；$\oint\sigma\,dS=0$ 与净电荷为零自洽；等效偶极矩 $p=4\pi\varepsilon_0R^3E_0$。

    **2.** 轴对称且沿轴平移不变时 $k=0$，径向方程化为 $(\rho R')'=0$，故 $\varphi=A+B\ln\rho$。取 $\varphi(R_1)=U$、$\varphi(R_2)=0$ 得 $B=-U/\ln(R_2/R_1)$；内柱面电荷由高斯定理给出，单位长度电量 $\lambda=2\pi\varepsilon_0U/\ln(R_2/R_1)$，故

    $$\frac{C}{L}=\frac{\lambda}{U}=\frac{2\pi\varepsilon_0}{\ln(R_2/R_1)} .$$

    这与孤立球的 $1/R$ 型结果不同，$\ln$ 正是柱坐标零分离常数那一支的指纹。

## 相关页面

- [镜像法与 Green 函数](boundary-value-images-green.md)：边界能反射时的构造路线，与本页的级数路线互补。
- [静电场：库仑定律、高斯定理与电势](electrostatics.md)：电势、电容与导体静电平衡的由来。
- [电磁学](index.md)：本区各页的总览与阅读顺序。
