# 中心力场与开普勒问题

两个质点只靠中心力相互作用时，直接联立两条轨迹方程会被耦合项拖住。改用质心与相对坐标后，问题严格化为一个质点在固定力心中的运动；角动量与能量守恒再把三维问题压进平面、把平面问题压成一维有效势问题。本页沿「守恒量 → 一维化 → 极限与符号讨论」的主线，处理平方反比力下的圆锥曲线轨道、开普勒定律与 Rutherford 散射。

!!! tip "前置与后续"
    - 前置：[拉格朗日力学与哈密顿正则形式](analytical-mechanics.md) 中的角动量与能量守恒；[高阶线性方程](../../math/ode/ode-higher-order.md) 中的二阶常系数方程解法。
    - 后续：[静电场：库仑定律、高斯定理与电势](../electromagnetism/electrostatics.md) 的库仑力是本页的平方反比力；[氢原子与角动量](../quantum/hydrogen.md) 的径向方程是有效势的量子版本。

## 1. 两体问题化为单体：约化质量与相对坐标

两个天体或两个带电粒子的相互作用只依赖二者的间距，直接跟踪两条轨迹会得到耦合的二阶方程。改用整体质心与相对位置两组坐标后，质心运动与相互作用脱钩，相对运动则像一个质点在固定力心中的运动，差别只在质量要换成约化质量。

!!! abstract "定义 1.1（质心、相对坐标与约化质量）"
    在惯性系 $Oxyz$ 中考查质量 $m_1,m_2$ 的两个质点，总质量 $M=m_1+m_2$。称 $\boldsymbol R=(m_1\boldsymbol r_1+m_2\boldsymbol r_2)/M$ 为**质心**位矢，$\boldsymbol r=\boldsymbol r_1-\boldsymbol r_2$ 为**相对坐标**，$\mu=m_1m_2/M$ 为**约化质量**（$0<\mu\le\min(m_1,m_2)$）。若相互作用只依赖距离 $r=|\boldsymbol r|$，总动能与总角动量 $\boldsymbol L$（本页用 $\boldsymbol L$ 表示角动量）分解为

    $$T=\frac12M\dot{\boldsymbol R}^{\,2}+\frac12\mu\dot{\boldsymbol r}^{\,2},\qquad \boldsymbol L=M\boldsymbol R\times\dot{\boldsymbol R}+\mu\,\boldsymbol r\times\dot{\boldsymbol r}.$$

    假设：（i）两质点构成孤立系统，只受彼此的中心相互作用；（ii）相互作用沿连线，大小只依赖 $r$；（iii）速度远小于光速，用经典力学处理。

!!! abstract "定理 1.1（两体问题的精确分解）"
    设两质点只受彼此的中心相互作用 $\boldsymbol F_{12}=f(r)\hat{\boldsymbol r}$、$\boldsymbol F_{21}=-\boldsymbol F_{12}$，$\hat{\boldsymbol r}=\boldsymbol r/r$。则在惯性系中 $\ddot{\boldsymbol R}=0$，相对坐标满足 $\mu\ddot{\boldsymbol r}=f(r)\hat{\boldsymbol r}$，即相对运动等同于质量为 $\mu$ 的质点在固定力心 $f(r)\hat{\boldsymbol r}$ 中的运动。

