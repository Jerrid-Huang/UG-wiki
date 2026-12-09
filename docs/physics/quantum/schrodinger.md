# 薛定谔方程与一维定态问题

波函数描述状态，薛定谔方程描述状态如何随时间演化。本页给出这条基本方程的建立思路，并用它求解四个最典型的一维定态问题：无限深势阱、有限深势阱、谐振子与方势垒。它们的能谱与波函数是理解原子、分子与固体量子效应的原型。

!!! tip "前置与后续"
    前置：[波粒二象性与不确定关系](wave-particle.md) 中的德布罗意关系与波函数统计诠释。后续：[物理量的测量与算符](measurement.md)、[氢原子与角动量](hydrogen.md)、[量子技术：通信、计算与测量](quantum-tech.md)。

## 1. 薛定谔方程的建立

### 1.1 方程的引入

薛定谔方程不能由其他原理导出，它是量子力学的基本假设；其形式可以借助平面波“猜”出来。一维自由粒子的平面波为 $\psi(x,t)=A_0e^{i(kx-\omega t)}$，由德布罗意关系 $E=\hbar\omega$、$p=\hbar k$，对波函数作微分可把频率与波矢“提取”出来：

$$i\hbar\frac{\partial}{\partial t}\psi=E\psi,\qquad -i\hbar\frac{\partial}{\partial x}\psi=p\psi .$$

再把经典能量关系 $E=\frac{p^2}{2m}+V(\boldsymbol{r})$ 中的 $E$、$\boldsymbol{p}$ 换成相应算符，就得到方程。

!!! abstract "定义 1.1（薛定谔方程）"
    质量为 $m$ 的粒子在外场 $V(\boldsymbol{r})$ 中的波函数满足

    $$i\hbar\frac{\partial}{\partial t}\psi(\boldsymbol{r},t)=\left[-\frac{\hbar^2}{2m}\nabla^2+V(\boldsymbol{r})\right]\psi(\boldsymbol{r},t),$$

    方括号中的算符称为**哈密顿算符**（Hamiltonian）$\hat H$，上式即 $i\hbar\partial_t\psi=\hat H\psi$。方程对 $\psi$ 是线性齐次的，因此解满足叠加性，这正对应实验上观察到的物质波干涉与衍射。

下面验证这一方程与德布罗意关系相容：把平面波代入自由粒子的方程，应当恰好复现非相对论能量关系。

??? note "推导"
    **目标**：把平面波 $\psi=A_0e^{i(kx-\omega t)}$ 代入 $V=0$ 的方程，验证它当且仅当 $\hbar\omega=\hbar^2k^2/(2m)$ 时成立，即复现 $E=p^2/(2m)$。

    取自由粒子 $V=0$。要求方程对平面波 $\psi=A_0e^{i(kx-\omega t)}$ 给出 $E=\frac{p^2}{2m}$，即 $\hbar\omega=\frac{\hbar^2k^2}{2m}$。注意到

    $$i\hbar\partial_t\psi=\hbar\omega\psi,\qquad -\hbar^2\partial_x^2\psi=\hbar^2k^2\psi,$$

    于是 $i\hbar\partial_t\psi=\frac{1}{2m}(-\hbar^2\partial_x^2)\psi$ 恰好复现 $\hbar\omega=\frac{\hbar^2k^2}{2m}$。对平面波的线性组合（任意波包）由线性性同样成立；再加入势能项 $V\psi$ 即得一般方程。$\square$

与光波不同，薛定谔方程的波函数一般必须在复数域内才有解：实函数 $A\cos(kx-\omega t)$ 代入后左右两端分别含 $\sin$ 与 $\cos$，无法满足方程。复数是量子力学的内在需要，而不只是书写方便。

### 1.2 定态薛定谔方程

当 $V(\boldsymbol{r})$ 不显含时间时，可分离变量 $\psi(\boldsymbol{r},t)=\phi(\boldsymbol{r})\chi(t)$，得到 $i\hbar\dot\chi=E\chi$ 与空间方程两部分。

