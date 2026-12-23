# 波导与谐振腔

自由空间中平面电磁波可以沿任意方向、以任意频率传播；一旦把场限制在理想导体管内，横向场就必须满足壁面条件，只允许离散的模式，每个模式各有截止频率。本页从麦克斯韦方程组导出波导的横截面本征问题与截止、色散，讨论矩形波导、圆波导与同轴线的 TEM 模，再用两端封闭的波导构造谐振腔，并用品质因数衡量其在导体损耗下储存能量的能力。

!!! tip "前置与后续"
    - 前置：[麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](maxwell-waves.md)（时谐麦克斯韦方程组、平面波与坡印廷矢量）；[数学物理方程与定解问题](../../math/math-physics/pde-modeling.md)（分离变量与边值问题）。
    - 后续：[分布参数电路与传输线](../../electronics/circuits/distributed.md)（波导与同轴线的一维等效、特性阻抗）。

## 1. 波导模式与导体壁边界条件

把平面波塞进理想导体管：管壁不许电场穿过，横向场形只能从离散形状中选取，每种形状沿轴传播的快慢由波长与横截面尺度的比较决定。将这种「横截面形状 × 沿轴传播」的分解写成方程，是后面全部结论的起点。

!!! abstract "定义 1.1（波导、传播常数与模式）"
    设一根沿 $z$ 轴放置、截面沿 $z$ 不变的柱形空管（波导，waveguide），内壁为理想导体，管内充满均匀、各向同性的线性介质（电容率 $\varepsilon$、磁导率 $\mu$）。取角频率 $\omega=2\pi f$ 的单色场
    
    $$\boldsymbol E=\boldsymbol E(x,y)e^{i(\beta z-\omega t)},\qquad \boldsymbol B=\boldsymbol B(x,y)e^{i(\beta z-\omega t)},$$
    
    其中 $\beta$ 为**传播常数**（propagation constant）。记 $k=\omega\sqrt{\mu\varepsilon}$、$v=1/\sqrt{\mu\varepsilon}$，引入横截面本征值 $k_c$（满足 $k_c^2=k^2-\beta^2$）。当 $k>k_c$ 时 $\beta=\sqrt{k^2-k_c^2}$ 为实数，场沿 $z$ 传播；当 $k<k_c$ 时 $\beta$ 为纯虚数，场沿 $z$ 指数衰减，称为**截止**（cutoff），$f_c=k_cv/(2\pi)$ 为**截止频率**（cutoff frequency）。按纵向分量，**模式**（mode）分为横电磁模（TEM，$E_z=B_z=0$）、横电模（TE，$E_z=0$、$B_z\ne0$）与横磁模（TM，$B_z=0$、$E_z\ne0$）。真空中 $\mu_0=4\pi\times10^{-7}\ \mathrm{H/m}$、$\varepsilon_0=8.854\times10^{-12}\ \mathrm{C^2/(N\cdot m^2)}$，$c=1/\sqrt{\mu_0\varepsilon_0}\approx2.998\times10^8\ \mathrm{m/s}$。

!!! abstract "定理 1.1（横向场与壁面边界条件）"
    设 $k_c\ne0$，记 $\nabla_t=\hat{\boldsymbol x}\partial_x+\hat{\boldsymbol y}\partial_y$、$\nabla_t^2=\nabla_t\cdot\nabla_t$，其中 $\hat{\boldsymbol x},\hat{\boldsymbol y},\hat{\boldsymbol z}$ 为直角坐标单位矢量。横向场完全由纵向分量决定：
    
    $$\boldsymbol E_t=\frac{i}{k_c^2}\big[\beta\nabla_tE_z-\omega(\hat{\boldsymbol z}\times\nabla_tB_z)\big],\qquad \boldsymbol B_t=\frac{i}{k_c^2}\big[\beta\nabla_tB_z+\omega\mu\varepsilon(\hat{\boldsymbol z}\times\nabla_tE_z)\big],$$
    
    且 $E_z$、$B_z$ 各自满足 $\nabla_t^2\Phi+k_c^2\Phi=0$（以 $\Phi$ 代表 $E_z$ 或 $B_z$）。在理想导体壁（单位法向 $\hat{\boldsymbol n}$）上，TM 模要求 $E_z=0$，TE 模要求 $\partial B_z/\partial n=0$。

