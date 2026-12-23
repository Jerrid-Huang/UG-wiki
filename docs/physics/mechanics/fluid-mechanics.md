# 流体力学

管道中的水、机翼周围的气流与润滑膜中的油都表现为连续变形、没有固定形状。把流体视为连续介质，用质量与动量守恒写出场方程，再按黏性、压缩性与定常性逐级近似，就得到 Euler 方程、Bernoulli 定理与 Navier–Stokes 方程；能量方程见[热力学定律与循环](../thermal/thermodynamics-laws.md)。本页只讲不可压缩牛顿流体的主线，连续性、动量方程、边界层与环量依次给出。

!!! tip "前置与后续"
    - 前置：[动力学基本定理：动量、动量矩与动能](dynamics-theorems.md) 中的质量、动量与能量守恒。
    - 后续：[电磁学](../electromagnetism/index.md) 中的导电流体；[数值分析](../../math/numerical-analysis/index.md) 中的偏微分方程数值解法。

## 1. 连续介质与描述方式

真实流体由大量分子组成，只有研究尺度远大于分子间距时，才可把一团流体当作连续介质；管道、机翼绕流等都满足这种尺度分离。本节定义密度、速度场与物质导数，并用质量守恒导出连续性方程，它也是后续所有流动方程的约束。

!!! abstract "定义 1.1（连续介质假设与速度场）"
    取惯性系 $Oxyz$。当研究尺度 $L$ 远大于分子平均间距时，可引入流体的**密度** $\rho(\boldsymbol r,t)$（单位 $\mathrm{kg/m^3}$）与**速度场** $\boldsymbol v(\boldsymbol r,t)$（单位 $\mathrm{m/s}$），把流体视为连续介质，压强记为 $p(\boldsymbol r,t)$（单位 $\mathrm{Pa}$）。
    
    在固定空间点观察场量随时间变化的描述称为 **Euler 描述**；跟随同一流体质点运动的描述称为 **Lagrange 描述**。两种描述由物质导数联系：
    
    $$\frac{\mathrm D}{\mathrm Dt}=\frac{\partial}{\partial t}+\boldsymbol v\cdot\nabla .$$
    
    定常指 $\partial/\partial t=0$；不可压缩指 $\mathrm D\rho/\mathrm Dt=0$，对均质不可压缩流体即 $\rho$ 为常数。
    
    假设：（i）特征尺度远大于分子平均间距，分子运动可用场量平均；（ii）局部热平衡，可用压力与温度描述状态；（iii）只讨论单相、组成不变的流体，忽略表面张力、相变与化学反应。

!!! abstract "定理 1.1（连续性方程）"
    在惯性系中，对流体的任意固定控制体 $V$，质量守恒等价于
    
    $$\frac{\partial\rho}{\partial t}+\nabla\cdot(\rho\boldsymbol v)=0 .$$
    
    对不可压缩流体，连续性方程化为 $\nabla\cdot\boldsymbol v=0$。

??? note "推导（质量守恒 → 连续性方程）"
    **要证**：$\partial_t\rho+\nabla\cdot(\rho\boldsymbol v)=0$。
    
    **已知**：质量不灭；固定控制体 $V$ 内质量变化只能由穿过边界 $\partial V$ 的通量引起；$\hat{\boldsymbol n}$ 为边界外法向单位矢量。
    
    **第一步（写出积分守恒）**：
    
    $$\frac{\mathrm d}{\mathrm dt}\int_V\rho\,\mathrm dV=-\oint_{\partial V}\rho\boldsymbol v\cdot\hat{\boldsymbol n}\,\mathrm dS .$$
    
    **第二步（散度定理）**：左端对固定 $V$ 有 $\int_V\partial_t\rho\,\mathrm dV$；右端等于 $-\int_V\nabla\cdot(\rho\boldsymbol v)\,\mathrm dV$。
    
    **结论**：被积函数对任意 $V$ 为零，得连续性方程；再利用物质导数定义可改写为 $\mathrm D\rho/\mathrm Dt+\rho\nabla\cdot\boldsymbol v=0$。$\square$

