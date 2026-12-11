# 中心力场与开普勒问题

两体问题看似比单体问题难一倍，一旦换成质心坐标与相对坐标，它就严格等价于一个质点在固定力心中的运动，只差把质量换成约化质量。此后角动量守恒把三维运动压进一张过力心的平面，能量守恒把平面问题压成一维的「有效势」问题，再把时间换成极角即得轨道方程。对平方反比力，方程的解是圆锥曲线，开普勒三定律随之落地；额外的 Runge–Lenz 矢量解释了轨道为何严格闭合。本页把这套语言一直用到库仑散射的 Rutherford 截面上。

!!! tip "前置与后续"
    - 前置：[常微分方程](../../math/ode/ode-first-order.md) 中的分离变量与二阶常系数方程；[拉格朗日力学](analytical-mechanics.md) 中的广义坐标、广义动量与守恒律。
    - 后续：[刚体运动学与定点转动](rigid-body.md) 把同一套守恒量分析搬到定点转动；[静电场](../electromagnetism/electrostatics.md) 的库仑力正是这里讨论的平方反比力；[氢原子](../quantum/hydrogen.md) 的径向方程是本页有效势的量子版本。

## 1. 两体问题化为单体：约化质量与相对坐标

牛顿方程对两个质点给出两个耦合的二阶矢量方程，要同时跟踪两条轨迹。但相互作用只依赖相对位置——引力只认两点间的距离，于是换成「整体往哪走」与「两者如何相对运动」两组坐标之后，前者与相互作用完全脱钩。

!!! abstract "定义 1.1（质心、相对坐标与约化质量）"
    取 $\mathbf R=\frac{m_1\mathbf r_1+m_2\mathbf r_2}{M}$（$M=m_1+m_2$）为**质心**，$\mathbf r=\mathbf r_1-\mathbf r_2$ 为**相对坐标**，$\mu=\frac{m_1m_2}{M}$ 为**约化质量**。若相互作用只依赖 $r=|\mathbf r|$，则总动能与总角动量分解为

    $$T=\frac12M\dot{\mathbf R}^2+\frac12\mu\dot{\mathbf r}^2,\qquad \mathbf L=M\mathbf R\times\dot{\mathbf R}+\mu\,\mathbf r\times\dot{\mathbf r}.$$

!!! abstract "定理 1.1（两体问题的精确分解）"
    设两质点只受彼此的相互作用，且力沿连线、大小只依赖 $r$：$\mathbf F_{12}=f(r)\hat{\mathbf r}$，$\mathbf F_{21}=-\mathbf F_{12}$。则质心作匀速直线运动，相对坐标满足

    $$\mu\ddot{\mathbf r}=f(r)\hat{\mathbf r},$$

    即与质量为 $\mu$ 的质点在固定力心 $f(r)\hat{\mathbf r}$ 中运动完全相同。

??? note "证明"
    **要证**：$\ddot{\mathbf R}=0$，且 $\mu\ddot{\mathbf r}=f(r)\hat{\mathbf r}$。

    **已知**：（i）$m_1\ddot{\mathbf r}_1=\mathbf F_{12}$ 与 $m_2\ddot{\mathbf r}_2=\mathbf F_{21}=-\mathbf F_{12}$；（ii）$\mathbf F_{12}=f(r)\hat{\mathbf r}$；（iii）定义 1.1 的坐标与 $\mu$。

    **第一步（整体）**：把（i）的两式相加，$\mathbf F_{12}+\mathbf F_{21}=0$ 使相互作用项消去，得 $M\ddot{\mathbf R}=0$，故 $\dot{\mathbf R}$ 为常矢量，质心匀速直线运动。

    **第二步（相对）**：由（i）相减得 $\ddot{\mathbf r}=\ddot{\mathbf r}_1-\ddot{\mathbf r}_2=\mathbf F_{12}\big(\frac1{m_1}+\frac1{m_2}\big)$。

    **第三步（认出 $\mu$）**：由（iii）$\frac1{m_1}+\frac1{m_2}=\frac{m_1+m_2}{m_1m_2}=\frac1\mu$，代入第二步并用（ii）即得 $\mu\ddot{\mathbf r}=f(r)\hat{\mathbf r}$。

    **结论**：两体问题严格等价于单体问题，且质量换成 $\mu$ 之后方程形式不变。$\square$

