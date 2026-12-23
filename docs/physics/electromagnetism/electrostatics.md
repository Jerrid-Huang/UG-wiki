# 静电场：库仑定律、高斯定理与电势

电荷之间的相互作用如何跨越真空传递？本页把“力”拆成“场”：由库仑定律定义电场强度，用通量与环流分别得到高斯定理和静电场环路定理，再由路径无关性引入电势与 Poisson 方程，并把场用于导体、电介质、电容与静电能。导体与场能专题见[导体、电容与静电场能量](conductors-capacitors-energy.md)，边值问题见[静电场的边值问题：唯一性与镜像法](boundary-value.md)。

!!! tip "前置与后续"
    - 前置：[数学物理方程与定解问题](../../math/math-physics/pde-modeling.md)（矢量分析、散度定理与 Poisson 方程）
    - 后续：[导体、电容与静电场能量](conductors-capacitors-energy.md)（导体表面电荷与场能）；[麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](maxwell-waves.md)（位移电流与电磁波）

## 1. 电荷与电场强度

静电力由库仑定律给出；为了把它改写成“电荷产生场、场作用于电荷”，需要定义电场强度与叠加原理。

!!! abstract "定义 1.1（库仑定律）"
    真空中两个静止点电荷之间的作用力沿连线，大小与电荷量乘积成正比、与距离平方成反比：

    $$F=\frac{1}{4\pi\varepsilon_0}\frac{|q_1q_2|}{r^2},\qquad \varepsilon_0=8.854\times10^{-12}\ \mathrm{C^2/(N\cdot m^2)} .$$

    矢量形式为 $\boldsymbol F_{12}=\dfrac{1}{4\pi\varepsilon_0}\dfrac{q_1q_2}{r_{12}^3}\boldsymbol r_{12}$，其中 $\boldsymbol r_{12}=\boldsymbol r_2-\boldsymbol r_1$ 由电荷 1 指向电荷 2，$q_1q_2>0$ 时相斥。$\varepsilon_0$ 为真空电容率（permittivity of vacuum），$k=1/(4\pi\varepsilon_0)=8.99\times10^9\ \mathrm{N\cdot m^2/C^2}$ 为库仑常数。

!!! abstract "定义 1.2（电场强度）"
    把试探电荷 $q_0$（电量足够小，不显著改变场源分布）放在空间某点，受力为 $\boldsymbol F$，定义该点的**电场强度**（electric field strength）

    $$\boldsymbol E=\frac{\boldsymbol F}{q_0}.$$

    $\boldsymbol E$ 只与场源分布和场点位置有关，与 $q_0$ 无关，单位为 $\mathrm{V/m}=\mathrm{N/C}$。点电荷 $Q$ 的场强为 $\boldsymbol E=\dfrac{1}{4\pi\varepsilon_0}\dfrac{Q}{r^2}\hat{\boldsymbol r}$，其中 $\hat{\boldsymbol r}=\boldsymbol r/r$ 由源点指向场点；多个电荷或连续分布时，叠加原理给出

    $$\boldsymbol E=\sum_i\boldsymbol E_i,\qquad \boldsymbol E=\frac{1}{4\pi\varepsilon_0}\int\frac{\hat{\boldsymbol r}}{r^2}\,dq ,$$

    式中 $\boldsymbol r$ 由电荷元 $dq$ 所在源点指向场点，$r=|\boldsymbol r|$。

## 2. 电通量与高斯定理

场强是逐点矢量，直接积分往往困难；电通量把闭合面上的场汇总为标量，高斯定理把它与面内电荷联系起来。

!!! abstract "定义 2.1（电通量）"
    在曲面 $S$ 上取面元 $d\boldsymbol S=\hat{\boldsymbol n}\,dS$（$\hat{\boldsymbol n}$ 为单位法向量），定义电场穿过 $S$ 的**电通量**（electric flux）

    $$\Phi_e=\int_S\boldsymbol E\cdot d\boldsymbol S.$$

    开放曲面的法向可任选一侧；闭合曲面约定 $\hat{\boldsymbol n}$ 指向外侧，此时 $\Phi_e$ 度量电场线净流出的条数。单位为 $\mathrm{N\cdot m^2/C}=\mathrm{V\cdot m}$。

