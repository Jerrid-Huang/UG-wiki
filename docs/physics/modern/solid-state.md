# 固体物理初步

固体由大量原子、离子或分子结合而成，其宏观性质既取决于微观粒子的种类，也取决于它们在空间中的排列方式。这一页从晶体结构与结合能出发，建立晶格、倒格子与衍射的语言，再用自由电子气模型和能带论解释金属、半导体与绝缘体的差别，最后说明掺杂与 PN 结的基本物理。

!!! tip "前置与后续"
    前置：[双原子分子的结构与光谱](molecular-spectra.md)（化学键与分子光谱）、[X 射线谱与 Moseley 定律](x-rays.md)（内壳层谱学）、[薛定谔方程](../quantum/schrodinger.md)、[交换对称性与多电子原子](../quantum/many-electron.md)、[热力学定律](../thermal/thermodynamics-laws.md)。
    后续：[原子物理](../quantum/atomic-physics.md)、[量子技术](../quantum/quantum-tech.md)、[二能级体系与量子信息](../quantum/qubit.md)。

## 1. 固体的分类与结合

按粒子排列的有序程度，固体可分为晶体、非晶体与准晶体；按结合键的性质，又可分为离子、共价、金属与分子晶体，以及以氢键连接的分子体系。

!!! abstract "定义 1.1（晶体、非晶体与准晶体）"
    晶体中粒子在空间呈周期性排列，兼具短程与长程有序，具有平移对称性；单晶整体有序，多晶由取向不同的微小晶粒组成。非晶体只有短程有序而无长程序，没有固定熔点，属于亚稳相。准晶体具有长程序但无平移周期性，可以出现五次等旋转对称性。

!!! abstract "命题 1.2（两体势与结合能）"
    两原子间距为 $r$ 时，势能可近似写成 $U(r)=-A/r^{m}+B/r^{n}$（$m<n$）。平衡间距 $r_0$ 满足 $U'(r_0)=0$，结合能为 $E_b=-U(r_0)=U(\infty)-U(r_0)$；对 Lennard-Jones 势 $U=4\varepsilon[(\sigma/r)^{12}-(\sigma/r)^{6}]$，有 $r_0=2^{1/6}\sigma$、$E_b=\varepsilon$。

常见结合键的能量与性质：

- 离子键来自正负离子间的库仑吸引，结合能约 $4\sim14\ \mathrm{eV}$，熔点高、无自由电子、受力时易碎。
- 共价键由成键电子对共享形成，方向性与饱和性强，结合能约 $2\sim10\ \mathrm{eV}$，如金刚石（$sp^3$ 杂化，每个原子四配位）。
- 金属键的价电子在整个晶体中公有化，键无方向性，结合能约 $0.7\sim6\ \mathrm{eV}$，延展性好、导电导热。
- 分子晶体靠范德瓦尔斯力结合，结合能约 $0.02\sim0.3\ \mathrm{eV}$，熔点低、通常为绝缘体。
- 氢键是极性分子中与电负性原子相连的氢所构成的较强相互作用，能量约 $0.1\sim0.3\ \mathrm{eV}$；冰和 DNA 双螺旋的稳定都依赖氢键。

实际晶体常为混合键：石墨层内是共价键，层间是范德瓦尔斯力；离子键与共价键之间也常连续过渡。

## 2. 晶体结构与衍射

晶体结构的几何描述归结为“布拉菲格子（数学抽象）+ 基元（物理内容）”，由此可以定义晶向、晶面，并用倒格子统一描述衍射。

!!! abstract "定义 2.1（布拉菲格子、基矢与原胞）"
    格点集合 $\boldsymbol R_n=n_1\boldsymbol a_1+n_2\boldsymbol a_2+n_3\boldsymbol a_3$（$n_i\in\mathbb Z$）称为布拉菲格子，$\boldsymbol a_i$ 为基矢。含一个格点的最小重复单元为原胞，其体积 $\Omega=\boldsymbol a_1\cdot(\boldsymbol a_2\times\boldsymbol a_3)$；以某格点为中心、作其与邻近格点中垂面所围成的区域是 Wigner–Seitz 原胞，具有与点阵相同的对称性。简单立方、体心立方、面心立方的原胞体积分别为 $a^3$、$a^3/2$、$a^3/4$。