量纲核对：$\partial_t\rho$ 与 $\nabla\cdot(\rho\boldsymbol v)$ 都是 $\mathrm{kg/(m^3\cdot s)}$。定常时 $\nabla\cdot(\rho\boldsymbol v)=0$，流入与流出的质量通量平衡；不可压缩时 $\mathrm D\rho/\mathrm Dt=0$，连续性方程退化为 $\nabla\cdot\boldsymbol v=0$。

## 2. 理想流体的 Euler 方程与 Bernoulli 定理

无黏流体的动量只靠压强与重力传递；沿流线对动量方程积分，就得到压强、速度与高度之间的 Bernoulli 关系，它是管道测流与机翼升力的基本工具。本节先由动量守恒导出 Euler 方程，再沿流线积分得到 Bernoulli 定理。

!!! abstract "定理 2.1（Euler 方程）"
    在惯性系中，对无黏（无切应力）的连续介质，取流体微团，其动量方程为
    
    $$\rho\frac{\mathrm D\boldsymbol v}{\mathrm Dt}=-\nabla p+\rho\boldsymbol g ,$$
    
    其中 $\boldsymbol g$ 为重力加速度，$p$ 为压强。该方程与连续性方程联立，适用于无黏流动；若流体可压缩，还需补充状态方程。

??? note "推导（动量守恒 → Euler 方程）"
    **要证**：$\rho\mathrm D\boldsymbol v/\mathrm Dt=-\nabla p+\rho\boldsymbol g$。
    
    **已知**：取随流体质点运动的物质体积 $V(t)$；无黏流体边界只有法向压强，合力为 $-\oint_{\partial V}p\hat{\boldsymbol n}\,\mathrm dS$；定理 1.1 的连续性方程。
    
    **第一步（物质体积上的动量定理）**：
    
    $$\frac{\mathrm d}{\mathrm dt}\int_{V(t)}\rho\boldsymbol v\,\mathrm dV=-\oint_{\partial V(t)}p\hat{\boldsymbol n}\,\mathrm dS+\int_{V(t)}\rho\boldsymbol g\,\mathrm dV .$$
    
    **第二步（输运与散度定理）**：由连续性方程，左端化为 $\int_{V(t)}\rho(\mathrm D\boldsymbol v/\mathrm Dt)\,\mathrm dV$；右端的面积分化为 $-\int_{V(t)}\nabla p\,\mathrm dV$。
    
    **结论**：被积函数对任意 $V(t)$ 成立，故得 Euler 方程。$\square$

Euler 方程有 3 个速度分量方程，必须与连续性方程联立求解；忽略黏性时流体可在物面滑移，不能据此计算壁面摩擦或流动分离。沿流线的积分还要求定常，否则公式中会出现 $\partial_t\boldsymbol v$ 项。

!!! abstract "定理 2.2（Bernoulli 定理）"
    在惯性系中，对定常、无黏、不可压缩流体，沿同一条流线有
    
    $$\frac{p}{\rho}+\frac{v^2}{2}+gz=\text{const} ,$$
    
    其中 $v=|\boldsymbol v|$，$z$ 为竖直坐标（向上为正），$g=|\boldsymbol g|$；常数可随流线改变。若流动无旋，则该常数在全流场相同。

??? note "证明"
    **要证**：沿同一条流线，$p/\rho+v^2/2+gz$ 为常数。
    
    **已知**：定理 2.1 的 Euler 方程；定常（$\partial_t\boldsymbol v=0$）；不可压缩（$\rho$ 为常数）；沿流线 $\mathrm d\boldsymbol r$ 与 $\boldsymbol v$ 同向。
    
    **第一步（沿流线投影）**：用 Euler 方程点乘沿流线的位移 $\mathrm d\boldsymbol r$：
    
    $$\rho(\boldsymbol v\cdot\nabla)\boldsymbol v\cdot\mathrm d\boldsymbol r=-\nabla p\cdot\mathrm d\boldsymbol r+\rho\boldsymbol g\cdot\mathrm d\boldsymbol r .$$
    
    **第二步（化简两项）**：利用 $(\boldsymbol v\cdot\nabla)\boldsymbol v=\nabla(v^2/2)-\boldsymbol v\times(\nabla\times\boldsymbol v)$，因 $\mathrm d\boldsymbol r\parallel\boldsymbol v$，旋度项为零，左端为 $\rho\,\mathrm d(v^2/2)$；取 $z$ 轴竖直向上，则 $\boldsymbol g\cdot\mathrm d\boldsymbol r=-g\,\mathrm dz$，右端为 $-\mathrm dp-\rho g\,\mathrm dz$。
    
    **结论**：$\mathrm d(v^2/2+p/\rho+gz)=0$，沿流线积分为常数。$\square$

