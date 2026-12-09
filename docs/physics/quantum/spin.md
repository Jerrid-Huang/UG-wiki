# 自旋与泡利矩阵

Stern–Gerlach 实验表明，电子除了空间运动之外还具有一个只能取两个值的内禀角动量，即自旋。本页从实验事实出发引入自旋假设，用狄拉克记号与泡利矩阵建立自旋的代数语言，讨论外磁场中的自旋进动与共振，最后把自旋与轨道角动量耦合起来，解释原子能级的精细结构。自旋是理解多电子原子、磁共振与量子比特的关键。

!!! tip "前置与后续"
    前置：[氢原子与角动量](hydrogen.md) 中的角动量算符、本征值与球谐函数，[物理量的测量与算符](measurement.md) 中的对易关系与测量假设。后续：[交换对称性与多电子原子](many-electron.md) 讨论自旋对多电子波函数的限制，[二能级体系与量子信息](qubit.md) 把自旋当作最简单的量子比特。

## 1. Stern–Gerlach 实验与自旋假设

### 1.1 实验事实

1922 年 Stern 与 Gerlach 让一束银原子穿过非均匀磁场。磁矩 $\boldsymbol{\mu}$ 在梯度场中受到的力为

$$\boldsymbol{F}=\nabla(\boldsymbol{\mu}\cdot\boldsymbol{B}),\qquad F_z=\mu_z\frac{dB}{dz}.$$

若原子角动量为 $l$，磁矩的 $z$ 分量取 $2l+1$ 个离散值，屏上应出现 $2l+1$ 条条纹。实验却只看到对称的两条。1927 年改用基态氢原子（$l=0$，轨道磁矩为零）重做，原子束依然劈裂成两条，说明电子具有与空间运动无关的内禀磁矩。碱金属光谱在弱场下的双线结构（反常 Zeeman 效应）也指向同一结论。

### 1.2 自旋假设

!!! abstract "定义 1.1（电子自旋假设）"
    每个电子具有内禀角动量 $\hat{\boldsymbol{S}}$，称为**自旋**（spin）；它在任意给定方向上的投影只能取两个值 $S_z=\pm\hbar/2$。自旋磁矩与自旋角动量成正比，
    
    $$\hat{\boldsymbol{\mu}}_s=-\frac{e}{m_e}\hat{\boldsymbol{S}}=-g_s\frac{\mu_B}{\hbar}\hat{\boldsymbol{S}},\qquad g_s\approx 2,$$
    
    其中 $g_s$ 称为自旋 $g$ 因子。由于 $S_z$ 只能取 $\pm\hbar/2$，自旋磁矩的 $z$ 分量恰好为一个玻尔磁子 $\mp\mu_B$。

自旋不能理解为电子像小球一样自转。若把电子看作半径为 $r_e$ 的均匀带电球，由静电能等于 $m_ec^{2}$ 可估出 $r_e$，再要求自转角动量为 $\hbar$，则表面速度约为 $v=c/\alpha\approx137c$，远超光速。自旋是纯粹的量子内禀属性，狄拉克方程在非相对论极限下自然给出 $g_s=2$；实验上 $g_s=2(1+\alpha/2\pi+\cdots)$ 的微小偏差由量子电动力学解释。

## 2. 狄拉克记号与自旋本征态

### 2.1 狄拉克记号

!!! abstract "定义 2.1（右矢、左矢与内积）"
    量子态用**右矢**（ket）$|\psi\rangle$ 表示，其共轭转置为**左矢**（bra）$\langle\psi|$。两态的内积记作 $\langle\psi|\phi\rangle$，满足 $\langle\psi|\phi\rangle=\langle\phi|\psi\rangle^{*}$。一组正交归一完备基 $\{|n\rangle\}$ 满足 $\langle m|n\rangle=\delta_{mn}$ 与完备性 $\sum_n|n\rangle\langle n|=\hat{I}$，任意态可展开为 $|\psi\rangle=\sum_n c_n|n\rangle$，$c_n=\langle n|\psi\rangle$。

