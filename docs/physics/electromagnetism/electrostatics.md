# 静电场：库仑定律、高斯定理与电势

电荷之间的相互作用如何跨越真空传递？本页把“力”拆成“场”，用通量与环流两种积分刻画场，得到高斯定理与电势；再讨论导体、电介质与电容，最后把静电能写成场的体积分。前置是多元积分与向量分析中的通量、环流与立体角。

!!! tip "前置与后续"
    - 前置：[数学物理方程与定解问题](../../math/math-physics/pde-modeling.md)（梯度、散度、Laplace 算子与泊松方程的解法）
    - 后续：[稳恒电流与磁场](magnetostatics.md)、[麦克斯韦方程组与电磁波](maxwell-waves.md)；光作为电磁波见[光的特性](../quantum/light.md)

## 1. 电荷与电场强度

!!! abstract "定义 1.1（库仑定律）"
    真空中两个静止点电荷之间的作用力沿两者连线，大小与电荷量的乘积成正比、与距离的平方成反比：
    
    $$F=\frac{1}{4\pi\varepsilon_0}\frac{|q_1q_2|}{r^2},\qquad \varepsilon_0=8.854\times10^{-12}\ \mathrm{C^2/(N\cdot m^2)} .$$
    
    矢量形式为 $\boldsymbol F_{12}=\dfrac{1}{4\pi\varepsilon_0}\dfrac{q_1q_2}{r_{12}^3}\boldsymbol r_{12}$，其中 $\boldsymbol r_{12}=\boldsymbol r_2-\boldsymbol r_1$ 由电荷 1 指向电荷 2：同号电荷（$q_1q_2>0$）受力沿 $\boldsymbol r_{12}$ 而相斥，异号则反向而相吸。$\varepsilon_0$ 称为真空电容率（permittivity of vacuum），$k=1/(4\pi\varepsilon_0)=8.99\times10^9\ \mathrm{N\cdot m^2/C^2}$ 是库仑常数。
    
    库仑定律是实验规律：在 $10^{-15}\,\mathrm{m}$ 到 $10^{7}\,\mathrm{m}$ 的范围内，平方反比的偏离被限制在 $10^{-16}$ 以下。$r\to0$ 时 $F\to\infty$ 只是点电荷模型的局限，真实电荷有有限的空间延展。

库仑力满足牛顿第三定律，且与电荷量成正比，这两点是“叠加”与“场”概念的基础：多个电荷同时存在时，任意一对之间的作用不受其他电荷影响，总作用力就是各对作用力的矢量和。

!!! abstract "定义 1.2（电场强度）"
    把试探电荷 $q_0$（电量足够小，不显著改变场源分布）放入空间某点，它受到的力为 $\boldsymbol F$，定义该点的**电场强度**（electric field strength）为
    
    $$\boldsymbol E=\frac{\boldsymbol F}{q_0}.$$
    
    $\boldsymbol E$ 只与场源电荷的分布和场点位置有关，与 $q_0$ 的大小、正负无关。点电荷 $Q$ 的场强为 $\boldsymbol E=\dfrac{1}{4\pi\varepsilon_0}\dfrac{Q}{r^3}\boldsymbol r$；场源为多个电荷或连续分布时，**场强叠加原理**成立：
    
    $$\boldsymbol E=\sum_i\boldsymbol E_i,\qquad \boldsymbol E=\frac{1}{4\pi\varepsilon_0}\int\frac{\boldsymbol r}{r^3}\,dq .$$
    
    场与试探电荷无关，是“场”这一概念能成立的关键：相互作用被拆成“电荷产生场”与“场作用于电荷”两个环节，前者只依赖源，后者对任何电荷都一样。

## 2. 电通量与高斯定理

!!! abstract "定义 2.1（电通量）"
    在曲面 $S$ 上取面元 $d\boldsymbol S=\boldsymbol n\,dS$（$\boldsymbol n$ 为单位法向量），称
    
    $$\Phi_e=\int_S\boldsymbol E\cdot d\boldsymbol S$$
    
    为电场穿过 $S$ 的**电通量**（electric flux）。开放曲面的法向可任选一侧；闭合曲面约定 $\boldsymbol n$ 指向外侧，此时 $\Phi_e$ 度量电场线净流出的条数。