??? note "证明"
    **要证**：上述横向场表达式、$\nabla_t^2\Phi+k_c^2\Phi=0$，以及两类模在壁面上的条件。

    **已知**：(1) 无源时谐麦克斯韦方程组 $\nabla\times\boldsymbol E=i\omega\boldsymbol B$、$\nabla\times\boldsymbol B=-i\omega\mu\varepsilon\boldsymbol E$（见[麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](maxwell-waves.md)）；(2) $\nabla=\nabla_t+i\beta\hat{\boldsymbol z}$，且无源区 $\nabla\cdot\boldsymbol E=\nabla\cdot\boldsymbol B=0$；(3) 理想导体内 $\boldsymbol E=0$，界面切向电场连续，故壁上切向电场为零；(4) $\hat{\boldsymbol z}\times(\hat{\boldsymbol z}\times\boldsymbol V)=-\boldsymbol V$（$\boldsymbol V\perp\hat{\boldsymbol z}$）。

    **第一步**（拆分方程）：把 (2) 代入两式并按横向、轴向分离，横向部分为 $\nabla_tE_z\times\hat{\boldsymbol z}+i\beta\hat{\boldsymbol z}\times\boldsymbol E_t=i\omega\boldsymbol B_t$ 与 $\nabla_tB_z\times\hat{\boldsymbol z}+i\beta\hat{\boldsymbol z}\times\boldsymbol B_t=-i\omega\mu\varepsilon\boldsymbol E_t$；轴向部分为 $\hat{\boldsymbol z}\cdot(\nabla_t\times\boldsymbol E_t)=i\omega B_z$、$\hat{\boldsymbol z}\cdot(\nabla_t\times\boldsymbol B_t)=-i\omega\mu\varepsilon E_z$。

    **第二步**（消去横向场）：把两条横向式各自叉乘 $\hat{\boldsymbol z}$，用 (4) 化简后联立，即得 $\boldsymbol E_t$、$\boldsymbol B_t$ 的表达式，其中 $k_c^2=\omega^2\mu\varepsilon-\beta^2$。

    **第三步**（亥姆霍兹方程）：由无源麦克斯韦方程组得 $\nabla\times(\nabla\times\boldsymbol E)=k^2\boldsymbol E$，再用 $\nabla\cdot\boldsymbol E=0$ 得 $(\nabla^2+k^2)\boldsymbol E=0$；取 $z$ 分量并用 $\partial_z=i\beta$ 得 $\nabla_t^2E_z+k_c^2E_z=0$。对 $\boldsymbol B$ 同理。

    **第四步**（壁面条件）：壁上切向电场为零。$\hat{\boldsymbol z}$ 与壁面平行，故 TM 模的 $E_z$ 即切向分量，要求 $E_z=0$；TE 模有 $E_z\equiv0$，取壁面切向 $\hat{\boldsymbol s}=\hat{\boldsymbol z}\times\hat{\boldsymbol n}$，由 $0=\hat{\boldsymbol s}\cdot\boldsymbol E_t\propto(\hat{\boldsymbol z}\times\hat{\boldsymbol n})\cdot(\hat{\boldsymbol z}\times\nabla_tB_z)=\hat{\boldsymbol n}\cdot\nabla_tB_z$ 得 $\partial B_z/\partial n=0$。

    **结论**：模式由二维标量本征问题 $\nabla_t^2\Phi+k_c^2\Phi=0$ 与相应的壁面条件确定，$\beta=\sqrt{k^2-k_c^2}$。$\square$

这条定理把三维问题压成横截面上的二维本征问题：截面几何只决定 $k_c$，「能否传播、传得多快」则由 $k$ 与 $k_c$ 的比较给出。

## 2. 矩形波导的模式与截止频率

矩形截面把二维本征问题拆成两个一维驻波条件的乘积，「能不能传」归结为一个整数不等式——这是矩形波导最适合入门的几何，也是波导尺寸表的来源。

