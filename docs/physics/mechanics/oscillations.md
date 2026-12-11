# 小振动与简正模

几乎所有势能的极小点都长得像抛物线：展开到二阶，剩下的是一条线性弹簧。于是从单摆、分子骨架到晶格振动，同一个方程 $M\ddot{\mathbf x}+K\mathbf x=0$ 反复出现，差别只在矩阵的阶数与对称性。本页先把单自由度的简谐、阻尼、受迫与共振曲线讲透，再用相空间的线性化把「稳定」变成两个数的判据，然后把多自由度小振动压缩成质量矩阵与刚度矩阵的特征值问题，得到简正模与简正频率，用耦合振子与拍做检验，最后用 Mathieu 方程说明：当系统自身的参数周期性变化时，会出现一种比受迫共振更凶的失稳。

!!! tip "前置与后续"
    - 前置：[常微分方程](../../math/ode/ode-systems.md) 中的常系数线性方程与相平面，[数值线性代数](../../math/numerical-linear-algebra/eigenvalue.md) 中的特征值与正定性判据，[拉格朗日力学与哈密顿正则形式](analytical-mechanics.md) 中的广义坐标、动能与拉格朗日方程。
    - 后续：[刚体运动学与定点转动](rigid-body.md) 中的定点转动稳定性判据，[物理](../index.md) 中其余模块对同一套「二阶展开 + 线性化」手法的复用。

## 1. 单自由度：简谐、阻尼与共振曲线

势阱底部的振动之所以能一概而论，是因为在极小点处一阶导数消失，最低阶的非平凡项必然是二次项：只要振幅足够小，三次以上的项就无关紧要。这一节把「小」写成 $O(x^3)$，剩下的工作是解一个二阶常系数线性方程，再看它在阻力与外力加入之后变成什么形状。

!!! abstract "定义 1.1（小振动、简谐与振动能量）"
    设单自由度系统在 $q=q_*$ 处平衡，即 $V'(q_*)=0$。取 $x=q-q_*$，$m>0$ 为质量，$k=V''(q_*)$，则

    $$T=\tfrac12m\dot x^2,\qquad V=\tfrac12kx^2+O(x^3),\qquad m\ddot x+kx=0 .$$

    当 $k>0$ 时记 $\omega_0=\sqrt{k/m}$ 为**自然频率**，方程的解称**简谐振动**；$E=\tfrac12m\dot x^2+\tfrac12kx^2$ 称**振动能量**，沿解守恒。$k<0$ 时 $q_*$ 是势能的极大点，解含指数函数而不再振动。

!!! abstract "定理 1.1（简谐解与等时性）"
    $k>0$ 时方程 $m\ddot x+kx=0$ 的一切解都可写成 $x=A\cos(\omega_0t+\varphi)$，其中 $A\ge0$ 与 $\varphi$ 由初值 $x(0)=x_0$、$\dot x(0)=v_0$ 唯一确定：

    $$A=\sqrt{x_0^2+\Big(\frac{v_0}{\omega_0}\Big)^2},\qquad \tan\varphi=-\frac{v_0}{\omega_0x_0};$$

    振动周期 $T=2\pi/\omega_0$ 与振幅无关（**等时性**）。

??? note "证明"
    **要证**：解的形状、$A$ 与 $\varphi$ 由初值唯一确定、周期与振幅无关。

    **已知**：（i）$k,m>0$ 为常数，故 $\omega_0=\sqrt{k/m}\ne0$；（ii）$y_1=\cos\omega_0t$ 与 $y_2=\sin\omega_0t$ 代入方程成立，其 Wronskian 为 $\omega_0\ne0$，故线性无关；（iii）二阶线性齐次方程的解空间恰为二维。

    **第一步（写出解空间）**：由（ii）（iii），任一解可写成 $x=C_1\cos\omega_0t+C_2\sin\omega_0t$。

    **第二步（换成振幅与相位）**：取 $A=\sqrt{C_1^2+C_2^2}$，令 $\cos\varphi=C_1/A$、$\sin\varphi=-C_2/A$，则 $x=A\cos(\omega_0t+\varphi)$，这正是要的形式。

    **第三步（用初值定常数）**：$t=0$ 给出 $C_1=x_0$、$C_2=v_0/\omega_0$，代入第二步即得 $A$ 与 $\tan\varphi$ 的表达式，故二者由初值唯一确定。

    **第四步（等时性）**：$\cos$ 的周期为 $2\pi$，故 $x(t+T)=x(t)$ 当且仅当 $\omega_0T=2\pi$，即 $T=2\pi/\omega_0$；该式只含 $k$ 与 $m$，与 $A$ 无关。

    **结论**：周期由惯性（$m$）与恢复力（$k$）之比决定，振幅只进入相位的初值。$\square$

!!! abstract "定义 1.2（阻尼比与品质因数）"
    加入与速度成正比的阻力 $-2m\gamma\dot x$，得**阻尼振动方程** $m\ddot x+2m\gamma\dot x+kx=0$。记**阻尼比** $\zeta=\gamma/\omega_0$、**品质因数** $Q=1/(2\zeta)=\omega_0/(2\gamma)$；$\gamma<\omega_0$ 时记**阻尼频率** $\omega_d=\sqrt{\omega_0^2-\gamma^2}$。

!!! abstract "定理 1.2（三种阻尼形态）"
    特征方程 $\lambda^2+2\gamma\lambda+\omega_0^2=0$ 的根为 $\lambda_\pm=-\gamma\pm\sqrt{\gamma^2-\omega_0^2}$，于是：（1）欠阻尼 $\gamma<\omega_0$ 时 $x=\mathrm e^{-\gamma t}(C_1\cos\omega_dt+C_2\sin\omega_dt)$，每经过一个周期振幅缩为 $\mathrm e^{-2\pi\gamma/\omega_d}$ 倍；（2）临界阻尼 $\gamma=\omega_0$ 时 $x=(C_1+C_2t)\mathrm e^{-\omega_0t}$，至多穿越平衡位置一次；（3）过阻尼 $\gamma>\omega_0$ 时 $x=C_1\mathrm e^{\lambda_+t}+C_2\mathrm e^{\lambda_-t}$ 且 $\lambda_\pm<0$，同样至多穿越一次。三种情形都有 $x\to0$。