通量把场的信息压缩成一个标量，代价是丢掉方向；但对闭合曲面而言，通量仍完整反映面内究竟有多少电荷，这正是高斯定理能够用“一个数”代替“一片积分”的原因。

!!! abstract "定理 2.1（高斯定理）"
    设 $S$ 是任意闭合曲面，$q_{\text{内}}$ 是它包围的电荷代数和，则
    
    $$\oint_S\boldsymbol E\cdot d\boldsymbol S=\frac{q_{\text{内}}}{\varepsilon_0}.$$

??? note "证明"
    **要证**：对任意闭合曲面 $S$，$\oint_S\boldsymbol E\cdot d\boldsymbol S=q_{\text{内}}/\varepsilon_0$。
    
    **已知**：(1) 点电荷的场强 $\boldsymbol E=\dfrac{1}{4\pi\varepsilon_0}\dfrac{q}{r^3}\boldsymbol r$（定义 1.2）；(2) 场强叠加原理（定义 1.2）；(3) 立体角：以某点为顶点的闭合曲面对该点张成的立体角，点在内部时为 $4\pi$，在外部时为 $0$。
    
    **第一步**（点电荷在面内）：取面元 $d\boldsymbol S$，$\boldsymbol r$ 由电荷指向面元，$\theta$ 为 $\boldsymbol r$ 与 $\boldsymbol n$ 的夹角，则
    
    $$\boldsymbol E\cdot d\boldsymbol S=\frac{q}{4\pi\varepsilon_0}\frac{\cos\theta\,dS}{r^2}=\frac{q}{4\pi\varepsilon_0}d\Omega,$$
    
    其中 $d\Omega=\cos\theta\,dS/r^2$ 是该面元对电荷张的立体角。整个闭合面对内部一点张的立体角为 $4\pi$，故 $\oint_S\boldsymbol E\cdot d\boldsymbol S=\dfrac{q}{4\pi\varepsilon_0}\cdot4\pi=\dfrac{q}{\varepsilon_0}$。
    
    **第二步**（点电荷在面外）：从电荷出发的每条射线与 $S$ 的交点为偶数个，一进一出（相切等退化情形可由极限得到）；进出两处 $r$ 相同而外法向相反，$d\Omega$ 反号，通量成对抵消，故 $\oint_S\boldsymbol E\cdot d\boldsymbol S=0$，而这时 $q_{\text{内}}=0$，结论仍成立。
    
    **第三步**（推广到任意电荷分布）：由叠加原理，$\oint_S\big(\sum_i\boldsymbol E_i\big)\cdot d\boldsymbol S=\sum_i\oint_S\boldsymbol E_i\cdot d\boldsymbol S$；每个电荷按在面内、面外分别贡献 $q_i/\varepsilon_0$ 与 $0$，求和即得 $q_{\text{内}}/\varepsilon_0$。
    
    **结论**：$\oint_S\boldsymbol E\cdot d\boldsymbol S=q_{\text{内}}/\varepsilon_0$。$\square$

高斯定理的价值在实用：只要对称性保证场强在所选曲面上大小恒定、方向与法向夹角固定，就能用“通量 = 面内电荷”直接解出场强。均匀带电球壳外部如同点电荷、内部为零，无限长带电直线 $E=\lambda/(2\pi\varepsilon_0r)$，无限大均匀带电平面 $E=\sigma/(2\varepsilon_0)$，分别是取同心球面、同轴圆柱面、扁盒形高斯面的结果。它的微分形式 $\nabla\cdot\boldsymbol E=\rho/\varepsilon_0$ 是麦克斯韦方程组的第一式。

## 3. 环路定理与电势

!!! abstract "定理 3.1（静电场环路定理）"
    静电场对任意闭合路径的环流为零：
    
    $$\oint_L\boldsymbol E\cdot d\boldsymbol l=0 .$$
    
    换言之，静电场是无旋场，$\nabla\times\boldsymbol E=\boldsymbol 0$。