三维布拉菲格子共有 14 种，按轴长与夹角关系归入七大晶系：三斜（1 种）、单斜（2 种：简单、底心）、正交（4 种：简单、底心、体心、面心）、六角（1 种）、三角（菱方，1 种）、四方（2 种：简单、体心）、立方（3 种：简单、体心、面心）。

!!! abstract "定义 2.2（晶向指数与密勒指数）"
    格点位移 $\boldsymbol l=l_1\boldsymbol a_1+l_2\boldsymbol a_2+l_3\boldsymbol a_3$ 的方向记为 $[l_1l_2l_3]$，等价方向记为 $\langle l_1l_2l_3\rangle$。晶面在轴矢 $\boldsymbol a,\boldsymbol b,\boldsymbol c$ 上的截距为 $S,T,U$ 时，将 $1/S:1/T:1/U$ 化为互质整数比 $(hkl)$，称为密勒指数；晶面族记为 $\{hkl\}$。立方晶系中面间距 $d_{hkl}=a/\sqrt{h^2+k^2+l^2}$。

!!! abstract "定义 2.3（倒格子）"
    对正格子全部格矢 $\boldsymbol R_n$，满足 $\boldsymbol G\cdot\boldsymbol R_n=2\pi\mu$（$\mu$ 为整数）的矢量集合构成倒格子。其基矢满足 $\boldsymbol b_i\cdot\boldsymbol a_j=2\pi\delta_{ij}$，且 $\boldsymbol b_1=2\pi(\boldsymbol a_2\times\boldsymbol a_3)/\Omega$，另两个由循环置换得到。倒格子原胞体积 $\Omega^*=(2\pi)^3/\Omega$；倒格矢 $\boldsymbol G_{hkl}=h\boldsymbol b_1+k\boldsymbol b_2+l\boldsymbol b_3$ 垂直于晶面族 $(hkl)$，面间距 $d_{hkl}=2\pi/|\boldsymbol G_{hkl}|$。简单立方与自身互为倒格子，体心立方与面心立方互为倒格子。
    
    以某一倒格点为原点，作所有倒格矢的垂直平分面，离原点最近的多面体为第一布里渊区；它正是倒格子的 Wigner–Seitz 原胞，体积为 $(2\pi)^3/\Omega$。

!!! abstract "定理 2.4（布拉格衍射条件）"
    弹性散射中，波矢由 $\boldsymbol k$ 变为 $\boldsymbol k'$ 且 $|\boldsymbol k|=|\boldsymbol k'|=2\pi/\lambda$。衍射极大的条件为 $\boldsymbol k'-\boldsymbol k=\boldsymbol G_h$（劳厄条件），等价于晶面族的布拉格条件 $2d\sin\theta=n\lambda$。

??? note "推导"
    **要证**：$\boldsymbol k'-\boldsymbol k=\boldsymbol G_h$ 等价于 $2d\sin\theta=n\lambda$。
    
    **已知**：（1）弹性散射 $|\boldsymbol k|=|\boldsymbol k'|=2\pi/\lambda$；（2）$\boldsymbol G_h$ 垂直于晶面族 $(hkl)$，面间距 $d=2\pi/|\boldsymbol G_h|$；（3）镜面反射时入射角与反射角相等。
    
    **第一步**：取晶面法线方向，$\boldsymbol k'-\boldsymbol k$ 垂直于晶面，大小 $|\boldsymbol k'-\boldsymbol k|=2k\sin\theta=4\pi\sin\theta/\lambda$。
    
    **第二步**：令 $\boldsymbol k'-\boldsymbol k=\boldsymbol G_h$，由条件（2）得 $|\boldsymbol G_h|=2\pi n/d$（$n$ 为整数）。
    
    **第三步**：两式比较，$4\pi\sin\theta/\lambda=2\pi n/d$，即 $2d\sin\theta=n\lambda$。
    
    **结论**：倒格子条件与布拉格条件一致，第一布里渊区边界正是 $\boldsymbol k\cdot\boldsymbol G=G^2/2$ 的布拉格面。$\square$