!!! abstract "定理 2.1（矩形波导的模与截止频率）"
    设宽边 $a$ 沿 $x$、窄边 $b$ 沿 $y$（$a\ge b$），壁为理想导体，管内介质为 $\varepsilon,\mu$。则
    
    $$\mathrm{TE}_{mn}:\ B_z=B_0\cos\frac{m\pi x}{a}\cos\frac{n\pi y}{b},\qquad \mathrm{TM}_{mn}:\ E_z=E_0\sin\frac{m\pi x}{a}\sin\frac{n\pi y}{b},$$
    
    $$k_{c,mn}=\sqrt{\Big(\frac{m\pi}{a}\Big)^2+\Big(\frac{n\pi}{b}\Big)^2},\qquad f_{c,mn}=\frac{v}{2}\sqrt{\Big(\frac{m}{a}\Big)^2+\Big(\frac{n}{b}\Big)^2}.$$
    
    其中 $B_0$、$E_0$ 为常数；TE 模要求 $(m,n)\ne(0,0)$，TM 模要求 $m,n\ge1$；只有 $f>f_{c,mn}$ 的模式能传播。最低模为 $\mathrm{TE}_{10}$，$f_{c,10}=v/(2a)$。

??? note "证明"
    **要证**：两组模表达式、$k_{c,mn}$ 与 $f_{c,mn}$ 的公式，以及两类模的指标限制。

    **已知**：(1) 定理 1.1 的横截面本征问题与壁面条件；(2) 矩形域 $0\le x\le a$、$0\le y\le b$；(3) $f_c=k_cv/(2\pi)$（定义 1.1）。

    **第一步**（TE 模）：解 $\nabla_t^2B_z+k_c^2B_z=0$，壁面取 $\partial B_z/\partial x=0$（$x=0,a$）与 $\partial B_z/\partial y=0$（$y=0,b$），分离变量得 $B_z\propto\cos(m\pi x/a)\cos(n\pi y/b)$；$m,n$ 为非负整数且不同时为零，否则 $k_c=0$。

    **第二步**（TM 模）：同一方程配 $E_z=0$（$x=0,a$ 与 $y=0,b$），得 $E_z\propto\sin(m\pi x/a)\sin(n\pi y/b)$；任一指标为零则 $E_z\equiv0$，故 $m,n\ge1$。

    **第三步**（本征值与截止频率）：把解代回 $\nabla_t^2\Phi=-k_c^2\Phi$ 得 $k_{c,mn}^2=(m\pi/a)^2+(n\pi/b)^2$，再由 (3) 得 $f_{c,mn}$。

    **第四步**（最低模）：合规指标中 $k_c\ge\pi/a$，等号由 $(m,n)=(1,0)$ 取得（$a=b$ 时 $(0,1)$ 与它简并），故 $\mathrm{TE}_{10}$ 最低。$\square$

取 $b<a/2$ 时，$\mathrm{TE}_{10}$ 之后的下一个模是 $\mathrm{TE}_{20}$（$f_c=v/a$），单模频带可达 $2:1$；标准矩形波导正按 $b\approx a/2$ 设计。

## 3. 相速、群速度与模式计数

一个模式能传，并不意味着它无色散：管内场的等相位面跑得比介质中的波速 $v$ 快，能量却跑得比 $v$ 慢，两者的差别在宽带系统中累积为波形畸变。把这两个速度定下来，才知道波导能承载多短的脉冲。

!!! abstract "定理 3.1（相速、群速度与波导波长）"
    对 $f>f_c$ 的模式，
    
    $$v_p=\frac{\omega}{\beta}=\frac{v}{\sqrt{1-(f_c/f)^2}},\qquad v_g=\frac{d\omega}{d\beta}=v\sqrt{1-\Big(\frac{f_c}{f}\Big)^2},\qquad v_pv_g=v^2,\qquad \lambda_g=\frac{2\pi}{\beta}=\frac{\lambda}{\sqrt{1-(f_c/f)^2}},$$
    
    其中 $\lambda=2\pi v/\omega$ 为介质中的波长，$\lambda_g$ 称**波导波长**（guide wavelength）。即**相速**（phase velocity）$v_p>v$、**群速度**（group velocity）$v_g<v$；$f\to f_c^+$ 时 $v_g\to0$、$v_p\to\infty$，称**波导色散**（waveguide dispersion）。

