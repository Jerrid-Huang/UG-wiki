# 流体力学

流体没有固定形状，只能谈「一团物质怎么运动」。把这一团看成连续介质，用质量、动量、能量三个守恒律就能写出全部方程；剩下的工作只是按黏性与压缩性做近似——Euler、Bernoulli、Navier–Stokes 都是同一个动量方程的不同简化。

!!! tip "前置与后续"
    - 前置：[多元函数微分学](../../math/calculus/multivariable-differential.md)（梯度、散度）、[动力学基本定理：动量、动量矩与动能](dynamics-theorems.md)（质量、动量与能量守恒）；能量方程见[热力学定律与循环](../thermal/thermodynamics-laws.md)。
    - 后续：电磁场中的流体（等离子体）见[电磁学](../electromagnetism/index.md)，数值求解见[数值分析](../../math/numerical-analysis/index.md)。

## 1. 连续介质与描述方式

!!! abstract "定义 1.1（连续介质假设与速度场）"
    当特征尺度远大于分子间距时，可定义密度 $\rho(\boldsymbol r,t)$ 与速度 $\boldsymbol v(\boldsymbol r,t)$，把流体视为连续介质。**Euler 描述**（场描述）跟踪固定空间点；**Lagrange 描述**跟踪流体质点。二者由物质导数联系：
    
    $$\frac{\mathrm D}{\mathrm Dt}=\frac{\partial}{\partial t}+\boldsymbol v\cdot\nabla .$$
    
    不可压缩指 $\nabla\cdot\boldsymbol v=0$；定常指 $\partial/\partial t=0$。

??? note "推导（质量守恒 → 连续性方程）"
    **要证**：$\dfrac{\partial\rho}{\partial t}+\nabla\cdot(\rho\boldsymbol v)=0$。
    
    **已知**：固定控制体 $V$ 内质量变化只能由穿过边界 $\partial V$ 的通量引起（质量不灭）。
    
    **第一步**（写出守恒）：$\dfrac{\mathrm d}{\mathrm dt}\int_V\rho\,\mathrm dV=-\oint_{\partial V}\rho\boldsymbol v\cdot\boldsymbol n\,\mathrm dS$。
    
    **第二步**（用散度定理）：右端 $=-\int_V\nabla\cdot(\rho\boldsymbol v)\,\mathrm dV$；左端对固定 $V$ 可把导数移进积分。
    
    **结论**：被积函数对任意 $V$ 为零，故得连续性方程。$\square$

## 2. 理想流体的 Euler 方程与 Bernoulli 定理

!!! abstract "定理 2.1（Euler 方程）"
    无黏、无热传导的流体满足 $\rho\dfrac{\mathrm D\boldsymbol v}{\mathrm Dt}=-\nabla p+\rho\boldsymbol g$，配合连续性方程构成封闭系统。

!!! abstract "定理 2.2（Bernoulli 定理）"
    定常、无黏、不可压缩、沿同一流线流动时，$\dfrac{p}{\rho}+\dfrac{v^2}{2}+gz=\text{const}$。

??? note "证明"
    **要证**：沿流线 $p/\rho+v^2/2+gz$ 为常数。
    
    **已知**：定常（$\partial_t\boldsymbol v=0$）、不可压缩（$\rho$ 常数）、沿流线 $\mathrm d\boldsymbol r=\boldsymbol v\,\mathrm dt$。
    
    **第一步**（动量方程沿流线投影）：$\rho(\boldsymbol v\cdot\nabla)\boldsymbol v=-\nabla p+\rho\boldsymbol g$，两边点乘 $\mathrm d\boldsymbol r$。
    
    **第二步**（两项化简）：$(\boldsymbol v\cdot\nabla)\boldsymbol v\cdot\mathrm d\boldsymbol r=\mathrm d(v^2/2)$（定常下 $\boldsymbol v\cdot\nabla\boldsymbol v=\nabla(v^2/2)$）；右端 $-\nabla p\cdot\mathrm d\boldsymbol r/\rho=-\mathrm dp/\rho$，重力项 $=-\mathrm d(gz)$。
    
    **第三步**（积分）：$\mathrm d\left(\dfrac{v^2}{2}+\dfrac{p}{\rho}+gz\right)=0$，沿流线积分为常数。
    
    **结论**：Bernoulli 方程成立。$\square$

