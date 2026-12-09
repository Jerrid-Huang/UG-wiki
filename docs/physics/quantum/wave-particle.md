# 波粒二象性与不确定关系

普朗克与爱因斯坦把量子概念引入光的理论后，德布罗意反过来假设实物粒子也有波。本页给出德布罗意关系、电子衍射的实验证据、海森堡不确定关系，以及波函数的统计诠释与态叠加原理——这四条构成了量子力学最基础的概念框架。

!!! tip "前置与后续"
    前置：[量子论的起源：黑体辐射、光电效应与原子模型](origins.md) 中的光子能量与动量关系。后续：[薛定谔方程与一维定态问题](schrodinger.md)、[物理量的测量与算符](measurement.md)、[二能级体系与量子信息](qubit.md)。

## 1. 德布罗意物质波

### 1.1 德布罗意关系

光在传播时显示波动性、在转移能量时显示粒子性，两者从不同时出现。1923 年德布罗意提出：静止质量不为零的实物粒子同样具有波动性，爱因斯坦对光子成立的能量、动量关系也应适用于实物粒子。

!!! abstract "定义 1.1（德布罗意关系）"
    质量为 $m$、速度为 $v$ 的自由粒子对应一列**物质波**（matter wave，又称德布罗意波），其波长与频率由

    $$\lambda=\frac{h}{p},\qquad \nu=\frac{E}{h},\qquad \boldsymbol{p}=\hbar\boldsymbol{k},\qquad E=\hbar\omega$$

    给出，其中 $p=mv/\sqrt{1-v^2/c^2}$ 为相对论动量，$E$ 为总能量。$\lambda$ 称为**德布罗意波长**（de Broglie wavelength）。

在非相对论极限 $v\ll c$ 下，$p=\sqrt{2mK}$，其中 $K$ 为动能，于是

$$\lambda=\frac{h}{\sqrt{2mK}}=\frac{hc}{\sqrt{2m_ec^2K}}\approx\frac{1.226\,\mathrm{nm}}{\sqrt{K/\mathrm{eV}}} .$$

各类客体的德布罗意波长相去极远：

| 客体 | 能量或速度 | $\lambda$ |
| :--- | :--- | :--- |
| 电子 | $1\,\mathrm{eV}$ | $1.23\,\mathrm{nm}$ |
| 电子 | $100\,\mathrm{keV}$ | $\approx4\,\mathrm{pm}$ |
| 热中子 | $0.025\,\mathrm{eV}$ | $0.18\,\mathrm{nm}$ |
| 灰尘（$1\,\mathrm{mg}$） | $5\,\mu\mathrm{m\,s^{-1}}$ | $1.3\times10^{-22}\,\mathrm{m}$ |

对宏观物体，$h$ 极小而使 $\lambda$ 远小于物体自身尺度，波动性无从显现；对电子、中子等微观粒子，$\lambda$ 可与原子间距相比，波动性成为必须考虑的因素。这正是量子效应只在微观尺度显现的原因。

### 1.2 相速度与群速度

物质波有两种速度必须区分。相速度是等相面的传播速度 $V=\omega/k=E/p=c^2/v$，它大于光速，并不对应粒子的机械运动；群速度是波包整体的移动速度 $v_g=d\omega/dk$，由色散关系 $\omega=\sqrt{c^2k^2+m^2c^2/\hbar^2}$ 得

$$v_g=\frac{d\omega}{dk}=\frac{c^2k}{\omega}=\frac{c^2p}{E}=v .$$

可见只有群速度才等于粒子速度，因此物质波不能简单理解为机械波，它是**概率波**，只有 $|\psi|^2$ 才有物理意义。

### 1.3 从驻波条件到角动量量子化

德布罗意的驻波图像可以直接给出玻尔的角动量量子化条件，这也是物质波概念最早的定量支持。

!!! abstract "命题 1.1（驻波条件与角动量量子化）"
    设电子的质量为 $m_e$、速率为 $v$，在半径为 $r$ 的圆轨道上绕核运动。若物质波沿轨道形成**驻波**，即轨道周长是德布罗意波长 $\lambda=h/(m_ev)$ 的整数倍：$2\pi r=n\lambda$（$n=1,2,3,\cdots$），则电子的轨道角动量只能取

    $$L=m_evr=n\hbar,\qquad n=1,2,3,\cdots$$

    即角动量是 $\hbar$ 的整数倍，这正是玻尔模型中的角动量量子化条件。

