# 波导与谐振腔

自由空间中的平面波可以朝任意方向、以任意频率传播；一旦用导体壁把场围进一根管子，横向的自由度就被取消，只剩有限几种横截面形状能沿轴传下去，而且每种形状各有自己的最低频率。本页先从麦克斯韦方程组把这些形状（模式）与横截面几何的关系推出来，得到截止频率、相速与群速度、模式计数；再把两端封闭的波导变成谐振腔，用品质因数衡量它在导体损耗下储存能量的能力。

!!! tip "前置与后续"
    - 前置：[麦克斯韦方程组与电磁波](maxwell-waves.md)（波动方程、平面波与坡印廷矢量）、[数学物理方程](../../math/math-physics/pde-modeling.md)（分离变量与边值问题）。
    - 后续：一维化之后就是传输线理论，见[分布参数电路与传输线](../../electronics/circuits/distributed.md)；柱坐标下解出的贝塞尔函数见[特殊函数](../../math/math-physics/special-functions.md)。
    
## 1. 波导中的波动方程与导体壁边界条件

直觉上，波导做的是把自由空间的平面波塞进一根管子：管壁不许电场穿过，于是横向的场形只能从一组离散形状里挑，而每种形状沿轴传播的快慢由它与波长尺度的比较决定。把这种「横截面形状 × 沿轴传播」的分解写成方程，是后面所有结论的起点。

!!! abstract "定义 1.1（波导、传播常数与模式）"
    设一根沿 $z$ 轴放置、内壁为理想导体的柱形空管，管内充满均匀介质 $\varepsilon,\mu$。单色场写作
    
    $$\boldsymbol E=\boldsymbol E(x,y)e^{i(\beta z-\omega t)},$$
    
    $\beta$ 称**传播常数**（propagation constant）。令 $k=\omega\sqrt{\mu\varepsilon}$、$k_c^2=k^2-\beta^2$：$k_c^2>0$ 时 $\beta$ 为实数，场沿 $z$ 传播；$k_c^2<0$ 时 $\beta$ 为虚数，场沿 $z$ 指数衰减，称**截止**（cutoff），$f_c=k_cv/(2\pi)$ 为**截止频率**，$v=1/\sqrt{\mu\varepsilon}$。按纵向分量分类：$E_z=B_z=0$ 者为 **TEM 模**，$E_z\ne0$ 者为 **TM 模**，$B_z\ne0$ 者为 **TE 模**。
    
!!! abstract "定理 1.1（横纵关系与导体壁边界条件）"
    设 $k_c\ne0$，$\nabla_t=(\partial_x,\partial_y)$，则横向场完全由两个纵向分量决定：
    
    $$\boldsymbol E_t=\frac{i}{k_c^2}\big[\beta\nabla_tE_z-\omega(\hat{\boldsymbol z}\times\nabla_tB_z)\big],\qquad \boldsymbol B_t=\frac{i}{k_c^2}\big[\beta\nabla_tB_z+\omega\mu\varepsilon(\hat{\boldsymbol z}\times\nabla_tE_z)\big],$$
    
    且 $E_z,B_z$ 各自满足二维亥姆霍兹方程 $\nabla_t^2\Phi+k_c^2\Phi=0$。在理想导体壁上（单位法向 $\hat{\boldsymbol n}$）：TM 模要求 $E_z=0$，TE 模要求 $\partial B_z/\partial n=0$。
    
