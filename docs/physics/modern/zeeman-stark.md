# Zeeman 效应与 Stark 效应

钠的 D 双线在弱磁场中分别分裂为 4 条和 6 条，氢原子 $n=2$ 能级在电场中出现正比于场强的三条分裂；这类外场分裂来自原子磁矩或电偶极矩与外场的耦合。本页由原子总磁矩与 Landé $g$ 因子出发，依次讨论弱场与强场 Zeeman 效应、谱线偏振、线性与二次 Stark 效应，以及磁共振与原子频标如何利用这些能级。本页只讨论原子在磁场、电场中的能级分裂与相关谱线规律，以及磁共振与原子频标的应用；精细结构的自旋–轨道耦合机制和多电子原子的谱项构造不在本页展开。

!!! tip "前置与后续"
    前置：[电子自旋与原子能级的精细结构](fine-structure.md)（自旋–轨道耦合、Landé $g$ 因子与精细结构裂距）、[氢原子与角动量](../quantum/hydrogen.md)（类氢能级、$l$ 简并与球谐函数）、[角动量相加与 Clebsch–Gordan 系数](../qm/angular-momentum-coupling.md)（$LS$ 耦合与总角动量）。
    后续：[定态微扰与散射](../qm/perturbation-scattering.md)（简并微扰）、[电磁辐射：推迟势、多极辐射与辐射反作用](../electromagnetism/radiation.md)（偶极辐射与偏振）、[量子技术：通信、计算与测量](../quantum/quantum-tech.md)（原子频标与精密测量）。

## 1. 原子磁矩与 Landé g 因子

电子的轨道运动与自旋都携带磁矩，但旋磁比不同：轨道 $g$ 因子 $g_l=1$，自旋 $g$ 因子 $g_s\approx2$。因此原子的总磁矩一般不与总角动量共线，光谱的磁分裂必须用沿总角动量方向的有效磁矩描述。

!!! abstract "定义 1.1（原子总磁矩）"
    电子的轨道磁矩与自旋磁矩为

    $$\boldsymbol\mu_L=-g_l\frac{\mu_B}{\hbar}\boldsymbol L,\qquad \boldsymbol\mu_S=-g_s\frac{\mu_B}{\hbar}\boldsymbol S,\qquad g_l=1,\quad g_s\approx2,$$

    其中玻尔磁子为 $\mu_B=e\hbar/(2m_e)=9.274\times10^{-24}\ \mathrm{J\,T^{-1}}=5.788\times10^{-5}\ \mathrm{eV\,T^{-1}}$。原子中电子壳层的总磁矩为

    $$\boldsymbol\mu=\boldsymbol\mu_L+\boldsymbol\mu_S=-\frac{\mu_B}{\hbar}\left(\boldsymbol L+g_s\boldsymbol S\right)\approx-\frac{\mu_B}{\hbar}\left(\boldsymbol L+2\boldsymbol S\right),$$

    核磁矩比电子磁矩小约三个数量级，讨论电子壳层时忽略。因为 $g_s\ne1$，$\boldsymbol\mu$ 与总角动量 $\boldsymbol J=\boldsymbol L+\boldsymbol S$ 不共线；弱磁场下 $\boldsymbol J$ 守恒而 $\boldsymbol L,\boldsymbol S$ 绕 $\boldsymbol J$ 进动，垂直分量平均为零，有效磁矩取沿 $\boldsymbol J$ 的投影

    $$\boldsymbol\mu_J=\frac{\boldsymbol\mu\cdot\boldsymbol J}{J^2}\boldsymbol J.$$

!!! abstract "定理 1.2（Landé g 因子）"
    在弱磁场中（磁能 $\mu_BB$ 远小于自旋–轨道裂距），原子先由 $L,S$ 耦合成 $J$，再与外场作用，$J$ 与 $m_J$ 仍是好量子数。取 $g_s=2$（忽略电子反常磁矩），量子数为 $L,S,J$ 的能级具有有效磁矩

    $$\boldsymbol\mu_J=-g_J\frac{\mu_B}{\hbar}\boldsymbol J,\qquad g_J=1+\frac{J(J+1)+S(S+1)-L(L+1)}{2J(J+1)},$$

    其中 $g_J$ 称为 **Landé g 因子**（$J\ne0$）。于是 $\mu_{Jz}=-g_Jm_J\mu_B$，$m_J=-J,-J+1,\dots,J$。磁场增强到破坏 $LS$ 耦合时，$J$ 不再是好量子数，此式失效。