??? note "证明"
    **要证**：$v_p$、$v_g$、$\lambda_g$ 的表达式，以及 $v_pv_g=v^2$。

    **已知**：(1) $\beta=\sqrt{k^2-k_c^2}$ 与 $k=\omega/v$（定义 1.1）；(2) $f_c=k_cv/(2\pi)$；(3) $v_p=\omega/\beta$、$v_g=d\omega/d\beta$。

    **第一步**（改写 $\beta$）：由 (1)(2) 得 $\beta=\frac{\omega}{v}\sqrt{1-(f_c/f)^2}$，故 $v_p=\omega/\beta=v/\sqrt{1-(f_c/f)^2}$。

    **第二步**（群速度）：对 $\beta^2=\omega^2/v^2-k_c^2$ 求导得 $2\beta\,d\beta/d\omega=2\omega/v^2$，故 $v_g=v^2/v_p=v\sqrt{1-(f_c/f)^2}$。

    **第三步**（乘积与波长）：第二步已给出 $v_pv_g=v^2$；又 $\lambda_g=2\pi/\beta=2\pi v_p/\omega=\lambda v_p/v$，代入第一步即得。$\square$

把截止条件 $k_{c,mn}<k$ 看作 $(m,n)$ 平面第一象限内半轴为 $ka/\pi$、$kb/\pi$ 的四分之一椭圆，每个整数点占单位面积，记截止频率低于 $f$ 的 TE 模式数为 $N(f)$，取面积得

$$N(f)\approx\frac{ab}{4\pi}k^2=\pi ab\frac{f^2}{v^2}.$$

当 $m,n\ge1$ 时同一对指标还伴有一个 TM 模，故总模式数约为上式的两倍；频率越高，同一根波导能传的模越多。

## 4. 圆波导与同轴线

圆柱波导的截止频率由[特殊函数](../../math/math-physics/special-functions.md)（贝塞尔函数）的零点决定；TEM 模的 $k_c=0$，看上去是最理想的传输方式，但它要求横截面允许两个不同的边界电势。先看圆波导能传什么，再看同轴线多出来的是哪一条边界。

!!! abstract "定理 4.1（圆波导的截止频率）"
    设半径 $a$、壁为理想导体的圆波导，管内介质为 $\varepsilon,\mu$。则
    
    $$f_c=\frac{\chi v}{2\pi a},\qquad \mathrm{TM}_{m\ell}:\ J_m(\chi)=0,\qquad \mathrm{TE}_{m\ell}:\ J_m'(\chi)=0,$$
    
    其中 $J_m$ 为 $m$ 阶贝塞尔函数，$m$ 为方位阶数、$\ell$ 为径向阶数，$\chi$ 为相应方程的正零点（第 $\ell$ 个正零点对应 $\ell$ 阶径向模）。最低模为 $\mathrm{TE}_{11}$（$\chi=1.841$，$f_c=0.293v/a$），次低模为 $\mathrm{TM}_{01}$（$\chi=2.405$）。

??? note "证明"
    **要证**：$f_c=\chi v/(2\pi a)$ 与两类模的零点条件。

    **已知**：(1) 定理 1.1 的壁面条件；(2) 柱坐标 $(\rho,\phi,z)$ 中 $\nabla_t^2=\frac1\rho\frac{\partial}{\partial\rho}\big(\rho\frac{\partial}{\partial\rho}\big)+\frac1{\rho^2}\frac{\partial^2}{\partial\phi^2}$；(3) $m$ 阶贝塞尔方程在 $\rho=0$ 有界的正则解为 $J_m$。

    **第一步**（分离变量）：令 $\Phi=R(\rho)e^{im\phi}$ 代入 $\nabla_t^2\Phi+k_c^2\Phi=0$，得 $m$ 阶贝塞尔方程，其正则解为 $J_m(k_c\rho)$。

    **第二步**（壁面条件）：TM 模的 $E_z=0$ 给出 $J_m(k_ca)=0$，TE 模的 $\partial B_z/\partial\rho=0$ 给出 $J_m'(k_ca)=0$；故 $k_ca=\chi$，再由 $f_c=k_cv/(2\pi)$ 即得公式。

    **第三步**（零点比较）：由零点表，$J_1'$ 的最小正零点 $1.841$ 最小，$J_0$ 的最小正零点 $2.405$ 次之，故 $\mathrm{TE}_{11}$ 最低、$\mathrm{TM}_{01}$ 次之；由公式 $f_c\propto1/a$。$\square$

