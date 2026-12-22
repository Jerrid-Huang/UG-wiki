# 氢原子与角动量

氢原子是一个质子与一个电子在库仑势中的两体系统，也是唯一能精确求解的原子。本页在球坐标下把定态方程分离为角向与径向方程，求出角动量本征值、球谐函数与能级，再用电子云和轨道磁矩说明外磁场中的能级分裂；这些结论是自旋、多电子原子与量子信息各页的出发点。

!!! tip "前置与后续"
    前置：[薛定谔方程与一维定态问题](schrodinger.md) 中的定态方程与束缚态，[物理量的测量与算符](measurement.md) 中的算符与本征方程。
    后续：[自旋与泡利矩阵](spin.md) 加入内禀自旋，[交换对称性与多电子原子](many-electron.md) 推广到多电子体系。

## 1. 两体约化与球坐标分离

设质子、电子的质量分别为 $m_p,m_e$、位置分别为 $\boldsymbol r_1,\boldsymbol r_2$，相对距离 $r=|\boldsymbol r_2-\boldsymbol r_1|$。二者之间的库仑势

$$V(r)=-\frac{e^{2}}{4\pi\varepsilon_0}\frac{1}{r}$$

只依赖 $r$，是**中心力场**（central force field）；中心力场中角动量守恒，球坐标是自然的求解坐标。引入相对坐标 $\boldsymbol r=\boldsymbol r_2-\boldsymbol r_1$ 与质心坐标 $\boldsymbol R=(m_p\boldsymbol r_1+m_e\boldsymbol r_2)/(m_p+m_e)$，质心运动与相对运动分离，内部能级只由相对运动波函数 $\psi(\boldsymbol r)$ 决定，其中的质量换成**约化质量**（reduced mass）

$$\mu=\frac{m_pm_e}{m_p+m_e}\approx0.9995\,m_e.$$

总波函数可写成 $\Psi(\boldsymbol R,\boldsymbol r)=e^{i\boldsymbol K\cdot\boldsymbol R}\psi(\boldsymbol r)$，其中 $\boldsymbol K$ 为质心波矢。

!!! abstract "定理 1.1（中心力场的分离变量）"
    设势能只依赖 $r$。在球坐标 $(r,\theta,\phi)$ 下，定态方程可分离为角向与径向两部分：

    $$\nabla^{2}=\frac{1}{r^{2}}\frac{\partial}{\partial r}\left(r^{2}\frac{\partial}{\partial r}\right)-\frac{\hat L^{2}}{\hbar^{2}r^{2}},\qquad \psi(r,\theta,\phi)=R(r)Y(\theta,\phi),$$

    其中 $\hat{\boldsymbol L}=\hat{\boldsymbol r}\times\hat{\boldsymbol p}$ 为轨道角动量算符（orbital angular momentum operator），$\hat L^{2}$ 为其平方，只作用于角度变量。角向方程 $\hat L^{2}Y=\lambda\hbar^{2}Y$ 决定分离常数 $\lambda$；令 $u(r)=rR(r)$，径向方程为

    $$\left[-\frac{\hbar^{2}}{2\mu}\frac{d^{2}}{dr^{2}}+\frac{\hbar^{2}\lambda}{2\mu r^{2}}+V(r)\right]u=Eu.$$

    第二项为**离心势**（centrifugal potential），把角动量的影响归结为一维势垒。

??? note "推导"
    **目标**：把 $\psi=R(r)Y(\theta,\phi)$ 代入 $\left[-\frac{\hbar^{2}}{2\mu}\nabla^{2}+V(r)\right]\psi=E\psi$，分离出角向方程 $\hat L^{2}Y=\lambda\hbar^{2}Y$ 与关于 $u=rR$ 的径向方程。

    **已知**：势能只依赖 $r$，球坐标下的拉普拉斯算符如定理 1.1 所示。

    代入并两边乘以 $r^{2}/(RY)$，得

    $$\frac{1}{R}\frac{d}{dr}\left(r^{2}\frac{dR}{dr}\right)+\frac{2\mu r^{2}}{\hbar^{2}}\bigl[E-V(r)\bigr]=\frac{1}{\hbar^{2}Y}\hat L^{2}Y.$$

    左端只含 $r$，右端只含 $\theta,\phi$，故两端同等于常数 $\lambda$。由 $\hat L^{2}Y=\lambda\hbar^{2}Y$、$u=rR$ 以及 $\frac{1}{R}\frac{d}{dr}\left(r^{2}\frac{dR}{dr}\right)=\frac{r^{2}}{u}\frac{d^{2}u}{dr^{2}}$，整理即得定理 1.1 的径向方程。

    **结论**：定态方程分离为角向方程与径向方程，径向方程如定理 1.1。 $\square$

