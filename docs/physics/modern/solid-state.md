# 固体物理初步

X 射线衍射在晶体上给出尖锐的布拉格峰，说明原子排列具有平移对称性；金属、半导体与绝缘体的导电性差异则来自电子在晶格中的填充方式。本页从结合键与晶体结构出发，用自由电子气、能带与 PN 结解释这些差异。

!!! tip "前置与后续"
    前置：[双原子分子的结构与光谱](molecular-spectra.md)（化学键与结合能）、[交换对称性与多电子原子](../quantum/many-electron.md)（单电子近似与费米统计）、[薛定谔方程与一维定态问题](../quantum/schrodinger.md)（定态波函数与周期势）。
    后续：[原子物理](../quantum/atomic-physics.md)（能级与固体的衔接）、[量子技术：通信、计算与测量](../quantum/quantum-tech.md)（半导体器件与量子技术）、[二能级体系与量子信息](../quantum/qubit.md)（半导体量子比特）。

## 1. 固体的结合与晶体结构

X 射线衍射的尖锐布拉格峰表明晶体中原子呈周期性排列。本节先区分有序程度与结合键，再建立布拉菲格子、倒格子和衍射条件的语言。

!!! abstract "定义 1.1（晶体、非晶体与准晶体）"
    晶体中粒子在空间呈周期性排列，兼具短程与长程有序及平移对称性；单晶整体有序，多晶由取向不同的晶粒组成。非晶体只有短程有序、无固定熔点，属亚稳相；准晶体有长程序但无平移周期性，可出现五次旋转对称。

!!! abstract "定义 1.2（结合键与结合能）"
    孤立原子、离子或分子结合成固体时释放的能量称为结合能，其典型值取决于结合键类型：离子键约 $4\sim14\ \mathrm{eV}$（正负离子间库仑吸引，熔点高、无自由电子、易碎）；共价键约 $2\sim10\ \mathrm{eV}$（共享电子对，方向性与饱和性强，如金刚石）；金属键约 $0.7\sim6\ \mathrm{eV}$（价电子公有化，无方向性、延展、导电导热）；分子晶体靠范德瓦尔斯力，约 $0.02\sim0.3\ \mathrm{eV}$；氢键约 $0.1\sim0.3\ \mathrm{eV}$（稳定冰与 DNA 双螺旋）。

!!! abstract "定义 1.3（布拉菲格子、倒格子与第一布里渊区）"
    晶体结构是布拉菲格子加基元：基元为附着在每个格点上的原子（或离子）排列；格点 $\boldsymbol R_{\boldsymbol l}=l_1\boldsymbol a_1+l_2\boldsymbol a_2+l_3\boldsymbol a_3$（$l_i\in\mathbb Z$）构成布拉菲格子，$\boldsymbol a_i$ 为基矢；含一个格点的最小重复单元为原胞，体积 $\Omega=\boldsymbol a_1\cdot(\boldsymbol a_2\times\boldsymbol a_3)$。对全部格点满足 $\boldsymbol G\cdot\boldsymbol R_{\boldsymbol l}\in2\pi\mathbb Z$ 的矢量构成倒格子，基矢 $\boldsymbol b_i$ 满足 $\boldsymbol b_i\cdot\boldsymbol a_j=2\pi\delta_{ij}$，$\boldsymbol b_1=2\pi(\boldsymbol a_2\times\boldsymbol a_3)/\Omega$（循环置换），原胞体积 $\Omega^*=(2\pi)^3/\Omega$。以倒格点为原点、作所有倒格矢的垂直平分面，包含原点的最小多面体为第一布里渊区，体积为 $(2\pi)^3/\Omega$。倒格矢 $\boldsymbol G_{\boldsymbol h}=h_1\boldsymbol b_1+h_2\boldsymbol b_2+h_3\boldsymbol b_3$ 垂直于晶面族 $(hkl)$，面间距 $d=2\pi/|\boldsymbol G_{\boldsymbol h}|$；$(hkl)$ 为密勒指数。简单立方与自身互为倒格子，体心立方与面心立方互为倒格子。

!!! abstract "定理 1.4（布拉格衍射条件）"
    记入射、散射波矢为 $\boldsymbol k$、$\boldsymbol k^{\prime}$，弹性散射中 $|\boldsymbol k|=|\boldsymbol k^{\prime}|=2\pi/\lambda$，$\theta$ 为 $\boldsymbol k$ 与晶面的夹角。衍射极大满足 $\boldsymbol k^{\prime}-\boldsymbol k=\boldsymbol G$（$\boldsymbol G$ 为倒格矢），等价于晶面族的 $2d\sin\theta=m\lambda$（$m$ 为正整数）。