??? note "证明"
    **要证**：三个解式，「至多穿越一次」，以及 $x\to0$。

    **已知**：（i）用 $\mathrm e^{\lambda t}$ 代入得特征方程，其根即 $\lambda_\pm$；（ii）$\gamma<\omega_0$ 时 $\lambda_\pm=-\gamma\pm\mathrm i\omega_d$ 为共轭复根；（iii）$\gamma\ge\omega_0$ 时两根为实数，且 $\lambda_++\lambda_-=-2\gamma<0$、（iv）$\lambda_+\lambda_-=\omega_0^2>0$。

    **第一步（按判别式分类）**：判别式 $\gamma^2-\omega_0^2$ 的符号把情形分成共轭复根、重根、两个实根三类，分别对应（1）（2）（3）。

    **第二步（欠阻尼）**：由（ii），$\mathrm e^{-\gamma t}\cos\omega_dt$ 与 $\mathrm e^{-\gamma t}\sin\omega_dt$ 线性无关，组合即（1）；相邻两次同相过零点相隔 $2\pi/\omega_d$，其间振幅之比为 $\mathrm e^{-2\pi\gamma/\omega_d}$。

    **第三步（临界与过阻尼）**：重根时两个无关解为 $\mathrm e^{-\omega_0t}$ 与 $t\mathrm e^{-\omega_0t}$；两实根时由（iii）（iv）两根皆负。把这三类函数求导可见导数至多变号一次，故解至多穿越平衡位置一次。

    **第四步（收敛）**：三种情形里每一项都含 $\mathrm e^{-\omega t}$（$\omega>0$）因子或为 $t\mathrm e^{-\omega_0t}$，其绝对值被常数乘 $\mathrm e^{-\omega t/2}$ 控制，故 $x\to0$。

    **结论**：阻力的大小只决定「怎么回去」，不决定「回不回去」；$\gamma=\omega_0$ 是不振荡地回到平衡的最快分界。$\square$

!!! abstract "定理 1.3（受迫振动的稳态振幅与共振曲线）"
    受迫方程 $m\ddot x+2m\gamma\dot x+kx=F_0\cos\omega t$ 的稳态解为 $x=A(\omega)\cos(\omega t-\delta)$，其中

    $$A(\omega)=\frac{F_0/m}{\sqrt{(\omega_0^2-\omega^2)^2+4\gamma^2\omega^2}},\qquad \tan\delta=\frac{2\gamma\omega}{\omega_0^2-\omega^2}.$$

    振幅在 $\omega_r=\sqrt{\omega_0^2-2\gamma^2}$ 处取极大 $A_{\max}=(F_0/m)\big/\big(2\gamma\sqrt{\omega_0^2-\gamma^2}\big)$；$\gamma\ll\omega_0$ 时 $A_{\max}\approx QF_0/k$，即静位移 $F_0/k$ 的 $Q$ 倍。

??? note "证明"
    **要证**：$A(\omega)$ 与 $\delta$ 的表达式，极大点与极大值，以及 $Q$ 倍的渐近式。

    **已知**：（i）线性方程的通解等于齐次通解加一个特解，而定理 1.2 保证齐次解按 $\mathrm e^{-\gamma t}$ 衰减；（ii）$\operatorname{Re}(\mathrm e^{\mathrm i\omega t})=\cos\omega t$，故可先求复振幅再取实部；（iii）$k=m\omega_0^2$ 与 $Q=\omega_0/(2\gamma)$。

    **第一步（复化）**：令 $x=\operatorname{Re}\big(X\mathrm e^{\mathrm i\omega t}\big)$，代入方程并用（ii）约去公因子，得 $\big(-\omega^2+2\mathrm i\gamma\omega+\omega_0^2\big)X=F_0/m$。

    **第二步（取模与辐角）**：由第一步 $X=\dfrac{F_0/m}{(\omega_0^2-\omega^2)+2\mathrm i\gamma\omega}$，故 $|X|=A(\omega)$、辐角为 $-\delta$，于是稳态解为 $|X|\cos(\omega t-\delta)$ 且 $\tan\delta=\dfrac{2\gamma\omega}{\omega_0^2-\omega^2}$；由（i）齐次部分消失，剩下的正是稳态。

    **第三步（求极大）**：令 $u=\omega^2$，只需极小化分母的平方 $D(u)=(\omega_0^2-u)^2+4\gamma^2u$；$D'(u)=-2(\omega_0^2-u)+4\gamma^2=0$ 给出 $u=\omega_0^2-2\gamma^2$，又 $D''=2>0$，故为极小点。

    **第四步（极大值与 $Q$）**：把 $u$ 代回得 $D=4\gamma^2(\omega_0^2-\gamma^2)$，于是 $A_{\max}=(F_0/m)\big/\big(2\gamma\sqrt{\omega_0^2-\gamma^2}\big)$；用（iii）改写为 $A_{\max}=\frac{Q F_0}{k}\cdot\frac{\omega_0}{\sqrt{\omega_0^2-\gamma^2}}$，$\gamma\ll\omega_0$ 时即 $QF_0/k$。

    **结论**：峰高只由阻尼决定（$\propto 1/\gamma$），峰位则相对 $\omega_0$ 向低频偏移 $\omega_0-\omega_r\approx\gamma^2/\omega_0$。$\square$

## 2. 相空间与稳定性

一阶方程的初值问题在相平面上画出一族曲线（**相流**）；「稳定」不是说解不变化，而是说初值的小扰动不会把轨道推到远处。对二维系统，这个几何问题完全由线性化矩阵的两条不变量 $\tau,\Delta$ 回答，不需要解方程。

