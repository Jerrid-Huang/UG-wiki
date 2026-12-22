# 双原子分子的结构与光谱

双原子分子由两个原子核与核外电子在库仑相互作用下束缚而成，是最简单的分子体系。分子光谱把电子、振动与转动三层能级叠加在一起，谱线间隔与强度分别携带键长、力常数、解离能与电子态对称性的信息。本页在 Born–Oppenheimer 近似下建立这三层能级的量子描述，并把它们落到红外、可见–紫外与拉曼谱上。

!!! tip "前置与后续"
    前置：[原子物理](../quantum/atomic-physics.md)（原子能级与光谱）、[薛定谔方程与一维定态问题](../quantum/schrodinger.md)（定态问题、一维谐振子与角动量本征函数）、[角动量与对称性](../qm/angular-momentum.md)（角动量本征值与本征函数）。
    后续：[固体物理初步](solid-state.md)（从分子到晶体）、[定态微扰与散射](../qm/perturbation-scattering.md)（跃迁与选择定则）、[对称性与守恒律](../qm/symmetry-conservation.md)（分子态对称性）。

## 1. 化学键与 Born–Oppenheimer 近似

电子质量远小于原子核质量，电子运动比核运动快两到五个数量级。先固定核间距解电子问题，再让核在所得势能曲线上运动，是把分子多体问题拆成电子结构与核运动两步的标准做法。

!!! abstract "定义 1.1（Born–Oppenheimer 近似）"
    在电子质量远小于核质量的条件下取核固定，对给定核间距 $R$ 解电子定态方程，得电子能量 $E_e(R)$，再加上核间排斥

    $$U(R)=E_e(R)+\frac{Z_aZ_b e^2}{4\pi\varepsilon_0 R},$$

    把 $U(R)$ 作为核振动与转动的有效势能，$Z_a,Z_b$ 为两核电荷数。不同电子态对应不同的 $U(R)$；记势阱极小位置为平衡核间距 $R_e$，曲率 $k=U''(R_e)$ 为力常数。近似忽略非绝热耦合，即核运动对电子态的扰动。

共价键的最简单模型是 $\mathrm{H_2^+}$：一个电子在两个质子之间运动。取两个氢原子 $1s$ 轨道的线性组合（LCAO），变分法给出成键与反键两条分子轨道。

!!! abstract "命题 1.2（LCAO 成键与反键轨道）"
    设 $u_a,u_b$ 为两个归一化 $1s$ 轨道，$S_{ab}=\int u_a u_b\,\mathrm d\tau$ 为重叠积分，$H$ 为单电子哈密顿量，$H_{aa}=\langle u_a|H|u_a\rangle$、$H_{ab}=\langle u_a|H|u_b\rangle$。则

    $$\psi_g=\frac{u_a+u_b}{\sqrt{2+2S_{ab}}},\quad E_g=\frac{H_{aa}+H_{ab}}{1+S_{ab}};\qquad
    \psi_u=\frac{u_a-u_b}{\sqrt{2-2S_{ab}}},\quad E_u=\frac{H_{aa}-H_{ab}}{1-S_{ab}}.$$

    同核时 $S_{ab}>0$；成键轨道在核间无节点，反键轨道在核间中点有节面。

??? note "推导"
    **要证**：上述波函数归一化，且能量分别为 $E_g=(H_{aa}+H_{ab})/(1+S_{ab})$ 与 $E_u=(H_{aa}-H_{ab})/(1-S_{ab})$。

    **已知**：$H$ 为单电子哈密顿量；$u_a,u_b$ 实且归一，$\langle u_a|u_b\rangle=S_{ab}$；同核对称性给出 $\langle u_b|H|u_b\rangle=H_{aa}$、$\langle u_a|H|u_b\rangle=\langle u_b|H|u_a\rangle=H_{ab}$。

    **第一步（对称组合）**：令 $\psi=c_a u_a+c_b u_b$。交换 $a\leftrightarrow b$ 时成键态不变、反键态变号，故成键 $c_a=c_b$，反键 $c_a=-c_b$。

    **第二步（归一化）**：$\langle\psi|\psi\rangle=2(1\pm S_{ab})c_a^2$，取 $c_a=1/\sqrt{2(1\pm S_{ab})}$，即上述 $\psi_g,\psi_u$。

    **第三步（能量期望）**：计算 $\langle\psi|H|\psi\rangle/\langle\psi|\psi\rangle$。成键态展开后分子为 $2H_{aa}+2H_{ab}$、分母为 $2(1+S_{ab})$，得 $E_g$；反键态把 $H_{ab}\to-H_{ab}$、$S_{ab}\to-S_{ab}$，得 $E_u$。

    **结论**：忽略重叠时 $E_g\approx H_{aa}+H_{ab}$、$E_u\approx H_{aa}-H_{ab}$；$H_{ab}<0$ 时成键轨道低于原子 $1s$ 能级，反键轨道高于它。 $\square$