??? note "推导"
    **要证**：$\boldsymbol k^{\prime}-\boldsymbol k=\boldsymbol G$ 等价于 $2d\sin\theta=m\lambda$。
    
    **已知**：（1）弹性散射，记 $k=|\boldsymbol k|=|\boldsymbol k^{\prime}|=2\pi/\lambda$；（2）$\boldsymbol G$ 为倒格矢，$G=|\boldsymbol G|$，$d=2\pi/|\boldsymbol G_{\boldsymbol h}|$（定义 1.3）；（3）$\boldsymbol k$ 与晶面成角 $\theta$。
    
    **第一步**：由 $\boldsymbol k^{\prime}=\boldsymbol k+\boldsymbol G$ 及 $|\boldsymbol k^{\prime}|=|\boldsymbol k|$ 得 $2\boldsymbol k\cdot\boldsymbol G+G^2=0$，故 $|\boldsymbol k\cdot\boldsymbol G|=G^2/2$。
    
    **第二步**：$\boldsymbol G$ 沿晶面法线，$\boldsymbol k$ 与法线夹角为 $\pi/2-\theta$，故 $|\boldsymbol k\cdot\boldsymbol G|=kG\sin\theta$，于是 $2k\sin\theta=G$。
    
    **第三步**：第 $m$ 级衍射对应 $\boldsymbol G=m\boldsymbol G_{\boldsymbol h}$，长度 $G=2\pi m/d$；代入 $k=2\pi/\lambda$ 得 $2(2\pi/\lambda)\sin\theta=2\pi m/d$，即 $2d\sin\theta=m\lambda$。
    
    **结论**：倒格子条件与布拉格条件一致，衍射峰对应 $\boldsymbol k^{\prime}-\boldsymbol k$ 落在倒格子上。 $\square$

复式晶格的结构因子 $F_{hkl}=\sum_j f_j\mathrm e^{i\boldsymbol G_{\boldsymbol h}\cdot\boldsymbol t_j}$（$f_j$、$\boldsymbol t_j$ 为基元中第 $j$ 个原子的散射因子与位置，$\boldsymbol G_{\boldsymbol h}$ 为对应 $(hkl)$ 的倒格矢）决定衍射强度；$F_{hkl}=0$ 对应系统消光，例如面心立方仅 $h,k,l$ 全奇或全偶时衍射不为零。

## 2. 金属自由电子气模型

金属的价电子可在整块晶体内运动；电导、热导与低温热容显示这些电子服从费米统计。本节用自由电子气模型描述它们，并由实验检验其成功与局限。

!!! abstract "定义 2.1（自由电子气模型）"
    在 Born–Oppenheimer 绝热近似（电子跟随核运动，离子实视为固定）下，忽略周期势与电子–电子相互作用，金属中 $N$ 个价电子（体积 $V$，数密度 $n=N/V$）视为无相互作用的费米气体。电子能量 $E(\boldsymbol k)=\hbar^2k^2/(2m_e)$（$k=|\boldsymbol k|$，$m_e$ 为电子质量，$\hbar=h/(2\pi)$ 为约化普朗克常数，$h$ 为普朗克常数），$\boldsymbol k$ 空间单位体积许可态数为 $V/(8\pi^3)$，每个态容纳自旋相反的两个电子。记 $k_B$ 为玻尔兹曼常数、$\mu$ 为化学势，平衡分布为费米–狄拉克分布 $f(E)=1/[\mathrm e^{(E-\mu)/(k_BT)}+1]$；$T=0$ 时 $f(E)$ 为阶跃函数，$\mu=E_F$（费米能）。

!!! abstract "定理 2.2（费米能与态密度）"
    $T=0$ 时电子填满 $\boldsymbol k$ 空间中半径为 $k_F$ 的费米球。费米波矢、费米能、费米速度与费米温度为
    
    $$k_F=(3\pi^2n)^{1/3},\qquad E_F=\frac{\hbar^2k_F^2}{2m_e}=\frac{\hbar^2(3\pi^2n)^{2/3}}{2m_e},\qquad v_F=\frac{\hbar k_F}{m_e},\qquad T_F=\frac{E_F}{k_B},$$
    
    单位体积的电子态密度及其在费米面处的取值为
    
    $$g(E)=\frac{(2m_e)^{3/2}}{2\pi^2\hbar^3}\sqrt E,\qquad g(E_F)=\frac{3n}{2E_F}.$$

