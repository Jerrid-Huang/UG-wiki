# Zeeman 效应与 Stark 效应

外场中的原子通过磁矩或电偶极矩与外场耦合，原本简并的磁子能级或 $l$ 能级因此分裂，光谱中出现多条成分。本页从原子总磁矩与 Landé g 因子出发，讨论弱场与强场下的 Zeeman 分裂、谱线的偏振规律、电场中的线性与二次 Stark 效应，最后说明磁共振与原子频标如何利用这些能级。精细结构的自旋–轨道耦合机制已在[原子物理](../quantum/atomic-physics.md)与[角动量耦合](../qm/angular-momentum-coupling.md)中建立，这里只引用其结论。

!!! tip "前置与后续"
    前置：[氢原子与角动量](../quantum/hydrogen.md)（类氢能级与球谐函数）、[自旋与角动量](../quantum/spin.md)（自旋磁矩）、[角动量耦合](../qm/angular-momentum-coupling.md)（$LS$ 耦合与总角动量）、[原子物理](../quantum/atomic-physics.md)（能级与光谱概览）。
    后续：[定态微扰与散射](../qm/perturbation-scattering.md)（简并微扰与选择定则）、[交换对称性与多电子原子](../quantum/many-electron.md)（多电子能级）、[二能级体系与量子信息](../quantum/qubit.md)（拉比振荡）、[电磁辐射](../electromagnetism/radiation.md)（偶极辐射与偏振）、[量子技术](../quantum/quantum-tech.md)（原子频标与精密测量）。

## 1. 原子磁矩与 Landé g 因子

电子的轨道运动与自旋都携带磁矩。轨道磁矩与轨道角动量反向，自旋磁矩与自旋角动量也反向，但两者的回旋比不同：轨道 $g$ 因子为 $g_l=1$，自旋 $g$ 因子 $g_s\approx2$。

$$\boldsymbol\mu_L=-\frac{\mu_B}{\hbar}\boldsymbol L,\qquad \boldsymbol\mu_S=-g_s\frac{\mu_B}{\hbar}\boldsymbol S,\qquad g_s\approx2.$$

其中玻尔磁子为 $\mu_B=e\hbar/(2m_e)=9.274\times10^{-24}\ \mathrm{J\,T^{-1}}=5.788\times10^{-5}\ \mathrm{eV\,T^{-1}}$。原子核磁矩比电子磁矩小约三个数量级，在讨论电子壳层的磁效应时通常忽略。

!!! abstract "定义 1.1（原子总磁矩）"
    原子中电子的轨道磁矩与自旋磁矩之和为

    $$\boldsymbol\mu=\boldsymbol\mu_L+\boldsymbol\mu_S=-\frac{\mu_B}{\hbar}\left(\boldsymbol L+g_s\boldsymbol S\right)\approx-\frac{\mu_B}{\hbar}\left(\boldsymbol L+2\boldsymbol S\right).$$

    因为 $g_s\ne1$，$\boldsymbol\mu$ 与总角动量 $\boldsymbol J=\boldsymbol L+\boldsymbol S$ 不共线。弱磁场下 $\boldsymbol J$ 守恒，而 $\boldsymbol L$、$\boldsymbol S$ 绕 $\boldsymbol J$ 进动，$\boldsymbol\mu$ 垂直于 $\boldsymbol J$ 的分量平均为零；真正决定能移的是沿 $\boldsymbol J$ 的投影

    $$\boldsymbol\mu_J=\frac{\boldsymbol\mu\cdot\boldsymbol J}{J^2}\boldsymbol J.$$

!!! abstract "定理 1.1（Landé g 因子）"
    在弱磁场中，量子数为 $L,S,J$ 的原子能级可用有效磁矩

    $$\boldsymbol\mu_J=-g_J\frac{\mu_B}{\hbar}\boldsymbol J,\qquad g_J=1+\frac{J(J+1)+S(S+1)-L(L+1)}{2J(J+1)}$$

    描述，其中 $g_J$ 称为 **Landé g 因子**（也常称朗德因子）。于是 $\mu_{Jz}=-g_Jm_J\mu_B$，$m_J=-J,-J+1,\dots,J$。