## 2. 角动量算符与球谐函数

经典轨道角动量 $\boldsymbol L=\boldsymbol r\times\boldsymbol p$ 量子化后，$\hat L_z=-i\hbar\frac{\partial}{\partial\phi}$ 只含角度导数；三个分量不对易，这决定了角动量没有确定的空间指向。下面先给出代数关系，再求本征值与角度本征函数。

!!! abstract "定义 2.1（轨道角动量算符与升降算符）"
    轨道角动量算符的三个分量为

    $$\hat L_x=\hat y\hat p_z-\hat z\hat p_y,\qquad \hat L_y=\hat z\hat p_x-\hat x\hat p_z,\qquad \hat L_z=\hat x\hat p_y-\hat y\hat p_x.$$

    定义 $\hat L^{2}=\hat L_x^{2}+\hat L_y^{2}+\hat L_z^{2}$ 与**升降算符**（ladder operators）$\hat L_{\pm}=\hat L_x\pm i\hat L_y$。

!!! abstract "命题 2.1（角动量算符的对易关系）"
    定义 2.1 的算符满足

    $$[\hat L_i,\hat L_j]=i\hbar\epsilon_{ijk}\hat L_k,\qquad [\hat L^{2},\hat L_i]=0,\qquad [\hat L_z,\hat L_{\pm}]=\pm\hbar\hat L_{\pm},$$

    其中 $\epsilon_{ijk}$ 为 Levi-Civita 符号。

??? note "证明"
    **要证**：$[\hat L_i,\hat L_j]=i\hbar\epsilon_{ijk}\hat L_k$、$[\hat L^{2},\hat L_i]=0$ 与 $[\hat L_z,\hat L_{\pm}]=\pm\hbar\hat L_{\pm}$。

    **已知**：$[\hat x_i,\hat p_j]=i\hbar\delta_{ij}$，$[\hat x_i,\hat x_j]=[\hat p_i,\hat p_j]=0$。

    展开 $[\hat L_x,\hat L_y]=[\hat y\hat p_z-\hat z\hat p_y,\hat z\hat p_x-\hat x\hat p_z]$，四项中仅 $[\hat y\hat p_z,\hat z\hat p_x]=\hat y[\hat p_z,\hat z]\hat p_x=-i\hbar\hat y\hat p_x$ 与 $[\hat z\hat p_y,\hat x\hat p_z]=\hat x[\hat z,\hat p_z]\hat p_y=i\hbar\hat x\hat p_y$ 非零，相加得 $i\hbar(\hat x\hat p_y-\hat y\hat p_x)=i\hbar\hat L_z$，其余分量由轮换得到。

    由 $[\hat L^{2},\hat L_i]=\sum_j\bigl([\hat L_j,\hat L_i]\hat L_j+\hat L_j[\hat L_j,\hat L_i]\bigr)$ 及 $\epsilon_{jik}=-\epsilon_{ijk}$ 得 $[\hat L^{2},\hat L_i]=0$；$[\hat L_z,\hat L_{\pm}]=\pm\hbar\hat L_{\pm}$ 由分量对易直接展开得到。

    **结论**：角动量算符满足上述全部对易关系。 $\square$

!!! abstract "定理 2.1（角动量的本征值）"
    $\hat L^{2}$ 与 $\hat L_z$ 的共同本征态记作 $|l,m\rangle$，满足

    $$\hat L^{2}|l,m\rangle=l(l+1)\hbar^{2}|l,m\rangle,\qquad \hat L_z|l,m\rangle=m\hbar|l,m\rangle,$$

    其中 $l=0,1,2,\cdots$，$m=-l,-l+1,\cdots,l$。给定 $l$ 时共有 $2l+1$ 个不同的 $m$，即角动量本征值至少是 $(2l+1)$ 重简并的。