??? note "证明"
    **要证**：任意闭合路径 $L$ 上 $\oint_L\boldsymbol E\cdot d\boldsymbol l=0$。
    
    **已知**：(1) 点电荷的场强（定义 1.2）；(2) 场强叠加原理（定义 1.2）。
    
    **第一步**（单个点电荷，任意路径）：沿路径 $A\to B$ 取位移元 $d\boldsymbol l$，由 $\boldsymbol r= r\hat{\boldsymbol r}$ 得 $\boldsymbol r\cdot d\boldsymbol l=r\,dr$，于是
    
    $$\boldsymbol E\cdot d\boldsymbol l=\frac{q}{4\pi\varepsilon_0}\frac{\boldsymbol r\cdot d\boldsymbol l}{r^3}=\frac{q}{4\pi\varepsilon_0}\frac{dr}{r^2},$$
    
    积分得 $\int_A^B\boldsymbol E\cdot d\boldsymbol l=\dfrac{q}{4\pi\varepsilon_0}\Big(\dfrac{1}{r_A}-\dfrac{1}{r_B}\Big)$，只与两端点到电荷的距离有关，与路径无关。
    
    **第二步**（闭路为零）：取 $A=B$，两端点重合，积分值为零，故对单个点电荷结论成立。
    
    **第三步**（叠加）：任意电荷分布的场是各点电荷场之和，闭路积分逐项为零，总和为零。
    
    **结论**：$\oint_L\boldsymbol E\cdot d\boldsymbol l=0$，静电场无旋。$\square$

环路定理说明静电场力做功与路径无关，于是“把单位正电荷从一点搬到另一点需要做多少功”只取决于两个位置，这就可以定义电势——用一个标量函数代替三个分量的矢量场。

!!! abstract "定义 3.1（电势与电势能）"
    由定理 3.1，$\int_A^B\boldsymbol E\cdot d\boldsymbol l$ 只依赖端点。选定参考点 $P_0$（通常取无穷远）后定义**电势**（electric potential）
    
    $$\varphi(A)=\int_A^{P_0}\boldsymbol E\cdot d\boldsymbol l,\qquad \varphi(A)-\varphi(B)=\int_A^B\boldsymbol E\cdot d\boldsymbol l .$$
    
    单位为伏特 $\mathrm{V}=\mathrm{J/C}$。点电荷的电势为 $\varphi=\dfrac{q}{4\pi\varepsilon_0r}$，且电势满足叠加原理 $\varphi=\sum_i\varphi_i$。电荷 $q$ 在电势 $\varphi$ 处的**电势能**为 $W=q\varphi$；场强与电势的关系是 $\boldsymbol E=-\nabla\varphi$，等势面与电场线处处正交。

!!! abstract "定理 3.2（泊松方程）"
    电势满足泊松方程 $\nabla^2\varphi=-\rho/\varepsilon_0$；无电荷区域退化为拉普拉斯方程 $\nabla^2\varphi=0$。

??? note "证明"
    **要证**：$\nabla^2\varphi=-\rho/\varepsilon_0$。
    
    **已知**：(1) 高斯定理的微分形式 $\nabla\cdot\boldsymbol E=\rho/\varepsilon_0$（定理 2.1）；(2) $\boldsymbol E=-\nabla\varphi$（定义 3.1）。
    
    **第一步**：把 (2) 代入 (1)，得 $\nabla\cdot(-\nabla\varphi)=\rho/\varepsilon_0$。
    
    **第二步**：由散度与梯度的复合 $\nabla\cdot\nabla\varphi=\nabla^2\varphi$（Laplace 算子的定义），左端等于 $-\nabla^2\varphi$，故 $\nabla^2\varphi=-\rho/\varepsilon_0$。
    
    **第三步**：在 $\rho=0$ 的区域右端为零，即得拉普拉斯方程。
    
    **结论**：泊松方程成立，拉普拉斯方程是它的齐次情形。$\square$

## 4. 导体与静电平衡

!!! abstract "定义 4.1（静电平衡）"
    导体内部有大量可自由移动的传导电子。在外电场或带电状态下，自由电荷重新分布，直到内部不再有宏观电流、电荷分布不再变化，这一状态称为**静电平衡**（electrostatic equilibrium）。金属的弛豫时间约 $10^{-14}\,\mathrm{s}$，故日常情形下总能认为导体已处于平衡态。

