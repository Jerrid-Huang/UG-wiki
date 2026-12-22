# 电磁辐射：推迟势、多极辐射与辐射反作用

静电场的库仑定律与稳恒磁场的毕奥–萨伐尔定律都把源与场写在同一时刻，但电磁作用只能以光速 $c$ 传播：源的任何变动都要过 $R/c$ 才被远处的场点感知。本页先把这句话写成推迟势，再在“源尺寸远小于波长”的前提下按多极展开，得到电偶极、磁偶极与电四极三种基本辐射；随后解出任意运动点电荷的 Liénard–Wiechert 势与相对论化的辐射功率，讨论辐射带走的能量如何反过来作用于源（Abraham–Lorentz 力），最后落到最常见的实际天线：半波振子。

本页以宏观电流源的多极辐射与天线为主；单个运动电荷的速度场/加速度场、韧致与同步辐射谱、辐射阻尼与自然线宽见[运动电荷的场：推迟势、辐射与辐射阻尼](moving-charges-fields.md)，两页共享 Liénard–Wiechert 势与辐射反作用的基本结论。

!!! tip "前置与后续"
    - 前置：[静电场](electrostatics.md)（电势与 Poisson 方程）、[稳恒电流与磁场](magnetostatics.md)（毕奥–萨伐尔定律）、[麦克斯韦方程组与电磁波](maxwell-waves.md)（波动方程与坡印廷矢量）、[多极展开、电介质与宏观电磁场](multipoles-dielectrics.md)（静态多极展开与宏观场）
    - 后续：[狭义相对论电动力学](relativistic-ed.md)（四维势、场强张量与场的变换）、[运动电荷的场](moving-charges-fields.md)（单电荷的场与辐射谱）、[波导与谐振腔](waveguides.md)（导行波与馈电结构）

## 1. 推迟势与 Lorenz 规范下的解

静态公式把源与场绑在同一时刻，一旦电荷加速，这个写法就会破坏因果律。改用势来描述后，滞后不是外加的补丁，而是波动方程初值问题的必然结果：场点今天看到的，是源在“光走过 $R$ 的那段时间”之前的样子。

!!! abstract "定义 1.1（势与规范变换）"
    $\boldsymbol B=\nabla\times\boldsymbol A$、$\boldsymbol E=-\nabla\varphi-\partial_t\boldsymbol A$ 自动满足两个齐次方程，但 $(\varphi,\boldsymbol A)\to(\varphi-\dot\chi,\boldsymbol A+\nabla\chi)$ 给出同一对场；这条冗余称为**规范自由**，可用一条附加条件把它固定下来。

!!! abstract "定义 1.2（Lorenz 规范）"

    $$\nabla\cdot\boldsymbol A+\frac{1}{c^2}\frac{\partial\varphi}{\partial t}=0$$

    称为 **Lorenz 规范**（与洛伦兹变换的 Lorentz 不是同一人）。它总能实现：只需取 $\chi$ 满足 $\nabla^2\chi-\ddot\chi/c^2=-(\nabla\cdot\boldsymbol A+\dot\varphi/c^2)$，而这又是一个同样形状的波动方程。

!!! abstract "定理 1.1（Lorenz 规范下的波动方程）"
    在此规范下，原本耦合的两个方程各自解耦为一个“源项驱动、波速为 $c$”的独立波动方程，四个分量从此互不耦合：

    $$\nabla^2\varphi-\frac{1}{c^2}\frac{\partial^2\varphi}{\partial t^2}=-\frac{\rho}{\varepsilon_0},\qquad \nabla^2\boldsymbol A-\frac{1}{c^2}\frac{\partial^2\boldsymbol A}{\partial t^2}=-\mu_0\boldsymbol j .$$

??? note "证明"
    **要证**：在 Lorenz 规范条件下上述两式成立。

    **已知**：(1) 高斯定理的势形式 $\nabla^2\varphi+\partial_t(\nabla\cdot\boldsymbol A)=-\rho/\varepsilon_0$；(2) 安培–麦克斯韦定律代入 $\boldsymbol E=-\nabla\varphi-\partial_t\boldsymbol A$ 后整理得 $\nabla^2\boldsymbol A-\ddot{\boldsymbol A}/c^2-\nabla(\nabla\cdot\boldsymbol A+\dot\varphi/c^2)=-\mu_0\boldsymbol j$；(3) Lorenz 条件（定义 1.2）；(4) $c^2=1/(\mu_0\varepsilon_0)$。

    **第一步**（标势）：由 (3) 有 $\partial_t(\nabla\cdot\boldsymbol A)=-\ddot\varphi/c^2$，代入 (1) 即得第一式。

    **第二步**（矢势）：(2) 中梯度项里的组合正是 (3) 的左端，故该项为零，直接得第二式。

    **结论**：规范条件把耦合方程拆成两个独立波动方程，源分别为 $\rho/\varepsilon_0$ 与 $\mu_0\boldsymbol j$。$\square$