!!! abstract "定理 2.1（高斯定理）"
    真空中对任意闭合曲面 $S$，

    $$\oint_S\boldsymbol E\cdot d\boldsymbol S=\frac{q_{\text{内}}}{\varepsilon_0},$$

    其中 $q_{\text{内}}$ 为 $S$ 所围电荷的代数和。微分形式为 $\nabla\cdot\boldsymbol E=\rho/\varepsilon_0$，其中 $\rho$ 为电荷体密度。

??? note "证明"
    **要证**：高斯定理的积分形式与微分形式。

    **已知**：点电荷 $Q$ 的场与叠加原理（定义 1.2）；立体角性质。

    **第一步**（点电荷在面内）：面元 $d\boldsymbol S$ 对该电荷张的立体角为 $d\Omega=\cos\theta\,dS/r^2$（$\theta$ 为 $\boldsymbol r$ 与 $\hat{\boldsymbol n}$ 的夹角），故 $\boldsymbol E\cdot d\boldsymbol S=\dfrac{Q}{4\pi\varepsilon_0}d\Omega$；整张曲面对内部点张成 $4\pi$，积分得 $Q/\varepsilon_0$。

    **第二步**（点电荷在面外）：从点电荷发出的射线一进一出，对应面元张同一立体角元，但外法向与射线的夹角一钝一锐，$d\Omega$ 反号，通量逐一抵消为零。

    **第三步**（叠加与微分形式）：对每个点电荷分别用前两步再求和，得 $\oint_S\boldsymbol E\cdot d\boldsymbol S=q_{\text{内}}/\varepsilon_0$；取 $S$ 为体积 $V$ 的边界，由散度定理得 $\nabla\cdot\boldsymbol E=\rho/\varepsilon_0$。

    **结论**：积分与微分形式均成立。 $\square$

高斯定理对任意闭合曲面成立，但只有对称性使场在面上大小恒定、方向与法向夹角固定时，才能由它解出场强。对球对称、轴对称和平面对称的电荷分布，分别取同心球面、同轴圆柱面与扁盒形闭合曲面（高斯面），可解出均匀带电球壳、无限长带电直线（线电荷密度 $\lambda$，$E=\lambda/(2\pi\varepsilon_0r)$）与无限大平面（面电荷密度 $\sigma$，$E=\sigma/(2\varepsilon_0)$）的场。

## 3. 环路定理与电势

高斯定理给出通量，却不给出环流；环路定理说明静电力做功与路径无关，并引出电势。

!!! abstract "定理 3.1（静电场环路定理）"
    场源电荷静止时，静电场沿任意闭合路径的环流为零：

    $$\oint_L\boldsymbol E\cdot d\boldsymbol l=0,\qquad \nabla\times\boldsymbol E=\boldsymbol 0 .$$

??? note "证明"
    **要证**：对任意闭合路径 $L$，$\oint_L\boldsymbol E\cdot d\boldsymbol l=0$。

    **已知**：点电荷 $Q$ 的场与叠加原理（定义 1.2）。

    **第一步**（单个点电荷，任意路径）：沿 $A\to B$ 取位移元 $d\boldsymbol l$。由 $\boldsymbol r\cdot d\boldsymbol l=r\,dr$，

    $$\boldsymbol E\cdot d\boldsymbol l=\frac{Q}{4\pi\varepsilon_0}\frac{\boldsymbol r\cdot d\boldsymbol l}{r^3}=\frac{Q}{4\pi\varepsilon_0}\frac{dr}{r^2},$$

    故 $\int_A^B\boldsymbol E\cdot d\boldsymbol l=\dfrac{Q}{4\pi\varepsilon_0}\Big(\dfrac{1}{r_A}-\dfrac{1}{r_B}\Big)$，其中 $r_A,r_B$ 为电荷到 $A,B$ 的距离。

    **第二步**（闭合路径与叠加）：取 $A=B$，单点电荷的积分值为零；任意分布的场是各点电荷场之和，闭路积分逐项为零。

    **结论**：$\oint_L\boldsymbol E\cdot d\boldsymbol l=0$，静电场无旋。 $\square$

!!! abstract "定义 3.1（电势与电势能）"
    由定理 3.1，线积分只依赖端点。选定参考点 $P_0$（通常取无穷远）后定义**电势**（electric potential）

    $$\varphi(A)=\int_A^{P_0}\boldsymbol E\cdot d\boldsymbol l,\qquad \varphi(A)-\varphi(B)=\int_A^B\boldsymbol E\cdot d\boldsymbol l .$$

    电势单位为伏特 $\mathrm{V}=\mathrm{J/C}$。点电荷的电势为 $\varphi=\dfrac{Q}{4\pi\varepsilon_0r}$，且 $\varphi=\sum_i\varphi_i$。电荷 $q$ 在电势 $\varphi$ 处的**电势能**（electric potential energy）为 $W=q\varphi$；$\boldsymbol E=-\nabla\varphi$，等势面与电场线正交。

