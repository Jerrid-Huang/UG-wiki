# 镜像法与 Green 函数

导体表面感应电荷的分布未知，直接积分没有落手处；镜像法把边界条件换成几个虚拟电荷，让"真实电荷 + 虚拟电荷"的场在边界上自动满足条件。Green 函数把这件事打包成一个核：它记录"边界如何响应一个单位点电荷"，任意源与任意边界数据的解都只是一次积分。本页给出接地平面、接地导体球、平面介质界面的镜像电荷，并把它们写成 Green 函数与表示定理。

!!! tip "前置与后续"
    - 前置：[边值问题的表述：三类边界条件与唯一性定理](boundary-value-formulation.md)（唯一性定理是本页每一次"验一个面就收工"的许可证）；[静电场](electrostatics.md)（点电荷电势、高斯定理与导体静电平衡）
    - 后续：[分离变量与电容矩阵](boundary-value-separation-capacitance.md)（边界不能反射时改用级数）；[多极展开、电介质与宏观电磁场](multipoles-dielectrics.md)（介质极化与偶极矩的进一步讨论）

## 1. 镜像法的思想

待求区域 $V$ 内没有导体，导体在外侧；未知的感应电荷全部落在 $V$ 的边界上。镜像法把边界上的感应电荷换成一个放在 $V$ 之外的虚拟电荷，把"未知分布"换成"已知点电荷"，代价是这只在边界条件被满足时才合法。合法性由唯一性定理（定理 4.1）支付：一旦新表达式在 $V$ 内满足方程、在 $S$ 上满足条件，它就是真解。

!!! abstract "定义 1.1（镜像法）"
    设待求区域 $V$ 的边界为导体面或介质界面。在 $V$ 之外（或界面之上）放置若干镜像电荷，使真实电荷与镜像电荷共同的场在边界上满足给定条件：接地导体面上 $\varphi=0$，绝缘导体面上 $\varphi$ 为常数，介质界面上 $\varphi$ 与法向 $D_n$ 连续。由唯一性定理，该场在 $V$ 内即原问题的解；镜像电荷只对 $V$ 内有效，$V$ 外的场必须另行求解，不能拿含镜像电荷的表达式去算导体内部的量。

## 2. 接地无限大导体平面

最简单的反射面是平面：一个点电荷与它的镜像关于平面成镜面对称，两项在平面上同分母、反号相消。

!!! abstract "定理 2.1（接地无限大导体平面）"
    接地导体面为 $z=0$，$z>0$ 半空间内点电荷 $q$ 位于 $(0,0,d)$，记 $\rho^2=x^2+y^2$。则 $z>0$ 中的电势为

    $$\varphi=\frac{q}{4\pi\varepsilon_0}\left[\frac{1}{\sqrt{\rho^2+(z-d)^2}}-\frac{1}{\sqrt{\rho^2+(z+d)^2}}\right],$$

    感应面电荷密度 $\sigma(\rho)=-\dfrac{qd}{2\pi(\rho^2+d^2)^{3/2}}$，总感应电荷为 $-q$，$q$ 受力 $\boldsymbol F=-\dfrac{q^2}{16\pi\varepsilon_0d^2}\hat{\boldsymbol z}$。

??? note "推导"
    **要证**：上式在 $z=0$ 上取零值、在 $z>0$ 内只有 $(0,0,d)$ 一个奇点，并给出所列的 $\sigma$、总感应电荷与受力。

    **已知**：(1) 点电荷电势 $q/(4\pi\varepsilon_0r)$ 在自身之外满足 Laplace 方程；(2) $E_n=-\partial_n\varphi$，$\sigma=\varepsilon_0E_n$；(3) 叠加原理与唯一性定理。

    **第一步**（边界条件）：在 $z=0$ 上两项的分母同时等于 $\sqrt{\rho^2+d^2}$，一正一负恰好相消，$\varphi(x,y,0)=0$，接地条件满足。

    **第二步**（方程与唯一性）：$z>0$ 内两项各自是 Laplace 方程的解，叠加仍是；奇点只有 $(0,0,d)$，其邻域行为与 $q/(4\pi\varepsilon_0r)$ 一致，故 Poisson 方程在 $z>0$ 内成立。由唯一性定理，此式即真解，镜像电荷 $-q$ 位于 $(0,0,-d)$。

    **第三步**（面电荷与总电量）：在 $z=0$ 处两项的 $z$ 导数同号相加，$\partial_z\varphi=\dfrac{qd}{2\pi\varepsilon_0(\rho^2+d^2)^{3/2}}$，故 $\sigma=-\varepsilon_0\partial_z\varphi=-\dfrac{qd}{2\pi(\rho^2+d^2)^{3/2}}$。沿平面作面积分，利用 $\int_0^\infty\rho\,d\rho/(\rho^2+d^2)^{3/2}=1/d$，得

    $$Q_{\text{ind}}=-\frac{qd}{2\pi}\cdot2\pi\cdot\frac1d=-q .$$

    **第四步**（受力）：$q$ 所在处只有镜像电荷的场，两者相距 $2d$，故 $F=\dfrac{1}{4\pi\varepsilon_0}\dfrac{q(-q)}{(2d)^2}$，方向沿 $-\hat{\boldsymbol z}$，即被平面吸住。

    **结论**：所列 $\varphi,\sigma,Q_{\text{ind}},\boldsymbol F$ 全部成立。$\square$

