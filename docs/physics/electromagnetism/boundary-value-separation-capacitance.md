# 分离变量与电容矩阵

镜像法只对能反射的边界奏效；边界一旦"半截接地、半截加电压"，就只能把解展开成一族基本解的叠加，再用边界条件逐个定系数。导体不止一个时，每个导体的电量又与所有导体的电势相关，这组线性关系压缩成一个矩阵。本页走完这两步：级数系数怎么由正交性逐项提取，电容矩阵的对角元与非对角元各自代表什么。

!!! tip "前置与后续"
    - 前置：[边值问题的表述：三类边界条件与唯一性定理](boundary-value-formulation.md)（唯一性定理保证"系数算出后解就定了"）；[分离变量法](../../math/math-physics/separation.md) 与 [特殊函数](../../math/math-physics/special-functions.md)（Legendre 多项式与贝塞尔函数的来源）
    - 对照：[镜像法与 Green 函数](boundary-value-images-green.md) 是边界能反射时的另一条路线（与本页互补）；后续的介质与宏观场见[多极展开、电介质与宏观电磁场](multipoles-dielectrics.md)，横截面本征问题见[波导与谐振腔](waveguides.md)

## 1. 直角坐标：分离常数之和为零

Laplace 方程在直角坐标里可以拆成三个一维方程：只要解写成三个单变量函数之积，求导就只作用在各自的因子上，变量之间的耦合被彻底切断。剩下的工作是把三组一维解按系数叠加，让边界条件逐项对上。

!!! abstract "定理 1.1（直角坐标：分离常数之和为零）"
    若 $\varphi=X(x)Y(y)Z(z)$ 且 $\nabla^2\varphi=0$，则三个商 $X_{xx}/X$、$Y_{yy}/Y$、$Z_{zz}/Z$ 都是常数，记作 $\alpha^2,\beta^2,\gamma^2$，满足

    $$\alpha^2+\beta^2+\gamma^2=0 .$$

    每个方向退化为一维常系数方程：常数为正给振荡解 $\sin$、$\cos$，为负给衰减解 $\sinh$、$\cosh$（或指数）；三方向之积再线性叠加即通解。

??? note "推导"
    **要证**：三个商为常数且和为零。

    **已知**：(1) $\nabla^2\varphi=\varphi_{xx}+\varphi_{yy}+\varphi_{zz}=0$；(2) 若 $f(x)+g(y)+h(z)$ 对一切 $x,y,z$ 为零，则三者分别为常数。

    **第一步**（代入并除以 $\varphi$）：$X_{xx}YZ+XY_{yy}Z+XYZ_{zz}=0$，在 $\varphi\ne0$ 处除以 $XYZ$ 得 $\dfrac{X_{xx}}{X}+\dfrac{Y_{yy}}{Y}+\dfrac{Z_{zz}}{Z}=0$，再延拓到整个区域。除以 $\varphi$ 把乘积耦合变成加法，这是"分离"的全部技巧。

    **第二步**（逐项取常数）：固定 $y,z$ 让 $x$ 变，第一项只随 $x$ 变而总和恒为零，故 $X_{xx}/X$ 必为常数；对 $y$ 与 $z$ 各重复一次同样的论证，另两项也为常数。

    **结论**：$\alpha^2+\beta^2+\gamma^2=0$，每个方向是一维常系数方程，其解为三角函数或双曲函数。$\square$

## 2. 圆柱坐标与球坐标

换坐标系之后，"乘积形式"仍然有效，但一维方程从常系数变成变系数。圆柱坐标的径向方程是贝塞尔方程，球坐标的角向方程是 Legendre 方程，它们的解都有现成表格可查。

圆柱坐标中，轴对称时分离常数 $k=0$ 给 $\varphi=A+B\ln\rho$（正是同轴电缆与圆柱电容器的场），$k\ne0$ 时径向方程为贝塞尔方程 $R_{\rho\rho}+\dfrac1\rho R_\rho+k^2R=0$；带方位角时再添一个 $\Phi_{\phi\phi}/\Phi=-m^2$。基本解的完备性由 Sturm–Liouville 理论保证，因此"展开成级数"是推论而非猜测。

!!! abstract "定理 2.1（球坐标轴对称通解）"
    与方位角无关的 Laplace 方程解可写成

    $$\varphi(r,\theta)=\sum_{l=0}^{\infty}\left(A_lr^l+B_lr^{-(l+1)}\right)P_l(\cos\theta),$$

    其中 $P_l$ 为 Legendre 多项式，分离常数为 $l(l+1)$。系数由边界值按正交性逐项提取，$\int_{-1}^{1}P_lP_k\,dx=\dfrac{2}{2l+1}\delta_{lk}$。

