# 双原子分子的结构与光谱

双原子分子由两个原子核与核外电子在库仑相互作用下束缚而成，是最简单的分子体系。本页从玻恩–奥本海默近似下的化学键图像出发，建立转动、振动与电子能级的量子描述，再把它们落到远红外、红外、可见–紫外和拉曼散射谱上。读完后应能从谱线间隔与强度反推键长、力常数、解离能与电子态对称性。

!!! tip "前置与后续"
    前置：[薛定谔方程](../quantum/schrodinger.md)（定态问题与一维谐振子）、[原子物理](../quantum/atomic-physics.md)（原子能级与光谱）、[量子力学·角动量](../qm/angular-momentum.md)（角动量本征值）。
    后续：[量子力学·微扰与散射](../qm/perturbation-scattering.md)（跃迁与选择定则）、[对称性与守恒律](../qm/symmetry-conservation.md)（分子态对称性）、[量子技术](../quantum/quantum-tech.md)（激光光谱与量子技术）。

## 1. 化学键与玻恩–奥本海默近似

分子中电子和核的运动在时间尺度上分离，这是把复杂多体问题拆成电子结构与核运动两步的关键。

!!! abstract "定义 1.1（玻恩–奥本海默近似）"
    电子质量远小于原子核质量（$m_{\mathrm e}\ll M$），电子运动比核运动快三到五个数量级。近似取核固定：对给定核间距 $R$ 解电子方程得 $E_e(R)$，再加上核间排斥

    $$V_{NN}(R)=\frac{Z_aZ_b e^2}{4\pi\varepsilon_0 R},\qquad U(R)=E_e(R)+V_{NN}(R).$$

    把 $U(R)$ 作为核运动的势能；不同电子态对应不同的势能曲线。

共价键的最简单模型是 $\mathrm{H_2^+}$：一个电子在两个质子之间运动。取两个氢原子 $1s$ 轨道的线性组合（LCAO），变分法给出成键与反键两条分子轨道。

!!! abstract "命题 1.2（LCAO 成键与反键轨道）"
    设 $u_a=u_{1s}(r_a)$、$u_b=u_{1s}(r_b)$，重叠积分 $S=\int u_a u_b\,d\tau$，库仑积分 $J=\langle u_a|H|u_a\rangle$，交换积分 $K=\langle u_a|H|u_b\rangle$。则

    $$\psi_{\mathrm g}=\frac{u_a+u_b}{\sqrt{2+2S}},\quad E_{\mathrm g}=\frac{J+K}{1+S};\qquad \psi_{\mathrm u}=\frac{u_a-u_b}{\sqrt{2-2S}},\quad E_{\mathrm u}=\frac{J-K}{1-S}.$$

    同核情形重叠积分 $S>0$，成键轨道在核间无节点，反键轨道在核间中点有节点。

??? note "推导"
    **要证**：上述波函数归一化，且能量分别取 $E_{\mathrm g}=(J+K)/(1+S)$、$E_{\mathrm u}=(J-K)/(1-S)$。

    **已知**：1. $H$ 为单电子哈密顿量；2. $u_a,u_b$ 实且归一，$\langle u_a|u_b\rangle=S$；3. 同核对称性给出 $\langle u_b|H|u_b\rangle=J$、$\langle u_a|H|u_b\rangle=\langle u_b|H|u_a\rangle=K$。

    **第一步**：令 $\psi=c_a u_a+c_b u_b$。成键态交换 $a\leftrightarrow b$ 后不变，故 $c_a=c_b$；反键态交换后变号，故 $c_a=-c_b$。归一化给出 $c_a=1/\sqrt{2(1\pm S)}$，即上述 $\psi_{\mathrm g,u}$。

    **第二步**：计算 $\langle\psi|H|\psi\rangle/\langle\psi|\psi\rangle$。成键态的矩阵元为 $J+J+2K$、归一化分母为 $2(1+S)$，得 $E_{\mathrm g}$；反键态把 $K\to-K$、$S\to-S$，得 $E_{\mathrm u}$。

    **结论**：若忽略重叠 $S$，则 $E_{\mathrm g}\approx J+K$、$E_{\mathrm u}\approx J-K$。在 $\mathrm{H_2^+}$ 的平衡距离附近 $K<0$，所以成键轨道能量低于原子 $1s$ 能级，反键轨道高于它。$\square$