??? note "证明"
    **要证**：上两式、$\nabla_t^2\Phi+k_c^2\Phi=0$，以及两类模在壁面上的条件。
    
    **已知**：(1) 无源麦克斯韦方程组 $\nabla\times\boldsymbol E=i\omega\boldsymbol B$、$\nabla\times\boldsymbol B=-i\omega\mu\varepsilon\boldsymbol E$（时谐形式，见[麦克斯韦方程组](maxwell-waves.md)定义 2.2）；(2) $\nabla=\nabla_t+i\beta\hat{\boldsymbol z}$ 以及 $\nabla\cdot\boldsymbol E=\nabla\cdot\boldsymbol B=0$；(3) 理想导体内 $\boldsymbol E=0$，且切向电场跨过壁面连续；(4) $\hat{\boldsymbol z}\times(\hat{\boldsymbol z}\times\boldsymbol V)=-\boldsymbol V$（$\boldsymbol V\perp\hat{\boldsymbol z}$）。
    
    **第一步**（拆分算子）：把 (2) 代入法拉第定律并按横向、轴向分离，横向部分得 $\nabla_tE_z\times\hat{\boldsymbol z}+i\beta\hat{\boldsymbol z}\times\boldsymbol E_t=i\omega\boldsymbol B_t$，轴向部分得 $\hat{\boldsymbol z}\cdot(\nabla_t\times\boldsymbol E_t)=i\omega B_z$；对安培定律做同样的拆分。
    
    **第二步**（消去横向磁场）：把第一步的两条横向式子各叉乘 $\hat{\boldsymbol z}$，用 (4) 化简后联立，$\boldsymbol B_t$ 被消去，剩下的系数化为 $k_c^2=\omega^2\mu\varepsilon-\beta^2$，即得定理中的两式。
    
    **第三步**（亥姆霍兹方程）：对横向法拉第式取 $\nabla_t\cdot$，用 (2) 给出 $\nabla_t\cdot\boldsymbol E_t=-i\beta E_z$，用轴向安培式给出 $\nabla_t\cdot(\hat{\boldsymbol z}\times\boldsymbol B_t)=i\omega\mu\varepsilon E_z$，代入化简得 $\nabla_t^2E_z+k_c^2E_z=0$；对 $B_z$ 重复同一计算。
    
    **第四步**（壁面条件）：由 (3) 壁上切向电场为零，而 $\hat{\boldsymbol z}$ 与壁面平行，故 TM 模的 $E_z$ 在壁上为零（Dirichlet 条件）。TE 模有 $E_z\equiv0$，此时 $\boldsymbol E_t\propto\hat{\boldsymbol z}\times\nabla_tB_z$；取壁面切向 $\hat{\boldsymbol s}=\hat{\boldsymbol z}\times\hat{\boldsymbol n}$，则 $0=\hat{\boldsymbol s}\cdot\boldsymbol E_t\propto(\hat{\boldsymbol z}\times\hat{\boldsymbol n})\cdot(\hat{\boldsymbol z}\times\nabla_tB_z)=\hat{\boldsymbol n}\cdot\nabla_tB_z$，即 $\partial B_z/\partial n=0$（Neumann 条件）。
    
    **结论**：模式由二维标量本征问题 $\nabla_t^2\Phi+k_c^2\Phi=0$ 加相应壁面条件完全决定，$\beta=\sqrt{k^2-k_c^2}$ 由 $k_c$ 与频率共同确定。$\square$
    
这条定理把三维问题压成了横截面上的二维本征问题：横截面几何只决定 $k_c$，而「能否传播、传得多快」全部由 $k$ 与 $k_c$ 的比较给出。

## 2. 矩形波导的 TE/TM 模与截止频率

矩形截面把二维本征问题拆成两个一维驻波条件的乘积，于是「能不能传」归结为一个整数不等式——这是矩形波导最适合入门的原因，也是所有实际波导尺寸表的来源。

!!! abstract "定理 2.1（矩形波导的 TE/TM 模与截止频率）"
    设宽边 $a$ 沿 $x$、窄边 $b$ 沿 $y$（$a\ge b$），壁为理想导体，管内介质为 $\varepsilon,\mu$。则
    
    $$\mathrm{TE}_{mn}:\ B_z=B_0\cos\frac{m\pi x}{a}\cos\frac{n\pi y}{b},\qquad \mathrm{TM}_{mn}:\ E_z=E_0\sin\frac{m\pi x}{a}\sin\frac{n\pi y}{b},$$
    
    $$k_{c,mn}=\sqrt{\Big(\frac{m\pi}{a}\Big)^2+\Big(\frac{n\pi}{b}\Big)^2},\qquad f_{c,mn}=\frac{v}{2}\sqrt{\Big(\frac{m}{a}\Big)^2+\Big(\frac{n}{b}\Big)^2}.$$
    
    TE 模要求 $(m,n)\ne(0,0)$，TM 模要求 $m,n\ge1$；只有 $f>f_{c,mn}$ 的模式能传播。最低模是 $\mathrm{TE}_{10}$，$f_{c,10}=v/(2a)$。
    