复式晶格的衍射强度由结构因子 $F_{hkl}=\sum_j f_j e^{i\boldsymbol G\cdot\boldsymbol t_j}$ 决定；$F=0$ 时出现消光。例如面心立方只有 $h,k,l$ 全奇或全偶时衍射才不为零。

## 3. 金属自由电子气模型

金属中价电子可在整个晶体内运动，自由电子气模型忽略离子实势场的周期性，把电子看成三维势阱中的费米气体；它成功解释了金属的导电、导热与电子热容的量级。

!!! abstract "定理 3.1（费米能与态密度）"
    体积 $V$ 中 $N$ 个自由电子的波矢满足周期边界条件，$k$ 空间态密度为 $V/(8\pi^3)$，每个态容纳两个自旋相反的电子。费米波矢与费米能为
    
    $$k_F=(3\pi^2n)^{1/3},\qquad E_F=\frac{\hbar^2k_F^2}{2m}=\frac{\hbar^2(3\pi^2n)^{2/3}}{2m},$$
    
    费米速度 $v_F=\hbar k_F/m$，费米温度 $T_F=E_F/k_B$。电子态密度为
    
    $$N(E)=\frac{V(2m)^{3/2}}{2\pi^2\hbar^3}\sqrt E,\qquad N(E_F)=\frac{3N}{2E_F}.$$

??? note "推导"
    **要证**：$E_F$ 与 $N(E)$ 的表达式。
    
    **已知**：（1）$k$ 空间单位体积内许可态数为 $V/(8\pi^3)$；（2）每态容纳自旋相反的两个电子；（3）自由电子色散 $E=\hbar^2k^2/2m$。
    
    **第一步**：费米球内电子数 $N=2\cdot\frac{4\pi k_F^3}{3}\cdot\frac{V}{8\pi^3}=\frac{Vk_F^3}{3\pi^2}$，故 $k_F=(3\pi^2N/V)^{1/3}=(3\pi^2n)^{1/3}$。
    
    **第二步**：代入 $E=\hbar^2k^2/2m$ 得 $E_F=\hbar^2(3\pi^2n)^{2/3}/(2m)$。
    
    **第三步**：一般能量 $E$ 以内的态数为 $Z(E)=V(2mE)^{3/2}/(3\pi^2\hbar^3)$，对 $E$ 求导得 $N(E)=V(2m)^{3/2}\sqrt E/(2\pi^2\hbar^3)$。
    
    **第四步**：将 $N(E_F)$ 与 $N$ 的表达式相除，得 $N(E_F)=3N/(2E_F)$。
    
    **结论**：金属的 $n\sim10^{28}\sim10^{29}\ \mathrm{m^{-3}}$，故 $E_F\sim 1\sim 10\ \mathrm{eV}$，远大于室温 $k_BT\approx0.026\ \mathrm{eV}$。$\square$

电子服从费米–狄拉克分布

$$f(E)=\frac{1}{e^{(E-\mu)/k_BT}+1},$$

$T=0$ 时 $f(E)$ 是阶跃函数，$\mu=E_F$；$T>0$ 时只有能量在 $\mu$ 附近 $k_BT$ 范围内的电子分布发生改变，远离费米面的电子被“冻结”。

!!! abstract "命题 3.2（电子热容与维德曼–弗朗兹定律）"
    低温下金属电子热容为 $C_e=\frac{\pi^2}{2}nk_B\frac{T}{T_F}=\frac{\pi^2}{3}N(E_F)k_B^2T$（$C_e$ 与 $N(E_F)$ 按单位体积计）；电导率 $\sigma=ne^2\tau/m$，热导率 $\kappa=\frac13C_ev_F^2\tau$，二者满足维德曼–弗朗兹定律
    
    $$\frac{\kappa}{\sigma T}=L=\frac{\pi^2}{3}\left(\frac{k_B}{e}\right)^2=2.44\times10^{-8}\ \mathrm{W\Omega K^{-2}}.$$