!!! abstract "定义 2.1（相平面、不动点与线性化）"
    把 $\ddot x=f(x,\dot x)$ 写成一阶组 $\dot{\mathbf z}=\mathbf F(\mathbf z)$，$\mathbf z=(x,\dot x)$，称 $(x,\dot x)$ 平面为**相平面**。满足 $\mathbf F(\mathbf z_*)=0$ 的点称**不动点**（平衡点），$J=\partial\mathbf F/\partial\mathbf z\big|_{\mathbf z_*}$ 称**线性化矩阵**。记 $\tau=\operatorname{tr}J$、$\Delta=\det J$，则 $\lambda_\pm=\tfrac12\big(\tau\pm\sqrt{\tau^2-4\Delta}\big)$。

!!! abstract "定理 2.1（二维不动点的分类与判据）"
    对 $\dot{\mathbf z}=J\mathbf z$：（1）$\Delta<0$ 为**鞍点**，不稳定；（2）$\Delta>0$、$\tau^2>4\Delta$ 为**结点**，两实根同号，$\tau<0$ 时稳定、$\tau>0$ 时不稳定；（3）$\Delta>0$、$\tau^2<4\Delta$ 为**焦点**，$\tau<0$ 时吸引螺旋、$\tau>0$ 时发散螺旋；（4）$\tau=0$、$\Delta>0$ 为**中心**，轨道是闭曲线。合起来：原点渐近稳定当且仅当 $\tau<0$ 且 $\Delta>0$。

??? note "证明"
    **要证**：四种情形，以及「渐近稳定 $\iff\tau<0$ 且 $\Delta>0$」。

    **已知**：（i）$\tau=\lambda_++\lambda_-$、$\Delta=\lambda_+\lambda_-$，且根的实复由判别式 $\tau^2-4\Delta$ 决定；（ii）实根时解含 $\mathrm e^{\lambda t}$，复根时解含 $\mathrm e^{(\tau/2)t}\cos(\operatorname{Im}\lambda\,t+\varphi)$；（iii）渐近稳定 $\iff$ 两个特征值实部皆负。

    **第一步（$\Delta<0$）**：两根之积为负，故一正一负；取正根对应的特征向量作初值，解按 $\mathrm e^{|\lambda|t}$ 沿该方向离开原点，故不稳定，是鞍点。

    **第二步（$\Delta>0$ 且 $\tau^2>4\Delta$）**：两根实且同号（积为正），符号由和 $\tau$ 决定：$\tau<0$ 时两根皆负，解收敛且不振荡（稳定结点）；$\tau>0$ 时两根皆正（不稳定结点）。

    **第三步（$\Delta>0$ 且 $\tau^2<4\Delta$）**：由（ii）实部为 $\tau/2$，故 $\tau<0$ 时螺旋收缩、$\tau>0$ 时螺旋发散；$\tau=0$ 时根为纯虚数，$\mathbf z\cdot J\mathbf z=0$，故 $|\mathbf z|^2$ 为运动常数，轨道是以原点为中心的闭曲线。

    **结论**：由（iii），两实部皆负 $\iff$ 和 $<0$ 且积 $>0$，即 $\tau<0$ 且 $\Delta>0$；前三种情形的稳定分支正是它的特例，$\Delta<0$ 与 $\tau=0,\Delta>0$ 则都不是。$\square$

非线性项会不会改写这幅图：当 $\tau\ne0$ 且 $\Delta\ne0$（称**双曲**）时，线性系统与真实系统在不动点附近局部拓扑共轭，故定理 2.1 的分类可以直接搬过来；$\tau=0$ 的中心不是双曲的，高阶项可能把它变成缓慢的螺旋。以单摆 $\ddot\theta+\omega_0^2\sin\theta=0$ 为例：在 $\theta=0$ 处 $J=\begin{pmatrix}0&1\\-\omega_0^2&0\end{pmatrix}$，$\tau=0$、$\Delta=\omega_0^2>0$，是中心；在 $\theta=\pi$ 处 $\sin\theta\approx-(\theta-\pi)$，$\tau=0$、$\Delta=-\omega_0^2<0$，是鞍点——倒立的摆一旦离开顶点就再也回不去。

!!! abstract "定理 2.2（能量函数与渐近稳定性）"
    对阻尼振子 $m\ddot x+2m\gamma\dot x+kx=0$（$k>0$、$\gamma>0$），能量 $E=\tfrac12m\dot x^2+\tfrac12kx^2$ 满足

    $$\frac{\mathrm dE}{\mathrm dt}=-2m\gamma\dot x^2\le0,$$

    且原点是渐近稳定的：$E(t)$ 单调不增，$\lim_{t\to\infty}(x,\dot x)=(0,0)$。

??? note "证明"
    **要证**：$\dot E$ 的表达式，以及 $(x,\dot x)\to(0,0)$。

    **已知**：（i）$E\ge0$ 连续可微，$E=0$ 只在原点，其水平集有界；（ii）LaSalle 不变性原理：$E\ge0$、$\dot E\le0$ 时，有界轨道的 $\omega$ 极限集含于 $\{\dot E=0\}$ 的最大不变子集内；（iii）解对初值连续依赖，故有界轨道的 $\omega$ 极限集非空。

    **第一步（求 $\dot E$）**：$\dot E=m\dot x\ddot x+kx\dot x=\dot x(m\ddot x+kx)$，由方程 $m\ddot x+kx=-2m\gamma\dot x$，故 $\dot E=-2m\gamma\dot x^2\le0$。

    **第二步（有界）**：$E$ 单调不增且非负，故 $E(t)\le E(0)$；由（i）的水平集有界，$|x|$ 与 $|\dot x|$ 一致有界。

    **第三步（不变集只有原点）**：$\{\dot E=0\}$ 即 $\dot x=0$；若一条轨道整条留在其中，则 $\ddot x=0$，由方程得 $kx=0$，即 $x=0$。

    **结论**：由（ii）（iii），$\omega$ 极限集非空且含于原点，故 $(x,\dot x)\to(0,0)$ 且 $E\to0$；机械系统的能量本身就是最好的 Lyapunov 函数。$\square$