??? note "推导"
    **目标**：由 $[\hat L^{2},\hat L_{\pm}]=0$、$[\hat L_z,\hat L_{\pm}]=\pm\hbar\hat L_{\pm}$ 与恒等式 $\hat L^{2}=\hat L_{-}\hat L_{+}+\hat L_z^{2}+\hbar\hat L_z$ 推出 $\hat L^{2}$ 的本征值为 $l(l+1)\hbar^{2}$、$m=-l,\cdots,l$ 且 $l$ 为非负整数。

    设 $\hat L^{2}$ 的本征值为 $\lambda\hbar^{2}$，$\hat L_z$ 的本征值为 $m\hbar$。由 $[\hat L^{2},\hat L_{\pm}]=0$ 知 $\hat L_{\pm}$ 保持 $\hat L^{2}$ 的本征值不变，由 $[\hat L_z,\hat L_{\pm}]=\pm\hbar\hat L_{\pm}$ 知它把 $m$ 变为 $m\pm1$。又 $\langle\hat L^{2}\rangle=\langle\hat L_x^{2}\rangle+\langle\hat L_y^{2}\rangle+\langle\hat L_z^{2}\rangle\ge\langle\hat L_z^{2}\rangle$，故对固定的 $\lambda$，$m$ 有上下界，记为 $\pm l$。

    最高态满足 $\hat L_{+}|l,l\rangle=0$；用恒等式作用得 $\lambda\hbar^{2}=l(l+1)\hbar^{2}$，即 $\lambda=l(l+1)$。同理从最低态得 $m_{\min}=-l$；轨道波函数在 $\phi\to\phi+2\pi$ 下须单值，故 $m$ 为整数，从而 $l$ 为非负整数。

    **结论**：$\hat L^{2}$ 的本征值为 $l(l+1)\hbar^{2}$，$l=0,1,\cdots$，$m=-l,\cdots,l$。 $\square$

!!! abstract "定义 2.2（球谐函数）"
    角向本征函数记为**球谐函数**（spherical harmonics）

    $$Y_l^{m}(\theta,\phi)=(-1)^{m}\sqrt{\frac{(l-m)!(2l+1)}{4\pi(l+m)!}}\,P_l^{m}(\cos\theta)\,e^{im\phi},$$

    其中 $P_l^{m}$ 为连带 Legendre 多项式。它们满足正交归一性 $\int Y_l^{m*}Y_{l'}^{m'}\,d\Omega=\delta_{ll'}\delta_{mm'}$，并构成角度函数的完备基；低阶形式为 $Y_0^0=\frac1{\sqrt{4\pi}}$、$Y_1^0=\sqrt{\frac3{4\pi}}\frac zr$、$Y_1^{\pm1}=\mp\sqrt{\frac3{8\pi}}\frac{x\pm iy}{r}$（$x,y,z$ 为直角坐标）。空间反演下 $Y_l^{m}\to(-1)^{l}Y_l^{m}$，故 $l$ 的奇偶决定原子态的宇称。

由于 $\{Y_l^{m}\}$ 完备，任意角度分布可展开为 $\psi(\theta,\phi)=\sum_{l,m}c_{lm}Y_l^{m}(\theta,\phi)$，系数 $c_{lm}=\int Y_l^{m*}\psi\,d\Omega$。测量 $\hat L^{2}$ 得 $l(l+1)\hbar^{2}$ 的概率为 $\sum_m|c_{lm}|^{2}$，测量 $\hat L_z$ 得 $m\hbar$ 的概率为 $|c_{lm}|^{2}$。

## 3. 径向方程与氢原子能级

束缚态对应 $E<0$。径向方程在原点与无穷远处各有发散解；要求波函数平方可积会选出离散的能级，这一筛选由下面的级数截断条件完成。

!!! abstract "定理 3.1（氢原子的能级与量子数）"
    氢原子束缚态的能量只依赖主量子数 $n$（能量零点取在电离阈 $E=0$）：

    $$E_n=-\frac{\mu e^{4}}{32\pi^{2}\varepsilon_0^{2}\hbar^{2}}\frac{1}{n^{2}}=-\frac{13.6\ \mathrm{eV}}{n^{2}},\qquad n=1,2,3,\cdots.$$

    给定 $n$ 时 $l=0,1,\cdots,n-1$，$m=-l,\cdots,l$；不计自旋的简并度为 $n^{2}$，计入自旋后为 $2n^{2}$。