??? note "证明"
    **要证**：两个模式表达式、$k_{c,mn}$ 与 $f_{c,mn}$ 的公式，以及两类模各自的指标限制。
    
    **已知**：(1) 定理 1.1（横纵关系与壁面条件）；(2) 矩形域 $0\le x\le a$、$0\le y\le b$；(3) $f_c=k_cv/(2\pi)$（定义 1.1）。
    
    **第一步**（TE 模）：在 (2) 上解 $\nabla_t^2B_z+k_c^2B_z=0$，配以 $\partial B_z/\partial x=0$（$x=0,a$）与 $\partial B_z/\partial y=0$（$y=0,b$），分离变量给出 $B_z\propto\cos(m\pi x/a)\cos(n\pi y/b)$，$m,n$ 为非负整数；$m=n=0$ 使 $k_c=0$ 且横向场恒为零，不是波。
    
    **第二步**（TM 模）：同一方程配以 $E_z=0$ 的 Dirichlet 条件，得 $E_z\propto\sin(m\pi x/a)\sin(n\pi y/b)$；任一指标为零则 $E_z\equiv0$，故 $m,n\ge1$。
    
    **第三步**（本征值）：把任一解代回 $\nabla_t^2\Phi=-k_c^2\Phi$，得 $k_c^2=(m\pi/a)^2+(n\pi/b)^2$；再用 (3) 得 $f_{c,mn}$。
    
    **第四步**（最低模）：任何合规指标都给出 $k_c\ge\pi/a$，等号只由 $m=1,n=0$ 取得，故 $f_{c,10}=v/(2a)$ 最小。
    
    **结论**：模式由两个整数指标标记，$\mathrm{TE}_{10}$ 是主导模。$\square$
    
这种「整数指标 + 截止频率」的结构给出一个直接的工程结论：取 $b<a/2$ 时，$\mathrm{TE}_{10}$ 之后的下一个模是 $\mathrm{TE}_{20}$（$f_c=v/a$），于是只有一个模式能传的频带可达 $2:1$，标准矩形波导正是按 $b\approx a/2$ 制造的。

## 3. 相速、群速度与模式计数

一个模式能传，并不意味着它与频率无关：管内场的等相位面跑得比光快，能量却跑得比光慢，两者的差别在宽带系统里会累积成波形畸变（色散）。把这两个速度定下来，才知道一根波导能承载多短的脉冲。

!!! abstract "定理 3.1（相速、群速度与波导波长）"
    对 $f>f_c$ 的模式，
    
    $$v_p=\frac{\omega}{\beta}=\frac{v}{\sqrt{1-(f_c/f)^2}},\qquad v_g=\frac{d\omega}{d\beta}=v\sqrt{1-\Big(\frac{f_c}{f}\Big)^2},\qquad v_pv_g=v^2,\qquad \lambda_g=\frac{2\pi}{\beta}=\frac{\lambda}{\sqrt{1-(f_c/f)^2}}.$$
    
    即 $v_p>v$、$v_g<v$；$f\to f_c^{+}$ 时 $v_g\to0$、$v_p\to\infty$，称**波导色散**（waveguide dispersion）。
    
??? note "证明"
    **要证**：四个式子。
    
    **已知**：(1) $\beta=\sqrt{k^2-k_c^2}$ 与 $k=\omega/v$（定义 1.1）；(2) $f_c=k_cv/(2\pi)$；(3) $v_p=\omega/\beta$、$v_g=d\omega/d\beta$。
    
    **第一步**（改写 $\beta$）：由 (1)(2) 得 $\beta=\frac{\omega}{v}\sqrt{1-(f_c/f)^2}$，故 $v_p=\omega/\beta=v/\sqrt{1-(f_c/f)^2}$。
    
    **第二步**（群速度）：对 $\beta^2=\omega^2/v^2-k_c^2$ 求导，$2\beta\,d\beta/d\omega=2\omega/v^2$，故 $v_g=\beta v^2/\omega=v^2/v_p$，显式写出即 $v_g=v\sqrt{1-(f_c/f)^2}$。
    
    **第三步**（乘积与波长）：第二步已给出 $v_pv_g=v^2$；又 $\lambda_g=2\pi/\beta=2\pi v_p/\omega=\lambda v_p/v$，代入第一步的 $v_p$ 即得。
    
    **结论**：$v_pv_g=v^2$，两个速度在截止点分别发散与熄灭。$\square$
    
能量沿轴以 $v_g$ 搬运，比 $v$ 慢，这解释了为什么波导中的脉冲在截止频率附近被严重拉长。把模式当成离散标签来数，还能得到一个与具体模式无关的粗估：

!!! abstract "推论 3.1（模式计数）"
    由定理 2.1 数指标可知，截止频率低于 $f$ 的 TE 模（同一极化）个数满足
    
    $$N(f)\approx\frac{ab}{4\pi}k^2=\pi ab\frac{f^2}{v^2},$$
    
    即单位面积、单位频宽内的模式数与 $f$ 成正比：频率越高，同一根管子能传的模越多。计数的做法是把 $(m\pi/a)^2+(n\pi/b)^2<k^2$ 看成 $(m,n)$ 平面第一象限内半轴为 $ka/\pi$、$kb/\pi$ 的四分之一椭圆，每个整数点占单位面积，取面积即得。
    