!!! abstract "定理 3.2（Poisson 方程）"
    真空中电势满足 Poisson 方程 $\nabla^2\varphi=-\rho/\varepsilon_0$，其中 $\nabla^2=\nabla\cdot\nabla$ 为 Laplace 算子；无电荷区域退化为 Laplace 方程 $\nabla^2\varphi=0$。

??? note "证明"
    **要证**：$\nabla^2\varphi=-\rho/\varepsilon_0$。

    **已知**：高斯定理的微分形式（定理 2.1）与 $\boldsymbol E=-\nabla\varphi$（定义 3.1）。

    **第一步**（代入）：由 $\boldsymbol E=-\nabla\varphi$ 得 $\nabla\cdot\boldsymbol E=-\nabla\cdot\nabla\varphi=-\nabla^2\varphi$。

    **第二步**（对照高斯定理）：与 $\nabla\cdot\boldsymbol E=\rho/\varepsilon_0$ 比较，得 $-\nabla^2\varphi=\rho/\varepsilon_0$，即 $\nabla^2\varphi=-\rho/\varepsilon_0$；$\rho=0$ 时退化为 Laplace 方程。

    **结论**：Poisson 方程成立。 $\square$

## 4. 导体与静电平衡

把静电场用于导体，先要确定自由电荷停止宏观移动后的状态。

!!! abstract "定义 4.1（静电平衡）"
    导体中的自由电荷重新分布，直到内部无宏观电流、电荷分布稳定，这一状态称为**静电平衡**（electrostatic equilibrium）；金属的弛豫时间约 $10^{-14}\ \mathrm{s}$。

!!! abstract "定理 4.1（静电平衡导体的性质）"
    处于静电平衡的导体满足：(1) 内部 $\boldsymbol E=\boldsymbol 0$；(2) 表面附近的场强垂直于表面；(3) 导体是等势体，表面是等势面；(4) 净电荷只分布在表面；(5) 表面外侧附近的场强大小为 $E=\sigma/\varepsilon_0$，方向沿外法向，$\sigma$ 为当地面电荷密度。

??? note "证明"
    **要证**：定理 4.1 的五条性质。

    **已知**：静电平衡的定义（定义 4.1）；自由电荷受力 $\boldsymbol F=q\boldsymbol E$（定义 1.2）；电势差与场强关系（定义 3.1）；高斯定理（定理 2.1）。

    **第一步**（证 (1)）：若内部 $\boldsymbol E\ne\boldsymbol 0$，自由电荷仍受力移动，与平衡矛盾，故 $\boldsymbol E=\boldsymbol 0$。

    **第二步**（证 (2)）：若有切向场 $E_t\ne0$，表面自由电荷受切向力滑动，与平衡矛盾，故场强沿法向。

    **第三步**（证 (3)）：内部 $\boldsymbol E=\boldsymbol 0$，任意两点间取完全位于导体内部或沿表面的路径，$\varphi(A)-\varphi(B)=\int_A^B\boldsymbol E\cdot d\boldsymbol l=0$。

    **第四步**（证 (4)）：在导体内部任取闭合曲面，由 (1) 与高斯定理，所围净电荷为零；故净电荷只能分布在表面。

    **第五步**（证 (5)）：作跨越表面的扁圆柱形高斯面（底面积 $\Delta S$），侧面积趋于零；内底面 $\boldsymbol E=\boldsymbol 0$、侧面场强与法向垂直，通量只剩外底面的 $E\Delta S$。面内电荷为 $\sigma\Delta S$，由定理 2.1 得 $E\Delta S=\sigma\Delta S/\varepsilon_0$，即 $E=\sigma/\varepsilon_0$，方向沿外法向。

    **结论**：五条性质成立。 $\square$

## 5. 电介质与电容

导体之外，电介质在外场中极化并出现束缚电荷，真空中的高斯定理需要相应修正；把一对导体的储荷能力量化，则得到电容。