!!! abstract "定理 4.1（静电平衡时导体的性质）"
    处于静电平衡的导体满足：(1) 内部场强处处为零；(2) 表面附近的场强垂直于表面；(3) 导体是等势体，表面是等势面；(4) 净电荷只分布在表面。

??? note "证明"
    **要证**：上述四条性质。
    
    **已知**：(1) 静电平衡的定义（定义 4.1）；(2) 自由电荷受力 $\boldsymbol F=q\boldsymbol E$（定义 1.2）；(3) 电势差与场强的积分关系（定义 3.1）；(4) 高斯定理（定理 2.1）。
    
    **第一步**（证 (1)）：设内部某点 $\boldsymbol E\ne\boldsymbol 0$，则该处自由电荷受力不为零而移动，电荷分布仍在改变，与“分布不再变化”矛盾，故内部 $\boldsymbol E=\boldsymbol 0$。
    
    **第二步**（证 (2)）：若表面附近场强有切向分量 $E_t\ne0$，表面电荷受切向力沿表面滑动，同样与平衡矛盾，故场强只能沿法向。
    
    **第三步**（证 (3)）：内部 $\boldsymbol E=\boldsymbol 0$，任意两点 $A,B$ 之间沿导体内部路径的积分 $\varphi(A)-\varphi(B)=\int_A^B\boldsymbol E\cdot d\boldsymbol l=0$，故各点电势相同。
    
    **第四步**（证 (4)）：在导体内部任取闭合曲面 $S$，由 (1) 与高斯定理，$q_{\text{内}}=\varepsilon_0\oint_S\boldsymbol E\cdot d\boldsymbol S=0$；内部任意区域的净电荷都为零，电荷只能停留在表面。
    
    **结论**：四条性质成立。$\square$

!!! abstract "定理 4.2（导体表面附近的场强）"
    静电平衡时导体表面附近的场强大小为 $E=\sigma/\varepsilon_0$，方向沿外法向，$\sigma$ 是当地面电荷密度。

??? note "证明"
    **要证**：$E_n=\sigma/\varepsilon_0$。
    
    **已知**：(1) 内部 $\boldsymbol E=\boldsymbol 0$、表面场强沿法向（定理 4.1）；(2) 高斯定理（定理 2.1）。
    
    **第一步**：作跨越表面的扁圆柱形高斯面，两底面平行于表面并分居内外两侧，侧面积趋于零。
    
    **第二步**：内侧底面上 $\boldsymbol E=\boldsymbol 0$，通量为零；侧面法向与 $\boldsymbol E$ 垂直，通量也为零；总通量只剩外侧底面的 $E\Delta S$。
    
    **第三步**：面内电荷为 $\sigma\Delta S$，由高斯定理 $E\Delta S=\sigma\Delta S/\varepsilon_0$，得 $E=\sigma/\varepsilon_0$。
    
    **结论**：$E=\sigma/\varepsilon_0$，方向沿外法向。$\square$

由定理 4.2，$\sigma$ 越大处场强越强；而电荷在曲率大处更密集，故尖端附近场强足以电离空气，形成尖端放电，避雷针即利用这一点。另一面，空腔导体内若无电荷，则腔内场强为零：外部电荷的场被导体表面的感应电荷完全抵消，这就是静电屏蔽；把空腔导体接地，腔内电荷的场也被屏蔽在腔外。法拉第笼与同轴电缆的金属屏蔽层都依赖这一性质。

## 5. 电介质与电容

!!! abstract "定义 5.1（电极化强度）"
    电介质在外场中极化，分子的电偶极矩沿场方向取向。定义单位体积内分子电偶极矩的矢量和为**电极化强度**（polarization）
    
    $$\boldsymbol P=\frac{1}{\Delta V}\sum_i\boldsymbol p_i .$$
    
    极化使介质出现**极化电荷**（束缚电荷），体密度与面密度分别为
    
    $$\rho'=-\nabla\cdot\boldsymbol P,\qquad \sigma'=\boldsymbol P\cdot\boldsymbol n ,$$
    
    其中 $\boldsymbol n$ 为介质表面的外法向。各向同性线性介质中 $\boldsymbol P=\chi_e\varepsilon_0\boldsymbol E$，$\chi_e$ 为电极化率，$\varepsilon_r=1+\chi_e$ 为相对电容率，$\varepsilon=\varepsilon_0\varepsilon_r$ 为电容率。