??? note "证明"
    **要证**：$\ddot{\boldsymbol R}=0$ 且 $\mu\ddot{\boldsymbol r}=f(r)\hat{\boldsymbol r}$。

    **已知**：（i）$m_1\ddot{\boldsymbol r}_1=\boldsymbol F_{12}$，$m_2\ddot{\boldsymbol r}_2=\boldsymbol F_{21}=-\boldsymbol F_{12}$；（ii）定义 1.1 的坐标与 $\mu$；（iii）$\boldsymbol F_{12}=f(r)\hat{\boldsymbol r}$。

    **第一步（相加消去内力）**：将（i）两式相加，相互作用成对抵消，得 $M\ddot{\boldsymbol R}=0$，故质心作匀速直线运动。

    **第二步（相减得相对方程）**：将（i）两式除以质量后相减，由（iii）得 $\ddot{\boldsymbol r}=\ddot{\boldsymbol r}_1-\ddot{\boldsymbol r}_2=\boldsymbol F_{12}\big(\frac1{m_1}+\frac1{m_2}\big)$。

    **第三步（认出约化质量）**：由（ii）$\frac1{m_1}+\frac1{m_2}=\frac{m_1+m_2}{m_1m_2}=\frac1\mu$，代入第二步即得 $\mu\ddot{\boldsymbol r}=f(r)\hat{\boldsymbol r}$。

    **结论**：两体问题严格等价于质量 $\mu$ 的单体问题。$\square$

太阳–地球系统的 $m_\oplus/m_\odot\approx3.0\times10^{-6}$，把太阳视为固定只给轨道带来百万分之几的修正；双星两质量同量级，反冲不能忽略。$\mu$ 只依赖两个质量，与距离和速度无关。

## 2. 中心力场中的守恒量与有效势

中心力始终沿质点与力心的连线，对力心的力矩为零，所以角动量守恒；轨道因此被限制在过力心的一张平面内。守恒的角动量又把角向运动剥离，径向运动等价于一维运动，有效势就是描述这一维运动的势能。下面沿用第 1 节约化后的单体问题，把运动质量记作 $\mu$；对单个质点只需把 $\mu$ 换回其质量。

!!! abstract "定义 2.1（比角动量与有效势）"
    在轨道平面内取以力心为原点的极坐标 $(r,\varphi)$，$\varphi$ 沿运动方向量取，$\hat{\boldsymbol r}$、$\hat{\boldsymbol e}_\varphi$ 为径向与角向单位矢量。称 $h=r^2\dot\varphi=|\boldsymbol L|/\mu$ 为**比角动量**；对仅依赖 $r$ 的势能 $V(r)$ 定义

    $$V_{\rm eff}(r)=V(r)+\frac{L^2}{2\mu r^2}$$

    为**有效势**，第二项称**离心势垒**。其中 $L=|\boldsymbol L|$ 是总角动量，不是比角动量 $h=L/\mu$。

!!! abstract "定理 2.1（角动量守恒、面积速度与能量守恒）"
    设质量为 $\mu$ 的质点在惯性系中受中心力 $\boldsymbol F=f(r)\hat{\boldsymbol r}$，$f=-\mathrm dV/\mathrm dr$。则 $\boldsymbol L=\mu\boldsymbol r\times\dot{\boldsymbol r}$ 为常矢量，轨道在过力心且垂直于 $\boldsymbol L$ 的平面内；$h=r^2\dot\varphi$ 为常数，扇形面积速度 $\dot A=h/2$；总能量 $E=\frac12\mu|\dot{\boldsymbol r}|^2+V(r)$ 守恒，且 $E=\frac12\mu\dot r^2+V_{\rm eff}(r)$。