例如 $a\times b=22.86\times10.16\ \mathrm{mm}$ 的矩形波导在 $10\ \mathrm{GHz}$ 处 $N\approx0.8<1$，说明此时的确只有 $\mathrm{TE}_{10}$ 一个模在传——单模工作正是把 $N\approx1$ 的那段频率用足。

## 4. 圆柱波导与同轴线（TEM 模）

TEM 模的 $k_c=0$：截止频率为零、任何频率都能传，也没有波导色散，看上去是宽带传输最理想的形状。那么为什么不把波导做成一根空心的 TEM 管？答案藏在横截面的连通性里。先看圆柱波导能传什么，再看同轴线多出来的究竟是哪一条边界；横截面上的本征问题正是[静电场的边值问题](boundary-value.md)的同类问题，分离变量与唯一性的技术可以照搬。

!!! abstract "定理 4.1（圆柱波导的截止频率）"
    设半径 $a$、壁为理想导体的圆波导，管内介质为 $\varepsilon,\mu$。则
    
    $$f_c=\frac{\chi v}{2\pi a},\qquad \mathrm{TM}_{m\ell}:\ J_m(\chi)=0,\qquad \mathrm{TE}_{m\ell}:\ J_m'(\chi)=0,$$
    
    其中 $J_m$ 是 $m$ 阶贝塞尔函数，$\chi$ 取相应的最小正零点。最低模为 $\mathrm{TE}_{11}$（$\chi=1.841$，$f_c=0.293v/a$），次低模为 $\mathrm{TM}_{01}$（$\chi=2.405$）。
    
??? note "证明"
    **要证**：$f_c=\chi v/(2\pi a)$ 与两类模的零点条件。
    
    **已知**：(1) 定理 1.1 的壁面条件；(2) 柱坐标下 $\nabla_t^2=\frac{1}{\rho}\frac{\partial}{\partial\rho}\Big(\rho\frac{\partial}{\partial\rho}\Big)+\frac{1}{\rho^2}\frac{\partial^2}{\partial\varphi^2}$；(3) $m$ 阶贝塞尔方程的正则解为 $J_m$，零点表已知。
    
    **第一步**（分离变量）：令 $\Phi=R(\rho)e^{im\varphi}$ 代入 $\nabla_t^2\Phi+k_c^2\Phi=0$，方位部分给出常数 $-m^2$，径向部分化为 $m$ 阶贝塞尔方程，$\rho=0$ 处有界的解只能是 $J_m(k_c\rho)$。
    
    **第二步**（壁面条件定零点）：TM 模的 $E_z=0$ 给出 $J_m(k_ca)=0$，TE 模的 $\partial B_z/\partial\rho=0$ 给出 $J_m'(k_ca)=0$；故 $k_ca=\chi$，再用 $f_c=k_cv/(2\pi)$ 即得公式。
    
    **第三步**（最小零点）：$J_1'$ 的最小正零点 $1.841$ 小于 $J_0$ 的最小正零点 $2.405$，故 $\mathrm{TE}_{11}$ 最低、$\mathrm{TM}_{01}$ 次之，$f_c\propto1/a$。
    
    **结论**：圆波导的截止频率完全由半径与零点表决定。$\square$
    
!!! abstract "定理 4.2（TEM 模：空心波导不可能，同轴线可行）"
    单连通截面的空心波导不存在 $k_c=0$ 的非零模。同轴线（内半径 $a$、外半径 $b$）则存在 $k_c=0$ 的 TEM 模：
    
    $$\boldsymbol E=\frac{V_0}{\rho\ln(b/a)}\hat{\boldsymbol\rho},\qquad \boldsymbol H=\frac{I_0}{2\pi\rho}\hat{\boldsymbol\phi},\qquad Z_0=\frac{V_0}{I_0}=\frac{\eta}{2\pi}\ln\frac{b}{a}=60\ln\frac{b}{a}\ \Omega,$$
    
    末式取空气介质（$\eta=\sqrt{\mu/\varepsilon}=377\ \Omega$）；介质填充时 $Z_0$ 缩小为 $1/\sqrt{\varepsilon_r}$ 倍，且 TEM 模没有截止频率、也没有波导色散。
    