??? note "推导"
    **目标**：由径向方程的渐近行为与级数截断条件求出 $E_n$ 与约束 $l\le n-1$。

    取 $V(r)=-\frac{e^{2}}{4\pi\varepsilon_0 r}$，对 $E<0$ 令 $\kappa=\sqrt{-2\mu E}/\hbar$、$\rho=\kappa r$，定理 1.1 的径向方程及 $\lambda=l(l+1)$（定理 2.1）化为

    $$\left[\frac{d^{2}}{d\rho^{2}}-\frac{l(l+1)}{\rho^{2}}+\frac{\rho_0}{\rho}-1\right]u(\rho)=0,\qquad \rho_0=\frac{\mu e^{2}}{2\pi\varepsilon_0\hbar^{2}\kappa}.$$

    当 $\rho\to\infty$ 时取 $u\sim e^{-\rho}$（舍去 $e^{\rho}$），当 $\rho\to0$ 时取 $u\sim\rho^{l+1}$（舍去 $\rho^{-l}$）。设 $u=e^{-\rho}\rho^{l+1}v(\rho)$、$v=\sum_k c_k\rho^{k}$，代入得递推

    $$c_{k+1}=\frac{2(k+l+1)-\rho_0}{(k+1)(k+2l+2)}\,c_k.$$

    若级数不截断，则 $c_{k+1}\approx 2c_k/k$，$v\sim e^{2\rho}$、$u\sim e^{\rho}$ 发散。故需存在整数 $k_m$ 使分子为零，即 $\rho_0=2(k_m+l+1)=2n$。由此 $\kappa=\mu e^{2}/(4\pi\varepsilon_0\hbar^{2}n)$。

    **结论**：$E_n=-13.6\ \mathrm{eV}/n^{2}$，$n=1,2,\cdots$，且 $l\le n-1$。 $\square$

氢原子的长度标尺是**玻尔半径**（Bohr radius）

$$a_0=\frac{4\pi\varepsilon_0\hbar^{2}}{\mu e^{2}}\approx0.529\ \mathrm{\AA},$$

这里用约化质量 $\mu$ 定义；若改用 $m_e$，相对差别约为 $5\times10^{-4}$。$a_0$ 也是基态电子出现概率最大的半径，并作为原子物理的天然长度单位。

!!! abstract "定义 3.1（径向波函数与径向量子数）"
    氢原子束缚态的径向波函数为

    $$R_{nl}(r)=\sqrt{\left(\frac{2Z}{na_0}\right)^{3}\frac{(n-l-1)!}{2n(n+l)!}}\,e^{-Zr/(na_0)}\left(\frac{2Zr}{na_0}\right)^{l}L_{n-l-1}^{2l+1}\left(\frac{2Zr}{na_0}\right),$$

    其中 $Z$ 为核电荷数（中性氢 $Z=1$；类氢离子用相应的约化质量），$L$ 为连带 Laguerre 多项式。$R_{nl}$ 在 $r>0$ 上的零点个数为 $n_r=n-l-1$，称为**径向量子数**（radial quantum number）；最低的 $1s$、$2s$ 与 $2p$ 径向函数为

    $$R_{10}=2\left(\frac{Z}{a_0}\right)^{3/2}e^{-Zr/a_0},\qquad R_{20}=\frac{1}{\sqrt{8}}\left(\frac{Z}{a_0}\right)^{3/2}\left(2-\frac{Zr}{a_0}\right)e^{-Zr/(2a_0)},$$

    $$R_{21}=\frac{1}{2\sqrt{6}}\left(\frac{Z}{a_0}\right)^{3/2}\frac{Zr}{a_0}e^{-Zr/(2a_0)}.$$

完整的定态波函数为 $\psi_{nlm}(r,\theta,\phi)=R_{nl}(r)Y_l^{m}(\theta,\phi)$。

## 4. 电子云与轨道磁矩

电子在核外的概率分布由 $|\psi_{nlm}|^{2}=R_{nl}^{2}|Y_l^m|^{2}$ 给出；对角度积分后，只需一个径向函数描述电子云随半径的变化。