??? note "推导"
    **要证**：$\boldsymbol\mu$ 沿 $\boldsymbol J$ 的投影等于 $-g_J\mu_B\boldsymbol J/\hbar$，且 $g_J$ 由上式给出。

    **已知**：(1) 定义 1.1 中 $\boldsymbol\mu=-\frac{\mu_B}{\hbar}(\boldsymbol L+2\boldsymbol S)$，$\boldsymbol J=\boldsymbol L+\boldsymbol S$；(2) 弱场下 $J,J_z$ 守恒，$\boldsymbol L,\boldsymbol S$ 绕 $\boldsymbol J$ 进动，$\boldsymbol\mu$ 的垂直分量平均为零；(3) 角动量本征值 $J^2=J(J+1)\hbar^2$，$L^2=L(L+1)\hbar^2$，$S^2=S(S+1)\hbar^2$。

    **第一步（算点积）**：只需算 $\boldsymbol\mu\cdot\boldsymbol J$。利用 $\boldsymbol L\cdot\boldsymbol J=\frac12(J^2+L^2-S^2)$、$\boldsymbol S\cdot\boldsymbol J=\frac12(J^2+S^2-L^2)$，得

    $$\boldsymbol\mu\cdot\boldsymbol J=-\frac{\mu_B}{2\hbar}\left(3J^2+S^2-L^2\right).$$

    **第二步（代本征值）**：代入角动量平方的本征值后除以 $J^2$，

    $$\frac{\boldsymbol\mu\cdot\boldsymbol J}{J^2}=-\frac{\mu_B}{\hbar}\cdot\frac{3J(J+1)+S(S+1)-L(L+1)}{2J(J+1)}\equiv -g_J\frac{\mu_B}{\hbar}.$$

    把分子写成 $2J(J+1)+[J(J+1)+S(S+1)-L(L+1)]$，即得 $g_J$ 的表达式。

    **第三步（取 z 分量）**：由 $\boldsymbol\mu_J=(\boldsymbol\mu\cdot\boldsymbol J/J^2)\boldsymbol J$ 及 $J_z$ 的本征值 $m_J\hbar$，得 $\mu_{Jz}=-g_Jm_J\mu_B$。

    **结论**：有效磁矩沿 $\boldsymbol J$ 的投影为 $-g_J\mu_B\boldsymbol J/\hbar$，其系数由 $J,L,S$ 决定。$\square$

常用值：$^2S_{1/2}$ 的 $g_J=2$，$^2P_{1/2}$ 的 $g_J=2/3$，$^2P_{3/2}$ 的 $g_J=4/3$；$S=0$ 的单态 $g_J=1$，$L=0$ 的态 $g_J=2$。这些值只依赖 $L,S,J$，不依赖具体原子。

## 2. 弱场 Zeeman 效应

没有外场时，同一 $J$ 的 $2J+1$ 个 $m_J$ 子能级简并。加上弱磁场后，原子先由 $L,S$ 耦合成 $J$，再通过有效磁矩与外场作用，简并被打破，能移正比于 $B$ 且等间隔。

!!! abstract "定理 2.1（弱场 Zeeman 能移）"
    外磁场 $\boldsymbol B=B\hat{\boldsymbol z}$ 远弱于原子内部的自旋–轨道耦合（$\mu_BB$ 远小于精细结构裂距）时，能级 $E_J$ 分裂为 $2J+1$ 条：

    $$E'_J=E_J+m_Jg_J\mu_BB,\qquad m_J=-J,-J+1,\dots,J.$$

    相邻子能级间隔为 $g_J\mu_BB$，$m_J>0$ 的能级上升、$m_J<0$ 的能级下降。从高能级 $(J_2,m_{J_2})$ 到低能级 $(J_1,m_{J_1})$ 的发射谱线满足

    $$h\nu=h\nu_0+\left(m_{J_2}g_{J_2}-m_{J_1}g_{J_1}\right)\mu_BB,$$

    其中 $h\nu_0$ 为无外场时的跃迁能量。用波数 $\tilde\nu=\nu/c$ 表示为

    $$\tilde\nu=\tilde\nu_0+\left(m_{J_2}g_{J_2}-m_{J_1}g_{J_1}\right)\mathcal L,\qquad \mathcal L=\frac{\mu_BB}{hc}=\frac{eB}{4\pi m_ec}=0.4669\frac{B}{\mathrm T}\ \mathrm{cm^{-1}},$$

    其中 $\mathcal L$ 称为**洛伦兹单位**，$B=1\ \mathrm T$ 时约为 $0.467\ \mathrm{cm^{-1}}$。

