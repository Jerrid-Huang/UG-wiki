# 薛定谔方程与一维定态问题

波函数（wave function）描述状态，薛定谔方程描述状态如何随时间演化。本页先建立薛定谔方程及其定态形式，再求解无限深势阱、有限深势阱、谐振子与方势垒四个一维模型；它们的能谱与波函数是原子、分子和固体量子效应的原型。

!!! tip "前置与后续"
    前置：[波粒二象性与不确定关系](wave-particle.md) 中的德布罗意关系与波函数统计诠释。
    后续：[物理量的测量与算符](measurement.md) 中的本征值问题与测量统计。

## 1. 薛定谔方程与定态

一维自由粒子的平面波为 $\psi(x,t)=A_0e^{i(kx-\omega t)}$，其中 $A_0$ 为振幅、$k$ 为波数、$\omega$ 为角频率；德布罗意关系 $E=\hbar\omega$、$p=\hbar k$ 把它与能量、动量联系起来，其中 $h=6.626\times10^{-34}\,\mathrm{J\,s}$、$\hbar=h/(2\pi)=1.055\times10^{-34}\,\mathrm{J\,s}$。把 $E$、$p$ 换成微分算符，便得到非相对论粒子的方程；它不能由更基本的原理导出，正确性由实验检验。

!!! abstract "定义 1.1（薛定谔方程）"
    质量为 $m$ 的粒子在势场 $V(\boldsymbol r)$ 中的波函数 $\psi(\boldsymbol r,t)$ 满足薛定谔方程（Schrödinger equation）

    $$i\hbar\frac{\partial}{\partial t}\psi(\boldsymbol r,t)=\left[-\frac{\hbar^2}{2m}\nabla^2+V(\boldsymbol r)\right]\psi(\boldsymbol r,t),$$

    方括号中的算符称为**哈密顿算符**（Hamiltonian）$\hat H$。方程对 $\psi$ 线性齐次，因此解满足叠加性。

??? note "推导"
    **目标**：把平面波 $\psi=A_0e^{i(kx-\omega t)}$ 代入 $V=0$ 的方程，验证它当且仅当 $\hbar\omega=\hbar^2k^2/(2m)$ 时成立，即复现 $E=p^2/(2m)$。

    **已知**：取自由粒子 $V=0$，$E=\hbar\omega$，$p=\hbar k$。

    对平面波求导得

    $$i\hbar\partial_t\psi=\hbar\omega\psi,\qquad -\hbar^2\partial_x^2\psi=\hbar^2k^2\psi.$$

    于是自由粒子方程 $i\hbar\partial_t\psi=-\frac{\hbar^2}{2m}\partial_x^2\psi$ 等价于 $\hbar\omega=\hbar^2k^2/(2m)$；对平面波的线性组合（任意波包）由线性性同样成立。

    **结论**：平面波满足方程当且仅当 $\hbar\omega=\hbar^2k^2/(2m)$，即复现 $E=p^2/(2m)$。 $\square$

当势场 $V(\boldsymbol r)$ 不显含时间时，可分离变量，得到以下定态方程。

!!! abstract "定理 1.1（定态薛定谔方程）"
    设势场 $V(\boldsymbol r)$ 不显含时间，则方程存在形如

    $$\psi(\boldsymbol r,t)=\phi(\boldsymbol r)e^{-iEt/\hbar}$$

    的解，其中 $\phi$ 满足定态薛定谔方程

    $$\left[-\frac{\hbar^2}{2m}\nabla^2+V(\boldsymbol r)\right]\phi(\boldsymbol r)=E\phi(\boldsymbol r).$$

    这种状态称为**定态**（stationary state）：概率密度（probability density）$|\psi|^2=|\phi|^2$ 不随时间变化，能量具有确定值 $E$；能量零点取势能 $V$ 的零点。