??? note "推导"
    **要证**：$\boldsymbol\mu$ 沿 $\boldsymbol J$ 的投影等于 $-g_J\mu_B\boldsymbol J/\hbar$，且 $g_J$ 由上式给出。

    **已知**：(1) $\boldsymbol\mu=-\frac{\mu_B}{\hbar}(\boldsymbol L+2\boldsymbol S)$，$\boldsymbol J=\boldsymbol L+\boldsymbol S$；(2) 弱场下 $J,J_z$ 守恒，$\boldsymbol L,\boldsymbol S$ 绕 $\boldsymbol J$ 进动，$\boldsymbol\mu$ 垂直于 $\boldsymbol J$ 的分量平均为零；(3) 角动量本征值 $J^2=J(J+1)\hbar^2$，$L^2=L(L+1)\hbar^2$，$S^2=S(S+1)\hbar^2$。

    **第一步**（算点积）：由 $\boldsymbol\mu_J=(\boldsymbol\mu\cdot\boldsymbol J/J^2)\boldsymbol J$ 知只需算 $\boldsymbol\mu\cdot\boldsymbol J$。利用 $\boldsymbol L\cdot\boldsymbol J=\frac12(J^2+L^2-S^2)$、$\boldsymbol S\cdot\boldsymbol J=\frac12(J^2+S^2-L^2)$，得

    $$\boldsymbol\mu\cdot\boldsymbol J=-\frac{\mu_B}{2\hbar}\left(3J^2+S^2-L^2\right).$$

    **第二步**（代本征值）：代入 $J^2,L^2,S^2$ 的本征值后再除以 $J^2$，

    $$\frac{\boldsymbol\mu\cdot\boldsymbol J}{J^2}=-\frac{\mu_B}{\hbar}\cdot\frac{3J(J+1)+S(S+1)-L(L+1)}{2J(J+1)}\equiv -g_J\frac{\mu_B}{\hbar}.$$

    把分子改写为 $2J(J+1)+[J(J+1)+S(S+1)-L(L+1)]$，即得 $g_J=1+\frac{J(J+1)+S(S+1)-L(L+1)}{2J(J+1)}$。

    **结论**：有效磁矩与 $\boldsymbol J$ 反向，比例系数为 $g_J$，其 $z$ 分量 $\mu_{Jz}=-g_Jm_J\mu_B$。$\square$

几个常用值：$^2S_{1/2}$ 的 $g_J=2$，$^2P_{1/2}$ 的 $g_J=2/3$，$^2P_{3/2}$ 的 $g_J=4/3$；单态 $S=0$ 时 $g_J=1$，$S$ 态 $L=0$ 时 $g_J=2$。推导中假设外磁场远弱于原子内部的自旋–轨道耦合能，因此 $J$ 仍是好量子数；磁场增强到破坏 $LS$ 耦合时，须改用下文强场（Paschen–Back）图像。

## 2. 弱场 Zeeman 效应

没有外场时，同一 $J$ 的 $2J+1$ 个 $m_J$ 子能级简并。加上弱磁场后，原子有效磁矩与外场的相互作用能打破这一简并。这个能移正比于 $B$，因而能级等间隔分裂。

!!! abstract "定理 2.1（弱场 Zeeman 能移）"
    外磁场 $\boldsymbol B=B\hat{\boldsymbol z}$ 远弱于原子内部磁场时，原子能级 $E_J$ 分裂为 $2J+1$ 条，

    $$E'_J=E_J+m_Jg_J\mu_BB,\qquad m_J=-J,-J+1,\dots,J,$$

    相邻子能级间隔为 $g_J\mu_BB$，$m_J>0$ 的能级上升、$m_J<0$ 的能级下降。从高能级 $(J_2,m_{J_2})$ 到低能级 $(J_1,m_{J_1})$ 的发射谱线满足

    $$h\nu=h\nu_0+\left(m_{J_2}g_{J_2}-m_{J_1}g_{J_1}\right)\mu_BB.$$

    用波数表示则为 $\tilde\nu=\tilde\nu_0+(m_{J_2}g_{J_2}-m_{J_1}g_{J_1})\mathcal L$，其中

    $$\mathcal L=\frac{\mu_BB}{hc}=\frac{eB}{4\pi m_ec}=0.4669\frac{B}{\mathrm T}\ \mathrm{cm^{-1}}$$

    称为**洛伦兹单位**，$B=1\ \mathrm T$ 时约为 $0.467\ \mathrm{cm^{-1}}$。