在矩阵表示中，右矢是列向量、左矢是行向量，$|\phi\rangle\langle\psi|$ 是矩阵（算符）。算符 $\hat{A}$ 的矩阵元为 $A_{ij}=\langle i|\hat{A}|j\rangle$，期望值 $\langle\hat{A}\rangle=\langle\psi|\hat{A}|\psi\rangle$。两个独立系统的联合态写成直积 $|\alpha\rangle\otimes|\beta\rangle=|\alpha\rangle|\beta\rangle$，其空间维数为两者维数之积。

自旋 $1/2$ 的态空间是二维复 Hilbert 空间，任意态可写成 $|\chi\rangle=\alpha|\uparrow\rangle+\beta|\downarrow\rangle$，且 $|\alpha|^{2}+|\beta|^{2}=1$。在 $S_z$ 基上测量，得 $+\hbar/2$ 与 $-\hbar/2$ 的概率分别为 $|\alpha|^{2}$ 与 $|\beta|^{2}$，这正是量子比特的数学原型。

### 2.2 自旋算符与本征态

!!! abstract "定理 2.1（自旋算符的代数）"
    自旋算符 $\hat{S}_x,\hat{S}_y,\hat{S}_z$ 满足与轨道角动量相同的对易关系
    
    $$[\hat{S}_i,\hat{S}_j]=i\hbar\epsilon_{ijk}\hat{S}_k,\qquad \hat{S}^{2}=\hat{S}_x^{2}+\hat{S}_y^{2}+\hat{S}_z^{2}=\frac{3}{4}\hbar^{2}.$$
    
    取 $\{|\uparrow\rangle,|\downarrow\rangle\}$ 为 $\hat{S}^{2},\hat{S}_z$ 的共同本征态，则 $\hat{S}_z|\uparrow\rangle=\frac{\hbar}{2}|\uparrow\rangle$，$\hat{S}_z|\downarrow\rangle=-\frac{\hbar}{2}|\downarrow\rangle$。对升降算符 $\hat{S}_{\pm}=\hat{S}_x\pm i\hat{S}_y$ 有 $\hat{S}_-|\uparrow\rangle=\hbar|\downarrow\rangle$、$\hat{S}_+|\downarrow\rangle=\hbar|\uparrow\rangle$，而 $\hat{S}_+|\uparrow\rangle=\hat{S}_-|\downarrow\rangle=0$。

??? note "推导"
    **目标**：由 $s=1/2$ 得到 $\hat{S}^{2}$ 的本征值 $\frac{3}{4}\hbar^{2}$ 与 $\hat{S}_z$ 的两个本征值 $\pm\frac{\hbar}{2}$，并说明 $\hat{S}_{\pm}$ 在两基矢之间的矩阵元为 $\hbar$。
    
    自旋量子数 $s=1/2$ 时，$\hat{S}^{2}$ 的本征值为 $s(s+1)\hbar^{2}=\frac{1}{2}\cdot\frac{3}{2}\hbar^{2}=\frac{3}{4}\hbar^{2}$。$\hat{S}_z$ 的 $2s+1=2$ 个本征值为 $m_s\hbar$，$m_s=\pm1/2$。
    
    由 $\hat{S}_{\pm}=\hat{S}_x\pm i\hat{S}_y$ 及对易关系 $[\hat{S}_z,\hat{S}_{\pm}]=\pm\hbar\hat{S}_{\pm}$ 可知，$\hat{S}_{\pm}|s,m_s\rangle$ 把 $m_s$ 升降一个单位；对 $s=1/2$ 的二维空间，升降只能在两个基矢之间进行，故矩阵元为 $\hbar$。$\square$

## 3. 泡利矩阵

### 3.1 定义与矩阵形式

!!! abstract "定义 3.1（泡利矩阵）"
    取 $|\uparrow\rangle=(1,0)^{T}$，$|\downarrow\rangle=(0,1)^{T}$，定义**泡利矩阵**（Pauli matrices）
    
    $$\sigma_x=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad \sigma_y=\begin{pmatrix}0&-i\\ i&0\end{pmatrix},\qquad \sigma_z=\begin{pmatrix}1&0\\0&-1\end{pmatrix},$$
    
    则自旋算符可以统一写成 $\hat{S}_i=\dfrac{\hbar}{2}\sigma_i$（$i=x,y,z$）。

### 3.2 代数性质