应用：文丘里管测流量（$v_2=\sqrt{2\Delta p/\rho}\,\cdot$ 面积比因子）、机翼升力的速度差解释、托里拆利定律 $v=\sqrt{2gh}$。注意 Bernoulli 只沿流线成立，跨流线要用 Crocco 定理（含涡量项）。

## 3. 黏性流体与 Navier–Stokes

!!! abstract "定理 3.1（Navier–Stokes 方程）"
    牛顿黏性流体 $\tau_{ij}=\mu(\partial_jv_i+\partial_iv_j)-\tfrac23\mu(\nabla\cdot\boldsymbol v)\delta_{ij}$ 代入动量守恒得
    
    $$\rho\frac{\mathrm D\boldsymbol v}{\mathrm Dt}=-\nabla p+\mu\nabla^2\boldsymbol v+\rho\boldsymbol g,$$
    
    不可压缩情形去掉体积黏性项。

??? note "推导（牛顿黏性 → Poiseuille 流）"
    **要证**：圆管定常层流的流量 $Q=\dfrac{\pi R^4\Delta p}{8\mu L}$。
    
    **已知**：定常、轴对称、不可压缩、管壁无滑移。
    
    **第一步**（化简方程）：轴向速度 $u(r)$ 只依赖 $r$，N–S 化为 $\mu\dfrac1r\dfrac{\mathrm d}{\mathrm dr}\left(r\dfrac{\mathrm du}{\mathrm dr}\right)=\dfrac{\mathrm dp}{\mathrm dz}$（常数）。
    
    **第二步**（两次积分）：$u(r)=\dfrac{1}{4\mu}\dfrac{\mathrm dp}{\mathrm dz}(r^2-R^2)$，由 $u(R)=0$ 定常数、$u$ 在轴心有限定另一常数。
    
    **第三步**（积分求流量）：$Q=2\pi\int_0^R u(r)r\,\mathrm dr=\dfrac{\pi R^4}{8\mu}\left(-\dfrac{\mathrm dp}{\mathrm dz}\right)=\dfrac{\pi R^4\Delta p}{8\mu L}$。
    
    **结论**：$Q\propto R^4$，管径减半流量降为 $1/16$。$\square$

## 4. 相似性与 Reynolds 数

!!! abstract "定义 4.1（Reynolds 数与动力相似）"
    把 N–S 无量纲化（长度 $L$、速度 $U$），得 $\mathrm{Re}=\dfrac{\rho UL}{\mu}$。几何相似且 $\mathrm{Re}$ 相同的两个流动动力学相似——这是风洞与缩比模型的理论依据。

$\mathrm{Re}\ll1$ 时黏性主导（Stokes 流、细菌游动、润滑），$\mathrm{Re}\gg1$ 时惯性主导（飞机、管道湍流）。圆管转捩约 $\mathrm{Re}\approx2300$；平板边界层约 $5\times10^5$。

边界层：高 $\mathrm Re$ 下黏性只在厚 $\delta\sim L/\sqrt{\mathrm{Re}}$ 的薄层内重要，层外可当理想流体。这解释了为什么 $\mathrm{Re}$ 很大时 Bernoulli 仍能用于外流。

??? note "推导（边界层厚度标度）"
    **要证**：$\delta/L\sim\mathrm{Re}^{-1/2}$。
    
    **已知**：边界层内惯性项 $\sim\rho U^2/L$，黏性项 $\sim\mu U/\delta^2$；层外为无黏流。
    
    **第一步**（量级平衡）：层内两者同阶，$\rho U^2/L\sim\mu U/\delta^2$，得 $\delta^2\sim\mu L/(\rho U)=L^2/\mathrm{Re}$。
    
    **第二步**（读结论）：$\delta\sim L/\sqrt{\mathrm{Re}}$；$\mathrm{Re}=10^6$、$L=1\ \mathrm m$ 时 $\delta\sim1\ \mathrm{mm}$。
    
    **结论**：高 $\mathrm{Re}$ 下边界层极薄，故外流可用理想流体近似，而壁面附近必须保留黏性。$\square$