成键态 $\psi_{\mathrm g}$ 的电子密度在两核之间增强，同时对两个核产生吸引、补偿核间排斥，使 $U(R)$ 出现极小；反键态 $\psi_{\mathrm u}$ 在两核连线中点为零（节面垂直键轴），全程排斥。$\mathrm{H_2^+}$ 的 $R_e\approx0.106\ \mathrm{nm}$、解离能约 $2.79\ \mathrm{eV}$；$\mathrm{H_2}$ 的两个电子自旋反平行占据 $\sigma_{\mathrm g}1s$，$R_e\approx0.074\ \mathrm{nm}$、结合能约 $4.7\ \mathrm{eV}$，束缚更紧。

当两个原子的电负性差别很大时，电子转移形成正负离子，库仑吸引给出离子键（如 $\mathrm{NaCl}$）；电子亲和势与电离能之差决定离子对的能量起点。共价键与离子键之间是极性键的连续过渡，同核分子为非极性。泡利原理与轨道交叠还给出共价键的饱和性与方向性：一个原子能形成的共价键数由未配对价电子数决定，成键方向由轨道最大交叠方向决定。

## 2. 转动能级与纯转动光谱

在电子态确定后，核的转动可先冻结振动。刚性转子模型的两个参数——约化质量与平衡核间距——决定全部纯转动谱。

!!! abstract "定理 2.1（刚性转子能级）"
    折合质量 $\mu=m_a m_b/(m_a+m_b)$，转动惯量 $I=\mu R_e^2$。刚性转子的能级与简并度为

    $$E_J=BJ(J+1),\qquad B=\frac{\hbar^2}{2I},\qquad J=0,1,2,\dots,\qquad g_J=2J+1.$$

    若改用波数单位，令 $\tilde B=B/(hc)=\hbar/(4\pi I c)$，则 $E_J/(hc)=\tilde B J(J+1)$。

??? note "推导"
    **要证**：$E_J=\hbar^2J(J+1)/(2I)$，$J=0,1,2,\dots$，且能级 $2J+1$ 重简并。

    **已知**：1. 固定 $R=R_e$ 时核相对运动的哈密顿量为 $H=L^2/(2I)$；2. 角动量平方的本征函数为球谐函数 $Y_{JM}$，本征值 $\hbar^2J(J+1)$，$M=-J,\dots,J$。

    **第一步**：刚性转子没有径向动能，球坐标下 $H$ 只含角向部分 $L^2/(2I)$，其中 $L^2=-\hbar^2[\frac{1}{\sin\theta}\partial_\theta(\sin\theta\partial_\theta)+\frac{1}{\sin^2\theta}\partial_\varphi^2]$。

    **第二步**：以 $Y_{JM}(\theta,\varphi)$ 为共同本征函数，$H\psi=E\psi$ 直接给出 $E_J=\hbar^2J(J+1)/(2I)$；能量不含 $M$，故每个 $J$ 有 $2J+1$ 个简并态。

    **结论**：转动能级随 $J(J+1)$ 上升，相邻间隔 $E_J-E_{J-1}=\hbar^2J/I$ 随 $J$ 增大，但电偶极允许的相邻跃迁给出等间距的谱线。$\square$

对具有永久电偶极矩的极性分子（如 $\mathrm{HCl}$、$\mathrm{HF}$、$\mathrm{CO}$），电偶极选择定则为 $\Delta J=\pm1$、$\Delta M=0,\pm1$。相邻能级 $J\leftrightarrow J-1$ 的跃迁波数为

$$\tilde\nu=\frac{E_J-E_{J-1}}{hc}=2\tilde B J,\qquad J=1,2,\dots,$$

对应能量为 $2BJ$。因此纯转动谱是等间距的，间隔为 $2\tilde B$（能量单位 $2B$），第一条线位于 $2\tilde B$。同核分子如 $\mathrm{H_2}$、$\mathrm{N_2}$、$\mathrm{O_2}$ 无永久电偶极矩，没有纯转动电偶极谱，但仍可观测拉曼谱。

转动能级的间隔一般在 $10^{-4}$–$10^{-2}\ \mathrm{eV}$，对应微波到远红外。室温 $k_BT\approx208.5\ \mathrm{cm^{-1}}$ 远大于多数双原子分子的转动间隔，因此多个 $J$ 能级都有布居。