## 3. 多自由度：质量矩阵与刚度矩阵

自由度多了以后逐个受力分析走不通，但小振动的两个能量都在平衡点附近退化为二次型：动能永远是速度的二次型，势能展开到二阶也是二次型。于是整个动力学被压缩成两个对称矩阵，剩下的全是线性代数。

!!! abstract "定义 3.1（质量矩阵与刚度矩阵）"
    设系统有 $n$ 个自由度，在稳定平衡 $\mathbf q_*$ 附近取 $\mathbf x=\mathbf q-\mathbf q_*$，则

    $$T=\tfrac12\dot{\mathbf x}^{\mathsf T}M\dot{\mathbf x},\qquad V=\tfrac12\mathbf x^{\mathsf T}K\mathbf x+O(\|\mathbf x\|^3),$$

    其中 $M=M^{\mathsf T}>0$ 称**质量矩阵**（正定：动能非负且只在静止时为零），$K=K^{\mathsf T}=\partial^2V/\partial\mathbf x^2\big|_{\mathbf q_*}$ 称**刚度矩阵**。由拉格朗日方程得小振动方程 $M\ddot{\mathbf x}+K\mathbf x=0$。

!!! abstract "定理 3.1（同时对角化与 $M$-正交振型）"
    设 $M=M^{\mathsf T}>0$、$K=K^{\mathsf T}$，则广义特征值问题 $(K-\lambda M)\mathbf a=0$ 有 $n$ 个实特征值 $\lambda_1\le\cdots\le\lambda_n$，且可取实向量 $\mathbf a_1,\dots,\mathbf a_n$ 使

    $$\mathbf a_i^{\mathsf T}M\mathbf a_j=\delta_{ij},\qquad \mathbf a_i^{\mathsf T}K\mathbf a_j=\lambda_i\delta_{ij}.$$

??? note "证明"
    **要证**：特征值全实，振型可取实且按 $M$ 正交、按 $K$ 对角。

    **已知**：（i）对称正定矩阵有唯一的对称正定平方根 $M^{1/2}$，且它可逆；（ii）实对称矩阵的特征值全实，其特征向量构成标准正交基；（iii）$M^{1/2}$ 的对称性给出 $(M^{1/2})^{\mathsf T}M^{1/2}=M$。

    **第一步（对称化）**：令 $A=M^{-1/2}KM^{-1/2}$，则 $A^{\mathsf T}=M^{-1/2}K^{\mathsf T}M^{-1/2}=A$，故 $A$ 实对称。

    **第二步（用谱定理）**：由（ii），$A$ 有实特征值 $\lambda_i$ 与标准正交特征向量 $\mathbf u_i$，即 $A\mathbf u_i=\lambda_i\mathbf u_i$、$\mathbf u_i^{\mathsf T}\mathbf u_j=\delta_{ij}$。

    **第三步（换回原变量）**：取 $\mathbf a_i=M^{-1/2}\mathbf u_i$，则 $K\mathbf a_i=M^{1/2}AM^{1/2}\mathbf a_i=M^{1/2}A\mathbf u_i=\lambda_iM^{1/2}\mathbf u_i=\lambda_iM\mathbf a_i$，且 $\mathbf a_i^{\mathsf T}M\mathbf a_j=\mathbf u_i^{\mathsf T}\mathbf u_j=\delta_{ij}$、$\mathbf a_i^{\mathsf T}K\mathbf a_j=\lambda_j\mathbf a_i^{\mathsf T}M\mathbf a_j=\lambda_i\delta_{ij}$。

    **结论**：$M^{-1/2}$ 是把 $M$ 变成单位阵的坐标变换，广义问题就此退回普通对称特征值问题。$\square$

!!! abstract "定理 3.2（稳定性判据：$K$ 的正定性）"
    设 $M>0$，则：（1）$K$ 正定（全部 $\lambda_i>0$）时平衡点稳定；（2）某个 $\lambda_j<0$ 时平衡点不稳定，沿 $\mathbf a_j$ 方向的扰动按 $\mathrm e^{\sqrt{|\lambda_j|}t}$ 增长；（3）$K$ 半正定且某个 $\lambda_j=0$ 时线性化判据失效，稳定性由 $V$ 的三阶以上项决定。

??? note "证明"
    **要证**：三个分支。

    **已知**：（i）定理 3.1 给出 $M$-正交基，任一 $\mathbf x=\sum_i\eta_i\mathbf a_i$；（ii）代入 $M\ddot{\mathbf x}+K\mathbf x=0$ 并左乘 $\mathbf a_j^{\mathsf T}$，由 $M$-正交性得彼此独立的 $\ddot\eta_j+\lambda_j\eta_j=0$；（iii）$\lambda>0$ 时该方程的解有界，$\lambda<0$ 时通解为 $\mathrm e^{\pm\sqrt{|\lambda|}t}$ 的组合。

    **第一步（解耦）**：由（ii），$n$ 个方程互不影响，每个 $\eta_j$ 就是一个一自由度振子（$\lambda_j>0$）或反振子（$\lambda_j<0$）。

    **第二步（$K$ 正定）**：$\lambda_j>0$ 时由（iii）每个 $\eta_j$ 有界；又 $E=\tfrac12\dot{\mathbf x}^{\mathsf T}M\dot{\mathbf x}+\tfrac12\mathbf x^{\mathsf T}K\mathbf x$ 守恒且正定，故 $\|\mathbf x\|$ 被初值控制，平衡点稳定。

    **第三步（负与零特征值）**：取 $\eta_j(0)=\epsilon$、其余为零，$\lambda_j<0$ 时 $\eta_j=\epsilon\cosh(\sqrt{|\lambda_j|}t)\to\infty$，不稳定；$\lambda_j=0$ 时线性化解为 $C_1+C_2t$，而无量纲例子 $V=\pm\tfrac14\beta x_1^4$ 在两种符号下线性化相同（都是 $\ddot x_1=0$），却一稳定一发散，故线性化不能定论。

    **结论**：稳定性只看 $K$ 的谱；半正定带零特征值时，判断权交给高阶项。$\square$