!!! abstract "定理 4.2（TEM 模与同轴线）"
    单连通截面的空心波导不存在 $k_c=0$ 的非零模。同轴线（内半径 $a$、外半径 $b$，取柱坐标 $(\rho,\phi,z)$）存在 TEM 模。设内外导体间电压峰值为 $V_0$、内导体电流峰值为 $I_0$，则
    
    $$\boldsymbol E=\frac{V_0}{\rho\ln(b/a)}\hat{\boldsymbol\rho},\qquad \boldsymbol H=\frac{I_0}{2\pi\rho}\hat{\boldsymbol\phi},\qquad Z_0=\frac{V_0}{I_0}=\frac{\eta}{2\pi}\ln\frac{b}{a},$$
    
    其中 $\eta=\sqrt{\mu/\varepsilon}$ 为**波阻抗**（wave impedance），空气中 $\eta\approx377\ \Omega$，$Z_0\approx60\ln(b/a)\ \Omega$。该模 $k_c=0$，无截止频率、无波导色散；其**特性阻抗**（characteristic impedance）只由截面几何与介质决定。

??? note "证明"
    **要证**：单连通空心波导无 TEM 模；同轴线的 TEM 场与特性阻抗。

    **已知**：(1) 定理 1.1；(2) TEM 模 $E_z=B_z=0$，横向场与 $z$ 无关；(3) 无源区 $\nabla_t\cdot\boldsymbol E_t=0$ 与 $\nabla_t\times\boldsymbol E_t=0$。

    **第一步**（化为势函数）：由 (3) 存在标量 $\varphi$ 使 $\boldsymbol E_t=-\nabla_t\varphi$ 且 $\nabla_t^2\varphi=0$；壁上切向电场为零，故每条边界上 $\varphi$ 取常数。

    **第二步**（单连通）：空心截面的边界是一条闭合曲线，$\varphi$ 在边界上为同一常数，由调和函数的最大模原理，截面内 $\varphi$ 为常数，故 $\boldsymbol E_t\equiv0$。

    **第三步**（双连通）：同轴线有内外两条边界，可取两个不同的常数值，$\varphi=A\ln\rho+B$ 满足 $\nabla_t^2\varphi=0$；由 $\int_a^bE_\rho\,d\rho=V_0$ 定出 $A=-V_0/\ln(b/a)$，得定理中的电场。

    **第四步**（磁场与阻抗）：由安培环路定理（[稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)）得 $2\pi\rho H_\phi=I_0$；又 TEM 波满足 $E_\rho/H_\phi=\eta$，故 $Z_0=V_0/I_0=(\eta/2\pi)\ln(b/a)$ 与 $\rho$、频率均无关。$\square$

多出来的内导体把单连通截面变成双连通，TEM 模才得以存在。

## 5. 谐振腔与品质因数

把一段波导两端用导体板封死，沿 $z$ 的传播被取消，场只能以驻波形式存在：每个允许的驻波有固定频率，能量被封在**谐振腔**（resonant cavity）内，只经壁面电流慢慢耗散。要回答的是两件事：共振频率是多少，能量能存多久。

!!! abstract "定理 5.1（矩形谐振腔的模与谐振频率）"
    设矩形腔尺寸为 $a\times b\times d$（$z$ 方向长 $d$，两端用导体板封闭，$a\ge b$），则
    
    $$f_{mnp}=\frac{v}{2}\sqrt{\Big(\frac{m}{a}\Big)^2+\Big(\frac{n}{b}\Big)^2+\Big(\frac{p}{d}\Big)^2}.$$
    
    TE 模取 $p\ge1$、$(m,n)\ne(0,0)$，TM 模取 $m,n\ge1$、$p\ge0$；三个指标中至少两个非零。当 $d>b$ 时最低模为 $\mathrm{TE}_{101}$，$f_{101}=\frac{v}{2}\sqrt{a^{-2}+d^{-2}}$。

