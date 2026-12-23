# 多极展开、电介质与宏观电磁场

真实电荷分布有形状，介质中的场还要叠加亿万个束缚电荷。本页用同一个策略处理这两者：远区电势（electric potential）只由前几阶多极矩决定；介质中的束缚电荷与束缚电流则被打包进场量，使宏观方程只含自由源。

!!! tip "前置与后续"
    - 前置：[静电场：库仑定律、高斯定理与电势](electrostatics.md)（电势与高斯定理）；[导体、电容与静电场能量](conductors-capacitors-energy.md)（极化机制与退极化场）
    - 后续：[麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](maxwell-waves.md)（介质中的波与宏观本构关系）；[电磁辐射：推迟势、多极辐射与辐射反作用](radiation.md)（把多极展开用于时变源）

## 1. 远区多极展开：单极、偶极、四极

离带电体越远，越分辨不出内部细节：电势的每一阶多极项都比上一阶多一个距离倒数因子。测远场因此像给电荷分布拍低分辨率照片，前几阶矩就够用。

!!! abstract "定义 1.1（多极矩）"
    设电荷分布在有限区域 $V$ 内，源点位置记为 $\boldsymbol r'$，电荷体密度为 $\rho(\boldsymbol r')$，原点取在 $V$ 内。电荷分布的多极矩（multipole moments）由以下积分定义：**单极矩**（monopole moment）、**偶极矩**（dipole moment）与**四极矩**（quadrupole moment）：

    $$q=\int_V\rho\,dV',\qquad \boldsymbol p=\int_V\rho\,\boldsymbol r'\,dV',\qquad Q_{ij}=\int_V\rho\,(3r'_ir'_j-r'^2\delta_{ij})\,dV'.$$

    $Q_{ij}$ 对称且迹为零，只有 5 个独立分量；$\ell$ 阶矩有 $2\ell+1$ 个独立分量（$\ell=0,1,2,\dots$，$\delta_{ij}$ 为 Kronecker 符号）。

!!! abstract "定理 1.1（远区多极展开）"
    当 $r$ 远大于电荷分布的线度时，取无穷远为电势零点，远区电势为

    $$\varphi(\boldsymbol r)=\frac{1}{4\pi\varepsilon_0}\left[\frac{q}{r}+\frac{\boldsymbol p\cdot\hat{\boldsymbol r}}{r^2}+\frac{Q_{ij}\hat r_i\hat r_j}{2r^3}+O(r^{-4})\right],$$

    其中 $\hat{\boldsymbol r}=\boldsymbol r/r$、$r=|\boldsymbol r|$，$\varepsilon_0=8.854\times10^{-12}\ \mathrm{C^2/(N\cdot m^2)}$；重复指标求和。三项依次为单极（库仑）势、偶极势与四极势。