!!! abstract "定理 3.1（泡利矩阵的运算规则）"
    泡利矩阵满足
    
    $$\sigma_i^{2}=I,\qquad \{\sigma_i,\sigma_j\}=2\delta_{ij}I,\qquad [\sigma_i,\sigma_j]=2i\epsilon_{ijk}\sigma_k,$$
    
    其中 $\{A,B\}=AB+BA$ 为反对易子。由此可证 $(\boldsymbol{\sigma}\cdot\boldsymbol{a})(\boldsymbol{\sigma}\cdot\boldsymbol{b})=\boldsymbol{a}\cdot\boldsymbol{b}\,I+i\boldsymbol{\sigma}\cdot(\boldsymbol{a}\times\boldsymbol{b})$，并得到指数化公式
    
    $$\exp\left(-\frac{i\varphi}{2}\boldsymbol{\sigma}\cdot\boldsymbol{n}\right)=\cos\frac{\varphi}{2}\,I-i\sin\frac{\varphi}{2}\,\boldsymbol{\sigma}\cdot\boldsymbol{n}.$$

??? note "证明"
    **要证**：$(\boldsymbol{\sigma}\cdot\boldsymbol{a})(\boldsymbol{\sigma}\cdot\boldsymbol{b})=\boldsymbol{a}\cdot\boldsymbol{b}\,I+i\boldsymbol{\sigma}\cdot(\boldsymbol{a}\times\boldsymbol{b})$，并由此得到 $\exp\left(-\frac{i\varphi}{2}\boldsymbol{\sigma}\cdot\boldsymbol{n}\right)=\cos\frac{\varphi}{2}I-i\sin\frac{\varphi}{2}\boldsymbol{\sigma}\cdot\boldsymbol{n}$。
    
    先证 $(\boldsymbol{\sigma}\cdot\boldsymbol{a})(\boldsymbol{\sigma}\cdot\boldsymbol{b})=\sum_{ij}a_ib_j\sigma_i\sigma_j$。利用 $\sigma_i\sigma_j=\delta_{ij}I+i\epsilon_{ijk}\sigma_k$（由 $\{\sigma_i,\sigma_j\}=2\delta_{ij}I$ 与 $[\sigma_i,\sigma_j]=2i\epsilon_{ijk}\sigma_k$ 相加得到），得
    
    $$\sum_{ij}a_ib_j\sigma_i\sigma_j=\sum_{ij}a_ib_j\delta_{ij}I+i\sum_{ijk}\epsilon_{ijk}a_ib_j\sigma_k=\boldsymbol{a}\cdot\boldsymbol{b}\,I+i\boldsymbol{\sigma}\cdot(\boldsymbol{a}\times\boldsymbol{b}).$$
    
    取 $\boldsymbol{a}=\boldsymbol{b}=\boldsymbol{n}$（单位向量）得 $(\boldsymbol{\sigma}\cdot\boldsymbol{n})^{2}=I$。于是指数展开的偶次项为 $\sum_k(-1)^{k}(\varphi/2)^{2k}/(2k)!\,I=\cos(\varphi/2)I$，奇次项为 $-i\sin(\varphi/2)\,\boldsymbol{\sigma}\cdot\boldsymbol{n}$，合并即得指数化公式。$\square$

### 3.3 任意二能级体系的矩阵描述

任何 $2\times2$ 厄密矩阵都可以用单位矩阵与泡利矩阵展开：

$$H=A I+B\sigma_x+C\sigma_y+D\sigma_z.$$

常数 $A$ 只给所有能级加上同一平移，不改变动力学；其余三项可写成 $E\,\boldsymbol{\sigma}\cdot\boldsymbol{m}$，其中 $E=\sqrt{B^{2}+C^{2}+D^{2}}$，$\boldsymbol{m}=(B,C,D)/E$ 为单位方向。于是任意二能级体系的哈密顿量都等价于一个自旋 $1/2$ 在有效磁场 $\boldsymbol{m}$ 中的能量，演化算符也就是绕 $\boldsymbol{m}$ 的转动。这一对应是把原子、超导电路等不同物理系统统一为量子比特的基础，详见 [二能级体系与量子信息](qubit.md)。

## 4. 外场中自旋的演化

### 4.1 拉莫尔进动