??? note "推导"
    **要证**：$k_F$、$E_F$、$v_F$、$T_F$、$g(E)$ 与 $g(E_F)$ 的表达式。
    
    **已知**：（1）定义 2.1 的近似与自旋二重简并；（2）$E=\hbar^2k^2/(2m_e)$；（3）$\boldsymbol k$ 空间许可态数密度为 $V/(8\pi^3)$。
    
    **第一步**：$N=2\cdot\frac{4\pi k_F^3}{3}\cdot\frac{V}{8\pi^3}=\frac{Vk_F^3}{3\pi^2}$，故 $k_F=(3\pi^2n)^{1/3}$。
    
    **第二步**：代入 $E=\hbar^2k^2/(2m_e)$ 得 $E_F=\hbar^2k_F^2/(2m_e)$；由 $v_F=\hbar k_F/m_e$、$T_F=E_F/k_B$ 得其余两式。
    
    **第三步**：$E$ 以内状态数 $Z(E)=2\cdot\frac{4\pi k^3}{3}\cdot\frac{V}{8\pi^3}$，$k=\sqrt{2m_eE}/\hbar$，故 $Z(E)=\frac{V(2m_eE)^{3/2}}{3\pi^2\hbar^3}$；求导并除以 $V$ 得 $g(E)=\frac{(2m_e)^{3/2}}{2\pi^2\hbar^3}\sqrt E$，再由 $E_F=\hbar^2k_F^2/(2m_e)$ 与 $n=k_F^3/(3\pi^2)$ 得 $g(E_F)=\frac{m_ek_F}{\pi^2\hbar^2}=\frac{3n}{2E_F}$。
    
    **结论**：$n=(10^{28}\sim10^{29})\ \mathrm{m^{-3}}$ 给出 $E_F$ 约为 $1\sim10\ \mathrm{eV}$，远大于室温 $k_BT\approx0.026\ \mathrm{eV}$；费米球与态密度由 $n$ 和 $m_e$ 决定。 $\square$

在 $T>0$ 时只有费米面附近约 $k_BT$ 内的电子被热激发。低温电子热容（单位体积）为 $C_e=\frac{\pi^2}{3}g(E_F)k_B^2T=\frac{\pi^2}{2}nk_BT/T_F$；电导率 $\sigma=ne^2\tau/m_e$，热导率 $\kappa=\frac13C_ev_F^2\tau$（$\tau$ 为弛豫时间，$e$ 为元电荷），于是

$$\frac{\kappa}{\sigma T}=\frac{\pi^2}{3}\left(\frac{k_B}{e}\right)^2\approx2.44\times10^{-8}\ \mathrm{W\,\Omega\,K^{-2}},$$

与实验相符，而把电子当作经典粒子的 Drude 估算为 $(3/2)(k_B/e)^2\approx1.11\times10^{-8}\ \mathrm{W\,\Omega\,K^{-2}}$，偏低约 2.2 倍。自由电子气的色散连续，不能解释能隙；下一节保留周期势。

## 3. 能带理论

自由电子气的色散是连续抛物线，给不出能隙。能带理论保留离子实的周期势：本节先建立单电子近似与布洛赫定理，再用近自由电子近似说明能隙的来源。

!!! abstract "定义 3.1（单电子近似与周期势）"
    在 Born–Oppenheimer 近似下固定离子实，并作单电子平均场近似：每个电子在周期势 $U(\boldsymbol r+\boldsymbol R_{\boldsymbol l})=U(\boldsymbol r)$ 中运动，哈密顿量为 $H=-\hbar^2\nabla^2/(2m_e)+U(\boldsymbol r)$，其中 $U$ 包含离子实势与其他电子的平均场。该近似忽略电子间瞬时关联与相对论效应；自由电子气模型相当于把 $U$ 取为常数。晶体含 $\mathcal N$ 个原胞。

!!! abstract "定理 3.2（布洛赫定理）"
    对满足 $H(\boldsymbol r+\boldsymbol R_{\boldsymbol l})=H(\boldsymbol r)$ 的周期势，在有限晶体周期边界条件下，本征波函数可写为
    
    $$\psi_{\boldsymbol k}(\boldsymbol r)=\mathrm e^{i\boldsymbol k\cdot\boldsymbol r}u_{\boldsymbol k}(\boldsymbol r),\qquad u_{\boldsymbol k}(\boldsymbol r+\boldsymbol R_{\boldsymbol l})=u_{\boldsymbol k}(\boldsymbol r),$$
    
    等价地 $\psi_{\boldsymbol k}(\boldsymbol r+\boldsymbol R_{\boldsymbol l})=\mathrm e^{i\boldsymbol k\cdot\boldsymbol R_{\boldsymbol l}}\psi_{\boldsymbol k}(\boldsymbol r)$；$\boldsymbol k$ 与 $\boldsymbol k+\boldsymbol G_{\boldsymbol h}$ 描述同一状态，通常限制在第一布里渊区。第一布里渊区内 $\boldsymbol k$ 的取值数为原胞数 $\mathcal N$。