??? note "证明"
    **要证**：由驻波条件 $2\pi r=n\lambda$ 与 $\lambda=h/(m_ev)$ 推出 $m_evr=n\hbar$。

    设电子在半径为 $r$ 的圆轨道上以速度 $v$ 绕核运动。德布罗意假设：只有物质波沿轨道形成**驻波**时电子才能稳定存在，即轨道周长是波长的整数倍，

    $$2\pi r=n\lambda,\qquad n=1,2,3,\cdots$$

    代入 $\lambda=h/(m_ev)$ 得 $2\pi r m_ev=nh$，即

    $$m_evr=n\hbar .$$

    这正是玻尔模型中的角动量量子化条件。非驻波轨道上物质波干涉相消，电子无法形成稳定状态。$\square$

## 2. 物质波的实验验证：电子衍射

### 2.1 戴维逊–革末实验

1927 年戴维逊与革末在研究镍靶的电子反射时，因真空系统漏气而使镍靶氧化，修复后发现散射电子出现几处尖锐峰值；用显微镜检查发现镍靶已形成晶体。这些峰值正是电子在镍单晶上的衍射极大。同年汤姆逊用多晶铂箔观察到环状电子衍射图样。两类实验共同证实了物质波的存在，德布罗意获 1929 年诺贝尔物理学奖，戴维逊与汤姆逊分享 1937 年诺贝尔物理学奖。

!!! abstract "定理 2.1（物质波的晶体衍射条件）"
    波长为 $\lambda$ 的物质波以掠射角 $\theta$ 入射到晶面间距为 $d$ 的晶体上，只有满足

    $$2d\sin\theta=k\lambda,\qquad k=1,2,3,\cdots$$

    的方向上才出现衍射极大（Bragg 条件）。它与 X 射线衍射的条件完全相同，故晶体可以作为物质波的“光栅”。

电子显微镜正是利用短波长提高分辨率的例子：$100\,\mathrm{keV}$ 电子的德布罗意波长约为 $4\,\mathrm{pm}$，比可见光小五个数量级，因而能分辨原子尺度的结构。

### 2.2 单电子双缝干涉

更直接的证据来自单电子双缝干涉。用极弱的电子源（约 $10^3$ 个/秒）与电子双棱镜积累数据，起初只有散乱的点，累积到数万个电子时才浮现清晰的干涉条纹。单个电子的落点随机，却服从同一干涉图样，说明波函数描述的是概率分布，而干涉是单个电子与自身干涉的结果。中子、原子、分子乃至大分子的衍射实验随后也相继成功。

## 3. 不确定关系

### 3.1 关系的表述

平面波在空间无限延展，动量完全确定而位置完全不确定；实际粒子的波包在空间有宽度 $\Delta x$，它由一群波矢不同的平面波叠加而成，故动量也有宽度 $\Delta k$。两者的乘积被傅里叶变换锁定，这就是**不确定关系**（uncertainty relation）的根源。

!!! abstract "定理 3.1（海森堡不确定关系）"
    对任意量子态，位置与动量的涨落满足

    $$\Delta x\,\Delta p_x\ge\frac\hbar2,\qquad \Delta y\,\Delta p_y\ge\frac\hbar2,\qquad \Delta z\,\Delta p_z\ge\frac\hbar2,$$

    能量与时间之间也有

    $$\Delta t\,\Delta E\ge\frac\hbar2 .$$

    更一般地，若两个厄密算符满足 $[\hat A,\hat B]=i\hat C$，则 $\Delta A\,\Delta B\ge\frac12|\langle\hat C\rangle|$。

### 3.2 推导与估算

下面用单缝衍射把定理 3.1 的量级来源算清楚，并用高斯波包说明下界 $\hbar/2$ 确实可以取到。

