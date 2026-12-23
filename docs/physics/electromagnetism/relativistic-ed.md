# 狭义相对论电动力学

电场与磁场并非彼此独立的对象，而是同一个反对称张量在不同参考系下的分量。本页把麦克斯韦方程组、场的变换、能量动量守恒与带电粒子的运动写成 Lorentz 协变的形式，并给出两个不变量。

!!! tip "前置与后续"
    - 前置：[麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](maxwell-waves.md)（三维形式的方程与坡印廷矢量）、[电磁辐射：推迟势、多极辐射与辐射反作用](radiation.md)（推迟势与 Liénard–Wiechert 势）
    - 后续：[运动电荷的场：推迟势、辐射与辐射阻尼](moving-charges-fields.md)（把场用到单电荷与辐射谱）、[相对论性电子方程与自旋](../qm/dirac-equation.md)（相对论性波动方程与自旋）

## 1. 时空、四维矢量与 Lorentz 变换

取时空坐标 $x^\mu=(ct,\boldsymbol x)$，其中 $c\approx2.998\times10^8\ \mathrm{m/s}$ 为真空光速；度规 $\eta_{\mu\nu}=\operatorname{diag}(1,-1,-1,-1)$，于是 $x_\mu=\eta_{\mu\nu}x^\nu=(ct,-\boldsymbol x)$。记 $\partial_\mu=\partial/\partial x^\mu$、$\partial^\mu=\partial/\partial x_\mu$，下面用 Einstein 求和约定。

!!! abstract "定义 1.1（Lorentz 变换）"
    线性变换 $x'^\mu=\Lambda^\mu{}_{\nu}x^\nu$ 若满足

    $$\Lambda^\alpha{}_{\mu}\eta_{\alpha\beta}\Lambda^\beta{}_{\nu}=\eta_{\mu\nu},$$

    则称 $\Lambda$ 为 **Lorentz 变换**（Lorentz transformation）。沿 $x$ 轴以速度 $v$ 的 boost 中，记 $\beta=v/c$、$\gamma=1/\sqrt{1-\beta^2}$，有

    $$ct'=\gamma(ct-\beta x),\qquad x'=\gamma(x-\beta ct),\qquad y'=y,\qquad z'=z.$$

!!! abstract "定理 1.1（四维内积的不变性）"
    对任意 Lorentz 变换，$s^2=c^2t^2-|\boldsymbol x|^2$ 不变；更一般地，任意两个四维矢量 $A^\mu,B^\mu$ 的内积 $A_\mu B^\mu$ 不变。

??? note "证明"
    **要证**：$\eta_{\mu\nu}A'^\mu B'^\nu=\eta_{\mu\nu}A^\mu B^\nu$。

    **已知**：定义 1.1 的矩阵形式 $\Lambda^{\mathsf T}\eta\Lambda=\eta$。

    **第一步**（代入）：$A'^\mu=\Lambda^\mu{}_{\alpha}A^\alpha$、$B'^\nu=\Lambda^\nu{}_{\beta}B^\beta$，故 $\eta_{\mu\nu}A'^\mu B'^\nu=\eta_{\mu\nu}\Lambda^\mu{}_{\alpha}\Lambda^\nu{}_{\beta}A^\alpha B^\beta$。

    **第二步**（换出度规）：括号中的组合按定义 1.1 为 $\eta_{\alpha\beta}$，于是右端化为 $\eta_{\alpha\beta}A^\alpha B^\beta=A_\alpha B^\alpha$。

    **结论**：$A_\mu B^\mu$ 是 Lorentz 标量；取 $A=B=x$ 即得 $s^2$ 不变。 $\square$

!!! abstract "定义 1.2（四维势与四维电流）"
    四维势（four-potential）与四维电流密度（four-current density）为

    $$A^\mu=\left(\frac{\varphi}{c},\boldsymbol A\right),\qquad J^\mu=(c\rho,\boldsymbol J),$$

    其中 $\varphi$ 为标势、$\boldsymbol A$ 为矢势，$\rho$ 为电荷体密度、$\boldsymbol J$ 为电流密度。

