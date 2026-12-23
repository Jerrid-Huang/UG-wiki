# 运动电荷的场：推迟势、辐射与辐射阻尼

静止电荷的库仑场与源同时刻，运动电荷的场却只能以光速传播：场点在 $t$ 时刻看到的是电荷在更早时刻的样子。本页先用推迟势处理这一因果延迟，再经 Lorentz 变换得到点电荷的 Liénard–Wiechert 势，并把场分成随电荷平移的速度场与向外传播的加速度场；由此推出 Larmor 公式、韧致辐射与同步辐射，最后讨论辐射带走能量所导致的辐射阻尼。这套描述解释了加速电荷为何发光，也划出经典理论的适用范围。

!!! tip "前置与后续"
    - 前置：[静电场：库仑定律、高斯定理与电势](electrostatics.md)（库仑场与电势，本页公式的静止极限）、[麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](maxwell-waves.md)（波动方程与坡印廷矢量）。
    - 后续：[原子物理](../quantum/atomic-physics.md)（谱线与自然线宽）、[小振动与简正模](../mechanics/oscillations.md)（阻尼振子）。

## 1. 推迟势：场点看到的是过去的电荷

库仑定律把源与场绑在同一时刻，但只要电荷运动，远处的场就必须晚一步才知道。波动方程把这个“晚一步”写成硬性的因果结构：对势的贡献来自源在更早时刻的取值，而不是当场时刻 $t$。