!!! abstract "定义 4.1（径向分布函数）"
    在半径 $r$ 到 $r+dr$ 的球壳内找到电子的概率为 $P_{nl}(r)\,dr$，其中

    $$P_{nl}(r)=r^{2}|R_{nl}(r)|^{2},\qquad \int_0^{\infty}P_{nl}(r)\,dr=1.$$

    $P_{nl}$ 称为**径向分布函数**（radial distribution function），其极大值位置称为最可几半径。

基态 $P_{10}(r)=4(Z/a_0)^{3}r^{2}e^{-2Zr/a_0}$，最可几半径为 $a_0/Z$；对 $l=n-1$ 的圆轨道态，最可几半径为 $n^{2}a_0/Z$。平均半径为

$$\bar r=\int_0^{\infty}rP_{nl}(r)\,dr=\frac{1}{2}\left[3n^{2}-l(l+1)\right]\frac{a_0}{Z}.$$

同一 $n$ 下 $l$ 越大，平均半径越小；高 $l$ 态的离心势把概率推离核区，径向分布集中在较大半径的窄壳层上，低 $l$ 态则有伸向大半径的长尾。

!!! abstract "定义 4.2（轨道磁矩与玻尔磁子）"
    电子绕核运动等效于环形电流，其**轨道磁矩**（orbital magnetic moment）为

    $$\hat{\boldsymbol\mu}=-\frac{e}{2m_e}\hat{\boldsymbol L}=-g_l\frac{\mu_B}{\hbar}\hat{\boldsymbol L},\qquad g_l=1,$$

    其中**玻尔磁子**（Bohr magneton）$\mu_B=\frac{e\hbar}{2m_e}=9.274\times10^{-24}\ \mathrm{J\,T^{-1}}=5.788\times10^{-5}\ \mathrm{eV\,T^{-1}}$，负号表示磁矩与角动量方向相反。取磁场沿 $z$ 轴时，$\hat\mu_z=-\frac{e}{2m_e}\hat L_z$，其本征值为 $-m\mu_B$。

## 5. Zeeman 效应

把氢原子置于沿 $z$ 方向的均匀外磁场 $\boldsymbol B=B\hat{\boldsymbol z}$，轨道磁矩与磁场的相互作用能为 $W=-\hat{\boldsymbol\mu}\cdot\boldsymbol B=-\hat\mu_zB$。下面在不计自旋、且 $\mu_BB$ 远小于相邻 $n$ 能级间距的条件下求能级移动。

!!! abstract "定理 5.1（正常 Zeeman 效应）"
    在上述条件下，定态 $(n,l,m)$ 的能量移动为

    $$\Delta E_m=\langle\psi_{nlm}|(-\hat\mu_zB)|\psi_{nlm}\rangle=m\mu_BB,\qquad m=0,\pm1,\cdots,\pm l.$$

    原来 $(2l+1)$ 重简并的能级劈裂成 $(2l+1)$ 条等间距谱线，间距为 $\mu_BB$，称为**正常 Zeeman 效应**（normal Zeeman effect）。

??? note "推导"
    **目标**：由一阶微扰 $W=-\hat\mu_zB$ 在 $(n,l,m)$ 态上的期望值算出 $\Delta E_m=m\mu_BB$。

    **已知**：定理 3.1 的定态 $(n,l,m)$ 满足 $\hat L_z\psi_{nlm}=m\hbar\psi_{nlm}$；定义 4.2 给出 $\hat\mu_z=-\frac{e}{2m_e}\hat L_z$。

    $$\Delta E_m=\langle W\rangle=-B\langle\hat\mu_z\rangle=\frac{eB}{2m_e}\langle\hat L_z\rangle=\frac{e\hbar}{2m_e}B\,m=m\mu_BB.$$

    相邻 $m$ 的能级差均为 $\mu_BB$。

    **结论**：$\Delta E_m=m\mu_BB$，$2l+1$ 条谱线等间距排列。 $\square$

基态 $l=0$ 只有 $m=0$，不计自旋时没有 Zeeman 劈裂；实验上碱金属光谱的多重分裂来自电子自旋，见 [自旋与泡利矩阵](spin.md)。

## 例题

