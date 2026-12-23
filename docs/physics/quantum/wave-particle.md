# 波粒二象性与不确定关系

Planck 与 Einstein 把量子概念引入光的理论后，de Broglie 反过来假设实物粒子也有波，把光与实物粒子的**波粒二象性**（wave–particle duality）统一在同一图像中。本页沿「物质波假设 → 电子衍射实验 → 不确定关系 → 波函数统计诠释 → 态叠加」的概念链，建立从经典粒子图像到概率幅的转折，为后续薛定谔方程与测量理论做准备。

!!! tip "前置与后续"
    前置：[光的特性：几何光学、干涉、衍射与偏振](light.md) 中的相干条件，[量子论的起源：黑体辐射、光电效应与原子模型](origins.md) 中的光子能量–动量关系与 Bohr 模型。
    后续：[薛定谔方程与一维定态问题](schrodinger.md) 中的平面波与定态方程，[物理量的测量与算符](measurement.md) 中的算符、期望值与不确定关系的一般证明。

## 1. 物质波与 de Broglie 关系

光在传播时显示波动性、在与物质交换能量时显示粒子性，两类性质在不同实验中分别显现。1923 年 de Broglie 提出：静止质量不为零的实物粒子同样具有波动性，对光子成立的能量–动量关系也应适用于实物粒子。

!!! abstract "定义 1.1（de Broglie 关系）"
    质量为 $m$、速度为 $v$ 的自由粒子对应一列**物质波**（matter wave，又称 de Broglie 波），其波长与频率由

    $$\lambda=\frac{h}{p},\qquad \nu=\frac{E}{h},\qquad \boldsymbol p=\hbar\boldsymbol k,\qquad E=\hbar\omega$$

    给出。其中 $m$ 为静止质量，$\gamma=1/\sqrt{1-v^2/c^2}$，$p=\gamma mv$ 为相对论动量，$E=\gamma mc^2$ 为总能量（含静止能量），$\boldsymbol k$ 为波矢，$\omega=2\pi\nu$ 为角频率，$c$ 为真空光速；$\lambda$ 称为 **de Broglie 波长**（de Broglie wavelength）。$h=6.62607015\times10^{-34}\,\mathrm{J\,s}$，$\hbar=h/(2\pi)=1.054571817\times10^{-34}\,\mathrm{J\,s}$。

当 $v\ll c$ 时 $p=\sqrt{2mK}$，$K$ 为动能；对电子（$m=m_e$），

$$\lambda=\frac{h}{\sqrt{2m_eK}}=\frac{hc}{\sqrt{2m_ec^2K}}\approx\frac{1.226\,\mathrm{nm}}{\sqrt{K/\mathrm{eV}}},$$

其中 $hc\approx1240\,\mathrm{eV\,nm}$、$m_ec^2=0.511\,\mathrm{MeV}$。各类客体的 de Broglie 波长量级如下：

| 客体 | 能量或速度 | $\lambda$ |
| :--- | :--- | :--- |
| 电子 | $1\,\mathrm{eV}$ | $1.23\,\mathrm{nm}$ |
| 电子 | $100\,\mathrm{keV}$ | $\approx4\,\mathrm{pm}$ |
| 热中子 | $0.025\,\mathrm{eV}$ | $0.18\,\mathrm{nm}$ |
| 灰尘（$1\,\mathrm{mg}$） | $5\,\mu\mathrm{m\,s^{-1}}$ | $1.3\times10^{-22}\,\mathrm{m}$ |

对宏观物体，$h$ 极小而使 $\lambda$ 远小于物体自身尺度，波动性无从显现；对电子、中子等微观粒子，$\lambda$ 与原子的尺度（约 $10^{-10}\,\mathrm{m}$）可比，波动性成为必须考虑的因素。这正是量子效应只在微观尺度显现的原因。

de Broglie 关系是一个假设，不是从经典物理导出的；它把光子的 $E=h\nu$、$p=h/\lambda$ 推广到有静止质量的粒子，其正确性由电子衍射实验检验。

