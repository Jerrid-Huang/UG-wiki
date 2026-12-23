# 镜像法与 Green 函数

接地导体表面感应电荷的分布未知，直接积分没有落手处；镜像法（method of images）利用唯一性定理，把边界上的未知感应电荷换成待求区域外的镜像电荷，只要在边界上满足条件就得到真解。Green 函数（Green's function）把“边界如何响应一个单位点电荷”写成积分核，使任意源与任意 Dirichlet 边界数据的解成为一次积分。本页给出接地平面、接地导体球与平面介质界面的镜像配置，并由此写出 Dirichlet Green 函数与表示定理；本课程页面总览见[电磁学](index.md)。

!!! tip "前置与后续"
    - 前置：[边值问题的表述：三类边界条件与唯一性定理](boundary-value-formulation.md)（唯一性定理是本页“验边界即收工”的依据）；[静电场：库仑定律、高斯定理与电势](electrostatics.md)（点电荷电势与导体静电平衡）
    - 后续：[分离变量与电容矩阵](boundary-value-separation-capacitance.md)（边界不能反射时改用级数）；[多极展开、电介质与宏观电磁场](multipoles-dielectrics.md)（介质极化与偶极矩）

## 1. 镜像法与唯一性

在待求区域 $V$ 内没有导体，导体或介质界面构成边界 $S$，未知的感应电荷（介质界面上则是束缚面电荷）全部落在 $S$ 上。记 $V$ 内的电势（electric potential）为 $\varphi$，它在 $V$ 内满足 Poisson 方程，$S$ 上给定的是 $\varphi$ 或其法向导数。

!!! abstract "定义 1.1（镜像法）"
    镜像法把 $S$ 上的未知电荷替换为 $V$ 外（或介质界面另一侧）的一组镜像电荷，使真实电荷与镜像电荷的共同场在 $S$ 上满足给定条件：接地导体面 $\varphi=0$，孤立导体面 $\varphi$ 为常数，无自由面电荷的介质界面上 $\varphi$ 连续，且两侧的 $\varepsilon\partial_n\varphi$ 相等（$\varepsilon_1,\varepsilon_2$ 为两侧电容率（permittivity），$\partial_n$ 为法向导数）。若该表达式在 $V$ 内满足 Poisson 方程、奇点只与真实电荷一致、并在 $S$ 上满足条件，则由唯一性定理它就是原问题的解；镜像电荷只在 $V$ 内有效，不能用来算导体内部或 $V$ 外的场。

全页采用 SI 制，真空电容率（vacuum permittivity）$\varepsilon_0=8.854\times10^{-12}\ \mathrm{C^2/(N\cdot m^2)}$。

## 2. 接地无限大导体平面

最简单的边界是平面：点电荷与关于平面的镜像电荷在平面上到任意场点的距离相同，两项同分母、反号，电势自动为零。

!!! abstract "定理 2.1（接地无限大导体平面）"
    接地的无限大导体平面位于 $z=0$，上半空间 $z>0$ 为真空；点电荷 $q$ 位于 $(0,0,d)$，场点的柱坐标径向坐标记为 $\rho$，$\rho^2=x^2+y^2$。则 $z>0$ 中的电势为

    $$\varphi=\frac{q}{4\pi\varepsilon_0}\left[\frac{1}{\sqrt{\rho^2+(z-d)^2}}-\frac{1}{\sqrt{\rho^2+(z+d)^2}}\right],$$

    感应面电荷密度（induced surface charge density）$\sigma(\rho)=-\dfrac{qd}{2\pi(\rho^2+d^2)^{3/2}}$，总感应电荷为 $-q$，$q$ 受力 $\boldsymbol F=-\dfrac{q^2}{16\pi\varepsilon_0d^2}\hat{\boldsymbol z}$。