Bernoulli 定理是沿流线的机械能关系，不是普遍的能量方程：跨流线比较需要无旋条件，非定常、黏性或可压缩流动不能直接套用。等式两边同乘 $\rho$ 得 $p+\tfrac12\rho v^2+\rho gz=\text{const}$，其量纲为 $\mathrm{Pa}$。

## 3. 黏性流体与 Navier–Stokes 方程

实际流体有黏性：相邻流层速度不同时，界面上出现阻碍相对滑动的切应力。对牛顿流体，切应力与速度梯度成正比；将它代入动量守恒，得到 Navier–Stokes 方程，圆管定常层流中的 Poiseuille 定律是它的精确解。

!!! abstract "定义 3.1（牛顿黏性流体与黏度）"
    取惯性系 $Oxyz$。把总应力张量写为 $\sigma_{ij}=-p\delta_{ij}+\tau_{ij}$，其中 $p$ 为压强，$\delta_{ij}$ 为 Kronecker 符号，$\tau_{ij}$ 为黏性应力。若黏性应力与速度梯度线性相关：
    
    $$\tau_{ij}=\mu\left(\partial_jv_i+\partial_iv_j\right)-\frac23\mu(\nabla\cdot\boldsymbol v)\delta_{ij} ,$$
    
    则称该流体为**牛顿黏性流体**，比例系数 $\mu$ 为**动力黏度**（单位 $\mathrm{Pa\cdot s}$），$\nu=\mu/\rho$ 为**运动黏度**（单位 $\mathrm{m^2/s}$）。$\mu$ 可随温度变化；除特别说明外，本页取常数，例题中直接给定数值；非牛顿流体不适用。

!!! abstract "定理 3.1（Navier–Stokes 方程）"
    在惯性系中，密度与动力黏度均为常数、处处不可压缩的牛顿流体满足
    
    $$\rho\frac{\mathrm D\boldsymbol v}{\mathrm Dt}=-\nabla p+\mu\nabla^2\boldsymbol v+\rho\boldsymbol g,\qquad \nabla\cdot\boldsymbol v=0 .$$
    
    求解时还需给出边界条件，例如静止固壁处的无滑移条件 $\boldsymbol v=\boldsymbol 0$。

??? note "推导（牛顿黏性 → Navier–Stokes 方程）"
    **要证**：$\rho\mathrm D\boldsymbol v/\mathrm Dt=-\nabla p+\mu\nabla^2\boldsymbol v+\rho\boldsymbol g$。
    
    **已知**：定理 2.1 的 Euler 方程；定义 3.1 的 $\tau_{ij}$ 与常数黏度 $\mu$；不可压缩条件 $\nabla\cdot\boldsymbol v=0$；黏性力体密度为 $\partial_j\tau_{ij}$。
    
    **第一步（加入黏性应力）**：把应力张量的偏应力部分并入 Euler 方程的压强项，得 $\rho\mathrm Dv_i/\mathrm Dt=-\partial_ip+\partial_j\tau_{ij}+\rho g_i$。
    
    **第二步（代入本构关系）**：$\partial_j\tau_{ij}=\mu(\nabla^2v_i+\partial_i\nabla\cdot\boldsymbol v)-\frac23\mu\partial_i(\nabla\cdot\boldsymbol v)=\mu\nabla^2v_i+\frac13\mu\partial_i(\nabla\cdot\boldsymbol v)=\mu\nabla^2v_i$，最后一步用不可压缩条件。
    
    **结论**：写成矢量式即得 Navier–Stokes 方程；不可压缩条件使体积黏性项消失。$\square$