??? note "推导"
    **目标**：由 $i\hbar\partial_t\psi=\hat H\psi$ 且 $V$ 不显含时间，推出 $\psi(\boldsymbol r,t)=\phi(\boldsymbol r)e^{-iEt/\hbar}$ 与定态方程。

    设 $\psi(\boldsymbol r,t)=\phi(\boldsymbol r)\chi(t)$，代入方程并两边除以 $\phi\chi$（记 $\dot\chi=d\chi/dt$）：

    $$i\hbar\frac{\dot\chi}{\chi}=\frac{\hat H\phi}{\phi}.$$

    左端只依赖 $t$，右端只依赖 $\boldsymbol r$，故两端同等于常数 $E$。由 $i\hbar\dot\chi=E\chi$ 得 $\chi=e^{-iEt/\hbar}$；由 $\hat H\phi=E\phi$ 得定态方程。

    **结论**：$\psi=\phi(\boldsymbol r)e^{-iEt/\hbar}$，其中 $\phi$ 满足定态薛定谔方程。 $\square$

定态方程是线性算符 $\hat H$ 的本征值（eigenvalue）问题：只有满足边界条件的 $E$ 才存在解，它们构成**能谱**（energy spectrum），可以是离散的也可以是连续的；离散谱的本征函数（eigenfunction）可取为正交归一，任意初始波函数可按它们展开，展开系数 $c_n$ 的模方 $|c_n|^2$ 为测得 $E_n$ 的概率（见[物理量的测量与算符](measurement.md)）。

对分段常数势，求解按三步进行：先在各区间写通解（$E>V$ 时为振荡解，$E<V$ 时为指数衰减解），再在分界处令波函数及其一阶导数连续，最后归一化（normalization）；分段点若有有限跳变，则 $\phi'$ 连续，若势为 $\delta$ 型无穷跳变，则只有 $\phi$ 连续、$\phi'$ 有跃变。

此外，物理上可接受的波函数须单值、有限并满足上述衔接条件；归一化后 $|\psi|^2$ 表示概率密度而非概率。

## 2. 无限深方势阱

把粒子限制在 $|x|\le D/2$ 内、阱外势能无穷大，这是最简单的束缚模型，称为**无限深方势阱**（infinite square well）。取阱底为能量零点，粒子不能穿出阱壁。

!!! abstract "定理 2.1（无限深方势阱）"
    设 $V(x)=0$（$|x|\le D/2$）、$V(x)=\infty$（$|x|>D/2$），则定态能级与波函数为

    $$E_n=\frac{n^2\pi^2\hbar^2}{2mD^2},\qquad \phi_n(x)=\begin{cases}\sqrt{\frac2D}\sin\left(\frac{n\pi x}{D}+\frac{n\pi}{2}\right),&|x|\le\frac D2,\\0,&|x|>\frac D2,\end{cases}\qquad n=1,2,3,\cdots$$

    若把坐标原点取在阱的左端，则 $\phi_n(x)=\sqrt{\frac2D}\sin\frac{n\pi x}{D}$（$0\le x\le D$）。

??? note "推导"
    **目标**：在边界条件 $\phi(\pm D/2)=0$ 下解 $\phi''+k^2\phi=0$，得到 $k_n=n\pi/D$、$E_n$ 与归一化常数。

    阱内 $V=0$，令 $k=\sqrt{2mE}/\hbar$，通解为 $\phi=A\sin(kx+a)$。边界条件要求

    $$\sin\left(\frac{kD}{2}+a\right)=0,\qquad \sin\left(-\frac{kD}{2}+a\right)=0,$$

    联立得 $kD/2=n\pi/2$，即 $k_n=n\pi/D$（$n=1,2,\cdots$），取 $a=n\pi/2$ 使奇偶性轮流出现。于是 $E_n=\hbar^2k_n^2/(2m)=n^2\pi^2\hbar^2/(2mD^2)$。由 $\int_{-D/2}^{D/2}A^2\cos^2(k_nx)\,dx=A^2D/2=1$（奇偶情形积分相同）得 $A=\sqrt{2/D}$。

    **结论**：$E_n=\frac{n^2\pi^2\hbar^2}{2mD^2}$，$\phi_n=\sqrt{\frac2D}\sin\left(\frac{n\pi x}{D}+\frac{n\pi}{2}\right)$（$|x|\le D/2$）。 $\square$