!!! abstract "定理 1.1（定态薛定谔方程）"
    若势场与时间无关，则存在形如

    $$\psi(\boldsymbol{r},t)=\phi(\boldsymbol{r})e^{-i\omega t},\qquad \omega=\frac{E}{\hbar}$$

    的解，其中 $\phi$ 满足**定态薛定谔方程**

    $$\left[-\frac{\hbar^2}{2m}\nabla^2+V(\boldsymbol{r})\right]\phi(\boldsymbol{r})=E\phi(\boldsymbol{r}).$$

    这样的状态称为**定态**（stationary state），其概率密度 $|\psi|^2=|\phi|^2$ 不随时间变化，能量取确定值 $E$。

定态方程是微分方程的本征值问题：只有特定的 $E_n$ 存在满足边界条件的解 $\phi_n$，它们构成系统的**能谱**（energy spectrum），可以是离散的也可以是连续的。对厄密的 $\hat H$，本征函数正交归一，$\int\phi_m^*\phi_nd^3r=\delta_{mn}$，并构成完备基：任意初始态可展开为 $\psi(\boldsymbol{r},0)=\sum_nc_n\phi_n(\boldsymbol{r})$，$|c_n|^2$ 是测得能量 $E_n$ 的概率，且不随时间改变。

对分段常数势，求解定态问题有固定三步：先在各区间写出通解（$E>V$ 时为正弦、余弦或其复指数组合的振荡解，$E<V$ 时为指数衰减解），再用波函数及其一阶导数在分界处连续衔接，最后归一化。若势在分界处有有限跳变，$\phi'$ 连续；若是 $\delta$ 函数型的无穷跳变，则只有 $\phi$ 连续而 $\phi'$ 有跃变。

## 2. 无限深方势阱

### 2.1 能级与波函数

!!! abstract "定理 2.1（无限深方势阱）"
    设粒子被限制在 $|x|\le D/2$ 内，$V=0$；阱外 $V=\infty$，波函数为零。则能级与定态波函数为

    $$E_n=\frac{n^2\pi^2\hbar^2}{2mD^2},\qquad \phi_n(x)=\begin{cases}\sqrt{\frac{2}{D}}\sin\left(\frac{n\pi x}{D}+\frac{n\pi}{2}\right),&|x|\le\frac D2,\\[2pt]0,&|x|>\frac D2,\end{cases}\qquad n=1,2,3,\cdots$$

    等价地，把坐标原点取在阱的左端，则 $\phi_n(x)=\sqrt{\frac2D}\sin\frac{n\pi x}{D}$，$0\le x\le D$。

??? note "推导"
    **目标**：解 $\phi''+k^2\phi=0$ 并代入边界条件 $\phi(\pm D/2)=0$，得到 $k_n=n\pi/D$、能级 $E_n$ 与归一化常数 $A$。

    阱内 $V=0$，方程 $\phi''+k^2\phi=0$ 的通解为 $\phi=A\sin(kx+a)$，$k=\sqrt{2mE}/\hbar$。边界条件 $\phi(\pm D/2)=0$ 给出

    $$\sin\left(\frac{kD}{2}+a\right)=0,\qquad \sin\left(-\frac{kD}{2}+a\right)=0,$$

    两式联立得 $a=0$ 或 $\pi/2$，且 $kD/2=n\pi/2$，即 $k_n=n\pi/D$（$n=1,2,\cdots$）。由 $k_n$ 得 $E_n=n^2\pi^2\hbar^2/(2mD^2)$。

    再归一化：$\int_{-D/2}^{D/2}A^2\cos^2(k_nx)dx=A^2D/2=1$（奇偶两种形式积分相同），故 $A=\sqrt{2/D}$。

    **结论**：$E_n=\frac{n^2\pi^2\hbar^2}{2mD^2}$，$\phi_n(x)=\sqrt{\frac{2}{D}}\sin\left(\frac{n\pi x}{D}+\frac{n\pi}{2}\right)$（$|x|\le\frac D2$），$n=1,2,3,\cdots$；把原点移到阱的左端即 $\phi_n=\sqrt{\frac2D}\sin\frac{n\pi x}{D}$（$0\le x\le D$）。$\square$

### 2.2 能谱的性质