!!! abstract "命题 2.2（离心畸变）"
    把化学键视为力常数 $k$ 的弹性杆。转动时的离心伸长满足 $\mu\omega^2R=k(R-R_e)$，即 $R-R_e\approx L^2/(\mu kR_e^3)$。取 $L^2=J(J+1)\hbar^2$，转动能级修正为

    $$E_J=BJ(J+1)-DJ^2(J+1)^2,\qquad D=\frac{\hbar^4}{2\mu^2kR_e^6},$$

    相应谱线为

    $$\tilde\nu=2\tilde B J-4\tilde D J^3,\qquad \tilde D=\frac{D}{hc}=\frac{\hbar^3}{4\pi k\mu^2R_e^6c}=\frac{4\tilde B^3}{\tilde\omega_e^2},$$

    故谱线间隔随 $J$ 增大而略减。通常 $\tilde D/\tilde B<10^{-4}$，低 $J$ 时可忽略。

## 3. 振动能级与振动光谱

核间距变化对应振动。势能极小附近为抛物线，振幅增大后非谐项使能级不等距并最终导致解离。

!!! abstract "定理 3.1（谐振子振动能级）"
    令 $q=R-R_e$，$U(R)\approx\frac12 kq^2$，$\omega=\sqrt{k/\mu}$。谐振子的能级为

    $$E_v=\left(v+\frac12\right)\hbar\omega,\qquad v=0,1,2,\dots,\qquad E_0=\frac12\hbar\omega.$$

    能级等间距 $\hbar\omega$；最低能高于势能极小点，称为零点能。

??? note "推导"
    **要证**：$[-\frac{\hbar^2}{2\mu}\frac{d^2}{dq^2}+\frac12\mu\omega^2q^2]\psi=E\psi$ 的本征值为 $(v+\frac12)\hbar\omega$。

    **已知**：1. $[q,p]=i\hbar$，$p=-i\hbar\,d/dq$；2. $\omega=\sqrt{k/\mu}$；3. 满足 $[a,a^\dagger]=1$ 时 $a^\dagger a$ 的本征值是非负整数 $v$。

    **第一步**：定义 $a=\sqrt{\frac{\mu\omega}{2\hbar}}(q+\frac{ip}{\mu\omega})$、$a^\dagger=\sqrt{\frac{\mu\omega}{2\hbar}}(q-\frac{ip}{\mu\omega})$。由 $[q,p]=i\hbar$ 可得 $[a,a^\dagger]=1$。

    **第二步**：反解得 $q=\sqrt{\frac{\hbar}{2\mu\omega}}(a+a^\dagger)$、$p=i\sqrt{\frac{\hbar\mu\omega}{2}}(a^\dagger-a)$。代入 $H=\frac{p^2}{2\mu}+\frac12\mu\omega^2q^2$，化简为 $H=\hbar\omega(a^\dagger a+\frac12)$。

    **第三步**：若 $a^\dagger a|v\rangle=v|v\rangle$，则 $E_v=(v+\frac12)\hbar\omega$；升算符 $a^\dagger$ 与降算符 $a$ 把 $v$ 升降 1，基态由 $a|0\rangle=0$ 确定。

    **结论**：谐振子能级等间距，$E_0=\hbar\omega/2$ 是零点能。$\square$

!!! abstract "命题 3.2（非谐振修正）"
    实际势能曲线在 $q>0$ 一侧趋于解离极限，在 $q<0$ 一侧更陡；常用 Morse 势 $U(q)=D_e(1-e^{-aq})^2$ 近似，$D_e$ 为势阱深度。其能级为

    $$E_v=hc\left[\tilde\omega_e\left(v+\frac12\right)-\tilde\omega_e x_e\left(v+\frac12\right)^2\right],\qquad \tilde\omega_e=\frac{\omega}{2\pi c},\quad x_e\ll1,$$

    且 Morse 势给出 $\tilde\omega_e x_e=\tilde\omega_e^2/(4\tilde D_e)$，其中 $\tilde D_e=D_e/(hc)$。

选择定则：谐振近似下电偶极振动跃迁要求 $\Delta v=\pm1$，只有基频；非谐性使 $\Delta v=\pm1,\pm2,\dots$ 均可能，出现强度迅速减弱的泛频。分子还须有永久电偶极矩才有红外活性。

零点能修正解离能：$D_0=D_e-E_0$，忽略非谐时 $D_0\approx D_e-\frac12\hbar\omega_e$，故实验解离能总小于势阱深度。振动间隔为 $\hbar\omega_e\sim0.02$–$0.5\ \mathrm{eV}$（波数数百至数千 $\mathrm{cm^{-1}}$），落在近红外。