能级与 $n^2$ 成正比，且不存在 $E=0$ 的态。用量级估计理解：粒子限于宽度 $D$，$\Delta x\sim D/2$、$\Delta p_x\sim\hbar/D$，故基态能量约为 $\hbar^2/(2mD^2)$；严格的不确定关系为 $\Delta x\Delta p_x\ge\hbar/2$。也可由驻波条件 $D=n\lambda/2$ 得到同一能谱（$\lambda=h/p$ 为德布罗意波长）。势场对称给出确定宇称：$\phi_n(-x)=(-1)^{n+1}\phi_n(x)$，$n$ 奇时为偶函数、$n$ 偶时为奇函数，且 $\phi_n$ 有 $n-1$ 个节点。

当 $n\gg1$ 时，$|\phi_n|^2$ 的快速振荡平均趋于均匀分布，与经典粒子在阱内匀速往返的概率分布一致，这是对应原理在势阱中的体现。

## 3. 有限深方势阱

真实势阱深度有限。取阱内 $V=-V_0$、阱外 $V=0$，得到**有限深方势阱**（finite square well）；只有 $-V_0<E<0$ 的**束缚态**（bound state）仍被局域在阱附近，阱外波函数指数衰减。

!!! abstract "定理 3.1（有限深方势阱的束缚态）"
    设 $V(x)=-V_0$（$|x|<D/2$）、$V(x)=0$（$|x|>D/2$），束缚态满足 $-V_0<E<0$。令

    $$\xi=\frac{kD}{2},\quad \eta=\frac{\kappa D}{2},\quad k=\frac{\sqrt{2m(E+V_0)}}{\hbar},\quad \kappa=\frac{\sqrt{-2mE}}{\hbar},$$

    则偶宇称解满足 $\xi\tan\xi=\eta$，奇宇称解满足 $-\xi\cot\xi=\eta$，两者都受约束

    $$\eta^2+\xi^2=\frac{mV_0D^2}{2\hbar^2}\equiv R_0^2 .$$

    偶宇称束缚态至少有一个；奇宇称束缚态存在的条件是 $R_0>\pi/2$，即

    $$V_0>\frac{\pi^2\hbar^2}{2mD^2}.$$

??? note "推导"
    **目标**：由 $x=\pm D/2$ 处 $\phi$ 与 $\phi'$ 连续导出偶、奇宇称的超越方程与约束，并判断束缚态存在条件。

    阱内写 $\phi=A\cos kx$（偶）或 $B\sin kx$（奇），在 $x>D/2$ 写 $Ce^{-\kappa x}$。在 $x=D/2$ 处要求 $\phi$ 与 $\phi'$ 连续：

    $$k\tan\frac{kD}{2}=\kappa\quad(\text{偶}),\qquad -k\cot\frac{kD}{2}=\kappa\quad(\text{奇}),$$

    两边乘 $D/2$ 即得 $\xi\tan\xi=\eta$ 与 $-\xi\cot\xi=\eta$。又 $k^2+\kappa^2=2mV_0/\hbar^2$ 给出 $\eta^2+\xi^2=R_0^2$。偶方程左端在 $\xi\in(0,\pi/2)$ 由 $0$ 增至 $\infty$，而 $\eta=\sqrt{R_0^2-\xi^2}$ 在 $\xi=0$ 为 $R_0>0$，在定义域端点处左端已不小于右端，故两曲线必有交点；奇方程要求 $\xi>\pi/2$，故需 $R_0>\pi/2$。

    **结论**：超越方程与约束如上；偶宇称束缚态始终存在，奇宇称束缚态要求 $R_0>\pi/2$。 $\square$

阱外波函数不为零，粒子有概率渗入经典禁区；束缚态数目有限，能量越接近阱顶，波函数越向外扩展、越接近平面波形态。当 $V_0\to\infty$（$D$ 固定）时 $\kappa\to\infty$，阱外波函数被压回阱内，且 $E_n+V_0\to n^2\pi^2\hbar^2/(2mD^2)$，即能级回到无限深势阱的结果。