这里 $\tau$ 是弛豫时间，$\ell=v_F\tau$ 是平均自由程。经典模型把电子热容高估了 $T_F/T$ 倍量级；正确的 $L$ 约为经典值 $(3/2)(k_B/e)^2=1.11\times10^{-8}\ \mathrm{W\Omega K^{-2}}$ 的两倍，与实验相符。

## 4. 能带理论

能带论先作 Born–Oppenheimer 绝热近似，把离子实固定在瞬时位置；再作单电子平均场近似，把其他电子的作用并入周期势 $U(\boldsymbol r)$，并忽略相对论效应。周期势场中电子的能量不再是连续的抛物线，而是在波矢空间形成能带；能带的填充情况和能隙宽度决定了固体的导电性。

!!! abstract "定理 4.1（布洛赫定理）"
    若单电子哈密顿量满足 $H(\boldsymbol r+\boldsymbol R_l)=H(\boldsymbol r)$，则本征波函数可写为 $\psi_{\boldsymbol k}(\boldsymbol r)=\mathrm e^{i\boldsymbol k\cdot\boldsymbol r}u_{\boldsymbol k}(\boldsymbol r)$，其中 $u_{\boldsymbol k}(\boldsymbol r+\boldsymbol R_l)=u_{\boldsymbol k}(\boldsymbol r)$；等价地 $\psi_{\boldsymbol k}(\boldsymbol r+\boldsymbol R_l)=\mathrm e^{i\boldsymbol k\cdot\boldsymbol R_l}\psi_{\boldsymbol k}(\boldsymbol r)$。$\boldsymbol k$ 与 $\boldsymbol k+\boldsymbol G_h$ 描述同一状态，通常取在第一布里渊区内。

??? note "证明"
    **要证**：周期势场中的本征波函数满足 $\psi_{\boldsymbol k}(\boldsymbol r+\boldsymbol R_l)=\mathrm e^{i\boldsymbol k\cdot\boldsymbol R_l}\psi_{\boldsymbol k}(\boldsymbol r)$。
    
    **已知**：（1）$H(\boldsymbol r+\boldsymbol R_l)=H(\boldsymbol r)$，平移算符 $\hat T_{\boldsymbol R_l}$ 与 $H$ 对易，可选共同本征态；（2）晶体在三个基矢方向各有 $N_\alpha$ 个原胞，满足周期边界条件 $\psi(\boldsymbol r+N_\alpha\boldsymbol a_\alpha)=\psi(\boldsymbol r)$；（3）波函数按原胞归一化。
    
    **第一步**：令 $\hat T_{\boldsymbol R_l}\psi=C_{\boldsymbol R_l}\psi$，归一化给出 $|C_{\boldsymbol R_l}|=1$；两次平移的复合给出 $C_{\boldsymbol R_l+\boldsymbol R_m}=C_{\boldsymbol R_l}C_{\boldsymbol R_m}$，故可写成 $C_{\boldsymbol R_l}=\mathrm e^{i\phi(\boldsymbol R_l)}$。
    
    **第二步**：对三个基矢方向有 $C_{\boldsymbol a_\alpha}^{N_\alpha}=1$，故 $C_{\boldsymbol a_\alpha}=\mathrm e^{2\pi ih_\alpha/N_\alpha}$（$h_\alpha$ 为整数）。定义 $\boldsymbol k=\sum_\alpha (h_\alpha/N_\alpha)\boldsymbol b_\alpha$，由 $\boldsymbol b_\alpha\cdot\boldsymbol a_\beta=2\pi\delta_{\alpha\beta}$ 得 $C_{\boldsymbol R_l}=\mathrm e^{i\boldsymbol k\cdot\boldsymbol R_l}$。
    
    **第三步**：于是 $\psi_{\boldsymbol k}(\boldsymbol r+\boldsymbol R_l)=\mathrm e^{i\boldsymbol k\cdot\boldsymbol R_l}\psi_{\boldsymbol k}(\boldsymbol r)$；令 $u_{\boldsymbol k}(\boldsymbol r)=\mathrm e^{-i\boldsymbol k\cdot\boldsymbol r}\psi_{\boldsymbol k}(\boldsymbol r)$，直接代入可见 $u_{\boldsymbol k}(\boldsymbol r+\boldsymbol R_l)=u_{\boldsymbol k}(\boldsymbol r)$。
    
    **结论**：布洛赫定理成立；第一布里渊区内 $\boldsymbol k$ 的取值数为 $N=N_1N_2N_3$，即晶体原胞数。$\square$

