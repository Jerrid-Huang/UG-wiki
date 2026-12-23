# 自旋与泡利矩阵

Stern–Gerlach 实验表明，电子除空间运动外还具有只能取两个投影值的内禀角动量——自旋（spin）。本页从实验事实引入自旋假设，用狄拉克记号与泡利矩阵（Pauli matrices）建立自旋的代数语言，讨论外磁场中的进动与共振，引入自旋–轨道耦合（spin–orbit coupling）解释原子能级的精细结构（fine structure）。这些结论是理解多电子原子、磁共振与量子比特（qubit）的基础。

!!! tip "前置与后续"
    前置：[氢原子与角动量](hydrogen.md) 中的角动量算符、本征值与球谐函数；[物理量的测量与算符](measurement.md) 中的对易关系与测量假设。
    后续：[交换对称性与多电子原子](many-electron.md) 讨论自旋对多电子波函数的限制；[二能级体系与量子信息](qubit.md) 把自旋当作最简单的量子比特。

## 1. Stern–Gerlach 实验与自旋假设

以下记 $\hbar=h/(2\pi)$，$h=6.62607015\times10^{-34}\ \mathrm{J\,s}$；下面从实验事实引出电子自旋假设。

### 1.1 实验事实

1922 年 Stern 与 Gerlach 让一束银原子穿过沿 $z$ 方向、梯度为 $dB/dz$ 的非均匀磁场。磁矩 $\boldsymbol{\mu}$ 受力 $F_z=\mu_z\,dB/dz$；若原子角动量为 $l$，屏上应出现 $2l+1$ 条条纹，实验却只看到对称的两条。1927 年改用基态氢原子（$l=0$）重做，原子束仍然劈裂，说明电子具有与空间运动无关的内禀磁矩。

碱金属光谱在弱场下的异常分裂（反常 Zeeman 效应）也指向同一结论。

### 1.2 自旋假设

!!! abstract "定义 1.1（电子自旋假设）"
    每个电子具有内禀角动量 $\hat{\boldsymbol{S}}$，称为**自旋**；沿给定方向 $z$，$\hat{S}_z$ 的本征值（eigenvalue）只能取 $\pm\hbar/2$。自旋磁矩与自旋角动量成正比：

    $$\hat{\boldsymbol{\mu}}_s=-\frac{e}{m_e}\hat{\boldsymbol{S}}=-g_s\frac{\mu_B}{\hbar}\hat{\boldsymbol{S}},\qquad g_s\approx2,$$

    其中 $e$ 为基本电荷（电子电荷为 $-e$），$m_e$ 为电子质量，$\mu_B=e\hbar/(2m_e)=9.274\times10^{-24}\ \mathrm{J\,T^{-1}}$ 为玻尔磁子，$g_s$ 为自旋 $g$ 因子；对 $S_z=\pm\hbar/2$，磁矩的 $z$ 分量为 $\mu_{s,z}=\mp\mu_B$。

自旋不能理解为电子像小球一样自转：把电子视为半径 $r_e$ 的均匀带电球，并要求自转角动量为 $\hbar$，表面速度会超过光速。自旋是纯粹的量子内禀属性，$g_s=2$ 来自狄拉克方程的非相对论极限，实验上 $g_s$ 与 2 的微小偏差由量子电动力学解释。

## 2. 自旋算符与自旋本征态

### 2.1 狄拉克记号

自旋的代数在二维复空间中进行。以下用狄拉克记号：$|\psi\rangle$ 为**右矢**（ket），$\langle\psi|$ 为其**左矢**（bra），内积满足 $\langle\psi|\phi\rangle=\langle\phi|\psi\rangle^*$。一组正交归一完备基 $\{|i\rangle\}$ 满足 $\langle i|j\rangle=\delta_{ij}$、$\sum_i|i\rangle\langle i|=\hat I$，其中 $\delta_{ij}$ 为 Kronecker 符号、$\hat I$ 为单位算符、$\epsilon_{ijk}$ 为 Levi-Civita 符号；任意态 $|\chi\rangle=\sum_i c_i|i\rangle$，$c_i=\langle i|\chi\rangle$。

### 2.2 自旋算符与本征态