??? note "推导"
    **要证**：子能级移动为 $m_Jg_J\mu_BB$，谱线波数的相对位移由初末能级的 $m_Jg_J$ 差给出。

    **已知**：(1) 定理 1.2 的有效磁矩 $\boldsymbol\mu_J=-g_J\mu_B\boldsymbol J/\hbar$；(2) $J_z$ 的本征值为 $m_J\hbar$；(3) 外场沿 $z$ 轴，$\boldsymbol B=B\hat{\boldsymbol z}$；(4) 弱场下 $J,m_J$ 仍是好量子数，发射光子能量等于上下能级之差。

    **第一步（算能移）**：微扰 $H'=-\boldsymbol\mu_J\cdot\boldsymbol B=-\mu_{Jz}B$。代入 $\mu_{Jz}=-g_Jm_J\mu_B$，

    $$E'_J=E_J-\mu_{Jz}B=E_J+m_Jg_J\mu_BB.$$

    同一 $J$ 内相邻 $m_J$ 的能移差为 $g_J\mu_BB$，$2J+1$ 个子能级全部出现。

    **第二步（算谱线）**：$h\nu=E'_{J_2}-E'_{J_1}=h\nu_0+(m_{J_2}g_{J_2}-m_{J_1}g_{J_1})\mu_BB$，两边除以 $hc$ 并代入 $\mathcal L=\mu_BB/(hc)$，即得波数公式。

    **第三步（单位换算）**：由 $\mu_B/(hc)=46.69\ \mathrm{m^{-1}\,T^{-1}}$ 得 $\mathcal L=46.69\times10^{-2}(B/\mathrm T)\ \mathrm{cm^{-1}}=0.4669(B/\mathrm T)\ \mathrm{cm^{-1}}$。

    **结论**：能级按 $m_J$ 等间隔分裂，谱线位移由 $(m_{J_2}g_{J_2}-m_{J_1}g_{J_1})\mathcal L$ 决定。$\square$

电偶极跃迁的选择定则为 $\Delta J=0,\pm1$（$J=0\leftrightarrow J=0$ 禁戒）与 $\Delta m_J=0,\pm1$，其余量子数的变化由通常的偶极规则约束。上下能级的 $g_J$ 相同且等于 1 时（如 $S=0$ 的单态间跃迁），$\Delta m_J$ 只能取 $0,\pm1$，谱线分解为 $\tilde\nu_0$ 与 $\tilde\nu_0\pm\mathcal L$ 三条，称为**正常 Zeeman 效应**。多数能级的 $g_J$ 随 $L,S,J$ 而异，允许的 $m_Jg_J$ 差可多于三个值，谱线多于三条，历史上称为**反常 Zeeman 效应**；引入电子自旋后，反常情形才是普遍情形，正常三重线只是 $S=0$ 等 $g_J=1$ 情况的特例。钠的 $D_1$ 线与 $D_2$ 线在弱场中分别分裂为 4 条和 6 条，正是上下能级 $g_J$ 不同的结果。

## 3. 谱线的偏振与观察方向

Zeeman 分裂的各成分不仅频率不同，偏振也不同。取磁场沿 $z$ 轴，电偶极算符可分成球分量：$D_0$ 只连接 $\Delta m_J=0$，$D_{\pm1}$ 只连接 $\Delta m_J=\pm1$，分别对应沿 $z$ 与在 $xy$ 平面内振荡的偶极。由此，辐射电矢量相对磁场和视线的方向决定了可见成分。

!!! abstract "命题 3.1（Zeeman 谱线的偏振）"
    对 $\Delta m_J=0$ 的跃迁：垂直于磁场观测时，谱线是电矢量沿磁场方向的线偏振光，记为 $\pi$ 成分；沿磁场方向观测时看不到该成分。对 $\Delta m_J=\pm1$ 的跃迁：垂直于磁场观测时，谱线是电矢量垂直于磁场与视线方向的线偏振光；沿磁场方向观测时，谱线为圆偏振光，$\Delta m_J=+1$ 与 $-1$ 的旋向相反，分别记为 $\sigma^+$ 与 $\sigma^-$。因此横向观测见 $\pi$ 与 $\sigma$，纵向观测只见两条 $\sigma$ 成分。