??? note "推导"
    **要证**：径向解为 $r^l$ 与 $r^{-(l+1)}$，角向解为 $P_l(\cos\theta)$，分离常数为 $l(l+1)$。

    **已知**：(1) 轴对称 Laplace 算子 $\nabla^2\varphi=\dfrac1{r^2}\partial_r(r^2\partial_r\varphi)+\dfrac1{r^2\sin\theta}\partial_\theta(\sin\theta\,\partial_\theta\varphi)$；(2) Legendre 方程 $\dfrac{d}{dx}\big[(1-x^2)\dfrac{dP}{dx}\big]+l(l+1)P=0$。

    **第一步**（分离）：令 $\varphi=R(r)\Theta(\theta)$ 代入并乘以 $r^2/(R\Theta)$，$r$ 项与 $\theta$ 项必须各自为常数，取该常数为 $l(l+1)$：$\dfrac{1}{R}\dfrac{d}{dr}\left(r^2\dfrac{dR}{dr}\right)=l(l+1)$，$-\dfrac{1}{\Theta\sin\theta}\dfrac{d}{d\theta}\left(\sin\theta\dfrac{d\Theta}{d\theta}\right)=l(l+1)$。取正的常数是为让 $\theta$ 方向在 $\theta=0,\pi$ 处有界。

    **第二步**（径向）：$r^2R_{rr}+2rR_r-l(l+1)R=0$，试解 $R=r^p$ 得 $p(p+1)=l(l+1)$，即 $p=l$ 或 $p=-(l+1)$。

    **第三步**（角向）：记 $x=\cos\theta$，角向方程化为 (2)；只有 $l$ 为非负整数时解才在 $x=\pm1$ 有界，这族有界解就是 $P_l(x)$。

    **结论**：径向两个幂次与角向 $P_l$ 相乘、按 $l$ 叠加，即为轴对称通解；$l=0$ 项给 $A_0+B_0/r$，是球对称的库仑项。$\square$

## 3. 正交性：系数怎么被逐项提取

展开系数之所以能逐项定出，是因为基本解族两两正交：把边界值乘上 $P_k$ 再对 $\cos\theta$ 积分，除 $k=l$ 一项外全部消失，剩下的积分比值就是 $A_l,B_l$ 的组合。直角坐标里对应的是 $\sin(n\pi y/a)$ 的正交性，例 1.1 用它定系数，机制与球坐标完全相同。

正交性把"解方程组"变成了"做积分"：只要边界形状能让某个坐标保持"两端为零"，基本解族就自动正交，系数逐个算出，不必联立。

## 4. 多导体系统的电容矩阵

单个导体的电容只是一个数；两个以上导体时，每个导体的电量与**所有**导体的电势都有关：导体 1 的电势升高会把电荷从导体 2 上推开。方程与边界条件都是线性的，所以这个关系只能是线性的——一组数，也就是矩阵。

!!! abstract "定义 4.1（电容矩阵与电势系数矩阵）"
    设 $n$ 个导体带电 $q_i$、电势 $\varphi_i$（取无穷远为零）。线性性保证存在常数矩阵使

    $$q_i=\sum_{j=1}^{n}C_{ij}\varphi_j,\qquad \varphi_i=\sum_{j=1}^{n}P_{ij}q_j,$$

    分别称 $C=(C_{ij})$ 为**电容矩阵**（capacitance matrix）、$P=C^{-1}$ 为**电势系数矩阵**（potential coefficient matrix）。$C_{11}$ 用于单个导体时就是孤立电容 $4\pi\varepsilon_0R$；$C_{ii}>0$ 而 $C_{ij}\le0$（$i\ne j$），因为升高别的导体的电势会把电荷从本导体上推走。

## 5. 电容矩阵的对称性与正定性

两个性质把 $C$ 从一个任意矩阵限定为一个可以求逆、可以当能量函数用的好矩阵：对称来自互易定理，正定来自静电能非负。

!!! abstract "定理 5.1（电容矩阵的对称性与正定性）"
    电容矩阵满足 $C_{ij}=C_{ji}$，且正定：只要 $\varphi$ 不全为零，就有 $W=\frac12\sum_{i,j}C_{ij}\varphi_i\varphi_j=\frac12\sum_iq_i\varphi_i>0$。因此 $C$ 可逆，$P=C^{-1}$ 存在且对称正定。