??? note "推导"
    **要证**：子能级移动为 $m_Jg_J\mu_BB$，谱线波数的相对位移由初末能级的 $m_Jg_J$ 差给出。

    **已知**：(1) 有效磁矩 $\boldsymbol\mu_J=-g_J\mu_B\boldsymbol J/\hbar$，$J_z$ 的本征值为 $m_J\hbar$；(2) 外场沿 $z$ 轴，$\boldsymbol B=B\hat{\boldsymbol z}$；(3) 弱场下 $J,m_J$ 仍是好量子数；(4) 发射光子能量等于上下能级之差。

    **第一步**（算能移）：微扰 $H'=-\boldsymbol\mu_J\cdot\boldsymbol B=-\mu_{Jz}B$。代入 $\mu_{Jz}=-g_Jm_J\mu_B$，

    $$E'_J=E_J-\mu_{Jz}B=E_J+m_Jg_J\mu_BB.$$

    同一 $J$ 内相邻 $m_J$ 的能移差为 $g_J\mu_BB$，且 $2J+1$ 个值全部出现。

    **第二步**（算谱线）：$h\nu=E'_{J_2}-E'_{J_1}=h\nu_0+(m_{J_2}g_{J_2}-m_{J_1}g_{J_1})\mu_BB$。两边除以 $hc$ 并用 $\mathcal L=\mu_BB/(hc)$，即得波数公式；由 $\mu_B/(hc)=46.69\ \mathrm{m^{-1}\,T^{-1}}$ 换算得 $0.4669\ \mathrm{cm^{-1}\,T^{-1}}$。

    **结论**：能级按 $m_J$ 等间隔分裂，谱线位移由 $(m_{J_2}g_{J_2}-m_{J_1}g_{J_1})\mathcal L$ 决定。$\square$

!!! abstract "命题 2.2（磁量子数选择定则）"
    电偶极跃迁满足 $\Delta J=0,\pm1$（$J=0\leftrightarrow J=0$ 禁戒）与 $\Delta m_J=0,\pm1$。其中 $\Delta m_J=0$ 对应 $\pi$ 成分，$\Delta m_J=\pm1$ 对应 $\sigma$ 成分；其余量子数的变化由通常的偶极选择定则约束。

若上下能级的 $g_J$ 相同（例如单态之间的跃迁，$S=0$ 时 $g_{J_1}=g_{J_2}=1$），$(m_{J_2}-m_{J_1})$ 只取 $-1,0,1$，谱线分解为零位移与 $\pm\mathcal L$ 的三条，称为**正常 Zeeman 效应**。多数能级的 $g_J$ 因 $L,S,J$ 而异，允许的 $m_Jg_J$ 差可多于三个值，谱线多于三条，历史上称为**反常 Zeeman 效应**。引入电子自旋后，反常情形才是普遍情形，正常三重线只是 $g_{J_1}=g_{J_2}$ 的特殊情况。钠的 $D_1$ 线与 $D_2$ 线在弱场中分别分裂为 4 条和 6 条，正是上下能级 $g_J$ 不同、且总角动量 $J$ 不同的结果；具体计算见例 7.1。

## 3. 谱线的偏振与观察方向

Zeeman 分裂的各成分不仅频率不同，偏振也不同。把磁场方向取为 $z$ 轴，电偶极跃迁的三个球张量分量 $z$、$x\pm iy$ 分别连接 $\Delta m_J=0$ 与 $\Delta m_J=\pm1$ 的态，这决定了辐射电矢量相对于磁场的方向。

!!! abstract "命题 3.1（Zeeman 谱线的偏振）"
    对 $\Delta m_J=0$ 的跃迁：垂直于磁场观测时，谱线是电矢量沿磁场方向的线偏振光，记为 $\pi$ 成分；沿磁场方向观测时看不到该成分。对 $\Delta m_J=\pm1$ 的跃迁：垂直于磁场观测时，谱线是电矢量垂直于磁场与视线方向的线偏振光；沿磁场方向观测时，谱线为圆偏振光，$\Delta m_J=+1$ 与 $-1$ 的旋向相反，分别记为 $\sigma^+$ 与 $\sigma^-$。

