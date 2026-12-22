# 运动电荷的场：推迟势、辐射与辐射阻尼

静电学里电荷和它的场总是被写在同一时刻，电荷一旦动起来这句话就失效了：场点在 $t$ 时刻测到的量，是电荷在光走过这段距离之前留下的旧账。本页把这条“迟到”的规矩写成推迟势，用一次 Lorentz 变换得到 Liénard–Wiechert 势，再把运动电荷的场拆成随电荷平移的速度场与真正逃向无穷远的加速度场。由此得到 Larmor 公式及其相对论推广，用它统一解释韧致辐射与同步辐射的谱，最后讨论辐射带走的能量如何反过来推回电荷本身。

宏观电流源的多极辐射与天线见[电磁辐射：推迟势、多极辐射与辐射反作用](radiation.md)；两页在 Liénard–Wiechert 势与辐射反作用上重叠，本页侧重单个电荷的速度场、加速度场与韧致、同步辐射谱。

!!! tip "前置与后续"
    - 前置：[静电场](electrostatics.md)（库仑场与电势）、[麦克斯韦方程组与电磁波](maxwell-waves.md)（波动方程与坡印廷矢量）、[狭义相对论电动力学](relativistic-ed.md)（Lorentz 变换、四维势与场的变换）。
    - 后续：[原子物理](../quantum/atomic-physics.md)（谱线、能级与自然宽度）、[阻尼振动](../mechanics/oscillations.md)（阻尼振子的唯象模型）。

## 1. 推迟势：场点看到的是过去的电荷

库仑定律把源与场绑在同一时刻，这对静止电荷没有妨碍；但只要电荷挪动，远处的场就必须晚一步才知道。波动方程的解把这个“晚一步”写成硬性的因果结构：对势的贡献来自源在 $t-R/c$ 的取值，而不是 $t$。