??? note "证明"
    **要证**：(i) $C_{ij}=C_{ji}$；(ii) 二次型在非零 $\varphi$ 上为正。

    **已知**：(1) $q_i=\sum_jC_{ij}\varphi_j$（定义 4.1）；(2) 由 Green 第二恒等式得到的互易定理 $\sum_iq_i\psi_i=\sum_iq_i^{(\psi)}\varphi_i$（两组导体电荷与电势可交换）；(3) 静电能 $W=\frac12\sum_iq_i\varphi_i=\frac{\varepsilon_0}{2}\int_V|\boldsymbol E|^2\,dV$。

    **第一步**（对称性）：取状态 A 为"$\varphi_1=1$、其余电势为零"，其电荷 $q_i=C_{i1}$；状态 B 为"$\psi_2=1$、其余为零"，其电荷 $q_i^{(\psi)}=C_{i2}$。代入 (2) 得 $C_{21}=C_{12}$，交换下标即推广到任意 $i,j$。

    **第二步**（正定性）：若 $\varphi$ 不全为零，则 $\boldsymbol E=-\nabla\varphi$ 不可能恒为零（否则 $\varphi$ 为常数，由无穷远处为零得 $\varphi\equiv0$），故 (3) 中积分严格为正，即 $W>0$。

    **结论**：$C$ 对称正定，$P=C^{-1}$ 亦然。$\square$

## 6. 两导体系统的互电容

只有两个导体时，对称性把 $2\times2$ 矩阵压到三个独立元素 $C_{11},C_{22},C_{12}$；孤立系统的电量守恒再把前两个与第三个锁在一起，矩阵只剩一个参数，于是它退化成通常的电容。

!!! abstract "定理 6.1（两导体系统的互电容）"
    只有两个导体、无第三导体与外加电场时，$C_{11}=C_{22}=-C_{12}=:C>0$，于是 $q_1=-q_2=C(\varphi_1-\varphi_2)$；这个 $C$ 就是通常所说的电容 $C=Q/U$。

??? note "证明"
    **要证**：$C_{11}=C_{22}=-C_{12}$。

    **已知**：(1) $q_1=C_{11}\varphi_1+C_{12}\varphi_2$、$q_2=C_{12}\varphi_1+C_{22}\varphi_2$（定义 4.1 与定理 5.1 的对称性）；(2) 系统孤立时总电荷为零，$q_1+q_2=0$。

    **第一步**（电量守恒对一切 $\varphi$ 成立）：$(C_{11}+C_{12})\varphi_1+(C_{12}+C_{22})\varphi_2=0$ 对任意 $\varphi_1,\varphi_2$ 成立，故两个系数分别为零，即 $C_{11}=-C_{12}=C_{22}$。

    **第二步**（与电容定义对齐）：令 $\varphi_2=0$，则 $q_1=C_{11}\varphi_1$，即 $C_{11}=q_1/\varphi_1=Q/U$，正是两导体间的电容。

    **结论**：$q_1=C(\varphi_1-\varphi_2)=-q_2$，$C=C_{11}=-C_{12}>0$。$\square$

拿同心球壳核对：内球半径 $R_1$、外球内半径 $R_2$，两球间场强 $E=Q/(4\pi\varepsilon_0r^2)$，电压 $U=\dfrac{Q}{4\pi\varepsilon_0}\big(\dfrac1{R_1}-\dfrac1{R_2}\big)$，故

$$C=\frac{4\pi\varepsilon_0R_1R_2}{R_2-R_1},\qquad \boldsymbol C=\begin{pmatrix}C&-C\\-C&C\end{pmatrix}.$$

取 $R_2=2R_1=2R$ 得 $C=8\pi\varepsilon_0R$，恰为孤立球 $4\pi\varepsilon_0R$ 的两倍：外球贴近内球时等量异号电荷被拉近，储能减半而电容加倍。令 $R_2\to\infty$ 回到 $4\pi\varepsilon_0R_1$。级数的系数与矩阵的矩阵元在这里合流：两者都是线性叠加的系数，前者按基本解展开，后者按导体编号展开。

## 例题

!!! example "例 1.1（分离变量：直角槽的电位分布）"
    两块半无限大接地平板位于 $y=0$ 与 $y=a$，张在 $x>0$；用绝缘隔板把 $x=0$ 处两板之间维持在电位 $V_0$。求槽内电位，并算出 $(x,y)=(a,a/2)$ 处的值。