近自由电子近似把周期势的偏离 $\Delta U=U-\bar U$ 当作微扰，零级态是平面波。在布里渊区边界 $|\boldsymbol k|=|\boldsymbol k+\boldsymbol G|$ 处，两平面波简并，周期势的傅里叶分量 $U_{\boldsymbol G}$ 把它们耦合起来，产生能隙。

!!! abstract "定理 4.2（能隙的起源）"
    在简并子空间 $\{|\boldsymbol k\rangle,|\boldsymbol k+\boldsymbol G\rangle\}$ 中，本征能量为
    
    $$E_{\pm}(\boldsymbol k)=\frac12\left[E_0(\boldsymbol k)+E_0(\boldsymbol k+\boldsymbol G)\pm\sqrt{(E_0(\boldsymbol k)-E_0(\boldsymbol k+\boldsymbol G))^2+4|U_{\boldsymbol G}|^2}\right].$$
    
    在布里渊区边界 $E_0(\boldsymbol k)=E_0(\boldsymbol k+\boldsymbol G)$，能隙 $E_g=E_+-E_-=2|U_{\boldsymbol G}|$。

??? note "推导"
    **要证**：简并微扰给出能隙 $E_g=2|U_{\boldsymbol G}|$。
    
    **已知**：（1）零级能量 $E_0(\boldsymbol k)=\hbar^2k^2/2m$；（2）布里渊区边界处 $|\boldsymbol k|=|\boldsymbol k+\boldsymbol G|$，两态简并；（3）周期势的傅里叶展开 $\Delta U(\boldsymbol r)=\sum_{\boldsymbol G}U_{\boldsymbol G}\mathrm e^{i\boldsymbol G\cdot\boldsymbol r}$，矩阵元 $\langle\boldsymbol k+\boldsymbol G|\Delta U|\boldsymbol k\rangle=U_{\boldsymbol G}$。
    
    **第一步**：在 $\{|\boldsymbol k\rangle,|\boldsymbol k+\boldsymbol G\rangle\}$ 基底上写出哈密顿矩阵
    
    $$\begin{pmatrix}E_0(\boldsymbol k)&U_{\boldsymbol G}\\ U_{\boldsymbol G}^*&E_0(\boldsymbol k+\boldsymbol G)\end{pmatrix}.$$
    
    **第二步**：对角化该 $2\times2$ 矩阵，得到 $E_{\pm}(\boldsymbol k)=\frac12[E_0(\boldsymbol k)+E_0(\boldsymbol k+\boldsymbol G)\pm\sqrt{(E_0(\boldsymbol k)-E_0(\boldsymbol k+\boldsymbol G))^2+4|U_{\boldsymbol G}|^2}]$。
    
    **第三步**：在边界 $E_0(\boldsymbol k)=E_0(\boldsymbol k+\boldsymbol G)$，于是 $E_{\pm}=E_0\pm|U_{\boldsymbol G}|$，$E_g=2|U_{\boldsymbol G}|$。
    
    **第四步**：两个驻波 $\cos(\boldsymbol G\cdot\boldsymbol r/2)$ 与 $\sin(\boldsymbol G\cdot\boldsymbol r/2)$ 的电子密度分别聚集在离子实附近和间隙处，能量不同，这正是禁带形成的原因。
    
    **结论**：能隙来源于周期势在布里渊区边界对简并平面波的耦合，$E_g\propto|U_{\boldsymbol G}|$。$\square$