成键态的电子密度在核间增强，对两核的吸引补偿核间排斥，使 $U(R)$ 出现极小；反键态在核间中点为零，全程排斥。$\mathrm{H_2^+}$ 的 $R_e\approx0.106\ \mathrm{nm}$、解离能约 $2.79\ \mathrm{eV}$；$\mathrm{H_2}$ 的两个电子自旋反平行占据成键轨道（记作 $\sigma_g1s$），$R_e\approx0.074\ \mathrm{nm}$、结合能约 $4.7\ \mathrm{eV}$。电负性差别大时电子转移形成离子键（如 $\mathrm{NaCl}$）；共价键与离子键之间是极性键的连续过渡，同核分子为非极性。

## 2. 转动能级与纯转动光谱

固定电子态并冻结振动后，核的相对运动可先按刚性转子处理。极性分子的纯转动谱位于微波到远红外，等间距的谱线可直接给出转动常数与键长。

!!! abstract "定理 2.1（刚性转子能级）"
    在核间距固定为 $R_e$、忽略振动与离心畸变的刚性转子近似下，设两核质量为 $m_a,m_b$，约化质量 $\mu=m_a m_b/(m_a+m_b)$，转动惯量 $I=\mu R_e^2$。能级与简并度为

    $$E_J=BJ(J+1),\qquad B=\frac{\hbar^2}{2I},\qquad J=0,1,2,\dots,\qquad g_J=2J+1.$$

    其中 $J$ 为转动量子数，$M=-J,\dots,J$ 为角动量沿空间轴的投影量子数。用波数单位记 $\tilde B=B/(hc)=\hbar/(4\pi Ic)$，则 $E_J/(hc)=\tilde B J(J+1)$。

??? note "推导"
    **要证**：刚性转子的能级为 $E_J=\hbar^2J(J+1)/(2I)$，每个 $J$ 有 $2J+1$ 重简并。

    **已知**：固定 $R=R_e$ 时核相对运动的哈密顿量为 $H=L^2/(2I)$；$L^2$ 的本征函数为球谐函数 $Y_{JM}$，本征值 $\hbar^2J(J+1)$，$M=-J,\dots,J$。

    **第一步（哈密顿量）**：刚性转子没有径向动能，球坐标下 $H$ 只含角向部分 $L^2/(2I)$。

    **第二步（本征值）**：以 $Y_{JM}(\theta,\varphi)$ 为共同本征函数，$L^2Y_{JM}=\hbar^2J(J+1)Y_{JM}$，故 $H\psi=E\psi$ 给出 $E_J=\hbar^2J(J+1)/(2I)$。

    **第三步（简并度）**：给定 $J$ 时 $M=-J,\dots,J$ 共 $2J+1$ 个取值，能量不含 $M$，故每个 $J$ 有 $2J+1$ 重简并。

    **结论**：能级随 $J(J+1)$ 上升，基态 $J=0$ 不简并且能量为零；相邻能级能量差 $\hbar^2J/I$ 随 $J$ 增大。 $\square$

对具有永久电偶极矩的极性分子（如 $\mathrm{HCl}$、$\mathrm{HF}$、$\mathrm{CO}$），电偶极选择定则为 $\Delta J=\pm1$、$\Delta M=0,\pm1$。由 $J\leftrightarrow J-1$ 的跃迁波数为