??? note "推导"
    **要证**：$\pi$ 成分在纵向观测中消失，横向观测为沿场线偏振；$\sigma$ 成分横向为线偏振、纵向为圆偏振。

    **已知**：(1) 电偶极算符的 $D_0$ 分量正比于 $z$，只连接 $\Delta m_J=0$；$D_{\pm1}$ 正比于 $x\pm iy$，只连接 $\Delta m_J=\pm1$；(2) 电磁波是横波，局域偶极辐射的电场偏振由偶极矩垂直于视线的分量决定；(3) 观察方向：横向视线垂直于 $\boldsymbol B$，纵向视线沿 $\boldsymbol B$。

    **第一步（辨认偶极）**：$\pi$ 跃迁的偶极沿 $z$；$\sigma$ 跃迁的偶极在 $xy$ 平面内旋转或沿 $x,y$ 振荡。

    **第二步（横向观测）**：视线沿 $x$ 时，$\pi$ 偶极的辐射电场沿 $z$，是平行于磁场的线偏振；$\sigma$ 偶极在 $xy$ 平面内，其垂直于视线的分量沿 $y$，是垂直于磁场和视线的线偏振。

    **第三步（纵向观测）**：视线沿 $z$ 时，沿 $z$ 振荡的 $\pi$ 偶极在轴线上不辐射，故 $\pi$ 不可见；$xy$ 平面内的 $\sigma$ 偶极给出随时间旋转的电场，即圆偏振，$\Delta m_J=+1$ 与 $-1$ 旋向相反。左右旋的名称取决于迎着场还是顺着场的观测约定。

    **结论**：横向观测出现 $\pi$ 与 $\sigma$，纵向观测只剩两条 $\sigma$ 圆偏振。$\square$

## 4. 强场 Paschen–Back 效应

当外磁场的磁相互作用能远大于自旋–轨道耦合能（$\mu_BB$ 远大于精细结构裂距）时，外场成为主导。此时原子先与 $\boldsymbol B$ 作用，$\boldsymbol L$ 与 $\boldsymbol S$ 不再耦合成 $\boldsymbol J$，而是各自绕磁场进动，$m_L$ 与 $m_S$ 成为好量子数。

!!! abstract "定理 4.1（Paschen–Back 能移）"
    强磁场 $\boldsymbol B=B\hat{\boldsymbol z}$ 中忽略自旋–轨道耦合时，原子能级的磁能移为

    $$\Delta E=\mu_BB\left(m_L+2m_S\right),$$

    其中 $m_L=-L,\dots,L$，$m_S=-S,\dots,S$。电偶极跃迁满足 $\Delta m_S=0$、$\Delta m_L=0,\pm1$，故两能级间的谱线满足

    $$h\nu=h\nu_0+\Delta m_L\,\mu_BB,\qquad \Delta m_L=-1,0,1.$$

    精细结构的多重线合并为间隔相等的三条，称为 **Paschen–Back 效应**。

??? note "推导"
    **要证**：强场能移为 $(m_L+2m_S)\mu_BB$，且允许跃迁只出现 $\Delta m_L=0,\pm1$ 三条谱线。

    **已知**：(1) 强场忽略自旋–轨道耦合，$L_z,S_z$ 与哈密顿量对易，本征值为 $m_L\hbar,m_S\hbar$；(2) 定义 1.1 的 $\boldsymbol\mu=-\frac{\mu_B}{\hbar}(\boldsymbol L+2\boldsymbol S)$；(3) 外场沿 $z$ 轴；(4) 偶极选择定则 $\Delta m_S=0$，$\Delta m_L=0,\pm1$。

    **第一步（算能移）**：$H'=-\boldsymbol\mu\cdot\boldsymbol B=\frac{\mu_BB}{\hbar}(L_z+2S_z)$，代入本征值得

    $$\Delta E=\frac{\mu_BB}{\hbar}(m_L\hbar+2m_S\hbar)=(m_L+2m_S)\mu_BB.$$

    **第二步（算谱线）**：两能级之差中的自旋项为 $2(m_{S2}-m_{S1})\mu_BB=0$（因 $\Delta m_S=0$），只剩 $\Delta m_L\mu_BB$。

    **第三步（数条数）**：$\Delta m_L$ 只能取 $0,\pm1$，每个允许值对应相同位移的许多跃迁，故光谱只出现三条等间隔谱线。

    **结论**：强场下 $m_L,m_S$ 各自量子化，光谱回到间隔为 $\mu_BB$ 的正常 Zeeman 三重线。$\square$

弱场与强场是相对于自旋–轨道裂距而言的：当 $\mu_BB$ 与精细结构裂距同量级时，$J$ 与 $m_L,m_S$ 两套量子数都不适用，能级随磁场非线性变化。重原子的精细结构裂距大，需要更强的磁场才进入 Paschen–Back 区。若在强场图像上计入自旋–轨道耦合的一级修正（正比于 $m_Lm_S$），例如钠 $3p\to3s$ 中，$\pi$ 线（两端 $m_L=0$）不动，两条 $\sigma$ 线各再分裂，三条谱线变为五条。

