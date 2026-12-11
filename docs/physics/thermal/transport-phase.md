# 输运过程与相变

均匀的系统一旦在空间上不均匀，分子的无规则运动就会把质量、能量与动量从一处搬到另一处，这类不可逆过程统称**输运过程**。当某个量的积累越过临界值，物质还会在两种物态之间整体转换，宏观上表现为相变与相图。本页先用唯象定律和平均自由程处理扩散、热传导与黏性，再用化学势相等刻画相平衡，导出 Clapeyron 与 Clausius–Clapeyron 方程，最后讨论临界点、对应态以及过冷、过热的亚稳态。

!!! tip "前置与后续"
    - 前置：[热力学定律](thermodynamics-laws.md)中的第一、第二定律与化学势，[气体动理论](kinetic-theory.md)中的麦克斯韦速率分布与平均自由程。
    - 后续：扩散的随机模型见[Brown 运动](../../math/probability/brownian.md)，扩散方程的求解见[数学物理方程](../../math/math-physics/pde-modeling.md)；本模块的知识地图见[热学](index.md)。

## 1. 三种输运现象与唯象定律

平衡态下每个强度量处处相同，一旦出现梯度，系统就沿着“抹平梯度”的方向产生净流量。唯象上，这个流量只由梯度的大小与方向决定，比例系数由分子层面决定。

!!! abstract "定义 1.1（扩散、热传导与黏性的唯象定律）"
    设数密度 $n$、温度 $T$、流速 $\boldsymbol v$ 在空间上不均匀。实验表明，单位时间穿过单位垂直面积输运的量正比于相应的梯度：

    $$\boldsymbol J=-D\nabla n,\qquad \boldsymbol q=-\kappa\nabla T,\qquad \Pi_{xy}=-\eta\frac{\partial v_x}{\partial y},$$

    依次称为**扩散**、**热传导**与**黏性**（内摩擦）。系数 $D$ 为**扩散系数**（$\mathrm{m^2/s}$）、$\kappa$ 为**热导率**（$\mathrm{W/(m\cdot K)}$）、$\eta$ 为**黏度**（$\mathrm{Pa\cdot s}$）。$\Pi_{xy}$ 是沿 $y$ 方向穿过单位面积的 $x$ 方向动量通量，反作用在流体上的切应力为 $\tau_{xy}=\eta\,\partial v_x/\partial y$。三式可统一写成 $\boldsymbol J=-K\nabla\varphi$：通量总从高势流向低势，负号表示“逆梯度”。

!!! abstract "定义 1.2（输运方程与普朗特数）"
    把通量代入质量、能量与动量的守恒律，得到三个同形的扩散型方程：

    $$\frac{\partial n}{\partial t}=D\nabla^2n,\qquad \frac{\partial T}{\partial t}=a\nabla^2T,\qquad \frac{\partial\boldsymbol v}{\partial t}=\nu\nabla^2\boldsymbol v,$$

    其中 $a=\kappa/(\rho c_p)$ 为**热扩散率**、$\nu=\eta/\rho$ 为**运动黏度**。由此得到两个无量纲数：**普朗特数** $Pr=\nu/a=\eta c_p/\kappa$ 与**施密特数** $Sc=\nu/D$。$Pr\sim1$ 意味着同一批分子在搬运动量的同时也搬运着能量。

三种输运的强弱由介质决定，气体与液体差别极大：

| 介质（$300\ \mathrm{K}$） | $D\ /\ \mathrm{m^2\cdot s^{-1}}$ | $\kappa\ /\ \mathrm{W\cdot m^{-1}\cdot K^{-1}}$ | $\eta\ /\ \mathrm{Pa\cdot s}$ |
| :--- | ---: | ---: | ---: |
| 空气（$1\ \mathrm{atm}$） | $2\times10^{-5}$ | $0.026$ | $1.8\times10^{-5}$ |
| 水 | $2\times10^{-9}$ | $0.61$ | $1.0\times10^{-3}$ |

液体的 $D$ 比气体小四个量级，因为分子紧挨着、每次“搬运”只前进一个分子间距；但液体的 $\kappa$ 与气体同量级甚至更大，说明液体传热并不靠平动迁移，而是靠分子间作用力把振动与转动能量直接传下去。