不可压缩条件 $\nabla\cdot\boldsymbol v=0$ 必须与动量方程同时求解；若流体可压缩，还要保留黏性应力中的体积项并补充状态方程。Navier–Stokes 方程因非线性项 $\boldsymbol v\cdot\nabla\boldsymbol v$ 一般没有解析解，只有少数几何（如圆管、平行板间流动）可求精确解。

!!! abstract "定理 3.2（Poiseuille 定律）"
    在水平圆管中，半径 $R$、长度 $L$，不可压缩牛顿流体作定常、轴对称、充分发展层流，管壁无滑移；两端压差为 $\Delta p=p_1-p_2>0$。体积流量为
    
    $$Q=\frac{\pi R^4\Delta p}{8\mu L} .$$
    
    其中 $Q$ 的单位为 $\mathrm{m^3/s}$。

??? note "推导（Navier–Stokes 方程 → Poiseuille 流）"
    **要证**：$Q=\pi R^4\Delta p/(8\mu L)$。
    
    **已知**：定理 3.1 的 Navier–Stokes 方程；定常、轴对称、不可压缩；取柱坐标 $(r,\varphi,z)$，管轴为 $z$ 轴，速度只有轴向分量 $u(r)$；管壁无滑移 $u(R)=0$，轴心处速度有限。
    
    **第一步（化简方程）**：轴向动量方程化为 $\mu\frac1r\frac{\mathrm d}{\mathrm dr}\left(r\frac{\mathrm du}{\mathrm dr}\right)=\frac{\mathrm dp}{\mathrm dz}$，其中 $\mathrm dp/\mathrm dz$ 为常数。
    
    **第二步（积分并定常数）**：两次积分得 $u(r)=\frac{1}{4\mu}\frac{\mathrm dp}{\mathrm dz}(r^2-R^2)$；$u(R)=0$ 定出一个积分常数，轴心有限排除 $\ln r$ 项。
    
    **第三步（求流量）**：$Q=2\pi\int_0^R u(r)r\,\mathrm dr=\frac{\pi R^4}{8\mu}\left(-\frac{\mathrm dp}{\mathrm dz}\right)=\frac{\pi R^4\Delta p}{8\mu L}$。
    
    **结论**：$Q\propto R^4$，管径减半时流量降为原来的 $1/16$。$\square$

Poiseuille 定律只适用于层流、充分发展且远离入口的圆管；$Q$ 对 $R$ 的四次方依赖使管径的微小变化显著改变流量。若流速继续增大导致层流失稳，流动转捩为湍流，压降与流量的关系随之改变。

## 4. 相似性与 Reynolds 数

几何相似的两种流动只有在无量纲参数相同时才保持动力相似；把 Navier–Stokes 方程无量纲化，惯性项与黏性项之比就是 Reynolds 数。高 Reynolds 数下，黏性只在物面附近的薄边界层内重要，层外可用无黏近似。

!!! abstract "定义 4.1（Reynolds 数与动力相似）"
    取特征速度 $U$ 与特征长度 $L$，定义 **Reynolds 数**
    
    $$\mathrm{Re}=\frac{\rho U L}{\mu}=\frac{U L}{\nu} .$$
    
    它表示惯性力与黏性力量级之比。对几何相似、无自由表面的不可压缩流动，若 $\mathrm{Re}$ 相同且边界条件对应，则无量纲方程与边界条件相同，流场动力相似；$L$ 的取法须保持一致，例如圆管取直径、平板取顺流方向长度。

!!! abstract "定理 4.1（边界层厚度标度）"
    在 $\mathrm{Re}\gg1$ 的层流边界层中，黏性效应集中在物面附近厚度 $\delta$ 的薄层内；层内惯性项与黏性项同阶，故
    
    $$\delta\sim\frac{L}{\sqrt{\mathrm{Re}}} .$$
    
    边界层外可视为无黏流；该标度适用于层流边界层，湍流边界层的幂次不同。

