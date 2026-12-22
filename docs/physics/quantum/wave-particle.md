# 波粒二象性与不确定关系

普朗克与爱因斯坦把量子概念引入光的理论后，德布罗意反过来假设实物粒子也有波。本页沿“物质波假设 → 电子衍射实验 → 不确定关系 → 波函数统计诠释 → 态叠加”的概念链，建立从经典粒子图像到概率幅的转折，为后续薛定谔方程与测量理论做准备。

!!! tip "前置与后续"
    前置：[量子论的起源：黑体辐射、光电效应与原子模型](origins.md) 中的光子能量、动量关系与 Bohr 模型。
    后续：[薛定谔方程与一维定态问题](schrodinger.md)、[物理量的测量与算符](measurement.md)、[二能级体系与量子信息](qubit.md)。

## 1. 德布罗意物质波

光在传播时显示波动性、在转移能量时显示粒子性，两者从不同时在同一实验中显现。1923 年德布罗意提出：静止质量不为零的实物粒子同样具有波动性，对光子成立的能量、动量关系也应适用于实物粒子。

!!! abstract "定义 1.1（德布罗意关系）"
    质量为 $m$、速度为 $v$ 的自由粒子对应一列**物质波**（matter wave，又称德布罗意波），其波长与频率由

    $$\lambda=\frac{h}{p},\qquad \nu=\frac{E}{h},\qquad \boldsymbol{p}=\hbar\boldsymbol{k},\qquad E=\hbar\omega$$

    给出，其中 $p=mv/\sqrt{1-v^2/c^2}$ 为相对论动量，$E$ 为总能量，$c$ 为真空光速，$\lambda$ 称为**德布罗意波长**（de Broglie wavelength），$h=6.62607015\times10^{-34}\,\mathrm{J\,s}$，$\hbar=h/(2\pi)=1.054571817\times10^{-34}\,\mathrm{J\,s}$。

在非相对论极限 $v\ll c$ 下，$p=\sqrt{2mK}$（$K$ 为动能，$m_e$ 为电子质量），于是

$$\lambda=\frac{h}{\sqrt{2mK}}=\frac{hc}{\sqrt{2m_ec^2K}}\approx\frac{1.226\,\mathrm{nm}}{\sqrt{K/\mathrm{eV}}} .$$

各类客体的德布罗意波长相去极远：

| 客体 | 能量或速度 | $\lambda$ |
| :--- | :--- | :--- |
| 电子 | $1\,\mathrm{eV}$ | $1.23\,\mathrm{nm}$ |
| 电子 | $100\,\mathrm{keV}$ | $\approx4\,\mathrm{pm}$ |
| 热中子 | $0.025\,\mathrm{eV}$ | $0.18\,\mathrm{nm}$ |
| 灰尘（$1\,\mathrm{mg}$） | $5\,\mu\mathrm{m\,s^{-1}}$ | $1.3\times10^{-22}\,\mathrm{m}$ |

对宏观物体，$h$ 极小而使 $\lambda$ 远小于物体自身尺度，波动性无从显现；对电子、中子等微观粒子，$\lambda$ 可与原子间距相比，波动性成为必须考虑的因素。这正是量子效应只在微观尺度显现的原因。

!!! abstract "命题 1.2（相速度与群速度）"
    质量为 $m$ 的自由粒子，其物质波的色散关系为

    $$\omega=\sqrt{c^2k^2+\frac{m^2c^4}{\hbar^2}}.$$

    群速度 $v_g=d\omega/dk$ 等于粒子速度 $v$，而相速度 $V=\omega/k=E/p=c^2/v$ 大于光速，不对应粒子的机械运动。

??? note "证明"
    **要证**：由色散关系推出 $v_g=v$ 与 $V=c^2/v$。

    对 $\omega^2=c^2k^2+m^2c^4/\hbar^2$ 两边求导得 $\omega\,d\omega/dk=c^2k$，故 $v_g=c^2k/\omega$。由 $\boldsymbol p=\hbar\boldsymbol k$、$E=\hbar\omega$ 以及 $p=\gamma mv$、$E=\gamma mc^2$，得 $v_g=c^2p/E=v$，而 $V=E/p=c^2/v$。

    **结论**：物质波的群速度等于粒子速度，相速度 $c^2/v$ 不是粒子运动速度，故物质波不是机械波。 $\square$