??? note "推导"
    **要证**：$\pi$ 成分在纵向观测中消失，横向观测为沿场偏振；$\sigma$ 成分横向为线偏振、纵向为圆偏振。

    **已知**：(1) 电偶极跃迁的矩阵元中，沿 $z$ 的偶极分量只连接 $\Delta m_J=0$，$x\pm iy$ 分量只连接 $\Delta m_J=\pm1$；(2) 光子沿视线传播，电磁波是横波，电矢量垂直于传播方向；(3) 局域偶极辐射的电场偏振方向由偶极矩的横向分量决定。

    **第一步**（辨认各球张量分量）：$z$ 分量与 $m_J$ 对易，只给出 $\Delta m_J=0$；$x\pm iy$ 使 $m_J$ 改变 $\pm1$。因此 $\pi$ 成分的偶极在 $z$ 方向，$\sigma$ 成分的偶极在 $xy$ 平面内旋转或沿 $x,y$ 振荡。

    **第二步**（横向观测）：视线垂直于 $\boldsymbol B$（例如沿 $x$ 方向）。$\pi$ 偶极沿 $z$，其辐射电场沿 $z$，是平行于磁场的线偏振；$\sigma$ 偶极位于 $xy$ 平面，其垂直于视线的分量沿 $y$，是垂直于磁场和视线的线偏振。

    **第三步**（纵向观测）：视线沿 $z$。$\pi$ 偶极的辐射沿偶极轴强度为零，故 $\pi$ 成分不可见；$\sigma$ 偶极在 $xy$ 平面内旋转，辐射电矢量随时间旋转，给出圆偏振。$\Delta m_J=+1$ 与 $-1$ 对应相反的旋转方向，即 $\sigma^+$ 与 $\sigma^-$（左右旋的名称依赖迎着场还是顺着场的观测约定）。

    **结论**：沿场观测只剩两条 $\sigma$ 圆偏振成分；垂直场观测三者都出现，其中 $\pi$ 沿场线偏振、$\sigma$ 垂直于场线偏振。$\square$

这一结论也可由角动量守恒理解：光子自旋角动量沿传播方向的分量只能为 $\pm\hbar$，没有 $0$ 分量；$\Delta m_J=\pm1$ 的跃迁让光子带走 $\pm\hbar$，沿场方向观测时表现为圆偏振；$\Delta m_J=0$ 的跃迁不能让光子带走沿场的角动量，光子无法沿场方向传播，故纵向看不到 $\pi$ 成分。

## 4. 强场 Paschen–Back 效应

当外磁场的磁相互作用能远大于自旋–轨道耦合能时，外场成为主导，$\boldsymbol L$ 与 $\boldsymbol S$ 不再耦合成 $\boldsymbol J$，而是各自绕磁场进动。这时 $m_L$ 与 $m_S$ 是好量子数，$m_J=m_L+m_S$ 虽仍守恒，但不再是描述能级的好量子数。

!!! abstract "定理 4.1（Paschen–Back 能移）"
    强磁场 $\boldsymbol B=B\hat{\boldsymbol z}$ 中忽略自旋–轨道耦合时，原子能级的磁能移为

    $$\Delta E=\mu_BB\left(m_L+2m_S\right),$$

    其中 $m_L=-L,\dots,L$，$m_S=-S,\dots,S$。电偶极跃迁满足 $\Delta m_S=0$、$\Delta m_L=0,\pm1$，故两能级间的谱线满足

    $$h\nu=h\nu_0+\Delta m_L\,\mu_BB,\qquad \Delta m_L=-1,0,1.$$

    也就是说，强场下精细结构的多重线合并为间隔相等的三条，即正常的塞曼三重线；这一现象称为 **Paschen–Back 效应**。

??? note "推导"
    **要证**：强场能移为 $(m_L+2m_S)\mu_BB$，且允许跃迁的光谱只出现 $\Delta m_L=0,\pm1$ 三条。

    **已知**：(1) 强场忽略自旋–轨道耦合，$L,S$ 各自与场对易，$L_z,S_z$ 有确定值 $m_L\hbar,m_S\hbar$；(2) $\boldsymbol\mu=-\frac{\mu_B}{\hbar}(\boldsymbol L+2\boldsymbol S)$；(3) 外场沿 $z$ 轴；(4) 偶极选择定则 $\Delta m_S=0$，$\Delta m_L=0,\pm1$。

    **第一步**（算能移）：$H'=-\boldsymbol\mu\cdot\boldsymbol B=\frac{\mu_BB}{\hbar}(L_z+2S_z)$，代入本征值即

    $$\Delta E=\frac{\mu_BB}{\hbar}\left(m_L\hbar+2m_S\hbar\right)=(m_L+2m_S)\mu_BB.$$

    **第二步**（算谱线）：两能级之差中的自旋项为 $2(m_{S2}-m_{S1})\mu_BB=0$（因 $\Delta m_S=0$），只剩 $\Delta m_L\mu_BB$。

    **第三步**（数条数）：$\Delta m_L$ 只能取 $0,\pm1$，且每个允许的 $\Delta m_L$ 对应相同的位移，许多跃迁两两简并，故光谱只出现三条等间隔谱线。

    **结论**：强场下 $m_L,m_S$ 各自量子化，光谱回到正常 Zeeman 三重线，间距为 $\mu_BB$。$\square$