能级与 $n^2$ 成正比，且不存在 $E=0$ 的态。原因可以用不确定关系理解：粒子被限制在宽度 $D$ 内，$\Delta x\sim D/2$，于是 $\Delta p\sim\hbar/D$，基态能量约为 $\frac{\hbar^2}{2mD^2}$，量级上正是 $E_1$。也可从驻波理解：阱内物质波必须形成驻波，只能容纳整数个半波长，$D=n\lambda/2$，而 $\lambda=h/p$，故 $p_n=nh/(2D)$，$E_n=p_n^2/(2m)$ 与上式一致。

波函数具有确定的宇称：$n$ 为奇数时 $\phi_n$ 为偶函数，$n$ 为偶数时为奇函数，$\phi_n(-x)=(-1)^{n+1}\phi_n(x)$。这是因为 $V(x)$ 对称，若 $\phi$ 是解则 $\phi(-x)$ 也是解，故总可取为奇函数或偶函数。$\phi_n$ 有 $n-1$ 个节点；能量越高，波函数在阱内振荡越快。

## 3. 有限深方势阱

无限深阱是理想极限，真实系统的势阱总是有限深。把阱内势能取为 $-V_0$、阱外取为零，束缚态满足 $-V_0<E<0$，此时粒子仍被局域在阱附近。

!!! abstract "定理 3.1（有限深方势阱的束缚态）"
    设 $V(x)=-V_0$（$|x|<D/2$）、$V=0$（$|x|>D/2$），束缚态能量 $-V_0<E<0$。令

    $$\xi=\frac{kD}{2},\qquad \eta=\frac{\kappa D}{2},\qquad k=\frac{\sqrt{2m(E+V_0)}}{\hbar},\qquad \kappa=\frac{\sqrt{-2mE}}{\hbar},$$

    则偶宇称解满足 $\xi\tan\xi=\eta$，奇宇称解满足 $-\xi\cot\xi=\eta$，且两式都附加约束

    $$\eta^2+\xi^2=\frac{mV_0D^2}{2\hbar^2}\equiv R^2 .$$

    超越方程的图解法表明：偶宇称态至少有一个（无论 $V_0$ 多小）；奇宇称态存在的条件是 $R>\frac\pi2$，即

    $$V_0>\frac{\pi^2\hbar^2}{2mD^2} .$$

### 3.1 超越方程与束缚态数目

阱外 $|x|>D/2$ 的波函数为 $e^{-\kappa|x|}$ 型的指数衰减，衰减快慢由 $\kappa$ 决定。有限深阱与无限深阱的差别在于：阱外波函数不为零，粒子有概率“渗入”经典禁区；束缚态数目有限，能量越接近阱顶，波函数越向外扩展，越接近平面波形态。

### 3.2 与无限深势阱的比较

当 $V_0\to\infty$ 而 $D$ 固定时，$\kappa\to\infty$，阱外波函数被完全压回阱内，有限深阱的能谱趋于 $E_n=n^2\pi^2\hbar^2/(2mD^2)-V_0$，回到无限深阱的结果。这也说明无限深阱只是一个理想化的极限。

## 4. 一维谐振子

任何稳定平衡点附近的光滑势都能作泰勒展开 $V(x)\approx V(0)+\frac12V''(0)x^2$，因此谐振子是描述小振动的普适模型：分子振动、晶格振动乃至电磁场的量子化都以它为基础。

!!! abstract "定理 4.1（一维谐振子）"
    对 $V(x)=\frac12m\omega^2x^2$，定态薛定谔方程的能级与定态为

    $$E_n=\left(n+\frac12\right)\hbar\omega,\qquad \phi_n(x)=N_ne^{-\frac12\xi^2}H_n(\xi),\qquad \xi=\frac{x}{l_T},\qquad l_T=\sqrt{\frac{\hbar}{m\omega}},$$

    其中 $H_n$ 为 Hermite 多项式，$N_n$ 为归一化常数，$n=0,1,2,\cdots$。

### 4.1 等间距能级与零点能

能级是等间距的，间隔恒为 $\hbar\omega$，这与无限深阱的 $n^2$ 规律不同，源于势能 $x^2$ 的特殊形式。基态能量 $E_0=\frac12\hbar\omega>0$，称为**零点能**（zero-point energy）：即使温度趋于绝对零度，振子也不会静止，否则将同时具有确定的位置（$x=0$）与动量（$p=0$），违反不确定关系。基态恰为高斯波包，满足 $\Delta x\,\Delta p=\hbar/2$，是最小不确定态。