!!! abstract "定理 4.1（均匀磁场中的自旋演化）"
    自旋磁矩在磁场中的哈密顿量为 $\hat{H}=-\hat{\boldsymbol{\mu}}_s\cdot\boldsymbol{B}=\dfrac{e}{m_e}\hat{\boldsymbol{S}}\cdot\boldsymbol{B}$。取 $\boldsymbol{B}=B\hat{z}$，则 $\hat{H}=\omega\hat{S}_z$，其中**拉莫尔频率**（Larmor frequency）$\omega=eB/m_e$。演化算符为
    
    $$\hat{U}(t)=\exp\left(-\frac{i\hat{H}t}{\hbar}\right)=\begin{pmatrix}e^{-i\omega t/2}&0\\0&e^{i\omega t/2}\end{pmatrix}.$$
    
    任意初态的自旋期望值绕 $z$ 轴以角速度 $\omega$ 进动，进动快慢只由 $B$ 决定，与初态无关。

??? note "推导"
    **目标**：以 $\hat{S}_x$ 的本征态为初态，用演化算符算出 $\langle\hat{S}_x\rangle$、$\langle\hat{S}_y\rangle$、$\langle\hat{S}_z\rangle$，说明自旋矢量在 $xy$ 平面内以角速度 $\omega$ 绕 $z$ 轴进动。
    
    取初态为 $\hat{S}_x$ 的本征态 $|\uparrow\rangle_x=\frac{1}{\sqrt{2}}(1,1)^{T}$。由演化算符得
    
    $$|\phi(t)\rangle=\frac{1}{\sqrt{2}}\left(e^{-i\omega t/2},\,e^{i\omega t/2}\right)^{T}.$$
    
    计算 $\langle\hat{S}_x\rangle=\frac{\hbar}{2}\cos\omega t$，$\langle\hat{S}_y\rangle=\frac{\hbar}{2}\sin\omega t$，$\langle\hat{S}_z\rangle=0$。可见自旋矢量在 $xy$ 平面内匀速转动，角速度为 $\omega$，这正是经典陀螺的进动图像。$\square$

### 4.2 自旋共振

能级在磁场中劈裂为 $\Delta E=g_s\mu_BB$。若用频率满足 $h\nu=\Delta E$ 的电磁波照射，电子会在 $|\uparrow\rangle$ 与 $|\downarrow\rangle$ 之间跃迁，称为**电子自旋共振**（electron spin resonance, ESR）或电子顺磁共振。取 $g_s=2$、$B=1\ \mathrm{T}$，则 $\nu=g_s\mu_BB/h\approx28\ \mathrm{GHz}$，对应波长约 $1.1\ \mathrm{cm}$，落在微波波段。共振技术是测量原子、分子与材料中未成对电子结构的重要手段。

### 4.3 交变场与拉比振荡

若在 $z$ 方向恒定磁场之外再叠加一个沿 $x$ 方向、频率为 $\omega$ 的弱交变磁场 $B_1\cos\omega t$，自旋会在两个本征态之间周期性翻转，称为**拉比振荡**（Rabi oscillation）。在旋转波近似下，翻转概率为

$$P_{\uparrow\to\downarrow}(t)=\frac{\Omega^{2}}{\Omega^{2}+\delta^{2}}\sin^{2}\left(\frac{\sqrt{\Omega^{2}+\delta^{2}}}{2}t\right),$$

其中 $\Omega=\gamma B_1/2$ 为拉比频率，$\delta=\omega-\omega_0$ 为失谐。当 $\delta=0$ 时，经过时间 $t=\pi/\Omega$ 自旋完全翻转，这一 $\pi$ 脉冲是核磁共振与量子比特操控中最基本的操作。

!!! abstract "命题 4.1（拉比振荡的翻转概率）"
    设电子自旋处于沿 $z$ 的恒定磁场 $B$ 与沿 $x$ 的弱交变场 $B_1\cos\omega t$ 中，其旋磁比 $\gamma=g_s\mu_B/\hbar$。记拉比频率 $\Omega=\gamma B_1/2$、失谐 $\delta=\omega-\omega_0$（$\omega_0=\gamma B$ 为拉莫尔频率），则在旋转波近似下，$t=0$ 时处于 $|\uparrow\rangle$ 的自旋在 $t$ 时刻被测得处于 $|\downarrow\rangle$ 的概率为
    
    $$P_{\uparrow\to\downarrow}(t)=\frac{\Omega^{2}}{\Omega^{2}+\delta^{2}}\sin^{2}\left(\frac{\sqrt{\Omega^{2}+\delta^{2}}}{2}t\right).$$