约化质量不是数学花招。太阳–地球的 $m_\oplus/m_\odot=3.0\times10^{-6}$，故把太阳当固定只让行星轨道差百万分之几；但双星的两个质量同级，$\mu$ 与单个质量同量级，忽略它就完全错了。

## 2. 中心力场中的守恒量：角动量、能量与有效势

中心力的力矩为零，角动量因此守恒；这既把轨道压成一张平面，又给出 $r^2\dot\varphi$ 为常数，即开普勒第二定律。能量守恒再把 $\dot r$ 解出来：径向运动变成一维运动，与角度部分彻底分离。

!!! abstract "定义 2.1（比角动量与有效势）"
    在轨道平面内取极坐标 $(r,\varphi)$，称 $h=r^2\dot\varphi=|\mathbf L|/\mu$ 为**比角动量**。对 $V=V(r)$ 定义

    $$V_{\rm eff}(r)=V(r)+\frac{L^2}{2\mu r^2},$$

    称**有效势**，第二项称**离心势垒**。

!!! abstract "定理 2.1（三个守恒量与轨道平面）"
    设 $\mathbf F=f(r)\hat{\mathbf r}$。（1）$\mathbf L=\mu\mathbf r\times\dot{\mathbf r}$ 为常矢量，轨道在过力心且垂直于 $\mathbf L$ 的平面内；（2）$h=r^2\dot\varphi$ 为常数，扇形面积速度 $\dot A=h/2$ 恒定；（3）若 $f=-\mathrm dV/\mathrm dr$，则 $E=\frac12\mu\dot r^2+V_{\rm eff}(r)$ 守恒。

??? note "证明"
    **要证**：（1）$\dot{\mathbf L}=0$ 与平面性；（2）$\dot h=0$ 与 $\dot A=h/2$；（3）$\dot E=0$ 与能量写成有效势形式。

    **已知**：（i）$\mathbf F=f(r)\hat{\mathbf r}$；（ii）$\mathbf L=\mu\mathbf r\times\dot{\mathbf r}$，$h=r^2\dot\varphi$；（iii）$E=\frac12\mu|\dot{\mathbf r}|^2+V(r)$ 且 $f=-\mathrm dV/\mathrm dr$；（iv）$\dot{\mathbf r}=\dot r\hat{\mathbf r}+r\dot\varphi\hat{\boldsymbol\varphi}$。

    **第一步（力矩为零）**：$\dot{\mathbf L}=\mathbf r\times\mu\ddot{\mathbf r}=\mathbf r\times\mathbf F=f(r)\,\mathbf r\times\hat{\mathbf r}=0$，故 $\mathbf L$ 定常。又 $\mathbf L\cdot\mathbf r=0$，$\mathbf r$ 始终垂直于固定方向 $\mathbf L$，轨道落在一张过力心的平面内。

    **第二步（面积速度）**：在该平面内 $|\mathbf L|=\mu r^2\dot\varphi$，故 $h=r^2\dot\varphi$ 为常数；扇形面积 $\mathrm dA=\frac12r^2\mathrm d\varphi$，故 $\dot A=\frac12r^2\dot\varphi=\frac h2$ 恒定。

    **第三步（能量）**：$\dot E=\mu\dot{\mathbf r}\cdot\ddot{\mathbf r}+\frac{\mathrm dV}{\mathrm dr}\dot r=\dot{\mathbf r}\cdot\big(\mu\ddot{\mathbf r}-f\hat{\mathbf r}\big)=0$，因为 $\nabla V=-\mathbf F$。把（iv）平方后，$\frac12\mu r^2\dot\varphi^2=\frac{\mu h^2}{2r^2}=\frac{L^2}{2\mu r^2}$，故 $E=\frac12\mu\dot r^2+V_{\rm eff}(r)$。

    **结论**：$(h,E)$ 两个常数完全决定 $\dot r$ 与 $\dot\varphi$，二维问题降为一维，轨道的**形状**只由此二者决定。$\square$

有效势是读图的工具：$E=V_{\rm eff}(r)$ 的根给出转折点 $r_{\min},r_{\max}$，$E=V_{\rm eff}$ 与 $V_{\rm eff}'=0$ 同时成立给出圆轨道，而 $V_{\rm eff}'(r_0)=0$ 等价于 $|f(r_0)|=\mu h^2/r_0^3$，即力恰好提供向心力。