$$\tilde\nu=\frac{E_J-E_{J-1}}{hc}=2\tilde B J,\qquad J=1,2,\dots,$$

故纯转动谱为等间距线系，间隔 $2\tilde B$，第一条线在 $2\tilde B$。同核分子 $\mathrm{H_2}$、$\mathrm{N_2}$、$\mathrm{O_2}$ 无永久电偶极矩，没有纯转动电偶极谱。转动能级间隔为 $10^{-5}$–$10^{-2}\ \mathrm{eV}$，对应微波到远红外。

把化学键视为力常数 $k$ 的弹性杆：转动角速度为 $\omega_{\mathrm r}$ 时离心伸长满足 $\mu\omega_{\mathrm r}^2R=k(R-R_e)$，取 $L^2=J(J+1)\hbar^2$ 得 $R-R_e\approx L^2/(\mu kR_e^3)$，能级修正为

$$E_J=BJ(J+1)-DJ^2(J+1)^2,\qquad D=\frac{\hbar^4}{2\mu^2kR_e^6}.$$

相应谱线为 $\tilde\nu=2\tilde BJ-4\tilde DJ^3$（$\tilde D=D/(hc)$），间隔随 $J$ 略减；通常 $D/B<10^{-4}$，低 $J$ 时可忽略。

## 3. 振动能级与振动光谱

核间距偏离平衡位置时核间势能上升，形成振动能级；其间隔比电子能级小一到两个数量级，对应红外。势能极小附近先取简谐近似，再讨论非谐性与解离。

!!! abstract "定理 3.1（谐振子振动能级）"
    取 $q=R-R_e$，在势能极小附近作简谐近似 $U(R)\approx\frac12 kq^2$，令 $\omega=\sqrt{k/\mu}$。一维谐振子的能级为

    $$E_v=\left(v+\frac12\right)\hbar\omega,\qquad v=0,1,2,\dots,\qquad E_0=\frac12\hbar\omega.$$

    能级等间距 $\hbar\omega$；最低能级高于势阱极小点，称为零点能。记简谐波数 $\tilde\omega_e=\omega/(2\pi c)$。

??? note "推导"
    **要证**：$\left[-\frac{\hbar^2}{2\mu}\frac{\mathrm d^2}{\mathrm dq^2}+\frac12\mu\omega^2q^2\right]\psi=E\psi$ 的本征值为 $(v+\frac12)\hbar\omega$。

    **已知**：$[q,p]=i\hbar$，$p=-i\hbar\,\mathrm d/\mathrm dq$，$\omega=\sqrt{k/\mu}$；满足 $[a,a^\dagger]=1$ 时 $a^\dagger a$ 的本征值为非负整数 $v$。

    **第一步**：定义 $a=\sqrt{\frac{\mu\omega}{2\hbar}}\left(q+\frac{ip}{\mu\omega}\right)$、$a^\dagger=\sqrt{\frac{\mu\omega}{2\hbar}}\left(q-\frac{ip}{\mu\omega}\right)$。由 $[q,p]=i\hbar$ 得 $[a,a^\dagger]=1$。

    **第二步**：反解得 $q=\sqrt{\frac{\hbar}{2\mu\omega}}(a+a^\dagger)$、$p=i\sqrt{\frac{\hbar\mu\omega}{2}}(a^\dagger-a)$。代入 $H=\frac{p^2}{2\mu}+\frac12\mu\omega^2q^2$，化简得 $H=\hbar\omega(a^\dagger a+\frac12)$。

    **第三步**：若 $a^\dagger a|v\rangle=v|v\rangle$，则 $E_v=(v+\frac12)\hbar\omega$；升算符 $a^\dagger$ 与降算符 $a$ 把 $v$ 升降 1，基态由 $a|0\rangle=0$ 确定。

    **结论**：谐振子能级等间距，$E_0=\hbar\omega/2$ 是零点能。 $\square$

