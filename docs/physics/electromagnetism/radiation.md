# 电磁辐射：推迟势、多极辐射与辐射反作用

静电场的库仑定律与稳恒磁场的毕奥–萨伐尔定律都把源与场写在同一时刻，但电磁作用只能以光速 $c$ 传播：源的变化要等光走过源到场点的距离，才被远处的场点感知。本页先把这句话写成推迟势，在源尺度远小于波长的条件下按多极展开，得到电偶极、磁偶极与电四极辐射；再讨论辐射反作用与半波振子。单个运动电荷的 Liénard–Wiechert 势、加速度场与辐射谱在后续页展开。

!!! tip "前置与后续"
    - 前置：[麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](maxwell-waves.md)（波动方程与坡印廷矢量）；[多极展开、电介质与宏观电磁场](multipoles-dielectrics.md)（静态多极矩与展开）
    - 后续：[运动电荷的场：推迟势、辐射与辐射阻尼](moving-charges-fields.md)（单电荷的 Liénard–Wiechert 势与辐射谱）；[狭义相对论电动力学](relativistic-ed.md)（四维势与场的变换）

## 1. 推迟势：场的因果性

库仑定律与毕奥–萨伐尔定律的静态形式对应源不随时间变化的情形；源一旦加速，场点今天看到的只能是它过去的样子。本节在 Lorenz 规范下把势化为独立波动方程并写出推迟解；静态极限与 Poisson 方程见 [静电场：库仑定律、高斯定理与电势](electrostatics.md)。全页取 $\varepsilon_0=8.854\times10^{-12}\ \mathrm{C^2/(N\cdot m^2)}$、$\mu_0=4\pi\times10^{-7}\ \mathrm{H/m}$、$c=1/\sqrt{\mu_0\varepsilon_0}\approx2.998\times10^8\ \mathrm{m/s}$。

!!! abstract "定义 1.1（Lorenz 规范）"
    引入矢势（vector potential）$\boldsymbol A$ 与标势（scalar potential）$\varphi$，使

    $$\boldsymbol B=\nabla\times\boldsymbol A,\qquad \boldsymbol E=-\nabla\varphi-\frac{\partial\boldsymbol A}{\partial t}.$$

    附加条件

    $$\nabla\cdot\boldsymbol A+\frac{1}{c^2}\frac{\partial\varphi}{\partial t}=0$$

    称为 Lorenz 规范（Lorenz gauge）。