随着 $V_0$ 增大，$R_0$ 增大，新束缚态依次在 $R_0$ 越过 $\pi/2$、$\pi$、$3\pi/2$ 等阈值时出现，束缚态总数随势阱加深而增多。

能级靠近阱顶（$E\to0^-$）时 $\kappa\to0$，波函数向阱外大幅扩展；靠近阱底（$E\to-V_0$）时 $k\to0$。

## 4. 一维谐振子

任何稳定平衡点附近的光滑势都可作泰勒展开 $V(x)\approx V(0)+\frac12V''(0)x^2$，因此**谐振子**（harmonic oscillator）是描述小振动的普适模型。

!!! abstract "定理 4.1（一维谐振子）"
    设 $V(x)=\frac12m\omega^2x^2$，定态能级与定态为

    $$E_n=\left(n+\frac12\right)\hbar\omega,\qquad \phi_n(x)=N_ne^{-\xi^2/2}H_n(\xi),\qquad \xi=\frac{x}{l_T},\quad l_T=\sqrt{\frac{\hbar}{m\omega}},$$

    其中 $H_n$ 为 Hermite 多项式，$N_n$ 为归一化常数，$n=0,1,2,\cdots$；能量零点取 $V(0)=0$。

??? note "推导"
    **目标**：把定态方程化为 Hermite 方程，由级数截断条件得到 $E_n$ 与定态。

    令 $\xi=x/l_T$、$\varepsilon=2E/(\hbar\omega)$，定态方程化为 $\phi''+(\varepsilon-\xi^2)\phi=0$。取 $\phi=u(\xi)e^{-\xi^2/2}$，得 Hermite 方程

    $$u''-2\xi u'+(\varepsilon-1)u=0 .$$

    设 $u=\sum_kC_k\xi^k$，代入比较系数得 $C_{k+2}=\frac{2k-\varepsilon+1}{(k+1)(k+2)}C_k$。为使 $\phi$ 在 $\xi\to\pm\infty$ 有界，级数须在有限项截断；取 $\varepsilon=2n+1$ 时 $C_{n+2}=0$ 且其后全为零，$u$ 退化为 $n$ 次多项式 $H_n$，故 $E_n=(n+\frac12)\hbar\omega$。

    **结论**：$E_n=(n+\frac12)\hbar\omega$，$\phi_n=N_ne^{-\xi^2/2}H_n(\xi)$。 $\square$

能级等间距、间隔恒为 $\hbar\omega$，与无限深势阱的 $n^2$ 规律不同；基态能量 $E_0=\frac12\hbar\omega>0$ 称为**零点能**（zero-point energy），源于不确定关系：振子若静止在 $x=0$ 且 $p=0$，将违反 $\Delta x\Delta p_x\ge\hbar/2$。基态是满足 $\Delta x\Delta p_x=\hbar/2$ 的高斯波包，即最小不确定态。任一能级上动能与势能的平均值相等，各为 $E_n/2$；$n\gg1$ 时 $|\phi_n|^2$ 趋于经典振子的概率分布，这是**对应原理**（correspondence principle）的实例。

谐振子的等间距能级是分子振动光谱与晶格声子的基本模型，也是电磁场量子化的原型。

## 5. 势垒贯穿与隧道效应

设一束粒子自左向右入射到宽 $D$、高 $V_0$ 的方势垒，且 $0<E<V_0$。经典力学断言粒子必被反射；量子力学给出概率性的透射与反射。

!!! abstract "定理 5.1（方势垒的透射系数）"
    设粒子能量 $0<E<V_0$，方势垒高 $V_0$、宽 $D$，取 $V(x)=V_0$（$|x|<D/2$）、$V(x)=0$（$|x|>D/2$）。定义 $k=\sqrt{2mE}/\hbar$、$\kappa=\sqrt{2m(V_0-E)}/\hbar$，则透射系数 $T$（transmission coefficient）与反射系数 $R$ 为

    $$T=\left[1+\frac{\sinh^2(\kappa D)}{4\frac{E}{V_0}\left(1-\frac{E}{V_0}\right)}\right]^{-1},\qquad R=1-T.$$

    当 $\kappa D\gg1$ 时

    $$T\approx\frac{16E(V_0-E)}{V_0^2}e^{-2\kappa D},$$

    在 $\kappa D\gg1$ 的厚势垒中，势垒内概率密度近似按 $e^{-2\kappa x}$ 衰减，故穿透深度为 $d=1/(2\kappa)$。