??? note "推导"
    **目标**：由缝宽 $a$ 决定的角分布算出 $\Delta x\,\Delta p_x\sim h$，再用高斯波包得到 $\Delta x\,\Delta p_x=\hbar/2$。

    用单缝衍射作量级估计。宽为 $a$ 的缝把粒子位置限制在 $\Delta x\sim a$ 的范围内；出射后在屏上的角分布半宽为 $\Delta\theta\approx\lambda/a$，故横向动量不确定度为

    $$\Delta p_x=p\Delta\theta\approx\frac{h}{\lambda}\cdot\frac{\lambda}{a}=\frac{h}{\Delta x},$$

    即 $\Delta x\,\Delta p_x\gtrsim h$。用高斯波包可算得更精确的等号结果：取 $\psi(x)=(\pi\sigma^2)^{-1/4}e^{-x^2/(2\sigma^2)}$，则 $\Delta x=\sigma/\sqrt2$、$\Delta p=\hbar/(\sqrt2\sigma)$，乘积恰为 $\hbar/2$。

    **结论**：单缝估计给出量级 $\Delta x\,\Delta p_x\gtrsim h$；高斯波包给出 $\Delta x\,\Delta p_x=\hbar/2$，恰达到定理 3.1 的下界，故高斯波包是满足最小不确定关系的态。严格的一般证明见[物理量的测量与算符](measurement.md)。$\square$

不确定关系不是测量仪器不精确造成的，而是量子态本身的属性：一个态不可能同时具有确定的位置与动量。它也给出估算基态能量的快捷方法——把粒子限制在 $\Delta x$ 内必然带来 $\sim\hbar/\Delta x$ 的动量，从而抬高能量（见例 6.2）。历史上正是由它判定原子核内不可能存在稳定的电子。

能量的不确定度还与状态寿命成反比：原子激发态的平均寿命 $\tau$ 给出发射谱线的自然宽度 $\Delta\nu\sim1/(2\pi\tau)$。寿命越短，谱线越宽；理想定态 $\Delta E\to0$ 对应 $\tau\to\infty$，这正是“定态”一词的本义。

## 4. 波函数的统计诠释与归一化

### 4.1 统计诠释与归一化

经典力学用相空间轨道 $(\boldsymbol{r}(t),\boldsymbol{p}(t))$ 描述状态；量子力学则假定物质波对应一个**波函数**（wave function）$\psi(\boldsymbol{r},t)$，它完全描述系统的状态。1927 年玻恩给出统计诠释：

!!! abstract "定义 4.1（波函数与概率密度）"
    物质波是**概率波**（probability wave）。波函数的模平方

    $$\rho(\boldsymbol{r},t)=|\psi(\boldsymbol{r},t)|^2$$

    是**概率密度**（probability density），$\rho\,dx\,dy\,dz$ 等于 $t$ 时刻在体积元 $dx\,dy\,dz$ 内找到粒子的概率。波函数本身不可观测，可观测的是它给出的概率分布与各物理量的期望值。

!!! abstract "定理 4.1（归一化条件）"
    粒子必定出现在空间中某处，故

    $$\iiint_{\mathbb{R}^3}|\psi(\boldsymbol{r},t)|^2\,dx\,dy\,dz=1 .$$

    若 $\iiint|\psi|^2d^3r=N$ 有限，则 $\psi/\sqrt N$ 已归一化。$\psi$ 与 $C\psi$（$C\ne0$ 为复常数）描述同一状态，故波函数有整体相位与模长的任意性。

### 4.2 期望值、内积与表象

归一化后，位置与动量的期望值分别为

$$\langle\boldsymbol{r}\rangle=\iiint\psi^*\boldsymbol{r}\psi\,d^3r,\qquad \langle\boldsymbol{p}\rangle=\iiint\psi^*(-i\hbar\nabla)\psi\,d^3r,$$

涨落定义为 $(\Delta x)^2=\langle x^2\rangle-\langle x\rangle^2$。平方可积的波函数在加法与数乘下构成线性空间 $L^2(\mathbb{R}^3)$，定义内积 $(f,g)=\iiint f^*g\,d^3r$ 后成为可分的希尔伯特空间；不同状态正交即 $(f,g)=0$。平面波 $e^{i(kx-\omega t)}$ 平方不可积，实际计算时可截取长度 $L$ 的区间作**箱归一化**，乘以因子 $1/\sqrt L$。