!!! abstract "定义 5.1（极化强度）"
    取体积元 $\Delta V$，定义单位体积内分子电偶极矩的矢量和为**极化强度**（polarization）

    $$\boldsymbol P=\frac{1}{\Delta V}\sum_i\boldsymbol p_i .$$

    介质中出现**极化电荷**（束缚电荷，bound charge），其体密度与面密度分别为

    $$\rho'=-\nabla\cdot\boldsymbol P,\qquad \sigma'=\boldsymbol P\cdot\hat{\boldsymbol n},$$

    其中 $\hat{\boldsymbol n}$ 为介质表面的外法向。各向同性线性介质中 $\boldsymbol P=\chi_e\varepsilon_0\boldsymbol E$，$\chi_e$ 为电极化率（electric susceptibility），$\varepsilon_r=1+\chi_e$ 为相对电容率（relative permittivity），$\varepsilon=\varepsilon_0\varepsilon_r$ 为电容率（permittivity）；$\boldsymbol P$ 的单位为 $\mathrm{C/m^2}$。

!!! abstract "定义 5.2（电位移）"
    定义**电位移**（electric displacement）

    $$\boldsymbol D=\varepsilon_0\boldsymbol E+\boldsymbol P .$$

    在各向同性线性介质中 $\boldsymbol D=\varepsilon\boldsymbol E=\varepsilon_0\varepsilon_r\boldsymbol E$；$\boldsymbol D$ 的单位为 $\mathrm{C/m^2}$。

!!! abstract "定理 5.1（介质中的高斯定理）"
    对任意闭合曲面 $S$，

    $$\oint_S\boldsymbol D\cdot d\boldsymbol S=q_{\text{自由},\text{内}},$$

    其中 $q_{\text{自由},\text{内}}$ 为 $S$ 所围自由电荷的代数和。微分形式为 $\nabla\cdot\boldsymbol D=\rho_{\text{自由}}$，$\rho_{\text{自由}}$ 为自由电荷体密度。

??? note "证明"
    **要证**：$\oint_S\boldsymbol D\cdot d\boldsymbol S=q_{\text{自由},\text{内}}$。

    **已知**：真空中的高斯定理（定理 2.1）；$\rho'=-\nabla\cdot\boldsymbol P$（定义 5.1）；$\boldsymbol D=\varepsilon_0\boldsymbol E+\boldsymbol P$（定义 5.2）。

    **第一步**（总电荷分解）：面内总电荷分为自由电荷与极化电荷，$q_{\text{内}}=q_{\text{自由},\text{内}}+q'_{\text{内}}$；由散度定理，$q'_{\text{内}}=\int_V\rho'\,dV=-\oint_S\boldsymbol P\cdot d\boldsymbol S$。

    **第二步**（代入并移项）：代入定理 2.1 得 $\oint_S\varepsilon_0\boldsymbol E\cdot d\boldsymbol S=q_{\text{自由},\text{内}}+q'_{\text{内}}$，再代入 $q'_{\text{内}}$ 并移项，$\oint_S(\varepsilon_0\boldsymbol E+\boldsymbol P)\cdot d\boldsymbol S=q_{\text{自由},\text{内}}$，即得结论。

    **结论**：电位移通量只由自由电荷决定。 $\square$

!!! abstract "定义 5.3（电容）"
    若一对导体带电 $\pm Q$ 时两者电势差为 $U$，定义其**电容**（capacitance）

    $$C=\frac{Q}{U}.$$

    单位为法拉 $\mathrm{F}=\mathrm{C/V}$；线性介质中 $Q$ 与 $U$ 成正比，$C$ 只由几何与介质决定。忽略边缘效应的平行板电容器（面积 $S$、间距 $d\ll\sqrt S$、介质 $\varepsilon_r$）有

    $$C=\frac{\varepsilon_0\varepsilon_rS}{d}.$$

    串联时 $\dfrac1C=\sum_i\dfrac1{C_i}$（等电量、电压相加），并联时 $C=\sum_iC_i$（等电压、电量相加）。

## 6. 静电能

静电能也可写成场强的体积分。

!!! abstract "定理 6.1（电容器的储能）"
    充电时电源克服静电力做功，以电势能储存。带电量 $Q$、电压 $U$ 时，储能为

    $$W=\frac{Q^2}{2C}=\frac12CU^2=\frac12QU .$$