??? note "证明"
    **要证**：上式在 $z=0$ 上为零，在 $z>0$ 内只有 $(0,0,d)$ 一个奇点，并给出所列的 $\sigma$、总感应电荷与受力。

    **已知**：点电荷电势 $q/(4\pi\varepsilon_0r)$ 在自身之外满足 Laplace 方程；$E_n=-\partial_n\varphi$，$\sigma=\varepsilon_0E_n$；叠加原理与唯一性定理。

    **第一步**（边界条件）：在 $z=0$ 上两项的分母都等于 $\sqrt{\rho^2+d^2}$，一正一负相消，$\varphi(x,y,0)=0$，接地条件满足。

    **第二步**（方程与唯一性）：在 $z>0$ 内两项各自满足 Laplace 方程，叠加仍满足；奇点只有 $(0,0,d)$，其邻域行为与 $q/(4\pi\varepsilon_0r)$ 一致，故 Poisson 方程在 $z>0$ 内成立。由唯一性定理，此式即真解，镜像电荷 $-q$ 位于 $(0,0,-d)$。

    **第三步**（面电荷与总电量）：在 $z=0$ 处两项的 $z$ 导数同号相加，$\partial_z\varphi=\dfrac{qd}{2\pi\varepsilon_0(\rho^2+d^2)^{3/2}}$，故 $\sigma=-\varepsilon_0\partial_z\varphi=-\dfrac{qd}{2\pi(\rho^2+d^2)^{3/2}}$。沿平面作面积分，利用 $\int_0^\infty\rho\,d\rho/(\rho^2+d^2)^{3/2}=1/d$，得

    $$Q_{\text{ind}}=-\frac{qd}{2\pi}\cdot2\pi\cdot\frac1d=-q .$$

    **第四步**（受力）：$q$ 所在处只有镜像电荷的场，两者相距 $2d$，故 $F=\dfrac{1}{4\pi\varepsilon_0}\dfrac{q(-q)}{(2d)^2}$，方向沿 $-\hat{\boldsymbol z}$，即被平面吸住。

    **结论**：所列 $\varphi,\sigma,Q_{\text{ind}},\boldsymbol F$ 全部成立。 $\square$

表面感应电荷分布在整张平面上，$q$ 正下方最密；总电荷为 $-q$，$q$ 发出的电场线全部终止于导体表面。

## 3. 接地导体球外的点电荷

球面也能“反射”，但镜像电荷位于球的反演点：位置按 $R^2/a$ 缩放，电量按 $-qR/a$ 缩放；几何恒等式保证球面上两项的分母成比例。

!!! abstract "定理 3.1（接地导体球外的点电荷）"
    半径为 $R$ 的接地导体球球心位于原点，点电荷 $q$ 位于 $\boldsymbol r_0$，$|\boldsymbol r_0|=a>R$。球外场点 $\boldsymbol r$ 处的电势为

    $$\varphi(\boldsymbol r)=\frac{1}{4\pi\varepsilon_0}\left[\frac{q}{|\boldsymbol r-\boldsymbol r_0|}-\frac{(R/a)q}{\left|\boldsymbol r-\frac{R^2}{a^2}\boldsymbol r_0\right|}\right],$$

    即镜像电荷 $q_0=-qR/a$ 位于距球心 $R^2/a$ 处（与 $q$ 同侧）；球上总感应电荷为 $q_0$，$q$ 受到的吸引力大小为 $\dfrac{1}{4\pi\varepsilon_0}\dfrac{q^2Ra}{(a^2-R^2)^2}$，方向指向球心。