由此可见物质波不能简单理解为机械波，而是**概率波**（probability wave），其统计意义将在波函数一节说明。

!!! abstract "命题 1.1（驻波条件与角动量量子化）"
    设质量为 $m_e$ 的电子以速率 $v$ 在半径为 $r$ 的圆轨道上绕核运动。若物质波沿轨道形成**驻波**，即轨道周长是德布罗意波长 $\lambda=h/(m_ev)$ 的整数倍，则电子的轨道角动量 $L=m_evr$ 只能取

    $$L=m_evr=n\hbar,\qquad n=1,2,3,\cdots$$

    即角动量是 $\hbar$ 的整数倍，这正是玻尔模型中的角动量量子化条件。

??? note "证明"
    **要证**：由驻波条件 $2\pi r=n\lambda$ 与德布罗意关系 $\lambda=h/(m_ev)$ 推出 $m_evr=n\hbar$。

    设电子在半径为 $r$ 的圆轨道上以速度 $v$ 绕核运动。物质波沿轨道形成**驻波**时，轨道周长是波长的整数倍：

    $$2\pi r=n\lambda,\qquad n=1,2,3,\cdots$$

    代入 $\lambda=h/(m_ev)$ 得 $2\pi r m_ev=nh$，即 $m_evr=n\hbar$。非驻波轨道上物质波干涉相消，电子无法形成稳定状态。

    **结论**：驻波条件给出 $L=m_evr=n\hbar$，与玻尔模型一致。 $\square$

驻波条件表明，玻尔模型中的角动量量子化可以理解为物质波沿轨道相干的结果，而不再是一条独立的假设。

## 2. 物质波的实验验证：电子衍射

德布罗意的假设在 1927 年得到电子衍射实验的直接验证。

1927 年戴维逊与革末在研究镍靶的电子反射时，发现散射电子出现几处尖锐峰值；用显微镜检查发现镍靶已形成晶体，这些峰值正是电子在镍单晶上的衍射极大。同年汤姆逊用多晶铂箔观察到环状电子衍射图样。两类实验与德布罗意关系定量符合，德布罗意因此获 1929 年诺贝尔物理学奖，戴维逊与汤姆逊分享 1937 年诺贝尔物理学奖。波长为 $\lambda$ 的物质波以掠射角 $\theta$ 入射到晶面间距为 $d$ 的晶体上，只有满足

$$2d\sin\theta=k\lambda,\qquad k=1,2,3,\cdots$$

的方向才出现衍射极大（Bragg 条件）。它与 X 射线衍射的条件完全相同，故晶体可以作为物质波的“光栅”。

电子显微镜正是利用短波长提高分辨率的例子：$100\,\mathrm{keV}$ 电子的德布罗意波长约为 $4\,\mathrm{pm}$，比可见光小五个数量级，因而能分辨原子尺度的结构。

经典粒子图像无法解释这些尖锐峰值：按经典力学，电子经晶体散射后的分布应是连续的，不应出现与波长有关的衍射极大。

更直接的证据来自单电子双缝干涉。用极弱的电子源（约 $10^3$ 个/秒）与电子双棱镜积累数据，起初只有散乱的点，累积到数万个电子时才浮现清晰的干涉条纹。单个电子的落点随机，却服从同一干涉图样，说明干涉是单个电子与自身干涉的结果，波函数描述的是概率分布。中子、原子、分子乃至大分子的衍射实验随后也相继成功。

这些实验使物质波从假设变为可观测对象，为波动力学提供了实验出发点。

## 3. 不确定关系

平面波在空间无限延展，动量完全确定而位置完全不确定；实际粒子的波包在空间有宽度 $\Delta x$，它由一群波矢不同的平面波叠加而成，故动量也有宽度 $\Delta k$。两者的乘积被傅里叶变换锁定，这就是**不确定关系**（uncertainty relation）的根源。