## 5. 电场中的原子：Stark 效应

原子在静电场中也会有能级移动与分裂。取电场 $\boldsymbol E=E\hat{\boldsymbol z}$ 沿 $z$ 轴，原子电偶极算符的 $z$ 分量为 $D_z$，相互作用为 $H'=-D_zE$；对氢原子 $D_z=-ez$，故 $H'=eEz$。对具有确定宇称的态，$\langle D_z\rangle=0$，一阶能移为零；只有简并态之间被 $H'$ 耦合时，才会出现正比于电场强度的一阶（线性）分裂。

!!! abstract "定理 5.1（氢原子线性 Stark 分裂）"
    外电场 $\boldsymbol E=E\hat{\boldsymbol z}$ 沿 $z$ 轴，取核固定近似并忽略精细结构时，氢原子 $n=2$ 的四个态中 $m_l=\pm1$ 的两个态能移为零，$m_l=0$ 的 $|2s\rangle$ 与 $|2p_0\rangle$ 被 $eEz$ 混合，能级分裂为

    $$E=E_{n=2},\qquad E=E_{n=2}\pm3ea_0E,$$

    其中未微扰能级 $E_{n=2}$ 的能移为零且二重简并，$a_0=4\pi\varepsilon_0\hbar^2/(m_ee^2)=0.0529\ \mathrm{nm}$ 为玻尔半径。线性组合 $(|2s\rangle\mp|2p_0\rangle)/\sqrt2$ 具有大小 $3ea_0$ 的固有电偶极矩，能移与 $E$ 成正比，故称**线性 Stark 效应**。一般地，在 $l$ 简并的类氢 $n$ 能级中，线性位移为

    $$\Delta E=\frac32nk\,ea_0E,\qquad k=n_1-n_2,\qquad n_1+n_2+|m_l|+1=n,$$

    其中 $n_1,n_2$ 为非负整数；$n=3$ 因此分裂为 $k=0,\pm1,\pm2$ 五个能级。

??? note "推导"
    **要证**：$n=2$ 的 $m_l=\pm1$ 态能移为 0，$m_l=0$ 的两个态分裂为 $E_{n=2}\pm3ea_0E$。

    **已知**：(1) 忽略精细结构与氢核有限质量（核固定近似）时，$n=2$ 的四个态 $|2s\rangle,|2p_0\rangle,|2p_{\pm1}\rangle$ 简并；(2) 微扰 $H'=eEz$，$z$ 是奇宇称算符和转动的一阶分量，只连接 $\Delta l=\pm1$、$\Delta m_l=0$ 的态；(3) 氢原子波函数 $\psi_{200}=\frac{1}{4\sqrt{2\pi}a_0^{3/2}}(2-\rho)\mathrm e^{-\rho/2}$、$\psi_{210}=\frac{1}{4\sqrt{2\pi}a_0^{3/2}}\rho \mathrm e^{-\rho/2}\cos\theta$，其中 $\rho=r/a_0$。

    **第一步（找出非零矩阵元）**：对角元 $\langle2s|z|2s\rangle$、$\langle2p|z|2p\rangle$ 因 $z$ 的奇宇称而为零；$z$ 与 $m_l$ 无关，故不连接 $m_l=0$ 与 $m_l=\pm1$。唯一可能的耦合是 $\langle2s|eEz|2p_0\rangle$，$|2p_{\pm1}\rangle$ 的能移保持为零。

    **第二步（算积分）**：记 $\rho=r/a_0$，则

    $$\langle2s|z|2p_0\rangle=\frac{a_0}{32\pi}\int_0^\infty(2-\rho)\rho^4\mathrm e^{-\rho}\mathrm{d}\rho\int\cos^2\theta\,\mathrm{d}\Omega.$$

    径向积分 $\int_0^\infty(2\rho^4-\rho^5)\mathrm e^{-\rho}\mathrm{d}\rho=2\cdot4!-5!=-72$，角向积分 $4\pi/3$，故 $\langle2s|z|2p_0\rangle=\frac{a_0}{32\pi}(-72)\frac{4\pi}{3}=-3a_0$。

    **第三步（对角化）**：在 $\{|2s\rangle,|2p_0\rangle\}$ 子空间中，微扰矩阵为

    $$\begin{pmatrix}0 & -3ea_0E\\ -3ea_0E & 0\end{pmatrix},$$

    本征值为 $\pm3ea_0E$，本征矢为 $(|2s\rangle\mp|2p_0\rangle)/\sqrt2$。

    **结论**：$n=2$ 的 $m_l=\pm1$ 态能移为零（二重简并），$m_l=0$ 的两个态分裂为 $E_{n=2}\pm3ea_0E$；一阶本征态因 $l$ 混合而失去确定宇称，具有固有电偶极矩。$\square$

