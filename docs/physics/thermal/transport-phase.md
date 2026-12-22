# 输运过程与相变

均匀系统的密度、温度或速度出现梯度时，分子的无规则运动会把质量、能量与动量从一处搬到另一处，这类不可逆过程统称**输运过程**。当物质在两种物态之间整体转换时，两相的平衡由一条曲线刻画，其斜率与终点决定了边界行为。本页先用唯象定律与平均自由程估算三种输运系数，再导出这条曲线的方程，最后讨论它的终点以及转变为何会被延迟。

!!! tip "前置与后续"
    前置：[热力学定律与循环](thermodynamics-laws.md)中的熵与自由能判据，[气体动理论与统计分布](kinetic-theory.md)中的麦克斯韦速率分布与平均自由程。
    后续：扩散的随机模型见[Brown 运动](../../math/probability/brownian.md)，扩散与热传导方程的定解见[数学物理方程与定解问题](../../math/math-physics/pde-modeling.md)。

## 1. 三种输运现象与唯象定律

平衡态下温度、密度与流速处处均匀；一旦出现梯度，系统就沿抹平梯度的方向产生净流量。唯象上，流量由梯度的大小和方向决定，比例系数由分子层面决定。

!!! abstract "定义 1.1（三种输运现象与唯象定律）"
    设数密度 $n$、温度 $T$、流速 $\boldsymbol v$（分量为 $v_x,v_y,v_z$）在空间上不均匀。实验表明，单位时间穿过单位垂直面积输运的量正比于相应梯度（负号表示逆梯度）：

    $$\boldsymbol J=-D\nabla n,\qquad \boldsymbol q=-\kappa\nabla T,\qquad \Pi_{xy}=-\eta\frac{\partial v_x}{\partial y}.$$

    依次为扩散（Fick 定律）、热传导（Fourier 定律）与黏性（Newton 黏性定律）。$D$ 为扩散系数（$\mathrm{m^2/s}$）、$\kappa$ 为热导率（$\mathrm{W/(m\cdot K)}$）、$\eta$ 为黏度（$\mathrm{Pa\cdot s}$）；$\boldsymbol J$ 是粒子数通量，$\boldsymbol q$ 是热流密度，$\Pi_{xy}$ 是沿 $y$ 方向穿过单位面积的 $x$ 方向动量通量。液体的 $D$ 比气体小四个量级，但 $\kappa$ 反而更大，因为液体传热靠分子间作用力传递振动与转动能量，而不是靠平动迁移。

## 2. 平均自由程与输运系数

分子在两次碰撞之间不受干扰，携带的是上一次碰撞处的局部平衡值，撞上新的分子后就把这些量交出去。输运正是这种“局部记忆的搬运”，所以三个系数都由平均自由程与平均速率决定。

!!! abstract "定理 2.1（输运系数的平均自由程估计）"
    稀薄气体中（平均自由程 $\lambda$ 远小于容器尺度），设分子碰撞截面为 $\sigma$、数密度为 $n$、分子质量为 $m$，平均自由程与平均速率为

    $$\lambda=\frac{1}{\sqrt2\,n\sigma},\qquad \bar v=\sqrt{\frac{8kT}{\pi m}},$$

    其中 $k$ 为玻尔兹曼常数。三种输运系数可估计为

    $$D\approx\frac13\lambda\bar v,\qquad \eta\approx\frac13\rho\lambda\bar v,\qquad \kappa\approx\frac13\lambda\bar v\,C_V,$$

    其中 $\rho$ 为质量密度，$C_V$ 为单位体积定容热容（$\mathrm{J/(m^3\cdot K)}$），不是摩尔热容 $C_{V,m}$。