## 3. 接地导体球外的点电荷

球面也能"反射"，只是镜像电荷不在对称点，而在球的反演点：位置按 $R^2/a$ 缩放，电量按 $-qR/a$ 缩放。几何恒等式保证了球面上两项的分母成比例。

!!! abstract "定理 3.1（接地导体球外的点电荷）"
    半径 $R$ 的接地导体球心在原点，点电荷 $q$ 位于 $\boldsymbol r_0$，$|\boldsymbol r_0|=a>R$。球外电势为

    $$\varphi(\boldsymbol r)=\frac{1}{4\pi\varepsilon_0}\left[\frac{q}{|\boldsymbol r-\boldsymbol r_0|}-\frac{(R/a)q}{\left|\boldsymbol r-\frac{R^2}{a^2}\boldsymbol r_0\right|}\right],$$

    即镜像电荷 $q_0=-qR/a$ 位于距球心 $R^2/a$ 处（与 $q$ 同侧）；球上总感应电荷为 $q_0$，$q$ 受吸引力 $F=-\dfrac{1}{4\pi\varepsilon_0}\dfrac{q^2Ra}{(a^2-R^2)^2}$。

??? note "推导"
    **要证**：$|\boldsymbol r|=R$ 上 $\varphi=0$，球外只有 $\boldsymbol r_0$ 处奇点，且总感应电荷与受力如上。

    **已知**：(1) 叠加原理；(2) 唯一性定理；(3) 球外紧贴球面的高斯面所围电荷即球上感应电荷。

    **第一步**（几何恒等式）：对 $|\boldsymbol r|=R$ 有

    $$\left|\boldsymbol r-\frac{R^2}{a^2}\boldsymbol r_0\right|^2=R^2-2\frac{R^2}{a^2}\boldsymbol r\cdot\boldsymbol r_0+\frac{R^4}{a^2}=\frac{R^2}{a^2}|\boldsymbol r-\boldsymbol r_0|^2,$$

    因为 $|\boldsymbol r-\boldsymbol r_0|^2=R^2-2\boldsymbol r\cdot\boldsymbol r_0+a^2$。开方得 $\left|\boldsymbol r-\frac{R^2}{a^2}\boldsymbol r_0\right|=(R/a)|\boldsymbol r-\boldsymbol r_0|$。

    **第二步**（边界条件）：代入第一步，第二项化为 $\dfrac{(R/a)q}{(R/a)|\boldsymbol r-\boldsymbol r_0|}=\dfrac{q}{|\boldsymbol r-\boldsymbol r_0|}$，与第一项相消，$\varphi=0$ 于球面。

    **第三步**（方程与唯一性）：球外两项都是 Laplace 解，奇点只有 $\boldsymbol r_0$；$|\boldsymbol r|=R$ 是区域边界。由唯一性定理，此式即球外的解。

    **第四步**（感应电荷与受力）：紧贴球外的高斯面内总电荷为 $q_0=-qR/a$，故球上总感应电荷等于 $q_0$；$q$ 处场由镜像电荷单独产生，两者相距 $a-R^2/a=(a^2-R^2)/a$，故 $F=\dfrac{1}{4\pi\varepsilon_0}\dfrac{qq_0}{(a-R^2/a)^2}=-\dfrac{1}{4\pi\varepsilon_0}\dfrac{q^2Ra}{(a^2-R^2)^2}$。

    **结论**：所列 $\varphi$、感应电荷与受力成立。$\square$