??? note "证明"
    **要证**：周期势中本征波函数满足 $\psi_{\boldsymbol k}(\boldsymbol r+\boldsymbol R_{\boldsymbol l})=\mathrm e^{i\boldsymbol k\cdot\boldsymbol R_{\boldsymbol l}}\psi_{\boldsymbol k}(\boldsymbol r)$，且 $\boldsymbol k$ 与 $\boldsymbol k+\boldsymbol G_{\boldsymbol h}$ 等价。
    
    **已知**：（1）$H(\boldsymbol r+\boldsymbol R_{\boldsymbol l})=H(\boldsymbol r)$，平移算符 $\hat T_{\boldsymbol R_{\boldsymbol l}}$ 与 $H$ 对易；（2）晶体在三个基矢方向各有 $N_\alpha$ 个原胞，满足周期边界条件 $\psi(\boldsymbol r+N_\alpha\boldsymbol a_\alpha)=\psi(\boldsymbol r)$，且 $\mathcal N=N_1N_2N_3$；（3）$\boldsymbol b_\alpha\cdot\boldsymbol a_\beta=2\pi\delta_{\alpha\beta}$（定义 1.3）。
    
    **第一步**：选 $H$ 与 $\hat T_{\boldsymbol R_{\boldsymbol l}}$ 的共同本征态，令 $\hat T_{\boldsymbol R_{\boldsymbol l}}\psi=C_{\boldsymbol R_{\boldsymbol l}}\psi$；归一化给出 $|C_{\boldsymbol R_{\boldsymbol l}}|=1$，两次平移复合给出 $C_{\boldsymbol R_{\boldsymbol l}+\boldsymbol R_{\boldsymbol m}}=C_{\boldsymbol R_{\boldsymbol l}}C_{\boldsymbol R_{\boldsymbol m}}$。
    
    **第二步**：对三个基矢方向，$C_{\boldsymbol a_\alpha}^{N_\alpha}=1$，故 $C_{\boldsymbol a_\alpha}=\mathrm e^{2\pi i q_\alpha/N_\alpha}$（$q_\alpha$ 为整数）。定义 $\boldsymbol k=\sum_\alpha(q_\alpha/N_\alpha)\boldsymbol b_\alpha$，由 $\boldsymbol b_\alpha\cdot\boldsymbol a_\beta=2\pi\delta_{\alpha\beta}$ 得 $C_{\boldsymbol R_{\boldsymbol l}}=\mathrm e^{i\boldsymbol k\cdot\boldsymbol R_{\boldsymbol l}}$。
    
    **第三步**：于是 $\psi_{\boldsymbol k}(\boldsymbol r+\boldsymbol R_{\boldsymbol l})=\mathrm e^{i\boldsymbol k\cdot\boldsymbol R_{\boldsymbol l}}\psi_{\boldsymbol k}(\boldsymbol r)$；令 $u_{\boldsymbol k}(\boldsymbol r)=\mathrm e^{-i\boldsymbol k\cdot\boldsymbol r}\psi_{\boldsymbol k}(\boldsymbol r)$，代入得 $u_{\boldsymbol k}(\boldsymbol r+\boldsymbol R_{\boldsymbol l})=u_{\boldsymbol k}(\boldsymbol r)$。
    
    **第四步**：对任意倒格矢 $\boldsymbol G_{\boldsymbol h}$ 有 $\boldsymbol G_{\boldsymbol h}\cdot\boldsymbol R_{\boldsymbol l}\in2\pi\mathbb Z$，故 $\mathrm e^{i(\boldsymbol k+\boldsymbol G_{\boldsymbol h})\cdot\boldsymbol R_{\boldsymbol l}}=\mathrm e^{i\boldsymbol k\cdot\boldsymbol R_{\boldsymbol l}}$，两者给出同一平移本征值，可将 $\boldsymbol k$ 限制在第一布里渊区。
    
    **结论**：布洛赫定理成立；第一布里渊区内 $\boldsymbol k$ 的取值数为 $\mathcal N$，与原胞数相同。 $\square$

!!! abstract "定理 3.3（能隙的起源）"
    近自由电子近似把周期势中除平均势外的部分 $\Delta U(\boldsymbol r)=\sum_{\boldsymbol G}U_{\boldsymbol G}\mathrm e^{i\boldsymbol G\cdot\boldsymbol r}$ 作为微扰，零级态为平面波 $E_0(\boldsymbol k)=\hbar^2k^2/(2m_e)$，$\boldsymbol G$ 取倒格矢。在布里渊区边界 $E_0(\boldsymbol k)=E_0(\boldsymbol k+\boldsymbol G)$ 处两平面波简并，简并微扰给出
    
    $$E_{\pm}(\boldsymbol k)=\frac12\left[E_0(\boldsymbol k)+E_0(\boldsymbol k+\boldsymbol G)\pm\sqrt{(E_0(\boldsymbol k)-E_0(\boldsymbol k+\boldsymbol G))^2+4|U_{\boldsymbol G}|^2}\right],$$
    
    能隙 $E_g=E_+-E_-=2|U_{\boldsymbol G}|$。