!!! abstract "定理 3.1（海森堡不确定关系）"
    对任意归一化量子态，位置与动量的涨落满足

    $$\Delta x\,\Delta p_x\ge\frac\hbar2,\qquad \Delta y\,\Delta p_y\ge\frac\hbar2,\qquad \Delta z\,\Delta p_z\ge\frac\hbar2,$$

    其中 $\Delta x=\sqrt{\langle x^2\rangle-\langle x\rangle^2}$ 为位置分布的标准差（涨落），$\Delta p_x$ 同理，$\langle\cdot\rangle$ 表示对相应分布的统计平均。

??? note "推导"
    **目标**：用单缝衍射作量级估计得到 $\Delta x\,\Delta p_x\sim h$，再用高斯波包得到下界 $\Delta x\,\Delta p_x=\hbar/2$。

    用单缝衍射作量级估计。宽为 $a$ 的缝把粒子位置限制在 $\Delta x\sim a$ 的范围内；出射后在屏上的角分布半宽为 $\Delta\theta\approx\lambda/a$，故横向动量不确定度为

    $$\Delta p_x=p\Delta\theta\approx\frac{h}{\lambda}\cdot\frac{\lambda}{a}=\frac{h}{\Delta x},$$

    即 $\Delta x\,\Delta p_x\gtrsim h$。用高斯波包可算得更精确的结果：取 $\psi(x)=(\pi\sigma^2)^{-1/4}e^{-x^2/(2\sigma^2)}$，则 $\Delta x=\sigma/\sqrt2$、$\Delta p_x=\hbar/(\sqrt2\sigma)$，乘积恰为 $\hbar/2$，达到定理 3.1 的下界。

    **结论**：单缝估计给出量级 $\Delta x\,\Delta p_x\gtrsim h$，高斯波包给出 $\Delta x\,\Delta p_x=\hbar/2$；严格的一般证明见[物理量的测量与算符](measurement.md)。 $\square$

不确定关系不是测量仪器不精确造成的，而是量子态本身的属性：一个态不可能同时具有确定的位置与动量。更一般地，若厄密算符满足 $[\hat A,\hat B]=i\hat C$，则 $\Delta A\,\Delta B\ge\frac12|\langle\hat C\rangle|$，其中 $\langle\hat C\rangle$ 为 $\hat C$ 的期望值；严格证明见[物理量的测量与算符](measurement.md)。

它也给出估算基态能量的快捷方法：把粒子限制在 $\Delta x$ 内必然带来 $\sim\hbar/\Delta x$ 的动量，从而抬高能量。海森堡据此指出，电子若被限制在原子核尺度（约 $10^{-15}\,\mathrm{m}$）内，其动量不确定度带来的动能将远高于核束缚能，故核内不可能存在稳定电子。

例如取 $\Delta x\sim a_0=0.529\,\mathrm{\AA}$ 作量级估计，由 $\Delta p\sim\hbar/a_0$ 得电子基态能量 $E\sim\hbar^2/(2m_ea_0^2)\approx13.6\,\mathrm{eV}$，与氢原子基态能量同量级。

能量的不确定度还与状态寿命成反比：对寿命为 $\tau$ 的激发态，量级估计 $\Delta E\,\tau\sim\hbar$ 给出自然线宽 $\Delta\nu\sim1/(2\pi\tau)$。寿命越短，谱线越宽；理想定态 $\Delta E\to0$ 对应 $\tau\to\infty$。

## 4. 波函数的统计诠释与归一化

经典力学用相空间轨道 $(\boldsymbol{r}(t),\boldsymbol{p}(t))$ 描述状态；量子力学则假定物质波对应一个**波函数**（wave function）$\psi(\boldsymbol{r},t)$，它完全描述系统的状态。与经典轨道不同，波函数不给出粒子的确定位置与动量，只给出概率分布；$|\psi|^2$ 是概率密度而不是概率本身。1927 年玻恩给出统计诠释：

!!! abstract "定义 4.1（波函数、概率密度与归一化）"
    物质波是**概率波**（probability wave），其模平方

    $$\rho(\boldsymbol{r},t)=|\psi(\boldsymbol{r},t)|^2$$

    是**概率密度**（probability density），$\rho\,dx\,dy\,dz$ 等于 $t$ 时刻在体积元 $dx\,dy\,dz$ 内找到粒子的概率；波函数本身不可观测，可观测的是它给出的概率分布与各物理量的期望值。粒子必定出现在空间中某处，故归一化（normalization）条件为

    $$\iiint_{\mathbb{R}^3}|\psi(\boldsymbol{r},t)|^2\,dx\,dy\,dz=1 .$$

    若 $\iiint|\psi|^2d^3r=N$ 有限，则 $\psi/\sqrt N$ 已归一化。$\psi$ 与 $C\psi$（$C\ne0$ 为复常数）描述同一状态，故波函数有整体相位与模长的任意性；比较叠加与干涉时必须保留相对相位。波函数须单值、有限并满足相应边界条件。