??? note "证明"
    **要证**：频率公式、指标限制，以及 $d>b$ 时的最低模。

    **已知**：(1) 定理 2.1 的 $k_{c,mn}$；(2) 定理 1.1 的 $k_c^2=k^2-\beta^2$；(3) 端板 $z=0,d$ 上切向电场为零。

    **第一步**（轴向驻波）：TE 模的 $\boldsymbol E_t\propto\hat{\boldsymbol z}\times\nabla_tB_z$，若轴向波数 $\beta=0$ 则 $E_t$ 与 $z$ 无关、在端板上不为零，故 $p\ge1$、$\beta=p\pi/d$；TM 模的 $\boldsymbol E_t\propto\beta\nabla_tE_z$ 允许 $p=0$，此时端板条件自动满足。

    **第二步**（本征值）：$k^2=k_c^2+\beta^2=\pi^2\big[(m/a)^2+(n/b)^2+(p/d)^2\big]$，由 $k=2\pi f/v$ 得频率公式。

    **第三步**（最低模）：$a\ge b$、$d>b$ 时，合规指标使 $(m/a)^2+(n/b)^2+(p/d)^2\ge a^{-2}+d^{-2}$，等号由 $(m,n,p)=(1,0,1)$ 取得（$a=b$ 时 $(0,1,1)$ 与它简并），故 $\mathrm{TE}_{101}$ 最低。$\square$

!!! abstract "定义 5.1（品质因数）"
    设腔内某模的角频率为 $\omega_0$、储能为 $U$，单位时间在壁上耗散的平均功率为 $P_l$，则**品质因数**（quality factor）为
    
    $$Q=2\pi\frac{U}{\Delta U_{\text{一周期}}}=\frac{\omega_0U}{P_l},$$
    
    其中 $\Delta U_{\text{一周期}}$ 是一周期内耗散的能量。自由衰减满足 $dU/dt=-\omega_0U/Q$，故 $U=U_0e^{-\omega_0t/Q}$，能量时间常数 $\tau=Q/\omega_0$。

!!! abstract "定理 5.2（导体损耗下的品质因数与几何因子）"
    设壁为电导率 $\sigma$ 的良导体，腔内介质与壁均非磁性（$\mu\approx\mu_0$），**趋肤深度**（skin depth）$\delta=\sqrt{2/(\omega_0\mu\sigma)}$、**表面电阻**（surface resistance）$R_s=1/(\sigma\delta)$，则
    
    $$Q=\frac{2}{\delta}\cdot\frac{\int_V|\boldsymbol H|^2\,dV}{\oint_S|\boldsymbol H_t|^2\,dS}=\frac{2}{\delta}G,$$
    
    其中 $G$ 称**几何因子**（geometric factor），只由腔形与该模的场分布决定，单位为长度；$\boldsymbol H_t$ 为壁面切向磁场，$S$ 为腔内壁，$V$ 为腔内体积，场量取峰值。由 $f=\omega_0/(2\pi)$ 与 $\delta\propto(\sigma f)^{-1/2}$ 得 $Q\propto G\sqrt{\sigma f}$。

??? note "证明"
    **要证**：$Q=(2/\delta)G$，且 $G$ 只依赖几何。

    **已知**：(1) 定义 5.1；(2) 峰值场下 $U=\frac{\mu}{2}\int_V|\boldsymbol H|^2dV$，壁上平均损耗 $P_l=\frac{R_s}{2}\oint_S|\boldsymbol H_t|^2dS$；(3) $R_s=1/(\sigma\delta)$、$\delta^2=2/(\omega_0\mu\sigma)$。

    **第一步**（代入定义）：$Q=\frac{\omega_0U}{P_l}=\frac{\omega_0\mu}{R_s}\cdot\frac{\int_V|\boldsymbol H|^2dV}{\oint_S|\boldsymbol H_t|^2dS}$。

    **第二步**（换掉表面电阻）：由 (3) 得 $\frac{\omega_0\mu}{R_s}=\omega_0\mu\sigma\delta=\frac{2}{\delta}$，故 $Q=\frac{2}{\delta}G$。

    **第三步**（标度）：$G$ 只含几何量、量纲为长度，$\delta\propto(\sigma f)^{-1/2}$，故 $Q\propto G\sqrt{\sigma f}$。$\square$