!!! abstract "定理 2.1（自旋算符的代数）"
    自旋算符与轨道角动量算符满足相同的对易关系（commutation relation）

    $$[\hat{S}_i,\hat{S}_j]=i\hbar\epsilon_{ijk}\hat{S}_k.$$

    对自旋量子数 $s=1/2$，$\hat{S}^2=\hat S_x^2+\hat S_y^2+\hat S_z^2=\frac34\hbar^2$，$\hat{S}_z$ 的本征值为 $\pm\hbar/2$。取 $\hat{S}^2,\hat{S}_z$ 的共同本征态（eigenstate） $\{|\uparrow\rangle,|\downarrow\rangle\}$，有 $\hat{S}_z|\uparrow\rangle=\frac{\hbar}{2}|\uparrow\rangle$、$\hat{S}_z|\downarrow\rangle=-\frac{\hbar}{2}|\downarrow\rangle$；对升降算符 $\hat{S}_{\pm}=\hat{S}_x\pm i\hat{S}_y$，$\hat{S}_-|\uparrow\rangle=\hbar|\downarrow\rangle$、$\hat{S}_+|\downarrow\rangle=\hbar|\uparrow\rangle$，且 $\hat{S}_+|\uparrow\rangle=\hat{S}_-|\downarrow\rangle=0$。

??? note "推导"
    **目标**：由 $s=1/2$ 得到 $\hat{S}^2$ 与 $\hat{S}_z$ 的本征值，并确定 $\hat{S}_{\pm}$ 在 $|\uparrow\rangle,|\downarrow\rangle$ 间的矩阵元。

    对自旋量子数 $s$，$\hat{S}^2$ 的本征值为 $s(s+1)\hbar^2$，$\hat{S}_z$ 的本征值为 $m_s\hbar$，$m_s=-s,\dots,s$；代入 $s=1/2$ 得 $\frac34\hbar^2$ 与 $\pm\hbar/2$。

    由 $[\hat{S}_z,\hat{S}_{\pm}]=\pm\hbar\hat{S}_{\pm}$ 知 $\hat{S}_{\pm}$ 使 $m_s$ 升降一个单位；在二维空间中 $\hat{S}_-|\uparrow\rangle$ 只能与 $|\downarrow\rangle$ 成比例。再由 $\hat{S}_+\hat{S}_-=\hat{S}^2-\hat{S}_z^2+\hbar\hat{S}_z$ 在 $|\uparrow\rangle$ 上取值 $\hbar^2$，得比例系数为 $\hbar$。

    因 $s=1/2$ 只有 $m_s=\pm1/2$ 两个值，$\hat S_+|\uparrow\rangle$ 与 $\hat S_-|\downarrow\rangle$ 必须为零；取厄密共轭得 $\hat S_+|\downarrow\rangle=\hbar|\uparrow\rangle$。

    **结论**：$\hat{S}^2=\frac34\hbar^2$，$\hat{S}_z$ 的本征值为 $\pm\hbar/2$，$\hat{S}_-|\uparrow\rangle=\hbar|\downarrow\rangle$，$\hat{S}_+|\downarrow\rangle=\hbar|\uparrow\rangle$。 $\square$

任意自旋态 $|\chi\rangle=\alpha|\uparrow\rangle+\beta|\downarrow\rangle$ 满足归一化（normalization）条件 $|\alpha|^2+|\beta|^2=1$；在 $S_z$ 方向测量得 $\pm\hbar/2$ 的概率分别为 $|\alpha|^2$ 与 $|\beta|^2$。二维态空间正是量子比特的数学原型。

## 3. 泡利矩阵

在 $\{|\uparrow\rangle,|\downarrow\rangle\}$ 基中，自旋算符可用 $2\times2$ 矩阵表示，泡利矩阵就是这组矩阵。

### 3.1 定义与矩阵形式

!!! abstract "定义 3.1（泡利矩阵）"
    取 $|\uparrow\rangle=(1,0)^T$、$|\downarrow\rangle=(0,1)^T$，定义**泡利矩阵**

    $$\sigma_x=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad \sigma_y=\begin{pmatrix}0&-i\\ i&0\end{pmatrix},\qquad \sigma_z=\begin{pmatrix}1&0\\0&-1\end{pmatrix},$$

    则 $\hat{S}_i=\dfrac{\hbar}{2}\sigma_i$（$i=x,y,z$）。

### 3.2 代数性质