电偶极振动跃迁在简谐近似下要求 $\Delta v=\pm1$，只有基频；非谐性使 $\Delta v=\pm1,\pm2,\dots$ 均可能，出现强度迅速减弱的泛频。分子还必须具有永久电偶极矩才有红外活性。

实际 $U(R)$ 在 $R>R_e$ 一侧趋于解离极限 $D_e$、在 $R<R_e$ 一侧更陡，能级不等距并最终导致解离。常用 Morse 势 $U(q)=D_e(1-\mathrm e^{-\beta q})^2$ 近似，$\beta$ 为势阱宽度参数；其能级为

$$E_v=hc\left[\tilde\omega_e\left(v+\frac12\right)-\tilde\omega_e x_e\left(v+\frac12\right)^2\right],\qquad \tilde\omega_e x_e=\frac{\tilde\omega_e^2}{4\tilde D_e},$$

其中 $x_e\ll1$ 为无量纲非谐常数，$\tilde D_e=D_e/(hc)$。由此，由 $v=0$ 到 $v'$ 的跃迁波数为 $\tilde\nu(v'\leftarrow0)=v'\tilde\omega_e-v'(v'+1)\tilde\omega_e x_e$。零点能修正解离能：$D_0=D_e-E_0$；简谐近似下 $D_0\approx D_e-\frac12 hc\tilde\omega_e$，故由 $v=0$ 出发的实验解离能总小于势阱深度。振动间隔 $hc\tilde\omega_e\sim0.02$–$0.5\ \mathrm{eV}$，主要落在红外。

## 4. 振转光谱与电子–振动–转动光谱

振动跃迁常伴随转动跃迁，形成带源明确的振转带；电子态之间的跃迁则把电子、振动、转动三层结构叠成电子带系。先讨论同一电子态内的振转带。

在振动上、下能级转动常数近似相等的条件下，同一电子态内

$$E(v,J)/(hc)=\tilde\omega_e\left(v+\frac12\right)+\tilde B J(J+1),$$

电偶极选择定则为 $\Delta v=\pm1$、$\Delta J=\pm1$。由下能级 $J$ 到上能级 $J'=J+1$ 的 R 支与到 $J'=J-1$ 的 P 支的波数为

$$\tilde\nu_R=\tilde\nu_v+2\tilde B(J+1),\qquad \tilde\nu_P=\tilde\nu_v-2\tilde B J,$$

其中 $\tilde\nu_v$ 为振动带源。$\Delta J=0$ 禁戒，带源处无谱线；两支各以 $2\tilde B$ 等间距，带源两侧最近两条线间距 $4\tilde B$。若上下振动能级的 $\tilde B$ 不等，则出现二次项，支内谱线不等距并在弯折处形成带头。

!!! abstract "定义 4.1（分子电子态符号）"
    在轴对称场中 $\Lambda=\left|\sum_i\lambda_i\right|$ 是好量子数，$\lambda_i$ 为单电子轨道角动量在核间轴上的投影量子数；$\Lambda=0,1,2,\dots$ 分别记为 $\Sigma,\Pi,\Delta,\Phi,\dots$。总自旋量子数为 $S$，自旋多重度 $2S+1$ 写在左上角。计入自旋–轨道耦合后，记自旋沿轴的投影量子数为 $M_S$，总投影量子数 $\Omega=|\Lambda+M_S|$ 写在右下角，态符号写作 $^{2S+1}\Lambda_\Omega$。同核双原子分子另加中心反演宇称 $g/u$，$\Sigma$ 态加镜面反射标号 $\pm$；$X$ 表示基态。

    例如 $\mathrm{H_2}$ 基态为 $X^1\Sigma_g^+$，$\mathrm{N_2}$ 基态为 $X^1\Sigma_g^+$，$\mathrm{O_2}$ 基态为 $X^3\Sigma_g^-$，$\mathrm{NO}$ 基态为 $X^2\Pi$。满支壳层贡献 $\Lambda=0$、$S=0$，可整体忽略；给定电子组态可耦合出若干分子态，Hund 规则决定基态。

电子态跃迁比核运动快，可看作核间距在跃迁瞬间不变。记电子态波函数为 $\psi_e(\boldsymbol r;R)$、振动波函数为 $\chi_v(R)$，在 Born–Oppenheimer 近似下总波函数为 $\psi_e\chi_v$。

!!! abstract "命题 4.2（Franck–Condon 原理）"
    在电子–振动跃迁中，电偶极矩阵元近似分解为电子跃迁偶极矩与振动重叠积分的乘积。电子跃迁瞬间核间距近似不变（垂直跃迁），两个振动态之间的跃迁强度正比于 Franck–Condon 因子

    $$\left|\langle\chi'_{v'}|\chi''_{v''}\rangle\right|^2.$$

    上下势能曲线极小位置相近时，$v'=v''$ 的谱带最强；极小位置相差较大时，主要跃迁到 $v'$ 较大的能级。