!!! abstract "命题 1.1（驻波条件与角动量量子化）"
    设质量为 $m_e$ 的电子以速率 $v$ 在半径为 $r$ 的圆轨道上绕核运动。若物质波沿轨道形成**驻波**（standing wave），即轨道周长是 de Broglie 波长 $\lambda=h/(m_ev)$ 的整数倍，则电子的轨道角动量 $L=m_evr$ 只能取

    $$L=m_evr=n\hbar,\qquad n=1,2,3,\cdots$$

    这正是 Bohr 模型的角动量量子化条件。

??? note "证明"
    **要证**：由驻波条件 $2\pi r=n\lambda$ 与 $\lambda=h/(m_ev)$ 推出 $m_evr=n\hbar$。

    设电子在半径为 $r$ 的圆轨道上运动，物质波形成驻波时轨道周长是波长的整数倍：

    $$2\pi r=n\lambda,\qquad n=1,2,3,\cdots$$

    代入 $\lambda=h/(m_ev)$ 得 $2\pi r m_ev=nh$，即 $m_evr=n\hbar$。其他轨道上各圈物质波相位不相干，不能形成稳定驻波。

    **结论**：驻波条件给出 $L=m_evr=n\hbar$，与 Bohr 模型一致。 $\square$

这一驻波论证是 Bohr 模型的物理解释；Bohr 模型本身仍是旧量子论的过渡模型，其能级须由薛定谔方程给出。

!!! abstract "命题 1.2（相速度与群速度）"
    质量为 $m$ 的自由粒子，其物质波的色散关系为

    $$\omega=\sqrt{c^2k^2+\frac{m^2c^4}{\hbar^2}},$$

    **群速度**（group velocity）$v_g=d\omega/dk$ 等于粒子速度 $v$，而**相速度**（phase velocity）$v_p=\omega/k=E/p=c^2/v$ 大于光速，不对应粒子的机械运动。

??? note "证明"
    **要证**：由色散关系推出 $v_g=v$ 与 $v_p=c^2/v$。

    对 $\omega^2=c^2k^2+m^2c^4/\hbar^2$ 两边关于 $k$ 求导，得 $\omega\,d\omega/dk=c^2k$，故 $v_g=d\omega/dk=c^2k/\omega$。由 $\boldsymbol p=\hbar\boldsymbol k$、$E=\hbar\omega$ 以及 $p=\gamma mv$、$E=\gamma mc^2$，得

    $$v_g=\frac{c^2p}{E}=v,\qquad v_p=\frac{E}{p}=\frac{c^2}{v}.$$

    **结论**：物质波的群速度等于粒子速度，相速度 $c^2/v$ 不是粒子运动速度，故物质波不是机械波。 $\square$

## 2. 电子衍射与物质波的实验验证

de Broglie 假设在 1927 年得到电子衍射实验的直接验证。Davisson–Germer 实验发现，电子在镍单晶上散射时出现几处尖锐峰值；同年 G. P. Thomson 用多晶金属箔观察到环状电子衍射图样。两类实验都与 de Broglie 关系定量符合。

波长为 $\lambda$ 的物质波以掠射角 $\theta$ 入射到晶面间距为 $d$ 的晶体上，只有满足

$$2d\sin\theta=j\lambda,\qquad j=1,2,3,\cdots$$

的方向才出现衍射极大（Bragg 条件）。这与 X 射线的衍射条件相同，故晶体可以作为物质波的光栅。

改变加速电压即可改变电子动量，从而调节 de Broglie 波长以匹配晶面间距；这正是电子衍射实验能够定量检验 de Broglie 关系的原因。

电子显微镜正是利用短波长提高分辨率的例子：$100\,\mathrm{keV}$ 电子的 de Broglie 波长约为 $4\,\mathrm{pm}$，比可见光小五个数量级，因而能分辨原子尺度的结构。经典粒子图像无法解释这些尖锐峰值：按经典力学，电子经晶体散射后的分布应是连续的，不应出现与波长有关的衍射极大。

