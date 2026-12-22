# 多极展开、电介质与宏观电磁场

库仑定律把每个电荷都当作理想点源，但真实的带电体有形状，介质中的场还要叠加亿万个束缚电荷。本页用同一种思路处理这两件事：把细节收进少数几个宏观量。先在不关心内部结构的前提下，把远区电势按 $1/r$ 的幂次展开，用单极矩、偶极矩与四极矩概括电荷分布；再用极化强度与磁化强度概括介质，把束缚电荷与束缚电流从方程中消去，得到只含自由源的宏观麦克斯韦方程组。

!!! tip "前置与后续"
    - 前置：[静电场：库仑定律、高斯定理与电势](electrostatics.md)、[导体、电容与静电场能量](conductors-capacitors-energy.md)（极化与退极化场）、[稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)
    - 后续：[麦克斯韦方程组与电磁波](maxwell-waves.md)用这里的 $\varepsilon,\mu$ 讨论介质中的波速与折射；[电磁辐射：推迟势、多极辐射与辐射反作用](radiation.md)把多极展开用于时变源，[光的特性](../quantum/light.md)讨论偏振与干涉

## 1. 远区多极展开：单极、偶极、四极

离带电体越远，越分辨不出内部细节：电势的每一阶多极项都以 $1/r$ 的更高次幂衰减，远处的场被少数几个矩支配。测远场因此像给电荷分布拍一张低分辨率照片——只看前几阶矩就够了。

!!! abstract "定义 1.1（多极矩）"
    设电荷分布在有限区域 $V$ 内、原点取在 $V$ 内，源点位置记为 $\boldsymbol r'$，则

    $$q=\int_V\rho\,dV',\qquad \boldsymbol p=\int_V\rho\,\boldsymbol r'\,dV',\qquad Q_{ij}=\int_V\rho\,\big(3r'_ir'_j-r'^2\delta_{ij}\big)\,dV'$$

    依次称为**单极矩**、**偶极矩**与**四极矩**。$Q_{ij}$ 对称且迹为零，只有 5 个独立分量；$\ell$ 阶矩有 $2\ell+1$ 个独立分量（$\ell=0,1,2$ 给出 $1,3,5$），与球谐函数 $Y_{\ell m}$ 的个数一致。

!!! abstract "定理 1.1（远区多极展开）"
    对 $r$ 远大于电荷分布的线度，远区电势为

    $$\Phi(\boldsymbol r)=\frac{1}{4\pi\varepsilon_0}\left[\frac{q}{r}+\frac{\boldsymbol p\cdot\hat{\boldsymbol r}}{r^2}+\frac{Q_{ij}\hat r_i\hat r_j}{2r^3}+O(r^{-4})\right],\qquad \hat{\boldsymbol r}=\frac{\boldsymbol r}{r},$$

    三项依次为单极（库仑）势、偶极势与四极势，重复指标求和。