??? note "推导"
    **要证**：简并微扰给出 $E_\pm$ 与能隙 $E_g=2|U_{\boldsymbol G}|$。
    
    **已知**：（1）定义 3.1 的周期势，$\Delta U(\boldsymbol r)=\sum_{\boldsymbol G}U_{\boldsymbol G}\mathrm e^{i\boldsymbol G\cdot\boldsymbol r}$；（2）$E_0(\boldsymbol k)=\hbar^2k^2/(2m_e)$；（3）布里渊区边界 $E_0(\boldsymbol k)=E_0(\boldsymbol k+\boldsymbol G)$ 处两态简并；（4）平面波矩阵元 $\langle\boldsymbol k+\boldsymbol G|\Delta U|\boldsymbol k\rangle=U_{\boldsymbol G}$。
    
    **第一步**：在 $\{|\boldsymbol k\rangle,|\boldsymbol k+\boldsymbol G\rangle\}$ 基底上写出哈密顿矩阵
    
    $$\begin{pmatrix}E_0(\boldsymbol k)&U_{\boldsymbol G}\\ U_{\boldsymbol G}^*&E_0(\boldsymbol k+\boldsymbol G)\end{pmatrix}.$$
    
    **第二步**：对角化该 $2\times2$ 矩阵，得 $E_{\pm}(\boldsymbol k)=\frac12[E_0(\boldsymbol k)+E_0(\boldsymbol k+\boldsymbol G)\pm\sqrt{(E_0(\boldsymbol k)-E_0(\boldsymbol k+\boldsymbol G))^2+4|U_{\boldsymbol G}|^2}]$。
    
    **第三步**：在边界 $E_0(\boldsymbol k)=E_0(\boldsymbol k+\boldsymbol G)$，故 $E_{\pm}=E_0\pm|U_{\boldsymbol G}|$，$E_g=2|U_{\boldsymbol G}|$；两个驻波 $\cos(\boldsymbol G\cdot\boldsymbol r/2)$ 与 $\sin(\boldsymbol G\cdot\boldsymbol r/2)$ 的电荷密度分别集中在离子实附近与间隙，势能不同，这正是能隙的物理起源。
    
    **结论**：能隙来自周期势在布里渊区边界对简并平面波的耦合，$E_g\propto|U_{\boldsymbol G}|$；$U_{\boldsymbol G}\to0$ 时回到自由电子气。 $\square$

近自由电子近似在弱周期势下有效；强周期势下应从孤立原子轨道出发（紧束缚近似），能带宽度由轨道交叠决定。

!!! abstract "定义 3.4（有效质量）"
    布洛赫电子的群速度与准动量（$\hbar\boldsymbol k$）满足 $\boldsymbol v_\nu(\boldsymbol k)=\frac1\hbar\nabla_{\boldsymbol k}E_\nu(\boldsymbol k)$、$\hbar\dot{\boldsymbol k}=\boldsymbol F$，$\boldsymbol F$ 为外力，$E_\nu(\boldsymbol k)$ 为第 $\nu$ 条能带。倒有效质量张量为
    
    $$\left[\frac1{m^*}\right]_{ij}=\frac{1}{\hbar^2}\frac{\partial^2E_\nu(\boldsymbol k)}{\partial k_i\partial k_j}.$$
    
    $m^*$ 由能带曲率 $E_\nu(\boldsymbol k)$ 决定，**不是电子的真实质量**；能带底附近 $m^*>0$，能带顶附近 $m^*<0$；满带顶附近缺失一个电子等效为带正电、有效质量 $m_h^*=|m^*|$ 的空穴。

!!! abstract "命题 3.5（能带填充与导电性判据）"
    若能带被部分填充（或价带与导带重叠），费米面附近有大量空态，材料为金属；若价带全满、导带全空且有能隙，则 $T=0$ 时不导电；$E_g$ 约 $1\ \mathrm{eV}$ 为半导体，大于约 $2\sim3\ \mathrm{eV}$ 为绝缘体。即使每原胞价电子数为偶数，若价带与导带重叠（如 Be、Mg），仍表现为金属。

??? note "推导"
    **要证**：能带填充情况决定 $T=0$ 时是否导电。
    
    **已知**：（1）满带中所有 $\boldsymbol k$ 态被占据，总电流为零；（2）外场使电子分布沿能带移动，只有费米面附近的空态产生净电流；（3）部分填充或价带与导带重叠时，费米面附近存在空态；有能隙且价带全满时，$T=0$ 无空态可利用。
    
    **第一步**：对满带，电子占据全部 $\boldsymbol k$ 态；$\boldsymbol k$ 与 $-\boldsymbol k$ 的群速度相反，成对抵消，故无净电流。
    
    **第二步**：对部分填充带，外场使费米面附近电子跃迁到空态，产生净电流，故为金属；价带与导带重叠时同样有部分填充的能带。
    
    **第三步**：若价带全满、导带全空且 $E_g>0$，$T=0$ 时无空态可跃迁，电导为零；有限温度下只有 $k_BT$ 范围内的电子能被热激发，热激发概率随 $E_g/(k_BT)$ 指数减小，$E_g$ 越大越接近绝缘体。
    
    **结论**：部分填充或带重叠给出金属；满带与空带之间有能隙给出半导体或绝缘体，界限取决于 $E_g$ 与 $T$。 $\square$

硅的光吸收边与电导温度依赖都显示约 $1.1\ \mathrm{eV}$ 的能隙，而金属没有这样的吸收边。

## 4. 半导体

半导体能隙较窄（$E_g$ 约 $0.5\sim3\ \mathrm{eV}$），热激发与掺杂都能显著改变载流子浓度和电导率。本节定义本征与杂质半导体，导出非简并载流子浓度与质量作用定律，并与硅的数据对照。