若球不接地而是孤立且带总电荷 $Q_T$，则在球心再放一个点电荷 $Q_T-q_0$，球面仍等势，只是常数不为零——这正是"等势 + 总电量"条件的用法。当 $a\to\infty$ 时 $q_0\to0$、球心电荷趋于 $Q_T$，回到孤立球的均匀带电状态。

## 4. 平面介质界面

介质界面上没有自由电荷，但两侧的介电常数不同：$\varphi$ 连续、$\varepsilon\partial_n\varphi$ 连续这两个衔接条件同时管用，因此两侧要各配一组"有效电荷"。

!!! abstract "定理 4.1（平面介质界面上的点电荷）"
    界面 $z=0$ 把空间分成 $z>0$ 的介质 $\varepsilon_1$ 与 $z<0$ 的介质 $\varepsilon_2$；点电荷 $q$ 在 $z>0$ 中、距界面 $d$。设 $r_1,r_2$ 分别是场点到 $(0,0,d)$、$(0,0,-d)$ 的距离，则

    $$\varphi_1=\frac{1}{4\pi\varepsilon_1}\left(\frac{q}{r_1}+\frac{q_0}{r_2}\right),\qquad q_0=\frac{\varepsilon_1-\varepsilon_2}{\varepsilon_1+\varepsilon_2}q,$$

    $$\varphi_2=\frac{1}{4\pi\varepsilon_2}\frac{q_1}{r_1},\qquad q_1=\frac{2\varepsilon_2}{\varepsilon_1+\varepsilon_2}q .$$

    注意两侧的"有效电荷"不同：$z>0$ 看到 $q$ 与 $q_0$，$z<0$ 只看到 $q_1$。

??? note "推导"
    **要证**：在 $z=0$ 上 $\varphi_1=\varphi_2$ 且 $\varepsilon_1\partial_z\varphi_1=\varepsilon_2\partial_z\varphi_2$。

    **已知**：(1) 界面无自由电荷时法向 $\boldsymbol D$ 连续，即 $\varepsilon_1\partial_z\varphi_1=\varepsilon_2\partial_z\varphi_2$；(2) 电势处处连续；(3) 每个区域内各自满足 Poisson 方程，源只在 $z>0$。

    **第一步**（电势连续）：$z=0$ 上 $r_1=r_2=r$，故 $\varphi_1=\dfrac{q+q_0}{4\pi\varepsilon_1r}$，$\varphi_2=\dfrac{q_1}{4\pi\varepsilon_2r}$。代入 $q_0,q_1$ 得 $\dfrac{q+q_0}{\varepsilon_1}=\dfrac{2q}{\varepsilon_1+\varepsilon_2}=\dfrac{q_1}{\varepsilon_2}$，两侧相等。

    **第二步**（法向 $\boldsymbol D$ 连续）：$z=0$ 上 $\partial_z(1/r_1)=d/r^3$、$\partial_z(1/r_2)=-d/r^3$，故 $\varepsilon_1\partial_z\varphi_1=\dfrac{d}{4\pi r^3}(q-q_0)$，$\varepsilon_2\partial_z\varphi_2=\dfrac{d}{4\pi r^3}q_1$；而直接相减给出 $q-q_0=q\cdot\dfrac{2\varepsilon_2}{\varepsilon_1+\varepsilon_2}=q_1$，故二者相等。

    **结论**：两组表达式满足全部界面条件，由唯一性定理分别是两区域的解。$\square$

两个极限可作核对：$\varepsilon_2\to\infty$ 时 $q_0\to-q$，回到定理 2.1 的接地导体平面（导体是 $\varepsilon\to\infty$ 的极限）；$\varepsilon_2=\varepsilon_1$ 时 $q_0=0$、$q_1=q$，界面消失。

## 5. Dirichlet Green 函数

唯一性定理保证解唯一却不给算式，镜像法给算式却依赖能反射的几何。Green 函数把两者的经验打包成一个核：它记录"在 $\boldsymbol r_0$ 放一个单位点电荷时，边界如何响应"。有了这个核，边界形状的差异全部被吸收进核本身。