??? note "证明"
    **要证**：空心截面无 TEM 模；同轴线的 TEM 场与特性阻抗。
    
    **已知**：(1) 定理 1.1；(2) TEM 模的 $E_z=B_z=0$，横向场与 $z$ 无关；(3) 无源区 $\nabla_t\cdot\boldsymbol E_t=0$ 与 $\nabla_t\times\boldsymbol E_t=0$。
    
    **第一步**（化为势函数）：由 (3) 存在标量 $\Phi$ 使 $\boldsymbol E_t=-\nabla_t\Phi$ 且 $\nabla_t^2\Phi=0$；壁上切向电场为零，故 $\Phi$ 在每条边界上取常数。
    
    **第二步**（单连通则解为零）：空心截面的边界是一条闭合曲线，$\Phi$ 在它上面是同一个常数，由调和函数的最大模原理，$\Phi$ 在整个截面为常数，$\boldsymbol E_t\equiv0$。
    
    **第三步**（双连通则得对数解）：同轴线有内外两条边界，可取两个不同常数，$\Phi=A\ln\rho+B$ 满足 $\nabla_t^2\Phi=0$；由 $\int_a^bE_\rho\,d\rho=V_0$ 定出 $A=-V_0/\ln(b/a)$，即定理中的电场。
    
    **第四步**（磁场与阻抗）：安培环路定理给出 $2\pi\rho H_\varphi=I_0$；两者之比 $Z_0=V_0/I_0=(\eta/2\pi)\ln(b/a)$ 与 $\rho$ 和频率都无关，这正是 TEM 模既能直流供电又能宽带传输的原因。
    
    **结论**：多出来的内导体把单连通变成双连通，TEM 模才得以存在。$\square$
    
## 5. 谐振腔的模与品质因数

把一段波导两端用导体板封死，沿 $z$ 的传播就被取消了，场只能以驻波形式存在：每个允许的驻波有固定频率，能量被封在腔内，只经壁面电流慢慢耗散。于是关心两件事——共振频率是多少，能量能存多久。

!!! abstract "定理 5.1（矩形谐振腔的模与谐振频率）"
    设矩形腔长 $a\times b\times d$（$z$ 方向长 $d$，两端用导体板封闭，$a\ge b$、$d>b$），则
    
    $$f_{mnp}=\frac{v}{2}\sqrt{\Big(\frac{m}{a}\Big)^2+\Big(\frac{n}{b}\Big)^2+\Big(\frac{p}{d}\Big)^2}.$$
    
    TM 模取 $m,n\ge1$、$p\ge0$，TE 模取 $p\ge1$ 且 $(m,n)\ne(0,0)$；三个指标中至少有两个非零。最低模为 $\mathrm{TE}_{101}$，$f_{101}=\frac{v}{2}\sqrt{a^{-2}+d^{-2}}$。
    
??? note "证明"
    **要证**：频率公式、指标限制与最低模。
    
    **已知**：(1) 定理 2.1 的横向本征值 $k_{c,mn}$；(2) 定理 1.1 的 $k_c^2=k^2-\beta^2$；(3) 端板 $z=0,d$ 上切向电场为零。
    
    **第一步**（轴向驻波）：TE 模的 $\boldsymbol E_t\propto\hat{\boldsymbol z}\times\nabla_tB_z$，若 $\beta=0$ 则它与 $z$ 无关、在端板上不消失，故必须 $p\ge1$、$\beta=p\pi/d$；TM 模允许 $p=0$，此时 $\boldsymbol E_t\propto\beta\nabla_tE_z$ 因 $\beta=0$ 而恒为零，端板条件自动满足。
    
    **第二步**（本征值相加）：$k^2=k_c^2+\beta^2=\pi^2\big[(m/a)^2+(n/b)^2+(p/d)^2\big]$，再用 $k=2\pi f/v$ 得频率公式。
    
    **第三步**（最低模）：由 $d>b$，任何合规指标都给出 $(m/a)^2+(n/b)^2+(p/d)^2\ge a^{-2}+d^{-2}$，等号由 $m=1,n=0,p=1$ 取得，故 $f_{101}$ 最小。
    
    **结论**：腔的模由三个整数指标标记，频率与尺寸的倒数成正比——腔按比例缩小，频率按比例升高。$\square$
    
!!! abstract "定义 5.1（品质因数）"
    设腔中某模储能为 $U$、单位时间在壁上耗散 $P_l$，则**品质因数**（quality factor）为
    
    $$Q=2\pi\frac{U}{\Delta U_{\text{一周期}}}=\frac{\omega_0U}{P_l}.$$
    
    $Q$ 越大能量衰减越慢：自由衰减满足 $dU/dt=-\omega_0U/Q$，故 $U=U_0e^{-\omega_0t/Q}$，时间常数 $\tau=Q/\omega_0$。
    
!!! abstract "定理 5.2（导体损耗下的品质因数与几何因子）"
    设壁为电导率 $\sigma$ 的良导体，趋肤深度 $\delta=\sqrt{2/(\omega_0\mu\sigma)}$、表面电阻 $R_s=1/(\sigma\delta)$，则
    
    $$Q=\frac{2}{\delta}\cdot\frac{\int_V|\boldsymbol H|^2\,dV}{\oint_S|\boldsymbol H_t|^2\,dS}=\frac{2}{\delta}G,$$
    
    其中 $G$ 称**几何因子**（geometric factor），只由腔的形状与该模的场分布决定、与材料无关，单位为长度；故 $Q\propto G\sqrt{\sigma f}$。
    