??? note "证明"
    **要证**：$|\boldsymbol r|=R$ 上 $\varphi=0$，球外只有 $\boldsymbol r_0$ 处奇点，且总感应电荷与受力如上。

    **已知**：叠加原理；唯一性定理；球外紧贴球面的高斯面所围电荷即球上感应电荷。

    **第一步**（几何恒等式）：对 $|\boldsymbol r|=R$ 有

    $$\left|\boldsymbol r-\frac{R^2}{a^2}\boldsymbol r_0\right|^2=R^2-2\frac{R^2}{a^2}\boldsymbol r\cdot\boldsymbol r_0+\frac{R^4}{a^2}=\frac{R^2}{a^2}|\boldsymbol r-\boldsymbol r_0|^2,$$

    因为 $|\boldsymbol r-\boldsymbol r_0|^2=R^2-2\boldsymbol r\cdot\boldsymbol r_0+a^2$。开方得 $\left|\boldsymbol r-\frac{R^2}{a^2}\boldsymbol r_0\right|=(R/a)|\boldsymbol r-\boldsymbol r_0|$。

    **第二步**（边界条件）：代入第一步，第二项化为 $\dfrac{(R/a)q}{(R/a)|\boldsymbol r-\boldsymbol r_0|}=\dfrac{q}{|\boldsymbol r-\boldsymbol r_0|}$，与第一项相消，$\varphi=0$ 于球面。

    **第三步**（方程与唯一性）：球外两项都是 Laplace 解，奇点只有 $\boldsymbol r_0$；$|\boldsymbol r|=R$ 是区域边界。由唯一性定理，此式即球外的解。

    **第四步**（感应电荷与受力）：取紧贴球外的同心球面为高斯面，其所围电荷即球上感应电荷；在球外解中，$q$ 在面外贡献零通量，镜像电荷 $q_0$ 在面内贡献 $q_0/\varepsilon_0$，故总感应电荷为 $q_0$。$q$ 处场由镜像电荷单独产生，两者相距 $a-R^2/a=(a^2-R^2)/a$，故吸引力大小为 $\dfrac{1}{4\pi\varepsilon_0}\dfrac{q|q_0|}{(a-R^2/a)^2}=\dfrac{1}{4\pi\varepsilon_0}\dfrac{q^2Ra}{(a^2-R^2)^2}$，方向指向球心。

    **结论**：所列 $\varphi$、感应电荷与受力成立。 $\square$

若球不接地而是孤立导体且带总电荷 $Q_T$，可在球心再加一点电荷 $Q_T-q_0$：它与 $q_0$ 一起使球面仍为等势面，且总电荷为 $Q_T$。当 $a\to\infty$ 时 $q_0\to0$、球心电荷趋于 $Q_T$，回到孤立球的均匀带电情形。

## 4. 平面介质界面

介质界面没有自由电荷，但两侧电容率不同，必须同时满足 $\varphi$ 连续与两侧的 $\varepsilon\partial_z\varphi$ 相等，因此两侧各配一组“有效电荷”。

!!! abstract "定理 4.1（平面介质界面上的点电荷）"
    界面 $z=0$ 把空间分成 $z>0$ 的介质（电容率 $\varepsilon_1$）与 $z<0$ 的介质（电容率 $\varepsilon_2$）；点电荷 $q$ 位于 $z=d>0$ 处。记场点到 $(0,0,d)$、$(0,0,-d)$ 的距离分别为 $r_1,r_2$，则

    $$\varphi_1=\frac{1}{4\pi\varepsilon_1}\left(\frac{q}{r_1}+\frac{q_0}{r_2}\right),\qquad q_0=\frac{\varepsilon_1-\varepsilon_2}{\varepsilon_1+\varepsilon_2}q,$$

    $$\varphi_2=\frac{1}{4\pi\varepsilon_2}\frac{q_1}{r_1},\qquad q_1=\frac{2\varepsilon_2}{\varepsilon_1+\varepsilon_2}q .$$

    注意两侧的“有效电荷”不同：$z>0$ 看到 $q$ 与 $q_0$，$z<0$ 只看到 $q_1$。