## 5. 环量与升力

!!! abstract "定理 5.1（Kutta–Joukowski 定理）"
    绕翼型的定常无黏流动中，单位展长升力 $L'=\rho U\Gamma$，$\Gamma=\oint\boldsymbol v\cdot\mathrm d\boldsymbol l$ 为绕翼型的环量。

环量由 Kutta 条件（后缘速度为有限值）唯一确定；这解释了为什么翼型要有尖后缘、为什么升力随攻角增大到失速为止。

## 例题

!!! example "例 2.1（文丘里管）"
    水平管截面 $A_1=4\ \mathrm{cm^2}$、$A_2=1\ \mathrm{cm^2}$，压差 $\Delta p=3\ \mathrm{kPa}$，水密度 $1000\ \mathrm{kg/m^3}$。求流量。

??? note "解答"
    由连续性 $v_1=v_2/4$，Bernoulli 给 $\Delta p=\tfrac12\rho(v_2^2-v_1^2)=\tfrac12\rho v_2^2(1-1/16)$，故 $v_2=\sqrt{2\Delta p/(\rho\cdot15/16)}=\sqrt{2\times3000/(1000\times0.9375)}\approx2.53\ \mathrm{m/s}$。
    
    $Q=A_2v_2=1\times10^{-4}\times2.53\approx2.5\times10^{-4}\ \mathrm{m^3/s}=0.25\ \mathrm{L/s}$。

!!! example "例 3.1（Poiseuille 与 Reynolds 数）"
    半径 $1\ \mathrm{mm}$ 的圆管输水，压降 $1\ \mathrm{kPa/m}$，$\mu=10^{-3}\ \mathrm{Pa\cdot s}$。求流量与 $\mathrm{Re}$，判断流态。

??? note "解答"
    $Q=\pi R^4\Delta p/(8\mu L)=\pi(10^{-3})^4\times10^3/(8\times10^{-3})\approx3.9\times10^{-7}\ \mathrm{m^3/s}$，平均速度 $v=Q/(\pi R^2)\approx0.125\ \mathrm{m/s}$。
    
    $\mathrm{Re}=\rho vD/\mu=1000\times0.125\times2\times10^{-3}/10^{-3}=250<2300$，层流，Poiseuille 公式适用。

## 习题

1. 大容器底部开小孔，水深 $h$，求射流速度，并说明为什么与孔的深浅无关（只依赖深度）。
2. 用 Bernoulli 解释为什么高速列车进站时站台安全线要后退。
3. 直径 $2\ \mathrm{cm}$ 的球在空气中以 $10\ \mathrm{m/s}$ 运动，$\nu=1.5\times10^{-5}\ \mathrm{m^2/s}$，求 $\mathrm{Re}$ 并判断阻力是否正比于 $v^2$。

??? note "习题答案"
    1. $v=\sqrt{2gh}$（Torricelli），因为孔口与自由面都接大气，压强项相消，势能全转为动能；实际乘收缩系数 $\approx0.62$。
    2. 列车带动附近空气高速流动，按 Bernoulli 局部压强降低，人受到指向列车的压力差，故需远离。
    3. $\mathrm{Re}=vD/\nu=10\times0.02/1.5\times10^{-5}\approx1.3\times10^4$，处于 $10^3$–$2\times10^5$ 的 Newton 区，阻力系数近常数，故 $F_D\propto v^2$。

## 相关页面

- [动力学基本定理：动量、动量矩与动能](dynamics-theorems.md)：质量、动量与能量守恒，是本页守恒律的力学来源。
- [拉格朗日力学与哈密顿正则形式](analytical-mechanics.md)：变分原理与拉格朗日表述，是流体力学变分形式的出发点。
- [热力学定律与循环](../thermal/thermodynamics-laws.md)：能量方程与焓。
- [多元函数微分学](../../math/calculus/multivariable-differential.md)：梯度与散度。
- [物理](../index.md)：本模块的入口与阅读顺序。