!!! abstract "定理 5.1（介质中的高斯定理）"
    定义**电位移矢量** $\boldsymbol D=\varepsilon_0\boldsymbol E+\boldsymbol P$，则对任意闭合曲面
    
    $$\oint_S\boldsymbol D\cdot d\boldsymbol S=q_{0,内},$$
    
    即电位移通量只由面内自由电荷决定，与极化电荷无关。线性介质中 $\boldsymbol D=\varepsilon\boldsymbol E$。

??? note "证明"
    **要证**：$\oint_S\boldsymbol D\cdot d\boldsymbol S=q_{0,内}$。
    
    **已知**：(1) 真空中的高斯定理 $\oint_S\varepsilon_0\boldsymbol E\cdot d\boldsymbol S=q_{\text{内}}$（定理 2.1）；(2) 极化电荷体密度 $\rho'=-\nabla\cdot\boldsymbol P$（定义 5.1）；(3) $\boldsymbol D=\varepsilon_0\boldsymbol E+\boldsymbol P$（定理 5.1 中 $\boldsymbol D$ 的定义）。
    
    **第一步**：面内总电荷分为自由电荷与极化电荷，$q_{\text{内}}=q_{0,内}+q'_{\text{内}}$；由散度定理，$q'_{\text{内}}=\int_V\rho'\,dV=-\oint_S\boldsymbol P\cdot d\boldsymbol S$。
    
    **第二步**：把它代入 (1)，得 $\oint_S\varepsilon_0\boldsymbol E\cdot d\boldsymbol S=q_{0,内}-\oint_S\boldsymbol P\cdot d\boldsymbol S$。
    
    **第三步**：移项合并 $\oint_S(\varepsilon_0\boldsymbol E+\boldsymbol P)\cdot d\boldsymbol S=q_{0,内}$，即 $\oint_S\boldsymbol D\cdot d\boldsymbol S=q_{0,内}$。
    
    **结论**：电位移通量只由自由电荷决定，介质的存在只通过 $\varepsilon_r$ 影响场强的大小。$\square$

!!! abstract "定义 5.2（电容）"
    若一对导体带电 $\pm Q$ 时两者电势差为 $U$，定义其**电容**（capacitance）
    
    $$C=\frac{Q}{U},$$
    
    单位为法拉 $\mathrm{F}=\mathrm{C/V}$，常用 $\mathrm{pF}=10^{-12}\,\mathrm{F}$ 与 $\mathrm{\mu F}=10^{-6}\,\mathrm{F}$。线性介质中 $Q$ 与 $U$ 成正比，$C$ 只由导体形状与介质决定。平行板电容器（板面积 $S$、间距 $d$、充满相对电容率 $\varepsilon_r$ 的介质）满足 $E=\sigma/(\varepsilon_0\varepsilon_r)$、$U=Ed=\sigma d/(\varepsilon_0\varepsilon_r)$，故
    
    $$C=\frac{\varepsilon_0\varepsilon_rS}{d}.$$
    
    串联时 $\dfrac1C=\sum_i\dfrac1{C_i}$（各板电量相同、电压相加），并联时 $C=\sum_iC_i$（电压相同、电量相加）。

## 6. 静电能

!!! abstract "定义 6.1（电容器的储能）"
    给电容器充电时电源克服静电力做功，这部分功以电势能的形式储存。带电量 $Q$、电压 $U$ 时，储能为
    
    $$W=\frac{Q^2}{2C}=\frac12CU^2=\frac12QU .$$
    
    充电过程中电压从 $0$ 升到 $U$：把电荷从 $0$ 加到 $Q$ 时，每一小步 $dQ'$ 需做功 $U'\,dQ'$，其中 $U'=Q'/C$，故 $W=\int_0^Q\dfrac{Q'}{C}\,dQ'=\dfrac{Q^2}{2C}$。

储存的能量究竟在哪里？若只记“电容里有 $\frac12CU^2$”，便无法说明电磁波为什么能携带能量；把能量写成场的积分则一切自洽，这正是定理 6.1 的意义。