## 3. 轨道方程与 Binet 公式

$\dot r=\pm\sqrt{2(E-V_{\rm eff})/\mu}$ 给出的是 $r(t)$，而我们真正想看的是轨道的几何形状 $r(\varphi)$。时间在这里是可消去的参数：$h=r^2\dot\varphi$ 把 $\frac{\mathrm d}{\mathrm dt}$ 换成 $\frac{h}{r^2}\frac{\mathrm d}{\mathrm d\varphi}$。

!!! abstract "定理 3.1（Binet 公式）"
    令 $u=1/r$，$f(1/u)$ 为力的径向分量，则轨道满足

    $$\frac{\mathrm d^2u}{\mathrm d\varphi^2}+u=-\frac{f(1/u)}{\mu h^2u^2}.$$

??? note "证明"
    **要证**：上式。

    **已知**：（i）$h=r^2\dot\varphi$ 为常数（定理 2.1）；（ii）径向方程 $\mu(\ddot r-r\dot\varphi^2)=f(r)$；（iii）$u=1/r$。

    **第一步（换自变量）**：由（i）$\frac{\mathrm d}{\mathrm dt}=\dot\varphi\frac{\mathrm d}{\mathrm d\varphi}=hu^2\frac{\mathrm d}{\mathrm d\varphi}$，而 $\frac{\mathrm d}{\mathrm d\varphi}\frac1u=-\frac{u'}{u^2}$，故 $\dot r=-h\,u'$。

    **第二步（求二阶导）**：把同一算子作用于第一步的结果，得 $\ddot r=-h^2u^2u''$。

    **第三步（代入并整理）**：由（ii）$\ddot r=h^2u^3+f/\mu$；与第二步相等，两边除以 $-h^2u^2$ 即得 $u''+u=-\frac{f(1/u)}{\mu h^2u^2}$。

    **结论**：一个二阶方程同时给出轨道形状与力的对应；因方程只含 $u''$ 而无 $u'$，$\varphi\mapsto-\varphi$ 保持成立，轨道关于近心点对称。$\square$

对 $f=-ku^2$（平方反比），Binet 公式右端变成常数 $k/(\mu h^2)$，问题退化为「受恒定驱动的谐振子」。这正是平方反比力特殊的地方：别的主力程给出非线性方程，只有它能用三角函数解出。

## 4. 平方反比力：圆锥曲线轨道与开普勒三定律

万有引力与库仑力都按 $1/r^2$ 衰减。由上一节的观察，方程右端为常数，解必然是「常数 + 简谐项」，于是 $1/r$ 随 $\cos\varphi$ 线性变化——这已经是圆锥曲线的极坐标方程。

!!! abstract "定理 4.1（圆锥曲线轨道）"
    设 $f(r)=-k/r^2$（$k>0$，吸引），取 $\varphi_0$ 为近心点方向，则轨道为

    $$r=\frac{p}{1+e\cos(\varphi-\varphi_0)},\qquad p=\frac{\mu h^2}{k},\qquad e=\sqrt{1+\frac{2\mu Eh^2}{k^2}}.$$

    $E<0$ 时 $e<1$ 为椭圆，$E=0$ 时 $e=1$ 为抛物线，$E>0$ 时 $e>1$ 为双曲线。

??? note "证明"
    **要证**：轨道方程以及 $p$、$e$ 的表达式。

    **已知**：（i）Binet 公式（定理 3.1）且 $f=-k/r^2=-ku^2$；（ii）$E$、$h$ 守恒（定理 2.1），故 $E=\frac{\mu h^2}{2}\big(u'^2+u^2\big)-ku$；（iii）二阶常系数方程 $u''+u=c$ 的通解为 $u=c+A\cos(\varphi-\varphi_0)$。

    **第一步（解方程）**：由（i）得 $u''+u=\frac{k}{\mu h^2}\equiv c$，由（iii）$u=c+A\cos\psi$，$\psi=\varphi-\varphi_0$，且 $u'=-A\sin\psi$。

    **第二步（用能量定振幅）**：把 $u,u'$ 代入（ii），$\cos\psi$ 的系数是 $\mu h^2cA-kA=A(\mu h^2c-k)=0$，故 $E$ 与 $\psi$ 无关这个要求自动满足；常数项给出 $E=\frac{\mu h^2A^2}{2}-\frac{k^2}{2\mu h^2}$，解出 $A^2=\frac{k^2}{\mu^2h^4}\big(1+\frac{2\mu Eh^2}{k^2}\big)=c^2e^2$。

    **第三步（写出轨道）**：$u=c\big(1+e\cos\psi\big)$ 即 $r=\frac{p}{1+e\cos\psi}$，$p=1/c=\mu h^2/k$；$e<0$ 只相当于把 $\varphi_0$ 平移 $\pi$，故取 $e\ge0$。由 $e$ 的表达式直接读出 $E$ 的符号决定 $e$ 与 $1$ 的大小关系，从而决定圆锥曲线的类型。$\square$

椭圆情形还有两条常用关系：由 $p=a(1-e^2)$ 与 $e$ 的表达式得 $a=-\frac{k}{2E}$，即半长轴只由能量决定；再由 $p=a(1-e^2)$ 可知 $p$ 只由 $h$ 决定，故「能量定大小、角动量定偏心」。

!!! abstract "定理 4.2（开普勒三定律）"
    （1）行星轨道是以焦点（严格说是系统质心）为焦点的椭圆；（2）面积速度 $\dot A=h/2$ 恒定；（3）周期满足

    $$T^2=\frac{4\pi^2}{G(m_1+m_2)}a^3.$$

??? note "证明"
    **要证**：第三式；（1）（2）已分别由定理 4.1 与定理 2.1 给出。

    **已知**：（i）定理 4.1：$p=a(1-e^2)$，且对引力 $k=Gm_1m_2$ 时 $p=h^2/[G(m_1+m_2)]$；（ii）定理 2.1：面积速度恒为 $h/2$；（iii）椭圆面积 $A=\pi ab$，$b=a\sqrt{1-e^2}=\sqrt{ap}$。

    **第一步（面积律定周期）**：恒定面积速度走遍全部面积所需时间即周期，$T=A/(h/2)=\frac{2\pi ab}{h}$。

    **第二步（消去 $b$ 与 $h$）**：$b=\sqrt{ap}$ 与 $h=\sqrt{G(m_1+m_2)p}$ 给出 $T=\frac{2\pi a\sqrt{ap}}{\sqrt{G(m_1+m_2)p}}=\frac{2\pi a^{3/2}}{\sqrt{G(m_1+m_2)}}$。

    **第三步（平方）**：平方即得结论；右端不含 $e$，故同半长轴的一切轨道周期相同，这正是「调和定律」的定量含义。取 $1$ 年与 $1$ AU 可核对 $T^2/a^3=4\pi^2/(Gm_\odot)=2.97\times10^{-19}\ \mathrm{s^2\,m^{-3}}$。$\square$

## 5. Runge–Lenz 矢量与轨道闭合

椭圆轨道每转一圈都精确回到同一位置，可 $E$ 与 $L$ 这两个守恒量只固定椭圆的形状，并不固定它在平面内的取向（近心点指向哪）。取向也被固定，说明 $1/r$ 势还藏着一个守恒矢量；它指向近心点，就是 Runge–Lenz 矢量。

!!! abstract "定理 5.1（Runge–Lenz 矢量守恒）"
    设 $f(r)=-k/r^2$，$\mathbf p=\mu\dot{\mathbf r}$，$\mathbf L=\mathbf r\times\mathbf p$，定义

    $$\mathbf A=\mathbf p\times\mathbf L-\mu k\hat{\mathbf r},$$

    则 $\dot{\mathbf A}=0$；并且 $|\mathbf A|=\mu ke$，$\mathbf A$ 指向近心点，$\mathbf A\cdot\mathbf r=L^2-\mu kr$。

??? note "证明"
    **要证**：$\dot{\mathbf A}=0$ 与 $|\mathbf A|=\mu ke$。

    **已知**：（i）$\dot{\mathbf p}=\mathbf F=-\frac{k}{r^3}\mathbf r$；（ii）$\dot{\mathbf L}=0$（定理 2.1）；（iii）$\frac{\mathrm d\hat{\mathbf r}}{\mathrm dt}=\frac{\dot{\mathbf r}-\dot r\hat{\mathbf r}}{r}$ 且 $\dot r=\frac{\mathbf r\cdot\dot{\mathbf r}}{r}$；（iv）定理 4.1：$r=\frac{L^2/\mu k}{1+e\cos\varphi}$，$p=L^2/(\mu k)$。

    **第一步（展开力项）**：由（i）（ii），$\dot{\mathbf A}=\dot{\mathbf p}\times\mathbf L-\mu k\frac{\mathrm d\hat{\mathbf r}}{\mathrm dt}$；而 $\mathbf r\times\mathbf L=\mu\big[\mathbf r(\mathbf r\cdot\dot{\mathbf r})-r^2\dot{\mathbf r}\big]$，故 $-\frac{k}{r^3}\mathbf r\times\mathbf L=\mu k\big[\frac{\dot{\mathbf r}}{r}-\frac{\mathbf r(\mathbf r\cdot\dot{\mathbf r})}{r^3}\big]$。

    **第二步（两项抵消）**：由（iii）$-\mu k\frac{\mathrm d\hat{\mathbf r}}{\mathrm dt}=-\mu k\big[\frac{\dot{\mathbf r}}{r}-\frac{\dot r\mathbf r}{r^2}\big]$，与第一步方括号内完全相同而符号相反，故 $\dot{\mathbf A}=0$。

    **第三步（投影得轨道）**：$\mathbf A\cdot\mathbf r=(\mathbf p\times\mathbf L)\cdot\mathbf r-\mu kr=\mathbf L\cdot(\mathbf r\times\mathbf p)-\mu kr=L^2-\mu kr$；又 $\mathbf A\cdot\mathbf r=|\mathbf A|r\cos\varphi$，故 $r\big(|\mathbf A|\cos\varphi+\mu k\big)=L^2$，与（iv）对照得 $e=|\mathbf A|/(\mu k)$。$\varphi=0$ 时 $r$ 最小，故 $\mathbf A$ 指向近心点。$\square$

!!! abstract "定理 5.2（近圆轨道的进动与闭合条件）"
    设有效势在圆轨道 $r_0$ 处取极小。对 $r=r_0+\rho$ 的小振动，径向角频率 $\kappa=\sqrt{V_{\rm eff}''(r_0)/\mu}$，轨道角频率 $\omega_0=h/r_0^2$，则每转一圈近心点的进动角为

    $$\Delta\varphi=2\pi\Big(\frac{\omega_0}{\kappa}-1\Big).$$

    对 $f=-k/r^2$ 有 $\kappa=\omega_0$，近圆轨道不出现进动；对 $f=-k/r^n$ 有 $\kappa^2=(3-n)\omega_0^2$，故有界圆轨道稳定的条件是 $n<3$。

??? note "证明"
    **要证**：$\Delta\varphi$ 的表达式，以及幂律力下 $\kappa^2=(3-n)\omega_0^2$。

    **已知**：（i）$h=r^2\dot\varphi$ 为常数，故径向运动是一维问题（定理 2.1）；（ii）圆轨道处 $V_{\rm eff}'(r_0)=0$ 且 $V_{\rm eff}''(r_0)>0$；（iii）泰勒展开保留到二阶。

    **第一步（化为谐振子）**：令 $r=r_0+\rho$，则 $\mu\ddot\rho=-V_{\rm eff}'(r)\approx-V_{\rm eff}''(r_0)\rho$，故 $\rho$ 以 $\kappa$ 振动，径向周期 $T_r=2\pi/\kappa$。

    **第二步（比较两个周期）**：$\dot\varphi=h/r_0^2=\omega_0$，绕一圈用时 $T_\varphi=2\pi/\omega_0$；一圈内径向相位增加 $2\pi T_\varphi/T_r=2\pi\omega_0/\kappa$，多出的角度即 $\Delta\varphi$。

    **第三步（幂律力）**：$f=-k/r^n$ 时 $V_{\rm eff}'=k/r^n-\mu h^2/r^3=0$ 给出 $\mu h^2=kr_0^{3-n}$，而 $V_{\rm eff}''=-nk/r^{n+1}+3\mu h^2/r^4$ 在 $r_0$ 处等于 $(3-n)k/r_0^{n+1}$，故 $\kappa^2=(3-n)k/(\mu r_0^{n+1})=(3-n)\omega_0^2$。$n=2$ 时 $\kappa=\omega_0$。$\square$

定理 5.2 说明 $1/r$ 势的径向频率与角频率在**小振动阶**相等，而定理 4.1 的椭圆解说明这种相等在**有限偏心率**下仍成立；Bertrand 定理进一步断言，只有 $V\propto-1/r$ 与 $V\propto r^2$ 能让一切有界轨道闭合。

## 6. 散射：Rutherford 截面

散射实验测的不是单条轨道，而是「多少粒子被打到某个角度附近」。因此理论要算的是碰撞参数 $b$ 与散射角 $\theta$ 的对应关系，再把 $b$ 的分布通过雅可比换到 $\theta$ 上。

!!! abstract "定义 6.1（微分散射截面）"
    碰撞参数落在 $[b,b+\mathrm db]$ 的入射粒子占面积 $\mathrm d\sigma=2\pi b\,\mathrm db$，它们被散射进极角 $[\theta,\theta+\mathrm d\theta]$ 的立体角 $\mathrm d\Omega=2\pi\sin\theta\,\mathrm d\theta$ 内。定义

    $$\frac{\mathrm d\sigma}{\mathrm d\Omega}=\frac{b}{\sin\theta}\Big|\frac{\mathrm db}{\mathrm d\theta}\Big|,$$

    其量纲为面积；$\int\frac{\mathrm d\sigma}{\mathrm d\Omega}\,\mathrm d\Omega$ 称总截面。

!!! abstract "定理 6.1（Rutherford 散射公式）"
    对排斥性平方反比力 $f=k/r^2$（$k>0$，如 $k=\frac{Z_1Z_2e^2}{4\pi\epsilon_0}$），入射能量 $E>0$，则

    $$b=\frac{k}{2E}\cot\frac{\theta}{2},\qquad \frac{\mathrm d\sigma}{\mathrm d\Omega}=\Big(\frac{k}{4E\sin^2(\theta/2)}\Big)^2.$$

??? note "证明"
    **要证**：$b(\theta)$ 与截面公式。

    **已知**：（i）定理 4.1 的 $e=\sqrt{1+2\mu Eh^2/k^2}$，此处 $f=+k/r^2$ 取排斥；（ii）$E=\frac12\mu v_\infty^2>0$ 故 $e>1$，轨道是双曲线，入射与出射沿两条渐近线；（iii）$h=bv_\infty$；（iv）$r\to\infty$ 时 $1+e\cos\psi\to0$。

    **第一步（$e$ 与 $\theta$ 的几何关系）**：近心点在 $\psi=0$，粒子自 $\psi=-\psi_\infty$ 进入、自 $\psi=+\psi_\infty$ 离开，由（iv）$\cos\psi_\infty=-1/e$；两条渐近线的夹角即散射角，$\theta=2\psi_\infty-\pi$，即 $\psi_\infty=\frac{\pi+\theta}{2}$，代入得 $\sin\frac\theta2=\frac1e$。

    **第二步（代入能量定 $b$）**：由（i）（iii）与 $E=\frac12\mu v_\infty^2$，$e^2-1=\frac{2\mu Eb^2v_\infty^2}{k^2}=\big(\frac{\mu bv_\infty^2}{k}\big)^2$；结合 $e^2-1=\cot^2\frac\theta2$ 得 $b=\frac{k}{\mu v_\infty^2}\cot\frac\theta2=\frac{k}{2E}\cot\frac\theta2$。

    **第三步（雅可比）**：$\big|\frac{\mathrm db}{\mathrm d\theta}\big|=\frac{k}{4E}\csc^2\frac\theta2$，代入定义 6.1，用 $\sin\theta=2\sin\frac\theta2\cos\frac\theta2$ 化简即得 $\frac{\mathrm d\sigma}{\mathrm d\Omega}=\big(\frac{k}{4E\sin^2(\theta/2)}\big)^2$。$\square$

截面按 $\sin^{-4}(\theta/2)$ 衰减，大角度事件少得极快；总截面对 $\theta\to0$ 发散，因为库仑力没有力程。实验中之所以有限，是因为原子中的电子把核电荷屏蔽在 Thomas–Fermi 半径之外，小于屏蔽角的散射不再感受到净电荷。量子力学用 Born 近似算同一问题会得到与经典完全相同的公式，这使 Rutherford 公式至今仍是背散射分析的标准工具。

## 例题

!!! example "例 1.1（约化质量与一年的长度）"
    取 $Gm_\odot=1.327\times10^{20}\ \mathrm{m^3/s^2}$、$a=1.496\times10^{11}$ m、$m_\oplus=3.003\times10^{-6}m_\odot$。（1）求约化质量相对地球质量的偏差；（2）用定理 4.2 计算周期，并与忽略太阳反冲的 $365.25$ d 比较。

??? note "解答"
    （1）$\mu=\frac{m_\oplus m_\odot}{m_\oplus+m_\odot}=m_\oplus(1-3.003\times10^{-6})$，偏差约 $3\times10^{-6}$，与质量比同阶：地球轨道上把它当修正项即可。

    （2）$T=2\pi a^{3/2}/\sqrt{G(m_\odot+m_\oplus)}$，而 $G(m_\odot+m_\oplus)=Gm_\odot(1+3.003\times10^{-6})$，故 $T=T_0(1-1.5\times10^{-6})$。取 $T_0=365.25\ \mathrm d=3.156\times10^7$ s，得 $\Delta T\approx47$ s：真实的一年比「太阳固定」模型短约 $47$ 秒。

!!! example "例 4.1（哈雷型彗星的几何与速度）"
    某彗星 $a=17.8$ AU、$e=0.967$，取地球轨道速度 $v_\oplus=29.78\ \mathrm{km/s}$。（1）求近日点与远日点距离；（2）求半通径 $p$；（3）求周期；（4）求 $v_p/v_a$ 与近日点速度。

??? note "解答"
    （1）$r_p=a(1-e)=0.587$ AU，$r_a=a(1+e)=35.0$ AU。

    （2）$p=a(1-e^2)=1.16$ AU：半通径只由 $h$ 定，与 $a$ 差一个 $1-e^2$ 因子。

    （3）由定理 4.2，$T=a^{3/2}$ 年 $=17.8^{1.5}=75.1$ 年（彗星质量带来的修正小于 $10^{-9}$）。

    （4）由 $h=r_pv_p=r_av_a$ 得 $v_p/v_a=(1+e)/(1-e)=59.6$。活力公式 $v^2=Gm_\odot(2/r-1/a)$ 给 $v_p=29.78\sqrt{2/0.587-1/17.8}=54.5\ \mathrm{km/s}$，$v_a=54.5/59.6=0.91\ \mathrm{km/s}$，只有地球轨道速度的 $3\%$。

!!! example "例 6.1（$5.5$ MeV 的 α 粒子被金核散射）"
    取 $\frac{1}{4\pi\epsilon_0}e^2=1.44\ \mathrm{MeV\cdot fm}$，则 $k=2\times79\times1.44=227\ \mathrm{MeV\cdot fm}$；$E=5.5$ MeV，金核质量远大于 α 粒子故视靶核固定。（1）求 $\theta=90^\circ$ 处的 $b$；（2）求该角处的 $\frac{\mathrm d\sigma}{\mathrm d\Omega}$；（3）与核半径 $R\approx7$ fm 的几何截面比较。

??? note "解答"
    （1）$b=\frac{k}{2E}\cot45^\circ=20.6$ fm，远大于核半径：α 粒子在 $20$ fm 处已被偏转 $90^\circ$，说明它感受的是整个原子的库仑场而不是一个点核。

    （2）$\frac{\mathrm d\sigma}{\mathrm d\Omega}=\big(\frac{k}{4E\sin^2(45^\circ)}\big)^2=\big(\frac{227}{11}\big)^2\ \mathrm{fm^2}=4.3\times10^2\ \mathrm{fm^2}=4.3$ b/sr（$1\ \mathrm b=100\ \mathrm{fm^2}$）。这里可以用定义 6.1 自查：$\theta=90^\circ$ 处 $\big|\frac{\mathrm db}{\mathrm d\theta}\big|=\frac{k}{4E}\csc^245^\circ=b$，故 $\frac{\mathrm d\sigma}{\mathrm d\Omega}=\frac b{\sin90^\circ}\cdot b=b^2$，与上式一致。

    （3）$\pi R^2=1.5\times10^2\ \mathrm{fm^2}$，与（2）同量级；但截面随角度剧烈变化，$\theta=1^\circ$ 处是 $90^\circ$ 处的 $4\sin^{-4}(0.5^\circ)\approx6.9\times10^{8}$ 倍，这正是用大角度回弹否定「枣糕模型」的定量依据。

## 习题

1. 用定义 1.1 证明 $T=\frac12M\dot{\mathbf R}^2+\frac12\mu\dot{\mathbf r}^2$ 与 $\mathbf L=M\mathbf R\times\dot{\mathbf R}+\mu\mathbf r\times\dot{\mathbf r}$，并说明为什么轨道形状只由 $\mu$ 与 $G(m_1+m_2)$ 决定，而不单独依赖 $m_1,m_2$。
2. 设 $f=-k/r^n$（$k>0$，$n>1$）。用有效势证明圆轨道小扰动稳定的条件是 $n<3$，求出 $\kappa/\omega_0$，并解释 $n=2$ 时它为何等于 $1$。
3. 求 $\theta>\theta_0$ 的截断总截面 $\sigma(\theta_0)=\pi b_0^2$，证明 $\theta_0\to0$ 时它发散；对例 6.1 的参数估算 $\theta_0=1^\circ$ 时的数值（以 b 为单位）。

??? note "习题答案"
    **1.** 把 $\mathbf r_1=\mathbf R+\frac{m_2}{M}\mathbf r$、$\mathbf r_2=\mathbf R-\frac{m_1}{M}\mathbf r$ 代入，交叉项系数为 $m_1\frac{m_2}{M}-m_2\frac{m_1}{M}=0$，二次项系数为 $\frac{m_1m_2^2+m_2m_1^2}{M^2}=\mu$，两式即得。相对方程 $\mu\ddot{\mathbf r}=f(r)\hat{\mathbf r}$ 加引力 $f=-Gm_1m_2/r^2$ 后化为 $\ddot{\mathbf r}=-G(m_1+m_2)\hat{\mathbf r}/r^2$：力只剩总质量，而 $h$ 与 $E$ 由 $\mu$ 与初始条件给出，故形状只通过 $\mu$ 与 $G(m_1+m_2)$ 进入。

    **2.** $V_{\rm eff}'=k/r^n-\mu h^2/r^3=0$ 给出 $\mu h^2=kr_0^{3-n}$，与定理 5.2 第三步同法得 $\kappa^2=(3-n)k/(\mu r_0^{n+1})$，而 $\omega_0^2=h^2/r_0^4=k/(\mu r_0^{n+1})$，故 $\kappa/\omega_0=\sqrt{3-n}$。稳定要求 $\kappa^2>0$ 即 $n<3$；$n=2$ 时比值恰为 $1$，径向与角向同频，一圈后回到原处，故轨道闭合（$n=3$ 是临界情形，比值趋于 $0$，轨道螺旋式不闭合）。

    **3.** $\sigma=\pi b_0^2$，$b_0=\frac{k}{2E}\cot\frac{\theta_0}{2}$；$\theta_0\to0$ 时 $\cot(\theta_0/2)\sim2/\theta_0\to\infty$，故 $\sigma\to\infty$（库仑力无有限力程，任何大的 $b$ 都会被偏转一点）。例 6.1 的参数给出 $b_0=\frac{227}{11}\cot0.5^\circ=2.4\times10^3$ fm，$\sigma=\pi b_0^2=1.8\times10^7\ \mathrm{fm^2}=1.8\times10^5$ b。物理上 $\theta_0$ 不能取到小于屏蔽角，屏蔽使小角贡献饱和。

## 相关页面

- [拉格朗日力学与哈密顿正则形式](analytical-mechanics.md)：用广义坐标重写中心力问题，Runge–Lenz 守恒量对应一个隐藏的对称生成元。
- [刚体运动学与定点转动](rigid-body.md)：$\mathbf L=I\boldsymbol\omega$ 与 $\mathbf L=\mu\,\mathbf r\times\dot{\mathbf r}$ 是同一个守恒量的两种载体。
- [静电场：库仑定律、高斯定理与电势](../electromagnetism/electrostatics.md)：库仑力就是本页散射计算里的 $k/r^2$，中心力场的守恒量分析可直接搬过去。
- [经典力学](index.md)：本模块的入口与阅读顺序。