??? note "推导（量级平衡 → 边界层厚度）"
    **要证**：$\delta/L\sim\mathrm{Re}^{-1/2}$。
    
    **已知**：边界层内惯性项 $\sim\rho U^2/L$，黏性项 $\sim\mu U/\delta^2$；定义 4.1 的 $\mathrm{Re}=\rho UL/\mu$。
    
    **第一步（量级平衡）**：层内两项同阶，$\rho U^2/L\sim\mu U/\delta^2$，故 $\delta^2\sim\mu L/(\rho U)=L^2/\mathrm{Re}$。
    
    **第二步（读出标度）**：$\delta\sim L/\sqrt{\mathrm{Re}}$；取 $\mathrm{Re}=10^6$、$L=1\,\mathrm m$，得 $\delta\sim1\,\mathrm{mm}$。
    
    **结论**：高 $\mathrm{Re}$ 下边界层很薄，层外可用 Euler 方程近似，壁面附近必须保留黏性。$\square$

$\mathrm{Re}\ll1$ 时黏性主导（Stokes 流、细菌游动、薄膜润滑），$\mathrm{Re}\gg1$ 时惯性主导；圆管流按管径与平均速度定义的临界 $\mathrm{Re}$ 约为 $2300$，平板边界层转捩约在 $\mathrm{Re}\approx5\times10^5$。这些是经验判据，不是从方程直接推出的精确阈值。

## 5. 环量与升力

均匀来流绕过翼型时会产生升力，尽管无黏流体没有摩擦；升力来自绕翼型的环量。环量的大小由后缘处速度有限这一条件选出。

!!! abstract "定义 5.1（速度环量）"
    在流场中取有向闭合曲线 $C$，规定其正向；定义 **速度环量**
    
    $$\Gamma=\oint_C\boldsymbol v\cdot\mathrm d\boldsymbol l ,$$
    
    单位 $\mathrm{m^2/s}$，反向绕行时 $\Gamma$ 变号。对来流沿 $x$ 轴正向、升力向上的二维翼型，取绕翼型的顺时针方向为正向。

!!! abstract "Kutta–Joukowski 定理"
    对来流速度为 $U$、绕翼型的环量为 $\Gamma>0$（顺时针）的定常、无黏、不可压缩二维流动，单位展长升力的大小为
    
    $$L'=\rho U\Gamma ,$$
    
    方向垂直于来流并向上（即上表面流速增大的一侧），$L'$ 的单位为 $\mathrm{N/m}$。它只给出升力与环量的关系，$\Gamma$ 仍需由翼型的几何与边界条件确定；该关系可由绕翼型的动量积分与 Bernoulli 关系得到，本页只使用这一结论。

后缘处速度有限的条件称为 **Kutta 条件**，它把环量选为唯一值；真实流体的黏性虽主要在边界层内起作用，却参与维持这一后缘条件。攻角增大时环量与升力增大，直到翼面上发生流动分离（失速），此后无黏模型失效。

## 例题

!!! example "例 2.1（文丘里管测流量）"
    水平文丘里管，截面 $A_1=4\,\mathrm{cm^2}$、$A_2=1\,\mathrm{cm^2}$，两截面平均速度分别为 $v_1,v_2$，压差 $p_1-p_2=3\,\mathrm{kPa}$。水密度 $\rho=1000\,\mathrm{kg/m^3}$，流动定常、无黏、不可压缩。求体积流量 $Q$。