线性 Stark 只适用于有 $l$ 简并的态，即忽略精细结构的氢等少数情形。对氢 $n=2$，线性分裂要能被观察到，需 $3ea_0E$ 大于精细结构裂距（否则精细结构先解除 $l$ 简并），同时 $ea_0E$ 远小于相邻 $n$ 能级间隔（否则不同 $n$ 能级混合）。沿 $z$ 轴的静电场保留轴对称，$m_l$ 仍是好量子数。

!!! abstract "命题 5.2（二次 Stark 能移）"
    外电场沿 $z$ 轴且较弱（能移远小于与邻近能级的间隔）时，非简并态的一阶能移为零，二阶能移为

    $$\Delta E=-\frac12\alpha E^2,\qquad \alpha=2\sum_{n\ne0}\frac{|\langle n|D_z|0\rangle|^2}{E_n-E_0},$$

    与 $E^2$ 成正比，称为**二次 Stark 效应**（平方 Stark 效应），其中 $\alpha$ 为电极化率，$D_z$ 为电偶极算符的 $z$ 分量，$|0\rangle$ 与 $E_0$ 为未微扰的非简并态及其能量，$|n\rangle$ 与 $E_n$ 为其余未微扰态及能量。对基态 $\alpha>0$，能移恒为负；激发态的符号取决于与更低能级的耦合。氢原子基态 $\alpha=\frac92(4\pi\varepsilon_0)a_0^3\approx7.42\times10^{-41}\ \mathrm{C\,m^2\,V^{-1}}$，对应 $\Delta E=-\frac94(4\pi\varepsilon_0)a_0^3E^2$。一般原子的基态没有 $l$ 简并，一阶能移为零，弱电场中的能移由二次效应主导。

??? note "推导"
    **要证**：非简并态的二阶 Stark 能移为 $-\frac12\alpha E^2$，且基态能移为负。

    **已知**：(1) 外电场沿 $z$ 轴，$H'=-D_zE$；(2) $|0\rangle$ 非简并且是宇称本征态，故 $\langle0|D_z|0\rangle=0$；(3) 非简并微扰的二阶能移 $\Delta E^{(2)}=\sum_{n\ne0}\frac{|\langle n|H'|0\rangle|^2}{E_0-E_n}$；(4) 对基态所有 $E_n>E_0$。

    **第一步（一阶项）**：$\Delta E^{(1)}=\langle0|H'|0\rangle=-E\langle0|D_z|0\rangle=0$。

    **第二步（二阶项）**：代入 $H'=-D_zE$，

    $$\Delta E^{(2)}=E^2\sum_{n\ne0}\frac{|\langle n|D_z|0\rangle|^2}{E_0-E_n}.$$

    **第三步（定义极化率）**：对基态 $E_0-E_n<0$，令 $\alpha=2\sum_{n\ne0}\frac{|\langle n|D_z|0\rangle|^2}{E_n-E_0}>0$，即得 $\Delta E^{(2)}=-\frac12\alpha E^2<0$；若 $|0\rangle$ 是激发态，分母可正可负，能移符号不一定为负。

    **结论**：非简并态的二阶 Stark 能移与 $E^2$ 成正比；基态极化率恒正，能移向下。$\square$

## 6. 磁共振与原子频标

弱磁场中相邻磁子能级的间隔为 $g_J\mu_BB$。在垂直于静磁场的方向加上频率合适的电磁波，可在相邻 $m_J$ 之间诱发磁偶极跃迁；这类跃迁不改变 $n,L,S,J$，是电偶极禁戒的，却可由磁偶极辐射驱动，对应微波或射频波段。

!!! abstract "命题 6.1（磁共振条件）"
    弱磁场中，电子磁矩的相邻磁子能级跃迁频率为

    $$\nu=\frac{g_J\mu_BB}{h}=g_J\times13.996\ \mathrm{GHz\,T^{-1}}\times\frac{B}{\mathrm T},$$

    原子核磁矩的对应频率为 $\nu=g_N\mu_NB/h$，其中核磁子 $\mu_N=e\hbar/(2m_p)\approx\mu_B/1836$，$g_N$ 为核的 $g$ 因子。当横向交变场的频率满足上述关系时发生共振吸收，这就是**磁共振**；电子情形称电子顺磁共振（EPR）或电子自旋共振（ESR），原子核情形称核磁共振（NMR）。