!!! abstract "定理 6.1（能量按场分布）"
    静电能可以写成电场能量密度的体积分：
    
    $$W=\int_V\frac12\boldsymbol E\cdot\boldsymbol D\,dV=\int_V\frac12\varepsilon_0\varepsilon_rE^2\,dV,\qquad u=\frac12\varepsilon_0\varepsilon_rE^2 .$$

??? note "证明"
    **要证**：$W=\frac12CU^2$ 等于电场能量在空间的积分。
    
    **已知**：(1) $W=\frac12CU^2$（定义 6.1）；(2) 平行板间场强均匀、板外为零，且 $E=U/d$；(3) $C=\varepsilon_0\varepsilon_rS/d$（定义 5.2）。
    
    **第一步**：把 (3) 代入 (1)，得 $W=\dfrac12\cdot\dfrac{\varepsilon_0\varepsilon_rS}{d}U^2$。
    
    **第二步**：用 $U=Ed$ 换掉 $U$，得 $W=\dfrac12\varepsilon_0\varepsilon_rE^2\cdot Sd=\dfrac12\varepsilon_0\varepsilon_rE^2V$，其中 $V=Sd$ 是板间体积。
    
    **第三步**：场只存在于板间，故 $W=\int_V\frac12\varepsilon_0\varepsilon_rE^2\,dV$，即能量以密度 $u=\frac12\varepsilon_0\varepsilon_rE^2$ 分布于场中。
    
    **第四步**（一般情形）：对任意静电场，把 $u$ 在全空间积分并分部积分，得 $\frac12\int\rho\varphi\,dV$，它正是把电荷从无穷远逐个搬到原位所做的总功；把 $\frac12\int\rho\varphi\,dV$ 用 $\boldsymbol E=-\nabla\varphi$ 与高斯定理改写，即回到 $\frac12\int\varepsilon_0E^2\,dV$，故上式对一般静电场成立。
    
    **结论**：$u=\frac12\boldsymbol E\cdot\boldsymbol D$，总能量为其体积分。$\square$

## 例题

!!! example "例 1.1（均匀带电球面的场强与电势）"
    半径为 $R$ 的球面上均匀分布总电荷 $Q$。求球内外各点的场强与电势（取无穷远处为零），并说明场强在球面两侧为何不连续而电势连续。