更直接的证据来自单电子干涉。用极弱的电子源（电子几乎逐个通过）和电子双棱镜积累数据，屏上起初只有散乱亮点，累积到数万个电子后才浮现清晰的干涉条纹。单个电子的落点随机，却服从同一干涉图样，说明图样是单个电子自身相干行为的统计累积，不是电子之间的相互作用。中子、原子和分子的衍射实验随后也相继成功，物质波从假设变为可观测对象。

## 3. 不确定关系

平面波在空间无限延展，动量完全确定而位置完全不确定；实际粒子的物质波是空间局域化的**波包**（wave packet），由一群波矢不同的平面波叠加而成，因此位置与动量不能同时具有任意小的宽度。这就是**不确定关系**（uncertainty relation）的根源。

!!! abstract "定理 3.1（不确定关系）"
    对任意量子态，位置与动量的标准差满足

    $$\Delta x\,\Delta p_x\ge\frac{\hbar}{2},\qquad \Delta y\,\Delta p_y\ge\frac{\hbar}{2},\qquad \Delta z\,\Delta p_z\ge\frac{\hbar}{2},$$

    其中 $\Delta x$ 是位置分布的标准差，$\Delta p_x$ 是动量分布的标准差，二者均称为**不确定度**（uncertainty）。

??? note "推导"
    **目标**：用量级估计说明 $\Delta x\,\Delta p_x$ 的大小，并验证高斯波包达到下界 $\hbar/2$。

    用单缝衍射作量级估计。宽为 $a$ 的缝把粒子位置限制在 $\Delta x\sim a$ 的范围内；出射后在屏上的角分布半宽为 $\Delta\theta\approx\lambda/a$，故横向动量不确定度为

    $$\Delta p_x=p\Delta\theta\approx\frac{h}{\lambda}\cdot\frac{\lambda}{a}=\frac{h}{\Delta x},$$

    即 $\Delta x\,\Delta p_x\gtrsim h$（量级估计）。取一维高斯波包（$\sigma>0$ 为宽度参数）

    $$\psi(x)=(\pi\sigma^2)^{-1/4}e^{-x^2/(2\sigma^2)},$$

    可算得 $\Delta x=\sigma/\sqrt2$、$\Delta p_x=\hbar/(\sqrt2\sigma)$，乘积恰为 $\hbar/2$，达到定理 3.1 的下界。

    **结论**：单缝估计给出量级 $\Delta x\,\Delta p_x\gtrsim h$，高斯波包给出 $\Delta x\,\Delta p_x=\hbar/2$；一般态的严格证明见[物理量的测量与算符](measurement.md)。 $\square$

不确定关系不是测量仪器不精确造成的，而是量子态本身的属性：一个态不可能同时具有确定的位置与动量。它也给出估算束缚态能量的快捷方法：把粒子限制在 $\Delta x$ 内必然带来约 $\hbar/\Delta x$ 的动量展宽，从而抬高动能。取 $\Delta x\sim a_0=0.529\,\mathrm{\AA}$（Bohr 半径）作量级估计，由 $\Delta p\sim\hbar/a_0$ 得 $E\sim\hbar^2/(2m_ea_0^2)\approx13.6\,\mathrm{eV}$，与氢原子基态能量同量级。若把电子限制在原子核尺度（约 $10^{-15}\,\mathrm{m}$）内，动量不确定度带来的动能将远高于核束缚能，故核内不可能存在稳定电子。

对平均寿命为 $\tau$ 的态，能量宽度与寿命满足量级关系

$$\Delta E\,\tau\sim\hbar,$$

相应谱线宽度为 $\Delta\nu\sim1/(2\pi\tau)$。这里只作量级估计，时间不是量子力学中的算符；寿命越短，谱线越宽。

## 4. 波函数的统计诠释与归一化

经典力学用相空间轨道 $(\boldsymbol r(t),\boldsymbol p(t))$ 描述状态。量子力学假定物质波由**波函数**（wave function）$\psi(\boldsymbol r,t)$ 描述，它不给出粒子的确定轨道，只给出测量结果的概率分布。Born 提出**统计诠释**（statistical interpretation）：