??? note "推导"
    **目标**：在旋转坐标系中写出有效哈密顿量 $\hat{H}_{\mathrm{eff}}$，求出本征值 $\pm\frac{\hbar}{2}\sqrt{\Omega^{2}+\delta^{2}}$，由演化算符得到 $|\uparrow\rangle\to|\downarrow\rangle$ 的振幅，取模方即得 $P_{\uparrow\to\downarrow}(t)$。
    
    在随外场以频率 $\omega$ 旋转的坐标系中，恒定场引起的拉莫尔进动被消去，只剩交变场的横向分量。记失谐 $\delta=\omega-\omega_0$，旋转波近似下的有效哈密顿量为
    
    $$\hat{H}_{\mathrm{eff}}=\frac{\hbar}{2}\begin{pmatrix}-\delta&\Omega\\ \Omega&\delta\end{pmatrix}.$$
    
    其本征值为 $\pm\frac{\hbar}{2}\sqrt{\Omega^{2}+\delta^{2}}$。对本征态展开并作用演化算符 $\exp(-i\hat{H}_{\mathrm{eff}}t/\hbar)$，初态 $|\uparrow\rangle$ 落在 $|\downarrow\rangle$ 上的振幅为 $-i\frac{\Omega}{\sqrt{\Omega^{2}+\delta^{2}}}\sin\frac{\sqrt{\Omega^{2}+\delta^{2}}}{2}t$。
    
    **结论**：取模方得 $P_{\uparrow\to\downarrow}(t)=\frac{\Omega^{2}}{\Omega^{2}+\delta^{2}}\sin^{2}\left(\frac{\sqrt{\Omega^{2}+\delta^{2}}}{2}t\right)$；当 $\delta=0$ 时它在 $t=\pi/\Omega$ 处等于 $1$，即 $\pi$ 脉冲使自旋完全翻转。$\square$

## 5. 自旋–轨道耦合

### 5.1 耦合的物理来源

!!! abstract "定义 5.1（自旋–轨道耦合）"
    电子在核电场中运动，在电子静止系中看到原子核绕其运动，从而感受到等效磁场。该磁场与电子自旋磁矩相互作用，能量为
    
    $$\hat{W}=\frac{\mu_0}{8\pi}\frac{Ze^{2}}{m_e^{2}r^{3}}\,\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}},$$
    
    称为**自旋–轨道耦合**（spin–orbit coupling）。其中因子 $1/8\pi$ 已包含相对论修正带来的 $1/2$。

### 5.2 总角动量与精细结构

!!! abstract "定理 5.1（总角动量与能级劈裂）"
    耦合存在时 $\hat{\boldsymbol{l}}$ 与 $\hat{\boldsymbol{s}}$ 均不守恒，但总角动量 $\hat{\boldsymbol{j}}=\hat{\boldsymbol{l}}+\hat{\boldsymbol{s}}$ 守恒，$[\hat{j}^{2},\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}]=[\hat{j}_z,\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}]=0$。对电子 $s=1/2$，
    
    $$j=l+\frac{1}{2}\ \text{或}\ j=l-\frac{1}{2}\ (l>0),$$
    
    且 $\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}$ 的平均值为
    
    $$\langle\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}\rangle=\frac{\hbar^{2}}{2}\begin{cases}l, & j=l+\frac{1}{2},\\[2pt]-(l+1), & j=l-\frac{1}{2}.\end{cases}$$
    
    不同 $j$ 的能级因此劈裂，形成**精细结构**（fine structure）。