!!! abstract "定理 3.1（泡利矩阵的代数）"
    记 $\boldsymbol{\sigma}=(\sigma_x,\sigma_y,\sigma_z)$。泡利矩阵满足 $\sigma_i^2=I$、$\{\sigma_i,\sigma_j\}=2\delta_{ij}I$、$[\sigma_i,\sigma_j]=2i\epsilon_{ijk}\sigma_k$，其中 $\{A,B\}=AB+BA$ 为反对易子，$I$ 为 $2\times2$ 单位矩阵。由此

    $$(\boldsymbol{\sigma}\cdot\boldsymbol{a})(\boldsymbol{\sigma}\cdot\boldsymbol{b})=\boldsymbol{a}\cdot\boldsymbol{b}\,I+i\boldsymbol{\sigma}\cdot(\boldsymbol{a}\times\boldsymbol{b}),$$

    $$\exp\left(-\frac{i\varphi}{2}\boldsymbol{\sigma}\cdot\boldsymbol{n}\right)=\cos\frac{\varphi}{2}\,I-i\sin\frac{\varphi}{2}\,\boldsymbol{\sigma}\cdot\boldsymbol{n},$$

    其中 $\boldsymbol{a},\boldsymbol{b}$ 为常矢量，$\boldsymbol{n}$ 为单位矢量，$\varphi$ 为实数。

??? note "证明"
    **要证**：$(\boldsymbol{\sigma}\cdot\boldsymbol{a})(\boldsymbol{\sigma}\cdot\boldsymbol{b})=\boldsymbol{a}\cdot\boldsymbol{b}\,I+i\boldsymbol{\sigma}\cdot(\boldsymbol{a}\times\boldsymbol{b})$，并由此得到指数化公式。

    由定义 3.1 的显式矩阵直接验证 $\sigma_i^2=I$、$\{\sigma_i,\sigma_j\}=2\delta_{ij}I$、$[\sigma_i,\sigma_j]=2i\epsilon_{ijk}\sigma_k$，从而 $\sigma_i\sigma_j=\delta_{ij}I+i\epsilon_{ijk}\sigma_k$。于是

    $$\sum_{ij}a_ib_j\sigma_i\sigma_j=\sum_{ij}a_ib_j\delta_{ij}I+i\sum_{ijk}\epsilon_{ijk}a_ib_j\sigma_k=\boldsymbol{a}\cdot\boldsymbol{b}\,I+i\boldsymbol{\sigma}\cdot(\boldsymbol{a}\times\boldsymbol{b}).$$

    取 $\boldsymbol{a}=\boldsymbol{b}=\boldsymbol{n}$ 得 $(\boldsymbol{\sigma}\cdot\boldsymbol{n})^2=I$；按幂级数分离奇偶次项，偶次项为 $\cos(\varphi/2)I$，奇次项为 $-i\sin(\varphi/2)\boldsymbol{\sigma}\cdot\boldsymbol{n}$，即得指数化公式。

    **结论**：乘积公式与指数化公式成立。 $\square$

### 3.3 任意二能级体系（two-level system）

任意 $2\times2$ 厄密矩阵（Hermitian matrix）可展开为 $\hat H=A I+B\sigma_x+C\sigma_y+D\sigma_z$，其中 $A,B,C,D$ 为实数。$AI$ 只平移能级；其余三项可写成 $E\,\boldsymbol{\sigma}\cdot\boldsymbol{m}$，其中 $E=\sqrt{B^2+C^2+D^2}$、$\boldsymbol{m}=(B,C,D)/E$。因此任意二能级体系的哈密顿量都等价于自旋 $1/2$ 在等效磁场方向 $\boldsymbol{m}$ 上的能量，演化对应绕 $\boldsymbol{m}$ 的转动；详见 [二能级体系与量子信息](qubit.md)。

这一对应是把原子、超导电路等不同物理系统统一为量子比特的基础。

## 4. 外场中自旋的演化

自旋磁矩与磁场耦合，使自旋在均匀磁场中进动；叠加交变场还能驱动两能级间的共振跃迁。

### 4.1 拉莫尔进动

!!! abstract "定理 4.1（均匀磁场中的自旋演化）"
    取 $\boldsymbol{B}=B\hat{\boldsymbol{z}}$（$\hat{\boldsymbol{z}}$ 为 $z$ 方向单位矢量），记 $\omega_L=eB/m_e$ 为**拉莫尔频率**（Larmor frequency）。自旋哈密顿量为 $\hat H=-\hat{\boldsymbol{\mu}}_s\cdot\boldsymbol{B}=\omega_L\hat{S}_z$，演化算符为

    $$\hat U(t)=\exp\left(-\frac{i\hat Ht}{\hbar}\right)=\begin{pmatrix}e^{-i\omega_L t/2}&0\\0&e^{i\omega_L t/2}\end{pmatrix}.$$

    任意初态的自旋期望值（expectation value）绕 $z$ 轴以角速度 $\omega_L$ 进动。