!!! abstract "定义 4.1（波函数、概率密度与归一化）"
    物质波是**概率波**（probability wave），其模平方

    $$\rho(\boldsymbol r,t)=|\psi(\boldsymbol r,t)|^2$$

    是**概率密度**（probability density）：$\rho\,d^3r$ 等于 $t$ 时刻在体积元 $d^3r=dx\,dy\,dz$ 内找到粒子的概率。粒子必定出现在空间中某处，故**归一化**（normalization）条件为

    $$\iiint_{\mathbb{R}^3}|\psi(\boldsymbol r,t)|^2\,d^3r=1.$$

    若积分值为有限的常数 $N$，则 $\psi/\sqrt N$ 已归一化。$\psi$ 与 $C\psi$（$C\ne0$ 为复常数）描述同一状态，故整体模长与整体相位不可观测；归一化固定模长后，整体相位仍任意，但各分量之间的相对相位决定叠加与干涉。波函数必须单值、有限并满足相应边界条件。

波函数一般是复值函数；物质波不是某种介质的振动，$|\psi|^2$ 是概率密度而不是能量密度。

对任意区域 $V$，粒子出现在其中的概率为 $\int_V\rho\,d^3r$；$\rho$ 在某点的数值不是概率，概率必须对有限体积积分。波函数本身不可直接观测，可观测的是它给出的概率分布。

归一化后，位置与动量的**期望值**（expectation value）为

$$\langle\boldsymbol r\rangle=\iiint\psi^*\boldsymbol r\psi\,d^3r,\qquad \langle\boldsymbol p\rangle=\iiint\psi^*\hat{\boldsymbol p}\psi\,d^3r,\qquad \hat{\boldsymbol p}=-i\hbar\nabla,$$

其中 $\langle A\rangle$ 是物理量 $A$ 多次测量的统计平均，单次测量结果具有随机性；算符（operator）与测量假设（measurement postulate）的完整形式见[物理量的测量与算符](measurement.md)。

## 5. 态叠加原理

量子力学的状态具有线性结构：若两个状态都是系统可能的状态，它们的线性组合也是可能的状态。这一假设称为**态叠加原理**（superposition principle），它把波函数的统计诠释与干涉联系起来。

!!! abstract "定义 5.1（态叠加原理）"
    若 $\psi_1$ 与 $\psi_2$ 是系统可能的状态，则

    $$\psi=c_1\psi_1+c_2\psi_2,\qquad c_1,c_2\text{ 为不全为零的复常数},$$

    也是系统可能的状态。归一化后 $|c_1|^2+|c_2|^2=1$，$|c_1|^2$ 与 $|c_2|^2$ 分别是测得系统处于 $\psi_1$ 与 $\psi_2$ 的概率。

多个状态的叠加同理成立，归一化条件为 $\sum_n|c_n|^2=1$，$|c_n|^2$ 是测得第 $n$ 个分量的概率。

叠加的直接后果是干涉项。由 $|\psi|^2=|c_1\psi_1+c_2\psi_2|^2$ 展开得

$$|\psi|^2=|c_1\psi_1|^2+|c_2\psi_2|^2+2\,\mathrm{Re}\left(c_1^*c_2\psi_1^*\psi_2\right).$$

末项可正可负，使概率分布偏离两项之和，这正是双缝干涉条纹的起源。与经典波不同，这里叠加的不是场强，而是**概率幅**（probability amplitude）；整体相位不可观测，但相对相位决定干涉项的符号与条纹位置。叠加态不是按 $|c_1|^2$、$|c_2|^2$ 混合的经典统计系综：干涉项来自两分量的相对相位，是相干性的标志。只有两分量失去相干性时（例如路径探测器获得路径信息），交叉项的平均才为零，概率分布退化为经典的概率相加。

因此叠加是概率幅的线性叠加，干涉项由相对相位决定；这正是后续薛定谔方程与测量理论的出发点。

## 例题