??? note "推导"
    **要证**：在 Born–Oppenheimer 近似与 Condon 近似下，电子–振动跃迁强度正比于 $|\langle\chi'_{v'}|\chi''_{v''}\rangle|^2$，且跃迁以垂直跃迁为主。

    **已知**：（1）总波函数 $\Psi=\psi_e(\boldsymbol r;R)\chi_v(R)$；（2）电偶极跃迁矩阵元为 $\langle\Psi'|\boldsymbol\mu|\Psi''\rangle$，$\boldsymbol\mu$ 为电偶极算符；（3）电子跃迁偶极矩 $\boldsymbol\mu_e(R)$ 在 $R_e$ 附近随 $R$ 缓变，可近似取常值（Condon 近似）。

    **第一步（分离坐标）**：分离电子与核坐标，电子矩阵元只依赖 $R$，振动部分给出重叠积分 $\langle\chi'_{v'}|\chi''_{v''}\rangle$。

    **第二步（Condon 近似）**：取 $\boldsymbol\mu_e(R)\approx\boldsymbol\mu_e(R_e)$，矩阵元化为 $\langle\chi'_{v'}|\boldsymbol\mu_e(R_e)|\chi''_{v''}\rangle$，跃迁强度正比于 $|\langle\chi'_{v'}|\chi''_{v''}\rangle|^2$。

    **第三步（垂直跃迁）**：电子运动远快于核运动，跃迁瞬间 $R$ 近似不变，垂直跃迁对应上下势能曲线在同一 $R$ 处的能量差；上下势能曲线极小位置相近时相邻振动能级的重叠最大。

    **结论**：谱带强度由振动重叠积分决定；极小位置相差较大时，高 $v'$ 的 Franck–Condon 因子更大。 $\square$

电子态跃迁的波数为