## 6. 波导损耗与衰减

理想导体壁上传播常数是实数，波可无损地传下去；真实导体的电导率有限，壁面电流在薄层内发热，场沿 $z$ 指数变弱。工程上要同时知道衰减多大、能送多大功率。

!!! abstract "定理 6.1（行波衰减常数与单位长度品质因数）"
    对弱损耗波导中的行波模，记单位长度储能为 $U'$、单位长度平均损耗为 $P_l'$，传输功率按 $P(z)=P(0)e^{-2\alpha z}$ 衰减，单位长度品质因数定义为 $Q'=\omega U'/P_l'$，则
    
    $$\alpha=\frac{P_l'}{2P}=\frac{\omega}{2v_gQ'}.$$
    
    其中 $\alpha$ 为**衰减常数**（attenuation constant），单位 $\mathrm{Np/m}$；$v_g$ 为群速度。衰减由色散条件 $v_g$ 与损耗条件 $Q'$ 共同决定：$v_g$ 越小，同样损耗造成的衰减越大。

??? note "证明"
    **要证**：$\alpha=P_l'/(2P)$ 与 $\alpha=\omega/(2v_gQ')$。

    **已知**：(1) 功率沿 $z$ 的减少率 $dP/dz=-P_l'$；(2) 能量沿轴以群速度搬运，$P=U'v_g$；(3) $Q'=\omega U'/P_l'$。

    **第一步**（解出 $\alpha$）：对 $P=P_0e^{-2\alpha z}$ 求导得 $dP/dz=-2\alpha P$，与 (1) 比较得 $\alpha=P_l'/(2P)$。

    **第二步**（换成 $Q'$）：把 (2) 代入得 $\alpha=P_l'/(2U'v_g)$；由 (3) 得 $P_l'/U'=\omega/Q'$，故 $\alpha=\omega/(2v_gQ')$。

    **第三步**（截止附近）：$f\to f_c^+$ 时 $v_g\to0$，$\alpha$ 发散，与慢波在截止附近损耗增强一致；远离截止时 $v_g\approx v$。$\square$

对矩形波导的 $\mathrm{TE}_{10}$ 模，记宽边中点电场峰值为 $E_0$、波阻抗 $Z_{\mathrm{TE}}=\eta/\sqrt{1-(f_c/f)^2}$，则传输功率与导体衰减为

$$P=\frac{E_0^{2}ab}{4Z_{\mathrm{TE}}},\qquad \alpha_c=\frac{R_s}{b\eta\sqrt{1-(f_c/f)^2}}\Big[1+\frac{2b}{a}\Big(\frac{f_c}{f}\Big)^2\Big].$$

$E_0$ 受空气击穿场强（约 $3\times10^6\ \mathrm{V/m}$）限制，功率容量正比于 $ab$；$\alpha_c$ 在截止附近因 $1/\sqrt{1-(f_c/f)^2}$ 发散、在高频因 $R_s\propto\sqrt f$ 上升，故存在损耗较低的工作频段。

## 例题

!!! example "例 1.1（WR-90 的截止频率与单模带宽）"
    标准 X 波段矩形波导 WR-90 的内壁横向尺寸为 $a=22.86\ \mathrm{mm}$、$b=10.16\ \mathrm{mm}$，内充空气。求 $\mathrm{TE}_{10}$、$\mathrm{TE}_{20}$、$\mathrm{TE}_{01}$、$\mathrm{TE}_{11}$ 的截止频率，并指出只有一个模式能传播的频带。

??? note "解答"
    **第一步**（主导模）：空气中取 $v=c=3.00\times10^8\ \mathrm{m/s}$，由定理 2.1，$f_{c,10}=\frac{v}{2a}=\frac{3.00\times10^8}{2\times0.02286}\approx6.56\ \mathrm{GHz}$。

    **第二步**（其余模）：$f_{c,20}=v/a\approx13.1\ \mathrm{GHz}$，$f_{c,01}=v/(2b)\approx14.8\ \mathrm{GHz}$，$f_{c,11}=\frac v2\sqrt{a^{-2}+b^{-2}}\approx16.2\ \mathrm{GHz}$。

    **第三步**（单模带）：$b<a/2$ 使 $f_{c,20}$ 在其余三个模中最小，故单模频带为 $6.56\ \mathrm{GHz}<f<13.1\ \mathrm{GHz}$，宽度比约 $2:1$。$\square$

!!! example "例 1.2（立方铜腔的谐振频率与品质因数）"
    边长 $L=30.0\ \mathrm{mm}$ 的内充空气的立方铜腔（$a=b=d=L$，$\sigma=5.8\times10^7\ \mathrm{S/m}$）中，$\mathrm{TE}_{101}$ 模的几何因子为 $G=L/6$。求该模的谐振频率 $f$、趋肤深度 $\delta$ 与品质因数 $Q$；若边长整体减半，$Q$ 变为原来的多少倍？

??? note "解答"
    **第一步**（谐振频率）：由定理 5.1 且 $v=c$，$f_{101}=\frac{c}{2}\sqrt{L^{-2}+L^{-2}}=\frac{c\sqrt2}{2L}=\frac{3.00\times10^8\times1.414}{2\times0.0300}\approx7.07\ \mathrm{GHz}$。

    **第二步**（趋肤深度）：$\omega=2\pi f$，铜取 $\mu=\mu_0$，$\delta=\sqrt{2/(\omega\mu_0\sigma)}=\sqrt{\frac{2}{2\pi\times7.07\times10^9\times4\pi\times10^{-7}\times5.8\times10^7}}\approx7.9\times10^{-7}\ \mathrm{m}\approx0.79\ \mu\mathrm{m}$。

    **第三步**（品质因数）：$G=30.0\ \mathrm{mm}/6=5.00\ \mathrm{mm}$，由定理 5.2，$Q=\frac{2G}{\delta}=\frac{2\times5.00\times10^{-3}}{7.9\times10^{-7}}\approx1.3\times10^4$。

    **第四步**（标度核对）：边长减半时 $f$ 加倍、$G$ 减半，而 $\delta\propto f^{-1/2}$ 变为 $1/\sqrt2$ 倍，故 $Q\propto G/\delta\propto\sqrt L$ 变为 $1/\sqrt2\approx0.71$ 倍，即约 $9.0\times10^3$。$\square$

## 习题

1. 承接例 1.1，让 $f=12.0\ \mathrm{GHz}$ 的 $\mathrm{TE}_{10}$ 波在 WR-90 中传播，求波导波长、相速与群速度。

2. 半径 $a=10\ \mathrm{mm}$ 的空气圆波导中，$\mathrm{TE}_{11}$ 与 $\mathrm{TM}_{01}$ 的截止频率各是多少？由此说明圆波导的单模工作频带为什么比矩形波导窄。

??? note "习题答案"
    **1.** $f_c/f=6.56/12.0=0.547$，$1-0.299=0.701$，开方得 $0.837$。于是 $\lambda_g=\lambda_0/0.837=2.50/0.837\approx2.99\ \mathrm{cm}$，$v_p=c/0.837\approx3.58\times10^8\ \mathrm{m/s}$，$v_g=0.837c\approx2.51\times10^8\ \mathrm{m/s}$，仍有 $v_pv_g=c^2$。

    **2.** 由定理 4.1，$f_{c,11}=\frac{1.841v}{2\pi a}\approx8.79\ \mathrm{GHz}$，$f_{c,01}=\frac{2.405v}{2\pi a}\approx11.5\ \mathrm{GHz}$；比值 $2.405/1.841\approx1.31$。矩形波导在 $b<a/2$ 时次低模 $\mathrm{TE}_{20}$ 的截止频率恰为主导模的两倍，而圆波导的 $\mathrm{TM}_{01}$ 只比 $\mathrm{TE}_{11}$ 高 $31\%$，所以单模带窄得多。

## 相关页面

- [静电场的边值问题：唯一性与镜像法](boundary-value.md)：唯一性定理与分离变量，横截面本征问题的解法基础。
- [电磁辐射：推迟势、多极辐射与辐射反作用](radiation.md)：开放边界上的辐射与管内导行波的对照。
- [静电场：库仑定律、高斯定理与电势](electrostatics.md)：导体边界条件与电势的引入。