??? note "证明"
    **要证**：在 $z=0$ 上 $\varphi_1=\varphi_2$ 且 $\varepsilon_1\partial_z\varphi_1=\varepsilon_2\partial_z\varphi_2$。

    **已知**：界面无自由面电荷时法向电位移（electric displacement）连续，即 $\varepsilon_1\partial_z\varphi_1=\varepsilon_2\partial_z\varphi_2$；电势连续；每个区域内各自满足 Poisson 方程，源只在 $z>0$。

    **第一步**（电势连续）：$z=0$ 上 $r_1=r_2=r$，故 $\varphi_1=\dfrac{q+q_0}{4\pi\varepsilon_1r}$，$\varphi_2=\dfrac{q_1}{4\pi\varepsilon_2r}$。代入 $q_0,q_1$ 得 $\dfrac{q+q_0}{\varepsilon_1}=\dfrac{2q}{\varepsilon_1+\varepsilon_2}=\dfrac{q_1}{\varepsilon_2}$，两侧相等。

    **第二步**（法向 $\boldsymbol D$ 连续）：$z=0$ 上 $\partial_z(1/r_1)=d/r^3$、$\partial_z(1/r_2)=-d/r^3$，故 $\varepsilon_1\partial_z\varphi_1=\dfrac{d}{4\pi r^3}(q-q_0)$，$\varepsilon_2\partial_z\varphi_2=\dfrac{d}{4\pi r^3}q_1$；而 $q-q_0=q\cdot\dfrac{2\varepsilon_2}{\varepsilon_1+\varepsilon_2}=q_1$，故二者相等。

    **结论**：两组表达式满足全部界面条件，由唯一性定理分别是两区域的解。 $\square$

两个极限可作核对：$\varepsilon_2\to\infty$ 时 $q_0\to-q$，回到定理 2.1 的接地导体平面（导体是 $\varepsilon\to\infty$ 的极限）；$\varepsilon_2=\varepsilon_1$ 时 $q_0=0$、$q_1=q$，界面消失。

## 5. Dirichlet Green 函数

唯一性定理保证解唯一却不给算式，镜像法给出算式却依赖能反射的几何。Green 函数把边界形状的差异全部吸收进核 $G$，源与边界数据进入时只剩积分。

!!! abstract "定义 5.1（Dirichlet Green 函数）"
    固定源点 $\boldsymbol r_0\in V$，Dirichlet Green 函数 $G(\boldsymbol r,\boldsymbol r_0)$ 作为场点 $\boldsymbol r$ 的函数满足

    $$\nabla^2G(\boldsymbol r,\boldsymbol r_0)=-\delta(\boldsymbol r-\boldsymbol r_0),\qquad G(\boldsymbol r,\boldsymbol r_0)=0\quad(\boldsymbol r\in S),$$

    其中 $\delta$ 为三维 Dirac $\delta$ 函数，$\nabla^2$ 为对场点的 Laplace 算子。它与点电荷电势的关系是 $\varphi_{\text{点}}=qG/\varepsilon_0$：无界空间中 $G=1/(4\pi|\boldsymbol r-\boldsymbol r_0|)$；半空间 $z>0$ 中

    $$G(\boldsymbol r,\boldsymbol r_0)=\frac{1}{4\pi}\left[\frac{1}{|\boldsymbol r-\boldsymbol r_0|}-\frac{1}{|\boldsymbol r-\boldsymbol r_0^*|}\right],$$

    其中 $\boldsymbol r_0^*$ 是 $\boldsymbol r_0$ 关于 $z=0$ 的镜像点，第二项来自镜像电荷。

!!! abstract "定理 5.1（Green 函数的对称性）"
    Dirichlet Green 函数关于两个自变量对称：$G(\boldsymbol r,\boldsymbol r_0)=G(\boldsymbol r_0,\boldsymbol r)$。