同一状态可以用不同**表象**（representation）描述。坐标表象的波函数 $\psi(\boldsymbol{r})$ 与动量表象的波函数 $\phi(\boldsymbol{p})$ 互为傅里叶变换：

$$\phi(\boldsymbol{p})=\frac{1}{(2\pi\hbar)^{3/2}}\iiint\psi(\boldsymbol{r})e^{-i\boldsymbol{p}\cdot\boldsymbol{r}/\hbar}d^3r,\qquad \int|\phi|^2d^3p=\int|\psi|^2d^3r=1 .$$

$|\phi(\boldsymbol{p})|^2$ 给出动量分布。两种描述含同样多的信息，正如信号在时域与频域的两种表示；这也暗示动量对应算符 $-i\hbar\nabla$，详见[物理量的测量与算符](measurement.md)。

## 5. 态叠加原理

### 5.1 原理与干涉项

薛定谔方程是线性齐次方程：若 $\psi_1$、$\psi_2$ 都是解，则它们的线性组合也是解。这一数学性质对应量子力学的又一条基本假设。

!!! abstract "定义 5.1（态叠加原理）"
    若 $\psi_1$ 与 $\psi_2$ 是系统可能的状态，则

    $$\psi=c_1\psi_1+c_2\psi_2,\qquad c_1,c_2\text{ 为不全为零的复常数},$$

    也是系统可能的状态。归一化后 $|c_1|^2+|c_2|^2=1$，$|c_1|^2$ 与 $|c_2|^2$ 分别是系统处于 $\psi_1$ 与 $\psi_2$ 的概率。

叠加的直接后果是干涉项。由 $|\psi|^2=|c_1\psi_1+c_2\psi_2|^2$ 展开得

$$|\psi|^2=|c_1\psi_1|^2+|c_2\psi_2|^2+2\,\mathrm{Re}\left(c_1^*c_2\psi_1^*\psi_2\right),$$

末项可正可负，使概率分布偏离两项之和——这正是双缝干涉条纹的起源。

### 5.2 与经典波的区别

与经典波不同，这里的叠加不是场强的叠加，而是**概率幅**（probability amplitude）的叠加；单粒子也能与自身干涉，而经典波需要大量粒子集体运动才能显现。以两个能量本征态的叠加为例，

$$\psi=c_1\phi_1e^{-iE_1t/\hbar}+c_2\phi_2e^{-iE_2t/\hbar},$$

则 $|\psi|^2$ 中含有 $\cos[(E_2-E_1)t/\hbar]$ 的交叉项，概率密度以角频率 $\omega_{21}=(E_2-E_1)/\hbar$ 振荡。这既说明定态的叠加一般不再是定态，也给出了原子跃迁辐射频率的来源。

## 例题

!!! example "例 6.1（德布罗意波长的量级）"
    求动能为 $1\,\mathrm{eV}$ 的电子的德布罗意波长；再求质量 $1\,\mathrm{mg}$、速度 $5\,\mu\mathrm{m\,s^{-1}}$ 的灰尘的德布罗意波长。

??? note "解答"
    $1\,\mathrm{eV}\ll m_ec^2=0.511\,\mathrm{MeV}$，可用非相对论公式：

    $$\lambda=\frac{h}{\sqrt{2m_eK}}=\frac{hc}{\sqrt{2m_ec^2K}}=\frac{1240\,\mathrm{eV\cdot nm}}{\sqrt{2\times0.511\times10^6\times1}\,\mathrm{eV}}\approx1.23\,\mathrm{nm}.$$

    灰尘的动量 $p=mv=10^{-6}\times5\times10^{-6}=5\times10^{-12}\,\mathrm{kg\,m\,s^{-1}}$，故

    $$\lambda=\frac{h}{p}=\frac{6.63\times10^{-34}}{5\times10^{-12}}\approx1.3\times10^{-22}\,\mathrm{m},$$

    比原子核还小许多个数量级，波动性完全不可观测。$\square$

!!! example "例 6.2（用不确定关系估算氢原子基态）"
    设电子被限制在尺度为 $a$ 的范围内，用不确定关系估算氢原子的基态能量与半径。