!!! abstract "定义 5.1（Dirichlet Green 函数）"
    区域 $V$ 的 Green 函数 $G(\boldsymbol r,\boldsymbol r_0)$ 满足

    $$\nabla_0^2G(\boldsymbol r,\boldsymbol r_0)=-\delta(\boldsymbol r-\boldsymbol r_0),\qquad G(\boldsymbol r,\boldsymbol r_0)=0\ (\boldsymbol r_0\in S,\ \boldsymbol r\in V),$$

    其中 $\nabla_0^2$ 是对源点 $\boldsymbol r_0$ 的 Laplace 算子。它与点电荷电势的关系是 $\varphi_{\text{点}}=qG/\varepsilon_0$：无界空间中 $G=1/(4\pi|\boldsymbol r-\boldsymbol r_0|)$，半空间 $z>0$ 中 $G$ 就是定理 2.1 的两个分母之差，第二项是镜像电荷的贡献。

!!! abstract "定理 5.1（Green 函数的对称性）"
    Dirichlet Green 函数关于两个自变量对称：$G(\boldsymbol r,\boldsymbol r_0)=G(\boldsymbol r_0,\boldsymbol r)$。

??? note "证明"
    **要证**：$G(\boldsymbol r,\boldsymbol r_0)-G(\boldsymbol r_0,\boldsymbol r)=0$。

    **已知**：(1) $\nabla_s^2G(\boldsymbol r,\boldsymbol s)=-\delta(\boldsymbol s-\boldsymbol r)$，且 $G=0$ 当 $\boldsymbol s\in S$；(2) 第二 Green 恒等式 $\int_V(u\nabla^2v-v\nabla^2u)\,dV=\oint_S(u\partial_nv-v\partial_nu)\,dS$。

    **第一步**（选两个都消失的边界）：取 $u(\boldsymbol s)=G(\boldsymbol r,\boldsymbol s)$、$v(\boldsymbol s)=G(\boldsymbol r_0,\boldsymbol s)$，两者在 $S$ 上都为零，故 (2) 的边界项为零。

    **第二步**（用 $\delta$ 收积分）：由 (1)，$\nabla_s^2u=-\delta(\boldsymbol s-\boldsymbol r)$、$\nabla_s^2v=-\delta(\boldsymbol s-\boldsymbol r_0)$，左端化为 $-\int_Vu\,\delta(\boldsymbol s-\boldsymbol r_0)\,dV_s+\int_Vv\,\delta(\boldsymbol s-\boldsymbol r)\,dV_s=-G(\boldsymbol r,\boldsymbol r_0)+G(\boldsymbol r_0,\boldsymbol r)$。

    **结论**：左端为零，故 $G(\boldsymbol r,\boldsymbol r_0)=G(\boldsymbol r_0,\boldsymbol r)$；物理上即"$A$ 处电荷在 $B$ 处产生的电势等于 $B$ 处电荷在 $A$ 处产生的电势"。$\square$

## 6. Green 表示定理

有了核，任意源与任意 Dirichlet 数据的解都写成两项：体内源的积分，加上边界数据的积分。边界形状只出现在 $G$ 里，公式本身与几何无关。

!!! abstract "定理 6.1（Green 表示定理）"
    设 $V$ 内充满真空，$\varphi$ 在 $V$ 内满足 $-\nabla^2\varphi=\rho/\varepsilon_0$，$G$ 为定义 5.1 的 Green 函数，则

    $$\varphi(\boldsymbol r)=\frac{1}{\varepsilon_0}\int_V\rho(\boldsymbol r_0)G(\boldsymbol r,\boldsymbol r_0)\,dV_0-\oint_S\varphi(\boldsymbol r_0)\frac{\partial G}{\partial n_0}\,dS_0 .$$

    第一项是体内源的贡献，第二项是边界数据的贡献；$\partial/\partial n_0$ 为对源点的外法向导数。

??? note "推导"
    **要证**：上式右端等于 $\varphi(\boldsymbol r)$。

    **已知**：(1) 第二 Green 恒等式（定理 5.1 的 (2)）；(2) $-\nabla^2\varphi=\rho/\varepsilon_0$；(3) $G=0$ 于 $S$。

    **第一步**（消去边界上的法向导数）：取 $u=G(\boldsymbol r,\boldsymbol s)$、$v=\varphi(\boldsymbol s)$，边界项中 $u|_S=0$ 使 $u\partial_nv$ 消失，只剩 $-\oint_S\varphi\,\partial_{n}G\,dS$。这一步说明 Dirichlet 条件的妙处：它让一个本来未知的法向导数自动消失。

    **第二步**（左端用 $\delta$ 化简）：$\int_V(G\nabla^2\varphi-\varphi\nabla^2G)\,dV=-\dfrac1{\varepsilon_0}\int_V\rho G\,dV+\varphi(\boldsymbol r)$。

    **结论**：令两步相等并移项，得到表示公式。$\square$