??? note "推导"
    **目标**：以 $\hat{S}_x$ 的本征态为初态，算出 $\langle\hat{S}_x\rangle$、$\langle\hat{S}_y\rangle$、$\langle\hat{S}_z\rangle$，验证进动角速度为 $\omega_L$。

    取 $|\uparrow\rangle_x=\frac{1}{\sqrt{2}}(1,1)^T$，由演化算符得 $|\phi(t)\rangle=\frac{1}{\sqrt{2}}(e^{-i\omega_L t/2},e^{i\omega_L t/2})^T$。利用 $\hat{S}_i=\frac{\hbar}{2}\sigma_i$ 计算得

    $$\langle\hat{S}_x\rangle=\frac{\hbar}{2}\cos\omega_L t,\qquad \langle\hat{S}_y\rangle=\frac{\hbar}{2}\sin\omega_L t,\qquad \langle\hat{S}_z\rangle=0.$$

    **结论**：自旋矢量在 $xy$ 平面内以角速度 $\omega_L$ 匀速转动，与经典陀螺的进动图像一致。 $\square$

### 4.2 自旋共振

能级在磁场中劈裂为 $\Delta E=g_s\mu_BB$。当电磁波频率满足 $h\nu=\Delta E$ 时，电子在 $|\uparrow\rangle$ 与 $|\downarrow\rangle$ 之间跃迁，称为**电子自旋共振**（electron spin resonance, ESR）。

取 $g_s=2$、$B=1\ \mathrm{T}$，得 $\nu=g_s\mu_BB/h\approx28\ \mathrm{GHz}$，属于微波波段。电子自旋共振是测量原子、分子与材料中未成对电子结构的重要手段。

### 4.3 交变场与拉比振荡（Rabi oscillation）

!!! abstract "命题 4.1（拉比振荡）"
    在沿 $z$ 的恒定磁场 $B$ 外再叠加沿 $x$ 方向、角频率为 $\omega$ 的弱交变场 $B_1\cos\omega t$，记旋磁比（gyromagnetic ratio）$\gamma=g_s\mu_B/\hbar$（$g_s\approx2$ 时 $\gamma B\approx\omega_L$）、拉比频率 $\Omega=\gamma B_1/2$、失谐 $\delta=\omega-\omega_L$。在旋转波近似（$B_1\ll B$）下，$t=0$ 时处于 $|\uparrow\rangle$ 的自旋在 $t$ 时刻处于 $|\downarrow\rangle$ 的概率为

    $$P_{\uparrow\to\downarrow}(t)=\frac{\Omega^2}{\Omega^2+\delta^2}\sin^2\left(\frac{\sqrt{\Omega^2+\delta^2}}{2}t\right).$$

    当 $\delta=0$ 时，经过 $t=\pi/\Omega$ 自旋完全翻转，称为 $\pi$ 脉冲。

??? note "推导"
    **目标**：在旋转坐标系中写出有效哈密顿量 $\hat H_{\mathrm{eff}}$，由演化算符求得翻转概率。

    在随外场以频率 $\omega$ 旋转的坐标系中，拉莫尔进动被消去，旋转波近似下的有效哈密顿量为

    $$\hat H_{\mathrm{eff}}=\frac{\hbar}{2}\begin{pmatrix}-\delta&\Omega\\ \Omega&\delta\end{pmatrix}.$$

    本征值为 $\pm\frac{\hbar}{2}\sqrt{\Omega^2+\delta^2}$；初态 $|\uparrow\rangle$ 落到 $|\downarrow\rangle$ 上的振幅为 $-i\frac{\Omega}{\sqrt{\Omega^2+\delta^2}}\sin\frac{\sqrt{\Omega^2+\delta^2}}{2}t$。

    **结论**：取模方得上述翻转概率；当 $\delta=0$、$t=\pi/\Omega$ 时概率为 1。 $\square$

## 5. 自旋–轨道耦合与精细结构

### 5.1 耦合的物理来源

电子在核电场中运动，在电子静止系中看到原子核绕其运动，感受到等效磁场；该磁场与自旋磁矩耦合，使能级依赖轨道与自旋角动量的相对取向。