??? note "证明"
    **要证**：$\dot{\boldsymbol L}=0$、轨道平面性、$\dot h=0$、$\dot A=h/2$ 与 $\dot E=0$。

    **已知**：（i）$\boldsymbol F=f(r)\hat{\boldsymbol r}$，$f=-\mathrm dV/\mathrm dr$；（ii）定义 2.1；（iii）$\dot{\boldsymbol r}=\dot r\hat{\boldsymbol r}+r\dot\varphi\hat{\boldsymbol e}_\varphi$。

    **第一步（角动量与平面）**：$\dot{\boldsymbol L}=\mu\boldsymbol r\times\ddot{\boldsymbol r}=\boldsymbol r\times\boldsymbol F=f(r)\boldsymbol r\times\hat{\boldsymbol r}=0$，故 $\boldsymbol L$ 定常；又 $\boldsymbol L\cdot\boldsymbol r=0$，$\boldsymbol r$ 始终垂直于固定方向 $\boldsymbol L$，轨道落在过力心的平面内。

    **第二步（面积速度）**：在该平面内 $|\boldsymbol L|=\mu r^2\dot\varphi$，故 $h$ 为常数；扇形面积 $\mathrm dA=\frac12r^2\mathrm d\varphi$，故 $\dot A=\frac12r^2\dot\varphi=h/2$。

    **第三步（能量与有效势）**：由运动方程 $\mu\ddot{\boldsymbol r}=\boldsymbol F$ 与 $\nabla V=-\boldsymbol F$，$\dot E=\dot{\boldsymbol r}\cdot(\mu\ddot{\boldsymbol r}+\nabla V)=0$。又 $E=\frac12\mu(\dot r^2+r^2\dot\varphi^2)+V(r)=\frac12\mu\dot r^2+V(r)+\frac{\mu h^2}{2r^2}$，即得有效势形式。

    **结论**：$h,E$ 两个守恒量决定 $\dot r$ 与 $\dot\varphi$，平面运动化为一维径向运动。$\square$

由 $\frac12\mu\dot r^2=E-V_{\rm eff}(r)\ge0$ 可读出允许的 $r$ 区间，$E=V_{\rm eff}(r)$ 的根为转折点；圆轨道要求 $V_{\rm eff}'(r_0)=0$（稳定圆轨道还需 $V_{\rm eff}''(r_0)>0$），前者等价于 $|f(r_0)|=L^2/(\mu r_0^3)$，即中心力恰好提供向心力。

## 3. 轨道方程与 Binet 公式

一维化给出的是 $r(t)$，而观测要的是轨道形状 $r(\varphi)$。角动量守恒把时间导数换成对极角的导数，消去 $\dot r$ 后得到一个只含 $u=1/r$ 及其对 $\varphi$ 导数的方程；它对任意中心力成立，这就是 Binet 公式。

!!! abstract "定理 3.1（Binet 公式）"
    在惯性系中考查质量为 $\mu$ 的质点，设 $h\ne0$，取 $u=1/r$，力的径向分量为 $f(1/u)$。则轨道满足

    $$\frac{\mathrm d^2u}{\mathrm d\varphi^2}+u=-\frac{f(1/u)}{\mu h^2u^2}.$$