??? note "证明"
    **要证**：上式右端三项的系数分别为 $q$、$\boldsymbol p$、$Q_{ij}$，余项为 $O(r^{-4})$。

    **已知**：叠加原理 $\varphi(\boldsymbol r)=\dfrac{1}{4\pi\varepsilon_0}\int_V\dfrac{\rho(\boldsymbol r')}{|\boldsymbol r-\boldsymbol r'|}dV'$；生成函数 $\dfrac1{|\boldsymbol r-\boldsymbol r'|}=\dfrac1r\sum_{\ell\ge0}\Big(\dfrac{r'}{r}\Big)^{\ell}P_\ell(\cos\gamma)$，$\gamma$ 为 $\boldsymbol r$ 与 $\boldsymbol r'$ 的夹角；$P_0=1$、$P_1(x)=x$、$P_2(x)=(3x^2-1)/2$；定义 1.1。

    **第一步**（展开核）：保留到二阶，

    $$\frac{1}{|\boldsymbol r-\boldsymbol r'|}=\frac1r+\frac{\hat{\boldsymbol r}\cdot\boldsymbol r'}{r^2}+\frac{3(\hat{\boldsymbol r}\cdot\boldsymbol r')^2-r'^2}{2r^3}+O(r^{-4});$$

    $r'<r$ 保证级数在电荷分布外一致收敛，逐项积分合法。

    **第二步**（零阶与一阶）：零阶项积出 $\int_V\rho\,dV'=q$，给出 $q/r$；一阶项为 $\dfrac{\hat r_i}{r^2}\int_V\rho\,r'_i\,dV'=\dfrac{\boldsymbol p\cdot\hat{\boldsymbol r}}{r^2}$。

    **第三步**（二阶）：把 $3(\hat{\boldsymbol r}\cdot\boldsymbol r')^2-r'^2$ 写成 $(3r'_ir'_j-r'^2\delta_{ij})\hat r_i\hat r_j$，积分得 $Q_{ij}\hat r_i\hat r_j/(2r^3)$；更高阶合并为 $O(r^{-4})$。

    **结论**：远区电势按 $1/r$ 分层，第 $m$ 层（$m=1,2,\dots$）的系数是第 $m-1$ 阶多极矩。 $\square$

!!! abstract "定理 1.2（多极矩与原点选取）"
    把原点平移 $\boldsymbol a$（源点位置成为 $\boldsymbol r'+\boldsymbol a$，记 $a=|\boldsymbol a|$），则

    $$q'=q,\qquad \boldsymbol p'=\boldsymbol p+q\boldsymbol a .$$

    故 $\boldsymbol p$ 与原点无关当且仅当 $q=0$，$Q_{ij}$ 与原点无关当且仅当 $q=0$ 且 $\boldsymbol p=\boldsymbol 0$。

??? note "证明"
    **要证**：上述 $q'$、$\boldsymbol p'$ 两式，以及两个“当且仅当”。

    **已知**：定义 1.1；平移后源点为 $\boldsymbol s=\boldsymbol r'+\boldsymbol a$，且 $|\boldsymbol s|^2=r'^2+2\boldsymbol a\cdot\boldsymbol r'+a^2$。

    **第一步**（单极与偶极）：$q'=\int_V\rho\,dV'=q$；$\boldsymbol p'=\int_V\rho(\boldsymbol r'+\boldsymbol a)\,dV'=\boldsymbol p+q\boldsymbol a$。它对一切 $\boldsymbol a$ 等于 $\boldsymbol p$ 当且仅当 $q=0$。

    **第二步**（四极）：展开 $3s_is_j-|\boldsymbol s|^2\delta_{ij}$ 并逐项积分，得

    $$Q'_{ij}=Q_{ij}+3(a_ip_j+a_jp_i)-2\delta_{ij}(\boldsymbol a\cdot\boldsymbol p)+(3a_ia_j-a^2\delta_{ij})q .$$

    **第三步**（当且仅当）：若 $q=0$、$\boldsymbol p=\boldsymbol 0$，上式只剩 $Q_{ij}$。反之设 $Q'_{ij}=Q_{ij}$ 对一切 $\boldsymbol a$ 成立：取 $\boldsymbol a=\epsilon\hat{\boldsymbol z}$（$\epsilon$ 为小参数），比较 $\epsilon$ 的一次项得 $p_x=p_z=0$，沿其他方向重复得 $\boldsymbol p=\boldsymbol 0$；再比较 $\epsilon^2$ 项得 $q=0$。

    **结论**：净电荷为零时偶极矩才与原点无关，单极与偶极都为零时四极矩才与原点无关。 $\square$

## 2. 偶极子在外场中的能量与力矩

均匀外场对偶极子两端施加大小相等、方向相反的力：净力为零，但两力不共线，留下力矩把偶极子转向场的方向。介质取向极化的微观机制就是它；场一旦不均匀，两端受力不等，偶极子还会被拽向强场区。

!!! abstract "定理 2.1（偶极子在外场中的能量、力矩与力）"
    设外场 $\boldsymbol E_{\rm ext}$ 为电场强度（electric field strength），且在偶极子线度内变化缓慢，则其势能、所受力矩与合力为

    $$U=-\boldsymbol p\cdot\boldsymbol E_{\rm ext},\qquad \boldsymbol\tau=\boldsymbol p\times\boldsymbol E_{\rm ext},\qquad \boldsymbol F=\nabla(\boldsymbol p\cdot\boldsymbol E_{\rm ext}).$$

    均匀场中 $\boldsymbol F=\boldsymbol 0$；$\boldsymbol p\parallel\boldsymbol E_{\rm ext}$ 是稳定取向，反平行虽仍平衡但不稳定，翻转需越过能垒 $2pE_{\rm ext}$，其中 $p=|\boldsymbol p|$、$E_{\rm ext}=|\boldsymbol E_{\rm ext}|$。

??? note "证明"
    **要证**：上述三式，以及均匀场中 $\boldsymbol F=\boldsymbol 0$。

    **已知**：偶极子由相距 $\boldsymbol d$ 的 $\pm q$ 组成，$\boldsymbol p=q\boldsymbol d$；点电荷在电势 $\varphi$ 中的势能为 $q\varphi$，且 $\boldsymbol E=-\nabla\varphi$；场在 $\boldsymbol d$ 尺度上可作一阶泰勒展开；静电场中 $\boldsymbol E_{\rm ext}$ 无旋。

    **第一步**（势能）：$U=q\varphi(\boldsymbol r+\boldsymbol d/2)-q\varphi(\boldsymbol r-\boldsymbol d/2)\approx q\,\boldsymbol d\cdot\nabla\varphi=-q\boldsymbol d\cdot\boldsymbol E_{\rm ext}=-\boldsymbol p\cdot\boldsymbol E_{\rm ext}$。

    **第二步**（力矩）：以偶极子中心为原点，两端受力 $\pm q\boldsymbol E_{\rm ext}$，故 $\boldsymbol\tau=\frac{\boldsymbol d}{2}\times q\boldsymbol E_{\rm ext}+(-\frac{\boldsymbol d}{2})\times(-q\boldsymbol E_{\rm ext})=q\boldsymbol d\times\boldsymbol E_{\rm ext}=\boldsymbol p\times\boldsymbol E_{\rm ext}$。

    **第三步**（合力）：非均匀场中 $\boldsymbol F=q[\boldsymbol E_{\rm ext}(\boldsymbol r+\boldsymbol d/2)-\boldsymbol E_{\rm ext}(\boldsymbol r-\boldsymbol d/2)]\approx q(\boldsymbol d\cdot\nabla)\boldsymbol E_{\rm ext}=(\boldsymbol p\cdot\nabla)\boldsymbol E_{\rm ext}$；用恒等式 $\nabla(\boldsymbol p\cdot\boldsymbol E_{\rm ext})=(\boldsymbol p\cdot\nabla)\boldsymbol E_{\rm ext}+\boldsymbol p\times(\nabla\times\boldsymbol E_{\rm ext})$ 及无旋条件即得 $\boldsymbol F=\nabla(\boldsymbol p\cdot\boldsymbol E_{\rm ext})$；均匀场时此式为零。

    **结论**：取向能取极小对应 $\boldsymbol p\parallel\boldsymbol E_{\rm ext}$，力矩与净力都可由这个能量读出。 $\square$

## 3. 电介质：极化强度、束缚电荷与电位移

电介质（dielectric）中的电荷被束缚在分子上，却能在分子尺度内挪动：外场使正负电荷中心位移或使分子偶极转向。每个小体积元因此有非零偶极矩，并在内部与表面留下净电荷。麻烦在于自洽性——总场决定束缚电荷，束缚电荷又决定总场；出路是把束缚电荷打包进一个新场量，让方程只认自由电荷。

!!! abstract "定义 3.1（极化强度）"
    单位体积的电偶极矩称为**极化强度**（polarization）：

    $$\boldsymbol P=\frac{1}{\Delta V}\sum_i\boldsymbol p_i,\qquad [\boldsymbol P]=\mathrm{C/m^2},$$

    $\Delta V$ 取宏观小、微观大的体积元。线性各向同性介质中 $\boldsymbol P=\varepsilon_0\chi_e\boldsymbol E$（$\boldsymbol E$ 为总电场），$\chi_e$ 为**电极化率**（electric susceptibility）；铁电体有自发极化与滞后，$\boldsymbol P$ 不是 $\boldsymbol E$ 的单值函数。

!!! abstract "定理 3.1（束缚电荷）"
    极化产生的束缚电荷（bound charge）体密度与面密度分别为

    $$\rho_b=-\nabla\cdot\boldsymbol P,\qquad \sigma_b=\boldsymbol P\cdot\hat{\boldsymbol n},$$

    其中 $\hat{\boldsymbol n}$ 为表面外法向；任意有限介质的总束缚电荷为零，即 $\int_V\rho_b\,dV+\oint_{\partial V}\sigma_b\,dS=0$。

??? note "证明"
    **要证**：上述两式，以及总束缚电荷为零。

    **已知**：定义 3.1；每个分子偶极子由相距 $\boldsymbol d$ 的 $\pm q$ 组成，单位体积 $n$ 个；散度定理。

    **第一步**（面电荷）：只有中心位于表面内侧、厚度为 $|\boldsymbol d\cdot\hat{\boldsymbol n}|$ 的薄层中且正端朝外的偶极子，才把 $+q$ 推到面外、把 $-q$ 留在面内。单位面积有 $n|\boldsymbol d\cdot\hat{\boldsymbol n}|$ 个，故面密度为 $nq\,\boldsymbol d\cdot\hat{\boldsymbol n}=\boldsymbol P\cdot\hat{\boldsymbol n}$。

    **第二步**（体电荷）：对介质内任一闭合曲面 $S$，穿过面元 $d\boldsymbol S$ 的净电荷为 $-\boldsymbol P\cdot d\boldsymbol S$，故面内束缚电荷 $Q_b^{\rm in}=-\oint_S\boldsymbol P\cdot d\boldsymbol S$，由散度定理即得 $\rho_b=-\nabla\cdot\boldsymbol P$。

    **第三步**（总量）：$\int_V\rho_b\,dV+\oint_{\partial V}\sigma_b\,dS=-\oint_{\partial V}\boldsymbol P\cdot d\boldsymbol S+\oint_{\partial V}\boldsymbol P\cdot d\boldsymbol S=0$。

    **结论**：极化只是把电荷重新排布，总量不变；均匀极化处内部无束缚电荷。 $\square$

!!! abstract "定义 3.2（电位移与相对电容率）"
    定义**电位移**（electric displacement）

    $$\boldsymbol D=\varepsilon_0\boldsymbol E+\boldsymbol P .$$

    线性介质中 $\boldsymbol D=\varepsilon\boldsymbol E=\varepsilon_0\varepsilon_r\boldsymbol E$、$\varepsilon_r=1+\chi_e$，$\varepsilon_r$ 为无量纲的**相对电容率**（relative permittivity），$\varepsilon$ 为电容率（permittivity）。典型相对电容率：真空 1、空气约 1.0006、水约 80、钛酸钡陶瓷可达 $10^3$ 量级。

!!! abstract "定理 3.2（$\boldsymbol D$ 的高斯定理）"
    通过任意闭合曲面的电位移通量只由面内自由电荷决定：

    $$\oint_S\boldsymbol D\cdot d\boldsymbol S=q_f,\qquad \nabla\cdot\boldsymbol D=\rho_f .$$

    其中 $q_f$、$\rho_f$ 分别为自由电荷与自由电荷体密度。

??? note "证明"
    **要证**：上述两式。

    **已知**：高斯定理 $\nabla\cdot\boldsymbol E=(\rho_f+\rho_b)/\varepsilon_0$（$\boldsymbol E$ 为总场）；定理 3.1 的 $\rho_b=-\nabla\cdot\boldsymbol P$；定义 3.2 的 $\boldsymbol D=\varepsilon_0\boldsymbol E+\boldsymbol P$；散度定理。

    **第一步**（取散度）：$\nabla\cdot\boldsymbol D=\varepsilon_0\nabla\cdot\boldsymbol E+\nabla\cdot\boldsymbol P=(\rho_f+\rho_b)-\rho_b=\rho_f$，束缚电荷恰好抵消。

    **第二步**（积分形式）：在体积 $V$ 上积分，由散度定理左端化为 $\oint_S\boldsymbol D\cdot d\boldsymbol S$，右端为 $q_f$。

    **结论**：介质极化被完整吸收进 $\boldsymbol D$ 的定义，其通量只认自由电荷。 $\square$

与 $\boldsymbol E$ 不同，$\boldsymbol D$ 一般不能写成某个标量函数的梯度：$\nabla\times\boldsymbol D=\nabla\times\boldsymbol P$ 在极化不均匀处不为零。

## 4. 磁介质与磁场强度

磁介质（magnetic medium）的图像与电介质平行而不对称：分子电流与自旋磁矩在外场中取向、进动，使单位体积有非零磁矩，而磁化又等价于介质中多出一层磁化电流。关键差别是磁场没有磁荷，其通量恒为零；只需再用一个新场量把束缚电流从环路定理中移走。

!!! abstract "定义 4.1（磁化强度）"
    单位体积的磁偶极矩称为**磁化强度**（magnetization），$\Delta V$ 为体积元，$\boldsymbol m_i$ 为分子磁偶极矩（magnetic dipole moment）：

    $$\boldsymbol M=\frac{1}{\Delta V}\sum_i\boldsymbol m_i,\qquad [\boldsymbol M]=\mathrm{A/m}.$$

    磁化等效的磁化电流（magnetization current，又称束缚电流，bound current）体密度与面密度为 $\boldsymbol j_M=\nabla\times\boldsymbol M$、$\boldsymbol K_M=\boldsymbol M\times\hat{\boldsymbol n}$（$\hat{\boldsymbol n}$ 为表面外法向）。

!!! abstract "定义 4.2（磁场强度）"
    定义**磁场强度**（magnetic field strength）

    $$\boldsymbol H=\frac{\boldsymbol B}{\mu_0}-\boldsymbol M,$$

    其中 $\boldsymbol B$ 为**磁感应强度**（magnetic flux density），$\mu_0=4\pi\times10^{-7}\ \mathrm{H/m}$。线性介质中 $\boldsymbol M=\chi_m\boldsymbol H$、$\mu_r=1+\chi_m$、$\boldsymbol B=\mu_0\mu_r\boldsymbol H$，其中 $\chi_m$ 为磁化率（magnetic susceptibility），$\mu=\mu_0\mu_r$ 为磁导率（permeability），$\mu_r$ 为相对磁导率（relative permeability）；顺磁（$\chi_m>0$）与抗磁（$\chi_m<0$）的 $|\chi_m|$ 在 $10^{-5}$ 量级，铁磁可达 $10^3$ 且非线性、有滞后。

!!! abstract "定理 4.1（$\boldsymbol H$ 的安培环路定理）"
    稳恒情形下

    $$\nabla\times\boldsymbol H=\boldsymbol j_f,\qquad \oint_L\boldsymbol H\cdot d\boldsymbol l=I_f,\qquad \nabla\cdot\boldsymbol H=-\nabla\cdot\boldsymbol M .$$

    其中 $\boldsymbol j_f$ 为自由电流密度，$I_f$ 为回路所围自由电流；$\boldsymbol H$ 的环流只由自由电流决定，但它一般并不无散，磁化不均匀处充当“磁极”的源。

??? note "证明"
    **要证**：上述三式。

    **已知**：稳恒情形含全部电流的安培环路定理 $\nabla\times\boldsymbol B=\mu_0(\boldsymbol j_f+\boldsymbol j_M)$；定义 4.1 的 $\boldsymbol j_M=\nabla\times\boldsymbol M$；$\nabla\cdot\boldsymbol B=0$；斯托克斯定理。

    **第一步**（移项）：代入磁化电流，$\nabla\times\boldsymbol B=\mu_0\boldsymbol j_f+\mu_0\nabla\times\boldsymbol M$，移项得 $\nabla\times(\boldsymbol B/\mu_0-\boldsymbol M)=\boldsymbol j_f$，即 $\nabla\times\boldsymbol H=\boldsymbol j_f$。

    **第二步**（积分形式）：对以 $L$ 为边界的任一曲面用斯托克斯定理，右端积出 $I_f$。

    **第三步**（散度）：$\nabla\cdot\boldsymbol H=\nabla\cdot\boldsymbol B/\mu_0-\nabla\cdot\boldsymbol M=-\nabla\cdot\boldsymbol M$，说明 $\boldsymbol H$ 的源是“磁极”。

    **结论**：$\boldsymbol H$ 的环流只认自由电流，这正是它作为独立场量的用处；但它并不无散。 $\square$

更完整的磁化规律与磁路应用见[磁介质、磁性材料与磁场能量](magnetic-media-energy.md)。

## 5. 介质界面上的边界条件

微分形式的方程只在介质内部成立。跨过界面，电容率与磁导率突变，场量可能跳变，导数失去意义；这时必须回到积分形式，把积分区域压成跨界面的一薄层，由通量和环流读出跳变。扁盒的底面平行于界面，给出法向分量；矩形回路的长边平行于界面，给出切向分量。

!!! abstract "定理 5.1（介质界面上的边界条件）"
    在静电场与稳恒磁场情形下，取 $\hat{\boldsymbol n}$ 由介质 1 指向介质 2，界面上自由面电荷密度为 $\sigma_f$、自由面电流线密度为 $\boldsymbol K_f$，则

    $$\hat{\boldsymbol n}\cdot(\boldsymbol D_2-\boldsymbol D_1)=\sigma_f,\qquad \hat{\boldsymbol n}\cdot(\boldsymbol B_2-\boldsymbol B_1)=0,\qquad \hat{\boldsymbol n}\times(\boldsymbol E_2-\boldsymbol E_1)=\boldsymbol 0,\qquad \hat{\boldsymbol n}\times(\boldsymbol H_2-\boldsymbol H_1)=\boldsymbol K_f.$$

    即 $\boldsymbol E$ 的切向分量与 $\boldsymbol B$ 的法向分量连续；$\boldsymbol D$ 的法向跳变等于自由面电荷，$\boldsymbol H$ 的切向跳变由自由面电流决定（法向分量不受环路定理约束）。

??? note "证明"
    **要证**：上述四式。

    **已知**：$\oint\boldsymbol D\cdot d\boldsymbol S=q_f$（定理 3.2）与 $\oint\boldsymbol B\cdot d\boldsymbol S=0$；静电场 $\oint\boldsymbol E\cdot d\boldsymbol l=0$；稳恒情形 $\oint\boldsymbol H\cdot d\boldsymbol l=I_f$（定理 4.1）；界面局部可视为平面，两侧场各自均匀。

    **第一步**（法向分量）：取跨界面、底面积 $\delta S$、厚度 $h\to0$ 的扁盒。侧面积正比于 $h$ 而趋于零，通量只剩两个底面，盒内自由电荷为 $\sigma_f\delta S$；相除得第一式。对 $\oint\boldsymbol B\cdot d\boldsymbol S=0$ 重复（右端为零）得第二式。

    **第二步**（电场切向）：取跨界面、长 $\delta l$、宽 $h\to0$ 的矩形回路，长边平行于界面，环流趋于 $(\boldsymbol E_2-\boldsymbol E_1)\cdot\delta\boldsymbol l$；由静电场环路定理它为零，而 $\delta\boldsymbol l$ 可沿界面内任意方向，故切向分量连续，即第三式。

    **第三步**（磁场切向）：对同一回路用 $\oint\boldsymbol H\cdot d\boldsymbol l=I_f$，环流为 $(\boldsymbol H_2-\boldsymbol H_1)\cdot\delta\boldsymbol l$；回路面的右手法向为 $\hat{\boldsymbol m}=\hat{\boldsymbol n}\times\delta\hat{\boldsymbol l}$，穿过的自由电流为 $\boldsymbol K_f\cdot\hat{\boldsymbol m}\,\delta l=\delta\boldsymbol l\cdot(\boldsymbol K_f\times\hat{\boldsymbol n})$。两者相等且对任意 $\delta\boldsymbol l$ 成立，得 $(\boldsymbol H_2-\boldsymbol H_1)_{\rm t}=\boldsymbol K_f\times\hat{\boldsymbol n}$，即第四式。

    **结论**：所有跳变都由界面上的自由源控制；无自由面电荷与面电流时，$\boldsymbol D$ 的法向与 $\boldsymbol H$ 的切向也连续。 $\square$

界面两侧势与场的构造性求解见[静电场的边值问题：唯一性与镜像法](boundary-value.md)。

## 6. 宏观麦克斯韦方程组

现在把两套补偿并到一处。$\boldsymbol D$ 与 $\boldsymbol H$ 的定义连同本构关系中的三个材料参数，把方程里的源全部换成自由电荷与自由电流。介质内部千万亿个自由度因此被压缩成三个数：代价是失去微观细节，收益是方程可以直接用在器件上。

!!! abstract "定义 6.1（宏观麦克斯韦方程组与本构关系）"
    宏观麦克斯韦方程组（macroscopic Maxwell equations）

    $$\nabla\cdot\boldsymbol D=\rho_f,\qquad \nabla\cdot\boldsymbol B=0,\qquad \nabla\times\boldsymbol E=-\frac{\partial\boldsymbol B}{\partial t},\qquad \nabla\times\boldsymbol H=\boldsymbol j_f+\frac{\partial\boldsymbol D}{\partial t}.$$

    对线性各向同性介质，再配上本构关系（constitutive relation）$\boldsymbol D=\varepsilon\boldsymbol E$、$\boldsymbol B=\mu\boldsymbol H$、$\boldsymbol j_f=\sigma\boldsymbol E$ 才封闭。四式含 $\boldsymbol E,\boldsymbol B,\boldsymbol D,\boldsymbol H$ 四个矢量场，本构关系把它们减少到两个独立场（$\boldsymbol E,\boldsymbol B$）；$\varepsilon,\mu,\sigma$ 分别为电容率、磁导率与电导率（conductivity；这里的 $\sigma$ 不是面电荷密度）。

!!! abstract "定理 6.1（宏观方程与微观方程的等价）"
    含时情形下，总束缚电荷与总束缚电流取为

    $$\rho_b=-\nabla\cdot\boldsymbol P,\qquad \boldsymbol j_b=\nabla\times\boldsymbol M+\frac{\partial\boldsymbol P}{\partial t},$$

    则宏观方程组与真空中含全部源的方程组完全等价，且自由电荷与束缚电荷各自满足连续性方程。

??? note "证明"
    **要证**：两套方程互相推出，以及两类电荷各自守恒。

    **已知**：微观方程 $\nabla\cdot\boldsymbol E=\rho/\varepsilon_0$、$\nabla\times\boldsymbol B=\mu_0\boldsymbol j+\mu_0\varepsilon_0\partial_t\boldsymbol E$、$\nabla\cdot\boldsymbol B=0$、$\nabla\times\boldsymbol E=-\partial_t\boldsymbol B$；总电荷、总电流 $\rho=\rho_f+\rho_b$、$\boldsymbol j=\boldsymbol j_f+\boldsymbol j_b$；$\rho_b=-\nabla\cdot\boldsymbol P$（定理 3.1）、磁化电流 $\nabla\times\boldsymbol M$（定义 4.1）与极化电流 $\partial_t\boldsymbol P$；$\boldsymbol D,\boldsymbol H$ 的定义（定义 3.2、4.2）。

    **第一步**（高斯定理）：$\varepsilon_0\nabla\cdot\boldsymbol E=\rho_f+\rho_b=\rho_f-\nabla\cdot\boldsymbol P$，移项即 $\nabla\cdot(\varepsilon_0\boldsymbol E+\boldsymbol P)=\rho_f$，也就是 $\nabla\cdot\boldsymbol D=\rho_f$。

    **第二步**（安培定理）：$\nabla\times\boldsymbol B=\mu_0\boldsymbol j_f+\mu_0\nabla\times\boldsymbol M+\mu_0\partial_t(\boldsymbol P+\varepsilon_0\boldsymbol E)$；除以 $\mu_0$、移项并用 $\boldsymbol D,\boldsymbol H$ 的定义得 $\nabla\times\boldsymbol H=\boldsymbol j_f+\partial_t\boldsymbol D$。

    **第三步**（其余两式）：$\nabla\cdot\boldsymbol B=0$ 与 $\nabla\times\boldsymbol E=-\partial_t\boldsymbol B$ 不含介质，原样保留；式中的 $\boldsymbol B,\boldsymbol E$ 已是总场，介质只通过本构关系进入。

    **第四步**（各自守恒）：对宏观安培式取散度并用高斯定理，得 $\partial_t\rho_f+\nabla\cdot\boldsymbol j_f=0$；束缚源满足 $\partial_t\rho_b+\nabla\cdot\boldsymbol j_b=-\nabla\cdot\partial_t\boldsymbol P+\nabla\cdot(\nabla\times\boldsymbol M)+\nabla\cdot\partial_t\boldsymbol P=0$。

    **结论**：两组方程给出同一个总场，介质的作用完全被 $\rho_b,\boldsymbol j_b$ 吸收，再由本构关系重新表达。 $\square$

三个参数就是宏观方程对微观结构的全部“记忆”。它们随频率（色散，见[麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](maxwell-waves.md)）与场强（非线性）变化，那时方程仍成立，只是参数要换成张量或算符。

## 例题

!!! example "例 1.1（三电荷体系的多极矩）"
    电荷 $+q$ 位于 $(0,0,a)$，两个 $-q/2$ 位于 $(\pm a,0,0)$。求三个多极矩，并写出沿 $z$ 轴、沿 $x$ 轴远区的四极电势。

??? note "解答"
    **第一步**（单极矩）：$q_{\rm tot}=q-q/2-q/2=0$，没有库仑项，远场从 $1/r^2$ 起。

    **第二步**（偶极矩）：$\boldsymbol p=q\,a\hat{\boldsymbol z}-\frac q2a\hat{\boldsymbol x}-\frac q2(-a)\hat{\boldsymbol x}=qa\hat{\boldsymbol z}$；因 $q_{\rm tot}=0$，此值与原点无关（定理 1.2）。

    **第三步**（四极矩）：由 $Q_{ij}=\sum_kq_k(3r_{ki}r_{kj}-r_k^2\delta_{ij})$，$+q$ 给 $\mathrm{diag}(-qa^2,-qa^2,2qa^2)$，每个 $-q/2$ 给 $\mathrm{diag}(-qa^2,\frac12qa^2,\frac12qa^2)$；相加得 $\mathrm{diag}(-3qa^2,0,3qa^2)$，迹确实为零。

    **第四步**（远区势）：四极势 $\varphi_2=\dfrac{Q_{ij}\hat r_i\hat r_j}{8\pi\varepsilon_0r^3}$ 沿 $z$ 轴为 $\dfrac{3qa^2}{8\pi\varepsilon_0r^3}$，沿 $x$ 轴为 $-\dfrac{3qa^2}{8\pi\varepsilon_0r^3}$。同一体系两个方向符号相反，正是四极项区别于各向同性单极项之处。 $\square$

!!! example "例 1.2（介质界面上的场）"
    真空中 $\boldsymbol E_1$ 大小 $100\ \mathrm{V/m}$，与无限大平面界面法线成 $30^\circ$；另一侧是 $\varepsilon_r=4$ 的介质，界面上无自由电荷。求介质中电场的大小与方向。

??? note "解答"
    **第一步**（分解）：$E_{1n}=100\cos30^\circ\approx86.6\ \mathrm{V/m}$，$E_{1t}=100\sin30^\circ=50.0\ \mathrm{V/m}$。

    **第二步**（法向条件）：由 $\hat{\boldsymbol n}\cdot(\boldsymbol D_2-\boldsymbol D_1)=\sigma_f=0$ 与 $\boldsymbol D=\varepsilon\boldsymbol E$，得 $E_{2n}=E_{1n}/4\approx21.7\ \mathrm{V/m}$；界面上的束缚面电荷正是法向跳变的原因。

    **第三步**（切向条件）：由 $\hat{\boldsymbol n}\times(\boldsymbol E_2-\boldsymbol E_1)=\boldsymbol 0$ 得 $E_{2t}=E_{1t}=50.0\ \mathrm{V/m}$。

    **第四步**（合成与校核）：$E_2=\sqrt{21.7^2+50.0^2}\approx54.5\ \mathrm{V/m}$，与法线夹角 $\theta_2=\arctan(50.0/21.7)\approx66.6^\circ$；核对 $\tan\theta_2/\tan30^\circ=(50.0/21.7)/(50.0/86.6)=4.0=\varepsilon_2/\varepsilon_1$。 $\square$

## 习题

1. 两个点电荷 $+q$ 与 $-q$ 相距 $d$。以两者中点为原点求其四极矩，并说明这一结果与定理 1.2 是否矛盾。
2. 忽略边缘效应，平行板电容器的极板自由面电荷密度为 $\sigma_f=8.0\times10^{-9}\ \mathrm{C/m^2}$，板间充满 $\varepsilon_r=4$ 的介质。求 $\boldsymbol D$、$\boldsymbol E$、$\boldsymbol P$ 以及贴正极板的介质面上的束缚面电荷密度。

??? note "习题答案"
    **1.** $+q$ 在 $(0,0,d/2)$ 给 $\mathrm{diag}(-\frac14qd^2,-\frac14qd^2,\frac12qd^2)$，$-q$ 在 $(0,0,-d/2)$ 给 $\mathrm{diag}(\frac14qd^2,\frac14qd^2,-\frac12qd^2)$，求和得 $Q_{ij}=0$。不矛盾：本体系 $q=0$ 但 $\boldsymbol p=q\,d\hat{\boldsymbol z}\ne\boldsymbol 0$，由定理 1.2，$Q_{ij}$ 一般依赖原点；以偶极矩中心为原点时四极矩为零，偶极项是最低阶项。

    **2.** $D=\sigma_f=8.0\times10^{-9}\ \mathrm{C/m^2}$；$E=\dfrac{D}{\varepsilon_0\varepsilon_r}=\dfrac{8.0\times10^{-9}}{8.85\times10^{-12}\times4}\approx2.3\times10^{2}\ \mathrm{V/m}$；$P=D-\varepsilon_0E=8.0\times10^{-9}-2.0\times10^{-9}=6.0\times10^{-9}\ \mathrm{C/m^2}$，与 $P=\sigma_f(1-1/\varepsilon_r)$ 一致。贴正极板的介质面外法向指向正极，故束缚电荷为负：$\sigma_b=-P=-6.0\times10^{-9}\ \mathrm{C/m^2}$。

## 相关页面

- [稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)：磁场的源与安培环路定理。
- [麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](maxwell-waves.md)：宏观本构关系在介质中的波与能量输运。
- [光的特性：几何光学、干涉、衍射与偏振](../quantum/light.md)：介质的宏观光学响应。