??? note "推导"
    **目标**：分段写出波函数并在 $x=\pm D/2$ 衔接，解得透射系数 $T$ 及 $\kappa D\gg1$ 时的指数近似。

    分三段写波函数：$x<-D/2$ 为 $e^{ikx}+re^{-ikx}$，$|x|<D/2$ 为 $Ae^{\kappa x}+Be^{-\kappa x}$，$x>D/2$ 为 $\tau e^{ikx}$，其中 $r$、$\tau$ 分别为反射振幅与透射振幅。在 $x=\pm D/2$ 处令 $\phi$ 与 $\phi'$ 连续，解四个方程得

    $$\tau=\frac{e^{-ikD}}{\cosh(\kappa D)+i\frac{\kappa^2-k^2}{2k\kappa}\sinh(\kappa D)},$$

    取模平方 $T=|\tau|^2$ 并用 $\kappa^2+k^2=2mV_0/\hbar^2$、$\kappa k=2m\sqrt{E(V_0-E)}/\hbar^2$ 化简得 $T=\left[1+\frac{(\kappa^2+k^2)^2}{4k^2\kappa^2}\sinh^2(\kappa D)\right]^{-1}$，再由 $\frac{(\kappa^2+k^2)^2}{4k^2\kappa^2}=\frac{V_0^2}{4E(V_0-E)}$ 化为定理中的表达式；概率守恒给出 $R=1-T$。当 $\kappa D\gg1$ 时 $\sinh(\kappa D)\approx e^{\kappa D}/2$，保留主导项得指数近似。

    **结论**：$T=\left[1+\frac{\sinh^2(\kappa D)}{4\frac{E}{V_0}\left(1-\frac{E}{V_0}\right)}\right]^{-1}$；$\kappa D\gg1$ 时 $T\approx\frac{16E(V_0-E)}{V_0^2}e^{-2\kappa D}$。 $\square$

即使 $E<V_0$，粒子仍有一定概率穿过势垒，称为**隧道效应**（tunneling）。势垒内波函数为消逝波，势垒越薄、高度差越小，透射越显著；透射率对宽度呈指数依赖，这是**扫描隧道显微镜**（scanning tunneling microscope，STM）能分辨单个原子的原因。隧道效应也是 $\alpha$ 衰变、隧道二极管等过程的物理基础。

当 $E>V_0$ 时，令 $k'=\sqrt{2m(E-V_0)}/\hbar$，同样衔接可得