??? note "证明"
    **要证**：上述 Binet 方程。

    **已知**：（i）$h=r^2\dot\varphi$ 为常数（定理 2.1）；（ii）径向方程 $\mu(\ddot r-r\dot\varphi^2)=f(r)$；（iii）$u=1/r$。

    **第一步（换自变量）**：由（i）$\frac{\mathrm d}{\mathrm dt}=hu^2\frac{\mathrm d}{\mathrm d\varphi}$；又 $\frac{\mathrm d}{\mathrm d\varphi}\frac1u=-\frac{u'}{u^2}$，故 $\dot r=-hu'$。

    **第二步（求二阶导）**：再作用一次同一算子得 $\ddot r=hu^2\frac{\mathrm d}{\mathrm d\varphi}(-hu')=-h^2u^2u''$。

    **第三步（代入径向方程）**：将（iii）与第一步代入（ii），$\mu(-h^2u^2u''-h^2u^3)=f(1/u)$，除以 $-\mu h^2u^2$ 即得 $u''+u=-f(1/u)/(\mu h^2u^2)$。

    **结论**：Binet 公式成立；方程不含 $u'$，故解对 $\varphi\to-\varphi$ 对称。$\square$

对吸引平方反比力 $f=-k/r^2$，右端化为常数 $k/(\mu h^2)$，Binet 方程成为受恒定驱动的谐振子，这是它能用初等函数解出全部轨道的原因；其他幂律力一般得到非线性方程。

## 4. 平方反比力：圆锥曲线轨道与开普勒定律

万有引力和库仑力都按 $1/r^2$ 衰减，恰好使 Binet 方程右端成为常数。通解是常数加简谐项，于是 $1/r$ 随 $\cos(\varphi-\varphi_0)$ 线性变化，轨道是圆锥曲线；能量与角动量分别控制它的类型和形状，周期与半长轴的关系给出开普勒第三定律。

!!! abstract "定理 4.1（圆锥曲线轨道）"
    在质心系中考查相对运动，设引力 $f=-k/r^2$（$k>0$），$E,h$ 由定理 2.1 守恒，取 $\varphi=\varphi_0$ 指向近心点。则轨道为

    $$r=\frac{p}{1+e\cos(\varphi-\varphi_0)},\qquad p=\frac{\mu h^2}{k}=\frac{L^2}{\mu k},\qquad e=\sqrt{1+\frac{2\mu Eh^2}{k^2}}.$$

    $e$ 为**偏心率**（本页 $e$ 均指偏心率，与碰撞页的恢复系数不同）；$E<0$ 时 $e<1$ 为椭圆，$E=0$ 时 $e=1$ 为抛物线，$E>0$ 时 $e>1$ 为双曲线。

??? note "证明"
    **要证**：轨道方程及 $p,e$ 的表达式。

    **已知**：（i）Binet 公式（定理 3.1）与 $f=-k/r^2=-ku^2$；（ii）$E=\frac{\mu h^2}{2}(u'^2+u^2)-ku$（定理 2.1）；（iii）$u''+u=c$ 的通解为 $c+A\cos(\varphi-\varphi_0)$。

    **第一步（解方程）**：由（i）$u''+u=\frac{k}{\mu h^2}\equiv c$，由（iii）$u=c+A\cos\psi$、$u'=-A\sin\psi$，$\psi=\varphi-\varphi_0$，$A$ 为待定振幅。

    **第二步（能量定振幅）**：把 $u,u'$ 代入（ii），$\cos\psi$ 的系数为 $A(\mu h^2c-k)=0$ 自动满足，常数项给出 $E=\frac{\mu h^2A^2}{2}-\frac{k^2}{2\mu h^2}$，故 $A^2=c^2e^2$，取 $e\ge0$。

    **第三步（写出轨道）**：$u=c(1+e\cos\psi)$ 即 $r=p/(1+e\cos\psi)$，$p=1/c=\mu h^2/k$；由 $e$ 的表达式，$E$ 的符号决定 $e$ 与 $1$ 的大小关系，从而决定圆锥曲线类型。

    **结论**：轨道方程与 $p,e$ 表达式成立，$E$ 的符号决定轨道类型。$\square$

由椭圆关系 $p=a(1-e^2)$（$a$ 为半长轴）得 $a=-k/(2E)$：椭圆半长轴只由能量决定，$p$ 只由角动量决定，$e$ 由二者共同决定。$E\to0^-$ 时 $a\to\infty$、$e\to1$，椭圆趋于抛物线；$h\to0$ 时 $p\to0$，轨道退化为过力心的直线；圆轨道 $e=0$ 要求 $E=-k^2/(2\mu h^2)$，与定理 2.1 评注的 $V_{\rm eff}'(r_0)=0$ 一致。

!!! abstract "定理 4.2（开普勒三定律）"
    对引力 $k=Gm_1m_2$ 的两体束缚轨道（$E<0$），在质心系中：（1）相对轨道是以质心为焦点的椭圆（定理 4.1）；（2）面积速度 $\dot A=h/2$ 恒定（定理 2.1）；（3）周期与相对轨道半长轴满足

    $$T^2=\frac{4\pi^2}{G(m_1+m_2)}a^3.$$

??? note "证明"
    **要证**：第三式；前两条已由定理 4.1、2.1 给出。

    **已知**：（i）椭圆满足 $p=a(1-e^2)$、$b=\sqrt{ap}$，且对引力 $k=Gm_1m_2$ 有 $p=\mu h^2/k=h^2/[G(m_1+m_2)]$（定理 4.1）；（ii）面积速度恒为 $h/2$（定理 2.1）；（iii）椭圆面积 $A=\pi ab$。

    **第一步（面积律定周期）**：$T=A/(h/2)=2\pi ab/h$。

    **第二步（消去 $b,h$）**：由 $b=\sqrt{ap}$ 与 $h=\sqrt{G(m_1+m_2)p}$ 得 $T=2\pi a\sqrt{ap}/h=2\pi a^{3/2}/\sqrt{G(m_1+m_2)}$。

    **第三步（平方）**：$T^2=4\pi^2a^3/[G(m_1+m_2)]$，右端不含 $e$，故同半长轴的一切椭圆轨道周期相同。

    **结论**：第三式成立。$\square$

第三定律中的质量是总质量 $m_1+m_2$，$m_1\gg m_2$ 时退化为 $T^2=4\pi^2a^3/(Gm_1)$；取 $a=1\,\mathrm{AU}$、$T=1\,\text{年}$ 可核对 $T^2/a^3\approx2.97\times10^{-19}\,\mathrm{s^2/m^3}$。

## 5. 散射：Rutherford 截面

散射实验记录的是粒子被偏转到各方向的概率，而不是单条轨道的细节。理论先求碰撞参数 $b$ 与散射角 $\theta$ 的对应，再把入射面积元通过雅可比换到出射立体角，得到微分散射截面；排斥平方反比力给出 Rutherford 公式。

!!! abstract "定义 5.1（微分散射截面）"
    在质心系中考查相对运动（靶核远重于入射粒子时力心近似固定）：相对速度的大小为 $v_\infty$，入射相对轨道沿固定方向，碰撞参数 $b$ 为入射渐近线与力心的垂直距离；散射角 $\theta$ 为出射方向与入射方向的夹角。落在 $[b,b+\mathrm db]$ 内的粒子对应面积 $\mathrm d\sigma=2\pi b\,\mathrm db$，被散射到 $[\theta,\theta+\mathrm d\theta]$ 的立体角 $\mathrm d\Omega=2\pi\sin\theta\,\mathrm d\theta$ 内。定义

    $$\frac{\mathrm d\sigma}{\mathrm d\Omega}=\frac{b}{\sin\theta}\left|\frac{\mathrm db}{\mathrm d\theta}\right|,$$

    其量纲为面积；$\sigma=\int\frac{\mathrm d\sigma}{\mathrm d\Omega}\,\mathrm d\Omega$ 称总截面。

!!! abstract "定理 5.1（Rutherford 散射公式）"
    在质心系中，设相对运动受排斥性平方反比力 $f=k/r^2$（$k>0$；两电荷 $q_1,q_2$ 时 $k=q_1q_2/(4\pi\varepsilon_0)$），入射相对速度大小为 $v_\infty$，能量 $E=\frac12\mu v_\infty^2>0$。则碰撞参数与散射角满足

    $$b=\frac{k}{2E}\cot\frac\theta2,\qquad \frac{\mathrm d\sigma}{\mathrm d\Omega}=\Big(\frac{k}{4E\sin^2(\theta/2)}\Big)^2.$$

??? note "推导"
    **要证**：$b(\theta)$ 与微分散射截面公式。

    **已知**：（i）Binet 公式（定理 3.1）与能量守恒（定理 2.1）；（ii）排斥势 $V=k/r$（$k>0$）；（iii）$h=bv_\infty$；（iv）入射与出射沿两条渐近线，散射角 $\theta=\pi-2\psi_\infty$，$\psi_\infty$ 为渐近线相对近心点方向的极角。

    **第一步（解双曲线轨道）**：对 $f=+k/r^2$，Binet 方程为 $u''+u=-k/(\mu h^2)\equiv-c$；取 $\psi=0$ 为近心点方向，解为 $u=c(e\cos\psi-1)$，即 $r=p/(e\cos\psi-1)$，$p=1/c$，$r\to\infty$ 给出 $e\cos\psi_\infty=1$。

    **第二步（能量定 $e$）**：$E=\frac{\mu h^2}{2}(u'^2+u^2)+ku$，代入 $u$ 并利用 $k=\mu h^2c$，$\cos\psi$ 项抵消，得 $E=k^2(e^2-1)/(2\mu h^2)$；用 $h=bv_\infty$、$E=\frac12\mu v_\infty^2$ 化为 $e^2-1=(2Eb/k)^2$。

    **第三步（几何定 $b$）**：由第一步与（iv），$\cos\psi_\infty=1/e=\cos\frac{\pi-\theta}{2}=\sin\frac\theta2$；代入第二步得 $\cot^2\frac\theta2=(2Eb/k)^2$，取正根 $b=\frac{k}{2E}\cot\frac\theta2$。

    **第四步（雅可比）**：$|\mathrm db/\mathrm d\theta|=\frac{k}{4E}\csc^2\frac\theta2$，代入定义 5.1 并用 $\sin\theta=2\sin\frac\theta2\cos\frac\theta2$，得 $\frac{\mathrm d\sigma}{\mathrm d\Omega}=\big(\frac{k}{4E\sin^2(\theta/2)}\big)^2$。

    **结论**：两式成立；$k\propto q_1q_2$ 时截面与 $q_1^2q_2^2$ 成正比。$\square$

截面在 $\theta\to0$ 时按 $\sin^{-4}(\theta/2)$ 发散，总截面对 $\theta$ 积分发散，因为库仑力没有有限力程，任意大的 $b$ 都会被微弱偏转；实际原子中的电子屏蔽使小于屏蔽角的散射失效。量子力学一阶 Born 近似给出相同形式，该公式至今仍是背散射分析的基准。

## 例题

!!! example "例 1.1（约化质量与地球轨道周期）"
    取 $Gm_\odot=1.327\times10^{20}\,\mathrm{m^3/s^2}$，$a=1.496\times10^{11}\,\mathrm m$，$m_\oplus=3.003\times10^{-6}m_\odot$。（1）求地球–太阳系统的约化质量相对地球质量的偏差；（2）按定理 4.2 算周期，并与把太阳视为固定的 $365.25\,\mathrm d$ 比较。

??? note "解答"
    取太阳–地球质心系，以太阳指向地球的方向为正方向；$m_\oplus\ll m_\odot$，故 $M=m_\oplus+m_\odot$。

    （1）由定义 1.1，$\mu/m_\oplus=m_\odot/M=1-m_\oplus/M\approx1-3.0\times10^{-6}$：约化质量与地球质量只差百万分之三。

    （2）由定理 4.2，$T=\frac{2\pi a^{3/2}}{\sqrt{G(m_\odot+m_\oplus)}}=T_0(1+m_\oplus/m_\odot)^{-1/2}\approx T_0(1-1.5\times10^{-6})$，其中 $T_0=2\pi a^{3/2}/\sqrt{Gm_\odot}$。代入数值得 $T_0\approx3.156\times10^7\,\mathrm s=365.25\,\mathrm d$，故真实周期短约 $47\,\mathrm s$。

    检验：$T\propto M^{-1/2}$，故相对修正为质量比的一半，与（1）的量级一致；$Gm_\odot$ 为 $\mathrm{m^3/s^2}$，$a^{3/2}/\sqrt{Gm_\odot}$ 为秒。

!!! example "例 4.1（哈雷型彗星的轨道几何与速度）"
    某彗星绕太阳运动的轨道参数为 $a=17.8\,\mathrm{AU}$、$e=0.967$，取地球轨道速度 $v_\oplus=29.78\,\mathrm{km/s}$，忽略彗星质量。（1）求近日点与远日点距离 $r_p,r_a$；（2）求半通径 $p$；（3）求周期 $T$；（4）求 $v_p/v_a$ 与近日点速度 $v_p$。

??? note "解答"
    取以太阳为原点的质心系（彗星质量可忽略），近日点方向为正方向；距离以 $\mathrm{AU}$、速度以 $\mathrm{km/s}$ 计。

    （1）$r_p=a(1-e)=0.587\,\mathrm{AU}$，$r_a=a(1+e)=35.0\,\mathrm{AU}$。

    （2）$p=a(1-e^2)=1.16\,\mathrm{AU}$；$p$ 只由比角动量决定。

    （3）由定理 4.2，$T=a^{3/2}$ 年 $=17.8^{3/2}$ 年 $=75.1$ 年。

    （4）由 $h=r_pv_p=r_av_a$ 得 $v_p/v_a=(1+e)/(1-e)=59.6$；活力公式 $v^2=Gm_\odot(2/r-1/a)$ 与地球轨道 $v_\oplus^2=Gm_\odot/a_\oplus$ 给出 $v_p=v_\oplus\sqrt{a_\oplus(2/r_p-1/a)}$，取 $a_\oplus=1\,\mathrm{AU}$ 得 $v_p=54.5\,\mathrm{km/s}$，$v_a=0.914\,\mathrm{km/s}$。

    检验：$e\to0$ 时 $r_p=r_a=a$、$v_p=v_a$，回到圆轨道；$Gm_\odot/r$ 的量纲为速度平方，$T$ 与 $a^{3/2}$ 的量纲关系由定理 4.2 保证；用 $h=r_pv_p$ 与活力公式两条路径所得 $v_p$ 自洽。

!!! example "例 5.1（$5.5\,\mathrm{MeV}$ 的 α 粒子被金核散射）"
    取元电荷 $q_0$ 满足 $q_0^2/(4\pi\varepsilon_0)=1.44\,\mathrm{MeV\cdot fm}$；α 粒子 $Z_1=2$、能量 $E=5.5\,\mathrm{MeV}$，金核 $Z_2=79$、半径 $R\approx7\,\mathrm{fm}$，金核质量远大于 α 粒子。（1）求 $\theta=90^\circ$ 处的碰撞参数 $b$；（2）求该处的 $\mathrm d\sigma/\mathrm d\Omega$；（3）与几何截面 $\pi R^2$ 比较。

??? note "解答"
    取质心系（金核远重于 α 粒子，近似与靶核静止系重合），入射方向为 $z$ 轴正方向，散射角 $\theta$ 自入射方向量取；$k=Z_1Z_2q_0^2/(4\pi\varepsilon_0)=2\times79\times1.44\,\mathrm{MeV\cdot fm}=227\,\mathrm{MeV\cdot fm}$。

    （1）$b=\frac{k}{2E}\cot45^\circ=\frac{227}{11}\,\mathrm{fm}=20.6\,\mathrm{fm}>R$，可见该角度的事件发生在核外，点核库仑势假设自洽。

    （2）$\frac{\mathrm d\sigma}{\mathrm d\Omega}=\big(\frac{k}{4E\sin^2 45^\circ}\big)^2=\big(\frac{227}{11}\big)^2\,\mathrm{fm^2}=4.3\times10^2\,\mathrm{fm^2}=4.3\,\mathrm{b/sr}$（$1\,\mathrm b=100\,\mathrm{fm^2}$）。

    （3）$\pi R^2=1.5\times10^2\,\mathrm{fm^2}$，与（2）同量级；但截面随角度剧变，$\theta=1^\circ$ 处是 $90^\circ$ 处的 $4.3\times10^7$ 倍。

    检验：由定义 5.1，$\theta=90^\circ$ 时 $|\mathrm db/\mathrm d\theta|=k\csc^2 45^\circ/(4E)=b$，故 $\mathrm d\sigma/\mathrm d\Omega=b^2/\sin90^\circ=4.3\times10^2\,\mathrm{fm^2}$，与（2）一致；$k/E$ 为长度，$b^2$ 为面积。

## 习题

1. 用定义 1.1 证明 $T=\frac12M\dot{\boldsymbol R}^{\,2}+\frac12\mu\dot{\boldsymbol r}^{\,2}$ 与 $\boldsymbol L=M\boldsymbol R\times\dot{\boldsymbol R}+\mu\boldsymbol r\times\dot{\boldsymbol r}$，并说明相对轨道的形状为何只由 $G(m_1+m_2)$、$h$ 与 $E/\mu$ 决定，而不分别依赖 $m_1,m_2$。
2. 设 $f=-k/r^n$（$k>0$，$n>1$）。用有效势证明圆轨道小扰动稳定的条件是 $n<3$，求径向小振动频率 $\kappa=\sqrt{V_{\rm eff}''(r_0)/\mu}$ 与圆轨道角频率 $\omega_0=h/r_0^2$ 之比，并说明 $n=2$ 时该比值的意义。
3. 排斥平方反比力散射中，证明散射角大于 $\theta_0$ 的截断总截面为 $\sigma(\theta_0)=\pi b_0^2$，$b_0=\frac{k}{2E}\cot\frac{\theta_0}{2}$；说明 $\theta_0\to0$ 时它发散，并对例 5.1 的参数估算 $\theta_0=1^\circ$ 时的数值（以 $\mathrm b$ 为单位）。

??? note "习题答案"
    **1.** 代入 $\boldsymbol r_1=\boldsymbol R+\frac{m_2}{M}\boldsymbol r$、$\boldsymbol r_2=\boldsymbol R-\frac{m_1}{M}\boldsymbol r$：动能交叉项系数 $m_1\frac{m_2}{M}-m_2\frac{m_1}{M}=0$，平方项系数 $\frac{m_1m_2^2+m_2m_1^2}{M^2}=\mu$，角动量交叉项同样抵消，即得两式。对引力 $k=Gm_1m_2$，相对方程化为 $\ddot{\boldsymbol r}=-G(m_1+m_2)\boldsymbol r/r^3$，不含 $\mu$；相对轨道由 $G(m_1+m_2)$、$h$ 与 $E/\mu$ 决定，不分别依赖 $m_1,m_2$。

    **2.** 令 $V(r)=-k/[(n-1)r^{n-1}]$，则 $V_{\rm eff}'=k/r^n-\mu h^2/r^3$，圆轨道满足 $\mu h^2=kr_0^{3-n}$；在此处 $V_{\rm eff}''=(3-n)k/r_0^{n+1}$，故 $\kappa^2=(3-n)k/(\mu r_0^{n+1})$，而 $\omega_0^2=h^2/r_0^4=k/(\mu r_0^{n+1})$，所以 $\kappa/\omega_0=\sqrt{3-n}$。稳定要求 $\kappa^2>0$，即 $n<3$；$n=2$ 时比值为 $1$，径向与角向同频，绕行一圈后近心点回到原处，轨道闭合。

    **3.** $\theta>\theta_0$ 对应 $b<b_0$，故 $\sigma=\pi b_0^2$；$\theta_0\to0$ 时 $\cot(\theta_0/2)\sim2/\theta_0$，$\sigma\to\infty$（库仑力无有限力程）。对例 5.1，$b_0=\frac{227}{11}\cot0.5^\circ\,\mathrm{fm}=2.4\times10^3\,\mathrm{fm}$，$\sigma=\pi b_0^2=1.8\times10^7\,\mathrm{fm^2}=1.8\times10^5\,\mathrm b$；物理上 $\theta_0$ 不能小于屏蔽角。

## 相关页面

- [拉格朗日力学与哈密顿正则形式](analytical-mechanics.md)：用广义坐标重写本页的中心力问题，并把守恒量与对称性对应起来。
- [小振动与简正模](oscillations.md)：圆轨道附近有效势的展开与径向小振动，是该页线性化与简正频率方法的应用。
- [高阶线性方程](../../math/ode/ode-higher-order.md)：Binet 方程与开普勒轨道所依赖的二阶常系数方程解法。
- [静电场：库仑定律、高斯定理与电势](../electromagnetism/electrostatics.md)：库仑力是本页散射计算中的 $k/r^2$，有效势可用于电荷的径向运动。
- [物理](../index.md)：父模块索引，给出经典力学在本模块中的位置与阅读顺序。