??? note "证明"
    **要证**：$G(\boldsymbol r_1,\boldsymbol r_2)=G(\boldsymbol r_2,\boldsymbol r_1)$。

    **已知**：对固定源点 $\boldsymbol x_0$，$G(\boldsymbol x,\boldsymbol x_0)$ 作为场点 $\boldsymbol x$ 的函数满足 $\nabla_{\boldsymbol x}^2G=-\delta(\boldsymbol x-\boldsymbol x_0)$，且 $\boldsymbol x\in S$ 时 $G=0$；第二 Green 恒等式 $\int_V(u\nabla^2v-v\nabla^2u)\,dV=\oint_S(u\partial_nv-v\partial_nu)\,dS$，$n$ 为 $V$ 的外法向。

    **第一步**（选两个都消失的边界）：取 $u(\boldsymbol x)=G(\boldsymbol x,\boldsymbol r_1)$、$v(\boldsymbol x)=G(\boldsymbol x,\boldsymbol r_2)$，两者在 $S$ 上都为零，故边界项为零。

    **第二步**（用 $\delta$ 收积分）：由已知，$\nabla_{\boldsymbol x}^2u=-\delta(\boldsymbol x-\boldsymbol r_1)$、$\nabla_{\boldsymbol x}^2v=-\delta(\boldsymbol x-\boldsymbol r_2)$，左端化为 $-\int_Vu\,\delta(\boldsymbol x-\boldsymbol r_2)\,dV+\int_Vv\,\delta(\boldsymbol x-\boldsymbol r_1)\,dV=-G(\boldsymbol r_2,\boldsymbol r_1)+G(\boldsymbol r_1,\boldsymbol r_2)$。

    **结论**：左端为零，故 $G(\boldsymbol r_1,\boldsymbol r_2)=G(\boldsymbol r_2,\boldsymbol r_1)$；物理上即“$A$ 处电荷在 $B$ 处产生的电势等于 $B$ 处电荷在 $A$ 处产生的电势”。 $\square$

## 6. Green 表示定理

有核之后，任意源与任意 Dirichlet 边界数据的解都写成两项：体内源的积分加上边界数据的积分；边界形状只出现在 $G$ 里。

!!! abstract "定理 6.1（Green 表示定理）"
    设 $V$ 内充满真空，体电荷密度为 $\rho(\boldsymbol r_0)$，$\varphi$ 在 $V$ 内满足 $-\nabla^2\varphi=\rho/\varepsilon_0$，$G$ 为定义 5.1 的 Green 函数，则

    $$\varphi(\boldsymbol r)=\frac{1}{\varepsilon_0}\int_V\rho(\boldsymbol r_0)G(\boldsymbol r,\boldsymbol r_0)\,dV_0-\oint_S\varphi(\boldsymbol r_0)\frac{\partial G}{\partial n_0}\,dS_0 .$$

    第一项是体内源的贡献，第二项是边界数据的贡献；$\partial/\partial n_0$ 为对源点的外法向导数。

??? note "推导"
    **要证**：上式右端等于 $\varphi(\boldsymbol r)$。

    **已知**：第二 Green 恒等式（定理 5.1 证明中的公式）；$-\nabla^2\varphi=\rho/\varepsilon_0$；$G=0$ 于 $S$；由定理 5.1，$G(\boldsymbol r,\boldsymbol s)$ 作为 $\boldsymbol s$ 的函数满足 $\nabla_{\boldsymbol s}^2G=-\delta(\boldsymbol s-\boldsymbol r)$。

    **第一步**（消去边界上的法向导数）：取 $u(\boldsymbol s)=G(\boldsymbol r,\boldsymbol s)$、$v(\boldsymbol s)=\varphi(\boldsymbol s)$，边界项中 $u|_S=0$ 使 $u\partial_nv$ 消失，只剩 $-\oint_S\varphi\,\partial_nG\,dS$。这一步说明 Dirichlet 条件的妙处：它让本来未知的法向导数自动消失。

    **第二步**（左端用 $\delta$ 化简）：$\int_V(G\nabla^2\varphi-\varphi\nabla^2G)\,dV=-\dfrac1{\varepsilon_0}\int_V\rho G\,dV+\varphi(\boldsymbol r)$。

    **结论**：令两步相等并移项，得到表示公式。 $\square$