$$T=\left[1+\frac{\sin^2(k'D)}{4\frac{E}{V_0}\left(\frac{E}{V_0}-1\right)}\right]^{-1},$$

它在 $1$ 与最小值之间随 $D$ 周期振荡；$k'D$ 为 $\pi$ 的整数倍时 $T=1$，势垒对该能量完全透明，称为**共振透射**（resonant transmission）：势垒内往返反射的物质波相位为 $2\pi$ 的整数倍，透射波干涉相长、反射波干涉相消。

以上透射公式适用于非相对论粒子与矩形势垒；对光滑或复合势垒，可将势垒分段并作同样衔接，而指数衰减的隧穿特征仍由 $\kappa$ 决定。

## 例题

!!! example "例 6.1（势阱尺寸与能级）"
    求宽 $D=1\,\mathrm{nm}$ 的一维无限深势阱中电子基态与第一激发态的能量，以及两态间跃迁发出的光子波长。

??? note "解答"
    **解**：由定理 2.1，$E_n=\frac{n^2\pi^2\hbar^2}{2mD^2}=\frac{n^2h^2}{8mD^2}=\frac{n^2(hc)^2}{8m_ec^2D^2}$。取 $hc=1240\,\mathrm{eV\,nm}$、$m_ec^2=5.11\times10^5\,\mathrm{eV}$、$D=1\,\mathrm{nm}$，得

    $$E_1=\frac{(1240)^2}{8\times5.11\times10^5\times1^2}\approx0.376\,\mathrm{eV},\qquad E_2=4E_1\approx1.50\,\mathrm{eV}.$$

    跃迁光子波长 $\lambda=\frac{hc}{E_2-E_1}=\frac{1240}{1.13}\,\mathrm{nm}\approx1.1\times10^3\,\mathrm{nm}$，落在近红外区。 $\square$

!!! example "例 6.2（谐振子的零点能与热激发）"
    某分子振动的角频率为 $\omega=2\pi\times10^{13}\,\mathrm{rad\,s^{-1}}$。求其零点能与相邻能级间隔，并与 $T=300\,\mathrm{K}$ 的热能 $k_BT$（$k_B=1.381\times10^{-23}\,\mathrm{J\,K^{-1}}$）比较。

??? note "解答"
    **解**：由定理 4.1，$\hbar\omega=1.055\times10^{-34}\times2\pi\times10^{13}\,\mathrm{J}\approx6.6\times10^{-21}\,\mathrm{J}\approx41\,\mathrm{meV}$。故零点能 $E_0=\frac12\hbar\omega\approx21\,\mathrm{meV}$，能级间隔为 $\hbar\omega\approx41\,\mathrm{meV}$。在 $300\,\mathrm{K}$ 时 $k_BT\approx26\,\mathrm{meV}$，与能级间隔同量级，故振动自由度在常温下并未充分激发。 $\square$

## 习题

1. 能量 $E=5\,\mathrm{eV}$ 的电子入射到高 $V_0=10\,\mathrm{eV}$、宽 $D=1\,\mathrm{nm}$ 的方势垒，用 $\kappa D\gg1$ 的指数近似求透射率；若势垒宽度减半，透射率增大多少倍？
2. 证明有限深方势阱的偶宇称束缚态至少存在一个，并说明奇宇称束缚态存在的条件。

??? note "习题答案"
    **1.** 取 $\hbar c=197\,\mathrm{eV\,nm}$，则 $\kappa=\frac{\sqrt{2m_ec^2(V_0-E)}}{\hbar c}=\frac{\sqrt{2\times5.11\times10^5\times5}}{197}\,\mathrm{nm^{-1}}\approx11.5\,\mathrm{nm^{-1}}$，$\kappa D\approx11.5$。由定理 5.1 的指数近似，$T\approx\frac{16\times5\times5}{10^2}e^{-23}\approx4\times10^{-10}$。宽度减半时 $\kappa D\approx5.75$，$T'\approx4e^{-11.5}\approx4\times10^{-5}$，故透射率增大约 $e^{11.5}\approx10^5$ 倍。

    **2.** 由定理 3.1 的图解法：在 $\xi\in(0,\min(R_0,\pi/2))$ 上，偶方程左端 $\xi\tan\xi$ 从 $0$ 单调增大，右端 $\eta=\sqrt{R_0^2-\xi^2}$ 从 $R_0$ 单调减小；在 $\xi=0$ 处左端小于右端，而在定义域端点处左端已不小于右端，故必有交点，偶宇称束缚态总是存在。奇方程 $-\xi\cot\xi=\eta$ 的非零解要求 $\xi>\pi/2$，而 $\eta$ 为实数要求 $\xi\le R_0$，故需 $R_0>\pi/2$，即 $V_0>\frac{\pi^2\hbar^2}{2mD^2}$。

## 相关页面

- 本区目录：[量子物理](index.md)
- 先修：[光的特性：几何光学、干涉、衍射与偏振](light.md)：波动叠加与相干条件。
- 后续：[氢原子与角动量](hydrogen.md)：中心力场分离变量与球谐函数。
- 延伸：[自旋与泡利矩阵](spin.md)、[量子技术：通信、计算与测量](quantum-tech.md)：二能级抽象与势垒贯穿的应用。