!!! abstract "定理 1.2（推迟势）"
    取 $R=|\boldsymbol r-\boldsymbol r'|$，对包含全部源的有限区域 $V$ 定义

    $$\varphi(\boldsymbol r,t)=\frac{1}{4\pi\varepsilon_0}\int_V\frac{\rho(\boldsymbol r',t-R/c)}{R}dV',\qquad \boldsymbol A(\boldsymbol r,t)=\frac{\mu_0}{4\pi}\int_V\frac{\boldsymbol j(\boldsymbol r',t-R/c)}{R}dV'$$

    则它们满足定理 1.1 的两个方程，称为**推迟势**（retarded potentials）：源的贡献以光速从 $\boldsymbol r'$ 传到 $\boldsymbol r$，滞后时间正是 $R/c$。

??? note "证明"
    **要证**：$g(\boldsymbol r,t)=\frac{1}{4\pi}\int_V\frac{f(\boldsymbol r',t-R/c)}{R}dV'$ 满足 $\Box g=-f$，其中 $\Box=\nabla^2-c^{-2}\partial_t^2$。

    **已知**：(1) $\nabla^2(1/R)=-4\pi\delta^3(\boldsymbol r-\boldsymbol r')$；(2) 对 $f=f(t-R/c)$ 有 $\nabla f=-\dot f\hat{\boldsymbol R}/c$、$\nabla^2f=\ddot f/c^2-2\dot f/(cR)$；(3) $\nabla(1/R)=-\hat{\boldsymbol R}/R^2$；(4) 源局限在有限区域，可在积分号下求导。

    **第一步**（乘积法则）：$\nabla^2\frac{f}{R}=\frac{1}{R}\nabla^2f+f\nabla^2\frac{1}{R}+2\nabla\frac{1}{R}\cdot\nabla f$；代入 (2)(3) 后，$(1/R)\nabla^2f$ 中的 $-\frac{2\dot f}{cR^2}$ 与第三项的 $+\frac{2\dot f}{cR^2}$ 恰好相消。

    **第二步**（合并）：由 (1) 得 $\nabla^2\frac{f}{R}=\frac{\ddot f}{c^2R}-4\pi f\delta^3(\boldsymbol r-\boldsymbol r')$，而 $\frac{1}{c^2}\partial_t^2\frac{f}{R}=\frac{\ddot f}{c^2R}$，故 $\Box\frac{f}{R}=-4\pi f\delta^3(\boldsymbol r-\boldsymbol r')$。

    **第三步**（积分）：对 $\boldsymbol r'$ 积分，$\delta$ 挑出 $\boldsymbol r'=\boldsymbol r$，得 $\Box g=-f(\boldsymbol r,t)$；取 $f=\rho/\varepsilon_0$ 与 $f=\mu_0j_i$（逐分量）即得两式。

    **结论**：推迟势确实解出了带源波动方程，且把“源的变化以速度 $c$ 向外传”这件事写进了公式。$\square$

## 2. 电偶极辐射：场、能流、角分布、总功率

若源尺寸 $d$ 远小于波长 $\lambda=c/\nu$，源内各点到场点的推迟时间差 $\lesssim d/c$ 远小于一个振动周期，整个源“同相发声”，推迟势便可按 $d/\lambda$ 逐阶展开。最低阶项由电偶极矩决定；总电荷不辐射（守恒使其为常数），因此“变化的偶极”是第一个真正会发声的量。

!!! abstract "定义 2.1（电偶极矩与偶极近似）"
    对电荷分布 $\rho(\boldsymbol r',t)$ 定义**电偶极矩**；当 $d\ll\lambda$ 且观测点满足 $r\gg\lambda$（此时 $1/r$ 的辐射场远大于 $1/r^2$ 的似稳场）时，称源处于**偶极近似的辐射区**：

    $$\boldsymbol p(t)=\int_V\rho(\boldsymbol r',t)\,\boldsymbol r'\,dV'.$$

!!! abstract "定理 2.1（偶极近似下的辐射场）"
    记 $t_r=t-r/c$。在偶极近似的辐射区，辐射场与自由平面波同构（横波、$E=cB$），且只由 $\ddot{\boldsymbol p}$ 的推迟值决定：

    $$\boldsymbol A=\frac{\mu_0}{4\pi r}\dot{\boldsymbol p}(t_r),\qquad \boldsymbol B=\frac{\mu_0}{4\pi cr}\ddot{\boldsymbol p}(t_r)\times\hat{\boldsymbol r},\qquad \boldsymbol E=c\boldsymbol B\times\hat{\boldsymbol r}.$$

??? note "证明"
    **要证**：把推迟势展开到最低阶并取 $1/r$ 项即得上述三式。

    **已知**：(1) 推迟势（定理 1.2）；(2) $R\approx r-\hat{\boldsymbol r}\cdot\boldsymbol r'$、$1/R\approx1/r$（用 $d\ll r$）；(3) $t'_r=t-R/c\approx t-r/c+\hat{\boldsymbol r}\cdot\boldsymbol r'/c$；(4) 由连续性方程分部积分得 $\int_V\boldsymbol j\,dV'=\dot{\boldsymbol p}$。

    **第一步**（展开）：$\boldsymbol A\approx\frac{\mu_0}{4\pi r}\big[\int\boldsymbol j\,dV'+\frac{1}{c}\partial_t\int(\hat{\boldsymbol r}\cdot\boldsymbol r')\boldsymbol j\,dV'\big]$，第二项相对量级 $d/\lambda$，偶极近似下丢弃，得第一式。

    **第二步**（电场）：辐射区中 $\nabla\varphi$ 只提供 $1/r^2$ 及更高阶，故 $1/r$ 项全来自 $-\partial_t\boldsymbol A$，且只有横向部分能传播：$\boldsymbol E=-\frac{\mu_0}{4\pi r}\big[\ddot{\boldsymbol p}-(\ddot{\boldsymbol p}\cdot\hat{\boldsymbol r})\hat{\boldsymbol r}\big]=\frac{\mu_0}{4\pi r}(\ddot{\boldsymbol p}\times\hat{\boldsymbol r})\times\hat{\boldsymbol r}$。

    **第三步**（磁场）：辐射区里 $\nabla\times\boldsymbol A\to-\frac{1}{c}\hat{\boldsymbol r}\times\partial_t\boldsymbol A$，代入第一步的 $\boldsymbol A$ 得第二式；再把两式相乘即可验证 $\boldsymbol E=c\boldsymbol B\times\hat{\boldsymbol r}$ 与 $\boldsymbol E\perp\boldsymbol B\perp\hat{\boldsymbol r}$。

    **结论**：辐射场只由 $\ddot{\boldsymbol p}(t_r)$ 决定，几何结构与平面波相同。$\square$

!!! abstract "定理 2.2（偶极辐射的能流、角分布与总功率）"
    设 $\theta$ 为 $\ddot{\boldsymbol p}$ 与 $\hat{\boldsymbol r}$ 的夹角，则

    $$\frac{dP}{d\Omega}=\frac{\mu_0\ddot p^2}{16\pi^2c}\sin^2\theta,\qquad P=\frac{\mu_0\ddot p^2}{6\pi c}=\frac{\ddot p^2}{6\pi\varepsilon_0c^3}.$$

    角分布是“甜甜圈”：赤道 $\theta=\pi/2$ 最强、沿振荡轴为零。对简谐振荡 $p=p_0\cos\omega t$ 取时间平均，功率换成 $\langle P\rangle=\mu_0\ddot p_0^2/(12\pi c)$。

??? note "证明"
    **要证**：由定理 2.1 的场算出上两式。

    **已知**：(1) 定理 2.1 的 $\boldsymbol B$、$\boldsymbol E$；(2) 横波关系给出 $|\boldsymbol S|=EB/\mu_0=E^2/(\mu_0 c)$；(3) $\int\sin^2\theta\,d\Omega=8\pi/3$。

    **第一步**（场强）：$|\boldsymbol E|=\frac{\mu_0\ddot p\sin\theta}{4\pi r}$，$\sin\theta$ 来自 $\ddot{\boldsymbol p}$ 与 $\hat{\boldsymbol r}$ 的叉积。

    **第二步**（能流）：$|\boldsymbol S|=\frac{1}{\mu_0c}\big(\frac{\mu_0\ddot p\sin\theta}{4\pi r}\big)^2=\frac{\mu_0\ddot p^2}{16\pi^2cr^2}\sin^2\theta$，乘 $r^2$ 即得 $dP/d\Omega$，方向沿 $\hat{\boldsymbol r}$。

    **第三步**（总功率）：$P=\frac{\mu_0\ddot p^2}{16\pi^2c}\cdot\frac{8\pi}{3}=\frac{\mu_0\ddot p^2}{6\pi c}$，再用 $\mu_0=1/(\varepsilon_0c^2)$ 写成 $\ddot p^2/(6\pi\varepsilon_0c^3)$。

    **结论**：功率只由 $\ddot p^2$ 决定，与观测方向无关；方向图的两个零点对应“电荷沿该方向振荡时不改变该方向的横向场”。$\square$

## 3. 磁偶极与电四极辐射

许多过程的偶极项被禁戒：总电荷与偶极矩都固定、电荷分布对称地振动，或电流在闭合回路里流动。此时要看展开的下一阶——$\boldsymbol r'$ 的一次项，它按对称性分成反对称的**磁偶极**与对称无迹的**电四极**；两者的功率都比电偶极弱 $(kd)^2\sim(d/\lambda)^2$ 量级，却主导分子的转动跃迁、原子核的长寿命跃迁与等离子体中的回旋辐射。

!!! abstract "定义 3.1（磁偶极矩与电四极矩）"
    $\boldsymbol m$ 是电流环“磁面积矩”$I\boldsymbol A$ 的连续形式；$D_{ij}$ 取**无迹**形式，以保证四极矩与原点的选择无关（平移原点只改变迹）：

    $$\boldsymbol m=\frac{1}{2}\int_V\boldsymbol r'\times\boldsymbol j\,dV',\qquad D_{ij}=\int_V\rho\big(3x'_ix'_j-r'^2\delta_{ij}\big)dV'.$$

!!! abstract "定理 3.1（磁偶极辐射的功率与角分布）"

    $$P_m=\frac{\mu_0\ddot{\boldsymbol m}^2}{6\pi c^3},\qquad \frac{dP_m}{d\Omega}=\frac{\mu_0|\ddot{\boldsymbol m}\times\hat{\boldsymbol r}|^2}{16\pi^2c^3},$$

    角分布与电偶极同形，只是极角换成了 $\hat{\boldsymbol r}$ 与 $\ddot{\boldsymbol m}$ 的夹角。

??? note "证明"
    **要证**：由 $\boldsymbol A_m$ 算出的场给出上两式。

    **已知**：(1) 推迟展开中 $\partial_t\int j_ix'_j\,dV'$ 的反对称部分为 $-\varepsilon_{ijk}\dot m_k$，故 $\boldsymbol A_m=\frac{\mu_0}{4\pi cr}\hat{\boldsymbol r}\times\dot{\boldsymbol m}$；(2) $\hat{\boldsymbol r}\times\dot{\boldsymbol m}$ 已垂直于 $\hat{\boldsymbol r}$，无需再作横向投影；(3) 电偶极结果（定理 2.2）。

    **第一步**（对照）：$\boldsymbol A_m$ 与 $\boldsymbol A_e=\frac{\mu_0}{4\pi r}\dot{\boldsymbol p}$ 同形，只是多一个 $1/c$、并把 $\dot{\boldsymbol p}$ 换成 $\hat{\boldsymbol r}\times\dot{\boldsymbol m}$。

    **第二步**（场强）：由 $\boldsymbol E=-\partial_t\boldsymbol A$ 得 $|\boldsymbol E_m|=\frac{\mu_0|\ddot{\boldsymbol m}|\sin\Theta}{4\pi cr}$（$\Theta$ 为 $\ddot{\boldsymbol m}$ 与 $\hat{\boldsymbol r}$ 的夹角），与电偶极的 $|\boldsymbol E_e|=\frac{\mu_0\ddot p\sin\theta}{4\pi r}$ 相比正是 $\ddot p\to|\ddot{\boldsymbol m}|/c$。

    **第三步**（替换）：把定理 2.2 的 $P$ 与 $dP/d\Omega$ 作此替换，即得上两式。

    **结论**：由于 $\ddot{\boldsymbol m}\sim kdc\,\ddot{\boldsymbol p}$，磁偶极辐射比同尺度的电偶极弱 $(kd)^2$ 量级。$\square$

!!! abstract "定理 3.2（电四极辐射的总功率）"

    $$P_Q=\frac{\mu_0}{720\pi c^3}\sum_{i,j}\big(\dddot D_{ij}\big)^2,$$

    若改用“约化”四极矩 $\tilde D_{ij}=D_{ij}/3$，同一结果的系数为 $\mu_0/(80\pi c^3)$；与电偶极相比抑制 $\sim(kd)^2$。

??? note "证明"
    **要证**：对称无迹部分的矢势贡献给出上式。

    **已知**：(1) $\int(x'_ij_j+x'_jj_i)dV'=\frac{d}{dt}\int\rho\,x'_ix'_j\,dV'$（连续性方程分部积分）；(2) 二阶矩的无迹部分等于 $D_{ij}/3$；(3) $\int n_in_j\,d\Omega=\frac{4\pi}{3}\delta_{ij}$，$\int n_in_jn_kn_l\,d\Omega=\frac{4\pi}{15}(\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})$；(4) $P=\frac{1}{\mu_0c}\int|\partial_t\boldsymbol A_\perp|^2r^2d\Omega$。

    **第一步**（矢势）：一阶对称部分为 $\boldsymbol A_Q=\frac{\mu_0}{8\pi cr}\hat r_j\ddot I_{ij}=\frac{\mu_0}{24\pi cr}\ddot D_{ij}\hat r_j+(\text{迹项})$，迹项 $\propto\hat r_i$ 是纯纵向场，不产生 $1/r$ 横场。

    **第二步**（横向模方）：记 $Q_{ij}=\dddot D_{ij}$，则 $\partial_t\boldsymbol A_Q=\frac{\mu_0}{24\pi cr}Q_{ij}\hat r_j$，故

    $$|\partial_t\boldsymbol A_\perp|^2=\Big(\frac{\mu_0}{24\pi cr}\Big)^2\big[|Q\hat{\boldsymbol r}|^2-(\hat{\boldsymbol r}\cdot Q\hat{\boldsymbol r})^2\big].$$

    **第三步**（角度积分）：$\int|Q\hat r|^2d\Omega=\frac{4\pi}{3}\sum Q_{ij}^2$；由 (3) 与 $\operatorname{tr}Q=0$ 得 $\int(\hat rQ\hat r)^2d\Omega=\frac{4\pi}{15}(0+\sum Q_{ij}^2+\sum Q_{ij}Q_{ji})=\frac{8\pi}{15}\sum Q_{ij}^2$，两者之差为 $\frac{4\pi}{5}\sum Q_{ij}^2$。

    **第四步**（合并）：$P_Q=\frac{1}{\mu_0c}\Big(\frac{\mu_0}{24\pi c}\Big)^2\frac{4\pi}{5}\sum Q_{ij}^2=\frac{\mu_0}{720\pi c^3}\sum\big(\dddot D_{ij}\big)^2$。

    **结论**：四极功率是 $\dddot D$ 的平方和，只依赖四极矩的时间演化，不需知道源的具体形状。$\square$

## 4. Liénard–Wiechert 势与场

点电荷的推迟势看似要解隐式方程。但把电流写成 $q\boldsymbol v\delta^3(\boldsymbol r'-\boldsymbol r_q(t'))$ 后，空间积分可以直接积掉，代价是出现一个“滞留因子” $1/(1-\boldsymbol\beta\cdot\hat{\boldsymbol n})$：电荷朝场点运动时，它“照亮”该场点的时间窗口更长，势被放大；远离时被压缩，相对论情形下可趋于无穷。

!!! abstract "定义 4.1（Liénard–Wiechert 势）"
    设电荷 $q$ 沿 $\boldsymbol r_q(t)$ 运动，$\boldsymbol v=\dot{\boldsymbol r}_q$、$\boldsymbol\beta=\boldsymbol v/c$，取 $\boldsymbol R=\boldsymbol r-\boldsymbol r_q$、$\hat{\boldsymbol n}=\boldsymbol R/R$，推迟时刻 $t_r$ 由 $t_r=t-R(t_r)/c$ 确定，则

    $$\varphi=\frac{q}{4\pi\varepsilon_0}\Big[\frac{1}{(1-\boldsymbol\beta\cdot\hat{\boldsymbol n})R}\Big]_{\rm ret},\qquad \boldsymbol A=\frac{\mu_0q}{4\pi}\Big[\frac{\boldsymbol v}{(1-\boldsymbol\beta\cdot\hat{\boldsymbol n})R}\Big]_{\rm ret}.$$

    $[\,\cdot\,]_{\rm ret}$ 表示括号内全部量在 $t_r$ 时刻取值。

!!! abstract "定理 4.1（滞留因子的来源）"
    上述势就是定理 1.2 中代入 $\rho=q\delta^3(\boldsymbol r'-\boldsymbol r_q)$、$\boldsymbol j=q\boldsymbol v\delta^3$ 后的结果，其中因子 $(1-\boldsymbol\beta\cdot\hat{\boldsymbol n})^{-1}$ 来自复合 $\delta$ 函数时斜率 $|f'|=1-\boldsymbol\beta\cdot\hat{\boldsymbol n}$ 的倒数。

??? note "证明"
    **要证**：$\varphi=\frac{q}{4\pi\varepsilon_0}\int\frac{\delta^3(\boldsymbol r'-\boldsymbol r_q(t_r))}{R}dV'$ 化简为定义 4.1 的表达式。

    **已知**：(1) 推迟势（定理 1.2）；(2) $\rho=q\delta^3(\boldsymbol r'-\boldsymbol r_q(t'))$；(3) 复合 $\delta$ 的公式 $\delta(f(t'))=\delta(t'-t_r)/|f'(t_r)|$；(4) $f(t')=t'-t+R(t')/c$，且 $dR/dt'=-\boldsymbol v\cdot\hat{\boldsymbol n}$。

    **第一步**（积掉空间）：空间积分消去 $\delta^3$，并把推迟条件写成 $\delta(f)$：$\varphi=\frac{q}{4\pi\varepsilon_0}\int\frac{\delta(t'-t+R(t')/c)}{R(t')}dt'$。

    **第二步**（算斜率）：由 (4) 得 $f'(t')=1-\boldsymbol\beta\cdot\hat{\boldsymbol n}$，其中 $\hat{\boldsymbol n}$ 用推迟位置计算。

    **第三步**（积掉时间）：由 (3) 得 $\varphi=\frac{q}{4\pi\varepsilon_0}\big[\frac{1}{R(1-\boldsymbol\beta\cdot\hat{\boldsymbol n})}\big]_{\rm ret}$；对 $\boldsymbol A$ 重复三步，被积函数多乘 $\boldsymbol v$。

    **结论**：滞留因子来自“推迟时刻并非均匀地扫过 $t'$”这一几何效应；$\boldsymbol\beta\cdot\hat{\boldsymbol n}\to1$ 时分母趋零，非相对论式的“瞬时作用”图像彻底失效。$\square$

对势求导可把场分成两部分：$\boldsymbol E=\boldsymbol E_{\rm vel}+\boldsymbol E_{\rm acc}$，前者 $\propto1/R^2$，是随电荷平移的库仑场；只有 $\propto1/R$ 的加速度场把能量带到无穷远，

$$\boldsymbol E_{\rm acc}=\frac{q}{4\pi\varepsilon_0 c}\Big[\frac{\hat{\boldsymbol n}\times\big((\hat{\boldsymbol n}-\boldsymbol\beta)\times\dot{\boldsymbol v}\big)}{(1-\boldsymbol\beta\cdot\hat{\boldsymbol n})^3R}\Big]_{\rm ret},\qquad \boldsymbol B=\frac{1}{c}\hat{\boldsymbol n}\times\boldsymbol E .$$

这正是“加速才辐射”的定量版本；分母的 $(1-\boldsymbol\beta\cdot\hat{\boldsymbol n})^3$ 把辐射压进前方张角 $\sim1/\gamma$ 的锥内，即相对论集束。

!!! abstract "定理 4.2（Liénard 公式：任意速度下的辐射功率）"

    $$P=\frac{\mu_0q^2\gamma^6}{6\pi c}\Big(a^2-\frac{|\boldsymbol v\times\boldsymbol a|^2}{c^2}\Big),\qquad \gamma=\frac{1}{\sqrt{1-\beta^2}}.$$

    两个特例：直线加速（$\boldsymbol v\parallel\boldsymbol a$）为 $P=\mu_0q^2\gamma^6a^2/(6\pi c)$；圆周运动（$\boldsymbol v\perp\boldsymbol a$）为 $P=\mu_0q^2\gamma^4a^2/(6\pi c)$，后者即同步辐射的功率。

??? note "证明"
    **要证**：任意速度下上述公式成立。

    **已知**：(1) 瞬时静止系中 $P'=\mu_0q^2a'^2/(6\pi c)$（定理 2.2，$\ddot{\boldsymbol p}=q\boldsymbol a'$）；(2) $a_\mu u^\mu=0$，故 $-a_\mu a^\mu=a'^2$ 是洛伦兹不变量；(3) 静止系中辐射关于 $\boldsymbol a'$ 轴对称、净动量流为零，故 $dE=\gamma dE'$、$dt=\gamma dt'$，从而 $P=P'$。

    **第一步**（四维加速度）：由 $u^\mu=\gamma(c,\boldsymbol v)$、$a^\mu=du^\mu/d\tau$ 得 $a^0=\gamma^4(\boldsymbol v\cdot\boldsymbol a)/c$ 与 $\boldsymbol a^{(4)}=\gamma^2[\boldsymbol a+\gamma^2(\boldsymbol v\cdot\boldsymbol a)\boldsymbol v/c^2]$。

    **第二步**（不变量）：代入 $-a_\mu a^\mu=(\boldsymbol a^{(4)})^2-(a^0)^2$ 并合并同类项，用 $|\boldsymbol v\times\boldsymbol a|^2=v^2a^2-(\boldsymbol v\cdot\boldsymbol a)^2$ 化简得 $\gamma^6\big(a^2-|\boldsymbol v\times\boldsymbol a|^2/c^2\big)$。

    **第三步**（代入）：由 (1)(3)，$P=P'=\frac{\mu_0q^2}{6\pi c}a'^2=\frac{\mu_0q^2\gamma^6}{6\pi c}\big(a^2-|\boldsymbol v\times\boldsymbol a|^2/c^2\big)$。

    **第四步**（特例）：$\boldsymbol v\parallel\boldsymbol a$ 时叉积为零，留 $\gamma^6a^2$；$\boldsymbol v\perp\boldsymbol a$ 时 $a^2-\beta^2a^2=a^2/\gamma^2$，与 $\gamma^6$ 相消为 $\gamma^4a^2$。

    **结论**：功率只由该时刻的 $\boldsymbol v$ 与 $\boldsymbol a$ 决定，$\gamma$ 的幂次随几何在 $4$ 与 $6$ 之间切换。$\square$

## 5. 辐射反作用与 Abraham–Lorentz 力

辐射不断带走能量与动量，这笔账要由推动电荷的外力来付，因此电荷上必有一个额外的自作用力。它不能写成 $-\alpha\boldsymbol v$ 型阻力：阻力对匀速运动也耗散能量，而辐射功率 $\propto a^2$、与速度无关。与 $P\propto a^2$ 相容、周期平均后又能精确守恒的，只能是正比于 $\dot{\boldsymbol a}$ 的力。

!!! abstract "定义 5.1（Abraham–Lorentz 力与特征时间）"

    $$\boldsymbol F_{\rm rad}=\frac{\mu_0q^2}{6\pi c}\dot{\boldsymbol a}=\frac{q^2}{6\pi\varepsilon_0c^3}\dot{\boldsymbol a},\qquad \tau=\frac{\mu_0q^2}{6\pi mc}\approx6.3\times10^{-24}\ \mathrm{s}\ (\text{电子})$$

    前者称 **Abraham–Lorentz 力**；$\tau$ 是“反作用与惯性同等重要”的时间尺度，量级为 $2r_e/(3c)$（$r_e$ 为经典电子半径）。

!!! abstract "定理 5.1（AL 力由能量守恒唯一确定）"
    设 $\boldsymbol F=\lambda\dot{\boldsymbol a}$。对准周期运动（$t=0$ 与 $t=T$ 的 $\boldsymbol a$ 相同），恒有 $\int_0^T\boldsymbol F\cdot\boldsymbol v\,dt=-\int_0^TP\,dt$ 当且仅当 $\lambda=\mu_0q^2/(6\pi c)$。

??? note "证明"
    **要证**：$\lambda$ 被唯一确定为 $\mu_0q^2/(6\pi c)$。

    **已知**：(1) $P=\mu_0q^2a^2/(6\pi c)$（定理 2.2，取 $\ddot{\boldsymbol p}=q\boldsymbol a$）；(2) 准周期性使边界项 $[\lambda\boldsymbol a\cdot\boldsymbol v]_0^T$ 消失；(3) $\dot{\boldsymbol v}=\boldsymbol a$。

    **第一步**（分部积分）：$\int_0^T\lambda\dot{\boldsymbol a}\cdot\boldsymbol v\,dt=\lambda[\boldsymbol a\cdot\boldsymbol v]_0^T-\lambda\int_0^Ta^2dt=-\lambda\int_0^Ta^2dt$。

    **第二步**（匹配系数）：要求它等于 $-\frac{\mu_0q^2}{6\pi c}\int_0^Ta^2dt$，比较 $\int a^2dt$ 的系数即得 $\lambda=\mu_0q^2/(6\pi c)$。

    **结论**：功率 $\propto a^2$ 这一事实强制反作用力 $\propto\dot{\boldsymbol a}$，系数由能量守恒完全定出，无自由参数。$\square$

把该力并入牛顿方程得 $m\boldsymbol a=\boldsymbol F_{\rm ext}+m\tau\dot{\boldsymbol a}$。它对自由粒子给出 $\boldsymbol a(t)=\boldsymbol a(0)e^{t/\tau}$：除 $\boldsymbol a\equiv0$ 外解都指数发散，因为方程里没有“加速度只由过去决定”的机制。实用上只取不发散的那支（等价于把 $\dot{\boldsymbol a}$ 当作 $\tau$ 阶小量作微扰），故 AL 方程是 $t\gg\tau$ 的有效方程；$t\sim\tau\sim10^{-23}\ \mathrm{s}$ 尺度的动力学必须交给量子理论。

## 6. 半波振子与天线增益

天线把导行波变成自由空间波。当导线长度可与波长相比时，线上形成驻波：端点电流必为零、中心馈电处最大；取 $l=\lambda/2$ 时电流分布恰是半个余弦，方向图只有一个主瓣，辐射电阻约 $73\ \Omega$，便于与 $50$–$75\ \Omega$ 的馈线匹配。

!!! abstract "定义 6.1（方向性系数、辐射电阻与增益）"

    $$D(\theta,\varphi)=\frac{4\pi S(r,\theta,\varphi)}{P_{\rm rad}},\qquad R_{\rm rad}=\frac{2P_{\rm rad}}{I_0^2},\qquad G=\eta_rD,$$

    $I_0$ 为馈电点电流振幅、$S$ 为远区能流密度、$\eta_r$ 为辐射效率。$D$ 表示某方向的能流是平均能流 $P_{\rm rad}/(4\pi r^2)$ 的多少倍，$D_{\max}$ 常写作 $10\lg D_{\max}$ 的分贝值（$\mathrm{dBi}$）。

!!! abstract "定理 6.1（半波振子：远场、辐射电阻与方向性）"
    取 $I(z')=I_0\cos(kz')$、$|z'|\le\lambda/4$，则在 $r\gg\lambda$ 处

    $$E_\theta=j\frac{\eta I_0}{2\pi r}e^{-jkr}\frac{\cos(\frac{\pi}{2}\cos\theta)}{\sin\theta},\qquad R_{\rm rad}=\frac{\eta}{4\pi}\mathrm{Cin}(2\pi)\approx73.1\ \Omega,\qquad D_{\max}=\frac{4}{\mathrm{Cin}(2\pi)}\approx1.64,$$

    其中 $\eta=\sqrt{\mu_0/\varepsilon_0}=376.7\ \Omega$、$k=2\pi/\lambda$、$\theta$ 自振子轴量起、$\mathrm{Cin}(x)=\int_0^x(1-\cos t)dt/t$。

??? note "证明"
    **要证**：由该电流分布算出 $E_\theta$、$R_{\rm rad}$ 与 $D_{\max}$。

    **已知**：(1) 细直天线远场 $E_\theta=j\frac{\eta k}{4\pi r}e^{-jkr}\sin\theta\int I(z')e^{jkz'\cos\theta}dz'$；(2) $\int_0^\pi\frac{\cos^2(\frac\pi2\cos\theta)}{\sin\theta}d\theta=\frac12\mathrm{Cin}(2\pi)=1.219$；(3) $S=|E|^2/(2\eta)$。

    **第一步**（导线积分）：$\int_{-\lambda/4}^{\lambda/4}\cos(kz')e^{jkz'\cos\theta}dz'=\frac{2}{k}\frac{\cos(\frac\pi2\cos\theta)}{\sin^2\theta}$（偶部保留、奇部相消，用 $k\lambda/4=\pi/2$）。

    **第二步**（远场）：代入 (1) 即得 $E_\theta$；$\theta=\pi/2$ 处 $|E|=\eta I_0/(2\pi r)$ 最大。

    **第三步**（功率与电阻）：$P_{\rm rad}=\int Sr^2d\Omega=\frac{\eta I_0^2}{8\pi}\mathrm{Cin}(2\pi)$，故 $R_{\rm rad}=2P_{\rm rad}/I_0^2=\frac{\eta}{4\pi}\mathrm{Cin}(2\pi)=30.0\times2.4379\approx73.1\ \Omega$。

    **第四步**（方向性）：$D_{\max}=4\pi r^2S_{\max}/P_{\rm rad}=4/\mathrm{Cin}(2\pi)\approx1.64$。

    **结论**：$73\ \Omega$ 与 $1.64$ 只由电流分布的形状决定，与馈电功率无关；实际输入阻抗在谐振时约 $73+j42.5\ \Omega$，故实用振子略短于 $\lambda/2$ 以消去虚部。$\square$

## 例题

!!! example "例 1.1（赫兹偶极子的功率与远场）"
    长 $l=0.10\ \mathrm{m}$ 的短振子，电流 $I(t)=I_0\cos\omega t$，$I_0=1.0\ \mathrm{A}$，$f=100\ \mathrm{MHz}$。求 $\ddot p$ 的振幅、平均辐射功率、辐射电阻，以及 $r=1.0\ \mathrm{km}$ 赤道方向的电场振幅。

??? note "解答"
    **第一步**（偶极矩求导）：$p=ql$、$\dot p=Il$，故 $\ddot p_0=\omega I_0l=2\pi\times10^{8}\times0.10\approx6.3\times10^{7}\ \mathrm{A\cdot m/s}$。

    **第二步**（平均功率）：$\langle P\rangle=\frac{\mu_0\ddot p_0^2}{12\pi c}=\frac{4\pi\times10^{-7}\times(6.3\times10^7)^2}{12\pi\times3.0\times10^8}\approx0.44\ \mathrm{W}$。

    **第三步**（辐射电阻）：$R_{\rm rad}=2\langle P\rangle/I_0^2\approx0.88\ \Omega$，与均匀电流近似式 $80\pi^2(l/\lambda)^2=80\pi^2(1/30)^2\approx0.88\ \Omega$ 一致。

    **第四步**（远场校核）：$E_0=\frac{\mu_0\ddot p_0}{4\pi r}\approx6.3\times10^{-3}\ \mathrm{V/m}$；$\langle S\rangle=E_0^2/(2\mu_0c)\approx5.2\times10^{-8}\ \mathrm{W/m^2}$，与 $\frac32\langle P\rangle/(4\pi r^2)$ 的数值相符。

!!! example "例 1.2（半波振子的功率与场强）"
    半波振子电流振幅 $I_0=1.0\ \mathrm{A}$、$f=100\ \mathrm{MHz}$（$\lambda=3.0\ \mathrm{m}$）。求平均辐射功率、赤道方向 $r=1.0\ \mathrm{km}$ 处的电场振幅，并用方向性系数校核能流。

??? note "解答"
    **第一步**（功率）：$\langle P\rangle=\frac12I_0^2R_{\rm rad}=0.5\times73.1\approx36.6\ \mathrm{W}$。

    **第二步**（场强）：$E_0=\frac{\eta I_0}{2\pi r}=\frac{377\times1.0}{2\pi\times10^3}\approx6.0\times10^{-2}\ \mathrm{V/m}$。

    **第三步**（校核与比较）：$\langle S\rangle=E_0^2/(2\eta)\approx4.8\times10^{-6}\ \mathrm{W/m^2}$，与 $D_{\max}\langle P\rangle/(4\pi r^2)$ 相符；同为 $1.0\ \mathrm{A}$ 时功率约为例 1.1 短振子的 $83$ 倍，因为有效长度 $l_{\rm eff}=\lambda/\pi\approx0.96\ \mathrm{m}$ 是 $0.10\ \mathrm{m}$ 的 $9.5$ 倍（$9.5^2\approx90$，差别来自电流不均匀，$R_{\rm rad}$ 由 $80\ \Omega$ 修正为 $73\ \Omega$）。

!!! example "例 1.3（同步辐射的功率与能量损失）"
    电子在半径 $R=1.0\ \mathrm{m}$ 的圆轨道上以 $\gamma=10$ 运动（总能量 $\approx5.1\ \mathrm{MeV}$）。求辐射功率与每圈损失能量占总能量的比例。

??? note "解答"
    **第一步**（加速度）：$v\approx c$，$a=v^2/R\approx c^2/R=9.0\times10^{16}\ \mathrm{m/s^2}$，且 $\boldsymbol v\perp\boldsymbol a$。

    **第二步**（功率）：由定理 4.2 的圆周特例 $P=\mu_0e^2\gamma^4a^2/(6\pi c)$，其中 $\mu_0e^2/(6\pi c)\approx5.7\times10^{-54}$，故 $P\approx5.7\times10^{-54}\times10^4\times(9.0\times10^{16})^2\approx4.6\times10^{-16}\ \mathrm{W}$。

    **第三步**（每圈损失）：$T=2\pi R/c\approx2.1\times10^{-8}\ \mathrm{s}$，$\Delta E=PT\approx9.7\times10^{-24}\ \mathrm{J}\approx6.1\times10^{-5}\ \mathrm{eV}$。

    **第四步**（占比与标度）：$\Delta E/E\approx1.2\times10^{-11}$，可忽略；但 $\Delta E\propto\gamma^4$ 而 $E\propto\gamma$，故占比 $\propto\gamma^3$。若 $\gamma=10^4$，占比升到约 $1\%$，这正是同步辐射装置在大半径与高能量之间折中的原因。

## 习题

1. 电荷 $q$ 沿 $z$ 轴做简谐振动 $z=z_0\cos\omega t$。写出 $\ddot p$ 的振幅与辐射角分布，并求 $q=1.6\times10^{-19}\ \mathrm{C}$、$z_0=1.0\times10^{-10}\ \mathrm{m}$、$\omega=1.0\times10^{16}\ \mathrm{s^{-1}}$ 时的平均辐射功率。

2. 用定理 4.2 分别讨论直线加速与圆周运动的 $\gamma$ 幂次，并说明同样的 $a$ 为何在圆周运动中辐射更弱。

3. 半径 $a=1.0\ \mathrm{cm}$ 的单匝圆环，电流 $I_0=1.0\ \mathrm{A}$、$f=10\ \mathrm{MHz}$。求磁偶极矩振幅、辐射功率，并估计 $(kd)^2$ 抑制因子。

??? note "习题答案"
    **1.** $\ddot p_0=qz_0\omega^2\approx1.6\times10^{3}\ \mathrm{C\cdot m/s^2}$；角分布 $\propto\sin^2\theta$（$\theta$ 自 $z$ 轴量起）；$\langle P\rangle=\frac{\mu_0\ddot p_0^2}{12\pi c}\approx2.8\times10^{-10}\ \mathrm{W}$。

    **2.** 直线：$|\boldsymbol v\times\boldsymbol a|=0$，留 $\gamma^6a^2$；圆周：$|\boldsymbol v\times\boldsymbol a|=va$，$a^2-\beta^2a^2=a^2/\gamma^2$，与 $\gamma^6$ 相消为 $\gamma^4a^2$。同一 $a$ 在瞬时静止系中对应 $a'_\perp=\gamma^2a$、$a'_\parallel=\gamma^3a$，故圆周转化的 $a'^2$ 少一个 $\gamma^2$。

    **3.** $m=I_0\pi a^2\approx3.1\times10^{-4}\ \mathrm{A\cdot m^2}$，$\ddot m_0=\omega^2m\approx1.2\times10^{12}$，故 $P_m=\frac{\mu_0\ddot m_0^2}{6\pi c^3}\approx3.8\times10^{-9}\ \mathrm{W}$；$(kd)^2=(2\pi a/\lambda)^2\approx4.4\times10^{-6}$，故同尺寸的电偶极辐射要强得多。

## 相关页面

- [麦克斯韦方程组与电磁波](maxwell-waves.md)：方程组、波动方程与坡印廷矢量，本页的出发点。

- [静电场](electrostatics.md)：电势、Poisson 方程与库仑场，即推迟势在静态下的极限。

- [稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)：毕奥–萨伐尔定律与磁矩的图像，磁偶极辐射的静态对应。

- [狭义相对论电动力学](relativistic-ed.md)：四维记号、场强张量与场的变换，理解 Liénard–Wiechert 势与相对论辐射的下一步。

- [波导与谐振腔](waveguides.md)：导行波、模式与馈电结构，天线之前的“最后一公里”。

- [运动电荷的场：推迟势、辐射与辐射阻尼](moving-charges-fields.md)：单个运动电荷的速度场、加速度场、韧致与同步辐射谱，与本页并行阅读。