??? note "解答"
    取管轴为 $x$ 轴、流动方向为正；水平管中 $z$ 不变。由连续性得 $v_1A_1=v_2A_2$，故 $v_1=v_2/4$。沿流线用定理 2.2：
    
    $$\frac{p_1-p_2}{\rho}=\frac{v_2^2-v_1^2}{2}=\frac{15}{32}v_2^2 .$$
    
    代入数据得 $v_2=\sqrt{(32/15)(\Delta p/\rho)}=\sqrt{6.4}\approx2.53\,\mathrm{m/s}$，于是
    
    $$Q=A_2v_2=(1\times10^{-4})(2.53)\approx2.5\times10^{-4}\,\mathrm{m^3/s}=0.25\,\mathrm{L/s} .$$
    
    检验：$v_1=0.63\,\mathrm{m/s}$，$\tfrac12\rho(v_2^2-v_1^2)=3\,\mathrm{kPa}$；若忽略面积比，$v_2=\sqrt{2\Delta p/\rho}\approx2.45\,\mathrm{m/s}$，比本例小约 $3\%$，故面积比不可忽略。

!!! example "例 3.1（Poiseuille 流与 Reynolds 数）"
    半径 $R=1\,\mathrm{mm}$、长 $L=1\,\mathrm m$ 的水平圆管输送水，两端压差 $\Delta p=1\,\mathrm{kPa}$，水的 $\mu=1.0\times10^{-3}\,\mathrm{Pa\cdot s}$、$\rho=1000\,\mathrm{kg/m^3}$。求流量与 Reynolds 数，并判断流态。

??? note "解答"
    取管轴为 $z$ 轴、流向为正。对 $L\gg R$ 的长管，入口效应可忽略，用定理 3.2：
    
    $$Q=\frac{\pi R^4\Delta p}{8\mu L}=\frac{\pi(10^{-3})^4(10^3)}{8(1.0\times10^{-3})(1)}\approx3.9\times10^{-7}\,\mathrm{m^3/s} .$$
    
    平均速度 $U=Q/(\pi R^2)\approx0.125\,\mathrm{m/s}$。按定义 4.1 取特征长度 $D=2R=2\,\mathrm{mm}$，
    
    $$\mathrm{Re}=\frac{\rho U D}{\mu}=\frac{1000(0.125)(2\times10^{-3})}{1.0\times10^{-3}}=250 .$$
    
    $\mathrm{Re}=250<2300$，为层流；$L/D=500$，充分发展假设相符。量纲核对：$[Q]=\mathrm{m^4\cdot Pa/(Pa\cdot s\cdot m)}=\mathrm{m^3/s}$。

## 习题

1. 大容器侧壁近底部开小孔，水深 $h$ 从自由液面量到孔口中心，孔口面积远小于容器截面积。求射流速度，并说明结果为何与孔径无关。
2. 直径 $D=2\,\mathrm{cm}$ 的球在空气中以 $U=10\,\mathrm{m/s}$ 运动，空气运动黏度 $\nu=1.5\times10^{-5}\,\mathrm{m^2/s}$。求 $\mathrm{Re}$，并判断阻力 $F_D$ 是否正比于 $U^2$。

??? note "习题答案"
    **1.** 取自由液面为 1、孔口为 2，速度分别为 $v_1,v_2$，两者均与大气相通，大气压为 $p_0$；由 $A_1\gg A_2$ 得 $v_1\approx0$。沿流线用定理 2.2，$p_0+\rho gh=p_0+\tfrac12\rho v_2^2$，故 $v_2=\sqrt{2gh}$，即 Torricelli 定律。射流单位质量动能只由液面高度差决定，故与孔径无关；实际孔口有收缩，流动截面小于孔口，收缩系数约 0.62，流量相应减小。
    
    **2.** 取球直径 $D$ 为特征长度，$\mathrm{Re}=UD/\nu=10(0.02)/(1.5\times10^{-5})\approx1.3\times10^4$。该值处在 $10^3<\mathrm{Re}<2\times10^5$ 区间，球阻力系数近似为常数（约 0.4），故 $F_D\propto U^2$；$\mathrm{Re}$ 超出该区间后阻力系数随 $\mathrm{Re}$ 变化，这一标度不再成立。

## 相关页面

- [拉格朗日力学与哈密顿正则形式](analytical-mechanics.md)：变分原理与拉格朗日表述，是流体力学变分形式的出发点。
- [多元函数微分学](../../math/calculus/multivariable-differential.md)：梯度与散度，本页物质导数与连续性方程的基础。
- [物理](../index.md)：模块总入口与阅读顺序。