连续性方程写成 $\partial_\mu J^\mu=0$，即 $\partial_t\rho+\nabla\cdot\boldsymbol J=0$；两边同为四维对象，换参考系不改变形式。

## 2. 场强张量与协变麦克斯韦方程组

三维的电场与磁场会随参考系混合。本节把它们装进一个反对称张量，再把麦克斯韦方程组分成含源与无源两组，各写成一个张量方程。

!!! abstract "定义 2.1（电磁场张量）"
    由四维势定义**电磁场张量**（electromagnetic field tensor）

    $$F^{\mu\nu}=\partial^\mu A^\nu-\partial^\nu A^\mu,$$

    在 $i,j,k=1,2,3$ 下（$\varepsilon^{ijk}$ 为 Levi-Civita 符号，$\varepsilon^{123}=1$），其分量可与电场强度（electric field strength）$\boldsymbol E$ 和磁感应强度（magnetic induction）$\boldsymbol B$ 对应为 $F^{0i}=-E^i/c$、$F^{ij}=-\varepsilon^{ijk}B^k$；等价地

    $$F^{\mu\nu}=\begin{pmatrix}0 & -E_x/c & -E_y/c & -E_z/c\\ E_x/c & 0 & -B_z & B_y\\ E_y/c & B_z & 0 & -B_x\\ E_z/c & -B_y & B_x & 0\end{pmatrix}.$$

    以下记 $E=|\boldsymbol E|$、$B=|\boldsymbol B|$。

!!! abstract "定理 2.1（含源麦克斯韦方程）"
    取 $\varepsilon_0=8.854\times10^{-12}\ \mathrm{C^2/(N\cdot m^2)}$、$\mu_0=4\pi\times10^{-7}\ \mathrm{H/m}$，且 $c=1/\sqrt{\mu_0\varepsilon_0}$。张量方程

    $$\partial_\mu F^{\mu\nu}=\mu_0J^\nu$$

    等价于高斯定理 $\nabla\cdot\boldsymbol E=\rho/\varepsilon_0$ 与安培-麦克斯韦定律 $\nabla\times\boldsymbol B-\mu_0\varepsilon_0\partial_t\boldsymbol E=\mu_0\boldsymbol J$。

??? note "证明"
    **要证**：$\partial_\mu F^{\mu\nu}=\mu_0J^\nu$ 的 $\nu=0$ 与 $\nu=i$ 分量分别给出上述两式。

    **已知**：定义 2.1 的分量；$\partial_0=\frac1c\partial_t$、$\partial_i=\partial/\partial x^i$；$J^0=c\rho$。

    **第一步**（$\nu=0$）：$\partial_\mu F^{\mu0}=\partial_iF^{i0}=\partial_i(E^i/c)=\frac1c\nabla\cdot\boldsymbol E$，而右端为 $\mu_0c\rho$，故 $\nabla\cdot\boldsymbol E=\mu_0c^2\rho=\rho/\varepsilon_0$。

    **第二步**（$\nu=i$）：$\partial_\mu F^{\mu i}=\partial_0F^{0i}+\partial_jF^{ji}=-\frac{1}{c^2}\partial_tE^i+(\nabla\times\boldsymbol B)^i$，其中用到 $\partial_j(\varepsilon^{jik}B^k)=-(\nabla\times\boldsymbol B)^i$。令其等于 $\mu_0J^i$，得 $\nabla\times\boldsymbol B-\mu_0\varepsilon_0\partial_t\boldsymbol E=\mu_0\boldsymbol J$。

    **结论**：一个张量方程的四组分量正好给出高斯定理与安培-麦克斯韦定律。 $\square$