??? note "推导"
    **要证**：$W=Q^2/(2C)=CU^2/2=QU/2$。

    **已知**：$U'=Q'/C$（定义 5.3）。

    **第一步**（增量功）：把电荷从 $0$ 加到 $Q$，每小步 $dQ'$ 需做功 $U'\,dQ'$，积分得 $W=\int_0^Q\dfrac{Q'}{C}\,dQ'=\dfrac{Q^2}{2C}$。

    **第二步**（另外两式）：代入 $Q=CU$ 得 $W=Q^2/(2C)=\frac12CU^2=\frac12QU$。

    **结论**：三种表达式等价。 $\square$

!!! abstract "定理 6.2（能量按场分布）"
    对线性各向同性介质中的静电场，总能量可以写成场能密度的体积分：

    $$W=\int_V\frac12\boldsymbol E\cdot\boldsymbol D\,dV=\int_V\frac12\varepsilon_0\varepsilon_rE^2\,dV,\qquad u=\frac12\boldsymbol E\cdot\boldsymbol D=\frac12\varepsilon_0\varepsilon_rE^2,$$

    其中 $V$ 为场存在的区域，$u$ 为能量密度，单位为 $\mathrm{J/m^3}$。

??? note "证明"
    **要证**：$W=\int_V\frac12\boldsymbol E\cdot\boldsymbol D\,dV$，能量密度 $u=\frac12\boldsymbol E\cdot\boldsymbol D$。

    **已知**：$W=\frac12CU^2$（定理 6.1）；平行板电容 $C$（定义 5.3）与板间匀强场 $U=Ed$；$\boldsymbol E=-\nabla\varphi$（定义 3.1）；$\nabla\cdot\boldsymbol D=\rho_{\text{自由}}$（定理 5.1）；组装功 $W=\frac12\int\rho_{\text{自由}}\varphi\,dV$（每对相互作用计两次，故取一半）。

    **第一步**（平行板核对）：忽略边缘效应，板间场强均匀、板外为零，把 $C$ 与 $U=Ed$ 代入定理 6.1，

    $$W=\frac12\frac{\varepsilon_0\varepsilon_rS}{d}(Ed)^2=\frac12\varepsilon_0\varepsilon_rE^2\,Sd=\int_V\frac12\varepsilon_0\varepsilon_rE^2\,dV .$$

    **第二步**（一般情形）：用 $\rho_{\text{自由}}=\nabla\cdot\boldsymbol D$ 与 $\boldsymbol E=-\nabla\varphi$，取包围电荷分布的大闭曲面 $\Sigma$，对组装功分部积分，

    $$W=\frac12\int_V\varphi\nabla\cdot\boldsymbol D\,dV=\frac12\oint_\Sigma\varphi\boldsymbol D\cdot d\boldsymbol S+\frac12\int_V\boldsymbol D\cdot\boldsymbol E\,dV .$$

    **第三步**（远场极限）：局域分布的 $\varphi\sim1/r$，$|\boldsymbol D|\sim1/r^2$，无穷远处面积分消失，故 $W=\int_V\frac12\boldsymbol E\cdot\boldsymbol D\,dV$。

    **结论**：$u=\frac12\boldsymbol E\cdot\boldsymbol D$，总能量为其体积分。 $\square$

由于 $u\propto E^2$，点电荷模型的自能积分在 $r\to0$ 处发散；真实电荷的空间延展使其有限。

## 例题

!!! example "例 1.1（均匀带电球面的场强与电势）"
    半径为 $R$ 的球面上均匀分布总电荷 $Q$。求球内外的场强与电势（取无穷远为零），并说明场强在球面两侧为何不连续而电势连续。