!!! example "例 6.1（球谐函数展开与测量概率）"
    设氢原子处于未归一化的态 $\psi=(r+x+z)f(r)$，其中 $f(r)$ 只依赖 $r$，$x,y,z$ 为直角坐标。求归一化后测量 $\hat L^{2}$ 与 $\hat L_z$ 的可能取值及概率。

??? note "解答"
    **解**：由定义 2.2 的低阶形式，把 $\psi$ 展开为

    $$\psi=r f(r)\left[\sqrt{4\pi}Y_0^0+\sqrt{\frac{4\pi}{3}}Y_1^0+\sqrt{\frac{2\pi}{3}}\left(Y_1^{-1}-Y_1^{1}\right)\right].$$

    各系数模方之和为 $4\pi+\frac{4\pi}{3}+\frac{2\pi}{3}+\frac{2\pi}{3}=\frac{20\pi}{3}$。故测量 $\hat L^{2}$ 得 $0$ 的概率为 $4\pi/(20\pi/3)=3/5$，得 $l(l+1)\hbar^{2}=2\hbar^{2}$ 的概率为 $2/5$；测量 $\hat L_z$ 得 $m=0$ 的概率为 $(4\pi+4\pi/3)/(20\pi/3)=4/5$，得 $m=\pm1$ 的概率各为 $(2\pi/3)/(20\pi/3)=1/10$。概率和分别为 $3/5+2/5=1$ 与 $4/5+1/10+1/10=1$。$\square$

!!! example "例 6.2（$2p$ 态的 Zeeman 劈裂）"
    把氢原子 $2p$ 态（$l=1$）置于 $B=1\ \mathrm{T}$ 的磁场中，求各子能级的能量移动及相邻子能级对应的光子频率。

??? note "解答"
    **解**：由定理 3.1，$2p$ 态 $l=1$，$m=-1,0,1$；由定理 5.1，$\Delta E_m=m\mu_BB$，取值为 $0,\pm5.788\times10^{-5}\ \mathrm{eV}$，相邻间距为 $5.788\times10^{-5}\ \mathrm{eV}$。对应频率

    $$\nu=\frac{\Delta E}{h}=\frac{\mu_BB}{h}=\frac{9.274\times10^{-24}\times1}{6.626\times10^{-34}}\ \mathrm{Hz}\approx1.40\times10^{10}\ \mathrm{Hz},$$

    即约 $14\ \mathrm{GHz}$，处于微波波段（$\mu_BB/h$ 的量纲为 $\mathrm{J/(J\,s)=s^{-1}}$）。这里只计轨道磁矩，未计自旋。$\square$

## 习题

1. 氢原子处于 $n=3$ 的能级：写出该能级、所有 $(l,m)$ 组合，并求不计自旋与计入自旋的简并度。
2. 把氢原子 $3d$ 态（$l=2$）置于 $B=2\ \mathrm{T}$ 的磁场中，求正常 Zeeman 谱线条数与相邻谱线间距（$\mathrm{eV}$）；并说明基态 $l=0$ 为何无此劈裂。

??? note "习题答案"
    **1.** $E_3=-13.6/9\approx-1.51\ \mathrm{eV}$。$l=0$：$m=0$；$l=1$：$m=-1,0,1$；$l=2$：$m=-2,-1,0,1,2$，共 $1+3+5=9$ 个态。不计自旋简并度为 $9=n^{2}$，计入自旋为 $18=2n^{2}$。

    **2.** $l=2$ 时 $2l+1=5$ 条谱线，间距为 $\mu_BB=5.788\times10^{-5}\times2=1.158\times10^{-4}\ \mathrm{eV}$。基态 $l=0$ 只有 $m=0$，$\Delta E_0=0$，不计自旋时没有正常 Zeeman 劈裂。

## 相关页面

- 本区目录：[量子物理](index.md)
- 先修：[薛定谔方程与一维定态问题](schrodinger.md)、[物理量的测量与算符](measurement.md)：本页用到的定态方程、算符与本征方程；数学工具见 [分离变量法](../../math/math-physics/separation.md) 与 [特殊函数](../../math/math-physics/special-functions.md)。
- 后续：[自旋与泡利矩阵](spin.md)、[交换对称性与多电子原子](many-electron.md)；量子信息方向见 [二能级体系与量子信息](qubit.md)。