对任意区域 $V$，粒子出现在其中的概率为 $\int_V\rho\,d^3r$，这正是概率密度的含义。

归一化后，位置与动量的期望值分别为

$$\langle\boldsymbol{r}\rangle=\iiint\psi^*\boldsymbol{r}\psi\,d^3r,\qquad \langle\boldsymbol{p}\rangle=\iiint\psi^*\hat{\boldsymbol p}\psi\,d^3r,\qquad \hat{\boldsymbol p}=-i\hbar\nabla,$$

其中 $\langle A\rangle$ 是多次测量物理量 $A$ 的统计平均，单次测量结果具有随机性。平方可积的波函数在加法与数乘下构成线性空间 $L^2(\mathbb{R}^3)$，定义内积 $(f,g)=\iiint f^*g\,d^3r$ 后成为可分的希尔伯特空间，不同状态正交即 $(f,g)=0$；平面波 $e^{i(kx-\omega t)}$ 平方不可积，实际计算时可截取长度 $L$ 的区间作**箱归一化**，乘以因子 $1/\sqrt L$。

同一状态可以用不同**表象**（representation）描述。坐标表象的波函数 $\psi(\boldsymbol{r})$ 与动量表象的波函数 $\phi(\boldsymbol{p})$ 互为傅里叶变换：

$$\phi(\boldsymbol{p})=\frac{1}{(2\pi\hbar)^{3/2}}\iiint\psi(\boldsymbol{r})e^{-i\boldsymbol{p}\cdot\boldsymbol{r}/\hbar}d^3r,\qquad \int|\phi|^2d^3p=\int|\psi|^2d^3r=1 .$$

$|\phi(\boldsymbol{p})|^2$ 给出动量分布；两种描述含同样多的信息，正如信号在时域与频域的两种表示。动量对应算符 $\hat{\boldsymbol p}=-i\hbar\nabla$；算符、本征值与测量假设详见[物理量的测量与算符](measurement.md)。

## 5. 态叠加原理

量子力学的状态具有线性结构：若两个状态都是系统可能的状态，它们的线性组合也是可能的状态。这一假设把波函数的统计诠释与干涉联系起来。

!!! abstract "定义 5.1（态叠加原理）"
    若 $\psi_1$ 与 $\psi_2$ 是系统可能的状态，则

    $$\psi=c_1\psi_1+c_2\psi_2,\qquad c_1,c_2\text{ 为不全为零的复常数},$$

    也是系统可能的状态。归一化后 $|c_1|^2+|c_2|^2=1$，$|c_1|^2$ 与 $|c_2|^2$ 分别是测得系统处于 $\psi_1$ 与 $\psi_2$ 的概率。

叠加的直接后果是干涉项。由 $|\psi|^2=|c_1\psi_1+c_2\psi_2|^2$ 展开得

$$|\psi|^2=|c_1\psi_1|^2+|c_2\psi_2|^2+2\,\mathrm{Re}\left(c_1^*c_2\psi_1^*\psi_2\right),$$

末项可正可负，使概率分布偏离两项之和——这正是双缝干涉条纹的起源。与经典波不同，这里的叠加不是场强的叠加，而是**概率幅**（probability amplitude）的叠加；单粒子也能与自身干涉，而经典波需要大量粒子集体运动才能显现。整体相位不可观测，但相对相位决定干涉项的符号与条纹位置。

注意叠加态不是按 $|c_1|^2$、$|c_2|^2$ 混合的经典统计系综：干涉项来自两分量的相对相位，是相干性的标志。

以能量分别为 $E_1$、$E_2$ 的两个能量本征态的叠加为例，交叉项会以角频率 $(E_2-E_1)/\hbar$ 随时间振荡，这既说明定态的叠加一般不再是定态，也给出了原子跃迁辐射频率的来源。