紧束缚近似从相反极限出发：把孤立原子轨道作为零级近似，用其他格点势作微扰。布洛赫波函数取原子轨道线性组合（LCAO）

$$\psi_{\boldsymbol k}(\boldsymbol r)=\frac{1}{\sqrt N}\sum_l\mathrm e^{i\boldsymbol k\cdot\boldsymbol R_l}\varphi(\boldsymbol r-\boldsymbol R_l).$$

!!! abstract "命题 4.3（紧束缚能带）"
    保留近邻交叠积分时，$E(\boldsymbol k)=\varepsilon_s-J_0-\sum_s\mathrm e^{i\boldsymbol k\cdot\boldsymbol R_s}J(\boldsymbol R_s)$。对简单立方晶格中的 $s$ 态，
    
    $$E(\boldsymbol k)=\varepsilon_s-J_0-2J_1(\cos k_xa+\cos k_ya+\cos k_za),$$
    
    能带宽度为 $12J_1$；带底附近 $E\approx\varepsilon_s-J_0-6J_1+J_1a^2k^2$，有效质量 $m^*=\hbar^2/(2J_1a^2)$。交叠积分 $J_1$ 越大，能带越宽。

!!! abstract "定义 4.4（有效质量）"
    布洛赫电子的群速度与准动量满足 $\boldsymbol v_n(\boldsymbol k)=\frac1\hbar\nabla_{\boldsymbol k}E_n(\boldsymbol k)$、$\hbar\dot{\boldsymbol k}=\boldsymbol F$，倒有效质量张量为
    
    $$\left[\frac{1}{m^*}\right]_{ij}=\frac{1}{\hbar^2}\frac{\partial^2E_n(\boldsymbol k)}{\partial k_i\partial k_j}.$$
    
    能带底附近 $m^*>0$，能带顶附近 $m^*<0$；价带顶附近缺失一个电子等效于一个带正电、有效质量为 $m_h^*=|m^*|$ 的空穴。

!!! abstract "命题 4.5（导体、半导体与绝缘体的能带判据）"
    若能带被部分填充（每个原胞的价电子数为奇数且无带重叠，或能带发生重叠），费米面附近有大量空态，材料为金属；若价带全满、导带全空且存在能隙，则 $T=0$ 时不导电，能隙 $E_g$ 在 $1\ \mathrm{eV}$ 量级为半导体，$E_g$ 大于约 $2\sim3\ \mathrm{eV}$ 为绝缘体。即使原胞中价电子数为偶数，若价带与导带重叠（如 Be、Mg），仍表现为金属。

## 5. 半导体

半导体的能隙较窄，热激发或掺杂都能显著改变载流子浓度，从而改变电导率；这是半导体器件的物理基础。

!!! abstract "定义 5.1（本征半导体与杂质半导体）"
    完全纯净、不含杂质的半导体为本征半导体，导带电子与价带空穴成对产生，$n=p$。掺入五价施主（如 P、As、Sb）后，多余电子在导带底下方 $E_d$ 处形成施主能级，电子易电离进入导带，成为 N 型半导体；掺入三价受主（如 B、Al、In）后，在价带顶上方形成受主能级，价带电子被受主俘获而产生空穴，成为 P 型半导体。

用类氢模型估计，施主电离能与轨道半径分别为 $E_d=\frac{m^*}{m_e}\frac{1}{\varepsilon_r^2}\times13.6\ \mathrm{eV}$、$r_d=\varepsilon_r\frac{m_e}{m^*}a_0$。硅的 $\varepsilon_r\approx11.7$、$m^*\approx0.2m_e$，给出 $E_d\approx0.02\ \mathrm{eV}$、$r_d\approx3\ \mathrm{nm}$，故室温下施主几乎全部电离。