!!! abstract "定理 1.1（推迟势）"
    在 Lorenz 规范下，电荷体密度 $\rho$ 与电流密度 $\boldsymbol j$ 产生的势满足

    $$\Box\varphi=-\frac{\rho}{\varepsilon_0},\qquad \Box\boldsymbol A=-\mu_0\boldsymbol j,\qquad \Box=\nabla^2-\frac{1}{c^2}\frac{\partial^2}{\partial t^2}.$$

    对定域源，取场点 $\boldsymbol r$、源点 $\boldsymbol r'$，记 $\boldsymbol R=\boldsymbol r-\boldsymbol r'$、$R=|\boldsymbol R|$、$\hat{\boldsymbol R}=\boldsymbol R/R$，推迟时刻 $t_r=t-R/c$（积分内随 $\boldsymbol r'$ 变化）。其解为

    $$\varphi(\boldsymbol r,t)=\frac{1}{4\pi\varepsilon_0}\int\frac{\rho(\boldsymbol r',t_r)}{R}\,dV',\qquad \boldsymbol A(\boldsymbol r,t)=\frac{\mu_0}{4\pi}\int\frac{\boldsymbol j(\boldsymbol r',t_r)}{R}\,dV',$$

    称为**推迟势**（retarded potentials）。

??? note "证明"
    **要证**：势满足上述两个波动方程与 Lorenz 条件，且推迟势给出它们的解。

    **已知**：(1) 高斯定理与安培-麦克斯韦定律（[麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](maxwell-waves.md)）：$\nabla\cdot\boldsymbol E=\rho/\varepsilon_0$、$\nabla\times\boldsymbol B=\mu_0\boldsymbol j+c^{-2}\partial_t\boldsymbol E$；(2) 定义 1.1 的 $\boldsymbol E,\boldsymbol B$ 与规范条件，$c^{-2}=\mu_0\varepsilon_0$；(3) $\nabla^2(1/R)=-4\pi\delta^3(\boldsymbol r-\boldsymbol r')$，对 $f=f(t-R/c)$ 有 $\nabla f=-\dot f\hat{\boldsymbol R}/c$、$\nabla^2f=\ddot f/c^2-2\dot f/(cR)$（$\dot f$ 表示对 $t$ 求导）；(4) 连续性方程 $\partial_t\rho+\nabla\cdot\boldsymbol j=0$，源在久远过去静止。

    **第一步**（势方程）：把 $\boldsymbol E=-\nabla\varphi-\partial_t\boldsymbol A$ 代入高斯定理，得 $\nabla^2\varphi+\partial_t(\nabla\cdot\boldsymbol A)=-\rho/\varepsilon_0$，用规范条件消去 $\partial_t\nabla\cdot\boldsymbol A$ 得 $\Box\varphi=-\rho/\varepsilon_0$；把 $\boldsymbol B=\nabla\times\boldsymbol A$、$\boldsymbol E$ 代入安培-麦克斯韦定律，得 $\nabla(\nabla\cdot\boldsymbol A)-\nabla^2\boldsymbol A=\mu_0\boldsymbol j-c^{-2}\nabla\partial_t\varphi-c^{-2}\partial_t^2\boldsymbol A$，移项并用规范条件得 $\Box\boldsymbol A=-\mu_0\boldsymbol j$。

    **第二步**（推迟解）：令 $g=\frac1{4\pi}\int\frac fR dV'$。由乘积法则 $\nabla^2(f/R)=\frac1R\nabla^2f+f\nabla^2(1/R)+2\nabla(1/R)\cdot\nabla f$，代入已知得 $\nabla^2(f/R)=\ddot f/(c^2R)-4\pi f\delta^3$，故 $\Box(f/R)=-4\pi f\delta^3$，对 $\boldsymbol r'$ 积分得 $\Box g=-f$；取 $f=\rho/\varepsilon_0$ 得 $\varphi$，取 $f=\mu_0j_i$ 逐分量得 $\boldsymbol A$。

    **第三步**（Lorenz 条件）：令 $L=\nabla\cdot\boldsymbol A+c^{-2}\partial_t\varphi$，由第一步的方程与连续性方程得 $\Box L=-\mu_0(\nabla\cdot\boldsymbol j+\partial_t\rho)=0$；源在久远过去静止时 $L$ 及 $\partial_tL$ 为零，齐次波动方程给出 $L=0$。

    **结论**：推迟势满足两个波动方程与 Lorenz 条件，把“源的变化以速度 $c$ 向外传播”写进了积分核。$\square$

## 2. 电偶极辐射

当源尺度 $d$ 远小于波长 $\lambda$、场点到源的距离 $r$ 又远大于 $\lambda$ 时，源内各点到场点的推迟差远小于一个周期，整个源“同相”发声；总电荷守恒使单极项不辐射，最低阶由变化的电偶极矩决定。

!!! abstract "定义 2.1（电偶极矩与偶极近似）"
    对总电荷为零的定域电荷分布 $\rho(\boldsymbol r',t)$ 定义**电偶极矩**（electric dipole moment）

    $$\boldsymbol p(t)=\int_V\rho(\boldsymbol r',t)\boldsymbol r'\,dV',$$

    单位为 $\mathrm{C\cdot m}$。记 $k=\omega/c=2\pi/\lambda$（$\omega$ 为角频率），当源尺度 $d\ll\lambda$、场点满足 $kr\gg1$（即 $r\gg\lambda$）时，称处于**偶极近似**（dipole approximation）的**辐射区**（radiation zone）；取场点方向 $\hat{\boldsymbol r}=\boldsymbol r/r$。

!!! abstract "定理 2.1（电偶极辐射的场与功率）"
    在定义 2.1 的偶极近似与辐射区，记 $t_r=t-r/c$，保留 $1/r$ 项得

    $$\boldsymbol A=\frac{\mu_0}{4\pi r}\dot{\boldsymbol p}(t_r),\qquad \boldsymbol B=\frac{\mu_0}{4\pi cr}\ddot{\boldsymbol p}(t_r)\times\hat{\boldsymbol r},\qquad \boldsymbol E=c\boldsymbol B\times\hat{\boldsymbol r}.$$

    设 $\theta$ 为 $\ddot{\boldsymbol p}$ 与 $\hat{\boldsymbol r}$ 的夹角，则瞬时能流角分布与总功率为

    $$\frac{dP}{d\Omega}=\frac{\mu_0\ddot p^2}{16\pi^2c}\sin^2\theta,\qquad P=\frac{\mu_0\ddot p^2}{6\pi c}.$$

    角分布在赤道 $\theta=\pi/2$ 最强、沿 $\ddot{\boldsymbol p}$ 为零；对简谐 $p=p_0\cos\omega t$，$\langle P\rangle=\mu_0\omega^4p_0^2/(12\pi c)$。

??? note "证明"
    **要证**：由推迟势得到上述 $\boldsymbol A,\boldsymbol B,\boldsymbol E$ 与角分布、总功率。

    **已知**：(1) 推迟势（定理 1.1）；(2) $R\approx r-\hat{\boldsymbol r}\cdot\boldsymbol r'$、$1/R\approx1/r$（$d\ll r$）；(3) 连续性方程给出 $\int_V\boldsymbol j\,dV'=\dot{\boldsymbol p}$；(4) $\int\sin^2\theta\,d\Omega=8\pi/3$；(5) 远区 $\boldsymbol E=-\partial_t\boldsymbol A_\perp$（$\boldsymbol A_\perp$ 为矢势垂直于 $\hat{\boldsymbol r}$ 的分量）、$\boldsymbol B=\frac1c\hat{\boldsymbol r}\times\boldsymbol E$。

    **第一步**（矢势）：$\boldsymbol A\approx\frac{\mu_0}{4\pi r}\int_V\boldsymbol j\,dV'=\frac{\mu_0}{4\pi r}\dot{\boldsymbol p}(t_r)$；下一阶相对量级 $d/\lambda$，偶极近似下丢弃。

    **第二步**（辐射场）：$\nabla\varphi$ 的 $1/r$ 项沿 $\hat{\boldsymbol r}$，横向 $1/r$ 场全来自 $-\partial_t\boldsymbol A_\perp$，故 $\boldsymbol E=-\frac{\mu_0}{4\pi r}[\ddot{\boldsymbol p}-(\ddot{\boldsymbol p}\cdot\hat{\boldsymbol r})\hat{\boldsymbol r}]=\frac{\mu_0}{4\pi r}(\ddot{\boldsymbol p}\times\hat{\boldsymbol r})\times\hat{\boldsymbol r}$，从而 $\boldsymbol B=\frac{\mu_0}{4\pi cr}\ddot{\boldsymbol p}\times\hat{\boldsymbol r}$ 且 $\boldsymbol E=c\boldsymbol B\times\hat{\boldsymbol r}$。

    **第三步**（能流）：$|\boldsymbol E|=\frac{\mu_0|\ddot{\boldsymbol p}|\sin\theta}{4\pi r}$，能流密度（坡印廷矢量，Poynting vector）大小 $S=|\boldsymbol E|^2/(\mu_0c)$；乘 $r^2$ 得 $dP/d\Omega$。

    **第四步**（总功率）：由 (4) 得 $P=\frac{\mu_0\ddot p^2}{16\pi^2c}\cdot\frac{8\pi}{3}=\frac{\mu_0\ddot p^2}{6\pi c}$。

    **结论**：辐射场只由 $\ddot{\boldsymbol p}(t_r)$ 决定，角分布 $\sin^2\theta$，功率与观测方向无关。$\square$

## 3. 磁偶极与电四极辐射

若电偶极矩不变或被禁戒（例如闭合回路中的电流、对称的电荷振动），偶极项不辐射，下一阶 $d/\lambda$ 的项成为主导。按 $\boldsymbol r'$ 一次项的对称性，它分成反对称的磁偶极与对称无迹的电四极；两者的功率都比电偶极弱 $(kd)^2$ 量级。稳恒电流的磁场与磁偶极矩的图像见 [稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)。

!!! abstract "定义 3.1（磁偶极矩与电四极矩）"
    **磁偶极矩**（magnetic dipole moment）与**电四极矩**（electric quadrupole moment）定义为

    $$\boldsymbol m(t)=\frac12\int_V\boldsymbol r'\times\boldsymbol j(\boldsymbol r',t)\,dV',\qquad D_{ij}(t)=\int_V\rho(\boldsymbol r',t)\big(3x'_ix'_j-r'^2\delta_{ij}\big)dV',$$

    其中 $x'_i$ 为 $\boldsymbol r'$ 的分量、$r'^2=\boldsymbol r'\cdot\boldsymbol r'$、$\delta_{ij}$ 为 Kronecker 符号；以下重复指标按 Einstein 约定求和。$\boldsymbol m$ 的单位为 $\mathrm{A\cdot m^2}$，$D_{ij}$ 的单位为 $\mathrm{C\cdot m^2}$；$D_{ij}$ 无迹，当总电荷与总电偶极矩为零时，该四极矩与原点选择无关。

!!! abstract "定理 3.1（磁偶极辐射）"
    在偶极近似与辐射区，

    $$P_m=\frac{\mu_0\ddot{\boldsymbol m}^2}{6\pi c^3},\qquad \frac{dP_m}{d\Omega}=\frac{\mu_0|\ddot{\boldsymbol m}\times\hat{\boldsymbol r}|^2}{16\pi^2c^3}.$$

    角分布与电偶极同形，极角换成 $\ddot{\boldsymbol m}$ 与 $\hat{\boldsymbol r}$ 的夹角 $\Theta$。

??? note "证明"
    **要证**：上述磁偶极功率与角分布。

    **已知**：(1) 推迟势（定理 1.1）展开到 $\boldsymbol r'$ 的一阶，反对称部分给出 $\boldsymbol A_m=\frac{\mu_0}{4\pi cr}\dot{\boldsymbol m}(t_r)\times\hat{\boldsymbol r}$；(2) 电偶极的场与功率（定理 2.1）。

    **第一步**（对照）：$\boldsymbol A_m$ 比电偶极的 $\boldsymbol A_e=\frac{\mu_0}{4\pi r}\dot{\boldsymbol p}$ 多一个 $1/c$，并把 $\dot{\boldsymbol p}$ 换成 $\dot{\boldsymbol m}\times\hat{\boldsymbol r}$；后者已垂直于 $\hat{\boldsymbol r}$。

    **第二步**（场与功率）：$|\boldsymbol E_m|=\frac{\mu_0|\ddot{\boldsymbol m}|\sin\Theta}{4\pi cr}$；代入 $S=|\boldsymbol E|^2/(\mu_0c)$ 并乘 $r^2$ 得 $dP_m/d\Omega$，再对立体角积分得 $P_m$。

    **结论**：磁偶极角分布与电偶极同形；因 $|\boldsymbol m|\sim p d\omega=kdc\,p$，同尺度时功率弱 $(kd)^2$ 量级。$\square$

!!! abstract "定理 3.2（电四极辐射）"
    在偶极近似与辐射区，电四极辐射的总功率为

    $$P_Q=\frac{\mu_0}{720\pi c^3}\sum_{i,j}\big(\dddot D_{ij}\big)^2,$$

    与同尺度电偶极相比抑制 $(kd)^2$ 量级。

??? note "证明"
    **要证**：上式给出的总功率。

    **已知**：(1) 推迟势（定理 1.1）展开的一阶对称无迹部分为 $\boldsymbol A_Q=\frac{\mu_0}{24\pi cr}\ddot D_{ij}\hat r_j$（迹项是纵向场，不贡献 $1/r$ 横场）；(2) $D_{ij}$ 对称无迹；(3) 记 $n_i$ 为 $\hat{\boldsymbol r}$ 的分量，$\int n_in_j\,d\Omega=\frac{4\pi}{3}\delta_{ij}$、$\int n_in_jn_kn_l\,d\Omega=\frac{4\pi}{15}(\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})$；(4) $P=\frac1{\mu_0c}\int|\partial_t\boldsymbol A_\perp|^2r^2\,d\Omega$（$\boldsymbol A_\perp$ 为矢势的横向分量）。

    **第一步**（横向场）：记 $Q_{ij}=\dddot D_{ij}$，则 $\partial_t\boldsymbol A_Q=\frac{\mu_0}{24\pi cr}Q_{ij}\hat r_j$，故 $|\partial_t\boldsymbol A_{Q\perp}|^2=\big(\frac{\mu_0}{24\pi cr}\big)^2\big[|Q\hat{\boldsymbol r}|^2-(\hat{\boldsymbol r}\cdot Q\hat{\boldsymbol r})^2\big]$。

    **第二步**（角度积分）：$\int|Q\hat{\boldsymbol r}|^2d\Omega=\frac{4\pi}{3}\sum Q_{ij}^2$，$\int(\hat{\boldsymbol r}\cdot Q\hat{\boldsymbol r})^2d\Omega=\frac{8\pi}{15}\sum Q_{ij}^2$，两者之差为 $\frac{4\pi}{5}\sum Q_{ij}^2$。

    **第三步**（合并）：$P_Q=\frac1{\mu_0c}\big(\frac{\mu_0}{24\pi c}\big)^2\frac{4\pi}{5}\sum Q_{ij}^2=\frac{\mu_0}{720\pi c^3}\sum Q_{ij}^2$。

    **结论**：四极功率由 $\dddot D$ 的平方和给出，比电偶极弱 $(kd)^2$ 量级。$\square$

## 4. 辐射反作用与 Abraham–Lorentz 力

辐射带走能量与动量，这份亏空要由推动电荷的外力补上，因此电荷必受到一个额外的自作用力。它不能是正比于速度的阻力：阻力对匀速运动也耗散能量，而辐射功率与加速度平方成正比、与速度无关；与此相容且周期平均下精确守恒的，只能是正比于加速度时间导数的力。

!!! abstract "定义 4.1（Abraham–Lorentz 力与特征时间）"
    在 $v\ll c$ 时，电荷 $q$（质量 $m$、速度 $\boldsymbol v$、加速度 $\boldsymbol a=\dot{\boldsymbol v}$）的辐射反作用（radiation reaction）力为

    $$\boldsymbol F_{\rm rad}=\frac{\mu_0q^2}{6\pi c}\dot{\boldsymbol a}=\frac{q^2}{6\pi\varepsilon_0c^3}\dot{\boldsymbol a},\qquad \tau=\frac{\mu_0q^2}{6\pi mc}\approx6.3\times10^{-24}\ \mathrm{s}\ (\text{电子}),$$

    称 **Abraham–Lorentz 力**（Abraham–Lorentz force）；$\tau$ 是反作用与惯性可比的时间尺度。

!!! abstract "定理 4.1（反作用力由能量守恒确定）"
    设 $\boldsymbol F_{\rm rad}=\lambda\dot{\boldsymbol a}$。对（准）周期运动（周期 $T$，$t=0$ 与 $t=T$ 的 $\boldsymbol v$、$\boldsymbol a$ 相同），恒有 $\int_0^T\boldsymbol F_{\rm rad}\cdot\boldsymbol v\,dt=-\int_0^TP\,dt$ 当且仅当 $\lambda=\mu_0q^2/(6\pi c)$，其中 $P$ 为定理 2.1 在 $\ddot{\boldsymbol p}=q\boldsymbol a$ 时的电偶极功率。

??? note "证明"
    **要证**：$\lambda$ 被唯一确定为 $\mu_0q^2/(6\pi c)$。

    **已知**：(1) 定理 2.1 取 $\ddot{\boldsymbol p}=q\boldsymbol a$ 得 $P=\mu_0q^2a^2/(6\pi c)$；(2) 周期性使 $[\boldsymbol a\cdot\boldsymbol v]_0^T=0$；(3) $\dot{\boldsymbol v}=\boldsymbol a$。

    **第一步**（分部积分）：$\int_0^T\lambda\dot{\boldsymbol a}\cdot\boldsymbol v\,dt=\lambda[\boldsymbol a\cdot\boldsymbol v]_0^T-\lambda\int_0^Ta^2dt=-\lambda\int_0^Ta^2dt$。

    **第二步**（匹配系数）：要求它等于 $-\frac{\mu_0q^2}{6\pi c}\int_0^Ta^2dt$，比较 $\int_0^Ta^2dt$ 的系数即得 $\lambda=\mu_0q^2/(6\pi c)$。

    **结论**：反作用力被能量守恒唯一确定，没有自由参数。$\square$

把该力并入运动方程得 $m\boldsymbol a=\boldsymbol F_{\rm ext}+m\tau\dot{\boldsymbol a}$（$\boldsymbol F_{\rm ext}$ 为外力）。$F_{\rm ext}=0$ 时 $\boldsymbol a(t)=\boldsymbol a(0)e^{t/\tau}$：除 $\boldsymbol a\equiv0$ 外解都指数发散，因为方程缺少“加速度只由过去决定”的机制。实用上只取不发散的那支（等价于把 $\dot{\boldsymbol a}$ 当作 $\tau$ 阶小量作微扰），故 Abraham–Lorentz 方程是 $t\gg\tau$ 的有效方程；$t\sim\tau\sim10^{-24}\ \mathrm{s}$ 的动力学必须交给量子理论。

## 5. 半波振子与天线增益

天线把导行波变成自由空间波；馈线中的导行波与模式见 [波导与谐振腔](waveguides.md)。导线长度与波长可比时，线上形成驻波：端点电流为零、中心馈电处最大；取振子长 $l=\lambda/2$ 时（**半波振子**，half-wave dipole）电流分布为半个余弦，方向图只有一个主瓣，辐射电阻约 $73\ \Omega$。以下写复振幅，采用时间因子 $e^{j\omega t}$（$j$ 为虚数单位），公式中略去该因子。

!!! abstract "定义 5.1（方向性系数、辐射电阻与增益）"
    设 $S(r,\theta,\phi)$ 为球坐标 $(r,\theta,\phi)$ 下的远区时间平均能流密度，$P_{\rm rad}$ 为总辐射功率，$I_0$ 为馈电点电流振幅，则

    $$D(\theta,\phi)=\frac{4\pi r^2S(r,\theta,\phi)}{P_{\rm rad}},\qquad R_{\rm rad}=\frac{2P_{\rm rad}}{I_0^2},\qquad G=\eta_rD.$$

    分别称**方向性系数**（directivity）、**辐射电阻**（radiation resistance）与增益；$\eta_r\le1$ 为辐射效率（radiation efficiency）。最大值 $D_{\max}$ 用分贝写作 $10\lg D_{\max}\ \mathrm{dBi}$。

!!! abstract "定理 5.1（半波振子）"
    取振子轴为 $z$ 轴、源点坐标为 $z'$，电流分布 $I(z')=I_0\cos(kz')$、$|z'|\le\lambda/4$，在 $r\gg\lambda$ 的远区

    $$E_\theta=j\frac{\eta I_0}{2\pi r}e^{-jkr}\frac{\cos(\frac{\pi}{2}\cos\theta)}{\sin\theta},\qquad R_{\rm rad}=\frac{\eta}{4\pi}\mathrm{Cin}(2\pi)\approx73.1\ \Omega,\qquad D_{\max}=\frac{4}{\mathrm{Cin}(2\pi)}\approx1.64,$$

    其中 $\eta=\sqrt{\mu_0/\varepsilon_0}\approx376.7\ \Omega$，$\theta$ 自振子轴量起，$\mathrm{Cin}(x)=\int_0^x\frac{1-\cos t}{t}dt$。

??? note "证明"
    **要证**：由该电流分布算出 $E_\theta$、$R_{\rm rad}$ 与 $D_{\max}$。

    **已知**：(1) 推迟势（定理 1.1）；(2) 远区 $1/r$ 项满足 $E_\theta=-j\omega A_\theta$、$A_\theta=-A_z\sin\theta$；(3) $\int_0^\pi\frac{\cos^2(\frac\pi2\cos\theta)}{\sin\theta}d\theta=\frac12\mathrm{Cin}(2\pi)$；(4) 时间平均能流 $S=|E|^2/(2\eta)$，$D_{\max}=4\pi r^2S_{\max}/P_{\rm rad}$。

    **第一步**（远区矢势）：$A_z=\frac{\mu_0}{4\pi r}e^{-jkr}\int_{-\lambda/4}^{\lambda/4}I_0\cos(kz')e^{jkz'\cos\theta}dz'$，其中用了 $t_r\approx t-r/c+z'\cos\theta/c$。

    **第二步**（导线积分）：$\int_{-\lambda/4}^{\lambda/4}\cos(kz')e^{jkz'\cos\theta}dz'=\frac{2}{k}\frac{\cos(\frac\pi2\cos\theta)}{\sin^2\theta}$。

    **第三步**（远场）：代入得 $E_\theta=j\frac{\eta I_0}{2\pi r}e^{-jkr}\frac{\cos(\frac\pi2\cos\theta)}{\sin\theta}$。

    **第四步**（功率与方向性）：$P_{\rm rad}=\int Sr^2d\Omega=\frac{\eta I_0^2}{8\pi}\mathrm{Cin}(2\pi)$，故 $R_{\rm rad}=\frac{2P_{\rm rad}}{I_0^2}=\frac{\eta}{4\pi}\mathrm{Cin}(2\pi)\approx73.1\ \Omega$；$S_{\max}=\frac{\eta I_0^2}{8\pi^2r^2}$，得 $D_{\max}=\frac{4}{\mathrm{Cin}(2\pi)}\approx1.64$。

    **结论**：$73\ \Omega$ 与 $1.64$ 只由电流分布形状决定，与馈电功率无关；长度恰为 $\lambda/2$ 时细振子的输入阻抗约 $73+j42.5\ \Omega$，故实用振子略短于 $\lambda/2$ 使虚部归零。$\square$

## 例题

!!! example "例 1.1（短振子）"
    长 $l=0.10\ \mathrm{m}$ 的短振子，电流 $I(t)=I_0\cos\omega t$，$I_0=1.0\ \mathrm{A}$，$f=100\ \mathrm{MHz}$。求 $\ddot p$ 的振幅、平均辐射功率、辐射电阻，以及 $r=1.0\ \mathrm{km}$ 赤道方向的电场振幅。

??? note "解答"
    **第一步**（偶极矩）：短振子电流近似均匀，$\dot p=Il$，故 $\ddot p_0=\omega I_0l=2\pi\times10^8\times0.10\approx6.28\times10^7\ \mathrm{A\cdot m/s}$；$\lambda=c/f=3.0\ \mathrm{m}$。

    **第二步**（平均功率）：$\langle P\rangle=\frac{\mu_0\ddot p_0^2}{12\pi c}=\frac{4\pi\times10^{-7}\times(6.28\times10^7)^2}{12\pi\times3.00\times10^8}\approx0.44\ \mathrm{W}$。

    **第三步**（辐射电阻）：$R_{\rm rad}=2\langle P\rangle/I_0^2\approx0.88\ \Omega$；由 $\omega=2\pi c/\lambda$ 也化为 $R_{\rm rad}=\mu_0\omega^2l^2/(6\pi c)=80\pi^2(l/\lambda)^2\approx0.88\ \Omega$，两者一致。

    **第四步**（远场）：$E_0=\frac{\mu_0\ddot p_0}{4\pi r}\approx6.3\times10^{-3}\ \mathrm{V/m}$；$\langle S\rangle=E_0^2/(2\mu_0c)\approx5.2\times10^{-8}\ \mathrm{W/m^2}$，与 $\frac32\langle P\rangle/(4\pi r^2)$ 相符。$\square$

!!! example "例 1.2（半波振子）"
    半波振子电流振幅 $I_0=1.0\ \mathrm{A}$、$f=100\ \mathrm{MHz}$（$\lambda=3.0\ \mathrm{m}$）。求平均辐射功率、赤道方向 $r=1.0\ \mathrm{km}$ 处的电场振幅，并用方向性系数核对能流。

??? note "解答"
    **第一步**（功率）：$\langle P\rangle=\frac12I_0^2R_{\rm rad}=0.5\times73.1\approx36.6\ \mathrm{W}$。

    **第二步**（场强）：赤道方向 $|E_0|=\frac{\eta I_0}{2\pi r}=\frac{377\times1.0}{2\pi\times10^3}\approx6.0\times10^{-2}\ \mathrm{V/m}$。

    **第三步**（核对）：$\langle S\rangle=|E_0|^2/(2\eta)\approx4.8\times10^{-6}\ \mathrm{W/m^2}$，与 $D_{\max}\langle P\rangle/(4\pi r^2)=\frac{1.64\times36.6}{4\pi\times10^6}\approx4.8\times10^{-6}\ \mathrm{W/m^2}$ 相符。$\square$

## 习题

1. 电荷 $q$ 沿 $z$ 轴做简谐振动 $z=z_0\cos\omega t$。写出 $\ddot p$ 的振幅与辐射角分布，并求 $q=1.6\times10^{-19}\ \mathrm{C}$、$z_0=1.0\times10^{-10}\ \mathrm{m}$、$\omega=1.0\times10^{16}\ \mathrm{s^{-1}}$ 时的平均辐射功率。
2. 半径 $a=1.0\ \mathrm{cm}$ 的单匝圆环，电流 $I_0=1.0\ \mathrm{A}$、$f=10\ \mathrm{MHz}$。求磁偶极矩振幅、辐射功率，并估计 $(kd)^2$ 抑制因子。

??? note "习题答案"
    **1.** $\ddot p_0=qz_0\omega^2\approx1.6\times10^3\ \mathrm{C\cdot m/s^2}$；角分布 $\propto\sin^2\theta$（$\theta$ 自 $z$ 轴量起）；$\langle P\rangle=\frac{\mu_0\ddot p_0^2}{12\pi c}\approx2.8\times10^{-10}\ \mathrm{W}$。

    **2.** $m_0=I_0\pi a^2\approx3.1\times10^{-4}\ \mathrm{A\cdot m^2}$，$\ddot m_0=\omega^2m_0\approx1.2\times10^{12}\ \mathrm{A\cdot m^2/s^2}$，故 $P_m=\frac{\mu_0\ddot m_0^2}{6\pi c^3}\approx3.8\times10^{-9}\ \mathrm{W}$；$\lambda=c/f=30\ \mathrm{m}$，取 $d\approx a$，$(kd)^2=(2\pi a/\lambda)^2\approx4.4\times10^{-6}$，故同尺寸的电偶极辐射要强得多。

## 相关页面

- [麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](maxwell-waves.md)：方程组、波动方程与坡印廷矢量，本页的出发点。
- [多极展开、电介质与宏观电磁场](multipoles-dielectrics.md)：静态多极矩与远场展开，本页多极辐射的静态对应。
- [运动电荷的场：推迟势、辐射与辐射阻尼](moving-charges-fields.md)：单个运动电荷的 Liénard–Wiechert 势、速度场与加速度场、辐射谱，与本页并行。