## 4. 振转光谱与电子–振动–转动光谱

振动跃迁往往伴随转动跃迁，形成带心明确的振转带；电子态之间的跃迁则把电子、振动、转动三层结构叠成电子带系。

同一电子态内取 $E(v,J)=\hbar\omega_e(v+\frac12)+BJ(J+1)$，选择定则 $\Delta v=\pm1$、$\Delta J=\pm1$。由下能级 $J$ 到上能级 $J'=J+1$ 的 R 支与到 $J'=J-1$ 的 P 支的波数为

$$\tilde\nu_R=\tilde\nu_v+2\tilde B(J+1),\qquad \tilde\nu_P=\tilde\nu_v-2\tilde B J.$$

$\Delta J=0$ 禁戒，带心（带源）$\tilde\nu_v$ 处无谱线；两支各以 $2\tilde B$ 等间距，带心两侧最近两条线间隔 $4\tilde B$。若上下振动能级的 $\tilde B'$ 与 $\tilde B''$ 不等，则出现二次项，支内谱线不等距并在弯折处形成带头。

电子态跃迁比核运动快，可看作核坐标在瞬间保持不变。

!!! abstract "命题 4.1（Franck–Condon 原理）"
    电偶极跃迁中电子跃迁瞬间核间距与核动量近似不变，即垂直跃迁。两个电子-振动能级间跃迁的强度正比于振动重叠积分的平方

    $$\left|\langle\psi'_{v'}|\psi''_{v''}\rangle\right|^2,$$

    称为 Franck–Condon 因子。上下势能曲线极小位置相近时，$v'=v''$ 的谱带最强；极小位置相差较大时，主要跃迁到 $v'$ 较大的能级。

电子态间的波数为