## 4. 简正模与简正频率

定理 3.1 的一句话翻译是：总能找到一组坐标，使 $n$ 个自由度完全独立。这组坐标就是简正坐标，其基向量即简正模；物理上表现为所有质点同频同相地摆动。

!!! abstract "定义 4.1（简正模与简正频率）"
    若 $\mathbf x(t)=\mathbf a\cos(\omega t+\varphi)$（$\mathbf a\ne0$）是 $M\ddot{\mathbf x}+K\mathbf x=0$ 的解，称它为**简正模**，$\mathbf a$ 为**振型**、$\omega$ 为**简正频率**。等价地 $K\mathbf a=\omega^2M\mathbf a$：$\omega^2$ 是 $M^{-1}K$ 的特征值，$\mathbf a$ 是对应特征向量，各质点的位移比例不随时间改变。

!!! abstract "定理 4.1（简正模的完备性与通解）"
    $n$ 自由度系统恰有 $n$ 个简正频率 $\omega_i=\sqrt{\lambda_i}$（重根按重数计，零特征值对应整体平移这类不振动的情形），且一切解可写成

    $$\mathbf x(t)=\sum_{i=1}^n\mathbf a_i\big(C_i\cos\omega_it+D_i\sin\omega_it\big),$$

    其中 $2n$ 个实常数由 $\mathbf x(0)$ 与 $\dot{\mathbf x}(0)$ 唯一确定。

??? note "证明"
    **要证**：$n$ 个模、通解的形状、常数唯一。

    **已知**：（i）定理 3.1：$\{\mathbf a_i\}$ 是 $M$-正交基，$\mathbf a_i^{\mathsf T}K\mathbf a_j=\lambda_i\delta_{ij}$；（ii）基向量线性无关，故每个向量有唯一展开；（iii）$\ddot\eta_i+\lambda_i\eta_i=0$ 的通解是两个无关解的组合。

    **第一步（验证是解）**：把 $\mathbf a_i\cos\omega_it$ 代入左端得 $-\omega_i^2M\mathbf a_i+K\mathbf a_i=0$，由 $\omega_i^2=\lambda_i$ 与（i）成立；$\sin$ 项同理，叠加仍满足线性方程。

    **第二步（通解完备）**：任一解按（ii）展开为 $\mathbf x=\sum_i\eta_i\mathbf a_i$，代入方程并左乘 $\mathbf a_j^{\mathsf T}$，由（i）得 $\ddot\eta_j+\lambda_j\eta_j=0$，再由（iii）得到题中形式。

    **结论**：$\eta_i(0)=\mathbf a_i^{\mathsf T}M\mathbf x(0)$、$\dot\eta_i(0)=\mathbf a_i^{\mathsf T}M\dot{\mathbf x}(0)$ 被初值唯一确定，而 $\eta_i(0)=C_i$、$\dot\eta_i(0)=\omega_iD_i$，故常数唯一；$n$ 自由度小振动等于简正坐标下 $n$ 个互不耦合的一自由度振子。$\square$

!!! abstract "定理 4.2（瑞利商与特征值的变分刻画）"
    对 $\mathbf u\ne0$ 定义**瑞利商** $R(\mathbf u)=\dfrac{\mathbf u^{\mathsf T}K\mathbf u}{\mathbf u^{\mathsf T}M\mathbf u}$，则 $\lambda_1=\min_{\mathbf u\ne0}R(\mathbf u)$，最小值只在 $\mathbf u\parallel\mathbf a_1$ 处取到；更一般地，对 $k=1,\dots,n$ 有

    $$\lambda_k=\min_{S:\,\dim S=k}\ \max_{\mathbf u\in S,\,\mathbf u\ne0}R(\mathbf u).$$

??? note "证明"
    **要证**：$\lambda_1$ 是 $R$ 的极小值，以及 $\lambda_k$ 的极小极大型刻画。

    **已知**：（i）$\{\mathbf a_i\}$ 为 $M$-正交基（定理 3.1），故 $\mathbf u=\sum_iy_i\mathbf a_i$ 时 $\mathbf u^{\mathsf T}M\mathbf u=\sum_iy_i^2$、$\mathbf u^{\mathsf T}K\mathbf u=\sum_i\lambda_iy_i^2$；（ii）加权平均不小于最小权重对应的值。

    **第一步（写成加权平均）**：由（i）$R(\mathbf u)=\sum_i\lambda_iy_i^2\big/\sum_iy_i^2$，是 $\lambda_i$ 以 $y_i^2$ 为权的加权平均，故 $\lambda_1\le R(\mathbf u)\le\lambda_n$，且 $\lambda_1$ 的等号要求 $y_2=\dots=y_n=0$，即 $\mathbf u\parallel\mathbf a_1$。

    **第二步（上界）**：取 $S=\operatorname{span}\{\mathbf a_1,\dots,\mathbf a_k\}$，其上 $R$ 是前 $k$ 个特征值的加权平均，最大值为 $\lambda_k$，故 $\min_S\max R\le\lambda_k$。

    **结论**：设 $S$ 任意 $k$ 维，则 $\dim\big(S\cap\operatorname{span}\{\mathbf a_k,\dots,\mathbf a_n\}\big)\ge k+(n-k+1)-n=1$，取其中非零的 $\mathbf u$ 有 $y_1=\dots=y_{k-1}=0$，故 $R(\mathbf u)\ge\lambda_k$，与第二步合并即得通式；这说明最低频是「势能/动能」之比的最小值，可用来估计频率。$\square$

## 5. 耦合振子与拍