!!! abstract "定义 5.1（自旋–轨道耦合）"
    电子在核电荷 $Ze$ 的电场中运动时，其自旋–轨道耦合能量为

    $$\hat W=\frac{\mu_0}{8\pi}\frac{Ze^2}{m_e^2r^3}\,\hat{\boldsymbol{L}}\cdot\hat{\boldsymbol{S}},$$

    其中 $\hat{\boldsymbol{L}}$、$\hat{\boldsymbol{S}}$ 为轨道与自旋角动量算符，$r$ 为电子到核的距离，$\mu_0$ 为真空磁导率；因子 $1/8\pi$ 中的 $1/2$ 来自相对论修正。该相互作用称为**自旋–轨道耦合**。

### 5.2 总角动量与精细结构

!!! abstract "定理 5.1（总角动量与能级劈裂）"
    存在自旋–轨道耦合时，$\hat{\boldsymbol{L}}$ 与 $\hat{\boldsymbol{S}}$ 的各分量不守恒，但总角动量 $\hat{\boldsymbol{J}}=\hat{\boldsymbol{L}}+\hat{\boldsymbol{S}}$ 守恒，$[\hat{\boldsymbol{J}}^2,\hat{\boldsymbol{L}}\cdot\hat{\boldsymbol{S}}]=[\hat J_z,\hat{\boldsymbol{L}}\cdot\hat{\boldsymbol{S}}]=0$。对电子 $s=1/2$，$l>0$ 时 $j=l\pm1/2$，且

    $$\langle\hat{\boldsymbol{L}}\cdot\hat{\boldsymbol{S}}\rangle=\frac{\hbar^2}{2}\begin{cases}l, & j=l+\frac{1}{2},\\[2pt]-(l+1), & j=l-\frac{1}{2}.\end{cases}$$

??? note "推导"
    **目标**：用 $\hat{\boldsymbol{J}}^2$、$\hat{\boldsymbol{L}}^2$、$\hat{\boldsymbol{S}}^2$ 表示 $\hat{\boldsymbol{L}}\cdot\hat{\boldsymbol{S}}$，在共同本征态上求期望值。

    由 $\hat{\boldsymbol{J}}^2=(\hat{\boldsymbol{L}}+\hat{\boldsymbol{S}})^2=\hat L^2+\hat S^2+2\hat{\boldsymbol{L}}\cdot\hat{\boldsymbol{S}}$ 得 $\hat{\boldsymbol{L}}\cdot\hat{\boldsymbol{S}}=\frac{1}{2}(\hat{\boldsymbol{J}}^2-\hat{\boldsymbol{L}}^2-\hat{\boldsymbol{S}}^2)$。在 $|l,s,j,m_j\rangle$（$m_j=-j,\dots,j$）上，$\hat{\boldsymbol{J}}^2\to j(j+1)\hbar^2$、$\hat{\boldsymbol{L}}^2\to l(l+1)\hbar^2$、$\hat{\boldsymbol{S}}^2\to\frac34\hbar^2$，于是

    $$\langle\hat{\boldsymbol{L}}\cdot\hat{\boldsymbol{S}}\rangle=\frac{\hbar^2}{2}\left[j(j+1)-l(l+1)-\frac{3}{4}\right].$$

    $j=l+1/2$ 时方括号为 $l$，$j=l-1/2$ 时为 $-(l+1)$。

    **结论**：$\langle\hat{\boldsymbol{L}}\cdot\hat{\boldsymbol{S}}\rangle=\frac{\hbar^2}{2}l$（$j=l+\frac12$），$\langle\hat{\boldsymbol{L}}\cdot\hat{\boldsymbol{S}}\rangle=-\frac{\hbar^2}{2}(l+1)$（$j=l-\frac12$）。 $\square$

不同 $j$ 的能级因此劈裂，形成**精细结构**。把期望值代入 $\hat W$ 可得两能级差，量级为 $\alpha^2 Z^2|E_n|/[nl(l+1)]$，其中 $\alpha\approx1/137$ 为精细结构常数，$E_n$ 为未微扰能级，$n$ 为主量子数；对氢原子 $2p$ 态（$l=1$），劈裂约为 $10^{-5}\ \mathrm{eV}$，远小于主能级间距 $10.2\ \mathrm{eV}$，故称“精细”。完整精细结构还包括相对论动能修正与 Darwin 项；$l=0$ 时 $\hat{\boldsymbol{L}}\cdot\hat{\boldsymbol{S}}=0$，能级不劈裂。

对单电子原子，总磁矩可用有效算符 $\hat{\boldsymbol{\mu}}_j=-g_j\mu_B\hat{\boldsymbol J}/\hbar$ 表示，其中

$$g_j=1+\frac{j(j+1)-l(l+1)+s(s+1)}{2j(j+1)}$$