??? note "推导"
    **要证**：相邻磁子能级间的共振频率为 $\nu=g_J\mu_BB/h$。

    **已知**：(1) 定理 2.1 的弱场能移 $\Delta E_{m_J}=g_J\mu_BBm_J$；(2) 横向交变场驱动的磁偶极跃迁满足 $\Delta m_J=\pm1$，其余量子数不变；(3) 共振时 $h\nu$ 等于相邻能级差；(4) 核磁子 $\mu_N=e\hbar/(2m_p)$。

    **第一步（能级差）**：相邻 $m_J$ 之间的能量差为

    $$\Delta E=g_J\mu_BB(m_J+1)-g_J\mu_BBm_J=g_J\mu_BB.$$

    **第二步（共振条件）**：令 $h\nu=\Delta E$，得 $\nu=g_J\mu_BB/h=g_J\times13.996\ \mathrm{GHz\,T^{-1}}\times(B/\mathrm T)$。

    **第三步（核磁子情形）**：把 $g_J\mu_B$ 换成 $g_N\mu_N$，同理得 $\nu=g_N\mu_NB/h$；因 $\mu_N\approx\mu_B/1836$，同磁场下 NMR 频率比 ESR 低约三个数量级。

    **结论**：$\nu$ 与 $B$ 成正比，比例系数由能级的磁矩决定；固定频率扫描磁场或固定磁场扫描频率都能测得共振位置。$\square$

由于电子与原子核的 $g$ 因子精确测量都依赖这一关系，磁共振成为精密测量磁矩和局部化学环境的手段。ESR 谱仪常用约 $9$–$10\ \mathrm{GHz}$ 的微波，$g\approx2$ 时对应共振磁场约 $0.32$–$0.36\ \mathrm T$；顺磁中心周围环境引起的谱线分裂提供局部化学与结构信息。NMR 中核外电子屏蔽使有效场变为 $(1-\sigma)B$（$\sigma$ 为屏蔽常数），不同化学环境的谱峰相对参考场 $B_{\mathrm{ref}}$ 的化学位移为 $\delta=(B_{\mathrm{ref}}-B)/B_{\mathrm{ref}}\times10^6\ \mathrm{ppm}$，成为分子结构的指纹。

原子频标把微波或光频锁定在原子跃迁上。$^{133}\mathrm{Cs}$ 基态超精细跃迁频率为 $9\,192\,631\,770\ \mathrm{Hz}$，国际单位制中的秒由它定义。原子频标必须控制 Zeeman 频移（磁屏蔽与共线场补偿）和 Stark 频移（约束阱的电场与黑体辐射），这些修正都建立在本页讨论的外场能移之上。

## 例题

!!! example "例 7.1（钠 D 双线的弱场分裂）"
    $D_1$ 线来自 $^2P_{1/2}\to{}^2S_{1/2}$，$D_2$ 线来自 $^2P_{3/2}\to{}^2S_{1/2}$。求这三个能级的 Landé $g$ 因子，并列出弱磁场中两条谱线的分裂条数与相对位移（以 $\mathcal L$ 为单位）。

??? note "解答"
    取 $S=1/2$，由定理 1.2 的公式：$^2S_{1/2}$（$L=0,J=1/2$）$g_J=2$；$^2P_{1/2}$（$L=1,J=1/2$）$g_J=2/3$；$^2P_{3/2}$（$L=1,J=3/2$）$g_J=4/3$。

    $D_1$ 的允许跃迁给出位移 $(m_{J_2}g_{J_2}-m_{J_1}g_{J_1})\mathcal L=\pm\frac23\mathcal L$（$\Delta m_J=0$，两条 $\pi$ 成分）与 $\pm\frac43\mathcal L$（$\Delta m_J=\pm1$，两条 $\sigma$ 成分），共 4 条。

    $D_2$ 的允许跃迁给出位移 $\pm\frac13\mathcal L,\pm\mathcal L,\pm\frac53\mathcal L$，共 6 条，相邻间隔 $\frac23\mathcal L$。上下能级的角标约定会使所有位移同时反号，但间距不变。