??? note "解答"
    **第一步**（球外）：取半径 $r>R$ 的同心球面作高斯面。球对称使 $\boldsymbol E$ 沿径向、同球面上大小恒定，$\oint_S\boldsymbol E\cdot d\boldsymbol S=4\pi r^2E$；面内电荷为 $Q$，由定理 2.1，$E=\dfrac{Q}{4\pi\varepsilon_0r^2}$，与点电荷相同。

    **第二步**（球内）：取 $r<R$ 的同心球面，面内无电荷，$4\pi r^2E=0$，故 $E=0$。

    **第三步**（电势）：球外 $\varphi(r)=\int_r^{\infty}\dfrac{Q}{4\pi\varepsilon_0r'^2}dr'=\dfrac{Q}{4\pi\varepsilon_0r}$；球内场强为零，$\varphi(r)-\varphi(R)=\int_r^RE\,dr'=0$，故 $\varphi(r)=\dfrac{Q}{4\pi\varepsilon_0R}$（$r\le R$）。

    **第四步**（核对）：面电荷密度 $\sigma=Q/(4\pi R^2)$，$r=R$ 处 $E$ 由 $0$ 跳到 $Q/(4\pi\varepsilon_0R^2)$，跳变量恰为 $\sigma/\varepsilon_0$（由定理 2.1）；电势是场强的积分，有限跳变积分为零，故连续。 $\square$

!!! example "例 1.2（球形电容器）"
    两个同心金属球壳，半径 $R_1<R_2$，内球带电 $+Q$、外球带电 $-Q$。求两球之间的场强、电势差、电容与储能。

??? note "解答"
    **第一步**（场强）：取 $R_1<r<R_2$ 的同心球面作高斯面，面内电荷为 $+Q$，由定理 2.1 得 $E=\dfrac{Q}{4\pi\varepsilon_0r^2}$；$r>R_2$ 处面内总电荷为零，$E=0$。

    **第二步**（电势差）：$U=\int_{R_1}^{R_2}E\,dr=\dfrac{Q}{4\pi\varepsilon_0}\Big(\dfrac{1}{R_1}-\dfrac{1}{R_2}\Big)=\dfrac{Q(R_2-R_1)}{4\pi\varepsilon_0R_1R_2}$。

    **第三步**（电容）：$C=\dfrac{Q}{U}=\dfrac{4\pi\varepsilon_0R_1R_2}{R_2-R_1}$；令 $R_2\to\infty$，得孤立球的电容 $C\to4\pi\varepsilon_0R_1$。

    **第四步**（储能并核对）：$W=\dfrac{Q^2}{2C}=\dfrac{Q^2(R_2-R_1)}{8\pi\varepsilon_0R_1R_2}$。另由定理 6.2，$W=\dfrac12\varepsilon_0\int E^2dV=\dfrac{Q^2}{8\pi\varepsilon_0}\int_{R_1}^{R_2}\dfrac{dr}{r^2}$，与上式一致。 $\square$

## 习题

1. 两同轴金属圆柱面半径分别为 $R_1<R_2$、长度 $l\gg R_2$，内柱单位长度带电 $\lambda$。求两柱间的场强与单位长度的电容。

2. 平行板电容器极板面积 $S$、间距 $d$，原为真空，电容为 $C_0$。现将一块厚度为 $d/2$、相对电容率为 $\varepsilon_r$ 的介质板平行于极板插入。求插入后的电容。

??? note "习题答案"
    **1.** 取半径 $r$、高 $h$ 的同轴圆柱面作高斯面，侧面积 $2\pi rh$、两底面通量为零，得 $E=\dfrac{\lambda}{2\pi\varepsilon_0r}$（$R_1<r<R_2$）。电势差 $U=\dfrac{\lambda}{2\pi\varepsilon_0}\ln\dfrac{R_2}{R_1}$，故单位长度电容 $\dfrac{C}{l}=\dfrac{\lambda}{U}=\dfrac{2\pi\varepsilon_0}{\ln(R_2/R_1)}$。

    **2.** 插入后相当于两个电容器串联：空气层厚 $d/2$，$C_1=\dfrac{2\varepsilon_0S}{d}=2C_0$；介质层厚 $d/2$，$C_2=\dfrac{2\varepsilon_r\varepsilon_0S}{d}=2\varepsilon_rC_0$。故 $\dfrac1C=\dfrac1{C_1}+\dfrac1{C_2}=\dfrac{1+\varepsilon_r}{2\varepsilon_rC_0}$，$C=\dfrac{2\varepsilon_rC_0}{1+\varepsilon_r}$。

## 相关页面

- [导体、电容与静电场能量](conductors-capacitors-energy.md)：后续专题：导体表面电荷、典型电容器与场能。
- [稳恒电流与电路](steady-current-circuits.md)：后续主线：把电势用到稳恒电流、电源与 RC 暂态。
- [稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)：后续主线：场论方法由静电场推广到磁场。
- [数学物理方程与定解问题](../../math/math-physics/pde-modeling.md)：先修数学工具：矢量分析、Poisson 与 Laplace 方程。
- [半导体基础与 PN 结](../../electronics/analog/semiconductor.md)：跨课程：PN 结内建电场由 Poisson 方程与边界条件确定。