??? note "解答"
    取 $\Delta x\sim a$，则 $p\sim\hbar/a$，电子的能量约为

    $$E(a)\approx\frac{\hbar^2}{2m_ea^2}-\frac{e^2}{4\pi\varepsilon_0a}.$$

    令 $dE/da=0$：$-\frac{\hbar^2}{m_ea^3}+\frac{e^2}{4\pi\varepsilon_0a^2}=0$，得

    $$a=\frac{4\pi\varepsilon_0\hbar^2}{m_ee^2}=a_0=0.529\,\mathrm{Å},$$

    代回得 $E_{\min}=-\frac{e^2}{8\pi\varepsilon_0a_0}=-13.6\,\mathrm{eV}$，与玻尔模型及精确解一致。$\square$

!!! example "例 6.3（波函数的归一化）"
    设一维波函数为 $\psi(x)=A(a^2-x^2)$（$|x|\le a$），$|x|>a$ 时为零。求归一化常数 $A$。

??? note "解答"
    由归一化条件

    $$1=|A|^2\int_{-a}^{a}(a^2-x^2)^2dx=2|A|^2\int_0^a(a^4-2a^2x^2+x^4)dx=\frac{16}{15}|A|^2a^5,$$

    故 $A=\sqrt{\frac{15}{16a^5}}$（取正实数）。$\square$

## 习题

1. 求动能为 $100\,\mathrm{eV}$、$1\,\mathrm{keV}$、$100\,\mathrm{keV}$ 的电子的德布罗意波长（第三问说明非相对论近似的误差方向）。
2. 一维无限深势阱宽为 $a$，用不确定关系估算其基态能量，并与精确值 $\frac{\pi^2\hbar^2}{2ma^2}$ 比较。
3. 把波函数 $\psi(x)=Ae^{-x^2/(2\sigma^2)}$ 归一化，并求 $\Delta x$ 与 $\Delta p$。
4. 设粒子通过双缝的态为 $\psi=c_1\psi_1+c_2\psi_2$，写出屏上的概率密度。若用探测器确定粒子从哪条缝通过，干涉项会怎样变化？

??? note "习题答案"
    **1.** 由 $\lambda=\frac{1.226}{\sqrt{K/\mathrm{eV}}}\,\mathrm{nm}$，得 $100\,\mathrm{eV}$ 时 $0.123\,\mathrm{nm}$，$1\,\mathrm{keV}$ 时 $0.0388\,\mathrm{nm}$，$100\,\mathrm{keV}$ 时 $3.88\,\mathrm{pm}$。

    $100\,\mathrm{keV}$ 已占电子静能的 $20\%$，真实动量比非相对论值更大，故真实波长略小于上述估计。

    **2.** 取 $\Delta x\sim a$，$p\sim\hbar/a$，则 $E\sim\frac{\hbar^2}{2ma^2}$，与精确值只差一个 $\pi^2$ 量级的因子；两种估计都给出 $E\propto1/(ma^2)$ 的标度关系，这正是估算的价值所在。

    **3.** $\int|\psi|^2dx=|A|^2\sigma\sqrt{\pi}=1$，故 $A=(\pi\sigma^2)^{-1/4}$。由定理 3.1 下方的推导（高斯波包），$\Delta x=\sigma/\sqrt2$，$\Delta p=\hbar/(\sqrt2\sigma)$，乘积为 $\hbar/2$。

    **4.** $|\psi|^2=|c_1\psi_1|^2+|c_2\psi_2|^2+2\mathrm{Re}(c_1^*c_2\psi_1^*\psi_2)$，末项即干涉项。

    若探测器给出粒子经由哪条缝的信息，两束“路径”不再相干，交叉项的相干平均为零，屏上只剩 $|c_1\psi_1|^2+|c_2\psi_2|^2$，条纹消失。

## 相关页面

- 本区目录：[量子物理](../index.md)
- 前置：[量子论的起源：黑体辐射、光电效应与原子模型](origins.md)、[光的特性：几何光学、干涉、衍射与偏振](light.md)
- 后续：[薛定谔方程与一维定态问题](schrodinger.md)、[物理量的测量与算符](measurement.md)
- 应用：[二能级体系与量子信息](qubit.md)、[自旋与泡利矩阵](spin.md)

## 教材出处

教材：*量子物理*（2025 修订版讲义），第 3 章“波函数与薛定谔方程”，PDF p.72–89。