!!! abstract "定理 2.2（无源麦克斯韦方程）"
    令对偶张量（dual tensor）$\tilde F^{\mu\nu}=\frac12\varepsilon^{\mu\nu\alpha\beta}F_{\alpha\beta}$（$\varepsilon^{\mu\nu\alpha\beta}$ 为四维 Levi-Civita 符号，取 $\varepsilon^{0123}=1$），则 $\partial_\mu\tilde F^{\mu\nu}=0$ 等价于 $\nabla\cdot\boldsymbol B=0$ 与法拉第电磁感应定律 $\nabla\times\boldsymbol E+\partial_t\boldsymbol B=0$。

??? note "证明"
    **要证**：$\tilde F^{\mu\nu}$ 的分量给出上述两个三维方程。

    **已知**：定义 2.1 与 $\varepsilon^{0123}=1$；由定义 2.1 有 $F_{0i}=E^i/c$、$F_{ij}=-\varepsilon^{ijk}B^k$。

    **第一步**（对偶分量）：$\tilde F^{0i}=\frac12\varepsilon^{0ijk}F_{jk}=-B^i$；$\tilde F^{ij}=\frac12(\varepsilon^{ij0k}F_{0k}+\varepsilon^{ijk0}F_{k0})=\varepsilon^{ijk}E^k/c$。

    **第二步**（取散度）：$\nu=0$ 给 $\partial_i\tilde F^{i0}=\partial_iB^i=\nabla\cdot\boldsymbol B=0$；$\nu=i$ 给 $\partial_0\tilde F^{0i}+\partial_j\tilde F^{ji}=-\frac1c\partial_tB^i-\frac1c(\nabla\times\boldsymbol E)^i=0$，即 $\nabla\times\boldsymbol E+\partial_t\boldsymbol B=0$。

    **结论**：磁单极不存在与法拉第电磁感应定律由同一个无源张量方程概括。 $\square$

## 3. 场的变换与运动电荷的场

同一组源在不同参考系中给出的 $\boldsymbol E$、$\boldsymbol B$ 不同。本节先给纵向与横向分量的变换，再用它把静止点电荷的库仑场变换到实验室系。

!!! abstract "定理 3.1（场的 Lorentz 变换）"
    设 $S'$ 相对 $S$ 以速度 $\boldsymbol v$ 运动。把 $\boldsymbol E$、$\boldsymbol B$ 分解为平行与垂直于 $\boldsymbol v$ 的分量，则

    $$\boldsymbol E'_\parallel=\boldsymbol E_\parallel,\qquad \boldsymbol E'_\perp=\gamma(\boldsymbol E_\perp+\boldsymbol v\times\boldsymbol B),$$

    $$\boldsymbol B'_\parallel=\boldsymbol B_\parallel,\qquad \boldsymbol B'_\perp=\gamma\left(\boldsymbol B_\perp-\frac{1}{c^2}\boldsymbol v\times\boldsymbol E\right).$$

??? note "证明"
    **要证**：上四式与 $F'^{\mu\nu}=\Lambda^\mu{}_{\alpha}\Lambda^\nu{}_{\beta}F^{\alpha\beta}$ 的分量一致。

    **已知**：boost 矩阵的 $\Lambda^0{}_0=\Lambda^1{}_1=\gamma$、$\Lambda^0{}_1=\Lambda^1{}_0=-\gamma\beta$，其余分量在相应行、列指标相同时为 $1$，不同时为 $0$；取坐标轴使 $\boldsymbol v\parallel\hat{\boldsymbol x}$。

    **第一步**（纵向不变）：由 $F'^{23}=F^{23}$ 得 $B'_x=B_x$；由 $F'^{01}=\gamma^2(F^{01}+\beta^2F^{10})=\gamma^2(1-\beta^2)F^{01}=F^{01}$ 得 $E'_x=E_x$。

    **第二步**（横向电场）：$F'^{02}=\gamma F^{02}-\gamma\beta F^{12}$，即 $-E'_y/c=-\gamma E_y/c+\gamma\beta B_z$，得 $E'_y=\gamma(E_y-vB_z)=(\boldsymbol E_\perp+\boldsymbol v\times\boldsymbol B)_y$。

    **第三步**（横向磁场）：$F'^{12}=\gamma F^{12}-\gamma\beta F^{02}$，即 $-B'_z=-\gamma B_z+\gamma\beta E_y/c$，得 $B'_z=\gamma(B_z-vE_y/c^2)$。

    **结论**：纵向分量不变，横向分量以 $\gamma$ 混合；$\boldsymbol E$ 与 $\boldsymbol B$ 在同一矩阵中互相转化。 $\square$