弱场与强场是相对于自旋–轨道裂距而言的：当磁能移与精细结构裂距同量级时，$\boldsymbol J$ 与 $m_L,m_S$ 两套量子数都不适用，能级随磁场呈现复杂的非线性过渡；重原子的精细结构裂距大，需要更强的磁场才进入 Paschen–Back 区。若在强场图像上再计入自旋–轨道耦合这一小修正，$l\ne0$ 的能级获得 $\Delta E_{ls}=\xi_{nl}m_Lm_S$ 的附加项：$\pi$ 线（$m_L=0$ 的 $s$ 态与 $m_L=0$ 的 $p$ 态）不动，两条 $\sigma$ 线各再分裂，三条谱线变为五条。

## 5. 电场中的原子：Stark 效应

原子在静电场中也会有能级移动与分裂。氢原子核外只有电子，取电场沿 $z$ 轴，电偶极矩 $\boldsymbol D=-e\boldsymbol r$，相互作用为 $H'=-\boldsymbol D\cdot\boldsymbol E=eEz$。对具有确定宇称的态，$\langle z\rangle=0$，一阶能移为零；只有简并态之间被 $eEz$ 耦合时，才会出现正比于电场强度的一阶（线性）分裂。

!!! abstract "定理 5.1（氢原子线性 Stark 分裂）"
    外电场 $E$ 沿 $z$ 轴时，忽略精细结构，氢原子 $n=2$ 的四个态中 $m_l=\pm1$ 的两个态能移为零，$m_l=0$ 的 $|2s\rangle$ 与 $|2p_0\rangle$ 被 $eEz$ 混合，能级分裂为

    $$E=E_{n=2},\qquad E_{n=2}\pm3ea_0E,$$

    其中 $E_{n=2}$ 的能移为零且二重简并。线性组合 $(|2s\rangle\mp|2p_0\rangle)/\sqrt2$ 具有大小 $3ea_0$ 的固有电偶极矩，能移与 $E$ 成正比，故称**线性 Stark 效应**。一般地，在 $l$ 简并的类氢 $n$ 能级中，线性位移为

    $$\Delta E=\frac32nk\,ea_0E,\qquad k=n_1-n_2,\qquad n_1+n_2+|m_l|+1=n,$$

    其中 $n_1,n_2$ 为非负整数；$n=3$ 因此分裂为五条。

??? note "推导"
    **要证**：$n=2$ 的 $m_l=\pm1$ 态能移为 $0$，$m_l=0$ 的两个态分裂为 $E_{n=2}\pm3ea_0E$。

    **已知**：(1) 忽略精细结构时 $n=2$ 的四个态 $|2s\rangle,|2p_0\rangle,|2p_{\pm1}\rangle$ 简并；(2) 微扰 $H'=eEz$，$z$ 具有奇宇称且是转动的一阶分量，只连接 $\Delta l=\pm1$、$\Delta m_l=0$ 的态；(3) 氢原子波函数 $\psi_{200}=\frac{1}{4\sqrt{2\pi}a_0^{3/2}}(2-\rho)e^{-\rho/2}$、$\psi_{210}=\frac{1}{4\sqrt{2\pi}a_0^{3/2}}\rho e^{-\rho/2}\cos\theta$，其中 $\rho=r/a_0$。

    **第一步**（找出非零矩阵元）：对角元 $\langle2s|z|2s\rangle$、$\langle2p|z|2p\rangle$ 因 $z$ 的奇宇称而为零；$z$ 与 $m_l$ 无关，故不连接 $m_l=0$ 与 $m_l=\pm1$。唯一可能的耦合是 $\langle2s|eEz|2p_0\rangle$，$|2p_{\pm1}\rangle$ 保持能移 $0$。

    **第二步**（算积分）：记 $\rho=r/a_0$，则

    $$\langle2s|z|2p_0\rangle=\frac{a_0}{32\pi}\int_0^\infty(2-\rho)\rho^4e^{-\rho}\,d\rho\int\cos^2\theta\,d\Omega.$$

    径向积分 $\int_0^\infty(2\rho^4-\rho^5)e^{-\rho}d\rho=2\cdot4!-5!=-72$，角向积分 $4\pi/3$，故 $\langle2s|z|2p_0\rangle=\frac{a_0}{32\pi}(-72)\frac{4\pi}{3}=-3a_0$。

    **第三步**（对角化）：在 $\{|2s\rangle,|2p_0\rangle\}$ 子空间中微扰矩阵为

    $$\begin{pmatrix}0 & -3ea_0E\\ -3ea_0E & 0\end{pmatrix},$$

    本征值为 $\pm3ea_0E$，本征矢为 $(|2s\rangle\mp|2p_0\rangle)/\sqrt2$。

    **结论**：$n=2$ 分裂为三条，能移为 $0$ 与 $\pm3ea_0E$；一阶本征态因 $l$ 混合而不是宇称本征态，因而具有固有电偶极矩。$\square$