??? note "推导"
    **目标**：把定态方程化为 Hermite 方程，由级数截断条件 $\lambda=2n+1$ 得到能级 $E_n=\left(n+\frac12\right)\hbar\omega$ 与定态 $\phi_n=N_ne^{-\xi^2/2}H_n(\xi)$。

    令 $\xi=x/l_T$、$\lambda=2E/(\hbar\omega)$，方程化为 $\phi''+(\lambda-\xi^2)\phi=0$。取 $\phi=u(\xi)e^{-\xi^2/2}$，得 Hermite 方程

    $$u''-2\xi u'+(\lambda-1)u=0 .$$

    设 $u=\sum_kC_k\xi^k$，代入并比较系数得递推关系 $C_{k+2}=\frac{2k-\lambda+1}{(k+1)(k+2)}C_k$。为保证 $\phi\to0$（$\xi\to\pm\infty$），级数必须在某项截断；若 $\lambda=2n+1$，则 $C_{n+2}=0$ 以后的系数全为零，级数退化为 $n$ 次多项式，即 $H_n$。由 $\lambda=2n+1$ 得 $E_n=(n+\frac12)\hbar\omega$。$\square$

### 4.2 对应原理与场量子化

谐振子还有两条常用性质：任一能级上动能的平均值与势能的平均值相等，都等于 $E_n/2$；当 $n$ 很大时，$|\phi_n(x)|^2$ 的分布趋于经典振子的概率分布（在端点附近最大），这正是**对应原理**（correspondence principle）的一个实例。

## 5. 势垒贯穿与隧道效应

设一束粒子自左向右入射到宽为 $D$、高为 $V_0$ 的方势垒上，且 $0<E<V_0$。经典力学断言粒子必定被反射；量子力学给出的却是概率性的答案——一部分透射、一部分反射。

!!! abstract "定理 5.1（方势垒的透射系数）"
    设粒子能量 $0<E<V_0$，方势垒高 $V_0$、宽 $D$。定义 $k=\sqrt{2mE}/\hbar$、$\kappa=\sqrt{2m(V_0-E)}/\hbar$，则透射系数为

    $$T=|t|^2=\left[1+\frac{\sinh^2(\kappa D)}{4\frac{E}{V_0}\left(1-\frac{E}{V_0}\right)}\right]^{-1},$$

    且 $R=|r|^2=1-T$。当 $\kappa D\gg1$ 时

    $$T\approx\frac{16E(V_0-E)}{V_0^2}e^{-2\kappa D},$$

    穿透深度（透射率降为 $1/e$ 的距离）为 $d=\frac{1}{2\kappa}=\frac{\hbar}{2\sqrt{2m(V_0-E)}}$。

### 5.1 隧道效应与推导

即使 $E<V_0$，粒子仍有一定的概率穿过势垒，这种现象称为**隧道效应**（tunneling）。经典粒子到达势垒必然被反射，而量子粒子在势垒内以消逝波形式存在，只要势垒足够薄就能“漏”过去。

??? note "推导"
    **目标**：分段写出波函数并衔接边界条件，解出透射振幅 $t$，从而得到透射系数 $T=|t|^2$ 及其在 $\kappa D\gg1$ 时的指数近似。

    分三段写波函数：$x<-D/2$ 为 $e^{ikx}+re^{-ikx}$，$|x|<D/2$ 为 $Ae^{\kappa x}+Be^{-\kappa x}$，$x>D/2$ 为 $te^{ikx}$。在 $x=\pm D/2$ 处要求 $\phi$ 与 $\phi'$ 连续，得四个方程，解出

    $$t=-\frac{e^{-ikD}(\kappa^2+k^2)\sinh(\kappa D)}{2i\kappa k+(\kappa^2-k^2)\sinh(\kappa D)},$$

    取模平方并用 $\kappa^2+k^2=2mV_0/\hbar^2$、$\kappa k=m\sqrt{E(V_0-E)}/\hbar^2$ 化简，即得 $T$ 的表达式；由概率守恒 $|t|^2+|r|^2=1$ 得 $R=1-T$。当 $\kappa D\gg1$ 时 $\sinh(\kappa D)\approx e^{\kappa D}/2$，保留主导项得指数近似式。

    **结论**：$T=\left[1+\frac{\sinh^2(\kappa D)}{4\frac{E}{V_0}\left(1-\frac{E}{V_0}\right)}\right]^{-1}$，当 $\kappa D\gg1$ 时 $T\approx\frac{16E(V_0-E)}{V_0^2}e^{-2\kappa D}$。$\square$