!!! example "例 7.2（氢原子 n=2 的线性 Stark 分裂）"
    氢原子处于 $n=2$ 能级，外加电场 $E=1.0\times10^7\ \mathrm{V\,m^{-1}}$，方向沿 $z$ 轴。忽略精细结构，求分裂的大小（用 $\mathrm{eV}$ 与 $\mathrm{cm^{-1}}$ 表示），并与 $n=2$ 的精细结构裂距比较。

??? note "解答"
    单个电偶极矩单位对应的能量为

    $$ea_0E=1.602\times10^{-19}\times5.292\times10^{-11}\times10^7\ \mathrm J=8.48\times10^{-23}\ \mathrm J=5.29\times10^{-4}\ \mathrm{eV}.$$

    三个能级的能移为 $0$（二重简并）与 $\pm3ea_0E=\pm2.54\times10^{-22}\ \mathrm J=\pm1.59\times10^{-3}\ \mathrm{eV}$；除以 $hc$ 得 $3ea_0E/(hc)=12.8\ \mathrm{cm^{-1}}$。

    氢 $n=2$ 的精细结构裂距约 $4.5\times10^{-5}\ \mathrm{eV}$，即约 $0.36\ \mathrm{cm^{-1}}$，比 $12.8\ \mathrm{cm^{-1}}$ 小约 35 倍，因此在这样的电场下忽略精细结构、按 $l$ 简并处理线性 Stark 效应是合理的。

## 习题

1. 求 $^2D_{3/2}$ 与 $^2D_{5/2}$ 的 Landé $g$ 因子，并指出弱场中每个能级分裂为多少个等间隔磁子能级。
2. 在强磁场中，钠原子 $3p\to3s$ 跃迁有 6 个允许跃迁，为什么光谱只显示 3 条线？说明每条线的位移。
3. 氢原子 $n=3$ 在电场 $E=1.0\times10^7\ \mathrm{V\,m^{-1}}$ 中线性 Stark 分裂为几个能级？求最大正、负能移（用 $\mathrm{cm^{-1}}$ 表示）。

??? note "习题答案"
    **1.** $L=2,S=1/2$。$J=3/2$：$g_J=1+\frac{15/4+3/4-6}{15/2}=1-\frac15=\frac45$，分裂为 4 条；$J=5/2$：$g_J=1+\frac{35/4+3/4-6}{35/2}=1+\frac15=\frac65$，分裂为 6 条。间隔分别为 $\frac45\mu_BB$ 与 $\frac65\mu_BB$。

    **2.** 强场下 $\Delta m_S=0$，能移差只含 $\Delta m_L\mu_BB$；6 个允许跃迁按 $\Delta m_L=0,\pm1$ 分成三组，每组内能量相同而简并，所以只出现 3 条线，位移为 $0,\pm\mu_BB$（波数位移 $0,\pm\mathcal L$）。

    **3.** 由 $\Delta E=\frac32nk\,ea_0E$，$n=3$ 时 $k$ 取 $0,\pm1,\pm2$，共 5 个能级。最大 $|k|=2$ 时 $|\Delta E|=9ea_0E$。由 $ea_0E/(hc)=4.27\ \mathrm{cm^{-1}}$ 得最大能移 $\pm38.4\ \mathrm{cm^{-1}}$，中间还有 $\pm19.2\ \mathrm{cm^{-1}}$ 与 $0$。

## 相关页面

- 先修：[电子自旋与原子能级的精细结构](fine-structure.md)（自旋–轨道耦合、Landé $g$ 因子与精细结构裂距）、[氢原子与角动量](../quantum/hydrogen.md)（类氢能级与 $l$ 简并）、[角动量相加与 Clebsch–Gordan 系数](../qm/angular-momentum-coupling.md)（$LS$ 耦合与总角动量）。
- 后续：[定态微扰与散射](../qm/perturbation-scattering.md)（简并微扰）、[量子技术：通信、计算与测量](../quantum/quantum-tech.md)（原子频标与精密测量）。
- 相关：[原子物理](../quantum/atomic-physics.md)（外场中的原子概览）、[自旋与泡利矩阵](../quantum/spin.md)（自旋磁矩）、[交换对称性与多电子原子](../quantum/many-electron.md)（多电子能级与谱项）。
- 相关：[二能级体系与量子信息](../quantum/qubit.md)（拉比振荡）、[电磁辐射：推迟势、多极辐射与辐射反作用](../electromagnetism/radiation.md)（偶极辐射与偏振）。
- 本区：[单电子原子与光谱](one-electron-atoms.md)（氢能级的 $l$ 简并）、[原子模型的发展](atomic-models.md)（原子结构的实验基础）。