线性 Stark 分裂成立的物理前提是 $l$ 简并：$eEz$ 只混合 $\Delta m_l=0$ 的反宇称态，使 $2s$ 与 $2p_0$ 组合出有永久电偶极矩的态。若电场弱到 Stark 能移小于精细结构裂距，精细结构已解除 $l$ 简并，各本征态具有确定宇称，线性项为零。对 $E=10^7\ \mathrm{V\,m^{-1}}$，$3ea_0E$ 约为 $12.8\ \mathrm{cm^{-1}}$，远大于氢 $n=2$ 的精细结构裂距（约 $0.36\ \mathrm{cm^{-1}}$），因此强场下忽略精细结构是合理的。

### 二次 Stark 效应

所有原子的基态对 $l$ 都不简并（碱金属的轨道贯穿效应也使其低激发态近似非简并），这些能级没有固有电偶极矩。外电场仍会使电荷分布发生微小位移，产生感生电偶极矩 $\boldsymbol D'=\alpha\boldsymbol E$，其中 $\alpha$ 为原子的电极化率。

!!! abstract "命题 5.2（二次 Stark 能移）"
    非简并态在外电场中的能移为

    $$\Delta E=-\frac12\alpha E^2,$$

    与 $E^2$ 成正比，称为**二次 Stark 效应**（或平方 Stark 效应）。氢原子基态 $\alpha=\frac92(4\pi\varepsilon_0)a_0^3\approx7.42\times10^{-41}\ \mathrm{C\,m^2\,V^{-1}}$，对应能移 $\Delta E=-\frac94(4\pi\varepsilon_0)a_0^3E^2$。

二次效应总是把能级向下拉。尽管数值很小，它仍是原子钟、精密光谱和量子传感中必须评估的系统频移；对分子气体还有转动与振动的 Stark 效应，可通过外场对分子能级的移动来操纵能级。外加静电场沿 $z$ 轴时，$m_l$ 仍是好量子数；光学跃迁中的电偶极选择定则仍为 $\Delta m_l=0,\pm1$，并要求宇称改变。

## 6. 磁共振与原子频标

弱磁场中相邻磁子能级的间隔为 $g_J\mu_BB$。若在垂直于静磁场的方向加上频率合适的电磁波，原子可在相邻 $m_J$ 之间跃迁。由于这类跃迁不改变 $n,L,S,J$，它是电偶极禁戒的，却可以由磁偶极辐射诱发，对应的辐射落在微波或射频波段。

!!! abstract "命题 6.1（磁共振条件）"
    电子磁矩的相邻磁子能级跃迁频率为

    $$\nu=\frac{g_J\mu_BB}{h}=g_J\times13.996\ \mathrm{GHz\,T^{-1}}\times\frac{B}{\mathrm T},$$

    原子核磁矩的对应频率为 $\nu=g_N\mu_NB/h$，其中核磁子 $\mu_N=e\hbar/(2m_p)\approx\mu_B/1836$。当外加电磁波频率满足上述关系时发生共振吸收，这就是**磁共振**；电子情形称电子顺磁共振（EPR）或电子自旋共振（ESR），原子核情形称核磁共振（NMR）。

??? note "推导"
    **要证**：相邻磁子能级间的共振频率为 $g_J\mu_BB/h$。

    **已知**：(1) 弱场 Zeeman 能移 $\Delta E_{m_J}=g_J\mu_BBm_J$；(2) 磁偶极跃迁选择定则 $\Delta m_J=\pm1$，其余量子数不变；(3) 共振时光子能量等于能级差。

    **第一步**（能级差）：相邻 $m_J$ 与 $m_J+1$ 之间的能量差为

    $$\Delta E=g_J\mu_BB(m_J+1)-g_J\mu_BBm_J=g_J\mu_BB.$$

    **第二步**（共振条件）：令 $h\nu=\Delta E$ 得 $\nu=g_J\mu_BB/h$。用 $\mu_B/h=13.996\ \mathrm{GHz\,T^{-1}}$ 即可数值化；$g_J=2$ 时 $\nu/B\approx28.0\ \mathrm{GHz\,T^{-1}}$。

    **第三步**（核磁子情形）：把 $\mu_B$ 换成 $g_N\mu_N$，同理得 $\nu=g_N\mu_NB/h$；因 $\mu_N\approx\mu_B/1836$，NMR 的频率比同磁场下的 ESR 低约三个数量级，落在射频波段。

    **结论**：$\nu$ 与 $B$ 成正比，比例系数由该能级的磁矩决定；固定频率扫描磁场或固定磁场扫描频率都能测得共振位置。$\square$