!!! abstract "定义 4.1（本征半导体与杂质半导体）"
    纯净、无杂质与缺陷的半导体为本征半导体；记电子、空穴浓度分别为 $n$、$p$，本征时导带电子与价带空穴成对产生，$n=p$。记导带底为 $E_c$、价带顶为 $E_v$，能隙 $E_g=E_c-E_v$。掺入五价施主（如 P、As、Sb）时，多余电子在导带底下方形成施主能级，其与导带底的能量差为施主电离能 $E_d$，电子易电离进入导带，成为 N 型半导体，施主浓度记为 $N_D$；掺入三价受主（如 B、Al、In）时，价带顶上方形成受主能级，价带电子被俘获而产生空穴，成为 P 型半导体，受主浓度记为 $N_A$。

用类氢模型（把电子质量换成导带底有效质量 $m^*$、库仑作用除以相对介电常数 $\varepsilon_r$）估算，施主电离能与轨道半径为 $E_d=\frac{m^*}{m_e}\frac{1}{\varepsilon_r^2}\times13.6\ \mathrm{eV}$、$r_d=\varepsilon_r\frac{m_e}{m^*}a_0$（$a_0=0.0529\ \mathrm{nm}$ 为玻尔半径，$13.6\ \mathrm{eV}$ 为氢原子基态结合能）。硅的 $\varepsilon_r\approx11.7$、$m^*\approx0.2m_e$ 给出 $E_d\approx0.02\ \mathrm{eV}$、$r_d\approx3\ \mathrm{nm}$，故室温下施主几乎全部电离。

!!! abstract "定理 4.2（本征载流子浓度与质量作用定律）"
    非简并（$E_c-\mu\gg k_BT$、$\mu-E_v\gg k_BT$）时，导带电子与价带空穴浓度为 $n=N_c\mathrm e^{-(E_c-\mu)/(k_BT)}$、$p=N_v\mathrm e^{-(\mu-E_v)/(k_BT)}$，其中 $N_c=2(2\pi m_c^*k_BT/h^2)^{3/2}$、$N_v=2(2\pi m_v^*k_BT/h^2)^{3/2}$ 为导带、价带有效态密度，$m_c^*$、$m_v^*$ 为电子、空穴的态密度有效质量。记本征半导体的载流子浓度为 $n_i$（$n=p=n_i$）；则 $np=n_i^2$ 对任一非简并平衡态成立，且
    
    $$n_i=\sqrt{N_cN_v}\,\mathrm e^{-E_g/(2k_BT)}.$$

??? note "推导"
    **要证**：$n$、$p$ 的表达式，$np=n_i^2$ 与 $n_i=\sqrt{N_cN_v}\mathrm e^{-E_g/(2k_BT)}$。
    
    **已知**：（1）导带底附近态密度 $g_c(E)=\frac{4\pi(2m_c^*)^{3/2}}{h^3}\sqrt{E-E_c}$（$E\ge E_c$）；（2）价带顶附近 $g_v(E)=\frac{4\pi(2m_v^*)^{3/2}}{h^3}\sqrt{E_v-E}$（$E\le E_v$）；（3）定义 2.1 的 $f(E)$ 在非简并条件下满足 $f(E)\approx\mathrm e^{-(E-\mu)/(k_BT)}$（$E\ge E_c$）与 $1-f(E)\approx\mathrm e^{-(\mu-E)/(k_BT)}$（$E\le E_v$）。
    
    **第一步**：$n=\int_{E_c}^{\infty}f(E)g_c(E)\mathrm dE$；令 $x=(E-E_c)/(k_BT)$，利用 $\int_0^\infty\sqrt x\,\mathrm e^{-x}\mathrm dx=\sqrt\pi/2$，得 $n=N_c\mathrm e^{-(E_c-\mu)/(k_BT)}$、$N_c=2(2\pi m_c^*k_BT/h^2)^{3/2}$。
    
    **第二步**：同理 $p=\int_{-\infty}^{E_v}[1-f(E)]g_v(E)\mathrm dE=N_v\mathrm e^{-(\mu-E_v)/(k_BT)}$、$N_v=2(2\pi m_v^*k_BT/h^2)^{3/2}$。
    
    **第三步**：两式相乘得 $np=N_cN_v\mathrm e^{-(E_c-E_v)/(k_BT)}=N_cN_v\mathrm e^{-E_g/(k_BT)}$，与 $\mu$ 无关；本征时 $n=p=n_i$，故 $n_i=\sqrt{N_cN_v}\mathrm e^{-E_g/(2k_BT)}$，从而 $np=n_i^2$。
    
    **结论**：$n_i$ 随温度升高指数增大、随能隙增大指数减小；$np=n_i^2$ 只依赖于温度与材料，是非简并平衡态的质量作用定律。 $\square$

硅在 $300\ \mathrm{K}$ 时 $E_g\approx1.1\ \mathrm{eV}$、$n_i\approx1.0\times10^{10}\ \mathrm{cm^{-3}}$，与上式的指数依赖一致；掺杂后多子浓度由掺杂决定，少子由 $np=n_i^2$ 压低。

## 5. PN 结