!!! abstract "定理 3.2（匀速运动点电荷的场）"
    电荷 $q$ 以速度 $\boldsymbol v$ 匀速运动，在观测时刻由电荷指向观测点的位置矢量为 $\boldsymbol r$、与 $\boldsymbol v$ 的夹角为 $\theta$，则

    $$\boldsymbol E=\frac{q}{4\pi\varepsilon_0}\frac{1-\beta^2}{(1-\beta^2\sin^2\theta)^{3/2}}\frac{\boldsymbol r}{r^3},\qquad \boldsymbol B=\frac{1}{c^2}\boldsymbol v\times\boldsymbol E.$$

??? note "证明"
    **要证**：把静止系的库仑场用定理 3.1 变换到实验室系，即得上述两式。

    **已知**：静止系 $S'$ 中 $\boldsymbol E'=\frac{q}{4\pi\varepsilon_0}\frac{\boldsymbol r'}{r'^3}$、$\boldsymbol B'=0$；纵向长度收缩给出 $r'_\parallel=\gamma r_\parallel$、$\boldsymbol r'_\perp=\boldsymbol r_\perp$。

    **第一步**（反变换）：$\boldsymbol E_\parallel=\boldsymbol E'_\parallel$、$\boldsymbol E_\perp=\gamma\boldsymbol E'_\perp$，故 $\boldsymbol E=\frac{q}{4\pi\varepsilon_0}\frac{\gamma\boldsymbol r}{r'^3}$。

    **第二步**（距离关系）：$r'^2=\gamma^2r^2\cos^2\theta+r^2\sin^2\theta=r^2\gamma^2(1-\beta^2\sin^2\theta)$。

    **第三步**（代入与磁场）：代入得 $\boldsymbol E$ 的系数 $(1-\beta^2)/(1-\beta^2\sin^2\theta)^{3/2}$；由 $\boldsymbol B_\perp=\gamma\boldsymbol v\times\boldsymbol E'_\perp/c^2$ 与 $\boldsymbol E'_\perp=\boldsymbol E_\perp/\gamma$ 得 $\boldsymbol B=\boldsymbol v\times\boldsymbol E/c^2$。

    **结论**：横向（$\theta=\pi/2$）场比库仑场强 $\gamma$ 倍，纵向（$\theta=0$）压为 $1/\gamma^2$；等速运动不产生辐射。 $\square$

## 4. 能量动量张量与辐射压

场不仅携带能量，也携带动量。本节把能量密度、能流与动量流装进一个对称张量，由协变方程得到局域守恒，再读出平面波与各向同性辐射的压强。

!!! abstract "定义 4.1（电磁场的能量动量张量）"
    定义**能量动量张量**（energy-momentum tensor）

    $$T^{\mu\nu}=\frac{1}{\mu_0}\left(-F^{\mu\alpha}F^\nu{}_\alpha+\frac14\eta^{\mu\nu}F_{\alpha\beta}F^{\alpha\beta}\right).$$

    其分量为：$T^{00}=u=\frac{\varepsilon_0}{2}E^2+\frac{1}{2\mu_0}B^2$ 为能量密度；$T^{0i}=S^i/c$，其中 $\boldsymbol S=\frac{1}{\mu_0}\boldsymbol E\times\boldsymbol B$ 为坡印廷矢量（Poynting vector）；$T^{ij}=-\sigma^{ij}$，其中 $\sigma^{ij}=\varepsilon_0(E^iE^j-\frac12\delta^{ij}E^2)+\frac{1}{\mu_0}(B^iB^j-\frac12\delta^{ij}B^2)$ 为 Maxwell 应力张量（Maxwell stress tensor），$\delta^{ij}$ 为 Kronecker 符号。

!!! abstract "定理 4.1（能量动量守恒）"

    $$\partial_\nu T^{\mu\nu}=-F^{\mu\nu}J_\nu.$$

??? note "证明"
    **要证**：$\partial_\nu T^{\mu\nu}=-F^{\mu\nu}J_\nu$。

    **已知**：定义 4.1；含源方程 $\partial_\mu F^{\mu\nu}=\mu_0J^\nu$（定理 2.1）；无源方程给出的 Bianchi 恒等式 $\partial^\mu F^{\alpha\beta}+\partial^\alpha F^{\beta\mu}+\partial^\beta F^{\mu\alpha}=0$（定理 2.2）。

    **第一步**（求导）：$\mu_0\partial_\nu T^{\mu\nu}=-\partial_\nu F^{\mu\alpha}F^\nu{}_\alpha-F^{\mu\alpha}\partial_\nu F^\nu{}_\alpha+\frac14\partial^\mu(F_{\alpha\beta}F^{\alpha\beta})$。

    **第二步**（用 Bianchi 恒等式消去）：由上述恒等式得 $\frac12F_{\alpha\beta}\partial^\mu F^{\alpha\beta}=F_{\alpha\beta}\partial^\alpha F^{\mu\beta}=F^\nu{}_\alpha\partial_\nu F^{\mu\alpha}$，故第一项与第三项相消。

    **第三步**（代回含源方程）：只剩 $\partial_\nu T^{\mu\nu}=-\frac{1}{\mu_0}F^{\mu\alpha}\partial_\nu F^\nu{}_\alpha=-F^{\mu\alpha}J_\alpha=-F^{\mu\nu}J_\nu$。

    **结论**：$\mu=0$ 分量为能量守恒，$\mu=i$ 分量为动量守恒，右端是场对电荷的功率与力。 $\square$

!!! abstract "定理 4.2（辐射压）"
    平面电磁波的能量密度 $u$ 与辐射压 $p$ 满足 $p=u$；各向同性的辐射场满足 $p=u/3$。

??? note "证明"
    **要证**：由 $T^{ij}$ 的动量流给出这两个比值。

    **已知**：定义 4.1；平面波中 $B=E/c$、$\boldsymbol E\perp\boldsymbol B\perp\hat{\boldsymbol k}$，$\hat{\boldsymbol k}$ 为传播方向的单位矢量。

    **第一步**（平面波）：取 $\hat{\boldsymbol k}=\hat{\boldsymbol x}$、$\boldsymbol E=E\hat{\boldsymbol y}$，则 $\boldsymbol B=(E/c)\hat{\boldsymbol z}$，故 $T^{xx}=-\sigma^{xx}=\frac12(\varepsilon_0E^2+B^2/\mu_0)=u$，非对角分量为零；沿传播方向的动量流给出 $p=u$。

    **第二步**（各向同性）：沿各方向的辐射均匀分布时 $T^{xx}=u\langle\cos^2\alpha\rangle=u/3$，其中 $\alpha$ 为传播方向与 $x$ 轴的夹角，故 $p=u/3$。

    **结论**：$p=u$ 与 $p=u/3$ 是同一张量在不同对称性下的两个特例。 $\square$

## 5. 相对论带电粒子的运动

协变方程把 Lorentz 力与能量变化合并成一条。本节先定义四维速度与四维动量，再由场强张量写出运动方程，并解出均匀磁场中的回旋。

!!! abstract "定义 5.1（四维速度与四维动量）"
    以固有时（proper time）$\tau$ 定义**四维速度**（four-velocity）与**四维动量**（four-momentum）

    $$u^\mu=\frac{dx^\mu}{d\tau}=\gamma(c,\boldsymbol v),\qquad p^\mu=mu^\mu=(\gamma mc,\gamma m\boldsymbol v),$$

    其中 $m$ 为静止质量。$p^0=E_{\rm tot}/c$ 给出总能量，$\boldsymbol p=\gamma m\boldsymbol v$ 给出动量，且 $p_\mu p^\mu=m^2c^2$，即 $E_{\rm tot}^2=p^2c^2+m^2c^4$。

!!! abstract "定理 5.1（相对论运动方程）"

    $$\frac{dp^\mu}{d\tau}=qF^{\mu\nu}u_\nu,$$

    其空间分量为 $\frac{d\boldsymbol p}{dt}=q(\boldsymbol E+\boldsymbol v\times\boldsymbol B)$，时间分量为 $\frac{dE_{\rm tot}}{dt}=q\boldsymbol v\cdot\boldsymbol E$。

??? note "证明"
    **要证**：协变方程的分量给出上述三维运动方程与能量方程。

    **已知**：定义 2.1 的分量；定义 5.1 的 $u^\mu=\gamma(c,\boldsymbol v)$；$\frac{d}{d\tau}=\gamma\frac{d}{dt}$。

    **第一步**（空间分量）：$qF^{i\nu}u_\nu=q(F^{i0}u_0+F^{ij}u_j)=q\gamma(E^i+\varepsilon^{ijk}B^kv^j)=q\gamma(\boldsymbol E+\boldsymbol v\times\boldsymbol B)^i$，除以 $\gamma$ 即得三维方程。

    **第二步**（时间分量）：$qF^{0\nu}u_\nu=q\gamma\boldsymbol E\cdot\boldsymbol v/c$，而左端为 $\gamma\frac1c\frac{dE_{\rm tot}}{dt}$，故 $\frac{dE_{\rm tot}}{dt}=q\boldsymbol v\cdot\boldsymbol E$。

    **结论**：磁场不做功、只改变动量方向；电场改变能量。这两件事在同一方程的两个分量中。 $\square$

!!! abstract "定理 5.2（相对论回旋频率）"
    在均匀磁场 $\boldsymbol B$ 中，带电粒子的回旋角频率与半径分别为

    $$\omega=\frac{|q|B}{\gamma m},\qquad r=\frac{\gamma m v_\perp}{|q|B},$$

    其中 $B=|\boldsymbol B|$，$v_\perp$ 为速度垂直于 $\boldsymbol B$ 的分量。

??? note "证明"
    **要证**：由定理 5.1 导出上述频率与半径。

    **已知**：定理 5.1 的空间方程 $\frac{d\boldsymbol p}{dt}=q\boldsymbol v\times\boldsymbol B$（取 $\boldsymbol E=0$）；磁场不做功故 $\gamma$ 不变。

    **第一步**（速率不变）：取 $\boldsymbol B=B\hat{\boldsymbol z}$，令 $\boldsymbol p_\perp=\gamma m\boldsymbol v_\perp$；两边与 $\boldsymbol v_\perp$ 点乘得 $\frac12\gamma m\,d(v_\perp^2)/dt=0$，故 $v_\perp$ 不变。

    **第二步**（圆周运动）：等速圆周运动有 $|d\boldsymbol p_\perp/dt|=\gamma m v_\perp\omega$，而右端大小为 $|q|Bv_\perp$，故 $\omega=|q|B/(\gamma m)$；由 $r=v_\perp/\omega$ 得 $r=\gamma mv_\perp/(|q|B)$。

    **结论**：回旋角频率为经典值的 $1/\gamma$，同步加速器需要随能量调频。 $\square$

## 6. 两个 Lorentz 不变量

并非所有组合都随参考系变化。把场张量与其对偶缩并，得到两个在任意参考系中相同的标量，它们给出「是否存在一个参考系使电场或磁场消失」的判据。

!!! abstract "定理 6.1（两个不变量）"

    $$F_{\mu\nu}F^{\mu\nu}=2\left(B^2-\frac{E^2}{c^2}\right),\qquad \tilde F_{\mu\nu}F^{\mu\nu}=-\frac{4}{c}\boldsymbol E\cdot\boldsymbol B.$$

??? note "证明"
    **要证**：直接按定义 2.1 的分量缩并得到上述两式。

    **已知**：$F^{0i}=-E^i/c$、$F^{ij}=-\varepsilon^{ijk}B^k$；$\tilde F^{0i}=-B^i$、$\tilde F^{ij}=\varepsilon^{ijk}E^k/c$（取 $\varepsilon^{0123}=1$），故 $\tilde F_{0i}=B^i$、$\tilde F_{ij}=\varepsilon^{ijk}E^k/c$。

    **第一步**（第一式）：$F_{\mu\nu}F^{\mu\nu}=2\sum_iF_{0i}F^{0i}+\sum_{i,j}F_{ij}F^{ij}=-2E^2/c^2+2B^2$，其中用到 $\varepsilon^{ijk}\varepsilon^{ijl}=2\delta^{kl}$。

    **第二步**（第二式）：$\tilde F_{\mu\nu}F^{\mu\nu}=2\sum_i\tilde F_{0i}F^{0i}+\sum_{i,j}\tilde F_{ij}F^{ij}=-2\boldsymbol E\cdot\boldsymbol B/c-2\boldsymbol E\cdot\boldsymbol B/c=-4\boldsymbol E\cdot\boldsymbol B/c$。

    **结论**：两式在任何参考系中相同，故 $\boldsymbol E\cdot\boldsymbol B=0$ 与 $E^2=c^2B^2$ 都是参考系无关的判据。 $\square$

!!! abstract "推论 6.1（可消去一个场的条件）"
    若 $\boldsymbol E\cdot\boldsymbol B=0$ 且 $E<cB$，存在参考系使 $\boldsymbol E'=0$；若 $\boldsymbol E\cdot\boldsymbol B=0$ 且 $E>cB$，存在参考系使 $\boldsymbol B'=0$。否则两个场在任何参考系中都同时非零。

??? note "证明"
    **要证**：沿 $\boldsymbol E\times\boldsymbol B$ 方向作适当 boost，可令 $\boldsymbol E'$ 或 $\boldsymbol B'$ 为零。

    **已知**：定理 3.1 的变换式；$\boldsymbol E\cdot\boldsymbol B=0$ 时 $\boldsymbol E\perp\boldsymbol B$；记 $\hat{\boldsymbol E}=\boldsymbol E/E$、$\hat{\boldsymbol B}=\boldsymbol B/B$。

    **第一步**（消去电场）：取 $\boldsymbol v=v\hat{\boldsymbol n}$、$\hat{\boldsymbol n}=\hat{\boldsymbol E}\times\hat{\boldsymbol B}$。由 $\hat{\boldsymbol n}\times\boldsymbol B=-B\hat{\boldsymbol E}$ 得 $\boldsymbol E'_\perp=\gamma(E-vB)\hat{\boldsymbol E}$，取 $v=E/B<c$ 即得 $\boldsymbol E'=0$；此时 $\boldsymbol B'=\gamma(B-vE/c^2)\hat{\boldsymbol B}=B\hat{\boldsymbol B}/\gamma$。

    **第二步**（消去磁场）：取 $v=c^2B/E<c$，则 $\boldsymbol B'_\perp=\gamma(B-vE/c^2)\hat{\boldsymbol B}=0$，而 $\boldsymbol E'=\gamma(E-vB)\hat{\boldsymbol E}=E\hat{\boldsymbol E}/\gamma$。

    **结论**：当 $\boldsymbol E\cdot\boldsymbol B=0$ 且 $E\ne cB$ 时，可按 $E$ 与 $cB$ 的大小选择参考系消去一个场；当 $\boldsymbol E\cdot\boldsymbol B=0$、$E=cB$ 或 $\boldsymbol E\cdot\boldsymbol B\ne0$ 时，任何参考系中两个场都非零。 $\square$

## 例题

!!! example "例 7.1（平行场的变换）"
    在 $S$ 系中 $\boldsymbol E=2.0\times10^5\hat{\boldsymbol x}\ \mathrm{V/m}$、$\boldsymbol B=1.0\times10^{-3}\hat{\boldsymbol x}\ \mathrm{T}$。求沿 $x$ 轴以 $v=0.60c$ 运动的 $S'$ 系中的场。

??? note "解答"
    **第一步**（纵向分量）：$\boldsymbol v\parallel\hat{\boldsymbol x}$，$\boldsymbol E$、$\boldsymbol B$ 都只有纵向分量，$\boldsymbol E_\perp=\boldsymbol B_\perp=0$。

    **第二步**（用定理 3.1）：纵向分量不变，得 $\boldsymbol E'=2.0\times10^5\hat{\boldsymbol x}\ \mathrm{V/m}$、$\boldsymbol B'=1.0\times10^{-3}\hat{\boldsymbol x}\ \mathrm{T}$。

    **第三步**（核对）：$\boldsymbol E\cdot\boldsymbol B\ne0$，由推论 6.1 知两场不可能被消去；沿场方向的 boost 也不改变它们。 $\square$

!!! example "例 7.2（横向场被放大）"
    电荷以 $v=0.80c$ 匀速运动。求同一距离 $r$ 处正横向（$\theta=90^\circ$）与正前方（$\theta=0$）的电场之比。

??? note "解答"
    **第一步**（速度因子）：$\beta=0.80$，$\gamma=1/\sqrt{1-\beta^2}=5/3$。

    **第二步**（用定理 3.2）：记静止时同距离的库仑场为 $E_C=q/(4\pi\varepsilon_0r^2)$。$\theta=90^\circ$ 时 $E=\gamma E_C$；$\theta=0$ 时 $E=E_C/\gamma^2$。

    **第三步**（取比值）：$E(90^\circ)/E(0)=\gamma^3=(5/3)^3\approx4.63$。 $\square$

## 习题

1. 证明 $F^{\mu\nu}$ 的独立分量恰为 $6$ 个，并说明它们如何对应 $\boldsymbol E$ 与 $\boldsymbol B$。
2. 电子（电荷量 $e=1.602\times10^{-19}\ \mathrm{C}$，质量 $m_e=9.109\times10^{-31}\ \mathrm{kg}$）在 $B=1.0\ \mathrm{T}$ 的均匀磁场中做回旋运动，动能 $1.0\ \mathrm{MeV}$。求回旋角频率与半径（$m_ec^2=0.511\ \mathrm{MeV}$）。

??? note "习题答案"
    **1.** $F^{\mu\nu}$ 是 $4\times4$ 反对称矩阵，对角元为零，独立分量数为 $6$；其中 $F^{0i}$ 的三个分量给出 $\boldsymbol E$，$F^{ij}$ 的三个分量给出 $\boldsymbol B$。

    **2.** $\gamma=1+1.0/0.511\approx2.96$；$\omega=eB/(\gamma m_e)\approx5.95\times10^{10}\ \mathrm{s^{-1}}$；$v=c\sqrt{1-\gamma^{-2}}\approx0.941c$，$r=\gamma m_ev/(eB)\approx4.74\ \mathrm{mm}$。

## 相关页面

- [静电场的边值问题：唯一性与镜像法](boundary-value.md)：静态情形的边界条件与求解技术，对照协变表述中的源与场。
- [静电场：库仑定律、高斯定理与电势](electrostatics.md)：本页定理 3.2 在 $v\ll c$ 时的库仑场。
- [波导与谐振腔](waveguides.md)：把场写成模式，是本页协变场论在高频结构中的延伸。
- [拉格朗日力学与哈密顿正则形式](../mechanics/analytical-mechanics.md)：相对论力学的另一条入口。