由于电子 $g$ 因子与原子核 $g$ 因子的精确测量都依赖这一关系，磁共振成为测量磁矩的精密手段。ESR 谱仪常用约 $9$–$10\ \mathrm{GHz}$ 的微波，对应共振磁场约 $0.32$–$0.36\ \mathrm T$（$g\approx2$）；顺磁环境引起的精细结构可提供局部化学与结构信息。NMR 中，核外电子对磁场的屏蔽使有效场变为 $(1-\sigma)B$，不同化学环境下的谱峰位置以化学位移 $\delta=(B_{\mathrm{ref}}-B)/B_{\mathrm{ref}}\times10^6\ \mathrm{ppm}$ 表示，成为分子结构的指纹。

原子频标把微波或光频锁定在原子能级跃迁上。常用的微波频标利用超精细能级：$^{133}\mathrm{Cs}$ 基态超精细跃迁频率为 $9\,192\,631\,770\ \mathrm{Hz}$，国际单位制中的秒就由它定义；铯喷泉钟用激光冷却使原子竖直上抛、两次穿过同一微波腔，相当于分离振荡场，以提高测量精度。铷钟体积小，广泛用于卫星导航；氢钟短期稳定度高；光钟把频率基准移到可见光波段，相对不确定度比微波钟再低若干数量级。原子频标必须严格控制环境：Zeeman 频移通过磁屏蔽与共线场补偿压低，Stark 频移则由约束阱的电场与黑体辐射评估，这些修正都建立在本页讨论的外场能移之上。

## 例题

!!! example "例 7.1（钠 D 双线的弱场分裂）"
    $D_1$ 线来自 $^2P_{1/2}\to{}^2S_{1/2}$，$D_2$ 线来自 $^2P_{3/2}\to{}^2S_{1/2}$。求三个能级的 $g_J$，并列出弱磁场横向观测时各谱线的分裂条数与相对位移（以 $\mathcal L$ 为单位）。

??? note "解答"
    由 $g_J=1+\frac{J(J+1)+S(S+1)-L(L+1)}{2J(J+1)}$，取 $S=1/2$：

    $^2S_{1/2}$：$L=0,J=1/2$，$g=2$；$^2P_{1/2}$：$L=1,J=1/2$，$g=2/3$；$^2P_{3/2}$：$L=1,J=3/2$，$g=4/3$。

    $D_1$ 的允许组合给出 $(m_{上}g_{上}-m_{下}g_{下})\mathcal L$ 为 $+2/3,-4/3,+4/3,-2/3$，即 4 条，位移为 $\pm\frac23\mathcal L$（两条 $\pi$）与 $\pm\frac43\mathcal L$（两条 $\sigma$）。

    $D_2$ 的 6 条等间隔谱线位移为 $\pm\frac13\mathcal L,\pm\mathcal L,\pm\frac53\mathcal L$，相邻间隔 $2\mathcal L/3$。上下能级的角标约定会使所有位移同时反号，但间距不变。

!!! example "例 7.2（氢原子 n=2 的线性 Stark 分裂）"
    氢原子处于 $n=2$ 能级，外加电场 $E=1.0\times10^7\ \mathrm{V\,m^{-1}}$，方向沿 $z$ 轴。忽略精细结构，求分裂的大小（用 eV 与 $\mathrm{cm^{-1}}$ 表示），并与 $n=2$ 的精细结构裂距比较。

??? note "解答"
    单个电偶极矩单位对应的能量为 $ea_0E=1.602\times10^{-19}\times5.292\times10^{-11}\times10^7\ \mathrm J=8.48\times10^{-23}\ \mathrm J=5.29\times10^{-4}\ \mathrm{eV}$。

    三条能级的能移为 $0$ 与 $\pm3ea_0E=\pm2.54\times10^{-22}\ \mathrm J=\pm1.59\times10^{-3}\ \mathrm{eV}$；除以 $hc$ 得 $3ea_0E/(hc)=12.8\ \mathrm{cm^{-1}}$。

    氢 $n=2$ 的精细结构裂距约 $4.5\times10^{-5}\ \mathrm{eV}$，即约 $0.36\ \mathrm{cm^{-1}}$，比 $12.8\ \mathrm{cm^{-1}}$ 小约 35 倍，因此在这样的电场下忽略精细结构、按 $l$ 简并处理线性 Stark 效应是合理的。