称为**朗德 g 因子**（Landé g factor）。它把轨道磁矩（$g_l=1$）与自旋磁矩（$g_s=2$）按权重合成，用于解释反常 Zeeman 效应。

该描述适用于弱场，即 $g_j\mu_BB$ 远小于精细结构劈裂；此时 $\hat{\boldsymbol{J}}^2,\hat J_z$ 是好量子数。强场下 $\hat{\boldsymbol{L}}$ 与 $\hat{\boldsymbol{S}}$ 解耦，分裂退化为正常 Zeeman 三重线（Paschen–Back 效应）。

## 例题

!!! example "例 6.1（Stern–Gerlach 偏转估算）"
    银原子束以 $v=500\ \mathrm{m/s}$ 沿 $x$ 方向穿过长 $L=0.1\ \mathrm{m}$、场梯度 $dB/dz=100\ \mathrm{T/m}$ 的区域。取银原子质量 $m\approx1.8\times10^{-25}\ \mathrm{kg}$、$\mu_z=\pm\mu_B$，估算屏上两束的间距。

??? note "解答"
    **解**：力 $\mu_z\,dB/dz$ 的量纲为 $(\mathrm{J\,T^{-1}})(\mathrm{T\,m^{-1}})=\mathrm{N}$，代入得 $F_z\approx\pm9.27\times10^{-22}\ \mathrm{N}$，故 $a=F_z/m\approx\pm5.15\times10^3\ \mathrm{m/s^2}$。穿越时间 $t=L/v=2.0\times10^{-4}\ \mathrm{s}$，偏转 $z=\frac{1}{2}at^2\approx\pm1.0\times10^{-4}\ \mathrm{m}$，两束间距约 $2|z|\approx0.2\ \mathrm{mm}$，与实验量级相符。 $\square$

!!! example "例 6.2（$\sigma_y$ 的本征态与测量概率）"
    求 $\sigma_y$ 的本征值与本征态，并求态 $\alpha|\uparrow\rangle+\beta|\downarrow\rangle$ 上测量 $S_y$ 得 $\pm\hbar/2$ 的概率。

??? note "解答"
    **解**：$\sigma_y=\begin{pmatrix}0&-i\\i&0\end{pmatrix}$，由本征方程得本征值 $\pm1$，对应本征态 $|\uparrow\rangle_y=\frac{1}{\sqrt2}(1,i)^T$、$|\downarrow\rangle_y=\frac{1}{\sqrt2}(1,-i)^T$。把 $(\alpha,\beta)^T$ 在这组基上展开，系数为 $\frac{1}{\sqrt2}(\alpha-i\beta)$ 与 $\frac{1}{\sqrt2}(\alpha+i\beta)$，故测得 $\pm\hbar/2$ 的概率分别为 $\frac12|\alpha-i\beta|^2$ 与 $\frac12|\alpha+i\beta|^2$，二者之和为 $|\alpha|^2+|\beta|^2=1$。 $\square$

## 习题

1. 证明 $\sigma_x\sigma_y=i\sigma_z$，并说明 $\sigma_x$ 与 $\sigma_y$ 不能同时对角化。
2. 某电子态 $l=2$，自旋–轨道耦合给出哪些总角动量量子数 $j$？分别求 $\langle\hat{\boldsymbol{L}}\cdot\hat{\boldsymbol{S}}\rangle$。

??? note "习题答案"
    **1.** 直接相乘得 $\sigma_x\sigma_y=\begin{pmatrix}i&0\\0&-i\end{pmatrix}=i\sigma_z$。若两者可同时对角化则应对易，但 $[\sigma_x,\sigma_y]=2i\sigma_z\ne0$，矛盾。

    **2.** $l=2,s=1/2$，故 $j=5/2$ 或 $3/2$。由定理 5.1，$j=5/2$ 时 $\langle\hat{\boldsymbol{L}}\cdot\hat{\boldsymbol{S}}\rangle=\hbar^2$，$j=3/2$ 时为 $-\frac32\hbar^2$。

## 相关页面

- 本区目录：[量子物理](index.md)
- 先修与后续：[氢原子与角动量](hydrogen.md)、[物理量的测量与算符](measurement.md) 提供角动量代数与本征态、对易关系；[交换对称性与多电子原子](many-electron.md)、[二能级体系与量子信息](qubit.md) 沿用自旋代数与二能级图像。
- 延伸：[量子技术：通信、计算与测量](quantum-tech.md)：自旋共振与量子传感。