!!! abstract "定义 1.1（推迟时刻与推迟势）"
    设电荷沿 $\boldsymbol r_q(t)$ 运动、速度 $\boldsymbol v(t)=\dot{\boldsymbol r}_q(t)$，场点为 $\boldsymbol r$。**推迟时刻**（retarded time）$t_r\le t$ 由

    $$t_r+\frac{|\boldsymbol r-\boldsymbol r_q(t_r)|}{c}=t$$

    确定。记 $\boldsymbol R=\boldsymbol r-\boldsymbol r_q(t_r)$、$R=|\boldsymbol R|$、$\hat{\boldsymbol n}=\boldsymbol R/R$。对电荷密度 $\rho(\boldsymbol r',t')$ 与电流密度 $\boldsymbol j(\boldsymbol r',t')$ 的连续分布，取 $R_{\rm s}=|\boldsymbol r-\boldsymbol r'|$，**推迟势**（retarded potentials）为

    $$\varphi(\boldsymbol r,t)=\frac{1}{4\pi\varepsilon_0}\int\frac{\rho(\boldsymbol r',t-R_{\rm s}/c)}{R_{\rm s}}\,dV',\qquad \boldsymbol A(\boldsymbol r,t)=\frac{\mu_0}{4\pi}\int\frac{\boldsymbol j(\boldsymbol r',t-R_{\rm s}/c)}{R_{\rm s}}\,dV'.$$

    其中 $\varepsilon_0=8.854\times10^{-12}\ \mathrm{C^2/(N\cdot m^2)}$ 为真空电容率（vacuum permittivity），$\mu_0=4\pi\times10^{-7}\ \mathrm{H/m}$ 为真空磁导率（permeability of vacuum），$c=1/\sqrt{\mu_0\varepsilon_0}\approx2.998\times10^8\ \mathrm{m/s}$。各点取值的时刻 $t-R_{\rm s}/c$ 互不相同，正是“作用以 $c$ 传播”的定量表达。

!!! abstract "定理 1.1（推迟时刻的存在唯一性）"
    若 $\boldsymbol v(t)$ 连续且 $|\boldsymbol v(t)|<c$ 恒成立，则每个 $(\boldsymbol r,t)$ 恰有一个推迟时刻 $t_r\le t$，且

    $$\frac{\partial t_r}{\partial t}=\frac{1}{1-\boldsymbol\beta\cdot\hat{\boldsymbol n}},\qquad \boldsymbol\beta=\frac{\boldsymbol v(t_r)}{c}.$$

??? note "证明"
    **要证**：$f(s)=s+|\boldsymbol r-\boldsymbol r_q(s)|/c-t$ 在 $(-\infty,t]$ 上恰有一个零点，且 $\partial t_r/\partial t=1/(1-\boldsymbol\beta\cdot\hat{\boldsymbol n})$。

    **已知**：(1) $\boldsymbol v$ 连续且 $|\boldsymbol v|<c$；(2) 记 $\boldsymbol\beta(s)=\boldsymbol v(s)/c$、$\hat{\boldsymbol n}(s)$ 为相应方向的单位矢量，则 $dR/ds=-\boldsymbol v(s)\cdot\hat{\boldsymbol n}(s)$；(3) 定义 1.1 的推迟时刻方程。

    **第一步**（单调性）：$f'(s)=1-\boldsymbol\beta(s)\cdot\hat{\boldsymbol n}(s)\ge1-|\boldsymbol\beta(s)|>0$，故 $f$ 严格递增，零点至多一个。

    **第二步**（存在性）：$s\to-\infty$ 时 $f\to-\infty$，而 $s=t$ 时 $f(t)=R(t)/c\ge0$，由连续性知 $(-\infty,t]$ 内有零点。

    **第三步**（隐函数求导）：对 $f(t_r)=0$ 关于 $t$ 求导，得 $(1-\boldsymbol\beta\cdot\hat{\boldsymbol n})\,\partial t_r/\partial t=1$，其中 $\boldsymbol\beta=\boldsymbol v(t_r)/c$。

    **结论**：因果性不是额外假设，而是 $|\boldsymbol v|<c$ 的算术推论；当 $\boldsymbol\beta\cdot\hat{\boldsymbol n}\to1$ 时 $\partial t_r/\partial t$ 发散，那正是“电荷几乎追着自己的光跑”的奇点。 $\square$

## 2. Liénard–Wiechert 势

把点电荷的密度写成 $q\delta^3(\boldsymbol r'-\boldsymbol r_q(t'))$ 之后，连续源的体积积分塌缩成一次隐式取样。放大倍数不必靠 $\delta$ 函数硬算：在推迟时刻的瞬时静止系里电荷静止，势就是库仑势，作 Lorentz 变换即可回到实验室系。

!!! abstract "定义 2.1（Liénard–Wiechert 势）"
    对沿 $\boldsymbol r_q(t)$ 运动的点电荷 $q$，记 $\kappa=1-\boldsymbol\beta\cdot\hat{\boldsymbol n}$ 为**滞留因子**。定义 1.1 的推迟势化简为

    $$\varphi=\frac{q}{4\pi\varepsilon_0}\Big[\frac{1}{\kappa R}\Big]_{\rm ret},\qquad \boldsymbol A=\frac{\mu_0q}{4\pi}\Big[\frac{\boldsymbol v}{\kappa R}\Big]_{\rm ret},$$

    其中 $[\,\cdot\,]_{\rm ret}$ 表示括号内所有量取 $t_r$ 时刻的值。$\boldsymbol A\parallel\boldsymbol v$ 是这组势最醒目的特征。

!!! abstract "定理 2.1（滞留因子是光行距的放大率）"
    在 $t_r$ 时刻与电荷共动的瞬时静止系 $S'$ 中，记同一场点到电荷的距离为 $R'$，则 $\varphi'=q/(4\pi\varepsilon_0R')$、$\boldsymbol A'=\boldsymbol 0$。作速度为 $\boldsymbol v(t_r)$ 的 Lorentz 变换回到实验室系，即得定义 2.1，且

    $$\kappa=\frac{R'}{\gamma R},\qquad \gamma=\frac{1}{\sqrt{1-\beta^2}}.$$

??? note "推导"
    **要证**：$\varphi=\gamma\varphi'$、$\boldsymbol A=(\boldsymbol v/c^2)\varphi$，且 $\kappa=R'/(\gamma R)$。

    **已知**：(1) $(\varphi/c,\boldsymbol A)$ 构成四维矢量；(2) 变换速度为 $\boldsymbol v(t_r)$，对应 $\gamma=(1-\beta^2)^{-1/2}$；(3) 从发射到接收是类光间隔，$R'=c\,\Delta t'$、$R=c\,\Delta t$，位移 $\Delta\boldsymbol x=R\hat{\boldsymbol n}$。

    **第一步**（势的变换）：$\boldsymbol A'=\boldsymbol 0$ 给出 $\varphi=\gamma\varphi'$ 与 $\boldsymbol A=\gamma\boldsymbol v\varphi'/c^2=(\boldsymbol v/c^2)\varphi$。

    **第二步**（光行距的变换）：对类光间隔作 Lorentz 变换，得 $\Delta t'=\gamma\Delta t(1-\boldsymbol\beta\cdot\hat{\boldsymbol n})$，即 $R'=\gamma\kappa R$。

    **第三步**（合并）：$\varphi=\gamma\,q/(4\pi\varepsilon_0R')=q/(4\pi\varepsilon_0\kappa R)$。

    **结论**：滞留因子不是 $\delta$ 函数的副产品，而是“同一束光在两个参考系里走的路程不同”；势只含速度 $\boldsymbol v$ 而不含其时间导数，所以加速与否不改变势、只改变场。 $\square$

## 3. 运动电荷的电场与磁场

对势求导时分母的 $R$ 只增不减，于是场的各项按 $R^{-2}$、$R^{-1}$ 分层：只有本来就带 $\dot{\boldsymbol v}$ 的那一项能保住 $R^{-1}$，它就是能把能量送向无穷远的辐射场。记 $\boldsymbol a=\dot{\boldsymbol v}=d\boldsymbol v/dt$ 为加速度。这个分层不是数学技巧，而是“远处的场只能由源的高阶变化驱动”的物理事实。

!!! abstract "定理 3.1（速度场与加速度场）"
    在定理 1.1 的条件下，任意运动点电荷的场为

    $$\boldsymbol E=\frac{q}{4\pi\varepsilon_0}\Big[\frac{(1-\beta^2)(\hat{\boldsymbol n}-\boldsymbol\beta)}{(1-\boldsymbol\beta\cdot\hat{\boldsymbol n})^3R^2}\Big]_{\rm ret}+\frac{q}{4\pi\varepsilon_0c^2}\Big[\frac{\hat{\boldsymbol n}\times\big((\hat{\boldsymbol n}-\boldsymbol\beta)\times\dot{\boldsymbol v}\big)}{(1-\boldsymbol\beta\cdot\hat{\boldsymbol n})^3R}\Big]_{\rm ret},$$

    $$\boldsymbol B=\frac{1}{c}\hat{\boldsymbol n}\times\boldsymbol E.$$

    第一项称**速度场**（velocity field），$\propto R^{-2}$，随电荷一起平移；第二项称**加速度场**（acceleration field），$\propto R^{-1}$，独立向外传播。

??? note "推导"
    **要证**：上式两项分解成立，且两部分都满足 $\boldsymbol B=\hat{\boldsymbol n}\times\boldsymbol E/c$。

    **已知**：(1) 定义 2.1；(2) 由定义 1.1 的推迟时刻方程求导得 $\partial t_r/\partial t=1/\kappa$ 且 $\nabla t_r=-\hat{\boldsymbol n}/(c\kappa)$；(3) $\boldsymbol E=-\nabla\varphi-\partial_t\boldsymbol A$、$\boldsymbol B=\nabla\times\boldsymbol A$。

    **第一步**（推迟量求导）：$R$ 与 $\hat{\boldsymbol n}$ 都通过 $t_r$ 依赖 $(\boldsymbol r,t)$，对它们求一次导就多一个 $1/\kappa$，但不改变 $R$ 的幂次。

    **第二步**（分层）：$\boldsymbol v$ 只依赖 $t_r$，故 $\nabla\boldsymbol v$ 与 $\partial_t\boldsymbol v$ 都正比于 $\dot{\boldsymbol v}$；只有作用在 $\boldsymbol v$ 上的导数让分母少一个 $R$，其余项都留在 $R^{-2}$。

    **第三步**（合并）：把 $-\nabla\varphi-\partial_t\boldsymbol A$ 中带 $\dot{\boldsymbol v}$ 的部分相加，用 $\hat{\boldsymbol n}\times(\hat{\boldsymbol n}\times\dot{\boldsymbol v})=\hat{\boldsymbol n}(\hat{\boldsymbol n}\cdot\dot{\boldsymbol v})-\dot{\boldsymbol v}$ 整理即得加速度场；$\boldsymbol B=\hat{\boldsymbol n}\times\boldsymbol E/c$ 对两部分分别成立。

    **结论**：速度场是库仑场被 Lorentz 收缩后的样子，加速度场是同一次推导里“多出来的、管不住的那一项”；只有它给出非零的球面通量。 $\square$

!!! abstract "定理 3.2（匀速运动电荷的场）"
    若 $\dot{\boldsymbol v}=\boldsymbol 0$，改用**当下**的位矢 $\boldsymbol R_0=\boldsymbol r-\boldsymbol r_q(t)$（$R_0=|\boldsymbol R_0|$）与它同 $\boldsymbol v$ 的夹角 $\theta$ 表示，则

    $$\boldsymbol E=\frac{q(1-\beta^2)}{4\pi\varepsilon_0(1-\beta^2\sin^2\theta)^{3/2}}\frac{\boldsymbol R_0}{R_0^3},\qquad \boldsymbol B=\frac{1}{c^2}\boldsymbol v\times\boldsymbol E.$$

    场整体随电荷平移；相对同距离的库仑场，横向（$\theta=90^\circ$）被放大 $\gamma$ 倍，正前方被压低到 $1/\gamma^2$。

??? note "推导"
    **要证**：由定理 3.1 的速度场消去推迟量即得上式。

    **已知**：(1) 定理 3.1，匀速时 $\dot{\boldsymbol v}=\boldsymbol 0$ 只剩速度场；(2) $\boldsymbol R_0=\boldsymbol R-\boldsymbol\beta R$；(3) 记 $\psi$ 为 $\hat{\boldsymbol n}$ 与 $\boldsymbol v$ 的夹角，$R_0=Rs$，$s=(1-2\beta\cos\psi+\beta^2)^{1/2}$。

    **第一步**（方向）：$\hat{\boldsymbol n}-\boldsymbol\beta=\boldsymbol R_0/R$，故 $\boldsymbol E\parallel\boldsymbol R_0$——看到的方向是电荷**现在**的方向，不是推迟方向。

    **第二步**（模长）：由 $R=R_0/s$ 得 $\boldsymbol E=\dfrac{q(1-\beta^2)s^3}{4\pi\varepsilon_0(1-\beta\cos\psi)^3R_0^3}\boldsymbol R_0$。

    **第三步**（恒等式）：由 $\cos\theta=(\cos\psi-\beta)/s$ 可验证 $(1-\beta\cos\psi)^2=s^2(1-\beta^2\sin^2\theta)$，代入第二步即得。

    **结论**：匀速电荷不辐射，但场被“挤扁”：$v\to c$ 时场几乎全部集中在垂直于运动方向的薄片内。 $\square$

## 4. 加速电荷的辐射：Larmor 公式

算功率时最容易错的是时间：能流按观察者时刻 $t$ 计，而场由源的推迟时刻 $t_r$ 决定，两者相差 $dt/dt_r=1-\boldsymbol\beta\cdot\hat{\boldsymbol n}$。低速时这个差别可忽略，于是得到最常用的 Larmor 公式；保留它则得到任意速度下的角分布与总功率。以下记 $a=|\dot{\boldsymbol v}|$，$\theta$ 为 $\hat{\boldsymbol n}$ 与 $\dot{\boldsymbol v}$ 的夹角。

!!! abstract "定理 4.1（Larmor 公式）"
    在 $v\ll c$ 时，

    $$P=\frac{q^2a^2}{6\pi\varepsilon_0c^3},\qquad \frac{dP}{d\Omega}=\frac{q^2a^2\sin^2\theta}{16\pi^2\varepsilon_0c^3},$$

    其中 $P$ 为总辐射功率、$dP/d\Omega$ 为角分布。功率只与加速度的平方成正比，与速度本身无关。

??? note "证明"
    **要证**：上式由定理 3.1 的加速度场与 $\boldsymbol B=\hat{\boldsymbol n}\times\boldsymbol E/c$ 给出。

    **已知**：(1) 定理 3.1；(2) 能流密度 $S=|\boldsymbol E|^2/(\mu_0c)$，$dP/d\Omega=SR^2\,dt/dt_r$；(3) $v\ll c$ 时 $dt/dt_r\to1$，且 $|\hat{\boldsymbol n}\times(\hat{\boldsymbol n}\times\dot{\boldsymbol v})|=a\sin\theta$。

    **第一步**（远场）：$|\boldsymbol E_{\rm acc}|=qa\sin\theta/(4\pi\varepsilon_0c^2R)$，而库仑项 $\propto R^{-2}$，在大 $R$ 处可略。

    **第二步**（能流）：$S=|\boldsymbol E|^2/(\mu_0c)$，乘上 $R^2$ 得角分布 $dP/d\Omega=q^2a^2\sin^2\theta/(16\pi^2\varepsilon_0c^3)$。

    **第三步**（积分）：$\int\sin^2\theta\,d\Omega=8\pi/3$，故 $P=q^2a^2/(6\pi\varepsilon_0c^3)$。

    **结论**：静止或匀速电荷不辐射，辐射必须由加速度驱动；对电子 $q^2/(6\pi\varepsilon_0c^3)=5.71\times10^{-54}$（$P$ 以 $\mathrm{W}$、$a$ 以 $\mathrm{m/s^2}$ 计时）。 $\square$

!!! abstract "定理 4.2（任意速度的角分布与广义 Larmor 公式）"
    保留 $dt/dt_r$ 后，角分布与总功率为

    $$\frac{dP}{d\Omega}=\frac{q^2}{16\pi^2\varepsilon_0c^3}\Big[\frac{\big|\hat{\boldsymbol n}\times\big((\hat{\boldsymbol n}-\boldsymbol\beta)\times\dot{\boldsymbol v}\big)\big|^2}{(1-\boldsymbol\beta\cdot\hat{\boldsymbol n})^5}\Big]_{\rm ret},\qquad P=\frac{q^2\gamma^6}{6\pi\varepsilon_0c^3}\Big(a^2-\frac{|\boldsymbol v\times\dot{\boldsymbol v}|^2}{c^2}\Big).$$

    两特例：$\dot{\boldsymbol v}\parallel\boldsymbol v$ 时 $P=q^2\gamma^6a^2/(6\pi\varepsilon_0c^3)$；$\dot{\boldsymbol v}\perp\boldsymbol v$ 时 $P=q^2\gamma^4a^2/(6\pi\varepsilon_0c^3)$。

??? note "推导"
    **要证**：角分布积分后给出广义 Larmor 公式，两特例分别得 $\gamma^6$ 与 $\gamma^4$。

    **已知**：(1) 定理 3.1；(2) $dP/d\Omega=SR^2(1-\boldsymbol\beta\cdot\hat{\boldsymbol n})$；(3) 定积分 $\int_{-1}^{1}\frac{1-u^2}{(1-\beta u)^5}du=\frac{4}{3}\gamma^6$ 与 $\int_{-1}^{1}\frac{(1-\beta u)^2-(1-\beta^2)(1-u^2)/2}{(1-\beta u)^5}du=\frac{4}{3}\gamma^4$。

    **第一步**（平行）：$\dot{\boldsymbol v}\parallel\boldsymbol\beta$ 时 $\hat{\boldsymbol n}\times((\hat{\boldsymbol n}-\boldsymbol\beta)\times\dot{\boldsymbol v})$ 的模方为 $a^2\sin^2\theta$，取 $u=\cos\theta$ 用 (3) 的第一个积分，得 $P=\frac{q^2a^2}{16\pi^2\varepsilon_0c^3}\cdot2\pi\cdot\frac{4}{3}\gamma^6=\frac{q^2a^2\gamma^6}{6\pi\varepsilon_0c^3}$。

    **第二步**（垂直）：用 $\hat{\boldsymbol n}\times((\hat{\boldsymbol n}-\boldsymbol\beta)\times\dot{\boldsymbol v})=(\hat{\boldsymbol n}\cdot\dot{\boldsymbol v})(\hat{\boldsymbol n}-\boldsymbol\beta)-(1-\boldsymbol\beta\cdot\hat{\boldsymbol n})\dot{\boldsymbol v}$ 展开，模方为 $a^2[(1-\beta u)^2-(1-\beta^2)\sin^2\theta\cos^2\phi]$；对 $\phi$（绕 $\boldsymbol v$ 的方位角）积分后正是 (3) 的第二个积分，得 $\gamma^4$。

    **第三步**（统一）：两式都能写成 $\gamma^6\big(a^2-|\boldsymbol v\times\dot{\boldsymbol v}|^2/c^2\big)$——平行时叉积为零；垂直时 $a^2(1-\beta^2)=a^2/\gamma^2$ 把 $\gamma^6$ 削成 $\gamma^4$。

    **结论**：分母的 $(1-\boldsymbol\beta\cdot\hat{\boldsymbol n})^{-5}$ 把辐射压进张角 $\sim1/\gamma$ 的前向锥；因此同样大小的 $a$，直线加速比圆周运动多辐射 $\gamma^2$ 倍。 $\square$

## 5. 韧致辐射与同步辐射

碰撞减速产生的**韧致辐射**（bremsstrahlung）与高速圆周运动产生的**同步辐射**（synchrotron radiation），分别落在定理 4.2 的两个特例上。两者的谱形都只由加速过程的时宽决定，于是两个看起来不相干的现象共用同一套语言。

!!! abstract "定理 5.1（韧致辐射：平顶谱与截止）"
    低速电荷在时宽 $\tau$ 内速度改变 $\Delta\boldsymbol v$，辐射总能量记为 $W$，按正频率计的谱能密度为

    $$\frac{dW}{d\omega}\simeq\frac{q^2|\Delta\boldsymbol v|^2}{6\pi^2\varepsilon_0c^3}\quad(\omega\tau\ll1),\qquad \frac{dW}{d\omega}\simeq0\quad(\omega\tau\gg1).$$

    谱形是“平顶 + 在 $\omega\sim1/\tau$ 处陡降”的连续谱。

??? note "推导"
    **要证**：$dW/d\omega$ 在 $\omega\tau\ll1$ 时为常数 $q^2|\Delta\boldsymbol v|^2/(6\pi^2\varepsilon_0c^3)$，在 $\omega\tau\gg1$ 时趋于零。

    **已知**：(1) 定理 4.1；(2) 傅里叶变换 $\tilde{\boldsymbol a}(\omega)=\int\boldsymbol a(t)e^{i\omega t}dt$ 与 Parseval 关系 $\int|\boldsymbol a|^2dt=\frac{1}{2\pi}\int|\tilde{\boldsymbol a}|^2d\omega$；(3) $\omega\tau\ll1$ 时 $\tilde{\boldsymbol a}(\omega)\approx\Delta\boldsymbol v$，$\omega\tau\gg1$ 时 $\tilde{\boldsymbol a}$ 迅速衰减。

    **第一步**（总能量）：$W=\frac{q^2}{6\pi\varepsilon_0c^3}\int a^2dt=\frac{q^2}{12\pi^2\varepsilon_0c^3}\int|\tilde{\boldsymbol a}|^2d\omega$。

    **第二步**（折到正频率）：双边积分折到 $\omega>0$ 要乘 2，得 $\dfrac{dW}{d\omega}=\dfrac{q^2|\tilde{\boldsymbol a}(\omega)|^2}{6\pi^2\varepsilon_0c^3}$。

    **第三步**（谱形）：由 (3)，$\omega\tau\ll1$ 时 $\tilde{\boldsymbol a}\approx\Delta\boldsymbol v$ 与频率无关（平顶），$\omega\tau\gg1$ 时相因子振荡使积分抵消（截止）。

    **结论**：平顶高度只由 $\Delta\boldsymbol v$ 定、宽度只由 $\tau$ 定，总辐射 $\sim\frac{q^2}{6\pi\varepsilon_0c^3}\frac{|\Delta\boldsymbol v|^2}{\tau}$，与 Larmor 的估计同量级；$1/\tau$ 以上经典描述失效，真正的截止由 $\hbar\omega\le E_{\rm kin}$（电荷动能）给出。 $\square$

同步辐射是另一支：$\dot{\boldsymbol v}\perp\boldsymbol v$，辐射锥每转一圈扫过观察者一次，观察到的脉冲时宽被压缩到

$$\Delta t_{\rm obs}\sim\frac{R_{\rm orb}}{\gamma^3c},$$

因为电荷走过 $2R_{\rm orb}/\gamma$ 的弧用去 $2R_{\rm orb}/(\gamma c)$，辐射到达的时间差再乘一次 $1-\beta\simeq1/(2\gamma^2)$。对半径 $R_{\rm orb}$、$\gamma\gg1$ 的圆轨道，把定理 4.2 的垂直特例 $P=q^2\gamma^4a^2/(6\pi\varepsilon_0c^3)$ 与 $a\simeq c^2/R_{\rm orb}$ 代入，得

$$P\simeq\frac{q^2c\gamma^4}{6\pi\varepsilon_0R_{\rm orb}^2},\qquad \Delta E=P\frac{2\pi R_{\rm orb}}{c}=\frac{q^2\gamma^4}{3\varepsilon_0R_{\rm orb}},\qquad \hbar\omega_c\simeq\frac{3}{2}\frac{\hbar c\gamma^3}{R_{\rm orb}},$$

其中 $\omega_c$ 为谱的高频转折（量级由 $1/\Delta t_{\rm obs}$ 给出，$3/2$ 来自谱形积分）。$\Delta E$ 是每圈损失的能量，它按 $\gamma^4$ 增长而总能量按 $\gamma$ 增长，故损失占比按 $\gamma^3$ 增长。

## 6. 辐射阻尼

辐射带走能量与动量，这份亏空最终由驱动电荷的外场补上，于是在电荷自己身上必须出现一个反作用力。它不能是正比于 $\boldsymbol v$ 的阻力：阻力对匀速运动也耗散能量，而辐射功率 $\propto a^2$、与速度无关。这个反作用力称为**辐射反作用**（radiation reaction）。

!!! abstract "定理 6.1（Abraham–Lorentz 力的周期平均）"
    对准周期运动（周期 $T$），若辐射反作用力具有 $\boldsymbol F_{\rm rad}=\alpha\dot{\boldsymbol a}$ 的形式，则能量守恒要求

    $$\boldsymbol F_{\rm rad}=\alpha\dot{\boldsymbol a},\qquad \alpha=\frac{q^2}{6\pi\varepsilon_0c^3}=\frac{2r_e m}{3c},\qquad \int_0^{T}\boldsymbol F_{\rm rad}\cdot\boldsymbol v\,dt=-\int_0^{T}P\,dt.$$

    这是 **Abraham–Lorentz 力**（Abraham–Lorentz force）的周期平均形式，其中 $m$ 为电荷质量，$r_e=q^2/(4\pi\varepsilon_0mc^2)=2.82\times10^{-15}\ \mathrm{m}$ 为经典电子半径（classical electron radius），$\tau_0=2r_e/(3c)\approx6.3\times10^{-24}\ \mathrm{s}$ 是反作用与惯性同等重要的时间尺度。该式只代表一个周期内的平均效应。

??? note "证明"
    **要证**：$\alpha=q^2/(6\pi\varepsilon_0c^3)$ 是唯一可能的值。

    **已知**：(1) 定理 4.1 的 $P=q^2a^2/(6\pi\varepsilon_0c^3)$；(2) 准周期运动使 $t=0$ 与 $t=T$ 的 $\boldsymbol v$、$\boldsymbol a$ 相同；(3) $\dot{\boldsymbol v}=\boldsymbol a$。

    **第一步**（分部积分）：$\int_0^{T}\alpha\dot{\boldsymbol a}\cdot\boldsymbol v\,dt=\alpha[\boldsymbol a\cdot\boldsymbol v]_0^{T}-\alpha\int_0^{T}a^2dt=-\alpha\int_0^{T}a^2dt$，边界项由 (2) 消失。

    **第二步**（匹配系数）：要求它等于 $-\frac{q^2}{6\pi\varepsilon_0c^3}\int_0^{T}a^2dt$，比较 $\int a^2dt$ 的系数即得 $\alpha$。

    **结论**：反作用力被能量守恒唯一确定，没有自由参数。 $\square$

把该力并入运动方程，并在弱阻尼近似 $\gamma'\ll\omega_0$ 下把 $\dot{\boldsymbol a}$ 中的 $d^3x/dt^3$ 用 $-\omega_0^2\,dx/dt$ 替换，位移 $x$ 满足

$$\ddot x+\gamma'\dot x+\omega_0^2x=0,\qquad \gamma'=\frac{q^2\omega_0^2}{6\pi\varepsilon_0mc^3}=\frac{2r_e}{3c}\omega_0^2.$$

于是振幅按 $e^{-\gamma't/2}$ 衰减，寿命为 $1/\gamma'$，谱线展宽为自然线宽（natural linewidth）$\Delta\omega=\gamma'$，相对宽度

$$\frac{\Delta\omega}{\omega_0}=\frac{2r_e\omega_0}{3c}=\frac{4\pi}{3}\frac{r_e}{\lambda},\qquad \lambda=\frac{2\pi c}{\omega_0}.$$

这个比值就是经典理论的适用判据：$\gamma'\ll\omega_0$ 等价于 $r_e\ll\lambda$，即“把电子当成点、把辐射当成微扰”要求 $\lambda\gg r_e$。注意 $\Delta\lambda=\lambda(\Delta\omega/\omega_0)=(4\pi/3)r_e\approx1.2\times10^{-14}\ \mathrm{m}$ 与频率无关。

## 例题

!!! example "例 1.1（同步辐射：功率、每圈损失与谱峰）"
    电子（$m_ec^2=0.511\ \mathrm{MeV}$）在 $R_{\rm orb}=5.0\ \mathrm{m}$ 的储存环中以 $E=1.0\ \mathrm{GeV}$ 运行（$\beta\simeq1$）。求 $\gamma$、辐射功率、每圈损失的能量及其占能量的比例，以及谱的高频转折 $\hbar\omega_c$。

??? note "解答"
    **第一步**（$\gamma$）：由 $m_ec^2=0.511\ \mathrm{MeV}$ 得 $\gamma=1.0\times10^{3}/0.511\approx1.96\times10^{3}$，$\gamma^4\approx1.47\times10^{13}$。

    **第二步**（功率）：$a=c^2/R_{\rm orb}=1.80\times10^{16}\ \mathrm{m/s^2}$，故 $P=\frac{q^2\gamma^4a^2}{6\pi\varepsilon_0c^3}=5.71\times10^{-54}\times1.47\times10^{13}\times3.24\times10^{32}\approx2.7\times10^{-8}\ \mathrm{W}$；用 $P=\frac{q^2c\gamma^4}{6\pi\varepsilon_0R_{\rm orb}^2}$ 结果相同。

    **第三步**（每圈）：$T=2\pi R_{\rm orb}/c\approx1.05\times10^{-7}\ \mathrm{s}$，$\Delta E=PT\approx2.8\times10^{-15}\ \mathrm{J}\approx17.7\ \mathrm{keV}$，与 $\frac{q^2\gamma^4}{3\varepsilon_0R_{\rm orb}}$ 一致。

    **第四步**（占比与谱峰）：$\Delta E/E\approx1.8\times10^{-5}$；因 $\Delta E\propto\gamma^4$、$E\propto\gamma$，比例为 $\gamma^3$ 增长。$\hbar\omega_c\simeq\frac{3}{2}\frac{\hbar c\gamma^3}{R_{\rm orb}}\approx4.4\times10^{2}\ \mathrm{eV}$。 $\square$

!!! example "例 1.2（韧致辐射：平顶在哪里结束）"
    电子经 $U=40\ \mathrm{kV}$ 加速后打在靶上受阻。用定理 5.1 说明连续谱在软 X 射线区是平顶，并估计经典平顶的终点与实验上的截止波长。

??? note "解答"
    **第一步**（时宽）：按非相对论估计 $v=\sqrt{2eU/m_e}\approx1.2\times10^{8}\ \mathrm{m/s}$（$e=1.60\times10^{-19}\ \mathrm{C}$、$m_e=9.11\times10^{-31}\ \mathrm{kg}$）；受阻过程的时间尺度约为原子尺度除以 $v$，取 $5.3\times10^{-11}\ \mathrm{m}$ 得 $\tau\sim(5.3\times10^{-11})/v\approx4.5\times10^{-19}\ \mathrm{s}$。

    **第二步**（经典平顶）：$1/\tau\approx2.2\times10^{18}\ \mathrm{s^{-1}}$，对应 $\hbar/\tau\approx1.5\ \mathrm{keV}$、$\lambda\approx0.84\ \mathrm{nm}$；故 $\lambda\gtrsim1\ \mathrm{nm}$ 的软 X 射线区近似平顶，与 $dW/d\omega$ 在低频为常数相符。

    **第三步**（量子截止）：经典谱没有上限，但单个电子只有动能 $eU$，故 $\hbar\omega\le eU$，即

    $$\lambda\ge\lambda_{\min}=\frac{hc}{eU}\approx\frac{1.24\times10^{3}\ \mathrm{eV\cdot nm}}{4.0\times10^{4}\ \mathrm{eV}}\approx3.1\times10^{-11}\ \mathrm{m}=31\ \mathrm{pm}.$$

    **第四步**（校核）：实验连续谱确实延伸到 $\sim31\ \mathrm{pm}$，远超经典平顶的终点；硬光子对应电子一次交出大部分动能、轨迹被彻底改写的情形。$U=50\ \mathrm{kV}$ 时 $\lambda_{\min}\approx25\ \mathrm{pm}$，与 $1/U$ 的反比一致，且只依赖电压、不依赖靶材。 $\square$

## 习题

1. 匀速运动电荷的场：取 $\beta=0.6$，求 $\theta=90^\circ$ 与 $\theta=0$ 方向上 $|\boldsymbol E|$ 与同距离库仑场之比。
2. 经典振子 $\omega_0=2.0\times10^{15}\ \mathrm{s^{-1}}$，求 $\gamma'$、品质因数 $Q=\omega_0/\gamma'$ 与 $\Delta\lambda$。

??? note "习题答案"
    **1.** 由定理 3.2，比值 $=\dfrac{1-\beta^2}{(1-\beta^2\sin^2\theta)^{3/2}}$：$\theta=90^\circ$ 时等于 $\gamma=1.25$（横向放大），$\theta=0$ 时等于 $1/\gamma^2=0.64$（纵向压低）。

    **2.** $\gamma'=\frac{2r_e}{3c}\omega_0^2\approx2.5\times10^{7}\ \mathrm{s^{-1}}$，$Q=\omega_0/\gamma'\approx8.0\times10^{7}$；$\Delta\lambda=\frac{4\pi}{3}r_e\approx1.2\times10^{-14}\ \mathrm{m}$，相对宽度 $\gamma'/\omega_0\approx1.3\times10^{-8}$。

## 相关页面

- [静电场：库仑定律、高斯定理与电势](electrostatics.md)：库仑场与电势，本页公式在 $\beta\to0$ 时的极限。
- [电磁辐射：推迟势、多极辐射与辐射反作用](radiation.md)：宏观电流源的推迟势与多极辐射，以及辐射反作用的普遍讨论。
- [狭义相对论电动力学](relativistic-ed.md)：四维势与场强张量，定理 2.1 与 3.2 的另一条推导路线。