半空间的 $G$ 给出一个可核对的能量值：把 $q$ 从无穷远搬到距平面 $d$ 处，它在自己位置感受到的电势只来自感应电荷，等于 $q$ 乘上 $G$ 的规则部分（即去掉 $1/(4\pi|\boldsymbol r-\boldsymbol r_0|)$ 之后剩下的那项），在半空间下为 $\varphi_{\text{ind}}=-q/(8\pi\varepsilon_0d)$；于是总静电能 $W=\frac12q\varphi_{\text{ind}}=-q^2/(16\pi\varepsilon_0d)$，与例 1.1 的数值一致。球外区域的 Green 函数则是定理 3.1 的两项，$G$ 的这个"镜像形式"只对平面、球、柱才写得如此简单。

## 例题

!!! example "例 1.1（接地平面：感应电荷、受力与能量）"
    取 $q=1.0\ \mathrm{nC}$ 位于接地导体面 $z=0$ 上方 $d=1.0\ \mathrm{cm}$ 处。求 $\rho=0$ 与 $\rho=d$ 处的感应面电荷密度、$q$ 所受的力，以及把 $q$ 移到无穷远所需的外力功。

??? note "解答"
    **第一步**（面电荷）：由定理 2.1，$\sigma(0)=-\dfrac{q}{2\pi d^2}=-\dfrac{1.0\times10^{-9}}{2\pi\times10^{-4}}=-1.59\times10^{-6}\ \mathrm{C/m^2}$；$\rho=d$ 时 $\sigma=\sigma(0)/2^{3/2}\approx-5.6\times10^{-7}\ \mathrm{C/m^2}$。

    **第二步**（受力）：$F=\dfrac{q^2}{16\pi\varepsilon_0d^2}=\dfrac{8.99\times10^9\times(10^{-9})^2}{4\times10^{-4}}=2.25\times10^{-5}\ \mathrm{N}$，方向指向平面。

    **第三步**（能量）：$W=-\dfrac{q^2}{16\pi\varepsilon_0d}=-Fd=-2.25\times10^{-7}\ \mathrm{J}$，故外力需做功 $+2.25\times10^{-7}\ \mathrm{J}$。

    **第四步**（核对）：$F$ 与 $W$ 共用分母 $16\pi\varepsilon_0$，必有 $W=-Fd$，而 $2.25\times10^{-5}\times10^{-2}$ 正好给出 $2.25\times10^{-7}$；总感应电荷 $-q=-1.0\ \mathrm{nC}$ 也与定理 2.1 一致。$\square$

!!! example "例 1.2（接地导体球：镜像电荷与受力）"
    半径 $R=5.0\ \mathrm{cm}$ 的接地导体球，球外距球心 $a=10\ \mathrm{cm}$ 处有点电荷 $q=1.0\ \mathrm{nC}$。求镜像电荷、球上总感应电荷与 $q$ 所受的力。

??? note "解答"
    **第一步**（镜像）：$q_0=-qR/a=-0.50\ \mathrm{nC}$，位于球心与 $q$ 的连线上、距球心 $R^2/a=2.5\ \mathrm{cm}$ 处。

    **第二步**（总感应电荷）：紧贴球外的高斯面内电荷即 $q_0$，故球上总感应电荷为 $-0.50\ \mathrm{nC}$。

    **第三步**（受力）：$q$ 与镜像相距 $a-R^2/a=7.5\ \mathrm{cm}$，$F=\dfrac{1}{4\pi\varepsilon_0}\dfrac{|qq_0|}{(7.5\times10^{-2})^2}=\dfrac{8.99\times10^9\times5.0\times10^{-19}}{5.6\times10^{-3}}=8.0\times10^{-7}\ \mathrm{N}$，指向球心。

    **第四步**（用定理 3.1 的闭式核对）：$\dfrac{1}{4\pi\varepsilon_0}\dfrac{q^2Ra}{(a^2-R^2)^2}=\dfrac{8.99\times10^9\times10^{-18}\times0.005}{5.6\times10^{-5}}=8.0\times10^{-7}\ \mathrm{N}$，两种算法一致。$\square$