??? note "解答"
    **第一步**（分离）：由定理 1.1，$y$ 方向须在 $y=0,a$ 处为零，故取振荡解；$x$ 方向须随 $x$ 衰减，故取指数解：

    $$\varphi=\sum_{n=1}^{\infty}b_n\sin\frac{n\pi y}{a}\,e^{-n\pi x/a}.$$

    **第二步**（定系数）：$x=0$ 处 $\varphi=V_0$ 的 Fourier 正弦级数为 $\dfrac{4V_0}{\pi}\big(\sin\dfrac{\pi y}{a}+\dfrac13\sin\dfrac{3\pi y}{a}+\cdots\big)$，故 $b_n=4V_0/(n\pi)$（奇数 $n$），偶数 $n$ 的系数为零。

    **第三步**（数值）：在 $x=a$、$y=a/2$ 处 $\sin(n\pi/2)$ 依次为 $1,-1,1,\ldots$，故

    $$\varphi\approx\frac{4V_0}{\pi}\left(e^{-\pi}-\frac13e^{-3\pi}\right)\approx1.273\times(0.04321-0.00003)V_0\approx0.055V_0 .$$

    **第四步**（核对）：级数在 $y=0,a$ 上逐项为零；$x\to\infty$ 时被首项主导，$\varphi\to0$；$x=0$ 处回到 $V_0$ 的 Fourier 级数。三条边界都对上，由唯一性定理这就是唯一解。$\square$

## 习题

1. 半径 $R$ 的导体球置于均匀外场 $\boldsymbol E_0=E_0\hat{\boldsymbol z}$ 中，球不接地、净电荷为零。用定理 2.1 求球外电势、表面电荷密度与等效偶极矩，并说明球面场强在何处最大。
2. 同轴圆柱电容器内半径 $R_1$、外半径 $R_2$、长 $L\gg R_2$，用柱坐标的 $\varphi=A+B\ln\rho$ 求单位长度电容，并说明它对应分离常数 $k=0$ 的那一支。
3. 两块面积 $S$、间距 $d$ 的平行板（忽略边缘效应）构成两导体系统。写出它的 $2\times2$ 电容矩阵，用定理 6.1 验证 $C=\varepsilon_0S/d$，并说明间距减半时矩阵元如何变化。

??? note "习题答案"
    **1.** 远场要求 $\varphi\to-E_0r\cos\theta$，故 $l=1$ 项 $A_1=-E_0$、其余 $A_l=0$；球面 $\varphi(R,\theta)=0$ 迫使 $B_1=E_0R^3$、其余 $B_l=0$。于是

    $$\varphi=-E_0\left(r-\frac{R^3}{r^2}\right)\cos\theta,\qquad \sigma=3\varepsilon_0E_0\cos\theta .$$

    球面场强 $E_r=3E_0\cos\theta$，在两极（$\theta=0,\pi$）最大、为未扰动场的三倍，在赤道等于零；$\oint\sigma\,dS=0$ 与净电荷为零自洽；等效偶极矩 $p=4\pi\varepsilon_0R^3E_0$。

    **2.** 轴对称时 $k=0$，径向方程化为 $(\rho R_\rho)_\rho=0$，故 $\varphi=A+B\ln\rho$。取 $\varphi(R_1)=U$、$\varphi(R_2)=0$ 得 $B=-U/\ln(R_2/R_1)$；内柱面电荷由高斯定理给出，单位长度电量 $\lambda=2\pi\varepsilon_0U/\ln(R_2/R_1)$，故

    $$\frac{C}{L}=\frac{\lambda}{U}=\frac{2\pi\varepsilon_0}{\ln(R_2/R_1)} .$$

    这与孤立球的 $1/R$ 型结果不同，$\ln$ 正是柱坐标零分离常数那一支的指纹。

    **3.** 由定理 6.1，$C_{11}=C_{22}=C$、$C_{12}=C_{21}=-C$；平行板场强 $E=U/d$、面电荷密度 $\sigma=\varepsilon_0U/d$，故 $Q=\varepsilon_0SU/d$，$C=\varepsilon_0S/d$。间距减半时 $d\to d/2$，矩阵元统一乘 $2$：$C=2\varepsilon_0S/d$，与"电容与间距成反比"一致。

## 相关页面

- [边值问题的表述：三类边界条件与唯一性定理](boundary-value-formulation.md)：唯一性定理让"系数算出后解就定了"成立，是本页与镜像法路线的共同前提。

- [镜像法与 Green 函数](boundary-value-images-green.md)：边界能反射时的构造法，以及把解写成积分核的 Green 表示定理。

- [静电场：库仑定律、高斯定理与电势](electrostatics.md)：孤立导体电容、电势与静电能的定义，矩阵版本由此推广而来。

- [分离变量法](../../math/math-physics/separation.md)：直角、圆柱、球坐标下分离变量的完整推导与边界条件的处理。

- [特殊函数](../../math/math-physics/special-functions.md)：Legendre 多项式与贝塞尔函数的性质、正交性与数值表。

- [电磁学索引](index.md)：本区各页的总览与阅读顺序。