$$\tilde\nu=\tilde\nu_e+\frac{E_{v'}-E_{v''}}{hc}+\tilde B'J'(J'+1)-\tilde B''J''(J''+1),\qquad \tilde\nu_e=\frac{E_{e'}-E_{e''}}{hc},$$

其中 $E_{e'},E_{e''}$ 为上下电子态势能极小值，$E_{v'},E_{v''}$ 为相应振动态能量，$\tilde B',\tilde B''$ 与 $J',J''$ 分别为上下电子态的转动常数与转动量子数。记电子–振动带源 $\tilde\nu_{ev}=\tilde\nu_e+(E_{v'}-E_{v''})/(hc)$。电偶极选择定则为 $\Delta S=0$、$\Delta \Lambda=0,\pm1$、$\Delta J=0,\pm1$（$0\leftrightarrow0$ 禁戒）、$\Delta v=0,\pm1,\dots$，同核分子还要求 $g\leftrightarrow u$。按 $\Delta J$ 分为 P、Q、R 支；令 $J$ 为下能级转动量子数，有

$$\tilde\nu_R=\tilde\nu_{ev}+2\tilde B'+(3\tilde B'-\tilde B'')J+(\tilde B'-\tilde B'')J^2,$$

$$\tilde\nu_P=\tilde\nu_{ev}-(\tilde B'+\tilde B'')J+(\tilde B'-\tilde B'')J^2,$$

$$\tilde\nu_Q=\tilde\nu_{ev}+(\tilde B'-\tilde B'')(J^2+J).$$

若上下电子态均为 $^1\Sigma$，则通常只有 P、R 支而没有 Q 支。谱带按 $(v',v'')$ 标记，$\Delta v$ 相同的带组成带序，若干带序组成带系。

## 5. 拉曼散射

吸收和发射谱对应完整光子的得失；拉曼散射以虚能级为中介，让散射光子留下分子能级差的印记，因此能探测红外禁戒的跃迁。

!!! abstract "定义 5.1（拉曼散射与拉曼位移）"
    波数 $\tilde\nu_i$ 的单色光被散射后，除波数不变的瑞利线外，还在两侧出现拉曼线：波长变长的 Stokes 线 $\tilde\nu_s=\tilde\nu_i-\Delta\tilde\nu$ 和波长变短的反 Stokes 线 $\tilde\nu_{as}=\tilde\nu_i+\Delta\tilde\nu$。位移 $\Delta\tilde\nu=|E_f-E_i|/(hc)$ 仅由分子初末能级差决定，与入射波数无关。

极化率机制：入射场 $\boldsymbol E(t)=\boldsymbol E_0\cos 2\pi\nu_i t$ 在分子中感生偶极矩 $\boldsymbol p=\boldsymbol\alpha\cdot\boldsymbol E$，$\boldsymbol\alpha$ 为极化率张量，$\nu_i=c\tilde\nu_i$。振动使极化率按 $\alpha(q)=\alpha_0+(\partial\alpha/\partial q)_0q+\cdots$ 调制，$q$ 以频率 $\nu_v$ 周期变化，于是 $p$ 含 $\nu_i$、$\nu_i-\nu_v$、$\nu_i+\nu_v$ 三个分量，分别对应瑞利、Stokes 与反 Stokes 散射。由此，振动拉曼活性的条件是 $(\partial\alpha/\partial q)_0\ne0$；永久电偶极矩不是必要条件，所以同核分子 $\mathrm{H_2}$、$\mathrm{N_2}$、$\mathrm{O_2}$ 无纯转动红外吸收，却有拉曼谱。转动拉曼来自极化率的各向异性。

!!! abstract "命题 5.2（拉曼选择定则）"
    纯转动拉曼的选择定则为 $\Delta J=0,\pm2$，其中 $\Delta J=0$ 对应瑞利散射，$\Delta J=\pm2$ 给出 Stokes 与反 Stokes 转动线。振动拉曼在简谐近似下 $\Delta v=\pm1$，非谐时 $\Delta v=\pm1,\pm2,\dots$ 均可。刚性转子下，设 $J$ 为较低能级的量子数，Stokes 线 $J\to J+2$ 与反 Stokes 线 $J+2\to J$ 的位移大小均为

    $$\Delta\tilde\nu=4\tilde B\left(J+\frac32\right),\qquad J=0,1,2,\dots,$$

    第一条线距瑞利线 $6\tilde B$，相邻线间隔 $4\tilde B$。

??? note "推导"
    **要证**：上述纯转动拉曼位移公式与 $6\tilde B$、$4\tilde B$ 的间隔。

    **已知**：（1）$E_J/(hc)=\tilde B J(J+1)$；（2）拉曼散射由极化率张量描述，其转动依赖含秩 2 分量，选择定则为 $\Delta J=0,\pm2$，$\Delta J=0$ 为瑞利散射；（3）入射波数为 $\tilde\nu_i$。

    **第一步（能级差）**：对 $J\to J+2$，能量差 $\Delta E=hc\tilde B[(J+2)(J+3)-J(J+1)]=hc\tilde B(4J+6)$。

    **第二步（Stokes 位移）**：分子吸收同量能量，散射光子损失 $\Delta E$，故 $\tilde\nu_s-\tilde\nu_i=-\tilde B(4J+6)$，位移大小为 $4\tilde B(J+\frac32)$。

    **第三步（反 Stokes 与谱线间隔）**：对反 Stokes 线 $J+2\to J$，分子把同量能量交给光子，位移大小相同而符号相反；相邻 $J$ 的位移差为 $4\tilde B$，$J=0$ 给出第一条 $6\tilde B$。

    **结论**：转动拉曼谱线以 $4\tilde B$ 等间距，第一条距瑞利线 $6\tilde B$，间隔为纯转动红外谱（$2\tilde B$）的两倍。 $\square$

振动拉曼带以 $0\to1$ 的 Stokes 线最强；高分辨下可分为 $S$（$\Delta J=+2$）、$Q$（$\Delta J=0$）、$O$（$\Delta J=-2$）三支，$S$、$O$ 的第一条线距 $Q$ 支 $6\tilde B$，支内间隔 $4\tilde B$。室温振动激发态布居少，故振动反 Stokes 线很弱；转动能级布居较均匀，故转动 Stokes 与反 Stokes 强度接近。

## 6. 能级尺度与光谱应用

把三类运动放在同一能量尺度上，可以快速判断一条分子谱线属于哪一种跃迁，以及它能提供什么参数。

| 运动 | 典型能量 | 典型谱区 | 由谱线可得 |
| :--- | :--- | :--- | :--- |
| 电子 | $1$–$10\ \mathrm{eV}$ | 可见–紫外 | 电子态与势能曲线 |
| 振动 | $0.02$–$0.5\ \mathrm{eV}$ | 红外 | 力常数、非谐常数 |
| 转动 | $10^{-5}$–$10^{-2}\ \mathrm{eV}$ | 远红外–微波 | 转动惯量、键长 |

因此能量尺度满足电子 $\gg$ 振动 $\gg$ 转动。由纯转动谱间隔 $2\tilde B$ 得 $I$ 与 $R_e$；由基频与泛频可定出简谐波数 $\tilde\omega_e$ 与非谐常数 $x_e$，进而 $k=\mu(2\pi c\tilde\omega_e)^2$（$\tilde\omega_e$ 用 $\mathrm{m^{-1}}$）。同位素替换只改变 $\mu$，不改变 $k$ 与 $R_e$，故 $\tilde\omega_e\propto\mu^{-1/2}$、$\tilde B\propto\mu^{-1}$，由此产生同位素位移，可用来识别样品中的同位素。

热布居：记 $n_v$ 为振动能级布居数，振动能级非简并，$n_1/n_0=\mathrm e^{-hc\tilde\nu_{01}/(k_{\mathrm B}T)}$，$k_{\mathrm B}$ 为玻尔兹曼常数，$\tilde\nu_{01}$ 为基频波数；对 $\mathrm{HCl}$ 取 $\tilde\nu_{01}\approx2886\ \mathrm{cm^{-1}}$，室温 $k_{\mathrm B}T\approx208.5\ \mathrm{cm^{-1}}$，得 $n_1/n_0\approx9\times10^{-7}$，故室温红外振动吸收几乎都从 $v=0$ 出发。转动能级简并度 $2J+1$，记 $n_J$ 为转动能级布居数，则 $n_J/n_0=(2J+1)\mathrm e^{-hc\tilde B J(J+1)/(k_{\mathrm B}T)}$，$300\ \mathrm{K}$ 时 $k_{\mathrm B}T\approx208.5\ \mathrm{cm^{-1}}$，多条转动线同时出现，最强线并非第一条。

分子光谱对每个分子都是独特的“指纹”，可用于成分分析、天体光谱、大气监测与等离子体诊断；拉曼与红外互补，可覆盖同核与异核分子。

## 例题

!!! example "例 7.1（HCl 的转动常数与键长）"
    已知 $\mathrm{H}^{35}\mathrm{Cl}$ 的纯转动谱线间隔为 $20.88\ \mathrm{cm^{-1}}$，约化质量取 $1.63\times10^{-27}\ \mathrm{kg}$，求转动常数 $\tilde B$、转动惯量 $I$ 与平衡核间距 $R_e$。

??? note "解答"
    谱线间隔等于 $2\tilde B$，故 $\tilde B=10.44\ \mathrm{cm^{-1}}$。由 $\tilde B=\hbar/(4\pi Ic)$ 得

    $$I=\frac{\hbar}{4\pi\tilde B c}=2.68\times10^{-47}\ \mathrm{kg\,m^2}.$$

    再由 $I=\mu R_e^2$ 得 $R_e=\sqrt{I/\mu}\approx1.28\times10^{-10}\ \mathrm{m}=0.128\ \mathrm{nm}$。

!!! example "例 7.2（基频与泛频定力常数）"
    已知 $\mathrm{H}^{35}\mathrm{Cl}$ 的基频带位于 $2886.19\ \mathrm{cm^{-1}}$，第一泛频带位于 $5668.53\ \mathrm{cm^{-1}}$。由 $\tilde\nu(v'\leftarrow0)=v'\tilde\omega_e-v'(v'+1)\tilde\omega_e x_e$ 求 $\tilde\omega_e$、$x_e$，并估算力常数（取 $\mu=1.63\times10^{-27}\ \mathrm{kg}$）。

??? note "解答"
    取 $v'=1,2$：$2886.19=\tilde\omega_e(1-2x_e)$，$5668.53=2\tilde\omega_e(1-3x_e)$。第二式除以 2 后与第一式相减，得 $\tilde\omega_e x_e=51.93\ \mathrm{cm^{-1}}$；代回得 $\tilde\omega_e=2990.0\ \mathrm{cm^{-1}}$，$x_e=0.0174$。

    由 $k=\mu(2\pi c\tilde\omega_e)^2$，取 $\tilde\omega_e=2.990\times10^5\ \mathrm{m^{-1}}$，得 $k\approx5.2\times10^2\ \mathrm{N\,m^{-1}}$。

## 习题

1. $\mathrm{CO}$ 的转动常数 $\tilde B=1.931\ \mathrm{cm^{-1}}$，约化质量 $\mu=1.139\times10^{-26}\ \mathrm{kg}$。求转动惯量与平衡核间距。
2. $\mathrm{H_2}$ 的力常数取 $k=575\ \mathrm{N\,m^{-1}}$，约化质量 $\mu=8.30\times10^{-28}\ \mathrm{kg}$，势阱深度 $D_e=4.75\ \mathrm{eV}$。求简谐波数 $\tilde\omega_e$、零点能与实验解离能 $D_0$（忽略非谐修正）。
3. $\mathrm{N_2}$ 的转动常数 $\tilde B=1.998\ \mathrm{cm^{-1}}$。求纯转动拉曼第一条 Stokes 线的拉曼位移与谱线间隔，并说明 $\mathrm{N_2}$ 为什么没有纯转动红外吸收谱。

??? note "习题答案"
    **1.** $I=\hbar/(4\pi\tilde B c)=1.45\times10^{-46}\ \mathrm{kg\,m^2}$，$R_e=\sqrt{I/\mu}=1.13\times10^{-10}\ \mathrm{m}=0.113\ \mathrm{nm}$。

    **2.** $\omega=\sqrt{k/\mu}=8.32\times10^{14}\ \mathrm{s^{-1}}$，$\tilde\omega_e=\omega/(2\pi c)=4.42\times10^5\ \mathrm{m^{-1}}=4418\ \mathrm{cm^{-1}}$；$E_0=\frac12hc\tilde\omega_e\approx0.274\ \mathrm{eV}$，$D_0=D_e-E_0\approx4.48\ \mathrm{eV}$。

    **3.** 第一条 Stokes 线取 $J=0\to2$，位移 $6\tilde B=11.99\ \mathrm{cm^{-1}}$，间隔 $4\tilde B=7.99\ \mathrm{cm^{-1}}$。$\mathrm{N_2}$ 同核且无永久电偶极矩，电偶极转动跃迁禁戒；拉曼由极化率各向异性产生，故仍可观测。

## 相关页面

- 先修：[原子物理](../quantum/atomic-physics.md)：原子能级、选择定则与分子光谱概览。
- 后续：[固体物理初步](solid-state.md)：从分子到晶体。
- 相关：[量子技术：通信、计算与测量](../quantum/quantum-tech.md)：激光光谱与量子精密测量。
- 本区：[原子模型的发展](atomic-models.md)（原子轨道与化学键）、[X 射线谱与 Moseley 定律](x-rays.md)（内壳层谱学）