??? note "证明"
    **要证**：三项的系数分别是 $q$、$\boldsymbol p$、$Q_{ij}$，余项为 $O(r^{-4})$。

    **已知**：(1) 叠加原理 $\Phi=\dfrac{1}{4\pi\varepsilon_0}\int_V\dfrac{\rho(\boldsymbol r')}{|\boldsymbol r-\boldsymbol r'|}dV'$；(2) 生成函数 $\dfrac{1}{|\boldsymbol r-\boldsymbol r'|}=\dfrac1r\sum_{\ell\ge0}\Big(\dfrac{r'}{r}\Big)^{\ell}P_\ell(\cos\gamma)$，$\gamma$ 为 $\boldsymbol r$ 与 $\boldsymbol r'$ 的夹角；(3) $P_0=1$、$P_1(x)=x$、$P_2(x)=(3x^2-1)/2$；(4) 定义 1.1 的三个积分。

    **第一步**（展开核）：把 (3) 代入 (2)、保留到二阶，

    $$\frac{1}{|\boldsymbol r-\boldsymbol r'|}=\frac1r+\frac{\hat{\boldsymbol r}\cdot\boldsymbol r'}{r^2}+\frac{3(\hat{\boldsymbol r}\cdot\boldsymbol r')^2-r'^2}{2r^3}+O(r^{-4});$$

    $r'<r$ 使级数在电荷分布外一致收敛，逐项积分合法。

    **第二步**（零阶与一阶）：零阶项积出 $\int_V\rho\,dV'=q$，给 $q/r$；一阶项为 $\dfrac{\hat r_i}{r^2}\int_V\rho\,r'_i\,dV'=\dfrac{\boldsymbol p\cdot\hat{\boldsymbol r}}{r^2}$。

    **第三步**（二阶）：把 $3(\hat{\boldsymbol r}\cdot\boldsymbol r')^2-r'^2$ 改写成 $(3r'_ir'_j-r'^2\delta_{ij})\hat r_i\hat r_j$，积分后二阶项为

    $$\frac{\hat r_i\hat r_j}{2r^3}\int_V\rho\,\big(3r'_ir'_j-r'^2\delta_{ij}\big)dV'=\frac{Q_{ij}\hat r_i\hat r_j}{2r^3},$$

    其余各阶合并为 $O(r^{-4})$。

    **结论**：远区电势按 $1/r$ 分层，第 $m$ 层的系数是第 $m-1$ 阶多极矩。$\square$

!!! abstract "定理 1.2（多极矩与原点选取）"
    把原点平移 $\boldsymbol a$（源点坐标成为 $\boldsymbol r'+\boldsymbol a$），三个矩按

    $$q'=q,\qquad \boldsymbol p'=\boldsymbol p+q\boldsymbol a,\qquad Q'_{ij}=Q_{ij}+3(a_ip_j+a_jp_i)-2\delta_{ij}(\boldsymbol a\cdot\boldsymbol p)+\big(3a_ia_j-a^2\delta_{ij}\big)q$$

    变换。故 $\boldsymbol p$ 与原点无关当且仅当 $q=0$；$Q_{ij}$ 与原点无关当且仅当 $q=0$ 且 $\boldsymbol p=0$。

??? note "证明"
    **要证**：三条变换式与两个"当且仅当"。

    **已知**：(1) 定义 1.1 的三个积分；(2) 平移后源点为 $\boldsymbol s=\boldsymbol r'+\boldsymbol a$，且 $|\boldsymbol s|^2=r'^2+2\boldsymbol a\cdot\boldsymbol r'+a^2$。

    **第一步**（单极与偶极）：$q'=q$ 与原点无关；$\boldsymbol p'=\int\rho(\boldsymbol r'+\boldsymbol a)dV'=\boldsymbol p+q\boldsymbol a$，它对一切 $\boldsymbol a$ 等于 $\boldsymbol p$ 当且仅当 $q=0$。

    **第二步**（四极）：逐项积分 $3s_is_j-|\boldsymbol s|^2\delta_{ij}$——线性项给 $3(a_ip_j+a_jp_i)$，$\boldsymbol a\cdot\boldsymbol r'$ 项给 $-2\delta_{ij}(\boldsymbol a\cdot\boldsymbol p)$，常数项给 $(3a_ia_j-a^2\delta_{ij})q$，与 $Q_{ij}$ 相加即得。

    **第三步**（当且仅当）：若 $q=\boldsymbol p=0$，右端只剩 $Q_{ij}$，与 $\boldsymbol a$ 无关。反之设 $Q'=Q$ 对一切 $\boldsymbol a$ 成立，取 $\boldsymbol a=\epsilon\hat{\boldsymbol z}$：比较 $\epsilon$ 的一次项得 $p_x=p_z=0$，换成其他方向得 $\boldsymbol p=0$，再比较 $\epsilon^2$ 项得 $q=0$。

    **结论**：$\ell$ 阶矩只有在所有低阶矩全为零时才有绝对意义，这是"净电荷为零的系统才谈得上电中心"的定量版本。$\square$

## 2. 偶极子在外场中的能量与力矩

均匀外场对偶极子两端施加大小相等、方向相反的力：净力为零，但两力不共线，于是留下一个力矩，把 $\boldsymbol p$ 转向 $\boldsymbol E$。介质取向极化的微观机制就是它——外场不把分子拖走，只让它们转向；场一旦不均匀，两端受力不等，偶极子还会被拽向强场区。

!!! abstract "定理 2.1（偶极子在外场中的能量、力矩与力）"
    设外场 $\boldsymbol E_{\rm ext}$ 在偶极子线度内变化缓慢，则其势能、所受力矩与合力为

    $$U=-\boldsymbol p\cdot\boldsymbol E_{\rm ext},\qquad \boldsymbol\tau=\boldsymbol p\times\boldsymbol E_{\rm ext},\qquad \boldsymbol F=\nabla(\boldsymbol p\cdot\boldsymbol E_{\rm ext});$$

    均匀场中 $\boldsymbol F=0$；$\boldsymbol p\parallel\boldsymbol E$ 是稳定取向，反平行虽仍平衡但不稳定，翻转需越过能垒 $2pE$。

??? note "证明"
    **要证**：上述三式，以及"均匀场中净力为零"。

    **已知**：(1) 偶极子由相距 $\boldsymbol d$ 的 $\pm q$ 组成，$\boldsymbol p=q\boldsymbol d$；(2) 点电荷势能 $U=q\Phi$ 与 $\boldsymbol E=-\nabla\Phi$；(3) 场在 $\boldsymbol d$ 尺度上可作一阶泰勒展开；(4) 恒等式 $\nabla(\boldsymbol p\cdot\boldsymbol E)=(\boldsymbol p\cdot\nabla)\boldsymbol E+\boldsymbol p\times(\nabla\times\boldsymbol E)$，静电场中第二项为零。

    **第一步**（势能）：$U=q\Phi(\boldsymbol r+\boldsymbol d)-q\Phi(\boldsymbol r)\approx q\,\boldsymbol d\cdot\nabla\Phi=-q\boldsymbol d\cdot\boldsymbol E=-\boldsymbol p\cdot\boldsymbol E_{\rm ext}$。

    **第二步**（力矩）：以偶极子中心为原点，两端的位置 $\boldsymbol r_\pm=\pm\boldsymbol d/2$、受力 $\pm q\boldsymbol E$，故 $\boldsymbol\tau=\frac{\boldsymbol d}{2}\times q\boldsymbol E+\big(-\frac{\boldsymbol d}{2}\big)\times(-q\boldsymbol E)=q\boldsymbol d\times\boldsymbol E=\boldsymbol p\times\boldsymbol E_{\rm ext}$。

    **第三步**（合力）：非均匀场中 $\boldsymbol F=q\big[\boldsymbol E(\boldsymbol r+\boldsymbol d)-\boldsymbol E(\boldsymbol r)\big]\approx q(\boldsymbol d\cdot\nabla)\boldsymbol E=(\boldsymbol p\cdot\nabla)\boldsymbol E$，由 (4) 即 $\nabla(\boldsymbol p\cdot\boldsymbol E_{\rm ext})$；$\boldsymbol E$ 均匀时此式为零，与两端受力相消一致。

    **第四步**（与势能一致）：取 $\boldsymbol E$ 沿 $z$ 轴、$\boldsymbol p$ 与场成 $\theta$，$U=-pE\cos\theta$，则 $-\partial U/\partial\theta=-pE\sin\theta$，其大小恰为 $pE\sin\theta=|\boldsymbol p\times\boldsymbol E|$，负号说明力矩把 $\theta$ 拉向零。

    **结论**：取向能 $-\boldsymbol p\cdot\boldsymbol E$ 取极小对应 $\boldsymbol p\parallel\boldsymbol E$，力矩与净力都可由这个能量读出。$\square$

符号上有个常被忽略的差别：$-\boldsymbol p\cdot\boldsymbol E$ 只是"偶极子在给定外场中的取向能"，若把中性分子拆成相距 $\boldsymbol d$ 的 $\pm q$ 所需做的功也算进来，整个体系的能量变化是 $+\boldsymbol p\cdot\boldsymbol E$。两者差一个符号，混淆会让力的方向整体反转。

## 3. 电介质：极化强度、束缚电荷与电位移

介质的电荷被束缚在分子上，不能自由迁移，却能在分子尺度内挪动：无极分子被场拉开正负电中心，有极分子被力矩转向。每个小体积元因此有了非零偶极矩，并在介质内部与表面留下净电荷。麻烦在于自洽性——总场决定束缚电荷，束缚电荷又决定总场。出路是把束缚电荷打包进一个新场量，让方程只认自由电荷。

!!! abstract "定义 3.1（极化强度）"
    单位体积的电偶极矩称为**极化强度**

    $$\boldsymbol P=\frac{1}{\Delta V}\sum_i\boldsymbol p_i,\qquad [\boldsymbol P]=\mathrm{C/m^2},$$

    $\Delta V$ 取宏观小、微观大的体积元。线性各向同性介质中 $\boldsymbol P=\varepsilon_0\chi_e\boldsymbol E$，$\chi_e$ 为**电极化率**；铁电体有自发极化与滞后，$\boldsymbol P$ 不是 $\boldsymbol E$ 的单值函数。

!!! abstract "定理 3.1（束缚电荷）"
    极化产生的束缚电荷，体密度与面密度分别为

    $$\rho_b=-\nabla\cdot\boldsymbol P,\qquad \sigma_b=\boldsymbol P\cdot\hat{\boldsymbol n},$$

    $\hat{\boldsymbol n}$ 为表面外法向；任意有限介质的总束缚电荷为零，即 $\int_V\rho_b\,dV+\oint_{\partial V}\sigma_b\,dS=0$。

??? note "证明"
    **要证**：上述两式，以及总束缚电荷为零。

    **已知**：(1) 定义 3.1 的 $\boldsymbol P$；(2) 每个分子偶极子由相距 $\boldsymbol d$ 的 $\pm q$ 组成，单位体积 $n$ 个；(3) 散度定理。

    **第一步**（面电荷）：只有中心位于表面内侧、厚度为 $|\boldsymbol d\cdot\hat{\boldsymbol n}|$ 的薄层里且正端朝外的偶极子，才把 $+q$ 推到面外、把 $-q$ 留在面内。被推到面外的这些 $+q$ 就是面上的束缚电荷，单位面积上有 $n|\boldsymbol d\cdot\hat{\boldsymbol n}|$ 个，故面密度为 $nq\,\boldsymbol d\cdot\hat{\boldsymbol n}=\boldsymbol P\cdot\hat{\boldsymbol n}$。

    **第二步**（体电荷）：对介质内任一闭合曲面 $S$，穿过面元 $d\boldsymbol S$ 的净电荷为 $-\boldsymbol P\cdot d\boldsymbol S$（正端穿出则内部少一个 $+q$），故 $Q_b^{\rm in}=-\oint_S\boldsymbol P\cdot d\boldsymbol S$，用 (3) 即得 $\rho_b=-\nabla\cdot\boldsymbol P$。

    **第三步**（总量）：由 (3)，$\int_V\rho_b\,dV+\oint_{\partial V}\sigma_b\,dS=-\oint_{\partial V}\boldsymbol P\cdot d\boldsymbol S+\oint_{\partial V}\boldsymbol P\cdot d\boldsymbol S=0$。

    **结论**：极化只是把电荷重新排布，总量不变；$\boldsymbol P$ 均匀处内部没有束缚电荷，束缚电荷只出现在 $\boldsymbol P$ 的散度或表面法向分量不为零之处。$\square$

!!! abstract "定义 3.2（电位移与相对电容率）"
    定义**电位移** $\boldsymbol D=\varepsilon_0\boldsymbol E+\boldsymbol P$。线性介质中 $\boldsymbol D=\varepsilon\boldsymbol E=\varepsilon_0\varepsilon_r\boldsymbol E$、$\varepsilon_r=1+\chi_e$，$\varepsilon_r$ 为无量纲的**相对电容率**：真空为 1、空气约 1.0006、水约 80、钛酸钡陶瓷可达 $10^3$ 量级。

!!! abstract "定理 3.2（$\boldsymbol D$ 的高斯定理）"
    通过任意闭合曲面的电位移通量只由面内自由电荷决定：

    $$\oint_S\boldsymbol D\cdot d\boldsymbol S=q_f,\qquad \nabla\cdot\boldsymbol D=\rho_f .$$

??? note "证明"
    **要证**：上述两式。

    **已知**：(1) 高斯定理 $\nabla\cdot\boldsymbol E=(\rho_f+\rho_b)/\varepsilon_0$；(2) $\rho_b=-\nabla\cdot\boldsymbol P$（定理 3.1）；(3) $\boldsymbol D=\varepsilon_0\boldsymbol E+\boldsymbol P$（定义 3.2）；(4) 散度定理。

    **第一步**（取散度）：$\nabla\cdot\boldsymbol D=\varepsilon_0\nabla\cdot\boldsymbol E+\nabla\cdot\boldsymbol P=(\rho_f+\rho_b)-\rho_b=\rho_f$，束缚电荷恰好抵消。

    **第二步**（积分形式）：在体积 $V$ 上积分，由 (4) 左端化为 $\oint_S\boldsymbol D\cdot d\boldsymbol S$，右端为 $q_f$。

    **结论**：介质极化被完整吸收进 $\boldsymbol D$ 的定义，其通量只认自由电荷。$\square$

要注意 $\boldsymbol D$ 无法像 $\boldsymbol E$ 那样写成某个标量的梯度：$\nabla\times\boldsymbol D=\nabla\times\boldsymbol P$ 在极化不均匀处不为零，$\oint\boldsymbol D\cdot d\boldsymbol l$ 一般也不为零。$\boldsymbol D$ 的"净源强"只体现在它的散度部分。

## 4. 介质界面上的边界条件

微分形式的方程只在介质内部成立。跨过界面 $\varepsilon$ 突变，场量可能跳变，导数失去意义；这时必须回到积分形式，把积分区域压成跨界面的一薄层，由"通量只由面内电荷决定"与"环流只由穿过回路的电流决定"读出跳变。几何决定分工：扁盒的底面平行于界面，给出法向分量；矩形回路的长边平行于界面，给出切向分量。

!!! abstract "定理 4.1（介质界面上的边界条件）"
    取 $\hat{\boldsymbol n}$ 由介质 1 指向介质 2，界面上自由面电荷密度为 $\sigma_f$、自由面电流线密度为 $\boldsymbol K_f$，则

    $$\hat{\boldsymbol n}\cdot(\boldsymbol D_2-\boldsymbol D_1)=\sigma_f,\qquad \hat{\boldsymbol n}\cdot(\boldsymbol B_2-\boldsymbol B_1)=0,\qquad \hat{\boldsymbol n}\times(\boldsymbol E_2-\boldsymbol E_1)=0,\qquad \boldsymbol H_2-\boldsymbol H_1=\boldsymbol K_f\times\hat{\boldsymbol n}.$$

    即 $\boldsymbol E$ 的切向分量与 $\boldsymbol B$ 的法向分量连续；$\boldsymbol D$ 的法向跳变等于自由面电荷，$\boldsymbol H$ 的切向跳变由自由面电流决定（法向分量不受环路定理约束）。

??? note "证明"
    **要证**：上述四式。

    **已知**：(1) $\oint\boldsymbol D\cdot d\boldsymbol S=q_f$ 与 $\oint\boldsymbol B\cdot d\boldsymbol S=0$；(2) 静电场 $\oint\boldsymbol E\cdot d\boldsymbol l=0$，稳恒情形 $\oint\boldsymbol H\cdot d\boldsymbol l=I_f$；(3) 界面局部可视为平面，两侧场各自均匀。

    **第一步**（法向分量）：取跨界面、底面积 $\delta S$、厚度 $h\to0$ 的扁盒。侧面积正比于 $h$ 而趋于零，通量只剩两个底面 $\hat{\boldsymbol n}\cdot(\boldsymbol D_2-\boldsymbol D_1)\delta S$，盒内自由电荷为 $\sigma_f\delta S$；相除得第一式。对 $\oint\boldsymbol B\cdot d\boldsymbol S=0$ 重复同一操作（右端为零）得第二式。

    **第二步**（电场切向）：取跨界面、长 $\delta l$、宽 $h\to0$ 的矩形回路，长边平行于界面，环流趋于 $(\boldsymbol E_2-\boldsymbol E_1)\cdot\delta\boldsymbol l$；由 (2) 它为零，而 $\delta\boldsymbol l$ 可沿界面内任意方向，故 $\boldsymbol E$ 的切向分量两侧相等，即第三式。

    **第三步**（磁场切向）：对同一回路用 $\oint\boldsymbol H\cdot d\boldsymbol l=I_f$，环流为 $(\boldsymbol H_2-\boldsymbol H_1)\cdot\delta\boldsymbol l$；回路面的右手法向为 $\hat{\boldsymbol m}=\delta\hat{\boldsymbol l}\times\hat{\boldsymbol n}$，穿过的自由电流为 $\boldsymbol K_f\cdot\hat{\boldsymbol m}\,\delta l=\delta\boldsymbol l\cdot(\hat{\boldsymbol n}\times\boldsymbol K_f)$。两者相等且对任意 $\delta\boldsymbol l$ 成立，即得第四式的切向部分（法向部分不影响环流，由第二式约束）。

    **结论**：所有跳变都由界面上的自由源控制；无自由面电荷与面电流时，$\boldsymbol D$ 的法向与 $\boldsymbol H$ 的切向也连续。$\square$

!!! abstract "定理 4.2（无自由面电荷时的折射）"
    若界面上没有自由面电荷与自由面电流，则两侧场线与法线的夹角满足

    $$\frac{\tan\theta_2}{\tan\theta_1}=\frac{\varepsilon_2}{\varepsilon_1},$$

    $\varepsilon$ 大的一侧夹角更大，场线更贴近界面。导体界面是另一极限：导体内场为零，故界面外侧场线垂直于导体表面，且 $\sigma_f=\hat{\boldsymbol n}_{\rm out}\cdot\boldsymbol D$（$\hat{\boldsymbol n}_{\rm out}$ 由导体指向介质）。

??? note "证明"
    **要证**：折射公式，以及导体表面的两条结论。

    **已知**：(1) 定理 4.1 的边界条件，其中 $\sigma_f=0$、$\boldsymbol K_f=0$；(2) 线性介质 $\boldsymbol D=\varepsilon\boldsymbol E$；(3) 场线夹角由分量表示 $E_n=E\cos\theta$、$E_t=E\sin\theta$。

    **第一步**（法向）：$\hat{\boldsymbol n}\cdot(\boldsymbol D_2-\boldsymbol D_1)=0$ 与 (2) 给出 $\varepsilon_2E_{2n}=\varepsilon_1E_{1n}$。

    **第二步**（切向）：$\hat{\boldsymbol n}\times(\boldsymbol E_2-\boldsymbol E_1)=0$ 给出 $E_{2t}=E_{1t}$。

    **第三步**（取比）：由 (3)，$\dfrac{\tan\theta_2}{\tan\theta_1}=\dfrac{E_{2t}/E_{2n}}{E_{1t}/E_{1n}}=\dfrac{E_{1n}}{E_{2n}}=\dfrac{\varepsilon_2}{\varepsilon_1}$，末步用第一步；$\varepsilon_2>\varepsilon_1$ 时 $\theta_2>\theta_1$，场线离开法线。

    **第四步**（导体）：令介质为 1、导体为 2，则 $\boldsymbol D_2=\boldsymbol E_2=0$，法向条件给 $-\hat{\boldsymbol n}\cdot\boldsymbol D_1=\sigma_f$，即 $\sigma_f=\hat{\boldsymbol n}_{\rm out}\cdot\boldsymbol D_1$；切向条件给 $\boldsymbol E_1$ 的切向分量为零，场线垂直于导体表面。

    **结论**：界面处的折射与跳变完全由两侧的 $\varepsilon$ 与界面上的自由源决定。$\square$

## 5. 磁介质与磁场强度 H

磁介质的图像与电介质平行而不对称：分子电流与自旋磁矩在外场中取向、进动，使单位体积有非零磁矩，而磁化又等价于介质中多出一层束缚电流。关键差别是磁场没有磁荷，$\nabla\cdot\boldsymbol B=0$ 永远成立，通量一侧不需要任何补偿；$\boldsymbol H$ 的唯一作用是再把束缚电流从环路定理中赶出去。

!!! abstract "定义 5.1（磁化强度与束缚电流）"
    单位体积的磁矩称为**磁化强度**

    $$\boldsymbol M=\frac{1}{\Delta V}\sum_i\boldsymbol m_i,\qquad [\boldsymbol M]=\mathrm{A/m};$$

    磁化等效的**束缚电流**为 $\boldsymbol j_b=\nabla\times\boldsymbol M$、$\boldsymbol K_b=\boldsymbol M\times\hat{\boldsymbol n}$（$\hat{\boldsymbol n}$ 为表面外法向）。

    线性介质中 $\boldsymbol M=\chi_m\boldsymbol H$、$\mu_r=1+\chi_m$、$\boldsymbol B=\mu_0\mu_r\boldsymbol H$；顺磁 $\chi_m>0$ 与抗磁 $\chi_m<0$ 都在 $10^{-5}$ 量级，铁磁可达 $10^3$ 且非线性、有滞后。

!!! abstract "定理 5.1（$\boldsymbol H$ 的安培环路定理）"
    定义**磁场强度** $\boldsymbol H=\dfrac{\boldsymbol B}{\mu_0}-\boldsymbol M$，则

    $$\nabla\times\boldsymbol H=\boldsymbol j_f,\qquad \oint_L\boldsymbol H\cdot d\boldsymbol l=I_f,\qquad \nabla\cdot\boldsymbol H=-\nabla\cdot\boldsymbol M .$$

    环流只由自由电流决定；但 $\boldsymbol H$ 一般并不无散，磁化不均匀处充当"磁极"的源，而 $\boldsymbol B$ 的通量恒为零。

??? note "证明"
    **要证**：上述三式。

    **已知**：(1) 稳恒情形含全部电流的安培环路定理 $\nabla\times\boldsymbol B=\mu_0(\boldsymbol j_f+\boldsymbol j_b)$；(2) $\boldsymbol j_b=\nabla\times\boldsymbol M$（定义 5.1）；(3) $\nabla\cdot\boldsymbol B=0$；(4) 斯托克斯定理。

    **第一步**（代入束缚电流）：$\nabla\times\boldsymbol B=\mu_0\boldsymbol j_f+\mu_0\nabla\times\boldsymbol M$，旋度算子的线性允许把第二项整体移到左端。

    **第二步**（移项）：两边除以 $\mu_0$ 并移项，$\nabla\times(\boldsymbol B/\mu_0-\boldsymbol M)=\boldsymbol j_f$，即 $\nabla\times\boldsymbol H=\boldsymbol j_f$。

    **第三步**（积分形式）：对以 $L$ 为边界的任一曲面用 (4)，右端积出 $I_f$。

    **第四步**（散度）：对 $\boldsymbol H$ 取散度并用 (3)，$\nabla\cdot\boldsymbol H=\dfrac{1}{\mu_0}\nabla\cdot\boldsymbol B-\nabla\cdot\boldsymbol M=-\nabla\cdot\boldsymbol M$，说明 $\boldsymbol H$ 的源是"磁极"。

    **结论**：$\boldsymbol H$ 的环流只认自由电流，这正是它作为独立场量的用处；但它有源，不能当成无散的 $\boldsymbol B/\mu_0$。$\square$

## 6. 宏观麦克斯韦方程组

现在把两套补偿并到一处。$\boldsymbol D$ 与 $\boldsymbol H$ 的定义连同 $\varepsilon,\mu,\sigma$ 三个材料参数，把方程里的源全部换成自由电荷与自由电流。介质内部千万亿个自由度因此被压缩成三个数：代价是失去微观细节，收益是方程可以直接用在器件上。

!!! abstract "定义 6.1（宏观麦克斯韦方程组与本构关系）"

    $$\nabla\cdot\boldsymbol D=\rho_f,\qquad \nabla\cdot\boldsymbol B=0,\qquad \nabla\times\boldsymbol E=-\frac{\partial\boldsymbol B}{\partial t},\qquad \nabla\times\boldsymbol H=\boldsymbol j_f+\frac{\partial\boldsymbol D}{\partial t},$$

    再配上本构关系 $\boldsymbol D=\varepsilon\boldsymbol E$、$\boldsymbol B=\mu\boldsymbol H$、$\boldsymbol j_f=\sigma\boldsymbol E$ 才封闭：四式含 $\boldsymbol E,\boldsymbol B,\boldsymbol D,\boldsymbol H$ 六个场，三个本构关系正是缺的那三个条件。

!!! abstract "定理 6.1（宏观方程与微观方程的等价）"
    若束缚电荷、束缚电流与极化电流取为

    $$\rho_b=-\nabla\cdot\boldsymbol P,\qquad \boldsymbol j_b=\nabla\times\boldsymbol M+\frac{\partial\boldsymbol P}{\partial t},$$

    则宏观方程组与真空中含全部源的方程组完全等价，且束缚电荷与自由电荷各自满足连续性方程。

??? note "证明"
    **要证**：两套方程互相推出，以及两类电荷各自守恒。

    **已知**：(1) 微观方程 $\nabla\cdot\boldsymbol E=\rho/\varepsilon_0$、$\nabla\times\boldsymbol B=\mu_0\boldsymbol j+\mu_0\varepsilon_0\partial_t\boldsymbol E$、$\nabla\cdot\boldsymbol B=0$、$\nabla\times\boldsymbol E=-\partial_t\boldsymbol B$；(2) $\rho=\rho_f+\rho_b$、$\boldsymbol j=\boldsymbol j_f+\boldsymbol j_b$；(3) $\rho_b=-\nabla\cdot\boldsymbol P$（定理 3.1）与定义 5.1 的 $\boldsymbol j_b$ 加上极化电流 $\partial_t\boldsymbol P$；(4) 定义 3.2 与定理 5.1 的 $\boldsymbol D$、$\boldsymbol H$。

    **第一步**（高斯定理）：$\varepsilon_0\nabla\cdot\boldsymbol E=\rho_f+\rho_b=\rho_f-\nabla\cdot\boldsymbol P$，移项即 $\nabla\cdot(\varepsilon_0\boldsymbol E+\boldsymbol P)=\rho_f$，也就是 $\nabla\cdot\boldsymbol D=\rho_f$。

    **第二步**（安培定理）：代入 (2)(3)，$\nabla\times\boldsymbol B=\mu_0\boldsymbol j_f+\mu_0\nabla\times\boldsymbol M+\mu_0\partial_t(\boldsymbol P+\varepsilon_0\boldsymbol E)$；除以 $\mu_0$、移项并用 (4) 得 $\nabla\times\boldsymbol H=\boldsymbol j_f+\partial_t\boldsymbol D$。

    **第三步**（其余两式）：$\nabla\cdot\boldsymbol B=0$ 与 $\nabla\times\boldsymbol E=-\partial_t\boldsymbol B$ 不含介质量，原样保留；式中的 $\boldsymbol B,\boldsymbol E$ 已是总场，介质只通过本构关系进入。

    **第四步**（各自守恒）：对宏观安培式取散度并用高斯定理，得 $\partial_t\rho_f+\nabla\cdot\boldsymbol j_f=0$；束缚源同样满足 $\partial_t\rho_b+\nabla\cdot\boldsymbol j_b=-\nabla\cdot\partial_t\boldsymbol P+\nabla\cdot(\nabla\times\boldsymbol M)+\nabla\cdot\partial_t\boldsymbol P=0$。

    **结论**：两组方程给出同一个总场，介质的作用完全被 $\rho_b,\boldsymbol j_b$ 吸收，再由 $\varepsilon,\mu$ 重新表达。$\square$

三个参数就是宏观方程对微观结构的全部"记忆"。它们其实随频率（色散，见[麦克斯韦方程组与电磁波](maxwell-waves.md)）与场强（非线性）变化，那时方程仍成立，只是参数要换成张量或算符。

## 例题

!!! example "例 7.1（三电荷体系的多极矩）"
    电荷 $+q$ 位于 $(0,0,a)$，两个 $-q/2$ 位于 $(\pm a,0,0)$。求三个多极矩，并写出沿 $z$ 轴、沿 $x$ 轴远区的四极电势。

??? note "解答"
    **第一步**（单极矩）：$q_{\rm tot}=q-q/2-q/2=0$，没有库仑项，远场从 $1/r^2$ 起。

    **第二步**（偶极矩）：$\boldsymbol p=q\,a\hat{\boldsymbol z}-\frac q2a\hat{\boldsymbol x}-\frac q2(-a)\hat{\boldsymbol x}=qa\hat{\boldsymbol z}$；因 $q_{\rm tot}=0$，此值与原点无关（定理 1.2）。

    **第三步**（四极矩）：由 $Q_{ij}=\sum_kq_k(3r_ir_j-r^2\delta_{ij})$，$+q$ 给 $\mathrm{diag}(-qa^2,-qa^2,2qa^2)$，每个 $-q/2$ 给 $\mathrm{diag}(-qa^2,\frac12qa^2,\frac12qa^2)$；三式相加得 $\mathrm{diag}(-3qa^2,0,3qa^2)$，迹确实为零。

    **第四步**（远区势）：四极势 $\Phi_2=\dfrac{Q_{ij}\hat r_i\hat r_j}{8\pi\varepsilon_0r^3}$ 沿 $z$ 轴为 $\dfrac{3qa^2}{8\pi\varepsilon_0r^3}$，沿 $x$ 轴为 $-\dfrac{3qa^2}{8\pi\varepsilon_0r^3}$。同一体系两个方向符号相反，正是四极项区别于各向同性单极项之处。$\square$

!!! example "例 7.2（水分子偶极子的取向能）"
    水的永久偶极矩 $p=6.2\times10^{-30}\ \mathrm{C\cdot m}$，置于 $E=2.0\times10^6\ \mathrm{V/m}$ 的场中。求平行与反平行的能量差，与 $300\ \mathrm K$ 的热能比较，并估算取向极化率。

??? note "解答"
    **第一步**（能量差）：$\Delta U=(+pE)-(-pE)=2pE=2\times6.2\times10^{-30}\times2.0\times10^6\approx2.5\times10^{-23}\ \mathrm J$。

    **第二步**（与热运动比较）：$k_BT=1.38\times10^{-23}\times300\approx4.1\times10^{-21}\ \mathrm J$，故 $pE/(k_BT)\approx3.0\times10^{-3}\ll1$：热运动几乎完全打乱取向，只有千分之几的分子略偏向场方向。

    **第三步**（取向极化率）：弱场下朗之万函数的展开给出 $\chi_e=\dfrac{np^2}{3\varepsilon_0k_BT}$；取 $n=3.3\times10^{28}\ \mathrm{m^{-3}}$ 得 $\chi_e=\dfrac{3.3\times10^{28}\times(6.2\times10^{-30})^2}{3\times8.85\times10^{-12}\times4.1\times10^{-21}}\approx12$。

    **第四步**（校核）：水实测 $\varepsilon_r\approx79$，远大于 12，差额来自氢键使近邻偶极子协同取向；但"$\varepsilon_r$ 随温度升高而下降"（$T$ 在分母）的规律得到解释。$\square$

!!! example "例 7.3（介质界面的折射）"
    真空中 $\boldsymbol E_1$ 大小 $100\ \mathrm{V/m}$，与界面法线成 $30^\circ$；另一侧是 $\varepsilon_r=4$ 的介质，界面上无自由电荷。求介质中电场的大小与方向。

??? note "解答"
    **第一步**（分解）：$E_{1n}=100\cos30^\circ=86.6\ \mathrm{V/m}$，$E_{1t}=100\sin30^\circ=50.0\ \mathrm{V/m}$。

    **第二步**（法向条件）：$\varepsilon_2E_{2n}=\varepsilon_1E_{1n}$ 给 $E_{2n}=86.6/4=21.7\ \mathrm{V/m}$；界面上出现的束缚面电荷正是 $E_n$ 跳变的原因。

    **第三步**（切向条件）：$E_{2t}=E_{1t}=50.0\ \mathrm{V/m}$。

    **第四步**（合成与校核）：$E_2=\sqrt{21.7^2+50.0^2}\approx54.5\ \mathrm{V/m}$，与法线夹角 $\theta_2=\arctan(50.0/21.7)\approx66.6^\circ$；校对 $\dfrac{\tan\theta_2}{\tan\theta_1}=\dfrac{2.31}{0.577}=4.0=\dfrac{\varepsilon_2}{\varepsilon_1}$，与定理 4.2 一致。$\square$

## 习题

1. 两个点电荷 $+q$ 与 $-q$ 相距 $d$。以两者中点为原点求其四极矩，并说明这一结果与定理 1.2 是否矛盾。

2. 平行板电容器的极板自由面电荷密度为 $\sigma_f=8.0\times10^{-9}\ \mathrm{C/m^2}$，板间充满 $\varepsilon_r=4$ 的介质。求 $D$、$E$、$P$ 以及贴正极板的介质面上的束缚面电荷密度。

3. 长直螺线管每米 $1000$ 匝、通电 $2.0\ \mathrm A$，管内充满 $\mu_r=500$ 的磁介质。求 $H$、$B$、$M$ 与介质表面的束缚面电流密度。

??? note "习题答案"
    **1.** $+q$ 在 $(0,0,d/2)$ 给 $\mathrm{diag}(-\frac14qd^2,-\frac14qd^2,\frac12qd^2)$，$-q$ 在 $(0,0,-d/2)$ 给 $\mathrm{diag}(\frac14qd^2,\frac14qd^2,-\frac12qd^2)$，和为 $0$。不矛盾：本体系 $q=0$ 但 $\boldsymbol p=q\,d\hat{\boldsymbol z}\ne0$，$Q_{ij}$ 本就依赖原点（定理 1.2），以偶极子中心为原点时它恰好是纯偶极子。

    **2.** $D=\sigma_f=8.0\times10^{-9}\ \mathrm{C/m^2}$；$E=\dfrac{D}{\varepsilon_0\varepsilon_r}=\dfrac{8.0\times10^{-9}}{8.85\times10^{-12}\times4}\approx2.3\times10^{2}\ \mathrm{V/m}$；$P=D-\varepsilon_0E=8.0\times10^{-9}-2.0\times10^{-9}=6.0\times10^{-9}\ \mathrm{C/m^2}$，与 $P=\sigma_f(1-1/\varepsilon_r)$ 一致。贴正极板的介质面外法向指向正极，故束缚电荷为负：$\sigma_b=-P=-6.0\times10^{-9}\ \mathrm{C/m^2}$，它部分抵消了极板的自由电荷。

    **3.** $H=nI=1000\times2.0=2.0\times10^{3}\ \mathrm{A/m}$；$B=\mu_0\mu_rH=4\pi\times10^{-7}\times500\times2.0\times10^{3}\approx1.26\ \mathrm T$；$M=(\mu_r-1)H\approx1.0\times10^{6}\ \mathrm{A/m}$，代回 $B=\mu_0(H+M)$ 自洽；束缚面电流密度 $K_b=M\approx1.0\times10^{6}\ \mathrm{A/m}$，顺磁时与绕线电流同向。

## 相关页面

- [静电场：库仑定律、高斯定理与电势](electrostatics.md)：电势、高斯定理与电容器储能。

- [导体、电容与静电场能量](conductors-capacitors-energy.md)：极化机制、退极化场与铁电/压电。

- [磁介质、磁性材料与磁场能量](magnetic-media-energy.md)：磁化规律、磁路与磁场能量的展开。

- [稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)：毕奥-萨伐尔定律、安培环路定理与电磁感应。

- [静电场的边值问题：唯一性与镜像法](boundary-value.md)：电势的定解问题、介质界面与电容矩阵。

- [麦克斯韦方程组与电磁波](maxwell-waves.md)：把这里的宏观方程用于真空波与介质中的波。

- [光的特性](../quantum/light.md)：偏振与干涉，介质的宏观光学响应。