把 P 型与 N 型半导体在同一单晶上形成结，界面两侧载流子浓度差引起扩散，留下电离杂质，形成由 N 区指向 P 区的内建电场与耗尽层。热平衡时扩散与漂移相抵、费米能级拉平；外加偏压改变势垒高度，产生单向导电。

!!! abstract "定义 5.1（耗尽层与内建电势）"
    PN 结界面附近可动载流子耗尽、只留下电离施主与受主离子的区域称为耗尽层。平衡时 N 区相对 P 区的电势差记为 $V_D$，称为内建电势，相应电子势垒高度为 $eV_D$，电场由 N 区指向 P 区。

!!! abstract "定理 5.2（内建电势与掺杂、能隙的关系）"
    记下标 n、p 分别表示 N 区、P 区，0 表示热平衡；在耗尽层近似、杂质全部电离、两侧非简并且 $N_A,N_D\gg n_i$ 的条件下，$n_{n0}\approx N_D$、$p_{p0}\approx N_A$，内建电势为
    
    $$V_D=\frac{k_BT}{e}\ln\frac{N_AN_D}{n_i^2}=\frac{E_g}{e}+\frac{k_BT}{e}\ln\frac{N_AN_D}{N_cN_v}.$$
    
    可见 $V_D$ 由掺杂浓度与 $E_g$ 共同决定。

??? note "推导"
    **要证**：$V_D=\frac{k_BT}{e}\ln\frac{N_AN_D}{n_i^2}=\frac{E_g}{e}+\frac{k_BT}{e}\ln\frac{N_AN_D}{N_cN_v}$。
    
    **已知**：（1）耗尽层近似下 $n_{n0}\approx N_D$、$p_{p0}\approx N_A$，且 $N_A,N_D\gg n_i$；（2）定理 4.2：$np=n_i^2$，$n_i^2=N_cN_v\mathrm e^{-E_g/(k_BT)}$；（3）平衡时费米能级（化学势）在全结为常量，P 区少子浓度 $n_{p0}=n_i^2/N_A$。
    
    **第一步**：由 $p_{p0}=N_A$ 与 $n_{p0}=n_i^2/N_A$，得 $n_{n0}/n_{p0}=N_D/(n_i^2/N_A)=N_AN_D/n_i^2$。
    
    **第二步**：平衡时 N 区电子势能比 P 区低 $eV_D$，电子浓度按玻尔兹曼因子增大，故 $n_{n0}/n_{p0}=\mathrm e^{eV_D/(k_BT)}$。
    
    **第三步**：取对数得 $eV_D=k_BT\ln(N_AN_D/n_i^2)$，即 $V_D=\frac{k_BT}{e}\ln(N_AN_D/n_i^2)$；代入 $n_i^2=N_cN_v\mathrm e^{-E_g/(k_BT)}$ 得 $V_D=\frac{E_g}{e}+\frac{k_BT}{e}\ln\frac{N_AN_D}{N_cN_v}$。
    
    **结论**：$V_D$ 由掺杂浓度与 $E_g$ 共同决定；固定 $T$ 与 $N_c,N_v$ 时，掺杂越高或能隙越大，$V_D$ 越大。 $\square$

!!! abstract "命题 5.3（理想 PN 结的电流–电压关系）"
    记反向饱和电流为 $I_0$、外加电压为 $V$（正向为正）。在耗尽层近似、小注入（少子浓度远小于多子）、忽略耗尽层内复合且少子扩散长度恒定的条件下，PN 结的电流为
    
    $$I=I_0\left(\mathrm e^{eV/(k_BT)}-1\right),$$
    

??? note "推导"
    **要证**：理想 PN 结的电流–电压关系为 $I=I_0(\mathrm e^{eV/(k_BT)}-1)$。
    
    **已知**：（1）耗尽层近似、小注入、耗尽层内复合可忽略；（2）平衡时边界少子浓度 $n_{p0}=n_i^2/N_A$；（3）加偏压 $V$ 后势垒高度变为 $e(V_D-V)$，边界少子浓度按玻尔兹曼因子变为 $n_p(0)=n_{p0}\mathrm e^{eV/(k_BT)}$；（4）少子扩散电流与边界少子浓度成正比，扩散长度与扩散系数视为常量。
    
    **第一步**：扩散电流由注入的少子梯度决定，正比于 $n_p(0)$ 超出平衡值的部分；平衡时扩散与漂移相抵，净电流为零。
    
    **第二步**：由已知（3），超出平衡的少子浓度正比于 $\mathrm e^{eV/(k_BT)}-1$，故 $I=I_0(\mathrm e^{eV/(k_BT)}-1)$，$I_0$ 正比于平衡少子浓度。
    
    **第三步**：$V<0$ 时 $\mathrm e^{eV/(k_BT)}\to0$，$I\to-I_0$，对应反向饱和电流；$V=0$ 时 $I=0$。
    
    **结论**：理想 PN 结具有单向导电性；实际器件的击穿、复合与串联电阻使该式只在中等偏压范围成立。 $\square$