??? note "推导"
    **目标**：把 $\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}$ 用 $\hat{j}^{2},\hat{l}^{2},\hat{s}^{2}$ 表示，在 $|l,s,j,m_j\rangle$ 上取期望值，得到 $j=l\pm\frac12$ 时分别为 $\frac{\hbar^{2}}{2}l$ 与 $-\frac{\hbar^{2}}{2}(l+1)$。
    
    由 $\hat{\boldsymbol{j}}^{2}=(\hat{\boldsymbol{l}}+\hat{\boldsymbol{s}})^{2}=\hat{l}^{2}+\hat{s}^{2}+2\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}$ 得
    
    $$\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}=\frac{1}{2}\left(\hat{j}^{2}-\hat{l}^{2}-\hat{s}^{2}\right).$$
    
    在 $|l,s,j,m_j\rangle$ 上取期望值，代入 $\hat{j}^{2}\to j(j+1)\hbar^{2}$、$\hat{l}^{2}\to l(l+1)\hbar^{2}$、$\hat{s}^{2}\to s(s+1)\hbar^{2}=\frac{3}{4}\hbar^{2}$，得
    
    $$\langle\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}\rangle=\frac{\hbar^{2}}{2}\left[j(j+1)-l(l+1)-\frac{3}{4}\right].$$
    
    当 $j=l+1/2$ 时方括号为 $l$；当 $j=l-1/2$ 时为 $-(l+1)$。
    
    **结论**：$\langle\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}\rangle=\frac{\hbar^{2}}{2}l$（$j=l+\frac12$），$\langle\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}\rangle=-\frac{\hbar^{2}}{2}(l+1)$（$j=l-\frac12$）。$\square$

把 $\langle\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}\rangle$ 代入 $\hat{W}$ 即得两能级的能量差，量级为 $|E_n|\alpha^{2}Z^{2}/[nl(l+1)]$，其中 $\alpha\approx1/137$ 为精细结构常数。对 $n=2,l=1$ 的氢原子，劈裂约为 $10^{-5}\ \mathrm{eV}$ 量级，远小于主能级间距 $10.2\ \mathrm{eV}$，故称“精细”结构。$l=0$ 时 $\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}=0$，能级不劈裂。

考虑自旋–轨道耦合后，原子的总磁矩沿总角动量方向的分量可写成 $\mu_j=-g_j\mu_B\hat{j}/\hbar$，其中

$$g_j=1+\frac{j(j+1)-l(l+1)+s(s+1)}{2j(j+1)}$$

称为**朗德 g 因子**（Landé g factor）。它把轨道磁矩（$g_l=1$）与自旋磁矩（$g_s=2$）按权重合成，是解释反常 Zeeman 效应与磁共振频率的关键。

## 例题

!!! example "例 1（Stern–Gerlach 偏转估算）"
    银原子束以 $v=500\ \mathrm{m/s}$ 沿 $x$ 方向穿过长 $L=0.1\ \mathrm{m}$、梯度 $dB/dz=100\ \mathrm{T/m}$ 的磁场区。取原子质量 $m\approx1.8\times10^{-25}\ \mathrm{kg}$，$\mu_z=\pm\mu_B$，估算屏上两束的间距。

??? note "解答"
    受力 $F_z=\mu_z\,dB/dz=\pm9.274\times10^{-24}\times100=\pm9.274\times10^{-22}\ \mathrm{N}$，加速度 $a=F_z/m\approx\pm5.15\times10^{3}\ \mathrm{m/s^{2}}$。
    
    穿越时间 $t=L/v=2\times10^{-4}\ \mathrm{s}$，偏转 $z=\frac{1}{2}at^{2}\approx\pm1.03\times10^{-4}\ \mathrm{m}$。两束间距约为 $2|z|\approx0.2\ \mathrm{mm}$，与实验观测量级相符。$\square$

!!! example "例 2（$\sigma_y$ 的本征态与测量概率）"
    求 $\sigma_y$ 的本征值与本征态，并求态 $\alpha|\uparrow\rangle+\beta|\downarrow\rangle$ 上测量 $S_y$ 得 $\pm\hbar/2$ 的概率。