因此，叠加态的概率密度一般不等于两个分量概率密度之和；只有交叉项的相干平均为零时（例如路径探测器使两分量失去相干性后），它才退化为经典的概率相加。

## 例题

!!! example "例 6.1（德布罗意波长的量级）"
    求动能为 $1\,\mathrm{eV}$ 的电子的德布罗意波长；再求质量 $1\,\mathrm{mg}$、速度 $5\,\mu\mathrm{m\,s^{-1}}$ 的灰尘的德布罗意波长。

??? note "解答"
    **解**：$1\,\mathrm{eV}\ll m_ec^2=0.511\,\mathrm{MeV}$，可用非相对论公式（定义 1.1）：

    $$\lambda=\frac{h}{\sqrt{2m_eK}}=\frac{hc}{\sqrt{2m_ec^2K}}=\frac{1240\,\mathrm{eV\cdot nm}}{\sqrt{2\times0.511\times10^6\times1}\,\mathrm{eV}}\approx1.23\,\mathrm{nm}.$$

    灰尘的动量 $p=mv=10^{-6}\times5\times10^{-6}=5\times10^{-12}\,\mathrm{kg\,m\,s^{-1}}$，故

    $$\lambda=\frac{h}{p}=\frac{6.63\times10^{-34}}{5\times10^{-12}}\approx1.3\times10^{-22}\,\mathrm{m},$$

    比原子核还小许多个数量级，波动性完全不可观测。 $\square$

!!! example "例 6.2（波函数的归一化与概率）"
    设一维波函数为 $\psi(x)=A(a^2-x^2)$（$|x|\le a$），$|x|>a$ 时为零。求归一化常数 $A$ 及粒子出现在 $|x|\le a/2$ 的概率。

??? note "解答"
    **解**：由定义 4.1 的归一化条件

    $$1=|A|^2\int_{-a}^{a}(a^2-x^2)^2\,dx=\frac{16}{15}|A|^2a^5,$$

    故可取 $A=\sqrt{\frac{15}{16a^5}}$。粒子出现在 $|x|\le a/2$ 的概率为

    $$P=|A|^2\int_{-a/2}^{a/2}(a^2-x^2)^2\,dx=\frac{15}{16a^5}\cdot\frac{203}{240}a^5=\frac{203}{256}\approx0.79 .$$

    结果无量纲且 $0<P<1$，与概率密度集中在 $x=0$ 附近的图像一致。 $\square$

## 习题

1. 把波函数 $\psi(x)=Ae^{-x^2/(2\sigma^2)}$ 归一化，并求 $\Delta x$ 与 $\Delta p_x$。
2. 设粒子通过双缝的态为 $\psi=c_1\psi_1+c_2\psi_2$，写出屏上的概率密度。若用探测器确定粒子从哪条缝通过，干涉项会怎样变化？请用概率幅叠加与统计诠释说明。

??? note "习题答案"
    **1.** $\int|\psi|^2dx=|A|^2\sigma\sqrt{\pi}=1$，故 $A=(\pi\sigma^2)^{-1/4}$。由定理 3.1 下方的推导，$\Delta x=\sigma/\sqrt2$，$\Delta p_x=\hbar/(\sqrt2\sigma)$，乘积为 $\hbar/2$。

    **2.** $|\psi|^2=|c_1\psi_1|^2+|c_2\psi_2|^2+2\mathrm{Re}(c_1^*c_2\psi_1^*\psi_2)$，末项为干涉项。若探测器给出粒子经由哪条缝的信息，两束路径不再相干，交叉项的相干平均为零，屏上只剩 $|c_1\psi_1|^2+|c_2\psi_2|^2$，干涉条纹消失。

## 相关页面

- 本区目录：[量子物理](index.md)
- 前置：[量子论的起源：黑体辐射、光电效应与原子模型](origins.md) 的光子能量–动量关系，[光的特性：几何光学、干涉、衍射与偏振](light.md) 的相干条件与干涉。
- 后续与延伸：[薛定谔方程与一维定态问题](schrodinger.md)、[物理量的测量与算符](measurement.md)、[二能级体系与量子信息](qubit.md)、[自旋与泡利矩阵](spin.md)。