反向电压超过击穿电压时电流急剧增大；正向偏压下多子扩散形成大电流，实测二极管的单向导电与这一图像一致。

## 例题

!!! example "例 6.1（铜的费米能）"
    已知铜的传导电子密度 $n=8.49\times10^{28}\ \mathrm{m^{-3}}$，求 $0\ \mathrm{K}$ 下的费米能、费米速度和费米温度。

??? note "解答"
    取 $\hbar=1.055\times10^{-34}\ \mathrm{J\,s}$、$m_e=9.11\times10^{-31}\ \mathrm{kg}$、$k_B=1.381\times10^{-23}\ \mathrm{J/K}$。由 $k_F=(3\pi^2n)^{1/3}=1.36\times10^{10}\ \mathrm{m^{-1}}$，得 $E_F=\hbar^2k_F^2/(2m_e)=1.13\times10^{-18}\ \mathrm{J}\approx7.0\ \mathrm{eV}$，$v_F=\hbar k_F/m_e\approx1.6\times10^6\ \mathrm{m/s}$，$T_F=E_F/k_B\approx8.2\times10^4\ \mathrm{K}$。

!!! example "例 6.2（硅 PN 结的内建电势）"
    硅 PN 结在 $300\ \mathrm{K}$ 时 $N_A=1\times10^{17}\ \mathrm{cm^{-3}}$、$N_D=1\times10^{16}\ \mathrm{cm^{-3}}$，$N_c=2.8\times10^{19}\ \mathrm{cm^{-3}}$、$N_v=1.0\times10^{19}\ \mathrm{cm^{-3}}$、$E_g=1.1\ \mathrm{eV}$。求内建电势，并指出能隙项与掺杂项的贡献。

??? note "解答"
    在 $300\ \mathrm{K}$ 时 $k_BT/e=0.0259\ \mathrm{V}$。由定理 5.2，$V_D=\frac{E_g}{e}+\frac{k_BT}{e}\ln\frac{N_AN_D}{N_cN_v}$。取 $E_g/e=1.1\ \mathrm{V}$，$N_AN_D/(N_cN_v)=10^{33}/(2.8\times10^{38})=3.57\times10^{-6}$，$\ln(3.57\times10^{-6})=-12.54$，故 $V_D=1.1+0.0259\times(-12.54)\approx0.78\ \mathrm{V}$。其中能隙项为 $1.1\ \mathrm{V}$，掺杂项为 $-0.32\ \mathrm{V}$；与硅二极管约 $0.7\ \mathrm{V}$ 的开启电压同量级。

## 习题

1. 证明体心立方格子（晶格常数为 $a$）的倒格子是面心立方，并写出倒格子原胞体积与正格子原胞体积之比。
2. 某半导体材料在 $300\ \mathrm{K}$ 时 $E_g=1.1\ \mathrm{eV}$、$N_c=2.8\times10^{19}\ \mathrm{cm^{-3}}$、$N_v=1.0\times10^{19}\ \mathrm{cm^{-3}}$，求本征载流子浓度 $n_i$；若掺入 $N_D=1\times10^{16}\ \mathrm{cm^{-3}}$ 的施主且全部电离，求 $p$。

??? note "习题答案"
    **1.** 体心立方原胞基矢可取 $\boldsymbol a_1=\frac a2(1,-1,1)$、$\boldsymbol a_2=\frac a2(1,1,-1)$、$\boldsymbol a_3=\frac a2(-1,1,1)$，$\Omega=a^3/2$。由 $\boldsymbol b_1=2\pi(\boldsymbol a_2\times\boldsymbol a_3)/\Omega$ 等算得 $\boldsymbol b_1=\frac{2\pi}{a}(1,0,1)$、$\boldsymbol b_2=\frac{2\pi}{a}(1,1,0)$、$\boldsymbol b_3=\frac{2\pi}{a}(0,1,1)$，正好是面心立方的一组基矢；$\Omega^*=(2\pi)^3/\Omega=2(2\pi)^3/a^3$，故 $\Omega^*/\Omega=4(2\pi)^3/a^6$。
    
    **2.** $n_i=\sqrt{N_cN_v}\mathrm e^{-E_g/(2k_BT)}\approx1.67\times10^{19}\times\mathrm e^{-21.24}\approx1.0\times10^{10}\ \mathrm{cm^{-3}}$；$p=n_i^2/N_D\approx1.0\times10^4\ \mathrm{cm^{-3}}$。

## 相关页面

- 先修：[氢原子与角动量](../quantum/hydrogen.md)：类氢施主模型与有效质量估计。
- 相关：[X 射线谱与 Moseley 定律](x-rays.md)：X 射线衍射与结构因子；[量子论的起源：黑体辐射、光电效应与原子模型](../quantum/origins.md)：原子能级与旧量子论背景；[热力学定律与循环](../thermal/thermodynamics-laws.md)：热容与热力学极限。
- 本区：[原子模型的发展](atomic-models.md)（原子轨道与电子结构）、[原子核物理](nuclear-physics.md)（核与凝聚态的尺度对照）。