??? note "证明"
    **要证**：$Q=(2/\delta)G$，且 $G$ 只依赖几何。
    
    **已知**：(1) 定义 5.1；(2) 磁能 $U=\frac{\mu}{2}\int_V|\boldsymbol H|^2dV$，壁上平均损耗功率 $P_l=\frac{R_s}{2}\oint_S|\boldsymbol H_t|^2dS$；(3) $R_s=1/(\sigma\delta)$ 且 $\delta^2=2/(\omega_0\mu\sigma)$。
    
    **第一步**（代入定义）：$Q=\frac{\omega_0U}{P_l}=\frac{\omega_0\mu}{R_s}\cdot\frac{\int_V|\boldsymbol H|^2dV}{\oint_S|\boldsymbol H_t|^2dS}$。
    
    **第二步**（换掉表面电阻）：由 (3)，$\frac{\omega_0\mu}{R_s}=\omega_0\mu\sigma\delta=\frac{\omega_0\mu\sigma\delta^2}{\delta}=\frac{2}{\delta}$，故 $Q=\frac{2}{\delta}G$。
    
    **第三步**（标度）：$G$ 的量纲为长度、只含几何量，而 $\delta\propto1/\sqrt{\sigma f}$，故同一形状下 $Q\propto\sqrt{\sigma f}$——这正是把腔做在高频并镀高电导率金属的理由。
    
    **结论**：$Q$ 分解为几何因子与材料因子两个独立的因子。$\square$
    
## 6. 波导衰减与能量传输

理想导体壁上 $\beta$ 是实数，波可以无损地传下去；真实导体的电导率有限，壁面电流在薄薄一层里发热，场沿 $z$ 指数变弱。工程上要同时知道衰减多大、又能送多大功率，这两件事都只取决于场在壁面附近的分布。