!!! abstract "定理 5.2（本征载流子浓度与质量作用定律）"
    非简并时，导带电子浓度与价带空穴浓度为
    
    $$n=N_c\mathrm e^{-(E_c-\mu)/k_BT},\qquad p=N_v\mathrm e^{-(\mu-E_v)/k_BT},$$
    
    其中 $N_c=2(2\pi m_c^*k_BT/h^2)^{3/2}$、$N_v=2(2\pi m_v^*k_BT/h^2)^{3/2}$。于是 $np=n_i^2$，且
    
    $$n_i=\sqrt{N_cN_v}\,\mathrm e^{-E_g/(2k_BT)}.$$

??? note "推导"
    **要证**：$n,p$ 的表达式以及 $n_i=\sqrt{N_cN_v}e^{-E_g/2k_BT}$。
    
    **已知**：（1）导带底附近能态密度 $n_c(E)=\frac{4\pi(2m_c^*)^{3/2}}{h^3}\sqrt{E-E_c}$；（2）价带顶附近 $n_v(E)=\frac{4\pi(2m_v^*)^{3/2}}{h^3}\sqrt{E_v-E}$；（3）非简并条件 $f(E)\approx e^{-(E-\mu)/k_BT}$，空穴占据概率 $1-f(E)\approx e^{(E-\mu)/k_BT}$。
    
    **第一步**：$n=\int_{E_c}^{\infty}f(E)n_c(E)\mathrm dE$，令 $x=(E-E_c)/k_BT$，利用 $\int_0^\infty\sqrt x e^{-x}\mathrm dx=\sqrt\pi/2$，得 $n=N_ce^{-(E_c-\mu)/k_BT}$、$N_c=2(2\pi m_c^*k_BT/h^2)^{3/2}$。
    
    **第二步**：同理 $p=\int_{-\infty}^{E_v}[1-f(E)]n_v(E)\mathrm dE=N_ve^{-(\mu-E_v)/k_BT}$，$N_v=2(2\pi m_v^*k_BT/h^2)^{3/2}$。
    
    **第三步**：两式相乘，$np=N_cN_ve^{-(E_c-E_v)/k_BT}=N_cN_ve^{-E_g/k_BT}$，与 $\mu$ 无关。
    
    **第四步**：本征时 $n=p$，故 $n_i=\sqrt{np}=\sqrt{N_cN_v}e^{-E_g/(2k_BT)}$。
    
    **结论**：本征载流子浓度随温度升高指数增大、随能隙增大指数减小；$np=n_i^2$ 对任一非简并平衡态成立。$\square$

PN 结由 P 型区与 N 型区在同一单晶上形成：界面附近电子从 N 区向 P 区扩散、空穴反向扩散，留下带负电的受主离子与带正电的施主离子，形成由 N 区指向 P 区的内建电场，阻止扩散。扩散与漂移平衡时，耗尽层两侧的电势差为 $eV_D=k_BT\ln(N_AN_D/n_i^2)$。

正向偏压 $V>0$ 削弱内建电场，多子扩散形成大电流；反向偏压 $V<0$ 增强势垒，只有很小的反向饱和电流。电流满足 $I=I_0\left(e^{eV/k_BT}-1\right)$，这就是 PN 结的单向导电性；反向电压超过击穿电压时电流急剧增大。

## 例题

!!! example "例 3.1（铜的费米能）"
    已知铜的传导电子密度 $n=8.49\times10^{28}\ \mathrm{m^{-3}}$，求 $0\ \mathrm{K}$ 下的费米能、费米速度和费米温度。

??? note "解答"
    取 $\hbar=1.055\times10^{-34}\ \mathrm{J\,s}$、$m=9.11\times10^{-31}\ \mathrm{kg}$、$k_B=1.381\times10^{-23}\ \mathrm{J/K}$。由 $k_F=(3\pi^2n)^{1/3}=1.36\times10^{10}\ \mathrm{m^{-1}}$，得 $E_F=\hbar^2k_F^2/(2m)=1.13\times10^{-18}\ \mathrm{J}\approx7.0\ \mathrm{eV}$，$v_F=\hbar k_F/m\approx1.6\times10^6\ \mathrm{m/s}$，$T_F=E_F/k_B\approx8.2\times10^4\ \mathrm{K}$。$\square$