### 5.2 共振透射

当 $E>V_0$ 时，透射系数并不恒为 1。令 $k'=\sqrt{2m(E-V_0)}/\hbar$，同样的衔接计算给出

$$T=\left[1+\frac{\sin^2(k'D)}{4\frac{E}{V_0}\left(\frac{E}{V_0}-1\right)}\right]^{-1},$$

它在 1 与最小值之间随 $D$ 周期振荡；当 $k'D=n\pi$ 时 $T=1$，势垒对该能量完全透明，称为**共振透射**。其物理图像是：势垒内来回反射的物质波积累的相位恰为 $2\pi$ 的整数倍，透射波干涉相长而反射波干涉相消。

### 5.3 隧道的应用

隧道效应还带来两个实用结论。第一，透射率对势垒宽度呈指数依赖：宽度增加 $0.1\,\mathrm{nm}$，电流可下降一个数量级，这正是扫描隧道显微镜（STM）能分辨单个原子的原因。第二，隧道效应是 $\alpha$ 衰变、隧道二极管、约瑟夫森结等许多现象的物理基础。

## 例题

!!! example "例 6.1（势阱尺寸与能级）"
    求宽 $D=1\,\mathrm{nm}$ 的一维无限深势阱中电子基态与第一激发态的能量，以及两态间跃迁发出的光子波长。

??? note "解答"
    用 $E_n=\frac{n^2\pi^2\hbar^2}{2mD^2}=\frac{n^2h^2}{8mD^2}=\frac{n^2(hc)^2}{8m_ec^2D^2}$，代入 $hc=1240\,\mathrm{eV\cdot nm}$、$m_ec^2=5.11\times10^5\,\mathrm{eV}$：

    $$E_1=\frac{(1240)^2}{8\times5.11\times10^5\times1}\approx0.376\,\mathrm{eV},\qquad E_2=4E_1\approx1.50\,\mathrm{eV}.$$

    跃迁光子波长 $\lambda=\frac{hc}{E_2-E_1}=\frac{1240}{1.13}\,\mathrm{nm}\approx1100\,\mathrm{nm}$，落在近红外区。$\square$

!!! example "例 6.2（能级与量子数）"
    某粒子被束缚在一维无限深势阱中，已知其基态能量为 $34\,\mathrm{eV}$，求第一激发态的能量。

??? note "解答"
    能量本征值正比于 $n^2$，故 $E_2=2^2E_1=4\times34\,\mathrm{eV}=136\,\mathrm{eV}$。$\square$

!!! example "例 6.3（方势垒的透射率）"
    能量 $E=1\,\mathrm{eV}$ 的电子入射到高 $V_0=2\,\mathrm{eV}$、宽 $D=0.5\,\mathrm{nm}$ 的方势垒。求透射率；若势垒宽度改为 $0.4\,\mathrm{nm}$，透射率变为多少？

??? note "解答"
    $\kappa=\frac{\sqrt{2m_ec^2(V_0-E)}}{\hbar c}=\frac{\sqrt{2\times5.11\times10^5\times1}\,\mathrm{eV}}{197\,\mathrm{eV\cdot nm}}\approx5.13\,\mathrm{nm^{-1}}$，故 $\kappa D\approx2.57$。

    $$T\approx\frac{16\times1\times1}{2^2}e^{-5.13}=4e^{-5.13}\approx2.4\% .$$

    宽度改为 $0.4\,\mathrm{nm}$ 时 $\kappa D=2.05$，$T\approx4e^{-4.11}\approx6.5\%$，约为原来 $2.7$ 倍。$\square$

!!! example "例 6.4（谐振子的零点能）"
    某分子振动的角频率为 $\omega=2\pi\times10^{13}\,\mathrm{s^{-1}}$。求其零点能与相邻能级间隔，并与 $300\,\mathrm{K}$ 下的热能 $k_BT$ 比较。

??? note "解答"
    $\hbar\omega=1.055\times10^{-34}\times2\pi\times10^{13}\approx6.6\times10^{-21}\,\mathrm{J}\approx41\,\mathrm{meV}$，故零点能 $E_0=\frac12\hbar\omega\approx21\,\mathrm{meV}$，能级间隔 $\hbar\omega\approx41\,\mathrm{meV}$。

    $300\,\mathrm{K}$ 时 $k_BT\approx26\,\mathrm{meV}$，与能级间隔同量级，故振动自由度在常温下并未充分激发。$\square$

## 习题

1. 求宽 $2\,\mathrm{nm}$ 的一维无限深势阱中电子的前三个能级，并写出对应的波函数。
2. 证明一维有限深方势阱至少存在一个束缚态，并说明奇宇称束缚态存在的条件。
3. 电子能量 $E=5\,\mathrm{eV}$，入射到高 $10\,\mathrm{eV}$、宽 $1\,\mathrm{nm}$ 的方势垒，用指数近似求透射率；宽度减半时透射率增大多少倍？
4. 证明一维谐振子任一能级上动能与势能的平均值相等，且各为 $E_n/2$。

??? note "习题答案"
    **1.** 由 $E_n=n^2E_1$、$E_1=\frac{(hc)^2}{8m_ec^2D^2}=\frac{(1240)^2}{8\times5.11\times10^5\times4}\,\mathrm{eV}\approx0.094\,\mathrm{eV}$，得 $E_1=0.094\,\mathrm{eV}$、$E_2=0.376\,\mathrm{eV}$、$E_3=0.846\,\mathrm{eV}$。波函数为 $\phi_n=\sqrt{\frac{2}{D}}\sin\frac{n\pi x}{D}$（$0\le x\le D$）。

    **2.** $\xi\tan\xi$ 在 $\xi\to0$ 时为零、在 $\xi\to\frac\pi2$ 时趋于无穷，而 $\eta=\sqrt{R^2-\xi^2}$ 在 $\xi=0$ 处等于 $R>0$ 且单调下降，故无论 $R$ 多小两曲线必有一个交点，即至少存在一个偶宇称束缚态。奇宇称方程 $-\xi\cot\xi=\eta$ 要能相交，圆 $\xi^2+\eta^2=R^2$ 必须伸到 $\xi>\frac\pi2$，故需 $R>\frac\pi2$，即 $V_0>\frac{\pi^2\hbar^2}{2mD^2}$。

    **3.** $\kappa=\frac{\sqrt{2m_ec^2(V_0-E)}}{\hbar c}=\frac{\sqrt{2\times5.11\times10^5\times5}}{197}\,\mathrm{nm^{-1}}\approx11.5\,\mathrm{nm^{-1}}$，$\kappa D=11.5$。$T\approx\frac{16\times5\times5}{100}e^{-23}\approx4e^{-23}\approx4\times10^{-10}$。宽度减半时 $\kappa D=5.75$，透射率增大的倍数为 $e^{11.5}\approx10^5$。

    **4.** 由位力定理或直接计算：对定态 $\langle x^2\rangle$ 与 $\langle p^2\rangle$ 满足 $m\omega^2\langle x^2\rangle=\frac{\langle p^2\rangle}{m}$，而 $E_n=\frac{\langle p^2\rangle}{2m}+\frac12m\omega^2\langle x^2\rangle$，故两项各占一半，均为 $\frac12E_n$。

## 相关页面

- 本区目录：[量子物理](../index.md)
- 前置：[波粒二象性与不确定关系](wave-particle.md)、[光的特性：几何光学、干涉、衍射与偏振](light.md)
- 后续：[物理量的测量与算符](measurement.md)、[氢原子与角动量](hydrogen.md)、[自旋与泡利矩阵](spin.md)
- 应用：[量子技术：通信、计算与测量](quantum-tech.md)

## 教材出处

教材：*量子物理*（2025 修订版讲义），第 3 章“波函数与薛定谔方程”，PDF p.90–102。