## 2. 平均自由程与输运系数

分子在两次碰撞之间的行程里不受干扰，因而携带的是“上一次碰撞处”的局部平衡值；一旦撞上新位置的分子，就把这些量交出去。输运正是这种“局部记忆的搬运”，所以三个系数都只由平均自由程与平均速率决定。

!!! abstract "定理 2.1（输运系数的平均自由程估计）"
    稀薄气体中设分子碰撞截面为 $\sigma$、数密度为 $n$、质量为 $m$，则平均自由程与平均速率为

    $$\lambda=\frac{1}{\sqrt{2}\,n\sigma},\qquad \bar v=\sqrt{\frac{8kT}{\pi m}},$$

    三种输运系数都可由 $\lambda\bar v$ 估计：

    $$D\approx\frac13\lambda\bar v,\qquad \eta\approx\frac13\rho\lambda\bar v,\qquad \kappa\approx\frac13\lambda\bar v\,C_V ,$$

    其中 $\rho$ 为质量密度，$C_V$ 为单位体积的定容热容。

??? note "推导"
    **要证**：三条估计式。

    **已知**：(1) 平均自由程 $\lambda=1/(\sqrt2 n\sigma)$ 与平均速率 $\bar v=\sqrt{8kT/(\pi m)}$；(2) 穿过某个面的分子，其最后一次碰撞平均发生在该面外 $\lambda\cos\theta$ 处（$\theta$ 为速度与法向的夹角）；(3) 速度方向各向同性，故 $\langle\cos^2\theta\rangle=1/3$。

    **第一步**（携带的偏离）：设被输运量的密度为 $f(y)$。速度为 $\bar v$、与法向成 $\theta$ 角的分子最后碰撞在 $y-\lambda\cos\theta$，它携带的值是 $f(y-\lambda\cos\theta)\approx f(y)-\lambda\cos\theta\,f'(y)$；零阶项 $f(y)$ 对上下两半球的积分相互抵消。

    **第二步**（通量）：单位时间穿过单位面积、方向在 $d\Omega$ 内的分子数为 $\frac14 n\bar v\cos\theta\,d\Omega$，对上半球积分 $\cos\theta$ 得因子 $\frac13$，于是 $J=\frac13 n\bar v\lambda\,[-f'(y)]$。取 $f=n$ 得 $D=\frac13\lambda\bar v$；取 $f=\rho v_x$（分子携带 $mv_x$，密度为 $\rho$）得 $\eta=\frac13\rho\lambda\bar v$；取 $f=C_VT$（分子间碰撞使能量重新分配、局部给出 $C_VT$）得 $\kappa=\frac13\lambda\bar v\,C_V$。

    **第三步**（化简）：三式同含 $\lambda\bar v$，差别只在被输运的密度是什么。

    **结论**：$D\approx\frac13\lambda\bar v$、$\eta\approx\frac13\rho\lambda\bar v$、$\kappa\approx\frac13\lambda\bar v\,C_V$。$\square$

这三条估计立刻给出一系列可检验的预言：

- **黏度与热导率不依赖压强**。升压时 $\lambda\propto1/n$ 减小，而 $\rho$ 与 $C_V$ 都 $\propto n$，恰好抵消；抽掉一半空气，$\eta$ 与 $\kappa$ 不变。这与“气体越稀传输越差”的直觉相反，实验却证实了它（直到 $\lambda$ 与容器尺度相当）。
- **扩散系数反比于压强**。$D\propto1/n\propto T/p$，真空中的扩散极慢，需要抽高真空才能避免残余气体的污染。
- **温度依赖**：由 $\bar v\propto\sqrt T$ 得 $\eta,\kappa\propto\sqrt T$，$D\propto T^{3/2}/p$（碰撞截面随温度变化不大时）。
- **稀薄到极致的反常**：当 $\lambda$ 增长到与器壁间距相当时，分子更多与壁碰撞而非彼此碰撞，$\eta$ 与 $\kappa$ 随压强下降，这是动理论给出的另一条边界。

以空气为例，$300\ \mathrm{K}$ 时 $\lambda\approx7\times10^{-8}\ \mathrm{m}$、$\bar v\approx4.7\times10^{2}\ \mathrm{m/s}$，估计值 $D\approx1\times10^{-5}$、$\eta\approx1.3\times10^{-5}$、$\kappa\approx9\times10^{-3}$，与实测的 $2.0\times10^{-5}$、$1.8\times10^{-5}$、$0.026$ 都在同一量级，$\kappa$ 的偏差来自内自由度与分子间吸引。

## 3. 相平衡与相图

密闭瓶里的水蒸发到某个压强就停下，两相各占一部分体积而净蒸发为零。这不是“蒸发完了”，而是两相的化学势相等：任何一相多拿一点物质都不会更划算。一旦温度或压强偏离这条等势线，物质就整体流向其中一相。

!!! abstract "定义 3.1（相平衡）"
    两相在温度 $T$、压强 $p$ 下共存且无净物质转移，称处于**相平衡**，判据是两相的化学势相等：

    $$\mu_1(T,p)=\mu_2(T,p),$$

    等价地，两相的摩尔吉布斯函数相等，$g_1=g_2$。满足该方程的点在 $p$–$T$ 平面上构成**共存曲线**；沿曲线移动时两相始终等势，故 $d\mu_1=d\mu_2$，这是下一节推导斜率的出发点。

!!! abstract "定义 3.2（相图、潜热与相律）"
    把共存曲线画在 $p$–$T$ 平面上即得**相图**：液–气共存线（蒸汽压曲线）、固–液（熔解线）、固–气（升华线）交汇于**三相点**，液–气线终止于**临界点**。一级相变中两相的熵与体积跃变，每摩尔**潜热**为 $L=T\Delta s=\Delta h$。单组分系统的自由度由相律给出：

    $$f=2+c-\varphi=3-\varphi,$$

    单相区 $\varphi=1$ 有 $f=2$，$T$ 与 $p$ 可独立改变；共存曲线 $\varphi=2$ 只有 $f=1$，只能沿曲线移动；三相点 $\varphi=3$ 则 $f=0$，温度和压强都被唯一确定。

| 物质 | 三相点 $T\ /\ \mathrm{K}$ | 三相点 $p\ /\ \mathrm{kPa}$ | 临界温度 $/\ \mathrm{K}$ | 临界压强 $/\ \mathrm{MPa}$ |
| :--- | ---: | ---: | ---: | ---: |
| 水 | $273.16$ | $0.611$ | $647.1$ | $22.06$ |
| 二氧化碳 | $216.6$ | $518$ | $304.1$ | $7.38$ |
| 氮 | $63.1$ | $12.5$ | $126.2$ | $3.39$ |

三类曲线的形态差别很大：液–气线陡峭且向上加速（蒸汽压随温度指数上升），在临界点处水平收束；固–液线近乎竖直，因为熔化时体积变化只有百分之几。多数物质升温时膨胀，熔化要“撑开”，故熔解线斜率为正、加压使熔点升高；水、铋、锑是例外，冰的摩尔体积比水大，熔解线负斜率，加压反而促使其融化——滑冰时冰面出现水膜，这一反常正是经典解释之一。

## 4. Clapeyron 与 Clausius–Clapeyron 方程

相图上曲线的斜率不是任意的：两相共存时，温度变一点、压强也必须按固定比例跟着变，比例由两相的熵差与体积差唯一决定。这把相图从“定性图像”变成可以计算的工具。

!!! abstract "定理 4.1（Clapeyron 方程）"
    一级相变共存曲线的斜率为

    $$\frac{dp}{dT}=\frac{L}{T\,(v_2-v_1)}=\frac{s_2-s_1}{v_2-v_1},$$

    其中 $L=T(s_2-s_1)$ 为摩尔潜热，$v_1$、$v_2$ 为两相的摩尔体积。

??? note "推导"
    **要证**：$dp/dT=L/[T(v_2-v_1)]$。

    **已知**：(1) 相平衡判据 $\mu_1=\mu_2$，沿共存曲线有 $d\mu_1=d\mu_2$（定义 3.1）；(2) 摩尔吉布斯函数的微分 $dg=-s\,dT+v\,dp$，且 $\mu=g$；(3) 潜热定义 $L=T(s_2-s_1)$（定义 3.2）。

    **第一步**（沿曲线微分）：由 $-s_1dT+v_1dp=-s_2dT+v_2dp$，移项得 $(v_2-v_1)dp=(s_2-s_1)dT$。

    **第二步**（整理）：相除即 $dp/dT=(s_2-s_1)/(v_2-v_1)$，再用 (3) 把熵差换成 $L/T$。

    **第三步**（化简到气液相变）：若第二相是蒸气且 $v_2\gg v_1$，斜率只由 $L$、$T$ 与 $v_2$ 决定，代入理想气体 $v_2=RT/p$ 即得定理 4.2。

    **结论**：$dp/dT=L/[T(v_2-v_1)]$，斜率由潜热与体积差完全确定。$\square$

!!! abstract "定理 4.2（Clausius–Clapeyron 方程）"
    液–气或固–气共存时，若蒸气视为理想气体、忽略凝聚相体积，则

    $$\frac{d\ln p}{dT}=\frac{L}{RT^2},\qquad \ln\frac{p_2}{p_1}=-\frac{L}{R}\Big(\frac{1}{T_2}-\frac{1}{T_1}\Big),$$

    后者在 $L$ 近似为常数的温区内成立，等价形式为 $p=p_0e^{-L/(RT)}$。蒸汽压随温度指数上升，这正是液–气线陡峭的原因。

??? note "推导"
    **要证**：$d\ln p/dT=L/(RT^2)$ 及积分式。

    **已知**：(1) Clapeyron 方程 $dp/dT=L/[T(v_2-v_1)]$（定理 4.1）；(2) 凝聚相的摩尔体积远小于蒸气，$v_2\approx RT/p$；(3) 在讨论的温区内 $L$ 近似为常数。

    **第一步**（代入）：$dp/dT=L/(T\cdot RT/p)=pL/(RT^2)$，两端同除以 $p$ 得 $d\ln p/dT=L/(RT^2)$。

    **第二步**（改写与积分）：由 $d\ln p=\dfrac{L}{R}\dfrac{dT}{T^2}=-\dfrac{L}{R}d\Big(\dfrac1T\Big)$，把 $T_1$ 到 $T_2$ 的积分写出来，得 $\ln p$ 的变化量。

    **第三步**（代回）：整理为 $\ln(p_2/p_1)=-\dfrac{L}{R}\big(1/T_2-1/T_1\big)$，即得结果；取 $p_1=p_0$、$T_1\to\infty$ 的形式即 $p\propto e^{-L/(RT)}$。

    **结论**：$\dfrac{d\ln p}{dT}=\dfrac{L}{RT^2}$，$\ln\dfrac{p_2}{p_1}=-\dfrac{L}{R}\Big(\dfrac{1}{T_2}-\dfrac{1}{T_1}\Big)$。$\square$

两个方程合起来能把相图算出来。在 $100\ ^\circ\mathrm{C}$ 附近水的 $dp/dT\approx3.5\ \mathrm{kPa/K}$，即压强每升 $3.5\ \mathrm{kPa}$ 沸点才升 $1\ ^\circ\mathrm{C}$；$2\ \mathrm{atm}$ 的高压锅沸点约 $120\ ^\circ\mathrm{C}$，而海拔三千米处气压约 $70\ \mathrm{kPa}$，水在 $90\ ^\circ\mathrm{C}$ 就沸腾了。反过来，水的熔解线斜率为负：由 $v_\text{液}>v_\text{冰}$、$L>0$ 得 $dp/dT<0$，$dT/dp\approx-7\times10^{-8}\ \mathrm{K/Pa}$，每增加 $1\ \mathrm{MPa}$ 冰点降低约 $0.07\ \mathrm{K}$。

## 5. 临界点与对应态

液–气线不能无限向上延伸：温度升高时液体膨胀、蒸气变密，两相密度在某一点相遇，界面与潜热同时消失，再往上就不再有“液”与“气”的区别。这一点的特殊性使临界现象成为相变的通用模型。

!!! abstract "定义 5.1（临界点）"
    液–气共存线的终点 $(T_c,p_c,v_c)$ 称**临界点**。此处等温线出现拐点，两相不可区分：

    $$\Big(\frac{\partial p}{\partial v}\Big)_T=0,\qquad \Big(\frac{\partial^2p}{\partial v^2}\Big)_T=0 .$$

    临界点附近密度的关联长度发散，光被强烈散射而出现**临界乳光**；此处两相的熵、体积都不再跃变，是连续相变（如气–液临界、铁磁居里点）的原型。

!!! abstract "定理 5.1（van der Waals 气体的临界参数）"
    状态方程 $\big(p+a/v^2\big)(v-b)=RT$ 的等温线在拐点处给出

    $$v_c=3b,\qquad p_c=\frac{a}{27b^2},\qquad T_c=\frac{8a}{27Rb},\qquad Z_c=\frac{p_cv_c}{RT_c}=\frac38 .$$

??? note "推导"
    **要证**：上述四个量。

    **已知**：(1) van der Waals 方程改写为 $p=RT/(v-b)-a/v^2$；(2) 临界点条件（定义 5.1）：一阶、二阶偏导同时为零；(3) $a$、$b$ 为与温度无关的常数。

    **第一步**（一阶导）：$\Big(\dfrac{\partial p}{\partial v}\Big)_T=-\dfrac{RT}{(v-b)^2}+\dfrac{2a}{v^3}=0$，得 $RT=2a(v-b)^2/v^3$。

    **第二步**（二阶导）：$\Big(\dfrac{\partial^2p}{\partial v^2}\Big)_T=\dfrac{2RT}{(v-b)^3}-\dfrac{6a}{v^4}=0$，得 $RT=3a(v-b)^3/v^4$；与第一步相除得 $2=3(v-b)/v$，即 $v_c=3b$。

    **第三步**（回代）：把 $v_c=3b$ 代入第一步的关系得 $T_c=8a/(27Rb)$，再代回方程得 $p_c=a/(27b^2)$。

    **第四步**（压缩因子）：$Z_c=\dfrac{p_cv_c}{RT_c}=\dfrac{a}{27b^2}\cdot3b\Big/\Big(R\cdot\dfrac{8a}{27Rb}\Big)=\dfrac38$，与 $a$、$b$ 无关。

    **结论**：$v_c=3b$、$p_c=a/(27b^2)$、$T_c=8a/(27Rb)$、$Z_c=3/8$。$\square$

!!! abstract "定理 5.2（对应态定律）"
    用约化变量 $T_r=T/T_c$、$p_r=p/p_c$、$v_r=v/v_c$ 表示，van der Waals 方程中的物质常数全部消去：

    $$p_r=\frac{8T_r}{3v_r-1}-\frac{3}{v_r^2}.$$

    **对应态定律**（law of corresponding states）：两种物质只要 $T_r$、$p_r$ 相同，则 $v_r$ 与压缩因子 $Z=pv/(RT)$ 近似相同，即约化状态方程是普适的。实验符合良好，只是实测 $Z_c\approx0.27$ 而不是 $3/8$，差别源于真实分子间势并非“刚球 + 均匀吸引”。

对应态把一个物质的相图数据用于另一物质：知道 $T_c$ 与 $p_c$ 就能画出近似的全部等温线。它也解释了惰性气体与简单分子 $Z_c$ 几乎相同的事实——分子间势的形状对各类物质相当“普适”。

在 $T<T_c$ 的 van der Waals 等温线上，中段 $\partial p/\partial v>0$（压强随体积增大而升高）违反力学稳定性，不可能实现；实际相变沿一条水平线跳过这段，其高度（共存压强）由 **Maxwell 等面积构造** 定出：

$$\int_{v_1}^{v_2}\big(p_\text{vdW}-p_0\big)\,dv=0 .$$

等面积线两侧的体积就是两相的摩尔体积。水平线与不稳定区之间的两段（$\partial p/\partial v<0$，但压强偏离共存压强：液相侧偏高、气相侧偏低）是可以短暂存在、整体上却会分解的状态，正是下一节的亚稳态。

## 6. 过冷、过热与亚稳态

缓慢降温的纯净水可以在 $0\ ^\circ\mathrm{C}$ 以下保持液态，云中的水滴在 $-20\ ^\circ\mathrm{C}$ 仍普遍存在。原因不是热力学判据失效，而是新相必须先在旧相内部“长出来”，小核要把很大一块界面能付出去。

!!! abstract "定义 6.1（亚稳态、过冷与过热）"
    系统处于单相区、但其自由能高于另一相的均相状态称**亚稳态**（metastable）。缓慢降温到共存线以下仍不凝结的蒸气称**过饱和**，过冷到熔点以下仍不结冰的液体称**过冷**（supercooled），加热到沸点以上仍未沸腾的液体称**过热**（superheated）。亚稳态只是被成核延迟，一旦形成尺寸足够的核就会迅速转换；当状态越过**不稳定极限**（spinodal，即 $\partial p/\partial v>0$ 的边界），均相态连局部稳定都失去，分解立即发生，没有延迟。

!!! abstract "定理 6.1（均匀成核的临界核与势垒）"
    设新相与旧相的比界面能为 $\gamma$，单位体积新相释放的自由能为 $\Delta g>0$，则半径为 $r$ 的球形核引起的自由能变化为

    $$\Delta G(r)=4\pi r^2\gamma-\frac43\pi r^3\Delta g,$$

    它在 $r^*=2\gamma/\Delta g$ 处取极大值

    $$\Delta G^*=\frac{16\pi\gamma^3}{3\Delta g^2},$$

    $r<r^*$ 的核长大则自由能升高，只能靠涨落勉强存在；$r>r^*$ 的核则自发长大。成核率正比于 $e^{-\Delta G^*/(kT)}$，因此相变是否容易被“卡住”由势垒高度决定。

??? note "推导"
    **要证**：$r^*=2\gamma/\Delta g$ 与 $\Delta G^*=16\pi\gamma^3/(3\Delta g^2)$。

    **已知**：(1) 表面能贡献正比于核的表面积 $4\pi r^2$、体自由能贡献正比于体积 $\frac43\pi r^3$；(2) 临界核是这两项之和的极大值点；(3) $\gamma$、$\Delta g$ 与 $r$ 无关。

    **第一步**（求极值）：$\dfrac{d\Delta G}{dr}=8\pi r\gamma-4\pi r^2\Delta g=0$，得 $r^*=2\gamma/\Delta g$，另一根 $r=0$ 是极小。

    **第二步**（判极大）：$\dfrac{d^2\Delta G}{dr^2}\Big|_{r^*}=8\pi\gamma-8\pi r^*\Delta g=-8\pi\gamma<0$，故 $r^*$ 处确实是势垒顶，越过它才是“稳定的核”。

    **第三步**（代回求值）：$\Delta G^*=4\pi r^{*2}\gamma-\frac43\pi r^{*3}\Delta g=\dfrac{16\pi\gamma^3}{\Delta g^2}-\dfrac{32\pi\gamma^3}{3\Delta g^2}=\dfrac{16\pi\gamma^3}{3\Delta g^2}$。

    **结论**：$r^*=2\gamma/\Delta g$、$\Delta G^*=\dfrac{16\pi\gamma^3}{3\Delta g^2}$。$\square$

势垒对界面能与过冷度都极敏感。过冷度 $\Delta T$ 给的是 $\Delta g\approx s\Delta T$（$s$ 为单位体积的熵差，量级 $L/(Tv)$），于是 $\Delta G^*\propto\gamma^3/\Delta T^2$：过冷度加倍，势垒降到四分之一，成核率呈数量级上升。这解释了一批熟悉的现象——纯净水可过冷到 $-39\ ^\circ\mathrm{C}$ 附近才均匀成核；云雾几乎总要靠尘埃、离子等**凝结核**（非均匀成核，界面能大幅降低）才能形成；过热液体（气泡室、过热液滴探测器）以极小的扰动触发剧烈沸腾；玻璃则是最极端的亚稳态，黏度大到用实验时间尺度根本看不到结晶。

## 例题

!!! example "例 1.1（由平均自由程估计空气的输运系数）"
    空气在 $300\ \mathrm{K}$、$1\ \mathrm{atm}$ 下，取碰撞截面 $\sigma=0.43\ \mathrm{nm^2}$、分子质量 $m=4.8\times10^{-26}\ \mathrm{kg}$、密度 $\rho=1.18\ \mathrm{kg/m^3}$、单位体积热容 $C_V=8.6\times10^{2}\ \mathrm{J/(m^3\cdot K)}$。估计 $\lambda$、$\bar v$、$D$、$\eta$、$\kappa$。

??? note "解答"
    **第一步**（数密度与平均自由程）：$n=\dfrac{p}{kT}=\dfrac{1.01\times10^{5}}{1.38\times10^{-23}\times300}\approx2.4\times10^{25}\ \mathrm{m^{-3}}$，故 $\lambda=\dfrac{1}{\sqrt2 n\sigma}=\dfrac{1}{1.41\times2.4\times10^{25}\times4.3\times10^{-19}}\approx6.9\times10^{-8}\ \mathrm{m}$。

    **第二步**（平均速率）：$\bar v=\sqrt{\dfrac{8\times1.38\times10^{-23}\times300}{\pi\times4.8\times10^{-26}}}\approx4.7\times10^{2}\ \mathrm{m/s}$，与声速同量级。

    **第三步**（三个系数）：$D\approx\dfrac13\lambda\bar v\approx\dfrac{6.9\times10^{-8}\times470}{3}\approx1.1\times10^{-5}\ \mathrm{m^2/s}$；$\eta\approx\dfrac13\rho\lambda\bar v\approx\dfrac{1.18\times6.9\times10^{-8}\times470}{3}\approx1.3\times10^{-5}\ \mathrm{Pa\cdot s}$；$\kappa\approx\dfrac13\lambda\bar vC_V\approx\dfrac{6.9\times10^{-8}\times470\times8.6\times10^{2}}{3}\approx9\times10^{-3}\ \mathrm{W/(m\cdot K)}$。

    **第四步**（与实测比较）：实测 $D=2.0\times10^{-5}$、$\eta=1.8\times10^{-5}$、$\kappa=0.026$，三者都在同一量级，$\eta$ 只差三成；$\kappa$ 偏小约三倍，因为真实分子碰撞时能量要在平动与转动之间重新分配、并不瞬间完成，且分子间吸引使能量传递有别于刚球模型，更精细的处理（Eucken 修正因子约 $1.9$）能补上大部分偏差。$\square$

!!! example "例 1.2（Clausius–Clapeyron：高原沸点与蒸汽压斜率）"
    水在 $100\ ^\circ\mathrm{C}$ 的汽化热为 $L=40.7\ \mathrm{kJ/mol}$，此时饱和蒸汽压为 $101\ \mathrm{kPa}$。求 $100\ ^\circ\mathrm{C}$ 处 $dp/dT$ 的大小，并估计气压 $70\ \mathrm{kPa}$（海拔约三千米）下的沸点。

??? note "解答"
    **第一步**（斜率）：由定理 4.2，$\dfrac{dp}{dT}=\dfrac{Lp}{RT^2}=\dfrac{4.07\times10^{4}\times1.01\times10^{5}}{8.31\times373^{2}}\approx3.5\times10^{3}\ \mathrm{Pa/K}$，即压强每升 $3.5\ \mathrm{kPa}$ 沸点才升 $1\ \mathrm{K}$。

    **第二步**（积分式）：$\ln\dfrac{p_2}{p_1}=-\dfrac{L}{R}\Big(\dfrac{1}{T_2}-\dfrac{1}{T_1}\Big)$，其中 $\dfrac{L}{R}=4.90\times10^{3}\ \mathrm{K}$，$\ln\dfrac{70}{101.3}=-0.369$。

    **第三步**（解沸点）：$\dfrac{1}{T_2}=\dfrac{1}{373}+\dfrac{0.369}{4.90\times10^{3}}=2.681\times10^{-3}+7.5\times10^{-5}=2.756\times10^{-3}\ \mathrm{K^{-1}}$，故 $T_2\approx363\ \mathrm{K}$，即约 $90\ ^\circ\mathrm{C}$。

    **第四步**（正反两用）：同一个式子也给出 $2\ \mathrm{atm}$ 时 $1/T_2=2.681\times10^{-3}-1.4\times10^{-4}$、$T_2\approx394\ \mathrm{K}$，即高压锅约 $121\ ^\circ\mathrm{C}$。高原上水在 $90\ ^\circ\mathrm{C}$ 沸腾，食物因此不易煮熟，正是蒸汽压曲线指数的直接后果。$\square$

## 习题

1. 某气体在 $1\ \mathrm{atm}$ 下 $\eta=1.8\times10^{-5}\ \mathrm{Pa\cdot s}$、$\kappa=0.026\ \mathrm{W/(m\cdot K)}$、$D=2.0\times10^{-5}\ \mathrm{m^2/s}$。把压强降到 $0.02\ \mathrm{atm}$（平均自由程仍远小于容器尺寸），三个系数各变为几倍？

2. 冰与水的摩尔体积分别为 $1.96\times10^{-5}$ 与 $1.80\times10^{-5}\ \mathrm{m^3/mol}$，熔化热 $6.0\ \mathrm{kJ/mol}$。求 $0\ ^\circ\mathrm{C}$ 处熔解线的 $dT/dp$，并判断压强增加 $1\ \mathrm{MPa}$ 时冰点变化多少。

3. 过冷蒸气中取 $\gamma=0.020\ \mathrm{J/m^2}$、$\Delta g=1.0\times10^{8}\ \mathrm{J/m^3}$（$T=250\ \mathrm{K}$）。求临界核半径与成核势垒，并与 $kT$ 比较。

??? note "习题答案"
    **1.** 平均自由程 $\lambda\propto1/n$ 增大 $50$ 倍。$\eta\approx\frac13\rho\lambda\bar v$ 中 $\rho\propto n$、$\lambda\propto1/n$ 相消，$\kappa\approx\frac13\lambda\bar vC_V$ 中 $C_V\propto n$ 同样相消，故 $\eta$、$\kappa$ 不变（仍为 $1.8\times10^{-5}\ \mathrm{Pa\cdot s}$ 与 $0.026\ \mathrm{W/(m\cdot K)}$）；而 $D\approx\frac13\lambda\bar v\propto1/n$ 增大 $50$ 倍，约 $1.0\times10^{-3}\ \mathrm{m^2/s}$。

    **2.** $\Delta v=v_\text{水}-v_\text{冰}=-1.6\times10^{-6}\ \mathrm{m^3/mol}$，由定理 4.1，$\dfrac{dp}{dT}=\dfrac{L}{T\Delta v}=\dfrac{6.0\times10^{3}}{273\times(-1.6\times10^{-6})}\approx-1.4\times10^{7}\ \mathrm{Pa/K}$，故 $\dfrac{dT}{dp}\approx-7.3\times10^{-8}\ \mathrm{K/Pa}$，即每 $\mathrm{MPa}$ 冰点降低约 $0.07\ \mathrm{K}$。正因为 $\Delta v<0$，熔解线负斜率；若用 $v_\text{冰}>v_\text{水}$ 反号，就会错误地得到“加压使熔点升高”。

    **3.** $r^*=\dfrac{2\gamma}{\Delta g}=\dfrac{2\times0.020}{1.0\times10^{8}}=4.0\times10^{-10}\ \mathrm{m}$（约 $0.4\ \mathrm{nm}$，分子间距量级）；$\Delta G^*=\dfrac{16\pi\gamma^{3}}{3\Delta g^{2}}=\dfrac{16\pi\times8.0\times10^{-6}}{3\times10^{16}}\approx1.3\times10^{-20}\ \mathrm{J}$。而 $kT=1.38\times10^{-23}\times250\approx3.5\times10^{-21}\ \mathrm{J}$，故 $\Delta G^*/kT\approx3.9$——势垒只有几个 $kT$，涨落足以越过，成核很快；若过冷度减半（$\Delta g$ 减半），按 $\Delta G^*\propto1/\Delta g^{2}$ 势垒升到四倍，成核率就下降好几个量级。

## 相关页面

- [热力学定律](thermodynamics-laws.md)：第一、第二定律、熵与化学势，相平衡判据的来源。

- [气体动理论](kinetic-theory.md)：麦克斯韦速率分布、平均自由程与能量均分，本页系数估计的基础。

- [热学](index.md)：本模块的知识地图与阅读顺序。

- [Brown 运动](../../math/probability/brownian.md)：扩散的随机过程图像与首达时间。

- [数学物理方程](../../math/math-physics/pde-modeling.md)：扩散方程与热传导方程的定解问题。