!!! example "例 5.1（PN 结的内建电势）"
    硅 PN 结在 $300\ \mathrm{K}$ 时 $N_A=1\times10^{17}\ \mathrm{cm^{-3}}$、$N_D=1\times10^{16}\ \mathrm{cm^{-3}}$、$n_i=1.0\times10^{10}\ \mathrm{cm^{-3}}$，求内建电势 $V_D$。

??? note "解答"
    在 $300\ \mathrm{K}$ 时 $k_BT/e=0.0259\ \mathrm{V}$。代入 $eV_D=k_BT\ln(N_AN_D/n_i^2)$，得 $V_D=0.0259\times\ln(10^{13})=0.0259\times29.93\approx0.78\ \mathrm{V}$。$\square$

## 习题

1. 金属钠的传导电子密度为 $2.54\times10^{28}\ \mathrm{m^{-3}}$，求其费米能、费米速度和费米温度。
2. 证明体心立方格子的倒格子是面心立方，并写出倒格子原胞体积与正格子原胞体积之比。
3. 某本征半导体在 $300\ \mathrm{K}$ 时 $E_g=1.1\ \mathrm{eV}$、$N_c=2.8\times10^{19}\ \mathrm{cm^{-3}}$、$N_v=1.0\times10^{19}\ \mathrm{cm^{-3}}$，求 $n_i$；若掺入 $N_D=1\times10^{16}\ \mathrm{cm^{-3}}$ 的施主且全部电离，求 $p$。

??? note "习题答案"
    **1.** $k_F=(3\pi^2n)^{1/3}=9.1\times10^9\ \mathrm{m^{-1}}$，$E_F=\hbar^2k_F^2/(2m)\approx5.0\times10^{-19}\ \mathrm{J}\approx3.2\ \mathrm{eV}$，$v_F\approx1.05\times10^6\ \mathrm{m/s}$，$T_F\approx3.7\times10^4\ \mathrm{K}$。
    
    **2.** 体心立方原胞基矢可取 $\boldsymbol a_1=\frac a2(1,-1,1)$、$\boldsymbol a_2=\frac a2(1,1,-1)$、$\boldsymbol a_3=\frac a2(-1,1,1)$，$\Omega=a^3/2$。由 $\boldsymbol b_1=2\pi(\boldsymbol a_2\times\boldsymbol a_3)/\Omega$ 等算得 $\boldsymbol b_1=\frac{2\pi}{a}(1,1,0)$、$\boldsymbol b_2=\frac{2\pi}{a}(0,1,1)$、$\boldsymbol b_3=\frac{2\pi}{a}(1,0,1)$，正好是面心立方的一组基矢；$\Omega^*=(2\pi)^3/\Omega=2(2\pi)^3/a^3$。
    
    **3.** $n_i=\sqrt{N_cN_v}e^{-E_g/(2k_BT)}\approx1.67\times10^{19}\times e^{-21.24}\approx1.0\times10^{10}\ \mathrm{cm^{-3}}$；$p=n_i^2/N_D\approx1.0\times10^4\ \mathrm{cm^{-3}}$。

## 相关页面

- 基础：[量子论的起源](../quantum/origins.md)、[氢原子与角动量](../quantum/hydrogen.md)、[交换对称性与多电子原子](../quantum/many-electron.md)
- 应用：[原子物理](../quantum/atomic-physics.md)、[二能级体系与量子信息](../quantum/qubit.md)、[量子技术](../quantum/quantum-tech.md)
- 工具：[热力学定律](../thermal/thermodynamics-laws.md)、[数学](../../math/index.md)
- 本区：[原子模型的发展](atomic-models.md)（原子轨道与电子结构）、[X 射线谱与 Moseley 定律](x-rays.md)（X 射线衍射与内壳层谱）、[原子核物理](nuclear-physics.md)（核与凝聚态的尺度对照）