??? note "解答"
    $\sigma_y=\begin{pmatrix}0&-i\\ i&0\end{pmatrix}$，特征方程为 $\lambda^{2}-1=0$，本征值为 $\pm1$。对应本征态为 $|\uparrow\rangle_y=\frac{1}{\sqrt{2}}(1,i)^{T}$、$|\downarrow\rangle_y=\frac{1}{\sqrt{2}}(1,-i)^{T}$。
    
    把 $(\alpha,\beta)^{T}$ 在 $S_y$ 基上展开，得系数 $\frac{1}{\sqrt{2}}(\alpha-i\beta)$ 与 $\frac{1}{\sqrt{2}}(\alpha+i\beta)$。两概率分别为 $\frac{1}{2}|\alpha-i\beta|^{2}$ 与 $\frac{1}{2}|\alpha+i\beta|^{2}$，相加为 $|\alpha|^{2}+|\beta|^{2}=1$。$\square$

!!! example "例 3（$2p$ 态的精细结构）"
    氢原子 $2p$ 态（$l=1$）在自旋–轨道耦合下分裂为几个能级？用 $\langle\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}\rangle$ 说明哪一能级更低。

??? note "解答"
    $l=1,s=1/2$，故 $j=3/2$ 或 $j=1/2$，共两个能级（$2p_{3/2}$ 与 $2p_{1/2}$）。由定理 5.1，$j=3/2$ 时 $\langle\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}\rangle=\frac{\hbar^{2}}{2}\cdot1=\frac{\hbar^{2}}{2}$；$j=1/2$ 时 $\langle\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}\rangle=-\hbar^{2}$。
    
    氢原子中 $\hat{W}$ 的系数为正，故 $j=1/2$ 的态能量更低，两能级间距正比于 $\frac{3}{2}\hbar^{2}$ 与该系数的乘积。$\square$

## 习题

1. 证明 $\sigma_x\sigma_y=i\sigma_z$，并由此说明 $\sigma_x$ 与 $\sigma_y$ 不能同时对角化。
2. 在 $\sigma_z$ 表象中求 $\sigma_x$ 的本征值与本征态；若电子处于 $|\uparrow\rangle_z$，测量 $S_x$ 得 $+\hbar/2$ 的概率是多少？
3. 电子处于 $B=0.5\ \mathrm{T}$ 的均匀磁场中，求拉莫尔频率以及自旋矢量转过 $180^{\circ}$ 所需的时间。
4. 某电子态 $l=2$，自旋–轨道耦合给出哪些总角动量量子数 $j$？分别求 $\langle\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}\rangle$。

??? note "习题答案"
    **1.** 直接相乘 $\sigma_x\sigma_y=\begin{pmatrix}0&1\\1&0\end{pmatrix}\begin{pmatrix}0&-i\\ i&0\end{pmatrix}=\begin{pmatrix}i&0\\0&-i\end{pmatrix}=i\sigma_z$。若两者可同时对角化则应对易，但 $[\sigma_x,\sigma_y]=2i\sigma_z\neq0$，矛盾。
    
    **2.** $\sigma_x$ 的本征值为 $\pm1$，本征态为 $\frac{1}{\sqrt{2}}(1,1)^{T}$ 与 $\frac{1}{\sqrt{2}}(1,-1)^{T}$。态 $(1,0)^{T}$ 在两个本征态上的投影模方各为 $1/2$，故测得 $+\hbar/2$ 的概率为 $1/2$。
    
    **3.** $\omega=eB/m_e=1.759\times10^{11}\times0.5\approx8.8\times10^{10}\ \mathrm{rad/s}$。转过 $\pi$ 需 $t=\pi/\omega\approx3.6\times10^{-11}\ \mathrm{s}$。
    
    **4.** $l=2,s=1/2$，故 $j=5/2$ 或 $3/2$。$j=5/2$ 时 $\langle\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}\rangle=\hbar^{2}l/2=\hbar^{2}$；$j=3/2$ 时 $\langle\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}\rangle=-\hbar^{2}(l+1)/2=-\frac{3}{2}\hbar^{2}$。

## 相关页面

- 先修：[氢原子与角动量](hydrogen.md)、[物理量的测量与算符](measurement.md)
- 后续：[交换对称性与多电子原子](many-electron.md)、[二能级体系与量子信息](qubit.md)
- 延伸：[量子技术：通信、计算与测量](quantum-tech.md) 中的自旋共振与量子传感

## 教材出处

教材：*量子物理*（讲义 2025 修订版），第 5 章“自旋”，PDF p.140–157。