## 习题

1. 点电荷 $q$ 位于相对电容率 $\varepsilon_r$ 的介质（$z>0$）中、距真空界面（$z<0$）为 $d$。求 $q$ 所受的力，判断它被推向界面还是远离界面，并取 $\varepsilon_r=4$、$q=1.0\ \mathrm{nC}$、$d=1.0\ \mathrm{cm}$ 给出数值。
2. 半径 $R$ 的接地导体球壳内部（球腔）在距球心 $a<R$ 处有点电荷 $q$。求腔内电势的镜像表达式、$q$ 所受的力，以及腔壁上的总感应电荷。
3. 半径 $R=5.0\ \mathrm{cm}$ 的导体球孤立且净电荷为零，球外距球心 $a=10\ \mathrm{cm}$ 处有点电荷 $q=1.0\ \mathrm{nC}$。用"镜像电荷 + 球心补偿电荷"求 $q$ 所受的力，并说明它被吸引还是被排斥。

??? note "习题答案"
    **1.** 取 $\varepsilon_1=\varepsilon_r\varepsilon_0$、$\varepsilon_2=\varepsilon_0$，由定理 4.1 得 $q_0=q\dfrac{\varepsilon_r-1}{\varepsilon_r+1}>0$，与 $q$ 同号，故互相排斥：电荷被推向介质深处（高 $\varepsilon$ 的一侧）。力的大小为

    $$F=\frac{q^2(\varepsilon_r-1)}{16\pi\varepsilon_r\varepsilon_0(\varepsilon_r+1)d^2}=3.4\times10^{-6}\ \mathrm{N},$$

    与直接代入 $\dfrac{1}{4\pi\varepsilon_r\varepsilon_0}\dfrac{qq_0}{(2d)^2}$ 所得相同。

    **2.** 镜像电荷 $q_0=-qR/a$ 位于距球心 $R^2/a>R$ 处（腔外），腔内电势为

    $$\varphi=\frac{1}{4\pi\varepsilon_0}\left[\frac{q}{|\boldsymbol r-\boldsymbol r_0|}-\frac{(R/a)q}{\left|\boldsymbol r-\frac{R^2}{a^2}\boldsymbol r_0\right|}\right],$$

    它与定理 3.1 同源，靠同一几何恒等式在 $r=R$ 上取零。$q$ 与镜像相距 $(R^2-a^2)/a$，力的大小 $\dfrac{1}{4\pi\varepsilon_0}\dfrac{q^2Ra}{(R^2-a^2)^2}$，方向指向最近的腔壁；腔壁总感应电荷为 $-q$，因为导体内部场强为零，腔内电荷的场线必须全部终止在腔壁上。

    **3.** 球面接地部分给出镜像 $q_0=-qR/a$（距球心 $R^2/a$）；净电荷为零还要求球上总电荷为零，故在球心再补 $q_c=+qR/a$，使 $q_0+q_c=0$ 且球面仍等势。$q$ 处总场为两者之和：

    $$F=\frac{q}{4\pi\varepsilon_0}\left(\frac{q_c}{a^2}+\frac{q_0}{(a-R^2/a)^2}\right)=\frac{q^2R}{4\pi\varepsilon_0}\left(\frac{1}{a^3}-\frac{a}{(a^2-R^2)^2}\right).$$

    代入 $R=0.05$、$a=0.10$、$q=1.0\ \mathrm{nC}$ 得括弧值为 $1000-1778=-778\ \mathrm{m^{-3}}$，故 $F=-3.5\times10^{-7}\ \mathrm{N}$，为吸引力：中性导体球同样被点电荷吸住。

## 相关页面

- [边值问题的表述：三类边界条件与唯一性定理](boundary-value-formulation.md)：唯一性定理与三类边界条件，本页每次"构造 + 检验"的依据。

- [分离变量与电容矩阵](boundary-value-separation-capacitance.md)：边界不能反射时的级数路线，与本页互为补集。

- [静电场：库仑定律、高斯定理与电势](electrostatics.md)：点电荷电势、高斯定理与导体的静电平衡。

- [多极展开、电介质与宏观电磁场](multipoles-dielectrics.md)：偶极矩、极化与介质界面的进一步讨论。

- [稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)：磁场边值问题可用镜像电流处理，思路与这里一致。

- [电磁学索引](index.md)：本区各页的总览与阅读顺序。