## 例题

!!! example "例 1.1（接地平面：感应电荷、受力与能量）"
    取 $q=1.0\ \mathrm{nC}$ 位于接地导体面 $z=0$ 上方 $d=1.0\ \mathrm{cm}$ 处。求 $\rho=0$ 与 $\rho=d$ 处的感应面电荷密度、$q$ 所受的力，以及把 $q$ 移到无穷远所需的外力功。

??? note "解答"
    **第一步**（面电荷）：由定理 2.1，$\sigma(0)=-\dfrac{q}{2\pi d^2}=-\dfrac{1.0\times10^{-9}}{2\pi\times10^{-4}}=-1.59\times10^{-6}\ \mathrm{C/m^2}$；$\rho=d$ 时 $\sigma=\sigma(0)/2^{3/2}\approx-5.6\times10^{-7}\ \mathrm{C/m^2}$。

    **第二步**（受力）：$F=\dfrac{q^2}{16\pi\varepsilon_0d^2}=\dfrac{8.99\times10^9\times(10^{-9})^2}{4\times10^{-4}}=2.25\times10^{-5}\ \mathrm{N}$，方向指向平面。

    **第三步**（能量）：把 $q$ 移到无穷远所需的外力功为 $W_{\text{ext}}=\int_d^\infty\dfrac{q^2}{16\pi\varepsilon_0 z^2}\,dz=\dfrac{q^2}{16\pi\varepsilon_0 d}=2.25\times10^{-7}\ \mathrm{J}$；相互作用能为 $-2.25\times10^{-7}\ \mathrm{J}$。

    **第四步**（核对）：$W_{\text{ext}}=Fd$ 的数值为 $2.25\times10^{-5}\times10^{-2}=2.25\times10^{-7}\ \mathrm{J}$；总感应电荷 $-q=-1.0\ \mathrm{nC}$ 也与定理 2.1 一致。 $\square$

!!! example "例 1.2（接地导体球：镜像电荷与受力）"
    半径 $R=5.0\ \mathrm{cm}$ 的接地导体球，球外距球心 $a=10\ \mathrm{cm}$ 处有点电荷 $q=1.0\ \mathrm{nC}$。求镜像电荷、球上总感应电荷与 $q$ 所受的力。

??? note "解答"
    **第一步**（镜像）：$q_0=-qR/a=-0.50\ \mathrm{nC}$，位于球心与 $q$ 的连线上、距球心 $R^2/a=2.5\ \mathrm{cm}$ 处。

    **第二步**（总感应电荷）：紧贴球外的高斯面内电荷即 $q_0$，故球上总感应电荷为 $-0.50\ \mathrm{nC}$。

    **第三步**（受力）：$q$ 与镜像相距 $a-R^2/a=7.5\ \mathrm{cm}$，$F=\dfrac{1}{4\pi\varepsilon_0}\dfrac{|qq_0|}{(7.5\times10^{-2})^2}=\dfrac{8.99\times10^9\times5.0\times10^{-19}}{5.6\times10^{-3}}=8.0\times10^{-7}\ \mathrm{N}$，指向球心。

    **第四步**（用定理 3.1 的闭式核对）：$\dfrac{1}{4\pi\varepsilon_0}\dfrac{q^2Ra}{(a^2-R^2)^2}=\dfrac{8.99\times10^9\times10^{-18}\times0.005}{5.6\times10^{-5}}=8.0\times10^{-7}\ \mathrm{N}$，两种算法一致。 $\square$

## 习题