!!! abstract "定理 6.1（行波衰减常数与单位长度品质因数）"
    记单位长度储能 $U'$、单位长度损耗 $P_l'$，行波功率写成 $P(z)=P(0)e^{-2\alpha z}$，则
    
    $$\alpha=\frac{P_l'}{2P}=\frac{\omega}{2v_gQ'},\qquad Q'=\frac{\omega U'}{P_l'},$$
    
    即衰减常数与「把同一模式看成谐振腔」时的品质因数成反比；$v_g$ 越小，同样的损耗造成的衰减越大。
    
??? note "证明"
    **要证**：$\alpha=P_l'/(2P)$ 与 $\alpha=\omega/(2v_gQ')$。
    
    **已知**：(1) 功率因壁面损耗而减少，$dP/dz=-P_l'$；(2) 能量沿轴以群速度搬运，$P=U'v_g$；(3) $Q'=\omega U'/P_l'$。
    
    **第一步**（解出 $\alpha$）：若 $P=P_0e^{-2\alpha z}$ 则 $dP/dz=-2\alpha P$，与 (1) 比较得 $\alpha=P_l'/(2P)$。
    
    **第二步**（换成 $Q'$）：把 (2) 代入得 $\alpha=P_l'/(2U'v_g)$；由 (3) 有 $P_l'/U'=\omega/Q'$，故 $\alpha=\omega/(2v_gQ')$。
    
    **第三步**（解读）：$f\to f_c^{+}$ 时 $v_g\to0$，$\alpha$ 发散，与截止附近爬行的慢波一致；远离截止时 $v_g\approx v$，$\alpha$ 只由 $Q'$ 决定。
    
    **结论**：$\alpha$ 同时受驱动条件 $v_g$ 与损耗条件 $Q'$ 支配。$\square$
    
!!! abstract "推论 6.1（矩形波导 $\mathrm{TE}_{10}$ 的传输参数）"
    设 $E_0$ 为宽边中点电场的峰值、$Z_{\mathrm{TE}}=\eta/\sqrt{1-(f_c/f)^2}$ 为 TE 模的波阻抗，则传输功率与导体衰减为
    
    $$P=\frac{E_0^{2}ab}{4Z_{\mathrm{TE}}},\qquad \alpha_c=\frac{R_s}{b\eta\sqrt{1-(f_c/f)^2}}\Big[1+\frac{2b}{a}\Big(\frac{f_c}{f}\Big)^2\Big].$$
    
    第一式给出功率容量：$E_0$ 受空气击穿阈值（约 $3\times10^{6}\ \mathrm{V/m}$）限制，容量正比于截面 $ab$；第二式说明 $\alpha_c$ 并非单调——$R_s\propto\sqrt{f}$ 使损耗随频率上升，$1/\sqrt{1-(f_c/f)^2}$ 又让它在截止附近发散，故必有一个最优工作频率。
    
## 例题

!!! example "例 1.1（WR-90 的截止频率与单模带宽）"
    标准 X 波段矩形波导 WR-90 的内壁尺寸为 $a=22.86\ \mathrm{mm}$、$b=10.16\ \mathrm{mm}$，内充空气。求 $\mathrm{TE}_{10}$、$\mathrm{TE}_{20}$、$\mathrm{TE}_{01}$、$\mathrm{TE}_{11}$ 的截止频率，并指出只有一个模式能传的频带。
    
??? note "解答"
    **第一步**（主导模）：$f_{c,10}=\dfrac{v}{2a}=\dfrac{3.00\times10^{8}}{2\times0.02286}\approx6.56\ \mathrm{GHz}$。
    
    **第二步**（次低模）：$f_{c,20}=v/a\approx13.1\ \mathrm{GHz}$，$f_{c,01}=v/(2b)\approx14.8\ \mathrm{GHz}$，$f_{c,11}=\dfrac{v}{2}\sqrt{a^{-2}+b^{-2}}\approx16.2\ \mathrm{GHz}$。
    
    **第三步**（单模带）：$b<a/2$ 使 $f_{c,20}<f_{c,01}<f_{c,11}$，故单模频带为 $6.56\ \mathrm{GHz}<f<13.1\ \mathrm{GHz}$，宽度比约 $2:1$；若是标准宽高比 $b\approx a/2$ 的临界情形，$\mathrm{TE}_{20}$ 恰为 $2f_{c,10}$。$\square$
    
!!! example "例 1.2（$10\ \mathrm{GHz}$ 下的相速、群速度与波导波长）"
    承接例 1.1，让 $f=10.0\ \mathrm{GHz}$ 的 $\mathrm{TE}_{10}$ 波在其中传播。求 $\beta$、波导波长、相速与群速度，并核对 $v_pv_g=c^2$。
    
??? note "解答"
    **第一步**（比值）：$f_c/f=6.56/10.0=0.656$，$1-(f_c/f)^2=0.570$，开方得 $0.755$。
    
    **第二步**（波长与传播常数）：$\lambda_0=c/f=3.00\ \mathrm{cm}$，$\lambda_g=\lambda_0/0.755\approx3.97\ \mathrm{cm}$，$\beta=2\pi/\lambda_g\approx158\ \mathrm{rad/m}$。
    
    **第三步**（两个速度）：$v_p=c/0.755\approx3.97\times10^{8}\ \mathrm{m/s}$（大于 $c$），$v_g=0.755c\approx2.26\times10^{8}\ \mathrm{m/s}$（小于 $c$）。
    
    **第四步**（核对）：$v_pv_g\approx3.97\times10^{8}\times2.26\times10^{8}\approx9.0\times10^{16}\approx c^2=(3.00\times10^{8})^2$，与定理 3.1 相符。$\square$
    
!!! example "例 1.3（半波同轴腔的品质因数与衰减）"
    内半径 $a=1.0\ \mathrm{mm}$、外半径 $b=2.3\ \mathrm{mm}$ 的空气同轴线两端短路，构成 $l=\lambda/2$ 的谐振腔，谐振频率 $3.0\ \mathrm{GHz}$，铜壁趋肤深度 $1.2\ \mu\mathrm{m}$（即 $R_s\approx1.4\times10^{-2}\ \Omega$）。求几何因子、品质因数，以及对应行波的衰减（$\mathrm{dB/m}$）。
    
??? note "解答"
    **第一步**（几何因子）：腔内 $H_\varphi=\dfrac{I_0}{2\pi\rho}\cos\dfrac{\pi z}{l}$，于是 $\int_V|H|^2dV=\dfrac{I_0^2l}{4\pi}\ln\dfrac{b}{a}$、$\oint_S|H_t|^2dS=\dfrac{I_0^2l}{4\pi}\Big(\dfrac{1}{a}+\dfrac{1}{b}\Big)$（端板上 $H_t=0$，不贡献），消去 $I_0$ 得 $G=\dfrac{\ln(b/a)}{1/a+1/b}=\dfrac{0.833}{1.435\times10^{3}\ \mathrm{m^{-1}}}\approx5.8\times10^{-4}\ \mathrm{m}$。
    
    **第二步**（品质因数）：由定理 5.2，$Q=\dfrac{2G}{\delta}=\dfrac{2\times5.8\times10^{-4}}{1.2\times10^{-6}}\approx9.6\times10^{2}$——同轴腔的 $Q$ 远低于矩形腔，因为它的 $G$ 只有毫米量级。
    
    **第三步**（衰减）：同轴 TEM 的 $v_g=c$，由定理 6.1，$\alpha=\dfrac{\omega}{2v_gQ}=\dfrac{2\pi\times3.0\times10^{9}}{2\times3.0\times10^{8}\times960}\approx3.3\times10^{-2}\ \mathrm{Np/m}$，换算得 $0.29\ \mathrm{dB/m}$。
    
    **第四步**（核对）：直接用 $\alpha=\dfrac{R_s}{2\eta\ln(b/a)}\Big(\dfrac1a+\dfrac1b\Big)=\dfrac{1.4\times10^{-2}\times1.435\times10^{3}}{2\times377\times0.833}\approx3.2\times10^{-2}\ \mathrm{Np/m}$，与第三步一致。$\square$
    
## 习题

1. 接例 1.1，让 $f=12.0\ \mathrm{GHz}$ 的 $\mathrm{TE}_{10}$ 波在 WR-90 中传播，求波导波长、相速与群速度。
2. 半径 $a=10\ \mathrm{mm}$ 的空气圆波导中，$\mathrm{TM}_{01}$ 与 $\mathrm{TE}_{11}$ 的截止频率之比是多少？由此说明圆波导的单模工作带为什么比矩形波导窄。
3. 立方铜腔边长 $30\ \mathrm{mm}$，其 $\mathrm{TE}_{101}$ 模的几何因子为 $G=a/4=7.5\ \mathrm{mm}$，该频率下趋肤深度 $0.79\ \mu\mathrm{m}$。求谐振频率与品质因数；若把边长整体减半，$Q$ 变为原来的多少倍？

??? note "习题答案"
    **1.** $f_c/f=6.56/12.0=0.547$，$1-0.299=0.701$，开方得 $0.837$。于是 $\lambda_g=\lambda_0/0.837=2.50/0.837\approx2.99\ \mathrm{cm}$，$v_p=c/0.837\approx3.58\times10^{8}\ \mathrm{m/s}$，$v_g=0.837c\approx2.51\times10^{8}\ \mathrm{m/s}$，仍有 $v_pv_g=c^2$。
    
    **2.** 比值 $2.405/1.841\approx1.31$。矩形波导在 $b<a/2$ 时次低模 $\mathrm{TE}_{20}$ 的截止频率恰为主导模的两倍，而圆波导的 $\mathrm{TM}_{01}$ 只比 $\mathrm{TE}_{11}$ 高 $31\%$，所以单模带窄得多：圆波导的好处是同一截面下 $\mathrm{TE}_{11}$ 的截止波长最长，缺点是可用带宽小。
    
    **3.** $f_{101}=\dfrac{v}{2}\sqrt{a^{-2}+a^{-2}}=\dfrac{3.00\times10^{8}}{2}\cdot\dfrac{\sqrt2}{0.030}\approx7.1\ \mathrm{GHz}$；$Q=\dfrac{2G}{\delta}=\dfrac{2\times7.5\times10^{-3}}{7.9\times10^{-7}}\approx1.9\times10^{4}$。边长减半使频率加倍、$G$ 减半，而 $\delta\propto1/\sqrt{f}$ 变为 $1/\sqrt2$ 倍，故 $Q$ 变为 $\dfrac{1/2}{1/\sqrt2}\approx0.71$ 倍，即 $1.3\times10^{4}$。
    
## 相关页面

- [麦克斯韦方程组与电磁波](maxwell-waves.md)：波动方程、平面波与能量输运，本页的出发点。
- [静电场的边值问题：唯一性与镜像法](boundary-value.md)：唯一性定理与分离变量，横截面本征问题的解法基础。
- [电磁辐射：推迟势、多极辐射与辐射反作用](radiation.md)：波导把能量关在管内、天线把能量放到外面，两侧是同一套方程的不同边界条件。
- [分布参数电路与传输线](../../electronics/circuits/distributed.md)：把波导与同轴线一维化之后的语言，特性阻抗与驻波在其中重现。
- [静电场：库仑定律、高斯定理与电势](electrostatics.md)：导体表面电场为零与唯一性，壁面条件的来源。
- [稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)：安培环路定理，同轴 TEM 模的磁场由它直接给出。
- [特殊函数](../../math/math-physics/special-functions.md)：贝塞尔函数及其零点表，圆波导的截止频率就查这张表。