!!! example "例 7.3（ESR 与 NMR 的共振条件）"
    (1) 某 ESR 谱仪的微波频率为 $\nu=9.4\ \mathrm{GHz}$，取 $g\approx2$，求共振磁场。(2) 质子 NMR 在 $B=1.5\ \mathrm T$ 下工作，取 $g_p=5.585$、$\mu_N/h=7.623\ \mathrm{MHz\,T^{-1}}$，求共振频率。

??? note "解答"
    (1) $B=\frac{h\nu}{g\mu_B}=\frac{\nu}{g\cdot(\mu_B/h)}$。用 $\mu_B/h=13.996\ \mathrm{GHz\,T^{-1}}$ 得 $B=\frac{9.4\ \mathrm{GHz}}{2\times13.996\ \mathrm{GHz\,T^{-1}}}\approx0.336\ \mathrm T$。

    (2) $\nu=g_p\frac{\mu_N}{h}B=5.585\times7.623\ \mathrm{MHz\,T^{-1}}\times1.5\ \mathrm T\approx63.9\ \mathrm{MHz}$。这一频率在短波射频波段，与 ESR 的微波频段形成鲜明对比。

## 习题

1. 求 $^2D_{3/2}$ 与 $^2D_{5/2}$ 的 Landé g 因子，并指出弱场中每个能级分裂为多少条等间隔子能级。
2. 在强磁场中，钠原子 $3p\to3s$ 跃迁有 6 个允许跃迁，为什么光谱只显示 3 条线？说明每条线的位移。
3. 氢原子 $n=3$ 在电场 $E=1.0\times10^7\ \mathrm{V\,m^{-1}}$ 中线性 Stark 分裂为几个能级？求最大正、负能移（用 $\mathrm{cm^{-1}}$ 表示）。

??? note "习题答案"
    1. $L=2,S=1/2$。$J=3/2$：$g_J=1+\frac{15/4+3/4-6}{15/2}=1-\frac15=\frac45$，分裂为 4 条；$J=5/2$：$g_J=1+\frac{35/4+3/4-6}{35/2}=1+\frac15=\frac65$，分裂为 6 条。间隔分别为 $\frac45\mu_BB$ 与 $\frac65\mu_BB$。
    2. 强场下 $\Delta m_S=0$，能移差只含 $\Delta m_L\mu_BB$；6 个允许跃迁按 $\Delta m_L=0,\pm1$ 分成三组，每组内能量相同而简并，所以只出现 3 条线，位移为 $0,\pm\mu_BB$（波数位移 $0,\pm\mathcal L$）。
    3. 由 $\Delta E=\frac32nk\,ea_0E$，$n=3$ 时 $k$ 取 $0,\pm1,\pm2$，共 5 个能级。最大 $|k|=2$ 时 $|\Delta E|=9ea_0E$。由 $ea_0E/(hc)=4.27\ \mathrm{cm^{-1}}$ 得最大能移 $\pm38.4\ \mathrm{cm^{-1}}$，中间还有 $\pm19.2\ \mathrm{cm^{-1}}$ 与 $0$。

## 相关页面

- [原子物理](../quantum/atomic-physics.md)：能级、精细结构与光谱的入门页。
- [氢原子与角动量](../quantum/hydrogen.md)：中心力场与 $l$ 简并的严格解。
- [自旋与角动量](../quantum/spin.md)：自旋磁矩与拉莫尔进动。
- [角动量耦合](../qm/angular-momentum-coupling.md)：$LS$ 耦合与总角动量的系统构造。
- [定态微扰与散射](../qm/perturbation-scattering.md)：简并微扰、选择定则与磁相互作用。
- [交换对称性与多电子原子](../quantum/many-electron.md)：多电子原子的能级与谱项。
- [电磁辐射](../electromagnetism/radiation.md)：偶极辐射与偏振。
- [量子技术](../quantum/quantum-tech.md)：原子钟、磁共振与精密测量。
- 本区：[电子自旋与原子能级的精细结构](fine-structure.md)（自旋–轨道耦合与 Landé g 因子的来源）、[单电子原子与光谱](one-electron-atoms.md)（氢能级的 $l$ 简并）、[原子模型的发展](atomic-models.md)（原子结构的实验基础）