$$\tilde\nu=\tilde\nu_e+\frac{E_{v'}-E_{v''}}{hc}+\tilde B'J'(J'+1)-\tilde B''J''(J''+1),\qquad \tilde\nu_e=\frac{E_{e'}-E_{e''}}{hc}.$$

选择定则为 $\Delta S=0$、$\Delta\Lambda=0,\pm1$、$\Delta J=0,\pm1$（$0\leftrightarrow0$ 禁戒）、$\Delta v=0,\pm1,\dots$；同核与异核分子都有电子谱，与红外振转谱不同。按 $\Delta J$ 分为 R、P、Q 三支；令下能级量子数为 $J$，有

$$\tilde\nu_R=\tilde\nu_{ev}+2\tilde B'+(3\tilde B'-\tilde B'')J+(\tilde B'-\tilde B'')J^2,$$

$$\tilde\nu_P=\tilde\nu_{ev}-(\tilde B'+\tilde B'')J+(\tilde B'-\tilde B'')J^2,$$

$$\tilde\nu_Q=\tilde\nu_{ev}+(\tilde B'-\tilde B'')(J^2+J).$$

若上下电子态均为 $^1\Sigma$，则通常只有 P、R 支而没有 Q 支。谱带按 $(v',v'')$ 标记；$\Delta v$ 相同的谱带组成带序，例如 $(0,0)$、$(1,1)$、$(2,2)$ 属同一序；多个带序收集成带系。由 $\tilde B'$ 与 $\tilde B''$ 的大小可判断带头在红端还是紫端。

分子电子态用小写希腊字母标记单电子轨道，用大写标记总轨道角动量。

!!! abstract "定义 4.2（分子电子态符号）"
    在轴对称场中 $\Lambda=|\sum_i\lambda_i|$ 是好量子数，$\Lambda=0,1,2,\dots$ 分别记为 $\Sigma,\Pi,\Delta,\Phi,\dots$；多重度 $2S+1$ 写在左上角。计入自旋–轨道耦合后，以 $\Sigma=M_S$ 表示自旋的轴向分量，$\Omega=|\Lambda+\Sigma|$ 写在右下角，态符号写作 $^{2S+1}\Lambda_\Omega$。同核双原子分子另加中心反演宇称 $g/u$，$\Sigma$ 态加镜面反射 $\pm$。

    例如 $\mathrm{H_2}$ 基态为 $X^1\Sigma_g^+$，$\mathrm{N_2}$ 基态为 $X^1\Sigma_g^+$，$\mathrm{O_2}$ 基态为 $X^3\Sigma_g^-$，$\mathrm{NO}$ 基态为 $X^2\Pi$。满支壳层贡献 $\Lambda=0$、$S=0$，可整体忽略；给定电子组态可耦出若干分子态，Hund 规则决定基态。

## 5. 拉曼散射

吸收和发射谱对应完整光子的得失；拉曼散射则以虚能级为中介，让散射光子留下分子能级差的印记，因此能探测红外禁戒的跃迁。

!!! abstract "定义 5.1（拉曼散射与拉曼位移）"
    波数 $\tilde\nu_i$ 的单色光被散射后，除波数不变的瑞利线外，还在两侧出现拉曼线：波长变长的 Stokes 线 $\tilde\nu_s=\tilde\nu_i-\Delta\tilde\nu$ 和波长变短的反 Stokes 线 $\tilde\nu_{as}=\tilde\nu_i+\Delta\tilde\nu$。位移 $\Delta\tilde\nu=|E_f-E_i|/(hc)$ 仅由分子初末能级差决定，与入射波数无关。

极化率机制：入射场 $\boldsymbol E(t)=\boldsymbol E_0\cos2\pi\nu_i t$ 在分子中感生偶极矩 $\boldsymbol p=\boldsymbol\alpha\cdot\boldsymbol E$。振动使极化率按 $\alpha(q)=\alpha_0+(\partial\alpha/\partial q)_0q+\cdots$ 调制，$q$ 以频率 $\nu_v$ 周期变化，于是 $p$ 含 $\nu_i$、$\nu_i-\nu_v$、$\nu_i+\nu_v$ 三个分量，分别对应瑞利、Stokes 与反 Stokes 散射。可见振动拉曼活性的条件是 $(\partial\alpha/\partial q)_0\ne0$；永久电偶极矩不是必要条件，所以同核分子 $\mathrm{H_2}$、$\mathrm{N_2}$、$\mathrm{O_2}$ 也有拉曼谱。转动拉曼来自极化率的各向异性。

!!! abstract "命题 5.2（拉曼选择定则）"
    纯转动拉曼的转动选择定则为 $\Delta J=0,\pm2$；振动拉曼在简谐近似下 $\Delta v=\pm1$，非谐时 $\Delta v=\pm1,\pm2,\dots$ 均可。刚性转子下，设 $J$ 为较低能级的量子数，Stokes 线 $J\to J+2$ 与反 Stokes 线 $J+2\to J$ 的位移大小均为

    $$\Delta\tilde\nu=4\tilde B\left(J+\frac32\right),\qquad J=0,1,2,\dots,$$

    第一条线距瑞利线 $6\tilde B$，相邻线间隔 $4\tilde B$。

??? note "推导"
    **要证**：上述纯转动拉曼位移公式与 $6\tilde B$、$4\tilde B$ 的间隔。

    **已知**：1. $E_J/(hc)=\tilde B J(J+1)$；2. 拉曼过程由两次电偶极作用组成，每次 $\Delta J=\pm1$，故总 $\Delta J=0,\pm2$；3. 入射波数为 $\tilde\nu_i$。

    **第一步**：对 $J\to J+2$，分子吸收能量 $\Delta E=hc\tilde B[(J+2)(J+3)-J(J+1)]=hc\tilde B(4J+6)$，散射光子损失同量能量，故 $\tilde\nu_s-\tilde\nu_i=-\tilde B(4J+6)$。

    **第二步**：位移大小为 $4\tilde B(J+\frac32)$；对反 Stokes 线 $J+2\to J$，分子把同量能量交给光子，位移大小相同而符号相反。相邻 $J$ 的位移差为 $4\tilde B$，$J=0$ 给出第一条 $6\tilde B$。

    **结论**：转动拉曼谱线以 $4\tilde B$ 等间距，第一条距瑞利线 $6\tilde B$，间隔为红外纯转动谱（$2\tilde B$）的两倍。$\square$

振动拉曼带以 $\Delta v=\pm1$ 的 Stokes 线（$0\to1$）最强；高分辨下可分为 $S$（$\Delta J=+2$）、$Q$（$\Delta J=0$）、$O$（$\Delta J=-2$）三支，$S$、$O$ 的第一条线距 $Q$ 支 $6\tilde B$，支内间隔 $4\tilde B$。室温振动激发态布居少，故振动反 Stokes 线很弱；转动能级布居较均匀，故转动 Stokes 与反 Stokes 强度接近。

应用：由拉曼位移可提取 $\tilde B$（键长）、$\tilde\omega_e$（力常数）与同位素信息；拉曼散射截面很小（典型强度约为入射光的 $10^{-7}$），激光光源使其在气体分析、材料表征、生物成像和遥感中广泛应用。

## 6. 能级尺度与光谱应用

把三类运动放在同一能量尺度上，可以快速判断一条分子谱线属于哪一种跃迁，以及它能提供什么参数。

| 运动 | 典型能量 | 典型谱区 | 由谱线可得 |
| :--- | :--- | :--- | :--- |
| 电子 | $1$–$10\ \mathrm{eV}$ | 可见–紫外 | 电子态与势能曲线 |
| 振动 | $0.02$–$0.5\ \mathrm{eV}$ | 近红外 | 力常数、非谐常数 |
| 转动 | $10^{-5}$–$10^{-2}\ \mathrm{eV}$ | 远红外–微波 | 转动惯量、键长 |

纯转动谱间隔 $2\tilde B\to I\to R_e$；由基频与泛频可定出简谐波数 $\tilde\nu_0$，进而 $k=4\pi^2\mu c^2\tilde\nu_0^2$；同位素替换只改变 $\mu$，不改变 $k$ 与 $R_e$，故 $\tilde\omega_e\propto\mu^{-1/2}$、$\tilde B\propto\mu^{-1}$，由此产生同位素位移，可用来识别样品中的同位素。

热布居：振动能级非简并，$n_1/n_0=e^{-hc\tilde\nu_0/k_BT}$；室温下对 $\mathrm{HCl}$（简谐波数 $\tilde\nu_0\approx2990\ \mathrm{cm^{-1}}$）约 $10^{-6}$，故室温红外振动吸收几乎都从 $v=0$ 出发。转动能级简并度 $2J+1$，$n_J/n_0=(2J+1)e^{-hc\tilde B J(J+1)/k_BT}$；$k_BT$ 在 300 K 约为 $208.5\ \mathrm{cm^{-1}}$，室温下多条转动线同时出现，最强线并非第一条。

分子光谱对每个分子都是独特的“指纹”，可用于成分分析、天体光谱、大气监测与等离子体诊断；拉曼与红外互补，可覆盖同核与异核分子。

## 例题

!!! example "例 1.1（HCl 的转动常数与键长）"
    已知 $\mathrm{H^{35}Cl}$ 的纯转动谱线间隔为 $20.88\ \mathrm{cm^{-1}}$，约化质量取 $1.63\times10^{-27}\ \mathrm{kg}$，求转动常数 $\tilde B$、转动惯量 $I$ 与平衡核间距 $R_e$。

??? note "解答"
    谱线间隔等于 $2\tilde B$，故 $\tilde B=10.44\ \mathrm{cm^{-1}}$。由 $\tilde B=\hbar/(4\pi Ic)$ 得

    $$I=\frac{\hbar}{4\pi\tilde B c}=2.68\times10^{-47}\ \mathrm{kg\,m^2}.$$

    $R_e=\sqrt{I/\mu}=\sqrt{2.68\times10^{-47}/1.63\times10^{-27}}\approx1.28\times10^{-10}\ \mathrm{m}=0.128\ \mathrm{nm}$。

!!! example "例 1.2（基频与泛频定力常数）"
    已知 $\mathrm{H^{35}Cl}$ 的基频带位于 $2886.19\ \mathrm{cm^{-1}}$，第一泛频带位于 $5668.53\ \mathrm{cm^{-1}}$。由 $\tilde\nu(v'\leftarrow0)=v'\tilde\nu_0-v'(v'+1)\tilde\nu_0 x_e$ 求 $\tilde\nu_0$、$x_e$，并估算力常数（取 $\mu=1.63\times10^{-27}\ \mathrm{kg}$）。

??? note "解答"
    取 $v'=1,2$：$2886.19=\tilde\nu_0(1-2x_e)$，$5668.53=2\tilde\nu_0(1-3x_e)$。第二式除以 2 后与第一式相减，得 $\tilde\nu_0x_e=51.93\ \mathrm{cm^{-1}}$；代回得 $\tilde\nu_0=2990.0\ \mathrm{cm^{-1}}$，$x_e=0.0174$。

    由 $k=4\pi^2\mu c^2\tilde\nu_0^2$，取 $\tilde\nu_0=2.990\times10^5\ \mathrm{m^{-1}}$，得 $k\approx5.2\times10^2\ \mathrm{N\,m^{-1}}$。

!!! example "例 1.3（拉曼线的归属与振动波数）"
    用 $632.8\ \mathrm{nm}$ 的激光照射 HCl 气体，散射光中观察到 $532.1\ \mathrm{nm}$ 与 $780.5\ \mathrm{nm}$ 两条新线。说明它们的来源并求 HCl 的简谐振动波数。

??? note "解答"
    $532.1\ \mathrm{nm}$ 比入射光波长短（波数大），是振动拉曼的反 Stokes 线；$780.5\ \mathrm{nm}$ 比入射光波长长，是振动 Stokes 线。

    入射波数 $\tilde\nu_i=1/(632.8\times10^{-7}\ \mathrm{cm})=1.580\times10^4\ \mathrm{cm^{-1}}$，而 $1/(532.1\ \mathrm{nm})=1.879\times10^4\ \mathrm{cm^{-1}}$、$1/(780.5\ \mathrm{nm})=1.281\times10^4\ \mathrm{cm^{-1}}$。两侧的拉曼位移分别为 $2990$ 与 $2990\ \mathrm{cm^{-1}}$，故 $\tilde\nu_0\approx2990\ \mathrm{cm^{-1}}$；它与基频 $2886\ \mathrm{cm^{-1}}$ 的差来自非谐修正。

## 习题

1. $\mathrm{CO}$ 的转动常数 $\tilde B=1.931\ \mathrm{cm^{-1}}$，约化质量 $\mu=1.139\times10^{-26}\ \mathrm{kg}$。求转动惯量与平衡核间距。
2. $\mathrm{H_2}$ 的力常数取 $k=575\ \mathrm{N\,m^{-1}}$，约化质量 $\mu=8.30\times10^{-28}\ \mathrm{kg}$，势阱深度 $D_e=4.75\ \mathrm{eV}$。求简谐波数 $\tilde\omega_e$、零点能与实验解离能 $D_0$（忽略非谐修正）。
3. $\mathrm{N_2}$ 的转动常数 $\tilde B=1.998\ \mathrm{cm^{-1}}$。求纯转动拉曼第一条 Stokes 线的拉曼位移与谱线间隔，并说明 $\mathrm{N_2}$ 为什么没有纯转动红外吸收谱。

??? note "习题答案"
    1. $I=\hbar/(4\pi\tilde B c)=1.45\times10^{-46}\ \mathrm{kg\,m^2}$，$R_e=\sqrt{I/\mu}=1.13\times10^{-10}\ \mathrm{m}=0.113\ \mathrm{nm}$。
    2. $\omega=\sqrt{k/\mu}=8.32\times10^{14}\ \mathrm{s^{-1}}$，$\tilde\omega_e=\omega/(2\pi c)=4.42\times10^5\ \mathrm{m^{-1}}=4418\ \mathrm{cm^{-1}}$；$E_0=\frac12hc\tilde\omega_e\approx0.274\ \mathrm{eV}$，$D_0=D_e-E_0\approx4.48\ \mathrm{eV}$。
    3. 第一条 Stokes 线取 $J=0\to2$，位移 $6\tilde B=11.99\ \mathrm{cm^{-1}}$，间隔 $4\tilde B=7.99\ \mathrm{cm^{-1}}$。$\mathrm{N_2}$ 同核且无永久电偶极矩，电偶极转动跃迁禁戒；拉曼由各向异性极化率产生，故仍可观测。

## 相关页面

- [原子物理](../quantum/atomic-physics.md)：原子能级、选择定则与分子光谱概览。
- [薛定谔方程](../quantum/schrodinger.md)：定态问题、一维谐振子与势垒穿透。
- [量子力学·角动量](../qm/angular-momentum.md)：角动量本征值与本征函数。
- [量子力学·微扰与散射](../qm/perturbation-scattering.md)：跃迁概率、含时微扰与散射。
- [量子技术](../quantum/quantum-tech.md)：激光光谱与量子精密测量。
- 本区：[原子模型的发展](atomic-models.md)（原子轨道与化学键）、[X 射线谱与 Moseley 定律](x-rays.md)（内壳层谱学）、[固体物理初步](solid-state.md)（从分子到晶体）