??? note "解答"
    **第一步**（球外）：取半径 $r>R$ 的同心球面作高斯面。由球对称性，$\boldsymbol E$ 沿径向、大小在同球面上恒定，$\oint_S\boldsymbol E\cdot d\boldsymbol S=4\pi r^2E$；面内电荷为 $Q$，故 $4\pi r^2E=Q/\varepsilon_0$，即 $E=\dfrac{Q}{4\pi\varepsilon_0r^2}$，与点电荷相同。
    
    **第二步**（球内）：取 $r<R$ 的同心球面，面内无电荷，$4\pi r^2E=0$，故 $E=0$。
    
    **第三步**（电势）：球外 $\varphi(r)=\int_r^{\infty}\dfrac{Q}{4\pi\varepsilon_0r'^2}dr'=\dfrac{Q}{4\pi\varepsilon_0r}$；球内场强为零，各点电势与球面相等，$\varphi(r)=\dfrac{Q}{4\pi\varepsilon_0R}$（$r\le R$）。
    
    **第四步**（讨论）：$r=R$ 处 $E$ 由 $0$ 跳到 $\dfrac{Q}{4\pi\varepsilon_0R^2}$，跳变量 $\Delta E=\sigma/\varepsilon_0$ 与定理 4.2 的推导一致（$\sigma=Q/(4\pi R^2)$）；电势是场强的积分，有限跳变积分为零，故 $\varphi$ 连续。$\square$

!!! example "例 1.2（球形电容器）"
    两个同心金属球壳，半径 $R_1<R_2$，内球带电 $+Q$、外球带电 $-Q$。求两球之间的场强、电势差、电容与储能。

??? note "解答"
    **第一步**（场强）：取 $R_1<r<R_2$ 的同心球面作高斯面，面内电荷为 $+Q$，得 $E=\dfrac{Q}{4\pi\varepsilon_0r^2}$；在 $r>R_2$ 处面内总电荷为零，$E=0$。
    
    **第二步**（电势差）：$U=\int_{R_1}^{R_2}E\,dr=\dfrac{Q}{4\pi\varepsilon_0}\Big(\dfrac{1}{R_1}-\dfrac{1}{R_2}\Big)=\dfrac{Q(R_2-R_1)}{4\pi\varepsilon_0R_1R_2}$。
    
    **第三步**（电容）：$C=\dfrac{Q}{U}=\dfrac{4\pi\varepsilon_0R_1R_2}{R_2-R_1}$；令 $R_2\to\infty$ 得 $C\to4\pi\varepsilon_0R_1$，即孤立球的电容。
    
    **第四步**（储能）：$W=\dfrac{Q^2}{2C}=\dfrac{Q^2(R_2-R_1)}{8\pi\varepsilon_0R_1R_2}$。另由定理 6.1，$W=\dfrac12\varepsilon_0\int E^2dV=\dfrac{Q^2}{8\pi\varepsilon_0}\int_{R_1}^{R_2}\dfrac{dr}{r^2}=\dfrac{Q^2}{8\pi\varepsilon_0}\Big(\dfrac{1}{R_1}-\dfrac{1}{R_2}\Big)$，两种算法一致。$\square$

## 习题

1. 两同轴金属圆柱面半径分别为 $R_1<R_2$、长度 $l\gg R_2$，内柱单位长度带电 $\lambda$。求两柱间的场强与单位长度的电容。

2. 半径为 $R$ 的球体内均匀分布电荷，体密度为 $\rho$。求球内各点的场强与电势（取无穷远电势为零）。

3. 平行板电容器极板面积 $S$、间距 $d$，原为真空，电容为 $C_0$。现将一块厚度为 $d/2$、相对电容率为 $\varepsilon_r$ 的介质板平行于极板插入。求插入后的电容。

??? note "习题答案"
    **1.** 取半径 $r$、高 $h$ 的同轴圆柱面作高斯面，侧面积 $2\pi rh$、两底面通量为零，得 $E=\dfrac{\lambda}{2\pi\varepsilon_0r}$（$R_1<r<R_2$）。电势差 $U=\dfrac{\lambda}{2\pi\varepsilon_0}\ln\dfrac{R_2}{R_1}$，故单位长度电容 $\dfrac{C}{l}=\dfrac{\lambda}{U}=\dfrac{2\pi\varepsilon_0}{\ln(R_2/R_1)}$。
    
    **2.** 球内半径 $r$ 的高斯面内电荷为 $\frac43\pi r^3\rho$，得 $E=\dfrac{\rho r}{3\varepsilon_0}$。球面处电势 $\varphi(R)=\dfrac{\rho R^2}{3\varepsilon_0}$；球内 $\varphi(r)=\varphi(R)+\int_r^RE\,dr'=\dfrac{\rho}{6\varepsilon_0}(3R^2-r^2)$。$E$ 在 $r=R$ 处连续，因为体电荷没有面电荷层。
    
    **3.** 插入后相当于两个电容器串联：空气层厚 $d/2$，$C_1=\dfrac{2\varepsilon_0S}{d}=2C_0$；介质层厚 $d/2$，$C_2=\dfrac{2\varepsilon_r\varepsilon_0S}{d}=2\varepsilon_rC_0$。故 $\dfrac1C=\dfrac1{C_1}+\dfrac1{C_2}=\dfrac{1+\varepsilon_r}{2\varepsilon_rC_0}$，$C=\dfrac{2\varepsilon_rC_0}{1+\varepsilon_r}$。

## 相关页面

- [稳恒电流与磁场](magnetostatics.md)：电流、毕奥-萨伐尔定律与安培环路定理。

- [麦克斯韦方程组与电磁波](maxwell-waves.md)：位移电流如何修补安培环路定理，以及电磁波的传播。

- [数学物理方程与定解问题](../../math/math-physics/pde-modeling.md)：泊松方程与拉普拉斯方程的分离变量解法。

- [光的特性](../quantum/light.md)：光作为电磁波的干涉、衍射与偏振。

- [半导体与 PN 结](../../electronics/analog/semiconductor.md)：PN 结中的内建电场与耗尽层。