!!! abstract "定义 1.1（推迟时刻与推迟势）"
    设电荷沿 $\boldsymbol r_q(t)$ 运动，场点 $\boldsymbol r$ 在时刻 $t$ 的**推迟时刻** $t_r\le t$ 由

    $$t_r+\frac{|\boldsymbol r-\boldsymbol r_q(t_r)|}{c}=t$$

    确定。记 $\boldsymbol R=\boldsymbol r-\boldsymbol r_q(t_r)$、$R=|\boldsymbol R|$、$\hat{\boldsymbol n}=\boldsymbol R/R$。对连续分布 $\rho,\boldsymbol j$，取 $R'=|\boldsymbol r-\boldsymbol r'|$，推迟势为

    $$\varphi(\boldsymbol r,t)=\frac{1}{4\pi\varepsilon_0}\int\frac{\rho(\boldsymbol r',t-R'/c)}{R'}\,dV',\qquad \boldsymbol A(\boldsymbol r,t)=\frac{\mu_0}{4\pi}\int\frac{\boldsymbol j(\boldsymbol r',t-R'/c)}{R'}\,dV'.$$

    各点取值的时刻 $t-R'/c$ 互不相同，这就是“作用以 $c$ 传播”的定量表达。

!!! abstract "定理 1.1（推迟时刻的存在唯一性）"
    若 $|\boldsymbol v(t)|<c$ 恒成立，则每个 $(\boldsymbol r,t)$ 恰有一个推迟时刻 $t_r\le t$，且

    $$\frac{\partial t_r}{\partial t}=\frac{1}{1-\boldsymbol\beta\cdot\hat{\boldsymbol n}},\qquad \boldsymbol\beta=\frac{\boldsymbol v(t_r)}{c}.$$

??? note "证明"
    **要证**：$f(s)=s+|\boldsymbol r-\boldsymbol r_q(s)|/c-t$ 在 $(-\infty,t]$ 上恰有一个零点，且 $dt_r/dt=1/(1-\boldsymbol\beta\cdot\hat{\boldsymbol n})$。

    **已知**：(1) $\boldsymbol v$ 连续且 $|\boldsymbol v|<c$；(2) $dR/ds=-\boldsymbol v(s)\cdot\hat{\boldsymbol n}(s)$；(3) 定义 1.1 的方程。

    **第一步**（单调性）：$f'(s)=1-\boldsymbol\beta\cdot\hat{\boldsymbol n}\ge1-|\boldsymbol\beta|>0$，故 $f$ 严格递增，零点至多一个。

    **第二步**（存在性）：$s\to-\infty$ 时 $f\to-\infty$，而 $s=t$ 时 $f(t)=R(t)/c\ge0$，由连续性知 $(-\infty,t]$ 内有零点。

    **第三步**（隐函数求导）：对 $f(t_r)=0$ 关于 $t$ 求导，得 $(1-\boldsymbol\beta\cdot\hat{\boldsymbol n})\,dt_r=dt$。

    **结论**：因果性不是额外假设，而是 $|\boldsymbol v|<c$ 的算术推论；当 $\boldsymbol\beta\cdot\hat{\boldsymbol n}\to1$ 时 $dt_r/dt$ 发散，那正是“电荷几乎追着自己的光跑”的奇点。$\square$

## 2. Liénard–Wiechert 势

把点电荷的密度写成 $q\delta^3(\boldsymbol r'-\boldsymbol r_q(t'))$ 之后，连续源的体积积分塌缩成一个被放大的库仑势。放大倍数不必靠 $\delta$ 函数去算：在推迟时刻的瞬时静止系里电荷只是静止的，势就是库仑势，boost 回来即可。

!!! abstract "定义 2.1（Liénard–Wiechert 势）"
    
    $$\varphi=\frac{q}{4\pi\varepsilon_0}\Big[\frac{1}{(1-\boldsymbol\beta\cdot\hat{\boldsymbol n})R}\Big]_{\rm ret},\qquad \boldsymbol A=\frac{\boldsymbol v}{c^2}\varphi$$

    记 $\kappa=1-\boldsymbol\beta\cdot\hat{\boldsymbol n}$，称**滞留因子**；$[\,\cdot\,]_{\rm ret}$ 表示括号内所有量取 $t_r$ 时刻的值。$\boldsymbol A\parallel\boldsymbol v$ 是这组势最醒目的特征。

!!! abstract "定理 2.1（滞留因子是光行距的放大率）"
    在 $t_r$ 时刻与电荷共动的瞬时静止系 $S'$ 中有 $\varphi'=q/(4\pi\varepsilon_0R')$、$\boldsymbol A'=0$；boost 回实验室系即得定义 2.1，且

    $$\kappa=\frac{R'}{\gamma R}.$$

??? note "推导"
    **要证**：$\varphi=\gamma\varphi'$、$\boldsymbol A=(\boldsymbol v/c^2)\varphi$，且 $\kappa=R'/(\gamma R)$。

    **已知**：(1) $(\varphi/c,\boldsymbol A)$ 构成四维矢量；(2) boost 速度为 $\boldsymbol v(t_r)$，对应 $\gamma=(1-\beta^2)^{-1/2}$；(3) 从发射到接收是类光间隔，$R'=c\,\Delta t'$、$R=c\,\Delta t$，且 $\Delta\boldsymbol x=R\hat{\boldsymbol n}$。

    **第一步**（势的变换）：$A'_x=0$ 给出 $\varphi=\gamma\varphi'$ 与 $\boldsymbol A=\gamma\boldsymbol v\varphi'/c^2=(\boldsymbol v/c^2)\varphi$。

    **第二步**（光行距的变换）：对类光间隔作 boost，得 $\Delta t'=\gamma\Delta t\,(1-\boldsymbol\beta\cdot\hat{\boldsymbol n})$，即 $R'=\gamma\kappa R$。

    **第三步**（合并）：$\varphi=\gamma\cdot q/(4\pi\varepsilon_0R')=q/(4\pi\varepsilon_0\kappa R)$。

    **结论**：滞留因子不是 $\delta$ 函数的副产品，而是“同一束光在两个参考系里走的路程不同”；势只含 $\boldsymbol v$ 而不含 $\dot{\boldsymbol v}$，所以加速与否不改变势、只改变场。$\square$

## 3. 运动电荷的电场与磁场

对势求导时分母的 $R$ 只增不减，于是场的各项按 $R^{-2}$、$R^{-1}$ 分层：只有本来就带 $\dot{\boldsymbol v}$ 的那一项能保住 $R^{-1}$，它就是能把能量送向无穷远的辐射场。这个分层不是数学技巧，而是“远处的场只能由源的高阶变化驱动”的物理事实。

!!! abstract "定理 3.1（速度场与加速度场）"
    
    $$\boldsymbol E=\frac{q}{4\pi\varepsilon_0}\Big[\frac{(1-\beta^2)(\hat{\boldsymbol n}-\boldsymbol\beta)}{(1-\boldsymbol\beta\cdot\hat{\boldsymbol n})^3R^2}\Big]_{\rm ret}+\frac{q}{4\pi\varepsilon_0c^2}\Big[\frac{\hat{\boldsymbol n}\times\big((\hat{\boldsymbol n}-\boldsymbol\beta)\times\dot{\boldsymbol v}\big)}{(1-\boldsymbol\beta\cdot\hat{\boldsymbol n})^3R}\Big]_{\rm ret}$$

    $$\boldsymbol B=\frac{1}{c}\hat{\boldsymbol n}\times\boldsymbol E$$

    第一项称**速度场**（$\propto R^{-2}$，随电荷一起平移），第二项称**加速度场**（$\propto R^{-1}$，独立向外传播）。

??? note "推导"
    **要证**：上式两项分解成立，且两部分都满足 $\boldsymbol B=\hat{\boldsymbol n}\times\boldsymbol E/c$。

    **已知**：(1) 定义 2.1；(2) 由定理 1.1，$\partial t_r/\partial t=1/\kappa$ 且 $\nabla t_r=-\hat{\boldsymbol n}/(c\kappa)$；(3) $\boldsymbol E=-\nabla\varphi-\partial_t\boldsymbol A$、$\boldsymbol B=\nabla\times\boldsymbol A$。

    **第一步**（推迟量求导）：$R$ 与 $\hat{\boldsymbol n}$ 都通过 $t_r$ 依赖 $(\boldsymbol r,t)$，对它们求一次导就多一个 $1/\kappa$，但不改变 $R$ 的幂次。

    **第二步**（分层）：$\boldsymbol v$ 只依赖 $t_r$，故 $\nabla\boldsymbol v$ 与 $\partial_t\boldsymbol v$ 都正比于 $\dot{\boldsymbol v}$；只有作用在 $\boldsymbol v$ 上的导数让分母少一个 $R$，其余项都留在 $R^{-2}$。

    **第三步**（合并）：把 $-\nabla\varphi-\partial_t\boldsymbol A$ 中带 $\dot{\boldsymbol v}$ 的部分相加，用 $\hat{\boldsymbol n}\times(\hat{\boldsymbol n}\times\dot{\boldsymbol v})=\hat{\boldsymbol n}(\hat{\boldsymbol n}\cdot\dot{\boldsymbol v})-\dot{\boldsymbol v}$ 整理即得加速度场；$\boldsymbol B=\hat{\boldsymbol n}\times\boldsymbol E/c$ 对两部分分别成立。

    **结论**：速度场是库仑场被 Lorentz 收缩后的样子，加速度场是同一次推导里“多出来的、管不住的那一项”；只有它给出非零的球面通量。$\square$

!!! abstract "定理 3.2（匀速运动电荷的场）"
    若 $\dot{\boldsymbol v}=0$，改用**当下**的位矢 $\boldsymbol R_0=\boldsymbol r-\boldsymbol r_q(t)$ 与它同 $\boldsymbol v$ 的夹角 $\theta$ 表示，则

    $$\boldsymbol E=\frac{q(1-\beta^2)}{4\pi\varepsilon_0(1-\beta^2\sin^2\theta)^{3/2}}\frac{\boldsymbol R_0}{R_0^3},\qquad \boldsymbol B=\frac{1}{c^2}\boldsymbol v\times\boldsymbol E .$$

    场整体随电荷平移；相对同距离的库仑场，横向（$\theta=90^\circ$）被放大 $\gamma$ 倍，正前方被压低到 $1/\gamma^2$。

??? note "推导"
    **要证**：由定理 3.1 的速度场消去推迟量即得上式。

    **已知**：(1) 定理 3.1，匀速时 $\dot{\boldsymbol v}=0$ 只剩速度场；(2) $\boldsymbol R_0=\boldsymbol R-\boldsymbol\beta R$；(3) 记 $\psi$ 为 $\hat{\boldsymbol n}$ 与 $\boldsymbol v$ 的夹角，$R_0=Rs$，$s=(1-2\beta\cos\psi+\beta^2)^{1/2}$。

    **第一步**（方向）：$\hat{\boldsymbol n}-\boldsymbol\beta=\boldsymbol R_0/R$，故 $\boldsymbol E\parallel\boldsymbol R_0$——看到的方向是电荷**现在**的方向，不是推迟方向。

    **第二步**（模长）：由 $R=R_0/s$ 得 $\boldsymbol E=\dfrac{q(1-\beta^2)s^3}{4\pi\varepsilon_0(1-\beta\cos\psi)^3R_0^3}\boldsymbol R_0$。

    **第三步**（恒等式）：由 $\cos\theta=(\cos\psi-\beta)/s$ 可验证 $(1-\beta\cos\psi)^2=s^2(1-\beta^2\sin^2\theta)$，代入第二步即得。

    **结论**：匀速电荷不辐射，但场被“挤扁”：$v\to c$ 时场几乎全部集中在垂直于运动方向的薄片内，这正是同步辐射集束的静态对应。$\square$

## 4. 加速电荷的辐射：Larmor 公式

算功率时最容易错的是时间：能流按观察者的钟计，而电荷按自己的钟发射，两者相差 $dt/dt_r=1-\boldsymbol\beta\cdot\hat{\boldsymbol n}$。低速时这个差别可忽略，于是得到最常用的 Larmor 公式；保留它则得到全部相对论效应。

!!! abstract "定理 4.1（Larmor 公式）"
    $v\ll c$ 时

    $$P=\frac{q^2a^2}{6\pi\varepsilon_0c^3},\qquad \frac{dP}{d\Omega}=\frac{q^2a^2\sin^2\theta}{16\pi^2\varepsilon_0c^3},$$

    $\theta$ 为 $\dot{\boldsymbol v}$ 与 $\hat{\boldsymbol n}$ 的夹角。功率只与加速度的平方成正比，与速度本身无关。

??? note "证明"
    **要证**：上式由定理 3.1 的加速度场与 $\boldsymbol B=\hat{\boldsymbol n}\times\boldsymbol E/c$ 给出。

    **已知**：(1) 定理 3.1；(2) $S=|\boldsymbol E|^2/(\mu_0c)$ 且 $dP/d\Omega=SR^2\,dt/dt_r$；(3) $v\ll c$ 时 $dt/dt_r\to1$，且 $|\hat{\boldsymbol n}\times(\hat{\boldsymbol n}\times\dot{\boldsymbol v})|=a\sin\theta$。

    **第一步**（远场）：$|\boldsymbol E_{\rm acc}|=qa\sin\theta/(4\pi\varepsilon_0c^2R)$，而库仑项 $\propto R^{-2}$，在大 $R$ 处可略。

    **第二步**（能流）：$S=|\boldsymbol E|^2/(\mu_0c)$，乘上 $R^2$ 得角分布 $dP/d\Omega=q^2a^2\sin^2\theta/(16\pi^2\varepsilon_0c^3)$。

    **第三步**（积分）：$\int\sin^2\theta\,d\Omega=8\pi/3$，故 $P=q^2a^2/(6\pi\varepsilon_0c^3)$。

    **结论**：静止或匀速电荷不辐射，辐射必须由加速度驱动；对电子 $q^2/(6\pi\varepsilon_0c^3)=5.71\times10^{-54}$（$P$ 以瓦、$a$ 以 $\mathrm{m/s^2}$ 计时）。$\square$

!!! abstract "定理 4.2（任意速度：角分布、集束与广义 Larmor 公式）"
    保留 $dt/dt_r$ 后

    $$\frac{dP}{d\Omega}=\frac{q^2}{16\pi^2\varepsilon_0c^3}\Big[\frac{\big|\hat{\boldsymbol n}\times\big((\hat{\boldsymbol n}-\boldsymbol\beta)\times\dot{\boldsymbol v}\big)\big|^2}{(1-\boldsymbol\beta\cdot\hat{\boldsymbol n})^5}\Big]_{\rm ret},\qquad P=\frac{q^2\gamma^6}{6\pi\varepsilon_0c^3}\Big(a^2-\frac{|\boldsymbol v\times\dot{\boldsymbol v}|^2}{c^2}\Big).$$

    两特例：$\dot{\boldsymbol v}\parallel\boldsymbol v$ 时 $P=q^2\gamma^6a^2/(6\pi\varepsilon_0c^3)$；$\dot{\boldsymbol v}\perp\boldsymbol v$ 时 $P=q^2\gamma^4a^2/(6\pi\varepsilon_0c^3)$。

??? note "推导"
    **要证**：角分布积分后给出广义 Larmor 公式，两特例分别得 $\gamma^6$ 与 $\gamma^4$。

    **已知**：(1) 定理 3.1；(2) $dP/d\Omega=SR^2(1-\boldsymbol\beta\cdot\hat{\boldsymbol n})$；(3) 定积分 $\int_{-1}^{1}\frac{1-u^2}{(1-\beta u)^5}du=\frac{4}{3}\gamma^6$ 与 $\int_{-1}^{1}\frac{(1-\beta u)^2-(1-\beta^2)(1-u^2)/2}{(1-\beta u)^5}du=\frac{4}{3}\gamma^4$。

    **第一步**（平行）：$\dot{\boldsymbol v}\parallel\boldsymbol\beta$ 时 $\hat{\boldsymbol n}\times((\hat{\boldsymbol n}-\boldsymbol\beta)\times\dot{\boldsymbol v})$ 的模方为 $a^2\sin^2\theta$，取 $u=\cos\theta$ 用 (3) 的第一个积分，得 $P=\frac{q^2a^2}{16\pi^2\varepsilon_0c^3}\cdot2\pi\cdot\frac{4}{3}\gamma^6=\frac{q^2a^2\gamma^6}{6\pi\varepsilon_0c^3}$。

    **第二步**（垂直）：用 $\hat{\boldsymbol n}\times((\hat{\boldsymbol n}-\boldsymbol\beta)\times\dot{\boldsymbol v})=(\hat{\boldsymbol n}\cdot\dot{\boldsymbol v})(\hat{\boldsymbol n}-\boldsymbol\beta)-(1-\boldsymbol\beta\cdot\hat{\boldsymbol n})\dot{\boldsymbol v}$ 展开，模方为 $a^2[(1-\beta u)^2-(1-\beta^2)\sin^2\theta\cos^2\varphi]$；对 $\varphi$ 积分后正是 (3) 的第二个积分，得 $\gamma^4$。

    **第三步**（统一）：两式都能写成 $\gamma^6\big(a^2-|\boldsymbol v\times\dot{\boldsymbol v}|^2/c^2\big)$——平行时叉积为零；垂直时 $a^2(1-\beta^2)=a^2/\gamma^2$ 把 $\gamma^6$ 削成 $\gamma^4$。

    **结论**：分母的 $(1-\boldsymbol\beta\cdot\hat{\boldsymbol n})^{-5}$ 把辐射压进张角 $\sim1/\gamma$ 的前向锥；因此同样大小的 $a$，直线加速比圆周运动多辐射 $\gamma^2$ 倍。$\square$

## 5. 韧致辐射与同步辐射

两种最常见的“加速”是撞停与回旋，它们分别落在定理 4.2 的两个特例上。谱的形状都只由加速过程的时宽决定，于是两个看起来毫不相干的现象共用同一套语言。

!!! abstract "定理 5.1（韧致辐射：平顶谱与截止）"
    低速电荷在时宽 $\tau$ 内速度改变 $\Delta\boldsymbol v$，则按正频率计的谱能密度为

    $$\frac{dU}{d\omega}\simeq\frac{q^2|\Delta\boldsymbol v|^2}{6\pi^2\varepsilon_0c^3}\quad(\omega\tau\ll1),\qquad \frac{dU}{d\omega}\simeq0\quad(\omega\tau\gg1).$$

    谱形是“平顶 + 在 $\omega\sim1/\tau$ 处陡降”的连续谱。

??? note "推导"
    **要证**：上式。

    **已知**：(1) 定理 4.1；(2) $\tilde{\boldsymbol a}(\omega)=\int\boldsymbol a(t)e^{i\omega t}dt$ 且 $\int|\boldsymbol a|^2dt=\frac{1}{2\pi}\int|\tilde{\boldsymbol a}|^2d\omega$；(3) $\omega\tau\ll1$ 时 $\tilde{\boldsymbol a}(\omega)=i\omega\tilde{\boldsymbol v}(\omega)\approx\Delta\boldsymbol v$，$\omega\tau\gg1$ 时 $\tilde{\boldsymbol a}$ 迅速衰减。

    **第一步**（总能量）：$U=\frac{q^2}{6\pi\varepsilon_0c^3}\int a^2dt=\frac{q^2}{12\pi^2\varepsilon_0c^3}\int|\tilde{\boldsymbol a}|^2d\omega$。

    **第二步**（折到正频率）：双边积分折到 $\omega>0$ 要乘 2，得 $\dfrac{dU}{d\omega}=\dfrac{q^2|\tilde{\boldsymbol a}(\omega)|^2}{6\pi^2\varepsilon_0c^3}$。

    **第三步**（谱形）：由 (3)，$\omega\tau\ll1$ 时 $\tilde{\boldsymbol a}\approx\Delta\boldsymbol v$ 与频率无关（平顶），$\omega\tau\gg1$ 时相因子振荡使积分抵消（截止）。

    **结论**：平顶高度只由 $\Delta\boldsymbol v$ 定、宽度只由 $\tau$ 定，总辐射 $\sim\frac{q^2}{6\pi\varepsilon_0c^3}\frac{|\Delta\boldsymbol v|^2}{\tau}$，与 Larmor 的估计同量级；$1/\tau$ 以上经典描述失效，真正的截止由 $\hbar\omega\le E_{\rm kin}$ 给出。$\square$

同步辐射是另一支：$\dot{\boldsymbol v}\perp\boldsymbol v$，辐射锥每转一圈扫过观察者一次，而观察到的脉冲时宽被压缩到

$$\Delta t_{\rm obs}\sim\frac{R}{\gamma^3c},$$

因为电荷走完 $2R/\gamma$ 的弧用去 $2R/(\gamma c)$，辐射到达的时间差再乘一次 $1-\beta\simeq1/(2\gamma^2)$。

!!! abstract "定理 5.2（同步辐射的功率与谱峰）"
    电荷在半径 $R$ 的圆轨道上以 $\gamma\gg1$ 运动（$\beta\simeq1$）时

    $$P=\frac{q^2c\gamma^4}{6\pi\varepsilon_0R^2},\qquad \Delta E=\frac{q^2\gamma^4}{3\varepsilon_0R},\qquad \hbar\omega_c\simeq\frac{3}{2}\frac{\hbar c\gamma^3}{R},$$

    $\Delta E$ 为每圈损失的能量，$\omega_c$ 为谱的高频转折。$\Delta E\propto\gamma^4$ 而总能量 $\propto\gamma$，故损失占比按 $\gamma^3$ 增长。

## 6. 辐射阻尼

辐射带走能量与动量，这份亏空最终由驱动电荷的外场补上，于是在电荷自己身上必须出现一个反作用力。它不能是 $-\alpha\boldsymbol v$ 型阻力：阻力对匀速运动也耗散能量，而辐射功率 $\propto a^2$、与速度无关。

!!! abstract "定理 6.1（平均自作用力）"
    设 $\boldsymbol F_{\rm rad}=\lambda\dot{\boldsymbol a}$，则对（准）周期运动

    $$\boldsymbol F_{\rm rad}=\frac{q^2}{6\pi\varepsilon_0c^3}\dot{\boldsymbol a}=\frac{2r_e m}{3c}\dot{\boldsymbol a},\qquad \int_0^{T}\boldsymbol F_{\rm rad}\cdot\boldsymbol v\,dt=-\int_0^{T}P\,dt,$$

    其中 $r_e=q^2/(4\pi\varepsilon_0mc^2)=2.82\times10^{-15}\ \mathrm{m}$ 为经典电子半径，$\tau_0=2r_e/(3c)\approx6.3\times10^{-24}\ \mathrm{s}$ 是反作用与惯性同等重要的时间尺度。该式只代表一个周期内的平均效应。

??? note "证明"
    **要证**：$\lambda=q^2/(6\pi\varepsilon_0c^3)$ 是唯一可能的值。

    **已知**：(1) 定理 4.1 的 $P=q^2a^2/(6\pi\varepsilon_0c^3)$；(2) 准周期运动使 $t=0$ 与 $t=T$ 的 $\boldsymbol v$、$\boldsymbol a$ 相同；(3) $\dot{\boldsymbol v}=\boldsymbol a$。

    **第一步**（分部积分）：$\int_0^{T}\lambda\dot{\boldsymbol a}\cdot\boldsymbol v\,dt=\lambda[\boldsymbol a\cdot\boldsymbol v]_0^{T}-\lambda\int_0^{T}a^2dt=-\lambda\int_0^{T}a^2dt$，边界项由 (2) 消失。

    **第二步**（匹配系数）：要求它等于 $-\frac{q^2}{6\pi\varepsilon_0c^3}\int_0^{T}a^2dt$，比较 $\int a^2dt$ 的系数即得 $\lambda$。

    **结论**：反作用力被能量守恒唯一确定，没有自由参数；但它不能逐瞬成立——否则自由电荷的加速度按 $e^{t/\tau_0}$ 自增，这正是经典点电荷理论的裂口。$\square$

把该力并入运动方程，一个固有频率为 $\omega_0$ 的振子变成

$$\ddot x+\gamma'\dot x+\omega_0^2x=0,\qquad \gamma'=\frac{q^2\omega_0^2}{6\pi\varepsilon_0mc^3}=\frac{2r_e}{3c}\omega_0^2 .$$

于是振幅按 $e^{-\gamma't/2}$ 衰减，寿命 $\tau=1/\gamma'$，谱线被展宽为 $\Delta\omega=\gamma'$，相对宽度

$$\frac{\Delta\omega}{\omega_0}=\frac{2r_e\omega_0}{3c}=\frac{4\pi}{3}\frac{r_e}{\lambda} .$$

这个比值就是经典理论的适用判据：$\gamma'\ll\omega_0$ 等价于 $r_e\ll\lambda$，“把电子当成点、把辐射当成微扰”要求波长远大于 $10^{-15}\ \mathrm{m}$ 量级。注意由此 $\Delta\lambda=\lambda(\Delta\omega/\omega_0)=(4\pi/3)r_e\approx1.2\times10^{-14}\ \mathrm{m}$ 与频率无关。

## 例题

!!! example "例 1.1（同步辐射：功率、每圈损失与谱峰）"
    电子在 $R=5.0\ \mathrm{m}$ 的储存环中以 $E=1.0\ \mathrm{GeV}$ 运行（$\beta\simeq1$）。求 $\gamma$、辐射功率、每圈损失的能量及其占能量的比例，以及谱的高频转折 $\hbar\omega_c$。

??? note "解答"
    **第一步**（$\gamma$）：由 $mc^2=0.511\ \mathrm{MeV}$ 得 $\gamma=1.0\times10^{3}/0.511\approx1.96\times10^{3}$，$\gamma^4\approx1.47\times10^{13}$。

    **第二步**（功率）：$a=c^2/R=1.80\times10^{16}\ \mathrm{m/s^2}$，故 $P=\frac{q^2\gamma^4a^2}{6\pi\varepsilon_0c^3}=5.71\times10^{-54}\times1.47\times10^{13}\times3.24\times10^{32}\approx2.7\times10^{-8}\ \mathrm{W}$；用 $P=\frac{q^2c\gamma^4}{6\pi\varepsilon_0R^2}$ 结果相同。

    **第三步**（每圈）：$T=2\pi R/c\approx1.05\times10^{-7}\ \mathrm{s}$，$\Delta E=PT\approx2.8\times10^{-15}\ \mathrm{J}\approx17.7\ \mathrm{keV}$，与 $\frac{q^2\gamma^4}{3\varepsilon_0R}$ 一致。

    **第四步**（占比与谱峰）：$\Delta E/E\approx1.8\times10^{-5}$；因 $\Delta E\propto\gamma^4$、$E\propto\gamma$，比例为 $\gamma^3$ 增长。$\hbar\omega_c\simeq\frac{3}{2}\frac{\hbar c\gamma^3}{R}\approx4.4\times10^{2}\ \mathrm{eV}$。

!!! example "例 1.2（韧致辐射：平顶在哪里结束）"
    电子经 $U=40\ \mathrm{kV}$ 加速后打在靶上受阻。用定理 5.1 说明连续谱在软 X 射线区是平顶，并估计经典平顶的终点与实验上的截止波长。

??? note "解答"
    **第一步**（时宽）：$v=\sqrt{2eU/m_e}\approx1.2\times10^{8}\ \mathrm{m/s}$，受阻过程的时间尺度约为原子尺度除以 $v$，取 $a_0=5.3\times10^{-11}\ \mathrm{m}$ 得 $\tau\sim a_0/v\approx4.5\times10^{-19}\ \mathrm{s}$。

    **第二步**（经典平顶）：$1/\tau\approx2.2\times10^{18}\ \mathrm{s^{-1}}$，对应 $\hbar/\tau\approx1.5\ \mathrm{keV}$、$\lambda\approx0.84\ \mathrm{nm}$；故 $\lambda\gtrsim1\ \mathrm{nm}$ 的软 X 射线区近似平顶，与 $dU/d\omega$ 与 $\omega$ 无关这一结论相符。

    **第三步**（量子截止）：经典谱没有上限，但单个电子只有动能 $eU$，故 $\hbar\omega\le eU$，即

    $$\lambda\ge\lambda_{\min}=\frac{hc}{eU}\approx\frac{1.24\times10^{3}\ \mathrm{eV\cdot nm}}{4.0\times10^{4}\ \mathrm{eV}}\approx3.1\times10^{-11}\ \mathrm{m}=31\ \mathrm{pm}.$$

    **第四步**（校核）：实验连续谱确实一路延伸到 $\sim31\ \mathrm{pm}$，远超经典平顶的终点——硬光子对应电子一次交出大部分动能、轨迹被彻底改写的情形。$U=50\ \mathrm{kV}$ 时 $\lambda_{\min}\approx25\ \mathrm{pm}$，与 $1/U$ 的反比一致，且只依赖电压、不依赖靶材。

!!! example "例 1.3（阻尼振子：线宽与寿命）"
    经典振子 $\omega_0=1.0\times10^{16}\ \mathrm{s^{-1}}$。求阻尼系数 $\gamma'$、寿命、谱线的相对宽度，并检验“阻尼可当微扰”的条件。

??? note "解答"
    **第一步**（阻尼系数）：$\gamma'=\frac{2r_e}{3c}\omega_0^2=\frac{2\times2.82\times10^{-15}}{3\times3.00\times10^{8}}\times10^{32}\approx6.3\times10^{8}\ \mathrm{s^{-1}}$。

    **第二步**（寿命）：$\tau=1/\gamma'\approx1.6\times10^{-9}\ \mathrm{s}$，相当于约 $2.5\times10^{6}$ 个光学周期（$2\pi/\omega_0=6.3\times10^{-16}\ \mathrm{s}$）才衰减一个 $e$ 倍。

    **第三步**（线宽）：$\Delta\omega=\gamma'=6.3\times10^{8}\ \mathrm{s^{-1}}$，即 $\Delta\nu\approx1.0\times10^{8}\ \mathrm{Hz}$；$\lambda=2\pi c/\omega_0\approx1.9\times10^{-7}\ \mathrm{m}$，$\Delta\lambda=\frac{4\pi}{3}r_e\approx1.2\times10^{-14}\ \mathrm{m}$。

    **第四步**（判据校核）：$r_e/\lambda\approx1.5\times10^{-8}$ 与 $\gamma'/\omega_0\approx6.3\times10^{-8}$ 同量级（相差 $4\pi/3$），条件 $r_e\ll\lambda$ 成立，故微扰处理自洽；$\gamma'/\omega_0\propto\omega_0$，故频率越高相对宽度越大。

## 习题

1. 匀速运动电荷的场：取 $\beta=0.6$，求 $\theta=90^\circ$ 与 $\theta=0$ 方向上 $|\boldsymbol E|$ 与同距离库仑场之比。
2. 直线加速器中能量增益梯度为 $dE/dx=1.0\ \mathrm{GeV/m}$。用定理 4.2 证明 $P=\frac{q^2}{6\pi\varepsilon_0m^2c^3}\left(\frac{dE}{dx}\right)^2$ 与粒子能量无关，并估算 $P$。
3. 经典振子 $\omega_0=2.0\times10^{15}\ \mathrm{s^{-1}}$，求 $\gamma'$、品质因数 $Q=\omega_0/\gamma'$ 与 $\Delta\lambda$。

??? note "习题答案"
    **1.** 由定理 3.2，比值 $=\dfrac{1-\beta^2}{(1-\beta^2\sin^2\theta)^{3/2}}$：$\theta=90^\circ$ 时等于 $\gamma=1.25$（横向放大），$\theta=0$ 时等于 $1/\gamma^2=0.64$（纵向压低）。

    **2.** 纵向 $dp/dt=F$ 且 $dp/dt=m\gamma^3a$，故 $a=F/(m\gamma^3)$，其中 $F=dE/dx$；代入 $P=q^2\gamma^6a^2/(6\pi\varepsilon_0c^3)$，$\gamma^6$ 与 $a^2$ 中的 $\gamma^{-6}$ 相消，得 $P=q^2F^2/(6\pi\varepsilon_0m^2c^3)$。数值：$F=1.60\times10^{-10}\ \mathrm{N}$，$P\approx1.8\times10^{-13}\ \mathrm{W}$——与 $1\ \mathrm{GeV}$ 储存环的 $10^{-8}\ \mathrm{W}$ 相比可忽略。

    **3.** $\gamma'=\frac{2r_e}{3c}\omega_0^2\approx2.5\times10^{7}\ \mathrm{s^{-1}}$，$Q=\omega_0/\gamma'\approx8.0\times10^{7}$；$\Delta\lambda=\frac{4\pi}{3}r_e\approx1.2\times10^{-14}\ \mathrm{m}$（与 $\omega_0$ 无关），相对宽度 $\gamma'/\omega_0\approx1.3\times10^{-8}$。

## 相关页面

- [电磁辐射：推迟势、多极辐射与辐射反作用](radiation.md)：推迟势的宏观电流源版本、多极展开与天线，本页的并行读法。
- [狭义相对论电动力学](relativistic-ed.md)：四维势、场强张量与场的变换，定理 2.1 与 3.2 的另一条推导路线。
- [麦克斯韦方程组与电磁波](maxwell-waves.md)：波动方程与坡印廷矢量，推迟势与能流的出发点。
- [静电场](electrostatics.md)：库仑场与电势，本页所有公式在 $\beta\to0$ 时的极限。
- [原子物理](../quantum/atomic-physics.md)：能级、跃迁与谱线，自然线宽与韧致辐射的去向。
- [阻尼振动](../mechanics/oscillations.md)：阻尼振子与品质因数的唯象处理。