??? note "推导"
    **要证**：三条估计式。

    **已知**：$\lambda=1/(\sqrt2 n\sigma)$、$\bar v=\sqrt{8kT/(\pi m)}$；分子最后一次碰撞平均发生在距该面 $\lambda\cos\theta$ 处（$\theta$ 为速度与法向的夹角）；速度方向各向同性，故 $\langle\cos^2\theta\rangle=1/3$。

    **第一步（携带的偏离）**：设被输运量的密度为 $\psi(y)$。速率为 $\bar v$、与法向成 $\theta$ 角的分子最后碰撞于 $y-\lambda\cos\theta$，携带 $\psi(y-\lambda\cos\theta)\approx \psi(y)-\lambda\cos\theta\,\psi'(y)$；零阶项对上下半球的积分相消。

    **第二步（通量与各向同性平均）**：穿过单位面积的分子通量量级为 $\frac14 n\bar v$；通量中的 $\cos\theta$ 因子与位移中的 $\lambda\cos\theta$ 相乘，按 $\langle\cos^2\theta\rangle=1/3$ 平均，量级上得 $J\approx\frac13 n\bar v\lambda[-\psi'(y)]$（略去量级为 $1$ 的系数）。取 $\psi=n$ 得 $D=\frac13\lambda\bar v$；取 $\psi=\rho v_x$（分子携带 $mv_x$）得 $\eta=\frac13\rho\lambda\bar v$；取 $\psi=C_VT$（碰撞使能量在局部重新分配）得 $\kappa=\frac13\lambda\bar vC_V$。

    **结论**：$D\approx\frac13\lambda\bar v$、$\eta\approx\frac13\rho\lambda\bar v$、$\kappa\approx\frac13\lambda\bar vC_V$。$\square$

这些估计给出可检验的标度：升压时 $\lambda\propto1/n$ 减小，而 $\rho$ 与 $C_V$ 都 $\propto n$，故 $\eta$ 与 $\kappa$ 近似不依赖压强；$D\propto1/n$，在 $\sigma$ 近似不变时 $D\propto T^{3/2}/p$、$\eta,\kappa\propto\sqrt T$。只有当 $\lambda$ 远小于容器尺度时这些结论才成立；极低压下分子更多与器壁碰撞，$\eta$、$\kappa$ 随压强下降，估计式失效。

## 3. 相平衡与相图

密闭容器里的水蒸发到某一压强就停止，两相各占一部分体积而净蒸发为零。这不是蒸发完了，而是任何一相多拿一点物质都不会更划算；一旦偏离，物质就整体流向其中一相。

!!! abstract "定义 3.1（相平衡）"
    两相在温度 $T$、压强 $p$ 下共存且无净物质转移，称处于**相平衡**，判据为两相的化学势相等：

    $$\mu_1(T,p)=\mu_2(T,p),$$

    等价于两相的摩尔吉布斯自由能相等 $g_1=g_2$（单组分时 $\mu=g$）。满足该式的点在 $p$–$T$ 平面上构成**共存曲线**；沿曲线两相始终等势，故 $\mathrm{d}\mu_1=\mathrm{d}\mu_2$，这是第 4 节导出斜率的出发点。

!!! abstract "定义 3.2（相图、潜热与相律）"
    把共存曲线画在 $p$–$T$ 平面上即得**相图**：液–气线（蒸汽压曲线）、固–液线（熔解线）、固–气线（升华线）交汇于**三相点**，液–气线终止于**临界点**（第 5 节）。一级相变中两相的摩尔熵 $s_1,s_2$ 与摩尔体积 $V_{m,1},V_{m,2}$ 跃变，摩尔潜热

    $$L=T(s_2-s_1)>0 .$$

    单组分系统 $c=1$ 的相律为 $f=2+c-\varphi=3-\varphi$（$\varphi$ 为相数，$f$ 为自由度）：单相区 $\varphi=1$ 有 $f=2$，$T$ 与 $p$ 可独立改变；共存曲线 $\varphi=2$ 有 $f=1$，只能沿曲线移动；三相点 $\varphi=3$ 有 $f=0$，温度和压强都被唯一确定。

几种物质的三相点与临界常数如下（数据为实测值，$T$ 用热力学温度、$p$ 用绝对压强）：

| 物质 | 三相点 $T\ /\ \mathrm{K}$ | 三相点 $p\ /\ \mathrm{kPa}$ | 临界温度 $T_c\ /\ \mathrm{K}$ | 临界压强 $p_c\ /\ \mathrm{MPa}$ |
| :--- | ---: | ---: | ---: | ---: |
| 水 | $273.16$ | $0.611$ | $647.1$ | $22.06$ |
| 二氧化碳 | $216.6$ | $518$ | $304.1$ | $7.38$ |
| 氮 | $63.1$ | $12.5$ | $126.2$ | $3.39$ |

三类曲线形态差别很大：液–气线陡峭且向上加速，在临界点处水平收束；固–液线近乎竖直，因为熔化时体积变化只有百分之几。多数物质熔化时体积膨胀（$\Delta V_m>0$），故熔解线斜率为正、加压使熔点升高；冰、铋、锑是例外，冰的摩尔体积比水大，$\Delta V_m=V_{m,\text{水}}-V_{m,\text{冰}}<0$，熔解线斜率为负，加压反而使冰熔化。

## 4. Clapeyron 与 Clausius–Clapeyron 方程

相图上曲线的斜率不是任意的：两相共存时，温度变一点，压强也必须按固定比例跟着变，比例由两相的熵差与体积差唯一决定。这把相图从定性图像变成可以计算共存曲线的工具。

!!! abstract "定理 4.1（Clapeyron 方程）"
    对一级相变的共存曲线，$L=T(s_2-s_1)>0$。定义 $\Delta V_m=V_{m,2}-V_{m,1}$（带符号），则

    $$\frac{\mathrm{d}p}{\mathrm{d}T}=\frac{L}{T\,\Delta V_m}=\frac{s_2-s_1}{V_{m,2}-V_{m,1}}.$$

    $L$ 为摩尔潜热。液–气与固–气共存时 $\Delta V_m>0$，曲线斜率为正；冰熔化时 $\Delta V_m<0$，熔解线斜率为负。此式只适用于一级相变共存曲线。

??? note "推导"
    **要证**：$\mathrm{d}p/\mathrm{d}T=L/[T(V_{m,2}-V_{m,1})]$。

    **已知**：相平衡判据 $\mu_1=\mu_2$ 及沿曲线 $\mathrm{d}\mu_1=\mathrm{d}\mu_2$（定义 3.1）；摩尔吉布斯自由能的微分 $\mathrm{d}g=-s\,\mathrm{d}T+V_m\,\mathrm{d}p$，且 $\mu=g$；潜热 $L=T(s_2-s_1)$（定义 3.2）。

    **第一步（沿曲线微分）**：由 $-s_1\mathrm{d}T+V_{m,1}\mathrm{d}p=-s_2\mathrm{d}T+V_{m,2}\mathrm{d}p$，移项得 $(V_{m,2}-V_{m,1})\mathrm{d}p=(s_2-s_1)\mathrm{d}T$。

    **第二步（整理）**：相除得 $\mathrm{d}p/\mathrm{d}T=(s_2-s_1)/(V_{m,2}-V_{m,1})$，再用 $L=T(s_2-s_1)$ 把熵差换成 $L/T$。

    **结论**：$\mathrm{d}p/\mathrm{d}T=L/[T(V_{m,2}-V_{m,1})]$，斜率由潜热与带符号的体积差完全确定。$\square$

!!! abstract "定理 4.2（Clausius–Clapeyron 方程）"
    液–气或固–气共存时，若蒸气视为理想气体、忽略凝聚相的摩尔体积，则

    $$\frac{\mathrm{d}\ln p}{\mathrm{d}T}=\frac{L}{RT^2},\qquad \ln\frac{p_2}{p_1}=-\frac{L}{R}\Big(\frac{1}{T_2}-\frac{1}{T_1}\Big),$$

    其中 $R$ 为摩尔气体常数。第二式在 $L$ 近似为常数的温区内成立，等价形式为 $p=p_0e^{-L/(RT)}$。蒸汽压随温度指数上升，这是液–气线陡峭的原因。

??? note "推导"
    **要证**：$\mathrm{d}\ln p/\mathrm{d}T=L/(RT^2)$ 与积分式。

    **已知**：定理 4.1；蒸气 $V_{m,2}\approx RT/p$ 且 $V_{m,1}\ll V_{m,2}$；讨论温区内 $L$ 近似为常数。

    **第一步（代入）**：$\mathrm{d}p/\mathrm{d}T=L/(T\cdot RT/p)=pL/(RT^2)$，两端同除以 $p$ 得 $\mathrm{d}\ln p/\mathrm{d}T=L/(RT^2)$。

    **第二步（积分）**：$\mathrm{d}\ln p=(L/R)\,\mathrm{d}T/T^2=-(L/R)\,\mathrm{d}(1/T)$，从 $T_1$ 积到 $T_2$ 即得 $\ln(p_2/p_1)=-(L/R)(1/T_2-1/T_1)$。

    **结论**：两个公式成立，积分式要求 $L$ 近似不变。$\square$

以水为例，$100\ ^\circ\mathrm{C}$ 附近 $\mathrm{d}p/\mathrm{d}T\approx3.5\ \mathrm{kPa/K}$，即压强每升 $3.5\ \mathrm{kPa}$ 沸点才升 $1\ \mathrm{K}$；$2\ \mathrm{atm}$ 时沸点 $\approx120\ ^\circ\mathrm{C}$，海拔三千米（$\approx70\ \mathrm{kPa}$）处水在 $\approx90\ ^\circ\mathrm{C}$ 沸腾。冰的 $\mathrm{d}T/\mathrm{d}p\approx-7\times10^{-8}\ \mathrm{K/Pa}$，每增加 $1\ \mathrm{MPa}$ 冰点降低 $\approx0.07\ \mathrm{K}$。

## 5. 临界点与对应态

液–气共存线不能无限向上延伸：升温时液体膨胀、蒸气变密，两相在一点相遇，界面与潜热同时消失，再往上就不再有“液”与“气”的区别。这里等温线出现水平拐点，van der Waals 状态方程能给出临界参数与约化方程。

!!! abstract "定义 5.1（临界点）"
    液–气共存线的终点 $(T_c,p_c,V_{m,c})$ 称**临界点**。此处等温线出现拐点，两相不可区分：

    $$\Big(\frac{\partial p}{\partial V_m}\Big)_T=0,\qquad \Big(\frac{\partial^2p}{\partial V_m^2}\Big)_T=0 .$$

    临界点处两相的熵与体积都不再跃变，是气–液临界这类连续相变的原型。

!!! abstract "定理 5.1（van der Waals 气体的临界参数）"
    van der Waals 状态方程 $(p+a/V_m^2)(V_m-b)=RT$（$a,b$ 为与温度无关的常数）的等温线满足定义 5.1 的双条件，给出

    $$V_{m,c}=3b,\qquad p_c=\frac{a}{27b^2},\qquad T_c=\frac{8a}{27Rb},\qquad Z_c=\frac{p_cV_{m,c}}{RT_c}=\frac38 .$$

    $Z_c$ 为临界压缩因子。

??? note "推导"
    **要证**：四个临界量。

    **已知**：$p=RT/(V_m-b)-a/V_m^2$；临界点条件（定义 5.1）；$a,b$ 与温度无关。

    **第一步（一阶导）**：$(\partial p/\partial V_m)_T=-RT/(V_m-b)^2+2a/V_m^3=0$，得 $RT=2a(V_m-b)^2/V_m^3$。

    **第二步（二阶导）**：$(\partial^2p/\partial V_m^2)_T=2RT/(V_m-b)^3-6a/V_m^4=0$，得 $RT=3a(V_m-b)^3/V_m^4$；与第一步相除得 $2=3(V_m-b)/V_m$，即 $V_{m,c}=3b$。

    **第三步（回代）**：代入第一步得 $T_c=8a/(27Rb)$，再代回状态方程得 $p_c=a/(27b^2)$，故 $Z_c=p_cV_{m,c}/(RT_c)=3/8$。

    **结论**：$V_{m,c}=3b$、$p_c=a/(27b^2)$、$T_c=8a/(27Rb)$、$Z_c=3/8$。$\square$

!!! abstract "定理 5.2（对应态定律）"
    用约化变量 $T_r=T/T_c$、$p_r=p/p_c$、$v_r=V_m/V_{m,c}$ 表示，van der Waals 方程中的物质常数全部消去：

    $$p_r=\frac{8T_r}{3v_r-1}-\frac{3}{v_r^2}.$$

    两种物质只要 $T_r$、$p_r$ 相同，则 $v_r$ 与压缩因子 $Z=pV_m/(RT)$ 近似相同，即**对应态定律**（law of corresponding states）。这是近似：实测 $Z_c\approx0.23\text{–}0.31$ 而非 $3/8$，偏差源于真实分子间势并非“刚球+均匀吸引”。

??? note "推导"
    **要证**：约化方程与对应态关系。

    **已知**：定理 5.1 与 $(p+a/V_m^2)(V_m-b)=RT$。

    **第一步（代入约化变量）**：令 $p=p_cp_r$、$V_m=V_{m,c}v_r$、$T=T_cT_r$，并用定理 5.1 消去 $p_c,V_{m,c},T_c$，整理得 $p_r=8T_r/(3v_r-1)-3/v_r^2$。

    **第二步（读出普适性）**：方程不含 $a,b$，故相同 $T_r,p_r$ 给出相同 $v_r$；又因 van der Waals 模型对所有物质给出 $Z_c=3/8$，$Z=Z_c p_rv_r/T_r$ 也相同。

    **结论**：约化方程普适，对应态定律在 van der Waals 模型的精度内成立。$\square$

$T<T_c$ 时 van der Waals 等温线的中段 $\partial p/\partial V_m>0$ 违反力学稳定性，实际相变沿水平线 $p=p_0$ 跳过该段；共存压强 $p_0$ 由 **Maxwell 等面积构造**定出（$p_{\text{vdW}}$ 为 van der Waals 方程给出的压强）：

$$\int_{V_{m,1}}^{V_{m,2}}\big(p_{\text{vdW}}-p_0\big)\,\mathrm{d}V_m=0 .$$

水平线与不稳定区之间的两段（$\partial p/\partial V_m<0$ 但压强偏离 $p_0$）力学稳定、整体却会分解，其延迟机制见第 6 节。

## 6. 过冷、过热与亚稳态

缓慢降温的纯净水可以在 $0\ ^\circ\mathrm{C}$ 以下保持液态，云中的水滴在 $-20\ ^\circ\mathrm{C}$ 仍普遍存在。原因不是热力学判据失效，而是新相必须先长出来，小核要把很大一块界面能付出去。

!!! abstract "定义 6.1（亚稳态、过冷与过热）"
    系统处于单相区、但自由能高于另一相的均相状态称**亚稳态**（metastable）。缓慢降温到共存线以下仍不凝结的蒸气称**过饱和**，降到熔点以下仍不结冰的液体称**过冷**（supercooled），加热到沸点以上仍未沸腾的液体称**过热**（superheated）。亚稳态由成核延迟，越过不稳定极限（$\partial p/\partial V_m>0$ 的边界）后均相态失去局部稳定性，分解立即发生。

!!! abstract "定理 6.1（均匀成核的临界核与势垒）"
    设新相与旧相的比界面能为 $\gamma$，单位体积新相释放的自由能为 $\Delta g>0$，则半径为 $r$ 的球形核引起的自由能变化为

    $$\Delta G(r)=4\pi r^2\gamma-\frac43\pi r^3\Delta g,$$

    它在 $r^*=2\gamma/\Delta g$ 处取极大值，势垒

    $$\Delta G^*=\frac{16\pi\gamma^3}{3\Delta g^2}.$$

    $r<r^*$ 的核长大则自由能升高，只能靠涨落存在；$r>r^*$ 的核自发长大。成核率正比于 $e^{-\Delta G^*/(kT)}$，故相变是否被“卡住”由势垒高度决定。

??? note "推导"
    **要证**：$r^*=2\gamma/\Delta g$ 与 $\Delta G^*=16\pi\gamma^3/(3\Delta g^2)$。

    **已知**：表面能贡献 $4\pi r^2\gamma$、体自由能贡献 $-\frac43\pi r^3\Delta g$；$\gamma,\Delta g$ 与 $r$ 无关。

    **第一步（求极值）**：$\mathrm{d}\Delta G/\mathrm{d}r=8\pi r\gamma-4\pi r^2\Delta g=0$，得 $r^*=2\gamma/\Delta g$（$r=0$ 为另一根）。

    **第二步（判极大）**：$\mathrm{d}^2\Delta G/\mathrm{d}r^2|_{r^*}=8\pi\gamma-8\pi r^*\Delta g=-8\pi\gamma<0$，故 $r^*$ 是势垒顶。

    **第三步（代回）**：$\Delta G^*=4\pi r^{*2}\gamma-\frac43\pi r^{*3}\Delta g=\dfrac{16\pi\gamma^3}{\Delta g^2}-\dfrac{32\pi\gamma^3}{3\Delta g^2}=\dfrac{16\pi\gamma^3}{3\Delta g^2}$。

    **结论**：$r^*=2\gamma/\Delta g$、$\Delta G^*=\dfrac{16\pi\gamma^3}{3\Delta g^2}$。$\square$

过冷度 $\Delta T$（偏离共存温度的幅度）提供 $\Delta g\approx s_V\Delta T$，其中 $s_V$ 为单位体积熵差，量级 $L/(TV_m)$，于是 $\Delta G^*\propto\gamma^3/\Delta g^2\propto1/\Delta T^2$：过冷度加倍，势垒降到四分之一，成核率呈数量级上升。这解释了纯净水可过冷到 $\approx-39\ ^\circ\mathrm{C}$ 才均匀成核，云雾常靠尘埃、离子等**凝结核**（非均匀成核，有效界面能大幅降低）才能形成，以及过热液滴对极小的扰动就剧烈沸腾。

## 例题

!!! example "例 2.1（由平均自由程估计空气的输运系数）"
    空气在 $300\ \mathrm{K}$、$1\ \mathrm{atm}$ 下，取 $\sigma=0.43\ \mathrm{nm^2}$、$m=4.8\times10^{-26}\ \mathrm{kg}$、$\rho=1.18\ \mathrm{kg/m^3}$、$C_V=8.6\times10^{2}\ \mathrm{J/(m^3\cdot K)}$。估计 $\lambda$、$\bar v$、$D$、$\eta$、$\kappa$，并与实测的 $D=2.0\times10^{-5}\ \mathrm{m^2/s}$、$\eta=1.8\times10^{-5}\ \mathrm{Pa\cdot s}$、$\kappa=0.026\ \mathrm{W/(m\cdot K)}$ 比较。

??? note "解答"
    **第一步（数密度与平均自由程）**：$n=p/(kT)=1.01\times10^{5}/(1.381\times10^{-23}\times300)\approx2.4\times10^{25}\ \mathrm{m^{-3}}$，$\lambda=1/(\sqrt2 n\sigma)\approx6.7\times10^{-8}\ \mathrm{m}$。

    **第二步（平均速率）**：$\bar v=\sqrt{8kT/(\pi m)}\approx4.7\times10^{2}\ \mathrm{m/s}$。

    **第三步（三个系数）**：$D\approx\frac13\lambda\bar v\approx1.1\times10^{-5}\ \mathrm{m^2/s}$，$\eta\approx\frac13\rho\lambda\bar v\approx1.2\times10^{-5}\ \mathrm{Pa\cdot s}$，$\kappa\approx\frac13\lambda\bar vC_V\approx9.1\times10^{-3}\ \mathrm{W/(m\cdot K)}$。

    **第四步（与实测比较）**：三者与实测同量级；$D$ 约为实测值的一半，$\eta$ 偏小约三成，$\kappa$ 偏小约三倍。偏差来自“硬球、瞬时传能”假设：真实碰撞中平动能还要在转动自由度间分配（Eucken 修正因子 $\approx1.9$），分子间吸引也改变碰撞与传能过程。

!!! example "例 4.1（冰水共存与熔解线负斜率）"
    $0\ ^\circ\mathrm{C}$ 时冰与水的摩尔体积分别为 $1.96\times10^{-5}$ 与 $1.80\times10^{-5}\ \mathrm{m^3/mol}$，熔化热 $L=6.0\ \mathrm{kJ/mol}$。说明为何此时两相的化学势相等，并求熔解线的 $\mathrm{d}T/\mathrm{d}p$，判断压强增加 $1\ \mathrm{MPa}$ 时冰点的变化。

??? note "解答"
    共存即两相平衡；由定义 3.1，$\mu_{\text{冰}}=\mu_{\text{水}}$（等价于 $g_{\text{冰}}=g_{\text{水}}$）。若两者不等，物质会从化学势高的一相流向低的一相，直到净转移停止。取相 1 为冰、相 2 为水，$\Delta V_m=V_{m,\text{水}}-V_{m,\text{冰}}=-1.6\times10^{-6}\ \mathrm{m^3/mol}<0$。

    取 $T\approx273\ \mathrm{K}$，由定理 4.1，$\mathrm{d}p/\mathrm{d}T=L/(T\Delta V_m)=6.0\times10^{3}/(273\times(-1.6\times10^{-6}))\approx-1.4\times10^{7}\ \mathrm{Pa/K}$，故 $\mathrm{d}T/\mathrm{d}p\approx-7.3\times10^{-8}\ \mathrm{K/Pa}$。压强增加 $1\ \mathrm{MPa}$，冰点降低 $\approx0.073\ \mathrm{K}$；负斜率来自 $\Delta V_m<0$ 与 $L>0$。

## 习题

1. 某气体在 $1\ \mathrm{atm}$ 下 $\eta=1.8\times10^{-5}\ \mathrm{Pa\cdot s}$、$\kappa=0.026\ \mathrm{W/(m\cdot K)}$、$D=2.0\times10^{-5}\ \mathrm{m^2/s}$。把压强降到 $0.02\ \mathrm{atm}$（平均自由程仍远小于容器尺寸），三个系数各变为几倍？
2. 过冷蒸气中取 $\gamma=0.020\ \mathrm{J/m^2}$、$\Delta g=1.0\times10^{8}\ \mathrm{J/m^3}$（$T=250\ \mathrm{K}$）。求临界核半径与成核势垒，并与 $kT$ 比较。

??? note "习题答案"
    **1.** 压强降低使 $n$ 降为原来的 $0.02$，$\lambda\propto1/n$ 增大 $50$ 倍。$\eta\approx\frac13\rho\lambda\bar v$ 与 $\kappa\approx\frac13\lambda\bar vC_V$ 中 $\rho\propto n$、$C_V\propto n$ 与 $\lambda\propto1/n$ 相消，故 $\eta$、$\kappa$ 不变（仍为 $1.8\times10^{-5}\ \mathrm{Pa\cdot s}$ 与 $0.026\ \mathrm{W/(m\cdot K)}$）；$D\approx\frac13\lambda\bar v\propto1/n$ 增大 $50$ 倍，$\approx1.0\times10^{-3}\ \mathrm{m^2/s}$。

    **2.** $r^*=2\gamma/\Delta g=2\times0.020/(1.0\times10^{8})=4.0\times10^{-10}\ \mathrm{m}$（$\approx0.4\ \mathrm{nm}$，分子间距量级）；$\Delta G^*=16\pi\gamma^3/(3\Delta g^2)=16\pi\times(0.020)^3/(3\times(1.0\times10^{8})^2)\approx1.3\times10^{-20}\ \mathrm{J}$。而 $kT=1.381\times10^{-23}\times250\approx3.5\times10^{-21}\ \mathrm{J}$，故 $\Delta G^*/(kT)\approx3.9$，势垒只有几个 $kT$，涨落足以越过，成核很快；若过冷度减半，$\Delta G^*$ 升为四倍，成核率大幅下降。

## 相关页面

- [热力学定律与循环](thermodynamics-laws.md)：第一、第二定律、熵与自由能判据，相平衡判据的来源。
- [气体动理论与统计分布](kinetic-theory.md)：麦克斯韦速率分布、平均自由程与能量均分，本页系数估计的基础。
- [热学](index.md)：本模块的知识地图与阅读顺序。