!!! example "例 6.1（de Broglie 波长的量级）"
    求动能为 $1\,\mathrm{eV}$ 的电子的 de Broglie 波长；再求质量 $1\,\mathrm{mg}$、速度 $5\,\mu\mathrm{m\,s^{-1}}$ 的灰尘的 de Broglie 波长。

??? note "解答"
    **解**：由定义 1.1，$1\,\mathrm{eV}\ll m_ec^2=0.511\,\mathrm{MeV}$，可用非相对论公式。

    $$\lambda=\frac{h}{\sqrt{2m_eK}}=\frac{hc}{\sqrt{2m_ec^2K}}=\frac{1240\,\mathrm{eV\,nm}}{\sqrt{2\times0.511\times10^6\times1}\,\mathrm{eV}}\approx1.23\,\mathrm{nm}.$$

    灰尘的动量 $p=mv=10^{-6}\times5\times10^{-6}=5\times10^{-12}\,\mathrm{kg\,m\,s^{-1}}$，故

    $$\lambda=\frac{h}{p}=\frac{6.63\times10^{-34}}{5\times10^{-12}}\approx1.3\times10^{-22}\,\mathrm{m},$$

    比原子核尺度还小许多个数量级，波动性完全不可观测。 $\square$

!!! example "例 6.2（波函数的归一化与概率）"
    设一维波函数为 $\psi(x)=A(a^2-x^2)$（$|x|\le a$），$|x|>a$ 时为零。求归一化常数 $A$ 及粒子出现在 $|x|\le a/2$ 的概率。

??? note "解答"
    **解**：由定义 4.1 的归一化条件

    $$1=|A|^2\int_{-a}^{a}(a^2-x^2)^2\,dx=\frac{16}{15}|A|^2a^5,$$

    故可取 $A=\sqrt{\frac{15}{16a^5}}$。粒子出现在 $|x|\le a/2$ 的概率为

    $$P=|A|^2\int_{-a/2}^{a/2}(a^2-x^2)^2\,dx=\frac{15}{16a^5}\cdot\frac{203}{240}a^5=\frac{203}{256}\approx0.79.$$

    结果无量纲且 $0<P<1$，与概率密度集中在 $x=0$ 附近的图像一致。 $\square$

## 习题

1. 把波函数 $\psi(x)=Ae^{-x^2/(2\sigma^2)}$ 归一化，并求 $\Delta x$ 与 $\Delta p_x$。
2. 设粒子通过双缝的态为 $\psi=c_1\psi_1+c_2\psi_2$，写出屏上的概率密度。若用探测器确定粒子从哪条缝通过，干涉项会怎样变化？请用概率幅叠加与统计诠释说明。

??? note "习题答案"
    **1.** $\int|\psi|^2dx=|A|^2\sigma\sqrt{\pi}=1$，故 $A=(\pi\sigma^2)^{-1/4}$。由定理 3.1 推导中的高斯波包结果，$\Delta x=\sigma/\sqrt2$，$\Delta p_x=\hbar/(\sqrt2\sigma)$，乘积为 $\hbar/2$。

    **2.** $|\psi|^2=|c_1\psi_1|^2+|c_2\psi_2|^2+2\mathrm{Re}(c_1^*c_2\psi_1^*\psi_2)$，末项为干涉项。若探测器给出粒子经由哪条缝的信息，两束路径不再相干，交叉项的相干平均为零，屏上只剩 $|c_1\psi_1|^2+|c_2\psi_2|^2$，干涉条纹消失。

## 相关页面

- 本区目录：[量子物理](index.md)
- 前置：[光的特性：几何光学、干涉、衍射与偏振](light.md)：相干条件与双缝干涉；[量子论的起源：黑体辐射、光电效应与原子模型](origins.md)：光子能量–动量关系与 Bohr 模型。
- 后续：[薛定谔方程与一维定态问题](schrodinger.md)：波函数与归一化如何进入定态方程；[物理量的测量与算符](measurement.md)：不确定关系的一般证明与期望值形式。
- 延伸：[二能级体系与量子信息](qubit.md)：叠加与测量在量子比特中的表达；[自旋与泡利矩阵](spin.md)：二能级叠加与测量的具体实现。