两个相同的振子用弱弹簧连起来，直觉是「它们会互相带节奏」；严谨的说法是耦合把原来的一条频率劈成两条，而两条频率之差给出一个慢尺度现象：拍。设两块滑块质量同为 $m$，各由刚度 $k$ 的弹簧连到墙上，彼此之间再接一根刚度 $k'$ 的弹簧，$x_1,x_2$ 为相对各自平衡位置的位移，则 $m\ddot x_1=-kx_1+k'(x_2-x_1)$、$m\ddot x_2=-kx_2+k'(x_1-x_2)$：此处 $M=mI$，$K$ 的对角元为 $k+k'$、非对角元为 $-k'$，$k'$ 称**耦合刚度**。

!!! abstract "定理 5.1（两个简正模与拍）"
    上述耦合振子的振型为 $(1,1)$ 与 $(1,-1)$，简正频率为

    $$\omega_+=\sqrt{k/m},\qquad \omega_-=\sqrt{(k+2k')/m};$$

    同相模中两滑块同向位移、中间弹簧长度不变；反相模中二者反向，$x_1-x_2=2x$ 使中间弹簧被压缩两倍。若 $x_1(0)=A$、$x_2(0)=0$、$\dot x_1(0)=\dot x_2(0)=0$，则

    $$x_1=A\cos\frac{\omega_--\omega_+}{2}t\,\cos\frac{\omega_++\omega_-}{2}t,\qquad x_2=A\sin\frac{\omega_--\omega_+}{2}t\,\sin\frac{\omega_++\omega_-}{2}t,$$

    即两条振幅包络为 $\big|A\cos\omega_{\rm beat}t\big|$ 与 $\big|A\sin\omega_{\rm beat}t\big|$，其中 $\omega_{\rm beat}=(\omega_--\omega_+)/2$；$t=\pi/(\omega_--\omega_+)$ 时第一个振子的振幅为零而第二个满格。$k'\ll k$ 时 $\omega_{\rm beat}\ll\bar\omega=(\omega_++\omega_-)/2$，慢包络调制快载波，这就是**拍**。

??? note "证明"
    **要证**：两个振型与频率、给定初值下的解、以及包络的零点时刻。

    **已知**：（i）$M=mI$，故 $M$-正交就是普通正交；（ii）$\cos\alpha+\cos\beta=2\cos\frac{\alpha+\beta}{2}\cos\frac{\alpha-\beta}{2}$，$\cos\alpha-\cos\beta=-2\sin\frac{\alpha+\beta}{2}\sin\frac{\alpha-\beta}{2}$。

    **第一步（解耦）**：两式相加得 $m(\ddot x_1+\ddot x_2)=-k(x_1+x_2)$，相减得 $m(\ddot x_1-\ddot x_2)=-(k+2k')(x_1-x_2)$；令 $u=x_1+x_2$、$v=x_1-x_2$ 得 $\ddot u=-\omega_+^2u$、$\ddot v=-\omega_-^2v$。

    **第二步（认出振型）**：$u$ 只含同相分量、$v$ 只含反相分量，故 $u$ 的本征运动给出振型 $(1,1)$ 与频率 $\omega_+$，$v$ 的给出 $(1,-1)$ 与 $\omega_-$（$K$ 对 $(1,-1)$ 作用得 $(k+2k')(1,-1)$，对 $(1,1)$ 得 $k(1,1)$）。

    **结论**：初值给出 $u(0)=v(0)=A$、$\dot u(0)=\dot v(0)=0$，故 $u=A\cos\omega_+t$、$v=A\cos\omega_-t$；代入 $x_1=(u+v)/2$、$x_2=(u-v)/2$ 并用（ii）即得两式，其中 $x_1\equiv0$ 当且仅当 $\cos\frac{\omega_--\omega_+}{2}t=0$，首次即在 $t=\pi/(\omega_--\omega_+)$。取 $m=1$、$k=16$、$k'=4.5$ 得 $\omega_+=4$、$\omega_-=5$：$x_1=A\cos\frac t2\cos\frac{9t}{2}$、$x_2=A\sin\frac t2\sin\frac{9t}{2}$，$t=\pi$ 时 $x_1=\dot x_1=0$、$x_2=A$、$\dot x_2=0$，此时总能量 $\tfrac12kx_2^2+\tfrac12k'x_2^2=(8+2.25)A^2$ 与初值 $\tfrac12kA^2+\tfrac12k'A^2$ 相同，能量确实搬了一个来回。$\square$

## 6. 参数共振的初步：Mathieu 方程

受迫共振靠外力推，参数共振靠改变系统自己的参数：秋千上的人不是被谁推，而是周期性改变质心高度。这类方程的系数是周期的，解不再必然有界——会出现按指数增长的解，这是最危险的共振形态。取 $\ddot x+\omega_0^2(1+\varepsilon\cos\Omega t)x=0$（$0<\varepsilon\ll1$），$\varepsilon$ 称**调制深度**、$\Omega$ 称**调制频率**；令 $\tau=\Omega t/2$ 可化为标准形 $\dfrac{\mathrm d^2x}{\mathrm d\tau^2}+(a-2h\cos2\tau)x=0$，其中 $a=4\omega_0^2/\Omega^2$、$h=-a\varepsilon/2$，这就是 **Mathieu 方程**。

!!! abstract "定理 6.1（Floquet 判据）"
    设 $\ddot x+P(t)x=0$ 中 $P$ 以 $T$ 为周期，则存在常数**单值矩阵** $M$（$\det M=1$），它把 $t=0$ 的状态映到 $t=T$ 的状态，两个特征值 $\rho_\pm$ 满足 $\rho_+\rho_-=1$。于是：$|\operatorname{tr}M|<2$ 时 $\rho_\pm$ 为共轭复根且模为 1，一切解有界；$|\operatorname{tr}M|>2$ 时 $|\rho_{\max}|>1$，有解按 $\mathrm e^{\Gamma t}$ 增长，$\Gamma=\ln|\rho_{\max}|/T$；$\operatorname{tr}M=\pm2$ 为临界情形，或存在 $T$（或 $2T$）周期解，或解按线性增长。

??? note "证明"
    **要证**：$\det M=1$、$\rho_+\rho_-=1$，以及三种情形下解的有界性。

    **已知**：（i）方程写成一阶组 $\dot{\mathbf z}=A(t)\mathbf z$，$A(t)=\begin{pmatrix}0&1\\-P(t)&0\end{pmatrix}$ 周期为 $T$ 且 $\operatorname{tr}A=0$；（ii）基本解矩阵 $\Phi$ 满足 $\Phi'=A\Phi$、$\Phi(0)=I$，由 Liouville 公式 $(\det\Phi)'=\operatorname{tr}A\det\Phi$；（iii）任一解 $\mathbf z(t)=\Phi(t)\mathbf z(0)$。

    **第一步（单值矩阵可逆）**：取 $M=\Phi(T)$；由（ii）与 $\operatorname{tr}A=0$ 得 $\det\Phi$ 为常数，故 $\det M=\det\Phi(0)=1$，从而 $M$ 可逆。

    **第二步（Floquet 结构）**：$\Phi(t+T)=M\Phi(t)$ 是（ii）中两个初值问题的唯一解比较得出的，故 $\mathbf z(T)=M\mathbf z(0)$；取 $M$ 的特征向量 $\mathbf v$ 即得每周期乘 $\rho$ 的解 $\Phi(t)\mathbf v$。

    **结论**：特征多项式 $\rho^2-\operatorname{tr}M\,\rho+1=0$，判别式 $<0$ 时两根共轭且模为 1（有界），$>0$ 时两根实且互为倒数（一个 $|\rho|>1$，指数增长），$=0$ 时重根 $\rho=\pm1$（可能带 Jordan 块，给出线性增长）。$\square$

!!! abstract "定理 6.2（主参数共振带与增长率）"
    对定义于本节的 Mathieu 方程，记 $\delta=\Omega-2\omega_0$。当 $|\delta|<\dfrac{\varepsilon\omega_0}{2}$ 时存在按 $\mathrm e^{\Gamma t}$ 增长的解，且

    $$\Gamma=\frac12\sqrt{\frac{\varepsilon^2\omega_0^2}{4}-\delta^2}\le\frac{\varepsilon\omega_0}{4};$$

    若再加入阻力 $2\gamma\dot x$（$\gamma=O(\varepsilon\omega_0)$），增长率减去 $\gamma$，故起振阈值为 $\varepsilon\omega_0/4>\gamma$。

??? note "证明"
    **要证**：失稳带 $|\delta|<\frac12\varepsilon\omega_0$、增长率 $\Gamma$，以及加阻尼后的阈值。

    **已知**：（i）$0<\varepsilon\ll1$，可设 $x=x_0+\varepsilon x_1+\cdots$；（ii）引入慢时间 $t_1=\varepsilon t$，则 $\partial_t=\partial_{t_0}+\varepsilon\partial_{t_1}$；（iii）$\Omega=2\omega_0+\delta$，记 $\Delta=\delta/\varepsilon=O(1)$，则 $\cos\Omega t=\operatorname{Re}\mathrm e^{\mathrm i(2\omega_0t_0+\Delta t_1)}$。

    **第一步（零阶解与消共振）**：零阶方程给 $x_0=A(t_1)\mathrm e^{\mathrm i\omega_0t_0}+\text{c.c.}$；一阶方程中 $\mathrm e^{\mathrm i\omega_0t_0}$ 的系数若不为零就产生长期项，故消共振条件为 $2\mathrm i\omega_0A'+\tfrac12\omega_0^2\bar A\mathrm e^{\mathrm i\Delta t_1}=0$，即 $A'=\tfrac{\mathrm i\omega_0}{4}\bar A\mathrm e^{\mathrm i\Delta t_1}$。

    **第二步（化成常系数系统）**：令 $A=B\mathrm e^{\mathrm i\Delta t_1/2}$ 消去相位因子，得 $B'+\mathrm i\tfrac{\Delta}{2}B=\mathrm i\tfrac{\omega_0}{4}\bar B$；写 $B=b_r+\mathrm ib_i$ 分离实虚部，得 $b_r'=\big(\tfrac{\Delta}{2}+\tfrac{\omega_0}{4}\big)b_i$、$b_i'=\big(\tfrac{\omega_0}{4}-\tfrac{\Delta}{2}\big)b_r$，其谱满足 $\lambda^2=\tfrac{\omega_0^2}{16}-\tfrac{\Delta^2}{4}$。

    **结论**：$\lambda>0\iff|\Delta|<\omega_0/2\iff|\delta|<\tfrac12\varepsilon\omega_0$；此时 $|A|\propto\mathrm e^{\lambda t_1}=\mathrm e^{\varepsilon\lambda t}$，故 $\Gamma=\varepsilon\lambda=\tfrac12\sqrt{\tfrac14\varepsilon^2\omega_0^2-\delta^2}$，在 $\delta=0$ 处最大为 $\varepsilon\omega_0/4$；加阻力时第二步的矩阵减去 $\gamma I$，增长率变为 $\Gamma-\gamma$，阈值即 $\varepsilon\omega_0/4>\gamma$。取 $\omega_0=2\ \mathrm{rad/s}$、$\varepsilon=0.1$ 得带宽 $|\Omega-4|<0.1\ \mathrm{rad/s}$、$\Gamma_{\max}=0.05\ \mathrm{s^{-1}}$，$e$ 倍时间 $20\ \mathrm s$。$\square$

## 例题

!!! example "例 1.1（受迫振子的共振曲线）"
    质量 $m=0.5\ \mathrm{kg}$ 的滑块连在 $k=8\ \mathrm{N/m}$ 的弹簧上，阻力系数 $c=2m\gamma=1\ \mathrm{N\cdot s/m}$，受迫力 $F_0=2\ \mathrm N$、角频率 $\omega=3\ \mathrm{rad/s}$。求自然频率、$Q$、稳态振幅与相位滞后，以及 $A(\omega)$ 的极大点与极大值。

??? note "解答"
    $\omega_0=\sqrt{k/m}=4\ \mathrm{rad/s}$，$\gamma=c/(2m)=1\ \mathrm{s^{-1}}$，$Q=\omega_0/(2\gamma)=2$，静位移 $F_0/k=0.25\ \mathrm m$。由定理 1.3，$A(3)=\dfrac{4}{\sqrt{(16-9)^2+4\cdot9}}=\dfrac{4}{\sqrt{85}}\approx0.434\ \mathrm m$，是静位移的 $1.74$ 倍；相位滞后由 $\tan\delta=2\cdot1\cdot3/7=6/7$ 给出，$\delta\approx40.6^\circ$。极大点 $\omega_r=\sqrt{16-2}=\sqrt{14}\approx3.74\ \mathrm{rad/s}$，$A_{\max}=\dfrac{4}{2\sqrt{15}}\approx0.516\ \mathrm m$，只有静位移的 $2.07$ 倍，与 $Q=2$ 同量级——峰高确实只由阻尼控制；峰位比 $\omega_0$ 低 $\approx0.26\ \mathrm{rad/s}$，与 $\gamma^2/\omega_0=0.25$ 的估计一致。

!!! example "例 4.1（两个自由度的简正频率）"
    墙—$k_1=1$—$m_1=2$—$k_2=1$—$m_2=1$—$k_3=1$—墙（刚度用 $\mathrm{N/m}$、质量用 $\mathrm{kg}$）。求简正频率与振型，并核对 $M$-正交与迹。

??? note "解答"
    $M=\operatorname{diag}(2,1)$，$K=\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$（对角元为 $k_1+k_2$、$k_2+k_3$，非对角元为 $-k_2$）。由 $\det(K-\lambda M)=(2-2\lambda)(2-\lambda)-1=2\lambda^2-6\lambda+3=0$ 得 $\lambda=\dfrac{3\pm\sqrt3}{2}$，即 $\omega_1\approx0.796$、$\omega_2\approx1.538\ \mathrm{rad/s}$。振型由 $(2-2\lambda)a_1=a_2$ 读出：$\lambda_1$ 给 $(1,\sqrt3-1)\approx(1,0.732)$，$\lambda_2$ 给 $(1,-(1+\sqrt3))\approx(1,-2.732)$。核对 $M$-正交：$2\cdot1\cdot1+1\cdot(\sqrt3-1)\cdot\big(-(1+\sqrt3)\big)=2-(3-1)=0$，与定理 3.1 相符；再核对迹：$\lambda_1+\lambda_2=3=\operatorname{tr}(M^{-1}K)=1+2$。

## 习题

1. 阻尼振子 $m=1$、$k=4$、$c=4$（SI 单位）：判断阻尼形态，写出解并说明至多穿越平衡几次；若 $c$ 减半，求 $\omega_d$ 与每周期振幅比。
2. 三个等质量的质点套在光滑圆环上，相邻两者用刚度 $k$ 的弹簧相连（原长等于弧长）。求三个简正频率，并说明零频率模的物理意义。
3. 取 $\omega_0=2\ \mathrm{rad/s}$、$\varepsilon=0.1$，Mathieu 方程的主共振带宽度、最大增长率与 $e$ 倍时间各是多少？若阻尼为 $2\gamma=0.02\ \mathrm{s^{-1}}$，共振是否仍会发生？

??? note "习题答案"
    **1.** $\gamma=c/(2m)=2$、$\omega_0=2$，故 $\gamma=\omega_0$：临界阻尼，$x=(C_1+C_2t)\mathrm e^{-2t}$，由定理 1.2 至多穿越一次；$Q=\omega_0/(2\gamma)=1/2$。$c=2$ 时 $\gamma=1$、$\omega_d=\sqrt{4-1}=\sqrt3$，每周期振幅比 $\mathrm e^{-2\pi\gamma/\omega_d}=\mathrm e^{-2\pi/\sqrt3}\approx0.0266$。
    **2.** $M=mI$，$K=k(3I-J)$（$J$ 为全 1 矩阵）；$J$ 的特征值为 $3,0,0$（后两个二重），故 $K$ 的特征值为 $0,3k,3k$，即 $\omega=0,\sqrt{3k/m}$（二重）。零模是 $(1,1,1)$：三质点同向沿环滑动，各弹簧长度不变，故不产生恢复力，是整体平移而非振动。
    **3.** 由定理 6.2，带宽为 $|\delta|=|\Omega-2\omega_0|<\varepsilon\omega_0/2=0.1\ \mathrm{rad/s}$，即 $\Omega\in(3.9,4.1)$；$\Gamma_{\max}=\varepsilon\omega_0/4=0.05\ \mathrm{s^{-1}}$，$e$ 倍时间 $20\ \mathrm s$。阻尼为 $\gamma=0.01$，阈值 $\varepsilon\omega_0/4=0.05>\gamma$ 成立，共振仍发生，增长率降为 $0.04\ \mathrm{s^{-1}}$。

## 相关页面

- [拉格朗日力学与哈密顿正则形式](analytical-mechanics.md)：小振动方程正是拉格朗日方程在稳定平衡附近的线性化，本页的 $M,K$ 就是那里的 $T$ 与 $V$ 的二阶项。
- [刚体运动学与定点转动](rigid-body.md)：定点转动的小振动与欧拉方程的线性化，用的是同一套「展开到二阶、再做特征值分解」的手法。
- [特征值问题与正定性](../../math/numerical-linear-algebra/eigenvalue.md)：定理 3.1 的同时对角化与定理 4.2 的瑞利商在这里有数值算法。
- [中心力场与开普勒问题](central-force.md)：圆轨道附近的径向小振动正是把等效势在极小点展开到二阶，用本页的线性化手法即可得到其频率。
- [常微分方程](../../math/ode/ode-systems.md)：相平面、线性化稳定性与 Floquet 理论的数学背景。
- [物理模块首页](../index.md)：本模块的总入口。