1. 点电荷 $q$ 位于相对电容率 $\varepsilon_r$ 的介质（$z>0$）中，距 $z=0$ 的真空界面为 $d$。求 $q$ 所受的力，判断它被推向界面还是远离界面，并取 $\varepsilon_r=4$、$q=1.0\ \mathrm{nC}$、$d=1.0\ \mathrm{cm}$ 给出数值。
2. 半径 $R$ 的接地导体球壳内部空腔中，在距球心 $a<R$ 处有点电荷 $q$。求腔内电势的镜像表达式、$q$ 所受的力，以及腔壁上的总感应电荷。
3. 半径 $R=5.0\ \mathrm{cm}$ 的导体球孤立且净电荷为零，球外距球心 $a=10\ \mathrm{cm}$ 处有点电荷 $q=1.0\ \mathrm{nC}$。用“镜像电荷 + 球心补偿电荷”求 $q$ 所受的力，并说明它被吸引还是被排斥。

??? note "习题答案"
    **1.** 取 $\varepsilon_1=\varepsilon_r\varepsilon_0$、$\varepsilon_2=\varepsilon_0$，由定理 4.1 得 $q_0=q\dfrac{\varepsilon_r-1}{\varepsilon_r+1}>0$，与 $q$ 同号，故互相排斥：电荷被推向介质深处（高电容率一侧）。力的大小为

    $$F=\frac{q^2(\varepsilon_r-1)}{16\pi\varepsilon_r\varepsilon_0(\varepsilon_r+1)d^2}=3.4\times10^{-6}\ \mathrm{N},$$

    与直接代入 $\dfrac{1}{4\pi\varepsilon_r\varepsilon_0}\dfrac{qq_0}{(2d)^2}$ 所得相同。

    **2.** 镜像电荷 $q_0=-qR/a$ 位于距球心 $R^2/a>R$ 处（腔外），腔内电势为

    $$\varphi=\frac{1}{4\pi\varepsilon_0}\left[\frac{q}{|\boldsymbol r-\boldsymbol r_0|}-\frac{(R/a)q}{\left|\boldsymbol r-\frac{R^2}{a^2}\boldsymbol r_0\right|}\right],$$

    它与定理 3.1 同源，靠同一几何恒等式在 $r=R$ 上取零。$q$ 与镜像相距 $(R^2-a^2)/a$，吸引力大小为 $\dfrac{1}{4\pi\varepsilon_0}\dfrac{q^2Ra}{(R^2-a^2)^2}$，方向指向最近的腔壁；腔壁总感应电荷为 $-q$，因为导体内部场强为零，腔内电荷的场线必须全部终止在腔壁上。

    **3.** 球面接地部分给出镜像 $q_0=-qR/a$（距球心 $R^2/a$）；净电荷为零还要求球上总电荷为零，故在球心再补 $q_c=+qR/a$，使 $q_0+q_c=0$ 且球面仍等势。$q$ 处总场为两者之和：

    $$F=\frac{q}{4\pi\varepsilon_0}\left(\frac{q_c}{a^2}+\frac{q_0}{(a-R^2/a)^2}\right)=\frac{q^2R}{4\pi\varepsilon_0}\left(\frac{1}{a^3}-\frac{a}{(a^2-R^2)^2}\right).$$

    代入 $R=0.05$、$a=0.10$、$q=1.0\ \mathrm{nC}$ 得括弧值为 $1000-1778=-778\ \mathrm{m^{-3}}$，故 $F=-3.5\times10^{-7}\ \mathrm{N}$，为吸引力：中性导体球同样被点电荷吸住。

## 相关页面

- [边值问题的表述：三类边界条件与唯一性定理](boundary-value-formulation.md)：唯一性定理与三类边界条件，本页每次“构造 + 检验”的依据。
- [分离变量与电容矩阵](boundary-value-separation-capacitance.md)：边界不能反射时的级数路线，与本页互为补集。
- [静电场：库仑定律、高斯定理与电势](electrostatics.md)：点电荷电势、高斯定理与导体的静电平衡。
- [多极展开、电介质与宏观电磁场](multipoles-dielectrics.md)：偶极矩、极化与介质界面的进一步讨论。
- [稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)：磁场边值问题可用镜像电流处理，思路与这里一致。
